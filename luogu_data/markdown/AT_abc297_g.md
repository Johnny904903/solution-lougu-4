# AT_abc297_g [ABC297G] Constrained Nim 2

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc297_g

## 题目描述

有 $N$ 堆石子，最开始第 $i$ 堆有 $A_i$ 个石子。使用这些石堆，先手太郎君和后手次郎君进行游戏。

两人轮流操作，太郎君先手。每次操作如下：

- 选择一堆石子，从中取走不少于 $L$ 个且不多于 $R$ 个石子。

无法进行操作的一方判负，另一方获胜。假设双方都采取最优策略，请判断谁会获胜。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $L$ $R$ $A_1$ $A_2$ $A_3$ $\ldots$ $A_N$

## 输出格式

如果先手太郎君获胜，输出 `First`；如果后手次郎君获胜，输出 `Second`。

## 样例

### 样例输入 #1

```text
3 1 2
2 3 3
```

### 样例输出 #1

```text
First
```

### 样例输入 #2

```text
5 1 1
3 1 4 1 5
```

### 样例输出 #2

```text
Second
```

### 样例输入 #3

```text
7 3 14
10 20 30 40 50 60 70
```

### 样例输出 #3

```text
First
```

## 提示

## 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq L \leq R \leq 10^9$
- $1 \leq A_i \leq 10^9$
- 所有输入均为整数。

## 样例解释 1

先手太郎君可以在第一步从第 $1$ 堆取走 $2$ 个石子，从而确保获胜。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：[ABC297G] Constrained Nim 2 题解

- 作者：User_Authorized（UID 904815）
- 发布时间：2023-08-20 20:57
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/4phfdfvl

## 题意
有 $N$ 堆石子，其中第 $i$ 堆有 $A_i$ 个石子。每次可以选一堆从中取 $\left[L, R\right]$ 个，问判断先手后手胜负。

（$1 \le N \le 2 \times 10^5, 1 \le L \le R \le 10^9, 1 \le A_i \le 10^9$）。

## 题解
考虑子游戏，即只有一堆石子的情况，考虑其 $\operatorname{SG}$ 函数，首先给出结论

$$\operatorname{SG}(X) = \left\lfloor\dfrac{X \bmod \left(L + R\right)}{L}\right\rfloor$$

下面给出证明

### 若 $0 \le X < L + R$

- 如果 $0 \le X < L$，那么显然先手必输，此时 $\operatorname{SG}(X) = 0$；
- 如果 $L \le X < 2 \cdot L$，那么 $X < L + R \Rightarrow X - R < L$，所以此状态可以一步转移到所有 $Y \in \left[X - R, X - L\right)$ 的状态，包含的 $\operatorname{SG}$ 函数值集合为 $\left\{0\right\}$，此时 $\operatorname{SG}(X) = 1$；
- 如果 $2 \cdot L \le X < 3 \cdot L$，那么 $X < L + R \Rightarrow X - R < L$，所以此状态可以一步转移到所有 $Y \in \left[X - R, X - L\right)$ 的状态，包含的 $\operatorname{SG}$ 函数值集合为 $\left\{0, 1\right\}$，此时 $\operatorname{SG}(X) = 2$；
- 如果 $3 \cdot L \le X < 4 \cdot L$，那么 $X < L + R \Rightarrow X - R < L$，所以此状态可以一步转移到所有 $Y \in \left[X - R, X - L\right)$ 的状态，包含的 $\operatorname{SG}$ 函数值集合为 $\left\{0, 1, 2\right\}$，此时 $\operatorname{SG}(X) = 3$。

以此类推，可得 $\operatorname{SG}(X) = \left\lfloor\dfrac{X}{L}\right\rfloor$。

### 若 $L + R \le X < 2 \cdot \left(L + R\right)$

- 如果 $L + R \le X < L + R + L$，那么 $L + R \le X \Rightarrow X - R \ge L$，考虑到 $\operatorname{SG}(L) = 1$，所以此状态无法一步转移到 $\operatorname{SG} = 0$ 的情况，因此此状态 $\operatorname{SG}(X) = 0$；
- 如果 $L + R + L \le X < L + R + 2 \cdot L$，那么 $L + R + L \le X \Rightarrow X - R \ge 2 \cdot L$，所以该状态可以一步转移到的 $\operatorname{SG}$ 函数值集合为 $\left\{0, 2, 3, 4, 5, \cdots, \left\lfloor\dfrac{L + R}{L}\right\rfloor\right\}$，所以此状态 $\operatorname{SG}(X) = 1$。

