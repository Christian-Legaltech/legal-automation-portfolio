from pathlib import Path
import pandas as pd
from docxtpl import DocxTemplate

BASE_DIR = Path(__file__).resolve().parent
ARCHIVO_EXCEL = BASE_DIR / "datos_nominas.xlsx"
PLANTILLA_WORD = BASE_DIR / "plantilla_contrato.docx"
CARPETA_SALIDA = BASE_DIR / "contratos_generados"

def generar_documentos():
    if not ARCHIVO_EXCEL.exists() or not PLANTILLA_WORD.exists():
        print("Falta 'datos_nominas.xlsx' o 'plantilla_contrato.docx' en la carpeta.")
        return

    CARPETA_SALIDA.mkdir(exist_ok=True)
    df = pd.read_excel(ARCHIVO_EXCEL, dtype=str)
    if str(df.columns[0]).strip().lower().startswith("tabla"):
        df = pd.read_excel(ARCHIVO_EXCEL, skiprows=1, dtype=str)

    df = df.dropna(how="all")
    df.columns = [str(col).strip().lower() for col in df.columns]
    print("Columnas detectadas:", list(df.columns))

    generados = 0
    for indice, fila in df.iterrows():
        if pd.isna(fila.get("dni")) or pd.isna(fila.get("nombre")):
            continue

        doc = DocxTemplate(PLANTILLA_WORD)
        salario_limpio = str(fila["salario_bruto"]).replace("€", "").replace(".", "").replace(",", ".").strip()
        salario_num = float(salario_limpio)
        salario_formateado = f"{salario_num:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        
        contexto = {
            "nombre": str(fila["nombre"]).strip(),
            "dni": str(fila["dni"]).strip().upper(),
            "puesto": str(fila["puesto"]).strip(),
            "salario_bruto": salario_formateado,
            "fecha_inicio": str(fila["fecha_inicio"])[:10],
            "ciudad": str(fila["ciudad"]).strip()
        }

        doc.render(contexto)
        nombre_limpio = contexto["nombre"].replace(" ", "_")
        doc.save(CARPETA_SALIDA / f"Contrato_{nombre_limpio}_{contexto['dni']}.docx")
        generados += 1
        print(f"[OK] Creado contrato para {contexto['nombre']}")

    print(f"Total contratos creados: {generados}")

if __name__ == "__main__":
    generar_documentos()
