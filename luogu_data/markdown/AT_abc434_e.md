# AT_abc434_e [ABC434E] Distribute Bunnies

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 图论建模
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc434_e

## 题目描述

有 $N$ 只编号为 $1$ 到 $N$ 的兔子站在数轴上。第 $i$ 只兔子站在坐标 $X_i$ 处，多个兔子可能站在同一个坐标上。  
每只兔子有一个称为“跳跃力”的参数，第 $i$ 只兔子的跳跃力为 $R_i$。  
现在，所有兔子各跳一次。当一只位于坐标 $x$，跳跃力为 $r$ 的兔子跳跃时，它可以跳到 $x+r$ 或 $x-r$ 的位置。  
如果你可以自由选择每只兔子跳到哪个坐标，问所有兔子跳完后，最多能有多少个不同的坐标上有兔子。

## 输入格式

输入从标准输入读入，格式如下：

> $N$  
> $X_1$ $R_1$  
> $X_2$ $R_2$  
> $\vdots$  
> $X_N$ $R_N$

## 输出格式

输出一个整数，表示所有兔子跳跃后，最多可能有多少个不同的坐标上有兔子。

## 样例

### 样例输入 #1

```text
3
4 1
2 3
4 5
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
6
2 1
3 2
6 1
5 2
4 3
4 1
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
10
1000000000 1000000000
1000000000 1
-1000000000 1000000000
-1000000000 1
0 1
2 1
1 2
4 1
3 2
4 3
```

### 样例输出 #3

```text
9
```

## 提示

### 样例解释 1

如果每只兔子的跳跃方式如下，可以获得最大不同坐标数 $3$。

- 兔子 1 跳到 $4 - 1 = 3$。
- 兔子 2 跳到 $2 + 3 = 5$。
- 兔子 3 跳到 $4 - 5 = -1$。

### 样例解释 2

如果每只兔子的跳跃方式如下，可以获得最大不同坐标数 $4$。

- 兔子 1 跳到 $2 - 1 = 1$。
- 兔子 2 跳到 $3 + 2 = 5$。
- 兔子 3 跳到 $6 + 1 = 7$。
- 兔子 4 跳到 $5 + 2 = 7$。
- 兔子 5 跳到 $4 - 3 = 1$。
- 兔子 6 跳到 $4 - 1 = 3$。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $-10^9 \leq X_i \leq 10^9$
- $1 \leq R_i \leq 10^9$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：azky2026（UID 1534256）
- 发布时间：2025-12-02 10:07
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/gbyvu2qb

## 题意

有 $n$ 只兔子，第 $i$ 只兔子的坐标为 $x_i$，跳跃能力为 $r_i$。一次跳跃中，第 $i$ 只兔子可以选择跳到位置 $x_i - r_i$ 或 $x_i + r_i$。  
若所有兔子各跳一次，求跳完后所有兔子所在的不同位置的最大可能数量（即尽量让兔子们不落在同一个位置）。

## 分析

问题可以转化为以下模型：  
有 $n$ 只兔子和编号在 $[-10^9,10^9]$ 范围内的 $2\times 10^9+1$ 个“物品”，第 $i$ 只兔子可以选择两个物品 $x_i - r_i$ 与 $x_i + r_i$ 之一。每只兔子必须选一个物品，每个物品至多被一只兔子选中。求最多有多少只兔子能选中不同的物品（即不同的坐标）。

首先考虑一种简单情形：若某个物品只被一只兔子选中，那么最优方案显然是让这只兔子取走该物品。此时，这只兔子的另一个可选物品便可以被释放出来，可能让给其它兔子。

如果直接模拟这一过程，每次可能只能确定一只兔子的选择，最坏情况需要 $O(n^2)$ 次操作。  
为了避免重复遍历，我们可以用 DFS 来处理：当确定一只兔子选择某个唯一物品后，它释放出的另一个物品可能又成为其它兔子的唯一选择，这个过程可以递归进行。

完成上述唯一物品分配后，剩下的每个物品至少被两只兔子选中。可以证明，此时剩下的所有物品都能被兔子选中。

**证明（反证法）**：  
假设存在某个物品最终无法被选中。由于兔子数量不超过物品数量（每只兔子选一个），若出现空缺，则必然存在重复选择。我们可以通过交换的方式，将空缺逐步调整到重复选择的位置，从而消除空缺，这与假设矛盾。因此，不存在无法被选中的物品。 $\textbf{证毕}$ 。

于是，最终答案 = （通过唯一物品确定的兔子数量）+（剩余被兔子选过的物品数量）。

## 代码

时间复杂度 $O(n)$（忽略 `unordered_map` 的常数）。 

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

unordered_map<int, unordered_set<int>> um; // 物品 -> 可选的兔子集合
vector<pair<int, int>> x;                 // 每只兔子的两个选择
unordered_set<int> us;                    // 剩余被选过的物品
vector<bool> vis;                         // 兔子是否还未确定
int n, ans = 0;

