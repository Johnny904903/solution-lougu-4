# AT_abc478_e [ABC478E] lt and le

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 拓扑排序, Tarjan, 差分约束
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc478_e

## 题目描述

判断是否存在一个长度为 $N$ 的整数序列 $A=\{A_1,A_2,A_3, \cdots ,A_n\}(1 \le A_i \le n)$，使其满足 $Q$ 个条件:

每个条件由三元组 $(t_i,u_i,v_i)$ 给出，定义如下：

如果 $t_i = 0$，则$A_{u_i} \le A_{v_i}$。

如果 $t_i = 1$，则$A_{u_i} < A_{v_i}$。

如果存在，则找出一个这样的序列。如果存在多个序列满足所有条件，你可以输出其中任意一个。

## 输入格式

格式如下：

> $
> \begin{aligned}
> &N \ Q\\
> &t_1 \ \ u_1 \ \ v_1\\
> &t_2 \ \ u_2 \ \ v_2\\
> &\vdots\\
> &t_Q \ \ u_Q \ \ v_Q
> \end{aligned}
> $

## 输出格式

如果存在满足条件的整数序列，输出 `Yes`。

否则输出 `No`。

如果第一行输出 `Yes`，第二行输出一个满足条件的 $A$ 序列，其元素用空格分隔。

## 样例

### 样例输入 #1

```text
7 8
0 1 4
0 2 6
0 3 2
1 3 5
0 4 1
0 4 3
1 5 7
0 6 7
```

### 样例输出 #1

```text
Yes
1 4 2 1 3 5 6
```

### 样例输入 #2

```text
1 1
1 1 1
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
15 20
0 9 8
1 6 1
0 6 8
0 11 1
0 4 2
1 11 12
0 4 14
1 10 1
0 12 12
1 7 12
1 13 1
1 5 9
1 10 14
1 14 1
1 8 12
0 10 12
1 4 15
1 3 9
0 5 14
0 10 2
```

### 样例输出 #3

```text
Yes
15 14 10 7 6 5 4 12 11 3 2 13 1 9 8
```

## 提示

### 样例解释 1

设 $A=(1,4,2,1,3,5,6)$；这是一个长度为 $7$ 的整数序列，包含从 $1$ 到 $7$ 的整数，包括两端。

例如，第一条条件 $A_1 \le A_4$ 成立，因为 $1 \le 1 $。其他七条条件也都成立，所以输出对应 $ A=(1,4,2,1,3,5,6) $ 被认为是正确的。

此外，$ A=(1,1,1,1,2,2,3) $、$ A=(3,5,4,3,6,7,7) $ 等也满足这些条件，所以输出这些也是正确的。

### 样例解释 2

不存在满足 $A_1 < A_1$ 的整数序列 $A$。

### 约束条件

- $1 \le N \le 2 \times 10^5 $
- $1 \le Q \le 2 \times 10^5 $
- $t_i \in \lbrace 0,1 \rbrace(1 \le i \le Q)$
- $1 \le u_i \le N(1 \le i \le Q)$
- $1 \le v_i \le N(1 \le i \le Q)$
- 所有输入值都是整数。

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc478_e [ABC478E] lt and le

- 作者：manboo（UID 1276888）
- 发布时间：2026-10-04 16:01
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/7g8gjroe

贪心地，对于 $A_u \le A_v$，令 $A_u = A_v$ 是最优解；对于 $A_u + 1 \le A_v$，令 $A_u + 1 = A_v$ 是最优解。

显然要建有向图，$u, v$ 建边 $u \rightarrow v$，边权 $w = 0/1$，分别表示 $A_u \le A_v$ 和 $A_u + 1 \le A_v$，即 $A_u + w \le A_v$。

那么，对于点 $v$，若有 $k$ 个点 $u_1, u_2, \dots, u_k$ 连向它，边权分别为 $w_1, w_2, \dots, w_k$，则需满足：$A_{u_i} + w_i \le A_v$，即 $\max(A_{u_i} + w_i) \le A_v$。则最优解为 $A_v = \max(A_{u_i} + w_i)$。

容易想到有向图缩点，一个强连通分量必须满足其内部不存在边权为 $1$ 的边，否则无解（这会导致自己大于自己）。

缩点判完误解后，剩下有向无环图，按照如上所述规则（$A_v = \max(A_{u_i} + w_i)$）跑拓扑序求答案即可。注意入度为零的点的 $A = 1$。这里不用考虑上界 $A_u \le q$，因为链长不会超过 $q$。

```cpp
const int N = 200005;
int n, q;
struct SON{
	int ver, val, nxt;
}o[N];
int tot, head[N];
inline void add_edge(int u, int v, int w){
	o[++tot] = SON{v, w, head[u]};
	head[u] = tot;
}
int DFN, dfn[N], low[N];
int top, st[N];
bool inst[N];
int cnt, c[N];
inline void tarjan(int u, int val){
	dfn[u] = low[u] = ++DFN;
	inst[st[++top] = u] = true;
	for(int i = head[u]; i; i = o[i].nxt){
		int v = o[i].ver, w = o[i].val;
		if(!dfn[v]){
			tarjan(v, w);
			low[u] = min(low[u], low[v]);
		}
		else if(inst[v]) low[u] = min(low[u], dfn[v]);
	}
	if(dfn[u] == low[u]){
		cnt++; int w = 0;
		do{
			inst[w = st[top--]] = false;
			c[w] = cnt;
		}while(w != u);
	}
}
struct SC{
	int vc, wc, nc;
}oc[N * 4];
int tc, hc[N];
int deg[N];
inline void add_edge_c(int u, int v, int w){
	oc[++tc] = SC{v, w, hc[u]};
	hc[u] = tc, ++deg[v];
}
int ans[N];
inline void top_sort(){
	queue<int> q;
	for(int i = 1; i <= cnt; i++) if(!deg[i]) ans[i] = 1, q.push(i);
	while(!q.empty()){
		int u = q.front(); q.pop();
		for(int i = hc[u]; i; i = oc[i].nc){
			int v = oc[i].vc, w = oc[i].wc;
			ans[v] = max(ans[v], ans[u] + w);
			if(!--deg[v]) q.push(v);
		}
	}
}
signed main(){
	n = read(), q = read();
	for(int i = 1; i <= q; i++){
		int w = read(), u = read(), v = read();
		add_edge(u, v, w);
	}
	for(int i = 1; i <= n; i++) if(!dfn[i]) tarjan(i, 0);
	for(int u = 1; u <= n; u++){
		for(int i = head[u]; i; i = o[i].nxt){
			int v = o[i].ver, w = o[i].val;
			if(c[u] != c[v]) add_edge_c(c[u], c[v], w);
			else if(w == 1) puts("No"), exit(0);
		}
	}
	top_sort();
	puts("Yes");
	for(int i = 1; i <= n; i++) print(ans[c[i]]), putchar(' ');
	return 0;
}
```

