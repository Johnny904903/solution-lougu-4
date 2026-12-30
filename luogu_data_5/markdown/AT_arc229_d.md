# AT_arc229_d [ARC229D] Nim_k ?

- 难度：提高+/省选−（difficulty=5）
- 标签：博弈论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc229_d

## 题目描述

有 $K+1$ 堆石子。第 $i$ 堆有 $A_i$ 个石子。  
Alice 和 Bob 玩一个游戏。在这个游戏中，他们轮流行动，Alice 先手。每回合，需恰好执行 $K$ 次以下操作：

- 选择一个有一颗及以上石子的堆，从中取走一颗或多颗石子。每回合内同一堆可以被多次选中。

在某位玩家无法在自己的回合内执行 $K$ 次操作时，该玩家输掉比赛。当两人都采取最优策略时，谁会取得胜利？

现在有 $T$ 组测试数据，请分别判断每组结果。

## 输入格式

输入由标准输入给出，格式如下：

> $T$  $\mathrm{case}_1$  $\mathrm{case}_2$  $\vdots$  $\mathrm{case}_T$

每组测试数据 $\mathrm{case}_t$ 的格式如下：

> $K$  $A_1$  $A_2$  $\dots$  $A_{K+1}$

## 输出格式

输出共 $T$ 行。第 $i$ 行输出 `Alice` 如果当两人都采取最优策略时，Alice 获胜；否则输出 `Bob`。

## 样例

### 样例输入 #1

```text
3
2
1 2 3
1
4 4
9
1 2 3 4 5 6 7 8 9 10
```

### 样例输出 #1

```text
Alice
Bob
Alice
```

## 提示

### 样例解释 1

考虑第一组测试数据。  
例如，假设 Alice 在首次操作时这样选择：

- 选择第二堆，取走其中两颗石子。此时第二堆剩余 $0$ 颗石子。
- 选择第三堆，取走其中三颗石子。此时第三堆剩余 $0$ 颗石子。

第一回合结束后，只剩下一颗石子。因此，Bob 无法执行两次操作，所以 Alice 获胜。

在第二组测试数据中，无论 Alice 拿哪堆的石子，Bob 都可以用相同的方式从另一堆拿同样多的石子。通过这种方式，Bob 总能获胜。

### 约束条件

- $ 1 \leq T \leq 2 \times 10^5 $
- $ 1 \leq K \leq 2 \times 10^5 $
- $ 1 \leq A_i \leq 10^9 $
- 所有测试数据中 $K$ 的总和不超过 $2 \times 10^5$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc229_d [ARC229D] Nim_k ?

- 作者：concertb（UID 744251）
- 发布时间：2026-09-06 21:21
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/8xr59npe

学校模拟赛炸了，打个 ARC 冷静一下。感觉比 E 难，做出来都蒙了，特此纪念。

考虑最后一个人的状态（必败状态）：所有石头之和小于 $K$。

考虑倒数第二人的状态（必胜状态）：所有堆中石头的最小值小于 $K$。

推广必败状态，考虑怎么使下一状态的最小值一定小于 $K$。此时 $\sum (A_i -\min A) <K$ 且 $\min A = K$ 时必败。即必定使最小值变小。

这时等一下，观察 $k \le \min A < 2K$ 的所有状态，我们发现不是上面的必败状态一定能转移到这个状态，即为必胜状态。如下构造：

- 若 $\min A =K$，把剩下的 $K$ 堆拿到 $K$ 即可，由于 $\sum (A_i - \min A) \ge K$ 所以一定行。
- 其他的，将除了最小堆的 $K$ 堆拿到 $K$，剩下的那堆由于 $K \le A <2K$，则 $A-K < K$，也是可以的。

现在结论就显然了，上面已经包括所有 $\min A < 2K$ 的状态，直接猜都行。

$\sum (A_i -\min A) <K$ 且 $\min A \equiv 0 \pmod K$ 时必败。

代码很短，复杂度 $O(K)$。

