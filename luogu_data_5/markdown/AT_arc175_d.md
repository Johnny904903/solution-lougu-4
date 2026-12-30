# AT_arc175_d [ARC175D] LIS on Tree 2

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc175_d

## 题目描述

有一棵包含 $N$ 个顶点的树，顶点编号为 $1$ 到 $N$。树的第 $i$ 条边连接了顶点 $u_i$ 和顶点 $v_i$，且为双向边。

对于 $1$ 到 $N$ 的一个排列 $P=(P_1,\ldots,P_N)$，定义 $f(P)$ 如下：

- 对于每个顶点 $i\ (1\leq i\leq N)$，从顶点 $1$ 到顶点 $i$ 的一条简单路径记为 $(v_1=1,v_2,\ldots,v_k=i)$，则 $(P_{v_1},P_{v_2},\ldots,P_{v_k})$ 的最长严格递增子序列的长度记为 $L_i$。定义 $f(P)=\sum_{i=1}^N L_i$。

给定整数 $K$，请判断是否存在一个排列 $P$ 使得 $f(P)=K$，如果存在，请给出一个这样的排列。

**最长递增子序列的定义**  
数列的**子序列**是指从原数列中删除 $0$ 个或多个元素后，按原顺序连接剩余元素得到的新数列。例如，$(10,30)$ 是 $(10,20,30)$ 的子序列，但 $(20,10)$ 不是 $(10,20,30)$ 的子序列。  
数列的**最长递增子序列**是指所有严格单调递增的子序列中长度最大的一个。

**简单路径的定义**  
在图 $G$ 上，对于顶点 $X,Y$，顶点序列 $(v_1,v_2,\ldots,v_k)$，若 $v_1=X$，$v_k=Y$，且对于 $1\leq i\leq k-1$，$v_i$ 和 $v_{i+1}$ 有边相连，则称其为从 $X$ 到 $Y$ 的**步行**。如果 $v_1,v_2,\ldots,v_k$ 均互不相同，则称其为从 $X$ 到 $Y$ 的**简单路径**（或简称**路径**）。

## 输入格式

输入按以下格式从标准输入给出：

> $N$ $K$  
> $u_1$ $v_1$  
> $\vdots$  
> $u_{N-1}$ $v_{N-1}$

## 输出格式

如果不存在满足 $f(P)=K$ 的排列 $P$，输出 `No`。

如果存在满足 $f(P)=K$ 的排列 $P$，输出如下格式：

> Yes $P_1$ $P_2$ $\ldots$ $P_N$

如果有多个满足条件的排列 $P$，输出任意一个均可。

## 样例

### 样例输入 #1

```text
5 8
1 2
2 3
2 4
4 5
```

### 样例输出 #1

```text
Yes
3 2 1 4 5
```

### 样例输入 #2

```text
7 21
2 1
7 2
5 1
3 7
2 6
3 4
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
8 20
3 1
3 8
7 1
7 5
3 2
6 5
4 7
```

### 样例输出 #3

```text
Yes
2 1 3 5 6 8 4 7
```

## 提示

### 数据范围

- 输入的所有数均为整数。
- $2\leq N\leq 2\times 10^5$
- $1\leq K\leq 10^{11}$
- $1\leq u_i,v_i\leq N$
- 给定的图保证是一棵树。

### 样例解释 1

当 $P=(3,2,1,4,5)$ 时，$f(P)$ 的计算如下：

- 从顶点 $1$ 到顶点 $1$ 的简单路径为 $(1)$，$(P_1)=(3)$ 的最长递增子序列长度为 $1$，所以 $L_1=1$。
- 从顶点 $1$ 到顶点 $2$ 的简单路径为 $(1,2)$，$(P_1,P_2)=(3,2)$ 的最长递增子序列长度为 $1$，所以 $L_2=1$。
- 从顶点 $1$ 到顶点 $3$ 的简单路径为 $(1,2,3)$，$(P_1,P_2,P_3)=(3,2,1)$ 的最长递增子序列长度为 $1$，所以 $L_3=1$。
- 从顶点 $1$ 到顶点 $4$ 的简单路径为 $(1,2,4)$，$(P_1,P_2,P_4)=(3,2,4)$ 的最长递增子序列长度为 $2$，所以 $L_4=2$。
- 从顶点 $1$ 到顶点 $5$ 的简单路径为 $(1,2,4,5)$，$(P_1,P_2,P_4,P_5)=(3,2,4,5)$ 的最长递增子序列长度为 $3$，所以 $L_5=3$。

因此，$f(P)=1+1+1+2+3=8$。由此可知，样例输出的 $P$ 满足 $f(P)=8$。此外，例如 $P=(3,2,4,5,1)$ 也满足条件。

### 样例解释 2

可以证明不存在满足 $f(P)=21$ 的排列 $P$。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：ARC175D

- 作者：wosile（UID 280243）
- 发布时间：2024-03-28 20:45
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/7y1d5g3o

