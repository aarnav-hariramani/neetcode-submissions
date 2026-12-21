class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left = 1 # can't have a 0 speed
        right = max(piles)
        eating_rate = right

        while left <= right:

            mid = (left + right) // 2
            hours_taken = 0

            for val in piles:
                hours_taken += -(-val // mid)

            if hours_taken > h:
                left = mid + 1
            
            else:
                eating_rate = mid
                right = mid - 1
        
        return eating_rate

