#============================================
#Data Analysis Template (Case: Province Dataset)
#Author: Yulius (Data Analytics)
#============================================

#==================================================
#1. Import Library dan Setup Environment
#==================================================

import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns
import re

sns.set(style="whitegrid", palette="muted") 
plt.rcParams['figure.figsize'] = [8, 5]

#==================================================
#2. Proses deteksi dan cleaning karakter khusus
#==================================================

from detect_and_clean_special_chars import detect_and_clean, get_cleaning_summary, validate_file_exists

print("=" * 60)
print("🔍 TAHAP 1: DETEKSI DAN CLEANING KARAKTER KHUSUS")
print("=" * 60)

cleaning_result = detect_and_clean("province.csv")

# Tampilkan ringkasan hasil cleaning
get_cleaning_summary(cleaning_result)

# Tentukan file yang akan digunakan berdasarkan hasil cleaning
data_file = cleaning_result['file_to_use']

# Validasi file sebelum melanjutkan analisis
if not validate_file_exists(data_file):
    print("❌ Analisis dihentikan karena file tidak valid.")
    exit()

print("\n" + "=" * 60)
print("📊 TAHAP 2: MEMUAT DATA UNTUK ANALISIS")
print("=" * 60)

if cleaning_result['has_special_chars']:
    print(f"⚠️  Karakter khusus ditemukan pada file asli")
    print(f"✅ Menggunakan file yang sudah dibersihkan: {data_file}")
else:
    print(f"✅ File asli bersih, menggunakan: {data_file}")

# Membaca data dari file yang tepat
encodings_to_try = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1', 'utf-8-sig']
df = None
successful_encoding = None

for encoding in encodings_to_try:
    try:
        df = pd.read_csv(data_file, encoding=encoding)
        successful_encoding = encoding
        print(f"📈 Data berhasil dimuat dari: {data_file} (encoding: {encoding})")
        print(f"📏 Dimensi data: {df.shape[0]} baris, {df.shape[1]} kolom")
        break
    except Exception as e:
        continue

if df is None:
    print(f"❌ Error: Tidak dapat membaca data dari {data_file} dengan encoding yang tersedia")
    exit()

# Tampilkan informasi tambahan tentang proses cleaning
if cleaning_result['has_special_chars']:
    print(f"🔄 File asli: {cleaning_result['original_file']}")
    print(f"🧹 File bersih: {cleaning_result['cleaned_file']}")
    print("💡 Analisis menggunakan data yang sudah dibersihkan dari karakter khusus")

#==================================================
#3. EKSPLORASI DATA AWAL
#==================================================
print("\n" + "=" * 60)
print("📋 TAHAP 3: EKSPLORASI DATA AWAL")
print("=" * 60)

# Tampilkan info dasar dataset
print("🔍 Info Dataset:")
print(df.info())

print("\n📊 Lima baris pertama:")
print(df.head())

print("\n📈 Statistik deskriptif:")
print(df.describe(include='all'))

#==================================================
#4. Evaluasi Kualitas Data
#==================================================
print("\n--- Missing Value ---") 
print(df.isnull().sum())
print("\n--- Data Duplikat ---") 
print(df.duplicated().sum())

#==================================================
#5. Data Cleaning bisa ditambahkan syntax lagi jika diperlukan
#================================================== 
df.drop(columns=['iso_code', 'released', 'longitude','latitude'], inplace=True)
print("\n📊 Lima baris pertama:")
print(df.head())

#==================================================
#6. Menentukan Variabel Target dan Prediktor
#==================================================
#6.1 Analisa Per Pulau
#==================================================
print("\n" + "=" * 60)
print("🏝️ TAHAP 4: ANALISIS PER PULAU")
print("=" * 60)

#==================================================
#6.1 Analisa distribusi provinsi per pulau
#==================================================
island_count = df['island'].value_counts()
print("📊 Distribusi Provinsi per Pulau:")
for island, count in island_count.items():
    print(f"   {island}: {count} provinsi")