首先，判断什么情况无解。记 $s_i$ 为以 $i$ 为根的子树大小，$p_i$ 为 $i$ 的深度（$d_1=1$），显然有 $k<n$ 或 $k>\sum p_i$ 时无解（因为有 $1 \le L_i \le d_i$ 哦）。以下将通过构造说明其他情况（$k \in [n,\sum p_i]$）都有解。

更改点 $i$ 的 $p_i$ 会造成很多点的 $L_j$ 发生变化，所以这不太好考虑。

我们直接假设最终构造中每个点路径上的 LIS 一定是它父节点的 LIS 拼上（或不拼上）自己。这样如果 $i$ 在 $1$ 到 $i$ 的路径的 LIS 上，$i$ 一定也在子树中所有点的 LIS 上，这个点就会对答案 $f(p)$ 造成 $s_i$ 的贡献；否则就造成 $0$ 的贡献。

发现这变成了一个背包问题：我们需要选择若干个节点（$1$ 是必选）使得它们的贡献 $s_i$ 加起来恰好为 $k$。

注意到如果我们把 $s_i$ 按从大到小排序，就有 $s_i\le \sum\limits_{j>i}s_j+1$（因为一个点的子树大小就是它所有的儿子的子树大小和 $+1$，那这个点最大也不过是比它小的所有点都是它的儿子），因此我们从大到小贪心，每次遇到 $k\ge s_i$ 就可以从 $k$ 中减掉 $s_i$，剩下的部分一定可以在后面拼出。

好了，我们已经决定哪些点要造成贡献了，答案该怎么构造呢？

为了保证所有没取到的点一定不造成贡献，我们把所有没取到的点的权值设为比取到的点的权值小，这样就不会拼在已经形成的 LIS 的后面；为了保证没取到的点不会自己形成一段 LIS，我们只要让所有没取到的点的权值都从根往下降序排列就行。同理，既然取到的点要形成 LIS，那么这些点的权值就应该从根往下升序排列。

