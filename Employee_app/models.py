from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=100)
    address=models.CharField(max_length=200)
    company_name=models.CharField(max_length=100)
    Designation=models.CharField(max_length=100)
    salary=models.IntegerField()

    def __str__(self):
        return f"{self.name}: {self.address} {self.company_name} {self.Designation} {self.salary}"  
    