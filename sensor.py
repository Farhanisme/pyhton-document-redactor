import os
import re
from docx import Document
from pypdf import PdfReader, PdfWriter

def muat_kata_terlarang(file_kata="kata_terlarang.txt"):
    """Membaca daftar kata terlarang dari sebuah file."""
    try:
        with open(file_kata, 'r', encoding='utf-8') as f:
            return {baris.strip().lower() for baris in f if baris.strip()}
    except FileNotFoundError:
        print(f"❌ Peringatan: File kata terlarang '{file_kata}' tidak ditemukan.")
        return set()

def sensor_teks(teks, kata_terlarang, mode_sensor):
    """Fungsi inti untuk menyensor sebuah blok teks sesuai mode yang dipilih."""
    for kata in kata_terlarang:
        # Menentukan gaya sensor berdasarkan pilihan pengguna
        if mode_sensor == '1':  # Sensor Penuh
            sensor_ganti = '*' * len(kata)
        elif mode_sensor == '2':  # Sisakan Huruf Depan
            if len(kata) > 1:
                sensor_ganti = kata[0] + '*' * (len(kata) - 1)
            else:
                sensor_ganti = '*'
        elif mode_sensor == '3':  # Sisakan Huruf Depan & Belakang
            if len(kata) > 2:
                sensor_ganti = kata[0] + '*' * (len(kata) - 2) + kata[-1]
            else:
                sensor_ganti = kata[0] + '*' * (len(kata) - 1)
        
        # Menggunakan re.sub() untuk proses penggantian yang case-insensitive
        # \b memastikan kita hanya mengganti kata utuh
        teks = re.sub(r'\b' + re.escape(kata) + r'\b', sensor_ganti, teks, flags=re.IGNORECASE)
    return teks

def proses_file_txt(file_input, file_output, kata_terlarang, mode_sensor):
    """Membaca, menyensor, dan menyimpan file .txt."""
    with open(file_input, 'r', encoding='utf-8') as f_in:
        teks_asli = f_in.read()
    
    teks_tersensor = sensor_teks(teks_asli, kata_terlarang, mode_sensor)
    
    with open(file_output, 'w', encoding='utf-8') as f_out:
        f_out.write(teks_tersensor)
    print(f"✅ File TXT '{file_input}' telah disensor dan disimpan sebagai '{file_output}'")

def proses_file_docx(file_input, file_output, kata_terlarang, mode_sensor):
    """Membaca, menyensor, dan menyimpan file .docx."""
    doc = Document(file_input)
    for para in doc.paragraphs:
        para.text = sensor_teks(para.text, kata_terlarang, mode_sensor)
    
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                cell.text = sensor_teks(cell.text, kata_terlarang, mode_sensor)
                
    doc.save(file_output)
    print(f"✅ File DOCX '{file_input}' telah disensor dan disimpan sebagai '{file_output}'")

def proses_file_pdf(file_input, file_output_txt, kata_terlarang, mode_sensor):
    """Membaca teks dari PDF, menyensornya, dan menyimpan sebagai .txt."""
    try:
        reader = PdfReader(file_input)
        teks_asli_lengkap = ""
        for page in reader.pages:
            teks_halaman = page.extract_text()
            if teks_halaman:
                teks_asli_lengkap += teks_halaman + "\n"
        
        teks_tersensor = sensor_teks(teks_asli_lengkap, kata_terlarang, mode_sensor)
        
        with open(file_output_txt, 'w', encoding='utf-8') as f_out:
            f_out.write(teks_tersensor)
            
        print(f"✅ Teks dari PDF '{file_input}' telah disensor dan disimpan sebagai '{file_output_txt}'")
    except Exception as e:
        print(f"❌ Gagal memproses PDF: {e}")

# --- PROGRAM UTAMA ---
if __name__ == "__main__":
    kata_terlarang = muat_kata_terlarang()
    
    if not kata_terlarang:
        print("Tidak ada kata terlarang untuk diproses. Program berhenti.")
    else:
        # --- Menu Pilihan Mode Sensor ---
        mode_sensor = ''
        while mode_sensor not in ['1', '2', '3']:
            print("\nPilih mode sensor:")
            print("1: Sensor Penuh (contoh: *****)")
            print("2: Sisakan Huruf Depan (contoh: s****)")
            print("3: Sisakan Huruf Depan & Belakang (contoh: s***t)")
            mode_sensor = input("Masukkan pilihan (1/2/3): ")

        file_input = input("\nMasukkan nama file yang ingin disensor (termasuk ekstensinya): ")
        
        if not os.path.exists(file_input):
            print(f"❌ Error: File '{file_input}' tidak ditemukan.")
        else:
            nama, ekstensi = os.path.splitext(file_input)
            
            if ekstensi.lower() == '.pdf':
                file_output = f"{nama}_tersensor.txt"
            else:
                file_output = f"{nama}_tersensor{ekstensi}"
            
            print(f"\nMemproses '{file_input}'...")
            
            try:
                if ekstensi.lower() == '.txt':
                    proses_file_txt(file_input, file_output, kata_terlarang, mode_sensor)
                elif ekstensi.lower() == '.docx':
                    proses_file_docx(file_input, file_output, kata_terlarang, mode_sensor)
                elif ekstensi.lower() == '.pdf':
                    proses_file_pdf(file_input, file_output, kata_terlarang, mode_sensor)
                else:
                    print(f"❌ Format file '{ekstensi}' tidak didukung.")
            
            except Exception as e:
                print(f"Sebuah error tak terduga terjadi: {e}")