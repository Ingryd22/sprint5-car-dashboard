import pandas as pd
import plotly.express as px
import streamlit as st


car_data = pd.read_csv('vehicles_us.csv')

st.header('Dashboard de anúncios de carros')

st.write('Este aplicativo mostra uma análise simples dos anúncios de vendas de carros.')

hist_button = st.button('Criar histograma')

if hist_button:
    st.write('Histograma da quilometragem dos carros')
    fig = px.histogram(car_data, x='odometer')
    st.plotly_chart(fig, use_container_width=True)

scatter_button = st.button('Criar gráfico de dispersão')

if scatter_button:
    st.write('Relação entre quilometragem e preço')
    fig = px.scatter(car_data, x='odometer', y='price')
    st.plotly_chart(fig, use_container_width=True)