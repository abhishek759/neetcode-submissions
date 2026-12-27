class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2

        # Binary search on the smaller array
        if len(A) > len(B):
            A, B = B, A

        m = len(A)
        n = len(B)

        total = m + n 
        half = (total + 1) // 2 

        left = 0 
        right = m 

        while left <= right: 
            # Number of elements taken from each array
            i = (left + right) // 2 

            j = half - i 

            # Find the four boundary element 
            Aleft = A[i - 1] if i > 0 else float("-inf")
            Aright = A[i] if i < m else float("inf")

            Bleft = B[j - 1] if j > 0 else float("-inf")
            Bright = B[j] if j < n else float("inf")


            # Valid Partition 
            if Aleft <= Bright and Bleft <= Aright:

                # Odd total 
                if total % 2 == 1:
                    return float(max(Aleft, Bleft))

                # Even total 
                return (
                    max(Aleft, Bleft) + 
                    min(Aright, Bright)
                ) / 2


            # Too many elements from A
            elif Aleft > Bright:
                right = i - 1 


            # Too few elements from A
            else:
                left = i + 1








                
