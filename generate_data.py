"""
Sensor Data Generator for Livestock Disease Detection
Generates synthetic animal health data for testing and demos
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_sensor_data(num_animals=50, readings_per_animal=5, output_path='data/sensor_data.csv'):
    """
    Generate synthetic sensor data for livestock monitoring.
    
    Args:
        num_animals: Number of unique animals to generate data for
        readings_per_animal: Number of readings per animal
        output_path: Path to save the CSV file
    
    Returns:
        DataFrame with sensor data
    """
    
    print("=" * 60)
    print("Livestock Sensor Data Generator")
    print("=" * 60)
    
    # Ensure data directory exists
    os.makedirs(os.path.dirname(output_path) if os.path.dirname(output_path) else '.', exist_ok=True)
    
    data = []
    base_time = datetime.now()
    
    np.random.seed(42)  # For reproducibility
    
    for animal_num in range(1, num_animals + 1):
        animal_id = f"COW{animal_num:03d}"
        
        # Randomly decide if this animal should be abnormal (5% chance)
        is_abnormal = np.random.random() < 0.05
        
        for reading_num in range(readings_per_animal):
            timestamp = base_time + timedelta(minutes=5 * animal_num + 1 * reading_num)
            
            if is_abnormal:
                # Abnormal readings: high heart rate, high temperature, low movement
                heart_rate = np.random.randint(108, 125)
                temperature = np.random.uniform(39.5, 40.8)
                movement = np.random.randint(15, 35)
            else:
                # Normal readings
                heart_rate = np.random.randint(65, 105)
                temperature = np.random.uniform(37.8, 39.2)
                movement = np.random.randint(40, 70)
            
            data.append({
                'animal_id': animal_id,
                'heart_rate': heart_rate,
                'temperature': round(temperature, 1),
                'movement': movement,
                'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S')
            })
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Sort by animal_id and timestamp
    df = df.sort_values(['animal_id', 'timestamp']).reset_index(drop=True)
    
    # Save to CSV
    df.to_csv(output_path, index=False)
    
    print(f"\n✓ Generated {len(df)} sensor readings")
    print(f"✓ Animals: {df['animal_id'].nunique()}")
    print(f"✓ Date range: {df['timestamp'].min()} to {df['timestamp'].max()}")
    print(f"✓ Saved to: {output_path}")
    
    # Print statistics
    print("\n" + "=" * 60)
    print("Data Statistics")
    print("=" * 60)
    print(f"\nHeart Rate (bpm):")
    print(f"  Mean: {df['heart_rate'].mean():.1f}")
    print(f"  Min: {df['heart_rate'].min()}")
    print(f"  Max: {df['heart_rate'].max()}")
    
    print(f"\nTemperature (°C):")
    print(f"  Mean: {df['temperature'].mean():.1f}")
    print(f"  Min: {df['temperature'].min():.1f}")
    print(f"  Max: {df['temperature'].max():.1f}")
    
    print(f"\nMovement (steps/min):")
    print(f"  Mean: {df['movement'].mean():.1f}")
    print(f"  Min: {df['movement'].min()}")
    print(f"  Max: {df['movement'].max()}")
    
    print(f"\n✓ Data generation complete!\n")
    
    return df


if __name__ == '__main__':
    # Generate data
    generate_sensor_data(
        num_animals=50,
        readings_per_animal=5,
        output_path='data/sensor_data.csv'
    )
