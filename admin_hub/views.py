import io
from django.http import FileResponse, HttpResponse
import xlsxwriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def student_report_pdf(request):
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer, pagesize=letter)
    width, height = letter
    y = height - 40
    p.setFont("Helvetica-Bold", 16)
    p.drawString(200, y, "Student Report")
    y -= 40
    p.setFont("Helvetica", 10)
    students = Hub.objects.all()
    import os
    from django.conf import settings
    logo_path = os.path.join(settings.BASE_DIR, 'admin_hub', 'static', 'images', 'XIC-logo-1.webp')
    if os.path.exists(logo_path):
        p.drawImage(logo_path, 30, height - 80, width=100, preserveAspectRatio=True, mask='auto')
    p.drawString(30, y, "Name")
    p.drawString(150, y, "Email")
    p.drawString(300, y, "Phone")
    p.drawString(400, y, "Course")
    p.drawString(480, y, "Balance")
    y -= 20
    for student in students:
        balance = float(student.fees) - float(student.fees_paid)
        p.drawString(30, y, str(student.student_name))
        p.drawString(150, y, str(student.email))
        p.drawString(300, y, str(student.phonenumber))
        p.drawString(400, y, str(student.course))
        p.drawString(480, y, f"${balance:.2f}")
        y -= 18
        if y < 40:
            p.showPage()
            y = height - 40
    p.save()
    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename='student_report.pdf')

def student_report_excel(request):
    output = io.BytesIO()
    workbook = xlsxwriter.Workbook(output, {'in_memory': True})
    worksheet = workbook.add_worksheet('Students')
    bold = workbook.add_format({'bold': True})
    worksheet.write('A1', 'Name', bold)
    worksheet.write('B1', 'Email', bold)
    worksheet.write('C1', 'Phone', bold)
    worksheet.write('D1', 'Course', bold)
    worksheet.write('E1', 'Balance', bold)
    students = Hub.objects.all()
    row = 1
    for student in students:
        balance = float(student.fees) - float(student.fees_paid)
        worksheet.write(row, 0, str(student.student_name))
        worksheet.write(row, 1, str(student.email))
        worksheet.write(row, 2, str(student.phonenumber))
        worksheet.write(row, 3, str(student.course))
        worksheet.write(row, 4, balance)
        row += 1
    workbook.close()
    output.seek(0)
    response = HttpResponse(output.read(), content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content-Disposition'] = 'attachment; filename=student_report.xlsx'
    return response
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import HttpResponse

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('hub_student_list')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')


def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
        elif User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
        else:
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            messages.success(request, 'Signup successful!')
            return redirect('hub_student_list')
    return render(request, 'signup.html')
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Hub
from .forms import HubStudentForm


def hub_student_list(request):
    """Display list of all students"""
    students = Hub.objects.all()
    for student in students:
        student.balance = student.fees - student.fees_paid
    return render(request, 'student_list.html', {'students': students})


def add_hub_student(request):
    """Add a new student"""
    if request.method == 'POST':
        form = HubStudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('hub_student_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = HubStudentForm()
    return render(request, 'add_student.html', {'form': form})


def edit_hub_student(request, pk):
    """Edit an existing student"""
    student = get_object_or_404(Hub, pk=pk)
    if request.method == 'POST':
        form = HubStudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('hub_student_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = HubStudentForm(instance=student)
    return render(request, 'edit_student.html', {'form': form, 'student': student})


def delete_hub_student(request, pk):
    """Delete a student"""
    student = get_object_or_404(Hub, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('hub_student_list')
    return render(request, 'delete_student.html', {'student': student})     