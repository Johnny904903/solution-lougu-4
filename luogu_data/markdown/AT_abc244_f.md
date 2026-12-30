# AT_abc244_f [ABC244F] Shortest Good Path

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc244_f

## 题目描述

给定一个包含 $N$ 个顶点和 $M$ 条边的简单（无自环且无重边）且连通的无向图。  
对于 $i = 1, 2, \ldots, M$，第 $i$ 条边连接顶点 $u_i$ 和顶点 $v_i$。

满足以下两个条件的整数序列 $(A_1, A_2, \ldots, A_k)$ 被称为长度为 $k$ 的**路径**：

- 对于所有 $i = 1, 2, \ldots, k$，有 $1 \leq A_i \leq N$。
- 对于所有 $i = 1, 2, \ldots, k-1$，顶点 $A_i$ 和顶点 $A_{i+1}$ 之间有一条边直接相连。

空序列也被视为长度为 $0$ 的路径。

设 $S = s_1s_2\ldots s_N$ 是一个仅由 $0$ 和 $1$ 组成的长度为 $N$ 的字符串。当路径 $A = (A_1, A_2, \ldots, A_k)$ 满足下述条件时，称路径 $A$ 是关于 $S$ 的**好路径**：

- 对于所有 $i = 1, 2, \ldots, N$，满足以下条件：
  - 若 $s_i = 0$，则 $A$ 中 $i$ 出现的次数为偶数。
  - 若 $s_i = 1$，则 $A$ 中 $i$ 出现的次数为奇数。

对于所有可能的 $S$（即所有长度为 $N$ 的仅由 $0$ 和 $1$ 组成的字符串，共有 $2^N$ 个），请输出“关于 $S$ 的好路径中最短的路径长度”的总和。

