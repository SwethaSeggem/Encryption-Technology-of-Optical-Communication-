import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import secrets
import os

def generate_encryption_dataset(n_records=1000):
    np.random.seed(42)
    data = []
    base_date = datetime(2026, 1, 1)
    
    for i in range(n_records):
        key_sequence = ''.join(secrets.choice('01') for _ in range(256))
        record = {
            'log_id': i+1,
            'timestamp': base_date + timedelta(seconds=np.random.randint(0, 1000000)),
            'input_signal_length': np.random.randint(1000, 10000),
            'chaotic_signal_strength': round(np.random.uniform(0.7, 1.0), 4),
            'time_delay_removed': np.random.choice([True, False], p=[0.85, 0.15]),
            'encryption_strength': round(np.random.uniform(0.8, 1.0), 4),
            'phase_modulation_depth': round(np.random.uniform(0.6, 0.95), 4),
            'synchronization_accuracy': round(np.random.uniform(0.9, 1.0), 4),
            'digital_key_sequence': key_sequence[:50] + '...',
            'transmission_status': np.random.choice(['success', 'partial', 'failed'], p=[0.8, 0.15, 0.05])
        }
        data.append(record)
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    print("🔄 Generating Optical Encryption Dataset...")
    dataset = generate_encryption_dataset(5000)
    
    os.makedirs('datasets', exist_ok=True)
    dataset.to_csv('datasets/optical_encryption_data.csv', index=False)
    print("✅ Dataset generated: datasets/optical_encryption_data.csv")
    
    keys_df = dataset[['log_id', 'digital_key_sequence', 'encryption_strength']].head(100)
    keys_df.to_csv('datasets/sample_encryption_keys.csv', index=False)
    print("✅ Sample keys generated: datasets/sample_encryption_keys.csv")
    print("🎉 DATASETS READY FOR AI MODULES!")
