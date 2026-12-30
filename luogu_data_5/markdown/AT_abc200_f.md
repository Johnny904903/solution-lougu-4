# AT_abc200_f [ABC200F] Minflip Summation

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc200_f

## 题目描述

我们有一个字符串 $S$，由 `0`，`1` 和 `?` 组成，$T$ 为 $S$ 重复 $K$ 次的结果。

如果我们把 $T$ 中每个 `?` 都替换成 `0` 或 `1`，我们就能够得到 $2^{Kq}$ 种不同的字符串，其中 $q$ 是 $S$ 中 `?` 的数量。对于每个由如下规则生成的字符串，解决如下问题，把答案求和并模 $10^9+7$：

> 设 $T'$ 为把 $T$ 中所有 `?` 替换为 `0` 或 `1` 得到的字符串。我们会重复执行如下操作，直到 $T'$ 中所有元素均相同。最少需要多少次操作？
>
> - 选择两个整数 $l,r$ 满足 $1 \le l \le r \le |T'|$，把 $S$ 的第 $l$ 个到第 $r$ 个字符取反。取反的意思是，`0` 变为 `1`，反之亦然。

## 输入格式

输入格式如下：

> $S$  
> $K$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
101
2
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
?0?
1
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
10111?10??1101??1?00?1?01??00010?0?1??
998244353
```

### 样例输出 #3

```text
235562598
```

## 提示

数据范围：$1 \le |S| \le 10^5$，$1 \le K \le 10^9$。

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解 ABC200F【Minflip Summation】

- 作者：0x3F（UID 153422）
- 发布时间：2024-05-23 17:18
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/0lqcv8kv

不是，为啥这题题解这么复杂。

将答案除以 $2^{Kq}$，则为将 $\texttt{?}$ 随机确定为 $\texttt{01}$ 时答案的期望。

我们考虑对于一个确定的字符串如何计算答案。

将原串 $T$ 首尾相接，并且差分，则每次操作相当于选择两个位置取反。（除了对于整个字符串的操作以外，这个操作没有任何用处）

当新串中所有位置都为 $\texttt{0}$ 时，说明原串中所有位置都为 $\texttt{0}$ 或都为 $\texttt{1}$，即达到了要求。

显然，每次将两个 $\texttt{1}$ 变为 $\texttt{0}$ 是最优的，因此答案为新串中的 $\texttt{1}$ 的数量除以 $2$。（不需要取整，因为 $\texttt{1}$ 的数量一定为偶数）

根据期望的线性性，我们直接拆贡献。如果原串中相邻两个字符中有 $\texttt{?}$，则字符不同的概率为 $\frac{1}{2}$，对答案的贡献为 $\frac{1}{4}$，否则，如果字符相同，贡献为 $0$，否则贡献为 $\frac{1}{2}$。

这个直接计算 $S$ 的答案然后乘以 $K$ 就可以了。最后还要乘以方案数 $2^{Kq}$。

但是，直接交上去会 $\texttt{WA}$ 一个点。我们发现 $S=\texttt{?},K=1$ 时按照上述方法会计算出 $\frac{1}{2}$，而答案应该是 $0$。

为什么呢？我们发现与 $\texttt{?}$ 相邻的是它本身，不是独立随机变量，只能取 $(\texttt{0},\texttt{0})$ 和 $(\texttt{1},\texttt{1})$，不能取 $(\texttt{0},\texttt{1})$ 或 $(\texttt{1},\texttt{0})$，对答案的贡献是 $0$ 而不是 $\frac{1}{4}$。容易证明对于其他的 $S$ 和 $K$ 不存在上述问题，因此特判即可。

代码如下：

```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod = 1e9 + 7;
inline int qpow(int a, long long b) {
    int s = 1;
    while (b) {
        if (b & 1LL) s = (long long) s * a % mod;
        a = (long long) a * a % mod;
        (b >>= 1);
    }
    return s;
}
int main() {
    string s;
    int k;
    cin >> s >> k;
    if (s == "?" && k == 1) {
        cout << 0 << endl;
    } else {
        int n = s.length();
        int q = 0;
        for (int i = 0; i <= n - 1; i++) {
            if (s[i] == '?') q++;
        }
        int ans = 0;
        for (int i = 0; i <= n - 2; i++) {
            if (s[i] == '?' || s[i+1] == '?') {
                ans = (ans + 250000002) % mod;
            } else if (s[i] != s[i+1]) {
                ans = (ans + 500000004) % mod;
            }
        }
        if (s[0] == '?' || s[n-1] == '?') {
            ans = (ans + 250000002) % mod;
        } else if (s[0] != s[n-1]) {
            ans = (ans + 500000004) % mod;
        }
        ans = (long long) ans * k % mod;
        ans = (long long) ans * qpow(2, (long long) k * q) % mod;
        cout << ans << endl;
    }
    return 0;
}
```

---

### 题解 2：ABC200F 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-17 13:10
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/s492gkcr

显然的策略：选择全部 $0$ 段变成 $1$，或选择全部 $1$ 段变成 $0$。

归纳可得一般性的结论：设字符串中 $s_i \ne s_{i+1}$ 的位置数为 $k$，答案为 $\left\lceil\frac{k}{2}\right\rceil$。

因为在模意义下不能上取整，考虑记 $k$ 的奇偶性（这样统计答案的时候就知道答案是 $\frac{k}{2}$ 还是 $\frac{k+1}{2}$），然后 dp。设 $f_{i,0/1,0/1}$ 为前 $i$ 个字符中，$k$ 的奇偶性，$s_i$ 填的数，$k$ 的总和。类似地设 $g_{i,0/1,0/1}$ 表示方案数。转移是 trivial 的。

因为 $K \le 10^9$，考虑把转移写成 $8 \times 8$ 的矩阵乘法形式，预处理第一个 copy 的 dp 值，做一遍矩阵快速幂就行。

时间复杂度 $O(8^3 (n + \log K))$。

[code](https://atcoder.jp/contests/abc200/submissions/41472734)

---

### 题解 3：ABC200F  Minflip Summation

- 作者：Clover_BY（UID 632868）
- 发布时间：2022-11-21 19:32
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/zta8qlmg

# [ABC200F  Minflip Summation](https://www.luogu.com.cn/problem/AT_abc200_f)
几天前 VP 了这场 ABC 并给后四道题贡了[翻译](https://www.luogu.com.cn/paste/u6wq1sma)。如您发现翻译中有瑕疵或有理解障碍，欢迎私信我或管理获得准确意思并修改。  
所以题意就不再放了。

## 题目分析  
我们把 `0` 和 `1` 看成颜色。  
首先不管是手模样例还是理性推导都能发现一个关键结论：对于一个字符串 $S$，将其颜色统一所需的最小操作数即为颜色段的个数除以 $2$ 下取整。设不同颜色段的边界数为 $b$，上面的结果同样可以用 $\lceil \frac{b}{2} \rceil$ 来表示。

基于颜色段的数量感性证明一下：可以考虑每次选取处于当前未处理串的左右两个端点，将其翻转后颜色段数会减少 $2$。这与每逢一个颜色段就做一次翻转操作是同一个效果。
```
10000110000110000001   颜色段数为 7
11111001111001111111   翻转 [2, 19]
11111110000111111111   翻转 [6, 13]
11111111111111111111   翻转 [8, 11]
```
相对于颜色段数，边界数更容易讨论。故我们之后只讨论颜色段边界相关内容。  
上取整的问题留到最后。（虽然貌似留着这个问题后患很大）

先来考虑问号如何处理。由于题目中要求我们求出所有可能的串的和，我们可以仿照计算期望的方式，将 `?` 的贡献设置好，求出单个串的贡献后乘以 $2^{Kq}$ 统一计算。  
为了方便，接下来的计算中 $\frac {1}{2}$ 均使用 $2$ 在模 $10 ^ 9 + 7$ 意义下的逆元 $inv$ 代替。

此时颜色段边界数已经可以轻松算出。考虑前后两个字符，记 $calc(S_i,S_j)$ 表示这两个位置的字符对边界数做出的贡献：

$$
calc(S_i, S_j) = \begin{cases}
  1 & S_i = S_j \\
  0 & S_i \not= S_j \\
  inv & S_i = \space \texttt? \space \lor \space S_j = \space \texttt?
\end{cases}
$$
（为了清晰和美观改成了上面的样子。第三种情况中，由于 `?` 即可填 `0` 又可填 `1`，因此只要左右至少有一个字符为 `?`，其都会对结果做出 $\frac{1}{2}$ 的贡献。）

然后再考虑如何计算拼接起来的 $T$ 的总贡献。  
记 $n=|S|$。  
显然每个 $S$ 内的贡献相同，但相邻两个 $S$ 之间需要处理。这等价于累加 $(K-1) \cdot calc(S_1,S_n)$ 到贡献之中。

于是我们统计出了所有边界的个数。现在我们争取干掉那个上取整。  
只需要让偶数不变，奇数变为偶数，就可以直接乘上逆元而不用担心这个问题了。  
那如何只对边界数为奇数的情况增加贡献呢？  
考虑下面两个串：
```
101010  b = 5
1010101 b = 4
```
第一个串边界数为奇数，首尾颜色不同；  
第二个边界数为偶数，首尾颜色相同。  
根据“只有首尾颜色不同的串边界数为奇数”这个性质，可以直接在最终贡献中再累加上 $calc(S_1, S_n)$，于是我们的目的就达到了。

同时，这样操作还有一个好处：注意到 $calc(S_1, S_n)$ 最终同样也被计算了 $K$ 次，可以与 $S$ 内部的贡献统一计算。  
故最后的答案为 $inv \cdot 2^{Kq} \cdot K \cdot \displaystyle \sum_{i=1}^{n} calc(S_i, S_{i\%n+1})$。  

另外，使用此种解法需注意对 $|S| = 1$ 的特判。

最后下取整处的转化参考了[这篇题解](https://atcoder.jp/contests/abc200/editorial/1248)的思路。

## Code
```cpp
#include <cstdio>
#include <cctype>
#include <cstring>
using namespace std;

