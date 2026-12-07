
# Filename: ItemProgram.py
# Date: 12/7/26
# Author: Aoi | shadowsnowwolf
# Description:
# A program that randomly or selectively generates an Metaverse item based on the user's input. 
# Items have special effects like healing HP and SP, providing buffs, or curing status ailments
# Positive affirmation based for cognitive effect. 

# Processing:
# Define items, name, type, effect, ex
# Maybe use a dictionary with a list inside since the same item can have a different affirmation
# OOP needed maybe 

# Step 1:
# need to define item types first

# Notes:
#---------------------------------------
# Buff items not yet available)

item_types = ("HP Recovery", "SP Recovery", "Brainwash Recovery",
              "Confusion Recovery","Despair Recovery", "Fear Recovery",
              "Forget Recovery","Rage Recovery","Sleep Recovery",
              "Special Items")


def display_item_types():
    print("\t\t\tItem Types:")
    print("-------------------------------------------------------------")
    for element, item_type in enumerate(item_types, start=1):
        print(f"{element}. {item_type}")

display_item_types()

item_type_choice = input("Please enter an item type: ")

hp_recovery_items = ("Handful of Cashews", "Small Water Cup", "Beef Jerky", "Small Lemonade Cup", "Protein Bar",
                     "Leblanc-Styled Peanut Butter Fruit Shake","Dark Chocolate Bar",
                     "Bottle of Water", "Premium Dark Chocolate Bar", "Leblanc-Styled Breakfast Burrito", "Ice Cream",
                     "Caffeinated Latte", "Leblanc-Styled Hamburger", "Leblanc-Styled Chicken Alfredo",""
                     "Soothing Audio", "Ember Sigil", "Resilient Heart", "Reset Sigil", "Iron Tonic", "Sequence Solution", 
                     "")
