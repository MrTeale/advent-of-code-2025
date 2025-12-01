def parse_input(filename):
    """Read and parse the input file."""
    with open(filename, 'r') as f:
        data = f.read().strip()
    return data


def part1(data):
    """Solve part 1."""
    pass


def part2(data):
    """Solve part 2."""
    pass


if __name__ == "__main__":
    # Read input
    data = parse_input("inputs/day1.txt")

    # Solve part 1
    result1 = part1(data)
    print(f"Part 1: {result1}")

    # Solve part 2
    result2 = part2(data)
    print(f"Part 2: {result2}")
