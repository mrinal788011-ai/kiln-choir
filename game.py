"""Tune three coupled clay bells before the kiln cools."""


def play():
    print("KILN CHOIR | Strike A, B or C. Q leaves the workshop.")
    print("A strike raises that bell and its clockwise neighbor by one.")
    print("Pitch cycles 0 -> 1 -> 2 -> 0. Match all three target pitches.")
    for name, target, budget in [
        ("Tea bowls", [1, 1, 0], 3),
        ("Rain jars", [1, 2, 1], 4),
        ("Porcelain moon", [0, 2, 1], 5),
    ]:
        bells = [0, 0, 0]
        for remaining in range(budget, 0, -1):
            print(f"{name} | Bells {bells} | Target {target} | Strikes {remaining}")
            while True:
                key = input("Strike> ").strip().upper()
                if key == "Q":
                    return
                if key in ("A", "B", "C"):
                    break
                print("Choose A, B or C.")
            bell = "ABC".index(key)
            for index in (bell, (bell + 1) % 3):
                bells[index] = (bells[index] + 1) % 3
            if bells == target:
                print("The glaze rings true.")
                break
        else:
            print("The kiln cooled. Run again to retune the bells.")
            return
    print("All three commissions complete!")


if __name__ == "__main__":
    try:
        play()
    except (EOFError, KeyboardInterrupt):
        print("Workshop closed.")
