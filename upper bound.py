##smallest element in the array where element > x
def lowerbound(self,arr,target):
    low=0
    high=len(arr)-1
    while (low<=high):
        mid=(low+high)//2
        if(arr[mid]>target):
            ans=mid
            high =mid-1
        else:
            low =mid+1
    return ans