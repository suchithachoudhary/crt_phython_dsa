#basically the lower bound
class Solution:
    def findCeil(self, arr, x):
        n=len(arr)
        low = 0 
        high = n-1 
        ans = len(arr)
        while(low<=high):
            mid = (low+high)//2 
            if(arr[mid]>=x): # 3>=5
                ans = mid 
                high = mid-1 
            else:
                low = mid+1 
        return ans 
        