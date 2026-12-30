# AT_abc239_f [ABC239F] Construct Highway

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc239_f

## 题目描述

在 Atcoder 国，有 $N$ 个编号为 $1$ 到 $N$ 的城市，以及 $M$ 条编号为 $1$ 到 $M$ 的高速公路。  
第 $i$ 条高速公路连接城市 $A_i$ 和城市 $B_i$，且为双向通行。

国王高桥君计划新建 $N-M-1$ 条高速公路，使得同时满足以下两个条件：

- 任意两个城市之间都可以通过若干条高速公路互相到达。
- 对于每个 $i=1,\ldots,N$，城市 $i$ 恰好与 $D_i$ 条高速公路直接相连。

请判断是否存在满足条件的建设方案。如果存在，请输出其中一种方案。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$ $D_1$ $D_2$ $\ldots$ $D_N$  
> $A_1$ $B_1$  
> $A_2$ $B_2$  
> $\vdots$  
> $A_M$ $B_M$

## 输出格式

如果不存在满足条件的建设方案，输出 `-1`。  
如果存在，请输出 $N-M-1$ 行，每行输出一条新建高速公路所连接的两个城市的编号，编号之间用空格隔开。

## 样例

### 样例输入 #1

```text
6 2
1 2 1 2 2 2
2 3
1 4
```

### 样例输出 #1

```text
6 2
5 6
4 5
```

### 样例输入 #2

```text
5 1
1 1 1 1 4
2 3
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
4 0
3 3 3 3
```

### 样例输出 #3

```text
-1
```

## 提示

## 限制条件

- $2 \leq N \leq 2 \times 10^5$
- $0 \leq M < N-1$
- $1 \leq D_i \leq N-1$
- $1 \leq A_i < B_i \leq N$
- 若 $i \neq j$，则 $(A_i, B_i) \neq (A_j, B_j)$
- 输入中的所有数值均为整数

## 样例说明 1

如输出样例所示，如果新建连接城市 $6$ 和 $2$、城市 $5$ 和 $6$、城市 $4$ 和 $5$ 的高速公路，则可以满足条件。除此之外，例如新建连接城市 $6$ 和 $4$、城市 $5$ 和 $6$、城市 $2$ 和 $5$ 的高速公路，也可以满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解 ABC239F【Construct Highway】

- 作者：rui_er（UID 122461）
- 发布时间：2023-05-12 21:55
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/yrfk1lgl

翻译：给定 $n,m$ 和度数数组 $\{d_i\}$，再给你 $m$ 条边，请构造一棵 $n$ 点的树包含这 $m$ 条边，且第 $i$ 个点的度数为 $d_i$，或者判断无解。

---

显然，若 $\sum d_i\ne 2(n-1)$，则无解。

然后对于输入的每条边，使用并查集维护，再求出在这 $m$ 条边的基础上每个点还需要多少度数（记作 $d_i$，注意下文 $d_i$ 的意义与输入不同）。

如果存在 $d_i < 0$，则无解。

然后考虑每个连通块，维护一个 vector 表示这个连通块中每个点还需要多少度数，若 $u$ 需要 $k$ 的度数就存 $k$ 个 $u$。

将所有连通块分为两类：需要度数 $1$、需要度数 $\ge 2$，下文分别称为“第一类”“第二类”。

第一类连通块显然要优先跟第二类连通块连（不然就不连通了）。我们枚举每个第二类连通块，假设这个连通块还需要 $d$ 的度数，那么拿出 $d-1$ 的度数连第一类连通块，剩下 $1$ 的度数会使得这个连通块被归入第一类中。

如果某一时刻第一类连通块不够了，就无解。如果所有第二类连通块都用完了，此时剩下超过 $2$ 个第一类连通块，就也无解。否则，此时会恰好剩下两个第一类连通块，连起来即可。最后判一下整个图是否连通，不连通还无解。否则输出即可。

这题无解情况挺多的，容易漏情况，写代码之前要想清楚。

