# AT_arc028_4 [ARC028D] 注文の多い高橋商店

- 难度：提高+/省选−（difficulty=4）
- 标签：背包 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc028_4

## 题目描述

高桥商店有 $N$ 种商品。现给出每种商品的数量信息，请你求出“选出总共 $M$ 个商品的方法数”。注意，同一种商品之间不作区分。

不过，这样似乎有点太简单了，所以再加上一些小要求。现有 $Q$ 个订单，每个订单由整数 $k$ 和 $x$ 组成。对于每个订单，请你求出“必须恰好选出第 $k_i$ 种商品 $x_i$ 个，且总共选出 $M$ 个商品的方法数”。

## 输入格式

由于约束条件有误，已修正如下：$1\leq Q\leq 100,000$ → $1\leq Q\leq 500,000$（22:15）

输入通过标准输入给出，格式如下：

> $N$ $M$ $Q$ $a_1$ $a_2$ … $a_N$  
> $k_1$ $x_1$  
> $k_2$ $x_2$  
> ⋮  
> $k_Q$ $x_Q$

- 第 $1$ 行包含三个整数，分别表示商品种类数 $N\ (1\leq N\leq 2000)$，要选出的商品总数 $M\ (1\leq M\leq 2000)$，订单数 $Q\ (1\leq Q\leq 500,000)$，以空格分隔。
- 第 $2$ 行包含 $N$ 个空格分隔的整数，表示每种商品的数量信息。其中第 $i$ 个数 $a_i\ (1\leq a_i\leq M)$ 表示第 $i$ 种商品的数量。
- 第 $3$ 行到第 $Q+2$ 行，每行包含两个整数 $k_i\ (1\leq k_i\leq N)$ 和 $x_i\ (1\leq x_i\leq a_{k_i})$，以空格分隔。表示第 $i$ 个订单要求“必须恰好选出第 $k_i$ 种商品 $x_i$ 个，且总共选出 $M$ 个商品的方法数”。

## 输出格式

输出 $Q$ 行。第 $i$ 行输出第 $i$ 个订单的答案，对 $1,000,000,007\ (10^9+7)$ 取模。

## 样例

### 样例输入 #1

```text
3 5 2
3 2 2
1 3
1 0
```

### 样例输出 #1

```text
3
0
```

### 样例输入 #2

```text
4 7 5
1 2 3 4
4 0
3 2
2 1
1 1
1 0
```

### 样例输出 #2

```text
0
5
5
9
6
```

## 提示

## 部分分

本题设有部分分。

- 若能通过所有满足 $N\leq 100,\ M\leq 100,\ Q\leq 100$ 的测试点，可得 $10$ 分。
- 若能通过所有满足 $N\leq 100,\ M\leq 100$ 的测试点，可再得 $20$ 分。
- 若能通过所有满足 $Q\leq 1000$ 的测试点，可再得 $50$ 分。

## 样例说明 1

第 $1$ 个订单要求“必须恰好选出第 $1$ 种商品 $3$ 个，且总共选出 $5$ 个商品的方法数”，这样的选法有以下 $3$ 种：

- 第 $1$ 种商品选 $3$ 个，第 $2$ 种商品选 $2$ 个，第 $3$ 种商品选 $0$ 个。
- 第 $1$ 种商品选 $3$ 个，第 $2$ 种商品选 $1$ 个，第 $3$ 种商品选 $1$ 个。
- 第 $1$ 种商品选 $3$ 个，第 $2$ 种商品选 $0$ 个，第 $3$ 种商品选 $2$ 个。

第 $2$ 个订单要求从第 $2$ 种和第 $3$ 种商品中总共选出 $5$ 个商品，但商品数量不足，因此没有可行方案，应输出 $0$。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_arc028_4 [ARC028D] 注文の多い高橋商店

- 作者：Arghariza（UID 306573）
- 发布时间：2024-09-15 19:34
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/zr39wwkz

建议降绿捏。

很显然题目让我们求：

$$[z^{m-k}]\prod\limits_{i\neq k}\frac{1-z^{a_i+1}}{1-z}$$

然后我们知道一个多项式乘 $(1-z^x)$ 就是：

```cpp
for (int i = m; i >= x; i--) (h[i] += P - h[i - x]) %= P;
```

同理，多项式乘 $(1-z^x)^{-1}$ 就是逆变换：

```cpp
for (int i = x; i <= m; i++) (h[i] += h[i - x]) %= P;
```

所以我们预处理出所有 $(1-z^{a_i+1})(1-z)^{-1}$ 的乘积，然后再对每个 $i$ 给这个积乘一遍 $(1-z)(1-z^{a_i+1})^{-1}$ 就能得到 $k=i$ 的答案了。

复杂度 $O(nm+q)$。

