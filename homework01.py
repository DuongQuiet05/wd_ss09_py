import matplotlib.pyplot as pl
import numpy as np


# tạo mảng từ 0 đến 10
x = np.random.randint(0,10,10)
print(x)
y = x**2
fig, ax = pl.subplots(figsize=(8,4))

#vẽ dồ thị
ax.plot(x,y,marker='o')

# khai báo biểu đồ
ax.set_title("Biểu đồ y=x^2")
ax.set_xlabel("x", fontsize=14)
ax.set_ylabel("y", fontsize=14)


pl.show()