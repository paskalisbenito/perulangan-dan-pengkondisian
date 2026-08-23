rows = 5
i = 1

while True:
    print(" " * (rows - i) + "*" * i)
    i += 1

    if i > rows:
        break