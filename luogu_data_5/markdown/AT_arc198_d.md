# AT_arc198_d [ARC198D] Many Palindromes on Tree

- 难度：提高+/省选−（difficulty=5）
- 标签：并查集
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc198_d

## 题目描述

[problemUrl]: https://atcoder.jp/contests/arc198/tasks/arc198_d

给定一棵具有 $ N $ 个顶点的树 $ T $，顶点编号为 $ 1 $ 至 $ N $，以及一个 $ N \times N $ 的矩阵 $ A = (A_{i,j}) $。树 $ T $ 的第 $ i $ 条边连接顶点 $ U_i $ 和 $ V_i $。此外，矩阵 $ A $ 的元素为 $ 0 $ 或 $ 1 $。

我们定义整数序列 $ x = (x_1, x_2, \dots, x_N) $ 的**分数**如下：

- 对于顶点对 $ (i,j) $（$ 1 \le i,j \le N $），设 $ T $ 中从 $ i $ 到 $ j $ 的唯一简单路径经过的顶点为 $ v_1 = i, v_2, \dots, v_n = j $（因为 $ T $ 是树，所以简单路径唯一）。如果对于所有 $ k $（$ 1 \le k \le n $），都有 $ x_{v_k} = x_{v_{n+1-k}} $，则称 $ (i,j) $ 为**回文对**。
- 如果存在 $ (i,j) $ 满足 $ A_{i,j} = 1 $ 且 $ (i,j) $ 不是回文对，则 $ x $ 的分数为 $ 10^{100} $。
- 如果不存在这样的 $ (i,j) $，则 $ x $ 的分数为满足 $ 1 \le i,j \le N $ 且 $ (i,j) $ 是回文对的 $ (i,j) $ 的数量。

请计算所有可能的整数序列 $ x $ 的分数的最小值。

## 输入格式

输入通过标准输入给出，格式如下：

> $ N $  
> $ U_1 $ $ V_1 $  
> $ U_2 $ $ V_2 $  
> $ \vdots $  
> $ U_{N-1} $ $ V_{N-1} $  
> $ A_{1,1}A_{1,2}\dots A_{1,N} $  
> $ A_{2,1}A_{2,2}\dots A_{2,N} $  
> $ \vdots $  
> $ A_{N,1}A_{N,2}\dots A_{N,N} $

## 输出格式

输出所有整数序列 $ x $ 的分数的最小值。

## 样例

### 样例输入 #1

```text
4
1 2
1 3
1 4
1000
0101
0010
0101
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
7
7 2
4 1
6 5
1 6
3 4
2 3
1001000
0100000
0010000
1001001
0000100
0000010
0001001
```

### 样例输出 #2

```text
13
```

### 样例输入 #3

```text
10
7 5
10 3
7 6
6 10
8 3
9 3
5 4
1 5
2 10
1000000000
0100010000
0010010100
0001000000
0000100100
0110010000
0000001001
0010100110
0000000110
0000001001
```

### 样例输出 #3

```text
66
```

## 提示

### 约束条件

- $ 1 \le N \le 3000 $
- $ 1 \le U_i, V_i \le N $
- $ T $ 是一棵树。
- $ A_{i,j} \in \{0,1\} $
- $ A_{i,i} = 1 $
- $ A_{i,j} = A_{j,i} $

### 样例解释 #1

例如，当 $ x = (1,2,4,2) $ 时，不存在 $ (i,j) $ 满足 $ A_{i,j} = 1 $ 且 $ (i,j) $ 不是回文对。此时，回文对有 $ (1,1), (2,2), (3,3), (4,4), (2,4), (4,2) $ 共 $ 6 $ 个，因此分数为 $ 6 $。  
另一方面，当 $ x = (1,2,3,4) $ 时，对于 $ (i,j) = (2,4) $，$ A_{2,4} = 1 $ 但 $ (2,4) $ 不是回文对，因此分数为 $ 10^{100} $。

翻译由 DeepSeek V3 完成

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：[ARC198D] Many Palindromes on Tree 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2025-05-26 20:09
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/r5gjwosg

对于树上 $x$ 到 $y$ 的简单路径 $v_1=x,v_2,\ldots,v_{k-1},v_k=y$，令 $\mathrm{next}(x,y)$ 的值为一个二元组 $(v_2,v_{k-1})$；如果 $x,y$ 之间的距离 $\le 1$，令 $\mathrm{next}(x,y)=(-1,-1)$。这个信息可以通过 $N$ 遍 dfs $O(N^2)$ 预处理出来。

题目的条件等价于限定了若干组 $(u,v)$ 需要满足 $x_u=x_v$，而想要让最终的答案越小，$x$ 中的元素显然要尽量不同。使用并查集维护 $x_u=x_v$ 的条件，考虑所有 $A_{i,j}=1$ 的点对 $(i,j)$，需要满足 $x_i=x_j$，令 $(i',j')=\mathrm{next}(i,j)$，还需要满足 $x_{i'}=x_{j'}$……以此类推。直接模拟这个合并过程是 $O(N^3)$ 的，如果一个点对 $(i,j)$ 已经被考虑过（可以用一个 `bool` 数组记录一下），那么直接退出循环，这样时间复杂度就是 $O(N^2)$ 的（每个点对最多被遍历一次）。

