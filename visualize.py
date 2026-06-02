import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("dataset/heart.csv")

df['target'].value_counts().plot(kind='bar')

plt.title("Disease Distribution")
plt.show()