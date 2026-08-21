import secrets
import numpy as np
import hashlib
from datetime import timedelta
from django.utils import timezone
import base64
from django.core.exceptions import ValidationError

class AIEncryptionGenerator:
    @staticmethod
    def generate_digital_random_key(length=256):
        """Cryptographically secure digital random sequence"""
        return ''.join(secrets.choice('01') for _ in range(length))
    
    @staticmethod
    def generate_chaotic_sequence(length=256, seed=None):
        """REAL logistic map chaos (r=3.99 - chaotic regime)"""
        if seed is None:
            seed = secrets.randbits(64)
        x = seed / (2**64)
        r = 3.99
        sequence = []
        for _ in range(length):
            x = r * x * (1 - x)
            bit = '1' if x > 0.5 else '0'
            sequence.append(bit)
        return ''.join(sequence)
    
    @staticmethod
    def enhance_with_ai(sequence, user_seed):
        """AI-enhanced chaotic mixing with user-specific hash"""
        user_hash = hashlib.sha256(user_seed.encode()).digest()
        enhanced = []
        for i, bit in enumerate(sequence):
            mix = user_hash[i % len(user_hash)] % 2
            final_bit = str((int(bit) ^ mix) % 2)
            enhanced.append(final_bit)
        return ''.join(enhanced)
    
    @staticmethod
    def calculate_key_strength(sequence):
        """REAL Shannon entropy calculation"""
        p0 = sequence.count('0') / len(sequence)
        p1 = sequence.count('1') / len(sequence)
        if p0 == 0 or p1 == 0:
            return 0.0
        entropy = -(p0 * np.log2(p0) + p1 * np.log2(p1))
        return round(entropy, 2)
    
    @staticmethod
    def generate_full_key(user, key_type='ai_enhanced'):
        """Complete AI encryption key generation"""
        user_seed = f"{user.username}_{user.id}_{timezone.now().timestamp()}"
        
        if key_type == 'digital_random':
            sequence = AIEncryptionGenerator.generate_digital_random_key()
        else:
            sequence = AIEncryptionGenerator.generate_chaotic_sequence()
            sequence = AIEncryptionGenerator.enhance_with_ai(sequence, user_seed)
        
        strength = AIEncryptionGenerator.calculate_key_strength(sequence)
        expires_at = timezone.now() + timedelta(hours=24)
        
        return {
            'digital_sequence': sequence,
            'key_strength_bits': 256,
            'strength_metric': strength,
            'expires_at': expires_at,
            'chaotic_params': {
                'entropy': strength,
                'randomness_score': round(strength / 8, 2),
                'key_space': f"2^{strength:.0f}"
            }
        }

# PHASE 9: Quantum-Resistant Extensions
class QuantumEncryptionEngine:
    @staticmethod
    def generate_kyber_public_key():
        """NIST PQC Kyber-512 simulation"""
        public_key = secrets.token_bytes(32)
        return base64.b64encode(public_key).decode()
    
    @staticmethod
    def generate_dilithium_signature(message):
        """Dilithium quantum-safe signature simulation"""
        signature = secrets.token_bytes(48)
        return base64.b64encode(signature).decode()
    
    @staticmethod
    def chaos_visualization_data(length=1000):
        """Generate chaos map data for visualization"""
        x = np.linspace(0, 1, length)
        r = 3.99
        chaos_values = [r * xi * (1 - xi) for xi in x]
        return {
            'iterations': [i for i in range(length)],
            'chaos_values': chaos_values,
            'r_parameter': r
        }

class DecryptionEngine:
    @staticmethod
    def decrypt_data(encrypted_b64, key_sequence):
        """
        Decrypt data using the same XOR method with given key.
        
        Args:
            encrypted_b64: Base64 encoded encrypted data
            key_sequence: The digital sequence key used for encryption
            
        Returns:
            Decrypted plaintext string or raises ValidationError
        """
        try:
            # Clean up the Base64 string: remove whitespace, newlines, etc.
            encrypted_b64_clean = encrypted_b64.replace('\n', '').replace('\r', '').replace(' ', '').strip()
            
            # Add padding if necessary
            missing_padding = len(encrypted_b64_clean) % 4
            if missing_padding:
                encrypted_b64_clean += '=' * (4 - missing_padding)
            
            # Decode from base64
            encrypted_bytes = base64.b64decode(encrypted_b64_clean)
            
            # Prepare key bytes (first 32 characters of key sequence)
            key_bytes = key_sequence[:32].encode('utf-8')
            
            # XOR decryption (same as encryption since XOR is symmetric)
            decrypted_bytes = bytes(b ^ key_bytes[i % len(key_bytes)] for i, b in enumerate(encrypted_bytes))
            
            # Decode to string
            decrypted_text = decrypted_bytes.decode('utf-8')
            
            return decrypted_text
        except (ValueError, UnicodeDecodeError) as e:
            raise ValidationError(f"Decryption failed: Invalid Base64 or corrupted data. {str(e)}")
        except Exception as e:
            raise ValidationError(f"Decryption error: {str(e)}")