---

### 题解 2：题解：AT_abc478_e [ABC478E] lt and le

- 作者：stars_rain（UID 1180620）
- 发布时间：2026-10-04 13:25
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hx3g1af3

### 题目大意
给定  $ n $  个点、 $ q $  组关系，构造序列  $ A $  满足以下关系。

输入包含  $ t_i, u_i, v_i $ 。

- 若  $ t_i = 0 $ ，则  $ A_{u_i} \le A_{v_i} $ ；
- 若  $ t_i = 1 $ ，则  $ A_{u_i} < A_{v_i} $ 。

如果存在满足条件的序列，输出 `Yes` 并输出该序列；否则输出 `No`。

### 思路
刚看此题，第一反应是拓扑排序，因为无论 $t$ 的操作，都是 $A_{u_i}$ 小于或者小于等于 $A_{v_i}$ ，那么 $A_{v_i}$ 一定是更新 $A_{u_i}$ 后再更新，存在一个顺序更新的性质。

由于拓扑排序要求图是有向无环图，而本题的约束关系可能形成环，因此需要判断是否存在环。

如果出现环，可以分为两种情况：

1. 环中存在严格小于关系。
2. 环中不存在严格小于关系。

第一种情况，环中会出现  $ A_i < A_i $ ，显然无解。

第二种情况，环上的所有点可以全部取等，因此可以将这些点缩成一个点。

于是，先将  $ t_i = 0 $  的边进行 Tarjan 缩点。如果缩点后仍存在环，则说明环中一定包含严格小于关系，此时无解；否则在缩点后的图上做拓扑排序，并依次确定每个点的值。

时间复杂度： $O(n + q)$ 。

