from pathlib import Path


def find_largest(file):
    numbers = []
    largest = 0
    second_largest = 0
    third_largest = 0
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
    largest_number = 0
    second_largest_number = 0
    third_largest_number = 0

    for i in range(1, len(numbers)):
        if numbers[i] == numbers[i - 1]:
            counter += 1
        else:
            if counter > largest:
                third_largest_number = second_largest_number
                third_largest = second_largest
                second_largest_number = largest_number
                second_largest = largest
                largest = counter
                largest_number = numbers[i - 1]
            elif counter > second_largest:
                third_largest = second_largest
                third_largest_number = second_largest_number
                second_largest = counter
                second_largest_number = numbers[i - 1]
            elif counter > third_largest:
                third_largest = counter
                third_largest_number = numbers[i - 1]
            counter = 1

    # This doesn't make a change for this excercise but it's a safety net if the input is different.
    if counter > largest:
        third_largest_number = second_largest_number
        third_largest = second_largest
        second_largest_number = largest_number
        second_largest = largest
        largest = counter
        largest_number = numbers[-1]

    elif counter > second_largest:
        third_largest_number = second_largest_number
        third_largest = second_largest
        second_largest = counter
        second_largest_number = numbers[-1]

    elif counter > third_largest:
        third_largest = counter
        third_largest_number = numbers[-1]

    value = largest_number * second_largest_number * third_largest_number

    return value


if __name__ == "__main__":
    file = Path(__file__).parent.parent / "inputs" / "input1.txt"
    print(find_largest(file))
