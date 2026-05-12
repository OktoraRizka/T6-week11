## Nama : Oktora Rizka Arifin
## NIM : F1D02410145
## KELAS : C

### Tugas Post Manager ini dirancang untuk mengembangkan aplikasi desktop berbasis PySide6 yang digunakan dalam pengelolaan data artikel (post) melalui pemanfaatan API publik. 

## Beberapa Poin pada tugas 6:

### Fitur CRUD
Aplikasi wajib mendukung seluruh operasi dasar pengolahan data, mulai dari menampilkan daftar post (GET), melihat detail isi artikel, menambahkan data baru (POST), memperbarui data yang sudah ada (PUT), hingga menghapus data (DELETE).
### Penerapan Multi-threading
Seluruh proses komunikasi dengan server atau network request harus dijalankan pada thread terpisah. Tujuannya agar tampilan antarmuka (UI) tetap berjalan lancar dan tidak mengalami freeze ketika aplikasi sedang menunggu respons dari API.
### Pengelolaan State Aplikasi
Program harus mampu memberikan informasi visual kepada pengguna, misalnya dengan menampilkan indikator Loading ketika data sedang diproses serta menampilkan pesan kesalahan apabila koneksi atau permintaan ke server gagal dilakukan.
### Separation of Concerns (SoC)
Struktur kode perlu dipisahkan berdasarkan tanggung jawab masing-masing komponen. Contohnya, bagian layanan API ditempatkan pada ApiService, penghubung proses thread menggunakan ApiWorker, sedangkan tampilan utama aplikasi berada pada Main Window, sesuai pola arsitektur referensi yang telah dipelajari sebelumnya.
### Validasi Khusus dari Server
Aplikasi juga harus mampu menangani aturan tertentu dari server, seperti memastikan nilai pada kolom slug bersifat unik. Jika terjadi duplikasi data, aplikasi perlu menampilkan peringatan berupa error 422 kepada pengguna.

## Hasil ScreenShoot Aplikasi :
![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)
![alt text](image-3.png)
![alt text](image-4.png)
