# AT_agc044_b [AGC044B] Joker

- 难度：提高+/省选−（difficulty=4）
- 标签：最短路
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc044_b

## 题目描述

电影《Joker》今晚即将上映，你常去的剧场已经座无虚席。该剧场有 $N$ 行 $N$ 列的座位，这些座位以 $N \times N$ 的正方形排列。最前排观众从左到右编号为 $1, 2, \dots, N$，第二排观众从左到右编号为 $N+1, \dots, 2N$，以此类推。最后一排观众的编号为从左到右 $N^2-N+1, \dots, N^2$。

放映结束后，观众将按照指定顺序离开剧场。第 $i$ 个离开剧场的是编号为 $P_i$ 的观众。编号为 $P_{i+1}$ 的观众会等到编号为 $P_i$ 的观众离开后再行动。离开剧场时，观众需要不断从一个座位移动到相邻的座位，最终走出这个正方形区域（可以从四条边的任意一处离开）。每次移动时，只能向前后左右四个方向移动。

如果编号为 $x$ 的观众在离开剧场时，经过了编号为 $y$ 的观众**尚未离开**时所坐的座位，那么编号为 $x$ 的观众将被编号为 $y$ 的观众永远讨厌。每位观众会选择一种移动方式，使得讨厌自己的人数最少。

请计算所有会被讨厌的观众对 $(x, y)$ 的有序对的总数。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $P_1$ $P_2$ $\cdots$ $P_{N^2}$

## 输出格式

输出一个整数 $ans$，表示所有会被讨厌的观众对 $(x, y)$ 的总数。

> $ans$

## 样例

### 样例输入 #1

```text
3
1 3 7 9 5 4 8 6 2
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
4
6 7 1 4 13 16 10 9 5 11 12 14 15 2 3 8
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
6
11 21 35 22 7 36 27 34 8 20 15 13 16 1 24 3 2 17 26 9 18 32 31 23 19 14 4 25 10 29 28 33 12 6 5 30
```

### 样例输出 #3

```text
11
```

## 提示

## 限制

- $2 \leq N \leq 500$
- 序列 $P_1, P_2, \dots, P_{N^2}$ 是 $1, 2, \dots, N^2$ 的一个排列。

## 样例解释 1

放映结束前，剧场内观众的分布如下：
```
1 2 3
4 5 6
7 8 9
```
最先离开的 $4$ 人（编号 $1$、$3$、$7$、$9$）可以不经过他人座位直接离开，因此不会被任何人讨厌。之后，编号为 $5$ 的观众在离开时，必须经过编号为 $2$、$4$、$6$、$8$ 中至少一个人的座位，因此他至少会被上述观众中的一人讨厌。最后剩下的 $4$ 人（依次为 $4$、$8$、$6$、$2$）无需经过他人座位即可离开（甚至无需移动）。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_agc044_b [AGC044B] Joker

- 作者：Free_Duck（UID 569917）
- 发布时间：2024-08-19 15:31
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/fn5sw1vh

## 题目大意

电影院里有 $n$ 排，$n$ 列的座位，组成一个 $n\times n$ 的正方形。所有的座位都坐满了人。

电影结束时，观众按一定顺序依次离场。观众只有达到座位广场边界才算离场完毕。观众可以从一个座位移动到其 $4$ 个相邻座位中的一个。

在离场时，某位观众 $x$ 可能会经过观众 $y$ 目前的座位；在这种情况下，观众 $y$ 将永远讨厌观众 $x$。

求出最小的使 $y$ 永远讨厌 $x$ 的观众对数 $(x, y)$。

## 解法说明

设 $dis[x][y]$ 表示第 $x$ 行，第 $y$ 列的观众当前的最少受人讨厌次数。初始时，显然 $dis[x][y]=\min\{x-1,y-1,n-x,n-y\}$ 。

然后，每次有观众离场后都暴力更新所有节点的最短路。时间复杂度貌似是 $O(n^4)$，但是初始的 $\sum_{i=1}^n \sum_{j=1}^n dis[i][j] \le n^3$，所以最多更新不超过 $n^3$ 次，时间复杂度为 $O(n^3)$。


