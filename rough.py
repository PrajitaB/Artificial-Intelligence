def remove_consecutive_zeros_ones(arr):
    if len(arr) < 2:
        return arr
    
    result = []
    i = 0
    while i < len(arr):
        if i + 1 < len(arr) and arr[i] == arr[i+1]:
            while i + 1 < len(arr) and arr[i] == arr[i+1]:
                i += 1
        else:
            result.append(arr[i])
        
        i += 1
    
    return result

# Example usage
examples = [
    [0, 0, 1, 1, 2, 3, 0, 0, 1, 1],
    [1, 1, 0, 0, 2, 2, 3, 3],
    [0, 1, 2, 3, 4],
    [1, 1, 1, 0, 0, 0, 2, 2, 2]
]

for example in examples:
    print(f"Original: {example}")
    print(f"Processed: {remove_consecutive_zeros_ones(example)}\n")