```cpp
//By: OIer rui_er
#include <bits/stdc++.h>
#define rep(x,y,z) for(int x=(y);x<=(z);x++)
#define per(x,y,z) for(int x=(y);x>=(z);x--)
#define debug(format...) fprintf(stderr, format)
#define fileIO(s) do{freopen(s".in","r",stdin);freopen(s".out","w",stdout);}while(false)
using namespace std;
typedef long long ll;

mt19937 rnd(std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::system_clock::now().time_since_epoch()).count());
int randint(int L, int R) {
	uniform_int_distribution<int> dist(L, R);
	return dist(rnd);
}

template<typename T> void chkmin(T& x, T y) {if(x > y) x = y;}
template<typename T> void chkmax(T& x, T y) {if(x < y) x = y;}

const int N = 2e5+5;

int n, m, deg[N];
vector<int> nds[N], nd1;
vector<vector<int>> nd2;
vector<tuple<int, int>> ans;

struct Dsu {
    int fa[N];
    void init(int x) {rep(i, 1, x) fa[i] = i;}
    int find(int x) {return x == fa[x] ? x : fa[x] = find(fa[x]);}
    bool same(int x, int y) {return find(x) == find(y);}
    bool merge(int x, int y) {
        if(same(x, y)) return false;
        x = find(x); y = find(y);
        fa[x] = y;
        return true;
    }
}dsu;

int main() {
	scanf("%d%d", &n, &m);
    rep(i, 1, n) scanf("%d", &deg[i]);
    if(accumulate(deg+1, deg+1+n, 0) != 2 * (n - 1)) return puts("-1")&0;
    dsu.init(n);
    rep(i, 1, m) {
        int u, v;
        scanf("%d%d", &u, &v);
        dsu.merge(u, v);
        --deg[u]; --deg[v];
        if(deg[u] < 0 || deg[v] < 0) return puts("-1")&0;
    }
    rep(i, 1, n) rep(j, 1, deg[i]) nds[dsu.find(i)].push_back(i);
    rep(i, 1, n) {
        if((int)nds[i].size() == 1) nd1.push_back(nds[i][0]);
        if((int)nds[i].size() > 1) nd2.push_back(nds[i]);
    }
    for(auto&& i : nd2) {
        for(int j = 1; j < (int)i.size(); j++) {
            if(nd1.empty()) return puts("-1")&0;
            dsu.merge(i[j], nd1.back());
            ans.emplace_back(i[j], nd1.back());
            nd1.pop_back();
        }
        nd1.push_back(i[0]);
    }
    if((int)nd1.size() > 2) return puts("-1")&0;
    dsu.merge(nd1[0], nd1[1]);
    ans.emplace_back(nd1[0], nd1[1]);
    rep(i, 1, n) if(!dsu.same(i, 1)) return puts("-1")&0;
    for(auto&& [u, v] : ans) printf("%d %d\n", u, v);
	return 0;
}
```

---

### 题解 2：题解：AT_abc239_f [ABC239F] Construct Highway

- 作者：LeslieDantes（UID 677089）
- 发布时间：2026-11-24 09:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4sdcralj

## 题意

给定一张稀疏图和数组 $d_i$，你需要补一些边使得这张图变成一棵树且每个点度数恰为 $d_i$，如果无解输出 $-1$。

## 题解

首先如果已知的边有环，或者原图的某个点度数大于 $d_i$，或者 $d_i$ 之和不等于 $2n-2$，显然直接无解。

然后可以用已知边把图分成若干个连通块，连通块容易用并查集维护，新的边只会在连通块之间连，并且**每条边连向连通块中具体哪个点对整棵树的结构没有影响**。因此我们可以把每个连通块看作一个点，记录整个块还需要连的度数，之后只要考虑连通块的连边就行。

下文中的“点”指的都是简化后的连通块，**连边的时候不将两个点合并为新的连通块**，“度数”指代连通块当前还需要连出的边数。后面会说怎么把连通块的连边转化为原图中点的连边。

考虑连一条新边的影响：

- 如果两个端点度数都为 $1$，这两个点随后都不能再连边，**除非这是最后一条边**，否则不能这么连。

- 如果恰好一个端点度数为 $1$，这么连一定是最优的，因为它“解决”了一个点，并且新的连通块还可以通过另一个点继续向外连边。