:::::info[代码]{close}

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 2e5+5;
int n,qt,rd[N],scc,bl[N],low[N],dfn[N],top,flag = 1,v[N],vis[N];
struct edge{
    int to,f;
};
vector<edge> g[N],t[N];
stack<int> s;
queue<int> q;
void topsort(){
    for(int i=1;i<=n;i++){
        if(rd[i] == 0){
            q.push(i);
            v[i] = 1;
        }
    }
    while(!q.empty()){
        int x = q.front();
        q.pop();
        for(int i=0;i<t[x].size();i++){
            int y = t[x][i].to;
            int opt = t[x][i].f;
            if(opt == 1) v[y] = max(v[y],v[x]+1);
            else v[y] = max(v[y],v[x]);
            rd[y]--;
            if(rd[y] == 0) q.push(y);
        }
    }
}
void tarjan(int x){
    vis[x] = 1;
    s.push(x);
    dfn[x] = low[x] = ++top;
    for(int i=0;i<g[x].size();i++){
        int y = g[x][i].to;
        int opt = g[x][i].f;
        if(opt == 0){
            // cout<<x<<" "<<y<<endl;
            if(dfn[y] == 0){
                tarjan(y);
                low[x] = min(low[x],low[y]);
            }else if(vis[y]) low[x] = min(low[x],dfn[y]);
        }
    }
    if(low[x] == dfn[x]){
        int y;
        scc++;
        do{
            y = s.top();
            s.pop();
            vis[y] = 0;
            bl[y] = scc;
        }while(!s.empty() && y != x);
    }
}
int main(){
    cin>>n>>qt;
    while(qt--){
        int x,y,opt;
        cin>>opt>>x>>y;
        g[x].push_back({y,opt});
    }
    for(int i=1;i<=n;i++){//缩点
        if(dfn[i] == 0){
            tarjan(i);
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=0;j<g[i].size();j++){
            int x = bl[i], y = bl[g[i][j].to];
            int opt = g[i][j].f;
            if(!(x == y && opt == 0)){
                t[x].push_back({y,opt});
                rd[y]++;
            }
        }
    }
    topsort();
    for(int i=1;i<=n;i++){ // 如果有入度，存在环
        if(rd[i] != 0) flag = 0;
    }
    if(flag){
        cout<<"Yes\n";
        for(int i=1;i<=n;i++) cout<<v[bl[i]]<<" ";
    }else{
        cout<<"No\n";
    }
    return 0;
}
```
:::::

---

### 题解 3：ABC478E 差分约束+Tarjan+拓扑排序

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-10-03 23:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j1wvloqv

## 背景
D 题特判时用 `continue` 提前退出，导致需要动态维护的值没有更新，惨遭 WA，被硬控 1h，成功没有看 E。

本题解适合想要保留部分独立思考的选手。

这是我的折叠框写法 V4。

## 正文
::::info[Question 1]
这个题可以转化为什么模型？
::::
::::warning[Hint 1 转换]
很容易联想到[差分约束](https://www.luogu.com.cn/problem/P5960)这个题。
::::
::::success[Solution 1]
我们把它转换为图论：对于每个条件，从 $u$ 向 $v$ 连一条权值为 $t$ 的边。
::::
::::info[Question 2]
直接把它转换成差分约束后，判断负环需要 SPFA。~~但是它死了~~，时间复杂度不允许，所以不能用它。

那该怎么解决呢？
::::
::::warning[Hint 2 观察]
我们发现这个题跟原题相比，差别只有两个：
- ~~数据范围变大了。~~
- $t$ 只会出现 $0$ 或 $1$。

$0$ 或 $1$ 这个特点有什么特殊之处吗？如果我们先判断是否存在可行方案，该怎么做呢？

试着把它转成差分约束的形式？
::::
::::success[Solution 2]
发现此题差分约束可以写成这个形式：$ans_{v}-ans_{u}\ge 0/1$。

转换为最长路模型：$ans_{v}\ge ans_{u}+0/1$。

如果存在某个点 $x$，它能通过一条权值为 $1$ 的边回到自己（即存在一个包含权值为 $1$ 的边的有向环），那么就会出现 $ans_x \ge ans_x + 1$，也就是 $x > x$ 的矛盾，因此这个图无法被构造出来。

反过来，如果一个有向环上全是权值为 $0$ 的边，那么环上所有点的答案可以取相同值，不会出现“刷步数上升”的情况，因此可以构造。

所以问题直接变成：能否找到一条权值为 $1$ 的边，使它在一个有向环内。如果没有，那么每个极大有向环上的点权处处相等。
::::
::::info[Question 3]
怎么判断是否存在包含权值为 $1$ 的边的有向环？有向环和什么东西是等价的？最后怎么构造答案呢？
::::
::::warning[Hint 3 分析]
我们发现一个[强连通分量](https://www.luogu.com.cn/problem/P3387)就是一个极大有向环。
::::
::::success[Solution 3]
把原图进行缩点，先特判是否有权值为 $1$ 的边在一个强连通分量内。如果没有，就对缩点完的图做拓扑排序。
::::
## 实现
::::warning[实现细节]
由于题目要求构造出来所有点权值只要在 $1$ 和 $n$ 之间就行，所以就算把所有跨越强连通分量的边权值都当做 $1$ 也没有关系。拓扑排序中要把新点用 `ans[it]=max(ans[it],ans[x]+1);` 更新，每次用子节点松弛。
::::
::::success[AC Code]
```cpp
#include<iostream>
#include<vector>
#include<stack>
#include<queue>
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
using namespace std;
vector<int>mp[200005];
int tot=0;
int dfn[200005];
int low[200005];
bool ins[200005];
stack<int>stk;
int scc[200005];
int scctot=0;
vector<int>nmp[200005];
void tarjan(int x){
	dfn[x]=low[x]=++tot;
	stk.push(x);
	ins[x]=1;
	for(int it:mp[x]){
		if(!dfn[it]){
			tarjan(it);
			low[x]=min(low[x],low[it]);
		}else if(ins[it]){
			low[x]=min(low[x],dfn[it]);
		}
	}
	if(low[x]==dfn[x]){
		int v;
		++scctot;
		do{
			v=stk.top();
			scc[v]=scctot;
			ins[v]=0;
			stk.pop();
		}while(v!=x);
	}
	return;
}
struct Ln{
	int t;
	int u;
	int v;
}sct[200005];
int idg[200005];
int ans[200005];
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n,_;
	cin>>n>>_;
	F(i,1,_){
		cin>>sct[i].t>>sct[i].u>>sct[i].v;
		mp[sct[i].u].push_back(sct[i].v);
	}
	F(i,1,n){
		if(!dfn[i]){
			tarjan(i);
		}
	}
	/*F(i,1,n){
		cout<<scc[i]<<'\n';
	}*/
	F(i,1,_){
		if(scc[sct[i].u]==scc[sct[i].v]){
			if(sct[i].t){
				cout<<"No\n";
				return 0;
			}
		}else{
			nmp[scc[sct[i].u]].push_back(scc[sct[i].v]);
			++idg[scc[sct[i].v]];
		}
	}
	queue<int>q;
	F(i,1,scctot){
		if(!idg[i]){
			q.push(i);
			ans[i]=1;
		}
	}
	while(!q.empty()){
		int x=q.front();
		q.pop();
		for(int it:nmp[x]){
			--idg[it];
			ans[it]=max(ans[it],ans[x]+1);
			if(idg[it]==0){
				q.push(it);
			}
		}
	}
	cout<<"Yes\n";
	F(i,1,n){
		cout<<ans[scc[i]]<<' ';
	}
	return 0;
}

