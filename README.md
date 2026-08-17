# İstanbul Ev Fiyat Tahmini

İstanbul emlak piyasası için makine öğrenmesi tabanlı ev fiyat tahmin uygulaması. RandomForest regresyon modeli ile konut özelliklerinden fiyat tahmini yapılır; koyu temalı Streamlit arayüzü üzerinden sunulur.

**Teknolojiler:** Python · Streamlit · scikit-learn · Pandas · Joblib

---

## Geliştirici

**Aydın Candemiır**

---

## Özellikler

- RandomForest regresyon ile fiyat tahmini
- Girdi parametreleri: ilçe, metrekare, oda sayısı, dubleks, deniz manzarası, site içi, havuz, bina yaşı
- Model eğitim metrikleri (MAE, MSE)
- Koyu temalı, responsive Streamlit arayüzü
- Yeniden eğitilebilir pipeline (`tahmin.py`)

---

## Gereksinimler

- Python 3.10 veya üzeri
- `data/processed_turkish_house_sales.csv` veri seti

---

## Kurulum

```bash
git clone https://github.com/aydincan99/istanbul-ev-fiyat-tahmini.git
cd istanbul-ev-fiyat-tahmini
python -m venv .venv
```

**Windows:** `.venv\Scripts\activate`  
**macOS / Linux:** `source .venv/bin/activate`

```bash
python -m pip install -U pip
python -m pip install -r requirements.txt
```

---

## Model eğitimi

```bash
python tahmin.py
```

Eğitilmiş model `model/ev_model.pkl` olarak kaydedilir.

---

## Uygulamayı çalıştırma

```bash
streamlit run app.py
```

Tarayıcı: **http://localhost:8501**

Arayüzden ilçe, metrekare, oda sayısı ve konut özelliklerini girerek tahmini fiyatı görüntüleyebilirsiniz.

---

## Proje yapısı

| Dosya / klasör | Açıklama |
|---|---|
| `app.py` | Streamlit tahmin arayüzü |
| `tahmin.py` | Model eğitim scripti |
| `data/processed_turkish_house_sales.csv` | İşlenmiş eğitim veri seti |
| `model/ev_model.pkl` | Eğitilmiş model (yerelde üretilir) |

---

## Lisans

Eğitim ve portfolyo amaçlıdır.
