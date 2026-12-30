# AT_toyota2023spring_final_a Area Sum

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_toyota2023spring_final_a

## 题目描述

有一个由 $N$ 行 $M$ 列组成的棋盘，每个格子中按照行优先顺序写有 $1$ 到 $N \times M$ 的整数。也就是说，记从上到下第 $i$ 行、从左到右第 $j$ 列的格子中的整数为 $A_{i,j}$，则有 $A_{i,j} = (i-1) \times M + j$。

请统计这个棋盘中有多少个子矩形，其内部所有格子的数之和恰好等于 $V$。

更严格地说，请统计满足以下条件的整数四元组 $(a, b, c, d)$ 的个数：$1 \leq a \leq b \leq N$，$1 \leq c \leq d \leq M$，且
$$
\sum_{a \leq i \leq b,\, c \leq j \leq d} A_{i,j} = V
$$
成立。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$ $M$ $V$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 2 3
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
2 2 5
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
13 8 1032
```

### 样例输出 #3

```text
5
```

## 提示

### 限制条件

- $1 \leq N, M \leq 5000$
- $1 \leq V \leq 10^{15}$
- 输入的所有数均为整数

### 样例解释 1

棋盘上的整数如下所示：
```
1 2
3 4
```
满足条件的子矩形有 $(a, b, c, d) = (1, 1, 1, 2), (2, 2, 1, 1)$ 共 $2$ 个。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：[TOYOTA 2023 Spring Final A] Area Sum 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2023-07-01 13:41
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/0cpgpm57

为了便于解题，先考虑一个子矩阵中数的和如何 $O(1)$ 计算。

令 $S(a,b,c,d)$ 为以 $(a,b)$ 为左上角，$(c,d)$ 为右下角的子矩阵中数的和，那么有：

$$
\begin{aligned}
S(a,b,c,d)&=\sum_{i=a}^c\sum_{j=b}^dM(i-1)+j\\
&=\sum_{i=a}^cM(d-b+1)(i-1)+\frac{d(d+1)-b(b-1)}{2}\\
&=\frac{(c-a+1)[d(d+1)-b(b-1)]+M(d-b+1)[c(c-1)-(a-1)(a-2)]}{2}
\end{aligned}
$$

接着枚举目标的子矩阵的长和宽，如果存在长宽给定且满足和为 $V$ 的子矩阵，可以二分套二分求出它的左上角坐标。具体地，先二分它的行，在行固定的情况下二分它的列。可以证明两层二分都满足单调性。

但是时间复杂度 $O(NM\log N\log M)$，而 $1\le N,M\le 5000$，会爆掉。于是我们想着能不能加点优化。

有一种便捷好想的优化：在每次二分之前（不管是内层的还是外层的），判断一下可能的子矩阵是否在二分的范围内，如果不在范围内，就进行下一次二分。

这样可以将常数大大减小，最终可以控制在 $1500\,\mathrm{ms}$ 内通过题目。

放代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
main(){
  ios::sync_with_stdio(false);
  int n,m,v,c=0; cin>>n>>m>>v;
  function<int(int,int,int,int)> f=[&](int a,int b,int c,int d){
    return (c-a+1)*(d*(d+1)-b*(b-1)>>1)+m*(d-b+1)*(c*(c-1)-(a-1)*(a-2)>>1);
  }; // 快速计算子矩阵和
  for(int i=1;i<=n;i++)
    for(int j=1;j<=m;j++){
      int xl=1,xr=n-i+1;
      if(f(1,i,1,j)<=v&&v<=f(xr,n,m-j+1,m)){ // 优化，内层同理
        bool b=false;
        do{
          int xm=xl+xr>>1,yl=1,yr=m-j+1;
          int l=f(xm,1,xm+i-1,j),r=f(xm,yr,xm+i-1,yr+j-1);
          if(l<=v&&v<=r){
            do{
              int ym=yl+yr>>1;
              int s=f(xm,ym,xm+i-1,ym+j-1);
              if(s==v)b=true; // 找到解
              if(s>v)yr=ym-1;
              else yl=ym+1;
            }while(yl<=yr&&!b);
          }
          if(l>v)xr=xm-1;
          else xl=xm+1;
        }while(xl<=xr&&!b); // 外层二分
        if(b)c++;
      }
    }
  cout<<c<<endl;
  return 0;
}
```

---

