import pandas as pd
import plotly.express as px
import streamlit as st

st.header('Aplicación de análisis de autos usados')

# Leer los datos
car_data = pd.read_csv('vehicles_us.csv')

# Botón para construir histograma
hist_button = st.button('Construir histograma')

if hist_button:
    st.write('Histograma del odómetro (kilometraje)')
    fig = px.histogram(car_data, x='odometer')
    st.plotly_chart(fig, use_container_width=True)

# Botón para gráfico de dispersión
scatter_button = st.button('Construir gráfico de dispersión')

if scatter_button:
    st.write('Precio vs Kilometraje')
    fig = px.scatter(car_data, x='odometer', y='price')
    st.plotly_chart(fig, use_container_width=True)
    