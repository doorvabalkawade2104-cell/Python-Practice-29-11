"""Several charts in one figure."""
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(1, 10, 50)
fig, axes = plt.subplots(2, 2, figsize=(9, 7))
for ax, y, title in zip(axes.flat, [x, x**2, np.sqrt(x), np.log(x)],
                        ["linear", "square", "root", "log"]):
    ax.plot(x, y)
    ax.set_title(title)
fig.suptitle("Functions")
plt.tight_layout()
plt.show()
