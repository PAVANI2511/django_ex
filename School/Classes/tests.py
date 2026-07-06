from django.test import TestCase

class ClassesTestCase(TestCase):
    def test_classes_without_slash(self):
        response = self.client.get('/classes')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Class Information")

    def test_classes_with_slash(self):
        response = self.client.get('/classes/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Class Information")
