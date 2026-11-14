# 07MIAR — Deep Vision in classification tasks · Grupo 11

Proyecto de la asignatura **Redes Neuronales y Deep Learning** (VIU).
Comparar dos estrategias de clasificación de imágenes con CNNs sobre el dataset asignado.

**Dataset:** [Shoe vs Sandal vs Boot](https://www.kaggle.com/datasets/hasibalmuzdadid/shoe-vs-sandal-vs-boot-dataset-15k-images)
`hasibalmuzdadid/shoe-vs-sandal-vs-boot-dataset-15k-images` — 15 000 imágenes, 3 clases (Shoe, Sandal, Boot), 136×102 px.
Rendimiento estocástico a batir: **0.33**.

## Reparto

| Equipo | Estrategia | Notebook | Instrucciones | Rama |
|---|---|---|---|---|
| **A** | CNN desde cero | `notebooks/01_estrategia1_scratch.ipynb` | [docs/ESTRATEGIA_1.md](docs/ESTRATEGIA_1.md) | `estrategia-1-scratch` |
| **B** | Red pre-entrenada (TL + fine-tuning) | `notebooks/02_estrategia2_transfer.ipynb` | [docs/ESTRATEGIA_2.md](docs/ESTRATEGIA_2.md) | `estrategia-2-transfer` |

Al final, entre los cuatro: `notebooks/03_memoria_final.ipynb` → PDF → lo sube cada uno a CampusVIU.

## Acuerdos previos (para que la comparativa valga)

Antes de separaros, poned esto en común y **no lo cambiéis sin avisar**:

- `SEED = 42`
- Splits **70 / 15 / 15** con `image_dataset_from_directory(validation_split=..., seed=SEED)`
- `IMG_SIZE = (128, 128)` para la Estrategia 1 (las imágenes originales son 136×102, no hace falta más)
  y `(224, 224)` para la Estrategia 2, porque es lo que esperan las redes de ImageNet. **Hay que decirlo en la memoria.**
- `BATCH_SIZE = 32`
- El mismo bloque de data augmentation en las dos estrategias
- Métricas: accuracy, precision/recall/F1 macro y matriz de confusión
- **El test se evalúa una sola vez**, al final de cada estrategia

## Cómo trabajar

Los notebooks son esqueletos: secciones, instrucciones y celdas `# TODO`. Las celdas de descarga de Kaggle, Drive y exportación a PDF vienen del notebook del profesor y ya están hechas.

```bash
git checkout estrategia-1-scratch   # o estrategia-2-transfer
# subir el notebook a Colab, trabajar, descargarlo y hacer commit
```

En Colab: *Entorno de ejecución → Cambiar tipo de entorno → GPU*.

## Entrega

Un único PDF por alumno, generado con `nbconvert` desde el notebook de memoria, con **todas las salidas visibles** (el entrenamiento tiene que verse). Nada de redes sin entrenar.

Repaso antes de entregar, según el enunciado:

- [ ] El PDF incluye el **enunciado** y su **ejecución** (sección 0 de la memoria)
- [ ] Aparece el proceso completo de **las dos** estrategias: carga, inspección, acondicionamiento, entrenamiento y validación
- [ ] Las redes están **entrenadas** y se ve el proceso (log de `fit`, curvas)
- [ ] Todas las gráficas se **generan en el notebook**, ninguna pegada como imagen
- [ ] Secciones y subsecciones numeradas, para que el PDF salga ordenado
- [ ] Comentarios concisos en el código
- [ ] Última sección de **discusión y conclusiones**
- [ ] Se trabaja respecto a un `BASE_FOLDER`
- [ ] Los datos se cargan con la **API de Kaggle**, mediante una función
- [ ] `Restart & Run All` sin errores antes de generar el PDF
- [ ] El PDF lo sube **cada integrante** a CampusVIU
