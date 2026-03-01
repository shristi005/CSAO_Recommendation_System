import random
import csv
from datetime import datetime, timedelta


CITIES = {
    "Bangalore": ["Whitefield", "Indiranagar", "Koramangala", "Yelahanka"],
    "Kolkata": ["Salt Lake", "New Town", "Garia", "Behala"],
    "Delhi": ["Dwarka", "Rohini", "Saket", "Laxmi Nagar"],
    "Mumbai": ["Andheri", "Bandra", "Powai", "Thane"],
    "Hyderabad": ["Gachibowli", "Madhapur", "Kukatpally"]
}


CUISINES = [
    "North Indian", "South Indian", "Bengali", "Punjabi",
    "Mughlai", "Chinese", "Indo-Chinese", "Italian",
    "Street Food", "Bakery", "Cafe", "Fast Food"
]

MEAL_TIME_BY_HOUR = {
    "breakfast": [6, 7, 8, 9],
    "lunch": [11, 12, 13, 14, 15],
    "evening_snack": [16, 17, 18],
    "dinner": [19, 20, 21, 22],
    "midnight_craving": [23, 0, 1, 2],
    "late_night": [3, 4, 5]
}


def random_user_segment():
    return random.choices(
        ["budget", "regular", "premium"],
        weights=[0.5, 0.3, 0.2]
    )[0]


def random_ordering_pattern():
    return random.choices(
        ["frequent", "occasional", "rare"],
        weights=[0.4, 0.4, 0.2]
    )[0]


def random_price_sensitivity():
    return random.choice(["low", "medium", "high"])


def generate_users(num_users=1000):
    users = []
    user_id = 1

    city_list = list(CITIES.keys())

    while user_id <= num_users:
        city = random.choice(city_list)
        zone = random.choice(CITIES[city])

        segment = random_user_segment()
        pattern = random_ordering_pattern()

        avg_order_value = {
            "budget": random.randint(150, 300),
            "regular": random.randint(300, 500),
            "premium": random.randint(500, 900)
        }[segment]

        users.append({
            "user_id": user_id,
            "city": city,
            "delivery_zone": zone,
            "user_segment": segment,
            "ordering_pattern": pattern,
            "price_sensitivity": random_price_sensitivity(),
            "preferred_cuisines": ",".join(random.sample(CUISINES, 2)),
            "preferred_restaurant_ids": "",
            "avg_order_value": avg_order_value,
            "orders_per_month": random.randint(1, 15),
            "last_order_days_ago": random.randint(0, 30)
        })

        user_id += 1

    return users


