import os
import pandas as pd
import re

# Daftar karakter khusus yang ingin dideteksi dan dibersihkan
SPECIAL_CHARS = ['\xa0', '©', '™', '□']

def detect_special_characters(file_path, encoding='utf-8'):
    """
    Mendeteksi karakter khusus dalam file CSV dan melaporkan posisi baris/kolom.
    """
    # Daftar encoding yang akan dicoba jika encoding utama gagal
    encodings_to_try = [encoding, 'latin-1', 'cp1252', 'iso-8859-1', 'utf-8-sig']
    
    df = None
    successful_encoding = None
    
    for enc in encodings_to_try:
        try:
            df = pd.read_csv(file_path, encoding=enc)
            successful_encoding = enc
            print(f"✅ Berhasil membaca file dengan encoding: {enc}")
            break
        except (UnicodeDecodeError, UnicodeError) as e:
            print(f"⚠️ Encoding {enc} gagal: {str(e)[:100]}...")
            continue
    
    if df is None:
        raise UnicodeDecodeError(f"Tidak dapat membaca file dengan encoding yang tersedia: {encodings_to_try}")

    pattern = re.compile(r'[{}]'.format(''.join(re.escape(c) for c in SPECIAL_CHARS)))
    report = {}

    for col in df.columns:
        if df[col].dtype == object:
            mask = df[col].astype(str).apply(lambda x: bool(pattern.search(x)))
            if mask.any():
                report[col] = df[mask].index.tolist()

    return report


