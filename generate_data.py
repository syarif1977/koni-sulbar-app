import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sample_data(n_samples=50):
    """
    Generate sample athlete data for KONI Sulbar
    
    Parameters:
    - n_samples: jumlah data yang dihasilkan
    
    Returns:
    - DataFrame dengan data simulasi atlet
    """
    
    np.random.seed(42)
    
    # List data
    nama_depan = ["Ahmad", "Budi", "Citra", "Dewi", "Eka", "Fajar", "Gita", "Haris", 
                  "Ira", "Joko", "Kari", "Lina", "Mira", "Niko", "Oma", "Putra", 
                  "Qori", "Rini", "Sandi", "Tina", "Usman", "Vita", "Wayan", "Yuli", "Zara"]
    
    nama_belakang = ["Setiawan", "Rahman", "Wijaya", "Kusuma", "Pratama", "Santoso", 
                     "Gunawan", "Hermawan", "Sutrisno", "Handoko", "Yulianto", "Saputra",
                     "Budiman", "Hidayat", "Purwanto", "Suryanto", "Wijaksono", "Harjono"]
    
    cabang_olahraga = ["Sepak Bola", "Voli", "Basket", "Badminton", "Tenis Meja", 
                       "Atletik", "Renang", "Judo", "Pencak Silat", "Tinju", 
                       "Beladiri Lainnya", "Olahraga Pantai"]
    
    kabupaten = ["Manado", "Bitung", "Tomohon", "Minahasa", "Minahasa Utara", 
                 "Minahasa Selatan", "Minahasa Tenggara", "Bolaang Mongondow", 
                 "Bolaang Mongondow Utara", "Bolaang Mongondow Selatan"]
    
    pelatih = ["Drs. Bambang Suryanto", "Ir. Siti Nurhaliza", "Prof. Andi Wijaya", 
               "Dr. Rendra Kusuma", "Hendy Hermawan, S.Pd", "Silvia Handoko, M.Si",
               "Budi Santoso, S.Or", "Dr. Kris Yulianto", "Muhamad Saputra, S.Pd",
               "Yeni Budiman, S.Kom"]
    
    # Generate data
    data = {
        'Nama Atlet': [],
        'Tanggal Lahir': [],
        'Jenis Kelamin': [],
        'Cabang Olahraga': [],
        'Kabupaten': [],
        'Pelatih': [],
        'Tinggi Badan (cm)': [],
        'Berat Badan (kg)': [],
        'Tahun Bergabung': [],
        'Kategori Performa': []
    }
    
    for i in range(n_samples):
        # Nama Atlet
        nama = np.random.choice(nama_depan) + " " + np.random.choice(nama_belakang)
        
        # Jenis Kelamin
        jk = np.random.choice(["Laki-laki", "Perempuan"])
        
        # Tanggal Lahir (umur 15-35 tahun)
        umur_random = np.random.randint(15, 36)
        tgl_lahir = datetime.now() - timedelta(days=umur_random*365 + np.random.randint(0, 365))
        
        # Cabang Olahraga
        cabor = np.random.choice(cabang_olahraga)
        
        # Kabupaten
        kab = np.random.choice(kabupaten)
        
        # Pelatih
        plt = np.random.choice(pelatih)
        
        # Tinggi Badan
        if jk == "Laki-laki":
            tinggi = np.random.normal(170, 8)  # mean 170, std 8
        else:
            tinggi = np.random.normal(160, 7)  # mean 160, std 7
        tinggi = max(150, min(200, tinggi))  # Limit 150-200
        
        # Berat Badan
        bmi_random = np.random.uniform(18.5, 25)  # Healthy BMI range
        berat = (bmi_random * (tinggi/100)**2)
        berat = max(40, min(100, berat))  # Limit 40-100
        
        # Tahun Bergabung
        tahun = np.random.randint(2015, 2024)
        
        # Kategori Performa (berdasarkan faktor umur, BMI, dan random)
        umur = (datetime.now() - tgl_lahir).days // 365
        bmi = berat / (tinggi/100)**2
        
        score_performa = (
            (1.0 if 18.5 <= bmi <= 24.9 else 0.5) +  # BMI score
            (1.0 if 18 <= umur <= 30 else 0.5) +       # Age score
            np.random.uniform(0, 1)                     # Random factor
        )
        
        if score_performa >= 1.8:
            kategori = "Tinggi"
        elif score_performa >= 1.2:
            kategori = "Sedang"
        else:
            kategori = "Rendah"
        
        # Append data
        data['Nama Atlet'].append(nama)
        data['Tanggal Lahir'].append(tgl_lahir.strftime('%Y-%m-%d'))
        data['Jenis Kelamin'].append(jk)
        data['Cabang Olahraga'].append(cabor)
        data['Kabupaten'].append(kab)
        data['Pelatih'].append(plt)
        data['Tinggi Badan (cm)'].append(round(tinggi, 1))
        data['Berat Badan (kg)'].append(round(berat, 1))
        data['Tahun Bergabung'].append(tahun)
        data['Kategori Performa'].append(kategori)
    
    return pd.DataFrame(data)


if __name__ == "__main__":
    # Generate dan simpan data simulasi
    df = generate_sample_data(50)
    df.to_csv('data_atlet.csv', index=False)
    print(f"✅ Data simulasi berhasil dibuat: {len(df)} atlet")
    print("\nSample data (5 baris pertama):")
    print(df.head())
    print("\nDistribusi Kategori Performa:")
    print(df['Kategori Performa'].value_counts())
