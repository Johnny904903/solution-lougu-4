# AT_abc469_e [ABC469E] Pro Exam Eligibility

- 难度：提高+/省选−（difficulty=4）
- 标签：字符串, 二分, 分数规划, 前缀和, 双指针 two-pointer, 决策单调性
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc469_e

## 题目描述

给定一个长度为 $N$ 只包含字符 `o` 和 `x` 的字符串 $S$。  
保证 $S$ 中至少有 $K$ 个 `o`。  
高桥玩了 $N$ 局某种游戏。  
第 $i$ 局，如果 $S$ 的第 $i$ 个字符是 `o`，他就获胜；如果是 `x`，就失败。

高桥选择一对整数 $l$ 和 $r$，使得满足以下条件：

- $1 \leq l \leq r \leq N$
- 从第 $l$ 到第 $r$ 局中，他至少赢了 $K$ 局。

请你求在满足条件的前提下，从第 $l$ 局到第 $r$ 局之间的胜率的最大可能值。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $K$ $S$

## 输出格式

输出一行一个实数，表示答案。与真实答案的绝对误差或相对误差不超过 $10^{-6}$ 的答案将被接受。

## 样例

### 样例输入 #1

```text
10 4
oxooxoxxox
```

### 样例输出 #1

```text
0.6666666666
```

### 样例输入 #2

```text
5 1
xxoxx
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
16 10
xxxoxooooxoxoooo
```

### 样例输出 #3

```text
0.769230769230769
```

## 提示

### 样例解释 1

选择 $(1, 6)$ 作为 $(l, r)$ 时胜率为 $\frac{2}{3}$。  
不可能在满足条件的前提下得到比这更大的胜率。

### 约束条件

- $1 \leq K \leq N \leq 10^6$
- $N$ 和 $K$ 都是整数。
- $S$ 是长度为 $N$ 仅含有字母 `o` 和 `x` 的字符串。
- $S$ 中至少有 $K$ 个 `o`。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：jy_ua（UID 1408311）
- 发布时间：2026-08-02 10:00
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/pu5qfw6v

>> ~~很抽象的 E~~

首先我们必定要知道某一子段的字符数量，不妨用前缀和扫一遍。此时这个子段的**胜率**就可以表示为：

$$
\frac{S_r - S_{l - 1}}{r - l + 1}
$$

其中，$S_i$ 表示前 $i$ 场比赛的胜场总数。

现在我们陷入了一个困境，那就是难以统一**胜率最大**和**胜场数至少为** $K$ 的条件。我们发现，前者是我们所需最大化的目标；而后者是一个约束。

先确定约束显然不好做，因此我们考虑先假定一个胜率来做，即二分**胜率** $p$，判定是否存在一个满足约束的子段，使得子段的胜率高于 $p$。

顺着这个思路下去，我们考虑如何实现判定。我们不妨先形式化一下判定条件，表示为：

$$
\frac{S_r - S_{l - 1}}{r - l + 1} \ge p
$$

然而分母十分令人讨厌，这意味着我们要同时考虑到 $l$ 和 $r$，故尝试移项：

$$
S_r - S_{l - 1} \ge pr - p(l - 1) \\
S_r - pr \ge S_{l-1} - p(l - 1)
$$

分开考虑 $l$ 和 $r$ 后，我们得到了一个极好的性质，那就是我们只要判定是否存在两个点 $l,r$，使得 $l < r$ 且 $S_r-pr \ge S_{l-1} - p(l - 1)$。

于是我们先保证 $l < r$，我们想到可以利用双指针；再考虑后者，我们可以钦定 $r$，此时我们取一个双指针维护好的前缀最小就能达到最优。

此时这题就做完了，总结一下就是二分胜率，用双指针判定是否能满足这个胜率。

