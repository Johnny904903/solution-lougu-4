# AT_arc161_d [ARC161D] Everywhere is Sparser than Whole (Construction)

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 贪心, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc161_d

## 题目描述

我们将非空简单无向图的**密度**定义为 $ \displaystyle\frac{(边数)}{(顶点数)} $。

给定正整数 $ N,\ D $，请判断是否存在一个具有 $ N $ 个顶点、$ DN $ 条边的简单无向图 $ G $，满足以下条件。若存在，请构造出任意一个满足条件的图。

**条件：** 记 $ G $ 的顶点集合为 $ V $。对于 $ V $ 的任意非空**真**子集 $ X $，由 $ X $ 构成的 $ G $ 的诱导子图的密度严格小于 $ D$。

关于诱导子图的定义如下：

对图 $ G $ 的顶点子集 $ X $，由 $ X $ 构成的**诱导子图**是指“顶点集合为 $ X $，边集合为『属于 $ G $ 且连接 $ X $ 中两个顶点的所有边』的图”。注意，此条件中只考虑非空且不等于全集的顶点子集。

## 输入格式

输入从标准输入中给出，格式如下：

> $ N $ $ D $

## 输出格式

若存在满足条件的简单无向图，则输出 `Yes`，否则输出 `No`。若输出 `Yes`，接下来输出 $ DN $ 行，描述所构造的图，格式如下：

> $ A_1 $ $ B_1 $  
> $ A_2 $ $ B_2 $  
> $ \vdots $  
> $ A_{DN} $ $ B_{DN} $

- $ 1\ \leq\ A_i,\ B_i\ \leq\ N\ (1\ \leq\ i\ \leq\ DN) $
- $ A_i\ \neq\ B_i\ (1\ \leq\ i\ \leq\ DN) $
- $ \{A_i,\ B_i\}\ \neq\ \{A_j,\ B_j\}\ (1\ \leq\ i\ <\ j\ \leq\ DN) $
- 图的顶点编号为 $ 1 $ 到 $ N $。
- 第 $ i $ 行输出表示第 $ i $ 条边连接顶点 $ A_i $ 与 $ B_i $。
- 边的顺序（哪条边先输出）和每条边端点的顺序（先输出哪个顶点）没有限制。

## 样例

### 样例输入 #1

```text
3 1
```

### 样例输出 #1

```text
Yes
1 2
1 3
2 3
```

### 样例输入 #2

```text
4 2
```

### 样例输出 #2

```text
No
```

## 提示

### 限制条件

- $ N\ \geq\ 1 $；
- $ D\ \geq\ 1 $；
- $ DN\ \leq\ 5\ \times\ 10^4 $。

### 样例解释 1

输出的图的顶点集合为 $ \{1,\ 2,\ 3\} $，边集合为 $ \{(1,\ 2),\ (1,\ 3),\ (2,\ 3)\} $，满足简单图的定义。对非空真子集 $ X $ 有 $ 6 $ 种情况：
- 当 $ X = \{1\},\ \{2\},\ \{3\} $ 时，诱导子图的边集合为空，密度为 $ \displaystyle\frac{0}{1} = 0 $；
- 当 $ X = \{1,\ 2\},\ \{1,\ 3\},\ \{2,\ 3\} $ 时，诱导子图的边集合分别为 $ \{(1,\ 2)\},\ \{(1,\ 3)\},\ \{(2,\ 3)\} $，密度均为 $ \displaystyle\frac{1}{2} $。

所以所有诱导子图的密度都严格小于 $ D = 1 $，该图满足条件。

### 样例解释 2

不存在一个简单无向图同时满足 $ 4 $ 个顶点和 $ 8 $ 条边的要求。

翻译由 GPT-4o 提供。

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：[ARC161D] Everywhere is Sparser than Whole (Construction) 题解

- 作者：incra（UID 463956）
- 发布时间：2023-05-31 19:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hqov5z36

### [题目链接](https://www.luogu.com.cn/problem/AT_arc161_d)
### 前言
第一次做出 ARC 的 D 题欸。

updata 2023/6/6 17:40 修正一个明显的错误。

### 题解

首先，不难发现，若 $d\times n>\dfrac{n\times(n-1)}{2}$ 的话，一定无解。