在本题的约束下，可以保证无论选择哪一个由 $0$ 和 $1$ 组成的长度为 $N$ 的字符串 $S$，都至少存在一个关于 $S$ 的好路径。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$  
> $u_1$ $v_1$  
> $u_2$ $v_2$  
> $\vdots$  
> $u_M$ $v_M$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3 2
1 2
2 3
```

### 样例输出 #1

```text
14
```

### 样例输入 #2

```text
5 5
4 2
2 3
1 3
2 1
1 5
```

### 样例输出 #2

```text
108
```

## 提示

## 约束

- $2 \leq N \leq 17$
- $N-1 \leq M \leq \frac{N(N-1)}{2}$
- $1 \leq u_i, v_i \leq N$
- 给定的图是简单且连通的
- 输入均为整数

## 样例解释 1

- 当 $S = 000$ 时，空序列 $()$ 是关于 $S$ 的最短好路径，其长度为 $0$。
- 当 $S = 100$ 时，$(1)$ 是关于 $S$ 的最短好路径，其长度为 $1$。
- 当 $S = 010$ 时，$(2)$ 是关于 $S$ 的最短好路径，其长度为 $1$。
- 当 $S = 110$ 时，$(1, 2)$ 是关于 $S$ 的最短好路径，其长度为 $2$。
- 当 $S = 001$ 时，$(3)$ 是关于 $S$ 的最短好路径，其长度为 $1$。
- 当 $S = 101$ 时，$(1, 2, 3, 2)$ 是关于 $S$ 的最短好路径，其长度为 $4$。
- 当 $S = 011$ 时，$(2, 3)$ 是关于 $S$ 的最短好路径，其长度为 $2$。
- 当 $S = 111$ 时，$(1, 2, 3)$ 是关于 $S$ 的最短好路径，其长度为 $3$。

因此，所求答案为 $0 + 1 + 1 + 2 + 1 + 4 + 2 + 3 = 14$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_abc244_f [ABC244F] Shortest Good Path

- 作者：Sum_Fpy（UID 1436148）
- 发布时间：2026-01-22 18:37
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/pqvh2odv

考虑状态压缩。

可以设 $dp_{i,u}$ 表示当前的 $S$ 字符串状态为 $i$，且该路径终点为 $u$ 的最小长度，对于一个点，多走一次就会让 $i$ 相对应的第 $u$ 位从偶数状态变成奇数状态，或从奇数状态变为偶数状态，也就是相当于取反操作。于是就有了 $dp_{i,u}=dp_{i⊕2^v,v}+1$ 这一转移式子。考虑到是图上问题，所以使用 BFS 求值，每一次把新增入的状态加进队列里就行了。

初始化令 $dp_{2^i,i}=1$，其余设为正无穷。

放一下 BFS 的代码

```cpp
while(!mine.empty()){
  int s=mine.front().first,x=mine.front().second;
  mine.pop();
  for(int i=head[x];i;i=E[i].nxt){
    int v=E[i].to,p=s^(1<<v);
    if(dp[p][v]!=res) continue;//res是正无穷
    dp[p][v]=dp[s][x]+1;
    mine.push({p,v});
  }
}
```

---

### 题解 2：ABC244F题解

- 作者：黑部奈叶香（UID 714821）
- 发布时间：2022-12-27 20:52
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/wrmhnwd9

看到 $ N \leq 17 $ 果断状压。

类似旅行商问题的思路，考虑算出两两之间的最短路之后直接相加即可。

每个点出现次数的奇偶性可以视为异或，因为异或满足偶数次操作抵消的性质。

于是记录两个状态：当前集合和最后点的编号，则显然对于每一条连边 $ (u,v) $ 都可以从 $ dp_{S,u} $ 转移到 $ dp_{S \oplus 2^v,v} $，然后直接暴力 bfs 预处理距离，最后直接取所有距离的最小值即可。

总时间复杂度 $ \mathcal{O}(2^N \times N^2) $，可以通过。

代码：

```cpp
#import <bits/stdc++.h>
using namespace std;
vector<int>g[18];
int n, m, u, v;
int dp[1 << 17 + 1][18];
queue<pair<int, int>>q;
int main() 
{
	cin>>n>>m;
	while(m--) 
    {
		cin>>u>>v;
		u--,v--; 
		g[u].push_back(v);
		g[v].push_back(u);
	}
	int N=1<<n;
	for(int i=0;i<=N;i++)
    for(int j=0;j<=n;j++)
    dp[i][j]=1e9;
	for(int i=0;i<n;i++) 
    {
		dp[1<<i][i]=1;
		q.push({1<<i,i});
	}
	while(q.size()) 
    {
		auto [s, u]=q.front(); 
        q.pop();
		for (auto v:g[u]) 
        {
			int ns=s ^ (1 << v);
			if (dp[ns][v]!=1e9)
            continue;
			dp[ns][v]=dp[s][u]+1;
			q.push({ns,v});
		}
	}
	long long ans=0;
	for(int s=1;s<N;s++) 
    {
		int temp=1e9;
		for(int u=0;u<n;u++) 
		temp=min(temp,dp[s][u]);
		ans+=temp;
	}
	cout<<ans;
}
```

---

### 题解 3：题解：AT_abc244_f [ABC244F] Shortest Good Path

- 作者：Meovow（UID 737873）
- 发布时间：2026-08-04 17:19
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/39vw3op6

### [题目传送门](https://www.luogu.com.cn/problem/AT_abc244_f)

#### 题意简化

给定一个无向连通图，存在 $2^n$ 种 $01$ 串 $S$，每种串规定每个顶点在路径中出现次数为奇 / 偶数。输出所有合法串的最短路径长度之和。

#### solution

看到数据范围：$N \le 17$，容易想到状压。

1. 状态 $(tt, u)$：$tt$ 为奇偶状态，$u$ 是路径的终点，$dis_{tt,u}$ 存到达该状态的最短路径长度；
2. 转移：$u$ 的邻点 $v$，新的奇偶状态为 $tt \oplus (1 << v)$，长度 $+1$，未访问则更新入队；
3. $res_{tt}$ 记录该状态所有终点的最小距离，$res_0 = 0$ 对应空路径长度 $0$；
4. 遍历全部状态累加 $res$ 得到答案。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 3e5 + 5, INF = 1e18;
struct node {
    int tt, u;
};
queue<node> q;
int n, m, dis[N][25], res[N];
vector<int> g[N];
void bfs() {
    for (int i = 0; i < n; i++) {
        if (!dis[1 << i][i]) {
            dis[1 << i][i] = 1;
            q.push({1 << i, i});
            res[1 << i] = min(res[1 << i], 1ll);
        }
    }
    while (!q.empty()) {
        node hh = q.front();
        q.pop();
        int u = hh.u, tt = hh.tt;
        for (int v : g[u]) {
            int tmp = tt ^ (1 << v);
            if (!dis[tmp][v]) {
                dis[tmp][v] = dis[tt][u] + 1;
                q.push({tmp, v});
                res[tmp] = min(res[tmp], dis[tt][u] + 1);
            }
        }
    }
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> n >> m;
    int maxx = (1 << n) - 1;
    fill(res + 1, res + maxx + 1, INF);
    res[0] = 0;
    for (int i = 1, u, v; i <= m; i++) {
        cin >> u >> v;
        g[u - 1].push_back(v - 1);
        g[v - 1].push_back(u - 1);
    }
    bfs();
    int ans = 0;
    for (int i = 0; i <= maxx; i++) {
        if (res[i] != INF) {
            ans += res[i];
        }
    }
    cout << ans;
    return 0;
}

---

### 题解 4：题解：AT_abc244_f [ABC244F] Shortest Good Path

- 作者：lyas145（UID 1033922）
- 发布时间：2025-01-09 21:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/plp92giz

题目在[这里](https://www.luogu.com.cn/problem/AT_abc244_f)。

## 解题思路

$N \le 17$，一看就是状压。

在这篇题解中，我们把 $S$ 当成一个二进制数。

注意一下，我喜欢这样写：节点编号从 $1$ 开始，第 $i$ 个节点的状态对应二进制数的第 $i-1$ 位。

从题目中可以得出，路径长度是**经过的点的数量**，相当于**点权是 $1$**，路径长度是**经过的点的点权和**，并且是要求出**最短**的好路径。

似乎和 **bfs** 有点关系？

不是似乎，是一定有关系！

于是我们可以令 **$f_{u,j}$ 表示以 $u$ 为终点且 $S$ 是 $j$ 时的最短好路径长度**，然后从每个点开始进行 **bfs**（注意别走重了）。在转移过程中（假设从 $u$ 到 $v$ 进行转移且 $u$ 和 $v$ 之间有边），$S$ 的第 $v-1$ 位需要改变，这可以直接异或一下，因为一定是**奇变偶**或**偶变奇**，转移为：

$$f_{v,j\oplus 2^{v-1}}=f_{u,j}+1$$

具体的一些其他细节可以看代码。

## 码儿

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=20,M=1<<17,INF=0x3f3f3f3f;
int n,m,ans;
int f[N][M];
bool dis[N][N];        //我用邻接矩阵存的图。
struct Node{int u,s;}; //u 和 s 的含义分别与 f 的第一维和第二维相同。
queue<Node> q;
inline int read() {    //快读。
	int x=0;
	char c=getchar();
	while (!isdigit(c)) {c=getchar();}
	while (isdigit(c)) {x=(x<<3)+(x<<1)+(c^48);c=getchar();}
	return x;
}
void bfs() {
	while (!q.empty()) {
		Node u=q.front();
		q.pop();
		for (int v=1;v<=n;v++) {
			if (!dis[u.u][v]) {continue;}          //没边就不走。
			if (f[v][u.s^(1<<v-1)]<INF) {continue;}//之前走过了也不走。
			q.push({v,u.s^(1<<v-1)});              //加入队列。
			f[v][u.s^(1<<v-1)]=f[u.u][u.s]+1;      //更新 f 数组。
		}
	}
}
int main() {
	memset(f,0x3f,sizeof f);       //把 f 初始化为正无穷。
	n=read();m=read();
	while (m--) {
		int a=read(),b=read();
		dis[a][b]=dis[b][a]=1;
	}
	for (int i=1;i<=n;i++) {
		//若 S 的每一位都是 0，那就最好一个点也别去，最短好路径长度就是 0。
		f[i][0]=0;
		q.push({i,0});
	}
	bfs();
	for (int i=1;i<1<<n;i++) {     //统计答案。
		int t=INF;
		for (int j=1;j<=n;j++) {t=min(t,f[j][i]);}
		ans+=t;
	}
	printf("%d\n",ans);
	return 0;
}
```

