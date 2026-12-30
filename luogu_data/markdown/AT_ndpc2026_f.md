# AT_ndpc2026_f 集合

- 难度：提高+/省选−（difficulty=4）
- 标签：树形 DP, 笛卡尔树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ndpc2026_f

## 题目描述

给定一个排列 $P = (P_1, P_2, \dots, P_N)$（是 $(1, 2, \dots, N)$ 的一个排列），以及一个长度为 $N$ 的整数数组 $A_1, A_2, \dots, A_N$。

一个集合 $S$（$S$ 是 $\lbrace 1,2,\dots,N \rbrace$ 的一个子集）被称为**好集合**，如果满足如下条件：

- 对于任意整数对 $(x, y)$，满足 $x < y$ 且 $x, y \in S$，有：
    - 设 $z$ 使得 $P_z = \min(P_x, P_{x+1}, \dots, P_y)$。（这样的 $z$ 唯一确定。）则必须有 $z \in S$。

一个好集合 $S$ 的**代价**定义为 $\displaystyle \sum_{i \in S} A_i$。

对于每个 $K = 1, 2, \dots, N$，求所有大小为 $K$ 的好集合的最小代价。

给定 $T$ 组测试数据。请分别求解每一组。

## 输入格式

输入由标准输入给出，格式如下：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每组测试数据包含：

> $N$  
> $P_1 \ P_2 \ \dots \ P_N$  
> $A_1 \ A_2 \ \dots \ A_N$

## 输出格式

输出共 $T$ 行。第 $i$ 行为第 $i$ 组测试数据的答案。  
对于每组测试数据，按顺序输出 $K=1,2,\dots,N$ 时的答案，用空格分隔。

## 样例

### 样例输入 #1

```text
3
4
4 1 2 3
1 8 2 4
6
5 3 2 4 6 1
73 38 30 85 27 45
10
4 10 3 7 2 6 8 9 5 1
853822501 687675302 281611653 844033520 423210108 339630584 780395612 207907746 285523486 359061085
```

### 样例输出 #1

```text
1 6 11 15
27 57 95 140 213 298
207907746 493431232 833061816 1192122901 1537883577 1896944662 2584619964 3365015576 4209049096 5062871597
```

## 提示

## 样例解释 1

对于第一组测试数据：

- 当 $K=1$ 时，最优选 $S=\lbrace 1 \rbrace$；
- 当 $K=2$ 时，最优选 $S=\lbrace 3,4 \rbrace$；
- 当 $K=3$ 时，最优选 $S=\lbrace 1,2,3 \rbrace$；
- 当 $K=4$ 时，最优选 $S=\lbrace 1,2,3,4 \rbrace$。

## 数据范围

- $1 \leq T \leq 5000$
- $1 \leq N \leq 5000$
- $1 \leq A_i \leq 10^9$
- $(P_1, P_2, \dots, P_N)$ 是 $(1,2,\dots,N)$ 的排列
- 所有测试数据中 $N$ 的总和不超过 $5000$
- 所有输入均为整数

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_ndpc2026_f 集合

- 作者：manboo（UID 1276888）
- 发布时间：2026-05-07 13:19
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/imk1bfe7

