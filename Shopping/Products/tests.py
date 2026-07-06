from django.test import TestCase

class ProductsTestCase(TestCase):
    def test_products_without_slash(self):
        response = self.client.get('/products')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Welcome to Products")

    def test_products_with_slash(self):
        response = self.client.get('/products/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Welcome to Products")
