# Sarkom Metilasyon Sınıflandırma: PoC Analiz Hattı 🧬

Bu depo, düşük kapsamalı (≤1X) Oxford Nanopore (ONT) sWGS verileri üzerinden sarkom alt tiplerinin metilasyon temelli sınıflandırılması projesi için geliştirilmiş "Kavram Kanıtı" (Proof of Concept - PoC) biyoinformatik analiz hattını (pipeline) içermektedir.

## 📌 Proje Özeti
Klinik veriler (hg38 referanslı) gelmeden önce sistem mimarisini test etmek amacıyla, E. coli Nanopore eğitim veri seti kullanılarak donanımsal ve algoritmik darboğazlar simüle edilmiştir. Proje, ham verinin kalite kontrolünden yapay zeka ile sınıflandırılmasına kadar uçtan uca çalışmaktadır.

## ⚙️ Pipeline Adımları
1. **Pre-Analitik Kalite Kontrol:** `NanoPlot` kullanılarak Q-score ve N50 okuma uzunluğu analizleri.
2. **Hizalama (Alignment):** `minimap2` (-ax map-ont) ve `samtools` kullanılarak dizilerin referans genoma oturtulması ve BAM formatına dönüşümü.
3. **Bölge-Temelli Özellik Mühendisliği:** Python (`pysam`, `pandas`) kullanılarak düşük kapsama kaynaklı gürültüyü azaltmak için genomun 500 bp'lik pencerelere (bins) bölünmesi ve metilasyon frekanslarının toplulaştırılması.
4. **Sınıflandırma (Makine Öğrenimi):** `scikit-learn` üzerinden Random Forest algoritması ile özellik önem (feature importance) çıkarımı ve tahminleme.

## 🛠️ Kullanılan Teknolojiler
* **Bash Scripting / Linux (Ubuntu)**
* **Biyoinformatik Araçlar:** Minimap2, Samtools, NanoPlot
* **Python:** Pysam, Pandas, Scikit-learn, Numpy

## 🚀 Kurulum ve Kullanım
Bu depodaki kodları kendi ortamınızda çalıştırmak için:
```bash
# Depoyu klonlayın
git clone [https://github.com/rabianurhayat/sarkom-metilasyon-poc.git](https://github.com/kullanici_adiniz/sarkom-metilasyon-poc.git)

# Gerekli Python kütüphanelerini kurun
pip install -r requirements.txt
