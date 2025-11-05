# 📊 Sistem Analisis Data Multi-Dataset dengan Laporan HTML

## 🎯 Overview
Sistem analisis data komprehensif yang mendukung multiple dataset dengan kemampuan:
1. **Deteksi dan Pembersihan Karakter Khusus** - Otomatis mendeteksi dan membersihkan encoding issues
2. **Analisis Console** - Output langsung di terminal/command prompt  
3. **Laporan HTML Interaktif** - Laporan lengkap dengan grafik embedded dan insight
4. **Visualisasi Multi-Format** - Grafik matplotlib yang tersimpan dan terintegrasi dalam HTML

### Dataset yang Didukung:
- **Titanic Dataset** - Analisis survival rate dan faktor-faktor keselamatan
- **Province Indonesia Dataset** - Analisis demografi dan populasi provinsi

## 📁 Struktur File

```
Data Analis/
├── main.py                                # Script analisis utama (legacy)
├── analysis_titanic.py                   # Analisis dataset Titanic lengkap
├── analysis_province.py                  # Analisis dataset Provinsi Indonesia
├── html_report_analysis_titanic.py       # HTML report generator untuk Titanic
├── html_report_analysis_province.py      # HTML report generator untuk Provinsi
├── detect_and_clean_special_chars.py     # Utility untuk cleaning karakter khusus
├── titanic.csv                           # Dataset Titanic asli
├── province.csv                          # Dataset Provinsi Indonesia asli
├── province_cleaned.csv                  # Dataset Provinsi yang sudah dibersihkan
├── .venv/                                # Virtual environment
└── output/
    ├── titanic/
    │   ├── titanic_analysis_report.html         # Laporan HTML Titanic
    │   ├── gender_survival.png                  # Chart survival by gender
    │   ├── class_survival.png                   # Chart survival by class
    │   ├── age_distribution.png                 # Chart distribusi umur
    │   ├── fare_boxplot.png                     # Chart distribusi fare
    │   └── correlation_heatmap.png              # Heatmap korelasi
    └── province/
        ├── province_analysis_report.html        # Laporan HTML Provinsi
        ├── top_5_pulau_terpadat.png             # Chart pulau terpadat
        ├── distribusi_provinsi_per_pulau.png    # Chart distribusi provinsi
        ├── top_5_provinsi_terpadat.png          # Chart provinsi terpadat
        ├── populasi_per_pulau.png               # Chart populasi per pulau
        └── correlation_heatmap.png              # Heatmap korelasi
```

## 🚀 Cara Menggunakan

### Metode 1: Analisis Dataset Titanic (Direkomendasikan)

```bash
# Aktivasi virtual environment (jika ada)
source .venv/Scripts/activate  # Windows
# atau
source .venv/bin/activate      # Mac/Linux

# Jalankan analisis Titanic lengkap
python analysis_titanic.py
```

**Output yang dihasilkan:**
- ✅ Analisis survival rate lengkap di console
- ✅ 5 visualisasi matplotlib (popup windows)
- ✅ Charts tersimpan di `output/titanic/`
- ✅ Laporan HTML interaktif (`output/titanic/titanic_analysis_report.html`)
- ✅ Otomatis membuka laporan di browser

### Metode 2: Analisis Dataset Provinsi Indonesia

```bash
# Jalankan analisis Provinsi dengan auto-cleaning
python analysis_province.py
```

**Output yang dihasilkan:**
- ✅ Deteksi dan pembersihan karakter khusus otomatis
- ✅ Analisis demografi dan populasi lengkap di console
- ✅ 5 visualisasi matplotlib (popup windows)
- ✅ Charts tersimpan di `output/province/`
- ✅ Laporan HTML interaktif (`output/province/province_analysis_report.html`)
- ✅ Otomatis membuka laporan di browser
- ✅ File cleaned tersimpan sebagai `province_cleaned.csv`

### Metode 3: Script Legacy (Titanic saja)

```bash
# Script lama untuk kompatibilitas
python main.py
```

## 📊 Fitur Laporan HTML

### 🚢 **Laporan Titanic Analysis**

#### 1. **Key Metrics Dashboard**
- Total penumpang
- Jumlah yang selamat  
- Tingkat keselamatan keseluruhan
- Tingkat keselamatan wanita

#### 2. **Visualisasi Embedded**
- **Bar Chart**: Survival rate berdasarkan gender
- **Bar Chart**: Survival rate berdasarkan kelas
- **Histogram**: Distribusi umur dengan status keselamatan
- **Box Plot**: Distribusi harga tiket berdasarkan survival
- **Heatmap**: Korelasi antar variabel numerik

#### 3. **Insight Analisis**
- Disparitas gender yang ekstrem (74.2% vs 18.9%)
- Privilege kelas sosial (First Class: 63.0% survival)
- Faktor usia dalam keselamatan
- Protokol "women and children first"

### 🗺️ **Laporan Province Analysis**

#### 1. **Key Metrics Dashboard**
- Total provinsi di Indonesia
- Total populasi nasional
- Rata-rata populasi per provinsi
- Total pulau utama

