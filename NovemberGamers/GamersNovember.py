import random
import time
import sys


class DragonGame:
    def __init__(self):
        self.player_name = ""
        self.player_level = 1
        self.player_health = 100
        self.player_max_health = 100
        self.player_gold = 50
        self.player_xp = 0
        self.player_inventory = []
        self.dragon_health = 200
        self.game_world = {
            "locations": ["Ancient Forest", "Crystal Caves", "Forgotten Ruins", "Dragon's Peak"],
            "current_location": 0
        }
        self.quests_completed = 0
        self.evolution_stage = 0
        self.game_events = []

    def clear_screen(self):
        # Clear screen for better gameplay experience
        print("\n" * 50)

    def type_text(self, text, delay=0.03):
        # Typewriter effect for text
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()

    def display_title(self):
        title = """
        ╔══════════════════════════════════════════════╗
        ║           DRAGON'S LEGACY                   ║
        ║          The Evolving Adventure             ║
        ╚══════════════════════════════════════════════╝
        """
        print(title)

    def get_player_name(self):
        self.type_text("Welcome, brave adventurer! What is your name?")
        self.player_name = input(">> ").strip()
        if not self.player_name:
            self.player_name = "Hero"
        self.type_text(f"Ah, {self.player_name}! Your legend begins today...")

    def show_status(self):
        print(f"\n╔════════════ {self.player_name}'s Status ════════════╗")
        print(f"║ Level: {self.player_level} | Health: {self.player_health}/{self.player_max_health}")
        print(f"║ Gold: {self.player_gold} | XP: {self.player_xp}/{self.player_level * 100}")
        print(f"║ Location: {self.game_world['locations'][self.game_world['current_location']]}")
        print(f"║ Quests Completed: {self.quests_completed}")
        print(f"║ Evolution Stage: {self.evolution_stage}")
        print(f"║ Inventory: {', '.join(self.player_inventory) if self.player_inventory else 'Empty'}")
        print("╚══════════════════════════════════════════════╝")

    def explore_location(self):
        locations = self.game_world['locations']
        current = self.game_world['current_location']

        self.type_text(f"\nYou are exploring the {locations[current]}...")

        events = [
            self.find_treasure,
            self.encounter_enemy,
            self.discover_quest,
            self.find_healing,
            self.evolution_event
        ]

        # Random event based on player level
        event_weights = [0.2, 0.3, 0.2, 0.2, 0.1]
        if self.player_level > 3:
            event_weights = [0.15, 0.35, 0.25, 0.15, 0.1]

        chosen_event = random.choices(events, weights=event_weights)[0]
        chosen_event()

        # Chance to move to next location
        if random.random() < 0.3 and current < len(locations) - 1:
            self.game_world['current_location'] += 1
            self.type_text(
                f"\nYou've discovered a new path! You can now travel to {locations[self.game_world['current_location']]}!")

    def find_treasure(self):
        gold_found = random.randint(10, 50) * self.player_level
        self.player_gold += gold_found
        self.type_text(f"You discovered a hidden treasure chest! You found {gold_found} gold!")

        # Rare chance to find an item
        if random.random() < 0.2:
            items = ["Health Potion", "Dragon Scale", "Ancient Map", "Magic Amulet"]
            found_item = random.choice(items)
            self.player_inventory.append(found_item)
            self.type_text(f"You also found a {found_item}!")

    def encounter_enemy(self):
        enemies = ["Goblin", "Forest Troll", "Cave Bat", "Stone Golem", "Dark Mage"]
        enemy = random.choice(enemies)
        enemy_health = random.randint(20, 60) + (self.player_level * 10)

        self.type_text(f"A wild {enemy} appears! It has {enemy_health} health.")

        while enemy_health > 0 and self.player_health > 0:
            self.type_text("\nWhat will you do?")
            self.type_text("1. Attack")
            self.type_text("2. Use Item")
            self.type_text("3. Try to flee")

            choice = input(">> ").strip()

            if choice == "1":
                damage = random.randint(10, 25) + (self.player_level * 5)
                enemy_health -= damage
                self.type_text(f"You attack the {enemy} for {damage} damage!")

                if enemy_health <= 0:
                    xp_gained = random.randint(20, 40)
                    gold_gained = random.randint(5, 20)
                    self.player_xp += xp_gained
                    self.player_gold += gold_gained
                    self.type_text(f"You defeated the {enemy}! Gained {xp_gained} XP and {gold_gained} gold!")
                    self.check_level_up()
                    break

            elif choice == "2":
                if self.player_inventory:
                    self.type_text("Your inventory:")
                    for i, item in enumerate(self.player_inventory, 1):
                        print(f"{i}. {item}")
                    try:
                        item_choice = int(input("Choose item to use: ")) - 1
                        if 0 <= item_choice < len(self.player_inventory):
                            used_item = self.player_inventory.pop(item_choice)
                            if used_item == "Health Potion":
                                heal = random.randint(30, 60)
                                self.player_health = min(self.player_max_health, self.player_health + heal)
                                self.type_text(f"You used a Health Potion and restored {heal} health!")
                            else:
                                self.type_text(f"You used the {used_item}, but it had no effect in battle.")
                        else:
                            self.type_text("Invalid choice!")
                    except ValueError:
                        self.type_text("Please enter a valid number!")
                else:
                    self.type_text("Your inventory is empty!")
                continue

            elif choice == "3":
                if random.random() < 0.5:
                    self.type_text("You successfully fled from battle!")
                    return
                else:
                    self.type_text("You failed to flee!")

            else:
                self.type_text("Invalid choice! You hesitate and lose your turn.")

            # Enemy attack
            enemy_damage = random.randint(5, 15) + (self.player_level * 2)
            self.player_health -= enemy_damage
            self.type_text(f"The {enemy} attacks you for {enemy_damage} damage!")

            if self.player_health <= 0:
                self.type_text("You have been defeated...")
                self.player_health = 1  # Give player a second chance
                self.type_text("But a mysterious force revives you with 1 health!")
                break

    def discover_quest(self):
        quests = [
            "Retrieve the Lost Crystal",
            "Rescue the Captured Villager",
            "Clear the Cave of Monsters",
            "Find the Ancient Scroll"
        ]

        quest = random.choice(quests)
        self.type_text(f"You meet a mysterious figure who offers you a quest: {quest}")
        self.type_text("Will you accept? (y/n)")

        choice = input(">> ").strip().lower()

        if choice == 'y':
            self.type_text("You accept the quest and set off to complete it...")
            time.sleep(1)

            # Quest completion chance based on level
            success_chance = 0.5 + (self.player_level * 0.1)
            if random.random() < success_chance:
                reward_gold = random.randint(50, 100) * self.player_level
                reward_xp = random.randint(50, 100)
                self.player_gold += reward_gold
                self.player_xp += reward_xp
                self.quests_completed += 1
                self.type_text(f"Quest completed! You gained {reward_xp} XP and {reward_gold} gold!")
                self.check_level_up()

                # Evolution chance after quests
                if self.quests_completed % 3 == 0:
                    self.evolution_event()
            else:
                self.type_text("You failed to complete the quest...")
        else:
            self.type_text("You decline the quest and continue on your journey.")

    def find_healing(self):
        heal_amount = random.randint(20, 40)
        self.player_health = min(self.player_max_health, self.player_health + heal_amount)
        self.type_text(f"You discover a healing spring and restore {heal_amount} health!")

    def evolution_event(self):
        if self.evolution_stage < 3 and random.random() < 0.3:
            self.evolution_stage += 1
            evolutions = [
                "Your connection to dragons deepens. You can now understand their ancient language.",
                "Draconic energy courses through your veins. Your attacks are more powerful!",
                "You have achieved perfect harmony with dragonkind. You are now a Dragon Sage!"
            ]

            self.type_text("\n*** EVOLUTION! ***")
            self.type_text(evolutions[self.evolution_stage - 1])

            # Stat improvements
            self.player_max_health += 20
            self.player_health = self.player_max_health

    def check_level_up(self):
        xp_needed = self.player_level * 100
        if self.player_xp >= xp_needed:
            self.player_level += 1
            self.player_xp = 0
            self.player_max_health += 20
            self.player_health = self.player_max_health
            self.type_text(f"\n*** LEVEL UP! You are now level {self.player_level}! ***")
            self.type_text(f"Your maximum health is now {self.player_max_health}!")

    def visit_shop(self):
        self.type_text("\nYou find a wandering merchant's shop!")
        shop_items = {
            "Health Potion": 25,
            "Dragon Scale Armor": 100,
            "Magic Sword": 150,
            "Mysterious Egg": 200
        }

        while True:
            self.type_text("\nAvailable items:")
            for i, (item, price) in enumerate(shop_items.items(), 1):
                print(f"{i}. {item} - {price} gold")
            print(f"{len(shop_items) + 1}. Leave shop")

            try:
                choice = int(input("What would you like to buy? "))
                if choice == len(shop_items) + 1:
                    self.type_text("You leave the shop.")
                    break
                elif 1 <= choice <= len(shop_items):
                    item_name = list(shop_items.keys())[choice - 1]
                    price = shop_items[item_name]

                    if self.player_gold >= price:
                        self.player_gold -= price
                        self.player_inventory.append(item_name)
                        self.type_text(f"You purchased {item_name} for {price} gold!")
                    else:
                        self.type_text("You don't have enough gold!")
                else:
                    self.type_text("Invalid choice!")
            except ValueError:
                self.type_text("Please enter a valid number!")

    def face_dragon(self):
        if self.game_world['current_location'] < len(self.game_world['locations']) - 1:
            self.type_text("You must reach Dragon's Peak before you can face the dragon!")
            return

        self.type_text("\nYou stand before the mighty Dragon of the Peak!")
        self.type_text("Its scales shimmer with ancient power as it regards you with wise eyes.")

        # Dragon battle is different based on evolution stage
        if self.evolution_stage >= 2:
            self.type_text("The dragon senses your draconic connection and speaks:")
            self.type_text("'You have proven yourself worthy, child of dragons.'")
            self.type_text("'I shall grant you my blessing instead of battle.'")
            self.type_text("You have achieved peace with the dragons!")
            return True
        else:
            self.type_text("The dragon sees you as a threat and attacks!")

            while self.dragon_health > 0 and self.player_health > 0:
                self.type_text(f"\nDragon Health: {self.dragon_health}")
                self.type_text(f"Your Health: {self.player_health}")

                self.type_text("\nWhat will you do?")
                self.type_text("1. Attack")
                self.type_text("2. Use Item")
                self.type_text("3. Try to communicate")

                choice = input(">> ").strip()

                if choice == "1":
                    damage = random.randint(15, 30) + (self.player_level * 5)
                    self.dragon_health -= damage
                    self.type_text(f"You attack the dragon for {damage} damage!")

                    if self.dragon_health <= 0:
                        self.type_text("You have defeated the mighty dragon!")
                        return True

                elif choice == "2":
                    if self.player_inventory:
                        self.type_text("Your inventory:")
                        for i, item in enumerate(self.player_inventory, 1):
                            print(f"{i}. {item}")
                        try:
                            item_choice = int(input("Choose item to use: ")) - 1
                            if 0 <= item_choice < len(self.player_inventory):
                                used_item = self.player_inventory.pop(item_choice)
                                if used_item == "Health Potion":
                                    heal = random.randint(30, 60)
                                    self.player_health = min(self.player_max_health, self.player_health + heal)
                                    self.type_text(f"You used a Health Potion and restored {heal} health!")
                                elif used_item == "Mysterious Egg":
                                    self.type_text("The egg hatches into a baby dragon that distracts the adult!")
                                    self.dragon_health -= 50
                                    self.type_text("The dragon takes 50 damage from the distraction!")
                                else:
                                    self.type_text(f"You used the {used_item}, but it had no effect.")
                            else:
                                self.type_text("Invalid choice!")
                        except ValueError:
                            self.type_text("Please enter a valid number!")
                    else:
                        self.type_text("Your inventory is empty!")
                    continue

                elif choice == "3":
                    if self.evolution_stage >= 1:
                        self.type_text("You attempt to communicate using the ancient dragon tongue...")
                        if random.random() < 0.3:
                            self.type_text("The dragon understands you and ceases its attack!")
                            self.type_text("You have achieved peace through understanding!")
                            return True
                        else:
                            self.type_text("The dragon doesn't understand your attempts.")
                    else:
                        self.type_text("You don't know how to communicate with dragons!")

                else:
                    self.type_text("Invalid choice! You hesitate and lose your turn.")

                # Dragon attack
                dragon_damage = random.randint(20, 40)
                self.player_health -= dragon_damage
                self.type_text(f"The dragon attacks you for {dragon_damage} damage!")

                if self.player_health <= 0:
                    self.type_text("You have been defeated by the dragon...")
                    return False

            return self.dragon_health <= 0

    def play(self):
        self.clear_screen()
        self.display_title()
        self.get_player_name()

        game_active = True

        while game_active:
            self.clear_screen()
            self.show_status()

            self.type_text("\nWhat would you like to do?")
            self.type_text("1. Explore current location")
            self.type_text("2. Travel to different location")
            self.type_text("3. Visit shop")
            self.type_text("4. Face the dragon (final challenge)")
            self.type_text("5. Quit game")

            choice = input(">> ").strip()

            if choice == "1":
                self.explore_location()
            elif choice == "2":
                self.travel()
            elif choice == "3":
                self.visit_shop()
            elif choice == "4":
                if self.face_dragon():
                    self.type_text("\n*** CONGRATULATIONS! YOU HAVE COMPLETED DRAGON'S LEGACY! ***")
                    self.type_text(
                        f"Final Stats: Level {self.player_level}, {self.quests_completed} quests completed, Evolution Stage {self.evolution_stage}")
                    game_active = False
                else:
                    self.type_text("You were not ready to face the dragon. Continue your journey to grow stronger!")
            elif choice == "5":
                self.type_text("Thanks for playing Dragon's Legacy!")
                game_active = False
            else:
                self.type_text("Invalid choice. Please try again.")

            if game_active:
                input("\nPress Enter to continue...")

    def travel(self):
        locations = self.game_world['locations']
        current = self.game_world['current_location']

        self.type_text("\nAvailable locations:")
        for i, location in enumerate(locations):
            if i <= current:  # Only show discovered locations
                print(f"{i + 1}. {location}")

        try:
            choice = int(input("Where would you like to travel? ")) - 1
            if 0 <= choice <= current:
                self.game_world['current_location'] = choice
                self.type_text(f"You travel to {locations[choice]}.")
            else:
                self.type_text("You haven't discovered that location yet!")
        except ValueError:
            self.type_text("Please enter a valid number!")


# Start the game
if __name__ == "__main__":
    game = DragonGame()
    game.play()