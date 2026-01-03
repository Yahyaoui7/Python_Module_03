dic = {
    "alice": [
        "first_blood",
        "pixel_perfect",
        "speed_runner",
        "first_blood",
        "first_blood",
    ],
    "bob": [
        "level_master",
        "boss_hunter",
        "boss_slayer",
        "treasure_seeker",
        "level_master",
        "level_master",
        "first_blood",
    ],
    "charlie": [
        "treasure_seeker",
        "boss_hunter",
        "combo_king",
        "first_blood",
        "boss_hunter",
        "first_blood",
        "boss_hunter",
        "first_blood",
    ],
    "diana": [
        "first_blood",
        "combo_king",
        "level_master",
        "treasure_seeker",
        "speed_runner",
        "combo_king",
        "combo_king",
        "level_master",
    ],
    "eve": [
        "level_master",
        "treasure_seeker",
        "first_blood",
        "treasure_seeker",
        "first_blood",
        "treasure_seeker",
    ],
    "frank": [
        "explorer",
        "boss_hunter",
        "first_blood",
        "explorer",
        "first_blood",
        "boss_hunter",
    ],
}


print("=== Achievement Tracker System ===")


for name, value in dic.items():
    dic[name] = set(value)
for name, achievements in dic.items():
    print(f"Player {name} unique achievements: {achievements}")


print("\n=== Achievement Analytics ===")
all_achievements = set()
for achievements in dic.values():
    all_achievements = all_achievements.union(achievements)

print(f"All unique achievements: {all_achievements}")
print(f"Total unique achievements: {len(all_achievements)}\n")

common_achievements = set.intersection(*dic.values())

achievement_count = {}

for achievements in dic.values():
    for ach in achievements:
        if ach in achievement_count:
            achievement_count[ach] = achievement_count[ach] + 1
        else:
            achievement_count[ach] = 1
rare_achievements = set()

for ach, count in achievement_count.items():
    if count == 1:
        rare_achievements.add(ach)


print(f"Common to all players: {common_achievements}")
print(f"Rare achievements (1 player): {rare_achievements}\n")


alice = dic["alice"]
bob = dic["bob"]
alice_vs_bob = alice.intersection(bob)
print(f"Alice vs Bob common: {alice_vs_bob}")


others = set()
for name, achievements in dic.items():
    if name != "alice":
        others = others.union(achievements)

alice_unique = alice.difference(others)
print(f"Alice unique: {alice_unique}")

other = set()
for name, achievements in dic.items():
    if name != "bob":
        other = other.union(achievements)

bob_unique = bob.difference(other)
print(f"Bob unique: {bob_unique}")
