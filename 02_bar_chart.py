"""Grouped bar chart: compare categories."""
import matplotlib.pyplot as plt
import numpy as np

months = ["Jan", "Feb", "Mar"]
x = np.arange(len(months))
a = plt.bar(x - 0.2, [20, 35, 30], 0.4, label="2025")
b = plt.bar(x + 0.2, [25, 32, 40], 0.4, label="2026")
plt.bar_label(a)
plt.bar_label(b)
plt.xticks(x, months)
plt.title("Sales by Month")
plt.legend()
plt.tight_layout()
plt.show()
