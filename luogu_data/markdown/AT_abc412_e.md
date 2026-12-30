# AT_abc412_e [ABC412E] LCM Sequence

- 难度：提高+/省选−（difficulty=4）
- 标签：数论, 枚举, 素数判断
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc412_e

## 题目描述

对于正整数 $n$，定义 $A_n$ 为 $1, 2, \dots, n$ 的最小公倍数。  
给定正整数 $L, R$，请问数列 $(A_L, A_{L+1}, \dots, A_R)$ 中包含多少种不同的整数？

## 输入格式

输入以如下格式从标准输入读入。

> $L$ $R$

## 输出格式

输出数列 $(A_L, A_{L+1}, \dots, A_R)$ 中不同整数的个数。

## 样例

### 样例输入 #1

```text
4 12
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
123456789 123456789
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
99999990000000 100000000000000
```

### 样例输出 #3

```text
310458
```

## 提示

## 限制条件

- $1 \leq L \leq R \leq 10^{14}$
- $R - L \leq 10^7$
- $L, R$ 为整数

## 样例解释 1

枚举 $A_4$ 到 $A_{12}$ 如下：  
- $A_4 = 12$
- $A_5 = 60$
- $A_6 = 60$
- $A_7 = 420$
- $A_8 = 840$
- $A_9 = 2520$
- $A_{10} = 2520$
- $A_{11} = 27720$
- $A_{12} = 27720$

因此，$(A_4, A_5, \dots, A_{12})$ 中包含 $6$ 种不同的整数。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：[ABC412E] LCM Sequence

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-06-29 22:12
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/4pspict6

## 前言

看到 $500$ 分差点吓跑了，结果发现它诈骗我。

## 思路

看题就不难发现，答案就是 $[L + 1, \, R]$ 中的素数幂个数再加 $1$。

**证明**：设这个数为 $x = p_1^{q_1} p_2^{q_2} \dotsb p_m^{q_m}$，其中 $p_i$ 均为互不相等的素数。  
那么当 $m > 1$ 时，只需要有 $p_1^{q_1},\,p_2^{q_2},\,\dotsb,\, p_m^{q_m}$ 的倍数，$A_x$ 加进来就不会改变 LCM，而显然它们都是 $A_{x-1}$ 的因数，所以不会改变 $A_x$。  
而 $m = 1$ 时就不会出现这种情况，因为此时 $x = p_1^{q_1} > x-1$。所以只有 $m = 1$ 才会对答案有贡献，即 $x$ 为素数幂。  
当然，$x = L$ 时必定会对答案有贡献，所以扯开单独算。

