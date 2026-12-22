class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        a=[]
        b=[]
        for i in range(len(nums1)):
            if i<m:
                a.append(nums1[i])
        for i in range(len(nums2)):
            if i<n:
                b.append(nums2[i])
        c=a+b
        c.sort()
        nums1[:]=c

        """
        Do not return anything, modify nums1 in-place instead.
        """
        