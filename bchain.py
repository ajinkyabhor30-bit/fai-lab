facts = {"fever", "cough"}

rules = {
    "flu": ["fever", "cough"],
    "rest": ["flu"]
}

def prove(goal):
    if goal in facts:
        return True

    if goal in rules:
        return all(prove(c) for c in rules[goal])

    return False

print("Can prove rest?", prove("rest"))
