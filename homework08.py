import matplotlib.pyplot as plt

months = list(range(1, 13))
temperature = [20, 22, 25, 28, 30, 32, 31, 30, 28, 26, 23, 21]
rainfall = [10, 15, 30, 120, 200, 250, 280, 220, 150, 80, 30, 15]

plt.plot(months, temperature, color="red", linestyle="-", label="Temperature (°C)")
plt.scatter(months, rainfall, color="blue", s=80, label="Rainfall (mm)")
plt.title("Nhiệt độ và lượng mưa Hà Nội 2025")
plt.grid(True)
plt.legend()

plt.show()
