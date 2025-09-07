import json
import pandas as pd
from datetime import datetime, timedelta

# Read the JSON file
with open('datasets/gas_prices.json', 'r') as f:
    data = json.load(f)

# Convert to DataFrame
df = pd.DataFrame(data)

# Convert numeric dates to datetime
# 39084 corresponds to January 1, 2007
base_date = datetime(2007, 1, 1)
df['date'] = pd.to_numeric(df['3']).apply(lambda x: base_date + timedelta(days=(x - 39084)))

# Format date as mm/YYYY
df['formatted_date'] = df['date'].dt.strftime('%d/%m/%Y')

# Create final DataFrame with required columns
result_df = pd.DataFrame({
    'date': df['formatted_date'],
    'price': df['4']
})

# Save to CSV
result_df.to_csv('datasets/gas.csv', index=False)