前置芝士：[笛卡尔树](https://oi-wiki.org/ds/cartesian-tree/)、树形 dp。

根据笛卡尔树的定义，显然按照 $p$ 数组大小构建笛卡尔树后，如果选择点 $x,y$，那么必须选择 $\operatorname{lca}\left(x,y\right)$。

考虑树形 dp，设 $f_{x,k}$ 表示在以点 $x$ 为根节点的子树里选择 $k$ 个点的最小成本，初值必然为 $f_{x,0}=0$。

令笛卡尔树里，点 $x$ 的左右儿子分别为 $ls,rs$，枚举以 $ls$ 为根节点的子树（以下简称为左子树）里选择了 $i$ 个点，以 $rs$ 为根节点的子树（以下简称为右子树）里选择了 $j$ 个点，则：

- **左右子树都选**：此时 $i,j\ge1$，必须要选择根节点 $x$，因此共选择了 $i+j+1$ 个点，有 $f_{x,i+j+1}=\min\left(f_{x,i+j+1},f_{ls,i}+f_{rs,j}+a_x\right)$。

- **只选左子树**：此时 $i\ge1,j=0$，可以选择要或不要根节点 $x$，因此有两种情况：

  - 选择要根节点：共选择了 $i+1$ 个点，有 $f_{x,i+1}=\min\left(f_{x,i+1},f_{ls,i}+a_x\right)$。由于 $j=0$，这与 $f_{x,i+j+1}=\min\left(f_{x,i+j+1},f_{ls,i}+f_{rs,j}+a_x\right)$ 是等价的。

  - 选择不要根节点：共选择了 $i$ 个点，有 $f_{x,i}=\min\left(f_{x,i},f_{ls,i}\right)$。

- **只选右子树**：此时 $j\ge1,i=0$，可以选择要或不要根节点 $x$，因此有两种情况：

  - 选择要根节点：共选择了 $j+1$ 个点，有 $f_{x,j+1}=\min\left(f_{x,j+1},f_{rs,j}+a_x\right)$。由于 $i=0$，这与 $f_{x,i+j+1}=\min\left(f_{x,i+j+1},f_{ls,i}+f_{rs,j}+a_x\right)$ 是等价的。

  - 选择不要根节点：共选择了 $j$ 个点，有 $f_{x,j}=\min\left(f_{x,j},f_{rs,j}\right)$。

发现这五个转移方程是可以合并成三个的，得到最终转移方程：

$$\begin{cases}f_{x,i+j+1}=\min\left(f_{x,i+j+1},f_{ls,i}+f_{rs,j}+a_x\right)\\f_{x,i}=\min\left(f_{x,i},f_{ls,i}\right)\\f_{x,j}=\min\left(f_{x,j},f_{rs,j}\right)\end{cases}$$

剩下的就是树形 dp 板子了，上代码：

```c++
const int N=5001;
int n,p[N],a[N],sz[N],ls[N],rs[N];
long long ans[N],f[N][N];
void dfs(int x)
{
	f[x][0]=0,sz[x]=1;
	if(ls[x]) dfs(ls[x]),sz[x]+=sz[ls[x]];
	if(rs[x]) dfs(rs[x]),sz[x]+=sz[rs[x]];
	for(int i=0;i<=sz[ls[x]];i++)
	{
		for(int j=0;j<=sz[rs[x]];j++)
		{
			f[x][i+j+1]=min(f[x][i+j+1],f[ls[x]][i]+f[rs[x]][j]+a[x]);
			f[x][i]=min(f[x][i],f[ls[x]][i]);
			f[x][j]=min(f[x][j],f[rs[x]][j]);
		}
	}
	for(int i=1;i<=sz[x];i++) ans[i]=min(ans[i],f[x][i]);
}
int top,st[N];
inline void solve()
{
	n=read();
	for(int i=1;i<=n;i++)
	{
		p[i]=read(),ls[i]=rs[i]=0,ans[i]=1e18;
		for(int j=0;j<=n;j++) f[i][j]=1e18;
	}
	for(int i=1;i<=n;i++) a[i]=read();
	top=0;
	for(int i=1,k=0;i<=n;i++)
	{
		k=top;
		while(k&&p[st[k]]>p[i]) k--;
		if(k<top) ls[i]=st[k+1];
		if(k) rs[st[k]]=i;
		st[++k]=i,top=k;
	}  //构建笛卡尔树 
	dfs(st[1]);  //笛卡尔树通常以栈底为根节点 
	for(int i=1;i<n;i++) print(ans[i]),putchar(' ');
	print(ans[n]),putchar('\n');
}
int main()
{
	for(int T=read();T;T--) solve();
	return 0;
}
```

制作不易，点个赞吧，求求了！

---

### 题解 2：题解：AT_ndpc2026_f 集合

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-05-15 21:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/i5lopm7r

你不用懂什么是笛卡尔树，你只需要知道这种树是笛卡尔树的一种就行。

我们考虑对原排列按如下方式建树：

1. 对区间 $[1,n]$ 进行建树。
2. 当你对区间 $[l,r]$ 建树时，你找到区间 $[l,r]$ 的最小值所在位置下标 $x$，然后使 $x$ 作为区间 $[l,r]$ 的根。
3. 然后分别对区间 $[1,x-1]$ 和区间 $[x+1,r]$ 建树，并使点 $x$ 的左子树为区间 $[1,x-1]$ 的根，使点 $x$ 的右子树为区间 $[x+1,r]$ 的根。若 $x=l$，则其没有左子树；若 $x=r$，则其没有右子树。

这样建树的时间复杂度为 $O(n^2)$，用数据结构优化可以做到 $O(n\log n)$。

发现这样建完树后，对于树上的两个结点 $u,v$，区间 $[u,v]$ 的最小值一定为 $u,v$ 的 lca。

考虑做书上背包。设 $f_{i,j}$ 表示当前到了结点 $i$，选择了 $j$ 个点的最小代价。对于每一个点，你可以枚举左子树选择多少个点，右子树选择多少个点，根结点是否选择（如果左子树和右子树都选了，则根结点必须选），然后大力 dp 即可。这一部分的时间复杂度为树形 dp 的经典结论，为 $O(n^2)$。

总的时间复杂度为 $O(n^2)$。还有，多测不清空，爆零两行泪；十年 OI 一场空，不开 long long 见祖宗。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
int read(){int x;cin>>x;return x;}
void write_(int x){cout<<x<<' ';}
void writen(int x){cout<<x<<endl;}
constexpr int N=5002,mod=998244353;
int t,n,p[N],a[N],f[N][N],sze[N],ans[N];
vector<int>G[N];
int dfs1(int l,int r)
{
	if(l==r)return l;
	int minn=p[l],minid=l;
	for(int i=l+1;i<=r;i++)if(p[i]<minn)minn=p[i],minid=i;
	if(minid!=l)G[minid].push_back(dfs1(l,~-minid));
	if(minid!=r)G[minid].push_back(dfs1(-~minid,r));
	return minid;
}
inline void dfs(int x)
{
	f[x][1]=a[x],sze[x]=1;
	if(G[x].empty())return;
	dfs(G[x][0]),sze[x]+=sze[G[x][0]];
	for(int i=1;i<=n;i++)
		f[x][i]=min({f[x][i],f[G[x][0]][i],f[G[x][0]][i-1]+a[x]});
	if(G[x].size()==1)return;
	dfs(G[x][1]),sze[x]+=sze[G[x][1]];
	for(int i=1;i<=n;i++)
		f[x][i]=min({f[x][i],f[G[x][1]][i],f[G[x][1]][i-1]+a[x]});
	for(int i=sze[G[x][0]];i>=0;i--)
		for(int j=sze[G[x][1]];j>=0;j--)
			f[x][i+j+1]=min(f[x][i+j+1],f[G[x][0]][i]+f[G[x][1]][j]+a[x]);
}
inline void work()
{
	n=read();
	for(int i=1;i<=n;i++)
	{
		G[i].clear(),f[i][0]=sze[i]=0,ans[i]=0x3f3f3f3f3f3f3f3f;
		for(int j=1;j<=n;j++)f[i][j]=0x3f3f3f3f3f3f3f3f;
	}
	for(int i=1;i<=n;i++)p[i]=read();
	for(int i=1;i<=n;i++)a[i]=read();
	dfs(dfs1(1,n));
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			ans[j]=min(ans[j],f[i][j]);
	for(int i=1;i<n;i++)write_(ans[i]);
	writen(ans[n]);
}
signed main()
{
	t=read();
	while(t--)work();
	return 0;
}
```

:::

---

### 题解 3：题解：AT_ndpc2026_f 集合

- 作者：tkdqmx（UID 760655）
- 发布时间：2026-05-07 22:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6ral0d6b

**upd：删去了存在事实性错误的部分。**

笛卡尔树的经典条件限制，这里采用小根堆建树。

由题意得，如果当前根不被包含则左右节点至多只能选择一个区间。

设 $dp_{l,r,k}$ 表示笛卡尔树区间 $[l,r]$ 选了 $k$ 个值的答案，令 $p$ 满足 $a_p$ 为 $\min_{i=l}^ra_i$。

当 $l>r$ 时令 $dp_{l,r,0}=0$，其他值为极大值，方便后续讨论。

不选择当前节点时有 $dp_{l,r,k}\leftarrow \min(dp_{l,p-1,k},dp_{p+1,r,k})$。

否则有 $dp_{l,r,k}\leftarrow \min_{i=0}^{k-1}dp_{l,p-1,i}+dp_{p+1,r,k-i-1}+a_p$。

答案即为 $dp_{1,n}$ 的值，时间复杂度 $O(n^2)$，代码如下：

::::info[点此查看代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define sz(v) (int)v.size()
#define chkmin(x,y) (x)=min((x),(y))
const int N=5005,INF=0x3f3f3f3f3f3f3f3f;
stack<int> st;
vector<int> v[N];
int n,rt,p[N],a[N],l[N],r[N],fa[N];
vector<int> dfs(int x,int sz=1){
    vector<int> f={INF,a[x]},g={0};
    for(auto y:v[x]){
        vector<int> res=dfs(y);
        int szy=res.size()-1;
        if(g.size()<res.size())
            g.resize(res.size(),INF);
        for(int k=0;k<=szy;k++)
            chkmin(g[k],res[k]);
        vector<int> tmp(sz+szy+1,INF);
        for(int i=1;i<=sz;i++){
            if(f[i]>=INF)  continue;
            for(int j=0;j<=szy;j++)
                chkmin(tmp[i+j],f[i]+res[j]);
        }
        f=tmp,sz+=szy;
    }
    vector<int> res(max(sz+1,sz(g)),INF);
    res[0]=0;
    for(int k=1;k<=sz;k++)  res[k]=f[k];
    for(int k=1;k<g.size();k++)
        chkmin(res[k],g[k]);
    return res;
}
void solve(){
    cin>>n,rt=1;
    while(!st.empty())  st.pop();
    for(int i=1;i<=n;i++)  cin>>p[i];
    for(int i=1;i<=n;i++)  cin>>a[i];
    for(int i=1;i<=n;i++)  v[i].clear();
    for(int i=1;i<=n;i++)  l[i]=r[i]=fa[i]=0;
    for(int i=1;i<=n;i++){
        int lst=0;
        while(!st.empty()&&p[st.top()]>p[i])
            lst=st.top(),st.pop();
        if(!st.empty())
            r[st.top()]=i,fa[i]=st.top();
        l[i]=lst,st.push(i);
        if(lst)  fa[lst]=i;
    }
    while(fa[rt])  rt=fa[rt];
    for(int i=1;i<=n;i++){
        if(l[i])  v[i].push_back(l[i]);
        if(r[i])  v[i].push_back(r[i]);
    }
    vector<int> ans=dfs(rt);
    for(int i=1;i<=n;i++)  cout<<ans[i]<<" ";
    cout<<"\n";
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr),cout.tie(nullptr);
    int t;cin>>t;while(t--)  solve();
}
```
::::

---

### 题解 4：题解：AT_ndpc2026_f 集合 / ARIS0_0 - 31

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-05-07 16:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pi8up9mi

## 前言

所以 ndpc 系列的特点就是代码短对吧。

## 思路

下文定义 $\operatorname{lca}(x, y)$ 为 $x$ 和 $y$ 的最近公共祖先。

我们建出笛卡尔树，那么题目条件变为，如果选了 $x$ 和 $y$，则必须选 $\operatorname{lca}(x, y)$。

接下来在笛卡尔树上进行 dp。设 $f_{i, j}$ 表示在 $i$ 的子树中选出了 $j$ 个，并且如果左右儿子内部都选了，则当前点必须选的方案数。

注：这里是笛卡尔树，所以只有左右儿子。

那么：$f_{i, j} = \min \{ \min\limits_{k = 0}^{siz_{ls_i}} \{ f_{ls_i, k} + f_{rs_i, j - k - 1} \}, f_{ls_i, j}, f_{rs_i, j} \}$，其中 $j > 0$。

特殊情况：$f_{i, 0} = 0$。

约定：如果不存在左儿子或右儿子，那么对应的节点为零，对应的数值为无穷。

有一些细节，看代码。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define pii pair<int, int>
#define piii pair<pii, int>
#define fi first
#define se second
const int N = 5e3 + 5;

namespace ARIS0_0{
	int n, p[N], a[N], ans[N], ls[N], rs[N];
	int dp[N][N], siz[N], tmp[N];
	
	void init(){
	}
	void dfs(int u){
		siz[u] = 1;
		if (ls[u]) dfs(ls[u]), siz[u] += siz[ls[u]];
		if (rs[u]) dfs(rs[u]), siz[u] += siz[rs[u]];
		for (int i = 0; i <= siz[ls[u]]; i ++ ) dp[u][i] = min(dp[u][i], dp[ls[u]][i]);
		for (int i = 0; i <= siz[rs[u]]; i ++ ) dp[u][i] = min(dp[u][i], dp[rs[u]][i]);
		for (int i = 0; i <= siz[ls[u]]; i ++ )
			for (int j = 0; j <= siz[rs[u]]; j ++ )
				dp[u][i + j + 1] = min(dp[u][i + j + 1], dp[ls[u]][i] + dp[rs[u]][j] + a[u]);
	}
	void solve(){
		cin >> n;
		for (int i = 1; i <= n; i ++ ) cin >> p[i];
		for (int i = 1; i <= n; i ++ ) cin >> a[i];
		for (int i = 1; i <= n; i ++ ) ans[i] = 1e18, ls[i] = rs[i] = 0;
		
		vector <int> st; st.push_back(0);
		for (int i = 1; i <= n; i ++ ){
			while (st.size() > 1 && p[i] < p[st.back()]) rs[st.back()] = ls[i], ls[i] = st.back(), st.pop_back();
			rs[st.back()] = i, st.push_back(i);
		}
		
		for (int i = 1; i <= n; i ++ )
			for (int j = 0; j <= n; j ++ )
				dp[i][j] = 1e18;
		dfs(rs[0]);
		
		for (int i = 1; i <= n; i ++ ) cout << dp[rs[0]][i] << " ";
		cout << "\n";
	}
	void single(){ init(), solve(); }
	void multi(){ init(); int T; cin >> T; while (T -- ) solve(); }
	void idmulti(){ init(); int id, T; cin >> id >> T; while (T -- ) solve(); }
};

signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	ARIS0_0::multi();
}
// 巷口灯光忽明忽灭，手中甜咖啡已冷却，嘴角不经意泄露想念，在发呆的窗前凝结
// ARIS0_0 - 31
```

---

### 题解 5：题解：AT_ndpc2026_f 集合

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-08-27 10:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gardhekr

转自 [Next DP Contest 小记](https://www.luogu.com.cn/article/9gq6cc64)。

与一般的题解不太相同，这是针对有基础选手划分阶段逐步提示的题解。

本题解并不建出笛卡尔树。

::::info[类型]
分治型 dp。类记忆化搜索。类滚动数组优化。类树形 dp。

~~什么神人做法。~~
::::

::::info[定义]

定义 $f_{l, r, j}$ 表示 $[l, r]$ 这段区间选了 $j$ 个数的最优解。$l, r$ 两维不记录。

::::

::::info[转移]

考虑递归分治来维护。对于一段区间 $[l, r]$，找出它的最小值位置 $p$，对 $[l, p)$ 和 $(p, r]$ 求出各自的 dp 数组，如果两个选的都不为空，则 $p$ 必选，否则 $p$ 可以不选。合并类似于卷积。

可以用 `vector` 来方便实现。复杂度证明类似于树形 dp。

::::

::::info[结果]

顶层递归返回的 `vector` 即为答案数组。

::::

::::info[参考代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int T, n, p[5005], a[5005];
vector<int> emp(1, 0), ans;
vector<int> merge(vector<int> f, vector<int> g, int x){
	vector<int> ans(f.size() + g.size(), 1e14);
	for (int i = f.size() - 1; ~i; i--)
		for (int j = g.size() - 1; ~j; j--){
			ans[i + j + 1] = min(ans[i + j + 1], f[i] + g[j] + x);
			if (!i || !j)
				ans[i + j] = min(ans[i + j], f[i] + g[j]);
		}
	return ans;
}
vector<int> solve(int l, int r){
	if (l > r)
		return emp;
	int mn = l;
	for (int i = l + 1; i <= r; i++)
		if (p[i] < p[mn])
			mn = i;
	return merge(solve(l, mn - 1), solve(mn + 1, r), a[mn]);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> T;
	while (T--){
		cin >> n;
		for (int i = 1; i <= n; i++)
			cin >> p[i];
		for (int i = 1; i <= n; i++)
			cin >> a[i];
		ans = solve(1, n);
		for (int i = 1; i <= n; i++)
			cout << ans[i] << " ";
		cout << "\n";
	}
	return 0;
}
```
::::

