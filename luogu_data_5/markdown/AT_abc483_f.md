# AT_abc483_f [ABC483F] Sum of Mod of Linear

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 根号分治
- 提供者：洛谷
- 时间限制：2500 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc483_f

## 题目描述

给定整数 $ N,Q $，以及两个长度均为 $ N $ 的整数序列 $ A=(A_1,A_2,\ldots,A_N), B=(B_1,B_2,\ldots,B_N) $。

你需要回答 $ Q $ 次询问。每次询问给定一个整数 $ x $，求 $ \displaystyle \sum_{i=1}^N ((x+A_i) \bmod B_i) $ 的值。

## 输入格式

从标准输入读入数据，格式如下：

> $ N $  
> $ A_1 $ $ B_1 $  
> $ A_2 $ $ B_2 $  
> $ \vdots $  
> $ A_N $ $ B_N $  
> $ Q $  
> $ \text{query}_1 $  
> $ \text{query}_2 $  
> $ \vdots $  
> $ \text{query}_Q $

其中，第 $ i $ 次询问 $ \text{query}_i $ 的格式如下：

> $ x $

## 输出格式

输出 $ Q $ 行。

第 $ i $ 行 $ (1\le i\le Q) $ 输出询问 $ \text{query}_i $ 的答案。

## 样例

### 样例输入 #1

```text
3
1 3
2 5
0 1
5
0
1
2
3
200000
```

### 样例输出 #1

```text
3
5
4
1
2
```

### 样例输入 #2

```text
3
2 3
5 7
0 9
4
9
3
6
17
```

### 样例输出 #2

```text
2
6
12
10
```

### 样例输入 #3

```text
8
0 10
3 8
1 3
5 7
4 8
4 9
2 6
5 7
7
130140
70510
22719
104735
119072
127841
191631
```

### 样例输出 #3

```text
16
21
31
29
19
21
27
```

## 提示

## 样例 1 解释

各次询问的答案如下：

- 第 $ 1 $ 次询问中，$ x=0 $，答案为 $ ((0+1)\bmod 3)+((0+2)\bmod 5)+((0+0)\bmod 1)=1+2+0=3 $。
- 第 $ 2 $ 次询问中，$ x=1 $，答案为 $ ((1+1)\bmod 3)+((1+2)\bmod 5)+((1+0)\bmod 1)=2+3+0=5 $。
- 第 $ 3 $ 次询问中，$ x=2 $，答案为 $ ((2+1)\bmod 3)+((2+2)\bmod 5)+((2+0)\bmod 1)=0+4+0=4 $。
- 第 $ 4 $ 次询问中，$ x=3 $，答案为 $ ((3+1)\bmod 3)+((3+2)\bmod 5)+((3+0)\bmod 1)=1+0+0=1 $。
- 第 $ 5 $ 次询问中，$ x=200000 $，答案为 $ ((200000+1)\bmod 3)+((200000+2)\bmod 5)+((200000+0)\bmod 1)=0+2+0=2 $。

## 数据范围

- $ 1\le N\le 5\times 10^5 $。
- $ 0\le A_i < B_i \le 5\times 10^5 $。
- $ 1\le Q\le 2\times 10^5 $。
- $ 0\le x\le 5\times 10^5 $。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc483_f [ABC483F] Sum of Mod of Linear

- 作者：LeslieDantes（UID 677089）
- 发布时间：2026-11-11 11:21
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/lqjynnlf

## 前言

本文的思路参考了 Atcoder 的官方题解，但是内容由作者独立完成，而不是直接翻译官解，使用 AI 修正了排版和格式问题。

