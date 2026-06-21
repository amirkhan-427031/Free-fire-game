import random

player_hp = 100
enemy_hp = 100

print("🔥 FREE FIRE MINI BATTLE GAME STARTED 🔥")
print("You vs Enemy\n")

while player_hp > 0 and enemy_hp > 0:

    print("\nYour HP:", player_hp)
    print("Enemy HP:", enemy_hp)

    print("\nChoose action:")
    print("1. Shoot 🎯")
    print("2. Heal ❤️")

    choice = input("Enter 1 or 2: ")

    if choice == "1":
        damage = random.randint(10, 30)
        enemy_hp -= damage
        print("💥 You hit enemy for", damage, "damage!")

    elif choice == "2":
        heal = random.randint(10, 20)
        player_hp += heal
        if player_hp > 100:
            player_hp = 100
        print("❤️ You healed", heal, "HP!")

    else:
        print("❌ Invalid move!")

    # Enemy turn
    if enemy_hp > 0:
        enemy_damage = random.randint(5, 25)
        player_hp -= enemy_damage
        print("💀 Enemy hit you for", enemy_damage)

# Result
print("\n🏁 GAME OVER")

if player_hp > 0:
    print("🎉 YOU WIN!")
else:
    print("💀 YOU LOSE!")
    import random

player_hp = 100
enemy_hp = 100

guns = {
    "1": {"name": "Pistol 🔫", "min": 5, "max": 15},
    "2": {"name": "AK47 🔥", "min": 10, "max": 25},
    "3": {"name": "AWM 🎯", "min": 20, "max": 40}
}

print("🔥 FREE FIRE GUN BATTLE GAME 🔥")
print("\nChoose your gun:")
print("1. Pistol 🔫 (Low damage)")
print("2. AK47 🔥 (Medium damage)")
print("3. AWM 🎯 (High damage)\n")

choice = input("Select gun (1/2/3): ")

if choice in guns:
    gun = guns[choice]
    print("\nYou selected:", gun["name"])
else:
    print("Invalid choice! Default Pistol selected.")
    gun = guns["1"]

while player_hp > 0 and enemy_hp > 0:

    print("\n======================")
    print("Your HP:", player_hp)
    print("Enemy HP:", enemy_hp)

    print("\n1. Shoot 🎯")
    print("2. Heal ❤️")

    action = input("Enter action: ")

    if action == "1":
        damage = random.randint(gun["min"], gun["max"])
        enemy_hp -= damage
        print("💥 You used", gun["name"], "and dealt", damage, "damage!")

    elif action == "2":
        heal = random.randint(10, 20)
        player_hp += heal
        if player_hp > 100:
            player_hp = 100
        print("❤️ You healed", heal, "HP!")

    else:
        print("❌ Invalid move!")

    # Enemy attack
    if enemy_hp > 0:
        enemy_damage = random.randint(5, 25)
        player_hp -= enemy_damage
        print("💀 Enemy hit you for", enemy_damage)

# Result
print("\n🏁 GAME OVER")

if player_hp > 0:
    print("🎉 YOU WIN!")
else:
    print("💀 YOU LOSE!")
    import random

player_hp = 100
enemy_hp = 100

guns = {
    "1": {"name": "Pistol 🔫", "min": 5, "max": 15},
    "2": {"name": "AK47 🔥", "min": 10, "max": 25},
    "3": {"name": "AWM 🎯", "min": 20, "max": 40}
}

print("🔥 FREE FIRE HEADSHOT BATTLE GAME 🔥")

print("\nChoose your gun:")
print("1. Pistol 🔫")
print("2. AK47 🔥")
print("3. AWM 🎯")

choice = input("Select gun (1/2/3): ")

if choice in guns:
    gun = guns[choice]
else:
    gun = guns["1"]
    print("Invalid choice! Default Pistol selected.")

print("\n💥 Battle Started!\n")

