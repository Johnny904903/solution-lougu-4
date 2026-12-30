# AT_abc474_g LRUD Moving 2

- 难度：提高+/省选−（difficulty=5）
- 标签：构造, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc474_g

## 题目描述

给定正整数 $N$ 和 $K$。

有一个 $N\times N$ 的网格。第 $r$ 行第 $c$ 列的格子记作格子 $(r,c)$。

最开始有一个棋子放在格子 $(1,1)$ 上。

你需要恰好进行 $N^2-1$ 次如下操作，使得棋子最终停留在格子 $(N,N)$：

- 将棋子移动到当前位置上下左右相邻的格子之一。

在整个移动过程中，$N^2$ 个格子都必须恰好各被访问一次。初始放置棋子的格子 $(1,1)$ 也视为已访问。

请判断是否存在一种操作顺序，使得棋子正好向右移动了 $K$ 次。如果存在，请输出对应的一种操作顺序。

共有 $T$ 组测试数据，请依次解决。

## 输入格式

输入按以下格式给出：

> $T$  $\text{case}_1$  $\text{case}_2$  $\vdots$  $\text{case}_T$

每组测试数据格式如下：

> $N$  $K$

## 输出格式

按顺序输出每组测试数据的答案，每组之间换行分隔。

对于每组测试数据，如果不存在满足条件的操作顺序，请输出 `No`。

如果存在满足条件的操作顺序，请按如下格式输出：

> Yes $S_1S_2\dots S_{N^2-1}$

其中，$S_k$ 表示第 $k$ 次移动，是下列之一：

- $S_k=$  `L`，表示向左移一格
- $S_k=$  `R`，表示向右移一格
- $S_k=$  `U`，表示向上移一格
- $S_k=$  `D`，表示向下移一格

如果存在多种满足条件的序列，输出任意一种均可。

## 样例

### 样例输入 #1

```text
3
3 4
2 1
5 10
```

### 样例输出 #1

```text
Yes
RRDLLDRR
No
Yes
RRRRDDDLLLURRULLLDDDRRRR
```

## 提示

### 样例解释 1

以第一组数据为例。

顺次从格子 $(1,1)$ 移动到 $(1,2),(1,3),(2,3),(2,2),(2,1),(3,1),(3,2),(3,3)$，可以正好向右移动 $4$ 次，到达 $(3,3)$。

### 数据范围

- $1\le T\le 5\times10^3$
- $2\le N\le 10^3$
- $0\le K\le N^2-1$
- 所有测试点中 $N^2$ 的总和不超过 $10^6$。
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_abc474_g LRUD Moving 2

- 作者：xiaoPanda（UID 207412）
- 发布时间：2026-11-13 19:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sqphdw3t

## Problem

给定正整数 $N,K$。

问在 $N\times N$ 的网格中是否存在一条路径，从 $(1,1)$ 出发，经过每个格子恰好一次，最后到达 $(N,N)$，且路径中向右移动的次数必须恰好为 $K$。

如果存在，输出 `Yes` 和一条长度为 $N^2-1$ 的移动序列；否则输出 `No`。

## Solution
通过相邻方格依次黑白染色可知 $N$ 为偶数时起点和终点颜色相同，但走 $N^2-1$ 步后一定回到异色方格，$N,K$ 为奇数时候最终也一定会回到异色方块，但起点和终点颜色也应相同，所以只有 $N$ 为奇数，$K$ 为偶数时候才可能有解。

另一方面，设向右、向左、向上、向下移动的次数分别为 $K,L,U,D$。

并且易知 $K-L=N-1$，且垂直方向的移动总数为 $N^2-1-\bigl(2K-(N-1)\bigr)$。

从第 $1$ 行到第 $N$ 行，向下净移动 $N-1$，所以垂直移动总数至少为 $N-1$，即 $N^2-1-\bigl(2K-(N-1)\bigr)\ge N-1$。

因此 $K$ 还要满足：

$$
\boxed{
N-1\le K\le \frac{N^2-1}{2}
}
$$


满足以上条件的情况下我们可以尝试给出一种构造方案。

记 $S=\frac{K-(N-1)}{2}$ 表示除了必须向右的 $N-1$ 次移动以外还需要的额外移动次数。

为了把这几个额外移动次消耗完，可以使用 $\frac {N-1} 2$ 种形如 $R^aDL^aD$ 的移动方法回到 $(1,N)$，再一路向右（搭配上下移动）走完剩下的 $N-1$ 次向右移动的次数。

$N-1$ 次向右的阶段可以尝试用上下蛇形移动填满剩下的空缺，因此我们希望构造的 $\frac {N-1} 2$ 种移动方法中 $a_i$ 为单调不增的偶数数列来确保上下移动不冲突，并且 $\sum a_i=2S$。

取

$$a_i= 2\left\lceil \frac{S-(i-1)}{\frac{N-1}{2}} \right\rceil$$

这样使得 $a_i$ 尽可能均匀，并且不会出现 $a_i\ge N$ 即走出右边界的情况，而且可以证明 $\sum a_i=2S$。

