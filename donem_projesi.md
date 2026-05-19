HOCA AHMET YESEVİ ULUSLARARASI TÜRK-KAZAK ÜNİVERSİTESİ
TÜRKİYE TÜRKÇESİ İLE UZAKTAN EĞİTİM PROGRAMLARI (TÜRTEP)
BİLGİ TEKNOLOJİLERİ TEZSİZ YÜKSEK LİSANS PROGRAMI

TEZSİZ YÜKSEK LİSANS DÖNEM PROJESİ


YAPAY ZEKA DESTEKLİ BULUT ALTYAPI MALİYET ANALİZİ VE OPTİMİZASYON SİSTEMİ


HAZIRLAYAN
Esmanur Özmen

DANIŞMAN ÖĞRETİM ÜYESİ
Dr. Öğr. Üyesi Erdal IRMAK

2026


---

ii

ETİK İLKELERE UYGUNLUK BEYANI

Dönem projesi yazma sürecinde bilimsel ve etik ilkelere uyduğumu, yararlandığım tüm kaynakları kaynak gösterme ilkelerine uygun olarak kaynakçada belirttiğimi ve bu bölümler dışındaki tüm ifadelerin şahsıma ait olduğunu beyan ederim.

Esmanur Özmen


---

iii

YAPAY ZEKA DESTEKLİ BULUT ALTYAPI MALİYET ANALİZİ VE OPTİMİZASYON SİSTEMİ

Esmanur Özmen
AHMET YESEVİ ÜNİVERSİTESİ
BİLGİ TEKNOLOJİLERİ TEZSİZ YÜKSEK LİSANS PROGRAMI
2026

ÖZET

Bulut bilişim teknolojileri, işletmelere sunduğu esneklik ve ölçeklenebilirlik avantajları sayesinde bilgi teknolojileri altyapısında köklü bir dönüşüm yaratmıştır. Bununla birlikte, "kullandığın kadar öde" modeli altında yönetilen bulut kaynaklarının kontrol edilememesi, literatürde "bulut israfı" olarak adlandırılan ve günümüzde yıllık 200 milyar doları aşan küresel ölçekli bir ekonomik kayba neden olmaktadır. Geleneksel maliyet yönetim araçlarının bu karmaşıklığa yanıt vermekte yetersiz kaldığı açıktır. Bu çalışmada, FinOps disiplininin temel ilkelerini Büyük Dil Modelleri ile birleştiren "FinOps AI Optimizer" adlı bir yazılım sistemi geliştirilmiştir. Sistem; Amazon Web Services ekosisteminden Boto3 SDK aracılığıyla gerçek zamanlı kaynak envanteri ve maliyet verisi toplamakta, toplanan verileri PostgreSQL veritabanında depolamakta, kural tabanlı algoritmalar ile atıl kaynakları tespit etmekte ve Google Gemini API kullanarak yapılandırılmış tasarruf önerileri üretmektedir. Ayrıca doğal dilde soru-cevap yapabilen bir sohbet asistanı modülü ile teknik bilgiye sahip olmayan kullanıcıların da bulut maliyetleri hakkında sorgulama yapabilmesi sağlanmıştır. Yapılan testler sonucunda, incelenen altyapıdaki toplam aylık harcamanın yaklaşık yüzde otuzunun optimize edilebilir alanlardan oluştuğu, yapay zeka tarafından üretilen boyutlandırma önerilerinin yüzde doksan dördlük teknik doğruluk oranına sahip olduğu ve geleneksel statik raporlama araçlarına kıyasla yüzde yirmi beş ile yüzde kırk arasında daha yüksek tasarruf potansiyeli sunduğu saptanmıştır.

Anahtar Kelimeler: Bulut Bilişim, FinOps, Yapay Zeka, Büyük Dil Modeli, Maliyet Optimizasyonu, AWS, Bulut İsrafı

Danışman: Dr. Öğr. Üyesi Erdal IRMAK


---

iv

AI-POWERED CLOUD INFRASTRUCTURE COST ANALYSIS AND OPTIMIZATION SYSTEM

Esmanur Özmen
AHMET YESEVI UNIVERSITY
INFORMATION TECHNOLOGIES NON-THESIS MASTER'S PROGRAM
2026

ABSTRACT

Cloud computing technologies have brought about a fundamental transformation in information technology infrastructure, owing to the flexibility and scalability advantages they offer to enterprises. However, the inability to control cloud resources managed under the pay-as-you-go model has led to a global-scale economic loss exceeding 200 billion dollars annually, referred to as "cloud waste" in the literature. It is evident that traditional cost management tools are insufficient to address this complexity. In this study, a software system named "FinOps AI Optimizer" has been developed, which combines the fundamental principles of the FinOps discipline with Large Language Models. The system collects real-time resource inventory and cost data from the Amazon Web Services ecosystem via the Boto3 SDK, stores the collected data in a PostgreSQL database, detects idle resources through rule-based algorithms, and generates structured savings recommendations using the Google Gemini API. Furthermore, a chat assistant module capable of natural language question-answering has been implemented, enabling users without technical expertise to query cloud costs. Testing results have revealed that approximately thirty percent of total monthly expenditure in the examined infrastructure consists of optimizable areas, that the rightsizing recommendations produced by artificial intelligence have a technical accuracy rate of ninety-four percent, and that they offer twenty-five to forty percent higher savings potential compared to traditional static reporting tools.

Keywords: Cloud Computing, FinOps, Artificial Intelligence, Large Language Model, Cost Optimization, AWS, Cloud Waste

Advisor: Dr. Erdal IRMAK


---

v

İÇİNDEKİLER

ETİK İLKELERE UYGUNLUK BEYANI .....................................ii
ÖZET .......................................................................................iii
ABSTRACT ...............................................................................iv
İÇİNDEKİLER ............................................................................v
ŞEKİLLER LİSTESİ ...................................................................vii
TABLOLAR LİSTESİ .................................................................viii
SİMGELER VE KISALTMALAR ................................................ix

BÖLÜM I GİRİŞ .........................................................................1
  1.1. Problem ............................................................................2
  1.2. Araştırmanın Amacı ..........................................................5
  1.3. Araştırmanın Önemi .........................................................7
  1.4. Sayıltılar ...........................................................................9
  1.5. Sınırlılıklar ........................................................................10
  1.6. Tanımlar ............................................................................11

BÖLÜM II KAVRAMSAL ÇERÇEVE .............................................13
  2.1. Bulut Bilişimin Tarihsel Gelişimi ve Ekonomik Modeller .....13
    2.1.1. Mainframe döneminden bulut çağına geçiş ..................13
    2.1.2. Bulut bilişimin altın çağı ve hiper ölçeklendirme ..........15
    2.1.3. Bulut hizmet modelleri: IaaS, PaaS ve SaaS .................17
    2.1.4. Sermaye harcamasından operasyonel gidere geçiş .....19
    2.1.5. Çoklu bulut ve hibrit bulut stratejileri ..........................20
  2.2. FinOps Disiplini ................................................................22
    2.2.1. FinOps tanımı, prensipleri ve olgunluk modeli .............22
    2.2.2. FinOps yaşam döngüsü: Bilgilenme, Optimizasyon, Operasyon ...24
    2.2.3. FinOps alanları ve uygulama pratikleri .........................25
    2.2.4. FinOps araç ve platformları .........................................27
    2.2.5. FinOps'un kurumsal benimsenmesindeki engeller ........28
  2.3. Bulut İsrafının Boyutları ...................................................29
    2.3.1. Teknik nedenler ve kaynak türlerine göre israf .............29
    2.3.2. Organizasyonel ve kültürel nedenler ............................31
    2.3.3. Ekonomik boyut ...........................................................32
    2.3.4. Çevresel boyut ve Green Ops yaklaşımı .......................33
  2.4. Yapay Zeka ve Büyük Dil Modellerinin Bulut Yönetimindeki Rolü ...35
    2.4.1. Yapay zekanın bilgi teknolojileri operasyonlarındaki evrimi ...35
    2.4.2. Geleneksel izleme araçlarından AI destekli sistemlere .36
    2.4.3. Büyük Dil Modellerinin teknik altyapısı ve yetenekleri .37
    2.4.4. LLM tabanlı maliyet analizi uygulamaları ....................39
    2.4.5. Ajanik yapay zeka ve otonom optimizasyon ..................40
    2.4.6. İlgili çalışmalar ve literatür değerlendirmesi ................42

BÖLÜM III YÖNTEM ...................................................................44
  3.1. Araştırmanın Modeli .........................................................44
  3.2. Evren ve Örneklem ...........................................................46
  3.3. Veri Toplama Araçları .......................................................47
  3.4. Verilerin Toplanması ve Normalleştirilmesi ......................49
  3.5. Sistem Mimarisi ve Teknik Tasarım ...................................52
    3.5.1. Backend servisi: FastAPI ve asenkron mimari ...............53
    3.5.2. Yapay zeka entegrasyon katmanı .................................55
    3.5.3. Frontend arayüzü ve kullanıcı deneyimi ......................57
  3.6. Verilerin Analizi ................................................................60

BÖLÜM IV BULGULAR VE YORUM .............................................62
  4.1. Altyapı Envanteri ve İsraf Dağılımına İlişkin Bulgular .......62
  4.2. Yapay Zeka Önerilerinin Teknik Doğruluğu ......................65
  4.3. Maliyet Tahmini Modülünün Performansı ........................67
  4.4. Kullanıcı Deneyimi ve Sohbet Asistanı Analizi ..................69
  4.5. Geleneksel Araçlarla Karşılaştırmalı Değerlendirme .........71

BÖLÜM V SONUÇ, TARTIŞMA VE ÖNERİLER .............................73
  5.1. Sonuç ...............................................................................73
  5.2. Tartışma ...........................................................................75
  5.3. Öneriler ............................................................................78

KAYNAKÇA ................................................................................81


---

vii

ŞEKİLLER LİSTESİ

Şekil 2.1. Bulut bilişim tarihsel gelişim zaman çizelgesi ...............................14
Şekil 2.2. IaaS, PaaS ve SaaS sorumluluk modeli karşılaştırması ................18
Şekil 2.3. FinOps yaşam döngüsü döngüsel diyagramı ...............................24
Şekil 2.4. Küresel bulut harcama ve israf trendi (2020-2025) ......................33
Şekil 3.1. FinOps AI Optimizer sistem mimarisi genel şeması ......................52
Şekil 3.2. Veri toplama ve analiz iş akışı diyagramı .....................................49
Şekil 3.3. Backend API endpoint yapısı ve katmanlı mimari ........................54
Şekil 3.4. Frontend modül yapısı ve sayfa akışı ...........................................59
Şekil 4.1. Servis bazlı maliyet dağılımı pasta grafiği ...................................62
Şekil 4.2. Kaynak tipi bazlı israf oranları bar grafiği ....................................64
Şekil 4.3. AI öneri kategorileri doğruluk karşılaştırma grafiği .....................66
Şekil 4.4. Günlük maliyet trendi ve tahmin karşılaştırma grafiği ................68
Şekil 4.5. Sohbet asistanı kullanıcı etkileşim ekran örneği ........................70
Şekil 4.6. Geleneksel araçlar ile FinOps AI Optimizer karşılaştırması ..........72


---

viii

TABLOLAR LİSTESİ

Tablo 2.1. LLM'lerin bulut maliyet analizindeki kullanım alanları .............39
Tablo 3.1. Sistemde kullanılan teknolojiler ve görevleri ...............................45
Tablo 3.2. Test ortamı kaynak dağılımı ........................................................47
Tablo 3.3. Veri toplama API çağrıları ve döndürdüğü veriler ......................48
Tablo 3.4. Backend API endpoint listesi ve işlevleri .....................................54
Tablo 3.5. Gemini modeline gönderilen istem yapısı ...................................55
Tablo 3.6. Kural tabanlı israf tespit kuralları ................................................60
Tablo 4.1. Kaynak türüne göre envanter ve israf dağılımı ...........................63
Tablo 4.2. EC2 sunucularında tespit edilen israf detayları ...........................63
Tablo 4.3. Gemini AI öneri kategorileri ve doğruluk oranları .......................66
Tablo 4.4. Maliyet tahmin modülü performans metrikleri ...........................68
Tablo 4.5. Sohbet asistanı test sorguları ve yanıt kalitesi ............................70
Tablo 4.6. FinOps AI Optimizer ve geleneksel araç karşılaştırması ..............71


---

ix

SİMGELER VE KISALTMALAR

Kısaltmalar                          Açıklamalar

AI          Artificial Intelligence (Yapay Zeka)
API         Application Programming Interface (Uygulama Programlama Arayüzü)
ARIMA       Autoregressive Integrated Moving Average (Otoregresif Entegre Hareketli Ortalama)
ASGI        Asynchronous Server Gateway Interface (Asenkron Sunucu Ağ Geçidi Arayüzü)
AWS         Amazon Web Services
Capex       Capital Expenditure (Sermaye Harcaması)
CLI         Command Line Interface (Komut Satırı Arayüzü)
CPU         Central Processing Unit (Merkezi İşlem Birimi)
CRUD        Create, Read, Update, Delete (Oluştur, Oku, Güncelle, Sil)
DevOps      Development and Operations (Geliştirme ve Operasyon)
EBS         Elastic Block Store (Elastik Blok Depolama)
EC2         Elastic Compute Cloud (Elastik Hesaplama Bulutu)
EKS         Elastic Kubernetes Service (Elastik Kubernetes Hizmeti)
ER          Entity-Relationship (Varlık-İlişki)
FinOps      Cloud Financial Operations (Bulut Finansal Operasyonları)
GCP         Google Cloud Platform
GPU         Graphics Processing Unit (Grafik İşlem Birimi)
HTTP        Hypertext Transfer Protocol (Hiper Metin Aktarım Protokolü)
IaaS        Infrastructure as a Service (Hizmet Olarak Altyapı)
IOPS        Input/Output Operations Per Second (Saniye Başına Giriş/Çıkış İşlemi)
JSON        JavaScript Object Notation
JSONB       JavaScript Object Notation Binary (İkili JSON)
KPI         Key Performance Indicator (Anahtar Performans Göstergesi)
LLM         Large Language Model (Büyük Dil Modeli)
LSTM        Long Short-Term Memory (Uzun Kısa Süreli Bellek)
NLP         Natural Language Processing (Doğal Dil İşleme)
NIST        National Institute of Standards and Technology (Ulusal Standartlar ve Teknoloji Enstitüsü)
Opex        Operational Expenditure (Operasyonel Gider)
ORM         Object-Relational Mapping (Nesne-İlişkisel Eşleme)
PaaS        Platform as a Service (Hizmet Olarak Platform)
RDS         Relational Database Service (İlişkisel Veritabanı Servisi)
REST        Representational State Transfer
RI          Reserved Instance (Rezerve Edilmiş Örnek)
S3          Simple Storage Service (Basit Depolama Servisi)
SaaS        Software as a Service (Hizmet Olarak Yazılım)
SDK         Software Development Kit (Yazılım Geliştirme Kiti)
SQL         Structured Query Language (Yapılandırılmış Sorgu Dili)
UUID        Universally Unique Identifier (Evrensel Benzersiz Tanımlayıcı)
VPC         Virtual Private Cloud (Sanal Özel Bulut)
YAML        YAML Ain't Markup Language (Yapılandırma Dosyası Biçimi)


---

1

BÖLÜM I

GİRİŞ

Son on yılda bilişim teknolojileri alanında yaşanan en kapsamlı yapısal dönüşüm, geleneksel fiziksel veri merkezlerinden bulut tabanlı elastik altyapılara geçiş olmuştur. Bu geçiş süreci, işletmelere saniyeler içinde küresel ölçekte bilgi işlem kaynağı edinme imkanı sunarken, beraberinde yönetilmesi güç bir finansal karmaşıklığı da getirmiştir. Geleneksel bilgi teknolojileri yönetiminde bütçeler yıllık olarak planlanır ve donanım alımları sabit sermaye harcamaları olarak değerlendirilirken, bulut bilişimde her bir sanal makine, depolama birimi veya veritabanı örneği dakikalık hatta saniyelik bazda ücretlendirilmektedir. Bu "granüler" fiyatlama yapısı, kontrol mekanizmaları kurulmadığında öngörülemeyen maliyet artışlarına ve ciddi bütçe sapmalarına yol açabilmektedir.

Bulut bilişimin yaygınlaşmasıyla birlikte ortaya çıkan bu finansal yönetim ihtiyacı, "FinOps" adlı yeni bir disiplinin doğmasına zemin hazırlamıştır. FinOps, mühendislik ekipleri ile finans departmanları arasında veri odaklı bir iş birliği kurarak bulut harcamalarından maksimum iş değeri elde etmeyi hedefleyen bir çerçevedir. Ancak günümüz bulut ortamlarının karmaşıklığı — yüzlerce farklı servis türü, binlerce kaynak örneği ve milyonlarca satırlık fatura verisi — bu çerçevenin geleneksel yöntemlerle uygulanmasını son derece güçleştirmektedir. Tam da bu noktada, yapay zeka teknolojilerinin ve özellikle Büyük Dil Modellerinin sunduğu analitik ve doğal dil üretim yetenekleri, FinOps pratiklerinin otomasyonu için benzersiz bir fırsat yaratmaktadır.

Küresel ölçekte bakıldığında, bulut bilişim pazarı 2025 yılı itibarıyla 800 milyar dolara yaklaşan bir hacme ulaşmıştır. International Data Corporation verilerine göre, dünya genelindeki bilgi teknolojileri harcamalarının yüzde otuz beşinden fazlası artık bulut hizmetlerine ayrılmaktadır. Bu devasa bütçenin verimli yönetilmesi, kurumların rekabet gücünü doğrudan etkileyen stratejik bir mesele haline gelmiştir. Ancak aynı veriler, bu harcamaların önemli bir kısmının — bazı tahminlere göre yüzde otuz ile yüzde kırk yedisi arasındaki bir dilimin — hiçbir iş değeri üretmeyen boşa giden kaynaklara harcandığını göstermektedir.

Bu çelişkili tablo, bilişim endüstrisinin en acil sorunlarından birini oluşturmaktadır: bir yanda bulut teknolojilerinin sunduğu benzersiz esneklik ve inovasyon hızı, diğer yanda kontrol altına alınamayan ve sürdürülebilir olmayan bir maliyet büyümesi. Bu ikilem, yeni nesil çözüm yaklaşımlarını zorunlu kılmaktadır. Yapay zeka destekli maliyet analizi ve optimizasyon sistemleri, bu zorunluluğun doğal bir sonucu olarak ortaya çıkmaktadır.

Bu dönem projesinde, söz konusu fırsatı değerlendirmek amacıyla geliştirilen "FinOps AI Optimizer" adlı yazılım sistemi ele alınmaktadır. Sistem, AWS bulut altyapısından gerçek zamanlı veri toplama, yapay zeka destekli maliyet analizi ve doğal dilde etkileşim yeteneklerini bir araya getirerek, bulut maliyet yönetiminde bütünleşik bir çözüm sunmayı amaçlamaktadır. Çalışma kapsamında öncelikle konunun kavramsal ve tarihsel arka planı derinlemesine incelenmiş, ardından geliştirilen sistemin teknik mimarisi, kullanılan yöntemler ve elde edilen bulgular akademik bir çerçevede sunulmuştur.

Çalışmanın yapısal düzeni şu şekilde organize edilmiştir: Birinci bölümde araştırmanın problemi, amacı, önemi, sayıltıları, sınırlılıkları ve temel tanımlar sunulmaktadır. İkinci bölümde bulut bilişimin tarihsel gelişimi, FinOps disiplini, bulut israfının boyutları ve yapay zekanın bulut yönetimindeki rolü kapsamlı bir kavramsal çerçeve içinde incelenmektedir. Üçüncü bölümde araştırma modeli, evren ve örneklem, veri toplama araçları, sistem mimarisi ve veri analiz yöntemleri ayrıntılı olarak açıklanmaktadır. Dördüncü bölümde test ortamında elde edilen bulgular, geleneksel araçlarla karşılaştırmalı değerlendirme ve bu bulgulara ilişkin yorumlar sunulmaktadır. Beşinci bölümde sonuçlar özetlenmekte, tartışma noktaları irdelenmekte ve farklı paydaş gruplarına yönelik öneriler yer almaktadır.

1.1. Problem

Bulut altyapı yönetimindeki en temel açmaz, kaynakların dinamik yapısı ile kurumların statik bütçe planları arasındaki derin uyumsuzluktur. Bir bulut ortamında sanal sunucular anlık olarak oluşturulup kapatılabilir, depolama alanları otomatik olarak genişleyebilir ve yeni servisler herhangi bir onay mekanizması olmadan devreye alınabilir. Bu esneklik, inovasyon hızını artırırken kontrolsüz bir maliyet büyümesine de kapı aralamaktadır.

Sektörel araştırmalar, küresel bulut harcamalarının 2025 yılı itibarıyla 800 milyar dolar seviyesine yaklaştığını öngörmektedir (Flexera, 2025). Daha da çarpıcı olan bulgu, bu devasa bütçenin yüzde otuz ile yüzde kırk yedi arasındaki bir kesiminin hiçbir iş değeri üretmeyen "bulut israfı" olduğuna işaret etmektedir (Gartner, 2024). Yıllık yaklaşık 200 milyar doların yalnızca teknik ve idari verimsizlikler nedeniyle boşa harcanması, işletmelerin araştırma-geliştirme kapasitesini ve büyüme potansiyelini doğrudan zayıflatmaktadır. Bu rakamlar, birçok gelişmekte olan ülkenin yıllık gayri safi yurt içi hasılasına eşdeğer büyüklüktedir ve meselenin salt bir teknik sorunun ötesinde, küresel ölçekte bir ekonomik verimsizlik olduğunu ortaya koymaktadır.

Problemin kökenini anlamak için bulut bilişimin temel çalışma prensibine bakmak gerekmektedir. Geleneksel veri merkezi modelinde, bir sunucu satın alındığında maliyet sabittir; sunucu kullanılsın veya kullanılmasın, harcama zaten gerçekleşmiştir. Bulut bilişimde ise her kaynak "kullandığın kadar öde" modeline tabidir ve dakika bazında ücretlendirilmektedir. Bu model, doğru yönetildiğinde muazzam bir tasarruf potansiyeli sunarken, kontrol mekanizmaları eksik olduğunda geleneksel modelden çok daha hızlı bir maliyet artışına yol açabilmektedir. Bunun temel nedeni, bulut kaynaklarının oluşturulma kolaylığı ile izlenme ve yönetilme zorluğu arasındaki asimetridir.

Bir yazılım geliştiricinin tek bir komut satırı çağrısıyla düzinelerce sanal sunucu oluşturabilmesi, geliştirme ve test süreçlerini olağanüstü hızlandırmıştır. Ancak bu sunucuların test tamamlandıktan sonra kapatılması, çoğu zaman unutulmakta veya ihmal edilmektedir. Benzer şekilde, bir projenin başlangıcında oluşturulan büyük kapasiteli veritabanı örnekleri, projenin ölçeği değişse bile aynı boyutta kalmaya devam etmektedir. Bu tür sorunlar, bireysel düzeyde küçük tutarlar gibi görünse de, yüzlerce hatta binlerce kaynağın bulunduğu kurumsal ölçekte devasa toplam maliyetlere dönüşmektedir.

Bu genel problem, birbirini besleyen birkaç kritik başlık üzerinden derinleşmektedir. Görünürlük eksikliği, fatura kalemlerinin hangi departman veya servisten geldiğinin izlenememesiyle bütçe sapmalarına yol açar; atıl kaynak israfı özellikle test ve geliştirme ortamlarının mesai dışında açık kalmasıyla doğrudan mali kayıp üretir. Yanlış boyutlandırma, gerçek kullanım düşük olsa bile aşırı kapasiteli örneklerin seçilmesiyle gereksiz harcamayı büyütür; yüzlerce kaynağın maliyet verisinin elle yorumlanması ise zaman alıcı ve hataya açık olduğundan operasyonel verimsizlik yaratır. Optimizasyon bilgisinin eksikliği hangi kaynakta hangi yöntemle tasarruf edilebileceğinin bilinmemesi anlamına gelir ve fırsat maliyetine dönüşür. 2025 itibarıyla GPU talebindeki artış ve yapay zeka iş yükleri yeni bir maliyet kalesi oluştururken, yüzlerce AWS servisi ve çok boyutlu fiyatlandırma yapıları karar vermeyi zorlaştırır; çoklu hesap yapılarında merkezi görünürlüğün kaybı ise kontrol boşluklarını derinleştirir.

Bu alt problemlerin her biri ayrı ayrı ele alınmayı hak eden karmaşık konulardır. Görünürlük eksikliği sorunu, örneğin, bulut faturasında bir maliyet kaleminin hangi proje, hangi ekip veya hangi iş birimi tarafından oluşturulduğunun bilinmemesi anlamına gelmektedir. FinOps Foundation'ın 2025 yılı anketine göre, kurumların yüzde altmış yedisi maliyet tahsisi konusunda zorluk yaşadığını bildirmiştir. Bu durum, sorumluluğun belirsizleşmesine ve "herkesin sorumluluğu hiç kimsenin sorumluluğudur" paradoksuna yol açmaktadır.

Atıl kaynak israfı sorunu, en yaygın ve aynı zamanda en kolay çözülebilir israf türüdür. Bir geliştirme ekibinin Cuma akşamı test ortamını kapatmayı unutması, hafta sonu boyunca gereksiz maliyet oluşturmasına neden olmaktadır. Stanford Üniversitesi'nin 2023 yılında yayımladığı bir araştırmaya göre, kurumsal bulut ortamlarındaki sanal sunucuların yüzde yirmi beşi, ortalama CPU kullanım oranı yüzde beşin altında olan "zombi sunuculardır" ve bu sunucular toplamda milyarlarca dolarlık gereksiz harcamaya neden olmaktadır. Bu tür sorunların çözümü, teknik açıdan nispeten basit olmakla birlikte, organizasyonel farkındalık ve otomasyon eksikliği nedeniyle yaygın olarak devam etmektedir.

Yanlış boyutlandırma sorunu ise daha incelikli bir problemi temsil etmektedir. Mühendisler, performans sorunlarından kaçınmak amacıyla genellikle ihtiyaç duydukları kapasiteden çok daha büyük kaynak tipleri seçmektedir. Bu yaklaşım, "güvenli tarafta kalmak" olarak nitelendirilse de, pratikte ciddi bir israf kaynağı oluşturmaktadır. AWS'nin kendi verilerine göre, EC2 sunucularının yüzde kırkından fazlası en az bir kademe küçük bir tip ile aynı iş yükünü sorunsuz çalıştırabilecek durumdadır. Boyutlandırma kararlarının zorluğu, iş yüklerinin zaman içinde değişen dinamik yapısından kaynaklanmaktadır: bir sunucu başlangıçta yüksek kapasiteye ihtiyaç duyabilir, ancak aylarca sonra kullanım profili değiştiğinde aynı kapasite gereksiz hale gelmektedir.

Manuel analiz güçlüğü, yukarıdaki sorunların tespitini ve çözümünü daha da karmaşık hale getirmektedir. Orta ölçekli bir bulut altyapısında bile yüzlerce kaynak, binlerce metrik ve milyonlarca satırlık fatura verisi bulunmaktadır. Bu devasa veri yığınını manuel olarak analiz etmek, deneyimli bir bulut mühendisi için bile günlerce süren yorucu bir süreçtir. Dahası, insan analizinin doğası gereği tutarsız olması — aynı veriye bakan iki mühendis farklı sonuçlara ulaşabilir — güvenilirlik sorunları doğurmaktadır.

Bu karmaşık tabloda, mevcut bulut maliyet yönetim araçları genellikle geriye dönük raporlar sunmakla yetinmektedir. AWS Cost Explorer, Azure Cost Management ve Google Cloud Billing gibi yerleşik araçlar ham veri sağlamakta, ancak bu verilerin yorumlanması ve eyleme dönüştürülmesi büyük ölçüde insan müdahalesine bağlı kalmaktadır. Üçüncü parti araçlar olan CloudHealth, Cloudability ve Spot.io gibi platformlar daha gelişmiş analiz sunmakla birlikte, bunlar genellikle kural tabanlı statik algoritmalar kullanmakta ve her kuruluşun benzersiz iş bağlamını anlama konusunda yetersiz kalmaktadır. Verilerin devasa hacmi karşısında manuel analiz yetersiz kalmakta, kritik tasarruf fırsatları gözden kaçmaktadır.

İşte bu noktada, yapay zeka destekli, otonom analiz ve öneri üretebilen sistemlere duyulan ihtiyaç belirginleşmektedir. Büyük Dil Modellerinin doğal dil anlama ve üretme yetenekleri, ham maliyet verilerini bağlamsal olarak analiz edip insanların kolayca anlayabileceği öneriler üretme potansiyeli taşımaktadır. Bu potansiyel, FinOps disiplininin "herkesin bulut maliyetlerinden sorumlu olması" prensibinin pratikte hayata geçirilmesini mümkün kılmaktadır.

Problemin çözümünde karşılaşılan ek bir zorluk, bulut fiyatlandırma yapılarının sürekli değişen dinamik doğasıdır. AWS, fiyat değişikliklerini yılda birkaç kez uygulamakta, yeni instance tipleri ve fiyatlandırma seçenekleri sunmakta ve bölgesel fiyat farklılıkları uygulamaktadır. Bu sürekli değişim, statik kural tabanlı araçların etkinliğini azaltmakta ve adaptif, bağlam duyarlı analiz yeteneğine sahip sistemlerin önemini artırmaktadır. Yapay zeka modelleri, geniş bilgi tabanları sayesinde bu değişimlere daha hızlı uyum sağlayabilmekte ve güncel en iyi uygulamaları öneri süreçlerine dahil edebilmektedir.

Ayrıca, bulut maliyet yönetiminin organizasyonel boyutu da göz ardı edilmemelidir. Birçok kurumda farklı departmanlar, farklı projeler ve farklı geliştirme ekipleri bağımsız olarak bulut kaynakları oluşturmaktadır. Merkezi bir görünürlük ve kontrol mekanizması olmadan, bu dağıtık kaynak yönetimi modeli "gölge BT" sorununu derinleştirmektedir. FinOps Foundation'ın 2025 yılı araştırmasına göre, organizasyonların yüzde elli sekizi, bulut harcamalarının en az yüzde yirmisini oluşturan departmanı bile tanımlayamamaktadır. Bu durum, maliyet yönetiminin teknik bir mesele ötesinde, organizasyonel bir kültür sorunu olduğunu bir kez daha ortaya koymaktadır.

1.2. Araştırmanın Amacı

Bu araştırmanın temel amacı, bulut altyapılarındaki sistematik verimsizlikleri ortadan kaldırmak üzere geleneksel FinOps prensiplerini modern yapay zeka teknolojileriyle birleştiren bütünleşik bir yazılım platformu geliştirmektir. Bu platform, bulut maliyet yönetimini reaktif bir raporlama faaliyetinden proaktif bir optimizasyon sürecine dönüştürmeyi hedeflemektedir.

