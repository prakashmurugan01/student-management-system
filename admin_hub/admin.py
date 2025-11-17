from django.contrib import admin
from .models import Hub


@admin.register(Hub)
class HubAdmin(admin.ModelAdmin):
    """
    Custom admin configuration for Hub Student model
    """
    list_display = [
        'student_name', 
        'email', 
        'course', 
        'teacher_name',
        'fees',
        'fees_paid',
        'balance',
        'course_start_date'
    ]
    
    list_filter = [
        'course',
        'teacher_name',
        'course_start_date',
        'course_end_date'
    ]
    
    search_fields = [
        'student_name',
        'email',
        'phonenumber',
        'teacher_name'
    ]
    
    list_per_page = 20
    
    ordering = ['student_name']
    
    readonly_fields = ['balance']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('student_name', 'dob', 'email', 'phonenumber', 'address', 'photo')
        }),
        ('Course Information', {
            'fields': ('course', 'teacher_name', 'course_start_date', 'course_end_date')
        }),
        ('Fee Information', {
            'fields': ('fees', 'fees_paid', 'balance'),
            'classes': ('collapse',)
        }),
    )
    
    def balance(self, obj):
        """Calculate remaining balance"""
        return f"${obj.fees - obj.fees_paid:.2f}"
    
    balance.short_description = 'Balance Due'
    
    # Add custom actions
    actions = ['mark_fees_paid']
    
    def mark_fees_paid(self, request, queryset):
        """Mark selected students as fully paid"""
        for student in queryset:
            student.fees_paid = student.fees
            student.save()
        self.message_user(request, f"{queryset.count()} student(s) marked as fully paid.")
    
    mark_fees_paid.short_description = "Mark selected as Fees Fully Paid"