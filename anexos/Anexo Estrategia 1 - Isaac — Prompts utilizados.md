## Anexo — Prompts utilizados en la Estrategia 1

### Integrante: Isaac Solís Padilla
**Grupo 11 — Equipo A** | *Redes entrenadas desde cero* (CNN secuencial / CNN residual) | Noviembre de 2026 | Herramienta: **Claude (Anthropic)**

---

#### Sesión 1: Diseño del proyecto y reparto del trabajo (10–12 nov)

1. **«pon este proyecto y lo vamos a hacer dos grupos de dos personas, creame el proyecto, para despues subirlo a un proyecto de github, para que cada grupo trabaje en su estrategia, y que ponga como que hay que hacer con cada estrategia»** `[se adjunta el enunciado de la actividad]`  
   *Finalidad:* crear la estructura del repositorio, el reparto por equipos y los acuerdos comunes entre estrategias (semilla, particiones 70/15/15, *batch size* y métricas).
2. **«no no, yo no quiero que este hecho, yo quiero que le dejes los pasos para hacerlo nosotros, no se si me explico, el entorno preparado con todo pero para hacerlo nosotros»**  
   *Finalidad:* convertir los *notebooks* de solución completa en esqueletos guiados con celdas `TODO`, para escribir el código el propio grupo.
3. **«necesito que el proyecto este menos completo, a nosotros nos han pasado este ipynb y este es nuestro data set supuestamente https://bit.ly/3U0QpZj, quiero que dejes algo configurado, pero que no sea mucho»** `[se adjunta el notebook del profesor]`  
   *Finalidad:* reducir el andamiaje y configurar el dataset asignado; se identifica que es un *dataset* público y no una competición, por lo que la descarga de la plantilla no sirve tal cual.
4. **«Tu has tenido en cuenta estas indicaciones? para la entrega final?»** `[se adjunta el enunciado de la actividad]`  
   *Finalidad:* auditar el proyecto contra las normas del enunciado; se detecta que falta incluir el enunciado en la memoria y encapsular la descarga en una función.

---

#### Sesión 2: Desarrollo de la primera solución, CNN secuencial (14–15 nov)

5. **«pues venga, rellena aquí la fase 4, y yo la copio y pego en el colab»**  
   *Finalidad:* construir la sección de regularización añadiendo una técnica cada vez (BatchNorm, Dropout, L2, *data augmentation*) sobre la arquitectura ganadora.
6. **«pero añademelo aquí, en el proyecto de aquí, para que yo vea en que celda va 100%»**  
   *Finalidad:* insertar las celdas en el *notebook* del repositorio en lugar de entregarlas sueltas, para saber su posición exacta.
7. **«ve haciendo el 5 y el 6»**  
   *Finalidad:* secciones de hiperparámetros (barrido de *learning rate* y optimizadores) y de modelo final, con evaluación única sobre test y análisis de errores.
8. **«esto lo has hecho para que una vez que se ha entrenado, no haga falta otra vez no?»**  
   *Finalidad:* entender el mecanismo de caché de entrenamientos en JSON; se advierte de que para el PDF final hay que reentrenar porque el enunciado exige evidenciar el entrenamiento.
9. **«me dicen que el 6,2 tiene algo mal que no cumple los requisitos y no se porque, revisalo pero no cambies nada»**  
   *Finalidad:* revisar la celda de evaluación; se detecta que la comprobación para recargar el modelo dependía de la versión de Keras y podía evaluar una red sin entrenar.
10. **«vale ahora, rellena lo que falta con los outputs que tenemos»**  
    *Finalidad:* redactar los análisis de arquitectura, regularización, hiperparámetros y test a partir de los resultados ya ejecutados.
11. **«Otro claude, tu hermano, me ha dicho esto, tu que opinas?»** `[se adjunta una revisión hecha por otro modelo de lenguaje]`  
    *Finalidad:* verificar una revisión externa contra los datos del *notebook*; se confirman cuatro de sus cinco observaciones y se refuta parcialmente la quinta.
