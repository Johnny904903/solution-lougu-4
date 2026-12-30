# AT_acl1_c Moving Pieces

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_acl1_c

## 题目描述

有一个由 $N$ 行 $M$ 列组成的棋盘。该棋盘的信息由 $N$ 个字符串 $S_1,S_2,\ldots,S_N$ 表示。具体来说，从上到下第 $i$ 行，从左到右第 $j$ 列的格子的状态如下所示：

- $S_{i,j} = $`.` ：该格子为空。
- $S_{i,j} = $`#` ：该格子上有障碍物。
- $S_{i,j} = $`o` ：该格子上有 $1$ 个棋子。

yosupo 君将不断重复以下操作：

- 选择一个棋子，将其移动到下方 $1$ 格或右方 $1$ 格。 但不能将棋子移动到有其他棋子或障碍物的格子上。 当然，也不能将棋子移出棋盘。

yosupo 君想要尽可能多地进行操作。请你求出操作次数的最大值。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $M$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

请输出操作次数的最大值。

## 样例

### 样例输入 #1

```text
3 3
o..
...
o.#
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
9 10
.#....o#..
.#..#..##o
.....#o.##
.###.#o..o
#.#...##.#
..#..#.###
#o.....#..
....###..o
o.......o#
```

### 样例输出 #2

```text
24
```

## 提示

## 限制条件

- $1 \leq N \leq 50$
- $1 \leq M \leq 50$
- $S_i$ 是由 `.`, `#`, `o` 组成的长度为 $M$ 的字符串。
- $1 \leq$（棋子的个数）$\leq 100$。也就是说，满足 $S_{i,j} = $`o` 的 $(i,j)$ 的个数在 $1$ 到 $100$ 之间。

## 样例解释 1

可以按如下方式进行 $4$ 次操作。

```
o..
.o.
..o
...
...
...
-> ...
-> ...
-> ..o
-> ..o
o.#
o.#
o.#
o.#
.o#
```

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：ACL1-problem C

- 作者：良心WA题人（UID 132424）
- 发布时间：2023-04-15 09:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ajv8sll5

## 前言

太久没做网络流降智了，这种简单建图都不会了。难绷。

## 题意

给定一张网格图，每次操作可以选择一颗棋子向右或者向下，每个点同时只能出现一颗棋子，问最多操作多少次。

## 思路

数据范围挺小，考虑网络流。因为我们要计算最多操作多少次，所以应该是建费用流模型。下面思考如何去建图。

最显然的边，每操作一次费用加一。因为是最小费用最大流，所以连边权为 $-1$，流量正无穷的边。

下面思考如何满足每个点同时只会有一个点的要求。第一眼看上去考虑拆点，但是显然并非是每个点只能经过一次，所以不可行。注意到，因为每个点同时只会有一个棋子，所以每个棋子最终落在的位置上只会有一个棋子，那么可以考虑一个棋子最终会落在哪里，即源点向有棋子的点连流量为 $1$，费用为 $0$ 的边，每个格子向汇点连一条流量为 $1$，费用为 $0$ 的边。

