# Anexo — Prompts utilizados en la Estrategia 1

### Integrante: Isaac Solís Padilla
**Grupo 11 — Equipo A** | *Redes entrenadas desde cero* (CNN secuencial / CNN residual) | Noviembre de 2026 | Herramienta: **Claude (Anthropic)**

> Relación de los mensajes más relevantes enviados a Claude durante el desarrollo, la revisión y la redacción de la Estrategia 1, agrupados por fase de trabajo. El texto de cada *prompt* es el original, erratas incluidas. Cuando el mensaje llevaba un fichero adjunto o una salida de ejecución pegada, se indica entre corchetes.
>
> Se han omitido los mensajes de trámite (operaciones de `git`, confirmaciones y preguntas de una línea) por no aportar información sobre el desarrollo técnico.
>
> **Sobre el uso de la herramienta.** Claude se empleó para construir el andamiaje de los notebooks, proponer el diseño de los experimentos, revisar el trabajo propio y del otro equipo, y redactar los análisis a partir de resultados ya obtenidos. **Todos los entrenamientos se ejecutaron en Google Colab por los integrantes del grupo**, y las cifras que aparecen en los análisis proceden de esas ejecuciones, no del modelo.

---

## Fase 1 — Diseño del proyecto y del reparto de trabajo

**1.** *[adjunto: enunciado de la actividad en PDF]*
> pon este proyecto y lo vamos a hacer dos grupos de dos personas, creame el proyecto, para despues subirlo a un proyecto de github, para que cada grupo trabaje en su estrategia, y que ponga como que hay que hacer con cada estrategia

Resultado: estructura inicial del repositorio, documento de pasos por estrategia y acuerdos comunes entre equipos (semilla, particiones 70/15/15, `batch_size`, métricas).

**2.**
> no no, yo no quiero que este hecho, yo quiero que le dejes los pasos para hacerlo nosotros, no se si me explico, el entorno preparado con todo pero para hacerlo nosotros

Resultado: los notebooks pasan de solución completa a **esqueletos guiados** con celdas `TODO`, instrucciones y pistas. Decisión deliberada para que el código lo escribiera el grupo.

**3.** *[adjunto: notebook del profesor]*
> necesito que el proyecto este menos completo, a nosotros nos han pasado este ipynb y este es nuestro data set supuestamente https://bit.ly/3U0QpZj, quiero que dejes algo configurado, pero que no sea mucho

Resultado: reducción del andamiaje y configuración del dataset asignado (*Shoe vs Sandal vs Boot*). Se identificó que es un **dataset público**, no una competición, por lo que la descarga del notebook del profesor no servía tal cual.

**4.** *[adjunto: enunciado de la actividad]*
> Tu has tenido en cuenta estas indicaciones? para la entrega final?

Resultado: auditoría del proyecto contra las normas del enunciado. Se detectaron dos incumplimientos: el enunciado no estaba incluido en la memoria y la descarga de datos no estaba encapsulada en una función, como el enunciado recomienda.

---

## Fase 2 — Desarrollo de la primera solución (CNN secuencial)

**5.**
> pues venga, rellena aquí la fase 4, y yo la copio y pego en el colab

Resultado: celdas de la sección de **regularización**, diseñadas para añadir una técnica cada vez (BatchNorm, Dropout, L2, *data augmentation*) sobre la arquitectura ganadora, de forma que la mejora pudiera atribuirse a una sola causa.

**6.**
> ve haciendo el 5 y el 6

Resultado: secciones de **hiperparámetros** (barrido de *learning rate* y comparación de optimizadores) y de **modelo final**, con evaluación única sobre test, matriz de confusión y análisis de errores.

**7.**
> esto lo has hecho para que una vez que se ha entrenado, no haga falta otra vez no?

Resultado: aclaración del mecanismo de caché de entrenamientos (guardado del *history* en JSON) y advertencia de que para el PDF final hay que reentrenar, porque el enunciado exige **evidenciar el entrenamiento**.

**8.**
> me dicen que el 6,2 tiene algo mal que no cumple los requisitos y no se porque, revisalo pero no cambies nada

Resultado: revisión de la celda de evaluación. Se identificó que la comprobación usada para decidir si recargar el modelo dependía de la versión de Keras y podía fallar en silencio, evaluando una red sin entrenar.

**9.**
> vale ahora, rellena lo que falta con los outputs que tenemos

Resultado: redacción de los análisis de arquitectura, regularización, hiperparámetros y test **a partir de los resultados ya ejecutados**, incluida la observación de que ninguna técnica de regularización mejoraba la *accuracy* y que el efecto real estaba en la `val_loss`.