```cpp
#include<bits/stdc++.h>
using namespace std;

int n,p,nx,ny,ans,dis[505][505],dx[4]={1,0,-1,0},dy[4]={0,1,0,-1};
bool vis[114][514];

void dfs(int x,int y){
	for(int i=0;i<4;i++){
		nx=x+dx[i],ny=y+dy[i];
		if(nx&&nx<=n&&ny&&ny<=n&&dis[nx][ny]>dis[x][y]+vis[x][y]){
			dis[nx][ny]=dis[x][y]+vis[x][y];
			dfs(nx,ny);
		}
	}
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0); cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			dis[i][j]=min(min(i-1,j-1),min(n-i,n-j));
		}
	}
	memset(vis,1,sizeof(vis));
	for(int i=1;i<=n*n;i++){
		cin>>p;
		nx=(p-1)/n+1,ny=(p-1)%n+1;
		ans+=dis[nx][ny],vis[nx][ny]=0;
		dfs(nx,ny);
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 2：AT_agc044_b [AGC044B] Joker

- 作者：licn（UID 552699）
- 发布时间：2023-10-05 17:35
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/s2fyo146

先初始化 $dis$ 数组，记录每个人最开始出去的最小不方便度。
每一次有一个人离开后，如果他的邻居也能被更新，就更新他邻居的邻居一直到不能再更新。时间复杂度看起来像 $n^4$ 的，但是每个点初始的 $dis$ 最大不超过 $n$，每一次更新最少减 $1$，那么每个点最多被更新 $n$ 次。总共有 $n^2$ 个点，时间复杂度是 $O(n^3)$。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e3;
int n,num,head[N*N],tot,dis[N*N],ans,v[N*N];
struct node{
	int to,next;
}edge[N*N*6];
void read(int x1,int y1,int x2,int y2){
	int u=(x1-1)*n+y1;
	int v=(x2-1)*n+y2;
	tot++;
	edge[tot].to=u;
	edge[tot].next=head[v];
	head[v]=tot;
	tot++;
	edge[tot].to=v;
	edge[tot].next=head[u];
	head[u]=tot;
}
void bfs(int x){
	queue<int>q;
	q.push(x);
	while(q.size()){
		int x=q.front();
		q.pop();
		for(int i=head[x];i;i=edge[i].next){
			int y=edge[i].to;
			if(dis[y]>dis[x]+1-v[x]){
				dis[y]=dis[x]+1-v[x];
				q.push(y);
			}
		}
	}
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			dis[(i-1)*n+j]=min(min(i-1,j-1),min(n-i,n-j));
			if(i>1)read(i,j,i-1,j);
			if(j>1)read(i,j,i,j-1);
			if(i<n)read(i,j,i+1,j);
			if(j<n)read(i,j,i,j+1);
		}
	}
	for(int i=1;i<=n*n;i++){
		int x;
		scanf("%d",&x);
		ans+=dis[x];
		v[x]=1;
		bfs(x);
	}
	printf("%d",ans);
	return 0;
}

---

### 题解 3：题解：AT_agc044_b [AGC044B] Joker

- 作者：wo_shi_HHH（UID 1623229）
- 发布时间：2026-10-18 16:35
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/stafqon7

[题目链接](https://www.luogu.com.cn/problem/AT_agc044_b)  
## 题意解析  
给定一个 $n \times n$ 的矩阵，按从左到右，从上到下的顺序编号。比如一个 $3 \times 3$ 的矩阵的编号长这样： 
:::align{center}
1 2 3  
4 5 6  
7 8 9  
:::

再给长度为 $n^2$ 的数组 $P$ ，其中 $1\sim n^2$ 各出现一次，表示观众的离席顺序，编号在 $P$ 中靠前的观众先离席。

观众 $m$ 离席时如果经过未离席的观众 $n$ 则会被 $n$ 讨厌，产生一个讨厌对 $(m,n)$ 。所有观众离席时会选择被讨厌次数最小的路径，求会产生多少对 $(m,n)$ 。
## 思路  
尝试最暴力的算法：依次遍历 $P$ ，对每个点跑一遍BFS/DFS求最小讨厌值。很明显，即使这道题 $N \le 500$ 也会爆。

思考如何优化 。

设对于编号为 $x$ 的人，记 $\operatorname{h(x)}$ 为该人所在行的行号， $\operatorname{w(x)}$ 为该人所在行的列号， $\operatorname{map[h(x)][w(x)]}$ 为该人离席产生的最小讨厌对数（即离席最优解）。  

可以发现一个很显然的性质：在初始矩阵下，对于编号为 $x$ 的人， $\operatorname{map[\operatorname{h(x)}][\operatorname{w(x)}]}=\min\{\operatorname{h(x)}-1,\operatorname{w(x)}-1,n-\operatorname{h(x)},n-\operatorname{w(x)}\}$ 。  
很容易理解：在全坐满人的情况下，走直线肯定是最优解。  

所以我们尝试先初始化每个人的离席最优解，处理编号为 $x$ 的人的离席时，将 $\operatorname{map[h(x)][w(x)]}$ 加入答案，再DFS优化周围人的最优解。  
## 时间复杂度
这似乎是一个 $O(n^2)$ 的循环内套 $O(n^2)$ 的BFS，即 $O(n^4)$ 。但因为 $\max_{i=1}^{n} \max_{j=1}^{n} \operatorname{map[i][j]} < n$ ，而一次优化最少优化 $1$ 的距离，最多优化 $n^2$ 个点，所以实际的时间复杂度为 $O(n^3)$ 。
## 代码
好好看注释哦~
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct stu{int x,y,c;};
int n,a;
int mp[5005][5005];//存储最优解。
int ans;//答案。
int vis[5005][5005];//存储该点是否有人（0是有人，1是没人）。
int dx[4]={0,1,0,-1};
int dy[4]={1,0,-1,0};//方向数组。
queue<stu>q;
void dfs(int x,int y){
	for(int i=0;i<4;i++){//遍历四个方向。
        int nx=x+dx[i],ny=y+dy[i];
        if(nx>0&&nx<=n&&ny>0&&ny<=n&&mp[nx][ny]>mp[x][y]+(vis[x][y]==0)){
            //保证(nx,ny)在矩阵中，且之前的最优解比现在的大。
            //当vis[x][y]==0时，(vis[x][y]==0)=1。当vis[x][y]!=0时，(vis[x][y]==0)=0。
            mp[nx][ny]=mp[x][y]+(vis[x][y]==0);//更新最优解。
            dfs(nx,ny);//继续更新下去。
        }
    }
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			mp[i][j]=min(min(i-1,j-1),min(n-i,n-j));//初始化最优解  上下左右四个方向都要考虑。
	for(int i=1;i<=n*n;i++){
		cin>>a;
        int h=(a-1)/n+1,w=(a-1)%n+1;//根据编号求行,列号。
        vis[h][w]=1;//标记该点没人。
        ans+=mp[h][w];//答案加上该点最优解。
		dfs(h,w);//DFS优化周围节点最优解。
	}
	cout<<ans;
    return 0;
}
```

