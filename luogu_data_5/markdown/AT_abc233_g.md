# AT_abc233_g [ABC233G] Strongest Takahashi

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc233_g

## 题目描述

有一个 $N \times N$ 的网格，其中一些格子上放有方块。  
网格的信息由 $N$ 个字符串 $S_1,S_2,\dots,S_N$ 以如下形式给出：

- 当 $S_i$ 的第 $j$ 个字符为 `#` 时，表示从上往下第 $i$ 行、从左往右第 $j$ 列的格子上有方块。
- 当 $S_i$ 的第 $j$ 个字符为 `.` 时，表示从上往下第 $i$ 行、从左往右第 $j$ 列的格子上没有方块。

高桥君可以进行如下操作，次数不限（可以为 $0$ 次）：

- 首先，选择一个整数 $D$，满足 $1 \le D \le N$，以及网格中的一个 $D \times D$ 的正方形区域。
- 然后，消耗 $D$ 点体力，将该正方形区域内的所有方块全部破坏。

请你求出高桥君破坏所有方块所需的最小体力值。

## 输入格式

输入按以下格式从标准输入给出。

> $N$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

请输出一个整数，表示答案。

## 样例

### 样例输入 #1

```text
5
##...
.##..
#.#..
.....
....#
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
3
...
...
...
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
21
.....................
.....................
...#.#...............
....#.............#..
...#.#...........#.#.
..................#..
.....................
.....................
.....................
..........#.....#....
......#..###.........
........#####..#.....
.......#######.......
.....#..#####........
.......#######.......
......#########......
.......#######..#....
......#########......
..#..###########.....
.........###.........
.........###.........
```

### 样例输出 #3

```text
19
```

## 提示

## 限制条件

- $N$ 是整数。
- $1 \le N \le 50$。
- $S_i$ 仅由 `#` 和 `.` 组成。
- $|S_i| = N$。

## 样例解释 1

可以选择如下的正方形区域，使得消耗的体力为 $4$，且这是最优的：

- 以从上往下第 $1$ 行、从左往右第 $1$ 列为左上角的 $3 \times 3$ 的正方形区域。
- 以从上往下第 $5$ 行、从左往右第 $5$ 列为左上角的 $1 \times 1$ 的正方形区域。

## 样例解释 2

也有可能网格中没有任何方块。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：AT_abc233_g 题解

- 作者：liuyi0905（UID 717971）
- 发布时间：2023-08-27 09:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uukcqfrs

## 题意：
给定一个 $N\times N$ 大小的矩阵，你每次可以将一个 $D\times D$ 的矩阵中的所有 `#` 删除，代价为 $D$。

要你求出将所有 `#` 删除的最小代价。
## 思路：
由于 $N$ 的数据范围很小，时间限制又大，可以考虑暴力法 + $dp$ 来解题。枚举矩阵的左上顶点和右下顶点，找出删除的最有方案，$dp_{i,j,k,l}$ 意为删除左上顶点为 $i,j$、右下顶点为 $k,l$ 的矩阵的最小代价，所以最后的答案为 $dp_{1,1,N,N}$。

整份程序时间复杂度为 $O(N^5)$，可以 AC。

## 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
#define N 55
using namespace std;
int n,dp[N][N][N][N];
char s[N][N];
signed main(){
	memset(dp,0x7f,sizeof(dp));
	cin>>n;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++){
			cin>>s[i][j];
			if(s[i][j]=='.')dp[i][j][i][j]=0;
			else dp[i][j][i][j]=1;		
		}
	for(int x1=0;x1<n;x1++)
		for(int y1=0;y1<n;y1++)
			for(int x2=1;x2<=n;x2++)
				for(int y2=1;y2<=n;y2++){
					int nx=x2+x1,ny=y2+y1;
					if(nx>n||ny>n)continue;
					if(x1==y1)dp[x2][y2][nx][ny]=min(dp[x2][y2][nx][ny],x1+1);
					for(int x3=x2;x3<nx;x3++)dp[x2][y2][nx][ny]=min(dp[x2][y2][nx][ny],dp[x2][y2][x3][ny]+dp[x3+1][y2][nx][ny]);
					for(int y3=y2;y3<ny;y3++)dp[x2][y2][nx][ny]=min(dp[x2][y2][nx][ny],dp[x2][y2][nx][y3]+dp[x2][y3+1][nx][ny]);
				}
	cout<<dp[1][1][n][n];
	return 0;
}
```

---

### 题解 2：ABC233G题解

- 作者：CarroT5656（UID 607102）
- 发布时间：2023-07-07 14:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vww97dq6

**题目大意**

给定一个 $N\times N$ 的矩阵，你每次可以选取一个 $D\times D$ 的矩阵，并将这个矩阵内的所有 `#` 删除，代价为 $D$。

问你把所有 `#` 都删除的代价是多少。

**解法分析**

可以知道两个矩阵相交肯定不优，所以一个 $n\times m$ 的矩阵的最小代价为 $\max(n,m)$。

考虑一个矩阵，可以证明，一定可以找到一条线，使得在最优的选择下，没有一个矩阵在这条线上。

所以你可以沿着这条线将矩阵分成两半，再分别计算答案。

可以考虑 dp，令 $dp_{i,j,k,l}$ 表示以 $(i,j)$ 为左上角，$(k,l)$ 为右上角的矩阵的答案。

暴力枚举每一条线，计算答案即可。

时间复杂度 $O(n^5)$，可以通过。

**Code**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define N 55
ll n,dp[N][N][N][N];
char s[N][N];
void Min(ll &x,ll y){if(y<x) x=y;}
int main(){
	memset(dp,0x3f,sizeof dp);
	scanf("%lld",&n);
	for(ll i=1;i<=n;i++) scanf("%s",s[i]+1);
	for(ll i=1;i<=n;i++) for(ll j=1;j<=n;j++){
		if(s[i][j]=='.') dp[i][j][i][j]=0;
		else dp[i][j][i][j]=1;
	}
	for(ll dx=0;dx<n;dx++) for(ll dy=0;dy<n;dy++) for(ll sx=1;sx<=n;sx++) for(ll sy=1;sy<=n;sy++){
		ll ex=sx+dx,ey=sy+dy;
		if(ex>n||ey>n) continue;
		if(dx==dy) Min(dp[sx][sy][ex][ey],dx+1);
		for(ll gx=sx;gx<ex;gx++) Min(dp[sx][sy][ex][ey],dp[sx][sy][gx][ey]+dp[gx+1][sy][ex][ey]);
		for(ll gy=sy;gy<ey;gy++) Min(dp[sx][sy][ex][ey],dp[sx][sy][ex][gy]+dp[sx][gy+1][ex][ey]);
	}
	printf("%lld\n",dp[1][1][n][n]);
	return 0;
}
```

---