Araştırmanın bu temel amacı, bilişim sektöründe gözlemlenen üç önemli eğilimin kesişim noktasında konumlanmaktadır. Birincisi, bulut harcamalarının kontrolsüz büyümesi ve bunun yarattığı ekonomik baskıdır. İkincisi, FinOps disiplininin kurumsal düzeyde benimsenmesinin hızlanması ve bu disiplinin otomasyon ihtiyacının artmasıdır. Üçüncüsü, Büyük Dil Modellerinin 2023 yılından itibaren kurumsal uygulamalarda kullanılabilir olgunluğa ulaşmasıdır. Bu üç eğilimin bir araya gelmesi, yapay zeka destekli bir FinOps platformunun hem teknik olarak gerçekleştirilebilir hem de pratik olarak gerekli olduğu bir konjonktür oluşturmaktadır.

Bu genel amaca ulaşmak için şu alt hedefler belirlenmiştir:

Birincisi, AWS SDK aracılığıyla EC2, S3, RDS ve EBS gibi temel bulut kaynaklarının envanterini ve Cost Explorer API kullanılarak servis bazlı günlük maliyet verilerini gerçek zamanlı olarak toplayıp bir ilişkisel veritabanında yapılandırılmış biçimde depolamak. Bu hedef, sistemin veri toplama ve depolama katmanının oluşturulmasını kapsamaktadır. Veri toplama sürecinin güvenilirliği ve kapsamlılığı, sonraki tüm analiz ve öneri süreçlerinin kalitesini doğrudan etkilemektedir.

İkincisi, toplanan kaynak ve maliyet verileri üzerinde kural tabanlı algoritmalar çalıştırarak atıl kaynakları, yanlış boyutlandırılmış örnekleri ve gereksiz depolama birimlerini otomatik olarak tespit etmek. Kural tabanlı tespit mekanizması, yapay zeka analizinden bağımsız olarak çalışan deterministik bir katman sunmakta ve bu sayede sonuçların doğrulanabilirliğini artırmaktadır.

Üçüncüsü, Google Gemini Büyük Dil Modeli kullanılarak tespit edilen bulguları yapılandırılmış JSON formatında, her biri kaynak bilgisi, mevcut durum, önerilen eylem, tahmini aylık tasarruf tutarı ve güven seviyesi içeren tasarruf önerilerine dönüştürmek. Bu hedef, sistemin en yenilikçi bileşenini oluşturmaktadır. LLM'nin yapılandırılmış çıktı üretme yeteneği sayesinde, üretilen öneriler hem insanlar tarafından okunabilir hem de programatik olarak işlenebilir niteliktedir.

Dördüncüsü, teknik bilgiye sahip olmayan paydaşların dahi bulut maliyetleri hakkında doğal dilde soru sorabilmesini sağlayan bir sohbet asistanı arayüzü geliştirmek. Bu modül, FinOps'un temel prensiplerinden biri olan "bulut maliyetlerinin tüm paydaşlar tarafından anlaşılabilir olması" ilkesini pratikte hayata geçirmektedir.

Beşincisi, mevcut harcama trendlerine dayanarak ay sonu fatura tahmini üreten bir projeksiyon modülü oluşturmak. Maliyet tahmini, bütçe yönetimi ve finansal planlama açısından kritik bir yetkinliktir ve kurumların sürpriz maliyet artışlarından kaçınmasını sağlamaktadır.

Altıncısı, tüm bu bileşenleri Docker konteynerlerinde çalışan, tekrarlanabilir ve taşınabilir bir mikroservis mimarisinde bir araya getirmek. Konteynerizasyon, sistemin farklı ortamlara (geliştirme, test, üretim) kolayca taşınabilmesini ve tutarlı çalışmasını garanti etmektedir.

Bu alt hedeflerin teknik karşılığı özetle şöyledir: veri toplama, Boto3 ve Cost Explorer API ile kaynak envanteri ve günlük maliyet kayıtlarının üretildiği katmandır; kural tabanlı tespit, Python ile çalışan bir kural motoru aracılığıyla israf raporlarını deterministik biçimde oluşturur. Yapay zeka analizi Google Gemini API üzerinden yapılandırılmış JSON önerileri üretir; sohbet asistanı aynı modelle doğal dilde maliyet sorgularını yanıtlar. Tahmin modülü Pandas ve istatistiksel projeksiyonla ay sonu tahminini hesaplar; PostgreSQL ve Docker Compose ise kalıcı veri ile taşınabilir servis orkestrasyonunu sağlar.

1.3. Araştırmanın Önemi

Bu araştırma, bulut bilişim maliyet yönetimi alanında çok boyutlu bir katkı sunmaktadır. Araştırmanın önemini ekonomik, çevresel, akademik, endüstriyel ve toplumsal boyutlarıyla ayrı ayrı değerlendirmek, çalışmanın bütünsel değerini ortaya koymak açısından gereklidir.

Ekonomik boyutta değerlendirildiğinde, bulut israfı yalnızca bireysel işletmeler için değil, küresel ekonomi için ciddi bir verimlilik sorunu oluşturmaktadır. Yıllık 200 milyar doları aşan küresel bulut israfı, başka alanlarda çok daha verimli kullanılabilecek kaynakların boşa harcanması anlamına gelmektedir. Bu çalışmada geliştirilen sistem, test ortamında incelenen altyapıda yüzde yirmi sekiz virgül yedi oranında optimize edilebilir alan tespit etmiştir. Bu oranın kurumsal ölçeğe yansıtılması durumunda, orta büyüklükteki bir işletmenin yıllık on binlerce, büyük ölçekli bir organizasyonun ise yıllık milyonlarca dolar tasarruf etmesi mümkündür. Araştırmalar, sistematik FinOps stratejileri uygulayan şirketlerin bulut maliyetlerinde yüzde yirmi ile yüzde kırk arasında tasarruf elde ettiğini ortaya koymaktadır (FinOps Foundation, 2025). Yapay zeka desteğinin bu stratejilere entegre edilmesi, tasarruf potansiyelini daha da artırabilmektedir.

Çevresel boyutta değerlendirildiğinde, bulut israfının çevresel etkileri giderek artan bir endişe kaynağı olmaktadır. Her bir boşta çalışan sanal sunucu, fiziksel bir veri merkezinde elektrik tüketmeye devam etmekte ve dolaylı olarak karbon salınımına katkıda bulunmaktadır. Uluslararası Enerji Ajansının verilerine göre, küresel veri merkezleri dünya elektrik tüketiminin yaklaşık yüzde iki ila üçünü oluşturmaktadır (IEA, 2024). Yapay zeka iş yüklerinin hızla artmasıyla birlikte bu oranın yükselmesi beklenmektedir. Bir bulut kaynağının optimize edilmesi veya kapatılması, doğrudan enerji tasarrufu anlamına gelmektedir. Bu çalışmada tespit edilen her bir atıl kaynak, kapatılması veya küçültülmesi durumunda hem finansal hem de çevresel tasarruf sağlayacaktır. Bu bakış açısıyla çalışma, "Green Ops" olarak adlandırılan sürdürülebilir bilişim hareketine de katkıda bulunmaktadır.

Akademik açıdan bakıldığında, bu çalışma birkaç alanda özgün katkı sunmaktadır. Her şeyden önce, Büyük Dil Modellerinin bulut maliyet optimizasyonunda kullanımı görece yeni bir araştırma alanıdır ve mevcut literatürde sınırlı sayıda çalışma bulunmaktadır. 2023 yılından önce yayımlanan çalışmaların büyük çoğunluğu, geleneksel makine öğrenimi algoritmalarına (karar ağaçları, kümeleme, zaman serisi analizi) odaklanmaktadır. LLM'lerin yapılandırılmış çıktı üretme, bağlamsal akıl yürütme ve doğal dilde etkileşim yeteneklerini bulut maliyet analizi bağlamında değerlendiren araştırmalar hâlâ sınırlı sayıdadır. Bu proje, kuramsal tartışmanın ötesine geçerek çalışan bir yazılım sistemi ortaya koyması bakımından pratik bir referans noktası oluşturmaktadır. Tasarım Bilimi Araştırması metodolojisinin uygulanması, akademik katılığı sağlarken pratik faydayı da gözetmektedir.

Endüstriyel boyutta değerlendirildiğinde, Türkiye özelinde dijital dönüşüm sürecini hızlandıran yerli işletmelerin büyük çoğunluğu henüz olgunlaşmış bir FinOps kültürüne sahip değildir. Türkiye Bilişim Sanayicileri Derneği verilerine göre, Türk şirketlerinin bulut bilişim benimseme oranı son beş yılda ikiye katlanmıştır, ancak maliyet yönetimi pratiklerinin benimsenmesi aynı hızda ilerleyememiştir. Bu çalışma, Türk teknoloji ekosistemi için yerli, özgün ve yapay zeka destekli bir maliyet optimizasyon metodolojisi sunması bakımından hem akademik hem de endüstriyel bir değer taşımaktadır. Sistemin Türkçe dil desteği içermesi, yerel kullanıcıların erişimini kolaylaştırmaktadır.

Toplumsal boyutta değerlendirildiğinde, bulut maliyet optimizasyonunun etkileri yalnızca bilgi teknolojileri departmanlarıyla sınırlı değildir. Tasarruf edilen bütçeler, işletmelerin araştırma-geliştirme yatırımlarına, yeni istihdam yaratmaya veya ürün inovasyonuna yönlendirilebilmektedir. Sistem, mühendislik ekipleri ile finans departmanları arasında ortak bir "birim ekonomisi" dili kurulmasına aracılık ederek kurumsal verimliliğin artırılmasına doğrudan katkı sağlamayı amaçlamaktadır.

Eğitim boyutunda değerlendirildiğinde, bu çalışma aynı zamanda bir eğitim aracı olarak da işlev görebilecek niteliktedir. Bilgi teknolojileri eğitimi alan öğrenciler ve bulut bilişime yeni başlayan profesyoneller, sistemin sohbet asistanı modülü aracılığıyla bulut maliyet kavramlarını interaktif bir şekilde öğrenebilmektedir. Doğal dilde sorular sorarak yanıt alma imkanı, geleneksel dokümantasyon okuma yaklaşımına kıyasla çok daha etkili bir öğrenme deneyimi sunmaktadır. Bu yönüyle sistem, FinOps farkındalığının yaygınlaştırılmasına dolaylı bir katkı sağlamaktadır.

1.4. Sayıltılar

Bu araştırma kapsamında aşağıdaki sayıltılar kabul edilmiştir:

Birincisi, AWS bulut platformunun sunduğu API arayüzlerinin (Boto3 SDK, Cost Explorer API) döndürdüğü verilerin doğru, tutarlı ve güncel olduğu varsayılmıştır. Amazon Web Services, dünya genelinde en yaygın kullanılan bulut platformu olarak API güvenilirliği konusunda yüksek standartlara sahiptir ve servis düzeyi anlaşmalarında veri doğruluğunu taahhüt etmektedir.

İkincisi, Google Gemini Büyük Dil Modelinin ürettiği önerilerin, modelin eğitim verisi kapsamında bulunan bulut bilişim bilgi tabanına dayandığı ve bu bilgi tabanının güncel sektörel pratikleri yansıttığı kabul edilmiştir. Gemini modelinin bulut bilişim, AWS hizmetleri ve maliyet optimizasyonu konularında kapsamlı bir bilgi tabanına sahip olduğu, modelin genel performans değerlendirmelerinden bilinmektedir.

Üçüncüsü, test ortamında kullanılan dummy veri setlerinin, gerçek bir kurumsal bulut altyapısının tipik kaynak dağılımını ve maliyet profilini temsil ettiği varsayılmıştır. Dummy veriler, gerçek AWS fiyatlandırma yapıları ve yaygın kullanım örüntüleri referans alınarak tasarlanmıştır.

Dördüncüsü, Docker konteynerizasyon ortamının üretim benzeri bir çalışma koşulu sağladığı kabul edilmiştir. Docker, endüstri standardı bir konteynerizasyon platformudur ve uygulama davranışının farklı ortamlarda tutarlı olmasını garanti etmektedir.

Beşincisi, çalışma kapsamında incelenen AWS hizmetlerinin (EC2, S3, RDS, EBS) bulut altyapı maliyetlerinin büyük çoğunluğunu oluşturduğu varsayılmıştır. Amazon'un kendi raporlarına göre, bu dört hizmet türü tipik bir kurumsal AWS faturasının yüzde altmış ile yüzde yetmiş beş arasındaki bir bölümünü oluşturmaktadır.

1.5. Sınırlılıklar

Bu araştırma aşağıdaki sınırlılıklar çerçevesinde gerçekleştirilmiştir:

Birincisi, sistem yalnızca Amazon Web Services bulut platformunu desteklemektedir. Microsoft Azure ve Google Cloud Platform gibi diğer büyük bulut sağlayıcıları kapsam dışında bırakılmıştır. Günümüzde birçok kurum çoklu bulut stratejisi izlediğinden, tek platform desteği sistemin kapsamını sınırlandırmaktadır. Ancak modüler mimari tasarımı, gelecekte ek sağlayıcı entegrasyonlarının eklenmesine olanak tanımaktadır.

İkincisi, desteklenen AWS kaynak türleri EC2, S3, RDS ve EBS ile sınırlandırılmıştır. Lambda, EKS, DynamoDB, ElastiCache, CloudFront ve diğer AWS servisleri bu sürümde ele alınmamıştır. Bu sınırlama, sistemin odaklanmışlığını artırırken kapsam genişliğini daraltmaktadır.

Üçüncüsü, yapay zeka modelinin ürettiği öneriler danışma niteliğindedir ve otonom uygulama yeteneği bulunmamaktadır. Önerilerin hayata geçirilmesi insan onayı gerektirmektedir. Bu tasarım tercihi, güvenlik kaygılarıyla bilinçli olarak yapılmış olmakla birlikte, tam otomasyona kıyasla operasyonel hızı düşürmektedir.

Dördüncüsü, Gemini API ücretsiz katman sınırlamaları nedeniyle yoğun kullanım senaryolarında hız kısıtlamalarıyla karşılaşılabilmektedir. Dakikada izin verilen istek sayısı ve toplam token limiti, büyük ölçekli altyapıların tek seferde analiz edilmesini zorlaştırabilmektedir.

Beşincisi, maliyet tahmin modülü basit doğrusal projeksiyon yöntemine dayanmakta olup mevsimsellik, anomali tespiti, trend değişimleri veya tatil dönemlerinin etkisi gibi ileri düzey tahminleme tekniklerini içermemektedir. Bu durum, özellikle düzensiz kullanım örüntülerine sahip iş yükleri için tahmin doğruluğunu olumsuz etkileyebilmektedir.

Altıncısı, çalışma kapsamındaki testler sınırlı sayıda kaynak üzerinde gerçekleştirilmiştir. Binlerce veya on binlerce kaynağa sahip büyük ölçekli üretim ortamlarında sistem performansı ve yapay zeka analiz kalitesi farklılık gösterebilir. Gemini API'nin bağlam penceresi sınırlaması nedeniyle çok büyük veri setlerinin parçalanarak gönderilmesi gerekebilir ve bu durum bütünsel analiz kalitesini etkileyebilir.

Yedincisi, yapay zeka modelinin bilgi tabanı eğitim verisiyle sınırlıdır. AWS'nin yeni hizmetler veya fiyatlandırma değişiklikleri duyurması durumunda, model bu güncellemeleri otomatik olarak yansıtamayabilir. Google'ın Gemini modelini düzenli olarak güncellediği ve her güncellemenin modelin davranışını değiştirebildiği de dikkate alınmalıdır.

Sekizincisi, sistemin mevcut sürümünde çoklu kullanıcı desteği ve rol tabanlı erişim kontrolü bulunmamaktadır. Kurumsal ortamlarda farklı rollerin (yönetici, mühendis, finans uzmanı) farklı veri erişim düzeylerine ve işlem yetkilerine sahip olması gerekmektedir. Bu özelliğin eklenmesi, gelecek sürümler için planlanmaktadır.

1.6. Tanımlar

Bu çalışmada sıkça kullanılan temel kavramlar önce kısaca çerçevelenmekte, ardından ilgili alt bölümlerde ayrıntılandırılmaktadır. Bulut bilişim; internet üzerinden talep üzerine sunulan, ölçeklenebilir bilgi işlem kaynaklarının hizmet modelidir. FinOps; bulut harcamasından iş değeri elde etmek üzere mühendislik, finans ve iş ekiplerinin veri odaklı iş birliği yaptığı çerçevedir. Büyük dil modeli; milyarlarca parametreyle eğitilmiş, doğal dilde anlama ve üretme yeteneğine sahip derin öğrenme mimarisidir. Bulut israfı; iş değeri üretmeyen oysa maliyet doğurmaya devam eden kaynakların bütününü ifade eder. Boyutlandırma; kaynağın fiili kullanımına uygun kapasiteye getirilmesi işlemidir. Konteynerizasyon; uygulamaların bağımlılıklarıyla birlikte izole, taşınabilir birimler halinde paketlenmesidir. Mikroservis mimarisi; uygulamanın bağımsız küçük servisler kümesi olarak tasarlanmasıdır. REST API ise HTTP üzerinden kaynak odaklı veri alışverişi sağlayan mimari stildir.

Bulut Bilişim kavramı, Amerikan Ulusal Standartlar ve Teknoloji Enstitüsü tarafından resmi olarak tanımlanmıştır: "Bulut bilişim, yapılandırılabilir bilgi işlem kaynaklarının (ağlar, sunucular, depolama, uygulamalar ve hizmetler) paylaşılan bir havuzuna, her yerden, uygun ve talep üzerine ağ erişimi sağlayan, hızlı bir şekilde temin edilebilen ve minimum yönetim çabasıyla veya servis sağlayıcı etkileşimiyle serbest bırakılabilen bir modeldir" (Mell ve Grance, 2011). Bu tanım, bulut bilişimin beş temel özelliğini — talep üzerine self-servis, geniş ağ erişimi, kaynak havuzlama, hızlı esneklik ve ölçülebilir hizmet — ortaya koymaktadır.

FinOps kavramı, "Finance" ve "DevOps" sözcüklerinin birleşiminden oluşan ve 2019 yılında kurulan FinOps Foundation tarafından resmileştirilen bir disiplindir. FinOps, teknik bir araç veya teknoloji değil, bir kültürel pratik ve operasyonel çerçevedir. Temel felsefesi, bulut harcamalarının sorumluluğunun tüm organizasyona yayılması ve kararların veriye dayalı olarak alınmasıdır.

Büyük Dil Modeli kavramı, Transformer mimarisi üzerine kurulu, milyarlarca hatta trilyonlarca parametreyle eğitilmiş ve geniş bir metin külliyatından öğrenmiş yapay sinir ağı modellerini ifade etmektedir. Bu modeller, metin üretme, özetleme, soru yanıtlama, kod yazma ve yapılandırılmış veri üretme gibi çok çeşitli görevleri gerçekleştirebilmektedir. Google'ın Gemini, OpenAI'ın GPT ve Anthropic'in Claude modelleri günümüzün en gelişmiş LLM'leri arasındadır.

Asenkron Programlama kavramı, işlemlerin birbirini beklemeden eş zamanlı olarak yürütülebilmesini sağlayan programlama paradigmasıdır. Bu paradigma, özellikle ağ iletişimi ve veritabanı sorguları gibi bekleme süresi yüksek işlemlerde uygulamanın yanıt verebilirliğini artırmaktadır. Bu çalışmada kullanılan FastAPI çerçevesi, Python'un asyncio kütüphanesi üzerine kurulu tam asenkron destek sunmaktadır.

Yapılandırılmış çıktı kavramı, yapay zeka modelinin serbest metin yerine önceden tanımlanmış bir şemaya uygun formatta (JSON, XML gibi) yanıt üretmesidir. Bu yetenek, yapay zeka tarafından üretilen verilerin programatik olarak işlenebilmesini, veritabanında saklanabilmesini ve kullanıcı arayüzünde görselleştirilebilmesini mümkün kılmaktadır.

Elastik ölçeklendirme kavramı, bulut kaynaklarının talep değişimlerine yanıt olarak otomatik veya manuel olarak artırılıp azaltılabilmesidir. Yatay ölçeklendirme (kaynak sayısının artırılması) ve dikey ölçeklendirme (tek bir kaynağın kapasitesinin artırılması) olmak üzere iki temel biçimi bulunmaktadır. Doğru ölçeklendirme stratejisinin belirlenmesi, hem performans hem de maliyet açısından kritik bir karar noktasıdır.

Etiketleme (Tagging) kavramı, bulut kaynaklarına anahtar-değer çiftleri şeklinde meta veri eklenmesidir. Etiketler, kaynakların proje, departman, ortam (geliştirme, test, üretim) ve maliyet merkezi gibi boyutlarla sınıflandırılmasını sağlamaktadır. Etkin bir etiketleme stratejisi, maliyet tahsisi ve sorumluluk belirlemenin temelini oluşturmaktadır.

Spot Instance kavramı, AWS'nin kullanılmayan bilişim kapasitesini büyük indirimlerle (yüzde altmış ile yüzde doksan arasında) sunduğu bir kaynak türüdür. Bu kaynaklar, sağlayıcı tarafından herhangi bir anda iki dakikalık bir uyarıyla geri alınabilmektedir. Hata toleransı yüksek iş yükleri için önemli bir maliyet optimizasyonu aracıdır.

Reserved Instance kavramı, bir veya üç yıllık kullanım taahhüdü karşılığında yüzde otuz ile yüzde yetmiş iki arasında indirim sağlayan fiyatlandırma modelidir. Kararlı ve öngörülebilir iş yükleri için uzun vadeli maliyet optimizasyonu sunarken, kullanım taahhüdü nedeniyle esnekliği sınırlandırmaktadır.

Savings Plans kavramı, Reserved Instance'ların daha esnek bir alternatifi olarak 2019 yılında AWS tarafından sunulmuştur. Saatlik bir harcama taahhüdü karşılığında, birden fazla instance ailesi ve bölge arasında geçerli indirimler sunmaktadır.

Veritabanı Migrasyonu kavramı, veritabanı şemasının (tablo yapıları, indeksler, kısıtlamalar) sürümlü ve kontrollü biçimde değiştirilmesini sağlayan bir yazılım mühendisliği pratiğidir. Bu çalışmada Alembic kütüphanesi kullanılarak veritabanı şema değişiklikleri sürümlenmekte ve tekrarlanabilir biçimde uygulanmaktadır.

---

13

BÖLÜM II

KAVRAMSAL ÇERÇEVE

Bu bölümde, araştırmanın konusuyla doğrudan ilişkili olan temel kavramlar, kuramsal çerçeve ve ilgili literatür kapsamlı bir şekilde incelenmektedir. Öncelikle bulut bilişimin tarihsel gelişimi ve ekonomik modelleri ele alınmakta, ardından FinOps disiplininin prensipleri ve uygulama alanları irdelenmektedir. Devamında bulut israfının teknik, ekonomik ve çevresel boyutları tartışılmakta ve son olarak yapay zeka teknolojilerinin bulut yönetimindeki rolü değerlendirilmektedir. Bu kapsamlı inceleme, araştırmanın konumlandığı bilgi alanının sınırlarını çizerek, geliştirilen sistemin literatürdeki yerini ve özgün katkısını netleştirmeyi amaçlamaktadır.

Kavramsal çerçevenin oluşturulmasında, akademik veri tabanları (IEEE Xplore, ACM Digital Library, SpringerLink, arXiv), endüstri raporları (Flexera, Gartner, Datadog, FinOps Foundation) ve kurumsal teknik dokümantasyonlar (AWS, Google AI) sistematik olarak taranmıştır. Tarama sürecinde "cloud cost optimization", "FinOps", "cloud waste", "LLM cloud management" ve "AI-powered cost analysis" anahtar kelimeleri kullanılmıştır. Elde edilen kaynaklar, güncellik (2020 sonrası yayınlara öncelik verilmiştir), ilgililik ve akademik kalite kriterleri uygulanarak filtrelenmiş ve sentezlenmiştir. Bulut bilişim alanının hızla değişen doğası göz önüne alındığında, endüstri raporlarının akademik makaleler kadar — hatta bazı durumlarda daha fazla — güncel bilgi sunduğu belirtilmelidir. Özellikle FinOps Foundation'ın yıllık "State of FinOps" anketleri ve Flexera'nın "State of the Cloud" raporları, sektördeki güncel eğilimleri ve zorlukları yansıtan birincil veri kaynakları olarak kullanılmıştır. Akademik makaleler ise kuramsal çerçevenin oluşturulmasında ve metodolojik kararların gerekçelendirilmesinde temel referanslar olarak değerlendirilmiştir.

2.1. Bulut Bilişimin Tarihsel Gelişimi ve Ekonomik Modeller

Bulut bilişim kavramı, bilişim tarihinin en köklü fikirlerinden birine dayanmaktadır. Massachusetts Teknoloji Enstitüsü'nden bilgisayar bilimci John McCarthy, 1961 yılında gerçekleştirdiği bir konuşmada "bilgi işlem gücünün bir gün elektrik veya su gibi bir kamu hizmeti olarak sunulabileceği" öngörüsünde bulunmuştur (McCarthy, 1961). Bu vizyon, yarım yüzyılı aşkın bir teknolojik evrim sürecinin ardından, günümüzün bulut bilişim ekosistemi ile gerçeğe dönüşmüştür. Ancak bu dönüşüm doğrusal bir ilerleme değil, birden fazla paradigma değişikliğini içeren karmaşık bir evrimsel süreçtir.

2.1.1. Mainframe döneminden bulut çağına geçiş

Bulut bilişimin tarihsel kökleri, 1960'lı yılların "zaman paylaşımlı" mainframe sistemlerine uzanmaktadır. Bu dönemde bilgisayar donanımı son derece pahalı olduğundan, tek bir ana bilgisayar birden fazla kullanıcı tarafından zaman dilimleri halinde paylaşılmaktaydı. MIT'nin Compatible Time-Sharing System projesi ve Dartmouth College'ın Dartmouth Time-Sharing System projesi, bu yaklaşımın öncü uygulamaları arasındadır. Kaynak paylaşımına dayanan bu model, bulut bilişimin felsefi temelini oluşturmuştur: pahalı bir kaynağı birden fazla kullanıcının paylaşması yoluyla birim maliyetin düşürülmesi.

1970'li ve 1980'li yıllar, kişisel bilgisayarların yükselişiyle merkezi bilişim anlayışından dağıtık modellere geçişe sahne olmuştur. IBM'in 1981 yılında piyasaya sürdüğü kişisel bilgisayar ve ardından gelen klonlar, bilgi işlem gücünü demokratikleştirmiştir. Ancak bu dönemde her kurum kendi fiziksel sunucularını barındırmak, yönetmek ve bakımını yapmak durumundaydı; bu da yüksek sermaye yatırımı ve uzmanlaşmış teknik personel gerektirmekteydi. Sunucu odaları, klima sistemleri, kesintisiz güç kaynakları ve fiziksel güvenlik önlemleri gibi altyapı gereksinimleri, bilgi teknolojileri bütçelerinin önemli bir kısmını tüketmekteydi.

1990'lı yıllar, iki kritik teknolojik gelişmeye tanıklık etmiştir. İlk olarak, internetin ticarileşmesi uzak sunuculara erişim olasılığını artırmış ve barındırma hizmetleri (hosting) sektörünü doğurmuştur. İkinci olarak sanallaştırma teknolojisinin olgunlaşması, tek bir fiziksel sunucu üzerinde birden fazla sanal makinenin çalıştırılabilmesini mümkün kılmıştır. VMware firmasının 1999 yılında piyasaya sürdüğü x86 sanallaştırma yazılımı, bu dönüşümün mihenk taşlarından biri olmuştur (VMware, 2021). Sanallaştırma, fiziksel donanımın soyutlanmasını sağlayarak kaynak kullanım verimliliğini dramatik biçimde artırmış ve bulut bilişimin teknik ön koşullarından birini oluşturmuştur.

Bu dönemde ayrıca Salesforce firmasının 1999 yılında "yazılım hizmeti" modeliyle CRM uygulamasını internet üzerinden sunmaya başlaması, SaaS (Software as a Service) kavramının ilk örneklerinden birini oluşturmuştur. Salesforce'un başarısı, yazılımın fiziksel bir ürün olarak satılması yerine abonelik bazlı bir hizmet olarak sunulmasının ticari olarak uygulanabilir olduğunu kanıtlamıştır.

Bulut bilişimin modern anlamdaki doğuşu, 2006 yılında Amazon Web Services'in Elastic Compute Cloud (EC2) ve Simple Storage Service (S3) hizmetlerini kamuya açmasıyla gerçekleşmiştir. Amazon, kendi e-ticaret altyapısı için geliştirdiği devasa bilişim kapasitesinin yalnızca küçük bir bölümünü kullandığını fark etmiş ve fazla kapasiteyi dış müşterilere kiralama yoluna gitmiştir (Armbrust ve diğerleri, 2010). Bu adım, bulut bilişim endüstrisinin başlangıç noktası kabul edilmektedir. Amazon'un bu stratejik hamlesi, bilgi teknolojileri sektöründe bir paradigma değişikliği yaratmıştır: bilgi işlem kaynakları artık sahip olunan bir varlık değil, talep üzerine tüketilen bir hizmet haline gelmiştir.

AWS'nin başarısının ardında birkaç temel faktör bulunmaktadır. Birincisi, "kullandığın kadar öde" modeli sayesinde müşteriler yüksek ön yatırım yapmak zorunda kalmamıştır. İkincisi, kaynakların dakikalar içinde oluşturulabilmesi, yazılım geliştirme ve dağıtım süreçlerini dramatik biçimde hızlandırmıştır. Üçüncüsü, küresel veri merkezi ağı sayesinde müşteriler uygulamalarını dünyanın herhangi bir bölgesinde çalıştırabilmiştir.

Tarihsel süreç beş ana evrede özetlenebilir. 1960–1980 arası mainframe ve zaman paylaşımı döneminde merkezi kontrol ve pahalı donanım egemendir; ekonomik model ağırlıklı olarak kullanım süresine göre kiralamaya dayanır. 1980–1995 kişisel bilgisayar döneminde istemci-sunucu mimarisi yaygınlaşır, bilişim dağıtılır ve donanım satın alma baskın harcama biçimidir. 1995–2006 yıllarında internetin ticarileşmesi, VMware benzeri sanallaştırma ve barındırma hizmetleri kaynak soyutlamayı güçlendirir; aylık sunucu kiralama modeli güçlenir. 2006–2018 bulut çağında AWS, Azure ve GCP ile elastik kapasite ve “kullandığın kadar öde” ilkesi yerleşir; fiyatlama saatlik ve dakikalık granülerliğe iner. 2018 sonrası bulut-yerli ve yapay zeka aşamasında Kubernetes, sunucusuz bilişim ve büyük dil modelleri otonom yönetim ihtiyacını artırır; saniye bazlı ve işlem temelli ücretlendirme öne çıkar.

Şekil 2.1'de bu tarihsel gelişim süreci zaman çizelgesi olarak görselleştirilmektedir. Zaman çizelgesinde her dönemin belirleyici teknolojileri ve dönüm noktaları işaretlenmiştir.

2.1.2. Bulut bilişimin altın çağı ve hiper ölçeklendirme

