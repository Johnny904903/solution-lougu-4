# AT_ndpc2026_i 更新点

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ndpc2026_i

## 题目描述

对于一个长度为 $N$ 的序列 $B = (B_1, B_2, \dots, B_N)$，定义**前缀最大值更新位**和**后缀最大值更新位**如下：

- 如果对于所有 $1 \leq j < i$，都有 $B_j < B_i$，则下标 $i$ 被称为前缀最大值更新位。
- 如果对于所有 $i < j \leq N$，都有 $B_j < B_i$，则下标 $i$ 被称为后缀最大值更新位。

现给定一个长度为 $N$ 的序列 $A = (A_1, A_2, \dots, A_N)$，以及整数 $L$ 和 $R$。

请考虑所有通过重排 $A$ 所得到的序列。对于这些序列，统计恰好存在 $L$ 个前缀最大值更新位且恰好存在 $R$ 个后缀最大值更新位的序列个数。输出答案对 $998244353$ 取模。

如果两个序列在元素顺序上完全相同，则认为它们是同一个序列。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $L$ $R$ $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

输出满足条件的序列个数，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
4 2 1
1 2 3 4
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
10 3 2
6 10 4 1 5 9 8 6 5 1
```

### 样例输出 #2

```text
50424
```

## 提示

### 样例解释 1

共有 $2$ 个满足条件的序列：

- $(3,2,1,4)$
- $(3,1,2,4)$

### 数据范围

- $1 \leq N \leq 400$
- $1 \leq L \leq N$
- $1 \leq R \leq N$
- $1 \leq A_i \leq N$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_ndpc2026_i 更新点

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-05-07 11:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2uv7gz2a

简单题。

我们从大到小枚举元素。假设我们已经放完了 $>i$ 的元素，此时放置 $=i$ 的元素时，对左（右）更新点的贡献就是左（右）端点是不是元素 $i$。枚举左右是不是元素 $i$ 进行转移。

对于转移的方案数，我们就在已经放置完成的点中间插入剩余元素 $i$，使用隔板法即可。注意特殊处理最大的元素。具体细节见代码。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define M 998244353
int cnt[410],c[1010][1010],dp[410][410][410];
int C(int n,int m){
	if (m==0) return 1;//特判
	if (n<=0||m<0) return 0;//特判
	return c[n+m-1][n-1];
} 
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int n,l,r; cin>>n>>l>>r;
	for (int i=1; i<=n; i++){
		int x; cin>>x; cnt[x]++;
	}
	for (int i=0; i<=1000; i++){
		c[i][0]=c[i][i]=1;
		for (int j=1; j<i; j++){
			c[i][j]=(c[i-1][j]+c[i-1][j-1])%M;
		}
	}
	reverse(cnt+1,cnt+n+1);
	dp[0][0][0]=1; int tot=0;
	for (int i=0; i<n; i++){
		tot+=cnt[i];
		for (int j=0; j<n; j++){
			for (int k=0; k<n; k++){
				for (int x=0; x<2; x++){
					for (int y=0; y<2; y++){
						if (tot==0){//特判
							int p=min(cnt[i+1],1ll);
							if (x==p&&y==p) dp[i+1][j+x][k+y]=dp[i][j][k];
						}
						else dp[i+1][j+x][k+y]=(dp[i+1][j+x][k+y]+dp[i][j][k]*C(tot-1+x+y,cnt[i+1]-x-y))%M;
					}
				}
			}
		}
	}
	cout<<dp[n][l][r];
}
 
```

---

### 题解 2：题解：AT_ndpc2026_i 更新点

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-08-30 14:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s0tk1tnc