不难发现这样是对的。因为若一个点的终点堵在了另一个点到终点的唯一道路上，可以交换他们的目的地，就不会有影响了。时间复杂度 $O(n^3m^3)$。但是众所周知费用流远远跑不满，所以可以通过此题。
## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int NN=2504,MM=20004;
int head[NN],ne[MM],e[MM],w[MM],c[MM],f[NN],d[NN],pre[NN],idx=-1,flow,cost,s,t;
bool st[NN];
char str[54][54];
void add(int u,int v,int l,int money)
{
    e[++idx]=v;
    ne[idx]=head[u];
    c[idx]=l;
    w[idx]=money;
    head[u]=idx;
    e[++idx]=u;
    ne[idx]=head[v];
    w[idx]=-money;
    head[v]=idx;
}
bool spfa()
{
    memset(f,0,sizeof(f));
    memset(d,0x3f,sizeof(d));
    queue<int>q;
    q.push(s);
    f[s]=1e9;
    d[s]=0;
    st[s]=true;
    while(q.size())
    {
        int u=q.front();
        q.pop();
        st[u]=false;
        for(int i=head[u];~i;i=ne[i])
        {
            int v=e[i];
            if(c[i]&&d[v]>d[u]+w[i])
            {
                f[v]=min(f[u],c[i]);
                d[v]=d[u]+w[i];
                pre[v]=i;
                if(st[v])
                    continue;
                q.push(v);
                st[v]=true;
            }
        }
    }
    return f[t]>0;
}
void EK()
{
    while(spfa())
    {
        flow+=f[t];
        cost+=d[t]*f[t];
        for(int i=t;i!=s;i=e[pre[i]^1])
        {
            c[pre[i]]-=f[t];
            c[pre[i]^1]+=f[t];
        }
    }
}
int n,m;
int get(int x,int y)
{
	return (x-1)*m+y;
}
int main()
{
    memset(head,-1,sizeof(head));
    scanf("%d%d",&n,&m);
    t=n*m+1;
	for(int i=1;i<=n;i++)
	{
		scanf("%s",str[i]+1);
		for(int j=1;j<=m;j++)
		{
			if(str[i][j]=='#')
				continue;
			if(str[i][j]=='o')
				add(s,get(i,j),1,0);
			if(i+1<=n)
				add(get(i,j),get(i+1,j),1e9,-1);
			if(j+1<=m)
				add(get(i,j),get(i,j+1),1e9,-1);
			add(get(i,j),t,1,0);
		}
	}
    EK();
    printf("%d",-cost);
    return 0;
}
```

---

### 题解 2：题解：AT_acl1_c Moving Pieces

- 作者：LJQ0808（UID 1284873）
- 发布时间：2026-01-26 17:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y5zu4z53

[传送门](https://www.luogu.com.cn/problem/AT_acl1_c)
# 题解
注意到，虽然移动过程中格子可以被不同棋子先后经过，但在任何时刻，一个格子上最多只能有一个棋子。特别地，在最终状态下，每个棋子的终点位置一定互不相同。

这一点很重要：最终每个格子最多只能作为一个棋子的终点。

于是我们可以这样建模：

源点到棋子初始位置：

每个有棋子的格子从源点得到 $1$ 单位流量，费用 $0$ 单位。（代表一个棋子从这里出发）

每个格子到汇点：

每个格子向汇点连一条容量 $1$ 且费用 $0$ 的边。（表示这个格子最多只能作为一个棋子的终点）

相邻移动边：

如果从 $A$ 格子可以向右或向下走到 $B$ 格子，则连 $A$ 到 $B$ 的边，容量设为很大（比如无穷），费用为  $-1$ 单位。（每走一次，总费用减少 $1$ 单位，最小费用就对应最大移动次数）

为什么这样可行？

这个模型只保证了终点不冲突，没有显式保证移动过程中不冲突。
但是可以证明：对于这样构造的有向无环图（只能向右/下），只要终点互不相同，就一定能通过某种顺序调度，让所有棋子依次移动，不会发生中途碰撞。

调度方法很简单：从最右下的棋子开始倒着安排，因为移动方向固定，不会形成循环等待。所以模型是合理的。

这样，我们把一个时序调度问题转化成了静态的路径分配问题，用最小费用最大流就能求出最优解。最终答案是负最小费用。

AC code:
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const int INF=2e9;
const int N=50+5;
const int M=2500+5;
const int E=1e4+5;
struct Edge{
	int v,nxt,w,c;
};
Edge e[E<<1];
int head[M];
int tot=1;
void add_edge(int u,int v,int w,int c){
	e[++tot]={v,head[u],w,c};
	head[u]=tot;
	e[++tot]={u,head[v],0,-c};
	head[v]=tot;
}
int dis[M];
bool vis[M];
struct Node{
	int mnflow;
	int pre_id,pre_edge;
};
Node a[M];
int n,m,s,t;
bool spfa(){
	for(int i=0;i<M;i++){
		dis[i]=INF;
		vis[i]=0;
		a[i]={INF,0,0};
	}
	queue<int> q;
	q.push(s);
	dis[s]=0;
	while(!q.empty()){
		int u=q.front();
		q.pop();
		vis[u]=0;
		for(int i=head[u];i;i=e[i].nxt){
			int v=e[i].v,w=e[i].w,c=e[i].c;
			if(!w){
				continue;
			}
			if(dis[v]>dis[u]+c){
				dis[v]=dis[u]+c;
				a[v]={min(a[u].mnflow,w),u,i};
				if(!vis[v]){
					q.push(v);
					vis[v]=1;
				}
			}
		}
	}
	return dis[t]!=INF;
}
char c[N][N];
int get_id(int x,int y){
	return (x-1)*m+y;
}
signed main(){
	//HAPPY!
	ios_base::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	s=0,t=n*m+1;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			cin>>c[i][j];
			if(c[i][j]=='#'){
				continue;
			}
			if(c[i][j]=='o'){
				add_edge(s,get_id(i,j),1,0);
			}
			if(i<n){
				add_edge(get_id(i,j),get_id(i+1,j),INF,-1);
			}
			if(j<m){
				add_edge(get_id(i,j),get_id(i,j+1),INF,-1);
			}
			add_edge(get_id(i,j),t,1,0);
		}
	}
	int mncost=0;
	while(spfa()){
		int nw=t;
		mncost+=a[t].mnflow*dis[t];
		while(nw!=s){
			e[a[nw].pre_edge].w-=a[t].mnflow;
			e[a[nw].pre_edge^1].w+=a[t].mnflow;
			nw=a[nw].pre_id;
		}
	}
	cout<<-mncost<<"\n";
	return 0;
}
```

---

