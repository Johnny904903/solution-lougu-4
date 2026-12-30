# AT_arc123_d [ARC123D] Inc, Dec - Decomposition

- 难度：提高+/省选−（difficulty=5）
- 标签：三分, 斜率维护技巧 slope trick
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc123_d

## 题目描述

给定一个整数序列 $A = (A_1, \ldots, A_N)$。

请考虑所有满足以下条件的整数序列对 $B = (B_1, \ldots, B_N)$ 和 $C = (C_1, \ldots, C_N)$：

- 对于 $1 \leq i \leq N$，都有 $A_i = B_i + C_i$。
- $B$ 是广义单调不减的，即对于 $1 \leq i \leq N-1$，都有 $B_i \leq B_{i+1}$。
- $C$ 是广义单调不增的，即对于 $1 \leq i \leq N-1$，都有 $C_i \geq C_{i+1}$。

请你求出 $\sum_{i=1}^N (|B_i| + |C_i|)$ 的最小可能值。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3
1 -2 3
```

### 样例输出 #1

```text
10
```

### 样例输入 #2

```text
4
5 4 3 5
```

### 样例输出 #2

```text
17
```

### 样例输入 #3

```text
1
-10
```

### 样例输出 #3

```text
10
```

## 提示

## 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $-10^8 \leq A_i \leq 10^8$

## 样例解释 1

可以取使得最小值的整数序列 $B, C$ 例如如下：
- $B = (0, 0, 5)$
- $C = (1, -2, -2)$

此时 $\sum_{i=1}^N (|B_i| + |C_i|) = (0+1) + (0+2) + (5+2) = 10$。

## 样例解释 2

可以取使得最小值的整数序列 $B, C$ 例如如下：
- $B = (0, 1, 2, 4)$
- $C = (5, 3, 1, 1)$

## 样例解释 3

可以取使得最小值的整数序列 $B, C$ 例如如下：
- $B = (-3)$
- $C = (-7)$

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT arc123 D - Inc, Dec - Decomposition 题解

- 作者：Rosabel（UID 1367429）
- 发布时间：2024-10-08 15:06
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/iumnmd1n

稍微有点变式的 Slope Trick。不过还是很板。

这里默认大家都学过 Slope Trick 了。若没学过请跳转 CF13C。

考虑对 $b_i$ 作为 dp 值进行 dp。由于 $b_i+c_i=a_i$，所以 $b_i$ 一旦确定下来那么 $c_i$ 也随之确定。

观察取不同值的 $b_i$ 会对答案造成什么影响。当 $a_i\ge 0$ 时，

- 对于区间 $[-\infty,0]$，贡献是 $-b_i+c_i=a_i-2b_i$。即一个斜率为 $-2$ 的一次函数。
- 对于区间 $[0,a_i]$，贡献是 $b_i+c_i=a_i$。即一个斜率为 $0$ 的一次函数。
- 对于区间 $[a_i,+\infty]$，贡献是 $b_i-c_i=2b_i-a_i$。即一个斜率为 $2$ 的一次函数。

可以发现贡献是一个分段一次下凸函数，转折点在 $0,a_i$。同理，当 $a_i\le 0$ 时，贡献也是一个分段一次下凸函数，转折点在 $a_i,0$。

由于这些转折点的斜率变化均一样，所以可以通过维护转折点找到最优答案。

然后观察 $b_i$ 和 $c_i$ 的限制。$b_i$ 的限制即 $b_{i-1}\le b_i$。$c_i$ 的限制可以转化为 $b_{i-1}+(a_i-a_{i-1})\le b_i$。即 $b_i\ge b_{i-1}+\max(a_i-a_{i-1},0)$。对于后面的权值 $w=\max(a_i-a_{i-1},0)$，将 $i-1$ 和 $i$ 相对转折点差 $-w$ 个单位（在直线上看就是将 $[i,n]$ 的所有转折点整体向左平移 $w$ 个单位）可以将问题简化为 $b_{i-1}\le b_i$。然后就是 Slope Trick 板子了。实现是 $\Theta(n\log n)$ 的，瓶颈在优先队列。

[code](https://atcoder.jp/contests/arc123/submissions/58556830)

---

### 题解 2：题解：AT_arc123_d [ARC123D] Inc, Dec - Decomposition

- 作者：终焉折枝（UID 837396）
- 发布时间：2026-09-28 20:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2y531t0n

## AT_arc123_d *2143

[D - Inc, Dec - Decomposition](https://atcoder.jp/contests/arc123/tasks/arc123_d)

给出 $A_i$，你需要构造一个不降的 $B_i$ 和一个不升的 $C_i$，使得 $A_i = B_i + C_i$，代价是 $\sum (|B_i| + |C_i|)$，你只需要给出最小的代价。

$1 \le n \le 2 \times 10 ^ 5, - 10 ^ 8 \le A_i \le 10 ^ 8$。

---

首先我最开始以为 $B_1 = 0$ 的时候很优，但是错了，不过因祸得福我获得了一个思路。

我们不难发现对于一个已知的 $A_i$ 序列，我们只要知道了 $B_1$，便可递推出 $B_i$ 和 $C_i$，而这个过程实际上是 $\mathcal{O}(n)$ 的，我们实际上并不知道 $B_1$ 应该怎么取，可能靠近 $0$ 的时候很优，但是为了配合 $C_i$ 有的时候需要取特别大，有时候需要取特别小，因此我们简单思考发现对于 $B_1$ 作为自变量的时候，关于 $\sum (|B_i| + |C_i|)$ 的答案一定是一个凸函数。

于是我们可以考虑三分这个 $B_1$ 求最优的答案，利用递推进行 check。

时间复杂度 $\mathcal{O}(n \log V)$。

---

### 题解 3：题解：AT_arc123_d [ARC123D] Inc, Dec - Decomposition

- 作者：Aohana（UID 1343201）
- 发布时间：2026-09-15 21:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gvzcjd4f

### Sol

不妨设 $b_i \geq 0$ 且 $c_i \leq 0$，显然不符合这种条件的方案都可以调整为这种形式。

我们记 $P_i = \sum_{k = 2}^i \max(0, a_k - a_{k - 1})$。

特别地，$P_1 = 0$。

那么我们就令下面的式子最小：

$$
\sum_{i = 1}^n (|b_1 + P_i| + |a_1 - P_i - b_1|) = \sum_{i = 1}^n (|b_1 - (-P_i)| + |b_1 - (a_1 - P_i)|)
$$

那让这个式子最小化就是一个经典的贪心了，只要让 $b_1$ 为其他这些点的中位数即可。

具体贪心策略可见 [P10452 货仓选址](https://www.luogu.com.cn/problem/P10452)。

```
#include <cstdio>
#include <cstring>
#include <iostream>
#include <algorithm>
#include <cmath>