while player_hp > 0 and enemy_hp > 0:

    print("Your HP:", player_hp)
    print("Enemy HP:", enemy_hp)

    print("\n1. Shoot 🎯")
    print("2. Heal ❤️")

    action = input("Enter action: ")

    if action == "1":
        damage = random.randint(gun["min"], gun["max"])

        # 🎯 Headshot chance (30%)
        headshot = random.randint(1, 100)

        if headshot <= 30:
            damage *= 2
            print("💀 HEADSHOT! CRITICAL DAMAGE!")

        enemy_hp -= damage
        print("💥 You dealt", damage, "damage using", gun["name"])

    elif action == "2":
        heal = random.randint(10, 20)
        player_hp += heal
        if player_hp > 100:
            player_hp = 100
        print("❤️ You healed", heal, "HP!")

    else:
        print("❌ Invalid move!")

    # Enemy attack
    if enemy_hp > 0:
        enemy_damage = random.randint(5, 25)
        player_hp -= enemy_damage
        print("💀 Enemy hit you for", enemy_damage)

print("\n🏁 GAME OVER")

if player_hp > 0:
    print("🎉 YOU WIN!")
else:
    print("💀 YOU LOSE!")
    import random

player_hp = 100
enemy_hp = 100

guns = {
    "1": {"name": "Pistol 🔫", "min": 5, "max": 15},
    "2": {"name": "AK47 🔥", "min": 10, "max": 25},
    "3": {"name": "AWM 🎯", "min": 20, "max": 40}
}

safe_zone = 100  # full map safety level

print("🔥 FREE FIRE SAFE ZONE BATTLE GAME 🔥")

print("\nChoose your gun:")
print("1. Pistol 🔫")
print("2. AK47 🔥")
print("3. AWM 🎯")

choice = input("Select gun (1/2/3): ")

if choice in guns:
    gun = guns[choice]
else:
    gun = guns["1"]
    print("Invalid choice! Default Pistol selected.")

print("\n💥 Battle Started!\n")

round_num = 1

while player_hp > 0 and enemy_hp > 0:

    print("\n======================")
    print("Round:", round_num)
    print("Your HP:", player_hp)
    print("Enemy HP:", enemy_hp)
    print("Safe Zone:", safe_zone)

    print("\n1. Shoot 🎯")
    print("2. Heal ❤️")

    action = input("Enter action: ")

    if action == "1":
        damage = random.randint(gun["min"], gun["max"])

        # 🎯 Headshot chance (30%)
        if random.randint(1, 100) <= 30:
            damage *= 2
            print("💀 HEADSHOT!")

        enemy_hp -= damage
        print("💥 You dealt", damage, "damage")

    elif action == "2":
        heal = random.randint(10, 20)
        player_hp += heal
        if player_hp > 100:
            player_hp = 100
        print("❤️ You healed", heal)

    else:
        print("❌ Invalid move!")

    # Enemy attack
    if enemy_hp > 0:
        enemy_damage = random.randint(5, 25)
        player_hp -= enemy_damage
        print("💀 Enemy hit you for", enemy_damage)

    # 🗺️ Safe zone shrink system
    shrink = random.randint(5, 15)
    safe_zone -= shrink
    print("🌪️ Safe zone shrinking by", shrink)

    # ⚠️ Danger damage if zone is very small
    if safe_zone < 30:
        zone_damage = random.randint(5, 15)
        player_hp -= zone_damage
        print("⚠️ You are in danger zone! Took", zone_damage, "damage")

    round_num += 1

print("\n🏁 GAME OVER")

if player_hp > 0:
    print("🎉 YOU WIN!")
else:
    print("💀 YOU LOSE!")
    import random

player_hp = 100
enemy_hp = 100

armor = {
    "helmet": 0,   # reduces headshot damage
    "vest": 0      # reduces normal damage
}

guns = {
    "1": {"name": "Pistol 🔫", "min": 5, "max": 15},
    "2": {"name": "AK47 🔥", "min": 10, "max": 25},
    "3": {"name": "AWM 🎯", "min": 20, "max": 40}
}

print("🔥 FREE FIRE ARMOR BATTLE GAME 🔥")

print("\nChoose your gun:")
print("1. Pistol 🔫")
print("2. AK47 🔥")
print("3. AWM 🎯")

choice = input("Select gun (1/2/3): ")

if choice in guns:
    gun = guns[choice]
else:
    gun = guns["1"]
    print("Invalid choice! Default Pistol selected.")

# 🛡️ Armor system
print("\n🛡️ Choose your armor:")
print("1. No Armor")
print("2. Helmet + Vest (50% damage reduction)")
print("3. Full Armor (70% damage reduction)")

