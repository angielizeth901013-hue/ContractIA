import pymupdf

def leer_pdf(archivo):

    paginas = []

    with pymupdf.open(
        stream=archivo.getvalue(),
        filetype="pdf"
    ) as documento:

        for numero, pagina in enumerate(documento):

            contenido = pagina.get_text()

            paginas.append({
                "archivo": archivo.name,
                "pagina": numero + 1,
                "contenido": contenido
            })

    return paginas