inline int read()
{
	int x = 0; char c;
	while(!isdigit(c = getchar()));
	do{
		x = (x << 1) + (x << 3) + (c ^ 48);
	}while(isdigit(c = getchar()));
	return x;
}

int top = 0, stk[20];
inline void write(int x)
{
	do{
		stk[++top] = x % 10;
		x /= 10;
	}while(x);
	for(register int i = top; i; --i)
		putchar(stk[i] | 48);
	putchar('\n'); top = 0;
	return ;
}

char s[100010];
const int mod = 1e9 + 7;
const int inv = 5e8 + 4;
int n, k, q, ans = 0;

inline int qpow(int a, long long b)
{
	int res = 1;
	for(register long long i = b; i; i >>= 1)
	{
		if(i & 1) res = (long long)res * a % mod;
		a = (long long)a * a % mod;
	}
	return res;
}

inline int calc(int i, int j)
{
	if(s[i] == '?' || s[j] == '?') return inv;
	return s[i] != s[j];
}

int main()
{
	scanf("%s", s + 1);
	k = read(); n = strlen(s + 1);
	if(n == 1 && (k == 1 || s[1] != '?')) return write(0), 0;
	for(register int i = 1; i <= n; ++i)
		q += s[i] == '?';
	q = (long long)qpow(2, (long long)k * q) * k % mod;
	for(register int i = 1; i < n; ++i)
		ans = (long long)(ans + calc(i, i + 1)) % mod;
	ans = (long long)(ans + calc(1, n)) % mod;
	write((long long)ans * q % mod * inv % mod);
	return 0;
}
```

---

### 题解 4：[ABC200F] Minflip Summation

- 作者：Semorius（UID 271096）
- 发布时间：2023-03-20 20:35
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/lj3pyomt

## 题意简述：

给定一个字符串 $S$ ($ 1\ \le\ |S|\ \le\ 10^5 $)， $S$ 仅包含 $0$ , $1$ , $?$。将该字符串复制 $K$ ($ 1\ \le\ |K|\ \le\ 10^9 $) 遍，得到字符串 $S'$，$S'$ 中的 $?$ 可随意替换成 $0$ 或 $1$，对于 $S'$ 可能得到的每一种情况，求解子问题：

>给定 $01$ 串，每次操作可任选一个区间并对其进行 $01$ 反转（$0$ 变 $1$,$1$ 变 $0$），问把该 $01$ 串所有元素均变为 $0$ 或 $1$ 的最小操作次数。

输出子问题答案和。

## Hint：

首先考虑 $K=1$，且字符串中没有 $?$ 的情况，也就是先考虑子问题。

考虑操作策略，由于最终目标是把所有元素均变为 $0$ 或 $1$，所以一次操作应尽量减少 $01$ 段的数量。如果每次操作的区间包含的并不都是 $0$ 或 $1$ 的整段，比如：

>01101100

>操作区间：$[3, 7]$

>01010010

那么操作完成后 $01$ 段的数量会变多，所以操作区间覆盖的一定是完整的 $01$ 段。然后我们发现每次这样的操作最多能减少 $2$ 个 $01$ 段，设初始共有 $\text{x}$ 个 $01$ 段，那么最少操作次数为 $\left \lfloor \frac{x}{2}  \right \rfloor$。

## Solution：

然后考虑如果 $K=1$，且字符串中有 $?$ 的情况。

显然这个问题可以通过 $\text{dp}$ 求解。设 $dp_{i,0/1,0/1}$ 表示考虑到第 $i$ 个位置，第 $1$ 个位置为 $0/1$，第 $i$ 个位置为 $0/1$ 的**总答案**。设 $cnt_i$ 表示确定第 $1$ 个和第 $i$ 个位置后，下标小于等于 $i$ 的前缀字符串的合法数量。得到如下转移：

$$
\begin{aligned}
&dp_{i,0,0}=dp_{i-1,0,0}+dp_{i-1,0,1}\\
&dp_{i,0,1}=dp_{i-1,0,0}+dp_{i-1,0,1}+cnt_{i-1}\times [S_{1}\ne 1]\times [S_{i-1}\ne 1]\\
&dp_{i,1,0}=dp_{i-1,1,1}+dp_{i-1,1,0}+cnt_{i-1}\times [S_{1}\ne 0]\times [S_{i-1}\ne 0]\\
&dp_{i,1,1}=dp_{i-1,1,1}+dp_{i-1,1,0}\\
\end{aligned}
$$

注意如果 $dp_{i,j,k}$ 不合法，那么 $dp_{i,j,k}=0$。

最后考虑 $K\ne1$ 的情况，考虑使用矩阵乘法优化上面的 $\text{dp}$，时间复杂度为 $O(5^3\cdot(n + \log K))$。

最后的最后，当 $|S|=1$ 时要特判。

---

### 题解 5：题解：AT_abc200_f [ABC200F] Minflip Summation

- 作者：yangshengyu0719（UID 1069850）
- 发布时间：2024-09-24 23:17
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/s46ufz61

# 前言
本人在这里分享一种倍增做法，虽然比起其他几位大佬的简单做法要劣一些，但好在不用推麻烦的式子。
# 分析
对于一个 01 串，显然最优反转次数为 **0 段个数与 1 段个数的较小值**。

具体来讲，我们将 0 开头 0 结尾的串全变为 0 代价较小，0 开头 1 结尾的串全变为 0 或 1 代价相同，1 开头 0 结尾的串全变为 0 或 1 代价相同，1 开头 1 结尾的串全变为 1 代价较小。

由此我们可以设计朴素 DP 状态 $$f_{i,j,k}$$，其中 $$i$$ 表示前 $$i$$ 位的 01 串以 $$j$$ 开头以 $$k$$ 结尾的所有代价总和。状态转移比较简单，读者可以根据上一段的分类讨论自己分析一下，这里不再细说。至此，我们已经解决了原串的代价和。

然后我们发现，每次复制一倍时，代价和转移方式相似，于是我们考虑倍增原串的 DP 结果。现在我们可以重新定义 $$f_{i,j,k}$$ 为原串复制 $$2^i$$ 次时以 $$j$$ 开头以 $$k$$ 结尾的代价和。再定义一个辅助数组 $$g_{i,j,k}$$ 为原串复制 $$2^i$$ 次时以 $$j$$ 开头以 $$k$$ 结尾的方案数。

然后手模一下发现，原串倍增时一般情况为：
$$ f_{i,j,k} = \sum_{x=0}^1 \sum_{y=0}^1 f_{{i-1},j,x} \times g_{{i-1},y,k} + f_{{i-1},y,k} \times g_{{i-1},j,x} $$ 
$$ g_{i,j,k} = \sum_{x=0}^1 \sum_{y=0}^1 g_{{i-1},y,k} \times g_{{i-1},j,x} $$ 
特殊情况为，$$j=k$$ 且 $$x \ne j$$，$$y \ne k$$ 和 $$j \ne k$$ 且 $$x=j$$，$$y=k$$ 的情况，即**子区间最优并非总区间最优**的情况。然而我们发现，无论是前者还是后者，无论改变左子区间还是右子区间，**每一种具体方案的代价都只会增减 1**，故直接加减总方案数即可（代码 19 至 20 行）。

当然我们又发现原串单个的代价和也可以用这种方式，不必再单独写原本的朴素写法了，直接暴力递推一遍。
接下就直接倍增。至此我们就可以解决这道 CF 早期紫题了。

# Code
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+5,mod=1e9+7;
string s;
int n,K;
struct DP{
	int f[2][2],g[2][2];
}a[35],base[5],Ans;
DP Calc(DP x,DP y){
	DP res;
	memset(res.f,0,sizeof res.f);
	memset(res.g,0,sizeof res.g);
	for(int i=0;i<=1;i++) for(int j=0;j<=1;j++){
		for(int k=0;k<=1;k++) for(int l=0;l<=1;l++){
			res.g[i][j]=(res.g[i][j]+x.g[i][k]*y.g[l][j]%mod)%mod;
			res.f[i][j]=(res.f[i][j]+x.f[i][k]*y.g[l][j]%mod+x.g[i][k]*y.f[l][j]%mod)%mod;
		}
		if(i==j) res.f[i][j]=(res.f[i][j]-x.g[i][i^1]*y.g[j^1][j]%mod+mod)%mod;
		else res.f[i][j]=(res.f[i][j]+x.g[i][i]*y.g[j][j]%mod)%mod;
	}
	return res;
}
int Sum(DP x){
	int sum=0;
	for(int i=0;i<=1;i++)
		for(int j=0;j<=1;j++)
			sum=(sum+x.f[i][j])%mod;
	return sum;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>s>>K;
	n=s.size();s=" "+s;
	base[0].g[0][0]=base[1].g[1][1]=1;
	base[2].g[0][0]=base[2].g[1][1]=1;
	if(s[1]=='?') a[0]=base[2];
	else a[0]=base[s[1]-'0'];
	for(int i=2;i<=n;i++){
		if(s[i]=='?') a[0]=Calc(a[0],base[2]);
		else a[0]=Calc(a[0],base[s[i]-'0']);
	}
	for(int i=1;i<=30;i++)
		a[i]=Calc(a[i-1],a[i-1]);
	int now=0,flag=0;
	for(int i=30;i>=0;i--)
		if(now+(1<<i)<=K){
			if(!flag) Ans=a[i],flag=1;
			else Ans=Calc(Ans,a[i]);
			now+=(1<<i);
		}
	cout<<Sum(Ans);
	return 0;
}
```

