# AT_arc115_d [ARC115D] Odd Degree

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 背包 DP, 连通块, 组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc115_d

## 题目描述

给定一个有 $N$ 个顶点、$M$ 条边的简单无向图。顶点编号为 $1,\ \ldots,\ N$。第 $i$ 条边连接顶点 $A_i$ 和顶点 $B_i$。请对于所有 $K(0\leq K\leq N)$，求出该图的所有全域子图（※）中，恰好有 $K$ 个顶点的度数为奇数的子图个数。由于答案可能非常大，请输出对 $998244353$ 取模的结果。

（※）$G$ 的子图 $H$ 是 $G$ 的全域子图，当且仅当 $H$ 的顶点集合与 $G$ 的顶点集合相同，且 $H$ 的边集合是 $G$ 的边集合的子集。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$  
> $A_1$ $B_1$  
> $A_2$ $B_2$  
> $\vdots$  
> $A_M$ $B_M$

## 输出格式

输出 $N+1$ 行。第 $i$ 行输出 $K=i-1$ 时的答案。

> $ans_0$  
> $ans_1$  
> $\vdots$  
> $ans_N$

## 样例

### 样例输入 #1

```text
3 2
1 2
2 3
```

### 样例输出 #1

```text
1
0
3
0
```

### 样例输入 #2

```text
4 2
1 2
3 4
```

### 样例输出 #2

```text
1
0
2
0
1
```

## 提示

### 约束

- $1\leq N\leq 5000$
- $0\leq M\leq 5000$
- $1\leq A_i,\ B_i\leq N$
- 给定的图是简单图。即不存在自环或重边。

### 样例解释 1

各个全域子图中，度数为奇数的顶点个数如下所示。  
- 当没有边时，度数为奇数的顶点有 $0$ 个。  
- 仅有连接 $1$ 和 $2$ 的边时，度数为奇数的顶点有 $2$ 个。  
- 仅有连接 $2$ 和 $3$ 的边时，度数为奇数的顶点有 $2$ 个。  
- 两条边都存在时，度数为奇数的顶点有 $2$ 个。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：ARC115D 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-04-22 16:03
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/mnyyq5yu

若连通块是一棵树，考虑钦定 $k$ 个点为奇度点，方案数为 $\binom{n}{k}$。对于叶子，如果它是奇度点，那么连向它父亲的边要保留，否则不保留。这样自底向上考虑，任意一条边的保留情况都可以唯一确定，所以最后方案数就是 $\binom{n}{k}$。

若连通块存在环，仍然钦定 $k$ 个点为奇度点。考虑随便拎出一棵生成树，非树边选可不选；确定了非树边的状态，就和树的情况一样了。设连通块边数为 $m$，最后方案数就是 $2^{m-n+1} \binom{n}{k}$。

多个连通块的情况，考虑背包 dp，设 $f_{i,j}$ 为前 $i$ 个连通块，选了 $j$ 个奇度点的方案数。转移枚举第 $i$ 个连通块钦定 $k$ 个奇度点（$k$ 为偶数）即可。

时间复杂度 $O(n^2)$。