void DFS(int u) {
    if (um[x[u].first].size() == 1) {    // 第一个选择是唯一物品
        um.erase(x[u].first);             // 该物品被确定
        um[x[u].second].erase(u);         // 从第二个选择中移除该兔子
        vis[u] = false;                   // 标记该兔子已确定
        ans++;                            // 确定兔子数 +1
        if (um[x[u].second].size() == 1) {
            DFS(*um[x[u].second].begin()); // 第二个选择变为唯一物品，递归处理
        }
    } else if (um[x[u].second].size() == 1) {
        swap(x[u].first, x[u].second);    // 保证先判断唯一物品
        DFS(u);
    }
    return;
}

signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n;
    x.resize(n + 1);
    vis.resize(n + 1, true);
    for (int i = 1; i <= n; i++) {
        int a, b;
        cin >> a >> b;
        x[i] = {a - b, a + b};
        um[a - b].insert(i);
        um[a + b].insert(i);
    }

    // DFS 处理所有唯一物品
    for (int i = 1; i <= n; i++) {
        if (vis[i]) {
            DFS(i);
        }
    }

    // 统计剩余被选过的物品
    for (int i = 1; i <= n; i++) {
        if (vis[i]) {
            us.insert(x[i].first);
            us.insert(x[i].second);
        }
    }

    cout << ans + us.size() << "\n";
    return 0;
}
```
本文使用 deepseek 润色。

---

### 题解 2：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：guoguo160（UID 1128559）
- 发布时间：2025-12-04 23:37
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/t0o1f84v

# AT_abc434_e 题解

## 思路

我们先通过~~歪门邪道~~猜想一下这个题的思路。

具体获取方法，就是交一下这个题，发现出现了以下字样:

![image](https://raw.gitcode.com/guoguo160/PicUpload/raw/main/Pic2/20251204231642910.png)

于是猜想，是否是图论建模题目。因为这样的字样，只有在图论问题中才可能出现。

## 正解

我们发现，有用的点貌似只有 $x + r$ 和 $x - r$ 两个点，原来的点是什么，我们并不关心。

所以，我们把所有的可能的答案上的点取出来，对于每两个从同一个 $x$ 中得到的点连一条边。

这个问题就变成了，对于每一条边，选择一个端点，并且染上色，并且要使得染色的点尽可能多。

很容易发现，这个图可能不是一个连通块，而是多个连通块组成的。

然而，因为每个连通块的边和其他的连通块中的边都是独立的，所以每个连通块都是独立的。

那么，我们分开连通块考虑。

对于每个连通块，分类讨论这个连通块是什么样的形式。

--------------

### 情况一：连通块是一棵树

考虑以下的情况。

![image](https://raw.gitcode.com/guoguo160/PicUpload/raw/main/Pic2/20251204232148805.png)

对于每一条边，我们绑定选其下面的点，那么最多覆盖总点数减去一个的点的数量，这样肯定是最优的。

我们发现，无论我们怎么选，都不能使得选的点数大于边的数量（这是废话），所以这样就是最优解了。

### 情况二：连通块不是一棵树

既然不是一颗树，那么肯定就是一棵树加上若干条边，因为树是最小的能使得这么多点联通的图，所以，我们考虑把第二种情况巧妙地转化到第一种情况上。

既然是一棵树加上若干条边，我们就选取一棵生成树，其根节点和这棵生成树的外面的点有连边，那么对于生成树内部，和情况一一样，我们上色。

但是对于根节点，我们绑定上从根节点往外的那条边，那么就能把根节点也涂上色，换言之，这个图被整个涂上了。

----------------------------------------

所以我们对于每个连通块分开考虑，如果是一棵树，就可以把它的点数减去一加到答案里面，否则把点数加到答案里面。

这个可以用简单的并查集维护，或者是暴力离散化建图然后进行深搜。

## Code

::::warning[警告：抄袭别人代码可耻]
```cpp
#include <bits/stdc++.h>

#define int long long 

#define likely(x) __builtin_expect(!!(x),1)

#define unlikely(x) __builtin_expect(!!(x),0)

using namespace std;

const int N = 2e5 + 10;

int n;
vector<int> e[N << 1];//n * 2
int lsh[N << 1];
int cnt;//离散化大小
int x[N], r[N];
int vis[N << 1];
int sz;
int res;

void readin() {
    cin >> n;
    for (int i = 1; i <= n; ++i) {
        cin >> x[i] >> r[i];
    }
}