using namespace std;

typedef long long LL;

const int N = 200010;

int n;
LL a[N], p[N];
LL z[N << 1];
int cnt;

int main()
{
	scanf("%d", &n);
	for (int i = 1; i <= n; i ++ ) scanf("%lld", &a[i]);
	
	for (int i = 2; i <= n; i ++ ) p[i] = p[i - 1] + max(0ll, a[i] - a[i - 1]);
	
	for (int i = 1; i <= n; i ++ )
	{
		z[ ++ cnt] = -p[i];
		z[ ++ cnt] = a[i] - p[i];
	}
	
	sort(z + 1, z + 1 + cnt);
	
	LL m = z[n];
	LL res = 0;
	for (int i = 1; i <= 2 * n; i ++ ) res += abs(m - z[i]) ;
	printf("%lld\n", res);
	
	return 0;
}
```

---

### 题解 4：AT_arc123_d [ARC123D] Inc, Dec - Decomposition

- 作者：Liujy_bc（UID 518017）
- 发布时间：2025-07-18 09:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jwbkvsf1

听同学讲的一种可以比较无脑维护的 slope trick 的做法，随便找个板题来写一下了。前面把题目转换成加凸包和平移的部分可以看其它题解。  
感觉大部分刚开始学习这个技巧大概都是学的两个堆分别维护大于 $0$ 和小于 $0$ 的斜率，但是这样有时候非常麻烦，插入端点的时候需要分讨要把哪边队列的端点塞到另外一边去，并且需要十分小心地维护当前的最小值。  
但是我们发现，对于一些题，我们在维护过程中并不关心当前的最小值，也就是说实际上我们并不关注斜率为 $0$ 的这一段具体是什么样的。我们可以转而维护斜率最小的段的函数，把它写成 $kx+b$ 的形式，这一段函数维护起来在大多数题目中都会比较好分析。  
比如说在这道题中，显然 $k$ 每次都是加上 $-2$，$b$ 每次加上 $a_i$。具体来说是因为我们维护的这个线段在所有拐点左边，所以每次被加上的函数显然是 $-2x+a_i$。  
至于在平移的时候，设平移了 $w$ 个单位，那么平移不改变斜率，然后 $b$ 要减去 $kw$。  
最后求最小值就是从斜率最小的线段开始把整个凸包扫一遍求出斜率为 $0$ 的这一段就可以了。  
维护的时候就是每次无脑把 $0,0,a_i,a_i$ 四个拐点塞进堆，这四个点的顺序是什么样的不重要，然后丢掉最大的两个拐点，避免了分讨，代码十分好写。  

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
mt19937 rd(time(0));
const int N=2e5+5;
int n,a[N];
ll tg,b;priority_queue<ll> q;
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++)scanf("%d",&a[i]);
	q.push(0),q.push(0),q.push(a[1]),q.push(a[1]);
	q.pop(),q.pop(),b+=a[1];
	for(int i=2;i<=n;i++){
		int x=max(a[i]-a[i-1],0);
		tg+=x,b+=(ll)(q.size())*x,b+=a[i];
		q.push((0-tg));
		q.push((0-tg));
		q.push((a[i]-tg));
		q.push((a[i]-tg));
		q.pop(),q.pop();
	}
	while(!q.empty())b-=q.top()+tg,q.pop();
	printf("%lld\n",b);
	return 0;
}
```

