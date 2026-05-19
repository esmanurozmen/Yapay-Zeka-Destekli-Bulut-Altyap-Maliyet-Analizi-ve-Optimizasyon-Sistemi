# Yapay Zeka Destekli Bulut Altyapı Maliyet Analizi ve Optimizasyon Sistemi

## Proje Mimari Dokümanı (v1.0)

---

## 1. Projeye Genel Bakış

Bu sistem, bir AWS hesabına bağlanarak aktif bulut kaynaklarını (EC2, S3, RDS, EBS) çeker, maliyetlerini bir PostgreSQL veritabanına kaydeder ve Google Gemini LLM kullanarak bu verileri analiz edip kullanıcıya doğal dilde tasarruf önerileri sunar. Kullanıcılar Streamlit tabanlı bir dashboard üzerinden maliyet grafiklerini görüntüleyebilir ve entegre bir chatbot aracılığıyla AWS faturaları hakkında soru sorabilir.

### 1.1. Fazlı Geliştirme Stratejisi

| Aşama | Hedef | Açıklama |
|-------|-------|----------|
| **Aşama 1** | Gerçek Veriyle İspat | Yalnızca gerçek AWS verileriyle çalışılır. Backend-AWS bağlantısı ve veri akışının doğruluğu ispatlanır. Dummy data kullanılmaz. |
| **Aşama 2** | Dummy Veri ile Zenginleştirme | Sistem gerçek verilerle başarılı çalıştıktan sonra, sunum için dashboard grafiklerini zenginleştirmek amacıyla geçmişe dönük mantıklı dummy data import edilir. |

---

## 2. Tech Stack

| Katman | Teknoloji | Versiyon | Kullanım Amacı |
|--------|-----------|----------|----------------|
| Backend API | FastAPI | 0.115+ | REST API, async endpoint'ler |
| Frontend | Streamlit | 1.40+ | Dashboard, grafikler, chatbot arayüzü |
| Veritabanı | PostgreSQL | 16 | Kaynak ve maliyet verisi depolama |
| ORM | SQLAlchemy | 2.0+ | Veritabanı modelleri ve sorgular |
| Migration | Alembic | 1.13+ | Veritabanı şema versiyonlama |
| AWS SDK | Boto3 | 1.35+ | AWS kaynak ve maliyet verisi çekme |
| AI/LLM | Google Generative AI | 0.8+ | Gemini API ile maliyet analizi ve chatbot |
| Grafik | Plotly | 5.24+ | İnteraktif grafikler |
| Konteynerizasyon | Docker & Docker Compose | 27+ / 2.29+ | Servis orkestrasyonu |
| Konfigürasyon | Pydantic Settings | 2.5+ | Tip-güvenli ortam değişkeni yönetimi |

---

## 3. Sistem Mimarisi

### 3.1. Üst Düzey Mimari Diyagram

```mermaid
graph TB
    subgraph external [Dış Servisler]
        AWS["AWS Cloud (EC2, S3, RDS, EBS)"]
        CostExplorer["AWS Cost Explorer API"]
        GeminiAPI["Google Gemini API"]
    end

    subgraph docker [Docker Compose Ortamı]
        subgraph frontend [Streamlit - Port 8501]
            Dashboard["Dashboard (KPI, Grafikler)"]
            ChatUI["Chatbot Arayüzü"]
            Sidebar["Ayarlar Sidebar"]
        end

        subgraph backend [FastAPI - Port 8000]
            Router["API Router Katmanı"]
            AWSService["AWS Service"]
            AIService["AI/Gemini Service"]
            DataService["Data Service"]
            DummyService["Dummy Data Service"]
        end

        subgraph database [PostgreSQL - Port 5432]
            DB["finops_db"]
        end
    end

    Dashboard -->|HTTP| Router
    ChatUI -->|HTTP| Router
    Sidebar -->|HTTP| Router

    Router --> AWSService
    Router --> AIService
    Router --> DataService
    Router --> DummyService

    AWSService -->|boto3| AWS
    AWSService -->|boto3| CostExplorer
    AIService -->|google-generativeai| GeminiAPI

    AWSService --> DB
    DataService --> DB
    DummyService --> DB
    AIService -->|veri okuma| DB
```

### 3.2. Veri Akış Diyagramı

