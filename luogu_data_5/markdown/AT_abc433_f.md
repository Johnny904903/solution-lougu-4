# AT_abc433_f [ABC433F] 1122 Subsequence 2

- 难度：提高+/省选−（difficulty=5）
- 标签：组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc433_f

## 题目描述

给定一个由数字组成的字符串 $S$。

一个字符串 $T$ 被称为 **1122-字符串**，当且仅当它满足以下所有条件（定义同问题 C）：

- $T$ 是一个非空的数字字符串；
- $|T|$ 是偶数，其中 $|T|$ 表示字符串 $T$ 的长度；
- $T$ 的第 $1$ 到第 $\frac{|T|}2$ 个字符都是相同的数字；
- $T$ 的第 $(\frac{|T|}2+1)$ 到第 $|T|$ 个字符都是相同的数字；
- 将 $T$ 的第 $1$ 个字符代表的数字加 $1$，恰好等于 $T$ 的第 $|T|$ 个字符代表的数字。

例如，`1122`、`01` 和 `444555` 都是 1122-字符串，而 `1222` 和 `90` 不是 1122-字符串。

请计算 $S$ 的**（不一定连续的）子序列**中有多少个是 1122-字符串。由于答案可能很大，请对 $998244353$ 取模。

两个子序列只要抽取的位置不同，即使内容相同，也要分别计数。

## 输入格式

输入由标准输入给出，格式如下：

> $S$

## 输出格式

输出 $S$ 中所有 1122-字符串子序列的个数，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
1122
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
2025
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
0777468889971
```

### 样例输出 #3

```text
30
```

## 提示

### 样例解释 1

以下五个子序列满足条件：

- 从 $S$ 的第 $1$ 和第 $3$ 个字符抽取得到的 `12`
- 从 $S$ 的第 $1$ 和第 $4$ 个字符抽取得到的 `12`
- 从 $S$ 的第 $2$ 和第 $3$ 个字符抽取得到的 `12`
- 从 $S$ 的第 $2$ 和第 $4$ 个字符抽取得到的 `12`
- 从 $S$ 的第 $1$ 到第 $4$ 个字符依次抽取得到的 `1122`

因此输出 $5$。

注意：只要抽取位置不同，即使形成的子序列字符串相同，也分别计数。

### 样例解释 2

可能没有任何子序列是 1122-字符串。

### 数据范围

- $S$ 是一个长度在 $1$ 到 $10^6$ 之间的数字字符串。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：NOIP rp++！|| solution - AT_abc433_f

- 作者：littlebug（UID 541634）
- 发布时间：2025-11-23 16:30
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/c12dvd46

OI 生涯最后一场 abc 了。写篇题解留下个纪念吧。

作为一个非常不会数数题的人，罕见的场切了数数题，保佑我 NOIP 也有这样的运气吧。

---

首先因为每个情况都可以表示为一段 $i$ 拼上一段 $i+1$ 的形式，所以只讨论 $i=1$ 的情况，其它情况都是同理的。

枚举中间的那个 $1$，考虑这个 $1$ 右边的每个 $2$。分别统计这个 $1$ 左边 $1$ 的个数、这个 $2$ 右边 $2$ 的个数，可以得到得到这样的序列：

$$
\underbrace{11 \ldots 1} _{x \text{个}} 1 2 \underbrace{22 \ldots 2} _{y \text{个}}
$$

那么考虑最左边的 $2$（即和 $1$ 相邻的那个 $2$）可能是哪个，以及选几个数（这样可以保证不重不漏），可以得到式子：

$$
\begin{aligned}
& \sum _{i=0} ^y \sum _{j=0} ^{\min(i,x)} \binom x j \binom i j \\
= & \sum _{i=0} ^y \sum _{j=0} ^x \binom x j \binom i j \\
= & \sum _{i=0} ^y \sum _{j=0} ^x \binom x {x-j} \binom i j \\
= & \sum _{i=0} ^y \binom {x+i} x \\
= & \binom {x+y+1} {x+1}
\end{aligned}
$$

第一步是因为 $j>i$ 的部分 $\binom i j = 0$，所以 $\min$ 可以直接丢掉不管；第二步没什么好说的；第三步是范德蒙德恒等式；第四步是【我不知道叫什么】恒等式。

可以参考[组合数学常用的基础恒等式](https://zhuanlan.zhihu.com/p/564797825)。

时间复杂度 $O(n|\Sigma|)$，其中 $|\Sigma|$ 为字符集大小，在本题中为 $10$。精细实现可以做到 $O(n)$ 不过我懒。

---

代码：

```cpp
// === / 走吧 就算我们无法让大雨停下 还有我 陪你在雨里放肆奔跑啊 / ===

int n,nxt[N][10],cnt[N][10];
string s;

