# AT_pakencamp_2025_day2_e Grand Paken

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2025_day2_e

## 题目描述

在パケン王国的一个角落，有一座名为グランド・パケン的建筑。该建筑为一个高 $H$ 行、宽 $W$ 列的矩形，并被划分为 $1 \times 1$ 的正方形区块。从上到下第 $a$ 行、从左到右第 $b$ 列的区块记作 $(a,b)$。グランド・パケン内共有 $N$ 个出口，第 $i$ 个出口位于区块 $(A_{i}, B_{i})$。

---

有一天，グランド・パケン发生了火灾。火灾共有 $M$ 个起点，第 $i$ 个起火点位于 $(C_i, D_i)$。所有火灾在时刻 $0$ 同时发生。火灾每经过 $1$ 单位时间，会蔓延到上下左右相邻的区块。对于区块 $(x, y)$，如果它到任意一个起火点的曼哈顿距离不超过 $t$，那么在时刻 $t$，它正处于燃烧状态。需要注意的是，区块一旦开始燃烧，将会持续燃烧。

---

作为被派遣的救援队员，你需要回答关于被困人员的 $Q$ 个询问。对于第 $i$ 个询问，有如下情况：

- 在时刻 $0$，有人在区块 $(X_{i}, Y_{i})$。
- 每经过 $1$ 单位时间，人员可以移动到上、下、左、右相邻的区块。
- 人员只有在当前区块还未开始燃烧的所有时刻，才能进行行动。

也就是说，人员要在时刻 $t$ 到达某个区块，该区块的燃烧开始时刻必须严格大于 $t$。在这个条件下，判断该人员能否到达任意一个有出口的区块。如果可以到达，输出 `Yes`，否则输出 `No`。

## 输入格式

输入通过标准输入给出，格式如下：

> $ H $   $ W $   $ N $   $ A_1 $   $ B_1 $   $ \vdots $   $ A_N $   $ B_N $   $ M $   $ C_1 $   $ D_1 $   $ \vdots $   $ C_M $   $ D_M $   $ Q $   $ X_1 $   $ Y_1 $   $ \vdots $   $ X_Q $   $ Y_Q $

## 输出格式

输出 $Q$ 行。第 $i$ 行输出第 $i$ 个询问的答案。

## 样例

### 样例输入 #1

```text
5 5
1
2 5
2
1 2
5 5
3
4 3
3 3
1 5
```

### 样例输出 #1

```text
No
No
Yes
```

## 提示

### 子任务

1.（$10$ 分）$H \times W \leq 300$
2.（$20$ 分）$H, W \leq 300$
3.（$30$ 分）$H, W \leq 2000$
4.（$40$ 分）无额外限制

### 样例解释 1

对于第 $1$、$2$ 个询问，无论采取何种移动方式，均无法满足条件到达出口。

对于第 $3$ 个询问，人员在时刻 $0$ 位于 $(1, 5)$。若在时刻 $1$ 移动到 $(2, 5)$，则可满足条件到达出口区块。$(2, 5)$ 从时刻 $3$ 开始燃烧。

# 数据范围

- $1 \le H, W \le 2 \times 10^5$
- $1 \le N, M, Q \le 2 \times 10^5$
- $1 \le A_i \le H$
- $1 \le B_i \le W$
- $1 \le C_i \le H$
- $1 \le D_i \le W$
- $1 \le X_i \le H$
- $1 \le Y_i \le W$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_pakencamp_2025_day2_e Grand Paken

- 作者：stripe_python（UID 928879）
- 发布时间：2026-08-14 17:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wp923ov4

