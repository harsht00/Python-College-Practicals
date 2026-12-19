import matplotlib.pyplot as plt
years = [2022, 2023, 2024, 2025, 2026]
students = [120, 150, 180, 210, 250]
plt.plot(years, students, marker="o")
plt.title("College Student Growth")
plt.xlabel("Year")
plt.ylabel("Number of Students")
plt.grid(True)
plt.savefig("student_growth.png", dpi=300, bbox_inches="tight")
print("Chart saved as student_growth.png")
plt.show()
