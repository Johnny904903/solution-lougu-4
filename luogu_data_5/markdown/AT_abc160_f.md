# AT_abc160_f [ABC160F] Distributing Integers

- 难度：提高+/省选−（difficulty=5）
- 标签：树形 DP, 组合数学
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc160_f

## 题目描述

有一棵包含 $N$ 个顶点的树，顶点编号为 $1$ 到 $N$。这棵树的第 $i$ 条边连接了顶点 $a_i$ 和顶点 $b_i$。

对于 $k=1,\ldots,N$，请解决以下问题：

- 按照如下步骤，在树的每个顶点上写一个整数。
  - 首先，在顶点 $k$ 上写 $1$。
  - 然后依次将 $2,\ldots,N$ 写到顶点上。每次选择要写入的顶点时，需满足以下条件：
      - 该顶点尚未被写入整数，且与已写入整数的顶点相邻。如果有多个满足条件的顶点，则从中随机选择一个。
- 求所有可能的整数写法的数量，并对 $10^9+7$ 取模。

## 输入格式

输入以如下格式从标准输入读入。

> $N$  
> $a_1$ $b_1$  
> $a_2$ $b_2$  
> $\vdots$  
> $a_{N-1}$ $b_{N-1}$

## 输出格式

请按顺序输出 $k=1,2,\ldots,N$ 的答案，每行一个。

## 样例

### 样例输入 #1

```text
3
1 2
1 3
```

### 样例输出 #1

```text
2
1
1
```

### 样例输入 #2

```text
2
1 2
```

### 样例输出 #2

```text
1
1
```

### 样例输入 #3

```text
5
1 2
2 3
3 4
3 5
```

### 样例输出 #3

```text
2
8
12
3
3
```

### 样例输入 #4

```text
8
1 2
2 3
3 4
3 5
3 6
6 7
6 8
```

### 样例输出 #4

```text
40
280
840
120
120
504
72
72
```

## 提示

## 限制条件

- $2 \leq N \leq 2 \times 10^5$
- $1 \leq a_i, b_i \leq N$
- 给定的图一定是一棵树

## 样例解释 1

