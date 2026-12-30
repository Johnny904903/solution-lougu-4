# AT_abc416_f [ABC416F] Paint Tree 2

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 树形 DP
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc416_f

## 题目描述

给定一棵有 $N$ 个顶点的树 $T$，顶点编号为 $1$ 到 $N$，以及一个整数 $K$。第 $i$ 条边 $(1 \leq i \leq N-1)$ 连接顶点 $U_i$ 和顶点 $V_i$。此外，每个顶点 $i$ $(1 \leq i \leq N)$ 上写有一个整数 $A_i$。初始时，所有顶点都被涂成白色。

你可以进行 $0$ 次或多次、最多 $K$ 次如下操作：

- 选择树 $T$ 上一条路径，要求该路径上的所有顶点当前都是白色。然后，将该路径上的所有顶点涂成黑色。

操作结束后，请求所有被涂成黑色的顶点上所写整数之和的最大可能值。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $K$  
> $A_1$ $A_2$ $\ldots$ $A_N$  
> $U_1$ $V_1$  
> $U_2$ $V_2$  
> $\vdots$  
> $U_{N-1}$ $V_{N-1}$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 1
1 2 4 8
1 2
1 3
1 4
```

### 样例输出 #1

```text
13
```

### 样例输入 #2

```text
7 2
1 2 3 4 5 6 7
1 2
1 3
2 4
2 5
3 6
3 7
```

### 样例输出 #2

```text
27
```

### 样例输入 #3

```text
11 3
1 9 1 3 7 9 10 9 7 3 4
7 8
2 7
5 7
3 4
7 11
1 9
1 10
3 6
1 7
3 7
```

### 样例输出 #3

```text
52
```

## 提示

## 限制条件

- $2 \leq N \leq 2 \times 10^5$
- $1 \leq K \leq 5$
- $1 \leq A_i \leq 10^9$
- $1 \leq U_i < V_i \leq N$
- 给定的图是一棵树
- 输入的所有值均为整数

## 样例解释 1

如果选择以顶点 $3,4$ 为端点的路径，则可以将顶点 $1,3,4$ 涂成黑色。这种情况下，被涂成黑色的顶点上整数之和为 $1+4+8=13$。无法使被涂成黑色的顶点上整数之和超过 $13$，因此输出 $13$。

## 样例解释 2

例如，可以通过如下操作使被涂成黑色的顶点上整数之和为 $27$：

- 选择以顶点 $4,5$ 为端点的路径，将顶点 $2,4,5$ 涂成黑色。
- 选择以顶点 $6,7$ 为端点的路径，将顶点 $3,6,7$ 涂成黑色。

无法使被涂成黑色的顶点上整数之和超过 $27$，因此输出 $27$。

由 ChatGPT 4.1 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：AT_abc416_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-07-27 15:15
- 点赞：33
- 原文链接：https://www.luogu.com.cn/article/x7o2p973

某机房同学说[此题简化版](https://www.luogu.com.cn/problem/CF633F)都是紫，有点恐怖。但是发现这个 F 其实上并没有想象中那么难，之前评紫或许是因为远古题评分高吧。现在这个简化版已经降下来了，成了一个绿题。

题目意思就是说，给你一棵有 $n$ 个节点的树，每个节点上都有一个点权 $a_i$。现在要求你在树上选择若干条（可以不选，但最多选 $k$ 条）**互不相交**的链，问最终这若干条链所经过的点的点权之和的和最大是多少，输出这个最大值。

$2 \le n \le 2 \times 10^5$，$1 \le a_i \le 10^9$，$1 \le k \le 5$。

注意到这个 $k$ 特小，~~启发我们乱搞~~。

由于是一棵树，又是统计最大值，而且还是 F 的这个难度，合理猜测正解是树形 DP。~~恭喜你猜对了！~~

当只考虑节点 $u$ 的子树时，针对 $u$ 这个节点只有以下三种情况：

- 选择的链中没有任何一条链包含 $u$ 节点。
- 选择的链中有一条包含了 $u$ 节点，并且 $u$ 节点还是这条链的某个端点。
- 选择的链中有一条包含了 $u$ 节点，但 $u$ 节点并不是这条链中的端点。

分别用 $0 / 1 / 2$ 表示以上三种情况。

那么状态设计就很显然了，$dp_{u,i,j}$ 表示当前考虑 $u$ 的子树，一共选择了 $i$ 条链，并且 $u$ 节点的情况为 $j$。

初始化 $dp_{u,0,0}=0$，$dp_{u,1,1}=dp_{u,1,2}=a_u$，其他均为极小值。

令 $1$ 为根跑 DFS，枚举 $u$ 的儿子 $v$，先往下收集到 $v$ 的信息，再及时进行转移。

转移分以下三种情况：

1. 直接合并类：
    - 直接枚举 $u$ 原本的链数 $i$ 以及 $v$ 子树的链数 $j$，然后合并两个即可。需枚举情况，这里让 $u$ 原本情况为 $p$，$v$ 子树情况为 $q$。转移方程 $dp_{u,i+j,p} = \max( dp_{u,i+j,p} , dp_{u,i,p} + dp_{v,j,q} )$。
2. 链上增点类：
    - 如果 $v$ 子树中有某条链以 $v$ 为某个端点，那么可以直接让 $u$ 节点加到这条链上。当然了，$u$ 原本底下有的也要算上，不过情况为 $0$。转移后情况是 $1$，因为 $u$ 就成为了新的端点了。转移方程 $dp_{u,i+j,1} = \max( dp_{u,i+j,1} , dp_{u,i,0} + dp_{v,j,1} + a_u )$。
3. 合并两链类：
    - 这种类型就是，如果 $u$ 原本就有一条链 $u$ 是端点，$v$ 子树中也有一条链 $v$ 是端点，那么可以借助 $u$ 到 $v$ 的这条边将这两条链合并为一个链进行转移。当然了，合并之前两个的情况都是 $1$，但合并之后 $u$ 可就不是端点了，所以情况是 $2$。转移方程 $dp_{u,i+j-1,2} = \max( dp_{u,i+j-1,2} , dp_{u,i,1} + dp_{v,j,1} )$。

转移时为避免重复转移这一条链，可以先开一个 $tmp$ 暂存下答案，这一轮全部转移完成后再对 $dp$ 数组进行更新。

最终答案 $ans$ 为 $\max\{dp_{1,i,j}\}$，其中 $i$ 从 $0 \sim k$ 而 $j$ 从 $0 \sim 2$。

时间复杂度 $O(n \times k^2)$。由于情况数的表示，时间复杂度中还拥有 $9$ 的常数。

最后给各位贴上~~经过无限次压行后变得~~很短的代码！

```cpp
#include<bits/stdc++.h>
#define LL long long
#define pb push_back
using namespace std;
const int N = 2e5+5;vector<int> g[N];
LL n,k,a[N],dp[N][10][5],tmp[10][5],ans;
void change(int u,int v){
    memset(tmp,-0x3f,sizeof(tmp));
    for(int i=0;i<=k;i++)for(int j=0;j<=k;j++){
        if(i+j<=k)for(int p=0;p<3;p++)for(int q=0;q<3;q++)
            tmp[i+j][p]=max(tmp[i+j][p],dp[u][i][p]+dp[v][j][q]);
        if(i+j<=k)tmp[i+j][1]=max(tmp[i+j][1],dp[u][i][0]+dp[v][j][1]+a[u]);
        if(i+j>0&&i+j-1<=k)tmp[i+j-1][2]=max(tmp[i+j-1][2],dp[u][i][1]+dp[v][j][1]);
    }
    for(int i=0;i<=k;i++)for(int j=0;j<3;j++)
        dp[u][i][j]=max(dp[u][i][j],tmp[i][j]);return;
}
void DFS(int u,int fa){
    dp[u][0][0]=0,dp[u][1][1]=a[u],dp[u][1][2]=a[u];
    for(int v:g[u])if(v^fa)DFS(v,u),change(u,v);return;
}
int main(){
    cin>>n>>k;for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=1;i<n;i++){int x,y;cin>>x>>y;g[x].pb(y),g[y].pb(x);}
    memset(dp,-0x3f,sizeof(dp));DFS(1,0);ans=-0x3f3f3f3f3f3f3f3f;
    for(int i=0;i<=k;i++)for(int j=0;j<3;j++)ans=max(ans,dp[1][i][j]);cout<<ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦点一个小小的赞，真是太感谢啦！