- 如果没有端点度数为 $1$，因为合法状态下每个点的度数都会在某一刻恰好为 $1$，所以用上一种方法连边更优。

综上，不难得出最终的连边策略：

- 如果有点度数大于 $1$：如果没有度数恰好为 $1$ 的点，无解；否则连向任意一个度数为 $1$ 的点。重复这个过程。

- 如果没有点度数大于 $1$：根据前面的分析，应该恰好两个点度数恰好为 $1$，否则无解。把它们连起来即可。

用两个队列存储度数大于 $1$ 和等于 $1$ 的点即可，$O(n\alpha(n))$ 复杂度。

::::info[怎么把连通块的连边转化为原图中点的连边]
可以用 `vector` 维护每个连通块需要连的点的可重集，记每个点还需要的度数为 $d'_i$，那么在它对应的连通块的 `vector` 中存入 $d'_i$ 个 $i$，这样后续连通块连边时任取 `vector` 中的一个点连边，并且删去这个点。整个连通块的度数也可以用 `vector` 的大小方便地维护。这是一个比较实用的技巧，具体可以参考代码。
::::

## 代码

```cpp
#include<iostream>
#include<numeric>
#include<vector>
#include<queue>
using namespace std;
int d[200005] , fa[200005] , nx[200005] , ny[200005];
vector<int> c[200005];
queue<int> q1 , q2;
int search(int u)
{
	return fa[u] == u ? u : fa[u] = search(fa[u]);
}
void quit() // 无解情况比较多，用一个函数执行
{
	cout << -1;
	exit(0);
}
int main()
{
	int n , m; cin >> n >> m;
	int s = 0;
	for (int i = 1; i <= n; i++) scanf("%d" , &d[i]) , s += d[i];
	if (s != n * 2 - 2) quit();
	iota(fa + 1 , fa + n + 1 , 1);
	while (m --)
	{
		int u , v; scanf("%d%d" , &u , &v);
		if (search(u) == search(v)) quit(); // 不能有环
		fa[search(u)] = search(v);
		d[u] -- , d[v] --;
		if (d[u] < 0 || d[v] < 0) quit();
	}
	for (int i = 1; i <= n; i++)
	{
		int t = search(i); // 用并查集的父亲结点表示连通块，无需重新编号
		while (d[i] --) c[t].push_back(i);
	}
	for (int i = 1; i <= n; i++)
	{
		if (i != search(i)) continue;
		if (!c[i].size()) quit();
		else if (c[i].size() == 1) q1.push(i);
		else q2.push(i);
	}
	int tot = 0;
	while (!q2.empty())
	{
		int u = q2.front();
		q2.pop();
		while (c[u].size() > 1)
		{
			nx[++ tot] = c[u].back();
			c[u].pop_back();
			if (q1.empty()) quit();
			ny[tot] = c[q1.front()][0];
			q1.pop(); // 一个度数大于1的点连向一个度数等于1的点
		}
		q1.push(u);
	}
	if (q1.size() != 2) quit(); // 恰好两个度数为1的点
	nx[++ tot] = c[q1.front()][0];
	q1.pop();
	ny[tot] = c[q1.front()][0];
	q1.pop();
	for (int i = 1; i <= tot; i++) printf("%d %d\n" , nx[i] , ny[i]);
	return 0;
}

//夹带私货：强烈推荐大家看姜文导演的7部电影，部部都是经典，尤其是《让子弹飞》《太阳照常升起》和《一步之遥》直接封神！
```

---

### 题解 3：题解：ABC239F Construct Highway

- 作者：Mirasycle（UID 502949）
- 发布时间：2024-12-04 18:37
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/335tcmgj

首先必须满足 $\sum deg_i=2n-2$，在此基础上不能成环。

先讲述一下无边限制的做法。

思考一个顺序使得连出来的不成环，很容易想到按照“度数序”，即度数大的当度数小的父亲。一开始的想法是按照度数从小往大做，每个点通过成为 $d_i-1$ 个点的父亲来消耗它的度数，最后剩一个度数来连其父亲。不过这是一个粗略的想法，实现不好就是错的，首先观察出任意时刻必然有度数为 $1$ 的点，所以我们上述的做法根本不需要往下连边，只需要每次取度数为 $1$ 的点往上连即可。

