import streamlit as st
import pandas as pd
import joblib
import numpy as np
import time

# Modeli yükle
model = joblib.load("model/ev_model.pkl")

st.set_page_config(page_title="İstanbul Ev Fiyat Tahmini", page_icon="🏠", layout="centered")

# Tema seçimi ve diğer temalar kaldırıldı, sadece Gece Modu aktif
THEME = {
    "primaryColor": "#00adb5",  # Canlı mavi
    "backgroundColor": "#222831",  # Koyu gri
    "secondaryBackgroundColor": "#393e46",  # Orta koyu gri
    "textColor": "#ffffff",  # Beyaz
    "fontFamily": "'Segoe UI', Arial, sans-serif"
}

st.markdown(f"""
    <style>
    .stApp {{
        background-color: {THEME['backgroundColor']};
        color: {THEME['textColor']};
        font-family: {THEME['fontFamily']};
        font-size: 1.15rem;
        font-weight: bold;
    }}
    .st-emotion-cache-1v0mbdj {{
        background-color: {THEME['secondaryBackgroundColor']} !important;
        color: {THEME['textColor']} !important;
        font-weight: bold !important;
        font-size: 1.12rem !important;
        border-radius: 18px !important;
        box-shadow: 0 2px 16px #00000040 !important;
    }}
    .st-emotion-cache-1c7y2kd {{
        color: {THEME['primaryColor']} !important;
        font-weight: bold !important;
        font-size: 1.25rem !important;
        letter-spacing: 1px;
        text-shadow: 0 2px 8px #00000080;
    }}
    .stMarkdown, .stText, .stSelectbox, .stSlider, .stButton, .stToggle {{
        color: {THEME['textColor']} !important;
        font-family: {THEME['fontFamily']} !important;
        font-weight: bold !important;
        font-size: 1.12rem !important;
    }}
    .stButton>button {{
        background-color: {THEME['primaryColor']} !important;
        color: #fff !important;
        border-radius: 12px !important;
        font-weight: bold !important;
        font-size: 1.1rem !important;
        box-shadow: 0 2px 8px #00adb580;
        transition: background 0.2s, box-shadow 0.2s;
    }}
    .stButton>button:hover {{
        background-color: #008891 !important;
        box-shadow: 0 4px 16px #00adb5cc;
    }}
    .stTextInput>div>input, .stSelectbox>div>div>div>input {{
        background: #393e46 !important;
        color: #fff !important;
        border-radius: 8px !important;
        border: 1.5px solid #00adb5 !important;
        font-size: 1.08rem !important;
    }}
    .stSlider>div>div>div {{
        background: #00adb5 !important;
    }}
    .stInfo, .stSuccess, .stWarning, .stError {{
        border-radius: 12px !important;
        font-weight: bold !important;
        font-size: 1.08rem !important;
        box-shadow: 0 2px 8px #00adb540;
    }}
    hr {{
        border: none;
        border-top: 2px solid #00adb5;
        margin: 24px 0;
    }}
    </style>
""", unsafe_allow_html=True)

# Başlık ve açıklama - özel başlık stili ve ikon
st.markdown("""
<div style='display:flex;align-items:center;gap:16px;'>
    <span style='font-size:2.5rem;line-height:1;'>🏠</span>
    <span style='font-size:2.2rem;font-weight:900;letter-spacing:1px;color:#00adb5;'>İstanbul Ev Fiyat Tahmini</span>
</div>
<div style='margin-top:8px;font-size:1.15rem;color:#eee;'>
    <span style='background:#00adb5;padding:4px 12px;border-radius:8px;color:#fff;font-weight:700;'>Hayalindeki evi seç, fiyatı animasyonla öğren!</span>
</div>
---
""", unsafe_allow_html=True)

# İlçe seçimi
ISTANBUL_ILCELER = [
    "Adalar", "Arnavutköy", "Ataşehir", "Avcılar", "Bağcılar", "Bahçelievler", "Bakırköy", "Başakşehir", "Bayrampaşa",
    "Beşiktaş", "Beykoz", "Beylikdüzü", "Beyoğlu", "Büyükçekmece", "Çatalca", "Çekmeköy", "Esenler", "Esenyurt",
    "Eyüpsultan", "Fatih", "Gaziosmanpaşa", "Güngören", "Kadıköy", "Kağıthane", "Kartal", "Küçükçekmece", "Maltepe",
    "Pendik", "Sancaktepe", "Sarıyer", "Silivri", "Sultanbeyli", "Sultangazi", "Şile", "Şişli", "Tuzla", "Ümraniye",
    "Üsküdar", "Zeytinburnu"
]
ilce = st.selectbox("📍 İlçe Seç", ISTANBUL_ILCELER)

# Metrekare ve oda
col1, col2 = st.columns(2)
with col1:
    metrekare = st.slider("🏢 Metrekare", 60, 300, 100)
with col2:
    oda = st.selectbox("🛏️ Oda Sayısı", ["1+1", "2+1", "3+1", "4+1", "5+1"])

