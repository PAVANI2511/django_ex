from django.test import TestCase

class TeachersTestCase(TestCase):
    def test_teachers_without_slash(self):
        response = self.client.get('/teachers')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Teacher Information")

    def test_teachers_with_slash(self):
        response = self.client.get('/teachers/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Teacher Information")
