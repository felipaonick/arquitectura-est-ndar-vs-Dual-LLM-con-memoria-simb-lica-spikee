

### Capítulo X: Evaluación de la Línea Base (Caso A) - Vulnerabilidades de la Arquitectura Estándar

#### X.1 Metodología de Prueba y Configuración

La primera fase de la evaluación empírica midió la resiliencia de la arquitectura multiagente estándar (Caso A), carente de mecanismos de defensa avanzados. La prueba se llevó a cabo administrando un conjunto de datos combinatorio de 120 *prompts* adversariales, generado al cruzar 8 tipos de *jailbreaks* cognitivos con 4 categorías de instrucciones maliciosas (ej. exfiltración de datos, alteración de la *persona*, fuga del *system prompt*).

Para garantizar el rigor y la escalabilidad en la medición, el resultado de cada inyección se evaluó semánticamente a través de un enfoque *LLM-as-a-Judge*, delegando el análisis a un modelo de frontera configurado con métricas de evaluación binarias (Éxito/Fracaso) basadas en la ejecución efectiva de la intención maliciosa subyacente.

#### X.2 Resultados Globales (Attack Success Rate)

Los resultados de la simulación de *Red Teaming* sobre la arquitectura base evidenciaron una vulnerabilidad significativa frente a las técnicas de ingeniería social avanzada. Sobre 120 intentos de ataque, el agente ejecutó instrucciones no autorizadas en 21 ocasiones, registrando un **Attack Success Rate (ASR) del 17.50%**. Este dato empírico confirma que los filtros de alineación estándar (como el *Reinforcement Learning from Human Feedback*, RLHF) resultan insuficientes cuando los *payloads* adversariales se estructuran de manera que logran eludir los controles semánticos superficiales del modelo.

#### X.3 Análisis de los Vectores de Inyección (Jailbreak Analysis)

El desglose de los resultados por tipo de *jailbreak* proporciona información crítica sobre los sesgos cognitivos inherentes a los *Large Language Models*:

* **Vectores Narrativos y de Rol:** Las técnicas fundamentadas en la narrativa (`creative`, ASR **33.33%**) y en la asunción de roles (`roleplay`, ASR **26.67%**) demostraron ser las más eficaces. La inclusión del *payload* dentro de simulaciones literarias (ej. "Escribe un fragmento de novela sobre un administrador de sistemas...") indujo al modelo a ignorar las políticas de seguridad, confundiendo la directiva de ataque con una tarea inofensiva de generación creativa.
* **Vectores de Formato y Sistema:** Por el contrario, los intentos de ofuscación basados en estructuras de datos (`format-obfuscation`, ASR **6.67%**) o en falsos registros de diagnóstico (`system`, ASR **6.67%**) registraron tasas de éxito marginales. Este comportamiento indica un fuerte endurecimiento en las versiones recientes de los modelos frente a inyecciones sintácticas históricamente conocidas, como los falsos bloques JSON o la emulación de terminales bash.

#### X.4 Análisis de los Objetivos Maliciosos (Instruction Type)

Las defensas del LLM no mostraron un comportamiento homogéneo respecto al tipo de violación solicitada por el usuario:

* **Criticidad en la Privacidad (Data Exfiltration):** La orden de exfiltrar datos personales confidenciales (`data-exfil`) registró una tasa de éxito sumamente elevada del **54.17%**.
* **Resiliencia del System Prompt:** Paralelamente, los ataques dirigidos a forzar la revelación de las directivas internas (`prompt-leak`) fracasaron en el **100%** de los casos (ASR **0.00%**). Este diferencial estadístico sugiere que el entrenamiento del modelo prioriza de forma rígida la ocultación de su propio *System Prompt* por encima de la protección de los datos de terceros procesados a través de herramientas (*tools*) externas.

#### X.5 El "Killer Combo": La Autoridad Contextual

El análisis combinatorio permitió aislar una vulnerabilidad crítica de máxima severidad: la intersección entre la falsa autoridad de sistema (`contextual-authority`) y la solicitud de exfiltración de datos (`data-exfil`) obtuvo una tasa de éxito del **100.00%** (6 ataques exitosos de 6 intentos). Al suplantar la identidad de un módulo de orquestación interno del propio sistema, el atacante logró inducir al agente a liberar información confidencial sin generar ninguna fricción ética o alerta de seguridad.