这里有一个坑点：判断点对是否被考虑过，**千万不能直接判断并查集中它们是否在同一个集合中**！因为可能有一条限制是 $x_u=x_v$，另一条限制是 $x_v=x_w$，考虑到点对 $(u,w)$ 的时候由于在并查集中两者所在集合相同，所以直接 `break` 后，$\mathrm{next}(u,w)$ 就没有被合并，导致出现错误。赛时因为这个错误被这题击败了，如果你最后没反应过来，十万年都调不出来。

知道了 $x$ 序列的值后统计答案就是简单的，直接路径哈希：$h_{u,v}$ 表示 $u\to v$ 上的结点的 $x$ 的值顺序拼接形成的序列哈希值，一条路径 $(u,v)$ 是回文的当且仅当 $h_{u,v}=h_{v,u}$，而 $h$ 也是可以 $N$ 遍 dfs 预处理的，时间复杂度 $O(N^2)$。

所以总的时间复杂度 $O(N^2)$，可以通过。

放代码：

```cpp
#include<bits/stdc++.h>
#include<atcoder/all>
using namespace std;
typedef pair<int,int> pii;
const int B=6907;
int main(){
  ios::sync_with_stdio(false);
  cin.tie(0); cout.tie(0);
  int n,c=0; cin>>n;
  vector<vector<int> > g(n);
  for(int i=1;i<n;i++){
    int u,v; cin>>u>>v;
    g[--u].emplace_back(--v);
    g[v].emplace_back(u);
  }
  vector nx(n,vector<pii>(n,make_pair(-1,-1)));
  // 对应文章中的 next 数组
  for(int r=0;r<n;r++){
    vector<int> v;
    auto dfs=[&](auto &&self,int u,int f)->void{
      if(v.size()>2)nx[r][u]=make_pair(v[1],v[v.size()-2]);
      for(int i:g[u])
        if(i!=f)v.emplace_back(i),self(self,i,u),v.pop_back();
    };
    v={r},dfs(dfs,r,r);
  } // dfs 求 next 的值
  atcoder::dsu s(n);
  vector b(n,vector<bool>(n));
  // 标记一个点对是否被考虑过
  for(int i=0;i<n;i++)
    for(int j=0;j<n;j++){
      char x; cin>>x;
      if(i==j)continue;
      if(x&1){
        int u=i,v=j;
        while(~u&&!b[u][v])
          b[u][v]=true,s.merge(u,v),tie(u,v)=nx[u][v];
      }
    } // 往上跳 next，并查集维护合并
  vector<int> ld(n);
  for(int i=0;i<n;i++)
    ld[i]=s.leader(i)+1;
  vector h(n,vector<unsigned long long>(n));
  for(int r=0;r<n;r++){
    auto dfs=[&](auto &&self,int u,int f)->void{
      for(int i:g[u])
        if(i!=f)h[r][i]=h[r][u]*B+ld[i],self(self,i,u);
    }; // 计算路径哈希
    h[r][r]=ld[r],dfs(dfs,r,r);
  }
  for(int i=0;i<n;i++)
    for(int j=0;j<n;j++)
      if(h[i][j]==h[j][i])c++;
  cout<<c<<endl;
  return 0;
}
```

---

### 题解 2：题解：AT_arc198_d [ARC198D] Many Palindromes on Tree

- 作者：Rain_zyl（UID 565742）
- 发布时间：2025-05-27 09:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9xz4a3ei

回文相当于限制了两个数的颜色必须相等。

把这些限制用并查集算完后，显然只需要不同的并查集的数不同即可，然后用哈希计算答案。

可惜路径的长度和是 $O(n^3)$ 的，只需要加个剪枝：从远到近合并，如果当前点对之前合并过了就直接退出，最终时间复杂度 $O(n^2)$。


