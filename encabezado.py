from pathlib import Path
from base64 import b64encode
import streamlit as st


def mostrar_encabezado():

    # Cargar imagen de fondo
    fondo = Path(__file__).with_name("mundial.png")
    imagen = b64encode(fondo.read_bytes()).decode("ascii")

    html = """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800;900&family=Montserrat:wght@500;600;700&display=swap');

    /* Contenedor principal */
    .fwc-banner {
        container-type: inline-size;
        background: #095694 url(data:image/png;base64,IMAGEN)
                    center / cover no-repeat;
        border-radius: 16px;
        overflow: hidden;
        margin-bottom: 1rem;
        width: 100%;
    }

    /* Centrado horizontal y vertical */
    .fwc-texto {
        aspect-ratio: 3 / 1;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        text-align: center;
        gap: 1.2cqw;
        background: linear-gradient(
            90deg,
            transparent 20%,
            rgba(0, 45, 90, 0.55) 50%,
            transparent 80%
        );
    }

    /* Periodo histórico */
    .fwc-texto span {
        color: #FFD700;
        font-family: 'Montserrat', sans-serif;
        font-size: 1.8cqw;
        font-weight: 700;
        letter-spacing: 0.15em;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.5);
    }

    /* Título principal */
    .fwc-banner .fwc-texto h1 {
        color: #FFFFFF;
        font-family: 'Barlow Condensed', sans-serif;
        font-size: 4.8cqw;
        font-weight: 900;
        line-height: 1;
        letter-spacing: 0.01em;
        text-align: center;
        white-space: nowrap;
        margin: 0;
        padding: 0;
        text-shadow: 3px 4px 10px rgba(0,0,0,0.5);
    }

    /* Subtítulo */
    .fwc-texto strong {
        color: #FFFFFF;
        font-family: 'Montserrat', sans-serif;
        font-size: 1.4cqw;
        font-weight: 600;
        text-align: center;
        white-space: nowrap;
        text-shadow: 2px 2px 6px rgba(0,0,0,0.5);
    }

    /* Adaptación para dispositivos móviles */
    @container (max-width: 600px) {
        .fwc-texto {
            aspect-ratio: 1.75;
            gap: 2.5cqw;
            background: rgba(0, 45, 90, 0.55);
        }

        .fwc-banner .fwc-texto h1 {
            font-size: 8cqw;
        }

        .fwc-texto span {
            font-size: 3.5cqw;
        }

        .fwc-texto strong {
            font-size: 3cqw;
            white-space: normal;
            max-width: 85%;
        }
    }
    </style>

    <header class="fwc-banner">
        <div class="fwc-texto">
            <span>🏆 1930 — 2026 🏆</span>
            <h1>FIFA WORLD CUP</h1>
            <strong>⚽ Curiosidades y estadísticas históricas 📊</strong>
        </div>
    </header>
    """

    st.html(html.replace("IMAGEN", imagen))