```mermaid
sequenceDiagram
    participant U as Kullanıcı
    participant S as Streamlit
    participant F as FastAPI
    participant A as AWS
    participant D as PostgreSQL
    participant G as Gemini API

    Note over U,G: Aşama 1 - Gerçek Veri Akışı
    U->>S: "Verileri Çek" butonuna tıklar
    S->>F: POST /api/v1/aws/fetch
    F->>A: boto3 ile kaynak listesi çekme
    A-->>F: EC2, S3, RDS, EBS verileri
    F->>A: Cost Explorer ile maliyet çekme
    A-->>F: Maliyet verileri
    F->>D: Kaynakları ve maliyetleri kaydet (data_source='aws_live')
    F-->>S: Başarı yanıtı + özet
    S-->>U: Dashboard güncellenir

    Note over U,G: AI Analiz Akışı
    U->>S: "Analiz Et" butonuna tıklar
    S->>F: POST /api/v1/analysis/run
    F->>D: Kaynak ve maliyet özetini çek
    D-->>F: Veri özeti
    F->>G: Prompt + veri özeti gönder
    G-->>F: Tasarruf önerileri (JSON)
    F->>D: Analiz sonucunu kaydet
    F-->>S: Öneriler
    S-->>U: Öneriler görüntülenir

    Note over U,G: Chatbot Akışı
    U->>S: "Neden maliyetim arttı?" yazar
    S->>F: POST /api/v1/chat/message
    F->>D: İlgili maliyet verisini çek
    F->>G: Kullanıcı sorusu + bağlam gönder
    G-->>F: Doğal dilde yanıt
    F->>D: Sohbet geçmişini kaydet
    F-->>S: AI yanıtı
    S-->>U: Chatbot yanıtı görüntülenir
```

---

## 4. Proje Dizin Yapısı

```
project-root/
├── docker-compose.yml
├── .env.example
├── .gitignore
├── project_architecture.md
│
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── alembic.ini
│   ├── alembic/
│   │   ├── env.py
│   │   └── versions/
│   │
│   └── app/
│       ├── __init__.py
│       ├── main.py                  # FastAPI app factory, lifespan, CORS
│       ├── config.py                # Pydantic Settings (ortam değişkenleri)
│       ├── database.py              # SQLAlchemy engine, session factory
│       │
│       ├── models/                  # SQLAlchemy ORM modelleri
│       │   ├── __init__.py
│       │   ├── resource.py          # Resource modeli
│       │   ├── cost.py              # CostRecord modeli
│       │   ├── analysis.py          # AIAnalysis modeli
│       │   └── chat.py              # ChatMessage modeli
│       │
│       ├── schemas/                 # Pydantic request/response şemaları
│       │   ├── __init__.py
│       │   ├── resource.py
│       │   ├── cost.py
│       │   ├── analysis.py
│       │   └── chat.py
│       │
│       ├── routers/                 # FastAPI endpoint tanımları
│       │   ├── __init__.py
│       │   ├── aws.py               # /api/v1/aws/*
│       │   ├── analysis.py          # /api/v1/analysis/*
│       │   ├── chat.py              # /api/v1/chat/*
│       │   ├── data.py              # /api/v1/data/*
│       │   └── dummy.py             # /api/v1/dummy/*
│       │
│       └── services/                # İş mantığı katmanı
│           ├── __init__.py
│           ├── aws_service.py       # boto3 ile AWS veri çekme
│           ├── cost_service.py      # Cost Explorer entegrasyonu
│           ├── ai_service.py        # Gemini API entegrasyonu
│           ├── data_service.py      # Veritabanı CRUD operasyonları
│           └── dummy_service.py     # Dummy data üretimi
│
├── frontend/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app/
│       ├── main.py                  # Streamlit ana sayfa
│       ├── config.py                # Frontend konfigürasyonu
│       ├── api_client.py            # FastAPI'ye HTTP istekleri
│       ├── pages/
│       │   ├── 1_dashboard.py       # KPI kartları ve grafikler
│       │   ├── 2_resources.py       # Kaynak listesi detayları
│       │   ├── 3_analysis.py        # AI analiz sonuçları
│       │   └── 4_chat.py            # Chatbot arayüzü
│       └── components/
│           ├── sidebar.py           # Sidebar bileşeni
│           ├── kpi_cards.py         # KPI kart bileşenleri
│           └── charts.py            # Plotly grafik bileşenleri
│
└── scripts/
    └── wait-for-it.sh              # Servis başlatma sırası bekleme scripti
```

