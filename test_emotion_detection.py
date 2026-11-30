import json
import os
import unittest
from unittest.mock import Mock, patch

from EmotionDetection.emotion_detection import (
    EmotionConfigurationError,
    EmotionServiceError,
    emotion_detector,
)
from server import app


class TestEmotionDetector(unittest.TestCase):
    @staticmethod
    def make_completion(scores):
        completion = Mock()
        completion.choices = [Mock(message=Mock(content=json.dumps(scores)))]
        return completion

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-key", "OPENAI_MODEL": "test-model"})
    @patch("EmotionDetection.emotion_detection.OpenAI")
    def test_returns_emotion_scores_and_dominant_emotion(self, openai):
        scores = {
            "anger": 0.1,
            "disgust": 0.05,
            "fear": 0.2,
            "joy": 0.9,
            "sadness": 0.03,
        }
        openai.return_value.chat.completions.create.return_value = self.make_completion(scores)

        result = emotion_detector("I am glad this happened")

        self.assertEqual(result["dominant_emotion"], "joy")
        self.assertEqual(result["joy"], 0.9)
        openai.assert_called_once_with(api_key="test-key", timeout=30, max_retries=1)
        openai.return_value.chat.completions.create.assert_called_once()
        self.assertEqual(
            openai.return_value.chat.completions.create.call_args.kwargs["model"],
            "test-model",
        )

    @patch.dict(os.environ, {}, clear=True)
    def test_missing_api_key_is_a_configuration_error(self):
        with self.assertRaises(EmotionConfigurationError):
            emotion_detector("hello")

    @patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"})
    @patch("EmotionDetection.emotion_detection.OpenAI")
    def test_rejects_invalid_scores(self, openai):
        invalid_scores = {"anger": -0.1, "disgust": 0, "fear": 0, "joy": 1, "sadness": 0}
        openai.return_value.chat.completions.create.return_value = self.make_completion(
            invalid_scores
        )

        with self.assertRaisesRegex(EmotionServiceError, "غير صالحة"):
            emotion_detector("hello")

    def test_empty_text_returns_bad_request(self):
        with app.test_client() as client:
            response = client.post("/emotionDetector", json={"text": "  "})

        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.get_json())

    @patch(
        "server.emotion_detector",
        return_value={
            "anger": 0.1,
            "disgust": 0.05,
            "fear": 0.2,
            "joy": 0.9,
            "sadness": 0.03,
            "dominant_emotion": "joy",
        },
    )
    def test_emotion_endpoint_returns_json(self, emotion_detector_mock):
        with app.test_client() as client:
            response = client.post(
                "/emotionDetector",
                json={"text": "I am glad this happened"},
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["dominant_emotion"], "joy")
        emotion_detector_mock.assert_called_once_with("I am glad this happened")

    @patch("server.emotion_detector", side_effect=EmotionConfigurationError("missing key"))
    def test_missing_key_returns_service_unavailable(self, _emotion_detector_mock):
        with app.test_client() as client:
            response = client.post(
                "/emotionDetector",
                json={"text": "hello"},
                headers={"X-UI-Language": "en"},
            )

        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.get_json()["code"], "missing_key")
        self.assertIn("OpenAI is not configured", response.get_json()["error"])


if __name__ == "__main__":
    unittest.main()