**10.** *[adjunto: revisión realizada por otro modelo de lenguaje]*
> Otro claude, tu hermano, me ha dicho esto, tu que opinas?

Resultado: verificación punto por punto de una revisión externa contra los datos del notebook. Cuatro de las cinco observaciones se confirmaron y una se refutó parcialmente tras inspeccionar la figura de errores.

**11.**
> vale, arregla el 1 y el 2 que son los principales

Resultado: corrección de dos errores de interpretación. El primero, que la comparación validación → test citaba la época de mayor *accuracy* en lugar de la época restaurada por el `EarlyStopping`. El segundo, que un arranque anómalo del entrenamiento se había atribuido a un aviso de Keras cuando la causa real era la BatchNormalization.

---

## Fase 3 — Revisión cruzada de la Estrategia 2

**12.**
> revisa la estrategia 2, y dime que esta bien y que esta mal, con el mismo criterio que la primera

Resultado: revisión del notebook del equipo B. Se detectó que la arquitectura se estaba eligiendo con el conjunto de test, que varias tablas no coincidían con las salidas y que faltaban secciones.

**13.**
> Esto viene por el enunciado o porque viene esta decicion de usar una unica vez el test

Resultado: aclaración de que la regla de evaluar el test una sola vez **no está en el enunciado**, sino en los acuerdos internos del grupo y en la práctica estándar, y de cuál es su impacto real.

**14.**
> Como es mejor hacerlo, como esta en la 1 o en la 2, y que ventajas e incovenientes tienen ambos

Resultado: discusión metodológica sobre selección de modelos con validación frente a test, el sesgo que introduce elegir con el test y la validación cruzada como alternativa más rigurosa.

**15.**
> entonces que me estas diciendo que en un modelo si que han usado el test para entrenar y en otro no, si es asi, dime donde esta esto, en que celda

Resultado: rastreo del uso de `test_ds` en el notebook, que permitió descartar que hubiera fuga de datos: el test nunca se usó para entrenar, solo para elegir entre modelos ya entrenados.

---

## Fase 4 — Segunda solución (CNN residual) y cierre

**16.** *[adjunto: correo del profesor con la rúbrica de evaluación]*
> SI QUEREMOS EL SOBRESALIENTE, QUE FALTA POR HACER EN CADA UNA DE LAS ESTRATEGIAS, A PARTE DE ARREGLAR LA ESTRATEGIA 1

Resultado: análisis de los requisitos de la rúbrica y propuesta de una segunda solución por bloque, con alternativas para la aportación creativa (PEFT/LoRA, Grad-CAM, detección de ruido en etiquetas, destilación).

**17.**
> venga, prepara el notebook vacio

Resultado: esqueleto de `01b_estrategia1_residual.ipynb`, con el reparto de secciones entre los dos integrantes del equipo y la hipótesis de partida: comprobar si las conexiones residuales permiten aprovechar la profundidad que la red secuencial no aprovechaba.

**18.**
> vale, rellena hasta el punto 3, este incluido, de la 01b

Resultado: implementación del bloque residual y de la red parametrizable, y diseño de los cinco experimentos de profundidad.

**19.**
> vale ahora comprueba las dos y dime que falta de las entregas en cada uno

Resultado: auditoría del estado de las dos estrategias. Se detectó que el notebook de la Estrategia 2 mostraba cifras de una ejecución distinta a la de su texto y sus ficheros de métricas.

**20.**
> si actualizala

Resultado: reescritura de la memoria final con las cuatro soluciones, cargando las métricas desde los ficheros JSON generados por cada notebook en lugar de valores escritos a mano.

---

## Observaciones sobre el proceso

- **Lo más útil** no fue generar código, sino **revisar**: la verificación cruzada detectó un error metodológico en la Estrategia 2 (elegir la arquitectura con el test), varias tablas que no coincidían con las salidas de su propio notebook y una comprobación frágil que podía evaluar una red sin entrenar.
- **Lo que hubo que corregir del modelo**: un error de formato en la generación de los notebooks que concatenaba las líneas de código, una atribución causal equivocada sobre el arranque inestable de un entrenamiento, y una comparación entre validación y test que citaba la época incorrecta.
- **Conclusión práctica**: los resultados escritos en los análisis caducan en cuanto se reejecuta un notebook. Por eso la memoria final carga las métricas desde los ficheros JSON y no las lleva escritas a mano.
