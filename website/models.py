from django.db import models

class customer(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    f_name = models.CharField(max_length=25)
    l_name = models.CharField(max_length=25)
    email = models.CharField(max_length=50)
    phone = models.CharField(max_length=11)
    address = models.CharField(max_length=150)
    city = models.CharField(max_length=25)
    zipcode = models.CharField(max_length=20)

    def __str__(self):
        return(f"{self.f_name}{self.l_name}")