---

### 题解 5：AT_arc123_d题解

- 作者：Mikazuki_Munechika（UID 265610）
- 发布时间：2023-03-09 12:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/yq56qb1x

我们首先可以钦定 $b_i \geq 0$ 且 $c_i \leq 0$ ，可以证明这个方案是一直合法的，如果 $ c_i > 0$ 则可以加到  $b_i$ 上去，反之亦然。

按照这个方案来算，我们发现 $\forall i \in [2,n]$ ，有 $b_i = b_{i-1}$ 或者 $c_i = c_{i-1}$ ，至于改变的是哪个，由 $a_i$ 与 $a_{i-1}$ 的大小关系决定。

此时答案就是关于 $b_1$ 的一个函数，因为 $b_i$ 可以 表示为 $b_1 + delta$ 产生，并且 $c_i$ 可以表示为 $c_1 + delta$ ，当 $i=1$ 时，$c_1=-b_1$，所以 $c_i$ 就可以表示为 $-b_1 + delta$ ，其绝对值也就是 $|b_1 - delta|$ 。所以答案就是一个 $\sum|b_1-p_i|$ 的形式，其中 $p_i$ 就是原先记录的 $a_i$ 和 $b_i$ ，答案的最小值也就是 $b_i = p_i$ 的中位数时的结果，带入即可。

---

### 题解 6：题解：AT_arc123_d [ARC123D] Inc, Dec - Decomposition

- 作者：ZnPdCo（UID 560700）
- 发布时间：2024-10-14 21:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/58fhegsv

> 题目大意：给出长为 $n$ 的序列 $a$，构造长为 $n$ 的序列 $b,c$，要求：
>
> - $b$ 非严格递增。
> - $c$ 非严格递减。
> - $b_i+c_i=a_i$ 。
>
> 最小化 $\sum_{i=1}^n |b_i|+|c_i|$。

我们有一个结论：最优解一定满足 $\forall i$，$b_i=b_{i-1}\lor c_i=c_{i-1}$。关于这一点，目前题解区有部分证明错误了。下面是正确的证明过程：

考虑反证法，对于一个合法序列，假设 $b_x<b_{x+1}\land c_x>c_{x+1}$，我们定义两种操作：

- 操作 $1$：把 $b_1\sim b_x$ 加一，$c_{1}\sim c_x$ 减一；
- 操作 $2$：把 $b_{x+1}\sim b_n$ 减一，$c_{x+1}\sim c_n$ 加一。

上述两种操作都不会影响答案的合法性，而其中必定会有一个操作可以使得答案不会更劣：

- 当 $b_x< 0$ 时，操作 $1$ 不会更劣，因为 $\forall i\le x$，$|b_i|$ 只会减少 $1$，而 $|c_i|$ 最多增加 $1$。
- 当 $0<b_{x+1}$ 时，操作 $2$ 不会更劣。

