import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Dashboard ETL", layout="wide")

st.title("Dashboard interactivo del proyecto de ingeniería de datos")
st.write("Visualización de datos procesados por el pipeline ETL")

# Cargar datos procesados
df = pd.read_csv("data/processed/amazon_reviews_clean.csv")

st.subheader("Vista previa de los datos")
st.dataframe(df.head())

st.subheader("Información general")
st.write("Filas y columnas:", df.shape)

# Ejemplo: si existe columna score
if "review/score" in df.columns:
    min_score = int(df["review/score"].min())
    max_score = int(df["review/score"].max())

    score_range = st.sidebar.slider(
        "Selecciona rango de score",
        min_score,
        max_score,
        (min_score, max_score)
    )

    df_filtered = df[
        (df["review/score"] >= score_range[0]) &
        (df["review/score"] <= score_range[1])
    ]
else:
    df_filtered = df.copy()

st.subheader("Datos filtrados")
st.dataframe(df_filtered.head())

# KPI ejemplo
col1, col2 = st.columns(2)
col1.metric("Total de registros", len(df_filtered))

if "review/score" in df_filtered.columns:
    col2.metric("Promedio score", round(df_filtered["review/score"].mean(), 2))

# Gráfico ejemplo
if "review/score" in df_filtered.columns:
    fig = px.histogram(
        df_filtered,
        x="review/score",
        title="Distribución de calificaciones"
    )
    st.plotly_chart(fig, use_container_width=True)