print("\n--- Hapus data Unknown ---")
# Deteksi baris yang mengandung 'unknown' di salah satu kolom
mask = df.apply(lambda row: 'Unknown' in row.values, axis=1)
# Hapus baris tersebut
df = df[~mask]    
island_count = df['island'].value_counts()
print("\n📊 Print Ulang Distribusi Provinsi per Pulau:")
for island, count in island_count.items():
    print(f"   {island}: {count} provinsi")

#==================================================
#6.2 Analisa Populasi
#==================================================
print("\n" + "=" * 60)
print("👥 TAHAP 5: ANALISIS POPULASI")
print("=" * 60)

populasi_per_pulau = df.groupby('island')['population'].sum()
populasi_per_pulau_perkmpersegi = df.groupby('island')['population_kmsquare'].sum()
print(f"🏆 Provinsi dengan populasi tertinggi: {df.loc[df['population'].idxmax(), 'province_name']} ({df['population'].max():,})")
print(f"🏆 Provinsi dengan populasi terendah: {df.loc[df['population'].idxmin(), 'province_name']} ({df['population'].min():,})")
print(f"🏆 Provinsi dengan populasi tertinggi per km persegi: {df.loc[df['population_kmsquare'].idxmax(), 'province_name']} ({df['population_kmsquare'].max():,})")
print(f"🏆 Provinsi dengan populasi terendah per km persegi: {df.loc[df['population_kmsquare'].idxmin(), 'province_name']} ({df['population_kmsquare'].min():,})")
print(f"🌍 Pulau dengan populasi tertinggi: {populasi_per_pulau.idxmax()} ({populasi_per_pulau.max():,})")
print(f"🌍 Pulau dengan populasi terendah: {populasi_per_pulau.idxmin()} ({populasi_per_pulau.min():,})")
print(f"🌍 Pulau dengan populasi tertinggi per km persegi: {populasi_per_pulau_perkmpersegi.idxmax()} ({populasi_per_pulau_perkmpersegi.max():,})")
print(f"🌍 Pulau dengan populasi terendah per km persegi: {populasi_per_pulau_perkmpersegi.idxmin()} ({populasi_per_pulau_perkmpersegi.min():,})")
print(f"📊 Rata-rata populasi: {df['population'].mean():,.0f}")

## Top 5 pulau dengan populasi tertinggi
print("\n🏆 Top 5 Pulau Terpadat per Km persegi:")
top_population_island = populasi_per_pulau_perkmpersegi.nlargest(5)
for island, populasi_per_pulau_perkmpersegi in top_population_island.items():
    print(f"   {island}: {populasi_per_pulau_perkmpersegi:,}")

## Top 5 provinsi dengan populasi tertinggi
print("\n🏆 Top 5 Provinsi Populasi Tertinggi:")
top_population_province = df.nlargest(5, 'population')[['province_name', 'island', 'population']]
for idx, row in top_population_province.iterrows():
    print(f"   {row['province_name']} ({row['island']}): {row['population']:,}")




#==================================================
#7. Analisa Selesai
#==================================================
print("\n" + "=" * 60)
print("✅ ANALISIS SELESAI")
print("=" * 60)

if cleaning_result['has_special_chars']:
    print("🎯 RINGKASAN:")
    print(f"   ✅ Berhasil mendeteksi dan membersihkan karakter khusus")
    print(f"   📁 File asli: {cleaning_result['original_file']}")
    print(f"   🧹 File bersih: {cleaning_result['cleaned_file']}")
    print(f"   📊 Analisis menggunakan: {cleaning_result['file_to_use']}")
else:
    print("🎯 RINGKASAN:")
    print(f"   ✅ File asli sudah bersih, tidak perlu cleaning")
    print(f"   📊 Analisis menggunakan: {cleaning_result['file_to_use']}")

print("\n🚀 Proses analisis provinsi selesai dengan sukses!")

#==================================================
#8. Visualisasi Data dan Simpan Grafik
#==================================================
import os

# Pastikan folder output ada
os.makedirs("output/province", exist_ok=True)

## 1. 5 Pulau dengan Populasi Tertinggi (Pie Chart)
plt.figure(figsize=(8, 8))
plt.pie(top_population_island.values, labels=top_population_island.index, autopct='%1.1f%%', startangle=90)
plt.title("5 Pulau dengan Populasi Terpadat") 
plt.tight_layout()
plt.savefig("output/province/top_5_pulau_terpadat.png", dpi=300, bbox_inches='tight')
plt.show()

