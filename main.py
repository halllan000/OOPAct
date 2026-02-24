# ============================================================
#  U3B1 — OOP Intro Activity: RPG Guild Manager
#  Principles of Computing | Unit 03 - OOP Foundations
# ============================================================
#  In this activity, you'll build an RPG Guild Management
#  system from scratch using classes, __init__, and self.
#
#  TOTAL: 15 points (7 tasks)
#
#  HOW TO TEST: Run your file after each task. Compare your
#  output to the expected output shown in the comments.
#  Your output should match EXACTLY.
# ============================================================


# ============================================================
# TASK 1: Create the Hero class (2 pts)
# ============================================================
# Define a class called Hero with an __init__ that takes:
#   Parameters: name, role, level, hp
#   Default attributes:
#     - xp = 0
#     - is_alive = True
#
# Then create these 4 heroes and print each one's info:
#   - "Aria",    "Mage",     5,  80
#   - "Kael",    "Warrior",  7,  150
#   - "Mira",    "Healer",   4,  90
#   - "Dax",     "Rogue",    6,  100
#
# Print format for each: "name (role) — Lv.level | HP: hp | XP: xp"

print("=" * 55)
print("TASK 1: Heroes")
print("=" * 55)

# YOUR CODE HERE
class Hero:
    def __init__(self, name, role, level, hp):
        self.name = name
        self.role = role
        self.level = level
        self.hp = hp
        self.xp = 0
        self.is_alive = True

aria = Hero("Aria", "Mage", 5, 80)
kael = Hero("Kael", "Warrior", 7, 150)
mira = Hero("Mira", "Healer", 4, 90)
dax = Hero("Dax", "Rogue", 6, 100)
print(f" {aria.name} {aria.role} Lv.{aria.level} | HP: {aria.hp} | XP: {aria.xp}")
print(f" {kael.name} {kael.role} Lv.{kael.level} | HP: {kael.hp} | XP: {kael.xp}")
print(f" {mira.name} {mira.role} Lv.{mira.level} | HP: {mira.hp} | XP: {mira.xp}")
print(f" {dax.name}  {dax.role}  Lv.{dax.level}  | HP: {dax.hp}  | XP: {dax.xp}")

# Expected Output:
# =======================================================
# TASK 1: Heroes
# =======================================================
# Aria (Mage) — Lv.5 | HP: 80 | XP: 0
# Kael (Warrior) — Lv.7 | HP: 150 | XP: 0
# Mira (Healer) — Lv.4 | HP: 90 | XP: 0
# Dax (Rogue) — Lv.6 | HP: 100 | XP: 0


# ============================================================
# TASK 2: Create the Weapon class (2 pts)
# ============================================================
# Define a class called Weapon with an __init__ that takes:
#   Parameters: name, damage, weapon_type
#   Default attributes:
#     - is_enchanted = False
#     - enchant_level = 0
#
# Then create these 4 weapons and print each one's info:
#   - "Flame Sword",    45, "Melee"
#   - "Frost Staff",    60, "Magic"
#   - "Shadow Dagger",  35, "Melee"
#   - "Thunder Bow",    50, "Ranged"
#
# Print format: "name (weapon_type) — damage DMG | Enchanted: is_enchanted"

print("\n" + "=" * 55)
print("TASK 2: Weapons")
print("=" * 55)

# YOUR CODE HERE
class Weapon:
    def __init__(self, name, damage, weapon_type):
        self.name = name
        self.damage = damage
        self.weapon_type = weapon_type
        self.is_enchanted = False
        self.enchant_level = 0


Flame_Sword = Weapon ("Flame Sword", 45, "Melee")
Frost_Staff = Weapon ("Frost Staff", 60, "Magic")
Shadow_Dagger = Weapon ("Shadow Dagger", 35, "Melee")
Thunder_Bow = Weapon ("Thunder Bow", 50, "Ranged")