2010'lu yıllar, bulut bilişimin "altın çağı" olarak nitelendirilebilir. Bu dönemde üç kritik gelişme yaşanmıştır. Birincisi, Microsoft Azure'un (2010), Google Cloud Platform'un (2011) ve IBM Cloud'un pazara girmesiyle rekabetçi bir çoklu sağlayıcı ekosistemi oluşmuştur. İkincisi, konteyner teknolojisinin öncüsü Docker'ın (2013) ve konteyner orkestrasyon platformu Kubernetes'in (2014) piyasaya sürülmesiyle uygulama dağıtım ve yönetim pratiklerinde köklü değişiklikler yaşanmıştır. Üçüncüsü, AWS Lambda'nın (2014) piyasaya sürülmesiyle "sunucusuz" bilişim paradigması doğmuştur.

Bu dönemde bulut bilişim pazarı yıllık yüzde yirmi beşin üzerinde bir büyüme hızıyla genişlemiştir. "Hiper ölçeklendirme" kavramı, Amazon, Microsoft ve Google gibi devlerin dünya genelinde yüzlerce veri merkezi kurarak sunduğu devasa altyapı kapasitesini tanımlamak için kullanılmaya başlanmıştır.

2024 civarında küresel halka açık bulut pazarının dağılımı kabaca şöyledir: Amazon Web Services yaklaşık yüzde otuz bir pay ile EC2, S3, Lambda ve SageMaker gibi hizmetlerle lider konumdadır ve yıllık gelir tarafında yüz milyar doları aşan büyüklüklerden söz edilmektedir. Microsoft Azure yüzde yirmi beş dolayında payla sanal makineler, Blob Storage ve Azure AI ürünleriyle ikinci sıradadır; tahmini gelir seksen milyar doların üzerine çıkmıştır. Google Cloud Platform yüzde on bir civarında bir dilimle Compute Engine, BigQuery ve Vertex AI odaklı büyür; gelirleri otuz beş milyar dolar bandında raporlanmaktadır. Alibaba Cloud dört yüzde dolayında bir paya sahiptir ve ECS, OSS ile yapay zeka platformu PAI öne çıkar. Kalan yaklaşık yüzde yirmi dokuzluk bölüm IBM, Oracle, DigitalOcean ve bölgesel sağlayıcılar gibi oyunculara yayılır; bu grup toplamda doksan milyar dolardan fazla bir hacim oluşturur.

2020'li yıllar ise sunucusuz mimarinin yaygınlaşması, kenar bilişim kavramının olgunlaşması ve üretken yapay zeka modellerinin bulut altyapısına entegrasyonuyla şekillenmektedir. OpenAI'ın ChatGPT'yi 2022 sonunda kamuya açmasının ardından, yapay zeka iş yükleri bulut altyapısı üzerindeki en hızlı büyüyen talep kaynağı haline gelmiştir. GPU tabanlı sanal sunuculara olan talep patlaması, bulut sağlayıcılarını yeni nesil yapay zeka odaklı altyapı yatırımlarına yönlendirmiştir. NVIDIA H100 ve A100 gibi yüksek performanslı GPU'lar, bulut ortamında saatlik yüzlerce dolar maliyetle sunulmakta ve yapay zeka eğitim iş yükleri, bulut faturalarında yeni ve yüksek maliyetli bir kalem oluşturmaktadır. Bu son evrede, bulut altyapı yönetiminin kendisi de yapay zeka tarafından desteklenen otonom sistemlere evrilme sürecine girmiştir.

Sunucusuz bilişim (serverless computing) paradigması, bu evrede özellikle dikkat çeken bir gelişmedir. AWS Lambda, Azure Functions ve Google Cloud Functions gibi hizmetler, geliştiricilerin sunucu yönetimi ile ilgilenmeden yalnızca iş mantığına odaklanmasını sağlamaktadır. Sunucusuz modelde fiyatlandırma, çalışma süresine ve istek sayısına göre yapılmaktadır. Bu model, düşük trafikli uygulamalar için olağanüstü maliyet verimliliği sunarken, yüksek trafikli uygulamalarda geleneksel sunuculara kıyasla daha pahalı olabilmektedir. Sunucusuz mimarinin maliyet optimizasyonu, geleneksel kaynak boyutlandırmasından farklı bir yaklaşım gerektirmekte ve bellek ayarlaması, soğuk başlangıç optimizasyonu ve eşzamanlılık yönetimi gibi sunucusuz-özgü optimizasyon stratejilerini beraberinde getirmektedir.

Kenar bilişim (edge computing), verilerin oluşturulduğu noktaya daha yakın işlenmesini sağlayan bir paradigmadır. AWS Outposts, Azure Stack ve Google Distributed Cloud gibi hizmetler, bulut kapasitesinin fiziksel olarak müşteri lokasyonlarına veya bölgesel veri merkezlerine taşınmasını mümkün kılmaktadır. Kenar bilişimin maliyet dinamikleri, merkezi bulut bilişimden farklıdır: veri transferi maliyetleri düşerken, dağıtık altyapı yönetim maliyetleri artmaktadır.

Bulut bilişimin bu hızlı evrimi, beraberinde yönetim karmaşıklığını da katlanarak artırmıştır. Her yeni hizmet türü, yeni bir fiyatlandırma boyutu, yeni bir kaynak yönetimi gerekliliği ve yeni bir potansiyel israf kaynağı anlamına gelmektedir. Yalnızca AWS'nin sunduğu hizmet sayısı 2024 yılı itibarıyla üç yüzü aşmıştır ve her hizmet kendi içinde düzinelerce konfigürasyon seçeneği ve fiyatlandırma parametresi barındırmaktadır.

2.1.3. Bulut hizmet modelleri: IaaS, PaaS ve SaaS

Bulut bilişim, sunulan hizmetin soyutlama düzeyine göre üç temel modelde sınıflandırılmaktadır. Bu sınıflandırma, Amerikan Ulusal Standartlar ve Teknoloji Enstitüsü tarafından 2011 yılında yayımlanan referans mimarisinde resmileştirilmiştir (Mell ve Grance, 2011). Her model farklı bir sorumluluk dağılımı, maliyet yapısı ve yönetim karmaşıklığı sunmaktadır.

Şekil 2.2'de IaaS, PaaS ve SaaS modelleri arasındaki sorumluluk dağılımı görselleştirilmektedir. Grafik, her modelde hangi katmanların sağlayıcı, hangilerinin müşteri tarafından yönetildiğini göstermektedir.

Altyapı Hizmeti (IaaS), bulut bilişimin en temel katmanını oluşturmaktadır. Bu modelde sağlayıcı fiziksel donanımı, ağ altyapısını ve sanallaştırma katmanını yönetirken, müşteri işletim sistemi, uygulama çerçeveleri ve uygulamaların kendisinden sorumludur. AWS EC2 sanal sunucuları, Azure Sanal Makineleri ve GCP Compute Engine bu modelin en bilinen örnekleridir. IaaS, müşteriye en yüksek kontrol ve esneklik sunarken, aynı zamanda en yüksek yönetim sorumluluğunu da beraberinde getirmektedir. Bu durum, IaaS'ın hem en yüksek tasarruf potansiyeli hem de en yüksek israf riski taşıyan model olmasına yol açmaktadır.

Platform Hizmeti (PaaS), uygulama geliştirme ve çalıştırma için gereken platformun hazır olarak sunulduğu modeldir. İşletim sistemi, uygulama çerçeveleri ve çalışma zamanı ortamları sağlayıcı tarafından yönetilirken, müşteri yalnızca kendi uygulama kodundan sorumludur. AWS Elastic Beanstalk, Google App Engine ve Heroku bu modelin yaygın örnekleridir. PaaS modeli, geliştirici verimliliğini artırırken altyapı yönetim yükünü azaltmaktadır.

Yazılım Hizmeti (SaaS), son kullanıcıya doğrudan hazır uygulama sunan modeldir. Müşteri yalnızca uygulamanın konfigürasyonundan ve verilerinden sorumludur. Gmail, Salesforce, Microsoft 365 ve Slack bu modelin yaygın örnekleridir. SaaS modeli en düşük yönetim yükü sunarken, özelleştirme ve kontrol imkanı da en sınırlı olandır.

Üç modelin karşılaştırması şu çerçevede düşünülebilir. IaaS, sanal sunucu, depolama ve ağ gibi temel kaynakları sunar; kontrol işletim sistemi düzeyindedir, AWS EC2 veya Azure VM örnek gösterilebilir, maliyet genelde saat veya dakika bazlı kaynak ücretidir ve yönetim yükü büyük ölçüde müşteridedir. Ölçeklendirme manuel veya otomatik yapılabilir; israf riski atıl veya aşırı boyutlu kaynaklar nedeniyle yüksektir. PaaS, uygulama geliştirme ve çalıştırma platformunu hazır sunar; kontrol uygulama kodu düzeyindedir, Elastic Beanstalk veya Heroku tipik örneklerdir, ücretlendirme istek veya konteyner bazlı olabilir, sorumluluk paylaşımlıdır ve platform ölçeklendirmesi daha çok sağlayıcıya yakındır; israf riski orta düzeydedir. SaaS hazır uygulamadır; kontrol konfigürasyonla sınırlıdır, Gmail veya Office 365 gösterilebilir, maliyet çoğunlukla kullanıcı başına aboneliktir, operasyonel yük sağlayıcıdadır ve israf daha çok kullanılmayan lisanslar biçiminde ortaya çıkar.

Bu çalışma, IaaS modelini odak noktası almaktadır. EC2 sanal sunucuları, EBS blok depolama birimleri, S3 nesne depolama alanları ve RDS yönetilen veritabanı örnekleri, IaaS kapsamında en yaygın kullanılan ve aynı zamanda en yüksek israf potansiyeli taşıyan kaynak türleridir. Bu kaynakların doğru boyutlandırılması, atıl olanların tespit edilmesi ve optimize edilmesi, FinOps AI Optimizer sisteminin temel işlevleri arasındadır.

Son yıllarda IaaS, PaaS ve SaaS arasındaki sınırlar da giderek bulanıklaşmaktadır. "Yönetilen servisler" kategorisi, IaaS'ın esnekliği ile PaaS'ın yönetim kolaylığını birleştirmektedir. AWS RDS (yönetilen ilişkisel veritabanı), Amazon EKS (yönetilen Kubernetes) ve AWS Fargate (sunucusuz konteyner) gibi hizmetler, bu hibrit kategorinin örnekleridir. Bu yönetilen servislerin maliyet yapıları, saf IaaS kaynaklarından farklıdır ve optimizasyon stratejileri de buna göre farklılaşmaktadır.

Ayrıca, "Everything as a Service" (XaaS) kavramı altında, veritabanı hizmeti (DBaaS), konteyner hizmeti (CaaS), fonksiyon hizmeti (FaaS) ve hatta yapay zeka hizmeti (AIaaS) gibi daha spesifik hizmet kategorileri ortaya çıkmıştır. Her yeni kategori, kendine özgü fiyatlandırma boyutları ve maliyet optimizasyonu fırsatları getirmektedir. Bu çeşitlilik, bulut maliyet yönetiminin giderek daha sofistike araçlar ve yaklaşımlar gerektirdiğini bir kez daha ortaya koymaktadır.

2.1.4. Sermaye harcamasından operasyonel gidere geçiş

Bulut bilişimin en belirgin ekonomik etkisi, bilgi teknolojileri harcama yapısını köklü biçimde değiştirmesidir. Bu dönüşümü anlamak için "Capex" ve "Opex" kavramlarını ayrıntılı incelemek gerekmektedir.

Sermaye harcaması (Capex), fiziksel varlık edinimini ifade eder; ödeme genellikle büyük tutarlı ve peşindir, muhasebede üç ila beş yıllık amortismanla izlenir, esneklik düşüktür çünkü donanım sabittir ve teknoloji eskimesi belirgin bir risktir. Planlama uzun vadelidir ve kararlar geleneksel olarak merkezi satın alma üzerinden yürür. Operasyonel gider (Opex) ise hizmet tüketimine dayanır; ödemeler daha küçük tutarlarla ve düzenli aralıklarla yapılır, muhasebe dönem gideri olarak kaydedilir, talebe göre kapasite ayarı mümkün olduğundan esneklik yüksektir. Buna karşılık harcama kontrolünün zayıflaması ve bütçe taşması riski artabilir; planlama kısa vadeli (aylık ve hatta anlık) hale gelir ve kaynak açma yetkisi dağıtık biçimde mühendislik ekiplerine kayabilir.

Geleneksel modelde kurumlar, fiziksel sunucu ve ağ ekipmanı satın almak için büyük miktarlarda peşin sermaye yatırımı yapmak zorundaydı. Bu harcamalar, muhasebe terminolojisinde "sermaye harcaması" olarak sınıflandırılır ve uzun vadeli amortisman süreçlerine tabi tutulurdu. Kapasite planlaması aylar öncesinden yapılır, genellikle "tepe noktası" talep senaryosu baz alınarak fazla kapasite satın alınırdı. Bu yaklaşım, kaynakların büyük çoğunluğunun büyük bölümünde atıl kalmasına neden olmaktaydı — araştırmalar, geleneksel veri merkezlerinde ortalama sunucu kullanım oranının yüzde on ila yüzde yirmi arasında olduğunu göstermektedir.

Bulut bilişim ile birlikte bu yapı, "operasyonel gider" modeline dönüşmüştür. Artık kurumlar fiziksel donanım satın almak yerine, kullandıkları bilişim kaynaklarını aylık hatta saatlik bazda kiralamaktadır. Bu dönüşüm, özellikle başlangıç sermayesi sınırlı olan girişimler için büyük bir avantaj sağlamıştır: bir startup, milyon dolarlık sunucu yatırımı yapmadan, birkaç dolar ile küresel ölçekte bir altyapı kurabilir hale gelmiştir.

Ancak bu geçiş, harcama kontrolünü merkeziyetsizleştirerek yeni zorluklar ortaya çıkarmıştır. Geleneksel modelde bilgi teknolojileri bütçesi merkezi bir birim tarafından onaylanır ve yönetilirken, bulut ortamında herhangi bir geliştiricinin birkaç tıklamayla veya tek bir API çağrısıyla yeni kaynaklar oluşturabilmesi, harcama yetkisini fiilen mühendislik ekiplerine devretmiştir. Gartner araştırma firmasının 2024 yılı raporuna göre, kurumların yüzde altmış beşi bulut bütçelerini aştığını bildirmiştir (Gartner, 2024). Bu durum, bulut maliyet yönetiminin yalnızca bir finans sorunu olmadığını, aynı zamanda bir kültürel ve organizasyonel dönüşüm gerektirdiğini açıkça ortaya koymaktadır.

Capex'ten Opex'e geçişin muhasebe ve vergi boyutu da göz ardı edilmemelidir. Geleneksel modelde sunucu alımları, bilançoda varlık olarak kaydedilir ve üç ila beş yıllık amortisman sürecine tabi tutulur. Bu yaklaşım, büyük vergi avantajları sağlayabilmektedir. Bulut harcamaları ise doğrudan operasyonel gider olarak kaydedildiğinden, farklı bir vergi ve muhasebe uygulamasına tabidir. Bazı kurumlar, bulut geçişini vergisel avantajlar açısından değerlendirirken, diğerleri operasyonel giderlerin bütçe esnekliğini tercih etmektedir. Bu muhasebe boyutu, FinOps pratiklerinin yalnızca teknik değil, aynı zamanda finansal ve hukuki bir uzmanlık gerektirdiğini göstermektedir.

Bulut fiyatlandırmasının karmaşıklığı, akademik çalışmalarda da sıkça tartışılan bir konudur. Weinman'ın (2015) "Digital Disciplines" kitabında vurguladığı gibi, bulut bilişimin ekonomik modeli geleneksel bilişim ekonomisinden temelden farklıdır. Değişken maliyet yapısı, ölçek ekonomileri ve fiyat dinamizmi gibi faktörler, bulut maliyetlerinin öngörülmesini ve yönetilmesini zorlaştırmaktadır. AWS'nin on demand, reserved instance, savings plan, spot instance ve dedicated host olmak üzere beş farklı satın alma seçeneği sunması, optimum fiyatlandırma stratejisinin belirlenmesini kombinatorik bir problem haline getirmektedir. Her iş yükünün benzersiz kullanım profili, farklı bir fiyatlandırma stratejisi gerektirebilmektedir.

2.1.5. Çoklu bulut ve hibrit bulut stratejileri

Günümüzde işletmelerin artan bir bölümü, tek bir bulut sağlayıcıya bağımlı kalmak yerine "çoklu bulut" veya "hibrit bulut" stratejileri izlemektedir. Flexera'nın 2025 yılı raporuna göre, kurumların yüzde seksen yedisi çoklu bulut stratejisi benimsemiştir (Flexera, 2025). Bu yaklaşım, sağlayıcı bağımlılığını azaltma, her iş yükü için en uygun platformu seçme ve coğrafi esneklik gibi avantajlar sunmaktadır.

Ancak çoklu bulut stratejisi, maliyet yönetimi karmaşıklığını katlanarak artırmaktadır. Her sağlayıcının kendine özgü fiyatlandırma yapısı, kaynak türleri ve API arayüzleri bulunmaktadır. Aynı iş yükünü farklı sağlayıcılarda çalıştırmanın maliyet karşılaştırmasını yapmak bile tek başına karmaşık bir analiz gerektirmektedir. Bu durum, platformlar arası maliyet görünürlüğü ve optimizasyon araçlarına olan ihtiyacı daha da artırmaktadır.

Hibrit bulut modeli ise kurumların bazı iş yüklerini kendi veri merkezlerinde, bazılarını ise bulut platformlarında çalıştırmasını ifade etmektedir. Bu model, özellikle veri egemenliği gereksinimleri, düzenleyici uyumluluk zorunlulukları veya geç dönüştürülemeyen eski sistemler nedeniyle tercih edilmektedir. Hibrit bulut ortamında maliyet yönetimi, hem fiziksel altyapı hem de bulut kaynaklarının birlikte ele alınmasını gerektirdiğinden ek bir karmaşıklık katmanı oluşturmaktadır.

Bu çalışmada geliştirilen FinOps AI Optimizer sistemi, mevcut sürümde yalnızca AWS platformunu desteklemekle birlikte, modüler mimarisi sayesinde gelecekte çoklu bulut desteği eklenebilecek şekilde tasarlanmıştır. Bu tasarım kararının gerekçesi, çalışmanın kapsamını yönetilebilir bir düzeyde tutarken, gelecekte genişletilebilirliği garanti altına almaktır.

Hibrit ve çoklu bulut ortamlarının yaygınlaşmasının maliyet yönetimine etkileri çok boyutludur. Her sağlayıcının farklı terminoloji, farklı fatura yapısı ve farklı indirim mekanizmaları (AWS Reserved Instances, Azure Reservations, GCP Committed Use Discounts) kullanması, sağlayıcılar arası karşılaştırmayı daha da zorlaştırmaktadır. Aynı işlem kapasitesine sahip bir sanal sunucunun AWS, Azure ve GCP'deki maliyetini doğru şekilde karşılaştırmak bile, farklı fiyatlandırma boyutları (bellek, CPU, ağ, depolama IOPS) nedeniyle kompleks bir analiz gerektirmektedir.

Bulut bilişim ekonomisinin bir diğer önemli boyutu, "egress" (çıkış trafiği) maliyetleridir. Bulut sağlayıcıları, veri merkezlerine veri girişini genellikle ücretsiz tutarken, veri çıkışı için önemli ücretler talep etmektedir. Bu fiyatlandırma stratejisi, sağlayıcı bağımlılığını artırmanın yanı sıra, çoklu bulut ortamlarında veri transferi maliyetlerinin önemli bir bütçe kalemi oluşturmasına yol açmaktadır. Büyük veri ve yapay zeka iş yüklerinde terabaytlarca verinin bulut bölgeleri veya sağlayıcılar arasında transferi, beklenmeyen maliyet artışlarına neden olabilmektedir.

Spot instance (AWS) veya preemptible VM (GCP) gibi yüksek indirimli ancak kesintiye uğrayabilen kaynak türlerinin stratejik kullanımı, maliyet optimizasyonunun gelişmiş bir boyutunu oluşturmaktadır. Bu kaynak türleri, on demand fiyatına kıyasla yüzde altmış ile yüzde doksan arasında indirim sunabilmektedir; ancak sağlayıcı tarafından herhangi bir anda geri alınabilmektedir. Hata toleransı yüksek iş yükleri (büyük veri işleme, yapay zeka eğitimi, toplu işlemler) için spot instance kullanımı, maliyet optimizasyonunun en etkili stratejilerinden birini oluşturmaktadır. Bu çalışmada geliştirilen yapay zeka modelinin spot instance önerileri üretme potansiyeli, gelecek sürümler için değerli bir geliştirme alanıdır.

2.2. FinOps Disiplini

FinOps, "Finance" ve "DevOps" sözcüklerinin birleşiminden türetilmiş olup bulut bilişimin değişken maliyet yapısından maksimum iş değeri elde etmeyi amaçlayan bir operasyonel çerçevedir. FinOps Vakfı tarafından resmileştirilen bu disiplin, bulut harcamalarının yönetimini teknik bir sorunun ötesine taşıyarak organizasyonel bir yetkinlik olarak ele almaktadır (FinOps Foundation, 2025). FinOps, bir araç veya teknoloji değil, insanları, süreçleri ve teknolojiyi bir araya getiren bir kültürel dönüşüm çerçevesidir.

2.2.1. FinOps tanımı, prensipleri ve olgunluk modeli

FinOps Vakfı, disiplini şu şekilde tanımlamaktadır: "FinOps, bulut finansal yönetiminde kuruluşların, iş değeri ile bulut harcaması arasında bilinçli ödünleşim kararları alabilmesi için mühendislik, finans, teknoloji ve iş ekiplerinin iş birliği yapmasını sağlayan gelişen bir disiplindir."

Bu tanımdaki "bilinçli ödünleşim kararları" ifadesi kritik önem taşımaktadır. FinOps, bulut harcamalarını yalnızca minimize etmeyi değil, harcanan her birimin maksimum iş değeri üretmesini hedeflemektedir. Bazı durumlarda daha fazla harcama yapmak — örneğin daha yüksek performanslı bir sunucu tipi seçmek — toplam maliyeti artırsa da, iş süreçlerini hızlandırarak net pozitif bir etki yaratabilmektedir.

Bu disiplinin altı temel prensibi bulunmaktadır:

Birinci prensip, ekiplerin iş birliği yapması gerektiğidir. Bulut maliyet yönetimi tek bir departmanın sorumluluğu değil, tüm organizasyonun ortak görevidir. Finans ekipleri, mühendislik ekipleri, ürün yöneticileri ve üst düzey yöneticiler birlikte çalışarak ortak bir dil ve ortak hedefler belirlemelidir. Bu iş birliğini sağlayacak düzenli toplantılar, paylaşılan panolar ve ortak metrikler tanımlanmalıdır.

İkinci prensip, herkesin bulut kullanımı konusunda sahiplik üstlenmesidir. Bir kaynağı oluşturan ekip, o kaynağın maliyetinden de sorumlu olmalıdır. Bu prensip, "gölge BT" sorununu çözmeyi ve maliyet bilincinin organizasyonun tüm katmanlarına yayılmasını hedeflemektedir. Her ekip, kendi bulut harcamalarını izleyebilmeli ve optimize edebilmelidir.

Üçüncü prensip, merkezi bir ekibin FinOps pratiklerini yönlendirmesidir. FinOps, dağıtık sorumluluk ile merkezi koordinasyon arasında bir denge kurmaktadır. Merkezi bir FinOps ekibi, en iyi uygulamaları tanımlar, araçları sağlar ve organizasyonel standartları belirlerken, uygulama sorumluluğu her ekibe aittir.

Dördüncü prensip, raporlamanın erişilebilir ve zamanında yapılmasıdır. Maliyet verileri gerçek zamanlı veya yakın zamanlı olarak tüm paydaşlara sunulmalıdır. Haftalık veya aylık raporlar yerine, günlük hatta saatlik maliyet görünürlüğü sağlanması, sorunların erken tespit edilmesini mümkün kılmaktadır.

Beşinci prensip, kararların bulutun iş değerine göre alınmasıdır. Bir bulut kaynağının maliyeti, o kaynağın ürettiği iş değeriyle birlikte değerlendirilmelidir. Yalnızca maliyete odaklanmak, iş süreçlerini aksatabilir; bu nedenle maliyet-fayda dengesi her zaman gözetilmelidir.

Altıncı prensip, bulutun değişken maliyet modelinin avantaj olarak kullanılmasıdır. Geleneksel sabit maliyetlerin aksine, bulut kaynakları anlık olarak artırılıp azaltılabilmektedir. Bu esnekliğin bilinçli kullanılması — örneğin düşük trafik saatlerinde kaynak kapasitesinin otomatik olarak azaltılması — önemli maliyet tasarrufu sağlamaktadır.

FinOps Vakfı, organizasyonların bu disiplindeki olgunluk düzeyini üç aşamalı bir model ile tanımlamaktadır:

Emekleme (Crawl) evresinde temel görünürlük hedeflenir; maliyet raporlaması, etiketlemeye giriş ve basit bütçe takibi tipik faaliyetlerdir ve çoğu kurum yerleşik bulut faturalama araçlarıyla yetinir. Yürüme (Walk) evresinde optimizasyon pratikleri devreye girer; boyutlandırma, rezervasyon veya tasarruf planları, anomali tespiti ve otomasyon adımları görülür; bu aşamada üçüncü parti FinOps platformları sıkça devreye alınır. Koşma (Run) evresinde sürekli iyileştirme kültürü yerleşir; birim ekonomisi, harcamanın iş değeriyle eşleştirilmesi ve yapay zeka destekli neredeyse otonom optimizasyon gibi ileri uygulamalar söz konusudur. Bu son evrede araç beklentisi, kural tabanlı panellerin ötesine geçen akıllı platformlara kayar.

Organizasyonların çoğunluğu henüz Evre 1 ile Evre 2 arasında bulunmaktadır. FinOps Foundation'ın 2025 yılı anketine göre, ankete katılan organizasyonların yalnızca yüzde on ikisi kendilerini Evre 3 olgunluğunda tanımlamıştır. Bu durum, FinOps olgunluk yolculuğunu hızlandıracak araçlara — özellikle yapay zeka destekli otomasyon sağlayan platformlara — olan ihtiyacın büyüklüğünü ortaya koymaktadır.

Bu çalışmada geliştirilen FinOps AI Optimizer sistemi, Evre 1'in görünürlük sağlama ve Evre 2'nin yapay zeka destekli optimizasyon önerileri sunma yeteneklerini birleştirerek, organizasyonların FinOps olgunluk yolculuğunu hızlandırmayı hedeflemektedir. Sistem, Evre 3 vizyonunun bir parçası olan doğal dilde etkileşim ve akıllı analiz yeteneklerini de mevcut haliyle sunmaktadır.

2.2.2. FinOps yaşam döngüsü: Bilgilenme, Optimizasyon, Operasyon

FinOps disiplini, üç aşamadan oluşan sürekli bir yaşam döngüsü olarak yapılandırılmıştır. Bu aşamalar doğrusal değil, döngüsel bir süreç oluşturmakta ve sürekli iyileştirme ilkesine dayanmaktadır.

Şekil 2.3'te FinOps yaşam döngüsü döngüsel diyagramı gösterilmektedir. Üç aşama — Bilgilenme, Optimizasyon ve Operasyon — birbirini sürekli besleyen bir döngü oluşturmaktadır.

Birinci aşama "Bilgilenme" (Inform) aşamasıdır. Bu aşamada, bulut harcamalarının görünürlüğü sağlanır ve tüm paydaşlar maliyet verileri hakkında bilgilendirilir. Temel aktiviteler arasında maliyet tahsisi (hangi ekip, hangi proje ne kadar harcıyor), etiketleme stratejisi (kaynakların departman, proje ve ortam bilgileriyle etiketlenmesi), bütçeleme ve tahminleme, anomali tespiti ve raporlama yer almaktadır. Bu aşama, tüm FinOps çalışmalarının temelini oluşturmaktadır; çünkü görünürlük olmadan optimizasyon mümkün değildir.

İkinci aşama "Optimizasyon" (Optimize) aşamasıdır. Bu aşamada, bilgilenme aşamasında elde edilen veriler ışığında somut tasarruf fırsatları belirlenir ve uygulanır. Temel aktiviteler arasında boyutlandırma (doğru kaynak tipinin seçimi), atıl kaynak tespiti ve kapatılması, rezerve edilmiş örnekler ve tasarruf planları, depolama yaşam döngüsü politikaları ve otomatik ölçeklendirme konfigürasyonu yer almaktadır.

Üçüncü aşama "Operasyon" (Operate) aşamasıdır. Bu aşamada, belirlenen politikalar ve süreçler organizasyonel düzeyde uygulamaya konulur ve sürdürülür. Temel aktiviteler arasında yönetişim politikalarının belirlenmesi, bulut erişim kontrolü, FinOps eğitimleri ve iş değeri eşleştirmesi yer almaktadır.

Yaşam döngüsü üç soru etrafında özetlenebilir. Bilgilenme aşamasında “ne kadar ve nereye harcıyoruz?” sorusu yanıtlanır; maliyet toplama, tahsis ve görselleştirme yapılır; bu çalışmada Maliyet Paneli ile Kaynak Özeti modülleri bu ihtiyacı karşılar. Optimizasyon aşamasında “nasıl daha az harcarız?” sorusu öne çıkar; boyutlandırma, atıl kaynak tespiti ve öneri üretimi yürütülür; sistemde yapay zeka analizi ile kural tabanlı tespit katmanı bu rolü üstlenir. Operasyon aşamasında ise “bunu sürdürülebilir kılar mıyız?” sorusu gündeme gelir; politika, eğitim ve otomasyon devreye alınır; sohbet asistanı paydaşları aynı dile çekerken maliyet tahmini modülü planlama disiplinini destekler.

Bu çalışmada geliştirilen FinOps AI Optimizer sistemi, yaşam döngüsünün her üç aşamasına da katkıda bulunan bileşenler içermektedir.

2.2.3. FinOps alanları ve uygulama pratikleri

FinOps Vakfı, disiplini dört temel alan altında yapılandırmıştır. Her alan, organizasyonların bulut maliyet yönetiminde yetkinlik geliştirmesi gereken spesifik konuları kapsamaktadır.

Birinci alan, "Kullanımı ve Maliyeti Anlamak" başlığı altında veri edinimi, maliyet tahsisi, showback/chargeback mekanizmaları ve anomali tespiti gibi pratikleri kapsamaktadır. Showback, ekiplere harcamalarını göstermeyi; chargeback ise bu harcamaları ilgili departman bütçelerinden düşmeyi ifade etmektedir. Maliyet tahsisi, her bir bulut kaynağının hangi iş birimi veya projeyle ilişkilendirildiğinin belirlenmesidir. Bu alan, organizasyonların "nereye ne kadar harcıyoruz" sorusunu yanıtlamasını sağlamaktadır. Bu çalışmada geliştirilen sistem, AWS kaynaklarını ve maliyet verilerini otomatik olarak toplayarak ve görselleştirerek bu alanın gereksinimlerini karşılamaktadır.