[code](https://atcoder.jp/contests/arc115/submissions/40823568)

---

### 题解 2：arc115d || [ARC115D] Odd Degree

- 作者：AnllAn（UID 556545）
- 发布时间：2025-11-20 14:31
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/agsinvz2

## 前言

本篇是很纯的复杂树形 dp 解法，因为笔者不会组合数，也写不出来很简洁的 dp 公式。菜菜！

## 思路
遇到莫名其妙的无向图题目的话，可以先往树+环这个方向想，一般收益会不错。本题亦是如此。

我们先考虑树的情况。设 $dp_{x,i,0/1}$ 表示 $x$ 子数内有几个奇点，其中点 $i$ 是奇/偶的方案数。然后我们可以得到一坨转移，具体可以看代码。

拓展到图上，其实就是处理返祖边的情况。发现对于连接 $x,y$ 的返祖边，只选择这条边和只选择树上的 $x \leftarrow \dots \leftarrow y$ 这一段的情况是完全一样的，因此只用把答案乘上 $2^{\text{返祖边边数}}$ 就好了。

## 代码
写的很繁杂，但挺好理解的。
```cpp
#include<vector>
#include<iostream>
#define mod 998244353
#define int long long
using namespace std;
const int N=5005;
int n,m,len,anu[N],bnu[N],dep[N],siz[N],dp[N][N][2],fp[N][N][2];
vector<int> edges[N];
int qmi(int x,int y,int an=1){
	while(y){
		if(y&1) an=an*x%mod;
		x=x*x%mod,y>>=1;
	}
	return an;
}
void dfs(int x,int fa){
	dep[x]=dep[fa]+1;siz[x]=1;fp[x][0][0]=1;
	for(int l:edges[x]){
		if(l==fa) continue;
		if(dep[l]!=0) len++;
		else{
			dfs(l,x);
			for(int j=0;j<=siz[x];j++){
				for(int a=0;a<=siz[l];a++){
					if(j+a+2<=siz[x]+siz[l])
					dp[x][j+a+2][1]=(dp[x][j+a+2][1]+fp[x][j][0]*fp[l][a][0]%mod)%mod;
					dp[x][j+a][0]=(dp[x][j+a][0]+fp[x][j][1]*fp[l][a][0]%mod)%mod;
					dp[x][j+a][1]=(dp[x][j+a][1]+fp[x][j][0]*fp[l][a][1]%mod)%mod;
					if(j+a-2>=0)
					dp[x][j+a-2][0]=(dp[x][j+a-2][0]+fp[x][j][1]*fp[l][a][1]%mod)%mod;
					
					dp[x][j+a][0]=(dp[x][j+a][0]+fp[x][j][0]*((fp[l][a][0]+fp[l][a][1])%mod)%mod)%mod;
					dp[x][j+a][1]=(dp[x][j+a][1]+fp[x][j][1]*((fp[l][a][0]+fp[l][a][1])%mod)%mod)%mod;
				}
			}
			siz[x]+=siz[l];
			for(int j=0;j<=siz[x];j++){
				fp[x][j][0]=dp[x][j][0],fp[x][j][1]=dp[x][j][1];
				dp[x][j][0]=dp[x][j][1]=0;
			}	
		}
	}
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;int f,l;
	for(int i=1;i<=m;i++){
		cin>>f>>l;
		edges[f].push_back(l);
		edges[l].push_back(f);
	}
	anu[0]=1;
	for(int i=1;i<=n;i++){
		if(!dep[i]){
			dfs(i,0);
			for(int a=0;a<=siz[0];a++){
				bnu[a]=anu[a];anu[a]=0;
			}
			for(int a=0;a<=siz[0];a++){
				for(int b=0;b<=siz[i];b++){
					if(a+b<=n)
					anu[a+b]=(anu[a+b]+bnu[a]*((fp[i][b][0]+fp[i][b][1])%mod)%mod)%mod;
				}	
			}
			siz[0]+=siz[i];
		}
	}
	for(int a=0;a<=n;a++) cout<<anu[a]*qmi(2,len/2)%mod<<endl;
	return 0;
}
```

---

### 题解 3：题解：AT_arc115_d [ARC115D] Odd Degree

- 作者：include13_fAKe（UID 490484）
- 发布时间：2026-03-22 15:37
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/w28jo6p8

如果给出的图是一棵树，我们考虑钦定每一个点的奇偶性，然后就可以确定每条连向 $fa$ 的边是否选择。

对于有横叉边的情况，考虑钦定这些横叉边的选定情况，再钦定点的奇偶性。

确定横叉边选择方式后，每一种钦定方法（要求奇数 $deg$ 的点的数目为偶数）对应的树边选择方式恰有一种，故对于单个连通块而言，答案为：

$$2^y\times \binom xj$$

其中 $x$ 代表点数，$y$ 代表横叉边数，$j$ 代表钦定的奇数点的数量。

多个连通块的情况就用背包合并。

实现方法很多，但时间复杂度不会超过 $O((n+m)^2)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
} 
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
}
/*
2021.03.21 

对于每一个连通块，先确定 k 个点为奇数 然后是非树边的钦定 最后背包处理方案即可  
*/
const int N=3*2026;
const int mod=998244353;
int pow2[N],C[N][N];
int f[N],g[N];
int n,m;
vector<int> h[N];
int x,y;	//x 代表点数 y 代表非树边数  
void init(){
	pow2[0]=1,C[0][0]=1;
	for(int i=1;i<=5000;i++){
		pow2[i]=pow2[i-1]*2%mod,C[i][0]=C[i-1][0];
		for(int j=1;j<=i;j++){
			C[i][j]=(C[i-1][j-1]+C[i-1][j])%mod;
		}
	}
}
int vis[N];
int fa[N];
void dfs(int u){
	vis[u]=1,x++;
	for(int i=0;i<h[u].size();i++){
		int v=h[u][i];
		if(fa[u]==v)	continue;
		if(vis[v]){
			y++;
			continue;
		}
		fa[v]=u,dfs(v);
	}
}
int tmp=0;	//代表目前已经搜索的点数  
#undef int
int main(){
	#define int long long
	n=read(),m=read(),init(),f[0]=1;
	for(int i=1;i<=m;i++){
		int u=read(),v=read();
		h[u].push_back(v),h[v].push_back(u);
	}
	for(int i=1;i<=n;i++){
		if(!vis[i]){
			x=y=0,dfs(i),y/=2;
//			cout<<'#'<<i<<' '<<x<<' '<<y<<endl;
			for(int j=0;j<=x;j++){
				//钦定 j 个点为奇数 然后钦定整体的边数 
				if(j%2)	continue;
				int z=pow2[y]*C[x][j]%mod;
				for(int k=0;k<=tmp;k++){
					g[j+k]+=f[k]*z%mod;
					g[j+k]%=mod;
//					cout<<'!'<<j<<' '<<k<<' '<<f[k]<<' '<<g[j+k]<<' '<<y<<' '<<pow2[y]<<endl;
				} 
			}
			tmp+=x;
			for(int j=0;j<=tmp;j++){
				f[j]=g[j],g[j]=0;
				
			}
		}
	}
	for(int i=0;i<=n;i++){
		write2(f[i]);
	}
	putchar('\n');
	return 0;
}//重振绵中荣光我辈义不容辞，重振四川荣光我辈义不容辞！ 
```

---

### 题解 4：题解：AT_arc115_d [ARC115D] Odd Degree

- 作者：zhengpie（UID 677078）
- 发布时间：2026-03-17 16:41
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/g749ko5e

### 思路

考虑这个图由很多个连通块组成，将每个连通块视作一棵树，树上有返祖边，横叉边。

先考虑一个连通块的情形，钦定有 $i$ 个度数为奇数的点。不难发现一个事实：若 $i$ 为奇数，那么一定无解，因为总的度数一定是偶数。

假设这个连通块的大小为 $p$，那么在只考虑树边的情况下，可以发现这个连通块中选出 $i$ 个度数为奇数的点的选法一共有 $(^p_k)$ 种。（因为任意一种选点的方法都可以从叶子节点往上递推决定边的选法）

此时，若考虑横叉边与返祖边，则发现每一条非树边都会使答案翻一倍，原因是考虑若 $(u,v)$ 上有一条非树边，那么将树边与非树边的状态同时异或一，两端节点的度数的奇偶性不变。于是就可以推出这个连通块中选 $i$ 个度数为奇数的点的情况总数。

此时再考虑不同连通块之间的情形。定义 $f_{i,j}$ 表示前 $i$ 个连通块中选了 $j$ 个度数为奇数的点的情形，转移是容易的：

$$f_{i,j} \gets f_{i,j} + f_{i-1,j-k} \times d_{i,k}$$

其中 $d_{i,k}$ 表示第 $i$ 个连通块选 $k$ 个奇数度数点的方案数。

时间复杂度 $O(n^2)$。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ioimprove(); ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define FILE(x); freopen(x".in","r",stdin);freopen(x".out","w",stdout);
int n,m,d[5005][5005],dd[5005],f[5005][5005],vis[5005],cnt,inv[5005],fac[5005],nown,nowm;
const int mod = 998244353;
struct node
{
	vector<int> son;
}a[5005];
int qpow(int a,int b)
{
	if(b == 0) return 1;
	if(b == 1) return a;
	int res = qpow(a,b / 2);
	if(b & 1) return res * res % mod * a % mod;
	return res * res % mod;
}
void init()
{
	inv[0] = inv[1] = fac[0] = fac[1] = 1;
	for(int i = 2;i <= 5000;i++)
	{
		fac[i] = fac[i - 1] * i % mod;
		inv[i] = qpow(fac[i],mod - 2);
	}
	return;
}
int C(int n,int m) {return fac[n] * inv[n - m] % mod * inv[m] % mod;}
void dfs(int root)
{
	nown++;vis[root] = 1;
	for(int i = 0;i < a[root].son.size();i++)
	{
		nowm++;
		if(!vis[a[root].son[i]]) dfs(a[root].son[i]);
	}
	return;
}
signed main()
{
	init();
	ioimprove();
	cin>>n>>m;
	for(int i = 1,u,v;i <= m;i++)
	{
		cin>>u>>v;
		a[u].son.push_back(v);
		a[v].son.push_back(u);
	}
	for(int i = 1;i <= n;i++)
		if(!vis[i])
		{
			cnt++;
			dfs(i);
			nowm /= 2;
			int notedge = qpow(2ll,nowm - nown + 1);
			for(int k = 0;k <= nown;k++) d[cnt][k] = ((k & 1) ? 0 : notedge * C(nown,k)) % mod;
			dd[cnt] = nown;
			nown = nowm = 0;
		}
	nown += dd[1];
	for(int i = 0;i <= dd[1];i++) f[1][i] = d[1][i];
	for(int i = 2;i <= cnt;i++)
	{
		nown += dd[i];
		for(int j = 0;j <= nown;j++)
				for(int k = 0;k <= dd[i];k++) f[i][j] = (f[i][j] + (f[i - 1][j - k] * d[i][k] % mod)) % mod;
	}
	for(int i = 0;i <= n;i++) cout<<f[cnt][i] % mod<<"\n";
	
	return 0;
}
```

