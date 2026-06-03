<div align="center">
  <h1>📄 PDF Rename Tool</h1>
  <p><b>Alat Batch Rename PDF yang Simpel & Powerful!</b></p>
  <br/>
</div>

## 🚀 Fitur Utama
- **Batch Renaming:** Ubah nama banyak file PDF sekaligus dalam satu direktori.
- **Ekstrak Nama Otomatis:** Bisa mengekstrak nama peserta/klien secara otomatis dari dalam isi file PDF!
- **Prefix & Suffix:** Tambahkan awalan atau akhiran pada nama file.
- **Find & Replace:** Ganti teks tertentu dalam nama file dengan mudah.
- **Enumerate:** Tambahkan nomor urut berurutan dengan format padding (contoh: `001`, `002`).
- **Regular Expressions (Regex):** Dukungan penuh regex untuk ekstraksi maupun pergantian nama tingkat lanjut.
- **GUI Interaktif & CLI:** Gunakan antarmuka visual (GUI) yang simpel dengan `gui_rename.py` atau jalankan lewat command line dengan `rename_pdfs.py`.
- **Aman:** Selalu menampilkan preview perubahan nama (dry-run style) dan meminta konfirmasi sebelum melakukan perubahan (kecuali menggunakan opsi auto yes).

## 🛠️ Prasyarat
Pastikan Anda sudah menginstall Python 3. Selain itu, untuk fitur mengekstrak teks dari isi PDF, pastikan module `pypdf` sudah terinstall.

```bash
pip install -r requirements.txt
```
*(Atau install manual: `pip install pypdf`)*

## 💻 Cara Penggunaan

### Menggunakan Antarmuka Grafis (GUI)
Jika Anda lebih suka menggunakan antarmuka visual (Tkinter):
```bash
python gui_rename.py
```
Anda cukup memilih direktori yang diinginkan, mengisi form sesuai kebutuhan (prefix, replace, dll), lalu klik tombol **Run**. Output proses akan langsung terlihat di dalam jendela GUI.

### Menggunakan Command Line (CLI)
Jika Anda menggunakan CLI:
```bash
python rename_pdfs.py --dir "C:/path/ke/folder" [OPSI...]
```

#### Contoh Penggunaan:
1. **Menambahkan awalan dan akhiran:**
   ```bash
   python rename_pdfs.py --dir . --prefix "Invoice_" --suffix "_2024"
   ```

2. **Mengekstrak nama otomatis dari isi PDF:**
   Sangat cocok untuk sertifikat atau dokumen berulang! Secara default akan mencari teks `Nama: <nama>`, `Name: <name>`, atau `Peserta: <nama>`.
   ```bash
   python rename_pdfs.py --dir . --name-from-pdf
   ```

3. **Menambahkan nomor urut (Enumerate):**
   Mulai dari angka 1 dengan 3 padding (contoh: 001, 002, dst).
   ```bash
   python rename_pdfs.py --dir . --enumerate 1 3
   ```

4. **Find & Replace sederhana:**
   ```bash
   python rename_pdfs.py --dir . --replace "Lama" "Baru"
   ```

5. **Otomatis proses tanpa bertanya (Auto yes):**
   ```bash
   python rename_pdfs.py --dir . --replace "A" "B" --yes
   ```

## 📜 Lisensi
Dikembangkan untuk mempermudah pekerjaan pengelolaan file PDF Anda! Silakan kembangkan dan gunakan sebebas-bebasnya. 🚀
