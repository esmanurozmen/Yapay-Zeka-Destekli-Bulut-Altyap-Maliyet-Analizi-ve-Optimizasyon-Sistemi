# Minimal Task Listesi -- FinOps AI Optimizer

Asagida `project_architecture.md` dosyasindaki tum gereksinimleri kapsayan, sirali ve birbirine bagli minimal task'lar yer almaktadir. Her task'in ciktisi (hangi dosyalar olusturulur/duzenlenir) ve basari kriteri acikca belirtilmistir.

---

## ASAMA 0 -- Proje Altyapisi

### Task 1: Dizin Yapisi ve Proje Iskeletini Olustur -- ✅ TAMAMLANDI

Tum bos dizinleri ve `__init__.py` dosyalarini olustur. Henuz icerik yok, sadece iskelet.

- **Olusturulacak dizinler:** `backend/`, `backend/app/`, `backend/app/models/`, `backend/app/schemas/`, `backend/app/routers/`, `backend/app/services/`, `backend/alembic/`, `backend/alembic/versions/`, `frontend/`, `frontend/app/`, `frontend/app/pages/`, `frontend/app/components/`, `scripts/`
- **Olusturulacak dosyalar:** Her Python paketinde `__init__.py`
- **Basari kriteri:** Dizin agaci `project_architecture.md` Bolum 4 ile birebir eslesiyor.

---

### Task 2: Konfigurasyon Dosyalari (.env.example, .gitignore) -- ✅ TAMAMLANDI

- `.env.example`: Bolum 9.2'deki sablonu birebir yaz.
- `.gitignore`: Python, `.env`, `__pycache__`, `.venv`, `postgres_data`, IDE dosyalari icin kapsamli gitignore.
- **Basari kriteri:** Hassas bilgi icermeyen, sablona uygun dosyalar mevcut.

---

### Task 3: Docker Compose ve Dockerfile'lar -- ✅ TAMAMLANDI

