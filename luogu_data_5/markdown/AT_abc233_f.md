# AT_abc233_f [ABC233F] Swap and Sort

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc233_f

## 题目描述

有一个长度为 $N$ 的排列 $P=(P_1,P_2,\ldots,P_N)$，它是 $1,2,\ldots,N$ 的一个排列。

你可以进行 $M$ 种不同的操作，第 $i$ 种操作是“交换 $P$ 的第 $a_i$ 个元素和第 $b_i$ 个元素”。

你可以按照任意顺序，最多进行 $5\times 10^5$ 次操作。请判断是否可以将 $P$ 排成升序。

如果可以，请给出一种操作序列。如果不可以，请说明无法做到。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $P_1$ $P_2$ $\ldots$ $P_N$ $M$ $a_1$ $b_1$ $a_2$ $b_2$ $\vdots$ $a_M$ $b_M$

## 输出格式

如果可以将 $P$ 排成升序，请按以下格式输出：

> $K$ $c_1$ $c_2$ $\ldots$ $c_K$

其中，$K$ 表示操作次数，$c_i\ (1\leq i \leq K)$ 表示第 $i$ 次执行的是第 $c_i$ 种操作。  
请注意，必须满足 $0\leq K \leq 5\times 10^5$。

如果无法将 $P$ 排成升序，请输出 `-1`。

## 样例

### 样例输入 #1

```text
6
5 3 2 4 6 1
4
1 5
5 6
1 2
2 3
```

### 样例输出 #1

```text
3
4 2 1
```

### 样例输入 #2

```text
5
3 4 1 2 5
2
1 3
2 5
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
4
1 2 3 4
6
1 2
1 3
1 4
2 3
2 4
3 4
```

### 样例输出 #3

```text
0
```

## 提示

### 限制条件

- $2\leq N \leq 1000$
- $P$ 是 $1,2,\ldots,N$ 的一个排列
- $1\leq M \leq \min(2\times 10^5,\ \frac{N(N-1)}{2})$
- $1\leq a_i < b_i \leq N$
- 若 $i\neq j$，则 $(a_i,b_i)\neq (a_j,b_j)$
- 输入中的所有值均为整数

### 样例解释 1

$P$ 变化过程如下：$(5,3,2,4,6,1)\to(5,2,3,4,6,1)\to(5,2,3,4,1,6)\to(1,2,3,4,5,6)$。

### 样例解释 2

无法将 $P$ 排成升序。

### 样例解释 3

初始时 $P$ 可能已经是升序排列。此外，像下面这样的答案也是正确的：
```
4 5 5 5 5
```
注意，不要求操作次数最少。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc233_f [ABC233F] Swap and Sort

- 作者：stripe_python（UID 928879）
- 发布时间：2026-12-28 19:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wvadtrrz

> 给定 $1\sim n$ 的排列 $p$ 以及 $m$ 个操作，第 $i$ 个操作交换 $p$ 的 $a_i$ 和 $b_i$ 位置，操作可以任意多次使用。
>
> 在 $5 \times 10^5$ 次操作内将 $p$ 升序排列，或报告无解。
>
> $n \le 10^3$，$m \le 2\times 10^5$，2 秒，1024 MB。

连边 $a_i \leftrightarrow b_i$。我们猜测，同一个连通块内的数可以任意排列，则只要逐块给出构造。若 $i$ 与 $p_i$ 不同块就无解。

考察极端情形，这时连通块形成一棵树。我们自底向上剥叶子，让目标数字移动到叶节点，至多操作 $\binom{n}{2}$ 次。对于一般情形，任意拉出一棵生成树即可。

```cpp line-numbers
const int N = 2e5 + 5;
int n, m, p[N], q[N];
pair<int, int> a[N];
vector<pair<int, int>> e[N];
vector<int> op;
bool ok=1, ont[N], vis[N];

void F(int i) {
    auto [u, v] = a[i]; op.pb(i);
    swap(q[p[u]], q[p[v]]), swap(p[u], p[v]);
}

void trans(int s, int t) {
    if (s == t) return;
    vector<int> p;
    fill(vis+1, vis+n+1, 0);
    auto dfs = [&](auto&& dfs, int u) -> bool {
        if (u == t) return true;
        vis[u] = true;
        for (auto [v, id] : e[u]) if (ont[id] && !vis[v]) {
            p.pb(id);
            if (dfs(dfs, v)) return true;
            p.pop_back();
        }
        return false;
    };
    if (!dfs(dfs, s)) return ok=0, void();
    for (int i : p) F(i);
}
void dfs1(int u) {
    vis[u] = true;
    for (auto [v, id] : e[u]) 
        if (!vis[v]) ont[id] = 1, dfs1(v);
}
void dfs2(int u, int fa) {
    for (auto [v, id] : e[u]) if (ont[id] && v != fa) dfs2(v, u);
    trans(q[u], u);
}

void _main() {
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> p[i], q[p[i]] = i;
    cin >> m;
    for (int i = 1, u, v; i <= m; i++) {
        cin >> u >> v, a[i] = {u, v};
        e[u].pb(v, i), e[v].pb(u, i);
    }
    vector<int> rt;
    for (int i = 1; i <= n; i++) 
        if (!vis[i]) dfs1(i), rt.pb(i);
    for (int i : rt) dfs2(i, -1);
    if (!ok) return cout << -1, void();
    cout << op.size() << '\n';
    for (int i : op) cout << i << ' ';
}
```

---

### 题解 2：[题解]AT_abc233_f [ABC233F] Swap and Sort

- 作者：WaterSun（UID 383395）
- 发布时间：2024-06-12 18:54
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/d0lbndkt