---

### 题解 6：AT_ndpc2026_f 集合 题解

- 作者：CR3mPAG（UID 1034238）
- 发布时间：2026-05-07 17:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qe8moesj

## 题目分析
题目定义了一个“良好集合”$S$：对于任意 $x,y \in S$（假设 $x<y$），区间 $[x,y]$ 中使 $P_z$ 最小的下标 $z$ 必须满足 $z\in S$。

这个性质与[笛卡尔树](https://oiwiki.org/ds/cartesian-tree/)密切相关。在一棵基于排列 $P$ 构建的小根堆性质笛卡尔树中，下标 $x$ 和 $y$ 的最近公共祖先（LCA）恰好就是原序列中区间 $[\min(x,y),\max(x,y)]$ 对应数值最小的那个下标。

因此，题目条件等价于：

- 若 $x\in S$ 且 $y\in S$，则 $\operatorname{LCA}(x,y)\in S$。

所以对于笛卡尔树中的任意节点 $u$：
1. 如果我们同时从 $u$ 的左子树和右子树中选择了节点放入 $S$，那么 $u$ 必须被放入 $S$。
2. 如果 $u\notin S$，那么 $S$ 中的节点要么全部来自 $u$ 的左子树，要么全部来自 $u$ 的右子树，绝对不能两边都有。

有了上面的铺垫之后，我们就可以进行树形 dp 了。
## 树形 dp
设 $dp_{u,k}$ 表示在以 $u$ 为根的子树中，选择 $k$ 个点组成良好集合的最小代价。

对于节点 $u$，考虑分类讨论，其左孩子为 $lc$，右孩子为 $rc$。

###### 1.选择节点 $u$（$u\in S$）：

此时，我们可以从左子树选 $i$ 个点，从右子树选 $j$ 个点，只要满足 $i+j+1=k$。由于 $u$ 已在集合中，它是左右子树任何一对点的 LCA，满足条件。
$$dp_{u,i+j+1}=\min(dp_{u,i+j+1},dp_{lc,i}+dp_{rc,j}+A_u)$$


###### 2.不选节点 $u$（$u\notin S$）：

由于 $u$ 不在集合中，根据上述性质，集合中的点不能跨越 $u$。因此，$k$ 个点必须完全来自其中一侧：
$$dp_{u,k}=\min(dp_{lc,k},dp_{rc,k})$$

## 复杂度分析
*   构建笛卡尔树：单调栈 $O(N)$。
*   树形 dp：上限为子树大小 $sz$，总复杂度为 $O(N^2)$。
*   多组数据：$\sum N\le 5000$，总复杂度 $O(\sum N^2)$。

## Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int INF=1e18;
const int N=5e3+5;
int n,p[N],lc[N],rc[N],siz[N],stk[N],a[N],dp[N][N],tmp[N];
void dfs(int x)
{
    if(!x)
        return;
    for(int i=0;i<=n;i++)
        dp[x][i]=INF;
    dp[x][0]=0,siz[x]=1;
    dfs(lc[x]);
    dfs(rc[x]);
    int l=lc[x],r=rc[x];
    for(int i=0;i<=siz[x]+siz[l]+siz[r];i++)
        tmp[i]=INF;
    for(int i=0;i<=siz[l];i++)
    {
        if(dp[l][i]==INF)
            continue;
        for(int j=0;j<=siz[r];j++)
        {
            if(dp[r][j]==INF)
                continue;
            tmp[i+j+1]=min(tmp[i+j+1],dp[l][i]+dp[r][j]+a[x]);
        }
    }
    siz[x]+=siz[l]+siz[r];
    for(int i=1;i<=siz[x];i++)
    {
        int ans=tmp[i];
        if(i<=siz[l])
            ans=min(ans,dp[l][i]);
        if(i<=siz[r])
            ans=min(ans,dp[r][i]);
        dp[x][i]=ans;
    }
}
int t;
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin>>t;
    while(t--)
    {
        cin>>n;
        for(int i=1;i<=n;i++)
            cin>>p[i];
        for(int i=1;i<=n;i++)
            cin>>a[i];
        for(int i=0;i<=n;i++)
            lc[i]=rc[i]=siz[i]=0;
        int tp=0;
        for(int i=1;i<=n;i++)
        {
            int lst=0;
            while(tp&&p[stk[tp]]>p[i])
                lst=stk[tp--];
            if(tp)
                rc[stk[tp]]=i;
            lc[i]=lst;
            stk[++tp]=i;
        }
        int root=stk[1];
        dfs(root);
        for(int i=1;i<=n;i++)
            cout<<dp[root][i]<<" ";
        cout<<"\n";
    }
    return 0;
}

