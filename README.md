# 🎓 Student Grades Prediction – Öğrenci Not Tahmini
![Student Grades Prediction](prediction.png)
## 📌 Projenin Amacı

Bu çalışmada öğrencilerin önceki dönem notları, çalışma süreleri,
başarısızlık sayıları ve devamsızlık bilgileri kullanılarak farklı
regresyon algoritmaları ile matematik final notlarının tahmin
edilmesi amaçlanmıştır.

Dokuz farklı makine öğrenmesi algoritması karşılaştırılmış ve
en başarılı model kullanılarak Streamlit tabanlı bir web
uygulaması geliştirilmiştir.

## 📊 Veri Seti

- **Veri Seti:** Student Performance
- **Kaynak:** UCI Machine Learning Repository
- **Ülke:** Portekiz
- **Öğrenci Sayısı:** 395
- **Sütun Sayısı:** 33
- **Bağımsız Değişken Sayısı:** 5
- **Hedef Değişken:** G3
- **Problem Türü:** Regression

### Verilerin Toplandığı Okullar

- Gabriel Pereira (GP)
- Mousinho da Silveira (MS)

### Kullanılan Değişkenler

| Değişken | Açıklama |
|---|---|
| G1 | Birinci dönem notu |
| G2 | İkinci dönem notu |
| studytime | Haftalık çalışma süresi kategorisi |
| failures | Geçmiş başarısızlık sayısı |
| absences | Devamsızlık sayısı |
| G3 | Final notu (Hedef değişken) |

## 🛠️ Kullanılan Teknolojiler

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Pickle
- Streamlit
- Jupyter Notebook

## ⚙️ Yapılan İşlemler

- Veri setinin yüklenmesi
- Keşifsel veri analizi (EDA)
- Eksik ve tekrarlanan verilerin kontrolü
- Veri ön işleme
- Korelasyon analizi ve görselleştirme
- Bağımlı ve bağımsız değişkenlerin belirlenmesi
- Eğitim ve test verilerinin ayrılması
- Regresyon modellerinin eğitilmesi
- Model performanslarının karşılaştırılması
- Eğitilen modellerin kaydedilmesi
- Streamlit web uygulamasının geliştirilmesi

## 📈 Korelasyon Analizi

Final notu (G3) ile en güçlü pozitif korelasyon G2 ve G1
değişkenlerinde görülmüştür.

| Değişken | G3 ile Korelasyon |
|---|---:|
| G2 | 0.905 |
| G1 | 0.801 |
| failures | -0.360 |
| studytime | 0.098 |
| absences | 0.034 |

## 🤖 Makine Öğrenmesi Modelleri

Veri seti %80 eğitim ve %20 test olacak şekilde ayrılmıştır.

- Eğitim verisi: 316
- Test verisi: 79
- Random State: 42

### Model Performans Sonuçları

| Model | R² | RMSE | MAE |
|---|---:|---:|---:|
| **Gradient Boosting** | **0.8579** | **1.7071** | **1.0618** |
| XGBRegressor | 0.8537 | 1.7318 | 1.0882 |
| Decision Tree | 0.8412 | 1.8045 | 1.0949 |
| KNeighborsRegressor | 0.8260 | 1.8887 | 1.2127 |
| Extra Tree | 0.8038 | 2.0055 | 1.2215 |
| ElasticNet | 0.7973 | 2.0387 | 1.2555 |
| Lasso | 0.7966 | 2.0424 | 1.2181 |
| Ridge | 0.7823 | 2.1128 | 1.3392 |
| Linear Regression | 0.7822 | 2.1134 | 1.3394 |

## 🏆 En Başarılı Model

**Gradient Boosting Regressor**

| Performans Metriği | Sonuç |
|---|---:|
| R² Score | 0.8579 |
| RMSE | 1.7071 |
| MAE | 1.0618 |

