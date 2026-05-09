def array_check_if_rotated_and_sorted(arr):
    breakpoint_ = -1
    for i in range(len(arr)):
        if arr[i] < arr[i+1]:
            continue
        else:
            breakpoint_ = i+1
            break
    sorted_arr = sorted(arr)

    if (arr[breakpoint_:] + arr[:breakpoint_]) == (sorted_arr):
        return True
    return False

            

arr = [3,4,5,6,1,2]

print(array_check_if_rotated_and_sorted(arr))