---

### 题解 2：AT_abc416_f [ABC416F] Paint Tree 2 题解

- 作者：_SLIDE_（UID 1045961）
- 发布时间：2025-12-19 16:48
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/c6selw7t

纪念我的第一道独自做的蓝色树 DP。

发现 $K$ 很小，猜测复杂度大概 $O(NK)$，这启示我们树形 DP。

为了方便状态转移，考虑将每颗子树分三种情况处理：不选根、选根但是不能连到上面、选根并能连到上面。$dp_{u,0/1/2,x}$ 表示以 $u$ 为根，情况为 $0/1/2$，选中了 $x$ 条链的子树最大答案。

转移很暴力，设点 $u$ 是点 $v$ 父亲。
$$
dp_{u,0,x}\larr\max_{y\le x,0\le t\le 2}\{dp_{u,0,x-y}+dp_{v,t,y}\}\\
dp_{u,1,x}\larr\max_{y\le x,0\le t\le 2}\{dp_{u,1,x-y}+dp_{v,t,y}\}\\
dp_{u,2,x}\larr\max_{y\le x,0\le t\le 2}\{dp_{u,2,x-y}+dp_{v,t,y}\}\\
dp_{u,2,x}\larr\max_{y\le x}\{dp_{u,0,x-y}+dp_{v,2,y}+a_u\}\\
dp_{u,1,x}\larr\max_{y\le x}\{dp_{u,2,x-y+1}+dp_{v,2,y}\}\\
dp_{u,2,x}\larr dp_{u,0,x-1}+a_u
$$
前三个转移表示 $u,v$ 所在链不同，第四个表示 $v$ 是 $u$ 连的第一个儿子，第五个表示 $v$ 是 $u$ 连的第二个儿子，最后一个表示 $u$ 单独成链。

