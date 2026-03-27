## İstanbul Ev Fiyat Tahmini

Bu repo, İstanbul için ev fiyat tahmini yapan bir **Makine Öğrenmesi + Streamlit** projesidir.  
Arka planda `RandomForestRegressor` modeli kullanılır, arayüz ise `Streamlit` ile hazırlanmış koyu temalı modern bir web uygulamasıdır.

### Proje Yapısı

- **app.py**: Streamlit ile hazırlanmış web arayüzü. Kullanıcıdan ilçe, metrekare, oda sayısı ve çeşitli ev özelliklerini alıp tahmini fiyatı gösterir.
- **tahmin.py**: Veri setinden modeli eğitir ve `model/ev_model.pkl` olarak kaydeder.
- **data/processed_turkish_house_sales.csv**: Eğitim ve tahminler için kullanılan işlenmiş veri seti.
- **model/ev_model.pkl**: Eğitilmiş model dosyası (lokalde üretilir, `.gitignore` ile ignore edilir).
- **requirements.txt**: Gerekli Python paketleri.

### Kurulum

1. **Repo’yu klonla**

```bash
git clone https://github.com/<kullanici_adi>/<repo_adi>.git
cd <repo_adi>
```

2. **Sanal ortam (önerilir)**

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Mac/Linux
```

3. **Bağımlılıkları yükle**

```bash
pip install -r requirements.txt
```

### Modeli Eğitme

`data/processed_turkish_house_sales.csv` dosyası mevcutsa, modeli eğitmek için:

```bash
python tahmin.py
```

Bu komut çalıştıktan sonra `model/ev_model.pkl` dosyası oluşur.

### Uygulamayı Çalıştırma

Model dosyası oluşturulduktan sonra Streamlit arayüzünü başlatmak için:

```bash
streamlit run app.py
```

Tarayıcıda açılan sayfadan:

- İlçe
- Metrekare
- Oda sayısı
- Dubleks, deniz manzarası, site içi, havuz vb. özellikler
- Bina yaşı aralığı

bilgilerini girerek tahmini ev fiyatını görebilirsin.

### Notlar

- `model/` klasörü ve `.pkl` dosyaları versiyon kontrolüne dahil edilmez (yeniden üretilebilir).
- Büyük veya hassas veri dosyalarını (`data/` altına gelecek yeni dataset’ler vb.) GitHub’a yüklerken boyut ve gizlilik açısından dikkat etmen önerilir.

