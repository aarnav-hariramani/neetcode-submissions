class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        right = max(piles)
        left = 1
        output = right
        
        while left <= right:
            mid = (left + right) // 2
            hours = 0
            for value in piles:
                hours += -(-value // mid)

            if hours > h:
                left = mid + 1
            
            else:
                output = mid
                right = mid - 1
        return output
        