void preprocess() {
    //离散化&连边
    for (int i = 1; i <= n; ++i) {
        lsh[++cnt] = x[i] - r[i];
        lsh[++cnt] = x[i] + r[i];
    }
    sort(lsh + 1, lsh + cnt + 1);
    cnt = unique(lsh + 1, lsh + cnt + 1) - lsh - 1;
    for (int i = 1; i <= n; ++i) {
        int vertex1 = lower_bound(lsh + 1, lsh + cnt + 1, x[i] - r[i]) - lsh;
        int vertex2 = lower_bound(lsh + 1, lsh + cnt + 1, x[i] + r[i]) - lsh;
        e[vertex1].push_back(vertex2);
        e[vertex2].push_back(vertex1);
    }
}

//dfs判断是否是树

bool dfs(int now, int frm) {
    sz++;
    int rtx = 0;
    vis[now] = 1;
    for (auto k : e[now]) {
        if (vis[k] == 0) {
            rtx |= dfs(k, now);
        }
        else {
            if (k != frm)
                rtx = 1;
        }
    }
    return rtx;//0为树，1不是
}

void calculate() {
    for (int i = 1; i <= cnt; ++i) {
        if (vis[i] == 0) {
            sz = 0;
            int is_tree = 1 - dfs(i, 0);
            if (is_tree == 1) {
                res += sz - 1;
            }
            else {
                res += sz;
            }
        }
    }
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    readin();
    preprocess();
    calculate();
    cout << res << "\n";
    return 0;
}
```
::::

---

### 题解 3：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：#SUSPENDED#（UID 1357674）
- 发布时间：2025-12-01 21:42
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vurb1skm

~~赛时又双叒叕没切出来。~~

其实是图论。

对于每只兔子，把它能到达的两个坐标连在一起。例如 $x=4$，$r=1$ 的兔子，就要在 $3$ 和 $5$ 之间连一条边。

这样问题就变成给每条边的其中一个端点染色，问最多有多少个点被染色。

可以考虑每个连通块：

如果这个连通块是一棵树，随便选一个点当作根，显然每条边都染深度更深的点可以让答案最大。设这个连通块有 $n$ 个点，答案即为 $n-1$。

如果不是树，可以在连通块里随便选一棵生成树。此时随便选一条非树边 $(u,v)$，让 $v$ 成为生成树的根，并令每条边中更深的端点染上色。这时，$v$ 就不会被染色，所以再让 $(u,v)$ 选择 $v$ 这个端点染色。设这个连通块有 $n$ 个点，生成树里的答案为 $n-1$，加上 $v$ 点，答案即为 $n$。

每个连通块答案累加即可。

存图可以用 `map`，连通块可以用并查集维护。

## Code

```cpp
#include<bits/stdc++.h>
#define ull unsigned long long
#define ll long long
#define pb push_back
#define eb emplace_back
#define mkp(x,y) make_pair((x),(y))
#define pii pair<int,int>
#define pil pair<int,ll>
#define pli pair<ll,int>
#define pll pair<ll,ll>
#define fi first
#define se second
#define fir first
#define sec second
#define il inline
#define re register
#define rep(x,st,en) for(int x=st;x<=en;++x)
#define down(x,st,en) for(int x=st;x>=en;--x)
//#define mp(x,y) make_pair((x),(y))
//#define int long long
using namespace std;
int n;
map<ll,ll> fa,siz,edge;//并查集，siz是点数，edge是边数 
map<ll,bool> vis;
il ll find(ll x){
	return fa[x]==x?x:fa[x]=find(fa[x]);
}
il void merge(ll x,ll y){
	x=find(x),y=find(y);
//	cout<<siz[x]<<' '<<edge[x]<<' '<<siz[y]<<' '<<edge[y]<<"\n";
	++edge[x];
	if(x!=y){
		fa[y]=x;
		siz[x]+=siz[y];
		edge[x]+=edge[y];
	}
//	cout<<x<<", fa:"<<find(x)<<" siz:"<<siz[fa[x]]<<" edge:"<<edge[fa[x]]<<'\n';
}
signed main(){
	scanf("%d",&n);
	set<ll> st;
	rep(i,1,n){
		ll a,b;
		scanf("%lld%lld",&a,&b);
		st.insert(a-b);
		st.insert(a+b);
		if(fa.find(a-b)==fa.end())fa[a-b]=a-b,siz[a-b]=1,edge[a-b]=0;//没出现过，初始化 
		if(fa.find(a+b)==fa.end())fa[a+b]=a+b,siz[a+b]=1,edge[a+b]=0;
		merge(a-b,a+b);//连接 
	}
	ll ans=0;
	for(ll i:st){//遍历连通块 
//		cout<<i<<", fa:"<<find(i)<<" siz:"<<siz[fa[i]]<<" edge:"<<edge[fa[i]]<<'\n';
		if(!vis[find(i)]){
			vis[fa[i]]=1;
			if(edge[fa[i]]==siz[fa[i]]-1)ans+=siz[fa[i]]-1;//是一棵树 
			else ans+=siz[fa[i]];//不是树 
		}
	}
	printf("%lld",ans);//输出 
	return 0;//结束 
}

