#merge sort
class Solution:
    def merge(self, arr, L, M, R):
        left,right=arr[L:M+1], arr[M+1:R+1]
        i,j,k = L, 0,0
        while j<len(left) and k<len(right):
            if left[j]<=right[k]:
                arr[i]=left[j]
                j+=1
            else:
                arr[i]=right[k]
                k+=1
            i+=1
        while j<len(left):
            arr[i]=left[j]
            i+=1
            j+=1
        while k<len(right):
            arr[i]=right[k]
            i+=1
            k+=1
        
    def mergeSort(self, arr, l, r):
        if l==r:
            return
        mid= (l+r)//2
        self.mergeSort(arr, l, mid)
        self.mergeSort(arr, mid+1, r)
        self.merge(arr, l, mid, r)
        return arr 

    def sortArray(self, nums: List[int]) -> List[int]:
        return self.mergeSort(nums,0,len(nums))