from django.test import TestCase

class TransactionsTestCase(TestCase):
    def test_transactions_without_slash(self):
        response = self.client.get('/transactions')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Transaction History")

    def test_transactions_with_slash(self):
        response = self.client.get('/transactions/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Transaction History")
