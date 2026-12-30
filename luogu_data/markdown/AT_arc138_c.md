# AT_arc138_c [ARC138C] Rotate and Play Game

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc138_c

## 题目描述

有 $N$ 张卡牌，编号从 $1$ 到 $N$，第 $i$ 张牌上写有数字 $A_i$。本题中 $N$ 为偶数。

Snuke 和 Min 先生将要玩一个游戏。游戏有 $N$ 轮，两人交替操作，Snuke 先手。玩家进行以下操作。
- Snuke 的回合：他可以选择拿走任意一张没有被拿走的卡牌。
- Min 先生的回合：他会拿走**编号**最小的没有被拿走的卡牌。

Snuke 的得分是他拿走的牌上写的数字之和。Snuke 会用最优策略进行游戏来最大化他的得分。

碰巧，作为 Snuke 的一个大粉丝，你打算下黑手来最大化 Snuke 的得分。游戏开始前，你将执行以下操作一次：

- 选择一个整数 $k(0\le k\le N -1)$，然后循环左移卡牌上的数字 $k$ 的距离。也就是说，卡牌 $1,2,\cdots,N$ 上将依次写有 $A_{k+1},A_{k+2},\cdots,A_N,A_1,\cdots,A_k$。

找出最大化得分的 $k$的值，还有选择此 $k$ 时的得分。

## 输入格式

第一行一个整数 $N(2\le n\le 2\times 10^5)$。保证 $N$ 是偶数。

第二行 $N$ 个整数 $A_1,A_2,\cdots,A_N(1\le A_i\le 10^9)$。

## 输出格式

输出一行两个整数。第一个整数 $k(0\le k\le N-1)$ 表示你选择的整数，第二个整数 $s$ 表示此时的得分。如果有多种 $k$ 可以最大化 $s$，输出任意一种均可。

## 样例

### 样例输入 #1

```text
4
3 4 1 2
```

### 样例输出 #1

```text
1 7
```

### 样例输入 #2

```text
2
1 1
```

### 样例输出 #2

```text
0 1
```

### 样例输入 #3

```text
10
716893678 779607519 555600775 393111963 950925400 636571379 912411962 44228139 15366410 2063694
```

### 样例输出 #3

```text
7 3996409938
```

## 提示

**样例 1 解释**

如果你选择 $k=1$，卡牌 $1,2,3,4$ 上将分别写有 $4,1,2,3$。游戏进行过程如下。

- Snuke 拿走卡牌 $1$。
- Min 先生拿走卡牌 $2$。
- Snuke 拿走卡牌 $4$。
- Min 先生拿走卡牌 $3$。

此情况下，Snuke 的得分为 $7$。

对于此输入，$k=2,3$ 同样为正确答案。

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：arc138C 题解

- 作者：TillTheEnd（UID 649485）
- 发布时间：2022-10-25 20:36
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/3ex8fm9w

题意：A 先手玩游戏。有 $n$ 个数 $a_1-a_n$，A 每次可以任意取一个数，B 每次会取没有被取的数中下标最小的一数。保证 $n$ 为偶数。最大化 A 拿到的数字和。A 可以选择一个数字 $k \in [0,n)$，把第 $1$ 至第 $k$ 个数依次提到数组的最后面。求 $k$ 与最大化数字和。

首先我们猜测，最大的 $n/2$ 个数字可以被一起选走。

利用那个大一点的样例一试，还真可以！

那么，如何构造这样的 $k$ 呢？

数字大小已经不重要了，按照它们是否是最大的 $n/2$ 个数，我们把它们替换为 $0/1$。

A 不能让 B 取到 $1$。如果第 $i$ 步时失败了，说明前 $2i$ 个数中 $1$ 的个数超过 $0$ 的个数。

不妨把条件放宽点，我们尝试让前缀的任意 $i$ 个数 $1$ 的个数不多于 $0$ 的个数。

看到不多余与前缀，就想到 Catalan，就想到折线图。

上折线图，$1$ 表示往上走一步，$0$ 表示往下走一步。则折线图不能走到 $0$ 之上。

只要从折线图的最高点出发，就一定不会走到 $0$ 之上。因为起点终点的高度都是 $0$，前面任意数放到最后面时高度都是原有高度，所以不会超过原折线图最高点。

上面说可能有点抽象，来点具体例子。