```
[AC Code](https://atcoder.jp/contests/abc478/submissions/79752524)。
::::
## 附记
预估难度：上位绿。

AI：本文用 DeepSleep 进行语言润色。

---

### 题解 4：题解：AT_abc478_e [ABC478E] lt and le

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-10-04 09:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/89uucbyu

[$\mathcal{Link}$](https://atcoder.jp/contests/abc478/tasks/abc478_e)

第三次场切 F。

## 思路

本题是[这题](https://www.luogu.com.cn/problem/P10935)弱化版。

::::info[差分约束]

[$\mathcal{Link}$](https://www.luogu.com.cn/problem/P5960)

注意到，我们将不等式整理，得

$$
x_{c_i}\le x_{c'_i}+y_i
$$

这满足最短路跑完之后的

$$
dis_v\le dis_u+w
$$

因此，我们连一条从 $c'_i$ 到 $c_i$ ，权值为 $y_i$ 的有向边。如果原图有负环，不等式组无解。否则 $dis$ 数组就是一组解。

::::

回到这题。

- 对于 $A_{u_i}\le A_{v_i}$，变为 $A_{v_i}\ge A_{u_i}+0$。
- 对于 $A_{u_i}< A_{v_i}$，变为 $A_{v_i}\ge A_{u_i}+1$。

这相当于最长路。因为 $A$ 中的权值为 $1\sim N$，变为 $A_i\ge A_0+1$，故我们再连 $N$ 条从 $0$ 到 $i$，权值为 $1$ 的有向边。于是，我们可以 Tarjan 找到图中所有的强连通分量。重新建图，原图就变成了 DAG。

同时，如果两个点在一个强连通分量中，那么它们在数组 $A$ 中的权值一定相等，且一个强连通分量中的所有边权值一定为 $0$。所以，`No` 的情况就是一个强连通分量中存在权值为 $1$ 的边。

剩下的情况就是 `Yes`，只需对 DAG 做一个拓扑排序。$A$ 数组的权值可以理解为从 $0$ 出发，最长路径的权值之和。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define _i128 __int128
#define oo 1000000000000000000
#define pii pair<int, int>
#define fi first
#define se second
#define for1(i, a, b) for (int i = (a); i <= (b); i++)
#define for2(i, a, b) for (int i = (a); i >= (b); i--)
#define pr(x) cout << #x << " = " << (x) << "\n"
const int N = 2e5 + 5, M = 4e5 + 5;
int TT = 1, num, cnt;
int dfn[N], low[N], deg[N];
int a[N], f[N];
int head[N], to[M], nxt[M], val[M], tot;
int hc[N], toc[M], nc[M], vc[M], tc;
int st[N], top, c[N], sz[N];
bool ins[N], vis[N];
vector<int> scc[N];

void add(int u, int v, int w)
{
	to[++tot] = v, nxt[tot] = head[u], val[tot] = w, head[u] = tot;
}

void add_c(int u, int v, int w)
{
	toc[++tc] = v, nc[tc] = hc[u], vc[tc] = w, hc[u] = tc;
}

void tarjan(int u)
{
	dfn[u] = low[u] = ++num;
	st[++top] = u; ins[u] = 1;
	for (int i = head[u]; i; i = nxt[i]){
		int v = to[i];
		if (!dfn[v]){
			tarjan(v);
			low[u] = min(low[u], low[v]);
		} else if (ins[v]) low[u] = min(low[u], dfn[v]);
	}
	if (low[u] == dfn[u]){
		cnt++; int v;
		do {
			v = st[top--]; ins[v] = 0;
			scc[cnt].push_back(v); c[v] = cnt; sz[cnt]++;
		} while (v != u);
	}
}

void solve()
{
	int n, m; cin >> n >> m;
	for1(i, 1, m){
		int op, u, v; cin >> op >> u >> v;
        if (op == 0) add(u, v, 0);
		if (op == 1) add(u, v, 1);
	}
	for1(i, 1, n) add(0, i, 1);
	for1(i, 1, n) if (!dfn[i]) tarjan(i);
	for1(u, 0, n)
		for (int i = head[u]; i; i = nxt[i]){
			int v = to[i], w = val[i];
			if (c[u] == c[v]){
				if (w == 1){
					cout << "No\n"; return;
				} continue;
			}
			add_c(c[u], c[v], w);
			deg[c[v]]++;
		}
	queue<int> q;
	q.push(0);
	while (!q.empty()){
		int u = q.front(); q.pop();
		for (int i = hc[u]; i; i = nc[i]){
			int v = toc[i], w = vc[i];
			f[v] = max(f[v], f[u] + w);
			deg[v]--;
			if (!deg[v]) q.push(v);
		}
	}
	for1(i, 1, cnt)
        for (int u : scc[i])
            a[u] = f[i];
    cout << "Yes\n";
	for1(i, 1, n) cout << a[i] << " \n"[i == n];
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    //freopen(".in", "r", stdin);
    //freopen(".out", "w", stdout);
    //cin >> TT;
    while (TT--)
        solve();

    return 0;
}
```

---

### 题解 5：题解：AT_abc478_e [ABC478E] lt and le

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-10-04 07:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/56ccrdw0

这个约束条件一看就很差分约束，因此如果 $t_i = 0$ 我们建有向边 $(v_i,u_i,0)$ 表示 $v_i$ 指向 $u_i$ 边权为 $0$ 的边，如果 $t_i = 1$ 建边 $(v_i,u_i,-1)$。

SPFA 已死，因此得用别的做法。注意到边权只有两种，且如果一个环里出现了负权边一定不合法，反之只有零环。

SCC 缩点后拓扑最短路即可。

