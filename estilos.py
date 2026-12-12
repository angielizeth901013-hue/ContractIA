import streamlit as st

def aplicar_estilos():

    st.markdown("""
    <style>

    .stApp {
        background-color: #F1F5F9;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg, #10243D, #1D4266
        );
    }

    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] label {
        color: #FFFFFF;
    }

    h1, h2, h3 {
        color: #10243D;
    }

    .stButton > button {
        background-color: #10243D;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 12px 24px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #294C70;
        color: white;
    }

    [data-testid="stMetric"] {
        background-color: white;
        padding: 22px;
        border-radius: 14px;
        border-left: 5px solid #C9A45C;
        box-shadow: 0 4px 15px #0000000D;
    }

    [data-testid="stFileUploaderDropzone"] {
        background-color: white;
        border: 2px dashed #294C70;
        border-radius: 14px;
    }

    .encabezado-contractia {
        background: linear-gradient(
            120deg, #10243D, #294C70
        );
        padding: 32px;
        border-radius: 16px;
        margin-bottom: 25px;
        border-bottom: 4px solid #C9A45C;
    }

    .encabezado-contractia h1 {
        color: white;
        margin: 0;
        font-size: 42px;
    }

    .encabezado-contractia p {
        color: #E1EAF4;
        font-size: 16px;
        margin-bottom: 0;
    }

    </style>
    """, unsafe_allow_html=True)


def encabezado():

    st.markdown("""
    <div class="encabezado-contractia">
        <h1>⚖ ContractIA</h1>
        <p>Plataforma inteligente para la evaluación
        de ofertas en contratación pública</p>
        <p>Inteligencia artificial · Análisis documental
        · Validación humana</p>
    </div>
    """, unsafe_allow_html=True)