:::success[AC 代码]
```
#include <iomanip>
#include <iostream>
#include <utility>
#include <vector>
#define LD long double

const LD EPS = 1e-10;
int n, k;
std::string s;
std::vector<int> pre;
bool Check(LD mid)
{
    LD min = 1e18;
    int l = 1;
    for (int r = 1; r <= n; r++)  // 钦定 r
    {
        while (l <= r && pre[r] - pre[l - 1] >= k)  // 寻找一个最小贡献的 l
        {
            min = std::min(min, pre[l - 1] - mid * (LD)(l - 1));
            l++;
        }
        if (pre[r] - mid * (LD)r >= min) return true;  // 成立
    }
    return false;
}
int main()
{
    std::cin >> n >> k >> s;
    s = '#' + s;
    pre.resize(n + 1, 0);
    for (int i = 1; i <= n; i++) pre[i] = pre[i - 1] + (s[i] == 'o');
    LD l = 0, r = 1;
    while (r - l > EPS)
    {
        LD mid = (l + r) / 2;
        if (Check(mid))
            l = mid;
        else
            r = mid;
    }
    std::cout << std::setprecision(10) << r;
    return 0;
}
```
:::

---

### 题解 2：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：angsaide（UID 1837536）
- 发布时间：2026-08-04 08:20
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/xlgk7imy

# [E](https://atcoder.jp/contests/abc469/tasks/abc469_e) 题题解

题面：给定你一个只包含字符 $\text{o}$ 和字符 $\text{s}$ 的串 $s$，选择一个区间 $[l,r]$，使得区间内 $\text{o}$ 的个数大于 $K$,并最大化 $\frac{cnt_r-cnt_{l-1}}{r-l+1}$ 的值 ($cnt_i$ 表示前 $i$ 个字符中 $o$ 的个数)。

思路：最大化一个值，一看就是二分的题目。我们直接二分，假设我们当前的二分值为 $mid$，有以下式子

$$
\frac{cnt_r-cnt_{l-1}}{r-l+1} \ge mid
$$

整理得

$$
cnt_r- mid \times r \ge cnt_{l-1}- mid \times (l-1)
$$

我们记录一个预处理的数组 $A_i=sum_i-mid \times i$。这样就可以快速计算上述式子是否成立。

由于 $cnt$ 数组是单调不降的，所以满足 $cnt_{l-1} \le cnt_r -K$ 的所有 $l-1$ 一定是连续的一个前缀。我们就可以每次 二分 check 的用 $1$ 个指针从后往前扫，记录最小值，看最小值是否 $\le a_r$，如果是就说明 $mid$ 可行。

二分 $80$ 次精度足够了！

AC code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+10;
int n,k;
char s[N];
int pre[N];
double mid,a[N];
bool check()
{
	
	for(int i=0;i<=n;i++)
	{
		a[i]=pre[i]-mid*i;
	}
	int p=-1;
	double minn=1e18;
	for(int r=1;r<=n;r++)
	{
		int lim=pre[r]-k;
		while(p+1<=n&&pre[p+1]<=lim)
		{
			p++;
			if(a[p]<minn) minn=a[p];
		}
		if(p>=0&&minn<=a[r])
		{
			return true;
		}
	}
	return false;
}

int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>k>>s;
	for(int i=0;i<n;i++)
	{
		pre[i+1]=pre[i]+(s[i]=='o');
	}
	double l=0,r=1;
	for(int i=0;i<80;i++)
	{
		mid=(l+r)/2.0;
		if(check())
		{
			l=mid;
		}
		else
		{
			r=mid;
		}
	}
	cout<<fixed<<setprecision(15)<<l<<'\n';
	return 0;
}
```

> 后记：刚开始以为最优解所选的区间一定恰好包含 $K$ 个字符 $\text{o}$，可是交上去 WA了，说明此想法不可行。

---

### 题解 3：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：ridewindHE（UID 1401911）
- 发布时间：2026-08-04 07:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zmsnorc8

## 题意

给定一个长度为 $n$ 的字符串 $s$，只包含 `o` 和 `x`。你需要选择一个区间，使得区间内 `o` 的个数至少为 $k$，并最大化区间内 `o` 的个数除以区间长度。

## 思路

我们可以二分答案 $x$，判断是否存在区间 $\left[l, r\right]$ 满足 $\dfrac{\text{cnt}_o}{r-l+1} \ge x$ 且 $\text{cnt}_o \ge k$。

我们将第二个式子变形得 $\text{cnt}_o - x \times (r-l+1) \ge 0$，定义每个位置权值：`o` 为 $1-x$，`x` 为 $-x$。

设 $res_i$ 为前缀贡献和，$c_i$ 为前缀 `o` 个数。对右端点 $r$，需要存在 $l$ 满足 $c_{r}-c_{l-1} \ge k$ 且 $res_{r} \ge res_{l-1}$。

我们令 $f_{i}$ 表示前缀 `o` 个数小于等于 $i$ 的最小 $res$ 值。遍历时维护 $f$ 数组，若 $c \ge k$ 且 $res \ge f_{c-k}$ 则答案可行。

## 代码

[code](https://atcoder.jp/contests/abc469/submissions/78037133)

---

### 题解 4：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：stripe_python（UID 928879）
- 发布时间：2026-08-04 18:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rxwjhi78

> 给定长为 $n$ 的 01 串 $S$。设区间 $[l,r]$ 的 $\tt{1}$ 的数目为 $c(l,r)$，求 $\max\limits_{c(l,r) \ge k} \dfrac{c(l,r)}{r-l+1}$。
>
> $n,k \le 10^6$，2 秒，1024 MB。

对 $S$ 做前缀和，设前缀和序列为 $a_i$，则 $c(l,r)=a_r-a_{l-1}$。答案形如 $\dfrac{a_r-a_{l-1}}{r-(l-1)}$。

这个式子形如直线斜率。根据斜率优化的结论，我们只要保留 $(i,a_i)$ 的上凸壳即可得到最优。

我们扫描 $r=1\to n$，用双指针维护最小的 $l$ 使得 $c(l,r) \ge k$，并用单调栈维护 $[1,l]$ 的前缀凸壳。则 $r$ 处的答案一定在凸壳上取得，二分导数即可。

复杂度 $O(n \log n)$。

```cpp line-numbers
const int N = 1e6 + 5;
int n, k, a[N];

