def main() -> None:
    with open("input", "r") as f:
        lines = f.readlines()

    frequency: dict[int, int] = {}
    for line in lines:
        num = int(line)
        frequency[num] = (frequency.get(num) or 0) + 1

    worst: set[int] = set()
    for k, v in frequency.items():
        if len(worst) < 3:
            worst.add(k)
        else:
            lowest = float("inf"), 0
            highest = 0, 0
            for x in worst:
                if frequency[x] > v:
                    lowest = (frequency[x], x)

                if frequency[x] > highest[0]:
                    highest = frequency[x], x

            if v < lowest[1]:
                worst.remove(highest[1])
                worst.add(k)

    answer = 1
    for num in worst:
        answer *= num

    print(answer)


if __name__ == "__main__":
    main()
