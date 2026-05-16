# array = list(map(int,x.split()))
def second_largest(array):
    sorted_arr = sorted(array)
    for i in array:
        if array.count(i) == len(array):
            return -1
        else:
            continue
    return sorted_arr[len(array)-2]

array = list(map(int,x.split()))
second_largest(array)