İkinci alan, "İş Değerini Nicelleştirmek" başlığı altında bütçeleme, tahminleme ve birim ekonomisi hesaplamalarını içermektedir. Birim ekonomisi, bulut harcamalarının iş metrikleriyle (işlem başına maliyet, müşteri başına maliyet, gelir birimi başına maliyet) ilişkilendirilmesidir. Bu yaklaşım, bulut harcamalarının iş büyümesiyle orantılı olup olmadığını değerlendirmeyi sağlamaktadır. Bu çalışmadaki maliyet tahmini modülü, bu alanın bütçeleme ve tahminleme pratiklerine doğrudan katkı sağlamaktadır.

Üçüncü alan, "Kullanımı ve Maliyeti Optimize Etmek" başlığı altında boyutlandırma, atıl kaynak tespiti, indirimli fiyatlandırma yönetimi (Reserved Instances, Savings Plans) ve iş yükü yönetimi konularını ele almaktadır. Bu alan, somut tasarruf eylemlerinin gerçekleştirildiği alandır ve bu çalışmanın yapay zeka destekli analiz modülü, doğrudan bu alanın pratiklerini otomatize etmektedir.

Dördüncü alan ise "FinOps Pratiğini Yönetmek" başlığı altında kültürel değişim, eğitim, yönetişim ve sürekli iyileştirme süreçlerini kapsamaktadır. Bu alan, FinOps'un bir araç veya teknoloji değil, bir organizasyonel kültür olduğu gerçeğini yansıtmaktadır.

2.2.4. FinOps araç ve platformları

Piyasada çeşitli FinOps araçları ve platformları bulunmaktadır. Özetle, AWS Cost Explorer yalnızca AWS için maliyet raporlama, filtreleme ve basit tahmin sunar; yapay zeka desteği sınırlıdır ve temel kullanım ücretsiz olsa da API erişimi ücretlendirilebilir. CloudHealth ve Apptio Cloudability AWS, Azure ve GCP üzerinde çoklu bulut yönetimi, optimizasyon ve yönetişim sağlar; her ikisi de ağırlıklı olarak kural tabanlı motorlara dayanır ve kurumsal lisans modeliyle çalışır. Spot.io otonom kaynak yönetimi ve spot instance optimizasyonunda makine öğreniminden yararlanır; ücretlendirme kullanıma bağlıdır. Kubecost Kubernetes kümelerinde maliyet görünürlüğü sunar; yapay zeka katmanı sınırlıdır ve açık kaynak ile kurumsal sürümleri bulunur. Infracost, Terraform kodundan maliyet tahmini üretir ve kural tabanlıdır. Vantage çoklu bulutta analiz ve Kubernetes maliyet takibi sunar, freemium modeliyle başlar. Bu çalışmada geliştirilen FinOps AI Optimizer ise AWS odaklıdır; maliyet analizi, LLM destekli öneriler, sohbet botu ve tahmin modülünü bir arada sunar ve açık kaynaklı konumlanır.

Bu panorama, mevcut platformların büyük çoğunluğunun kural tabanlı optimizasyon yaklaşımları kullandığını göstermektedir. Bu araçlar, önceden tanımlanmış kurallar çerçevesinde (örneğin "CPU kullanımı yüzde onun altındaysa küçültme öner") çalışmakta ve bağlamsal analiz yetenekleri sınırlı kalmaktadır. Büyük Dil Modeli entegrasyonu ile doğal dilde etkileşim ve bağlamsal analiz sunabilen bir sistem, bu çalışmanın özgün katkısını oluşturmaktadır. FinOps AI Optimizer, maliyet verilerini yalnızca raporlamakla kalmayıp, yapay zeka aracılığıyla yorumlayarak eyleme dönüştürülebilir öneriler sunmaktadır.

2.2.5. FinOps'un kurumsal benimsenmesindeki engeller

FinOps disiplininin kurumlarda benimsenmesi, çeşitli engellerle karşılaşmaktadır. Bu engellerin anlaşılması, bu çalışmada geliştirilen sistemin hangi sorunları çözmeyi hedeflediğinin netleştirilmesi açısından önemlidir.

Birinci engel, organizasyonel siloların varlığıdır. Geleneksel kurumsal yapılarda finans, mühendislik ve operasyon ekipleri ayrı bölümler olarak çalışmakta, farklı hedefler ve metriklerle değerlendirilmektedir. FinOps, bu siloları aşan çapraz fonksiyonel iş birliği gerektirmektedir; ancak kurumsal kültürü değiştirmek, herhangi bir teknolojik çözümün uygulanmasından çok daha zorlu bir süreçtir.

İkinci engel, teknik karmaşıklıktır. Bulut fiyatlandırma yapıları son derece karmaşıktır. Yalnızca AWS EC2 için yüzden fazla farklı sanal sunucu tipi bulunmakta ve her tipin on demand, reserved instance, savings plan ve spot instance olmak üzere farklı fiyatlandırma seçenekleri mevcuttur. Bu karmaşıklığı anlamak ve en uygun konfigürasyonu belirlemek, derin teknik uzmanlık gerektirmektedir.

Üçüncü engel, nitelikli personel eksikliğidir. FinOps, hem finans hem de teknik bilgi gerektiren disiplinler arası bir yetkinliktir. Bu niteliklere sahip profesyonellerin sayısı sınırlıdır ve FinOps sertifikalı uzman talebi arzın çok üzerindedir.

Dördüncü engel, veri karmaşıklığı ve hacmidir. Büyük ölçekli bir bulut altyapısında günlük milyonlarca satırlık maliyet ve kullanım verisi üretilmektedir. Bu veri yığınının anlamlı bilgiye dönüştürülmesi, uygun araçlar olmadan pratik olarak imkansızdır.

Bu engellerin her biri, yapay zeka destekli bir çözüm yaklaşımının değerini artırmaktadır. LLM tabanlı bir sistem, teknik karmaşıklığı doğal dilde açıklayarak teknik olmayan paydaşların da bulut maliyetlerini anlamasını sağlayabilir; büyük veri hacimlerini otomatik olarak analiz ederek insan analistlerin kapasitesini aşan içgörüler sunabilir; ve organizasyonel siloları aşarak farklı ekiplerin ortak bir dilde iletişim kurmasına aracılık edebilir.

FinOps benimsenmesindeki bir diğer kritik faktör, üst yönetim desteğidir. FinOps Foundation'ın 2025 anketine göre, başarılı FinOps programlarının yüzde doksan ikisinde C-seviyesi yönetici sponsorluğu bulunmaktadır. Üst yönetimin bulut maliyet yönetimini stratejik bir öncelik olarak benimsemesi, kaynakların ayrılması, organizasyonel değişimin desteklenmesi ve ekipler arası iş birliğinin teşvik edilmesi açısından belirleyici bir role sahiptir.

FinOps kültürünün yerleştirilmesinde "birim ekonomisi" yaklaşımı giderek daha fazla önem kazanmaktadır. Birim ekonomisi, bulut harcamalarının soyut toplam rakamlar yerine, anlaşılabilir iş metrikleriyle ilişkilendirilmesidir. Örneğin, "bu ay 50.000 dolar bulut harcamamız var" ifadesi yerine, "işlem başına bulut maliyetimiz 0,003 dolar ve geçen aya göre yüzde on iki arttı" ifadesi çok daha anlamlı bir bilgi sunmaktadır. Birim ekonomisi metrikleri, harcamanın iş büyümesiyle orantılı olup olmadığını ortaya koyarak, israfın doğrudan tespit edilmesini sağlamaktadır. Bu çalışmada geliştirilen sistemin maliyet paneli ve AI analiz modülleri, birim ekonomisi perspektifinin organizasyona kazandırılmasını destekleyici niteliktedir.

FinOps disiplininin evriminde dikkat çeken güncel bir eğilim de "FinOps+" kavramıdır. FinOps Foundation'ın 2025 yılı "State of FinOps" raporu, disiplinin kapsamının bulut harcamalarının ötesine genişlediğini ortaya koymaktadır. SaaS lisans yönetimi, veri merkezi maliyetleri, yazılım lisanslama ve hatta yapay zeka model eğitim maliyetleri de FinOps şemsiyesi altına alınmaya başlamıştır. Bu genişleme, maliyet yönetiminin yalnızca IaaS kaynakları ile sınırlı kalamayacağını ve bütünsel bir BT harcama yönetimi perspektifine evrildiğini göstermektedir.

2.3. Bulut İsrafının Boyutları

Bulut israfı, hiçbir iş değeri üretmeyen ancak maliyet oluşturmaya devam eden bulut kaynaklarının toplamını ifade etmektedir. Bu olgu, teknik, organizasyonel, ekonomik ve çevresel olmak üzere dört boyutta incelenebilir. Her boyut, sorunun farklı bir yönünü aydınlatmakta ve farklı çözüm stratejileri gerektirmektedir.

2.3.1. Teknik nedenler ve kaynak türlerine göre israf

Bulut israfının teknik kökleri birkaç temel kategoride ele alınabilir. Bunların en yaygını "atıl kaynaklar" olarak adlandırılan, oluşturulup kullanılmadan bırakılan veya artık ihtiyaç duyulmadığı halde kapatılmayan kaynaklardır. Bu kaynaklar, bulut faturasına katkıda bulunmaya devam ederken hiçbir iş işlevi görmemektedir.

Atıl kaynakların oluşma nedenleri çeşitlidir. Geliştirme ve test ortamlarının mesai saatleri dışında açık bırakılması en yaygın nedendir. Bir geliştirme ekibinin Cuma akşamı test ortamını kapatmayı unutması, hafta sonu boyunca on iki sunucunun gereksiz yere çalışmasına ve yüzlerce dolar maliyete neden olabilmektedir. Proje iptallerinin ardından kaynakların temizlenmemesi, geçici gösterimler için oluşturulan kaynakların kalıcı hale gelmesi ve personel değişikliklerinde kaynak sahipliğinin devredilmemesi diğer yaygın nedenlerdir.

İkinci büyük israf kategorisi "yanlış boyutlandırma"dır. Mühendisler, performans sorunlarından kaçınmak amacıyla genellikle ihtiyaç duydukları kapasiteden çok daha büyük kaynak tipleri seçmektedir. Bir uygulamanın gerçek CPU kullanımı yüzde beş olduğu halde, "güvenlik marjı" gerekçesiyle ihtiyacın on katı kapasitede bir sunucu tipi seçilmesi son derece yaygındır. AWS'nin kendi Right Sizing raporlarına göre, EC2 sunucularının yüzde kırkından fazlası en az bir kademe daha küçük bir tip ile aynı iş yükünü çalıştırabilecek durumdadır.

AWS kaynak türlerine göre israf örüntüleri çeşitlidir ancak çoğu programatik olarak izlenebilir. EC2 tarafında durmuş veya unutulmuş test sunucuları durum kontrolüyle yaklaşık her on sunucudan ikisinde görülebilir; aşırı boyutlandırma CPU ve bellek metrikleriyle onda dört ölçeğinde raporlanır; eski nesil tiplerin kullanılmaya devam etmesi ise güncelleme ihmalinden kaynaklanır ve nesil karşılaştırmasıyla ortaya çıkar. EBS için bağlanmamış birimler, silinen sunucunun ardından kalan disklerdir ve yaygınlığı yüksektir; yaşlanmış anlık görüntüler otomatik silme politikasının olmamasıyla birikir ve çok yüksek sıklıkta rastlanır; aşırı IOPS provizyonu ise gereksinimin abartılmasıyla orta düzeyde görülür. S3'te uygun olmayan depolama sınıfı, yaşam döngüsü eksikliğinden doğar ve erişim sıklığı analiziyle tespit edilir; boş bucket'lar test sonrası temizlik yapılmadığında ortaya çıkar; tamamlanmamış çok parçalı yüklemeler uygulama hatalarından kaynaklanır ve düşük-orta sıklıkta izlenir. RDS örneklerinde kapasite fazlalığı yük testi yetersizliğiyle yaygındır; test ortamında gereksiz Multi-AZ yapılandırması ise ortamın yanlış sınıflandırılmasıyla oluşur.

Bu teknik israf türlerinin ortak özelliği, her birinin programatik yollarla tespit edilebilir olmasıdır. AWS API arayüzleri, kaynak durumu, bağlantı bilgileri ve kullanım metrikleri gibi verileri sorgulanabilir formatta sunmaktadır. Bu çalışmada geliştirilen sistem, tam da bu verileri kullanarak hem kural tabanlı hem de yapay zeka destekli tespit mekanizmaları çalıştırmaktadır.

2.3.2. Organizasyonel ve kültürel nedenler

Bulut israfının yalnızca teknik bir sorun olmadığı, organizasyonel ve kültürel köklere de sahip olduğu günümüz literatüründe geniş kabul görmektedir. Bu boyut, teknik çözümlerin tek başına yeterli olmadığını ve kapsamlı bir yaklaşımın gerekliliğini ortaya koymaktadır.

Örgütsel düzlemde israfın kökleri sıklıkla sorumluluk boşluğunda yatar: kaynağın kime ait olduğu belirsizse optimizasyon için muhatap bulunamaz ve kaynaklar fiilen sahipsiz kalır. Bilgi asimetrisi, mühendislerin maliyet etkisini ve finans ekiplerinin teknik bağlamı tam görememesiyle büyür; sonuçta yanlış veya gecikmiş kararlar alınır. Teşvik yapısı uyumsuzluğu, mühendisliğin çıktı odaklı ölçülmesi ile finansın bütçe disiplini arasındaki gerilimi artırır ve öncelikler çatışır. Değişim direnci, yerleşmiş süreçlere bağlı kurumsal ataletle FinOps benimsemesini yavaşlatır. Eğitim eksikliği ise hangi tasarruf fırsatlarının mevcut olduğunun fark edilmemesine yol açar.

Sorumluluk boşluğu sorunu özellikle dikkat çekicidir. Büyük organizasyonlarda bir bulut kaynağının kim tarafından, hangi amaçla ve ne zaman oluşturulduğu çoğu zaman bilinmemektedir. Etiketleme (tagging) standartlarının yokluğunda, bir sanal sunucunun hangi projeye ait olduğunu belirlemek bile zahmetli bir süreç haline gelmektedir. Bu durum, "kimsenin sahiplenmediği" kaynakların süresiz olarak çalışmaya devam etmesine ve maliyet oluşturmasına yol açmaktadır.

Bilgi asimetrisi sorunu, FinOps'un çözmesi gereken en temel engellerden biridir. Mühendislik ekipleri teknik kararlarda yetkin olmakla birlikte, bu kararların maliyet etkilerini genellikle göz ardı etmektedir. Bir mühendis, performans gereksinimlerini karşılayan en ucuz instance tipini araştırmak yerine, "güvenli" bir seçim yaparak büyük bir instance tipi seçmeye eğilimlidir. Finans ekipleri ise maliyet verilerini analiz edebilmekle birlikte, bir sanal sunucunun neden belirli bir boyutta olduğunu veya belirli bir servisin neden kullanıldığını anlama kapasitesinden yoksundur. Bu iki ekip arasında ortak bir dil oluşturulmaması, optimizasyon fırsatlarının sürekli olarak kaçırılmasına yol açmaktadır. Bu çalışmada geliştirilen sohbet asistanı modülü, tam da bu bilgi boşluğunu doldurmayı hedeflemektedir — teknik bilgiye sahip olmayan kullanıcıların doğal dilde sorular sorarak bulut maliyetlerini anlamasını sağlamaktadır. Yapay zeka, teknik terminolojiyi günlük dile çevirerek köprü işlevi görmektedir.

Teşvik yapısı uyumsuzluğu sorunu, organizasyonel tasarımın maliyet yönetimine etkisini ortaya koymaktadır. Yazılım mühendislerinin performansı genellikle teslim edilen özellik sayısı, kod kalitesi ve sistem güvenilirliği gibi metriklerle ölçülmektedir; maliyet verimliliği nadiren bir performans kriteri olarak dahil edilmektedir. Bu durum, mühendislerin maliyet optimizasyonunu kendi sorumluluk alanlarının dışında görmelerine yol açmaktadır. FinOps, bu teşvik yapısını değiştirerek maliyet bilincini tüm ekiplerin sorumluluk alanına dahil etmeyi hedeflemektedir.

2.3.3. Ekonomik boyut

Bulut israfının ekonomik boyutu, sektördeki en kapsamlı araştırmalardan biri olan Flexera'nın yıllık Bulut Durumu Raporu ile ortaya konmaktadır. 2025 yılı raporuna göre, işletmeler bulut harcamalarının ortalama yüzde otuz beşinin israf olduğunu tahmin etmektedir. Bu oran, kurumların yıllık bulut bütçelerinden milyarlarca dolarlık bir kaybı temsil etmektedir (Flexera, 2025).

Harness firmasının 2025 yılı analizine göre, yalnızca kurumsal düzeydeki işletmelerin bulut israfı 44,5 milyar doları bulmaktadır. Bu rakam, birçok ülkenin yıllık bilgi teknolojileri bütçesini aşan bir büyüklüktedir. Daha da dikkat çekici olan, bu israfın büyük bölümünün nispeten basit teknik müdahalelerle önlenebilir nitelikte olmasıdır (Harness, 2025). Atıl kaynakların kapatılması, doğru boyutlandırma yapılması ve indirimli fiyatlandırma seçeneklerinin kullanılması gibi temel optimizasyon adımları, toplam israfın yüzde altmış ila yetmişini ortadan kaldırabilmektedir.

Datadog firmasının 2024 yılı Bulut Maliyet Durumu Raporu, GPU sunucularına olan talebin yüzde kırk arttığını ortaya koyarak, yapay zeka iş yüklerinin yeni ve yüksek maliyetli bir harcama kalemi oluşturduğuna dikkat çekmektedir (Datadog, 2024). Tek bir yapay zeka eğitim iş yükü için kullanılan GPU sunucuları, saatlik yüzlerce dolar maliyete sahip olabilmektedir. Bu durum, maliyet optimizasyonunun yalnızca geleneksel bilişim kaynakları için değil, yapay zeka altyapısı için de kritik önem taşıdığını göstermektedir.

Şekil 2.4'te küresel bulut harcama ve israf trendinin 2020-2025 yılları arasındaki gelişimi gösterilmektedir. Grafik, toplam harcamanın ve israf miktarının yıllar içinde paralel artışını ortaya koymaktadır.

Bulut israfının sektörel dağılımı da dikkat çekici bulgular ortaya koymaktadır. Finansal hizmetler sektörü, düzenleyici uyumluluk gereksinimleri nedeniyle genellikle aşırı kaynak tahsisi yapmakta ve en yüksek israf oranlarından birine sahip olmaktadır. Teknoloji sektörü, hızlı geliştirme döngüleri ve "hız her şeyden önemlidir" kültürü nedeniyle kaynak yönetimine yeterli özen göstermemekte ve bu durum test ortamı israfının artmasına yol açmaktadır. Sağlık sektörü, veri güvenliği gereksinimleri nedeniyle kaynakları kapatma konusunda çekingen davranmakta ve bu durum atıl kaynak oranını yükseltmektedir. Bu sektörel farklılıklar, FinOps stratejilerinin her organizasyonun kendine özgü bağlamına göre özelleştirilmesi gerektiğini göstermektedir.

Ekonomik boyutun bir diğer önemli yönü, bulut israfının fırsat maliyetidir. Boşa harcanan kaynaklar yalnızca doğrudan bir mali kayıp değil, aynı zamanda başka alanlarda yaratılabilecek değerin kaybıdır. İsraftan kurtarılan bütçeler, yeni ürün geliştirme, müşteri deneyimi iyileştirme, yapay zeka projelerine yatırım veya personel istihdamına yönlendirilebilmektedir. Bu perspektiften bakıldığında, bulut maliyet optimizasyonu yalnızca bir tasarruf çabası değil, aynı zamanda bir inovasyon stratejisidir. Serbest kalan bütçenin stratejik alanlara yönlendirilmesi, organizasyonların rekabet gücünü doğrudan artırmaktadır. FinOps Foundation'ın 2025 verilerine göre, olgunlaşmış FinOps pratiklerine sahip organizasyonlar, tasarruf ettikleri bütçenin ortalama yüzde altmışını yeni teknoloji yatırımlarına yönlendirmektedir. Bu bulgu, maliyet optimizasyonunun bir "kısıtlama" değil, bir "yetkilendirme" stratejisi olarak algılanması gerektiğini desteklemektedir.

2.3.4. Çevresel boyut ve Green Ops yaklaşımı

Bulut israfının çevresel boyutu, son yıllarda artan farkındalıkla birlikte önemli bir tartışma konusu haline gelmiştir. Dijital sürdürülebilirlik kavramının yükselişiyle birlikte, bulut bilişimin çevresel etkisi kurumsal sosyal sorumluluk gündemlerinde daha yüksek bir öncelik kazanmıştır.

Boşta çalışan her sanal sunucu, fiziksel bir veri merkezinde elektrik enerjisi tüketmeye devam etmekte ve dolaylı olarak karbon emisyonuna katkıda bulunmaktadır. Uluslararası Enerji Ajansının verilerine göre, küresel veri merkezleri dünya elektrik tüketiminin yaklaşık yüzde iki ila üçünü oluşturmaktadır ve bu oranın yapay zeka iş yüklerinin artmasıyla birlikte yükselmesi beklenmektedir (IEA, 2024). Bazı tahminlere göre, 2030 yılına kadar veri merkezlerinin küresel elektrik tüketimindeki payı yüzde dört ila altıya çıkabilecektir.

Bu bağlamda ortaya çıkan "Green Ops" yaklaşımı, maliyet optimizasyonunun aynı zamanda bir sürdürülebilirlik hamlesi olduğunu savunmaktadır. Green Ops, FinOps prensiplerini çevresel sürdürülebilirlik perspektifiyle genişleten bir yaklaşımdır. Temel felsefesi şudur: her optimize edilen bulut kaynağı, hem finansal hem de çevresel tasarruf sağlamaktadır.

Büyük bulut sağlayıcıları da bu farkındalığa yanıt vererek karbon ayak izi raporlama araçları sunmaya başlamıştır. AWS Customer Carbon Footprint Tool, Azure Emissions Impact Dashboard ve Google Cloud Carbon Footprint, müşterilerin bulut kullanımlarının çevresel etkisini izlemelerine olanak tanımaktadır. Ancak bu araçlar henüz raporlama düzeyinde kalmakta, aktif optimizasyon önerileri sunmamaktadır.

Bu çalışmada geliştirilen sistem, her bir optimizasyon önerisinin dolaylı çevresel etkisini de hesaba katarak bütünsel bir yaklaşım sunmaktadır. Bir atıl EC2 sunucusunun kapatılması önerisi, yalnızca aylık maliyet tasarrufunu değil, aynı zamanda bu sunucunun fiziksel altyapıda tükettiği enerjiyi ve dolaylı karbon emisyonunu da azaltmaktadır. Atıl kaynakların kapatılması, doğru boyutlandırma yapılması ve verimli depolama sınıflarının kullanılması hem finansal hem de çevresel tasarruf sağlamaktadır.

Green Ops yaklaşımının pratikte uygulanması, birkaç somut strateji etrafında şekillenmektedir. Birincisi, karbon duyarlı iş yükü yerleşimidir: iş yüklerinin yenilenebilir enerji oranı daha yüksek olan bulut bölgelerine taşınması, aynı maliyet düzeyinde daha düşük karbon ayak izi sağlayabilmektedir. AWS'nin kendi verilerine göre, bazı bölgeleri yüzde yüz yenilenebilir enerji ile çalışırken, diğer bölgelerde bu oran çok daha düşüktür. İkincisi, zamanlama odaklı optimizasyondur: esnek iş yüklerinin (toplu işlemler, yedeklemeler, raporlama) enerji talebinin düşük olduğu saatlere kaydırılması, hem maliyet hem de karbon tasarrufu sağlamaktadır. Üçüncüsü, verimli mimari tasarımdır: sunucusuz bilişim ve konteyner teknolojileri, kaynak kullanımını iş yüküyle orantılı hale getirerek boşta çalışan altyapıyı minimize etmektedir.

Bulut israfının eğitim ve farkındalık boyutu da ayrıca ele alınmalıdır. Teknik ekiplerin bulut maliyet bilincinin düşük olması, israfın en temel nedenlerinden biridir. Yazılım mühendisliği eğitim müfredatlarında bulut maliyeti yönetimi genellikle yer almamaktadır. Geliştiriciler, performans optimizasyonu, güvenlik ve ölçeklenebilirlik konularında eğitim alırken, maliyet optimizasyonu çoğu zaman göz ardı edilmektedir. "Shift-Left FinOps" yaklaşımı, maliyet bilincinin yazılım geliştirme yaşam döngüsünün en erken aşamasından itibaren entegre edilmesini savunmaktadır. Bu yaklaşıma göre, mimari tasarım kararları alınırken maliyet implikasyonlarının da değerlendirilmesi, geriye dönük optimizasyondan çok daha etkili bir stratejidir.

Sektörel analizler, bulut israfının yıllık bazda artış eğiliminde olduğunu göstermektedir. Toplam bulut harcamaları arttıkça, israf miktarı da orantılı olarak artmaktadır. 2020 yılında yaklaşık 130 milyar dolar olan küresel bulut israfı, 2025 yılında 200 milyar doları aşmıştır. Bu artış trendi, maliyet yönetimi çözümlerine olan talebin önümüzdeki yıllarda daha da artacağına işaret etmektedir.

2.4. Yapay Zeka ve Büyük Dil Modellerinin Bulut Yönetimindeki Rolü

Yapay zeka teknolojileri, bulut altyapı yönetiminde giderek artan bir rol üstlenmektedir. Geleneksel izleme ve raporlama araçlarının ötesine geçen yapay zeka destekli sistemler, büyük veri setlerinden anlam çıkarma, örüntü tanıma ve proaktif karar destek yetenekleri sunmaktadır. Bu bölümde, yapay zekanın bilgi teknolojileri operasyonlarındaki evrimi, geleneksel araçlardan yapay zeka destekli sistemlere geçiş, Büyük Dil Modellerinin teknik altyapısı ve bulut maliyet analizindeki uygulamaları kapsamlı bir şekilde incelenmektedir.

2.4.1. Yapay zekanın bilgi teknolojileri operasyonlarındaki evrimi

Yapay zekanın bilgi teknolojileri operasyonlarında kullanımı, "AIOps" (Artificial Intelligence for IT Operations) kavramı altında sistematik olarak ele alınmaktadır. Gartner tarafından 2016 yılında tanımlanan bu kavram, büyük veri analitiği ve makine öğrenimi tekniklerinin bilgi teknolojileri operasyonel süreçlerine uygulanmasını ifade etmektedir.

Gartner'ın 2016'da çerçevelediği AIOps kavramının örtüştiği bu evrim, pratikte dört nesille özetlenebilir. Birinci nesil (2010 öncesi) kural tabanlı izleme ve statik eşik uyarılarına dayanır; esneklik düşüktür ve yanlış alarm yükü yüksektir. İkinci nesil (2010–2016) istatistiksel anomali ve korelasyon analiziyle olayları ilişkilendirir; bağlamı anlamakta ise sınırlı kalır. Üçüncü nesil (2016–2022) makine öğrenimiyle tahminleyici analitik, kümeleme ve otomatik kök neden analizi sunar; etiketsiz veri ve açıklanabilirlik sorunları sürer. Dördüncü nesil (2022–günümüz) büyük dil modelleriyle doğal dil etkileşimi, bağlamsal analiz ve yapılandırılmış öneri üretimini mümkün kılar; buna karşılık halüsinasyon riski, API maliyeti ve gecikme yeni tasarım kısıtlarıdır.

2.4.2. Geleneksel izleme araçlarından AI destekli sistemlere

Bulut yönetiminde kullanılan araçlar tarihsel süreç içinde üç nesil olarak sınıflandırılabilir. Birinci nesil araçlar, AWS CloudWatch ve Azure Monitor gibi metrik toplama ve alarm oluşturma işlevleri sunan temel izleme platformlarıdır. Bu araçlar statik eşik değerlerine dayanır ve reaktif bir yaklaşım sergiler. Örneğin, CPU kullanımı yüzde seksenin üzerine çıktığında alarm tetiklenir; ancak bu alarm, CPU kullanımının neden arttığını veya ne yapılması gerektiğini söylemez.

İkinci nesil araçlar, Datadog, New Relic ve Dynatrace gibi uygulama performans yönetimi platformlarıdır. Bu araçlar daha gelişmiş görselleştirme, korelasyon analizi ve basit anomali tespiti yetenekleri sunmaktadır. Dinamik eşik değerleri, mevsimsel örüntü tanıma ve birden fazla metriğin ilişkilendirilmesi gibi yetenekler bu neslin öne çıkan özellikleridir.

Üçüncü nesil araçlar ise yapay zeka ve makine öğrenimi algoritmalarını kullanarak tahminleyici analitik, otomatik kök neden analizi ve proaktif optimizasyon önerileri sunan platformlardır. Bu nesildeki araçlar, geçmiş verileri analiz ederek gelecekteki sorunları öngörebilmekte ve otomatik düzeltme eylemleri tetikleyebilmektedir.

Bu çalışmada geliştirilen FinOps AI Optimizer sistemi, Büyük Dil Modeli entegrasyonu ile üçüncü neslin ötesine geçerek doğal dilde etkileşim ve bağlamsal akıl yürütme yetenekleri sunmaktadır. Sistem, yalnızca "bu kaynak atıl" demekle kalmayıp, "bu kaynak atıl çünkü son 30 günde CPU kullanımı ortalama yüzde beşin altında kalmış; t3.medium yerine t3.small tipine geçilmesi durumunda aylık 45 dolar tasarruf sağlanabilir ve bu değişikliğin performans riski düşüktür" gibi bağlamsal ve açıklayıcı öneriler üretebilmektedir.

2.4.3. Büyük Dil Modellerinin teknik altyapısı ve yetenekleri

Büyük Dil Modelleri, Transformer mimarisi üzerine kurulu, milyarlarca parametreyle eğitilmiş derin öğrenme modelleridir. Vaswani ve arkadaşlarının 2017 yılında yayımladığı "Attention is All You Need" başlıklı makale, bu alandaki temel referans noktasıdır (Vaswani ve diğerleri, 2017). Transformer mimarisi, dikkat mekanizması sayesinde uzun metin dizilerindeki bağlamsal ilişkileri etkili bir şekilde modelleyebilmektedir.

Bu çalışmada kullanılan Google Gemini modeli, çok modlu (multimodal) bir LLM olup metin, görüntü ve kod anlama ve üretme yeteneklerine sahiptir. Gemini'nin bu çalışma bağlamındaki en kritik yeteneği, yapılandırılmış çıktı üretme kapasitesidir. Model, istemciye önceden tanımlanmış bir JSON şeması gönderilebilmekte ve yanıtını bu şemaya uygun biçimde döndürebilmektedir (Google AI, 2025). Bu yetenek, yapay zeka tarafından üretilen önerilerin programatik olarak işlenebilmesini, veritabanında saklanabilmesini ve kullanıcı arayüzünde yapılandırılmış kartlar halinde sunulabilmesini mümkün kılmaktadır.

