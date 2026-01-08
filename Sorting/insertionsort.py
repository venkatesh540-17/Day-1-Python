def insertion_sort(arr):
        for i in range(0,len(arr)-1):
            key = arr[i + 1]
            j=i
            while j>=0 and key<arr[j]:
                arr[j+1]=arr[j]
                j-=1
                arr[j+1]=key
        return arr
arr = [8, 3, 5, 2, 9]
print(insertion_sort(arr))
print(arr)