---

### 题解 4：题解：AT_agc044_b [AGC044B] Joker

- 作者：leixinranYY（UID 1244772）
- 发布时间：2025-09-07 11:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uusvd4xp

## 思路

这道题是一个最短路的题，他让我们求每个人为了到长度为 $n$ 的正方形的四条边，最少需要经过多少个人（被多少个人讨厌）。

所以我们定义 $f_{x,y}$ 为在第 $x$ 行 $y$ 列的人走到四边最少会被多少人讨厌，$val_{x,y}$ 为第 $x$ 行 $y$ 列的人是否离开（点权）。所以初始化 $f_{i,j}=\min(i-1,j-1,n-i,n-j)$，初始化 $val_{x,y}=1$。

每次输入一个人时，答案加一下最短路，点权设为 $0$，更新一下 $f$ 数组。

## 代码

```cpp
#include <bits/stdc++.h>
#define pair pair<int,int>
using namespace std;
const int N=505;
int dx[5]={0,1,0,-1,0};
int dy[5]={0,0,-1,0,1};
int f[N][N],val[N][N],n,res;
void bfs(int u,int v)
{
	queue <pair> q;
	q.push({u,v});
	while(!q.empty())
	{
		pair t=q.front();
		q.pop();
		int x=t.first;
		int y=t.second;
		for(int i=1;i<=4;i++)
		{
			int nx=x+dx[i];
			int ny=y+dy[i];
			if(nx>=1 && ny>=1 && nx<=n && ny<=n && f[nx][ny]>f[x][y]+val[x][y])
			{
				f[nx][ny]=f[x][y]+val[x][y];
				q.push({nx,ny});
			}
		}
	}
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
		{
			f[i][j]=min({i-1,j-1,n-i,n-j});
			val[i][j]=1;
		}
	for(int i=1;i<=n*n;i++)
	{
		int p; cin>>p;
		int u=(p-1)/n+1,v=(p-1)%n+1;
		res+=f[u][v];
		val[u][v]=0;
		bfs(u,v);
	}
	cout<<res;
	return 0;
}
```

---

### 题解 5：AGC044B

- 作者：Fearlessy（UID 1268478）
- 发布时间：2025-07-14 15:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9cbqldzn

[Link](https://www.luogu.com.cn/problem/AT_agc044_b)

考虑爆搜。预处理一开始出每个点的最短距离，然后每次某个人走后，暴力更新其它点的最短距离。这样是 $\mathcal{O(n^4)}$ 的。显然过不去。

考虑怎么优化。我们在更新的过程中，如果某个点不能被当前的点更新，那么当前点就不需要往这个点继续走了。

记 $dis_{i,j}$ 表示点 $(i,j)$ 的最短距离。那么有 $dis_{i,j} \le \frac{n}{2}$ 的。那么每个点的 $dis$ 最多只会被更新 $\frac{n}{2}$ 次。故时间复杂度 $\mathcal{O(\frac{n^3}{2})}$。可以通过。

[AC Link](https://atcoder.jp/contests/agc044/submissions/67597657)

这种题如果有部分分就很好做了。可惜是 icpc 赛制的题。

---

