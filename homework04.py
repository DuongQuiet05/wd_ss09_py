
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 2*np.pi, 200)
sin_y = np.sin(x)
cos_y = np.cos(x)

plt.plot(x, sin_y, color="blue", linestyle="-")
plt.plot(x, cos_y, color="red", linestyle="--")
plt.title("So sánh sin(x) và cos(x)")

plt.show()