:::info[Code]
```cpp#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5;
int n;
array<int,N> a;
signed main(){
	int T;
	cin>>T;
	while(T--){
		int sum=0,mn=1e18;
		cin>>n;
		for(int i=1;i<=n+1;i++)
			cin>>a[i];
		for(int i=1;i<=n+1;i++)
			sum+=a[i];
		for(int i=1;i<=n+1;i++)
			mn=min(mn,a[i]);
		sum-=mn*(n+1);
		if(mn%n==0&&sum<n)
			cout<<"Bob"<<endl;
		else	cout<<"Alice"<<endl;
	}
	return 0;
}
```
:::

---

### 题解 2：题解：AT_arc229_d [ARC229D] Nim_k ?

- 作者：zhao_ry514114（UID 1117719）
- 发布时间：2026-09-06 15:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/f8vy04cp

## 思路

因为总共有 $K+1$ 堆，所以我们重点考虑当前最小值。

设 $m=\min A_i$，并且令 $d=\sum A_i-(K+1)m$，也就是先把所有堆都削到最小值 $m$ 后，还额外剩下多少石子。

### 先看 $d<K$ 的情况

如果 $d<K$，说明除了每个堆公共拥有的 $m$ 层以外，额外石子的总数不到 $K$。

这时想完整进行一回合的 $K$ 次操作，主要依赖这 $K+1$ 个都还非空的堆。

可以把每一层看成 $K+1$ 个石子。

每一回合需要进行 $K$ 次操作，因此在这种接近“所有堆一样高”的状态下，每回合本质上可以消掉一层中的 $K$ 个堆，只会留下一个堆继续存在。

于是游戏的胜负只和最小值 $m$ 对 $K$ 的余数有关。

当 $m\equiv 0\pmod K$ 时，这是后手必胜状态。

因此如果同时满足 $m \bmod K=0$ 以及 $d<K$ 那么 Bob 获胜。

### 为什么其他情况都是 Alice 必胜

如果 $d\ge K$，说明最小层以上至少还有 $K$ 个额外石子。

Alice 可以利用这些额外部分调整局面，使其进入前面的后手必胜状态。

而如果 $m\not\equiv0\pmod K$ Alice 也可以通过第一步把最小高度调整到 $K$ 的倍数，并控制额外部分，使局面变成 Bob 的必败态。

因此所有不满足 $m \bmod K=0$ 且 $d<K$ 的情况都是 Alice 必胜。

最终结论就是：

如果 $m \bmod K=0$ 并且 $\sum A_i-(K+1)m<K$ 输出 `Bob`，否则输出 `Alice`。

## 如何想到的

因为一回合必须进行恰好 $K$ 次操作，而一共有 $K+1$ 堆，所以可以先关注“所有堆共同拥有的部分”。

把每个堆都减去最小值 $m$ 后，原来的局面可以拆成：

- $K+1$ 个高度都为 $m$ 的基础部分；
- 总数为 $d$ 的额外石子。

如果 $d<K$，这些额外部分甚至不足以单独支撑一整回合，所以胜负基本由这 $K+1$ 个等高堆决定。

这时每回合进行 $K$ 次操作，而一共有 $K+1$ 个非空堆，因此可以把过程理解成不断“消耗一层”，于是自然会想到观察 $m$ 对 $K$ 取模。

再继续分析发现，只有当 $m$ 是 $K$ 的倍数并且额外部分少于 $K$ 时才是后手必胜态，所以就得到了这个判定。

## 代码

```cpp
#include <bits/stdc++.h>
#define rep(i,j,k) for (int i = (j); i <= (k); i ++)
#define per(i,j,k) for (int i = (j); i >= (k); i --)
#define uint unsigned int
#define ll long long
#define ull unsigned long long
#define db double
#define ldb long double
#define mkp make_pair
#define eb emplace_back
#define e_ emplace
#define ls (p << 1)
#define rs (p << 1 | 1)
//#define int ll
using namespace std;
const int N = 2e5 + 5;
//const int MOD = 998244353;
//const int MOD = 1000000007;
const int INF = 0x3f3f3f3f;
const ll LINF = 4e18;
int T;
int k;
int a[N];

signed main () {
    //freopen (".in", "r", stdin);
    //freopen (".out", "w", stdout);
    ios::sync_with_stdio (0);
    cin.tie (0);
    cin >> T;
    while (T --) {
        cin >> k;
        int m = INF;
        ll s = 0;
        rep (i, 1, k + 1) {
            cin >> a[i];
            m = min (m, a[i]);
            s += a[i];
        }
        ll d = s - 1LL * (k + 1) * m;
        if (m % k == 0 && d < k) cout << "Bob\n";
        else cout << "Alice\n";
    }
    return 0;
}
```

