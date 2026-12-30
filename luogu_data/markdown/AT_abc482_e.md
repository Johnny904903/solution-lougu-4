# AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 难度：提高+/省选−（difficulty=4）
- 标签：树的直径
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc482_e

## 题目描述

给定一棵有 $N$ 个顶点的树 $T$，顶点编号为 $1,2,\dots,N$。对于 $i=1,2,\dots,N-1$，第 $i$ 条边连接顶点 $u_i$ 和 $v_i$。

每个顶点都被涂上了一种颜色，其中顶点 $v$ 的颜色为 $C_v$。

请计算满足 $1 \leq u < v \leq N$ 且符合以下所有条件的整数对 $(u,v)$ 的数量。

- 顶点 $u$ 和 $v$ 的颜色相同。
- 连接顶点 $u$ 和 $v$ 的简单路径的长度等于树 $T$ 的直径。

路径的长度是指路径上的边数，树的直径是指树中最长简单路径的长度。

## 输入格式

从标准输入读入数据，格式如下：

> $N$  
> $u_1$ $v_1$  
> $u_2$ $v_2$  
> $\vdots$  
> $u_{N-1}$ $v_{N-1}$  
> $C_1$ $C_2$ $\dots$ $C_N$

## 输出格式

输出一个整数，表示满足条件的整数对的数量。

## 样例

### 样例输入 #1

```text
5
1 2
2 3
2 4
4 5
2 1 3 1 2
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
8
3 2
5 8
2 7
8 1
2 8
1 4
6 5
2 1 5 2 6 5 2 5
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
9
2 3
4 8
6 1
3 6
1 9
8 6
2 5
7 2
3 2 1 3 3 4 2 3 3
```

### 样例输出 #3

```text
2
```

## 提示

### 样例 1 说明

有 $1$ 个整数对满足条件，即 $(1,5)$。

### 样例 2 说明

有 $2$ 个整数对满足条件，分别是 $(3,6)$ 和 $(4,7)$。

### 样例 3 说明

有 $2$ 个整数对满足条件，分别是 $(4,5)$ 和 $(5,9)$。

### 数据范围

- $2 \leq N \leq 2 \times 10^5$。
- $1 \leq u_i, v_i \leq N$。
- 给定的图是一棵树。
- $1 \leq C_i \leq N$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：awa514（UID 1963337）
- 发布时间：2026-11-04 12:32
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/c9d8cv0t

应该是同档位最优秀的题目之一。

本题解为减少篇幅，省略了性质的证明，想知道为什么的可以自行搜索。

# 如何求树的直径？

我们可以任选一个点作为起点，找到离它最远的任意一个点，记为点 $A$；  
然后，以点 $A$ 为起点，找到离它最远的任意一个点，记为点 $B$，$A$ 和 $B$ 之间的路径长度即为树的直径。  
如果还要求直径的节点构成，只需要在搜索时再维护节点前驱，最后回溯即可。

# 情况一：树的直径为奇数

记树的直径为 $D$。

我们可以选出直径的中间边，即连接直径经过的第 $(D+1) \div 2$ 个和第 $(D+1) \div 2 + 1$ 节点的边。  
接着，将这条边暂时切断，把树分成两块，然后分别以这条边的两个端点为起点，找到所有距离它们 $\lfloor D \div 2 \rfloor$ 的点，组成两个点集。  
从这两个点集中分别选一个点，它们之间的距离总为 $\lfloor D \div 2 \rfloor \times 2 + 1 = D$，其中 $1$ 为暂时切断的那条边，恰好为树的直径。

对于每个颜色 $i$，分别计算两个点集中，颜色为 $i$ 的节点的数量，它们的乘积即为该颜色对应的组合数量。

# 情况二：树的直径为偶数

我们可以选出直径的中间点，即直径经过的第 $D \div 2 + 1$ 个点。  
接着，处理其每个子树中距离它 $D \div 2$ 的点，组成若干个点集。  
从这若干个点集中，选择两个不同的点集并分别从里面选一个点，它们之间的距离总为 $D \div 2 \times 2 = D$，恰好为树的直径。

对于每个颜色 $i$，计算这些点集中，颜色为 $i$ 的节点的数量之和；再分别计算这些点集中，颜色为 $i$ 的节点的数量的平方的和。用第一个值的平方减去第二个值，结果除以 $2$，即为该颜色对应的组合数量。  
其实就是所有点集中颜色为 $i$ 的节点的数量两两相乘的和。

如果看不懂求组合数量的方法，回想一下完全平方公式，体会这个方法的巧妙，~~不是我自己想到的~~。

---

码量较大，并且细节较多，但还是建议先自己完成框架。