```

[AC Submission](https://atcoder.jp/contests/abc434/submissions/71352480)

---

### 题解 4：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：kuaiCreator（UID 172240）
- 发布时间：2025-12-06 14:28
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/mgxqegh3

## 题目大意
坐标轴上有 $n$ 只兔子，第 $i$ 只兔子在 $x_i$ 可以向左或向右跳跃 $r_i$ 的距离。问最多可以使得多少个不同的位置有兔子。

## 解题思路
考虑将兔子跳跃后能到达的两个位置抽象为顶点，跳跃决策抽象为边。题目会变成对于每条边选择一个顶点进行染色，问图中最多会有多少个顶点会被染色。

考虑对于抽象出图中的连通块为链或树的情况，存在 $n$ 个顶点 $n-1$ 条边，故能染色的顶点数等于边数。若连通块中有环则顶点数一定小于等于边数，那么所有的顶点都会被染色。

答案就是算出图中有多少个连通块是链或是树，然后用建出来的图的顶点个数减去即可。

这里可以用深度优先搜索判断连通块是否有环。

**需要注意：** 顶点的编号可能会很大，可以用集合`set`维护可能出现的顶点去重然后离散化，或者用`map<int,set<int>>`来存图。

---

### 题解 5：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：#SUSPENDED#（UID 1029225）
- 发布时间：2025-12-06 11:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ljb4r7oy

# [ABC434E] Distribute Bunnies 题解
## 题目大意
给定 $N$ 只兔子，第 $i$ 只兔子初始位于坐标 $X_i$，具有跳跃力 $R_i$。每只兔子可以跳到 $X_i + R_i$ 或 $X_i - R_i$ 的位置。我们需要为每只兔子选择一个目标位置，使得最终有兔子的位置数量最大化。
## 问题转化
对于第 $i$ 只兔子，定义其两个可能的落点为：
- 左落点 $L_i = X_i - R_i$
- 右落点 $R_i' = X_i + R_i$

我们可以将所有可能的落点视为**顶点**，每只兔子视为连接两个顶点的一条**边**。问题转化为：

> 给定一个无向图 $G = (V, E)$，其中 $|E| = N$，每条边必须选择一个端点，目标是最大化被选择的端点集合的基数。
## 图论模型
对于图 $G$ 中的一个连通分量 $C$，设其有 $c$ 个顶点和 $m$ 条边。我们需要为每条边指定一个端点，使得被选择的顶点数量最大化。

**关键结论**：对于连通分量 $C$，最大可选择的顶点数量为 $\min(c, m)$。

**证明**：
1. 当 $m \ge c$ 时，由于图连通，我们可以构造方案使所有 $c$ 个顶点都被选择：
   - 选取 $C$ 的一棵生成树（包含 $c-1$ 条边）
   - 对于生成树中的每条边，指定其远离根的端点
   - 剩余的边可以用来指定根节点
   
2. 当 $m < c$ 时，最多只能选择 $m$ 个不同的顶点：
   - 每条边最多贡献一个不同的顶点
   - 通过从叶子节点开始分配，可以达到 $m$ 个不同顶点

因此，整个问题的答案为：
$$
\text{ans} = \sum_{C \in \text{components}(G)} \min(|V(C)|, |E(C)|)
$$
## 代码实现
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
struct DSU{
	vector<ll> p,vc,ec;
	DSU(ll n){
		p.resize(n),vc.resize(n,1),ec.resize(n,0);
		for(ll i=0;i<n;i++)p[i]=i;
	}
	ll find(ll x){
		if(p[x]!=x)p[x]=find(p[x]);
		return p[x];
	}
};
vector<ll> pos;
ll gi(ll x){
	return lower_bound(pos.begin(),pos.end(),x)-pos.begin();
}
int main(){
	ll N;
	scanf("%d",&N);
	vector<pair<ll,ll>> r(N);
	for(ll i=0,X,R;i<N;i++){
		scanf("%lld%lld",&X,&R);
		ll a=X-R,b=X+R;
		r[i]={a,b},pos.push_back(a),pos.push_back(b);
	}
	sort(pos.begin(),pos.end());
	pos.erase(unique(pos.begin(),pos.end()),pos.end());
	ll M=pos.size();
	DSU B(M);
	for(ll i=0;i<N;i++){
		ll a=r[i].first,b=r[i].second;
		ll u=gi(a),v=gi(b),ru=B.find(u),rv=B.find(v);
		if(ru==rv)B.ec[ru]+=1;
		else B.p[rv]=ru,B.vc[ru]+=B.vc[rv],B.ec[ru]+=B.ec[rv]+1;
	}
	ll ans=0;
	for(ll i=0;i<M;i++)if(B.p[i]==i)ans+=min(B.vc[i],B.ec[i]);
	printf("%lld",ans);
	return 0;
}
```
时间复杂度：$O(N \log N)$，可以过。

---

