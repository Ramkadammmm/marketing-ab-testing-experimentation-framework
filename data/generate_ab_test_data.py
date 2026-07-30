"""
A/B Testing & Marketing Experimentation Dataset Generator
Generates realistic user-level experiment logs comparing Control vs Treatment variants for ad creative and checkout UX tests.
"""

import os
import numpy as np
import pandas as pd

def generate_ab_test_dataset(num_users=50000, random_seed=42):
    np.random.seed(random_seed)
    
    user_ids = [f"USR-{100000 + i}" for i in range(num_users)]
    device_types = ['Mobile App', 'Desktop Web', 'Mobile Web']
    user_segments = ['New Visitor', 'Returning Member', 'VIP Loyalty']
    traffic_sources = ['Paid Search', 'Meta Ads', 'Direct', 'Organic Search']
    
    device_list = np.random.choice(device_types, size=num_users, p=[0.55, 0.30, 0.15])
    segment_list = np.random.choice(user_segments, size=num_users, p=[0.60, 0.30, 0.10])
    source_list = np.random.choice(traffic_sources, size=num_users, p=[0.40, 0.30, 0.15, 0.15])
    
    # 50/50 A/B split assignment
    variant_list = np.random.choice(['Control (Original UX)', 'Treatment (New AI Ad/UX)'], size=num_users, p=[0.50, 0.50])
    
    # Base conversion rate = 4.5%
    # Treatment has a true lift of +1.2% (5.7% vs 4.5%)
    base_cvr = np.where(segment_list == 'VIP Loyalty', 0.085,
               np.where(segment_list == 'Returning Member', 0.055, 0.035))
    
    treatment_effect = np.where(variant_list == 'Treatment (New AI Ad/UX)', 0.012, 0.0)
    actual_cvr = np.clip(base_cvr + treatment_effect + np.random.normal(0, 0.002, size=num_users), 0.005, 0.25)
    
    converted = np.random.binomial(n=1, p=actual_cvr)
    
    # Order Value for converted users
    booking_value = np.where(
        converted == 1,
        np.round(np.random.gamma(shape=4.0, scale=40.0, size=num_users) + 30.0, 2),
        0.0
    )
    
    df = pd.DataFrame({
        'user_id': user_ids,
        'variant': variant_list,
        'device': device_list,
        'user_segment': segment_list,
        'traffic_source': source_list,
        'converted': converted,
        'booking_value_usd': booking_value
    })
    
    return df

if __name__ == '__main__':
    output_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, 'ab_test_experiment_logs.csv')
    print("Generating 50,000 A/B test user logs...")
    df = generate_ab_test_dataset(50000)
    df.to_csv(file_path, index=False)
    print(f"Dataset successfully created at: {file_path}")
