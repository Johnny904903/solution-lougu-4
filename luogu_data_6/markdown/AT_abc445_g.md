# AT_abc445_g [ABC445G] Knight Placement

- 难度：省选/NOI−（difficulty=6）
- 标签：图论, 数论, 网络流, 图论建模, 二分图
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc445_g

## 题目描述

在一个有 $N$ 行 $N$ 列的网格上，第 $i$ 行（自上而下）第 $j$ 列（自左而右）的格子称为格子 $(i, j)$，其中 $1 \le i \le N, 1 \le j \le N$。

每个格子要么是空格子，要么是墙格子。整个网格由 $N$ 个长度为 $N$ 的字符串 $(S_1, S_2, \ldots, S_N)$ 表示。如果 $S_i$ 的第 $j$ 个字符是 `.`，则 $(i, j)$ 是空格子；如果是 `#`，则是墙格子。

你想在这个网格上尽可能多地放置棋子，放棋子需要满足以下约束：

- 棋子不能放在墙格子上。
- 每个格子最多只能放一个棋子。
- 如果在 $(i, j)$ 放了一个棋子，那么对于如下八个相对位置的格子，不允许再放下棋子（如果这些格子在网格范围内）：$(i+A, j+B)$、$(i+B, j+A)$、$(i+B, j-A)$、$(i+A, j-B)$、$(i-A, j-B)$、$(i-B, j-A)$、$(i-B, j+A)$、$(i-A, j+B)$。也就是说，从当前格子竖直走 $A$ 个单元、水平走 $B$ 个单元，或交换 $A$ 和 $B$ 的走法（正负方向）到达的格子，都不能再放置棋子。

设 $K$ 为在上述约束条件下能放置的最大棋子数。请找出一种合法的放置方案，使得能放 $K$ 个棋子。

## 输入格式

输入按以下格式从标准输入读入：

> $N\ A\ B$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

请输出一种满足约束条件并放置了 $K$ 个棋子的方案。输出共 $N$ 行，第 $i$ 行（$1 \le i \le N$）为一个长度为 $N$ 的字符串，只含有 `.`, `o`, `#`。

- 如果第 $i$ 行第 $j$ 列是空格子并且没有棋子，输出 `.`。
- 如果该格子是空格子且有棋子，输出 `o`。
- 如果该格子是墙格子，输出 `#`。

如果有多种方案，输出任意一种都可以。

## 样例

### 样例输入 #1

```text
5 1 2
..#..
..##.
.#..#
##..#
.#...
```

### 样例输出 #1

```text
o.#.o
oo##.
o#..#
##.o#
o#ooo
```

### 样例输入 #2

```text
4 0 1
.###
##.#
#.##
###.
```

### 样例输出 #2

```text
o###
##o#
#o##
###o
```

### 样例输入 #3

```text
20 3 4
#...#...........##.#
..##........#.......
.....##..#....###.#.
.#...##.##.#.#.#..#.
#...#.....###..#...#
#...##......##.##.#.
.#....#.##.##...#...
#..##..........#...#
##.#..........##....
...#..#....#.#.#...#
#.....#.##.#...#....
##................#.
.#....#..#....#.....
........#........#.#
........#.#..##....#
.##.....#....#......
.##.#.##....#.#...##
......#...#..#......
.........##...#..#.#
###.....#...#....#..
```

### 样例输出 #3

```text
#ooo#....ooo....##o#
oo##o...oooo#..ooooo
ooooo##oo#ooo.###o#o
o#ooo##.##o#o#.#oo#o
#ooo#....o###..#ooo#
#...##...oo.##.##o#.
.#o...#.##.##...#oo.
#.o##.....o....#..o#
##o#.....o.o..##oo..
ooo#oo#.ooo#.#.#ooo#
#oooo.#o##o#oo.#oooo
##ooo...oooo..o.oo#o
.#oo..#o.#oo..#oooo.
........#.o......#o#
..oo....#.#o.##..o.#
.##.o...#.o..#....o.
.##o#.##...o#.#.oo##
oooooo#.oo#oo#o.oooo
.oooo..o.##ooo#oo#o#
###oooo.#ooo#.o.o#oo
```

## 提示

### 样例解释 1

例如，可以按如下方式放置 $10$ 个棋子，并满足所有条件：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc445_g/333f50ae8b17e5a68b6e3d3f7deb48b799f10a7458a9144da4560a0dcdfae5ff.png)

不能再放下第 $11$ 个棋子了。

所以上述布局对应的输出：

```
o.#.o
oo##.
o#..#
##.o#
o#ooo
```

也是合法答案。

注意，如果有多种方案，任意方案都可以。例如，下面也是 $10$ 个棋子的方案：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc445_g/20151f06cde9a616c37c18541d169f4a64981ddebe4b1cd2ef76154e95ab15b9.png)

输出：

```
oo#oo
o.##o
.#..#
##..#
o#ooo
```

同样被判为正确。

### 样例解释 2

对于该情况，可以在每个空格子上都放一个棋子，并满足所有条件。

### 数据范围

- $1 \le N \le 300$
- $0 \le A \le B \le N$
- $1 \le B$
- $N, A, B$ 为整数
- $S_i$ 为长度为 $N$ 仅由 `.` 和 `#` 组成的字符串（$1 \le i \le N$）

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：AT_abc445_g - Knight Placement 题解

- 作者：concertb（UID 744251）
- 发布时间：2026-02-15 16:42
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/fgtxdq1l