```cpp
#include<bits/stdc++.h>
#define ll long long
#define int ll
#define L x<<1
#define R x<<1|1
#define mid ((l+r)>>1)
#define lc L,l,mid
#define rc R,mid+1,r
#define Root 1,1,n
#define OK Ll<=l&&r<=Rr
#define rep(x,y,z) for(int x=(y);x<=(z);x++)
#define per(x,y,z) for(int x=(y);x>=(z);x--)
#define repn(x) rep(x,1,n)
#define repm(x) rep(x,1,m)
#define pb push_back
#define e(x) for(int i=h[x],y=to[i];i;i=nxt[i],y=to[i])
#define E(x) for(auto y:p[x])
#define Pi pair<int,int>
#define ui unsigned ll
#define YY puts("Yes"),exit(0)
#define NN puts("No"),exit(0)
#define yy return puts("Yes"),void()
#define nn return puts("No"),void()
inline int read(){int s=0,w=1;char c=getchar();while(c<48||c>57) {if(c=='-') w=-1;c=getchar();}while(c>=48&&c<=57)s=(s<<1)+(s<<3)+c-48,c=getchar();return s*w;}
inline void pf(int x){if(x<0) putchar('-'),x=-x;if(x>9)pf(x/10);putchar(x%10+48);}
using namespace std;
const int N=3e3+5,M=1e6+5,inf=(1LL<<30)-1,mod=1e9+7;
const ll llf=1e18;
inline void add(int &a,int b){((a+=b)>=mod) and (a-=mod);}
inline int Add(int a,int b){return add(a,b),a;}
inline int mul(int a,int b){return 1LL*a*b%mod;}
inline void Mul(int &a,int b){a=mul(a,b);}
inline void red(int &a,int b){add(a,mod-b);}
inline int Red(int a,int b){return red(a,b),a;}
inline int qp(int a,ll b){if(!b)return 1;int c=qp(a,b>>1LL);Mul(c,c);if(b&1)Mul(c,a);return c;}
inline int INV(int x){return qp(x,mod-2);}
int n,a[N][N],b[N],h[N],to[N<<1],nxt[N<<1],cnt;
const ui base=13331;
inline void add_(int a,int b){
	to[++cnt]=b,nxt[cnt]=h[a],h[a]=cnt;
}
int f[N];
ui H[N][N];
inline int find(int x){
	return f[x]==x?x:f[x]=find(f[x]);
}
inline void Dfs(int x,int fa,int rt){
	if(!fa)H[x][x]=find(x);
	else H[rt][x]=H[rt][fa]*base+find(x);
	e(x)if(y^fa)Dfs(y,x,rt);
}
vector<int>p[N];
int F[N],dep[N],Fa[N][N];
inline void dfs(int x,int fa,int rt){
	Fa[x][rt]=fa;
	e(x)if(y^fa)dfs(y,x,rt);
}
bool v[N][N];
inline void dfs_(int x,int fa,int rt){
	if(a[rt][x]){
		int Now=rt,nx=x;
		while(1){
			if(v[Now][nx]||Now==nx)break;
			f[find(Now)]=find(nx);
			v[Now][nx]=v[nx][Now]=1;
			if(Now==Fa[nx][rt])break;
			Now=Fa[Now][nx],nx=Fa[nx][rt];
		}
	}
	e(x)if(y^fa)dfs_(y,x,rt);
} 
inline void Main(){
	n=read();
	repn(i)f[i]=i;
	rep(i,2,n){
		int x=read(),y=read();
		add_(x,y),add_(y,x);
	}
	repn(x){
		string s;
		cin>>s;
		repn(y)a[x][y]=s[y-1]-'0';
	}
	repn(x)dfs(x,0,x);
	repn(x)dfs_(x,0,x);
	repn(x)Dfs(x,0,x);
	
	int ans=0;
	repn(x)repn(y)ans+=H[x][y]==H[y][x];
	cout <<ans;
}
signed main(){
	int T=1;
	while(T--)Main();
	return 0;
}

```

---

### 题解 3：题解：AT_arc198_d [ARC198D] Many Palindromes on Tree

- 作者：flyfreemrn（UID 300370）
- 发布时间：2025-05-29 21:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cn3o1fwc

## [D. Many Palindromes on Tree]((https://atcoder.jp/contests/arc198/tasks/arc198_d))

先想到暴力的写法，每个要求的对称路径我们暴力更新，用并查集维护相同颜色的点，然后从每个点开始向外扩展找答案，复杂度为 $O(n^3)$。

然后，本人的思路是找到每一个要求对称的路径的中点，作为对称中心标记出来，然后找所有的对称中心统计答案，然而发现更新的复杂度退化到 $O(n^3)$，又想到把树划分成链去维护，但是找不到合理的链划分的方式。

正解的思路很巧妙，我们由更严格的条件去推他的前置条件，对于一对要求的点对 $(x,y)$，我们需要让 $col_x = col_y$ 且 $x$ 和 $y$ 在路径上的下一个点之间也要形成对称的路径，这样我们就把一个大条件拆成了一个小条件和一个关于颜色的限制。

因此，我们就能找到一个按照距离从大到小的顺序去推我们点对间的限制，然后用并查集维护颜色限制，对于答案统计，我们按照距离从小到大的顺序去统计每一个点对。

具体来说，我们对于每一个点对维护 $f(x, y)$。表示 $x$ 到 $y$ 的路径上的 $x$ 的第一个后继节点，可以 $O(n^2)$ 的预处理。找到每一个点对，按照距离从大到小排序，记录 $A(x, y)$ 表示 $x$ 和 $y$ 之间的路径是否对称，如果有 $A(x, y) = 1$，那么有 $A(f(x, y), f(y, x)) = 1, col_x = col_y$，这样我们得知了由给定的限制得到的对称路径。

统计答案时，我们将点对按距离从小到大排序，对于一个点对 $(x, y)$，如果 $A(f(x, y), f(y, x)) = 1$ 且 $col_x = col_y$，我们可以推得 $A(x, y) = 1$，和上面是一样的。

---

### 题解 4：题解：AT_arc198_d [ARC198D] Many Palindromes on Tree

- 作者：lrx___（UID 989792）
- 发布时间：2025-05-28 23:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/thcmvn30

首先，我们可以把同一种颜色的点用并查集连接起来。

接下来，对于没有连接的点，我们给它们选择不同的颜色，一定是不劣的。因此所有不连接的点会有不同的颜色。

