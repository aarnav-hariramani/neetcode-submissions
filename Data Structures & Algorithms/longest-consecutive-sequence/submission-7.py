class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        nums_set = set(nums)
        longest_length = 0

        for value in nums_set:
            length = 0

            if value - 1 in nums_set:
                continue
            
            while value in nums_set:
                value += 1
                length += 1

            longest_length = max(longest_length, length)

        return longest_length 