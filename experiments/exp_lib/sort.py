def default_swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]

def selection_sort(arr, swap_fn=default_swap):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j

        if min_idx != i:
            swap_fn(arr, i, min_idx)


def quicksort(arr, swap_fn=default_swap):
    def _partition(items, low, high):
        pivot = items[high]
        i = low - 1
        for j in range(low, high):
            if items[j] <= pivot:
                i += 1
                if i != j:
                    swap_fn(items, i, j)
        if i + 1 != high:
            swap_fn(items, i + 1, high)
        return i + 1

    def _sort(items, low, high):
        if low < high:
            pi = _partition(items, low, high)
            _sort(items, low, pi - 1)
            _sort(items, pi + 1, high)

    _sort(arr, 0, len(arr) - 1)