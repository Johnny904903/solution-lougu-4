# AT_tdpc_target ターゲット

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 线段树, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_tdpc_target

## 题目描述

给定 $N$ 个圆，每个圆的圆心在 $(x_i, 0)$，半径为 $r_i$。我们定义一个“目标”是由一列圆 $C_1, C_2, ..., C_K$ 组成的序列，满足对于每个 $i$，$C_{i+1}$ 严格在 $C_i$ 的内部。请你从这 $N$ 个圆中选出若干个圆，组成一个目标，使得目标的最大长度（即 $K$ 的最大值）是多少。

## 输入格式

第一行包含一个整数 $N$。

接下来的 $N$ 行，每行包含两个整数 $x_i$ 和 $r_i$，分别表示第 $i$ 个圆的圆心横坐标和半径。

## 输出格式

输出一个整数，表示目标的最大长度。

## 提示

### 数据范围

- $1 \leq N \leq 100000$
- $0 \leq x_i \leq 100000000$
- $1 \leq r_i \leq 100000000$

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT691 【ターゲット】

- 作者：fa_555（UID 111890）
- 发布时间：2020-03-26 19:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vcrx4603

under 题解 [AT691](https://www.luogu.com.cn/problem/AT691)

同步发布于[个人博客](https://fa555.github.io/2020/某At的dp场/#K-ターゲット)

### problem

对于一个含 $K$ 个圆的序列 $C_1, C_2, \cdots, C_K$，如果对于每个 $i$ 都有圆 $C_{i + 1}$ **严格**位于圆 $C_i$ 的内部，那么它们可以成为一个大小为 $K$ 的靶子。

平面直角坐标系里有 $N \ (1 \le N \le 10^6)$ 个圆，第 $i$ 个的圆心为 $(x_i, 0) \ (1 \le x_i \le 10^9)$，半径为 $r_i \ (1 \le r_i \le 10^9)$。选出若干个圆并重新排列构成靶子，求出可能构成的靶子的最大大小。

### solution

对于每个圆 $i$ 构造一个二元组 $(x_i + r_i, x_i - r_i)$，按升序排序，再对第二关键字求出最长下降子序列的长度就是答案。

想象一下一堆圆画在这里是什么样子的、取出合法的部分是什么样子的，这个就很显然了（

### code

``` cpp
using namespace std;

int f[100003];
pair<int, int> p[100003];

int main() {
  int N, N_ = 1;

  cin >> N;
  for (int i = 1, x, r; i <= N; ++i) {
    cin >> x >> r;
    p[i] = {x + r, x - r};
  }
  sort(p + 1, p + N + 1);

  f[1] = -p[1].second;
  for (int i = 2; i <= N; ++i)
    if (f[N_] < -p[i].second) f[++N_] = -p[i].second;
    else *lower_bound(f + 1, f + N_ + 1, -p[i].second) = -p[i].second;
  printf("%d\n", N_);
  return 0;
}

```

---

