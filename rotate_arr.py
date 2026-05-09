

def rotate_array(arr, n):
    n = n%len(arr)
    
    rotated_arr = arr[n:] + arr[:n]
    return rotated_arr

arr = list(map(int, input().split()))
n = int(input())

print(rotate_array(arr, n))
