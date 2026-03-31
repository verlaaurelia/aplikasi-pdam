import streamlit as st
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# ================= LOGIN SYSTEM =================
if "login" not in st.session_state:
    st.session_state.login = False
if "role" not in st.session_state:
    st.session_state.role = ""

st.title("Aplikasi Clustering PDAM")

# LOGIN
if not st.session_state.login:
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "123":
            st.session_state.login = True
            st.session_state.role = "Admin"
        elif username == "operator" and password == "123":
            st.session_state.login = True
            st.session_state.role = "Operator"
        else:
            st.error("Username / Password salah")

# ================= MENU SETELAH LOGIN =================
if st.session_state.login:

    st.success(f"Login sebagai {st.session_state.role}")

    menu = st.sidebar.selectbox("Menu", [
        "Upload Data",
        "Proses Cluster",
        "Lihat Hasil",
        "Logout"
    ])

    # ================= UPLOAD =================
    if menu == "Upload Data":
        file = st.file_uploader("Upload Data Excel", type=["xlsx"])

        if file:
            df = pd.read_excel(file)
            st.session_state.df = df
            st.write("Data Berhasil Diupload")
            st.dataframe(df)

    # ================= PROSES CLUSTER =================
    elif menu == "Proses Cluster":
        if "df" in st.session_state:

            df = st.session_state.df

            X = df[['TOTAL','DENDA','PEMAKAIAN ( m3)']]

            scaler = MinMaxScaler()
            X_scaled = scaler.fit_transform(X)

            kmeans = KMeans(n_clusters=3)
            df['cluster'] = kmeans.fit_predict(X_scaled)

            # Label
            def label_cluster(x):
                if x == 0:
                    return "Rendah"
                elif x == 2:
                    return "Sedang"
                else:
                    return "Tinggi"

            df['kategori'] = df['cluster'].apply(label_cluster)

            st.session_state.df = df
            st.success("Clustering selesai!")

        else:
            st.warning("Upload data dulu!")

    # ================= LIHAT HASIL =================
    elif menu == "Lihat Hasil":
        if "df" in st.session_state:

            df = st.session_state.df

            st.write("Hasil Clustering")
            st.dataframe(df)

            # Grafik
            fig, ax = plt.subplots()
            ax.scatter(df['TOTAL'], df['PEMAKAIAN ( m3)'], c=df['cluster'])
            ax.set_xlabel("Total")
            ax.set_ylabel("Pemakaian")
            st.pyplot(fig)

        else:
            st.warning("Belum ada data!")

    # ================= LOGOUT =================
    elif menu == "Logout":
        st.session_state.login = False
        st.session_state.role = ""
        st.rerun()