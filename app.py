import streamlit as st
import pandas as pd
import os
from datetime import datetime
import matplotlib.pyplot as plt
from model import RandomForestModel
from generate_data import generate_sample_data

st.set_page_config(page_title="KONI Sulbar", layout="wide")

st.title("📊 Sistem Pendataan Cabang Olahraga")
st.subheader("KONI Sulawesi Barat")

FILE_NAME = "data_atlet.csv"

# Buat file jika belum ada
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=[
        "Nama Atlet", "Tanggal Lahir", "Jenis Kelamin",
        "Cabang Olahraga", "Kabupaten", "Pelatih", "Tinggi Badan (cm)",
        "Berat Badan (kg)", "Tahun Bergabung", "Kategori Performa"
    ])
    df.to_csv(FILE_NAME, index=False)

df = pd.read_csv(FILE_NAME)

menu = st.sidebar.selectbox("Menu", [
    "Dashboard",
    "Input Data Atlet",
    "Daftar Atlet",
    "Prediksi Performa (Random Forest)"
])

# ================= SIDEBAR - GENERATE SAMPLE DATA =================
st.sidebar.markdown("---")
st.sidebar.subheader("🔧 Utilitas Data")

if st.sidebar.button("📊 Generate Data Simulasi (50 Atlet)", key="gen_sample"):
    with st.spinner("Generating sample data..."):
        sample_df = generate_sample_data(50)
        sample_df.to_csv(FILE_NAME, index=False)
        st.success("✅ Data simulasi berhasil dibuat! (50 atlet)")
        st.balloons()
        # Reload page
        st.rerun()

# ================= DASHBOARD =================
if menu == "Dashboard":
    st.header("📈 Dashboard Statistik")

    if df.empty:
        st.warning("Belum ada data atlet.")
    else:
        # Reload data
        df = pd.read_csv(FILE_NAME)
        
        total_atlet = len(df)
        
        # Key metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("👥 Total Atlet", total_atlet)
        
        with col2:
            if "Jenis Kelamin" in df.columns:
                laki = len(df[df["Jenis Kelamin"] == "Laki-laki"])
                st.metric("👨 Laki-laki", laki)
        
        with col3:
            if "Jenis Kelamin" in df.columns:
                perempuan = len(df[df["Jenis Kelamin"] == "Perempuan"])
                st.metric("👩 Perempuan", perempuan)
        
        with col4:
            if "Cabang Olahraga" in df.columns:
                cabor_unique = df["Cabang Olahraga"].nunique()
                st.metric("🏅 Cabang Olahraga", cabor_unique)
        
        st.markdown("---")
        
        # Charts
        chart_col1, chart_col2 = st.columns(2)
        
        with chart_col1:
            if "Cabang Olahraga" in df.columns and not df["Cabang Olahraga"].empty:
                st.subheader("📊 Distribusi Cabang Olahraga")
                cabang_count = df["Cabang Olahraga"].value_counts()
                
                fig, ax = plt.subplots(figsize=(10, 6))
                cabang_count.plot(kind="barh", ax=ax, color='steelblue')
                ax.set_xlabel("Jumlah Atlet")
                ax.set_title("Atlet per Cabang Olahraga")
                st.pyplot(fig)
        
        with chart_col2:
            if "Kategori Performa" in df.columns:
                st.subheader("🎯 Distribusi Kategori Performa")
                performa_count = df["Kategori Performa"].value_counts()
                
                fig, ax = plt.subplots(figsize=(8, 6))
                colors_pie = ['#51cf66', '#ffd93d', '#ff6b6b']
                ax.pie(performa_count, labels=performa_count.index, autopct='%1.1f%%', 
                       colors=colors_pie, startangle=90)
                ax.set_title("Kategori Performa Atlet")
                st.pyplot(fig)
        
        st.markdown("---")
        
        # Statistik Lanjutan
        if "Umur" not in df.columns and "Tanggal Lahir" in df.columns:
            df["Umur"] = (pd.Timestamp.now() - pd.to_datetime(df["Tanggal Lahir"])).dt.days // 365
        
        stat_col1, stat_col2, stat_col3 = st.columns(3)
        
        with stat_col1:
            if "Umur" in df.columns:
                avg_umur = df["Umur"].mean()
                st.metric("📅 Rata-rata Umur", f"{avg_umur:.1f} tahun")
        
        with stat_col2:
            if "Tinggi Badan (cm)" in df.columns:
                avg_tinggi = df["Tinggi Badan (cm)"].mean()
                st.metric("📏 Rata-rata Tinggi", f"{avg_tinggi:.1f} cm")
        
        with stat_col3:
            if "Berat Badan (kg)" in df.columns:
                avg_berat = df["Berat Badan (kg)"].mean()
                st.metric("⚖️ Rata-rata Berat", f"{avg_berat:.1f} kg")
        
        # Kabupaten distribution
        if "Kabupaten" in df.columns:
            st.subheader("🗺️ Distribusi per Kabupaten")
            kabupaten_count = df["Kabupaten"].value_counts()
            
            fig, ax = plt.subplots(figsize=(10, 5))
            kabupaten_count.plot(kind="bar", ax=ax, color='steelblue')
            ax.set_xlabel("Kabupaten")
            ax.set_ylabel("Jumlah Atlet")
            ax.set_title("Atlet per Kabupaten")
            plt.xticks(rotation=45, ha='right')
            st.pyplot(fig)

