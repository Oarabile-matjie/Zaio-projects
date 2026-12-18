import random

fighters = ["Ninja", "Boxer", "Samurai", "Knight"]

attacks = {
    "weak": 2,
    "normal": 4,
    "heavy": 5
}


def choose_fighter(player_name):
    print(f"\n{player_name}, choose your fighter:")
    
    for i, fighter in enumerate(fighters, start=1):
        print(f"{i}. {fighter}")
    
    while True:
        try:
            choice = int(input("Enter number: "))
            if 1 <= choice <= len(fighters):
                return fighters[choice - 1]
            else:
                print("Invalid choice. Pick a valid number.")
        except ValueError:
            print("Please enter a number.")


def perform_attack(attacker, defender, defender_health):
    attack_type = random.choice(list(attacks.keys()))
    damage = attacks[attack_type]

    print(f"{attacker} uses a {attack_type} attack! (-{damage} health)")
    
    defender_health -= damage
    defender_health = max(0, defender_health)  # prevent negative health

    print(f"{defender}'s health is now {defender_health}/10\n")
    
    return defender_health


print("=== FIGHT CLUB GAME ===")

# Choose fighters safely
p1_fighter = choose_fighter("Player 1")
p2_fighter = choose_fighter("Player 2")

p1_health = 10
p2_health = 10

turn = 1

while p1_health > 0 and p2_health > 0:
    print(f"\n--- Turn {turn} ---")

    # Player 1 turn
    try:
        input("Player 1 press ENTER to attack...")
    except EOFError:
        print("Player 1 attacks...")

    p2_health = perform_attack(p1_fighter, p2_fighter, p2_health)

    if p2_health == 0:
        print("🏆 Player 1 wins!")
        break

    # Player 2 turn
    try:
        input("Player 2 press ENTER to attack...")
    except EOFError:
        print("Player 2 attacks...")

    p1_health = perform_attack(p2_fighter, p1_fighter, p1_health)

    if p1_health == 0:
        print("🏆 Player 2 wins!")
        break

    turn += 1

print("\nGame Over!")