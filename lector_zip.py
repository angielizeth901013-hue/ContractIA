import zipfile
import io
import pymupdf


def leer_zip(archivo_zip):

    resultados = []
    observaciones = []

    with zipfile.ZipFile(
        io.BytesIO(archivo_zip.getvalue())
    ) as carpeta:

        archivos = [
            a for a in carpeta.infolist()
            if not a.is_dir()
        ]

        if len(archivos) > 1000:
            raise ValueError("Demasiados archivos en el ZIP")

        if sum(a.file_size for a in archivos) > 500 * 1024 * 1024:
            raise ValueError("El ZIP supera el limite permitido")

        for archivo in archivos:

            nombre = archivo.filename

            if nombre.startswith("__MACOSX/"):
                continue

            if not nombre.lower().endswith(".pdf"):

                observaciones.append({
                    "archivo": nombre,
                    "estado": "Formato pendiente de lectura"
                })

                continue

            try:

                contenido = carpeta.read(archivo)

                with pymupdf.open(
                    stream=contenido,
                    filetype="pdf"
                ) as documento:

                    for numero, pagina in enumerate(documento):

                        texto = pagina.get_text()

                        resultados.append({
                            "archivo": nombre,
                            "pagina": numero + 1,
                            "contenido": texto
                        })

                        if not texto.strip():

                            observaciones.append({
                                "archivo": nombre,
                                "pagina": numero + 1,
                                "estado": "Requiere revision u OCR"
                            })

            except Exception as error:

                observaciones.append({
                    "archivo": nombre,
                    "estado": str(error)
                })

    return resultados, observaciones