---

### 题解 6：AT_abc200_f 题解

- 作者：Melo.VVちゃん（UID 750292）
- 发布时间：2026-05-12 17:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/utmnf5hb

感觉糖糖的。

考虑一个确定的串的答案是极长 $0$ 段和 $1$ 段数量的较小者，进一步发现如果一个串的开头字符是 $1$，那么答案一定等于极长 $0$ 段的数量，反之亦然。

于是直接钦定开头字符，然后在每个极长段的开头计算贡献，以计算极长 $0$ 段数量为例，对于一个位置 $i$，他可以作为极长段开头的充要条件是 $i$ 位置的字符不是 $1$，且 $i-1$ 位置不是 $0$，枚举所有这样的位置，他对答案的贡献显然是 $2^{tot-a-b}$，其中 $tot$ 表示 $?$ 总数，$a,b$ 为一表示 $i,i-1$ 是 $?$，否则为 $0$。

然后发现对于在模 $|S|$ 意义下相等的位的答案必然一样，那么起码可以做到 $O(|S|\log K|S|)$。

当第一个字符是 $?$ 需要两种情况都算一遍，所以第一个出现的 $T$ 比较特殊，单独拎出来处理即可。

需要特判 $|S|=1$ 的 corner。

```cpp
	f (i ,1 ,n ,1) pre[i] = pre[i - 1] + (ch[i] == '?') ;
	int tot = pre[n] ;

	auto Qpow = [] (int p ,int bs = 2) -> int {
		if (p < 0) return 0 ;
		p %= mod - 1 ;
		int res = 1 ;
		for (; p ; p >>= 1 ,bs = 1ll * bs * bs % mod)
			(p & 1) && (res = 1ll * res * bs % mod) ; 
		return res ;
	} ;

	if (n == 1) {
		if (ch[1] != '?') return std :: cout << "0\n" ,0 ;
		else std :: cout << 2ll * ((1ll * (k - 2) * Qpow (k - 3) % mod + Qpow (k - 2)) % mod) % mod << '\n' ;
		return 0 ;
	}

	if (ch[1] == '0') {
		int ans = 0 ;
		f (i ,2 ,n ,1) if (ch[i] != '0' && ch[i - 1] != '1')
			(ans += Qpow (pre[i - 2] + tot * (k - 1) + pre[n] - pre[i]) % mod) %= mod ;
		if (k > 1) f (i ,1 ,n ,1) if (ch[i] != '0' && ch[i == 1 ? n : i - 1] != '1') {
			int coef = i == 1 ? pre[n - 1] : tot + pre[i - 2] ;
			(ans += 1ll * (k - 1) * Qpow (coef + tot * (k - 2) + pre[n] - pre[i]) % mod) %= mod ;
		} std :: cout << ans << '\n' ;
	} else if (ch[1] == '1') {
		int ans = 0 ;
		f (i ,2 ,n ,1) if (ch[i] != '1' && ch[i - 1] != '0')
			(ans += Qpow (pre[i - 2] + tot * (k - 1) + pre[n] - pre[i]) % mod) %= mod ;
		if (k > 1) f (i ,1 ,n ,1) if (ch[i] != '1' && ch[i == 1 ? n : i - 1] != '0') {
			int coef = i == 1 ? pre[n - 1] : tot + pre[i - 2] ;
			(ans += 1ll * (k - 1) * Qpow (coef + tot * (k - 2) + pre[n] - pre[i]) % mod) %= mod ;
		} std :: cout << ans << '\n' ;
	} else {
		std :: for_each (pre + 1 ,pre + n + 1 ,[] (int &i) -> void { i-- ;}) ;
		
		int ans = 0 ;
		ch[1] = '0' ; f (i ,2 ,n ,1) if (ch[i] != '0' && ch[i - 1] != '1')
			(ans += Qpow (pre[i - 2] + tot * (k - 1) + pre[n] - pre[i]) % mod) %= mod ;
		if (k > 1) f (i ,1 ,n ,1) if (ch[i] != '0' && ch[i == 1 ? n : i - 1] != '1') {
			int coef = i == 1 ? pre[n - 1] : tot + pre[i - 2] ;
			(ans += 1ll * (k - 1) * Qpow (coef + tot * (k - 2) + pre[n] - pre[i]) % mod) %= mod ;
		}

		ch[1] = '1' ; f (i ,2 ,n ,1) if (ch[i] != '1' && ch[i - 1] != '0') 
			(ans += Qpow (pre[i - 2] + tot * (k - 1) + pre[n] - pre[i]) % mod) %= mod ;
		if (k > 1) f (i ,1 ,n ,1) if (ch[i] != '1' && ch[i == 1 ? n : i - 1] != '0') {
			int coef = i == 1 ? pre[n - 1] : tot + pre[i - 2] ;
			(ans += 1ll * (k - 1) * Qpow (coef + tot * (k - 2) + pre[n] - pre[i]) % mod) %= mod ;
		} std :: cout << ans << '\n' ;
	}
```

