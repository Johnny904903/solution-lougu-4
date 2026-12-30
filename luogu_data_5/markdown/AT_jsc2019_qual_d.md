# AT_jsc2019_qual_d Classified

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_jsc2019_qual_d

## 题目描述

AtCoder 的最高级办公室由 $N$ 个房间组成，房间编号 $1\sim N$，任意两个房间之间有一条走廊。

由于一些原因，Takahashi 需要给每一条走廊确定一个正整数作为安全程度，满足：

- 从任意一个房间出发，仅经过相同安全系数的走廊回到这个房间，穿过的走廊数恒为偶数。

你需要构造一组给每条走廊确定安全程度的方案，使得安全程度的最大值最小。

## 输入格式

输入一行一个正整数 $N$（$2\le N\le 500$）表示房间个数。

## 输出格式

输出一种满足条件的方案，格式如下：

> $a_{1,2}\quad a_{1,3}\quad \ldots \quad a_{1,N}\\a_{2,3}\quad \ldots \quad a_{2_N}\\\vdots\\a_{N-1,N}$

其中 $a_{i,j}$ 表示房间 $i$ 和 $j$ 间的走廊的安全程度。

若有多组符合条件的解，输出任意一组。

### 样例解释

如图为一种可行方案。

![](https://img.atcoder.jp/jsc2019-qual/D-sample.png)

例如，从房间 $2$ 出发，路线 $2\rightarrow 3\rightarrow 2\rightarrow 3\rightarrow 2\rightarrow 1\rightarrow 2$ 经过了 $6$ 条安全程度均为 $1$ 的走廊回到房间 $2$，且 $6$ 为偶数，符合条件。

## 样例

### 样例输入 #1

```text
3
```

### 样例输出 #1

```text
1 2
1
```

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：JSC 2019 Qual D 题解

- 作者：liangbowen（UID 367488）
- 发布时间：2023-08-03 18:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qj95fxlc

[problem](https://www.luogu.com.cn/problem/AT_jsc2019_qual_d) & [blog](https://www.cnblogs.com/liangbowen/p/17604061.html)。

是一道不难想，但是有趣的构造题阿！没有题解，我来一发。

---

转化：你要构造一个无向有权完全图 $G=(V,E)$，满足其中边权为 $x$ 的边构成的 $G^{'}=(V,E^{'})$ 均为二分图。

先给结论捏，最大边权最小值为 $w=\left\lceil \log_2 n\right\rceil$。数学归纳法很容易证明。

+ 边界是 $n=2$ 时 $w=1$ 最优。
+ 假设已证明 $n=2^{\beta-1}$ 时 $w=\beta-1$ 最优，要证明 $n=2^{\beta}$ 时 $w=\beta$ 最优。
+ 形式化地，假设已证明 $n=2^{\beta-1}$ 时 $w=\beta-1$ 最优，且 $n=2^{\beta-1}+1$ 时 $w=\beta$ 无解。只需证 $n=2^\beta$ 时 $w=\beta$ 最优，且 $n=2^\beta+1$ 时 $w=\beta$ 无解即可。
+ $n=2^\beta$ 可以构造出 $w=\beta$ 的解，构造见下文。
+ $n=2^\beta+1$ 时，根据抽屉原理，在任意一张边权为定值的子图中，二分图**两部分的点数 必有一部分的点数** $\ge 2^{\beta-1}+1$。我们已经证明 $\{n=\beta-1,w=2^{\beta-1}+1\}$ 无解，所以 ${n=\beta, w=2^\beta+1}$ 也无解。

构造的话，$(i,j)$ 连边「二进制下 / 两数最低位的 / 数码不同的 / 位置」，所有边权相同的边显然构成二分图。

[代码](https://atcoder.jp/contests/jsc2019-qual/submissions/44206528)，时间复杂度 $O(n^2)$。

---

### 题解 2：题解：AT_jsc2019_qual_d Classified

- 作者：Ado_qwq（UID 2122762）
- 发布时间：2026-03-22 17:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4tqwbvpe

[$\text{Link}$](https://www.luogu.com.cn/problem/AT_jsc2019_qual_d)


题目要求对于每一种颜色的边都只能走出偶环。满足这个当且仅当每一种颜色的边的生成子图都是二分图。原题变为给你一个 $n$ 个点的完全图，问最少能把这个图分为多少个二分图并给出方案。

一个很 naive 的想法是，我们拿所有没有用过的边跑二分图染色，然后把这次二分图染色中左部点和右部点之间的连边全部用掉，因为每次至少给每个点删掉一条边，复杂度为 $O(n^3)$，但是正确性未知。

交上去发现过了？？？

让我们想想这个为啥是对的。简单的证明是你某条边现在不连之后也要连，所以一定会在某个二分图中把这两个点弄成不一样的颜色，那么能连就连不会使得答案变大。可能不是很严谨但是非常好理解。

时间复杂度 $O(n^3)$，实际表现是 $O(n^2 \log n)$ 但是我不会证，反正按 $O(n^3)$ 来算这题也是能过的。

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=505;
int n,color[N],a[N][N];
bitset<N>vis;
inline void dfs(int u){
  vis[u]=1;
  for(int v=1;v<=n;++v){
    if(vis[v]||a[u][v])continue;
    color[v]=color[u]^1;
    dfs(v);
  }
}
signed main(){
  cin>>n;
  for(int i=1;i<=n;++i)a[i][i]=1; 
  for(int now=1;1;++now){
    vis.reset();
    for(int i=1;i<=n;++i){
      if(!vis[i])
        dfs(i);
    }
    bool flag=0;
    for(int i=1;i<=n;++i)
    for(int j=1;j<=n;++j){
      if(color[i]!=color[j])a[i][j]=now;
      else if(!a[i][j])flag=1;
    }
    if(!flag)break; 
  }
  for(int i=1;i<n;++i){
    for(int j=i+1;j<=n;++j)
      cout<<a[i][j]<<" ";
    cout<<"\n";
  }
  return 0;
}
```

::::

---

