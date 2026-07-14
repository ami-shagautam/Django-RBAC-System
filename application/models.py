from django.db import models

# Create your models here.


class Employee(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField(max_length=50)

    class Meta:
        permissions=[
            ("manage_employee","Can manage employee"),
            ("approve_leave","Can approve leave"),
            ("view_salary","Can view salary"),

        ]
    def __str__(self):
        return self.name