heroes = {}
command = input()

while command != "End":
    command = command.split()

    task = command[0]
    hero = command[1]

    if task == "Enroll":
        if hero not in heroes:
            heroes[hero] = []
        else:
            print(f"{hero} is already enrolled.")

    elif task == "Learn":
        spell_name = command[2]

        if hero not in heroes:
            print(f"{hero} doesn't exist.")
        elif spell_name in heroes[hero]:
            print(f"{hero} has already learnt {spell_name}.")
        else:
            heroes[hero].append(spell_name)

    elif task == "Unlearn":
        spell_name = command[2]

        if hero not in heroes:
            print(f"{hero} doesn't exist.")
        elif spell_name not in heroes[hero]:
            print(f"{hero} doesn't know {spell_name}.")
        else:
            heroes[hero].remove(spell_name)

    command = input()

print("Heroes:")
for hero_name, spells in heroes.items():
    print(f"== {hero_name}: {', '.join(spells)}")
