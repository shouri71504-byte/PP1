import sys

def main():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    n = int(input_data[0])
    k = int(input_data[1])
    arr = input_data[2:]

    # Handle cases where k is larger than array length n
    k %= n

    # Perform right rotation
    if k > 0:
        arr = arr[-k:] + arr[:-k]

    print(" ".join(arr))

main()