## 复杂度

每组数据只需要遍历一次数组。

时间复杂度为 $O(K)$。

因为所有测试中 $K$ 的总和不超过 $2\times10^5$，所以总复杂度为 $O(\sum K)$。

---

### 题解 3：题解：AT_arc229_d [ARC229D] Nim_k ?

- 作者：StarSept_（UID 978672）
- 发布时间：2026-09-10 13:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ym6vypo6

又是 Alice 和 Bob。

省流：  
当一下两个条件都满足时，后手必胜：
* 对于任意一组 $i \ne j$ 有 $\lfloor \frac{a_i}{k} \rfloor = \lfloor \frac{a_j}{k} \rfloor$.
* $\sum_{i=1}^{k+1} a_i \bmod k < k$.

首先我们会发现如果当前数组如果所有 $a_i = k$ 或 $a_i = 0$，那先手必输，此时所有 $\lfloor \frac{a_i}{k} \rfloor = 1$ 或 $\lfloor \frac{a_i}{k} \rfloor = 0$，那我们合理猜测当所有 $\lfloor \frac{a_i}{k} \rfloor$ 相等时，是一个必输的局面。

但是我们可以举出一个反例：
```cpp
2
3 3 3
```
这个例子中，先手可以在第一堆石子和第二堆石子中各取走一个石子，让场面变成 `2 2 3`，这样后手必输，所以这个例子中先手必赢。

我们仔细观察一下就会发现，这时候先手在经过 $k$ 次操作后仍然能让局面保持在 $\lfloor \frac{a_i}{k} \rfloor$ 全部相等，而有些局面（例如 `2 2 3`）不管如何操作都会打破 $\lfloor \frac{a_i}{k} \rfloor$ 全部相等。容易发现只要 $\sum_{i=1}^{k+1} a_i \bmod k \ge k$，先手就可以把 $\lfloor \frac{a_i}{k} \rfloor$ 全部相等的这个必败态甩回去给后手，让后手输掉。

