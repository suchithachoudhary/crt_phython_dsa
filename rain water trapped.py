def trap(self,height: List[int] -> int):
    n=len(height) #4 2 0 3 2 5
    left =[0]*n   #4 4 4 4 4 5
    left[0]=height[0]
    for i in range(1,n):
        left[i]=max(left[i-1],height[i])
    right =[0]*n  #5 5 5 5 5 5
    right[n-1]=height[n-1]
    for i in range(n-2,-1,-1):
        right[i]=max(right[i+1],height[i])
    water_trapped = 0
    for i in range(0,n):# 0 2 4 1 2 0
        water_trapped+= min(left[i],right[i])-height[i]
    return water_trapped