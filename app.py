import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Visualisasi Nilai Mahasiswa")

data = {
    "Nama": ["Andi", "Budi", "Citra", "Dewi", "Eka"],
    "Nilai": [78, 85, 90, 88, 76]
}

df = pd.DataFrame(data)

st.subheader("Data Nilai")
st.dataframe(df)

fig, ax = plt.subplots()
ax.bar(df["Nama"], df["Nilai"])
ax.set_xlabel("Nama")
ax.set_ylabel("Nilai")

st.pyplot(fig)
