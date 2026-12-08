#lets use three pointers 
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        l,r=0,len(nums)-1
        i=0
        while i <= r:
            if nums[i]==0:
                nums[i],nums[l]=nums[l],nums[i]
                l+=1
                i+=1
            elif nums[i]==2:
                nums[r],nums[i]=nums[i],nums[r]
                r-=1
            else:
                i+=1

                
        

        