## 2. Distribusi Provinsi per Pulau (Bar Chart)
plt.figure(figsize=(10, 6))
island_count = df['island'].value_counts()
sns.barplot(x=island_count.index, y=island_count.values)
plt.title("Distribusi Jumlah Provinsi per Pulau") 
plt.xlabel("Pulau")
plt.ylabel("Jumlah Provinsi")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/province/distribusi_provinsi_per_pulau.png", dpi=300, bbox_inches='tight')
plt.show()

## 3. Top 5 Provinsi Terpadat per KM Persegi (Bar Chart)
plt.figure(figsize=(12, 8))
top_5_provinces = df.nlargest(5, 'population_kmsquare')
ax = sns.barplot(data=top_5_provinces, x='population_kmsquare', y='province_name')
plt.title("Top 5 Provinsi Terpadat per KM Persegi") 
plt.xlabel("Populasi per KM Persegi")
plt.ylabel("Provinsi")
# Add text annotations with proper positioning
for i, v in enumerate(top_5_provinces['population_kmsquare']):
    plt.text(v * 1.02, i, f'{v:,.0f}', va='center', ha='left')
# Set x-axis limit to prevent excessive extension
plt.xlim(0, max(top_5_provinces['population_kmsquare']) * 1.15)
plt.tight_layout()
plt.savefig("output/province/top_5_provinsi_terpadat.png", dpi=300, bbox_inches='tight')
plt.show()

## 4. Populasi per Pulau (Bar Chart)
plt.figure(figsize=(12, 8))
pulau_populasi = df.groupby('island')['population'].sum().sort_values(ascending=False)
ax = sns.barplot(x=pulau_populasi.index, y=pulau_populasi.values)
plt.title("Total Populasi per Pulau") 
plt.xlabel("Pulau")
plt.ylabel("Total Populasi")
plt.xticks(rotation=45)
# Add text annotations with proper positioning
for i, v in enumerate(pulau_populasi.values):
    plt.text(i, v + (max(pulau_populasi.values) * 0.02), f'{v:,.0f}', ha='center', va='bottom')
# Set y-axis limit to prevent excessive extension
plt.ylim(0, max(pulau_populasi.values) * 1.1)
plt.tight_layout()
plt.savefig("output/province/populasi_per_pulau.png", dpi=300, bbox_inches='tight')
plt.show()

## 5. Heatmap Korelasi Variabel Numerik
plt.figure(figsize=(10, 8))
numeric_cols = ['population', 'population_kmsquare', 'confirmed', 'deceased']
corr = df[numeric_cols].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', center=0)
plt.title("Heatmap Korelasi Variabel Numerik") 
plt.tight_layout()
plt.savefig("output/province/correlation_heatmap.png", dpi=300, bbox_inches='tight')
plt.show()

#==================================================
#9. Generate HTML Report
#==================================================

print("\n--- 🌐 MEMBUAT LAPORAN HTML ---")

# Import HTML report module
try:
    from html_report_analysis_province import generate_html_report, open_report_in_browser
    
    # Generate HTML report
    report_path = generate_html_report(df, "output/province/province_analysis_report.html")
    print(f"✅ Laporan HTML berhasil dibuat: {report_path}")
    
    # Try to open in browser
    if open_report_in_browser(report_path):
        print("🌐 Laporan dibuka di browser default")
    else:
        print("⚠️  Silakan buka file HTML secara manual di browser")
        
    print(f"\n📁 Lokasi file: {report_path}")
    
except ImportError:
    print("❌ Module html_report_analysis_province tidak ditemukan.")
except Exception as e:
    print(f"❌ Error saat membuat laporan HTML: {str(e)}")

print("\n" + "="*60)
print("🎉 ANALISIS PROVINSI SELESAI!")
print("="*60)
print("📊 File yang dihasilkan:")
print("   • Analisis Console: Ditampilkan di atas")
print("   • Visualisasi: Grafik di folder output/province/")
print("   • Laporan HTML: output/province/province_analysis_report.html")
print("\n🚀 Buka file HTML untuk melihat laporan interaktif lengkap!")

