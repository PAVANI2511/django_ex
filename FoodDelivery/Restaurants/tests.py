from django.test import TestCase

class RestaurantsTestCase(TestCase):
    def test_restaurants_without_slash(self):
        response = self.client.get('/restaurants')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Restaurant List")

    def test_restaurants_with_slash(self):
        response = self.client.get('/restaurants/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Restaurant List")
