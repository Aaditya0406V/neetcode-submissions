class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        n = len(nums)
        arr = [0]*n
        i,j,k= 0,1,0
        while k<n:
            if nums[k] > 0:
                arr[i] = nums[k]
                i+=2
            if nums[k] < 0:
                arr[j] = nums[k]
                j+=2
            k+=1
        return arr