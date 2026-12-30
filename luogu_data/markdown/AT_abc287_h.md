# AT_abc287_h [ABC287Ex] Directed Graph and Query

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：4500 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc287_h

## 题目描述

有一个包含 $N$ 个顶点、$M$ 条边的有向图。顶点编号为 $1$ 到 $N$，第 $i$ 条有向边从顶点 $a_i$ 指向顶点 $b_i$。

对于该图上的一条路径，其“代价”定义如下：

- 路径上所有顶点（包括起点和终点）编号的最大值。

对于 $x=1,2,\ldots,Q$，请解答以下问题：

- 求从顶点 $s_x$ 到顶点 $t_x$ 的路径的最小代价。如果不存在这样的路径，则输出 $-1$。

注意，输入数据量可能较大，建议使用高效的输入输出方法。

## 输入格式

输入按以下格式从标准输入给出。

> $N$ $M$  
> $a_1$ $b_1$  
> $\vdots$  
> $a_M$ $b_M$  
> $Q$  
> $s_1$ $t_1$  
> $\vdots$  
> $s_Q$ $t_Q$

## 输出格式

输出 $Q$ 行。  
第 $i$ 行输出对应 $x=i$ 的答案。

## 样例

### 样例输入 #1

```text
4 4
1 2
2 3
3 1
4 3
3
1 2
2 1
1 4
```

### 样例输出 #1

```text
2
3
-1
```

## 提示

## 限制条件

- $2 \leq N \leq 2000$
- $0 \leq M \leq N(N-1)$
- $1 \leq a_i, b_i \leq N$
- $a_i \neq b_i$
- 若 $i \neq j$，则 $(a_i, b_i) \neq (a_j, b_j)$
- $1 \leq Q \leq 10^4$
- $1 \leq s_i, t_i \leq N$
- $s_i \neq t_i$
- 所有输入均为整数

## 样例解释 1

对于 $x=1$，可以通过第 1 条边从顶点 $1$ 到顶点 $2$，路径代价为 $2$，这是最小值。  
对于 $x=2$，可以通过第 2 条边从顶点 $2$ 到顶点 $3$，再通过第 3 条边从顶点 $3$ 到顶点 $1$，路径代价为 $3$，这是最小值。  
对于 $x=3$，不存在从顶点 $1$ 到顶点 $4$ 的路径，因此输出 $-1$。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解 ABC287Ex【Directed Graph and Query】

- 作者：rui_er（UID 122461）
- 发布时间：2023-03-06 15:48
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/rnf0dgqw

心情不好，来刷点普及题放松放松。

考虑 Floyd 算法，常规实现中最外层循环枚举的 $k$ 就是路径上经过的点的最大编号（不包括两个端点）。问题等价于：对于每组询问 $(s_i,t_i)$，在 $k$ 取哪个值之后首次连通。

不难想到离线，对于每一个 $k$ 值，在更新完传递闭包之后枚举每个询问，如果符合条件就更新答案即可。另外由于是传递闭包问题，可以使用 bitset 进行优化。

复杂度 $\mathcal O(\frac{n^3}{\omega})$。

