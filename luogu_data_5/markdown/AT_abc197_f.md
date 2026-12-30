# AT_abc197_f [ABC197F] Construct a Palindrome

- 难度：提高+/省选−（difficulty=5）
- 标签：广度优先搜索 BFS
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc197_f

## 题目描述

有一个包含 $N$ 个顶点和 $M$ 条边的连通无向图（不一定是简单图）。  
第 $i$ 条边连接顶点 $A_i$ 和顶点 $B_i$，并且上面写有一个字母 $C_i$。  
你可以从顶点 $1$ 走到顶点 $N$，路径上可以多次经过同一条边或顶点。  
请任选一条这样的路径，将经过的边上的字母按顺序排列，得到一个字符串。  
请判断是否存在使得该字符串为回文串的路径。如果存在，求所有可能的回文串中最短的长度；如果不存在，输出 $-1$。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$  
> $A_1$ $B_1$ $C_1$  
> $A_2$ $B_2$ $C_2$  
> $A_3$ $B_3$ $C_3$  
> $\vdots$  
> $A_M$ $B_M$ $C_M$

## 输出格式

如果可以构造出回文串，输出所有可能回文串长度的最小值；否则输出 $-1$。

## 样例

### 样例输入 #1

```text
8 8
1 2 a
2 3 b
1 3 c
3 4 b
4 5 a
5 6 c
6 7 b
7 8 a
```

### 样例输出 #1

```text
10
```

### 样例输入 #2

```text
4 5
1 1 a
1 2 a
2 3 a
3 4 b
4 4 a
```

### 样例输出 #2

```text
5
```

### 样例输入 #3

```text
3 4
1 1 a
1 2 a
2 3 b
3 3 b
```

### 样例输出 #3

```text
-1
```

## 提示

## 限制条件

- $2 \leq N \leq 1000$
- $1 \leq M \leq 1000$
- $1 \leq A_i \leq N$
- $1 \leq B_i \leq N$
- $C_i$ 是小写英文字母
- 给定的图是连通的

## 样例解释 1

按边 $1, 2, 3, 1, 2, 4, 5, 6, 7, 8$ 的顺序经过，得到的字符串为 `abcabbacba`，这是一个回文串。无法构造更短的回文串，因此答案为 $10$。

## 样例解释 2

按边 $2, 3, 4, 5, 5$ 的顺序经过，可以得到字符串 `aabaa`，这是一个回文串。注意可以多次经过同一条边或顶点。

## 样例解释 3

无法构造出回文串。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_abc197_f [ABC197F] Construct a Palindrome

- 作者：xieqx0709（UID 1036190）
- 发布时间：2026-01-23 21:32
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/g8151gmi

不知道为什么题单里会有这个题……
### 题意
给你一个无向图，每条边上有一个字符，问你能不能从 $1$ 走到 $n$ 并且路上经过的字符构成一个回文串。可以就求最短路，不可以就输出 $-1$。
### 思路
简单双向 BFS 题。

两头一起搜，如果有字符相同的路就向前。

设现在的首尾搜过来的点分别为 $l$ 和 $r$，每头已经走了 $cnt$ 步。

如果 $l = r$，那么这组方案总步数（即回文串长度）为 $cnt \times 2$。

如果 $l $ 和 $r$ 相邻，那么这组方案总步数为 $cnt \times 2+1$，判断是否相邻可以用 `set`。

否则找字符相同的路继续向前走。

总时间复杂度为 $O(n^2 \log{n} + m^2)$，具体见代码。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define ull unsigned long long
#define endl "\n"
#define pb push_back
#define gc getchar
#define is isdigit
#define dou(___) cout<<fixed<<setprecision(___)
#define use_rng mt19937 rng(time(0))
using namespace std;
inline int rd(){int f=1,p=0;char c=gc();while(!is(c)&&c!=45)c=gc();
if(c==45)f=-1,c=gc();while(is(c))p=(p<<3)+(p<<1)+(c^48),c=gc();return f*p;}
const int inf=LLONG_MAX-1;

