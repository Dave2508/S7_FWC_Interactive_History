import pandas as pd
import plotly.graph_objects as go  # Importación de plotly.graph_objects como go
import streamlit as st

# Leer los datos del archivo CSV
fwc_df = pd.read_csv(
    '/Users/dave/Documents/Tripleten/S7-Project/S7_FWC_Interactive_History/fifa_world_cup_all_matches_1930_2026.csv')

# Crear un botón en la aplicación Streamlit
hist_button = st.button('Construir histograma')

# Lógica a ejecutar cuando se hace clic en el botón
if hist_button:
    # Escribir un mensaje en la aplicación
    st.write('Creación de un histograma para el Top 10 de selecciones con más partidos ganados en Copas del Mundo')

    # Obtener las 10 selecciones con más partidos ganados
    # Se excluyen los partidos que terminaron empatados
    top_10 = fwc_df.loc[fwc_df['winner'] !=
                        'Draw', 'winner'].value_counts().head(10)

    # Crear un gráfico de barras con Plotly
    fig = go.Figure(data=[
        go.Bar(x=top_10.index, y=top_10.values)
    ])

    # Personalizar el gráfico
    fig.update_layout(
        title='Top 10 de selecciones con más partidos ganados en Copas del Mundo',
        xaxis_title='Selección',
        yaxis_title='Número de partidos ganados'
    )

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)