# Emoji kartları ile özellik seçimi
st.markdown("### 🏡 Ev Özellikleri (Tıkla Seç)")
# Özellik seçimleri (Sıfır/Yeni kaldırıldı, bina yaşı eklendi)
colA, colB, colC, colD = st.columns(4)
with colA:
    is_dublex = st.toggle("🏠 Dubleks", value=False)
    is_triplex = st.toggle("🏢 Triplex", value=False)
with colB:
    is_sea_view = st.toggle("🌊 Deniz Manzaralı", value=False)
    is_main_road = st.toggle("🛣️ Ana Cadde", value=False)
with colC:
    is_pool = st.toggle("🏊 Havuzlu", value=False)
    is_central = st.toggle("📍 Merkeze Yakın", value=False)
with colD:
    is_near_transport = st.toggle("🚇 Toplu Taşıma", value=False)
    # Sıfır/Yeni kaldırıldı

colE, colF, colG, colH = st.columns(4)
with colE:
    is_garden = st.toggle("🌳 Bahçeli", value=False)
    is_furnished = st.toggle("🛋️ Eşyalı", value=False)
with colF:
    is_in_site = st.toggle("🏢 Site İçi", value=False)
    is_south_facing = st.toggle("☀️ Güney Cephe", value=False)
with colG:
    is_mustakil = st.toggle("🏡 Müstakil", value=False)
    is_roof_floor = st.toggle("🏠 Çatı Katı", value=False)
with colH:
    is_ground_floor = st.toggle("🏡 Bahçe/Zemin Kat", value=False)

# Bina yaşı selectbox
bina_yasi_aralik = st.selectbox(
    "🏗️ Bina Yaşı",
    ["0-5 yıl", "5-10 yıl", "10-15 yıl", "15+ yıl"],
    index=0
)
# Bina yaşı çarpanları
bina_yasi_carpan_map = {
    "0-5 yıl": 1.20,
    "5-10 yıl": 1.16,
    "10-15 yıl": 1.08,
    "15+ yıl": 1.00
}
bina_yasi_carpan = bina_yasi_carpan_map[bina_yasi_aralik]

# Özellik çarpanları (is_new kaldırıldı)
feature_multipliers = {
    "is_dublex": 1.10,           # %10 arttır
    "is_triplex": 1.15,         # %15 arttır
    "is_sea_view": 1.05,        # %5 arttır
    "is_main_road": 1.05,       # %5 arttır
    "is_pool": 1.08,            # %8 arttır
    "is_central": 1.06,         # %6 arttır
    "is_near_transport": 1.05,  # %5 arttır
    # "is_new": 1.10,           # kaldırıldı
    "is_garden": 1.06,          # %6 arttır
    "is_furnished": 1.06,       # %6 arttır
    "is_in_site": 1.04,         # %4 arttır
    "is_south_facing": 1.02,    # %2 arttır
    "is_mustakil": 1.04,        # %4 arttır
    "is_roof_floor": 1.02,      # %2 arttır
    "is_ground_floor": 1.02     # %2 arttır (bahçe/zemin kat)
}

def calculate_multiplier_app(row):
    multiplier = 1.0
    for feature, carp in feature_multipliers.items():
        if row.get(feature, 0):
            multiplier *= carp
    return multiplier

# Kullanıcıdan gelen özellikleri dict olarak hazırla
feature_row = {
    "is_dublex": int(is_dublex),
    "is_triplex": int(is_triplex),
    "is_sea_view": int(is_sea_view),
    "is_main_road": int(is_main_road),
    "is_pool": int(is_pool),
    "is_central": int(is_central),
    "is_near_transport": int(is_near_transport),
    # "is_new": int(is_new),  # kaldırıldı
    "is_garden": int(is_garden),
    "is_furnished": int(is_furnished),
    "is_in_site": int(is_in_site),
    "is_south_facing": int(is_south_facing),
    "is_mustakil": int(is_mustakil),
    "is_roof_floor": int(is_roof_floor),
    "is_ground_floor": int(is_ground_floor)
}
feature_bonus_multiplier = calculate_multiplier_app(feature_row) * bina_yasi_carpan

# İlçe konum puanı ve district m2 fiyatı
veri = pd.read_csv("data/processed_turkish_house_sales.csv")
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
district_avg_m2 = veri.groupby("district")["price_per_m2"].mean().to_dict()
district_m2_values = np.array(list(district_avg_m2.values()))
district_m2_cap = np.percentile(district_m2_values, 90)
district_m2 = min(district_avg_m2.get(ilce, veri["price_per_m2"].mean()), district_m2_cap)
location_score_map = {
    "Beşiktaş": 10, "Kadıköy": 10, "Şişli": 9, "Bakırköy": 9, "Sarıyer": 9, "Beyoğlu": 9, "Ataşehir": 8, "Üsküdar": 8,
    "Ümraniye": 7, "Maltepe": 7, "Fatih": 8, "Kartal": 7, "Bahçelievler": 7, "Beykoz": 8, "Büyükçekmece": 6, "Avcılar": 6,
    "Bağcılar": 5, "Bayrampaşa": 6, "Beylikdüzü": 6, "Çekmeköy": 6, "Esenler": 5, "Esenyurt": 4, "Eyüpsultan": 7,
    "Gaziosmanpaşa": 5, "Güngören": 5, "Kağıthane": 7, "Küçükçekmece": 5, "Pendik": 6, "Sancaktepe": 5, "Silivri": 4,
    "Sultanbeyli": 4, "Sultangazi": 4, "Tuzla": 5, "Zeytinburnu": 6, "Adalar": 8, "Arnavutköy": 4, "Çatalca": 4,
    "Şile": 5, "Başakşehir": 7
}
location_score = location_score_map.get(ilce, 5)

