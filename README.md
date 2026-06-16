# 📊 KONI Sulbar - Sistem Prediksi Performa Atlet

## 🎯 Deskripsi Sistem

Aplikasi **Sistem Pendataan Cabang Olahraga KONI Sulawesi Barat** dengan fitur prediksi performa atlet menggunakan **Random Forest Machine Learning**.

### Fitur Utama:
✅ Dashboard statistik atlet  
✅ Input & manajemen data atlet  
✅ Prediksi performa dengan Random Forest  
✅ Visualisasi data interaktif  
✅ Generate data simulasi otomatis  

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate Data Simulasi
Jalankan aplikasi terlebih dahulu:
```bash
streamlit run app.py
```

Kemudian di sidebar, klik tombol **"📊 Generate Data Simulasi (50 Atlet)"**

**Atau jalankan script direktly:**
```bash
python generate_data.py
```

### 3. Train Model
- Buka menu **"Prediksi Performa (Random Forest)"**
- Di sidebar, klik **"🔄 Train Model"**
- Tunggu hingga selesai, lihat akurasi & feature importance

### 4. Buat Prediksi
- Isi form input:
  - Jenis Kelamin
  - Cabang Olahraga
  - Kabupaten
  - Umur (tahun)
  - Tinggi Badan (cm)
  - Berat Badan (kg)
- Klik **"🎯 PREDIKSI"**
- Lihat hasil prediksi dengan confidence score

---

## 📁 File Structure

```
koni-sulbar-app/
├── app.py                  # Aplikasi Streamlit utama
├── model.py               # Class RandomForestModel
├── generate_data.py       # Script generate data simulasi
├── requirements.txt       # Dependencies
├── data_atlet.csv        # Database atlet (auto-generated)
└── rf_model.pkl          # Saved model (auto-generated)
```

---

## 📊 Data Simulasi

Ketika Anda klik **"📊 Generate Data Simulasi"**, sistem akan membuat 50 atlet dengan:

- **Nama Atlet**: Generated random names
- **Tanggal Lahir**: Umur 15-35 tahun
- **Jenis Kelamin**: Laki-laki / Perempuan
- **Cabang Olahraga**: 12 cabang berbeda (Sepak Bola, Voli, Basket, dll)
- **Kabupaten**: 10 kabupaten di Sulawesi Barat
- **Pelatih**: 10 pelatih profesional
- **Tinggi Badan**: Berdasarkan gender (170cm laki-laki, 160cm perempuan)
- **Berat Badan**: Berdasarkan BMI sehat
- **Tahun Bergabung**: 2015-2024
- **Kategori Performa**: Tinggi/Sedang/Rendah (berdasarkan BMI, umur, random factor)

---

## 🤖 Model Random Forest

### Spesifikasi:
- **Algorithm**: Random Forest Classification
- **Number of Trees**: 100
- **Max Depth**: 10
- **Min Samples Split**: 5
- **Min Samples Leaf**: 2
- **Test Size**: 20%

### Features yang Digunakan:
1. Jenis Kelamin (encoded)
2. Cabang Olahraga (encoded)
3. Kabupaten (encoded)
4. Umur (numeric)
5. Tinggi Badan (numeric)
6. Berat Badan (numeric)

### Target (Output):
- **Tinggi**: Atlet dengan performa excellent
- **Sedang**: Atlet dengan performa moderate
- **Rendah**: Atlet dengan performa perlu improvement

---

## 📊 Dashboard Features

**Metrics:**
- Total Atlet
- Jumlah Laki-laki / Perempuan
- Jumlah Cabang Olahraga
- Rata-rata Umur, Tinggi, Berat

**Charts:**
- Distribusi Cabang Olahraga (Bar Chart)
- Kategori Performa (Pie Chart)
- Distribusi per Kabupaten (Bar Chart)

---

## 🔮 Fitur Prediksi

Setelah model dilatih, Anda dapat:

1. **Input Profil Atlet**: Isi 6 parameter input
2. **Generate Prediksi**: Click tombol prediksi
3. **Lihat Hasil**:
   - Kategori Performa (Tinggi/Sedang/Rendah)
   - Confidence Score per kategori
   - Visualisasi distribusi probabilitas
   - Feature Importance (apa yang paling berpengaruh)

---

## 📈 Workflow Lengkap

```
1. Jalankan Aplikasi
   ↓
2. Generate Data Simulasi (atau input manual)
   ↓
3. Lihat Dashboard untuk overview data
   ↓
4. Menu Prediksi → Train Model
   ↓
5. Lihat akurasi & feature importance
   ↓
6. Input data atlet baru → Prediksi
   ↓
7. Lihat hasil prediksi dengan confidence score
```

---

## 🛠️ Troubleshooting

### Error: "Model belum ditraining"
→ Pastikan Anda sudah klik tombol "🔄 Train Model" di sidebar

### Error: "Minimal 5 data diperlukan"
→ Generate data simulasi atau input minimal 5 data atlet terlebih dahulu

### Akurasi rendah?
→ Akurasi tergantung jumlah dan kualitas data. Semakin banyak data, semakin baik.

---

## 📝 Customization

Anda dapat memodifikasi:

### 1. Jumlah data simulasi
Edit file `generate_data.py`:
```python
df = generate_sample_data(100)  # Ganti 50 dengan jumlah yang diinginkan
```

### 2. Parameter model Random Forest
Edit file `model.py`:
```python
self.model = RandomForestClassifier(
    n_estimators=200,      # Tingkatkan jumlah trees
    max_depth=15,          # Tingkatkan kedalaman
    # ... parameter lainnya
)
```

### 3. Features untuk prediksi
Edit bagian "Buat Prediksi" di `app.py`

---

## 📞 Support

Untuk informasi lebih lanjut tentang Random Forest:
- [Scikit-learn Documentation](https://scikit-learn.org/stable/modules/ensemble.html#random-forests)
- [Random Forest Explained](https://en.wikipedia.org/wiki/Random_forest)

---

**Dibuat dengan ❤️ untuk KONI Sulawesi Barat**
