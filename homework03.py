import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 20)
y = 2*x + 3

plt.plot(x, y, color="blue", linewidth=3)
plt.title("Đường thẳng y = 2x + 3")

plt.show()