综上，满足前面的两个条件时后手必胜。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int t;
	cin >> t;
	while(t--) {
		int k;
		cin >> k;
		set<int> st;
		long long cnt = 0;
		for(int i = 1; i <= k + 1; i++) {
			long long x; cin >> x;
			cnt += x % k;
			st.insert(x / k);
		}
		if(cnt >= k) cout << "Alice\n";
		else cout << (st.size() == 1 ? "Bob" : "Alice") << "\n";
	}
	return 0;
}
```

后记：我真的很佩服自己，在 BCDE 一黄两绿一青中挑了最难的先进行尝试，然后浪费 40 分钟。。。

---

### 题解 4：ARC229D

- 作者：wwwidk1234（UID 728483）
- 发布时间：2026-09-08 21:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/h69ns850

注：为增强可读性，本题解使用了 DeepSeek 进行语言润色，但保证作者的贡献大于 AI。

感觉是一个非常牛逼非常好的 Ad-hoc 题，但是官解写得很烂，看官解看了两节课不会，自己想想了 1h 左右会了。

**Key Observation 1**：只有 $k+1$ 堆石子，意味着，只要出现一个 $<k$ 的石子堆，当前玩家就是必胜的，ta 只需要把其他的拿走然后留下 $<k$ 的这一堆，后手就直接输了。

所以说，每一轮，都不要把一个石子拿到 $<k$，如果一开始存在一个石子堆 $<k$，那么直接 Alice 胜利。

当所有石子数都至少为 $k$ 时，由于一旦某堆石子被减到小于 $k$，对手就能立刻抓住机会获胜，因此当前玩家必须保证每次操作后所有堆仍然不小于 $k$。于是我们可以把所有堆同时减去 $k$，将基准从 $k$ 降到 $0$，得到新石子数 $a_i' = a_i - k$，它们都非负；此时问题就转化为：对新局面 $a_i'$ 同样要完成 $k$ 次操作，并保证每堆始终非负。这不就是原问题的形式吗？所以可以得出第二个 Key Observation 了。

**Key Observation 2**：把每个石子堆 $a_i$ 都减去 $k$，答案不变。

根据 Key Observation 2，我们可以反复将所有堆同时减去 $k$，直到至少有一堆石子数小于 $k$ 为止。设这个过程一共进行了 $n,n \in \mathbb{N}$ 次，那么

$$
n=\min_{i=1}^{k+1}\left\lfloor \frac{a_i}{k}\right\rfloor
$$

此时得到新石子数

$$
a_i^\prime=a_i-nk
$$

显然所有 $a_i^\prime\ge 0$，且至少存在一个 $a_i^\prime<k$。

接下来考虑 $\sum_{i=1}^{k+1} a_i^\prime$：

- 如果 $\sum a_i^\prime < k$，那么 Alice 一定会构造出一个 Key Observation 1 的必败局面导致 Bob 直接获胜，或者是直接无法取完，因此 Bob 获胜。
- 如果 $\sum a_i^\prime \ge k$，那么当前玩家可以按照 Key Observation 1 的策略直接获胜：保留一个 $<k$ 的堆，将其余堆的石子全部清空，使对手面对总石子数不足 $k$ 的局面。

因此，整个游戏的结果完全取决于 $\sum a_i^\prime$ 是否小于 $k$。

于是我们得到判定方法：

设

$$
n=\min_{i}\left\lfloor \frac{a_i}{k}\right\rfloor\\
S=\sum_{i=1}^{k+1}(a_i-nk)
$$

若 $S<k$，输出 `Bob`；否则输出 `Alice`。

然后做完了。

<https://atcoder.jp/contests/arc229/submissions/79081335>

---

### 题解 5：签博！

- 作者：mk14_61（UID 957733）
- 发布时间：2026-09-07 22:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kels75ki

![](https://cdn.luogu.com.cn/upload/image_hosting/gpoio2rw.png)
> woc 我怎么半小时才过签
>
> woc B 结论假了。
> 
> woc 我怎么又摆了一个小时，我只写了一道题啊
>
> 我们注意到 D 的子串中含有 `Nim`，猜测此题是全场最简单的题目。
>
> 懂你意思。

## 思路
简单博弈论。

考虑如果存在一堆石子为 $0$ 了，那么此时先手可以把其它堆都拿掉，这样对手就寄了，先手必胜。

同样的可以推广为：若存在一堆石子 $<k$，先手必胜。

那么若 $\min \ge k$ 怎么办呢，也是简单的，我们把所有堆的石子数量 $-k$ 然后递归子问题即可（因为子问题中无法操作者操作后一定会产生一堆 $<k$）。

那么只要最简子问题中先手能操作 $k$ 次就赢了。

## 代码
简单不放了。

---

### 题解 6：题解：AT_arc229_d [ARC229D] Nim_k ?

- 作者：Trent900（UID 1145280）
- 发布时间：2026-09-07 21:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3aznjfe9

首先这是一个公平组合游戏，有一种方法就是猜一个 P 状态然后证明。

首先，如果剩下的总个数小于 $K$，那肯定是 P 了。

我们手玩一下最小值：发现似乎可以让最小值为 $m$，然后 $K > \sum A_i - m$ 就是 P position。

然后考查一个回合：因为总共有 $K + 1$ 堆石子，所以进行 $K$ 次操作之后，显然有一堆没有变。

那么，如果这一堆包括了最小值，那么只需要满足那一堆没变的至少比新最小值 $\ge K$。

那么不妨直接让最小值一次性减少 $K$。

考虑到终止状态的 $m = 0$，那么我们对 P position 加一个限定，$K|m$。

这样，如果碰了最小值，就至少需要减去 $K$ 了。但是如果最小值不变，显然剩下的多余数量又不够满足 $K$ 次操作，所以 P 不能到达 P。

那么考虑 N 能否到达 P：

- 假设此时的 $K|m$，那直接把其它的堆全部变成 $m$ 即可。因为根据定义，此时至少有 $K$ 个石子可供操作。

- 否则，将其中 $K$ 堆石子变成离 $m$ 最近的 $K$ 的倍数即可。

所以，P position 当且仅当

$$K|\min A_i, K > \sum A_i - \min(A_i)$$

---

### 题解 7：题解：AT_arc229_d [ARC229D] Nim_k ?

- 作者：Redshift_Shine（UID 475403）
- 发布时间：2026-09-09 00:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/w758inlk

我们从最底层开始，尝试构造必败局面。

显然，若一个序列的元素和小于 $k$，那么必败。

根据公平博弈的定义，若一个状态可以通过一步操作到达某个必败状态，那么其为必胜状态。根据以上条件，不难证明任意最小元素小于 $k$ 且元素和不小于 $k$ 的序列都是必胜局面。

现在考虑这样一种情况。有一个包含 $k+1$ 个 $k$ 的序列。在这种情况下，显然，无论进行何种操作，操作后序列最小值必定小于 $k$，且一定留存至少一个元素为 $k$。那么其为必败情况。类似的，在全 $k$ 基础上，增加序列中任意元素，且增加的值的总和不超过 $k-1$，同样是必败局面。

然后我们发现，只要将所有元素减去 $k$，就直接变为了最基础的必败情况……

因此，此题得解。在必败局面内，序列最小值为 $k$ 的倍数，且序列元素和与 $k(k+1)$ 的差小于 $k$。

时间复杂度 $O(k)$。

---

### 题解 8：题解：AT_arc229_d [ARC229D] Nim_k ?

- 作者：ty_mxzhn（UID 768195）
- 发布时间：2026-09-08 08:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xsa98s93

[题目链接](https://www.luogu.com.cn/problem/AT_arc229_d)。

第一，若 $\sum A_i< k$，先手必败。

证明：第一步先手就会失败。

第二，否则，若存在 $A_i<k$，先手必胜。

证明：第一步先手移除除了这一堆的所有堆，第二步后手就会失败。

第三：否则，若 $B_i=A_i-k$，$B_i$ 的博弈结果和 $A_i$ 结果一致。

证明：若当前先手操作完后，存在 $A_i<k$，则后手必胜，先手必败。而此时先手也无法只让 $\sum A_i <k$。

保持 $A_i\ge k$，和 $B_i$ 的博弈结果一致。

先整体减去很多次 $k$ 直到有 $A_i<k$，然后判断是否满足条件一即可。

---

### 题解 9：ARC229D 题解

- 作者：Gapple（UID 481437）
- 发布时间：2026-09-07 18:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gllz5faf

不妨设 $A_1 \le A_2 \le \cdots \le A_{K + 1}$。

考虑一些显然的结论，比如：如果**开局**有一个 $A_i < K$，那先手就可以把剩下的石子堆全部取完，这样后手就做不了 $K$ 次操作，所以存在 $A_i < K$ 说明先手必胜。

这样我们只需做全部 $A_i \ge K$ 的情况。发现如果全部 $A_i = K$，那么先手无论做什么操作，操作后都会存在 $A_i < K$，这样后手必胜。这说明两人一定会争夺每个石头堆中 $> K$ 的部分。

那么原问题 $f(A_1, A_2, \cdots, A_{K + 1})$ 可以被转化成 $f(A_1 - K, A_2 - K, \cdots, A_{K + 1} - K)$。设 $M = K \left \lfloor \dfrac{A_1}{K} \right \rfloor$，则问题最终转化成 $f(A_1 - M, A_2 - M, \cdots, A_{K + 1} - M)$。显然最后的 $A_1 < K$。

- 若 $A_1 = 0$：
  - 若 $\sum A_i \ge K$：先手就可以把所有石子都取完，先手必胜。
  - 否则：先手做不了 $K$ 次操作，后手必胜。
- 否则：套用本文开头的“显然的结论”，有先手必胜。

:::info[Code]
```cpp
#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>