def write_users_csv(users):
    with open("food_reco_dataset/data/users.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=users[0].keys())
        writer.writeheader()
        writer.writerows(users)


RESTAURANT_NAME_PREFIX = [
    "Spice", "Royal", "Annapurna", "Taste of", "Kitchen",
    "Flavours of", "Urban", "Classic", "House of"
]

RESTAURANT_NAME_SUFFIX = [
    "Junction", "Bistro", "Kitchen", "Dhaba", "Cafe",
    "Express", "Corner", "House"
]


def generate_restaurants(num_restaurants=200):
    restaurants = []
    restaurant_id = 1
    city_list = list(CITIES.keys())

    menu_profiles = [
        {"has_side": 1, "has_dessert": 1, "has_drink": 1},  # full-service
        {"has_side": 0, "has_dessert": 0, "has_drink": 0},  # main-only
        {"has_side": 1, "has_dessert": 0, "has_drink": 0},  # main + side
        {"has_side": 0, "has_dessert": 1, "has_drink": 1},  # cafe
        {"has_side": 0, "has_dessert": 1, "has_drink": 0},  # sweet shop
    ]

    while restaurant_id <= num_restaurants:
        city = random.choice(city_list)
        zone = random.choice(CITIES[city])
        profile = random.choice(menu_profiles)

        restaurants.append({
            "restaurant_id": restaurant_id,
            "restaurant_name": f"{random.choice(RESTAURANT_NAME_PREFIX)} {random.choice(RESTAURANT_NAME_SUFFIX)}",
            "city": city,
            "delivery_zone": zone,
            "primary_cuisine": random.choice(CUISINES),
            "price_range": random.choice(["low", "medium", "high"]),
            "veg_only_flag": random.choice([0, 1]),
            "is_chain": random.choice([0, 1]),
            "avg_rating": round(random.uniform(3.5, 4.6), 1),
            "total_orders": random.randint(500, 25000),
            "has_side": profile["has_side"],
            "has_dessert": profile["has_dessert"],
            "has_drink": profile["has_drink"]
        })

        restaurant_id += 1

    return restaurants


def write_restaurants_csv(restaurants):
    with open("food_reco_dataset/data/restaurants.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=restaurants[0].keys())
        writer.writeheader()
        writer.writerows(restaurants)


MAIN_ITEMS = [
    "Chicken Biryani", "Paneer Butter Masala", "Veg Thali",
    "Masala Dosa", "Fried Rice", "Butter Chicken",
    "Veg Burger", "Chicken Roll"
]

SIDE_ITEMS = [
    "Salan", "Raita", "French Fries",
    "Paneer Tikka", "Veg Pakora"
]

DESSERTS = [
    "Gulab Jamun", "Brownie", "Ice Cream", "Rasgulla"
]

DRINKS = [
    "Coke", "Pepsi", "Lassi", "Cold Coffee", "Lemonade"
]


def generate_menu_items(restaurants):
    menu_items = []
    item_id = 1

    for r in restaurants:
        # MAIN ITEMS (EVERY restaurant has mains)
        for _ in range(random.randint(4, 6)):
            menu_items.append({
                "item_id": item_id,
                "restaurant_id": r["restaurant_id"],
                "item_name": random.choice(MAIN_ITEMS),
                "item_category": "main",
                "cuisine_type": r["primary_cuisine"],
                "veg_nonveg_flag": random.choice(["veg", "non-veg"]),
                "price": random.randint(180, 350),
                "item_popularity_score": random.randint(3000, 12000),
                "addon_candidate_flag": 0
            })
            item_id += 1

        # SIDE ITEMS (ONLY IF RESTAURANT SUPPORTS IT)
        if r["has_side"]:
            for _ in range(random.randint(2, 4)):
                menu_items.append({
                    "item_id": item_id,
                    "restaurant_id": r["restaurant_id"],
                    "item_name": random.choice(SIDE_ITEMS),
                    "item_category": "side",
                    "cuisine_type": r["primary_cuisine"],
                    "veg_nonveg_flag": "veg",
                    "price": random.randint(40, 120),
                    "item_popularity_score": random.randint(2000, 9000),
                    "addon_candidate_flag": 1
                })
                item_id += 1

        # DESSERTS
        if r["has_dessert"]:
            for _ in range(random.randint(1, 3)):
                menu_items.append({
                    "item_id": item_id,
                    "restaurant_id": r["restaurant_id"],
                    "item_name": random.choice(DESSERTS),
                    "item_category": "dessert",
                    "cuisine_type": "Dessert",
                    "veg_nonveg_flag": "veg",
                    "price": random.randint(60, 150),
                    "item_popularity_score": random.randint(1500, 8000),
                    "addon_candidate_flag": 1
                })
                item_id += 1

        # DRINKS
        if r["has_drink"]:
            for _ in range(random.randint(1, 3)):
                menu_items.append({
                    "item_id": item_id,
                    "restaurant_id": r["restaurant_id"],
                    "item_name": random.choice(DRINKS),
                    "item_category": "drink",
                    "cuisine_type": "Beverage",
                    "veg_nonveg_flag": "veg",
                    "price": random.randint(40, 120),
                    "item_popularity_score": random.randint(3000, 14000),
                    "addon_candidate_flag": 1
                })
                item_id += 1

    return menu_items


def write_menu_items_csv(menu_items):
    with open("food_reco_dataset/data/menu_items.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=menu_items[0].keys())
        writer.writeheader()
        writer.writerows(menu_items)


def random_hour_and_meal():
    hour = random.randint(0, 23)
    for meal, hours in MEAL_TIME_BY_HOUR.items():
        if hour in hours:
            return hour, meal
    return hour, "dinner"


def group_menu_by_restaurant(menu_items):
    menu_map = {}
    for item in menu_items:
        rid = item["restaurant_id"]
        menu_map.setdefault(rid, []).append(item)
    return menu_map


def orders_for_user(ordering_pattern):
    if ordering_pattern == "frequent":
        return random.randint(20, 40)
    if ordering_pattern == "occasional":
        return random.randint(8, 15)
    return random.randint(1, 3)


def generate_orders(users, restaurants, menu_items):
    orders = []
    order_items = []

    menu_by_restaurant = group_menu_by_restaurant(menu_items)

    order_id = 1
    start_date = datetime.now() - timedelta(days=90)

    for user in users:
        num_orders = orders_for_user(user["ordering_pattern"])

        for _ in range(num_orders):
            restaurant = random.choice(restaurants)
            menu = menu_by_restaurant.get(restaurant["restaurant_id"], [])

            if not menu:
                continue

            hour, meal_time = random_hour_and_meal()
            order_time = start_date + timedelta(
                days=random.randint(0, 89),
                hours=hour
            )

            # 🛒 CART = item_id → {item, quantity}
            cart = {}

            # 1️⃣ MAIN ITEM (MANDATORY)
            mains = [i for i in menu if i["item_category"] == "main"]
            if not mains:
                continue

            main_item = random.choice(mains)
            cart[main_item["item_id"]] = {
                "item": main_item,
                "quantity": random.choices([1, 2], weights=[0.8, 0.2])[0]
            }

            # 2️⃣ ADD-ONS (PROBABILISTIC)
            addon_probs = {
                "side": 0.4,
                "dessert": 0.3,
                "drink": 0.5
            }

            for category, prob in addon_probs.items():
                candidates = [
                    i for i in menu if i["item_category"] == category]
                if candidates and random.random() < prob:
                    addon = random.choice(candidates)
                    cart[addon["item_id"]] = {
                        "item": addon,
                        "quantity": random.choices([1, 2, 3], weights=[0.7, 0.2, 0.1])[0]
                    }

            # 💰 CART AGGREGATES
            total_value = sum(
                v["item"]["price"] * v["quantity"]
                for v in cart.values()
            )

            orders.append({
                "order_id": order_id,
                "user_id": user["user_id"],
                "restaurant_id": restaurant["restaurant_id"],
                "order_timestamp": order_time.strftime("%Y-%m-%d %H:%M:%S"),
                "hour_of_day": hour,
                "day_of_week": order_time.weekday(),
                "meal_time": meal_time,
                "city": user["city"],
                "delivery_zone": user["delivery_zone"],
                "total_cart_value": total_value,
                "item_count": sum(v["quantity"] for v in cart.values())
            })

            for v in cart.values():
                order_items.append({
                    "order_id": order_id,
                    "item_id": v["item"]["item_id"],
                    "quantity": v["quantity"],
                    "price_at_order": v["item"]["price"],
                    "item_category": v["item"]["item_category"]
                })

            order_id += 1

    return orders, order_items


def write_orders_csv(orders):
    with open("food_reco_dataset/data/orders.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=orders[0].keys())
        writer.writeheader()
        writer.writerows(orders)


def write_order_items_csv(order_items):
    with open("food_reco_dataset/data/order_items.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=order_items[0].keys())
        writer.writeheader()
        writer.writerows(order_items)


def generate_sessions(users):
    sessions = []
    session_id = 1

    for user in users:
        num_sessions = random.randint(5, 30)

        for _ in range(num_sessions):
            shown = random.randint(1, 5)
            clicked = random.randint(0, shown)

            sessions.append({
                "session_id": session_id,
                "user_id": user["user_id"],
                "session_start": (
                    datetime.now() - timedelta(days=random.randint(0, 30))
                ).strftime("%Y-%m-%d %H:%M:%S"),
                "session_duration": random.randint(60, 1200),
                "items_viewed": random.randint(5, 25),
                "recommendations_shown": shown,
                "recommendations_clicked": clicked
            })

            session_id += 1

    return sessions


def write_sessions_csv(sessions):
    with open("food_reco_dataset/data/sessions.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=sessions[0].keys())
        writer.writeheader()
        writer.writerows(sessions)


def generate_user_history_summary(users, orders, order_items, menu_items):
    item_map = {i["item_id"]: i for i in menu_items}
    summary = {}

    for user in users:
        summary[user["user_id"]] = {
            "user_id": user["user_id"],
            "total_orders": 0,
            "avg_order_value": 0,
            "most_ordered_cuisine": None,
            "most_ordered_item_category": None,
            "addon_acceptance_rate": 0,
            "last_order_days_ago": user["last_order_days_ago"]
        }

    user_orders = {}
    for o in orders:
        user_orders.setdefault(o["user_id"], []).append(o)

    user_items = {}
    for oi in order_items:
        user_items.setdefault(oi["order_id"], []).append(oi)

    for user_id, u_orders in user_orders.items():
        summary[user_id]["total_orders"] = len(u_orders)
        summary[user_id]["avg_order_value"] = round(
            sum(o["total_cart_value"] for o in u_orders) / len(u_orders), 2
        )

        cuisine_count = {}
        category_count = {}
        addon_count = 0
        total_items = 0

        for o in u_orders:
            for oi in user_items.get(o["order_id"], []):
                item = item_map[oi["item_id"]]
                cuisine_count[item["cuisine_type"]] = cuisine_count.get(
                    item["cuisine_type"], 0) + oi["quantity"]
                category_count[oi["item_category"]] = category_count.get(
                    oi["item_category"], 0) + oi["quantity"]
                total_items += oi["quantity"]
                if item["addon_candidate_flag"]:
                    addon_count += oi["quantity"]

        summary[user_id]["most_ordered_cuisine"] = max(
            cuisine_count, key=cuisine_count.get)
        summary[user_id]["most_ordered_item_category"] = max(
            category_count, key=category_count.get)
        summary[user_id]["addon_acceptance_rate"] = round(
            addon_count / total_items, 2) if total_items else 0

    return list(summary.values())


def write_user_history_summary_csv(summary):
    with open("food_reco_dataset/data/user_history_summary.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=summary[0].keys())
        writer.writeheader()
        writer.writerows(summary)


def generate_cohort_statistics(users, orders, order_items):
    cohort_map = {}

    for o in orders:
        user = next(u for u in users if u["user_id"] == o["user_id"])
        key = (user["user_segment"], o["city"], o["meal_time"])
        cohort_map.setdefault(key, {"cart_values": [], "addon_items": []})
        cohort_map[key]["cart_values"].append(o["total_cart_value"])

    for oi in order_items:
        if oi["item_category"] in ["side", "dessert", "drink"]:
            order = next(o for o in orders if o["order_id"] == oi["order_id"])
            user = next(u for u in users if u["user_id"] == order["user_id"])
            key = (user["user_segment"], order["city"], order["meal_time"])
            cohort_map[key]["addon_items"].append(oi["item_id"])

    cohort_stats = []
    for (segment, city, meal), data in cohort_map.items():
        if not data["cart_values"]:
            continue

        top_addons = list(set(data["addon_items"]))[:3]

        cohort_stats.append({
            "user_segment": segment,
            "city": city,
            "meal_time": meal,
            "top_addon_item_1": top_addons[0] if len(top_addons) > 0 else None,
            "top_addon_item_2": top_addons[1] if len(top_addons) > 1 else None,
            "top_addon_item_3": top_addons[2] if len(top_addons) > 2 else None,
            "avg_cart_value": round(sum(data["cart_values"]) / len(data["cart_values"]), 2),
            "addon_acceptance_rate": round(len(data["addon_items"]) / max(1, len(data["cart_values"])), 2)
        })

    return cohort_stats


def write_cohort_statistics_csv(stats):
    with open("food_reco_dataset/data/cohort_statistics.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=stats[0].keys())
        writer.writeheader()
        writer.writerows(stats)


if __name__ == "__main__":
    # USERS
    users = generate_users()
    write_users_csv(users)

    # RESTAURANTS
    restaurants = generate_restaurants()
    write_restaurants_csv(restaurants)

    # MENU ITEMS
    menu_items = generate_menu_items(restaurants)
    write_menu_items_csv(menu_items)

    # ORDERS
    orders, order_items = generate_orders(users, restaurants, menu_items)
    write_orders_csv(orders)
    write_order_items_csv(order_items)

    # SESSIONS
    sessions = generate_sessions(users)
    write_sessions_csv(sessions)

    # USER HISTORY SUMMARY
    user_summary = generate_user_history_summary(
        users, orders, order_items, menu_items
    )
    write_user_history_summary_csv(user_summary)

    # COHORT STATISTICS
    cohort_stats = generate_cohort_statistics(users, orders, order_items)
    write_cohort_statistics_csv(cohort_stats)

    print("Users:", len(users))
    print("Restaurants:", len(restaurants))
    print("Menu items:", len(menu_items))
    print("Orders:", len(orders))
    print("Order items:", len(order_items))
    print("Sessions:", len(sessions))
    print("User history summaries:", len(user_summary))
    print("Cohort statistics:", len(cohort_stats))
