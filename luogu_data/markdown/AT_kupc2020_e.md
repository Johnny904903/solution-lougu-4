# AT_kupc2020_e Sequence Partitioning

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 二分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_kupc2020_e

## 题目描述

给定三个长度为 $N$ 的整数数列 $A=(a_0,\ldots,a_{N-1})$、$B=(b_0,\ldots,b_{N-1})$、$C=(c_0,\ldots,c_{N-1})$，其中每个元素都在 $-10^9$ 到 $10^9$ 之间。

现在，考虑将数列 $A$ 分割成若干个连续的子序列。一次分割可以用满足以下 $3$ 个条件的整数序列 $D=(d_0,\ldots,d_r)$ 来表示：

- $d_0=0$。
- $d_r=N$。
- 对于 $0\leq i<r$，有 $d_i<d_{i+1}$。

也就是说，每个 $i$ 对应的区间 $[d_i,d_{i+1})$ 表示一个连续区间，整个数列被这 $r$ 个区间完全覆盖且不重叠。

对于一次分割 $D$，定义其得分函数 $f$ 如下：

$$
f(D)=\min_{0\leq i<r}\left\{b_{d_i}+c_{d_{i+1}-1}+\sum_{d_i\leq j<d_{i+1}} a_j\right\}
$$

请你选择一种分割方式，使得 $f$ 的值最大，并输出该最大值。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $a_0$ $a_1$ $\cdots$ $a_{N-1}$ $b_0$ $b_1$ $\cdots$ $b_{N-1}$ $c_0$ $c_1$ $\cdots$ $c_{N-1}$

## 输出格式

请输出一行答案。

## 样例

### 样例输入 #1

```text
2
1 -1
-1 4
1 -2
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
1
1000000000
1000000000
1000000000
```

### 样例输出 #2

```text
3000000000
```

### 样例输入 #3

```text
11
-323225375 -897098227 -795978453 501188072 409939326 -362890219 969123048 962633819 252457646 694824070 -406990840
-696821643 -663750226 -570551722 670541392 172964990 399404695 -305728788 -157617655 -801518744 -328729631 -160335217
-465411342 -660775657 515997870 -34787742 628368976 84800619 -728713779 573207953 115652694 -686953578 -215986240
```

### 样例输出 #3

```text
91174984
```

## 提示

### 限制条件

- 所有输入均为整数。
- $1\leq N\leq 2\times 10^5$。
- $-10^9\leq a_i,b_i,c_i\leq 10^9\ (0\leq i<N)$。

### 样例解释 1

当 $D=(0,2)$ 时，得分为 $b_0+c_1+a_0+a_1=-3$。当 $D=(0,1,2)$ 时，得分为 $\min(b_0+c_0+a_0,b_1+c_1+a_1)=\min(1,1)=1$。

### 样例解释 2

请注意防止溢出。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_kupc2020_e Sequence Partitioning

- 作者：gyyyyx（UID 554574）
- 发布时间：2024-10-16 15:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cns19bzg

考虑 dp，发现直接 dp 不好优化。

看到最小值最大，考虑二分答案。

设二分中点 $mid$，则问题转化为判定是否存在划分满足每一段的贡献都大于等于 $mid$。

即是否存在划分 $D$ 满足：

$$\forall\ 0\leq i<k,B_{D_i}+C_{D_{i+1}−1}+\sum\limits_{D_i\leq j<D_{i+1}}A_j\geq mid$$

显然我们可以先做前缀和，然后将与 $D_i$ 有关的单独放一边：

$$B_{D_i}-S_{D_i-1}\geq mid-C_{D_{i+1}−1}-S_{D_{i+1}-1}$$

设 $f_i$ 表示 $0\sim i$ 是否能存在满足条件的划分，$0/1$ 分别表示不存在，存在。

则：

$$f_i=\max\limits_{B_{j}-S_{j-1}\geq mid-C_i-S_i}\{f_{j-1}\}$$

我们只需要记录 $f_{j-1}=1$ 中 $B_j-S_{j-1}$ 的最大值即可。