using namespace std;
using i64 = long long;

struct Solution {
    void main()
    {
        int K;
        cin >> K;

        vector<int> A(K + 1);
        for (int& x : A)
            cin >> x;

        iter_swap(ranges::min_element(A), A.begin());
        int minus = A[0] - A[0] % K;
        for (int& x : A)
            x -= minus;

        if (A[0] == 0)
            cout << (reduce(A.begin() + 1, A.end(), 0LL) >= K ? "Alice\n" : "Bob\n");
        else
            cout << "Alice\n";
    }
};

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);

    int t = 1;
    cin >> t;

    while (t-- > 0)
        Solution().main();

    return 0;
}
```
:::

---

### 题解 10：题解：AT_arc229_d [ARC229D] Nim_k ?

- 作者：Shellchen（UID 935896）
- 发布时间：2026-09-07 18:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/idk4j3yl

怎么又是博弈论。~~AtCoder Random-guess-solution Contest。~~

下文 A=Alice，B=Bob。

首先，如果总共没有 $K$ 个石子，那 A 第一次就操作不了了，B 必胜。

其次，如果有一堆小于 $K$ 个，那么 A 可以把其它堆全部取完，B 无法操作，A 必胜。

如果所有堆都大于 $K$ 个，那么 A 肯定不能把任何一堆取到小于 $K$。于是如果所有堆减去 $K$ 后总石子个数小于 $K$，那么 B 必胜。

否则，如果有一堆小于 $2K$，那么 A 可以把其它堆都变成 $K$，B 必定要把其中一堆整成小于 $K$，A 必胜。

以此类推，可以得到如下策略：

假设所有堆都大于 $xK$，且有一堆小于 $(x+1)K$。如果所有堆减去 $xK$ 的总和小于 $K$，那么 A 一定要让一堆小于 $xK$，B 必胜；否则，A 把除了小于 $(x+1)K$ 那一堆弄成 $xK$，A 必胜。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ui unsigned int
#define i128 __int128_t
#define u128 __uint128_t
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#ifdef int
#define inf 1e18
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#else
#define ll long long
#define inf 1e9
#define infl 1e18
#define popc(x) __builtin_popcount(x)
#define ctz(x) __builtin_ctz(x)
#define clz(x) __builtin_clz(x)
#define popcl(x) __builtin_popcountll(x)
#define ctzl(x) __builtin_ctzll(x)
#define clzl(x) __builtin_clzll(x)
#define pll pair<ll,ll>
#endif
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define sin(x) sinl(x)
#define cos(x) cosl(x)
#define tan(x) tanl(x)
#define push emplace
#define pb emplace_back
#define pf emplace_front
const int N=1e6+10,mod=1e9+7;
int a[N];
void solve()
{
	int k;
	cin>>k;
	int t=1e18;
	for(int i=1;i<=k+1;i++) cin>>a[i],t=min(t,a[i]/k);
	int s=0;
	for(int i=1;i<=k+1;i++) s+=a[i]-t*k;
	if(s>=k) cout<<"Alice\n";
	else cout<<"Bob\n";
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
}
```
:::

