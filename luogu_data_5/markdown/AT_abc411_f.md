# AT_abc411_f [ABC411F] Contraction

- 难度：提高+/省选−（difficulty=5）
- 标签：并查集, 启发式合并
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc411_f

## 题目描述

给你一个 $N$ 个点、$M$ 条边的无向图 $G_0$，第 $i$ 条边连接结点 $U_i$ 和结点 $V_i$。

高桥有一个图 $G$ 和 $N$ 个棋子，初始时 $G=G_0$，$i$ 号棋子放在结点 $i$。

他要按顺序执行 $Q$ 次操作。第 $i$ 次操作将给出一个边的编号 $X_i$，并执行以下操作：
- 如果棋子 $U_{X_i}$ 和 $V_{X_i}$ 在不同结点上并且这两个结点在 $G$ 中由一条边连接，那么，将 $G$ 中的这条边进行“缩减”得到图 $G'$。如果 $G'$ 中存在重边或自环，将重复的边或自环删除。这条边所连接的两个点上面的所有棋子将被移动到“缩减”操作所创建的新点上。然后 $G\leftarrow G'$。
- 如果两个棋子在相同结点上或者它们所在的两个结点之间没有边，不进行操作。

每次执行操作后，输出图 $G$ 的边数。

- 边的“缩减”：\
边的缩减是对这条边连接的两个点 $u,v$ 进行合并操作。具体地：
  - 创建一个新结点 $w$。
  - 对于 $G$ 的每个结点 $x\ne u$ 且 $x\ne v$，在 $x$ 和 $w$ 之间连边当且仅当 $x$ 在原图中与 $u$ 有连边，或与 $v$ 有连边。
  - 删除 $u,v$ 与和它们两个相连的所有边。

## 输入格式

第一行两个整数 $N,M(2\le N\le 3\times 10^5,1\le M\le 3\times 10^5)$。\
接下来 $M$ 行，每行两个整数 $U_i,V_i(1\le U_i<V_i\le N)$。保证不存在重边。\
接下来一行，一个整数 $Q(1\le Q\le 3\times 10^5)$。\
接下来一行 $Q$ 个整数 $X_1,X_2,\cdots,X_Q(1\le X_i\le M)$。

## 输出格式

输出 $Q$ 行，第 $i$ 行输出一个整数表示执行完第 $i$ 个操作后图 $G$ 的边数。

## 样例

### 样例输入 #1

```text
7 7
1 2
1 3
2 3
1 4
1 5
2 5
6 7
5
1 2 3 1 5
```

### 样例输出 #1

```text
4
3
3
3
2
```

## 提示

**样例解释**

初始时 $G$ 的状态如图。圈内数字表示点上棋子的编号。

