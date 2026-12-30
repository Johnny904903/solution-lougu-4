# AT_pakencamp_2019_day4_f イーハチはやる

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 倍增, 最近公共祖先 LCA
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2019_day4_f

## 题目描述

Pakenomy 公司由 $N$ 个房间和 $N-1$ 条走廊组成.我们为房间编号$1 \sim N$，走廊编号 $1 \sim N-1$。走廊 $i$ 将房间 $A_i$ 和房间 $B_i$ 双向连接。通过几条走廊，可以在任意两个房间之间移动。

Pakenomy 公司管理着很多怪物。一旦发生紧急情况，这些怪物就会侵入走廊。Iihachi 是负责镇压骚动的职员。但他想事先调查一下这些行为。

当 Iihachi 通过走廊 $e$ 时，体力会减少 $C_e$。当体力小于等于 $0$ ，就会“复苏”，体力会变成 $K$。

题目有 $Q$ 次询问，第 $i$ 个问题为：
- 当 Iihachi 初始以体力 $K$ 的状态，从房间 $S_i$ 通过走廊到房间 $T_i$ 的途中，最少“复苏”几次。

## 输入格式

第一行读入两个正整数 $N,K$。

接下来 $N-1$ 行，每行读入三个正整数 $A_i,B_i,C_i$。

接下来一行，读入一个正整数 $Q$。

接下来 $Q$ 行，每行读入两个正整数 $S_i,T_i$。

## 输出格式

输出 $Q$ 行，第 $i$ 行输出第 $i$ 个问题的答案。

## 样例

### 样例输入 #1

```text
7 5
1 2 3
1 3 10
1 4 3
2 5 1
2 6 2
5 7 1
3
3 6
4 7
7 6
```

### 样例输出 #1

```text
2
1
0
```

### 样例输入 #2

```text
7 5
1 2 30843382
1 3 31046102
1 4 31236232
2 5 31487860
2 6 32171282
5 7 33077326
3
3 6
4 7
7 6
```

### 样例输出 #2

```text
3
4
3
```

### 样例输入 #3

```text
20 3
18 11 2
20 9 0
2 1 2
13 8 1
12 8 1
12 4 2
6 15 0
7 16 1
3 19 1
20 5 2
16 11 0
14 2 2
16 10 0
7 2 1
12 20 2
13 19 1
1 5 1
6 17 0
17 4 2
20
1 4
8 4
3 5
11 12
14 1
9 16
6 4
20 1
6 16
4 1
19 13
20 19
18 13
9 1
4 10
7 8
18 7
18 11
7 11
1 2
```

### 样例输出 #3

```text
2
1
2
2
1
2
0
1
3
2
0
1
4
1
3
3
1
0
0
0
```

## 提示

本题采用捆绑测试。

- Subtask 1(5 pts) 满足 $ N=2,\ Q=1 $。
- Subtask 2(18 pts) 满足 $ N\ \leq\ 4000,\ Q\ \leq\ 4000 $。
- Subtask 3(12 pts) 满足 $ N\ \leq\ 4000 $。
- Subtask 4(33 pts) 对于任意 $i（1\leq i\leq N-1）$，满足$A_i=i$ 及 $B_i=i+1$。
- Subtask 5(32 pts) 无附加条件。

对于 $100\%$ 的数据，保证

- 输入均为整数
- $ 2\ \leq\ N\ \leq\ 2\ \times\ 10^5 $
- $ 1\ \leq\ K\ \leq\ 10^9 $
- $ 1\ \leq\ A_i,\ B_i\ \leq\ N\ (1\ \leq\ i\ \leq\ N-1) $
- 通过几条走廊，可以在任意两个房间之间移动
- $ 0\ \leq\ C_i\ \leq\ 10^9\ (1\ \leq\ i\ \leq\ N-1) $
- $ 1\ \leq\ Q\ \leq\ 2\ \times\ 10^5 $
- $ 1\ \leq\ S_i,\ T_i\ \leq\ N\ (1\ \leq\ i\ \leq\ Q) $
- $ S_i\ \neq\ T_i\ (1\ \leq\ i\ \leq\ Q) $
### 样例解释
对于样例一：

由房间 $3$ 至房间 $6$：