bool chk(i64 x1, i64 y1, i64 x2, i64 y2, i64 x3, i64 y3) {
    return (y2 - y1) * (x3 - x2) >= (y3 - y2) * (x2 - x1); 
}
bool chk2(i64 x1, i64 y1, i64 x2, i64 y2, i64 x3, i64 y3) {
    return (y2 - y1) * (x3 - x1) >= (y3 - y1) * (x2 - x1); 
}

void _main() {
    cin >> n >> k;
    for (int i = 1; i <= n; i++) {
        char c; cin >> c;
        a[i] = a[i - 1] + (c == 'o');
    }
    vector<int> st;
    double res = 0;
    for (int i = 1, j = 0; i <= n; i++) {
        for (; j < i && a[j] <= a[i] - k; j++) {
            while (st.size() >= 2) {
                int x = st[st.size() - 2], y = st.back();
                if (!chk(x, a[x], y, a[y], j, a[j])) break;
                st.pop_back();
            }
            st.emplace_back(j);
        }
        if (st.empty()) continue;
        int l = 0, r = (int)st.size() - 2, p = st.back();
        while (l <= r) {
            int mid = (l + r) >> 1;
            int x = st[mid], y = st[mid + 1];
            if (chk2(x, a[x], y, a[y], i, a[i])) p = st[mid], r = mid - 1;
            else l = mid + 1;
        }
        chkmax(res, 1.0 * (a[i] - a[p]) / (i - p));
    } 
    cout << fixed << setprecision(12) << res;
} 
```

---

### 题解 5：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-08-05 11:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zjwx8sob

## 题意简述

给定一个字符串 $s$，定义一个区间 $[l,r]$ 合法当且仅当 $\sum_{i=l}^r [s_i = \texttt{o}] \ge k$。对于所有合法区间 $[l,r]$，求 $\frac{\sum_{i=l}^r [s_i = \texttt{o}]}{r-l+1}$ 的最大值。

## 思路

注意到合法区间存在单调性：若 $[l,r]$ 是合法区间，则 $[l',r'] \supseteq [l,r]$ 也是合法区间，因为区间扩大 $\texttt{o}$ 的数量一定不减。所以每个右端点 $r$ 可选的的左端点最大值 $m_r$ 单调递增，可以使用双指针 $O(n)$ 预处理。

预处理出 $i$ 之前 $\texttt{o}$ 的个数 $c_i$，考虑二分答案，设现在选定答案 $x$，则 $\frac{\sum_{i=l}^r [s_i = \texttt{o}]}{r-l+1}$ 等价于 $c_r - xr \ge c_{l-1} - x(l-1)$。而我们知道 $l-1$ 的取值范围为 $[0,m_r)$，故只需要预计算 $c_i - xi$ 的前缀最小值 $f_i = \min_{j=1}^i c_j - xj$，判断 $f_{m_r - 1} \le c_r - xr$ 即可。若有一个满足，则可以尝试更大的，否则尝试较小的。

注意特判掉 $m_r$ 不存在的情况。

而 $f_i = \min \{f_{i-1}, c_i - xi\}$ 可以在 $O(n)$ 内计算，总时间复杂度为 $O(n \log \frac{1}{\epsilon})$，其中 $\epsilon$ 为所需精度。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr double eps = 1e-7; // 精度
int n, k;
string s;
double l = 0, r = 1, mid;
int cnt[1000007];
int mxl[1000007]; // 合法左端点 -1，cnt[i] - cnt[mxl[i]] >= k
double p[1000007];
double mn[1000007]; // 前缀最小值
bool check(double x) {
  p[0] = mn[0] = 0;
  for (int i = 1; i <= n; i++) {
    p[i] = cnt[i] - x * i;
    mn[i] = min(mn[i - 1], p[i]);
  }
  for (int i = 1; i <= n; i++)
    if (mxl[i] >= 0 && p[i] - mn[mxl[i]] > -eps) // 直接写 >= 0 可能会把 0 误判
      return true;
  return false;
}
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> k >> s;
  for (int i = 1; i <= n; i++)
    cnt[i] = cnt[i - 1] + (s[i - 1] == 'o');
  for (int i = 1, j = 0; i <= n; i++) {
    while (j < i && cnt[i] - cnt[j] >= k)
      j++;
    mxl[i] = j - 1; // 注意这里 j 是第一个 < k 的，减一就是最后一个 >= k 的
    // cerr << mxl[i] << ' ';
  }
  while (r - l >= eps) {
    mid = (l + r) / 2;
    if (check(mid))
      l = mid;
    else
      r = mid;
  }
  cout << fixed << setprecision(7) << l << '\n';
}
```

