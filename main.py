import pymysql.cursors

def main():
    # Konfigurasi Koneksi Database
    # Sesuaikan dengan pengaturan server MySQL lokal/produksi Anda
    host = 'localhost'
    user = 'root'
    password = 'passwordrahasia'
    database = 'belajar_backend_db'

    print(f"Mencoba terhubung ke {host} pada database {database}...")

    try:
        # 1. Membangun koneksi ke server MySQL
        connection = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            cursorclass=pymysql.cursors.DictCursor
        )
        print("✅ Koneksi ke database MySQL berhasil!")

        with connection.cursor() as cursor:
            # 2. Contoh Operasi READ (SELECT)
            sql = "SELECT id, nama, email FROM users LIMIT 5"
            cursor.execute(sql)
            result = cursor.fetchall()

            print("\n--- Data Pengguna ---")
            if not result:
                print("Tidak ada data atau tabel 'users' masih kosong.")
            else:
                for row in result:
                    print(f"ID: {row['id']} | Nama: {row['nama']} | Email: {row['email']}")

    except pymysql.MySQLError as e:
        print(f"❌ Terjadi kesalahan saat koneksi MySQL: {e}")
    finally:
        # Selalu pastikan koneksi ditutup secara eksplisit setelah selesai
        if 'connection' in locals() and connection.open:
            connection.close()
            print("\n🔒 Koneksi database ditutup.")

if __name__ == "__main__":
    main()
