import numpy as np
import matplotlib.pyplot as plt

x = np.arange(0, 11)
y1 = 2*x + 1
y2 = -x + 10

plt.plot(x, y1, color="blue", label="Đường 1")
plt.plot(x, y2, color="orange", label="Đường 2")
plt.title("Giao điểm của hai đường thẳng")
plt.grid(True)
plt.legend(loc="upper left")

plt.show()
