# AT_kupc2021_c Gacha

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_kupc2021_c

## 题目描述

一条直线上有 $N$ 个游戏机（Gacha）和 $N$ 枚硬币，第 $i$ 个游戏机的坐标是 $A_i$，第 $j$ 枚硬币的坐标是 $B_j$，这些坐标均为正整数。你现在在坐标 $0$ 点，你可以在直线上自由移动。

- 向着硬币的方向走，经过时自动捡起硬币。
- 向着游戏机的方向走，游玩游戏机时消费一枚硬币。

你希望把 $N$ 个游戏机都游玩一遍。请求出游玩所有的游戏机所需要移动的最小距离。

## 输入格式

根据以下的格式从标准输入进行输入。

> $N$  
> $A_1 A_2 \dots A_N$  
> $B_1 B_2 \dots B_N$

## 输出格式

输出一行，为游玩所有游戏机所需要移动的最短距离。

## 样例

### 样例输入 #1

```text
4
1 6 7 12
3 5 10 11
```

### 样例输出 #1

```text
21
```

### 样例输入 #2

```text
2
1 2
1 1000000000
```

### 样例输出 #2

```text
1999999998
```

## 提示

-   $1 \leq N \leq 10^5$
-   $1 \leq A_i \leq 10^9$
-   $A_i \lt A_{i+1}$ $(1 \leq i \leq N-1)$
-   $1 \leq B_j \leq 10^9$
-   $B_j \lt B_{j+1}$ $(1 \leq j \leq N-1)$

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：The solution of「AT_kupc2021_c Gacha」

- 作者：wendywan（UID 1357680）
- 发布时间：2026-09-21 08:42
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/gd5m133s

## $\textup{AT kupc2021c Gacha}$

