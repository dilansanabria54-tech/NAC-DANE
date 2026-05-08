import streamlit as st
import pandas as pd

# Título
st.title("Nacimientos en Colombia en los Últimos 10 años segun datos del DANE")

# Descripción
st.write("Este gráfico muestra el número de nacimientos en Colombia en los últimos 10 años, con datos del DANE.")

# Datos
data = {
    "Año": [2016,2017,2018,2019,2020,2021,2022,2023,2024,2025],
    "Nacimientos": [647521,656704,649115,642660,629402,616914,573625,515549,453901,433678]
}

# Crear DataFrame
df = pd.DataFrame(data)

# Poner año como índice
df = df.set_index("Año")

# Mostrar tabla
st.subheader("Datos")
st.write(df)

# Gráfico de líneas
st.subheader("Gráfico de nacimientos")
st.line_chart(df)

# Fuente
st.write("Fuente: DANE")
st.write("https://www.dane.gov.co/index.php/estadisticas-por-tema/salud/nacimientos-y-defunciones/nacimientos   ")