状态 $N\times K\times 3=O(NK)$，转移 $O(K)$，总复杂度 $O(NK^2)$。
:::success[AC 代码]{open}
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll= long long;
const int N=200005;
vector<int> g[N];
int n,k,a[N];
ll dp[N][3][6];
ll ry(int u,int x) {
	return max({dp[u][0][x],dp[u][1][x],dp[u][2][x]});
}
void upd(ll& x,ll y) {
	if(y>x) x=y;
}
void dfs(int u,int fa) {
	for(int i=0;i<3;i++)
		for(int j=0;j<=k;j++)
			dp[u][i][j]=-1e16;
	dp[u][0][0]=0;
	ll la[3][6];
	for(int& v: g[u]) if(v!=fa) {
		dfs(v,u);
		for(int i=0;i<3;i++)
			for(int j=0;j<=k;j++)
				la[i][j]=dp[u][i][j];
		for(int x=1;x<=k;x++) {
			for(int y=1;y<=x;y++) {
				upd(dp[u][0][x],la[0][x-y]+ry(v,y));
				upd(dp[u][2][x],la[2][x-y]+ry(v,y));
				upd(dp[u][2][x],la[0][x-y]+dp[v][2][y]+a[u]);
				upd(dp[u][1][x],la[1][x-y]+ry(v,y));
				upd(dp[u][1][x],la[2][x-y+1]+dp[v][2][y]);
			}
		}
	}
	for(int i=1;i<=k;i++)
		upd(dp[u][2][i],dp[u][0][i-1]+a[u]);
}
int main() {
	cin.tie(nullptr)->sync_with_stdio(false);
	cin>>n>>k;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	for(int u,v,i=1;i<n;i++) {
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	dfs(1,0);
	ll ans=-1e16;
	for(int i=0;i<=k;i++)
		upd(ans,ry(1,i));
	cout<<ans;
	return 0;
}
```
:::

---

### 题解 3：Paint Tree 题解

- 作者：Louis_lxy（UID 1203411）
- 发布时间：2025-07-27 12:37
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/g02vjwml

> 给你一棵树，让你找到 $k$ 条不交的链，使得它们上的点的点权和最大。

如果要暴力做，需要考虑如何合并儿子，并不好做。

但是较为常见的，我们令 $f(i,j,0/1/2)$ 表示处理到 $i$，选了 $j$ 条链，根垂下去 $0$ 或 $1$ 或 $2$ 条链的最大价值。每次就是将一个儿子的答案并到它父亲那里。

然后就可以了，注意这么写有点边界。

code:

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 2e5 + 10, K = 10;
int n, k, a[N], f[N][K][3];
vector<int> e[N];

void solve(int u, int fa) {
	f[u][1][1] = a[u];
	for (int v : e[u])
		if (v != fa) {
			solve(v, u);
			for (int i = k; i >= 0; --i)
				for (int j = 0; j <= i; ++j) {
					if (j) f[u][i][2] = max(f[u][i - j + 1][1] + f[v][j][1], f[u][i][2]);
					f[u][i][2] = max(f[u][i - j][2] + max({ f[v][j][0], f[v][j][1], f[v][j][2] }), f[u][i][2]);
					if (j && i - j) f[u][i][1] = max({ f[u][i - j][0] + a[u] + f[v][j][1], f[u][i - j][1] + max({ f[v][j][0], f[v][j][1], f[v][j][2] }), f[u][i][1] });
					else if (j) f[u][i][1] = max(f[u][i - j][0] + a[u] + f[v][j][1], f[u][i][1]);
					f[u][i][0] = max(f[u][i - j][0] + max({ f[v][j][0], f[v][j][1], f[v][j][2] }), f[u][i][0]);
				}
		}
}

signed main() {
	ios::sync_with_stdio(0), cin.tie(0);
	cin >> n >> k;
	for (int i = 1; i <= n; ++i) cin >> a[i];
	for (int i = 1, u, v; i < n; ++i) {
		cin >> u >> v;
		e[u].emplace_back(v);
		e[v].emplace_back(u);
	}
	solve(1, 0);
	int res = 0;
	for (int i = 1; i <= k; ++i)
		res = max(res, max({ f[1][i][0], f[1][i][1], f[1][i][2] }));
	cout << res;
	return 0;
}
```

---

### 题解 4：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：XCDRF（UID 685825）
- 发布时间：2025-07-28 14:48
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/pdr1r4jl

# AT\_abc416\_f \[ABC416F] Paint Tree 2 题解

[题目链接](https://atcoder.jp/contests/abc416/tasks/abc416_f)

[转至专栏阅读](https://www.luogu.com.cn/article/pdr1r4jl)

## 解题思路

树形 DP。

设 $f_{i,j,0/1/2}$ 表示在以 $i$ 为根的子树内选了 $j$ 条路径，其中 $i$ 不在路径上 / 是路径的端点 / 是路径的中间点。

然后就是树形 DP 的经典套路，从根节点开始跑 DFS，先把所有儿子都处理完，再来处理当前节点。

考虑如何转移。设当前节点为 $u$，它的儿子为 $v$，转移有以下三种情况：

1. $u$ 和 $v$ 之间没有路径相连

   此时 $u$ 和 $v$ 之间的路径选择是独立的，也就是说只要总路径数不超过 $k$，$u$ 和 $v$ 怎么选都可以。转移方程为 $f_{u,i+j,0/1/2}=\max(f_{u,i+j,0/1/2},f_{u,i,0/1/2}+\max(f_{v,j,0/1/2}))$。

2. $v$ 所在路径延伸至 $u$

   本来 $u$ 不在路径上，现在变成了路径端点。转移方程为 $f_{u,i+j,1}=\max(f_{u,i+j,1},f_{u,i,0}+f_{v,j,1})$。

3. $u$ 所在路径和 $v$ 所在路径合并

   本来 $u$ 和 $v$ 都是路径端点，现在都变成了路径的中间点。要注意的是两条路径合并后，总路径会少一条。转移方程为 $f_{u,i+j-1,2}=\max(f_{u,i+j-1,2},f_{u,i,1}+f_{v,j,1})$。

为了避免对一个子节点重复转移，我们开一个 $tmp$ 数组来暂存转移结果，等到该子节点的所有情况都转移完后再把 $tmp$ 数组和 $dp$ 数组合并。

答案就是根节点的所有情况中的最大值。

时间复杂度 $O(nk^2)$。

## 参考代码

```cpp
#include<iostream>
#include<algorithm>
using namespace std;
using ll=long long;
const int N=200005,K=6;
const ll inf=-1e18;
int n,k,tot;
int head[N];
ll a[N],dp[N][K][3],tmp[K][3];
struct edge{
	int nxt,to;
}edge[N<<1];
void add(int u,int v){
	edge[++tot]={head[u],v};
	head[u]=tot;
}
void dfs(int u,int fa){
	dp[u][0][0]=0,dp[u][1][1]=dp[u][1][2]=a[u];
	for(int i=head[u];i;i=edge[i].nxt){
		int v=edge[i].to;
		if(v==fa) continue;
		dfs(v,u);
		for(int j=0;j<=k;j++) tmp[j][0]=tmp[j][1]=tmp[j][2]=inf;
		for(int ku=0;ku<=k;ku++)
			for(int kv=0;kv<=k;kv++){
				ll vm=max({dp[v][kv][0],dp[v][kv][1],dp[v][kv][2]});
				int kt=ku+kv;
				if(kt<=k){
					tmp[kt][0]=max(tmp[kt][0],dp[u][ku][0]+vm);
					tmp[kt][1]=max(tmp[kt][1],dp[u][ku][1]+vm);
					tmp[kt][2]=max(tmp[kt][2],dp[u][ku][2]+vm);
				}
				kt=ku+kv;
				if(kt<=k) tmp[kt][1]=max(tmp[kt][1],dp[u][ku][0]+dp[v][kv][1]+a[u]);
				kt=ku+kv-1;
				if(kt>=0&&kt<=k) tmp[kt][2]=max(tmp[kt][2],dp[u][ku][1]+dp[v][kv][1]);
			}
		for(int j=0;j<=k;j++){
			dp[u][j][0]=tmp[j][0];
			dp[u][j][1]=tmp[j][1];
			dp[u][j][2]=tmp[j][2];
		}
	}
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++) cin>>a[i];
	for(int i=1,u,v;i<n;i++){
		cin>>u>>v;
		add(u,v);
		add(v,u);
	}
	for(int i=1;i<=n;i++)
		for(int j=0;j<=k;j++) dp[i][j][0]=dp[i][j][1]=dp[i][j][2]=inf;
	dfs(1,0);
	ll ans=0;
	for(int i=0;i<=k;i++) ans=max({ans,dp[1][i][0],dp[1][i][1],dp[1][i][2]});
	cout<<ans;
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc416/submissions/68009571)

---

### 题解 5：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：少女樂隊（UID 1601338）
- 发布时间：2025-07-27 12:11
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/4jf5wkrk

看到 $k \leq 5$，考虑树上 DP。

按照套路定义状态 $f_{u,k}$ 表示以 $u$ 为根的子树中，至多选择 $k$ 条不相交路径时的答案。

最后的答案是 $max_k (f_{1,k})$，其中 $1$ 代表根节点。

发现难以转移，原因是没有讨论 $u$ 作为根节点时在一个路径的什么位置。

一般来说，一点对于路径的位置有三种：

- 在路径外
- 作为路径的端点
- 作为路径的内部点（不是端点）

先不考虑上传，对于节点 $u$ 可以设计：
- $dp_{0,k}$ 表示在路径外，限制为 $k$ 的答案。
- $dp_{1,k}$ 表示作为端点，限制为 $k$ 的答案。
- $dp_{2,k}$ 表示作为内部点，限制为 $k$ 的答案。

对于 $u$，分别从 $u$ 的每一个子树计算贡献，对于子树 $v$ 讨论。

不难看出 $v$ 其实不需要上传全部 $3$ 个信息，只需要：
- $ans_{v,k}$：对于子树 $v$ 的答案（合并后的结果），即 $ans_{v,k}$ 表示子树 $v$ 最多选 $k$ 个不相交路径时的答案。
- $d1_{v,k}$：限制 $v$ 必须是端点的答案。

这样设计是转移需要。

下面考虑如何转移。

在从 $v$ 转移的过程中，枚举从子树 $v$ 得到的路径数和其它的路径数（之前从其它子树中贡献）。

$ndp$ 表示贡献之后新的答案，称不在任何路径中叫“自由”。

自由 $u$ 与 $v$ 合并，得到自由的 $u$：$dp_{0,i}+ans_{v,j} \to ndp_{0,i+j}$

自由 $u$ 与端点 $v$ 合并，成为新的端点：
$dp_{0,i}+d1_{v,j}+a_{u}\to ndp_{1,i+j}$

端点 $u$ 与 $v$ 合并，依旧是端点：$dp_{1,i}+ans_{v,j}\to ndp_{1,i+j}$

内部点 $u$ 与 $v$ 合并，依旧是内部点：$dp_{2,i}+ans_{v,j}\to ndp_{2,i+j}$

内部点 $u$ 与端点 $v$ 合并，依旧是内部点：$dp_{2,i}+d1_{v,j} \to ndp_{2,i+j}$

端点 $u$ 与端点 $v$ 合并，此时两个路径合并成一个，$u$ 成为内部点：$dp_{1,i}+d1_{v,j} \to ndp_{2,i+j-1} (0 \leq i+j-1\leq k)$

其中只有左边更大的时候才会更新右边，也就是题目要求的取最大值。每次一个子树贡献完之后用 $ndp$ 覆盖原来的 $dp$。

上传时的细节：

- 完全统计端点（为了上传 $d1_u$）。即 $d1[x]=\max(d1[x],dp_{0,x-1}+a[u]),x\in [1,k]$。就是 $u$ 自己也可以作为一个单个点的路径。
- 计算该子树的答案，即 $ans_x=\max(dp_{0,x},dp_{1,x},dp_{2,x}),x\in [0,k]$。

最后把 $u$ 作为子树上传给他的父亲即可。

```cpp
#include <bits/stdc++.h>
#define ll long long
#define db double
#define vi vector<int>
#define vll vector<ll>
#define pb push_back
#define For(i, j, k) for (int i = j; i <= k; ++ i)
#define Rof(i, j, k) for (int i = j; i >= k; -- i)
using namespace std;
const int N = 2e5 + 10;
const ll inf = 2e18;
int n, k, a[N];
vi g[N];
pair<ll[10], ll[10]> dfs(int u, int fa) {
    ll d0[10], d1[10], d2[10];
    For (i, 0, k) {
        d0[i] = d1[i] = d2[i] = -inf;
    }
    d0[0] = 0;
    for (auto v : g[u]) {
        if (v == fa) {
            continue;
        }
        auto [dv0, dv1] = dfs(v, u);
        ll dn0[10], dn1[10], dn2[10];
        For (i, 0, k) {
            dn0[i] = dn1[i] = dn2[i] = -inf;
        }
        For (i, 0, k) {
            For (j, 0, k) {
                if (i + j <= k) {
                    int kk = i + j;
                    dn0[kk] = max(dn0[kk], d0[i] + dv0[j]);
                    dn1[kk] = max(dn1[kk], d0[i] + dv1[j] + a[u]);
                    dn1[kk] = max(dn1[kk], d1[i] + dv0[j]);
                    // dn1[kk] = max(dn1[kk], d1[i] + dv1[j]);
                    dn2[kk] = max(dn2[kk], d2[i] + dv0[j]);
                    dn2[kk] = max(dn2[kk], d2[i] + dv1[j]);
                }
                int kk = i + j - 1;
                if (kk >= 0 && kk <= k) {
                    dn2[kk] = max(dn2[kk], d1[i] + dv1[j]);
                }
            }
        }
        For (j, 0, k) {
            d0[j] = dn0[j], d1[j] = dn1[j], d2[j] = dn2[j];
        }
    }
    For (i, 1, k) {
        d1[i] = max(d1[i], d0[i - 1] + a[u]);
    }
    For (i, 0, k) {
        d0[i] = max({d0[i], d1[i], d2[i]});
    }
    pair<ll[10], ll[10]> t;
    For (i, 0, 9) {
        t.first[i] = d0[i], t.second[i] = d1[i];
    }
    return t;

}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(NULL), cout.tie(NULL);
    cin >> n >> k;
    For (i, 1, n) {
        cin >> a[i];
    }
    For (i, 1, n - 1) {
        int u, v;
        cin >> u >> v;
        g[u].pb(v), g[v].pb(u);
    }
    auto [d0, d1] = dfs(1, 0);
    ll ans = 0;
    For (i, 0, k) {
        ans = max(ans, d0[i]);
    }
    cout << ans << '\n';
    return 0;
}
```

代码中使用和官解类似的变量名，这样大家可以对比官解进行理解。

其实写这篇题解的初衷就是详细说明官解中一笔带过的合并过程。

代码里注释掉的转移方程是官解中有但是其实不需要的。

勘误写评论，谢谢阅读。

---

### 题解 6：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-05-11 17:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vb0sr3um

[题目 link](https://atcoder.jp/contests/abc416/tasks/abc416_f)

注意到以 $x$ 为根的子树情况一共有三种，$x$ 和 $x$ 子树有 2 个链一起被染，和子树中一条链一起被染，$x$ 没有被染。我们假设 $pos_{x, j, t}$ 表示 $x$ 花费 $j$ 次染色与子树中 $t$ 条链一起被染的答案。为了方便表示，设 $f_{x, j}$ 表示共和子树中 2 条链一起染花费 $j$，$dp_{x, j}$ 表示和子树中一条且花费 $j$，$g_{x, j}$ 表示 $x$ 不染色花费 $j$。对于每一个儿子 $to$，有：

$$
pos_{x, 1 \le j \le k + 1, t} = \max_{jj}\{pos_{x, j - jj, t} + \max(f_{to, jj}, g_{to, jj})\} 
$$

对于 $t > 0$，有：

$$
pos_{x, 1 \le j \le k + 1, t \ge 1} = \max_{jj}\{pos_{x, j - jj, t - 1} + dp_{to, jj}\} 
$$

根据定义，显然有：

$$
g_{x, j} = pos_{x, j, 0} \quad dp_{x, j} = pos_{x, j, 1} + a_x \quad f_{x, j} = \max(pos_{x, j, 1}, pos_{x, j + 1, 2}) + a_x
$$

答案就是最大的 $g$ 和 $f$。

[code](https://atcoder.jp/contests/abc416/submissions/75723923)

---

### 题解 7：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：Wei_Han（UID 658884）
- 发布时间：2025-07-29 16:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5n6as97d

> 给定一棵树，点带点权，求 $k$ 条不交链的最大权值和。
> 
> $1 \le n \le 2\times 10^5,1 \le k \le 5$。

我怎么又读错题了。

考虑树上背包，显然对于一个点 $u$ 来说，其只能合并到一条链上，而背包不好直接贪心选最大，于是考虑将当前是否已经拼了一半的链记到状态里，于是设 $f_{u,i,0/1,0/1}$ 表示以 $u$ 为根的子树内，选了 $i$ 条链，当前点是否选了一条链上来，当前点还能否选一条链上来，转移分类讨论是自然的，可以参考代码。

写完发现有用的其实只有三个状态，复杂度 $O(nk)$。

```cpp
const ll N=2e5+5,M=2e4+5;
ll n,k,a[N],f[N][10][2][2],ans,tmp[N][10][2][2];
vector<ll> g[N];
inline void dfs(ll x,ll fa)
{
    vector<ll> P;
    f[x][0][0][1]=f[x][0][0][0]=0;
    f[x][0][1][0]=a[x];f[x][1][0][0]=a[x];
    for(ll y:g[x])
    {
        if(y==fa) continue;dfs(y,x);
        fo(0,j,k) fo(0,p1,1) fo(0,p2,1) tmp[x][j][p1][p2]=f[x][j][p1][p2];
        fo(0,i,k) fo(0,j,k) if(i+j<=k)
            f[x][i+j][0][0]=max({f[x][i+j][0][0],tmp[x][i][0][0]+f[y][j][0][0],tmp[x][i][0][0]+f[y][j][0][1]}),
            f[x][i+j+1][0][0]=max(f[x][i+j+1][0][0],tmp[x][i][1][0]+f[y][j][1][0]),
            f[x][i+j][0][1]=max({f[x][i+j][0][1],tmp[x][i][0][1]+f[y][j][0][0],tmp[x][i][0][1]+f[y][j][0][1]}),
            f[x][i+j][1][0]=
            max({f[x][i+j][1][0],
                tmp[x][i][1][0]+f[y][j][0][0],tmp[x][i][1][0]+f[y][j][0][1],
                tmp[x][i][0][1]+a[x]+f[y][j][1][0]
            });
    }
}
signed main(){
    read(n,k);fo(1,i,n) read(a[i]);ll u,v;
    fo(1,i,n-1) read(u,v),g[u].pb(v),g[v].pb(u);
    dfs(1,0);fo(1,i,n) fo(0,j,k) ans=max({ans,f[i][j][0][0],f[i][j][0][1]});wr(ans),pr;
   return 0;
}
```

---

### 题解 8：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：Eddie08012026（UID 958228）
- 发布时间：2025-12-19 19:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ydnm66u2

## 分析
容易想到树上 dp。

$dp_{u,0/1/2,i}$ 表示 $u$ 的子树内，$u$ 所在状态为 $0/1/2$，用了 $i$ 条链的最大答案。

其中状态 $0$ 是不选择 $u$，状态 $1$ 是 $u$ 的父亲节点可以选择 $u$ 的所在链，状态 $2$ 是 $u$ 的父亲节点不可以选择 $u$ 的所在链。

考虑转移，其中 $f_{0/1/2,i}$ 表示当前算到的最大答案。

1. 先考虑转移 $dp_{u,0,i}$，此时 $u$ 的儿子可以是任何状态，转移如下：

   $$dp_{u,0,i}\larr \max(f_{0,i-j}+\max(dp_{v,0,j},dp_{v,1,j},dp_{v,2,j}))$$

2. 转移 $dp_{u,1,i}$，此时 $u$ 需要加入 $u$ 的**某一个**儿子的所在链中，若 $u$ 点不加入 $v$ 的所在链，$v$ 的状态随意，否则 $v$ 只能是状态 $1$，或者单选 $u$ 一个节点。

   $$dp_{u,1,i}\larr\max(f_{1,i-j}+\max(dp_{v,0,j},dp_{v,1,j},dp_{v,2,j}))$$

   $$dp_{u,1,i}\larr \max(f_{0,i-j}+dp_{v,1,j})+a_u$$

   $$dp_{u,1,i}\larr a_u+dp_{u,0,i}$$

4. 转移 $dp_{u,2,i}$，此时 $u$ 需要加入 $u$ 的**两个**儿子的所在链中，若 $u$ 点不加入 $v$ 的所在链，$v$ 的状态随意，否则 $v$ 只能是状态 $1$，注意 $dp_{u,2,i}$ 可以由 $f_{1,j}$ 转移来时由于有两条链的合并，所以转移时要注意多一条链。

   $$dp_{u,2,i}\larr \max(f_{2,i-j}+\max(dp_{v,0,j},dp_{v,1,j},dp_{v,2,j}))$$

   $$dp_{u,2,i}\larr \max(f_{1,i-j+1}+dp_{v,1,j})$$

就这样即可，注意初始化。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,k,a[200005],dp[200005][3][10],f[3][10];
vector<int>z[200005];
void dfs(int x,int fa){
	for(int i=0;i<=k;i++){
		dp[x][0][i]=dp[x][1][i]=dp[x][2][i]=-1e16;
	}
	dp[x][0][0]=0;
	int ans=0;
	for(int v:z[x]){
		if(v==fa)continue;
		dfs(v,x);
		for(int i=0;i<=2;i++){
			for(int j=0;j<=k;j++){
				f[i][j]=dp[x][i][j];
			}
		} 
		for(int i=1;i<=k;i++){
			for(int j=1;j<=i;j++){
				dp[x][0][i]=max(f[0][i-j]+max({dp[v][0][j],dp[v][1][j],dp[v][2][j]}),dp[x][0][i]);
				dp[x][1][i]=max({f[1][i-j]+max({dp[v][0][j],dp[v][1][j],dp[v][2][j]}),f[0][i-j]+dp[v][1][j]+a[x],dp[x][1][i]}); 
				dp[x][2][i]=max({f[2][i-j]+max({dp[v][0][j],dp[v][1][j],dp[v][2][j]}),f[1][i-j+1]+dp[v][1][j],dp[x][2][i]});
			}
		}
	}
	for(int i=1;i<=k;i++)dp[x][1][i]=max(dp[x][1][i],dp[x][0][i-1]+a[x]);
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		z[u].push_back(v),z[v].push_back(u);
	}
	dfs(1,0);
	int ans=0;
	for(int i=0;i<=2;i++){
		for(int j=1;j<=k;j++){
			ans=max(ans,dp[1][i][j]);
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 9：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：Austin0116（UID 760134）
- 发布时间：2025-12-19 16:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/othnnn35

# 分析
显然树形 DP。考虑定义状态 $f_{u,j,k}$ 表示在 $u$ 的子树中用了 $j$ 条链，且当前 $u$ 所在的链有 $k$ 段。

首先是普通合并，不合并链，那么转移方程就是：

$$f_{u,j+l,k}=f_{u,j,k}+f_{v,l,p}$$

其次是当前 $u$ 所在的链由一段变成两段，那么转移方程就是：

$$f_{u,j+l-1,2}=f_{u,j,1}+f_{v,j+l-1,1}$$

最后是当前 $u$ 所在的链由只有一个点变成一段，那么转移方程就是：

$$f_{u,j+l,1}=f_{u,j,1}+f_{v,l,1}$$

初始化就是全部为负无穷，只有 $f_{u,0,0}=0$，$f_{u,1,1}=a_u$。
# 代码
```cpp
#include <bits/stdc++.h>
#define N 200005
#define K 6
#define ll long long
using namespace std;
int n,k,a[N],u,v,h[N],t;
ll tmp[K][3],f[N][K][3],mx;
struct Ed{
	int v,nxt;
};
Ed e[N<<1];
inline void add(int u,int v){
	e[++t]=Ed{v,h[u]};
	h[u]=t;
}
void dfs(int u,int fa){
	f[u][0][0]=0;f[u][1][1]=a[u];
	for(int i=h[u];~i;i=e[i].nxt) if(e[i].v!=fa){
		dfs(e[i].v,u);
		for(int j=0;j<=k;j++) tmp[j][0]=tmp[j][1]=tmp[j][2]=-(int)1e9;
		for(int j=0;j<=k;j++) for(int l=0;l<=k;l++) for(int o=0;o<3;o++){
			if(j+l-1>0&&j+l-1<=k&&o==1) tmp[j+l-1][o+1]=max(tmp[j+l-1][o+1],f[u][j][o]+f[e[i].v][l][1]);//一段变两段
			if(j+l>=0&&j+l<=k){
				tmp[j+l][o]=max(tmp[j+l][o],f[u][j][o]+max({f[e[i].v][l][0],f[e[i].v][l][1],f[e[i].v][l][2]}));//普通合并
				if(!o) tmp[j+l][o+1]=max(tmp[j+l][o+1],f[u][j][o]+f[e[i].v][l][1]+a[u]);//点变链
			} 
		} 
		for(int j=1;j<=k;j++) for(int o=0;o<3;o++) f[u][j][o]=tmp[j][o];
	}
}
int main(){
	memset(f,-0x3f,sizeof(f));
	memset(h,-1,sizeof(h));
	scanf("%d%d",&n,&k);
	for(int i=1;i<=n;i++) scanf("%d",&a[i]);
	for(int i=1;i<n;i++){
		scanf("%d%d",&u,&v);
		add(u,v);
		add(v,u);
	}
	dfs(1,0);
	for(int i=1;i<=k;i++) for(int o=0;o<3;o++) mx=max(mx,f[1][i][o]);
	printf("%lld",mx);
	return 0;
}
```

---

### 题解 10：AT_abc416_f [ABC416F] Paint Tree 2 题解

- 作者：TangyixiaoQAQ（UID 1222486）
- 发布时间：2025-07-29 14:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/418klawq

# 题意简析

在给定的树中选择最多 $K$ 条顶点不相交的路径，使得这些路径覆盖的顶点权值之和最大化。

# 思路解析

考虑用树上 DP 求解。

## 状态设计

对于每个节点，定义三种状态：

1. 节点未被任何路径覆盖。

2. 节点是一条路径的端点，且该路径可以延伸到父节点。

3. 节点是一条路径的一部分（中间点或端点），且该路径在子树中已完成（不会延伸到父节点）。

## 初始化

每个节点初始状态为未被覆盖。

## 状态转移

对于每个节点的子节点，考虑不连接或连接路径：

- 不连接：子节点的状态独立，直接合并到当前节点的状态。

- 连接：若子节点有开放路径，则与当前节点的状态 1 或 2 连接，形成新路径。

在合并所有子节点后，考虑当前节点自身形成新路径或转换状态。

---

答案就是根节点的所有状态中，路径数不超过 $K$ 的最大权值和。

时间复杂度为 $O(NK^2)$，由于 $N \le 2 \times 10^5$，$K \le 5$，可以通过此题。

---

### 题解 11：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：Jadonyzx（UID 1164775）
- 发布时间：2025-07-27 20:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0ar7ayae

显然树形 dp。

不妨设 $dp_{i,j,k}$ 表示 $i$ 的子树内使用了 $j$ 次染色，类型为 $k$ 的最大值。

其中 $k=1$ 时，表示不选择 $i$ 号点的情况。

其中 $k=2$ 时，表示从 $i$ 号点向下延伸一条链的情况。

其中 $k=3$ 时，表示以 $i$ 为中间点，连接两边的链的情况。

考虑转移。

首先是普通合并转移，由 $dp_{v,t,k}(v\in edge_u,0\le t\le j,1\le k\le 3)$ 和 $dp_{u,j-t,q}(1\le q\le3)$ 转移到 $dp_{u,j,q}$。

表示两边各取一部分的合并。

考虑 $k=2$ 的特殊转移，由 $dp_{v,t,2}(v\in edge_u,0\le t\le j)$ 和 $dp_{u,j-t,1}$ 转移到 $dp_{u,j,2}$。

表示下面延伸上来的一条长链。

考虑 $k=3$ 的特殊转移，由 $dp_{u,t,2}(0\le t\le j)$ 和 $dp_{v,j-t+1,2}(v\in edge_u)$ 转移到 $dp_{u,j,3}$。

表示两条链合成一条穿过 $i$ 的链，由于会使使用数下降一。

考虑边界。

$dp_{u,0,1}=0$。

$dp_{u,1,2}=a_u$。

$dp_{u,1,3}=a_u$。

然鹅赛时 40 分钟过完前五题后这题一直调不出来，原来是没给 $dp$ 数组赋极小值，还好前面打得快上大分了。

---

### 题解 12：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-07-27 07:42
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/uoqu966d

纪念场切 *2600 加强版。

## 思路

这种树上的链题有经典套路，设 $f_{0/1}$ 为有没有链可以延伸的答案，所以这题我们设 $f_{1/0,x,i}$ 为以 $x$ 为根的子树，选了 $i$ 条完整的链，是 or 否有链延伸出去，注意！那条可延伸出去的链是独立的，即不算在 $i$ 里。

为了转移，我们设置辅助数组，设 $g_{i,j}$ 为有 $i$ 条可延伸出去的链，$j$ 条完整的链的和最大值，注意 $i$ 的取值只可能为 $0,1,2$。

于是有转移（$v$ 为 $x$ 儿子）：

1. $g_{i,j+t}=\max\{g_{i,j}+f_{0,v,t}\}$。

2. $g_{i+1,j+1}=\max\{g_{i,j+f_{1,v,t}}\}$。

3. $g_{i,j+t+1}=\max\{g_{i,j}+f_{1,v,t}\}$。

解释一下第三条，我们可以强制封闭那条可延伸出去的链从而更行，注意强制封闭的思想下面也要用。

于是就可以用 $g$ 来更行 $f$ 了。

1. $f_{0,x,i}=\max\{g_{0,i}\}$。

3. $f_{0,x,i+1}=\max\{g_{1,i}+v_x\}$。

4. $f_{0,x,i+1}=\max\{g_{2,i}+v_x\}$。

5. $f_{1,x,i}=\max\{g_{0,i}+v_x\}$。

6. $f_{1,x,i}=\max\{g_{1,i}+v_x\}$。

7. $f_{1,x,i+1}=\max\{g_{2,i}+v_x\}$。

上面的式子看似复杂，其实细细想来并不是特别难。

于是可以写出代码（注意下面的 $g$ 是滚动数组）：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int INF=-1e18;
const int N=2e5+7;
int a[N];
vector<int> edge[N];
int f[2][N][6];
inline void dfs(int x,int fa,int k)
{
	int g[2][3][6];
    for(int i=0;i<=2;i++)
        for(int j=0;j<=k;j++)
            g[1][i][j]=INF;
    g[1][0][0]=0;
    for(int v:edge[x])
	{
        if(v==fa) continue;
        dfs(v,x,k);
        for(int i=0;i<=2;i++)
        	for(int j=0;j<=k;j++)
                g[0][i][j]=INF;
        for(int i=0;i<=2;i++)
		{
            for(int j=0;j<=k;j++)
			{
                for(int t=0;j+t<=k;t++)
                    g[0][i][j+t]=max(g[0][i][j+t],g[1][i][j]+f[0][v][t]);
                for(int t=0;j+t+1<=k;t++)
                    g[0][i][j+t+1]=max(g[0][i][j+t+1],g[1][i][j]+f[1][v][t]);
                if(i<2)
                    for(int t=0;j+t<=k;t++)
                        g[0][i+1][j+t]=max(g[0][i+1][j+t],g[1][i][j]+f[1][v][t]);
            }
        }
    	for(int i=0;i<=2;i++)
        	for(int j=0;j<=k;j++)
                g[1][i][j]=g[0][i][j];
    }
    for(int i=0;i<=k;i++)
	{
        f[0][x][i]=max(f[0][x][i],g[1][0][i]);
        f[1][x][i]=max(f[1][x][i],g[1][0][i]+a[x]);
        if(i+1<=k)
		{
			f[0][x][i+1]=max(f[0][x][i+1],g[1][2][i]+a[x]);
			f[0][x][i+1]=max(f[0][x][i+1],g[1][1][i]+a[x]);
			f[1][x][i+1]=max(f[1][x][i+1],g[1][2][i]+a[x]);
		}
        f[1][x][i]=max(f[1][x][i],g[1][1][i]+a[x]);
    }
}
int n,k;
signed main()
{
    scanf("%lld %lld",&n,&k);
    for(int i=1;i<=n;i++)
        scanf("%lld",&a[i]);
    for(int i=0;i<n-1;i++)
	{
        int x,y;
        scanf("%lld %lld",&x,&y);
        edge[x].push_back(y);
        edge[y].push_back(x);
    }
    for(int i=0;i<=n;i++)
	{
        for(int j=0;j<=k;j++)
		{
            f[0][i][j]=INF;
            f[1][i][j]=INF;
        }
    }
    dfs(1,-1,k);
    int ans=0;
    for(int i=0;i<=k;i++)
        ans=max(ans,f[0][1][i]);
    for(int i=0;i<k;i++)
        ans=max(ans,f[1][1][i]);
    printf("%lld\n",ans);
}
```

---

### 题解 13：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：biyi_mouse（UID 574849）
- 发布时间：2025-07-27 13:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uokko406

想是比较好想，但写对挺难的。

显然树形背包，设 $f_{u, i, 0/1/2}$ 分别表示 $u$ 子树内选 $i$ 条路径，其中 $u$ 不在路径上/是路径的端点/是路径的中间点。

转移有点魔怔可以看代码。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define rep(i, a, b) for (int i = (a); i <= (b); i ++)
#define fro(i, a, b) for (int i = (a); i >= b; i --)
#define INF 0x3f3f3f3f
#define eps 1e-6
#define lowbit(x) (x & (-x))
#define reg register
#define IL inline
typedef long long LL;
typedef std::pair<int, int> PII;
inline int read() {
    int x = 0, f = 1;
    char ch = getchar();
    while (ch < '0' || ch > '9') { if (ch == '-') f = -1; ch = getchar(); }
    while (ch >= '0' && ch <= '9') { x = (x << 1) + (x << 3) + (ch ^ 48); ch = getchar(); }
    return x * f;
}

const int N = 200010, M = 6;
int n, k, a[N];
vector<int> G[N];
int f[N][M][3], g[M][3];

void dfs(int u, int fa) {
    f[u][1][1] = a[u]; f[u][0][0] = 0;
    for (auto v : G[u]) if (v != fa) {
        dfs(v, u); 
        for (int i = 0; i <= k; i ++) 
            for (int s = 0; s < 3; s ++) 
                g[i][s] = -1e18;
        for (int i = 0; i <= k; i ++)
            for (int j = 0; i + j - 1 <= k; j ++) { // 小细节，如果 i + j 就错了
                if (i + j - 1 <= k && i + j - 1 >= 0) g[i + j - 1][2] = max(g[i + j - 1][2], f[u][i][1] + f[v][j][1]);
                if (i + j > k) continue;
                g[i + j][0] = max(g[i + j][0], f[u][i][0] + max({f[v][j][0], f[v][j][1], f[v][j][2]}));
                g[i + j][1] = max(g[i + j][1], f[u][i][0] + f[v][j][1] + a[u]);
                rep(t, 0, 2) g[i + j][1] = max(g[i + j][1], f[u][i][1] + f[v][j][t]);
                rep(t, 0, 2) g[i + j][2] = max(g[i + j][2], f[u][i][2] + f[v][j][t]);
            }   
        for (int i = 0; i <= k; i ++)
            for (int s = 0; s < 3; s ++) f[u][i][s] = max(f[u][i][s], g[i][s]);
    }
}

signed main() {
    memset(f, -0x3f, sizeof f);
    n = read(), k = read();
    rep(i, 1, n) a[i] = read();
    for (int i = 1; i < n; i ++) {
        int a = read(), b = read();
        G[a].push_back(b), G[b].push_back(a);
    }
    dfs(1, 0); 
    int ans = 0;
    for (int i = 0; i <= k; i ++)
        for (int j = 0; j < 3; j ++)
            ans = max(ans, f[1][i][j]);
    printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 14：[ABC416F] Paint Tree 2 題解

- 作者：DengDuck（UID 501947）
- 发布时间：2025-07-27 17:13
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/mee7lsyw

這題思路很自然，就是有點難寫，場上被 E 硬控時間不夠。

題目相當於在圖中選擇 $K$ 條鏈使得所有鏈上點權值之和最大，$K$ 很小，我們顯然可以考慮 DP。

$F_{i,j}$ 表示的是 $i$ 子樹中有 $j$ 個鏈的最大方案，做一個類似樹上背包的東西。

我們發現這樣轉移不了，於是我們考慮在 DP 過程中記錄當前根節點是否屬於鏈中，是鏈的哪個部分，然後向上合併。

我們發現鏈的形態可以分為三種：

- 1，$u\to v,u=v$，單點。
- 2，$u\to v,\text{LCA}(u,v)=u/v$，向上的鏈，也就是鏈的兩個節點有祖先關係。
- 3，$u\to v,\text{LCA}(u,v)\not=u,\text{LCA}(u,v)\not=v$，有折的鏈。

考慮怎麼根節點面對兒子傳上來的鏈應該怎麼處理。

- 向上鏈可以和根節點拼在一起組成新的向上鏈。
- 向上鏈加上隔壁的一個向上鏈加上根節點可以組成一個有折的鏈。
- 有折的鏈往上傳的時候必須保持原樣不能拼任何東西。

然後我們設 $F_{i,j,0/1/2/3}$ 表示 $i$ 子樹內選擇 $j$ 個鏈然後根節點是沒選還是屬於上面的 $1/2/3$ 三種形態。

大力轉移即可，時間複雜度為 $\mathcal O(nk^2)$。

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const int N=2e5+5;
int n,k;
LL A[N],F[N][6][4],Tmp[6][4];
vector<int>E[N];
void Upd(LL &x,LL y){x=max(x,y);}
void Dfs(int u,int f)
{
	F[u][1][1]=A[u];
	F[u][0][0]=0;
	for(int v:E[u])
	{
		if(v==f)continue;
		Dfs(v,u);
		
		for(int i=0;i<=k;i++)
		for(int j=0;j<=3;j++)Tmp[i][j]=F[u][i][j];
			
		for(int x=0;x<=k;x++)
		for(int y=0;y<=k;y++)
		{
			LL vMx=max({F[v][y][0],F[v][y][1],F[v][y][2],F[v][y][3]});
			if(x+y<=k)Upd(Tmp[x+y][0],F[u][x][0]+vMx);//Emp
			if(x+y<=k)Upd(Tmp[x+y][1],F[u][x][1]+vMx);//Node
			if(x+y<=k)Upd(Tmp[x+y][2],F[u][x][2]+vMx);//1
			if(x+y<=k)Upd(Tmp[x+y][3],F[u][x][3]+vMx);//2
			
			vMx=max(F[v][y][1],F[v][y][2]);
			if(x+y-1<=k)Upd(Tmp[x+y-1][2],F[u][x][1]+vMx);
			if(x+y-1<=k)Upd(Tmp[x+y-1][3],F[u][x][2]+vMx);
			
		}
		
		for(int i=0;i<=k;i++)
		for(int j=0;j<=3;j++)F[u][i][j]=Tmp[i][j];
		
	}
}
inline void Work()
{
	memset(F,-127/2,sizeof(F));
	cin>>n>>k;
	for(int i=1;i<=n;i++)cin>>A[i];
	for(int i=1,u,v;i<n;i++)
	{
		cin>>u>>v;
		E[u].push_back(v);
		E[v].push_back(u);
	}
	Dfs(1,0);
	LL Ans=0;
	for(int i=0;i<=k;i++)Ans=max({Ans,F[1][i][0],F[1][i][1],F[1][i][2],F[1][i][3]});
	cout<<Ans<<endl;
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;T=1;
	while(T--)Work();
}
```

---

### 题解 15：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：block_in_mc（UID 555825）
- 发布时间：2025-07-27 10:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xl4grsas

设 $dp_{i,j,g}$（$g\in\{0,1\}$）表示在以 $i$ 为根节点的树中，选择 $j$ 条链，若 $g=1$，则必须有一条链以点 $i$ 作为其一端的最大权值和。$g=1$ 即代表还有一条链可以继续往 $i$ 的父亲上接。转移时有以下四种情况：

对于 $g=0$，要么不选择节点 $i$，在 $i$ 子节点的子树内选出共 $j$ 条链，且 $g$ 任意；要么选出两个子节点取 $g=1$，将节点 $i$ 接上这两条链，剩下子节点 $g$ 任意，一共取 $j+1$ 条链。

对于 $g=1$，要么将节点 $i$ 作为新的链的一端，其子节点共选出 $j-1$ 条链，$g$ 任意；要么选出一个子节点取 $k=1$，将 $i$ 接在这条链上，剩下节点 $g$ 任意，一共取 $j$ 条链。

转移的过程本质上是一个背包。对于每一个节点，我们都做一个背包，设 $f_{i,j,k}$ 为考虑前 $i$ 个子节点，选出 $j$ 条链，其中有 $k$ 个子节点选择 $g=1$ 的最大权值和。

由于 $g=1$ 的情况也可以当作 $g=0$ 的情况，所以转移时认为 $g=0$ 的值取 $g=0,1$ 的最大值。转移时枚举该子树内选择的链的条数以及是否选择 $k=1$ 即可。

时间复杂度 $O(nk^2)$。

可以参见以下 AC 代码理解转移过程，注意 DP 的初始值：

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n, k, x, y, a[200100], dp[200100][6][2], f[200100][7][3];
vector<int> g[200100];
void dfs(int p, int fa) {
	vector<int> v; v.push_back(0);
	for (int ed : g[p]) {
		if (ed == fa) continue;
		dfs(ed, p);
		v.push_back(ed);
	}
	int sz = v.size() - 1;
	for (int i = 0; i <= sz; i++)
		for (int j = 0; j <= 6; j++)
			f[i][j][0] = f[i][j][1] = f[i][j][2] = -0x3f3f3f3f3f3f3f;
	f[0][0][0] = 0;
	for (int i = 1; i <= sz; i++) {
		for (int j = 0; j <= 6; j++) {
			for (int k = 0; k <= 2; k++) {
				f[i][j][k] = f[i - 1][j][k];
				for (int vl = 1; vl <= j; vl++) {
					f[i][j][k] = max(f[i][j][k], f[i - 1][j - vl][k] + max(dp[v[i]][vl][0], dp[v[i]][vl][1]));
					if (k >= 1) f[i][j][k] = max(f[i][j][k], f[i - 1][j - vl][k - 1] + dp[v[i]][vl][1]);
				}
			}
		}
	}
	dp[p][0][0] = 0;
	for (int i = 1; i <= 5; i++) {
		dp[p][i][1] = max(dp[p][i][1], f[sz][i - 1][0] + a[p]);
		dp[p][i][1] = max(dp[p][i][1], f[sz][i][1] + a[p]);
		dp[p][i][0] = max(dp[p][i][0], f[sz][i][0]);
		dp[p][i][0] = max(dp[p][i][0], f[sz][i + 1][2] + a[p]);
	}
}
int main() {
	memset(dp, 0xcf, sizeof dp);
	cin >> n >> k;
	for (int i = 1; i <= n; i++)
		cin >> a[i];
	for (int i = 1; i < n; i++) {
		cin >> x >> y;
		g[x].push_back(y);
		g[y].push_back(x);
	}
	dfs(1, 0);
	ll ans = 0;
	for (int i = 1; i <= k; i++)
		ans = max({ans, dp[1][i][0], dp[1][i][1]});
	cout << ans << endl;
	return 0;
}
```

---

### 题解 16：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：zhoujiefu（UID 378915）
- 发布时间：2025-07-27 20:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hh3jdf0k

## 前言
赛后一分钟过了这题。。。
## 做法
设 $dp_{u,j,s}$ 表示以 $u$ 为根的子树里选了 $j$ 条链，且状态为 $s$ 的最大权值和。具体的，$s=0$ 表示没选 $u$，$s=1$ 表示 $u$ 是某一条链的顶端，可以向上扩展，$s=2$ 表示 $u$ 是某条链中间的一个点。

初始化： $dp_{u,0,0}=0,dp_{u,1,1}=a_u$。一条链都不选就没有贡献，只选了 $u$ 贡献显然是 $a_u$。

考虑合并。有四种情况。

1. 不连接：直接合并子树状态，链的数量和状态不变。
2. 新建：$u$ 和 $v$ 都不在任何一条链中，新建一条链，链的总数增加一，$u$ 状态变为 $1$。
3. 延伸：$u$ 不在链中，$v$ 是端点，将以 $v$ 为上端的链延伸到 $u$，路径数不变，u状态变为 $1$。
4. 合并：$u$ 和 $v$ 都是端点，将两条链合并，链的总数减少一，$u$ 状态变为 $2$。

每次都暴力遍历每一个儿子，进行上述四种合并即可。时间复杂度 $O(nk^2)$，有一个 $9$ 的常数。
## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define rep(i,a,b) for(int i=a;i<=b;i++)
using namespace std;
const int N=2e5+5;
int n,k;
int a[N],dp[N][6][3],tmp[6][3];
vector<int>g[N];
void dfs(int u,int fa){
	rep(j,0,k) rep(s,0,2) dp[u][j][s]=-0x3f3f3f3f3f3f3f3f;
	dp[u][0][0]=0;
	dp[u][1][1]=a[u];
	for(int v:g[u]){
		if(v==fa) continue;
		dfs(v,u);
		memset(tmp,-0x3f,sizeof(tmp));
		rep(j,0,k){
			rep(s,0,2) tmp[j][s]=dp[u][j][s],dp[u][j][s]=-0x3f3f3f3f3f3f3f3f;
		}
		rep(j,0,k){
			rep(s1,0,2){
				if(tmp[j][s1]<=-0x3f3f3f3f3f3f3f3f) continue;
				rep(l,0,k){
					rep(s2,0,2){
						if(dp[v][l][s2]<=-0x3f3f3f3f3f3f3f3f) continue;
						if(j+l<=k){
							dp[u][j+l][s1]=max(dp[u][j+l][s1],tmp[j][s1]+dp[v][l][s2]);
						}
						if(!s1&&!s2&&j+l+1<=k){
							dp[u][j+l+1][1]=max(dp[u][j+l+1][1],tmp[j][0]+dp[v][l][0]+a[u]+a[v]);
						}
						if(!s1&&s2==1&&j+l<=k){
							dp[u][j+l][1]=max(dp[u][j+l][1],tmp[j][0]+dp[v][l][1]+a[u]);
						}
						if(s1==1&&s2==1&&j+l-1>=0&&j+l-1<=k){
							dp[u][j+l-1][2]=max(dp[u][j+l-1][2],tmp[j][1]+dp[v][l][1]);
						}
					}
				}
			}
		}
	}
} 
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>k;
	rep(i,1,n) cin>>a[i];
	rep(i,1,n-1){
		int u,v;
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	dfs(1,0);
	int ans=-0x3f3f3f3f3f3f3f3f;
	rep(j,0,k){
		rep(s,0,2) ans=max(ans,dp[1][j][s]);
//		cout<<'\n';
	}
	cout<<ans;
	return 0;
}
/*
dp[u][j][s]:以u为根的子树中选了j条链且u的状态为s
s=0:没选u  s=1:u是链顶  s=2:u是中间 
*/
```

---

### 题解 17：题解：AT_abc416_f [ABC416F] Paint Tree 2

- 作者：CuteSheep128（UID 553501）
- 发布时间：2025-07-29 08:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p14ig7f6

题意：给定一棵树，选定 $k$ 条链，使得这些所有选定点的权最大。

好的，考虑 DP，我们考虑一条普通的链，是由两条端点为祖先关系的链拼一起的。

好的那么我们的状态就出来了，设 $dp_{i,0/1,k}$ 表示在子树 $i$ 内，根 $i$ 是否为一个链的端点，一共选了 $k$ 条链的答案。

那么转移就是考虑拼接一下，具体地在转移时记录一个 $g_{0/1/2,k}$。分别表示目前根节点没被选，是一个端点，不是一个端点，这三种情况，枚举子树 $v$，转移很好写。

:::warning[下面是乐子部分。]

你说得对，但是我认为选满 $k$ 条一定不劣，于是我写下了：[代码](https://atcoder.jp/contests/abc416/submissions/67960111)

我又想，欸等等，不对呀，万一 $n<k$ 那我不炸啦？于是我在答案这里加了个循环：[https://atcoder.jp/contests/abc416/submissions/67960111](代码)

欸怎么还不过啊，二十分钟后，我发现了问题：

```
for(int i=0;i<=k;i++)ans=max(ans,max(dp[1][k][0],dp[1][k][1]));
```

虚空调试 $20$ 分钟，操！

:::


好啦，还是给出最后 $3$ 分钟过掉的代码啦。

::::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
long long dp[200005][6][2];
long long g[2][6][3];
long long n,k,a[200005];
bool book[200005];
vector<int>vec[200005];
void dfs(int u){
	book[u]=1;
	int fa=0;
//	dp[u][1][2]=a[u];
	for(int i=0;i<vec[u].size();i++){
		int v=vec[u][i];
		if(book[v]){
			fa=v;
			continue;
		}
		dfs(v);
	}
	bool K=0;
	for(int j=0;j<=k;j++){
			for(int k=0;k<=2;k++){
				if(j==0&&k==0)continue;
				g[K][j][k]=-0x3f3f3f3f3f3f3f3f3fll;
			}
		}
	for(int T=0;T<vec[u].size();T++){
		int v=vec[u][T];
		if(fa==v)continue;
		for(int j=0;j<=k;j++){
			for(int k=0;k<=2;k++){
				if(j==0&&k==0)continue;
				g[K^1][j][k]=-0x3f3f3f3f3f3f3f3f3fll;
			}
		}
		for(int i=0;i<=k;i++){
			for(int j=0;j<=k;j++){
				//   0 1 2
				//0  
				//1  
				
				if(i+j<=k){
					g[K^1][i+j][0]=max(g[K^1][i+j][0],max(dp[v][j][0],dp[v][j][1])+g[K][i][0]);
					g[K^1][i+j][1]=max(g[K^1][i+j][1],g[K][i][0]+dp[v][j][1]+a[u]);
					g[K^1][i+j][1]=max(g[K^1][i+j][1],g[K][i][1]+dp[v][j][0]);
					g[K^1][i+j][2]=max(g[K^1][i+j][2],g[K][i][2]+dp[v][j][0]);
				}
				if(i+j-1<=k&&i+j-1>=0){
					g[K^1][i+j-1][2]=max(g[K^1][i+j-1][2],g[K][i][1]+dp[v][j][1]);
//					dp[u][i+j-1][0]=max(max(dp[u][i+j-1][0],dp[u][i+j-1][1]),dp[u][i+j-1][2]);
				}
			}
		}
		K^=1;
//		cout<<"add"<<v<<"\n";
//		if(u==1){
//			for(int j=0;j<=k;j++){
//			for(int k=0;k<=2;k++)cout<<dp[1][j][k]<<" ";
//			cout<<"\n";
//			}
//			cout<<"\n";
//		}
	}
	for(int i=k;i>=0;i--){
		if(i!=0)g[K][i][1]=max(g[K][i-1][0]+a[u],g[K][i][1]);
		dp[u][i][0]=max(g[K][i][2],max(g[K][i][0],g[K][i][1]));
		dp[u][i][1]=g[K][i][1];
	}
}
int main(){
	cin>>n>>k;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=1;i<=n;i++){
		for(int j=0;j<=k;j++){
			for(int k=0;k<=2;k++){
				if(j==0&&k==0)continue;
				dp[i][j][k]=-0x3f3f3f3f3f3f3f3f3fll;
			}
		}
	}
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		vec[u].push_back(v);
		vec[v].push_back(u);
	}
	dfs(1);
//	for(int i=1;i<=n;i++){
//		cout<<"i:\n";
//		for(int j=0;j<=k;j++){
//			for(int k=0;k<=1;k++)cout<<dp[i][j][k]<<" ";
//			cout<<"\n";
//		}
//	}
	long long ans=0;
	for(int i=0;i<=k;i++)ans=max(ans,max(dp[1][i][0],dp[1][i][1]));
	cout<<ans<<"\n";
	return 0;
}
// 
```

~~新功能真好用。~~

::::

---

### 题解 18：Solution AT_abc416_f [ABC416F] Paint Tree 2

- 作者：UniGravity（UID 582360）
- 发布时间：2025-07-27 10:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qr0jydj5

简单树形 dp。

考虑一个子树，发现子树外唯一会影响子树内的就是是否子树外有一条路径伸入子树内。

记入状态，$f(x,i,0/1)$ 表示 $x$ 子树内用了 $i$ 次操作，是否有子树外的路径延伸进来。

再记 $g(y,i,c)$ 表示 $x$ 的第 $y$ 个子树，花费 $i$ 次操作，钦定有 $c$ 个子树有路径延伸进去。容易直接背包。

考虑子树的情况：

* 子树外没有路径伸入。

  * 不选 $x$，贡献来自 $g$ 的 $c=0$ 部分。

  * 选 $x$，费用加一，贡献来自 $g$ 的 $c\le 2$ 部分。
 
* 子树外有路径伸入，贡献来自 $g$ 的 $c\le 1$ 部分。

时间复杂度 $O(NK^2)$ 的。[代码](https://atcoder.jp/contests/abc416/tasks/abc416_f)。

---