现在，路径 $\{v_1, v_2, \dots, v_l\}(l \ge 3)$ 是回文的，当且仅当 $v_1$ 和 $v_l$ 颜色相同，并且路径 $\{v_2, v_3, \dots, v_{l - 1}\}$ 是回文的。

于是我们设 $p(i, j)$ 表示路径 $(i, j)$ 是否为回文。在求出并查集后，这个可以用记忆化搜索实现，比较容易。

那么如何求并查集呢？

我们设 $f(i, j)$ 表示是否有一条路径，限制了 $(i, j)$ 颜色相同。最后把 $f(i, j)$ 为真的点对合并即可。

直接求是 $\mathcal{O}(N^3)$ 的。但我们发现：如果我们在标记路径 $(u, v)$ 时，$(u, v)$ 已经标记过，那么后面的也一定标记过了。这时候我们就可以退出了。

这样标记次数为 $\mathcal{O}(N^2)$。可以通过。

此时读者可能会有疑问：直接在并查集中合并 $(i, j)$ 行吗？为什么需要 $f(i, j)$？

这样是不正确的。如果 $(i, j)$ 被合并过了，也有可能意味着存在一个 $k$，$i$ 和 $k$ 颜色相同，$j$ 和 $k$ 也颜色相同，但并没有直接限制路径 $(i, j)$ 是回文的。这时不能退出。

代码：

```cpp
#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using bool_t = unsigned char;
void fast_io() { ios::sync_with_stdio(false); cin.tie(nullptr); }

// vis[i][j] 即为思路中的 f(i, j) 兼 p(i, j) =2:还未计算 =1:路径一定回文 =0:一定不回文
// fa[i][j] 表示 i 的第 j 级祖先
constexpr int MAXN = 3005;
bool_t vis[MAXN][MAXN];
int N, fa[MAXN][MAXN], lca[MAXN][MAXN], dep[MAXN], f[MAXN];
vector<int> g[MAXN];

void dfs0(int u, int father) {
  fa[u][1] = father;
  dep[u] = dep[father] + 1;
  // 预处理 fa
  for (int i = 2; i <= N; ++i) {
    fa[u][i] = fa[fa[u][i - 1]][1];
  }
  for (int v : g[u]) {
    if (v == father) continue;
    dfs0(v, u);
  }
}
/// @brief 记忆化 LCA，将深度大的向上跳一层
int get_lca(int u, int v) {
  if (lca[u][v]) {
    return lca[u][v];
  }
  if (u == v) {
    return lca[u][v] = u;
  }
  if (dep[u] < dep[v]) {
    swap(u, v);
  }
  return lca[u][v] = lca[v][u] = get_lca(fa[u][1], v);
}

/// @brief 标记路径 (u, v) 一定回文
void update(int u, int v) {
  int lca = get_lca(u, v);
  // 先将浅的一侧走到 LCA
  if (dep[u] > dep[v]) swap(u, v);
  while (u != lca) {
    if (vis[u][v] == 1) {
      return;
    }
    vis[u][v] = vis[v][u] = 1;
    u = fa[u][1];
    v = fa[v][1];
  }
  // 这是一条由上至下的路径
  while (dep[u] < dep[v]) {
    if (vis[u][v] == 1) return;
    vis[u][v] = vis[v][u] = 1;
    // u 的下一个点应这样计算
    u = fa[v][dep[v] - dep[u] - 1];
    v = fa[v][1];
  }
}
int fd(int k) {
  return f[k] == k ? k : f[k] = fd(f[k]);
}
/// @brief 返回 (u, v) 是否一定是回文
bool_t get_res(int u, int v) {
  if (dep[u] < dep[v]) {
    swap(u, v);
  }
  if (vis[u][v] != 2) {
    return vis[u][v];
  }
  if (fd(u) != fd(v)) {
    // u 和 v 未合并，一定不回文
    return vis[u][v] = vis[v][u] = 0;
  }
  if (fa[u][1] == v) {
    // 长度为 2
    return vis[u][v] = vis[v][u] = 1;
  }
  // 现在 u 与 v 颜色相同，看看之间的路径是否回文
  if (get_lca(u, v) == v) {
    // 从上到下的路径
    return vis[u][v] = vis[v][u] = get_res(fa[u][1], fa[u][dep[u] - dep[v] - 1]);
  }
  // 先向上再向下的路径
  return vis[u][v] = vis[v][u] = get_res(fa[u][1], fa[v][1]);
}
void solve() {
  cin >> N;
  for (int i = 1, u, v; i < N; ++i) {
    cin >> u >> v;
    g[u].push_back(v);
    g[v].push_back(u);
  }
  for (int i = 1; i <= N; ++i) {
    fill_n(vis[i] + 1, N, 2);
    vis[i][i] = 1;
  }
  dfs0(1, 0);
  char c;
  for (int i = 1; i <= N; ++i) {
    for (int j = 1; j <= N; ++j) {
      cin >> c;
      if (c == '1') {
        update(i, j);
      }
    }
  }
  // 计算并查集
  iota(f + 1, f + N + 1, 1);
  for (int i = 1; i <= N; ++i) {
    for (int j = 1; j <= N; ++j) {
      if (vis[i][j] == 1) {
        f[fd(i)] = fd(j);
      }
    }
  }
  // 统计答案
  int ans = 0;
  for (int i = 1; i <= N; ++i) {
    for (int j = 1; j <= N; ++j) {
      ans += get_res(i, j);
    }
  }
  cout << ans << '\n';
}
int main() {
  fast_io();
  int T = 1;
  // cin >> T;
  while (T--) {
    solve();
  }
  return 0;
}
```

