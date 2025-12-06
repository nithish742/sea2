import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Sample employee dataset (100 employees)
data = {
    "Employee ID": range(1, 101),
    "Department": [
        "R&D","Sales","Marketing","HR","Finance","R&D","Sales","R&D","Finance","HR",
        "Marketing","R&D","Sales","R&D","Marketing","HR","Finance","R&D","Sales","R&D",
        "Marketing","HR","Finance","R&D","Sales","R&D","Marketing","HR","Finance","R&D",
        "Sales","R&D","Marketing","HR","Finance","R&D","Sales","R&D","Marketing","HR",
        "Finance","R&D","Sales","R&D","Marketing","HR","Finance","R&D","Sales","R&D",
        "Marketing","HR","Finance","R&D","Sales","R&D","Marketing","HR","Finance","R&D",
        "Sales","R&D","Marketing","HR","Finance","R&D","Sales","R&D","Marketing","HR",
        "Finance","R&D","Sales","R&D","Marketing","HR","Finance","R&D","Sales","R&D",
        "Marketing","HR","Finance","R&D","Sales","R&D","Marketing","HR","Finance","R&D",
        "Sales","R&D","Marketing","HR","Finance","R&D","Sales","R&D","Marketing","HR"
    ],
    "Region": ["North","South","East","West","North"]*20
}

df = pd.DataFrame(data)

# Frequency count for R&D
rd_count = df[df["Department"] == "R&D"].shape[0]
print(f"Frequency count for R&D department: {rd_count}")

# Create histogram
sns.set_style("whitegrid")
plt.figure(figsize=(8,6))
sns.countplot(x="Department", data=df, palette="Set2")
plt.title("Employee Distribution Across Departments")
plt.xlabel("Department")
plt.ylabel("Number of Employees")
plt.savefig("department_distribution.png", dpi=100, bbox_inches='tight')
plt.close()

# Generate HTML with embedded frequency
html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Employee Department Distribution</title>
</head>
<body>
    <h1>Employee Distribution Across Departments</h1>
    <p>Email: 25f1001910@ds.study.iitm.ac.in</p>
    <p>Frequency count for "R&D" department: {rd_count}</p>
    <img src="department_distribution.png" alt="Department Distribution">
</body>
</html>
"""

with open("employee_distribution.html", "w") as f:
    f.write(html_content)
