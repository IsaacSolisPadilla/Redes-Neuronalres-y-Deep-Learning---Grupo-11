# Estrategia 1 — CNN desde cero (Equipo A)

Notebook: `notebooks/01_estrategia1_scratch.ipynb` · Rama: `estrategia-1-scratch`

No se trata de acertar a la primera, sino de dejar por escrito una **secuencia de experimentos** donde cada decisión esté respaldada por una métrica. El profesor evalúa el razonamiento tanto como el resultado.

## Pasos

1. **Baseline sin regularización.** 3 bloques `Conv + MaxPooling`, `Flatten`, `Dense`. Sin dropout, sin BN, sin augmentation. Es a propósito: necesitáis *ver* el sobreajuste para justificar después cada técnica.
2. **Arquitectura.** Variad **un factor cada vez**: profundidad (3/4/5 bloques), anchura (32-64-128 vs. 64-128-256), kernel 3×3 vs. 5×5, `Flatten` vs. `GlobalAveragePooling2D`.
3. **Regularización** (lo que más puntúa), añadiéndolas **de una en una**:
   - Batch Normalization
   - Dropout (0.2 / 0.3 / 0.5)
   - Weight regularization `l2(1e-4)` vs. `l2(1e-3)`
   - Data augmentation (flip horizontal, rotación y zoom suaves; **flip vertical no**: un zapato boca abajo no existe en el dataset)
   - Early stopping + ReduceLROnPlateau
4. **Hiperparámetros.** Adam vs. SGD+momentum; learning rate 1e-2 / 1e-3 / 1e-4; batch size 32 vs. 64.
5. **Modelo final.** Entrenar la mejor configuración y evaluar **una sola vez** sobre test: accuracy, F1 macro, matriz de confusión y ejemplos de errores.

Con 15 000 imágenes y solo 3 clases este problema es fácil: esperad accuracies altas desde el principio. Eso hace que el sobreajuste se vea más en la *loss* de validación que en la accuracy — mirad las dos curvas.

## Tabla de experimentos (mantenedla viva, no la rellenéis al final)

| # | Arquitectura | Regularización | LR / Optim. | Épocas | Acc. val | Acc. test | Decisión |
|---|---|---|---|---|---|---|---|
| 0 | 3 bloques 32-64-128, Flatten, Dense 128 (4,29 M parám.) | ninguna | 1e-3 Adam | 25 | 0.984 (ép. 16) | — | baseline. Sobreajuste desde la época 4 (mín. val_loss 0.075 → 0.187 al final; train acc 1.000). Siguiente: reducir la Dense (GAP / más bloques) |
| 1 | GAP en vez de Flatten (110 K parám.) | ninguna | 1e-3 Adam | 25 | 0.957 (ép. 23) | — | descartado: le falta capacidad, aprende lento |
| 2 | **4 bloques 32-64-128-256** (2,49 M parám.) | ninguna | 1e-3 Adam | 25 | **0.988** (ép. 23) | — | **elegida**: mejor val_acc, val_loss final 0.104 (vs 0.187) y -42 % parámetros |
| 3 | 5 bloques 32-…-512 (2,62 M parám.) | ninguna | 1e-3 Adam | 25 | 0.980 (ép. 23) | — | descartado: mapa 4×4, pierde resolución |
| 4 | anchura 64-128-256 (8,76 M parám.) | ninguna | 1e-3 Adam | 25 | 0.983 (ép. 23) | — | descartado: igual que el baseline con el doble de parámetros y tiempo |
| 5 | kernel 5×5 (4,45 M parám.) | ninguna | 1e-3 Adam | 25 | 0.977 (ép. 20) | — | descartado: peor accuracy y más sobreajuste (val_loss final 0.218) |
| 6 | 4 bloques (exp. 2) | … | | | | — | sección 4 (regularización) |

Solo la fila final rellena *Acc. test*.

## Hecho cuando

- [ ] 6–8 experimentos documentados con su justificación
- [ ] Las 5 técnicas de regularización usadas y comentadas
- [ ] Curvas generadas en el notebook
- [ ] Evaluación final sobre test + matriz de confusión
- [ ] Notebook ejecutado de arriba abajo sin errores