---

## 5. Veritabanı Tasarımı

### 5.1. Tasarım Prensipleri

**Gerçek ve Dummy Veri Ayrımı Stratejisi:**

Aşama 1 ve Aşama 2 verilerinin karışmaması için her tabloya aşağıdaki kolonlar eklenir:

- `data_source` (VARCHAR, NOT NULL): Verinin kaynağını belirtir. Değerler: `'aws_live'` veya `'dummy_seed'`.
- `created_at` (TIMESTAMP, NOT NULL): Kaydın oluşturulma zamanı.

Bu yaklaşımın avantajları:
1. Tek bir `WHERE data_source = 'aws_live'` filtresi ile dummy veriler tamamen gizlenebilir.
2. `DELETE FROM resources WHERE data_source = 'dummy_seed'` ile dummy veriler tek komutla temizlenebilir.
3. Dashboard'da "Sadece Gerçek Veri / Tüm Veri" toggle'ı kolayca uygulanabilir.

### 5.2. ER Diyagramı

```mermaid
erDiagram
    resources {
        uuid id PK
        varchar resource_id UK "AWS Resource ID (i-xxx, arn:xxx)"
        varchar resource_type "ec2, s3, rds, ebs"
        varchar name "Kaynak adı veya tag"
        varchar region "us-east-1, eu-west-1 vb."
        jsonb details "Tipe özgü detaylar (JSON)"
        varchar status "running, stopped, available vb."
        varchar data_source "aws_live | dummy_seed"
        timestamp created_at
        timestamp updated_at
    }

    cost_records {
        uuid id PK
        uuid resource_id FK
        varchar service_name "AmazonEC2, AmazonS3, AmazonRDS"
        numeric amount "Maliyet tutarı (USD)"
        varchar currency "USD"
        date period_start "Maliyet dönemi başlangıcı"
        date period_end "Maliyet dönemi bitişi"
        varchar granularity "daily | monthly"
        varchar data_source "aws_live | dummy_seed"
        timestamp created_at
    }

    ai_analyses {
        uuid id PK
        jsonb resource_summary "Analiz edilen veri özeti"
        text prompt_sent "Gemini'ye gönderilen prompt"
        jsonb recommendations "Gemini'den dönen öneriler"
        numeric total_potential_saving "Tahmini toplam tasarruf (USD)"
        varchar model_used "gemini-2.0-flash vb."
        varchar data_source "aws_live | dummy_seed"
        timestamp created_at
    }

    chat_messages {
        uuid id PK
        uuid session_id "Sohbet oturumu kimliği"
        varchar role "user | assistant"
        text content "Mesaj içeriği"
        jsonb context_data "Mesajla birlikte gönderilen bağlam"
        timestamp created_at
    }

    resources ||--o{ cost_records : "has costs"
```

### 5.3. Tablo Detayları

#### `resources` Tablosu

Tüm AWS kaynaklarının (EC2, S3, RDS, EBS) tek tabloda tutulması. `resource_type` kolonu ile filtreleme yapılır, `details` JSON kolonu tipe özgü bilgileri barındırır.

`details` JSON yapısı örnekleri:

```json
// EC2 için
{
  "instance_type": "t3.medium",
  "state": "running",
  "launch_time": "2025-01-15T10:00:00Z",
  "vpc_id": "vpc-abc123",
  "platform": "Linux/UNIX"
}

// S3 için
{
  "bucket_name": "my-app-logs",
  "storage_class": "STANDARD",
  "size_bytes": 5368709120,
  "object_count": 15420,
  "versioning": "Enabled"
}

// RDS için
{
  "engine": "postgres",
  "instance_class": "db.t3.medium",
  "storage_gb": 100,
  "multi_az": false,
  "engine_version": "16.1"
}

// EBS için
{
  "volume_type": "gp3",
  "size_gb": 100,
  "iops": 3000,
  "throughput_mbps": 125,
  "attached_to": "i-0abc123def456",
  "state": "in-use"
}
```

#### `cost_records` Tablosu

