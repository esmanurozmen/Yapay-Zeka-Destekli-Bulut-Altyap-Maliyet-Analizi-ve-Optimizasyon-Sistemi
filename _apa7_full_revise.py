# -*- coding: utf-8 -*-
"""APA 7: kaynakça, atıf, görsel yer tutucu. Çıktı: odev_apa7_revize_tam.txt"""
from pathlib import Path

ROOT = Path(__file__).parent
text = (ROOT / "odev_tam_hali.txt").read_text(encoding="utf-8")

IMG = "\n**[DİKKAT: BURAYA YÜKSEK ÇÖZÜNÜRLÜKLÜ GÖRSEL MANUEL OLARAK EKLENECEK]**\n"

text = text.replace(
    "Pizza as a Service 2.0 Görseli Üzerine Notlar\n",
    "Pizza as a Service 2.0 Görseli Üzerine Notlar" + IMG,
    1,
)
text = text.replace(
    "UYGULAMANIN GÖRSELLERİ\n28\n",
    "UYGULAMANIN GÖRSELLERİ" + IMG + "28\n",
    1,
)

text = text.replace(
    "yıllık 200 milyar doları aşan küresel ölçekli bir ekonomik kayba\nneden olmaktadır.",
    "yıllık 200 milyar doları aşan küresel ölçekli bir ekonomik kayba (Gartner, 2024; Harness, 2025)\nneden olmaktadır.",
    1,
)
text = text.replace(
    "exceeds $200 billion annually. It is clear that traditional",
    "exceeds $200 billion annually (Gartner, 2024; Harness, 2025). It is clear that traditional",
    1,
)

old800 = (
    "Küresel bulut harcamaları 2025 itibarıyla yaklaşık 800\nmilyar dolar bandına yaklaşırken (Flexera, 2025), bu bütçenin önemli bir kısmının iş değeri\nüretmeyen bulut israfı olarak harcandığı yönünde güçlü sektör bulguları bulunmaktadır (Gartner,\n2024). Yıllık 200 milyar doları aşan bir israf tahmini,"
)
new800 = (
    "Küresel bulut harcamaları 2025 itibarıyla yaklaşık 800\nmilyar dolar bandına yaklaşırken (Flexera, 2025), bu bütçenin önemli bir kısmının iş değeri\nüretmeyen bulut israfı olarak harcandığı yönünde güçlü sektör bulguları bulunmaktadır (Gartner,\n2024). Yıllık 200 milyar doları aşan bir israf tahmini (Gartner, 2024; Harness, 2025),"
)
if old800 in text:
    text = text.replace(old800, new800, 1)

text = text.replace(
    "Küresel bulut pazarının 800 milyar dolara yaklaşması (Flexera, 2025), harcamaların %30–%47\nbandında iş değeri üretmeyen kullanıma gidebileceği bulgularıyla (Gartner, 2024) birleştiğinde,\nyıllık 200 milyar dolardan fazlasının verimsiz kullanıma işaret ettiği bir tablo ortaya çıkar.",
    "Küresel bulut pazarının 800 milyar dolara yaklaşması (Flexera, 2025), harcamaların %30–%47\nbandında iş değeri üretmeyen kullanıma gidebileceği bulgularıyla (Gartner, 2024) birleştiğinde,\nyıllık 200 milyar dolardan fazlasının verimsiz kullanıma işaret ettiği bir tablo ortaya çıkar (Gartner, 2024; Harness, 2025).",
    1,
)

# Kaynakça ile tutarlılık: metin içi Google
text = text.replace("Google AI, 2025", "Google, 2025")
text = text.replace("(Google AI,", "(Google,")

text = text.replace(
    "2010’lar, Microsoft Azure (2010) ve Google Cloud Platform (2011) gibi rakiplerin güçlenmesiyle\nçoklu sağlayıcı rekabetini doğurmuş;",
    "2010’lar, Microsoft Azure (2010) ve Google Cloud Platform (2011) gibi rakiplerin güçlenmesiyle\nçoklu sağlayıcı rekabetini doğurmuş (Kaynak Eklenecek);",
    1,
)

start = text.find("KAYNAKÇA\n")
assert start != -1, "KAYNAKÇA bulunamadı"
head = text[:start]

