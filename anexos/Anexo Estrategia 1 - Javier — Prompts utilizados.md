## Anexo — Prompts utilizados en la Estrategia 1

### Integrante: Javier Rodríguez Reina
**Grupo 11 — Equipo A** | *Redes entrenadas desde cero* (CNN secuencial / CNN residual) | Noviembre de 2026 | Herramienta: **Claude (Anthropic)** | Selección de los prompts principales

---

#### Sesión 1: Preparación de los datos y primera solución, secciones 0 a 3 (14 nov)

1. **«Explicame primero como funciona y luego hacemos lo que sea con el dataset [...] Yo y mi compañero isaac vamos a hacer lo que corresponde con 1.1.1 Estrategia 1: Entrenar desde cero o from scratch Necesito que me dividas en partes el trabajo para que cada uno hagamos un par de commits»** `[se pega el código de descarga del dataset]`  
   *Finalidad:* entender el dataset asignado y su descarga, y dividir la Estrategia 1 entre los dos integrantes.
2. **«Vale pues vamos a empezar con el fichero de scratch vamos ha hacer el punto 0 que es de la carga de los datos, vamos a seguir la hoja de rutas Cuales son los puntos mas complejos ?»**  
   *Finalidad:* generar el código de preparación y carga de los datos, e identificar las partes más delicadas del trabajo.
3. **«No entiendo lo del tiempo en colab»**  
   *Finalidad:* entender cómo funcionan las sesiones de Colab, por qué se pierde lo entrenado al cerrarse y qué hay que guardar en Drive.
4. **«El problema es que yo voy ha hacer la primera parte del 0-3 y mi compañero las otras, entiendo que necesita mis entrenamientos no ?»**  
   *Finalidad:* entender la diferencia entre compartir el código, la configuración elegida, los *histories* y los pesos entrenados.
5. **«Vamos con el punto 1»**  
   *Finalidad:* generar la inspección del dataset (ejemplos, tamaños, balance por clase y partición, rendimiento al azar) y redactar sus conclusiones.
6. **«Donde pone la rotación suave y donde pone que valor debe utilizarse ?»**  
   *Finalidad:* contrastar el *data augmentation* con la documentación; se aclara que no había un valor fijado y que `RandomRotation(0.10)` equivale a ±36°, no a un giro suave.
7. **«añade esto y déjame un comentario diciendome a mi mismo que hay que revisarlo o hay que ver como lo hacemos con el otro equipo»** `[se pegan las líneas propuestas de RandomRotation(0.03) y RandomZoom(0.10)]`  
   *Finalidad:* reducir la rotación a ±11° con relleno blanco y dejar señalado que el cambio debía acordarse con el equipo B.
8. **«Venga vamos con el dos»**  
   *Finalidad:* generar el *baseline* y las utilidades comunes de entrenamiento, curvas, tabla de resultados y guardado de los *histories*.
9. **«cada vez que ejecuto se me genera este archivo ???»** `[se pega el JSON del baseline]`  
   *Finalidad:* entender qué contiene el JSON de un entrenamiento y cuándo se crea o se reutiliza.
10. **«pero podré volver a entrenar no ??'»**  
    *Finalidad:* comprender cómo forzar un nuevo entrenamiento con `REENTRENAR` y cuándo se cargaría un resultado antiguo.
11. **«Vale okey, pues vamos con el punto 3»**  
    *Finalidad:* generar la función parametrizable `cnn()` y cinco experimentos de arquitectura que cambian un solo factor cada vez; el análisis se redactó después con los resultados de Colab.

---

#### Sesión 2: Revisión y corrección de la CNN secuencial (15 nov)

12. **«Quiero que me revises todo, los resultados, las conclusiones y demas, Es importante que el codigo no sea demasiado complejo pero que responda a lo que se pide bien Solo revisame y hazme un pequeño informe, no modifiques nada»**  
    *Finalidad:* auditar el *notebook* completo; se detecta un fallo que podía evaluar sobre test una red sin entrenar y decisiones que no casaban con sus tablas.
