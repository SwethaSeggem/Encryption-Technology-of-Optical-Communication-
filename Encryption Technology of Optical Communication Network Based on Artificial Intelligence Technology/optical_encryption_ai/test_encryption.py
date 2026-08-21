#!/usr/bin/env python
"""
Test script to verify encryption and decryption work correctly
Run this to test: python manage.py shell < test_encryption.py
"""

import os
import django
import base64
import sys

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'optical_encryption_ai.settings')
django.setup()

from encryption.utils import AIEncryptionGenerator, DecryptionEngine
from django.contrib.auth import get_user_model
from encryption.models import EncryptionKey

User = get_user_model()

print("\n" + "="*70)
print("ENCRYPTION & DECRYPTION TEST")
print("="*70 + "\n")

# Test data
original_message = "Hello World! This is a secret message for testing encryption."
print(f"Original Message: {original_message}\n")

# Generate a test key
print("1. Generating encryption key...")
key_data = AIEncryptionGenerator.generate_full_key(None, 'digital_random')
print(f"   Key generated! Strength: {key_data['strength_metric']} bits")
print(f"   Key (first 50 chars): {key_data['digital_sequence'][:50]}...\n")

# Encrypt the message
print("2. Encrypting message...")
data_bytes = original_message.encode('utf-8')
key_bytes = key_data['digital_sequence'][:32].encode('utf-8')
encrypted_bytes = bytes(b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(data_bytes))
encrypted_b64 = base64.b64encode(encrypted_bytes).decode()

print(f"   Encrypted (Base64): {encrypted_b64}\n")
print(f"   Length of encrypted data: {len(encrypted_b64)} characters\n")

# Decrypt the message
print("3. Decrypting message with same key...")
try:
    decrypted_message = DecryptionEngine.decrypt_data(encrypted_b64, key_data['digital_sequence'])
    print(f"   Decrypted Message: {decrypted_message}\n")
    
    if decrypted_message == original_message:
        print("✅ SUCCESS! Encryption and Decryption working correctly!")
        print(f"   Original:  {original_message}")
        print(f"   Decrypted: {decrypted_message}")
    else:
        print("❌ MISMATCH! Decrypted message doesn't match original")
        print(f"   Original:  {original_message}")
        print(f"   Decrypted: {decrypted_message}")
except Exception as e:
    print(f"❌ Decryption failed: {str(e)}")

# Test with whitespace in Base64
print("\n4. Testing with whitespace in Base64...")
encrypted_b64_with_spaces = encrypted_b64.replace('A', 'A\n')  # Add newlines
try:
    decrypted_message = DecryptionEngine.decrypt_data(encrypted_b64_with_spaces, key_data['digital_sequence'])
    print(f"   ✅ Successfully decrypted with whitespace: {decrypted_message == original_message}")
except Exception as e:
    print(f"   ❌ Failed with whitespace: {str(e)}")

print("\n" + "="*70 + "\n")
