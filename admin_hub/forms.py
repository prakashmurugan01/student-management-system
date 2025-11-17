from django import forms
from .models import Hub


class HubStudentForm(forms.ModelForm):
    class Meta:
        model = Hub
        fields = [
            'student_name', 'email', 'phonenumber', 'dob', 'address',
            'course', 'teacher_name', 'course_start_date', 'course_end_date', 
            'photo', 'fees', 'fees_paid'
        ]
        widgets = {
            'student_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter student name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email'}),
            'phonenumber': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
            'dob': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter address'}),
            'course': forms.Select(attrs={'class': 'form-control'}),
            'teacher_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter teacher name'}),
            'course_start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'course_end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'photo': forms.FileInput(attrs={'class': 'form-control'}),
            'fees': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter total fees', 'step': '0.01'}),
            'fees_paid': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Enter fees paid', 'step': '0.01'}),
        }
        labels = {
            'student_name': 'Student Name',
            'dob': 'Date of Birth',
            'phonenumber': 'Phone Number',
            'address': 'Address',
            'course': 'Course',
            'teacher_name': 'Teacher Name',
            'course_start_date': 'Course Start Date',
            'course_end_date': 'Course End Date',
            'photo': 'Student Photo',
            'fees': 'Total Fees',
            'fees_paid': 'Fees Paid',
        }