## 转换题意
[题目传送门](https://atcoder.jp/contests/abc445/tasks/abc445_g?lang=ja)

将每个空单元格视为一个节点，如果两个格子不能同时放棋子，则在它们之间连一条边。

这样，问题就转化为求这个图的最大独立集。

## 结论

普通图的最大独立集是 NPC 的，但对于某些特殊图（如二分图，树，弦图）有多项式算法。

先说结论：无论 $A$ 和 $B$ 取何值，该图总是二分图。

要证明该图是二分图，我们需要说明图中不存在奇环。

:::info[证明]{open}
### 思路
我们尝试构造一个从所有整数坐标到 $\{0,1\}$ 的映射 $f(i,j)$，使得对于任意一条边连接的两个单元格 $(i,j)$ 和 $(i+dx, j+dy)$，都有 $f(i,j) \neq f(i+dx, j+dy)$。

由于移动只有 $(\pm A, \pm B)$ 和 $(\pm B, \pm A)$，我们只需要考虑一个方向即可，因为正负不影响奇偶性。所以我们需要找到一组系数 $(\alpha, \beta) \in \{(0,0),(0,1),(1,0),(1,1)\}$，使得：
$$
\alpha A + \beta B \equiv 1 \pmod{2}, \quad \alpha B + \beta A \equiv 1 \pmod{2}.
$$
这是因为我们令 $f(i,j) = (\alpha i + \beta j) \bmod 2$，则相邻点的 $f$ 值差为 $\alpha dx + \beta dy$，我们希望这个差为奇数。

### 情况分析

1. 若 $A$ 和 $B$ 都是奇数，取 $\alpha = 1, \beta = 0$，则 $\alpha A + \beta B = A \equiv 1$，$\alpha B + \beta A = B \equiv 1$，成立。
2. 若 $A$ 奇 $B$ 偶，则 $A+B$ 为奇数。取 $\alpha = 1, \beta = 1$，则 $\alpha A + \beta B = A + B \equiv 1$，$\alpha B + \beta A = B + A \equiv 1$，成立。
3. 若 $A$ 偶 $B$ 奇，同 $A$ 奇 $B$ 偶。取 $\alpha = 1, \beta = 1$ 也成立。
4. $A$ 和 $B$ 都是偶数，我们可以将整个网格进行缩放：令 $A = 2A'$，$B = 2B'$，则移动变为 $(2A', 2B')$ 等。这个缩放过程保持图的邻接关系，因此原图与缩放后的图同构。而缩放后的图满足 $A'$ 和 $B'$ 至少有一个奇数，是二分图，所以原图也是二分图。
:::

打赛的时候肯定没想这么多，根据对称性，易知不可能存在三元环，但可能有四元环，想到二分图。

[官解链接](https://atcoder.jp/contests/abc445/editorial/16133)

证法似乎不太一样？
## 做法

二分图中，最小点覆盖与最大独立集的大小之和等于顶点数目，最小点覆盖中的顶点数量等于最大匹配中的边数量。

友情链接：[二分图最小点覆盖](http://oi-wiki.com/graph/graph-matching/bigraph-match/#%E4%BA%8C%E5%88%86%E5%9B%BE%E6%9C%80%E5%B0%8F%E7%82%B9%E8%A6%86%E7%9B%96)。

最大匹配的话就随便做了。

## Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=305;
const int V=90005;
int n,A,B;
string s[N];
int id[N][N],tot;
vector<int> g[V];
int cl[V];
int lid[V],rid[V];
int lnd[V],rnd[V];	// 左右节点列表
int lcnt,rcnt;		// 左右节点个数
int ltb[V][8];		// 左节点的邻接表（每个节点最多8个邻居）
int ld[V];			// 每个左节点的度数
int ml[V],mr[V],dis[V];
bool visl[V],visr[V];
int dx[8],dy[8];
bool F[V];
queue<int> q;
bool bfs(){
	while(!q.empty())	q.pop();
	for(int i=0;i<lcnt;i++){
		int u=i;
		if(ml[u]==-1){
			dis[u]=0;
			q.push(u);
		}
		else dis[u]=-1;
	}
	bool ret=0;
	while(!q.empty()){
		int u=q.front();q.pop();
		for(int k=0;k<ld[u];k++){
			int v=ltb[u][k];
			int w=mr[v];
			if(w!=-1&&dis[w]==-1){
				dis[w]=dis[u]+1;
				q.push(w);
			}
			else if(w==-1) ret=1;
		}
	}
	return ret;
}
bool dfs(int u){
	for(int k=0;k<ld[u];k++){
		int v=ltb[u][k];
		int w=mr[v];
		if(w==-1||(dis[w]==dis[u]+1&&dfs(w))){
			ml[u]=v;
			mr[v]=u;
			return 1;
		}
	}
	dis[u]=-1;
	return 0;
}
signed main(){
//	ios::sync_with_stdio(0);
//	cin.tie(0),cout.tie(0);
	cin>>n>>A>>B;
	for(int i=1;i<=n;i++)
		cin>>s[i];
	dx[0]=A,dy[0]=B;
	dx[1]=A,dy[1]=-B;
	dx[2]=-A,dy[2]=B;
	dx[3]=-A,dy[3]=-B;
	dx[4]=B,dy[4]=A;
	dx[5]=B,dy[5]=-A;
	dx[6]=-B,dy[6]=A;
	dx[7]=-B,dy[7]=-A;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			if(s[i][j-1]=='.')	id[i][j]=tot++;
			else	id[i][j]=-1;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			if(id[i][j]==-1)	continue;
			int u=id[i][j];
			for(int d=0;d<8;d++){
				int ni=i+dx[d],nj=j+dy[d];
				if(ni<1||ni>n||nj<1||nj>n)	continue;
				if(id[ni][nj]==-1)	continue;
				int v=id[ni][nj];
				g[u].push_back(v);
			}
		}
	}
	fill(cl,cl+tot,-1);
	for(int i=0;i<tot;i++){
		if(cl[i]!=-1)	continue;
		while(!q.empty())	q.pop();
		q.push(i);
		cl[i]=0;
		while(!q.empty()){
			int u=q.front();
			q.pop();
			for(int j=0;j<g[u].size();j++){
				int v=g[u][j];
				if(cl[v]==-1){
					cl[v]=cl[u]^1;
					q.push(v);
				}
			}
		}
	}
  // 构建左右节点列表
	for(int i=0;i<tot;i++){
		if(cl[i]==0){
			lid[i]=lcnt;
			lnd[lcnt++]=i;
		}
		else{
			rid[i]=rcnt;
			rnd[rcnt++]=i;
		}
	}
  // 构建左节点的邻接表
	fill(ld,ld+lcnt,0);
	for(int i=0;i<lcnt;i++){
		int u=lnd[i];
		for(int j=0;j<g[u].size();j++){
			int v=g[u][j];
			if(cl[v]==1)
				ltb[i][ld[i]++]=rid[v];
		}
	}
  // 二分图最大匹配
	fill(ml,ml+lcnt,-1);
	fill(mr,mr+rcnt,-1);
	int matching=0;
	while(bfs()){
		for(int i=0;i<lcnt;i++){
			if(ml[i]==-1&&dfs(i))
				matching++;
		}
	}
  // 求最小点覆盖（Konig定理）
	fill(visl,visl+lcnt,0);
	fill(visr,visr+rcnt,0);
	queue<int> qq;
	for(int i=0;i<lcnt;i++){
		if(ml[i]==-1){
			visl[i]=1;
			qq.push(i);
		}
	}
	while(!qq.empty()){
		int u=qq.front();qq.pop();
		for(int k=0;k<ld[u];k++){
			int v=ltb[u][k];
			if(!visr[v]&&mr[v]!=u){
				visr[v]=1;
				if(mr[v]!=-1){
					int w=mr[v];
					if(!visl[w]){
						visl[w]=1;
						qq.push(w);
					}
				}
			}
		}
	}
	for(int i=0;i<lcnt;i++)
		if(visl[i])	F[lnd[i]]=1;
	for(int i=0;i<rcnt;i++)
		if(!visr[i])	F[rnd[i]]=1;
  // 输出
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			if(id[i][j]==-1) cout<<'#';
			else if(F[id[i][j]]) cout<<'o';
			else cout<<'.';
		}
		cout<<'\n';
	}
	return 0;
}
```

---

### 题解 2：[Solution] 「ABC445-G」Knight Placement

- 作者：MindOnFeet_（UID 1784986）
- 发布时间：2026-02-15 10:41
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/lxcghgnw

~~这个 G 应该比 D 简单一点。虽然赛时没调出来。~~

前置：
- [P3376 【模板】网络最大流](https://www.luogu.com.cn/problem/P3376)
- 二分图

难度应该紫左右。

首先这个一眼网络流，容易想到 [P3355 骑士共存问题](https://www.luogu.com.cn/problem/P3355)，回忆一下那道题的做法：由于我们要保证任意两个骑士不相互攻击，所以可以尝试构造一个棋盘黑白染色方案使得任意两个相同颜色的格子不相互攻击。所以可以得出 P3355 的方案（黑白间隔染色），如下图所示。
```
A B A B
B A B A
A B A B
B A B A
```

其中 A 表示一种颜色，B 表示另一种颜色。此时可以从源点连到所有颜色为 A 的点，容量为 $1$，颜色为 B 的点连到汇点，容量也为 $1$，相互攻击的再连边，容量为极大值，最后跑最大流即可。（证明略，可查看 P3355 题解了解证明）

但是，你把 P3355 的代码加上最后输出方案交上去会 WA 部分点。这是因为我们能黑白间隔染色的前提是相同颜色的棋子不互相攻击。

例如上图，若 $a=1,b=1$ 时，点 $(1,1)$ 和点 $(2,2)$ 互相攻击，但它们都是颜色 A 的格子。所以就不能这么连边了。

所以我们需要将 $a,b$ 的奇偶性分类讨论。
- 当 $a,b$ 一奇一偶时：此时其实就是骑士共存问题，因为黑板染色之后可以推导出颜色一定不同。
- 当 $a,b$ 均为奇数时：此时可以按行染色，如下图所示：

```
A A A A
B B B B
A A A A
B B B B
```

此时从点 $(x_1,y_1)$ 跳到 $(x_1+a,y_1+b)$，由于 $a$ 为奇数，故 $x_1$ 与 $x_1+a$ 异奇偶，所以颜色一定不同，因为行数奇偶性不同。

这种类型也有原题：[P5030 长脖子鹿放置](https://www.luogu.com.cn/problem/P5030)。
- 当 $a,b$ 均为偶数时：也是本题最难的部分。设 $a=2k,b=2t(k,t \in \Z^+)$，此时由 $(x_1,y_1)$ 移动到 $(x_1+2k,y_1+2t)$，这等价于将棋盘缩小到原来的一半，即由 $(\frac{x_1}{2},\frac{y_1}{2})$ 移动到 $(\frac{x_1}{2}+k,\frac{y_1}{2}+t)$。这是不改变冲突关系的，因为在缩放棋盘的同时，这两个点的路径也缩放了，这个变换是双射，保持了顶点之间的邻接关系。故考虑递归，每一次将 $a,b \div 2$，这样最后一定会出现奇数，就转化为上面两种情况之一了。

你也可以像官方题解那样利用位运算建图。

最后需要输出方案，可以从残余网络做一次 BFS，构造最小点覆盖然后输出即可。

最小点覆盖构造定理（证明略）：
- 对于二分图 $G=(U,V,E)$，其中 $U$ 是左部顶点集，$V$ 是右部顶点集。
- 设最大匹配为 $M$，对应的最大流为 $f$。在残余网络中：令 $Z$ 为从源点 $S$ 出发，沿着有剩余容量的边能到达的所有顶点的集合。
- 则最小点覆盖为：
  $$\operatorname{Mincover}=(U\setminus Z) \cup (V\cap Z)$$

参考代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=305,M=9e4+5,inf=1e18;
struct edge{int to,nxt,val;}e[M*16];
int n,A,B,S,T,head[M],now[M],dis[M],maxflow,tot=1,id[N][N],node_cnt;
int dx[8],dy[8];
string grid[N];
bool vis[M];
// 前向星加边
void addedge(int u,int v,int w){
    e[++tot]={v,head[u],w};
    head[u]=tot;
    e[++tot]={u,head[v],0};
    head[v]=tot;
}
// 最大流模板
bool bfs(){
    queue<int>q;
    for(int i=0;i<=T;i++) dis[i]=inf;
    memcpy(now,head,sizeof head);
    dis[S]=0,q.push(S);
    while(!q.empty()){
        int u=q.front();q.pop();
        if(u==T) return 1;
        for(int i=head[u];i;i=e[i].nxt){
            int v=e[i].to,w=e[i].val;
            if(w&&dis[v]==inf){
                dis[v]=dis[u]+1;
                q.push(v);
            }
        }
    }
    return 0;
}
int dfs(int u,int sum){
    if(u==T) return sum;
    int k,res=0;
    for(int i=head[u];i&&sum;i=e[i].nxt){
        int v=e[i].to,w=e[i].val;
        if(dis[v]==dis[u]+1&&w){
            k=dfs(v,min(sum,w));
            if(!k) dis[v]=inf;
            e[i].val-=k,e[i^1].val+=k;
            sum-=k,res+=k;
        }
    }
    return res;
}
// 奇偶性分类连边
int col(int x,int y,int a,int b){
    if((a&1)&&(b&1)) return x&1;
    if((a&1)||(b&1)) return (x+y)&1;
    return col(x>>1,y>>1,a>>1,b>>1);
}
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>A>>B;
    // 构造方向数组
    int d[8][2]={{A,B},{B,A},{B,-A},{A,-B},{-A,-B},{-B,-A},{-B,A},{-A,B}};
    for(int i=0;i<8;i++) dx[i]=d[i][0],dy[i]=d[i][1];
    for(int i=1;i<=n;i++) cin>>grid[i],grid[i]=' '+grid[i];
    node_cnt=0;
    for(int i=1;i<=n;i++) for(int j=1;j<=n;j++) if(grid[i][j]=='.') id[i][j]=++node_cnt;
    S=0,T=node_cnt+1;
    // 连边
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(grid[i][j]=='.'){
                if(col(i,j,A,B)==0) addedge(S,id[i][j],1);
                else addedge(id[i][j],T,1);
            }
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(grid[i][j]=='.'&&col(i,j,A,B)==0){
                for(int k=0;k<8;k++){
                    int tx=i+dx[k],ty=j+dy[k];
                    if(tx>=1&&tx<=n&&ty>=1&&ty<=n&&grid[tx][ty]=='.') addedge(id[i][j],id[tx][ty],inf);
                }
            }
        }
    }
    // Dinic
    while(bfs()) maxflow+=dfs(S,inf);
    // 在残余网络上 BFS
    vector<bool>in_min_cover(node_cnt+1,0);
    memset(vis,0,sizeof vis);
    queue<int>q;
    vis[S]=1,q.push(S);
    while(!q.empty()){
        int u=q.front();q.pop();
        for(int i=head[u];i;i=e[i].nxt){
            if(e[i].val&&!vis[e[i].to]) vis[e[i].to]=1,q.push(e[i].to);
        }
    }
    // 构造最小点覆盖：
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(grid[i][j]=='.'){
                int u=id[i][j];
                if(col(i,j,A,B)==0){if(!vis[u]) in_min_cover[u]=1;}
                else{if(vis[u]) in_min_cover[u]=1;}
            }
        }
    }
    // 最大独立集 = 所有点 - 最小点覆盖
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(grid[i][j]=='#') cout<<'#';
            else{
                int u=id[i][j];
                if(!in_min_cover[u]) cout<<'o';
                else cout<<'.';
            }
        }
        cout<<'\n';
    }
    return 0;
}
```

