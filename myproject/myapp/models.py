from django.db import models

# Create your models here.

class Studentmodel(models.Model):
    student_name = models.CharField(max_length=100, null=True)
    age = models.IntegerField()
    department = models.CharField(max_length=100)
    email = models.EmailField()
    gpa = models.DecimalField(max_digits=4, decimal_places=2)
    admision_date = models.DateField()
    
    
class Teachermodel(models.Model):
    teacher_name = models.CharField(max_length=100, null=True)
    subject  = models.CharField(max_length=100, null=True)
    districet  = models.CharField(max_length=100, null=True)
    department = models.CharField(max_length=100)
    salary  = models.DecimalField(max_digits=10, decimal_places=2)
    joining_date  = models.DateField()
    email = models.EmailField()
    
    
class Productmodel(models.Model):
    name_p = models.CharField(max_length=100, null=True)
    price = models.IntegerField()
    catagory  = models.CharField(max_length=100, null=True)
    stock = models.IntegerField()
    brand = models.CharField(max_length=100)
    added_time  = models.DateField()
    
    
    