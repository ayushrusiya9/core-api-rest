from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_name = models.CharField(max_length=50)
    emp_code = models.CharField(max_length=10)
    emp_dep = models.CharField(max_length=50)

    class Meta:
        db_table = "employee"

    def __str__(self):
        return self.emp_name