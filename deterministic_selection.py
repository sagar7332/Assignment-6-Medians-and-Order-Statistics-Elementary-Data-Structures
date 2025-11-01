import math

def median_of_medians(arr, k):
    """Deterministic algorithm to find the k-th smallest element using Median of Medians."""
    if len(arr) <= 5:
        return sorted(arr)[k]

    # Divide array into groups of five and find medians
    sublists = [arr[i:i + 5] for i in range(0, len(arr), 5)]
    medians = [sorted(sublist)[len(sublist)//2] for sublist in sublists]

    # Recursively find the median of medians
    pivot = median_of_medians(medians, len(medians)//2)

    lows = [el for el in arr if el < pivot]
    highs = [el for el in arr if el > pivot]
    pivots = [el for el in arr if el == pivot]

    # Determine which partition contains the k-th element
    if k < len(lows):
        return median_of_medians(lows, k)
    elif k < len(lows) + len(pivots):
        return pivot
    else:
        return median_of_medians(highs, k - len(lows) - len(pivots))

if __name__ == "__main__":
    data = [12, 3, 5, 7, 19, 26, 4, 8, 15]
    k = 4
    print(f"{k+1}th smallest element:", median_of_medians(data, k))
