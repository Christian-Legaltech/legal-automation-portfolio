import re
from pathlib import Path
from datetime import datetime
from pypdf import PdfReader
import pandas as pd

# Rutas universales (funcionan igual en macOS y Windows)
BASE_DIR = Path(__file__).resolve().parent
CARPETA_ENTRADA = BASE_DIR / "contratos_entrada"
ARCHIVO_SALIDA = BASE_DIR / f"reporte_auditoria_{datetime.now().strftime('%Y%m%d')}.xlsx"

PATRONES = {
    "CIF_NIF": r"\b([A-HJNPQRSUVW]\d{7}[0-9A-J]|\d{8}[A-Z])\b",
    "FECHA": r"\b(\d{1,2}\s+de\s+[a-zA-Z]+\s+de\s+\d{4}|\d{2}/\d{2}/\d{4})\b",
    "IMPORTE_EUR": r"(\d{1,3}(?:\.\d{3})*(?:,\d{2})?\s*(?:€|EUR|euros))",
    "JURISDICCION": r"(?:Juzgados y Tribunales de|fuero de)\s+([A-ZÁÉÍÓÚÑ][a-záéíóúñ]+)"
}

def extraer_texto_pdf(ruta_pdf):
    try:
        reader = PdfReader(ruta_pdf)
        return "\n".join(pagina.extract_text() or "" for pagina in reader.pages)
    except Exception as e:
        print(f"Error leyendo {ruta_pdf.name}: {e}")
        return ""

def ejecutar_auditoria():
    CARPETA_ENTRADA.mkdir(exist_ok=True)
    archivos_pdf = list(CARPETA_ENTRADA.glob("*.pdf"))
    
    if not archivos_pdf:
        print(f"Mete algún archivo PDF dentro de: {CARPETA_ENTRADA}")
        return

    datos = []
    for pdf in archivos_pdf:
        texto = extraer_texto_pdf(pdf)
        if texto.strip():
            fila = {"Archivo": pdf.name}
            for clave, patron in PATRONES.items():
                unicos = list(dict.fromkeys(re.findall(patron, texto)))
                fila[clave] = ", ".join(unicos) if unicos else "No detectado"
            fila["Alerta_Compliance"] = "REVISAR: Sin fuero" if fila["JURISDICCION"] == "No detectado" else "OK"
            datos.append(fila)

    pd.DataFrame(datos).to_excel(ARCHIVO_SALIDA, index=False)
    print(f"¡Hecho! Excel generado en: {ARCHIVO_SALIDA}")

if __name__ == "__main__":
    ejecutar_auditoria()