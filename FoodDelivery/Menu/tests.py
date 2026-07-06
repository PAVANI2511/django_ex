from django.test import TestCase

class MenuTestCase(TestCase):
    def test_menu_without_slash(self):
        response = self.client.get('/menu')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Food Menu")

    def test_menu_with_slash(self):
        response = self.client.get('/menu/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Food Menu")
