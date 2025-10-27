from collections import deque
def rightView(self,root):
    q=deque([root])
    ans=[]
    while(len(q)>0):
        level=[]
        for i in range (len(q)):
            node=q.popleft()
            if(node.left):
                q.append(node.left)
            if(node.right):
                q.append(node.right)
            level.append(node.data)
        ans.append(level[-1])
    return ans