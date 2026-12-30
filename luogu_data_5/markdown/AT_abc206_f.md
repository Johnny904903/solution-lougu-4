# AT_abc206_f [ABC206F] Interval Game 2

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc206_f

## 题目描述

请针对 $T$ 个测试用例，解决以下问题。

有 $N$ 个半开区间 $[L_i, R_i)$（$1 \le i \le N$），Alice 和 Bob 使用这些区间进行如下游戏：

- 游戏由 Alice 先手，双方轮流进行如下操作：
  - 从 $N$ 个区间中选择一个与已经被选中的所有区间都没有公共点的区间。

无法进行操作的一方判负，另一方获胜。
假设双方都采取最优策略，问最终谁会获胜？

半开区间的定义：半开区间 $[X, Y)$ 表示所有满足 $X \le x < Y$ 的实数 $x$ 组成的区间。

## 输入格式

输入从标准输入读入。输入的第 $1$ 行为：

> $T$

接下来有 $T$ 个测试用例。每个测试用例的格式如下：

> $N$ $L_1$ $R_1$ $L_2$ $R_2$ $\vdots$ $L_N$ $R_N$

## 输出格式

请输出共 $T$ 行。
第 $i$ 行输出第 $i$ 个测试用例的结果，如果 Alice 获胜则输出 `Alice`，如果 Bob 获胜则输出 `Bob`。

## 样例

### 样例输入 #1

```text
5
3
53 98
8 43
12 53
10
4 7
5 7
3 7
4 5
5 8
6 9
4 8
5 10
1 9
5 10
2
58 98
11 29
6
79 83
44 83
38 74
49 88
18 45
64 99
1
5 9
```

### 样例输出 #1

```text
Bob
Alice
Bob
Alice
Alice
```

## 提示

### 限制条件

- 所有输入均为整数。
- $1 \le T \le 20$
- $1 \le N \le 100$
- $1 \le L_i < R_i \le 100$

### 样例解释 1

本输入包含 $5$ 个测试用例。以第 $1$ 个测试用例为例，游戏可能如下进行：

- Alice 选择区间 $[12,53)$。
- Bob 选择区间 $[53,98)$。
  由于游戏使用的是半开区间，$[12,53)$ 和 $[53,98)$ 没有公共点。
- Alice 无法再进行操作，判负。Bob 获胜。

上述步骤未必是双方的最优策略，但可以证明在双方都采取最优策略时，Bob 会获胜。
对于第 $2$ 个测试用例，可能会出现同一个区间被多次给出的情况。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：[ABC206F] Interval Game 2 题解

- 作者：DengDuck（UID 501947）
- 发布时间：2023-04-09 21:02
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/t96gn1vs

这道题目是一道典型的公平博弈游戏，考虑求 SG 函数。

我们设 $SG_{i,j}$ 表示一个 $[i,j)$ 的左闭右开的区间的 SG 函数，我们找一个线段 $[l,r)$。

根据定理，我们用线段将区间分开后，所产生的 SG 函数值就是分开的两个区间的 SG 函数值的异或和。

对于每个区间的 SG 函数，统计求一个 mex 即可。 

因此我们求出所有区间的 SG 函数即可。