该输入对应的图如下所示。  
![](https://img.atcoder.jp/ghi/1c88b0eb716ba399b1c5d6565ab62337.png)  
对于 $k=1$ 的情况，有如下两种整数写法：
- 在顶点 $1,2,3$ 上分别写 $1,2,3$
- 在顶点 $1,2,3$ 上分别写 $1,3,2$

## 样例解释 2

该输入对应的图如下所示。  
![](https://img.atcoder.jp/ghi/c47c7798f88e7bfec30fbd664dc9ad50.png)

## 样例解释 3

该输入对应的图如下所示。  
![](https://img.atcoder.jp/ghi/e9c09403f8d96ae4e679a226993defa6.png)

## 样例解释 4

该输入对应的图如下所示。  
![](https://img.atcoder.jp/ghi/a85459a03d436560bfe2e911d8cec4e6.png)

由 ChatGPT 4.1 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：题解 AT4826 【[ABC160F] Distributing Integers】

- 作者：ix35（UID 113546）
- 发布时间：2020-03-29 09:29
- 点赞：21
- 原文链接：https://www.luogu.com.cn/article/mspcf8gp

第一次 ABC 打到 Rank 3（21min），写篇题解纪念一下。

考虑计算询问中第 $i$ 项的答案，我们容易发现以 $i$ 为根时，题目要求的填数方案就是：一个点的数必须在父亲之后填。

所以这就是一个拓扑排序计数问题。

对于树上拓扑排序计数，有结论 $\dfrac{n!}{\prod siz_u}$，这是因为每个点 $u$ 的子树内部排列都只有 $\dfrac{1}{siz_u}$ 种是合法的（即 $u$ 在最前面的那一些）。

$n!$ 是固定的不用管，我们只需要求出以每个点为根的 $\prod {siz_u}$ 即可，这是个经典的换根 DP，设这个值为 $dp_i$。

首先以 $1$ 为根做第一次扫描，算 $siz$，并且 $dp_1=\prod siz_u$。

接下来做二次扫描，根据转移方程：

$$dp_x=dp_{fa}\times \dfrac{(n-siz_x)}{siz_x}$$

其实就是考虑了 $x$ 的子树和父亲的子树。

从上到下做 DFS 即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int MAXN=200010,P=1e9+7;
int n,x,y,eg,hd[MAXN],ver[2*MAXN],nx[2*MAXN],siz[MAXN],f[MAXN];
void add_edge (int x,int y) {
	ver[++eg]=y;
	nx[eg]=hd[x];
	hd[x]=eg;
	return;
}
int qpow (int a,int b) {
	int res=1;
	while (b) {
		if (b&1) {res=(1ll*res*a)%P;}
		a=(1ll*a*a)%P,b>>=1; 
	}
	return res;
}
void dfs1 (int x,int fa) {
	siz[x]=1;
	for (int i=hd[x];i;i=nx[i]) {
		if (ver[i]==fa) {continue;}
		dfs1(ver[i],x);
		siz[x]+=siz[ver[i]];
	}
	f[1]=(1ll*f[1]*siz[x])%P;
	return;
}
void dfs2 (int x,int fa) {
	for (int i=hd[x];i;i=nx[i]) {
		if (ver[i]==fa) {continue;}
		f[ver[i]]=(1ll*f[x]*((1ll*(n-siz[ver[i]])*qpow(siz[ver[i]],P-2))%P))%P; 
		dfs2(ver[i],x);
	}
	return;
}
int main () {
	scanf("%d",&n);
	f[1]=1;
	for (int i=1;i<=n-1;i++) {
		scanf("%d%d",&x,&y);
		add_edge(x,y),add_edge(y,x);
	}
	dfs1(1,0);
	dfs2(1,0);
	int tmp=1;
	for (int i=1;i<=n;i++) {tmp=(1ll*tmp*i)%P;}
	for (int i=1;i<=n;i++) {printf("%d\n",(1ll*tmp*qpow(f[i],P-2))%P);}
	return 0;
}
```

---

### 题解 2：[ABC160F] Distributing Integers 题解

- 作者：August_Light（UID 589916）
- 发布时间：2023-10-28 17:15
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/qzq5eiys

# [ABC160F] Distributing Integers 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc160_f)

## 题意简述

给定一棵 $n$ 个点的无根树，每次操作可以删除一个度数**不超过** $1$ 的结点。对于 $1 \le i \le n$，求 $n$ 次操作将整棵树删空，且 $i$ 是最后一个被删的方案数。答案对 $10^9+7$ 取模。

两种方案不同当且仅当至少一次操作删除的结点不同。

$n \le 2 \times 10^5$。

## 写在前面

这个题和 [NOIP 冲刺计划【2023 / 后期】](https://class.luogu.com.cn/course/yugu23nob)第三场比赛 [T1 虚无悲叹](https://www.luogu.com.cn/problem/T378408) 重了。

## 解法

树上 DP。

对于每个 $i$，钦定 $i$ 为根。

设 $siz_u$ 为 $u$ 的子树大小。

设 $f_u$ 为删去 $u$ 的子树，且 $u$ 为最后一个被删的方案数。

采取归并的思想，有以下状态转移：

```cpp
void dfs1(int u, int fa) {
    siz[u] = 0;
    f[u] = 1;
    for (auto v : G[u]) {
        if (v == fa)
            continue;
        dfs1(v, u);
        siz[u] += siz[v];
        f[u] *= f[v] * C(siz[u], siz[v]);
        // 这里为了看得更清晰，所以没有写取模。
    }
    siz[u]++;
}
```

时间复杂度 $O(n^2)$。

使用换根 DP 优化。设 $ans_u$ 为以 $u$ 为根时的答案。

通过第一遍 DFS，求出根为 $1$ 时的 $f$ 数组。

换根 DP 转移：

$$ans_u = f_u \times \left(\dfrac {ans_{fa}} {f_u \times \binom {n-1} {siz_u}} \times \binom {n-1} {siz_u-1}\right)$$

其含义为：先从 fa 的答案中把 u 的子树（红色）去除，算出以 fa 为根的蓝色树的方案数，再用一样的方法合并到 u 的答案上。

![](https://cdn.luogu.com.cn/upload/image_hosting/vp0mx9sq.png)

化简得：

$$ans_u = ans_{fa} \times \dfrac {siz_u} {n - siz_u}$$

特殊地，$ans_{root} = f_{root}$。

时间复杂度 $O(n)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int MAXN = 2e5 + 5;
const ll MOD = 1e9 + 7;

int n;
vector<int> G[MAXN];

ll fac[MAXN], invfac[MAXN], inv[MAXN];
void init() {
    fac[0] = 1; fac[1] = 1;
    invfac[0] = 1; invfac[1] = 1;
    inv[1] = 1;
    for (int i = 2; i <= n; i++) {
        fac[i] = fac[i-1] * i % MOD;
        inv[i] = (MOD - MOD / i) * inv[MOD % i] % MOD;
        invfac[i] = invfac[i-1] * inv[i] % MOD;
    }
}
ll C(ll n, ll m) {
    return fac[n] * invfac[m] % MOD * invfac[n-m] % MOD;
}

int siz[MAXN];
ll f[MAXN], ans[MAXN];
void dfs1(int u, int fa) {
    f[u] = 1;
    for (auto v : G[u]) {
        if (v == fa)
            continue;
        dfs1(v, u);
        siz[u] += siz[v];
        (f[u] *= f[v] * C(siz[u], siz[v]) % MOD) %= MOD;
    }
    siz[u]++;
}
void dfs2(int u, int fa) {
    if (fa == 0)
        ans[u] = f[u];
    else
        ans[u] = ans[fa] * siz[u] % MOD * inv[n - siz[u]] % MOD;
    for (auto v : G[u]) {
        if (v == fa)
            continue;
        dfs2(v, u);
    }
}

int main() {
    cin >> n;
    init();
    for (int i = 1; i <= n-1; i++) {
        int u, v; cin >> u >> v;
        G[u].push_back(v);
        G[v].push_back(u);
    }
    dfs1(1, 0);
    dfs2(1, 0);
    for (int u = 1; u <= n; u++)
        cout << ans[u] << '\n';
    return 0;
}
```

---

### 题解 3：题解：AT_abc160_f [ABC160F] Distributing Integers

- 作者：hyxgg（UID 1046894）
- 发布时间：2024-09-26 21:27
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/z3qod3av

[题目](https://www.luogu.com.cn/problem/AT_abc160_f)
## 思路
### 主体思路

先用树上 DP 求出从 $1$ 开始的答案，再转移到其他点上。

### DP 部分

#### 状态
设 $dp_i$ 表示以 $i$ 为根的子树中的方案数，$gs_i$ 表示子树中的点数。

#### 转移
设当前遍历到的根为 $i$，子节点为 $j$，之前遍历过的子树中的节点总数为 $qd$，则有
$$dp_i=dp_i\times C_{qd+gs_j}^{gs_j} \times dp_j$$

即子树内的部分乘上不同子树之间的顺序关系。
### 换根部分

设 $ans_i$ 为从 $i$ 开始的答案。

设 $j$ 为 $i$ 的子节点，已知 $ans_i$，需求 $ans_j$。

很显然 $ans_j$ 就是 $dp_j$ 乘**其他部分**的方案数再乘他们之间的顺序关系。

#### 其他部分

**其他部分**也就是，以 $i$ 为根，除了以 $j$ 为根的子树之外的点。

那 $ans_i$ 排除以 $j$ 为根的子树的影响后的值就是**其他部分**的方案数。

也就是 $\frac{ans_i}{dp_j\times C_{n-1}^{gs_j}}$。

#### 带入前面
得：
$$ans_j=dp_j\times \frac{ans_i}{dp_j\times C_{n-1}^{gs_j}} \times C_{n-1}^{gs_j-1}$$

## 代码
注意取模，别像我第一次做时一样犯傻。

有问题评论区见。

上代码：
```
#include<iostream>
#include<cstdio>
#include<algorithm>
#define ll long long
using namespace std;
const ll mod=1e9+7;
struct edge{
	ll q,z,xg;
}ed[400005];
ll n,dd[200005],db=1,dp[200005],js[200005],jc[200005],gs[200005],ans[200005];
void fjq(ll q,ll z){
	ed[db].q=q,ed[db].z=z,ed[db].xg=dd[q],dd[q]=db++;
}
ll ny(ll x){
	ll dc=x,m=mod-2,s=1;
	while(m){
		if(m&1)s*=dc,s%=mod;
		dc=dc*dc%mod;
		m>>=1;
	}
	return s;
}
ll C(ll a,ll b){
	return jc[a]*ny(jc[a-b])%mod*ny(jc[b])%mod;
}
void dfs(ll root,ll fa){
	dp[root]=1;
	for(ll i=dd[root];i;i=ed[i].xg){
		ll to=ed[i].z;
		if(to==fa)continue;
		js[root]++;
		dfs(to,root);
		dp[root]*=dp[to]*C(gs[root]+gs[to],gs[to])%mod;
		dp[root]%=mod;
		gs[root]+=gs[to];
	}
	gs[root]++;
}
void dfs2(ll root,ll fa){
	if(root!=1){
		ans[root]=dp[root]*ans[fa]%mod*ny(dp[root])%mod*ny(C(n-1,gs[root]))%mod*C(n-1,gs[root]-1)%mod;
	}
	for(ll i=dd[root];i;i=ed[i].xg){
		ll to=ed[i].z;
		if(to==fa)continue;
		dfs2(to,root);
	}
}
int main(){
	scanf("%lld",&n);
	jc[0]=1;
	for(ll i=1;i<=n;i++){
		jc[i]=jc[i-1]*i;
		jc[i]%=mod;
	}
	ll aa,bb;
	for(ll i=1;i<n;i++){
		scanf("%lld%lld",&aa,&bb);
		fjq(aa,bb),fjq(bb,aa);
	}
	dfs(1,0);
	ans[1]=dp[1];
	dfs2(1,0);
	for(ll i=1;i<=n;i++){
		printf("%lld\n",ans[i]);
	}
	return 0;
} 
```

---

### 题解 4：题解：AT_abc160_f [ABC160F] Distributing Integers

- 作者：ykzzldz（UID 678070）
- 发布时间：2025-01-26 22:31
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/x1sp4r1f

先考虑以一个固定的点为根时的答案，这里先给出结论，答案为 $\frac{n!}{\prod size_i}$，其中 $size_i$ 表示 $i$ 结点子树的大小。感性理解一下这个结论，在每个子树中，根结点一定要先填数，于是在这棵子树中合法的方案占方案数的 $\frac{1}{size_i}$，合法方案数占总方案数 $n!$ 的  $\frac{1}{\prod size_i}$。

问题转化为求出每个点为根时的 $\prod size_i$，这里我们可以使用换根 dp 求解。

令 $f_i$ 表示 $i$ 子树内所有结点的 $size$ 之积，即：$f_i=\prod_{j\in tree_i} size_j$。

第一次 dfs 求出以 $1$ 结点为根时，每个结点的 $f_i$。

第二次 dfs，有转移方程 $f_i=f_{fa}\times\frac{n-size_i}{size_i}$。根从 $fa$ 变为 $i$，只有 $size_{fa}$ 和 $size_i$ 会改变，从上往下 dp 即可。下面给出代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10,mod=1e9+7;
int poww(int a,int b){
	int ans=1;
	while(b){
		if(b%2)ans=ans*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return ans;
}
int n,x=1,f[N],siz[N];
vector<int>a[N];
void dfs1(int u,int fa){
	siz[u]=1;
	for(int v:a[u]){
		if(v==fa)continue;
		dfs1(v,u);
		siz[u]+=siz[v];
	}
	f[1]=(f[1]*siz[u])%mod;
}
void dfs2(int u,int fa){
	for(int v:a[u]){
		if(v==fa)continue;
		f[v]=f[u]*(n-siz[v])%mod*poww(siz[v],mod-2)%mod;
		dfs2(v,u);
	}
}
signed main(){
	cin>>n;
	for(int i=2;i<=n;i++){
		x=(x*i)%mod;
		int u,v;
		cin>>u>>v;
		a[u].push_back(v);
		a[v].push_back(u);
	}
	f[1]=1;
	dfs1(1,0);
	dfs2(1,0);
	for(int i=1;i<=n;i++){
		cout<<x*poww(f[i],mod-2)%mod<<'\n';
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc160_f [ABC160F] Distributing Integers

- 作者：KMYC（UID 1428495）
- 发布时间：2024-08-20 15:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/dsqdr1ih

## 计算方法

其实这题不需要用很复杂的组合数学。

比如说这样的一棵树：

![](https://cdn.luogu.com.cn/upload/image_hosting/ueluieul.png)

以 $1$ 为根的方案数就是：$\frac{5!}{5\times1\times3\times1\times1}$。

设 $X$= 点的数量的阶乘 },$f(i)$= 以各个点为根的子树大小。

这个公式就是 $\frac{X}{\prod_{i=1}^{n} f(i)}$

公式看起来抽象，实际很好理解：还是以那个图为例 一开始所有方案数都是可行的，然后从根开始选所以要除以节点数，接着再计算以 $\text{2}$，$\text{3}$ 为根的子树的方案。

得到这个公式之后就很好做了，求一个乘法逆元，然后换根正常做就行了。

换根的思路都写在注释里了。

## AC 代码：

```c++
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=1e9+7; 
const int N=200010;
int n,sz[N],prod[N];
/*
sz:子树大小
prod：答案
*/
int inv[N];
vector<int> g[N];
void up(int u,int fa){
	sz[u]=1,prod[u]=1;
	for(auto v:g[u]){
		if(v!=fa){
			up(v,u);
			prod[u]*=prod[v];
			sz[u]+=sz[v];
			prod[u]%=mod;
		}
	}
	prod[u]*=inv[sz[u]];
	prod[u]%=mod;
}
void down(int u,int fa){
	for(auto v:g[u]){
		if(v!=fa){
			prod[v]=prod[u];
			prod[v]*=sz[v];
			prod[v]%=mod;
			prod[v]*=inv[n-sz[v]];
			prod[v]%=mod;
			down(v,u);
		}
	}
}
signed main(){
	cin>>n;
	inv[1]=1;
	for(int i=2;i<=n;i++) inv[i]=-(mod/i)*inv[mod%i]%mod;//求逆元
	for(int i=1;i<=n-1;i++){
		int a,b; cin>>a>>b;
		g[a].push_back(b);
		g[b].push_back(a);
  //正常存图
	}
	up(1,0);//计算以每个点为根时的子树大小
	for(int i=1;i<=n;i++) prod[1]*=i,prod[1]%=mod;//计算阶乘
	down(1,0);//计算答案
	for(int i=1;i<=n;i++) cout<<(prod[i]+mod)%mod<<"\n";
	return 0;
}
```

---

### 题解 6：题解 AT4826 [ABC160F] Distributing Integers】

- 作者：Guess00（UID 38455）
- 发布时间：2020-04-05 17:02
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/55h0yksl

本题做法:换根DP

前置知识:逆元

不妨设$k$号点为这颗树的根。

令$size_v$为$v$号点的孩子个数，$dp_v$为以$v$为根的子树的填写方案数。

我们可以~~从官方题解~~发现$dp_v=(size_v-1)!\prod\limits_{u\in son_v}\dfrac{dp_u}{size_u!}$。

设$x_v=\prod\limits_{u\in son_v}\dfrac{dp_u}{size_u!}$，于是$dp_v=(size_v-1)!x_v$

于是可以发现$x_v=\prod\limits_{u\in son_v}\dfrac{dp_u}{size_u!}=\prod\limits_{u\in son_v}\dfrac{(size_u-1)!x_u}{size_u!}=\prod\limits_{u\in son_v}\dfrac{x_u}{size_u}=\dfrac{1}{\prod\limits_{u\in tree_v} size_u}$

于是$dp_k=(size_k-1)!x_k=\dfrac{(n-1)!}{\prod\limits_{u\in [1,n]\&\&u!=k}size_u}=\dfrac{n!}{\prod\limits_{u\in [1,n]}size_u}$

由于本题$n!$是固定的，那么只需求出$\prod\limits_{u\in [1,n]}size_u$。

令$f_v=\prod\limits_{u\in tree_v}size_u$。

于是就可以用换根DP求出$f$。

第一次扫描求出以$1$为根的$size$和$f_1$(所有$size$的积)。

第二次扫描换根求$f$。($f_v=\dfrac{f_{fa_v}\times(n-size_v)}{size_v}$)

最后按顺序输出$\dfrac{n!}{f_k}$即可。

$\mathbb{CODE:}$

```cpp
#include <bits/stdc++.h>
#define int long long
#define MAXN 200005
#define mod 1000000007
using std::vector;
int n,i,x,f[MAXN],size[MAXN];
vector<int> G[MAXN];
bool vis[MAXN];
inline void read(int &x)  //快读 
{
	short negative=1;
    x=0;
    char c=getchar();
    while(c<'0' || c>'9')
    {
    	if(c=='-')
			negative=-1;
		c=getchar();
	}
    while(c>='0' && c<='9')
        x=(x<<3)+(x<<1)+(c^48),c=getchar();
    x*=negative;
}
inline void print(int x)   //快输 
{
    if (x<0)
        putchar('-'),x=-x;
    if (x>9)
        print(x/10);
    putchar(x%10+'0');
}
inline int ksm(int a,int n,int p)  //快速幂(求逆元用的) 
{
	int Ret(1);
	while (n)
	{
		if (n&1)
			(Ret*=a)%=p;
		(a*=a)%=p,n>>=1;
	}
	return Ret;
}
inline void dfs(int u)
{
	vis[u]=true,size[u]=1;
	for (int i=0;i<G[u].size();i++)
	{
		int v=G[u][i];
		if (vis[v])
			continue;
		dfs(v);
		size[u]+=size[v];   //求size 
	} 
	(f[1]*=size[u])%=mod;   //求f1 
}
inline void dfs2(int u)
{
	vis[u]=true;
	for (int i=0;i<G[u].size();i++)
	{
		int v=G[u][i];
		if (vis[v])
			continue;
		f[v]=f[u]*((n-size[v])*ksm(size[v],mod-2,mod)%mod)%mod;  //计算f 
		dfs2(v);
	}
}
signed main(void)
{
	read(n);
	for (i=1;i<n;i++)
	{
		int u,v;
		read(u),read(v);
		G[u].push_back(v);
		G[v].push_back(u);
	}
	f[1]=1;
	dfs(1);
	memset(vis,false,sizeof(vis));
	dfs2(1);
	for (i=x=1;i<=n;i++)  //n!
		(x*=i)%=mod;
	for (i=1;i<=n;i++)
		print((x*ksm(f[i],mod-2,mod))%mod),putchar('\n');
	return 0;
}
```

---

### 题解 7：题解 AT4826 【[ABC160F] Distributing Integers】

- 作者：feecle6418（UID 42156）
- 发布时间：2020-03-29 12:28
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tkupt61x

大概是套路换根 dp 题？可我还是做的那么慢。

首先求出在每个点的子树内的方案数。合并两棵子树相当于合并两个有序序列，根据插板法，有 

$$\large f_x\times f_y\times \mathrm{C}_{size_x+size_y-1}^{size_x-1}$$

种方法，`size` 为当前子树大小。

换根的时候，先去掉 $y$ 这个儿子的贡献（乘以上面那一坨的逆元），然后把 $x$ 当作一颗大小为 $n-size_y$ 的子树，用上面的式子算即可。

代码如下：

```cpp
#include<iostream>
#include<cstdio>
#include<queue>
#include<vector>
#include<algorithm>
#include<cstring>
using namespace std;
typedef long long ll;
const int mod=1000000007;
int n,jc[200005]={1},ny[200005]={1};
vector<int> g[200005];
ll f[200005],f2[100005],size[200005];
int Power(int x,long long y,int mod) {
	int ret=1;
	while(y) {
		if(y&1)ret=1ll*ret*x%mod;
		x=1ll*x*x%mod,y>>=1;
	}
	return ret;
}
int C(int x,int y){
	return 1ll*jc[x]*ny[y]%mod*ny[x-y]%mod;
}
void DFS(int x,int fa) {
	f[x]=size[x]=1;
	for(int y:g[x]) {
		if(y==fa)continue;
		DFS(y,x);
		f[x]=1ll*f[x]*f[y]%mod*C(size[x]+size[y]-1,size[x]-1)%mod;
		size[x]+=size[y];
	}
}
void HuanGen(int x,int fa){
	for(int y:g[x]){
		if(y==fa)continue;
		int tmp=1ll*f2[x]*Power(C(n-1,n-size[y]-1),mod-2,mod)%mod*Power(f[y],mod-2,mod)%mod;
		f2[y]=1ll*f[y]*tmp%mod*C(n-1,size[y]-1)%mod;
		HuanGen(y,x);
	}
}
int main() {
	cin>>n;
	for(int i=1; i<n; i++) {
		int x,y;
		cin>>x>>y;
		g[x].push_back(y),g[y].push_back(x);
	}
	for(int i=1; i<=n; i++)jc[i]=1ll*jc[i-1]*i%mod;
	ny[n]=Power(jc[n],mod-2,mod);
	for(int i=n-1; i>=1; i--)ny[i]=1ll*(i+1)*ny[i+1]%mod;
	memset(size,0,sizeof(size));
	DFS(1,0);
	f2[1]=f[1];
	HuanGen(1,0);
	for(int i=1;i<=n;i++)cout<<f2[i]<<endl;
	return 0;
}
```

---

### 题解 8：ABC160F 题解

- 作者：cppcppcpp3（UID 722253）
- 发布时间：2023-05-12 18:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9xrckb3i

[题目传送门](https://www.luogu.com.cn/problem/AT_abc160_f)。

## Solution

要求对于每个点，求出以之为根时的方案数，$n \le 2\times 10^5$，考虑换根 $\operatorname{dp}$。

若以点 $rt$ 为根，则操作要求变为每个点填数前其父亲必须已经填写，即在每个子树中，子树的根节点是最先填的。记 $sz_i$ 为以 $i$ 为根子树的大小，$ans=\prod\limits_{i=1}^{n}sz_i$，则此时的答案为 $\frac{n!}{ans}$（子树根先填的方案占子树总方案树的 $\frac{1}{sz_i}$，整棵树共 $n!$ 种填写方案）。

所以我们先用一次 $\operatorname{dfs}$ 得到以 $1$ 为根节点的 $ans_1$。现在考虑 $ans_u$ 到 $ans_v$ 的转移：画图不难发现，子树大小数量变化的点只有 $u$ 和 $v$，$sz_v$ 变为 $n$，$sz_u$（原来为 $n$） 变为 $n-sz_v$（原来的 $sz_v$）。所以推出 $ans_v=ans_u \times \frac{n-sz_v}{sz_v}$（原来的 $sz_v$）。那么第二次 $\operatorname{dfs}$ 后就得到了所有的 $ans_i$。

逆元用快速幂即可。

```cpp
#include<bits/stdc++.h>
#define int long long
#define il inline
using namespace std;
const int N=2e5+5;
const int P=1e9+7;

il int wrd(){
	int x=0,f=1; char c=getchar();
	while(!isdigit(c)){if(c=='-')f=-1;c=getchar();}
	while(isdigit(c)){x=x*10+c-48;c=getchar();}
	return x*f;
}

il int qpow(int a,int b){
	int ans=1;
	while(b){
		if(b&1) (ans*=a)%=P;
		(a*=a)%=P,b>>=1; 
	}
	return ans;
}

int n,b=1,cnt,head[N],ans[N],son[N];

struct edge{
	int to,nxt;
}e[N<<1];

il void add(int u,int v){
	e[++cnt]=edge{v,head[u]},head[u]=cnt;
}

void dfs(int u,int fa){
	son[u]=1;
	for(int i=head[u];i;i=e[i].nxt){
		int v=e[i].to;
		if(v^fa) dfs(v,u),(son[u]+=son[v])%=P;
	}
	(ans[1]*=son[u])%=P;
}

void solve(int u,int fa){
	if(u^1) ans[u]=ans[fa]*(n-son[u])%P*qpow(son[u],P-2)%P;
	for(int i=head[u];i;i=e[i].nxt){
		int v=e[i].to;
		if(v^fa) solve(v,u);
	}
}

main(){
	n=wrd(),ans[1]=1; for(int i=2;i<=n;++i) (b*=i)%=P;
	for(int i=1;i<n;++i){
		int u=wrd(),v=wrd();
		add(u,v),add(v,u);
	}
	dfs(1,0),solve(1,0);
	for(int i=1;i<=n;++i) printf("%lld\n",b*qpow(ans[i],P-2)%P);
	return 0;
} 
```

---

### 题解 9：题解：AT_abc160_f [ABC160F] Distributing Integers

- 作者：Wyh_dailyAC（UID 1666970）
- 发布时间：2026-07-23 16:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qjl6hqoe

## 前言

做 DP 专题遇到了这题，遂来写一下题解。

思路与方程可以在一刻钟内推出。

个人感觉代码不是特别好写。

## 题意

> 有一棵包含 $N$ 个顶点的树，顶点编号为 $1$ 到 $N$。这棵树的第 $i$ 条边连接了顶点 $a_i$ 和顶点 $b_i$。
>
> 对于 $k=1,\ldots,N$，请解决以下问题：
>
> - 按照如下步骤，在树的每个顶点上写一个整数。
>   - 首先，在顶点 $k$ 上写 $1$。
>   - 然后依次将 $2,\ldots,N$ 写到顶点上。每次选择要写入的顶点时，需满足以下条件：
>       - 该顶点尚未被写入整数，且与已写入整数的顶点相邻。如果有多个满足条件的顶点，则从中随机选择一个。
> - 求所有可能的整数写法的数量，并对 $10^9+7$ 取模。
>
> $2 \leq N \leq 2 \times 10^5$，$1 \leq a_i, b_i \leq N$。

## Sol

换根 DP。

先考虑以 $1$ 为根时的转移。

设以 $1$ 为根时，以 $u$ 为根的子树内的答案值为 $f_u$，以 $u$ 为根的子树大小为 $size_u$，$u$ 的儿子集合为 $son_u$，$u$ 的儿子数量为 $d_u$。

树形 DP 转移一般从儿子子树转移到当前子树，于是考虑这个过程怎么刻画。

发现其实就是每次随机一个儿子子树走，求方案数而已，而进到儿子子树里的方案数难以刻画。

儿子子树的方案数难以刻画，不妨假设儿子子树内方案确定。这时候就可以不管儿子子树了。

儿子子树的相对操作次序确定了，子树就可以看作一个操作队列，每次即从任意一个队首取出一个元素进行标号。

选择队首的顺序序列，可以看作儿子子树的虚构的编号组成的序列，而操作只是对这些序列的每个位置对应一个子树编号而已。设若儿子子树编号分别为 $v_1,v_2,\cdots,v_d$，那么选择队首的顺序序列，其实就是一个由 $size_{v_i}$ 个 $v_i$ 组成（$1\le i\le d$）的多重集，而在“假设儿子子树内方案确定”这个大前提下的操作方案数，其实就是这个**多重集的排列数**罢了。

刚刚提到大前提是“假设儿子子树内方案确定”，那如果不确定呢？此时可以将各个儿子子树内的答案值乘入，就得到了正确的父亲子树内的答案值。

用形式化的公式，就是：

$$
f_u=\binom{\sum_{v\in son_u}size_v}{size_{v_1},size_{v_2},\cdots,size_{v_{d_u}}}\prod_{v\in son_u}f_v
$$

设 $ans_u$ 表示以 $u$ 为根时的答案（有 $ans_1=f_1$）。

由这个公式，也可以得到根由父亲 $u$ 转移到儿子 $v$ 时的公式：

$$
ans_v=\frac{ans_u\times size_v}{n-size_v}
$$

---

:::success[Code]{open}

```cpp line-numbers
#include <bits/stdc++.h>
#define sfr return cerr << "safe\n", 0;
#define sf_void return cerr << "safe\n", void();
using namespace std;
using ll = long long;
using i128 = __int128;
using pr = pair<int, int>;
using prt = tuple<int, int>;
using tpt = tuple<int, int, int>;
const int N = 2e5 + 10, mod = 1e9 + 7;

auto fpw(ll x, int k) {
    ll ret = 1;
    while (k) {
        if (k & 1) (ret *= x) %= mod;
        k >>= 1;
        (x *= x) %= mod;
    }
    return ret;
}

ll fac[N], inv[N];

auto init() {
    fac[0] = 1;
    for (int i = 1; i < N; ++i) {
        fac[i] = fac[i - 1] * i % mod;
    }
    inv[N - 1] = fpw(fac[N - 1], mod - 2);
    for (int i = N - 1; i >= 1; --i) {
        inv[i - 1] = inv[i] * i % mod;
    }
}

auto C(int n, int m) { return fac[n] * inv[m] % mod * inv[n - m] % mod; }

int n, siz[N];
ll ans[N], f[N], invf[N];
vector<int> E[N];

auto dfs1(int u, int fa) -> void {
    siz[u] = 1;
    ll tmp1 = 1, tmp2 = 1;
    for (auto &v : E[u]) {
        if (v == fa) continue;
        dfs1(v, u);
        siz[u] += siz[v];
        (tmp1 *= f[v]) %= mod;
        (tmp2 *= fac[siz[v]]) %= mod;
    }
    f[u] = tmp1 * fac[siz[u] - 1] % mod * fpw(tmp2, mod - 2) % mod;
    invf[u] = fpw(f[u], mod - 2);
}

auto dfs2(int u, int fa) -> void {
    for (auto &v : E[u]) {
        if (v == fa) continue;
        // auto tmp = ans[u] * fac[siz[v]] % mod * invf[v] % mod * fac[n - siz[v] - 1] % mod * inv[n - 1] % mod;
        // ans[v] = f[v] * inv[siz[v] - 1] % mod * inv[n - siz[v]] % mod * fac[n - 1] % mod * tmp % mod;
        ans[v] = ans[u] * siz[v] % mod * fpw(n - siz[v], mod - 2) % mod;
        dfs2(v, u);
    }
}

auto main() -> signed {
    ios::sync_with_stdio(false);
    cin.tie(nullptr), cout.tie(nullptr);
    init();
    cin >> n;
    for (int i = 1, u, v; i < n; ++i) {
        cin >> u >> v, E[u].emplace_back(v), E[v].emplace_back(u);
    }
    dfs1(1, 0), ans[1] = f[1], dfs2(1, 0);
    for (int i = 1; i <= n; ++i) {
        cout << ans[i] << "\n";
    }
    // cerr << fac[n] << "\n";
}
```

:::

---

### 题解 10：题解：【1】AT_abc160_f [ABC160F] Distributing Integers【dp】

- 作者：elonzhang（UID 791903）
- 发布时间：2026-06-12 14:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gvtz7qdp

# [AT_abc160_f [ABC160F] Distributing Integers](https://sm_{u}tcoder.jp/contests/sm_{u}sm_{v}c160/tsm_{u}sks/sm_{u}sm_{v}c160_f)

## 题面

求以每个点为根可以有多少种方案，使得对于每个点其父节点编号小于子节点

## 思路

换根都写题面上了，所以我们考虑如何以一点为根 dp。

容易想到，这是个很经典的 dp。也就是设 $dp_{u}$ 表示 $u$ 的子树内的方案数。考虑如何合并，假设现在有 $sm_{u}$ 个点，然后又一个儿子有 $sm_{v}$，那么就相当于将 $sm_{v}$ 个不区分小球放入 $sm_{u}$ 个可区分盒子里，然后这不可区分球再有 $dp_{v}$ 个排序方案。所以最终转移就是：

$$
dp_u(^{sm_{u}+sm_{v}-1}_{\ \ \ \ \  sm_{u}-1})dp_v \to dp_u
$$

换根就是模板的换根，也就是将父亲中关于自己子树的贡献剔除，如将 $sm_{u}$ 减少和 $dp_{u}$ 处以对应贡献，然后把父亲当做儿子去转移即可。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
// typedef long long ll;
#define int long long
typedef long double ld;
#define freop(s) freopen(s".in","r",stdin);freopen(s".out","w",stdout);
#define endl '\n'
#define inf 0x7f7f7f7f
#define lb(x) ((x)&-(x))
#define pii pair<int,int>
#define fir first
#define sec second
#define mkp(a,b) make_pair(a,b)
const int N=2e5+10,mod=1e9+7;
int n,sm[N],fac[N]={1},inv[N],dp[N];
vector<int> g[N];

inline int C(int n,int m){return fac[n]*inv[m]%mod*inv[n-m]%mod;}
inline int ksm(int a,int b=mod-2){
    int c=1;
    while(b){
        if(b&1) c=c*a%mod;
        b>>=1,a=a*a%mod;
    }
    return c;
}
void dfs1(int u,int fa){
    dp[u]=sm[u]=1;
    for(int v:g[u]) if(v^fa)
        dfs1(v,u),
        dp[u]=dp[u]*C(sm[u]+sm[v]-1,sm[u]-1)%mod*dp[v]%mod,
        sm[u]+=sm[v];
    
}
void dfs2(int u,int fa){
    int tsm=sm[fa]-sm[u],tdp=dp[fa]*ksm(dp[u])%mod*ksm(C(tsm+sm[u]-1,tsm-1))%mod;
    // cerr << u << ':' << dp[u] << ' ' << sm[u] << "  " << fa << ':' << tdp << ' ' << tsm << endl;
    dp[u]=dp[u]*C(sm[u]+tsm-1,sm[u]-1)%mod*tdp%mod,sm[u]=sm[fa];
    for(int v:g[u]) if(v^fa) dfs2(v,u);
}

signed main(){
    cin.tie(0)->ios::sync_with_stdio(false);
    cout.tie(0);
    for(int i = 1;i<N;++i) fac[i]=fac[i-1]*i%mod;
    inv[N-1]=758835755;
    for(int i = N-2;~i;--i) inv[i]=inv[i+1]*(i+1)%mod;
    // freop();
//↑以上为初始化↑
//------------------------------
    cin >> n;
    for(int i = 1,u,v;i<n;++i)
        cin >> u >> v,
        g[u].push_back(v),
        g[v].push_back(u);
    dfs1(1,0);
    for(int u:g[1]) dfs2(u,1);
    for(int i = 1;i<=n;++i)
        cout << dp[i] << endl;
    return 0;
}
```

---

### 题解 11：题解：AT_abc160_f [ABC160F] Distributing Integers

- 作者：CommandSR（UID 844860）
- 发布时间：2026-02-24 12:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4dfnyn00

## Solution

考虑树形 dp，设 $f_i$ 为把 $i$ 子树遍历完的方案数。那么 $u$ 子树内 $siz_u-1$ 个点需要排遍历顺序，相当于有 $siz_u-1$ 个位置，每一个位置都填某一个儿子 $v$ 子树内的点，有转移：

$$f_{u}=\frac{(siz_u-1)!}{\prod (siz_v)!}\prod f_v$$

因为要求每个每个点为根的答案，考虑换根 dp。根从 $u$ 换成 $v$ 的时候，先在 $u$ 子树内减去 $v$ 子树的贡献，再在 $v$ 上加上 $v$ 外面子树的贡献。

## Code

```cpp
// Code By CommandSR (uid 844860)
const int N = 2e5 + 5, mod = 1e9 + 7;
int n, f[N], fac[N], invf[N], siz[N];
int qpow(int x, int k) {
	int res = 1;
	while (k) {
		if (k & 1) res = res * x % mod;
		x = x * x % mod, k >>= 1;
	} return res;
}
void shushu(int n) {
	fac[0] = 1; F(i, 1, n) fac[i] = fac[i-1] * i % mod;
	invf[n] = qpow(fac[n], mod-2);
	D(i, n-1, 0) invf[i] = invf[i+1] * (i+1) % mod;
}
vector<int> g[N];
void dfs(int u, int p) {
	f[u] = 1, siz[u] = 1;
	for (int v : g[u]) {
		if (v == p) continue;
		dfs(v, u), siz[u] += siz[v];
	}
	int sum = siz[u] - 1;
	f[u] = fac[sum];
	for (int v : g[u]) {
		if (v == p) continue;
		(f[u] *= f[v] * invf[siz[v]] % mod) %= mod;
	}
}
int ans[N];
void dfs2(int u, int p) {
	ans[u] = f[u];
	for (int v : g[u]) {
		if (v == p) continue;
		int fu = f[u], fv = f[v], su = siz[u], sv = siz[v];
		(f[u] *= invf[siz[u]-1]) %= mod;
		(f[u] *= fac[siz[v]]) %= mod;
		(f[u] *= qpow(f[v], mod-2)) %= mod;
		(f[v] *= invf[siz[v]-1]) %= mod;
		siz[u] -= siz[v];
		siz[v] += n - siz[v];
		(f[u] *= fac[siz[u]-1]) %= mod;
		(f[v] *= fac[siz[v]-1]) %= mod;
		(f[v] *= f[u]) %= mod;
		(f[v] *= invf[siz[u]]) %= mod;
		dfs2(v, u);
		f[u] = fu, f[v] = fv, siz[u] = su, siz[v] = sv;
	}
}
void sol() {
	cin >> n; shushu(n);
	F(i, 1, n-1) {
		int u, v; cin >> u >> v;
		g[u].pb(v), g[v].pb(u);
	}
	dfs(1, 0);
	dfs2(1, 0);
	F(i, 1, n) {
		cout << ans[i] << '\n';
	}
}
```

---

### 题解 12：题解：AT_abc160_f [ABC160F] Distributing Integers

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-02-24 12:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4rv9nkzl

换根 dp。

先将根固定为 $1$，求出以 $1$ 为根时的答案。此时每棵子树都相当于一个子问题。

设 $f_i$ 为将以 $i$ 为根的子树按题目的步骤填成一棵合法的树的方案数，$sz_i$ 为以 $i$ 为根的子树大小。每次将一个儿子 $j$ 合并到 $i$ 上。

注意到这个赋值的过程相当于确定一个遍历各个结点的顺序，因此合并的时候，$i$ 的遍历顺序固定是第 $1$ 位，然后子树 $i$ 和子树 $j$ 都已经确定好了一个遍历顺序，因此我们要做的就是合并两个遍历顺序，也就是对这两个序列做一个归并，把子树 $j$ 的序列按顺序插入 $i$ 中。因此有转移：
$$
f_i \leftarrow f_i \times f_j \times \binom{sz_i + sz_j - 1}{sz_i - 1}\\
sz_i \leftarrow sz_i + sz_j
$$
注意初值。

然后求以每个结点 $i$ 为根时的答案 $g_i$。

仍然以 $1$ 为根跑一遍 DFS，对于 $i$，枚举儿子 $j$，用 $i$ 更新 $j$。先把 $j$ 对 $i$ 的贡献扣掉，然后再把 $i$ 当儿子 $j$ 当父亲更新 $j$。
$$
g_j = f_j \times \frac{g_i}{f_j \times \binom{n-1}{n-sz_j-1}} \times \binom{n - 1}{sz_j - 1}
$$
时间复杂度 $O(n \log M)$，其中 $M$ 为模数。因为要求逆元。
:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
#define void inline void
using namespace std;
const int maxn = 4e+5 + 5, mod = 1e+9 + 7;
int N = 4e5, n;
int fac[maxn], inv[maxn], f[maxn], sz[maxn], g[maxn];
vector<int> v[maxn];
inline int qpow(int x, int y) {
    int res = 1;
    while (y) {
        if (y & 1) res = res * x % mod;
        x = x * x % mod;
        y >>= 1;
    }
    return res;
}
inline int C(int n, int m) {
    return fac[n] * inv[n - m] % mod * inv[m] % mod;
}
void dfs(int p, int fa) {
    f[p] = 1;
    sz[p] = 1;
    for (int i : v[p]) {
        if (i != fa) {
            dfs(i, p);
            f[p] = f[p] * f[i] % mod * C(sz[p] + sz[i] - 1, sz[p] - 1) % mod;
            sz[p] += sz[i];
        }
    }
}
void dfs2(int p, int fa) {
    for (int i : v[p]) {
        if (i != fa) {
            int szp = n - sz[i];
            int gx = g[p] * qpow(f[i] * C(szp + sz[i] - 1, szp - 1) % mod, mod - 2) % mod;
            int szs = n - sz[i];
            g[i] = f[i] * gx % mod * C(sz[i] + szs - 1, sz[i] - 1) % mod;
            dfs2(i, p);
        }
    }
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    fac[0] = 1;
    for (int i = 1; i <= N; i++) fac[i] = fac[i - 1] * i % mod;
    inv[N] = qpow(fac[N], mod - 2);
    for (int i = N; i; i--) inv[i - 1] = inv[i] * i % mod;
    cin >> n;
    for (int i = 1; i < n; i++) {
        int x, y;
        cin >> x >> y;
        v[x].push_back(y), v[y].push_back(x);
    }
    dfs(1, 0);
    g[1] = f[1];
    dfs2(1, 0);
    for (int i = 1; i <= n; i++) cout << g[i] << '\n';
    return 0;
}
```

:::

---

### 题解 13：题解：AT_abc160_f [ABC160F] Distributing Integers

- 作者：ZHR100102（UID 947153）
- 发布时间：2025-11-09 09:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5pdwjrep

[Blog](https://www.cnblogs.com/zhr0102/p/19203765)

一个经典结论 + 换根 DP 的题。

结论 $1$：对于任意一颗**内向 / 外向树**，其**拓扑序个数**都是 $\dfrac{n!}{\prod_{i = 1}^{n}size_i}$。

> **结论 $\bm 1$ 证明：**
> 
> 这里以内向树为例（外向树也是同理），考虑**计数转概率**，设拓扑序合法的概率为 $P$，则拓扑序总方案数为 $P\times n!$。
> 
> 对每个节点的限制分别考虑，对于一个节点 $u$，其限制就是**子树内的所有节点的拓扑序都在 $\bm u$ 的拓扑序前**。因此这一条限制的合法概率为 $\dfrac{(size_u - 1)!}{size_u!} = \dfrac{1}{size_u}$。
> 
> 显然**每一条限制是互相独立的**，于是将他们相乘即可得到概率 $P = \dfrac{1}{\prod_{i = 1}^{n}size_i}$。因此总方案数为 $\dfrac{n!}{\prod_{i = 1}^{n}size_i}$。

这启示我们可以从子树大小的角度求解问题。剩下的就很显然了，我们先做一遍普通树形 DP 求解以 $1$ 为根的结果，然后注意到根节点从 $u$ 移动到 $v$，**子树大小受到影响的只有 $\bm{u, v}$ 两个点**，于是考虑**换根 DP**，转移的时候将他们的贡献去掉，重新算一遍即可。

使用**线性预处理逆元**，即可做到时间复杂度 $O(n)$。

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc(x) (tr[x].ls)
#define rc(x) (tr[x].rs)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
using pi = pair<int, int>;
const int N = 200005;
const ll mod = 1e9 + 7;
vector<int> g[N];
int n;
ll inv[N], prod = 1, sz[N], dp[N];
void init()
{
    inv[1] = 1;
    for(int i = 2; i < N; i++)
        inv[i] = (mod - mod / i) * inv[mod % i] % mod;
}
void dfs1(int u, int fa)
{
    sz[u] = 1;
    for(auto v : g[u])
    {
        if(v == fa) continue;
        dfs1(v, u);
        sz[u] += sz[v];
    }
    prod = (prod * inv[sz[u]]) % mod;
}
void dfs2(int u, int fa)
{
    for(auto v : g[u])
    {
        if(v == fa) continue;
        dp[v] = (dp[u] * sz[v] % mod * inv[n - sz[v]]) % mod;
        dfs2(v, u);
    }
}
int main()
{
    //freopen("sample.in", "r", stdin);
    //freopen("sample.out", "w", stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    init();
    cin >> n;
    for(int i = 1; i <= n; i++) prod = (prod * i) % mod;
    for(int i = 1; i < n; i++)
    {
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
    }    
    dfs1(1, 0);
    dp[1] = prod;
    dfs2(1, 0);
    for(int i = 1; i <= n; i++) cout << dp[i] << "\n";
    return 0;
}
```

---

### 题解 14：题解：AT_abc160_f [ABC160F] Distributing Integers

- 作者：smok1ng（UID 663199）
- 发布时间：2024-08-24 00:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/329hua9m

组合计数加换根 DP 的简单题，但细节比较多。

注意到这是树上问题，我们可以将

> 选择一个仍未写有数字且与已写有数字的点相邻的点,如果有多个这样的点,随机选择一个。

转化为：一个点被写有数字，当且仅当这个数的父节点被写了数字。

先不考虑换根，随便钦定一个点为全局根节点，推出整体的方案数。假设不必须满足上面的条件，则方案数很显然是 $n!$，若假如上面的条件，则是在原来选择的基础上添加限制。通俗一点的将，若以节点 $x$ 为根的子树节点个数为 $size_x$，则 $size_x$ 想要被写上数字必须要 $x$ 写上数字。考虑推广到全局，因为各子树互不影响，所以根据乘法原理，最终的方案数应当为：

$$\frac{n!}{\prod \limits _{i=1} ^{n} size_i}$$

不妨设 $dp_j$ 表示以 $j$ 为全局根节点的 $\prod \limits _{i=1} ^{n} size_i$。

接下来考虑换根。假设当前节点为 $x$，同时 $x$ 为全局根节点，现在要将根节点转移到 $nxt$ 上。不难发现除 $size_x$ 和 $size_{nxt}$ 外其他子树在转移过程中均不变。变化的只有 $x$ 和 $nxt$ 这两个点。

原来的 $x$ 为全局根节点，$size_x$ 为 $n$，现在将会变成 $nxt$ 的子树，通过简单容斥可得现为 $n-size_i$，而原来的 $nxt$ 将作为全局根节点，故转移方程为 

$$dp_{nxt}=\frac{dp_x\times (n-size_{nxt})}{size_i}$$

特别的，对于需要取模的除法，应当求出逆元。由于模数是一个质数，可以直接用费马小定理。

最后，输出所有的 $\frac{n!}{dp_i}$ 即可。

code:

```cpp
#define int long long
#define mod 1000000007
int n;
int sz[500086];
int f[500086];//即上文的 dp
std::vector<int>e[500086];
int qpow(int b,int p){
    int ans=1;
    while(p){
        if(p&1)
            ans=ans*b%mod;
        b=b*b%mod;
        p>>=1;
    }
    return ans;
}//快速幂
void dfs(int x,int fa){
    sz[x]=1;
    for(int i:e[x])
        if(i!=fa){
            dfs(i,x);
            sz[x]+=sz[i];//求子树内的节点个数
        }
    f[1]=f[1]*sz[x]%mod;//求积。
    return;
}
void afs(int x,int fa){
    for(int i:e[x])
        if(i!=fa){
            f[i]=f[x]*(n-sz[i])%mod*qpow(sz[i],mod-2)%mod; //即上文的转移方程
            afs(i,x);
        }
    return;
}
int fac;
signed main(){
    std::cin>>n;
    f[1]=1;
    for(int i=1;i<n;i++){
        int x,y;
        std::cin>>x>>y;
        e[x].push_back(y);
        e[y].push_back(x);//存图
    }
    dfs(1,0);//以任意点为根，这里用1
    afs(1,0);//换根
    fac=1;
    for(int i=1;i<=n;i++)
        fac=fac*i%mod;//fac=n!
    for(int i=1;i<=n;i++)
        std::cout<<fac*qpow(f[i],mod-2)%mod<<"\n";//输出
    return 0;//撒花！
}

```

一定要多取模！

---

### 题解 15：题解：AT_abc160_f [ABC160F] Distributing Integers

- 作者：NyaingCBC（UID 581015）
- 发布时间：2024-08-10 14:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5k9qmuhs

## 思路分析

首先，按照题目的描述，我们很容易知道他求的就是树上拓扑序的数量。同时，我们知道其公式 $\frac{n!}{\prod_{i=1}^nsiz_i}$。

那么，这道题就是一道很明显的换根 DP 了。

具体怎么换呢？我们考虑两个点 $a,b$，他们之间有边连接。假设我们已经知道以 $a$ 为根的答案 $v_a$，分析二者的不同。

我们很容易发现，二者不同的地方有且仅有 $siz_a$ 和 $siz_b$。换根前，$siz_a=n$。换根后，$siz_a$ 变为 $n-siz_b$，$siz_b$ 变为 $n$。

这时候我们再次分析答案中的变化。可以发现，因为变化后的 $siz_b$ 就等于变化前的 $siz_a$，所以以 $b$ 为根的答案 $v_b=v_a\times\frac{siz_b}{n-siz_b}$。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
constexpr int mod = 1e9 + 7, szv = 1e6 + 5;
vector<int>son[szv];
int n, siz[szv], ans[szv], jc, ny[szv];
inline void dfsz(const int& p, const int& f) {
	siz[p] = 1;
	for (int sp : son[p])
		if (sp != f) 
			dfsz(sp, p), 
			siz[p] += siz[sp];
	ans[1] = ans[1] * ny[siz[p]] % mod;
}
inline void dfsa(const int& p, const int& f) {
	if (f) ans[p] = ans[f] * ny[n - siz[p]] % mod * siz[p] % mod;
	for (int sp : son[p]) if (sp != f) dfsa(sp, p);
}
inline int qpow(int a) {
	int tmp = 1, b = mod - 2;
	while (b) {
		if (b & 1) tmp *= a, tmp %= mod;
		a *= a; a %= mod; b >>= 1;
	}
	return tmp;
}
signed main() {
	ios::sync_with_stdio(0);
	cin >> n; jc = 1;
	for (int i = 1, l, r; i < n; ++i)
		cin >> l >> r,
		son[l].emplace_back(r),
		son[r].emplace_back(l);
	for (int i = 2; i <= n; ++i) jc = jc * i % mod;
	for (int i = n; i >= 0; i--) ny[i] = qpow(i);
	ans[1] = jc; dfsz(1, 0); dfsa(1, 0);
	for (int i = 1; i <= n; ++i) cout << ans[i] << endl;
	return 0;
}
//私は猫です
```

---

### 题解 16：AT_abc160_f 题解

- 作者：_Gabriel_（UID 941502）
- 发布时间：2024-02-05 23:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kqil12r8

### 思路

有根树的树上拓扑序问题。

对于每一个 $i$，以 $i$ 为根。

树上拓扑序问题有一个公式，为 $n! \times \prod \limits_{i=1}^n \dfrac{1}{Sz_i}$（$Sz_i$ 指的是一个子树点的个数）。

公式证明可以看 [这篇博客](https://blog.csdn.net/qq_50285142/article/details/126436749)。

可以先把 $1 \sim n$ 的逆元数组 $inv$ 给预处理。

设 $ans_i$ 为根为 $i$ 时的答案。

先 DFS 一遍求出以 $1$ 为根的 $Sz$。

接下来的 $ans_2 \sim ans_n$ 用换根即可。

即 $ans_v=ans_u \times Sz_v \times inv_{n-Sz_v}$。

最后输出一下 $ans_1 \sim ans_n$ 即可。

复杂度 $O(n)$。

### 代码


```c++
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
const int INF = 0x3f3f3f3f;
const ll mod = 1e9 + 7;
const int N = 2e5 + 10;
ll inv[N], sz[N], ans[N];
vector<int> G[N];
int n;

void dfs1(int u, int fa) {
    sz[u] = 1;
    for (auto v : G[u]) {
        if (v == fa) continue;
        dfs1(v, u);
        sz[u] += sz[v];
    }
    ans[1] = ans[1] * inv[sz[u]] % mod;
}
void dfs2(int u, int fa) {
    for (auto v : G[u]) {
        if (v == fa) continue;
        ans[v] = ans[u] * sz[v] % mod * inv[n - sz[v]] % mod;
        dfs2(v, u);
    }
}
int main() {
    scanf("%d", &n);
    for (int i = 1; i < n; i++) {
        int u, v;
        scanf("%d%d", &u, &v);
        G[u].push_back(v);
        G[v].push_back(u);
    }
    inv[1] = 1;
    for (int i = 2; i <= n; i++) {
    	inv[i] = (mod - mod / i) * inv[mod % i] % mod;
	}
    ans[1] = 1;
    for (int i = 1; i <= n; i++) {
    	ans[1] = ans[1] * i % mod;
	}
    dfs1(1, 0);
    dfs2(1, 0);
    for (int i = 1; i <= n; i++) {
    	printf("%lld\n", ans[i]);
	}
    return 0;
}
```

---

### 题解 17：ABC160F 题解

- 作者：MatrixGroup（UID 483824）
- 发布时间：2022-02-17 20:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/foj7ijrv

- 解法

考虑如果只要求一次会怎么样。

不妨反过来考虑（因为这样方便树形 dp）：

- 你可以涂叶子节点。
- 你可以涂与任意已涂色节点相邻的节点。

首先为每个叶子内部确定好顺序，是 $\prod\limits_{u\text{ is son of }v}dp_u$。

然后排列，有 $(siz_v-1)!$ 种，但是因为叶子内部相对顺序不能变，所以要除掉 $\prod\limits_{u\text{ is son of }v}siz_u!$。

综上，$dp_v=(siz_v-1)!\prod\limits_{u\text{ is son of }v}\dfrac{dp_u}{siz_u!}$。

然后考虑换根 dp。

如果原来 $u$ 是根，现在 $v$ 是根，那么：

$dp'_u=dp_u\times\dfrac{(siz'_u-1)!siz_v!}{(siz_u-1)!dp_v}$（把 $siz_u$ 替换为 $siz'_u$，消除 $dp_v$ 和 $siz_v$ 的影响）

$dp'_v=dp_v\times\dfrac{(siz'_v-1)dp'_u}{(siz_v-1)siz'_u}$（同理，记住这次是变化后的 $u$）

于是就可以愉快地换根 dp 了。

记住有两种逆元：预处理的阶乘逆元和 $dp$ 的逆元。

复杂度 $O(n\log p)$。（$p=10^9+7$）

- 代码

```cpp
#include <bits/stdc++.h>
#define rep(i,n) for(int i=0,_##i##__end=(n);i<_##i##__end;++i)
#define per(i,n) for(int i=(n)-1;i>=0;--i)
#define rep1(i,n) for(int i=1,_##i##__end=(n);i<=_##i##__end;++i)
#define pb push_back
typedef long long ll;
using namespace std;
const ll mod2=1000000007;
int n,u,v;
vector<int> con[222222];
int siz[222222];
ll dp[222222];
ll ans[222222];
ll fac[222222];
ll inv[222222];
ll qkpw(ll a,ll b)//快速幂（求逆元）
{
	ll res=1;
	while(b)
	{
		if(b&1) res=res*a%mod2;
		a=a*a%mod2;
		b>>=1;
	}
	return res;
}
void init()//阶乘逆元
{
	fac[0]=1;
	rep1(i,200000) fac[i]=fac[i-1]*i%mod2;
	inv[200000]=qkpw(fac[200000],mod2-2);
	per(i,200000) inv[i]=inv[i+1]*(i+1)%mod2; 
}
void dfs(int x,int p)//预处理以1为根的dp
{
	dp[x]=1;
	siz[x]=1;
	rep(i,con[x].size())
	{
		int ver=con[x][i];
		if(ver==p) continue;
		dfs(ver,x);
		siz[x]+=siz[ver];
		dp[x]=dp[x]*dp[ver]%mod2*inv[siz[ver]]%mod2;
	}
	dp[x]=dp[x]*fac[siz[x]-1]%mod2;
}
void root(int u,int v)//换u和v,u是原来的，v是现在的（根）
{
	dp[u]=dp[u]*qkpw(dp[v],mod2-2)%mod2*inv[siz[u]-1]%mod2*fac[siz[u]-siz[v]-1]%mod2*fac[siz[v]]%mod2;
	siz[u]-=siz[v];
	siz[v]+=siz[u];
	dp[v]=dp[v]*dp[u]%mod2*fac[siz[v]-1]%mod2*inv[siz[v]-siz[u]-1]%mod2*inv[siz[u]]%mod2;
}
void reroot(int x,int p)//换根dp
{
	ans[x]=dp[x];
	rep(i,con[x].size())
	{
		int ver=con[x][i];
		if(ver==p) continue;
		root(x,ver);
		reroot(ver,x);
		root(ver,x);
	}
}
int main()
{
	ios_base::sync_with_stdio(false);
	cin>>n;
	rep(i,n-1)
	{
		cin>>u>>v;
		con[u].pb(v);
		con[v].pb(u);
	}
	init();
	dfs(1,-1);
	reroot(1,-1);
	rep1(i,n)
	{
		cout<<ans[i]<<endl;
	}
	return 0;
}
```

---

### 题解 18：题解 AT4826 【[ABC160F] Distributing Integers】

- 作者：LJB00131（UID 54544）
- 发布时间：2020-03-30 13:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/szu8i1w4

这题难度怎么也不止绿吧。。。

[博客](https://www.cnblogs.com/LJB00131/p/12590040.html)内观影体验更佳

赛时没切掉 /kk 我发现我并不会多重集的排列这个东西。

简单介绍一下，令 $S$ 为 $k$ 种不同类型对象(每种集合里的对象等价)的多重集合，从S中取r个数构成排列的方案数称为 $S$ 的 $r$ 排列。当 $r = n$ 时，有
$P(n, n_1*a_1, ..., n_k*a_k) = \frac{(n - 1)!}{\prod_{i = 1}^{k}n_k!}$

回到这道题，我们首先取1为根，做一遍树形dp, 令 $f[i]$ 表示以i为根的树有多少种填数字的方案。

$$
f[x] = 
\begin{cases}
\frac{(sz[x] - 1)!}{\prod_{i \in{ch(x)}}{sz[i]!}} \times \prod_{i \in{ch(x)}}{f[i]} , sz[x] > 1 \\
1, sz[x] = 1
\end{cases}
$$

是叶子结点就是1， 不是叶子结点就是我把每个子树看做一个集合做多重集排列(得出顺序), 然后直接乘每个每个子树的贡献就行。

做完第一次树形dp之后进行换根dp，这一步应该比较简单，只要每次换的时候消除/加入影响即可

```cpp
#include<bits/stdc++.h>

using namespace std;

#define N 200005
const int mod = 1e9 + 7;
#define add(x, y) (x + y >= mod ? x + y - mod : x + y)
#define dec(x, y) (x < y ? x - y + mod ? x - y)

int n, a[N], head[N], nxt[N << 1], to[N << 1], cnt = 0, sz[N], f[N], fac[N], inv[N], g[N];

int Pow(int x, int k)
{
	int base = x, ans = 1;
	while(k)
	{
		if(k & 1) ans = 1ll * ans * base % mod;
		base = 1ll * base * base % mod;
		k >>= 1;
	}
	return ans;
}

void adde(int x, int y)
{
	cnt++;
	to[cnt] = y;
	nxt[cnt] = head[x];
	head[x] = cnt;
}

void dfs(int x, int fa)
{
	sz[x] = 1;
	for(int p = head[x]; p; p = nxt[p])
	{
		int v = to[p];
		if(v == fa) continue;
		dfs(v, x);
		sz[x] += sz[v];
	}
	f[x] = fac[sz[x] - 1];
	for(int p = head[x]; p; p = nxt[p])
	{
		int v = to[p];
		if(v == fa) continue;
		f[x] = 1ll * f[x] * inv[sz[v]] % mod * f[v] % mod; 
	}
}

void dfs2(int x, int fa)
{
	for(int p = head[x]; p; p = nxt[p])
	{
		int v = to[p];
		if(v == fa) continue;
		int t = 1ll * g[x] * fac[n - 1 - sz[v]] % mod * inv[n - 1] % mod * fac[sz[v]] % mod * Pow(f[v], mod - 2) % mod;
		int ns = n - sz[v];
		// cout << x << ' ' << v << ' ' << t << ' ' << ns << endl;
		g[v] = 1ll * f[v] * t % mod * inv[ns] % mod * fac[n - 1] % mod * inv[sz[v] - 1] % mod;
		dfs2(v, x);
	}
}

int main()
{
	scanf("%d", &n);
	for(int i = 1; i <= n - 1; i++)
	{
		int x, y;
		scanf("%d%d", &x, &y);
		adde(x, y), adde(y, x);
	}
	fac[0] = 1, inv[0] = 1, fac[1] = 1, inv[1] = 1;
	for(int i = 2; i <= n; i++) fac[i] = 1ll * fac[i - 1] * i % mod, inv[i] = Pow(fac[i], mod - 2);
	dfs(1, 1);
	// cout << f[1] << endl;
	g[1] = f[1];
	dfs2(1, 1);
	for(int i = 1; i <= n; i++)
		printf("%d\n", g[i]);
	return 0;
}
```

---

