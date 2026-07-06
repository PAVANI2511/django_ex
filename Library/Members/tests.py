from django.test import TestCase

class MembersTestCase(TestCase):
    def test_members_without_slash(self):
        response = self.client.get('/members')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Member Information")

    def test_members_with_slash(self):
        response = self.client.get('/members/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Member Information")
