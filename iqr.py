import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv("placement.csv")
print(df.head)
print(df.shape)

fig, ax = plt.subplots(1, 2, figsize=(12, 5))
sns.histplot(df["cgpa"], kde=True, ax=ax[0])
ax[0].set_title("cgpa")
sns.histplot(df["placement_exam_marks"], kde=True, ax=ax[1])
ax[1].set_title("placement_exam_marks")
plt.tight_layout()
plt.show()

sns.boxplot(x=df["placement_exam_marks"])
plt.title("Placement Exam Marks Boxplot")
plt.show()

# IQR method 1
Q1 = df["placement_exam_marks"].quantile(0.25)
Q3 = df["placement_exam_marks"].quantile(0.75)
print(Q1)
print(Q3)

IQR = Q3 - Q1
print(IQR)

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR
print(lower_limit)
print(upper_limit)

outliers = df[(df["placement_exam_marks"] < lower_limit) | (df["placement_exam_marks"] > upper_limit)]
print(outliers)

trimmed_df = df.drop(outliers.index)
print(trimmed_df.shape)

# capping methos 2
df.loc[df["placement_exam_marks"] > upper_limit, "placement_exam_marks"] = upper_limit
df.loc[df["placement_exam_marks"] < lower_limit, "placement_exam_marks"] = lower_limit

# check it if capping worked
print(df["placement_exam_marks"].max())
print(upper_limit)
print(df["placement_exam_marks"].min())
print(lower_limit)