所以**最优解一定满足** $\forall i$，$b_i=b_{i-1}\lor c_i=c_{i-1}$。假如我们确定了 $b_1$，得到了 $c_1$，就可以计算出整个序列：

当 $a_{i-1}\le a_i$ 时，令 $b_i\gets b_{i-1}+a_i-a_{i-1}$；当 $a_{i-1}>a_i$ 时，令 $c_i\gets c_i+a_i-a_{i-1}$。

问题是我们不知道 $b_1$ 的具体值，考虑模拟退火，可以通过。原因是上述方法得出的答案是单峰的，接下来进行证明：

上述转移方法实际上就是：

- $b_i\gets b_{i-1}+\max(0,a_i-a_{i-1})$；
- $c_i\gets c_{i-1}+\max(0,a_{i-1}-a_i)$。

答案是 $|b_1|+|a_1-b_1|+|b_1+\max(0,a_i-a_{i-1})|+|a_1-b_1+\max(0,a_{i-1}-a_i)|+\cdots$ 的形式。

实际上这个式子就是类似于：$\sum |x-p_i|$ 的一个式子，显然这个式子是单峰的。所以答案是单峰的。为了时间复杂度正确，写了三分：

```cpp
#include <bits/stdc++.h>
#define ll __int128
#define N 200010
using namespace std;
ll n, a[N], ans = -1;
ll calc(ll x) {
    ll b = x, c = a[1] - b, res = abs(b) + abs(c);
    for(int i = 2; i <= n; i++) {
        if(a[i] >= a[i - 1]) b += a[i] - a[i - 1];
        else c -= a[i - 1] - a[i];
        res += abs(b) + abs(c);
    }
    if(ans != -1) ans = min(ans, res);
    else ans = res;
    return res;
}
int main() {
    read(n);
    for(int i = 1; i <= n; i++) {
        read(a[i]);
    }
    ll l = -1e18, r = 1e18;
    while(l <= r) {
        ll mid = (l + r) / 2;
        ll midl = mid - 1;
        ll midr = mid + 1;
        calc(mid);
        if(calc(midl) < calc(midr)) {
            r = midl;
        } else {
            l = midr;
        }
    }
    write(ans);
}
```

---

### 题解 7：D - Inc, Dec - Decomposition 题解

- 作者：James0602（UID 110685）
- 发布时间：2022-11-25 21:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/u14g2da6

