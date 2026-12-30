# AT_ndpc2026_k 加算と減算

- 难度：提高+/省选−（difficulty=4）
- 标签：背包 DP, 快速数论变换 NTT, bitset
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ndpc2026_k

## 题目描述

给定一个长度为 $N$ 的整数序列 $A = (A_1, A_2, \dots, A_N)$。
你还有一个整数 $x$，初始值为 $0$。

你将进行以下 $N$ 次操作：

- 对于 $i = 1, 2, \dots, N$，每次恰好从以下三种操作中选择一种：
    - 用 $x + A_i$ 替换 $x$。
    - 用 $|x - A_i|$ 替换 $x$。
    - 什么都不做。

请你输出在完成全部 $N$ 次操作后，$x$ 可能的取值个数。

## 输入格式

输入从标准输入给出，格式如下：

>$N$  $A_1$  $A_2$  $\dots$  $A_N$

## 输出格式

输出一个整数，表示 $x$ 在所有操作完成后可能的取值个数。

## 样例

### 样例输入 #1

```text
3
2 7 5
```

### 样例输出 #1

```text
10
```

### 样例输入 #2

```text
10
49 85 36 30 71 65 38 45 73 27
```

### 样例输出 #2

```text
454
```

## 提示

## 部分分

本题存在部分分。

- 如果你能够解决满足 $1 \leq \sum_{i=1}^N A_i \leq 5 \times 10^5$ 的数据，你可以获得 $4$ 分。

## 样例解释 1

例如，你可以通过如下操作得到 $x = 9$：

- 初始时，$x = 0$。
- 第 $i=1$ 次，用 $|x - A_i| = |0 - 2| = 2$ 替换 $x$。
- 第 $i=2$ 次，用 $x + A_i = 2 + 7 = 9$ 替换 $x$。
- 第 $i=3$ 次，什么都不做。

# 约束条件

- $1 \leq N \leq 5 \times 10^5$
- $1 \leq A_i \leq 2 \times 10^6$
- $1 \leq \sum_{i=1}^N A_i \leq 2 \times 10^6$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_ndpc2026_k 加算と減算

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-05-16 16:36
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/69l3kk30

bitset 牛逼。拜谢 bitset。

---

这里将介绍一个代码难度极小的做法。不信你去看我代码。

观察题目，发现 $|x-A_i|$ 中的绝对值没用。因为你如果绝对值有效，则你将之前的操作全部反转即可。于是我们可以扔掉绝对值再在最后加上即可。

然后发现 $\sum\limits_{i=1}^N\le2\times10^6$，考虑用一个 `bitset` 来维护哪些值是可达的，对于重复的数，你用二进制优化多重背包即可。

考虑证明时间复杂度。由于数的和只有 $2\times10^6$，若所有数都各不相同，那么就至多有 $\sqrt{2\times10^6}\approx1414$ 个数。如果有相同的数，那么用二进制优化会使其也至多需要操作 $\sqrt{2\times10^6}$ 次。也即，若设 $S=2\times10^6$，则该算法的时间复杂度为 $O(\frac{S\sqrt S}{w})$，足以通过本题。

:::success[AC code]{open}

