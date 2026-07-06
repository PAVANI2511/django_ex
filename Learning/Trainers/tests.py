from django.test import TestCase

class TrainersTestCase(TestCase):
    def test_trainers_without_slash(self):
        response = self.client.get('/trainers')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Trainer Dashboard")

    def test_trainers_with_slash(self):
        response = self.client.get('/trainers/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Trainer Dashboard")
