"""Style, annotate and save a figure."""
import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 8)
y = np.array([3, 5, 4, 8, 12, 9, 7])
plt.figure(figsize=(8, 4))
plt.plot(x, y, color="green", marker="o", linewidth=2)
plt.annotate("peak", xy=(5, 12), xytext=(6, 11.5), arrowprops={"arrowstyle": "->"})
plt.title("Daily Visitors")
plt.savefig("visitors.png", dpi=150, bbox_inches="tight")
plt.tight_layout()
plt.show()
