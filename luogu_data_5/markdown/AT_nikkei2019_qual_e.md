# AT_nikkei2019_qual_e Weights on Vertices and Edges

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_nikkei2019_qual_e

## 题目描述

有一个包含 $N$ 个顶点、$M$ 条边的连通无向图。顶点编号为 $1$ 到 $N$，边编号为 $1$ 到 $M$。每个顶点和每条边都有一个权值。顶点 $i$ 的权值为 $X_i$。第 $i$ 条边连接顶点 $A_i$ 和 $B_i$，其权值为 $Y_i$。

你可以从图中删除 $0$ 条或多条边，使得满足以下条件：

- 对于任意未被删除的边，该边所在的连通分量中所有顶点的权值之和不少于该边的权值。

请你求出，最少需要删除多少条边才能满足上述条件。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$ $X_1$ $X_2$ $\ldots$ $X_N$ $A_1$ $B_1$ $Y_1$ $A_2$ $B_2$ $Y_2$ $\ldots$ $A_M$ $B_M$ $Y_M$

## 输出格式

输出最少需要删除的边的数量。

## 样例

### 样例输入 #1

```text
4 4
2 3 5 7
1 2 7
1 3 9
2 3 12
3 4 18
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
6 10
4 4 1 1 1 7
3 5 19
2 5 20
4 5 8
1 6 16
2 3 9
3 6 16
3 4 1
2 6 20
2 4 19
1 2 9
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
10 9
81 16 73 7 2 61 86 38 90 28
6 8 725
3 10 12
1 4 558
4 9 615
5 6 942
8 9 918
2 7 720
4 7 292
7 10 414
```

### 样例输出 #3

```text
8
```

## 提示

## 限制条件

- $1 \leq N \leq 10^5$
- $N-1 \leq M \leq 10^5$
- $1 \leq X_i \leq 10^9$
- $1 \leq A_i < B_i \leq N$
- $1 \leq Y_i \leq 10^9$
- $(A_i, B_i) \neq (A_j, B_j)$（$i \neq j$）
- 给定的图是连通的。
- 输入的所有值均为整数。

## 样例解释 1

假设删除了第 $3$ 条和第 $4$ 条边。此时，包含第 $1$ 条边的连通分量由顶点 $1,2,3$ 组成，这些顶点的权值之和为 $2+3+5=10$。第 $1$ 条边的权值为 $7$，因此第 $1$ 条边满足条件。同理，第 $2$ 条边也满足条件。因此，通过删除 $2$ 条边可以得到满足条件的图。无法通过删除 $1$ 条或更少的边来满足条件，所以答案为 $2$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：Robot & Human

- 作者：xzy_sf（UID 780320）
- 发布时间：2026-04-05 09:42
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ewjg6u7d

> 有一张 $n$ 个点 $m$ 条边的连通无向图，点有点权，边有边权。现在要删除若干条边（可以不删），使得剩下的图满足对于，没有被移除的边，其所在连通块中的点的点权和大于等于该边的边权。
>
> $1\le N,m\le 10^5$

相当于最多能保留多少。

用**归纳**法的思想，考虑假如边 $e$ 可以保留，有哪些边可以保留。那么你会发现，在边权小于等于 $w_e$ 的子图中，边 $e$ 所在的连通块是全都可以保留的。相当于我们进行了一个**按照边权从大到小**的归纳。

然后考虑找到一些显然可以保留的边，作为归纳的基础（或者说是边界）。也即，在边权小于等于 $w_e$ 的子图中，边 $e$ 所在连通块点权大小和比它大，那就是肯定可以选的。

那如何证明，偏偏选了这一类边作为基础，就一定可以通过归纳覆盖到所有可以保留的边呢？考虑最后答案对应的图，对于每个连通块我们找到它边权最大的边，你会发现其一定满足：

- 所在连通块其它边边权比它小；
- 连通块点权和大于等于这条边。

