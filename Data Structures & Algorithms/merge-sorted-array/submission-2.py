class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        curr1 = m-1
        curr2 = n-1
        for i in range(n+m-1, -1, -1):
            if curr2 < 0:
                return
            elif curr1 < 0 or nums1[curr1] < nums2[curr2]:
                nums1[i] = nums2[curr2]
                curr2 -= 1
            else:
                nums1[i] = nums1[curr1]
                curr1 -= 1
            
        