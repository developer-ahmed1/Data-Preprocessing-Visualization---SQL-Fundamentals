import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (8, 5)
plt.rcParams['font.size'] = 10

def generate_plots(cleaned_filepath="titanic_cleaned.csv"):
    if not os.path.exists(cleaned_filepath):
        raise FileNotFoundError(f"Cleaned dataset not found at {cleaned_filepath}")
        
    df = pd.read_csv(cleaned_filepath)
    os.makedirs('plots', exist_ok=True)
    
    # 1. Histogram (Age Distribution)
    plt.figure()
    sns.histplot(df['Age'], kde=True, color='#2b5c8f', bins=30)
    plt.title('Passenger Age Distribution')
    plt.xlabel('Age')
    plt.ylabel('Count')
    plt.tight_layout()
    plt.savefig('plots/histogram_age.png', dpi=150)
    plt.close()
    
    # 2. Boxplot (Fare by Class)
    plt.figure()
    sns.boxplot(x='Pclass', y='Fare', data=df, palette='Set2')
    plt.title('Fare Distribution by Passenger Class')
    plt.xlabel('Passenger Class (Pclass)')
    plt.ylabel('Fare')
    plt.tight_layout()
    plt.savefig('plots/boxplot_fare.png', dpi=150)
    plt.close()
    
    # 3. Correlation Heatmap
    plt.figure(figsize=(7, 5.5))
    numeric_cols = df.select_dtypes(include=[np.number]).drop(columns=['PassengerId'])
    corr_matrix = numeric_cols.corr()
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
    plt.title('Correlation Heatmap of Numeric Features')
    plt.tight_layout()
    plt.savefig('plots/correlation_heatmap.png', dpi=150)
    plt.close()
    
    # 4. Bar Chart (Survival Rate by Class)
    plt.figure()
    sns.barplot(x='Pclass', y='Survived', data=df, color='#4c72b0', errorbar=None)
    plt.title('Survival Rate by Passenger Class')
    plt.xlabel('Passenger Class (Pclass)')
    plt.ylabel('Survival Rate')
    plt.ylim(0, 1.0)
    plt.tight_layout()
    plt.savefig('plots/survival_rate_by_class.png', dpi=150)
    plt.close()
    
    # 5. Scatter Plot (Age vs Capped Fare by Survival)
    plt.figure()
    sns.scatterplot(x='Age', y='Fare_Capped', hue='Survived', data=df, alpha=0.7, palette={0: '#e06666', 1: '#6aa84f'})
    plt.title('Scatter Plot of Age vs. Fare (Capped) by Survival')
    plt.xlabel('Age')
    plt.ylabel('Fare (Capped)')
    plt.tight_layout()
    plt.savefig('plots/age_vs_fare_scatter.png', dpi=150)
    plt.close()

if __name__ == "__main__":
    generate_plots()
