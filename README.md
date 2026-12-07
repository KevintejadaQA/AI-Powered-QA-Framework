\# AI-Powered QA Framework



Framework de QA asistido por Inteligencia Artificial para analizar requerimientos, diseñar casos de prueba, ejecutar validaciones automatizadas y generar reportes.



\## Objetivo



Desarrollar una solución modular que permita integrar Inteligencia Artificial en el ciclo de trabajo de QA, manteniendo supervisión y aprobación humana.



\## Características principales



\- Análisis de requerimientos y criterios de aceptación.

\- Generación asistida de casos de prueba.

\- Identificación de escenarios positivos, negativos y alternativos.

\- Validación de APIs.

\- Automatización con Python, Pytest y Playwright.

\- Integración con proveedores de IA.

\- Generación de evidencias y reportes.

\- Integración continua mediante GitHub Actions.

\- Revisión humana antes de ejecutar acciones sensibles.



\## Tecnologías



\- Python

\- Pytest

\- Playwright

\- Requests

\- JSON Schema

\- Ollama

\- GitHub Actions



\## Arquitectura



| Directorio | Responsabilidad |

|---|---|

| ai/ | Integración con proveedores de IA |

| core/ | Lógica central del framework |

| api/ | Herramientas para testing de APIs |

| tests/ | Pruebas automatizadas |

| test\_data/ | Requerimientos y esquemas |

| reports/ | Reportes y evidencias |

| .github/workflows/ | Automatización CI/CD |



\## Instalación



```powershell

py -m venv .venv

.venv\\\\Scripts\\\\Activate.ps1

py -m pip install -r requirements.txt

```



\## Ejecución de pruebas



```powershell

py -m pytest

```



\## Seguridad



La Inteligencia Artificial funciona como asistente de QA. Las propuestas generadas deben ser revisadas por una persona antes de su aprobación y ejecución en entornos sensibles.



\## Estado del proyecto



En desarrollo.

