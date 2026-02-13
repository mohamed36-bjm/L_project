from django.db import models

# Create your models here.
from django.db import migrations, models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    is_coach = models.BooleanField(default=False)
    is_athlete = models.BooleanField(default=False)
    phone = models.CharField(max_length=20, blank=True, null=True)
    def __str__(self):
        return self.username

# 2. (Coach)
class CoachProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    specialite = models.CharField(max_length=100)
    bio = models.TextField()
    certificat = models.FileField(upload_to='certificates/')

    def str(self):
        return f"Coach: {self.user.username}"
    def __str__(self):
        return self.user.username

# 3. (Athlete)
class AthleteProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)
    age = models.IntegerField()
    height = models.DecimalField(max_digits=5, decimal_places=2) 
    weight = models.DecimalField(max_digits=5, decimal_places=2) 
    cas_medicale = models.TextField(blank=True, null=True)

    def str(self):
        return f"Athlete: {self.user.username}"
    def __str__(self):
        return self.user.username
