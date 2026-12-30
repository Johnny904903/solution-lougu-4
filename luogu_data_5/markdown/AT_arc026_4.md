# AT_arc026_4 [ARC026D] 道を直すお仕事

- 难度：提高+/省选−（difficulty=5）
- 标签：分数规划
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc026_4

## 题目描述

在“ダイナミック王国”中有 $N$ 个村庄，编号从 $0$ 到 $N-1$。这些村庄原本通过 $M$ 条道路连成一个整体。“连成一个整体”指的是，从任意一个村庄出发，都可以通过若干条道路到达任意其他村庄。某天，一场大灾害摧毁了所有的道路，导致村庄之间无法互相通行。你受国王高桥君的委托，负责修复道路，使“ダイナミック王国”的 $N$ 个村庄重新连成一个整体。

你首先估算了修复每条道路所需的费用和时间。接下来，你需要计算在合理选择要修复的道路时，“能够收支平衡的最低时薪”的最小值。“能够收支平衡的最低时薪”指的是，当“修复道路所需的总时间”乘以“时薪”恰好等于“修复道路所需的总费用”时的“时薪”金额。

请注意，不一定需要修复所有的道路，也可以修复一些对连通村庄整体并非必要的道路。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $M$  
> $A_1$ $B_1$ $C_1$ $T_1$  
> $A_2$ $B_2$ $C_2$ $T_2$  
> $\vdots$  
> $A_M$ $B_M$ $C_M$ $T_M$

- 第 $1$ 行包含两个整数 $N\ (2 \leq N \leq 10^4)$ 和 $M\ (1 \leq M \leq 10^4)$，分别表示村庄的数量和道路的数量。
- 接下来的 $M$ 行，每行包含四个整数 $A_i\ (0 \leq A_i \leq N-1)$，$B_i\ (0 \leq B_i \leq N-1)$，$C_i\ (1 \leq C_i \leq 10^6)$，$T_i\ (1 \leq T_i \leq 10^6)$，表示有一条连接村庄 $A_i$ 和 $B_i$ 的道路，修复这条道路需要费用 $C_i$，需要时间 $T_i$。

此外，关于道路的信息，保证以下条件成立：

- 对所有 $i$，有 $A_i \neq B_i$。
- 对所有 $i \neq j$，有“$A_i \neq A_j$ 或 $B_i \neq B_j$”且“$A_i \neq B_j$ 或 $B_i \neq A_j$”。

## 输出格式

请输出“能够收支平衡的最低时薪”的最小值，输出一行。

只要输出的绝对误差不超过 $10^{-2}$ 即可。

输出末尾需换行。

## 样例

### 样例输入 #1

```text
3 2
0 1 5 3
1 2 5 2
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
3 3
0 1 1 1
1 2 3 1
2 0 2 1
```

### 样例输出 #2

```text
1.500
```

### 样例输入 #3

```text
4 4
0 1 1 1
1 2 1 1
2 0 1 1
0 3 5 3
```

### 样例输出 #3

```text
1.3333333
```

## 提示

## 部分分

本题设置了部分分。

- 若能正确解决所有 $M \leq 16$ 的测试用例，可获得 $20$ 分。

## 样例解释 1

在本例中，为了使所有村庄连通，必须修复所有道路。修复所有道路所需的总费用为 $10$，总时间为 $5$，因此能够收支平衡的最低时薪为 $2$。由于允许误差 $10^{-2}$，输出 $2.01$ 或 $1.99$ 等也可以。

## 样例解释 2

在本例中，修复第 $1$ 条和第 $3$ 条道路时，“能够收支平衡的最低时薪”为 $1.5$，且为最小值。

## 样例解释 3

在本例中，修复所有道路时，“能够收支平衡的最低时薪”为 $1.333\ldots$，且为最小值。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：arc026_4

- 作者：_Fatalis_（UID 414231）
- 发布时间：2022-11-13 21:02
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/qfqk6re5

根据题目的描述，一条边对 $costperhour'$ 的贡献的多少，可以用 $C/T$ 衡量吗？

---

也许，在一定程度上，是可以对比两条边的贡献。

于是，一开始我便想到一种做法，选择所有 $C_i \le T_i$ 的边，剩余的边再以 $C/T$ 比较跑最小生成树。

能保证正确性的一个显然的结论是：**$C_i \le T_i$ 的所有边总对于贡献为负。**（就是能够让 $costperhour'$ 尽可能小）

但是，这显然是**错**的。反例：对于一条边 $C_i=5, T_i=6$，
$$
\frac{1000}{2000}=0.5<\frac{1005}{2006}\approx0.50009
$$
为什么？有一条式子（不妨 $a/b\le c/d$，等号同时取）：
$$
a/b\le\frac{a+c}{b+d}\le c/d
$$
代入到 $costperhour'$ 的变化，同时设 $costperhour' = c/t$，条件是 $C_i/T_i \le 0$（同 $C_i \le T_i$）。

由于题目并未保证 $c/t \ge 1$，所以有可能有 $c/t < C_i / T_i \le 0$。

所以有：
$$
c/t \le \frac{c + C_i}{t + T_i} \le C_i / T_i
$$
观察到 $costperhour' < costperhour''$（结果变大了，贡献非负）。

所以并不是所有 $C_i \le T_i$ 的边都对贡献为负，还需要判断当前 $costperhour$ 与 $1$ 的大小关系等。

考虑到这不好维护，转换以下思路。

---

不能够通过 $c/t$ 来判断边之间的贡献情况。注意到 $n\le10^4$，可以容下 $n\log^2k$。