转自 [Next DP Contest 小记](https://www.luogu.com.cn/article/9gq6cc64)。

与一般的题解不太相同，这是针对有基础选手划分阶段逐步提示的题解。

::::info[类型]

计数 dp。插入法 dp。滚动数组优化 dp。

::::

::::info[观察]

小的数对大的数影响少，考虑从大到小插入。这样只有插在两边有贡献。

::::

::::info[定义]

定义 $f_{i, l, r}$ 表示插入了从大到小的前 $i$ 个数，共有 $l$ 个前缀最大值和 $r$ 个前缀最小值的方案数。

::::

::::info[转移]

要用到第二类插板法。定义 $c(n, m) = \binom{m + n - 1}{n}$。

这里直接给出滚动数组优化后的方程。假设当前数有 $k$ 个：

$\begin{aligned}
g_{j, k} \leftarrow g_{j, k} + f_{j, k} \cdot c(cnt, i - 2), \\
g_{j + 1, k} \leftarrow g_{j + 1, k} + f_{j, k} \cdot c(cnt - 1, i - 1), \\
g_{j, k + 1} \leftarrow g_{j, k + 1} + f_{j, k} \cdot c(cnt - 1, i - 1), \\
g_{j + 1, k + 1} \leftarrow g_{j + 1, k + 1} + f_{j, k} \cdot c(cnt - 2, i).
\end{aligned}
$

转移完用 $g$ 更新 $f$。

（上述公式使用 DeepSeek 根据下文代码改写，特此声明。）

::::

::::info[结果]

$f_{L, R}$。

::::

::::info[参考代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n, L, R, a[405], f[405][405], g[405][405], C[805][805];
const int mod = 998244353;
void ini(int N){
	C[0][0] = C[1][0] = C[1][1] = 1;
	for (int i = 2; i <= N; i++){
		C[i][0] = 1;
		for (int j = 1; j <= i; j++)
			C[i][j] = (C[i - 1][j] + C[i - 1][j - 1]) % mod;
	}
}
int calc(int n, int m){//第二类插板法 
	return C[m + n - 1][n];
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n >> L >> R;
	ini(2 * n);
	for (int i = 1; i <= n; i++)
		cin >> a[i];
	sort(a + 1, a + 1 + n);
	reverse(a + 1, a + 1 + n);
	f[1][1] = 1;
	int p = 1;
	while (p < n && a[p + 1] == a[1])
		p++;
	for (int i = p + 1; i <= n; i++){
		int l = i, r = i;
		while (r < n && a[r + 1] == a[l])
			r++;
		int cnt = (r - l + 1);
		for (int j = 1; j < i; j++)
			for (int k = 1; k < i; k++){
				g[j][k] = (g[j][k] + f[j][k] * calc(cnt, i - 2)) % mod;
				g[j + 1][k] = (g[j + 1][k] + f[j][k] * calc(cnt - 1, i - 1)) % mod;
				g[j][k + 1] = (g[j][k + 1] + f[j][k] * calc(cnt - 1, i - 1)) % mod;
				if (cnt > 1)
					g[j + 1][k + 1] = (g[j + 1][k + 1] + f[j][k] * calc(cnt - 2, i)) % mod;
			}
		for (int j = 1; j <= r; j++)
			for (int k = 1; k <= r; k++)
				f[j][k] = g[j][k], g[j][k] = 0;
		i = r;
	}
	cout << f[L][R];
	return 0;
}
```
::::

---

### 题解 3：AT ndpc I

- 作者：yangyang1000（UID 636442）
- 发布时间：2026-05-05 20:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3agfgi2b

[AT ndpc 合订本](https://www.luogu.com.cn/article/qmj57c9m)

## I

这种涉及前缀后缀信息的问题往往可以用插入的方式来解决 dp 的一些顺序问题。

这个题同理，从大向小插入 $a_i$，此时如果一个点作为前缀最大值或者后缀最大值，那么无论后面再怎么插入，它仍然是前缀最大值或者后缀最大值。

设 $dp_{i,l,r}$ 表示插入 $i$ 个数之后已经有 $l$ 个前缀最大值，$r$ 个后缀最大值的方案数。

我们想成为前缀最大值还是后缀最大值只需要想办法插到两边即可。**注意可能会有多个相同的 $a_i$**。于是有转移：

设当前数字在 $a$ 序列中有 $c$ 个，已经插入了 $i$ 个数，有：

$dp_{i,l,r} \to dp_{i+1,l,r}$，系数 $\binom{i+c-2}{i-2}$。

$dp_{i,l,r} \to dp_{i+1,l+1,r}$，系数 $\binom{i+c-2}{i-1}$。

$dp_{i,l,r} \to dp_{i+1,l,r+1}$，系数 $\binom{i+c-2}{i-1}$。

$dp_{i,l,r} \to dp_{i+1,l+1,r+1}$，系数 $\binom{i+c-2}{i}$。

注意 $i = 0$ 的边界要特殊处理。

时间复杂度 $O(n^3)$。

```cpp
#include<iostream>
using namespace std;
#define int long long
const int N = 405;
const int mod = 998244353;

int n,l,r,a[N],dp[N][N],fac[N],inv[N],g[N][N];

int qpow(int a,int b)
{
    int res = 1;
    while(b)
    {
        if(b & 1) res = res * a % mod;
        a = a * a % mod; b >>= 1;
    }
    return res;
}

int c(int x,int y)
{
    if(x < 0 || y < 0 || x < y) return 0;
    return fac[x] * inv[y] % mod * inv[x-y] % mod;
}

signed main()
{
    fac[0] = 1; for(int i=1;i<N;i++) fac[i] = fac[i-1] * i % mod;
    inv[N-1] = qpow(fac[N-1],mod-2); for(int i=N-2;i>=0;i--) inv[i] = inv[i+1] * (i + 1) % mod;
    cin >> n >> l >> r;
    for(int i=1;i<=n;i++) {int x; cin >> x; a[x]++;}
    dp[0][0] = 1; int cnt = 0;
    for(int i=n;i>=1;i--) if(a[i])
    {
        for(int l=0;l<=n;l++)
            for(int r=0;r<=n;r++)
                g[l][r] = 0;
        for(int l=0;l<=n;l++)
            for(int r=0;r<=n;r++)
            {
                g[l][r] = (g[l][r] + dp[l][r] * c(a[i] + cnt - 2, cnt - 2)) % mod;
                if(l < n) g[l+1][r] = (g[l+1][r] + dp[l][r] * c(a[i] + cnt - 2, cnt - 1)) % mod;
                if(r < n) g[l][r+1] = (g[l][r+1] + dp[l][r] * c(a[i] + cnt - 2, cnt - 1)) % mod;
                if(l < n && r < n) g[l+1][r+1] = (g[l+1][r+1] + dp[l][r] * (cnt == 0 ? 1 : c(a[i] + cnt - 2, cnt))) % mod;
            }
        for(int l=0;l<=n;l++)
            for(int r=0;r<=n;r++)
                dp[l][r] = g[l][r];
        cnt += a[i];
    }
    cout << dp[l][r] << '\n';
}
```

---

### 题解 4：题解：AT_ndpc2026_i 更新点

- 作者：lw393（UID 1033990）
- 发布时间：2026-05-07 12:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w6j8ctqy

之前的顺序不重要，我们只用考虑排序后的数组的答案。

然后考虑 $f_{i,l,r}$ 表示前 $i$ 大的数重拍后前缀最大值有 $l$ 个，后缀最大值有 $r$ 个。

我们发现可能出现重复的数字，所以考虑如何从 $f_{i,l,r}$ 推到 $f_{i+cnt_x,l+(0/1),r+(0/1)}$。

发现只需要考虑不作为前缀 / 后缀最大值的数直接组合数就可以算出方案数。

做到 $O(n^3)$。

---