![](https://img.atcoder.jp/abc411/9469e5c08fdb8fb3b5da9f88dc121dec.png)

第一次操作我们缩减棋子 $1$ 和棋子 $2$ 所在结点之间的边（左下图）。

操作后，$G$ 如右下图所示，剩余的边数为 $4$。注意自环被删除，重边被一条边代替。

![](https://img.atcoder.jp/abc411/412aba64d94291e89c051b3c547e4c29.png)

第二次操作缩减棋子 $1$ 和棋子 $3$ 所在结点之间的边。

操作后，$G$ 如左下图所示，剩余的边数为 $3$。

第三次操作时，因为棋子 $2$ 和棋子 $3$ 在同一个结点上，所以图 $G$ 不变。剩余的边数为 $3$。

第四次操作时，因为棋子 $1$ 和棋子 $2$ 在同一个结点上，所以图 $G$ 不变。剩余的边数为 $3$。

第五次操作缩减棋子 $1$ 和棋子 $5$ 所在结点之间的边。

操作后，$G$ 如右下图所示，剩余的边数为 $2$。

因此以此输出 $4,3,3,3,2$。

![](https://img.atcoder.jp/abc411/c176efe296aa93c69cfb48c793c8bb64.png)

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：ABC 411 F 启发式合并

- 作者：Dtw_（UID 938933）
- 发布时间：2025-06-23 11:06
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/je5v2dij

## 题意
给你一张 $n$ 个点，$m$ 条边 $u_i$ 连接 $v_i$ 的无向图。

有 $q$ 次操作。每次操作点 $u_{x_i}$ 和 $v_{x_i}$。

当他们满足这个条件时会被合并：

* 他们当前不是同一个点。

合并是指：将他们合并成一个大点，原先与 $u_{x_i}$ 或与 $v_{x_i}$ 相连的点都把原先的边删掉，与新的大点相连。

每次操作后输出当前图上的边数。

$n,m,q\leq 3\times 10^5$。

## Solution
首先考虑合并两个点后答案会有怎样的变化。

记合并前边数为 $m'$，$u_{x_i}$ 和 $v_{x_i}$ 的共同邻居数为 $cnt$，则 $ans = m' - 1 - cnt$。

那么接下来我们考虑如何维护这个共同邻居数。

考虑用并查集来实现合并这个操作。

具体的我们可以对于每个连通块维护一个数据结构来存储当前这个连通块的邻居有哪些。我维护了一个 `unordered_set`。它的插入查找和删除是均摊 $O(1)$ 的。当然也可以用 `set` 或者其他数据结构。

然后合并两个连通块我们暴力枚举其中一个连通块的邻居然后在另一个连通块里找是否有。这样我们就维护出了 $cnt$。那么答案也就有了。

接着考虑当前这个时间复杂度是不对的，但是我们发现可以用启发式合并，那么时间复杂度就对了。是线性对数的。

## Code
```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);

const int N = 1e6 + 10, P = 998244353;

int n, m, q, p[N], u[N], v[N], x[N];
unordered_set<int> e[N];

int fifa(int x) { return p[x] == x ? x : p[x] = fifa(p[x]); }

signed main()
{
    fst
    cin >> n >> m;
    for (int i = 1; i <= n; i++) p[i] = i;
    for (int i = 1; i <= m; i++) cin >> u[i] >> v[i];
    cin >> q;
    for (int i = 1; i <= q; i++) cin >> x[i];
    int tot = m;
    for (int i = 1; i <= m; i++) {
        int x = u[i], y = v[i];
        e[x].insert(y), e[y].insert(x);
    }
    for (int i = 1; i <= q; i++) {
        int idx = x[i], u_ = u[idx], v_ = v[idx];
        int a = fifa(u_), b = fifa(v_);
        if (a == b) {
            cout << tot << '\n';
            continue;
        }
        if (e[a].find(b) == e[a].end()) {
            cout << tot << '\n';
            continue;
        }
        if (e[a].size() < e[b].size()) swap(a, b);
        e[a].erase(b), e[b].erase(a);
        int cnt = 0;
        vector<int> vec(e[b].begin(), e[b].end());
        for (auto x : vec) {
            e[x].erase(b);
            if (e[a].find(x) != e[a].end()) cnt++;
            else e[a].insert(x), e[x].insert(a);
        }
        tot -= (cnt + 1);
        p[b] = a;
        e[b].clear();
        cout << tot << '\n';
    }
    return 0;
}
```

---

### 题解 2：题解：AT_abc411_f [ABC411F] Contraction

- 作者：xuanfeng101（UID 1390034）
- 发布时间：2025-06-23 18:44
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/97hc9or3

## 前言
~~一道远比你想象更暴力的题~~。
## 题解
首先，根据题意模拟的话，不难得出一种做法就是暴力加边删边。但是对于 $N \le 300000$ 肯定时间会爆掉，但是其实正解只不过基于此的几个优化罢了。

首先，我们发现合并完两个点集后，该集合就会成为**一个点**，那么就不难想到用**并查集**维护该集合的代表元素，把所有边都放到它身上。然后，对于这种维护**顶点可达性**的东西，我们直接考虑用一个 set 来维护该代表元素集合连接的点集合。这样的话，我们为了降低合并复杂度就可以再用**启发式合并**，也就是每次将**小集合**合并到**大集合**。合并时间复杂度是 $O(n\log n)$ 的，那么再乘上我们每次操作时候的 set 的 $O(\log n)$，惊奇的发现时间复杂度就是 $O(n\log ^ 2 n)$ 对于此题如此宽松的时间限制轻松就能过。

大体方向确定了，我们再看看具体如何维护。首先每次先判断两个顶点在不在一个集合，在的话就直接输出上次答案，不在的话就遍历**较小集合**，把该集合中的所有与较大集合没有边的点互相加入集合中，最后再把较小集合从所有集合中删掉即可。
## 时间复杂度
$O(n\log ^ 2 n)$
## Code

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 3e5 + 10;
int n, m;
int p[N], cnt;
set<int> s[N];
struct Edge
{
    int u, v;
}e[N];

int find(int x)
{
    if (p[x] != x) p[x] = find(p[x]);
    return p[x];
} 

int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> n >> m;
    cnt = m;
    for (int i = 1; i <= n; i ++ ) p[i] = i;
    for (int i = 1; i <= m; i ++ )
    {
        int a, b;
        cin >> a >> b;
        e[i] = {a, b};
        s[a].insert(b), s[b].insert(a);
    }
    cin >> m;
    while (m -- )
    {
        int x;
        cin >> x;
        int u = e[x].u, v = e[x].v;
        int pa = find(u), pb = find(v);
        if (pa != pb)
        {
            if (s[pa].size() > s[pb].size()) swap(pa, pb);
            for (auto i : s[pa])
            {
                int pc = find(i);
                if (pc != pb) s[pc].erase(pa);
                if (s[pb].count(pc) || pb == pc) cnt -- ;
                else s[pc].insert(pb), s[pb].insert(pc);
            }
            s[pb].erase(pa);
            p[pa] = pb;
        }
        cout << cnt << endl;
    }
    return 0;
}
```

---

### 题解 3：AT_abc411_f [ABC411F] Contraction

- 作者：CloverTree（UID 1399262）
- 发布时间：2026-09-25 14:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/owvsbaza

### 思路

边的“缩减”操作可以看做是将多个点集合合并为一个集合。

考虑使用并查集维护点集合。

被合并的两点对共同的邻居都有一条边，合并后这些边中指向同一个邻居的两条将会删除一条。

两个点之间的连边也会被删除。

设当前简单无向图为 $G=(V,E)$。对任意顶点 $x$，记它的邻居集合为  
$$
N(x)=\{y\in V\mid (x,y)\in E\}.
$$

现在要合并两个不同的顶点 $u,v$（它们之间有一条边，即 $v\in N(u)$ 且 $u\in N(v)$）。合并后得到新顶点 $w$，其邻居集合为  
$$
N(w)=\bigl(N(u)\cup N(v)\bigr)\setminus\{u,v\}.
$$

共同邻居数为  
$$
\text{common}=|N(u)\cap N(v)|.
$$

加上 $u,v$ 之间的边，合并一次导致的边数减少量为  
$$
\Delta E = \text{common} + 1.
$$

合并两个缩点时，采用启发式合并，遍历较小的那个邻接集合，把里面的每个邻居条目移动到大集合里。

启发式合并的性质：每次一个条目从小集合被移动到大集合后，它所在集合的大小至少翻倍。

因此每个条目最多被移动 $\log n $ 次，时间复杂度 $O(m \log n)$。

使用 set 快速判断存在性，代码中用到的 set 操作时间复杂度均为 $O(\log n)$ ，因此合并部分时间复杂度 $O(m \log^2 n)$。

并查集的 find 操作，复杂度 $O(q\cdot\alpha(n))$。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=3e5+10;
int n,m,q,fa[N];
struct edge{int u,v;} e[N];
set<int> g[N];

int find(int u)
	{return fa[u]==u?u:fa[u]=find(fa[u]);}

int main()
{
	cin>>n>>m;
	for(int i=1;i<=n;i++)
		fa[i]=i;
	for(int i=1;i<=m;i++)
	{
		cin>>e[i].u>>e[i].v;
		g[e[i].u].insert(e[i].v);
		g[e[i].v].insert(e[i].u);
	}
	int ans=m;
	cin>>q;
	for(int i=1,x;i<=q;i++)
	{
		cin>>x;
		int u=e[x].u,v=e[x].v;
		int ru=find(u),rv=find(v);
		if(ru==rv)
		{
			cout<<ans<<'\n';
			continue;
		}
		if(g[ru].size()<g[rv].size()) swap(ru,rv);
		
		int common=0;
		for(int to:g[rv])
		{
			if(to==ru) continue;
			if(g[ru].count(to))
				common++;
		}
		ans-=(common+1);
		
		g[ru].erase(rv),g[rv].erase(ru);
		for(int to:g[rv])
		{
			g[to].erase(rv);
			if(!g[ru].count(to))
			{
				g[ru].insert(to);
				g[to].insert(ru);	
			} 
		}
		g[rv].clear();
		fa[rv]=ru;
		
		cout<<ans<<'\n';
	}
	return 0;
}
```

---

### 题解 4：[ABC411F] Contraction

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-04-03 15:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gjocflxr

宝宝题，场切了。

### 思路：

你发现合并相当于什么？找到 $u, v$ 的公共邻居 $w$，删掉 $w$ 到它们的边，添加上 $w \to (u, v)$ 的边，以及其它所有 $\to u/v$ 的边都加到 $(u, v)$ 上来。

你可以看作 $u$ 合并到 $v$ 上去了，所以只需要删除 $w \to u$ 的边与 $u \to v$ 的边，然后将 $u$ 有的边而 $v$ 没有的边转移到 $v$ 上去。

考虑启发式合并即可，每次选择邻居较小的遍历一次，用 `set` 维护，时间复杂度为 $O(n \log^2 n)$。

**注意，删边加边在两边的 `set` 都要加删，别只加单向边了，样例很水。**

### 完整代码：

```cpp
 #include<bits/stdc++.h>
#define lowbit(x) x & (-x)
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define ctz(x) __builtin_ctz(x)
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const int N = 3e5 + 10;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
	  write(x / 10);
	putchar(x % 10 + '0');
}
int n, m, q, x;
int eu[N], ev[N], fa[N];
set<int> S[N];
inline int getfa(int u){
    if(u != fa[u])
      return fa[u] = getfa(fa[u]);
    return u;
}
int main(){
    // open("A.in", "A.out");
    n = read(), m = read();
    // cerr << n << ' ' << m << '\n';
    for(int i = 1; i <= n; ++i)
      fa[i] = i;
    for(int i = 1; i <= m; ++i){
        eu[i] = read(), ev[i] = read();
        // cerr << eu[i] << ' ' << ev[i] << '\n';
        S[eu[i]].insert(ev[i]);
        S[ev[i]].insert(eu[i]);
    }
    q = read();
    // cerr << q << '\n';
    while(q--){
        x = read();
        int u = getfa(eu[x]), v = getfa(ev[x]);
        if(S[u].count(v)){
            if((int)S[u].size() > (int)S[v].size())
              swap(u, v);
            // cerr << u << ' ' << v << '\n';
            // cerr << "neigh of v: ";
            // for(auto p : S[v])
            //   cerr << p << ' ';
            // cerr << '\n';
            for(auto p : S[u]){
                if(S[v].count(p) || p == v)
                  --m;
                else{
                    S[v].insert(p);
                    S[p].insert(v);
                }
                S[p].erase(u);
            }
            S[v].erase(u);
            S[u].clear();
            fa[u] = v;
        }
        write(m);
        putchar('\n');
    }
    return 0;
}
```

---

### 题解 5：题解：AT_abc411_f [ABC411F] Contraction

- 作者：CuteSheep128（UID 553501）
- 发布时间：2025-06-22 10:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lifh087j

不是那么好的启发式合并题。

下面默认 $n,m,q$ 数量级相同。

注意到两点间不存在边就不进行操作是假的，不会有这种情况。

首先用并查集维护棋子合并，但是这样无法维护边数量。

考虑两点合并时，把度数较小的点的边全部加到大点上，并统计答案，用启发式合并的方法可以证明加边次数只有 $O(n\log n)$。

但我用了 set，实际上是 $O(n\log ^2n)$

~~但是这样题解好短，如果管理不给过咋办。~~

补个证明吧：

考虑一条边会参与合并几遍。

由于这条边在较小的点上，所以每合并一次它所在一个点的度数会是原来的两倍以上。

最多有 $n$ 条边，所以每条边最多只会被加 $O(\log n)$ 次，也就是 $O(n\log n)$。

---

### 题解 6：题解：AT_abc411_f [ABC411F] Contraction

- 作者：uou203（UID 1280919）
- 发布时间：2026-10-18 10:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bs3rhjmh

设 $f_i$ 为棋子 $i$ 当前所在的图结点。

观察合并边 $(u,v)$，即合并 $f_u$ 和 $f_v$ 两点后的变化：

![](https://cdn.luogu.com.cn/upload/image_hosting/lt722ai1.webp)

- 删除边 $(f_u,f_v)$。
- 对于 $f_u$ 和 $f_v$ 的公共邻居 $w$，删除边 $(f_v,w)$。
- 将 $f_v$ 的其他邻居（非与 $f_u$ 的公共邻居）$w$ 连接至 $f_u$，并同步删除 $(f_v,w)$。

则剩余边数为 $m'-1-c$，其中 $m'$ 为操作前的总边数，$c$ 为公共邻居个数。

接下来，需要维护 $f_u$ 与 $f_v$ 的共同邻居数，直接用 `set` 记录每个 $f_i$ 的邻居集合即可。

为了减小时间复杂度，使用启发式合并，则每个点最多被移动 $\log n$ 次。

于是，合并操作的时间复杂度为 $O(m \log^2 n)$。

注意到，只要 $f_u \ne f_v$，两点之间就一定有边，无需再检查。

因此，最终的时间复杂度为 $O(m \log^2 n+q \cdot \alpha(n))$。

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N=3e5+5;
int n,m,q;
set<int> adj[N];
struct Edge{
	int u,v;
};
vector<Edge> edge;

int res;
int fa[N],sz[N];

int find(int x){
	if(x==fa[x]) return x;
	return fa[x]=find(fa[x]);
}

void merge(int u,int v){
	int fu=find(u);
	int fv=find(v);
	if(fu==fv) return;
	if(adj[fu].size()>adj[fv].size()) swap(fu,fv);
	adj[fu].erase(fv);
	adj[fv].erase(fu);
	res--;
	for(int w:adj[fu]){
		int fw=find(w);
		if(fw==fv) continue;
		adj[fw].erase(fu);
		if(adj[fw].count(fv)) res--;
		else{
			adj[fw].insert(fv);
			adj[fv].insert(fw);
		}
	}
	adj[fu].clear();
	fa[fu]=fv;
}

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	
	cin >> n >> m;
	
	res=m;
	for(int i=1;i<=n;i++){
		fa[i]=i;
		sz[i]=1;
	}
	
	while(m--){
		int u,v;
		cin >> u >> v;
		adj[u].insert(v);
		adj[v].insert(u);
		edge.push_back({u,v});
	}
	
	cin >> q;
	while(q--){
		int x;
		cin >> x;
		
		int u=edge[x-1].u;
		int v=edge[x-1].v;
		merge(u,v);
		
		cout << res << "\n";
	}
	return 0;
}
```

---

### 题解 7：AT_abc411_f [ABC411F] Contraction

- 作者：ThomasNO1（UID 1224955）
- 发布时间：2025-06-23 21:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zfvhmax7

## Problem
https://atcoder.jp/contests/abc411/tasks/abc411_f
## Solution
实际上直接模拟就行了。

用并查集维护每个点所在的集合，如果 $u$ 和 $v$ 在同一个集合里，直接输出 $m$，否则不断删除连接 $v$ 的边，并把这些边连接 $u$，最后把 $v$ 连接到 $u$ 后面就行了。
```cpp
#include<bits/stdc++.h>
#define PII pair<int,int>
using namespace std;
const int MAXN = 1e6 + 8;
int n,m,q,fa[MAXN],sze[MAXN];
PII E[MAXN];
set<int> g[MAXN];
int find(int u){
	if(u == fa[u]) return u;
	return fa[u] = find(fa[u]);
}
int main(){
	cin >> n >> m;
	for(int i = 1;i <= n;i++){//初始化
		fa[i] = i;
		sze[i] = 1;
	}
	for(int i = 1;i <= m;i++){
		int u,v;cin >> u >> v;
		E[i] = {u,v};
		g[u].insert(v);
		g[v].insert(u);
	}
	cin >> q;
	while(q--){
		int id;cin >> id;
		int u = E[id].first,v = E[id].second;
		int U = find(u),V = find(v);
		if(U == V){
			cout << m << "\n";
			continue;
		}
		if(sze[U] < sze[V])//为了方便操作
			swap(U,V);
		for(auto w : g[V]){
			g[w].erase(V);
			m--;
			if(w != U && !g[w].count(U)){
				g[U].insert(w);
				g[w].insert(U);
				m++;
			}
		}
		sze[U] += sze[V];//连接U和V
		fa[V] = U;
		g[V].clear();//别忘了清空
		cout << m << "\n";
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc411_f [ABC411F] Contraction

- 作者：__Allen_123__（UID 710031）
- 发布时间：2025-09-06 21:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cybbnv3d

这是蓝？？

> 给定一个简单无向图，每次操作给定一条边，如果 $u_i$ 号点和 $v_i$ 号点被一条边连接，则把这两个点合并成一个点。求每次操作后图剩余的边数。

只有合并操作，很容易想到并查集。对于每个点判断对应边是否存在，判掉不能合并的情况；如果能合并则进行一次合并并修改边数。但是修改边数的操作需要遍历两个点的邻接边数组，在极端情况下会达到 $O(qm)$ 复杂度。

考虑启发式合并，即把含点数较小的块合并到较大的块里，复杂度优化为 $O(q+m)$（如不考虑并查集复杂度）。此时答案更新可以记录所有邻接边数发生了变化的点，在更新后进行相应修改即可。做完了。

[Code](https://atcoder.jp/contests/abc411/submissions/69080346)。

---

### 题解 9：题解：AT_abc411_f [ABC411F] Contraction

- 作者：P2441M（UID 1063026）
- 发布时间：2025-06-22 13:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ye9vsqlc

## 题意

给定一个 $n$ 个点 $m$ 条边的无向图，第 $i$ 条边为 $(u_i,v_i)$。有 $n$ 枚棋子，初始时第 $i$ 枚棋子放在点 $i$ 上。有 $q$ 次操作，每次操作给出 $x$，若第 $u_x$ 枚棋子和第 $v_x$ 枚棋子处在不同的两点 $a,b$ 上，则将点 $a,b$ 合并成一个点，然后删去自环，重边合并为 $1$ 条边。每次操作后求新图中的边数。$2\leq n\leq 3\times 10^5$，$1\leq m,q\leq 3\times 10^5$。

## 题解

赛后看发现是简单题，但是某个唐诗赛时调 E 调了半天，没时间做 F 了。

对每个点 $i$ 开一个 `set`，维护与它相邻的点集 $s_i$（包括它自己），令 $sz_i=|s_i|$。用并查集维护每一枚棋子在哪个点上。

合并棋子 $a,b$ 时，用并查集找到对应的点 $u,v$，钦定 $sz_u<sz_v$，把 $s_u$ 向 $s_v$ 合并，记此时 $sz_v'=|s_v|$，那么边数减少 $sz_u+sz_v-1-sz_v'$。

然后遍历 $s_u$ 中的每个点 $x$，从 $s_x$ 中删除 $u$ 再插入 $v$。

最后在并查集中连接 $u,v$ 即可。

由于我们做了启发式合并，时间复杂度是 $\mathcal{O}((n+q)\log^2n)$ 的。

## 代码

```cpp
#include <iostream>
#include <set>

using namespace std;

#define lowbit(x) ((x) & -(x))
#define chk_min(x, v) (x) = min((x), (v))
#define chk_max(x, v) (x) = max((x), (v))
typedef long long ll;
typedef pair<int, int> pii;
const int N = 3e5 + 5;

int n, m, q, ans, u[N], v[N];
set<int> p[N];

struct DSU {
	int fa[N];
	inline void init() { for (int i = 1; i <= n; ++i) fa[i] = i; }
	inline int find(int x) { return x == fa[x] ? x : fa[x] = find(fa[x]); }
	inline void unite(int x, int y) { fa[find(x)] = find(y); }
} d;

int main() {
    ios::sync_with_stdio(0), cin.tie(0);
    cin >> n >> m, ans = m, d.init();
    for (int i = 1; i <= n; ++i) p[i].insert(i);
    for (int i = 1; i <= m; ++i) cin >> u[i] >> v[i], p[u[i]].insert(v[i]), p[v[i]].insert(u[i]);
    cin >> q;
    while (q--) {
    	int num; cin >> num;
    	int x = d.find(u[num]), y = d.find(v[num]);
    	if (x != y) {
	    	if (p[x].size() > p[y].size()) swap(x, y);
	    	int sz = p[x].size() + p[y].size();
	    	for (int v : p[x]) p[y].insert(v);
	    	ans -= sz - p[y].size() - 1;
	    	p[x].erase(x);
	    	for (int v : p[x]) p[v].erase(x), p[v].insert(y);
	    	d.fa[x] = y;
	    }
    	cout << ans << '\n';
    }
    return 0;
}
```

---

### 题解 10：AT abc411 F - Contraction 题解

- 作者：Rosabel（UID 1367429）
- 发布时间：2025-06-22 11:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qm9b67sy

似乎只能用启发式合并做是吗？还是用根号分治也能做？没细想，如果可以记得私信我。

启发式合并板子题。令 $sum_u$ 为与 $u$ 直接相连的节点个数。每次合并 $u$ 和 $v$ 时令 $sum_u\ge sum_v$，使每次复杂度与 $sum_v$ 相关而与 $sum_u$ 无关，那么对于启发式合并部分的复杂度即为 $\Theta(n\log n)$。可以参考 oi.wiki 上的树上启发式合并的证明（合并时形成的操作树就是树上启发式合并）。

具体实现的时候用并查集维护节点合并状态，set 维护节点连边状态。然后实现的时候记得注意在改变 set 信息的时候需要做到修改完整。

```cpp
void merge(int x,int y){
    fa[y]=x;
    s[x].erase(y);// 记得两个元素要互删
    s[y].erase(x);
    --res;// 删去了 x <==> y 这条边
    res-=s[x].size(),res-=s[y].size();// 算增量 step 1 减去原有量
    for(auto v:s[y]){
        v=Find(v);
        s[x].insert(v);// 将 set_y 的元素移到 set_x 里
        if(!s[v].count(x))s[v].insert(x);// 注意此时枚举元素侧的 set 信息也要更改！
        s[v].erase(y);
    }
    s[y].clear();
    res+=s[x].size();// 算增量 step 2 加上改变后的量
}
```

---

### 题解 11：题解：AT_abc411_f [ABC411F] Contraction

- 作者：czhusi（UID 1050375）
- 发布时间：2025-06-25 20:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d7c3wf9y

# 思路

可以发现在任何询问时，棋⼦ $u_{x_i}，v_{x_i}$ 要么是相邻的点，要么被缩在一个点中，又可以发现两个棋子之间都有相连。因此收缩边时可以使用并查集维护棋子所在的点。

然后需要处理收缩边时出现的重边和自环的情况。就可以使用 `set` 维护每个点的连接出去的边，并用启发式合
并优化收缩边操作，由边数少的点合并进边数多的点。


# 时间复杂度

并查集总时间复杂度 $O(N\log N)$。

启发式合并总时间复杂度 $O(M\log M\log N)$。

总时间复杂度 $O(N\log N + M\log M \log N)$。

# 代码

```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

#define int ll

const int N = 3e5 + 10;

int n, m, q, ans, u[N], v[N], fa[N];

set<int> s[N];

int Find(int x){
  return fa[x] == x ? x : fa[x] = Find(fa[x]);
}

void M(int x, int y){
  if(s[x].size() < s[y].size()){
    swap(x, y);
  }
  fa[y] = x;
  for(int i : s[y]){
    s[i].erase(y);
    ans--;
    if(i != x && !s[x].count(i)){
      ans++;
      s[x].insert(i);
      s[i].insert(x);
    }
  }
  s[y].clear();
  s[x].erase(y);
}

signed main(){
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> ans;
  for(int i = 1; i <= ans; i++){
    cin >> u[i] >> v[i];
    s[u[i]].insert(v[i]);
    s[v[i]].insert(u[i]);
  }
  iota(fa + 1, fa + n + 1, 1);
  cin >> q;
  while(q--){
    int x;
    cin >> x;
    int xx = Find(u[x]), yy = Find(v[x]);
    if(xx != yy){
      M(xx, yy);
    }
    cout << ans << '\n';
  }
  return 0;
}
```

---

### 题解 12：题解：AT_abc411_f [ABC411F] Contraction

- 作者：Engulf（UID 482728）
- 发布时间：2025-07-06 17:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6r5jjo5i

对每个结点 $i$ 都用 set 维护与 $i$ 相连的点的集合 $I$，下文中用对应大写字母表示对应节点的集合。

假设现在要合并节点 $u, v$，不妨假设将 $v$ 并到 $u$ 上。

按照题目的定义，遍历 $V$ 中每一个元素 $y$，将 $y$ 插入 $U$ 中，将 $u$ 插入 $Y$ 中，并把 $v$ 从 $Y$ 中移除。现在 $v$ 和 $u$ 相当于同一个节点，使用并查集维护这种代表元关系。记合并后的 $u$ 的集合为 $U'$。

在这个过程中动态维护答案，记原来有 $m$ 条边，将原本的 $u, v$ 的边都删掉，减去了 $|U| + |V| - 1$ 条边（因为 $u - v$ 这条边重复算了），再加上新节点的边数，也就是 $|U'|$。

综上，新的边数 $m' = m - (|U| + |V| - 1) + |U'|$。

暴力合并的时间复杂度是 $O(n^2\log n)$ 的，不妨使用启发式合并，每次将小集合合并到大集合上，优化至 $O(n\log^2 n)$。没管并查集。

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using pii = pair<int, int>;

#ifdef ONLINE_JUDGE
#define debug(...) 0
#else
#define debug(...) fprintf(stderr, __VA_ARGS__), fflush(stderr)
#endif

const int N = 3e5 + 5;

int n, m;

int a[N], b[N];

int fa[N];
int find(int x) {return fa[x] == x ? x : fa[x] = find(fa[x]);}
set<int> st[N];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m;
    for (int i = 1; i <= n; i++) fa[i] = i;
    for (int i = 1; i <= m; i++) {
        cin >> a[i] >> b[i];
        st[a[i]].insert(b[i]);
        st[b[i]].insert(a[i]);
    }

    int ans = m;
    int q;
    cin >> q;
    while (q--) {
        int x;
        cin >> x;
        int u = a[x], v = b[x];
        u = find(u), v = find(v);
        if (u == v || !st[u].count(v)) goto prt;
        if (st[u].size() < st[v].size()) swap(u, v);
        ans -= st[u].size() + st[v].size() - 1;
        for (auto y : st[v]) {
            if (y != u) st[u].insert(y), st[y].insert(u);
            st[y].erase(v);
        }
        ans += st[u].size();
        fa[v] = u;
        prt:
        cout << ans << "\n";
    }
    return 0;
}
```

---

### 题解 13：题解：AT_abc411_f [ABC411F] Contraction

- 作者：anke2017（UID 1076971）
- 发布时间：2025-06-23 07:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p47i62mp

## Something interesting

> 我确信一眼瞪出了 F，可惜时间太少，写不了。

## 正题

考虑维护所有碎片当前的位置。这一点可以用并查集维护（只有合并节点的操作）。

但是如何维护合并点上的边的操作呢？

对于合并为一个点的操作，考虑维护操作后这个点的连边情况。由于边数有限，可以用 `set` 维护边，并快速查询出有没有某条边。

但是怎么在合并点的同时维护边呢？此时答案已经呼之欲出：启发式合并！

我们可以在合并时，把边少的节点合并到边多的节点（对于上面的并查集，选择哪个并到另外一边都是可以维护的），这样就可以以低复杂度（$O(m\log_2^2{m})$）来维护所有合并操作了。

证明：

对于每条边，它被合并，当且仅当欲加入的新集合比原来的集合大。这样，每被合并一次，它所在的集合大小至少大一倍。所以最多进行了 $O(m\log_2{m})$ 次操作，再乘上 `set` 复杂度，总复杂度为 $O(m\log_2^2{m})$。

如果换成 `unordered_set`，复杂度还能降低一个 `log`，但是没有必要（其实是我不想写，反正不会被卡常）。

代码咕了。

---

