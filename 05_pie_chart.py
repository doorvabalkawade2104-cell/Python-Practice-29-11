"""Pie chart: parts of a whole."""
import matplotlib.pyplot as plt
import numpy as np

plt.pie([45, 30, 15, 10], labels=["Rent", "Food", "Travel", "Other"],
        autopct="%1.0f%%", startangle=90)
plt.title("Monthly Budget")
plt.tight_layout()
plt.show()
