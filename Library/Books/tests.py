from django.test import TestCase

class BooksTestCase(TestCase):
    def test_books_without_slash(self):
        response = self.client.get('/books')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Book Information")

    def test_books_with_slash(self):
        response = self.client.get('/books/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Book Information")
