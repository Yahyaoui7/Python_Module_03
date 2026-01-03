data = {
    "players": {
        "alice": {
            "items": {
                "pixel_sword": 1,
                "code_bow": 1,
                "health_byte": 1,
                "quantum_ring": 3,
            },
            "total_value": 1875,
            "item_count": 6,
        },
        "bob": {
            "items": {"code_bow": 3, "pixel_sword": 2},
            "total_value": 900,
            "item_count": 5,
        },
        "charlie": {
            "items": {"pixel_sword": 1, "code_bow": 1},
            "total_value": 350,
            "item_count": 2,
        },
        "diana": {
            "items": {
                "code_bow": 3,
                "pixel_sword": 3,
                "health_byte": 3,
                "data_crystal": 3,
            },
            "total_value": 4125,
            "item_count": 12,
        },
    },
    "catalog": {
        "pixel_sword": {"type": "weapon", "value": 150, "rarity": "common"},
        "quantum_ring": {"type": "accessory", "value": 500, "rarity": "rare"},
        "health_byte": {"type": "consumable", "value": 25, "rarity": "common"},
        "data_crystal": {
            "type": "material",
            "value": 1000,
            "rarity": "legendary"
            },
        "code_bow": {"type": "weapon", "value": 200, "rarity": "uncommon"},
    },
}


def display(player_name):
    print("=== Player Inventory System ===\n")
    print(f"=== {player_name.capitalize()}'s Inventory ===")

    players = data["players"]
    catalog = data["catalog"]

    items = players[player_name]["items"]
    for item_name in items.keys():
        item_type = catalog[item_name]["type"]
        item_rarity = catalog[item_name]["rarity"]
        qty = items[item_name]
        value = catalog[item_name]["value"]
        line_value = value * qty

        print(
            f"{item_name} ({item_type}, {item_rarity}) "
            f"{qty}x @ {value} gold each = {line_value} gold"
        )

    print()
    total_value = players[player_name]["total_value"]
    item_count = players[player_name]["item_count"]
    print(f"Inventory value: {total_value} gold")
    print(f"Item count: {item_count} items")

    categories = {}
    for item_name, qty in items.items():
        item_type = catalog[item_name]["type"]
        categories[item_type] = categories.get(item_type, 0) + qty

    print("Categories:", end=" ")
    first = True
    for cat, qty in categories.items():
        if not first:
            print(", ", end="")
        print(f"{cat}({qty})", end="")
        first = False
    print()


def transaction(sender, receiver, item_name, qty):
    print(f"=== Transaction: {sender} gives {receiver} {qty} {item_name} ===")

    players = data["players"]
    catalog = data["catalog"]

    sender_items = players[sender]["items"]
    receiver_items = players[receiver]["items"]

    sender_have = sender_items.get(item_name, 0)
    if sender_have < qty:
        print("Transaction failed: not enough items!")
        return

    sender_items[item_name] = sender_have - qty
    receiver_items[item_name] = receiver_items.get(item_name, 0) + qty

    if sender_items[item_name] == 0:
        del sender_items[item_name]

    players[sender]["item_count"] -= qty
    players[receiver]["item_count"] += qty

    item_value = catalog[item_name]["value"]
    players[sender]["total_value"] -= qty * item_value
    players[receiver]["total_value"] += qty * item_value

    print("Transaction successful!\n")
    print("=== Updated Inventories ===")
    print(f"{sender} {item_name}:", end=" ")
    print(f"{players[sender]['items'].get(item_name, 0)}")
    print(f"{receiver} {item_name}:", end=" ")
    print(f"{players[receiver]['items'].get(item_name, 0)}")


def inventory_analytics():
    print("=== Inventory Analytics ===")

    players = data["players"]
    catalog = data["catalog"]

    max_gold = -1
    name_max = ""

    max_items = -1
    name_items = ""

    for name, player_data in players.items():
        if player_data["total_value"] > max_gold:
            max_gold = player_data["total_value"]
            name_max = name
        if player_data["item_count"] > max_items:
            max_items = player_data["item_count"]
            name_items = name

    rarest = []
    for item_name, info in catalog.items():
        if info["rarity"] in ("rare", "legendary"):
            rarest.append(item_name)

    print(f"Most valuable player: {name_max.capitalize()} ({max_gold} gold)")
    print(f"Most items: {name_items.capitalize()} ({max_items} items)")
    print("Rarest items:", ", ".join(rarest))


def find_players_with_item(item_name):
    players = data["players"]
    result = []

    for name, player_data in players.items():
        if item_name in player_data["items"]:
            result.append(name)

    return result


display("alice")
print()
transaction("alice", "bob", "quantum_ring", 2)
print()
inventory_analytics()
find_players_with_item("pixel_sword")
