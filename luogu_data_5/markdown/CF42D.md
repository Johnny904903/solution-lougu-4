# CF42D Strange town

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF42D

## 题目描述

Volodya最近到了一个很奇怪的小镇。这个小镇里有N个景点，并且每两个景点之间都有一条双向边连接。每条边都有一定的旅行费用（保证为自然数），保证每条路的费用都不同。但是最令人吃~~鸡~~惊的是每条遍历这个小镇里所有景点的路线都有相同的总费用！也就是说，任意一条包括所有景点的成环路线，它的总费用与这条路线无关。Volodya想要学OI的你编写一个程序来帮助他找出是否能够构建一张双向联通图符合上述要求且所有道路的旅行费用都不超过1000。

## 输入格式

输入一个自然数N(3<=N<=20)，表示小镇的景点数。

## 输出格式

输出N行每行包含N个正整数，表示这张双向联通图的费用邻接矩阵。（第i行的第j个数表示第i个景点和第j个景点之间的道路费用）邻接矩阵对角线上的数应为0。所有费用的值都应该不大于1000。所有的费用的值都应该为正整数且两两互不相同。如果有多张图符合要求，随便输出一张你喜欢的就好。

由 @姜澜 提供翻译

## 样例

### 样例输入 #1

```text
3
```

### 样例输出 #1

```text
0 3 4 
3 0 5 
4 5 0 
```

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：CF42D Strange town 题解

- 作者：MyukiyoMekya（UID 51376）
- 发布时间：2021-04-14 21:40
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/i2x0pyyf

考虑给第 $i$ 个点一个权值 $a_i$ ，那么 $(i,j)$ 之间的边权值就为 $a_i+a_j$ 就可以很妙的让所有哈密顿回路边权和相同，然后考虑增量法：一个一个加点。

假设新加入的点为 $i$ ，那么我们要保证每一组 $u,v,k(u\ne v,1\le u,v,k<i)$ 都有 $a_u+a_v\ne a_k+a_i$

也就是 $a_u+a_v-a_k\ne a_i$ ，为了让 $a_i\le 1000$ ，我们肯定贪心取最小的，也就是所有 $a_u+a_v-a_k$ 的 $\operatorname{mex}$ 。

分析一下正确性，对于一个 $i$ ，$(u,v,k)$ 是 $\mathcal O(n^3)$ 级别的，所以正确性得以保证。

```cpp
// This code wrote by chtholly_micromaker(MicroMaker)
#include <bits/stdc++.h>
#define reg register
#define ALL(x) (x).begin(),(x).end()
#define mem(x,y) memset(x,y,sizeof x)
#define sz(x) (int)(x).size()
#define ln std::puts("")
#define lsp std::putchar(32)
#define pb push_back
#define MP std::make_pair
#define dbg(x) std::cerr<<__func__<<"\tLine:"<<__LINE__<<' '<<#x<<": "<<x<<"\n"
#define dprintf(x...) std::fprintf(stderr,x)
#define rep(i,a,b) for(int i=(a);i<=(b);++i)
#define per(i,b,a) for(int i=(b);i>=(a);--i)
const int MaxN=25;
template <class t> inline void read(t &s){s=0;
reg int f=1;reg char c=getchar();while(!isdigit(c)){if(c=='-')f=-1;c=getchar();}
while(isdigit(c))s=(s<<3)+(s<<1)+(c^48),c=getchar();s*=f;return;}
template<class t,class ...A> inline void read(t &x,A &...a){read(x);read(a...);}
template <class t> inline void write(t x){if(x<0)putchar('-'),x=-x;
int buf[21],top=0;while(x)buf[++top]=x%10,x/=10;if(!top)buf[++top]=0;
while(top)putchar(buf[top--]^'0');return;}
int a[25];
signed main(void)
{
	int n;read(n);
	a[1]=1,a[2]=2;
	for(int i=3;i<=n;++i)
	{
		std::set<int> S;
		for(int u=1;u<i;++u)
			for(int v=1;v<i;++v)
				if(u!=v)
					for(int j=1;j<i;++j)
						S.insert(a[u]+a[v]-a[j]);
		a[i]=1;
		while(S.find(a[i])!=S.end())++a[i];
	}
	for(int i=1;i<=n;++i,ln)
		for(int j=1;j<=n;++j,lsp)
			if(i!=j)
				write(a[i]+a[j]);
			else
				std::putchar('0');
	return 0;
}
```

---

### 题解 2：题解：CF42D Strange town

- 作者：caichengyia（UID 935837）
- 发布时间：2026-07-24 18:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wpiukrfg

# 思路
$n=3$ 时，易知邻接矩阵
```
0 1 2
1 0 3
2 3 0
```
满足要求。

我们不妨尝试每一次在原图新增一个结点，并求出满足条件的图。

$n=4$ 或 $n=5$ 时，可以设新增的几条边，解方程组。

$n=4$ 时，解得 $\begin{cases}y=x+1\\z=x+2\end{cases}$，邻接矩阵则为
```
0 1 2 4
1 0 3 5
2 3 0 6
4 5 6 0
```
$n=5$ 时，解得 $\begin{cases}y=x+1\\z=x+2\\w=x+4\end{cases}$，邻接矩阵则为
```
0 1 2 4 7
1 0 3 5 8
2 3 0 6 9
4 5 6 0 11
7 8 9 11 0
```
通过观察点连出的旧边权之和与新增边的关系，发现结点 $k$ 与新节点连的边权和节点 $k$ 的旧边权之和之间存在着线性关系。

通过进一步的推算发现，设当前新增第 $n$ 个节点，记 $sum_k$ 为节点 $k$ 的旧边权之和，$d_{k,l}$ 为节点 $k$ 与结点 $l$ 之间的边权，则 $sum_k-sum_1=(n-3)(d_{k,n}-d_{1,n})$。

至于 $d_{1,n}$ 的取值，直接设为 $d_{n-2,n-1}+1$ 就能避免重复。
# 优化
然而，这种做法在 $n=20$ 时边权最大能达到一万多，远超题目限制。

观察到，$n$ 很大时边权跨度非常大，特别浪费。

因为数据范围很小，我们可以不直接将 $d_{1,n}$ 设为 $d_{n-2,n-1}+1$，而是暴力遍历 $1\sim1000$，找出 $d_{1,n}$ 合法的最小取值。
# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,w[25],d[25][25],fl,f[1005];
signed main(){
	cin>>n;
	d[1][2]=d[2][1]=1;
	d[1][3]=d[3][1]=2;
	d[3][2]=d[2][3]=3;
	f[1]=f[2]=f[3]=1;
	w[1]=3;
	w[2]=4;
	w[3]=5;
	for(int i=4;i<=n;i++){
		for(int j=1;j<=1000;j++){
			fl=1;
			for(int k=1;k<i;k++){
				d[i][k]=d[k][i]=(w[k]-w[1])/(i-3)+j;
				if(f[d[i][k]]){
					fl=0;
					break;
				}
			}
			if(fl)break;
		}
		for(int j=1;j<i;j++){
			w[j]+=d[i][j];
			w[i]+=d[i][j];
			f[d[i][j]]=1;
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++)cout<<d[i][j]<<" ";
		cout<<"\n";
	}
}
```
时间复杂度为 $O(n^2V)$，空间复杂度为 $O(\max\{n^2,V\})$。

---

