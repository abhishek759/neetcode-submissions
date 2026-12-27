class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left, right = 1, max(piles) 

        result = right 

        while left <= right: 
            mid = (left + right) // 2

            hours = 0 

            for pile in piles: 
                hours += math.ceil(pile / mid) 

            # Valid speed, try a slower speed 
            if hours <= h: 
                result = mid 
                right = mid - 1 

            # Too slow, try a faster speed 
            else: 
                left = mid + 1

        return result 
         