对于实现，先按边权从小到大排序，然后依次加入，用并查集维护。假如说碰到了满足上述条件的边，那么我们就把这条边，以及其所在连通块中还未被计入答案的边，都计入答案。时间复杂度 $O(m\log m)$。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define INF 0x3f3f3f3f
#define llINF 0x3f3f3f3f3f3f3f3f
#define ui unsigned int
using namespace std;
const ll N=1e5+10;
ll n,m,sum[N],fa[N],cnt[N];
struct Edge{ ll u,v,w; }e[N];
bool cmp(Edge X,Edge Y){ return X.w<Y.w; }
ll get(ll x){ return x==fa[x]?x:(fa[x]=get(fa[x])); }
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(ll i=1;i<=n;i++){
		cin>>sum[i];
		fa[i]=i;
	}
	for(ll i=1;i<=m;i++){
		ll u,v,w; cin>>u>>v>>w;
		e[i]={u,v,w};
	}
	sort(e+1,e+m+1,cmp);
	ll ans=0;
	for(ll i=1;i<=m;i++){
		ll fu=get(e[i].u),fv=get(e[i].v);
		if(fu!=fv) fa[fv]=fu,cnt[fu]+=cnt[fv],sum[fu]+=sum[fv];
		cnt[fu]++;
		if(e[i].w<=sum[fu]) ans+=cnt[fu],cnt[fu]=0;
	}
	cout<<m-ans<<"\n";
	return 0;
}