:::success[CODE]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e+5 + 5, inf = 1e17;
int n, m, tot, tim, idx, stot;
int dis[maxn], deg[maxn], a[maxn], dfn[maxn], low[maxn], stk[maxn], bel[maxn];
bool vis[maxn];
struct E {
    int to, w;
};
vector<E> v[maxn], h[maxn];
vector<int> g[maxn];
queue<int> q;
void dfs(int p) {
    low[p] = dfn[p] = ++tim;
    stk[++stot] = p;
    vis[p] = 1;
    for (E i : v[p]) {
        if (!dfn[i.to]) {
            dfs(i.to);
            low[p] = min(low[p], low[i.to]);
        } else if (vis[i.to]) low[p] = min(low[p], dfn[i.to]);
    }
    if (low[p] == dfn[p]) {
        idx++;
        int u = 0;
        do {
            u = stk[stot--];
            bel[u] = idx;
            g[idx].push_back(u);
            vis[u] = 0;
        } while (u != p);
    }
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= m; i++) {
        int op, x, y;
        cin >> op >> x >> y;
        if (op == 0) v[y].push_back({x, 0});
        else v[y].push_back({x, -1});
    }
    for (int i = 1; i <= n; i++) {
        if (!dfn[i]) dfs(i);
    }
    for (int i = 1; i <= n; i++) {
        // cout << "i: " << i << " bel[i]: " << bel[i] << '\n';
        for (E j : v[i]) {
            int x = bel[i], y = bel[j.to];
            if (x != y) {
                h[x].push_back({y, j.w});
                deg[y]++;
            } else if (j.w == -1) {
                cout << "No";
                return 0;
            }
        }
    }
    for (int i = 1; i <= idx; i++) {
        if (deg[i] == 0) q.push(i);
    }
    while (!q.empty()) {
        int p = q.front();
        q.pop();
        for (E i : h[p]) {
            deg[i.to]--;
            dis[i.to] = min(dis[i.to], dis[p] + i.w);
            if (!deg[i.to]) q.push(i.to);
        }
    }
    for (int i = 1; i <= idx; i++) {
        a[++tot] = dis[i];
    }
    sort(a + 1, a + tot + 1);
    tot = unique(a + 1, a + tot + 1) - a - 1;
    cout << "Yes" << '\n';
    for (int i = 1; i <= idx; i++) {
        dis[i] = lower_bound(a + 1, a + tot + 1, dis[i]) - a;
    }
    for (int i = 1; i <= n; i++) cout << dis[bel[i]] << ' ';
    return 0;
}
```

:::

---

### 题解 6：题解：AT_abc478_e [ABC478E] lt and le

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-10-04 13:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p6u0bpja

[双倍经验](https://www.luogu.com.cn/problem/P3275)。

考虑先建出差分约束的图。

然后是发现肯定 SPFA 炸了。

于是使用经典 trick，先 tarjan 然后缩点。

此时带有逆拓扑序。

然后就是普通 DAG 最长路了。


```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 2e5 + 10;
struct edge {
    int v, w;
};
vector<edge> G[maxn];
int dis[maxn], n, dfn[maxn], low[maxn], tim, stk[maxn], top, cnt, scc[maxn], val[maxn];
bool inq[maxn], ins[maxn];
void tarjan(int u){
    dfn[u] = low[u] = ++tim;
    stk[++top] = u;
    ins[u] = 1;
    for(auto [v, w] : G[u]){
        if(! dfn[v]){
            tarjan(v);
            low[u] = min(low[u], low[v]);
        }
        else if(ins[v]) low[u] = min(low[u], dfn[v]);//返祖
    }
    if(low[u] == dfn[u]){
        ++cnt;
        while(1){
            int v = stk[top--];
            ins[v] = 0;
            scc[v] = cnt;
            if(u == v) break;
        }
    }
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    int m;
    cin >> n >> m;
    vector <array <int, 3>> edge;
    while(m--){
        int t, u, v;
        cin >> t >> u >> v;
        edge.push_back({u, v, t});
        G[u].push_back({v, t});
    }
    for(int i = 1; i <= n; i++){
        if(! dfn[i]) tarjan(i);
    }
    for(int i = 1; i <= n; i++) G[i].clear();
    for(auto [u, v, t] : edge){
        if(scc[u] == scc[v] && t){
            return !(cout << "No");
        }
    }
    for(auto [u, v, t] : edge){
        if(scc[u] != scc[v]) G[scc[u]].push_back({scc[v], t == 1});
    }
    for(int i = 1; i <= cnt; i++) val[i] = 1;
    for(int u = cnt; u >= 1; u--){
        for(auto [v, t] : G[u]) val[v] = max(val[v], val[u] + t);
    }
    cout << "Yes\n";
    for(int i = 1; i <= n; i++) cout << val[scc[i]] << ' ';
    return 0;
}

```

---

### 题解 7：题解：AT_abc478_e [ABC478E] lt and le

- 作者：talent_wei（UID 1074372）
- 发布时间：2026-10-04 11:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u9madlbi

图论题。

乍一看是差分约束系统，结果发现数据范围不对劲，spfa 估计要被卡。所以再定睛一看，其实这个问题要比传统的差分约束弱很多，只有两种情况，所以不需要真正去跑 spfa，而是建图后将这两种边分别处理即可。

我们记 $a_i \le a_j$ 的为 $1$ 类边，$a_i \lt a_j$ 的为 $2$ 类边，都从 $i$ 连向 $j$。

首先考虑什么时候无解。由于一共只有 $n$ 个点，所以 $1-n$ 这些数肯定是够用的，不会出现说填到 $n+1$ 的尴尬局面。如果整个图是一个 DAG，那么我们直接拓扑排序即可，此时一定有解。否则，图中有环。如果这个环上有 $2$ 类边，那么一定是无解的。否则就可以缩点，让环上所有值都相等，再次变成一个 DAG。

具体的，我们建 $2$ 个图，第一个是只有 $1$ 类边的，用于 scc 缩点。另一个就是缩点后的新图，其中既有 $1$ 类边又有 $2$ 类边，跑拓扑排序即可。如果有环，无解；否则直接输出。

时间复杂度：$O(n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define LL __int128
#define pii pair < int , int >
#define mp(i, j) make_pair(i, j)

const int N = 4e5 + 5;
int n, m, low[N], dfn[N], s[N], top, ins[N];
int bl[N], nscc, tot, vis[N], d[N], ans[N];
vector < int > scc[N];
vector < int > G[N], GG[N], g[N]; 

void tarjan(int u) {
	dfn[u] = low[u] = ++ tot;
	s[++ top] = u;
	ins[u] = 1;
	for(int to : G[u]) {
		if(!dfn[to]) {
			tarjan(to);
			low[u] = min(low[u], low[to]);
		} else if(ins[to]) 
			low[u] = min(low[u], dfn[to]);
	}
	if(low[u] == dfn[u]) {
		nscc ++;
		int v = s[top];
		do {
			v = s[top --];
			ins[v] = 0;
			bl[v] = nscc;
			scc[nscc].push_back(v);
		} while(v != u);
	}
}

void solvetask() {
	cin >> n >> m;
	for(int i = 1; i <= m; i++) {
		int t, u, v;
		cin >> t >> u >> v;
		if(!t) G[u].push_back(v);
		else GG[u].push_back(v);
	}
	for(int i = 1; i <= n; i++) 
		if(!dfn[i]) tarjan(i);
	for(int i = 1; i <= n; i++) {
		for(int j : G[i]) 
			if(bl[i] != bl[j]) g[bl[i]].push_back(bl[j]), d[bl[j]] ++;
		for(int j : GG[i]) 
			g[bl[i]].push_back(bl[j]), d[bl[j]] ++;
	}
	bool ok = 1;
	int cnt = 0;
	queue < int > q;
	for(int i = 1; i <= nscc; i++) 
		if(!d[i]) q.push(i), ans[i] = 1;
	while(!q.empty()) {
		int u = q.front();
		q.pop();
		cnt ++;
		for(int to : g[u]) {
			d[to] --;
			if(!d[to]) {
				ans[to] = ans[u] + 1;
				q.push(to);
			}
		}
	}
	if(cnt < nscc) cout << "No\n";
	else {
		cout << "Yes\n";
		for(int i = 1; i <= n; i++) cout << ans[bl[i]] << " ";
	}
	return;
}

int main() {
	ios::sync_with_stdio(false);
	int T = 1;
	while(T --) solvetask();
	return 0;
}


```

