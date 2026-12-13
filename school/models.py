from django.db import models

class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50, default='BSIS')
    year_level = models.PositiveSmallIntegerField(default=1)

    def __str__(self):
        return f"{self.student_id} - {self.first_name} {self.last_name}"