总结：此题是 P3355，P5030 等题目的综合，所以无疑是网络流的经典题，值得练习。

---

### 题解 3：题解：ABC445G

- 作者：Jasonbenji（UID 1431917）
- 发布时间：2026-02-15 10:42
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/y4ptkiw1

# 题解：ABC445G

:::info[方向]
奇妙的 $n\leq300$、标准的依赖可选关系、……种种迹象表明，这题是网络流。
:::

::::info[重要结论]
如果按照依赖关系建图，会得到一个二分图。
:::info[证明]
1. 如果 $A$ 与 $B$ 均为奇数，则横坐标与纵坐标的奇偶性每次同步变化，不会形成奇环。

2. 如果 $A$ 与 $B$ 中有一个奇数，则横坐标与纵坐标的和的奇偶性每次变化一次，同样不会形成奇环。

3. 如果 $A$ 和 $B$ 均为偶数，则可按照横纵坐标的分别的奇偶性将图拆为四份，并将 $A$ 和 $B$ 同时减半，最终能归纳为前两种情况。
:::
::::

:::info[最终解法]
将所有障碍格干掉，按照依赖关系建图，则形成若干个连通二分图。对于每个二分图就是要求它的最大独立集（选最多的点使得没有两点共边）。

考虑如何构造最大独立集。首先，一个集合 $S$ 是独立集，等价于不存在一条边 $u-v$ 使得 $u,v\in S$，即不存在一条边 $u-v$ 使得 $u,v\notin V-S$（$V-S$ 是 $S$ 的补集），于是最大独立集的补集就是最小点覆盖。

