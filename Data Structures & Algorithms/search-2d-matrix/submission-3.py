class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        left = 0
        right = len(matrix[0]) * len(matrix) - 1
        while left <= right:
            mid = (left + right) // 2
            midRow = mid // len(matrix[0])
            midCol = mid % len(matrix[0])
            if matrix[midRow][midCol] == target:
                return True
            elif matrix[midRow][midCol] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False
        