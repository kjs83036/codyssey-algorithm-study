def count_even(numbers: list[int]) -> int:
    """정수 리스트에서 짝수의 개수를 반환한다."""
    count = 0
    for number in numbers:
        if number % 2 == 0:
            count += 1
    return count


if __name__ == "__main__":
    print(count_even([1, 2, 3, 4, 6]))
