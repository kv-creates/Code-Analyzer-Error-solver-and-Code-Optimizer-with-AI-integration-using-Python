# Example Code Snippets for Testing

## Example 1: Simple Loop (O(n))
```python
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1
```

## Example 2: Nested Loops (O(n²))
```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
```

## Example 3: Triple Nested Loops (O(n³))
```python
def triple_nested(n):
    for i in range(n):
        for j in range(n):
            for k in range(n):
                print(i, j, k)
```

## Example 4: Code with Errors
```python
# This will trigger warnings
def inefficient_code():
    list = []  # Using 'list' as variable name
    for i in range(100):
        list.append(i)  # Appending in loop
    
    if 5 in [1, 2, 3, 4, 5]:  # Should use set
        print("Found")
```

## Example 5: Optimized Code
```python
def optimized_search(arr, target):
    # Using set for O(1) lookup
    lookup = set(arr)
    return target in lookup
```

## Example 6: Sorting (O(n log n))
```python
def quick_sort_example(arr):
    return sorted(arr)
```

## How to Use These Examples

1. Copy any example code
2. Paste into the DSA Code Analyzer
3. Click "Analyze" to see complexity and errors
4. Use "AI Fix" or "AI Optimize" for improvements
