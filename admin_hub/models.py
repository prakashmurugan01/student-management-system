from django.db import models

class Hub(models.Model):
    class CourseChoices(models.TextChoices):
        PYTHON_FULLSTACK = 'python fullstack', 'Python Fullstack'
        AWS = 'aws', 'AWS'
        DEVOPS = 'devops', 'DevOps'
        DATA_SCIENCE = 'data science', 'Data Science'
        JAVA_FULLSTACK = 'java fullstack', 'Java Fullstack'
        MEAN_STACK = 'mean stack', 'MEAN Stack'
        MERN_STACK = 'mern stack', 'MERN Stack'
        SALESFORCE = 'salesforce', 'Salesforce'
        CYBER_SECURITY = 'cyber security', 'Cyber Security'

    student_name = models.CharField(max_length=100)
    dob = models.DateField()
    email = models.EmailField(unique=True)
    phonenumber = models.CharField(max_length=15)
    address = models.TextField()
    course = models.CharField(max_length=50, choices=CourseChoices.choices)
    teacher_name = models.CharField(max_length=100)
    course_start_date = models.DateField()
    course_end_date = models.DateField()
    photo = models.ImageField(upload_to='student_photos/', blank=True, null=True)
    fees = models.DecimalField(max_digits=10, decimal_places=2)
    fees_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self):
        return self.student_name
    @property
    def fees_due(self):
        return self.fees - self.fees_paid
    
    class Meta:
        verbose_name = "Hub Student"
        verbose_name_plural = "Hub Students"
        ordering = ['student_name']