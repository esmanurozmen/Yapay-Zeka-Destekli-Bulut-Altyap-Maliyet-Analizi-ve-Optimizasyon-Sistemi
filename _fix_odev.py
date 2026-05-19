# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(__file__).parent / "odev_tam_hali.txt"
text = p.read_text(encoding="utf-8")

# ---- Typo & formatting ----
for old, new in [
    ("BÖLÜM II KA VRAMSAL ÇERÇEVE", "BÖLÜM II KAVRAMSAL ÇERÇEVE"),
    ("BÖLÜM II\nKA VRAMSAL\nÇERÇEVE", "BÖLÜM II\nKAVRAMSAL\nÇERÇEVE"),
    ("KA VRAMSAL\nÇERÇEVE", "KAVRAMSAL\nÇERÇEVE"),
    ("Advisor: Asst. Prof. Dr. Şeref SAĞIROĞLU", "Advisor: Prof. Dr. Şeref SAĞIROĞLU"),
    ("sessizce büyür.Özetle", "sessizce büyür. Özetle"),
    ("güçleşir.Dördüncüsü", "güçleşir. Dördüncüsü"),
    ("sınırlandırılmışyarı-otonom", "sınırlandırılmış yarı-otonom"),
    ("tam somutlaşmıştır.Ekonomik", "tam somutlaşmıştır. Ekonomik"),
    ("kaybolur.Genel olarak", "kaybolur. Genel olarak"),
    ("anlatır.2020’ler", "anlatır. 2020’ler"),
    ("halüsinasyon\n36\nölçümü", "halüsinasyon ölçümü"),
    ("görüşmeler,\n“doğruluk”", "görüşmeler, “doğruluk”"),
]:
    text = text.replace(old, new)

# ---- FinOps tanımı: doğrudan alıntı sonuna atıf (APA) ----
text = text.replace(
    "mühendislik, finans, teknoloji ve iş ekiplerinin iş birliği yapmasını sağlayan gelişen bir disiplindir.\n"
    "”\n"
    "Bu tanımın vurgusu",
    "mühendislik, finans, teknoloji ve iş ekiplerinin iş birliği yapmasını sağlayan gelişen bir disiplindir.” "
    "(FinOps Foundation, 2025).\n"
    "Bu tanımın vurgusu",
    1,
)

# ---- Paul Kerrison infografi atıfı ----
text = text.replace(
    "Paul Kerrison tarafından hazırlanan “Pizza as a Service 2.0” infografiği,",
    "Kerrison (2017) tarafından hazırlanan “Pizza as a Service 2.0” infografiği,",
    1,
)
# IaaS/PaaS sınıfı: NIST ile pekiştirme
text = text.replace(
    "yayımlanan referans mimarisinde resmileştirilmiştir (Mell ve Grance, 2011).\n"
    "IaaS modeli, bu çalışmanın odak noktasını oluşturmaktadır.",
    "yayımlanan referans mimarisinde resmileştirilmiştir (Mell ve Grance, 2011). "
    "Kerrison (2017) infografi metaforu, aynı ayrımı yönetişim odaklı anlatmaya taşır; "
    "NIST sınıflandırması resmi kategori dilini, görsel pedagojik dille tamamlar.\n"
    "IaaS modeli, bu çalışmanın odak noktasını oluşturmaktadır.",
    1,
)

# ---- Bulgularda sektör bandı + FinOps prensip ----
text = text.replace(
    "israf bandıyla uyumludur. En yüksek oran S3’te",
    "israf bandıyla uyumludur (Flexera, 2025; Gartner, 2024). En yüksek oran S3’te",
    1,
)
text = text.replace(
    "Bu durum FinOps Vakfı’nın vurguladığı “herkesin\nsahiplik üstlenmesi” ilkesinin pratikte,",
    "Bu durum FinOps Vakfı’nın vurguladığı “herkesin\nsahiplik üstlenmesi” ilkesinin "
    "(FinOps Foundation, 2025) pratikte,",
    1,
)
text = text.replace(
    "Sohbet asistanı,\nFinOps’un “herkesin anlayacağı dil” hedefini pratikleştirir;",
    "Sohbet asistanı,\nFinOps’un “herkesin anlayacağı dil” hedefini (FinOps Foundation, 2025) pratikleştirir;",
    1,
)

# Ajanik bölüm: ResearchGate zayıf kaynak → mevcut kurumsal kaynaklar
text = text.replace(
    "yaklaşımını öne çıkarır (ResearchGate, 2024).",
    "yaklaşımını öne çıkarır (IBM, 2025; Invisible Technologies, 2025).",
    1,
)

# Hevner – Giriş’te atıf (Tasarım bilimi) – 1.3 akademik cümle
text = text.replace(
    "proje, kuramsal tartışmayı çalışan bir artefakta bağlayarak Tasarım Bilimi Araştırması geleneğine\n"
    "uygun biçimde hem yöntem hem ürün düzeyinde katkı üretmeyi hedefler.",
    "proje, kuramsal tartışmayı çalışan bir artefakta bağlayarak Tasarım Bilimi Araştırması (DSR) "
    "geleneğine (Hevner ve diğerleri, 2004) uygun biçimde hem yöntem hem ürün düzeyinde katkı "
    "üretmeyi hedefler.",
    1,
)

