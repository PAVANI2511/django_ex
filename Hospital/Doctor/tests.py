from django.test import TestCase

class DoctorTestCase(TestCase):
    def test_doctor_without_slash(self):
        response = self.client.get('/doctor')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "This is Doctor")

    def test_doctor_with_slash(self):
        response = self.client.get('/doctor/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "This is Doctor")
