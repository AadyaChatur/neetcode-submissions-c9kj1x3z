class Solution:
    def maxArea(self, heights: List[int]) -> int:

        max_amount = 0
        i , j = 0 , len(heights)-1
        while i <=j :
            height = min(heights[i] , heights[j])
            width = abs(j-i)
            amount = height*width
            max_amount = max(amount , max_amount)
            if heights[i] <= heights[j]:
                i += 1
            else:
                j -= 1
        return max_amount 