---

### 题解 5：题解：AT_arc115_d [ARC115D] Odd Degree

- 作者：心灵震荡（UID 649315）
- 发布时间：2026-03-29 17:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9sh4mdly

先考虑一棵树怎么做。

钦定一个点集 $|S|$ 中的点度数为奇数，剩下的点度数为偶数。假设我们知道了 $S$，尝试构造一棵树满足这样的条件。

不难想到从叶子开始构造，每到一个点 $u$，检查它是否满足条件，如果不满足就断开 $(fa_u, u)$。由于在根节点以外的地方都可以通过与父亲的连边来调整度数的奇偶性，所以在不考虑根节点时，构造方案都一定存在且是唯一的。容易说明，当 $|S|$ 是偶数时根节点一定合法，否则一定不合法。

所以一颗树的方案数是 $\displaystyle [k \bmod 2 = 0] {n \choose k}$。

对于一个图呢？考虑任取图的一个生成树，先给所有返祖边钦定一个状态，然后再钦定奇度数的点集 $S$，容易发现构造方案仍然唯一。

为什么？考虑对一条返祖边而言，如果不选它就没有任何影响；如果选，在本题只考虑奇偶性的限制下，我们可以把这条边 $(x, y)$ 转化为：$x, y$ 下面分别多挂了一个叶子（和这个叶子连上去的边不能被删，因为我们已经钦定了它对应的返祖边被选）。