---

### 题解 11：那什么的博弈论

- 作者：FaILuReG_Bot（UID 486677）
- 发布时间：2026-09-07 20:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3nubapfx

我的博弈论能力已经低到我没法想象了。

在一定程度上参考了官解的证明。

下面我们抛出一个结论。记 $M = \min_{1 \le i \le k + 1}{a_i}$，$s = \sum_{i = 1}^{k + 1}{(a_i - M)}$，那么一个局面是一个 $\operatorname{P-position}$，当且仅当：

- $M \equiv (k)$ 且 $s < k$。

我们要证明这个东西成立，需要满足这些条件：

- 所有 $\operatorname{P-position}$ 的后继状态均为 $\operatorname{N-position}$。
- 由一个 $\operatorname{N-position}$，必存在一种方式可以到达 $\operatorname{P-position}$。

首先地，我们发现这个游戏的结束局面满足 $s < k$，这时先手不能再操作。

接着我们分别去证上面的两个东西。

1. 所有 $\operatorname{P-position}$ 的后继状态均为 $\operatorname{N-position}$。考虑到我们的 $M^{\prime}$ 必然不会等于 $M$，因为我们至少删去 $k$。然后你会发现这样的话总会有至少一个数 $\ge M$，差值也至少是 $k$，对于 $s < k$ 这个条件是无法满足的。