int n,m;
char c;
vector<pair<int,char>> e[1005];
set<int> s[1005];
queue<tuple<int,int,int>> q;
bool f[1005][1005];

signed main(){
    ios_base::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    n=rd(),m=rd();
    for(int i=1,u,v;i<=m;i++)
        u=rd(),v=rd(),c=gc(),e[u].pb({v,c}),e[v].pb({u,c}),s[u].insert(v),s[v].insert(u);
    q.push({0,1,n});
    while(!q.empty())
    {
        auto [cnt,l,r]=q.front();q.pop();
        if(l==r)cout<<cnt*2,exit(0);
        if(s[l].count(r))cout<<cnt*2+1,exit(0);
        for(auto [v1,c1]:e[l])
            for(auto [v2,c2]:e[r])
                if(!f[v1][v2]&&c1==c2)q.push({cnt+1,v1,v2}),f[v1][v2]=f[v2][v1]=1;
    }
    cout<<-1;
    return 0;
}
```

---

### 题解 2：AT_abc197_f 题解

- 作者：liyujia（UID 515487）
- 发布时间：2023-10-09 11:05
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/dueoc6b5

### 题意

给定一个 $n$ 个点 $m$ 条边的无向连通图，可能有重边，自环，每条边有一个小写字母 $c_i$。求满足以下条件的路径的最小长度：

* 起点为 $1$，终点为 $n$
* 把路径上所有经过的边的 $c_i$ 按顺序拼接，形成的字符串是回文的。

若不存在满足条件的路径，输出 `-1`。

### 解法

作为 F 真不难。

首先改写条件，回文就相当于第一个字符和最后一个相同，第二个和倒数第二个相同，依此类推。

单向处理不了，所以不难想到双向的搜索。

考虑以下过程：初始两个位置分别是 $1,n$，每次两个位置各选择一条连出的边，满足边上的字母相同，并向另一个端点移动，最终两个位置重合。

设这个相同的位置是 $s$，此时 $1\rightarrow s$ 的路径和 $n\rightarrow s$ 的路径所形成的字符串相同。将 $n\rightarrow s$ 反过来，再在前面接上 $1\rightarrow s$，最终会得到一条满足条件的路径。

于是把两个位置放进状态中，再进行广搜。

不过这只能处理长度为偶数的情况，对于长度为奇数时的情况，只需要找到两个位置之间恰好隔了一条边的情况，其它过程是相同的，在统计答案时再处理。一些实现细节可以看代码。

设点 $i$ 的度数是 $deg_i$，时间复杂度 $O(\sum_i\sum_j deg_i\times deg_j)=O(\sum_i deg_i\times \sum_jdeg_j)=O(m^2)$。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
int n, m, h[2005], ne[2005], d[1005][1005], e[2005], cnt;
char w[2005];
void add(int u, int v, char c){
	ne[++cnt] = h[u], e[cnt] = v, w[cnt] = c, h[u] = cnt;
}
void bfs(){
	memset(d, -1, sizeof d);
	queue <pair <int, int> > q;
	q.push({1, n}), d[1][n] = 0;
	while(!q.empty()){
		auto t = q.front();
		q.pop();
		int x = t.first, y = t.second;
//		cout << x << ' ' << y << endl;
		for(int i = h[x]; ~i; i = ne[i])
			for(int j = h[y]; ~j; j = ne[j])
				if(w[i] == w[j]){
					if(d[e[i]][e[j]] != -1) continue;
					d[e[i]][e[j]] = d[x][y] + 2, q.push({e[i], e[j]});
				}
	}
}
int main(){
	memset(h, -1, sizeof h);
    cin >> n >> m;
    char w;
    for(int i = 1, u, v; i <= m; i++)
    	cin >> u >> v >> w, add(u, v, w), add(v, u, w);
    bfs();
    int ans = 1e9;
    for(int i = 1; i <= n; i++)
    	if(d[i][i] != -1)
			ans = min(ans, d[i][i]);
	for(int i = 1; i <= n; i++)
		for(int j = h[i]; ~j; j = ne[j])
			if(d[i][e[j]] != -1)
				ans = min(ans, d[i][e[j]] + 1);
    cout << (ans == 1e9? -1: ans);
	return 0;
}
```

