# AT_arc037_d [ARC037D] Chaotic Polygons

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc037_d

## 题目描述

对于非负整数 $L$，$L$ 级的谢尔宾斯基垫片定义如下：

- $0$ 级的谢尔宾斯基垫片是一个正三角形。
- $i$ 级（$i \geq 1$）的谢尔宾斯基垫片，是对 $i-1$ 级谢尔宾斯基垫片中包含的 $3^{i-1}$ 个正三角形分别进行如下操作后得到的图形：  
  （操作）连接正三角形每条边的中点，在中心形成一个较小的正三角形。将该正三角形从图形中移除（这样，原来的正三角形被分割成 $3$ 个较小的正三角形）。

下图展示了 $0,1,2,3,4$ 级的谢尔宾斯基垫片。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc037_d/5a357333ea00f1b1c9530fab93f43b77e64ac598.png)

给定正整数 $L$。考虑 $L$ 级谢尔宾斯基垫片中包含的 $3^L$ 个正三角形的所有边。请计算由这些线段组成的所有简单多边形（即没有自交的多边形）的个数，并将结果对 $1,000,000,007$ 取模后输出。即使是相似的多边形，只要位置不同也要区分。

下图给出了需要计数的多边形和不需要计数的多边形的例子。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc037_d/0cddd04506e34a3ef17fb2428dacca22017f1d6d.png)

## 输入格式

输入从标准输入按以下格式给出。

> $L$

- 第 $1$ 行给出整数 $L$，$1 \leq L \leq 10^5$。

## 输出格式

输出所求多边形的个数对 $1,000,000,007$ 取模的结果，并以换行符结尾。

## 样例

### 样例输入 #1

```text
1
```

### 样例输出 #1

```text
11
```

### 样例输入 #2

```text
2
```

### 样例输出 #2

```text
1033
```

### 样例输入 #3

```text
3
```

### 样例输出 #3

```text
30304092
```

### 样例输入 #4

```text
123
```

### 样例输出 #4

```text
853343829
```

## 提示

### 样例解释 1