:::success[代码]
```cpp
#include <iostream>
#include <map>
#include <queue>
#include <vector>

int main(){
    std::ios::sync_with_stdio(false);
    std::cin.tie(0),std::cout.tie(0);
    int N;
    std::cin>>N;
    std::vector<std::vector<int>> adj(N+1,std::vector<int>(0)); // 存树，无向图。
    for (int i=1;i<=N-1;i++){
        int u,v;
        std::cin>>u>>v;
        adj[u].push_back(v),adj[v].push_back(u);
    }
    std::vector<int> C(N+1);
    for (int i=1;i<=N;i++) std::cin>>C[i];
    
    // 找到离 1 最远的点，记为点 A。
    std::vector<int> dis_A(N+1,-1);
    std::queue<int> Q;
    dis_A[1]=0;
    Q.push(1);
    while (!Q.empty()){
        int cur=Q.front();
        Q.pop();
        for (int nxt:adj[cur]){
            if (!(~dis_A[nxt])){ // 等价于 if (dis_A[nxt]==-1)，位运算快了那么一丁点。
                dis_A[nxt]=dis_A[cur]+1;
                Q.push(nxt);
            }
        }
    }
    int A=1;
    for (int i=2;i<=N;i++){
        if (dis_A[A]<dis_A[i]) A=i;
    }
    
    // 找到离 A 最远的点，记为点 B，A 和 B 之间的路径长度即为树的直径。
    std::vector<int> pre(N+1); // 节点前驱，方便回溯路径。
    dis_A.assign(N+1,-1);
    dis_A[A]=0;
    Q.push(A);
    while (!Q.empty()){
        int cur=Q.front();
        Q.pop();
        for (int nxt:adj[cur]){
            if (!(~dis_A[nxt])){
                dis_A[nxt]=dis_A[cur]+1,pre[nxt]=cur;
                Q.push(nxt);
            }
        }
    }
    int B=1;
    for (int i=2;i<=N;i++){
        if (dis_A[B]<dis_A[i]) B=i;
    }
    int D=dis_A[B]; // 树的直径。
    
    std::vector<int> dis;
    long long ans=0;
    if (D%2){ // 树的直径为奇数，直径的中心是一条边。
        int mid=B; // 连接 mid 和 pre[mid] 的边为树的直径的中心边，下面就会将它暂时切断。
        for (int i=1;i<=D/2;i++) mid=pre[mid];
        std::vector<int> cnt_L(N+1,0);
        dis.assign(N+1,-1);
        dis[mid]=0;
        Q.push(mid);
        while (!Q.empty()){
            int cur=Q.front();
            Q.pop();
            for (int nxt:adj[cur]){
                if (nxt==pre[mid]) continue; // 树的直径的中心边被暂时切断。
                if (!(~dis[nxt])){
                    dis[nxt]=dis[cur]+1;
                    if (dis[nxt]==D/2) cnt_L[C[nxt]]++;
                    Q.push(nxt);
                }
            }
        }
        std::vector<int> cnt_R(N+1,0);
        dis.assign(N+1,-1);
        dis[pre[mid]]=0;
        Q.push(pre[mid]);
        while (!Q.empty()){
            int cur=Q.front();
            Q.pop();
            for (int nxt:adj[cur]){
                if (nxt==mid) continue; // 树的直径的中心边被暂时切断。
                if (!(~dis[nxt])){
                    dis[nxt]=dis[cur]+1;
                    if (dis[nxt]==D/2) cnt_R[C[nxt]]++;
                    Q.push(nxt);
                }
            }
        }
        if (N==2) cnt_L[C[1]]++,cnt_R[C[2]]++; // 特判不能少！其实语义应该是 D/2==0，只不过写成这样没啥区别。
        for (int i=1;i<=N;i++) ans+=1LL*cnt_L[i]*cnt_R[i];
    }else{ // 树的直径为偶数，中心是一个点。
        int mid=B; // mid 为树的直径的中心点，下面就会暂时将它阻塞。
        for (int i=1;i<=D/2;i++) mid=pre[mid];
        std::map<int,long long> sum,sqr; // 每种颜色在点集中的出现次数；每种颜色在每个点集中的出现次数的平方的和。
        dis.assign(N+1,-1);
        std::vector<int> vis(N+1,0);
        int tick=0; // 时间戳，防止多次 vis.assign(N+1,0); 导致超时。
        for (int bgn:adj[mid]){ // 遍历 mid 的每个子树。
            std::map<int,long long> col; // 该子树的点集中每种颜色的出现次数。
            vis[bgn]=++tick;
            dis[bgn]=1; // 这点坑调了半个小时，bgn 跟 mid 的距离为 1，相信大家不会像作者一样蒟蒻。
            Q.push(bgn);
            while (!Q.empty()){
                int cur=Q.front();
                Q.pop();
                if (dis[cur]==D/2) col[C[cur]]++; // 注意这里的标记顺序跟上面不一样，bgn 也应该计算贡献。
                for (int nxt:adj[cur]){
                    if (nxt==mid) continue; // 禁止跨越子树。
                    if (vis[nxt]!=tick){
                        vis[nxt]=tick,dis[nxt]=dis[cur]+1;
                        Q.push(nxt);
                    }
                }
            }
            for (auto &P:col) sum[P.first]+=P.second,sqr[P.first]+=P.second*P.second; // 合并信息。
        }
        for (auto &P:sum) ans+=(P.second*P.second-sqr[P.first])/2;
    }
    std::cout<<ans<<std::endl;
    return 0; // 总结：极具思维美感的好题！
}
```
:::

---

### 题解 2：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：ShanLing（UID 566353）
- 发布时间：2026-11-04 17:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/03akfsq0

