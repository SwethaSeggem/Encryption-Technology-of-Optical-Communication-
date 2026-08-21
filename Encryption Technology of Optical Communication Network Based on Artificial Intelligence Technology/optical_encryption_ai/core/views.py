from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.models import User

@login_required
def dashboard_view(request):
    try:
        from encryption.models import EncryptionKey, TransmissionLog
        total_keys = EncryptionKey.objects.filter(user=request.user).count()
        total_logs = TransmissionLog.objects.filter(user=request.user).count()
    except:
        total_keys = total_logs = 0
    
    context = {
        'total_users': User.objects.count(),
        'total_admins': User.objects.filter(user_type='admin').count(),
        'total_keys': total_keys,
        'total_logs': total_logs,
        'user_type': request.user.user_type,
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def admin_dashboard_view(request):
    if request.user.user_type != 'admin':
        return redirect('core:dashboard')
    
    try:
        from encryption.models import EncryptionKey, TransmissionLog
        context = {
            'total_keys': EncryptionKey.objects.count(),
            'total_logs': TransmissionLog.objects.count(),
            'total_users': User.objects.count(),
            'recent_logs': TransmissionLog.objects.all().order_by('-created_at')[:10],
            'total_admins': User.objects.filter(user_type='admin').count(),
        }
    except:
        context = {
            'total_keys': 0, 'total_logs': 0, 'total_users': User.objects.count(),
            'recent_logs': [], 'total_admins': User.objects.filter(user_type='admin').count()
        }
    return render(request, 'core/admin_dashboard.html', context)
