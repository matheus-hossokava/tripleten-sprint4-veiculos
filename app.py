from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="Anúncios de veículos", layout="wide")


@st.cache_data
def load_data():
    return pd.read_csv(Path(__file__).parent / "vehicles_us.csv")


car_data = load_data()
st.header("Anúncios de veículos nos Estados Unidos")
st.write("Explore a quilometragem e os preços dos veículos anunciados.")

vehicle_types = st.multiselect(
    "Filtrar por tipo de veículo",
    options=sorted(car_data["type"].dropna().unique()),
)
filtered_data = car_data
if vehicle_types:
    filtered_data = car_data[car_data["type"].isin(vehicle_types)]

col1, col2, col3 = st.columns(3)
col1.metric("Anúncios selecionados", f"{len(filtered_data):,}".replace(",", "."))
col2.metric("Preço mediano (US$)", f"{filtered_data['price'].median():,.0f}")
col3.metric("Quilometragem mediana (milhas)", f"{filtered_data['odometer'].median():,.0f}")

st.caption(
    "A coluna odometer usa milhas. Registros sem quilometragem são excluídos "
    "dos gráficos, sem preencher os valores ausentes."
)
chart_data = filtered_data.dropna(subset=["odometer", "price"])
st.write(f"Registros disponíveis para os gráficos: {len(chart_data):,}.")

if st.checkbox("Criar histograma de quilometragem"):
    st.subheader("Distribuição da quilometragem")
    histogram = px.histogram(
        chart_data,
        x="odometer",
        nbins=60,
        labels={"odometer": "Quilometragem (milhas)"},
    )
    histogram.update_layout(yaxis_title="Quantidade de anúncios")
    st.plotly_chart(histogram, width="stretch")

if st.checkbox("Criar gráfico de dispersão de preço e quilometragem"):
    st.subheader("Preço anunciado e quilometragem")
    scatter = px.scatter(
        chart_data,
        x="odometer",
        y="price",
        opacity=0.35,
        hover_data=["model", "model_year", "condition"],
        labels={"odometer": "Quilometragem (milhas)", "price": "Preço (US$)"},
        render_mode="webgl",
    )
    st.plotly_chart(scatter, width="stretch")

if st.checkbox("Exibir os dados selecionados"):
    st.dataframe(filtered_data, hide_index=True, width="stretch")
