import pandas as pd
import numpy as np

# Load CSV
df = pd.read_csv("IEQ_data_suggested.csv")

# Function to increase productivity_score based on mismatch_score
def adjust_productivity(row):
    current = row['productivity_score']
    required = row['required_productivity_score']
    mismatch = required - current

    if mismatch <= 0:
        return min(current, 100)

    # Apply a boost between 10–30% of the mismatch
    boost = np.random.uniform(0.1, 0.3) * mismatch
    new_score = current + boost
    return min(round(new_score, 1), 100)

# Apply improvement
df['productivity_score'] = df.apply(adjust_productivity, axis=1)

# Recalculate mismatch values
df['mismatch_score'] = (df['required_productivity_score'] - df['productivity_score']).clip(lower=0).round(1)
df['most_common_mismatch_level'] = df['mismatch_score']  # sync both fields

# Save to new CSV
df.to_csv("IEQ_data_suggested.csv", index=False)
print("✅ Cleaned data saved to 'IEQ_data_suggested.csv'")
