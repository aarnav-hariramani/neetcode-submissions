class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        if len(nums1) < len(nums2):
            small = nums1
            big = nums2
        else:
            small = nums2
            big = nums1

        left = 0
        right = len(small)
        
        total_count = len(big) + len(small)
        left_count = (total_count + 1) // 2

        while left <= right:
            mid = (left + right) // 2
            big_count = left_count - mid

            if mid > 0:
                small_left = small[mid - 1]
            else:
                small_left = float('-inf')
            
            if mid < len(small):
                small_right = small[mid]
            else:
                small_right = float('inf')
            
            if big_count > 0:
                big_left = big[big_count - 1]
            else:
                big_left = float('-inf')
        
            if big_count < len(big):
                big_right = big[big_count]
            else:
                big_right = float('inf')
                
            if small_right < big_left:
                left = mid + 1

            elif small_left > big_right:
                right = mid - 1

            else:
                if total_count % 2 == 1:
                    return float(max(small_left, big_left))
                return (max(small_left, big_left) + min(small_right, big_right)) / 2