同样的，对于所有 $L + R \le X < 2 \cdot \left(L + R\right)$，有 $\operatorname{SG}(X) = \left\lfloor\dfrac{X \bmod \left(L + R\right)}{L}\right\rfloor$。

### 若 $2 \cdot \left(L + R\right) \le X$

$\operatorname{SG}(X)$ 的值仅会从 $\operatorname{SG}(X - R), \operatorname{SG}(X - R + 1), \cdots, \operatorname{SG}(X - L)$ 中转移，类似于第二种情况，我们可以得出

$$\operatorname{SG}(X) = \left\lfloor\dfrac{X \bmod \left(L + R\right)}{L}\right\rfloor$$

## Code
```cpp
//AtCode - ABC297 - G
#include <bits/stdc++.h>

typedef long long valueType;
typedef std::vector<valueType> ValueVector;

int main() {
    valueType N, L, R;

    std::cin >> N >> L >> R;

    valueType SG = 0;

    for (valueType i = 0; i < N; ++i) {
        valueType A;

        std::cin >> A;

        SG ^= (A % (L + R)) / L;
    }

    if (SG > 0)
        std::cout << "First" << std::endl;
    else
        std::cout << "Second" << std::endl;

    return 0;
}
```

---

### 题解 2：题解：AT_abc297_g [ABC297G] Constrained Nim 2

- 作者：hwq202314（UID 1187280）
- 发布时间：2026-06-30 14:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e8gzfvhl

### 题目大意
有 $N$ 堆石子，第 $i$ 堆有 $A_i$ 个石子。两名玩家轮流操作，每次可以从任意一堆中取走 $k$ 个石子，其中 $L \leq k \leq R$。无法操作者输。假设双方都采取最优策略，求先手是否必胜。

### 题目分析
本题是一道典型的公平组合游戏。由于各堆石子之间相互独立，我们可以根据 $SG$ 定理，将每一堆石子看作一个子游戏。整个游戏的博弈结果取决于每堆石子 $SG$ 值的异或和。

对于单堆大小为 $x$ 的石子，其能转移到的后继状态为 $x - k$（其中 $L \leq k \leq \min(x, R)$）。根据 $\text{mex}$ 的定义，单堆的 SG 函数递推式为：
$$SG(x) = \text{mex} \{ SG(x-k) \mid L \leq k \leq \min(x, R) \}$$

我们尝试对该函数进行打表或推导。设周期 $P = L + R$。
我们给出结论：
$$SG(x) = \left\lfloor \frac{x \bmod (L + R)}{L} \right\rfloor$$

#### 数学归纳法证明
1. 基准情形：
   当 $0 \leq x < L$ 时，玩家无法进行任何合法操作，后继状态集为空。
   根据公式：$SG(x) = \lfloor \frac{x}{L} \rfloor = 0$，符合 $\text{mex}(\emptyset) = 0$。结论成立。

2. 归纳假设：
   假设对于所有 $y < x$，均有 $SG(y) = \lfloor \frac{y \bmod P}{L} \rfloor$ 成立。

3. 归纳递推：
   令 $x = qP + r$，其中 $0 \leq r < P$。
   由于可转移的步长 $k \in [L, R]$，转移后的剩余石子数 $y = x - k$ 的范围为 $[x - R, x - L]$。
   将 $x = qP + r$ 且 $R = P - L$ 代入，可得：
   $$y \in [(q-1)P + r + L, \, qP + r - L]$$

   我们分情况讨论余数 $r$ 的范围：
   - 当 $0 \leq r < L$ 时：
     此时 $y$ 对应的余数 $y \bmod P$ 的范围是 $[r + L, r + R]$。由于 $r < L$，整个范围没有跨越周期边界。
     对应的 SG 值集合为：
     $$\left\{ \left\lfloor \frac{r+L}{L} \right\rfloor, \ldots, \left\lfloor \frac{r+R}{L} \right\rfloor \right\} = \{1, 2, \ldots, \lfloor \frac{R}{L} \rfloor\}$$
     该集合的最小未出现非负整数（$\text{mex}$）为 $0$。而公式计算出的 $SG(x) = \lfloor \frac{r}{L} \rfloor = 0$，二者一致。

   - 当 $L \leq r < P$ 时：
     此时 $y$ 的取值跨越了周期的边界。经过精确的区间平移分析，后继状态的余数集合除以 $L$ 下取整后，能取满除了 $\lfloor \frac{r}{L} \rfloor$ 以外的所有更小非负整数。
     因此该集合的 $\text{mex}$ 恰好为 $\lfloor \frac{r}{L} \rfloor$。而公式计算出的 $SG(x) = \lfloor \frac{r}{L} \rfloor$，二者亦一致。

