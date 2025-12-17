# 🌦️ Zonguldak Hava Tahmin Sistemi

Zonguldak için özel olarak geliştirilmiş, yapay zeka destekli hibrit hava durumu tahmin sistemi.

## 🌟 Özellikler

*   **Hibrit Mimari:** ASP.NET Core (Frontend/Backend) + Python (Veri Analizi/AI)
*   **Tarihsel Analiz:** 1980'den bugüne 44 yıllık veri ile analog tahmin (L0-L3 + Trajectory Matching)
*   **Yapay Zeka:** Google Gemini 2.5 Flash ile günlük detaylı hava raporları
*   **Global Patterns:** NAO, AO ve Teleconnection indeksleri ile atmosferik patern analizi
*   **Dinamik Veri:** Open-Meteo API üzerinden anlık ve geçmiş veri çekimi

## 🚀 Kurulum ve Çalıştırma Rehberi

Projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin.

### 1. Gereksinimler

*   [.NET 9.0 SDK](https://dotnet.microsoft.com/download/dotnet/9.0)
*   [Python 3.11+](https://www.python.org/downloads/)
*   [Git](https://git-scm.com/downloads)

### 2. Projeyi Klonlayın

Terminal veya Komut İstemi'ni (CMD) açın ve şu komutları girin:

```powershell
git clone https://github.com/KULLANICI_ADI/Hava-Tahmin-Sistemi.git
cd Hava-Tahmin-Sistemi/ZonguldakWeb
```

### 3. Python Kütüphanelerini Kurun

Gerekli Python paketlerini yükleyin:

```powershell
pip install pandas numpy requests matplotlib google-generativeai scikit-learn
```

### 4. API Anahtarını Ayarlayın (ÖNEMLİ!)

Bu proje Google Gemini API kullanır. Çalışması için bir API anahtarına ihtiyacınız var.

1.  [Google AI Studio](https://aistudio.google.com/apikey) adresinden ücretsiz bir API Key alın.
2.  `appsettings.json` dosyasını açın (yoksa oluşturun).
3.  Aşağıdaki gibi API anahtarınızı ekleyin:

```json
{
  "Logging": {
    "LogLevel": {
      "Default": "Information",
      "Microsoft.AspNetCore": "Warning"
    }
  },
  "AllowedHosts": "*",
  "ConnectionStrings": {
    "DefaultConnection": "Data Source=app.db"
  },
  "PythonSettings": {
    "PythonPath": "python",
    "TimeoutSeconds": 180
  },
  "ApiSettings": {
    "GeminiApiKey": "BURAYA_API_ANAHTARINIZI_YAPISTIRIN"
  }
}
```

> **Not:** `appsettings.json` dosyası güvenlik nedeniyle `.gitignore` listesindedir, yani GitHub'da görünmez. Kendi bilgisayarınızda oluşturmalısınız.

### 5. Uygulamayı Başlatın

Proje dizininde (`ZonguldakWeb` klasörü içindeyken):

```powershell
dotnet run
```

### 6. Tarayıcıda Açın

Uygulama başladığında terminalde bir adres göreceksiniz (genellikle `http://localhost:5268`). Bu adresi tarayıcınıza yapıştırın.

## 📁 Proje Yapısı

*   `Controllers/`: C# Backend kodları
*   `Views/`: HTML/Razor arayüz dosyaları
*   `tarihsel_analiz.py`: Geçmiş verilerle analog tahmin yapan ana Python modülü
*   `hava_durumu.py`: Günlük tahmin ve AI raporu oluşturan Python scripti
*   `global_patterns.py`: Teleconnection indekslerini (NAO, AO) hesaplayan modül
*   `veri_ambari.py`: Tarihsel verileri indiren ve güncelleyen araç

## ⚠️ Lisans ve Kullanım

Bu proje eğitim ve hobi amaçlı geliştirilmiştir. Ticari kullanım için uygun değildir.
