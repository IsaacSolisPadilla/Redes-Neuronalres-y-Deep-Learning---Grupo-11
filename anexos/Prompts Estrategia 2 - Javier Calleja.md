# Anexo — Prompts utilizados en la Estrategia 2

## Integrante: Javier Calleja
**Grupo 11 — Equipo B** | *Transfer learning y fine-tuning* (`ResNet50` / `MobileNetV2`) | Noviembre de 2026 | Herramienta: **GEMINI (GOOGLE)**

### Registro de Preguntas de la Sesión

1. **Silenciar salida al descomprimir en Colab**
   > ¿Cómo hacer para no mostrar los ficheros descomprimidos en la celda resultado? *(Captura ejecutando `!unzip shoe-vs-sandal-vs-boot-dataset-15k-images.zip -d my_dataset` con salida truncada de 5000 líneas)*

2. **Congelación de capas y *Batch Normalization* en *Fine-Tuning***
   > ¿Qué es esto?
   > ```python
   > # Congelamos hasta el bloque conv5 (capa 143) y mantenemos congeladas todas las BatchNorm
   > for i, layer in enumerate(base_model.layers):
   >     if i < 143 or isinstance(layer, layers.BatchNormalization):
   >         layer.trainable = False
   > ```

3. **Mutabilidad de objetos modelo en funciones de entrenamiento**
   > La variable `modelo` se modifica y puedo trabajar con el modelo modificado fuera de la función. *(Captura de la función `def entrenar(nombre, modelo, epocas, callbacks=None):`)*

4. **Creación de función de evaluación en conjunto de test**
   > Modifica el código para hacer una función similar a la de la imagen para testear el modelo:
   > ```python
   > # 1. Evaluación global en el conjunto de prueba (datos nunca vistos)
   > test_loss, test_acc = model_resnet.evaluate(test_ds)
   > print(f"\nLoss en Test: {test_loss:.4f} | Accuracy en Test: {test_acc:.4f}")
   >
   > # 2. Extraer etiquetas reales y predicciones lote a lote de test_ds
   > y_true = []
   > y_pred = []
   >
   > for imagenes, etiquetas in test_ds:
   >     predicciones = model_resnet.predict(imagenes, verbose=0)
   >     y_true.extend(np.argmax(etiquetas.numpy(), axis=1))
   >     y_pred.extend(np.argmax(predicciones, axis=1))
   >
   > y_true = np.array(y_true)
   > y_pred = np.array(y_pred)
   >
   > # Nombres de las clases (['Boot', 'Sandal', 'Shoe'])
   > nombres_clases = ['Boot', 'Sandal', 'Shoe']
   >
   > # 3. Informe detallado por clase (Precision, Recall, F1-Score)
   > print("\n--- Classification Report ---")
   > print(classification_report(y_true, y_pred, target_names=nombres_clases))
   >
   > # 4. Matriz de confusión visual
   > cm = confusion_matrix(y_true, y_pred)
   > disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=nombres_clases)
   >
   > fig, ax = plt.subplots(figsize=(6, 6))
   > disp.plot(cmap="Blues", ax=ax, values_format="d")
   > plt.title("Matriz de Confusión - ResNet50 (Test Set)")
   > plt.show()
   > ```

5. **Bucle de evaluación sobre diccionario de modelos**
   > Código `for` para evaluar los 2 modelos con la función propuesta. *(Captura de `BACKBONES`, `def construir(nombre):` y el bucle `for nombre in BACKBONES:`)*

6. **Explicación de arquitectura y entrenamiento de *backbones***
   > *(Captura de las celdas de definición de `BACKBONES`, `construir(nombre)` y bucle de entrenamiento de `ResNet50` y `MobileNetV2`)*

7. **Bucle `for` de evaluación siguiendo el patrón de `entrenar`**
   > Bucle `for` para evaluar los 2 modelos con la función que me has pasado similar al código con `entrenar` de la imagen.

8. **Filtrado de métricas en DataFrame comparativo**
   > ¿Cómo hacer para quedarse con los valores de interés en la comparativa de estos 2 modelos? *(Captura intentando filtrar `predicciones.items()` hacia `df_comparativa`)*

9. **Análisis comparativo de resultados en Test**
   > Compara resultados. *(Captura de la tabla `=== COMPARATIVA EN EL CONJUNTO DE TEST ===` entre `ResNet50` y `ResNet50_FT`)*

10. **Visualización de imágenes en rejilla**
    > Adaptar mi código:
    > ```python
    > # Escogiendo y mostrando una imagen al azar del conjunto de test para comprobar que ha sido correcta el volcado del dataset
    > idx = np.random.randint(1, 5000)
    > img = cv2.imread(DATA_DIR + '/Shoe/Shoe (' + str(idx) + ').jpg', cv2.COLOR_BGR2RGB)
    > img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    > plt.imshow(img)
    > ```
    > A este:
    > ```python
    > rng = random.Random(SEED)
    > fig, axes = plt.subplots(len(CLASES), 5, figsize=(13, 6.5))
    > for fila, clase in zip(axes, CLASES):
    >     ficheros = sorted((pathlib.Path(DATA_DIR) / clase).glob('*'))
    >     for ax, f in zip(fila, rng.sample(ficheros, 5)):
    >         img = Image.open(f)
    >         ax.imshow(img)
    >         ax.set_title(f'{clase} · {img.size[0]}×{img.size[1]}', fontsize=9)
    >         ax.axis('off')
    > plt.suptitle('Ejemplos originales por clase', fontsize=13)
    > plt.tight_layout()
    > plt.show()
    > ```
    > para que se muestren las muestras en rejilla.

