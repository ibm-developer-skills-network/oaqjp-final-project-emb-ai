"""Unit tests for the EmotionDetection package."""
import os
import unittest
from unittest.mock import Mock, patch

import requests

from EmotionDetection.emotion_detection import (
    EMOTIONS,
    EmotionServiceError,
    emotion_detector,
)

STATEMENTS = {
    'joy': 'I am glad this happened',
    'anger': 'I am really mad about this',
    'disgust': 'I feel disgusted just hearing about this',
    'sadness': 'I am so sad about this',
    'fear': 'I am really afraid that this will happen',
}
POST = 'EmotionDetection.emotion_detection.requests.post'


def fake_response(dominant='joy', status_code=200):
    """Build a response like the one Watson returns."""
    scores = {emotion: 0.05 for emotion in EMOTIONS}
    scores[dominant] = 0.8
    response = Mock(status_code=status_code)
    response.json.return_value = {'emotionPredictions': [{'emotion': scores}]}
    if status_code >= 400:
        response.raise_for_status.side_effect = requests.HTTPError(str(status_code))
    return response


class TestEmotionDetection(unittest.TestCase):
    """Check the function with simulated Watson answers (no internet)."""

    def test_dominant_emotion(self):
        """The emotion with the highest score is the dominant one."""
        for expected, statement in STATEMENTS.items():
            with self.subTest(expected), patch(POST, return_value=fake_response(expected)) as post:
                result = emotion_detector(statement)
                self.assertEqual(result['dominant_emotion'], expected)
                self.assertEqual(result[expected], 0.8)
                sent = post.call_args.kwargs['json']
                self.assertEqual(sent, {'raw_document': {'text': statement}})

    def test_blank_text(self):
        """Blank text returns None in every value, without calling Watson."""
        for text in ('', '   ', None):
            with self.subTest(text=text), patch(POST) as post:
                self.assertEqual(set(emotion_detector(text).values()), {None})
                post.assert_not_called()

    def test_rejected_text(self):
        """Status code 400 returns None in every value."""
        with patch(POST, return_value=fake_response(status_code=400)):
            self.assertIsNone(emotion_detector('???')['dominant_emotion'])

    def test_service_errors(self):
        """A timeout, a server error or a strange answer raises our error."""
        strange = Mock(status_code=200)
        strange.json.return_value = {}
        cases = {
            'timeout': {'side_effect': requests.Timeout()},
            'server error': {'return_value': fake_response(status_code=500)},
            'strange answer': {'return_value': strange},
        }
        for name, behavior in cases.items():
            with self.subTest(name), patch(POST, **behavior):
                with self.assertRaises(EmotionServiceError):
                    emotion_detector('Hello')


@unittest.skipUnless(os.environ.get('LIVE_TESTS'), 'set LIVE_TESTS=1 to call Watson')
class TestLiveService(unittest.TestCase):
    """Check the five statements of the course against the real service."""

    def test_statements(self):
        """Watson detects the expected emotion in each statement."""
        for expected, statement in STATEMENTS.items():
            with self.subTest(expected):
                result = emotion_detector(statement)
                self.assertEqual(result['dominant_emotion'], expected)


if __name__ == '__main__':
    unittest.main()
