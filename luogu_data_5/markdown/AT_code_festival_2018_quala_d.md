# AT_code_festival_2018_quala_d 通勤

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_code_festival_2018_quala_d

## 题目描述

高桥君的家位于 $x$ 轴上的 $0$ 点，AtCoder 公司的办公室位于 $x$ 轴上的 $D$ 点。此外，$x$ 轴上还有 $N$ 个加油站，这些加油站的坐标分别为 $X_1,\ X_2,\ ...,\ X_N$。

高桥君每天都要开车从家到办公室。他的汽车油箱容量为 $F$ 升，每行驶 $1$ 单位距离消耗 $1$ 升燃料。高桥君从家出发时油箱是满的，每经过一个加油站时，按照以下规则进行加油：

- 如果剩余燃料不少于 $T$ 升，则不加油。
- 否则，将油箱加满。

在前往办公室的途中，汽车只能沿 $x$ 轴正方向行驶。如果在非加油站或非办公室的位置燃料耗尽，则无法到达办公室。

你打算将 $N$ 个加油站中的若干个（可以是 $0$ 个）改建为书店。请计算有多少种选择加油站改建为书店的方案，使得改建后高桥君依然可以按照上述方法从家到办公室。将答案对 $10^9+7$ 取模后输出。

## 输入格式

输入通过标准输入按以下格式给出。

> $D$ $F$ $T$ $N$ $X_1$ $X_2$ $...$ $X_N$

## 输出格式

输出一个整数，表示满足条件的方案数。

## 样例

### 样例输入 #1

```text
10 8 5 2
3 7
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
8 8 5 5
1 2 3 4 5
```

### 样例输出 #2

```text
32
```

### 样例输入 #3

```text
100 50 30 1
40
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
1000 752 687 10
94 186 299 395 406 430 772 782 807 999
```

### 样例输出 #4

```text
1002
```

## 提示

### 限制条件

- $0 < T \leq F \leq 10^9$
- $1 \leq N \leq 100,\!000$
- $0 < X_1 < X_2 < ... < X_N < D \leq 10^9$
- 所有输入值均为整数。

### 样例说明 1

当加油站坐标为 $X_1=3,\ X_2=7$ 时，分别编号为 $1,\ 2$，满足条件的集合有 $\{\}$、$\{1\}$，共 $2$ 种。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_code_festival_2018_quala_d 通勤

- 作者：Netheris（UID 737864）
- 发布时间：2024-10-25 09:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1wx4ro6w

#### 思路

考虑动态规划，我们设 $f_i$ 表示前 $i$ 个加油站，当前必选，且是满油状态的方案数，那么我们有转移式 $f_i=\sum_{j=1}^{i-1}f_j\times 2^{cnt_j}[F-T\le x_i-x_j\le F]$。$cnt_j$ 表示在 $j$ 后会有几个数使得不加油但油量 $\ge L$。

明显满足条件的 $j$ 我们可以通过双指针求，而 $cnt_i$ 我是直接二分的。转移时通过前缀和即可优化。

时间复杂度为 $O(n\log n)$。


```cpp
#include<bits/stdc++.h>
using namespace std;
inline int read(){
	int x=0;bool f=0;char ch=getchar();
	while(ch<'0'||ch>'9')f^=(ch=='-'),ch=getchar();
	while('0'<=ch&&ch<='9')x=(x<<1)+(x<<3)+(ch^48),ch=getchar();
	return f?-x:x;
}
const int Maxn=1e5+5,mod=1e9+7;
int D,F,T,n;
int a[Maxn];
int sum[Maxn],ans;
inline int mul(int x,int y){x+=y;if(x>=mod)x-=mod;return x;}
int pw[Maxn];
signed main(){
	D=read();F=read();T=read()-1;n=read();
	n++;pw[0]=1;for(int i=1;i<=n;i++)pw[i]=mul(pw[i-1],pw[i-1]);
	for(int i=2;i<=n;i++)a[i]=read();
	int r=0,l=1;
	int tmp=lower_bound(a+1,a+1+n,F-T)-a-2;
	sum[1]=pw[tmp];
	if(D<=F)ans=sum[1];
	for(int i=2;i<=n;i++){
		while(r<i&&a[r+1]+F-T<=a[i])r++;
		while(l<i&&F+a[l]<a[i])l++;
		int val=0;
		if(l<=r&&l)val=mul(sum[r],mod-sum[l-1]);
		int tmp=lower_bound(a+1,a+1+n,F-T+a[i])-a-i-1;
		val=1ll*val*pw[tmp]%mod;
		sum[i]=mul(sum[i-1],val);
		if(D-a[i]<=F)ans=mul(ans,val);
	}printf("%d\n",ans);
	return 0;
}

```

---

