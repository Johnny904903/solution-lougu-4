# AT_agc049_a [AGC049A] Erasing Vertices

- 难度：提高+/省选−（difficulty=5）
- 标签：概率论, 期望
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc049_a

## 题目描述

有一个包含 $N$ 个顶点、编号为 $1$ 到 $N$ 的有向图。该图的边由 $N$ 个长度为 $N$ 的字符串 $S_1,S_2,\ldots,S_N$ 表示。具体来说，如果存在一条从顶点 $i$ 到顶点 $j$ 的有向边，则 $S_{i,j}=$`1`，否则 $S_{i,j}=$`0`。该图中没有自环和重边。

小熊 AtCobear 会重复进行如下操作，直到图为空：

- 从当前尚未被删除的顶点中，等概率随机选择一个顶点（每次选择相互独立）。然后，删除该顶点以及从该顶点出发通过若干条边能够到达的所有顶点。与被删除顶点相连的所有边也会被删除。

请计算完成所有操作所需的操作次数的期望值。

## 输入格式

输入通过标准输入按以下格式给出：

> $N$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

输出操作次数的期望值。如果你的答案的绝对误差或相对误差不超过 $10^{-9}$，则视为正确。

## 样例

### 样例输入 #1

```text
3
010
001
010
```

### 样例输出 #1

```text
1.66666666666666666667
```

### 样例输入 #2

```text
3
000
000
000
```

### 样例输出 #2

```text
3.00000000000000000000
```

### 样例输入 #3

```text
3
011
101
110
```

### 样例输出 #3

```text
1.00000000000000000000
```

## 提示

## 限制条件

- $1\leq N\leq 100$
- $S_i$ 是由 `0` 和 `1` 组成的长度为 $N$ 的字符串。
- $S_{i,i}=$`0`

## 样例解释 1

有以下 $3$ 种等概率发生的情形：

- 第一次操作选择顶点 $1$，顶点 $1,2,3$ 被删除。图为空，操作结束。
- 第一次操作选择顶点 $2$，顶点 $2,3$ 被删除。第二次操作选择顶点 $1$，顶点 $1$ 被删除。图为空，操作结束。
- 第一次操作选择顶点 $3$，顶点 $2,3$ 被删除。第二次操作选择顶点 $1$，顶点 $1$ 被删除。图为空，操作结束。

因此，操作次数的期望值为 $(1+2+2)/3=5/3$。

## 样例解释 2

一定会进行 $3$ 次操作。

## 样例解释 3

一定会进行 $1$ 次操作。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：[AGC049A] Erasing Vertices 题解

- 作者：童年的小翼龙（UID 522885）
- 发布时间：2023-04-24 11:43
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/musdvyz4

对于任意的一个点 $i$，若它被选，就会对答案产生 $1$ 的贡献；若它不被选，就不会对答案产生贡献。所以我们就能把答案转化为 $\sum_{i=1}^n p_i$，其中 $p_i$ 是 $i$ 被选中的概率。

考虑如何计算 $p_i$。对于 $\forall i$，由于它最后一定会被删除，所以要么 $i$ 被选，要么一个能到达 $i$ 的点被选。那么对于那些不能够到达 $i$ 的点，它们与 $i$ 被选的概率就没有关系了。由于一个点只能被删除一次，所以若任意一个能到达 $i$ 的点被选，$i$ 就不能被选了。所以 $p_i=\frac{1}{num}$，其中 $num$ 是能够到达 $i$ 的点的个数（包括 $i$）。

