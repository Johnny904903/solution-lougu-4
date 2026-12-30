# AT_abc414_f [ABC414F] Jump Traveling

- 难度：提高+/省选−（difficulty=5）
- 标签：广度优先搜索 BFS, 最短路
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc414_f

## 题目描述

给定一棵有 $N$ 个顶点的树，顶点编号为 $1$ 到 $N$，以及一个整数 $K$。第 $i$ 条边连接顶点 $u_i$ 和顶点 $v_i$，是双向的。

你现在位于顶点 $1$。你可以重复进行如下操作 $0$ 次或多次：

- 从你当前所在的顶点，选择一个距离为 $K$ 的顶点，移动到该顶点。这里，两个顶点之间的距离指的是连接这两个顶点的简单路径上边的数量。

对于每个 $k=2,\ldots,N$，判断是否可以通过若干次操作移动到顶点 $k$，如果可以，输出所需操作次数的最小值；否则输出 $-1$。

有 $T$ 个测试用例，请分别解答。

## 输入格式

输入以如下格式从标准输入读入。这里，$\mathrm{case}_i$ 表示第 $i$ 个测试用例。

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每个测试用例的格式如下：

> $N$ $K$  
> $u_1$ $v_1$  
> $u_2$ $v_2$  
> $\vdots$  
> $u_{N-1}$ $v_{N-1}$

## 输出格式

输出 $T$ 行。第 $i$ 行为第 $i$ 个测试用例的答案，格式如下：

> $\mathrm{ans}_2$ $\mathrm{ans}_3$ $\ldots$ $\mathrm{ans}_N$

其中，$\mathrm{ans}_i$ 表示对于 $k=i$ 的答案。如果可以通过若干次操作移动到顶点 $i$，输出最小操作次数，否则输出 $-1$。

## 样例

### 样例输入 #1

```text
1
6 2
1 2
2 3
2 4
4 5
5 6
```

### 样例输出 #1

```text
-1 1 1 -1 2
```

### 样例输入 #2

```text
3
2 20
1 2
10 2
1 9
1 8
1 5
6 8
4 5
2 8
5 10
7 9
3 5
10 1
2 6
2 9
8 9
9 10
3 9
4 9
7 9
1 6
3 5
```

### 样例输出 #2

```text
-1
1 1 1 -1 1 1 -1 -1 1
2 4 4 5 1 4 4 3 4
```

## 提示

### 限制条件

- $1\leq T\leq 10^5$
- $2\leq N\leq 2\times 10^5$
- $1\leq K\leq 20$
- $1\leq u_i< v_i\leq N$
- 给定的图为树
- 所有测试用例中 $N$ 的总和不超过 $2\times 10^5$
- 输入均为整数

### 样例解释 1

本样例仅包含 $1$ 个测试用例。与顶点 $1$ 距离为 $2$ 的顶点为 $3,4$，因此可以通过 $1$ 次操作移动到这两个顶点。再从顶点 $1$ 移动到顶点 $4$ 后，从顶点 $4$ 出发，距离为 $2$ 的顶点为 $6$，因此可以通过 $2$ 次操作移动到顶点 $6$。顶点 $2,5$ 无论如何都无法通过操作到达。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_abc414_f [ABC414F] Jump Traveling

- 作者：Shanganze（UID 649108）
- 发布时间：2025-07-13 21:40
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/o824no91

提供一种和题解截然不同的思路，本写法的时间复杂度与 $k$ 的值域无关，时间复杂度为 $O(n\log n)$ 。

一种简单的暴力思路是直接将所有的距离为 $k$ 的点对进行连边，然后直接在新建出来的图上跑一边 $bfs$ 即可。但显然这样的做法会被一个菊花图卡掉。

那我们考虑如何优化这个过程。原图给出的是一棵树，我们不难想到一种处理树上路径问题的工具树分治，在树分治的过程中找到距离为 $k$ 的点对是平凡的，我们考虑如何实现连边过程，这里笔者选择了边分治，实现起来比较简单。

具体来说，我们在找到当前的分治边后，对于划分成的两个连通块，我们称其分别为左块和右块，我们分别用对两个块深度为 $i$ 的节点新开一个代表节点 $Lid_i,Rid_i$ ，对于每一个新开的代表节点我们向它们所代表的真实节点连单向边，边权为 $0$ ，将左块深度为 $i$ 的点向 $Rid_{k-i}$ 连一条边权为 $1$ 的有向边，这样能够实现我们的连边操作。由于我们这个过程是在边分治的过程中进行的，所以总体连的边数 $n\log n$ 级别的，最后我们在新建出的图上跑 $01bfs$ 即可。总的时间复杂度为 $O(n \log n)$ ，空间复杂度也为 $n\log n$ 。

代码感觉细节还是不少的。

### Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e7+10;
struct Road{int nex,to,dis;};
struct Graph{
	Road x[N];int head[N],p=1;
	void clear(int n){for(int i=1;i<=n;i++)head[i]=0;p=1;}
	void add(int a,int b,int c){
		x[++p].nex=head[a];
		x[p].to=b;x[p].dis=c;
		head[a]=p;
	}
}S,T,G;
int n,k,I,cnt;
void rebuild(int a,int fa){
	int B=3,w=a,t=0;
	for(int q=S.head[a];q;q=S.x[q].nex){
		int to=S.x[q].to;
		if(to==fa)continue;
		if(t==B){++cnt;T.add(w,cnt,0),T.add(cnt,w,0);w=cnt,t=1;}
		T.add(w,to,1);T.add(to,w,1);t++;
		rebuild(to,a);
	}
}
int rt,MAX,siz[N];
bitset<N>vis;
void Get_rt(int a,int fa,int n){
	siz[a]=1;
	for(int q=T.head[a];q;q=T.x[q].nex){
		int o=T.x[q].to;
		if(o==fa||vis[q]||vis[q^1])continue;
		Get_rt(o,a,n);siz[a]+=siz[o];
		int k=max(siz[o],n-siz[o]);
		if(k<MAX)MAX=k,rt=q;
	}
}
int dep[N],id[N],Id[N];
void dfs(int a,int fa,int dis,int op){
	if(dis>k)return ;
	
	if(op==0){
		if(id[dis]==0)id[dis]=++cnt;
		G.add(id[dis],a,0);
	}
	if(op==2&&Id[k-dis])G.add(a,Id[k-dis],1);
	if(op==1){
		if(Id[dis]==0)Id[dis]=++cnt;
		G.add(Id[dis],a,0);
	}
	if(op==3&&id[k-dis])G.add(a,id[k-dis],1);
	if(op==-1)id[dis]=Id[dis]=0;
		
	for(int q=T.head[a];q;q=T.x[q].nex){
		int o=T.x[q].to;
		if(o==fa||vis[q]||vis[q^1])continue;
		dfs(o,a,dis+T.x[q].dis,op);
	}
}
void work(int ls,int rs,int D){
	dfs(ls,rs,D,0);dfs(rs,ls,0,1);
	dfs(ls,rs,D,2);dfs(rs,ls,0,3);
	dfs(ls,rs,D,-1);dfs(rs,ls,0,-1);
}
void solve(int a,int n){
	if(n==1)return ;
	MAX=1e9;Get_rt(a,0,n);
	int I=rt;vis[I]=vis[I^1]=1;
	int ls=T.x[I].to,rs=T.x[I^1].to,k=siz[ls];
	work(ls,rs,T.x[I].dis);
	solve(ls,k);solve(rs,n-k);
}
int f[N];
deque<int>z;
inline int read(){
	int x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=(x<<3)+(x<<1)+ch-48;ch=getchar();}
	return x*f;
}
int main(){
//	freopen("data.txt", "r", stdin);
//	freopen("test.txt", "w", stdout);
	int Time;Time=read();
	while(Time--){
		n=read(), k=read();
		for(int i=1;i<n;i++){
			int a,b;a=read();b=read();
			S.add(a,b,1);S.add(b,a,1);
		}
		cnt=n;rebuild(1,0);
		solve(1,cnt);
		for(int i=2;i<=cnt;i++)f[i]=-1;
		z.push_back(1);
		while(!z.empty()){
			int i=z.front();
			z.pop_front();
			for(int q=G.head[i];q;q=G.x[q].nex){
				int to=G.x[q].to,dis=G.x[q].dis;
				if(f[to]==-1){
					f[to]=f[i]+dis;
					if(dis==0)z.push_front(to);
					else z.push_back(to);
				}
			}
		}
		for(int i=2;i<=n;i++)cout<<f[i]<<" ";cout<<"\n";
		for(int i=1;i<=T.p;i++)vis[i]=0;
		S.clear(n);T.clear(cnt);G.clear(cnt);
	}
	return 0;
}
```


笔者虽然没有见过相同思路的题目，但感觉这种在树分治过程中优化建图的方式还是可以有所扩展的，如果大家有见过相似题目的欢迎分享。

---

### 题解 2：题解：AT_abc414_f [ABC414F] Jump Traveling

- 作者：Igunareo（UID 841638）
- 发布时间：2025-11-23 21:35
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/61c6am83

到目前为止还没有相同做法的题解，我不理解，我觉得这个做法可能是最简单的。

考虑如果两点之间的距离可以不是简单路径怎么做？

很显然的，记 $dis_{i,j}$ 为当前在节点 $i$，且当前步数对 $k$ 取模结果为 $j$，然后分层图最短路直接飞就行了，图不带权，没必要用优先队列，复杂度 $O(nk)$。

那在树上怎么确保是简单路径？不往上一个点走就行了，所以我们同时记录 $lst_{i,j}$ 使得它不会往回走。

但是这样构成问题就是有一个方向没有被更新，于是还需要在上一个点与当前最短路不同的次短路再更新一次答案，然后就做完了，每个点最多被访问 $2$ 次，复杂度依旧是 $O(nk)$。

没搞懂的可以直接看代码。

```cpp
#include<bits/stdc++.h>
#define N 200005
#define M 25
using namespace std;
int n,m,dis[N][M],vis[N][M];
struct Ty{int u,id,val,lst;};
vector<int>G[N];
queue<Ty>Q;
signed main(){
    int T;
    scanf("%d",&T);
    while(T--){
        scanf("%d%d",&n,&m);
        for(int i=1;i<=n;i++){
            G[i].clear();
            for(int j=0;j<=m;j++)vis[i][j]=dis[i][j]=1e9;
        }
        for(int i=1;i<n;i++){
            int u,v;
            scanf("%d%d",&u,&v);
            G[u].push_back(v);
            G[v].push_back(u);
        }
        dis[1][0]=0;
        Q.push({1,0,0,0});
        while(!Q.empty()){
            int u=Q.front().u,id=Q.front().id,val=Q.front().val,lst=Q.front().lst;
            Q.pop();
            for(int i=0;i<G[u].size();i++)if(G[u][i]!=lst){
                Ty to;
                to.u=G[u][i];
                to.id=(id+1)%m;
                to.val=val;
                to.lst=u;
                if(!id)to.val++;
                if(!to.id)to.lst=0;
                if(to.val<dis[G[u][i]][to.id]){
                    Q.push(to);
                    dis[G[u][i]][to.id]=to.val;
                    vis[G[u][i]][to.id]=to.lst;
                }
                else if(vis[G[u][i]][to.id]&&vis[G[u][i]][to.id]!=to.lst){
                    Q.push(to);
                    vis[G[u][i]][to.id]=0;
                }
            }
        }
        for(int i=2;i<=n;i++){
            if(dis[i][0]<1e8)printf("%d ",dis[i][0]);
            else printf("-1 ");
        }
        printf("\n");
    }
    return 0;
}
```

---

### 题解 3：题解：AT_abc414_f [ABC414F] Jump Traveling

- 作者：WilliamFranklin（UID 330901）
- 发布时间：2025-07-13 14:15
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/grkrhyq7

### Solution

一个很自然的想法是直接 bfs，但是我们发现 bfs 是，虽然一个点只会被加入一次，但是一个点被判断是否被遍历过的次数是可能是非常多的，所以我们考虑优化。

先以 $1$ 为根节点，对于每个点求出子树内到达这个点的距离为 $k(0 \le k \le K)$ 的点集。那么 bfs 时，此时节点为 $i$，那么我们暴力向上跳 $j(0 \le j \le K)$ 级祖先 $F$，然后就是将 $F$ 子树内与 $F$ 的距离为 $K - j$ 的加入队列即可，只是还要额外判一下与 $i$ 的距离是不是 $K$，因为 $j$ 还可能是 $i$ 的子树内节点或 $i$ 的祖先节点。若一个点被加入队列了，那就将它删掉，并打上标记。

并且考虑，最终 $F$ 子树内与 $F$ 距离为 $K - j$ 的点，在 $i$ 判断完后，一定剩下的在 dfs 序上是一个区间，所以我们可以按 dfs 序的顺序进行 bfs，这样每次都是删除一段前缀与后缀。

这样对于每个点只会被最多判断两次，时间复杂度为 $O(nK)$。

感觉说起来有点模糊，但是代码很清晰。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define x first
#define y second
#define mp(Tx, Ty) make_pair(Tx, Ty)
#define For(Ti, Ta, Tb) for(auto Ti = (Ta); Ti <= (Tb); Ti++)
#define Dec(Ti, Ta, Tb) for(auto Ti = (Ta); Ti >= (Tb); Ti--)
#define debug(...) fprintf(stderr, __VA_ARGS__)
#define range(Tx) begin(Tx),end(Tx)
const int N = 2e5 + 5;
int n, K;
int h[N], e[N * 2], ne[N * 2], idx;
vector<int> G[N][21];
int l[N][21], r[N][21];
int dfn[N], dfncnt, sz[N], f[N], son[N], dep[N], top[N];
int dist[N];
bool vis[N];
void add(int a, int b) {
	e[idx] = b, ne[idx] = h[a], h[a] = idx++;
}
void dfs(int x, int fa) {
	f[x] = fa, dep[x] = dep[fa] + 1, sz[x] = 1, dfn[x] = ++dfncnt;
	for (int i = h[x]; ~i; i = ne[i]) {
		int j = e[i];
		if (j == fa) continue;
		dfs(j, x);
		sz[x] += sz[j];
		if (sz[son[x]] < sz[j]) son[x] = j;
		For(k, 0, K - 1) for (auto l : G[j][k]) G[x][k + 1].push_back(l), r[x][k + 1]++;
	}
	G[x][0].push_back(x), r[x][0] = 1;
}
void dfs1(int x, int fa, int t) {
	top[x] = t;
	if (son[x]) dfs1(son[x], x, t);
	for (int i = h[x]; ~i; i = ne[i]) {
		int j = e[i];
		if (j == fa) continue;
		if (j == son[x]) continue;
		dfs1(j, x, j);
	}
}
int lca(int x, int y) {
	while (top[x] != top[y]) {
		if (dep[top[x]] > dep[top[y]]) x = f[top[x]];
		else y = f[top[y]];
	}
	if (dep[x] > dep[y]) return y;
	return x;
}
int get_dist(int x, int y) {
	int sfa = lca(x, y);
	return dep[x] + dep[y] - 2 * dep[sfa];
}
void bfs() {
	queue<int> q;
	q.push(1), dist[1] = 0, vis[1] = 1;
	while (q.size()) {
		int t = q.front();
		q.pop();
		int now = t, cnt = 0;
		while (now != 0 && cnt <= K) {
			while (r[now][K - cnt] - l[now][K - cnt] + 1 > 0) {
				int i = G[now][K - cnt][r[now][K - cnt]];
				if (vis[i]) {
					r[now][K - cnt]--;
					continue;
				}
				if (get_dist(i, t) != K) break;
				else dist[i] = dist[t] + 1, q.push(i), vis[i] = 1, r[now][K - cnt]--;
			}
			while (r[now][K - cnt] - l[now][K - cnt] + 1 > 0) {
				int i = G[now][K - cnt][l[now][K - cnt]];
				if (vis[i]) {
					l[now][K - cnt]++;
					continue;
				}
				if (get_dist(i, t) != K) break;
				else dist[i] = dist[t] + 1, q.push(i), vis[i] = 1, l[now][K - cnt]++;
			}
			cnt++;
			now = f[now];
		}
	}
}
int main() {
	cin.tie(nullptr)->sync_with_stdio(false);
	int T;
	cin >> T;
	while (T--) {
		cin >> n >> K;
		For(i, 1, n) h[i] = -1;
		For(i, 1, n) For(j, 0, K) G[i][j].clear(), l[i][j] = 0, r[i][j] = -1;
		For(i, 1, n) vis[i] = son[i] = top[i] = dep[i] = 0, dist[i] = -1;
		dep[0] = -1, idx = 0, dfncnt = 0; 
		For(i, 1, n - 1) {
			int a, b;
			cin >> a >> b;
			add(a, b), add(b, a);
		} 
		dfs(1, 0), dfs1(1, 0, 1);
		bfs();
		For(i, 2, n) cout << dist[i] << " \n"[i == n];
	}
	return 0;
} 
```

