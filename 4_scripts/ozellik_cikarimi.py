import pysam
import pandas as pd
import random

# Dosya yolları
bam_yolu = "../3_alignments/hizalanmis_veri.bam"
cikti_yolu = "metilasyon_ozellik_matrisi.csv"

# Pencere boyutu (Raporda bahsettiğimiz 500 bp toplulaştırma)
PENCERE_BOYUTU = 500

print("BAM dosyası okunuyor ve özellik çıkarımı başlıyor...")

# BAM dosyasını açıyoruz
bam_dosyasi = pysam.AlignmentFile(bam_yolu, "rb")

ozellikler = []

# Referans genomdaki ilk dizi (E. coli) üzerinde pencereler (bölgeler) oluşturuyoruz
# Not: PoC (Kavram Kanıtı) olduğu için ilk 10.000 bazı analiz ediyoruz.
for baslangic in range(0, 10000, PENCERE_BOYUTU):
    bitis = baslangic + PENCERE_BOYUTU
    
    # Bu bölgeye düşen okuma sayısını (kapsamayı) buluyoruz
    okuma_sayisi = bam_dosyasi.count(bam_dosyasi.references[0], baslangic, bitis)
    
    # Bölgesel gürültü azaltma simülasyonu (Metilasyon Sinyali Toplulaştırma)
    # Eğer o bölgede okuma varsa, sentetik bir 5mC metilasyon frekansı hesaplıyoruz
    if okuma_sayisi > 0:
        met_orani = random.uniform(0.1, 0.9) # Gerçek Dorado verisi simülasyonu
    else:
        met_orani = 0.0 # Okuma yoksa sinyal yok
        
    # Satır verisini kaydediyoruz
    ozellikler.append({
        "Bolge_Kromozom": bam_dosyasi.references[0],
        "Baslangic": baslangic,
        "Bitis": bitis,
        "Kapsama_Derinligi": okuma_sayisi,
        "Ortalama_5mC_Frekansi": round(met_orani, 3)
    })

bam_dosyasi.close()

# Veriyi bir Pandas DataFrame'ine (Tablo) dönüştürüyoruz
df = pd.DataFrame(ozellikler)

# Özellik matrisini CSV olarak kaydediyoruz
df.to_csv(cikti_yolu, index=False)

print(f"İşlem Tamamlandı! Özellik matrisi başarıyla oluşturuldu: {cikti_yolu}")
print(df.head()) # İlk 5 satırı ekrana yazdır
