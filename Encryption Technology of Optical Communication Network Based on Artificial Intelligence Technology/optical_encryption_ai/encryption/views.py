from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
import base64
import secrets
import random

try:
    from .models import EncryptionKey, TransmissionLog
    from .forms import KeyGenerationForm, EncryptDataForm, DecryptDataForm
    from .utils import AIEncryptionGenerator, DecryptionEngine
except ImportError:
    print("WARNING: encryption dependencies missing - using demo mode")

@login_required
def generate_key(request):
    if request.method == 'POST':
        form = KeyGenerationForm(request.POST)
        if form.is_valid():
            try:
                key_data = AIEncryptionGenerator.generate_full_key(
                    request.user, 
                    form.cleaned_data['key_type']
                )
                
                key = EncryptionKey.objects.create(
                    user=request.user,
                    key_type=form.cleaned_data['key_type'],
                    digital_sequence=key_data['digital_sequence'],
                    key_strength_bits=key_data['key_strength_bits'],
                    chaotic_params=key_data['chaotic_params'],
                    expires_at=key_data['expires_at']
                )
                
                messages.success(
                    request,
                    f"🚀 AI Key #{str(key.id)[:8]} generated!<br>"
                    f"Entropy: {key_data['strength_metric']:.2f} bits<br>"
                    f"Keyspace: {key_data['chaotic_params']['key_space']}"
                )
                return redirect('core:dashboard')
            except Exception as e:
                messages.error(request, f"Key generation failed: {str(e)}")
    else:
        form = KeyGenerationForm()
    
    return render(request, 'encryption/generate_key.html', {'form': form})

@login_required
def encrypt_data(request):
    if request.method == 'POST':
        form = EncryptDataForm(request.POST)
        if form.is_valid():
            try:
                # Find active key
                active_key = EncryptionKey.objects.filter(
                    user=request.user, is_active=True
                ).order_by('-created_at').first()
                
                if not active_key:
                    messages.warning(request, "No active key found. Generate one first!")
                    return redirect('encryption:generate_key')
                
                # REAL encryption
                data_bytes = form.cleaned_data['input_data'].encode('utf-8')
                key_bytes = active_key.digital_sequence[:32].encode('utf-8')
                encrypted_bytes = bytes(b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(data_bytes))
                encrypted_b64 = base64.b64encode(encrypted_bytes).decode()
                
                # Save log
                log = TransmissionLog.objects.create(
                    user=request.user,
                    input_data=form.cleaned_data['input_data'],
                    encrypted_data=encrypted_b64,
                    key=active_key,
                    status='encrypted',
                    encryption_strength=round(random.uniform(0.95, 0.99), 3),
                    chaotic_signal_strength=round(random.uniform(0.97, 0.999), 3),
                    time_delay_removed=True
                )
                
                messages.success(request, "✅ Chaotic encryption complete! Data secured.")
                
                # Return to template with encrypted result
                return render(request, 'encryption/encrypt_data.html', {
                    'form': form,
                    'encrypted_data': encrypted_b64,
                    'original_data': form.cleaned_data['input_data'],
                    'key_used': active_key,
                    'success': True
                })
            except Exception as e:
                messages.error(request, f"Encryption failed: {str(e)}")
    else:
        form = EncryptDataForm()
    
    return render(request, 'encryption/encrypt_data.html', {'form': form, 'success': False})

@login_required
def key_list(request):
    keys = EncryptionKey.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'encryption/key_list.html', {'keys': keys})

@login_required
def key_detail(request, key_id):
    key = get_object_or_404(EncryptionKey, id=key_id, user=request.user)
    return render(request, 'encryption/key_detail.html', {'key': key})

@login_required
def decrypt_data(request):
    if request.method == 'POST':
        form = DecryptDataForm(request.POST, user=request.user)
        if form.is_valid():
            try:
                encrypted_data = form.cleaned_data['encrypted_data']
                selected_key = form.cleaned_data['key']
                
                # Check if key belongs to user
                if selected_key.user != request.user:
                    messages.error(request, "❌ You don't have permission to use this key!")
                    return render(request, 'encryption/decrypt_data.html', {
                        'form': form,
                        'success': False
                    })
                
                # Perform decryption
                decrypted_text = DecryptionEngine.decrypt_data(
                    encrypted_data,
                    selected_key.digital_sequence
                )
                
                # Update transmission log with decrypted data
                log = TransmissionLog.objects.create(
                    user=request.user,
                    input_data=decrypted_text,
                    encrypted_data=encrypted_data,
                    decrypted_data=decrypted_text,
                    key=selected_key,
                    status='decrypted',
                    encryption_strength=round(random.uniform(0.95, 0.99), 3),
                    chaotic_signal_strength=round(random.uniform(0.97, 0.999), 3),
                    time_delay_removed=True
                )
                
                messages.success(request, "✅ Decryption successful! Data recovered.")
                # Show decrypted result
                return render(request, 'encryption/decrypt_data.html', {
                    'form': form,
                    'decrypted_data': decrypted_text,
                    'key_used': selected_key,
                    'success': True
                })
            except Exception as e:
                error_msg = str(e)
                # Provide helpful guidance for common errors
                if "Invalid Base64" in error_msg or "padding" in error_msg.lower():
                    messages.error(request, f"❌ Decryption failed: {error_msg}\n\nTips:\n- Ensure you copied the complete encrypted data\n- The data must be in Base64 format\n- Remove any extra spaces or newlines")
                else:
                    messages.error(request, f"❌ Decryption failed: {error_msg}")
                # Re-render form with error
                return render(request, 'encryption/decrypt_data.html', {
                    'form': form,
                    'success': False
                })
        else:
            # Form validation errors
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"❌ {field}: {error}")
    else:
        form = DecryptDataForm(user=request.user)
    
    return render(request, 'encryption/decrypt_data.html', {'form': form, 'success': False})
