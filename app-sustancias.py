import  streamlit as st
import pandas as pd 

ruta = 'data/sustancias_psicoactivas.xlsx'
df = pd.read_excel(ruta)

st.dataframe((df))