[AT_arc123_d](https://www.luogu.com.cn/problem/AT_arc123_d)

**题目大意** ：给定序列 $A$，构造序列 $B,C$ 使得 $\forall i,A_i=B_i+C_i$，并且 $B$ 非严格递增，$C$ 非严格递减。最小化 $\sum_{i=1}^n(|B_i|+|C_i|)$。

首先有一个比较显然的贪心，就是如果说 $A_i>A_{i+1}$，则 $B_{i+1}=B_i,C_{i+1}=C_{i}+A_{i+1}-A_{i}$，否则 $C_{i+1}=C_i,B_{i+1}=B_i+A_{i+1}-A_{i}$。

证明：考虑反证法，假设 $\exists i,B_{i+1}>B_i\land C_{i+1}<C_i$，则将 $B_{i+1}-1,C_{i+1}+1$ 答案一定不会更劣。于是一直重复上述操作使得 $B_i=B_{i+1}$ 或 $C_{i}=C_{i+1}$。

接着我们考虑确定 $B_1,C_1$。一种感性一点的方式是使用三分，但有一种 $O(n)$ 的做法。

因为每次 $B,C$ 的增量是一定的，于是我们设 $B_{i+1}=B_{i}+p_{i+1}$，$C_{i+1}=C_i+q_{i+1}$。 

考虑设 $B_1=x,C_1=A_1-x$，于是我们就可以将 $B_i,C_i$ 用含 $x$ 的式子表示出来，接着将其带入原式，得 $\sum |x-u_i|+|v_i-x|=\sum|x-u_i|+|x-v_i|$，其中 $u_i,v_i$ 已知。

于是问题转化为考虑求 $\sum |x-a_i|$ 的最小值，其中 $a$ 已知。显然的想法是 $x$ 取所有 $a$ 的中位数。

考虑证明，不妨设 $a$ 非严格递增，则可以发现当 $x$ 在 $[a_1,a_n]$ 中优于在外面，并且在其中任意一个位置都有 $|x-a_1|+|x-a_n|=a_n-a_1$，于是可以将 $a_n,a_1$ 去掉，接着考虑 $a_2,a_{n-1}$，以此类推。

---

### 题解 8：题解：AT_arc123_d [ARC123D] Inc, Dec - Decomposition

- 作者：RpUtl（UID 731650）
- 发布时间：2026-09-30 09:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ku1573dl

这种题一百万年想不出来/dk。

首先，不难有两个条件，分别是 $B_i\ge B_{i-1},A_i-B_i\le A_{i-1}-B_{i-1}$ 得出 $B_i\ge B_{i-1}+\max(a_i-a_{i-1})$，这个增量是必须的。

首先定义 $P_k=\sum_{i=2}^k\max(a_i-a_{i-1},0)$，可以得到 $P_k$ 是单调不下降的。这是显然的，其含义为一个前缀的所有的必须增量之和。

其次定义 $X_i=B_i-P_i$，$X_i$ 也是单调不下降的，因为 $B_i$ 这个数中，有一部分是必须的增量，但是在某些位置可以增加一些不要求的，这些的和就是 $X_i$。

定义 $Q_i=A_i-P_i$，则有 $C_i=Q_i-X_i$，这一步是为了下面的构造，且 $Q_i$ 是单调不上升的，可以通过 $A_i,A_{i-1}$ 的大小关系得出 $Q_i,Q_{i-1}$ 的大小关系。

不难发现，我们现在的问题是确定一组单调不下降 $X_i$，最小化：

$$\sum_{i=1}^n|X_i+P_i|+|Q_i-X_i|$$

等价于

$$\sum_{i=1}^n|(-P_i)-X_i|+|Q_i-X_i|$$

不难发现，这个式子的下界是 $\sum_{i=1}^n|A_i|$，当且仅当 $\forall i,X_i\in [\min(-P_i,Q_i),\max(-P_i,Q_i)]$，定义这个区间为 $[L_i,R_i]$。

根据推导出的单调性，可以发现 $[L_i,R_i]$ 是向左移动的，但是 $X_i$ 是向右移动的，所以所有的 $X_i$ 应当相同取值。

现在问题被转化为：数轴上有若干点，选择一个点，最小化这个点到其他点的距离之和。

这是一个经典问题，直接选取这些点横坐标的中位数即是答案。

复杂度为 $O(n\log n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 10;
typedef long long ll;
ll n, p[N], q[N], ans, a[N], l[N], r[N];;
vector<ll> num;
int main() {
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> a[i]; q[1] = a[1];
	for (int i = 2; i <= n; i++) p[i] = p[i - 1] + max(a[i] - a[i - 1], 0ll), q[i] = a[i] - p[i];
	for (int i = 1; i <= n; i++) l[i] = min(-p[i], q[i]), r[i] = max(-p[i], q[i]);
	for (int i = 1; i <= n; i++) num.push_back(l[i]), num.push_back(r[i]);
	sort(num.begin(), num.end()); ll x = num[n]; 
	for (int i = 0; i < 2 * n; i++) ans += abs(num[i] - x);
	cout << ans << '\n';
	return 0;
}
```

---

### 题解 9：题解：AT_arc123_d [ARC123D] Inc, Dec - Decomposition

- 作者：deepthinker（UID 1017740）
- 发布时间：2026-09-01 16:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yy6yd8iq

# [ARC123D] Inc, Dec - Decomposition 题解

## 思路

我们需要将序列 $A$ 拆成 $B+C$，其中 $B$ 单调不减，$C$ 单调不增，最小化 $\sum (|B_i|+|C_i|)$。


我们考虑 $C_i = A_i - B_i$。由于 $C$ 单调不增，有：

$$
A_i - B_i \ge A_{i+1} - B_{i+1}
$$

即：

$$
B_{i+1} - B_i \ge A_{i+1} - A_i
$$

令 $D_i = A_{i+1} - A_i$，则：

$$
B_{i+1} \ge B_i + D_i
$$

若 $D_i \ge 0$，则 $B$ 至少增加 $D_i$；若 $D_i < 0$，则 $B$ 最多减少 $-D_i$，但由于 $B$ 单调不减，$B_{i+1} \ge B_i$，所以此时 $B$ 可以不变。

综合起来：

$$
B_{i+1} - B_i \ge \max(0, D_i)
$$

令 $P_i = \max(0, A_{i+1} - A_i)$，则 $B$ 必须满足：

$$
B_{i+1} \ge B_i + P_i
$$

 然后我们需要找到最优的 $B$:

设 $B_1 = x$。则：

$$
B_i = x + \sum_{j=1}^{i-1} P_j
$$

令 $S_i = \sum_{j=1}^{i-1} P_j$（其中 $S_1 = 0$），则：

$$
B_i = x + S_i
$$

因此 $C_i = A_i - B_i = A_i - x - S_i$。

目标函数为：

$$
f(x) = \sum_{i=1}^N \left( |x + S_i| + |x + S_i - A_i| \right)
$$

记 $T_i = S_i$，$U_i = S_i - A_i$。则：

$$
f(x) = \sum_{i=1}^N \left( |x + T_i| + |x + U_i| \right)
$$

令 $V_i = -T_i$，$W_i = -U_i$，则：

$$
f(x) = \sum_{i=1}^N \left( |x - V_i| + |x - W_i| \right)
$$

这是关于 $x$ 的绝对值函数之和，最小值在 $2N$ 个数的中位数处取得。

所以答案就是取 $x$ 为这 $2N$ 个数的中位数时对应的函数值。

然后就正常的 slope trick dp 解决就行了。

---

### 题解 10：AT_arc123_d

- 作者：NatsuYume_（UID 740322）
- 发布时间：2024-10-21 18:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bfi8lowl

感觉 slope trick 运用的不太熟练啊。不过还是创过去了。

首先考虑题目中给出的限制即 $b_i\le b_{i+1},c_i\ge c_{i+1}$，因为 $b_i+c_i=a_i$，转化成 $b_{i+1}\ge\max(a_{i+1}-a_i,0)+b_i$。

然后观察到 $|b_i|+|c_i|\le|b_i+c_i|=|a_i|$，当且仅当 $b_i,c_i$ 同正负的时候取得等号，否则若 $b_i>\max(a_i,0)$ 会多出 $b_i-\max(a_i,0)$，若 $b_i<\min(a_i,0)$ 会多出 $\min(a_i,0)-b_i$。

然后就可以考虑暴力 dp 算最少多出多少。$dp_{i,j}$ 表示当前枚举到第 $i$ 个数，$b_i=j$ 的最小代价。则 $dp_{i,j}=\min_{k<j-\max(a_i-a_{i-1},0)} dp_{i-1,k}+c(i,j)$。$c(i,j)$ 是上面提到的多出的贡献。

考虑优化。容易发现对于一个 $i$，$c(i,j)$ 形如一条斜率为 $-1$ 的射线拼上一段 $y=0$ 的线段再拼上一条斜率为 $1$ 的射线。容易联想到 slope trick。

考虑设 $f_{i,j}=\min_{k<j-\max(a_i-a_{i-1},0)}dp_{i,k}$，维护 $f_i$。不难发现 $f_i$ 单调不增。考虑斜率为 $-1$ 的射线对 $f_i$ 的影响，显然就是在 $\min(a_i,0)-1$ 的位置插入了一个折点。对于斜率为 $1$ 的，若会影响到当前最小值的那一段，则会删掉最后一个折点，再在 $\max(0,a_i)-1$ 位置插入一个折点，同时令最左侧最小值的位置为 $p$，则使答案增加 $(p-\max(a_i,0)+1)\times 2$。

此外每次 $k<j-\max(a_i-a_{i-1},0)$ 也就是整体向右平移一段距离，打个标记维护即可。

code：

```cpp
int n,m;
multiset<ll> st;
void Yorushika(){
	read(n);
	ll ans=0,d=0,lst=0;
	rep(i,1,n){
		int x;read(x);
		if(i>1){
			d+=max(x-lst,0ll);
		}
		int l,r;
		if(x>=0){
			l=0,r=x;
		}else{
			l=x,r=0;
		}
		ans+=abs(x);
		if(st.size()&&*prev(st.end())+d>=r){
			ans+=(*prev(st.end())+d-r+1)*2;
			st.erase(prev(st.end()));
			st.insert(r-d-1);
		}
		st.insert(l-1-d);
		lst=x;
	}
	printf("%lld\n",ans);
}
signed main(){
	int t=1;
	//read(t);
	while(t--){
		Yorushika();
	}
}
```

---