![](https://lvj-img.tboj.cn/img.zshfoj.com/293bc83021b676e2839a6c83e593dc4d1301225f29a7d597c4c0f7050824be0e.png)

如上图，左右两棵树在本题限制下是等价的。因此，钦定所有黑点的度数后，你可以按照树的做法从叶子开始向上构造，这样的构造方案仍然是唯一的。而由于选一条返祖边会加两个（偶数个）度数为奇数的叶子，所以度数为奇数的黑点数量（也就是上面的 $k$）依然需要是偶数。

综上，对于一个 $n$ 点 $m$ 边的联通块，在其中任选 $k$ 个点度数为奇，其余点度数为偶的方案数是 $\displaystyle [k \bmod 2 = 0] 2^{m-n+1} {n \choose k}$。其中 $(m-n+1)$ 是返祖边的数量。

对图中的所有联通块做一个背包就行了，时间复杂度 $O(n^2)$。

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 5005, mod = 998244353;

int n, m, x, y, cnt_m[N], tot, cnt_n[N], C[N][N], pw[N], f[N][N];
bool vis[N];
vector<int> g[N];

inline void cadd(int &x, int y)
{
	x = (x + y) % mod;
}

void dfs(int u, int id)
{
	cnt_n[id]++, vis[u] = 1;
	for(auto v : g[u])
	{
		cnt_m[id]++;
		if(vis[v]) continue;
		dfs(v, id);
	}
	return;
}

inline int calc(int id, int k)
{
	return 1ll * C[cnt_n[id]][k] * pw[cnt_m[id] - cnt_n[id] + 1] % mod;
}

int main()
{
	ios :: sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> m;
	pw[0] = 1;
	for(int i = 1; i <= 5000; i++)
		pw[i] = pw[i - 1] * 2ll % mod;
	for(int i = 0; i <= 5000; i++)
	for(int j = 0; j <= i; j++)
		C[i][j] = (j == 0 ? 1 : (C[i - 1][j] + C[i - 1][j - 1]) % mod);
	for(int i = 1; i <= m; i++)
	{
		cin >> x >> y;
		g[x].push_back(y);
		g[y].push_back(x);
	}
	for(int i = 1; i <= n; i++)
		if(!vis[i]) dfs(i, ++tot), cnt_m[tot] /= 2;
	f[0][0] = 1;
	int sum = 0;
	for(int i = 1; i <= tot; i++)
	{
		for(int j = 0; j <= sum; j++)
		{
			for(int k = 0; k <= cnt_n[i]; k += 2)
				cadd(f[i][j + k], 1ll * f[i - 1][j] * calc(i, k) % mod);
		}
		sum += cnt_n[i] / 2ll * 2ll;
	}
	for(int i = 0; i <= n; i++) cout << f[tot][i] << '\n';
	return 0;
}
```

---

### 题解 6：题解：AT_arc115_d [ARC115D] Odd Degree

- 作者：sjh0626（UID 1129497）
- 发布时间：2026-07-23 08:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pg1q57z2

## How
首先因为每个点的度数之和一定为总边数和的二倍（一条边会被端点共算两次），故不可能出现奇数个奇数度数点（因为这样总度数一定为奇数，但它是边数的二倍啊），因此 $k$ 是奇数是直接输出 $0$。

然后先考虑**只有一个**联通块的情况，我们发现如果删 $u$ 到 $v$ 一条路径上的边的话只有 $u$ 和 $v$ 的度数奇偶性会改变（因为只有端点在这条路径上所连的边是一条）。

故我们可以再从这个无向图中选几条边构成一颗树，且这个树一定满足不管初始的度数状态是什么都可以达到对于一种 $k$ 个点为奇数度数的状态（因为要满足的 $k$ 一定是偶数状态，因此可以两两配对的去找路径删边，但是边可能会被删多次，所以删完之后再被删就是复原）。

所以不管删不删非树边都是无所谓的，故删非树边的方案为 $2^{m-(n-1)}$（其中 $m$ 为总边数，$n-1$ 为树边边数），然后选 $k$ 的点合法的方案数为 $\binom{n}{k}$，总方案数为这两个乘起来。

但是这个图是有多个联通块的，所以对于每一个联通块分配一个 $k_i$（$k_i=0,2,4,6,\cdots$），故可以分组背包去做了。
## Code
```cpp
#include<bits/stdc++.h>
#define ll long long
#define sjh0626s return
#define code 0
#define int ll
#define PII pair<int,int>
#define all(v) v.begin(),v.end()
using namespace std;
int T=1,n,m,u,v;
vector<int>g[5010];
int fa[5010],siz[5010],edge[5010],cnt,csize[5010],bel[5010];
int pow2[5010],C[5010][5010];
bool vis[5010];
int f[5010][5010];
int find(int x){
	if(fa[x]==x)return x;
	return fa[x]=find(fa[x]);
}
void merge(int x,int y){
	x=find(x),y=find(y);
	if(x==y)return;
	if(siz[x]<siz[y])fa[x]=y,siz[y]+=siz[x];
	else fa[y]=x,siz[x]+=siz[y];
	return;
}
const int mod=998244353;
int cost(int id,int k){return pow2[edge[id]-(csize[id]-1)]*C[csize[id]][k]%mod;}
void solve(){
	cin>>n>>m;
	iota(fa+1,fa+n+1,1);
	fill(siz+1,siz+n+1,1);
	pow2[0]=1;
	for(int i=1;i<=5000;i++)pow2[i]=pow2[i-1]*2%mod;
	for(int i=0;i<=5000;i++){
		C[i][0]=1;
		for(int j=1;j<=i;j++)C[i][j]=(C[i-1][j-1]+C[i-1][j])%mod;
	}
	for(int i=1;i<=m;i++){
		cin>>u>>v;
		g[u].emplace_back(v);
		g[v].emplace_back(u);
		merge(u,v);
	}
	for(int i=1;i<=n;i++){
		if(vis[find(i)])continue;
		csize[++cnt]=siz[fa[i]];vis[fa[i]]=1;bel[fa[i]]=cnt;
	}
	for(int i=1;i<=n;i++)edge[bel[fa[i]]]+=g[i].size();
	for(int i=1;i<=cnt;i++)edge[i]/=2;
	f[0][0]=1;
	int sum=0;
	for(int i=1;i<=cnt;i++){
		for(int j=0;j<=sum;j+=2)
			for(int k=0;k<=csize[i];k+=2)
				(f[i][j+k]+=(f[i-1][j]*cost(i,k)%mod))%=mod;
		sum+=csize[i];
	}
	for(int i=0;i<=n;++i)cout<<f[cnt][i]<<"\n";
}
signed main(){
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	//cin>>T;
	while(T--)solve();
	sjh0626s code;
}
```

---

### 题解 7：题解：AT_arc115_d [ARC115D] Odd Degree

- 作者：AeeE5x（UID 708516）
- 发布时间：2026-03-29 17:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l0qto3po

有点牛。

## Description

> 给定一张有 $n$ 个点、$m$ 条边的简单无向图。
>
> 对于每条边考虑是否删除，总计 $2^m$ 种情况中，对每个 $k\in [0,n]$ 求出有多少种情况使恰好有 $k$ 个点的度数是奇数。
>
> $1\le n\le 5000$，$0\le m\le 5000$，$\bmod =998244353$。

## Solution

放图上不太好做，考虑放树上怎么做。

显然的，对于 $k\bmod 2=1$，答案为 $0$。

对于 $k\bmod 2=0$，不难发现，每一种从 $n$ 个点中选择 $k$ 个点的方案都一一对应了一种删除边的方案。从下到上算，每个点只需要决策和父亲的边是否保留即可。这部分答案是 $\displaystyle\binom{n}{k}$。

考虑一条非树边的影响。

这条非树边和其连接的两个点的路径组成了一个环，考虑反转这个环上的边的删除情况，可以得到其他的方案。

而不难发现每个环的选择都是独立的，因此每一个答案都要乘上 $2^{m-n+1}$ 的系数。

可能有多个连通块，块间做个背包合并起来就可以了。

## Code

:::info[代码]
```cpp
#include<bits/stdc++.h>
#define inf 0x3f3f3f3f
#define infll 0x3f3f3f3f3f3f3f3fll
using namespace std;

struct Graph{
    struct edge{int to,nxt;}e[10010];
    int head[5010],ecnt=1;

    inline void addedge(int x,int y){e[ecnt]={y,head[x]},head[x]=ecnt++;}
    vector<int> operator[](int x){
        vector<int> ans;
        for(int i=head[x];i;i=e[i].nxt) ans.push_back(e[i].to);
        return ans;
    }
}g;

template <typename Tp> struct bpoly{
    vector<Tp> v;

    bpoly(){}
    bpoly(unsigned int n):v(n,Tp()){}

    void clear(){v.clear();}
    void resize(unsigned int n){v.resize(n);}
    unsigned int size()const{return (unsigned int)v.size();}

    Tp &operator[](unsigned int x){return v[x];}
    const Tp &operator[](unsigned int x)const{return v[x];}

    friend bpoly operator*(bpoly x,Tp y){
        bpoly res(x.size());
        for(unsigned int i=0;i<x.size();i++) res[i]=x[i]*y;
        return res;
    }
    bpoly &operator*=(Tp x){return *this=*this*x;}

    friend bpoly operator*(bpoly x,const bpoly &y){
        bpoly res(x.size()+y.size()-1);
        for(unsigned int i=0;i<x.size();i++) for(unsigned int j=0;j<y.size();j++) res[i+j]+=x[i]*y[j];
        return res;
    }
    bpoly &operator*=(const bpoly &x){return *this=*this*x;}
};

static const unsigned long long mod=998244353;
struct modint{
    unsigned long long x;

    inline modint():x(0){}
    inline modint(const unsigned long long _x):x(_x%mod){}
    inline modint(const signed long long _x):x(_x>=0?_x:(mod-(-_x)%mod)%mod){}
    inline modint(const signed int _x){*this=modint((signed long long)_x);}
    inline modint(const unsigned int _x){*this=modint((unsigned long long)_x);}

    friend modint operator-(const modint a){return modint(-a.x+mod);}
    friend modint operator+(const modint a,const modint b){return modint(a.x+b.x);}
    friend modint operator-(const modint a,const modint b){return a+(-b);}
    friend modint operator*(const modint a,const modint b){return modint(a.x*b.x);}
    friend modint operator/(const modint a,const modint b){return a*b.getinv();}

    inline modint &operator+=(const modint b){return *this=*this+b;}
    inline modint &operator-=(const modint b){return *this=*this-b;}
    inline modint &operator*=(const modint b){return *this=*this*b;}
    inline modint &operator/=(const modint b){return *this=*this/b;}

    friend bool operator<(const modint a,const modint b){return a.x<b.x;}
    friend bool operator>(const modint a,const modint b){return a.x>b.x;}
    friend bool operator<=(const modint a,const modint b){return a.x<=b.x;}
    friend bool operator>=(const modint a,const modint b){return a.x>=b.x;}
    friend bool operator==(const modint a,const modint b){return a.x==b.x;}
    friend bool operator!=(const modint a,const modint b){return a.x!=b.x;}

    inline friend istream &operator>>(istream &in,modint &d){in>>d.x;d.x%=mod;return in;}
    inline friend ostream &operator<<(ostream &out,modint d){out<<d.x;return out;}

    inline const modint qpow(long long a)const{
        modint res=1,_x=*this;
        while(a){if(a&1) res*=_x;_x*=_x,a>>=1;}
        return res;
    }
    inline const modint getinv()const{return this->qpow(mod-2);}
};

modint fac[5010],fac_inv[5010],pow2[5010];
modint C(int n,int m){return (n<0||m<0||n-m<0)?0:fac[n]*fac_inv[m]*fac_inv[n-m];}
void fac_init(int n){
    fac[0]=1;
    for(int i=1;i<=n;i++) fac[i]=fac[i-1]*i;
    fac_inv[n]=fac[n].getinv();
    for(int i=n;i>=1;i--) fac_inv[i-1]=fac_inv[i]*i;
    pow2[0]=1;
    for(int i=1;i<=n;i++) pow2[i]=pow2[i-1]*2;
}

int n,m;

struct edges{
    int x,y;
}a[5010];

bool vis[5010];
void dfs(int x,int &siz,int &cnt){
    if(vis[x]) return;
    vis[x]=true,siz++,cnt+=(int)g[x].size();
    for(int y:g[x]) dfs(y,siz,cnt);
}

int main(){
    cin.tie(0)->sync_with_stdio(false);
    
    cin>>n>>m;
    for(int i=1;i<=m;i++){
        int x,y;cin>>x>>y;
        g.addedge(x,y),g.addedge(y,x);
    }
    fac_init(max(n,m));

    bpoly<modint> ans(1);
    ans[0]=1;

    for(int x=1;x<=n;x++){
        if(vis[x]) continue;

        int siz=0,cnt=0;
        dfs(x,siz,cnt);
        cnt>>=1,cnt-=siz-1;

        bpoly<modint> f(siz+1);
        for(int i=0;i<=siz;i+=2) f[i]=C(siz,i);

        ans*=f*pow2[cnt];
    }
    for(int i=0;i<=n;i++) cout<<ans[i]<<"\n";
    
    # ifdef TakanashiHoshino
    cerr<<"\nUsed time: "<<clock()*1.0/CLOCKS_PER_SEC<<"s.\n";
    # endif
    return 0;
}
```
:::

---

### 题解 8：题解：AT_arc115_d [ARC115D] Odd Degree

- 作者：ini2015_____（UID 1423269）
- 发布时间：2025-12-29 13:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/old5rxyt

有意思诶。

考虑对于一棵树计数，我们钦定这上面有 $k$ 个度数为奇数的点，那么显然由于 $\sum \deg_u$ 是偶数，$k$ 一定也是偶数。记我们钦定的集合为 $S$，那么 $|S|=k$，对于一个 $S$，我们构造一种方案来满足这个限制。

初始的时候每条边都不选，我们随便进行两两配对，对于一对 $(u,v)$，我们把 $u \to v $ 的路径上的状态全部翻转，这样只会影响 $u,v$ 度数的奇偶性，就是一个合法方案。

因为一条边最后是否存在只取决于左右两边钦定点数的奇偶性，我们构造出来的方案是唯一的。

然后考虑对于一个连通块，造出来一棵生成树之后每条返祖边的贡献是，我们可以选出来一个环，把环上的全部翻转，这些环是相互独立的。

于是对于一个连通块是容易计数的，整体的方案我们可以背包合并，复杂度是 $O(n^2)$ 的。
```
const int N=5e3+5,inf=1e9+7;
int n,m,T;
vector<int> to[N];
void add(int a,int b){to[a].pb(b),to[b].pb(a);}
bool vis[N];
int sz,ed;
int f[N],g[N];
void dfs(int u){
	if(vis[u])return ;
	vis[u]=1; sz++; ed+=to[u].size();
	for(int v:to[u])dfs(v);
}
int main(){
	initfac();
	n=read(),m=read();
	while(m--)add(read(),read());
	int ps=0;
	f[0]=1;
	for(int i=1;i<=n;i++)if(!vis[i]){
		sz=ed=0;
		dfs(i);
		ed>>=1; ed=ed-sz+1;
        for(int i=0;i<=ps;i++)g[i]=f[i],f[i]=0;
		for(int i=0;i<=ps;i++)
			for(int j=0;j<=sz;j+=2)
				(f[i+j]+=1ll*g[i]*C(sz,j)%mod*fpow(2,ed)%mod)%=mod;
        ps+=sz;
	}
	for(int i=0;i<=n;i++)printf("%d\n",f[i]);
	return 0;
}
//  Think twice,code once
```

---

### 题解 9：题解：AT_arc115_d [ARC115D] Odd Degree

- 作者：Comentropy（UID 264360）
- 发布时间：2025-03-27 10:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f03rm892

很有趣的题啊！

我们首先看一个有 $x$ 个点的单个连通块选 $y$ 个的方案数，多个连通块就是一个背包问题了。

考虑判定方案：对于一个钦定了 $k$ 个点的集合……有点困难，我们弱化成一棵树考虑，这是最简单的连通块了。容易发现叶子的特殊性：因为叶子度数为 $1$，所以如果它是一个奇度点，那么就必然不删这一条连向父亲的边；如果是偶度点，则必然删去这条边。如此我们可以从下往上考虑了。此时你可以得到一个不难的树形 DP 做法，不过图上又怎么处理呢？感觉还不够。

我们得考虑刻画刚刚的过程并把它扩展到图上。一个更容易发现的事实是：无向图度数和是偶数，$k$ 如果是奇数，显然就不存在合法方案。所以以下考虑 $k$ 是偶数的方案。上面的删边的过程还是太复杂了，因为父亲还要知道自己儿子删没删对吧。这个信息不难上传，所以考虑一个刻画：一个点的权值定义为：$a_u=[deg_u \bmod 2 =1]\oplus [deg'_u\bmod 2=1]$，其中 $deg'$ 就是它最后的度数了（也就是我们钦定的奇偶性），$deg_u$ 表示当前的奇偶性（判定过程中的）。于是我们仍然从叶子向上考虑，有如下过程：

- 如果当前 $a_u=1$，则删掉这条边，把父亲的权值异或上 $1$。（注意度数改变带来的影响）
- 如果当前 $a_u=0$，则必然不删这条边（把父亲的权值异或上 $0$。

二者可以合成一句话：把儿子的权值传给父亲（异或），然后抛开子树考虑。如果说最终根的权值 $a_u=0$，则说明合法了！而我们知道的是，由于 $k\bmod 2=0$，而且 $\sum deg_i=0$，所以说：
$$
a_{rt}=\sum_v{a_v}=\sum_v{[deg_u'\bmod 2=1]}\oplus\sum{[deg_u\bmod=1]}=0
$$

后面两个式子显然都是偶数。

于是我们知道了从一棵 $x$ 个点的树上选择 $k$ 个点的方案数是 $\binom{x}{k}$。

其实这个结论是意外之喜，因为我们不需要这个结论，顺着做也能把这个题做出来。

考虑非树边的影响。一个已经确定的钦定最终奇偶性的方案，结合每条非树边是否选择的方案，对应于一个钦定最终奇偶性的方案。我们仍然不太好考虑这个过程，不过有了上面那个刻画，其实双射是显然的——
1. 首先在树上一个 $a_u$ 和钦定的奇偶性双射是简单的；
2. 加入一条非树边 $(u,v)$ 就把上面的 $a_u$ 和 $a_v$ 都异或上了 $1$ 再进行判定。注意这里更改的是度数而不是原先钦定的奇偶性；
3. 而此时 $a$ 的异或和没有变化，这说明我们仍然保证了方案的正确性，也就是——如果有 $X$ 个合法的 $a$（或者说钦定奇偶性的方案）存在，那么整体就有 $2^{m-(x-1)}X$ 种方案。

于是随便做做就好了，不管是直接树形 DP 还是用组合数都可以转成一个背包的形式，复杂度是 $O(\sum sz_i\cdot k)=O(nk)$ 的。

---

### 题解 10：【玫瑰】【玫瑰】

- 作者：WeWantToRun（UID 224129）
- 发布时间：2024-08-23 16:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dxv4mssc

感觉非常牛。

手玩一下可以发现，对于一棵树，任意一个包含偶数个点的点集对应唯一一种选边的方式。对于基环树，显然会有两种。容易推出对于 $n$ 个点 $m$ 条边的树，每个点集均有 $2^{m-n+1}$ 种选边方式。

然后对于多个联通块的情况就当一个分组背包计数即可。时间复杂度 $O(n^2)$。

---

### 题解 11：ARC115D

- 作者：panyanppyy（UID 262322）
- 发布时间：2022-11-09 17:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/o5jx4qcp

vp 题。

## Problem
给你一个 $n$ 个点，$m$ 条无向边的图，求它的奇数度数点数为 $k$ 的生成子图的个数，$k\in[0,n]$。

$1 \le n,m\le 5000$
## Solution
题解都是组合数，可是我不会。

考虑 $\mathcal O(n^2)$。

考虑树怎么做。

$f_{i,j,0/1}$ 表示 $i$ 子树内有 $j$ 个奇数度数点，当前点的度数的奇偶性的方案数。

然后直接树上背包就行了。

然后拓展到图上，你发现唯一不同的就是出现了环，考虑一下环的贡献。

发现环只对一条边有影响，也就是两个点，然后直接乘上一个 $2^\texttt{返祖边数}$ 就行了。

## Code
```cpp
#include<bits/stdc++.h>
#define ll long long
#define ri register
#define all(x) (x).begin(),(x).end()
using namespace std;
template<typename T_>void operator+=(vector<T_>&x,const T_&y){x.push_back(y);}
const int N=5007,p=998244353;
int n,m,a[N],ta[N],f[N][N][2],tf[N][2],sz[N],c;
vector<int>e[N];
bool vis[N];
void dfs(int u,int rt){
	sz[u]=1,f[u][0][0]=1,vis[u]=1;
	for(int v:e[u])if(v^rt){
		if(vis[v]){c++;continue;}
		dfs(v,u);
		memset(tf,0,sizeof(tf));
		for(int g:{0,1})for(int fu:{0,1})for(int fv:{0,1})
			for(int i=fu;i<=sz[u];i++)
				for(int j=fv;j<=sz[v];j++)
				(tf[i+j-fu-fv+(fu^g)+(fv^g)][fu^g]+=1ll*f[u][i][fu]*f[v][j][fv]%p)%=p;
		sz[u]+=sz[v];
		memcpy(f[u],tf,sizeof(f[u]));
	}
}
int qp(int x,int o){
	int res=1;
	while(o){
		if(o&1)res=1ll*res*x%p;
		o>>=1,x=1ll*x*x%p;
	}
	return res;
}
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	a[0]=1;
	for(int i=1,x,y;i<=m;i++)cin>>x>>y,e[x]+=y,e[y]+=x;
	for(int i=1;i<=n;i++)if(!vis[i]){
		dfs(i,0);
		memset(ta,0,sizeof(ta));
		for(int x=0;x<=sz[0];x++)
			for(int y=0;y<=sz[i];y++)if(x+y<=n)
				for(int z:{0,1})(ta[x+y]+=1ll*a[x]*f[i][y][z]%p)%=p;
		memcpy(a,ta,sizeof(a)),sz[0]+=sz[i];
	}
	c=qp(2,c/2);
	for(int i=0;i<=n;i++)cout<<1ll*a[i]*c%p<<'\n';
	return 0;
}