Zaman serisi maliyet verileri. AWS Cost Explorer API'den çekilen veriler günlük veya aylık granülarite ile kaydedilir. Bu yapı sayesinde:
- Günlük/aylık maliyet trendleri çizilebilir.
- Servis bazlı harcama dağılımı hesaplanabilir.
- Belirli bir kaynağa ait maliyet geçmişi sorgulanabilir.

#### `ai_analyses` Tablosu

Her Gemini analiz çağrısının sonuçları saklanır. `recommendations` JSON yapısı:

```json
{
  "recommendations": [
    {
      "category": "rightsizing",
      "resource_id": "i-0abc123def456",
      "resource_type": "ec2",
      "current_config": "t3.xlarge",
      "suggested_config": "t3.medium",
      "estimated_monthly_saving": 45.50,
      "confidence": "high",
      "explanation": "Son 30 günde ortalama CPU kullanımı %12. Daha küçük bir instance tipi yeterli olacaktır."
    }
  ],
  "summary": "Toplam 3 optimizasyon fırsatı tespit edildi. Tahmini aylık tasarruf: $127.30"
}
```

#### `chat_messages` Tablosu

Chatbot sohbet geçmişi. `session_id` ile aynı konuşma zincirindeki mesajlar gruplandırılır. `context_data` alanı, mesaj gönderilirken Gemini'ye eklenen veritabanı bağlamını saklar.

### 5.4. İndeksler

```sql
-- Kaynak sorguları için
CREATE INDEX idx_resources_type ON resources(resource_type);
CREATE INDEX idx_resources_data_source ON resources(data_source);
CREATE INDEX idx_resources_region ON resources(region);

-- Maliyet sorguları için
CREATE INDEX idx_cost_records_resource_id ON cost_records(resource_id);
CREATE INDEX idx_cost_records_service_name ON cost_records(service_name);
CREATE INDEX idx_cost_records_period ON cost_records(period_start, period_end);
CREATE INDEX idx_cost_records_data_source ON cost_records(data_source);

-- Analiz sorguları için
CREATE INDEX idx_ai_analyses_created_at ON ai_analyses(created_at DESC);

-- Chat sorguları için
CREATE INDEX idx_chat_messages_session_id ON chat_messages(session_id);
CREATE INDEX idx_chat_messages_created_at ON chat_messages(created_at DESC);
```

---

## 6. Backend (FastAPI) API Tasarımı

### 6.1. Genel API Yapısı

Tüm endpoint'ler `/api/v1` prefix'i altında gruplandırılır. Yanıtlar tutarlı bir JSON yapısında döner.

**Standart Yanıt Formatı:**

```json
{
  "success": true,
  "message": "İşlem başarılı",
  "data": { },
  "timestamp": "2026-04-12T12:00:00Z"
}
```

**Hata Yanıt Formatı:**

```json
{
  "success": false,
  "message": "Hata açıklaması",
  "detail": "Detaylı hata bilgisi",
  "timestamp": "2026-04-12T12:00:00Z"
}
```

### 6.2. Endpoint Spesifikasyonu

#### Sağlık Kontrolü

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| GET | `/health` | Uygulama ve veritabanı sağlık kontrolü |

#### AWS Veri Çekme (`/api/v1/aws`)

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| POST | `/api/v1/aws/fetch` | AWS'den tüm kaynakları çeker ve DB'ye kaydeder |
| GET | `/api/v1/aws/status` | Son veri çekme işleminin durumunu döner |

**POST `/api/v1/aws/fetch` Detayı:**

- AWS'ye boto3 ile bağlanır.
- EC2 instance'larını, S3 bucket'larını, RDS instance'larını, EBS volume'larını listeler.
- Cost Explorer API ile son 30 günlük maliyet verisini çeker.
- Tüm verileri `data_source = 'aws_live'` olarak veritabanına yazar.
- Mevcut `aws_live` kayıtları güncellenir (upsert), silinmiş kaynaklar işaretlenir.

**Yanıt:**
```json
{
  "success": true,
  "message": "AWS verileri başarıyla çekildi",
  "data": {
    "resources_synced": 23,
    "cost_records_synced": 690,
    "services_found": ["AmazonEC2", "AmazonS3", "AmazonRDS"],
    "period": { "start": "2026-03-13", "end": "2026-04-12" }
  }
}
```

