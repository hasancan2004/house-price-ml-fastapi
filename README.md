# 🏠 Ev Fiyat Tahmin Sistemi

Modern ve kullanıcı dostu bir web arayüzü ile ev fiyat tahminleri yapabileceğiniz bir FastAPI uygulaması.

## 📋 İçindekiler

- [Özellikler](#özellikler)
- [Teknolojiler](#teknolojiler)
- [Kurulum](#kurulum)
- [Kullanım](#kullanım)
- [API Endpoint'leri](#api-endpointleri)
- [Proje Yapısı](#proje-yapısı)
- [Model Hakkında](#model-hakkında)

## ✨ Özellikler

- 🎨 **Modern ve Responsive Tasarım**: Gradient arka plan ve animasyonlarla zenginleştirilmiş kullanıcı arayüzü
- 📊 **12 Önemli Özellik**: Kullanıcıdan sadece en önemli ev özelliklerini toplar
- 🤖 **Otomatik İmputation**: Eksik özellikler pipeline tarafından otomatik olarak doldurulur
- ⚡ **Hızlı Tahmin**: Ridge Regression modeli ile anında fiyat tahminleri
- 📱 **Mobil Uyumlu**: Tüm cihazlarda sorunsuz çalışır

## 🛠 Teknolojiler

- **Backend**: FastAPI
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Template Engine**: Jinja2
- **Machine Learning**: scikit-learn (Ridge Regression)
- **Veri İşleme**: pandas, numpy
- **Sunucu**: Uvicorn

## 📦 Kurulum

### Gereksinimler

- Python 3.8 veya üzeri
- pip (Python paket yöneticisi)

### Adımlar

1. **Projeyi klonlayın:**
   ```bash
   git clone https://github.com/hasancan2004/HousePriceProject.git
   cd HousePriceProject
   ```

2. **Sanal ortam oluşturun (önerilir):**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Bağımlılıkları yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Model dosyasını kontrol edin:**
   - `house_price_ridge.pkl` dosyasının proje dizininde olduğundan emin olun

## 🚀 Kullanım

### Uygulamayı Başlatma

```bash
uvicorn app:app --reload
```

Uygulama varsayılan olarak `http://localhost:8000` adresinde çalışacaktır.

### Web Arayüzü

1. Tarayıcınızda `http://localhost:8000` adresine gidin
2. Form alanlarını doldurun:
   - **Genel Kalite (1-10)**: Evin genel kalite değerlendirmesi
   - **Yaşam Alanı (m²)**: Zemin üstü toplam yaşam alanı
   - **İnşa Yılı**: Evin inşa edildiği yıl
   - **Mahalle**: Evin bulunduğu mahalle adı
   - **Garaj Kapasitesi**: Garajda park edilebilecek araba sayısı
   - **Toplam Bodrum Alanı (m²)**: Bodrumun toplam alanı
   - **Tam Banyo Sayısı**: Tam banyo (lavabo + tuvalet + duş/banyo) sayısı
   - **Zemin Üstü Oda Sayısı**: Zemin üstü toplam oda sayısı
   - **Şömine Sayısı**: Evdeki şömine sayısı
   - **Parsel Alanı (m²)**: Evin bulunduğu parselin toplam alanı
   - **Garaj Alanı (m²)**: Garajın toplam alanı
   - **Merkezi Klima**: Merkezi klima sistemi var mı? (Evet/Hayır)

3. **"Fiyat Tahmini Yap"** butonuna tıklayın
4. Tahmin sonucu sayfada gösterilecektir

## 🔌 API Endpoint'leri

### GET `/`
Ana sayfa. Ev fiyat tahmin formunu gösterir.

**Response**: HTML sayfası

### POST `/predict`
Ev fiyat tahmini yapar.

**Request Body:**
```json
{
  "features": {
    "OverallQual": 7,
    "GrLivArea": 1500.0,
    "YearBuilt": 2000,
    "Neighborhood": "CollgCr",
    "GarageCars": 2,
    "TotalBsmtSF": 1000.0,
    "FullBath": 2,
    "TotRmsAbvGrd": 6,
    "Fireplaces": 1,
    "LotArea": 8000.0,
    "GarageArea": 500.0,
    "CentralAir": "Y"
  }
}
```

**Response:**
```json
{
  "predicted_price": 185000.0
}
```

**cURL Örneği:**
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "features": {
      "OverallQual": 7,
      "GrLivArea": 1500.0,
      "YearBuilt": 2000,
      "Neighborhood": "CollgCr",
      "GarageCars": 2,
      "TotalBsmtSF": 1000.0,
      "FullBath": 2,
      "TotRmsAbvGrd": 6,
      "Fireplaces": 1,
      "LotArea": 8000.0,
      "GarageArea": 500.0,
      "CentralAir": "Y"
    }
  }'
```

## 📁 Proje Yapısı

```
HousePriceProject/
│
├── app.py                 # FastAPI uygulaması
├── house_price_ridge.pkl  # Eğitilmiş model dosyası
├── requirements.txt       # Python bağımlılıkları
├── README.md             # Bu dosya
│
└── templates/
    └── index.html        # Ana sayfa HTML şablonu
```

## 🤖 Model Hakkında

- **Model Tipi**: Ridge Regression
- **Pipeline**: Veri ön işleme ve imputation işlemleri pipeline içinde yapılmaktadır
- **Özellik İmputation**: Kullanıcıdan alınmayan özellikler otomatik olarak pipeline tarafından doldurulur
- **Model Dosyası**: `house_price_ridge.pkl` dosyası eğitilmiş pipeline ve feature isimlerini içerir

### Model İçeriği

Model dosyası şu anahtarları içerir:
- `pipeline`: Eğitilmiş scikit-learn pipeline'ı
- `feature_names`: Modelin beklediği tüm özellik isimleri

## 🎯 Özellikler

Formda kullanıcıdan toplanan 12 önemli özellik:

1. **OverallQual** - Genel Kalite (1-10)
2. **GrLivArea** - Yaşam Alanı (m²)
3. **YearBuilt** - İnşa Yılı
4. **Neighborhood** - Mahalle
5. **GarageCars** - Garaj Kapasitesi
6. **TotalBsmtSF** - Toplam Bodrum Alanı (m²)
7. **FullBath** - Tam Banyo Sayısı
8. **TotRmsAbvGrd** - Zemin Üstü Oda Sayısı
9. **Fireplaces** - Şömine Sayısı
10. **LotArea** - Parsel Alanı (m²)
11. **GarageArea** - Garaj Alanı (m²)
12. **CentralAir** - Merkezi Klima (Y/N)

Diğer özellikler pipeline tarafından otomatik olarak impute edilir.

## 📝 Notlar

- Model dosyası (`house_price_ridge.pkl`) proje dizininde bulunmalıdır
- Eğer model dosyası yoksa, önce modeli eğitmeniz gerekmektedir
- Uygulama geliştirme modunda (`--reload`) çalıştırıldığında kod değişikliklerini otomatik algılar

## 🤝 Katkıda Bulunma

1. Bu projeyi fork edin
2. Feature branch oluşturun (`git checkout -b feature/AmazingFeature`)
3. Değişikliklerinizi commit edin (`git commit -m 'Add some AmazingFeature'`)
4. Branch'inizi push edin (`git push origin feature/AmazingFeature`)
5. Bir Pull Request oluşturun

## 📄 Lisans

Bu proje açık kaynaklıdır ve MIT lisansı altında lisanslanmıştır.

## 👤 Yazar

Proje sahibi: hasancan2004

## 🙏 Teşekkürler

- FastAPI topluluğu
- scikit-learn geliştiricileri
- Tüm açık kaynak katkıda bulunanlar

---

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!

