"""Box plot: spread and outliers."""
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(1)
plt.boxplot([rng.normal(mu, 10, 100) for mu in (50, 60, 70)])
plt.xticks([1, 2, 3], ["Class A", "Class B", "Class C"])
plt.title("Marks by Class")
plt.tight_layout()
plt.show()
