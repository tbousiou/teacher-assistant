from django.db.models import Count, Q
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, TemplateView, UpdateView, View

from .forms import ClassGroupForm, StudentForm
from .models import ClassGroup, Student


class DashboardHomeRedirectView(LoginRequiredMixin, View):
	def get(self, request, *args, **kwargs):
		return redirect("academics:classes")


class ClassesView(LoginRequiredMixin, ListView):
	model = ClassGroup
	context_object_name = "classgroups"
	template_name = "academics/classes.html"

	def get_queryset(self):
		queryset = ClassGroup.objects.annotate(student_count=Count("students", distinct=True))
		search_query = self.request.GET.get("q", "").strip()
		color = self.request.GET.get("color", "").strip()

		if search_query:
			queryset = queryset.filter(Q(title__icontains=search_query))
		if color:
			queryset = queryset.filter(color=color)

		return queryset

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["nav_item"] = "classes"
		context["q"] = self.request.GET.get("q", "").strip()
		context["selected_color"] = self.request.GET.get("color", "").strip()
		context["color_choices"] = ClassGroup.ColorChoices.choices
		return context


class ClassGroupCreateView(LoginRequiredMixin, CreateView):
	form_class = ClassGroupForm
	template_name = "academics/classgroup_form.html"
	success_url = reverse_lazy("academics:classes")

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["nav_item"] = "classes"
		context["form_title"] = "New Class Group"
		context["submit_label"] = "Create Class Group"
		return context


class ClassGroupUpdateView(LoginRequiredMixin, UpdateView):
	model = ClassGroup
	form_class = ClassGroupForm
	template_name = "academics/classgroup_form.html"
	success_url = reverse_lazy("academics:classes")

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["nav_item"] = "classes"
		context["form_title"] = "Edit Class Group"
		context["submit_label"] = "Save Changes"
		return context


class ClassGroupDeleteView(LoginRequiredMixin, DeleteView):
	model = ClassGroup
	template_name = "academics/classgroup_confirm_delete.html"
	success_url = reverse_lazy("academics:classes")

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["nav_item"] = "classes"
		return context


class StudentsView(LoginRequiredMixin, ListView):
	model = Student
	context_object_name = "students"
	template_name = "academics/students.html"
	paginate_by = 25

	def get_queryset(self):
		queryset = Student.objects.prefetch_related("classgroups")
		search_query = self.request.GET.get("q", "").strip()

		if search_query:
			queryset = queryset.filter(
				Q(first_name__icontains=search_query) | Q(last_name__icontains=search_query)
			)

		return queryset

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["nav_item"] = "students"
		context["q"] = self.request.GET.get("q", "").strip()
		return context


class StudentCreateView(LoginRequiredMixin, CreateView):
	form_class = StudentForm
	template_name = "academics/student_form.html"
	success_url = reverse_lazy("academics:students")

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["nav_item"] = "students"
		context["form_title"] = "New Student"
		context["submit_label"] = "Add Student"
		return context


class StudentUpdateView(LoginRequiredMixin, UpdateView):
	model = Student
	form_class = StudentForm
	template_name = "academics/student_form.html"
	success_url = reverse_lazy("academics:students")

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["nav_item"] = "students"
		context["form_title"] = "Edit Student"
		context["submit_label"] = "Save Changes"
		return context


class StudentDeleteView(LoginRequiredMixin, DeleteView):
	model = Student
	template_name = "academics/student_confirm_delete.html"
	success_url = reverse_lazy("academics:students")

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["nav_item"] = "students"
		return context


class ScheduleView(LoginRequiredMixin, TemplateView):
	template_name = "academics/schedule.html"

	def get_context_data(self, **kwargs):
		context = super().get_context_data(**kwargs)
		context["nav_item"] = "schedule"
		return context
