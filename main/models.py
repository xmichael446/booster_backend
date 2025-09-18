import random
import string
from django.db import models


class TimestampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


def generate_access_code():
    prefix = ''.join(random.choices(string.ascii_uppercase, k=2))
    suffix = ''.join(random.choices(string.digits, k=5))
    return f"{prefix}{suffix}"


class Student(TimestampedModel):
    name = models.CharField(max_length=255)
    access_code = models.CharField(
        max_length=20,
        unique=True,
        default=generate_access_code
    )

    def __str__(self):
        return f"{self.name} ({self.access_code})"

    @property
    def total_points(self):
        return self.hometask_entries.aggregate(
            total=models.Sum("points")
        )["total"] or 0


class HometaskEntry(TimestampedModel):
    student = models.ForeignKey(
        Student, related_name="hometask_entries", on_delete=models.CASCADE
    )
    points = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.student.name} - {self.points} pts"