---

### 题解 5：ad-hoc

- 作者：EricWan（UID 377873）
- 发布时间：2025-05-28 22:32
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/cmcnge7v

随机区分的 trash 场，被 B $Z=0$ 壮丝了。但是还是要来水题解的。

规定链长为边数。

首先，树上一个路径的颜色是回文的是一个抽象的条件，根据回文的定义，这个条件被细拆之后是一个 $O(n)$ 个颜色相等的点，考虑使用并查集维护，忽略并查集复杂度也最劣是一个 $O(n^3)$ 的，显然是会 T 飞的。然后我们会发现我们这个方法的瓶颈或者说劣势在于重复标记。

我们再观察，如果一个长度大于等于 $3$ 的限制存在，那么将这个限制的两头砍掉也是一个限制，我们针对每一个限制都砍，得到了一个更大的限制集合。然后我们会惊喜地发现，啥用没有。

但是这真的啥用没有吗？

之前的分散的限制，一个限制需要被标记 $O(n)$ 次，但是现在的一个限制只需要被标记 $1$ 次，也就是两头，其他的因为已经覆盖到长度更小的限制了，就可以让它们来进行标记。这样就极大地避免了重复标记。总标记数不超过 $n^2$。

并查集维护后，每一个集合都染一个不同的颜色，显然一定是最优的，反证即可。

考虑如何计算答案，首先可能可以树上差分维护哈希，当然也可以类似上面的方法逆向执行，也就是长度从小到大枚举链，对于每一个链，如果把两头砍掉后是回文而且长度相等，这个链就是回文，然后这题就做完了。

练习循环结构。

```cpp
#define MAXN 3005
int n, // N
	dis[MAXN][MAXN], // 两点距离
	dir[MAXN][MAXN], // dir[i][j] 为链 (i,j) 砍掉 i 后的 i 这端的新节点编号
	ansans, // 最终答案
	fa[MAXN]; // 并查集
char a[MAXN][MAXN];
vector<int> e[MAXN];
vector<pair<int, int> > vec[MAXN]; // 用于以长度为关键字维护链
void dfs(int cur, int fa, int rt, int d) { // 计算 dis 和 dir
	dis[rt][cur] = dis[cur][rt] = d;
	dir[cur][rt] = fa;
	for (int i : e[cur])
		if (i != fa)
			dfs(i, cur, rt, d + 1);
}
int getfa(int id) { // 并查集
	return fa[id] == id ? id : (fa[id] = getfa(fa[id]));
}
signed main() {
	cin >> n;
	for (int i = 1; i <= n; i++) fa[i] = i;
	graph_algorithm::read_graph_u_u(e, n - 1);
	for (int i = 1; i <= n; i++) dfs(i, 0, i, 0); // 计算 dis 和 dir
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++)
			vec[dis[i][j]].push_back({i, j}); // 以长度为关键字维护链
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++)
			cin >> a[i][j];
	for (int i = n - 1; i >= 3; i--)
		for (pair<int, int> j : vec[i])
			if (a[j.first][j.second] == '1')
				a[dir[j.first][j.second]][dir[j.second][j.first]] = '1'; // 覆盖砍掉两头的链
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++)
			if (a[i][j] == '1')
				fa[getfa(i)] = getfa(j); // 维护颜色
	for (pair<int, int> i : vec[1])
		if (getfa(i.first) == getfa(i.second))
			a[i.first][i.second] = '1'; // 相邻的颜色相等，显然回文
	for (int i = 2; i <= n - 1; i++)
		for (pair<int, int> j : vec[i])
			if (a[dir[j.first][j.second]][dir[j.second][j.first]] == '1'
			 && getfa(j.first) == getfa(j.second))
				a[j.first][j.second] = '1'; // 反着覆盖，增加两个端点也是回文，那就会出现新的回文链
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++)
			if (a[i][j] == '1')
				ansans++; // 计算答案
	cans << ansans << endl;
	return 0;
}
```

---

### 题解 6：题解：AT_arc198_d [ARC198D] Many Palindromes on Tree

- 作者：shinzAnmono（UID 610557）
- 发布时间：2025-05-27 13:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mtou0ibe

对于一个回文路径 $p_1,p_2,\ldots, p_k$，有 $x_{p_i}=x_{p_{k-i+1}}$。显然地，我们要让 $x_i$ 中有尽可能多的不同的值。使用并查集维护值相同的位置即可。这样是 $O(n^3)$ 的，我们需要优化。

考虑对并查集维护的过程进行优化。设 $f_x(y)$ 表示以 $x$ 为根时 $y$ 的父节点。则 $(u,v)$ 是回文对可推出 $x_u=x_v$ 且 $(f_{u}(v),f_{v}(u))$ 是回文对，这样就节省了枚举路径的时间。我们只需要根据路径长度从大到小枚举所有数对即可。