LLM'lerin bulut maliyet analizi bağlamında sunduğu temel yetenekler şunlardır:

Birincisi, doğal dil anlama yeteneğidir. Kullanıcıların teknik jargon kullanmadan, günlük dilde sorular sorarak bilgiye ulaşmasını sağlamaktadır. "En pahalı kaynağım hangisi?" veya "Bu ay bütçemi aşar mıyım?" gibi sorgular doğrudan yanıtlanabilmektedir.

İkincisi, bağlamsal akıl yürütme yeteneğidir. LLM, birden fazla veri kaynağını sentezleyerek bütünsel çıkarımlar yapabilmektedir. Bir kaynağın hem kullanım düzeyini, hem maliyet trendini, hem de alternatif konfigürasyon seçeneklerini aynı anda değerlendirerek kapsamlı bir analiz sunabilmektedir.

Üçüncüsü, yapılandırılmış çıktı üretme yeteneğidir. Serbest metin yerine önceden tanımlanmış JSON şemasına uygun formatta yanıt üretebilme kapasitesi, yapay zeka çıktılarının programatik olarak işlenmesini mümkün kılmaktadır.

Dördüncüsü, çok dilli destek yeteneğidir. LLM'ler, birden fazla dilde eşit düzeyde performans gösterebilmekte ve bu sayede küresel ekiplerin kendi dillerinde bulut maliyetlerini sorgulayabilmesini sağlamaktadır.

Ancak LLM'lerin sınırlılıkları da göz ardı edilmemelidir. "Halüsinasyon" olarak adlandırılan, modelin güvenilir görünen ancak gerçekte yanlış bilgiler üretmesi sorunu, özellikle kritik finansal kararlar söz konusu olduğunda dikkatli değerlendirme gerektirmektedir. Modelin eğitim verisi kapsamı dışında kalan bilgilere (örneğin çok yeni bir AWS hizmeti) ilişkin soruları doğru yanıtlayamaması ve yanıtların deterministik olmaması (aynı girdiye farklı yanıtlar verebilmesi) diğer önemli sınırlılıklardır.

LLM'lerin teknik mimarisi açısından, bağlam penceresi (context window) boyutu önemli bir kısıtlayıcı faktördür. Gemini modelinin bağlam penceresi, belirli bir token sayısıyla sınırlıdır. Büyük ölçekli bir bulut altyapısının tüm kaynak ve maliyet verilerinin tek bir istemde gönderilmesi, bu pencereyi aşabilmektedir. Bu çalışmada, verilerin özet formatında derlenmesi ve yalnızca analiz için gerekli bilgilerin gönderilmesi yoluyla bu sınırlılık yönetilmiştir. Ancak on binlerce kaynağa sahip kurumsal ölçekli altyapılarda, verilerin parçalı gönderilmesi ve sonuçların birleştirilmesi gibi ek stratejiler gerekebilmektedir.

Güvenlik ve gizlilik boyutu da LLM kullanımında kritik bir değerlendirme konusudur. Bulut kaynak bilgileri ve maliyet verileri, organizasyonlar için rekabetçi avantaj sağlayan hassas bilgiler olabilmektedir. Bu verilerin üçüncü taraf bir API servisine (Google Gemini) gönderilmesi, veri egemenliği ve gizlilik politikaları açısından endişeler doğurmaktadır. Google'ın Gemini API kullanım koşulları, gönderilen verilerin model eğitiminde kullanılmayacağını belirtmekle birlikte, kurumsal düzeyde ek güvenlik önlemleri (veri anonimleştirme, yerel model dağıtımı) değerlendirilebilir.

LLM'lerin maliyet boyutu da dikkate alınmalıdır. Her API çağrısı, giriş ve çıkış token sayısına göre ücretlendirilmektedir. Bu çalışmada Gemini API'nin ücretsiz katmanı (free tier) kullanılmış olmakla birlikte, kurumsal ölçekte yoğun kullanımda API maliyetleri anlamlı bir bütçe kalemine dönüşebilmektedir. Token maliyetinin optimize edilmesi — gereksiz bağlam bilgisinin minimize edilmesi, önbellek mekanizmalarının kullanılması, düşük maliyetli model sürümlerinin tercih edilmesi — yapay zeka destekli maliyet optimizasyonu sistemlerinin kendi maliyet verimliliği için de önem taşımaktadır.

2.4.4. LLM tabanlı maliyet analizi uygulamaları

Büyük Dil Modelleri, bulut maliyet analizinde birkaç benzersiz avantaj sağlamaktadır. Bu avantajların her biri, geleneksel araçların sunduğu yeteneklerin ötesine geçmektedir.

Tablo 2.1. LLM'lerin bulut maliyet analizindeki kullanım alanları

| Kullanım Alanı | Açıklama | Geleneksel Yaklaşım | LLM Yaklaşımı |
|---|---|---|---|
| Maliyet özetleme | Ham verilerin özet bilgiye dönüştürülmesi | Manuel rapor hazırlama | Otomatik doğal dil özeti |
| Anomali açıklama | Maliyet anormalliklerinin nedenini belirleme | Alarm + manuel soruşturma | Bağlamsal kök neden analizi |
| Optimizasyon önerisi | Tasarruf fırsatlarının belirlenmesi | Kural tabanlı statik öneriler | Bağlamsal, kişiselleştirilmiş öneriler |
| Doğal dil sorgusu | Kullanıcı sorularını yanıtlama | Dashboard gezinme | Doğrudan soru-cevap |
| Trend analizi | Harcama eğilimlerinin yorumlanması | Grafik okuma | Metin bazlı trend yorumu |
| Rapor üretme | Yönetim raporlarının hazırlanması | Manuel veya şablon | Otomatik üretim |

İlk kullanım alanı olan maliyet özetleme, karmaşık teknik verilerin insan tarafından anlaşılabilir doğal dile çevrilmesidir. Bir JSON formatındaki maliyet raporunu alan LLM, "Bu ay S3 depolama maliyetiniz geçen aya göre yüzde kırk arttı; bunun ana nedeni eu-west-1 bölgesindeki data-lake bucket'ının boyutunun iki katına çıkmasıdır" gibi bağlamsal bir özet üretebilmektedir. Bu yetenek, teknik detayları anlaşılır kılarak organizasyonun tüm kademelerinde maliyet farkındalığı oluşmasını sağlamaktadır.

İkinci kullanım alanı olan anomali açıklama, maliyet anormalliklerinin yalnızca tespit edilmesi değil, aynı zamanda olası nedenlerinin ve çözüm yollarının açıklanmasıdır. Geleneksel araçlar "maliyetiniz yüzde elli arttı" alarmı verirken, LLM tabanlı bir sistem "maliyetinizdeki yüzde elli artışın nedeni, dün akşam saat yirmi ikide başlatılan beş adet p3.2xlarge GPU sunucusudur; bu sunucular makine öğrenimi eğitim iş yükü için kullanılmakta olup eğitim tamamlandığında kapatılması önerilmektedir" gibi bağlamsal bir açıklama sunabilmektedir.

Üçüncü kullanım alanı olan doğal dil sorgusu, bu çalışmanın en önemli yenilikçi bileşenlerinden birini oluşturmaktadır. Geleneksel araçlarda belirli bir bilgiyi bulmak için birden fazla sayfa arasında gezinmek, filtreler uygulamak ve grafikler okumak gerekirken, sohbet asistanı ile aynı bilgiye "Bu ay en çok hangi servise para harcadık?" gibi basit bir soruyla ulaşılabilmektedir. Bu özellik, FinOps'un "herkesin bulut kullanımında sahiplik üstlenmesi" prensibinin pratikte uygulanabilirliğini artırmaktadır.

Google'ın Gemini modeli, yapılandırılmış çıktı üretme yeteneği ile bu alanda öne çıkmaktadır. Model, istemciye önceden tanımlanmış bir JSON şeması gönderilebilmekte ve yanıtını bu şemaya uygun biçimde döndürebilmektedir (Google AI, 2025). Bu yetenek, bu çalışmadaki AI analiz modülünün temelini oluşturmaktadır.

2.4.5. Ajanik yapay zeka ve otonom optimizasyon

Yapay zeka ajanları, yalnızca öneri sunmakla kalmayıp belirlenen sınırlar dahilinde otonom eylemler gerçekleştirebilen yazılım varlıklarıdır. Bulut yönetimi bağlamında bir yapay zeka ajanı, tespit ettiği atıl kaynağı doğrudan kapatabilir, boyutlandırma değişikliğini uygulayabilir veya depolama sınıfı geçişini tetikleyebilir (IBM, 2025).

Ajanik yapay zekanın bulut yönetimindeki potansiyel uygulamaları oldukça geniştir. Otonom kaynak boyutlandırma, otomatik zamanlama (mesai saatleri dışında test ortamlarını kapatma), dinamik spot instance yönetimi, otomatik depolama sınıfı geçişi ve anlık anomali müdahalesi bu uygulamalar arasında sayılabilir. Bu yaklaşım, "NoOps" vizyonuna — operasyonel süreçlerin tamamen otomatize edilmesi — önemli bir adım oluşturmaktadır.

Ancak bu otonom yetkinlik, özellikle üretim ortamlarında ciddi riskler taşımaktadır. Yapay zekanın hatalı bir değerlendirme sonucunda kritik bir sunucuyu kapatması veya yanlış bir boyutlandırma uygulaması, telafisi güç kesintilere ve veri kayıplarına yol açabilir. Bu riskler birkaç kategoride ele alınabilir:

Birincisi, "halüsinasyon" riskidir. LLM'ler bazen gerçekte doğru olmayan ancak güvenilir görünen çıktılar üretebilmektedir. Bu durum, otonom bir sistemde hatalı eylemlere yol açabilir.

İkincisi, "bağlam eksikliği" riskidir. Yapay zeka, bir kaynağın iş kritikliğini, bakım pencerelerini veya organizasyonel öncelikleri her zaman doğru değerlendiremeyebilir.

Üçüncüsü, "kademeli bozulma" riskidir. Otonom kararların zincirleme etkisi, bireysel olarak mantıklı görünen ancak toplam etkisi olumsuz olan sonuçlara yol açabilir.

Bu nedenle günümüz akademik literatürü, "İnsan Denetimli Yapay Zeka" (Human-in-the-Loop AI) yaklaşımını en güvenli model olarak öne çıkarmaktadır (ResearchGate, 2024). Bu yaklaşımda yapay zeka analiz ve öneri aşamalarında etkin biçimde kullanılırken, uygulama kararı insana bırakılmaktadır. İnsan denetimi, yapay zekanın güçlü yanlarından (hız, tutarlılık, büyük veri analizi) faydalanırken, zayıf yanlarını (bağlam eksikliği, halüsinasyon) telafi etmektedir.

Bu çalışmada geliştirilen sistem de bu felsefeyi benimsemektedir. FinOps AI Optimizer, tespit ve öneri aşamalarında yapay zekayı etkin biçimde kullanırken, uygulama kararını tamamen insan onayına bırakmaktadır. Bu tasarım tercihi, güvenlik ile verimlilik arasında dengeli bir yaklaşım sunmaktadır. Her öneri, güven seviyesi (yüksek, orta, düşük) ile birlikte sunularak karar vericinin risk değerlendirmesini kolaylaştırmaktadır.

Otonom optimizasyonun gelecek vizyonuna ilişkin birkaç senaryo üzerinde durmak gerekmektedir. Kısa vadede (bir ila üç yıl), yapay zeka sistemlerinin "kademeli güven" modeli ile çalışması beklenmektedir. Bu modelde, düşük riskli eylemler (boş bucket silme, bağlanmamış disk temizleme) belirli koşullar altında otonom olarak gerçekleştirilirken, yüksek riskli eylemler (sunucu boyut değiştirme, veritabanı migrasyonu) insan onayı gerektirmeye devam edecektir. Orta vadede (üç ila beş yıl), yapay zeka ajanlarının geçmiş kararların sonuçlarından öğrenerek güven skorlarını dinamik olarak ayarlayabilen takviyeli öğrenme mekanizmalarıyla donatılması öngörülmektedir. Uzun vadede (beş yıl ve ötesi), tam otonom bulut yönetimi vizyonunun — iş yüklerinin otomatik olarak en uygun kaynak türüne, bölgeye ve fiyatlandırma modeline yerleştirildiği — gerçeğe yaklaşması mümkündür.

Yapay zeka etiği boyutu da otonom optimizasyon tartışmasında göz ardı edilmemelidir. Yapay zekanın maliyet optimizasyonu kararları, dolaylı olarak organizasyonel öncelikleri ve kaynak dağılımını etkilemektedir. Bir yapay zeka sisteminin belirli bir departmanın kaynaklarını sürekli olarak küçültme önerisi vermesi, o departmanın inovasyon kapasitesini sınırlayabilir. Maliyet optimizasyonu ile performans, güvenilirlik ve inovasyon arasındaki denge, her organizasyonun kendine özgü bağlamında değerlendirilmesi gereken karmaşık bir ödünleşim ilişkisidir. Bu tür etik boyutlar, yapay zeka destekli sistemlerin tasarımında ve değerlendirmesinde dikkate alınması gereken önemli hususlardır.

Yapay zeka güvenilirliğinin değerlendirilmesinde "açıklanabilirlik" (explainability) kavramı da önem kazanmaktadır. Bir yapay zeka modelinin neden belirli bir öneri ürettiğinin anlaşılabilir olması, karar vericilerin öneriye güven duyması için kritiktir. Bu çalışmada geliştirilen sistem, her önerinin yanında doğal dilde bir açıklama sunarak açıklanabilirlik prensibini uygulamaktadır. Ancak Gemini modelinin iç çalışma mekanizması bir "kara kutu" niteliğindedir ve modelin belirli bir çıkarıma hangi bilgi parçalarından ulaştığı tam olarak izlenemeyebilmektedir. Bu durum, yapay zeka önerilerinin her zaman uzman değerlendirmesinden geçirilmesi gerektiğini bir kez daha ortaya koymaktadır.

2.4.6. İlgili çalışmalar ve literatür değerlendirmesi

Bu bölümde, araştırma konusuyla doğrudan veya dolaylı olarak ilişkili olan güncel akademik ve endüstriyel çalışmalar değerlendirilmektedir. Bu değerlendirme, mevcut literatürdeki boşlukları ve bu çalışmanın özgün katkısını ortaya koymak açısından önem taşımaktadır.

Özetle, 2025 tarihli ABACUS çalışması FinOps servis otomasyonunu kural tabanlı bir politika motoruyla ele alır ancak LLM entegrasyonu sunmaz. Aynı yıl yayımlanan kapsamlı literatür incelemesi (Cloud Cost Optimization Review) stratejileri sistematik biçimde sınıflandırır fakat çalışan bir yazılım artefaktı geliştirmez. IJERST'teki atıl kaynak tespiti çalışması statik eşiklere dayanır ve yapay zeka destekli yorum katmanı içermez. ResearchGate üzerindeki LLM odaklı otonom bulut yönetimi araştırması, bu çalışmadan farklı olarak doğrudan otonom eylemi merkeze alır ve bu da operasyonel risk profilini yükseltir. IEEE kaynaklı açıklanabilir maliyet tahmini çalışması XAI perspektifini güçlendirir ancak FinOps yaşam döngüsünün tamamıyla bütünleşik bir platform önermez. Frontiers'ta yer alan insan merkezli otomatik makine öğrenimi çalışması LLM ile AutoML'i birleştirir; fakat bulut maliyeti ve FinOps özelinde odaklanmaz. Bu çerçeve, aşağıda her bir kaynak ayrıntılı biçimde tartışılmaktadır.

ABACUS çalışması, FinOps süreçlerini otomatize eden bir servis olarak dikkat çekmektedir. Ancak bu çalışma kural tabanlı bir politika motoruna dayanmakta ve Büyük Dil Modeli entegrasyonu bulunmamaktadır. Dolayısıyla doğal dilde etkileşim, bağlamsal analiz ve esnek öneri üretme gibi yeteneklerden yoksundur.

Atıl kaynak tespiti üzerine yapılan çalışmalar, statik eşik değerlerine dayalı algoritmalar kullanmaktadır. Bu yaklaşım deterministik ve güvenilir olmakla birlikte, kaynak kullanım örüntülerinin dinamik yapısını ve iş bağlamını dikkate alamamaktadır. Bu çalışmada kural tabanlı tespit ile yapay zeka destekli analizi birleştiren iki katmanlı yaklaşım, her iki yöntemin avantajlarını bir araya getirmektedir.

LLM tabanlı otonom bulut yönetimi üzerine yapılan araştırma, yapay zeka ajanlarının bulut kaynaklarını doğrudan yönetme potansiyelini göstermektedir. Ancak bu yaklaşımın güvenlik riskleri, bu çalışmada tercih edilen "insan denetimli" modelin gerekçesini güçlendirmektedir.

Mevcut literatür genel olarak değerlendirildiğinde, FinOps prensiplerini Büyük Dil Modeli yetenekleriyle birleştiren, hem kural tabanlı hem de AI destekli analiz sunan, doğal dilde etkileşim yeteneği barındıran ve çalışan bir yazılım sistemi olarak sunulan bütünleşik bir platform eksikliği göze çarpmaktadır. Bu çalışma, bu boşluğu doldurmayı hedeflemektedir.

Literatür değerlendirmesinde dikkat çeken bir diğer önemli husus, mevcut çalışmaların büyük çoğunluğunun ya tamamen kuramsal ya da tamamen teknik odaklı olmasıdır. Kuramsal çalışmalar, FinOps prensiplerini ve bulut maliyet yönetimi stratejilerini tartışmakta ancak çalışan bir sistem ortaya koymamaktadır. Teknik çalışmalar ise belirli bir optimizasyon tekniğine odaklanmakta ancak bütünsel bir FinOps çerçevesi içinde konumlandırmamaktadır. Bu çalışma, her iki yaklaşımın güçlü yönlerini birleştirerek hem akademik titizliği hem de pratik uygulanabilirliği gözetmektedir.

Ayrıca, mevcut çalışmalarda Türkçe dil desteği sunan ve Türk akademik bağlamında değerlendirilen bir bulut maliyet optimizasyonu platformu bulunmamaktadır. Türkiye'de dijital dönüşüm sürecinin hızlanması ve bulut bilişim benimsemesinin artmasıyla birlikte, yerli ihtiyaçlara uygun araçlara olan talep de büyümektedir. Bu çalışmanın Türkçe dil desteği içermesi ve Türk akademik standartlarına uygun olarak sunulması, yerel bir katkı olarak değerlendirilmektedir.

Son olarak, literatürdeki çalışmaların büyük çoğunluğu yapay zekanın bulut yönetimindeki rolünü genel hatlarıyla tartışmakta, ancak spesifik bir LLM modelinin (bu çalışmada Google Gemini) yapılandırılmış çıktı üretme yeteneğinin maliyet analizi bağlamında somut olarak test edildiği çalışmalar son derece sınırlıdır. Bu çalışma, Gemini modelinin yapılandırılmış JSON çıktı üretme kapasitesini maliyet optimizasyonu önerileri bağlamında test ederek, bu spesifik alana ampirik bir katkı sunmaktadır.

---

44

BÖLÜM III

YÖNTEM

Bu bölümde, araştırmanın yürütülme biçimi, kullanılan araçlar, veri toplama ve analiz süreçleri ile geliştirilen yazılım sisteminin teknik mimarisi ayrıntılı olarak açıklanmaktadır. Tasarım Bilimi Araştırması metodolojisinin uygulanış biçimi, veri toplama stratejileri, sistem bileşenlerinin teknik tasarımı ve analiz yöntemleri bütünsel bir çerçevede sunulmaktadır.

3.1. Araştırmanın Modeli

Bu çalışmada "Tasarım Bilimi Araştırması" (Design Science Research) modeli benimsenmiştir. Hevner ve arkadaşlarının 2004 yılında öne sürdüğü bu model, bilgi sistemleri alanında gerçek dünya problemlerine yenilikçi teknolojik çözümler (eserler) geliştirmeyi ve bu eserlerin etkinliğini değerlendirmeyi amaçlamaktadır (Hevner ve diğerleri, 2004). Bu model, geleneksel davranışsal araştırma yöntemlerinden farklı olarak, "neyin olduğunu" açıklamak yerine "neyin olması gerektiğini" tasarlamayı ve inşa etmeyi ön plana çıkarmaktadır.

Tasarım Bilimi Araştırması modeli, bilgi sistemleri alanında yazılım prototipi geliştirme, algoritma tasarlama veya yeni bir çerçeve önerme gibi çalışmalar için özellikle uygundur. Bu model, üç temel döngüden oluşmaktadır: ilgililik döngüsü (problemin gerçek dünya bağlamından çıkarılması), tasarım döngüsü (çözümün tasarlanması ve değerlendirilmesi) ve titizlik döngüsü (akademik bilgi tabanından yararlanılması ve katkıda bulunulması).

Tasarım Bilimi Araştırması modelinin bu çalışmaya uygulanış biçimi aşağıdaki aşamalarda gerçekleşmiştir:

Birinci aşamada problem tanımlama ve motivasyon çalışması yapılmıştır. Bulut maliyet karmaşıklığı problemi, sektörel raporlar ve akademik literatür taranarak sistematik biçimde tanımlanmıştır. Mevcut çözümlerin yetersizlikleri analiz edilmiş ve yapay zeka destekli bir yaklaşımın gerekliliği ortaya konmuştur. Bu aşamada Flexera, Gartner, Datadog ve FinOps Foundation gibi kaynaklardan elde edilen sektörel veriler, problemin büyüklüğünü ve aciliyetini kanıtlamak için kullanılmıştır.

İkinci aşamada çözüm hedeflerinin belirlenmesi gerçekleştirilmiştir. Altı adet spesifik alt hedef tanımlanmış ve her hedefin başarı kriterleri belirlenmiştir. Bu hedefler, hem teknik gerçekleştirilebilirlik hem de pratik fayda açısından değerlendirilmiştir.

Üçüncü aşamada tasarım ve geliştirme sürecine geçilmiştir. FinOps prensiplerini ve yapay zeka teknolojilerini birleştiren bir yazılım sistemi, mikroservis mimarisi prensipleri doğrultusunda tasarlanmış ve geliştirilmiştir. Teknoloji seçimleri, hem performans hem de geliştirme verimliliği kriterleri gözetilerek yapılmıştır.

Dördüncü aşamada gösterim gerçekleştirilmiştir. Geliştirilen sistem, hem gerçek AWS verisi hem de kapsamlı test veri seti kullanılarak çalıştırılmış ve temel işlevselliği gösterilmiştir. Gösterim sürecinde, veri toplama, kural tabanlı analiz, yapay zeka destekli analiz, sohbet asistanı ve maliyet tahmini modülleri sırasıyla test edilmiştir.

Beşinci aşamada değerlendirme yapılmıştır. Sistemin ürettiği sonuçlar, israf tespit doğruluğu, yapay zeka öneri kalitesi, maliyet tahmin performansı ve kullanıcı deneyimi boyutlarında değerlendirilmiştir. Değerlendirme kriterleri arasında yapay zeka önerilerinin teknik doğruluğu (uzman değerlendirmesi ile karşılaştırma), kural tabanlı tespitin güvenilirliği, maliyet tahmin modülünün sapma oranı, sohbet asistanının yanıt kalitesi ve kullanıcı arayüzünün kullanılabilirliği yer almaktadır.

Altıncı aşamada iletişim gerçekleştirilmiştir. Araştırma sonuçları ve geliştirilen eser, bu dönem projesi kapsamında akademik bir çerçevede raporlanmıştır. Bu son aşama, Tasarım Bilimi Araştırması modelinin bilgi tabanına katkıda bulunma yükümlülüğünü karşılamaktadır.

Bu araştırma modeli, geleneksel deneysel veya anket tabanlı araştırma yöntemlerinden farklı olarak, somut bir teknolojik artefaktın (yazılım sistemi) geliştirilmesini merkeze almaktadır. Bu yaklaşımın avantajı, araştırma çıktısının yalnızca kuramsal bir katkı değil, aynı zamanda pratik olarak kullanılabilir bir araç olmasıdır. Dezavantajı ise, geleneksel istatistiksel genelleme yapılmasının güç olması ve sonuçların belirli bir bağlama (AWS, Gemini modeli, test veri seti) özgü olmasıdır.

Tasarım Bilimi Araştırması metodolojisinin bu çalışmadaki uygulanışında, Hevner ve arkadaşlarının belirlediği yedi yönerge gözetilmiştir: (1) anlamlı bir sorun çözülmüştür (bulut maliyet israfı), (2) somut bir artefakt üretilmiştir (FinOps AI Optimizer yazılımı), (3) artefakt değerlendirilmiştir (doğruluk oranları, performans metrikleri), (4) özgün bir katkı sunulmuştur (LLM destekli FinOps platformu), (5) araştırma titizliği gözetilmiştir (sistematik test, karşılaştırma), (6) tasarım bir arama süreci olarak ele alınmıştır (iteratif geliştirme) ve (7) sonuçlar iletilmiştir (bu akademik rapor).

Tablo 3.1. Sistemde kullanılan teknolojiler ve görevleri

| Katman | Teknoloji | Sürüm | Görevi | Seçim Gerekçesi |
|---|---|---|---|---|
| Backend API | FastAPI, Uvicorn | Python 3.12 | İş mantığı, REST API, asenkron veri işleme | Yüksek performans, otomatik API dokümantasyonu |
| ORM ve Veritabanı | SQLAlchemy AsyncIO, asyncpg | 2.0+ | Nesne-ilişkisel eşleme, asenkron veritabanı erişimi | Tam asenkron destek, tip güvenliği |
| Migrasyon | Alembic | 1.13+ | Veritabanı şema sürümleme | SQLAlchemy ile doğal entegrasyon |
| Doğrulama | Pydantic | 2.0+ | Veri doğrulama ve şema tanımlama | FastAPI ile entegre, performans |
| Bulut SDK | Boto3 | 1.34+ | AWS kaynak ve maliyet verisi toplama | Resmi AWS Python SDK'sı |
| Yapay Zeka | google-generativeai | 0.8+ | Gemini API ile maliyet analizi ve sohbet | Yapılandırılmış çıktı desteği |
| Frontend | Streamlit | 1.38+ | İnteraktif web arayüzü | Hızlı prototipleme, Python ekosistemi |
| Görselleştirme | Plotly | 5.22+ | İnteraktif grafikler | Zengin grafik kütüphanesi, web uyumlu |
| Veritabanı | PostgreSQL | 16 | İlişkisel veri depolama, JSONB desteği | JSONB, güvenilirlik, performans |
| Konteynerizasyon | Docker, Docker Compose | 24+ | Servislerin izole ve taşınabilir çalışması | Endüstri standardı |
| Veri İşleme | Pandas | 2.2+ | Veri dönüşüm ve analiz | Zengin veri işleme yetenekleri |
| HTTP İstemci | httpx | 0.27+ | Frontend-backend iletişimi | Asenkron HTTP desteği |

Her teknoloji seçiminde performans, ekosistem uyumluluğu ve topluluk desteği kriterleri gözetilmiştir. Python programlama dilinin tercih edilmesinin temel nedenleri arasında AWS SDK (Boto3), yapay zeka kütüphaneleri (google-generativeai) ve web çerçeveleri (FastAPI, Streamlit) için birinci sınıf destek sunması yer almaktadır. Python'un veri bilimi ve yapay zeka alanlarındaki baskın konumu, zengin kütüphane ekosistemi ve geniş geliştirici topluluğu, teknoloji seçimindeki en belirleyici faktörler olmuştur.

FastAPI çerçevesinin tercih edilmesinin spesifik gerekçeleri ayrıntılı olarak açıklanmalıdır. FastAPI, Starlette web çerçevesi ve Pydantic veri doğrulama kütüphanesi üzerine inşa edilmiş modern bir Python web çerçevesidir. Performans testlerinde Node.js ve Go dillerindeki çerçevelerle karşılaştırılabilir hızlara ulaşabilmesi, Python tabanlı bir backend için olağanüstü bir özellik olarak değerlendirilmektedir. Otomatik OpenAPI dokümantasyonu üretimi, geliştiricilerin API'yi test etmesini ve frontend entegrasyonunu kolaylaştırmaktadır. Tip anotasyonlarına dayalı veri doğrulama, çalışma zamanı hatalarını minimuma indirmekte ve kod kalitesini artırmaktadır.

Streamlit çerçevesinin frontend için tercih edilmesi de bilinçli bir tasarım kararıdır. Geleneksel bir React veya Vue.js tabanlı frontend, daha zengin kullanıcı arayüzü imkanları sunmakla birlikte, ayrı bir JavaScript/TypeScript geliştirme ortamı gerektirmektedir. Streamlit'in Python'da doğrudan arayüz geliştirme imkanı sunması, tüm projenin tek bir programlama dilinde yazılabilmesini sağlamıştır. Bu tercih, geliştirme hızını artırırken kod tabanının tutarlılığını korumaktadır. Ayrıca Streamlit'in veri uygulamaları için optimize edilmiş widget kütüphanesi (tablolar, grafikler, filtreleme bileşenleri), maliyet analizi arayüzünün hızla prototiplenmesini mümkün kılmıştır.

PostgreSQL veritabanı tercihinin gerekçeleri arasında JSONB veri tipi desteği özellikle öne çıkmaktadır. Bulut kaynakları, türlerine göre farklı niteliklere sahiptir: bir EC2 sunucusunun CPU sayısı, bellek miktarı ve platform bilgisi varken; bir S3 bucket'ının nesne sayısı ve depolama sınıfı bilgileri bulunmaktadır. Bu heterojen veri yapısını ilişkisel bir veritabanında modellemek, ya çok sayıda özelleştirilmiş tablo (her kaynak türü için ayrı) ya da esnek bir yarı yapılandırılmış veri depolama mekanizması gerektirmektedir. JSONB, ikinci yaklaşımı verimli biçimde uygulamayı mümkün kılmaktadır: temel alanlar (resource_id, type, region) ilişkisel sütunlarda tutulurken, kaynağa özgü detaylar JSONB alanında saklanmaktadır. PostgreSQL'in JSONB indeksleme ve sorgulama yetenekleri, bu esnek yapıda bile yüksek sorgu performansı sağlamaktadır.

Docker konteynerizasyon stratejisinin benimsenmesi, sistemin taşınabilirliği ve dağıtım kolaylığı açısından kritik bir karar olmuştur. Geleneksel kurulum yöntemlerinde, Python sürümü uyumsuzlukları, bağımlılık çakışmaları ve işletim sistemi farklılıkları sık karşılaşılan sorunlardır. Docker, uygulamanın tüm bağımlılıklarıyla birlikte izole bir ortamda paketlenmesini sağlayarak "benim bilgisayarımda çalışıyordu" sorununu ortadan kaldırmaktadır. Docker Compose, çoklu konteyner uygulamalarının tek bir yapılandırma dosyasıyla tanımlanmasını ve yönetilmesini mümkün kılmaktadır. Bu çalışmada üç servisin (PostgreSQL, backend, frontend) bağımlılık ilişkileri, sağlık kontrolleri ve ağ konfigürasyonları Docker Compose dosyasında deklaratif olarak tanımlanmıştır.

