# AT_abc468_g [ABC468G] Restricted Permutation

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 组合数学, 容斥原理
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc468_g

## 题目描述

给定一个整数 $N$ 和一个长度为 $N$ 的字符串 $S$，$S$ 仅由 `o` 和 `x` 组成。

请你计算满足如下条件的排列 $P=(P_1,P_2,\ldots,P_N)$（$P$ 是 $1$ 到 $N$ 的一个排列）有多少个，结果对 $998244353$ 取模。

- 对每个 $k=1,2,\ldots,N$，以下两个条件等价。
    - $S_k=$ `o`
    - $P$ 包含 $(1,2,\ldots,k)$ 的某个排列，且这些数是排列的一个连续子序列。

## 输入格式

从标准输入读入数据，格式如下：

> $N$ $S$

## 输出格式

输出一个整数，表示满足条件的排列个数。

## 样例

### 样例输入 #1

```text
3
oxo
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
7
xxxxxxx
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
15
oxxxoxxxxxooxxo
```

### 样例输出 #3

```text
1627648
```

## 提示

### 样例解释 1

$P=(1,3,2)、(2,3,1)$ 满足条件。

### 样例解释 2

没有任何 $P$ 满足条件。

### 数据范围

- $1\le N\le 2000$
- $S_i$ 是长度为 $N$ 的仅包含 `o` 和 `x` 的字符串。

由 ChatGPT 5 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：题解：AT_abc468_g [ABC468G] Restricted Permutation

- 作者：wangzichen20240101（UID 1392708）
- 发布时间：2026-07-29 15:56
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/ea012q57

我们用 DP 维护连续块数。$dp_{i,j}$ 表示插入 $1,2\cdots i$ 后形成 $j$ 个连续块的方案数。

显然，插入 $i+1$ 时有 $3$ 种转移：放块端(块数不变)、连接两段(块数减一)、单独成块(块数加一)。

若 `S[i]=='o'`，则 $j>1$ 状态清零；若 `S[i]=='x'` 则 $j=1$ 状态清零。

答案为 $dp_{N,1}$。

时间复杂度 $O(N^2)$，空间 $O(N^2)$。

代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353;
const int N = 2010;
int dp[N][N],n;
string s;
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
    cin >> n >> s;
    if(s[0] == 'x'){
    	cout << 0;
    	return 0;
	}
    dp[1][1] = 1LL;
    for(int i = 1;i < n;++i){
        for(int j = 1;j <= i;++j){
            if(dp[i][j] == 0) continue;
            //用dp[i][j]更新，更新的是i+1
            int val = dp[i][j];
            dp[i + 1][j] = (dp[i + 1][j] + val * 2LL * j % mod) % mod;//有2*j个情况可以放在段的一端，块数不变
            if(j > 1){
                dp[i + 1][j - 1] = (dp[i + 1][j - 1] + val * (j - 1) % mod + mod) % mod;//连接两个段，有j-1个位置
            }
            dp[i + 1][j + 1] = (dp[i + 1][j + 1] + val * (j + 1) % mod) % mod;//有j+1个情况可以另起一段，块数+1
        }
        if(s[i] == 'o'){
            for(int j = 2;j <= n;++j){
                dp[i + 1][j] = 0;//只能一块，因为1~k是一块
            }
        }
		else dp[i + 1][1] = 0;//不能连续，否则会不满足x
    }
    cout << (dp[n][1] + mod) % mod;//成为了1块
    return 0;
}
```

---

### 题解 2：题解：AT_abc468_g [ABC468G] Restricted Permutation

- 作者：ForgetOIDuck（UID 464712）
- 发布时间：2026-07-30 09:20
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/hni7av33

### 题意

给定长度为 $n$ 的仅包含 `o` 和 `x` 的字符串 $S$。求满足条件的长度为 $n$ 的排列 $p$ 的个数：若 $S_i=$`o`，则 $[1,i]$ 值所在位置连续；**否则不连续**。

### 思路

我不会算 `x` 和 `o` 的限制，但是我会算 `?` 和 `o` 的限制（`?` 指的是 `x` 或 `o`）。

具体地，对于一个极长的大小为 $x$ 的 `?` 连通块，我们与块后面第一个 `o` 一起计算方案数。

由于 `?` 前面一定是个 `o`，构成了一个排列，我们只需要在这个排列的基础上再以任意顺序加入 $x+1$ 个数即可，方案数乘上 $(x+2)!$。

所以我们考虑容斥，对于每个 $S_i=$ `x` 的位置我们拆成 `x` = `?` $-$ `o`，也就是原先为 `x` 的位置我们可以填入 `o` 或 `x`。

`o` 数量为 $x$ 的方案数的容斥系数为 $(-1)^{cnt-x}$，其中 $cnt$ 是 $S$ 中 `o` 的个数。

我们甚至只关心 $cnt-x$ 的奇偶性！于是设 $dp_{i,0/1}$ 表示前 $i$ 个位置，$(cnt-x)\bmod 2=0/1$，第 $i$ 个位置填了 `o` 的方案数，转移时我们枚举上一个填 `o` 的位置 $j$（这里需要满足 $S_{j+1\sim i - 1}$ 均为 `x`）。有：

$$$

dp_{i,0/1}=\sum_{j=1,S_{j+1\sim i-1}=\texttt{x}}^{i-1} dp_{j+1,1/0}\times (i-j+1)!

$$$

答案即为 $dp_{n,0}-dp_{n,1}$。

更进一步地，记 $f_i=dp_{i,0}-dp_{i,1}$，依旧能够直接转移：

$$$

f_i=-\sum_{j=1,S_{j+1\sim i-1}=\texttt{x}}^{i-1}f_{j+1}\times (i-j+1)!

$$$

时间复杂度 $O(n^2)$。

### 代码

？！短短！？

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
ll n, dp[2002], jc[2002], cnt;
string s;
int main() {
	cin >> n >> s; s = " " + s; jc[0] = 1;
	if (s[1] == 'x' || s[n] == 'x') return cout << "0", 0;
	for (ll i = 1; i <= n; i ++ ) jc[i] = jc[i - 1] * i % mod, cnt += (s[i] == 'o');
	dp[1] = (cnt & 1 ? 1 : -1);
	for (ll i = 2; i <= n; i ++ ) for (ll j = i - 1; s[j + 1] == 'x' || j == i - 1; j -- ) dp[i] = (dp[i] + (mod - dp[j]) * jc[i - j + 1] % mod) % mod;
	cout << dp[n];
}
```

---

