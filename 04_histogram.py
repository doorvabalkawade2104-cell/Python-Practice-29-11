"""Histogram: distribution."""
import matplotlib.pyplot as plt
import numpy as np

data = np.random.default_rng(1).normal(60, 12, 500)
plt.hist(data, bins=25, edgecolor="black")
plt.axvline(data.mean(), color="red", label="mean")
plt.title("Score Distribution")
plt.legend()
plt.tight_layout()
plt.show()