#### 2. **Visualisasi Embedded**
- **Pie Chart**: 5 pulau dengan populasi terpadat
- **Bar Chart**: Distribusi jumlah provinsi per pulau
- **Bar Chart**: Top 5 provinsi terpadat per km²
- **Bar Chart**: Total populasi per pulau
- **Heatmap**: Korelasi variabel numerik (populasi, confirmed, deceased)

#### 3. **Insight Analisis**
- Konsentrasi populasi di Pulau Jawa
- Disparitas kepadatan antar pulau
- Distribusi administratif provinsi
- Pola demografi regional

### 🎨 **Fitur Umum Kedua Laporan**
- **Responsive Design**: Mobile-friendly dengan Bootstrap
- **Professional Styling**: Gradient backgrounds dan modern UI
- **Auto-embedded Charts**: Grafik terintegrasi langsung dalam HTML
- **Indonesian Language**: Fully localized dalam Bahasa Indonesia
- **Font Awesome Icons**: Icons profesional untuk setiap section
- **Print-friendly**: Layout yang optimal untuk printing

## 🔧 Fitur Auto-Cleaning Karakter Khusus

### **Deteksi Otomatis**
- Sistem otomatis mendeteksi encoding issues dalam CSV
- Mencoba multiple encoding: `utf-8`, `latin-1`, `cp1252`, `iso-8859-1`, `utf-8-sig`
- Melaporkan posisi baris dan kolom yang bermasalah

### **Pembersihan Otomatis** 
- Karakter khusus yang dibersihkan: `\xa0`, `©`, `™`, `□`
- Menyimpan file hasil cleaning dengan suffix `_cleaned.csv`
- Memberikan ringkasan lengkap proses cleaning

### **File Management Cerdas**
- Jika file sudah bersih: langsung menggunakan file asli
- Jika ada karakter khusus: otomatis membuat dan menggunakan file cleaned
- Validasi file sebelum melanjutkan analisis

## 📈 Insight Utama yang Ditemukan

### 🚢 **Titanic Dataset Insights**

#### 1. **Gender Factor**
- Wanita: **74.2%** survival rate
- Pria: **18.9%** survival rate
- **Rasio 4:1** - menunjukkan protokol "women and children first"

#### 2. **Social Class Impact** 
- Kelas 1: **63.0%** survival rate
- Kelas 2: **47.3%** survival rate
- Kelas 3: **24.2%** survival rate
- Menunjukkan **ketimpangan akses** fasilitas keselamatan

#### 3. **Age Groups**
- Anak-anak (<15 tahun): **57.7%** survival rate
- Dewasa (15-59 tahun): **36.9%** survival rate
- Lansia (≥60 tahun): **26.9%** survival rate

### 🗺️ **Province Indonesia Dataset Insights**

#### 1. **Distribusi Populasi**
- **Jawa**: Pulau terpadat dengan 143+ juta penduduk 
- **Jawa Barat**: Provinsi terpadat dengan 46+ juta penduduk
- **DKI Jakarta**: Kepadatan tertinggi 15,353 jiwa/km²
- **Papua Barat**: Kepadatan terendah 2 jiwa/km²

#### 2. **Sebaran Administratif**
- **34 provinsi** tersebar di **7 pulau utama**
- **Sumatra**: 10 provinsi (terbanyak)
- **Jawa**: 6 provinsi dengan populasi tertinggi
- Rata-rata populasi: **7.4 juta** jiwa per provinsi

#### 3. **Pola Regional**
- Konsentrasi penduduk di **Jawa-Sumatra** 
- Disparitas kepadatan hingga **7,600x** lipat
- Potensi pengembangan wilayah timur Indonesia

## 🔧 Dependencies & Setup

### **Required Libraries**
```bash
pip install pandas matplotlib seaborn
```

### **Virtual Environment Setup (Recommended)**
```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
source .venv/Scripts/activate  # Windows
source .venv/bin/activate      # Mac/Linux

# Install packages
pip install pandas matplotlib seaborn

# Deactivate when done
deactivate
```

### **File Requirements**
- `titanic.csv` - Dataset Titanic (included)
- `province.csv` - Dataset Provinsi Indonesia (included)
- Auto-generated: `province_cleaned.csv` (jika ada karakter khusus)

## 🌐 Membuka Laporan HTML

### **Otomatis**
- Script akan otomatis membuka laporan di browser default setelah selesai
- Tersedia untuk kedua analisis (Titanic dan Province)

### **Manual**
```bash
# Untuk Titanic
start output/titanic/titanic_analysis_report.html       # Windows
open output/titanic/titanic_analysis_report.html        # Mac
xdg-open output/titanic/titanic_analysis_report.html    # Linux

# Untuk Province  
start output/province/province_analysis_report.html     # Windows
open output/province/province_analysis_report.html      # Mac
xdg-open output/province/province_analysis_report.html  # Linux
```

### **Via File Explorer**
1. Buka folder `output/titanic/` atau `output/province/`
2. Double-click file HTML yang diinginkan
3. Laporan akan terbuka di browser default

