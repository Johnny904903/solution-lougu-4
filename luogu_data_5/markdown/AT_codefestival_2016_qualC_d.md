# AT_codefestival_2016_qualC_d Friction

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：524288 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_codefestival_2016_qualC_d

## 题目描述

高桥君的房间里有一个由 $H$ 行 $W$ 列、共 $H \times W$ 个方块组成的物体。每个方块都有颜色，颜色用小写英文字母（`a`-`z`）表示。从上往下第 $i$ 行，从左往右第 $j$ 列的方块颜色为 $c_{i,j}$。

由于这个物体看起来不太美观，高桥君打算将其拆解。拆解操作如下：

- 从 $W$ 列中选择一列，将该列下沉一格。该列最底部的方块会消失。

由于相同颜色的方块之间有吸引力，这个操作的代价为“所选列的方块与（操作前）左右相邻方块中，颜色相同的方块数量”。

高桥君需要通过 $H \times W$ 次操作将所有方块消除并拆解这个物体。请通过合理选择每次操作的列的顺序，使得拆解的总代价最小。

## 输入格式

输入通过标准输入给出，格式如下：

> $H$ $W$  
> $c_{1,1}c_{1,2}\ldots c_{1,W}$  
> $c_{2,1}c_{2,2}\ldots c_{2,W}$  
> $\vdots$  
> $c_{H,1}c_{H,2}\ldots c_{H,W}$

## 输出格式

输出拆解所需总代价的最小值。

## 样例

### 样例输入 #1

```text
2 3
rrr
brg
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
6 3
xya
xya
ayz
ayz
xaz
xaz
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
4 2
ay
xa
xy
ay
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
5 5
aaaaa
abbba
ababa
abbba
aaaaa
```

### 样例输出 #4

```text
24
```

### 样例输入 #5

```text
7 10
xxxxxxxxxx
ccccxxffff
cxxcxxfxxx
cxxxxxffff
cxxcxxfxxx
ccccxxfxxx
xxxxxxxxxx
```

### 样例输出 #5

```text
130
```

## 提示

## 限制条件

- $1 \leq H \leq 300$
- $2 \leq W \leq 300$
- $c_{i,j}$ 为小写英文字母（`a`-`z`）

## 部分得分

- 对于 $W=3$ 的数据集，答对可得 $300$ 分。

## 样例解释 1

