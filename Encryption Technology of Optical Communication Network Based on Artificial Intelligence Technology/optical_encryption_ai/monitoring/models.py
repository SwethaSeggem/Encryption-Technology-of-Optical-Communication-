from django.db import models
from django.contrib.auth import get_user_model
from encryption.models import TransmissionLog

User = get_user_model()

class PerformanceMetric(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    metric_date = models.DateField(auto_now_add=True)
    avg_encryption_strength = models.FloatField(default=0.0)
    total_encryptions = models.IntegerField(default=0)
    success_rate = models.FloatField(default=0.0)
    
    class Meta:
        ordering = ['-metric_date']