13. **«explica esto mejor pq no lo he entendido Que es el .keras??»** `[se pega la explicación del fallo]`  
    *Finalidad:* entender el fallo de evaluación detectado y la diferencia entre las métricas guardadas (`.json`) y la red entrenada (`.keras`).
14. **«Dime de forma mas clara que hay que hacer para solucionar el 6.2 Ademas dime como el profesor viendo el pdf puede saber si los modelos estan entrenados o no, ya que te bajan nota si no están entrenados»**  
    *Finalidad:* corregir la carga del modelo final y entender cómo evidenciar el entrenamiento en el PDF, como exige el enunciado.
15. **«pero si no existe deberia de proceder a entrenarla no ? La idea es que si tienes los archivos no entrenes nada y si no los tienes procedas a ejecutar lo que haga falta no ???»** `[se pega la celda corregida por la herramienta]`  
    *Finalidad:* corregir la solución propuesta, que se detenía con un error si faltaba el modelo guardado, para que en ese caso lo entrenase.
16. **«Vale con estos cambios entonces, como vamos ? Que quedaría que no esta 100% bien ?»**  
    *Finalidad:* contrastar el trabajo con el enunciado; se detectan problemas al evidenciar el entrenamiento, al justificar la regularización y el *learning rate*, y en la función de descarga.
17. **«QUe es lo de data augmentation que pone todo ¿¿»**  
    *Finalidad:* entender qué es el *data augmentation* y por qué tenía que ser igual en las dos estrategias.
18. **«Vamos a ver, queremos ejecutar ya la ultima vez para cargar todo bien, pero esto lo haremos nosotros en colab, para verificar ya todo, solo tienes que arreglarlo para que nosotros lo ejecutemos correctamente en colab Arreglanos todo y lo ejecutamos y luego volvemos a revisarlo contigo sabes ?»** `[se pega el informe de la revisión anterior]`  
    *Finalidad:* aplicar las correcciones, hacer que cada decisión se tome con la métrica de validación y preparar el reentrenamiento completo.
19. **«Ya ha actualizado mi colega, dime si esta todo bien y todo tiene sentido y si todo esta bien hazme como un informe»**  
    *Finalidad:* verificar la ejecución final y los análisis contra los JSON y las salidas; se detectan una comparación validación → test con la época equivocada y una explicación causal incorrecta.

---

#### Sesión 3: Entender cómo se construye y entrena una CNN (16 nov)

20. **«Dame seccion por sección un resumen de lo que se hace y que conclusiones se saca y pq se sacan esas concluisiones y no otras»**  
    *Finalidad:* entender cada sección del *notebook* y la justificación de sus conclusiones.
21. **«Que es el loss»**  
    *Finalidad:* entender qué mide la función de pérdida y en qué se diferencia de la *accuracy*.
22. **«Dame como un pdf con todo explicado bien anda y te voy preguntando»**  
    *Finalidad:* disponer de una guía de estudio del trabajo realizado sobre la que plantear las dudas.
23. **«Con el 15% de validacion no hacemos validación cruzada ???»**  
    *Finalidad:* distinguir la validación *hold-out* de la validación cruzada y justificar la elección.
24. **«Y el procedimiento para elegir unos paráemtros u otros y demas estaria bien»**  
    *Finalidad:* entender el procedimiento para elegir arquitectura, regularización e hiperparámetros a partir de los resultados.
25. **«Ya pero como construimos las redes, que es lo que hacemos en cada red para ir ajustando partimos de la anterior red entrenada ??»**  
    *Finalidad:* aclarar que cada experimento hereda la configuración elegida, pero no los pesos: cada red se entrena desde cero.
26. **«Que es lo que cambia de cada pasada ?»**  
    *Finalidad:* entender el ciclo de predicción, cálculo del error y corrección de los pesos.
