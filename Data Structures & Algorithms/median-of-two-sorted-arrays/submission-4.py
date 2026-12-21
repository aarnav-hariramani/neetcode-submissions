class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        
        if len(nums1) < len(nums2):
            smaller_array = nums1
            bigger_array = nums2
        else:
            smaller_array = nums2
            bigger_array = nums1
        
        total_length = len(smaller_array) + len(bigger_array)
        left_partition = total_length // 2

        left = 0
        right = len(smaller_array) - 1

        while True:

            # index of how many elements we take from small array, and big array
            small_index = (left + right) // 2
            big_index = left_partition - small_index - 2

            # to make sure that index cannot be greater than or equal to the last index of the list (you can take up the total amount of elements from one list) and the index cannot be less than 0 (you can take no less than 0 elements from a list)
            if small_index >= 0:
                small_left = smaller_array[small_index]
            else:
                small_left = float('-inf')
            
            if big_index >= 0:
                big_left = bigger_array[big_index]
            else:
                big_left = float('-inf')
            
            if small_index < len(smaller_array) - 1:
                small_right = smaller_array[small_index + 1]
            else:
                small_right = float('inf')
            
            if big_index < len(bigger_array) - 1:
                big_right = bigger_array[big_index + 1]
            else:
                big_right = float('inf')

            # actual binary search portion
            if small_left > big_right:  # took too much from left
                right = small_index - 1
            elif small_right < big_left: # took too much from right
                left = small_index + 1 
            else:
                if total_length % 2 == 1:
                    return float(min(small_right, big_right))
                else:
                    return ((max(small_left, big_left) + min(small_right, big_right)) / 2) 