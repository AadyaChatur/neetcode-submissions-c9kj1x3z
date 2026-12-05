class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        max_length = 0

        for x in numbers:
            if x-1 in numbers:
                continue
            else:
                i = 0
                length = 0
                while x+i in numbers:
                    length += 1
                    i += 1
                
                max_length = max(max_length , length)
        return max_length