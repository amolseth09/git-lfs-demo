# simple_csv_generator.py
import csv
import random
import string
import os
from datetime import datetime

def generate_csv_files():
    """Generate 4 CSV files of different sizes"""
    
    print("Generating 4 sample CSV files...\n")
    
    # File configurations: (filename, rows, description)
    files = [
        ("small_data.csv", 10000, "Small Dataset (~1MB)"),
        ("medium_data.csv", 50000, "Medium Dataset (~5MB)"),
        ("large_data.csv", 200000, "Large Dataset (~20MB)"),
        ("extra_large_data.csv", 500000, "Extra Large Dataset (~50MB)")
    ]
    
    for filename, rows, description in files:
        print(f"Creating {description}...")
        
        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            
            # Write header
            writer.writerow([
                'ID', 'Transaction_ID', 'Customer_Name', 'Product', 
                'Quantity', 'Price', 'Total', 'Date', 'Region', 'Status'
            ])
            
            # Write data
            for i in range(rows):
                quantity = random.randint(1, 100)
                price = round(random.uniform(10, 1000), 2)
                total = round(quantity * price, 2)
                
                writer.writerow([
                    i + 1,
                    f"TX{random.randint(100000, 999999)}",
                    f"Customer_{random.randint(1, 1000)}",
                    random.choice(['Laptop', 'Phone', 'Tablet', 'Monitor', 'Keyboard']),
                    quantity,
                    price,
                    total,
                    f"2024-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
                    random.choice(['North', 'South', 'East', 'West']),
                    random.choice(['Completed', 'Pending', 'Cancelled'])
                ])
                
                # Show progress for large files
                if rows >= 100000 and (i + 1) % (rows // 10) == 0:
                    print(f"  {((i + 1) / rows) * 100:.0f}% complete...")
        
        # Show file size
        size_mb = os.path.getsize(filename) / (1024 * 1024)
        print(f"✓ Created {filename} ({size_mb:.2f} MB)\n")
    
    print("="*50)
    print("All 4 CSV files generated successfully!")
    print("Files created:")
    print("1. small_data.csv (~1MB)")
    print("2. medium_data.csv (~5MB)")
    print("3. large_data.csv (~20MB)")
    print("4. extra_large_data.csv (~50MB)")
    print("="*50)

if __name__ == "__main__":
    generate_csv_files()