```

---

### 题解 2：题解：AT_nikkei2019_qual_e Weights on Vertices and Edges

- 作者：nbwnd（UID 722094）
- 发布时间：2026-04-05 09:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/p3p9wmua

### solution

发现一个连通块内一条权值较大的边的前提是一条较小的边合法。

这个东西一眼考虑最小生成树。

不合法的不好直接求，正难则反一下，求合法的边。

存一下当前有哪一些边在图中但不合法，合法就累计一下，实现容易。

讲一下实现吧。

就你还是正常写最小生成树，你考虑当前一条边加入时合法，你就直接记录一下即可，否则，你就把它累计到当前并查集的根上，合并时不要忘了。

累计到根上的边，在加入某一条新边时，如果这条新边端点有这个根并且合法，就把根上的所有存的边加入就行了。

正确性比较显然，考虑贪心即可。

[提交记录](https://atcoder.jp/contests/nikkei2019-qual/submissions/74700853)

---

### 题解 3：题解：AT_nikkei2019_qual_e Weights on Vertices and Edges

- 作者：sample_mean_VVV（UID 1386442）
- 发布时间：2026-04-05 08:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/lcmmji0j

给个其他题解没有的做法：Kruskal 重构树。

我们按照边权建出大根的 Kruskal 重构树（即边权从小到大排序构建），那么每个虚点的点权是连通其叶子这些点所需要的最小点权和，然后就可以判定如果连通块只有叶子这些点，这个连通块是否合法。

当然会出现这个小连通块不成立，但是更大的连通块可以成立的情况。所以对于每个虚点，保存它与其祖先中最大的合法的连通块点权和，然后对于每条边，找到两个端点的 $lca$ 就可以判断这条边是否能够保留了。

```
//Just Sayori
#pragma GCC diagnostic ignored "-Wnarrowing"
#pragma GCC diagnostic ignored "-Wsign-compare"
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <bitset>
#include <vector>
#include <random>
#include <climits>
#define ll long long
#define ull unsigned long long
#define rnt register int
#define gr getchar
#define pr putchar
#define N 500005
#define M 1000000007
//#define M 998244353
using namespace std;
inline ll read()
{
	ll x=0,f=1;
	char ch=gr();
	while (ch<'0' || ch>'9') ch=='-'?f=-1,ch=gr():ch=gr();
	while (ch>='0' && ch<='9') x=(x<<3)+(x<<1)+(ch^48),ch=gr();
	return x*f;
}
inline void write(ll x)
{
	static uint8_t stack[39],*top=stack+39;
	if (x<0) pr('-'),x=-x;
	do *(--top)=x%10^48,x/=10;
	while (x);
	fputs((char*)top,stdout);
}
struct edge
{
	int v,next;
}e[N];
int head[N],cnt;
inline void add(int u,int v)
{
	e[++cnt]={v,head[u]},head[u]=cnt;
}
int n,m,k,ans;
int fa[N],sz[N],top[N],bson[N],deep[N];
ll a[N],mx[N],sum[N];
struct node
{
	int u,v,w;
	bool operator <(node o)
	{
		return w<o.w;
	}
}g[N];
int find(int a)
{
	return fa[a]==a?a:fa[a]=find(fa[a]);
}
void dfs1(int u,int f)
{
	fa[u]=f,sz[u]=1;
	deep[u]=deep[f]+1;
	for (rnt i=head[u];i;i=e[i].next)
	{
		int v=e[i].v;
		dfs1(v,u),sz[u]+=sz[v],sum[u]+=sum[v];
		if (sz[v]>sz[bson[u]]) bson[u]=v;
	}
	if (u<=n) sum[u]+=a[u];
}
void dfs2(int u,int t)
{
	top[u]=t,mx[u]=mx[fa[u]];
	if (sum[u]>=a[u]) mx[u]=max(mx[u],sum[u]);
	if (bson[u]) dfs2(bson[u],t);
	for (rnt i=head[u];i;i=e[i].next)
	{
		int v=e[i].v;
		if (v==bson[u]) continue;
		dfs2(v,v);
	}
}
int get_lca(int u,int v)
{
	while (top[u]^top[v])
	{
		if (deep[top[u]]<deep[top[v]]) swap(u,v);
		u=fa[top[u]];
	}
	if (deep[u]>deep[v]) swap(u,v);
	return u;
}
int main()
{
	n=read(),m=read(),k=n;
	for (rnt i=1;i<=n;i++) a[i]=read(),fa[i]=i;
	for (rnt i=1;i<=m;i++) g[i]={read(),read(),read()};
	sort(g+1,g+m+1);
	for (rnt i=1;i<=m;i++)
	{
		int fu=find(g[i].u),fv=find(g[i].v);
		if (fu==fv) continue;
		k++,a[k]=g[i].w;
		add(k,fu),add(k,fv);
		fa[k]=fa[fu]=fa[fv]=k;
	}
	dfs1(k,0),dfs2(k,k);
	for (rnt i=1;i<=m;i++)
		if (mx[get_lca(g[i].u,g[i].v)]<g[i].w) 
			ans++;
	cout<<ans;
	return 0;
}
```

---

### 题解 4：题解：AT_nikkei2019_qual_e Weights on Vertices and Edges

- 作者：__biu_biu_biu__（UID 1238483）
- 发布时间：2026-06-05 18:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c6gclq3a

有一个图 $(V,E)$，有点权和边权，将这些边删除一些使得对于剩下的边，其所在的连通块的点权和大于等于这条边的边权，求最小删除的边数。

首先倒着来，改为最多能加的边。

一个显然的错误是直接合并，如果符合就改。但可能单次合并不行，但合并成一个更大的连通块可行，所以这个贪心有问题。

这样的话对于点 $i$ 和 $j$ 要合并的情况下，如果 $i<j$，即 $w_i<w_j$，则 $w_i$ 的选择对 $w_j$ 是没有影响的，且如果 $j$ 可以，则 $i$ 也可以。

所以我们记录 $ans$ 表示合法的以 $i$ 为根的答案，$anss$ 表示以 $i$ 为根的所有答案。

为了方便，我们记 $sum_u$ 为 $u$ 所在的连通块的点权和，对于边 $(u,v,w)$：

- 如果 $u,v$ 在一个连通块：
  - 如果 $sum_u\ge w$，则这条边加入没问题，记录 $ans_u = ans_u+1,anss_u=anss_u+1$。
  - 否则加入有问题，则只记录 $anss_u = anss_u +1$。
- 如果 $u,v$ 不在同一个连通块：
  - 如果 $sum_u +sum_v < w$，则加入这条边有问题，但我们仍然将两个连通块合并，记录 $ans_u = ans_u+ans_v$，且 $anss_u = anss_u + anss_v+1$。
  - 如果 $sum_u +sum_v \ge w$，则无问题，此时由于其满足上述性质，则 $u$ 和 $v$ 以前不行的边就可以了，所以记录 $ansu=anss_u = anss_u+anss_v+1$。
:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N = 1e5 + 5;
struct edge {
	int u, v, w;
} a[N];
int fa[N], mx[N], sum[N], ans[N], ans1[N], n, m;
bool cmp(edge x, edge y) {
	return x.w < y.w;
}
int Find(int u) {
	if(u == fa[u]) return u;
	return fa[u] = Find(fa[u]);
}
signed main() {
	cin >> n >> m;
	for(int i = 1; i <= n; i++) {
		cin >> sum[i];
		fa[i] = i;
	}
	for(int i = 1; i <= m; i++) {
		cin >> a[i].u >> a[i].v >> a[i].w;
	}
	sort(a + 1, a + m + 1, cmp);
	int anss = 0;
	for(int i = 1; i <= m; i++) {
		int fu = Find(a[i].u), fv = Find(a[i].v);
		if(fu == fv) {//如果 w<sum(fu) 就加入答案，否则先等着 
			mx[fu] = max(mx[fu], a[i].w);
			if(mx[fu] <= sum[fu]) {
				ans[fu]++,ans1[fu]++;
			}
			else {
				ans1[fu]++;
			}
		}
		else {
			fa[fv] = fu;
			sum[fu] += sum[fv];
			mx[fu] = max(max(mx[fu], mx[fv]), a[i].w);
			if(mx[fu] <= sum[fu]) {
				ans[fu] = ans1[fu] + ans1[fv] + 1;
				ans1[fu] = ans[fu];
			}
			else {
				ans[fu] = ans[fu] + ans[fv];
				ans1[fu] = ans1[fu] + ans1[fv] + 1;
			}
		}
	}
	for(int i = 1; i <= n; i++) {
		if(fa[i] == i) {
			anss += ans[i];
		}
	}
	cout << m - anss;
	return 0;
}

```

