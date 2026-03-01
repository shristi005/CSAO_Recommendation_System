import pandas as pd
import numpy as np
from math import log2

from recommender import recommend_addons  # import your function

orders = pd.read_csv("food_reco_dataset/data/orders.csv")
order_items = pd.read_csv("food_reco_dataset/data/order_items.csv")
menu_items = pd.read_csv("food_reco_dataset/data/menu_items.csv")

orders["order_timestamp"] = pd.to_datetime(orders["order_timestamp"])

orders = orders.sort_values("order_timestamp")

split_idx = int(len(orders) * 0.7)
test_orders = orders.iloc[split_idx:]


def precision_at_k(recommended, actual, k):
    if not recommended:
        return 0.0
    rec_k = recommended[:k]
    return len(set(rec_k) & set(actual)) / k


def recall_at_k(recommended, actual, k):
    if not actual:
        return 0.0
    rec_k = recommended[:k]
    return len(set(rec_k) & set(actual)) / len(actual)


def ndcg_at_k(recommended, actual, k):
    dcg = 0.0
    for i, item in enumerate(recommended[:k]):
        if item in actual:
            dcg += 1 / log2(i + 2)
    idcg = sum(1 / log2(i + 2) for i in range(min(len(actual), k)))
    return dcg / idcg if idcg > 0 else 0.0


K = 8
precisions, recalls, ndcgs = [], [], []

for _, order in test_orders.iterrows():
    order_id = order["order_id"]

    items = order_items[order_items.order_id == order_id]
    addon_items = items[items.item_category.isin(["side", "dessert", "drink"])]

    # Skip if no add-ons in ground truth
    if addon_items.empty:
        continue

    # Simulate cart BEFORE add-ons
    cart_items = items[~items.item_category.isin(["side", "dessert", "drink"])]
    if cart_items.empty:
        continue

    actual_addons = addon_items.item_id.tolist()

    recommended = recommend_addons(
        user_id=order["user_id"],
        cart_item_ids=cart_items.item_id.tolist(),
        restaurant_id=order["restaurant_id"],
        meal_time=order["meal_time"],
        city=order["city"],
        top_k=K
    )

    recommended_ids = [r["item_id"] for r in recommended]

    precisions.append(precision_at_k(recommended_ids, actual_addons, K))
    recalls.append(recall_at_k(recommended_ids, actual_addons, K))
    ndcgs.append(ndcg_at_k(recommended_ids, actual_addons, K))

print("Offline Evaluation Results")
print(f"Precision@{K}: {np.mean(precisions):.3f}")
print(f"Recall@{K}: {np.mean(recalls):.3f}")
print(f"NDCG@{K}: {np.mean(ndcgs):.3f}")
