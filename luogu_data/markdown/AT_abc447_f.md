# AT_abc447_f [ABC447F] Centipede Graph

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 树形 DP, 树的直径
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc447_f

## 题目描述

给定一棵有 $N$ 个顶点的树 $T$，顶点编号为 $1$ 到 $N$。第 $i$ 条边连接顶点 $A_i$ 和 $B_i$。

对于一个正整数 $k$，定义“长度为 $k$ 的蜈蚣图”为一个由如下步骤得到的 $3k$ 个顶点的图：

- 先准备一个有 $k$ 个顶点的路径图。
- 对于路径图中的每个顶点 $v$，新增两个只与 $v$ 相邻的新顶点。

例如，下图就是长度为 $4$ 的蜈蚣图。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc447_f/0d7dcd4b9b9d6a003dfed6243b9cda13efcd0f6ad00f6b35b2bbeced9c6e5998.png)

请你求出一棵树 $T$ 中，能够作为子图包含的“最长蜈蚣图”的长度 $x$ 的最大值。

给出 $Q$ 组测试数据，请分别求解。

## 输入格式

输入从标准输入读入，格式如下：

> $Q$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_Q$

每个测试用例的输入格式如下：

> $N$  
> $A_1$  $B_1$  
> $A_2$  $B_2$  
> $\vdots$  
> $A_{N-1}$  $B_{N-1}$

## 输出格式

输出 $Q$ 行。

第 $i$ 行输出第 $i$ 个测试用例的答案。

## 样例

### 样例输入 #1

```text
3
8
1 3
2 4
2 5
2 6
3 5
4 7
5 8
5
1 5
1 2
1 3
3 4
15
13 3
4 13
11 1
14 9
9 13
13 6
1 10
7 9
13 2
10 5
3 12
15 13
9 10
12 8
```

### 样例输出 #1

```text
2
1
3
```

## 提示

### 样例解释 1

对于第一个测试用例，由顶点 $2,3,4,5,6,8$ 构成的子图就是“长度为 $2$ 的蜈蚣图”。

树中不包含长度为 $3$ 或更长的蜈蚣图，因此答案为 $2$，应输出 $2$。

### 数据范围

- $1 \le Q$
- $3 \le N \le 2 \times 10^5$
- $1 \le A_i, B_i \le N$
- 给定的图是一棵树。
- 所有测试用例中 $N$ 的总和不超过 $2 \times 10^5$。
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-03-01 15:26
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/2f3k3xyx

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/2f3k3xyx`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

我们把 centipede graph 的定义转化一下。这种图就是中间一条链，链上每个点有两个分支。再说本质一点，就是链上的点（不含首尾）度为 $4$，链首尾的点度为 $3$。

注意到题目保证图为树，所以可以往树形 DP 方面想。显然，树的根对答案不会产生影响。本文默认 $1$ 为根。

令 $d_i$ 表示点 $i$ 的度。定义 $f_i$ 为强制 $i$ 作为链上一点的条件下链的最长长度。那么记 $j$ 为 $i$ 的子节点，$f_i \stackrel{\max}{=} f_j+1$。特别地，若 $d_i = 3$，$f_i=1$，因为这种情况下 $i$ 可以作为链的起点。若 $d_i \lt 3$，$f_i=0$。

那么 $f$ 的最大值是答案吗？请你打开你认为正确的折叠框。正确的折叠框内会有后续思路。

::::success[是]
恭喜你，回答错误。
::::

::::error[不是]
恭喜你，回答正确。

考虑答案可能是曲链，所以当 $d_i \ge 4$ 时，答案要和 $f$ 第一大、第二大的儿子的 $f$ 之和加一取较大值。

那么，现在答案更新是对的吗？
:::success[是]
恭喜你，回答错误。
:::
:::error[不是]
恭喜你，回答正确。

还有一种情况是 $d_i=3$ 时，$i$ 可以作为链的终点。
:::
::::

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/2f3k3xyx`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned ll
#define pii pair<int,int>
#define pli pair<ll,int>
#define pil pair<int,ll>
#define pll pair<ll,ll>
#define fi first
#define se second
#define gtc getchar
#define ptc putchar
using namespace std;
const int N=2e5+5;
int t;
int n;
int x[N],y[N];
int ans;
int f[N];//可往上转移
vector<int> e[N];
int d[N];
void dfs(int x,int fa){
	int maxn=-1,cida=-1;
	for(int y:e[x]){
		if(y==fa){
			continue;
		}
		dfs(y,x);
		if(f[y]>=maxn){
			cida=maxn;
			maxn=f[y];
		}
		else{
			cida=max(cida,f[y]);
		}
		if(d[x]>=4){
			f[x]=max(f[x],f[y]+1);
		}
	}
	if(d[x]==3){
		f[x]=1;
	}
	else if(d[x]==2){
		ans=max(ans,1);
	}
	ans=max(ans,f[x]);
	if(d[x]>=4){
		ans=max(ans,maxn+cida+1);
	}
	else if(d[x]==3){
		ans=max(ans,maxn+1);
	}
	return;
}
int main(){
	scanf("%d",&t);
	while(t--){
		scanf("%d",&n);
		ans=1;
		for(int i=1;i<=n;i++){
			d[i]=0;
			f[i]=0;
			e[i].clear();
		}
		for(int i=1;i<n;i++){
			scanf("%d%d",x+i,y+i);
			e[x[i]].push_back(y[i]);
			e[y[i]].push_back(x[i]);
			++d[x[i]];
			++d[y[i]];
		}
		dfs(1,0);
		printf("%d\n",ans);
	}
	return 0;
}
```

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/2f3k3xyx`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

