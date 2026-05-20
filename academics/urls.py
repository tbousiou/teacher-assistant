from django.urls import path

from .views import (
    ClassesView,
    ClassGroupCreateView,
    ClassGroupDeleteView,
    ClassGroupUpdateView,
    DashboardHomeRedirectView,
    ScheduleView,
    StudentCreateView,
    StudentDeleteView,
    StudentUpdateView,
    StudentsView,
)

app_name = "academics"

urlpatterns = [
    path("", DashboardHomeRedirectView.as_view(), name="home"),
    path("classes/", ClassesView.as_view(), name="classes"),
    path("classes/new/", ClassGroupCreateView.as_view(), name="classgroup-create"),
    path("classes/<int:pk>/edit/", ClassGroupUpdateView.as_view(), name="classgroup-edit"),
    path("classes/<int:pk>/delete/", ClassGroupDeleteView.as_view(), name="classgroup-delete"),
    path("students/", StudentsView.as_view(), name="students"),
    path("students/new/", StudentCreateView.as_view(), name="student-create"),
    path("students/<int:pk>/edit/", StudentUpdateView.as_view(), name="student-edit"),
    path("students/<int:pk>/delete/", StudentDeleteView.as_view(), name="student-delete"),
    path("schedule/", ScheduleView.as_view(), name="schedule"),
]