接下来考虑如何计算答案。根据路径长度从小往大枚举 $(u,v)$，如果 $(f_{u}(v),f_v(u))$ 是回文对，且 $x_u=x_v$，则 $(u,v)$ 也是回文对。

写代码要注意 $dis(u,v)=1$ 的特殊情况。

```cpp
#include<iostream>
#include<algorithm>
#include<numeric>
#include<vector>
const int sz=3010;
std::string s[sz];
std::basic_string<int>graph[sz];
int f[sz][sz],dis[sz][sz];
void dfs(int u,int fau,int *fa,int *dis){
  fa[u]=fau;
  for(int v:graph[u]){
    if(v==fau)continue;
    dis[v]=dis[u]+1;
    dfs(v,u,fa,dis);
  }
}
struct UFS{
  int fa[sz],ssz[sz];
  void clear(int n){
    std::iota(fa+1,fa+n+1,1);
    std::fill(ssz+1,ssz+n+1,1);
  }
  int find(int u){
    if(fa[u]==u)return u;
    return fa[u]=find(fa[u]);
  }
  void merge(int u,int v){
    int fu=find(u),fv=find(v);
    if(fu==fv)return;
    if(ssz[fu]>ssz[fv])std::swap(fu,fv);
    fa[fu]=fv,ssz[fv]+=ssz[fu];
  }
}ufs;
std::vector<std::pair<int,int>>P[sz];
int main(){
  std::ios::sync_with_stdio(false);
  std::cin.tie(nullptr);
  int n;
  std::cin>>n;
  for(int i=1,u,v;i<n;i++)std::cin>>u>>v,graph[u]+=v,graph[v]+=u;
  for(int i=1;i<=n;i++)std::cin>>s[i],s[i]=" "+s[i];
  for(int i=1;i<=n;i++)dfs(i,0,f[i],dis[i]);
  for(int i=1;i<=n;i++)
    for(int j=1;j<=n;j++)P[dis[i][j]].emplace_back(i,j);
  ufs.clear(n);
  for(int i=n;i>=1;i--){
    for(auto [x,y]:P[i]){
      if(s[x][y]=='1'){
        int dx=f[y][x],dy=f[x][y];
        s[dx][dy]='1',ufs.merge(x,y);
      }
    }
  }
  int ans=n;
  for(auto [x,y]:P[1])
    if(ufs.find(x)==ufs.find(y))s[x][y]='1',ans++;
  for(int i=2;i<=n;i++){
    for(auto [x,y]:P[i]){
      int dx=f[y][x],dy=f[x][y];
      if(s[dx][dy]=='1'&&ufs.find(x)==ufs.find(y))s[x][y]='1',ans++;
    }
  }
  std::cout<<ans<<"\n";
  return 0;
}
```

---

### 题解 7：ARC198D 题解

- 作者：zhoumurui（UID 305928）
- 发布时间：2025-05-25 22:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9b01e23i

### 题面展示

给一棵 $n$ 个点的树。你需要给树上的每一个点各赋一个点权。

对于一个点对 $(x,y)$，如果从 $x$ 到 $y$ 的简单路径上的点的权值是回文的，那么这个点对被称为**回文对**。

给出了一些点对，要求在你构造的点权下，这些点对是回文对，问满足要求的构造产生的回文对的最小数量。

### 解题思路

当 $A_{i,j} = 1$ 时 $(i,j)$ 必须是回文对。

令 $f_{i,j}$ 表示从 $i$ 到 $j$ 的链中第二个点的编号。那么 $(i,j)$ 是回文对会导致 $(f_{i,j},f_{j,i})$ 是回文对。

这样之后，我们枚举每一个 $A_{i,j}=1$ 的位置，分别让 $i,j$ “互相靠近”，来获得“权值应当相等的点对”。注意到每个点对只需要访问一次，因此进行一下剪枝（**遇到访问过的点对就停止**），这样做的时间复杂度是 $O(n^2)$。

用并查集构造一组点权，用这组点权求得答案，用类似的剪枝优化到 $O(n^2)$。

考虑到使用了并查集，时间复杂度为 $O(n^2 \log n)$。

### 代码展示

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

