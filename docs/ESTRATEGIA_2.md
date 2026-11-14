# Estrategia 2 — Red pre-entrenada (Equipo B)

Notebook: `notebooks/02_estrategia2_transfer.ipynb` · Rama: `estrategia-2-transfer`

El enunciado exige **comparar al menos dos arquitecturas** de ImageNet y quedarse con la mejor. La comparación tiene que ser justa: mismas épocas, mismo split, misma cabeza.

## Pasos

1. **Comparar backbones** (10 épocas cada uno, backbone congelado, misma cabeza `GAP → Dropout → Dense`):
   - MobileNetV2 (~3.5 M params, rápida)
   - ResNet50 (~25 M params, clásica)
   - opcional: EfficientNetB0 o DenseNet121
   Registrad accuracy de validación, tiempo por época y nº de parámetros. Elegid ganadora y **justificadlo**.
2. **Transfer learning**: backbone congelado, entrenad solo la cabeza hasta que la validación se estanque.
3. **Fine-tuning**: descongelad el último tercio del backbone y bajad el LR a **1e-5**. Comparad con la fase anterior: ¿cuánto aporta?
4. **Regularización**: mismo augmentation que el Equipo A, dropout, L2 en la cabeza, early stopping.
5. **Evaluación final** sobre test, una sola vez.

## Tres trampas que cuestan horas

1. Cada familia tiene **su propio `preprocess_input`** (`tf.keras.applications.resnet50.preprocess_input`, etc.). Usar el que no toca no da ningún error: solo baja la precisión.
2. Después de cambiar `trainable` hay que **recompilar** el modelo, o Keras sigue con el grafo anterior.
3. Las capas `BatchNormalization` del backbone se dejan congeladas y se llama al backbone con `training=False`. Si no, sus estadísticas se desbaratan.

## Tabla de experimentos

| # | Backbone | Fase | % descongelado | LR | Épocas | Acc. val | Acc. test | Decisión |
|---|---|---|---|---|---|---|---|---|
| 0 | MobileNetV2 | TL | 0 % | 1e-3 | 10 | | — | |
| 1 | ResNet50 | TL | 0 % | 1e-3 | 10 | | — | |
| 2 | ganadora | FT | ~30 % | 1e-5 | | | | |

## Hecho cuando

- [ ] ≥ 2 arquitecturas comparadas en igualdad de condiciones
- [ ] Justificación de la elegida (precisión **y** coste)
- [ ] Fases TL y FT separadas, con sus curvas
- [ ] Regularización aplicada y comentada
- [ ] Evaluación final sobre test + matriz de confusión