存在如下 $11$ 个简单多边形。  
![](http://arc037.contest.atcoder.jp/img/arc/037/ljlefijfewkjfwefk/D_sample1.png)

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解 AT1308 【Chaotic Polygons】

- 作者：xyf007（UID 68273）
- 发布时间：2021-12-09 17:56
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/rk5fnqqe

设第 $i$ 个的答案是 $\mathit{ans}_i$，如果一个回路不是在一个 $(i-1)$ 层三角形的内部，那么必然同时经过了这三个小三角形。于是记 $h_i$ 表示从第 $i$ 层三角形一个顶点进入，另一个顶点离开的方案数，则 $\mathit{ans}_i=3\mathit{ans}_{i-1}+h_{i-1}^3$。问题转化成计算 $h_i$。  
以左下角进入，右下角离开为例。如果不经过上面那个小三角形，方案数是 $h_{i-1}^2$；否则，方案数就是经过左下角、上方、右下角三个三角形方案数的乘积。但是有一个问题：底边中点只能经过一次。因此还要设 $f_i$ 和 $g_i$ 分别表示从一个顶点进入，一个顶点离开，经过/不经过剩下那个顶点的方案数，计算的时候减去两边都经过底边中点的方案数。即
$$ \begin{aligned}f_i&=f_{i-1}(h_{i-1}^2-f_{i-1}^2)\\g_i&=h_{i-1}^2+g_{i-1}(h_{i-1}^2-f_{i-1}^2)\\h_i&=f_i+g_i\end{aligned} $$
时间复杂度 $O(n)$。

代码中省去了计算 $g$ 的过程，`g[i]` 就是 $h_i$。
```cpp
#include <atcoder/modint>
#include <iostream>
using mint = atcoder::modint1000000007;
template <typename T>
void checkmax(T &x, T y) {
  if (x < y) x = y;
}
template <typename T>
void checkmin(T &x, T y) {
  if (x > y) x = y;
}
int n;
mint f[100001], g[100001], ans[100001];
int main(int argc, char const *argv[]) {
  std::ios_base::sync_with_stdio(false);
  std::cin.tie(nullptr), std::cout.tie(nullptr);
  std::cin >> n;
  f[0] = 1, g[0] = 2, ans[0] = 1;
  for (int i = 1; i <= n; i++) {
    f[i] = f[i - 1] * (g[i - 1] * g[i - 1] - f[i - 1] * f[i - 1]);
    g[i] = g[i - 1] * g[i - 1] +
           g[i - 1] * (g[i - 1] * g[i - 1] - f[i - 1] * f[i - 1]);
    ans[i] = ans[i - 1] * mint::raw(3) + g[i - 1] * g[i - 1] * g[i - 1];
  }
  std::cout << ans[n].val() << '\n';
  return 0;
}
```

---

### 题解 2：题解：AT_arc037_d [ARC037D] Chaotic Polygons

- 作者：Motonic_queues（UID 758264）
- 发布时间：2025-11-12 14:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qknfio1e

## 题目大意
已经说的很清楚了

## 思路分析
首先注意到谢宾斯基三角形有自相似性，猜测前一层的答案可以用于求出这一层的答案，考虑递推。  

令 $f_i$ 为 $i$ 阶谢宾斯基三角形内的简单多边形数量。  
根据定义可以得知，这个三角形由上、左、右三个 $i-1$ 阶谢宾斯基三角形（后称其子三角形）组成，于是 $f_i$ 至少包含了 $3f_{i-1}$。  

这三个部分各自的贡献已经求完了，考虑求合并起来的贡献，也就是会跨越子三角形的多边形。  
可以发现，这个多边形一定会经过三个子三角形的三个交点，那么不妨把它拆成三部分，也就是在一个三角形内，从一个顶点到另一个定点的合法路径数量。  

令 $g_i$ 为这个东西，考虑从右下角到左下角的情况，可以发现有两种情况：经过 / 不经过上面的子三角形。  
![](https://cdn.luogu.com.cn/upload/image_hosting/v0rgx7o4.png)   
于是推出 $g_{i+1}=g_i^2+g_i^3$。  
但这样对吗？  
考虑经过上子三角形的情况，会发现我们不能保证正下方那个点是否被使用。  
考虑转换思路，我们希望更有力地控制它的路径，就需要定义更多的状态，于是，我们让 $g_i$ 表示从一个顶点到另一个顶点，**且经过第三个点**的合法路径数，$h_i$ 表示从一个顶点到另一个顶点，**且不经过第三个点**的合法路径数。  

因为我不会容斥，所以考虑硬推，手玩一下可以看见这么多种情况：  
![](https://cdn.luogu.com.cn/upload/image_hosting/zlegzp47.png)  
细细数一数，就可以得到一个不用容斥的递推式了：  
$$
\begin{aligned}
g_{i+1}&=2g_i^2h_i+g_ih_i^2\\
h_{i+1}&=h_i^2+h_i^3+2g_ih_i+2g_ih_i^2+g_i^2\\
f_{i+1}&=3f_i+(g_i+h_i)^3
\end{aligned}
$$

## 代码展示
```cpp
// 为观感已删去 %mod
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N=1e5+5,mod=1e9+7;
int L;
int f[N],g[N],h[N];

signed main(){
    cin>>L;
    f[0]=1;
    g[0]=1;
    h[0]=1;
    for(int i=1;i<=L;i++){
        g[i]=(2*g[i-1]+h[i-1])*g[i-1]*h[i-1];
        h[i]=((((h[i-1]*h[i-1]+h[i-1]*h[i-1]*h[i-1])+2*g[i-1]*h[i-1])+g[i-1]*g[i-1])+2*g[i-1]*h[i-1]*h[i-1]);
        f[i]=(3*f[i-1]+(g[i-1]+h[i-1])*(g[i-1]+h[i-1])*(g[i-1]+h[i-1]));
    }
    cout<<f[L];
    return 0;
}
```

---