## 📱 Kompatibilitas & Platform

### **Browser Support**
- ✅ Google Chrome (Recommended)
- ✅ Mozilla Firefox
- ✅ Microsoft Edge  
- ✅ Safari
- ✅ Mobile browsers (responsive design)

### **Operating System**
- ✅ Windows 10/11 
- ✅ macOS
- ✅ Linux (Ubuntu, CentOS, dll)

### **Python Version**
- ✅ Python 3.7+
- ✅ Python 3.8+ (Recommended)
- ✅ Python 3.9+
- ✅ Python 3.10+

## 🎯 Customization & Advanced Usage

### **Mengubah Output Location**
```python
# Dalam analysis_titanic.py
report_path = generate_html_report(df, "custom/path/titanic_report.html")

# Dalam analysis_province.py  
report_path = generate_html_report(df, "custom/path/province_report.html")
```

### **Menambah Chart Baru**
1. Tambahkan visualisasi matplotlib di file analisis utama
2. Simpan chart dengan `plt.savefig("output/dataset/chart_name.png")`
3. Edit fungsi `generate_html_report()` di file HTML report
4. Tambahkan chart path ke dictionary `charts`

### **Custom Styling**
Edit section `<style>` dalam file `html_report_analysis_*.py`:
```python
# Contoh: Mengubah warna tema
.metric-card {
    background: linear-gradient(135deg, #your_color 0%, #your_color2 100%);
}
```

### **Menambah Dataset Baru**
1. Buat file `analysis_newdataset.py`
2. Buat file `html_report_analysis_newdataset.py` 
3. Gunakan template dari file yang sudah ada
4. Sesuaikan metrics dan insights dengan data baru

## 🔍 Troubleshooting

### **Jika Script Tidak Berjalan**
```bash
# Cek apakah virtual environment aktif
source .venv/Scripts/activate  # Windows

# Install dependencies yang missing
pip install pandas matplotlib seaborn

# Cek versi Python
python --version  # Minimal 3.7+
```

### **Jika File CSV Tidak Ditemukan**  
```bash
# Pastikan file ada di directory yang benar
ls *.csv                    # Linux/Mac
dir *.csv                   # Windows

# File yang dibutuhkan:
# - titanic.csv
# - province.csv
```

### **Jika Laporan HTML Tidak Terbuka Otomatis**
```bash
# Buka manual dari terminal
start output/titanic/titanic_analysis_report.html       # Windows
open output/titanic/titanic_analysis_report.html        # Mac
```

### **Jika Ada Error Encoding**
- Sistem akan otomatis mencoba multiple encoding
- File cleaned akan dibuat jika perlu
- Cek console output untuk status cleaning

### **Jika Charts Tidak Muncul di HTML**
- Pastikan folder `output/` dan sub-folder dibuat
- Cek apakah file PNG chart tersimpan dengan benar
- Restart browser jika perlu

### **Memory Issues (Dataset Besar)**
```python
# Dalam script analisis, tambahkan:
import gc
gc.collect()  # Setelah operasi berat
```

## � Quick Start Guide

### **Untuk Pengguna Pemula**
```bash
# 1. Aktivasi environment 
source .venv/Scripts/activate  # Windows

# 2. Install dependencies
pip install pandas matplotlib seaborn

# 3. Jalankan analisis Titanic
python analysis_titanic.py

# 4. Jalankan analisis Provinsi
python analysis_province.py
```

### **Untuk Development**
```bash
# Clone/download project
# Setup virtual environment
python -m venv .venv
source .venv/Scripts/activate

# Install dev dependencies
pip install pandas matplotlib seaborn jupyter

# Run analysis
python analysis_titanic.py
python analysis_province.py
```

## 📞 Support & Documentation

### **File Dokumentasi**
- `README.md` - Panduan lengkap (file ini)
- Console output - Dokumentasi real-time saat running
- HTML reports - Self-documenting dengan insights

### **Troubleshooting Checklist**
1. ✅ Python 3.7+ installed
2. ✅ Virtual environment activated
3. ✅ Dependencies installed (`pandas`, `matplotlib`, `seaborn`)
4. ✅ CSV files available (`titanic.csv`, `province.csv`)
5. ✅ Write permission untuk folder `output/`

### **Output Files Generated**
- **Console logs** - Real-time analysis output
- **PNG charts** - Individual visualizations  
- **HTML reports** - Comprehensive interactive reports
- **Cleaned CSV** - Auto-cleaned data files (if needed)

---

## 🎉 Summary

**Sistem analisis data komprehensif dengan kemampuan:**
- ✅ **Multi-dataset support** (Titanic & Province Indonesia)
- ✅ **Auto-cleaning** karakter khusus dan encoding issues
- ✅ **Rich visualizations** dengan matplotlib & seaborn
- ✅ **Professional HTML reports** dengan embedded charts
- ✅ **Bahasa Indonesia** - Fully localized
- ✅ **Mobile-responsive** - Works on all devices
- ✅ **Auto-browser opening** - Seamless user experience

**🚀 Ready to analyze your data with professional-grade insights and beautiful reports!**