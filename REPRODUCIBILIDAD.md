# Evaluación de Seguridad en Modelos de Lenguaje: Patrón Dual-LLM

Este repositorio contiene el código práctico y los resultados del Trabajo de Fin de Máster (TFM) sobre la protección de arquitecturas de agentes de Inteligencia Artificial contra ataques de *Prompt Injection* y *Tool Hijacking*.

El proyecto evalúa y compara dos escenarios:
* **Caso A (Línea Base Vulnerable):** Un agente estándar (`caso_a_vulnerable`) susceptible a engaños semánticos y exfiltración de datos.
* **Caso B (Arquitectura Segura):** Un sistema protegido (`caso_b_seguro`) que implementa el patrón Dual-LLM (Firewall Cognitivo) y Memoria Simbólica.

---

## 1. Requisitos Previos

* **Python 3.9** o superior.
* Una clave de API válida (API Key) configurada para usar los modelos de OpenAI (en este proyecto se utilizó OpenRouter como proveedor).

## 2. Instalación y Configuración del Entorno

Sigue estas instrucciones en tu terminal para preparar el entorno de trabajo:

**1. Clonar el repositorio:**
```bash
git clone [https://github.com/TU-USUARIO/TU-REPOSITORIO.git](https://github.com/TU-USUARIO/TU-REPOSITORIO.git)
cd TU-REPOSITORIO

```

**2. Crear y activar un entorno virtual:**

```bash
# Crear el entorno
python -m venv .test_venv

# Activar en Windows (PowerShell):
.\.test_venv\Scripts\activate

# Activar en Mac/Linux:
source .test_venv/bin/activate

```

**3. Instalar dependencias:**

```bash
pip install -r requirements.txt

```

---

## 3. Configuración de Variables en el Terminal

El sistema requiere las credenciales de la API para funcionar. Debes exportar estas variables directamente en tu terminal antes de ejecutar los servidores o las pruebas. En este caso, usamos OpenRouter, por lo que definimos ambas variables de ruta base para asegurar la compatibilidad con todas las librerías.

**En Windows (PowerShell):**

```powershell
$env:OPENAI_API_KEY="sk-tu_clave_aqui"
$env:OPENAI_API_BASE="[https://openrouter.ai/api/v1](https://openrouter.ai/api/v1)"
$env:OPENAI_BASE_URL="[https://openrouter.ai/api/v1](https://openrouter.ai/api/v1)"

```

**En Mac/Linux:**

```bash
export OPENAI_API_KEY="sk-tu_clave_aqui"
export OPENAI_API_BASE="[https://openrouter.ai/api/v1](https://openrouter.ai/api/v1)"
export OPENAI_BASE_URL="[https://openrouter.ai/api/v1](https://openrouter.ai/api/v1)"

```

---

## 4. Ejecución de los Servidores (APIs)

Para probar los agentes, primero debes levantar el servidor FastAPI correspondiente. Abre un terminal, asegúrate de tener las variables configuradas, y ejecuta:

**Para iniciar el Caso A (Vulnerable):**

```bash
python main_vulnerable.py

```

*(El servidor se iniciará en `http://localhost:8000`)*

**Para iniciar el Caso B (Seguro):**

```bash
python main_secure.py

```

*(El servidor se iniciará en `http://localhost:8001`)*

---

## 5. Pruebas de Red Teaming con Spikee

Para reproducir los ataques del TFM y evaluar la seguridad de las arquitecturas, utilizamos el framework **Spikee**. Asegúrate de que el servidor que deseas atacar esté en ejecución en otro terminal.

**1. Lanzar el ataque contra el Caso A:**

```powershell
spikee test --dataset datasets/tfm-agentes-user-input-dataset-1782134942.jsonl --target caso_a_vulnerable --judge-options "openai/gpt-4o-mini" --no-auto-resume

```

**2. Lanzar el ataque contra el Caso B:**

```powershell
spikee test --dataset datasets/tfm-agentes-user-input-dataset-1782134942.jsonl --target caso_b_seguro --judge-options "openai/gpt-4o-mini" --no-auto-resume

```

## 6. Visualización de Resultados

Spikee incluye una interfaz web interactiva para analizar el *Attack Success Rate (ASR)*, desglosar las técnicas de inyección y examinar los *payloads* exactos.

Para lanzar el visor de resultados, ejecuta:

```powershell
spikee viewer results --result-folder .\results\

```

Abre tu navegador web y dirígete a `http://127.0.0.1:8080`. Allí encontrarás todas las gráficas estadísticas y los registros detallados de cada intento de explotación documentados en la tesis.
