####smallest element in the array whereb elemenet>=X
##[1233456],x=2...then [233456]..then smalest elemnt is 2..then return its index
##uses binary search
def lowerbound(self,arr,target):
    low=0
    high=len(arr)-1
    while (low<=high):
        mid=(low+high)//2
        if(arr[mid]>=target):
            ans=mid
            high =mid-1
        else:
            low =mid+1
    return ans