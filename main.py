def insertion_sort(numbers):
    array = numbers.copy()

    for i in range(1, len(array)):
        key = array[i]
        j = i - 1

        while j >= 0 and array[j] > key:
            array[j + 1] = array[j]
            j -= 1

        array[j + 1] = key

    return array


def merge_sort(numbers):
    if len(numbers) <= 1:
        return numbers.copy()

    middle = len(numbers) // 2

    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1

    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def main():
    try:
        with open("date.txt", "r") as file:
            numbers_line = file.readline()
            algorithm_line = file.readline()

    except FileNotFoundError:
        print("Error: date.txt was not found.")
        return

    if numbers_line == "" or algorithm_line == "":
        print("Error: date.txt must contain two lines.")
        return

    
    try:
        numbers = [int(number) for number in numbers_line.split()]

        if not numbers:
            print("Error: no numbers were provided.")
            return

    except ValueError:
        print("Error: all values must be integers.")
        return

    algorithm = algorithm_line.strip()


    if algorithm.lower() == "insertion":
        result = insertion_sort(numbers)

    elif algorithm.lower() == "merge":
        result = merge_sort(numbers)

    else:
        print("Error: selected algorithm is not implemented.")
        return


    with open("date.txt", "w") as file:
        file.write(numbers_line.rstrip("\n") + "\n")
        file.write(algorithm + "\n")
        file.write(f"{algorithm}: {' '.join(map(str, result))}\n")

    print("Sorting completed successfully.")
    print(f"{algorithm}: {' '.join(map(str, result))}")
    
if __name__ == "__main__":
    main()
