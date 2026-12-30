# AT_abc051_d [ABC051D] Candidates of No Shortest Paths

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc051_d

## 题目描述

给定一个 $N$ 个顶点 $M$ 条边的带权无向连通图，图中不包含自环和重边。  
第 $i$ 条边连接顶点 $a_i$ 和顶点 $b_i$，距离为 $c_i$。  
这里，自环指的是 $a_i = b_i$ 的边。  
重边指的是存在 $i < j$，使得 $(a_i, b_i) = (a_j, b_j)$ 或 $(a_i, b_i) = (b_j, a_j)$ 的边。  
连通图指的是任意两个不同的顶点之间都存在路径的图。  
请你求出，在所有不同的 $2$ 个顶点之间的所有最短路径中，从未被使用过的边的数量。

## 输入格式

输入以以下格式从标准输入读入。

> $N$ $M$  
> $a_1$ $b_1$ $c_1$  
> $a_2$ $b_2$ $c_2$  
> $\vdots$  
> $a_M$ $b_M$ $c_M$

## 输出格式

输出在图中，从未被任何一对不同顶点之间的最短路径使用过的边的数量。

## 样例

### 样例输入 #1

```text
3 3
1 2 1
1 3 1
2 3 3
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
3 2
1 2 1
2 3 1
```

### 样例输出 #2

```text
0
```

## 提示

## 限制条件

- $2 \leq N \leq 100$
- $N-1 \leq M \leq \min\left(\frac{N(N-1)}{2}, 1000\right)$
- $1 \leq a_i, b_i \leq N$
- $1 \leq c_i \leq 1000$
- $c_i$ 是整数。
- 给定的图不包含自环和重边。
- 给定的图是连通的。

## 样例解释 1

对于本输入样例给出的图，所有不同的 $2$ 个顶点之间的最短路径如下：  
- 从顶点 $1$ 到顶点 $2$ 的最短路径为 $1 \to 2$，路径长度为 $1$  
- 从顶点 $1$ 到顶点 $3$ 的最短路径为 $1 \to 3$，路径长度为 $1$  
- 从顶点 $2$ 到顶点 $1$ 的最短路径为 $2 \to 1$，路径长度为 $1$  
- 从顶点 $2$ 到顶点 $3$ 的最短路径为 $2 \to 1 \to 3$，路径长度为 $2$  
- 从顶点 $3$ 到顶点 $1$ 的最短路径为 $3 \to 1$，路径长度为 $1$  
- 从顶点 $3$ 到顶点 $2$ 的最短路径为 $3 \to 1 \to 2$，路径长度为 $2$  
因此，从未被任何最短路径使用过的边只有连接顶点 $2$ 和顶点 $3$，长度为 $3$ 的那一条，所以输出 $1$。

## 样例解释 2

所有的边都被某一对不同顶点之间的最短路径使用过。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：AT2283

- 作者：panyanppyy（UID 262322）
- 发布时间：2022-04-16 08:03
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/j7mnec3q

## Problem
给定一个 $n\le100$ 个点，$m$ 条边的加权无向连通图，问全源最短路有几条边没被用到。
## Solution
$n$ 只有 $100$，直接跑 Floyd，再每次记录当前边有没有被松弛掉，如果是第一次松弛就 $ans\gets ans+1$。

由于是无向图，所以 $ans=\dfrac{ans}{2}$。

时间复杂度 $\mathcal O(n^3)$
## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=101;
int n,m,g[N][N],ans;
bool vis[N][N];
int main(){
	scanf("%d%d",&n,&m);
	memset(g,0x3f,sizeof(g));
	for(int i=1,x,y,z;i<=m;i++){
		scanf("%d%d%d",&x,&y,&z);
		g[x][y]=g[y][x]=z,vis[x][y]=vis[y][x]=1;
	}//记录边，并且给边打上标记
	for(int k=1;k<=n;k++)
		for(int i=1;i<=n;i++)
			for(int j=1;j<=n;j++)
			if(g[i][j]>g[i][k]+g[k][j]){
				if(vis[i][j])ans++,vis[i][j]=0;
                //如果是第一次松弛，ans++
				g[i][j]=g[i][k]+g[k][j];
			}//Floyd模板
	printf("%d",ans>>1);
	return 0;
}

```

---

### 题解 2：AT2283

- 作者：Tear_stains（UID 649456）
- 发布时间：2022-10-24 08:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/k1c9qqiy

题意：

给定一个无向图，求全源最短路径有几条边没用。

思路：

本题 $n$ 的范围较小，所以跑 floyd 即可。

如果当前这条边被另外两条边更新了，证明这条边没用，记录答案。

记住是无向图，答案需要除以二。

代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 105;
int n, m, ds[N][N], ans;
bool vs[N][N];
int main(){
	scanf("%d%d", &n, &m);
	memset(ds, 0x3f, sizeof(ds));
	for(int i = 1;i <= m; ++i) {
		int u, v, w;
		scanf("%d%d%d", &u, &v, &w);
		ds[u][v] = ds[v][u] = w, vs[u][v] = vs[v][u] = 1;
	}
	for(int k = 1;k <= n; ++k) {
		for(int i = 1;i <= n; ++i) {
			for(int j = 1;j <= n; ++j) {
				if(ds[i][j] > ds[i][k] + ds[k][j]){
		    		if(vs[i][j]) {
		     			++ans;
		    		    vs[i][j] = 0;
		     		}
		      		ds[i][j] = ds[i][k] + ds[k][j];
	     		}
			}	
		}
	}
	printf("%d",ans / 2);
	return 0;
}

```

---