---

### 题解 7：AT ndpc F

- 作者：yangyang1000（UID 636442）
- 发布时间：2026-05-05 20:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lrp5vat5

[AT ndpc 合订本](https://www.luogu.com.cn/article/qmj57c9m)

## F

引理：对于任意的 $x<y$，区间 $[x,y]$ 的最小值位置等价于小根堆笛卡尔树上 $x$ 和 $y$ 的 $\operatorname{lca}$。证明显然。

这种最小值封闭的集合可以考虑在小根堆笛卡尔树上刻画，算是一个比较老的套路了。

所以现在我们的问题就变成了给定一棵二叉树，每个节点有权值 $a_i$，求对于每个 $1\le k\le n$，大小为 $k$ 的子集，使对于任意 $x,y \in S$，$\operatorname{lca}(x,y) \in S$ 的最小权值和。

到这里我们就可以列出树形 $dp$，其中 $f_{u,t}$ 为在以 $u$ 为根的子树中，不包含 $u$ 的大小为 $t$ 的连通子集的最小代价。而 $g_{u,t}$ 为在以 $u$ 为根的子树中，包含 $u$ 的大小为 $t$ 的连通子集的最小代价。

详细转移如下：

记录 $h_t=\min(f_t,g_t)$ 表示任意好子集的最小代价。

不选择 $u$，有 $f_{u,0}=0$ 和 $f_{u,t}=\min(h_{ls,t},h_{rs,t})$，其中 $t\ge1$。

选择 $u$，有 $g_{u,i+j+1}=\min(a_u+h_{ls,i}+h_{rs,j})$。

则最终答案 $ans_k$ 为 $\min (f_{rt,k},g_{rt,k})$。

时间复杂度 $O(n^2)$。

```cpp
#include<iostream>
#include<vector>
using namespace std;
#define int long long
const int N = 5005;
const int inf = 1e18;

int n,p[N],a[N],top,ls[N],rs[N],stk[N];

pair<vector<int>,vector<int> > dfs(int x)
{
    if(x == 0) {vector<int> f, g; f.push_back(0); g.push_back(inf); return {f,g};}
    pair<vector<int>,vector<int> > l = dfs(ls[x]), r = dfs(rs[x]);
    for(int i=0;i<l.first.size();i++) l.first[i] = min(l.first[i],l.second[i]);
    for(int i=0;i<r.first.size();i++) r.first[i] = min(r.first[i],r.second[i]);
    vector<int> f(l.first.size()+r.first.size(),inf), g(l.first.size()+r.first.size(),inf);
    f[0] = 0; for(int i=1;i<l.first.size();i++) f[i] = min(f[i],l.first[i]); for(int i=1;i<r.first.size();i++) f[i] = min(f[i],r.first[i]);
    for(int i=0;i<l.first.size();i++) for(int j=0;j<r.first.size();j++) g[i+j+1] = min(g[i+j+1],a[x]+l.first[i]+r.first[j]); return {f,g};
}

signed main()
{
    ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
    int ttt; cin >> ttt;
    while(ttt--)
    {
        cin >> n;
        for(int i=1;i<=n;i++) cin >> p[i];
        for(int i=1;i<=n;i++) cin >> a[i];
        for(int i=1;i<=n;i++) ls[i] = rs[i] = 0;
        top = 0;
        for(int i=1;i<=n;i++)
        {
            int lst = 0; while(top > 0 && p[stk[top]] > p[i]) lst = stk[top], top--;
            if(top > 0) rs[stk[top]] = i; ls[i] = lst; stk[++top] = i;
        }
        int rt = stk[1];
        pair<vector<int>,vector<int> > ans = dfs(rt);
        for(int i=1;i<=n;i++)
            cout << min(ans.first[i],ans.second[i]) << " ";
        cout << '\n';
    }
    return 0;
}
```

---

### 题解 8：题解：AT_ndpc2026_f 集合

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-05-07 10:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jfjqiww6

考虑笛卡尔树，我们建树之后，$\min(a_l,a_{l+1}\dots a_{r})$ 可以表示为 $a_{lca(l,r)}$。我们可以把序列的性质转移到树上，我们选择两个点 $u,v$，我们必须选择 $lca(u,v)$。

考虑树形 dp，由于笛卡尔树是二叉树，所以我们可以枚举左右两个子树选择了多少个点，如果两个子树都选择了点，那么我们必须选择当前节点。

代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=5007;
int n,a[N],stk[N],ls[N],rs[N],b[N];
int L,R,dp[N][N],sz[N];
void dfs(int id){
	sz[id]=1;
	if (ls[id]) dfs(ls[id]),sz[id]+=sz[ls[id]];
	if (rs[id]) dfs(rs[id]),sz[id]+=sz[rs[id]];
	for (int i=1; i<=sz[id]; i++) dp[id][i]=(int)1e18;
	for (int x=0; x<=sz[ls[id]]; x++) for (int y=0; y<=sz[rs[id]]; y++) 
		dp[id][x+y+1]=min(dp[id][x+y+1],dp[ls[id]][x]+dp[rs[id]][y]+b[id]),
		dp[id][x]=min(dp[id][x],dp[ls[id]][x]),
		dp[id][y]=min(dp[id][y],dp[rs[id]][y]);
}
void solve(){
	cin>>n; int pos=0,top=0,root=0; a[0]=(int)1e18;
	for (int i=1; i<=n; i++) a[i]=stk[i]=ls[i]=rs[i]=b[i]=sz[i]=0;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        pos=top; if (a[i]<a[root]) root=i;
        while(pos&&a[stk[pos]]>a[i])pos--;
        if(pos)rs[stk[pos]]=i;
        if(pos<top)ls[i]=stk[pos+1];
        stk[top=++pos]=i;
    }
    for (int i=1; i<=n; i++) cin>>b[i];
    dfs(root);
    for (int i=1; i<=n; i++) cout<<dp[root][i]<<" "; cout<<"\n";
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    int t; cin>>t;
    while (t--){solve();}
    
    return 0;
}
```

---