#### Dummy Data (`/api/v1/dummy`)

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| POST | `/api/v1/dummy/seed` | Geçmişe dönük mantıklı dummy data üretir |
| DELETE | `/api/v1/dummy/clear` | Tüm dummy verileri siler |
| GET | `/api/v1/dummy/status` | Veritabanındaki dummy veri istatistikleri |

**POST `/api/v1/dummy/seed` Detayı:**

- 90 günlük geçmişe dönük maliyet verisi üretir.
- Gerçekçi kaynak tipleri ve fiyatlandırma ile oluşturulur.
- Tüm veriler `data_source = 'dummy_seed'` olarak kaydedilir.
- Mevcut dummy veriler önce temizlenir (idempotent işlem).

**Request Body:**
```json
{
  "days_back": 90,
  "num_ec2": 5,
  "num_s3": 3,
  "num_rds": 2,
  "num_ebs": 6
}
```

#### AI Analiz (`/api/v1/analysis`)

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| POST | `/api/v1/analysis/run` | Gemini ile maliyet analizi başlatır |
| GET | `/api/v1/analysis/latest` | Son analiz sonuçlarını döner |
| GET | `/api/v1/analysis/history` | Geçmiş analizlerin listesi |

**POST `/api/v1/analysis/run` Detayı:**

1. Veritabanından kaynak ve maliyet özeti çekilir.
2. Özet, yapılandırılmış bir prompt ile Gemini API'ye gönderilir.
3. Gemini'den gelen yanıt JSON olarak parse edilir.
4. Sonuç `ai_analyses` tablosuna kaydedilir ve döndürülür.

**Query Params:**
- `include_dummy` (bool, default: false): Dummy verileri analize dahil et.

#### Chatbot (`/api/v1/chat`)

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| POST | `/api/v1/chat/message` | Kullanıcı mesajını işler ve AI yanıtı döner |
| GET | `/api/v1/chat/history/{session_id}` | Belirli oturumun sohbet geçmişi |

**POST `/api/v1/chat/message` Request:**
```json
{
  "session_id": "uuid-oturum-kimliği",
  "message": "Neden bu ay EC2 maliyetim arttı?"
}
```

**İşlem akışı:**
1. Kullanıcı mesajı `chat_messages` tablosuna kaydedilir.
2. Veritabanından ilgili maliyet bağlamı çekilir (son 30 gün maliyet özeti, kaynak listesi).
3. Sohbet geçmişi (son N mesaj) + bağlam + kullanıcı sorusu bir system prompt ile Gemini'ye gönderilir.
4. Gemini yanıtı `chat_messages` tablosuna `role='assistant'` olarak kaydedilir.
5. Yanıt kullanıcıya döndürülür.

#### Veri Sorgulama (`/api/v1/data`)

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| GET | `/api/v1/data/resources` | Kaynak listesi (filtreli) |
| GET | `/api/v1/data/costs/summary` | Maliyet özeti (toplam, servis bazlı) |
| GET | `/api/v1/data/costs/trend` | Günlük/aylık maliyet trendi |
| GET | `/api/v1/data/dashboard` | Dashboard için birleşik veri |

**Tüm `/data` endpoint'leri için ortak query parametreleri:**
- `data_source` (str, optional): `'aws_live'`, `'dummy_seed'` veya `'all'` (default: `'all'`)
- `days` (int, default: 30): Kaç günlük veri
- `resource_type` (str, optional): Kaynak tipi filtresi

---

## 7. Frontend (Streamlit) Tasarımı

### 7.1. Sayfa Yapısı

#### Ana Sayfa (`main.py`)
- Uygulama başlığı ve genel bilgi.
- Backend bağlantı durumu göstergesi.

#### Sidebar (`components/sidebar.py`)
- **Veri Kaynağı Seçimi**: "Gerçek Veri", "Dummy Veri", "Tümü" toggle.
- **AWS Veri Çekme**: "Verileri Çek" butonu (POST `/api/v1/aws/fetch` tetikler).
- **Dummy Data Yönetimi**: "Dummy Data Yükle" / "Dummy Data Temizle" butonları.
- **Tarih Aralığı Filtresi**: Başlangıç-bitiş tarihi seçici.

#### Dashboard Sayfası (`pages/1_dashboard.py`)
- **KPI Kartları**: Toplam maliyet, kaynak sayısı, en pahalı servis, tahmini tasarruf.
- **Servis Bazlı Dağılım**: Plotly Pie/Donut Chart (EC2, S3, RDS, EBS payları).
- **Maliyet Trendi**: Plotly Line Chart (günlük maliyet akışı).
- **Bölge Bazlı Dağılım**: Plotly Bar Chart (region bazlı harcama).