[submission link](https://atcoder.jp/contests/ndpc/submissions/75529797)

```
#include<bits/stdc++.h>
using namespace std;
int read(){int x;cin>>x;return x;}
int n;
map<int,int>mp;
bitset<4000001>o;
void work(int x){o=o|(o>>x)|(o<<x);}
int main()
{
	n=read();
	for(int i=1;i<=n;i++)mp[read()]++;
	o[2000000]=1;
	for(auto i:mp)
	{
		int cnt=i.second;
		int k=1;
		while(k<=cnt)
		{
			work(k*i.first);
			cnt-=k;
			k<<=1;
		}
		if(cnt)work(i.first*cnt);
	}
	cout<<(o.count()+1)/2;
	return 0;
}
```

:::

---

### 题解 2：题解：AT_ndpc2026_k 加算と減算

- 作者：Wxb2010（UID 1415227）
- 发布时间：2026-05-09 19:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/78vfnf5x

# 前言

提供一个不用多项式科技的 $O(S\log^2{S})$ 做法，其中 $S=\sum A_i$。也会提一下 $O(\frac{S\sqrt{S}}{w})$ 的做法。

# 解题

## 初步观察

首先这个绝对值很烦人，考虑处理掉。一个绝对值有效，相当于把先前的所有操作的正负号反转。则可以考虑值域扩展到 $[-S,S]$，然后就可以扔掉绝对值了，操作就是 $\pm A_i$。

:::info[一点补充]
当 $x-A_i<0$ 而取到绝对值时，则一定会有一个对称的 $-x+A_i>0$，即可直接满足题意。

这个对称的性质还和最后的常数优化有关。
:::

## 分析

每次操作，其实是在尝试把 $[-S,S-A_i]$ 部分对应或上 $[-S+A_i,S]$，$[-S+A_i,S]$ 部分对应或上 $[-S,S-A_i]$。

考虑类似线段树剪枝的方式。分治处理。

在处理一个区间时，我们用哈希的方式判等，相等自然可以直接退出，不相等就可以递归到两个子区间。

这样暴力地去做，标记一个位置（使之成为 $1$）会花费 $O(\log{S})$ 次查询哈希值，而哈希值需要动态维护，采用 BIT 维护，则做到 $O(\log^2{S})$ 标记一个位置。

对于失败的尝试，其次数不超过成功标记的查询次数（类似线段树分析）$+O(1)$，则总复杂度可控。

做到 $O(S\log^2{S})$，常数很大，赛时通过了 $S=5\times 10^5$ 的部分分。[记录](https://atcoder.jp/contests/ndpc/submissions/75529973)。

## 卡常

这个题目出题人没有卡哈希，单哈不会出错，可以参考我的底数和模数。卡常其实只有两点：

- 每次做两次或是没有必要的，可以直接对称，可以减小接近一半的常数。

- 分治底层直接暴力，我选择的是 $r-l\le 31$ 就直接暴力。

加上上述两个常数优化后，最慢点 960ms。[记录](https://atcoder.jp/contests/ndpc/submissions/75546704)。

## 扩展

事实上，上述做法在处理模意义下的问题：数轴成环，只有 $[0,p)$ 这些数，每次可以 $+A_i$，求最终可以表示多少数。可以不依赖于 $\sum A_i$，而只和模数相关。

本人之前做过操作数 $n=5\times 10^5$，模数 $p=5\times 10^5$，不保证 $\sum A_i$ 的版本，这个做法可以通过。用 $O(\frac{S\sqrt{S}}{w})$ 的做法只能做到 $O(\frac{np}{w})$，难以通过。

## 补充

简单说一下 $O(\frac{S\sqrt{S}}{w})$ 的做法。

考虑这样一个事实：在每**种**数不超过 $2$ 个的情况下，由于 $\sum A_i=S$，则最多只有 $O(\sqrt{S})$ **个**数。而对于超过 $2$ 个的情况，可以利用多重背包的思路优化。

开桶计数每种数有多少个，$\ge 3$ 就合并两个，至多合并 $O(n)$ 次后，就只有至多 $O(\sqrt{S})$ 个数，每种数至多两个。

即操作数仅有 $O(\sqrt{S})$，配合 bitset 暴力即可。[记录](https://atcoder.jp/contests/ndpc/submissions/75531897)。

---

### 题解 3：题解：AT_ndpc2026_k 加算と減算 / ARIS0_0 - 34

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-05-07 21:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9bgx8ce2

## 前言

[AT_ndpc2026_k 加算と減算](https://www.luogu.com.cn/problem/AT_ndpc2026_k)

## 思路

没啥难度（？），瞪眼，发现这个绝对值在滚木，只需要最后再取一遍绝对值即可。

下面是证明：

如果一次操作取了绝对值，并且得到了 $x$，没有绝对值得到的是 $-x$。

- 进行了加法操作，可以对 $-x$ 进行减法操作，$x+y=-(-x-y)$，绝对值相等，逻辑成立。
- 进行了减法操作并没有剪成负的，可以对 $-x$ 进行加法操作。$x-y=-(-x+y)$，其中 $y<x$，绝对值降等，逻辑成立。
- 进行了减法操作并剪成负的又套了绝对值，可以对 $-x$ 进行加法，发现 $|x-y|=-(x-y)=-x+y$，直接相等了，甚至不是绝对值相等，逻辑成立。
- 没有操作，那么你也不操作。

所以我们说明了只需要在最后去一边绝对值也可以取到所有数。

那么我们继续考虑常见思路。我们假设我们所有位置都使用了减法，那么现在操作相当于：

- 加上 $2A_i$。
- 不变。
- 加上 $A_i$。

于是变成了一个背包问题，不过点数太多了，达到了 $2\sum A_i = 4 \times 10^6$ 级别。

于是我们进行一种类二进制拆分的操作。对于每一个点，考虑这个点 $pos$ 可以拿 $x$ 个，拆分方式：

- 如果 $2 \nmid x$，则拆成 $2pos$ 位置增加 $\frac{x - 1}{2}$ 个方案，$pos$ 位置留一个。
- 反之，当前位置留两个，$2pos$ 位置增加 $\frac{x - 2}{2}$ 个。

注意，该拆分操作是从小到大进行的，也就是说拆分当前的需要算上别人拆分给你的。

然后直接朴素背包 dp 即可。

然后是复杂度证明。

设最终 $i$ 可以拿 $cnt_i$ 个，其中 $0 \leq cnt_i \leq 2$，有 $\sum\limits_{i=1}^{2sum}cnt_i \times i = 2sum$，这里就显然了，复杂度是 $\log$ 级别的。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define pii pair<int, int>
#define piii pair<pii, int>
#define fi first
#define se second
const int N = 5e5 + 5, M = 4e6 + 5;

namespace ARIS0_0{
	int n, a[N];
	bitset <M> dp;
	int cnt[M];
	
	void init(){
	}
	void solve(){
		cin >> n; int sum = 0;
		for (int i = 1; i <= n; i ++ ) cin >> a[i], sum += a[i];
		
		for (int i = 1; i <= n; i ++ ) cnt[a[i]] += 2;
		for (int i = 1; i <= (sum << 1); i ++ ){
			if (!cnt[i]) continue;
			if (cnt[i] & 1) cnt[i << 1] += (cnt[i] - 1) / 2, cnt[i] = 1;
			else cnt[i << 1] += (cnt[i] - 2) / 2, cnt[i] = 2;
		}
		
		dp[0] = 1;
		for (int i = 1; i <= (sum << 1); i ++ )
			for (int j = 1; j <= cnt[i]; j ++ )
				dp |= dp << i;
		
		int cnt = 0;
		for (int i = 0; i <= sum; i ++ )
			if (dp[i + sum] || dp[-i + sum])
				cnt ++;
		cout << cnt << "\n";
	}
	void single(){ init(), solve(); }
	void multi(){ init(); int T; cin >> T; while (T -- ) solve(); }
	void idmulti(){ init(); int id, T; cin >> id >> T; while (T -- ) solve(); }
};

signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	ARIS0_0::single();
}
// 你看啊春日的蝴蝶，你看它颤抖着飞越，和风与暖阳倾斜，却冰冷 的季节
// ARIS0_0 - 34
```

---

### 题解 4：AT ndpc K

- 作者：yangyang1000（UID 636442）
- 发布时间：2026-05-05 20:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dcvs0nbq

[AT ndpc 合订本](https://www.luogu.com.cn/article/qmj57c9m)

## K

由数学归纳法可以得到：最终的 $x$ 必定可以表示为 $|\sum\limits_{i\in p}a_i-\sum\limits_{i\in q}a_i|$，其中 $p,q \in S$，$S=\{1,2,\dots,n\}$。

::::info[证明]
用数学归纳法证明：经过任意操作序列，最终 $x$ 可表示为  
$$
x = \left| \sum_{i \in P} A_i - \sum_{i \in Q} A_i \right|,
$$
其中 $P,Q \subseteq \{1,\dots,N\}$ 且 $P \cap Q = \varnothing$。

**初始**：$x_0 = 0$，取 $P=Q=\varnothing$。

**归纳假设**：前 $k$ 步后 $x_k = |S_k - T_k|$，$S_k = \sum_{i\in P_k}A_i$，$T_k = \sum_{i\in Q_k}A_i$，$P_k \cap Q_k = \varnothing$。

**第 $k+1$ 步**，对 $a = A_{k+1}$ 分类：

1. **加**：$x_{k+1} = |S_k - T_k| + a$。  
   - 若 $S_k \ge T_k$：$x_{k+1} = (S_k + a) - T_k$，取 $P_{k+1}=P_k\cup\{k+1\}, Q_{k+1}=Q_k$。  
   - 若 $S_k < T_k$：$x_{k+1} = (T_k + a) - S_k$，取 $P_{k+1}=Q_k, Q_{k+1}=P_k\cup\{k+1\}$。  
   均得 $x_{k+1} = |S_{k+1} - T_{k+1}|$。

2. **减法并做绝对值**：$x_{k+1} = \big| |S_k - T_k| - a \big|$。  
   - 若 $S_k \ge T_k$：$x_{k+1} = |S_k - T_k - a| = |S_k - (T_k + a)|$，取 $P_{k+1}=P_k, Q_{k+1}=Q_k\cup\{k+1\}$。  
   - 若 $S_k < T_k$：$x_{k+1} = |T_k - S_k - a| = |(T_k) - (S_k + a)|$，取 $P_{k+1}=P_k\cup\{k+1\}, Q_{k+1}=Q_k$。  
   形式不变。

3. **什么都不做**：$x_{k+1}=x_k$，取 $P_{k+1}=P_k, Q_{k+1}=Q_k$。

因此对所有 $N$ 成立。  
该表示等价于任意两个子集和之差的绝对值，因为 $|S-T| = |(S \setminus R) - (T \setminus R)|$ 其中 $R = P \cap Q$，且不交子集对 $(P\setminus R, T\setminus R)$ 对应原 $P,Q$。  
故最终 $x$ 的可能值集合为 $\{\,|u-v| \mid u,v \in S\}$，$S$ 为 $a$ 的所有子集和。
::::

推导一下，可以得到最终 $x$ 的可能值集合为 $\{\,|u-v| \mid u,v \in S\}$，$S$ 为 $a$ 的所有子集和。

于是，问题变为求子集和集合 $S$ 和求 $S$ 中任意两元素之差的绝对值所构成的集合大小。

我们分步来解决。

1. 计算子集和集合 $S$。

可以拿分组背包维护，具体的，$f_i=1$ 表示子集和为 $i$ 可达，对每个出现 $cnt_i$ 次的 $i$，使用二进制分组将其转化为若干独立物品，我们还可以更进一步，使用 bitset 优化这个过程，具体就是将 $f$ 改为 bitset，每一次背包完成后将新的 $f$ 使用 bitset 给或起来即可。

这一部分的时间复杂度 $O(\frac{V\log n}{w})$。

2. 求 $S$ 中任意两元素之差的绝对值所构成的集合大小。

注意到 $d=|i-j|$ 可以变为 $i=j+d$ 或者 $j=i+d$，于是只需要判断是否存在 $f_j=1$ 且 $f_{j+d}=1$ 的 $j$ 即可。

定义 $g_k = \sum f_j \times f_{j+k}$，当 $g_k > 0$ 的时候 $k$ 是可以达到的。

这时候我们想将整个式子变为卷积形式，这样可以用 NTT 加速运算，于是有 $h_i=f_{m-i}$，这样 $[x^{m+k}](f*h)=\sum f_i \times f_{i+k}=g_k$。我们就这样得到了 $g$。

这一部分时间复杂度 $O(V\log V)$，总时间复杂度也是 $O(V\log V)$。

```cpp
#include<iostream>
#include<algorithm>
#include<cmath>
#include<bitset>
using namespace std;
#define int long long
const int N = 5e5 + 5;
const int M = (1 << 23) + 5;
const int mod = 998244353;
const int g = 3;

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

const int invg = qpow(g,mod-2);

int n,a[M*2],r[M*2],b[M],c[M*2];
bitset<M> f;

void ntt(int lim,int *a,int flag)
{
	for(int i=0;i<lim;i++) if(i < r[i]) swap(a[i],a[r[i]]);
	for(int mid=1;mid<lim;mid*=2)
	{
		int w = qpow(flag == 1 ? g : invg,(mod-1)/(mid*2));
		for(int i=0;i<lim;i+=mid*2)
		{
			int j = 1;
			for(int k=0;k<mid;k++,j=j*w%mod)
			{
				int x = a[i+k], y = j * a[i+mid+k] % mod;
				a[i+k] = (x + y) % mod, a[i+mid+k] = (x - y + mod) % mod;
			}
		}
	}
}

signed main()
{
    ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
    cin >> n; int sum = 0;
    for(int i=1;i<=n;i++) {int x; cin >> x; b[x]++; sum += x;}
    f[0] = 1;
    for(int i=1;i<M;i++)
        if(b[i])
        {
            int num = b[i];
            for(int j=1;num>0;j<<=1) {int minn = min(num,j); if(i * minn <= sum) f |= f << (i * minn); num -= minn;}
        }
    int l = (int)ceil(log2(2*sum+1)), lg = 1 << l;
	for(int i=0;i<lg;i++) r[i] = (r[i>>1] >> 1) | ((i & 1) << (l - 1));
    for(int i=0;i<=sum;i++) if(f[i]) a[i] = 1, c[sum - i] = 1;
    ntt(lg,a,1); ntt(lg,c,1); for(int i=0;i<lg;i++) a[i] = a[i] * c[i] % mod; ntt(lg,a,-1);
    int ans = 0; for(int i=sum;i<=2*sum;i++) if(a[i]) ans++; cout << ans << '\n';
    return 0;
}
```

---

### 题解 5：题解：AT_ndpc2026_k 加算と減算

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-09-01 19:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3x1ohguk

转自 [Next DP Contest 小记](https://www.luogu.com.cn/article/9gq6cc64)。

与一般的题解不太相同，这是针对有基础选手划分阶段逐步提示的题解。

比较不是题。

::::info[类型]

背包 dp。bitset 优化 dp。

::::

::::info[第一步观察]

想办法去绝对值。把前面的操作反一反就去掉了绝对值。因此可以留到最后处理。这样就可以使用 bitset 来优化转移。

::::

::::info[暴力]

记 $V = 2 \times 10^6$。容易写出一个 $O(\dfrac{nV}{w})$ 的暴力。

::::

::::info[第二步观察]

$\sum A_i \leq 2 \times 10^6$。根据等差数列求和公式，两两不同的 $A_i$ 竟然只有 $O(\sqrt{V})$ 个。

::::

::::info[优化]

开通记录每个数的出现次数，然后二进制分组，每次用 `bitset` 跑背包即可。

::::

::::info[复杂度分析]

考虑二进制分组的复杂度。可以把大数删掉增加小数的个数来增加跑背包的次数，但是由于多跑一次需要的花费是指数级的，最终也不会超出 $O(\sqrt{V})$ 量级。因此复杂度应当在 $O(\dfrac{V\sqrt{V}}{w})$ 级别。可以通过。

::::

::::info[参考代码]

```cpp
#include<bits/stdc++.h>
using namespace std;
bitset<4000005> bs, tmp;
const int maxn = 4000005, dt = 2000000;
int n, x, cnt[2000005];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n;
	bs.set(dt);
	for (int i = 1; i <= n; i++){
		cin >> x;
		cnt[x]++;
	}
	for (int i = 1; i <= dt; i++){
		if (!cnt[i])
			continue;
		int k = cnt[i];
		for (int j = 0; j <= 20; j++){
			if (k < (1 << j))
				break;
			int x = i * (1 << j);
			k -= (1 << j);
			tmp = bs >> x;
			bs |= (bs << x);
			bs |= tmp;
		}
		int x = i * k;
		tmp = bs >> x;
		bs |= (bs << x);
		bs |= tmp;
	}
	cout << ((bs.count() + 1) >> 1);
	return 0;
}
```

::::

---

