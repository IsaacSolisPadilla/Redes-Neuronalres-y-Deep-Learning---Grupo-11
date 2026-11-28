# Anexo — Prompts utilizados en la Estrategia 2

## Integrante: José Guzmán Arce Sáez
**Grupo 11 — Equipo B** | *Transfer learning y fine-tuning* (`ResNet50` / `MobileNetV2`) | Noviembre de 2026 | Herramienta: **Claude (Anthropic)**

> Relación de los mensajes enviados a Claude (Anthropic) durante el desarrollo y la revisión de la Estrategia 2, ordenados cronológicamente en tres sesiones de trabajo. El texto de cada *prompt* es el original (erratas incluidas). Cuando el mensaje incluía código, una salida de ejecución o un fichero adjunto, se indica entre corchetes en lugar de reproducirlo. Se omiten confirmaciones breves («listo», «estoy aquí», «están ejecutándose», «vale, siguiente celda»...) y dos mensajes sin texto que solo adjuntaban resultados de entrenamiento.

---

### Sesión 1: Puesta en marcha y construcción del notebook (14-nov)

1. **«Ayúdame con la práctica de programaicón»**  
   *Finalidad:* arranque; Claude revisa enunciado, repositorio y ramas.
2. **«vale, yo estoy en la estrategia 2, y tengo que hacer lo que falta»**  
   *Finalidad:* delimitar el alcance a la Estrategia 2.
3. **«cambia a la rama estrategia2, a ver qué hay»**  
   *Finalidad:* inspeccionar el trabajo previo de Javier Calleja.
4. **«a ver, no quiero que borres ni subas nada, restaura lo que hay y cambia a la rama de estrategia 2 para trabajar ahí»**  
   *Finalidad:* restricción de seguridad: sin borrar ni subir nada al repositorio.
5. **«no lo reescribas, quiero hacerlo yo en colab, ve diciéndome los pasos que así aprendo»**  
   *Finalidad:* trabajo guiado paso a paso; el alumno edita el *notebook* en Colab.
6. **«varias preguntas, está ejecutando la primera celda, qué hace? estoy ejecutándolo en google colab, ¿qué pasaría con las rutas de onedrive?»**  
   *Finalidad:* entender la celda de descarga y dónde se guardan los ficheros en Colab.
7. **«esta celda qué hace»**  
   *Finalidad:* entender la celda de rutas y montaje de Drive.
8. **«¿para qué hace falta el ipynb si sólo son las instrucciones del enunciado??»**  
   *Finalidad:* aclarar el papel del *notebook* de la plantilla en la exportación a PDF.
9. **«no rompo nada si borro esos imports? que no quiero estropear el trabajo de javier»**  
   *Finalidad:* limpiar *imports* sin romper el código del compañero.
10. **«tengo esto ahora, qué cambio?»** `[se pega la celda de imports y variables globales]`  
    *Finalidad:* revisión de la celda de configuración.
11. **«qué hace el set_random_seed?»**  
    *Finalidad:* comprender la reproducibilidad.
12. **«Siguiente que voy a ejecutar:»** `[se pega la celda de carga y split de datos]`  
    *Finalidad:* revisión del *split* 70/15/15.
13. **«he dejado la que ya había, imprime esto: Found 15000 files belonging to 3 classes. Using 10500 files for training. Using 4500 files for validation. Lotes -> Train: 329 | Val: 70 | Test: 71»**  
    *Finalidad:* verificar el resultado del *split*.
14. **«antes de pasar al siguiente, dime qué lineas hay que cambiar para utilizar int en vez de float»**  
    *Finalidad:* reducir el uso de memoria (caché en `uint8`).
15. **«vale, modifica lo justo y necesario y deja el formato original y los comentarios»**  
    *Finalidad:* cambio mínimo conservando el formato de la celda original.
16. **«Me sale esto:»** `[salida del split]` **«Otra pregunta, que nunca he trabajado con colab y github, cuando yo guarde en colab se crea un commit en github?»**  
    *Finalidad:* entender cómo se guardan los cambios entre Colab y GitHub.
17. **«siguiente!»** `[se pega la celda de data augmentation]`  
    *Finalidad:* revisar el *data augmentation* acordado entre equipos.
18. **«A ver, quiero todo lo más sencillo posible, que me está costando seguir esta asignatura, entiendo que debo crear una celda en algún sitio, dime dónde, y qué código tengo que pegar, y luego explícame el código (que sea lo más sencillo posible, sin florituras)»**  
    *Finalidad:* celda de utilidades (`entrenar` y `pintar_curvas`), explicada de forma sencilla.
19. **«¿no puedo hacerlo después de las celdas del trabajo de Javier?»**  
    *Finalidad:* decidir dónde colocar la celda.