那么接下来和素数筛有关，如果不会，出门左转 [P3912](https://www.luogu.com.cn/problem/P3912)。  
当然，那题要欧拉筛，这题埃氏筛即可。

## 实现

强烈建议一行一行看。

求 $[1, \, 10^7]$ 的素数，简单吧！  
其实只要求 $[1, \, \sqrt{R}]$ 的素数。

那么一看 $1 \le L, \, R \le 10^{14}$，$R - L \le 10^7$，能否求出 $[L + 1, \, R]$ 的素数？

这是可以的。对于前面求出的素数 $i$，利用埃氏筛的方法即可。  
具体的，设 $l = ⌈\frac{L}{i}⌉$，$r = ⌊\frac{R}{i}⌋$，那么把 $[l, \, r]$ 中是 $i$ 的倍数的全部打上标记就行了。  
当然要记得特判 $l$ 就是 $i$ 的情况。（其实这就是 [P1835](https://www.luogu.com.cn/problem/P1835)）

于是成功得出了指数为 $1$ 的做法，如果大于 $1$ 呢？是不是可以得出 $i$ 的范围？

答案是肯定的，可以得出 $i \le 10^7$，正好在预处理的素数范围中。

于是设 $k = i^2$，之后不断做 $k \gets k \times i$，如果某一次得到的 $k \in [L + 1, \, R]$，则此时的 $k$ 满足条件。

这样就做完了，统计答案即可。

[Submission](https://atcoder.jp/contests/abc412/submissions/67187120)（然而这份代码预处理了 $[1,\,10^7]$……）

时间复杂度应该是 $O(\sqrt R \log \log \sqrt R + (R - L) \log \log (R - L))$。  
如有错误，欢迎指出。

---

### 题解 2：题解：AT_abc412_e [ABC412E] LCM Sequence

- 作者：zzwdsj（UID 1346586）
- 发布时间：2025-07-06 09:08
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/xlauzxny

~~[测试点下载：测试点.zip](https://vdse.bdstatic.com//192d9a98d782d9c74c96f09db9378d93.mp4?authorization=bce-auth-v1%2F40f207e648424f47b2e3dfbb1014b1a5%2F2021-07-12T02%3A14%3A24Z%2F-1%2Fhost%2F530146520a1c89fb727fbbdb8a0e0c98ec69955459aed4b1c8e00839187536c9)~~

### 思路

先说一个结论：当 $k$ 是 $x,y$ 的倍数，$x,y$ 互质时，$k$ 也是 $x\times y$ 的倍数。

证明：$k$ 是 $x,y$ 的倍数，即 $k$ 是 $x,y$ 的公倍数。因为 $x,y$ 任意一个公倍数是 $\operatorname{lcm}(x,y)$ 的倍数，而 $\operatorname{lcm}(x,y)=x\times y$，所以 $k$，是 $x\times y$ 的倍数。

当 $i$ 可以被分解成 $x\times y(x,y<i)$ 且 $x,y$ 互质，那么根据定义，$a_{i-1}$ 是 $x,y$ 的倍数，所以 $a_{i-1}$ 也是 $i$ 的倍数。也就是说，当 $i$ 可以被以上的方法分解，$a_i=a_{i-1}$。如果不能被分解呢？先看一下什么情况下可以被分解：

设 $i=\prod_{i=1}^{d}p_i^{q_i}$，其中，$p_i$ 是质数，$q_i\in\mathbb{N^+}$。\
如果 $d>1$，显然 $p_1^{q_1}\times \prod_{i=2}^dp_i^{q_i}$ 就是一个合法的分解方式。\
如果 $d=1$，那么 $\forall j\times k=i,j=p_1^u,k=p_1^v(u,v\in\mathbb{N})$。因此 $i$ 不存在分解。

现在再回去看 $i$ 不能被分解的情况，即 $i=p^q$。因为能被分解的数 $a_i$ 不变，所以只考虑不能被分解的数 $i'={p'}^{q'}$，当 $p\not=p'$ 时，不影响 $a_{i-1}$ 是否是 $i$ 的倍数。当 $p'=p$ 时，这些数的最小公倍数为 $p^{q-1}<i$，所以不是 $i$ 的倍数，那么 $a_i\not=a_{i-1}$。

因此，每次遇到 $i=p^q$，$a_i$ 就会产生出一个不同的值。这道题就被转化为了求 $L$ 到 $R$ 有多少个能被表示为 $p^q$ 的数。

### 实现

枚举 $L\le i\le R$，判断 $i$ 是否是 $p^q$。分两种情况判断：

- $q=1$，直接用 Miller–Rabin 判断 $i$ 是否是质数即可。
- $q>1$，此时 $p\le\sqrt{i}$，筛出 $\sqrt{R}$ 以内的质数，标记他们的次幂即可。

### code

[代码链接](https://atcoder.jp/contests/abc412/submissions/67205168)。

---

### 题解 3：题解：AT_abc412_e [ABC412E]  LCM Sequence

- 作者：Exscallop64_（UID 732034）
- 发布时间：2025-06-29 14:02
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/utt6iwe7

## 题目简述

令 $A_n$ 表示 $1 \sim n$ 的最小公倍数，即为 $LCM(1,2,\dots,n)$。

给定 $L$ 和 $R$，求 $A_L,A_{L+1},\dots,A_{R}$ 中有多少个不同的值。

## 思路

在此之前，我先抛出一些该题的性质，以方便后续的思路。

1. 一个 $A$ 序列的重要性质：对于任意的 $i > 1$，有 $A_{i-1} \le A_i$。也就是说，相同的 $A_i$ 一定全部挨在一起。（这个很好理解吧？）

2. 在性质 1 的基础上，答案即为 $1 + \sum\limits_{i=L+1}^{R} [A_i \ne A_{i-1}]$。（加 $1$ 是因为 $A_L$ 需要算为一个不同的值）

3. 对于任意的 $i > 1$，$A_{i} \ne A_{i-1}$ 当且仅当 $i$ 可以表示为 $p^k$ 的形式，其中 $p$ 为质数，$k$ 为正整数。（[证明](https://www.luogu.com.cn/paste/65jw09r7)）

有了以上的性质利用，我们可以推导正解了！

由性质 2、3 我们的答案为 $(L,R]$ 中可以写为 $x = p^k$ 的数的数量加 $1$，现在我们的难点在于如何计算。

考虑对于 $x = p^k$ 分类讨论，令 $P$ 为 $1 \sim \sqrt{R}$ 内的质数数量。

+ 若 $k \ge 2$，则必有 $p \le \sqrt{R} \le 10^7$，所以我们可以先用欧拉筛筛出 $1 \sim \sqrt{R}$ 内的质数，对于每个质数然后暴力枚举 $k$，而 $k$ 至多只有 $\log R$ 级，所以时间复杂度为 $O(\sqrt{R} + P \log R)$。

+ 若 $k = 1$，则 $x = p$，即 $x$ 为质数，此类数的数量即为 $(L,R]$ 内的质数数量，与 P1835 一样。若一整数 $n$ 是合数，则必有一质因子小于等于 $\sqrt{n}$，所以我们可以用 $1 \sim \sqrt{R}$ 内的质数去筛掉 $(L,R]$ 内的合数，剩余的即为质数，复杂度为调和级数，为 $O(P \log (R - L))$。

综上，此题解决了，最后注意一些细节。

~~话说最近的 ABC 似乎都好暴力。~~

## 时间复杂度

+ 时间复杂度：令 $P$ 为 $1 \sim \sqrt{R}$ 内的质数数量，则复杂度为 $O(\sqrt{R} + P \log R)$，实测 $P$ 远远小于 $\sqrt{R}$。

+ 空间复杂度：$O(\sqrt{R})$。

```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;
using i128 = __int128;

const int MAXN = 1e7 + 5;

ll L, R;
int prime[MAXN], tot, B, ans = 1;//注意初始时 ans = 1
bitset<MAXN> vis, flag;//为节省空间我使用了 bitset

void Sieve(int n){//欧拉筛
  for(int i = 2; i <= n; i++){
    if(!vis[i]) prime[++tot] = i;
    for(int j = 1; j <= tot && 1ll * i * prime[j] <= n; j++){//注意爆 int
      vis[i * prime[j]] = 1;
      if(i % prime[j] == 0) break;
    }
  }
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> L >> R; L++;
  B = sqrtl(R);
  Sieve(B);
  for(int i = 1; i <= tot; i++){
    int x = prime[i];
    for(i128 j = 1ll * x * x; j <= R; j *= x){//小心 j *= x 时爆 long long，建议使用 __int128
      if(j >= L) ans++;//在区间内
    }//第一类数
    for(i128 j = (0ll + L + x - 1) / x * x; j <= R; j += x){//(L + x - 1) / x * x 即为第一个大于等于 L 的 x 的倍数
      if(j >= B || vis[j]) flag[j - L] = 1;//这里必须要判断，因为当 L <= x 时 j 可能等于 x，不能筛去
    }//第二类数（筛掉合数）
  }
  for(ll i = L; i <= R; i++){//记得开 long long
    ans += !flag[i - L];//统计质数数量
  }
  cout << ans;
  return 0;
}
``````

---

### 题解 4：题解：AT_abc412_e [ABC412E] LCM Sequence

- 作者：P2441M（UID 1063026）
- 发布时间：2025-07-05 15:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2ck8q6tg

## 题意

定义 $a_n=\operatorname*{lcm}\limits_{i=1}^ni$。给定 $l,r$，求 $a_l,a_{l+1},\cdots,a_r$ 中本质不同的数的个数。$1\leq l\leq r\leq 10^{14}$，$0\leq r-l\leq 10^7$。

## 题解

简单题，vp 时用时比 D 题短……

下面定义 $v_p(n)=\max\limits_{p^k\mid n}k$。

显然 $a_i$ 单调不减，所以我们考察对于哪些 $i$ 会有 $a_i<a_{i+1}$。考虑某个质数 $p$，那么 $v_p(a_i)=\max\limits_{j=1}^iv_p(j)$，所以当且仅当存在质数 $p$，使得 $\forall 1\leq j\leq i,v_p(i+1)>v_p(j)$ 时，$a_i<a_{i+1}$。不难看出，这样的 $i+1$ 一定是 $p^k$ 的形式。

按 $p$ 与 $\sqrt{r}$ 的大小关系进行讨论：

- $p\leq\sqrt{r}$：这些 $p$ 可以线性筛 $\mathcal{O}(\sqrt{r})$ 筛出，然后对于每个 $p$ 暴力跳出 $p^k$ 的位置。
- $p>\sqrt{r}$：对于这些 $p$ 必然有 $k=1$，区间筛把这些 $p$ 筛出来即可。

时间复杂度 $\mathcal{O}((r-l+1)\log{\log{(r-l+1)}})$。

## 代码

```cpp
#include <iostream>
#include <cmath>

using namespace std;

#define lowbit(x) ((x) & -(x))
#define chk_min(x, v) (x) = min((x), (v))
#define chk_max(x, v) (x) = max((x), (v))
typedef long long ll;
typedef pair<int, int> pii;
const int N = 1e7 + 5;
const ll INF = 1e18;

ll l, r;
int sr, ans;
int sz, pr[N / 10];
bool v[N];
bool mark[N];

inline void sieve(int n) {
	for (int i = 2; i <= n; ++i) {
		if (!v[i]) pr[++sz] = i;
		for (int j = 1; j <= sz && i * pr[j] <= n; ++j) {
			v[i * pr[j]] = 1;
			if (i % pr[j] == 0) break;
		}
	}
}

int main() {
    ios::sync_with_stdio(0), cin.tie(0);
    cin >> l >> r, sieve(sr = sqrt(r));
    for (int i = 1; i <= r - l + 1; ++i) mark[i] = 1;
    for (int i = 1; i <= sz; ++i) {
    	int p = pr[i];
    	for (ll j = (l + p - 1) / p * p; j <= r; j += p) mark[j - l + 1] = 0;
    	ll x = p;
    	while (x < l) x *= p;
    	while (x <= r) {
    		mark[x - l + 1] = 1;
    		if (x >= (r + p) / p) break;
    		x *= p;
    	}
    }
    ans = 1;
    for (int i = 2; i <= r - l + 1; ++i) ans += mark[i];
    if (!ans) ++ans;
    cout << ans;
    return 0;
}
```

---

### 题解 5：题解：AT_abc412_e [ABC412E] LCM Sequence

- 作者：xxr___（UID 929151）
- 发布时间：2025-07-05 15:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8c2llw33

发个暴力做法，跑的飞慢。

本文设 $V = \sqrt r$

考虑将 $l \leq i \leq r$ 的所有 $i$ 分解质因数，他们的质因子最多有一个是大于 $\sqrt i$ 的，所以考虑筛出来 $[2,V]$ 的所有质数然后进行埃氏筛。这部分复杂度是小于 $V\log n$ 的。

然后考虑什么时候最小公倍数会变化，就是存在某个质因子的指数要大于之前最大的指数，这个开个桶记录一下即可，但是如果有大于 $V$ 的质因子，显然空间就开不下了，由于时间很紧，所以可以开个 `bitset` 在第一次出现这个质因子的时候把 $[l,r]$ 中所有含有这个质因子的都筛掉。

这样做跑的飞慢，因为复杂度是 $V\log n$ 的，~~虽然跑不满~~。

代码：
```cpp
#include <iostream>
#include <unordered_map>
#include <cmath>
#include <vector>
#include <bitset>
//#define int long long
using ll = long long;
ll l,r;

std::vector <int> vec[10000005];
std::bitset <10000005> vs,re; 
ll pri[2000005],cnt = 0,t[10000005];
int32_t main(){
	std::ios::sync_with_stdio(false);
	std::cin.tie(nullptr);
	std::cin >> l >> r;
	int len = std::sqrt(r);
	for(int i = 2;i <= len; ++ i){
		if(!vs[i]){
			pri[++ cnt] = i;
			for(int j = i * 2;j <= len; j += i){
				vs[j] = 1;
			}
		}
	}
	for(int i = 1;i <= cnt; ++ i){
		ll now = pri[i];
		int cnt = 1;
		while(now < l / pri[i]){
			now *= pri[i];
			++ cnt;
		}
		if(now < l){
			t[pri[i]] = cnt;
		}
	}
	for(int i = 1;i <= cnt; ++ i){
		// j * pri[i] >= l
		// j >= l / pri[i]
		for(ll j = ((l / pri[i]) * pri[i] >= l ? (l / pri[i]) * pri[i] : (l / pri[i] + 1) * pri[i]);j <= r;j += pri[i]){
			vec[j - l + 1].push_back(pri[i]);
		}
	}
	int ans = 0;
	for(int i = 1;i <= r - l + 1; ++ i){
		ll lst = i + l - 1;
		bool turn = false;
		for(auto & it : vec[i]){
			int res = 0;
			while(lst % it == 0){
				++ res;
				lst /= it;
			}
			if(t[it] < res){
				t[it] = res;
				turn = true;
			}
//			std::cout << it << ' ' << res << '\n';
		}
		if(lst != 1 && lst > l && !re[i]){
			turn = true;
			for(ll j = lst;j <= r;j += lst){
				re[j - l + 1] = 1;
			}
//			std::cout << lst << ' ' << 1 << '\n';
		}
//		std::cout << '\n';
		if(turn || (i == 1)) ++ ans;
	}
	std::cout << ans;
	return 0;
} 
```

---

### 题解 6：题解：AT_abc412_e [ABC412E] LCM Sequence

- 作者：See_you_soon（UID 450699）
- 发布时间：2025-11-25 21:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dbloqjq2

[题目链接](https://www.luogu.com.cn/problem/AT_abc412_e)

## 题目大意

指定 $a_{i}$ 代表小于等于 $i$ 全部数的最小公倍数，给你 $l$ 和 $r$ 让你求出在 $l\le i \le r$ 中有几个不同的 $a_{i}$。

## Solution

我们先观察一下样例解释发现一个很有趣的事情，$2$ 和 $3$ 的最小公倍数是 $6$（不从 $1$ 开始算是因为 $1$ 与任何数的最小公倍数都是另一个数）即 $a_{3}=6$，当我们算到 $a_{4}$ 时其实是在 $a_{3}$ 上乘了个 $2$，这样就凑出了 $4$（因为 $a_{4}=2*2*3$），所以可以发现其实当算到 $a_{i}$ 时，保证 $a_{i}$ 中可以凑出 $i$ 时不用更改，直接就是 $a_{i-1}$；否则要往里面乘上个数来满足 $a_{i}$ 是 $i$ 的倍数。

有了上面的发现我们可以得出 $l$ 和 $r$ 中发生变化的情况一定是出现了素数及其幂，如何证明呢？可以用到算数基本定理即一个数可以被拆成 $p_{1}^{c_{1}}p_{2}^{c_{2}}\ldots p_{m}^{c_{m}}$，其中的 $p_{i}$ 为素数，可以发现每次更改时一定是乘上一个素数（因为合数都可以由素数乘出来），只有出现素数的幂时才会必须再乘上这个素数（因为之前已有的素数的次数无法凑出这个数），综上我们只需要处理在 $l$ 到 $r$ 之间出现了几个素数以及素数的幂，不过值得注意的是 $a_{l}$ 也算一个，因为在它之前没有了，它就是这段区间最小公倍数的初始值（后面需要乘素数时都是乘在这里面）。

我们可以先处理指数为 $1$ 的情况（此时其实就是 [P1835](https://www.luogu.com.cn/problem/P1835)），就是筛出 $l$ 到 $r$ 里的素数，由于 $l$ 和 $r$ 的数据范围很大，不能直接处理，但是 $r-l$ 只有 $10^6$，所以我们可以先用线性筛处理出前 $10^7$ 的素数然后把 $l$ 到 $r$ 中能被 $p_{i}$ 整除的标记，即标记 $i*p_{i}(\lceil\frac{l}{p_{i}}\rceil\le i \le\lfloor \frac{r}{p_{i}}\rfloor)$ 为合数，然后统计没被标记出来的就是 $l$ 到 $r$ 之间的素数。然后我们标记这些素数的幂就好了。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e7;
long long l,r,p[N],ans=1,tot;
//l,r是左右边界，p[i]存的是素数，ans统计答案，tot是素数的个数 
bool vis[N],ok[N];
//vis[i]标记素数/合数，ok[i]标记素数的幂 
int main(){
	memset(vis,true,sizeof(vis));
	scanf("%lld%lld",&l,&r);
	l++;//因为一开始我们把ans=1，所以初始左边界不用再算，直接+1 
	for(register int i=2;i<=1e7;i++){//线性筛预处理1e7以内的素数 
		if(vis[i])
			p[++tot]=i;
		for(int j=1;j<=tot && i*p[j]<=1e7;j++){
			vis[i*p[j]]=false;
			if(i%p[j]==0)
				break;
		}
	}
	memset(vis,true,sizeof(vis));//上面的vis[i]标记的是素数，我们初始化后来标记l到r中的合数 
	for(int i=1;i<=tot;i++){
		long long pre=p[i],start=(pre+l-1)/pre*pre,end=r/pre*pre;//左右边界 
		if(start==pre)//如果左右边界正好在这个素数上要向里收缩 
			start+=pre;
		if(end==pre)
			end-=pre;
		for(register long long j=start;j<=end;j+=pre)//标记l到r中的合数 
			vis[j-l]=false;
		long long k=pre*pre;
		for(;k<=r;k*=pre)//标记l到r中素数的幂 
			if(k>=l)
				ok[k-l]=true;
	}
	for(int i=0;i<=r-l;i++) 
		if(vis[i] || ok[i])//如果不是合数或者是素数的幂，答案+1 
			ans++;
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 7：【2】ABC412E - LCM Sequence 解题报告【数学】

- 作者：ExFish（UID 1285208）
- 发布时间：2025-06-28 22:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e0feor33

题意：给你一个区间 $[l,r]$，设 $a_i$ 是 $1$ 到 $i$ 的最小公倍数的值。问当 $l\leq i\leq r$ 时出现过多少个不同的 $a_i$，数据范围满足 $1\leq l,r\leq 10^{14},r-l\leq 10^7$。

这题我主要通过对最小公倍数的变动次数，来统计答案。

### 对原有质因数范围的判定

对于这个题，我们自然想到对 $a_l$ 分解质因数。注意到 $> 10^7$ 的质因子需要再出现一次的话就需要一个 $>10^{14}$ 的数，所以我们考虑所有质因子只考虑 $\leq 10^7$ 的即可。

### 情况：出现原有的质因子

我们发现对于一个可能出现新次数的质因数 $p$，设原先出现次数为 $e$，那么我们要判断是否出现了 $p^e$，$p^{e+1}$，$p^{e+2}$ 等更多的出现次数。我们注意到 $e\ge 2$，那么枚举更多可能出现个数的复杂度就将会是 $\mathcal O(\log_{e}r)$。这是可以接受的。

具体的，我们枚举所有可能的数 $p$，暴力计算是否 $p^x\leq r$，其中 $x$ 是一个从 $e+1$ 开始不断往上枚举的数。当 $p^x$ 有一个倍数是在 $[l,r]$ 之间的，那么我们就证明了会因为 $p^x$ 导致数的变化，统计出这导致的变动次数。

### 情况：出现新的质因子

这个情况相当于 $[l,r]$ 之中出现了质数，那么我们要证明不会出现**不存在的质因子**。

> 证明：假设出现一个 $10^7<p<l$，且 $p^2\leq r$ 的质因子，落在 $[l,r]$ 里。那么我们就会发现，出现了 $10^{14}\leq r$，不可能出现。

所以 $p^2>r$，所以 $l\leq p\leq r$ 就是一个质数。那么我们就可以想一个办法处理出 $l<p\leq r$ 的质数。注意**不能取到 $l$，因为这个质数不会造成修改**。我们想如何统计这个质数。注意我们有一个埃筛，是 $\mathcal O(n\log \log n)$ 的（证明略），我们考虑将 $r-l\leq 10^7$ 这个条件应用。我们发现因为我们可以求出 $\leq 10^7$ 的所有质数，并且其他的质数 $10^7<p$ 是不能用于筛去 $[l,r]$ 内的质数，所以我们可以**只用 $2\leq p\leq 10^7$ 的质数去筛出 $[l,r]$ 内的质数**。这很有用，我们可以精确筛去 $[l,r]$ 内的合数，并且复杂度也是可以接受的。

### 总方法

那么到现在，我们统计了：

- **因为质因数次数增加**导致的变动。
- **因为出现新的质数增加**导致的变动。

这包含了所有的答案，注意出现数量要加上初始数量的 $1$。这样，我们就用不超过 $\mathcal O(n\log n)$ 的复杂度解决问题，这里 $n=r-l$。我们应当可以在要求的时限内通过。

这里给出我的出错位置：

1. 注意 $[l,r]$ 中取 $p$ 倍数需要用好三目运算符，代码里的比较乱，大致就是 $l$ 的下区间要向上取整，$r$ 的上区间要向下取整，可以结合自己的写法。
2. 注意极限可能会出现一个 $10^7\times 10^{14}$ 的乘法，需要开好朋友 `__int128`。
3. 再次强调枚举新质数范围**不要包括 $l$ 范围**，原因见上文。不然你会因为只错一个点破防。
4. 注意到问的是**出现数量**，这个数就是我们求出来的**变动数量**加上 $1$。
5. 还有一个，我们不要乱用 `map`，可以加上一个偏移值 $-l$ 来用数组来存储，不然直接给你卡超时高达 $10000+$ 毫秒。

代码如下：


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e7+10;
int l,r,ans;
int gg(int x,int y){
	if(!y)
		return x;
	return gg(y,x%y);
}
vector<int>Prime;
bool is[N];
int hh[N];
vector<pair<int,int> >l_lcm;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>l>>r;
	memset(is,1,sizeof(is));
	is[0]=is[1]=0;
	for(int i=2;i<=(int)1e7;i++)if(is[i]){
		Prime.push_back(i);
		for(int j=i+i;j<=(int)1e7;j+=i)is[j]=0;
		for(int j=(l%i?(l/i+1)*i:l);j<=(r/i)*i;j+=i)if(j!=i)
			hh[j-l]=1;
	}
	for(auto p:Prime){
		if(p*p>r)
			break;
		int e=0;
		__int128 mul=1;
		while(mul*p<=l){
			++e;
			mul*=p;
		}
		l_lcm.push_back({p,e});
	}
	for(auto v:l_lcm){
		int val=1;
		if(v.second==0)
			val*=v.first;
		for(int i=1;i<=v.second;i++)
			val=val*v.first;
		__int128 mul=val;
		while(mul*v.first<=r){
			val=val*v.first;
			int ll=(l%val?(l/val+1):l/val),rr=r/val;
			ans+=bool(rr-ll+1);
			mul*=v.first;
		}
	}
	for(int j=l;j<=r;j++)
		if(!hh[j-l]&&j>l)++ans;
	cout<<ans+1;
	return 0;
}
```

---

### 题解 8：题解：AT_abc412_e [ABC412E] LCM Sequence

- 作者：WuMin4（UID 766913）
- 发布时间：2025-07-05 10:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0hdqj63v

## [[ABC412E] LCM Sequence](https://atcoder.jp/contests/abc412/tasks/abc412_e)

## 题意

令 $a_i=\text{lcm}(1,2,\cdots,i)$。给出 $l,r$，求 $a_l,a_{l+1},\cdots,a_{r}$ 中不同数字的数量。

## 思路

假如 $a_i\neq a_{i-1}$，那么对于 $i$ 这个数应满足 $\text{lcm}(a_{i-1},i) \neq a_{i-1}$，即将 $i$ 质因数分解后会出现某种质因子数量比 $a_{i-1}$ 中该质因子的数量多。

显然当 $i$ 只有一种质因子时该条件才会成立。于是问题转化为了求 $l,l+1,\cdots,r$ 中可以被表示为 $p^k$（$p$ 为质数） 的 $i$ 的数量。这个问题和 [P1835 素数密度](https://www.luogu.com.cn/problem/P1835) 是类似的。题目中 $r\le 10^{14}$，则一个数的最大质因子不会超过 $10^7$。因此我们只需要求出 $10^7$ 以内的质数，再拿这些质数筛出该区间中的质数并求出可以被表示为 $p^k\pod{k\le 2}$ 的数的个数即可。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int L,R,ans=1;
vector<int> p;
bool vis[10000005],vis2[10000005];
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>L>>R;
	L++;
	for(int i=2;i<=10000000;i++){
		if(!vis[i]) p.push_back(i);
		for(int j=0;j<p.size()&&i*p[j]<=10000000;j++){
			vis[i*p[j]]=true;
			if(i%p[j]==0) break;
		}
	}
	for(int v:p){
		if(v>R) break;
		for(int i=max(2ll,(L-1)/v+1)*v;i<=R;i+=v)
			vis2[i-L]=true;
		int tt=v*v;
		while(tt<=R){
			if(L<=tt) ans++;
			tt*=v;
		}
	}
	for(int i=0;i<=R-L;i++)
		if(!vis2[i]) ans++;
	cout<<ans;
	return 0; 
}
```

---

### 题解 9：题解：AT_abc412_e [ABC412E] LCM Sequence

- 作者：AKCoder（UID 1753377）
- 发布时间：2026-10-25 21:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eg5b6zjh

结论：区间可以表示成 $p^k$ 的个数。

---

由于区间当 $\operatorname{lcm}(a_{i-1},i)\ne a_{i-1}$ 时，会多出 $1$ 的贡献。

满足条件当且仅当它可以表示成 $p^k$。

证明：由于 $a_{i-1}=\operatorname{lcm}(1,2,\ldots,i-1)$，其中每个数都小于 $i=p^k$。

根据 $\operatorname{lcm}$ 的定义，最小公倍数为所对应的素数 $p$ 的指数最大值，显然 $k'<k$，$k'$ 为最小公倍数中素数 $p$ 的最大指数。

所以 $i\nmid a_{i-1}$，即一定满足 $\operatorname{lcm}(a_{i-1},i)>a_{i-1}$。

若 $i$ 可以被写成 $i=p_1^{e_1}p_2^{e_2}\cdots p_m^{e_m}$，其中 $p_1,p_2,\ldots,p_m$ 为互不相同的素数，且 $m\ge2$，则对于每一个 $p_j^{e_j}<i$，又因为这些素数幂两两互素，且每个 $p_j^{e_j}\mid a_{i-1}$，所以：

$$
\prod_{j=1}^m p_j^{e_j}\mid a_{i-1}
$$

所以当 $i$ 可以表示成 $i=p_1^{e_1}p_2^{e_2}\cdots p_m^{e_m}$ 时，一定不会改变 $\operatorname{lcm}$。

所以满足条件当且仅当它可以表示成 $p^k$。

---

题目转化成区间可以表示成 $p^k$ 的个数，可以通过区间筛法解决。

对于 $i < \sqrt r$，考虑线性筛法。

对于 $l < i < r$，考虑像埃氏筛一样筛去。



::::success[code && [submission](https://atcoder.jp/contests/abc412/submissions/80389623)]
```cpp
#include <bits/stdc++.h>

using namespace std;
#define ll long long

ll l, r;

int c[10000000 + 7], sz;
bool b[10000000 + 7], vis[1000000000 + 7];

void init(int n) {
    for (int i = 2; i <= n; i++) {
        if (!b[i]) c[++sz] = i;
        for (int j = 1; j <= sz && (ll)i * c[j] <= n; j++) {
            b[i * c[j]] = true;
            if (!(i % c[j])) break;
        }
    }
}

int main() {
    scanf("%lld%lld", &l, &r);
    init((int)sqrtl(r));
    for (ll i = 1; i <= sz; i++) {
        int p = c[i];
        for (ll j = (l + p - 1) / p * p; j <= r; j += p) vis[j - l + 1] = true;
        ll x = p;
        while (x <= l) x *= p;
        while (x <= r) {
    		vis[x - l + 1] = false;
    		if (x >= (r + p) / p) break;
    		x *= p;
    	}
    }
    ll ans = 1;
    for (int i = 2; i <= r - l + 1; i++) ans += !vis[i];
    printf("%lld\n", ans);
    return 0;
}
```
::::

---

### 题解 10：题解：AT_abc412_e [ABC412E] LCM Sequence

- 作者：zln_（UID 764601）
- 发布时间：2025-07-06 12:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zff9d66l

设 $a_n=p_1^{\alpha_{1,n}} \times p_2^{\alpha_{2,n}}\times ... \times p_m^{\alpha_{m,n}}$，则
$$\operatorname{lcm}(a_1,a_2,...,a_n) = p_1^{\max(\alpha_{1,1},\alpha_{1,2},...,\alpha_{1,n})}
\times 
p_2^{\max(\alpha_{2,1},\alpha_{2,2},...,\alpha_{2,n})}
\times ...\times
p_m^{\max(\alpha_{m,1},\alpha_{m,2},...,\alpha_{m,n})}
$$

设 $f(n)=\operatorname{lcm}(1,2,...,n)$。

因此，$f(n-1)$ 和 $f(n)$ 不同，当且仅当 $n$ 的某个素因子次数大于 $1$ 到 $n-1$ 的所有数中这个素因子的次数最大值，于是考虑每一个素数 $p$ 对答案的贡献。

当 $p$ 的某整数次幂 $p^k$ 在 $[L+1,R]$ 中时，$f(p^k)$ 与 $f(p^k-1)$ 不同，对答案造成一次贡献。

如果筛出所有 $p\in [1,R]$ 并计算所有的 $p$ 的贡献，最大的 $p$ 的大小和 $R$ 差不多，会超时。

发现当 $p$ 较大时，只有 $p^1$ 会产生贡献，所以对较大的 $p$ 和较小的 $p$ 分开处理。当 $p^2\leq R$ 时，枚举 $p^k \in [L+1,R]$ 并标记。这是一部分答案。

然后我们需要知道所有 $p \in [L+1,R]$，只要用所有素数 $p'\leq \sqrt{R}$ 筛一遍 $[L+1,R]$ 中的数，没有被筛到的就是素数，因为如果某个数 $d \in [L+1,R]$ 是一个合数，那 $d$ 一定存在一个素因数 $p'\le \sqrt{d} \le \sqrt{R}$。于是标记这些素数。最后扫一遍 $[L+1,R]$ 中的标记数量，加 $1$ 即是答案。时间复杂度是 $O(\sqrt{R}\log\log\sqrt{R})$。

[附 AC 记录](https://atcoder.jp/contests/abc412/submissions/67187757)

---

### 题解 11：【题解】AT_abc412_e [ABC412E] LCM Sequence

- 作者：lanchenhao2010（UID 763339）
- 发布时间：2025-07-05 11:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ldn7hzu9

## 简要题意

定义 $A_n$ 为 $1...n$ 的前缀 $\operatorname{lcm}$，给定 $L,R$，求对于 $i \in [L,R]$，共有多少个不等的 $A_i$。$1 \le L\le R \le 10^{14}$，$R - L \le 10^7$。

## 解决方法

以下为方便，记 $V = \sqrt{R},N = R - L$。

首先注意到 $A_i$ 的值只在 $i = p^k$（$p$ 为质数）处变化。

证明：一方面，若 $i = p^k$，显然对于任意 $j < i$，$j$ 的质因数分解中 $p$ 的指数至多为 $k - 1$，故 $A_{i - 1}$ 的质因数分解中 $p$ 的指数至多为 $k - 1$，于是 $i$ 对 $A_i$ 产生一个乘 $p$ 的贡献。另一方面，若 $i$ 不能表示成质数的幂，则 $i = p_1^{k_1}...p_n^{k_n}$，其中各项 $p_j^{k_j}$ 均小于 $i$，故 $p_j^{k_j} \mid A_{i - 1}$，于是 $i \mid A_{i - 1}$，$A_i = A_{i - 1}$。

有了这个结论，我们只需要计算 $L + 1\:...\:R$ 中的质数的幂数也即变化次数，再加上 $A_L$ 处的一种便是答案。

发现数据范围 $\le 10^{14}$ 比较奇特，考虑把答案分成两块，一块计算幂次 $k\ge 2 $ 的 $p^k$，由于 $R \le 10 ^{14}$，故这块的 $p \le \sqrt{R} \le 10^7$，用线性筛筛出质数然后暴力乘方算 $R$ 和 $L + 1 - 1$ 对 $p$ 的对数相减即可。

另一块计算在 $k = 1$ 的 $p ^ k$，也即 $L + 1$ 和 $R$ 之间的质数，用类似埃筛的方法，用之前的 $1...10^7$ 的质数筛出这一段的质数即可，因为若其不是质数必有一个不大于 $10^7$ 的质因子。复杂度参考埃筛，是 $\mathcal{O}(N \log \log V)$ 的，顺便可以再上个 bitset 优化一下。

总时间复杂度为 $\mathcal{O}(V + \dfrac{V}{\ln V} \log R + \dfrac{N \log \log V}{w}) = \mathcal{O}(V +\dfrac{N \log \log V}{w})$，可以通过。

## AC代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int lty = 10000000;
bitset<lty + 5> bb;
long long L,R;
int v[lty + 5],p[lty + 5];
int cnt = 0;
long long ans = 1;
inline int llg(long long x,long long y){
	long long xx = 1;
	int ans = 0;
	while(xx <= y / x) ans++,xx *= x;
	return ans;
}
inline void up(long long x){
	if(L <= x && x <= R) ans--;// 这里是扣掉第一部分计算到的幂次为一的质数，防止在第二部分被重复计算。
	ans += llg(x,R) - llg(x,L - 1);
}
inline void init(){
	for(int i = 2;i <= lty;i++){
	    if(!v[i]) v[i] = p[++cnt] = i,up(i);
		for(int j = 1;j <= cnt && i <= lty / p[j];j++){
			v[i * p[j]] = p[j];
			if(v[i] == p[j]) break;
		}
	}
}
int main(){
	scanf("%lld%lld",&L,&R);
	L++;
	init();
	for(int i = 1;i <= cnt;i++){
		long long j,m;
		if(m = L % p[i]) j = L + p[i] - m;
		else j = L;
		j = max(j,(long long)p[i] * p[i]);
		for(;j <= R;j += p[i]){
			bb.set(j - L);
		}
	}
	ans += R - L + 1 - bb.count();
	printf("%lld",ans);
	return 0;
}
```

---