NEW_REF = """KAYNAKÇA

Bu çalışmada metin içi atıflar APA 7 biçemine göre (yazar, yıl) verilmiş; kurumsal yayıncıya ait birden fazla belge başlıkla ayrılmıştır.

American Psychological Association. (2020). Publication manual of the American Psychological Association (7th ed.). American Psychological Association.

Ani, F. (2025). High-performance Python architectures for AI APIs [Blog gönderisi]. Medium.

Armbrust, M., Fox, A., Griffith, R., Joseph, A. D., Katz, R., Konwinski, A., Lee, G., Patterson, D., Rabkin, A., Stoica, I., & Zaharia, M. (2010). A view of cloud computing. Communications of the ACM, 53(4), 50–58. https://doi.org/10.1145/1721654.1721672

CloudZero. (2025). The simple guide to the history of the cloud. https://www.cloudzero.com/blog/history-of-the-cloud/

CloudZero. (2026). What is FinOps and how to do it right: A quick guide. https://www.cloudzero.com/blog/finops/

Datadog. (2024). State of cloud costs 2024 report: Spending on GPU instances growing 40% as organizations experiment with AI [Basın bülteni]. https://www.datadoghq.com/about/latest-news/press-releases/

Deochake, S. (2023). Cloud and AI infrastructure cost optimization: A comprehensive review of strategies and case studies. arXiv. https://doi.org/10.48550/arXiv.2307.12479

Deochake, S. (2024). ABACUS: A FinOps service for cloud cost optimization. arXiv. https://doi.org/10.48550/arXiv.2501.14753

FinOps Foundation. (2025). FinOps framework overview. https://www.finops.org/framework/

FinOps Foundation. (2025). Introduction to cloud unit economics. https://www.finops.org/wg/introduction-cloud-unit-economics/

FinOps Foundation. (2025). State of FinOps 2025: Expanding the scope to cloud+. https://www.finops.org/insights/state-of-finops/

Flexera. (2025). State of the cloud report 2025. https://www.flexera.com/blog/cloud/cloud-computing-trends/

Gartner. (2024). Cloud cost optimization: Moving beyond reactive cost management [Araştırma notu]. Gartner Research.

Google. (2025). Gemini API: Structured output and reasoning in enterprise AI [Teknik belge]. https://ai.google.dev/gemini-api/docs/

Google. (2025). Improving structured outputs in the Gemini API [Blog gönderisi]. https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-structured-outputs/

Harness. (2025). FinOps in focus: Addressing the $44.5B cloud waste problem. https://www.harness.io/blog/

Hevner, A. R., March, S. T., Park, J., & Ram, S. (2004). Design science in information systems research. MIS Quarterly, 28(1), 75–105.

Huang, R., & Tao, S. (2025). A human-centered automated machine learning agent with large language models for multimodal data management and analysis. Frontiers in Artificial Intelligence, 8, Article 1680845. https://doi.org/10.3389/frai.2025.1680845

IBM. (2025). What are AI agents? https://www.ibm.com/think/topics/ai-agents

IEA. (2024). Data centres and data transmission networks: Tracking report. International Energy Agency. https://www.iea.org/

Kerrison, P. (2017, Nisan 8). Pizza as a Service 2.0 [Görsel]. (Topluluk atfı; IaaS–SaaS sınıfı için bkz. Mell & Grance, 2011).

[YAZAR SOYADI, A. B. (2025). Cloud cost optimization through idle resource detection and notification. International Journal of Engineering Research and Science & Technology.]

[YAZAR SOYADI, A. B. (2025). Makale adı: Explainable artificial intelligence ile bulut maliyet tahmininin iyileştirilmesi. IEEE International Conference on Tools with Artificial Intelligence (ICTAI) 2025. IEEE.]

[YAZAR SOYADI, A. B. (2026). Bulut maliyet kontrolünde yönetişim ve finansal operasyonlar: Gerçekçi bir değerlendirme. IEEE Computer, 59(4), … .]

McCarthy, J. (1961). Computation as a public utility. MIT Centennial Celebration [Konferans].

Mell, P., & Grance, T. (2011). The NIST definition of cloud computing (NIST Special Publication 800-145). National Institute of Standards and Technology.

Tangoe. (2025). 2025 FinOps readiness: Understanding the framework, one term at a time. https://www.tangoe.com/blog/

Ternary. (2025). Top 15 cloud cost optimization strategies in 2025. https://ternary.app/blog/cloud-cost-optimization-strategies/

VMware. (2021). The history of virtualization. https://www.vmware.com/

Visma. (2025). Cloud computing trends that will reshape business in 2025. https://www.visma.com/resources/content/cloud-computing-trends/

Invisible Technologies. (2025). Safe and scalable AI infrastructure for autonomous agents. https://invisibletech.ai/blog/
"""

out = head + NEW_REF
(ROOT / "odev_apa7_revize_tam.txt").write_text(out, encoding="utf-8")
print("ok", len(out))