---

### 题解 7：题解：AT_abc200_f [ABC200F] Minflip Summation

- 作者：_endl_（UID 1010667）
- 发布时间：2026-07-03 10:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b57581zy

### 题意

给你一个带 $q$ 个问号的 01 串 $a$，将 $S$ 重复 $k$ 次得到 $T$，你可以做区间取反操作，直到 $T$ 中数字都相等，问你所有填问号的 $2^{q \cdot k}$ 种方案，最小操作次数的和。$1 \le |S| \le 10^5,1 \le k \le 10^9$。

### 做法

假如已经确定一个串，$n$ 为它的长度。把串看成环，那它的最小操作次数显然是 $\frac{\sum_{i=1}^{n-1}[a_i \neq a_{i+1}]+[a_1 \neq a_n]}{2}$，一次区间取反只会影响区间两端的相邻关系，因此可以看成一次消掉两个不同边界。

考虑这东西出现的期望是什么。设 $E_{10}$ 表示 $10$ 出现的期望，$E_{01}$ 表示 $01$ 出现的期望。

$$
E_{10}=cnt_{10} + \frac{cnt_{1?}}{2} + \frac{cnt_{?0}}{2} + \frac{cnt_{??}}{4}
$$

$$
E_{01}=cnt_{01} + \frac{cnt_{?1}}{2} + \frac{cnt_{0?}}{2} + \frac{cnt_{??}}{4}
$$