def clean_special_characters(file_path, output_path=None):
    """
    Membersihkan karakter khusus dari file CSV dan menyimpan versi bersih.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File tidak ditemukan: {file_path}")

    if output_path is None:
        base, ext = os.path.splitext(file_path)
        output_path = f"{base}_cleaned{ext}"

    # Coba baca dengan encoding yang tepat
    encodings_to_try = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1', 'utf-8-sig']
    
    content = None
    successful_encoding = None
    
    for encoding in encodings_to_try:
        try:
            with open(file_path, 'r', encoding=encoding) as f:
                content = f.read()
            successful_encoding = encoding
            break
        except (UnicodeDecodeError, UnicodeError):
            continue
    
    if content is None:
        # Fallback ke binary mode jika semua encoding gagal
        with open(file_path, 'rb') as f:
            raw = f.read()
        
        cleaned = raw
        for char in SPECIAL_CHARS:
            # Coba berbagai encoding untuk karakter khusus
            for enc in ['utf-8', 'latin-1', 'cp1252']:
                try:
                    char_bytes = char.encode(enc, errors='ignore')
                    cleaned = cleaned.replace(char_bytes, b' ')
                except:
                    continue
        
        with open(output_path, 'wb') as f:
            f.write(cleaned)
    else:
        # Bersihkan karakter khusus dari string
        cleaned_content = content
        for char in SPECIAL_CHARS:
            cleaned_content = cleaned_content.replace(char, ' ')
        
        # Simpan dengan encoding UTF-8
        with open(output_path, 'w', encoding='utf-8', newline='') as f:
            f.write(cleaned_content)

    return output_path


def detect_and_clean(file_path, encoding='utf-8'):
    """
    Fungsi gabungan untuk mendeteksi dan membersihkan karakter khusus.
    
    Returns:
        dict: Dictionary dengan informasi hasil pemrosesan
            - 'file_to_use': Path file yang harus digunakan untuk analisis
            - 'has_special_chars': Boolean apakah ditemukan karakter khusus
            - 'cleaned_file': Path file yang sudah dibersihkan (jika ada)
            - 'original_file': Path file asli
    """
    print(f"📂 Memproses file: {file_path}")
    
    result = {
        'file_to_use': file_path,  # Default menggunakan file asli
        'has_special_chars': False,
        'cleaned_file': None,
        'original_file': file_path
    }
    
    # Langkah 1: Coba deteksi karakter khusus
    try:
        report = detect_special_characters(file_path, encoding=encoding)
        if not report:
            print("✅ Tidak ditemukan karakter khusus dalam file.")
            print(f"🔄 Analisis akan menggunakan file asli: {file_path}")
            return result
        else:
            print("⚠️ Ditemukan karakter khusus:")
            for col, rows in report.items():
                print(f"   - Kolom '{col}' di baris: {', '.join(str(r + 2) for r in rows)}")  # +2 untuk header + 1-index
            result['has_special_chars'] = True
    
    except Exception as e:
        print(f"⚠️ Error saat deteksi karakter khusus: {e}")
        print("🔄 Melanjutkan ke proses pembersihan langsung...")
        result['has_special_chars'] = True  # Anggap ada masalah yang perlu pembersihan
    
    # Langkah 2: Lakukan pembersihan jika ditemukan karakter khusus atau terjadi error
    if result['has_special_chars']:
        try:
            output_path = clean_special_characters(file_path)
            print(f"✅ File bersih disimpan sebagai: {output_path}")
            print(f"🔄 Analisis akan menggunakan file yang sudah dibersihkan: {output_path}")
            
            result['cleaned_file'] = output_path
            result['file_to_use'] = output_path  # Gunakan file yang sudah dibersihkan
            
        except Exception as e:
            print(f"❌ Error saat pembersihan: {e}")
            print(f"🔄 Analisis akan tetap menggunakan file asli: {file_path}")
            # file_to_use tetap file asli jika pembersihan gagal
    
    return result


def get_cleaning_summary(cleaning_result):
    """
    Menampilkan ringkasan hasil proses cleaning.
    
    Args:
        cleaning_result (dict): Hasil dari fungsi detect_and_clean()
    """
    print("\n" + "="*50)
    print("📄 RINGKASAN PROSES CLEANING")
    print("="*50)
    
    print(f"📁 File asli: {cleaning_result['original_file']}")
    print(f"🔍 Karakter khusus ditemukan: {'Ya' if cleaning_result['has_special_chars'] else 'Tidak'}")
    
    if cleaning_result['has_special_chars']:
        if cleaning_result['cleaned_file']:
            print(f"🧹 File hasil cleaning: {cleaning_result['cleaned_file']}")
            print(f"✅ Status: Berhasil dibersihkan")
        else:
            print(f"❌ Status: Cleaning gagal")
    
    print(f"📊 File untuk analisis: {cleaning_result['file_to_use']}")
    print("="*50)


def validate_file_exists(file_path):
    """
    Validasi apakah file exists dan dapat dibaca.
    
    Args:
        file_path (str): Path ke file yang akan divalidasi
        
    Returns:
        bool: True jika file valid, False jika tidak
    """
    if not os.path.exists(file_path):
        print(f"❌ File tidak ditemukan: {file_path}")
        return False
    
    # Coba berbagai encoding untuk validasi
    encodings_to_try = ['utf-8', 'latin-1', 'cp1252', 'iso-8859-1', 'utf-8-sig']
    
    for encoding in encodings_to_try:
        try:
            # Coba baca beberapa baris pertama untuk validasi
            pd.read_csv(file_path, nrows=5, encoding=encoding)
            print(f"✅ File valid dan dapat dibaca: {file_path} (encoding: {encoding})")
            return True
        except Exception:
            continue
    
    print(f"❌ File tidak dapat dibaca dengan encoding yang tersedia: {file_path}")
    return False


if __name__ == "__main__":
    # Contoh penggunaan standalone
    import sys
    
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        file_path = "province.csv"
    
    print("🚀 DETEKSI DAN CLEANING KARAKTER KHUSUS")
    print("=" * 60)
    
    if not validate_file_exists(file_path):
        exit(1)
    
    result = detect_and_clean(file_path)
    get_cleaning_summary(result)
    
    print(f"\n🎯 Hasil: Gunakan file '{result['file_to_use']}' untuk analisis selanjutnya.")