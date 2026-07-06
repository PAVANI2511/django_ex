from django.test import TestCase

class LoansTestCase(TestCase):
    def test_loans_without_slash(self):
        response = self.client.get('/loans')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Loan Details")

    def test_loans_with_slash(self):
        response = self.client.get('/loans/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Loan Details")
