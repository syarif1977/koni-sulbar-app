import streamlit as st
import pandas as pd
import os
from datetime import datetime
import matplotlib.pyplot as plt

st.set_page_config(page_title="KONI Sulbar", layout="wide")

st.title("📊 Sistem Pendataan Cabang Olahraga")
st.subheader("KONI Sulawesi Barat")

FILE_NAME = "data_atlet.csv"

# Buat file jika belum ada
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=[
        "Nama Atlet", "Tanggal Lahir", "Jenis Kelamin",
        "Cabang Olahraga", "Kabupaten", "Pelatih"
    ])
    df.to_csv(FILE_NAME, index=False)

df = pd.read_csv(FILE_NAME)

menu = st.sidebar.selectbox("Menu", [
    "Dashboard",
    "Input Data Atlet",
    "Daftar Atlet"
])

# ================= DASHBOARD =================
if menu == "Dashboard":
    st.header("📈 Dashboard Statistik")

    if df.empty:
        st.warning("Belum ada data atlet.")
    else:
        total_atlet = len(df)
        st.metric("Total Atlet Terdaftar", total_atlet)

        cabang_count = df["Cabang Olahraga"].value_counts()

        fig, ax = plt.subplots()
        cabang_count.plot(kind="bar", ax=ax)
        plt.xticks(rotation=45)
        st.pyplot(fig)

# ================= INPUT DATA =================
elif menu == "Input Data Atlet":
    st.header("📝 Form Input Atlet")

    with st.form("form_atlet"):
        nama = st.text_input("Nama Atlet")
        tgl_lahir = st.date_input("Tanggal Lahir")
        jk = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"])
        cabor = st.text_input("Cabang Olahraga")
        kabupaten = st.text_input("Kabupaten")
        pelatih = st.text_input("Nama Pelatih")

        submit = st.form_submit_button("Simpan")

        if submit:
            new_data = pd.DataFrame([{
                "Nama Atlet": nama,
                "Tanggal Lahir": tgl_lahir,
                "Jenis Kelamin": jk,
                "Cabang Olahraga": cabor,
                "Kabupaten": kabupaten,
                "Pelatih": pelatih
            }])

            df = pd.concat([df, new_data], ignore_index=True)
            df.to_csv(FILE_NAME, index=False)

            st.success("Data berhasil disimpan!")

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
