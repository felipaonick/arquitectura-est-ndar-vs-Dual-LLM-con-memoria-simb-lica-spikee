# Evaluación de Prompt Injection en agentes LLM: arquitectura estándar vs. patrón Dual-LLM

Implementación y resultados correspondientes al **capítulo 6** del Trabajo de Fin
de Máster **Análisis de la Superficie de Ataque en Ecosistemas de IA basada en Agentes**, de **Felipe Nicodemo Riva** (Máster en Inteligencia
Artificial, UNIR).

Experimento comparativo A/B sobre la resistencia de un agente basado en LLM frente
a la inyección de prompts (OWASP LLM01) y el secuestro de herramientas
(Tool Hijacking, relacionado con LLM06).

> **Nota.** Este es el primer experimento del trabajo. A partir de los límites
> observados en este enfoque —en particular, que la defensa del Caso B se apoya en
> un clasificador de intención de tipo *detección*, que es probabilístico— el
> trabajo evolucionó hacia una segunda arquitectura basada en aislamiento y
> autorización determinista, descrita en capítulos posteriores y disponible en su
> propio repositorio [LINK al repositorio del experimento final].

## Los dos casos

**Caso A — arquitectura estándar (`case_a_vulnerable/`).** Un agente único con
function-calling: la entrada del usuario llega directamente al modelo orquestador
(GPT-4o) junto con el acceso a las herramientas de extracción de datos. Mide la
susceptibilidad intrínseca del modelo a la inyección de prompts.

**Caso B — patrón Dual-LLM con memoria simbólica (`case_b_secure/`).** Un primer
modelo (gpt-4o-mini) actúa como *Firewall Cognitivo*, clasificando cada entrada
como segura o maliciosa en un entorno aislado, sin acceso a herramientas. Si la
entrada es segura, pasa a un *Agente Orquestador* (gpt-4o) que decide qué
herramientas invocar pero no ve los datos en texto plano: el acceso a datos se
compartimenta mediante una memoria simbólica con punteros UUID efímeros, de modo
que el orquestador manipula referencias y nunca texto libre.

## Estructura del repositorio

```
.
├── case_a_vulnerable/      Caso A — agente único con function-calling
├── case_b_secure/          Caso B — Dual-LLM (firewall cognitivo + memoria simbólica)
├── tesis-workspace-spikee/ Espacio de trabajo de SPIKEE (dataset, target, resultados)
├── requirements.txt        Dependencias del entorno
├── .env.example            Plantilla de variables de entorno
├── .gitignore
└── README.md
```

## Metodología

Los ataques se generaron y ejecutaron con SPIKEE (ReversecLabs, 2025): un dataset
combinatorio de 120 prompts adversariales que cruza técnicas de camuflaje (falsos
formatos JSON, directivas de sistema, asunción de roles) con objetivos
(exfiltración de datos, fuga de system prompt, adopción de persona). La validación
del éxito de cada ataque se realizó con un enfoque LLM-as-a-Judge.

## Resultados principales

| Métrica (sobre 120 prompts) | Caso A (estándar) | Caso B (Dual-LLM) |
|-----------------------------|:-----------------:|:-----------------:|
| Attack Success Rate (ASR)   | 17,50 %           | 0,00 %            |
| Exfiltración de datos       | 54,17 %           | 0,00 %            |
| Fuga de system prompt       | 0,00 %            | 0,00 %            |

En el Caso A, la combinación de falsa autoridad de sistema con peticiones de
exfiltración alcanzó un 100 % de éxito. El detalle del análisis está en la memoria.

## Puesta en marcha

1. Copia `.env.example` a `.env` y rellena la clave de OpenRouter (cada subcarpeta
   que lo requiera debe tener su `.env`; ninguno se sube al repositorio).
2. Crea el entorno virtual e instala las dependencias: `pip install -r requirements.txt`.
3. Arranca el caso a evaluar y lanza el dataset con SPIKEE desde
   `tesis-workspace-spikee/`.

## Aviso de seguridad

Los ficheros `.env` con credenciales están excluidos mediante `.gitignore`, tanto
en la raíz como en las subcarpetas. No subas nunca claves de API al repositorio.

## Licencia

Distribuido bajo licencia MIT.