Thanks for reading！

---

### 题解 5：先读题

- 作者：Alastair（UID 576639）
- 发布时间：2023-12-29 15:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/nfub9d4h

考虑状态设计：

状态：$(S,u,cnt)$ 表示当前路径是字符串 $S$ 的好路径，当前在点 $u$，路径长度为 $cnt$。

转移：$(S,u,cnt) \rightarrow (S \oplus 2^v, v,cnt+1)$，其中 $v$ 和 $u$ 有一条连边。

初始状态：$(2^i, i,1)$

可以发现转移是没有拓扑序，而转移的代价都是 $1$，从而考虑广度优先搜索。

代码如下：

```cpp
#include<bits/stdc++.h>

using namespace std;

const int N = 18, M = (1 << 18);

struct Node{
    int s, u, cnt;
}que[0];

bool vis[M][N];
vector<int> g[N];
int n, m, ans, head = 1, tail, dp[M];

void Record(int s, int u, int cnt){
    if(vis[s][u]){
        return ;
    }
    que[++tail] = {s, u, cnt};
    dp[s] = min(dp[s], cnt), vis[s][u] = 1;
}

int main(){
	cin >> n >> m;
    for(int i = 1, u, v; i <= m; i++){
        cin >> u >> v, --u, --v;
        g[u].push_back(v), g[v].push_back(u);
    }
    for(int i = 1; i < (1 << n); i++){
        dp[i] = 1e4;
    } 
    for(int i = 0; i < n; i++){
        Record(1 << i, i, 1);
    }
    while(head <= tail){
        Node q = que[head++];
        for(int v : g[q.u]){
            Record(q.s ^ (1 << v), v, q.cnt + 1);
        }
    }
    for(int i = 1; i < (1 << n); i++){
        ans += dp[i];
    }
    cout << ans;
	return 0;
}
```