时间复杂度 $O(n\log n)$，因为有排序。

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll k;
int sz[200005];
vector<int>T[200005];
pair<int,int>p[200005];
int n;
void dfs(int x,int fa){
	sz[x]=1;
	for(int v:T[x])if(v!=fa){
		dfs(v,x);
		sz[x]+=sz[v];
	}
	p[x]={-sz[x],x};
}
int vis[200005],ans[200005];
int tot=0;
void dfs0(int x,int fa){
	for(int v:T[x])if(v!=fa)dfs0(v,x);
	if(!vis[x])ans[x]=++tot; // 没取到的点，值较小且降序 
}
void dfs1(int x,int fa){
	if(vis[x])ans[x]=++tot; // 取到的点，值较大且升序 
	for(int v:T[x])if(v!=fa)dfs1(v,x);
}
int main(){
	scanf("%d%lld",&n,&k);
	for(int i=1;i<n;i++){
		int u,v;
		scanf("%d%d",&u,&v);
		T[u].push_back(v);
		T[v].push_back(u);
	}
	dfs(1,0);
	ll sum=0;
	for(int i=1;i<=n;i++)sum+=sz[i];
	if(k<n || k>sum){
		printf("No");
		return 0;
	}
	printf("Yes\n");
	sort(p+1,p+n+1);
	for(int i=1;i<=n;i++)if(k+p[i].first>=0){
		vis[p[i].second]=1;
		k+=p[i].first;
	}
	dfs0(1,0);
	dfs1(1,0);
	for(int i=1;i<=n;i++)printf("%d ",ans[i]);
	return 0;
	//quod erat demonstrandum
}
```

---

### 题解 2：题解：AT_arc175_d [ARC175D] LIS on Tree 2

- 作者：WangMouHongKe（UID 1277129）
- 发布时间：2026-05-28 20:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/54ymowwg

上次模拟赛考到这题了，我的队伍并未能做出。

先思考一个问题：什么时候有解？如果我们把离根近的节点填小的数，远的填大的数，则根到本节点的路径上的 $P$ 是单调递增的，每个结点的 LIS 为这个节点的深度；反过来，近的填大的，远的填小的，LIS 恒为 $1$。故，有解当且仅当 $n \le k \le \sum^n_idep_i$。

思考：如果节点 $u$ 指向儿子 $v$，且子树 $v$ 内的 $w$ 都有 $P_u<P_w$，则对答案会有什么贡献？这会产生 $sz_v$ 的贡献，因为对于 $v$ 的子树里的每个节点 $w$，其 LIS 中都会有 $u$。于是，我们的问题就变成了：
> 选择一些 $u$，使得 $sz_u$ 之和为 $k - n$。

我们可以用贪心来做，因为如果我们用尽了叶子节点却不够，就可以换成一个父节点，这样只会让答案加 $1$，就像背包里的二进制拆分一样。

问题转化成了构造一个排列 $P$，应满足：  

> 对于某些节点 $u$，令 $f$ 为其的父亲节点，有对于任意 $u$ 子树中的节点 $v$，满足 $P_f<P_v$，其他节点则须满足 $P_f>P_v$。

我的做法是模仿二叉树的“中序遍历”，先记录时间戳 $dfn$，要给节点 $u$ 的子树填上 $P$，步骤如下：

1. 对于须满足 $P_u>P_v$ 的 $v$ 进行递归。
2. `P[u] = ++dfn`
3. 对于须满足 $P_u<P_v$ 的 $v$ 进行递归。

就这样，我们巧妙地解决了这个问题，时间复杂度是 $\Theta(n\log n)$。
```
#include <iostream>
#include <vector>
#include <queue>
using namespace std;
using ll = long long;
priority_queue<pair<int, int> > q;
int n, sz[200005], p[200005], dfn;
ll k, now;
bool swp[200005];
vector<int> g[200005];
void dfs(int u, int f) {
	sz[u] = 1;
	for (auto v : g[u])
		if (v != f) {
			dfs(v, u);
			sz[u] += sz[v];
		}
}
void tim(int u, int f) {
    // step 1
	for (auto v : g[u])
		if (v != f && !swp[v])
			tim(v, u);
    // step 2
	p[u] = ++dfn;
    // step 3
	for (auto v : g[u])
		if (v != f && swp[v])
			tim(v, u);
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> k;
	now = n;
	for (int i = 1, u, v; i < n; ++i) {
		cin >> u >> v;
		g[u].emplace_back(v);
		g[v].emplace_back(u);
	}
	dfs(1, 0);
	for (int i = 2; i <= n; ++i)
		q.push(make_pair(sz[i], i));
	while (!q.empty()) {
		if (k <= now) break;
		int u = q.top().second;
		q.pop();
		if (k - now >= sz[u]) {
			now += sz[u];
			swp[u] = 1;
		}
	}
	tim(1, 0);
	if (k == now) {
		cout << "Yes\n";
		for (int i = 1; i <= n; ++i) cout << p[i] << ' ';
	} else cout << "No";
}
```

---

### 题解 3：题解：AT_arc175_d [ARC175D] LIS on Tree 2

- 作者：Tmbcan（UID 750524）
- 发布时间：2025-07-25 16:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6ylt11h9

## 题目描述

给一棵 $n$ 个节点的树，将 $1 \sim n$ 的排列填入节点内，使得根节点到每个节点的简单路径的权值 LIS 长度和为 $K$，给出构造。

## 思路

根据 LIS 的性质有：

- $L_1 = 1$
- $L_{fa_u} \le L_u \le L_{fa_u}+1$

只要 $L$ 满足上述条件，就一定存在一种构造使其满足对应 $L$ 的值。

我们首先令 $L$ 取其下界，即 $\forall u,L_u = L_{fa_u}$。

然后考虑令 $L_u = L_{fa_u}+1$ 会产生什么影响。不难发现，此时 $u$ 子树内所有节点的下界都必须加一，即 $\sum L$ 必须加 $u$ 的子树大小。

现在问题变为，我们可以选择一些子树，使其内 $L$ 都加一，使得 $\sum L = K$。

因为以 $u$ 为根的子树大小最多是其内所有子树大小的和加一，所以直接按子树大小排序，然后贪心能选就选。

我们现在求出了 $L$ ，考虑怎么按其进行构造。

对于节点 $u$，为了使其前面有足够多比其权值小的数，以此凑够 $L_u$，所以 $L_u$ 越大 $v_u$ 也应该越大。

按 $L$ 升序排序，依次填入 $n \sim 1$ 即可。

有一个细节，在 $L$ 相等的一个连通块内，为了不让较深节点的 $L_u$ 变大，则应使得 $v_{fa_u} > v_u$。

## 代码


```cpp
const int N = 2e5+10;
int n,dtop; ll k;
struct{
	int to,nex;
}edge[N<<1];
int head[N],edge_num;
inline void add(int x,int y){
	edge[++edge_num].to = y;
	edge[edge_num].nex = head[x];
	head[x] = edge_num;
}
struct node{
	int siz,pos;
	inline int operator < (const node&G) const{
		return siz < G.siz;
	}
}g[N];
inline void dfs1(int now,int fu){
	g[now] = {1,now};
	for(int i=head[now];i;i=edge[i].nex){
		int tto = edge[i].to;
		if(tto==fu) continue;
		dfs1(tto,now);
		g[now].siz += g[tto].siz;
	}
}
struct WP{
	int L,pos,dfn;
	inline int operator < (const WP&G){
		if(L^G.L) return L > G.L;
		return dfn < G.dfn;
	}
}wp[N];
inline void dfs2(int now,int fu){
	wp[now].L += wp[fu].L;
	wp[now].pos = now;
	wp[now].dfn = ++dtop;
	for(int i=head[now];i;i=edge[i].nex){
		int tto = edge[i].to;
		if(tto==fu) continue;
		dfs2(tto,now);
	}
}
int ans[N];
int main(){

	read(n,k);
	if(k<n){
		puts("No");
		return 0;
	}
	for(int i=1,u,v;i<n;++i){
		read(u,v);
		add(u,v);
		add(v,u);
	}
	dfs1(1,0);
	sort(g+1,g+1+n); // 按子树大小排序之后贪心
	for(int i=n;i && k;--i){
		if(k>=g[i].siz){
			k -= g[i].siz;
			++wp[g[i].pos].L; // 对 L 差分
		}
	}
	if(k){ // 所有子树都选了还是到不了 K
		puts("No");
		return 0;
	}
	dfs2(1,0);
	sort(wp+1,wp+1+n);// 按 L 排序和 dfn 排序
	for(int i=1;i<=n;++i) ans[wp[i].pos] = n-i+1;
	puts("Yes");
	for(int i=1;i<=n;++i) printf("%d ",ans[i]);

	return 0;
}

