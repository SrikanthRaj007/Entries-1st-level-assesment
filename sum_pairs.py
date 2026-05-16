def sum_pairs(arr,target):
    seen = {} #to store the value and its variable
    for i in range(len(arr)):
        count = 0
        diff = target - arr[i]
        if diff in seen: # checks the seen for the value
            count = seen(arr(i))
            return [diff, arr[i]]
            count = count + 1
        else:
            seen(arr[i]) = count

arr = list(map(int,x.split()))
target = int(input())