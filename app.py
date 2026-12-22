import streamlit as st  # Web arayüzü
import pandas as pd  # Veri işleme
import pickle  # Eğitilmiş modeli yükleme

# Sayfa ayarları
st.set_page_config(
    page_title="Student Performance | AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Modeli yükleme
@st.cache_resource
def load_model():
    with open("GradientBoostingRegressor.pkl", "rb") as file:
        return pickle.load(file)  # Eğitilmiş modeli yükler

model = load_model()  # Modeli kullanıma hazırlar

# Sayfa tasarımı
st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #edf2f7, #f8fafc);
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

h1, h2, h3 {
    color: #122b49 !important;
}

p, label {
    color: #334155;
}

.hero {
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg, #081c35, #163e61);
    border-radius: 22px;
    padding: 38px;
    margin-bottom: 24px;
    box-shadow: 0 12px 30px rgba(15, 39, 68, 0.15);
}

.hero-content {
    position: relative;
    z-index: 2;
    max-width: 65%;
}

.hero-title {
    color: #ffffff;
    font-size: clamp(28px, 4vw, 43px);
    font-weight: 800;
    line-height: 1.2;
    margin: 14px 0;
    letter-spacing: -1px;
}

.hero-subtitle {
    color: #cbd9e9;
    font-size: 16px;
    line-height: 1.7;
}

.hero-label {
    color: #eac57e;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3px;
}




.gold-line {
    width: 70px;
    height: 4px;
    background: #eac57e;
    border-radius: 10px;
    margin: 18px 0;
}

.metric-card {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 22px;
    min-height: 140px;
    box-shadow: 0 4px 12px rgba(15, 39, 68, 0.04);
    margin-bottom: 16px;
}

.metric-label {
    font-size: 13px;
    font-weight: 600;
    color: #64748b;
}

.metric-value {
    font-size: 31px;
    font-weight: 800;
    color: #12395c;
    margin-top: 7px;
}

.metric-detail {
    font-size: 12px;
    color: #64748b;
    margin-top: 5px;
}

.section-title {
    color: #12395c;
    font-size: 23px;
    font-weight: 750;
    margin: 8px 0 15px 0;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border-radius: 18px;
}

[data-testid="stForm"] {
    background: white;
    border: 1px solid #dce5ef;
    border-radius: 20px;
    padding: 25px;
}

[data-testid="stWidgetLabel"] p {
    color: #173554 !important;
    font-weight: 600;
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] > button {
    width: 100%;
    background: linear-gradient(100deg, #12395c, #17658a);
    color: white !important;
    border: none;
    border-radius: 12px;
    min-height: 52px;
    font-size: 17px;
    font-weight: 700;
    transition: 0.3s;
}

div[data-testid="stFormSubmitButton"] button p {
    color: white !important;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #0f766e;
    transform: translateY(-2px);
}

.result-card {
    background: linear-gradient(140deg, #0b2545, #135778);
    border-radius: 20px;
    padding: 28px;
    text-align: center;
    margin-bottom: 18px;
    box-shadow: 0 8px 20px rgba(13, 47, 77, 0.15);
}

.result-title {
    color: #d5e6f4;
    font-size: 15px;
    font-weight: 600;
    letter-spacing: 1px;
}

.result-grade {
    font-weight: 800;
    font-size: 65px;
    color: #ffffff;
    line-height: 1.3;
}

.result-small {
    color: #c9dfef;
    font-size: 18px;
}

.result-status {
    display: inline-block;
    background: rgba(255,255,255,0.13);
    color: #ffffff;
    border-radius: 20px;
    padding: 8px 20px;
    font-weight: 600;
    margin-top: 10px;
}

.info-card {
    background: #ffffff;
    border: 1px solid #dce5ef;
    border-radius: 18px;
    padding: 24px;
    margin-bottom: 16px;
    color: #334155;
    line-height: 1.8;
}

.school-card {
    background: white;
    border-radius: 16px;
    border-left: 5px solid #d5a64c;
    padding: 20px;
    margin-bottom: 15px;
    color: #334155;
}

.school-name {
    font-size: 19px;
    font-weight: 700;
    color: #12395c;
}

.bar-track {
    height: 17px;
    background: #e8eef5;
    border-radius: 12px;
    overflow: hidden;
    margin: 8px 0 18px 0;
}

.bar-fill {
    height: 100%;
    border-radius: 12px;
}

.footer {
    text-align: center;
    color: #64748b;
    font-size: 13px;
    padding: 24px;
    margin-top: 25px;
    border-top: 1px solid #dce5ef;
}

@media (max-width: 700px) {
    .hero {
        padding: 24px;
    
    }

    .hero-content {
        max-width: 100%;
    }

    
}

</style>
""", unsafe_allow_html=True)

# Gerçek okul fotoğraflı üst başlık
st.html("""
<div class="hero" style="
background:
linear-gradient(90deg,
rgba(6,24,48,0.98) 0%,
rgba(10,36,65,0.92) 35%,
rgba(10,36,65,0.55) 65%,
rgba(10,36,65,0.15) 100%),
url('https://www.uf-bacelosaude.pt/images/redeescolar/esgabrielpereira.jpg');
background-color: #0b2545;
background-size: cover;
background-position: center;
min-height: 300px;
display: flex;
align-items: center;
">

<div class="hero-content">

<div style="font-size:48px;">
🎓
</div>

<div class="hero-label">
EDUCATION • DATA SCIENCE • PORTUGAL
</div>

<div class="hero-title">
Öğrenci Başarı Tahmini
</div>

<div class="hero-subtitle">
Student Grades Prediction
</div>

<div class="gold-line"></div>

<div class="hero-subtitle">
Makine öğrenmesi ile öğrenci performans analizi
ve matematik final notu tahmini.
</div>

<div style="
color:#eac57e;
font-size:13px;
margin-top:20px;
letter-spacing:1px;
">
📍 Escola Secundária Gabriel Pereira · Évora, Portugal
</div>

</div>
</div>
""")

# Model performans kartları
col1, col2, col3, col4 = st.columns(4)

def metric_card(title, value, detail):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{title}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-detail">{detail}</div>
    </div>
    """, unsafe_allow_html=True)

with col1:
    metric_card("Öğrenci Sayısı", "395", "Matematik veri seti")

with col2:
    metric_card("R² Skoru", "0.8579", "Açıklanan varyans oranı")

with col3:
    metric_card("RMSE", "1.7071", "Kök ortalama kare hata")

with col4:
    metric_card("MAE", "1.0618", "Ortalama mutlak hata")

# Uygulama sekmeleri
tab1, tab2, tab3 = st.tabs([
    "🎓 Not Tahmini",
    "📊 Model Performansı",
    "🏫 Proje Hakkında"
])

# Birinci sekme
with tab1:

    left, right = st.columns([1, 1], gap="large")

    with left:

        st.markdown("""
        <div class="section-title">Öğrenci Bilgileri</div>
        """, unsafe_allow_html=True)

        with st.form("student_form"):

            g1 = st.slider(
                "Birinci dönem notu (G1)", 0, 20, 12
            )  # İlk dönem notu

            g2 = st.slider(
                "İkinci dönem notu (G2)", 0, 20, 14
            )  # İkinci dönem notu

            study_options = {
                "2 saatten az": 1,
                "2 – 5 saat": 2,
                "5 – 10 saat": 3,
                "10 saatten fazla": 4
            }  # Veri setindeki çalışma süresi kategorileri

            study = st.selectbox(
                "Haftalık çalışma süresi",
                list(study_options.keys()),
                index=1
            )  # Çalışma süresini seçer

            studytime = study_options[study]  # Sayısal değere dönüştürür

            failures = st.number_input(
                "Geçmiş başarısızlık sayısı",
                min_value=0,
                max_value=3,
                value=0
            )  # Başarısızlık sayısı

            absences = st.number_input(
                "Devamsızlık sayısı",
                min_value=0,
                max_value=93,
                value=3
            )  # Devamsızlık sayısı

            submit = st.form_submit_button(
                "Final Notunu Tahmin Et",
                width="stretch"
            )  # Tahmin butonu

        if submit:

            x = pd.DataFrame(
                [[g1, g2, studytime, failures, absences]],
                columns=["G1", "G2", "studytime", "failures", "absences"]
            )  # Modelin beklediği veri formatı

            pred = float(model.predict(x)[0])  # Final notunu tahmin eder

            st.session_state["prediction"] = pred  # Tahmini saklar
            st.session_state["g1"] = g1  # İlk notu saklar
            st.session_state["g2"] = g2  # İkinci notu saklar

    with right:

        st.markdown("""
        <div class="section-title">Tahmin Sonucu</div>
        """, unsafe_allow_html=True)

        if "prediction" in st.session_state:

            pred = st.session_state["prediction"]  # Tahmini getirir
            first = st.session_state["g1"]  # İlk notu getirir
            second = st.session_state["g2"]  # İkinci notu getirir

            if pred >= 16:
                status = "Çok iyi"
            elif pred >= 14:
                status = "İyi"
            elif pred >= 10:
                status = "Orta"
            else:
                status = "Geliştirilebilir"

            st.markdown(f"""
            <div class="result-card">
                <div class="result-title">TAHMİNİ FİNAL NOTU</div>
                <div class="result-grade">{pred:.2f}
                    <span class="result-small">/ 20</span>
                </div>
                <div class="result-status">{status}</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("#### Dönem Notları Karşılaştırması")

            grades = [
                ("Birinci dönem", first, "#7895b2"),
                ("İkinci dönem", second, "#28648b"),
                ("Tahmini final", pred, "#0f9d82")
            ]  # Grafik verileri

            for name, grade, color in grades:

                width = max(0, min(100, grade * 5))  # Grafik genişliği

                st.markdown(f"""
                <div style="display:flex;justify-content:space-between;
                            color:#173554;font-size:14px;">
                    <span>{name}</span>
                    <b>{grade:.2f}</b>
                </div>
                <div class="bar-track">
                    <div class="bar-fill"
                         style="width:{width}%;background:{color};">
                    </div>
                </div>
                """, unsafe_allow_html=True)

            difference = pred - second  # İkinci dönem ile fark

            st.info(
                f"İkinci dönem notuna göre tahmini değişim: "
                f"{difference:+.2f} puan"
            )

            if pred < 0 or pred > 20:
                st.warning("Model tahmini geçerli not aralığının dışında.")

            st.caption(
                "Bu sonuç istatistiksel bir tahmindir. "
                "Kesin başarı veya başarısızlık kararı değildir."
            )

        else:

            st.markdown("""
            <div class="info-card">
                <div style="text-align:center;font-size:65px;">
                    🎓
                </div>
                <h3 style="text-align:center;">Akademik Performans</h3>
                <p style="text-align:center;">
                    Öğrenci bilgilerini doldurarak tahmini final
                    notunu ve dönemler arasındaki değişimi
                    görüntüleyebilirsiniz.
                </p>
                <hr>
                <b>Kullanılan model</b><br>
                Gradient Boosting Regressor
                <br><br>
                <b>Not aralığı</b><br>
                0 – 20
                <br><br>
                <b>Bağımsız değişken sayısı</b><br>
                5
            </div>
            """, unsafe_allow_html=True)

# İkinci sekme
with tab2:

    st.markdown("""
    <div class="section-title">Regresyon Modellerinin Karşılaştırılması</div>
    """, unsafe_allow_html=True)

    results = pd.DataFrame({
        "Model": [
            "Gradient Boosting",
            "XGBRegressor",
            "Decision Tree",
            "KNeighborsRegressor",
            "Extra Tree",
            "ElasticNet",
            "Lasso",
            "Ridge",
            "Linear Regression"
        ],
        "R²": [
            0.857879, 0.853735, 0.841194,
            0.826039, 0.803846, 0.797307,
            0.796559, 0.782292, 0.782175
        ],
        "RMSE": [
            1.707100, 1.731810, 1.804530,
            1.888674, 2.005530, 2.038683,
            2.042442, 2.112846, 2.113410
        ],
        "MAE": [
            1.061825, 1.088195, 1.094937,
            1.212658, 1.221519, 1.255544,
            1.218077, 1.339159, 1.339416
        ]
    })  # Notebook'taki model sonuçları

    st.dataframe(
        results,
        hide_index=True,
        width="stretch"
    )  # Sonuçları tablo olarak gösterir

    st.markdown("#### Model R² Skorları")

    st.bar_chart(
        results.set_index("Model")["R²"],
        color="#17658a",
        height=350
    )  # Modellerin R² karşılaştırması

    st.success(
        "Gradient Boosting modeli en yüksek R² ve en düşük "
        "RMSE ile MAE değerlerini elde etmiştir."
    )

    st.markdown("#### Model değerlendirme kriterleri")

    st.markdown("""
    - **R²:** Modelin hedef değişkendeki varyansı açıklama oranı.
    - **RMSE:** Büyük tahmin hatalarına daha fazla ağırlık verir.
    - **MAE:** Tahminlerin gerçek notlardan ortalama mutlak sapması.
    """)

    st.caption("Performans değerleri proje notebook'undaki test sonuçlarıdır.")

# Üçüncü sekme
with tab3:

    st.markdown("""
    <div class="section-title">Proje Hakkında</div>

    <div class="info-card">
        Bu projede Portekiz'deki iki ortaöğretim kurumundan
        elde edilen öğrenci verileri kullanılarak matematik
        final notlarının tahmin edilmesi amaçlanmıştır.
        <br><br>
        Dokuz farklı regresyon algoritması karşılaştırılmış
        ve test sonuçlarına göre Gradient Boosting Regressor
        modeli seçilmiştir.
    </div>
    """, unsafe_allow_html=True)

    school1, school2 = st.columns(2)

    with school1:

        st.markdown("""
        <div class="school-card">
            <div style="font-size:34px;">🏫</div>
            <div class="school-name">Gabriel Pereira</div>
            Escola Secundária<br>
            Portekiz<br>
            <b>Okul kodu: GP</b>
        </div>
        """, unsafe_allow_html=True)

    with school2:

        st.markdown("""
        <div class="school-card">
            <div style="font-size:34px;">🏫</div>
            <div class="school-name">Mousinho da Silveira</div>
            Escola Secundária<br>
            Portekiz<br>
            <b>Okul kodu: MS</b>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("#### Veri Seti Özellikleri")

    features = pd.DataFrame({
        "Değişken": [
            "G1", "G2", "studytime",
            "failures", "absences", "G3"
        ],
        "Açıklama": [
            "Birinci dönem notu",
            "İkinci dönem notu",
            "Haftalık çalışma süresi kategorisi",
            "Geçmiş başarısızlık sayısı",
            "Devamsızlık sayısı",
            "Final notu"
        ]
    })  # Değişken açıklamaları

    st.dataframe(
        features,
        hide_index=True,
        width="stretch"
    )

    st.markdown("#### Veri Kaynakları")

    st.markdown(
        "[UCI Machine Learning Repository – Student Performance]"
        "(https://archive.ics.uci.edu/dataset/320/student+performance)"
    )

    st.markdown(
        "[Student Grades Prediction – Aman Kharwal]"
        "(https://amanxai.com/2021/04/16/student-grades-prediction-with-machine-learning/)"
    )

    st.markdown("[Okul Fotoğrafı Kaynağı](https://www.uf-bacelosaude.pt/territorio/rede-escolar)")  # Fotoğraf kaynağı

# Alt bilgi
st.markdown("""
<div class="footer">
    <b>Önder Coşkun</b><br>
    Biology • Data Science<br>
    Student Grades Prediction | Machine Learning Project
</div>
""", unsafe_allow_html=True)