### 题解 3：题解：AT_abc468_g [ABC468G] Restricted Permutation

- 作者：manboo（UID 1276888）
- 发布时间：2026-07-28 16:09
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/v1z50qgf

首先考虑无解，若 $S_1 = $ `x` 或 $S_n = $ `x`，输出 `0` 即可。

否则，从后往前考虑，已知 $S_n = $ `o`，找到 $[1, n)$ 中满足 $S_p = $ `o` 的最大 $p$，则 $S_{p + 1} = S_{p + 2} = \dots = S_{n - 1} = $ `x`。假设目前已知前 $p$ 个字符的答案，则需要在一个 $1 \sim p$ 的排列的左右两侧放 $p + 1 \sim n$，满足除 $1\sim p$ 和 $1 \sim n$ 以外，不存在包含 $1\sim p$ 的排列。

首先解决第一个问题：如何已知前 $p$ 个字符的答案？

其实就是递归子问题，一直递归到 $p = 1$ 时，前 $p$ 个字符的答案即为 $1$。正向来说：

设全体 $S_p = $ `o` 构成集合 $p = \lbrace p_1, p_2, \dots, p_m \rbrace$，其中 $p_1 = 1, p_m = n$。令 $res_i$ 表示，在一个 $1 \sim p_{i - 1}$ 的排列的左右两侧放 $p_{i - 1} + 1 \sim p_i$，满足除 $1\sim p_{i - 1}$ 和 $1 \sim p_i$ 以外，不存在包含 $1\sim p_{i - 1}$ 的排列，的方案数，则答案即为：$\prod\limits_{i = 2}^m res_i$。

然后解决第二个问题：如何求 $res_i$？

不难发现，对于 $p_i$，等价于在 $1$ 的左右两侧放从 $2$ 开始的 $p_i - p_{i - 1}$ 个数，满足除 $1$ 和 $1 \sim p_i - p_{i - 1} + 1$ 以外，不存在包含 $1$ 的排列。

这样转化后，每个 $p_i$ 处理的子问题是类似的，可以进行 dp。

设 $f_i$ 表示在 $1$ 的左右两侧放从 $2$ 开始的 $i$ 个数，满足除 $1$ 和 $1 \sim i + 1$ 以外，不存在包含 $1$ 的排列，的方案数。

考虑容斥，$f_i$ 初值设为随意放的总方案数，不妨将 $1$ 与其余 $i$ 个数一视同仁地随意排列，即为 $(i + 1)!$。

然后枚举 $j \in [1, i)$，钦定 $1 \sim j + 1$ 是除 $1$ 以外最短的包含 $1$ 的排列，这等价于：在 $1$ 的左右两侧放从 $2$ 开始的 $j$ 个数，满足除 $1$ 和 $1 \sim j + 1$ 以外，不存在包含 $1$ 的排列，然后在一个 $1 \sim j + 1$ 的排列的左右两侧随意放 $j + 2 \sim i + 1$。前者即为 $f_j$，后者与总方案数同理，为 $(i + 1 - j)!$。

于是得出：$f_i = (i + 1)! - \sum\limits_{j = 1}^{i - 1} (f_j \times (i + 1 - j)!)$，我们所需的 $res_i = f_{p_i - p_{i - 1}}$。

预处理 $f_i$ 的时间复杂度 $O(n^2)$，求答案的时间复杂度 $O(n)$。

```c++
#define int long long
const int N = 2005, mod = 998244353;
int n, fac[N], f[N];
char s[N];
signed main(){
	n = read(), fac[0] = 1;
	for(int i = 1; i <= n; i++) fac[i] = fac[i - 1] * i % mod;
	for(int i = 1; i <= n; i++){
		f[i] = fac[i + 1];
		for(int j = 1; j < i; j++){
			f[i] = (f[i] - f[j] * fac[i + 1 - j] % mod) % mod;
			f[i] = (f[i] + mod) % mod;
		}
	}
	scanf("%s", s + 1);
	if(s[1] == 'x' || s[n] == 'x'){
		puts("0");
		return 0;
	}
	int ans = 1;
	for(int i = 2, lst = 1; i <= n; i++)
		if(s[i] == 'o'){
			ans = ans * f[i - lst] % mod;
			lst = i;
		}
	print(ans);
	return 0;
}
```

---

### 题解 4：我原谅了 ABC468

- 作者：long__long（UID 1164409）
- 发布时间：2026-07-25 22:55
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/63iqnhvx

虽然 F 唐了很久，但我还是压哨交 G 并且 AK 了。首次 AK ABC 祭。

$N\le2000$，看起来就很像是一个 $O(N^2)$ 的 DP。发现在序列上固定位置并不好做，于是我们就不考虑具体位置。

定义 $dp_{i,j}$ 表示考虑 $1\sim i$，它们之间总共空了 $j$ 个位置的方案数。这样限制就很好处理，要么就是使 $j=0$ 时方案数为 $0$，要么就是使 $j\ne 0$ 时方案数为 $0$。这些我们转移时就不必考虑。

转移就很简单了。假设我们已经考虑了 $1\sim i$，现在 $i+1$ 就有两种选择：一种是放在前面 $i$ 个数之间空的位置中，于是对任意 $1\le j\le n-i$ 的 $dp_{i+1,j-1}$ 就有 $dp_{i,j}\times j$ 的贡献；另一种是放在前面 $i$ 个数的两边，于是对任意 $0\le j\le n-i-1$ 的 $dp_{i+1,j}$ 就有 $2\times \sum_{k=0}^jdp_{i,k}$ 的贡献。

---

### 题解 5：题解：AT_abc468_g [ABC468G] Restricted Permutation【动态规划 DP】【连续段 DP】【插入式 DP】

- 作者：Ivan422（UID 662425）
- 发布时间：2026-07-29 16:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d9kxt2en

题意看起来非常简洁，但是其英语翻译比较神秘（等价的？要考虑 `x` 吗？）。

::::info[形式化题意（为保证阅读进行了不影响题意的改编）]{open}

有一个长度为 $n$ 的约束，为一个由 `o` 和 `x` 组成的字符串，你要求出符合这个约束字符串的长度为 $n$ 的排列的个数。当第 $i$ 个字符（1-index）为 `o` 时要求 $1,2,\dots,i$ 这个排列内的**所有值**在你给出的排列内**连续**。如果为 `x` 则必须**不连续**。对 $998244353$ 取模。

::::

