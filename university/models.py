# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class University(models.Model):
    name = models.CharField(max_length=200)
    country = models.CharField(max_length=30)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["name", "country"], name="unique name and country")
        ]

    def __str__(self):
        return self.name if len(self.name) < 15 else f"{self.name[:15]}..."


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["title", "description"], name="unique title and description")
        ]

    def __str__(self):
        return self.title if len(self.title) < 15 else f"{self.title[:15]}..."


class UniversityCourse(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    university = models.ForeignKey(
        University, on_delete=models.CASCADE, related_name="universities")
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="courses")
    semester = models.CharField(max_length=50)
    duration_weeks = models.PositiveIntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["semester", "duration_weeks","user"], name="unique semester and duration_weeks")
        ]

    def __str__(self):
        return f'{self.university}, {self.course}, {self.semester}, {self.duration_weeks}'
