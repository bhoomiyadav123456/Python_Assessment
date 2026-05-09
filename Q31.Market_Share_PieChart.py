"""Q31. Plot a pie chart showing market share of different smartphone brands and highlight the brand with
maximum market share."""
import matplotlib.pyplot as plt

brands = ["Samsung", "Apple", "OnePlus", "Xiaomi"]
share = [35, 30, 20, 15]

explode = [0.1, 0, 0, 0]

plt.pie(share, labels=brands, explode=explode, autopct='%1.1f%%')
plt.title("Market Share")
plt.show()

//Output: A pie chart will be displayed showing the market share of different smartphone brands, with Samsung highlighted as it has the maximum market share.