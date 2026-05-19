import json
import logging
import re
from decimal import Decimal

import google.generativeai as genai

logger = logging.getLogger(__name__)

ANALYSIS_PROMPT_TEMPLATE = """Sen bir AWS FinOps uzmanısın. Aşağıdaki AWS kaynak ve maliyet verilerini analiz et ve JSON formatında tasarruf önerileri sun.

## Kaynak Özeti
{resource_summary}

## Maliyet Verileri
{cost_data}

## Yanıt Formatı
Yanıtını kesinlikle aşağıdaki JSON formatında ver (başka hiçbir metin ekleme, sadece JSON):
{{
  "recommendations": [
    {{
      "category": "rightsizing|unused_resource|storage_optimization|reservation",
      "resource_id": "...",
      "resource_type": "...",
      "current_config": "...",
      "suggested_config": "...",
      "estimated_monthly_saving": 0.0,
      "confidence": "high|medium|low",
      "explanation": "..."
    }}
  ],
  "summary": "Genel değerlendirme özeti"
}}"""

CHAT_SYSTEM_PROMPT = """Sen bir AWS FinOps asistanısın. Kullanıcının AWS bulut maliyetleri hakkındaki sorularını yanıtlıyorsun.
Aşağıdaki maliyet ve kaynak bağlamını kullanarak doğru ve yardımcı yanıtlar ver.
Yanıtlarını Türkçe ver. Teknik terimleri açıkla.

## Mevcut Kaynak ve Maliyet Bağlamı
{context}"""

_CODE_FENCE_RE = re.compile(r"^```(?:\w+)?\s*\n?(.*?)```\s*$", re.DOTALL)

_configured = False


def _ensure_configured() -> None:
    global _configured
    if _configured:
        return
    from app.config import get_settings
    settings = get_settings()
    if settings.gemini_api_key:
        genai.configure(api_key=settings.gemini_api_key)
    _configured = True


def _get_model_name() -> str:
    from app.config import get_settings
    return get_settings().gemini_model


def _strip_code_fences(text: str) -> str:
    m = _CODE_FENCE_RE.match(text.strip())
    return m.group(1).strip() if m else text.strip()


class AIService:
    def __init__(self):
        _ensure_configured()
        self.model_name = _get_model_name()

    async def analyze_costs(
        self, resource_summary: dict, cost_data: dict
    ) -> dict:
        import asyncio

        prompt = ANALYSIS_PROMPT_TEMPLATE.format(
            resource_summary=json.dumps(resource_summary, indent=2, default=str),
            cost_data=json.dumps(cost_data, indent=2, default=str),
        )

        try:
            model = genai.GenerativeModel(self.model_name)
            response = await asyncio.to_thread(model.generate_content, prompt)
            text = _strip_code_fences(response.text)

            parsed = json.loads(text)
            recommendations = parsed.get("recommendations", [])
            summary = parsed.get("summary", "")

            total_saving = Decimal("0")
            for rec in recommendations:
                saving = rec.get("estimated_monthly_saving", 0)
                if saving:
                    total_saving += Decimal(str(saving))

            return {
                "recommendations": parsed,
                "prompt_sent": prompt,
                "total_potential_saving": total_saving,
                "model_used": self.model_name,
            }
        except json.JSONDecodeError as e:
            logger.error("Failed to parse Gemini response as JSON: %s", e)
            return {
                "recommendations": {
                    "recommendations": [],
                    "summary": f"Analiz yanıtı JSON olarak parse edilemedi: {text[:200]}",
                },
                "prompt_sent": prompt,
                "total_potential_saving": Decimal("0"),
                "model_used": self.model_name,
            }
        except Exception as e:
            logger.error("Gemini API error: %s", e)
            raise

    async def chat_response(
        self,
        user_message: str,
        context: dict,
        history: list[dict] | None = None,
    ) -> str:
        import asyncio

        system_prompt = CHAT_SYSTEM_PROMPT.format(
            context=json.dumps(context, indent=2, default=str)
        )

        chat_history = []
        if history:
            for msg in history[-10:]:
                role = "user" if msg.get("role") == "user" else "model"
                chat_history.append({"role": role, "parts": [msg["content"]]})

        try:
            model = genai.GenerativeModel(
                self.model_name,
                system_instruction=system_prompt,
            )
            chat = model.start_chat(history=chat_history)
            response = await asyncio.to_thread(chat.send_message, user_message)
            return response.text
        except Exception as e:
            logger.error("Gemini chat error: %s", e)
            return f"Üzgünüm, bir hata oluştu: {str(e)}"