---

### 题解 8：题解：AT_abc478_e [ABC478E] lt and le

- 作者：kennek64（UID 1023192）
- 发布时间：2026-10-04 11:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5wjnqy79

看到题目给定条件容易想到建图。

从最大值推最小值不好做，于是我们的目标是找到最小值，推最大值。建边从较小值指向较大值，边权为 $t$。

出现无解的情况，当且仅当存在至少一个环，满足环上存在至少一个边权为 $1$ 的边。

证明：若存在这种环，那么容易推出 $A_i<A_i$，即无解。若不存在，那么边权全为 $0$ 的环可以构造成相同值并缩点，最终图成为一个 DAG，由于 $1\le A_i\le N$，而 DAG 点数不多于 $N$，所有构造值可互不相等，显然一定有解。

于是自然 Tarjan 缩点，做完之后判无解情况并建新图，再在 DAG 上跑最长路即可。

```cpp
#include<bits/stdc++.h>
#define int long long
#define fir first
#define sec second
using namespace std;
vector<pair<int,int>> v[200005],g[200005];
int dfn[200005],low[200005],tot;
int scc[200005],cnt;
int ins[200005],f[200005],in[200005];
stack<int> st;
void tarjan(int x)
{
    dfn[x]=low[x]=++tot;
    st.push(x);
    ins[x]=1;
    for(auto e:v[x])
    {
        int y=e.fir;
        if(!dfn[y])
        {
            tarjan(y);
            low[x]=min(low[x],low[y]);
        }
        else if(ins[y]) low[x]=min(low[x],dfn[y]);
    }
    if(dfn[x]==low[x])
    {
        cnt++;
        while(1)
        {
            int y=st.top(); st.pop();
            ins[y]=0;
            scc[y]=cnt;
            if(y==x) break;
        }
    }
}
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    int n,Q;
    cin>>n>>Q;
    for(int i=1;i<=Q;i++)
    {
        int t,x,y;
        cin>>t>>x>>y;
        v[x].push_back({y,t});
    }
    for(int i=1;i<=n;i++)
        if(!dfn[i]) tarjan(i);
    for(int x=1;x<=n;x++)
        for(auto e:v[x])
        {
            int y=e.fir,t=e.sec;
            if(scc[x]==scc[y])
            {
                if(t) return puts("No"),0;
            }
            else
            {
                g[scc[x]].push_back({scc[y],t});
                in[scc[y]]++;
            }
        }
    queue<int> q;
    for(int i=1;i<=cnt;i++)
        if(!in[i]) q.push(i);
    while(!q.empty())
    {
        int x=q.front();
        q.pop();
        for(auto e:g[x])
        {
            int y=e.fir,t=e.sec;
            f[y]=max(f[y],f[x]+t);
            in[y]--;
            if(!in[y]) q.push(y);
        }
    }
    cout<<"Yes\n";
    for(int i=1;i<=n;i++) cout<<f[scc[i]]+1<<" ";
    return 0;
}
```

---

### 题解 9：题解：AT_abc478_e [ABC478E] lt and le

- 作者：reinforest（UID 814556）
- 发布时间：2026-10-04 11:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gp6nx2qb

先考虑 $0$ 限制，如果要求 $A_u \leq A_v$ 那么连边 $u \rightarrow v$。

这会构成一张图，如果图中出现了一个 SCC 说明这个 SCC 中所有数必须相等。因此需要先 Tarjan 缩出 SCC。

现在再考虑**剩余**的 $0$ 限制以及 $1$ 限制构成的图，有以下几种情况：

- 在同一个 SCC 中出现了 $1$ 限制构成的边，一定无解，输出 `No`；
- 将 SCC 缩点之后，考虑缩点之后构成的图，如果形成了环，这个环中一定存在 $1$ 限制的边，这相当于在环上 $b_1 \leq b_2 \leq \cdots \leq b_k < b_1$，也是不合法的，输出 `No`；
- 否则，这张图是可以拓扑排序的，定义入度为 $0$ 的点$val$ 值为 $1$，转移到 $u$ 点的 $val$ 相当于对 $u$ 的所有前驱取 $\max$ 再加一。这一定能够符合全部的限制。

不难发现 $val$ 的最大值是缩点后构成图的最长路，不会超过 $n$。

最终的构造方案，点 $i$ 的答案是 $i$ 所在的 SCC 的 $val$ 值。

复杂度线性。

