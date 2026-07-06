from django.test import TestCase

class DepartmentTestCase(TestCase):
    def test_department_without_slash(self):
        response = self.client.get('/department')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "This is Department")

    def test_department_with_slash(self):
        response = self.client.get('/department/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "This is Department")