[AC 记录](https://atcoder.jp/contests/abc447/submissions/73717532)。

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/2f3k3xyx`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

---

### 题解 2：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-03-01 07:46
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tzgzh3g2

求新概念树的直径。

设 $f_i$ 为以 $i$ 为结束点，不占用父节点的蜈蚣链最大长度。

设 $i$ 儿子个数为 $ch_i$，分类讨论：

* 若 $ch_i \ge 3$，则 $f_i = \max_j f_j + 1$。
* 若 $ch_i = 2$，则 $f_i = 1$。
* 若 $ch_i \le 1$，则 $f_i = 0$。

设点 $i$ 度数为 $d_i$，儿子结点中 $f_j$ 最大值为 $x$，次大值为 $y$，分类讨论：

* 若 $d_i \ge 4$，则将 $x+y+1$ 计入答案。
* 若 $d_i = 3$，则将 $x+1$ 计入答案。
* 若 $d_i = 2$，则将 $1$ 计入答案。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e+5 + 5;
int n, T, ans;
int f[maxn];
vector<int> v[maxn];
void dfs(int p, int fa) {
    int ch = 0, deg = 0, cmx = 0;
    for (int i : v[p]) {
        if (i != fa) {
            ch++;
            dfs(i, p);
            if (f[i] > f[p]) {
                cmx = f[p];
                f[p] = f[i];
            } else if (f[i] > cmx) {
                cmx = f[i];
            }
        }
        deg++;
    }
    if (deg >= 4) ans = max(ans, f[p] + 1 + cmx);
    else if (deg >= 3) ans = max(ans, f[p] + 1);
    else if (deg >= 2) ans = max(ans, 1ll);
    if (ch >= 3) f[p]++;
    else if (ch == 2) f[p] = 1;
    else f[p] = 0;
}
void GOGOGO() {
    cin >> n;
    ans = 0;
    for (int i = 1; i <= n; i++) {
        f[i] = 0;
        v[i].clear();
    }
    for (int i = 1; i < n; i++) {
        int x, y;
        cin >> x >> y;
        v[x].push_back(y), v[y].push_back(x);
    }
    dfs(1, 0);
    cout << ans << '\n';
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> T;
    while (T--) GOGOGO();
    return 0;
}
```

:::

---

### 题解 3：【ABC#447】F题题解

- 作者：flywen（UID 939027）
- 发布时间：2026-02-28 21:36
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ac3xv37v

也是一道水题，鉴于寒假末练了近 $30$ 道动态规划，这道题也是过了，遗憾的是我脑子进水爽吃两发WA。

### 题面

一棵有 $N$ 个节点的树，$u,v$ 两点路径上点集记作 $L$。

定义如果存在长度为 $k$ 的蜈蚣，那么存在距离为 $k$ 的 $u,v$ 两点（即 $L$ 大小为 $k$），并且 $L$ 中每个点拥有除 $L$ 以外**至少** $2$ 个相邻点。

求出最长的蜈蚣长度。

有 $Q$ 组数据，$\sum N\le2\times 10^5$。

### 题解

即求最长路径，满足路径上每个点都有 $2$ 个以上不在路径上的相邻点，显然是树形dp直接加上条件即可。

以下是我直观的思路，感觉不如上面一句话简洁。

先声明几件直观的事情：

* 身体节点：点集 $L$ 中的节点，即在路径 $(u,v)$ 上。
* 头\尾：蜈蚣末端的身体节点（只拥有一个相邻的身体节点），即 $u,v$。
* 节：蜈蚣中一个身体节点及其相邻的两个非身体节点。

选定 $1$ 为根节点，蜈蚣就可以分为两种：

* 直蜈蚣：头尾中一个是另一个的祖先。 
* 弯蜈蚣：不是直蜈蚣的蜈蚣。

#### 树形dp

**定义状态**：定义 $f_u$ 为以 $u$ 为顶端**不使用父节点**的**最长直蜈蚣长度**。

**初始化**：当 $u$ 有至少 $3$ 个相邻节点时，显然可以构成长度为 $1$ 的蜈蚣，那么初始化 $f_u=1$。

**转移方程**：当 $u$ 有至少 $4$ 个相邻节点时，自己构成的一节可以接上以子节点 $v$ 为顶端不使用父节点的直蜈蚣，那么有转移方程：$f_u=\max\{f_u,\max_{v\in son(u)} \{ f_v \} + 1\}$。

**计算答案**：
* 首先 $f_u$ 肯定可以贡献到答案中。
* 当 $u$ 有至少 $3$ 个相邻节点时，和转移方程类似 $\max_{v\in son(u)} \{ f_v \} + 1$ 也可以贡献到答案当中。
* 当 $u$ 有至少 $4$ 个相邻节点时，可能存在弯蜈蚣，长度为子节点中最大的不使用父节点的直蜈蚣和次大的之和，再上自己贡献的一节。

实现详见代码，时间复杂度 $O(n)$。
::::success[代码]
```cpp
int n,ans = 1;
int f[N]; //以u为顶端不使用父节点的最长直蜈蚣
vector<int>e[N];

void dfs(int u,int fa){
	if(e[u].size() >= 3)f[u] = 1; //拥有3个以上相邻节点
	int mx1 = 0,mx2 = 0;
	for(int i = 0;i < e[u].size();++i){
		int v = e[u][i];
		if(v != fa){
			dfs(v,u);
			if(f[v] > mx1){
				mx2 = mx1;
				mx1 = f[v];
			}
			else if(f[v] > mx2)mx2 = f[v];
		}
	}
	if(e[u].size() >= 4)f[u] = max(mx1 + 1,f[u]); //一个向下延伸,u和2个相邻节点构成一节
	ans = max(f[u],ans);
	if(e[u].size() >= 3)ans = max(ans,mx1 + 1); //u和2个相邻节点构成一节
	if(e[u].size() >= 4)ans = max(ans,mx1 + mx2 + 1); //u和2个相邻节点构成一节,并且这一节作为转折,连接以另外2个儿子为顶端的直蜈蚣
}

int solve(){
	n = in();
	ans = 1;
	for(int i = 1;i <= n;++i)e[i].clear(),f[i] = 0;
	for(int i = 1;i < n;++i){
		int u = in(),v = in();
		e[u].push_back(v);
		e[v].push_back(u);
	}
	dfs(1,0);
	return ans;
}
```
::::

---

### 题解 4：ABC447F solution

- 作者：4C45（UID 1443133）
- 发布时间：2026-03-01 13:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1yp5sns5

考虑蜈蚣路径两个端点的度数都至少为 $3$，其余点度数至少为 $4$。

DP。设 $f_u$ 为从 $u$ 向下挂一个形如 $4,4,\cdots,4,3$ 的最长链长，对着这个做转移。

$$\begin{cases}f_u=\max\{\max_{v\in son(u)} f_v+1,1\} & (deg_u\ge 4)\\f_u=1 & (deg_u= 3)\\f_u=0 & \text{otherwise}\end{cases}$$

设 $ans_u$ 为路径 LCA 在 $u$ 的答案最大值。

$$\begin{aligned}ans_u=\max\{&(\max_{v\in son(u)} f_v+\operatorname{secondmax}\limits_{t\in son(u)} f_t+1)[deg_u\ge 4],\\&(\max_{v\in son(u)} f_v+1)[deg_u\ge 3],\\&0\}\end{aligned}$$

$ans$ 最大值即为最终答案。

:::info[ABC447F]

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define rep(i,a,b) for(int i=a;i<=b;i++)
#define ir(i,a,b) for(int i=b;i>=a;i--)
#define db double
#define ld long double
#define YES cout<<"YES\n"
#define Yes cout<<"Yes\n"
#define NO cout<<"NO\n"
#define No cout<<"No\n"
#define re return
#define len(str) (str.length())
#define inr(L,R,l,r) (l<=L and R<=r)
#define ofr(L,R,l,r) (L>r or l>R)
#define lowbit(x) (x&(-x))
#define tn2 tuple<node*,node*>
#define tn3 tuple<node*,node*,node*>
#define mt make_tuple
#define np nullptr
#define ioo cin.tie(0)->sync_with_stdio(0);cout.tie(0)->sync_with_stdio(0);
#define popc __builtin_popcount
using namespace std;
const int maxn=2e5+114;
vector<int> G[maxn];
int deg[maxn],f[maxn],g[maxn];
int ans;
void dfs(int u,int fa)
{
	if(deg[u]>=3) f[u]=1;
	for(auto v:G[u])
	{
		if(v==fa) continue;
		dfs(v,u);
		if(deg[u]>=4 and deg[v]>=3)
		{
			int t=f[v]+1;
			if(f[u]<t)
			{
				g[u]=f[u];f[u]=t;
			}else if(g[u]<t) g[u]=t;
		}
		if(deg[u]>=3) ans=max(ans,f[v]+1);
	}
	if(g[u]) ans=max(ans,f[u]+g[u]-1);
}
void solve()
{
	int n;
	cin>>n;
	ans=1;
	rep(i,1,n) G[i].clear(),deg[i]=0,f[i]=g[i]=0;;
	rep(i,1,n-1) 
	{
		int u,v;
		cin>>u>>v;
		G[u].push_back(v);
		G[v].push_back(u);
		deg[u]++;deg[v]++;
	}
	dfs(1,0);
	cout<<ans<<endl;
}
int main()
{
	int q;
	cin>>q;
	while(q--)
	{
		solve();
	}
	re 0;
}
```

:::

---

### 题解 5：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：SClan_Official（UID 911054）
- 发布时间：2026-03-01 16:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qyj4sn4y

> 数据结构学傻了 be like：。

这个“毛毛虫”有什么性质？我们为了便于讨论，定义其“躯干”为中间的一条，也就是度数 $>1$ 的节点。同时，定义其长度为其躯干的节点个数，也就是总点数乘 $\dfrac{1}{3}$。

那么，除非这个“毛毛虫”长度为 $1$，否则躯干的端点度数都应当为 $3$，而中间的点（躯干上除了端点之外的点）的度数都应当为 $4$。

因为是树上，可能还会连接其它的边，也就是说应该是端点度数 $\ge 3$，中间点度数 $\ge 4$。

然后你会发现这个东西基本是可合并的。只需要有两条链，一个端点重合，重合的那个端点和两条链的中间点度数 $\ge 4$，两条链的端点去掉中间重合的点度数 $\ge 3$ 即可。

考虑点分治。

需要考虑一些细节。

1. 点分中心度数 $\le 2$ 时，不可以统计子树答案，不然会爆炸。
2. 点分中心度数 $=3$ 时，各个子树是独立的。
3. 点分中心度数 $\ge 4$ 时，各个子树并不是独立的。
4. 同时，不能用容斥统计答案（因为是最值），必须使用二叉合并，也就是对于每个子树统计一次答案（利用之前的子树的信息），统计完再把这个子树加进去。不能边统计边加。
5. 我们说过了，如果长度为 $1$ 那么不满足上面的性质。但是，长度为 $1$ 就说明整条毛毛虫是一条长为 $3$ 的链，因为树的点数至少为 $3$ 所以必然存在这样的链。所以，如果点分治无法统计出合法答案，那么实际上的答案为 $1$。

:::info[code&submission]

[submission](https://atcoder.jp/contests/abc447/submissions/73703467)。

```cpp
/*
一条树链 其中左右端点度数 >= 3，中间的度数 >= 4

『在最高点统计』

LCA。

分治。

对，点分治！但是你只能二叉合并。

这根本不是个问题！
*/
#include <cstdio>
#include <vector>
#include <algorithm>

using namespace std;

int fa[200005];
int deg[200005];
vector<int> ch[200005], near[200005];

void dfs(int u, int ffa = 0)
{
	auto it = find(ch[u].begin(), ch[u].end(), ffa);
	if (it != ch[u].end())
	{
		ch[u].erase(it);
	}
	fa[u] = ffa;
	for (int v : ch[u]) dfs(v, u);
}

bool mark[200005];
int get_cent(int u)
{
	while (fa[u] && !mark[fa[u]]) u = fa[u];
	int total_sz = 0;
	auto calc_totalsz = [&](auto self, int u) -> void { total_sz++; for (int v : ch[u]) if(!mark[v]) self(self, v); };
	calc_totalsz(calc_totalsz, u);
	auto get_cent = [&](auto self, int u) -> int { int sum = 1, maxn = 0; for (int v : ch[u]) if(!mark[v]) { int res = self(self, v); if (res < 0) return res; sum += res; if (res > maxn) maxn = res; } if (total_sz - sum > maxn) maxn = total_sz - sum; if (maxn <= total_sz / 2) return -u; return sum; };
	return -get_cent(get_cent, u);
}

int solve(int u)
{
	u = get_cent(u);
	//printf("u = %d\n", u);
	mark[u] = true;
	int l3 = -0x3f3f3f3f, maxn = 1;
	if (deg[u] >= 3) l3 = 0;
	for (int v : near[u])
	{
		if (!mark[v])
		{
			auto cal_it = [&](auto self, int u, int len, int lst) -> void
				{
					if (deg[u] >= 3 && len + l3 + 1 > maxn) maxn = len + l3 + 1;
					//if (deg[u] >= 3 && len > l3) l3 = len;
					if (deg[u] >= 4)
					{
						for (int v : near[u])
						{
							if (!mark[v] && v != lst) self(self, v, len + 1, u);
						}
					}
				};
			cal_it(cal_it, v, 1, u);
			if (deg[u] >= 4)
			{
				auto update_it = [&](auto self, int u, int len, int lst) -> void
					{
						//if (deg[u] >= 3 && len + l3 > maxn) maxn = len + l3;
						if (deg[u] >= 3 && len > l3) l3 = len;
						if (deg[u] >= 4)
						{
							for (int v : near[u])
							{
								if (!mark[v] && v != lst) self(self, v, len + 1, u);
							}
						}
					};
				update_it(update_it, v, 1, u);
			}
		}
	}
	for (int v : near[u])
	{
		if (!mark[v])
		{
			int res = solve(v);
			if (res > maxn) maxn = res;
		}
	}
	return maxn;
}

int main()
{
	int t;
	scanf("%d", &t);
	while (t--)
	{
		int n;
		scanf("%d", &n);
		for (int i = 1; i <= n; i++)
		{
			deg[i] = 0;
			ch[i].clear();
			near[i].clear();
			fa[i] = 0;
			mark[i] = false;
		}
		for (int i = 2; i <= n; i++)
		{
			int u, v;
			scanf("%d%d", &u, &v);
			ch[u].push_back(v);
			ch[v].push_back(u);
			near[u].push_back(v);
			near[v].push_back(u);
			deg[u]++; deg[v]++;
		}
		dfs(1);
		printf("%d\n", solve(1));
	}
	return 0;
}
```

笑点解析：这个【】拼尽全力无法做出 G 遗憾离场。

笑点解析 $2$：这个【】每次求重心都是直接忽略点分治的 `mark` 的，并且没有判断子树根节点是否有 `mark`。

:::

---

### 题解 6：AT_abc447_f

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-03-01 11:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lku8js9q

## 做法

定义 $dp_u$ 表示点 $u$ 父亲方向可拓展情况下，以 $u$ 为一个端点在子树 $u$ 内的最大蜈蚣图长度。

考虑转移，首先统计子树中最大的 $mx\gets dp_v$，次大的 $lt\gets dp_v$。

如果点 $u$ 是根。

考虑点 $u$ 是蜈蚣图的一个中间点，当前点 $u$ 点儿子数量 $\ge 4$；那么就可以构成一个 $mx+lt+1$ 点长度的蜈蚣图。$ans\gets mx+lt+1$。

如果 $u$ 的儿子数量 $\ge 3$，说明可以以点 $u$ 作为蜈蚣图的一个顶点。$ans\gets mx+1$。

如果 $u$ 不是根。

考虑点 $u$ 是蜈蚣图的一个中间点，只需要儿子数量 $\ge 3$；在算上一个父亲就可以构成一个蜈蚣图。$ans\gets mx+lt+1$。

如果 $u$ 是顶点，只需要儿子数量 $\le 2$；算上父亲即可构造。$ans\gets mx+1$。

额外注意，当点 $u$ 儿子数量 $\ge 3$ 说明它可以作为一个中间层；$dp_u=mx+1$；如果儿子数 $=2$，那么它可以作为一个顶点 $dp_u=1$，否则 $\le 1,dp_u=0$。

## 代码
::::success[Accepted code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+10;
int n,dp[N],ans;
vector<int>G[N];
void dfs(int u,int fa)
{
    dp[u]=0;
    int num=0;
    int lt=0;
    for(auto v:G[u])
    {
        if(v==fa)continue;
        dfs(v,u);num++;
        if(dp[u]>=dp[v])
        {
            lt=max(lt,dp[v]);
        }
        else lt=dp[u],dp[u]=dp[v];
    }
    if(u==1)
    {
        if(num>=4)
        {
            ans=max(ans,dp[u]+lt+1);
        }
        else if(num==3)
        {
            ans=max(ans,dp[u]+1);
        }
    }
    else
    {
        if(num>=3)
        {
            ans=max(ans,dp[u]+lt+1);
        }
        else if(num==2)
        {
            ans=max(ans,dp[u]+1);
        }
    }
    if(num>=3)dp[u]++;
    if(num==2)dp[u]=1;
    if(num<=1)dp[u]=0;
}
void solve()
{
    cin>>n;ans=1;
    for(int i=1;i<n;i++)
    {
        int u,v;
        cin>>u>>v;
        G[u].push_back(v);
        G[v].push_back(u);
    }
    dfs(1,0);
    cout<<ans<<"\n";
    for(int i=1;i<=n;i++)G[i].clear();
}
signed main()
{
    ios::sync_with_stdio(0);
    cout.tie(0);
    cin.tie(0);
    int T;
    cin>>T;
    while(T--)solve();
    return 0;
}
```
::::

---

### 题解 7：solution - AT_abc447_f

- 作者：LuoTianyi_（UID 2058342）
- 发布时间：2026-03-01 08:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sgqteqrp

以下把题目中的「centipede（蜈蚣）」称为「caterpillar（毛毛虫）」‌，因为这个结构确实是一只毛毛虫。同时令「身体」表示毛毛虫中度数 $>1$ 的节点，「脚」表示毛毛虫中度数为 $1$ 的节点。

显然是 dp。

大体上 dp 的方式就是从叶子向上，以毛毛虫的身体为准看看能有多长的毛毛虫。显然需要考虑以 $u$ 为身体的时候，脚是否包含了 $fa_u$，于是可以令 $f_{u,0/1}$ 表示在身体包含 $u$ 的毛毛虫中，该毛毛虫的脚是否包含 $fa_u$，的最长毛毛虫长度。

转移是容易的，令 $v$ 为 $u$ 的某个儿子，显然 $f_{u,0/1}$ 只能从 $f_{v,0}$ 转移，然后直接从 $\max _{v \in son(u)} f_{v,0}$ 转移过来就可以了，注意判断剩下与 $u$ 相邻的节点是否能构成 $u$ 的脚。

但是这样漏掉了一种情况，就是可能会出现毛毛虫的头不在 $u$ 上，而是头和尾分别在 $u$ 的两个子树内，不过也不难，只需要选 $f_{v,0}$ 最大和次大通过 $u$ 连起来成为一条毛毛虫就可以了，同时也要判断是否能构成 $u$ 的脚。

答案就是上面所有东西的 $\max$。

时间复杂度 $O(n)$。

---

代码：

```cpp
// === / 多少次我奔跑向前不再怕明天 恍惚间记忆里的麦田 你在其间 笑得明艳 / ===

int n,f[N][2],ans=0;
vector <int> p[N];

il void dfs(int u,int ufa)
{
	int son=p[u].size()-(u!=1),deg=p[u].size();
	for(auto v:p[u]) v^ufa&&(dfs(v,u),1);
	f[u][0]=f[u][1]=0;
	
	int mv1=0,mv2=0;
	for(auto v:p[u]) if(v^ufa) f[v][0]>mv1?(mv2=mv1,mv1=f[v][0]):(f[v][0]>mv2&&(mv2=f[v][0]));
	if(deg>=4) chmax(ans,mv1+mv2+1);
	if(son>=3) f[u][0]=mv1+1; else f[u][0]=0;
	if(deg>=3) f[u][1]=mv1+1; else f[u][1]=0;
	if(son>=2) chmax(f[u][0],1);
	if(deg>=2) chmax(f[u][1],1);
}

il void solve()
{
	read(n);
	rep(i,0,n+1) clr(p[i]),f[i][0]=f[i][1]=0;
	_::r(p,n-1,false);
	
	ans=0;
	dfs(1,0);
	rep(i,1,n) chmax(ans,max(f[i][0],f[i][1]));
	write(ans,'\n');
}
```

---

华风夏韵，洛水天依！

---

### 题解 8：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：BGM114514（UID 705058）
- 发布时间：2026-03-01 20:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7or4206l

考虑蜈蚣 (Centipede) 的结构，显然是两端三度点，中间四度点。

既然问在树上的最长长度，那么考虑树形 dp 维护这个结构。

状态为 $f_u$，表示从 $u$ 开始往下，在 $u$ 的子树中能做到的最长的“半条蜈蚣”（即只确定了一端且可以通过点 $u$ 继续和上面拼凑）的长度。

------

为了计算 $u$ 子树内的答案，分类讨论点 $u$ 的度数：

- 四度及以上：作为**中继点**时可以将与 $u$ 相邻的两条“半条蜈蚣”拼起来，因为只能在子树里选，故取子节点中的最大“半条蜈蚣”长度 $ma$ 和次大长度 $sec$，相加后再加上 $u$ 的贡献 $1$。最后 $f_u=ma+1$。其实 $u$ 也可以作为端点，但这里有个小优化，将 $ma$ 和 $sec$ 预先设为 $0$ 可以不考虑这个情况，因为 $u$ 作为端点时可想象成接了长度为 $0$ 的 $sec$，显然不会影响**此计算方式下**的答案。
- 三度：只能作为端点，此时只能接子树中的最大长度 $ma$，因此贡献为 $ma+1$。由于其只能作为端点，所以 $f_u=1$（可以作为新的起点往上接）。
- 否则对答案无贡献，且 $f_u=0$。

实现时可以将 $f_u$ 作为 dfs 的返回值，从而省掉一个状态数组。

**还有一个 corner case：答案至少为 $1$ 而非 $0$，证明显然。**

## Code

```cpp
#include<bits/stdc++.h>
//#define int long long
using namespace std;
const int maxn=2e5+5;
int n;
vector<int> vec[maxn];
int ans;
int dfs(int u,int fa){
	int ma=0,sec=0;
	for(int v:vec[u]){
		if(v==fa)continue;
		int val=dfs(v,u);
		if(val>ma)sec=ma,ma=val;
		else sec=max(sec,val);
	}
	if(vec[u].size()>=4){//分讨
		ans=max(ans,ma+sec+1);//算贡献
		return ma+1;
	}else if(vec[u].size()==3){
		ans=max(ans,ma+1);//同上
		return 1;//不是 0！！！
	}
	else return 0;
}
void solve(){
	ans=1;//corner case
	cin>>n;
	for(int i=1;i<=n;i++)vec[i].clear();
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		vec[u].push_back(v);
		vec[v].push_back(u);
	}
	dfs(1,1);
	cout<<ans<<"\n";
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	int T;
	cin>>T;
	while(T--)solve();
	return 0;
}
```

---

### 题解 9：【树形DP】ABC447F

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-03-01 11:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a60h8cyw

# 【树形 DP】ABC447F

[原题链接](https://atcoder.jp/contests/abc447/tasks/abc447_f)

## 简要题意

在给定的树 $T$ 中，找出一个包含节点数最多的“长度为 $x$ 的蜈蚣图”作为子图，输出最大长度 $x$。

蜈蚣图的定义：

1. 首先有一条包含 $x$ 个节点的**主链**。
2. 主链上的每个节点 $v$，都需额外连接两个与 $v$ 相连的节点。

具体形状可以看原题给的图片。

## 思路

### 问题转化

我们要统计的是主链的最大长度 $x$。通过观察，可以将蜈蚣图的定义转化到对结点的度数限制上，对于主链上的节点 $v_i$：

1. **当 $x=1$ 时**：主链只有一个点，它需要连接 2 个叶子，因此该点在原树中的度数 $\text{deg}(v) \ge 2$（我对拍没问题但暴力交上去发现错得一模一样才意识到这个点）。
2. 当 $x > 1$ 时：
   - **链的两个端点**：需要连接 1 个链内邻居和 2 个叶子，故在原树中度数 $\text{deg}(v) \ge 3$。
   - **链的中间节点**：需要连接 2 个链内邻居和 2 个叶子，故在原树中度数 $\text{deg}(v) \ge 4$。

$x = 1$ 的情况直接特判即可，$x > 1$ 可以转化为：在树中找到一条最长的路径，使得路径两端点度数 $\ge 3$，路径中间节点度数 $\ge 4$。

这个东西类似于求树的直径，我们枚举这条最长的主链的两个端点的 LCA（即链的最高点），然后维护其向子树方向延伸的最长和次长合法路径长度。

### 树形DP求解

考虑设状态：

- $d_1(u)$：以 $u$ 为最高点，向子树 $v$ 方向延伸的路径最长长度，长度不包括 $u$ 本身。
- $d_2(u)$：次长长度。
- 这里的“延伸”要求：路径中间经过的点度数必须 $\ge 4$，路径的终点（叶子方向的端点）度数 $\ge 3$，**但 $u$ 点自身的度数无所谓**。

考虑转移方程，对于节点 $u$ 的子节点 $v$，考虑其可以贡献什么值用来更新 $d_1(u)$ 和 $d_2(u)$：

- 如果 $\text{deg}(v) \ge 4$：$v$ 可以作为一个中间节点，贡献值为 $d_1(v) + 1$（之所以要加 $1$，是因为我们定义中没把 $v$ 自己算进去，只算了能往下延伸多少）。
- 如果 $\text{deg}(v) = 3$：$v$ 只能作为路径的终点，贡献值为 $1$。
- 如果 $\text{deg}(v) < 3$：无法作为蜈蚣图主链的一部分，贡献为 $0$。

记贡献为 $c$，则只需要像树的直径那样，按照 $c > d_1(u)$ 和 $c > d_2(u)$ 分类转移即可。

### 答案统计

DP 做完了，如何统计答案？我们遍历每个节点 $i$，考虑其作为主链上的一点的贡献：

- 作为中间节点：若 $\text{deg}(i) \ge 4$，它可以连接两个子树方向的延伸路径，长度为 $d_1(i) + d_2(i) + 1$。
- 作为链的端点：若 $\text{deg}(i) \ge 3$，它可以作为一条向下延伸路径的起点，长度为 $d_1(i) + 1$。
- **特殊情况**：若 $\text{deg}(i) \ge 2$，则长度为 $1$。

关于复杂度，每个测试点进行一次 DFS 遍历和一次 $O(N)$ 的统计，总时间复杂度为 $O(\sum N)$。

## 代码

```cpp
#include <bits/stdc++.h>

#ifdef LOCAL_DEBUG
    #define dbg(x) (cerr << #x <<  " = " << x << endl)
#else
    #define dbg(x)
#endif

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;

const LL INFLL = 1e18;
const int N = 5e5 + 10;

int n;
vector<vector<int>> e(N);
vector<int> deg;
vector<int> d1, d2;

void dfs(int u, int fa) {
    for (auto v : e[u]) {
        if (v != fa) {
            dfs(v, u);
            int contrib = 0;
            if (deg[v] >= 4) {
                contrib = d1[v] + 1;
            } else if (deg[v] == 3) {
                contrib = 1;
            } 

            if (contrib > d1[u]) {
                d2[u] = d1[u];
                d1[u] = contrib;
            } else if (contrib > d2[u]) {
                d2[u] = contrib;
            }
        }
    }
}

void solve() {
    cin >> n;
    for (int i = 1; i <= n; i++) {
        e[i].clear();
    }

    deg.assign(n + 1, 0);

    for (int i = 1; i < n; i++) {
        int u, v;
        cin >> u >> v;
        e[u].push_back(v);
        e[v].push_back(u);
        deg[u]++;
        deg[v]++;
    }

    d1.assign(n + 1, 0);
    d2.assign(n + 1, 0);

    dfs(1, 0);

    int res = 0;
    for (int i = 1; i <= n; i++) {
        if (deg[i] >= 2) {
            res = max(res, 1);
        }
        if (deg[i] >= 4) {
            res = max(res, d1[i] + d2[i] + 1);
        }

        if (deg[i] >= 3) {
            res = max(res, d1[i] + 1);
        } else {
            res = max(res, d1[i]);
        }
    }
    cout << res << "\n";
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);
    
    int T = 1;
    cin >> T;
    while (T--) {
        solve();
    }
    
    return 0;
}
```

---

### 题解 10：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：Guoguo2013（UID 1070982）
- 发布时间：2026-03-01 11:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lcqdi59u

如果我能同时自己（没有赛时）做出一场 ABC 的 E 和 F，说明这场 ABC 真的很水了。

### 题意简介：
定义长度为 $k$ 的蜈蚣图为一条长度为 $k$ 的链，然后再在链里的每个点再连上两个点组成的图，可以看图辅助理解，图为长度为四的蜈蚣图：

![图](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc447_f/0d7dcd4b9b9d6a003dfed6243b9cda13efcd0f6ad00f6b35b2bbeced9c6e5998.png)

给你一棵树，问你树里包含有最长长度为多少的蜈蚣图。

### 思路：
我用的树形 DP，的思想写了一个 dfs，经典的 `int dfs(int u, int fa)` 返回值为以 $u$ 为根的子树里最长的**能往上传的**蜈蚣图的最长长度。

我用了一个全局变量 `daan`，统计答案。

先想返回值怎么求，设返回值为 `dan`，$u$ 的子节点个数记为 $son_u$，如果 $son_u < 2$，则 `dan = 0` 就行；如果 $son_u \geq 2$ 的话，那至少可以用两个子节点和 $u$ 组成一个长度为 $1$ 的蜈蚣图，那先让 `dan = 1`；如果 $son_u \geq 3$ 的话，那就可以往下递归找到最大的 `dfs(v, u)`，也就是子节点为根能组成的最长的**能往上传的**蜈蚣图，再接上挑两个其它的子节点和 $u$ 组成的蜈蚣图，这个的长度等于最大的 `dfs(v, u) + 1`，$1$ 是 $u$ 与两个子节点组成的一段，让 `dan = max(dan, 最大的 dfs(v, u) + 1)`，这样所有能最长的**能往上传的**蜈蚣图长度就算完了，在 `return` 之前别忘了先让 `daan = max(daan, dan)`。

刚才一直把“能往上传的”标黑，说明还有不能往上传的，比如说 $son_u \geq 1$ 且 $u \neq 1$（我在这里默认 $1$ 为根，显然谁是根对答案没有影响）时，可以用 $u$ 的父节点，$u$，$u$ 的一个子节点组成一个长度为 $1$ 的蜈蚣图，`daan = max(daan, 1ll)`；$son_u \geq 2$ 且 $u \neq 1$ 时，可以用跟上一段一样的方式，只不过把一个子节点换成父节点，组成蜈蚣图，`daan = max(daan, 最大的 dfs(v, u) + 1)`；$son_u \geq 3$ 且 $u \neq 1$ 或是 $son_u \geq 4$ 时，可以选长度最大的两个子节点拼在一块，它自己用两个子节点或一子一父和自己组成一段，`daan = max(daan, 最大的 dfs(v, u) + 第二大的 dfs(v, u)+ 1)`。

这就是所有的情况了，有点多，如果看着有点看不太懂可以看代码。

### 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
#define PII pair< int, int >

using namespace std;

const int N = 5e5 + 5, mod = 998244353;
int T, n, h[N], e[N], ne[N], idx, son[N], daan;

template< typename T >inline void read(T &x){bool f=1;x=0;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-') f=!f;ch=getchar();}while(ch>='0'&&ch<='9'){x=(x<<1)+(x<<3)+(ch^48);ch=getchar();}x=(f?x:-x);return;}
template< typename T, typename ... L > void read(T &a , L && ... b) { read(a); read(b ...); }
int ksm(int a, int b, int p){int ans = 1;while(b){if(b & 1)ans =(ans*a)%p;b >>= 1;a = (a*a) % p;}return ans;}
void add(int u, int v){
	e[++idx] = v;
	ne[idx] = h[u];
	h[u] = idx;
}
int dfs(int u, int fa){
	int dan = 0, fi = 0, se = 0;
	for (int i = h[u]; ~i; i = ne[i]){
		int v = e[i];
		if (v == fa) continue;
		son[u]++;
		int aaa = dfs(v, u);
		if (aaa > fi){
			se = fi;
			fi = aaa;
		}
		else if (aaa > se) se = aaa;
	}
	if (son[u] >= 2) dan = 1;
	if (son[u] >= 3) dan = max(dan, fi + 1);
	if (son[u] >= 1 && u != 1) daan = max(daan, 1ll); 
	if (son[u] >= 2 && u != 1) daan = max(daan, fi + 1);
	if (son[u] >= 3 && u != 1 || son[u] >= 4) daan = max(daan, fi + se + 1);
	daan = max(daan, dan);
	return dan; 
}
void solve(){
	read(n);
	for (int i = 1; i <= n; i++) h[i] = -1;
	for (int i = 1; i <= n; i++) son[i] = 0;
	idx = 0;
	for (int i = 1; i < n; i++){
		int u, v;
		read(u, v);
		add(u, v);
		add(v, u);
	}
	daan = 0;
	dfs(1, 0);
	printf("%lld\n", daan);
}
signed main(){
//	freopen("a.in", "r", stdin);
//	freopen("a.out","w",stdout);
	read(T);
	while (T--) solve();
	return 0;
}

```

---

### 题解 11：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-03-01 10:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yqk8jrpy

一眼就是个与求树的直径类似的树形 DP。

考虑蜈蚣图的构造（以下所有度数都是在蜈蚣图中的度数，中间节点即为题目描述的图中位居中间行的 $4$ 个节点，即蜈蚣的身体）：

- 对于长度为 $1$ 的，中间节点度数为 $2$。
- 对于长度大于 $1$ 的，最前面和最后面中间节点的度数为 $3$，其他中间节点度数为 $4$。

然后我们就想到对点的度数分类进行转移。

记 $u$ 节点为当前考虑的节点，$f_u$ 为以 $u$ 为起点（最前面中间节点），蜈蚣延伸到 $u$ 的子树内的最大长度，$d_u$ 为 $u$ 节点的度数，$ans$ 为最终答案，将最前面和最后面中间节点称作蜈蚣图的端点，则有如下转移：  

- $d_u\le 2$，$u$ 不能当中间节点，$f_u=0$。
- $d_u=3$，$u$ 只能当端点，向上贡献给父亲的 $f_u=1$，同时记 $u$ 的所有儿子中的最大 $f$ 值为 $g$，则 $ans$ 与 $g+1$ 比大小更新。
- $d_u>3$，$u$ 可以当所有中间节点，那么记所有儿子中的最大两个 $f$ 值为 $g_1,g_2$，钦定 $g_1 \le g_2$。那么若没有向父亲贡献，则有 $ans$ 与 $g_2+1$ 比大小或与 $g_1+g_2+1$ 比大小更新（分别对应当端点和非端点中间节点，当然直接与 $g_1+g_2+1$ 比大小即可）。若需要向父亲贡献，则只能是非端点中间节点，所以 $f_u=g_2+1$。

思路梳理好之后代码实现就很容易了。注意 $N\ge 3$，所以 $ans$ 的初值是 $1$。

赛时想到了按度数分类，但是分 $d_u>3$ 的时候崩了，饮恨离场。

```cpp
#include <bits/stdc++.h>
#define rep(i, a, b) for(int i = (a); i <= (b); i++)
#define bck(i, a, b) for(int i = (a); i >= (b); i--)
using namespace std;
namespace Mycode {...}
using namespace Mycode;
const int N = 2e5 + 5;     
int tim, n, cnte, f[N], ans, d[N], hd[N];    
struct edges {
	int nxt, to; 
} ed[N * 2]; 
void adde(int u, int v) {
	ed[++cnte] = (edges) {hd[u], v}; 
	hd[u] = cnte; 
	return; 
} 
void slv(int u, int fa) {
	if(d[u] <= 2) {
		f[u] = 0; 
		for(int i = hd[u]; i; i = ed[i].nxt) {
			int v = ed[i].to; 
			if(v == fa) continue; 
			slv(v, u); 
		} 
	}  
	else if(d[u] == 3) {
		f[u] = 1; 
		int g = 0; 
		for(int i = hd[u]; i; i = ed[i].nxt) {
			int v = ed[i].to; 
			if(v == fa) continue; 
			slv(v, u); 
			cmax(g, f[v]); 
		} 
		cmax(ans, g + 1); 
	} 
	else {
		int g1 = 0, g2 = 0; 
		for(int i = hd[u]; i; i = ed[i].nxt) {
			int v = ed[i].to; 
			if(v == fa) continue; 
			slv(v, u); 
			if(g2 < f[v]) g1 = g2, g2 = f[v]; 
			else if(g1 < f[v]) g1 = f[v];  
		} 
		f[u] = g2 + 1; 
		cmax(ans, g1 + g2 + 1);
	} 
	return; 
}
void solve() {
	memset(hd, 0, sizeof(hd)); 
	memset(f, 0, sizeof(f)); 
	memset(d, 0, sizeof(d));  
	cnte = 0, ans = 1;  
	n = rd(); 
	for(int i = 1, u, v; i < n; i++) {
		u = rd(), v = rd(); 
		adde(u, v), adde(v, u); 
		d[u]++, d[v]++; 
	} 
	slv(1, 1); 
	write(ans);
	putchar('\n'); 
	return; 
}
int main() {
	tim = rd(); 
	while(tim--) solve(); 
	return 0;
}
```

---

### 题解 12：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：wanghuwang666（UID 1179108）
- 发布时间：2026-03-01 10:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z1opuehu

题目给了蜈蚣图的定义。现给定一棵树，求最长的蜈蚣子图。

难点就在于有时候蜈蚣会“拐弯”，比如下图的情况，这就要求我们分类讨论。

![拐弯的蜈蚣](https://www.boxim.online/file/box-im/image/20260301/2027913335895662592.png)

于是我们开始树形 DP，记 $son(x)$ 表示 $x$ 的**儿子集合**，$size_x$ 为 $x$ 的**儿子的个数**。

设 $f_x$ 表示从节点 $x$ 为蜈蚣的一个端点，**向下延伸**最长的蜈蚣图的长度，当 $size_x\ge 3$ 时，选出两个子节点当蜈蚣的脚，另外一个向下继续延伸，则有：

$$
f_x =\begin{cases} \max_{y\in son(x)}\{f_y+1\}&(size_x\ge 3)\\
1&(size_x=2)\\
0&(size_x\le 1)\end{cases}
$$

预处理出来 $f_x$，我们开始统计答案，记 $g_x$ 表示最终经过 $x$ 的最长蜈蚣图长度，则有：

$$
g_x =\begin{cases}
\max_{y_1,y_2\in son(x)}\{f_{y_1}+f_{y_2}+1\}&(size_x\ge 3)\\
\max_{y\in son(x)}\{f_{y}+1\}&(size_x= 2)\\
1&(size_x= 1)\\
0&(size_x< 1)
\end{cases}
$$

可以借助下图理解。

![1](https://www.boxim.online/file/box-im/image/20260301/2027918125455286272.png)

但对于 $x=\text{root}$ 时，点 $x$ 不存在与父节点的边，要再多选出一条儿子边，需要特殊讨论，也就是条件改了一下：

$$
g_x =\begin{cases}
\max_{y_1,y_2\in son(x)}\{f_{y_1}+f_{y_2}+1\}&(size_x\ge 4)\\
\max_{y\in son(x)}\{f_{y}+1\}&(size_x= 3)\\
1&(size_x= 2)\\
0&(size_x\le 1)
\end{cases}
$$

最终答案就是 $\max\{g_x\}$。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long

using namespace std;

const int N=200005;

vector<int> v[N];
int f[N];
bool cmp(int a,int b){return a>b;}
int ans=-1e9;
void dfs(int x,int fa){
	int son=0,g;
	vector<int> k;
	for(int i=0;i<v[x].size();i++){
		int y=v[x][i];
		if(y==fa)continue;
		dfs(y,x);++son;
		k.push_back(f[y]);
	}
	sort(k.begin(),k.end(),cmp);
	if(son>=3)      f[x]=k[0]+1;
	else if(son==2) f[x]=1;
	else            f[x]=0;

	if((x==1&&son>=4)||(x!=1&&son>=3))      g=k[0]+k[1]+1;
	else if((x==1&&son>=3)||(x!=1&&son>=2)) g=k[0]+1;
	else if((x==1&&son>=2)||(x!=1&&son>=1)) g=1;
	else                                    g=0;
	ans=max(ans,g);
	return;
}
void solve(){
	int n;
	cin>>n;
	ans=-1e9;
	for(int i=1;i<=n;i++)v[i].clear();//多组数据记得清空 
	for(int i=1,u,vt;i<n;i++){
		cin>>u>>vt;
		v[u].push_back(vt);
		v[vt].push_back(u);
	}
	dfs(1,-1);
	printf("%d\n",ans);
}
int main(){
	int T;
	scanf("%d",&T);
	while(T--){
		solve(); 
	}
	return 0;
}
```

---

### 题解 13：题解 [ABC447F] Centipede Graph

- 作者：odt03（UID 385165）
- 发布时间：2026-03-01 09:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zroj6owk

一道简单的树形 dp 题。

## 思路

由于题目让我们求在树的子图中最长的蜈蚣图的长度，所以容易想到要用树形 dp 解决。我们定义一个蜈蚣图的身体为其中间的链，腿为和中间链连接的两个点。对于一个身体上的点来说，腿与其有两种连接方式，一种是选取两个子节点作为腿，一种是选取一个子节点和父节点作为腿。设当前考虑的节点为 $u$，如果选择了 $fa_u$，那么蜈蚣的身体就不能再向 $fa_u$ 及其祖先转移。所以我们定义 $f_{u,0}$ 表示以 $u$ 为蜈蚣的身体上端点而且不选 $fa_u$ 最为腿的最大长度，而 $f_{u,1}$ 则是选 $fa_u$ 最为腿的最大长度。然而我们发现身体端点不一定所有身体节点的祖先，所以我们定义 $g_u$ 表示以 $u$ 为身体中点的最大长度。

下面我们考虑如何转移。

若 $v$ 是 $u$ 的儿子，我们定义最大的 $f_{v,0}$ 叫 $w_0$，次大的 $f_{v,0}$ 叫 $w_1$，其儿子个数为 $n_u$。那么有以下几种转移。
$$
f_{u,0}=\max(f_{u,0},w_0+1),n_u\geq3
$$

$$
f_{u,1}=\max(f_{u,1},w_0+1),n_u\geq2\land u\neq root
$$

当然，如果 $u$ 作为蜈蚣的身体下端点的话，则有如下转移：
$$
f_{u,0}=\max(f_{u,0},1),n_u\geq2
$$

$$
f_{u,1}=\max(f_{u,1},1),n_u\geq1\land u\neq root
$$

那么拼接两个蜈蚣的情况如下：
$$
g_u=\max(g_u,w_0+w_1+1),n_u\geq4 \lor (n_u\geq3\land u\neq root)
$$
最后的答案如下：
$$
ans=\max_{u=1}^n\left(\max(f_{u,0},f_{u,1},g_u)\right)
$$


时间复杂度 $O(n)$。

## 代码

```cpp
int n;
struct Node {
    int to, next;
} edge[400010];
int head[200010], tot;
void add(int u, int v) {
    edge[++tot].to = v;
    edge[tot].next = head[u], head[u] = tot;
}
int dp[200010][2], Ans;
void dfs(int u, int fa) {
    vector<int> v0;
    for (int i = head[u]; i; i = edge[i].next) {
        int v = edge[i].to;
        if (v == fa) continue;
        dfs(v, u);
        v0.push_back(dp[v][0]);
    }
    sort(v0.begin(), v0.end(), greater<int>());
    if (v0.size() >= 3) dp[u][0] = max(dp[u][0], v0[0] + 1);
    if (v0.size() >= 2 && u != 1) dp[u][1] = max(dp[u][1], v0[0] + 1);
    if (v0.size() >= 2) dp[u][0] = max(dp[u][0], 1);
    if (v0.size() >= 1 && u != 1) dp[u][1] = max(dp[u][1], 1);
    Ans = max({Ans, dp[u][0], dp[u][1]});
    if (v0.size() >= 4) Ans = max(Ans, v0[0] + v0[1] + 1);
    if (v0.size() >= 3 && u != 1) Ans = max(Ans, v0[0] + v0[1] + 1);
}
void init() {
    for (int i = 1; i <= n; i++) head[i] = 0;
    for (int i = 1; i <= tot; i++) edge[i].to = edge[i].next = 0;
    for (int i = 1; i <= n; i++) dp[i][0] = dp[i][1] = 0;
    Ans = 0;
}
void solve() {
    n = read();
    init();
    for (int i = 1; i < n; i++) {
        int u = read(), v = read();
        add(u, v), add(v, u);
    }
    dfs(1, -1);
    cout << Ans << endl;
}
```

---

### 题解 14：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：_the_sky（UID 1188467）
- 发布时间：2026-03-01 09:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fp1k4cxn

# F 题题解

### 题意：

给定蜈蚣图的定义，再给定一棵树，让你求长度最大的蜈蚣图。

### 思路：

一看是树上的问题，考虑树形 DP。

设 $f[u]$ 表示从 $u$ 向子树走，不用父亲边的最长的蜈蚣图，设 $g[u]$ 表示从 $u$ 向子树走，用父亲边的最长的蜈蚣图。则设 $u$ 的儿子边数量为 $num_u$，$u$ 的子集为 $son_u$，则：

$$
\begin{cases}
f[u]=\max_{v \in son_u}\{ f[v]+1\} & num_u \ge  3\\
f[u]=1 & num_u =  2\\
f[u]=0 & num_u \le  1
\end{cases}
$$

求 $g[u]$ 时分三种情况：

- $u$ 点为蜈蚣的身子，蜈蚣从中间拐了一个弯。
- 直接向下走，$u$ 点为蜈蚣的头。
- 走不了，长度为零。

$$
\begin{cases}g[u]=\max_{\{v_1,v_2\} \in son_u}\{ f[v_1]+f[v_2]+1\} & num_u \ge  3\\g[u]=\max_{v \in son_u}\{ f[v]+1\} & num_u =  2\\g[u]=0 & num_u \le  1
\end{cases}
$$

因为编号为 $1$ 的点没有父亲边，所以要区别对待：

$$
\begin{cases}g[1]=\max_{\{v_1,v_2\} \in son_1}\{ f[v_1]+f[v_2]+1\} & num_1 \ge  4\\g[1]=\max_{v \in son_1}\{ f[v]+1\} & num_1 =  3\\g[1]=0 & num_1 \le  2
\end{cases}
$$

最后答案就是所有 $g$ 和 $f$ 的最大值。

附代码：

```cpp
#include <bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define intt __int128
#define mod 998244353
using namespace std;
ll f[1000010],g[1000010],n,ans=0;
vector<int> edg[1000010];
void dfs2(int u,int fa)
{
	int len=edg[u].size();
	int son=0;
	vector<int> pppp;
	for(int i=0;i<len;i++)
	{
		int v=edg[u][i];
		if(v==fa) continue;
		++son;
		dfs2(v,u);
		pppp.push_back(f[v]);
	}
	sort(pppp.begin(),pppp.end());
	int lenn=pppp.size()-1;
	if(son>=3) f[u]=pppp[lenn]+1;
	else if(son==2) f[u]=1;
	else f[u]=0;
	if((u==1&&son>=4)||(u!=1&&son>=3))
	{
		g[u]=pppp[lenn]+pppp[lenn-1]+1;
	}else if((u==1&&son>=3)||(u!=1&&son>=2))
	{
		g[u]=pppp[lenn]+1;
	}else if((u==1&&son>=2)||(u!=1&&son>=1))
	{
		g[u]=1;
	}else g[u]=0;
	ans=max(ans,max(f[u],g[u]));
}
int main()
{
	int t;cin>>t;
	while(t--)
	{
		ans=-1e9;
		cin>>n;
		for(int i=1;i<=n-1;i++)
		{
			int u,v;scanf("%d%d",&u,&v);
			edg[u].push_back(v);
			edg[v].push_back(u);
		}
		dfs2(1,-1);
		cout<<ans<<endl;
		for(int i=1;i<=n;i++) edg[i].clear(),f[i]=g[i]=0;
	}
	return 0;
}
```

---

### 题解 15：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：CommandSR（UID 844860）
- 发布时间：2026-03-01 07:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u68kgow5

## Solution

一条蜈蚣存在一条中心链，考虑对着这个中心链 dp。

初始状态，如果儿子数量 $\ge 2$，$f_u=1$。

设 $f_i$ 为以 $i$ 为端点的最长蜈蚣。如果儿子个数 $\ge 3$，有转移 $f_u\leftarrow f_v+1$。

答案有以下几种情况：

- $f_u$。
- 一个点可以和一个儿子和父亲相连，如果度 $\ge 3$，可以是 $f_u+1$。
- 可以是两条链拼一起，选 $f_v$ 最大和次大的儿子，如果度 $\ge 4$，可以是最大值加上次大值加 $1$。

特判 $1\rightarrow 2\rightarrow 3$ 的情况。

## Code

```cpp
const int N = 2e5 + 5;
int n, ans, f[N];
vector<int> g[N];
void dfs(int u, int p) {
	f[u] = 1;
	int num = sz(g[u])-1;
	if (u == 1) ++num;
	int mx = 0, mx2 = 0;
	for (int v : g[u]) {
		if (v == p) continue;
		dfs(v, u);
		if (num >= 3) f[u] = max(f[u], f[v] + 1);
		if (f[v] >= mx) mx2 = mx, mx = f[v];
		else if (f[v] > mx2) mx2 = f[v];
	}
	if (sz(g[u]) >= 4) ckmax(ans, mx + mx2 + 1);
	if (sz(g[u]) >= 3) ckmax(ans, mx + 1);
	if (sz(g[u]) >= 2) ckmax(ans, 1);
	if (num == 2) f[u] = 1;
	if (num <= 1) f[u] = 0;
	ckmax(ans, f[u]);
}
void sol() {
	cin >> n;
	F(i, 1, n) g[i].clear();
	F(i, 1, n-1) {
		int u, v; cin >> u >> v;
		g[u].pb(v), g[v].pb(u);
	}
	ans = 0;
	dfs(1, 0);
	cout << ans << '\n';
}
```

---

### 题解 16：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：ZhangShao111（UID 2082156）
- 发布时间：2026-03-01 17:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/81p6gn6e

原文：[题解：AT_abc447_f](https://blog.csdn.net/ZhangShao0607/article/details/158511110)

# 题面

## [Centipede Graph](https://atcoder.jp/contests/abc447/tasks/abc447_f)

### 问题描述

给出一棵树 $T$，包含编号为 $1$ 到 $N$ 的 $N$ 个点。第 $i$ 条边连接点 $A_i$ 和点 $B_i$。

对于任意正整数 $k$，定义“长度为 $k$ 的蜈蚣图”为下列步骤构造出的含 $3k$ 个点的图：

- 准备一条 $k$ 个点的路径图。
- 对于路径上的每个点 $v$，增加两个只与 $v$ 连边的点。

例如，长度为 $4$ 的蜈蚣图如下图所示。

![](https://i-blog.csdnimg.cn/img_convert/cc6303e2e9c4c3d17e21e2e529359f3e.png)

求最大的 $x$，使长度为 $x$ 的蜈蚣图是 $T$ 的一个子图。

有 $Q$ 个测试点；依次解决它们。

### 约束条件

- $1 \le Q$
- $3 \le N \le 2 \times 10 ^ 5$
- $1 \le A _ i , B _ i \le N$
- 给出的图是一棵树。
- 所有测试点中的 $N$ 的总和不超过 $2 \times 10 ^ 5$。
- 所有输入值都是整数。

### 输入

标准输入格式如下：

$Q$
$\text{case} _ 1$
$\text{case} _ 2$
$\vdots$
$\text{case} _ Q$

每个测试点格式如下：

$N$
$A _ 1$ $B _ 1$
$A _ 2$ $B _ 2$
$\vdots$
$A _ {N - 1}$ $B _ {N - 1}$

### 输出

输出 $Q$ 行。

第 $i$ 行包含一个整数表示第 $i$ 个测试点的答案。

# 思路

不妨令树 $T$ 的根为 $1$。那么，树上蜈蚣主干的形状必为：

![](https://cdn.luogu.com.cn/upload/image_hosting/f8tz5lq9.png?x-oss-process=image/resize,m_lfit,h_1700,w_2250)

注意，红色部分是蜈蚣主干，并非蜈蚣整体。

蜈蚣主干必为从一点向其子节点与二代子节点延伸出两条路径（长度可以为 $0$），满足路径两段点度数不低于 $3$，两点之间的点的度数不低于 $4$。那么，对于每个节点，它可能作为蜈蚣的头（向其中一个子节点引出路径，当该点非叶）、蜈蚣的尾（向父节点引出路径，仅当该点非根）或蜈蚣的身体（向两个子节点引出路径）。

于是，不难想到 `dfs`。将根节点单独讨论，如果其子节点数不低于 $3$，则用最大子节点答案加一更新答案（向下延伸一条路径）；如果其子节点数不低于 $4$，则用最大的两个子节点答案之和加一更新答案（向下延伸两条路径）；子节点数大于 $2$ 时，`dfs` 返回值为最大子节点答案加一；子节点数等于 $2$ 时，返回值为 $1$；否则返回 $0$（继承子节点向父节点延伸路径）。

对于所有点，查询所有子节点的总时间复杂度应为 $O(n)$，寻找最大的两个子节点答案应为常数，若排序，则复杂度为 $O(n \log _ 2 (n))$。由于 $n \le 2 \times 10 ^ 5$，所以无影响。

# 代码

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=2e5+5;
vector<int> g[maxn];
int fa[maxn];
int n,ans;
void dfs(int x){
	for(auto i:g[x]){
		if(i==fa[x]) continue;
		fa[i]=x;
		dfs(i);
	}
}
int dfs2(int x){
	vector<int> q;
	for(auto i:g[x]){
		if(i==fa[x]) continue;
		q.push_back(-dfs2(i));
	}
	sort(q.begin(),q.end());
	if(x==1 && q.size()>2 || x>1 && q.size()>1) ans=max(ans,-q[0]+1);
	if(x==1 && q.size()>3 || x>1 && q.size()>2) ans=max(ans,-q[0]-q[1]+1);
	if(q.size()<2) return 0;
	if(q.size()==2) return 1;
	return -q[0]+1;
}
void solve(){
	ans=1;
	cin>>n;
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	dfs(1);
	ans=max(ans,dfs2(1));
	cout<<ans<<"\n";
	for(int i=1;i<=n;i++){
		g[i].clear();
	}
}
signed main(){
	ios::sync_with_stdio(0);
	ios_base::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int t;
	cin>>t;
	while(t--){
		solve();
	}
	return 0;
}
```

---

### 题解 17：题解：【ABC447】F - Centipede Graph

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-03-01 15:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lczowfiw

# 题解：【ABC447】F - Centipede Graph

题面：[【ABC447】F - Centipede Graph](https://atcoder.jp/contests/abc447/tasks/abc447_f)。

## 题目简述

给定一棵有 $N$ 个顶点的树 $T$。

对于正整数 $k$，定义**长度为 $k$ 的蜈蚣图**为：先准备一条 $k$ 个顶点的链；对于路径上的每个顶点，添加两个新顶点，且只与该路径上的这个顶点相连。

求树 $T$ 中包含的作为子图的蜈蚣图的最大长度 $x$。

有 $Q$ 个测试用例，分别解决。

### 数据范围

- $1 \leq Q$；

- $3 \leq N \leq 2 \times 10^5$；

- $1 \leq A_i, B_i \leq N$；

- 所有输入均为整数。

## 解题思路

很显然的一道树形 DP。

### 预处理

需要预处理父节点数组、一个 DFS 序的数组，以及当前节点向下更新的最大蜈蚣图长度。

### 树形 DP

自顶向下计算节点作为图路径中间点时的贡献，并更新答案。

更新时，分三种情况讨论：

1. $2$ 个邻接点，即整个图仅含 $3$ 个节点，对 $1$ 取最大值；

2. $3$ 个邻接点，即蜈蚣图的首尾两个节点，对 $1 + \text{maxx1}$ 取最大值；

3. $4$ 个节点，即蜈蚣图的中间节点，对 $1 + \text{maxx1} + \text{maxx2}$ 取最大值。

## 代码解析

### 预处理

```cpp line-numbers
void pre(int u, int f, vector<vector<int>>& g, vector<int>& fa, vector<int>& ord, vector<int>& len) { // 预处理 fa 和 DFS 序。
    fa[u] = f;
    ord.push_back(u);
    for (int v : g[u]) {
        if (v != f) {
            pre(v, u, g, fa, ord, len);
        }
    }
    return;
}

inline int solve(int n, vector<vector<int>>& g) { // 预处理向下长度数组：len
    vector<int> fa(n + 1, 0), len(n + 1, -int(1e9)), ord;
    pre(1, 0, g, fa, ord, len);
    for (int i = ord.size() - 1; i >= 0; i--) {
        int u = ord[i], bst = -int(1e9);
        for (int v : g[u]) {
            if (v != fa[u]) {
                if (len[v] != -int(1e9)) {
                    if (len[v] == 1 || (len[v] > 1 && g[v].size() >= 4)) {
                        bst = max(bst, len[v]);
                    }
                }
            }
        }
        int maxx = -int(1e9);
        if (g[u].size() >= 3) {
            maxx = max(maxx, 1);
            if (g[u].size() >= 4 && bst != -int(1e9)) {
                maxx = max(maxx, 1 + bst);
            }
        }
        len[u] = maxx;
    }
    int ans = 0;
    vector<int> res(n + 1, -int(1e9));
    dfs(1, 0, g, len, res, ans);
    return ans;
}
```

### 树形 DP

```cpp line-numbers
void dfs(int u, int f, vector<vector<int>>& g, vector<int>& len, vector<int>& res, int& ans) {
    vector<int> num;
    for (int v : g[u]) {
        if (v != f) {
            num.push_back(len[v]);
        }
    }
    if (f != 0) {
        num.push_back(res[u]);
    }
    int mx1 = -int(1e9), mx2 = -int(1e9);
    for (int x : num) {
        if (x > mx1) {
            mx2 = mx1, mx1 = x;
        } else if (x > mx2) {
            mx2 = x;
        }
    }
    if (g[u].size() >= 2) { // 注意这个特殊情况，我被卡了 3 次
        ans = max(ans, 1);
    }
    if (g[u].size() >= 3) {
        if (mx1 != -int(1e9)) {
            ans = max(ans, 1 + mx1);
            if (g[u].size() >= 4 && mx2 != -int(1e9)) {
                ans = max(ans, 1 + mx1 + mx2);
            }
        }
    }
    for (int v : g[u]) {
        if (v == f) {
            continue;
        }
        int bst;
        if (len[v] == mx1) {
            bst = mx2;
        } else {
            bst = mx1;
        }
        int maxx = -int(1e9);
        if (g[u].size() >= 3) {
            maxx = max(maxx, 1);
            if (g[u].size() >= 4 && bst != -int(1e9)) {
                maxx = max(maxx, 1 + bst);
            }
        }
        res[v] = maxx;
        dfs(v, u, g, len, res, ans);
    }
    return;
}
```

## 时间复杂度

遍历且仅遍历了 $3$ 次这颗树，因此整个代码的时间复杂度为 $O(N)$。

## 完整代码

:::success[Code]
```cpp line-numbers
// Date: 2026-02-28
// Writer: Jason_wzc
#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

void pre(int u, int f, vector<vector<int>>& g, vector<int>& fa, vector<int>& ord, vector<int>& len) {
    fa[u] = f;
    ord.push_back(u);
    for (int v : g[u]) {
        if (v != f) {
            pre(v, u, g, fa, ord, len);
        }
    }
    return;
}

void dfs(int u, int f, vector<vector<int>>& g, vector<int>& len, vector<int>& res, int& ans) {
    vector<int> num;
    for (int v : g[u]) {
        if (v != f) {
            num.push_back(len[v]);
        }
    }
    if (f != 0) {
        num.push_back(res[u]);
    }
    int mx1 = -int(1e9), mx2 = -int(1e9);
    for (int x : num) {
        if (x > mx1) {
            mx2 = mx1, mx1 = x;
        } else if (x > mx2) {
            mx2 = x;
        }
    }
    if (g[u].size() >= 2) {
        ans = max(ans, 1);
    }
    if (g[u].size() >= 3) {
        if (mx1 != -int(1e9)) {
            ans = max(ans, 1 + mx1);
            if (g[u].size() >= 4 && mx2 != -int(1e9)) {
                ans = max(ans, 1 + mx1 + mx2);
            }
        }
    }
    for (int v : g[u]) {
        if (v == f) {
            continue;
        }
        int bst;
        if (len[v] == mx1) {
            bst = mx2;
        } else {
            bst = mx1;
        }
        int maxx = -int(1e9);
        if (g[u].size() >= 3) {
            maxx = max(maxx, 1);
            if (g[u].size() >= 4 && bst != -int(1e9)) {
                maxx = max(maxx, 1 + bst);
            }
        }
        res[v] = maxx;
        dfs(v, u, g, len, res, ans);
    }
    return;
}

inline int solve(int n, vector<vector<int>>& g) {
    vector<int> fa(n + 1, 0), len(n + 1, -int(1e9)), ord;
    pre(1, 0, g, fa, ord, len);
    for (int i = ord.size() - 1; i >= 0; i--) {
        int u = ord[i], bst = -int(1e9);
        for (int v : g[u]) {
            if (v != fa[u]) {
                if (len[v] != -int(1e9)) {
                    if (len[v] == 1 || (len[v] > 1 && g[v].size() >= 4)) {
                        bst = max(bst, len[v]);
                    }
                }
            }
        }
        int maxx = -int(1e9);
        if (g[u].size() >= 3) {
            maxx = max(maxx, 1);
            if (g[u].size() >= 4 && bst != -int(1e9)) {
                maxx = max(maxx, 1 + bst);
            }
        }
        len[u] = maxx;
    }
    int ans = 0;
    vector<int> res(n + 1, -int(1e9));
    dfs(1, 0, g, len, res, ans);
    return ans;
}

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    int times;
    cin >> times;
    while (times--) {
        int n;
        cin >> n;
        vector<vector<int>> g(n + 1);
        for (int i = 1; i < n; i++) {
            int u, v;
            cin >> u >> v;
            g[u].push_back(v);
            g[v].push_back(u);
        }
        int ans = solve(n, g);
        cout << ans << endl;
    }
    return 0;
}
```
:::

## 参考资料

本题解在以下**一个方面**参考了资料：

1. “题目简述”部分，参考 Vjudge 由 LLM（gpt-4.1-mini）翻译的[题面](https://vjudge.net/problem/AtCoder-abc447_f#author=GPT_zh)。

## 附录

感谢你看到了这里，不过能不能留下一个点赞、收藏、评论和关注呢？非常感谢。

---

### 题解 18：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：_Frommyvalleyuphard_（UID 957205）
- 发布时间：2026-03-01 19:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z1st0b2w

先通过搜索把树变成 $1$ 为根节点的。

然后可以进行树形动态规划，对于一个节点，如果要产生蜈蚣，只需要在主选之外有至少 $2$ 个子节点，因此我们可以考虑所有他的子节点形成的最长蜈蚣链，设 $dp_{i,0}$ 表示以 $i$ 为头的最长蜈蚣链，$dp_{i,1}$ 表示以 $i$ 为根的最长蜈蚣。当一个节点有大于等于 $3$ 个子节点则这条蜈蚣链可以连续，选择最大的子蜈蚣链再加 $1$ 即可，当只有 $2$ 个子节点则这条蜈蚣链长度只能为 $1$。对于蜈蚣，由于他的父节点也能作为蜈蚣脚，所有如果有父节点也要算入，这样可作为脚的节点如果大于等于 $4$，即可选最大的 $2$ 个子节点作为的蜈蚣链构成，再加 $1$，如果等于 $3$ 就只能选 $1$ 个，如果等于 $2$，这个蜈蚣长度只能为 $1$ 了。

这样得到了代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int vf[300000],dp[300000][2];vector<int> r[300000],o[300000];
void dfs(int a){
	for(int j=0;j<o[a].size();j++){
		if(vf[o[a][j]]==0){
			vf[o[a][j]]=1;r[a].push_back(o[a][j]);dfs(o[a][j]);
		}
	}
}
void dit(int a){
	for(int j=0;j<r[a].size();j++){
		dit(r[a][j]);
	}
	if(r[a].size()>=2){
		if(r[a].size()==2){
			dp[a][0]=1;
		}else{
			for(int j=0;j<r[a].size();j++){
				dp[a][0]=max(dp[a][0],dp[r[a][j]][0]+1);
			}
		}
	}
	int msu=r[a].size();
	if(a!=0){
		msu++;
	}
  if(msu>=2){
		if(msu==2){
			dp[a][1]=1;
		}else if(msu==3){
			for(int j=0;j<r[a].size();j++){
				dp[a][1]=max(dp[a][1],dp[r[a][j]][0]+1);
			}
		}else{
			int b1=0,b2=0;
			for(int j=0;j<r[a].size();j++){
				if(dp[r[a][j]][0]>=b1){
					b2=b1;b1=dp[r[a][j]][0];
				}else if(dp[r[a][j]][0]>b2){
					b2=dp[r[a][j]][0];
				}
			}
			dp[a][1]=b1+b2+1;
		}
	}
}
int main(){
	int t,n,x,y,ans=0;cin>>t;
	for(int j=0;j<t;j++){
		cin>>n;
		for(int j=0;j<n-1;j++){
			cin>>x>>y;x--;y--;o[x].push_back(y);o[y].push_back(x);
		}
		vf[0]=1;dfs(0);dit(0);ans=0;
		for(int j=0;j<n;j++){
			ans=max(ans,dp[j][1]);
		}
		cout<<ans<<'\n';
		for(int j=0;j<n;j++){
			vf[j]=0;dp[j][0]=0;dp[j][1]=0;r[j].clear();o[j].clear();
		}
	}
}
```

---

### 题解 19：题解：AT_abc447_f [ABC447F] Centipede Graph

- 作者：cdlight（UID 230989）
- 发布时间：2026-03-01 17:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tjjqs0jz

## 闲话
可可爱爱树形 dp～  
今天模拟赛刚刚做到一道思路有相近之处（但是难得多 qwq）的题，于是就切了这一道。写题解以记之。

## 主要思路
蜈蚣的身体主链要么是一条**直链**（这个也算一种 corner case 吧），要么就是**两条链加一个拐点**。  
dfs 依次考虑每一个点作为**拐点**的情况。  
对于每一个点 $x$，记录 $d_x$ 表示从节点 $x$ 开始，最长能向下延伸“蜈蚣链”的长度。

考虑转移。若一个点具有至少三条边，那么它可以作为蜈蚣的端点，$d_x$ 值至少为１；如果它有至少四条边，那么可以作为蜈蚣身子，$d_x=\max{d_{\text{son}_x}}+1$。  
然后在每个点 $x$ 上合并答案，首先 $d_x$ 本身可以作为答案，然后如果有不少于四条边，那么可以用儿子 $y$ 中 $d_y$ 最大和次大的和再加一更新答案

## 易错点
本来以为这就结束了……  
然后我就 WA 了……  
发现一条长度为三的链就是一个大小为一的小小蜈蚣，特判这种情况，之后就过了。

## 代码
```cpp
#include<iostream>
#include<cstdio>
#include<cstring>
#include<cmath>
#include<algorithm>
#include<string>
#include<cstdlib>
#include<iomanip>
#include<queue>
#include<vector>
using namespace std;
typedef long long ll;
const int maxn=200010;
ll ans,n,T,d[maxn];
vector<int> v[maxn];
void dfs(int x,int fa){
	int sz=v[x].size();
	for(auto y:v[x]){
		if(y==fa)continue;
		dfs(y,x);
	}
	if(sz>=3){
		d[x]=1;
	}
	if(sz>=2){
		ans=max(ans,1ll);
	}
	if(fa)sz--;
	for(auto y:v[x]){
		if(y==fa)continue;
		if(sz-1>=2){
			d[x]=max(d[x],d[y]+1);
		}
		if(v[x].size()-1>=2){
			ans=max(ans,d[y]+1);
		}
	}ans=max(ans,d[x]);
	ll mx=0,sec=0;
	if(v[x].size()>=4){
		for(auto y:v[x]){
			if(y==fa)continue;
			if(d[y]>mx){
				sec=mx;
				mx=d[y];
			}
			else{
				sec=max(sec,d[y]);
			}
		}
		ans=max(ans,mx+sec+1);
	}
}
int main(){
	cin>>T;
	while(T--){
		cin>>n;ans=0;
		for(int i=1;i<=n;i++){
			v[i].clear();
			d[i]=0;
		}
		for(int i=1;i<n;i++){
			int x,y;cin>>x>>y;
			v[x].push_back(y);
			v[y].push_back(x); 
		}
		dfs(1,0);
		cout<<ans<<endl;
	}
	return 0; 
}
```

---

