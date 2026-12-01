# Step 1: Read n and the array of numbers
n = int(input())
arr = list(map(int, input().split()))

# Step 2: Build the prefix sum array
# prefix[i] holds the sum of the first i numbers
prefix = [0] * (n + 1)
for i in range(n):
    prefix[i + 1] = prefix[i] + arr[i]

# Step 3: Read number of queries
q = int(input())

# Step 4: Answer each query in O(1) time
for _ in range(q):
    l, r = map(int, input().split())
    # Range sum from l to r (1-based)
    print(prefix[r] - prefix[l - 1])
