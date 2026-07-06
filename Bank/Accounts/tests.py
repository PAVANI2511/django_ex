from django.test import TestCase

class AccountsTestCase(TestCase):
    def test_accounts_without_slash(self):
        response = self.client.get('/accounts')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Account Details")

    def test_accounts_with_slash(self):
        response = self.client.get('/accounts/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Account Details")