我们考虑这个限制有一个特殊点就是几个限制的起点都是一样的（从 $1$ 开始）。那么你发现当 $s_1$ 和 $s_n$ 有 `x`，答案必定为 $0$。之后的情况就是一般的了。你发现满足前面的之后可以通过**在之前的序列中插入数字**生成符合题意的排列。插入数字？我们可以考虑连续段 DP（详见洛谷 P5999）。

设 $f_{i,j}$ 为前 $i$ 个数分为 $j$ 段的目前排列数。分段的定义是分开的段之间可以插入数字，段内不能插入数字。每一次的操作可以是**新段**，**插入到段首尾**以及**插入到中间合并两个段**。根据题意，我们就会得到 `o` 时必定只能有一个段，`x` 时必定只能有 $\ge 2$ 个段。那么转移是好做的，具体可以看我代码末尾的转移推理过程。

```cpp
// p: AT ABC468 G
// u: https://atcoder.jp/contests/abc468/tasks/abc468_g
// m: 1024 MB
// t: 2000 ms

#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ld long double
#define db double
#define fi first
#define se second
#define pb push_back
const ll P=998244353;
const int N=2e3+10;
int n; ll f[N][N]; string s;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>s; s=" "+s; f[1][1]=1;
	if(s[1]=='x'||s[n]=='x') return cout<<0,0;
	for(int i=2;i<=n;i++) for(int j=1;j<=i;j++){
		if(s[i]=='o'&&j==1){
			f[i][1]=(2*f[i-1][1]%P+f[i-1][2])%P;
		}else if(s[i]=='x'&&j>1){
			f[i][j]=(f[i-1][j-1]*(j-1+1)%P+f[i-1][j+1]*(j+1-1)%P+f[i-1][j]*2*j%P)%P;
		}
	}
	ll ans=0;
	for(int i=1;i<=n;i++) (ans+=f[n][i])%=P;
	cout<<ans;
	return 0;
}
// f[i][j] 为目前考虑到 i 个数，且有 j 个连续段
// 当 s[i]=='o' 时，那么此时只能有一个连续段
// 也就是我们只需要处理 j=1 时的转移
//     具体的，如果上一个时刻只有一个连续段，那么可以头尾插入
//     否则如果超过两个连续段，那么连不在一起（之后会被插入元素），无答案
//     如果正好只有两个段，那么合并成一个段
// 当 s[i]=='x' 时，那么此时只能往中间插入
// 也就是 j=1 时答案必为 0
//     如果上一个时刻只有一个连续段，那么可以加一个新段，可以插入到每一个原有段的前后
//     如果上一个时刻有三个以上连续段，那么可以合并两个段 
//     如果上一个时刻有两个以上的连续段，那么可以直接加入开头末尾（注意此时区分段差距）
```

---

### 题解 6：题解：ABC468G Restricted Permutation

- 作者：AC_Lover（UID 696279）
- 发布时间：2026-07-26 12:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/n4oebjdt

我们令满足题设条件的长度为 $k$ 的一组子串为“块 $k$”。不难发现在最终的序列中，大的块必须包含小的块。这启发我们从小到大枚举块的长度对序列进行扩充。

令 $f(i)$ 表示构造“块 $i$”的方案数。假设我们已经构造好了块 $l$，现在要把它补全成块 $r$，那么中间的 $(r-l+1)$ 个数是确定的，直接排列得到的所有方案数就是 $f(l)\times(r-l+1)!$。但是根据题设条件，对于 $k\in (l,r)$，块 $k$ 是不应该生成的，因此我们直接通过容斥解决这个问题，枚举形成的**最小的非法块 $k$**，其本身方案数为 $f(k)$，而外层的 $(r-k+1)$ 个数无论如何摆放都一定是非法的，因此这部分容斥的贡献就是 $-f(k)\times (r-k+1)!$，综上可以得到转移：

$$
f(i)=f(l)\times(i-l+1)!-\sum_{k=l+1}^{i-1} f(k)\times (i-k+1)!
$$

直接转移即可，时间复杂度为 $O(n^2)$。记得判 $S_1=\texttt{x}$ 或 $S_n=\texttt{x}$ 的无解情况。

---

### 题解 7：ABC468G

- 作者：mk14_61（UID 957733）
- 发布时间：2026-07-31 17:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c766ozc7

最好的 AK ABC 的机会被浪费了 /ll。

## 思路

题目约束与连续段有关，正常 DP 显然无法维护，考虑从小到大插入跑连续段 DP。

然后就结束了？

还真是。

若 $S_i = $ `o`，则 $1\sim i$ 为一个连续段，$j>1$ 的位置清零。

若 $S_i = $ `x`，则 $1\sim i$ 不能为一个连续段，$j=1$ 的位置清零。

## 代码

```c++
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2010, Mod = 998244353;
int n, f[N][N];
string s;
void add(int &a, int b) {a = (a + b) % Mod;}
signed main() {
    cin >> n >> s;
    s = " " + s;
    f[0][0] = 1;
    for (int i = 1; i <= n; i ++) {
        for (int j = 1; j <= i; j ++) {
            add(f[i][j], f[i - 1][j - 1] * j);
            add(f[i][j], f[i - 1][j] * 2 * j);
            add(f[i][j], f[i - 1][j + 1] * j);
        }
        if (s[i] == 'o') {
            for (int j = 2; j <= i; j ++)
                f[i][j] = 0;
        }
        else
            f[i][1] = 0;
    }
    cout << f[n][1];
    return 0;
}
```

ps：上一道 550 分的 G 还在 110 场比赛前，可见这个 G 有多水。

---

### 题解 8：题解：AT_abc468_g [ABC468G] Restricted Permutation

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-07-28 07:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5mstun61

首先对于 $s_1$ 和 $s_n$ 为 `x`的情况显然无解。对于一段连续长度为 $i$ 的 `o o .... x`，我们设其答案为 $dp_i$，即 $dp_i$ 表示在一个排列上设其长度为 $l$，保证没有长度在区间 $(l, l + i)$ 的排列形成并且最终形成一个长度为 $l + i$ 的排列的方案数，这个方案数显然和 $l$ 无关，应为我们可以将其**看成一个数**，所以这玩意是和 $l$ 无关的，答案就是把所有 $dp_i$ 乘起来。现在考虑计算 $dp_i$，容斥即可，总方案数有 $(i + 1)!$，枚举最后一个排列 $l + j < l + i$，有转移：

$$
dp_i = (i + 1)! - \sum_{j = 1} ^ {i - 1} (j + 1)! dp_{i - j}
$$

做完了。