如果最大值大于等于 $mid-C_i-S_i$ 则必定存在 $f_j=1$ 使得 $j$ 能转移到 $i$，那么 $f_i=1$；否则 $f_i=0$。

这样做到 $O(n)$ 的 check，然后就可以 $O(n\log V)$ 解决这题了。

代码：

```cpp
#include<bits/stdc++.h>
#define LL long long
#define N 200005
using namespace std;
int n;LL a[N],b[N],c[N];
bool f[N];
inline bool Check(LL x){
	f[0]=1;LL mx(b[1]);
	for(int i(1);i<=n;++i){
		if(mx>=x-a[i]-c[i]){
			f[i]=1;
			mx=max(mx,b[i+1]-a[i]);
		}
		else f[i]=0;
	}
	return f[n];
}
int main(){
	scanf("%d",&n);
	for(int i(1);i<=n;++i) scanf("%lld",&a[i]),a[i]+=a[i-1];
	for(int i(1);i<=n;++i) scanf("%lld",&b[i]);
	for(int i(1);i<=n;++i) scanf("%lld",&c[i]);
	LL l(-1e15),r(1e15);
	while(l<=r){
		LL mid(l+r>>1);
		if(Check(mid)) l=mid+1;
		else r=mid-1;
	}
	printf("%lld\n",r);
	return 0;
}
```

---

### 题解 2：下次记得交题前再测一遍样例。

- 作者：Accelessar（UID 476985）
- 发布时间：2024-10-16 16:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0ceqc36e

纪念一下这道赛时因忘删调试而爆零的题。

首先这是一个两只 $\log$ 的做法，各方面均劣于 std 做法（

考虑朴素 dp 怎么做：记 $s$ 为 $a$ 的前缀和，$f_i$ 表示划分到 $i$ 时的答案。  
有转移：
$$
f_i\gets\max_{j\lt i}\{\min(f_j, s_i-s_j+b_{j+1}+c_i)\}
$$

这样直接做是 $O(n^2)$ 的。

考虑优化。先把上面的式子改写一下：
$$
f_i\gets s_i+c_i+\max_{j\lt i}\{\min(f_j-s_i-c_i, b_{j+1}-s_j)\}
$$

考虑二分后面那个 $\max$ 的取值，那我们只需要 check 是否存在 $j\lt i$，使得 $b_{j+1}-s_j\ge mid, f_j\ge mid+s_i+c_i$。

进一步地，将 check 转化为判断 $\max\limits_{b_{j+1}-s_j\ge mid}f_j$ 是否大于等于 $mid+s_i+c_i$，这个可以拿树状数组维护。

时间复杂度 $O(n\log n\log V)$。

[code](https://atcoder.jp/contests/kupc2020/submissions/58854042).

---

### 题解 3：Solution AT_kupc2020_e Sequence Partitioning

- 作者：UniGravity（UID 582360）
- 发布时间：2024-10-16 14:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wees973a

## Solution AT_kupc2020_e Sequence Partitioning

转化一下题目，发现 $b$ 加在一段的起始点，$c$ 在终点，$a$ 加在整个区间上。

首先看到最大最小值，一个显然的思路是二分最后的答案。记答案为 $mid$，则所有权值（记为 $w(l,r)$）小于 $mid$ 的都不能采用。

二分内只需 check 到一条路径满足 $\forall0< i<n,w(d_{i-1},d_i-1)\ge mid$ 即可。假设考虑 $i$ 能否到达。参考 dp 的思想记 $f_i$ 表示是否存在路径可以到达 $i$。

考虑 $w(l,r-1)$ 转移到 $w(l,r)$，有 $w(l,r)=w(l,r-1)+a_r+c_r-c_{r-1}$。发现这个是可以整体维护的，只需要记一下之前存在路径的点 $i$ 的 $w(i,now)$ 的最大值即可。

```cpp
il bool check(ll mid){
    ll pmax=b[1];
    forto(i,1,n){
        pmax+=1ll*a[i]+c[i]-c[i-1];
        if(pmax>=mid){
            if(i==n)return true;
            pmax=max(pmax,(ll)b[i+1]+c[i]);
        }
    }
    return false;
}
```

---