20. **«¿qué sitio sería ese entonces? ¿dónde acaban las celdas de Javier?»**  
    *Finalidad:* localizar el punto exacto del *notebook*.
21. **«vale, ya la he pegado y ejecutado, qué más añado»**  
    *Finalidad:* siguiente paso: comparativa de *backbones*.
22. **«pero yo no he hecho nada de mobilenet»**  
    *Finalidad:* aclarar que `MobileNetV2` se incorpora en la comparativa.
23. `[mensaje sin texto: resultados de la comparativa ResNet50 / MobileNetV2]`  
    *Finalidad:* elegir arquitectura y redactar el análisis.
24. **«¿por qué ha hecho un epoch 4/30 solo?»**  
    *Finalidad:* entender el funcionamiento del `EarlyStopping` en el *transfer learning*.
25. `[mensaje sin texto: curvas y tabla del fine-tuning]`  
    *Finalidad:* analizar el *fine-tuning* y redactar su texto.
26. **«lo dejamos de momento, lo voy a subir a github»**  
    *Finalidad:* cierre de sesión y preparación de la subida al repositorio.

---

### Sesión 2: Revisión completa, resultados y textos finales (hasta el 19-nov)

1. **«Échame una mano a revisar la práctica de Redes. No toques nada de momento, lo que tengo que hacer es la Estrategia 2, tendrás que cambiar de rama en el repo.»**  
   *Finalidad:* revisión de solo lectura del estado de la Estrategia 2.
2. **«no, ve contándome paso a paso que hay que cambiar y lo hago yo, que lo haré en collab»**  
   *Finalidad:* cambios guiados paso a paso.
3. **«haz un git pull por si hay algún cambio más, y prepara un informe con todos los cambios que habría que hacer, por favor además, en la estrategia-1 han descargado la carpeta resultados con histories y modelos, mira a ver cómo se puede guardar... ¿lo hago en colab o en jupyter?»**  
   *Finalidad:* informe de cambios pendientes, guardado de resultados como la Estrategia 1 y elección de entorno.
4. **«ya he hecho el git pull, pero deberías tener credenciales»**  
   *Finalidad:* actualizar el estado del repositorio.
5. **«¿qué es histories y qué es modelos?»**  
   *Finalidad:* entender qué se guarda en cada carpeta de resultados.
6. **«vale, entonces cómo podría modificar el entrenar para hacerlo igual? que intente cargarlo y sino existe que lo entrene, y si existe que lo cargue»**  
   *Finalidad:* función `entrenar()` con caché de `history` y pesos.
7. **«ya he cambiado el método, dime qué lineas tengo que cambiar para que se guarden y cuáles tengo que ejecutar»**  
   *Finalidad:* adaptar las llamadas y planificar la ejecución completa.
8. **«no entiendo el 4c dónde tengo que ponerlo»**  
   *Finalidad:* ubicar la celda de métricas finales.
9. **«Me da error»** `[traceback: KeyError: 'ResNet50_LayerBatch']`  
   *Finalidad:* depurar un error de estado de la sesión de Colab.
10. **«dime otra vez el contenido de la celda #Utilidades, que me falla porque no encuentra la función entrenar»**  
    *Finalidad:* recuperar la celda de utilidades completa.
11. **«Dime los cambios que hay que meter en las conclusiones:»** `[se pega el texto de las conclusiones]` **«Muéstramelos si puede ser como un git diff o algo así, highlighted los cambios»**  
    *Finalidad:* revisión de las conclusiones en formato *diff*.
12. **«Dame el texto corregido para copiar, pero mantén el tono»**  
    *Finalidad:* versión corregida de las conclusiones.
13. **«dime de dónde hay que sacar los datos para rellenar las conclusiones, o mejor, te paso el fichero y lo ves tu»**  
    *Finalidad:* localizar las cifras que faltan en las salidas.
14. **«dame las conclusiones ya rellenas por favor»**  
    *Finalidad:* conclusiones con cifras reales.
15. **«ahí va, revisa datos y demás cosas y dime si tengo que cambiar más cosas aparte de las conclusiones»** `[se adjunta el notebook ejecutado]`  
    *Finalidad:* revisión final de cifras y textos antes de la entrega.
16. **«no me genera el PDF»** `[salida de nbconvert: xelatex not found]`  
    *Finalidad:* resolver la exportación a PDF en Colab.

---

### Sesión 3: Comparación con la versión anterior (19-nov)

1. **«me puedes hacer un documento comparando los cambios entre las versiones que he subido yo hoy y lo que había subido Javier los días de antes, hablo de la estrategia 2, haz un pull antes de empezar por si hay algo nuevo, y NO subas nada»**  
   *Finalidad:* documento comparativo de versiones de la Estrategia 2, sin subir nada al repositorio.
