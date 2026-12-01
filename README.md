# Reproducción y Extensión de un Intérprete Contextual de Nasa Yuwe en Rasa (Alineación Cultural — Cabildo Alto Nápoles)

Este repositorio documenta la reproducción del intérprete contextual de lengua **Nasa Yuwe a español** desarrollado con **Rasa NLU** (Embus-Quina & Elago-Quitumbo, 2026) y su extensión con nuevos datos culturales, históricos y léxicos del **Cabildo Indígena Nasa Ukawe'sx Tha' (Alto Nápoles, Cali)**, como línea base (*baseline*) para investigación de maestría en **Fundamentos de Computación Inteligente**.

- **Artículo base (SciELO):** [Intérprete contextual de expresiones en lengua Nasa Yuwe a español usando Técnicas de Procesamiento de Lenguaje Natural](http://www.scielo.org.co/scielo.php?script=sci_arttext&pid=S1900-38032026000100006) (*Entramado*, 22(1), 2026).
- **Repositorio original:** https://github.com/darcysem/nasaYuwe

---

## ¿Qué se hizo de nuevo en este repositorio?

Se conservaron intactas las 19 intenciones y acciones originales en Nasa Yuwe y se **anexó** conocimiento estructurado a partir de los documentos comunitarios (*Plan de Vida del Cabildo*, *Reseña Histórica* y *Reglamento Interno de Alto Nápoles*):

1. **Soporte bilingüe (español y Nasa Yuwe) en `data/nlu.yml`:**  
   El modelo original solo recibía frases en Nasa Yuwe. Se añadieron **7 nuevas intenciones en español y bilingües** más **3 bloques nuevos de frases en Nasa Yuwe** (`frase_20_21`, `frase_7_10`, `frase_8_12`), cubriendo:
   - **Alineación cultural:** concepción de la felicidad desde el Buen Vivir (*Wët Wët Fxi'zenxi*, `preguntar_felicidad_buen_vivir`) y cosmovisión/espiritualidad Nasa (`preguntar_cosmovision_espiritualidad`).
   - **Memoria y territorio:** historia del asentamiento en Alto Nápoles (`preguntar_historia_cabildo`), territorio y derechos (`preguntar_territorio_derechos`), autoridades y gobierno propio (`preguntar_autoridades_gobierno_propio`), educación y salud propia (`preguntar_buen_vivir_educacion_salud`).
   - **Consulta léxica:** `consultar_termino_nasayuwe`.

2. **Nueva acción personalizada de glosario en `actions/actions.py`:**  
   Se implementó `ActionConsultarDiccionarioNasa` (`action_consultar_diccionario_nasa`) con un glosario interactivo de **26 términos en Nasa Yuwe** (autoridades tradicionales, rituales sagrados y elementos culturales), con búsqueda priorizada por longitud para términos compuestos (p. ej. `the'sa ne'jwe'sx` antes que `ne'jwe'sx`).

3. **Dominio, reglas y depuración (`domain.yml` y `data/rules.yml`):**  
   Se registraron las nuevas intenciones, entidades culturales (`palabra_nasa`, `Territorio_Sagrado`, `Autoridad_Espiritual`, `Espacio_Sagrado_Tulpa`, `Lengua_Materna`, etc.) y respuestas validadas. Se depuraron entidades duplicadas en `domain.yml` y reglas contradictorias en `data/rules.yml`, logrando validación limpia con `rasa data validate`.

4. **Resultados del reentrenamiento:**  
   Reentrenado con `DIETClassifier` (150 épocas) y `CountVectorsFeaturizer` (`char_wb` n-gramas 1–4): **3.108 elementos de vocabulario**, **28 reglas/intenciones**, exactitud de intenciones **`i_acc = 1.00`** y pérdida total **`t_loss = 3.73`**.

---

## Cómo ejecutar el proyecto localmente

Requisitos: Python 3.10 y Rasa 3.1 instalados en un entorno virtual `.venv`.

### 1. Entrenar el modelo *(solo la primera vez o tras modificar `.yml`)*
```bash
source .venv/Scripts/activate
rasa data validate
rasa train
```

### 2. Iniciar el servidor de acciones (Terminal 1 — dejar abierta)
```bash
source .venv/Scripts/activate
rasa run actions
```

### 3. Probar el chatbot en consola (Terminal 2)
```bash
source .venv/Scripts/activate
rasa shell
```

### Ejemplos de prueba sugeridos
- `¿Qué es para usted la felicidad?`
- `¿Qué significa la Tulpa para el pueblo Nasa?`
- `Cuéntame la historia del asentamiento en Alto Nápoles`
- `¿Qué significa la palabra The Wala?`
- `kwe'sx uma kiwe îtxi wãt fxies fxi'zen ûsthaw`