# ================= INPUT DATA =================
elif menu == "Input Data Atlet":
    st.header("📝 Form Input Atlet")

    with st.form("form_atlet"):
        col1, col2 = st.columns(2)
        
        with col1:
            nama = st.text_input("Nama Atlet")
            tgl_lahir = st.date_input("Tanggal Lahir")
            jk = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"])
        
        with col2:
            cabor = st.text_input("Cabang Olahraga")
            kabupaten = st.text_input("Kabupaten")
            pelatih = st.text_input("Nama Pelatih")
        
        col3, col4, col5 = st.columns(3)
        
        with col3:
            tinggi = st.number_input("Tinggi Badan (cm)", min_value=140, max_value=220, value=170)
        
        with col4:
            berat = st.number_input("Berat Badan (kg)", min_value=30, max_value=120, value=65)
        
        with col5:
            tahun = st.number_input("Tahun Bergabung", min_value=2010, max_value=2024, value=2024)

        submit = st.form_submit_button("Simpan")

        if submit:
            # Hitung kategori performa berdasarkan data
            umur = (datetime.now().date() - tgl_lahir).days // 365
            bmi = berat / (tinggi/100)**2
            
            score_performa = (
                (1.0 if 18.5 <= bmi <= 24.9 else 0.5) +
                (1.0 if 18 <= umur <= 30 else 0.5) +
                0.5
            )
            
            if score_performa >= 1.8:
                kategori = "Tinggi"
            elif score_performa >= 1.2:
                kategori = "Sedang"
            else:
                kategori = "Rendah"
            
            new_data = pd.DataFrame([{
                "Nama Atlet": nama,
                "Tanggal Lahir": str(tgl_lahir),
                "Jenis Kelamin": jk,
                "Cabang Olahraga": cabor,
                "Kabupaten": kabupaten,
                "Pelatih": pelatih,
                "Tinggi Badan (cm)": tinggi,
                "Berat Badan (kg)": berat,
                "Tahun Bergabung": tahun,
                "Kategori Performa": kategori
            }])

            df = pd.concat([df, new_data], ignore_index=True)
            df.to_csv(FILE_NAME, index=False)

            st.success(f"✅ Data berhasil disimpan! (Kategori: {kategori})")

# ================= DAFTAR ATLET =================
elif menu == "Daftar Atlet":
    st.header("📋 Daftar Atlet")

    if df.empty:
        st.warning("Belum ada data.")
    else:
        st.dataframe(df)

        st.download_button(
            label="Download Data Excel",
            data=df.to_csv(index=False),
            file_name="data_atlet_koni_sulbar.csv",
            mime="text/csv"
        )

