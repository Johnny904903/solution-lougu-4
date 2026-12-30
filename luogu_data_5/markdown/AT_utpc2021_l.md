# AT_utpc2021_l Maze Game

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_utpc2021_l

## 题目描述

有一个纵向 $H$ 行、横向 $W$ 列的网格迷宫。每个格子上写有 `S`、`G`、`#`、`.` 这四种字符之一。第 $i$ 行第 $j$ 列格子的字符为 $c_{i,j}$。写有 `#` 的格子为墙，其余格子不是墙。此外，`S` 和 `G` 各有且仅有一个，且保证它们不会上下或左右相邻。

当迷宫满足以下条件时，称其为**可到达状态**：

- 可以从写有 `S` 的格子出发，仅经过上下左右相邻且不是墙（即不是 `#`）的格子，到达写有 `G` 的格子。不能移动到迷宫外。

初始时，保证迷宫处于**可到达状态**。

Alice 和 Bob 用这个迷宫进行游戏。Alice 先手，双方轮流进行如下操作：

- 选择一个写有 `.` 的格子，将其变为 `#`。

若在某位玩家操作结束后，迷宫变为**不可到达状态**，则该玩家获胜。对于本题给定的迷宫，保证一定会决出胜者。请判断在双方都采取最优策略的情况下，谁会获胜。

有 $T$ 组测试数据，请分别给出每组的答案。

## 输入格式

输入按以下格式从标准输入读入。

> $T$  
> $\mathrm{case}_1$  
> $\vdots$  
> $\mathrm{case}_T$

每组数据格式如下：

> $H$ $W$  
> $c_{1,1}c_{1,2}\ldots c_{1,W}$  
> $c_{2,1}c_{2,2}\ldots c_{2,W}$  
> $\vdots$  
> $c_{H,1}c_{H,2}\ldots c_{H,W}$

## 输出格式

对于每组测试数据，若 Alice 获胜则输出 `Alice`，若 Bob 获胜则输出 `Bob`。

## 样例

### 样例输入 #1

```text
2
2 2
S.
.G
2 3
#G#
S.#
```

### 样例输出 #1

```text
Bob
Alice
```

## 提示

### 限制

- $1 \le T \le 50$
- $2 \le H,W \le 100$
- 迷宫中的字符仅为 `S`、`G`、`.`、`#`
- `S` 和 `G` 各有且仅有一个，且不会上下或左右相邻
- 给定的迷宫保证处于**可到达状态**

### 样例解释 1

在第一个测试用例中，Alice 可选的格子有右上角或左下角两种，但无论选哪个，下一步 Bob 都能选剩下的那个 `.`，从而 Bob 获胜。第二个测试用例中，Alice 可以将第二行的 `.` 变为 `#`，从而 Alice 获胜。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：heaksicn 别玩原神了

- 作者：lzqy_（UID 288716）
- 发布时间：2023-11-29 11:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6ts1qzlp

题目乍一看无从下手，考虑拿出一组最小割来玩。

设 $s_1$ 表示最小割，$s_2$ 表示最小以外的可删除的点数。

注意到我们取出的割是极小的，所以不论 Bob 怎么选，Alice 总存在一种方案使得最小割 $-1$ 或不变。

所以只有当 $s_1,s_2$ 不同奇偶时先手才能获胜，反之后手胜。

记得特判 $s_1=1$ 的情况。