这些 $cnt_{xy}$ 就表示 $\sum_{i=1}^{n-1} [a_i = x \land a_{i+1} = y] + [a_n = x \land a_{1} = y]$。

$E_{10} + E_{01}$ 是单组边中相邻不同边数的期望，因此单组边对应的操作次数期望是 $\frac{E_{10} + E_{01}}{2}$。

我们算的贡献都是一个串自己内部加上它尾部和下一个串头部拼接的，有 $k$ 组这样的贡献，那么我们把期望直接乘以 $k$，贡献就算全了。

别忘记乘 $2^{q \cdot k}$。

### Code.

还得特判 $n=1,k=1$。

```cpp
#include<bits/stdc++.h>
const int mod=1e9+7;
using namespace std;
#define int long long
int qpow(int a,int b){
    int res=1;
    while(b){
        if(b&1) res=res*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return res;
}
string a;
int n;
int k;
int cnt10;
int cnt01;
int cnt_0;
int cnt_1;
int cnt1_;
int cnt0_;
int cnt__;
int p10;
int p01;
int res;
int cnt;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>a>>k;
    n=a.size();
    a='_'+a;
    if(n==1&&k==1){
        cout<<"0\n";
        return 0;
    }
    a+=a[1];
    for(int i=1;i<=n;i++){
        if(a[i]=='1'&&a[i+1]=='0') cnt10++;
        if(a[i]=='0'&&a[i+1]=='1') cnt01++;
        if(a[i]=='?'&&a[i+1]=='0') cnt_0++;
        if(a[i]=='0'&&a[i+1]=='?') cnt0_++;
        if(a[i]=='1'&&a[i+1]=='?') cnt1_++;
        if(a[i]=='?'&&a[i+1]=='1') cnt_1++;
        if(a[i]=='?'&&a[i+1]=='?') cnt__++;
        cnt+=(a[i]=='?');
    }
    p10=(cnt10+cnt1_*qpow(2,mod-2)%mod+cnt_0*qpow(2,mod-2)%mod+cnt__*qpow(4,mod-2)%mod)%mod;
    p01=(cnt01+cnt0_*qpow(2,mod-2)%mod+cnt_1*qpow(2,mod-2)%mod+cnt__*qpow(4,mod-2)%mod)%mod;
    res=(p01+p10)%mod;
    res=res*k%mod;
    cout<<res*qpow(2,cnt*k)%mod*qpow(2,mod-2)%mod;
    return 0;
}
```

