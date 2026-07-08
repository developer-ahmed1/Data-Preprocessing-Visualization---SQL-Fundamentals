import os
import pandas as pd
from sklearn.preprocessing import StandardScaler

def engineer_features(cleaned_filepath="titanic_cleaned.csv"):
    if not os.path.exists(cleaned_filepath):
        raise FileNotFoundError(f"Cleaned dataset not found at {cleaned_filepath}")
        
    df = pd.read_csv(cleaned_filepath)
    
    # Categorical encoding
    encoded_df = pd.get_dummies(df, columns=['Sex', 'Embarked'], drop_first=True, dtype=int)
    
    # Z-score standardization
    scaler = StandardScaler()
    scaled_values = scaler.fit_transform(encoded_df[['Age', 'Fare_Capped']])
    encoded_df['Age_Scaled'] = scaled_values[:, 0]
    encoded_df['Fare_Scaled'] = scaled_values[:, 1]
    
    features_filepath = "titanic_features.csv"
    encoded_df.to_csv(features_filepath, index=False)
    return encoded_df

if __name__ == "__main__":
    engineer_features()
