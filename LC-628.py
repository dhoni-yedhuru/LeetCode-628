class Solution:
    def maximumProduct(self, nums: List[int]) -> int:
        nums.sort()
        return max(nums[-1]*nums[-2]*nums[-3],nums[0]*nums[1]*nums[-1])

#Ippudu Max Antey Sort Chesi Last Three Chesi Count Lo Esthey Ayipothadhi(+,+,+)
#But Incases Minus Untey Rendu Minus Lu Untey It become Positive Kadha So We Get Big Num
#After Sorting We Take Only First Two And Max Last Element (-,-,+)
