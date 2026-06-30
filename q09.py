words = ["Apple", "banana", "Avocado", "cherry"]

letter = "a"

result = list(filter(lambda w: w.lower().startswith(letter.lower()), words))

print(result)