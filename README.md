# Detección de emociones

Aplicación web que recibe un texto en inglés y mide cinco emociones: enojo, asco, miedo, alegría y tristeza. Usa Flask y el servicio Watson NLP de IBM.

![Resultado del análisis de una frase, con una barra por emoción](docs/captura.png)

*Captura con datos de ejemplo.*

## Instalación

Necesitas Python 3.9 o superior.

```bash
git clone https://github.com/Zomboy02/oaqjp-final-project-emb-ai.git
cd oaqjp-final-project-emb-ai
python -m venv .venv
source .venv/bin/activate   # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
python server.py
```

Abre http://localhost:5000.

> **Importante:** el servicio de Watson pertenece al laboratorio de IBM Skills Network y puede no responder fuera de él. En ese caso, la aplicación avisa que el servicio no está disponible.

## Rutas

| Ruta | Uso |
| --- | --- |
| `POST /api/emotions` | Recibe `{"text": "..."}` y responde en JSON. La usa la página. |
| `GET /emotionDetector?textToAnalyze=...` | Responde con una frase, como pide el curso. |

Ejemplo de respuesta de `/api/emotions`:

```json
{
  "dominant": "joy",
  "scores": { "anger": 0.02, "disgust": 0.01, "fear": 0.03, "joy": 0.9, "sadness": 0.04 }
}
```

Con un texto vacío responde 400, y si Watson falla, 503.

## Pruebas

```bash
python -m unittest -v
```

Simulan las respuestas de Watson, así que no necesitan internet. Para probar el servicio real, define la variable de entorno `LIVE_TESTS=1`.

## Créditos

Proyecto final del curso de IBM *Build & Deploy AI Applications with Python & Flask* en Coursera, a partir de la [plantilla de IBM Skills Network](https://github.com/ibm-developer-skills-network/oaqjp-final-project-emb-ai) y mejorado con apoyo de IA.
