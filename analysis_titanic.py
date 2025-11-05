#============================================
#Data Analysis Template (Case: Titanic Dataset)
#Author: Yulius (Data Analytics)
#============================================

#==================================================
#1. Import Library dan Setup Environment
#==================================================

import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns

sns.set(style="whitegrid", palette="muted") 
plt.rcParams['figure.figsize'] = [8, 5]

#==================================================
#2. Memahami Konteks dan Tujuan Laporan
#==================================================
#""" Tujuan: Menganalisis faktor-faktor yang memengaruhi peluang 
# keselamatan penumpang Titanic. Fokus utama: hubungan antara 
# kelas sosial, gender, usia, dan harga tiket terhadap keselamatan. """
#==================================================
#3. Membaca Data dan Melihat Struktur Dasar
#==================================================

df = pd.read_csv("titanic.csv")
print("\n--- Struktur Data ---") 
print(df.info())
print("\n--- 5 Data Teratas ---") 
print(df.head())
print("\n--- Statistik Deskriptif ---") 
print(df.describe(include="all"))

#==================================================
#4. Evaluasi Kualitas Data
#==================================================
print("\n--- Missing Value ---") 
print(df.isnull().sum())
print("\n--- Data Duplikat ---") 
print(df.duplicated().sum())

#==================================================
#5. Data Cleaning
#==================================================
df['Age'] = df['Age'].fillna(df['Age'].median()) 
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0]) 
df.drop(columns=['Cabin', 'Ticket', 'Name'], inplace=True)

#==================================================
#6. Menentukan Variabel Target dan Prediktor
#==================================================
#""" Target: Survived (1 = selamat, 0 = tidak) 
# Prediktor: Pclass, Sex, Age, Fare, SibSp, Parch, Embarked """
#==================================================
#7. Analisa Survival (Exploratory Data Analysis)
#==================================================

print("\n--- Survival Rate Keseluruhan ---") 
print(f"{df['Survived'].mean()*100:.2f}%")
print("\n--- Survival Rate berdasarkan Gender ---") 
print(df.groupby('Sex')['Survived'].mean() * 100)
print("\n--- Survival Rate berdasarkan Kelas ---") 
print(df.groupby('Pclass')['Survived'].mean() * 100)
print("\n--- Survival Rate berdasarkan Pelabuhan Naik ---") 
print(df.groupby('Embarked')['Survived'].mean() * 100)

#==================================================
#8. Visualisasi Data dan Simpan Grafik
#==================================================
import os

# Pastikan folder output ada
os.makedirs("output/titanic", exist_ok=True)

# 1. Gender vs Survival
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x='Sex', y='Survived', errorbar=None) 
plt.title("Survival Rate by Gender") 
plt.tight_layout()
plt.savefig("output/titanic/gender_survival.png", dpi=300, bbox_inches='tight')
plt.show()

# 2. Class vs Survival
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x='Pclass', y='Survived', errorbar=None) 
plt.title("Survival Rate by Passenger Class") 
plt.tight_layout()
plt.savefig("output/titanic/class_survival.png", dpi=300, bbox_inches='tight')
plt.show()

# 3. Distribusi usia berdasarkan status selamat
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x='Age', hue='Survived', multiple='stack', bins=20) 
plt.title("Distribusi Umur Penumpang (Selamat vs Tidak)") 
plt.tight_layout()
plt.savefig("output/titanic/age_distribution.png", dpi=300, bbox_inches='tight')
plt.show()

# 4. Fare vs Survival
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='Survived', y='Fare') 
plt.title("Distribusi Harga Tiket berdasarkan Status Keselamatan") 
plt.tight_layout()
plt.savefig("output/titanic/fare_boxplot.png", dpi=300, bbox_inches='tight')
plt.show()

# 5. Heatmap Korelasi
plt.figure(figsize=(10, 8))
corr = df.corr(numeric_only=True) 
sns.heatmap(corr, annot=True, cmap='coolwarm') 
plt.title("Heatmap Korelasi Variabel Numerik") 
plt.tight_layout()
plt.savefig("output/titanic/correlation_heatmap.png", dpi=300, bbox_inches='tight')
plt.show()

#==================================================
#9. Insight Awal dan Interpretasi
#==================================================

print("\n--- 🎯 INSIGHT UTAMA ---")
print("1. Perempuan memiliki peluang selamat jauh lebih tinggi dibanding laki-laki.")
print("2. Penumpang kelas 1 memiliki survival rate tertinggi.")
print("3. Anak-anak (<15 tahun) cenderung lebih banyak selamat.")
print("4. Harga tiket yang lebih mahal berkorelasi positif dengan peluang keselamatan.")
print("5. Data Cabin terlalu banyak hilang untuk dianalisis secara valid.")

print("\n--- 📋 REKOMENDASI ---")
print("• Fokus analisis lanjutan pada gender, kelas, dan usia.")
print("• Insight ini bisa digunakan untuk memahami ketimpangan akses dan pengambilan keputusan berbasis risiko.")

#==================================================
#10. Generate HTML Report
#==================================================

print("\n--- 🌐 MEMBUAT LAPORAN HTML ---")

# Import HTML report module
try:
    from html_report_analysis_titanic import generate_html_report, open_report_in_browser
    
    # Create cleaned dataframe for HTML report
    df_clean_for_report = df.copy()
    
    # Generate HTML report
    report_path = generate_html_report(df_clean_for_report, "output/titanic/titanic_analysis_report.html")
    print(f"✅ Laporan HTML berhasil dibuat: {report_path}")
    
    # Try to open in browser
    if open_report_in_browser(report_path):
        print("🌐 Laporan dibuka di browser default")
    else:
        print("⚠️  Silakan buka file HTML secara manual di browser")
        
    print(f"\n📁 Lokasi file: {report_path}")
    
except ImportError:
    print("❌ Module html_report_analysis_titanic tidak ditemukan. Silakan pastikan file html_report_analysis_titanic.py ada.")
except Exception as e:
    print(f"❌ Error saat membuat laporan HTML: {str(e)}")

print("\n" + "="*60)
print("🎉 ANALISIS SELESAI!")
print("="*60)
print("📊 File yang dihasilkan:")
print("   • Analisis Console: Ditampilkan di atas")
print("   • Visualisasi: Grafik matplotlib")
print("   • Laporan HTML: output/titanic/titanic_analysis_report.html")
print("\n🚀 Buka file HTML untuk melihat laporan interaktif lengkap!")