from django.test import TestCase
from .models import Student

class StudentModelTests(TestCase):
    def test_student_string_representation(self):
        student = Student(student_id='TEST-001', first_name='Sample', last_name='Student')
        self.assertEqual(str(student), 'TEST-001 - Sample Student')