```cpp
#include<bits/stdc++.h>
#define il inline
using namespace std;
const int maxn=20010;
const int maxm=50010;
const int inf=1<<30;
il int read(){
	int x=0;
	char c=getchar();
	for(;!(c>='0'&&c<='9');c=getchar());
	for(;c>='0'&&c<='9';c=getchar())
		x=(x<<1)+(x<<3)+c-'0';
	return x;
}
struct edge{
	int v,flo,to;
}e[maxm<<1];
int cur[maxn],head[maxn],ecnt=1;
void addedge(int u,int v,int flo){
	e[++ecnt].v=v,e[ecnt].flo=flo;
	e[ecnt].to=head[u],head[u]=ecnt;
}
void Add(int u,int v,int flo){
//	if(flo==inf)printf("%d->%d(inf)\n",u,v);
//	else printf("%d->%d(%d)\n",u,v,flo);
	addedge(u,v,flo),addedge(v,u,0);
}
int n,m,N,S,T;
int d[maxn];
queue<int>q;
bool bfs(){
	for(int i=1;i<=N;i++) d[i]=0;
	d[S]=1,q.push(S);
	while(!q.empty()){
		int t=q.front(); q.pop();
		for(int i=head[t];i;i=e[i].to)
			if(e[i].flo&&!d[e[i].v])
				d[e[i].v]=d[t]+1,q.push(e[i].v);
	}return d[T];
}
int dfs(int x,int flo){
//	printf("!!!%d(%lld)\n",x,flo);
	if(x==T||!flo) return flo;
	int delta=flo,xx;
	for(int i=cur[x];i;cur[x]=i,i=e[i].to)
		if(d[e[i].v]==d[x]+1){
			xx=dfs(e[i].v,min(delta,e[i].flo));
			e[i].flo-=xx,e[i^1].flo+=xx,delta-=xx;
		}
	return flo-delta;
}
int dinic(int sum=0){
	while(bfs()){
		for(int i=1;i<=N;i++) cur[i]=head[i];
		sum+=dfs(S,inf);
	}return sum;
}
int Test;
char a[110][110];
void clear(){
	for(int i=1;i<=N;i++) head[i]=0;
	ecnt=1,N=0;
}
int p[4][2]={{0,1},{1,0},{0,-1},{-1,0}};
int id(int x,int y){return (x-1)*m+y;}
int main(){
	Test=read();
	while(Test--){
		clear(); int tot=0;
		n=read(),m=read(),N=2*n*m;
		for(int i=1;i<=n;i++)
			scanf("%s",a[i]+1);
		for(int i=1;i<=n;i++)
			for(int j=1;j<=m;j++){
				if(a[i][j]=='S') S=id(i,j),Add(id(i,j),n*m+id(i,j),inf);
				if(a[i][j]=='G') T=id(i,j)+n*m,Add(id(i,j),n*m+id(i,j),inf);
				if(a[i][j]=='.') tot++,Add(id(i,j),n*m+id(i,j),1);
				if(a[i][j]=='#') Add(id(i,j),n*m+id(i,j),0);
			} 
		for(int i=1;i<=n;i++)
			for(int j=1;j<=m;j++){
				if(a[i][j]=='#') continue;
				for(int k=0;k<4;k++){
					int x=i+p[k][0],y=j+p[k][1];
					if(x<1||y<1||x>n||y>m) continue;
					if(a[x][y]=='#') continue;
					Add(n*m+id(i,j),id(x,y),inf);
				}
			}
		int s1=dinic(),s2=tot-s1;
		if(s1==1) printf("Alice\n"); 
		else if(s1%2==s2%2) printf("Bob\n");
		else printf("Alice\n");
	}
	return 0;
}
```

---

### 题解 2：UTPC 2021 L 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-09-30 19:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rhkaqra2

若图中存在点使得删去它后 $S, T$ 不连通，那么 A 可以一步获胜。

否则，双方都不会删去一个点使得删去它后会产生一个点使得删去它后 $S, T$ 不连通。那么到最后图上会剩下两条 $S \to T$ 的不交路径。此时一方无论如何操作都会使得另一方获胜。

因为这是二分图，所以这两条路径的并的点数一定为偶数。那么只用判断初始时非障碍格数量的奇偶性，就能知道到达终态步数的奇偶性。

时间复杂度 $O(\sum nm)$。

注意不能直接套割点的板子。

[code](https://atcoder.jp/contests/utpc2021/submissions/46056438)

---

