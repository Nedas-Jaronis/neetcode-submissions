class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        top, bot = 0, len(matrix) - 1
        foundRow = None
        while top <= bot:
            mid = (top + bot) // 2
            row = matrix[mid]
            if target < row[0]:
                bot = mid - 1
            elif target > row[-1]:
                top = mid + 1
            else:
                foundRow = matrix[mid]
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