```

---

### 题解 4：ATR175D LIS on Tree II 学习笔记

- 作者：OrinLoong（UID 539345）
- 发布时间：2025-04-30 12:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dq62hpin

## ATR175D LIS on Tree II 学习笔记
[Luogu Link](https://www.luogu.com.cn/problem/AT_arc175_d)

### 题意简述
给定一棵 $n$ 个结点，以 $1$ 为根的树。需要给每个点 $i$ 赋一个 $w_i\in [1,n]$，且满足 $\forall i\neq j,w_i\neq w_j$。

定义一个结点的得分 $p_i=\text{LIS}(1\to i)$。试给出一种赋值方案使 $\sum_{i=1}^n p_i=m$，或报告无解。

$n\le 2\times 10^5,m\le 10^{11}$。

### 做法解析
判无解是很容易的。问题有解当且仅当 $m\in [n,\sum \text{dep}(u)]$（其中 $\text{dep}(1)=1$）。

有至少一半的构造题都是可以构造出方案，取到上下界间的任意值的。这题我们也来思考如何稳定构造出解。

我们尝试分析填数时每个数会带来的贡献。LIS 这种从一个前缀一步步扩展而来的问题，应当适合从根往下地分析。

令点 $u$ 的父亲为 $fa$。若 $w_u>\max_{i\in [1\to fa]} w_i$，则 $w_u$ 子树内所有结点的答案都将加一，否则子树内所有结点的答案则不增不减。这类似于一个背包问题，每个结点相当于一个价值为 $siz_u$ 的物品，我们最后要选出总价值为 $m$ 的东西。

容易发现能够选出的总价值 $\sum v\in [0,\sum siz]$。

> 这里证明一下：
>
> 我们知道，往一个能用子集和恰好表示出 $[0,r]$ 里面加一个元素 $x$，那么新的集合能用子集和表示出的区间就是 $[0,r]\cup[x,n+x]$，新区间仍然连续当且仅当 $x\le r+1$。此结论在 LGP4587 中亦有记载。
> 
> 我们先考虑儿子后考虑父亲地将 $siz_u$ 一个一个加到集合 $S$ 里面。第一个加的一定是一个叶子结点，子集和可表示值域区间从 $[0,0]$ 变为 $[0,1]$。之后我们发现，加叶子结点一定不破坏可表示值域区间的连续性，而加一个非叶子结点 $u$ 时，一定已经有 $siz_u-1$ 个结点被添加，也就是说此时必然有 $r\ge siz_u-1$，也即 $siz_u\le r+1$。所以我们归纳地证明了我们一定可以构造出来。

另外，由 LIS 的意义可知根结点要视为是必选的。所以到这里我们也从另一种视角证明了上述的上下界。

然后我们具体怎么凑出 $m$ 呢？正着做不太好做，但反着做容易很多，我们先默认所有结点都选上，然后再从根往下一层一层地考虑，每层里面价值从大到小地，如果删掉当前结点的贡献后总和仍然大于等于 $m$ 就删除之。

> 这么做是对的，原因是我们从粗粒度物往细粒度物考虑一定更优，而且这题的粗粒度物总是可表示为若干细粒度物之和。

好了我们已经确定哪些点要造成贡献了，怎么构造答案呢？这一步实则不难。

为了保证没取到的点不造成贡献，我们令所有没取到的点的权值都小于所有取到的点的权值。为了保证没取到的点不会自己形成一段 LIS，我们让所有没取到的点的权值都从根往下降序排列就行。同理，既然取到的点要形成 LIS，那么这些点的权值就应该从根往下升序排列。

时间复杂度 $O(n\log n)$，瓶颈在排序上。

### 代码实现
```cpp
#include <bits/stdc++.h>
using namespace std;
using namespace obasic;
const int MaxN=2e5+5;
int N,X,Y;lolo M,sum;
vector<int> Tr[MaxN];
void addudge(int u,int v){
    Tr[u].push_back(v);
    Tr[v].push_back(u);
}
int siz[MaxN];pii P[MaxN];
void dfs1(int u,int f){
    siz[u]=1;
    for(int v : Tr[u]){
        if(v==f)continue;
        dfs1(v,u),siz[u]+=siz[v];
    }
    P[u]={-siz[u],u},sum+=siz[u];
}
int vis[MaxN],A[MaxN],tot;
void dfs2(int u,int f){
    for(int v : Tr[u])if(v!=f)dfs2(v,u);
    if(!vis[u])A[u]=++tot;
}
void dfs3(int u,int f){
    if(vis[u])A[u]=++tot;
    for(int v : Tr[u])if(v!=f)dfs3(v,u);
}
int main(){
    readis(N,M);
    for(int i=1;i<N;i++)readis(X,Y),addudge(X,Y);
    dfs1(1,0);if(M<N||M>sum){puts("No");return 0;}
    puts("Yes"),sort(P+1,P+N+1);
    for(int i=1;i<=N;i++){
        auto &[fi,se]=P[i];
        if(M+fi>=0)vis[se]=1,M+=fi;
    }
    dfs2(1,0),dfs3(1,0);
    for(int i=1;i<=N;i++)writip(A[i]);
    return 0;
}
```

---

### 题解 5：题解：AT_arc175_d [ARC175D] LIS on Tree 2

- 作者：lizihan250（UID 421987）
- 发布时间：2025-04-18 20:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/eenxf8ea

# LIS on Tree 2

## 题意简述

给定一棵树，每个点有互不相同的点权，**点权未知**。已知 $1$ 号节点到各节点路径上所有点的点权组成的序列的最长上升子序列（LIS）的长度之和，求出一种给每个点赋点权的方案，或报告无解。

## 解题思路

为行文方便，下文所有某个节点的 LIS 长度指 $1$ 号点到该点的 LIS 长度。

首先考虑怎么凑出题目要求的 $k$。

由于每个节点的 LIS 长度至少为 $1$，所以，若 $k < n$，直接报告无解即可。下文不考虑该情况。

注意到 $1$ 号点到任意一个非 $1$ 号点的 LIS 的长度是 $1$ 号点到其父亲的 LIS 的长度 $+0$ 或 $+1$，也就是说，在一个节点使得 LIS 长度 $+1$ 一定会导致其子树内的所有结点的 LIS 长度 $+1$，故其总贡献为以该节点为根的子树的大小。不难证明，各节点是否使 LIS 序列增长的选择是独立的，这在后文的构造方案中也能看出。

接着考虑拼凑这些贡献。下证：记以 $u (u \neq 1)$ 为根节点的子树内所有节点的贡献之和为 $f(u)$，则 $f(u)$ 可以取 $0$ 到 $f(u)_{max}$ 之间的任意整数。

考虑用类似数学归纳法的方法证明：

当 $u$ 为叶子节点时，$f(u)$ 显然可以取 $0$ 或 $1$ 中的任意整数，命题成立。

假设对于节点 $u (u \neq 1)$ 的所有儿子 $v$，都有 $f(v)$ 可以取 $0$ 到 $f(v)_{max}$ 之间的任意整数。则有：

- 当 $u$ 不使 LIS 长度增长时，$f(u)$ 可以取 $0$ 到 $\sum \limits_{v \text{ is in the subtree}} f(v)_{max}$ 中的任意整数。
- 当 $u$ 使 LIS 长度增长时，记以 $u$ 为根的子树的大小为 $u_{size}$，则 $f(u)$ 可以取 $u_{size}$ 到 $u_{size} + \sum \limits_{v \text{ is in the subtree}} f(v)_{max}$ 中的任意整数。

而 $\sum \limits_{v \text{ is in the subtree}} f(v)_{max} \ge \sum \limits_{v \text{ is } u \text{'s son}} f(v)_{max} = u_{size} - 1$，故两段可以合并，$f(u)$ 可以取 $0$ 到 $f(u)_{max}$ 之间的任意整数。命题得证。

因此，一个简单的凑出题目所要求的 $k$ 的方案是，先选定 $1$ 号节点增加 LIS 长度（显然），再进行 DFS，若以当前节点为根的子树的大小大于等于 $k$，则将该节点标记为增加 LIS 长度，并让 $k$ 减去以当前节点为根的子树的大小。若进行完 DFS 后，$k$ 仍然大于 $0$，则说明无解。

考虑有解的情况。我们需要找到一种构造方案，使得赋出来的点权与之前我们预设的该点的 LIS 吻合。

构造题要找尽可能简单的构造。什么时候你能一眼瞪出来一个序列的 LIS？一种情况是，这个序列可以被分为若干块，使得每一块的所有数都单调递减，同时，每一块的最大值均小于下一块的最小值。此时，这个序列的 LIS 自然是从每块中选出恰好一个数，其长度也就是分出的块数。

应用该构造，我们将所有点先按照预设的 LIS **从小到大**排序，对于 LIS 相同的，按照深度**从大到小**排序，接着按排出来的顺序从 $1$ 到 $n$ 赋值即可。

时间复杂度 $O(n)$。

## 参考代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int Maxn=200000;
vector<vector<int> > adj;
int n;
long long k;
struct node
{
    bool tg;
    int siz,dep,num,p,ans;
}nums[Maxn+10];
bool cmp1(node x,node y){return x.num==y.num?x.dep<y.dep:x.num>y.num;}
bool cmp2(node x,node y){return x.p<y.p;}
void dfs1(int u,int fa)
{
    nums[u].siz=1;
    nums[u].tg=false;
    for(int v:adj[u])
    {
        if(v==fa) continue;
        dfs1(v,u);
        nums[u].siz+=nums[v].siz;
    }
    return;
}
void dfs2(int u,int fa)
{
    if(nums[u].siz<=k)
    {
        k-=nums[u].siz;
        nums[u].tg=true;
    }
    for(int v:adj[u])
    {
        if(v==fa) continue;
        dfs2(v,u);
    }
    return;
}
void dfs3(int u,int fa,int dep,int pre)
{
    nums[u].p=u;
    nums[u].dep=dep+1;
    nums[u].num=pre+nums[u].tg;
    for(int v:adj[u])
    {
        if(v==fa) continue;
        dfs3(v,u,nums[u].dep,nums[u].num);
    }
    return;
}
int main()
{
    ios::sync_with_stdio(false);
    while(cin>>n>>k)
    {
        adj.clear();
        adj.resize(n+5);
        for(int i=1,u,v;i<n;i++)
        {
            cin>>u>>v;
            adj[u].push_back(v);
            adj[v].push_back(u);
        }
        dfs1(1,0);
        if(k<n)
        {
            printf("No\n");
            continue;
        }
        dfs2(1,0);
        if(k!=0)
        {
            printf("No\n");
            continue;
        }
        dfs3(1,1,0,0);
        printf("Yes\n");
        sort(nums+1,nums+n+1,cmp1);
        for(int i=1;i<=n;i++)
            nums[i].ans=n-i+1; // 上面排序条件写反了，因此这里是倒着赋值的
        sort(nums+1,nums+n+1,cmp2);
        for(int i=1;i<=n;i++)
            printf("%d ",nums[i].ans);
        printf("\n");
    }
    return 0;
}
```