armor_choice = input("Select armor (1/2/3): ")

if armor_choice == "2":
    armor["helmet"] = 50
    armor["vest"] = 50
elif armor_choice == "3":
    armor["helmet"] = 70
    armor["vest"] = 70
else:
    armor["helmet"] = 0
    armor["vest"] = 0

print("\n💥 Battle Started!\n")

while player_hp > 0 and enemy_hp > 0:

    print("Your HP:", player_hp)
    print("Enemy HP:", enemy_hp)

    print("\n1. Shoot 🎯")
    print("2. Heal ❤️")

    action = input("Enter action: ")

    if action == "1":
        damage = random.randint(gun["min"], gun["max"])

        # 🎯 Headshot chance
        if random.randint(1, 100) <= 30:
            damage *= 2
            damage -= (damage * armor["helmet"] // 100)
            print("💀 HEADSHOT!")

        else:
            damage -= (damage * armor["vest"] // 100)

        enemy_hp -= damage
        print("💥 You dealt", int(damage), "damage")

    elif action == "2":
        heal = random.randint(10, 20)
        player_hp += heal
        if player_hp > 100:
            player_hp = 100
        print("❤️ You healed", heal, "HP!")

    else:
        print("❌ Invalid move!")

    # Enemy attack (armor reduces damage too)
    if enemy_hp > 0:
        enemy_damage = random.randint(5, 25)

        reduced_damage = enemy_damage - (enemy_damage * armor["vest"] // 100)

        player_hp -= reduced_damage
        print("💀 Enemy hit you for", int(reduced_damage))

print("\n🏁 GAME OVER")

if player_hp > 0:
    print("🎉 YOU WIN!")
else:
    print("💀 YOU LOSE!")
    import random

player1_hp = 100
player2_hp = 100

guns = {
    "1": {"name": "Pistol 🔫", "min": 5, "max": 15},
    "2": {"name": "AK47 🔥", "min": 10, "max": 25},
    "3": {"name": "AWM 🎯", "min": 20, "max": 40}
}

print("🔥 FREE FIRE 1v1 MULTIPLAYER BATTLE 🔥")

# Player 1 gun
print("\n👤 Player 1 choose gun:")
print("1. Pistol 🔫")
print("2. AK47 🔥")
print("3. AWM 🎯")

p1_choice = input("Player 1 select: ")

if p1_choice in guns:
    p1_gun = guns[p1_choice]
else:
    p1_gun = guns["1"]

# Player 2 gun
print("\n👤 Player 2 choose gun:")
print("1. Pistol 🔫")
print("2. AK47 🔥")
print("3. AWM 🎯")

p2_choice = input("Player 2 select: ")

if p2_choice in guns:
    p2_gun = guns[p2_choice]
else:
    p2_gun = guns["1"]

print("\n💥 BATTLE STARTED!\n")

round_num = 1

while player1_hp > 0 and player2_hp > 0:

    print("\n======================")
    print("ROUND:", round_num)
    print("Player 1 HP:", player1_hp)
    print("Player 2 HP:", player2_hp)

    # 🎮 Player 1 attack
    input("\n👤 Player 1 press ENTER to attack...")
    damage1 = random.randint(p1_gun["min"], p1_gun["max"])

    if random.randint(1, 100) <= 30:
        damage1 *= 2
        print("💀 Player 1 HEADSHOT!")

    player2_hp -= damage1
    print("🔥 Player 1 dealt", damage1, "damage")

    if player2_hp <= 0:
        break

    # 🎮 Player 2 attack
    input("\n👤 Player 2 press ENTER to attack...")
    damage2 = random.randint(p2_gun["min"], p2_gun["max"])

    if random.randint(1, 100) <= 30:
        damage2 *= 2
        print("💀 Player 2 HEADSHOT!")

    player1_hp -= damage2
    print("🔥 Player 2 dealt", damage2, "damage")

    round_num += 1

# 🏁 Result
print("\n🏁 GAME OVER")

if player1_hp > player2_hp:
    print("🎉 PLAYER 1 WINS!")
elif player2_hp > player1_hp:
    print("🎉 PLAYER 2 WINS!")
else:
    print("🤝 DRAW!")