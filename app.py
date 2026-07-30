import streamlit as st
from datetime import datetime


# Tetapan halaman
st.set_page_config(
    page_title="Profil Thanaasilan",
    page_icon="🎓"
)


# Bahagian profil di sidebar
st.sidebar.title("Profil Saya")

st.sidebar.write("**Nama:**")
st.sidebar.write("THANAASILAN")

st.sidebar.write("**Nombor Matrik:**")
st.sidebar.write("18DIT24F1128")

st.sidebar.write("**Kelas:**")
st.sidebar.write("DIT5A_18DIT24F1128_THANAASILAN")

st.sidebar.write("**Bidang Pengajian:**")
st.sidebar.write("Diploma Teknologi Maklumat")

st.sidebar.write("**Hobi:**")
st.sidebar.write("Mendengar muzik dan mempelajari teknologi")


# Tajuk aplikasi
st.title("Selamat Datang ke Aplikasi Saya 👋")

st.header("Pengenalan Diri")

st.write("""
Hai! Nama saya **Thanaasilan**.

Saya merupakan pelajar Diploma Teknologi Maklumat.
Aplikasi ini dibangunkan menggunakan Python dan Streamlit.
""")


# Elemen visual
st.subheader("Bidang Teknologi yang Saya Minati")

st.bar_chart({
    "Tahap Minat": {
        "Programming": 85,
        "Web Design": 75,
        "Database": 70
    }
})


st.divider()


# Bahagian interaktif
st.header("🎂 Kalkulator Umur")

st.write(
    "Masukkan tahun kelahiran dan pilih sama ada hari lahir anda "
    "sudah berlalu pada tahun ini."
)


# Menggunakan dua kolum
kolum1, kolum2 = st.columns(2)

tahun_semasa = datetime.now().year

with kolum1:
    tahun_lahir = st.number_input(
        "Tahun kelahiran",
        min_value=1900,
        max_value=tahun_semasa,
        value=2005,
        step=1
    )

with kolum2:
    status_hari_lahir = st.selectbox(
        "Adakah hari lahir anda sudah berlalu tahun ini?",
        ["Ya", "Belum"]
    )


# Input tambahan
nama_pengguna = st.text_input(
    "Masukkan nama anda",
    placeholder="Contoh: Thanaasilan"
)


# Butang untuk mengira umur
if st.button("Kira Umur"):

    umur = tahun_semasa - tahun_lahir

    if status_hari_lahir == "Belum":
        umur = umur - 1

    if nama_pengguna == "":
        st.warning("Sila masukkan nama anda.")

    else:
        st.success(
            f"Hai {nama_pengguna}! Umur anda ialah "
            f"{umur} tahun."
        )

        if umur < 13:
            st.info("Anda berada dalam kategori kanak-kanak.")

        elif umur < 18:
            st.info("Anda berada dalam kategori remaja.")

        elif umur < 60:
            st.info("Anda berada dalam kategori dewasa.")

        else:
            st.info("Anda berada dalam kategori warga emas.")


st.divider()

st.caption(
    "Aplikasi ini dibangunkan oleh Thanaasilan."
)