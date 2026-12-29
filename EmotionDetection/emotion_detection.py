"""Emotion detection using the Watson NLP library."""
import json

import requests

URL = (
    'https://sn-watson-emotion.labs.skills.network/v1/'
    'watson.runtime.nlp.v1/NlpService/EmotionPredict'
)
HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}
EMOTIONS = ('anger', 'disgust', 'fear', 'joy', 'sadness')


def emotion_detector(text_to_analyze):
    """Return the score of each emotion and the dominant emotion.

    If the server answers with status code 400 (for example, when the
    text is blank), every value in the dictionary is None.
    """
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(URL, json=payload, headers=HEADERS, timeout=30)

    # Error handling for blank entries
    if response.status_code == 400:
        result = {emotion: None for emotion in EMOTIONS}
        result['dominant_emotion'] = None
        return result

    # Any other server error is reported instead of being hidden
    response.raise_for_status()

    # Convert the response text into a dictionary
    formatted_response = json.loads(response.text)
    scores = formatted_response['emotionPredictions'][0]['emotion']

    # Extract the required emotions and find the one with the highest score
    result = {emotion: scores[emotion] for emotion in EMOTIONS}
    result['dominant_emotion'] = max(EMOTIONS, key=scores.get)
    return result