考虑如何找出最小点覆盖。这是容易的，建模最小割：源点向左侧点、右侧点向汇点连 $1$ 的边，左侧点沿原图边向右侧点连无穷的边，则得到一组点覆盖相当于切断源点向左侧和右侧向汇点的边，使得源点走不到汇点，问题变为构造最小割。先跑出最小割，则此时从源点沿残量网络走到的点都属于左边集合，其余属于右边集合，如果点在原图的位置与在最小割中集合的位置相同，则说明它不属于最小点覆盖即属于最大独立集。

由于在最大流的角度上考虑发现中间的边变成单位容量后并不影响结果，所以复杂度依然为 $\operatorname{O}(|E|^{1.5})$，总共均摊为 $\operatorname{O}(n^3)$，可过。
:::
:::success[code]
```cpp
#include <bits/stdc++.h>
#define id(x, y) ((x - 1) * n + y)

using namespace std;

constexpr int N = 300;

int n, a, b;
string s[N + 1];
vector<int> ebef[N * N + 1];
int col[N * N + 1];
int S, T, dis[N * N + 3], cur[N * N + 3];
int cnt_edge, flow[N * N * 6 * 2];
vector<pair<int, int>> edge[N * N + 3];
bool ans[N * N + 3];

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> a >> b;
	for (int i = 1; i <= n; i++) {
		cin >> s[i];
		s[i] = string(" ") + s[i];
	}
	auto add_ebef = [&](int ax, int ay, int bx, int by) -> void {
		if (bx < 1 || bx > n || by < 1 || by > n)
			return;
		if (s[ax][ay] == '#' || s[bx][by] == '#')
			return;
		ebef[id(ax, ay)].push_back(id(bx, by));
		ebef[id(bx, by)].push_back(id(ax, ay));
	};
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++) {
			add_ebef(i, j, i + a, j + b);
			add_ebef(i, j, i + a, j - b);
			add_ebef(i, j, i + b, j + a);
			add_ebef(i, j, i + b, j - a);
		}
	vector<int> vec[2];
	memset(col, -1, sizeof col);
	auto dfs = [&](auto &&self, int node) -> void {
		vec[col[node]].push_back(node);
		for (int i : ebef[node])
			if (col[i] == -1) {
				col[i] = col[node] ^ 1;
				self(self, i);
			}
	};
	auto solve = [&](vector<int> L, vector<int> R) -> void {
		cnt_edge = -1;
		edge[S = n * n + 1].clear();
		edge[T = n * n + 2].clear();
		for (int i : L)
			edge[i].clear();
		for (int i : R)
			edge[i].clear();
		auto add_edge = [&](int u, int v, int w) -> void {
			edge[u].emplace_back(v, ++cnt_edge);
			flow[cnt_edge] = w;
			edge[v].emplace_back(u, ++cnt_edge);
			flow[cnt_edge] = 0;
		};
		for (int i : L)
			add_edge(S, i, 1);
		for (int i : R)
			add_edge(i, T, 1);
		for (int i : L)
			for (int j : ebef[i])
				add_edge(i, j, INT_MAX);
		auto bfs = [&]() -> bool {
			dis[S] = dis[T] = -1;
			for (int i : L)
				dis[i] = -1;
			for (int i : R)
				dis[i] = -1;
			dis[S] = 0;
			queue<int> que;
			que.push(S);
			while (!que.empty()) {
				int node = que.front();
				if (node == T)
					return true;
				que.pop();
				for (auto [i, eid] : edge[node])
					if (dis[i] == -1 && flow[eid]) {
						dis[i] = dis[node] + 1;
						que.push(i);
					}
			}
			return false;
		};
		auto dfs = [&](auto &&self, int node, int water) -> int {
			if (node == T)
				return water;
			int ret = 0;
			while (cur[node] < edge[node].size()) {
				auto [i, eid] = edge[node][cur[node]];
				if (dis[i] == dis[node] + 1 && flow[eid]) {
					int out = self(self, i, min(water, flow[eid]));
					water -= out;
					ret += out;
					flow[eid] -= out;
					flow[eid ^ 1] += out;
					if (!water)
						break;
				}
				cur[node]++;
			}
			if (!ret)
				dis[node] = -1;
			return ret;
		};
		while (bfs()) {
			cur[S] = cur[S] = 0;
			for (int i : L)
				cur[i] = 0;
			for (int i : R)
				cur[i] = 0;
			dfs(dfs, S, INT_MAX);
		}
		for (int i : L)
			if (dis[i] != -1)
				ans[i] = true;
		for (int i : R)
			if (dis[i] == -1)
				ans[i] = true;
	};
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++)
			if (col[id(i, j)] == -1 && s[i][j] == '.') {
				vec[0].clear();
				vec[1].clear();
				col[id(i, j)] = 0;
				dfs(dfs, id(i, j));
				solve(vec[0], vec[1]);
			}
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= n; j++)
			cout << (ans[id(i, j)] ? 'o' : s[i][j]);
		cout << '\n';
	}
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc445_g [ABC445G] Knight Placement

- 作者：Hsl_Beat（UID 816987）
- 发布时间：2026-02-17 20:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wjrw2jtj

赛时怎么忘记看了

这道题题意很明确，就是求最大独立集。对于 $a=b=1$ 的情况大佬们肯定都会（不会求的自行学习二分图），所以我们可以根据 $a$ 和 $b$ 的奇偶性按照某种策略给棋盘黑白染色，满足能够一步之内相互到达的点颜色不同就可以。

首先 $a$ 和 $b$ 一奇一偶的情况是最简单的，由于走完之后横纵坐标之和的奇偶性会改变，直接把棋盘黑白交替染色就可以。

第二个是 $a$ 和 $b$ 都是奇数的情况，这个时候可以按照行或者列的奇偶性染色，因为横坐标和纵坐标的奇偶性会改变。

最后一个是 $a$ 和 $b$ 都是偶数的情况。我们想一想怎么把情况转化成上面两种，不难想到可以把 $a$ 和 $b$ 每次都同时除掉 $2$，但这个时候我们把棋盘变小了，横纵坐标也要同时除 $2$ 才能保证原来的位置关系，然后你会发现就做完了。

剩下的上一个 dinic 板子做完了。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct flowGraph
{
    struct edge {
      int v, nxt, cap, flow;
    } edges[2222222];
    int head[2222222], cnt = 0;
    int n, S, T;
    int maxflow = 0;
    int dist[2222222], cur[2222222];
    void init(int _n, int _S, int _T) {
        memset(head, -1, sizeof(head));
        cnt = 0;
        S = _S;
        T = _T;
        n = _n;
    }
    void addedge(int u, int v, int w) {
        edges[cnt] = {v, head[u], w, 0};
        head[u] = cnt++;
        edges[cnt] = {u, head[v], 0, 0};
        head[v] = cnt++;
    }
    bool bfs() {
        queue<int> q;
        memset(dist, 0, sizeof(int) * (n + 1));
        dist[S] = 1;
        q.push(S);
        while (q.size()) {
            int u = q.front();
            q.pop();
            for (int i = head[u]; ~i; i = edges[i].nxt) {
                int v = edges[i].v;
                if ((!dist[v]) && (edges[i].cap > edges[i].flow)) {
                    dist[v] = dist[u] + 1;
                    q.push(v);
                }
            }
        }
        return dist[T];
    }
    int dfs(int u, int flow) {
        if ((u == T) || (!flow)) {
            return flow;
        }
        int res = 0;
        for (int &i = cur[u]; ~i; i = edges[i].nxt) {
            int v = edges[i].v, f;
            if ((dist[v] == dist[u] + 1) && (f = dfs(v, min(flow - res, edges[i].cap - edges[i].flow)))) {
                res += f;
                edges[i].flow += f;
                edges[i ^ 1].flow -= f;
                if (res == flow) {
                    return res;
                }
            }
        }
        return res;
    }
    int dinic() {
        while (bfs()) {
            memcpy(cur, head, sizeof(int) * (n + 1));
            maxflow += dfs(S, 0x3f3f3f3f3f3f);
        }
        return maxflow;
    }
} g;
int dir[4][2] = {{1, 1}, {1, -1}, {-1, 1}, {-1, -1}};
int n, a, b;
bool calc1(int x, int y)
{
    int ta = a, tb = b;
    while (ta % 2 == 0 && tb % 2 == 0) {
        ta /= 2;
        tb /= 2;
        x /= 2;
        y /= 2;
    }
    if ((ta + tb) % 2) {
        return (x + y) % 2;
    } else {
        return x % 2;
    }
}
int calc2(int x, int y)
{
    return x * n + y;
}
signed main()
{
    cin >> n >> a >> b;
    vector<vector<char>> s(n + 1, vector<char>(n + 1));
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            cin >> s[i][j];
        }
    }
    g.init(n * n + n + 2, 0, n * n + n + 1);
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            if (s[i][j] == '#') {
                continue;
            }
            if (!calc1(i, j)) {
                g.addedge(0, calc2(i, j), 1);
                for (int k = 0; k < 4; k++) {
                    int dx = i + dir[k][0] * a;
                    int dy = j + dir[k][1] * b;
                    if (1 <= dx && dx <= n && 1 <= dy && dy <= n && s[dx][dy] != '#') {
                        g.addedge(calc2(i, j), calc2(dx, dy), 1);
                    }
                    dx = i + dir[k][0] * b;
                    dy = j + dir[k][1] * a;
                    if (1 <= dx && dx <= n && 1 <= dy && dy <= n && s[dx][dy] != '#') {
                        g.addedge(calc2(i, j), calc2(dx, dy), 1);
                    }
                }
            } else {
                g.addedge(calc2(i, j), n * n + n + 1, 1);
            }
        }
    }
    g.dinic();
    vector<bool> vis(n * n + n + 1, 0);
    queue<int> q;
    q.push(0);
    vis[0] = 1;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int i = g.head[u]; ~i; i = g.edges[i].nxt) {
            if (g.edges[i].cap > g.edges[i].flow && !vis[g.edges[i].v]) {
                vis[g.edges[i].v] = 1;
                q.push(g.edges[i].v);
            }
        }
    }
    vector<string> ans(n + 1, string(n + 1, '.'));
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            if (s[i][j] == '#') {
                ans[i][j] = '#';
                continue;
            }
            if (!calc1(i, j)) {
                if (vis[calc2(i, j)]) {
                    ans[i][j] = 'o'; 
                } else {
                    ans[i][j] = '.';
                }
            } else {
                if (!vis[calc2(i, j)]) {
                    ans[i][j] = 'o';
                } else {
                    ans[i][j] = '.';
                }
            }
        }
    }
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            cout << ans[i][j];
        }
        cout << '\n';
    }
    return 0;
}
```