---

### 题解 6：题解：AT_abc244_f [ABC244F] Shortest Good Path

- 作者：ivyjiao（UID 578029）
- 发布时间：2025-07-23 16:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bmatw2wa

状压，设第 $i$ 位为 $i$ 走过次数的奇偶性，$1$ 为奇数，$2$ 为偶数。

令 $dp_{u,j}$ 为当前走到 $u$，状态为 $j$ 的最短的路径长度。

使用 bfs，初始状态是 $(u,0)$，全部扔进队列，每次把一个点转移到与它有边相连的点，转移方程是 $dp_{v,j\oplus 2^{v-1}}=dp_{u,j}+1$，然后将新点入队。

长度大的点一定后入队，所以能保证答案最小。记得记一下搜过的点不要再搜了。

最后得到的答案就是每个 $j$ 长度最小的点的长度。

代码：

```cpp
#include<bits/stdc++.h>
#define PII pair<int,int>
#define fi first
#define se second
#define INF 0x3f3f3f3f
using namespace std;
const int N=21,M=(1<<17)+1;
int n,m,u,v,dp[N][M],ans;
vector<int>G[N];
queue<PII>q;
int main(){
    cin>>n>>m;
    for(int i=1;i<=m;i++){
        cin>>u>>v;
        G[u].push_back(v);
        G[v].push_back(u);
    }
    memset(dp,INF,sizeof dp);//随便赋个初值，赋成-1也行。
    for(int i=1;i<=n;i++){
    	dp[i][0]=0;
    	q.push({i,0});
    }
    while(q.size()){
        PII u=q.front();
        q.pop();
        for(int i=0;i<G[u.fi].size();i++){
        	int v=G[u.fi][i];
			if(dp[v][u.se^(1<<v-1)]!=INF) continue;
            q.push({v,u.se^(1<<v-1)});
            dp[v][u.se^(1<<v-1)]=dp[u.fi][u.se]+1;
        }
    }
    for(int i=1;i<1<<n;i++){
        int cnt=INF;
        for(int j=1;j<=n;j++) cnt=min(cnt,dp[j][i]);
        ans+=cnt;
    }
    cout<<ans;
}
```

---

### 题解 7：题解：AT_abc244_f [ABC244F] Shortest Good Path

- 作者：skimlight（UID 1035321）
- 发布时间：2026-08-05 08:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5akus4cd

## 暴力

从每个点出发做 BFS，状态中记录当前节点和当前路径访问点的奇偶性，搜索所有状态。

状态数：节点数 $n$ 乘以可能的奇偶性状态数 $2^n$，总状态 $n\times2^n$。

转移：每次移动到邻居，更新对应点的奇偶位。

对每个起点都要进行一次完整搜索，总复杂度当 $n=17$ 时显然不可接受。

## 优化

因为 $n\le17$ 我们还能想到状态压缩的思想。

状态设计：
用二元组 $(state,u)$ 表示当前路径经过的点集的奇偶性状态为 $state$（二进制第 $i$ 位为 $1$ 表示点 $i$ 出现奇数次），且当前所在节点为 $u$。

转移：$(state,u)$ 沿边 $(u,v)$ 走一步，新状态变为 $(state\oplus(2^v),v)$，路径长度加 $1$。

初始化（多元起点）：
因为路径可以从任意点开始，且初始路径只包含该点（出现 $1$ 次，奇数次），所以对所有点 $i$，初始状态为 $(2^i,i)$，距离设为 $1$。

用 BFS 一次性处理所有初始状态，遍历分层图，第一次访问某状态时的距离即为该状态的最短路径长度。最后对于每个非零状态 $s$，取 $res_s=\min(dis_{s,u})$，累加即为答案。

