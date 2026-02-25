buddy = {}
luna = {}
charlie = {}
bella = {}

buddy["animal_species"] = "cat"
buddy["animal_name"] = "Buddy"
buddy["owner"] = "Alice"

luna["animal_species"] = "dog"
luna["animal_name"] = "Luna"
luna["owner"] = "Bob"

charlie["animal_species"] = "bird"
charlie["animal_name"] = "Charlie"
charlie["owner"] = ""

bella["animal_species"] = "rabbit"
bella["animal_name"] = "Bella"
bella["owner"] = "David"

pets = [buddy, luna, charlie, bella]

for pet in pets:
    print(f"{pet["animal_name"].title()} is a {pet["animal_species"]} ", end="")

    if pet["owner"]:
        print(f"owned by {pet["owner"].title()}.")
    else:
        print(f"without an owner.")
