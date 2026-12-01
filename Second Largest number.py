def main():
    # Read line 1 (n) and line 2 (space-separated numbers)
    n = int(input())
    nums = [int(x) for x in input().split()]
    
    unique_nums = sorted(list(set(nums)))
    
    if len(unique_nums) < 2:
        print(-1)
    else:
        print(unique_nums[-2])

main()