```cpp
#include <bits/stdc++.h>
#define LL long long
using namespace std;
struct node {
    LL l, r;
} a[105];
bool cmp(node x, node y) { return x.l < y.l; }
LL T, n, cnt, N, b[205], sg[105][105], vis[1005];
map<LL, LL> ma;
int main() {
    scanf("%lld", &T);
    while (T--) {
        scanf("%lld", &n);
        ma.clear();
        memset(sg, 0, sizeof(sg));
        N = 0, cnt = 0;
        for (int i = 1; i <= n; i++) {
            scanf("%lld%lld", &a[i].l, &a[i].r);
            b[++cnt] = a[i].l;
            b[++cnt] = a[i].r;
        }
        sort(b + 1, b + cnt + 1);
        for (int i = 1; i <= cnt; i++) {
            if (b[i] != b[i - 1])
                ma[b[i]] = ++N;
        }
        for (int i = 1; i <= n; i++) {
            a[i].l = ma[a[i].l];
            a[i].r = ma[a[i].r];
        }
        sort(a + 1, a + n + 1, cmp);
        for (int L = 1; L <= N; L++) {
            for (int i = 1; i + L - 1 <= N; i++) {
                memset(vis, 0, sizeof(vis));
                int j = i + L - 1;
                for (int k = 1; k <= n; k++) {
                    if (j < a[k].l)
                        break;
                    if (i <= a[k].l && a[k].r <= j) {
                        vis[sg[i][a[k].l] ^ sg[a[k].r][j]] = 1;
                    }
                }
                for (int k = 0; k <= 100; k++) {
                    if (vis[k] == 0) {
                        sg[i][j] = k;
                        break;
                    }
                }
            }
        }
        if (sg[1][N] == 0) {
            puts("Bob");
        } else {
            puts("Alice");
        }
    }
}
```

---

### 题解 2：【SG函数+DP】ABC206F Interval Game 2

- 作者：moonky128（UID 177000）
- 发布时间：2023-05-16 21:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l8mhwuo1

### $\text{Somethig Useless}$

~~ORZ 楼上 Deng_Duck 老师，您吊打集训队。%%%~~

------------

## $\text{Analysis}$

SG 板题。

我们每从区间 $[l,r)$ 中取走一个区间 $[L_i,R_i)$，区间 $[l,r)$ 便会被分成三部分：

- 未被取走的区间 $[l,L_i)$ 和 $[R_i,r)$。

- 已被取走的区间 $[L_i,R_i)$。

于是我们不难想到用 $\operatorname{SG}_{i,j}$ 表示**左闭右开区间** $[i,j)$ 的 SG 值。

这个时候思路就很明确了，我们直接枚举每一段区间 $[L_i,R_i)$，用 $\operatorname{mex}$ 求每个 $\operatorname{SG}_{i,j}$：

$$\operatorname{SG}_{i,j}=\operatorname{mex}\{ \operatorname{SG}_{i,L_k}\text{ xor }\operatorname{SG}_{R_k,j}\}[1\leq k\leq N]$$

最后答案输出 $\operatorname{SG}_{1,\max(R_i)}$ 即可。

## $\text{Code}$

代码实现的时候要注意 $\operatorname{SG}_{i,j}$ 表示的是**左闭右开区间** $[i,j)$ 的 SG 值，**而不是左闭右闭区间**。

```cpp
#include<bits/stdc++.h>
#define N 105
using namespace std;
struct node{
    int l,r;
}no[N];
int sg[N][N];
bool xyl(node a,node b){
    if(a.l!=b.l) return a.l<b.l;
    return a.r<b.r;
}
bool vis[N];
int main(){
    int t; scanf("%d",&t);
    while(t--){
        int n,ma=-1;scanf("%d",&n);
        for(int i=1;i<=n;i++)
            scanf("%d%d",&no[i].l,&no[i].r),ma=max(ma,no[i].r);
        sort(no+1,no+1+n,xyl);
        for(int i=1;i<=100;i++)
            for(int j=1;j<=100;j++) sg[i][j]=0;
        for(int len=1;len<=ma;len++){
            for(int st=1;st+len<=ma;st++){
                int en=st+len;
                memset(vis,0,sizeof(vis));
                for(int k=1;k<=n&&no[k].l<ma;k++)
                    if(no[k].l>=st&&no[k].r<=en)
                        vis[sg[st][no[k].l]^sg[no[k].r][en]]=1;
                for(int k=0;;k++)
                    if(!vis[k]){ sg[st][en]=k; break;}
            }
        }
        printf("%s\n",sg[1][ma]?"Alice":"Bob");
    }
    return 0;
}
```

---

