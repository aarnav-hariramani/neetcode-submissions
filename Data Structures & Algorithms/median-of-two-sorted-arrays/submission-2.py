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
            smaller_index = (left + right) // 2
            bigger_index = left_partition - smaller_index - 2

            if smaller_index >= 0:
                smaller_left = smaller_array[smaller_index]
            else:
                smaller_left = float('-inf')
            
            if smaller_index < len(smaller_array) - 1:
                smaller_right = smaller_right = smaller_array[smaller_index + 1]
            else:
                smaller_right = float('inf')
            
            if bigger_index >= 0:
                bigger_left = bigger_array[bigger_index]
            else:
                bigger_left = float('-inf')
            
            if bigger_index < len(bigger_array) - 1:
                bigger_right = bigger_array[bigger_index + 1]
            else:
                bigger_right = float('inf')

            if smaller_left > bigger_right:
                right = smaller_index - 1
            elif bigger_left > smaller_right:
                left = smaller_index + 1
            else:
                if total_length % 2 == 1:
                    median = float(min(smaller_right, bigger_right))
                else:
                    median = float((max(smaller_left, bigger_left) + min(smaller_right, bigger_right)) / 2)
                return median
        