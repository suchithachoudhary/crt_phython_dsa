def topView(self,root):
    q=deque([(root,0)])
    d={}
    while(len(q)>0):
        node,vertcal=q.popleft()
        if(node.left):
            q.append((node.left,vertical-1))
        if(node.right):
            q.append((node.right,vertical+1))
        if(vertical not in d):
            d[vertical]=node.data
    ans=[]
    for i in sorted(d):
        ans.append(d[i])
    return ans