```cpp
// Problem: Ex - Directed Graph and Query
// Contest: AtCoder - UNIQUE VISION Programming Contest 2023 New Year (AtCoder Beginner Contest 287)
// URL: https://atcoder.jp/contests/abc287/tasks/abc287_h
// Memory Limit: 1024 MB
// Time Limit: 4500 ms
// 
// Powered by CP Editor (https://cpeditor.org)

//By: OIer rui_er
#include <bits/stdc++.h>
#define rep(x,y,z) for(int x=(y);x<=(z);x++)
#define per(x,y,z) for(int x=(y);x>=(z);x--)
#define debug(format...) fprintf(stderr, format)
#define fileIO(s) do{freopen(s".in","r",stdin);freopen(s".out","w",stdout);}while(false)
#define likely(exp) __builtin_expect(!!(exp), 1)
#define unlikely(exp) __builtin_expect(!!(exp), 0)
using namespace std;
typedef long long ll;

mt19937 rnd(std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::system_clock::now().time_since_epoch()).count());
int randint(int L, int R) {
	uniform_int_distribution<int> dist(L, R);
	return dist(rnd);
}

template<typename T> void chkmin(T& x, T y) {if(x > y) x = y;}
template<typename T> void chkmax(T& x, T y) {if(x < y) x = y;}

const int N = 2e3+5, M = 1e4+5;

int n, m, q, s[M], t[M], ans[M];
bitset<N> e[N];

int main() {
	scanf("%d%d", &n, &m);
	rep(i, 1, m) {
		int u, v;
		scanf("%d%d", &u, &v);
		e[u].set(v);
	}
	scanf("%d", &q);
	rep(i, 1, q) scanf("%d%d", &s[i], &t[i]);
	memset(ans, -1, sizeof(ans));
	rep(k, 1, n) {
		rep(i, 1, n) if(e[i].test(k)) e[i] |= e[k];
		rep(i, 1, q) if(ans[i] == -1 && e[s[i]].test(t[i])) ans[i] = max({s[i], t[i], k});
	}
	rep(i, 1, q) printf("%d\n", ans[i]);
	return 0;
}
```

---

### 题解 2：题解：AT_abc287_h [ABC287Ex] Directed Graph and Query

- 作者：zbl2012（UID 1653348）
- 发布时间：2026-01-01 20:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nj1mwaul

版。
## 题意
其实就是一个类全源最短路，求 $s_x$ 到 $t_x$ 的最小值。
## Solution
考虑 Floyd。

众所周知，Floyd 要从大到小枚举每一个节点转折点的 $k$，而在这个过程中，如果有一组询问的两个端点恰好连通，则说明最大值为当前转折点。

发现是一个传递闭包。

可以先把每组查询存下来，在在跑 Floyd 时再去更新答案。

发现 $O(n^3)$ 跑不过去，故用 bitset 优化到 $O(\frac{n^3}{w})$，在 $4.5s$ 的时限下可以通过。 

## Code
自己写。

---

### 题解 3：AT_abc287_h 题解

- 作者：Furioso_Slient（UID 1426094）
- 发布时间：2025-10-23 19:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/q2587ozv

> ~~关于Floyd,它死了~~  
> 假的

给一篇白痴式分析
### 开题感想

首先开题后，我的第一反应是：这不就是最基本的 Floyd 算法嘛，然后被 $N = 2000$ 爆了。  

此刻，有人会说：全源最短路不是还有一个叫 `Johnson` 的算法么，用那个。  

然后分别被 $O(n^3)$ 和 $O(nm \log m)$ 核爆了。  

### 步入正题  

已知不能使用普通的全源最短路算法通过本题，那我们动用人类智慧，再挖掘一下题目，会发现有一句话很有说法：  

>对于该图上的一条路径，其“代价”定义如下：
> - 路径上所有顶点（包括起点和终点）编号的最大值。

很明显，这个代价的定义是突破口，我们可以假定这个代价就是 $k$（不包括起点 $s$ 和终点 $t$ ）。   

然后我们通过确定一个最小的 $k$ 作为中转点使得两个点之间可以互达，然后将 $\max \{s,t,k\}$ 作为代价就行了。  

此时，代价相关的问题就已经全部解决，也就是我们不需要再考虑如何计算代价了，这看似是废话，但反而说明了一点：我们现在仅需要考虑**连通性问题**了。

此时不难想到通过传递闭包处理连通性问题，加上一个 bitset 优化一下，复杂度刚好可以控制在 $O(\frac{n^3}{w})$。  

但这时候处理查询又是一个问题了，每次都这么查一遍，复杂度劣化为 $O(q \times \frac{n^3}{w})$  依旧超时。  

所以我们依旧使用人类智慧：直接离线，然后在Floyd的时候处理查询。  

最后带着 $O(\frac{n^3}{w} + qn)$ 的复杂度优雅撤离。  