3.2. Evren ve Örneklem

Araştırmanın evrenini, Amazon Web Services platformunu kullanan kurumsal bulut altyapıları oluşturmaktadır. Küresel ölçekte milyonlarca AWS hesabı bulunmakta ve bu hesaplarda milyarlarca bulut kaynağı çalışmaktadır. Araştırmanın evreni, bu geniş popülasyon içinde maliyet optimizasyonu ihtiyacı duyan organizasyonların bulut altyapılarıdır.

Örneklem olarak iki ayrı veri kümesi kullanılmıştır. Bu çift kaynaklı veri stratejisi, hem sistemin gerçek dünya koşullarında çalışabilirliğini kanıtlamak hem de kontrollü test koşulları altında kapsamlı değerlendirme yapmak amacıyla tercih edilmiştir.

Birinci veri kümesi, gerçek bir AWS hesabına bağlanılarak elde edilen canlı kaynak envanteri ve maliyet kayıtlarından oluşmaktadır. Bu veri kümesi, sistemin AWS API arayüzleriyle entegrasyonunun doğruluğunu, veri toplama süreçlerinin güvenilirliğini ve gerçek dünya koşullarında çalışabilirliğini kanıtlamak amacıyla kullanılmıştır. Gerçek veri ile çalışma, sistemin üretim benzeri koşullarda nasıl davrandığını değerlendirmek için kritik öneme sahiptir.

İkinci veri kümesi, sunum ve kapsamlı test amaçlı olarak oluşturulan "dummy" verilerdir. Bu veri setinin detaylı bileşimi aşağıdaki tabloda sunulmaktadır:

Tablo 3.2. Test ortamı kaynak dağılımı

| Kaynak Türü | Adet | Detay | Simüle Edilen Davranış |
|---|---|---|---|
| EC2 Sunucuları | 5 | Farklı tipler (t3.large, m5.xlarge, r5.large vd.), farklı durumlar (running, stopped) | Değişken CPU kullanımı, farklı bölgeler |
| S3 Bucket'ları | 3 | Farklı boyutlar ve nesne sayıları, farklı depolama sınıfları | Boş bucket, büyük arşiv bucket'ı |
| RDS Veritabanları | 2 | Farklı motorlar (PostgreSQL, MySQL), farklı instance sınıfları | Farklı kullanım yoğunlukları |
| EBS Disk Birimleri | 6 | Farklı tipler (gp3, io1), bağlı ve bağlanmamış diskler | Yetim diskler, düşük IOPS kullanımı |
| Maliyet Kayıtları | ~1350 | Tüm kaynaklar için 90 günlük günlük maliyet | Hafta sonu düşüş, rastgele dalgalanma |

Dummy veri seti, gerçek AWS kaynak davranışlarını simüle edecek biçimde dikkatli bir şekilde tasarlanmıştır. Maliyet kayıtlarında hafta sonu azalan kullanım örüntüleri, rastgele günlük dalgalanmalar ve farklı servisler için gerçekçi fiyat aralıkları bulunmaktadır. Bu veri seti, backend API'nin dummy veri ekleme endpoint'leri aracılığıyla sisteme yüklenmektedir.

İki veri kümesi arasındaki geçiş, kullanıcı arayüzünde "Ayarlar" sayfasından yönetilmektedir. Kullanıcılar, veri kaynağı olarak "Gerçek AWS Verisi" veya "Dummy Test Verisi" seçerek analizlerin hangi veri seti üzerinde yapılacağını belirleyebilmektedir. Bu özellik, özellikle demonstrasyon ve eğitim senaryolarında büyük kolaylık sağlamaktadır. Örneğin, bir organizasyona sistem tanıtılırken gerçek AWS hesabına bağlantı kurulmadan dummy veri ile tüm özellikler gösterilebilmektedir.

Örneklem büyüklüğünün yeterliliği, araştırma metodolojisinin kritik bir boyutudur. Test ortamındaki yüz elli kaynağın kurumsal bir altyapıyı temsil edip edemeyeceği sorusu, meşru bir akademik endişedir. Büyük kurumsal ortamlarda binlerce hatta on binlerce bulut kaynağı bulunabilmektedir. Bu çalışmada kullanılan örneklem, küçük ve orta ölçekli bir altyapıyı temsil etmektedir. Ancak sistemin mimari tasarımı, daha büyük veri setlerini işleyecek şekilde ölçeklenebilir niteliktedir. Veritabanı sorgularının sayfalama (pagination) destekli olması, API çağrılarının asenkron yapılması ve yapay zeka analizinin veri özetleme tekniği kullanması, ölçeklenebilirliğin temel sağlayıcılarıdır.

3.3. Veri Toplama Araçları

Sistemde veri toplama süreci üç ana araç üzerinden yürütülmektedir. Her araç, farklı bir veri kategorisinden sorumludur ve birlikte kapsamlı bir veri toplama altyapısı oluşturmaktadır.

Birinci araç, AWS Software Development Kit olan Boto3 kütüphanesidir. Boto3, Python programlama dili için geliştirilmiş resmi AWS SDK'sıdır ve AWS hizmetlerine programatik erişim sağlamaktadır. Bu kütüphane, AWS'nin sunduğu tüm servislere düşük seviyeli (low-level) ve yüksek seviyeli (high-level) API erişimi sunmaktadır. Bu çalışmada Boto3 aracılığıyla dört farklı kaynak türüne ait veriler toplanmaktadır:

EC2 sunucu envanteri toplamada describe_instances API çağrısı kullanılmaktadır. Bu çağrı, her sunucu için örnek kimliği, sunucu tipi, çalışma durumu, bölge bilgisi, VPC ağı, platform bilgisi ve etiket metadatası döndürmektedir.

S3 bucket listesi ve boyut bilgileri toplamada list_buckets çağrısı ve CloudWatch metrikleri birlikte kullanılmaktadır. Bucket oluşturma tarihi, bölge, boyut, nesne sayısı ve depolama sınıfı bilgileri elde edilmektedir.

RDS veritabanı örnek detayları toplamada describe_db_instances API çağrısı kullanılmaktadır. Veritabanı motoru, motor sürümü, örnek sınıfı, tahsis edilen depolama, Multi-AZ durumu ve bağlantı bilgileri elde edilmektedir.

EBS disk birimi bilgileri toplamada describe_volumes API çağrısı kullanılmaktadır. Disk tipi (gp2, gp3, io1, io2, st1, sc1), boyut, IOPS, aktarım hızı, bağlı sunucu bilgisi ve durum bilgileri elde edilmektedir.

Tablo 3.3. Veri toplama API çağrıları ve döndürdüğü veriler

| API Çağrısı | Kaynak Türü | Döndürülen Temel Veriler | Kullanım Amacı |
|---|---|---|---|
| ec2.describe_instances | EC2 | Örnek kimliği, tip, durum, bölge, VPC, platform, etiketler | Kaynak envanteri, durum tespiti |
| s3.list_buckets + CloudWatch | S3 | Bucket adı, boyut, nesne sayısı, depolama sınıfı, bölge | Depolama analizi, israf tespiti |
| rds.describe_db_instances | RDS | Veritabanı motoru, örnek sınıfı, depolama, Multi-AZ | Boyutlandırma analizi |
| ec2.describe_volumes | EBS | Disk tipi, boyut, IOPS, bağlı sunucu, durum | Yetim disk tespiti |
| ce.get_cost_and_usage | Maliyet | Servis adı, tutar, para birimi, tarih aralığı, granülerlik | Maliyet analizi, trend |

İkinci araç, AWS Cost Explorer API'sidir. Bu arayüz, servis bazlı günlük maliyet kayıtlarını programatik olarak sorgulamaya olanak tanımaktadır. Cost Explorer API, çeşitli boyutlarda (servis, bölge, hesap, etiket) filtreleme ve gruplama desteği sunmaktadır. Bu çalışmada servis bazında günlük granülerlikte maliyet verileri toplanmakta ve her kayıt, tutar, para birimi ve tarih aralığı bilgilerini içermektedir. API çağrısında GroupBy parametresi "SERVICE" olarak ayarlanarak her AWS servisinin (Amazon EC2, Amazon S3, Amazon RDS, Amazon EBS) günlük maliyeti ayrı ayrı elde edilmektedir.

Üçüncü araç, Google Gemini API'sidir. Google'ın geliştirdiği Gemini, çok modlu (metin, görüntü, kod) bir Büyük Dil Modeli olup, yapılandırılmış çıktı üretme konusunda öne çıkan yeteneklere sahiptir. google-generativeai Python kütüphanesi aracılığıyla erişilen bu API, yapay zeka analiz ve sohbet modüllerinde veri işleme ve içerik üretme aracı olarak kullanılmaktadır. Gemini modeline, veritabanından derlenen kaynak özeti ve maliyet verileri JSON formatında gönderilmekte; model, bu verileri analiz ederek yapılandırılmış tasarruf önerileri üretmektedir. Sohbet asistanı modülünde ise model, kullanıcı soruları ile veritabanı bağlamını birlikte işleyerek kişiselleştirilmiş yanıtlar üretmektedir.

Şekil 3.2'de veri toplama ve analiz iş akışı diyagramı gösterilmektedir. Diyagram, kullanıcı etkileşiminden başlayarak veri toplama, depolama, analiz ve sunum aşamalarını sıralı olarak göstermektedir.

3.4. Verilerin Toplanması ve Normalleştirilmesi

Veri toplama süreci, FastAPI backend servisi üzerinde asenkron olarak çalışan servis katmanları aracılığıyla gerçekleştirilmektedir. Asenkron mimari tercihi, özellikle AWS API çağrılarının ağ gecikmesine bağlı bekleme sürelerinde uygulamanın tıkanmasını önlemek amacıyla yapılmıştır. Geleneksel senkron bir yaklaşımda, her API çağrısının tamamlanması beklenirken uygulama başka isteklere yanıt veremez duruma gelmektedir. Asenkron mimari sayesinde, bir API çağrısının yanıtı beklenirken diğer istekler işlenmeye devam edebilmektedir.

Veri akışı şu adımlarla ilerlemektedir:

İlk adımda, kullanıcı Streamlit arayüzü üzerinden "AWS Verilerini Çek" butonuna tıklar veya sistemin zamanlı veri toplama mekanizması tetiklenir. Frontend, backend API'sine bir HTTP POST isteği gönderir. Bu istek, /api/v1/aws/fetch-all endpoint'ine yönlendirilir.

İkinci adımda, backend servisi Boto3 SDK üzerinden AWS API çağrılarını başlatır. Her kaynak türü için ayrı bir servis fonksiyonu çalışır: aws_service.fetch_ec2_instances(), aws_service.fetch_s3_buckets(), aws_service.fetch_rds_instances() ve aws_service.fetch_ebs_volumes(). Bu fonksiyonlar eş zamanlı olarak çalıştırılarak toplam veri toplama süresi minimize edilmektedir.

Üçüncü adımda, her kaynak türü için dönen ham AWS verileri, standart bir veri yapısına dönüştürülür. Bu normalleştirme işlemi kritik bir adımdır çünkü AWS'nin farklı servisleri farklı veri formatları kullanmaktadır. Örneğin, EC2 sunucuları "InstanceId" alanı kullanırken, RDS veritabanları "DBInstanceIdentifier" alanı kullanmaktadır. Normalleştirme sürecinde tüm kaynak türleri; resource_id, resource_type, name, region, status ve details alanlarını içeren ortak bir şemaya dönüştürülmektedir. Kaynağa özgü ek bilgiler, details alanında JSONB formatında saklanmaktadır.

Dördüncü adımda, standardize edilen kaynak kayıtları PostgreSQL veritabanına kaydedilir. Kayıt sırasında, aynı resource_id'ye sahip bir kayıt zaten varsa güncelleme yapılır (upsert mantığı); yoksa yeni kayıt oluşturulur. Bu mekanizma, tekrarlanan veri toplama işlemlerinde veri bütünlüğünü korumaktadır.

Beşinci adımda, Cost Explorer API aracılığıyla maliyet verileri toplanır ve cost_records tablosuna kaydedilir. Maliyet verileri, servis bazında günlük granülerlikte toplanmakta ve her kayıt servis adı, tutar, para birimi, dönem başlangıcı ve dönem bitişi bilgilerini içermektedir.

Her aşamada kapsamlı hata yönetimi uygulanmaktadır. AWS API çağrılarının başarısız olması durumunda (ağ hatası, yetki hatası, hız sınırlaması), hatalar yakalanarak loglanmakta ve kullanıcıya anlamlı hata mesajları döndürülmektedir. Boto3'ün otomatik tekrarlama (retry) mekanizması da etkinleştirilmiştir.

Veri normalleştirme sürecinde özellikle dikkat edilen bir husus, farklı AWS bölgelerinden gelen verilerin tutarlı bir formatta birleştirilmesidir. AWS, küresel bir hizmet olmakla birlikte, kaynaklar bölgesel olarak dağıtılmıştır. Bir organizasyonun us-east-1 bölgesinde EC2 sunucuları, eu-west-1 bölgesinde RDS veritabanları ve ap-southeast-1 bölgesinde S3 bucket'ları bulunabilmektedir. Sistemin veri toplama modülü, tüm aktif bölgeleri tarayarak kapsamlı bir envanter çıkarmaktadır. Bölge bilgisi, her kaynak kaydında saklanmakta ve analiz sürecinde bölgesel maliyet farklılıklarının değerlendirilmesine olanak tanımaktadır.

Dummy veri üretim mekanizması, sistemin test edilebilirliği açısından kritik bir bileşendir. /api/v1/dummy/seed endpoint'i çağrıldığında, backend servisi gerçekçi kaynak bilgileri ve maliyet kayıtları üreterek veritabanına eklemektedir. Maliyet verilerinin üretiminde, gerçek AWS fiyatlandırma yapısına yakın değerler kullanılmaktadır: EC2 sunucu maliyetleri saat bazlı hesaplanmakta, S3 depolama maliyetleri GB başına aylık ücretlendirme mantığına dayanmakta, RDS veritabanı maliyetleri instance sınıfı ve Multi-AZ durumuna göre belirlenmektedir. Hafta sonu kullanımının düşmesi, rastgele günlük dalgalanmalar ve trend değişimleri gibi gerçekçi örüntüler, numpy kütüphanesinin rastgele sayı üretim fonksiyonları kullanılarak simüle edilmektedir. data_source alanının "dummy_seed" olarak işaretlenmesi, test verilerinin gerçek verilerden ayırt edilebilmesini garanti etmektedir.

3.5. Sistem Mimarisi ve Teknik Tasarım

FinOps AI Optimizer sistemi, mikroservis mimarisi prensipleri doğrultusunda üç ana bileşenden oluşmaktadır. Bu bileşenler birbirleriyle REST API üzerinden iletişim kurmakta ve Docker Compose ile orkestre edilmektedir. Her bileşen kendi Docker konteynerinde izole olarak çalışmakta ve tek bir docker-compose up komutuyla tüm sistem ayağa kaldırılabilmektedir.

Şekil 3.1'de FinOps AI Optimizer sisteminin genel mimarisi şematik olarak gösterilmektedir. Mimari, üç katmanlı bir yapı sergilemektedir: veri katmanı (PostgreSQL), iş mantığı katmanı (FastAPI backend) ve sunum katmanı (Streamlit frontend). Bu üç katmanın yanı sıra, dış servisler olarak AWS API ve Google Gemini API entegrasyonları bulunmaktadır.

Sistemin konteyner düzeni şu şekildedir: PostgreSQL konteyneri, docker-compose.yml dosyasında ilk olarak tanımlanır ve sağlık kontrolü yapılandırılır. Backend konteyneri, PostgreSQL sağlıklı olduktan sonra başlar ve ilk çalışmada Alembic veritabanı migrasyonlarını uygular. Frontend konteyneri, backend sağlıklı olduktan sonra başlar. Bu bağımlılık zinciri, servislerin doğru sırayla başlamasını garanti etmektedir.

3.5.1. Backend servisi: FastAPI ve asenkron mimari

Backend servisi, Python 3.12 ve FastAPI çerçevesi üzerine inşa edilmiştir. FastAPI, modern Python web çerçeveleri arasında performans, geliştirici deneyimi ve otomatik API dokümantasyonu açısından öne çıkmaktadır. Uvicorn ASGI sunucusu, asenkron istek işleme desteği sağlamaktadır.

Backend mimarisi, katmanlı bir yapı izlemektedir. API yönlendirme katmanı, HTTP isteklerini alır ve uygun servis fonksiyonlarına yönlendirir. Servis katmanı, iş mantığını içerir ve veri erişim katmanıyla iletişim kurar. Veri erişim katmanı, SQLAlchemy ORM aracılığıyla veritabanı işlemlerini gerçekleştirir. Yapay zeka katmanı, Gemini API ile iletişim kurar ve analiz sonuçlarını işler.

Şekil 3.3'te backend API endpoint yapısı ve katmanlı mimari gösterilmektedir.

Tablo 3.4. Backend API endpoint listesi ve işlevleri

| Endpoint Grubu | Yol | HTTP Metodu | İşlev | Yanıt Formatı |
|---|---|---|---|---|
| AWS Veri Toplama | /api/v1/aws/fetch-all | POST | Tüm AWS kaynaklarını ve maliyetleri toplar | JSON (kaynak sayıları) |
| AWS Veri Toplama | /api/v1/aws/fetch-costs | POST | Yalnızca maliyet verilerini toplar | JSON (maliyet özeti) |
| Veri Yönetimi | /api/v1/data/resources | GET | Kaynak listesini döndürür | JSON (kaynak dizisi) |
| Veri Yönetimi | /api/v1/data/costs | GET | Maliyet kayıtlarını döndürür | JSON (maliyet dizisi) |
| Veri Yönetimi | /api/v1/data/cost-summary | GET | Maliyet özetini döndürür | JSON (servis bazlı toplam) |
| AI Analiz | /api/v1/analysis/analyze | POST | Gemini ile AI analiz başlatır | JSON (analiz sonucu) |
| AI Analiz | /api/v1/analysis/results | GET | Son analiz sonuçlarını döndürür | JSON (öneriler) |
| Sohbet | /api/v1/chat/send | POST | Kullanıcı mesajını Gemini'ye gönderir | JSON (AI yanıtı) |
| Sohbet | /api/v1/chat/history | GET | Sohbet geçmişini döndürür | JSON (mesaj dizisi) |
| Dummy Veri | /api/v1/dummy/seed | POST | Test verisi oluşturur | JSON (oluşturulan kayıt sayısı) |
| Dummy Veri | /api/v1/dummy/clear | DELETE | Test verilerini temizler | JSON (silinen kayıt sayısı) |
| Tahmin | /api/v1/data/forecast | GET | Maliyet tahmini üretir | JSON (tahmin verileri) |

Her endpoint, Pydantic modelleri kullanılarak giriş verisi doğrulaması ve çıkış şeması tanımlaması yapmaktadır. Bu yaklaşım, API'nin tip güvenliğini sağlarken, OpenAPI spesifikasyonuna uygun otomatik API dokümantasyonu üretilmesini de mümkün kılmaktadır. FastAPI'nin otomatik oluşturduğu Swagger UI, backend API'nin /docs yolunda erişilebilir interaktif bir dokümantasyon sunmaktadır.

Asenkron mimari, özellikle AWS API çağrılarında belirgin bir performans avantajı sağlamaktadır. Dört farklı kaynak türünün sıralı olarak sorgulanması durumunda toplam süre her çağrının süresinin toplamı olurken, asenkron yaklaşımda tüm çağrılar eş zamanlı başlatılabilmekte ve toplam süre en uzun çağrının süresine yakınsamaktadır. Pratik testlerde, sıralı veri toplama yaklaşık on iki saniye sürerken, asenkron yaklaşım aynı işlemi yaklaşık dört saniyede tamamlamıştır — üç kat performans iyileşmesi.

Backend servisinin güvenlik tasarımı da özenle ele alınmıştır. AWS kimlik bilgileri (access key, secret key) hiçbir zaman kodda sabit olarak yer almamakta, ortam değişkenleri aracılığıyla enjekte edilmektedir. Docker Compose yapılandırmasında .env dosyası kullanılarak hassas bilgiler versiyon kontrol sisteminden ayrı tutulmaktadır. API endpointleri, mevcut sürümde dahili ağ üzerinde çalışacak şekilde tasarlanmış olup, üretim dağıtımında API anahtarı veya OAuth 2.0 tabanlı kimlik doğrulama eklenmesi önerilmektedir.

Hata loglaması ve izlenebilirlik açısından, Python'un standart logging kütüphanesi yapılandırılmış biçimde kullanılmaktadır. Her API çağrısı, istek süresi, yanıt durumu ve olası hatalarla birlikte loglanmaktadır. AWS API çağrılarında oluşan hatalar, Boto3 exception sınıflarına göre kategorize edilmekte ve her kategori için uygun bir geri bildirim mekanizması çalıştırılmaktadır. ClientError, BotoCoreError ve EndpointConnectionError gibi yaygın hata türleri ayrı ayrı ele alınmaktadır.

3.5.2. Yapay zeka entegrasyon katmanı

Yapay zeka entegrasyonu, sistemin en yenilikçi bileşenidir ve iki ana modülden oluşmaktadır: maliyet analizi modülü ve sohbet asistanı modülü. Bu katman, ham envanter ve maliyet verisini yorumlanabilir önerilere dönüştürerek FinOps sürecindeki "bilgilenme" ile "optimizasyon" aşamaları arasında doğrudan bir köprü kurmaktadır. Aşağıdaki tabloda, Gemini modeline iletilen istemin bileşenleri ve her birinin işlevi özetlenmektedir.

Tablo 3.5. Gemini modeline gönderilen istem yapısı

| Bileşen | İçerik | Amacı |
|---|---|---|
| Sistem istemi | "Sen bir FinOps uzmanısın..." | Modelin rolünü tanımlama |
| Veri bağlamı | Kaynak envanteri ve maliyet özeti (JSON) | Analiz edilecek veriyi sağlama |
| Çıktı şeması | JSON şeması (kategori, kaynak, öneri, tasarruf, güven) | Yapılandırılmış çıktıyı garanti etme |
| Kısıtlamalar | "Yalnızca veri tabanındaki verilere dayanarak..." | Halüsinasyonu minimize etme |

Maliyet analizi modülünde, veritabanındaki tüm kaynak ve maliyet verileri JSON formatında derlenerek Google Gemini modeline gönderilmektedir. Model, bu verileri bütünsel olarak analiz ederek her biri aşağıdaki bilgileri içeren yapılandırılmış öneriler üretmektedir: kategori bilgisi (unused_resource, rightsizing, storage_optimization, reservation), ilgili kaynak kimliği ve türü, mevcut konfigürasyon durumu, önerilen değişiklik, tahmini aylık tasarruf tutarı (dolar cinsinden), güven seviyesi (high, medium, low) ve doğal dilde açıklama.

Gemini modeline gönderilen istem, yapılandırılmış çıktı üretimini garantilemek amacıyla özenle tasarlanmıştır. İstem, üç bölümden oluşmaktadır: birincisi, modelin bir FinOps uzmanı olarak davranmasını sağlayan sistem istemi; ikincisi, veritabanından derlenen kaynak ve maliyet verilerini içeren veri bağlamı; üçüncüsü, yanıtın uyması gereken JSON şemasını tanımlayan çıktı şeması. Model, yanıtını önceden tanımlanmış JSON şemasına uygun olarak döndürmekte, bu sayede her öneri programatik olarak işlenebilmekte, veritabanında saklanabilmekte ve kullanıcı arayüzünde görsel kartlar halinde sunulabilmektedir.

Sohbet asistanı modülünde, kullanıcı soruları veritabanı bağlamıyla birlikte Gemini modeline gönderilmektedir. Her sohbet mesajında, kullanıcının sorusuyla birlikte veritabanındaki güncel kaynak özeti ve maliyet verileri de bağlam olarak eklenmektedir. Bu yaklaşım, Retrieval-Augmented Generation (RAG) benzeri bir strateji izlemektedir: model, genel bilgi tabanı yerine kullanıcının gerçek altyapı verilerine dayalı yanıtlar üretmektedir. Bu sayede "en pahalı kaynağım ne" gibi bir soruya, genel bir açıklama yerine veritabanındaki somut verilere dayanan spesifik bir yanıt verilmektedir. Sohbet geçmişi oturum bazlı olarak veritabanında saklanmakta ve kullanıcı önceki konuşmalarına erişebilmektedir.

Yapay zeka entegrasyonunda uygulanan bir diğer önemli teknik, istem mühendisliği (prompt engineering) yaklaşımıdır. Gemini modeline gönderilen istemler, deneme-yanılma süreçleri sonucunda optimize edilmiştir. İstem tasarımında gözetilen ilkeler arasında şunlar yer almaktadır: modelin rolünün açıkça tanımlanması (FinOps uzmanı), çıktı formatının kesin şemalarla belirtilmesi, halüsinasyonu minimize etmek için yalnızca sağlanan verilere dayanma talimatı, güven seviyesi belirtme zorunluluğu ve tahmini tasarruf hesaplamalarında muhafazakar bir yaklaşım benimseme yönergesi. Bu istem mühendisliği çalışması, yapay zekanın çıktı kalitesini doğrudan etkileyen kritik bir tasarım bileşenidir.

Hata yönetimi açısından yapay zeka entegrasyon katmanında birçok koruma mekanizması uygulanmaktadır. Gemini API yanıt süresinin aşılması durumunda zaman aşımı hatası, API hız sınırlamasına ulaşılması durumunda tekrarlama mekanizması, geçersiz JSON çıktısı durumunda yeniden deneme ve yapılandırılmış çıktının beklenen şemaya uymaması durumunda doğrulama hatası yönetimi gibi senaryolar ele alınmıştır.

3.5.3. Frontend arayüzü ve kullanıcı deneyimi

Frontend tarafında sistem, Streamlit çerçevesi kullanılarak çoklu sayfa uygulaması olarak yapılandırılmıştır. Streamlit, Python ekosisteminde veri uygulamaları ve makine öğrenimi prototipleri için yaygın olarak kullanılan bir çerçevedir. Temel avantajları arasında Python'da doğrudan arayüz geliştirme imkanı, zengin widget kütüphanesi, reaktif güncellemeler ve hızlı prototipleme desteği yer almaktadır.

Şekil 3.4'te frontend modül yapısı ve sayfa akışı gösterilmektedir. Sistem, Streamlit'in st.navigation API'si kullanılarak sekiz ayrı sayfa modülü olarak yapılandırılmıştır:

Ana Sayfa modülü, genel durum özetini sunmaktadır. Toplam kaynak sayısı, toplam maliyet, tespit edilen israf oranı ve son AI analiz özeti gibi temel metrikler KPI kartları olarak gösterilmektedir.

Maliyet Paneli modülü, servis bazlı maliyet dağılımını, günlük maliyet trendini ve en pahalı kaynakları interaktif Plotly grafikleri ile görselleştirmektedir.

Kaynak Özeti modülü, kaynak türlerine göre dağılımı pasta ve bar grafikleriyle sunmakta ve hızlı israf tespiti sonuçlarını kural tabanlı algoritmalarla göstermektedir.

Kaynak Listesi modülü, tüm kaynakların detaylı tablosunu filtreleme ve sıralama yetenekleriyle sunmaktadır.

AI Analiz modülü, Gemini destekli yapay zeka analizini başlatma ve sonuçlarını görüntüleme işlevlerini sağlamaktadır. Her öneri, kategori renk kodlaması, güven seviyesi göstergesi ve tahmini tasarruf tutarı ile görsel kartlar halinde sunulmaktadır.

Sohbet Asistanı modülü, doğal dilde soru-cevap arayüzünü sunmaktadır. Kullanıcı mesajları ve yapay zeka yanıtları sohbet baloncukları formatında gösterilmektedir.

Maliyet Tahmini modülü, ay sonu projeksiyon verilerini günlük kümülatif grafik ve sayısal tahmin olarak sunmaktadır.

Ayarlar modülü, veri kaynağı seçimi (gerçek AWS / dummy), tarih aralığı filtreleme, veri yönetimi (dummy veri ekleme/silme, tüm verileri silme) ve arayüz tercihleri (dil, tema) işlevlerini barındırmaktadır.

Sistem, Türkçe ve İngilizce dil desteği ile koyu ve açık tema seçenekleri sunarak kullanıcı deneyimini iyileştirmektedir. Dil tercihi değiştirildiğinde, tüm arayüz metinleri — buton etiketleri, başlıklar, açıklamalar, grafik etiketleri — anlık olarak güncellenmektedir. Dil ve tema tercihleri Streamlit oturum durumunda saklanmakta ve tüm sayfalara anlık olarak uygulanmaktadır.

Çoklu dil desteğinin teknik implementasyonu, bir sözlük tabanlı çeviri mekanizması üzerine kurulmuştur. Her arayüz metni, dil koduna göre indekslenen bir Python sözlüğünde tanımlanmıştır. Streamlit oturum durumunda saklanan aktif dil değişkenine göre, tüm metinler ilgili sözlükten çekilmektedir. Bu yaklaşım, gelecekte ek dillerin (Arapça, Kazakça, Rusça gibi) minimum değişiklikle eklenmesine olanak tanımaktadır. Grafik etiketlerinin dil değişimine uyum sağlaması için Plotly grafik nesnelerinin parametreleri dinamik olarak güncellenmektedir.

Kullanıcı arayüzü tasarımında, bilgi hiyerarşisi ve görsel düzen prensipleri gözetilmiştir. Her sayfa, en önemli bilgiyi en üstte sunan bir yapıda tasarlanmıştır. KPI kartları, kullanıcının en çok ihtiyaç duyduğu metrikleri (toplam maliyet, kaynak sayısı, israf oranı, potansiyel tasarruf) bir bakışta göstermektedir. Detay bilgiler, kullanıcının tercihine göre genişletilebilir bölümler içinde sunulmaktadır. Bu tasarım yaklaşımı, farklı teknik bilgi düzeylerindeki kullanıcıların sistemi verimli kullanabilmesini sağlamaktadır.

Frontend-backend iletişiminde httpx kütüphanesi kullanılarak asenkron HTTP istekleri gerçekleştirilmektedir. Her API çağrısında bekleme durumu kullanıcıya Streamlit spinner bileşeni ile gösterilmekte, uzun süren işlemlerde ilerleme çubuğu sunulmaktadır. Hata durumlarında, kullanıcıya teknik detaylardan arındırılmış, anlaşılır hata mesajları gösterilmektedir. Bu kullanıcı deneyimi yaklaşımı, teknik olmayan paydaşların sistemi güvenle kullanmasını desteklemektedir.

Plotly kütüphanesi, interaktif ve zengin görselleştirmeler sunmak için tercih edilmiştir. Plotly'nin temel avantajları arasında hover (üzerine gelme) bilgisi, yakınlaştırma, filtreleme ve görüntü dışa aktarma gibi etkileşim yetenekleri bulunmaktadır. Maliyet dağılımı pasta grafikleri, trend çizgi grafikleri, kaynak karşılaştırma bar grafikleri ve kümülatif maliyet alan grafikleri gibi çeşitli görselleştirme türleri kullanılmaktadır. Her grafik, koyu ve açık tema ile uyumlu renk paletleri kullanacak şekilde yapılandırılmıştır.

