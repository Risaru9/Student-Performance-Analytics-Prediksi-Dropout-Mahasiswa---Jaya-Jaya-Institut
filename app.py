import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Jaya Jaya Institut - Prediksi", layout="wide", page_icon="🎓")

model = joblib.load('model/rf_model.joblib')
scaler = joblib.load('model/scaler.joblib')
le = joblib.load('model/label_encoder.joblib')

st.title('🎓 Sistem Prediksi Mahasiswa - Jaya Jaya Institut')
st.markdown('Aplikasi pendeteksi dini status akademik mahasiswa untuk mencegah tingkat *dropout*.')
st.markdown('---')

tab1, tab2, tab3 = st.tabs(["📖 Panduan Penggunaan", "🔍 Cek Prediksi", "📊 Insight Bisnis"])

with tab1:
    st.header("Selamat Datang di Sistem Prediksi")
    st.write("Sistem ini dirancang menggunakan *Machine Learning* untuk memprediksi apakah seorang mahasiswa berpotensi menyelesaikan studinya, masih berstatus aktif, atau berisiko *dropout*.")
    
    st.subheader("Cara Menggunakan Aplikasi:")
    st.write("1. Buka tab **🔍 Cek Prediksi** yang ada di bagian atas.")
    st.write("2. Masukkan data demografis, data akademik semester 1 dan semester 2, serta data ekonomi mahasiswa bersangkutan.")
    st.write("3. Klik tombol **Prediksi Status Mahasiswa**.")
    st.write("4. Sistem akan langsung mengeluarkan hasil prediksi beserta rekomendasi tindakan yang harus diambil oleh pihak fakultas.")
    
    st.subheader("Makna Hasil Prediksi:")
    st.info("**Enrolled (Aktif):** Mahasiswa diprediksi akan terus melanjutkan studinya tanpa hambatan berarti.")
    st.success("**Graduate (Lulus):** Mahasiswa diprediksi akan lulus dan menyelesaikan program studinya dengan baik.")
    st.error("**Dropout (Berhenti):** Mahasiswa diprediksi memiliki risiko tinggi untuk tidak menyelesaikan studinya. Perlu intervensi segera!")

with tab2:
    st.header("Form Data Mahasiswa")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("Demografi & Finansial")
        course = st.number_input('ID Jurusan (Course)', min_value=1, step=1, value=171)
        age = st.number_input('Usia saat mendaftar', min_value=15, max_value=60, value=20)
        gender = st.selectbox('Jenis Kelamin', options=[0, 1], format_func=lambda x: 'Pria' if x == 1 else 'Wanita')
        scholarship = st.selectbox('Penerima Beasiswa', options=[0, 1], format_func=lambda x: 'Ya' if x == 1 else 'Tidak')
        tuition = st.selectbox('Pembayaran SPP Lancar', options=[0, 1], format_func=lambda x: 'Ya (Lancar)' if x == 1 else 'Tidak (Menunggak)')

    with col2:
        st.subheader("Performa Semester 1")
        sem1_app = st.number_input('SKS Sem 1 Disetujui', min_value=0, step=1, value=5)
        sem1_grade = st.number_input('Nilai Rata-rata Sem 1 (0-20)', min_value=0.0, max_value=20.0, step=0.1, value=13.0)
        sem1_eval = st.number_input('Jumlah Evaluasi Sem 1', min_value=0, step=1, value=6)

    with col3:
        st.subheader("Performa Semester 2")
        sem2_app = st.number_input('SKS Sem 2 Disetujui', min_value=0, step=1, value=5)
        sem2_grade = st.number_input('Nilai Rata-rata Sem 2 (0-20)', min_value=0.0, max_value=20.0, step=0.1, value=12.5)
        sem2_eval = st.number_input('Jumlah Evaluasi Sem 2', min_value=0, step=1, value=6)
        gdp = st.number_input('Indeks GDP Regional', value=0.0, step=0.1)

    st.markdown("---")
    
    if st.button('🚀 Prediksi Status Mahasiswa', use_container_width=True):
        input_data = pd.DataFrame([[0]*len(scaler.feature_names_in_)], columns=scaler.feature_names_in_)
        
        input_data['Course'] = course
        input_data['Tuition_fees_up_to_date'] = tuition
        input_data['Scholarship_holder'] = scholarship
        input_data['Gender'] = gender
        input_data['Age_at_enrollment'] = age
        input_data['Curricular_units_1st_sem_approved'] = sem1_app
        input_data['Curricular_units_1st_sem_grade'] = sem1_grade
        input_data['Curricular_units_1st_sem_evaluations'] = sem1_eval
        input_data['Curricular_units_2nd_sem_approved'] = sem2_app
        input_data['Curricular_units_2nd_sem_grade'] = sem2_grade
        input_data['Curricular_units_2nd_sem_evaluations'] = sem2_eval
        input_data['GDP'] = gdp
        
        input_scaled = scaler.transform(input_data)
        prediction = model.predict(input_scaled)
        result = le.inverse_transform(prediction)[0]
        
        st.subheader("Hasil Analisis Sistem:")
        if result == 'Dropout':
            st.error(f'⚠️ Status Mahasiswa: {result}')
            st.warning('Tindakan Cepat: Mahasiswa ini berisiko tinggi! Segera hubungi mahasiswa untuk sesi konseling akademik dan periksa kendala finansialnya.')
        elif result == 'Enrolled':
            st.info(f'🔄 Status Mahasiswa: {result}')
            st.write('Tindakan: Mahasiswa berstatus aktif berjalan normal. Pantau terus perkembangannya di semester berikutnya.')
        else:
            st.success(f'🎓 Status Mahasiswa: {result}')
            st.write('Tindakan: Mahasiswa ini diprediksi lulus tepat waktu. Pertahankan performa akademiknya!')

with tab3:
    st.header("Insight Data Strategis")
    st.write("Berdasarkan pemodelan data historis Jaya Jaya Institut, sistem menemukan pola-pola kunci berikut yang mempengaruhi tingkat kelulusan:")
    
    colA, colB = st.columns(2)
    
    with colA:
        st.success("**1. Performa Akademik adalah Kunci**")
        st.write("Mahasiswa yang berhasil lulus mata kuliah (SKS disetujui) dan mendapatkan nilai rata-rata tinggi di Semester 1 dan 2 memiliki probabilitas sangat kecil untuk *dropout*.")
        
        st.success("**2. Beasiswa Menyelamatkan Mahasiswa**")
        st.write("Faktor ekonomi sangat berperan. Mayoritas mahasiswa penerima beasiswa berhasil menyelesaikan studi mereka hingga tahap *Graduate*.")

    with colB:
        st.error("**3. Bahaya Tunggakan SPP**")
        st.write("Mahasiswa yang status pembayaran SPP-nya tidak lancar (*Tuition fees not up to date*) mendominasi kelompok *Dropout*. Intervensi finansial dari kampus akan sangat efektif di sini.")
        
        st.warning("**4. Usia Mendaftar**")
        st.write("Mahasiswa yang mendaftar pada usia yang lebih matang cenderung memiliki profil risiko *dropout* yang sedikit berbeda, seringkali dikarenakan bentrokan antara jadwal kerja dan kuliah.")