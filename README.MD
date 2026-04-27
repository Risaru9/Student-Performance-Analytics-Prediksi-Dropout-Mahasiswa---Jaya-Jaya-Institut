# Student Performance Analytics: Prediksi Dropout Mahasiswa - Jaya Jaya Institut

## Business Understanding
Jaya Jaya Institut merupakan salah satu institusi pendidikan perguruan tinggi yang telah berdiri sejak tahun 2000. Hingga saat ini, institusi telah mencetak banyak lulusan dengan reputasi yang sangat baik. Namun, tantangan besar yang dihadapi saat ini adalah tingginya angka mahasiswa yang tidak menyelesaikan pendidikannya atau melakukan *dropout*.

## Permasalahan Bisnis
Jumlah *dropout* yang tinggi menjadi masalah serius bagi institusi pendidikan karena berdampak pada reputasi dan efektivitas pengelolaan akademik. Jaya Jaya Institut ingin mendeteksi sedini mungkin mahasiswa yang berisiko *dropout* agar dapat memberikan bimbingan khusus atau intervensi akademik yang tepat untuk meningkatkan tingkat kelulusan.

## Cakupan Proyek
Proyek ini mencakup serangkaian tahapan data science untuk membantu Jaya Jaya Institut, antara lain:
1. **Analisis Data Eksploratif (EDA):** Mengidentifikasi faktor-faktor kunci (akademik, demografi, sosial-ekonomi) yang memicu mahasiswa melakukan *dropout*.
2. **Visualisasi Data:** Membangun *Business Dashboard* menggunakan Metabase untuk memonitor performa siswa dan faktor risiko secara *real-time*.
3. **Pengembangan Model Machine Learning:** Membangun model klasifikasi untuk memprediksi status mahasiswa (*Dropout*, *Enrolled*, atau *Graduate*).
4. **Pengembangan Prototype:** Membuat aplikasi web berbasis Streamlit sebagai alat bantu staf akademik untuk melakukan prediksi secara instan.
5. **Rekomendasi Strategis:** Memberikan usulan tindakan nyata (*action items*) berdasarkan hasil analisis untuk menekan angka *dropout*.

## Persiapan

**Sumber data:** Dataset yang digunakan berisi informasi profil demografis, jalur akademik, serta performa mahasiswa pada semester 1 dan semester 2 anda dapat mengaksesnya di sini https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/data.csv.

---

## Panduan Instalasi dan Penggunaan Lokal

### 1. Prasyarat (Prerequisites)
Pastikan komputer Anda sudah terinstal:
- Python 3.9+
- Docker Desktop (untuk Metabase)
- VS Code atau Jupyter Notebook

---

### 2. Persiapan Folder & Virtual Environment

## Masuk ke folder proyek
```bash
cd submission
```
## Membuat virtual environment
```Bash
python -m venv venv
```
## Mengaktifkan virtual environment (Windows)
```Bash
venv\Scripts\activate
```

### 3. Instalasi Library
```Bash
pip install -r requirements.txt
```

### 4. Menjalankan Dashboard (Metabase via Docker)
Pastikan file docker-compose.yml sudah ada di folder root, lalu jalankan:

```Bash
docker-compose up -d
```

Akses melalui browser di: 
```bash
http://localhost:3000
``` 
dengan kredensial:
```bash
Email: root@mail.com
```
```bash
Password: root123
```

### 5. Menjalankan Prototype Streamlit
```Bash
streamlit run app.py
```
Akses melalui browser di: 
```bash
http://localhost:8501
```

## Business Dashboard
Dashboard dikembangkan menggunakan Metabase untuk memberikan gambaran visual komprehensif mengenai kondisi akademik mahasiswa. Dashboard ini mencakup metrik utama seperti:

* **KPI Utama:** Total Mahasiswa, Total Dropout, Total Lulus, dan Penerima Beasiswa.
* **Distribusi Status:** Proporsi mahasiswa yang dropout vs lulus.
* **Analisis Finansial:** Hubungan antara tunggakan SPP (*Tuition Fees*) dan status mahasiswa.
* **Analisis Akademik:** Perbandingan rata-rata nilai semester 1 terhadap risiko dropout.

## Conclusion
Berdasarkan hasil analisis data dan pengembangan model *machine learning*, berikut adalah kesimpulan utuh dari proyek ini:

### 1. Performa Model Machine Learning
Model dikembangkan menggunakan algoritma Random Forest dan berhasil mencapai akurasi sebesar 83%. Model memiliki performa yang sangat stabil dalam membedakan mahasiswa yang akan lulus (*Graduate*) dengan F1-Score 0.84 dan mahasiswa yang berisiko keluar (*Dropout*) dengan F1-Score 0.85.

### 2. Insight Utama & Fitur Paling Berpengaruh
Ditemukan tiga faktor utama yang paling berkontribusi terhadap status mahasiswa:

* **Performa Akademik (SKS Disetujui):** Jumlah mata kuliah yang berhasil lulus di semester 1 dan 2 adalah prediktor terkuat. Mahasiswa dengan jumlah kelulusan mata kuliah rendah di awal tahun sangat rentan *dropout*.
* **Status Finansial (Tuition Fees):** Mahasiswa yang tidak lancar dalam pembayaran SPP memiliki kecenderungan *dropout* yang jauh lebih tinggi.
* **Beasiswa (Scholarship Holder):** Mahasiswa penerima beasiswa menunjukkan tingkat kelulusan yang jauh lebih stabil dibandingkan mahasiswa mandiri.

## Rekomendasi Action Items
Berikut adalah rekomendasi langkah strategis yang dapat diikuti oleh Jaya Jaya Institut:

1. **Sistem Peringatan Dini (Early Warning System):** Mengintegrasikan model *machine learning* ke dalam sistem informasi akademik untuk memberikan notifikasi otomatis kepada dosen wali jika ada mahasiswa yang diprediksi berisiko *dropout* berdasarkan nilai semester 1.
2. **Program Mentoring Akademik:** Memberikan pendampingan intensif bagi mahasiswa yang gagal menyelesaikan lebih dari 50% SKS pada semester pertama.
3. **Intervensi Finansial:** Memberikan fleksibilitas pembayaran atau program bantuan dana darurat bagi mahasiswa yang memiliki catatan tunggakan SPP, guna mencegah mereka berhenti kuliah karena alasan ekonomi.