#### Kaynaklar Sayfası (`pages/2_resources.py`)
- Kaynak tipi bazlı filtreli tablo.
- Her kaynak için detay kartı (instance tipi, durum, bölge vb.).

#### AI Analiz Sayfası (`pages/3_analysis.py`)
- "Analiz Başlat" butonu.
- Öneri kartları (kategori, kaynak, tasarruf miktarı, açıklama).
- Geçmiş analizlerin listesi.

#### Chatbot Sayfası (`pages/4_chat.py`)
- `st.chat_message` ile mesaj baloncukları.
- `st.chat_input` ile kullanıcı girdisi.
- Oturum bazlı sohbet geçmişi.

### 7.2. API Client Modülü (`api_client.py`)

Streamlit ile FastAPI arasındaki iletişimi merkezileştiren bir HTTP client sınıfı:

```python
class FinOpsAPIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def fetch_aws_data(self) -> dict: ...
    def get_dashboard_data(self, data_source: str, days: int) -> dict: ...
    def get_cost_trend(self, data_source: str, days: int) -> dict: ...
    def run_analysis(self, include_dummy: bool) -> dict: ...
    def send_chat_message(self, session_id: str, message: str) -> dict: ...
    def seed_dummy_data(self, config: dict) -> dict: ...
    def clear_dummy_data(self) -> dict: ...
    def health_check(self) -> dict: ...
```

---

## 8. Servis Katmanı Detayları

### 8.1. AWS Service (`services/aws_service.py`)

```python
class AWSService:
    """boto3 kullanarak AWS kaynak ve maliyet bilgisi çeker."""

    def __init__(self, session: boto3.Session):
        self.session = session

    async def fetch_ec2_instances(self, region: str) -> list[dict]: ...
    async def fetch_s3_buckets(self) -> list[dict]: ...
    async def fetch_rds_instances(self, region: str) -> list[dict]: ...
    async def fetch_ebs_volumes(self, region: str) -> list[dict]: ...
    async def fetch_all_resources(self) -> list[dict]: ...
```

### 8.2. Cost Service (`services/cost_service.py`)

```python
class CostService:
    """AWS Cost Explorer API entegrasyonu."""

    async def fetch_cost_and_usage(
        self, start_date: date, end_date: date, granularity: str = "DAILY"
    ) -> list[dict]: ...

    async def get_cost_by_service(
        self, start_date: date, end_date: date
    ) -> dict: ...
```

### 8.3. AI Service (`services/ai_service.py`)

```python
class AIService:
    """Gemini API ile maliyet analizi ve chatbot."""

    def __init__(self, model_name: str = "gemini-2.0-flash"):
        self.model = genai.GenerativeModel(model_name)

    async def analyze_costs(self, resource_summary: dict) -> dict:
        """Kaynak ve maliyet özetini analiz edip tasarruf önerileri üretir."""
        ...

    async def chat_response(
        self, user_message: str, context: dict, history: list[dict]
    ) -> str:
        """Bağlamsal sohbet yanıtı üretir."""
        ...
```

**Prompt Mühendisliği Stratejisi:**

Analiz prompt'u aşağıdaki yapıda olmalıdır:

```
Sen bir AWS FinOps uzmanısın. Aşağıdaki AWS kaynak ve maliyet verilerini analiz et
ve JSON formatında tasarruf önerileri sun.

## Kaynak Özeti
{resource_summary}

## Maliyet Verileri
{cost_data}

## Yanıt Formatı
Yanıtını kesinlikle aşağıdaki JSON formatında ver:
{
  "recommendations": [
    {
      "category": "rightsizing|unused_resource|storage_optimization|reservation",
      "resource_id": "...",
      "resource_type": "...",
      "current_config": "...",
      "suggested_config": "...",
      "estimated_monthly_saving": 0.0,
      "confidence": "high|medium|low",
      "explanation": "..."
    }
  ],
  "summary": "..."
}
```

### 8.4. Dummy Service (`services/dummy_service.py`)