---

### 题解 4：ABC414 F - Jump Traveling 题解

- 作者：DrAlfred（UID 583610）
- 发布时间：2025-07-13 09:21
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/bky3rfkg

摘要：bfs，dfs 序，时间复杂度均摊分析

[传送门：https://www.luogu.com.cn/problem/AT_abc414_f](https://www.luogu.com.cn/problem/AT_abc414_f)

## 题意

给定一棵树，定义两个节点的距离是连接他们的最短路径的边数。从 $1$ 号点开始，每次能跳跃到与当前节点距离恰好为 $k$ 的节点，求从 $1$ 号点出发，经过所有节点的最少跳跃次数。$1 \le k \le 20$。

## 分析思路

赛时 $15$ 分钟想加写，成功场切！

考虑 $O(n^2)$ 的做法是简单的。对于每个点，我们 bfs 时可以 $O(n)$ 遍历和它距离恰好为 $k$ 且没有访问过的点集进行松弛。这个做法的瓶颈就在于找点集。由于 bfs 的特性，我们知道这些点集的并的大小是 $O(n)$ 的。考虑去优化这一过程。

不妨钦定 $1$ 为根。我们知道 $u$ 到 $v$ 的最短路径一定是先从 $u$ 跳到 $\mathrm{LCA}(u, v)$，再从 $\mathrm{LCA}(u, v)$ 跳回到 $v$。由于 $k \le 20$，枚举 $\mathrm{LCA}(u, v)$，记 $u \to \mathrm{LCA}(u, v)$ 的倒数第二个点为 $x$，长度为 $i$，我们有：$v \in sub_{\mathrm{LCA}(u, v)} - sub_x, dep_v = dep_u - i + (k - i)$。

其中 $sub_x$ 表示以 $x$ 为根的子树。要保证 $v$ 不在 $x$ 的子树内的目的是不让它们的 $\mathrm{LCA}$ 退化为 $x$ 子树内的点。（当然，若 $\mathrm{LCA}(u, v) = u$ 则可以不关心不在 $x$ 的子树内这一条件）

$v \in sub_{\mathrm{LCA}(u, v)} - sub_x$ 这个条件自然让我们想到用 dfs 序刻画。我们知道子树在 dfs 序上是一段连续区间。而 $sub_{\mathrm{LCA}(u, v)}$ 对应的区间显然包含了 $sub_x$ 对应的区间。因此他们的差对应了两段区间。

那我们现在就要找指定深度，dfs 序为给定区间没有被访问过的点集。可以用 `std::set` 维护。对每个深度开一个 `set`，从中抽取出可以访问的点并且删除即可。由于刚才陈述的结论：点集的并的大小是 $O(n)$ 的，容易发现这是均摊 $O(n \log n)$ 的。

加上枚举 $\mathrm{LCA}$ 的复杂度为 $O(nk)$，便可以得到时间复杂度 $O(nk + n \log n)$ 的算法，可以通过。

实现上注意往上走的阶段深度小于等于 $0$ 要停止枚举。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 200010;
std::vector<int> G[N];
std::multiset<int> S[N];
int t, n, k, u, v, cnt, dis[N];
int seq[N], f[N], d[N], L[N], R[N];
inline void dfs(int x, int fa) {
    L[x] = ++cnt, seq[cnt] = x; // seq 是 dfs 序列
    d[x] = d[fa] + 1, f[x] = fa;
    for (auto &y : G[x]) {
        if (y != fa) dfs(y, x);
    }
    R[x] = cnt, S[d[x]].insert(L[x]);
}
inline void solve(void) {
    cin >> n >> k, cnt = 0;
    for (int i = 1; i <= n; i++) {
        G[i].clear(), S[i].clear(), dis[i] = -1;
    }
    for (int i = 1; i < n; i++) {
        cin >> u >> v;
        G[u].push_back(v);
        G[v].push_back(u);
    }
    int du, dd, u;
    std::queue<int> Q;
    dfs(1, 0), Q.push(1), dis[1] = 0;
    // 得到深度 d，dfn 在 [l, r] 内仍然没有被访问的邻居，进行松弛
    auto work = [&](int l, int r, int d) {
        for (auto it = S[d].lower_bound(l);;) {
            if (it == S[d].end() || *it > r) break;
            // S[d].erase(it) 会返回等效于删除之前 std::next(it) 的指针
            u = seq[*it], it = S[d].erase(it);
            dis[u] = dd + 1, Q.push(u);
        }
    };
    while (!Q.empty()) {
        int u = Q.front(), lst;
        du = d[u] + k, dd = dis[u];
        Q.pop(), work(L[u], R[u], du); // 只往下走
        for (int i = 1; i <= k; i++) {
            lst = u, u = f[u];
            if (du - 2 * i <= 1) break; // 不能再访问 1 号点，所以深度小于等于 1 就 break
            work(L[u], L[lst] - 1, du - 2 * i);
            work(R[lst] + 1, R[u], du - 2 * i);
        }
    }
    for (int i = 2; i <= n; i++) {
        cout << dis[i] << " \n"[i == n];
    }
}
inline void optimizeIO(void) {
    ios::sync_with_stdio(false);
    cin.tie(NULL), cout.tie(NULL);
}
int main(int argc, char const *argv[]) {
    optimizeIO(), cin >> t;
    while (t--) solve();
    return 0;
}

```

---

### 题解 5：题解：AT_abc414_f [ABC414F] Jump Traveling

- 作者：I_am_kunzi（UID 765452）
- 发布时间：2025-07-16 19:05
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/77ffri42

# AT_abc414_f 题解

### 题目翻译

你有一个 $ N $ 个顶点的树，起始在点 $ 1$。你可以移动若干次，每次必须连续走 $ K $ 步且不能有回头路（即选择一个点和当前点的距离为 $ K $ 并移动到选择的点）。

对于点 $ k = 2 \sim N$，你需要求出从点 $ 1 $ 到点 $ k $ 的最少移动次数；若不存在这样的移动方案，输出 $ -1$。

### 题目思路

为方便，我们在后文把当前的移动步数记为 $ dist$。

拿到这个题，我们有一种暴力 BFS 的方法：记下当前边的两个顶点（此处需要有序，防止走回头路）和 $ dist$，每次找另一条边走，如果 $ dist \bmod K = 0$，则说明可以移动到当前点后停下，若当前点没有记录答案，则记录答案。这里用 BFS 的好处就是可以保证第一次到达一个点一定是步数最少的一次，不需要再取最小值。

我们发现这个 BFS 的复杂度太大，因为一个点的最大度数为 $ N - 1$，一条边有两个端点，$dist \bmod K $ 又有 $ K $ 种情况，故最坏复杂度在 $ O(N ^ 2 K) $ 级别。

为什么复杂度这么大呢？其实很多时候都是重复经过的次数太多了，BFS 第一次经过该点早已经统计过答案，但还会反复经过这条边。但 BFS 这种不需要取最小值的特性还需要保留，所以我们要优化一下。

首先，我们可以把一条边及移动方向的表示方法修改一下，把无向图拆成有向图，并为边标记编号，对于一条边，两个方向的编号分别为 $ 2 \times i $ 和 $ 2 \times i + 1$，这样可以更方便的判断是否为一条无向边，因为这两个数在二进制下只差了最后一位，异或之后值为 $ 1$，这也是代码中会用到的判断方法。这样，我们只需要在 BFS 中记录 $ dist$、当前走到哪个点以及从哪条边走过来的。

我们还发现，对于一条边，最多走 $ K $ 次，分别是在 $ dist \bmod K $ 不同的 $ K $ 个值时走到这条边。原因也很简单，如果有两次经过同一条边，且经过时 $ dist \bmod K $ 的值相同，那么先经过的一次的 $ dist $ 一定比第二次经过的 $ dist $ 更小。而因为我们拆成了有向边，所以不管哪次经过这条边之后，下一步的所有可选择的边也是相同的。这就证明第一次经过这条边一定比第二次更优。所以我们为了防止重复经过，可以记录下是否在 $ dist \bmod K $ 是某个值时经过了某条边，如果已经走过，那么就停止。

[但我们的优化不能只到这里，因为这时会收获 TLE。](https://atcoder.jp/contests/abc414/submissions/67644626)

（本段是针对在经过一个点时 $ dist \bmod K $ 的值为定值时的讨论，为避免复杂，故在此说明，本段不再写出。）那么还有什么可以优化的地方呢？我们还可以从经过某个点的次数入手。在限制完每条有向边只能经过一次之后，当第一次经过某个点，除了来到这个点时经过的那条边之外，这个点连的剩下所有边都可以经过。那么第二次经过这个点呢？因为第一次来到这个点时经过的边已经不能再走第二次，所以第二次来到这个点时可以把第一次走不了的那条边走一遍，这时这个点连的所有边就全走过了。所以一个点只需要走两遍，用一个数组记录下一个点的经过次数即可。

此时，有向边有 $ 2 \times N - 2 $ 条，一共有 $ K $ 种不同的 $ dist \bmod K $ 的值。在 $ dist \bmod K $ 相同时，每条边最多走一次，每个点最多经过两次，所以总复杂度为 $ O(N K)$，可以通过，

### 题目代码

我同一份代码交了三次，最慢的一次竟然是最快一次运行时间翻倍，真是奇怪。

[这里贴出其中一份。](https://atcoder.jp/contests/abc414/submissions/67644145)

---

### 题解 6：题解：AT_abc414_f [ABC414F] Jump Traveling

- 作者：Infter（UID 386547）
- 发布时间：2025-07-13 10:33
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/70eogaox

最暴力的做法。

你记录对于点 $u$，其子树内距 $u$ 距离为 $1$ 到 $k$ 的点的集合，这是不会爆炸的，因为对于每个节点最多会被其 $1$ 到 $k$ 级祖先计入集合，我们也可以这样统计她。

你发现距一个点距离为 $k$ 的点，要么在其子树内，距 $u$ 为 $k$，要么在其父亲的子树内，距 $fa_u$ 为 $k-1$，要么在父亲的父亲子树内，距 $fa_{fa_u}$ 为 $k-2$。

我们需要给她们全连上边，但这样边数会爆炸，但我们可以给每个集合建一个虚点，向集合内的边连 $0$ 的边。

但是每一次要扣掉在对应儿子的那个子树，于是我们按照 dfn 序遍历，建一系列虚点，表示连接集合的前缀和后缀，这样可以直接把她们扣掉了。

这样我们直接便利每个点的祖先然后暴力连上 $1$ 的边就可以了！做一个 01 bfs。

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define endl '\n'
#define debug(x) cerr << #x << " = " << x << endl
#define rep(i, a, b) for (int i = (a); i <= (b); i++)
#define per(i, a, b) for (int i = (a); i >= (b); i--)
#define gn(u, v) for (int v : G.G[u])
#define pb emplace_back
#define mp make_pair
#define fi first
#define se second
#define sz(x) (int)(x).size()
#define pii pair<int, int>
#define vi vector<int>
#define vpii vector<pii>
#define vvi vector<vi>
#define no cout << "NO" << endl
#define yes cout << "YES" << endl
#define all(x) x.begin(), x.end()
#define rall(x) x.rbegin(), x.rend()
#define tomin(x, y) ((x) = min((x), (y)))
#define tomax(x, y) ((x) = max((x), (y)))
#define ck(mask, i) (((mask) >> (i)) & 1)
#define pq priority_queue
#define umap unordered_map
#define FLG (cerr << "Alive!" << endl);

constexpr int INF = 0x3f3f3f3f3f3f3f3f;
constexpr int MAXN = 2e5 + 5;
constexpr int MAXK = 25;
int n, k;
int dis[MAXN * MAXK * 3];
vector<int> G[MAXN];
int fa[MAXN], dfn[MAXN], tot;
vector<int> vec[MAXN][MAXK];
vector<pair<int, int>> H[MAXN * MAXK * 3];
vector<int> pre[MAXN][MAXK];
vector<int> suf[MAXN][MAXK];
vector<int> space[MAXN][MAXK];
int cnt[MAXN], cc;
int sumson[MAXN];

void dfs(int u) {
    dfn[++tot] = u;
    int c = 0;
    for (int v : G[u]) {
        if (v == fa[u]) continue;
        sumson[u]++;
        cnt[v] = c++;
        fa[v] = u;
        dfs(v);
    }
}

void work() {
    cin >> n >> k;
    cc = n;
    tot = 0;
    for (int i = 1; i <= n; i++) {
        G[i].clear();
        sumson[i] = 0;
        cnt[i] = 0;
        for (int j = 1; j <= k; j++) {
            space[i][j].clear();
            pre[i][j].clear();
            suf[i][j].clear();
            vec[i][j].clear();
        }
    }
    for (int i = 1; i < n; i++) {
        int u, v;
        cin >> u >> v;
        G[u].emplace_back(v);
        G[v].emplace_back(u);
    }
    for (int u = 1; u <= n; u++) {
        for (int j = 1; j <= k; j++) space[u][j].resize(G[u].size() + 1);
    }

    dfs(1);
    for (int i = 1; i <= n; i++) {
        int u = dfn[i];
        for (int j = 1; j <= k; j++) {
            int v = u;
            u = fa[u];
            if (u == 0) break;
            vec[u][j].emplace_back(dfn[i]);
            tomax(space[u][j][cnt[v] + 1], (int)vec[u][j].size());
        }
    }

    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= k; j++) {
            pre[i][j].resize(vec[i][j].size());
            suf[i][j].resize(vec[i][j].size());
            for (int t = 0; t < pre[i][j].size(); t++) pre[i][j][t] = ++cc;
            for (int t = 0; t < suf[i][j].size(); t++) suf[i][j][t] = ++cc;
            for (int t = 0; t < vec[i][j].size(); t++) {
                if (t) H[pre[i][j][t]].emplace_back(make_pair(pre[i][j][t - 1], 0));
                H[pre[i][j][t]].emplace_back(make_pair(vec[i][j][t], 0));
            }
            for (int t = vec[i][j].size() - 1; t >= 0; t--) {
                if (t != vec[i][j].size() - 1)
                    H[suf[i][j][t]].emplace_back(make_pair(suf[i][j][t + 1], 0));
                H[suf[i][j][t]].emplace_back(make_pair(vec[i][j][t], 0));
            }
        }
    }

    for (int i = 1; i <= n; i++) {
        int u = i;
        if (!pre[i][k].empty()) H[i].emplace_back(make_pair(pre[i][k].back(), 1));
        // cerr << i << endl;
        for (int j = 1; j < k; j++) {
            int v = u;
            u = fa[u];
            if (u == 0) break;
            if (cnt[v] && !pre[u][k - j].empty())
                H[i].emplace_back(make_pair(pre[u][k - j][space[u][k - j][cnt[v]] - 1], 1));
            // cerr << "!" << cnt[v] << " " << suf[u][k - j].size() << " " << sumson[u] << " " << space[u][k - j][cnt[v] + 1] << endl;
            if (cnt[v] < sumson[u] - 1 && !suf[u][k - j].empty())
                H[i].emplace_back(make_pair(suf[u][k - j][space[u][k - j][cnt[v] + 1]], 1));
        }
        if (fa[u]) H[i].emplace_back(make_pair(fa[u], 1));
    }

    // FLG

    for (int i = 1; i <= cc; i++)
        dis[i] = INF;
    deque<int> q;
    q.push_front(1);
    dis[1] = 0;
    while (!q.empty()) {
        int u = q.front();
        q.pop_front();
        for (auto [v, w] : H[u]) if (dis[v] == INF) {
            dis[v] = dis[u] + w;
            if (w)
                q.push_back(v);
            else q.push_front(v);
        }
    }
    for (int i = 2; i <= n; i++) {
        if (dis[i] == INF)
            cout << -1 << " ";
        else
            cout << dis[i] << " ";
    }
    cout << endl;

    for (int i = 1; i <= cc; i++)
        H[i].clear();
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);

    int t;
    cin >> t;
    while (t--) work();

    return 0;
}
```

---

### 题解 7：[ABC414F] Jump Traveling

- 作者：Apeiria_w（UID 876598）
- 发布时间：2025-07-16 07:43
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/04u61fk5

优化建图做法。

首先点分治的做法是显然的，而且复杂度跟 $k$ 无关，不过没有利用上题目给的 $k \le 20$，不太优雅。

先让每个点 $u$ 连到它所有的 $k$ 级儿子，由于每个点最多有一个 $k$ 级祖先所以复杂度是 $O(n)$。接下来考虑枚举 $u$ 的 $i$ 级祖先 $f$，记 $v$ 为 $f$ 的儿子节点且 $u$ 在 $v$ 子树内，那么 $u$ 需要向 $f$ 的 $k-i$ 级儿子中去掉 $v$ 的 $k-i-1$ 级儿子的点连边。如果我们把 $f$ 的 $k-i$ 级儿子按照 dfs 序排序，那么这些点就相当于一段前缀再拼上一段后缀，然后就能前缀和优化建图了。最后建完图跑 01bfs，复杂度 $O(nk)$。

```cpp
#include<set>
#include<map>
#include<queue>
#include<ctime>
#include<cstdio>
#include<vector>
#include<cassert>
#include<cstring>
#include<algorithm>
#define fi first
#define se second
#define ep emplace
#define ll long long
#define eb emplace_back
#define pii pair<int,int>
#define rg(x) x.begin(),x.end()
#define rep(i,a,b) for(int i=a;i<=(b);++i)
#define per(i,a,b) for(int i=a;i>=(b);--i)
#define debug(...) fprintf(stderr,__VA_ARGS__)
#define FIO(FILE) freopen(FILE".in","r",stdin),freopen(FILE".out","w",stdout)
using namespace std;
bool __st;
inline int read(){
    char ch=getchar();int f=1,x=0;
    while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){x=(x<<3)+(x<<1)+(ch^48);ch=getchar();}
    return x*f;
}
const int N=2e5+30,mod=998244353;
int n,k,fa[N],dfn[N],dep[N],pos[N],L[N][20],R[N][20],dis[N*40],tim,idx;
vector<tuple<int,int,int>> q[N];
vector<int> vt[N],g[N];
vector<pii> G[N*40];
void dfs(int u,int f){
    fa[u]=f,dfn[u]=++tim;
    vt[dep[u]=dep[f]+1].eb(u);
    for(int v:g[u])if(v^f) dfs(v,u);
    for(int i=1,lst=u,x=fa[u];i<=k&&x;i++)
        q[x].eb(u,lst,k-i),lst=x,x=fa[x];
    vector<int> id[k],pre[k],suf[k];
    rep(i,1,k-1){
        auto &a=vt[dep[u]+i];
        per(j,(int)a.size()-1,0){
            if(dfn[a[j]]<dfn[u]) break;
            id[i].eb(a[j]);
        }
        if(id[i].empty()) break;
        int sz=id[i].size();
        id[i].eb(0);
        suf[i].resize(sz+2);
        pre[i].resize(sz+2);
        reverse(rg(id[i]));
        rep(j,1,sz){
            pre[i][j]=++idx;
            G[idx].eb(pre[i][j-1],0);
            G[idx].eb(id[i][j],0);
        }
        per(j,sz,1){
            suf[i][j]=++idx;
            G[idx].eb(suf[i][j+1],0);
            G[idx].eb(id[i][j],0);
        }
        rep(j,1,sz) pos[id[i][j]]=j;
        L[u][i]=id[i][1],R[u][i]=id[i][sz];
    }
    L[u][0]=R[u][0]=u;
    auto &a=vt[dep[u]+k];
    per(j,(int)a.size()-1,0){
        if(dfn[a[j]]<dfn[u]) break;
        G[u].eb(a[j],1);
    }
    for(auto [v,lst,i]:q[u])if(id[i].size()||!i){
        if(!i){G[v].eb(u,1);continue;}
        if(!L[lst][i-1]) G[v].eb(suf[i][1],1);
        else{
            G[v].eb(pre[i][pos[L[lst][i-1]]-1],1);
            G[v].eb(suf[i][pos[R[lst][i-1]]+1],1);
        }
    }
    rep(i,1,k-1)for(int j:id[i]) pos[j]=0;
}
void misaka(){
    rep(i,1,idx) G[i].clear();tim=0;
    rep(i,1,n){
        vt[i].clear(),q[i].clear(),g[i].clear();
        rep(j,1,k) L[i][j]=R[i][j]=0;
        dep[i]=dfn[i]=pos[i]=fa[i]=0;
    }
    n=idx=read(),k=read();
    rep(i,2,n){
        int u=read(),v=read();
        g[u].eb(v);g[v].eb(u);
    }
    dfs(1,0);
    deque<int> q;
    rep(i,1,idx) dis[i]=1e9;
    dis[1]=0;q.eb(1);
    while(q.size()){
        int u=q.front();q.pop_front();
        for(auto [v,w]:G[u])if(dis[v]>dis[u]+w){    
            dis[v]=dis[u]+w;
            if(!w) q.push_front(v);
            else q.push_back(v);
        }
    }
    rep(i,2,n){
        if(dis[i]==1e9) printf("-1 ");
        else printf("%d ",dis[i]);
    }
    puts("");
}
bool __ed;
signed main(){
    #ifdef LOCAL_MSK
    atexit([](){
    debug("\n%.3lfs  ",(double)clock()/CLOCKS_PER_SEC);
    debug("%.3lfMB\n",abs(&__st-&__ed)/1024./1024);});
    #endif
    
    int T=read();
    while(T--) misaka();
    return 0;
}

```

---

### 题解 8：题解：AT_abc414_f [ABC414F] Jump Traveling

- 作者：aCssen（UID 534296）
- 发布时间：2025-07-15 17:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/826neyzy

### Solution

考虑 bfs，由于树上的点只有 $n$ 个，所以每次快速找到未到达的点复杂度就是正确的。

由于 $k$ 很小，邻域可以跳父亲转化为求 $O(k)$ 个某个点的子树中与这个点深度差为定值的所有点，而这个深度差是很小的，因此可以直接维护。也就是，用 $S_{x,i}$ 表示 $x$ 子树中与 $x$ 的深度差为 $i$ 且还未到达过的点集，那么每次直接遍历即可。走到一个点会影响到分别她到她的 $k$ 级祖先的一个点集，修改量是 $O(k)$ 的。而一个点也只会被放到 $k$ 个点集内，每找到一个点就要花费 $k$ 的代价删掉她，综上总复杂度是 $\mathcal{O}(nk)$ 的。

但是这里找点不能是跳父亲跳上来的方向上子树中的点，原因是路径会重复，那么首先记下来从哪个点 $pre$ 跳上来的。子树判定考虑改为 $dfn$ 区间，对每个点集按照 $dfn$ 排序，跳过 $dfn$ 在 $[L_{pre},R_{pre}]$ 之间的点即可。加上删除操作，用 set 维护。

### Code
```cpp
#include<bits/stdc++.h>
#define file(x) freopen(x".in","r",stdin);freopen(x".out","w",stdout);
using namespace std;
typedef __int128 ll;
namespace FastIO{
	template<typename T=int> T read(){
		T x=0;int f=1;char c=getchar();
		while(!isdigit(c)){if(c=='-') f=~f+1;c=getchar();}
		while(isdigit(c)){x=(x<<3)+(x<<1)+(c^48);c=getchar();}
		return x*f;
	}
	template<typename T> void write(T x){
		if(x<0){putchar('-');x=-x;}
		if(x>9) write(x/10);
		putchar(x%10+'0');
	}
	template<typename T> void Write(T x,char c='\n'){write(x);putchar(c);}
}
using namespace FastIO;
const int maxn=2e5+5;
int dep[maxn],f[maxn],ans[maxn],rval[maxn],L[maxn],R[maxn],cnt,K;
vector<int>e[maxn];
struct Node{
	int x;
};
bool operator < (Node A,Node B){
	return L[A.x]<L[B.x];
}
set<Node>son[maxn][22];
void Erase(int x){
	for(int i=0,p=x;i<=min(K,dep[x]-1);i++,p=f[p])
		son[p][i].erase((Node){x});
}
void dfs(int x,int fa){
	dep[x]=dep[f[x]=fa]+1;rval[L[x]=++cnt]=x;
	if(x!=1) for(int i=0,p=x;i<=min(K,dep[x]-1);i++,p=f[p])
		son[p][i].insert((Node){x});
	for(int y:e[x])
		if(y!=fa) dfs(y,x);
	R[x]=cnt;
}
void Yorushika(){
	int n=read();K=read();cnt=0;
	for(int i=1;i<=n;i++){
		e[i].clear();
		for(int j=0;j<=K;j++) son[i][j].clear();
	}
	for(int i=1;i<n;i++){
		int u=read(),v=read();
		e[u].push_back(v),e[v].push_back(u);
	}
	dfs(1,0);
	for(int i=2;i<=n;i++) ans[i]=-1;
	queue<int>q;q.push(1);
	while(!q.empty()){
		int x=q.front();q.pop();
		for(int i=0,p=x,pre=0;i<=min(K,dep[x]-1);i++,pre=p,p=f[p]){
			vector<int>del;
			auto pos=son[p][K-i].upper_bound((Node){rval[R[pre]]});
			for(auto now:son[p][K-i]){
				int y=now.x;
				if(L[y]>=L[pre]) break;
				ans[y]=ans[x]+1,q.push(y),del.push_back(y);
			}
			for(auto it=pos;it!=son[p][K-i].end();++it){
				int y=(*it).x;
				ans[y]=ans[x]+1,q.push(y),del.push_back(y);
			}
			for(int y:del) Erase(y);
		}
	}
	for(int i=2;i<=n;i++) Write(ans[i],' ');
	putchar('\n');
}
int main(){
	int Tc=read();
	while(Tc--) Yorushika();
	return 0;
}
```

---

### 题解 9：[ABC414F] Jump Traveling 题解.md

- 作者：cqbzlzm（UID 454478）
- 发布时间：2026-10-26 07:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wkge8kp1

线性做法，和 $k$ 无关。

长链剖分优化建图。具体的，对每个点 $u$ 往下距离为 $k$ 的点集合开个虚点 $in$ 和 $out$。$in\to x,x\to out$。

直接继承重儿子，然后把轻儿子合并上去，合并的时候要开新的 $in'$ 和 $out'$，避免自己向自己连边的情况。

时空 $O(n)$。

代码：

```cpp
int *in[MAXN + 5], *out[MAXN + 5];
int tot;
vector<pair<int, int> > T[MAXN * 5 + 5];
void add(int u, int v, int w) {
    T[u].push_back({v, w});
}
void dfs2(int u, int fa, bool flag) {
    if (flag) {
        in[u] = new int[mxdep[u] + 1];
        out[u] = new int[mxdep[u] + 1];
    }
    in[u][0] = ++tot;
    out[u][0] = ++tot;
    add(in[u][0], u, 0);
    add(u, out[u][0], 0);
    if (son[u]) {
        in[son[u]] = in[u] + 1;
        out[son[u]] = out[u] + 1;
        dfs2(son[u], u, 0);
    }
    for (int v : G[u]) {
        if (v == fa || v == son[u]) continue;
        dfs2(v, u, 1);
        for (int i = 0; i <= mxdep[v]; ++i) {
            if (k - i - 1 >= 1 && mxdep[u] >= k - i - 1) {
                add(out[v][i], in[u][k - i - 1], 1);
                add(out[u][k - i - 1], in[v][i], 1);
            }   
        }
        for (int i = 0; i <= mxdep[v]; ++i) {
            int In = ++tot, Out = ++tot;
            add(In, in[u][i + 1], 0);
            add(In, in[v][i], 0);
            add(out[u][i + 1], Out, 0);
            add(out[v][i], Out, 0);

            out[u][i + 1] = Out, in[u][i + 1] = In;
        }
    }
    if (mxdep[u] >= k) {
        add(out[u][k], u, 1);
        add(u, in[u][k], 1);
    }
}
```

---

### 题解 10：题解：AT_abc414_f [ABC414F] Jump Traveling

- 作者：RainWetPeopleStart（UID 1003108）
- 发布时间：2025-07-14 10:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vnuc2t6k

首先有一个比较明显的暴力，对于 $dis(i,j)=k$ 的点对 $(i,j)$ 连边，以 $1$ 为起点跑 bfs 求最短路，此时 $d_i$（图上从 $1$ 到 $i$ 的距离，不可达为 $-1$）就是答案，这样复杂度是 $O(n^2)$，无法通过。

考虑优化，假设当前 bfs 到 $u$，我们的暴力做法就是 $O(n)$ 找到能被 $d_u+1$ 更新的点 $v$ 构成的集合 $S$。

但是，此时每个点只被更新一次，所以如果我们能用 $O(|S|)$ 的代价求出 $S$，则总复杂度就是 $O(n)$。

对 $u$ 而言，枚举 $(u,v)$ 的 lca，这一部分是 $O(k)$ 的。

接下来对 lca 分类讨论。

- 如果 lca 为 $u$，则深度为 $dep_u+k$ 且在 $u$ 的子树里的点可以被更新。

- 否则如果 lca 为 $fa_v$，且 $v$ 是 $u$ 的 $c-1$ 级祖先，则深度为 $dep_{fa_v}+(k-c)$，在 $fa_v$ 的子树里且不在 $v$ 的子树里的点可以被更新。

拍到 dfn 序上考虑，相当于对 dep 为 $a$ 的点而言，删除 dfn 在 $[l,r]$ 之间的点。

开 $n$ 个 set，第 $i$ 个 set 维护 dep 为 $i$ 的点集即可。

复杂度 $O(nk\log n)$，或许可以做到 $O(nk+n\log n)$。

---

### 题解 11：题解：AT_abc414_f [ABC414F] Jump Traveling

- 作者：wwjjrr（UID 687621）
- 发布时间：2025-07-13 13:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a94qen3g

首先，如果能以某种方式跑广搜，使得遍历的无用状态比较少，就行了。直接广搜， $k$ 级邻域，无用状态多到爆炸。

此处，定义一个点的 $k$ 级父亲，为此点到根的路径上，与其距离为 $k$ 的点；定义一个点的 $k$ 级儿子，为此点子树内，与其距离为 $k$ 的点。

一个点的 $k$ 级邻域，由其 $0$ 级父亲的 $k$ 级儿子、其 $1$ 级父亲的 $k-1$ 级儿子……其 $k$ 级父亲的 $0$ 级儿子组成。其中多算了一些点，但是先别管。把每个点的 $0\sim k$ 级儿子存下来，由于每个点至多被存 $k$ 次，总的数量为 $O(nk)$ 级别。

但是，直接这样遍历没有优化。于是，对于每个点的每一个 $i$ 级儿子集合，开并查集，使得每个子并查集的根为下一个没有被遍历过的点。具体就类似于：

原来：
| $fa_1$ | $fa_2$ | $fa_3$ | $fa_4$ | $fa_5$ |
| :----------: | :----------: | :----------: | :----------: | :----------: |
| 1 | 2 | 3 | 4  | 5 |

一号点被用了：
| $fa_1$ | $fa_2$ | $fa_3$ | $fa_4$ | $fa_5$ |
| :----------: | :----------: | :----------: | :----------: | :----------: |
| 2 | 2 | 3 | 4  | 5 |

二号点被用了：
| $fa_1$ | $fa_2$ | $fa_3$ | $fa_4$ | $fa_5$ |
| :----------: | :----------: | :----------: | :----------: | :----------: |
| 2 | 3 | 3 | 4  | 5 |

路径压缩：
| $fa_1$ | $fa_2$ | $fa_3$ | $fa_4$ | $fa_5$ |
| :----------: | :----------: | :----------: | :----------: | :----------: |
| 3 | 3 | 3 | 4  | 5 |

这样就能快速跳过被访问过的点。但是，现在多遍历了些点。稍微观察一下，就会发现在 $o$ 点的 $i$ 级父亲的 $k-i$ 级儿子中， $o$ 点的 $i-1$ 级父亲的子树内的是不可行的，就是你走 $k$ 步路不能折回去 ( $i=0$ 或 $i=k$ 是例外)。于是，当我们发现遍历时去到了 $o$ 点的 $i-1$ 级父亲的子树内的点，就二分出第一个不在其中的点，接着用并查集往前走就行了。具体的，就用 dfs 序去进行判断。总复杂度 $O(nk\log n)$ 。
https://atcoder.jp/contests/abc414/submissions/67571652

---