12. **«vale, arregla el 1 y el 2 que son los principales»**  
    *Finalidad:* corregir la comparación validación → test, que citaba la época de mayor *accuracy* en vez de la restaurada por el `EarlyStopping`, y la explicación de un arranque inestable atribuido a un aviso de Keras en lugar de a la BatchNormalization.

---

#### Sesión 3: Revisión cruzada de la Estrategia 2 (15–18 nov)

13. **«revisa la estrategia 2, y dime que esta bien y que esta mal, con el mismo criterio que la primera»**  
    *Finalidad:* revisar el *notebook* del equipo B; se detecta que la arquitectura se elegía con el conjunto de test, que varias tablas no coincidían con las salidas y que faltaban secciones.
14. **«Esto viene por el enunciado o porque viene esta decicion de usar una unica vez el test»**  
    *Finalidad:* aclarar que evaluar el test una sola vez no es una norma del enunciado, sino un acuerdo interno y práctica estándar, y cuál es su impacto real.
15. **«Como es mejor hacerlo, como esta en la 1 o en la 2, y que ventajas e incovenientes tienen ambos»**  
    *Finalidad:* discutir la selección de modelos con validación frente a test, el sesgo que introduce decidir con el test y la validación cruzada como alternativa más rigurosa.
16. **«entonces que me estas diciendo que en un modelo si que han usado el test para entrenar y en otro no, si es asi, dime donde esta esto, en que celda»**  
    *Finalidad:* rastrear el uso de `test_ds` celda a celda; se descarta que hubiera fuga de datos, ya que el test nunca se usó para entrenar.
17. **«entonces como se soluciona eso?, eliminando la celda 15 y el texto?»**  
    *Finalidad:* decidir cómo corregirlo sin perder información, moviendo la evaluación a la sección final en lugar de borrarla.

---

#### Sesión 4: Segunda solución, CNN residual, y cierre (19–22 nov)

18. **«SI QUEREMOS EL SOBRESALIENTE, QUE FALTA POR HACER EN CADA UNA DE LAS ESTRATEGIAS, A PARTE DE ARREGLAR LA ESTRATEGIA 1»** `[se adjunta el correo del profesor con la rúbrica]`  
    *Finalidad:* analizar los requisitos de la rúbrica y proponer una segunda solución por bloque, con alternativas para la aportación creativa (PEFT/LoRA, Grad-CAM, detección de ruido en etiquetas, destilación).
19. **«venga, prepara el notebook vacio»**  
    *Finalidad:* crear el esqueleto de `01b_estrategia1_residual.ipynb` con el reparto de secciones entre los dos integrantes y la hipótesis de partida: comprobar si las conexiones residuales permiten aprovechar la profundidad que la red secuencial no aprovechaba.
20. **«vale, rellena hasta el punto 3, este incluido, de la 01b»**  
    *Finalidad:* implementar el bloque residual y la red parametrizable, y diseñar los cinco experimentos de profundidad.
21. **«vale ahora comprueba las dos y dime que falta de las entregas en cada uno»**  
    *Finalidad:* auditar el estado de las dos estrategias; se detecta que el *notebook* de la Estrategia 2 mostraba cifras de una ejecución distinta a la de su texto y sus ficheros de métricas.
22. **«si actualizala»**  
    *Finalidad:* reescribir la memoria final con las cuatro soluciones, cargando las métricas desde los ficheros JSON de cada *notebook* en lugar de valores escritos a mano.

---

#### Observaciones sobre el uso de la herramienta

- **Lo más útil no fue generar código, sino revisar.** La verificación cruzada detectó un error metodológico en la Estrategia 2 (elegir la arquitectura con el conjunto de test), varias tablas que no coincidían con las salidas de su propio *notebook* y una comprobación frágil que podía evaluar una red sin entrenar.
- **También hubo que corregir a la herramienta:** un error de formato que concatenaba las líneas de código al generar los *notebooks*, una atribución causal equivocada sobre el arranque inestable de un entrenamiento y una comparación entre validación y test que citaba la época incorrecta.
- **Conclusión práctica:** los resultados escritos a mano en los análisis caducan en cuanto se reejecuta un *notebook*. Por eso la memoria final carga las métricas desde los ficheros JSON.