upd on 26/8/11：修复了时间复杂度的错误。

---

### 题解 6：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：Xue_Zhoujun_RhF6（UID 1341270）
- 发布时间：2026-08-04 19:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/na5s6te1

:::info[题意]
给定一个长 $N\le 10^6$ 的仅由 `o`、`x` 组成的字符串 $S$。任选子串 $S[l..r]$ 满足 $\#\mathrm{o}\ge K$），最大化 $\frac{\#\mathrm{o}}{r-l+1}$。其中字符 `o` 出现的次数为 $\#\mathrm{o}$。
:::

:::info[Hint1]
注意到答案具有单调性。考虑二分答案 $\mathrm{mid}$。
:::

:::info[Hint2]
使用前缀和数组 $\mathrm{cnt}$ 快速 check`o` 的个数。将胜率 $\ge\mathrm{mid}$ 的条件变形，转为贡献之和 $\ge0$（需要构造两种字符的贡献值）。由此计算区间内贡献最值。
:::

:::info[Hint3]
注意到 $\mathrm{cnt}$ 具有单调性。考虑双指针。
:::

:::success[Solution]
先阅读 Hints。

令 $\mathrm{cnt}_i$ 表示前 $i$ 个字符中 `o` 的个数，$\mathrm{pre}_i$ 表示贡献的前缀和。

