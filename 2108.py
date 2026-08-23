nilai = 85

match nilai:
    case nilai if nilai >= 90:
        print("Nilai A")

    case nilai if nilai >= 80:
        print("Nilai B")

    case nilai if nilai >= 70:
        print("Nilai C")

    case _:
        print("Nilai D")