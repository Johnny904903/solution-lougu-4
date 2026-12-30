# AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 难度：提高+/省选−（difficulty=5）
- 标签：莫队, 排序, 分块
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc448_f

## 题目描述

在一个二维平面上有编号为 $1$ 至 $N$ 的 $N$ 个点。点 $i$ 位于坐标 $(X_i, Y_i)$ 。

你将从点 $1$ 出发，每个位置正好访问一次，然后返回点 $1$ 。

从点 $i$ 移动到点 $j$ 需要 $\vert X_i - X_j \vert + \vert Y_i - Y_j \vert$ 秒。

输出一条从点 $1$ 出发，在 $10^{10}$ 秒内到达所有位置并返回点 $1$ 的路径。保证在给定的数据范围下至少存在一条这样的路线。

## 输入格式

输入格式如下：

> $N$
> 
> $X_1$ $Y_1$  
> $X_2$ $Y_2$  
> $\vdots$  
> $X_N$ $Y_N$

## 输出格式

设 $p_i (1 \leq i \leq N)$ 为访问过的 $i$ 个位置，并按以下格式输出答案。

> $p_1$ $p_2$ $\dots$ $p_N$

如果满足以下所有条件，则认为您的答案是正确的。

- $(p_1, p_2, \dots, p_N)$ 是 $(1, 2, \dots, N)$ 的排列。
- $p_1 = 1$
- 设 $d(i, j)$ 为从位置 $i$ 移动到位置 $j$ 所需的秒数, $\displaystyle \sum_{i=1}^N d(p_i, p_{(i \bmod N) + 1} ) \leq 10^{10}$。

如果有多个正确答案，输出任意一个即可。

## 样例

### 样例输入 #1

```text
3
0 6
3 5
2 4
```

### 样例输出 #1

```text
1 3 2
```

### 样例输入 #2

```text
10
9706344 19786176
19341349 15565412
5711023 19068083
12521132 14054301
14767612 17088029
14961700 18526945
13801766 5740101
6581153 8643675
13176196 16586661
4086263 5172719
```

### 样例输出 #2

```text
1 5 2 6 4 7 9 8 3 10
```

## 提示

#### 数据范围

- $1 \leq N \leq 6 \times 10^4$；
- $0 \leq X_i \leq 2 \times 10^7$；
- $0 \leq Y_i \leq 2 \times 10^7$；
- 如果 $i \neq j$，那么 $(X_i, Y_i) \neq (X_j, Y_j)$；
- 所有输入值均为整数。

#### 样例解释 #1

$\displaystyle \sum_{i=1}^N d(p_i, p_{(i \bmod N) + 1}) = 4 + 2 + 4 = 10$ ，因此输出满足条件。

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：abc448f Authentic Traveling Salesman Problem 题解

- 作者：Rap_Poet（UID 923747）
- 发布时间：2026-03-09 15:43
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/jxehx6p6

题意非常清楚，此处不多赘述，下文设 $\operatorname{Mx}=2 \times 10^7$

首先如果仅按照 $x$ 或 $y$ 坐标，显然都是可以被极端数据卡掉的。

考虑把两种方式结合到一起，即先按 $x$ 坐标排序，再按 $y$ 坐标排序。

考虑将按 $x$ 坐标排序后的 $n$ 个点按顺序分成 $K$ 组，每组内再重新按 $y$ 坐标排序，满足每组大小为 $\left \lfloor \frac{n}{K} \right \rfloor$ 或 $\left \lfloor \frac{n}{K} \right \rfloor + 1$.

（为方便表述，下文假定每组大小为 $\frac{n}{K}$）。

然后对于每个编号为奇数的组从下往上走，编号为偶数的组从上往下走，最后把 $1$ 号点提出来放在开头即可。

