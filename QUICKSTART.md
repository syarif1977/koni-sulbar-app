# 🚀 Panduan Cepat - Sistem Prediksi Performa Atlet

## Apa yang Sudah Saya Buat?

Saya telah membuat sistem prediksi performa atlet menggunakan **Random Forest** untuk KONI Sulbar dengan fitur:

✅ **Data Simulasi**: 50 atlet dengan data lengkap (nama, umur, tinggi, berat, cabang olahraga, dll)  
✅ **Model ML**: Random Forest dengan 100 decision trees  
✅ **Dashboard**: Visualisasi data atlet real-time  
✅ **Prediksi**: Input profil atlet → dapatkan prediksi kategori performa  
✅ **Feature Importance**: Lihat fitur apa yang paling berpengaruh  

---

## 📂 File-File yang Dibuat

| File | Fungsi |
|------|--------|
| `app.py` | Aplikasi Streamlit utama |
| `model.py` | Class RandomForestModel (train, predict, save) |
| `generate_data.py` | Generate 50 data atlet simulasi |
| `test_model.py` | Script untuk test model |
| `data_atlet.csv` | Database atlet (auto-generated) ✅ Sudah ada |
| `requirements.txt` | Semua dependency yang diperlukan |
| `README.md` | Dokumentasi lengkap |

---

## ⚡ 3 Langkah Menjalankan Aplikasi

### 1️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 2️⃣ Jalankan Aplikasi Streamlit
```bash
streamlit run app.py
```
Aplikasi akan terbuka di browser (biasanya di `http://localhost:8501`)

### 3️⃣ Generate Data & Train Model
- **Sidebar kiri**: Click tombol **"📊 Generate Data Simulasi (50 Atlet)"**
  - ✅ Data sudah tersedia di `data_atlet.csv`
- **Menu**: Pilih **"Prediksi Performa (Random Forest)"**
- **Sidebar**: Click **"🔄 Train Model"**
- Tunggu ± 5-10 detik, model selesai training
- Lihat akurasi & feature importance

---

## 🔮 Cara Membuat Prediksi

1. Setelah model selesai training
2. Isi form dengan data atlet:
   - **Jenis Kelamin**: Laki-laki / Perempuan
   - **Cabang Olahraga**: e.g., Sepak Bola, Basket
   - **Kabupaten**: e.g., Manado, Bitung
   - **Umur**: 15-80 tahun
   - **Tinggi**: 140-220 cm
   - **Berat**: 30-120 kg

3. Click **"🎯 PREDIKSI"**
4. Hasilnya menampilkan:
   - **Kategori**: Tinggi 🟢 / Sedang 🟡 / Rendah 🔴
   - **Confidence Score**: Probabilitas per kategori
   - **Chart**: Visualisasi distribusi prediksi

---

## 📊 Data Simulasi yang Dibuat

Ketika Anda klik "Generate Data Simulasi", sistem membuat 50 atlet dengan:

```
Nama: Acak (25 nama depan × 18 nama belakang)
Umur: 15-35 tahun
Gender: 50% Laki-laki, 50% Perempuan
Cabor: 12 cabang (Sepak Bola, Voli, Basket, Badminton, dll)
Kabupaten: 10 kabupaten Sulbar
Tinggi: Normal distribution (170cm L, 160cm P)
Berat: Berdasarkan BMI sehat
Performa: Tinggi/Sedang/Rendah
```

---

## 🤖 Cara Kerja Model Random Forest

**Input Features:**
- Jenis Kelamin (encoded)
- Cabang Olahraga (encoded)
- Kabupaten (encoded)
- Umur (numeric)
- Tinggi Badan (numeric)
- Berat Badan (numeric)

**Output:**
- Kategori Performa: **Tinggi**, **Sedang**, atau **Rendah**

**Akurasi:**
- Tergantung jumlah data
- Dengan 50 data simulasi: biasanya 70-90%
- Semakin banyak data, semakin akurat

**Feature Importance:**
- Model akan tampilkan fitur apa yang paling berpengaruh
- Contoh: Umur (30%), Berat Badan (25%), Jenis Kelamin (20%), dll

---

## 📈 Menu-Menu Aplikasi

### 1. Dashboard
- Total atlet, gender distribution
- Grafik distribusi cabang olahraga
- Pie chart kategori performa
- Rata-rata umur, tinggi, berat

### 2. Input Data Atlet
- Form untuk input manual (kalau ingin tambah data)
- Kategori performa otomatis dihitung

### 3. Daftar Atlet
- Tabel semua atlet
- Download ke CSV

### 4. Prediksi Performa (Random Forest)
- Train model dari sidebar
- Buat prediksi baru
- Lihat confidence score & visualization

---

## ✨ Fitur Bonus

### Sidebar Tools:
- **Generate Data Simulasi**: 1-click generate 50 atlet
- **Train Model**: 1-click train Random Forest
- **Total Data Counter**: Lihat jumlah data real-time

### Model Management:
- Model auto-saved ke `rf_model.pkl`
- Model auto-loaded next time
- Feature encoders disimpan untuk consistency

---

## 🎯 Contoh Workflow

```
1. Jalankan: streamlit run app.py
   ↓
2. Sidebar: Click "📊 Generate Data Simulasi"
   → ✅ 50 atlet loaded
   ↓
3. Menu Dashboard: Lihat overview data
   ↓
4. Menu Prediksi:
   - Sidebar: "🔄 Train Model"
   - ✅ Model trained (akurasi: 75%)
   - ✅ Feature importance shown
   ↓
5. Isi form prediksi:
   - Jenis Kelamin: Laki-laki
   - Cabor: Sepak Bola
   - Kabupaten: Manado
   - Umur: 20
   - Tinggi: 170
   - Berat: 65
   ↓
6. Click "🎯 PREDIKSI"
   ✅ Result: Kategori = TINGGI 🟢
   ✅ Confidence: Tinggi 70%, Sedang 20%, Rendah 10%
   ✅ Chart & visualization ditampilkan
```

---

## 🛠️ Troubleshooting

| Masalah | Solusi |
|--------|--------|
| Error "Model belum ditraining" | Klik "🔄 Train Model" di sidebar |
| Error "Minimal 5 data diperlukan" | Klik "📊 Generate Data Simulasi" |
| Aplikasi lambat | Tunggu proses training selesai |
| Model accuracy rendah | Normal dengan data sedikit, tambah lebih banyak data |

---

## 📝 File Dependencies

Pastikan semua packages di `requirements.txt` terinstall:
```
streamlit          → Web app framework
pandas             → Data manipulation
matplotlib         → Data visualization
scikit-learn       → Machine learning (Random Forest)
numpy              → Numerical computing
```

---

## 🎓 Pembelajaran

Setelah menjalankan:

1. Lihat **Feature Importance** - fitur apa yang paling penting?
2. Eksperimen dengan **parameter berbeda** - ubah umur, tinggi, berat - prediksi berubah?
3. **Tambah lebih banyak data** - akurasi meningkat?
4. **Coba cabang olahraga berbeda** - hasil prediksi berbeda?

---

## 💡 Tips

✅ Mulai dengan "Generate Data Simulasi" untuk quick demo  
✅ Setiap prediksi akan memberikan confidence score  
✅ Model akan auto-save setelah training  
✅ Anda bisa input data manual dan model akan retrain  
✅ Cabang olahraga dan lokasi tidak harus exact match dengan data training  

---

**Siap? Mari kita jalankan! 🚀**

```bash
cd /workspaces/koni-sulbar-app
pip install -r requirements.txt
streamlit run app.py
```
