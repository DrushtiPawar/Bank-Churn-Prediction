import kagglehub

# Download latest version
path = kagglehub.dataset_download("shrutimechlearn/churn-modelling")

print("Path to dataset files:", path)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset
df = pd.read_csv('Churn_Modelling.csv')

# Set a clean visual style
sns.set_theme(style="whitegrid")

# --- CHART 1: Churn by Active Membership ---
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x='IsActiveMember', hue='Exited', palette='Set2')
plt.title('Customer Churn by Active Membership (0 = Inactive, 1 = Active)')
plt.xlabel('Is Active Member')
plt.ylabel('Number of Customers')
plt.legend(title='Exited', labels=['Stayed (0)', 'Churned (1)'])
plt.tight_layout()
plt.savefig('churn_by_active_member.png')  # Saves image to your folder
plt.show()  # Opens a pop-up window with the chart

# --- CHART 2: Churn by Age Group ---
# Group individual ages into clean brackets so the bar chart isn't crowded
df['Age_Group'] = pd.cut(
    df['Age'], 
    bins=[17, 30, 45, 60, 100], 
    labels=['18-30', '31-45', '46-60', '60+']
)

plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='Age_Group', hue='Exited', palette='Set1')
plt.title('Customer Churn by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Number of Customers')
plt.legend(title='Exited', labels=['Stayed (0)', 'Churned (1)'])
plt.tight_layout()
plt.savefig('churn_by_age_group.png')  # Saves image to your folder
plt.show()