---

### 题解 3：题解：AT_abc197_f [ABC197F] Construct a Palindrome

- 作者：harmis_yz（UID 993404）
- 发布时间：2024-05-30 17:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qvlhbi29

## 分析

考虑暴力。

定义 $dis_{i,j}$ 表示从 $1$ 走到 $i$，从 $n$ 走到 $j$ 的最短路。对于两条边 $x \to x'$ 和 $y \to y'$，如果这两条边上边权相同，那很显然是可以同时走的。

所以把所有的这样的边重新建出来，跑一个最短路。答案分为两种情况：

1. 最短路是偶数。则答案的 $i=j$，即 $ans=\min\limits_{i=1}^{n} dis_{i,i}  \times 2$。

2. 最短路是奇数。则答案为：$ans=\min\limits_{i \ne j}^{} dis_{i,j} \times 2 +1$。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define re register
#define il inline
#define pii pair<int,int>
#define x first
#define y second
#define gc getchar()
#define rd read()
#define debug() puts("------------")

namespace yzqwq{
	il int read(){
		int x=0,f=1;char ch=gc;
		while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=gc;}
		while(ch>='0'&&ch<='9') x=(x<<1)+(x<<3)+(ch^48),ch=gc;
		return x*f;
	}
	il int qmi(int a,int b,int p){
		int ans=1;
		while(b){
			if(b&1) ans=ans*a%p;
			a=a*a%p,b>>=1;
		}
		return ans;
	}
	il auto max(auto a,auto b){return (a>b?a:b);}
	il auto min(auto a,auto b){return (a<b?a:b);}
	il int gcd(int a,int b){
		if(!b) return a;
		return gcd(b,a%b);
	}
	il int lcm(int a,int b){
		return a/gcd(a,b)*b;
	}
	il void exgcd(int a,int b,int &x,int &y){
		if(!b) return x=1,y=0,void(0);
		exgcd(b,a%b,x,y);
		int t=x;
		x=y,y=t-a/b*x;
		return ;
	}
	mt19937 rnd(time(0));
}
using namespace yzqwq;

const int N=2e6+10,M=1e3+10;
int n,m;
struct node{int y;char z;};
vector<node> e[N];
vector<pii> v[M][M];
int dis[M][M],vis[M][M];

il void dij(){
	memset(dis,0x3f,sizeof(dis)),
	memset(vis,0   ,sizeof(vis));
	priority_queue<pair<int,pii>,vector<pair<int,pii>>,greater<pair<int,pii>>> qu;
	qu.push({0,{1,n}}),dis[1][n]=0;
	while(!qu.empty()){
		int dist=qu.top().x,x=qu.top().y.x,y=qu.top().y.y;
		qu.pop();
		if(vis[x][y]) continue;
		vis[x][y]=1;
		for(auto i:v[x][y]){
			if(dis[i.x][i.y]>dist+1)
				dis[i.x][i.y]=dist+1,
				qu.push({dis[i.x][i.y],{i.x,i.y}});
		}
	}
	return ;
}

il void solve(){
	n=rd,m=rd;
	for(re int i=1;i<=m;++i){
		int x=rd,y=rd;char s;cin>>s;
		e[x].push_back({y,s}),
		e[y].push_back({x,s});
	}
	for(re int i=1;i<=n;++i)
	for(re int j=1;j<=n;++j){
		if(i==j) continue;
		for(auto x:e[i])
		for(auto y:e[j])
			if(x.z==y.z) v[i][j].push_back({x.y,y.y}); 
	}
	dij();int Min=1e18;
	for(re int i=1;i<=n;++i) Min=min(Min,dis[i][i]*2);
	for(re int i=1;i<=n;++i)
	for(re int j=1;j<=n;++j)
	for(auto k:v[i][j]){
		if(k.x==j&&k.y==i) Min=min(Min,dis[i][j]*2+1);
	}
	printf("%lld\n",Min>1e9?-1:Min);
	return ;
}

signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	int t=1;while(t--)
	solve();
	return 0;
}