il void solve(int __Ti)
{
	read(s),n=s.size(),s="$"+s+"###";
	
	rep(j,0,9) nxt[n+1][j]=n+1;
	rpe(i,n,1) rep(j,0,9) nxt[i][j]=s[i+1]-'0'==j?i+1:nxt[i+1][j],cnt[i][j]=cnt[i+1][j]+(s[i]-'0'==j);
	
	int ans=0,x,y;
	rep(i,1,n) if(s[i]<'9')
	{
		x=cnt[1][s[i]-'0']-cnt[i][s[i]-'0'];
		y=cnt[nxt[i][s[i]-'0'+1]][s[i]-'0'+1]-1;
		if(y<0) continue;
		add(ans,C(x+y+1,x+1));
	}
	
	write(ans);
}
```

---

华风夏韵，洛水天依！

NOIP rp++！

---

### 题解 2：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：Love_Song（UID 1256427）
- 发布时间：2025-11-24 15:04
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/9uoypknv

# 题解：1122-字符串子序列计数

### 题意简述

给定一个字符串 $S$，求前一半字符和后一半字符均完全相同且后一半字符的数字比前一半字符的数字大 $1$ 的子序列个数。

### 思路

记前一半字符的数字为 $c$，则后一半字符的数字为 $c+1$，我们可以找到所有可能的数字对 $(c, c+1)$，其中 $c$ 数字从 $0$ 到 $8$，然后计算包含这些数字对的 $1122$ 字符串子序列的数量。

- 使用双指针，对于每个 $c$ 的位置，计算在其之后有多少个 $c+1$ 的位置
- 对于每个 $c$ 的位置 $a_i$，移动 $j$ 指针直到找到第一个在 $a_i$ 之后的 $c+1$ 的位置
- $cnt$ 表示在 $a_i$ 之后出现的 $c+1$ 的数量
- 计算组合数 $\binom{i+cnt}{cnt-1}$ 并累加到答案

#### 为什么是 $\binom{i+cnt}{cnt-1}$ 呢？

这里提供两种方式说明：

1. ##### 感性理解

   想象你有两种糖果：

   - 红色糖果：代表数字 $c$，你有 $i+1$ 颗（包括一颗特殊的糖果）
   - 蓝色糖果：代表数字 $c+1$，你有 $cnt$ 颗

   你需要把糖果分给小朋友们，但有一个特殊规则：

   **每个拿到红色糖果的小朋友，也必须拿到一颗蓝色糖果**，

   也就是说，红色糖果和蓝色糖果必须**成对分配**。

   **问：有多少种不同的分配方式？**

   这就是 $\binom{i+cnt}{cnt-1}$ 要回答的问题！

   现在的问题是：

   1. 你有一颗特殊的红色糖果（对应代码中固定的那个 $c$），这颗糖果**必须**被分配
   2. 你还有 $i$ 颗普通红色糖果和 $cnt$ 颗蓝色糖果
   3. 你需要确保红色糖果和蓝色糖果**配对分配**

   现在，想象这样一个场景：

   - 你有 $i + cnt$ 个位置
   - 你需要选择 $cnt-1$ 个位置来放置蓝色糖果

   为什么是 $cnt-1$ 个位置？

   - 你总共有 $cnt$ 颗蓝色糖果
   - 但有一颗蓝色糖果会与那颗特殊的红色糖果配对
   - 所以剩下的 $cnt-1$ 颗蓝色糖果需要与普通红色糖果配对

2. ##### 数学理性理解

   根据组合数学中的范德蒙恒等式，我们有：

   $$\sum_{k=1}^{\min(i+1,cnt)} \binom{i}{k-1} \times \binom{cnt}{k} = \binom{i+cnt}{i+1}$$

   **证明**：

   考虑函数 $(1+x)^i \cdot (1+x)^{cnt}$。

   **左边展开**：
   $$(1+x)^i = \sum_{a=0}^i \binom{i}{a} x^a$$
   $$(1+x)^{cnt} = \sum_{b=0}^{cnt} \binom{cnt}{b} x^b$$

   乘积为：
   $$\sum_{n=0}^{i+cnt} \left(\sum_{a+b=n} \binom{i}{a} \cdot \binom{cnt}{b}\right) x^n$$

   **右边展开**：
   $$(1+x)^{i+cnt} = \sum_{n=0}^{i+cnt} \binom{i+cnt}{n} x^n$$

   **比较 $x^{i+1}$ 的系数**：

   左边系数：
   $$\sum_{a+b=i+1} \binom{i}{a} \cdot \binom{cnt}{b}$$

   右边系数：
   $$\binom{i+cnt}{i+1}$$

   令 $k = b$，则 $a = i+1-k$：
   $$\sum_{k} \binom{i}{i+1-k} \cdot \binom{cnt}{k} = \binom{i+cnt}{i+1}$$

   根据组合数对称性 $\binom{i}{i+1-k} = \binom{i}{k-1}$：
   $$\sum_{k} \binom{i}{k-1} \cdot \binom{cnt}{k} = \binom{i+cnt}{i+1}$$

   证毕。

   根据组合数的对称性，我们有：

   $$\binom{i+cnt}{i+1} = \binom{i+cnt}{cnt-1}$$

   因此：

   $$\sum_{k=1}^{\min(i+1,cnt)} \binom{i}{k-1} \times \binom{cnt}{k} = \binom{i+cnt}{cnt-1}$$

### Code

```c++
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e6+5;
const int M=998244353;
string s;
int v[N],inv[N],ans;
// 快速幂 
int qpow(int x,int y){
	int res=1;
	while(y){
		if(y&1)res=res*x%M;
		x=x*x%M;
		y>>=1;
	}
	return res;
}
//预处理阶乘数组和乘法逆元 
void init(){
	v[0]=1;
	for(int i=1;i<N;i++){
		v[i]=v[i-1]*i%M;
	}
	inv[N-1]=qpow(v[N-1],M-2);
	for(int i=N-2;i>=0;i--){
		inv[i]=inv[i+1]*(i+1)%M;
	}
}
//组合数 
int C(int x,int y){
	if(y < 0 || y > x) return 0; // 添加边界检查
	return v[x]*inv[y]%M*inv[x-y]%M;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	init();
	cin>>s;
	int len=s.size();
	for(char c='0';c<='8';c++){
		vector<int>a,b;
		for(int i=0;i<len;i++){
			if(s[i]==c)a.push_back(i);
			if(s[i]==c+1)b.push_back(i);
		}
		if(a.empty()||b.empty())continue;
		int j=0;
		for(int i=0;i<a.size();i++){
			while(j<b.size()&&b[j]<=a[i])j++;
			int cnt=b.size()-j;
			if(cnt>=1){
				ans=(ans+C(i+cnt,cnt-1))%M;//从前i+1个c中选k个从后面cnt个c+1中选k个 
			}
		}
	}
	cout<<ans;
}

