import os
import urllib.request
import pandas as pd
import numpy as np

def download_dataset():
    url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    dest = "titanic_raw.csv"
    if not os.path.exists(dest):
        urllib.request.urlretrieve(url, dest)
    return dest

def clean_data(raw_filepath):
    df = pd.read_csv(raw_filepath)
    
    # Introduce duplicates for demonstration
    duplicates = df.head(5).copy()
    df = pd.concat([df, duplicates], ignore_index=True)
    
    df = df.drop_duplicates()
    
    # Missing value imputation
    age_median = df['Age'].median()
    df['Age'] = df['Age'].fillna(age_median)
    
    embarked_mode = df['Embarked'].mode()[0]
    df['Embarked'] = df['Embarked'].fillna(embarked_mode)
    
    df['Cabin'] = df['Cabin'].fillna('Unknown')
    
    # Outlier handling (IQR)
    q1 = df['Fare'].quantile(0.25)
    q3 = df['Fare'].quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    
    df['Fare_Capped'] = np.where(df['Fare'] > upper_bound, upper_bound,
                                 np.where(df['Fare'] < lower_bound, lower_bound, df['Fare']))
    
    cleaned_filepath = "titanic_cleaned.csv"
    df.to_csv(cleaned_filepath, index=False)
    return df

if __name__ == "__main__":
    raw_file = download_dataset()
    clean_data(raw_file)
