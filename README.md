# Legal Operations & Legal Engineering Portfolio

Repositorio de herramientas de automatización documental y auditoría jurídica desarrolladas en Python, diseñadas para departamentos de Legal Operations, asesorías jurídicas internas y equipos de Recursos Humanos.

## Privacidad por Diseño y Eficiencia Operativa
Todas las herramientas están diseñadas para ejecutarse 100 % en local (compatibles con macOS y Windows), garantizando la confidencialidad, el secreto profesional y el cumplimiento estricto del RGPD sin necesidad de exponer documentos sensibles a APIs o nubes de terceros.

## Herramientas incluidas
1. Auditor Automatizado de Contratos PDF (carpeta auditor_pdfs): Lectura masiva de contratos en PDF, extracción de entidades críticas (CIF/NIF, importes en euros, fechas y jurisdicción) mediante expresiones regulares y detección de alertas de cumplimiento en Excel.
2. Generador Masivo de Contratos y Documentos Laborales (carpeta generador_contratos): Automatización de generación de contratos Word (.docx) a partir de bases de datos de nóminas o empleados en Excel, con limpieza y validación previa de datos.

## Instalación rápida (macOS y Windows)
1. Descargar este repositorio.
2. Crear y activar un entorno virtual de Python:
   - En macOS / Linux: python3 -m venv venv && source venv/bin/activate
   - En Windows: python -m venv venv && venv\Scripts\activate
3. Instalar dependencias: pip install -r requirements.txt

---
Desarrollado por Christian | Abogado & Legal Engineer (Certificado Python Essentials 1 & 2 - Cisco)
