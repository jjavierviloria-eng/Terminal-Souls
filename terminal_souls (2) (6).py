import random

# ── INITIAL ATTRIBUTES ───────────────────────────────────────
heroe_hp        = 100
heroe_hp_max    = 100
heroe_pociones  = 3

enemigo_hp      = 120
enemigo_hp_max  = 120

# ── CONSTANTS ────────────────────────────────────────────────
ATTACK_DMG_MIN       = 10
ATTACK_DMG_MAX       = 25
SPECIAL_DMG_MIN      = 30
SPECIAL_DMG_MAX      = 50
SPECIAL_FAIL_CHANCE  = 0.50
CRIT_CHANCE          = 0.10
CRIT_MULTIPLIER      = 2
ENEMY_DMG_MIN        = 15
ENEMY_DMG_MAX        = 20
ENEMY_HEAL_THRESHOLD = 0.20
ENEMY_HEAL_AMOUNT    = 25
HEAL_AMOUNT          = 20


# ════════════════════════════════════════════════════════════
#  BASE FUNCTIONS
# ════════════════════════════════════════════════════════════
def generate_damage(min_dmg, max_dmg):
    return random.randint(min_dmg, max_dmg)


def apply_critical(dmg):
    if random.random() < CRIT_CHANCE:
        print("  ⚡💥 CRITICAL HIT!! Damage doubled! 💥⚡")
        return dmg * CRIT_MULTIPLIER, True
    return dmg, False


# ════════════════════════════════════════════════════════════
#  DISPLAY
# ════════════════════════════════════════════════════════════
def show_status():
    bar_size = 20

    filled_h = round((heroe_hp / heroe_hp_max) * bar_size)
    bar_h = "[" + "█" * filled_h + "░" * (bar_size - filled_h) + "]"

    filled_e = round((enemigo_hp / enemigo_hp_max) * bar_size)
    bar_e = "[" + "█" * filled_e + "░" * (bar_size - filled_e) + "]"

    print()
    print("╔══════════════════════════════════════════════╗")
    print("║       ⚔️   T E R M I N A L   S O U L S   ⚔️  ║")
    print("╠══════════════════════════════════════════════╣")
    print(f"║  🧍 Hero    {heroe_hp:>3} / {heroe_hp_max} HP  {bar_h} ║")
    print(f"║  🧪 Potions {heroe_pociones}                                   ║")
    print("╠══════════════════════════════════════════════╣")
    print(f"║  👹 Enemy   {enemigo_hp:>3} / {enemigo_hp_max} HP  {bar_e} ║")
    print("╚══════════════════════════════════════════════╝")
    print()


# ════════════════════════════════════════════════════════════
#  PLAYER ACTIONS
# ════════════════════════════════════════════════════════════
def action_attack():
    base_dmg = generate_damage(ATTACK_DMG_MIN, ATTACK_DMG_MAX)
    total_dmg, is_crit = apply_critical(base_dmg)
    print(f"  ⚔️  The Hero strikes the enemy for {total_dmg} damage!")
    return total_dmg


def action_special():
    if random.random() < SPECIAL_FAIL_CHANCE:
        print("  💨 The Special Ability missed! Hero loses their turn.")
        return 0
    base_dmg = generate_damage(SPECIAL_DMG_MIN, SPECIAL_DMG_MAX)
    total_dmg, is_crit = apply_critical(base_dmg)
    print(f"  🔥 Hero unleashes Special Ability for {total_dmg} damage!")
    return total_dmg


def heal():
    global heroe_hp, heroe_pociones
    if heroe_pociones > 0:
        heroe_hp = min(heroe_hp + HEAL_AMOUNT, heroe_hp_max)
        heroe_pociones -= 1
        print(f"  💚 Hero drinks a potion and recovers {HEAL_AMOUNT} HP!")
        return True
    else:
        print("  🚫 No potions left! Choose another action.")
        return False


# ════════════════════════════════════════════════════════════
#  ENEMY TURN
# ════════════════════════════════════════════════════════════
def enemy_turn():
    global enemigo_hp
    threshold = enemigo_hp_max * ENEMY_HEAL_THRESHOLD

    print("┌──────────────────────────────────────────────┐")
    print("│              👹  ENEMY TURN                  │")
    print("└──────────────────────────────────────────────┘")

    if enemigo_hp <= threshold:
        enemigo_hp = min(enemigo_hp + ENEMY_HEAL_AMOUNT, enemigo_hp_max)
        print(f"  🧪 The Enemy heals and recovers {ENEMY_HEAL_AMOUNT} HP!")
        return 0

    base_dmg = generate_damage(ENEMY_DMG_MIN, ENEMY_DMG_MAX)
    total_dmg, is_crit = apply_critical(base_dmg)
    print(f"  💢 The Enemy attacks the Hero for {total_dmg} damage!")
    return total_dmg


# ════════════════════════════════════════════════════════════
#  PLAYER TURN
# ════════════════════════════════════════════════════════════
def player_turn():
    global enemigo_hp
    action_done = False
    while not action_done:
        print("┌──────────────────────────────────────────────┐")
        print("│             🧍  PLAYER TURN                  │")
        print("├──────────────────────────────────────────────┤")
        print("│   1. ⚔️  Attack                               │")
        print("│   2. 🧪  Heal                                 │")
        print("│   3. 🔥  Special Ability                      │")
        print("└──────────────────────────────────────────────┘")
        choice = input("  👉 Choose an action (1/2/3): ").strip()
        print()

        if choice == "1":
            dmg = action_attack()
            enemigo_hp = max(enemigo_hp - dmg, 0)
            action_done = True
        elif choice == "2":
            action_done = heal()
        elif choice == "3":
            dmg = action_special()
            enemigo_hp = max(enemigo_hp - dmg, 0)
            action_done = True
        else:
            print("  ❌ Invalid option, try again.\n")


# ════════════════════════════════════════════════════════════
#  CHECK WINNER
# ════════════════════════════════════════════════════════════
def check_winner():
    if heroe_hp <= 0:
        print()
        print("╔══════════════════════════════════════════════╗")
        print("║       💀  YOU HAVE BEEN DEFEATED...  💀      ║")
        print("╚══════════════════════════════════════════════╝")
        return True
    if enemigo_hp <= 0:
        print()
        print("╔══════════════════════════════════════════════╗")
        print("║     🏆  VICTORY! YOU WON THE BATTLE!  🏆     ║")
        print("╚══════════════════════════════════════════════╝")
        return True
    return False


# ════════════════════════════════════════════════════════════
#  MAIN LOOP
# ════════════════════════════════════════════════════════════
game_over = False
while not game_over:
    show_status()
    player_turn()
    game_over = check_winner()

    if not game_over:
        dmg = enemy_turn()
        heroe_hp = max(heroe_hp - dmg, 0)
        game_over = check_winner()

    if not game_over:
        input("\n  ⏳ Press ENTER to continue...\n")
