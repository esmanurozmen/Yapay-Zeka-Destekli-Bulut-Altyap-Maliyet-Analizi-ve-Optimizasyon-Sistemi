# Sunum: Sayısal İfadeler — Slayt Metinleri ve Hocaya Anlatım Notları

Bu dosya, sunum slaytlarına eklenecek **dipnot/kaynak** metinlerini ve her rakam için **30–45 saniyelik** sözlü açıklama notlarını içerir. Metinleri doğrudan PowerPoint / Google Slides’a kopyalayabilirsiniz.

---

## 1) Slayt: Problem — “Yıllık ~200 milyar $ israf” (veya benzeri büyük ölçek)

### Slayta eklenecek ana metin (üst kısım aynı kalabilir)

Altta **küçük puntolu** (8–9 pt) satır:

> **Kaynak çerçevesi:** Küresel israf rakamları tek bir “ölçüm” değil; Flexera, FinOps Foundation ve sektör raporlarında **tanıma bağlı** (ör. kullanılmayan kapasite, aşırı boyutlandırma) raporlanan **büyük ölçekli tahminlerdir.**

İkinci küçük satır (kaynak):

> **Örnek kaynaklar:** Flexera (2025) *State of the Cloud*; FinOps Foundation (2025c) *State of FinOps*; Harness (2025) *FinOps in Focus* basın notu.

*(Kaynakça slaytının veya tez kaynakçanızdaki tam APA satırlarıyla uyumludur.)*

### Hocaya anlatım notu (30–45 sn)

- **Ne anlama geliyor?** Bu rakam **sizin AWS hesabınızdan ölçülen kesin fatura** değildir; endüstrinin “bulutta ciddi oranda verimsizlik/israf” mesajını **sayısal ölçekte** ifade eden **rapor özeti**dir.
- **Nasıl savunursunuz?** “Raporlar israfı şöyle tanımlıyor: … Bu nedenle rakam kurumdan kuruma değişir; burada amaç **literatürdeki ölçeği** göstermek.”

---

## 2) Slayt: Amaç / %40 “tasarruf potansiyeli” bandı

### Slayta eklenecek dipnot

> **Açıklama:** %40 ifadesi **tek bir deney sonucunun garantisi değildir.** FinOps ve maliyet optimizasyonu literatüründe raporlanan **üst düzey senaryolara** benzer şekilde, sistem **insan denetimli ve açıklanabilir önerilerle** bu tür kazanımların **aralığında** hedeflenmektedir.

İsteğe bağlı ikinci satır:

> **Referans çerçevesi:** Kurumsal optimizasyon çalışmalarında ve raporlarda **%20–40 bandına varan** iyileştirme potansiyelleri sıkça tartışılmaktadır (ör. sektör raporları ve FinOps özetleri).

### Hocaya anlatım notu

- **Ne anlama geliyor?** “Sistem %40 kesin tasarruf sağlar” değil; **“Tasarım hedefi ve literatürle uyumlu bir üst band (potansiyel)”** mesajıdır.
- **Nasıl savunursunuz?** “Sonuçlar ortama ve uygulanan aksiyona bağlıdır. Tezde/çalışmada ölçtüğümüz şey **öneri üretimi ve tutarlılık**; gerçekleşen tasarruf **işletme kararı** ile belirlenir.”

---

## 3) Slayt: Bulgular — “~1.500 ABD $ / ay tasarruf potansiyeli”

### Slayta eklenecek dipnot (zorunlu öneri)

> **Tanım:** “Tasarruf potansiyeli”, belirli kaynakların (ör. uzun süre durdurulmuş EC2, bağlı EBS, kullanılmayan Elastic IP vb.) **kapatılması / boyut düşürülme varsayımları** ile Cost Explorer verisinden **üst sınıra yakın** hesaplanan gösterimdir. **Gerçekleşen tasarruf** kurumsal onay, değişiklik penceresi ve risk politikalarına bağlıdır.

İkinci satır:

> **Kanıt türü:** AWS maliyet verisi + önerilen aksiyon listesi (senaryo varsayımları tezde tabloda açıklanmıştır).

### Hocaya anlatım notu

- **Ne anlama geliyor?** Bu, “faturada otomatik 1500 $ kesinti oldu” demek değil; **“Tespit edilen israf kalemleri üzerinden, belirli varsayımlarla hesaplanan olası üst tasarruf”** demektir.
- **Nasıl savunursunuz?** “Maliyet kalemlerini ve varsayımları tabloda gösterdim: hangi kaynak, hangi birim fiyat, hangi kullanım süresi. Rakam **gösterge** niteliğindedir.”

---

