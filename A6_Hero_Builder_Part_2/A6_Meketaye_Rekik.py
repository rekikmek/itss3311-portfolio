# Hero Bulider Part 2
# ==============================================================
# ITSS 3311 - Assignment 6: Hero Builder Part 2
# Student Name: Rekik Meketaye
# Date: 10/12/2026
#File: hero_builder_part2.py
#
# Description:
# Extends A5's Hero Builder with regex-validated input and
# file-based save/load for a single hero
# Uses: regex (re), file I/O (open), functions from A5
# ==============================================================
import re
import random

# Define create_hero with a name parameter and a role
def create_hero(name,role = "Warrior"):
    # return string like "Zara the Warrior"
    return f"{name} the {role} has entered the realm!"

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

# function that checks a name using regex(letter and space only)
def is_valid_name(name):
    # This regex allows only letters and spaces in the hero's name.
    return bool(re.fullmatch(r"[A-Za-z ]+",name))

# function that checks a. hero ID(must be exactly 3 letters followed by 3 digits)
def is_valid_id(code):
    # This regex checks for exactly 3 letters followed by 3 digits.
    return bool(re.fullmatch(r"[A-Za-z]{3}\d{3}",code))

# function that checks an email address(something@something.something)
def is_valid_email(email):
    # This regex checks that the email has text before and after @ and a dot.
    return bool(re.fullmatch(r"^[A-Za-z0-9]+@[A-Za-z0-9]+\.[A-Za-z]{2,}$",email))

# Ask for hero name and keep asking until valid
name = input("Enter hero name: ")
while not is_valid_name(name):
    print("Invalid name -- letters and spaces only. Try again.")
    name = input("Enter hero name: ")

# Ask for hero ID and keep asking until valid
hero_id = input("Enter hero ID: ")
while not is_valid_id(hero_id):
    print("Invalid ID -- three letters followed by three numbers")
    hero_id = input("Enter hero ID(3 letters + 3 digits, e.g. ZAR123): ")

    # Ask for hero Email and keep asking until valid
email = input("Enter hero email: ")
while not is_valid_email(email):
    print("Invalid Email -- example@example.example")
    email = input("Enter hero Email: ")

# Call create_hero() with the validated name
description = create_hero(name)
print(description)

# Write name, role, hero_id and emial to a text file
role = "Warrior"
with open("/Users/rekikmeketaye/Desktop/ITSS3311 Intro to programming/hero_save.txt", "w") as f:
    f.write(f"{name},{role},{hero_id},{email}")
print("Hero saved!")

# check whether a saved hero exists and give player option to load it
loaded = False
try:
    with open("/Users/rekikmeketaye/Desktop/ITSS3311 Intro to programming/hero_save.txt","r") as f:
        line = f.read()
   
    # Ask the player wants to load the saved hero
    choice = input("Saved hero found. Load it? (Y/N): ")

    if choice.upper() =="Y":
     #separate the saved information with commas
        name, role, hero_id, email = line.strip().split(",")
        print(f"Welcome back, {name} the {role}! (ID: {hero_id}, Email: {email})")
        loaded = True

except FileNotFoundError:
    print("No saved hero found. Let's create one!")