[code](https://atcoder.jp/contests/abc468/submissions/77855349)

---

### 题解 9：连续段 DP belike

- 作者：Tomwsc（UID 1418967）
- 发布时间：2026-07-29 23:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/l92063fx

第一眼应该想到的是区间 DP 吧？可是复杂度爆掉了。我们考虑优化一下。

发现从小往大放数的时候原序列一定形如一个个连续段，而我们并不关心连续段中的具体数值。故我们考虑连续段 DP。

设 $f_{i, j}$ 表示考虑了 $S[1:i]$ 且此时有 $j$ 个连续段的方案数。分讨转移：

- 如果 $S_i$ 为 `o`，则必然只能有一个连续段。故 $f_{i, 1}\leftarrow f_{i-1, 1}\times 2+f_{i-1, 2}$。
- 如果 $S_i$ 为 `x`，则必须有大于等于两个连续段。故 $\forall j\ge 2, f_{i, j}\leftarrow f_{i-1, j+1}\times j+f_{i-1, j}\times 2j+f_{i-1, j-1}\times j$。这里就是分讨一下合并两个连续段、不增连续段、新增一个连续段的可放置的位置。

最后答案便是 $f_{n, 1}$。

时间复杂度为 $O(n^2)$。

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using uint = unsigned int;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

#define fi first
#define se second

#define rep(i, j, k) for (int i = (j); i < (k); i++)
#define rrep(i, j, k) for (int i = (j); i > (k); i--)
#define _rep(i, j, k, l) for (int i = (j); i < k; i += l)
#define _rrep(i, j, k, l) for (int i = (j); i > k; i -= l)
#define __rep(i, j, k) for (int i = (j); i <= (k); i++)
#define __rrep(i, j, k) for (int i = (j); i >= (k); i--)
#define ___rep(i, j, k, l) for (int i = (j); i <= k; i += l)
#define ___rrep(i, j, k, l) for (int i = (j); i >= k; i -= l) 

constexpr ll inf = (1ll << 62);
constexpr int N = 2e5 + 10;

template <typename T> void chkmax(T& a, T b) { a = max(a, b); }
template <typename T> void chkmin(T& a, T b) { a = min(a, b); }

template <typename T>
concept Can_bit = requires(T x) { x >>= 1; };

template <int MOD>
struct modint {
    int val;
    
    static int norm(long long x) { 
        x %= MOD;
        if (x < 0) x += MOD;
        return (int)x;
    }
    static constexpr int get_mod() { return MOD; }
    
    modint() : val(0) {}
    modint(long long x) : val(norm(x)) {}
    modint(int x) : val(norm(x)) {}
    
    modint inv() const {
        assert(val != 0);
        int a = val, b = MOD, u = 1, v = 0;
        while (b) {
            int t = a / b;
            a -= t * b; swap(a, b);
            u -= t * v; swap(u, v);
        }
        return modint(u);
    }
    
    modint operator-() const { return modint(val == 0 ? 0 : MOD - val); }
    
    bool operator==(const modint& o) const { return val == o.val; }
    bool operator!=(const modint& o) const { return val != o.val; }
    bool operator<(const modint& o) const { return val < o.val; }
    bool operator<=(const modint& o) const { return val <= o.val; }
    bool operator>(const modint& o) const { return val > o.val; }
    bool operator>=(const modint& o) const { return val >= o.val; }
    
    modint& operator+=(const modint& o) { 
        val = (val + o.val) % MOD;
        return *this;
    }
    
    modint& operator-=(const modint& o) { 
        val = norm(val - o.val);
        return *this;
    }
    
    modint& operator*=(const modint& o) { 
        val = (int)((long long)val * o.val % MOD);
        return *this;
    }
    
    modint& operator/=(const modint& o) { 
        return *this *= o.inv();
    }
    
    friend modint operator+(modint a, const modint& b) { return a += b; }
    friend modint operator-(modint a, const modint& b) { return a -= b; }
    friend modint operator*(modint a, const modint& b) { return a *= b; }
    friend modint operator/(modint a, const modint& b) { return a /= b; }

    friend modint operator%(const modint& a, const modint& b) {
        assert(b.val != 0);
        return modint(a.val % b.val);
    }
    
    friend modint operator%(const modint& a, long long b) {
        assert(b != 0);
        return modint(a.val % (b % MOD));
    }
    
    friend istream& operator>>(istream& is, modint& a) {
        long long v;
        is >> v;
        a.val = norm(v);
        return is;
    }
    
    friend ostream& operator<<(ostream& os, const modint& a) {
        return os << a.val;
    }
    
    template <typename T>
    modint pow(T b) const {
        assert(b >= 0);
        modint x = *this, res = 1;
        while (b) {
            if (b & 1) res *= x;
            x *= x;
            b >>= 1;
        }
        return res;
    }
};

using M107 = modint<1000000007>;
using M998 = modint<998244353>;

using Mint = M998;

template <typename Mint>
struct Comb {
    vector<Mint> fact, invfact;
    int n;
    
    Comb(int _n) : n(_n) {
        fact.resize(n + 1);
        invfact.resize(n + 1);
        fact[0] = 1;
        for (int i = 1; i <= n; i++) fact[i] = fact[i-1] * i;
        invfact[n] = fact[n].inv();
        for (int i = n; i >= 1; i--) invfact[i-1] = invfact[i] * i;
    }
    
    Mint C(int n, int k) {
        if (k < 0 || k > n) return 0;
        return fact[n] * invfact[k] * invfact[n-k];
    }
    
    Mint A(int n, int k) {
        if (k < 0 || k > n) return 0;
        return fact[n] * invfact[n-k];
    }
    
    Mint binom(int n, int k) { return C(n, k); }
    Mint perm(int n, int k) { return A(n, k); }
};

void solve() {
	int n;
	string s;
	cin >> n >> s;
	s = ' ' + s;
	vector<vector<Mint>> f(n + 1, vector<Mint> (n + 1));
	if (s[1] == 'x' || s[n] == 'x') {
		cout << "0\n";
		return;
	}
	f[1][1] = 1;
	__rep(i, 2, n) {
		if (s[i] == 'o') {
			f[i][1] = f[i - 1][1] * 2 + f[i - 1][2];
		} else {
			__rep(j, 2, n) {
				if (j < n) f[i][j] += f[i - 1][j + 1] * j;
				f[i][j] += f[i - 1][j] * 2 * j + f[i - 1][j - 1] * j;
			}
		}
	}
	cout << f[n][1] << "\n";
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	int t = 1;
	// cin >> t;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 10：题解：AT_abc468_g [ABC468G] Restricted Permutation

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-07-29 01:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n3o6yxw2

看到前缀和段数限制，考虑连续段 $\rm dp$。

$f_{i,j}$ 表示考虑 $[1,i]$，构成不相连的 $j$ 段的方案数。初始化 $f_{1,1}=1$。

- $i+1$ 如果新开一段，在 $j+1$ 个空位中任意插，是 $f_{i+1,j+1}\leftarrow f_{i,j}\times(j+1)$；

- $i+1$ 如果合并相邻两段，在 $j-1$ 个空位中任意插，是 $f_{i+1,j-1}\leftarrow f_{i,j}\times(j-1)$；

- $i+1$ 如果贴合某一段，在 $2j$ 个段的邻位中任意放，是 $f_{i+1,j}\leftarrow f_{i,j}\times 2j$。

如果要求 $[1,i]$ 构成连续段，则强制把 $f_{i,1}$ 以外的 $f$ 值归零；否则强制把 $f_{i,1}$ 归零。

答案是 $f_{n,1}$。复杂度 $O(n^2)$。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long

#define mod 998244353
#define MAXN 2005

//f[i][j] 考虑前 i 个数分成 j 段
int n,p[MAXN],f[MAXN][MAXN];
char s[MAXN];

inline void chkadd( int &x , int k ){ x += k; if( x >= mod ) x -= mod; }

inline void solve(){
	scanf("%lld%s",&n,s + 1);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&p[i]);
	f[1][1] = 1;
	for( int i = 1 ; i <= n ; i ++ ){
		if( s[i] == 'o' ){ for( int j = 2 ; j <= n ; j ++ ) f[i][j] = 0; }
		else f[i][1] = 0;
		for( int j = 1 ; j <= n ; j ++ ){
			if( j > 1 ) chkadd( f[i + 1][j - 1] , f[i][j] * ( j - 1 ) % mod );
			if( j < n ) chkadd( f[i + 1][j + 1] , f[i][j] * ( j + 1 ) % mod );
			chkadd( f[i + 1][j] , f[i][j] * ( 2 * j ) % mod );
		}
	}
	printf("%lld\n",f[n][1]);
}

signed main(){
	int t = 1;
	while( t -- ) solve();
	return 0;
}
```

---

### 题解 11：AT_abc468_g

- 作者：jojo222（UID 1046434）
- 发布时间：2026-07-28 19:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wletsyto

赛时感觉过不了，尝试优化失败。

突然发现能过？没调出样例，然后就结束了。

……

设 DP 数组 $f_{i,j}$，代表填了前 $i$ 个数，区间长度（最大下标减最小下标加 $1$）是 $j$ 的方案数。

加入一个数时，有两种方法：
- 填空：尝试把区间填满，方案数是 $i-j$，区间长度不变。
- 扩充：在区间外部填数，区间变大，方案数是 $2$（左或右）。

考虑 $s_i$ 的值。
- $s_i$ 为 `o`：
  - 填空：必须填满，总方案数是 $f_{i-1,i}$；
  - 扩充：必须挨着区间，因此区间长度 $+1$，总方案数是 $f_{i-1,i-1}\times2$。
- $s_i$ 为 `x`：
  - 填空，不能填满，总方案数是 $f_{i-1,j}\times(j-i+1)\ (j>i)$；
  - 扩充：其实可以挨着区间！
    - 区间长度是 $i-1$：区间已经填满，因此区间长度至少 $+2$；
    - 区间长度比 $i-1$ 大：区间并没有被填满，所以区间长度可以 $+1$。
    
    这两个转移方式可以总结为 $f_{i,j}=2\sum_{k=i-1}^{j-1}f_{i-1,k}\ (j>i)$，在循环 $j$ 的过程中累加就可以 $O(1)$ 计算。
```cpp
int n, f[2005][2005];
char c;
signed main()
{
	read(n, c);
	if(c == 'o') f[1][1] = 1;
	else write(0), exit(0);
	rep(i, 2, n)
	{
		read(c);
		if(c == 'o') f[i][i] = (f[i-1][i] + f[i-1][i-1] * 2) % m99;
		else
		{
			int sum = f[i-1][i-1];
			rep(j, i+1, n)
			{
				sum = (sum + f[i-1][j-1]) % m99;
				f[i][j] = (sum * 2 + f[i-1][j] * (j-i+1)) % m99;
			}
		}
	}
	write(f[n][n]);
	return 0;
}
```

---

### 题解 12：题解：AT_abc468_g [ABC468G] Restricted Permutation

- 作者：wlight（UID 1022804）
- 发布时间：2026-07-28 14:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6knxogio

## 题意

给定长度为 $n$ 的字符串 $s$，$s_i\in\{\texttt{o},\texttt{x}\}$。
问有多少个 1\~n 的排列 $p$，满足当且仅当 $s_i=\texttt{o}$ 时，序列 $p$ 的子串中存在 1~i 的排列，对 $998244353$ 取模。  

## 分析

根据样例我们能观察到，当 $s_1=s_n=\texttt{o}$ 时，才一定有解。  

先考虑一个简化的问题，$s_1=s_n=\texttt{o}$，而 $s_i=\texttt{x}，1<i<n$，记这种情况下的方案数为 $f_n$，显然 $f_1=1$。  
接下来计算 $f_i$，考虑从总方案数中斥掉非法的方案数，具体来说，每个 1~i 的排列都会对应着一个 $\texttt{ox}$ 字符串，考虑去枚举这个 $\texttt{ox}$ 字符串中第二次出现 $\texttt{o}$ 的下标，设为 $j$，那么在这种情况下，由于不用管大于 $j$ 的位置是不是 $\texttt{o}$，那么这样的排列数即为 $f_j\cdot (i-j+1)!$，所以 $f_i=i!-\sum_{1<j<i} f_j(i-j+1)!$。

回到原问题，考虑从小到大去插入每个数字到序列当中，记字符串中一对相邻的两个 $\texttt{o}$ 的下标为 $i$，$j$，那么由于 1~i 已经在 $p$ 中构成排列，这时候把 1\~i 视作一个整体，不难发现放置 $(i,j]\cap\mathbb{Z}$ 的数是和没放置的数是独立的，那么这样一来，贡献到总方案数的系数为 $f_{j-i+1}$，那么答案就是 $\prod_{i,j}f_{j-i+1}$。  

## 实现

数据范围 $n\le 2000$，于是直接暴力求解 $f$ 即可。  

## 优化

不难发现 $f$ 的递推式中，斥掉的部分是卷积式。  
于是我们考虑借鉴 CDQ 分治的思想，以及多项式工具，也叫作半在线卷积，分治 FFT/NTT。  

记 `solve(l,r)` 函数为算出 $[l,r]$ 区间内的 $f$ 值，那么需要保证在进入函数前 $1<i<l$ 的 $f_i$ 已经完成了对区间内的贡献，那么依据 CDQ 分治的思路，我们在函数内依次进行这样的操作：  
1. `solve(l,mid)`；
2. 将 $[l,mid]$ 的 $f$ 卷积起来得到对 $[mid+1,r]$ 的贡献；
3. `solve(mid+1,r)`。
   
这样即可算出所有的 $f$ 值。分析一下，分治一共 $\log n$ 层，每次卷积是 $\mathcal{O}(len\log len)$ 的，其中 $len$ 是区间长度，因此总的时间复杂度是 $\mathcal{O}(n\log^2n)$。

---

### 题解 13：题解：AT_abc468_g [ABC468G] Restricted Permutation

- 作者：Y0uS1r（UID 556914）
- 发布时间：2026-07-25 22:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/le8ds992

首先不难发现 $s_1,s_n$ 都是 `o`。那么这个时候我们考虑所有 `o` 的位置，设为 $k_1,\cdots k_m$。我们把 $\{1,2,\cdots, k_1\}$ 打包成在一起，因为在后续的计数中它们始终一起出现。不妨把它们记为 $0$。这时候再考虑 $k_1+1\sim k_2$ 这些数，不妨重新编号为 $1\sim k_2-k_1$。它们必然与 $0$ 在一起组成另一个“大块”，但是这个大块中必然满足：$\forall 0<j<k_2-k_1$，都有：$\{0,1,2,\cdots, j\}$ 不出现在整个排列里。这时候，再把 $1\sim k_2$ 看成 $0$，可以发现这样容易递推下去。

我们设 $f(i)$ 表示 $\{0,1,\cdots, i\}$ 的排列个数，使得 $\forall 0<j<k_2-k_1$，都有：$\{0,1,2,\cdots, j\}$ 不出现在整个排列里。

那么容易通过容斥，枚举最小的不满足的 $j$ 来转移 $f$，则 $f(i)=(i+1)!-\sum\limits_{j=1}^{i-1}f(j)(i-j+1)!$。其中是 $i-j+1$ 是因为 $\{0,1,2,\cdots, j\}$ 组成的大块也应参与排列。

那么答案就是 $\prod\limits _{i=1}^{m-1} f(k_{i+1}-k_i)$。时间复杂度 $\mathcal O(n^2)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2005, p = 998244353; int n, f[N], fac[N]; string s;
int main() {
	cin >> n >> s; fac[0] = 1; for(int i = 1; i <= n; i++) fac[i] = fac[i-1] * 1ll * i % p;
	if(s[0] == 'x' || s[n-1] == 'x') return printf("0\n"), 0;
	for(int i = 1; i <= n; i++) { f[i] = fac[i]; for(int j = 2; j < i; j++) (f[i] -= f[j] * 1ll * fac[i-j+1] % p) %= p; }
	int ans = 1; vector <int> idx; for(int i = 0; i < n; i++) if(s[i] == 'o') idx.push_back(i + 1);
	for(int i = 0; i + 1 < idx.size(); i++) ans = ans * 1ll * f[idx[i+1]-idx[i]+1] % p; printf("%d\n", (ans + p) % p);
	return 0;
}
```

---

### 题解 14：题解：AT_abc468_g [ABC468G] Restricted Permutation

- 作者：Alastair（UID 576639）
- 发布时间：2026-07-28 08:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/43198hj9

赛时过了。

考虑从小到大依次填数，考虑填到了 $i$，由于只需关注 $[1, i]$ 是否作为子串出现在原序列中，即 $[1, i]$ 的坐标构成连续的一段。那么这就是一个类连续段的贡献统计方式。

考虑设计状态 $dp_{i, j}$ 表示填完了 $[1, i]$，坐标上的连续段个数为 $j$ 的方案数。

那么在原本的基础上，我们可以新添加有个大小为 $1$ 的段。或者是，加入某个段的开头或结尾。还有可能是，合并两个段。

$$dp_{i, j} = jdp_{i - 1, j - 1} + 2jdp_{i - 1, j} + jdp_{i - 1, j + 1}$$

为什么不会算错，本质上是将排列双射为连续段，即每一种排列对应一种构造连续段的方式，每一种构造连续段的方式也只对应一种排列，故对排列计数本质上是对连续段计数。总时间复杂度：$O(n^2)$。

那么 $s_i = o$ 等价于只保留 $dp_{i, 1}$ 这个状态。$s_i = x$ 等价于不保留 $dp_{i, 1}$ 这个状态。

所以时间复杂度不变。

---

### 题解 15：AT_abc468_g 题解

- 作者：ThenToDo（UID 1471689）
- 发布时间：2026-07-25 22:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y6n37i0p

给一种比官解略好理解一些的做法。
- - -
首先判掉开头结尾是 `x` 的，答案为 $0$。

想象一下，排列其实是一堆空位，而我们要往空位上面放数字。

那么题意就是 $S_k$ 为 `o` 时，数字必须连成一片。否则就不允许连成一片。

考虑 dp，设 $f_{i,j}$ 为放了 $i$ 个数字，且在**这些数字之间**有 $j$ 个空位的放置方案数。

转移时，分类讨论 $S_{i - 1}$ 和 $S_i$。

- 当 $S_{i - 1}$ 为 `o` 时。

  根据题意，我们之前放上的 $i - 1$ 个数字已经连成了一片，空位只能在两边。
  - 若 $S_i$ 也为 `o`。
    
    则我们只能在这一片的两边放 $i$。所以 $f_{i,0} = f_{i - 1, 0} \times 2$，其余为 $0$。
  - 若 $S_i$ 为 `x`。
    
    则也是在两边放 $i$，但是需要至少空一个位置。空的位置相同时，还是只能一左一右。所以对于 $1 \le j \le n - i$（最多只能空 $n - i$ 个位置，不然最后放不满），$f_{i,j} = f_{i - 1,0} \times 2$。

- 当 $S_{i - 1}$ 为 `x` 时。

  根据题意，**数字之间**是有空位的，但是两边也可能有空位。

  - 若 $S_i$ 为 `o`
  
    则我们必须把**数字之间的**空位填满，而我们只能放一个，所以只能放在唯一的空位处，没有别的方案。$f_{i,0} = f_{i - 1, 1}$，其余为 $0$。
  - 若 $S_i$ 为 `x`，继续分类讨论：
    - 如果我们放在已有的空位里。

      那么就是在 $(j + 1)$ 个空位里选一个放进去，所以对于 $1 \le j \le n - i$，$f_{i, j} \gets f_{i, j} + f_{i - 1, j + 1} \times (j +1) $。

    - 如果我们继续向外开拓空位。
   
      因为开拓完后有 $j$ 个空位，所以之前的空位（设其为 $k$）需满足 $1 \le k \le j$。  
      我们枚举 $k$。$k$ 确定时我们向外开拓的空位数也是确定的，依旧是一左一右，$f_{i,j} \gets f_{i, j} + \sum_{k = 1} ^{j } f_{i - 1, k} \times 2$。
   
    实际结果为两种情况之和。

- - -

至此，我们的时间复杂度却仍然是 $O(n ^ 3)$。

瓶颈在于最后一种情况枚举 $k$。

把 $2$ 提出来，上前缀和即可。

时间复杂度 $O(n ^ 2)$。

不需要高深的算法和公式，只需要大力分类讨论和基础的 dp。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2026;
const int MOD = 998244353;
int n, f[N][N], sum[N][N];
int S(int p, int l, int r) {
    if (l == 0) return sum[p][r];
    return (sum[p][r] - sum[p][l - 1]) % MOD;
}
signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    string s;
    cin >> n >> s;
    s = " " + s;
    if (s[1] == 'x' || s[n] == 'x') {
        cout << 0;
        return 0;
    }
    f[1][0] = 1;
    for (int i = 0;i <= n;i++) sum[1][i] = 1;
    for (int i = 2;i <= n;i++) {
        if (s[i] == 'o' && s[i - 1] == 'o') {
            f[i][0] = f[i - 1][0] * 2ll % MOD;
        } else if (s[i] == 'x' && s[i - 1] == 'o') {
            for (int j = 1;j <= n - i;j++)
                f[i][j] = f[i - 1][0] * 2ll % MOD;
        } else if (s[i] == 'o' && s[i - 1] == 'x') {
            f[i][0] = f[i - 1][1];
        } else if (s[i] == 'x' && s[i - 1] == 'x') {
            for (int j = 1;j <= n - i;j++) {
                f[i][j] = (f[i][j] + f[i - 1][j + 1] * (j + 1) % MOD) % MOD;
                // for (int k = 1;k <= j;k++) f[i][j] = (f[i][j] + f[i - 1][k] * 2ll % MOD) % MOD;
                f[i][j] = (f[i][j] + S(i - 1, 1, j) * 2ll % MOD) % MOD;
            }
        }
        sum[i][0] = f[i][0];
        for (int j = 1;j <= n;j++)
            sum[i][j] = (sum[i][j - 1] + f[i][j]) % MOD;
    }
    cout << f[n][0];
    return 0;
}
```
注释掉的那一行是优化前的算法。

---

### 题解 16：ABC468G

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-07-27 11:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jap0v8lx

排列计数问题，考虑插入 DP。

设 $f_{i,j}$ 为：考虑了 $1 \sim i$ 的排列，排列之间有 $j$ 个空位需要插入 $i+1 \sim n$ 中的至少一个数（两端不算），其余空位不插入。

转移：

+ $f_{i+1,j-1} \gets f_{i,j} \cdot j$：选取一个空位插入 $i+1$，且令 $i+1$ 与其左边和右边的数之间**都不能**再插入数。
+ $f_{i+1,j+1} \gets f_{i,j} \cdot (j+2)$：在排列的最左边，最右边或某个空位插入 $i+1$，且令 $i+1$ 与其左边（若存在）和右边（若存在）的数之间**都需要**继续插入数。
+ $f_{i+1,j} \gets f_{i,j} \cdot (2j+2)$：在排列的最左边，最右边或某个空位插入 $i+1$，且令 $i+1$ 与其左边（若存在）和右边（若存在）的数**其中一个**之间**需要**继续插入数。

若 $s_i=\texttt{o}$，则在从 $f_{i,*}$ 转移到 $f_{i+1,*}$ 转移时需要让 $f_{i,x}(x \ge 1)$ 变为 $0$（防止继续在 $1 \sim i$ 之间插入，破坏 $1 \sim i$ 的排列是子序列性质），否则需要让 $f_{i,0}$ 变为 $0$。

初始时 $f_{1,0}=1$（若 $s_1=\texttt{x}$ 直接输出 $0$），答案为 $f_{n,0}$。

时间复杂度 $O(n^2)$，可以通过。

出题人给出了更优的 $O(n \log n)$ 解法。我不会。

参考代码如下。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2010,p=998244353;
int n,dp[N][N];
char s[N];
int main(){
	cin>>n;
	for(int i=1;i<=n;i++) cin>>s[i];
	dp[1][0]=1;
	for(int i=1;i<=n;i++){
		if(s[i]=='o') for(int j=1;j<=n;j++) dp[i][j]=0;
		else dp[i][0]=0;
		for(int j=0;j<=n;j++){
			if(j) dp[i+1][j-1]=(dp[i+1][j-1]+1ll*dp[i][j]*j%p)%p;
			dp[i+1][j]=(dp[i+1][j]+2ll*dp[i][j]*(j+1)%p)%p;
			dp[i+1][j+1]=(dp[i+1][j+1]+1ll*dp[i][j]*(j+2)%p)%p;
		}
	}
	return cout<<dp[n][0]<<'\n',0;
}
```

