# Auditor Automatizado de Contratos PDF (auditoria_contratos.py)

Herramienta para procesos de Due Diligence, auditoría contractual y control de cumplimiento normativo.

## Problema jurídico que resuelve
La revisión manual de lotes de contratos para localizar partes intervinientes, cuantías y cláusulas de sumisión expresa consume horas de bajo valor añadido y aumenta el riesgo de error humano.

## Funcionamiento
- Lee todos los archivos .pdf alojados en la carpeta contratos_entrada.
- Extrae mediante expresiones regulares (re) adaptadas al derecho español: CIF/NIF, fechas, importes en euros y fuero/jurisdicción.
- Genera una alerta automática (Alerta_Compliance) si el contrato carece de cláusula de jurisdicción clara.
- Exporta los resultados consolidados a un informe Excel (reporte_auditoria_YYYYMMDD.xlsx).

## Uso
Ejecutar desde la terminal: python auditoria_contratos.py