思考如果有若干给定边会怎么样，一个点显然不能和已有联通块内 $\ge 2$ 个点连边，所以我们用并查集维护联通块，然后把一个联通块当成一个整体跑上述算法即可。


```cpp
#include<bits/stdc++.h>
#define fi first
#define se second
using namespace std;
typedef long long ll;
const int maxn=2e5+10;
int n,m,d[maxn],vis[maxn]; ll sum=0;
queue<int> q[maxn],q1,q2;
struct DSU{
	int fa[maxn];
	void init(){ for(int i=1;i<=n;i++) fa[i]=i; }
	int find(int u){ return u==fa[u]?u:fa[u]=find(fa[u]); }
	bool merge(int u,int v){
		int f1=find(u),f2=find(v);
		if(f1==f2) return 0;
		fa[f1]=f2; return 1;
	}
}dsu;
int main(){
	cin>>n>>m; dsu.init();
	for(int i=1;i<=n;i++) cin>>d[i],sum+=d[i];
	if(sum!=2*n-2){ cout<<"-1"; return 0; }
	for(int i=1;i<=m;i++){
		int u,v; cin>>u>>v;
		d[u]--; d[v]--;
		if(d[u]<0||d[v]<0||!dsu.merge(u,v)){ cout<<"-1"; return 0; } 
	}
	for(int i=1;i<=n;i++){
		int z=dsu.find(i); if(!vis[z]) vis[z]=1;
		if(d[i]) vis[z]=2;
		while(d[i]--) q[z].push(i);
	}
	for(int i=1;i<=n;i++)
		if(vis[i]==1){ cout<<"-1"; return 0; } 
	for(int i=1;i<=n;i++){
		if(q[i].empty()) continue;
		if(q[i].size()==1) q1.push(q[i].front());
		else q2.push(i);
	}
	while(q1.size()){
		if(q1.size()==2&&q2.empty()){
			cout<<q1.front()<<" "; q1.pop();
			cout<<q1.front()<<endl; return 0;
		}
		int u=q1.front(); q1.pop();
		int v=q2.front(); q2.pop();
		cout<<u<<" "<<q[v].front()<<endl; q[v].pop(); 
		if(q[v].size()==1) q1.push(q[v].front());
		else q2.push(v);
	}
	return 0;
}

```

---

### 题解 4：[ABC239F] Construct Highway 题解

- 作者：Edgerb（UID 1354328）
- 发布时间：2026-11-20 23:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zt5wvlo4

# [ABC239F] Construct Highway 题解
刚学 prufer 序列，做到了这题，发现 prufer 序列的做法很自然，在这里提供一种 prufer 序列的做法。

## 题意简述
给定 $n$ 个点和 $m$ 条已加入的边，现在还需加入 $n-1-m$ 条边，并满足每个点的度数为 $du_i$，求任意一种加边方案，若无解则输出 $-1$。

## 分析
### Step1
观察题面，我们可以得出我们是要构造一颗树，且要满足度数要求。  
既然是树那就有不少性质可以用。首先是判断无解：
1. 不能成环，合并给定边时用并查集维护。
2. 点的剩余可用度数不能为负，再记录一下合并给定边时的度数 $cdu_i$，然后每个相减判断一下就行。
3. 树要联通，这就说明每个联通块必须还能和其他联通块相连，这就需要满足联通块内有点的度数还未被满足，需要连边，即若一个联通块内部任意点 $u$，满足 $cdu_u-du_u=0$，则无解。
4. 要满足度数和等于边数两倍，即若 $\sum du_u\ne 2(n-1)$，则无解。