st.info(f"İlçe ortalama m² fiyatı: {district_m2:,.0f} TL", icon="📊")
st.info(f"Seçilen ilçe için konum puanı: **{location_score}/10**", icon="📍")

# Tahmin için girdi verisi
# (mahalle ile ilgili alanlar yok)
girdi = pd.DataFrame({
    "area": [metrekare],
    "numberOfRooms": [oda],
    "district": [ilce],
    "location_score": [location_score],
    "district_avg_m2": [district_m2],
    "bina_yasi_aralik": [bina_yasi_aralik]  # <-- Bunu ekle!
})

# Tahmin butonu ve animasyonlu sonuç
st.markdown("---")
if st.button("💡 Tahmini Fiyatı Hesapla", use_container_width=True):
    log_fiyat = model.predict(girdi)[0]
    fiyat = np.expm1(log_fiyat) * 0.5 * bina_yasi_carpan
    if ilce == "Kadıköy":
        fiyat *= 5.5
    fiyat = max(fiyat, 1_500_000)
    # Fiyat animasyonu
    anim_fiyat = 0
    step = int(fiyat // 30)
    fiyat_placeholder = st.empty()
    for val in range(0, int(fiyat), step):
        fiyat_placeholder.success(f"💰 Tahmini Fiyat: {val:,} TL", icon="💰")
        time.sleep(0.03)
    fiyat_placeholder.success(f"💰 Tahmini Fiyat: {int(fiyat):,} TL", icon="💰")
    # Ev raporu
    st.markdown("---")
    st.markdown("### 📝 Ev Raporu")
    rapor = []
    toplam_carpan = bina_yasi_carpan
    if is_dublex:
        rapor.append("+ Dubleks: +%10 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_dublex"]
    if is_triplex:
        rapor.append("+ Triplex: +%15 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_triplex"]
    if is_sea_view:
        rapor.append("+ Deniz manzaralı: +%5 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_sea_view"]
    if is_main_road:
        rapor.append("+ Ana caddeye yakın: +%5 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_main_road"]
    if is_pool:
        rapor.append("+ Havuzlu: +%8 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_pool"]
    if is_central:
        rapor.append("+ Merkeze yakın: +%6 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_central"]
    if is_near_transport:
        rapor.append("+ Toplu taşımaya yakın: +%5 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_near_transport"]
    # if is_new: ... kaldırıldı
    if is_garden:
        rapor.append("+ Bahçeli: +%6 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_garden"]
    if is_furnished:
        rapor.append("+ Eşyalı/Mobilyalı: +%6 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_furnished"]
    if is_in_site:
        rapor.append("+ Site içi: +%4 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_in_site"]
    if is_south_facing:
        rapor.append("+ Güney cephe: +%2 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_south_facing"]
    if is_mustakil:
        rapor.append("+ Müstakil: +%4 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_mustakil"]
    if is_roof_floor:
        rapor.append("+ Çatı katı: +%2 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_roof_floor"]
    if is_ground_floor:
        rapor.append("+ Bahçe/Zemin kat: +%2 fiyat artışı")
        toplam_carpan *= feature_multipliers["is_ground_floor"]
    # Bina yaşı artışını rapora ekle
    if bina_yasi_aralik == "0-5 yıl":
        rapor.insert(0, "+ Bina yaşı 0-5 yıl: +%20 fiyat artışı")
    elif bina_yasi_aralik == "5-10 yıl":
        rapor.insert(0, "+ Bina yaşı 5-10 yıl: +%16 fiyat artışı")
    elif bina_yasi_aralik == "10-15 yıl":
        rapor.insert(0, "+ Bina yaşı 10-15 yıl: +%8 fiyat artışı")
    else:
        rapor.insert(0, "+ Bina yaşı 15+ yıl: +%0 fiyat artışı")
    if not rapor:
        st.info("Bu evde ekstra fiyat artırıcı özellik seçilmedi.")
    else:
        for r in rapor:
            st.markdown(f"- {r}")
        toplam_artis = (toplam_carpan - 1.0) * 100
        st.success(f"Toplam ekstra artış: +%{toplam_artis:.1f} fiyat artışı")
    # Paylaş butonu
    st.markdown("---")
    st.markdown("Tahmini fiyatı arkadaşlarınla paylaş! 👇")
    st.code(f"İstanbul {ilce} için tahmini ev fiyatı: {int(fiyat):,} TL")
else:
    st.warning("Tahmini fiyatı görmek için bilgileri doldurup butona basın.")

st.markdown("---")
