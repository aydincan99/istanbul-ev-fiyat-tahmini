import pandas as pd
import numpy as np
import joblib
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error

# 📥 Yeni veriyi oku
veri = pd.read_csv("data/processed_turkish_house_sales.csv")

# Sütun adlarını İngilizce'ye çevir
veri = veri.rename(columns={
    'Metrekare': 'area',
    'Oda_Sayisi': 'numberOfRooms',
    'il': 'province',
    'Ilce': 'district',
    'Mahalle': 'neighbourhood',
    'fiyat': 'price',
    'Tarih': 'date',
    'satici_tip': 'seller_type'
})

veri["price"] = pd.to_numeric(veri["price"], errors="coerce")
veri = veri.dropna(subset=["price", "area", "numberOfRooms", "district"])
veri["price_per_m2"] = veri["price"] / veri["area"]

# Bina yaşı kategorik sütunu ekle (örnek kurallar, gerekirse güncellenebilir)
def bina_yasi_kategori(row):
    if "date" in veri.columns and "year_built" in veri.columns:
        # Eğer yıl bilgisi varsa, bina yaşını hesapla
        try:
            yil = int(str(row["date"])[:4])
            bina_yili = int(row["year_built"])
            yas = yil - bina_yili
        except:
            yas = np.nan
    elif "bina_yasi" in veri.columns:
        try:
            yas = int(row["bina_yasi"])
        except:
            yas = np.nan
    else:
        yas = np.nan
    if pd.isna(yas):
        return "15+ yıl"
    if yas <= 5:
        return "0-5 yıl"
    elif yas <= 10:
        return "5-10 yıl"
    elif yas <= 15:
        return "10-15 yıl"
    else:
        return "15+ yıl"

# Eğer veri setinde bina yaşı ile ilgili bir sütun yoksa, hepsini 15+ yıl olarak ata
if "year_built" in veri.columns or "bina_yasi" in veri.columns:
    veri["bina_yasi_aralik"] = veri.apply(bina_yasi_kategori, axis=1)
else:
    veri["bina_yasi_aralik"] = "15+ yıl"

# İlçe ortalama m2 fiyatları
if "district" in veri.columns:
    district_avg_m2 = veri.groupby("district")["price_per_m2"].mean().to_dict()
    veri["district_avg_m2"] = veri["district"].apply(lambda x: district_avg_m2.get(x, np.nan))
    veri["district_avg_m2"] = veri["district_avg_m2"].fillna(veri["price_per_m2"].mean())
else:
    veri["district_avg_m2"] = veri["price_per_m2"].mean()

# İlçe konum skoru (örnek, istersen güncelleyebilirsin)
location_score_map = {
    "Beşiktaş": 10, "Kadıköy": 10, "Şişli": 9, "Bakırköy": 9, "Sarıyer": 9, "Beyoğlu": 9, "Ataşehir": 8, "Üsküdar": 8,
    "Ümraniye": 7, "Maltepe": 7, "Fatih": 8, "Kartal": 7, "Bahçelievler": 7, "Beykoz": 8, "Büyükçekmece": 6, "Avcılar": 6,
    "Bağcılar": 5, "Bayrampaşa": 6, "Beylikdüzü": 6, "Çekmeköy": 6, "Esenler": 5, "Esenyurt": 4, "Eyüpsultan": 7,
    "Gaziosmanpaşa": 5, "Güngören": 5, "Kağıthane": 7, "Küçükçekmece": 5, "Pendik": 6, "Sancaktepe": 5, "Silivri": 4,
    "Sultanbeyli": 4, "Sultangazi": 4, "Tuzla": 5, "Zeytinburnu": 6, "Adalar": 8, "Arnavutköy": 4, "Çatalca": 4,
    "Şile": 5, "Başakşehir": 7
}
veri["location_score"] = veri["district"].apply(lambda x: location_score_map.get(x, 5))

# Model giriş/çıkış
X = veri[[
    "area", "numberOfRooms", "district", "location_score", "district_avg_m2", "bina_yasi_aralik"
]]
y = np.log1p(veri["price"])

# Pipeline
kategorik = ["numberOfRooms", "district", "bina_yasi_aralik"]
on_islem = ColumnTransformer([("onehot", OneHotEncoder(handle_unknown="ignore"), kategorik)], remainder="passthrough")
model = Pipeline([("on_isleme", on_islem), ("regresyon", RandomForestRegressor(n_estimators=100, random_state=42))])

# Eğitim
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model.fit(X_train, y_train)

# Bina yaşı çarpanları
bina_yasi_carpan_map = {
    "0-5 yıl": 1.20,
    "5-10 yıl": 1.16,
    "10-15 yıl": 1.08,
    "15+ yıl": 1.00
}

# Başarı değerlendirme
# Tahmin edilen fiyatı bina yaşı çarpanıyla çarp
bina_yasi_carpanlar = X_test["bina_yasi_aralik"].map(bina_yasi_carpan_map).values
raw_pred = np.expm1(model.predict(X_test))
y_pred = raw_pred * bina_yasi_carpanlar

y_true = np.expm1(y_test)
print(f"✅ R²: {model.score(X_test, y_test):.4f}")
print(f"📊 MAE: {mean_absolute_error(y_true, y_pred):,.0f} TL")
rmse = np.sqrt(mean_squared_error(y_true, y_pred))
print(f"📊 RMSE: {rmse:,.0f} TL")

# Modeli kaydet
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/ev_model.pkl")
print("📦 Model başarıyla kaydedildi.")