27. **«En el apartado 3, pq no probamos combinaciones entre varios cambios y en la seccion 4 si ???»**  
    *Finalidad:* entender el diseño experimental de un factor cada vez y su limitación, ya que no explora todas las combinaciones de arquitectura.
28. **«El data augmentation es para variar un poco algunas imagenes al azar no ??»**  
    *Finalidad:* precisar que las transformaciones aleatorias se aplican a todas las imágenes de entrenamiento y cambian en cada época.
29. **«Que es cada epoca ??»**  
    *Finalidad:* entender la relación entre época, lote y actualización de los pesos.
30. **«y en el caso 2 y 3 esas epocas que van ajustando ?? No entiendo muy bien la idea de hacer esas epocas ?? Ademas no veo en el codigo donde se decide optar por las 4 capas en lugar de las 5 y demas»**  
    *Finalidad:* entender qué se ajusta en cada época y localizar en el código la selección automática por `val_accuracy`.
31. **«Corrige con la validacion no ?? no con el test»**  
    *Finalidad:* aclarar que los pesos solo se corrigen con el entrenamiento, que la validación sirve para decidir y el test para evaluar al final.
32. **«que es lo de los filtros ?»** `[se pega el diccionario de experimentos de arquitectura]`  
    *Finalidad:* entender qué es un filtro convolucional y qué implica cambiar su número y su tamaño.
33. **«me puedes hacer 2 esquemas ? uno de explicacion de filtro y otro de la red basica que montamos Y otra mas con los cambios que se prueban en el apartado 3 y a que se corresponde cada cosa»**  
    *Finalidad:* visualizar cómo actúa un filtro, la estructura del *baseline* y qué modifica cada experimento de arquitectura.
34. **«Donde se define la primera red básica ?»**  
    *Finalidad:* localizar el *baseline* en el código y relacionar cada capa con su esquema.
35. **«el validation con respecto a las epocas cuando se utiliza ???»**  
    *Finalidad:* entender en qué momento del entrenamiento se mide la validación y dónde se indica en el código.
36. **«Cada epoca modifica los pesos de los filtros ??»**  
    *Finalidad:* aclarar qué parámetros se modifican y que se actualizan en cada lote, no una vez por época.
37. **«pero el conceprto de peso es de cada filtro no ???»**  
    *Finalidad:* distinguir entre un peso individual, un filtro y el sesgo.
38. **«cuantas fotos tienen cada lote ?»**  
    *Finalidad:* relacionar el *batch size* con el número de actualizaciones por época.
39. **«Como se interpretan estas dos gráficas ???»** `[se adjuntan las curvas de loss de exp1_gap y exp2_4bloques]`  
    *Finalidad:* aprender a leer las curvas de entrenamiento y validación para reconocer el sobreajuste.
40. **«que es el loss y cmo se interpreta en la grafica»**  
    *Finalidad:* relacionar el valor de la pérdida con la confianza de las predicciones y con la forma de las curvas.

---

#### Sesión 4: Entender las decisiones de diseño, el sobreajuste y la evaluación (17 nov)

41. **«Tengo una pregunta, pq se ha hecho la red básica asi? venía explicado en la entrega o en el manual se definia asi ??»**  
    *Finalidad:* justificar la arquitectura del *baseline* a partir del enunciado y del material de la asignatura.
42. **«El data augmentation se aplica antes de que la foto entre en la red en cada etapa no ???»**  
    *Finalidad:* comprender en qué punto de la red se aplica el *data augmentation*.
43. **«Y cual es la finalidad??»**  
    *Finalidad:* entender cómo ayuda el *data augmentation* a que la red no memorice las imágenes.
44. **«que hace cada una de las cosas estas ???»** `[se pega el código de las capas del baseline]`  
    *Finalidad:* comprender la función de cada capa del *baseline* y el tamaño de su salida.
45. **«Si pero a alto nivel para que esta cada cosa, los bloques con filtros imagino que para captar rasgos de las fotos»**  
    *Finalidad:* contrastar una interpretación propia sobre la extracción de rasgos y entender las partes de una CNN a alto nivel.