如何将判断贡献转换为整式的判断呢？

考虑二分最终 $costperhour$。

但是，我们如何判断一个 $costperhour$（简称为 $cph$） 是否能够被构造出来呢？

由于我们的目标是判断是否能构造 $cph' \le cph$。

$$
cph'= \frac{c'}{t'}
$$
（带 $'$ 表示总和）
$$
\frac{c'}{t'} \le cph
$$
$$
c' \le cph\cdot t'
$$
$$
c' - cph\cdot t'\le 0
$$
那么，处理为整式之后，只需要判断当前选择 $c' - cph \cdot t'$ 之和是否小于等于 $0$ 即可。

通过这个变换可以将判断目标变为正负代价的简单判断。

对于每一条边，我们让 **整合代价** $cph_i' = C_i - cph \cdot T_i$。

若 $cph_i'$ 为负，必然对最终的总代价是好的（目标是非正数嘛）。

那么就可以对边按 $cph_i'$ 排序，选完所有 $cph_i'$ 非正的，最终对正数跑最小生成树即可！

如果跑出的生成树结果与之前选择负数贡献边的贡献之和小于等于 $0$，那么必然可以构造！

注意！这里的判断只能判断对应 $cph$ 能否构造出更小的结果（即只能获得上下界信息），所以才只能二分。

时间复杂度：$O(n\log n \log k), k\to(10^{6})^2 \times 10^4$。（$eps\to10^{-4}$）

```cpp
// Copyright 2022 Lotuses
#include <cmath>
#include <cstdio>
#include <cstring>
#include <vector>
#include <algorithm>

#define maxn 114514
struct union_find_set { // 并查集模板
    #define min(x, y) (((x) < (y)) ? (x) : (y))
    int fa[maxn];
    void init(int n) {
        for (int i = 0; i <= min(maxn, n); i++) {
            fa[i] = i;
        }
    }
    int find(int x) {
        return fa[x] == x ? x : (fa[x] = find(fa[x]));
    }
    void uni(int x, int y) {
        fa[find(x)] = find(y);
    }
}ufs;

int n, m;
struct Edge {
    int from, to, cost, time, nxt;
};
std::vector<Edge> G[maxn];
std::vector<Edge> GG;
#define eps 1e-4
#define seps 1e-6

std::pair<double, int> ccph[maxn];

bool check(double cph) {
    for (int i = 0; i < m; i++) {
        ccph[i] = std::make_pair(GG[i].cost - cph * GG[i].time, i);
    }
    std::sort(ccph, ccph + m);
    ufs.init(n); int i = 0; double total = 0;
    for (i = 0; i < m && ccph[i].first <= seps; i++) {
        ufs.uni(GG[ccph[i].second].from, GG[ccph[i].second].to);
        total += ccph[i].first;
    }

    for (i; i < m; i++) {
        int fafrom = ufs.find(GG[ccph[i].second].from),
            fato   = ufs.find(GG[ccph[i].second].to);
        if (fafrom != fato) {
            total += ccph[i].first;
            ufs.uni(fafrom, fato);
        }
    }
    return total <= eps;
}

int main() {
    read(n, m);
    for (int i = 0; i < m; i++) {
        static int a, b, c, t;
        read(a, b, c, t);
        Edge e1 = {a, b, c, t, G[b].size()}, 
             e2 = {b, a, c, t, G[a].size()}; // 提前算好
        G[a].push_back(e1);
        G[b].push_back(e2);
        GG.push_back(e1);
    }

    double l = 0, r = 1e13;
    while (fabs(l - r) > eps) {
        double mid = (l + r) / 2;
        bool resu = check(mid);
        if (resu) {
            r = mid;
        } else {
            l = mid;
        }
    }
    printf("%.3lf", l);
    return 0;
}
```

---

说句闲话，AC 这道题的最好方法是：

```cpp
#include<cstdio>
int main(){puts("nan");}
```

By [/record/73889960](/record/73889960)

update: 改了下 $\LaTeX$，删去了一些无用的代码片段 + 翻译

---

### 题解 2：ARC026D

- 作者：CWzwz（UID 265204）
- 发布时间：2024-01-26 11:45
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/yswkr68t

[ARC026D](https://www.luogu.com.cn/problem/AT_arc026_4) 题解

[AtCoder](https://atcoder.jp/contests/arc026/tasks/arc026_4)

----------

前置知识：01 分数规划，没学的话建议自学后当板子做。

题意：任选选边集 $S$ 使图连通，最小化：

$$\frac{\sum_{i\in S}C_i}{\sum_{i\in S}T_i}$$

发现不好量化每条边的加入对答案的贡献。

（以下省略 $\sum$ 的范围，默认为 $i\in S$）

考虑二分最终答案 $x$，判断是否可以使得这个式子 $<x$。即，我们需要判断，是否可以使得：

$$\frac{\sum C_i}{\sum T_i}<x$$

等价于 

$$\sum C_i<x\sum T_i$$

$$x\sum T_i - \sum C_i >0$$

$$\sum xT_i-C_i>0$$

为了满足上面这个式子，我们需要使**选择的每条边**的新权值 $xT_i-C_i$ 尽量大，然后判断最大值是否大于 $0$ 即可。

对于权值为正的边，显然一定选；选完之后再用最大生成树的思想，把还没连通的地方用负边连起来即可。

这就是 01 分数规划的思想。将不可捉摸的贡献通过实数二分转化为可行性问题，来把每个选择的贡献量化并贪心。

eps 取 1e-3 就行。

[Submission](https://atcoder.jp/contests/arc026/submissions/49660635)

---