### 代码：  

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 2005,M = 1e4+5,Q = 1e4+5;
bitset<N>e[N];
int s[Q],t[Q],ans[Q];
int main(){
	ios::sync_with_stdio(0);cin.tie(0);
	int n,m,q;cin>>n>>m;
	for(int i=1;i<=m;i++){int x,y;cin>>x>>y;e[x].set(y);}cin>>q;
	for(int i=1;i<=q;i++){cin>>s[i]>>t[i];ans[i] = -1;/*默认不可到达*/}
	for(int k=1;k<=n;k++){
		for(int i=1;i<=n;i++)if(e[i][k])e[i] |= e[k];//O(n^3/w)的传递闭包处理
		//开始处理离线的东西
		for(int i=1;i<=q;i++)if(ans[i] == -1 && e[s[i]][t[i]])ans[i] = max({s[i],t[i],k});
	}
	for(int i=1;i<=q;i++)cout<<ans[i]<<endl;
	return 114514*0*0*0*114514;
}
```

::::info[声明]
本题解的正确性与严谨性借助豆包和 DeepSeek-V3.2-Exp 进行了确认，题解内容为人工手写。   
原代码已经通过了 AT 的相关题目。
::::

---

### 题解 4：AT_abc287_h [ABC287Ex] Directed Graph and Query 题解

- 作者：PizzaYY（UID 581316）
- 发布时间：2024-02-18 19:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sbeubv8s

## 思路

假设对于两个点 $s_i,t_i$，在不考虑路径起点终点的情况下，最小的成本为 $x$，那么只经过编号 $1\sim x$ 的点一定能使 $s_i,t_i$ 联通。所以问题就变成了求满足上述条件的最小的 $x$。

有向图的连通性问题，很容易想到传递闭包。不会的[出门左转](https://www.luogu.com.cn/problem/B3611)。

考虑传递闭包的过程，第一步就是枚举中转点。而如果我们从小到大枚举，刚好枚举了一个前缀，与上面的条件对应。

具体的做法也很简单，先离线。在做传递闭包的过程中，如果枚举中转点 $k$ 之后 $s_i,t_i$ **第一次**联通，那么这个询问的答案就是 $\max(s_i,t_i,k)$。

传递闭包采用 bitset 优化，时间复杂度 $O(\frac {n^3}{\omega}+nq)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

template<typename T> inline void read(T &x)
{
	x = 0;
	T f = 1;char ch = getchar();
	while(ch<'0'||ch>'9')
	{
		if(ch=='-')
		{
			f = -1,ch = getchar();
			break;
		}
		ch = getchar();
	}
	while(ch>='0'&&ch<='9')
		x = (x<<3)+(x<<1)+ch-48,ch = getchar();
	x*=f;
}
template<typename T> inline T read()
{
	T x;read(x);return x;
}
template<typename T> void write(T x)
{
    if(x<0) x = -x,putchar('-');
    if(x>9) write(x/10);
    putchar(x%10+48);
}
template<typename T> inline void writen(T x)
{
    write(x);
    putchar(10);
}
const int N = 2e3+5,M = 1e4+5;
int n,m,s[M],t[M],ans[M],q;
bitset<N> e[N];
signed main()
{
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	read(n),read(m);
	for(int i = 1,u,v;i<=m;i++)
		read(u),read(v),e[u][v] = 1;
	read(q);
	for(int i = 1;i<=q;i++)
		read(s[i]),read(t[i]),ans[i] = -1;
	for(int k = 1;k<=n;k++)
	{
		for(int i = 1;i<=n;i++)
			if(e[i][k]) e[i]|=e[k];
		for(int i = 1;i<=q;i++)
			if(e[s[i]][t[i]]&&ans[i]==-1) ans[i] = max({s[i],t[i],k});
	}
	for(int i = 1;i<=q;i++)
		writen(ans[i]);
	return 0;
}
```

---

### 题解 5：[ABC287Ex] Directed Graph and Query

- 作者：Randiee（UID 461426）
- 发布时间：2023-02-11 21:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/h6r26mv0

## 前言

这道题就是水爆了，哪有什么绿题蓝题紫题难度。

