"""Unit tests for the EmotionDetection package."""
import unittest

from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetection(unittest.TestCase):
    """Check the dominant emotion of the five required statements."""

    def check(self, statement, expected):
        """Compare the detected dominant emotion with the expected one."""
        result = emotion_detector(statement)
        self.assertEqual(result['dominant_emotion'], expected)

    def test_joy(self):
        """A happy statement returns joy."""
        self.check('I am glad this happened', 'joy')

    def test_anger(self):
        """An angry statement returns anger."""
        self.check('I am really mad about this', 'anger')

    def test_disgust(self):
        """A disgusted statement returns disgust."""
        self.check('I feel disgusted just hearing about this', 'disgust')

    def test_sadness(self):
        """A sad statement returns sadness."""
        self.check('I am so sad about this', 'sadness')

    def test_fear(self):
        """A fearful statement returns fear."""
        self.check('I am really afraid that this will happen', 'fear')


if __name__ == '__main__':
    unittest.main()
