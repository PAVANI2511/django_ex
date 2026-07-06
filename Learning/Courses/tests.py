from django.test import TestCase

class CoursesTestCase(TestCase):
    def test_courses_without_slash(self):
        response = self.client.get('/courses')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Available Courses")

    def test_courses_with_slash(self):
        response = self.client.get('/courses/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), "Available Courses")