```python
class DummyService:
    """Aşama 2 için gerçekçi dummy data üretici."""

    def generate_resources(self, config: dict) -> list[Resource]: ...
    def generate_cost_history(
        self, resources: list[Resource], days_back: int
    ) -> list[CostRecord]: ...
```

Dummy data üretim kuralları:
- EC2 maliyetleri instance tipine göre gerçekçi fiyatlarla üretilir (t3.micro: ~$8/ay, m5.xlarge: ~$140/ay).
- S3 maliyetleri depolanan veri boyutuna orantılı üretilir (~$0.023/GB/ay).
- Maliyetlerde hafif günlük dalgalanma eklenir (gerçekçilik için ±%5-15 varyasyon).
- Hafta sonları düşük, hafta içi yüksek maliyet paterni uygulanır.
- Tüm üretilen kayıtlarda `data_source = 'dummy_seed'` atanır.

---

## 9. Konfigürasyon Yönetimi

### 9.1. Pydantic Settings (`backend/app/config.py`)

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Uygulama
    app_name: str = "FinOps AI Optimizer"
    debug: bool = False
    api_v1_prefix: str = "/api/v1"

    # PostgreSQL
    postgres_host: str = "postgres"
    postgres_port: int = 5432
    postgres_db: str = "finops_db"
    postgres_user: str = "finops_user"
    postgres_password: str  # zorunlu, default yok

    # AWS
    aws_access_key_id: str
    aws_secret_access_key: str
    aws_default_region: str = "us-east-1"

    # Gemini
    gemini_api_key: str
    gemini_model: str = "gemini-2.0-flash"

    # Türetilmiş
    @property
    def database_url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )

    model_config = {"env_file": ".env"}
```

### 9.2. Ortam Değişkenleri (`.env.example`)

```env
# PostgreSQL
POSTGRES_HOST=postgres
POSTGRES_PORT=5432
POSTGRES_DB=finops_db
POSTGRES_USER=finops_user
POSTGRES_PASSWORD=change_me_in_production

# AWS Credentials
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
AWS_DEFAULT_REGION=us-east-1

# Google Gemini
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.0-flash

# Uygulama
DEBUG=false
```

---

## 10. Docker Konfigürasyonu

### 10.1. Docker Compose (`docker-compose.yml`)

```yaml
services:
  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${POSTGRES_USER} -d ${POSTGRES_DB}"]
      interval: 5s
      timeout: 5s
      retries: 5

  backend:
    build:
      context: ./backend
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    env_file:
      - .env
    depends_on:
      postgres:
        condition: service_healthy
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 10s
      timeout: 5s
      retries: 3

  frontend:
    build:
      context: ./frontend
      dockerfile: Dockerfile
    ports:
      - "8501:8501"
    environment:
      - BACKEND_URL=http://backend:8000
    depends_on:
      backend:
        condition: service_healthy
```

### 10.2. Backend Dockerfile (Multi-stage)

```dockerfile
FROM python:3.12-slim AS base

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 10.3. Frontend Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["streamlit", "run", "app/main.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

---

## 11. Güvenlik Kontrol Listesi

| Konu | Uygulama |
|------|----------|
| AWS Credential'ları | Sadece `.env` dosyasında, asla kodda hardcode edilmez |
| Gemini API Key | Sadece `.env` dosyasında |
| `.env` dosyası | `.gitignore`'a eklenir, repo'ya commit edilmez |
| `.env.example` | Gerçek değer içermez, sadece şablon olarak repo'da bulunur |
| Veritabanı şifresi | `.env` üzerinden inject edilir |
| CORS | Sadece frontend origin'ine izin verilir (development'ta `localhost:8501`) |
| Input Validation | Pydantic şemaları ile tüm endpoint girdileri doğrulanır |
| SQL Injection | SQLAlchemy ORM kullanımı ile otomatik koruma |

---

## 12. Bağımlılıklar

### 12.1. Backend (`backend/requirements.txt`)

```
fastapi>=0.115.0
uvicorn[standard]>=0.32.0
sqlalchemy[asyncio]>=2.0.0
asyncpg>=0.30.0
alembic>=1.13.0
pydantic-settings>=2.5.0
boto3>=1.35.0
google-generativeai>=0.8.0
httpx>=0.27.0
python-dotenv>=1.0.0
```

### 12.2. Frontend (`frontend/requirements.txt`)

