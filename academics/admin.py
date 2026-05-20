from django.contrib import admin

from .models import ClassGroup, Student


@admin.register(ClassGroup)
class ClassGroupAdmin(admin.ModelAdmin):
	list_display = ("title", "color", "student_total", "created_at", "updated_at")
	list_filter = ("color",)
	search_fields = ("title",)

	def student_total(self, obj):
		return obj.students.count()


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
	list_display = ("first_name", "last_name", "created_at", "updated_at")
	search_fields = ("first_name", "last_name")
	filter_horizontal = ("classgroups",)