接着，可以证明出，只要 $d\times n\le\dfrac{n\times(n-1)}{2}$，就一定有解。

**证明：**

设一个点 $x$ 的度为 $d_x$，令 $mind = \displaystyle\min_{1\le i\le n}\{d_x\}$。

则若要使有解，就必须满足 $\dfrac{n\times d - mind}{n - 1}<d$，即 $mind > d$，等价于删除任意一个点后的图密度必须小于原来的图，也就是说，构造出的方案中，必须满足每一个点的度大于 $d$。

不难想到一种可以构造一个每一个点的度相同的图，如何构造？其实，这里可以用迭代 $d$ 轮的想法，每一次迭代，把每一个点的度加上相同的一个数。这里，我想到了一种方法，假设在第 $k$ 次迭代，那么要连的 $n$ 对点分别为 $(i,(i + k - 1) \bmod n + 1)_{1\le i \le n}$，每次迭代，每一个点的度加上 $2$，最终每一个点的度为 $2\times d$，满足原始条件，故得证。
### 代码
```cpp
#include <iostream>
#include <cstring>
#include <vector>
#include <algorithm>
#include <map>
#include <set>
#define x first
#define y second
using namespace std;
typedef long long LL;
typedef pair <int,int> PII;
int n,d;
int main () {
	cin >> n >> d;
	if (d * n > (LL)n * (n - 1) / 2) {
		puts ("No");
		return 0;
	}
	puts ("Yes");
	for (int len = 1;len <= d;len++) {
		for (int i = 1;i <= n;i++) {
			int ni = (i + len - 1) % n + 1;
			cout << i << ' ' << ni << endl;
		}
	}
	return 0;
}
```

---

### 题解 2：题解：AT_arc161_d [ARC161D] Everywhere is Sparser than Whole (Construction)

- 作者：WA_WonderfulAnswer（UID 726044）
- 发布时间：2025-12-07 20:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/93o7pf7r