考虑上界。最坏情况下每一组都是如下情况：设该组中最小的 $x=L$，最大的 $x=R$，从该组最右下角开始走，即开始时 $x=R,y=1$，每走一步 $x$ 坐标都为 $L$ 或 $R$ 且每次都要变，最后走到最左上角，即最后 $x=L,y=\operatorname{Mx}$.

此时该组内的时间为 $\operatorname{ans}=\operatorname{Mx}+(R-L) \times \frac{n}{K}$.

则 $K$ 组的 $\operatorname{ans}$ 总和 $=K \times \operatorname{Mx}+\operatorname{Mx} \times \frac{n}{K} =(K+\frac{n}{K}) \times \operatorname{Mx}$.

对于每一组，从前一组到该组的总时间至多为 $\operatorname{Mx}$. 

从 $1$ 号点走到第一组第一个点时间至多 $2 \times \operatorname{Mx}$.

则严格上界 $\operatorname{Ans}=(K+\frac{n}{K}+3) \times \operatorname{Mx}$，则 $K=\sqrt n$ 时 $\operatorname{Ans}$ 最小，笔者使用的 $K=250$，此时 $\operatorname{Ans}=9.26 \times 10^9 \le 10^{10}$，符合条件。

[代码实现简单](https://atcoder.jp/contests/abc448/submissions/73916187)

---

### 题解 2：题解：AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 作者：zykaris（UID 1409685）
- 发布时间：2026-03-10 20:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wnddxumo

莫队。

首先我们可以选择一个合适的块大小 $b = \sqrt{2 \times 10^7 \times 2 \times 10^7 / 60000} \approx \sqrt{6.67 \times 10^9} \approx 82000$，使得每个块内点数适中。

先按 $x$ 坐标所在块排序。在同一块内，根据块编号的奇偶性决定 $y$ 的排序方向，奇数块按 $y$ 升序排序，偶数块按照 $y$ 降序排序，可以保证相邻点在空间上也相邻，从而得到较短的路径。最后将排序后的序列旋转，使得起点为一号点。




```cpp
#include <bits/stdc++.h>
using namespace std;
int n, x[60005], y[60005], p[60005];
int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++) {cin >> x[i] >> y[i];p[i - 1] = i;}
    int b = 82000;
    sort(p, p + n, [&](int u, int v) {
        int f = x[u] / b, g = x[v] / b;
        if (f != g) return f < g;
        return (f & 1) ? y[u] < y[v] : y[u] > y[v];
    });
    int s = 0;
    for (int i = 0; i < n; i++) {
        if (p[i] == 1) {s = i;break;}
    }
    for (int i = 0; i < n; i++) {cout << p[(s + i) % n] << " ";}
    return 0;
}
```

---

### 题解 3：题解：AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 作者：Risen_Wind（UID 427045）
- 发布时间：2026-03-10 11:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/twqwfepb

莫队板子，要会这题先学莫队。

我们知道：在莫队里面有两个指针 $l,r$ 和四个操作 $l+1,l-1,r+1,r-1$，如果我们把这两个指针写成 $(l,r)$ 这样点坐标的形式，那么这四个操作正好对应了：向上平移一格、向下平移一格、向左平移一格、向右平移一格。而我们要让莫队的时间复杂度尽可能的低，就是要平移的次数尽可能的少，这正好和这道题的目的相符。

计算一下具体的次数：已知莫队的最优时间复杂度是 $O(n\sqrt{q})$，其中 $n$ 是元素个数，$q$ 是询问次数，在这里相对应的平移次数就是 $O(\max\{X_i,Y_i\}\sqrt{n})$，计算一下正好不超过 $10^{10}$ 次方，所以我们直接按照莫队最优解的排序方式就行。

接下来就是莫队的事了，没学过莫队的同学建议先学一遍莫队。

代码很简单，这里就不放代码了。

---

### 题解 4：我喜欢分块和莫队

- 作者：long__long（UID 1164409）
- 发布时间：2026-03-07 23:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f9m0fxh4

五场 ABC 终于上 1200 了。

这题其实就等价于给你 $n$ 个有序数对，让你找到一个排序使得数对中对应位置的数每次移动的距离之和的和不大于 $10^{10}$。

于是我们可以按照莫队的思路去排序，也就是将 $x$ 的值域分成若干块，不同块中按 $x$ 升序排序，同一块中奇数块按 $y$ 升序排序，偶数块按 $y$ 降序排序。设块长为 $B$，值域为 $V$，$x$ 的移动距离和最多为 $V+nB$，$y$ 的移动距离和最多为 $\frac{V^2}{B}$，于是 $B$ 取 $\frac{V}{\sqrt{n}}$ 时 $V+nB+\frac{V^2}{B}$ 有最小值 $V+2V\sqrt{n}$，最大约为 $9.818\times 10^9$，刚好可以通过。

---

### 题解 5：题解：AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 作者：lzdll（UID 925129）
- 发布时间：2026-03-11 22:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3cqj2ha3

## 前言

赛时想到做法，由于 $\dfrac{4\times 10^{14}}{len}+6\times 10^4\times len$ 中上面算成 $10^{28}$ 了，随便写了个块长没过，然后觉得思路没前途就放弃了，痛失前 $200$ 名。应该没有别人会犯这种错了。

## 做法

首先考虑按照 $x$ 排序，但是这样的话可能相邻两个点虽然 $x$ 很近但 $y$ 很远。

所以考虑先按照 $x$ 分块，块内按照 $y$ 排序。

分析一下复杂度，如果块长为 $len$，则共有 $\dfrac{2\times 10^7}{len}$ 个块。每个块内，考虑最劣情况，相邻两个点之间 $x$ 坐标需要跑一整个块长，一共要跑 $n$ 次，总计就是 $n\times len$。

考虑块间的距离，从一个块到另一个块最劣可能需要跑一整个 $y$ 轴，共 $\dfrac{2\times 10^7}{len}$ 个块，所以这里是 $\dfrac{4\times 10^{14}}{len}$。

两部分总和就是 $\dfrac{4\times 10^{14}}{len}+6\times 10^4\times len$，使用均值不等式即可求得最小值为 $\sqrt {24\times 10^{18}}<10^{10}$，然后取块长为 $\dfrac{2\times 10^7}{\sqrt n}$ 即可。

题目要求说从 $1$ 号点开始，这样走到最后一个块时需要回到第一个块，这一部分是 $2\times 10^7$。但这一部分在 $10^{10}$ 的尺度下微不足道，忽略即可。

排序时，编号为奇数的块按 $y$ 正序排；编号为偶数的块按 $y$ 逆序排，这样在前一个块中走到头后，可以在下一个块中再走回来。

---
赛后听同学说才反应过来，其实这个 $\vert X_i-X_j\vert+\vert Y_i-Y_j\vert$ 也可以理解成莫队中操作 $(X_i,Y_i)$ 要移到 $(X_j,Y_j)$ 的过程，所以以上内容同时证明了莫队复杂度。

## 代码

赛后改了个块长就过了，真绷不住了。

[赛后提交记录](https://atcoder.jp/contests/abc448/submissions/73947138)。

---

### 题解 6：题解：AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-03-14 07:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ssf01nmv

### 解题思路：蛇形分块排序

首先观察题目性质，我们需要访问平面上的一系列点。
想象一下打印机打印或者扫描文档的过程：扫完一行，直接顺势扫下一行，而不是每次都回到最左边重新开始。这种 **“首尾相接”** 的走法，在几何直观上通常是最优的。

参考下面的示意图：
![](https://cdn.luogu.com.cn/upload/image_hosting/xr3n7hle.png)

#### 具体构造策略
基于上述直觉，我们可以制定如下策略：

*   **第一步：对 $x$ 轴进行分块**
    我们将整个平面沿着 $x$ 轴切成若干个宽度为 $B$ 的竖条（块）。块的大小 $B$ 通常取 $\sqrt{n}$ 左右效果较好（类似莫队的块大小），这样能保证块内点数和块的数量比较平衡。

*   **第二步：块内排序（关键点）**
    对于落在同一个块内的点，我们不能简单地只按 $y$ 排序，而要引入 **奇偶性判断**：
    *   如果当前块的编号是 **奇数**：将块内的点按 $y$ 坐标 **从小到大** 排序。
    *   如果当前块的编号是 **偶数**：将块内的点按 $y$ 坐标 **从大到小** 排序。

#### 为什么更优？
这种奇偶交替的排序方式，完美实现了“蛇形”衔接：
-  当我们在奇数块从下往上走到顶端时，下一个偶数块的起点恰好也在上方（因为偶数块是从大往小排），我们可以直接横向移动过去，接着从上往下走。
-   反之亦然，偶数块走到底部，下一个奇数块的起点也在底部。

---

### 题解 7：题解：AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 作者：Rnfmabj（UID 93707）
- 发布时间：2026-03-12 13:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o5v36rai

【模板】莫队

如果把一个点 $(X,Y)$ 看成数轴上的一段区间 $[X,Y]$，我们十分惊讶地发现一个点到另一个点的距离，就是莫队算法中某个区间挪到另一个区间所需要的挪动指针次数。

直接套用莫队算法，将除了 $1$ 号点之外的所有点按照莫队的规则排序，具体是 $X$ 在同一块内的就按照 $Y$ 排序，不在同一块内的按照块编号排序。这样我们就可以尝试平衡操作次数了。

假设块长为 $B$ 且使用了奇偶优化，令 $L=2×10^7$，那么操作次数也就是距离上界预计为 $nB+\frac{L^2}{B}+L$，加上我们没有让 $1$ 号点参与排序，可以被额外卡出大概 $3L$ 的开销。稍微解下方程得到大约在 $B=8.16×10^4$ 时最优，算出来总距离上界约为 $9.86×10^9$，足够通过本题。 

Fun Fact：块长在 $B=10^5$ 时只有两个测试点没有通过，而在 $B=1.5×10^5$ 时居然直接通过了，非常神奇。

看来本题保留了玄学调块长的部分，这样你才知道你写的是莫队。

```cpp
using ll = long long;
using pll = pair<ll, ll>;
using vl = vector<ll>;
void solve(){
	ll n;
	cin>>n;
	vl p(n+1);
	vector<pll>a(n+1);
	rep(i,1,n){
		p[i]=i;
		cin>>a[i].fi>>a[i].se;
	}
	if(n==1){
		cout<<1<<endl;
		return ;
	}
	sort(p.begin()+2,p.end(),[&](ll X,ll Y){
		pll x=a[X],y=a[Y];
		ll belx=x.fi/81649,bely=y.fi/81649;
		if(belx!=bely)return belx<bely;
		if(belx&1)return x.se>y.se;
		return x.se<y.se;
	});
	rep(i,1,n)cout<<p[i]<<" ";
	return ;
}
```

---

### 题解 8：题解：AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 作者：f2021ljh（UID 375425）
- 发布时间：2026-03-11 12:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wdvp3pl2

#### [F - Authentic Traveling Salesman Problem](https://atcoder.jp/contests/abc448/tasks/abc448_f) 

diff: 1719

tag: 根号分治, 莫队, 复杂度分析

> 在网格平面上有 $N$ 个位置 $(X_i,Y_i)$（$1\le i\le N$），两点之间的距离以曼哈顿距离计算，即从位置 $i$ 到位置 $j$ 的距离为
> $$
> |X_i-X_j|+|Y_i-Y_j|.
> $$
> 从位置 $1$ 出发，经过所有点，最终返回位置 $1$，并且途中经过的距离不超过 $10^{10}$。输出一个合法的访问序列。
>
> $1\le N\le6\cdot10^4$，$0\le X_i,Y_i\le2\cdot10^7$。

注意题中给的限制比较怪异，只要「距离不超过 $10^{10}$」即可，可以考虑比较乱搞的做法。

自然地，考虑让 $X$ 的距离尽量小，因此按 $X$ 排序。但是这样 $Y$ 可能会上下横跳，距离最大可能是 $N\cdot Y$ 级别的，怎么办？

注意到，这一过程很像 **莫队** 算法中跳指针的过程：对所有询问 $(l,r)$，先按 $l$ 排序，然后 $r$ 左右横跳。

借鉴莫队中平衡复杂度的思想，将点按 $X$ 坐标分块，每一块内部再按 $Y$ 坐标排序。

下面用 $X,Y$ 表示 $X,Y$ 坐标的极差（或者说值域）。设块长为 $B$，块内有 $k_i$ 个点，则每个块内部移动的距离为 $k_i\cdot B+Y$，而块数为 $M=\lfloor X/B\rfloor$，并且采用奇偶优化，进而求和得到总的距离为
$$
\sum_{i=1}^M(k_i\cdot B+Y)=N\cdot B+\left\lfloor\frac XB\right\rfloor\cdot Y,
$$
近似地去掉取整符号，有
$$
N\cdot B+\left\lfloor\frac XB\right\rfloor\cdot Y\le N\cdot B+\left(\frac XB+1\right)\cdot Y,
$$
后者的最小值为
$$
N\cdot B+\frac{XY}B+Y\ge2\sqrt{NB\cdot\frac{XY}B}+Y=2\sqrt{NXY}+Y\approx9.82\cdot10^9,
$$
当且仅当 $NB=XY/B$，即 $B=\sqrt{XY/N}$ 时等号成立。加上从点 $1$ 开始、最后再回到点 $1$ 的额外距离，仍然不超过 $10^{10}$。

---

### 题解 9：题解：AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 作者：BLuemoon_（UID 701302）
- 发布时间：2026-03-10 20:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wgo4ogel

[link](https://www.luogu.com.cn/problem/AT_abc448_f)

## 题意

给定平面直角坐标系上的 $n$ 个点，定义两点的距离为其曼哈顿距离。求任意一条长度小于 $10^{10}$ 的从点 $1$ 开始的汉密尔顿回路。$n\le 6\times10^4,0\le x_i,y_i\le 2\times10^7$。

## 思路

Mission：请找出此题和（半个）莫队的不同。

将 $x$ 坐标分块，用块的序号作为第一关键字，$y$ 坐标作为第二关键字排序，可以使用奇偶优化。$B$ 取 $5\times10^4$ 时可过。

## 代码

```cpp
// BLuemoon_
#include <bits/stdc++.h>

using namespace std;
using LL = long long;
using DB = double;

const int kMaxN = 2e5 + 5, B = 5e4;
const LL kP = 1e9 + 7;

struct P {
  LL x, y, id;
  bool operator<(const P &o) const {
    int lb = (x - 1) / B + 1, rb = (o.x - 1) / B + 1;
    return lb != rb ? lb < rb : (lb & 1 ? y < o.y : y > o.y);
  }
} a[kMaxN];

LL T = 1, n, ans;
string s;

void pr(bool pr) { cout << (pr ? "Yes": "No") << '\n'; }

int main() {
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  for (; T; T--, ans = 0) {
    cin >> n;
    for (int i = 1; i <= n; i++) {
      cin >> a[i].x >> a[i].y, a[i].id = i;
    }
    sort(a + 2, a + n + 1);
    for (int i = 1; i <= n; i++) {
      cout << a[i].id << " \n"[i == n];
    }
  }
  return 0;
}
```

---

### 题解 10：题解：AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-03-10 20:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n9mvw2bn

# 题意
有 $n$ 个点，两点距离为曼哈顿距离，求一条从 $1$ 号点开始，经过所有点恰好一次并回到 $1$ 号点的路径，总长度不超过 $10^{10}$。

# 做法
根据曼哈顿距离的定义，问题转化为从 $1$ 号点上下左右移动不超过 $10^{10}$ 格回到 $1$ 号点，且经过所有点。

乍一看没什么头绪，但仔细想想，一个点 $(x,y)$ 一步能到达的点有 $(x+1,y)$、$(x-1,y)$、$(x,y+1)$、$(x,y-1)$。如果 $x$ 和 $y$ 是一个区间的左右端点，这个操作等同于[莫队](https://oi-wiki.org/misc/mo-algo/)中的一步操作。

因此直接按莫队的方法排序即可，因为有一定常数，需要[奇偶排序](https://oi-wiki.org/misc/mo-algo/#%E6%99%AE%E9%80%9A%E8%8E%AB%E9%98%9F%E7%9A%84%E4%BC%98%E5%8C%96)，详见代码。


:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define pr pair<int,int>
#define fi first
#define se second
#define endl '\n'
using namespace std;
const int N=60005;
int n,B;
pair<pr,int> p[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>p[i].fi.fi>>p[i].fi.se,p[i].se=i;
	int B=max(1ll,(int)(20000000/sqrt(n))); // 块长，对应莫队中n=20000000，m=n，故块长为20000000/sqrt(n)
	sort(p+1,p+n+1,[&](pair<pr,int> x,pair<pr,int> y){ // 排序
		if((x.fi.fi-1)/B!=(y.fi.fi-1)/B)return (x.fi.fi-1)/B<(y.fi.fi-1)/B; // 左端点不同块，按块编号排
		if((x.fi.fi-1)/B&1)return x.fi.se<y.fi.se; // 否则根据块编号奇偶性决定升序还是降序排序
		return x.fi.se>y.fi.se;
	});
	int t=0;
	for(int i=1;i<=n;i++)if(p[i].se==1)t=i; // 因为要求起点为 1 还要把得到的序列循环移位成起点为 1
	rotate(p+1,p+t,p+n+1);
	for(int i=1;i<=n;i++)cout<<p[i].se<<' '; // 输出
	return 0;
}
:::

---

### 题解 11：题解：AT_abc448_f [ABC448F] Authentic Traveling Salesman Problem

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-03-10 14:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/er81rjsw

好有意思的题目。

## 思路
把星星看成询问，把 $(x_i,y_i)$ 变成 $(l_i,r_i)$。每次移动距离就为 $\left|l_{p_i}-r_{p_{i+1}}\right|+\left|l_{p_i}-r_{p_{i+1}}\right|$……这不就是莫队吗？那 $10^{10}$ 的限制就是时间限制了。

那么我们先把每个询问排序。为了使询问 $1$ 先开始，先把在询问 $1$ 右边的输出，再把询问 $1$ 左边的输出了就可以了，容易证明这样是优的。

时间复杂度 $O(n \log n)$。
## 代码
```cpp
const int N=6e4+8;
int n,B,mx;
struct query
{
	int l,r,id;
	
}mo[N];
bool cmp(query x,query y)
{
	if(x.l/B!=y.l/B) return x.l<y.l;
	if(x.l/B%2==0) return x.r<y.r;
	return x.r>y.r;
}
signed main()
{
	n=read();
	for(int i=1;i<=n;i++) mo[i].l=read(),mo[i].r=read(),mo[i].id=i,mx=max(mx,max(mo[i].l,mo[i].r));
	B=2e7/sqrt(n);
	sort(mo+1,mo+n+1,cmp);
	int s;
	for(int i=1;i<=n;i++) 
		if(mo[i].id==1) s=i;
	for(int i=s;i<=n;i++) cout<<mo[i].id<<" ";
	for(int i=s-1;i>=1;i--) cout<<mo[i].id<<" ";
	return 0;
}
```

---