[更好的阅读体验](https://watersun.top/%5B%E9%A2%98%E8%A7%A3%5DAT_abc233_f%20%5BABC233F%5D%20Swap%20and%20Sort/)

# 思路

一眼可以把两个可以交换的数之间建一条边，显然在一个连通块里面的元素可以**两两之间**交换。

由于是排列，每一个元素 $i$ 最终的位置是 $i$。

考虑将元素从小到大放置，令 $ad_i$ 表示当前 $i$ 元素的位置。

现在我们想让 $i$ 换到 $i$ 位置上，并且想使用最小的步数（因为有 $5 \times 10^5$ 的限制），那么在图上找到 $i$ 到 $ad_i$ 的最短路即可。

需要注意的是，我们让 $i$ 换到 $i$ 位置后，需要将它们在图之中的点换回去。

# Code

```cpp
#include <bits/stdc++.h>
#define fst first
#define snd second
#define re register

using namespace std;

typedef pair<int,int> pii;
const int N = 2e5 + 10,M = 1010,inf = 1e9 + 10;
int n,m;
int ty[M][M],p[N],ad[N],d[N];
pii arr[N];
bool vis[N];
vector<int> ans,g[N];

inline int read(){
    int r = 0,w = 1;
    char c = getchar();
    while (c < '0' || c > '9'){
        if (c == '-') w = -1;
        c = getchar();
    }
    while (c >= '0' && c <= '9'){
        r = (r << 3) + (r << 1) + (c ^ 48);
        c = getchar();
    }
    return r * w;
}

inline void bfs(int s){
    fill(d + 1,d + n + 1,inf);
    fill(vis + 1,vis + n + 1,false);
    queue<int> q;
    q.push(s); vis[s] = true;
    while (!q.empty()){
        int u = q.front(); q.pop();
        for (int v:g[u]){
            if (vis[v]) continue;
            d[v] = d[u] + 1;
            vis[v] = true; q.push(v);
        }
    }
}

int main(){
    n = read();
    for (re int i = 1;i <= n;i++) ad[p[i] = read()] = i;
    m = read();
    for (re int i = 1;i <= m;i++){
        int a,b; a = read(),b = read();
        g[a].push_back(b); g[b].push_back(a);
        arr[i] = {a,b}; ty[a][b] = ty[b][a] = i;
    }
    for (re int i = 1;i <= n;i++){
        if (i == ad[i]) continue;
        bfs(i);
        if (d[ad[i]] == inf) return puts("-1"),0;
        int u = ad[i];
        vector<int> t;
        while (u != i){
            for (int v:g[u]){
                if (d[v] + 1 == d[u]){
                    swap(p[u],p[v]);
                    t.push_back(ty[u][v]);
                    ans.push_back(ty[u][v]);
                    u = v; break;
                }
            }
        }
        if (t.size() >= 2){
            for (re int j = t.size() - 2;~j;j--){
                int x = t[j];
                swap(p[arr[x].fst],p[arr[x].snd]);
                ans.push_back(x);
            }
        }
        for (re int j = 1;j <= n;j++) ad[p[j]] = j;
    }
    if (ans.size() > 5e5) puts("-1");
    else{
        printf("%d\n",ans.size());
        for (int x:ans) printf("%d ",x);
    }
    return 0;
}
```

---

### 题解 3：题解：AT_abc233_f [ABC233F] Swap and Sort

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-13 05:07
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/peleg37x

每个操作 $(u, v)$ 相当于从 $u$ 到 $v$ 连了一条无向边。

如果某个位置 $x$ 上有一个数字 $y$，那么 $y$ 一定要最终从 $x$ 位置换到 $y$ 位置。如果 $x, y$ 不在同一个联通块中就寄了，无解。

如果在的话，我们找一下最短路，一路把 $y$ 换过去即可。

但这样还会交换其他点的位置，会造成影响。为了消除这个影响，我们还需要把 $y$ 原来的东西换回到 $x$ 位置。

举个例子，我们一路换过去的路径长这样：

$n, 2, 3, 4, \cdots, n - 2, n - 1, 1$

我们想把 $1$ 换到第一个位置，一路换过去之后会变成：

$1, n, 2, 3, 4, \cdots, n - 2, n - 1$

然后我们要把原本在第一个位置上的 $n$ 换到原本 $1$ 的位置，变成：

$1, 2, 3, 4, \cdots, n - 2, n - 1, n$

就这样。

我们只要把 $1 \sim n$ 的数都换到它该在的位置即可。

显然这样很好构造方案，可问题是构造出来的方案会不会超过 $5 \times 10^5$ 呢？

答案是会的，考虑构造一组这样的数据：

```
8 7 5 6 1 2 3 4
```

其中只能交换两两相邻的数。

我们先把 $1 \sim 4$ 换到位置上：

```
1 2 3 4 8 7 5 6
```

然后把 $5 \sim 6$ 换到位置上：

```
1 2 3 4 5 6 8 7
```

最后把 $7$ 换到位置上：

```
1 2 3 4 5 6 7 8
```

不难发现，最后一共交换了 $35$ 次，这个数超过了 $\dfrac{n^2}{2} = 32$。

实际上，用类似的构造，在 $n = 960$ 的时候可以将答案卡到 $613421$，这个数超过了 $5 \times 10^5$。

有没有办法挽救一下呢？

考虑到按照 $1 \sim n$ 的顺序换会被构造的数据卡掉，那么只要我不按照 $1 \sim n$ 的顺序换，就很难被卡了。

我们可以 `shuffle` 一个交换的序列，然后按照这个序列的顺序交换即可，这样被卡掉的几率就大大降低了。

如果还是被卡了，我们就再 `shuffle` 一次，直到不被卡为止。

[code](https://atcoder.jp/contests/abc233/submissions/59720230)

---

### 题解 4：题解：AT_abc233_f [ABC233F] Swap and Sort

- 作者：kkxacj（UID 704089）
- 发布时间：2024-07-14 18:32
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/qmb96icm

目前看上去应该没问题，如果有 `hack` 可以私信联系我。
#### 思路

$m$ 种操作可以理解为 $m$ 条无向边，记 $id_i$ 表示第 $i$ 个数在给出的序列中实际在的位置，如果 $id_i$ 和 $i$ 不在一个连通块里，那么一定无解。

否则对于每一个数看 $id_i$ 与 $i$ 是否相等，不相等就跑一遍最短路，记录一下用了哪些边，具体的就是在求最短路是记录是由哪个点转过来的以及转过来用了那条边，然后以从 $id_i$ 到 $i$ 的顺序加入答案序列。

考虑枚举 $i$ 表示前 $i-1$ 的数都排好了，开始排第 $i$ 个，若 $i$ 到 $id_i$ 的最短路有前 $i-1$ 个的数，则需要在跑完后需要把这条路径其他点放回去，否则若路径上 $j = id_j$ 的个数比其他更多，也需要把这条路径其他点放回去，即按从 $id_i$ 到 $i$ 的顺序交换，但不换与 $i$ 相邻的点，会发现**只改变了 $i$ 和 $id_i$ 的值**，否则不放。

**code**
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
namespace IO
{
	template<typename T>
	void read(T &_x){_x=0;int _f=1;char ch=getchar();while(!isdigit(ch)) _f=(ch=='-'?-1:_f),ch=getchar();while(isdigit(ch)) _x=_x*10+(ch^48),ch=getchar();_x*=_f;}
	template<typename T,typename... Args>
	void read(T &_x,Args&...others){Read(_x);Read(others...);}
	const int BUF=20000000;char buf[BUF],top,stk[32];int plen;
	#define pc(x) buf[plen++]=x
	#define flush(); fwrite(buf,1,plen,stdout),plen=0;
	template<typename T>inline void print(T x){if(!x){pc(48);return;}if(x<0) x=-x,pc('-');for(;x;x/=10) stk[++top]=48+x%10;while(top) pc(stk[top--]);}
}
using namespace IO;
int n,m,a[10010],x,y,ok,ok1,xt[500010],yt[500010],v[10010],f[10010],id[200010],st[500010],cnt,bj[1010],bj1[1010],bj2[1010],cnt1,f1[10010];
vector<int>w[10010];
vector<int>w1[10010];
priority_queue<pair<int,int> > q;
inline int find(int x)
{
	if(f[x] == x) return x;
	return f[x] = find(f[x]);
}
inline void bfs(int x)
{
	while(!q.empty())
	{
		y = q.top().second;
		q.pop();
		v[y] = 0;
		for(int i = 0;i < w[y].size();i++)
		{
			if(bj[w[y][i]] == 1e16 || bj[w[y][i]] > bj[y]+1) 
			{
				bj[w[y][i]] = bj[y] + 1,bj1[w[y][i]] = y,bj2[w[y][i]] = w1[y][i];
				if(!v[w[y][i]]) 
				{
					q.push(make_pair(-bj[w[y][i]],w[y][i]));
					v[w[y][i]] = 1;
				}
			}
		}
	}
	return;
}
signed main()
{
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	read(n);
	for(int i = 1;i <= n;i++) read(a[i]),f[i] = i,id[a[i]] = i;
	read(m);
	for(int i = 1;i <= m;i++) read(x),read(y),xt[i] = x,yt[i] = y,f[find(x)] = find(y),w[x].push_back(y),w[y].push_back(x),w1[x].push_back(i),w1[y].push_back(i);
	for(int i = 1;i <= n;i++)
		if(find(i) != find(id[i])) 
		{
			print(-1);
			flush();
			return 0;
		}//每次执行前保证前i-1个排好序 
		for(int i = 1;i <= n;i++)
			if(i != id[i])
			{
				for(int j = 1;j <= n;j++) v[j] = bj1[j] = bj2[j] = 0,bj[j] = 1e16; 
				bj[id[i]] = 0,q.push(make_pair(0,id[i]));
				bfs(id[i]);
				cnt1 = 0,y = i; ok = ok1 = 0;
				while(y != id[i])
				{
					if(id[y] == a[y] && id[y] < i) ok += n;//若有<i的点则一定要换回去 
					else if(id[y] == a[y]) ok++;
					else ok1++;//记录 
					f1[++cnt1] = bj2[y];
					y = bj1[y];
				}
				for(int j = cnt1;j >= 1;j--)
				{
					st[++cnt] = f1[j];
					swap(id[a[xt[f1[j]]]],id[a[yt[f1[j]]]]);
					swap(a[xt[f1[j]]],a[yt[f1[j]]]);
				}
				if(ok > ok1)//看是否将路径上其他点放回原位 
				{
					for(int j = 2;j <= cnt1;j++)
					{
						st[++cnt] = f1[j];
						swap(id[a[xt[f1[j]]]],id[a[yt[f1[j]]]]);
						swap(a[xt[f1[j]]],a[yt[f1[j]]]);
					}
				}
			}
	print(cnt),pc('\n');
	for(int i = 1;i <= cnt;i++) print(st[i]),pc(' ');
	flush();
	return 0;

```

---

### 题解 5：题解：AT_abc233_f [ABC233F] Swap and Sort

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-11-06 11:27
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3hxw8vqv

题解区做法好像全部都非人了，来个正常人类的构造办法。乱搞的全部都是作弊的！！11

---

交换的两个点连个边，于是可以变成说对每个点找一个路径然后一路交换到目标点上。

注意到 $5\times 10^5$ 是给 $\frac{n(n-1)}2$ 次操作过的，容易想到去逐个确定点然后换到目标点上，然后接着直接把这个点删掉就可以了，强行要求其不参与后续交换。

但是你注意到点删掉可能会导致后续操作不合法？

考虑合法依赖的是什么，就是要求任意点对起始点和终点在同一个连通块里，那你删点合法当且仅当删掉这个点不破坏连通性。

直接对着复杂的图，好像很难判断，但是不妨把整个图退化成一个森林来做。

那你发现实际上叶子一定是可以合法删掉的点，于是就做完了，直接构造复杂度 $O(n^2)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
int a[1005];
vector<pair<int,int>>ve[1005];
int fa[1005];
int find(int x){
    return x==fa[x]?x:fa[x]=find(fa[x]);
}
int d[1005];
int f[1005];
vector<int>ans;
vector<int>ret;
bool dfs(int x,int fa,int ed,int ty){
    if(x==ed){
        if(ty!=-1)
        ans.push_back(ty);
        return 1;
    }
    for(auto i:ve[x])
    if(i.first!=fa&&dfs(i.first,x,ed,i.second)){
        if(ty!=-1)
        ans.push_back(ty);
        return 1;
    }
    return 0;
}
int A[200005],B[200005];
int main(){
    int n;
    cin>>n;
    for(int i=1;i<=n;i++)
    cin>>a[i],fa[i]=i,f[a[i]]=i;
    int m;
    cin>>m;
    for(int i=1;i<=m;i++){
        int u,v;
        cin>>u>>v;
        if(find(u)==find(v))continue;
        ve[u].push_back({v,i});
        ve[v].push_back({u,i});
        fa[find(u)]=find(v);
        d[u]++;
        d[v]++;
        A[i]=u,B[i]=v;
    }
    for(int i=1;i<=n;i++)
    if(find(i)!=find(a[i])){
        cout<<-1;
        return 0;
    }
    queue<int>q;
    for(int i=1;i<=n;i++)
    if(d[i]==1)q.push(i);
    while(!q.empty()){
        int x=q.front();
        q.pop();
        ans.clear();
        dfs(f[x],0,x,-1);
        reverse(ans.begin(),ans.end());
        ret.insert(ret.end(),ans.begin(),ans.end());
        for(int i:ans){
            int x=A[i],fa=B[i];
            swap(a[x],a[fa]),swap(f[a[x]],f[a[fa]]);
        }
        for(auto i:ve[x]){
            d[i.first]--;
            if(d[i.first]==1)q.push(i.first);
        }
    }
    cout<<ret.size()<<'\n';
    for(int i:ret)cout<<i<<' ';
    return 0;
}
// いっそ僕のすべてを洗い流してくれよ
// この世界には似合わない
// 惨めで醜いこんな僕なんて
// 降りしきる雨は僕を嗤うだけ
// 心に刺さった棘は抜けないままに
// ただ夜は更けていく
```

---

### 题解 6：题解：AT_abc233_f [ABC233F] Swap and Sort

- 作者：rubbishZZZ（UID 1257598）
- 发布时间：2025-08-13 14:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fzx3sojz

## ABC233F



### 题意：

- 给定排列 $p_{1\sim n}$，有 $m$ 种操作，第 $i$ 个操作形如交换 $(u_i,v_i)$。你要构造一组方案复原 $p$。

  $n\leq 1000$，操作次数 $\leq 500000$。



### 解法：

- 我们将 $(u_i,v_i)$ 看成一个连边，则联通块内的数都是可以任意交换的。

  对于一个联通块，我们只保留其中的一棵树，考虑在这个树上操作。

  我们从 $1\sim n$ 进行还原。将一个点 $x$ 交换到 $y$，只需要在路径上依次交换。

  具体的，设路径为 $x_1,x_2,\dots,x_k$，我们先依次交换 $x_i,x_{i+1}$。如果某个 $x_i$ 是之前复原好的现在又被打乱了，我们就从后往前交换 $x_i,x_{i+1}$，再复原回去。

  实现上，我们可以通过 $dfn$ 来求出这条路径。

  这样能够通过，复杂度 $O(n^2)$。



### 代码：

```cpp
#include<bits/stdc++.h>
//#include<ext/pb_ds/assoc_container.hpp>
#define pii pair<int,int>
#define fi first
#define se second
#define MP make_pair
//#define int long long
#define rep(i,j,k) for(int i=j;i<=(int)k;i++)
#define per(i,j,k) for(int i=j;i>=(int)k;i--)
#define SZ(v) (int)v.size()
#define ALL(v) v.begin(),v.end()
#define eb emplace_back
#define ep emplace
typedef long long ll;
typedef unsigned long long ull;
typedef double db;
typedef long double ldb;
//typedef __int128 lll;
//typedef unsigned __int128 ulll;
using namespace std;
//using namespace __gnu_pbds;
bool Mbe;

//char buf[1<<20],*p1,*p2;
//#define getchar() (p1 == p2 && (p2 = (p1 = buf) + fread(buf,1,1<<20,stdin), p1 == p2) ? 0 : *p1++)
int read(){
	int s=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9')f^=(c=='-'),c=getchar();
	while(c>='0'&&c<='9')s=s*10+c-'0',c=getchar();
	return f?s:-s;
}
template<typename T>void chkmin(T&x,T y){if(y<x)x=y;}
template<typename T>void chkmax(T&x,T y){if(y>x)x=y;}
//int fplus(int x,int y){return x+y>=mod?x+y-mod:x+y;}
//void Fplus(int&x,int y){x=fplus(x,y);}
//int fminus(int x,int y){return x-y<0?x+mod-y:x-y;}
//void Fminus(int&x,int y){x=fminus(x,y);}

const int N=1005;
int n,m,a[N],bel[N],pos[N],fa[N],sz[N],dfn[N];
int find(int x){return x==bel[x]?x:bel[x]=find(bel[x]);}
vector<int>e[N];
void dfs(int u,int fat){
	fa[u]=fat,dfn[u]=++dfn[0],sz[u]=1;
	for(int v:e[u])if(v^fat)dfs(v,u),sz[u]+=sz[v];
}
map<pii,int>mp;
vector<int>ans;
void swp(int u,int v){ans.eb(mp[MP(u,v)]),swap(a[u],a[v]),swap(pos[a[u]],pos[a[v]]);}
void move(int u,int v){
	vector<int>up,down,path;
	while(dfn[u]>dfn[v]||dfn[v]>=dfn[u]+sz[u])up.eb(u),u=fa[u];
	while(v!=u)down.eb(v),v=fa[v];
	for(int x:up)path.eb(x);path.eb(u);
	reverse(ALL(down));
	for(int x:down)path.eb(x);
	bool flag=0;
	for(int x:path)flag|=x<path.back();
	rep(i,0,SZ(path)-2)swp(path[i],path[i+1]);
	if(flag)per(i,SZ(path)-2,1)swp(path[i],path[i-1]);
}

bool Med;
signed main(){
	fprintf(stderr,"%.3lfMb\n",(&Mbe-&Med)/1024./1024.);
	n=read();
	rep(i,1,n)pos[a[i]=read()]=i;
	iota(bel+1,bel+n+1,1);
	m=read();
	rep(i,1,m){
		int u=read(),v=read();
		if(find(u)==find(v))continue;
		bel[find(u)]=find(v);
		e[u].eb(v),e[v].eb(u);
		mp[MP(u,v)]=mp[MP(v,u)]=i;
	}
	rep(i,1,n)if(!dfn[i])dfs(i,0);
	rep(i,1,n)if(i!=a[i]){
		if(find(i)!=find(pos[i]))printf("-1\n"),exit(0);
		move(pos[i],i);
	}
	rep(i,1,n)assert(i==a[i]);
	printf("%d\n",SZ(ans));
	for(int x:ans)printf("%d ",x);
	return 0;
}
```

---

### 题解 7：题解：AT_abc233_f [ABC233F] Swap and Sort

- 作者：TLEWA（UID 515129）
- 发布时间：2025-01-14 14:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/lb83klae

## 观前注意

本篇题解是乱搞题解，不保证能在操作次数限制内构造出合法解。如果要学习正经的解题思路可以选择跳过本篇题解。

## 解题思路

首先考虑把可交换关系视为无向边建图，将单个数字归位的最优方案可以通过在图上进行一遍 BFS 求出，在随机数据下每个数字归位的最优方案的交似乎不长，尝试乱搞。

考虑将所有数字放入队列按顺序沿最优路径归位，在最优路径的交换过程中，可能有已经归位的点被交换出来，此时需要将其重新加入队列。

在随机数据下，这个做法可以得到较优的答案。但是在 AT 强大的构造数据下，上述策略可能会导致归位点无限被交换导致死循环或者操作次数超限，于是我们采取以下方式优化我们的做法：

1. 初始构造队列的时候，将归位路径较短的点排序在前，直觉上这样较为优秀。
2. 我们存储每个点归位的每一条最短路径，需要存储总边数上界显然在 $O(n^2 \sqrt{n})$ 以下，可以接受。在归位时，我们等概率随机选择一条最短路径边进行交换操作，如果目标点已经归位，则重新随机一条边，重复至多十次。
3. 在进行上述操作后，如果仍然选择了一条目标点已经归位的最短路径边，为了防止构造数据导致方案退化，我们借鉴 SPFA 的 SLF 优化思路，每次将已经归位的点重新加入队列时，以万分之一的概率接受将此点直接加入队首，反之加入队尾，有效防止了在极限数据下的退化情况。

应用以上优化思路之后，我们直接通过了此题，以下是 AC 代码：


```cpp
#include<bits/stdc++.h>

using namespace std;

/*
只要一个贪心它很对，那它就不是错的！ 
*/

const int N=1005,M=500005;

int n,m;
int arr[N],rf[N],dis[N][N],id[N][N],ans[M],sarr[N],tot;
vector<int> vec[N],nxt[N][N];

void BFS(int S) {
	dis[S][S]=0;
	queue<int> que;que.push(S);
	int u;
	while(!que.empty()) {
		u=que.front();
		que.pop();
		for(auto& v:vec[u]) {
			if(dis[S][v]>=dis[S][u]+1) {
				if(dis[S][v]!=dis[S][u]+1)que.push(v);
				dis[S][v]=dis[S][u]+1,nxt[S][v].push_back(u);
			}
		}
	}
}

mt19937 rnd(time(0));
deque<int> que;
int main() {
	cin >> n;
	for(int i=1;i<=n;++i) cin >> arr[i];
	
	cin >> m;int u,v;
	for(int i=1;i<=m;++i) {
		cin >> u >> v;
		id[u][v]=id[v][u]=i;
		vec[u].push_back(v);
		vec[v].push_back(u);
	}
	
	memset(dis,63,sizeof(dis));
	for(int i=1;i<=n;++i) BFS(i);
	
	for(int i=1;i<=n;++i) sarr[i]=i,rf[arr[i]]=i;
	sort(sarr+1,sarr+1+n,[&](int a,int b) {
		return dis[a][rf[a]]<dis[b][rf[b]];
	});
	for(int i=1;i<=n;++i) que.push_back(sarr[i]);
	
	int siz;
	while(!que.empty()) {
		u=que.front();
		que.pop_front();
		for(;dis[u][rf[u]];) {
			if(nxt[u][rf[u]].empty()) {
				cout << -1;
				return 0;
			}
			siz=nxt[u][rf[u]].size();
			v=arr[nxt[u][rf[u]][rnd()%siz]];
			for(int i=1;i<=10&&dis[v][rf[v]]==0;++i)
				v=arr[nxt[u][rf[u]][rnd()%siz]];
			if(dis[v][rf[v]]==0) {
				if(rnd()%10000) que.push_back(v);
				else que.push_front(v);
			}
			ans[++tot]=id[rf[u]][rf[v]];
			if(tot>5e5) {
				cout << -1;
				return 0;
			}
			swap(arr[rf[u]],arr[rf[v]]);
			swap(rf[u],rf[v]);
		}
	}
	
	cout << tot << '\n';
	for(int i=1;i<=tot;++i) cout << ans[i] << ' ';
	
	return 0;
}

```

---

### 题解 8：题解：AT_abc233_f [ABC233F] Swap and Sort

- 作者：YFF1（UID 1046636）
- 发布时间：2024-12-10 13:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/k99gpnz0

## 思路：
首先，这是一道构造题。题目中说到，要求构造一种能够通过不超过限度次数的交换使得序列变得有序。由于题目中没有说必须要最优，所以只需要构造一种不超过限度的即可。

有一种较为优秀的构造方法：首先把各种交换关系抽象成一张图，如果有一个点和它想要变成的值不在同一个连通块里面，就说明无论怎样换都换不出有序序列。此时直接输出无解。然后，在图上每个连通块内部选取一些边，构造一棵生成树。从树上的叶子节点开始，每个点把它想要的权值通过和相邻节点交换权值换给它。处理完毕叶子节点，把处理完的节点“删掉”。然后按照同样的方式处理新的叶子节点。最后就可以把每个节点都换成它的对应值了。

为什么要换叶子节点呢？因为这种构造方式的核心就是每个处理完毕的节点都不会受到影响。这样每个点最多只会和剩下的所有点都交换一次，很大程度上避免了操作的重复。尝试取到极限数据，这样的构造方式刚好可以通过样例。

## 代码：
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m,p[1005],a[200005],b[200005],fa[200005],edge[1005][1005];
vector<int>ans,g[200005];
bool vis[10005];
int find(int x){
	if(fa[x]==x)return x;
	return fa[x]=find(fa[x]);
}
bool spp(int x,int fa,int num){
	if(p[x]==num)return true;
	for(int i:g[x]){
		if(i==fa)continue;
		if(spp(i,x,num)){
			ans.push_back(edge[i][x]);
			swap(p[x],p[i]);
			return true;
		}
	}
	return false;
}
void dfs(int x){
	vis[x]=1;
	for(int i:g[x]){
		if(!vis[i])dfs(i);
	}
	if(!spp(x,0,x)){
		cout<<-1;
		exit(0);
	}
}
signed main () {
	cin>>n;
	for(int i=1;i<=n;i++)fa[i]=i;
	for(int i=1;i<=n;i++)scanf("%lld",&p[i]);
	cin>>m;
	for(int i=1;i<=m;i++){
		scanf("%lld%lld",&a[i],&b[i]);
		edge[a[i]][b[i]]=i;
		edge[b[i]][a[i]]=i;
		if(find(a[i])!=find(b[i])){
			fa[find(a[i])]=fa[find(b[i])];
			g[a[i]].push_back(b[i]);
			g[b[i]].push_back(a[i]);
		}
	}
	for(int i=1;i<=n;i++){
		if(find(p[i])!=find(i)){
			cout<<-1;
			return 0;
		}
	}
	for(int i=1;i<=n;i++){
		if(!vis[i])dfs(i);
	}
	cout<<ans.size()<<endl;
	for(int i:ans)cout<<i<<" ";
	return 0;
}
```

---

### 题解 9：ABC233F-solution

- 作者：igAC（UID 780168）
- 发布时间：2023-06-18 22:32
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/zbnnq2jq

# $\text{Describe}$

[洛谷 link](https://www.luogu.com.cn/problem/AT_abc233_f)

[ATlink](https://atcoder.jp/contests/abc233/tasks/abc233_f)

简要题意（洛谷翻译）：

给你一个长度为 $n$ 的排列和 $m$ 种操作. 每个操作形如 $(u,v)$ , 表示将 $a_u$ 和 $a_v$ 交换 .

请问是否存在一种方案, 经过适当操作, 把这个排列变为 $(1,2,3,\dots,n)$? 如果可以, 请给出一种构造, 要求长度不超过 $5 \times 10^5$. 否则请输出 $-1$.

$1 \le n \le 10^3 ,1 \le m \le 2 \times 10^5$.

# $\text{Solution}$

用图论的思路来思考这一题。

长度为 $n$ 的排列视为 $n$ 个点，将 $m$ 个操作视为 $m$ 条无向边。

那么题意就变为：

给定一个 $n$ 个点 $m$ 条边的无向图，每个点都有权值和目标值，你可以将一条边两端节点的权值互换，问是否有对于每个点，都有权值等于目标值的操作方案。

第一步我们需要判断是否有解。

可以证明，若每个节点和目标值所对应的那个节点都在同一个连通块内，那么是有解的，否则无解。

这个用并查集维护即可。

片段参考代码：

```cpp
int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
bool same(int x,int y){return (find(x)==find(y));}

for(int i=1;i<=n;++i){
	if(!same(i,a[i])){
		puts("-1");
		exit(0);
	}
}
```

接下来我们就要构造操作方案了。

我们要通过交换来满足一个节点的需求的话，就需要将目标值通过交换转移到与它相邻的节点上。

![](https://cdn.luogu.com.cn/upload/image_hosting/qrsu629g.png)

如此图（w 指 wish，即其目标值）。

我们要满足目标值为 $2$ 的节点，就要交换 $2$ 和 $3$，接着交换 $2$ 和 $4$。

这就启发了我们要满足某一个节点，枚举与它相邻的节点，若能交换过来，那就进行这一步操作。

片段参考代码：

```cpp
bool Swap(int x,int f,int to){
	if(a[x]==to) return true;
	for(int i=head[x];i;i=e[i].nxt){
		int y=e[i].to;
		if(y==f) continue;
		if(Swap(y,x,to)){
			ans.push_back(e[i].pos);//记录操作
			swap(a[x],a[y]);
			return true;
		}
	}
	return false;
}
```

具体实现可参考完整代码。

# $\text{Code}$

```cpp
#include<bits/stdc++.h>
#define N 1005
#define M 500005
using namespace std;
int read(){
	int x=0,f=1,ch=getchar();
	for(;!isdigit(ch);ch=getchar()) f=(ch=='-')?-1:1;
	for(;isdigit(ch);ch=getchar()) x=(x<<3)+(x<<1)+(ch^48);
	return x*f;
}
int n,m,head[N],tot;
int a[N],fa[N];
bool vis[N];
vector<int>ans;
struct Edge{
	int to,nxt;
	int pos;
}e[M];
void add_edge(int x,int y,int z){
	e[++tot].to=y;
	e[tot].pos=z;
	e[tot].nxt=head[x];
	head[x]=tot;
}
int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
bool same(int x,int y){return (find(x)==find(y));}
void merge(int x,int y){fa[find(x)]=find(y);}
bool Swap(int x,int f,int to){
	if(a[x]==to) return true;
	for(int i=head[x];i;i=e[i].nxt){
		int y=e[i].to;
		if(y==f) continue;
		if(Swap(y,x,to)){
			ans.push_back(e[i].pos);
			swap(a[x],a[y]);
			return true;
		}
	}
	return false;
}
void dfs(int x){
	vis[x]=true;
	for(int i=head[x];i;i=e[i].nxt){
		int y=e[i].to;
		if(vis[y]) continue;
		dfs(y);
	}
	if(!Swap(x,0,x)){
		puts("-1");
		exit(0);
	}
}
int main(){
	n=read();
	for(int i=1;i<=n;++i) fa[i]=i;
	for(int i=1;i<=n;++i) a[i]=read();
	m=read();
	for(int i=1;i<=m;++i){
		int x=read(),y=read();
		if(!same(x,y)){
			merge(x,y);
			add_edge(x,y,i);
			add_edge(y,x,i);
		}
	}
	for(int i=1;i<=n;++i){
		if(!same(i,a[i])){
			puts("-1");
			return 0;
		}
	}
	for(int i=1;i<=n;++i) if(!vis[i]) dfs(i);
	printf("%d\n",ans.size());
	for(int i:ans) printf("%d ",i);
	return 0;
}
```

---

### 题解 10：ABC233F题解

- 作者：黑部奈叶香（UID 714821）
- 发布时间：2022-12-27 14:18
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tz41qy7z

差点又喜提最劣解。

不难发现，如果将元素视为点，关系视为边，则如果有一个点和它的编号不在一个连通块则显然无解，因为根本无法交换到编号的位置。

如果不存在这样的点，一定有解。

因为考虑最差情况下，所有点都是逆序，那么需要交换次数 $ \frac{1000 \times 999}{2}<5 \times 10^5 $ 次，所以次数的限制没啥用。

于是考虑怎么交换，显然对每个连通块取其生成树并不影响连通性，于是得到了生成森林，然后对每个点暴力移动到指定位置就行了。注意优先选择叶子，否则会影响前面的答案。

这个可以朴素 dfs，但用 LCT 也可以做，每次将一条路径 split 出来后记录路径即可。

时间复杂度 $ \mathcal{O}(n\log{n}) $，可以通过。

代码：

```cpp
#include <bits/stdc++.h>
#define pw(a) (1<<a)
#define PP push_back
#define X first
#define Y second
using namespace std;
typedef long long LL;
typedef double DD;
typedef pair<int,int> PAIR;
const int INF=1e9;
const int mod=1e9+7;
const int N=2e5+10;
int n,m,k,T,sum;
vector<int>ans;
vector<int>gra[N];
int vis[N];
int A[N];
struct Node
{
	int s[2],v,p;
	int rev;
}tre[N<<4];
void pushrev(int x)
{
	swap(tre[x].s[0],tre[x].s[1]);
	tre[x].rev^=1;
}
void pushdown(int x)
{
	if(!tre[x].rev) 
    return ;
	pushrev(tre[x].s[0]);
	pushrev(tre[x].s[1]);
	tre[x].rev=0;
}
bool isroot(int x)
{
	int p=tre[x].p;
	return tre[p].s[0]!=x&&tre[p].s[1]!=x;
}
void update(int x)
{
	if(!isroot(x)) 
    update(tre[x].p);
	pushdown(x);
}
void rotate(int x)
{
	int y=tre[x].p,z=tre[y].p;
	int k=tre[y].s[1]==x;
	if(!isroot(y)) 
    tre[z].s[tre[z].s[1]==y]=x;
	tre[x].p=z;
	tre[y].s[k]=tre[x].s[k^1],tre[tre[x].s[k^1]].p=y;
	tre[x].s[k^1]=y,tre[y].p=x;
}
void splay(int x)
{
	update(x);
	while(!isroot(x))
	{
		int y=tre[x].p,z=tre[y].p;
		if(!isroot(y))
		{
			if((tre[y].s[1]==x)^(tre[z].s[1]==y)) 
            rotate(x);
			else 
            rotate(y);
		}
		rotate(x);
	}
}
void access(int x)
{
	int z=x;
	for(int y=0;x;y=x,x=tre[x].p)
	{
		splay(x);
		tre[x].s[1]=y;
	}
	splay(z);
}
void makeroot(int x)
{
	access(x);
	pushrev(x);
}
int getroot(int x)
{
	access(x);
	while(tre[x].s[0]) 
    pushdown(x),x=tre[x].s[0];
	splay(x);
	return x;
}
void split(int x,int y)
{
	makeroot(x);
	access(y);
}
bool isconnect(int x,int y)
{
	makeroot(x);
	return  getroot(y)==x;
}
void link(int x,int y)
{
	makeroot(x);
	if(getroot(y)!=x) tre[x].p=y;
}
void move(int x,int i)
{
	pushdown(x);
	if(tre[x].s[0]) 
    move(tre[x].s[0],i);
	if(!tre[x].v) 
    ans.PP(x);
	else
	{
		int j=tre[x].v;
		swap(tre[A[i]].v,tre[x].v);
		swap(A[i],A[j]);
	}
	if(tre[x].s[1]) 
    move(tre[x].s[1],i);
}
void dfs(int u)
{
	vis[u]=1;
	for(auto v:gra[u])
	if(!vis[v]) 
    dfs(v);
	split(A[u],u);
	move(u,u);
}
int main()
{
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>tre[i].v;
		A[tre[i].v]=i;
	}
	cin>>m;
	for(int i=1,x,y;i<=m;i++)
	{
		cin>>x>>y;
		if(isconnect(x,y)) 
        continue;
		gra[x].PP(y);
		gra[y].PP(x);
		link(x,i+n);
		link(y,n+i);
	}
	for(int i=1;i<=n;i++)
		if(!isconnect(A[i],i))
			return !puts("-1");
	for(int i=1;i<=n;i++)
	if(!vis[i]) 
    dfs(i);
	cout<<ans.size()<<'\n';
	for(auto v:ans) 
    cout<<v-n<<' ';
}

```

---

### 题解 11：[ABC233F] Swap and Sort 题解

- 作者：Oracynx（UID 754324）
- 发布时间：2024-07-24 11:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sfvk0sxe

## [ABC233F] Swap and Sort 题解

### 思路分析

显然的，对于每一个联通的块，当且仅当原序列包含的元素与目标序列包含的元素相同时有解。

并查集后哈希即可。

```cpp
for (int i = 1; i <= m; i++)
{
    int u, v;
    scanf("%d%d", &u, &v);
    link[u].push_back(v);
    link[v].push_back(u);
    map[{u, v}] = i;
    map[{v, u}] = i;
    merge(u, v);
}
for (int i = 1; i <= n; i++)
{
    v1[find(i)].push_back(i);
    v2[find(i)].push_back(p[i]);
}
for (int i = 1; i <= n; i++)
{
    unsigned long long sum1, sum2;
    sum1 = 0;
    sum2 = 0;
    for (auto x : v1[i])
    {
        sum1 += sha[x];
    }
    for (auto x : v2[i])
    {
        sum2 += sha[x];
    }
    if (sum1 != sum2)
    {
        printf("-1\n");
        return 0;
    }
}
```

现在我们可以确定这样的一组数据一定是有解的了。

现在对于每一个 $i \in [1, n]$，我们求出在原数组中 $i$ 的位置。

把题目给出的点对建成一张无向图，跑一遍 Dijkstra 即可求出最短的交换序列。（其实其他算法的答案优越性同样远远够用，但 Dijkstra 时间复杂度合适，而且较短）

然后我们把每一个交换序列里的点对两两互换即可。

为什么还不贴代码？因为 RE 了……

考虑 AtCoder 数据中的 `kill001`：

```plain
>>>>> INPUT <<<<<
9
1 6 7 8 9 2 3 4 5
14
1 2
1 9
2 3
2 4
2 5
3 4
3 5
4 5
6 7
6 8
6 9
7 8
7 9
8 9
>>>>> OUTPUT <<<<<
22
4 1 2 11 10 3 1 2 11 9 4 1 2 11 4 5 1 4 2 1 3 1
```

在我们的算法跑出 $2$ 交换序列并交换后，我们发现 $1$ 不再是在 $p_1$。

导致了后面有一个数无法找到对应的下标，进而导致 Dijkstra 在乱跑，不出意外的越界了。

如何解决？

考虑我们的算法特性，如交换下面的 $1$ 和 $5$。

```plain
>>>>> BEFORE <<<<<
5 4 3 2 1
>>>>> AFTER <<<<<
1 5 4 3 2
```

其中有可能被意外交换的是除了 $p_1, p_5$ 的 $p_2, p_3, p_4$。

因为 $p_1$ 是原位置，会被替换为 $5$。

而 $p_5$ 绝对在 $p_1$ 后面，因为前面的已经排列为了目标序列，所以不会有影响。

考虑再把 $p_2$ 移动到 $p_5$。

```plain 
>>>>> BEFORE <<<<<
1 5 4 3 2
>>>>> AFTER <<<<<
1 4 3 2 5
```

我们发现，其实这样就只交换了 $p_1$ 和 $p_5$，没有对路径上的其他点做修改。

问题迎刃而解。

### 代码实现

```cpp
#include <algorithm>
#include <cstdio>
#include <cstring>
#include <functional>
#include <map>
#include <queue>
#include <random>
#include <utility>
#include <vector>
std::mt19937_64 rnd(std::random_device{}());
constexpr int MaxN = 1e3 + 5;
int n, m;
int p[MaxN];
int f[MaxN];
int w[MaxN];
int pre[MaxN];
int dis[MaxN];
bool vis[MaxN];
unsigned long long sha[MaxN];
std::map<std::pair<int, int>, int> map;
std::vector<int> v1[MaxN];
std::vector<int> v2[MaxN];
std::vector<int> link[MaxN];
std::vector<int> answer;
std::priority_queue<std::pair<int, int>, std::vector<std::pair<int, int>>, std::greater<std::pair<int, int>>> queue;
int find(int x)
{
    if (f[x] != x)
    {
        f[x] = find(f[x]);
    }
    return f[x];
}
void merge(int x, int y)
{
    int fx, fy;
    fx = find(x);
    fy = find(y);
    if (fx == fy)
    {
        return;
    }
    f[fy] = fx;
}
void Dijkstra(int u)
{
    memset(dis, 0x3f, sizeof(dis));
    dis[u] = 0;
    memset(vis, false, sizeof(vis));
    queue.push({0, u});
    for (; !queue.empty();)
    {
        auto [_, u] = queue.top();
        queue.pop();
        if (vis[u])
        {
            continue;
        }
        vis[u] = true;
        for (auto v : link[u])
        {
            if (dis[u] + 1 < dis[v])
            {
                pre[v] = u;
                dis[v] = dis[u] + 1;
                queue.push({dis[v], v});
            }
        }
    }
}
std::vector<std::pair<int, int>> rev(int u, int v)
{
    Dijkstra(u);
    std::vector<std::pair<int, int>> response;
    int x = v;
    for (; x != u;)
    {
        response.push_back({x, pre[x]});
        x = pre[x];
    }
    return response;
}
int main()
{
    scanf("%d", &n);
    for (int i = 1; i <= n; i++)
    {
        f[i] = i;
        sha[i] = rnd();
        scanf("%d", &p[i]);
    }
    scanf("%d", &m);
    for (int i = 1; i <= m; i++)
    {
        int u, v;
        scanf("%d%d", &u, &v);
        link[u].push_back(v);
        link[v].push_back(u);
        map[{u, v}] = i;
        map[{v, u}] = i;
        merge(u, v);
    }
    for (int i = 1; i <= n; i++)
    {
        v1[find(i)].push_back(i);
        v2[find(i)].push_back(p[i]);
    }
    for (int i = 1; i <= n; i++)
    {
        unsigned long long sum1, sum2;
        sum1 = 0;
        sum2 = 0;
        for (auto x : v1[i])
        {
            sum1 += sha[x];
        }
        for (auto x : v2[i])
        {
            sum2 += sha[x];
        }
        if (sum1 != sum2)
        {
            printf("-1\n");
            return 0;
        }
    }
    for (int i = 1; i <= n; i++)
    {
        int w = i;
        for (; w <= n; w++)
        {
            if (p[w] == i)
            {
                break;
            }
        }
        auto response = rev(i, w);
        for (auto [u, v] : response)
        {
            std::swap(p[u], p[v]);
            answer.push_back(map[{u, v}]);
        }
        for (int i = int(response.size()) - 2; i >= 0; i--)
        {
            auto [u, v] = response[i];
            std::swap(p[u], p[v]);
            answer.push_back(map[{u, v}]);
        }
    }
    printf("%zu\n", answer.size());
    for (auto x : answer)
    {
        printf("%d ", x);
    }
    printf("\n");
    return 0;
}
```

---

### 题解 12：abc 233 f 题解

- 作者：Yan719（UID 658291）
- 发布时间：2023-04-25 14:26
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/rvxvnunn

# abc 233 f

## 题意

给定一个长度为 $n$ 的全排列 $P$，有 $m$ 种操作，每种操作交换 $a_i$ 和 $b_i$。

请问可不可以用至多 $5 \times 10 ^ 5$ 次操作，使得序列升序排序。

如果可以，输出操作序列，否则输出 `-1`。

## 思路

将 $m$ 种操作看成一条无向边，那么题目就会变成这样：

给定一个 $n$ 个点，$m$ 条边的无向图，每次操作可以交换相邻两个点的数字 $p_i, p_j$，请你求出需要多少次操作，使得所有 $p_i = i$。

所以，就有三种情况了，我们一一来看：

- 链：那么，很明显，我们会先考虑满足这条链的两端，因为满足这两个点后，只要对中间的一段进行操作即可。

- 树：树就和链很像，其实可以把链的两端看做成两个入度为 $1$ 的点，那么每次优先操作的就是入度为 $1$ 的点了。

- 图：既然我们都知道了树应该如何处理，那么我们就可以直接在图上搜出生成树，再分别选择入度为 $1$ 的点进行操作即可。

所以，直接按照这种来模拟即可。

---