题目链接：[AtCoder](https://atcoder.jp/contests/abc482/tasks/abc482_e) [洛谷](https://www.luogu.com.cn/problem/AT_abc482_e)

[更差的阅读体验](https://www.cnblogs.com/shanliing/p/23550333)

## 思路

直接做需要对直径长度的奇偶性分讨，比较麻烦，可以把原树的每条边表示成一个新点连接两个点，这样就能保证直径有奇数个点。

根据直径的性质，随便找一条直径，它的中点一定是任意一个直径的中点。把这个中点设为根，依次找它的每个子树下能作为直径端点的叶子，开一个桶存每一种颜色的出现次数，对每个子树的能作为直径端点的叶子，把它们和之前子树中相同颜色的叶子匹配，再扔到桶里去就行。

时间复杂度 $O(n)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define pii pair<int,int>
#define ll long long
const int N=4e5+5,P=1e9+7;

int n,dep[N],c[N],fa[N],bk[N],h;
vector<int> e[N],p;

void add(int x,int y)
{
    e[x].push_back(y);
    e[y].push_back(x);
}

void dfs1(int x)
{
    for(int y:e[x])
        if(y!=fa[x])
        {
            fa[y]=x;
            dep[y]=dep[x]+1;
            dfs1(y);
        }
}

void dfs2(int x)
{
    dep[x]=dep[fa[x]]+1;
    if(dep[x]==h)
        p.push_back(c[x]);
    for(int y:e[x])
        if(y!=fa[x])
        {
            fa[y]=x;
            dfs2(y);
        }
}

signed main()
{
    scanf("%d",&n);
    for(int i=1;i<n;i++)
    {
        int x,y;
        scanf("%d%d",&x,&y);
        add(x,n+i);
        add(y,n+i);
    }
    for(int i=1;i<=n;i++)
        scanf("%d",&c[i]);
    if(n==2)
    {
        printf("%d",int(c[1]==c[2]));
        return 0;
    }
    n=n*2-1;
    dfs1(1);
    int x=1;
    for(int i=2;i<=n;i++)
        if(dep[i]>dep[x])
            x=i;
    dep[x]=fa[x]=0;
    dfs1(x);
    x=1;
    for(int i=2;i<=n;i++)
        if(dep[i]>dep[x])
            x=i;
    h=dep[x]/2;
    while(dep[x]>h)
        x=fa[x];
    ll ans=0;
    dep[x]=0;
    for(int y:e[x])
    {
        p.clear();
        fa[y]=x;
        dfs2(y);
        for(int v:p)
            ans+=bk[v];
        for(int v:p)
            bk[v]++;
    }
    printf("%lld",ans);
    return 0;
}
```

---

### 题解 3：ABC482E ！？板板？！4

- 作者：hlw7902（UID 970712）
- 发布时间：2026-11-02 19:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xl2lz5ij

:::info[笑点解析]
！？板板？！系列已经是第四代了。出到第四代，在座的 ABC 都有责任。
:::

场外选手口胡题解。提供一种~~大炮打蚊子但是~~不用动脑子的点分治做法。

注意到题目让求长度为某个值，并且两端相同的路径的个数，一眼点分治。
:::info[点分治简介]
每次分治的时候选取树上的一个连通块，先找这个连通块的重心，再以重心为根计算所有过重心的路径的信息，然后递归分治。

假如当前连通块大小为 $n$，则显然删除其重心 $rt$ 之后，分裂出来的各连通块大小均不超过 $\frac{n}{2}$，所以分治本身复杂度为 $\Omicron(N\log N)$。
:::
因为还要维护一个颜色，所以用 map 存一个 pair $(x,y)$，就是维护距离重心路径长度为 $x$，且节点颜色为 $y$ 的路径数。每次分治前别忘了清空 map。

复杂度 $\Omicron(N\log ^2 N)$，实测能过。
:::success[[Submission](https://atcoder.jp/contests/abc482/submissions/80538436) & Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
const int N=2e5+10;
map<pii,int> mp;
int mn,n,a[N],siz[N],vis[N],rt,totsiz,ans,sp,far;
vector<int> vec[N];
void getrt(int u,int fa){
	int mx=0;siz[u]=1;
	for(int v:vec[u]){
		if(v==fa||vis[v])continue;
		getrt(v,u);
		mx=max(mx,siz[v]);siz[u]+=siz[v];
	}mx=max(mx,totsiz-siz[u]);
	if(mx<mn)mn=mx,rt=u;
}
void dfs0(int u,int fa,int stp){
	if(stp>sp)sp=stp,far=u;
	for(int v:vec[u]){
		if(v==fa)continue;
		dfs0(v,u,stp+1);
	}
}
void dfs1(int u,int fa,int stp){
	if(stp>sp)return;
	ans+=mp[{a[u],sp-stp}];
	for(int v:vec[u]){
		if(v==fa||vis[v])continue;
		dfs1(v,u,stp+1);
	}
}
void dfs2(int u,int fa,int stp){
	if(stp>sp)return;
	mp[{a[u],stp}]++;
	for(int v:vec[u]){
		if(v==fa||vis[v])continue;
		dfs2(v,u,stp+1);
	}
}
void solve(int u){
	mp.clear();mp[{a[u],0}]=1;
	for(int v:vec[u]){
		if(vis[v])continue;
		dfs1(v,u,1);
		dfs2(v,u,1);
	}
}
void dei(int u){
	vis[u]=1;solve(u);
	int presiz=totsiz;
	for(int v:vec[u]){
		if(vis[v])continue;
		if(siz[v]<siz[u])totsiz=siz[v];
		else totsiz=presiz-siz[u];
		mn=1e9;getrt(v,u);
		dei(rt);
	}
}
signed main(){
	cin>>n;
	for(int i=1,u,v;i<n;i++){
		cin>>u>>v;
		vec[u].push_back(v);
		vec[v].push_back(u);
	}
	for(int i=1;i<=n;i++)cin>>a[i];
	dfs0(1,0,0);
	dfs0(far,0,0);
	totsiz=n,mn=1e9;getrt(1,0);
	dei(rt);
	cout<<ans;
	return 0;
}


```
:::

---

### 题解 4：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：tai_chi（UID 781046）
- 发布时间：2026-11-04 00:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b6d85j0m

树的基本性质忘干净了导致的。

### 题意

给定一棵树，每个节点都被涂上了一种颜色 $C_i$。

求满足以下条件的整数对 $(u,v)$（$1 \le u < v \le N$）的个数。

- 节点 $u$ 和 $v$ 的颜色相同。
- 连接节点 $u$ 和 $v$ 的简单路径的长度等于树的直径。

$2 \le N \le 2 \times 10^5$。

### 分析

先来回顾几条树的中心的基本性质。

- 树的中心是到所有其他节点的最大距离最小的节点；
- 树的中心有一个或两个，如果为两个，则这两个节点通过一条边相连；
- 树的直径经过每一个树的中心；
- 若树的直径为奇数，则树的中心有两个，且在直径的中点两边；
- 若树的直径为偶数，则树的中心有一个，且在直径的中点处。

树的中心和树的直径可以通过 DFS 求得。

我们希望对端点颜色相同的直径计数，可以先把中心拎出来作为根，再考虑每一个子树。不妨记直径为 $D$。

**$D$ 为偶数**：令 $h=\frac{D}{2}$。同一棵子树内不产生直径，只需考虑不同子树内的两个深度 $h$ 的点。依次 DFS 每个子树，设当前子树中颜色为 $c$、深度为 $h$ 的点有 $s_c$ 个、已处理的子树中颜色为 $c$、深度为 $h$ 的点有 $cnt_c$ 个，新增贡献为 $\sum_c cnt_c\cdot s_c$，再把 $s_c$ 统计进 $cnt_c$，可以做到不重不漏。

**$D$ 为奇数**：两个中心相邻，设 $h=\frac{D-1}{2}$。直径端点必分居两侧，且到本侧中心的距离恰为 $h$。只需分别统计两侧颜色为 $c$、深度 $h$ 的点数 $A_c,B_c$，答案为 $\sum_c A_cB_c$。

还要注意特判一个细节，$N=2$ 的时候中心就是直径的端点。

时空复杂度 $O(N)$。

[code](https://atcoder.jp/contests/abc482/submissions/80583137)

---

### 题解 5：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：Subway_hub（UID 1032797）
- 发布时间：2026-11-02 20:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/99uqsxrf

思路挺一眼的，但我的做法代码是不是写的太劣了。。。

考虑先求直径，有个显然的结论，多条直径都交于中心点或者中心边，然后就分讨：

* $len$ 为偶数，半径为 $R=\frac{len}{2}$，此时为中心点，令其为 $c$。然后以 $c$ 为根，先记录所有距离 $c$ 长度为 $R$ 颜色及其个数，记颜色 $i$ 个数为 $tot_i$，当前答案为 $\frac{tot_i\times (tot_i-1)}{2}$。再减掉相同子树的重复贡献即可。
* $len$ 为奇数，半径为 $R=\frac{len-1}{2}$，此时为中心边，令两端点为 $u$ 和 $v$，然后按照上面方法得出 $u$ 和 $v$ 子树的 $tot1_i$ 和 $tot2_i$，此时就两边答案乘法原理即可，$Ans=\sum tot1_i \times tot2_i$。

代码挺 ~~【数据删除】~~ 的。。。

```cpp
    constexpr int N = 2e5 + 5;
    int n;
    bool vis[N];
    struct Node{
    	int to, nxt;
	}e[N << 1];
	int head[N], cnt;
	void add(int u, int v) {
		e[++ cnt] = {v, head[u]};
		head[u] = cnt;
	}
	int f[N], id;
	int from[N], C[N];
	void dfs(int u, int fa) {
		for (int i = head[u]; i; i = e[i].nxt) {
			int v = e[i].to;
			if (v == fa) continue;
			f[v] = f[u] + 1;
			if (f[v] > f[id]) {
				id = v;
			}
			from[v] = u;
			dfs(v, u);
		}
	}
	int tot[N], r, c;
	vec<int> col;
	void dfs2(int u, int fa, int d) {
		if (d == r) {
			++tot[C[u]];
			col.pb(C[u]);
			return ;
		}
		for (int i = head[u]; i; i = e[i].nxt) {
			int v = e[i].to;
			if (v == fa) continue;
			dfs2(v, u, d + 1);
		}
	}
	int Cnt[N];
	void dfs3(int u, int fa, int d) {
		if (d == r - 1) {
			++Cnt[C[u]];
			col.pb(C[u]);
			return ;
		}
		for (int i = head[u]; i; i = e[i].nxt) {
			int v = e[i].to;
			if (v == fa) continue;
			dfs3(v, u, d + 1);
		}
	}
	int c1[N], c2[N];
	void dfs4(int u, int fa, int d, int id) {
		if (d == r) {
			if (id == 1) ++c1[C[u]];
			else ++c2[C[u]];
			col.pb(C[u]);
			return ;
		}
		for (int i = head[u]; i; i = e[i].nxt) {
			int v = e[i].to;
			if (v == fa) continue;
			dfs4(v, u, d + 1, id);
		}
	}
    void Main() {
    	n = read();
    	for (int i = 1; i < n; ++i) {
    		int u = read(), v = read();
    		add(u, v), add(v, u);
		}
		col.reserve(n + 5);
		for (int i = 1; i <= n; ++i) C[i] = read();
		dfs(1, 0);
		f[id] = 0, from[id] = 0;
		dfs(id, 0);
		int ma = f[id];
		vec<int> path; path.reserve(n + 5);
		path.pb(-1);
		while (id != 0) {
			path.pb(id);
			id = from[id];
		}
		int m = path.size() - 1;
		if (ma % 2 == 0) {
			c = path[(m + 1) / 2], r = ma / 2;
			dfs2(c, 0, 0);
			ll ans = 0;
			for (int i : col) {
				if (!vis[i]) {
					ans += 1ll * tot[i] * (tot[i] - 1) / 2;
					vis[i] = true;
				}
			}
			for (int i : col) vis[i] = false;
			col.clear();
			for (int i = head[c]; i; i = e[i].nxt) {
				int son = e[i].to;
				dfs3(son, c, 0);
				for (int j : col) {
					if (!vis[j]) {
						ans -= 1ll * Cnt[j] * (Cnt[j] - 1) / 2, Cnt[j] = 0;
						vis[j] = true;
					}
				}
				for (int j : col) vis[j] = false; 
				col.clear();
			}
			cout << ans << endl;
		}else {
			int u = path[m / 2], v = path[m / 2 + 1];
			r = (ma - 1) / 2;
			dfs4(u, v, 0, 1), dfs4(v, u, 0, 2);
			ll ans = 0;
			for (int i : col) {
				if (!vis[i]) {
					ans += 1ll * c1[i] * c2[i];
					vis[i] = true;
				}
			}
			for (int i : col) vis[i] = false;
			col.clear();
			cout << ans << endl;
		}
    }
```

---

### 题解 6：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：Luo_Huanqi（UID 1356326）
- 发布时间：2026-11-02 16:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/26daxxzn

竞选最堂解法。该思路仅供思考，标准做法应该是选取直径的中点。

边权非负时，所有直径相交于一段路径，我们可以尝试取任意一个交点为根来统计，具体的，如果一个点被所有直径覆盖，那么这个点一定是交点，可以等价于**该点被直径覆盖的次数最大**，用换根 DP 求出所有点被覆盖的次数即可。

### DP 部分

首先可以一次 DFS 求出某条直径的一端，以它为根进行 DP，设 $f_u$ 表示从 $u$ 到某个叶子节点的最长路径，$g_u$ 表示到叶子节点路径为 $f_u$ 的方案数。转移：

$$
f_u = \max_{v \in \text{son(u)}}(f_v + 1) \\

g_u = \sum_{v \in \text{son(u)}} g_v [f_v + 1 = f_u]
$$

其中，$v \in \text{son}(u)$ 表示 $v$ 是 $u$ 的子节点，$[x]$ 指艾弗森括号，当括号内的值为真值为 $1$。**下文的 $v$ 和 $p$ 未标注时默认为子节点**。

其次，我们讨论跨过 $u$ 的直径端点位于 $u$ 子树内的情况，以下设树的直径长度为 $L$：

- 当满足 $f_v + 1 = f_u$ 的子节点不少于两个，且 $2f_u = L$：覆盖数为 $g_u^2 - \sum (g_v^2 [f_v + 1 = f_u])$；
- 当满足 $f_v + 1 = f_u$ 的子节点只有一个：设那个子节点为 $p$，覆盖数为 $\sum_{v \neq p} (g_vg_p [f_v + 1 + f_u = L])$。

我们还要求解直径一端在 $u$ 子树外的情况，考虑换根，设 $d_u$ 表示点 $u$ 到根节点的边数，由于当前根节点是某个直径的一端，所以点 $u$ 可能被**所有**直径覆盖仅当 $d_u + f_u = L$，类似的，我们可以对 $u$ 子树外的点到 $u$ 的路径计数，要求路径长度等于 $d_u$，具体的，设 $t_u$ 表示这种路径的方案数，当递归 $u \to v$ 时，令 $t_v \gets t_u + \sum_{p \neq v} (g_p[f_p + 1 = d_u])$ 即可。

### 统计答案

通过上述 DP 求解覆盖数后，重新令根节点为覆盖数最大的点 $r$，重新求解一遍 $d_u$，设 $w = \max d_u$，可以发现有以下几种情况：

- $r$ 有至少两个子节点满足子树最大深度等于 $w$：把这些子树拿出来，对所有深度最深的叶子节点跨过 $r$ 点的路径计数即可。
- $r$ 只有一个子节点满足子树最大深度等于 $w$：把那棵子树拿出来，对于一个 $d_p = w$ 的点 $p$，将其和其他子树内所有 $d_v + w = L$ 的节点 $v$ 进行统计即可。
- $r$ 是某条直径的一端：由 $r$ 的构造，只需对 $r$ 的子树和 $r$ 进行统计即可。

因为 $1 \le C_i \le N$，使用数组优化统计可以做到时间复杂度为 $O(N)$。

参考实现：https://atcoder.jp/contests/abc482/submissions/80558898

---

### 题解 7：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：tZEROちゃん（UID 219791）
- 发布时间：2026-11-01 17:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qzjnkucr

> 给一棵包含 $N$ 个节点的树，每个节点有一个颜色 $C_i$。
> 求树上满足以下两个条件的点对 $(u, v)$ 的数量：
> 1. $C_u = C_v$。
> 2. $u$ 到 $v$ 的简单路径长度恰好等于这棵树的直径。

根据树的直径的性质，我们知道，任意一条直径都必过同一个中心，如果直径是偶数，那么直径的中点的顶点就是树的中心，如果直径是奇数，那么直径的中点就会落在一条边上。虽然直径并不唯一，但中心是唯一的。我们可以先求出这个中心点，再去找符合题意的点对。

关于如何求树的直径，可以参考对应模板题，简而言之就是先任意选一点开始跑 bfs，记录该点到各点的距离，找到最远的一个点 $u$，再从 $u$ 开始跑 bfs，找到离它最远的点 $v$，那么 $u$ 和 $v$ 之间的距离就等于树的直径，记作 $d$。同时，为了找到中心，我们 bfs 的过程中，记录每一个节点的前驱节点，在第二次 bfs 之后，利用记录的前驱节点往回跳 $\lfloor\dfrac{d}{2}\rfloor$ 次，我们把跳到的地方叫做 $cet$，那么中心点就是 $cet$，中心边就是 $cet$ 与其前驱节点连成的边。

在此之后，我们根据直径的奇偶性进行分类讨论：

- 如果直径是偶数：

  考虑中心点上的每一个分支，对于每一个分支，我们都统计它距离中心的 $\dfrac{d}{2}$ 处的节点颜色，最后再利用排列组合计算种数即可。但是，如果一种颜色在一个分支里多次出现，它们之间的长度是必然小于树的直径的，因此，在遍历每一个分支的过程中，我们也要记录分支内部的组合数，并在最终答案中减掉他们。

- 如果直径是奇数：

  此时中心是一条边，端点分别是 $cet$ 和它的前驱节点。合法的点对必然在中心边两侧，距离也就等于树的直径。所以这里就不用像偶数那里一样额外的减掉了。我们分别从中心边的两端出发，不跨越中心边进行 bfs，统计两侧距离各自端点 $\lfloor\dfrac{d}{2}\rfloor$ 的节点颜色。若一边颜色为 $c$ 的节点有 $x$ 个，另一边有 $y$ 个，那它们组成的合法点对就是 $xy$ 个。这个可以直接用 `std::map` 统计。

::::info[参考代码]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
const int N = 2e5 + 10;
int dis[N], col[N], pre[N];
vector<int> G[N];
int n, U, V, zj;

int bfs(int x, int &g) {
  queue<int> q;
  q.push(x);
  fill(dis, dis + n + 1, -1);
  fill(pre, pre + n + 1, -1);
  dis[x] = 0;
  while (q.size()) {
    int u = q.front();
    q.pop();
    for (auto v : G[u]) {
      if (dis[v] == -1) {
        dis[v] = dis[u] + 1;
        pre[v] = u;
        q.push(v);
      }
    }
  }
  int d = 0;
  for (int i = 1; i <= n; ++i) {
    if (dis[i] > d) {
      d = dis[i];
      g = i;
    }
  }
  return d;
}

struct Node {
  int u, p, d;
};

vector<int> bfs2(int u, int p, int d, int bj) {
  vector<int> ans;
  queue<Node> q;
  q.push({u, p, d});
  while (q.size()) {
    auto u = q.front(); q.pop();
    if (u.d == bj) {
      ans.push_back(col[u.u]);
    }
    else {
      for (auto &v : G[u.u]) {
        if (v != u.p) {
          q.push({v, u.u, u.d + 1});
        }
      } 
    }
  }
  return ans;
}
signed main() {
  cin >> n;
  
  for (int i = 1; i < n; ++i) {
    int u, v; cin >> u >> v;
    G[u].push_back(v);
    G[v].push_back(u);
  }
  for (int i = 1; i <= n; ++i) {
    cin >> col[i];
  }
  bfs(1, U);
  zj = bfs(U, V);
  int cet = V;
  for (int i = 1; i <= zj / 2; ++i) {
    cet = pre[cet];
  }
  int ans = 0;
  if (!(zj % 2)) 
    int bj = zj / 2;
    vector<int> allcol;
    for (auto v : G[cet]) {
      vector<int> curcol = bfs2(v, cet, 1, bj);
      sort(curcol.begin(), curcol.end());
      for (int i = 0; i < curcol.size(); ) {
        int j = i;
        for (; j < curcol.size() && curcol[i] == curcol[j]; ++j);
        ans -= (j - i) * (j - i - 1) / 2;
        i = j;
      }
      for (auto c : curcol) {
        allcol.push_back(c);
      }
    }
    sort(allcol.begin(), allcol.end());
    for (int i = 0; i < allcol.size(); ) {
      int j = i;
      for (; j < allcol.size() && allcol[i] == allcol[j]; ++j);
      ans += (j - i) * (j - i - 1) / 2;
      i = j;
    }
    cout << ans;
  }
  else {
    int cet2 = pre[cet];
    int bj = (zj - 1) / 2;
    vector<int> allcol1 = bfs2(cet, cet2, 0, bj), allcol2 = bfs2(cet2, cet, 0, bj);
    map<int, int> cnt1, cnt2;
    for (auto &x : allcol1) cnt1[x]++;
    for (auto &x : allcol2) cnt2[x]++;
    for (auto &x : cnt1) {
      ans += x.second * cnt2[x.first];
    }
    cout << ans;
  }
}
```
::::

---

### 题解 8：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：WangMouHongKe（UID 1277129）
- 发布时间：2026-12-12 13:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xq5kfyc1

## 虚树（板子）做法
我们先求出树的直径，然后对于各个颜色，建出同色点的虚树，接着在虚树上 DP 计算。DP 时就像求树的直径一样维护最大值与次大值，这里不同的是要维护方案数。

```
#include <iostream>
#include <vector>
#include <algorithm>
using ll = long long;
using namespace std;
ll ans;
vector<int> g[200005],col[200005];
vector<pair<int,int> > vg[200005];
int n,u,v,cl[200005],dfn[200005],tot,dp[200005],cnt[200005],far,len,dep[200005],fa[25][200005],C;
void init(int u,int f){
	dfn[u] = ++tot;
	dep[u] = dep[f] + 1;
	fa[0][u] = f;
	for (int i = 1;i < 20;++i) fa[i][u] = fa[i - 1][fa[i - 1][u]];
	for (auto v:g[u]) if (v != f) init(v,u);
}
void dfs(int u,int f,int dis){
	if (len <= dis){
		len = dis;
		far = u;
	}
	for (auto v:g[u]) if (v != f) dfs(v,u,dis + 1);
}
int lca(int u,int v){
	if (dep[u] < dep[v]) swap(u,v);
	for (int i = 19;~i;--i)
		if (dep[fa[i][u]] >= dep[v])
			u = fa[i][u];
	if (u == v) return v;
	for (int i = 19;~i;--i)
		if (fa[i][u] != fa[i][v]){
			u = fa[i][u];
			v = fa[i][v];
		}
	return fa[0][u];
}
bool cmp(int x,int y){
	return dfn[x] < dfn[y];
}
void dfs2(int u){
	int max1 = 0,max2 = 0,cnt1 = 1,cnt2 = 0;
//	cerr << 111 << endl;
	for (auto vv:vg[u]){
//		if (v == u) continue;
		int v = vv.first,w = vv.second;
		dfs2(v);
//		cerr << u << " -> " << v << " as " << w << endl;
		dp[v] += w;
		if (dp[v] > max1){
			max2 = max1;
			cnt2 = cnt1;
			cnt1 = cnt[v];
			max1 = dp[v];
		} else if (dp[v] == max1){
			cnt1 += cnt[v];
		} else if (dp[v] > max2){
			max2 = dp[v];
			cnt2 = cnt[v];
			//cerr << "---" << cnt2 << endl;
		} else if (dp[v] == max2){
			cnt2 += cnt[v];
		}
//		dp[v] = 0;
	}
	dp[u] = max1;
	cnt[u] = cnt1;
	//cerr << u << " : " << max1 + max2 << ' ' << cnt1 << " " << cnt2 << ' ';
	{
		if (C == cl[u] && max1 == len) ans += cnt1;
		else if (cnt1 > 1 && max1 * 2 == len){
			ll tmp = 1ll * cnt1 * cnt1;
//			ans += 
			for (auto v:vg[u])
				if (dp[v.first] == max1) tmp -= 1ll * cnt[v.first] * cnt[v.first];
			ans += tmp >> 1;
		}
		else if (max1 + max2 == len){
			ans += 1ll * cnt1 * cnt2;
		}
	}
	//cerr << ans << endl;
//	dp[u] = 1;
	vg[u].clear();
}
void solve(int c){
	C = c;
	//cerr << "color " << c << ":\n";
	if (col[c].size() == 1 || col[c].empty()) return;
	sort(col[c].begin(),col[c].end(),cmp);
	int now = col[c].size();
	for (int i = 1;i < now;++i)
		col[c].emplace_back(lca(col[c][i - 1],col[c][i]));
	sort(col[c].begin(),col[c].end(),cmp);
	now = unique(col[c].begin(),col[c].end()) - col[c].begin();
	int rt = col[c][0];
	for (int i = 1;i < now;++i){
		int u = lca(col[c][i],col[c][i - 1]),v = col[c][i];
		if (u != v) vg[u].emplace_back(make_pair(v,- dep[u] + dep[v]));
		rt = lca(rt,col[c][i]);
	}
	int u = lca(col[c][0],col[c][1]),v = col[c][0];
	if (u != v) vg[u].emplace_back(make_pair(v,- dep[u] + dep[v]));
//	exit(1);
	dfs2(rt);
//	dp[rt] = 0;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin >> n;
	for (int i = 1;i < n;++i){
		cin >> u >> v;
		g[u].emplace_back(v);
		g[v].emplace_back(u);
	}
	init(1,0);
	dfs(1,0,0);
	len = 0;
	dfs(far,0,0);
	for (int i = 1;i <= n;++i){
		cin >> cl[i];
		col[cl[i]].emplace_back(i);
	}
	//////////cerr << len << endl;
	for (int i = 1;i <= n;++i) solve(i);
	cout << ans;
	return 0;
}
```

---

### 题解 9：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：wht_1218（UID 1065052）
- 发布时间：2026-11-15 15:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vzo4u4x2

题意即求首尾端点编号不同颜色相同的直径数。

考虑从树的中心入手，因为每条直径过中心。

::::info[直径点数是偶数]

则树的中心是一条边 $(u,v)$，所有直径都过 $u$ 点和 $v$ 点。问题等价于求 $u$ 部分连通块中 $u\rightarrow x$ 且 $x$ 是以 $u$ 为根的叶子的 $x$ 个数。

设 $cnt_i$ 为颜色为 $i$ 的叶子数。则求出两侧连通块的 $cnt_i$ 后相乘即可。

时间复杂度线性。
::::

::::info[直径点数是奇数]

则树的中心是一个点 $u$，所有直径都过 $u$ 点。问题等价于以 $u$ 为根，求 $x\rightarrow u\rightarrow y$ 且 $\operatorname{lca}(x,y)=u$ 且 $x,y$ 是叶子的 $(x,y)$ 对数。

设 $cnt_i$ 为颜色为 $i$ 的叶子数。

遍历 $u$ 的每个子树，记录之前所有子树 $cnt_i$ 之和和当前子树 $cnt_i$。当前子树遍历完毕后相乘即可。要维护当前子树出现的颜色数，**不能直接枚举所有颜色**。

时间复杂度线性。
::::

[提交记录。](https://atcoder.jp/contests/abc482/submissions/80797566)

---

### 题解 10：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：superl61（UID 320186）
- 发布时间：2026-11-02 21:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ottph76s

[ABC482E Diameter Endpoint Colors](https://www.luogu.com.cn/problem/AT_abc482_e)

树的中心的简单变式。

我们知道**中心一定在直径上**，且中心最多有两个，取决于直径的奇偶性。

当中心有 $2$ 个时，就分别在两个中心的子树内找 $\frac{d - 1}{2}$ 距离的同色点。不同颜色分开统计，最后答案就是两边各种颜色的个数相乘，再相加。

当中心只有 $1$ 个时，为了避免在同一子树内选两个点，我们需要一个子树一个子树的统计，每个子树的贡献就是个数乘以之前总的个数，也是每种颜色分开统计。官网正解的做法是容斥，应该也可以。

反思一下，这道题在赛场上没做出来的原因是对树的中心和直径的性质不够熟悉，如果知道中心一定在直径上，应该是可以很快写出的。

```cpp
#include<bits/stdc++.h>
#include<atcoder/all>
#define pb push_back
#define eb emplace_back
#define fi first
#define se second
#define mp make_pair
#define pii pair<int, int>
#define F(i,l,r) for(int i(l); i <= (r); ++ i)
#define G(i,r,l) for(int i(r); i >= (l); -- i)
//#define int ll
using namespace std;
using namespace atcoder;
using ll = long long;
const int N = 3e5;
vector<int> G[N];
ll ans = 0;
int n, d = 0, st = 1, dis, op, tar;
int dep[N], c[N], siz[2][N], pre[N], zx[5], cnt = 0;
queue<pii> q;
void bfs(int u, int fa){
	q.push(mp(u, fa));
	while(q.size()){
		int u = q.front().fi, fa = q.front().se;
		q.pop();
		dep[u] = dep[fa] + 1;
		pre[u] = fa;
		if(dep[u] > dep[st]){
			st = u;
		}
		for(auto v : G[u]){
			if(v == fa) continue;
			q.push(mp(v, u));
		}
	}
}
void go(int u, int fa){
	q.push(mp(u, fa));
	while(q.size()){
		int u = q.front().fi, fa = q.front().se;
		q.pop();
		dep[u] = dep[fa] + 1;
		int z = max(dep[u] - 1, d - dep[u]);
		if(z < dis){
			dis = z;
			cnt = 1;
			zx[cnt] = u;
		}
		else if(z == dis){
			zx[++ cnt] = u;
		}
		for(auto v : G[u]){
			if(v == fa || v != pre[u]) continue;
			q.push(mp(v, u));
		}
	}
}
void su(int u, int fa){
	q.push(mp(u, fa));
	while(q.size()){
		int u = q.front().fi, fa = q.front().se;
		q.pop();
		dep[u] = dep[fa] + 1;
		if(dep[u] - 1 == tar){
			ans += siz[op][c[u]];
		}
		for(auto v : G[u]){
			if(v == fa) continue;
			q.push(mp(v, u));
		}
	}
}
void du(int u, int fa){
	q.push(mp(u, fa));
	while(q.size()){
		int u = q.front().fi, fa = q.front().se;
		q.pop();
		dep[u] = dep[fa] + 1;
		if(dep[u] - 1 == tar){
			++ siz[op][c[u]];	
		}
		for(auto v : G[u]){
			if(v == fa) continue;
			q.push(mp(v, u));
		}
	}
}
void Main(){
	cin >> n;
	F(i, 1, n - 1){
		int u, v;
		cin >> u >> v;
		G[u].pb(v);
		G[v].pb(u);
	}
	F(i, 1, n){
		cin >> c[i];
		siz[0][i] = siz[1][i] = 0;
	}
	bfs(1, 0);
	int ed = st;
	bfs(ed, 0);
	d = dep[st];
	dis = n + 1;
	go(st, 0);
	if(cnt == 1){
		op = 0;
		tar = (d - 1) / 2;
		for(auto v : G[zx[1]]){
			dep[zx[1]] = 1;
			su(v, zx[1]);
			dep[zx[1]] = 1;
			du(v, zx[1]);
		}
		cout << ans << '\n';
	}
	else{
		op = 0;
		tar = (d - 1) / 2;
		dep[zx[2]] = 0;
		du(zx[1], zx[2]);
		op = 1;
		dep[zx[1]] = 0;
		du(zx[2], zx[1]);
		F(i, 1, n){
			ans = ans + 1ll * siz[0][i] * siz[1][i]; 
		}
		cout << ans << '\n';
	}
	return ;
}
signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	int T;
	T = 1;
	while(T --) Main();
	return fflush(0), 0;
}
```

---

### 题解 11：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：zxr_zwgh（UID 979363）
- 发布时间：2026-11-02 12:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/si5j400t

**题意简述**

给定一棵 $n$ 个结点的树，每个结点有一个颜色，求有多少无序点对满足两点之间简单路径的长度为树的直径且两点颜色相同。

**思路**

以下树的直径的长度定义为简单路径的边数。

首先很容易注意到由于树的直径是树上最长的简单路径，所以满足条件的点对一定是某条直径的两个端点，但是直接找所有直径显然是不可能的，因此我们考虑直径有哪些性质：

这道题中很有用的一个东西是树的中心，它被定义为到树上所有结点的距离的最大值最小的点，只可能有一个或两个，同时，它还是所有直径的中点（边数为偶）或中点边的两个端点（边数为奇），此处不予证明，而且这个条件是充分必要的，也就是说我们可以由此回推出哪些结点是树的直径的端点。

因此就有一个很明晰的思路了，我们考虑先求出树的直径 $D$，然后对其根据奇偶性分类，如果为偶数，那么我们可以把树的中心作为根，对其所有子树遍历，求出到每个点的距离，特别统计距离正好为 $\frac{D}{2}$ 的点，然后对同一颜色的这类点两两配对即可，需要注意的是，由于同一子树内的两个点存在更短的简单路径，因此统计答案时需要减去这一部分，所以还要记录一下每个点是从哪个子树过来的。

如果为奇数，我们就把图分成两个分别以两个中心为根的子树，同样按上述办法统计，这里就不需要特殊考虑子树等情况了，直接统计答案即可。

具体可见代码。

**code**
```
#include<bits/stdc++.h>
using namespace std;
int n;
int tot = -1 , head[200005] , ver[400005] , ne[400005] , dis[200005];
int c[200005] , s , t , d , f[200005];
long long ans;
vector<int> path;
struct node{
	int u , fa , d , id;
};
void add(int x , int y) {
	tot++;
	ver[tot] = y;
	ne[tot] = head[x];
	head[x] = tot; 
}
void dfs(int u , int fa) {
	f[u] = fa;
	for(int i = head[u] ; i != -1 ; i = ne[i]) {
		int v = ver[i];
		if(v == fa) continue;
		dis[v] = dis[u] + 1;
		if(dis[v] >= d) {
			d = dis[v];
			t = v;
		}
		dfs(v , u);
	}
}
int main() {
	memset(head , -1 , sizeof head);
	cin >> n;
	for(int i = 1 ; i < n ; i++) {
		int u , v;
		cin >> u >> v;
		add(u , v);
		add(v , u);
	}
	for(int i = 1 ; i <= n ; i++) cin >> c[i];
	dfs(1 , 0);
	s = t;
	dis[s] = 0;
	dfs(s , 0);
	int u = t;
	while(u != s) {
		path.push_back(u);
		u = f[u];
	}
	path.push_back(s);
	reverse(path.begin(), path.end());
	if(d % 2 == 0) {
		int mid = path[d / 2];
		int k = d / 2;
		vector<pair<long long, int> > ve;
		for(int i = head[mid] ; i != -1 ; i = ne[i]) {
			int st = ver[i];
			queue<node> q;
			q.push({st , mid , 1 , st});
			while(!q.empty()) {
				node now = q.front();
				q.pop();
				int u = now.u;
				if(now.d == k) {
					ve.push_back(make_pair(c[u] , now.id));
					continue;
				}
				for(int j = head[u] ; j != -1 ; j = ne[j]) {
					int v = ver[j];
					if(v == now.fa) continue;
					q.push({v , u , now.d + 1 , now.id});
				}
			}
		}
		sort(ve.begin() , ve.end());
		int i = 0;
		while(i < (int)ve.size()) {
			int j = i;
			while(j < (int)ve.size() && ve[j].first == ve[i].first) j++;
			long long sum = j - i;
			ans += sum * (sum - 1) / 2;
			int l = i;
			while(l < j) {
				int r = l;
				while(r < j && ve[r].second == ve[l].second) r++;
				long long cnt = r - l;
				ans -= cnt * (cnt - 1) / 2;
				l = r;
			}
			i = j;
		}
	}else {
		int x = path[d / 2];
		int y = path[d / 2 + 1];
		int k = d / 2;
		vector<long long> l , r;
		queue<node> q;
		q.push({x , y , 0 , 0});
		while(!q.empty()) {
			node now = q.front();
			q.pop();
			int u = now.u;
			if(now.d == k) {
				l.push_back(c[u]);
				continue;
			}
			for(int i = head[u] ; i != -1 ; i = ne[i]) {
				int v = ver[i];
				if(v == now.fa) continue;
				q.push({v , u , now.d + 1 , 0});
			}
		}
		q.push({y , x , 0 , 0});
		while(!q.empty()) {
			node now = q.front();
			q.pop();
			int u = now.u;
			if(now.d == k) {
				r.push_back(c[u]);
				continue;
			}
			for(int i = head[u] ; i != -1 ; i = ne[i]) {
				int v = ver[i];
				if(v == now.fa) continue;
				q.push({v , u , now.d + 1 , 0});
			}
		}
		sort(l.begin(), l.end());
		sort(r.begin(), r.end());
		int i = 0, j = 0;
		while(i < (int)l.size() && j < (int)r.size()) {
			if(l[i] < r[j]) {
				long long x = l[i];
				while(i < (int)l.size() && l[i] == x) i++;
			}
			else if(l[i] > r[j]) {
				long long x = r[j];
				while(j < (int)r.size() && r[j] == x) j++;
			}
			else {
				long long x = l[i];
				long long cnt1 = 0, cnt2 = 0;
				while(i < (int)l.size() && l[i] == x) {
					i++;
					cnt1++;
				}
				while(j < (int)r.size() && r[j] == x) {
					j++;
					cnt2++;
				}
				ans += cnt1 * cnt2;
			}
		}
	}
	cout << ans;
	return 0;
}
```

---

### 题解 12：题解：AT_abc482_e [ABC482E] Diameter Endpoint Colors

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-11-02 11:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/guhsf7lo

# 题意
给定一棵树，点有颜色，求所有满足同色且两点最短路径为树的一条直径的无序点对数。

# 做法
以下定义一棵树上一个点的**深度**为树的根到它的**边数**。

首先既然跟直径有关，就要运用[直径的性质](https://oi-wiki.org/graph/tree-diameter/#%E6%80%A7%E8%B4%A8)：**若树上所有边边权均为正，则树的所有直径中点重合**。

于是我们使用两次 DFS 求出直径（设直径**边数**为 $d$），并找到直径中点，直径中点有可能是**一个点**（$d$ 为偶数时，代码里用**点数**判的，所以奇偶性相反）也有可能是**一条边**（$d$ 为奇数时）。

一条边的情况很好处理：该边会将整棵树分为**两棵**子树，且直径端点必分别在两棵子树。只需对两棵子树进行 DFS 求出每种颜色所有深度为 $\lfloor \dfrac{d}{2} \rfloor$ 的节点的个数，并运用乘法原理，将两棵子树同色点数乘一起再相加即可。

一个点的情况类似于一条边的情况，但较难处理，因为此时可能有**多棵**子树，且端点必须在**不同**子树才合法（如图），暴力枚举端点在哪两棵子树会超时。于是考虑正难则反：拿**总方案数**（不考虑端点是否在同一棵子树的方案数）减去**不合法方案数**（强制端点在同一棵子树的方案数），两者可使用类似上面的 DFS 来求解。由于不合法方案数只涉及**单棵子树**，求解不合法方案数是 $O(n)$ 的，不会超时。
![abc482.png](https://cdn.luogu.com.cn/upload/image_hosting/pornvdq0.webp)

时间复杂度 $O(n)$，具体细节详见代码。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=200005;
vector<int>g[N];
int n,a[N],d[N],p,s[N],sss[N],td;
vector<int>st,ss;
void dfs(int x,int fa){ // 两次 DFS 求直径
	if(d[x]>=d[p])p=x;
	for(auto i:g[x]){
		if(i!=fa){
			d[i]=d[x]+1;
			dfs(i,x);
		}
	}
}
void dfs2(int x,int fa,int t){ // 用栈获取路径上所有点
	st.push_back(x);
	if(x==t)ss=st;
	for(auto i:g[x]){
		if(i!=fa){
			dfs2(i,x,t);
		}
	}
	st.pop_back();
}
void dfs3(int x,int fa,int s[]){ // 获取子树每种颜色点数
	if(d[x]==td)++s[a[x]];
	for(auto i:g[x]){
		if(i!=fa){
			d[i]=d[x]+1;
			dfs3(i,x,s);
		}
	}
}
void dfs4(int x,int fa,int s[],vector<int>&v){ // 与 dfs3 相同，但同时记录用到的颜色
	if(d[x]==td)++s[a[x]],v.push_back(a[x]);
	for(auto i:g[x]){
		if(i!=fa){
			d[i]=d[x]+1;
			dfs4(i,x,s,v);
		}
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	for(int i=1;i<=n;i++)cin>>a[i];
	dfs(1,0); // 两次 DFS 求直径
	int q=p;
	d[q]=0;
	dfs(q,0);
	dfs2(q,0,p); // 求直径上所有点
	if(ss.size()&1){ // 直径中点为一个点，即直径边数为偶数或点数为奇数
		int mid=ss[ss.size()>>1]; // 获取直径中点点
		td=ss.size()>>1;
		d[mid]=0;
		dfs3(mid,0,s); // 求总方案数
		for(int i=1;i<=n;i++)s[i]=s[i]*(s[i]-1)>>1; // 同色中任选两个
		--td;
		for(auto i:g[mid]){
			vector<int>v;
			d[i]=0;
			dfs4(i,mid,sss,v); // 求该子树不合法方案数，求法与总方案数基本相同
			sort(v.begin(),v.end()); // 对用到的颜色列表进行去重
			v.erase(unique(v.begin(),v.end()),v.end()); // 注意：不使用颜色列表而直接枚举 1-n 会导致时间复杂度不正确，而不去重会导致同一颜色被减多次，所以要去重
			for(auto j:v)s[j]-=sss[j]*(sss[j]-1)>>1,sss[j]=0; // 减不合法方案数
		}
		int res=0;
		for(int i=1;i<=n;i++)res+=s[i]; // 统计答案
		cout<<res<<'\n';
	}else{ // 直径中点为一条边，即直径边数为奇数或点数为偶数
		int midl=ss[(ss.size()>>1)-1]; // 获取边左右端点
		int midr=ss[(ss.size()>>1)];
		td=(ss.size()>>1)-1;
		d[midl]=d[midr]=0;
		dfs3(midl,midr,s); // 对两棵子树 DFS
		dfs3(midr,midl,sss);
		int res=0;
		for(int i=1;i<=n;i++)res+=s[i]*sss[i]; // 计算结果
		cout<<res<<'\n';
	}
	return 0;
}
```
:::

---

