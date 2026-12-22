"""Scatter plot: relationship between variables."""
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(1)
x = rng.random(80) * 10
y = 2 * x + rng.normal(0, 2, 80)
points = plt.scatter(x, y, c=y, cmap="viridis")
plt.colorbar(points, label="y value")
plt.title("x vs y")
plt.tight_layout()
plt.show()