---

### 题解 17：AT_abc468_g Restricted Permutation 题解

- 作者：TobyHu（UID 765045）
- 发布时间：2026-07-26 07:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/etqqaqms

比 F 简单。

考虑从 $1$ 到 $n$ 动态加入数字，由于限制条件与前若干个数字是否形成连续段有关，设 $f_{i,j}$ 表示放入前 $i$ 个数字后已放入数字中最左端和最右端组成的区间长度为 $j$ 的方案数。有两种转移：一是把新一个数放在已有区间内，则方案数为原区间内的空位数；二是把新一个数放在已有区间外，则方案数为 $2$，即可以放在原区间左边或右边。对于 $s_i=$`o`, 前 $i$ 个数强制形成连续段，即 $f_{i,j}$ 中只有 $f_{i,i}$ 有值；对于 $s_i=$`.`，前 $i$ 个数强制不形成连续段，即 $f_{i,j}$ 中 $f_{i,i}$ 没有值。给出下列暴力代码：
::::info[暴力代码]
```cpp
f[i][1] = 1; 
for (int i = 2;i <= n;i++)
{
	for (int j = i;j <= n;j++) 
	{
		(f[i][j] += f[i - 1][j] * (j - i + 1)) %= mod;
		for (int k = j + 1;k <= n;k++) (f[i][k] += f[i - 1][j] * 2) %= mod;
	}
	if (s[i] == 'o')
	{
		for (int j = i + 1;j <= n;j++) f[i][j] = 0;
	}
	else f[i][i] = 0;
}
```
::::
发现转移式即为 $f_{i,j}\leftarrow2\sum\limits_{k=i-1}^{j-1}{f_{i-1,k}}+(j-i+1)f_{i-1,j}$，这个 dp 可以前缀和优化，优化后得到正确代码，时间复杂度 $O(n^2)$。
::::info[AC 代码]
```cpp
#include <iostream>
#include <algorithm>
#include <cstdio>
#include <cstring>
#include <vector>
#define int long long
#define mod 998244353
using namespace std;

int n,sum,f[2010][2010];
char s[2010];

signed main()
{
	scanf("%lld %s",&n,s + 1),f[1][1] = (s[1] == 'o');
	for (int i = 2;i <= n;i++)
	{
		sum = f[i - 1][i - 1];
		for (int j = i;j <= n;j++) f[i][j] = (f[i - 1][j] * (j - i + 1) + sum * 2) % mod,(sum += f[i - 1][j]) %= mod;
		if (s[i] == 'o')
		{
			for (int j = i + 1;j <= n;j++) f[i][j] = 0;
		}
		else f[i][i] = 0;
	}
	printf("%lld\n",f[n][n]);
	return 0;
}
```
::::