2. 由一个 $\operatorname{N-position}$，必存在一种方式可以到达 $\operatorname{P-position}$。我们记当前的最小值 $M_1 = pk + q$，其中 $p,q$ 为非负整数。我们将这里除了 $M_1$ 外的其他数都变为 $pk$ 即可满足条件。

至此我们证明了这个 $\operatorname{P-position}$ 的充要性。现在只需扫一遍判断一下这个条件就做完了。时间复杂度 $O(n)$。

::::info[Code]
```cpp
#include <bits/stdc++.h>
#define File(x) freopen(x".in", "r", stdin), freopen(x".out", "w", stdout)
#define rep(i, l, r) for (int i = (l), i##END = (r); i <= i##END; i ++)
#define dwn(i, r, l) for (int i = (r), i##END = (l); i >= i##END; i --)
using namespace std; typedef long long i64;

template<typename T1, typename T2>
inline void Max(T1 &x, const T2 &k){ x = (x > k ? x : k); }
template<typename T1, typename T2>
inline void Min(T1 &x, const T2 &k){ x = (x < k ? x : k); }

namespace Sol{
  const int N = 2e5 + 5;
  int a[N], n; i64 s;
  void main(){
    cin >> n; int mn = 2e9; s = 0;
    rep(i, 1, n + 1) cin >> a[i], Min(mn, a[i]);
    rep(i, 1, n + 1) s += (a[i] - mn);
    if (s < n && mn % n == 0)
      cout << "Bob\n";
    else cout << "Alice\n";
  }
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  int T = 1; cin >> T;
  while (T --) Sol :: main();
  return 0;
}
```

::::

---

### 题解 12：题解：AT_arc229_d [ARC229D] Nim_k ?

- 作者：AxDea（UID 223884）
- 发布时间：2026-09-09 18:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j4l34znp

## [D - Nim_k ?](https://atcoder.jp/contests/arc229/tasks/arc229_d)

考虑什么情况必败，发现为 $\sum A < K$。

那么，在堆数 $\le K$ 的时候，$\sum A \ge K$ 必胜，$\sum A < K$ 必败。

再考虑堆数 $= K + 1$ 的情况。

可以发现，如果 $\exist i, s.t.A_i < K$，那么删掉除了 $i$ 的其他堆，就能胜利。这是必胜的。

再考虑 $\min\limits_i A_i \ge K$ 的情况。发现如果 $\sum\limits_i A_i - K < K$，那么就会落入上面的必胜的情况，所以这个时候是必败的。

这个时候发现一个事情，如果 $A_i\leftarrow A_i - K$，游戏等价于原游戏。

所以只要找出最小的 $\tau = \left\lceil{A_i\over K}\right\rceil - 1$，让 $A_i\leftarrow A_i - \tau K$。那么根据原游戏，存在 $A_i < K$，先手必败。对于 $A_i \ge K$ 的情况，$\sum\limits_i A_i - K < K$ 时，先手必败，否则先手可以将当前状态转化为前面的情况，必胜。

```cpp
#include<bits/stdc++.h>
#define forn(i,s,t) for(int i=(s);i<=(t);++i)
#define form(i,s,t) for(int i=(s);i>=(t);--i)
#define rep(i,s,t) for(int i=(s);i<(t);++i)
using namespace std;
typedef long long ll;
void solve() {
    ll K;
    cin >> K;
    vector<ll> a(K + 1, 0);
    ll mn = 1e9;
    forn (i, 0, K) cin >> a[i], mn = min(mn, (a[i] + K - 1) / K);
    mn -- ;
    ll small = 1e9, sum = 0;
    forn (i, 0, K) a[i] -= mn * K, small = min(small, a[i]), sum += a[i] - K;
    if (small == K && sum < K) cout << "Bob\n";
    else cout << "Alice\n";
}
int main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
	int zeg = 1;
	cin >> zeg;
	while (zeg -- ) solve();
    return 0;
}
```

---

