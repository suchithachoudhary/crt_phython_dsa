def dfs(self,adj):
    def DFS(node,adj,vis,ans):
        ans.append(node)
        for i in adj[node]:
            if(vis[i]==0):
                vis[i]=1
                DFS(i,adj,vis,ans)
    vis=[0]*len(adj)
    ans=[]
    start =0
    vis[start]=1
    DFS(start,adj,vis,ans)
    return ans