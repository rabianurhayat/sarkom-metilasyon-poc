import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

print("1. Özellik Matrisi Yükleniyor...")
# Bir önceki adımda ürettiğimiz CSV dosyasını okuyoruz
df = pd.read_csv("metilasyon_ozellik_matrisi.csv")

# PoC Simülasyonu: Modelin öğrenebilmesi için sentetik 'Klinik Sınıf' (Etiket) ekleyelim.
# Normalde bu veri hastaneden gelen klinik eCRF dosyalarından alınır.
df['Hedef_Sinif'] = np.where(df['Ortalama_5mC_Frekansi'] > 0.5, 'Sarkom_Tip_A', 'Sarkom_Tip_B')

# 2. Özellik (X) ve Etiket (y) Ayırımı
# Modele sadece genomik koordinatları, okuma derinliğini ve metilasyon frekansını veriyoruz.
X = df[['Baslangic', 'Bitis', 'Kapsama_Derinligi', 'Ortalama_5mC_Frekansi']]
y = df['Hedef_Sinif']

# 3. Eğitim ve Test Verisi Olarak Bölme (%80 Eğitim, %20 Test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Random Forest Modelinin Kurulması ve Eğitimi
print("\n2. Random Forest Modeli Eğitiliyor (Ağaç tabanlı yöntem)...")
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# 5. Test Verisi Üzerinde Tahmin ve Değerlendirme
y_pred = rf_model.predict(X_test)
dogruluk = accuracy_score(y_test, y_pred)

print("\n--- MODEL DEĞERLENDİRME SONUÇLARI ---")
print(f"Model Doğruluğu (Accuracy): %{dogruluk * 100:.2f}")

# 6. Özellik Önemi (Feature Importance)
# Proje raporundaki "temel katkı veren özellikler (özellik önem sıralaması)" maddesinin karşılığı
onem_dereceleri = pd.DataFrame({
    'Özellik': X.columns,
    'Önem Skoru': rf_model.feature_importances_
}).sort_values(by='Önem Skoru', ascending=False)

print("\nÖzellik Önem Sıralaması (Feature Importance):")
print(onem_dereceleri)
print("\nBiyoinformatik Pipeline Başarıyla Tamamlandı!")