```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
constexpr ll N=5e5+5;
ll n,q;
struct edge{
	ll u,v;
};
vector<edge> E0,E1;
vector<ll> G[N];
ll dfn[N],low[N],dfncnt,stk[N],tp,ins[N];
ll scc[N],sc;
ll siz[N];
void tarjan(ll u){
	low[u]=dfn[u]=++dfncnt;
	stk[++tp]=u;
	ins[u]=1;
	for(auto &v:G[u]){
		if(!dfn[v]){
			tarjan(v);
			low[u]=min(low[u],low[v]);
		}else if(ins[v]){
			low[u]=min(low[u],dfn[v]);
		}
	}
	if(dfn[u]==low[u]){
		++sc;
		do{
			scc[stk[tp]]=sc;
			siz[sc]++;
			ins[stk[tp]]=0;
		}while(stk[tp--]!=u);
	}
} 
vector<ll> T[N];
ll du[N],val[N];
bool tuopu(){
	queue<ll> qu;
	for(int i=1;i<=sc;i++){
		if(du[i]==0){
			qu.push(i);
		}
	}
	while(!qu.empty()){
		ll u=qu.front();qu.pop();
		val[u]++;
		for(auto &v:T[u]){
			du[v]--;
			val[v]=max(val[v],val[u]);
			if(du[v]==0)qu.push(v);
		}
	}
	for(int i=1;i<=sc;i++){
		if(du[i]){
			return false;
		}
	}
	return true;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=q;i++){
		ll opt,x,y;
		cin>>opt>>x>>y;
		(opt?E1:E0).push_back({x,y});
		if(opt==0){
			G[x].push_back(y);
		}
	}
	for(int i=1;i<=n;i++){
		if(!dfn[i]){
			tarjan(i);
		}
	}
	for(auto &i:E0){
		if(scc[i.u]!=scc[i.v]){
			T[scc[i.u]].push_back(scc[i.v]);
			du[scc[i.v]]++;
		}
	}
	for(auto &i:E1){
		if(scc[i.u]==scc[i.v]){
			cout<<"No\n";
			return 0;
		}
		if(scc[i.u]!=scc[i.v]){
			T[scc[i.u]].push_back(scc[i.v]);
			du[scc[i.v]]++;
		}		
	}
	if(!tuopu()){
		cout<<"No\n";
	}else{
		cout<<"Yes\n";
		for(int i=1;i<=n;i++){
			cout<<val[scc[i]]<<" ";
		}
	}
	
	return 0;
} 

```

---

### 题解 10：题解：AT_abc478_e [ABC478E] lt and le

- 作者：T0mato（UID 2068658）
- 发布时间：2026-10-04 09:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1rynx8d9

# AT_ABC 478 E 题解

很多人说要缩点，但是其实不用，分讨一下环就可以。

## 思路

我们发现，$a_i < a_j$，$a_i \le a_j$ 可以用有向图中的边表示。对于每一个条件，我们从 $i$ 连一条边到 $j$ 表示 $a_i \le a_j$ ，然后标记边的种类为 $0$ 。再从 $i$ 连一条边到 $j$ 表示 $a_i < a_j$ ，标记边的种类为 $1$ 。

可以参考差分约束的思想，如果图里面存在环，就代表条件有矛盾，特判无解。但是在这题里面，$a_i \le a_j$ 和 $a_j \le a_i$ 可以存在的，只要两者相等就可以。所以我们在 DFS 找环的时候看看是否由种类为 $1$ 的边组成，如果是的话才可以判断无解。

在 DFS 找环的过程中，我们顺便把拓扑排序也做了。最后得到一个序列。

我们在这个序列上构造出一个合法的数组 $a$ ，过程大概是这样的。

```cpp
for (ll i = 1; i <= n; i++) a[i] = 1;
for (auto p : g){
    for (auto u : v[p]){
        if (u.type == 0){
            a[u.to] = max(a[u.to],a[p]);
        } else {
            a[u.to] = max(a[u.to],a[p]+1);
        }
    }
}
```

然后最后检查一下构造出来的数组 $a$ 有没有和条件有矛盾。我们就在只用了黄色算法的情况下做出了这题。

## 代码

```cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair<ll,ll>
#define fi first
#define se second
#define endl '\n'
#define pb push_back
using namespace std;
const ll inf = 1e9;
const ll N = 200050;

ll n,m,a[N];
struct edge{
    ll from,to,type;
};
vector <edge> v[N]; vector <edge> e;

ll vis[N]; stack <ll> st;
void dfs(ll p){
    vis[p] = 2;
    // 标记目前的节点为处理中
    for (auto u : v[p]){
        if (vis[u.to] == 2 && u.type == 1){
            cout << "No";
            exit(0);
            // 如果存在type为1的环，代表无解
        } else if (!vis[u.to]) dfs(u.to);
    }
    vis[p] = 1;
    st.push(p);
    // 拓扑排序
}

int main(){
    ios::sync_with_stdio(0); cin.tie(0); cout.tie(0); 
    cin >> n >> m;
    for (ll i = 1; i <= m; i++){
        ll op,x,y; cin >> op >> x >> y;
        v[x].pb({x,y,op});
        e.pb({x,y,op});
    }
    for (ll i = 1; i <= n; i++){
        if (!vis[i]) dfs(i);
        // 因为可能有不同的连通块，所以要这样
    }
    vector <ll> g;
    while (!st.empty()){
        g.pb(st.top()); 
        st.pop();
    }
    for (ll i = 1; i <= n; i++) a[i] = 1;
    // 最小必须从1开始
    
    for (auto p : g){
        for (auto u : v[p]){
            if (u.type == 0){
                a[u.to] = max(a[u.to],a[p]);
                // a[i] <= a[j]，那我们就尽可能小
            } else {
                a[u.to] = max(a[u.to],a[p]+1);
                // a[i] < a[j], 尽可能小
            }
        }
    }
    for (auto p : e){
        // 最后检查构造完还有没有错误
        if (p.type == 0 && a[p.from] > a[p.to]){
            cout << "No";
            return 0;
        } else if (p.type == 1 && a[p.from] >= a[p.to]){
            cout << "No";
            return 0;
        }
    }
    cout << "Yes\n";
    for (ll i = 1; i <= n; i++) cout << a[i] << ' ';
    return 0;  
}

```

时间复杂度：$O(N)$