---

### 题解 5：AT_nikkei2019_qual_e

- 作者：普通的名字（UID 335482）
- 发布时间：2024-08-27 22:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gnlyfvef

考虑一个显然的做法。如果当前图中最大的边权大于其所在的连通块点权和，那么这条边就必须删去，重复以上操作，直到不存在这样的边为止。

但是删边操作是不好做的（指 LCT），所以考虑反过来按边权从小到大加边，目的是让加入的边最多。使用并查集维护连通块，同时维护连通块内边权大于点权和的边集 $s$（由于后面点权和可能会变大，那么他们就会加入答案）。

当处理到边 $(u,v,w)$，都将其加入并查集，并且维护 $s$。如果 $w$ 不大于点权和，说明 $s$ 中的边权都不大于点权和（由于 $w$ 的单调性），自然它们就可以加入答案。记得开 `long long`。

时间复杂度 $O(m\log m)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+1;
int n,m,fa[N],num[N],cnt;
long long sum[N];
struct node{int u,v,w;}e[N];
int find(int x){return x==fa[x]?x:fa[x]=find(fa[x]);}
int main()
{
    cin.tie(0)->sync_with_stdio(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++) cin>>sum[i],fa[i]=i;
    for(int i=1,u,v,w;i<=m;i++){
        cin>>u>>v>>w;
        e[i]={u,v,w};
    }
    sort(e+1,e+1+m,[](node a,node b){return a.w<b.w;});
    for(int i=1;i<=m;i++){
        int x=find(e[i].u),y=find(e[i].v);
        if(x!=y){
            fa[x]=y;
            sum[y]+=sum[x];
            num[y]+=num[x];
        }
        num[y]++;
        if(e[i].w<=sum[y]){
            cnt+=num[y];
            num[y]=0;
        }
    }
    cout<<m-cnt;
}
```

---

### 题解 6：AT_nikkei2019_qual_e Weights on Vertices and Edges

- 作者：Kingna（UID 411727）
- 发布时间：2024-05-29 21:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tybm5s9t

我们将边从小到大加，看最多能加多少条边，用总边数减就得到了最少删去的边数。

如果加入一条边 $(u,v,w)$，$u,v$ 所处的连通块不同，就相当于将这两个连通块合并。维护合并后的连通块点的权值总和。若点权和大于等于 $w$，则意味这个连通块里所有的边都满足条件（从小到大加边）。

但可能这次加边会导致之前的有些边变得条件成立，那么再维护一个数组表示这个连通块中有多少条边想加没有加进去。对此进行统计即可。

```cpp
#include <bits/stdc++.h>
using namespace std;

#define PII pair<int, int>
#define _for(i, a, b) for (int i = (a); i <= (b); i++)
#define _pfor(i, a, b) for (int i = (a); i >= (b); i--)
#define int long long
const int N = 3e5 + 5;

int n, m, p[N], sum[N], cnt[N], res;

struct edge {
	int u, v, w;
}ed[N];

int find(int x) {
	if (p[x] != x) p[x] = find(p[x]);
	return p[x];
}

bool cmp(edge x, edge y) {
	return x.w < y.w;
}

