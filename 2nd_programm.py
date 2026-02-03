#given an array[].your task is to find the minimum and maximum elements in the array.

def find_min_max(arr):
    min_val = arr[0]
    max_val = arr[0]

    for i in range(1, len(arr)):
        if arr[i] < min_val:
            min_val = arr[i]
        if arr[i] > max_val:
            max_val = arr[i]

    return min_val, max_val


if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))

    min_val, max_val = find_min_max(arr)

    print("Minimum element:", min_val)
    print("Maximum element:", max_val)
