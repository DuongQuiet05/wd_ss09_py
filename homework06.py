import matplotlib.pyplot as plt

nam = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
dan_so = [92, 93, 94, 95, 96, 97, 98, 99, 100, 101]

plt.plot(nam, dan_so, color="blue", linestyle="-", marker="o", label="Dân số VN")
plt.title("Tăng trưởng dân số Việt Nam 2015–2024")
plt.xlabel("Năm")
plt.ylabel("Dân số (triệu người)")
plt.grid(True)
plt.legend()

plt.show()
