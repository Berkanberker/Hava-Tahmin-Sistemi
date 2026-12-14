# 🌨️ Zonguldak Kış Avcısı: Hava Tahmin Sistemi

![.NET](https://img.shields.io/badge/.NET-9.0-512BD4?style=flat-square&logo=dotnet)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat-square&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/DB-SQLite-003B57?style=flat-square&logo=sqlite)
![Google Gemini](https://img.shields.io/badge/AI-Google%20Gemini-4285F4?style=flat-square&logo=google)

Zonguldak için geliştirdiğim, kış koşullarına (kar ve soğuk hava) odaklanan bir meteorolojik karar destek sistemi. **ASP.NET Core MVC** web uygulaması arayüzü ve kayıtları yönetir; **Python** betikleri veri çekme, tarihsel analiz ve yapay zekâ raporunu üretir.

![Ana ekran](ekran-goruntuleri/ilkgorunum.png)

## ✨ Özellikler

- **Çok modelli tahmin:** Open-Meteo üzerinden ECMWF, ICON, GFS ve GEM modellerinin 850 hPa ve 2 m sıcaklık, kar, yağmur ve rüzgâr tahminlerini çeker; modelleri tek grafikte karşılaştırır.
- **Tarihsel analog arama:** Kutup, Sibirya, İzlanda, Azor ve Balkanlar dahil 14 noktadan atmosfer verisi toplayarak güncel durumu, arşivdeki geçmiş kış günleriyle kademeli olarak (L0 mevsimsel eleme → L1–L3 benzerlik ve gidişat/trajectory eşleştirme) karşılaştırır ve en benzer tarihleri listeler.
- **Yapay zekâ uzman raporu:** Model çıktılarını Google Gemini'ye göndererek Türkçe, okunabilir bir hava durumu değerlendirmesi üretir.
- **Arşiv:** Her analiz EF Core ile SQLite veritabanına kaydedilir; "Geçmiş Analiz Arşivi" sayfasından eski raporlar grafikleriyle görüntülenebilir.
- **Hibrit mimari:** C# denetleyicisi Python betiklerini `Process` ile çalıştırır, çıktılarını alır ve arayüze aktarır. API anahtarı Python'a ortam değişkeni olarak geçirilir.

## 📸 Ekran Görüntüleri

| Yapay zekâ uzman raporu | Geçmiş analiz arşivi |
|---|---|
| ![Uzman raporu](ekran-goruntuleri/uzmanraporu.png) | ![Arşiv](ekran-goruntuleri/gecmis.png) |

| Analiz grafiği | Konsol çıktısı |
|---|---|
| ![Analiz grafiği](ekran-goruntuleri/zonguldak_analiz.png) | ![Konsol](ekran-goruntuleri/konsol.png) |

## 🛠️ Teknolojiler

- **Web:** ASP.NET Core MVC (.NET 9), Razor, JavaScript
- **Veritabanı:** Entity Framework Core 9, SQLite (Code First, Migrations)
- **Analiz:** Python 3.11, pandas, NumPy, Matplotlib, openmeteo-requests
- **Yapay zekâ:** Google Gemini API (`google-generativeai`)
- **Veri kaynağı:** [Open-Meteo](https://open-meteo.com/) tahmin ve arşiv API'leri

## 🚀 Kurulum

### 1. Gereksinimler
- [.NET 9 SDK](https://dotnet.microsoft.com/download/dotnet/9.0)
- [Python 3.11+](https://www.python.org/downloads/)
- [Google AI Studio](https://aistudio.google.com/apikey) üzerinden ücretsiz bir Gemini API anahtarı

### 2. Projeyi klonlayın
```bash
git clone https://github.com/Berkanberker/Hava-Tahmin-Sistemi.git
cd Hava-Tahmin-Sistemi/ZonguldakWeb
```

### 3. Python paketlerini kurun
```bash
python -m venv .venv
.venv\Scripts\activate        # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

### 4. API anahtarını tanımlayın
Anahtarı koda veya `appsettings.json` dosyasına yazıp GitHub'a göndermemek için ortam değişkeni olarak tanımlayın:

```powershell
# Windows (PowerShell)
$env:ApiSettings__GeminiApiKey = "API_ANAHTARINIZ"
```
```bash
# macOS/Linux
export ApiSettings__GeminiApiKey="API_ANAHTARINIZ"
```

Python yolunu değiştirmeniz gerekirse `appsettings.json` içine şu bölümü ekleyebilirsiniz:
```json
"PythonSettings": { "PythonPath": "python", "TimeoutSeconds": 180 }
```

### 5. Tarihsel arşivi oluşturun (ilk kurulumda bir kez)
Tarihsel analiz, Open-Meteo arşivinden indirilen `wwwroot/ultimate_veri_ambari.csv` dosyasını kullanır:
```bash
python veri_ambari.py
```

### 6. Uygulamayı başlatın
```bash
dotnet run
```
Terminalde görünen adresi (genellikle `http://localhost:5268`) tarayıcıda açın.

## 📁 Proje Yapısı

```
ZonguldakWeb/
├── Controllers/HomeController.cs   # Python betiklerini çalıştırır, sonuçları kaydeder
├── data/ApplicationDbContext.cs    # EF Core veritabanı bağlamı
├── Models/                         # Tahmin kaydı modeli
├── Views/Home/                     # Ana ekran ve geçmiş arşivi
├── hava_durumu.py                  # Güncel çok modelli tahmin + yapay zekâ raporu
├── tarihsel_analiz.py              # Tarihsel analog arama motoru
├── veri_ambari.py                  # Open-Meteo arşivinden tarihsel veri indirir
├── guncelle_500hpa.py              # Arşivdeki 850 hPa verisinden yaklaşık 500 hPa değerleri hesaplar
└── temizlik.py                     # Eski grafik dosyalarını temizler
```

> **Not:** `tarihsel_analiz.py`, NAO/AO gibi teleconnection indeksleri için isteğe bağlı bir `global_patterns.py` modülünü arar. Bu modül repoda yer almaz; bulunmadığında analiz bu adım olmadan çalışmaya devam eder.

## ⚠️ Lisans ve Kullanım

Bu proje eğitim ve hobi amaçlı geliştirilmiştir; resmî bir hava tahmini kaynağı değildir.

## 👤 Geliştirici

**Berkan Berker** · [GitHub](https://github.com/Berkanberker) · [LinkedIn](https://www.linkedin.com/in/berkan-berker-8791a8238) · [Portfolyo](https://berkanberker.github.io/BerkanBerkerPortfolio/)