---

### 题解 8：[ABC200F] Minflip Summation 题解

- 作者：DengDuck（UID 501947）
- 发布时间：2024-10-10 00:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/04tc9qyu

容易想到总和转期望。

显然方案就是 $A_i\not =A_{i+1}$ 的数量除以 $2$ 向下取整，取整是让人讨厌的，想个办法处理一下。

不难发现这个数量是奇数当且仅当首尾颜色不同，所以我们想到加上首尾差异的贡献，用隔壁题解的话来说就是，“首尾相连之后差分”。

现在我们考虑复制 $k$ 次的贡献，首先我们不考虑首尾这一部分，剩下的部分可以直接乘上 $k$。

对于首尾差异的部分，首先我们在串与串之间统计了 $k-1$ 次，最终我们还要像上面说的那样统计一遍首尾贡献，所以首尾也是贡献直接乘上 $k$。

于是我们发现一个很有意思的现象，多个串的期望直接由单个串的期望乘上 $k$ 就行。

注意特判 $S=\text{？}$ 且 $k=1$ 的情况。

最后乘上总方案数来还原就行。

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const LL Mod=1e9+7;
const LL I2=(Mod+1)/2,I4=(Mod+1)/4;
const int N=1e5+5;
char C[N];
int n,k;
inline LL Ksm(LL x,LL y)
{
	LL A=1;
	while(y)
	{
		if(y&1)A=A*x%Mod;
		x=x*x%Mod,y>>=1;
	}
	return A;
}
int main()
{
	scanf("%s",C+1);n=strlen(C+1);
	scanf("%d",&k);
	if(C[1]=='?'&&k==1&&n==1)return puts("0"),0;
	LL m=0,Ans=0;
	for(int i=1;i<=n;i++)m+=C[i]=='?';
	for(int i=1;i<=n-1;i++)
	{
		if(C[i]=='?'||C[i+1]=='?')(Ans+=I4)%=Mod;
		else if(C[i]!=C[i+1])(Ans+=I2)%=Mod;
	}
	if(C[1]=='?'||C[n]=='?')(Ans+=I4)%=Mod;
	else if(C[1]!=C[n])(Ans+=I2)%=Mod;
	Ans=Ans*k%Mod;
	Ans=Ans*Ksm(2,m*k)%Mod;
	printf("%lld\n",Ans);
}
```

---

### 题解 9：题解：AT_abc200_f [ABC200F] Minflip Summation

- 作者：_cout_（UID 1585174）
- 发布时间：2026-07-02 10:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3801i1yr

审核题解，管理员辛苦了。

首先第一反应就是转成期望乘方案数，因为转成的排列没有限制。

考虑假如给你一个不含 $?$ 的串，你怎么快速求最少操作次数，不难发现就是 $\min_{num0,num1}$，但是计数时显然这样算很麻烦，就算转成带绝对值的式子也不好求，考虑这是一个 01 串，那么其实可以用 $\lfloor\frac{num0+num1}{2}\rfloor$ 来表示。

我们按位考虑，对于两个相邻的位置，如果其中一个为 $?$，那么它贡献的概率为 $\frac{1}{2}$，贡献期望为 $\frac{1}{4}$，否则如果数字相同期望为 $0$，不同为 $1$。

当 $k\ge 2$ 时，我们需要对前后进行检查。

但你突然发现，这样计算在 $k=1$ 时会出现错误，例如 $00110011$ 时答案为 $2$，但我们刚才算成了 $\frac{3}{2}$，但在 $k\ge2$ 时就不会，唯一区别就是我们对前后的检查，我们需要在这种情况也检查一下来将答案往回加（其实这步没有意义，只是用来凑答案的）。

结束了吗？

显然没有，在 $s=?$，$k=1$ 时会出错，特判一下就行。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int mod=1e9+7;
int qpow(int x,int y)
{
	int res=1;
	while(y)
	{
		if(y&1)
			res=res*x%mod;
		y>>=1;
		x=x*x%mod;
	}
	return res;
}
signed main()
{
	int esp2=qpow(2,mod-2),esp4=qpow(4,mod-2);
	int k,cnt=0,ans=0;
	string s;
	cin>>s>>k;
	int n=s.size();
	s="_"+s;
	//cout<<n<<endl;
	if(s[1]=='?')
		cnt++;
	for(int i=2;i<=n;i++)
	{
		if(s[i]=='?')
			cnt++; 
		if(s[i]=='?'||s[i-1]=='?')
			ans+=esp4,ans%=mod;
		else if(s[i]!=s[i-1])
			ans+=esp2,ans%=mod;
	}
	if((s[1]=='?'||s[n]=='?') && (n!=1||k!=1))
		ans+=esp4,ans%=mod;
	else if(s[1]!=s[n])
		ans+=esp2,ans%=mod;
	//cout<<ans<<endl;
	cout<<ans*k%mod*qpow(2,cnt*k)%mod; 
}
```

看到这里，就点个赞吧。

---