---

### 题解 5：AtCoder-abc445_g Knight Placement 题解

- 作者：ReLU（UID 922019）
- 发布时间：2026-02-17 16:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gkm9sm6p

## 题外话
场上由于不会二分图最大独立集痛失 AK，qwq。
## Solution
首先尝试图论建模，如果两个空格子可以互相攻击就连一条无向边。此时问题转化成图上最大独立集。

对于一般图，最大独立集是 NP-Hard 的，但对于二分图有多项式时间算法。玩玩样例，大胆猜测图是二分图。

下面证明该性质。显然 $a,b$ 可以都先除以 $\gcd(a,b)$。此时如果 $a+b$ 是奇数则按照 $i+j$ 的奇偶性给格子染色。否则 $a,b$ 均为奇数，按照 $i$ 的奇偶性染色即可。

然后跑出二分图最大独立集并输出方案即可。关于二分图最大独立集的求法，需要多步转化：

1. 二分图最大独立集 $\to$ 最小顶点覆盖的补集。
2. 加入源汇点 $s,t$。$s$ 向左部点连权为 $1$ 的有向边，左部点向右部点连权为 $+\infty$ 的边，右部点向 $t$ 连权为 $1$ 的边。则最小顶点覆盖转化成最小割。
3. 应用最大流最小割定理，转化成最大流。