[$\textup{Link}$](https://www.luogu.com.cn/problem/AT_kupc2021_c) | [更好体验](https://www.cnblogs.com/Fall-wendywan/p/23057965) | $\textup{Tag: }$贪心，dp。

---

## $\textup{Solution}$

$\textup{Step1}$：游戏机和硬币的对应应该如何分配？

> 由于给定位置升序，考虑一个贪心，如果 $a_i$ 对应的不是 $b_i$ 而是 $b_{i + 1}$，感性理解交叉着选的一定不如直接对应优秀。
>
> 故 $a_i$ 的硬币一定是从 $b_i$ 取来的。

$\textup{Step2}$：哪些位置的硬币和游戏机对是不用考虑的？

> 因为从 $0$ 出发，于是我们钦定终点在最后一个游戏机（硬币）位置。
>
> 如果硬币在它所属游戏机的前面，那我们先遇到它再游玩是不需要额外计算代价的。
>
> 于是问题就变成了如果硬币在游戏机后面，应该在一个什么策略下迂回游玩。

$\textup{Step3}$：这很 dp。

> 设 $dp_i$ 表示到第 $i$ 个游戏机游玩完的最小代价。
>
> 考虑一个暴力转移：
>
> $$
> dp_i = \min_{j = 1}^{j < i} dp_j + 2 b_i - 2 a_{j + 1}
> $$
>
> 注：此处枚举的 $j$ 是上一个已经游玩完毕的 $j$。

$\textup{Step4}$：优化。

> 上面式子中 $2 b_i$ 是常数，于是对于每一个 $j$ 我们单独记录前缀 $dp_j + 2b_j$ 的最小值，就可以优化到 $O(1)$。
>
> 然而最后的答案并不是 $dp_N$，因为我们这样 dp 做出来的其实是需要回到后面那个硬币点的代价。
>
> 但是最后一次并不需要回到硬币点，于是要单独对于每一个点作停下位置统计答案便做完啦，复杂度 $O(N)$。

---

## $\textup{Code}$

[$\textup{Submission.}$](https://atcoder.jp/contests/kupc2021/submissions/79412188)

```cpp
int N, cnt;
int a[MAXN], b[MAXN], dp[MAXN];
void slove(){
    cin >> N;
    for( int i = 1; i <= N; i ++ ) cin >> a[i];
    for( int i = 1; i <= N; i ++ ){
        cin >> b[i]; b[i] = max( a[i], b[i] );//只用计算要迂回的
    }
    int minn = - 2 * a[1];//前缀最小值
    for( int i = 1; i <= N; i ++ ){
        dp[i] = minn + b[i] * 2;
        minn = min( minn, dp[i] - 2 * a[i + 1] );
    }
    int ans = dp[N];
    for( int i = 0; i < N; i ++ )//对于每个点统计答案
        ans = min( ans, dp[i] + b[N] - a[i + 1] );
    cout << ans + b[N] << endl;//不输出换行判定会 WA
}
```


---

## $\textup{Last}$

审核管理员辛苦了，如果您有所疑惑或我有所错漏，请您在评论区指出或[找我](https://www.luogu.com.cn/chat?uid=1357680)，我会一定解答并且修改本题解。

如果您觉得本文写的还不错，那可以留个赞吗？

谢谢你看到这里~

---

### 题解 2：题解：AT_kupc2021_c Gacha

- 作者：yzyUUU（UID 785636）
- 发布时间：2026-09-20 17:26
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/kvtt89es

# AT_kupc2021_c Gacha

更新：2026.10.4

更改了多处笔误，感谢管理员重新审核和 @[EnjoySilence](luogu://user/1035893) 的勘误。

---

[原题链接](https://atcoder.jp/contests/kupc2021/tasks/kupc2021_c)


## 思路

首先，如果 $b_i\le a_i$，则在到达 $a_i$ 之前，肯定经捡到了硬币，则此时可以看做 $b_i=a_i$，否则需要走到 $b_i$ 再回来，需要多走一段路。

所以令 $c_i=\max(a_i,b_i)$，代表真实的有效的硬币位置。

设 $d_i$ 代表玩完前 $i$ 个游戏机，并且处于 $a_i$ 位置的最短距离。

那么，对于一个 $j(0\le j\lt i)$，$d_i$ 从 $d_j$ 转移，会有以下几个部分：

- 从 $a_j$ 走到 $c_i$，长度为 $c_i-a_j$。
- 从 $c_i$ 走到 $a_{j+1}$，长度为 $c_i-a_{j+1}$。
- 从 $a_{j+1}$ 走到 $a_i$，长度为 $a_i-a_{j+1}$。

加起来，有以下转移方程：
$$
d_i=\min\limits_{0\le j\lt i}\{d_j+2c_i+a_i-a_j-2a_{j+1}\}
$$
此时答案需要枚举终点，因为最后一次玩完并不需要回到 $a_n$，只需要停留在原地即可，所以：
$$
\begin{aligned}
ans&=\min\limits_{0\le i\lt n}\{d_i+(c_n-a_i)+(c_n-a_{i+1})\}\\&=\min\limits_{0\le i\lt n}\{d_i+2c_n-a_i-a_{i+1}\}
\end{aligned}
$$

直接转移总的时间复杂度是 $\mathcal{O}(n^2)$ 的。

把式子里和 $i$ 有关的都移到外面，就可以用前缀最小值维护。

$$
d_i=s_{i-1}+2c_i+a_i \\
s_i=\min(s_{i-1},d_i-a_i-2a_{i+1})
$$

## AC Code

::::success[code]
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int N=1e5+5;

int n;
int a[N],b[N],c[N];
int ans=1e18,dp[N];
int s[N];
void init() {

}
void solve() {
	init();
	cin>>n;
	for(int i=1; i<=n; i++) {
		cin>>a[i];
	}
	for(int i=1; i<=n; i++) {
		cin>>b[i];
		c[i]=max(a[i],b[i]);
	}
	s[0]=-2*a[1];
	for(int i=1; i<=n; i++) {
		int t=1e18;
		dp[i]=c[i]*2+a[i];
		dp[i]+=s[i-1];
		s[i]=dp[i]-a[i]-2*a[i+1];
		s[i]=min(s[i],s[i-1]);
	}
	for(int i=0;i<n;i++){
		ans=min(ans,dp[i]+2*c[n]-a[i]-a[i+1]);
	}
	cout<<ans<<"\n";

}

signed main() {
	int T=1;
	while(T--) {
		solve();
	}
}
```
::::

---

### 题解 3：题解：AT_kupc2021_c Gacha

- 作者：Hanatomizu（UID 815972）
- 发布时间：2024-08-19 22:44
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/f3mvaqeh

[题目传送门](https://atcoder.jp/contests/kupc2021/tasks/kupc2021_c)

**思路**

首先根据题目可以知道：

1. 在最优解的情况下第 $i$ 个硬币在第 $i$ 个游戏机（题中的 Gacha）中使用。
   > 题中 $B_j < B_{j+1} (1 \leq j \leq N-1)$ 可以得到。

2. 整个移动过程可以视作为从 $0$ 开始向正方向移动，得到若干硬币后走回去玩没有玩的游戏机。

得出了以上结论，dp 的思路就清晰了。

设 $dp_i$ 为玩了前 $i$ 个游戏机时 $B_i$ 的最小值，$m$ 为玩了前 $i$ 个游戏机的迂回成本最小值。得到状态转移方程：
$$m \gets \min(m, dp_{i-1} - A_i \times 2)$$
$$dp_i \gets \min(m, dp_{i-1} + B_i \times 2) + B_i \times 2$$

值得注意的是，对于 $A_i > B_i$ 的情况（即硬币在游戏机前面），可以直接忽略该硬币，把硬币的位置设置为游戏机的位置（即 $A_i \to B_i$）。因为在去往游戏机的路上一定会捡到该硬币。

得到答案为：
$$
ans = \min(dp_n) + \min_{0 \leq i < n}(dp_i + B_n - A_{i+1}) + A_n
$$


---

**代码与分析**

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll=long long;

const unsigned long MAXN = 1e5 + 5;
const ll inf = 1e18;

int n;
// 不开 long long 见祖宗
ll dp[MAXN];
ll ans = inf;

// 这里其实也可以用 int, 但是 max() 和 min() 要求前后类型相同，可能会出现奇奇怪怪的报错
pair<ll, ll> p[MAXN];

int main(){
    ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
    cin >> n;

    for (int i = 1; i <= n; ++i)
        cin >> p[i].first;
    for (int i = 1; i <= n; ++i) {
        cin >> p[i].second;
        if(p[i].first > p[i].second)
            p[i].second = p[i].first;
    }

    // 由于直接把 p[i].first 的值赋给 p[i].second 可能会出现错误
    // 所以使用 sort 排序
    // 但是本题的数据没有这么坑，不 sort 也可以过
    // sort(p+1, p+n+1, [](const pair<ll, ll> &x, const pair<ll, ll> &y){return x.second < y.second;});

    // dp
    ll m = -(p[1].first<<1);
    for (int i = 1; i <= n; ++i) {
        dp[i] = m + (p[i].second << 1);
        m = min(m, dp[i] - (p[i+1].first << 1));
    }
  
    ans = dp[n];
    for (int i = 0; i < n; ++i) {
        ans = min(ans, dp[i] + p[n].second - p[i+1].first);
    }

    ans += p[n].second;

    // AtCoder 经典 endl
    cout << ans << endl;

    return 0;
}
```

---

### 题解 4：浦和花子

- 作者：Harekaze（UID 581199）
- 发布时间：2026-10-28 08:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j9f3wu3n

首先需要发现的是第 $i$ 个游戏机会使用第 $i$ 枚硬币，因为无论那种情况讨论一下发现是不劣的。

设 $f_i$ 表示完成前 $i$ 个游戏机的最小额外行走距离。

显然只有 $a_i<b_i$ 的 $i$ 会对 $f$ 造成影响，因此可以去掉 $a_i\ge b_i$ 的点，或是将 $b_i$ 对 $a_i$ 取 $\max$。

然后我们可以从 $f_j$ 转移过来，即于 $[j+1,i]$ 做一个两次折返，可以是 $f_i=\min_{0\leq j<i}\{f_j+2\times (b_i-a_{j+1})\}$。

但是最后一次行进只需要进行一次折返，所以还需做一次 $f_n=\min_{0\leq i<n}\{f_i+b_n-a_{i+1}\}$ 的转移取 $\min$。

最后答案是 $f_n+b_n$，容易做到 $O(n)$。

---

### 题解 5：题解：AT_kupc2021_c Gacha

- 作者：stripe_python（UID 928879）
- 发布时间：2026-09-20 14:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s2zh8j0e

由于本人一开始读错题了，所以文章中的 $a,b$ 是反的。

设 $f_i$ 为遍历前 $i$ 个游戏机，当前位于 $b_i$ 处的最小代价。转移枚举上一个游戏机 $j$，则 $j \to i$ 的策略为：

- 从 $b_j$ 走到 $a_i$，收集沿途硬币，代价 $|a_i-b_j|$。
- 从 $a_i$ 走到 $b_{j+1}$，代价 $|a_i-b_{j+1}|$。
- 从 $b_{j+1}$ 走到 $b_i$，激活沿途游戏机，代价 $b_i-b_{j+1}$。

得到转移方程

$$
f_i=\min_{0 \le j < i} (f_j+|a_i-b_j|+|a_i-b_{j+1}|+b_i-b_{j+1})
$$

求答案时的策略和上述转移不同，需要单独讨论，方法同理。

按绝对值的取值分讨，不难发现只有如下三种情况：

- $b_{j+1} \le a_i$，此时转移为 $f_i \gets 2a_i+b_i+f_j-b_j-2b_{j+1}$。
- $b_j \le a_i \le b_{j+1}$，此时转移为 $f_i \gets b_i+f_j-b_j$。
- $a_i \le b_j$，此时转移为 $f_i \gets b_i-2a_i+f_j+b_j$。

由于 $b$ 数组有序，这三种情况的分界点可以二分出来。用两棵线段树维护 $f_j-b_j-2b_{j+1}$ 和 $f_j+b_j$，支持单点修改区间 $\min$ 即可。复杂度 $O(n \log n)$。

```cpp line-numbers
const int N = 1e5 + 5;
const i64 inf = 1e18;
int n; i64 a[N], b[N], f[N];

struct segtree {
    #define ls (rt << 1)
    #define rs (rt << 1 | 1)
    i64 val[4*N];
    void pushup(int rt) {val[rt] = min(val[ls], val[rs]);}
    void build(int l = 0, int r = n, int rt = 1) {
        if (l == r) return val[rt] = (l == 0 ? 0 : inf), void();
        int mid = (l + r) >> 1;
        build(l, mid, ls), build(mid + 1, r, rs), pushup(rt);
    }
    void update(int x, i64 c, int l = 0, int r = n, int rt = 1) {
        if (l == r) return val[rt] = c, void();
        int mid = (l + r) >> 1;
        if (x <= mid) update(x, c, l, mid, ls);
        else update(x, c, mid + 1, r, rs);
        pushup(rt); 
    }
    i64 ask(int tl, int tr, int l = 0, int r = n, int rt = 1) {
        if (tl <= l && r <= tr) return val[rt];
        int mid = (l + r) >> 1;
        if (tl <= mid && mid < tr) return min(ask(tl, tr, l, mid, ls), ask(tl, tr, mid + 1, r, rs));
        return tl <= mid ? ask(tl, tr, l, mid, ls) : ask(tl, tr, mid + 1, r, rs);
    }
} T1, T2;

void _main() {
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> b[i];
    for (int i = 1; i <= n; i++) cin >> a[i];
    fill(f + 1, f + n + 1, inf); T1.build(), T2.build();
    T1.update(0, -2*b[1]);
    for (int i = 1; i <= n; i++) {
        int p = lower_bound(b, b + n + 1, a[i]) - b - 1;
        int q = lower_bound(b, b + n + 1, a[i]) - b;
        i64 v1 = p >= 1 ? 2*a[i]+b[i] + T1.ask(0, p-1) : inf;
        i64 v2 = p >= 0 ? b[i] + f[p]-b[p] : inf;
        i64 v3 = q <= n ? b[i]-2*a[i] + T2.ask(q, n) : inf;
        f[i] = min({v1, v2, v3});
        T1.update(i, f[i] - b[i] - 2*b[i+1]);
        T2.update(i, f[i] + b[i]);
    }
    i64 res = f[n];
    for (int j = 0; j < n; j++) {
        i64 v = f[j] + abs(b[j] - a[n]);
        v += abs(a[n] - b[n]);
        chkmin(res, v + b[n] - b[j+1]);
    }
    cout << res << '\n';
}
```

---

