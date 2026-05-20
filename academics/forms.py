from django import forms

from .models import ClassGroup, Student


class ClassGroupForm(forms.ModelForm):
    class Meta:
        model = ClassGroup
        fields = ["title", "color"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "w-full rounded-lg border border-stroke bg-white px-3 py-2 text-ink-900 focus:border-brand-600 focus:outline-none",
                    "placeholder": "Year 10 Physics",
                }
            ),
            "color": forms.Select(
                attrs={
                    "class": "w-full rounded-lg border border-stroke bg-white px-3 py-2 text-ink-900 focus:border-brand-600 focus:outline-none"
                }
            ),
        }


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["first_name", "last_name", "classgroups"]
        widgets = {
            "first_name": forms.TextInput(
                attrs={
                    "class": "w-full rounded-lg border border-stroke bg-white px-3 py-2 text-ink-900 focus:border-brand-600 focus:outline-none",
                    "placeholder": "John",
                }
            ),
            "last_name": forms.TextInput(
                attrs={
                    "class": "w-full rounded-lg border border-stroke bg-white px-3 py-2 text-ink-900 focus:border-brand-600 focus:outline-none",
                    "placeholder": "Doe",
                }
            ),
            "classgroups": forms.CheckboxSelectMultiple(),
        }
