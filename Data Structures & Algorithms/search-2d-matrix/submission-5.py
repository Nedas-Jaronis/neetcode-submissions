class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        foundRow = None

        for row in matrix:
            if row[0] <= target <= row[-1]:
                foundRow = row
                break
        
        if foundRow is None:
            return False
        
        left, right = 0, len(foundRow) - 1
        while left <= right:
            mid = (right + left) // 2
            if foundRow[mid] == target:
                return True
            if target > foundRow[mid]:
                left = mid + 1
            else:
                right = mid - 1
        
        return False