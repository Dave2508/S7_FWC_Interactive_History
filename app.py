import pandas as pd
import plotly.graph_objects as go  # Importación de plotly.graph_objects como go
import streamlit as st
from pathlib import Path
from encabezado import mostrar_encabezado

# Obtener la ruta del CSV desde el directorio del proyecto
csv_path = Path(__file__).with_name('fifa_world_cup_all_matches_1930_2026.csv')

# Cargar el conjunto de datos
fwc_df = pd.read_csv(csv_path)

mostrar_encabezado()

# Introducción de la aplicación
st.html("""
<div style="
    text-align: center;
    padding: 10px 25px 20px 25px;
    font-family: 'Montserrat', sans-serif;
">
    <h2 style="
        font-size: 26px;
        font-weight: 700;
        margin-bottom: 12px;
    ">
        🌎 Un recorrido por la historia de los mundiales
    </h2>

    <p style="
        font-size: 17px;
        line-height: 1.8;
        font-weight: 400;
    ">
        Explora la historia de la Copa Mundial de la FIFA desde
        <strong style="color: #39A9FF;">1930 hasta 2026</strong>
        a través de gráficos interactivos y estadísticas históricas.
        Descubre cuáles han sido las selecciones más ganadoras,
        compara su rendimiento ofensivo y defensivo y conoce
        algunas de las curiosidades del torneo de fútbol
        más importante del mundo.
    </p>
</div>
""")

# Separador
st.divider()

# Instrucciones para el usuario
st.subheader("📊 Explora las estadísticas")

st.write(
    "Selecciona una o varias de las siguientes opciones "
    "para visualizar los gráficos interactivos."
)

# crear una casilla de verificación
build_histogram = st.checkbox(
    '🏆 Top 10 de selecciones con más partidos ganados')
build_scatter = st.checkbox(
    '⚽ Rendimiento ofensivo y defensivo por selección')

# Lógica a ejecutar cuando se hace elige opción histograma
if build_histogram:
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

# Lógica a ejecutar cuando se hace elige opción histograma
if build_scatter:

    # Escribir un mensaje en la aplicación
    st.write(
        'Creación de un diagrama de dispersión Rendimiento ofensivo vs defensivo por selección')

    # Seleccionar partidos con marcador disponible
    matches = fwc_df.dropna(
        subset=['fulltime_score_team1', 'fulltime_score_team2']
    )

    # Obtener estadísticas del equipo 1
    team1 = matches[['team1',
                    'fulltime_score_team1',
                     'fulltime_score_team2']].copy()

    team1.columns = ['team', 'goals_for', 'goals_against']

    # Obtener estadísticas del equipo 2
    team2 = matches[['team2',
                    'fulltime_score_team2',
                     'fulltime_score_team1']].copy()

    team2.columns = ['team', 'goals_for', 'goals_against']

    # Unificar ambos DataFrames
    teams = pd.concat([team1, team2], ignore_index=True)

    # Calcular estadísticas por selección
    team_stats = teams.groupby('team').agg(
        goals_for=('goals_for', 'mean'),
        goals_against=('goals_against', 'mean'),
        matches=('team', 'size')
    ).reset_index()

    # Filtrar selecciones con al menos 10 partidos
    team_stats = team_stats[team_stats['matches'] >= 10]

    fig = go.Figure(data=[
        go.Scatter(
            x=team_stats['goals_for'],
            y=team_stats['goals_against'],
            mode='markers',
            text=team_stats['team'],
            marker=dict(
                size=12,
                color=team_stats['matches'],
                colorscale='Viridis',
                showscale=True,
                colorbar=dict(title='Partidos')
            )
        )
    ])

    fig.update_layout(
        title='Rendimiento ofensivo y defensivo por selección',
        xaxis_title='Promedio de goles anotados',
        yaxis_title='Promedio de goles recibidos',
        template='plotly_white'
    )

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, use_container_width=True)
