import pandas as pd
import numpy as np

# Load precomputed data
users = pd.read_csv("food_reco_dataset/data/users.csv")
menu_items = pd.read_csv("food_reco_dataset/data/menu_items.csv")
user_summary = pd.read_csv("food_reco_dataset/data/user_history_summary.csv")
cohorts = pd.read_csv("food_reco_dataset/data/cohort_statistics.csv")
restaurants = pd.read_csv("food_reco_dataset/data/restaurants.csv")


def extract_cart_features(cart_items):
    categories = set(cart_items["item_category"])
    return {
        "missing_side": "side" not in categories,
        "missing_dessert": "dessert" not in categories,
        "missing_drink": "drink" not in categories,
        "cart_value": cart_items["price"].sum()
    }


def recommend_addons(
    user_id,
    cart_item_ids,
    restaurant_id,
    meal_time,
    city,
    top_k=8
):
    # -----------------------------
    # 1. Fetch user features
    # -----------------------------
    user_feat = user_summary[user_summary.user_id == user_id].iloc[0]

    # -----------------------------
    # 2. Current cart context
    # -----------------------------
    cart_items = menu_items[menu_items.item_id.isin(cart_item_ids)]
    cart_features = extract_cart_features(cart_items)

    # -----------------------------
    # 3. Candidate generation
    # -----------------------------
    candidates = menu_items[
        (menu_items.restaurant_id == restaurant_id) &
        (menu_items.addon_candidate_flag == 1) &
        (~menu_items.item_id.isin(cart_item_ids))
    ].copy()

    # Fallback: cohort-based if empty
    if candidates.empty:
        cohort = cohorts[
            (cohorts.city == city) &
            (cohorts.meal_time == meal_time)
        ]
        popular_ids = cohort[
            ["top_addon_item_1", "top_addon_item_2", "top_addon_item_3"]
        ].values.flatten()
        candidates = menu_items[menu_items.item_id.isin(popular_ids)].copy()

    if candidates.empty:
        return []

    # -----------------------------
    # 4. Scoring (RULE-BASED MODEL)
    # -----------------------------
    scores = []

    for _, item in candidates.iterrows():
        score = 0.0

        # Popularity (offline feature)
        score += 0.4 * (item.item_popularity_score / 14000)

        # Cart completion logic
        if item.item_category == "dessert" and cart_features["missing_dessert"]:
            score += 0.2
        if item.item_category == "drink" and cart_features["missing_drink"]:
            score += 0.2
        if item.item_category == "side" and cart_features["missing_side"]:
            score += 0.2

        # User add-on behavior
        score += 0.2 * user_feat.addon_acceptance_rate

        scores.append(score)

    candidates["score"] = scores

    # -----------------------------
    # 5. Ranking & Output
    # -----------------------------
    candidates = (
        candidates
        .sort_values("score", ascending=False)
        .drop_duplicates(subset=["item_name"])  # <-- ADD THIS
        .head(top_k)
    )

    # Normalize scores to 0–1
    candidates["score"] = (
        candidates["score"] / candidates["score"].max()
    ).round(3)

    return candidates[
        ["item_id", "item_name", "item_category", "score"]
    ].to_dict(orient="records")


example = recommend_addons(
    user_id=42,
    cart_item_ids=[101, 203],   # main item(s)
    restaurant_id=12,
    meal_time="dinner",
    city="Bangalore",
    top_k=8
)

for rec in example:
    print(rec)
