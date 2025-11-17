
from django.urls import path
from . import views

urlpatterns = [
    path('', views.hub_student_list, name='hub_student_list'),
    path('add/', views.add_hub_student, name='add_hub_student'),
    path('edit/<int:pk>/', views.edit_hub_student, name='edit_hub_student'),
    path('delete/<int:pk>/', views.delete_hub_student, name='delete_hub_student'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('report/pdf/', views.student_report_pdf, name='student_report_pdf'),
    path('report/excel/', views.student_report_excel, name='student_report_excel'),
]