```

---

### 题解 4：题解：AT_abc197_f [ABC197F] Construct a Palindrome

- 作者：Modulus998244353（UID 684966）
- 发布时间：2026-02-22 00:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x8ie75md

**解题思路**

---

我们考虑回文的性质。不难发现，回文代表前一半等于后一半，然后中间要么没字符，要么有一个字符，取决于字符串的奇偶性。这样我们就可以 dfs 了，我们令 $dfs(i, j)$ 代表我们现在从 $1$ 走到 $i$，$n$ 走到 $j$ 了，同时 $1$ 走到 $i$ 的路径字符串等于 $n$ 走到 $j$ 的。这样我们只要判断如果现在 $i = j$，那代表他们走到一起了，也就是这是个合法的回文字符串，或者，$i$ 和 $j$ 之间有边了，那也代表合法，也就是左边和右边相等，配上一个中间字符。然后转移的时候，只要枚举 $i$ 的所有相邻节点和 $j$ 的所有相邻节点，然后判断对应的路代表的字符是否相等，就可以了。具体看代码。

**代码**

---

```c++
#include <bits/stdc++.h>
using namespace std;
#define pb push_back
#define pf push_front
#define m_p make_pair
#define str string
#define lowbit(x) (x & (-x))
#define fi first
#define se second
#define all(x) (x).begin(), (x).end()
#define siz(x) (int)x.size()
typedef long long i64;
typedef unsigned long long ui64;
typedef pair<int, int> pi;
typedef pair<int, char> pc;
//typedef __int128 it;
const int Maxn = 1000 + 10;
const int inf = 0x3f;
const int INF = 998244353;
const int mod = 988244353;
template<class T>
inline T add(T a, T b) { return ((a + b) > mod ? (a + b) - mod : (a + b)); }
template<class T>
inline T sub(T a, T b) { return (a > b ? a - b : (a - b + mod)); }
template<class T>
inline T mul(T a, T b) { return (T)(a * b % mod); }
vector <pc> e[Maxn];
int E[Maxn][Maxn];
int dis[Maxn][Maxn];
int ans = INF;
inline void dfs(int p1, int p2, int stp) {
    if ((2 * stp) >= ans) return ;
    // cout << p1 << ' ' << p2 << ' ' << stp << "\n";
    if (p1 == p2) {
        ans = min(ans, stp * 2);
        return ;
    }
    if (E[p1][p2]) {
        ans = min(ans, stp * 2 + 1);
        return ;
    }
    for (auto [v, c] : e[p1]) {
        for (auto [v1, c1] : e[p2]) {
            if (c == c1 && dis[v][v1] > (stp + 1)) dis[v][v1] = stp + 1, dfs(v, v1, stp + 1);
        }
    }
}
int main()
{
    int n, m;
    cin >> n >> m;
    for (int i = 1; i <= m; i++) {
        int u, v; char c;
        cin >> u >> v >> c;
        if (u == v) e[u].pb({v, c});
        else e[u].pb({v, c}), e[v].pb({u, c});
        E[u][v] = 1; E[v][u] = 1;
    }
    memset(dis, inf, sizeof(dis));
    dfs(1, n, 0);
    ans = (ans == INF ? -1 : ans);
    cout << ans << "\n";
    return 0;
}
```

---

### 题解 5：题解：AT_abc197_f [ABC197F] Construct a Palindrome

- 作者：xiao7_Mr_10_（UID 961149）
- 发布时间：2025-10-17 10:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1k2lahmh

这个题为什么会是蓝。

枚举回文中心，设状态 $(x,y)$ 表示 $x$ 到 $y$ 的路径，考虑到回文串长度奇偶性问题，每次从 $(i,i)$ 和原图上的一条边 $(u,v)$ 开始扩展。

采用 bfs，每次扩展的时候枚举两个点的所有出边更新答案，仔细分析发现每个状态被访问一次，并且每条边最多和 $m$ 条边做扩展，均摊下来是 $O(n^2+m^2)$ 的。

---

### 题解 6：题解：AT_abc197_f [ABC197F] Construct a Palindrome

- 作者：Mason123456（UID 883803）
- 发布时间：2024-05-25 16:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e8t2qnbm

# ABC197F

### 前言

update 24/5/28：添加前言部分，修改 `bfs` 部分代码定义问题，增加 `vis` 数组的定义及作用。

### 分析

从头开始分析一遍。

回文串要满足头对头，尾对尾的特性，并且题目要求以 $1$ 开始，$n$ 节点结尾。加上要求最短路，我们就可以使用**广搜**进行处理。

### 思路

广搜是从 $1$ 节点和 $n$ 节点开始搜索，如果发现以 $a$ 与 $b$ 为出发节点的两条边 $l_1,l_2$ 颜色相同时，就继续搜索。于是 `bfs` 程序就是这样的：

```cpp
const int N = 1e3 + 5;
struct O {
	int u;// 节点编号 
	char r;// 节点颜色 
};
vector<O> g[N];// vector存图
struct node {
	int front;// 从1出发的搜索路线 
	int end;// 从n出发的搜索路线 
	int stp;// 搜索步数 
};
int n, m;// 如题

