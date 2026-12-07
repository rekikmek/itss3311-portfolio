# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 7: Hero Builder Part 3
# Student Name: Rekik Meketaye
# Date: wed Nov 4
# File: hero_builder_part3.py
#
# Description:
# Makes Hero Builder crash-proof with exceptions and
# assertions, and proves it with plain assert tests.
# Uses: try/except/else/finally, raise, assert, file I/O
# =========================================================
#
# DEBUG note:

import random
SAVE_FILE="hero_save.txt"

# Define roll_damage with a weapon parameter and a bonus
def roll_damage(weapon, bonus = 0):
    # Roll a random damage from 1 to 10
    assert bonus >= 0, "Bonus can't be negative"
    base = random.randint(1,10)
    # Calculate total damage and create a message
    total = base + bonus
    message = f"{weapon} deals {base} + {bonus} bonus = {total} damage!"
    return total, message

# Define level_up with a current_level parameter and an
# xp_earned parameter that defaults to 50
def level_up(current_level,xp_earned=50):
    # Calculate the XP needed to level up
    xp_needed = current_level * 100

    # If xp_earned is enough, return current_level +1 , 
    # otherwise, return current_level unchanged 
    if xp_earned >= xp_needed:
        return current_level +1
    else:
        return current_level

# ask for a vails hero level between 1 and 20 
def get_level():
    while True:
        try:
            level = int(input("Enter hero level (1-20):"))
            #check if the level is within the allowed range
            if level  < 1 or level >20:
                raise ValueError("Level is out of range")
            return level
        except ValueError:
            print("Invalid level. Enter a whole number from 1 to 20.")

#Ask for number of rounds and prevent negative numbers 
def get_rounds():
    while True:
        try:
            rounds = int(input("Rounds fought (0 if the hero fled):"))
            #make sure rounds are not negative
            if rounds < 0:
                raise ValueError("Rounds can't be negative")
            return rounds
        except ValueError:
            print("Invials rounds. Enter a whole number 0 or more.")

#define average_damage to calcualte damage per round
def average_damage(total,rounds):
    #check total damage is not negative
    assert total >= 0, "Total damage can't be negative"
    try:
        #divide total damage by the number of rounds
        return total / rounds
    except ZeroDivisionError:
        return 0 
#define load_hero to read the saved hero from a file
def load_hero(filename):
    hero = None
    try:
        #open the save file and read the hero information
        with open(filename,"r") as f:
            line = f.read().strip()
        #separate the saved information
        name, role, hero_id, email = line.split(",")
    except FileNotFoundError:
        print("No saved hero found. Usind a guest hero.")
    except ValueError:
        print("Saved file damaged. Using a guest hero.")
    else:
        #create a dicitionary with the hero's name and role
        hero = {"name":name, "role":role}
    finally:
        print("Guild records check complete")
    return hero 

#define run_battle to calculate total damage over multiple rounds
def run_battle(weapon,bonus,rounds):
    total = 0
    #repeat the battle for each
    for n in range(1,rounds + 1):
        damage, message = roll_damage(weapon, bonus)
        print(f"Round {n}: {message}")
        total += damage
    return total

#define print_report to display the battle results
def print_report(hero,level,rounds,total,average,new_level):
    print()
    print("======== BATTLE REPORT ========")
    print(f"Hero: {hero['name']} the {hero['role']}")
    print(f"Level: {level}")
    print(f"Rounds fought: {rounds}")
    print(f"Total damage: {total}")
    print(f"Average damage per round: {average:.1f}")
    #check if the hero reached a new level
    if new_level > level:
        print(f"level Up! {hero['name']} is now level {new_level}!")
    print("================================")

#test average_damage with normal values 
def test_average_normal():
    assert average_damage(30,3)== 10

#test average_damage when rounds are zero
def test_average_zero_rounds():
    assert average_damage(25,0)== 0

#test that negative total damage raises an error
def test_average_negative_total():
    raised = False
    try:
        average_damage(-5,2)
    except AssertionError:
        raised = True
    assert raised, "Negative total should have raised AssertionsError"

#test level_up with engough and not enough XP
def test_level_up():
    assert level_up(1,100)==2
    assert level_up(1,50)==1

#define run_tests to call all test functions
def run_tests():
    test_average_normal()
    test_average_zero_rounds()
    test_average_negative_total()
    test_level_up()
    print("All tests passed!")
    print()

#define main to run the Hrero Builder program
def main():
    run_tests()
    print("Welcome to Hero Builder Part 3: Battle Report")
    hero=load_hero(SAVE_FILE)
    
    if hero is None:
        hero = {"name": "Rekik", "role": "Samurai"}
    level = get_level()
    rounds = get_rounds()
    bonus = level//5

    #run the battle and calculate the results
    total = run_battle("Sword", bonus, rounds)
    average = average_damage(total, rounds)
    new_level = level_up(level, total*10)

    #print the final battle report
    print_report(hero, level, rounds, total, average, new_level)

#call main to start the program 
main()