---

### 题解 6：题解：AT_arc175_d [ARC175D] LIS on Tree 2

- 作者：Yu_Chengxuan（UID 782210）
- 发布时间：2025-10-05 20:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xzom8d4u

感觉非常简单啊，为何想不出来呢？

考虑何时无解，显然有 $1 \le L_i \le D_i$，其中 $D_i$ 表示点 $i$ 的深度。

所以当且仅当 $n \le K \le \sum_{i=1}^n D_i$ 时有解。

考虑如何凑答案，我们强制钦定 $u$ 的 LIS 中包含 $u$ 的父亲，这样做的好处是，如果 $1$ 到 $u$ 上的路径 LIS 中包含 $u$，那么 $u$ 的贡献为 $u$ 的子树大小 $S_u$，否则为 $0$。

这时问题变为选出 $m$ 个节点使得 $\sum_{i=1}^m S_i=K$。

从大到小贪心即可，正确性大概是这样：因为每个节点如果被选则无事发生，如果不被选则有他的儿子来凑，因为 $\sum_{v \in son_u} S_v=S_u-1$，所以这样递归下去凑肯定有效。

最后讲一下如何输出答案，只要保证不产生贡献的点的权值比产生贡献的点的权值小，再让不产生贡献的点降序排列，剩下的按升序排列即可。

