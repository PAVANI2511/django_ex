from django.test import TestCase

class PatientTestCase(TestCase):
    def test_patient_without_slash(self):
        response = self.client.get('/patient')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "This is Patient")

    def test_patient_with_slash(self):
        response = self.client.get('/patient/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "This is Patient")
