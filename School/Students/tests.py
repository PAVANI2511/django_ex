from django.test import TestCase

class StudentsTestCase(TestCase):
    def test_students_without_slash(self):
        response = self.client.get('/students')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Student Information")

    def test_students_with_slash(self):
        response = self.client.get('/students/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Student Information")
