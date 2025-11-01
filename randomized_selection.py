import random

def quickselect(arr, k):
    """Randomized Quickselect algorithm to find the k-th smallest element."""
    if len(arr) == 1:
        return arr[0]

    pivot = random.choice(arr)
    lows = [x for x in arr if x < pivot]
    highs = [x for x in arr if x > pivot]
    pivots = [x for x in arr if x == pivot]

    if k < len(lows):
        return quickselect(lows, k)
    elif k < len(lows) + len(pivots):
        return pivot
    else:
        return quickselect(highs, k - len(lows) - len(pivots))

if __name__ == "__main__":
    data = [10, 4, 5, 8, 6, 11, 26]
    k = 3
    print(f"{k+1}th smallest element:", quickselect(data, k))