对于输出方案，一个点在最大独立集中当且仅当连接它和 $s/t$ 的边不在最小割中。
## Code
直接手写了 ISAP。
```cpp
#include <bits/stdc++.h>
#define rep(i,a,b) for(int i(a);i<b;++i)
#define rept(i,a,b) for(int i(a);i<=b;++i)
#define eb emplace_back
#define fi first
#define se second
using namespace std;
constexpr int N=301,M=N*N,INF=1e9;
struct Edge{
    int v,w,nxt;
}e[M*8];
int n,m,cnt=1,a,b,s,t,val;
int f[M],hd[M],cur[M],dis[M],gap[M],id[N][N];
pair<int,int> pos[M];
char c[N][N],ans[N][N];
bool vis[M];
vector<int> g[M];
inline void add1(int s,int i,int j){
    if(i<1||i>n||j<1||j>n||c[i][j]=='#') return;
    g[s].eb(id[i][j]);
}
inline void add2(int u,int v,int w){
    e[++cnt]={v,w,hd[u]},hd[u]=cnt;
    e[++cnt]={u,0,hd[v]},hd[v]=cnt;
}
void dfs(int u){
    if(f[u]==1) add2(s,u,1);
    else add2(u,t,1);
    for(int v:g[u]){
        if(f[u]==1) add2(u,v,INF);
        if(f[v]) continue;
        f[v]=3-f[u];
        dfs(v);
    }
}
void solve(int u){
    vis[u]=true;
    for(int i=hd[u];i;i=e[i].nxt){
        if(!vis[e[i].v]&&e[i].w) solve(e[i].v);
    }
}
void bfs(){
    queue<int> q;
    q.push(t);
    dis[t]=1;
    while(!q.empty()){
        int u=q.front();q.pop();
        ++gap[dis[u]];
        for(int i=hd[u];i;i=e[i].nxt){
            int v=e[i].v;
            if(e[i^1].w&&!dis[v]){
                q.push(v),dis[v]=dis[u]+1;
            }
        }
    }
}
int dfs(int u,int flow){
    if(u==t||!flow) return flow;
    int used=0,d;
    for(int &i=cur[u];i;i=e[i].nxt){
        int v=e[i].v;
        if(e[i].w&&dis[v]+1==dis[u]){
            d=dfs(v,min(flow-used,e[i].w));
            if(d){
                e[i].w-=d,e[i^1].w+=d,used+=d;
                if(used==flow) return used;
            }
        }
    }
    --gap[dis[u]];
    if(!gap[dis[u]]) dis[s]=m+1;
    ++dis[u],++gap[dis[u]];
    return used;
}
signed main(){
    scanf("%d%d%d",&n,&a,&b);
    rept(i,1,n){
        scanf("%s",c[i]+1);
        rept(j,1,n){
            if(c[i][j]=='.') id[i][j]=++m,pos[m]={i,j},ans[i][j]='o';
            else ans[i][j]='#';
        }
    }
    s=++m,t=++m;
    rept(i,1,n){
        rept(j,1,n){
            if(c[i][j]=='#') continue;
            add1(id[i][j],i+a,j+b),add1(id[i][j],i-a,j+b),add1(id[i][j],i+a,j-b),add1(id[i][j],i-a,j-b);
            add1(id[i][j],i+b,j+a),add1(id[i][j],i-b,j+a),add1(id[i][j],i+b,j-a),add1(id[i][j],i-b,j-a);
        }
    }
    rept(i,1,m-2) if(!f[i]) f[i]=1,dfs(i);
    bfs();
    while(dis[s]<=m){
        memcpy(cur+1,hd+1,sizeof(int)*m);
        val+=dfs(s,INF);
    }
    solve(s);
    for(int i=hd[s];i;i=e[i].nxt){
        int v=e[i].v;
        if(vis[s]^vis[v]) ans[pos[v].fi][pos[v].se]='.';
    }
    for(int i=hd[t];i;i=e[i].nxt){
        int v=e[i].v;
        if(vis[t]^vis[v]) ans[pos[v].fi][pos[v].se]='.';
    }
    rept(i,1,n) printf("%s\n",ans[i]+1);
    return 0;
}
```