### Step2
连边时我们会发现还有一些限制，就是边不能连接同一联通块的点，我们就考虑消去这些限制。  
我们会发现，每个联通块与另一个联通块最多存在一条边，联通块不会成环，也都最终联通，这与联通块内部哪个点具体被连接没有关系，整体形态满足树的结构。也就是说，我们能把联通块视为一个新点，将每个联通块的点缩在一起，而一个联通块 $S$ 的度数也就为 $sdu_S=\sum_{u\in S}du_u-cdu_u$。这下连接联通块就没有限制了，因为我们只需要知道一个联通块和哪个联通块有边，且满足了度数要求就行，因为和具体连接哪两个点无关，可以贪心配对。

### Step3
这下问题就转化成了如何在已知节点度数的情况下，构造一颗树。直接构造不好构造，我们就考虑有什么是和树互相一一映射。  
这我们自然会想到 prufer 序列，同时度数要求也很好满足，只要出现次数在序列里为 $sdu_S-1$ 就行，而又因为没有限制，所以内部顺序随便排，我们直接一次加入对应数量的对应节点编号就行，这样就可以得出 prufer 序列了。然后还原出树也是很简单的。

复杂度的话因为只用到了并查集，同时 prufer 序列的构造和还原也可以做到线性，所以没有问题。

::::success[代码]
```cpp line-numbers
#include <bits/stdc++.h>
#define pii pair<int, int>
using namespace std;
const int N = 2e5 + 5, Mod = 1e9 + 7;
int n, m;
int du[N], cdu[N], ndu[N], subcnt[N];
int id[N], bel[N], tot;
int prufer[N], prucnt, fa[N];
vector<int> sub[N];
vector<pii> ans;

struct Dsu{
    int fa[N], siz[N];
    inline void clear(){for(int i = 1;i <= n;i++) fa[i] = i, siz[i] = 1;}
    inline int find(int x) {x == fa[x] ? x : fa[x] = find(fa[x]);}
    inline int merge(int x, int y){
        int rtx = find(x), rty = find(y);
        if(rtx == rty) return 1;
        if(siz[rtx] > siz[rty]) swap(rtx, rty);
        fa[rtx] = rty; siz[rty] += siz[rtx];
        return 0;
    }
}dsu;

signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin>> n>> m;
    int flag = 0, sdu = 0;
    for(int i = 1;i <= n;i++){
        cin>> du[i];
        sdu += du[i];
    }
    if(sdu != 2 * (n - 1)) flag = 1;
    for(int i = 1;i <= m;i++){
        int u, v; cin>> u>> v;
        if(dsu.merge(u, v)){
            flag = 1;
            break;
        }
        cdu[u]++, cdu[v]++;
    }
    
    for(int i = 1;i <= n;i++){
        int r = dsu.find(i);
        if(!id[r]){
            id[r] = ++tot;
        }bel[i] = id[r];
    }
    for(int i = 1;i <= n;i++){
        int rem = du[i] - cdu[i];
        if(rem < 0) {flag = 1; break;}
        ndu[bel[i]] += rem;
    }
    for(int i = 1;i <= tot;i++) if(ndu[i] < 1 || ndu[i] > tot - 1) {flag = 1; break;}
    if(flag) {cout<< -1; return 0;}
    for(int i = 1;i <= n;i++){
        int rem = du[i] - cdu[i];
        for(int j = 1;j <= rem;j++){
            sub[bel[i]].push_back(i);
        }
    }
    for(int i = 1;i <= tot;i++){ // 任意prufer序列都可以得到对应合法树,所以直接根据所需度数放进去
        for(int j = 1;j <= ndu[i] - 1;j++) prufer[++prucnt] = i;
    }
    int now = 0;
    while(ndu[now] != 1) now++;
    int lf = now;
    for(int i = 1;i <= tot - 2;i++){ // 还原prufer序列,构造树
        fa[lf] = prufer[i];
        if(--fa[lf] == 1 && fa[lf] < now) lf = fa[lf];
        else {++now; while(ndu[now] != 1) now++; lf = now;}
    }

    for(int i = 1;i <= tot;i++){
        int u = sub[i][subcnt[i]++], v = sub[fa[i]][subcnt[fa[i]]++];
        ans.push_back({u, v});
    }
    for(auto[u, v] : ans) cout<< u<< ' '<< v<< '\n';
    return 0;
}
```
::::

---

