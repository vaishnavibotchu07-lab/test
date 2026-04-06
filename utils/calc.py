# This File Contains the Calculation Logic

def calc(exp):
    total = 0.0
    for ex in exp:
        total += float(ex["amount"])
    return total