### 题解 6：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：GY程袁浩（UID 566363）
- 发布时间：2025-12-02 18:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vyd6g520

### Sol 1

相当于对于每个兔子，要么跳到 $x-r$ 要么跳到 $x+r$。

我们希望兔子尽量不重复，因为重复的兔子无贡献。因此当且仅当一个兔子到达一个之前没有兔子的位置才存在贡献。

转化为二分图，离散化后使用 dinic 是可以解决的。

### Sol 2

另一种做法，**对 $x-r$ 和 $x+r$ 连边**。最后得到若干个连通块。同一个连通块里面，假设有 $n$ 点，$m$ 边。则若为一棵树，只能有 $n-1$ 个点被选。否则可以全选 $n$ 点。因此我们对于每个连通块看一下是不是树就行了，用并查集轻松实现。

难点在第一步转化。

[通过代码](https://atcoder.jp/contests/abc434/submissions/71373412)。

---

### 题解 7：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：wyyinput（UID 1077933）
- 发布时间：2025-12-02 22:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dkkcmgjg

看不出来是图论。

对于每一只兔子 $i$，它可能到达的点为 $x_i-r_i$ 或 $x_i+r_i$。根据题意，这两个位置兔子只能选一个。

把这个问题搬到图上，这两个点就是图中的节点，之间有边。对于每条边，只能将一个端点染色，求最终染色点数最大值。只需要对每个连通子图单独讨论，因为两两子图间不会相互影响。

- 如果连通子图是一棵树，根据贪心，把除根结点外所有点染色。那无论选定哪个点作为根节点，都只能染子图大小减一个点。

- 否则，随便找到一个生成树（写代码时不需要找），那么选定一个连接了不在生成树的边集内的边的点，作为根节点。那么根节点可被这条边染色，其余点与前文的树染色方法相同。因此，子图内的点均可染色。

判树直接判边数是否为点数减一即可。此题可能需要离散化，这里不做介绍。

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define ull unsgined ll
#define pii pair<int,int>
#define pli pair<ll,int>
#define pil pair<int,ll>
#define fi first
#define se second
#define gtc getchar
#define ptc putchar
using namespace std;
const int N=4e5+5;
int n;
int x,r;
int id;
map<int,int> mp;
vector<int> e[N];
bool vis[N];
int siz,cnt;
int ans;
void dfs(int now){
	for(int i:e[now]){
		++cnt;
		if(!vis[i]){
			vis[i]=1;
			++siz;
			dfs(i);
		}
	}
	return;
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d%d",&x,&r);
		if(!mp[x-r]){
			mp[x-r]=++id;
		}
		if(!mp[x+r]){
			mp[x+r]=++id;
		}
		e[mp[x-r]].push_back(mp[x+r]);
		e[mp[x+r]].push_back(mp[x-r]);
	}
	for(int i=1;i<=id;i++){
		if(!vis[i]){
			vis[i]=1;
			siz=1;
			cnt=0;
			dfs(i);
			cnt/=2;
			ans+=siz-(cnt+1==siz);
		}
	}
	printf("%d\n",ans);
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc434/submissions/71400965)。

---

### 题解 8：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：Tjaweiof（UID 550933）
- 发布时间：2025-12-02 20:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a3zda1b2