## 题解

考虑 **传递闭包**，使用 `std::bitset` 优化。

我们要找最小的点，所以可以外层枚举 $k = 1 \sim n$。然后将询问离线下来，考虑对于第 $i$ 个询问使得 $s_i,t_i$ 第一个联通的 $k_i$，那么答案就为 $\max\{s_i, t_i, k_i\}$。

然后就没了。

复杂度是 $\mathcal{O}(\frac{n^3}{w} + nq)$。能过。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

int N, M, Q;
bitset<2010> G[2010];
int S[10010], T[10010];
int Ans[10010];

int main() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >> N >> M;
	for (int i = 1; i <= M; i++) {
		static int u, v;
		cin >> u >> v;
		G[u][v] = true;
	} 
	cin >> Q;
	for (int i = 1; i <= Q; i++) {
		cin >> S[i] >> T[i];
	}
	for (int k = 1; k <= N; k++) {
		for (int i = 1; i <= N; i++) {
			if (G[i][k]) {
				G[i] |= G[k];
			}
		}
		for (int i = 1; i <= Q; i++) {
			if (G[S[i]][T[i]] && Ans[i] == 0) {
				Ans[i] = max({S[i], T[i], k});
			}
		}
	}
	for (int i = 1; i <= Q; i++) {
		cout << (Ans[i] == 0 ? -1 : Ans[i]) << endl;
	}
	return 0;
} 
```

---

### 题解 6：题解：AT_abc287_h [ABC287Ex] Directed Graph and Query

- 作者：细数繁星（UID 824363）
- 发布时间：2025-10-31 19:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/36j009zo

> 当时我脑抽了，竟然想到了诈骗机构某年的货车运输。

考虑 floyd 闭包。

因为 $f_{k,i,j}$ 表示经过最大的编号为 $k$，$i \sim j$ 是否联通（Floyd 闭包）。可以利用这个性质完成此题。

但如果预处理出 $f_{k,i,j}$，空间就会飞起来。所以先存储查询，处理到一个 $k$，检查查询是否满足条件，再干掉。这样就是滚动数组和离线化，同时完成了空间优化和时间优化。

时间复杂度：$\mathcal{O\left(\dfrac{n^3}{w}+qn\right)}$。

```cpp
#include <bits/stdc++.h>
#define rty printf("Yes\n");
#define RTY printf("YES\n");
#define rtn printf("No\n");
#define RTN printf("NO\n");
#define rep(v,b,e) for(int v=b;v<=e;v++)
#define repq(v,b,e) for(int v=b;v<e;v++)
#define rrep(v,e,b) for(int v=b;v>=e;v--)
#define rrepq(v,e,b) for(int v=b;v>e;v--)
#define stg string
#define vct vector
using namespace std;

typedef long long ll;
typedef unsigned long long ull;

void solve() {
	
}

int s[10005], t[10005], ans[10005];
bitset<2005> floyd[2005];

main() {
//	int t; cin >> t; while (t--) solve();
ios::sync_with_stdio(0);
cin.tie(0);
cout.tie(0);
	int n, m;
	cin >> n >> m;
	rep(i, 1, m) {
		int u, v;
		cin >> u >> v;
		floyd[u][v] = 1;
	}
	int q;
	cin >> q;
	rep(i, 1, q) {
		cin >> s[i] >> t[i];
		ans[i] = -1;
	}
	rep(k, 1, n) {
		rep(i, 1, n) 
			if (floyd[i][k]) floyd[i] |= floyd[k];
		rep(i, 1, q)
			if (ans[i] == -1 && floyd[s[i]][t[i]])
				ans[i] = max({k, s[i], t[i]});
	}
	rep(i, 1, q)
		cout << ans[i] << '\n';
	return 0;
}