我们可以先在 ```bitset``` 的优化下处理每个点能够到达的点，然后对于每一个点枚举并计算能够到达它的点，就可以算出 $p_i$，进而算出最终答案 $\sum_{i=1}^np_i$。这样总的时间复杂度为 $O(\frac{n^3}{w})$，跑得飞快，目前还是最优解 rk1，见 [评测记录](https://www.luogu.com.cn/record/108810423)。

对于 [CF280C](https://www.luogu.com.cn/problem/CF280C) 这道题，只要把上述 $num$ 的定义改为当前点祖先的个数就行了。

AC Code:  

```cpp
#include <bits/stdc++.h>
using namespace std;
namespace Slongod{
const int N = 107;
bitset <N> g[N];
int n; long double ans; 
int main()
{
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= n; j++)
        {
            char c; cin >> c;
            g[i][j] = c - '0';
        }
        g[i][i] = 1;
    }
    for (int i = 1; i <= n; i++)
    {
        for (int j = 1; j <= n; j++)
        {
            if (g[j][i])
                g[j] |= g[i];
        }
    }
    for (int i = 1; i <= n; i++)
    {
        int sz = 0;
        for (int j = 1; j <= n; j++)
        {
            if (g[j][i])
                sz++;
        }
        ans = ans + 1.0 / sz;
    }
    cout << fixed << setprecision(14) << ans << '\n';
    return 0;
}
}int main()
{
    ios :: sync_with_stdio(0);
    cin.tie(0) , cout.tie(0);
    return Slongod :: main();
}
```

---

### 题解 2：AGC049A Erasing Vertices

- 作者：WilliamFranklin（UID 330901）
- 发布时间：2024-02-23 23:23
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ucu5ymvs

竟然抢到了一个最优解。

### 主要思路

考虑把操作次数拆到每一个点上，利用期望的线性性质，分别计算每个点对答案的贡献。

其实可以将一次操作不用真的看作删点，而是每一次选择一个点染成红色，然后把它所能到达的点中尚未染色的点染成蓝色。

记变量 $X_u$ 表示 $u$ 是否染成了红色，那么：

$$E\left(\sum X_u\right) = \sum E\left(X_u\right)$$

记 $S_u$ 表示 $u$ 和能到达 $u$ 的点的集合，当只有 $S_u$ 中的点被染色时 $u$ 才会被染色，所以 $X_u = 1$ 当且仅当 $u$ 是 $S_u$ 中第一个被选中的，概率就是 $\frac{1}{|S_u|}$。

对于求 $S_u$，直接用传递闭包即可。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define x first
#define y second
#define mp(Tx, Ty) make_pair(Tx, Ty)
#define For(Ti, Ta, Tb) for(auto Ti = (Ta); Ti <= (Tb); Ti++)
#define Dec(Ti, Ta, Tb) for(auto Ti = (Ta); Ti >= (Tb); Ti--)
#define debug(...) fprintf(stderr, __VA_ARGS__)
#define range(Tx) begin(Tx),end(Tx)
const int N = 105;
bitset<N> b[N];
int n;
vector<int> G[N];
int main() {
	cin.tie(nullptr)->sync_with_stdio(false);
	cin >> n;
	For(i, 1, n) {
		string s;
		cin >> s;
		b[i][i] = 1;
		For(j, 0, n - 1) {
			if (s[j] == '1') {
				b[i][j + 1] = 1;
			}
		}
	}
	For(i, 1, n) {
		For(j, 1, n) {
			if (b[j][i]) b[j] |= b[i];
		}
	}
	long double ans = 0;
	For(i, 1, n) {
		long double now = 0;
		For(j, 1, n) if (b[j][i]) now++;
		ans += 1.0000000000 / now;
	}
	printf("%.10Lf", ans);
	return 0;
} 
```

### 谢谢观看

---

### 题解 3：题解：AT_agc049_a [AGC049A] Erasing Vertices

- 作者：highkj（UID 381053）
- 发布时间：2024-08-26 11:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sj49kyj5

# 思路
发现对于一个点如果选了它那么一定会对答案有 $1$ 的贡献，而如果选了能直接到达它的点那么它就不能对答案有贡献了所以我们设 $cnt_i$ 为能直接到达第 $i$ 个点的数量，而答案就是 $\sum 1\div (cnt_i+1)$ 因为要加上自己，这个直接对于每一个点去暴力搜索即可，时间复杂度 $O(n^2)$ 跑得飞快。
# 代码
```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
#include <ext/rope>
using namespace __gnu_pbds;
using namespace std;
#define pb push_back
#define rep(i,x,y) for(register int i=x;i<=y;i++)
#define rep1(i,x,y) for(register int i=x;i>=y;--i)
#define in(x) scanf("%lld",&x)
#define int long long
#define fire signed
#define il inline
il void print(int x) {
	if(x<0) putchar('-'),x=-x;
	if(x>=10) print(x/10);
	putchar(x%10+'0');
}
int T=1;
int n;
const int N=110;
string s[N];
int cnt[N];
vector<int>v[N];
double res;
int vis[N];
void dfs(int x) {
	vis[x]=1;
	cnt[x]++;
	for(auto to:v[x]) {
		if(vis[to]) continue;
		dfs(to);
	}
}
void solve() {
	in(n);
	rep(i,1,n) cin>>s[i],s[i]=" "+s[i];
	rep(i,1,n) rep(j,1,n) if(s[i][j]=='1') v[i].pb(j);
	rep(i,1,n) {
		rep(j,1,n) vis[j]=false;
		dfs(i);
	}
	rep(i,1,n) res+=1.0/cnt[i];
	printf("%.9lf",res);
}
fire main() {
	while(T--) {
		solve();
	}
	return false;
}
```

---

### 题解 4：题解：AT_agc049_a [AGC049A] Erasing Vertices

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-12-07 15:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ntdp22v8

宝宝题。

考虑当一个点什么时候会有贡献，假如说集合 $S_i$ 表示能到达 $i$ 的点的集合，其中包括 $i$，不难发现如果 $i$ 有贡献，那么 $i$ 一定是 $S_i$ 中最先被删掉的点，概率为 $\frac 1 {|S_i|}$。实现考虑 dfs 暴力扫求出所有的 $|S_i|$，然后答案就是 $\sum_{i = 1} ^ n \frac 1 {|S_i|}$。做完了。

[code](https://atcoder.jp/contests/agc049/submissions/81345260)

---

### 题解 5：AGC049A Erasing Vertices

- 作者：Safari小莫（UID 820807）
- 发布时间：2024-02-23 11:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/eoa1nplr

提供一种感性理解做法。

由于如果 $i$ 被选，则会对答案产生 $1$ 的贡献。

我们要求的就是 $i$ 被选的概率。

记能到达 $i$ 的点数量为 $w_i$，则 $i$ 选的概率为 $\dfrac{1}{w_i}$，这是显然的。

做一遍传递闭包即可。

[Code](https://netcut.cn/p/87060948ef1f2f6f)

---

### 题解 6：AGC049A 题解

- 作者：RyanLi（UID 716556）
- 发布时间：2024-05-06 16:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/l1kawgaz

传送门：洛谷 [[AGC049A] Erasing Vertices](https://www.luogu.com.cn/problem/AT_agc049_a) | AtCoder [A - Erasing Vertices](https://atcoder.jp/contests/agc049/tasks/agc049_a)

更佳的阅读体验：[AGC049A 题解](https://blog.ryanli.top/index.php/archives/53/)

---

**简要题意**：$n$ 个点的简单有向图。重复等概率随机选定一个还未删除的点，删除它和它能到达的点，直到图中没有任何未被删除的点。求期望进行多少次操作后会把图删完。

首先来考虑每个点被删掉的概率。

对于 $x$ 还未被删除时的任意一次操作，如果随到了 $x$，则 $x$ 被选中，如果随到了能到达 $x$ 的其它点，则 $x$ 不可能被选中，否则继续选点。由此过程可知，设 $f_x$ 为能到达 $x$ 的点数（包括 $x$ 本身），则 $x$ 被选中的概率为 $\dfrac{1}{f_x}$ 。

我们知道，期望是线性函数。因此，直接暴力计算出每个点的 $f_i$，答案即为 $\sum \limits_{i = 1}^{n} f_i$。

``` cpp
#include <iostream>
#include <bitset>
using namespace std;

const int N = 110;
int n, f[N];
char c;
bitset<N> g[N], vis;
double ans;

void dfs(int u) {
    if (vis[u]) return;
    ++f[u], vis.set(u);
    for (int i = 1; i <= n; ++i) if (g[u][i]) dfs(i);
}

int main() {
    cin.tie(nullptr);
    ios::sync_with_stdio(false);
    cin >> n;
    for (int i = 1; i <= n; ++i)
        for (int j = 1; j <= n; ++j) cin >> c, g[i].set(j, c == '1');
    for (int i = 1; i <= n; ++i) vis.reset(), dfs(i);
    for (int i = 1; i <= n; ++i) ans += 1.0 / f[i];
    cout.precision(12);
    cout << fixed << ans << '\n';
    return 0;
}
```

---

### 题解 7：AT_agc049_a 题解

- 作者：gdf_yhm（UID 754153）
- 发布时间：2023-04-04 14:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ffpokb7x

[AT_agc049_a](https://www.luogu.com.cn/problem/AT_agc049_a)

[Erasing Vertices](https://atcoder.jp/contests/agc049/tasks/agc049_a)

### 思路

期望。

与 [CF280C](https://www.luogu.com.cn/problem/CF280C) 相似的思路。

每个点最多被做一次，或者被其他点影响。设 $f_i$ 表示 $i$ 是否被选，为 $0$ 或 $1$。答案为 $E[\sum f_i]$，即 $\sum f_i$ 的期望。

$$ans=E[\sum f_i]=\sum E[f_i]=\sum p_i$$

所以答案为每个点被选的概率的和。

能影响点 $i$ 使其不被选的点，是那些能到达 $i$ 的点，如果在 $i$ 之前被选，那么 $i$ 就不用选了。所以设 $siz$ 为能影响点 $i$ 的点数（包括自己），则 $p_i=\frac{1}{siz}$ 。

$n\leq100$ ，用 flody 看一个点能去哪些点。

### code

```cpp
#include<bits/stdc++.h>
#define int long long
#define mod 1000000007
using namespace std;
const int maxn=110;
const int inf=2e9;

double n,ans,siz;
char c[maxn];
int e[maxn][maxn];
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>c+1;
		for(int j=1;j<=n;j++)e[j][i]=c[j]-'0';
	}
	for(int i=1;i<=n;i++)e[i][i]=1;
	for(int k=1;k<=n;k++){
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				if(e[i][k]&&e[k][j])e[i][j]=1;
			}
		}
	}
