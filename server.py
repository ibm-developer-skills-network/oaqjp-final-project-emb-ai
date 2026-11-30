"""
Emotion Detection Flask Application.

This module defines the web interface for analyzing text
and returning detected emotions using the emotion_detector function.
"""

from flask import Flask, jsonify, render_template, request

from EmotionDetection.emotion_detection import (
    EmotionConfigurationError,
    EmotionResponseError,
    EmotionServiceError,
    MAX_TEXT_LENGTH,
    emotion_detector,
)

app = Flask(__name__)

ERROR_MESSAGES = {
    "invalid_json": {
        "ar": "أرسل الطلب بصيغة JSON صحيحة.",
        "en": "Send the request as valid JSON.",
    },
    "empty_text": {
        "ar": "أدخل نصًا لتحليله.",
        "en": "Enter some text to analyze.",
    },
    "text_too_long": {
        "ar": f"يجب ألا يتجاوز النص {MAX_TEXT_LENGTH} حرف.",
        "en": f"Text must be {MAX_TEXT_LENGTH} characters or fewer.",
    },
    "missing_key": {
        "ar": "مفتاح OpenAI غير مضبوط. أضف OPENAI_API_KEY إلى ملف .env ثم أعد تشغيل التطبيق.",
        "en": "OpenAI is not configured. Add OPENAI_API_KEY to .env and restart the app.",
    },
    "openai_error": {
        "ar": "تعذّر الاتصال بخدمة OpenAI. تحقق من مفتاح API والاتصال ورصيد الحساب.",
        "en": "Could not reach OpenAI. Check your API key, connection, and account billing.",
    },
    "invalid_response": {
        "ar": "أعاد نموذج OpenAI استجابة غير صالحة. حاول مرة أخرى.",
        "en": "OpenAI returned an invalid response. Please try again.",
    },
    "invalid_text": {
        "ar": "أدخل نصًا صالحًا لتحليله.",
        "en": "Enter valid text to analyze.",
    },
}


def api_error(code: str, status: int):
    language = request.headers.get("X-UI-Language", "ar")
    if language not in {"ar", "en"}:
        language = "ar"
    return jsonify(
        error=ERROR_MESSAGES[code][language],
        code=code,
    ), status


@app.route("/emotionDetector", methods=["GET", "POST"])
def detect_emotion():
    if request.method == "GET":
        text_to_analyse = request.args.get("textToAnalyze", "")
    else:
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return api_error("invalid_json", 400)
        text_to_analyse = data.get("text")

    if not isinstance(text_to_analyse, str) or not text_to_analyse.strip():
        return api_error("empty_text", 400)
    if len(text_to_analyse) > MAX_TEXT_LENGTH:
        return api_error("text_too_long", 400)

    try:
        result = emotion_detector(text_to_analyse)
    except ValueError:
        return api_error("invalid_text", 400)
    except EmotionConfigurationError:
        return api_error("missing_key", 503)
    except EmotionResponseError as exc:
        app.logger.warning("Emotion analysis returned an invalid response: %s", exc)
        return api_error("invalid_response", 502)
    except EmotionServiceError as exc:
        app.logger.warning("Emotion analysis failed: %s", exc)
        return api_error("openai_error", 502)

    return jsonify(result)


@app.route("/")
def render_index_page() -> str:
    """
    Render the main page of the application.

    Returns:
        str: The rendered index.html template.
    """
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    