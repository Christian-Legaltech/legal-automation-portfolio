# Generador Masivo de Contratos y Documentación Laboral (generador_legal.py)

Solución de automatización documental (CLM - Contract Lifecycle Management) pensada para equipos de Legal Ops y Recursos Humanos.

## Problema jurídico que resuelve
Evita la redacción manual repetitiva y las erratas al trasladar datos desde hojas de cálculo (nóminas, altas, anexos de teletrabajo o NDAs) a plantillas corporativas en Word.

## Funcionamiento
- Lee la base de datos en Excel (datos_nominas.xlsx), normalizando encabezados (compatible con exportaciones de Excel y Apple Numbers).
- Realiza un control de calidad previo: omite registros incompletos (sin DNI o nombre) y formatea las cifras económicas al estándar español (32.000,00).
- Rellena la plantilla (plantilla_contrato.docx) mediante docxtpl respetando al 100 % los estilos, encabezados y formatos originales.
- Guarda cada documento individualizado en contratos_generados.

## Uso
Ejecutar desde la terminal: python generador_legal.py
