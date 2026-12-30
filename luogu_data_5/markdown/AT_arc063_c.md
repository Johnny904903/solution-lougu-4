# AT_arc063_c [ARC063E] 木と整数

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc063_c

## 题目描述

有一棵包含 $N$ 个顶点的树，顶点编号为 $1, 2, \ldots, N$。第 $i$ 条边（$1 \leq i \leq N-1$）连接了顶点 $A_i$ 和顶点 $B_i$。

高桥君在树上的 $K$ 个顶点上写下了整数。具体来说，对于每个 $1 \leq j \leq K$，他在顶点 $V_j$ 上写下了整数 $P_j$。之后，高桥君开始打瞌睡了。

青木君发现了这棵树，他想在剩下的所有顶点上写下整数，以此来让高桥君吃惊。要让高桥君吃惊，树需要满足以下条件：

- 条件：对于每一条边直接相连的两个顶点，它们上面写的整数之差恰好为 $1$。

请判断是否可以通过巧妙地在剩余顶点上写下整数，使得整棵树满足上述条件。如果可以，请给出一种具体的写法。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $A_1$ $B_1$ $A_2$ $B_2$ $\ldots$ $A_{N-1}$ $B_{N-1}$ $K$ $V_1$ $P_1$ $V_2$ $P_2$ $\ldots$ $V_K$ $P_K$

## 输出格式

如果可以通过在剩余顶点上写下整数使得树满足条件，则输出 `Yes`，否则输出 `No`。

如果满足条件，还需额外输出 $N$ 行。第 $v$ 行（$1 \leq v \leq N$）输出写在顶点 $v$ 上的整数。若存在多种满足条件的写法，输出其中任意一种即可。

## 样例

### 样例输入 #1

```text
5
1 2
3 1
4 3
3 5
2
2 6
5 7
```

### 样例输出 #1

```text
Yes
5
6
6
5
7
```

### 样例输入 #2

```text
5
1 2
3 1
4 3
3 5
3
2 6
4 3
5 7
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
4
1 2
2 3
3 4
1
1 0
```

### 样例输出 #3

```text
Yes
0
-1
-2
-3
```

## 提示

### 限制条件

- $1 \leq N \leq 10^5$
- $1 \leq K \leq N$
- $1 \leq A_i, B_i \leq N$（$1 \leq i \leq N-1$）
- $1 \leq V_j \leq N$（$1 \leq j \leq K$）（21:18，对限制条件的误记进行了修正）
- $0 \leq P_j \leq 10^6$（$1 \leq j \leq K$）
- 保证给定的图一定是一棵树
- $V_j$ 互不相同

### 样例解释 1