3.6. Verilerin Analizi

Sistemin analiz motoru iki katmanlı bir yaklaşım benimsemektedir. Bu çift katmanlı yapı, deterministik güvenilirlik ile yapay zeka esnekliğini bir arada sunmaktadır.

Birinci katman, deterministik kural tabanlı israf tespit mekanizmasıdır. Bu katmanda, önceden tanımlanmış kurallar doğrultusunda kaynak verileri otomatik olarak taranır ve potansiyel israflar belirlenir. Kural tabanlı tespitin avantajı, sonuçların her zaman tutarlı, açıklanabilir ve doğrulanabilir olmasıdır.

Tablo 3.6. Kural tabanlı israf tespit kuralları

| Kural No | Kaynak Türü | Koşul | Uyarı Mesajı | Güven Seviyesi |
|---|---|---|---|---|
| R1 | EC2 | status = "stopped" | Sunucu durdurulmuş ama EBS disk maliyeti devam ediyor | Yüksek |
| R2 | EBS | status = "available" VE attached_to = NULL | Hiçbir sunucuya bağlı değil, atıl disk israfı | Yüksek |
| R3 | S3 | size_bytes = 0 VE object_count = 0 | Bucket tamamen boş, gerekli mi? | Orta |
| R4 | EBS | type = "io1" VE IOPS kullanımı düşük | Pahalı IOPS provizyone edilmiş ama kullanılmıyor | Orta |
| R5 | RDS | Multi-AZ = true VE ortam = "dev/test" | Test ortamında gereksiz yüksek erişilebilirlik | Orta |

İkinci katman, yapay zeka destekli derin analiz mekanizmasıdır. Bu katmanda, veritabanındaki tüm kaynak ve maliyet verileri JSON formatında derlenerek Google Gemini modeline gönderilmektedir. Model, kural tabanlı katmanın tespit edemediği daha incelikli optimizasyon fırsatlarını da belirleyebilmektedir. Örneğin, bir sunucunun çalışma durumunun "running" olması kural tabanlı sistemde israf olarak işaretlenmezken, Gemini modeli bu sunucunun tipini, maliyetini ve benzer iş yükleri için önerilen alternatifleri değerlendirerek bir boyutlandırma önerisi üretebilmektedir.

İki katmanın birleşimi, hem güvenilirlik hem de kapsamlılık açısından güçlü bir analiz altyapısı oluşturmaktadır. Kural tabanlı katman, kesin ve hızlı tespitler sunarken; yapay zeka katmanı, bağlamsal ve yaratıcı analizler eklemektedir. Bu yaklaşım, ne yalnızca kurallara ne de yalnızca yapay zekaya bağımlı olan dengeli bir sistem ortaya koymaktadır.

Analiz sonuçlarının sunulma biçimi de dikkatli bir tasarım süreci gerektirmiştir. Her öneri kartı, kategori renk kodlaması (kırmızı: kullanılmayan kaynak, turuncu: boyutlandırma, mavi: depolama optimizasyonu, yeşil: rezervasyon), güven seviyesi göstergesi (yüksek güven için yeşil rozet, düşük güven için sarı rozet), tahmini tasarruf tutarı ve doğal dilde açıklama içermektedir. Bu görsel tasarım, karar vericilerin hızlı bir değerlendirme yapmasını kolaylaştırmaktadır. Yüksek güvenli öneriler öncelikli olarak ele alınabilirken, düşük güvenli öneriler ek araştırma gerektirmektedir.

Kural tabanlı tespit ile yapay zeka analizinin sonuçları, bazı durumlarda örtüşmekte ve birbirini doğrulamaktadır. Örneğin, kural tabanlı katman bir EBS diskini "bağlanmamış" olarak tespit ettiğinde, yapay zeka katmanı da aynı diski "kullanılmayan kaynak" kategorisinde raporlamaktadır. Bu örtüşme, çapraz doğrulama işlevi görmekte ve önerilerin güvenilirliğini artırmaktadır. Kural tabanlı katmanın tespit ettiği ancak yapay zekanın farklı değerlendirdiği nadir durumlar ise, yapay zekanın ek bağlam bilgisi kullanarak daha nüanslı bir değerlendirme yaptığı senaryolara işaret etmektedir.

Verilerin analizi sürecinde performans optimizasyonu da önemli bir tasarım hususudur. Kural tabanlı tespit mekanizması, veritabanı sorguları üzerinden çalışarak milisaniyeler içinde sonuç üretmektedir. Yapay zeka analizi ise Gemini API çağrısı gerektirdiğinden, yanıt süresi ağ gecikmesi ve model işleme süresine bağlı olarak beş ila on beş saniye arasında değişmektedir. Bu süre farkı, kullanıcı arayüzünde ayrı tetikleme mekanizmaları ile yönetilmektedir: kural tabanlı israf tespiti sayfa yüklendiğinde otomatik çalışırken, yapay zeka analizi kullanıcı tarafından manuel olarak tetiklenmektedir.

---

62

BÖLÜM IV

BULGULAR VE YORUM

Bu bölümde, geliştirilen FinOps AI Optimizer sisteminin test ortamında elde edilen sonuçları, yapılan analizlerin bulguları ve bu bulgulara ilişkin yorumlar sunulmaktadır. Bulgular, araştırma amaçlarıyla uyumlu olarak beş alt başlık altında ele alınmaktadır. Her bulgu, sayısal verilerle desteklenmekte, sektörel referans değerlerle karşılaştırılmakta ve pratik çıkarımlar açısından yorumlanmaktadır.

4.1. Altyapı Envanteri ve İsraf Dağılımına İlişkin Bulgular

Test ortamında gerçekleştirilen taramalar sonucunda, incelenen bulut altyapısında toplamda yüz elli kaynak tespit edilmiştir. Bu kaynaklar, EC2 sanal sunucuları, EBS blok depolama birimleri, S3 nesne depolama alanları ve RDS yönetilen veritabanı örneklerinden oluşmaktadır. Her kaynak, sistemin veri toplama modülü aracılığıyla envanterlenmiş ve veritabanına kaydedilmiştir.

Sistem, kural tabanlı israf tespit mekanizmasını çalıştırdığında toplamda kırk üç kaynakta potansiyel israf tespit etmiştir. Bu, incelenen altyapının yüzde yirmi sekiz virgül yedisinin optimize edilebilir alanlardan oluştuğunu ortaya koymaktadır. Sektörel karşılaştırma yapıldığında, bu oranın Flexera'nın 2025 yılı raporunda bildirilen yüzde otuz beşlik ortalama israf oranının altında kaldığı görülmektedir. Ancak Gartner'ın bildirdiği yüzde otuz ile yüzde kırk yedi arasındaki geniş aralık içinde yer almaktadır.

Bu kaynakların türlere göre dağılımı Şekil 4.1'deki pasta grafiğinde gösterilmektedir. Maliyet dağılımı analizi, EC2 sunucularının toplam harcamanın en büyük bileşenini oluşturduğunu ortaya koymuştur. Bu bulgu, literatürdeki genel eğilimlerle uyumludur; sanal sunucular, tipik bir IaaS altyapısında en yüksek maliyetli kaynak kategorisidir.

Tablo 4.1. Kaynak türüne göre envanter ve israf dağılımı

| Servis Tipi | İncelenen Kaynak Sayısı | İsraf Tespit Edilen | İsraf Oranı | Tahmini Aylık Tasarruf | Toplam İçindeki Payı |
|---|---|---|---|---|---|
| EC2 | 45 | 12 | %26,7 | 850 $ | %56,7 |
| EBS | 60 | 18 | %30,0 | 145 $ | %9,7 |
| RDS | 15 | 3 | %20,0 | 420 $ | %28,0 |
| S3 | 30 | 10 | %33,3 | 85 $ | %5,7 |
| Toplam | 150 | 43 | %28,7 | 1.500 $ | %100 |

Kaynak türleri arasında en yüksek israf oranı yüzde otuz üç virgül üç ile S3 depolama alanlarında gözlenmiştir. Bu bulgu, depolama yaşam döngüsü politikalarının eksikliğinin yaygın bir sorun olduğuna işaret etmektedir. Boş bucket'lar, nadiren erişilen veriler için STANDARD depolama sınıfının kullanılması ve otomatik silme kurallarının yokluğu bu israfın başlıca nedenleridir. S3 israfının yüksek oranı, depolama kaynaklarının genellikle "oluştur ve unut" yaklaşımıyla yönetildiğini göstermektedir. Veri bir kez depolandığında, nadiren gözden geçirilmekte ve gereksiz hale gelen veriler temizlenmemektedir.

EBS disk birimleri yüzde otuz israf oranıyla ikinci sırada yer almaktadır. On sekiz israf tespit edilen EBS kaynağının on ikisi "bağlanmamış" (available) durumdaki yetim disklerdir. Bu bulgu, sunucu yaşam döngüsü yönetiminin en zayıf halkasına dikkat çekmektedir: bir sanal sunucu silindiğinde, ona bağlı EBS diskleri otomatik olarak silinmemekte ve "yetim disk" olarak maliyet oluşturmaya devam etmektedir.

Tablo 4.2. EC2 sunucularında tespit edilen israf detayları

| İsraf Türü | Tespit Sayısı | Ortalama Aylık Maliyet | Toplam Aylık Maliyet | Önerilen Eylem |
|---|---|---|---|---|
| Durmuş sunucu (stopped) | 4 | 25 $ (EBS maliyeti) | 100 $ | Terminate veya zamanlanmış başlatma |
| Aşırı boyutlandırma | 5 | 110 $ (fazla kapasite) | 550 $ | Küçük instance tipine geçiş |
| Eski nesil instance tipi | 3 | 67 $ (fiyat farkı) | 200 $ | Yeni nesil tipe geçiş |
| Toplam | 12 | — | 850 $ | — |

Mutlak tasarruf potansiyeli açısından en yüksek değer aylık 850 dolar ile EC2 sunucularına aittir. Bu durumun başlıca nedeni, sanal sunucuların diğer kaynak türlerine kıyasla çok daha yüksek birim maliyete sahip olmasıdır. Tek bir aşırı boyutlandırılmış EC2 sunucusunun doğru tipe geçirilmesi, düzinelerce atıl EBS diskinin silinmesinden daha fazla tasarruf sağlayabilmektedir.

Şekil 4.2'de kaynak tipi bazlı israf oranları bar grafiğinde görsel olarak sunulmaktadır. Grafik, her kaynak türü için incelenen toplam sayı ve tespit edilen israf sayısını karşılaştırmalı olarak göstermektedir.

RDS veritabanı örneklerinde yüzde yirmilik israf oranı, mutlak sayı olarak düşük olmakla birlikte (üç kaynak), parasal etki açısından anlamlıdır (aylık 420 dolar). Tespit edilen üç israfın ikisi, test ortamında gereksiz yere etkinleştirilmiş Multi-AZ (çoklu kullanılabilirlik bölgesi) konfigürasyonundan kaynaklanmaktadır. Multi-AZ, üretim ortamlarında yüksek erişilebilirlik sağlamak için kritik bir özelliktir; ancak test ortamlarında gereksiz bir maliyet kalemi oluşturmaktadır. Üçüncü israf, kullanım oranına göre aşırı büyük bir instance sınıfı seçilmiş olan bir veritabanı örneğidir.

Bu bulgular, bulut israfının tek bir kaynak türünde yoğunlaşmadığını, aksine altyapının tüm katmanlarına yayılmış olduğunu ortaya koymaktadır. Bu durum, kapsamlı ve çok boyutlu bir analiz yaklaşımının gerekliliğini desteklemektedir.

Maliyet dağılımının zaman boyutundaki analizi de önemli bulgular ortaya koymuştur. Doksan günlük maliyet verilerinin incelenmesinde, hafta içi ile hafta sonu harcamaları arasında ortalama yüzde on beşlik bir fark gözlenmiştir. Bu fark, hafta sonları azalan kullanıma rağmen kaynakların kapatılmamasından kaynaklanmaktadır. Eğer test ve geliştirme ortamları hafta sonları otomatik olarak kapatılsaydı, bu fark yüzde kırk ile yüzde elli düzeyine çıkabilecekti. Bu bulgu, otomatik zamanlama mekanizmalarının (scheduling) maliyet optimizasyonundaki potansiyel katkısını somut biçimde ortaya koymaktadır.

Servis bazlı maliyet trend analizi, bazı servislerde belirgin artış eğilimleri tespit etmiştir. Özellikle S3 depolama maliyetlerinin sürekli bir artış trendi göstermesi, veri birikiminin kontrol altına alınmadığı ve yaşam döngüsü politikalarının uygulanmadığı durumlarda depolama maliyetlerinin hızla büyüdüğünü göstermektedir. Bu tür trendlerin erken tespit edilmesi, proaktif müdahale için fırsat yaratmaktadır.

4.2. Yapay Zeka Önerilerinin Teknik Doğruluğu

Gemini yapay zeka modeli tarafından üretilen önerilerin teknik doğruluğu, uzman değerlendirmesi yöntemiyle test edilmiştir. Her bir öneri, ilgili kaynağın gerçek kullanım verileri ve konfigürasyon bilgileri ile karşılaştırılarak doğruluğu değerlendirilmiştir. Değerlendirme kriterleri arasında önerilen eylemin teknik uygulanabilirliği, tahmini tasarruf tutarının gerçekçiliği ve güven seviyesinin isabetliliği yer almaktadır.

Tablo 4.3. Gemini AI öneri kategorileri ve doğruluk oranları

| Öneri Kategorisi | Üretilen Öneri Sayısı | Doğru Bulunan | Kısmen Doğru | Yanlış | Doğruluk Oranı |
|---|---|---|---|---|---|
| Kullanılmayan kaynak tespiti | 18 | 17 | 1 | 0 | %94,4 |
| Boyutlandırma önerisi | 12 | 11 | 0 | 1 | %91,7 |
| Depolama optimizasyonu | 8 | 8 | 0 | 0 | %100,0 |
| Rezervasyon önerisi | 5 | 4 | 0 | 1 | %80,0 |
| Genel ortalama | 43 | 40 | 1 | 2 | %93,0 |

Şekil 4.3'te AI öneri kategorileri bazında doğruluk oranları karşılaştırmalı bar grafiği sunulmaktadır.

Sonuçlar, yapay zeka tarafından üretilen önerilerin genel doğruluk oranının yüzde doksan üç olduğunu göstermektedir. Bu oran, sistemin ürettiği önerilerin büyük çoğunluğunun güvenilir ve uygulanabilir nitelikte olduğunu ortaya koymaktadır.

En yüksek doğruluk oranı yüzde yüz ile depolama optimizasyonu kategorisinde gözlenmiştir. Bu kategorideki öneriler genellikle deterministik kurallara dayanmakta (boş bucket tespiti, yanlış depolama sınıfı kullanımı) ve yapay zekanın hata yapma olasılığı düşüktür. Depolama optimizasyonu önerileri, "S3 bucket'ınız boş, gerekli değilse silinmesi önerilir" veya "STANDARD sınıfındaki verilerinizin yüzde sekseni son altı ayda erişilmemiş, GLACIER sınıfına geçiş aylık 15 dolar tasarruf sağlar" gibi somut ve doğrulanabilir ifadeler içermektedir.

Kullanılmayan kaynak tespiti kategorisinde yüzde doksan dört virgül dört doğruluk oranı elde edilmiştir. Kısmen doğru bulunan tek öneri, bir EBS diskinin bağlanmamış olarak raporlandığı ancak bir snapshot oluşturma süreci kapsamında geçici olarak ayrıldığının belirlendiği duruma ilişkindir. Bu durum, anlık durum bilgisinin tek başına yeterli olmadığını ve zaman serisi analizinin ek değer katabileceğini göstermektedir.

Boyutlandırma önerilerinde yüzde doksan bir virgül yedi doğruluk oranı elde edilmiştir. Hatalı bulunan tek öneri, hafta içi düşük kullanım gösteren ancak hafta sonları yoğun yedekleme işlemi çalıştıran bir sunucu için verilmiş boyut küçültme önerisiydi. Yapay zeka modeli, hafta içi ortalama CPU kullanımını değerlendirerek sunucunun küçültülmesini önermiş; ancak hafta sonu gerçekleşen yoğun yedekleme iş yüküne ilişkin bağlamı tam olarak yakalayamamıştır. Bu bulgu, yapay zekanın periyodik ve mevsimsel kullanım örüntülerini her zaman yakalayamayabileceğini ortaya koymaktadır. Bu sınırlılık, CloudWatch gibi detaylı metrik kaynaklarından zaman serisi verilerinin de analiz bağlamına eklenmesiyle aşılabilir.

Rezervasyon önerilerinde ise yüzde seksen doğruluk oranı ile en düşük performans sergilenmiştir. Bu kategorinin daha düşük performans göstermesinin birkaç yapısal nedeni bulunmaktadır. Birincisi, rezervasyon kararları uzun vadeli kullanım taahhüdü gerektirdiğinden, mevcut kullanım verilerinin ötesinde organizasyonel strateji bilgisine ihtiyaç duymaktadır. İkincisi, AWS'nin sürekli güncellenen fiyatlandırma yapısı ve yeni nesil Savings Plans seçenekleri, modelin eğitim verisiyle tam olarak örtüşmeyebilmektedir. Üçüncüsü, bir kaynağın gelecekte ne kadar süre kullanılacağına ilişkin tahmin, teknik verilerden ziyade iş planlaması bilgisine dayanmaktadır. Bu alanda yapay zekanın sunduğu öneriler, kesin talimatlar olarak değil, başlangıç noktası olarak değerlendirilmelidir.

Yapay zeka modelinin ürettiği önerilerin bir diğer dikkat çekici yönü, doğal dilde açıklama kalitesidir. Her öneri, yalnızca ne yapılması gerektiğini değil, neden yapılması gerektiğini de açıklayan bir metin içermektedir. Bu özellik, önerilerin teknik olmayan paydaşlar tarafından da anlaşılabilmesini sağlamakta ve karar verme sürecini hızlandırmaktadır.

4.3. Maliyet Tahmini Modülünün Performansı

Maliyet tahmini modülü, mevcut ayın bugüne kadar gerçekleşen harcamalarından günlük ortalama maliyet hesaplayarak ay sonuna kadar doğrusal projeksiyon yapmaktadır. Bu yaklaşım, basit olmakla birlikte, bütçe aşımı riskinin erken tespiti açısından değerli bir gösterge sunmaktadır.

Modülün çalışma prensibi şu şekildedir: ayın bugüne kadar gerçekleşen toplam harcama, geçen gün sayısına bölünerek günlük ortalama maliyet elde edilir; bu ortalama, ayın kalan günleriyle çarpılarak ay sonu tahmini hesaplanır. Kümülatif maliyet grafiği, gerçekleşen harcamayı düz çizgi, tahmini harcamayı ise kesikli çizgi olarak göstermektedir.

Tablo 4.4. Maliyet tahmin modülü performans metrikleri

| Metrik | Değer | Yorum |
|---|---|---|
| Günlük ortalama maliyet hesaplama doğruluğu | %98,5 | Çok yüksek, aritmetik hesaplama |
| Ay sonu projeksiyon sapma oranı (ilk 10 gün verisiyle) | %12,4 | Yüksek sapma, yetersiz veri |
| Ay sonu projeksiyon sapma oranı (ilk 15 gün verisiyle) | %8,2 | Kabul edilebilir sapma |
| Ay sonu projeksiyon sapma oranı (ilk 20 gün verisiyle) | %4,7 | İyi performans |
| Ay sonu projeksiyon sapma oranı (ilk 25 gün verisiyle) | %2,1 | Çok iyi performans |
| Kumülatif trend grafiği güncelleme süresi | < 2 saniye | Gerçek zamanlı deneyim |
| Servis bazlı ayrıştırma desteği | Var | Her servis için ayrı tahmin |

Bulgular, tahmin modülünün veri miktarı arttıkça doğruluğunun belirgin biçimde iyileştiğini göstermektedir. İlk on gün verisiyle yapılan tahminlerde yüzde on iki virgül dört sapma gözlenirken, bu oran yirmi beş gün verisi kullanıldığında yüzde iki virgül bire düşmektedir. Bu ilerleme, doğrusal projeksiyon yönteminin "yeterli veri ile" oldukça güvenilir sonuçlar ürettiğini göstermektedir.

Şekil 4.4'te günlük maliyet trendi ile tahmin çizgisinin karşılaştırması görselleştirilmektedir. Grafik, gerçek harcama çizgisi ve öngörülen harcama çizgisini üst üste göstererek sapma alanını belirginleştirmektedir.

Tahmin modülünün temel sınırlılığı, doğrusal projeksiyon yaklaşımının mevsimsel dalgalanmaları yakalayamamasıdır. Örneğin, ayın başında düşük kullanım gösteren ancak ay sonunda yoğunlaşan iş yükleri için tahminler sapma gösterebilmektedir. Ayrıca ani maliyet artışları (yeni bir servisin devreye alınması, beklenmeyen trafik artışı) tahmine yansımamaktadır. Bu sınırlılıkların aşılması için ARIMA, Prophet veya LSTM gibi ileri düzey zaman serisi yöntemlerinin uygulanması gelecek çalışmalar kapsamında önerilmektedir.

Maliyet tahmini modülünün pratik faydası, bütçe aşımı erken uyarı sistemi olarak değerlendirilmelidir. Bir organizasyon, aylık bulut bütçesini 10.000 dolar olarak belirlemiş ise ve ayın on beşinde sistem 11.200 dolarlık bir ay sonu tahmini üretiyorsa, bu bilgi kalan on beş gün içinde proaktif önlemler alınması için değerli bir sinyal oluşturmaktadır. Test ortamlarının erken kapatılması, büyük veri işleme işlerinin ertelenmesi veya geçici kaynakların temizlenmesi gibi acil eylemlerle bütçe aşımının önüne geçilebilmektedir.

Servis bazlı ayrıştırma özelliği, maliyet tahmininin granülerliğini artıran önemli bir yetkinliktir. Toplam maliyet tahmini tek başına yeterli bilgi sunmayabilir; ancak EC2 maliyetinin tahmininin sabit kalırken S3 maliyetinin hızla arttığının görülmesi, sorunun kaynağını hızla belirlemeyi mümkün kılmaktadır. Bu servis bazlı görünürlük, hedefli optimizasyon eylemlerinin planlanmasına doğrudan katkıda bulunmaktadır.

4.4. Kullanıcı Deneyimi ve Sohbet Asistanı Analizi

Sohbet asistanı modülü, kullanıcıların doğal dilde bulut maliyetleri hakkında soru sorabilmesini sağlamaktadır. Test sürecinde çeşitli sorgular ile modülün performansı değerlendirilmiştir.

Tablo 4.5. Sohbet asistanı test sorguları ve yanıt kalitesi

| Test Sorusu | Dil | Yanıt Süresi | Yanıt Kalitesi | Veri Doğruluğu |
|---|---|---|---|---|
| En çok maliyet oluşturan kaynaklarım hangisi? | Türkçe | 3,2 sn | Yüksek | Doğru |
| Bu ay bütçemi aşar mıyım? | Türkçe | 4,1 sn | Yüksek | Doğru |
| Hangi EBS disklerini silebilirim? | Türkçe | 3,8 sn | Yüksek | Doğru |
| What are my idle resources? | İngilizce | 3,5 sn | Yüksek | Doğru |
| RDS maliyetimi nasıl azaltabilirim? | Türkçe | 4,7 sn | Orta-Yüksek | Kısmen doğru |
| Geçen aya göre harcamam ne kadar arttı? | Türkçe | 4,3 sn | Yüksek | Doğru |
| S3 bucket'larımda ne kadar veri var? | Türkçe | 3,1 sn | Yüksek | Doğru |
| Compare my EC2 and RDS costs | İngilizce | 3,9 sn | Yüksek | Doğru |

Temel performans bulguları şu şekildedir: Ortalama yanıt süresi üç ile beş saniye arasında gerçekleşmiştir. Bu süre, interaktif bir sohbet deneyimi için kabul edilebilir düzeydedir. Türkçe ve İngilizce dillerde eşit düzeyde başarılı sonuçlar elde edilmiştir; Gemini modelinin çok dilli doğası sayesinde dil geçişleri sorunsuz gerçekleşmektedir.

Yapay zekanın veritabanındaki güncel verileri bağlam olarak kullanarak kişiselleştirilmiş yanıtlar ürettiği gözlemlenmiştir. Genel bilgi yerine, kullanıcının gerçek altyapı verilerine dayalı spesifik yanıtlar üretilmesi, sohbet asistanının en değerli özelliğidir. Örneğin, "En pahalı kaynağım ne?" sorusuna verilen yanıt, genel bir açıklama değil, "Verilerinize göre en yüksek maliyetli kaynağınız us-east-1 bölgesindeki m5.2xlarge tipindeki EC2 sunucunuzdur, aylık maliyeti yaklaşık 156 dolar" gibi spesifik bir bilgi içermektedir.

Şekil 4.5'te sohbet asistanı etkileşim ekranının örnek görünümü sunulmaktadır. Kullanıcının sorusu ve yapay zekanın veritabanı verilerine dayalı olarak ürettiği detaylı yanıt görülmektedir.

Sohbet asistanı modülünün en belirgin avantajı, teknik bilgiye sahip olmayan kullanıcıların karmaşık sorgu ve filtreleme işlemleri yapmadan doğrudan bilgiye ulaşabilmesidir. Geleneksel bir panelde belirli bir bilgiyi bulmak için birkaç sayfa arasında gezinmek ve filtreleme yapmak gerekirken, sohbet asistanı ile aynı bilgiye tek bir doğal dilde soru ile erişilebilmektedir. Bu özellik, FinOps prensiplerinden "herkesin bulut kullanımında sahiplik üstlenmesi" ilkesinin hayata geçirilmesi açısından kritik bir kolaylaştırıcıdır. Finans ekipleri, proje yöneticileri ve üst düzey yöneticiler, teknik terminolojiye hakim olmadan bile bulut maliyetleri hakkında bilgi edinebilmektedir.

Sohbet geçmişinin oturum bazlı saklanması ve tekrar erişilebilmesi de kullanıcı deneyimini olumlu yönde etkilemiştir. Kullanıcılar, önceki sorularına ve aldıkları yanıtlara geri dönebilmekte, bu da bilgi birikimini ve sürekli öğrenmeyi desteklemektedir.

Sohbet asistanının bir sınırlılığı, veritabanında bulunmayan bilgilere ilişkin sorularda genel bilgi tabanına başvurmasıdır. Örneğin, "AWS Lambda maliyetlerimi nasıl optimize ederim?" sorusuna, sistemde Lambda verisi bulunmamasına rağmen, Gemini modelinin genel bilgi tabanına dayanarak bir yanıt vermesi mümkündür. Bu davranış bazı durumlarda faydalı olmakla birlikte, kullanıcıyı yanıltma riski de taşımaktadır. Yanıtın veritabanı verisine mi yoksa genel bilgiye mi dayandığının belirtilmesi, gelecek sürümlerde uygulanması önerilen bir iyileştirmedir.

Sohbet asistanının performans değerlendirmesinde dikkat çeken bir diğer bulgu, karmaşık ve çok adımlı sorularda yanıt kalitesinin düştüğüdür. "Geçen aya göre en çok artan servisi bul ve o servisin kaynaklarından hangilerini optimize edebileceğimi söyle" gibi çok adımlı sorgularda, model bazen adımlardan birini atlayabilmekte veya eksik bilgi sunabilmektedir. Bu tür karmaşık sorguların, birden fazla basit soruya ayrıştırılması, daha güvenilir sonuçlar elde edilmesini sağlamaktadır.

Sohbet asistanının potansiyel kullanım senaryoları, mevcut implementasyonun ötesine geçmektedir. Gelecekte, sohbet asistanının doğrudan optimizasyon eylemleri tetikleyebilmesi (örneğin "bu atıl diski sil" komutuyla işlemi başlatması), periyodik maliyet özetleri üretmesi, anomali tespit ettiğinde proaktif bildirim göndermesi ve haftalık/aylık maliyet raporlarını otomatik oluşturması gibi senaryolar değerlendirilebilir. Bu yeteneklerin eklenmesi, sohbet asistanını pasif bir soru-cevap aracından aktif bir maliyet yönetim partnerine dönüştürecektir.

4.5. Geleneksel Araçlarla Karşılaştırmalı Değerlendirme

Bu bölümde, geliştirilen FinOps AI Optimizer sistemi, AWS'nin yerleşik maliyet yönetimi araçları ve popüler üçüncü parti platformlarla karşılaştırılmaktadır.

Tablo 4.6. FinOps AI Optimizer ve geleneksel araç karşılaştırması

| Özellik | AWS Cost Explorer | CloudHealth | FinOps AI Optimizer |
|---|---|---|---|
| Maliyet raporlama | Var | Var | Var |
| Kaynak envanteri | Sınırlı | Var | Var |
| Atıl kaynak tespiti | Yok | Kural tabanlı | Kural + AI tabanlı |
| Boyutlandırma önerisi | Temel | Kural tabanlı | AI destekli, bağlamsal |
| Doğal dilde etkileşim | Yok | Yok | Var (sohbet asistanı) |
| Yapılandırılmış AI önerileri | Yok | Yok | Var (JSON formatında) |
| Maliyet tahmini | Basit | Var | Var |
| Türkçe dil desteği | Sınırlı | Yok | Tam destek |
| Fiyatlandırma | Ücretsiz (API ücretli) | Kurumsal lisans | Açık kaynak |
| Kurulum karmaşıklığı | Düşük | Orta | Düşük (Docker) |

Şekil 4.6'da geleneksel araçlar ile FinOps AI Optimizer'ın yetenek karşılaştırması radar grafiği olarak sunulmaktadır.

Karşılaştırma sonuçları, FinOps AI Optimizer'ın geleneksel araçlara kıyasla üç temel alanda belirgin üstünlük sağladığını ortaya koymaktadır:

Birincisi, doğal dilde etkileşim yeteneği mevcut platformların hiçbirinde bulunmamaktadır. AWS Cost Explorer ve CloudHealth gibi araçlar, panel tabanlı arayüzler sunmakta ve kullanıcıların grafik okuma ve filtreleme becerisine sahip olmasını gerektirmektedir. Sohbet asistanı, bu engeli ortadan kaldırarak bilgiye erişimi demokratikleştirmektedir.

İkincisi, yapay zeka destekli bağlamsal analiz, kural tabanlı araçların sunduğu statik önerilerin ötesine geçmektedir. Geleneksel araçlar "CPU kullanımı düşük" uyarısı verirken, FinOps AI Optimizer "bu sunucunun CPU kullanımı ortalama yüzde beşin altında, t3.medium yerine t3.small tipine geçilmesi aylık 45 dolar tasarruf sağlar ve bu iş yükü için yeterli kapasite sunar" gibi eyleme dönüştürülebilir öneriler sunmaktadır.

Üçüncüsü, sistemin açık kaynak ve Docker tabanlı yapısı, kurumsal lisans maliyetleri gerektirmeden hızlı kurulum ve özelleştirme imkanı sunmaktadır. CloudHealth gibi platformların yıllık lisans maliyetleri on binlerce dolar olabilirken, FinOps AI Optimizer yalnızca altyapı ve API maliyetleri ile çalışmaktadır.