---

### 题解 18：题解：AT_abc468_g [ABC468G] Restricted Permutation

- 作者：wurang（UID 836786）
- 发布时间：2026-07-30 15:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zn1qthv5

简单题。

首先考虑到当 `o` 出现时，序列中必然有一个区间是 $k$ 的排列，这个区间是怎样的对后面的方案数没有影响，考虑 dp。

考虑容斥，用总方案数减去不合法的方案数。记 $dp_i$ 表示若 $S_i$ 为 `o`，距离上一个 `o` 之间均为 `x` 的方案数。记在 $i$ 前面最靠近 $i$ 的第一个 `o` 出现的位置为 $pre_i$。记 $l$ 到 $r$ 之间的方案数满足出现 $l$ 的排列总方案为 $all_{l, r}$，有：

$$
all_{l, r} = (r-l)!\times(r-l+1)\times dp_l
$$

$$
dp_i = all_{pre_i, i} - \sum^{i-1}_{j=pre_i+1} all_{j, i}
$$

::::info[解释]
对于 $all_i$，随意排列 $\left[l+1, r\right]$ 间的数，再将 $l$ 的排列找一个位置塞进去，乘上满足 $\left[1, l\right]$ 的限制的方案数。

对于 $dp_i$，由于 $\left[pre_i+1, i-1\right]$ 均为 `x`，所以若其中有 `o`，不合法。
::::