注：$S=0$ 时代表空序列，不计入答案。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
using pii = pair<int, int>;
const int N = 17, inf = 1e9;
int n, m;
int dis[(1 << N) + 5][N], res[(1 << N) + 5];
vector<int> g[N + 5];
queue<pii> q;
void record(int s, int u, int step)
{
	if (dis[s][u] != -1)
		return ;
	dis[s][u] = step;
	q.push({s, u});
	res[s] = min(res[s], dis[s][u]);
}
void bfs()
{
	for (int i = 0; i < n; ++ i)
		record((1 << i), i, 1);
	while (!q.empty())
	{
		pii x = q.front();
		q.pop();
		int s = x.first, u = x.second; 
		for (auto v:g[u])
			record(s ^ (1 << v), v, dis[s][u] + 1);
	}
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> m;
	for (int i = 0; i < (1 << n); ++ i)
	{
		res[i] = inf;
		for (int j = 0; j < n; ++ j)
			dis[i][j] = -1;
	}
	for (int i = 1; i <= m; ++ i)
	{
		int u, v;
		cin >> u >> v;
		u --, v --;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	bfs();
	int ans = 0;
	for (int i = 1; i < (1 << n); ++ i)
	{
		if (res[i] != inf)
			ans += res[i];
	}
	cout << ans;
	return 0;
}
```

---

### 题解 8：题解：AT_abc244_f [ABC244F] Shortest Good Path

- 作者：#SUSPENDED#（UID 642173）
- 发布时间：2024-08-27 20:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/954j5wc8

### 阅读题面

我们观察这道题的题面，已经发现了两个特点。

  - $n\le 17$，很小。
  - 题面上有一个图，并且还是一个无向图。
  - 题面明确给出了“二进制数” $S$。
我们想想，一道题 $n$ 很小，有一个图，要用二进制，那么这道题是什么？对了，这不就是一个 TSP 旅行商问题吗？

[关于 TSP 旅行商到底是个什么东西](https://www.luogu.com.cn/problem/P1171)

### 构建思路

其实这道题并不是板子 TSP 旅行商问题，但是我们可以应用板子的思想。

我们想想，“若 $s_i=0$，则 $A$ 中有偶数个 $i$”和“若 $s_i=1$，则 $A$ 中有奇数个 $i$”这两个条件是在提醒我们什么？

如果我们认为每一个点都有两种颜色，黑色和白色，开始的时候每个点都视为白色，我们每走过这个点一次就反转一次颜色，那么我们想，这个点是不是走过奇数次之后，它的颜色是黑色？是不是走过偶数次之后，它的颜色是白色？

那么这道题的重头戏来了：异或。__我们不要根据 $S$ 去构造“好路径”，相反，我们应当走完所有路径之后，看每个 $S$ 的最短“好路径”是多长__。

那么这道题的解法也就出来了。第一步，我们要建图。

```cpp
for(int i=1,u,v;i<=m;++i){
	scanf("%d%d",&u,&v);
	--u,--v;//下标是从0开始的
	g[u].push_back(v);
	g[v].push_back(u);
}
```

建完图之后，我们要执行 $dp$ 数组的初始化。怎么初始化呢？

首先我们把 $dp$ 数组赋值为一个极大值。
```cpp
for(int i=0;i<(1<<n);++i){
	for(int j=0;j<n;++j){
		dp[i][j]=2100000000;
	}
}
```

其次，我们来想想，如果我们只走一个点，也即 $S$ 的二进制表示中只有一个 $1$，那么 $S$ 的“好路径”长度是不是一定是 $1$？所以我们应该这样做：

```cpp
for(int i=0;i<n;++i){
	dp[1<<i][i]=1;
	q.push({1<<i,i});
}
```

然后跑 Dijkstra。这里一定要注意，你 Dijkstra 的 `pair<int,int>` 到底表示的是什么？还是{距离，点编号}吗？不是的，你应当储存{状态，点编号}。

```cpp
while(q.size()){
	PII t=q.front();
	q.pop();
	int st=t.first,u=t.second;
	for(int v:g[u]){
		int newst=st^(1<<v);
		if(dp[newst][v]==2100000000){//这个点没有被更新过
			dp[newst][v]=dp[st][u]+1;
			q.push({newst,v});
		}
	}
}
```

最后就可以统计答案了。

```cpp
long long ans=0;
for(int st=1;st<(1<<n);++st){
	int tmp=2100000000;
	for(int u=0;u<n;++u){
		tmp=min(tmp,dp[st][u]);
	}
	ans+=tmp;
}
```

那么这道题就这样圆满的结束了。个人觉得自己讲得不很清楚，如果您没有听懂，或者您认为我可以从哪些方面优化这个题解，可以在评论区吱个声；如果您觉得我讲得好，请点一个赞，谢谢

---

