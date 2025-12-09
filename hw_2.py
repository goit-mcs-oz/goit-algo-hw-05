
# Завдання 2

def binary_search(arr, x):
    count = 0
    low = 0
    high = len(arr) - 1
    mid = 0

    while low <= high:
        count += 1

        mid = (high + low) // 2

        # якщо x більше за значення посередині списку, ігноруємо ліву половину
        if arr[mid] < x:
            low = mid + 1

        # якщо x менше за значення посередині списку, ігноруємо праву половину
        elif arr[mid] > x:
            high = mid - 1

        # інакше x присутній на позиції і повертаємо його
        else:
            return (count, arr[mid + 1 if mid + 1 < len(arr) - 1 else len(arr) - 1])

    # якщо елемент не знайдений
    return (count, -1)


arr = [2.1, 3.5, 4.2, 10.4, 40.8, 50.5, 70.7]
x = 70.7
result = binary_search(arr, x)
if result != -1:
    print(f"Element is present at index {result}")
else:
    print("Element is not present in array")