## 前言
[题目传送门](https://www.luogu.com.cn/problem/AT_arc161_d)



~~话说洛谷上还有多少题能写题解。~~
## 题意简述
给定正整数 $ N $ 和 $ D $，判断是否存在一个具有 $ N $ 个顶点、$ D \times N $ 条边的简单无向图 $ G $，满足：对于 $ G $ 的任意非空真子集 $ X $，由 $ X $ 构成的诱导子图的密度（边数与顶点数的比值）严格小于 $ D $。若存在，构造出任意一个满足条件的图。

## 题目分析

### 核心条件转化
题目包含两个核心约束，需同时满足：
1. 图的基本约束：简单无向图（无自环、无重边），顶点数为 $ N $，边数恰好为 $ D \times N $；~~因为没注意到这个卡了将近半个小时。~~
2. 密度约束：任意非空真子集 $ X $ 的诱导子图边数应为 $ e(X) < D \times |X| $，即密度 $ \dfrac{e(X)}{|X|} < D $。

### 存在性判定
首先考虑简单无向图的边数上限：$ N $ 个顶点的简单无向图最多有 $ \large C_{N}^{2} = \footnotesize  \dfrac{N(N-1)}{2} $ 条边。要满足边数 $ D \times N $ 的要求，必须有：
$$ D \times N \leq \dfrac{N(N-1)}{2} $$
约去 $ N $（$ N \geq 1 $）后（分数基本性质不用说了吧）化简得：
$$ D \leq \dfrac{N-1}{2} \implies 2D + 1 \leq N $$
这是图存在的**必要条件**。后续将证明该条件同时也是**充分条件**。

这句话的意思是，如果 $N\times D > \dfrac{N(N-1)}{2}$，就一定无解。
### 构造方法
当 $ 2D + 1 \leq N $ 时，采用**循环图**构造方案，具体规则如下：
- 顶点按 $ 1 \sim N $ 编号，呈环形排列；
- 每个顶点 $ i $ 连接其“后续”的 $ D $ 个顶点，即 $ i+1, i+2, \dots, i+D $（超出 $ N $ 时从 $1$ 循环计数）。

例如 $ N=3 $、$ D=1 $ 时，每点连接下一个顶点，形成三角形，边数 $ 3=1 \times 3 $，完全符合要求。

~~info 大法好~~
:::info[正确性证明]
1. 构造图满足边数与简单图要求
- 无自环：因 $ 2D + 1 \leq N $，故 $ i+d \leq i+D < N $（循环前），$ (i+d) \mod N \neq i $，无自环；
- 无重边：对任意边 $ (u, v) $，仅当 $ u $ 是 $ v $ 的前 $ D $ 个顶点或反之，但 $ N \geq 2D+1 $ 时，$ u $ 的前 $ D $ 个顶点与 $ v $ 的前 $ D $ 个顶点无重叠，故每条边仅被输出一次；
- 边数达标：每个顶点恰好连接 $ D $ 个顶点，总边数为 $ N \times D $，符合要求。
***
2. 构造图满足密度约束
对任意**非空**真子集 $ X \subseteq V $，设：
- $ k = |X| $（子集大小，$ 1 \leq k < N $）；
- $ e = e(X) $（诱导子图边数）；
- $ c = \text{cut}(X) $（$ X $ 与 $ V \setminus X $ 之间的割边数，$ c \geq 0 $）。

由于构造的图是 $ D $-正则图（每个顶点度数为 $ D $），$ X $ 中所有顶点的总度数之和为 $ kD $。而总度数之和又等于内部边贡献（每条边贡献 2）与割边贡献（每条边贡献 1）之和，即：
$$ 2e + c = kD $$
整理得：
$$ e = \dfrac{kD - c}{2} \text.$$
于是我们有了下面的推导：
$$\because c \geq 0\\ \therefore e \leq \cfrac{kD}{2}\\\text又\because k \geq 1\text,\ D \geq 1\\\therefore \cfrac{kD}{2} < kD\\\therefore\ e < kD$$

所以我们可以~~轻易地~~发现，诱导子图的密度 $ \dfrac{e}{k} < D $，满足题目要求。

***
注：本部分使用了 AI 对文本进行润色。
:::
~~于是， 就到了你们最想要的环节。~~

## 代码实现
~~为了可读性我还把代码里的 $n$ 和 $d$ 换成了 $N$ 和 $D$~~
```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	int N, D;
	cin >> N >> D;
	if (2 * D + 1 > N) {
		cout << "No" << endl;
		return 0;
	}
	cout << "Yes" << endl;
	for (int i = 0; i < N; i++)
		for (int j = 1; j <= D; j++)
			cout << i + 1 << " " << (i + j) % N + 1 << '\n';
}
```
## AC 记录
[https://atcoder.jp/contests/arc161/submissions/71557601](https://atcoder.jp/contests/arc161/submissions/71557601)

---

### 题解 3：[ARC161D] Everywhere is Sparser than Whole

- 作者：__stick（UID 571229）
- 发布时间：2023-05-29 17:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z89s62xm

## 题意

构造一张 $n$ 个点的简单无向图，满足每个导出子图（不包含原图）的边数比点数值严格小于 $D$。

## 思路

首先一个感觉是越大的图越难满足，所以我们先考虑大小为 $n-1$ 的导出子图，假设删除的点度数为 $x$。

则我们可以列出不等式：
$$
\frac{nD-x}{n-1}< D
$$
                   
即：$x>D$。
 
也就是说每个点的度数必需要大于 $D$。
  
然后考虑删去两个点，同理（此处假设两个点之间有边，没有边同理）：

$$
\frac{nD-x-y+1}{n-2}<D$$
               
移项可得：
                         
$$
                         x+y-1>2 D
$$
此处发现只要 $x> D ,y> D$ 则 $x+y-1>2D$ 一定满足。

然后猜测每个点度数都是 $2D$ 的联通图满足条件，如果 $2D>n-1$ 显然无解，因为不论如何更改都会有点度数大于等于 $2D$，这样就不存在简单图了。

然后我们分析一波，一个大小为 $m$ 的完全图想要合法则：$\frac{m(m-1)/2}{m}<D,m<2D+1$。

而对于 $m>2D$ 比值最大是：$\frac{2dm/2}{m}=d$。是这个最大值是取不到的，因为我们构造出来的图是联通的，当前子图和剩下的图之间一定有至少一条边，则最大值取不到，所以合法。


所以我们证明了构造方式合法。

实现比较简单，每个点向后面 $D$ 个点连边，即满足两个条件。

---

