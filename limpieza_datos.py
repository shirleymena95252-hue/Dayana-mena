import pandas as pd
import streamlit as st

st.title("Limpieza de Datos")
ruta = "https://github.com/shirleymena95252-hue/Dayana-mena/raw/refs/heads/main/las%20mejores%20series"

df = pd.read_csv(ruta)
st.write(df)

st.write(df.info())
         