Gradient Boosting modeli en yüksek R² ve en düşük RMSE
ile MAE değerlerini elde ettiği için web uygulamasında
kullanılmak üzere seçilmiştir.

## 🔍 Kaynak Çalışma ile Karşılaştırma

| Özellik | Kaynak Çalışma | Bu Çalışma |
|---|---|---|
| Model | Linear Regression | Gradient Boosting |
| Bağımsız değişken sayısı | 5 | 5 |
| Denenen model sayısı | 1 | 9 |
| R² Score | 0.8433 | 0.8579 |

Kaynak çalışmada Linear Regression algoritması kullanılırken
bu çalışmada dokuz farklı regresyon algoritması karşılaştırılmıştır.

Veri bölme farklılıkları nedeniyle iki çalışmanın performans
sonuçları doğrudan karşılaştırılamamaktadır.

## 🌐 Streamlit Web Uygulaması

Geliştirilen web uygulaması üç ana bölümden oluşmaktadır.

### 1. Öğrenci Not Tahmini

- Birinci dönem notu
- İkinci dönem notu
- Haftalık çalışma süresi
- Geçmiş başarısızlık sayısı
- Devamsızlık sayısı
- Final notu tahmini
- Dönem notlarının grafiksel karşılaştırılması

### 2. Model Performansı

- Regresyon modellerinin karşılaştırılması
- Performans metriklerinin gösterilmesi
- R² skorlarının görselleştirilmesi

### 3. Proje Hakkında

- Projenin amacı
- Veri seti bilgileri
- Okul bilgileri
- Değişken açıklamaları
- Veri kaynakları

## 📁 Proje Dosyaları

| Dosya | Açıklama |
|---|---|
| 1-StudentGradesPrediction.ipynb | Veri analizi ve model eğitimi |
| app.py | Streamlit web uygulaması |
| requirements.txt | Gerekli kütüphaneler |
| GradientBoostingRegressor.pkl | Web uygulamasında kullanılan model |
| README.md | Proje açıklaması |

## 🚀 Kurulum ve Çalıştırma

### 1. Gerekli kütüphanelerin yüklenmesi

```bash
pip install -r requirements.txt
```

### 2. Streamlit uygulamasının çalıştırılması

```bash
streamlit run app.py
```

### 3. Uygulamanın tarayıcıda açılması

http://localhost:8501

## 📝 Sonuç ve Değerlendirme

Bu çalışmada öğrencilerin akademik performanslarının tahmin
edilmesi amacıyla dokuz farklı regresyon algoritması
karşılaştırılmıştır.

Gradient Boosting Regressor modeli 0.8579 R² skoruyla test
verisindeki final notu değişkenliğinin yaklaşık %85.79'unu
açıklamıştır.

Modelin ortalama mutlak tahmin hatası 20 puan üzerinden
yaklaşık 1.06 puandır.

Elde edilen model Streamlit ile kullanıcıların etkileşimli
olarak tahmin yapabileceği bir web uygulamasına dönüştürülmüştür.

Sonuçlar kullanılan veri setiyle sınırlıdır ve diğer
okullardaki öğrenci başarısını garanti etmemektedir.

## 📚 Kaynaklar

- [290+ Machine Learning Projects with Python – Project 59](https://medium.com/coders-camp/230-machine-learning-projects-with-python-5d0c7abf8265)
- [Student Grades Prediction with Machine Learning](https://amanxai.com/2021/04/16/student-grades-prediction-with-machine-learning/)
- [UCI Student Performance Dataset](https://archive.ics.uci.edu/dataset/320/student+performance)
- [Student Mathematics Dataset – CSV](https://raw.githubusercontent.com/amankharwal/Website-data/master/student-mat.csv)
- [Okul Fotoğrafı Kaynağı](https://www.uf-bacelosaude.pt/territorio/rede-escolar)

---

## 👨‍💻 Author

**Önder Coşkun**

Biologist | Data Science & Artificial Intelligence

Machine Learning • Data Analysis • Artificial Intelligence