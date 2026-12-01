def main() -> None:
    with open("input", "r") as f:
        lines = f.readlines()

    frequency: dict[int, int] = {}
    best: list[int] = []
    for line in lines:
        num = int(line)
        frequency[num] = (frequency.get(num) or 0) + 1

        if len(best) < 3 and num not in best:
            best.append(num)
        elif num not in best:
            index = -1
            lowest_count = float("inf")
            for i, n in enumerate(best):
                if frequency[n] < lowest_count and n != num:
                    lowest_count = frequency[n]
                    index = i

            if lowest_count < frequency[num]:
                best[index] = num

    answer = 1
    for num in best:
        answer *= num

    print(answer)


if __name__ == "__main__":
    main()