bool cg[N][N];// 邻接表存图
bool vis[N][N];// rtj

void bfs() {
	queue<node> q;
	q.push({1, n, 0});
	while(!q.empty()) {
		node t = q.front();
		q.pop();
		int s = t.stp + 1;
		for(auto x : g[t.front]) {
			for(auto y : g[t.end]) {
				if(x.r == y.r && !vis[x.u][y.u]) { // 是同一个颜色
					vis[x.u][y.u] = 1;
					q.push(node {x.u, y.u, s});
				}
			}
		}
	}
}
```

其中，`node` 数据结构的定义比较讲究。懂的人知道是双端广搜，不懂的人~~像我一样~~就当是普通的广搜就好了。`front` 表示从 $1$ 开始搜索的路线 $l_1$ 的末端点（通俗的讲就是搜到哪了），`end` 表示从 $n$ 开始搜索的路线 $l_2$ 的末端点。`stp` 表示从两端开始搜的步数。

关于 `vis` 数组的设定，我们发现当左端搜索路线和右端搜索路线已经重复时，肯定已经处理过了，所以要保证搜索路线最短（因为是 `bfs`），就不用再重复搜索。

里面的 `vis[x][y]` 数组表示点 $x$ 和点 $y$ 有没有同时作为结尾搜索过。所以，对于搜索，一共有 $n^2$ 个点。

再来考虑答案。看这个图：

![](https://p.sda1.dev/17/4aec2497a218278bda7105549d7ea3ce/graph1.png)

其中，$n=8$。

很显然，对于左边，当从 $1$ 和 $n$ 开始搜索搜到同一个点时，它肯定是一个答案。对于右边，我们发现当步数为奇时，`front` 与 `end` 连通也是一种情况。

所以就有了答案判断：

```cpp
if(t.front == t.end)	ans = min(ans, t.stp * 2);
if(cg[t.front][t.end])	ans = min(ans, t.stp * 2 + 1);
```

`cg[x][y]` 是邻接表存图法。

### 时间复杂度

对于思路，肯定不难想，也最多只有绿的难度。真正的时间复杂度证明才让题目成了蓝题。

设 $\text{deg}(x)$ 表示 $x$ 的**出边**， 时间复杂度暂设 $ans$。

$$
\therefore ans= \sum_{1 \le a \le n} \sum_{1 \le b \le n} \text{deg}(a) \times \text{deg}(b)
$$

$$
ans = \text{deg}(1)\times \text{deg}(1) + \text{deg}(1) \times\text{deg}(2)+\dots
$$

$$
= \text{deg}(2)\times \text{deg}(1) + \text{deg}(2)\times\text{deg}(2) \dots
$$

$$
\dots
$$

$$
\therefore ans = \text{deg}(1) \times(\text{deg}(1) + \text{deg}(2) + \dots) + \text{deg}(2) \times(\text{deg}(1) + \text{deg}(2) + \dots) + \dots
$$

$$
\therefore ans = \sum_{1 \le a \le n} \text{deg}(a) \times \sum_{1 \le b \le n}\text{deg}(b) = m^2
$$

所以，这题的时间复杂度就是 $O(m^2)$ 了。

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1e3 + 5;
struct O {
	int u;// 节点
	char r;// 颜色
};
struct node {
	int front;// rtj
	int end;
	int stp;
};

int n, m;
vector<O> g[N];// vector存图
bool cg[N][N];// 邻接表
bool vis[N][N];
int ans = INT_MAX;

void bfs() {
	queue<node> q;
	q.push({1, n, 0});
	while(!q.empty()) {
		node t = q.front();
		q.pop();
		if(t.front == t.end)	ans = min(ans, t.stp * 2);
		if(cg[t.front][t.end])	ans = min(ans, t.stp * 2 + 1);
		int s = t.stp + 1;
		for(auto x : g[t.front]) {
			for(auto y : g[t.end]) {
				if(x.r == y.r && !vis[x.u][y.u]) { // 是同一个颜色
					vis[x.u][y.u] = 1;
					q.push(node {x.u, y.u, s});
				}
			}
		}
	}
}

int main() {
	cin>>n>>m;
	for(int i = 1; i <= m; i++) {
		int x, y;
		char r;
		cin>>x>>y>>r;
		g[x].push_back({y,r});
		g[y].push_back({x,r});
		cg[x][y] = cg[y][x] = 1;
	}
	bfs();
	if(ans == INT_MAX)	cout<<-1;
	else cout<<ans<<"\n";
	return 0;
}
```

