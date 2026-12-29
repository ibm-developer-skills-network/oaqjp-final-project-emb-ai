"""Unit tests for the Flask server."""
import unittest
from unittest.mock import patch

from EmotionDetection.emotion_detection import EmotionServiceError
from server import INVALID_TEXT, SERVICE_DOWN, app

RESULT = {
    'anger': 0.1, 'disgust': 0.05, 'fear': 0.05, 'joy': 0.7, 'sadness': 0.1,
    'dominant_emotion': 'joy',
}


class TestServer(unittest.TestCase):
    """Check the routes of the application."""

    def setUp(self):
        self.client = app.test_client()

    def test_index(self):
        """The main page loads."""
        self.assertEqual(self.client.get('/').status_code, 200)

    @patch('server.emotion_detector', return_value=RESULT)
    def test_api(self, detector):
        """The API receives the whole text, with special characters."""
        response = self.client.post('/api/emotions', json={'text': 'sad & happy? 100%'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()['dominant'], 'joy')
        detector.assert_called_once_with('sad & happy? 100%')

    def test_api_invalid(self):
        """Blank text or a wrong body returns status code 400."""
        for body in ({'text': ' '}, {}, [], {'text': 5}):
            with self.subTest(body=body):
                response = self.client.post('/api/emotions', json=body)
                self.assertEqual(response.status_code, 400)
                self.assertEqual(response.get_json()['error'], INVALID_TEXT)

    @patch('server.emotion_detector', return_value=RESULT)
    def test_course_route(self, _):
        """The route of the course answers with a sentence."""
        text = self.client.get('/emotionDetector?textToAnalyze=hi').text
        self.assertIn('The dominant emotion is joy.', text)

    def test_course_route_blank(self):
        """The route of the course reports blank text."""
        self.assertEqual(self.client.get('/emotionDetector').text, INVALID_TEXT)

    @patch('server.emotion_detector', side_effect=EmotionServiceError('down'))
    def test_service_down(self, _):
        """Both routes report that the service is not available."""
        with self.assertLogs(app.logger, 'ERROR'):
            api = self.client.post('/api/emotions', json={'text': 'hi'})
            course = self.client.get('/emotionDetector?textToAnalyze=hi')
        self.assertEqual((api.status_code, course.status_code), (503, 503))
        self.assertEqual(api.get_json()['error'], SERVICE_DOWN)
        self.assertEqual(course.text, SERVICE_DOWN)


if __name__ == '__main__':
    unittest.main()