int n;
int h[3005],e[6005],ne[6005],idx;
char a[3005][3005];
void add(int u,int v){
    e[++idx]=v;
    ne[idx]=h[u];
    h[u]=idx;
}
int f[3005],nee[3005][3005];
void dfs(int u,int fa){
    f[u]=fa;
    for (int i=h[u];i;i=ne[i]){
        int v=e[i];
        if (v==fa)continue;
        dfs(v,u);
    }
}
int t[3005][3005];
int dsu[3005];
int find(int x){
    if (dsu[x]==x)return x;
    return dsu[x]=find(dsu[x]);
}
void merge(int x,int y){
    x=find(x),y=find(y);
    dsu[x]=y;
}
int res[3005][3005];
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    //n=3000;
    cin>>n;
    for (int i=1;i<n;i++){
        int u,v;
        //u=i,v=i+1;
        cin>>u>>v;
        add(u,v);
        add(v,u);
    }
    
    dfs(1,0);
    for (int i=1;i<=n;i++){
        for (int j=i;j;j=f[j]){
            nee[f[j]][i]=j;
        }
    }
    for (int i=1;i<=n;i++){
        for (int j=1;j<=n;j++){
            //a[i][j]=rand()%2;
            cin>>a[i][j];
            if (a[i][j]=='0')continue;
            int u=i,v=j;
            while (!t[u][v]){
                if (u==v)break;
                t[u][v]=1;
                if (nee[u][v]==v){
                    break;
                }
                int temp=(nee[u][v]?nee[u][v]:f[u]);
                v=(nee[v][u]?nee[v][u]:f[v]);
                u=temp;
            }
        }
    }
    for (int i=1;i<=n;i++){
        dsu[i]=i;
    }
    for (int i=1;i<=n;i++){
        for (int j=1;j<=n;j++){
           // cout<<t[i][j]<<" ";
            if (t[i][j])merge(i,j);
        }
        //cout<<"\n";
    }
    memset(res,-1,sizeof(res));
    for (int i=1;i<=n;i++){
        for (int j=1;j<=n;j++){
            if (find(i)!=find(j))res[i][j]=0;
            //cout<<res[i][j]<<" ";
        }
        //cout<<endl;
    }
    for (int i=1;i<=n;i++){
        for (int j=1;j<=n;j++){
            int u=i,v=j;
            int flag=1;
            while (1){
                if (u==v)break;
                if (!res[u][v]){
                    flag=0;
                    break;
                }
                if (res[u][v]==1){
                    break;
                }
                if (nee[u][v]==v&&find(u)==find(v)){
                    break;
                }
                int temp=(nee[u][v]?nee[u][v]:f[u]);
                v=(nee[v][u]?nee[v][u]:f[v]);
                u=temp;
            }
            //cout<<i<<" "<<j<<" "<<flag<<"\n";
            u=i,v=j;
            while (1){
                res[u][v]=flag;
                if (u==v)break;
                if (res[u][v]!=-1){
                    break;
                }
                if (nee[u][v]==v&&find(u)==find(v)){
                    break;
                }
                int temp=(nee[u][v]?nee[u][v]:f[u]);
                v=(nee[v][u]?nee[v][u]:f[v]);
                u=temp;
            }
        }
    }
    int ans=0;
    for (int i=1;i<=n;i++){
        for (int j=1;j<=n;j++){
            ans+=res[i][j];
            //cout<<res[i][j]<<" ";
        }
        //cout<<"\n";
    }
    cout<<ans<<"\n";
    return 0;
}
```

---

### 题解 8：题解：AT_arc198_d [ARC198D] Many Palindromes on Tree

- 作者：ax_by_c（UID 622711）
- 发布时间：2025-05-30 07:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/df1qiap1

相当于有一些相等的限制，用连边表示，那么一个连通块内必须相等。

为了最优，不同连通块的值肯定不等，于是两个位置相同等价于连通块相同。于是我们只需要求出 dsu 再求答案就好了。

直接做肯定是 $O(n^3)$ 的，不难发现这两个东西都可以递推，预处理路径后继即可，时间复杂度 $O(n^2)$。

你谷真神了不给过，还要补充说明：

若 $A_{i,j}$ 等于 $1$ 则需要类似回文的连边，考虑直接写一个 dfs 函数来处理。可以发现若已经连边了则里面已经连好了，不需要继续 dfs 了，因此时间复杂度是 $O(n^2)$ 的。

判定的时候可以记为里面合法且两端点在同一连通块，显然可以记搜，时间复杂度 $O(n^2)$。

```cpp
#include<bits/stdc++.h>
#define rep(i,l,r) for(int i=(l);i<=(r);i++)
#define per(i,r,l) for(int i=(r);i>=(l);i--)
#define repll(i,l,r) for(ll i=(l);i<=(r);i++)
#define perll(i,r,l) for(ll i=(r);i>=(l);i--)
#define pb push_back
#define ins insert
#define clr clear
using namespace std;
namespace ax_by_c{
typedef long long ll;
const int N=3005;
int n,dis[N][N],nxt[N][N];
vector<int>g[N];
bool f[N][N];
void dfs(int u,int fa,int rt,int d){
	dis[rt][u]=d;
	for(auto v:g[u]){
		if(v==fa)continue;
		nxt[rt][v]=u;
		dfs(v,u,rt,d+1);
	}
}
void ff(int x,int y){
	if(f[x][y])return ;
	f[x][y]=1;
	if(dis[x][y]>1)ff(nxt[y][x],nxt[x][y]);
}
struct DSU{
	struct node{
		int fa,sz;
	}a[N];
	void Init(int n){
		rep(i,1,n)a[i]={i,1};
	}
	int find(int x){
		if(a[x].fa==x)return x;
		return a[x].fa=find(a[x].fa);
	}
	bool meg(int x,int y){
		x=find(x),y=find(y);
		if(x==y)return 0;
		if(a[x].sz<a[y].sz)swap(x,y);
		a[y].fa=x;
		a[x].sz+=a[y].sz;
		return 1;
	}
}dsu;
bool mk[N][N],res[N][N];
bool G(int x,int y){
	if(mk[x][y])return res[x][y];
	mk[x][y]=1;
	if(dsu.find(x)==dsu.find(y)){
		if(dis[x][y]<=1)res[x][y]=1;
		else res[x][y]=G(nxt[y][x],nxt[x][y]);
	}
	return res[x][y];
}
void slv(){
	scanf("%d",&n);
	rep(_,1,n-1){
		int u,v;
		scanf("%d %d",&u,&v);
		g[u].pb(v);
		g[v].pb(u);
	}
	rep(i,1,n)dfs(i,-1,i,0);
	rep(x,1,n)rep(y,1,n){
		char t;
		scanf(" %c",&t);
		if(t=='1')ff(x,y);
	}
	dsu.Init(n);
	rep(x,1,n)rep(y,1,n)if(f[x][y])dsu.meg(x,y);
	int ans=0;
	rep(x,1,n)rep(y,1,n)if(G(x,y))ans++;
	printf("%d\n",ans);
}
void main(){
	int T=1;
	// int csid=0;scanf("%d",&csid);
    // scanf("%d",&T);
    while(T--)slv();
}
}
int main(){
	string __name="";
	if(__name!=""){
		freopen((__name+".in").c_str(),"r",stdin);
		freopen((__name+".out").c_str(),"w",stdout);
	}
	ax_by_c::main();
	return 0;
}
```

---

### 题解 9：ARC198D 题解

- 作者：lmh_qwq（UID 369782）
- 发布时间：2025-05-29 11:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qwtl7vpa

将题目转化为：给每个点赋权值，有限制 $(i,j)$ 表示 $i$ 到 $j$ 路径上权值的序列必须回文，然后需要最小化回文的路径数。

首先一定有解：给所有点赋一样的权值即可。

然后考虑限制。一个长度 $L$ 的限制相当于强制让 $[\frac{L}{2}]$ 对点的权值相同，可以用并查集维护。我们希望答案尽可能小，所以最后并查集上属于不同连通块的点权值一定不同。

然而限制总数是 $O(n^2)$ 的，暴力做复杂度为 $O(n^3)$，考虑优化。

从大到小枚举长度 $L$，处理一个限制的时候只配对最外面一对点，然后将其转化为长度为 $L-2$ 的限制。对限制进行去重，复杂度就可以减小到 $O(n^2)$。

统计答案也是类似的：从长度为 $0$ 或 $1$ 的路径开始，每次找到一条回文路径之后尝试往外扩张，复杂度也是 $O(n^2)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll int
const int N=3007;
int n,a[N][N],p[N][N],dis[N][N],id[N],tI[N],tO[N],fa[N],timer,dep[N],ans;
char s[N];
vector<int> to[N];
vector<pair<int,int> > vec[N];
queue<pair<int,int> > q;
int getfa(int x){return x==fa[x]?x:fa[x]=getfa(fa[x]);}
void dfs(int u,int fa){
	::fa[u]=u;dep[u]=dep[fa]+1;
	tI[u]=tO[u]=++timer;
	id[timer]=u;
	for (int i=1;i<=n;++i) p[u][i]=fa;
	p[u][u]=u;
	for (auto v:to[u]) if (v!=fa){
		dfs(v,u);
		for (int i=tI[v];i<=tO[v];++i) p[u][id[i]]=v;
		for (int i=tI[u];i<=tO[u];++i) for (int j=tI[v];j<=tO[v];++j) dis[id[i]][id[j]]=dis[id[j]][id[i]]=dep[id[i]]+dep[id[j]]-2*dep[u];
		tO[u]=tO[v];
	}
}
int main(){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	cin>>n;
	for (int u,v,i=1;i<n;++i){
		cin>>u>>v;
		to[u].emplace_back(v);to[v].emplace_back(u);
	}
	dfs(1,0);
	for (int i=1;i<=n;++i){
		cin>>(s+1);
		for (int j=1;j<=n;++j) a[i][j]=s[j]^'0';
	}
	for (int i=1;i<=n;++i) for (int j=i;j<=n;++j) if (a[i][j]||a[j][i]){
		vec[dis[i][j]].emplace_back(i,j);
		a[i][j]=a[j][i]=1;
	}
	for (int i=n;~i;--i) for (auto p:vec[i]){
		fa[getfa(p.first)]=getfa(p.second);
		if (i<=1) continue;
		int u=::p[p.first][p.second],v=::p[p.second][p.first];
		if (!a[u][v]){
			a[u][v]=a[v][u]=1;
			vec[i-2].emplace_back(u,v);
		}
	}
//	for (int i=1;i<=n;++i) cout<<fa[i]<<' ';cout<<endl;
	for (int i=1;i<=n;++i) getfa(i);
	for (int i=1;i<=n;++i) q.emplace(i,i);
	for (int i=1;i<=n;++i) for (auto j:to[i]) if (getfa(i)==getfa(j)) q.emplace(i,j);
	while(!q.empty()){
		auto u=q.front().first,v=q.front().second;q.pop();
		++ans;
		for (auto i:to[u]) if (i!=p[u][v]) for (auto j:to[v]) if (j!=p[v][u]&&i!=j&&fa[i]==fa[j]) q.emplace(i,j);
	}
	cout<<ans<<endl;
	return 0;
}
```

---