```

---

### 题解 12：题解：AT_arc115_d [ARC115D] Odd Degree

- 作者：流水行船CCD（UID 377153）
- 发布时间：2025-02-19 14:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5ghwim0h

目前使用组合数的题解都没有给出严格证明。

> 引理：一个有 $n$ 个点的树，选出一个生成子图，且这个子图有 $k$ 个奇度点的方案共有 $[k \bmod2=0]\Large\binom{n}{k}$ 种。
>
> 证明：首先任意图上所有点度数和均为 $2m$，是偶数，所以一定有偶数个奇度点。对于 $k$ 为偶数的情况，我们先在这颗树上任意的去选 $k$ 个点作为奇度点，方案为 $\Large\binom{n}{k}$。
>
> 因此现在只需要证明对于任意一种选择 $k$ 个点作为奇度点的方案都有一个一一对应的生成子图即可。首先，从叶子开始删边，若叶子是奇度点，父亲边删掉，否则不删。从下往上删，到了一个点，它儿子边的删边情况已经确定，如叶子一样去决策父亲边是否删除即可，每条边删除情况唯一。现在只有一个问题：根节点没有父亲边，万一根节点不合法呢？不放令奇度点的权值为 $1$，偶度点的权值为 $0$，分讨：
>
> ![](https://cdn.luogu.com.cn/upload/image_hosting/745qrbxj.png)
>
> 发现操作一次总权值要么 $+2$，要么 $-2$，要么不变，而总权值最开始是偶数，所以当最后只剩根节点的时候，总权值一定是偶数，即根节点最后的权值一定是 $0$，一定合法！


有了这个引理就简单了，若一个连通块不是树，非树边可以任意选择，此时树边删边情况仍然唯一且合法（证明和上面类似，略），总方案为 $2^{m-n+1}\binom{n}{k}$，连通块之间做个背包就可以了。

---

