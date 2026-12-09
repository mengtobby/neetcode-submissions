class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        # 1) find the correct row -> binary search the first index of each row
        l, r = 0, len(matrix) - 1

        while l <= r:

            mid = (l+r)//2

            if target >= matrix[mid][0] and target <= matrix[mid][-1]: #correct row

                # 2) gotta find the correct number within that row -> binary search that row
                m = 0
                n = len(matrix[mid]) - 1

                while m <= n:

                    rowmid = (m+n)//2
                    
                    if target < matrix[mid][rowmid]:
                        n = rowmid - 1
                    elif target > matrix[mid][rowmid]:
                        m = rowmid + 1
                    else:
                        return True

                return False

            elif target < matrix[mid][0]:
                r = mid - 1
            else:
                l = mid + 1

        return False


        
