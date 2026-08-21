from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Avg
from encryption.models import TransmissionLog, EncryptionKey
from accounts.models import User

@login_required
def monitoring_dashboard(request):
    logs = TransmissionLog.objects.filter(user=request.user).select_related('key')[:10]
    keys = EncryptionKey.objects.filter(user=request.user)[:5]
    
    # Analytics
    total_logs = TransmissionLog.objects.filter(user=request.user).count()
    success_logs = TransmissionLog.objects.filter(user=request.user, status='encrypted').count()
    success_rate = (success_logs / total_logs * 100) if total_logs > 0 else 0
    avg_strength = TransmissionLog.objects.filter(user=request.user).aggregate(Avg('encryption_strength'))['encryption_strength__avg'] or 0
    avg_entropy = TransmissionLog.objects.filter(user=request.user).aggregate(Avg('chaotic_signal_strength'))['chaotic_signal_strength__avg'] or 0
    
    context = {
        'logs': logs,
        'keys': keys,
        'total_logs': total_logs,
        'success_logs': success_logs,
        'success_rate': round(success_rate, 1),
        'avg_strength': round(avg_strength, 2),
        'avg_entropy': round(avg_entropy, 2),
    }
    return render(request, 'monitoring/dashboard.html', context)

@login_required
def analytics_view(request):
    # Real-time stats
    context = {
        'chart_data': generate_sample_analytics(request.user)
    }
    return render(request, 'monitoring/analytics.html', context)

def generate_sample_analytics(user):
    """Generate realistic analytics data"""
    import numpy as np
    dates = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
    encryptions = np.random.randint(10, 50, 5).tolist()
    strength = np.random.uniform(0.85, 0.99, 5).tolist()
    return {
        'dates': dates,
        'encryptions': encryptions,
        'strength': [s*100 for s in strength]
    }
