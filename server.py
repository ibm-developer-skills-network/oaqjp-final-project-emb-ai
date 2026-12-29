"""Flask server for the Emotion Detection web application."""
from flask import Flask, jsonify, render_template, request

from EmotionDetection.emotion_detection import (
    EMOTIONS,
    EmotionServiceError,
    emotion_detector,
)

INVALID_TEXT = "Invalid text! Please try again!"
SERVICE_DOWN = "The emotion service is not available. Please try again later."

app = Flask(__name__)


@app.errorhandler(EmotionServiceError)
def service_unavailable(error):
    """Tell the visitor that the service failed instead of hiding it."""
    app.logger.error("Emotion service error: %s", error)
    if request.path.startswith("/api/"):
        return jsonify(error=SERVICE_DOWN), 503
    return SERVICE_DOWN, 503


@app.route("/api/emotions", methods=["POST"])
def analyze_emotions():
    """Return the emotions as JSON. The web page uses this route."""
    data = request.get_json(silent=True)
    text = data.get("text") if isinstance(data, dict) else None
    result = emotion_detector(text if isinstance(text, str) else "")
    if result['dominant_emotion'] is None:
        return jsonify(error=INVALID_TEXT), 400
    return jsonify(
        dominant=result['dominant_emotion'],
        scores={emotion: result[emotion] for emotion in EMOTIONS},
    )


@app.route("/emotionDetector")
def detect_emotion():
    """Return the emotions as a sentence, as the IBM course requires."""
    result = emotion_detector(request.args.get('textToAnalyze', ''))
    if result['dominant_emotion'] is None:
        return INVALID_TEXT

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, 'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, 'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


@app.route("/")
def render_index_page():
    """Render the main page of the application."""
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
