from django.db import models


class ClassGroup(models.Model):
	class ColorChoices(models.TextChoices):
		BLUE = "blue", "Blue"
		GREEN = "green", "Green"
		RED = "red", "Red"
		YELLOW = "yellow", "Yellow"
		PURPLE = "purple", "Purple"
		GRAY = "gray", "Gray"

	title = models.CharField(max_length=120)
	color = models.CharField(
		max_length=10,
		choices=ColorChoices.choices,
		default=ColorChoices.BLUE,
	)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["title"]

	def __str__(self):
		return self.title


class Student(models.Model):
	first_name = models.CharField(max_length=80)
	last_name = models.CharField(max_length=80)
	classgroups = models.ManyToManyField(ClassGroup, related_name="students", blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	class Meta:
		ordering = ["last_name", "first_name"]

	def __str__(self):
		return f"{self.first_name} {self.last_name}"
