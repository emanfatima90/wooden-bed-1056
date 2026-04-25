from django.db import models

class Booking(models.Model):

    BED_CHOICES = [
        ('Single Bed','Single Bed'),
        ('Double Bed','Double Bed'),
        ('King Size','King Size'),
        ('Bunk Bed','Bunk Bed'),
    ]

    customer_name = models.CharField(max_length=100)
    customer_id = models.CharField(max_length=50)
    phone_number = models.CharField(max_length=15)
    booking_date = models.DateField()
    booking_time = models.TimeField()
    bed_type = models.CharField(max_length=50, choices=BED_CHOICES)
    quantity = models.IntegerField()
    total_amount = models.FloatField()
    delivery_address = models.TextField()

    def __str__(self):
        return self.customer_name