---

### 题解 3：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：fish_love_cat（UID 754021）
- 发布时间：2025-11-24 15:27
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/g14il476

赢麻了，前几天刚好学了范德蒙卷积。

---

范德蒙恒等式有一个变式是：

$$\sum_kC_n^kC_m^k=C_{n+m}^{n}$$

利用对称性可以得到最原始的式子，组合意义可以轻松证明，就不说了。

回到原题，考虑枚举每一个串的分界点。

这里我们设 $n$ 为分界点前面包括分界点的某元素出现次数，$m$ 为分界点后面对应元素出现次数。

分界点确定后，方案数就是对于每个 $k$ 前面这个元素中选择 $k-1$ 个与后面对应元素中选择 $k$ 个的方案数之积的和。

列成式子就是：

$$\sum_kC_{n-1}^{k-1}C_m^k=C_{n+m-1}^n$$

这个的推导和上面那个变式差不多，一样利用对称性后就可以得到可以套用最原始式子的形式。

然后 $n$ 和 $m$ 可以前缀和求，预处理组合数，于是可以做到线性。

```cpp
void solve(){
    string s;
    cin>>s;
    int n=s.size();
    s=" "+s;
    for(int i=1;i<=n;i++)
    for(int j=0;j<10;j++)
    qzh[i][j]=qzh[i-1][j]+(j==s[i]-'0');
    for(int i=n;i>=1;i--)
    for(int j=0;j<10;j++)
    hzh[i][j]=hzh[i+1][j]+(j==s[i]-'0');
    int ans=0;
    for(int i=1;i<=n;i++){
        if(s[i]=='9')continue;
        int x=qzh[i][s[i]-'0'];
        int y=hzh[i][s[i]-'0'+1];
        if(x==0||y==0)continue;
        ans+=C(x+y-1,x);
        ans%=mod;
    }
    cout<<ans;
}
// 开战与停战，究竟哪边才正确？哪边才符合正义？
// 能对此感到困惑的人可说还算幸运。大部分的人早就将一切都赌在预定会开始的战争上，所以他们只能相信自己选择的道路才是正义。
```

---

### 题解 4：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：CommandSR（UID 844860）
- 发布时间：2025-11-24 16:43
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/rh5tcztj

## 前置知识：

范德蒙德卷积：

$$\sum_{i=0}^{k}\binom{n}{i} \binom{m}{k-i} = \binom{n+m}{k}$$