```
streamlit>=1.40.0
plotly>=5.24.0
requests>=2.32.0
python-dotenv>=1.0.0
```

---

## 13. Geliştirme Aşamaları ve Task Sıralaması

### Aşama 0: Proje Altyapısı
1. Dizin yapısının oluşturulması
2. Docker Compose ve Dockerfile'ların yazılması
3. `.env.example` ve `.gitignore` dosyalarının oluşturulması
4. PostgreSQL container'ının ayağa kaldırılması
5. Backend FastAPI iskeletinin oluşturulması (main.py, config.py, database.py)
6. Alembic migration altyapısının kurulması
7. Veritabanı modellerinin yazılması ve ilk migration'ın çalıştırılması

### Aşama 1: Gerçek Veri ile Çalışan Sistem
8. AWS Service (boto3 ile kaynak çekme) implementasyonu
9. Cost Service (Cost Explorer entegrasyonu) implementasyonu
10. `/api/v1/aws/fetch` endpoint'inin yazılması
11. `/api/v1/data/*` endpoint'lerinin yazılması
12. AI Service (Gemini entegrasyonu) implementasyonu
13. `/api/v1/analysis/run` endpoint'inin yazılması
14. `/api/v1/chat/message` endpoint'inin yazılması
15. Streamlit frontend iskeletinin oluşturulması
16. API Client modülünün yazılması
17. Dashboard sayfasının (KPI + grafikler) implementasyonu
18. Kaynaklar sayfasının implementasyonu
19. AI Analiz sayfasının implementasyonu
20. Chatbot sayfasının implementasyonu
21. Uçtan uca test (AWS -> DB -> Gemini -> Dashboard)

### Aşama 2: Dummy Data ile Zenginleştirme
22. Dummy Service implementasyonu
23. `/api/v1/dummy/seed` ve `/api/v1/dummy/clear` endpoint'lerinin yazılması
24. Sidebar'a dummy data kontrolleri eklenmesi
25. Dashboard'a veri kaynağı filtresi eklenmesi
26. Sunum için zengin dummy data seti oluşturulması

---

## 14. Gemini Orijinal Tasarımından Yapılan İyileştirmeler

| Konu | Gemini Önerisi | İyileştirme | Gerekçe |
|------|---------------|-------------|---------|
| Tablo tasarımı | `resources` + `costs` (2 tablo) | `resources` + `cost_records` + `ai_analyses` + `chat_messages` (4 tablo) | Analiz geçmişi ve sohbet geçmişi kalıcı olarak saklanmalı |
| Veri ayrımı | Belirtilmemiş | `data_source` kolonu tüm tablolarda | Gerçek ve dummy verinin karışmaması, tek komutla temizlik |
| API yapısı | Düz endpoint'ler (`/fetch-aws`, `/analysis`) | Versiyonlu ve gruplu (`/api/v1/aws/fetch`, `/api/v1/analysis/run`) | REST best practice, geriye dönük uyumluluk |
| Konfigürasyon | Belirtilmemiş | Pydantic Settings ile tip-güvenli env yönetimi | Runtime'da hata yakalanması, otomatik doğrulama |
| Migration | Belirtilmemiş | Alembic ile şema versiyonlama | Veritabanı değişikliklerinin takibi ve geri alınabilirliği |
| Docker | Temel compose | Healthcheck'li, depends_on condition'lı compose | Servis bağımlılık sıralaması, sağlık kontrolü |
| Güvenlik | Sidebar'dan credential alma | Sadece `.env` tabanlı, CORS korumalı | Credential'ların frontend'de dolaşmaması |
| Proje yapısı | Belirtilmemiş | Katmanlı mimari (routers/services/models/schemas) | Sorumluluk ayrımı, test edilebilirlik, bakım kolaylığı |
| Yanıt formatı | Belirtilmemiş | Standart JSON envelope (success, message, data) | Frontend'de tutarlı hata yönetimi |
| Dummy data | Tek endpoint | seed + clear + status endpoint'leri | İdempotent işlem, durum kontrolü, kolay temizlik |
| Frontend | Tek sayfa | Multi-page Streamlit (dashboard, resources, analysis, chat) | Daha iyi UX, sayfa bazlı yükleme |
| Cost verisi | Düz kayıt | Zaman serisi modeli (period_start, period_end, granularity) | Trend grafikleri, dönemsel karşılaştırma |
