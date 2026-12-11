from pathlib import Path


def find_smallest(file):
    numbers = []
    smallest = 5000
    second_smallest = 5000
    third_smallest = 5000
    counter = 1
    try:
        with open(file, "r") as f:
            for line in f:
                line = line.strip()

                numbers.append(int(line))
    except FileNotFoundError:
        print(f"File not found: {file}")
        return None

    numbers.sort()
    smallest_number = 0
    second_smallest_number = 0
    third_smallest_number = 0

    for i in range(1, len(numbers)):
        if numbers[i] == numbers[i - 1]:
            counter += 1
        else:
            if counter < smallest:
                third_smallest_number = second_smallest_number
                third_smallest = second_smallest
                second_smallest_number = smallest_number
                second_smallest = smallest
                smallest = counter
                smallest_number = numbers[i - 1]
            elif counter < second_smallest:
                third_smallest = second_smallest
                third_smallest_number = second_smallest_number
                second_smallest = counter
                second_smallest_number = numbers[i - 1]
            elif counter < third_smallest:
                third_smallest = counter
                third_smallest_number = numbers[i - 1]
            counter = 1

    # This doesn't make a change for this excercise but it's a safety net if the input is different.
    if counter < smallest:
        third_smallest_number = second_smallest_number
        third_smallest = second_smallest
        second_smallest_number = smallest_number
        second_smallest = smallest
        smallest = counter
        smallest_number = numbers[-1]

    elif counter < second_smallest:
        third_smallest_number = second_smallest_number
        third_smallest = second_smallest
        second_smallest = counter
        second_smallest_number = numbers[-1]

    elif counter < third_smallest:
        third_smallest = counter
        third_smallest_number = numbers[-1]

    value = smallest_number * second_smallest_number * third_smallest_number

    return value


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input1.txt"
    print(find_smallest(file))