关于 `c++` 的 `auto` 语法，可以自行百度一下。

---

### 题解 7：AT_abc197_f [ABC197F] Construct a Palindrome 题解

- 作者：qzhwlzy（UID 294382）
- 发布时间：2023-11-08 19:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/loq5b3j3

### 题目大意

给定一张 $n$ 个点 $m$ 条边的无向图，边有一个字母作为边权。求从 $1$ 到 $n$ 的最短路径长度，使得路径上的字母连起来是一个回文串。无解输出 `-1`。

### 思路

回文串即首尾字母相同、第二个和倒数第二个字母相同……于是，我们可以采用双向广搜，即从 $1$ 和 $n$ 同时开始搜，若有两条边边权一样就一起跳，用 $f_{i,j}$ 表示 $1\rightarrow i$，$n\rightarrow j$ 的最小路径长度，然后爆搜转移即可。

### 代码

```cpp
#include<iostream>
#include<cstdio>
#include<queue>
#define maxn 1005
#define pii pair<int,int>
#define m_p make_pair
#define a_f first
#define a_s second
using namespace std;
int n,m,u,v; char ch; struct edge{int to,nex; char ch;}a[maxn*2]; int head[maxn],cnt=0;
void add(int from,int to,char ch){a[++cnt]=(edge){to,head[from],ch}; head[from]=cnt;}
int f[maxn][maxn]; queue<pii> q;
void bfs(){
	for(int i=1;i<=n;i++) for(int j=1;j<=n;j++) f[i][j]=1e9; f[1][n]=0; q.push(m_p(1,n)); while(!q.empty()){
		pii top=q.front(); q.pop();
		for(int i=head[top.a_f];i;i=a[i].nex) for(int j=head[top.a_s];j;j=a[j].nex)
			if(a[i].ch==a[j].ch&&f[a[i].to][a[j].to]==1e9)
				{f[a[i].to][a[j].to]=f[top.a_f][top.a_s]+2; if(a[i].to!=a[j].to) q.push(m_p(a[i].to,a[j].to));}
	}
}
int main(){
	scanf("%d%d",&n,&m); for(int i=1;i<=m;i++) scanf("%d%d %c",&u,&v,&ch),add(u,v,ch),add(v,u,ch);
	bfs(); int ans=1e9; for(int i=1;i<=n;i++) ans=min(ans,f[i][i]); // 长度为偶数
	for(int i=1;i<=n;i++) for(int j=head[i];j;j=a[j].nex) ans=min(ans,f[i][a[j].to]+1); // 长度为奇数
	printf("%d",ans==1e9?-1:ans); return 0;
}
```

---

