
codes = input().split()

names = {
    "t": "Tea",
    "c": "Coffee",
    "s": "Samosa",
    "v": "Vada",
    "p": "Puff"
}

prices = {
    "t": 10,
    "c": 15,
    "s": 12,
    "v": 8,
    "p": 20
}

order = ["t", "c", "s", "v", "p"]

counts = {"t": 0, "c": 0, "s": 0, "v": 0, "p": 0}
invalid = 0
total = 0

for code in codes:
    code = code.lower()

    if code in counts:
        counts[code] += 1
    else:
        invalid += 1

for code in order:
    if counts[code] > 0:
        amount = counts[code] * prices[code]
        total += amount
        print(names[code], "x", counts[code], "=", amount)

print("Invalid codes:", invalid)
print("Total:", total)