之后按照上下蛇形移动补全未走完的空格即可，以样例 $N=5,K=10$ 和 $N=7,K=16$ 为例：
![fig_two_paths.png](https://cdn.luogu.com.cn/upload/image_hosting/diis833i.webp)
## Code
```cpp
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    int T;
    cin>>T;
    while(T--)
    {
        int n,k;
        cin>>n>>k;
        if(n%2==0||k%2==1||k<n-1||k>(n*n-1)/2)
        {
            cout<<"No"<<endl;
            continue;
        }
        int m=(n-1)/2,w=(k-(n-1))/2;
        vector<int>t(m);string ans;
        FOR(i,0,m-1)t[i]=(w+m-i-1)/m;
        for(int v:t)
              ans.ad(v*2,'R'),ans.pb('D'),
              ans.ad(v*2,'L'),ans.pb('D');
        FOR(i,1,m)
        {
            int cnt=0;
            for(int v:t)cnt+=(v>=i);
            int d=(m-cnt)*2;
            ans.pb('R'),ans.ad(d,'U');
            ans.pb('R'),ans.ad(d,'D');
        }
        cout<<"Yes"<<endl;
        cout<<ans<<endl;
    }
    return 0;
}
```

---

### 题解 2：题解：AT_abc474_g LRUD Moving 2

- 作者：wizard_Marshall（UID 474470）
- 发布时间：2026-09-17 08:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6mrux18j

首先考虑上下界形如往右边或者下方的蛇形，易得下界为 $n-1$，上界为 $\dfrac{n^2-1}{2}$。

对于 $n$ 为偶数或者 $k$ 为奇数显然是不合法的（考虑黑白染色）。

对于其他情况，总存在形如以下的构造：

![](https://cdn.luogu.com.cn/upload/image_hosting/qma7i2n8.webp)

注意到最后一段蓝色无论如何向右的次数都是 $n-1$，所以先将 $k$ 减掉 $n-1$。剩下的部分有 $k'=a(n-1)+b$（保证$1 \le b \le n-1$）。

由于之前的上界与奇偶性限制，$b$ 肯定是奇数，同时 $a \le \dfrac{n-3}{2}$。因此是合法构造。

## Code

实现有点烂所以特判了 $k=n-1$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define fi first
#define se second
const int N = 2000005;


signed main() {
    int T;cin >> T;
    while (T--) {
        int n, k;
        scanf("%d%d", &n, &k);
        if ((n % 2 == 0) || k < n - 1 || k > (n * n - 1) / 2 || (k % 2)) {
            printf("No\n");
            continue;
        }
        printf("Yes\n");
        if (k == n - 1) {
            for (int i = 1; i < n; i++)printf("D");
            for (int i = 1; i <= n / 2; i++) {
                printf("R");
                for (int j = 1; j < n; j++)printf("U");
                printf("R");
                for (int j = 1; j < n; j++)printf("D");
            }
            printf("\n");continue;
        }
        int c = 0;
        k -= n - 1;
        int a = 0, b = 0;
        while (k) {
            if (k > n - 1) {
                for (int i = 1; i < n; i++)printf("R");
                printf("D");
                for (int i = 1; i < n; i++)printf("L");
                printf("D");

                a++;
                k -= n - 1;
            }else {
                for (int i = 1; i <= k; i++)printf("R");
                printf("D");
                for (int i = 1; i <= k; i++)printf("L");
                printf("D");

                b = k + 1;
                k = 0;
            }
        }
        for (int j = 1; j <= n - 2 * a - 3; j++) {
            printf("D");
        }printf("R");
        for (int i = 2; i < n; i += 2) {
            if (i <= b) {
                for (int j = 1; j <= n - 2 * a - 3; j++) {
                    printf("U");
                }printf("R");
                for (int j = 1; j <= n - 2 * a - 3; j++) {
                    printf("D");
                }
                if (i != n - 1)printf("R");
            }else {
                for (int j = 1; j <= n - 2 * a - 1; j++) {
                    printf("U");
                }printf("R");
                for (int j = 1; j <= n - 2 * a - 1; j++) {
                    printf("D");
                }
                if (i != n - 1)printf("R");
            }
        }
        printf("\n");

    }
	return 0;
}
```

---

### 题解 3：题解：AT_abc474_g LRUD Moving 2

- 作者：Redolent（UID 1363347）
- 发布时间：2026-09-10 18:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hdlbnq4f

本文认为坐标 $(1,1)$ 在左下角。

首先可以知道的是 $2|n$ 或 $2\not|k$ 时一定无解。然后手玩可以确定上下界 $k\in[n-1,\frac{n^2-1}{2}]$，构造是第一步向上和第一步向右，然后走蛇形。

考虑 $n=3$ 的情况，我们发现 $k=2$ 和 $k=4$ 的方案存在某种对称性，这启发我们对 $n>3$ 时每个 $3\times 3$ 的矩形都做类似变换。具体的，这种变换指的是：

![](https://cdn.luogu.com.cn/upload/image_hosting/mo928q8x.png)

其中 $2,3$ 两个点间存在一条路径。

容易发现进行一次从右到左的变换会多出两个 `R`。可操作的 $3\times 3$ 矩阵都以两个坐标都为偶数的点为中心，一共 $\frac{(n-1)^2}{4}$ 个，可以多出 $\frac{(n-1)^2}{2}=\frac{n^2-1}{2}-(n-1)$ 个 `R`。可以覆盖所有可能情况。

我们以 $k=n-1$ 的图为基准，从上到下，从左到右依次对每个以 $(2x,2y)$ 坐标的点为中心的 $3\times 3$ 矩阵进行变换，直到 `R` 的个数 $=k$ 即可。

[提交记录](https://atcoder.jp/contests/abc474/submissions/79119345)

---

