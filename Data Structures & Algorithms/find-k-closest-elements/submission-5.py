class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        m = len(arr)

        l, r = 0, m - 1

        while l <= r:
            mid = (l + r) // 2

            # if mid == m - 1 and arr[mid] >= x:
            #     break

            # if mid == 0 and arr[mid] >= x:
            #     break

            if arr[mid] <= x:
                l = mid + 1

            else:
                r = mid - 1


        # l is the first element greater than x
        lower = l - 1
        higher = l

        while lower >= 0 and higher < m and higher - lower - 1 < k:
            if abs(arr[lower] - x) < abs(arr[higher] - x):
                lower -= 1

            elif abs(arr[lower] - x) == abs(arr[higher] - x) and arr[lower] < arr[higher]:
                lower -=1 

            else:
                higher += 1

        print(lower, higher)

        if lower == -1:
            higher = k

        elif higher == m:
            lower = m - k - 1

        

        return arr[lower+1:higher]