---

### 题解 6：abc445g

- 作者：Liyunze123（UID 816821）
- 发布时间：2026-02-16 09:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gjzst1y2

考虑建二分图转化为网络流求最大独立集问题。

通过残量网络可以求出构造方案：在左边且源点能到或者在右边且源点不能到的点为合法点。

问题转变为如何构造二分图。

设 $a=c \times 2^k,b=d \times 2^k$，其中 $c,d$ 至少有一个为奇数。

若 $c+d$ 为奇数，则按照 $\lceil \frac{c}{2^k} \rceil+\lceil \frac{d}{2^k} \rceil$ 的奇偶性分组，否则按照 $\lceil \frac{c}{2^k} \rceil$ 的奇偶性分组。

思路很简单，网络流写对写好还是有一些难度的。

上代码：
```
#include<bits/stdc++.h>
using namespace std;
int n,a,b,k,e[2000010],ne[2000010],q[2000010],h[90010],h2[90010],idx,d[90010],S,T;
bool v[90010],st[310][310];
char s[310][310];
int id(int a,int b){return (a-1)*n+b;}
void add(int a,int b,int c){e[idx]=b,q[idx]=c,ne[idx]=h[a],h[a]=idx++;}
queue<int>Q;
bool bfs(){
	memset(d,0,sizeof(d));
	while(Q.size())Q.pop();
	Q.push(S),d[S]=1,h2[S]=h[S];
	while(Q.size()){
		int k=Q.front();Q.pop();
		for(int w=h[k];~w;w=ne[w]){
			int v=e[w];
			if(!d[v]&&q[w]>0){
				d[v]=d[k]+1;Q.push(v),h2[e[w]]=h[e[w]];
				if(v==T)return 1;
			}
		}
	}
	return 0;
}
int dfs(int i,int sum){
	if(i==T)return sum;
	int ans=0;
	for(int w=h2[i];~w&&sum;w=ne[w]){
		h2[i]=w;
		if(q[w]>0&&d[e[w]]==d[i]+1){
			int k=dfs(e[w],min(sum,q[w]));
			if(!k)d[e[w]]=0;
			q[w]-=k,q[w^1]+=k,ans+=k,sum-=k;
		}
	}
	return ans;
}
void DFS(int i){
	v[i]=1;
	for(int w=h[i];~w;w=ne[w])if(q[w]>0&&!v[e[w]])DFS(e[w]);
}
int main(){
	memset(h,-1,sizeof(h)),memset(h2,-1,sizeof(h2));
	scanf("%d%d%d",&n,&a,&b),k=1,S=n*n+1,T=n*n+2;
	int c[8][2]={-a,-b,-b,-a,-a,b,b,-a,a,-b,-b,a,a,b,b,a};
	while(a%2==0&&b%2==0)a/=2,b/=2,k*=2;
	if((a+b)%2)for(int w=1;w<=n;w++)for(int x=1;x<=n;x++)st[w][x]=((w+k-1)/k+(x+k-1)/k)%2;
	else for(int w=1;w<=n;w++)for(int x=1;x<=n;x++)st[w][x]=((w+k-1)/k)%2;
	for(int w=1;w<=n;w++)for(int x=1;x<=n;x++)
		if(st[w][x])add(S,id(w,x),1),add(id(w,x),S,0);
		else add(id(w,x),T,1),add(T,id(w,x),0);
	for(int w=1;w<=n;w++)scanf("%s",s[w]+1);
	for(int w=1;w<=n;w++)for(int x=1;x<=n;x++)if(s[w][x]!='#')for(int y=0;y<8;y++){
		int i=w+c[y][0],j=x+c[y][1];
		if(i<1||i>n||j<1||j>n||s[i][j]=='#')continue;
		int A=id(w,x),B=id(i,j);
		if(st[w][x])add(A,B,1),add(B,A,0);
		else add(B,A,1),add(A,B,0);
	}
	while(bfs())dfs(S,2e9);
	h2[S]=h[S];
	DFS(S);
	for(int w=1;w<=n;w++,printf("\n"))for(int x=1;x<=n;x++)if(s[w][x]=='#')printf("#");
		else if(st[w][x]&&v[id(w,x)]||!st[w][x]&&!v[id(w,x)])printf("o");
		else printf(".");
	return 0;
}
```

---

### 题解 7：ABC_445_G题解

- 作者：Augustus_Deception（UID 1408853）
- 发布时间：2026-02-14 22:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yj3o17m5

### 前言

蒟蒻第一次切 G，写篇题解庆祝一下。

### 正文

这道题其实就是一个最大独立集问题。每个棋子会禁止周围 8 个特定方向的格子放棋，我们将所有空地视为节点，冲突关系连边，就得到一个图。由于图是二分图（可以通过染色验证），我们可以用二分图匹配来求解：最大独立集 = 总点数 – 最小点覆盖，而最小点覆盖等于最大匹配。因此，先染色分左右部，然后跑最大匹配，再通过交替路找出最小点覆盖，剩下的点就是可以放棋子的位置。最后按格式输出即可。

补充一些证明，帮助大家理解一下。

#### 为什么是二分图？

这需要证明冲突图里不存在奇环。我们把棋盘黑白染色：格子 $(i, j)$ 的颜色是 $(i + j) \bmod 2$。每次合法移动是 $(\pm A, \pm B)$ 或 $(\pm B, \pm A)$，不难发现一次移动会改变 $i + j$ 的奇偶性（因为移动步长 $A + B$ 的奇偶性决定了奇偶性翻转）。所以冲突边只会连接不同颜色的格子，图自然是二分图。

