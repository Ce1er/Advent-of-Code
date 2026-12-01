def main() -> None:
    with open("input", "r") as f:
        lines = f.readlines()

    frequency: dict[int, int] = {}
    best: set[int] = set()
    for line in lines:
        num = int(line)
        frequency[num] = (frequency.get(num) or 0) + 1

        if len(best) < 3:
            best.add(num)
        elif num not in best:
            lowest_number = None
            lowest_count = float("inf")
            for i, n in enumerate(best):
                if frequency[n] < lowest_count and n != num:
                    lowest_count = frequency[n]
                    lowest_number = n

            assert lowest_number is not None

            if lowest_count < frequency[num]:
                best.remove(lowest_number)
                best.add(num)

    answer = 1
    for num in best:
        answer *= num

    print(answer)


if __name__ == "__main__":
    main()