# AT_abc434_e
[题目传送门](https://www.luogu.com.cn/problem/AT_abc434_e)

场切。

这种题，怎么说呢，多做了就会了。

考虑把每只兔子能跳到的两个点连边，那么就是每条边要选择一个点。

考虑一个连通块，设 $n$ 为点数，$m$ 为边数，显然 $m\ge n-1$：

- 如果 $m=n-1$，树，显然每个边都可以对应到一个点，答案为 $m$；

- 如果 $m=n$，基环树，环上容易选择，剩余和树一样，显然可以对应，答案为 $m$。

- 如果 $m>n$，考虑随机去掉 $m-n$ 条边（需要保证最后联通，显然可以做到），就是基环树，于是答案为 $n$。

全部加起来就行了。

## Code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define FILE(x) freopen(x".in", "r", stdin);freopen(x".out", "w", stdout);
int n, ans;
map <int, bool> vis;
map <int, int> sz, sz2;
map <int, vector <int> > e;
set <int> st;
void dfs(int x){
	vis[x] = true;
	sz[x]++;
	for (int u : e[x]){
		sz2[x]++;
		if (!vis[u]){
			dfs(u);
			sz[x] += sz[u];
			sz2[x] += sz2[u];
		}
	}
	return;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	int x, r;
	cin >> n;
	for (int i = 1; i <= n; i++){
		cin >> x >> r;
		st.insert(x - r);
		st.insert(x + r);
		e[x - r].push_back(x + r);
		e[x + r].push_back(x - r);
	}
	for (int u : st){
		if (!vis[u]){
			dfs(u);
			ans += min(sz[u], sz2[u] >> 1);
		}
	}
	cout << ans;
	return 0;
}
```

---

### 题解 9：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：UltimaRatio（UID 985846）
- 发布时间：2025-12-02 14:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yo8q2v1y

## 题意

在一条数轴上有 $N$ 只兔子，编号为 $1$ 至 $N$。兔子 $i$ 位于坐标 $X_i$。同一坐标上可以有多只兔子。
兔子有一个名为跳跃能力的参数，兔子 $i$ 的跳跃能力为 $R_i$。
由此可见，所有兔子每只都正好跳了 $1$ 次。在坐标 $x$ 处具有跳跃力 $r$ 的兔子跳跃并移动到坐标 $x+r$ 或 $x-r$ 处。
当每只兔子都可以自由选择跳到哪个坐标时，求所有兔子跳完后，兔子所处的不同坐标的最大可能数。

## 思路

考虑把问题转换成图论问题。

对于每一只兔子 $i$，它可能到达的点为 $x_i+r_i $ 和 $x_i-r_i$。我们把这两个点抽象成图中的节点，把兔子抽象成无向边，题目便变成了这样：对于每个点，我们要选择其向外连出的一条边，求所有这样生成的图中包含的节点数的最大值。

上面的转换至关重要，是解题的突破口，请务必确认理解后再继续阅读。

以下的内容全部假设图的点数为 $N$，边数为 $M$。

我们考虑转换后的问题。先考虑单个连通块的解法。

### 讨论一：图中有环

我们先考虑图就是一个环（环内节点个数大于 $2$）的情况。显然，对于每条边，我们只需沿顺时针的方向或逆时针的方向依次选，一定可以选出所有点，答案就是 $N$。

接下来考虑往环上挂点（基环树）。对于每个点，我们要把它挂在环上，就必须添加一条边使之与原来的基环树相连，这些点就可以直接选择那些负责把它们挂到基环树上的边，因此它们也会成为生成图中的点，答案依然为 $N$。

考虑往环上挂环。显然每个环可以单独考虑，中间那条边没有影响，答案仍然为 $N$。

考虑在上面的讨论中乱加边。由于答案最大就为 $N$，因此不会对答案产生影响。

需要声明的是，在上面有可能出现冗余的讨论，在这个题中根本不会出现的情况我也讨论了。这显然不会对答案产生影响。有人可能觉得这样冗余的讨论是不是太麻烦了，实则不然，想题目中可能出现什么真实情况才麻烦。

~~其实是懒得舍去了。~~

### 讨论二：图中无环（即图为树）

接下来讨论图是一棵树的情况。

对于每个点，我们让其通向父节点的边选择它。由于除根节点外，每个节点都有父节点，则除父节点外，所有点都会产生贡献。由于所有的边都在上面的选择中用尽了，根节点一定无法产生贡献，答案就是 $N-1$。由于图是树，答案为 $M$。

## 实现

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
#define double long double
#define fi first
#define se second
#define pii pair<int,int>
#define endl '\n'
using namespace std;
const int N=400005;
int n,x,r,sz,m;
int u[N],v[N],p[N],c[N],e[N];
map<int,int>mp;//李三花数组 
int find(int x){
	return p[x]==x?x:p[x]=find(p[x]);//路径压缩 
}
void unite(int a,int b){
    a=find(a),b=find(b);
    if(a==b){
		e[a]++;
		return;
	}
    if(c[a]<c[b])swap(a,b);//按秩合并 
    p[b]=a,c[a]+=c[b],e[a]+=e[b]+1;
    return ;
}
signed main(){
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n;
    vector<int>a;
    for(int i=0;i<n;i++){
        cin>>x>>r;
        u[i]=x-r,v[i]=x+r;
        a.push_back(u[i]);//建图 
        a.push_back(v[i]);//建图 
    }
    sort(a.begin(),a.end());//离散化 
    a.erase(unique(a.begin(),a.end()),a.end());//李三花 
    m=a.size();
    for(int i=0;i<m;i++){
		mp[a[i]]=i,p[i]=i,c[i]=1,e[i]=0;
	}
    for(int i=0;i<n;i++){
		unite(mp[u[i]],mp[v[i]]);//连边 
	}
    int ans=0;
    for(int i=0;i<m;i++){
		if(p[i]==i){
			ans+=e[i]>=c[i]?c[i]:c[i]-1;//统计答案 
		}
	}
    cout<<ans<<endl;
    return 0;
}
```
.

---

### 题解 10：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：_Bright_（UID 1060741）
- 发布时间：2025-12-01 16:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s09mfg5v

## 题意

数轴上有 $N$ 只兔子，分别位于坐标 $X_1,X_2, \dots ,X_N$，然后每只兔子都会跳跃**一次**，第 $i$ 只兔子将会跳到坐标 $X_i+R_i$ 或 $X_i-R_i$，你可以自由安排每只兔子向左还是向右跳跃，求最后**最多**有多少个**不同的**位置上有兔子。

## 分析

对于题意的进一步理解：对于第 $i$ 只兔子，它最后要么在 $X_i+R_i$，要么在 $X_i-R_i$。于是原问题可以抽象为：有 $N$ 个数对 $(X_i+R_i,X_i-R_i)$，在每个数对中进行二选一，一共选出 $N$ 个数，最大化选出的**不同的数**的数量。

对于上面的模型问题，~~不知道为什么~~想到转图论，对于每个数对 $(a,b)$，建一条连接 $a$ 和 $b$ 的无向边，那么原问题就又转变为：对于每条边，它可以将它的两个端点**之一**打上标记，求最多有多少个点能被打上标记。

我们不考虑没有边连接的孤点，即没有出现在任何数对中的点，因为它们不可能被标记。

分析一个性质：一个环上的所有点一定都能被打上标记，进而，一个**点数大于 $1$** 的**边双连通分量**的所有点都能被这个 e-dcc 内部的边打上标记（因为每个点都一定在至少一个环上）。

然后可以缩点，那么整个图变成一个**森林**，原图中的**每个连通块**都会变成一棵树，对于每棵树，**它由若干个 e-dcc 组成**，而点数大于 $1$ 的 e-dcc 包含的所有点都能在其内部被标记，只有点数为 $1$ 的 e-dcc 包含的点不能依靠内部被标记，它必须**依靠树上的边**。

- 如果这棵树上有至少一个点数大于 $1$ 的 e-dcc，那么我们将其中一个钦定为根，这样，每个点数为 $1$ 的 e-dcc 都能找到一条**连接其与其父节点**的边，利用它把自己标记。因此，这种情况下，这棵树所有点都可以被标记。
- 如果这棵树所有 e-dcc 的点数都为 $1$，那么最优策略是随便提起一个 e-dcc 作为根，剩下的 e-dcc 都可以利用**连接其与其父节点**的边标记自己，这样每条边都被利用到了，因此最优。这种情况下，这棵树只有 $1$ 个根结点不能被标记，其它点都可以被标记。另外，**这种情况其实就是原图中某个连通块本来就是一棵树**，否则连通块中一定会出现环，从而产生点数大于 $1$ 的 e-dcc。

综上，我们对于原图中的每个连通块，记它包含 $s$ 个点，如果它是一棵树，那么有 $s-1$ 个点能被标记，否则 $s$ 个点都能被标记。累加统计即可。

由于数对的值域很大，达到 $\pm 2 \times 10^9$，产生的点的编号也会很大，我们可以用类似离散化的方法处理，最多有 $2N$ 的不同的点。

## 代码

时间复杂度 $O(N \log N)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long

int n;
int fa[400005];
int esiz[400005];	//esiz[x] 表示以 x 为代表的连通块包含的边数 
int vsiz[400005];	//vsiz[x] 表示以 x 为代表的连通块包含的点数 
bool vis[400005];	//vis[x] 表示以 x 为代表的连通块是否被统计过答案 

unordered_map<int,int> lsh;
int cnt;			//建立的点的个数 

int zcfind(int r)
{
	if (fa[r]==r) return r;
	else return fa[r]=zcfind(fa[r]);
}

void zcunion(int r1,int r2)
{
	esiz[r1]+=esiz[r2];
	vsiz[r1]+=vsiz[r2];
	fa[r2]=r1;
	return;
}

int main()
{
	scanf("%d",&n);
	for (int i=1,x,r;i<=n;i++)
	{
		scanf("%d%d",&x,&r);
		
		int t1=x-r;
		if (lsh.find(t1)==lsh.end())	//离散化，如果 t1 在之前没有出现过，给 t1 分配一个新的对应的点编号 
		{
			lsh[t1]=++cnt;
			fa[lsh[t1]]=lsh[t1];
			vsiz[lsh[t1]]=1;
		}
		int t2=x+r;
		if (lsh.find(t2)==lsh.end())	//离散化，同上 
		{
			lsh[t2]=++cnt;
			fa[lsh[t2]]=lsh[t2];
			vsiz[lsh[t2]]=1;
		}
		
		int r1=zcfind(lsh[t1]);
		int r2=zcfind(lsh[t2]);
		esiz[r1]++;						//以 r1 为代表的连通块里新增了一条边 
		if (r1!=r2) zcunion(r1,r2);
	}
	
	int ans=0;
	for (int i=1;i<=cnt;i++)
	{
		int r=zcfind(i);
		if (!vis[r])
		{
			vis[r]=1;
			if (esiz[r]==vsiz[r]-1) ans+=vsiz[r]-1;	//是一棵树 
			else ans+=vsiz[r];						//不是树 
		}
	}
	
	printf("%d",ans);
	return 0;
}
```

---

### 题解 11：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：xingtiankai2023（UID 1217682）
- 发布时间：2025-12-02 21:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/09qb26ax

# 思路
每只兔子要么站在 $X_i+R_i$ ，要么站在 $X_i-R_i$ ，我们可以将其转换成一个二分图模型，以每只兔子 $i$ 作为左端点，将可以到达的点离散化后作为右端点，从左端点$i$向离散化后右端点 $X_i+R_i$，$X_i-R_i$ 各连一条边，求二分图最大匹配。  
时间复杂度分析：总共有 $n$ 个左端点，至多 $2n$ 个右端点，$2n$ 条边。可以用 $dinic$ 算法优化到 $O(n \sqrt{n})$，我写的 $O(n^2)$ 的匈牙利算法也过了。
# code
```
#include<iostream>
#include<unordered_map>
#include<algorithm>
#include<cstring>
using namespace std;
const int N = 2e5 + 10;
int n;
struct Rabit {
    int x,r;
    #define x(i) rabit[i].x
    #define r(i) rabit[i].r
} rabit[N];
unordered_map<int,bool> mp;
int ans;
int dtz[2 * N],cnt;
int ver[2 * N],nx[2 * N],head[N],tot = 0;
void add(int x,int y) {
    ver[++tot] = y,nx[tot] = head[x],head[x] = tot;
}
int get(int x) {
    return lower_bound(dtz + 1,dtz + 1 + cnt,x) - dtz;
}
int match[2 * N];
bool vis[2 * N];
bool dfs(int x) {
    for (int i = head[x]; i; i = nx[i]) {
        int y = ver[i];
        if (vis[y]) continue;
        vis[y] = true;
        if (match[y] == 0 || dfs(match[y])) {
            match[y] = x;
            return true;
        }
    }
    return false;
}
int main() {
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> x(i) >> r(i);
        dtz[++cnt] = x(i) + r(i);
        dtz[++cnt] = x(i) - r(i);
    }
    sort(dtz + 1,dtz + 1 + cnt);
    cnt = unique(dtz + 1,dtz + 1 + cnt) - dtz - 1;
    for (int i = 1; i <= n; i++) {
        add(i,get(x(i) + r(i)));
        add(i,get(x(i) - r(i)));
    }
    for (int i = 1; i <= n; i++) {
        memset(vis,0,sizeof(vis));
        ans += dfs(i);
    }
    cout << ans;
    system("pause");
    return 0;
}
```

---

### 题解 12：题解：AT_abc434_e [ABC434E] Distribute Bunnies

- 作者：He_XY（UID 1380676）
- 发布时间：2025-12-01 14:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/868hxb41

### 题意

数轴上有 $n$ 只兔子，第 $i$ 只兔子要么站在 $X_i+R_i$，要么站在 $X_i-R_i$。问 $n$ 只兔子位置的集合去重后的大小最大为多少？

### 思路

建图。把 $X_i-R_i$ 和 $X_i+R_i$ 连边（注意要把点离散化），问题转化为对于每条边，把其中一个端点涂黑，最多能涂黑多少个点。

考虑每个连通块，若大小为 $sz$。

- 若该连通块为一棵树，显然可以任意一点为根，每条边都涂黑深度较大的那个点，最终只剩下根节点，所以可以涂黑 $sz-1$ 个点。
- 若该连通块为一棵基环树，可以以环为根，每条边都涂黑深度较大的那个点，最终只剩下环上的点，显然环上的点可以都涂黑。所以可以涂黑 $sz$ 个点。
- 若该连通块为一个无特殊性质的连通图，可以找到任意一棵生成树，再加一条边变为基环树，转化为上述情形，可以涂黑 $sz$ 个点。

最终结论为，不能涂黑的点数即为树的个数，答案即为总点数减去树的个数，直接搜索即可。

### C++ 代码
:::success[已 AC 代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
int n;
map<int,int> mp;
vector<int> g[N<<1];
bool used[N<<1];
int vcnt=0,edgecnt=0;
void dfs(int u){
    used[u]=1;
    vcnt++;
    for(int v:g[u]){
        edgecnt++;
        if(!used[v]){
            dfs(v);
        }
    }
}
int32_t main(){
    int n; cin>>n;
    int cnt=0;//总点数
    for(int i=1;i<=n;i++){
        int x,r; cin>>x>>r;
        int a=x-r,b=x+r;
        if(!mp[a]) mp[a]=++cnt;
        if(!mp[b]) mp[b]=++cnt;
        g[mp[a]].push_back(mp[b]);
        g[mp[b]].push_back(mp[a]);
    }
    int ans=cnt;
    for(int i=1;i<=cnt;i++){
        if(!used[i]){
            vcnt=edgecnt=0;
            dfs(i);
            ans-=(edgecnt/2==vcnt-1);//edgecnt/2 为实际边数，若边数==点数-1，该图为一棵树
        }
    }
    cout<<ans<<endl;
    return 0;
}
:::

---