例如，按照下图的顺序操作，总代价可以做到 $2$，这是最小值。  
![](https://atcoder.jp/img/code-festival-2016-qualc/c116dab4c0a2f42759c6476d95330a37.png)

## 样例解释 2

先将中间的列全部下沉，再将左边的列全部下沉，最后将右边的列全部下沉，可以实现总代价 $0$。

## 样例解释 3

先将右边的列下沉一格→左边的列下沉一格→右边的列全部下沉→左边的列全部下沉，这样也可以实现总代价 $0$。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：AT2087 Friction

- 作者：Mobius127（UID 341102）
- 发布时间：2021-06-09 13:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kuw5eatd

[题目传送门](https://www.luogu.com.cn/problem/AT2087)

因为三列之间的操作可以交替进行，所以我们两列两列地去考虑费用。

易设 $f_{x, y}$ 为左一列推 $x$ 次，右一列推 $y$ 次的最小代价。

$val_{x, y}$ 当左一列推完 $x$ 次，右一列推完 $y$ 次后，再推一次的花费。

显然有 

$$f_{x, y}=\min{f_{x-1, y}+val_{x-1, y}, f_{x, y-1}+val_{x, y-1}}$$

考虑怎么求得 $val$，这个显然可以像对角线那样递推，同时要去掉推完之后相同的情况。

那么整个题就愉快地写完啦。

又想到递推 $f$ 的时候应该要从总次数一定时开始推，所以我们再转化一下，由 $f_{x, y}$ 去更新 $f_{x+1, y}, f_{x, y+1}$ 。

### Code

```cpp
#include <stdio.h>
#include <algorithm>
#include <string.h>
using namespace std;
const int N=305;
typedef long long ll;
inline int read(){
	char ch=getchar();int x=0, f=1;
	while(ch<'0'||ch>'9'){if(ch=='-') f=-1; ch=getchar();}
	while(ch>='0'&&ch<='9'){x=(x<<3)+(x<<1)+ch-'0';ch=getchar();}
	return x*f;
}
char mp[N][N];
int val[N][N], f[N][N];
int n, m, ans;
int solve(int x){
	memset(val, 0, sizeof(val));
	for(int i=0; i<=n; i++)
		for(int l=n-i, r=n; l&&r; l--, r--)
			if(mp[l][x]==mp[r][x+1])
				val[i][0]++;
	for(int i=1; i<=n; i++)
		for(int l=n, r=n-i; l&&r; l--, r--)
			if(mp[l][x]==mp[r][x+1])
				val[0][i]++;
	for(int i=1; i<=n; i++)
		for(int j=1; j<=n; j++)
			val[i][j]=val[i-1][j-1]-(mp[n-i+1][x]==mp[n-j+1][x+1]);
	memset(f, 9, sizeof(f));f[0][0]=0;
	for(int i=0; i<=n*2; i++)
		for(int j=0; j<=min(i, n); j++){
			int x=j, y=i-j;
			if(x>n||y>n) continue;
			if(x<n) f[x+1][y]=min(f[x+1][y], f[x][y]+val[x][y]);
			if(y<n) f[x][y+1]=min(f[x][y+1], f[x][y]+val[x][y]);
		}
	return f[n][n];
}
signed main(){
	n=read(), m=read();
	for(int i=1; i<=n; i++)
		scanf("%s", mp[i]+1);
	for(int i=1; i<m; i++)
		ans+=solve(i);
	printf("%d", ans);
	return 0;
}
```

---

### 题解 2：题解 AT2087 【Friction】

- 作者：lky1433223（UID 143186）
- 发布时间：2019-10-31 10:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xqgbonto

这道题折腾了我半天来想为啥互相不影响2333

# [推销博客](https://www.cnblogs.com/Shiina-Rikka/p/11769551.html)

我们发现，相邻两列的代价与其他两列无关，比如1、2列的代价并不会影响2、3列的代价。因此$DP$计算相邻两列的计划。

设$f[x][y]$表示第一列往下推了$x$格， 第二列往下推了$y$格的最小代价。

转移显然 $f[x][y] = \min(f[x-1][y] + cost[x-1][y],f[x][y-1] + cost[x][y-1] )$

$cost$可以使用前缀和计算，节省一维的时间复杂度。

每次计算相邻两列即可。时间复杂度$O(h^2 \cdot w)$

```cpp
#include<bits/stdc++.h>
using namespace std;
const int MAXN =  305;
int n, m;
char th[MAXN][MAXN];
inline int calc(const int &x)
{
	static int f[MAXN][MAXN];
	for(register int i = 1; i <= n; ++i)
		for(register int j = 1; j <= n; ++j)
			f[i][j] = (th[i][x] == th[j][x + 1]);
	for(register int i = 1; i <= n; ++i)
		for(register int j = 1; j <= n; ++j)
			f[i][j] = f[i - 1][j - 1] + f[i][j];
	for(register int i = 1; i <= n; ++i)
		for(register int j = 1; j <= n; ++j)
			f[i][j] += min(f[i - 1][j], f[i][j - 1]);
	return f[n][n];
}
int main()
{
	scanf("%d %d", &n, &m);
	for(register int i = 1; i <= n; ++i)
		scanf("%s", th[i] + 1);	
	register int ans = 0;
	for(register int i = 1; i < m; ++i)
		ans += calc(i);
	cout << ans << endl;
}
```
至于相邻两列代价与其他列无关的问题，我一开始也有疑问，而网上找到的题解都没有详细解释。我自己尝试~~证明~~感性理解了一波。可能出锅。

我们首先考虑只有1、2两列的情况，这两列之间会有一个最优解。再考虑加进来第3列，2、3列之间也会有一个最优解。这两个最优解为何不会冲突呢？

因为他们的关系只是这两列之间的相对关系，就拿第三个样例的前三列来说。

1、2列的最优解应该是：第一列向下两次，第二列向下一次，之后每列轮换向下移动，最小代价为4。

不画图了表格写一下子，自己手玩。

|1|2|3|4|
|--|--|--|--|
|aa| a| a|  |
|ab|ab| b| a|
|ab|ab|ab|ab|
|ab|ab|ab|ab|
|aa|aa|aa|ab|

而2、3列之间应该是将第3列一直推到底，总代价为8。

|1|2|3|4|5|6|
:-|:-|:-|:-|:-|:-
|aa|a |a |a |a |a |
|bb|ba|b |b |b |b |
|ba|bb|ba|b |b |b |
|bb|ba|bb|ba|b |b |
|aa|ab|aa|ab|aa|a |

这两列合到一起呢？

实际可以先操作第3列，再操作1、2，并不会对结果产生影响。
以此类推，第$i$列与第$i + 1$列的操作都是相对的，因此相邻并没有影响，$DP$结果直接相加即可。

---

