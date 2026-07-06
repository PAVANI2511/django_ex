from django.test import TestCase

class EmployeeTestCase(TestCase):
    def test_employee_without_slash(self):
        response = self.client.get('/employee')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "This is Employee")

    def test_employee_with_slash(self):
        response = self.client.get('/employee/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "This is Employee")