# ================= PREDIKSI RANDOM FOREST =================
elif menu == "Prediksi Performa (Random Forest)":
    st.header("🤖 Prediksi Performa Atlet - Random Forest")
    
    if df.empty:
        st.error("⚠️ Belum ada data atlet. Silakan:")
        st.write("1. Click tombol **'📊 Generate Data Simulasi'** di sidebar, ATAU")
        st.write("2. Input data atlet secara manual di menu **'Input Data Atlet'**")
    else:
        st.write("Gunakan Random Forest untuk memprediksi kategori performa atlet berdasarkan data historis.")
        
        # Initialize session state
        if 'rf_model' not in st.session_state:
            st.session_state.rf_model = RandomForestModel(task_type='classification')
        
        if 'model_trained' not in st.session_state:
            st.session_state.model_trained = False
        
        # Sidebar untuk model training
        with st.sidebar:
            st.subheader("⚙️ Konfigurasi Model")
            
            st.info(f"📊 Total data: {len(df)} atlet")
            
            if st.button("🔄 Train Model", key="train_btn"):
                with st.spinner("Sedang melatih model..."):
                    try:
                        df_model = df.copy()
                        
                        # Prepare data for training
                        categorical_cols = ["Jenis Kelamin", "Cabang Olahraga", "Kabupaten"]
                        
                        # Convert date to numeric
                        if "Tanggal Lahir" in df_model.columns:
                            df_model["Umur"] = (pd.Timestamp.now() - pd.to_datetime(df_model["Tanggal Lahir"])).dt.days // 365
                            df_model = df_model.drop("Tanggal Lahir", axis=1)
                        
                        # Drop non-numeric columns except categorical
                        df_model = df_model.drop(["Nama Atlet", "Pelatih", "Tahun Bergabung"], axis=1, errors='ignore')
                        
                        # Ensure we have enough data
                        if len(df_model) < 5:
                            st.warning("❌ Minimal 5 data diperlukan untuk training model.")
                        else:
                            metrics = st.session_state.rf_model.train(
                                df_model,
                                target_column="Kategori Performa",
                                categorical_columns=categorical_cols,
                                test_size=0.2
                            )
                            
                            st.session_state.model_trained = True
                            st.success("✅ Model berhasil dilatih!")
                            
                            # Display metrics
                            st.metric("📈 Akurasi Model", f"{metrics['accuracy']:.2%}")
                            st.write(f"**Training Data:** {metrics['train_size']} samples")
                            st.write(f"**Testing Data:** {metrics['test_size']} samples")
                            
                            # Feature Importance
                            st.subheader("📊 Feature Importance")
                            importance_df = st.session_state.rf_model.get_feature_importance(top_n=8)
                            
                            fig, ax = plt.subplots(figsize=(8, 5))
                            ax.barh(importance_df['feature'], importance_df['importance'], color='steelblue')
                            ax.set_xlabel("Importance Score")
                            ax.set_title("Fitur-Fitur yang Paling Berpengaruh")
                            st.pyplot(fig)
                    
                    except Exception as e:
                        st.error(f"❌ Error saat training: {str(e)}")
        
        # Main content untuk prediksi
        st.subheader("🔮 Buat Prediksi Performa Baru")
        
        if st.session_state.model_trained:
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                jk = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"], key="pred_jk")
            
            with col2:
                cabor = st.text_input("Cabang Olahraga", key="pred_cabor", value="Sepak Bola")
            
            with col3:
                kabupaten = st.text_input("Kabupaten", key="pred_kab", value="Manado")
            
            with col4:
                umur = st.number_input("Umur (tahun)", min_value=5, max_value=80, value=22, key="pred_umur")
            
            col5, col6, col7, col8 = st.columns(4)
            
            with col5:
                tinggi = st.number_input("Tinggi (cm)", min_value=140, max_value=220, value=170, key="pred_tinggi")
            
            with col6:
                berat = st.number_input("Berat (kg)", min_value=30, max_value=120, value=65, key="pred_berat")
            
            with col7:
                st.write("  ")  # spacing
            
            with col8:
                st.write("  ")  # spacing
                if st.button("🎯 PREDIKSI", key="predict_btn", use_container_width=True):
                    try:
                        prediction_data = {
                            "Jenis Kelamin": jk,
                            "Cabang Olahraga": cabor,
                            "Kabupaten": kabupaten,
                            "Umur": umur,
                            "Tinggi Badan (cm)": tinggi,
                            "Berat Badan (kg)": berat
                        }
                        
                        prediction = st.session_state.rf_model.predict(prediction_data)
                        
                        # Get probabilities
                        proba = st.session_state.rf_model.predict_proba(prediction_data)
                        
                        # Display results
                        st.markdown("---")
                        result_col1, result_col2 = st.columns(2)
                        
                        with result_col1:
                            # Prediction result
                            color_map = {
                                "Tinggi": "🟢",
                                "Sedang": "🟡",
                                "Rendah": "🔴"
                            }
                            color = color_map.get(prediction, "⚪")
                            st.markdown(f"## {color} Prediksi: **{prediction}**")
                            st.write(f"**Interpretasi:** Atlet dengan profil ini diprediksi memiliki kategori performa **{prediction}**")
                        
                        with result_col2:
                            # Confidence
                            st.write("### 📊 Tingkat Kepercayaan")
                            categories = ["Rendah", "Sedang", "Tinggi"]
                            confidences = []
                            for i, cat in enumerate(categories):
                                if i < len(proba):
                                    confidences.append(proba[i])
                            
                            if len(confidences) == 3:
                                col_r, col_s, col_t = st.columns(3)
                                with col_r:
                                    st.metric("Rendah", f"{confidences[0]:.1%}")
                                with col_s:
                                    st.metric("Sedang", f"{confidences[1]:.1%}")
                                with col_t:
                                    st.metric("Tinggi", f"{confidences[2]:.1%}")
                        
                        # Visualization
                        st.markdown("---")
                        st.write("### 📈 Distribusi Prediksi")
                        fig, ax = plt.subplots(figsize=(10, 5))
                        colors_chart = ['#ff6b6b', '#ffd93d', '#51cf66']
                        ax.bar(["Rendah", "Sedang", "Tinggi"], confidences, color=colors_chart)
                        ax.set_ylabel("Probabilitas")
                        ax.set_title("Distribusi Prediksi Kategori Performa")
                        ax.set_ylim([0, 1])
                        for i, v in enumerate(confidences):
                            ax.text(i, v + 0.02, f'{v:.1%}', ha='center', fontweight='bold')
                        st.pyplot(fig)
                        
                    except Exception as e:
                        st.error(f"❌ Error saat prediksi: {str(e)}")
        else:
            st.info("📌 Silakan click tombol **'🔄 Train Model'** di sidebar untuk melatih model terlebih dahulu.")