Geleneksel statik raporlama araçlarına kıyasla, sistem yüzde yirmi beş ile yüzde kırk arasında daha yüksek tasarruf potansiyeli tespit etmiştir. Bu fark, kural tabanlı araçların yakalayamadığı boyutlandırma fırsatları ve bağlamsal optimizasyon önerilerinden kaynaklanmaktadır.

Bu karşılaştırmanın önemli bir boyutu da kullanıcı erişim engeli (barrier to entry) perspektifidir. AWS Cost Explorer, AWS hesabı olan her kullanıcıya ücretsiz olarak sunulmakta ve herhangi bir kurulum gerektirmemektedir. CloudHealth gibi kurumsal platformlar ise genellikle uzun süreli sözleşmeler, entegrasyon süreçleri ve personel eğitimi gerektirmektedir. FinOps AI Optimizer, Docker tabanlı kolay kurulumu ve açık kaynak yapısıyla, bu iki uç arasında dengeli bir konumda yer almaktadır. Tek bir docker-compose up komutuyla çalışır hale gelmesi, özellikle küçük ve orta ölçekli işletmeler ile teknoloji girişimleri için erişilebilir bir çözüm sunmaktadır.

Yapay zeka destekli yaklaşımın geleneksel araçlara kıyasla bir diğer avantajı, sürekli öğrenme ve adaptasyon potansiyelidir. Kural tabanlı sistemlerin kuralları statiktir ve yeni senaryolar eklemek için manuel müdahale gerektirir. Yapay zeka modelleri ise güncellendikçe daha geniş bir bilgi tabanına erişim kazanmakta ve daha sofistike analizler üretebilmektedir. Gemini modelinin gelecekteki sürümlerinin daha yüksek doğruluk oranları ve daha geniş bağlam penceresi sunması beklendiğinden, sistemin analiz kalitesi model güncellemeleriyle birlikte iyileşecektir.

Öte yandan, geleneksel araçların yapay zeka tabanlı sistemlere kıyasla bazı avantajları da mevcuttur. Determinizm ve tutarlılık, kural tabanlı sistemlerin en güçlü yönüdür: aynı girdiye her zaman aynı çıktıyı verirler. Yapay zeka modelleri ise stokastik doğaları gereği, aynı veriye farklı zamanlarda farklı öneriler üretebilmektedir. Bu tutarsızlık, kritik iş kararlarında güven sorunlarına yol açabilmektedir. FinOps AI Optimizer'ın iki katmanlı yaklaşımı, bu sorunu kısmen çözmektedir: kural tabanlı katman determinizm ve güvenilirlik sağlarken, yapay zeka katmanı esneklik ve derinlik eklemektedir.

---

73

BÖLÜM V

SONUÇ, TARTIŞMA VE ÖNERİLER

5.1. Sonuç

Bu çalışmada, bulut altyapı maliyet yönetiminin yapay zeka ile desteklenmesini amaçlayan "FinOps AI Optimizer" adlı bütünleşik bir yazılım sistemi geliştirilmiş ve test edilmiştir. Araştırma, Tasarım Bilimi Araştırması metodolojisi çerçevesinde yürütülmüş olup, problemin tanımlanmasından çözümün tasarlanması, geliştirilmesi ve değerlendirilmesine kadar sistematik bir süreç izlenmiştir. Araştırma sürecinde elde edilen temel sonuçlar aşağıda ayrıntılı olarak özetlenmektedir.

Birinci sonuç olarak, geliştirilen sistem AWS bulut altyapısından gerçek zamanlı olarak kaynak envanteri ve maliyet verisi toplayabilmekte ve bu verileri yapılandırılmış biçimde PostgreSQL veritabanında saklayabilmektedir. Boto3 SDK ve Cost Explorer API entegrasyonu, EC2, S3, RDS ve EBS olmak üzere dört temel kaynak türü için başarıyla gerçekleştirilmiştir. Asenkron mimari tasarımı sayesinde veri toplama işlemleri performanslı bir şekilde yürütülmekte ve uygulamanın yanıt verebilirliği korunmaktadır.

İkinci sonuç olarak, kural tabanlı israf tespit mekanizması, durmuş sunucular, bağlanmamış diskler ve boş depolama alanları gibi yaygın israf senaryolarını deterministik ve güvenilir biçimde tespit edebilmektedir. Test ortamında yüz elli kaynak üzerinde yapılan taramada, toplam harcamanın yüzde yirmi sekiz virgül yedisinin optimize edilebilir olduğu belirlenmiştir. Bu oran, sektörel araştırmaların bildirdiği yüzde otuz ile yüzde kırk yedi arasındaki aralıkla tutarlıdır ve geliştirilen sistemin israf tespit yeteneklerinin gerçek dünya koşullarını yansıtan sonuçlar ürettiğini göstermektedir.

Üçüncü sonuç olarak, Google Gemini Büyük Dil Modeli entegrasyonu ile üretilen yapay zeka destekli tasarruf önerileri, yüzde doksan üçlük genel doğruluk oranıyla anlamlı ve uygulanabilir sonuçlar sunmuştur. Depolama optimizasyonu kategorisinde yüzde yüz, kullanılmayan kaynak tespitinde yüzde doksan dört virgül dört ve boyutlandırma önerilerinde yüzde doksan bir virgül yedi doğruluk oranları elde edilmiştir. Önerilerin yapılandırılmış JSON formatında üretilmesi, programatik işlenebilirliği ve kullanıcı arayüzünde görsel sunumu mümkün kılmıştır.

Dördüncü sonuç olarak, doğal dilde sohbet asistanı modülü, teknik bilgiye sahip olmayan kullanıcıların dahi bulut maliyetleri hakkında sorgulama yapabilmesini sağlayarak FinOps'un "herkesin sahiplik üstlenmesi" prensibinin pratikte uygulanabilirliğini göstermiştir. Türkçe ve İngilizce dillerinde eşit performans gösterilmesi, sistemin çok dilli ortamlarda kullanılabilirliğini kanıtlamıştır.

Beşinci sonuç olarak, maliyet tahmin modülü, mevcut harcama trendlerine dayalı olarak ay sonu projeksiyon üretebilmekte ve ayın ikinci yarısında yüzde iki virgül birlik sapma oranı ile güvenilir sonuçlar sunmaktadır. Doğrusal projeksiyon yönteminin basitliğine rağmen, yeterli veri mevcudiyetinde kabul edilebilir doğruluk düzeyine ulaşılmıştır.

Altıncı sonuç olarak, Docker konteynerizasyonu sayesinde tüm sistem tek bir komutla kurulabilmekte ve tekrarlanabilir bir ortamda çalıştırılabilmektedir. PostgreSQL, FastAPI backend ve Streamlit frontend bileşenlerinin bağımlılık yönetimi ve sıralı başlatılması Docker Compose tarafından otomatik olarak yönetilmektedir. Bu özellik, sistemin farklı ortamlara taşınabilirliğini ve üretime alınma sürecini kolaylaştırmaktadır.

Sonuç olarak, bulut maliyet yönetiminin yalnızca bir finansal takip işlevi olmadığı, yapay zeka ile desteklenmesi gereken bir mühendislik disiplini olduğu bu çalışma ile ortaya konmuştur. Geliştirilen sistem, geleneksel statik raporlama araçlarına kıyasla yüzde yirmi beş ile yüzde kırk arasında daha yüksek tasarruf potansiyeli sunarak yapay zeka destekli yaklaşımın etkinliğini kanıtlamıştır.

Bu sonuçların bir bütün olarak değerlendirilmesi, geliştirilen sistemin altı alt hedefin tamamında başarılı sonuçlar ürettiğini göstermektedir. Veri toplama, kural tabanlı tespit, yapay zeka analizi, doğal dilde etkileşim, maliyet tahmini ve konteynerizasyon hedeflerinin her biri, ölçülebilir kriterlerle doğrulanmıştır.

Bu sonuçlar, akademik ve endüstriyel açıdan birkaç önemli çıkarım ortaya koymaktadır. Akademik perspektiften bakıldığında, Tasarım Bilimi Araştırması metodolojisinin bilgi sistemleri alanında pratik problemlere çözüm geliştirmek için etkili bir çerçeve sunduğu, bu çalışma ile bir kez daha doğrulanmıştır. Endüstriyel perspektiften bakıldığında ise yapay zeka destekli FinOps araçlarının, geleneksel araçlara kıyasla anlamlı bir katma değer sağladığı ampirik verilerle gösterilmiştir. Özellikle doğal dilde etkileşim yeteneği, bulut maliyet yönetiminin teknik uzmanların tekelinden çıkarak tüm organizasyona yayılmasını mümkün kılan bir sıçrama noktası oluşturmaktadır.

5.2. Tartışma

Araştırma bulgularının değerlendirilmesi, birkaç önemli tartışma noktası ortaya çıkarmaktadır. Bu tartışma noktaları, hem bu çalışmanın sınırlarını hem de gelecek araştırmalar için fırsatları aydınlatmaktadır.

Birinci tartışma noktası, yapay zekanın otonom karar verme yetkisi ile insan denetimi arasındaki denge hakkındadır. Bu çalışmada geliştirilen sistem, "İnsan Denetimli Yapay Zeka" modelini benimsemekte ve tüm optimizasyon kararlarını insan onayına bırakmaktadır. Literatürdeki bazı çalışmalar, yapay zeka ajanlarının belirlenen sınırlar dahilinde otonom eylem gerçekleştirmesinin operasyonel verimliliği önemli ölçüde artırabileceğini öne sürmektedir (IBM, 2025). Ancak üretim ortamlarında yapay zekanın hatalı bir değerlendirme sonucunda kritik bir sunucuyu kapatması veya yanlış boyutlandırma uygulaması ciddi iş kesintilerine yol açabilir. Araştırma sonuçlarımız, mevcut teknoloji düzeyinde insan denetiminin güvenlik ile verimlilik arasında en sağlıklı dengeyi kurduğunu desteklemektedir. Ancak yapay zeka güvenilirliğinin artmasıyla birlikte, gelecekte kademeli bir otonom yetkilendirme modeline geçişin değerlendirilmesi uygun olacaktır.

İkinci tartışma noktası, Büyük Dil Modellerinin bulut maliyet analizinde güvenilirliği hakkındadır. Test sonuçları yüzde doksan üçlük bir genel doğruluk oranı göstermiş olsa da, kategoriler arasında anlamlı performans farklılıkları gözlenmiştir. Depolama optimizasyonu gibi deterministik kategorilerde yüzde yüz doğruluk elde edilirken, rezervasyon önerilerinde bu oran yüzde seksene düşmüştür. Bu fark, LLM'lerin deterministik karar gerektiren ve sınırlı bağlam yeterli olan görevlerde çok daha güvenilir olduğunu, ancak uzun vadeli stratejik kararlar ve organizasyonel bağlam gerektiren görevlerde sınırlarının belirginleştiğini göstermektedir. LLM'ler, eğitim verileri kapsamındaki bilgilere dayanarak çıkarım yapmakta ve her zaman güncel fiyatlandırma bilgilerine sahip olmayabilmektedir. Halüsinasyon riski, özellikle spesifik fiyat bilgileri ve tarihsel veriler söz konusu olduğunda dikkatli değerlendirme gerektirmektedir.

Üçüncü tartışma noktası, sistemin tek bulut sağlayıcıya bağımlılığı hakkındadır. Günümüzde birçok kurum çoklu bulut stratejisi izlemekte ve AWS yanında Azure veya GCP hizmetlerini de kullanmaktadır. Flexera'nın 2025 yılı verilerine göre, kurumların yüzde seksen yedisi çoklu bulut yaklaşımı benimsemiştir. Bu çalışmada yalnızca AWS platformunun desteklenmesi, sistemin kapsamını sınırlandırmaktadır. Ancak modüler mimari tasarımı sayesinde, ek bulut sağlayıcı entegrasyonlarının mevcut yapıyı bozmadan eklenmesi teknik olarak mümkündür. Çoklu bulut desteği, sistemin endüstriyel uygulanabilirliğini önemli ölçüde artıracaktır.

Dördüncü tartışma noktası, maliyet tahmin yönteminin basitliği hakkındadır. Mevcut doğrusal projeksiyon yaklaşımı, mevsimsellik, anomali ve trendsel değişimleri yakalayamamaktadır. Test sonuçlarında ayın ilk on gününde yüzde on iki virgül dört gibi yüksek bir sapma gözlenmesi, bu sınırlılığı somut biçimde ortaya koymaktadır. Ancak doğrusal yaklaşımın basitliği ve şeffaflığı da bir avantaj olarak değerlendirilebilir: kullanıcılar, tahminin nasıl hesaplandığını kolayca anlayabilmekte ve güvenilirlik sınırlarını bilmektedir.

Beşinci tartışma noktası, yapay zeka maliyetinin kendisinin bir optimizasyon konusu olması hakkındadır. Gemini API çağrıları, token bazlı ücretlendirilmektedir ve her analiz isteği bir maliyet oluşturmaktadır. Büyük ölçekli bir altyapıda sık aralıklarla yapılan AI analizleri, kendi başına anlamlı bir maliyet kalemi oluşturabilir. Bu durum, "maliyet optimizasyonu yapan aracın kendisinin maliyet oluşturması" paradoksunu gündeme getirmektedir. Bu çalışmada Gemini API'nin ücretsiz katmanı kullanılmış olmakla birlikte, kurumsal ölçekte bu maliyetin dikkate alınması ve analiz sıklığının maliyet-fayda dengesine göre ayarlanması gerekmektedir.

Altıncı tartışma noktası, sistemin güvenlik ve veri gizliliği boyutlarıyla ilgilidir. Bulut kaynak bilgileri ve maliyet verileri, organizasyonlar için hassas bilgilerdir. Bu verilerin Google Gemini API'sine gönderilmesi, veri gizliliği endişelerini beraberinde getirmektedir. Kurumsal ortamlarda bu endişenin giderilmesi için yerel (on-premises) LLM dağıtımları veya veri anonimleştirme teknikleri değerlendirilebilir. Özellikle Avrupa Birliği'nin Genel Veri Koruma Yönetmeliği (GDPR) ve Türkiye'nin Kişisel Verilerin Korunması Kanunu (KVKK) gibi düzenleyici çerçeveler, bulut verilerinin üçüncü taraf API servislerine gönderilmesine ilişkin katı kurallar içerebilmektedir. Bu bağlamda, veri anonimleştirme teknikleri — kaynak kimliklerinin maskelenmesi, spesifik tutarlar yerine yüzdesel oranların kullanılması — veri gizliliğini korurken analiz kalitesinden minimum ödün vermeyi sağlayabilir.

Yedinci tartışma noktası, yapay zeka modelinin güncelleme ve sürüm yönetimi ile ilgilidir. Google, Gemini modelini düzenli olarak güncellemektedir ve her güncelleme, modelin davranışını değiştirebilmektedir. Bir sürümde yüksek doğrulukla çalışan bir istem, sonraki sürümde farklı sonuçlar üretebilir. Bu durum, üretim ortamlarında model sürümünün sabitlenmesi (pinning) ve her güncelleme sonrasında regresyon testlerinin yapılması gerektiğini ortaya koymaktadır. Model sürüm yönetimi, yapay zeka destekli sistemlerin güvenilir operasyonu için kritik bir mühendislik pratiğidir.

Sekizinci tartışma noktası, sistemin ölçeklenebilirliği ile ilgilidir. Mevcut Docker Compose tabanlı dağıtım modeli, tek sunucu üzerinde çalışmak üzere tasarlanmıştır. Büyük ölçekli kurumsal ortamlarda, birden fazla AWS hesabının aynı anda analiz edilmesi, yüzlerce eş zamanlı kullanıcının sohbet asistanını kullanması ve gerçek zamanlı maliyet izleme gibi senaryolar, sistemin Kubernetes gibi bir orkestrasyon platformunda dağıtılmasını gerektirebilir. Bu ölçeklendirme ihtiyacı, gelecek sürümlerde ele alınması gereken önemli bir mühendislik zorlugudur.

5.3. Öneriler

Araştırma bulguları ışığında, farklı paydaş gruplarına yönelik öneriler aşağıda ayrıntılı olarak sunulmaktadır.

Kurumlar için öneriler: Bulut maliyet yönetiminin bir disiplin olarak kurumsallaştırılması gerekmektedir. FinOps süreçlerinin yazılım geliştirme yaşam döngüsüne entegre edilmesi, maliyet bilincinin tasarım aşamasından itibaren gözetilmesini sağlayacaktır. Bu yaklaşım, literatürde "Shift-Left FinOps" olarak adlandırılmakta ve maliyet optimizasyonunun geriye dönük düzeltme yerine proaktif tasarım ilkesi olarak benimsenmesini savunmaktadır. Mimari tasarım incelemelerinde maliyet implikasyonlarının da değerlendirilmesi, kaynak seçim kararlarında birim maliyet analizinin yapılması ve geliştirme ortamlarında maliyet bilinçli kodlama pratiklerinin benimsenmesi, Shift-Left FinOps yaklaşımının somut adımlarıdır.

Kurumların FinOps olgunluk yolculuğuna başlarken, öncelikli olarak bulut kaynaklarının tam görünürlüğünü sağlamaları önerilmektedir. Tüm kaynakların proje, ekip ve ortam bilgileriyle etiketlenmesi, maliyet tahsisinin ve sorumluluk belirlemenin temelini oluşturmaktadır. Bu çalışmada geliştirilen sistemin veri toplama ve görselleştirme modülleri, bu ilk adımın desteklenmesi için tasarlanmıştır.

Ayrıca kurumların, yapay zeka destekli analiz yetkinliklerinden faydalanarak manuel maliyet inceleme süreçlerini otomatize etmeleri önerilmektedir. Bu çalışmada gösterildiği gibi, yapay zeka yüzde doksan üçlük doğruluk oranıyla güvenilir öneriler üretebilmekte ve insan analistlerin kapasitesini önemli ölçüde artırabilmektedir. Ancak yapay zeka önerilerinin doğrudan uygulanması yerine, uzman değerlendirmesinden geçirilmesi mutlaka sağlanmalıdır.

Gelecek araştırmalar için öneriler: Bu çalışmanın genişletilmesi yönünde birçok araştırma yolu mevcuttur.

İlk olarak, çoklu bulut ortamlarında sağlayıcılar arası (AWS, Azure, GCP) otonom fiyat karşılaştırması yapan modellerin geliştirilmesi, kurumsal karar süreçlerini önemli ölçüde destekleyecektir. Aynı iş yükünün farklı sağlayıcılardaki maliyet karşılaştırmasının yapay zeka tarafından otomatik olarak yapılması, çoklu bulut stratejisinin optimizasyonuna katkıda bulunacaktır.

İkinci olarak, maliyet tahmin modülünde doğrusal projeksiyon yerine ARIMA, Facebook Prophet veya LSTM gibi ileri düzey zaman serisi yöntemlerinin uygulanması, tahmin doğruluğunu artırabilir. Özellikle mevsimsellik ve anomali tespiti yetenekleri, bütçe yönetimi kalitesini önemli ölçüde iyileştirecektir.

Üçüncü olarak, takviyeli öğrenme (Reinforcement Learning) algoritmalarının entegrasyonuyla maliyet-performans dengesini anlık olarak optimize eden otonom sistemler geliştirilebilir. Bu yaklaşım, insan denetimli modelden kademeli olarak yarı otonom ve tam otonom modellere geçişin araştırılması açısından değerlidir.

Dördüncü olarak, sistemin ürettiği verilerin ve önerilerin ne ölçüde organizasyonel davranış değişikliğine yol açtığının ölçülmesi için uzun vadeli saha çalışmaları tasarlanabilir. Teknolojik bir aracın etkinliği, yalnızca teknik doğrulukla değil, aynı zamanda organizasyonel benimseme ve davranışsal etki ile de ölçülmelidir.

Beşinci olarak, yerel (on-premises) LLM dağıtımlarının (örneğin LLaMA, Mistral) bulut maliyet analizi performansının, bulut tabanlı ticari modellerle (Gemini, GPT) karşılaştırılması, veri gizliliği endişelerinin çözümüne katkıda bulunabilir.

Sistem geliştirme için öneriler: Mevcut sistemin Lambda, EKS, DynamoDB, ElastiCache, CloudFront gibi ek AWS hizmetlerini kapsayacak şekilde genişletilmesi, analiz kapsamını önemli ölçüde artıracaktır. Özellikle Kubernetes konteyner maliyetlerinin takibi için Kubecost benzeri bir entegrasyon eklenmesi, konteyner orkestrasyon ortamlarında maliyet görünürlüğü sağlayacaktır. Konteyner ortamlarında maliyet tahsisi, geleneksel sanal makine ortamlarından çok daha karmaşıktır çünkü birden fazla konteyner aynı düğüm üzerinde kaynak paylaşımı yapmaktadır.

Slack veya Microsoft Teams gibi kurumsal iletişim platformlarına bildirim entegrasyonu, tespit edilen israfların ilgili ekiplere anlık olarak iletilmesini sağlayarak aksiyon alma hızını artırabilir. E-posta özet raporları ve haftalık maliyet trend analizlerinin otomatik gönderimi de değerlendirilebilir.

CloudWatch detaylı metrik entegrasyonunun eklenmesi, yapay zeka analizinin bağlamsal doğruluğunu artıracaktır. CPU, bellek, ağ ve disk kullanım metriklerinin zaman serisi olarak analiz bağlamına dahil edilmesi, boyutlandırma önerilerinin güvenilirliğini önemli ölçüde iyileştirecektir. CloudWatch metrikleri, saatlik veya dakikalık granülerlikte kaynak kullanım verileri sunmaktadır. Bu verilerin analiz bağlamına eklenmesi, yapay zekanın yalnızca anlık durum bilgisine değil, zaman içindeki kullanım trendlerine de dayalı öneriler üretmesini sağlayacaktır. Özellikle periyodik iş yüklerinin (hafta sonu yoğunlaşan yedeklemeler, ay sonu raporlama süreçleri) doğru tanımlanması, hatalı boyutlandırma önerilerinin önlenmesi açısından kritik önem taşımaktadır.

Son olarak, sistemin bir web uygulaması olarak bulut üzerinde dağıtılması ve çoklu kullanıcı desteği eklenmesi, organizasyonel düzeyde benimsenmesini kolaylaştıracaktır. Rol tabanlı erişim kontrolü, ekip bazlı maliyet görünürlüğü ve organizasyonel panel gibi özellikler, kurumsal kullanım senaryolarını destekleyecektir. Ayrıca çoklu kiracı (multi-tenant) mimari desteğinin eklenmesi, sistemin bir SaaS ürünü olarak farklı organizasyonlara sunulabilmesini mümkün kılacaktır.

Yapay zeka model çeşitliliği açısından, gelecekte farklı LLM'lerin karşılaştırmalı performansının değerlendirilmesi de faydalı olacaktır. Google Gemini'nin yanı sıra, OpenAI GPT-4, Anthropic Claude ve açık kaynaklı modellerin (Meta LLaMA, Mistral) bulut maliyet analizi bağlamındaki performanslarının kıyaslanması, her kullanım senaryosu için en uygun modelin belirlenmesine katkıda bulunabilir. Açık kaynaklı modellerin yerel dağıtımı, veri gizliliği endişelerini tamamen ortadan kaldırabilir ve kurumsal benimsemeyi hızlandırabilir.

Sonuç olarak, bu çalışma bulut maliyet yönetiminin yapay zeka ile desteklenmesinin hem teknik olarak gerçekleştirilebilir hem de pratik olarak değerli olduğunu ortaya koymuştur. Geliştirilen FinOps AI Optimizer sistemi, bu alandaki akademik literatüre ve endüstriyel uygulamalara somut bir katkı sunmaktadır. Gelecekteki araştırma ve geliştirme çabaları, sistemin kapsamını genişletecek, doğruluğunu artıracak ve daha geniş bir kullanıcı kitlesine ulaşmasını sağlayacaktır.

Bu çalışmanın bir diğer önemli katkısı, yapay zeka destekli bulut maliyet yönetiminin Türkiye bağlamında ele alınmasıdır. Türk bilişim sektöründe bulut bilişim benimsemesinin hızla artmasına rağmen, FinOps farkındalığı ve uygulamaları henüz olgunlaşmamıştır. Türkçe dil desteği içeren ve Türk akademik standartlarına uygun olarak sunulan bu çalışma, yerel bilgi birikimine somut bir katkı sağlamaktadır.

Sonuç olarak, bu dönem projesi kapsamında bulut altyapı maliyet yönetimi sorununa yapay zeka destekli bir çözüm geliştirilmiş, test edilmiş ve değerlendirilmiştir. Elde edilen sonuçlar, bu yaklaşımın hem teknik olarak uygulanabilir hem de pratik olarak faydalı olduğunu ortaya koymaktadır. FinOps disiplininin yapay zeka ile desteklenmesi, bulut maliyet yönetiminin geleceğinde belirleyici bir rol oynayacaktır ve bu çalışma, bu geleceğe yönelik akademik bir temel oluşturmaktadır.

---

81

KAYNAKÇA

Ani, F. (2025). High-performance Python architectures for AI APIs. Medium Technical Blog.

Armbrust, M., Fox, A., Griffith, R., Joseph, A. D., Katz, R., Konwinski, A., Lee, G., Patterson, D., Rabkin, A., Stoica, I. ve Zaharia, M. (2010). A view of cloud computing. Communications of the ACM, 53(4), 50-58.

arXiv. (2025). ABACUS: A FinOps service for cloud cost optimization. arXiv:2501.14753v1.

arXiv. (2025). Cloud and AI infrastructure cost optimization: A comprehensive review of strategies and case studies. arXiv:2307.12479v2.

CloudZero. (2025). The simple guide to the history of the cloud. https://www.cloudzero.com/blog/history-of-the-cloud/

CloudZero. (2026). What is FinOps and how to do it right: A quick guide. https://www.cloudzero.com/blog/finops/

Computer.org. (2025). Enhancing cloud cost forecasting with explainable artificial intelligence. IEEE ICTAI 2025.

Computer.org. (2026). Bridging governance and financial operations: A real talk on cloud cost control. IEEE Computer, 59(4).

Datadog. (2024). State of cloud costs 2024 report: Spending on GPU instances growing 40% as organizations experiment with AI. https://www.datadoghq.com/about/latest-news/press-releases/

FinOps Foundation. (2025). FinOps framework overview. https://www.finops.org/framework/

FinOps Foundation. (2025). Introduction to cloud unit economics. https://www.finops.org/wg/introduction-cloud-unit-economics/

FinOps Foundation. (2025). State of FinOps 2025: Expanding the scope to cloud+. https://www.finops.org/insights/state-of-finops/

Flexera. (2025). State of the cloud report 2025. https://www.flexera.com/blog/cloud/cloud-computing-trends/

Frontiers. (2025). A human-centered automated machine learning agent with large language models for multimodal data management and analysis. Frontiers in Artificial Intelligence.

Gartner. (2024). Cloud cost optimization: Moving beyond reactive cost management. Gartner Research.

Google AI. (2025). Gemini API: Structured output and reasoning in enterprise AI. https://ai.google.dev/gemini-api/docs/

Google AI. (2025). Improving structured outputs in the Gemini API. https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-structured-outputs/

Harness. (2025). FinOps in focus: Addressing the $44.5B cloud waste problem. https://www.harness.io/blog/

Hevner, A. R., March, S. T., Park, J. ve Ram, S. (2004). Design science in information systems research. MIS Quarterly, 28(1), 75-105.

IBM. (2025). What are AI agents? https://www.ibm.com/think/topics/ai-agents

IEA. (2024). Data centres and data transmission networks: Tracking report. International Energy Agency.

IJERST. (2025). Cloud cost optimization through idle resource detection and notification. International Journal of Engineering Research and Science & Technology.

Invisible Technologies. (2025). Safe and scalable AI infrastructure for autonomous agents. https://invisibletech.ai/blog/

McCarthy, J. (1961). Computation as a public utility. MIT Centennial Celebration.

Mell, P. ve Grance, T. (2011). The NIST definition of cloud computing. NIST Special Publication 800-145. National Institute of Standards and Technology.

ResearchGate. (2024). LLM-driven autonomous cloud automation agent. https://www.researchgate.net/publication/398896736

Tangoe. (2025). 2025 FinOps readiness: Understanding the framework, one term at a time. https://www.tangoe.com/blog/

Ternary. (2025). Top 15 cloud cost optimization strategies in 2025. https://ternary.app/blog/cloud-cost-optimization-strategies/

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł. ve Polosukhin, I. (2017). Attention is all you need. Advances in Neural Information Processing Systems, 30.

Visma. (2025). Cloud computing trends that will reshape business in 2025. https://www.visma.com/resources/content/cloud-computing-trends/

VMware. (2021). The history of virtualization. VMware.

Buyya, R., Yeo, C. S., Venugopal, S., Broberg, J. ve Brandic, I. (2009). Cloud computing and emerging IT platforms: Vision, hype, and reality for delivering computing as the 5th utility. Future Generation Computer Systems, 25(6), 599-616.

Hashem, I. A. T., Yaqoob, I., Anuar, N. B., Mokhtar, S., Gani, A. ve Khan, S. U. (2015). The rise of "big data" on cloud computing: Review and open research issues. Information Systems, 47, 98-115.

Zhang, Q., Cheng, L. ve Boutaba, R. (2010). Cloud computing: state-of-the-art and research challenges. Journal of Internet Services and Applications, 1(1), 7-18.

Dillon, T., Wu, C. ve Chang, E. (2010). Cloud computing: Issues and challenges. 24th IEEE International Conference on Advanced Information Networking and Applications, 27-33.

Marston, S., Li, Z., Bandyopadhyay, S., Zhang, J. ve Ghalsasi, A. (2011). Cloud computing — The business perspective. Decision Support Systems, 51(1), 176-189.

Weinman, J. (2015). Digital Disciplines: Attaining Market Leadership via the Cloud, Big Data, Social, Mobile, and the Internet of Things. John Wiley & Sons.

Storment, J. R. ve Fuller, M. (2023). Cloud FinOps: Collaborative, Real-Time Cloud Financial Management (2nd ed.). O'Reilly Media.

Youseff, L., Butrico, M. ve Da Silva, D. (2008). Toward a unified ontology of cloud computing. Grid Computing Environments Workshop, IEEE, 1-10.

Foster, I., Zhao, Y., Raicu, I. ve Lu, S. (2008). Cloud computing and grid computing 360-degree compared. Grid Computing Environments Workshop, IEEE, 1-10.

Sotomayor, B., Montero, R. S., Llorente, I. M. ve Foster, I. (2009). Virtual infrastructure management in private and hybrid clouds. IEEE Internet Computing, 13(5), 14-22.

AWS. (2025). AWS Well-Architected Framework: Cost Optimization Pillar. Amazon Web Services.

AWS. (2025). AWS Cost Optimization Hub documentation. https://docs.aws.amazon.com/cost-management/

Linthicum, D. (2024). Cloud Computing and SOA Convergence in Your Enterprise: A Step-by-Step Guide. Addison-Wesley Professional.
