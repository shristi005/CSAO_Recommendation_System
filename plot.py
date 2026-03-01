import pandas as pd
import matplotlib.pyplot as plt

orders = pd.read_csv("food_reco_dataset/data/orders.csv")
order_items = pd.read_csv("food_reco_dataset/data/order_items.csv")
users = pd.read_csv("food_reco_dataset/data/users.csv")

orders_by_meal = orders["meal_time"].value_counts()

plt.figure()
orders_by_meal.plot(kind="bar")
plt.title("Orders by Meal Time")
plt.xlabel("Meal Time")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()

plt.figure()
orders["item_count"].plot(kind="hist", bins=10)
plt.title("Cart Size Distribution")
plt.xlabel("Items per Cart")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


addon_items = order_items[
    order_items.item_category.isin(["side", "dessert", "drink"])
]

addon_counts = (
    addon_items
    .merge(orders[["order_id", "user_id"]], on="order_id")
    .merge(users[["user_id", "user_segment"]], on="user_id")
    .groupby("user_segment")
    .size()
)

total_items = (
    order_items
    .merge(orders[["order_id", "user_id"]], on="order_id")
    .merge(users[["user_id", "user_segment"]], on="user_id")
    .groupby("user_segment")
    .size()
)

addon_rate = (addon_counts / total_items).fillna(0)

plt.figure()
addon_rate.plot(kind="bar")
plt.title("Add-on Acceptance Rate by User Segment")
plt.xlabel("User Segment")
plt.ylabel("Acceptance Rate")
plt.tight_layout()
plt.show()


addon_items["item_category"].value_counts().plot(kind="bar")
plt.title("Add-on Category Distribution")
plt.xlabel("Add-on Category")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

orders["city"].value_counts().plot(kind="bar")
plt.title("Orders by City")
plt.xlabel("City")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()
