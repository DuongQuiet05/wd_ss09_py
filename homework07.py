import matplotlib.pyplot as plt

products = ["Áo", "Quần", "Giày", "Túi", "Mũ", "Tất"]
sales = [150, 120, 200, 90, 65, 80]

plt.bar(products, sales, color="green", edgecolor="black")

for i, v in enumerate(sales):
    plt.text(i, v, str(v), ha="center", va="bottom", color="white", fontweight="bold")

plt.title("Doanh số bán hàng tháng 10/2025")

plt.show()
