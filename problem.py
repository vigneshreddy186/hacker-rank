left rotation of an array

code :
def rotateLeft(d, arr):
    d = d % len(arr)
    return arr[d:] + arr[:d]


if __name__ == '__main__':
    first_multiple_input = input().split()

    n = int(first_multiple_input[0])
    d = int(first_multiple_input[1])

    arr = list(map(int, input().rstrip().split()))

    result = rotateLeft(d, arr)

    print(*result)


mark and toys:

code :
def maximumToys(prices, k):
    prices.sort()
    count = 0
    total = 0

    for price in prices:
        if total + price <= k:
            total += price
            count += 1
        else:
            break

    return count


# Input
n, k = map(int, input().split())
prices = list(map(int, input().split()))

print(maximumToys(prices, k))

mini - max sum :
 code:
def miniMaxSum(arr):
    total = sum(arr)
    minimum = total - max(arr)
    maximum = total - min(arr)

    print(minimum, maximum)


# Input
arr = list(map(int, input().split()))

miniMaxSum(arr)