![](https://cdn.luogu.com.cn/upload/image_hosting/qons7ob9.png)

上面是 $6$ 个数的一个例子（请忽略标号混乱），对应数组 $[1,0,1,1,0,0]$

注意到 A5 是最高点，所以应当让新数组从 A5 开始，为 $[0,0,1,0,1,1]$。

结束。

[code](https://atcoder.jp/contests/arc138/submissions/33912408)

CSP2022 rp++

---

### 题解 2：题解：AT_arc138_c [ARC138C] Rotate and Play Game

- 作者：#SUSPENDED#（UID 1198226）
- 发布时间：2026-08-18 10:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wnp3a4jg

# AT_arc138_c [ARC138C] Rotate and Play Game 题解

[ATcoder 原题链接](https://atcoder.jp/contests/arc138/tasks/arc138_c)
[洛谷链接](https://www.luogu.com.cn/problem/AT_arc138_c)

蒟蒻太菜了，打模拟赛被此题爆杀，发现此题从思考方式和题目转化上都有较大启发，故写一篇题解纪念。^^

tips: 2026-9-29 修改了代码，现已AC。修改题解描述中与代码不符的地方。

[AC记录](https://atcoder.jp/contests/arc138/submissions/79622991)

## I. 题意
有 $n$ 张卡牌编号为 $1\sim n$，第 $i$ 张卡片上的数为 $a_i$。先手 Snuke 可以拿走任意一张牌，后手 Min 只能拿走最左边的牌。Snuke 的得分为他拿走的牌的分数总和，目标要使 Snuke 的得分最大。
有一种操作，选择一个数 $k(0\le k\le n - 1)$，将卡牌数列左移 $k$ 位，即讲卡牌顺序变为 $a_{k + 1}, a_{k + 2}, \dots, a_n, a_1, a_2, \dots, a_k$。
求问符合条件的任意 $k$ 和 Snuke 的最大得分。

## II.思路

首先，我们有如下几个显而易见的条件：

 1. 游戏会进行 $\frac{n}{2}$ 轮，Snuke 只能拿走 $\frac{n}{2}$ 张卡牌；
 2. Snuke 如何操作，$k$ 如何变幻，Snuke 的分数理论最大为 $n$ 张卡牌中分数前 $\frac{n}{2}$ 大的卡牌。
 3. Min 只会取最左边的牌，不会干扰我们取牌。也就是说，$k$ 和 Snuke 拿牌顺序一定，那么 Min 会取哪些拍我们也知道。

那么我们尝试想：我猜出题人肯定想让我拿满这个上界。如果我能构造出一种情况让 Snuke 把所有大数全拿走，那就直接赢了，不用考虑复杂的博弈。

于是，Snuke 的目标变为拿走分数前 $\frac{n}{2}$ 的卡牌，所以分数确定。故而这 $n$ 个数在我们眼中，只有**分数是否为前 $\frac{n}{2}$ 大**是被我们所关注的。所以，我们将分数前 $\frac{n}{2}$ 的卡牌标记为 $1$，否则标记为 $0$。

其次，要想分数为理论最大值，Snuke 就要拿走所有的 $1$，而 Min 只能拿 $0$。
直接考虑方案感觉较难，考虑正难则反，看怎么拿牌会破坏让 Min 只拿 $0$ 的约定。观察第 $i$ 轮 Min 拿牌后：

 - 此时 Snuke 和 Min 各拿走 $i$ 张牌，总共 $2\times i$ 张牌被拿走。
 - 若这 $2\times i$ 张牌中，$1$ 的数量大于 $i$ 张，则即使 Snuke 拿走 $i$ 张 $1$，Min 也会拿走至少 $1$ 张 $1$，不满足条件。

综上，若我们要 Min 拿不到任何 $1$，**前 $2\times i$ 个位置里**，要保持 $1$ 的数量不大于 $0$ 的数量。

这不是 Catalan 数板子题吗？不过这不是计数题，我们考虑参考 Catalan 数的解法：

考虑将问题转化成：你初始时站在已平面直角坐标系中，位于点 $(0, 0)$，牌堆为操作序列， $1$ 是向上走 $1$ 单位，$0$ 是向下走 $1$ 单位。

以样例 `5 9 7 4 2 8 2 3` 为例，则序列转换为 `1 1 1 0 0 1 0 0`，如下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/iwgtmx8v.png)

显然这个样例最有情况为 $k = 3$ 时得分为最大值 $29$。我们猜测这个 $k$ 可能与折现最高点有关。

更严谨地，设原标记序列为 $b_1,b_2,\dots,b_n$，其中大牌记作 $+1$，小牌记作 $-1$（这里把前面的 $0$ 换成 $-1$ 只是为了求和方便，不影响本质）。定义前缀和 
$$S_0=0,\quad S_i=\sum_{j=1}^{i} b_j \quad (1\le i\le n)$$
因为大牌和小牌各占一半，所以 $S_n=0$。

现在考虑循环左移 $k$ 位后的序列，它的第 $i$ 个前缀和为 
$$S'_i = \begin{cases}S_{k+i}-S_k, & k+i \le n,\\S_{k+i-n}+S_n-S_k = S_{k+i-n}-S_k, & k+i>n.\end{cases}$$
由于 $S_n=0$，上面两式可以统一写成 $S'_i = S_{(k+i)\bmod n} - S_k$，其中 $S_n=S_0=0$。

我们要让 Min 始终拿不到大牌，等价于要求任意前缀中大牌数不超过小牌数，即 $\forall i=1,2,\dots,n$，有 $S'_i \le 0$。
而 $S_{(k+i)\bmod n}$ 遍历了 $S_0,S_1,\dots,S_{n-1}$（当 $i\in [1, n]$ 时，$(k+i)\bmod n$ 正好遍历所有剩余下标）。因此，要使所有 $S'_i\le 0$，只需 $\forall j=0,1,\dots,n-1$ 有 $S_k \ge S_j$。
即 $S_k$ 是这些前缀和中的**最大值**。

所以，最优的 $k$ 就是前缀和序列 $S_0,S_1,\dots,S_{n-1}$ 中最大值出现的位置（下标从 $0$ 开始）。若最大值在位置 $p$，则令 $k=p$。这就是为什么我们在代码中要找前缀和的最大值。如果你的代码下标从 $1$ 开始，输出时还要把下标减 $1$。

## III.代码

```cpp
#include <bits/stdc++.h>
#define endl '\n'
#define pi pair<int, int>
#define int long long

using namespace std;
const int N = 2e5 + 10;
int n, b[N];

struct node {
    int x, id;
    bool operator<(const node &other) const {
        return x < other.x;
    }
} a[N];

signed main() {
    // freopen("rotate.in", "r", stdin);
    // freopen("rotate.out", "w", stdout);
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i].x;
        // a[i].y = a[i].x;
        a[i].id = i;
    }
    sort(a + 1, a + 1 + n);
    int ans = 0;
    for (int i = n / 2 + 1; i <= n; i++) ans += a[i].x;
    for (int i = 1; i <= n / 2; i++) b[a[i].id] = -1;
    for (int i = n / 2 + 1; i <= n; i++) b[a[i].id] = 1;
    int k = -1, ma = -1, h = 0;
    for (int i = 1; i <= n; i++) {
        h += b[i];
        if (h >= k) k = h, ma = i - 1;
    }
    cout << ma << " " << ans << endl;
    return 0;
}

```

## IV. 坑点

对于大部分样例，以 `5 9 7 4 2 8 2 3` 为例，$k = 2$ 和 $k = 3$ 时都是可行的，此时序列分别为：

 - $k = 2$ 时，序列为 `7 4 2 8 2 3 5 9`。先取 $7, 8$，之后任意顺序取 $5, 9$，得分为 $29$。
 - $k = 3$ 时，序列为 `4 2 8 2 3 5 9 7`。先取 $8$，之后任意顺序取 $8, 5, 9, 7$，得分为 $29$。

可见对于大部分情况，$k$ 取最高点和最高点前一个点都是合法的，因为你可以开局拿走第一个 $1$，而因为这个时最高点，所以下一个肯定是 $0$，所以不影响我们的得分。

**但是，对于最高点在 $0$ 的样例，直接输出 $k$ 而不减 $1$ 会导致错误。**

如：
```
4
2 3 1 4
```
应输出 `0 7` 或 `1 7` 或 `2 7` 或 `3 7`。

而根据题意，有 $0\le k\le N - 1$，如果 $k$ 不减 $1$，**输出 `4 7` 是错误的。**

---

### 题解 3：[ARC138C] Rotate and Play Game 题解

- 作者：Phartial（UID 376161）
- 发布时间：2023-02-16 12:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/biuqidxh

提供一个无脑做法。

首先观察样例可以猜测我们必然可以取到前 $\dfrac n2$ 大的数，所以我们就可以把数列重标号成 $0/1$（不是/是前 $\dfrac n2$ 大的数）。

考虑枚举偏移量，对于当前序列，设 $c_{0/1}$ 表示当前数前面 $0/1$ 的数量，如果对于某个 $1$，$c_0<c_1$，那这个 $1$ 肯定会被对方删掉（因为把它前面 $c_0$ 个 $1$ 删完后，剩下的是一段连续的 $1$，必然会导致有 $1$ 被对方删掉），所以我们需要每个 $1$ 都满足 $c_0\ge c_1$。

考虑对每个 $1$ 维护 $b_i=c_0-c_1$。条件变成了 $\min(b_i)\ge 0$，而对于一次偏移，有两种情况：

- $a_1=0$：相当于每个 $1$ 的 $c_0$ 都减一，相应的，$b_i$ 也要减一。
- $a_1=1$：相当于除了这个 $1$ 以外的 $c_1$ 都减一，相应的，$b_i$ 需要加一。特别的，对于当前这个 $1$，它的 $b_i$ 显然为 $1$（$c_0=\dfrac n2,c_1=\dfrac n2-1$）。

由此，我们只需要支持全局加减，单点赋值，全局 $\min$ 即可，可以使用线段树，时间复杂度 $O(n\log n)$。

```cpp
#include <algorithm>
#include <iostream>

using namespace std;
using LL = long long;

const int kN = 2e5 + 1;

int n, a[kN], d[kN], _v[kN], v[kN << 2], bd;
LL ans;

void B(int x, int l, int r) {
  if (l == r) {
    v[x] = _v[l];
    return;
  }
  int m = l + r >> 1;
  B(x * 2, l, m), B(x * 2 + 1, m + 1, r);
  v[x] = min(v[x * 2], v[x * 2 + 1]);
}
void U(int x, int l, int r, int t, int _v) {
  if (l == r) {
    v[x] = _v;
    return;
  }
  int m = l + r >> 1;
  if (t <= m) {
    U(x * 2, l, m, t, _v);
  } else {
    U(x * 2 + 1, m + 1, r, t, _v);
  }
  v[x] = min(v[x * 2], v[x * 2 + 1]);
}

int main() {
  ios_base::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n;
  for (int i = 1; i <= n; ++i) {
    cin >> a[i];
    d[i] = i;
  }
  sort(d + 1, d + n + 1, [](int i, int j) { return a[i] < a[j]; });
  for (int i = 1; i <= n / 2; ++i) {
    a[d[i]] = 0;
  }
  for (int i = n / 2 + 1; i <= n; ++i) {
    ans += a[d[i]];
    a[d[i]] = 1;
  }
  sort(d + n / 2 + 1, d + n + 1);
  for (int i = 1, c[2] = {0}, j = 0; i <= n; ++i) {
    ++c[a[i]];
    _v[d[i] = ++j] = c[0] - c[1];
  }
  B(1, 1, n);
  for (int k = 0; k < n; ++k) {
    if (v[1] + bd >= 0) {
      cout << k << ' ' << ans;
      return 0;
    }
    if (a[k + 1]) {
      U(1, 1, n, d[k + 1], -bd);
      ++bd;
    } else {
      --bd;
    }
  }
  return 0;
}
```

---

### 题解 4：AT_arc138_c

- 作者：#SUSPENDED#（UID 578590）
- 发布时间：2024-12-24 16:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nhiomwpa

不是，这个题的题解都不证明的？官解都没有？

容易猜测一定能取到前 $\frac n2$ 大数。考虑如何证明。

这个题原来的限制其实有点难看，考虑再加强限制，变成对方先取。此时问题显然不弱于原问题，不难发现此时可以将 B 取的视为 `(`，A 取的视为 `)`，则要求等价于括号串合法。

因为可以将开头若干个移到结尾，考虑把这个序列变成一个环。对于每一个 `)`，找到它在环上前面的第一个 `(`，让这两个配对。那么这种方案合法等价于存在一条环上 $(i,i+1)$ 的边，使得没有一个配对 $(x,y)$ 覆盖了这条边。这样就能断掉 $(i,i+1)$ 变成原问题中的序列。

然后就能发现这是恒成立的。证明考虑若不成立，一定存在如下情况。

![](https://cdn.luogu.com.cn/upload/image_hosting/9xjpac20.png)

图中 $F,G$ 在环上是重合的，为了表示方便断成链形如 $F,G$ 两点。

也就是，此时 $(A,C),(B,E),(D,G)$ 配对。但是此时显然配对可以变成 $(A,G),(B,C),(D,E)$。于是这种情况不可能出现。得证。

得到这个证明后，剩下的也很简单。只用考虑和上面一样求出配对，差分得到每条边被覆盖了多少次，找到没有被覆盖过的边断掉即可。

code：

```cpp
int n,m,top,f[N],st[N];
bool vis[N],used[N];
pii a[N];
il void upd(int l,int r){
	if(l<=r){
		f[l]++,f[r]--;
	}else{
		f[l]++,f[1]++,f[r]--;
	}
}
void Yorushika(){
	read(n);
	rep(i,1,n){
		read(a[i].fi);
		a[i].se=i;
	}
	sort(a+1,a+n+1);
	ll ans=0;
	rep(i,n/2+1,n){
		vis[a[i].se]=1;
		ans+=a[i].fi;
	}
	rep(i,1,n){
		if(!vis[i]){
			st[++top]=i;
		}
	}
	rep(i,1,n){
		while(top&&used[st[top]]){
			top--;
		}
		if(vis[i]){
			upd(st[top],i);
			used[st[top--]]=1;
		}else if(!used[i]){
			st[++top]=i;
		}
	}
	rep(i,1,n){
		f[i]+=f[i-1];
	}
	rep(i,1,n){
		if(!f[i]){
			printf("%d %lld\n",i%n,ans);
			return;
		}
	}
	assert(0);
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

### 题解 5：ARC138C 题解

- 作者：XYQ_102（UID 712337）
- 发布时间：2024-03-03 14:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4ukjsw9j

第一步通过观察大样例发现，Snuke 一定会取走最大的 $n\div2$ 个元素。

那么我们考虑对于一个静态的序列，Snuke 如何能够成功取走最大的 $n\div2$ 个元素。

发现如果最大的（要取走的）$n\div2$ 个元素为 $-1$，剩余的为 $1$ 的话，相当于对于每一个位置，前缀和都不能为负（虽然只是充分，但不必要）。证明：每一轮中，Snuke 取走最靠前的  $-1$（肯定要避免他被抢走），然后 Mr.Min 照常取一个 $+1$，于是乎原序列前缀和的性质肯定还是满足的。

现在问题就变为如何求循环位移的偏移量。注意到根据括号序列的性质，其一定有解。

那么就将这个序列复制一份，然后看 $[i,i+n-1]$ 中的前缀和最小值是否 $\ge S_i$ 即可。可以使用 ST 表或者滑动窗口一类的来做。
```cpp
#include <bits/stdc++.h>
#define il inline
#define FOR(i, a, b) for (int i = (a); i <= (b); ++i)
using namespace std;

using ll = long long;
const int maxn = 2e5 + 5;
int n, st[20][maxn << 1], lg[maxn << 1];

struct Node {
    ll val; int id;
} a[maxn << 1];

int main() {
    cin >> n;
    FOR(i, 1, n) cin >> a[i].val, a[i].id = i;
    sort(a + 1, a + n + 1, [](const Node &a, const Node &b) {return a.val > b.val;});
    ll sum = 0, tmp = a[n >> 1].val;
    FOR(i, 1, n >> 1) sum += a[i].val, a[i].val = 1;
    FOR(i, (n >> 1) + 1, n) a[i].val = -1;
    sort(a + 1, a + n + 1, [](const Node &a, const Node &b) {return a.id < b.id;});
    FOR(i, 1, n) a[n + i] = a[i];
    lg[0] = -1;
    FOR(i, 1, n << 1) st[0][i] = st[0][i - 1] + a[i].val, lg[i] = lg[i >> 1] + 1;
    FOR(j, 1, 19) FOR(i, 1, (n << 1) - (1 << j) + 1) st[j][i] = max(st[j - 1][i], st[j - 1][i + (1 << (j - 1))]);
    const int s = 31 - __builtin_clz(n);
    FOR(i, 1, n) if (a[i].val == 1) {
        int ret = max(st[s][i], st[s][i + n - (1 << s)]);
        if (ret <= st[0][i]) return cout << i - 1 << ' ' << sum << endl, 0;
    }
    return 0;
}
```

---