代码实现与题解有出入，代码中的 $i,j,k$ 为题解中的 $pre_i,i,j$。

使用了 AI 使得代码的变量名等更加贴合题解。

::::success[[code](https://atcoder.jp/contests/abc468/submissions/77871915)]
```cpp
#include <bits/stdc++.h>
// #pragma GCC optimize(3,"Ofast","inline")
#define int long long
using namespace std;
namespace IO {
    const int LL=1<<20; char bbuf[LL],*pp1,*pp2,OOUT[LL],*pp3=OOUT; 
    #define Gc() (pp1==pp2&&(pp2=(pp1=bbuf)+fread(bbuf,1,LL,stdin),pp1==pp2)?EOF:*pp1++)
    #define Pc(x) (pp3==OOUT+LL&&(fwrite(OOUT,1,LL,stdout),pp3=OOUT),*pp3++=(x))
    struct F{~F(){fwrite(OOUT,1,pp3-OOUT,stdout);}}fff;
    template<typename T> inline void rd(T& x){x=0ll; char c=Gc(); bool xans=0; while(!isdigit(c))xans^=c=='-',c=Gc();while(isdigit(c))x=x*10+(c^48),c=Gc(); if(xans)x=-x;}inline void rd(char& c){do c=Gc();while(isspace(c));}inline void rd(string& s){s=""; char c; rd(c); do s+=c; while(!isspace(c=Gc())&&~c);}template<typename T,typename... A> inline void rd(T& x,A&... mat){rd(x),rd(mat...);}template<typename T> inline void wt(T x){if(x<0)Pc('-'),x=-x; static int s[45],t=0; do s[++t]=x%10; while(x/=10);while(t)Pc(s[t--]|48);}inline void wt(char c){Pc(c);}inline void wt(const char* s){while(*s)Pc(*s++);}inline void wt(string s){for(char c:s)Pc(c);}template<typename T,typename... A> inline void wt(T x,A... mat){wt(x),Pc(sizeof...(mat)?' ':'\n'),(wt(mat...),0);}
} using namespace IO;
#define fr(x) freopen(#x".in", "r", stdin); freopen(#x".out", "w", stdout);
#define rep(i, l, r) for(int i = (l); i <= (r); ++i)
#define urep(i, r, l) for(int i = (r); i >= (l); --i)
#define ary array <int, 3>
constexpr int inf = 0x3f3f3f3f3f3f3f3f, mod = 998244353;
#define _ 2005

int n;
string s;

int fact[_];
int dp[_];

signed main()
{
    fact[0] = fact[1] = 1;
    for (int i = 2; i < _; ++i)
        fact[i] = fact[i - 1] * i % mod;
    
    rd(n, s); s = " " + s;
    if(s[1] == 'x')
        return wt(0), 0;
        
    dp[1] = 1;
    int pre_i = 1; 
    while(pre_i != n)
    {
        int nxt = 0;
        rep(i, pre_i + 1, n) if(s[i] == 'o') {nxt = i; break;}
        if(nxt == 0) return wt(0), 0;
        rep(i, pre_i + 1, nxt)
        {
            dp[i] = fact[i - pre_i] * (i - pre_i + 1) % mod * dp[pre_i] % mod;
            rep(j, pre_i + 1, i - 1) 
            {
                int all_j_i = dp[j] * fact[i - j] % mod * (i - j + 1) % mod;
                dp[i] = (dp[i] - all_j_i + mod) % mod;
            }
        }
        pre_i = nxt;
    }
    wt(dp[n]);
    return 0;
}
```
::::

---

