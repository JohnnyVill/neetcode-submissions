class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        for arr in matrix:
            l = 0
            r = len(arr) - 1

            if arr[l] <= target and arr[r] >= target:
                while l <= r:
                    mid = l + (r - l) // 2

                    if arr[mid] == target:
                        return True
                    elif arr[mid] < target:
                        l = mid + 1
                    else:
                        r = mid - 1
            else:
                continue
        return False 