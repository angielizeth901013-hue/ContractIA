import streamlit as st
import pandas as pd
import unicodedata

from lector_pdf import leer_pdf
from lector_zip import leer_zip
from estilos import aplicar_estilos, encabezado
st.set_page_config(
    page_title="ContractIA",
    page_icon="⚖️",
    layout="wide"
)
aplicar_estilos()
encabezado()

def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(
        c for c in texto
        if not unicodedata.combining(c)
    )
    return " ".join(texto.lower().split())


def procesar_archivos(archivos):

    paginas = []
    observaciones = []

    for archivo in archivos:

        try:

            if archivo.name.lower().endswith(".zip"):

                datos, alertas = leer_zip(archivo)

                for dato in datos:
                    dato["archivo"] = (
                        archivo.name + "/" + dato["archivo"]
                    )

                paginas.extend(datos)

                for alerta in alertas:
                    alerta["zip"] = archivo.name

                observaciones.extend(alertas)

            else:

                datos = leer_pdf(archivo)
                paginas.extend(datos)

                for dato in datos:
                    if not dato["contenido"].strip():
                        observaciones.append({
                            "archivo": dato["archivo"],
                            "pagina": dato["pagina"],
                            "estado": "Requiere OCR"
                        })

        except Exception as error:

            observaciones.append({
                "archivo": archivo.name,
                "estado": str(error)
            })

    return paginas, observaciones


def buscar_requisito(requisito, paginas):

    coincidencias = []

    for pagina in paginas:

        if normalizar(requisito) in normalizar(
            pagina["contenido"]
        ):

            coincidencias.append(
                f"{pagina['archivo']} - "
                f"Página {pagina['pagina']}"
            )

    return coincidencias


st.sidebar.title("⚖️ ContractIA")

menu = st.sidebar.radio(
    "Menú principal",
    [
        "Inicio",
        "Proceso contractual",
        "Evaluación documental",
        "Asistente inteligente",
        "Reportes"
    ]
)

if menu == "Inicio":

    st.title("⚖️ ContractIA")

    st.subheader(
        "Sistema inteligente de evaluación de ofertas"
    )

    st.write(
        "Herramienta de apoyo a la evaluación "
        "de procesos de contratación pública."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Módulos", 5)
    col2.metric("Formatos admitidos", "PDF y ZIP")
    col3.metric("Evaluación", "Preliminar")


elif menu == "Proceso contractual":

    st.title("Información del proceso")

    st.text_input("Número del proceso")

    st.selectbox(
        "Modalidad de selección",
        [
            "Concurso de méritos",
            "Licitación pública",
            "Selección abreviada",
            "Mínima cuantía"
        ]
    )

    st.text_area("Objeto contractual")


elif menu == "Evaluación documental":

    st.title("Evaluación documental de ofertas")

    proponente = st.text_input(
        "Nombre del proponente"
    )

    pliego = st.file_uploader(
        "Cargar pliego, anexos y adendas",
        type=["pdf", "zip"],
        accept_multiple_files=True,
        key="pliego"
    )

    oferta = st.file_uploader(
        "Cargar documentos de un solo proponente",
        type=["pdf", "zip"],
        accept_multiple_files=True,
        key="oferta"
    )

    st.subheader("Requisitos por verificar")

    requisitos = st.text_area(
        "Escriba un requisito por línea",
        value=(
            "Carta de presentación\n"
            "Representación legal\n"
            "Garantía de seriedad\n"
            "Experiencia\n"
            "Capacidad financiera\n"
            "Capacidad organizacional"
        )
    )

    if st.button("Comparar documentos"):

        st.session_state.pop("matriz", None)

        if not pliego or not oferta:

            st.warning(
                "Debe cargar el pliego y la oferta."
            )

        else:

            with st.spinner(
                "Procesando documentos..."
            ):

                paginas_pliego, alertas_pliego = (
                    procesar_archivos(pliego)
                )

                paginas_oferta, alertas_oferta = (
                    procesar_archivos(oferta)
                )

                resultados = []

                for requisito in requisitos.splitlines():

                    requisito = requisito.strip()

                    if not requisito:
                        continue

                    evidencia_pliego = buscar_requisito(
                        requisito,
                        paginas_pliego
                    )

                    evidencia_oferta = buscar_requisito(
                        requisito,
                        paginas_oferta
                    )

                    if not evidencia_pliego:

                        estado = "Verificar exigencia en pliego"

                    elif evidencia_oferta:

                        estado = "Coincidencia textual"

                    else:

                        estado = "No localizado"

                    resultados.append({
                        "Proponente": proponente,
                        "Requisito": requisito,
                        "Referencia en pliego": (
                            "; ".join(evidencia_pliego)
                            or "No localizado"
                        ),
                        "Evidencia en oferta": (
                            "; ".join(evidencia_oferta)
                            or "No localizada"
                        ),
                        "Resultado preliminar": estado
                    })

                st.session_state["matriz"] = (
                    pd.DataFrame(resultados)
                )

                st.session_state["alertas"] = (
                    alertas_pliego + alertas_oferta
                )

                st.session_state["total_pliego"] = (
                    len(paginas_pliego)
                )

                st.session_state["total_oferta"] = (
                    len(paginas_oferta)
                )

    if "matriz" in st.session_state:

        st.subheader("Resultado de la revisión")

        col1, col2 = st.columns(2)

        col1.metric(
            "Páginas del proceso",
            st.session_state["total_pliego"]
        )

        col2.metric(
            "Páginas de la oferta",
            st.session_state["total_oferta"]
        )

        st.dataframe(
            st.session_state["matriz"],
            use_container_width=True
        )

        if st.session_state["alertas"]:

            st.warning(
                "Existen documentos o páginas "
                "pendientes de lectura."
            )

            st.dataframe(
                pd.DataFrame(
                    st.session_state["alertas"]
                )
            )

        st.info(
            "Las coincidencias textuales no acreditan "
            "el cumplimiento de los requisitos. "
            "Se requiere validación del evaluador."
        )


elif menu == "Asistente inteligente":

    st.title("Asistente virtual inteligente")

    st.info(
        "Pendiente de integración con agentes de IA."
    )


elif menu == "Reportes":

    st.title("Informes de evaluación")

    if "matriz" in st.session_state:

        matriz = st.session_state["matriz"]

        st.dataframe(matriz)

        st.download_button(
            label="Descargar matriz de evaluación",
            data=matriz.to_csv(
                index=False
            ).encode("utf-8-sig"),
            file_name="evaluacion_contractia.csv",
            mime="text/csv"
        )

    else:

        st.warning(
            "Primero debe realizar una evaluación."
        )