```cpp
#include <bits/stdc++.h>
#define eb emplace_back
#define mt make_tuple
#define mp make_pair
#define fi first
#define se second

using namespace std;
typedef long long ll;
typedef pair<int, int> pi;
bool Mbe;

const int N = 2e3 + 5;
const int P = 1e9 + 7;

int n, m, q;
int a[N], f[N][N], h[N];

void ins(int x) {
	for (int i = m; i >= x; i--)
		(h[i] += P - h[i - x]) %= P;
}

void del(int x) {
	for (int i = x; i <= m; i++)
		(h[i] += h[i - x]) %= P;
}

void solve() {
	cin >> n >> m >> q, h[0] = 1;
	for (int i = 1; i <= n; i++) cin >> a[i], ins(a[i] + 1), del(1);
	for (int i = 1; i <= n; i++) {
		del(a[i] + 1), ins(1);
		memcpy(f[i], h, sizeof(int) * (m + 1));
		ins(a[i] + 1), del(1);
	}
	while (q--) {
		int k, p; cin >> k >> p;
		cout << f[k][m - p] << '\n';
	}
}

bool Med;
int main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cerr << (&Mbe - &Med) / 1048576.0 << " MB\n";
	#ifdef FILE
		freopen(".in", "r", stdin);
		freopen(".out", "w", stdout);
	#endif
	int T = 1;
	// cin >> T;
	while (T--) solve();
	cerr << (int)(1e3 * clock() / CLOCKS_PER_SEC) << " ms\n";
	return 0;
}
```

---

### 题解 2：你说得对但是这个是 2023.1.25 写的

- 作者：SFlyAer（UID 489890）
- 发布时间：2024-05-05 15:53
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/xkrjlx0a

### 方法 $1$

我们可以每一次询问单独做一个 dp。设计 $dp_{i,j}$ 为到了第 $i$ 种商品，已经选了 $j$ 个的方案数。转移为 $\displaystyle dp_{i,j}=\sum^{j}_{k=\max(0,j-a_i)} dp_{i-1,k}$。保存前缀和，更新的时候就可以 $O(1)$。总复杂度 $O(NMQ)$。

期望得分 $10\%$。

### 方法 $2$

发现如果 $x_i$ 不会对答案做贡献，可以预处理，枚举每一个 $i\le N$，对于每一个除了 $i$ 的做 dp。这样时间复杂度 $O(N^2M)$。

期望得分 $30\%$。

### 方法 $3$

发现每一次都重新计算一遍非常的麻烦，也很费时。

其实第 $i$ 次也就是 $i$ 影响了，那么 $0\sim i$ 以及 $i+1\sim N$ 其实是不需要重新计算的。这样维护两个 dp，一个前缀，一个后缀就可以了，每一次询问 $O(M)$，总时间复杂度 $O(QM+NM)$。

期望得分 $80\%$。

### 方法 $4$

我们先用 「方法 $1$」里的 dp 计算一次，设答案数组为 $dp$。

定义 $ans_{i,j}$ 为除了第 $i$ 种选 $j$ 个的方法数。很容易发现每一次询问要求的就是 $ans_{k_i,m-x_i}$。

$ans$ 数组的转移为：$ans_{i,j}=dp_{n,j}-\displaystyle \sum^{j-1}_{k=\max(0,j-a_i)} ans_{i,k}$。这个式子很好理解。$dp_{n,j}$ 多考虑了一些方案，就是选取了一些第 $i$ 种的，这些需要减去。假设选了 $k$ 个第 $i$ 种，那么就还要选 $j-k$ 个不是第 $i$ 种的，也就是 $ans_{i,j-k}$，于是就有了 $\displaystyle \sum^{j-1}_{k=\max(0,j-a_i)} ans_{i,k}$。

上面式子里的 $\displaystyle \sum^{j-1}_{k=\max(0,j-a_i)} ans_{i,k}$ 可以用前缀和处理。复杂度 $O(NM)$。

期望得分 $100\%$。


