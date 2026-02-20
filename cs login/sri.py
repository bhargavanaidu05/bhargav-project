import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("E:\collegeperformance.csv")
plt.hist(df['cgpa'],bins=10)
plt.title('distribution of cgpa scores')
plt.xlabel('cgpa')
plt.ylabel('frequency')
plt.show()

