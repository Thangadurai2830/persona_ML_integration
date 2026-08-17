from django.db import models
from django.contrib.auth.models import AbstractUser

# ✅ Gender Choices
GENDER_CHOICES = (
    ('M', 'Male'),
    ('F', 'Female'),
    ('O', 'Other'),
)

# ✅ Custom User Model (extends AbstractUser)
class CustomUser(AbstractUser):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)

    REQUIRED_FIELDS = ['email', 'phone', 'age', 'gender', 'name']
    USERNAME_FIELD = 'username'

    def __str__(self):
        return self.username


# ✅ File Sharing Model (for recommendation uploads between users)
class FileShare(models.Model):
    sender = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='sent_files')
    receiver = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='received_files')
    file = models.FileField(upload_to='received_files/')
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"From {self.sender.username} to {self.receiver.username} at {self.sent_at.strftime('%Y-%m-%d %H:%M:%S')}"


# ✅ Cluster Input Model (for ML-based clustering)
class ClusterInput(models.Model):
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    income = models.FloatField()
    spending_score = models.FloatField()
    predicted_cluster = models.IntegerField(null=True, blank=True)  # Output of ML model

    submitted_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Input by {self.submitted_by.username} on {self.submitted_at.strftime('%Y-%m-%d')}"