## 4) Slayt: Bulgular — “Yapay zeka %93 … (isabet / güven / uyum)”

Önce slayttaki başlığı **ölçülebilir** hale getirin. Aşağıdakilerden **tezde hangisini gerçekten tanımladıysanız** onu kullanın. Hepsi birden yazılmamalı.

### Seçenek A — Şema/çıktı uygunluğu (teknik, savunması kolay)

**Slayt metni örneği:**

> **%93 JSON/şema uyumu:** LLM çıktılarının Pydantic şemasına **geçerli** düşmesi (ör. *n* istek üzerinden).

**Dipnot:**

> **Metrik:** Yapılandırılmış çıktı üretiminde şema doğrulaması (geçerli/geçersiz). Bu metrik **iş mantığı doğruluğu** veya “insan uzmanıyla aynı karar” iddiası değildir.

### Seçenek B — Kural setiyle uyumluluk (sistem tasarımıyla örtüşür)

**Slayt metni örneği:**

> **%93 tutarlılık:** “Yüksek güven” kural çıktıları ile LLM önerilerinin **çakışmayan** yönde örtüşmesi (*pilot örneklem*).

**Dipnot:**

> Pilot örneklem büyüklüğü ve “uyum” tanımı tezde verilmiştir.

### Seçenek C — İnsan değerlendirmesi (küçük örnek, dürüst)

**Slayt metni örneği:**

> **Pilot değerlendirme (14/15):** Örnek vakalarda öneriler **uygulanabilir** bulundu (*küçük örneklem*).

**Dipnot:**

> Genellemenin istatistiksel gücü sınırlıdır; amaç **ekran gösterimi değil**, süreç değerlendirmesidir.

### Hocaya anlatım notu

- **Ne anlama geliyor?** “%93 yapay zeka doğruluğu” tek başına anlamsızdır; **doğruluk neyin doğruluğu** olmalıdır (şema, kural uyumu, pilot kabul).
- **Nasıl savunursunuz?** “Bu yüzde ‘model her şeyi biliyor’ değil; şu ölçütü ölçtük: … Örneklem: … Sınırlılık: …”

---

## 5) (Öneri) Yeni slayt: “Sayıların türleri” — 30 saniyelik güven slaytı

Başlık: **Sayıların dayandığı kanıt türleri**

Madde işaretleri:

1. **Sektör raporu özeti** — küresel ölçek, tanıma bağlı tahmin  
2. **Tasarım hedefi / literatür bandı** — tam olarak “ölçülen sonuç” değil  
3. **Senaryo hesabı** — AWS Cost Explorer + varsayımlar tablosu  
4. **Pilot metrik** — tanımlı ölçüt ve küçük örneklem *(şema uyumu veya kural tutarlılığı)*

Altta tek cümle:

> Bu çalışmada iddia; “tek tuşla %X kesin tasarruf” değil, **görünürlük + açıklanabilir öneri + insan onayı** ile riskleri düşük modernizasyondur.

---

## Hızlı “hile kağıdı”: Hocanın sorabileceği 3 soru ve kısa cevap

| Soru | Kısa cevap |
|------|------------|
| 200 milyar nereden? | Endüstri raporu özetidir; kesin ulusal ölçüm değildir; tanım raporda. |
| %40 başardınız mı? | “Potansiyel/hedef bandı”; ölçülen sonuç senaryoya bağlı; tezde rakamların türü ayrıldı. |
| %93 neyin yüzdesi? | *(Seçtiğiniz A/B/C tanımına göre)* Şema başarısı / pilot kabul / kural tutarlılığı—genel AI doğruluğu iddiası değildir. |

---

## Kaynak satırları (slayt dipnotu için kısa APA biçimi)

Aşağıdaki satırlar sunum dipnotunda kullanılabilir (tam kaynakça ile uyumlu tutun):

- Flexera. (2025). *State of the cloud report 2025*. https://info.flexera.com/CM-REPORT-State-of-the-Cloud  
- FinOps Foundation. (2025c). *State of FinOps 2025: Expanding the scope to cloud+*. https://www.finops.org/insights/state-of-finops/  
- Harness. (2025). *FinOps in focus: Addressing the $44.5B cloud waste problem*. https://www.harness.io/press-and-news/finops-in-focus-report-2025  

*(İsterseniz Datadog “State of cloud costs 2024” raporuna da ekleyebilirsiniz — küresel GPU harcaması bağlamı için.)*

---

**Not:** Slaytlarınızda “%93” ifadesini **mutlaka** yukarıdaki A/B/C’den biriyle yeniden adlandırın; aksi halde hocanın “tanım yok” itirazı kaçınılmazdır.