推荐大家完成本题后继续做 [CF1553F](https://www.luogu.com.cn/problem/CF1553F)，思路类似但更为灵活。

## 题意

给定长度为 $n$ 的两个序列 $A,B$，多次询问，每次给定 $x$，求 $\sum_{i=1}^N\big((x+A_i)\bmod B_i\big)$。

## 题解

注意到 $(x+A_i)\bmod B_i=x+A_i-B_i\left\lfloor\dfrac{x+A_i}{B_i}\right\rfloor$，前半部分显然是好算的，等于 $nx+\sum A_i$，关键是算后半部分 $\sum B_i\left\lfloor\dfrac{x+A_i}{B_i}\right\rfloor$。

注意到 $x$ 在一个长为 $B_i$ 的周期内时，$(A_i,B_i)$ 对答案的贡献相同，所以可以考虑差分。令 $f(x)=\sum B_i(\left\lfloor\dfrac{x+A_i}{B_i}\right\rfloor-\left\lfloor\dfrac{x-1+A_i}{B_i}\right\rfloor)$，那么对于每个 $i$，只有当 $x+A_i$ 恰好是 $B_i$ 的倍数时才会对 $f(x)$ 产生 $B_i$ 的贡献。而题目保证 $x \le 5 \times 10^5$，所以比较自然地可以想到枚举每个 $B_i$，将所有 $f_{kB_i-A_i}$ 加上 $B_i$，单次枚举的复杂度是 $O(\frac{Maxn}{B_i})$ 的，其中 $Maxn$ 是所有询问 $x$ 的最大值。我们希望总时间复杂度是调和级数 $O(n\log n)$ 的，但是题目不保证 $B_i$ 相同，这样算还是 $O(n^2)$ 的。

较小的 $B_i$ 会造成更多的计算次数，但是我们发现重复的二元组 $(A_i,B_i)$ 是可以合并起来一起计算的（具体实现只要开一个 `map` 就行了），去重后**每个 $B_i$ 至多有 $B_i$ 个对应的 $A_i$**，也就是**最多被计算 $B_i$ 次**。感性地想时间复杂度应该不会很大，比如耗时最多的 $2$ 只会算 $2$ 次。

事实上时间复杂度是 $O(Maxn \sqrt{n})$ 的。考虑最坏情况下，最小的那些 $B_i$ 都用满了 $B_i$ 次，这样一来最多有 $O(\sqrt{n})$ 种 $B_i$（设最大的 $B_i$ 为 $c$，那么 $1+2+\dots+c \le n$），时间复杂度就是 $O(\sum_{i=1}^{\sqrt{n}} i\left\lfloor\dfrac{Maxn}{i}\right\rfloor)=O(Maxn \sqrt{n})$ 的。而且非最坏情况下用时会远小于这个值，足以通过本题。

总结一下思路，先用 `map` 对所有二元组 $(A_i,B_i)$ 去重，然后将所有 $f_{kB_i-A_i}$ 加上这个二元组的出现次数乘以 $B_i$，最后对 $f$ 求前缀和还原差分数组，询问时答案即为 $nx+\sum A_i-f_x$。

## 代码

```cpp
#include<iostream>
#include<map>
using namespace std;
typedef long long ll;
const int m = 5e5;
map<pair<int , int> , int> cnt;
map<pair<int , int> , int>::iterator it;
ll f[500005];
int main()
{
	int n; cin >> n;
	ll s = 0;
	for (int i = 1; i <= n; i++)
	{
		int x , y; scanf("%d%d" , &x , &y);
		s += x;
		cnt[{x , y}] ++;
	}
	for (it = cnt.begin(); it != cnt.end(); it++)
	{
		int x = it -> first.first , y = it -> first.second , c = it -> second;
		for (int j = y - x; j <= m; j += y)
			f[j] += 1ll * c * y;
	}
	for (int i = 1; i <= m; i++) f[i] += f[i - 1];
	int q; cin >> q;
	while (q --)
	{
		int x; scanf("%d" , &x);
		printf("%lld\n" , 1ll * x * n + s - f[x]);
	}
	return 0;
}

//夹带私货：强烈推荐大家看姜文导演的7部电影，部部都是经典，尤其是《让子弹飞》《太阳照常升起》和《一步之遥》直接封神！
```
祝大家 NOIP RP++！

---

### 题解 2：题解：AT_abc483_f [ABC483F] Sum of Mod of Linear

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-11-10 13:22
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/8ad5z00f

对于比较大的模数，我们考虑离线。

枚举 $x$。既然模数比较大，那么产生 $\bmod b$ 的次数也比较少。

我们预处理 $\mathcal D_i=\{x|x=kb_i-a_i,k\in\mathbb N^*,kb\ge a_i\}$。这些点就是产生取模的点。因此经过这些点就把当前答案 $-b_i$。

对于比较小的模数，按照 $b$ 分组为 $G_b$，我们设 $sum_{u,v}$ 表示 $b_i=u,x\bmod b=v$ 的答案。$cnt_{u,v}$ 表示 $G_u$ 内 $a\bmod u=v$ 的个数。

满足 $sum_{u,v}=\displaystyle\sum_{a\in G_u}(v+a)\bmod u=\sum_{r=0}^{u-1}cnt_{u,r}(v+r)\bmod u$。然后枚举 $u$，查询 $sum_{u,x\bmod u}$。


我们考虑复杂度分治。

我们设阈值为 $B$，设 $a_i,b_i\le W$，那么复杂度：

$$O\left(B^3+N\log N+Q\log Q+W+\dfrac{NW}B+QB\right)$$

难以完美平衡。因此我们尝试尽可能让 $B$ 大，因为 $W\approx 2.5N$。

我这里 $B=900$，擦限卡过。

对 $b_i\le B$ 的去重，就能快一些。


```cpp
#include<bits/stdc++.h>
#define endl '\n'
using namespace std;
#define fir(i, l, r) for(int i = l; i <= r; i++)
#define fpr(i, r, l) for(int i = r; i >= l; i--)
const int maxn = 5e5 + 10;
int a[maxn], b[maxn], ub[maxn];
const int B = 900;
long long val[B + 10][B + 10], ans[maxn], sum[B + 10][B + 10], cnt[B + 10], pf[maxn];
array <int, 2> x[maxn]; 
basic_string <int> vec[maxn], v[maxn];
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    int n, q, sa = 0, mx = 0;
    cin >> n;
    fir(i, 1, n) cin >> a[i] >> b[i], a[i] %= b[i], sa += a[i], vec[b[i]] += a[i];
    cin >> q;
    fir(i, 1, q) cin >> x[i][0], x[i][1] = i, mx = max(mx, x[i][0]);
    fir(i, 1, B){
        fir(j, 0, i - 1) cnt[j] = 0;
        for(auto j : vec[i]) cnt[j]++;
        fir(j, 0, i - 1){
            fir(r, 0, i - 1) sum[i][j] += 1ll * cnt[r] * ((j + r) % i);
        }
    }
    sort(x + 1, x + q + 1);
    int cnt = 0, tot = 0;
    fir(i, 1, n){
        if(b[i] <= B){
            ub[++tot] = b[i];
            continue ;
        }
        cnt++;
        for(int p = b[i] - a[i]; p < maxn; p += b[i]) v[p].push_back(b[i]);
    }
    sort(ub + 1, ub + tot + 1);
    tot = unique(ub + 1, ub + tot + 1) - ub - 1;
    int lax = 0;
    long long f = 0;
    fir(i, 1, n) if(b[i] > B) f += a[i];
    pf[0] = f;
    fir(i, 1, mx){
        f += cnt;
        for(auto j : v[i]) f -= j;
        pf[i] = f;
    }
    fir(i, 1, q){
        auto [xx, id] = x[i];
        ans[id] = pf[xx];
        fir(j, 1, tot) ans[id] += sum[ub[j]][xx % ub[j]];
    }
    fir(i, 1, q) cout << ans[i] << endl;
    return 0;
}

```

---

### 题解 3：题解：AT_abc483_f [ABC483F] Sum of Mod of Linear

- 作者：David_H_（UID 238981）
- 发布时间：2026-11-10 21:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7we73pic

根号分治魅力时刻。

## 题意

给定 $N$ 对整数 $(A_i,B_i)$，每次询问给定 $x$，求
$$
\sum_{i=1}^N ((x+A_i)\bmod B_i)
$$

## 思路

首先我们不难发现通过恒等变形答案可以写成
$$
Nx+\sum_{i=1}^N A_i
-\sum_{i=1}^N B_i\left\lfloor\frac{x+A_i}{B_i}\right\rfloor
$$

这之中 $Nx$ 和 $\sum A_i$ 都是可以直接预处理的。于是问题转化为：如何快速维护后面那个求和？

注意到对于每一组 $(A_i,B_i)$，当 $x$ 增加时，$\left\lfloor\frac{x+A_i}{B_i}\right\rfloor$ 只会在 $x\equiv -A_i\pmod {B_i}$ 的位置增加 1。回顾 [这道题](https://www.luogu.com.cn/problem/AT_abc467_e) 的想法，我们想要维护所有的突变点，然后一旦越过一次突变点我们就减掉一个 $B_i$，这又可以转化为一个显然的前缀和。前缀和的步骤只花费了我们一个 $O(N)$ 的代价，这非常棒。

问题来了，$B_i$ 要怎么统计在哪些位置减掉呢？我们发现大 $B_i$ 好，小 $B_i$ 不好，这就想到了根号分治。

 - 如果 $B_i$ 大，那么我们直接枚举所有的位置，时间复杂度是 $O(\frac{V}{B_i})$；
 - 如果 $B_i$ 小，我们需要换种方式维护，不难想到我们可以开一个桶记录下来所有的 $A_i-B_i$，然后对每一个前缀和的位置去判断要不要减掉，这个会带给我们一个 $O(V\max\{B_i\})$ 的时间复杂度。

考虑阈值设成 $B$，那么时间复杂度就是 $O(N+N\cdot \frac V B+VB)\gtrsim O(V\sqrt{N})$，取 $B=\sqrt N$ 即可。

## Code

```cpp
#include <bits/stdc++.h>

using std::begin, std::end;
using std::cin, std::cout;
using std::min, std::max;
using std::pair, std::vector;

#define all(x) std::begin(x), std::end(x)
#define sz(x) (int) (x).size()

using i64 = long long;
using u64 = unsigned long long;
using i128 = __int128_t;
using u128 = __uint128_t;
using pii = pair<int, int>;
using vi = vector<i64>;

#define int i64

const int MAXN = 5e5 + 5;
const int limit = sqrt(MAXN) + 2;

signed main() {
    cin.tie(nullptr)->sync_with_stdio(false);
    int n;
    cin >> n;
    i64 sum = 0;
    vi tot(MAXN + 1, 0);
    vector<vi> cnt(limit + 1, vi(limit + 1));
    for (int i = 0; i < n; i++) {
        int a, b;
        cin >> a >> b;
        a %= b;
        sum += a;
        if (b >= limit) {
            for (int i = b - a; i <= MAXN; i += b) {
                tot[i] -= b;
            }
        } else {
            cnt[b][b - a]++;
        }
    }
    for (int i = 1; i <= MAXN; i++) {
        for (int j = 1; j <= limit; j++) {
            tot[i] -= cnt[j][(i - 1) % j + 1] * j;
        }
    }
    for (int i = 1; i <= MAXN; i++) {
        tot[i] += tot[i - 1];
    }
    int q;
    cin >> q;
    while (q--) {
        int x;
        cin >> x;
        cout << x * n + sum + tot[x] << '\n';
    }
    return 0;
}
```

---

### 题解 4：题解：[ABC483F] Sum of Mod of Linear

- 作者：No_Rest（UID 550821）
- 发布时间：2026-11-08 23:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ll9kaxoz

观察原式，发现 $\displaystyle \sum_{i=1}^N ((x+A_i) \bmod B_i)$ 显然只与 $x \bmod B_i$ 有关。所以可以对于每种（注意不是每个）$B_i$ 统计对应的 $A_i$ 出现的频数，然后递推预处理 $x \bmod B_i = 0,1,2,\dots,B_i-1$ 时的答案，查询时对于每种 $B_i$ 直接调用预处理的答案即可，时间复杂度 $\mathcal O(B_i^2 + Q \times B_i)$。

考虑 $B_i$ 大的时候怎么处理。发现 $\bmod$ 不好处理，可以把 $\displaystyle \sum_{i=1}^N ((x+A_i) \bmod B_i)$ 拆成 $\displaystyle \sum_{i=1}^N (x+A_i - \lfloor \frac{x+A_i}{B_i} \rfloor \times B_i) = x \times N + \displaystyle \sum_{i=1}^N A_i - \displaystyle \sum_{i=1}^N (\lfloor \frac{x+A_i}{B_i} \rfloor \times B_i)$。注意到前面两项都是常数，所以只用维护后面这个东西。

注意到后面这个东西的实际意义就是随着 $x$ 的增长，每当 $x+A_i$ 变为 $B_i$ 的倍数的时候就减去一个 $B_i$。因此非常自然地，可以将询问离线，按 $x$ 升序排序处理。这样对于每个 $B_i$ 就可以暴力维护其 $\frac{V}{B_i}$ 次的贡献变化，其中 $V$ 是 $x$ 的值域大小。时间复杂度 $\mathcal O(N \times \frac{V}{B_i})$。

接下来就很显然了，进行根号分治即可。当 $B_i < B$ 时取第一种做法，否则取第二种做法，时间复杂度 $\mathcal O(B^2 + Q \times B + N \times \frac{V}{B})$。若视 $N,V$ 同阶，可得 $B=\frac{N}{\sqrt Q}$ 时时间复杂度取最小值，即 $\mathcal O(N \sqrt Q)$。

```cpp
#include<iostream>
#include<algorithm>
using namespace std;
typedef long long ll;
typedef pair <ll, ll> pll;
const int maxn = 5e5 + 5;
const int N = 5e5;
const int B = 1000;
ll n, Q, a[maxn], b[maxn], lst, now, ans[maxn], sum, cntb, cnt[B + 5][B + 5], cnts[B + 5], anss[B + 5][B + 5], ansb[maxn];
pll q[maxn];
int main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	cin >> n;
	for(int i = 1; i <= n; ++i){
		cin >> a[i] >> b[i];
		if(b[i] >= B){
			sum += a[i], cntb++;
			for(int j = b[i] - a[i]; j <= N; j += b[i]) ansb[j] -= b[i];
		} else cnt[b[i]][a[i]]++, cnts[b[i]]++;
	}
	for(int i = 1; i < B; ++i){
		for(int j = 0; j < i; ++j) anss[i][0] += cnt[i][j] * j;
		for(int j = 1; j < i; ++j) anss[i][j] = anss[i][j - 1] + cnts[i] - cnt[i][i - j] * i;
	}
	cin >> Q;
	for(int i = 1; i <= Q; ++i){
		cin >> q[i].first, q[i].second = i;
		ans[i] = q[i].first * cntb + sum;
		for(int j = 1; j < B; ++j) ans[i] += anss[j][q[i].first % j];
	}
	sort(q + 1, q + Q + 1);
	lst = -1;
	for(int i = 1; i <= Q; ++i){
		for(int j = lst + 1; j <= q[i].first; ++j) now += ansb[j];
		ans[q[i].second] += now;
		lst = q[i].first;
	}
	for(int i = 1; i <= Q; ++i) cout << ans[i] << '\n';
    return 0;
}
```

---

### 题解 5：题解：AT_abc483_f [ABC483F] Sum of Mod of Linear

- 作者：banglee（UID 681292）
- 发布时间：2026-11-10 13:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/esyvm5tv

很妙啊。

## 思路

我们设：

$$
f(x)=\sum_{i=1}^N ((x+A_i) \bmod B_i)
$$

那么当 $x$ 增加 $1$ 时，我们思考一下，每一项 $(x+A_i) \bmod B_i$ 发生了什么变化？

::::success[变化]
大部分情况每一项都会 $+1$。

只有当 $x+A_i$ 变为 $B_i$ 的整数倍时，这一项才会变成 $0$。此时这一项原本是 $B_i-1$ 的，但是变成了 $0$，所以变化量是 $1-B_i$。
::::

整理一下，我们发现：

$$
f(x)-f(x-1)=N-\sum_{x+A_i \equiv 0 \pmod {B_i}} B_i
$$

因为 $A_i<B_i$，所以 $f(0)=\displaystyle \sum_{i=1}^N A_i$。

这个东西是可以用前缀和快速算出来的，那么我们每次就可以 $O(1)$ 地输出了。

后面这一坨怎么算呢？

我们考虑一下对于 $(A_i,B_i)$，它在哪些位置 $x$ 会突然变成 $0$。

::::success[位置]
$$x+A_i \equiv 0 \pmod {B_i} \to x=(B_i-A_i)+k \cdot B_i (k \ge 0)$$

我们发现这东西实际上不就是一个首项为 $(B_i-A_i)$，公差为 $B_i$ 的等差数列吗？
::::

如果 $B_i$ 很大的话，显然是可以直接暴力跳的。但如果 $B_i$ 很小呢？暴力跳就会 TLE。

考虑根号分治。

我们设阈值为 $T \approx \sqrt{\max B} \approx 700$。

1. 当 $B_i>T$ 时，直接暴力跳；
2. 当 $B_i \le T$，我们发现当模数相同且首项相同时答案是相同的，那我们就可以开一个桶记录所有的 $B_i$ 的和。
## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=5e5+5;
const int B=700;
int n,q,suma,a[maxn],b[maxn],w[maxn],sum[B+5][B+5],f[maxn];
signed main() {
    ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    cin>>n;
    for (int i=1;i<=n;i++)
        cin>>a[i]>>b[i],suma+=a[i];
    for (int i=1;i<=n;i++) {
        if (b[i]>B) {
            for (int x=b[i]-a[i];x<=maxn-5;x+=b[i])
                w[x]+=b[i];
        }
        else {
            sum[b[i]][b[i]-a[i]]+=b[i];
        }
    }
    for (int i=1;i<=B;i++)
        for (int j=1;j<=i;j++)
            if (sum[i][j]>0)
                for (int x=j;x<=maxn-5;x+=i)
                    w[x]+=sum[i][j];

    f[0]=suma;
    for (int i=1;i<=maxn-5;i++)
        f[i]=f[i-1]+n-w[i];
    cin>>q;
    while (q--) {
        int x;
        cin>>x;
        cout<<f[x]<<'\n';
    }
    return 0;
}
```

---

### 题解 6：AT_abc483_f

- 作者：zcEscortJ（UID 1159681）
- 发布时间：2026-11-09 20:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2xraeorf

复杂度分析题。

题意很清楚，这里不多赘述。

由于 $A_i,B_i,X \le 5 \times 10^5$，所以复杂度大概率与值域 $V$ 相关，考虑相关做法。

先特判 $B_i=1$ 的情况，不可能产生贡献，直接去掉。

对于一组 $(A_i,B_i)$，它在值域上的贡献应当是一段一段的。比如数对 $(1,3)$：

- $X=0$，$(0+1) \bmod 3 = 1$，贡献为 $1$；
- $X=1$，$(1+1) \bmod 3 = 2$，贡献为 $2$；
- $X=2$，$(2+1) \bmod 3 = 0$，贡献为 $0$；
- $X=3$，$(3+1) \bmod 3 = 1$，贡献为 $1$；
- ……

如此，贡献陷入了循环，放在数轴上长这样：

```
1,2,0,1,2,0,1,2,0,...
```

循环节长为 $b$，而每对数的贡献显然不能用 $O(V)$ 扫解决。

发现相邻两个贡献的差不是 $1$ 就是 $-b+1$，于是考虑用两次差分实现这个过程。

具体地，可以先差分构造这样一个数组：

```
1,1,-2,1,1,-2,1,1,-2,1,...
```

然后再将上面的数组差分，就能得到实际的贡献。

这个做法的时间复杂度是 $O(\sum \frac{V}{B_i}+V+q)$ 的，显然 $B_i$ 较小时复杂度接近 $O(nV)$，无法通过。

现在将所有相同的数对 $(A_i,B_i)$ 合并起来，然后再做上面的差分。由于合并后小的 $B_i$ 对应的 $A_i$ 的种类也少，所以前面预处理部分的复杂度上界就是 $O(V \sqrt N)$。

下面是相关证明。

::::info[$O(V \sqrt N)$]
以下证明基于 $(A_i,B_i)$ 互不相同的条件。

对于 $B_i$ 相同的情况，$0 \le A_i < B_i$，$A_i$ 最多有 $B_i$ 种选择。

因此同一种 $B_i$ 最多执行 $B_i \times \dfrac{V}{B_i} = V$ 次。

贪心地想，想让复杂度最大，$B_i$ 一定要尽可能小。复杂度的上界一定是在尽可能选小的 $B_i$ 下取到的。

假设复杂度取上界时，我们已经将所有 $B_i \le x$ 的数对取完了，也就是选出了 $x+1$ 中不同的 $B_i$。

而选满 $B_i \le x$ 的数对，又需要 $2+3+4+...+x = \dfrac{x \times (x+1)}{2}-1$ 个数对。显然，数对个数不大于 $N$，那么这里的 $x$ 也就是 $\sqrt N$ 量级的。

根据前面的结论，这时最多只能选出 $x+1$ 种不同的 $B_i$，每种 $B_i$ 最多跑 $V$ 次，所以复杂度取到上界 $O(V \sqrt N)$。
::::

总时间复杂度 $O(V \sqrt N + V + q)$，空间复杂度 $O(N+V)$。

代码中使用了 `map` 辅助实现，预处理会多一个 $O(N \log N)$。

::::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 5e5+5 ;
int n , c[N] , b[N] , q ;
map < int , int > con[N] ;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin >> n ;
    for( int i = 1 ; i <= n ; i ++ )
    {
        int x , y ;
        cin >> x >> y ;
        if( y <= 1 ) continue ;
        con[y][x] ++ ;
    }
    for( int i = 1 ; i <= N-5 ; i ++ )
    {
        for( auto j : con[i] )
        {
            int x = j.first , y = j.second ;
            b[0] += x*y ;
            c[1] += y ;
            for( int j = i-x ; j <= N-5 ; j += i )
            {
                b[j] -= y*(i-1) , c[j] -= y ;
                c[j+1] += y ;
            }
        }
    }
    for( int i = 1 ; i <= N-5 ; i ++ ) c[i] += c[i-1] , b[i] += c[i] ;
    for( int i = 1 ; i <= N-5 ; i ++ ) b[i] += b[i-1] ;
    cin >> q ;
    for( int i = 1 ; i <= q ; i ++ )
    {
        int x ;
        cin >> x ;
        cout << b[x] << "\n" ;
    }
    return 0;
}
```

跑了快 2s，小卡。
::::

::::info[fun fact]
实际上本人赛时只是口胡了一个类似根号分治的做法，后来写的时候发现非常卡：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 5e5+5 , B = 55 ;
int n , c[N] , b[N] , q ;
map < int , int > con[B+5] ;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin >> n ;
    for( int i = 1 ; i <= n ; i ++ )
    {
        int x , y ;
        cin >> x >> y ;
        if( y <= 1 ) continue ;
        if( y <= B ) con[y][x] ++ ;
        else 
        {
            b[0] += x ;
            c[1] ++ ;
            for( int j = y-x ; j <= N-5 ; j += y )
            {
                b[j] -= y-1 , c[j] -- ;
                c[j+1] ++ ;
            }
        }
    }
    for( int i = 1 ; i <= N-5 ; i ++ ) c[i] += c[i-1] , b[i] += c[i] ;
    for( int i = 1 ; i <= N-5 ; i ++ ) b[i] += b[i-1] ;
    cin >> q ;
    for( int i = 1 ; i <= q ; i ++ )
    {
        int x , ans = 0 ;
        cin >> x ;
        for( int j = 2 ; j <= B ; j ++ )
        {
            for( auto k : con[j] )
            {
                ans += (k.first+x)%j*k.second ;
            }
        }
        cout << ans+b[x] << "\n" ;
    }
    return 0;
}
```

复杂度是 $O(\sum \frac{V}{B}+V+qB^2\log N )$ 的，完全可以被卡掉。但是实测在 $B \in [55,60]$ 的时候能过。其中 $B=55$ 时最大点用时 2235ms，$B=60$ 时用时 2489ms。
::::

---

### 题解 7：题解AT_abc483_f【[ABC483F] Sum of Mod of Linear】

- 作者：clo201111（UID 1123752）
- 发布时间：2026-11-14 17:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fnv97v0s

一道根号分治题。

考虑到每次查询 $x$ 是独立的，但直接暴力计算复杂度为 $O(NQ)$ 无法接受。因此考虑相邻两项 $f(x)$ 与 $f(x-1)$ 的差值。

对于第 $i$ 项，当 $x+A_i$ 跨越 $B_i$ 的倍数时（即 $(x-1+A_i) \bmod B_i = B_i - 1$），会发生取模归零。此时该项的贡献从 $B_i - 1$ 变为 $0$，相比无取模时的自然递增减少了 $B_i$。如果不发生取模，该项贡献自然增加 $1$。

推广到所有 $N$ 项，若无取模，总贡献增加 $N$。因此差分 $t_x = f(x) - f(x-1)$ 可以表示为 $t_x = N - \sum_{i=1}^N B_i \cdot p(x \equiv -A_i \pmod{B_i})$。

其中 $p(x)$ 表示若 $x$ 为真则值为 $1$ 否则为 $0$。

记 $C_i = (-A_i \bmod B_i)$，条件转化为 $x \bmod B_i = C_i$。我们需要在 $x$ 从 $0$ 增加到 $V$（最大查询值）时快速维护每个位置的 $t_x$。观察到 $B_i$ 的值域限制了条件的频率，适合采用根号分治（阈值设为 $B$）：

- **大模数**（$B_i > B$）：满足条件的 $x$ 在 $[0, V]$ 中最多出现 $V/B$ 次。直接暴力遍历所有符合条件的 $x$，在对应 $t_x$ 上减去 $B_i$。
- **小模数**（$B_i \le B$）：模数种类最多 $B$ 种。开一个二维桶数组 `cnt[b][r]` 记录模 $b$ 余 $r$ 的 $B_i$ 之和。枚举所有 $x \in [0, V]$，通过遍历小模数 $b$ 累加贡献，直接计算出每个 $x$ 的 $t_x$。

预处理完 $t_x$ 后，对其求前缀和得到 $f(x)$ 的基准值。由于 $f(0) = \sum_{i=1}^N A_i$，最终答案为 $f(x) + \sum_{i=1}^N A_i$。单组查询 $O(1)$。

取 $B = \sqrt{V}$ 时时间复杂度最优，为 $O(N\sqrt{V} + Q)$。

---

### 题解 8：题解：AT_abc483_f [ABC483F] Sum of Mod of Linear

- 作者：Karmallis（UID 1760930）
- 发布时间：2026-11-10 13:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/509rtdxc

？！板板！？

见到与 $\operatorname{mod}$ 相关的不太好直接做的题自动开始想到根号分治，事实上也的确如此。

直接在线做是不太好的，注意到询问只有 $O(V)$ 种，所以可以用某些方式预处理。

考虑令阈值为 $L$，那么，那么可以分两种情况：

- 对于 $<L$ 的 $b_i$，最多只有 $O(L)$ 种不同的模数，可以暴力地对于每个模数先再桶上计数一遍然后暴力预处理出 $f_{p,q}$：当 $x \operatorname{mod} p = q$ 时的贡献值；这部分的代价是 $O(L^3)$。

- 对于 $\ge L$ 的 $b_i$，注意到最多只有 $O(\frac{V}{L})$ 个贡献变化的端点，暴力跳然后用差分把贡献变化挂在端点即可。

从小到大枚举 $x$ 的时候，由于要枚举小的 $b_i$ 算贡献，所以每次是 $O(L)$，总共 $O(VL)$。

因此算法的时间复杂度取 $L \sim \sqrt{V}$ 最优为 $O(V^{3/2})$，空间复杂度为 $O(V)$。

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;using ll=long long;using ull=unsigned long long;using uint=unsigned int;mt19937_64 rnd(time(0));

constexpr int N=5e5+9,L=6e2+9,B=N/L+9;
int n,q,a[N],b[N],cb;
int c[L][L],md[L];
ll s[L][L];
ll ans[N][2],dc[N];

signed main(){
	cin.tie(0)->sync_with_stdio(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
		if(b[i]<L){ //small: count to C
			ans[0][0]+=a[i];
			c[b[i]][a[i]]++;
		}
		else{
			ans[0][1]+=a[i];
			cb++;
			for(int j=b[i]-a[i];j<N;j+=b[i]) dc[j]+=b[i];
		}
	}
	for(int i=1;i<L;i++){ //each mod
		for(int j=0;j<L;j++){ //add base
			ll ts=0;
			for(int k=0;k<i;k++){ //traverse each C
				ts+=c[i][k]*((j+k)-i*(j+k>=i));
			}
			s[i][j]=ts;
		}
	}
	for(int i=1;i<N;i++){
		for(int j=1;j<L;j++){
			md[j]++;
			md[j]*=md[j]<j;
			ans[i][0]+=s[j][md[j]];
		}
		ans[i][1]=ans[i-1][1]+cb-dc[i];
	}
	cin>>q;
	for(int i=1,x;i<=q;i++){
		cin>>x;
		cout<<ans[x][0]+ans[x][1]<<'\n';
	}
	return 0;
}
```

::::

---

### 题解 9：题解：AT_abc483_f [ABC483F] Sum of Mod of Linear

- 作者：liuyuchen_is_good（UID 1926424）
- 发布时间：2026-11-10 20:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tzzja00i

[题目链接](https://atcoder.jp/contests/abc483/tasks/abc483_f)
## 数据范围

- $1 \le N \le 5 \times 10^5$
- $0 \le A_i < B_i \le 5 \times 10^5$
- $1 \le Q \le 2 \times 10^5$
- $0 \le x \le 5 \times 10^5$
- 所有输入值都是整数。
- 通过约束条件判定，时间复杂度定在 $O(NQ)$ 以内。
## 暴力做法：$O(NQ)$

```cpp
#include <bits/stdc++.h>
#define lnt long long
using namespace std;

int main()
{
	lnt n, q;
	cin >> n;
	vector<lnt> a(n + 1), b(n + 1);
	for (int i = 1; i <= n; i++)
		cin >> a[i] >> b[i];
	cin >> q;
	while (q--)
	{
		int x;
		cin >> x;
		lnt sum = 0;
		for (int i = 1; i <= n; i++)
		{
			sum += (x + a[i]) % b[i];
		}
		cout << sum << endl;
	}
}
// AC:8   TLE:10
```
## 正解

题目给出长度为 $N$ 的整数序列 $A$ 与 $B$，需要回答 $Q$ 次询问，每次给出 $x$，求 $\sum_{i=1}^{N} \left((x + A_i) \bmod B_i\right)$ 的值。

分析数据可以发现，$((x + A_i) \bmod B_i)$ 的取值会随 $x$ 逐步变化，但走到 $B_i$ 就掉回 $0$。

所以要把每个项掉回 $0$ 的时刻提前记下来，再从 $0$ 一路累加到 $x_{\max}$。

但即使这样，在时限内也跑不完。

于是，把相同的 $(B_i, A_i)$ 用 `map<pair<int, int>, int>` 合并计数。

`mp[{B, A}] = cnt` 记下每种组合出现的次数，再遍历这个 map，把重复项按次数一次算完，预处理就完成了。

最后把每个 $x$ 的答案存进 `ans` 数组，询问时 $O(1)$ 回答。

时间复杂度：$O(N\log N+X\sqrt{N} +X+Q)$，空间复杂度：$O(X)$
## 参考代码

```cpp
#include <bits/stdc++.h>
#define lnt long long
using namespace std;
const lnt X = 5e5 + 10;

int main()
{
	lnt n, q;
	cin >> n;
	vector<pair<int, int>> p(n + 1);
	vector<lnt> a(n + 1), b(n + 1);
	lnt sum = 0;
	for (int i = 1; i <= n; i++)
		cin >> a[i] >> b[i], sum += a[i], p[i].first = b[i], p[i].second = a[i];
	vector<lnt> d(X, 0);
	map<pair<int, int>, int> mp;
	for (int i = 1; i <= n; i++) mp[p[i]]++;
	lnt s = 0;
	for (auto i : mp)
	{
		int b = i.first.first;
		int a = i.first.second;
		int c = i.second;
		for (int pos = b - a; pos <= X - 1; pos += b)
		{
			d[pos] += 1LL * b * c;
			s++;
		}
	}
	vector<lnt> ans(X, 0);
	ans[0] = sum;
	for (int i = 1; i < X; i++)
		ans[i] = ans[i - 1] + n - d[i];
	cin >> q;
	while (q--)
	{
		int x;
		cin >> x;
		cout << ans[x] << endl;
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc483_f [ABC483F] Sum of Mod of Linear

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-11-10 07:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w061ehxy

## 题意简述

给定 $n$ 对数 $(a_i, b_i)$。$q$ 组询问，每组询问给定 $x$，求：

$$
f(x) = \sum_{i = 1}^n (x + a_i) \bmod b_i
$$

$n \le 5 \times 10^5$，$q \le 2 \times 10^5$，值域 $V \le 5 \times 10^5$。

## 思路

考虑 $f(x) - f(x - 1)$。如果没有取模，答案为 $n$。考虑有取模的情况。

- $a_i + x \equiv 0 \pmod {b_i}$，此时发生了一次取模，第 $i$ 项的贡献从 $b_i - 1$ 变为 $0$，比估计值 $1$ 减小了 $b_i$。
- 否则，不发生取模，其贡献即为 $x - 1$ 时第 $i$ 项的贡献加一。

也就是说：

$$
f(x) - f(x - 1) = n - \sum_{i = 1}^n b_i[a_i + x \equiv 0 \pmod {b_i}]
$$

记 $t_x = f(x) - f(x - 1)$，则 $f$ 即为 $t$ 的前缀和。考虑如何快速维护出 $t$。

注意到上式右侧的条件是 $x \bmod b_i = -a_i$，非常像根号分治的条件，于是考虑使用根号分治，设置一个阈值 $B$。

- 对于 $b_i > B$，则满足 $x \bmod b_i = -a_i$ 的位置至多 $\frac VB$ 个，暴力在所有位置的 $t$ 减掉 $b_i$ 即可。总共的时间复杂度不超过 $n \frac VB$。
- 否则，$b_i$ 的种类只有 $B$ 个，考虑枚举所有的 $b_i$ 计算贡献。我们开一个桶 $c_{i, j}$ 表示数对 $(i, j)$ 的出现次数，则模数 $j$ 对 $t_x$ 的贡献即 $c_{-x \bmod j, j}$。遍历所有的 $x$ 并累加 $j$ 的贡献即可。这一步的时间复杂度 $O(VB)$，空间复杂度 $O(B^2)$。

最后每个 $t_i$ 加上 $n$，求一遍前缀和，再每个点加上 $\sum_{i = 1}^n a_i$ 即得 $f$。这样每组询问就可以直接 $O(1)$ 查表得答案。

取 $B = \sqrt{n}$ 时时间复杂度达到最优，为 $O(V \sqrt{n} + q)$，空间复杂度为 $O(n + V)$。有点卡常但是可以在 $1.5$ 秒内冲过去。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
using i64 = long long;
constexpr int V = 500000; // 值域
constexpr int B = 707; // 阈值
int n, q;
i64 ans[V + 7];
int cnt[B + 7][B + 7];
i64 sum;
signed main() {
    cin.tie(nullptr);
    cout.tie(nullptr);
    ios::sync_with_stdio(false);
    cin >> n;
    for (int i = 1, a, b, x; i <= n; i++) {
        cin >> a >> b;
        sum += a;
        if (b <= B) // b 小先存起来
            cnt[b][a]++;
        else { // b 大暴力跳
            x = b - a;
            while (x <= V) {
                ans[x] -= b;
                x += b;
            }
        }
    }
    for (int i = 1; i <= B; i++)
        for (int j = 1; j <= V; j++) 
            ans[j] -= (i64)i * cnt[i][(i - j % i) % i];
    for (int i = 1; i <= V; i++) ans[i] += ans[i - 1];
    cin >> q;
    for (int i = 1, x; i <= q; i++) {
        cin >> x;
        cout << (i64)x * n + sum + ans[x] << '\n';
    }
}
```

---

### 题解 11：题解：AT_abc483_f [ABC483F] Sum of Mod of Linear

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-11-10 08:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bv2ucsfh

令 $V=5\times 10^5$。

将题意转化成，每过一个时刻所有数 $+1$，但是对于 $i$，在时刻 $st_i,st_i+B_i,\cdots$ 会将答案减去 $B_i$。显然我们只需要算每个时刻，所有数的减量之和。

考虑根号分治。设定阈值 $C$，考虑某个 $k\leq C$，对于所有 $B$ 值为 $k$ 的数，$st$ 相同的数行为一致，直接用桶累加系数。不难发现，时刻 $x$ 的额外减量恰好等于 $k\times cnt_{*}$，其中 $*$ 只与 $x$ 有关，于是这部分复杂度是 $O(CV)$。

当 $B_i>C$ 时，显然这个数影响的时刻数量不超过 $\frac{V}{C}$，直接暴力即可。

取 $C=\sqrt V$，复杂度 $O(V\sqrt V)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define MAXN 500005
#define int long long

int n,q,A[MAXN],B[MAXN],ans[MAXN],cnt[MAXN],dif[MAXN];

const int BB = 600,V = 500000;

vector<int> T[MAXN];

inline void solve(){
	scanf("%lld",&n);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld%lld",&A[i],&B[i]),T[B[i]].emplace_back( A[i] );
	scanf("%lld",&q);
	//b[i] 的跳变次数为 x / b[i]
	//根号分治
	for( int i = 1 ; i <= n ; i ++ ) ans[0] += A[i] % B[i];
	for( int i = 1 ; i <= V ; i ++ ) ans[i] = ans[i - 1] + n;
	for( int i = 1 ; i <= BB ; i ++ ){
		//所有 x mod i = j 的 x 会遭到多大的跳变
		for( int j = 0 ; j < i ; j ++ ) cnt[j] = 0;
		for( int ele : T[i] ) cnt[( i - ele ) % i] ++;
		for( int j = 1 , r = 0 ; j <= V ; j ++ ) r += cnt[j % i] * i,ans[j] -= r; 
	}
	for( int i = BB + 1 ; i <= V ; i ++ ){
		//暴力更新答案
		for( int ele : T[i] ){
			int st = ( i - ele ) % i;
			//这里他妈是区间加
			for( int j = st ? st : i ; j <= V ; j += i ) dif[j] += i;
		}
	}
	for( int i = 1 ; i <= V ; i ++ ) dif[i] += dif[i - 1];
	for( int i = 1 ; i <= q ; i ++ ){
		int x; scanf("%lld",&x);
		printf("%lld\n",ans[x] - dif[x]);
	}
}

signed main(){
	int t = 1;
	while( t -- ) solve();
	return 0;
}
```
::::

---

### 题解 12：AT_abc483_f

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-11-08 20:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5jopdch8

经典的根号分值。令阈值为 $B$。

对于 $b_i\le B$，发现余数不超过 $B$，于是直接预处理出 $f_{i,j}$ 为：所有 $b_k=i$ 的 $(j+a_k)\bmod b_k$ 之和。可以做到 $O(nB)-O(B)$。

对于 $b_i>B$，考虑公式：$x\bmod y=x-\left\lfloor\frac{x}{y}\right\rfloor y$。那么 $b_i$ 的贡献转化为：$\sum_{b_i>B}(x+a_i-\left\lfloor\frac{x+a_i}{b_i}\right\rfloor b_i)$。前面是好处理的；对于后面，枚举 $k=\left\lfloor\frac{x+a_i}{b_i}\right\rfloor$，此时满足条件的 $i$ 肯定有：$kb_i-a_i\le x\lt (k+1)b_i-a_i$，有贡献为 $b_i\times k$。于是预处理出，$g_{i,j}$ 为 $i=k,x=j$ 的贡献，差分前缀和即可。复杂度是 $O(n\frac{V}{B})-O(\frac{V}{B})$。

取 $B=\sqrt{V}$ 时最优秀。

---

