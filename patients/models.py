from django.db import models

class Patient(models.Model):
    full_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    email = models.EmailField()

    glucose = models.FloatField()
    haemoglobin = models.FloatField()
    cholesterol = models.FloatField()

    remarks = models.TextField(blank=True)

    def __str__(self):
        return self.full_name