[不会做这种题，是不是可以考虑退役了。](https://www.luogu.com.cn/article/xvecls4f)

> 现有一个 $H \times W$ 的网格，有 $n$ 个出口 $(a_i,b_i)$ 和 $m$ 个火源 $(c_i,d_i)$。所有火源在时刻 $0$ 开始燃烧，每单位时间烧毁所有四相邻的格子。
>
> 给出 $q$ 次询问 $(x_i,y_i)$，你在时刻 $0$ 从 $(x_i,y_i)$ 出发，判断能否到达任一出口，且不经过被烧毁的位置。
>
> $H,W,n,m,q \le 2 \times 10^5$，2 秒，1024 MB。

设 $f(x,y)$ 为格子 $(x,y)$ 被烧毁的时间，可得
$$
f(x,y)=\min_{i=1}^m (|x-c_i|+|y-d_i|)
$$
考虑 DP 类似物，记 $g_{x,y,t}$ 为 $t$ 时刻从 $(x,y)$ 出发能否到达出口，枚举 $(x,y)$ 的相邻点 $(x',y')$ 转移 $g_{x',y',t+1} \to g_{x,y,t}$。对出口 $(x,y)$ 的 DP 值初始为 $g_{x,y,f(x,y)-1}=1$。询问检查 $g_{x,y,0}$ 即可。

注意到 DP 值的可行性关于 $t$ 单调，考虑将 $t$ 作为 DP 表示的信息。设 $g_{x,y}$ 为 $(x,y)$ 能到达出口的最晚出发时刻，枚举 $(x',y')$ 转移 $g_{x',y'}-1 \to g_{x,y}$，出口 $(x,y)$ 的 DP 初值 $g_{x,y}=f(x,y)-1$，其余位置 $g_{x,y}=-\infty$。询问判定 $g_{x,y }\ge 0$ 是否成立。

考察起点出发的路径 $(x_1,y_1) \to (x_2,y_2)$，其中 $(x_2,y_2)$ 是终点，则 $g_{x_1,y_1} \ge 0$ 是 $(x_1, y_1) \to (x_2,y_2)$ 可达的充要条件。模拟 $g_{x_2,y_2}$ 对 $g_{x_1,y_1}$ 的转移容易得到 $g_{x_1,y_1}=f(x_2,y_2)-1-(x_1-x_2|+|y_1-y_2|)$，从而可达条件为
$$
|x_1-x_2|+|y_1-y_2| \le f(x_2,y_2)-1
$$
因为曼哈顿距离满足三角不等式，因此火到达路径上任意一点的时间一定不晚于人到达终点的时间。

对所有起点求出 $f(a_i,b_i)-1=r_i$，询问 $(x,y)$ 就转化为判定
$$
\exists i \in [1,n], |x-a_i|+|y-b_i| \le r_i
$$
是否成立。对 $(x,y)$ 与 $(a_i,b_i)$ 的位置关系进行讨论，可以得到下列四种情形：

- $x \ge a_i \land y \ge b_i$ 时 $x+y\le a_i+b_i+r_i$。
- $x \ge a_i \land y<b_i$ 时 $x-y \le a_i-b_i+r_i$。
- $x < a_i \land y \ge b_i$ 时 $-x+y \le -a_i+b_i+r_i$。
- $x < a_i \land y<b_i$ 时 $-x-y \le -a_i-b_i+r_i$。

这是四个 2-side 矩形数点，扫描线即可。求解 $r_i$ 的过程同理，分讨位置关系后拆成四个 2-side 矩形询问即可。

需要做 $8$ 次扫描线，使用树状数组维护单点修改和前缀最值，视 $H,W,n,m,q$ 同阶则复杂度 $O(n \log n)$。

```cpp line-numbers
const int N = 2e5 + 5, inf = 1e9;
int h, w, n, m, q, r[N], a[N], b[N], c[N], d[N];

using point = tuple<int, int, int>;  // (x, y, v)
using query = tuple<int, int, int>;  // (x, y, id)
vector<point> P[N];
vector<query> Q[N];

struct BIT {
    int tr[N];
    void clear() {fill(tr + 1, tr + w + 1, inf);}
    void add(int x, int c) {
        for (; x <= w; x += lowbit(x)) chkmin(tr[x], c);
    }
    int ask(int x) {
        int res = inf;
        for (; x >= 1; x -= lowbit(x)) chkmin(res, tr[x]);
        return res;
    }
} B;

void prework() {
    fill(r + 1, r + n + 1, inf); 
    B.clear();
    for (int x = 1; x <= h; x++) P[x].clear(), Q[x].clear();
    for (int i = 1; i <= m; i++) P[c[i]].emplace_back(c[i], d[i], -c[i]-d[i]);
    for (int i = 1; i <= n; i++) Q[a[i]].emplace_back(a[i], b[i], i);
    for (int x = 1; x <= h; x++) {
        for (auto [_, y, v] : P[x]) B.add(y, v);
        for (auto [_, y, id] : Q[x]) chkmin(r[id], x + y + B.ask(y));
    }
    B.clear();
    for (int x = 1; x <= h; x++) P[x].clear();
    for (int i = 1; i <= m; i++) P[c[i]].emplace_back(c[i], d[i], c[i]-d[i]);
    for (int x = h; x >= 1; x--) {
        for (auto [_, y, v] : P[x]) B.add(y, v);
        for (auto [_, y, id] : Q[x]) chkmin(r[id], -x + y + B.ask(y));
    }
    B.clear();
    for (int x = 1; x <= h; x++) P[x].clear();
    for (int i = 1; i <= m; i++) P[c[i]].emplace_back(c[i], d[i], -c[i]+d[i]);
    for (int x = 1; x <= h; x++) {
        for (auto [_, y, v] : P[x]) B.add(w-y+1, v);
        for (auto [_, y, id] : Q[x]) chkmin(r[id], x - y + B.ask(w-y+1));
    }
    B.clear();
    for (int x = 1; x <= h; x++) P[x].clear();
    for (int i = 1; i <= m; i++) P[c[i]].emplace_back(c[i], d[i], c[i]+d[i]);
    for (int x = h; x >= 1; x--) {
        for (auto [_, y, v] : P[x]) B.add(w-y+1, v);
        for (auto [_, y, id] : Q[x]) chkmin(r[id], -x - y + B.ask(w-y+1));
    }
    for (int i = 1; i <= n; i++) r[i]--;
}

struct fenwick {
    int tr[N];
    void clear() {fill(tr + 1, tr + w + 1, -inf);}
    void add(int x, int c) {
        for (; x <= w; x += lowbit(x)) chkmax(tr[x], c);
    }
    int ask(int x) {
        int res = -inf;
        for (; x >= 1; x -= lowbit(x)) chkmax(res, tr[x]);
        return res;
    }
} T;
query qry[N];
int a1[N], a2[N], a3[N], a4[N];

void solve() {
    fill(a1 + 1, a1 + q + 1, -inf), fill(a2 + 1, a2 + q + 1, -inf);
    fill(a3 + 1, a3 + q + 1, -inf), fill(a4 + 1, a4 + q + 1, -inf);
    T.clear();
    for (int x = 1; x <= h; x++) P[x].clear(), Q[x].clear();
    for (int i = 1; i <= n; i++) P[a[i]].emplace_back(a[i], b[i], a[i]+b[i]+r[i]);
    for (int i = 1; i <= q; i++) Q[$0(qry[i])].emplace_back(qry[i]);
    for (int x = 1; x <= h; x++) {
        for (auto [_, y, v] : P[x]) T.add(y, v);
        for (auto [_, y, id] : Q[x]) chkmax(a1[id], T.ask(y));
    }
    T.clear();
    for (int x = 1; x <= h; x++) P[x].clear();
    for (int i = 1; i <= n; i++) P[a[i]].emplace_back(a[i], b[i], a[i]-b[i]+r[i]);
    for (int x = 1; x <= h; x++) {
        for (auto [_, y, v] : P[x]) T.add(w-y+1, v);
        for (auto [_, y, id] : Q[x]) chkmax(a2[id], T.ask(w-y+1));
    }
    T.clear();
    for (int x = 1; x <= h; x++) P[x].clear();
    for (int i = 1; i <= n; i++) P[a[i]].emplace_back(a[i], b[i], -a[i]+b[i]+r[i]);
    for (int x = h; x >= 1; x--) {
        for (auto [_, y, v] : P[x]) T.add(y, v);
        for (auto [_, y, id] : Q[x]) chkmax(a3[id], T.ask(y));
    }
    T.clear();
    for (int x = 1; x <= h; x++) P[x].clear();
    for (int i = 1; i <= n; i++) P[a[i]].emplace_back(a[i], b[i], -a[i]-b[i]+r[i]);
    for (int x = h; x >= 1; x--) {
        for (auto [_, y, v] : P[x]) T.add(w-y+1, v);
        for (auto [_, y, id] : Q[x]) chkmax(a4[id], T.ask(w-y+1));
    }
}

void _main() {
    cin >> h >> w >> n;
    for (int i = 1; i <= n; i++) cin >> a[i] >> b[i];
    cin >> m;
    for (int i = 1; i <= m; i++) cin >> c[i] >> d[i];
    prework(), cin >> q;  
    for (int i = 1; i <= q; i++) 
        cin >> $0(qry[i]) >> $1(qry[i]), $2(qry[i]) = i;
    solve();
    for (int i = 1; i <= q; i++) {
        auto [x, y, _] = qry[i];
        auto chk = [&]() -> bool {
            if (x + y <= a1[i]) return true;
            if (x - y <= a2[i]) return true;
            if (-x + y <= a3[i]) return true;
            if (-x - y <= a4[i]) return true;
            return false;
        };
        cout << (chk() ? "Yes\n" : "No\n");
    }
} 
```

---

### 题解 2：题解：AT_pakencamp_2025_day2_e Grand Paken

- 作者：ran_qwq（UID 743048）
- 发布时间：2026-08-14 14:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ei40smaf

一个起点能到达一个出口当且仅当所有火源离出口比该起点远。必要性：考虑终点，若有更近的火源就到不了终点。充分性：反证，假如人在中途被追上，则火可以沿着人的路径跑到终点，矛盾。因此得证。

考虑求所有出口最近火源的距离 $mn_i$。拆开绝对值，按火源在出口的右上角/右下角/左上角/左下角分成四类，每类是一个二维数点，求 $c_i\pm d_i$ 的最大/小值。

对一个出口，可行的起点距离它小于 $mn_i$，是一个斜 $45$ 度的正方形。旋转 $45$ 度，对每个出口的正方形 $+1$，询问时求这个起点的值是否为正，扫描线即可。

复杂度一个 log。[代码。](https://atcoder.jp/contests/pakencamp-2025-day2/submissions/78352294)

---