print(f"{Flame_Sword.name} ({Flame_Sword.weapon_type}) {Flame_Sword.damage} - DMG | Enchanted: {Flame_Sword.is_enchanted}")
print(f"{Frost_Staff.name} ({Frost_Staff.weapon_type}) {Frost_Staff.damage} - DMG | Enchanted: {Frost_Staff.is_enchanted}")
print(f"{Shadow_Dagger.name} ({Shadow_Dagger.weapon_type}) {Shadow_Dagger.damage} - DMG | Enchanted: {Shadow_Dagger.is_enchanted}")
print(f"{Thunder_Bow.name} ({Thunder_Bow.weapon_type}) {Thunder_Bow.damage} - DMG | Enchanted: {Thunder_Bow.is_enchanted}")


# Expected Output:
# =======================================================
# TASK 2: Weapons
# =======================================================
# Flame Sword (Melee) — 45 DMG | Enchanted: False
# Frost Staff (Magic) — 60 DMG | Enchanted: False
# Shadow Dagger (Melee) — 35 DMG | Enchanted: False
# Thunder Bow (Ranged) — 50 DMG | Enchanted: False


# ============================================================
# TASK 3: Create the Potion class (2 pts)
# ============================================================
# Define a class called Potion with an __init__ that takes:
#   Parameters: name, effect, potency
#   Default attributes:
#     - quantity = 1
#
# Create these 3 potions:
#   - "Elixir of Life",   "heal",   50
#   - "Mana Surge",       "mana",   30
#   - "Berserk Brew",     "attack", 20
#
# After creating them, set the Elixir's quantity to 3
# and the Mana Surge's quantity to 5.
#
# Print format: "name (xquantity) — effect +potency"

print("\n" + "=" * 55)
print("TASK 3: Potions")
print("=" * 55)

# YOUR CODE HERE
class Potion:
    def __init__(self, name, effect, potency):
     self.name = name
     self.effect = effect
     self.potency = potency
     self.quantity = 1

Elixir_of_Life = Potion ("Elixir of Life", "heal", 50)
Mana_Surge = Potion ("Mana Surge", "mana", 30)
Berserk_Brew = Potion ("Berserk Brew", "attack", 20)

Elixir_of_Life.quantity = 3
Mana_Surge.quantity = 5


print(f"{Elixir_of_Life.name}, (x{Elixir_of_Life.quantity}) - {Elixir_of_Life.effect}, +{Elixir_of_Life.potency} ")
print(f"{Mana_Surge.name}, (x{Mana_Surge.quantity}), - {Mana_Surge.effect}, +{Mana_Surge.potency} ")
print(f"{Berserk_Brew.name}, (x{Berserk_Brew.quantity}), - {Berserk_Brew.effect}, +{Berserk_Brew.potency} ")

# Expected Output:
# =======================================================
# TASK 3: Potions
# =======================================================
# Elixir of Life (x3) — heal +50
# Mana Surge (x5) — mana +30
# Berserk Brew (x1) — attack +20


# ============================================================
# TASK 4: Party Roster — Objects in Lists (2 pts)
# ============================================================
# Using the 4 heroes you created in Task 1:
#
# a) Store all 4 heroes in a list called 'party'
#
# b) Loop through the party and print each hero
#    Format: "  [number] name — role (Lv.level)"
#    Number starts at 1
#
# c) Find and print the hero with the HIGHEST hp
#    Format: "Tank: name with hp HP"
#
# d) Calculate and print the total HP of the entire party
#    Format: "Total Party HP: total"

print("\n" + "=" * 55)
print("TASK 4: Party Roster")
print("=" * 55)

# YOUR CODE HERE

Party = [aria, kael, mira, dax]
for Party_member in Party:
    print(f"Party: {Party_member.name} {Party_member.role} (Lv.{Party_member.level}) | HP: {Party_member.hp}")
print()
hero_with_highest_hp = max(Party, key=lambda hero: hero.hp)
print(f"Tank: {hero_with_highest_hp.name} with {hero_with_highest_hp.hp} HP")
print()
total_hp = 0
for hero in Party:
    total_hp += hero.hp
print(f"Total Party HP: {total_hp}")