- `docker-compose.yml`: Bolum 10.1'deki yaml'i yaz (postgres, backend, frontend; healthcheck'ler, volume).
- `backend/Dockerfile`: Bolum 10.2'deki multi-stage build.
- `frontend/Dockerfile`: Bolum 10.3'teki build.
- `scripts/wait-for-it.sh`: Standart wait-for-it script.
- **Basari kriteri:** `docker-compose config` hatasiz calisir (henuz build edilmez).

---

### Task 4: Backend requirements.txt ve Frontend requirements.txt -- ✅ TAMAMLANDI

- `backend/requirements.txt`: Bolum 12.1'deki bagimliliklari yaz.
- `frontend/requirements.txt`: Bolum 12.2'deki bagimliliklari yaz.
- **Basari kriteri:** Dosyalar mevcut, versiyon constraint'leri dogru.

---

### Task 5: Pydantic Settings Konfigurasyon Modulu -- ✅ TAMAMLANDI

- `backend/app/config.py`: Bolum 9.1'deki `Settings` sinifini yaz (tum alanlar, `database_url` property, `model_config`).
- **Basari kriteri:** `.env` dosyasindan ortam degiskenlerini okuyabilen, tip-guvenli bir Settings sinifi.

---

### Task 6: SQLAlchemy Database Baglantisi -- ✅ TAMAMLANDI

- `backend/app/database.py`: Async engine (`create_async_engine`), `AsyncSession` factory (`async_sessionmaker`), `get_db` dependency fonksiyonu, `Base` declarative base.
- **Basari kriteri:** FastAPI dependency injection ile kullanilabilir async session yonetimi.

---

### Task 7: SQLAlchemy ORM Modelleri (4 Tablo) -- ✅ TAMAMLANDI

Bolum 5.2'deki ER diyagramina birebir uygun modeller:

- `backend/app/models/resource.py`: `Resource` modeli (uuid PK, resource_id UK, resource_type, name, region, details JSONB, status, data_source, created_at, updated_at).
- `backend/app/models/cost.py`: `CostRecord` modeli (uuid PK, resource_id FK, service_name, amount Numeric, currency, period_start, period_end, granularity, data_source, created_at).
- `backend/app/models/analysis.py`: `AIAnalysis` modeli (uuid PK, resource_summary JSONB, prompt_sent, recommendations JSONB, total_potential_saving, model_used, data_source, created_at).
- `backend/app/models/chat.py`: `ChatMessage` modeli (uuid PK, session_id, role, content, context_data JSONB, created_at).
- `backend/app/models/__init__.py`: Tum modelleri re-export et.
- **Basari kriteri:** 4 model, `data_source` kolonu olan 3 tabloda mevcut, FK iliskiler dogru, indeksler tanimli.

---

### Task 8: Alembic Migration Altyapisi ve Ilk Migration -- ✅ TAMAMLANDI

- `backend/alembic.ini`: Alembic konfigurasyonu (`sqlalchemy.url` alanini env'den okuyacak sekilde).
- `backend/alembic/env.py`: Async migration destekli env.py (Base.metadata'yi import eder).
- Ilk migration dosyasi: `backend/alembic/versions/001_initial_tables.py`
- **Basari kriteri:** `alembic upgrade head` komutu 4 tabloyu olusturur, `alembic downgrade base` geri alir.

---

### Task 9: FastAPI Ana Uygulama Iskeleti -- ✅ TAMAMLANDI

- `backend/app/main.py`: FastAPI app factory, lifespan (DB baglantisi), CORS middleware (localhost:8501 origin), `/health` endpoint'i, router include (bos router'lar).
- **Basari kriteri:** `uvicorn app.main:app` ile baslatildiginda `/health` endpoint'i `{"status": "healthy"}` doner, `/docs` Swagger UI acilir.

---

## ASAMA 1 -- Gercek Veri ile Calisan Sistem (Backend)

### Task 10: Pydantic Request/Response Semalari -- ✅ TAMAMLANDI

- `backend/app/schemas/resource.py`: `ResourceResponse`, `ResourceListResponse`
- `backend/app/schemas/cost.py`: `CostSummaryResponse`, `CostTrendResponse`, `CostTrendItem`
- `backend/app/schemas/analysis.py`: `AnalysisRunResponse`, `RecommendationItem`, `AnalysisHistoryResponse`
- `backend/app/schemas/chat.py`: `ChatMessageRequest`, `ChatMessageResponse`, `ChatHistoryResponse`
- Ortak: `APIResponse` (success, message, data, timestamp) wrapper sema.
- **Basari kriteri:** Tum endpoint girdi/cikti tipleri tanimli, Bolum 6.1'deki standart yanit formatina uygun.

---

### Task 11: Data Service (CRUD Operasyonlari) -- ✅ TAMAMLANDI

- `backend/app/services/data_service.py`:
  - `get_resources(db, data_source, resource_type)` -- filtreli kaynak listesi.
  - `get_cost_summary(db, data_source, days)` -- toplam ve servis bazli maliyet ozeti.
  - `get_cost_trend(db, data_source, days)` -- gunluk maliyet trendi.
  - `get_dashboard_data(db, data_source, days)` -- birlestik dashboard verisi.
  - `upsert_resources(db, resources, data_source)` -- kaynak ekleme/guncelleme.
  - `insert_cost_records(db, records, data_source)` -- maliyet kaydi ekleme.
- **Basari kriteri:** Tum CRUD operasyonlari async, `data_source` filtresi her sorguda aktif.

---

### Task 12: Data Router (`/api/v1/data/*`) -- ✅ TAMAMLANDI

- `backend/app/routers/data.py`:
  - `GET /resources` -- query params: data_source, resource_type
  - `GET /costs/summary` -- query params: data_source, days
  - `GET /costs/trend` -- query params: data_source, days
  - `GET /dashboard` -- query params: data_source, days
- `backend/app/main.py`'e router'i include et.
- **Basari kriteri:** `/api/v1/data/dashboard` cagrildiginda (DB bossa bile) bos veri seti ile basarili yanit doner.

---

### Task 13: AWS Service (Boto3 Kaynak Cekme) -- ✅ TAMAMLANDI

- `backend/app/services/aws_service.py`:
  - `fetch_ec2_instances(region)` -- EC2 instance listesi, detaylari (instance_type, state, launch_time, vpc_id).
  - `fetch_s3_buckets()` -- S3 bucket listesi, boyut ve nesne sayisi.
  - `fetch_rds_instances(region)` -- RDS instance listesi, detaylari (engine, class, storage, multi_az).
  - `fetch_ebs_volumes(region)` -- EBS volume listesi, detaylari (type, size, iops, attached_to).
  - `fetch_all_resources()` -- Tum kaynaklari birlestir, `Resource` modeline uygun dict listesi don.
- **Basari kriteri:** Gercek AWS credential ile calistiginda kaynaklari doner, credential yoksa anlamli hata mesaji.

---

### Task 14: Cost Service (AWS Cost Explorer) -- ✅ TAMAMLANDI

- `backend/app/services/cost_service.py`:
  - `fetch_cost_and_usage(start_date, end_date, granularity)` -- Cost Explorer API'den ham veri.
  - `get_cost_by_service(start_date, end_date)` -- Servis bazli maliyet ozeti.
  - Donen veriyi `CostRecord` modeline uygun dict listesine donustur.
- **Basari kriteri:** Cost Explorer verisini parse eder, gunluk kayitlar olusturur.

---

### Task 15: AWS Router (`/api/v1/aws/*`) -- ✅ TAMAMLANDI

- `backend/app/routers/aws.py`:
  - `POST /fetch` -- AWSService + CostService kullanarak tum verileri ceker, DB'ye kaydeder (`data_source='aws_live'`), ozet doner.
  - `GET /status` -- Son basarili fetch isleminin bilgisini doner (son fetch zamani, kaynak sayisi).
- `backend/app/main.py`'e router'i include et.
- **Basari kriteri:** `/api/v1/aws/fetch` cagrildiginda AWS'ye baglanir, verileri DB'ye yazar, Bolum 6.2'deki yanit formatini doner.

---

### Task 16: AI Service (Gemini Entegrasyonu) -- ✅ TAMAMLANDI

- `backend/app/services/ai_service.py`:
  - `AIService.__init__(api_key, model_name)` -- Gemini model konfigurasyonu.
  - `analyze_costs(resource_summary, cost_data)` -- Bolum 8.3'teki prompt sablonuyla analiz, JSON parse, `AIAnalysis` modeline uygun dict don.
  - `chat_response(user_message, context, history)` -- System prompt + baglam + gecmis ile sohbet yaniti uret.
- **Basari kriteri:** Gemini API'ye basarili istek gonderir, yapilandirilmis JSON yanit alir.

---

### Task 17: Analysis Router (`/api/v1/analysis/*`) -- ✅ TAMAMLANDI

- `backend/app/routers/analysis.py`:
  - `POST /run` -- DB'den veri ozetini ceker, AIService'e gonderir, sonucu `ai_analyses` tablosuna kaydeder.
  - `GET /latest` -- Son analiz kaydini doner.
  - `GET /history` -- Gecmis analizlerin listesi (sayfalanmis).
- Query param: `include_dummy` (bool, default: false).
- **Basari kriteri:** Analiz baslatildiginda Gemini'den oneri listesi donuyor ve DB'ye kaydediliyor.

---

### Task 18: Chat Router (`/api/v1/chat/*`) -- ✅ TAMAMLANDI

- `backend/app/routers/chat.py`:
  - `POST /message` -- Kullanici mesajini alir, DB'den baglam ceker, AIService.chat_response cagirir, her iki mesaji (user + assistant) DB'ye kaydeder.
  - `GET /history/{session_id}` -- Belirli oturumun mesaj gecmisi.
- **Basari kriteri:** Chatbot mesaji gonderildiginde anlamli bir AI yaniti donuyor, sohbet gecmisi kaydediliyor.

---

## ASAMA 1 -- Gercek Veri ile Calisan Sistem (Frontend)

### Task 19: Streamlit Ana Sayfa ve Konfigurasyon -- ✅ TAMAMLANDI

- `frontend/app/main.py`: Uygulama basligi, genel bilgi, backend baglanti durumu gostergesi (`/health` kontrol).
- `frontend/app/config.py`: `BACKEND_URL` ortam degiskeninden okunan konfigurasyon.
- **Basari kriteri:** Streamlit acildiginda baslik ve backend durumu goruntuleniyor.

---

### Task 20: API Client Modulu -- ✅ TAMAMLANDI

- `frontend/app/api_client.py`: `FinOpsAPIClient` sinifi -- Bolum 7.2'deki tum metodlar (fetch_aws_data, get_dashboard_data, get_cost_trend, run_analysis, send_chat_message, seed_dummy_data, clear_dummy_data, health_check). Hata yonetimi ve timeout ayarlari.
- **Basari kriteri:** Tum backend endpoint'lerine HTTP istegi gonderebilen, hata yakalayan client sinifi.

---

### Task 21: Sidebar Bileseni -- ✅ TAMAMLANDI

- `frontend/app/components/sidebar.py`: Veri Kaynagi Secimi (radio: Gercek/Dummy/Tumu), AWS Veri Cekme butonu, Dummy Data Yukle/Temizle butonlari, Tarih Araligi filtresi. Secimler `st.session_state`'te saklanir.
- **Basari kriteri:** Sidebar render ediliyor, butonlar API client'i tetikliyor, secimler persist ediyor.

---

### Task 22: Dashboard Sayfasi (KPI + Grafikler) -- ✅ TAMAMLANDI

- `frontend/app/components/kpi_cards.py`: 4 KPI karti (toplam maliyet, kaynak sayisi, en pahali servis, tahmini tasarruf).
- `frontend/app/components/charts.py`: Plotly Pie Chart (servis dagilimi), Line Chart (maliyet trendi), Bar Chart (bolge bazli).
- `frontend/app/pages/1_dashboard.py`: KPI kartlari + 3 grafik, sidebar filtreleriyle reaktif.
- **Basari kriteri:** Dashboard sayfasi acildiginda KPI'lar ve 3 grafik goruntuleniyor (veri varsa dolu, yoksa bos durum mesaji).

---

### Task 23: Kaynaklar Sayfasi -- ✅ TAMAMLANDI

- `frontend/app/pages/2_resources.py`: Kaynak tipi filtresi (selectbox), filtrelenmis kaynak tablosu (`st.dataframe`), secili kaynak icin detay karti.
- **Basari kriteri:** Kaynak listesi tablo olarak goruntuleniyor, tip filtresi calisiyor.

---

### Task 24: AI Analiz Sayfasi -- ✅ TAMAMLANDI

- `frontend/app/pages/3_analysis.py`: "Analiz Baslat" butonu, spinner, oneri kartlari (kategori ikonu, kaynak bilgisi, tasarruf miktari, aciklama), gecmis analizler listesi.
- **Basari kriteri:** Analiz baslatildiginda oneriler kartlar halinde goruntuleniyor.

---

### Task 25: Chatbot Sayfasi -- ✅ TAMAMLANDI

- `frontend/app/pages/4_chat.py`: `st.chat_message` ile mesaj gecmisi, `st.chat_input` ile kullanici girdisi, oturum bazli (session_id) sohbet, "Yeni Sohbet" butonu.
- **Basari kriteri:** Mesaj gonderildiginde AI yaniti baloncuk olarak goruntuleniyor, gecmis korunuyor.

---

## ASAMA 2 -- Dummy Data ile Zenginlestirme

### Task 26: Dummy Service ve Endpoint'leri -- ✅ TAMAMLANDI

- `backend/app/services/dummy_service.py`: Bolum 8.4'teki `DummyService` -- gercekci kaynak uretimi, 90 gunluk maliyet gecmisi, haftalik patern, varyasyon.
- `backend/app/routers/dummy.py`:
  - `POST /seed` -- Dummy data uret ve kaydet (idempotent).
  - `DELETE /clear` -- Tum `data_source='dummy_seed'` kayitlarini sil.
  - `GET /status` -- Dummy veri istatistikleri (kaynak sayisi, kayit sayisi, tarih araligi).
- Sidebar'daki "Dummy Data Yukle"/"Temizle" butonlari zaten bu endpoint'lere baglanacak (Task 21'de API client hazir).
- **Basari kriteri:** `/api/v1/dummy/seed` cagrildiginda DB'de gercekci dummy data olusur, `/api/v1/dummy/clear` ile temizlenir, dashboard grafikleri zengin goruntulenir.

---

## Bagimlilik Akisi

```mermaid
graph TD
    T1["Task 1: Dizin Yapisi"]
    T2["Task 2: .env, .gitignore"]
    T3["Task 3: Docker"]
    T4["Task 4: requirements.txt"]
    T5["Task 5: config.py"]
    T6["Task 6: database.py"]
    T7["Task 7: ORM Modelleri"]
    T8["Task 8: Alembic"]
    T9["Task 9: FastAPI main.py"]
    T10["Task 10: Schemas"]
    T11["Task 11: Data Service"]
    T12["Task 12: Data Router"]
    T13["Task 13: AWS Service"]
    T14["Task 14: Cost Service"]
    T15["Task 15: AWS Router"]
    T16["Task 16: AI Service"]
    T17["Task 17: Analysis Router"]
    T18["Task 18: Chat Router"]
    T19["Task 19: ST main + config"]
    T20["Task 20: API Client"]
    T21["Task 21: Sidebar"]
    T22["Task 22: Dashboard"]
    T23["Task 23: Resources Page"]
    T24["Task 24: Analysis Page"]
    T25["Task 25: Chat Page"]
    T26["Task 26: Dummy Service"]

    T1 --> T2
    T1 --> T3
    T1 --> T4
    T4 --> T5
    T5 --> T6
    T6 --> T7
    T7 --> T8
    T5 --> T9
    T8 --> T9
    T7 --> T10
    T10 --> T11
    T11 --> T12
    T12 --> T9
    T5 --> T13
    T5 --> T14
    T13 --> T15
    T14 --> T15
    T11 --> T15
    T15 --> T9
    T5 --> T16
    T11 --> T17
    T16 --> T17
    T17 --> T9
    T11 --> T18
    T16 --> T18
    T18 --> T9
    T4 --> T19
    T19 --> T20
    T20 --> T21
    T21 --> T22
    T20 --> T22
    T20 --> T23
    T20 --> T24
    T20 --> T25
    T11 --> T26
    T26 --> T9
```

Her task tamamlandiginda bir sonrakine gecilebilir. Paralel calistirilabilecek task'lar: (T2, T3, T4) birlikte, (T13, T14, T16) birlikte, (T22, T23, T24, T25) birlikte.
