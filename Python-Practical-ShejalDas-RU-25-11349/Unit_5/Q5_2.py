# Name: Shejal Das | Roll No: RU-25-11349 | Unit: 5 | Question: 5.2
# Student performance report using Pandas and Matplotlib
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": [f"Student{i}" for i in range(1, 21)],
    "Math": [78, 85, 67, 90, 56, 72, 88, 61, 79, 83, 69, 94, 58, 75, 81, 66, 87, 73, 92, 64],
    "Python": [82, 79, 71, 91, 60, 75, 85, 65, 80, 88, 70, 96, 62, 78, 84, 68, 89, 76, 93, 67],
    "DBMS": [74, 82, 69, 88, 59, 77, 90, 63, 76, 85, 72, 92, 57, 79, 83, 65, 86, 74, 95, 61],
    "DSA": [70, 86, 65, 93, 54, 74, 89, 60, 78, 84, 68, 95, 56, 77, 82, 64, 88, 72, 91, 62],
    "Statistics": [76, 80, 68, 89, 58, 73, 87, 62, 77, 86, 71, 94, 55, 78, 85, 67, 90, 75, 92, 63]
}
df = pd.DataFrame(data)
subjects = ["Math", "Python", "DBMS", "DSA", "Statistics"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100
df["Grade"] = pd.cut(df["Percentage"], bins=[-1, 39, 49, 59, 69, 100], labels=["F", "D", "C", "B", "A"])
print("Subject averages:\n", df[subjects].mean())
print("\nStudent report:\n", df)
print("\nGrade distribution:\n", df["Grade"].value_counts())
df.to_csv("student_performance.csv", index=False)

df[subjects].mean().plot(kind="bar", title="Average Marks per Subject", ylabel="Average Marks", legend=True)
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("subject_averages.png", dpi=300)
plt.close()

grade_counts = df["Grade"].value_counts()
plt.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
        explode=[0.1 if x == grade_counts.idxmax() else 0 for x in grade_counts.index])
plt.title("Grade Distribution")
plt.legend()
plt.tight_layout()
plt.savefig("grade_distribution.png", dpi=300)
plt.close()

plt.hist(df["Percentage"], bins=6, edgecolor="black")
plt.title("Distribution of Overall Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")
plt.grid(axis="y")
plt.tight_layout()
plt.savefig("percentage_histogram.png", dpi=300)
plt.close()
print("Saved three chart PNG files.")