最初，树的状态如下图所示。顶点旁边的数字表示顶点编号，顶点内部的蓝色数字表示原本写下的整数。  
![](https://atcoder.jp/img/arc063/6da26f89839711a520acdf5c3e1cc309.png)  
例如，青木君可以如下图所示，在剩余顶点上写下整数，使得树满足条件。这对应于输出样例 1。  
![](https://atcoder.jp/img/arc063/1858d5af5a2c0e51aca39a39d765debb.png)  
注意，只要树满足条件，输出与此不同的答案也可以。例如，对于输入样例 1，输出如下也可以：
```
Yes
7
6
8
7
7
```

### 样例解释 3

新写下的整数可以为负数，也可以超过 $10^6$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解 AT2148 【木と整数 / Integers on a Tree】

- 作者：Kinandra（UID 51237）
- 发布时间：2019-12-15 17:42
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/dadnyseg

标签:构造

有一个很容易想到的构造: 将所有初始点权确定的点放入一个优先对列中(以点权为关键字), 每次从优先队列中取出点权最小的点 $u$, 将与其相连的未确定点权的点**确定**为 $u$ 的点权 $+1$. 构造完后在对每一条边判断合法性即可. 正确性很容易体会到.

由于最大的点权减最小的点权不大于 $n$ , 所以优先队列是不必要的, 可用 `vector` (或链表)来存每种点权有那些点.

时间复杂度 $\mathcal O(n)$ .

```cpp
#include <bits/stdc++.h>
#define pii pair<int, int>
using namespace std;
int read();

int n, k;
int res[200005], vis[200005];
vector<int> e[200005], dis[200005];
void add(int f, int t) { e[f].push_back(t), e[t].push_back(f); }
bool check(int x, int y) { return x - y == 1 || y - x == 1; }

int main() {
    n = read();
    for (int i = 1, u, v; i < n; ++i) u = read(), v = read(), add(u, v);
    k = read();
    int mn = 100000000;
    for (int i = 1, u; i <= k; ++i)
        u = read(), mn = min(res[u] = read(), mn), vis[u] = 1;
    for (int i = 1; i <= n; ++i)
        if (vis[i]) dis[res[i] - mn].push_back(i);
    for (int i = 0; i < n; ++i)
        for (int j = dis[i].size() - 1, u; j >= 0; --j)
            for (int t = e[u = dis[i][j]].size() - 1, v; t >= 0; --t)
                if (!vis[v = e[u][t]])
                    res[v] = res[u] + 1, dis[i + 1].push_back(v), vis[v] = 1;
    for (int u = 1; u <= n; ++u)
        for (int i = e[u].size() - 1, v; i >= 0; --i)
            if (!check(res[u], res[e[u][i]])) return puts("No"), 0;
    puts("Yes");
    for (int u = 1; u <= n; ++u) printf("%d\n", res[u]);
    return 0;
}

int read() {
    int x = 0, f = 1;
    char c = getchar();
    while (c < '0' || c > '9') f = (c == '-') ? -1 : f, c = getchar();
    while (c >= '0' && c <= '9') x = x * 10 + c - '0', c = getchar();
    return x * f;
}

```

---

### 题解 2：「ARC 063C」Integers on a Tree

- 作者：zhylj（UID 34238）
- 发布时间：2021-03-29 08:30
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/fljrnucp

## 分析

考虑一个必要条件是二分图染色后奇数和偶数不能出现在同一个颜色中。

然后我们注意到如果是一条链，确定的数是在其中一个端点，则某个点可以取到的值是某个区间中奇偶性相同的一些值。

于是容易想到，先判掉奇偶性不对的情况，然后定一个根，维护每个点在只考虑子树内的时候能取的值所属的区间。

然后就做完了，时间复杂度 $\mathcal O(n)$.

## 代码

```cpp
const int N = 5e5 + 5, Inf = 0x3f3f3f3f;

int n, m, rev, A[N], L[N], R[N], d[N];
bool flag;
std::vector <int> E[N];
void Add(int u, int v) {
	E[u].push_back(v);
	E[v].push_back(u);
}

void Dfs(int u, int fa) {
	d[u] = d[fa] ^ 1;
	for(int v : E[u]) if(v != fa) {
		Dfs(v, u);
		L[u] = std::max(L[u], L[v] - 1);
		R[u] = std::min(R[u], R[v] + 1);
	}
	if(L[u] > R[u]) flag = false;
	if(A[u] != -1) {
		if(A[u] > R[u] || A[u] < L[u]) flag = false;
		if(rev == -1) rev = (A[u] & 1) ^ d[u];
		else if(rev != ((A[u] & 1) ^ d[u])) flag = false;
		L[u] = R[u] = A[u];
	}
}
void Col(int u, int fa) {
	if(fa) {
		int c1 = A[fa] - 1, c2 = A[fa] + 1;
		A[u] = c1 >= L[u] && c1 <= R[u] ? c1 : c2;
	} else A[u] = L[u];
	for(auto v : E[u]) if(v != fa) {
		Col(v, u);
	}
}

int main() {
	memset(A, 0xff, sizeof(A));
	memset(L, ~0x3f, sizeof(L));
	memset(R, 0x3f, sizeof(R));
	rd(n); flag = true;
	for(int i = 1; i < n; ++i) {
		int u, v; rd(u, v);
		Add(u, v);
	}
	rd(m);
	for(int i = 1; i <= m; ++i) {
		int x, y; rd(x, y);
		A[x] = y;
	}
	rev = -1;
	Dfs(1, 0);
	if(!flag) {
		printf("No\n");
	} else {
		printf("Yes\n");
		Col(1, 0);
		for(int i = 1; i <= n; ++i)
			printf("%d\n", A[i]);
	}
	return 0;
}
```

---

### 题解 3：题解：AT_arc063_c [ARC063E] 木と整数

- 作者：zxh_qwq（UID 919709）
- 发布时间：2026-06-25 16:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7qxjvlg7

### AT_arc063_c 题解

#### 前言

退役前想要 1k 粉，能不能帮帮 zxh 呜 /kel

#### 思路

维护一个优先队列，每次取出队列中最小的数字，将其周围的值都赋为它的值加 $1$。

正确性不难证明。假设这不对，那么值一定是它的值减 $1$，一定不优。

在过程中判断无解即可。

#### 代码
```cpp

#include<bits/stdc++.h>
#define int long long
#define pb push_back
#define fi first
#define se second
using namespace std;
priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>>q;
vector<int> e[114514];
int a[114514];
bool vis[114514];
bool num[114514];
main(){
	int n,k;
    cin>>n;
    for(int i=1,u,v;i<n;i++){
		cin>>u>>v;
        e[u].pb(v);
        e[v].pb(u);
    }
    cin>>k;
    for(int i=1,x,y;i<=k;i++){
		cin>>x>>y;
		a[x]=y;
        num[x]=1;
        q.push({y,x});
    }
	while(!q.empty()){
        auto x=q.top();
        q.pop();
		vis[x.se]=1;
        for(int i=0;i<e[x.se].size();i++){
    		if(!vis[e[x.se][i]]&&num[e[x.se][i]]&&a[e[x.se][i]]!=x.fi+1){
                cout<<"No"<<endl;
                return 0;
            }
    		else if(!vis[e[x.se][i]]){
                vis[e[x.se][i]]=1;
                a[e[x.se][i]]=x.fi+1;
                q.push({x.fi+1,e[x.se][i]});
                num[e[x.se][i]]=1;
            }
        }
    }
	cout<<"Yes"<<endl;
	for(int i=1;i<=n;i++)cout<<a[i]<<endl;
	return 0;
}
```

---

### 题解 4：题解：AT_arc063_c [ARC063E] 木と整数

- 作者：#SUSPENDED#（UID 1556825）
- 发布时间：2026-03-05 20:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bsyj9d47

本题意思就是在一颗树上填数，而遇到固定的数就是限制。

不难发现有几种可能（ $u$ 为上一个要求的数字，$v$ 为当前要求的数字， $long$ 为 $u$ 到 $v$ 的距离）：

- $u - v = long$：那么是 $u + long$ 或者 $u - long$；
- $u - v > long$：这里又有两种可能：
  - 第一种可能就是 $u - v - long \nmid  2$：这种情况是不可行的；
  - 另外一种就是可以一加一减来满足要求。

值得注意的是，若是一加一减过程中还遇到了一颗子树有限制，那么要考虑三种情况：

- 先徘徊，再加减；
- 先加减，再徘徊；
- 边徘徊，边加减。

所以可以发现一种更简单的方法，从最后一个固定值开始找，往根节点找会更方便。

可以发现状态转移方程，我们对于一个节点转移的是一个区间，当区间差为 $0$ 时，这个点就有解了。

初始化时，若没有固定，那么这个点就赋值极大值。

那对于每个节点，我们需要找它的**极大值的最小值**和**极小值的最大值**，并进行加一减一的操作。

对于第一遍 dfs ，我们预处理从最后一个有限制的节点到根节点的左右区间。

不难发现有些是错的，从倒数第二个限制节点到最后一个有限制节点是错误的极大值，但是不要紧，第二遍 dfs 把后面处理好就行了。

**倒数第二个限制节点**再加一减一，取**极大值的最小值**和**极小值的最大值**，就会得到正确答案。

但是，在第一遍 dfs 是我们可以判断所有 `No` 的情况（定义：差值为两节点数值差）：

- 两节点相同数但不能整除 $2$；
- 两节点距离没有差值高；
- 两节点距离减去差值后不能整除 $2$。

就这样结束了，接着上代码。

```cpp
/*
User:Kevinrzy103874
oier:任思瑞
age:13
*/
#include <bits/stdc++.h>
using namespace std;
#define fre(c) freopen(c".in","r",stdin);freopen(c".out","w",stdout);
#define ll long long
#define endl "\n"
#define cst const
#define scts(x) cout << x << endl;
#define Fors(lei, x, y, z) for (lei x = y; x <= z; x ++)
#define Forx(lei, x, y, z) for (lei x = y; x >= z; x --)
#define ys(x, y, z) map<x, y> z;
#define vct(x, y) vector<x> y;
#define dl(x, y) queue<x> y;
cst ll N = 1e5 + 5, INF = 1e18;
ll n, k, fix[N], l[N], r[N], ans[N];
vct(ll, g[N])
bool ok = true;
inline ll read() {
	char c;
	ll sum = 0, f = 1;
	c = getchar();
	while ((c ^ 0x30) > 9) {
		if (c == '-')
			f *= -1;
		c = getchar();
	}
	while (c >= '0' && c <= '9') {
		sum = (sum << 1) + (sum << 3) + (c & 0x0F);
		c = getchar();
	}
	return sum * f;
}
inline void dfs1(ll u, ll fa) {
	for (ll v : g[u]) {
		if (v == fa) continue;
		dfs1(v, u);
		if (!ok) return;
		
		if (l[v] != -INF || r[v] != INF) {
			l[u] = max(l[u], l[v] - 1);
			r[u] = min(r[u], r[v] + 1);
		}
	}
	if (l[u] > r[u]) {
		ok = false;
		return;
	}
}
inline void dfs2(ll u, ll fa) {
	for (ll v : g[u]) {
		if (v == fa) continue;
		if (l[v] <= ans[u] - 1 && ans[u] - 1 <= r[v]) {
			ans[v] = ans[u] - 1;
		} else if (l[v] <= ans[u] + 1 && ans[u] + 1 <= r[v]) {
			ans[v] = ans[u] + 1;
		} else {
			ok = false;
			return;
		}
		dfs2(v, u);
	}
}
int main() {
//  fre("tree")
	n = read();
	Fors(ll, i, 1, n - 1) {
		ll u = read(), v = read();
		g[u].push_back(v);
		g[v].push_back(u);
	}
	k = read();
	Fors(ll, i, 1, n) {
		l[i] = -INF;
		r[i] = INF;
		fix[i] = -1;
	}
	Fors(ll, i, 1, k) {
		ll v = read(), p = read();
		fix[v] = p;
		l[v] = p;
		r[v] = p;
	}
	dfs1(1, 0);
	if (!ok) {
		scts("No")
		return 0;
	}
	ans[1] = l[1];
	dfs2(1, 0);
	Fors(ll, i, 1, n) {
		if (fix[i] != -1 && ans[i] != fix[i]) {
			scts("No")
			return 0;
		}
	}
	scts("Yes")
	Fors(ll, i, 1, n) {
		scts(ans[i])
	}
	return 0;
}
```

---

### 题解 5：AT_arc063_c [ARC063E] 木と整数 题解

- 作者：yyrwlj（UID 965685）
- 发布时间：2026-02-02 20:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gokffoud

这是一篇普通树形 dp 的题解。

我们叫最开始约束了权值的点叫约束点，令任意约束点为根，先把所有无约束点的子树忽略掉，再处理了剩余的树后这些点直接让权值等于父节点的权值加一即可。

自下而上 dp，由题意得每个子节点都必须是当前节点值加一或减一。

暴力的想法是令 $f_{i,j}$ 表示节点 $i$ 能否取到权值 $j$，然后对每个合法的子节点权值加减一统计进 map 里，map 中次数为子节点个数的即为合法权值，但时间空间显然会爆炸。

我们观察合法取值的形态，发现合法权值的奇偶性相同，并且不看不合法的那一类后，合法的权值是一个区间。

这样我们就可以开两个 dp 数组分别存最小和最大的合法权值，设子节点的合法区间为 $[l_1,r_1]$，则贡献到当前节点的区间为 $[l_1-1,r_1+1]$，即在子节点取到最值后到当前节点是它加一还是减一。

所有子节点贡献的区间的交即为当前节点的合法区间，若子节点贡献上来的奇偶性不一致或有节点的合法区间为空集就无解。

构造答案直接看父节点减一在不在自己的合法区间内，不在则取父节点加一即可。

```cpp
#include <bits/stdc++.h>
#define lowbit(o) o & -o
#define pb push_back
#define x first
#define y second
using namespace std;
typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;
const int N = 100005;
const int mod = 998244353;
const int inf = 0x3f3f3f3f;
const LL INF = 2e18;
bool use[N], v[N];
vector<int> g[N];
int l[N], r[N], ans[N], n, k, rt;
void dfs1(int u,int fa)
{
	for (int i : g[u])
	{
		if (i == fa)
			continue;
		dfs1(i, u);
		use[u] |= use[i];
	}
}
void dfs2(int u,int fa)
{
	int L = -inf, R = inf;
	int c1 = 0, c2 = 0;
	for (int i : g[u])
	{
		if (i == fa || !use[i])
			continue;
		dfs2(i, u);
		if (l[i] & 1)
			c1 ++;
		else
			c2 ++;
		L = max(L, l[i] - 1);
		R = min(R, r[i] + 1);
	}
	if (c1 && c2)
		L ++, R --;
	if (L > R || v[u] && (l[u] < L || R < l[u]))
	{
		cout << "No\n";
		exit(0);
	}
	if (!v[u])
		l[u] = L, r[u] = R;
}
void dfs3(int u,int fa)
{
	if (!use[u])
	{
		ans[u] = ans[fa] + 1;
		for (int i : g[u])
			if (i != fa)
				dfs3(i, u);
		return;
	}
	for (int i : g[u])
	{
		if (i == fa)
			continue;
		if (l[i] <= ans[u] - 1 && ans[u] - 1 <= r[i])
			ans[i] = ans[u] - 1;
		else
			ans[i] = ans[u] + 1;
		dfs3(i, u);
	}
}
void work()
{
	cin >> n;
	for (int i=1;i<n;i++)
	{
		int a, b;
		cin >> a >> b;
		g[a].pb(b), g[b].pb(a);
	}
	cin >> k;
	while (k--)
	{
		cin >> rt;
		use[rt] = v[rt] = true;
		cin >> l[rt], r[rt] = l[rt];
	}
	dfs1(rt, rt);
	dfs2(rt, rt);
	ans[rt] = l[rt];
	dfs3(rt, rt);
	cout << "Yes\n";
	for (int i=1;i<=n;i++)
		cout << ans[i] << '\n';
}
signed main()
{
    ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    int _T = 1;
    //cin >> _T;
    while (_T--)
    	work();
    return 0;
}
```

---

### 题解 6：AT_arc063_c [ARC063E] 木と整数

- 作者：Believe_in_dreams（UID 1081095）
- 发布时间：2026-08-22 09:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9spfwpph

给定一颗树，部分节点已有权值，能否给剩下节点赋值使得每条边连接的两点权值差为 $1$，如果能则需构造一种方案，$n\le 10^5,~a_i\le 10^6$。

树是二分图，深度同奇偶的点的权值必定同奇偶。

维护每个点在只看其子树时能取到的值域区间，在从儿子合并到 $x$ 时如果 $x$ 已经赋值则判断所有孩子能取到 $a_x - 1$ 或 $a_x + 1$ 否则无解，如果 $x$ 未赋值，则 $x$ 的值域区间是 $[l_{\max} - 1, r_{\min} + 1]$，如果区间未空则判无解，否则继续向上合并。

如果根节点的值域区间非空则有解，钦定 $a_i$ 为区间内任意数，然后向下遍历树，对于遍历到的节点 $x$，选择 $a_{fa_x} + 1, a_{fa_x} - 1$ 两者之中在 $x$ 的值域范围内的，如果两者都在 $x$ 的值域范围内则任意选择一个作为 $a_x$ 都可，然后继续向下遍历树。

---

### 题解 7：题解 [ARC063E] 木と整数

- 作者：Black_Porridge（UID 200060）
- 发布时间：2023-03-02 20:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xxsa44hy

感觉其他题解的文字说明都好抽象啊，本篇题解会稍微说的详细一点。

首先有解/无解是容易判断的，考虑将所有指定点按照 ```dfn``` 序排序，若相邻两者权值之差和两者间距离之差奇偶性不同，则说明无解。

接下来提供两个做法。

### Sol1

每次选出当前已经赋值的所有点中权值 $w$ 最小的点 $u$，将其相邻无赋值点 $v$ 赋为 $w_u+1$。

以下为做法正确性证明。

设 $w_u<w_v$，且有解，那么 $u\to v$ 路径上点的权值有两种情况。

- $dis(u, v) = w_v-w_u$，此时路径上点的权值是单增序列，显然使用上述做法可以构造。

- $dis(u,c)=w_v-w_u+2x$，前面提到过奇偶性的问题，由于二者奇偶性相同，所以可以表示成此处的形式。此时路径上的点权可以是一个先增后减的序列，显然上述做法可以构造。

时间复杂度 $O(n\log n)$。

### Sol2

树形dp，设 $[l_u,r_u]$ 表示 $u$ 这个点以及其子树内所有点均合法时， $w_u$ 的取值范围。显然有 $[l_u, r_u]=\bigcap_{v \in son_u}[l_v-1,r_v+1]$，注意 $i \in [l_u,r_u]$ 并不是全部合法的，需要去除奇偶性不同的情况。而后从根节点开始向下构造答案即可。

时间复杂度 $O(n)$。

---

### 题解 8：AT2148 木と整数 题解

- 作者：Doveqise（UID 127191）
- 发布时间：2019-03-11 21:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8k5165hu

STL数据结构水过的一道题...  
用bool数组记录一下  
用优先队列维护一下  
下见代码
```cpp
#include<bits/stdc++.h>
#define pa pair<int,int>
#define maxn 100005
using namespace std;
priority_queue<pa>q;
vector<int>v[maxn];
int A,B,a[maxn];
bool used[maxn],has[maxn];
int main(){
	int n;scanf("%d",&n);for(int i=1;i<n;i++){
		scanf("%d%d",&A,&B);
		v[A].push_back(B);
		v[B].push_back(A);}
	int k;scanf("%d",&k);for(int i=0;i<k;i++){
		scanf("%d%d",&A,&B);
		a[A]=B;has[A]=1;q.push(pa(-B,A));}
	while(!q.empty()){
		B=-q.top().first,A=q.top().second;q.pop();
		used[A]=1;for(int i=0;i<(int)v[A].size();i++)
		if(!used[v[A][i]]&&has[v[A][i]]&&a[v[A][i]]!=B+1){puts("No");return 0;}
		else if(!used[v[A][i]]) used[v[A][i]]=1,a[v[A][i]]=B+1,q.push(pa(-B-1,v[A][i])),has[v[A][i]]=1;}
	puts("Yes");
	for(int i=1;i<=n;i++)printf("%d\n",a[i]);
	return 0;
}

```

---