```

---

### 题解 7：题解：AT_abc287_h [ABC287Ex] Directed Graph and Query

- 作者：yhylivedream（UID 778022）
- 发布时间：2025-05-17 12:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6n1nud7v

我们注意到 floyd 处理传递闭包时的状态为 $f_{k,i,j}$ 表示只使用 $1\sim k$ 的点 $i$ 到 $j$ 是否联通，所以我们对于每个询问，找到最小的 $k$ 使得 $f_{k,s_x,t_x}$ 为 $1$ 即可。

但 $n\le 2000$，$O(n^3)$ 过不了，考虑用 bitset 处理即可。

空间有可能会爆，可以离线。

```cpp
#include <bits/stdc++.h>

using namespace std;

const int kMaxN = 2005, kMaxM = 1e5 + 5;

int n, m, q, s[kMaxM], t[kMaxM], ans[kMaxM];
bitset<kMaxN> f[kMaxN];

signed main() {
  cin >> n >> m;
  for (int i = 1, x, y; i <= m; i++) {
    cin >> x >> y;
    f[x].set(y);
  }
  cin >> q;
  for (int i = 1; i <= q; i++) {
    cin >> s[i] >> t[i], ans[i] = -1;
  }
  for (int k = 1; k <= n; k++) {
    for (int i = 1; i <= n; i++) {
      if (f[i][k]) {
        f[i] |= f[k];
      }
    }
    for (int i = 1; i <= q; i++) {
      if (!~ans[i] && f[s[i]][t[i]]) {
        ans[i] = max({s[i], t[i], k});
      }
    }
  }
  for (int i = 1; i <= q; i++) {
    cout << ans[i] << '\n';
  }
}
```

---

### 题解 8：题解：AT_abc287_h [ABC287Ex] Directed Graph and Query

- 作者：cyhyeee（UID 973237）
- 发布时间：2024-08-24 18:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cqvqo6qh

### 前置知识：

`Floyd` 传递闭包。

[点击传送 oi-wiki](https://oi.wiki/graph/shortest-path/#floyd-%E7%AE%97%E6%B3%95)

### 思路

因为要求从点 $s_x$ 到 $t_x$ 最小的点，多次询问，所以每个答案具有传递性，使用传递闭包 + `bitset` 优化。

第一层枚举最大点 $k$，如果点 $i$ 与 $k$ 相通，则更新。对于第一个联通的 $k$，$Ans_i = \max (s_i, t_i, k)$。复杂度为 $\Theta(\frac{n ^ 3}{\omega})$，时限 $4.5$ 秒，可以通过。

### 实现代码

```cpp
#include <bits/stdc++.h>
#define db double
#define all(x) (x).begin(), (x).end()

using namespace std;
bitset<2005> g[2005];
int a[10005], b[10005], ans[20005];
int main() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	int n, m;
	cin >> n >> m;
	for (int i = 0; i < m; i++) {
		int x, y;
		cin >> x >> y;
		g[x][y] = 1;
	}
	int q;
	cin >> q;
	for (int i = 1; i <= q; i++) {
		cin >> a[i] >> b[i];
	}
	for (int k = 1; k <= n; k ++) {
		for (int i = 1; i <= n; i++) {
			if (g[i][k]) {
				g[i] |= g[k];
			}

		}
		for (int i = 1; i <= q; i++) {
			if (g[a[i]][b[i]] && ans[i] == 0) {
				ans[i] = max(max(k, a[i]), b[i]);
			}
		}
	}
	for (int i = 1; i <= q; i++) {
		if (ans[i] == 0) {
			cout << "-1" << endl;
		}
		else {
			cout << ans[i] << endl;
		}
	}
	return 0;
}

```

---

### 题解 9：题解：AT_abc287_h [ABC287Ex] Directed Graph and Query

- 作者：xrtbclx（UID 1099150）
- 发布时间：2024-10-03 16:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6rt8aw8a

#### [题目传送门](https://www.luogu.com.cn/problem/AT_abc287_h)

### 题目描述：
给点一个 $N$ 个点，$M$ 条边的有向图，求从 $s_x$ 到 $t_x$ 的最短路。

### 思路：
由于 $s_x$ 不一定都相等，所以应采用全源最短路（如 Floyd）。由于~~作者只会 Floyd~~，所以本题解着重介绍 Floyd。

### 关于 Floyd:
Floyd 是一种 **$O(n^3)$、不可处理负环的全源最短路算法**。其核心思想就是动态规划，枚举起点、终点和“途经点”，来计算出最短路。
#### Floyd核心代码：

```cpp
for (int k = 1; k <= n; k++)
{
	for (int x = 1; x <= n; x++)
	{
		for (int y = 1; y <= n; y++)
		{
			dis[x][y] = min(dis[x][y], dis[x][k] + dis[k][y]);
		}
	}
}
 
