# Sarcoma Methylation Classification: Proof-of-Concept Workflow 🧬

This repository contains a “Proof of Concept” (PoC) bioinformatics analysis pipeline developed for a project aimed at methylation-based classification of sarcoma subtypes using low-coverage (≤1X) Oxford Nanopore (ONT) sWGS data.

##  Project Summary
To test the system architecture before clinical data (hg38-referenced) became available, hardware and algorithmic bottlenecks were simulated using an E. coli Nanopore training dataset. The project operates end-to-end, from raw data quality control to AI-based classification.

##  Pipeline Steps
1. **Pre-Analytic Quality Control:** Q-score and N50 read length analyses using `NanoPlot`.
2. **Alignment:** Aligning sequences to the reference genome and converting them to BAM format using `minimap2` (-ax map-ont) and `samtools`.
3. **Region-Based Feature Engineering:** Dividing the genome into 500 bp windows (bins) and aggregating methylation frequencies using Python (`pysam`, `pandas`) to reduce noise caused by low coverage.
4. **Classification (Machine Learning):** Feature importance analysis and prediction using the Random Forest algorithm via `scikit-learn`.

##  Technologies Used
* **Bash Scripting / Linux (Ubuntu)**
* **Bioinformatics Tools:** Minimap2, Samtools, NanoPlot
* **Python:** Pysam, Pandas, Scikit-learn, Numpy

##  Installation and Usage
The code in this repository


##  Installation and Usage
To run the code in this repository on your own machine:
```bash
# Clone the repository
git clone [https://github.com/rabianurhayat/sarkom-metilasyon-poc.git](https://github.com/kullanici_adiniz/sarkom-metilasyon-poc.git)

# Install the required Python libraries
pip install -r requirements.txt