46. **«el cnn es para montar las redes segun los parámetros no ????»**  
    *Finalidad:* comprobar la comprensión de la función parametrizable `cnn()` con la que se construye cada experimento.
47. **«A ver pq utilizamos el test solo al final No sería bueno utilizarlo de manera intermedia para esquivar el overfittig ???»**  
    *Finalidad:* diferenciar el papel de validación y test, y entender por qué decidir con el test sesga la evaluación.
48. **«que es lo que te genera el overfitting ??»**  
    *Finalidad:* entender las causas del sobreajuste, como el exceso de parámetros frente al número de datos.
49. **«pero el validation no utilizamos para entrenar no ??»**  
    *Finalidad:* confirmar que la validación detecta el sobreajuste sin intervenir en el ajuste de los pesos.

---

#### Sesión 5: Segunda solución, CNN residual, y cierre (18–22 nov)

50. **«que debería hacer como individual»** `[se pega la rúbrica de calificación]`  
    *Finalidad:* interpretar los requisitos de dos soluciones por bloque y una por integrante, y concretar la aportación individual.
51. **«Vale han metido otro notebook para hacer la otra red mi compañero ha hecho la base y ahora me toca a mi a partir del punto 4 Dame el primer punto y organizame los siguientes si hace falta algo mas y demas»**  
    *Finalidad:* generar los experimentos de regularización de la CNN residual y planificar las secciones siguientes.
52. **«pero es una red distinta que cumple con la entrega no ???»**  
    *Finalidad:* comprobar que la CNN residual es una segunda solución válida y diferenciada de la secuencial.
53. **«Me he descargado el archivo ejecutado, actualiza si tienes que poner algo en el noteboock y vamos con la seccion 5»** `[se adjunta el notebook ejecutado]`  
    *Finalidad:* redactar el análisis de regularización y generar el código de hiperparámetros; la herramienta preparó también el del modelo final y el de la comparación entre las dos redes.
54. **«Ya he descargado el fichero, revisa que esta todo y que archivos me tengo que descargar»** `[se adjunta el notebook ejecutado]`  
    *Finalidad:* verificar la ejecución completa, redactar los análisis de las secciones 5 a 7 a partir de sus salidas e identificar los resultados que debían guardarse en el repositorio.
55. **«Si yo ejecuto otra vez el codifgo de la version strategia 1 b y tengo los archivos en drive se sobreescriben o no Es que quiero hacer una ejecución completa de todo»**  
    *Finalidad:* entender qué resultados se reutilizan y cuáles se sobrescriben al repetir la ejecución completa.

---

#### Observaciones sobre el uso de la herramienta

- **Se utilizó para programar, redactar, revisar y aprender.** Claude generó código y redactó análisis de las secciones 0 a 3 de la CNN secuencial y 4 a 7 de la residual. Los entrenamientos completos se ejecutaron en Colab y sus salidas se usaron para redactar los análisis. También se utilizó para resolver dudas sobre la metodología.
- **Buena parte del uso fue para entender el trabajo.** Las sesiones 3 y 4 se dedicaron a preguntar cómo funcionan los filtros, los pesos, las épocas, la *loss*, el sobreajuste y la validación, y a relacionar esos conceptos con el código y las curvas del proyecto.
- **Las revisiones detectaron fallos relevantes:** una celda que podía evaluar una red sin entrenar, un modelo final que no era el mejor en validación y cifras que no coincidían con las salidas.
- **También hubo que corregir a la herramienta:** su primer arreglo de la carga del modelo se detenía con un error en lugar de entrenar, y su primera versión de la descarga de datos no estaba encapsulada en una función, como recomienda el enunciado.
- **Conclusión práctica:** que el código funcione no garantiza que el análisis sea correcto. Es necesario contrastar lo que propone la herramienta con el enunciado, las curvas y las métricas de cada ejecución.
