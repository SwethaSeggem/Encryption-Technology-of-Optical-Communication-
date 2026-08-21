from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
import uuid

User = get_user_model()

class EncryptionKey(models.Model):
    KEY_TYPE_CHOICES = [
        ('digital_random', 'Digital Random Sequence'),
        ('chaotic_phase', 'Chaotic Phase Modulation'),
        ('ai_enhanced', 'AI Enhanced Chaotic'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='encryption_keys')  # FIXED
    key_type = models.CharField(max_length=20, choices=KEY_TYPE_CHOICES, default='digital_random')
    digital_sequence = models.TextField()
    key_strength_bits = models.PositiveIntegerField(default=256)
    chaotic_params = models.JSONField(default=dict)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.get_key_type_display()} Key"

class TransmissionLog(models.Model):  # KEEP THIS - ONLY ONE COPY
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('encrypted', 'Encrypted'),
        ('transmitted', 'Transmitted'),
        ('decrypted', 'Decrypted'),
        ('failed', 'Failed'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='transmission_logs')  # FIXED
    input_data = models.TextField()
    encrypted_data = models.TextField(blank=True)
    decrypted_data = models.TextField(blank=True)
    key = models.ForeignKey(EncryptionKey, on_delete=models.SET_NULL, null=True, blank=True, related_name='logs')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    time_delay_removed = models.BooleanField(default=False)
    encryption_strength = models.FloatField(default=0.0)
    chaotic_signal_strength = models.FloatField(default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Log-{str(self.id)[:8]} - {self.status}"