```cpp
#include <bits/stdc++.h>

using namespace std;

#define dg(x) cout<<#x<<"="<<x<<endl

using ll = long long;

const int N = 2e3+3;
const int mod = 1e9+7;

ll n,m,q,a[N];
ll dp[N][N],ans[N][N],pre[N];

ll cal(int i){
	if (i<0){
		return 0;
	}
	return pre[i];
}

void precalc(){
	dp[0][0]=1;
	for (int i=0; i<=m; i++){
		pre[i]=1;
	}
	for (int i=1; i<=n; i++){
		for (int j=0; j<=m; j++){
			dp[i][j]=pre[j]-cal(j-a[i]-1);
			dp[i][j]=(dp[i][j]+mod)%mod;
		}
		pre[0]=dp[i][0];
		for (int j=1; j<=m; j++){
			pre[j]=pre[j-1]+dp[i][j];
			pre[j]%=mod;
		}
	}
}

void anscalc(){
	for (int i=1; i<=n; i++){
		for (int j=0; j<=m; j++){
			pre[j]=0;
		}
		ans[i][0]=pre[0]=1;
		for (int j=1; j<=m; j++){
			ll interval_sum=(pre[j-1]-cal(j-a[i]-1)+mod)%mod;
			ans[i][j]=(dp[n][j]-interval_sum+mod)%mod;
			pre[j]=pre[j-1]+ans[i][j];
			pre[j]%=mod;
		}
	}
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);

	cin>>n>>m>>q;
	for (int i=1; i<=n; i++){
		cin>>a[i];
	}
	precalc();
	anscalc();
	while (q--){
		int k,x;
		cin>>k>>x;
		cout<<ans[k][m-x]<<endl;
	}
	return 0;
}
```

---

### 题解 3：Never gonna run around and desert you

- 作者：RedLycoris（UID 226760）
- 发布时间：2023-01-31 17:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vqnuf0az

[link](https://www.luogu.com.cn/problem/AT_arc028_4)

题目大意：

给定 $n$，$m$。有 $n$ 种商品，编号从 $1$ 到 $n$，第 $i$ 种商品最多能拿 $a_i$ 个。

共 $q$ 次询问。每次询问给定 $k$，$x$，求第 $k$ 种商品 **恰好** 拿走 $x$ 个的前提下，在 $n$ 种商品中一共拿走 $m$ 个商品的方案数。两种方案不同当且仅当存在一种商品在二方案中被拿走的个数不同。输出答案对 $10^9+7$ 取模的结果。

- $1 \leq n,m,a_i \leq 2\times 10^3$

- $1\leq k\leq n$

- $1\leq x\leq a_k$

部分分是 $1 \le n,m,q \le 100$ 和 $1 \le n,m \le 100$。

题解：

部分分是基础 $dp$。

令 $dp_{i,j}$ 表示考虑到第 $i$ 种物品，当前已经选了$j$ 个时的方案数。转移为 $dp_{i+1,j}=\sum\limits_{\max(0,j-a_i)}^{j} dp_{i,j}$。

然后每次询问暴力求一遍 dp，可以拿到第一个部分分。

然后我们可以发现第二个部分分中 $n$ 小 $q$ 大，就可以考虑预处理出所有询问要恰好拿走的商品 id 做最后一个物品的 dp 数组（很容易发现这些商品之间的顺序无关紧要），就可以了。预处理复杂度 $O(n^2m)$。

正解还是要看到这个商品之间的顺序无关紧要。

再观察这个转移式子，$dp_{i+1,j}=\sum\limits_{\max(0,j-a_i)}^{j} dp_{i,j}$。

考虑反过来由 $dp_{i+1}$ 推向 $dp_{i}$，会有什么效果？

$dp_{i,j}$ 相当于 $dp_{i+1,j}-dp_{i+1,j-1}$ 再加上 $dp_{i,j-a_{i}-1}$（如果 $j \ge a_{i}+1$）。

再根据商品之间无关紧要，$dp_{n+1}$ 这个数组为考虑完全部的 $n$ 个物品之后得到的 dp 值，前面商品的顺序再怎么换也不会影响到它，所以我们可以枚举假设最后一个选的是 $i$ 号物品，$O(m)$ 的倒推即可。总时间复杂度 $O(nm+q)$。

---

Code:

```cpp
#include<bits/stdc++.h>
using namespace std;
const int mxn=2005;
const int md=1000000007;
inline void add(int&x,int y){
	x+=y;
	if(x>=md)x-=md;
}
inline void del(int&x,int y){
	x-=y;
	if(x<0)x+=md;
}
int n,m,q,a[mxn],f[mxn][mxn],g[mxn][mxn];
int main(){
	ios_base::sync_with_stdio(false);
	cin>>n>>m>>q;for(int i=1;i<=n;++i)cin>>a[i];
	f[1][0]=1;
	for(int i=1;i<=n;++i){
		int t=0;
		for(int j=0;j<=m*2;++j){
			add(t,f[i][j]);
			if(j>a[i])del(t,f[i][j-a[i]-1]);
			f[i+1][j]=t;
		}
	}
	for(int i=1;i<=n;++i){
		g[i][0]=1;
		for(int j=1;j<=m;++j){
			g[i][j]=(f[n+1][j]-f[n+1][j-1]+md)%md;
			if(j>a[i])add(g[i][j],g[i][j-a[i]-1]);
		}
	}
	for(;q--;){
		int x,k;cin>>x>>k;
		if(k>m)cout<<0<<'\n';
		else cout<<g[x][m-k]<<'\n';
	}
}
```

---