为了构造出贡献值，先转化条件即使 $\frac{\mathrm{cnt}_r-\mathrm{cnt}_{l-1}}{r-l+1}\ge\mathrm{mid}$。变形，$\mathrm{cnt}_r-\mathrm{mid}\times r\ge\mathrm{cnt}_{l-1}-\mathrm{mid}\times{(l-1)}$。可以发现，固定端点 $r$ 要得到前缀和 $\mathrm{pre}_r=\mathrm{cnt}_r-\mathrm{mid}\times r$，可以令第 $i$ 位的贡献为 $[i=\text{`o'}]-\mathrm{mid}$，于是上段前缀和便以此定义，使得条件成立当且仅当 $\mathrm{pre}_r\ge\mathrm{pre}_{l-1}$。

于是我们二分 `check` 时需找到一区间，先计算贡献前缀和，再利用双指针使得

$$
\left\{
\begin{align}
&\mathrm{pre}_r\ge\mathrm{pre}_{l-1} &\tag{1} \\
&\mathrm{cnt}_r\ge\mathrm{cnt}_{l-1}+K &\tag{2}
\end{align}\right.
$$

其中 $(2)$ 单调，以此为双指针的主要逻辑，期间固定 $r$，增加 $l$，在满足 $(2)$ 的同时记录 $\min(\mathrm{pre}_l)$，再与 $\mathrm{pre}_r$ 比较直到符合 $(1)$ 返回 `true`。若没有满足的，则 `check` 返回 `false`。具体见代码。

时间复杂度 $\mathcal O(N\log_2{10^{6}})$。注意 $\mathrm{mid}$ 为实数，所以迭代二分，算法的常系数暨迭代次数大概在 $20$ 多一些。

空间复杂度 $\mathcal O(N)$。
:::

:::success[关键代码]
```cpp
#define LP(i, n) for (int i = 1; i <= n; ++i)
#define MNS(x, y) (x = min((x), (y)))
int N, K;
char S[MAXN];
int p[MAXN];
ld q[MAXN];
void solve() {
  // #define MULTITEST
  qr(N, K), scanf("%s", S + 1);
  LP(i, N) { p[i] = p[i - 1] + (S[i] == 'o'); }
  ld l = 0., r = 1.;
  q[0]=0.l;
  LP(it, 35) { 
    auto m = (l + r) * 0.5;
    [](auto u) -> bool {
      LP(i, N) { q[i] = q[i - 1] + (S[i] == 'o') - u; }
      ld mn = 35353535350202020202.l;
      for (int l = 0, r = 1; r <= N; ++r) {
        while (l < r && p[r] - p[l] >= K) {
          MNS(mn, q[l]), ++l;
        }
        if (mn <= q[r]) {
          return true;
        }
      }
      return false;
    }(m) ? l = m : r = m;
  }
  printf("%.8Lf",l);
}
```
:::

---

### 题解 7：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-08-04 18:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g250gaxl

记 $p_x$ 为第 $x$ 个 $1$ 的位置。

分数规划，进行二分，答案为 $q$，若合法，则存在满足 $j-i+1\ge k$ 的 $j$，下式成立：

$$\dfrac{j-i+1}{p_j-p_i+1}\ge q$$

$$(j-p_jq)-(i-p_iq)+(1-q)\ge 0$$

设 $f_q(x)=x-p_xq$，那么需要存在 $j-i+1\ge k,f_q(j)-f_q(i)+(1-q)\ge 0$。枚举 $i$ 求后缀最大值。
:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
const int maxn=1e6+10;
const double inf=1e18;
const double eps=1e-9;
int pos[maxn],tot,k;
string s;
double sax[maxn];//suffix max val. doesn't means ■■■ 
double f(double q,int x){
    return x-pos[x]*q;
}
bool check(double q){
    sax[tot+1]=-inf;
    for(int i=tot;i>=1;i--){
        sax[i]=max(sax[i+1],f(q,i));
    }
    bool pd=0;
    for(int i=1;i+k-1<=tot;i++){
        pd|=(sax[i+k-1]-f(q,i)+(1-q)>=0);
    }
    return pd;
}
signed main() 
{
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    int n;
    cin>>n>>k>>s;
    s=" "+s;
    for(int i=1;i<=n;i++){
        if(s[i]=='o')pos[++tot]=i;
    }
    double L=0,R=1;
    while(R-L>eps){
        double mid=(L+R)/2.0;
        if(check(mid))L=mid;
        else R=mid;
    }
    printf("%.9lf",R);
    return 0;
}

```
:::

---

### 题解 8：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：AC_love（UID 186472）
- 发布时间：2026-08-04 16:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cqek5j0i

把 `o` 转化成 $1$，`x` 转化成 $0$，题目实际上是要求包含至少 $K$ 个 $1$ 的区间的最大平均数。

考虑到平均数的分母和长度有关，这个东西很难维护，我们考虑一个类似分数规划的思路：二分这个平均数，给每个位置减去这个平均数，然后判断是否有总和大于等于 $0$ 的子串即可。

如何去找这个子串呢？显然合法区间的右端点移动时，合法的左端点必然是个前缀，且这段前缀长度单调不降。因此我们考虑用双指针维护最大合法左端点位置。我们同时维护前缀和以及前缀和的前缀最小值，每次查询一下右端点的前缀和是否大于左端点的前缀和的前缀最小值即可。

总复杂度 $O(n \log V)$。

---

### 题解 9：AT_abc469_e [ABC469E] Pro Exam Eligibility 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2026-08-04 15:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ef3nri8y

# AT_abc469_e [ABC469E] Pro Exam Eligibility 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc469_e)。

## 题意

给定 01 序列，求找一个区间，使得其和除以长度最大，且和 $\ge k$，输出最大值。

## 思路

和除以长度，这不是平均数吗。那这题不是分数规划吗。

:::info[具体一点]{open}

记原序列为 $A$。考虑二分这个平均数 $t$。

那么每个位置都减去这个 $t$，即这个序列为 $B$。变成了找 $B$ 是否存在一个区间满足和 $\ge0$。

枚举 $r$，把符合条件（$A$ 区间和 $\ge k$）的 $l$ 弄出来，对 $B$ 取 $\min$ 看是不是 $\le B_r$。

满足单调性，可以双指针。

:::

复杂度 $O(nS)$，其中 $S$ 是二分次数，随便设，别太小就行。

## AC 代码

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
const int N=2e6+10;
int n,k;
string s;
double sum[N];
int cnt[N];
bool check(double t)
{
	for(int i=1;i<=n;i++)sum[i]=cnt[i]=0;
    for(int i=1;i<=n;i++)
	{
        int val=(s[i-1]=='o');
        cnt[i]=cnt[i-1]+val;
        sum[i]=sum[i-1]+val-t;
    }
    double res=1e18;int p=0;
    for(int r=1;r<=n;r++)
	{
        while(p<r&&cnt[p]<=cnt[r]-k)res=min(res,sum[p]),p++;
        if(res<=sum[r])return 1;
    }
    return 0;
}
int main()
{
	cin>>n>>k>>s;
    double l=0,r=1;
    for(int _=0;_<60;_++)
	{
        double mid=(l+r)/2;
        if(check(mid))l=mid;
        else r=mid;
    }
	printf("%.12f",l);
    return 0;
}
```

---

### 题解 10：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：wcy110614（UID 834599）
- 发布时间：2026-08-04 10:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/m9op28pf

先将 `o` 看作 $1$， `x` 看作 $0$。

题目转化为找到长度大于等于 $k$ 且平均值最大的区间。

考虑二分平均值 $x$，存在平均值大于等于 $x$ 的区间 $[l, r]$ 即存在 $l, r$ 使得

$$\dfrac{\sum_{i = l} ^r a_i}{r - l + 1} \ge x$$

两边同时乘 $r - l + 1$，原式化为 $\sum_{i = l} ^ r a_i \ge (r - l + 1)x$，移项得

$$\sum_{i = l} ^r (a_i - x) \ge 0$$

用辅助数组 $w_i = a_i - x$，对 $w_i$ 求前缀和，设为 $s$。

原式化为 $s_r\ge s_{l - 1}$。

最后只需再满足 $r - l + 1 \ge k$ 即可。

```cpp
#include <bits/stdc++.h>
#define E(i, l, r) for(int i = l; i <= r; ++ i)
#define F(i, r, l) for(int i = r; i >= l; -- i)
using namespace std;
using P = pair <int, int>;
using db = double;
const int N = 1E6 + 10, MOD = 998244353, inf = 1E9;
int n, k, fl, T = 100, a[N], pos[N];
char ch[N];
db s[N], eps = 1E-9, Min;
int main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> n >> k, Min = inf;
	E(i, 1, n) cin >> ch[i], a[i] = (ch[i] == 'o');
	int cur = 1, res = 0;
	E(i, 1, n) {
		res += (ch[i] == 'o');
		while(res > k || ch[cur] == 'x') res -= (ch[cur] == 'o'), ++ cur;
		if(res >= k) pos[i] = cur;
	}
	db l = 0, r = 1;
	while(T --) {
		db x = (l + r) / 2.;
		Min = inf, fl = 0;
		E(i, 1, n) s[i] = s[i - 1] + a[i] - x;
		E(i, 1, n) {
			if(pos[i] > 0) Min = min(Min, s[pos[i] - 1]);
			if(Min < s[i] + eps) {
				fl = 1;
				break;
			}
		}
		if(fl) l = x;
		else r = x;
	}
	return cout << fixed << setprecision(12) << l << "\n", 0;
}
```

---

### 题解 11：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：ShanLing（UID 566353）
- 发布时间：2026-08-04 18:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x4vspow7

貌似我的做法和官方题解不一样？

首先分治，每一层只处理过分治中点的区间。设当前层对应的区间是 $[l,r]$，$mid=\lfloor\frac{l+r}{2}\rfloor$，下文只讨论这一层中的情况。

对于每个 $x\in [l,mid]$，找到最小的 $y\in [mid+1,r]$（可能不存在），使得区间 $[x,y]$ 中有至少 $k$ 个字符 $\text{o}$，那么区间 $[x,y],[x,y+1],\dots ,[x,r]$ 都是合法的。对 $[mid+1,y]$ 做后缀 $\max$ 维护 $\text{o}$ 占比最大的位置，容易证明选对应 $\text{o}$ 占比更高的位置作为右端点一定更优，就可以对每个 $x$ 快速地找到 $y$。

~~做法就这么简单，说完了~~。说完了吗？没有。仔细思考会发现，占比相等的情况并不好处理。具体地说，设 $mid+1\leq y_1<y_2\leq r$，且 $[mid+1,y_1]$ 和 $[mid+1,y_2]$ 中 $\text{o}$ 的占比相同，那 $y_1$ 和 $y_2$ 谁和 $x$ 匹配能产生更大的答案就需要分类讨论了：

1. $[x,mid]$ 和 $[mid+1,y_1]$ 中 $\text{o}$ 的占比相同。此时选 $y_1$ 和 $y_2$ 的答案相同。

2. $[x,mid]$ 中 $\text{o}$ 的占比更大，此时选 $y_1$ 更优。

3. $[x,mid]$ 中 $\text{o}$ 的占比更小，此时选 $y_2$ 更优。

那怎么办呢？很简单！我们任选一种比较方法（大于等于或大于都行），按上述方法做一遍，再翻转区间做一遍，就一定能找到最大的答案。（应该也可以在占比相等的时候维护最小和最大长度，就只用跑一遍，不过好像跑两遍的代码更好写？）

时间复杂度 $O(n \log n)$.

## 代码
```
#include <bits/stdc++.h>
using namespace std;
const int N=1e6+5;
#define pii pair<int,int>

int n,k;
double ans;
pii a[N],b[N],c[N];
char s[N];

void calc(pii *a,pii *b,int t1,int t2)
{
    for(int i=t1;i>=1;i--)//后缀 max
    {
        c[i]=a[i];
        if(i<t1&&1ll*c[i].first*c[i+1].second<=1ll*c[i+1].first*c[i].second)
            c[i]=c[i+1];
    }
    for(int i=t2;i>=1;i--)
    {
        int j=max(1,k-i);
        if(j>t1)
            break;
        ans=max(ans,1.0*(b[i].first+c[j].first)/(b[i].second+c[j].second));
    }
}

void solve(int l,int r)
{
    if(l==r)
        return;
    int mid=(l+r)>>1;
    solve(l,mid);
    solve(mid+1,r);
    int tl=0,tr=0;
    for(int i=mid;i>=l;i--)//求每个区间的信息
        if(s[i]=='o')
        {
            tl++;
            a[tl]={tl,mid-i+1};
        }
    for(int i=mid+1;i<=r;i++)
        if(s[i]=='o')
        {
            tr++;
            b[tr]={tr,i-mid};
        }
    calc(a,b,tl,tr);//正着做一遍
    calc(b,a,tr,tl);//倒着做一遍
}

int main()
{
    scanf("%d%d%s",&n,&k,s+1);
    if(k==1)//特判
    {
        for(int i=1;i<=n;i++)
            if(s[i]=='o')
            {
                putchar('1');
                return 0;
            }
        putchar('0');
        return 0;
    }
    solve(1,n);
    printf("%.15lf",ans);
    return 0;
}
```

有趣的是，因为数据较弱，只做一遍的代码即可通过所有测试点。（我赛时就是这么过的。）

---

### 题解 12：我为什么往斜优想？

- 作者：zhangjizhi_zako（UID 723989）
- 发布时间：2026-08-04 15:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/azt4iu2a

赛时想远了，没做出来。（不会这种，学到了）

---

先不想怎么求答案，把约束给满足了。

这个东西是简单的，搞一个双指针，第二个指针维护最后的满足条件的左端点就行了。

然后你发现，如果你硬求是非常不好搞的，考虑二分。

怎么二分？

也就是说，给定一个胜率 $p$，问你如何在 $O(n)$ 内判断呢？

我们发现这个东西也不好搞，其根本原因在于要与他比较的东西是个变量，不同的区间这个值不一样。

考虑把这个值变成 $0$。

原本，满足条件时应该满足 $\sum_{i=l}^ra_i\ge (r-l+1)\times p$（$a_i$ 表示该位是否为 `o`），要让后面变成 $0$，你可以把整个区间都减去 $p$，再去统计。

然后你发现你可以先二分，然后把整个序列减去 $p$，再加上刚刚的双指针，就可以在 $O(n)$ 内判断一个胜率是否合法。

复杂度为 $O(nt)$，其中 $t$ 为二分次数，我这里取 $100$。

[Code](https://atcoder.jp/contests/abc469/submissions/78068967)

---

### 题解 13：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-08-04 14:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2uapiyyt

# 题意
有一个 0/1 数组（输入用 `o` 表示 $1$，`x` 表示 $0$），求所有和至少为 $k$ 的区间中平均数最大的，并输出其平均值。

# 做法
注意到本题和 [P10450](https://www.luogu.com.cn/problem/P10450) 十分相似，可沿用该题做法。

首先我们二分答案。设当前二分的答案为 $x$，则将所有数减去 $x$，并判断是否存在一个在原数组中和至少为 $k$ 的区间，在新数组中和大于等于 $0$。

这是个经典的最大子段和问题，可使用前缀和解决。具体地，建立前缀和数组 $sum$，枚举右端点 $r$，则需要找到左端点 $l$ 使 $sum_{l-1}$ 最小，同时区间符合在原数组中和至少为 $k$ 的要求。

注意到 $l$ 越小越容易满足要求，因此满足要求的 $l$ 构成一个前缀，且该前缀的右端点即为从该位置（含）往左数第 $k$ 个 $1$。所以定义 $minsum$ 数组为 $sum$ 的前缀最小值即可。
:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=1000005;
int n,k,a[N],q[N],p,o[N];
double b[N],s[N],ms[N];
inline bool check(double x){ // 检查函数
	for(int i=1;i<=n;i++)b[i]=a[i]-x; // 减平均数
	for(int i=1;i<=n;i++)ms[i]=0;
	for(int i=1;i<=n;i++)s[i]=s[i-1]+b[i],ms[i]=min(ms[i-1],s[i]); // 获取前缀和及其前缀最小值
	double res=-1e10;
	for(int i=1;i<=n;i++){
		int z=o[i];
		if(z<k)continue; // 没有 k 个 1 直接 pass 掉
		res=max(res,s[i]-ms[q[z-k+1]-1]); // 往左 k 个 1
	}
	return res>=0;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		char c;
		cin>>c;
		a[i]=c&1;
		if(a[i])q[++p]=i; // 存储所有 1
	}
	for(int i=1;i<=n;i++)o[i]=upper_bound(q+1,q+p+1,i)-1-q; // 预处理左边最近的 1
	double l=0,r=1;
	for(int i=1;i<=50;i++){ // 实数二分，固定循环 50 次
		double mid=(l+r)/2;
		if(check(mid))l=mid;
		else r=mid;
	}
	cout<<fixed<<setprecision(20)<<l;
	return 0;
}
```
:::

---

### 题解 14：题解：AT_abc469_e [ABC469E] Pro Exam Eligibility

- 作者：anke2017（UID 1076971）
- 发布时间：2026-08-04 11:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/etf54vcb

口胡题解。

观察一会你可以发现你居然没有任何比较好的方法。这很诡异。考虑到题目求的是数值解（而且只要 $10^{-6}$ 的精度），所以我们可以考虑二分答案。设当前二分到 $ans$，将胜利的权值改为 $1-ans$，失败的改为 $-ans$。

二分后，一个区间（去掉 $\ge k$ 次胜利的条件）合法，当且仅当区间前缀和 $\ge 0$。所以考虑将区间前缀和求出来，再预处理出以某个点为左端点时，右端点至少取多少。这时候你发现存在合法区间自然等价于在那个右端点后面，存在一个前缀和值 $\ge$ 当前前缀和值的。由于查询的是后缀，直接预处理后缀 $\max$ 即可。

时间复杂度是 $O(n\log n)$ 的。空间复杂度线性。

---

