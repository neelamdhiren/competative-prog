from bisect import bisect_left
def generate_subset_sums(arr):
    sums = []
    n = len(arr)
    for mask in range(1 << n):
        total = 0
        for i in range(n):
            if mask & (1 << i):
                total += arr[i]
        sums.append(total)
    return sums
def can_partition(arr):
    total_sum = sum(arr)
    if total_sum % 2 != 0:
        return False
    target = total_sum // 2
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]
    left_sums = generate_subset_sums(left)
    right_sums = generate_subset_sums(right)
    right_sums.sort()
    
    for s in left_sums:
        need = target - s
        idx = bisect_left(right_sums, need)
        if idx < len(right_sums) and right_sums[idx] == need:
            return True
    return False
T = int(input())
for _ in range(T):
    N = int(input())
    arr = list(map(int, input().split()))
    
    if can_partition(arr):
        print("YES")
    else:
        print("NO")