signed main() {
	cin >> n >> m;
	_for(i, 1, n) cin >> sum[i], p[i] = i;
	_for(i, 1, m) cin >> ed[i].u >> ed[i].v >> ed[i].w;
	sort(ed + 1, ed + m + 1, cmp);
	_for(i, 1, m) {
		int fx = find(ed[i].u), fy = find(ed[i].v);
		if (fx != fy) {
			p[fx] = fy;
			sum[fy] += sum[fx];
			cnt[fy] += cnt[fx];
			cnt[fx] = 0;
		}
		cnt[fy]++;
		if (sum[fy] >= ed[i].w) {
			res += cnt[fy];
			cnt[fy] = 0; // 这个连通块所有边都满足条件，cnt 清空
		}
	}
	cout << m - res << endl;
}
```

---

### 题解 7：AT_nikkei2019_qual_e Weights on Vertices and Edges 题解

- 作者：qzhwlzy（UID 294382）
- 发布时间：2023-04-02 21:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1mtnov40

### 题目大意

有一张 $n$ 个点 $m$ 条边的无向图，节点 $i$ 有点权 $x_i$，边 $i$ 连接点 $a_i$ 和 $b_i$ 且有边权 $y_i$。

现在要删除若干条边，使得剩下的图满足：对于没有被移除的边，其所在联通块中的点的点权和不小于该边的边权。

求需要移除的最小边数。

### 思路

正着考虑删边不好做，考虑按边权从小到大往图中加边，求出最多能加多少边。因为加边只会使联通块的点权和变大，所以原来加进去的边一定不会变得不符合条件。用并查集维护即可。

但是可能有原来加不进去的边变得能加进去了。对于这样的边，我们可以先把联通块连起来，但是这条边不计入答案。当且仅当等到加入某条边后使得这条边满足条件了，那么之前未计入答案的边就可以计入了。

```cpp
#include<iostream>
#include<cstdio>
#include<algorithm>
#define maxn 100005
#define ll long long
using namespace std;
int n,m,fa[maxn],num[maxn],ans; ll sum[maxn];
struct edge{int from,to; ll val; bool operator<(const edge &xx)const{return val<xx.val;}}a[maxn];
int getfa(int xx){if(fa[xx]==xx) return xx; return fa[xx]=getfa(fa[xx]);}
int main(){
    scanf("%d%d",&n,&m); for(int i=1;i<=n;i++){scanf("%lld",&sum[i]); fa[i]=i;}
    for(int i=1;i<=m;i++) scanf("%d%d%lld",&a[i].from,&a[i].to,&a[i].val); sort(a+1,a+1+m);
    for(int i=1;i<=m;i++){
        int r1=getfa(a[i].from),r2=getfa(a[i].to); if(r1!=r2){fa[r2]=r1; sum[r1]+=sum[r2]; num[r1]+=num[r2];}
        num[r1]++; if(sum[r1]>=a[i].val){ans+=num[r1]; num[r1]=0;}
    } printf("%d",m-ans);
    return 0;
}

```

---

### 题解 8：题解：AT_nikkei2019_qual_e Weights on Vertices and Edges

- 作者：aktoya（UID 1388556）
- 发布时间：2026-06-05 20:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pnyzd83g

# 题意

每个点和边都有权值，删除一些边，使剩下的所有点权和大于等于最大的边权。

# 思路

直接删很暴力，应该是 $O(M^2)$。

正难则反，尝试去添加这些边找到最大可能的联通块。

多个集合合并，并查集。

将所有边权从小到大排序，那么如果添加这条边符合条件，那他前面的边都可以添加。

想一想为什么。

前面的边只贡献点权。

那如果添加这条边不符合条件呢。

等他后面的点来捞他就行了。

相当于找一条符合条件的边权最大的边，那么权值比他小的边都可以添加。

注意不开 long long【】。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1e5 + 5;
long long n, m, i, x[N], fa[N], sum[N], a[N], ans;
struct NODE{
	int a, b, y;
} b[N];
int cmp(NODE A, NODE B){
	return A.y < B.y;
}
int find(int a){
	if(fa[a] == a){
		return a;
	}
	fa[a] = find(fa[a]);
	return fa[a];
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	cin >> n >> m;
	for(i = 1; i <= n; i++){
		cin >> x[i];
		fa[i] = i;
		sum[i] = x[i];
	}
	for(i = 1; i <= m; i++){
		cin >> b[i].a >> b[i].b >> b[i].y;
	}
	sort(b + 1, b + m + 1, cmp);
	for(i = 1; i <= m; i++){
		int x = find(b[i].a);
		int y = find(b[i].b);
		if(x != y){
			fa[y] = x;
			sum[x] += sum[y];
			sum[y] = 0;
			a[x] += a[y];
			a[y] = 0;
		}
		a[x]++;
		if(b[i].y <= sum[x]){
			ans += a[x];
			a[x] = 0;
		}
	}
	cout << m - ans;
	return 0;
}

```

感谢食用。

---