这里不做证明，如需要请移步 [oi-wiki](https://oi-wiki.org/math/combinatorics/vandermonde-convolution/)。

## Solution

枚举分界点 $i$，设 $s_i=d$，预处理求出左边 $d$ 的个数 $n$ 和右边 $d+1$ 的个数 $m$。

因为要防止算重，所以我们钦定 $i$ 位置的 $d$ 必须要选，剩下的随便选，但是 $d$ 和 $d+1$ 数量要相同。所以当前对答案的贡献为：

$$\sum_{i=1}^{n}\binom{n-1}{i-1} \binom{m}{i}$$

$$=\sum_{i=1}^{n}\binom{n-1}{n-i} \binom{m}{i}$$

$$= \binom{n+m-1}{n}$$

所以先预处理每个数字的桶的后缀和，枚举每个位置，然后把所有 $\binom{n+m-1}{n}$ 加起来即可。

## Code

```cpp
const int N = 1e6 + 5, mod = 998244353;
int n, cnt[10][N], nct[10], ans, fac[N], invf[N], f[N], g[N];
int qpow(int x, int k) {
	int res = 1;
	while (k) {
		if (k & 1) res = res * x % mod;
		x = x * x % mod, k >>= 1;
	}
	return res;
}
int C(int n, int m) {
	return fac[n] * invf[n-m] % mod * invf[m] % mod;
}
string s;
signed main() {
	FIO cin >> s; n = sz(s), s = " " + s;
	fac[0] = 1, invf[0] = 1;
	F(i, 1, n) fac[i] = fac[i-1] * i % mod;
	invf[n] = qpow(fac[n], mod-2);
	D(i, n-1, 1) invf[i] = invf[i+1] * (i+1) % mod;
	D(i, n, 1) {
		cnt[s[i]-'0'][i]++;
		F(j, 0, 9) cnt[j][i] += cnt[j][i+1];
	}
	F(i, 1, n) {
		nct[s[i]-'0']++;
		if (s[i]=='9') continue;
		int a = nct[s[i]-'0'], b = cnt[s[i]-'0'+1][i+1];
		if (a && b) (ans += C(a+b-1, a)) %= mod;
	}
	cout << ans << '\n';
	return 0;
}
```

---

### 题解 5：题解：AT_abc433_f 1122 Subsequence 2

- 作者：_zhangcx（UID 1651763）
- 发布时间：2025-11-23 08:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/apzpoe6u

简单题。

枚举每一位 $i$，记录 $1\sim i$ 中有多少个 $a_i$，$i+1\sim n$ 中有多少个 $a_i+1$，各扫一遍数组求出来。记前者为 $x$，后者为 $y$，则这一位的贡献就是：

$$
\sum_{j=0}^{\min\{x-1,y-1\}}\binom{x-1}{j}\binom{y}{j+1} = \sum\binom{x-1}{j}\binom{y}{y-1-j}
$$

（即选定 $i$，前面选 $j$ 位，后面选 $j+1$ 位）

考据贡献的实际意义，即 在前 $x-1$ 个物品中选 $j$ 个，在后 $y$ 个物品中选 $(y-1)-j$ 个，总方案数其实就是在 $(x-1)+y$ 个物品中选 $y-1$ 个，贡献即为：

$$
\binom{x-1+y}{y-1}
$$

直接做就完了。

（至于为什么不用考虑 $j$ 个取值，其实就是因为当 $j \gt \min\{x-1,y-1\}$ 时必有 $\binom{x-1}{j}=0$ 或 $\binom{y}{j+1}=0$，显然乘积为零没有贡献）

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long int
#define mset(a, b) memset(a, b, sizeof(a))
const int N= 2e6 + 5, mod = 998244353;
string s;
int n, fac[N], inv[N];
int lt[N], rt[N]; // 左边/右边有几个相同的数
int nxt[N]; // nxt: 向右最近的s[i+1]的下标
int cnt[200], rp[200];
int qpow(int x, int y) {
    int r = 1;
    for (; y; y >>= 1, x = x * x % mod) if (y & 1) r = r * x % mod;
    return r;
}
int comb(int n, int m) {
    if (n < m) return 0;
    return fac[n] * inv[m] % mod * inv[n - m] % mod;
}
main() {
    ios::sync_with_stdio(false), cin.tie(0);
    cin >> s;
    n = s.size(), s = '@' + s;
    fac[0] = inv[0] = 1;
    for (int i = 1; i < N; i++)
        fac[i] = fac[i - 1] * i % mod, inv[i] = qpow(fac[i], mod - 2);
    mset(rp, -1), mset(cnt, 0);
    for (int i = n; i >= 1; i--) nxt[i] = rp[s[i] + 1], rp[s[i]] = i;
    for (int i = 1; i <= n; i++) lt[i] = ++cnt[s[i]];
    mset(cnt, 0);
    for (int i = n; i >= 1; i--) rt[i] = ++cnt[s[i]];
    int ans = 0;
    for (int i = 1; i <= n; i++) if (nxt[i] != -1) {
        int x = lt[i] - 1, y = rt[nxt[i]];
        ans = (comb(x + y, y - 1) + ans) % mod;
    }
    cout << ans << '\n';
    return 0;
}
```

---

### 题解 6：关联板块：计数 -> 组合数变换

- 作者：GY程袁浩（UID 566363）
- 发布时间：2025-12-01 21:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pl1sudj9

强强？！

钦定当前位置为最后一个选择的 $x$，则后面需要选择 $x+1$。

假设前面有 $sa$ 个 $x$，后面有 $sb$ 个 $x+1$，方案数是这么多：

$$
\begin{aligned}
\sum_{i=1}^{\min(sa,sb)} {sa-1 \choose i-1} {sb \choose i}&=\sum_{i=1}^{\min(sa,sb)} {sa-1 \choose sa-1-(i-1)} {sb \choose i}\\
&=\sum_{i=1}^{\min(sa,sb)} {sa-1 \choose sa-i} {sb \choose i}\\
&={sa+sb-1\choose sa}\\
\end{aligned}
$$

第一步由对称性，第二步由范德蒙德卷积。预处理阶乘和逆元即可。

时间复杂度：$O(n \log n+nS)$。$S$ 为字符集大小，本题中 $S=9$。

[通过代码](https://atcoder.jp/contests/abc433/submissions/71184231)。

---

### 题解 7：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：_pig_（UID 989034）
- 发布时间：2025-11-24 19:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8lcnimta

$\text{\Large{Solution}}$

ABC 后朋友告诉我的[范德蒙德卷积](https://oi-wiki.org/math/combinatorics/vandermonde-convolution/)。

令 $p_i$ 表示 $1\sim i$ 中 $a_i$ 的个数，$q_i$ 表示 $i\sim n$ 中 $a_i$ 的个数。

枚举前半段的结尾 $i$ 和前半段的长度 $j$，则答案为

$$\begin{aligned}
ans&=\sum_{i=1}^n \sum_{j=1}^{p_i}\binom{p_i-1}{j-1}\binom{q_{i+1}}{j}\\
&=\sum_{i=1}^n \sum_{j=1}^{p_i}\binom{p_i-1}{j-1}\binom{q_{i+1}}{q_{i+1}-j}\\
&=\sum_{i=1}^n \binom{p_i+q_{i+1}-1}{q_{i+1}-1}
\end{aligned}$$

预处理阶乘即可。

$\text{\Large{Code}}$

```cpp
#include <bits/stdc++.h>
#define int long long
#define x first
#define y second
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef pair <int, int> pii;
typedef pair <int, pii> piii;
const double PI = acos (-1);
const double eps = 1e-10;
const int N = 2e6 + 10, M = 2e5 + 10;
//const int mod = 1e9 + 7;
const int mod = 998244353;

int l[10], r[10];
int cntl[N], cntr[N], fac[N], ne[N][10];
int qmi(int a, int b, int p)
{
    int t = 1;
    while (b)
    {
        if (b & 1) t = t * a % p;
        a = a * a % p;
        b >>= 1;
    }
    return t;
}

signed main()
{
    cin.tie (0);
    cout.tie (0);
    ios::sync_with_stdio (false);
    string s;
    cin >> s;
    int n = s.size ();
    s = " " + s;
    fac[0] = 1;
    for (int i = 1; i <= 2 * n; i++) fac[i] = fac[i - 1] * i % mod;
    for (int i = 1; i <= n; i++)
    {
        int x = s[i] - '0';
        cntl[i] = cntl[l[x]] + 1;
        l[x] = i;
    }
    for (int i = n; i >= 1; i--)
    {
        int x = s[i] - '0';
        cntr[i] = cntr[r[x]] + 1;
        for (int j = 0; j <= 9; j++) ne[i][j] = r[j];
        r[x] = i;
    }
    int ans = 0;
    for (int i = 1; i <= n; i++)
    {
        int x = s[i] - '0';
        if (x == 9) continue;
        ans = (ans + fac[cntl[i] + cntr[ne[i][x + 1]] - 1] * qmi (fac[cntr[ne[i][x + 1]] - 1], mod - 2, mod) % mod * qmi (fac[cntl[i]], mod - 2, mod) % mod) % mod;
    }
    cout << ans << "\n";
    return 0;
}
```

---

### 题解 8：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：light_searcher（UID 724648）
- 发布时间：2025-11-24 17:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6mszctmm

最后一次打 abc 了，罕见地切了数数题（虽然也不是啥难题），写篇题解纪念一下。

首先考虑一个简化版的问题：有一个 $01$ 串，问有多少个长度为偶数的子序列，满足前一半是 $0$，后一半是 $1$。

考虑枚举最后一个 $0$，钦定这个 $0$ 必须选，假设这个位置是 $i$，设 $i$ 前面的 $0$ 的个数为 $c_0$，$i$ 后面的 $1$ 的个数为 $c_1$，那么贡献为：

$$\sum \limits_{i=1}^{\min(c_0,c_1)} \binom{c_0-1}{i-1}\binom{c_1}{i}$$

根据范德蒙德卷积，这个式子就等于 $\binom{c_0+c_1-1}{c_0}$，那么预处理组合数就可以做到 $\mathcal O(n)$。

那么只要把原串中的相邻的数字挑出来，当成 $01$ 串做就好了，每个位置至多被算两次，时间复杂度 $\mathcal O(n)$。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5,mod=998244353;
int n,fac[2*N],inv[2*N],facinv[2*N],ans;
string s,t[15];
void init(){
	fac[0]=inv[1]=facinv[0]=1;
	for(int i=1;i<=2*n;i++) fac[i]=1ll*fac[i-1]*i%mod;
	for(int i=2;i<=2*n;i++) inv[i]=(1ll*inv[mod%i]*(-mod/i)%mod+mod)%mod;
	for(int i=1;i<=2*n;i++) facinv[i]=1ll*facinv[i-1]*inv[i]%mod;
}
int C(int n,int m){
	if(n<0||m<0||m>n) return 0;
	return 1ll*fac[n]*facinv[n-m]%mod*facinv[m]%mod;
}
void solve(string s){
	int n=(int)s.size(),cnt0=0,cnt1=0;
	s=' '+s;
	for(int i=1;i<=n;i++) cnt1+=s[i]-'0';
	for(int i=1;i<=n;i++)
		if(s[i]=='0'){
			cnt0++;
			ans=(ans+C(cnt0+cnt1-1,cnt0))%mod;
		}
		else cnt1--;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>s;
	n=s.size();
	s=' '+s;
	init();
	for(int i=1;i<=n;i++)
		t[s[i]-'0'].push_back('1'),t[s[i]-'0'+1].push_back('0');
	for(int i=1;i<10;i++) solve(t[i]);
	cout<<ans<<'\n';
	return 0;
}

---

### 题解 9：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：Rainsleep（UID 666796）
- 发布时间：2025-11-24 17:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xlxs197q

[博客园](https://www.cnblogs.com/Rainsheep/p/19261889)。枚举前半串结尾，再枚举长度，得到一个组合数相关答案，写出来就是
$$
ans=\sum_{i=1}^{n}\sum_{j = 1}^{\min(c_1,c_2)} \binom{c_1 - 1}{j - 1}\binom{c_2}{j}
$$

其中 $c_1$ 表示 $[1, i]$ 中 $s_i$ 出现的次数，$c_2$ 表示 $[i + 1, n]$ 中 $s_i + 1$ 出现的次数。注意到这个东西可以稍微变一下之后范德蒙德卷积。
$$
ans=\sum_{i=1}^{n}\sum_{j = 1}^{\min(c_1,c_2)} \binom{c_1 - 1}{j - 1}\binom{c_2}{c2-j}=\sum_{i=1}^{n}\binom{c_1+c_2-1}{c_2-1}
$$
预处理阶乘和阶乘逆元即可 $O(1)$ 查组合数，复杂度 $O(n)$。[代码](https://atcoder.jp/contests/abc433/submissions/71195336)。

---

### 题解 10：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：WuMin4（UID 766913）
- 发布时间：2025-11-24 15:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/anfmmb47

~~一定要记住 $\binom{n}{i}=\binom{n}{n-i}$。~~

## 思路

显然可以将字符串包含的数分开考虑，总数仍然为 $O(n)$ 级别。假设现在我们考虑包含数字 $x$ 和 $x+1$ 的字符串数量。

将原字符串中的数字 $x$ 和 $x+1$ 提取出来，把 $x$ 看成 $0$，$x+1$ 看成 $1$，构造出一个新的 $01$ 串 $s$。于是我们现在要找出 $s$ 中满足前一半为 $0$，后一半为 $1$ 的子序列数量。[然而有完全一样的原题](https://www.luogu.com.cn/problem/CF785D)。

考虑枚举满足条件的串的**最后一个 $0$ 的位置**。如果满足条件的串包含 $x-1$ 个 $0$ 和 $x$ 个 $1$，则我们现在要从这个 $0$ 前面选出 $x$ 个 $0$，从后面选出 $x+1$ 个 $1$，方案数为 $\dbinom{c0}{x}\dbinom{c1}{x+1}$。显然 $x$ 最多可以取 $\min(c0,c1)-1$，则总方案数为：

$$
\sum_{x=0}^{\min(c0,c1)-1}\dbinom{c0}{x}\dbinom{c1}{x+1}
$$

可以化为：

$$
\sum_{x=0}^{\min(c0,c1)-1}\dbinom{c0}{x}\dbinom{c1}{c1-x-1}
$$

（是的我既没想到这一步又不记得推论）

考虑[范德蒙德卷积](https://oi-wiki.org/math/combinatorics/vandermonde-convolution/)，即 $\displaystyle\sum_{i=0}^k\binom{n}{i}\binom{m}{k-i}=\binom{n+m}{k}$，则原式变为：

$$
\binom{c0+c1}{c1-1}
$$

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int md=998244353;
string s;
vector<int> ss;
int cl[1000005],cr[1000005],fp[1000005],ifp[1000005],ans;
int fpow(int x,int y,int p){
	int res=1;
	while(y){
		if(y&1)
			res=(res*x)%p;
		x=(x*x)%p,y>>=1;
	}
	return res;
}
int C(int x,int y){
	return fp[x]*ifp[y]%md*ifp[x-y]%md;
}
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	fp[0]=1;
	for(int i=1;i<=1000000;i++)
		fp[i]=(fp[i-1]*i)%md;
	ifp[1000000]=fpow(fp[1000000],md-2,md);
	for(int i=999999;i>=0;i--)
		ifp[i]=ifp[i+1]*(i+1)%md;
	cin>>s;
	for(int i=0;i<=8;i++){
		ss.clear();
		for(int v:s)
			if(v=='0'+i||v=='0'+i+1)
				ss.push_back(v-'0'-i);
		for(int i=0;i<ss.size();i++)
			cl[i]=cr[i]=0;
		for(int i=0;i<ss.size();i++){
			cl[i]=(ss[i]==0);
			if(i) cl[i]+=cl[i-1];
		}
		for(int i=ss.size()-1;i>=0;i--){
			cr[i]=(ss[i]==1);
			if(i!=ss.size()-1) cr[i]+=cr[i+1];
		}
		for(int i=0;i<ss.size();i++){
			if(ss[i]==0)
				ans=(ans+C(cl[i]+cr[i]-1,cr[i]-1))%md;
		}
	}
	cout<<ans;
	return 0; 
}
```

---

### 题解 11：题解：[ABC433F]1122 Subsequence 2

- 作者：dingxiongyue（UID 728614）
- 发布时间：2025-11-23 15:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xjfhiygx

# 题解：[ABC433F]1122 Subsequence 2

## 思路：

预处理出每个位置各个数位出现次数的前缀和、后缀和。记：
$$
pre_{i,j} = pre_{i - 1,j} + [s_i = j]\\
suf_{i,j} = suf_{i + 1,j} + [s_i = j]
$$
对于每个位置 $p$，记 $pre_{p-1,s_p-1}=l,suf_{p+1,s_p}=r$，则该位置对答案的贡献为：
$$
\sum _ {i=1} ^ {\min(l,r)} {l \choose i } {r \choose i-1} = \sum _ {i=1} ^ {\min(l,r)} {l \choose i } {r \choose r-(i-1)}
$$
由范德蒙德卷积，上式等于：
$$
{l+r \choose r-1}
$$

## 代码：

[AC记录]([Submission #71171389 - AtCoder Beginner Contest 433](https://atcoder.jp/contests/abc433/submissions/71171389))

```cpp
#include <iostream>

#define int long long
const int N = 1e6 + 5, mod = 998244353;
int n;
int ans;
int fac[N << 1], ifac[N << 1];
int pre[N][12], suf[N][12];
std::string s;
inline int read() {
    int x = 0, f = 1;
    char ch = getchar();
    while (ch < '0' || ch > '9') {
        if (ch == '-') f = -1;
        ch = getchar();
    }
    while (ch >= '0' && ch <= '9') {
        x = (x << 1) + (x << 3) + (ch ^ 48);
        ch = getchar();
    }
    return x * f;
}

inline void write(int x) {
    if (x < 0) putchar('-'), x = -x;
    if (x > 9) write(x / 10);
    putchar(x % 10 + '0');
}

int qpow(int a, int b) {
    int res = 1;
    while (b) {
        if (b & 1) res = res * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return res;
}

void init() {
    fac[0] = 1;
    for (int i = 1; i <= N + N - 10; i++) 
        fac[i] = fac[i - 1] * i % mod;
    ifac[N + N - 10] = qpow(fac[N + N - 10], mod - 2);
    for (int i = N + N - 11; ~i; i--) 
        ifac[i] = ifac[i + 1] * (i + 1) % mod;
}

int C(int n, int m) {
    if (n < m) return 0;
    return fac[n] * ifac[n - m] % mod * ifac[m] % mod;
}

signed main() {
    init();
    std::cin >> s;
    n = s.length();
    s = " " + s;
    for (int i = 1; i <= n; i++) 
        for (int j = 0; j <= 9; j++) 
            pre[i][j] = pre[i - 1][j] + (s[i] == j + '0');
    for (int i = n; i; i--) 
        for (int j = 0; j <= 9; j++) 
            suf[i][j] = suf[i + 1][j] + (s[i] == j + '0');
    for (int i = 1; i <= n; i++) {
        if (s[i] == '0') continue;
        int l = suf[i + 1][s[i] - '0'], r = pre[i - 1][s[i] - '0' - 1];
        // ans = (ans + C(l + r, l + 1) - (l < r) * C(r, l + 1)) % mod;
        ans = (ans + C(l + r, l + 1)) % mod;
    } 
    write(ans);
    putchar('\n');
    return 0;
} 
```


$$

$$

---

### 题解 12：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：Star_F（UID 1014580）
- 发布时间：2025-11-24 19:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zcgp9osy

~~好像我的式子麻烦了？~~

容易想到将题意转换为：对于所有 $d\in[0,8]$，统计选 $k$ 个 $d$ 且 $k$ 个 $d+1$，且所有 $d$ 在 $d+1$ 之前的子序列总数，最后求和。

我们假设选的最后一个 $d$ 的位置为 $p$，$p$ 前面有 $x$ 个 $d$，$p$ 后面有 $y$ 个 $d+1$。

那么这一部分的方案数为 $\displaystyle \sum_{i=1}^{\min(x+1,y)} \binom{x}{i-1}\times\binom{y}{i}$，相当于在 $p$ 前面选择 $i-1$ 个 $d$，$p$ 后面选择 $i$ 个 $d+1$，凑成一个 $2\times i$ 长度的序列。

如果我们暴力枚举 $i$，时间复杂度 $\mathcal{O}(n^2)$，考虑优化。

这里需要运用到[范德蒙德卷积](https://oi-wiki.org/math/combinatorics/vandermonde-convolution/)：

令 $t=i-1$，则 $i=t+1$。

能够得到：
$$
\sum_{i=1}^{\min(x+1,y)} \binom{x}{i-1}\times\binom{y}{i}=\sum_{t=0}^{\min(x,y-1)} \binom{x}{t}\times\binom{y}{t+1}=\binom{x+y}{x+1}
$$

预处理阶乘和阶乘逆元，$\mathcal{O}(1)$ 求出组合数，时间复杂度 $\mathcal{O}(n\log n)$，瓶颈在于二分求出 $y$。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define DEBUG(x) cerr << #x << " = " << x << endl
#define ll long long
typedef pair <int, int> PII;
typedef unsigned long long ull;
#define fi first
#define se second
mt19937_64 rnd(chrono::steady_clock::now().time_since_epoch().count());
char *p1, *p2, buf[100000];
#define nc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, 100000, stdin), p1 == p2) ? EOF : *p1++)
int rd(){
    int x = 0, f = 1;
    char ch = nc();
    while (ch < 48 || ch > 57){
        if(ch=='-') f = -1;
        ch = nc();
    }
    while (ch >= 48 && ch <= 57)
        x = (x << 3) + (x << 1) + ch - 48, ch = nc();
    return x * f;
}
void wt(int x){
    if(x < 0) putchar('-'),x = -x;
    if(x > 9) wt(x / 10);
    putchar(x % 10 + '0');
}
void wt(int x,char s){
    wt(x),putchar(s);
}
#define rd rd()
namespace Star_F{
    const int mod = 998244353, N = 2000005;
    int fac[N], ifac[N];
    vector<int> pos[20];  
    int qpow(int a, int b) {
        int res = 1;
        for (; b; b >>= 1, a = a * a % mod)
            if (b & 1) res = res * a % mod;
        return res;
    }
    void init() {
        fac[0] = 1;
        for (int i = 1; i < N; i++) fac[i] = fac[i-1] * i % mod;
        ifac[N-1] = qpow(fac[N-1], mod-2);
        for (int i = N-2; i >= 0; i--) ifac[i] = ifac[i+1] * (i+1) % mod;
    }
    int C(int n, int k) {
        if (n < 0 || k < 0 || n < k) return 0;
        return fac[n] * ifac[k] % mod * ifac[n - k] % mod;
    }
    char S[N];
    void Main(){
        init();
        scanf("%s", S);
        int len = strlen(S);
        for (int i = 0; i < len; i++) pos[S[i] - '0'].push_back(i);
        int ans = 0;
        for (int d = 0; d <= 8; d++) {
            int d1 = d + 1;
            int m = pos[d].size(), n = pos[d1].size();
            for (int i = 0; i < m; i++) {
                int cnt = pos[d1].end() - upper_bound(pos[d1].begin(), pos[d1].end(), pos[d][i]);
                ans = (ans + C(cnt + i, i + 1)) % mod;
            }
        }
        printf("%lld\n", ans);
    }
}

signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    int T=1;
    //scanf("%d",&T);
    while(T--) Star_F::Main();
    return 0;
}
```

---

### 题解 13：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：Whalica（UID 1474985）
- 发布时间：2025-11-24 17:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cmdmk1n1

### [Atcoder Beginner Contest 433](https://atcoder.jp/contests/abc433)

#### [F - 1122 Subsequence 2](https://atcoder.jp/contests/abc433/tasks/abc433_f)

组合数学计数题。我们不妨考虑枚举字符串中的数字作为我们要统计的子序列的分段点，设 $a_i$ 表示当前考虑的子序列的第 $i$ 个元素，那么一定有 $s_i = a_i$ 且 $a_i + 1 = a_{i + 1}$，顺着这个思路，我们可以再枚举包含 $s_i$ 的合法子序列的长度的一半 $k$ 。

设 $pre_{i, j}$ 表示前 $i$ 个数字中数字 $j$ 的个数，$suf_{i, j}$ 表示从第 $i$ 个数字往后数字 $j$ 的个数，假设我们枚举到第 $i$ 个数字，记 $A = pre_{i, s_i}, B = suf_{i, s_i}, C = \min(A, B)$，那么包含 $s_i$ 的合法的子序列的的种类数就为：
$$
\sum_{k = 1}^C\binom{A - 1}{k - 1}\binom{B}{k}
$$
这个式子的意思是，枚举子序列长度的一半 $k$，在 $i$ 及之前选 $k$ 个 $s_i$，在 $i + 1$ 及之后选 $k$ 个 $s_i + 1$ 且子序列中一定包含 $s_i$，$C = \min(A, B)$ 是因为要保证两边都有得选 。

这样我们只需要枚举第 $i$ 个元素累加结果即可，但是我们发现对于每个元素都枚举长度是很慢的，于是就需要用到          Vandermonde 恒等式来化简：
$$
\sum_{i = 0}^{k}\binom{n}{i}\binom{m}{k - i}  = \binom{n + m}{k}
$$
而对于原式，我们可以进行如下的化简：
$$
\begin{align}
原式 &= \sum_{k = 1}^C\binom{A - 1}{k - 1}\binom{B}{k}\\
&=\sum_{k = 0}^{C - 1}\binom{A - 1}{k}\binom{B}{k + 1}\\
&=\sum_{k = 0}^{C - 1}\binom{A - 1}{k}\binom{B}{B - k - 1}\\
&=\binom{A + B - 1}{B - 1}
\end{align}
$$
这下就简单多了。我们只需要预处理组合数，然后预处理 $pre$ 数组和 $suf$ 数组，然后求下面的式子即可：
$$
\sum_{i = 1}^{|s|}\binom{A + B - 1}{B - 1}
$$
时间复杂度 $O(N + |s|)$ ，其中 $N$ 是预处理阶乘的最大值 。

---

### 题解 14：题解：AT_abc433_f [ABC433F] 1122 Subsequence 2

- 作者：Re_FYCCCCTA（UID 923403）
- 发布时间：2025-11-24 20:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5x7eq463

[AT_abc433_f [ABC433F] 1122 Subsequence 2](https://atcoder.jp/contests/abc433/tasks/abc433_f)

---

这种分成两段的题目优先考虑枚举分界点：我们枚举 $S_i$，然后统计前半段最后一个字符为 $S_i$ 的 1122 字符串数量。我们设 $pre_i$ 表示在 $i$ 之前 $S_i$ 的数量，$suf_i$ 表示在 $i$ 之后 $S_i+1$ 的数量，则贡献即为：

$$\sum_{j=1}^{\min(pre_i,suf_i)} \binom{pre_i}{j-1} \times \binom{suf_i}{j}$$ 

这是[范德蒙德卷积](https://oi-wiki.org/math/combinatorics/vandermonde-convolution/)的标准形式，化简可得：

$$\sum_{j=1}^{\min(pre_i,suf_i)} \binom{pre_i}{pre_i-j+1} \times \binom{suf_i}{j}=\binom{pre_i+suf_i}{per_i+1}$$

---

[代码](https://atcoder.jp/contests/abc433/submissions/71180328)

---