# Shift-left 6.3
text = text.replace(
    "bu yaklaşım shift-left FinOps çerçevesinde tartışılmaktadır: optimizasyon yalnızca geçmiş faturayı\n"
    "düzeltmek değil,",
    "bu yaklaşım shift-left FinOps çerçevesinde tartışılmaktadır (FinOps Foundation, 2025; Ternary, 2025): "
    "optimizasyon yalnızca geçmiş faturayı\n"
    "düzeltmek değil,",
    1,
)

# ---- Bölümler arası akış (köprü paragraflar) ----
if "Bir önceki bölümde problem, amaç ve kavramsal sınırlar tanıtıldı" not in text:
    text = text.replace(
        "eşzamanlı istekleri verimli karşılamak için asenkron model tercih edilmiştir.\nBÖLÜM II\nKAVRAMSAL",
        "eşzamanlı istekleri verimli karşılamak için asenkron model tercih edilmiştir.\n\n"
        "Bir önceki bölümde problem, amaç, sayıltılar, sınırlılıklar ve temel kavramlar tanıtıldı. "
        "Aşağıdaki bölümde aynı kavramlar; bulut bilişimin tarihsel ve ekonomik bağlamı, FinOps, "
        "israf ve büyük dil modelleri üzerinden literatürle ilişkilendirilerek derinleştirilmektedir.\n\n"
        "BÖLÜM II\nKAVRAMSAL",
    )
if "Bu kuramsal çerçeveden hareketle" not in text:
    text = text.replace(
        "uygulama aşamasını kurumsal kontrol mekanizmalarına bırakır.\n20\nBÖLÜM III\nYÖNTEM",
        "uygulama aşamasını kurumsal kontrol mekanizmalarına bırakır.\n20\n"
        "Bu kuramsal çerçeveden hareketle, üçüncü bölümde DSR (Hevner ve diğerleri, 2004) "
        "kapsamında veri toplama, normalleştirme, analiz ve sistem mimarisi ayrıntılandırılmaktadır.\n\n"
        "BÖLÜM III\nYÖNTEM",
    )
if "Böylece yöntem bölümünde tanımlanan ölçütler" not in text:
    text = text.replace(
        "eşzamanlı yanıt vermeyi dener.\nBÖLÜM IV\nBULGULAR VE YORUM",
        "eşzamanlı yanıt vermeyi dener.\n\n"
        "Böylece yöntem bölümünde tanımlanan veri hattı ve değerlendirme düzeni, aşağıdaki bulgulara "
        "bağlanmaktadır. Dördüncü bölüm, test örneklemine ait niceliksel sonuçları ve yorumu sunar.\n\n"
        "BÖLÜM IV\nBULGULAR VE YORUM",
    )
if "Uygulama ekran görüntüleri bu raporda" not in text:
    text = text.replace(
        "32\nBÖLÜM VI\nSONUÇ, TARTIŞMA VE ÖNERİLER",
        "32\n\n"
        "Bölüm V’te uygulama ekran görüntüleri yer almaktadır (görüntü boyutu ve okunabilirlik, "
        "tez/dönem projesi sunum rehberine göre ayrıca kontrol edilmelidir). "
        "Aşağıdaki bölüm, bulguların bütünsel özeti, tartışma ve önerileri içerir.\n\n"
        "BÖLÜM VI\nSONUÇ, TARTIŞMA VE ÖNERİLER",
    )

# ---- KAYNAKÇA: APA açıklaması + Kerrison + Ternary (shift-left) ----
ins = (
    "KAYNAKÇA\n"
    "Bu çalışmada metin içi atıflar, kaynak türüne göre (yazar, yıl) biçiminde verilmiş; "
    "web kaynaklarında mümkün olduğunda alım tarihi ve URL belirtilmiştir. "
    "Düzen, APA 7. baskı ile uyumludur (American Psychological Association, 2020).\n\n"
    "American Psychological Association. (2020). *Publication manual of the American Psychological Association* "
    "(7. baskı). American Psychological Association.\n\n"
    "Kerrison, P. (2017, Nisan 8). *Pizza as a Service 2.0* [Görsel]. FinOps topluluklarında yazar atfıyla "
    "kullanılan infografi. Orijinal görsel, bulut hizmet modellerinin (IaaS–SaaS) sorumluluk ayrımını "
    "öğretim amaçlı sunar (Bkz. Mell ve Grance, 2011).\n\n"
)
if "American Psychological Association. (2020)" not in text:
    text = text.replace("KAYNAKÇA\nArmbrust", ins + "Armbrust", 1)

# Remove old ResearchGate from list if we no longer cite it in ajan section - still might cite elsewhere; grep
# Keep ResearchGate in bibliography for other potential cites - or remove if unused
if "ResearchGate" in text and "(ResearchGate" not in text.split("KAYNAKÇA")[0]:
    # remove ResearchGate line from KAYNAKÇA only
    text = text.replace(
        "ResearchGate. (2024). LLM-driven autonomous cloud automation agent.\n"
        "https://www.researchgate.net/publication/398896736\n",
        "",
    )

p.write_text(text, encoding="utf-8")
print("odev_tam_hali.txt güncellendi.")