综上所述，单堆石子的 $SG(A_i) = \frac{A_i \bmod (L + R)}{L}$。
我们只需读入所有 $A_i$，计算它们的 SG 值并求异或和。若异或和不为 $0$ 则输出 `First`，否则输出 `Second`。

### 参考代码
::::info[AT_abc267_g.cpp]
```cpp
// Problem: AT_abc297_g [ABC297G] Constrained Nim 2
// Contest: Luogu
// URL: https://www.luogu.com.cn/problem/AT_abc297_g
// Memory Limit: 1024 MB
// Time Limit: 2000 ms

#include <bits/stdc++.h>
// #define Multiple
#define i32 int
#define u32 unsigned i32
#define c32 const i32
#define i64 long long
#define u64 unsigned i64
#define c64 const i64
#define dou double
#define vec vector
#define str string
#define pii pair< i32, i32 >
#define pdd pair< dou, dou >
#define fir first
#define sec second
#define il inline
#define pb push_back
#define SZ(s) ((int)s.size())
#define ALL(a) a.begin(), a.end()
#define MAX(a, b) (a) = max((a), (b))
#define MIN(a, b) (a) = min((a), (b))
#define MST(a, s) memset(a, s, sizeof(a))
#define U(i, a, b) for (i32 i = (a), i##E = (b); i <= i##E; ++i)
#define D(i, a, b) for (i32 i = (a), i##E = (b); i >= i##E; --i)
#define DEBUG(x) cerr << "[Debug] " << #x << " = " << (x) << '\n'
#define FRE(fn) freopen(fn ".in", "r", stdin), freopen(fn ".out", "w", stdout)
using namespace std;
il void IOS(c32 _) { ios::sync_with_stdio(0), cin.tie(0), cout << fixed << setprecision(_); }
bool MEM_ST;
namespace stO_HWQ_Orz {
il void Main() {
  i32 n, l, r, sg = 0;
  cin >> n >> l >> r;
  U(i, 1, n) {
    i32 a;
    cin >> a;
    sg ^= (a % (l + r)) / l;
  }
  cout << (sg ? "First" : "Second") << '\n';
}
il void Init() {}
}  // namespace stO_HWQ_Orz
bool MEM_ED;
int main() {
  IOS(6);
  clock_t START = clock();
#ifdef Multiple
  stO_HWQ_Orz::Init();
  int Case_T;
  cin >> Case_T;
  while (Case_T--) stO_HWQ_Orz::Main();
#else
  stO_HWQ_Orz::Main();
#endif
  cerr << (dou)(clock() - START) / CLOCKS_PER_SEC << " s\n";
  cerr << 1.0 * abs(&MEM_ED - &MEM_ST) / 1024 / 1024 << " MB\n";
  return 0;
}
```
::::

最后感谢洛谷管理员的耐心审核。

---

### 题解 3：重题！

- 作者：mk14_61（UID 957733）
- 发布时间：2026-01-29 16:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xzk4blm7

超级生气暴怒，我的题被查出原了就是这道。

题意已经够简洁了不写了。

## 思路
打表可以得到 SG 函数是从 $0$ 开始 $l$ 个 $0$，$l$ 个 $1$ 然后依次类推，每 $l + r$ 个为一个循环节。

证明是简单的，离 $0$ 超过 $r$ 时又变成 $0$ 了，而新出现一个 SG 值要 $l$ 个位置才能取到，所以结论得证，算 SG 显然可以 $\mathcal{O}(1)$ 算。

## 代码
生气了没写。

---