//	for(int i=1;i<=n;i++){
//		for(int j=1;j<=n;j++)cout<<e[i][j]<<" ";
//		cout<<"\n";
//	}
	for(int i=1;i<=n;i++){
		siz=0;
		for(int j=1;j<=n;j++){
			if(e[i][j])++siz;
		}
		ans+=1.0/siz;
//		cout<<ans<<" "<<siz<<"\n";
	}
	printf("%.10lf",ans);
}

```

---

### 题解 8：AT_agc049_a [AGC049A] Erasing Vertices

- 作者：无钩七不改名（UID 511609）
- 发布时间：2023-09-08 16:33
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/at93ocup

先对于每个点 $i$ 求出可以到达它的节点的数量 $c_i$（包括自己本身）。使用 $n$ 次 dfs，对于每个点能到达的点 $v$ 增加 $c_v$。

那么答案便是 $\sum \frac{1}{c_i}$。因为每个点只有除了它本身能到达它的其他点没被选中时才可能被选中，此时计入答案。

### 代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=105;

int n,c[N];
bool vis[N];
vector<int> vc[N];
double ans;

int read(){
	int f=1,k=0;
	char c=getchar();
	while(c<'0'||c>'9'){
		if(c=='-')f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9'){
		k=k*10+c-'0';
		c=getchar();
	}
	return f*k;
}

void dfs(int i){
	if(vis[i])return;
	vis[i]=1;++c[i];
	for(int v:vc[i])dfs(v);
	return;
}

int main(){
//	freopen("F.in","r",stdin);
//	freopen("F.out","w",stdout);
	n=read();
	for(int i(1);i<=n;++i)
		for(int j(1);j<=n;++j){
			char c;scanf(" %c",&c);
			if(c-'0')vc[i].push_back(j);
		}
	for(int i(1);i<=n;++i){
		memset(vis,0,sizeof(vis));
		dfs(i);
	}
	for(int i(1);i<=n;++i)ans=ans+1.0/c[i];
	printf("%.10f",ans);
	return 0;
}
```

---