11. **Parámetros de Keras**
    > ¿Qué es `subset="both"`?

12. **Carga y particionado de datos**
    > ```python
    > # 1. Carga de datos usando IMG_SIZE: genial, coge el nombre del directorio como la clase, se lo comento al equipod p
    > train_ds, val_test_ds = keras.utils.image_dataset_from_directory(
    >     DATA_DIR,
    >     validation_split=0.3,         # 30% para del dataset validation(15%) y test(15%)
    >     subset="both",
    >     seed= SEED,                   # Hyperparámetros acordados por el equipo
    >     image_size=IMG_SIZE,
    >     batch_size=BATCH_SIZE,
    >     label_mode="categorical"      # Por supuesto
    > )
    > ```

13. **Explicación del flujo de división**
    > Explica.

14. **Configuración de optimizador**
    > `optimizer=keras.optimizers.Adam(learning_rate=1e-3),`

15. **Inspección de arquitectura (`GlobalAveragePooling2D`)**
    > Explica `global_average_pool` en la imagen del `model.summary()`.

16. **Comparación entre modelos**
    > ¿Si hubiera que comparar con este modelo hecho a mano, a partir de qué parte se debería inspeccionar?

17. **Fases de entrenamiento en Transfer Learning**
    > ¿Qué quiere decir `# 2. Entrenar las capas nuevas de la cabecera`?

18. **Depuración de errores al entrenar**
    > Me ha dado un error, ¿no se han descomprimido las imágenes?

19. **Captura de error `InvalidArgumentError`**
    > *(Captura mostrando el error `INVALID_ARGUMENT: Input is empty` en `DecodeImage`)*

20. **Gestión de dataset comprimido**
    > Quiero empezar desde cero a descomprimir, ¿cómo borro el dataset?

21. **Uso de la interfaz gráfica de Colab**
    > ¿Desde aquí lo puedo hacer? *(Captura mostrando el menú del explorador de archivos de Colab)*

22. **Verificación de archivos descomprimidos**
    > *(Captura con la salida `14997` al contar ficheros)*

23. **Normalización de pesos**
    > ¿Se puede utilizar *weight normalization* en las capas de salida fuera de ResNet? *(Captura del `model.summary()`)*

24. **Regularización de pesos**
    > ¿Estoy aplicando *weight regularization*?

25. **Búsqueda de *pipelines* en la documentación del curso**
    > Dónde se habla de *pipeline* en estos documentos. *(Adjuntando `07MIAR_VC08_CNN_interpretation.ipynb`, `07MIAR_VC10_CNN_interpretation.ipynb`, `07MIAR_VisualizandoCNN.ipynb`, `ForwardBackprop(1).pdf`, `Generación_de_Secuencias_y_Arquitectura_Transformer.pdf`, `07MAIR_VC02_VC03_Introducción a Deep Learning_Jupyter.ipynb`, `07MAIR_VC10_Más_allá_Colab.ipynb`, `07MIAR_clase01b_Intro Redes Neuronales.ipynb`, `07MIAR_DeepLearning_Texto_Secuencias (2)(1).pdf` y `07MIAR_Generative_Adversarial_Networks(1).pdf`)*

26. **Localización de técnicas de regularización y aumento de datos**
    > Dónde se dan técnicas de mejora del rendimiento mediante *weight regularization*, *dropout*, *batch normalization*, *data augmentation*.

27. **Generación de índice de contenidos**
    > Haz un índice del contenido de los documentos y notebook que te he pasado.

28. **Error `403 Forbidden` al descargar dataset de Kaggle**
    > *(Captura ejecutando `!kaggle competitions download -c shoe-vs-sandal-vs-boot-dataset-15k-images` con error `403 Client Error: Forbidden`)*

29. **Propósito de `BASE_FOLDER` y montaje de Google Drive**
    > ¿Para qué sirve? *(Captura de la sección "1.6 Ejemplo de escritura de datos tomando como referencia un BASE_FOLDER")*

30. **Salida vacía con `%%capture` y rutas con espacios**
    > ¿Por qué no se muestra nada? *(Captura ejecutando `%%capture` y `!ls my_dataset/Shoe vs Sandal vs Boot Dataset/Shoe/Shoe`)*

31. **Error de acceso a directorio por espacios en ruta**
    > *(Captura comentando `#%%capture` y mostrando los errores `ls: cannot access` por espacios sin comillas)*

32. **Fallo al exportar cuaderno a PDF con `nbconvert` y LaTeX**
    > No se crea nada en `BASE_FOLDER`. *(Log de `apt` y `nbconvert` con caracteres corruptos `␣` y `,!`, más captura de la carpeta vacía en Google Drive)*

33. **Tiempo de ejecución al instalar `texlive` en Colab**
    > Lleva mucho tiempo creando el PDF. *(Captura de la consola de Colab en `Building format(s) --all. This may take some time...` tras 3 min 31 s)*

34. **Persistencia de paquetes instalados al guardar el notebook**
    > Después, ¿se puede guardar el notebook para no tener que instalar todo esto de nuevo?

35. **Limitación del tamaño de las celdas de resultado al exportar a PDF**
    > ¿Cómo limitar el tamaño de la celda de resultado que al generar PDF ocupa demasiado?
