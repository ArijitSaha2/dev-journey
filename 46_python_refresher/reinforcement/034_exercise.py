### RPG Character Builder

# Write a function create_character(name, strength, intelligence, charisma) that validates inputs and returns a formatted character sheet.

## 1. Name Validation (in this exact order)

# Must be a str (note: in Python, bool is a subclass of int, not str, so isinstance(name, str) handles that cleanly) → otherwise return 'The character name should be a string'
# Cannot be empty ("") → otherwise return 'The character should have a name'
# Must be at most 10 characters long → otherwise return 'The character name is too long'
# Cannot contain spaces (' ') → otherwise return 'The character name should not contain spaces'

## 2. Stat Validation

# Check strength, intelligence, and charisma:

# Every stat must be an int and *not* a bool → otherwise return 'All stats should be integers'
# Every stat must be >= 1 → otherwise return 'All stats should be no less than 1'
# Every stat must be <= 4 → otherwise return 'All stats should be no more than 4'
# The sum of all three stats must equal 7 → otherwise return 'The character should start with 7 points'

## 3. Output Format

# If everything passes, return a single string with **4 lines** separated by \n:

# 1. The character's name
# 2. STR  followed by full_dot * strength and empty_dot * (10 - strength)
# 3. INT  followed by full_dot * intelligence and empty_dot * (10 - intelligence)
# 4. CHA  followed by full_dot * charism` and empty_dot * (10 - charisma)

# Use the provided full_dot = '●' and empty_dot = '○'. For example, create_character('ren', 4, 2, 1) produces:
# ren
# STR ●●●●○○○○○○
# INT ●●○○○○○○○○
# CHA ●○○○○○○○○○

full_dot = "●"
empty_dot = "○"

def create_character(name, strength, intelligence, charisma):
    if not isinstance(name, str):
        return 'The character name should be a string'
    if  name == "":
        return 'The character should have a name'
    if len(name) > 10:
        return 'The character name is too long'
    if " " in name:
        return 'The character name should not contain spaces'

    stats = (strength, intelligence, charisma)
    for stat in stats:
        if not isinstance(stat, int) or isinstance(stat, bool):
            return 'All stats should be integers'
        if stat < 1:
            return 'All stats should be no less than 1'
        if stat > 4:
            return 'All stats should be no more than 4'
    if sum(stats) != 7:
        return 'The character should start with 7 points'

    return f"Name: {name}\nSTR {full_dot * strength}{empty_dot * (10 - strength)}\nINT {full_dot * intelligence}{empty_dot * (10 - intelligence)}\nCHA {full_dot * charisma}{empty_dot * (10 - charisma)}"

print(create_character("Allie", 2, 3, 2))