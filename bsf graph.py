from collections import deque
def bfs(self,adj):
    vis=[0]*len(adj)
    start=0
    vis[start]=1
    ans=[]
    q=deque([start])
    while(len(q)>0):
        node=q.popleft()
        for i in adi[node]:
            if(vis[i]==0):
                vis[i]=1
                q.append(i)
        ans.append(node)
    return ans