---

### 题解 11：题解：AT_abc478_e [ABC478E] lt and le

- 作者：hiebb（UID 1389228）
- 发布时间：2026-10-04 07:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lrj5ef1z

很典的差分约束，但显然不能直接 SPFA，需要利用边权只有 $0,-1$ 两种的性质。

### 判负环

若一条 $-1$ 边连接的两个点在同一个强连通分量中就会出现负环。

### 最短路

按照 $0$ 边缩点，则会得到一张 DAG，且同一个强连通分量的最短路相等，因此在 DAG 上 DP 即可。

时间复杂度 $O(n+m)$。

:::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
int n,m,dis[N],u[N<<1],v[N<<1],t[N<<1];
vector<pair<int,bool>>g[N];
struct SCC{
    int dfn[N],low[N],tot,cnt,id[N];
    bool in[N];
    stack<int>st;
    vector<int>g[N];
    void add(int u,int v){g[u].push_back(v);}
    void Pop(){id[st.top()]=cnt,in[st.top()]=0,st.pop();}
    void tarjan(int x){
        low[x]=dfn[x]=++tot,in[x]=1,st.push(x);
        for(int y:g[x])
            if(!dfn[y]) tarjan(y),low[x]=min(low[x],low[y]);
            else if(in[y]) low[x]=min(low[x],dfn[y]);
        if(low[x]==dfn[x]){
            cnt++;
            while(st.top()!=x) Pop();
            Pop();
        }
    }
}w,w0;
int dfs(int x){
    if(x==w0.id[0]) return n;
    int &res=dis[x];
    if(res<=n) return res;
    for(auto i:g[x]) res=min(res,dfs(i.first)-i.second);
    return res;
}
signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n>>m;
    for(int i=1;i<=m;i++) cin>>t[i]>>u[i]>>v[i],swap(v[i],u[i]);
    for(int i=m+1;i<=m+n;i++) v[i]=i-m;m+=n;//超级源点连边
    for(int i=1;i<=m;i++){
        w.add(u[i],v[i]);
        if(!t[i]) w0.add(u[i],v[i]);
    }
    w.tarjan(0),w0.tarjan(0);
    for(int i=1;i<=m;i++) if(t[i]&&w.id[u[i]]==w.id[v[i]]){cout<<"No\n";return 0;}//判负环
    for(int i=1;i<=m;i++) if(w0.id[u[i]]!=w0.id[v[i]]) g[w0.id[v[i]]].push_back(make_pair(w0.id[u[i]],t[i]));
    memset(dis,0x3f,sizeof(dis));
    for(int i=1;i<=w0.cnt;i++) dfs(i);
    cout<<"Yes\n";
    for(int i=1;i<=n;i++) cout<<dis[w0.id[i]]<<' ';
    cout<<'\n';
    return 0;
}/*
*/
```
:::

---

### 题解 12：题解：AT_abc478_e [ABC478E] lt and le

- 作者：Ryanhao（UID 741633）
- 发布时间：2026-10-04 13:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ny67kvz4

似乎是个经典套路：将约束 $t_i,u_i,v_i$ 看作在图上连接 $u_i$ 和 $v_i$ 的 $t_i$ 类有向边，那么整张图上面的 SCC 内一定要填同一个数，否则一定会产生矛盾变异为彭罗斯阶梯（$A\le B,B\le A\Longrightarrow A=B$），因此 SCC 内的边只能全是 $0$ 类边，只要任何一个 SCC 内存在一条 $1$ 类边直接寄掉，否则缩点跑拓扑随便过，赛时开题太晚没时间了。

```cpp line-numbers
#include <iostream>
#include <vector>
#include <queue>
#include <algorithm>
using namespace std;

const int maxn = 2e5+5;
int Es[maxn], Ee[maxn], Et[maxn];
vector<int> G[maxn], R[maxn];
int dfn[maxn], low[maxn], node_cnt;
int sccc, sccbel[maxn], d[maxn];
int stk[maxn], top, f[maxn];
bool instk[maxn];

void ddd(int u) {
	dfn[u] = low[u] = ++node_cnt;
	instk[stk[++top] = u] = 1;
	for (int v : G[u]) {
		if (!dfn[v]) {
			ddd(v);
			low[u] = min(low[u], low[v]);
		} else if (instk[v])
			low[u] = min(low[u], dfn[v]);
	}
	if (dfn[u] == low[u]) {
		sccc++; int v;
		do {
			v = stk[top--];
			instk[v] = false;
			sccbel[v] = sccc;
		} while (u != v);
	}
}
void topological_sort() {
	queue<int> q;
	int GXR = 0;
	for (int i = 1; i <= sccc; i++)
		if (!d[i]) {
			q.push(i);
			f[i] = ++GXR;
		}
	while (!q.empty()) {
		int u = q.front();
		q.pop();
		for (int v : R[u]) {
			f[v] = max(f[v], f[u] + 1);
			if (--d[v] == 0) q.push(v);
		}
	}
}

int main() {
	int n, m;
	cin >> n >> m;
	for (int i = 1; i <= m; i++) {
		cin >> Et[i] >> Es[i] >> Ee[i];
		G[Es[i]].push_back(Ee[i]);
	}
	for (int i = 1; i <= n; i++)
		if (!dfn[i]) ddd(i);
	for (int i = 1; i <= m; i++) {
		if (sccbel[Es[i]] == sccbel[Ee[i]] && Et[i] == 1) {
			cout << "No";
			return 0;
		}
	}
	for (int i = 1; i <= n; i++)
		for (int j : G[i])
			if (sccbel[i] != sccbel[j]) {
				R[sccbel[i]].push_back(sccbel[j]);
				d[sccbel[j]]++;
			}
	topological_sort();
	cout << "Yes\n";
	for (int i = 1; i <= n; i++)
		cout << f[sccbel[i]] << " ";
	return 0;
}
```

---

