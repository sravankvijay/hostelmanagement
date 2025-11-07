from django.db import models
from django.utils import timezone

# Create your models here.
class Reg_tbl(models.Model):
    fullname=models.CharField(max_length=50,null=True,blank=True)
    mobile_no=models.CharField(max_length=12,null=True,blank=True)
    mail=models.EmailField(unique=True,null=True,blank=True)
    password=models.CharField(max_length=13,null=True,blank=True)

class Room(models.Model):
    room_number = models.CharField(max_length=10, unique=True)
    room_type = models.CharField(
        max_length=50,
        choices=[
            ('Single', 'Single'),
            ('Double', 'Double'),
            ('Triple', 'Triple'),
            ('Dormitory', 'Dormitory'),
        ]
    )
    capacity = models.IntegerField(default=1)
    occupied = models.IntegerField(default=0)
    is_booked = models.BooleanField(default=False)
    floor = models.CharField(max_length=20, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

class Notice(models.Model):
    title = models.CharField(max_length=200)
    message = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)
    posted_by = models.CharField(max_length=100, default='Admin')

class Complaint(models.Model):
    student_name = models.CharField(max_length=100)
    message = models.TextField()
    reply = models.TextField(blank=True, null=True)
    date_submitted = models.DateTimeField(auto_now_add=True)
    replied_on = models.DateTimeField(blank=True, null=True)
