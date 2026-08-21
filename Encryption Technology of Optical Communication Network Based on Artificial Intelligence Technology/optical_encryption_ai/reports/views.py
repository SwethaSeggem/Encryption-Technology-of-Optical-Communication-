from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from encryption.models import TransmissionLog, EncryptionKey

@login_required
def reports_dashboard(request):
    logs = TransmissionLog.objects.filter(user=request.user).order_by('-created_at')[:10]
    keys = EncryptionKey.objects.filter(user=request.user).count()
    context = {
        'logs_count': logs.count(),
        'key_count': keys,
        'recent_logs': logs,
    }
    return render(request, 'reports/dashboard.html', context)

@login_required
def download_report(request):
    from django.http import HttpResponse
    logs = TransmissionLog.objects.filter(user=request.user)
    keys = EncryptionKey.objects.filter(user=request.user).count()
    text = 'Report generated for user: {}\nTotal Keys: {}\nTotal Logs: {}\n'.format(
        request.user.username,
        keys,
        logs.count()
    )
    response = HttpResponse(text, content_type='text/plain')
    response['Content-Disposition'] = 'attachment; filename="encryption_report.txt"'
    return response