- 通过走廊 $2$，体力变为 $5-10=-5$。“复苏”，体力变为 $5$。
- 通过走廊 $1$，体力变为 $5-3=2$。
- 通过走廊 $5$，体力变为 $2-2=0$。“复苏”，体力变为 $5$。

由房间 $4$ 至房间 $7$：

- 通过走廊 $3$，体力变为 $5-3=2$。
- 通过走廊 $1$，体力变为 $2-3=-1$。“复苏”，体力变为 $5$。
- 通过走廊 $4$，体力变为 $5-1=4$。 
- 通过走廊 $6$，体力变为 $4-1=3$。

由房间 $7$ 至房间 $6$：
- 通过走廊 $6$，体力变为 $5-1=4$。
- 通过走廊 $4$，体力变为 $4-1=3$。 
- 通过走廊 $5$，体力变为 $3-2=1$。

对于样例二，每次经过走廊都会“复苏”。

@[lihl](https://www.luogu.com.cn/user/711887) 提供翻译。

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：我不知道题解应该叫什么名字

- 作者：T7_DanieI（UID 903392）
- 发布时间：2025-12-16 17:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zdrr58ar

处理每一个节点的复苏情况是简单的。

因此我们可以使用倍增数组实现一个数组 `dea[x][i]`，代表从 $x$ 开始复苏 $2^i$ 次可到达的地方。

因此，我们可以使用 $\log$ 的复杂度实现任意的移动。

对于每一次查询，我们如下考虑：

最简单的方法肯定是从 $s$ 到 $lca(s,t)$ 再到 $t$，然而我们发现到达 $lca(s,t)$ 时的生命是不能够直接求出的。

因此，我们考虑移动到 $s$ 和 $t$ 刚刚好最后一次复苏的位置。

也就是说，我们定义 $s'$ 代表 $s$ 到 $lca(s,t)$ 最后一次复苏后的位置，定义 $t'$ 代表 $t$ 到 $lca(s,t)$ 最后一次复苏后的位置。

那么，我们要处理的代价为 $dis(s,s')+dis(t,t')+dis(s',t')$。

前两个已经可以使用刚才的倍增解决了，所以我们只需要思考如何处理 $dis(s',t')$。

因为两端都已经不足 $k$ 了，所以代价只有可能是 $0$ 或 $1$，那么我们就只需要思考是否需要复苏——我们直接用树上前缀和就可以得到是否需要复苏了。

以下是代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N=2e5+5,M=4e5+5;
int ver[M],ne[M],w[M],head[N],tot;
int lc[N][30],dea[N][30],dep[N],sum[N];
int n,k;

inline int read(){
	int s=0;char ch=getchar();
	while(!isdigit(ch)) ch=getchar();
	while(isdigit(ch)) s=(s<<3)+(s<<1)+(ch^48),ch=getchar();
	return s;
}

inline void add(int x,int y,int z){
	ver[++tot]=y,w[tot]=z;
	ne[tot]=head[x],head[x]=tot;
}

inline int get(int x){//x复苏一次能到达的位置 
	int tmp=x;
	for(int i=20;i>=0;i--) if(sum[x]-sum[lc[tmp][i]]<k) tmp=lc[tmp][i];//还可以跳就往上跳
	return lc[tmp][0];//跳上去后复苏 
}

inline void dfs(int x,int fa){
	dep[x]=dep[fa]+1,lc[x][0]=fa;
	for(int i=1;i<=20;i++) lc[x][i]=lc[lc[x][i-1]][i-1];
	dea[x][0]=get(x);
	for(int i=1;i<=20;i++) dea[x][i]=dea[dea[x][i-1]][i-1];
	for(int i=head[x];i;i=ne[i]){
		int y=ver[i];
		if(y==fa) continue;
		sum[y]=sum[x]+w[i];
		dfs(y,x);
	} 
}

inline int lca(int x,int y){
	if(dep[x]<dep[y]) swap(x,y);
	for(int i=20;i>=0;i--) 
		if(dep[lc[x][i]]>=dep[y]) x=lc[x][i];
	if(x==y) return x;
	for(int i=20;i>=0;i--)
		if(lc[x][i]!=lc[y][i]) x=lc[x][i],y=lc[y][i];
	return lc[x][0]; 
}

signed main(){
	cin>>n>>k;
	for(int i=1;i<n;i++){
		int x=read(),y=read(),z=read();
		add(x,y,z);add(y,x,z);
	}
	dfs(1,0);
	int T;cin>>T;
	while(T--){
		int x=read(),y=read();
		int z=lca(x,y);
		int ans=0;
		for(int i=20;i>=0;i--)
			if(dep[dea[x][i]]>=dep[z]) x=dea[x][i],ans+=(1<<i);//x 跳上去 
		for(int i=20;i>=0;i--)
			if(dep[dea[y][i]]>=dep[z]) y=dea[y][i],ans+=(1<<i);//y 跳上去
		cout<<ans+((sum[x]+sum[y]-2*sum[z]>=k)?1:0)<<"\n";//两端不会再有，所以只需要检查中间是否需要 
	}
	return 0;
}
```

---

### 题解 2：题解：AT_pakencamp_2019_day4_f イーハチはやる

- 作者：bssmessi（UID 1043126）
- 发布时间：2025-10-27 15:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wbgwsmiv

此题我们考虑倍增。

不难发现，我们对于任意一组 $s,t$ 选择的路线都是 $s\to \text{lca}(s,t) \to t$。所以我们可以选择用倍增求 LCA，但是我们还要维护复苏的次数。但是我们发现这个同样也是可以用倍增预处理的，所以我们先预处理再做就做完了。

时间复杂度是 $O(n\log{n})$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int read(){
	int f=1,k=0;char c=getchar();
	while(!isdigit(c)&&c!='-') c=getchar();
	if(c=='-') f=-1,c=getchar();
	while(isdigit(c)) k=k*10+(c-'0'),c=getchar();
	return f*k;
}
const int N=2e5+10;
int n,q,k,dep[N],dis[N],fa[N][25],up[N][25];
struct node{
	int v,w;
};vector<node>g[N];
int src(int u){
	int tmp=u;
	for(int i=20;~i;i--) if(dis[u]-dis[fa[tmp][i]]<k) tmp=fa[tmp][i];
	return fa[tmp][0];
}
void dfs(int u,int f){
	dep[u]=dep[f]+1,fa[u][0]=f;
	for(int i=1;i<=20;i++) fa[u][i]=fa[fa[u][i-1]][i-1];
	up[u][0]=src(u);
	for(int i=1;i<=20;i++) up[u][i]=up[up[u][i-1]][i-1];
	for(node e:g[u]){
		if(e.v==f) continue;
		dis[e.v]=dis[u]+e.w;dfs(e.v,u);
	}
}
int lca(int x,int y){
	if(dep[x]<dep[y]) swap(x,y);
	for(int i=20;~i;i--) if(dep[fa[x][i]]>=dep[y]) x=fa[x][i];
	if(x==y) return x;
	for(int i=20;~i;i--) if(fa[x][i]!=fa[y][i]) x=fa[x][i],y=fa[y][i];
	return fa[x][0];
}
pair<int,int> jump(int x,int y){
	int ans=0;
	for(int i=20;~i;i--) if(dep[up[x][i]]>=dep[y]) ans+=(1<<i),x=up[x][i];
	return {ans,x};
}
signed main(){
	n=read(),k=read();
	for(int i=1;i<n;i++){
		int u=read(),v=read(),w=read();
		g[u].push_back({v,w});g[v].push_back({u,w});
	}
	dfs(1,0);
	q=read();
	while(q--){
		int x=read(),y=read(),LCA=lca(x,y);
		auto fx=jump(x,LCA),fy=jump(y,LCA);
		cout<<fx.first+fy.first+(dis[fx.second]+dis[fy.second]-2*dis[LCA])/k<<"\n";
	}
	return 0;
}
```

---

### 题解 3：题解：AT_pakencamp_2019_day4_f イーハチはやる

- 作者：wxzzzz（UID 749630）
- 发布时间：2025-09-09 15:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/juyypt16

### 思路

注意到 $k$ 是固定的，考虑预处理：倍增求出 $up_i$ 表示 $i$ 向上跳第一次复活的位置，查询时在 $up$ 上倍增即可得到向上跳的贡献。

考虑实现倍增函数 `step1(x,y)` 表示 $x$ 向 $y$ 走到的第一个复活点，然后把 $x$ 跳到 $y$ 的某个祖先上，于是现在只用考虑一条祖宗链向下跳的贡献。

注意到当 $x,y$ 处于同一重链上时 `step1` 可以预处理求出，于是把这条祖宗链拆成 $\log$ 条重链，在重链上倍增，跨链时用 `step1`，复杂度 $O(n\log n+q\log^2 n)$。

### 代码

```cpp
const ll N = 2e5 + 5;
ll n, ts, lim, d[N], sz[N], to[N], dfn[N], top[N], dis[N], ft[20][N], son[20][N], up[20][N], down[20][N];
vector<pll> e[N];
inline void add(ll x, ll y, ll z) {
    e[x].pb({y, z});
}
inline void dfs1(ll x) {
    for (ll i = 1; i <= 18; i++)
        ft[i][x] = ft[i - 1][ft[i - 1][x]];
    ll p = x;
    for (ll i = 18; i >= 0; i--)
        if (ft[i][p] && dis[x] - dis[ft[i][p]] < lim)
            p = ft[i][p];
    if (ft[0][p])
        up[0][x] = ft[0][p];
    for (ll i = 1; i <= 18; i++)
        up[i][x] = up[i - 1][up[i - 1][x]];
    sz[x] = 1;
    for (auto i : e[x]) {
        ll y = i.fs, z = i.sc;
        if (y == ft[0][x])
            continue;
        ft[0][y] = x, d[y] = d[x] + 1;
        dis[y] = dis[x] + z;
        dfs1(y), sz[x] += sz[y];
        son[0][x] = son[0][x] && sz[son[0][x]] > sz[y] ? son[0][x] : y;
    }
    for (ll i = 1; i <= 18; i++)
        son[i][x] = son[i - 1][son[i - 1][x]];
    p = x;
    for (ll i = 18; i >= 0; i--)
        if (son[i][p] && dis[son[i][p]] - dis[x] < lim)
            p = son[i][p];
    if (son[0][p])
        down[0][x] = son[0][p];
    for (ll i = 1; i <= 18; i++)
        down[i][x] = down[i - 1][down[i - 1][x]];
}
inline void dfs2(ll x, ll tp) {
    to[dfn[x] = ++ts] = x, top[x] = tp;
    if (son[0][x])
        dfs2(son[0][x], tp);
    for (auto i : e[x]) {
        ll y = i.fs;
        if (y != ft[0][x] && y != son[0][x])
            dfs2(y, y);
    }
}
inline ll LCA(ll x, ll y) {
    while (top[x]^top[y]) {
        if (d[top[x]] < d[top[y]])
            swap(x, y);
        x = ft[0][top[x]];
    }
    return d[x] < d[y] ? x : y;
}
inline ll step1(ll x, ll lca, ll y) {
    if (dis[x] + dis[y] - dis[lca] * 2 < lim)
        return 0;
    for (ll i = 18; i >= 0; i--)
        if (dis[ft[i][y]] + dis[x] - dis[lca] * 2 >= lim)
            y = ft[i][y];
    return y;
}
inline ll query(ll x, ll y) {
    ll lca = LCA(x, y), ret = 0;
    for (ll i = 18; i >= 0; i--)
        if (d[up[i][x]] >= d[lca])
            x = up[i][x], ret += 1ll << i;
    if (x ^ lca) {
        x = step1(x, lca, y);
        if (!x)
            return ret;
        ret++;
    }
    ll p = y;
    vector<pll> l;
    while (top[p]^top[x])
        l.pb({top[p], p}), p = ft[0][top[p]];
    l.pb({x, p}), reverse(all(l));
    for (auto i : l) {
        if (dfn[x] > dfn[i.sc])
            continue;
        for (ll j = 18; j >= 0; j--)
            if (down[j][x] && dfn[down[j][x]] <= dfn[i.sc])
                x = down[j][x], ret += 1ll << j;
        x = step1(x, x, y);
        if (!x)
            return ret;
        ret++;
    }
    return ret;
}
int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n >> lim;
    for (ll i = 1, x, y, z; i < n; i++)
        cin >> x >> y >> z, add(x, y, z), add(y, x, z);
    d[1] = 1, dfs1(1), dfs2(1, 1);
    ll m;
    cin >> m;
    while (m--) {
        ll x, y;
        cin >> x >> y;
        cout << query(x, y) << '\n';
    }
    return 0;
}
```

---

### 题解 4：AtCoder pakencamp 2019 day4 F イーハチはやる 题解

- 作者：bluewindde（UID 857577）
- 发布时间：2025-09-09 15:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v5lintvz

本题解不是标算做法，并且代码很难写，跑得很慢。

---

把询问编号作为节点编号，使用 FHQ-Treap 维护体力变化，按体力值作为平衡树的关键字。经过一条权值为 $c$ 的边时，所有体力小于等于 $c$ 的询问会被分裂出来，体力赋值为 $k$，复苏次数加一；剩余询问的体力会减 $c$。上述过程可以通过维护体力的加标记、赋值标记，以及复苏次数的加标记处理。

这样可以得到链的部分分。

考虑把树上路径分成向上和向下走。自底向上使用 FHQ 有交并套用上述做法即可；自顶向下可以让 FHQ 的根沿着重链移动，需要移动到轻链的询问可以在轻链处暴力分裂出来。时间复杂度 $O(n \log^2 n)$。

```cpp
#include<iostream>
#include<vector>
#include<random>
#include<chrono>

using namespace std;

int n,q,k;
vector<pair<int,int>>vec[200005];

int f[200005];
int dep[200005];
int siz[200005];
int son[200005];
int top[200005];
static inline void dfs(int u,int fa){
    f[u]=fa;
    dep[u]=dep[fa]+1;
    siz[u]=1;
    for(auto e:vec[u]){
        int v=e.first;
        if(v==fa)
            continue;
        dfs(v,u);
        siz[u]+=siz[v];
        if(siz[v]>siz[son[u]])
            son[u]=v;
    }
}
static inline void dfs(int u){
    if(!son[u])
        return;
    top[son[u]]=top[u];
    dfs(son[u]);
    for(auto e:vec[u]){
        int v=e.first;
        if(v==f[u]||v==son[u])
            continue;
        top[v]=v;
        dfs(v);
    }
}
static inline int LCA(int u,int v){
    while(top[u]!=top[v]){
        if(dep[top[u]]<dep[top[v]])
            swap(u,v);
        u=f[top[u]];
    }
    return dep[u]<dep[v]?u:v;
}

mt19937 rnd(chrono::steady_clock::now().time_since_epoch().count());
struct{
    int fa,ls,rs,pri,siz;
    int val,mn,mx,add,cov;
    int cnt,tag;
}d[200005];
static inline void init(int x,int w){
    d[x]={0,0,0,(int)rnd(),1,w,w,w,0,-1,0,0};
}
static inline void pushup(int p){
    d[p].mn=d[p].mx=d[p].val;
    d[p].siz=d[d[p].ls].siz+d[d[p].rs].siz+1;
    d[p].fa=0;
    if(d[p].ls){
        d[d[p].ls].fa=p;
        d[p].mn=min(d[p].mn,d[d[p].ls].mn);
        d[p].mx=max(d[p].mx,d[d[p].ls].mx);
    }
    if(d[p].rs){
        d[d[p].rs].fa=p;
        d[p].mn=min(d[p].mn,d[d[p].rs].mn);
        d[p].mx=max(d[p].mx,d[d[p].rs].mx);
    }
}
static inline void pushcov(int p,int c){
    if(!p)
        return;
    d[p].val=d[p].mn=d[p].mx=d[p].cov=c;
    d[p].add=0;
}
static inline void pushadd(int p,int c){
    if(!p)
        return;
    d[p].val+=c;
    d[p].mn+=c;
    d[p].mx+=c;
    d[p].add+=c;
}
static inline void pushtag(int p,int c){
    if(!p)
        return;
    d[p].cnt+=c;
    d[p].tag+=c;
}
static inline void pushdown(int p){
    if(d[p].cov!=-1){
        pushcov(d[p].ls,d[p].cov);
        pushcov(d[p].rs,d[p].cov);
        d[p].cov=-1;
    }
    if(d[p].add){
        pushadd(d[p].ls,d[p].add);
        pushadd(d[p].rs,d[p].add);
        d[p].add=0;
    }
    if(d[p].tag){
        pushtag(d[p].ls,d[p].tag);
        pushtag(d[p].rs,d[p].tag);
        d[p].tag=0;
    }
}
static inline void print(int p){
    if(!p)
        return;
    pushdown(p);
    print(d[p].ls);
    // cerr<<d[p].val<<' ';
    cerr<<p<<' ';
    print(d[p].rs);
}
static inline void split(int x,int p,int &u,int &v){
    if(!p){
        u=v=0;
        return;
    }
    pushdown(p);
    if(d[p].val<=x)
        u=p,split(x,d[p].rs,d[p].rs,v);
    else
        v=p,split(x,d[p].ls,u,d[p].ls);
    pushup(p);
}
static inline void splitrk(int x,int p,int &u,int &v){
    if(!p){
        u=v=0;
        return;
    }
    pushdown(p);
    if(d[d[p].ls].siz<x)
        u=p,splitrk(x-d[d[p].ls].siz-1,d[p].rs,d[p].rs,v);
    else
        v=p,splitrk(x,d[p].ls,u,d[p].ls);
    pushup(p);
}
static inline int merge(int u,int v){
    if(!u||!v)
        return u|v;
    if(d[u].pri>d[v].pri){
        pushdown(u);
        d[u].rs=merge(d[u].rs,v);
        pushup(u);
        return u;
    }else{
        pushdown(v);
        d[v].ls=merge(u,d[v].ls);
        pushup(v);
        return v;
    }
}
static inline int joint(int u,int v){
    if(!u||!v)
        return u|v;
    if(d[u].mn>d[v].mn)
        swap(u,v);
    if(d[u].mx<=d[v].mn)
        return merge(u,v);
    int x,y;
    split(d[v].mn,u,x,y);
    return merge(x,joint(y,v));
}
static inline int queryrk(int x){
    int ret=d[d[x].ls].siz+1;
    while(d[x].fa){
        if(x==d[d[x].fa].rs)
            ret+=d[d[d[x].fa].ls].siz+1;
        x=d[x].fa;
    }
    return ret;
}
static inline int acquire(int x,int &p){
    int u,v,ret;
    splitrk(queryrk(x)-1,p,u,v);
    splitrk(1,v,ret,v);
    p=merge(u,v);
    return ret;
}

struct{
    int u,v,lca;
}qs[200005];
vector<pair<int,int>>op[200005];
vector<int>crawl[200005];
int now[200005];
int ans[200005];

int rt[200005];
static inline int run(int p,int c){
    int u,v;
    split(c,p,u,v);
    pushcov(u,k);
    pushtag(u,1);
    pushadd(v,-c);
    return merge(v,u);
}
static inline void dfs2(int u){
    for(auto e:vec[u]){
        int v=e.first;
        if(v==f[u])
            continue;
        dfs2(v);
        rt[u]=joint(rt[u],run(rt[v],e.second));
    }
    for(auto p:op[u])
        if(p.first>0)
            rt[u]=joint(rt[u],p.first);
        else{
            int x=acquire(-p.first,rt[u]);
            now[p.second]=d[x].val;
            ans[p.second]+=d[x].cnt;
        }
}
static inline void dfs3(int u,int fw){
    if(u!=1&&top[u]==u){
        for(auto x:crawl[u])
            rt[u]=joint(rt[u],run(acquire(x,rt[f[u]]),fw));
    }
    for(auto p:op[u])
        if(p.first>0)
            rt[u]=joint(rt[u],p.first);
        else
            ans[p.second]+=d[acquire(-p.first,rt[u])].cnt;
    int ww=-1;
    for(auto e:vec[u]){
        int v=e.first;
        if(v==f[u])
            continue;
        if(v==son[u]){
            ww=e.second;
            continue;
        }
        dfs3(v,e.second);
    }
    if(son[u]){
        rt[son[u]]=run(rt[u],ww);
        dfs3(son[u],0);
    }
}

signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin>>n>>k;
    for(int i=1;i<n;++i){
        int u,v,w;
        cin>>u>>v>>w;
        vec[u].push_back({v,w});
        vec[v].push_back({u,w});
    }
    dfs(1,0);
    top[1]=1;
    dfs(1);
    cin>>q;
    for(int i=1;i<=q;++i){
        int u,v;
        cin>>u>>v;
        init(i,k);
        int lca=LCA(u,v);
        op[u].push_back({i,i});
        op[lca].push_back({-i,i});
        qs[i]={u,v,lca};
    }
    dfs2(1);
    for(int i=1;i<=n;++i){
        op[i].clear();
        rt[i]=0;
    }
    // for(int i=1;i<=q;++i)
    //     cerr<<qs[i].u<<" -> "<<qs[i].v<<" | "<<qs[i].lca<<": "<<now[i]<<' '<<ans[i]<<endl;
    for(int i=1;i<=q;++i){
        int v=qs[i].v,lca=qs[i].lca;
        init(i,now[i]);
        op[lca].push_back({i,i});
        op[v].push_back({-i,i});
        while(top[v]!=top[lca]){
            crawl[top[v]].push_back(i);
            v=f[top[v]];
        }
    }
    dfs3(1,0);
    for(int i=1;i<=q;++i)
        cout<<ans[i]<<'\n';
    return 0;
}
```

---

### 题解 5：题解：AT_pakencamp_2019_day4_f イーハチはやる

- 作者：OrangeRED（UID 682483）
- 发布时间：2025-10-27 16:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7cokf7o1

### AT_pakencamp_2019_day4_f イーハチはやる

求出其中一个点到第一个让他复苏的祖先是容易的，$q$ 次询问，所以考虑倍增优化至 $O(n\log n)$。

我们设 $x^\prime,y^\prime$ 为 $x,y$ 跳到 $\operatorname{LCA}$ 的下面可以复苏的点。

一个显然的结论是：答案贡献为倍增后 $x$ 跳到 $x^\prime$ 的次数 $+$ 倍增后 $y$ 跳到 $y^\prime$ 的次数 $+$ $x^\prime \to y^\prime$ 是否可以再复苏一次。

具体可以用小清新倍增实现。

$\Large \mathscr{Code}$

```cpp
#define _CRT_SECURE_NO_WARNINGS
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2e5 + 100;
int n, q, k;
struct node {
	int v, w;
};
vector<node> g[N];
int fa[N][25], up[N][25], dep[N], dis[N];
int src(int u) {
	int tmp = u;
	for (int i = 20; ~i; i--) if (dis[u] - dis[fa[tmp][i]] < k) tmp = fa[tmp][i];
	return fa[tmp][0];
}
void dfs(int u, int fath) {
	dep[u] = dep[fath] + 1;
	fa[u][0] = fath;
	for (int i = 1; i <= 20; i++) fa[u][i] = fa[fa[u][i - 1]][i - 1];
	up[u][0] = src(u);
	for (int i = 1; i <= 20; i++) up[u][i] = up[up[u][i - 1]][i - 1];
	for (node e : g[u]) {
		if (e.v == fath) continue;
		dis[e.v] = dis[u] + e.w;
		dfs(e.v, u);
	}
}
int LCA(int x, int y) {
	if (dep[x] < dep[y]) swap(x, y);
	for (int i = 20; ~i; i--) if (dep[fa[x][i]] >= dep[y]) x = fa[x][i];
	if (x == y) return x;
	for (int i = 20; ~i; i--) if (fa[x][i] != fa[y][i]) x = fa[x][i], y = fa[y][i];
	return fa[x][0];
}
pair<int, int> jump(int x, int y) {
	int ans = 0;
	for (int i = 20; ~i; i--) if (dep[up[x][i]] >= dep[y]) ans += (1 << i), x = up[x][i];
	return { ans,x };
}
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> k;
	for (int i = 1; i < n; i++) {
		int u, v, w;
		cin >> u >> v >> w;
		g[u].push_back({ v,w }), g[v].push_back({ u,w });
	}
	dfs(1, 0);
	cin >> q;
	for (int i = 1; i <= q; i++) {
		int x, y, lca;
		cin >> x >> y;
		lca = LCA(x, y);
		auto DX = jump(x, lca), DY = jump(y, lca);
		cout << DX.first + DY.first + (dis[DX.second] + dis[DY.second] - 2 * dis[lca]) / k << '\n';
	}
	return 0;
}
```

---

