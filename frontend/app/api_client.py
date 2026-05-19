import logging
from typing import Any

import requests

logger = logging.getLogger(__name__)

_TIMEOUT = 30


class FinOpsAPIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")
        self.api_url = f"{self.base_url}/api/v1"

    def _get(self, path: str, params: dict | None = None) -> dict | None:
        try:
            resp = requests.get(f"{self.api_url}{path}", params=params, timeout=_TIMEOUT)
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as e:
            logger.error("GET %s failed: %s", path, e)
            return None

    def _post(self, path: str, json_data: dict | None = None, params: dict | None = None) -> dict | None:
        try:
            resp = requests.post(
                f"{self.api_url}{path}", json=json_data, params=params, timeout=180
            )
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as e:
            logger.error("POST %s failed: %s", path, e)
            return None

    def _delete(self, path: str) -> dict | None:
        try:
            resp = requests.delete(f"{self.api_url}{path}", timeout=_TIMEOUT)
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException as e:
            logger.error("DELETE %s failed: %s", path, e)
            return None

    # --- Health ---

    def health_check(self) -> dict | None:
        try:
            resp = requests.get(f"{self.base_url}/health", timeout=5)
            resp.raise_for_status()
            return resp.json()
        except requests.RequestException:
            return None

    # --- AWS ---

    def fetch_aws_data(self) -> dict | None:
        return self._post("/aws/fetch")

    def get_aws_status(self) -> dict | None:
        return self._get("/aws/status")

    # --- Data ---

    def get_resources(self, data_source: str = "all", resource_type: str | None = None) -> dict | None:
        params: dict[str, Any] = {"data_source": data_source}
        if resource_type:
            params["resource_type"] = resource_type
        return self._get("/data/resources", params)

    def get_dashboard_data(self, data_source: str = "all", days: int = 30) -> dict | None:
        return self._get("/data/dashboard", {"data_source": data_source, "days": days})

    def get_cost_summary(self, data_source: str = "all", days: int = 30) -> dict | None:
        return self._get("/data/costs/summary", {"data_source": data_source, "days": days})

    def get_cost_trend(self, data_source: str = "all", days: int = 30) -> dict | None:
        return self._get("/data/costs/trend", {"data_source": data_source, "days": days})

    # --- Analysis ---

    def run_analysis(self, include_dummy: bool = False) -> dict | None:
        return self._post("/analysis/run", params={"include_dummy": include_dummy})

    def get_latest_analysis(self) -> dict | None:
        return self._get("/analysis/latest")

    def get_analysis_detail(self, analysis_id: str) -> dict | None:
        return self._get(f"/analysis/detail/{analysis_id}")

    def get_analysis_history(self, limit: int = 20, offset: int = 0) -> dict | None:
        return self._get("/analysis/history", {"limit": limit, "offset": offset})

    # --- Chat ---

    def send_chat_message(self, session_id: str, message: str) -> dict | None:
        return self._post("/chat/message", {"session_id": session_id, "message": message})

    def get_chat_history(self, session_id: str) -> dict | None:
        return self._get(f"/chat/history/{session_id}")

    def get_chat_sessions(self, limit: int = 20) -> dict | None:
        return self._get("/chat/sessions", {"limit": limit})

    def delete_chat_session(self, session_id: str) -> dict | None:
        return self._delete(f"/chat/session/{session_id}")

    # --- Dummy ---

    def seed_dummy_data(self, config: dict | None = None) -> dict | None:
        return self._post("/dummy/seed", json_data=config or {})

    def clear_dummy_data(self) -> dict | None:
        return self._delete("/dummy/clear")

    def get_dummy_status(self) -> dict | None:
        return self._get("/dummy/status")

    def export_data(self) -> dict | None:
        return self._get("/dummy/export")

    def import_data(self, file_bytes: bytes, filename: str) -> dict | None:
        try:
            import requests as req
            resp = req.post(
                f"{self.api_url}/dummy/import",
                files={"file": (filename, file_bytes, "application/json")},
                timeout=60,
            )
            resp.raise_for_status()
            return resp.json()
        except Exception as e:
            logger.error("Import failed: %s", e)
            return None