[Submission](https://atcoder.jp/contests/arc175/submissions/69934895)

---

### 题解 7：题解：AT_arc175_d [ARC175D] LIS on Tree 2

- 作者：ax_by_c（UID 622711）
- 发布时间：2025-03-08 15:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e971ukya

考虑一个点的值与其到根路径上的点的值的相对关系，取最大值可以使 LIS 长度增加一（子树内点的答案都增加一），取比父亲的值小的最大值可以使 LIS 不变（子树内点的答案都不变），而这已经可以覆盖所有情况了。

因此相当于在树上选择一些点，其中根节点必选，使它们的 $sz$ 之和为 $k$。

容易发现能够选出的和为 $[0,\sum sz]$（证明考虑归纳法），因此只要 $k\in[sz_{rt},\sum sz]$ 就有解，dfs 一下就能得出方案。

构造排列可以根据选的点分层，按层从小到大，每一层按深度从大到小即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
namespace ax_by_c{
typedef long long ll;
const int N=2e5+5;
int n,de[N],sz[N],a[N],id[N],idx;
ll k,s[N];
vector<int>g[N],nds[N];
void dfs(int u,int fa){
	sz[u]=1;
	for(auto v:g[u]){
		if(v==fa)continue;
		de[v]=de[u]+1;
		dfs(v,u);
		sz[u]+=sz[v];
		s[u]+=s[v];
	}
	s[u]+=sz[u];
}
void ddfs(int u,int fa,ll &x){
	if(x>=sz[u]){
		a[u]=a[fa]+1;
		x-=sz[u];
	}
	else a[u]=a[fa];
	for(auto v:g[u]){
		if(v==fa)continue;
		ddfs(v,u,x);
	}
}
bool cmp(int x,int y){
	return de[x]<de[y];
}
void main(){
	scanf("%d %lld",&n,&k);
	for(int i=1,u,v;i<n;i++){
		scanf("%d %d",&u,&v);
		g[u].push_back(v);
		g[v].push_back(u);
	}
	dfs(1,0);
	if(k<sz[1]||s[1]<k){
		puts("No");
		return ;
	}
	puts("Yes");
	ddfs(1,0,k);
	for(int i=1;i<=n;i++)id[i]=i;
	sort(id+1,id+1+n,cmp);
	for(int i=n;i>=1;i--)nds[a[id[i]]].push_back(id[i]);
	for(int i=1;i<=n;i++)for(auto j:nds[i])a[j]=++idx;
	for(int i=1;i<=n;i++)printf("%d ",a[i]);
}
}
int main(){
	ax_by_c::main();
	return 0;
}
```

---

### 题解 8：题解：AT_arc175_d [ARC175D] LIS on Tree 2

- 作者：complexly（UID 543862）
- 发布时间：2025-02-01 02:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nu2wxa0k

感觉这题很简单啊，没有蓝吧。

假设 $a_u$ 表示节点 u 的点权， $g_u$ 表示节点 u 对前面形成的最长上升序列产生了贡献。

为了先得到一个合法的答案，先想象一颗 $g$ 全部为 0 的树（答案全部为 0 ）。

首先注意到，$g_u$ 为 $1$ 或 $0$，当 $g_u$ 从 0 变为 1 时，$u$ 的子树的最长上升子序列长度全部会加 1。

所以在每个点上判断一下子树大小是否大于 $k$ ，如果大于，就让 $k$ 减去这个值就可以了

嗯，那怎么填数呢？

把限制加强一下：

- 如果 $g_u$ 为 1 ， $a_u$ 大于 1 到 $fa_u$ 的所有点权
- 如果 $g_u$ 为 0 ， $a_u$ 小于 1 到 $fa_u$ 的所有点权

因为 1 到 $fa_u$ 的 dfs 序小于 u 的 dfs 序

所以再次加强限制:

- 如果 $g_u$ 为 1 。
  $$
  max_{dfn_v < dfn_u} < a_u
  $$
  （ dfs 序小于 u 的 dfs 序 的所有点的点权小于 $a_u$ ）。
- 如果 $g_u$ 为 0 。
  $$
  min_{dfn_v < dfn_u} > a_u
  $$
  （ dfs 序小于 $u$ 的 dfs 序 的所有点的点权大于 $a_u$ ）。

到这里就很简单了，数值从 1 开始，按照 dfs 序倒着填 $g_i = 0$ 的，再顺着填 $g_i = 1$ 的就行了。

时间复杂度 $O(n)$ 。

注意，$g_1$ 必须为 1 （即 $k \ge n$）。

代码如下

```
#include<bits/stdc++.h>
#define f(i , l , r) for(register int i = (l);i <= (r);i ++)
#define d(i , l , r) for(register int i = (r);i >= (l);i --)
using namespace std;
const int N = 2e5 + 10;
int n , cnt;
long long k;
struct edge{
    int u , v , nxt;
}e[N<<1];
int head[N] , tot;
void add(int u,int v){e[++tot] = {u , v , head[u]} , head[u] = tot;}
int sz[N] , g[N] , need[N] , ans[N];
inline void init(int u,int father){
    sz[u] = 1;
    // cout << u << "\n";
    for(register int i = head[u];i;i = e[i].nxt){
        int v = e[i].v;
        if(v != father)init(v , u) , sz[u] += sz[v];
    }
    return ;
}
inline void dfs(int u,int father){
    if(k >= sz[u])k -= sz[u] , g[u] = 1;
    need[++cnt] = u;
    for(register int i = head[u];i;i = e[i].nxt){
        int v = e[i].v;
        if(v != father)dfs(v , u);
    }
}
signed main(){
    ios_base::sync_with_stdio(0);
    cin.tie(0) , cout.tie(0);
    cin >> n >> k;
    f(i , 2 , n){
        int u , v;cin >> u >> v;
        add(u , v) , add(v , u);
    }
    if(k < n)return cout << "No\n" , 0;
    init(1 , 0) , dfs(1 , 0);
    if(k)return cout << "No\n" , 0;
    int t = 1;
    d(i , 1 , n)if(!g[need[i]])ans[need[i]] = t ++;
    f(i , 1 , n)if(g[need[i]])ans[need[i]] = t ++;
    cout << "Yes\n";
    f(i , 1 , n)cout << ans[i] << " ";cout << "\n";
}
```

60ms，并没有怎么卡常。

---

### 题解 9：题解：AT_arc175_d [ARC175D] LIS on Tree 2

- 作者：JackMerryYoung（UID 224558）
- 发布时间：2024-03-27 18:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d8u48a9r

# 前言

非常有趣的题目额。

# 正文

题意就是生成 $N$ 的全排列，作为一棵节点数目为 $N$ 的树的权值，然后对于节点 $i$，算出它到 $1$ 的简单路径所经过的节点的点权序列的全长上升子序列长度 $L_i$，目标是使得 $\sum{L_i} = K$。

然后我们考虑一种答案最大化的操作：

![](https://cdn.luogu.com.cn/upload/image_hosting/msknrvms.png)

也就是一个节点的任何儿子的权值都比他的权值大。

然后考虑交换权值来减少 LIS 长度。注意到每当一个数被加入序列时，LIS 长度只会增加 $1$ 或不变。

我们可以钦定一个数集 $S = \{s_1, s_2, \dots, s_k\}$，表示当往数列尾部加入 $P_{s_i}$ 后 LIS 长度增加，那么（令 $w_i$ 为以 $i$ 为根的子树大小）

$$
f(P) = N + \sum_{i = 1}^{k}{w_{s_i}}
$$

问题就相当于要求 $\sum_{i = 1}^{k}{w_{s_i}} = K - N$。于是问题就成了一个子集和问题。但是 SOS DP 的复杂度不能支持，所以考虑贪心地选择 $S$。

我们发现 $w_i$ 具有特殊性质，因为 $w_i$ 必然由其各个儿子的 $w$ 构成。于是我们降序排 $\{w_{2}, w_3, \dots, w_N\}$，逐个累加直至和达到 $K - N$。

求出树上点的这个子集 $S$ 后，我们就可以正常构造答案了（令 $d_i$ 为节点 $i$ 与节点 $1$ 的简单路径距离）：

用一个 $t_i$ 来决定最后的排列。当 $i \in S$，$t_i$ 为 $d_i$；当 $i \not \in S$，$t_i$ 为 $- d_i$，最后按 $t_i$ 升序排并标号。

# 代码

好唐啊，根节点深度搞成 $1$ 了吃了好几发。

``` cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;

ll N, K;

ll cnt, head[200005];
struct Edge {
	ll nxt, to;
} edge[400005];

void add(ll u, ll v)
{
	++ cnt;
	edge[cnt].nxt = head[u];
	edge[cnt].to = v;
	head[u] = cnt;
}

ll dsum, w[200005], d[200005], res[200005];
struct Node {
	ll val, num;
} sortw[200005], tmp[200005];

bool operator >(Node a, Node b)
{
	return a.val > b.val;
}

bool operator <(Node a, Node b)
{
	return a.val < b.val;
}

void dfs(ll u, ll fa)
{
	w[u] = 1, d[u] = d[fa] + 1ll;
	for(ll i = head[u]; i; i = edge[i].nxt)
	{
		ll v = edge[i].to;
		if(v == fa) continue;
		dfs(v, u);
		w[u] += w[v];
	}
	
	dsum += d[u];
}

signed main()
{
	cin >> N >> K;
	if(K < N)
	{
		puts("No");
		return 0;
	}
	
	for(ll i = 1; i < N; ++ i)
	{
		ll u, v;
		cin >> u >> v;
		add(u, v); add(v, u);
	}
	
	d[0] = -1; dfs(1, 0);
	for(ll i = 1; i <= N; ++ i)
		sortw[i - 1].val = w[i], sortw[i - 1].num = i;
		
	sort(sortw + 1, sortw + N + 1, greater<Node>());
	set<ll> subset_num;
	ll tmpK = K - N;
	for(ll i = 1; i <= N; ++ i)
	{
		if(sortw[i].val > tmpK) continue;
		tmpK -= sortw[i].val;
		subset_num.insert(sortw[i].num);
	}
	
	if(K > N + dsum)
	{
		puts("No");
		return 0;
	}
	
	for(ll i = 1; i <= N; ++ i)
	{
		if(subset_num.count(i)) tmp[i].val = d[i], tmp[i].num = i;
		else tmp[i].val = -d[i], tmp[i].num = i;
	}
	
	sort(tmp + 1, tmp + N + 1, less<Node>());
	for(ll i = 1; i <= N; ++ i)
		res[tmp[i].num] = i;
	
	puts("Yes");
	for(ll i = 1; i <= N; ++ i)
		cout << res[i] << ' ';
		
	puts("");
	return 0;
}

```

---

