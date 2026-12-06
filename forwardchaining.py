facts = {"fever", "cough"}

rules = {
    "flu": ["fever", "cough"],
    "rest": ["flu"]
}

while True:
    new = False

    for result, conditions in rules.items():
        if all(c in facts for c in conditions) and result not in facts:
            facts.add(result)
            new = True

    if not new:
        break

print("Facts:", facts)
