# Python PyMySQL Connection Example

Repositori ini adalah bagian dari modul referensi **[Pengenalan Database MySQL](https://infokoding.com/tutorial/backend/pengenalan-database-mysql)** oleh tim Infokoding.

Program ini mengilustrasikan bagaimana cara mengimplementasikan koneksi langsung (native) ke *server* basis data MySQL menggunakan ekosistem Python modern. Pustaka yang digunakan adalah `PyMySQL`, sebuah klien MySQL murni bawaan Python (Pure-Python MySQL Client) yang sangat ringan dan direkomendasikan.

## Daftar Isi
- `main.py`: Berkas inti berisi logika pembuatan koneksi (`pymysql.connect`), pendefinisian kursor (*DictCursor*), serta eksekusi operasi baca dasar SQL (`SELECT`).
- `requirements.txt`: Daftar dependensi pustaka Python.

## Cara Instalasi dan Pengujian

1. Pastikan Anda telah menginstal `Python 3.x` dan `pip` di sistem operasi Anda.
2. Pastikan MySQL *server* lokal Anda sedang berjalan (misal via XAMPP atau Docker). Buat *database* `belajar_backend_db` dan tabel `users` seperti instruksi pada panduan tutorial.
3. Klon (unduh) repositori ini ke komputer Anda, kemudian masuk ke direkorinya:
   ```bash
   git clone https://github.com/admininfokoding/Python-PyMySQL-Connection-Example.git
   cd Python-PyMySQL-Connection-Example
   ```
4. Pasang dependensi yang dibutuhkan dengan cara mengeksekusi:
   ```bash
   pip install -r requirements.txt
   ```
5. Ubah pengaturan *host*, *user*, dan *password* di dalam `main.py` sesuai kredensial server MySQL Anda.
6. Jalankan program utamanya:
   ```bash
   python main.py
   ```
