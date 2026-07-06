from django.test import TestCase

class OrdersTestCase(TestCase):
    def test_orders_without_slash(self):
        response = self.client.get('/orders')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Welcome to Orders")

    def test_orders_with_slash(self):
        response = self.client.get('/orders/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Welcome to Orders")