#### 定理转化

在二分图中，我们有 König 定理：**最小点覆盖的大小等于最大匹配的大小**。而最大独立集 = 总点数 – 最小点覆盖。所以最大独立集大小 = 总点数 – 最大匹配数。这正是我们要求的最多棋子数。

#### 如何构造？

光知道个数还不够，还得输出一种摆法。我们先用 HK 或匈牙利求出最大匹配，然后从所有**未匹配的左部点**出发，沿着“非匹配边 $\to$ 右部 $\to$ 匹配边 $\to$ 左部 ……” 走 BFS（这就是交替路）。根据定理，**最小点覆盖** = (左部中没被访问到的点) $\cup$ (右部中被访问到的点)。那么它的补集就是最大独立集 = (左部中被访问到的点) $\cup$ (右部中没被访问到的点)。代码里 `visL` 和 `visR` 就是标记了能否走到，最后输出的时候按照这个规则判断是放 `o` 还是 `.` 就行了。

这样我们就得到了一组满足条件的最大棋子摆放。

### AC code

赛时代码写成 shi 山了，但是还是放在这里作为参考吧。

[**AC code**](https://atcoder.jp/contests/abc445/submissions/73321479)

---

### 题解 8：题解：AT_abc445_g [ABC445G] Knight Placement

- 作者：Tomle（UID 942161）
- 发布时间：2026-02-16 11:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pe63sjaf

考虑对矛盾关系建图，则答案为图的最大独立集。

对于一般图这个问题是 NPC，所以大胆猜测图是二分图。

证明的话就是证明没有奇环，也就是一个点不能跳奇数次回到原点。

首先 $a,b$ 都除以 $\gcd(a,b)$ 对这个证明是不是一般性的，然后分类讨论：

- $a,b$ 奇偶性不同的时候，跳奇数次后与原点的曼哈顿距离一定是奇数，不能回到原点。
- $a,b$ 奇偶性相同的时候，由于互质，只用同为奇数，此时跳奇数次与原点的横纵坐标差都是奇数，也不能回到原点。

二分图的最大独立集就可做了，先用网络流求出最大匹配，沿交替路遍历求出最大独立集，这里不展开说，详细内容见 oiwiki。

```cpp
int n, a, b;
char S[305][305];
vi G[N];
int col[N];
int s, t;

int id(int a, int b) { return (a - 1) * n + b; }
void adck(int a, int b, int c, int d) {
    if (c <= 0 || c > n || d <= 0 || d > n) return;
    if (S[a][b] == '#' || S[c][d] == '#') return;
    G[id(a, b)].pb(id(c, d)), G[id(c, d)].pb(id(a, b));
}
void dfs(int x) {
    for (auto v : G[x]) {
        if (col[v] == -1) {
            col[v] = col[x] ^ 1;
            dfs(v);
        }
    }
}

int et, H[N], W[N], dis[N];
struct ed { int v, w, nxt; } e[N];
int vis[N], mat[N];
vi nt[N];

inline void add(int u, int v, int w) {
    e[et] = {v, w, H[u]}, H[u] = et++;
    e[et] = {u, 0, H[v]}, H[v] = et++;
}
int bfs() {
    memset(dis, -1, sizeof(dis));
    dis[s] = 0;
    queue <int> q; q.push(s);
    while (q.size()) {
        int u = q.front(); q.pop();
        for (int i = H[u]; ~i; i = e[i].nxt) {
            int v = e[i].v, w = e[i].w;
            if (dis[v] == -1 && w) dis[v] = dis[u] + 1, q.push(v);
        }
    }
    return dis[t] != -1;
}
int dfs(int u, int f) {
    if (u == t) return f;
    for (int &i = W[u]; ~i; i = e[i].nxt) {
        int v = e[i].v, w = e[i].w;
        if (dis[v] == dis[u] + 1 && w) {
            int R = dfs(v, min(f, w));
            if (!R) continue;
            e[i].w -= R, e[i ^ 1].w += R;
            return R;
        }
    }
    return 0;
}
int dinic() {
    int R = 0, tmp;
    while (bfs()) {
        memcpy(W, H, sizeof(W));
        while (tmp = dfs(s, 1e18)) R += tmp;
    }
    return R;
}
void dfss(int u) {
    if (vis[u]) return;
    vis[u] = 1;
    if (!col[u]) {
        for (auto v : G[u]) if (v != mat[u]) dfss(v);
    } else {
        if (mat[u]) dfss(mat[u]);
    }
}
void solve() {
    cin >> n >> a >> b;
    rep(i, 1, n) {
        cin >> S[i];
        per(j, n, 1) S[i][j] = S[i][j - 1];
    }
    rep(i, 1, n) {
        rep(j, 1, n) {
            adck(i, j, i + a, j + b);
            adck(i, j, i + b, j + a);
            adck(i, j, i + a, j - b);
            adck(i, j, i + b, j - a);
        }
    }
    memset(col, -1, sizeof(col));
    int c = 0;
    rep(i, 1, n) {
        rep(j, 1, n) {
            c += S[i][j] == '.';
            if(S[i][j] == '.' && col[id(i, j)] == -1) col[id(i, j)] = 0, dfs(id(i, j));
        }
    }
    memset(H, -1, sizeof(H));
    s = 0, t = n * n + 1;
    rep(i, 1, n * n) {
        if (col[i] == 0) {
            add(s, i, 1);
            for (auto v : G[i]) add(i, v, 1);
        } else if (col[i] == 1) add(i, t, 1);
    }
    dinic();
    rep(i, 1, n) {
        rep(j, 1, n) {
            if (col[id(i, j)] == 0) {
                int u = id(i, j);
                for (int i = H[u]; ~i; i = e[i].nxt) {
                    int v = e[i].v;
                    if (1 <= v && v <= n * n && !e[i].w) {
                        mat[v] = u, mat[u] = v;
                    }
                }
            }
        }
    }
    rep(i, 1, n * n) if (!col[i] && !mat[i]) dfss(i);
    rep(i, 1, n) {
        rep(j, 1, n) {
            if (S[i][j] == '#') cout << '#';
            else if (col[id(i, j)] == 0 && vis[id(i, j)] || col[id(i, j)] == 1 && !vis[id(i, j)]) cout << 'o';
            else cout << '.';
        }
        cout << endl;
    }
}
signed main() {
    int T = 1;
    if (0) rd(T);
    while (T--) solve();
}
```

---

