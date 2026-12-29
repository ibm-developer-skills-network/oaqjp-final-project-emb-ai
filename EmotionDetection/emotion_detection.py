"""Emotion detection using the Watson NLP library."""
import requests

URL = (
    'https://sn-watson-emotion.labs.skills.network/v1/'
    'watson.runtime.nlp.v1/NlpService/EmotionPredict'
)
HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}
EMOTIONS = ('anger', 'disgust', 'fear', 'joy', 'sadness')
TIMEOUT = 10


class EmotionServiceError(Exception):
    """The Watson service is unreachable or its answer is not valid."""


def emotion_detector(text_to_analyze):
    """Return the score of each emotion and the dominant emotion.

    If the text is blank, or the service rejects it with status code 400,
    every value in the dictionary is None. Any other problem with the
    service raises EmotionServiceError.
    """
    empty_result = dict.fromkeys((*EMOTIONS, 'dominant_emotion'))
    if not text_to_analyze or not text_to_analyze.strip():
        return empty_result

    payload = {"raw_document": {"text": text_to_analyze}}
    try:
        response = requests.post(
            URL, json=payload, headers=HEADERS, timeout=TIMEOUT
        )
        if response.status_code == 400:
            return empty_result
        response.raise_for_status()
        scores = response.json()['emotionPredictions'][0]['emotion']
        result = {emotion: scores[emotion] for emotion in EMOTIONS}
    except (requests.RequestException, ValueError, LookupError, TypeError) as error:
        raise EmotionServiceError(str(error)) from error

    result['dominant_emotion'] = max(EMOTIONS, key=result.get)
    return result