```

---

### 题解 10：ABC287Ex Directed Graph and Query

- 作者：tZEROちゃん（UID 219791）
- 发布时间：2023-01-29 10:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f8em620u

Ex < G < F（确信。

考虑 Floyd。

注意到 Floyd 的最外层循环 $k = 1\dots n$ 是枚举用到 $1\sim k$ 个点。

因此我们直接跑一遍 Floyd，每次跑完一次外层循环就扫一遍询问更新答案。

但你发现这个会超时，用 `bitset` 优化即可。

代码：[提交记录](https://atcoder.jp/contests/abc287/submissions/38437676)。

---

### 题解 11：题解：AT_abc287_h [ABC287Ex] Directed Graph and Query

- 作者：Hoshino_Echo（UID 547238）
- 发布时间：2025-10-28 22:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f16t5389

复习 CSP 的时候看到了这个不错的 trick，来写一篇。

考虑把 floyd 传递并包的 $k$ 挑出来。

你发现当 $k$ 枚举哪的时候只用了 $1 \sim k$ 这些点的边。然后我们再用 bitset去优化。

你发现 $1 \le q \le 10^4$，于是我们可以在统计答案时离线然后用 $nq$ 做。

贴个代码。CSP RP++。

```cpp
#include <bits/stdc++.h>
using namespace std;

bitset<2005>a[2005]; 
int s[10005],t[10005],ans[10005];
int main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	ios::sync_with_stdio(false);
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int x,y;
		cin>>x>>y;
		a[x].set(y);
	}
	int q;
	cin>>q;
	for(int i=1;i<=q;i++) cin>>s[i]>>t[i],ans[i]=-1;
	for(int k=1;k<=n;k++){
		for(int i=1;i<=n;i++){
			if (a[i][k]) a[i]|=a[k];
		}
		for(int i=1;i<=q;i++){
			if (ans[i]==-1&&a[s[i]][t[i]]) ans[i]=max(max(s[i],t[i]),k);
		}
	}
	for(int i=1;i<=q;i++) cout<<ans[i]<<'\n';
	return 0;
}

```

---

### 题解 12：题解：AT_abc287_h [ABC287Ex] Directed Graph and Query

- 作者：yr409892525（UID 1094030）
- 发布时间：2025-08-04 18:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ixnbqfnu

## 题解：AT_abc287_h [ABC287Ex] Directed Graph and Query
首先想到暴力跑全源最短路，时间不允许。              
不妨离线查询。      

当从大到小枚举转折点的过程中，如果有一组询问的两个端点恰好连通，则说明最大值为当前转折点。               

这就变成了传递闭包。             

总时间 $O(\frac{n^3}{w})$。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2005,M=1e4+5;
int n,m,q;
bitset<N> f[N];
struct E{
	int s,t,ans=-1;
}e[M];
int main(){
	cin>>n>>m;
	for(int i=1,x,y;i<=m;i++){
		cin>>x>>y;
		f[x][y]=1;
	}
	cin>>q;
	for(int i=1;i<=q;i++){
		cin>>e[i].s>>e[i].t;
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			if(f[j][i]){
				f[j]|=f[i];
			}
		}
		for(int j=1;j<=q;j++){
			if(e[j].ans==-1 && f[e[j].s][e[j].t]){
				e[j].ans=max(max(e[j].s,e[j].t),i);
			}
		}
	}
	for(int i=1;i<=q;i++){
		cout<<e[i].ans<<"\n";
	}
	return 0;
}
```

---

