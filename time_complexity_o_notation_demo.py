import time
import random
 
def has_duplicate_slow(data): # Quadratic Time
    """Compare every element to every other element."""
    for i in range(len(data)):
        for j in range(i+1, len(data)):
            if data[i] == data[j]:
                return True
    return False

def has_duplicate_nested(data):
    """Compare ever element to every other element. O(n²)"""
    for i in range(len(data)):
        for j in range(i+1, len(data)):
            if data[i] == data[j]:
                return True
    return False

# sorting is O(n log n) 
def has_duplicate_sort(data):
    """Sort first, then check neighbors. O(n log n)"""
    sorted_data = sorted(data) # sorting the data organizes duplicates next to eachother. O(n log n) - Python's sort
    for i in range(len(sorted_data) - 1):
        if sorted_data[i] == sorted_data[i+1]: # you just have to check if [i] and it's neighbor match eachother
            return True 
    return False

def has_duplicate_set(data): # Linear time. Dictionaries or set lookups are constant. 
    """Use a set - seen items are tracked for instant lookup."""
    seen = set()
    for item in data: # One pass through the data: O(n)
        if item in seen: # Set lookup: O(1)
            return True
        seen.add(item)  # Set lookup: O(1)
    return False

def benchmark(func, data):
    """Time how long a function takes."""
    start = time.time()
    func(data)
    end = time.time()
    return end - start

# Generate test data with no duplicates this is the worst case (must check everything)
sizes = [1000, 5000, 10000, 20000] 
print(f"{'n':>7} | {'Nested (n²)':>12} | {'Sort(n log n)':>14} | {'Set (n)':>10}")
print("-"*60)

for size in sizes: # Linear time
    data = list(range(size)) # No duplicates - forces full scan
    random.shuffle(data) # Randomize order
    
    t1 = benchmark(has_duplicate_nested, data)
    t2 = benchmark(has_duplicate_sort, data)
    t3 = benchmark(has_duplicate_set, data) 
    
    print(f"n={size:>6} | {t1:>10.4f}s | {t2:12.4}s | {t3:8.4}s") 