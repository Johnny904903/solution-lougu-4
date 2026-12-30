# CF29E Quarrel

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF29E

## 题目描述

朋友 Alex 和 Bob 住在 Bertown 小镇。在这个小镇上有 $n$ 个路口，其中有一些通过等长的双向道路相连。Bob 住在编号为 $1$ 的路口的房子里，而 Alex 住在编号为 $n$ 的路口的房子里。

有一天，Alex 和 Bob 大吵一架，他们拒绝再见面。碰巧今天 Bob 需要从他家到编号为 $n$ 的路口，而 Alex 需要从他家到编号为 $1$ 的路口。他们不想在任何路口碰面，但在逆向通过同一条道路时，可以在路中间相遇。作为他们的共同朋友，他们请你帮忙解决这个难题。

请为 Alex 和 Bob 各自找到一条长度相等的路线，使他们遵循这些路线且始终不会同时出现在同一个路口。他们允许在相向通过同一条道路时在路中间“擦肩而过”（见样例 1）。在所有可能的路线中，请选择使经过道路数最少的一组。直到两人都到达目的地之前，任何一个人都不能停留不动。

他们以相同速度同步移动，也就是说，可能当一个人到达某个路口时，另一个人正好离开该路口。例如，Alex 可以从路口 $1$ 走到路口 $2$ 的同时，Bob 从路口 $2$ 走到路口 $3$。

如果不存在满足要求的路线，你的程序应输出 $-1$。

## 输入格式

第一行包含两个整数 $n$ 和 $m$（$2 \le n \le 500,\,1 \le m \le 10000$）—— 路口的数量和道路的数量。接下来的 $m$ 行中的每一行包含两个整数，表示一条连接两个路口的道路。保证没有道路连接同一个路口，也没有两条道路连接同一对路口。

## 输出格式

如果不存在满足要求的路线，输出 $-1$。否则，第一行输出一个整数 $k$，即最短路线的长度（路线长度为经过的道路数）。第二行输出 $k+1$ 个整数，表示 Bob 的路线，即他经过的 $k+1$ 个路口编号。第三行同样格式输出 Alex 的路线。如果有多种最优方案，输出任意一种均可。

## 样例

### 样例输入 #1

```text
2 1
1 2
```

### 样例输出 #1

```text
1
1 2 
2 1 
```

### 样例输入 #2

```text
7 5
1 2
2 7
7 6
2 3
3 4
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
7 6
1 2
2 7
7 6
2 3
3 4
1 5
```

### 样例输出 #3

```text
6
1 2 3 4 3 2 7 
7 6 7 2 1 5 1 
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解 CF29E 【Quarrel】

- 作者：dqxsgz2016（UID 87799）
- 发布时间：2020-10-30 06:11
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/takpljre

前置算法:bfs

注:不可以不看暴力。

## 暴力$O(n^{4})$
设$f[i][j]$为Alice在$i$点,Bob在$j$点时**最小移动次数**。

$f[i][j]=min\{f[i.v][j.v]\}(i.v!=j.v)+1$($i.v$表示与$i$相邻的点)。

实现方法:将$f[i][j]$想象成一个**结点**,每一个转移$f[i.v][j.v]\text{与}f[i][j]$连一条权值为$1$的边。

由于边权为$1$,所以**bfs**跑最短路就可以了。

至于bfs记录路径,记录下转移过来的结点fa就可以了。具体见正解代码,与暴力的记录路径是一样的。

## 正解$O(n^{3})$

将两人同时走一步想象成Alice**先**走一步,Bob**再**走一步。

设$fa[i][j]$为Alice先走时的最小移动次数,$fb[i][j]$为Bob先走时最小移动次数。

$fa[i][j]=min\{f[i.v][j]\}+1$

$fb[i][j]=min\{fa[i][j.v]\}(i!=j.v)+1$

注:只有Bob先走时有两点不相同时的才有该限制,因为题目中有两句话:

> They are allowed to meet in the middle of the street when moving toward each other (see Sample 1).

> The guys are moving simultaneously with equal speeds, i.e. it is possible that when one of them reaches some of the crossroads, the other one leaves it. For example, Alex can move from crossroad 1 to crossroad 2 , while Bob moves from crossroad 2 to crossroad 3 .

翻译过来就是

> 可以在边的中间见面(见样例1)

> 其中一个到达某些十字路口时,另一个可能离开。比如Alice在1,Bob在2,那么Alice可以移动到2,Bob移动到3。

所以Alice可以先走到Bob所在的点。然后Bob再走到其它点。

```cpp
#include<iostream>
using namespace std;
struct NOI2020_chaoxianshishu{
	int v,next;
}_[1000005];
int head[1000005],tot=1;
void add(int u,int v){
	_[tot].v=v;
	_[tot].next=head[u];
	head[u]=tot;
	tot++;
}
struct IOI2020_lianjieqingtianshu{
	int va,vb,dis,fa; //a表示alex,b表示bob,dis表示距离,fa表示转移过来的状态。 
	bool firsta; //alex是否先走。 
}list[1000005];
int l=0,r=1;
bool markb[1005][1005],marka[1005][1005];
int kkksc03a[1005],kkksc03b[1005];
int main(){
	int n,m,i,j,k,A,B;
	cin>>n>>m;
	list[0].va=1;
	list[0].vb=n;
	list[0].dis=0;
	list[0].firsta=1;
	list[0].fa=-1; //没有转移边。
	marka[1][n]=1;
	for(i=0;i<m;i++){
		scanf("%d %d",&A,&B);
		add(A,B);
		add(B,A);
	}
	tot=0;
	while(l<r){
		if(list[l].firsta&&(list[l].va==n)&&(list[l].vb==1)){
			cout<<(list[l].dis>>1)<<endl; //由于是Alice先走Bob再走,所以边权变成了2。就要除以2。
			for(i=l;i>=0;i=list[i].fa){
				if(list[i].firsta){ //注意:Bob先走转移过来的结点才会是Alice先走,这时才是最终状态。
					kkksc03a[tot]=list[i].va;
					kkksc03b[tot]=list[i].vb;
					tot++;
				}
			}
			for(i=tot-1;i>=0;i--){ //由于我们是从终点记录到起点,有2种解决方案:①倒序输出。②先输出Bob再输出Alice。这里用的是①。
				cout<<kkksc03a[i]<<" ";
			}
			cout<<endl;
			for(i=tot-1;i>=0;i--){
				cout<<kkksc03b[i]<<" ";
			}
			cout<<endl;
			return 0;
		}
		if(list[l].firsta){
			for(i=head[list[l].va];i;i=_[i].next){
				if(!marka[_[i].v][list[l].vb]){
					marka[_[i].v][list[l].vb]=1;
					list[r].dis=list[l].dis+1;
					list[r].va=_[i].v;
					list[r].vb=list[l].vb;
					list[r].firsta=0; //下一个就该Alice走了。
					list[r].fa=l;
					r++;
				}
			}
		}else{
			for(i=head[list[l].vb];i;i=_[i].next){
				if(!markb[list[l].va][_[i].v]&&_[i].v!=list[l].va){
					markb[list[l].va][_[i].v]=1;
					list[r].dis=list[l].dis+1;
					list[r].va=list[l].va;
					list[r].vb=_[i].v;
					list[r].firsta=1;
					list[r].fa=l;
					r++;
				}
			}
		}
		l++;
	}
	cout<<-1;
	return 0;
}
```

---

### 题解 2：题解：CF29E Quarrel

- 作者：vector_returning（UID 507348）
- 发布时间：2026-08-26 17:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qknzkwub

设 $f_{i,j}$ 表示 Alex 走到 $i$，Bob 走到 $j$ 的最短路径。  

如果枚举双方的下一个点，复杂度就爆炸了，不过可以分步转移，先转移 Alex 的决策，再转移 Bob 的决策。  

设中间状态 $g_{i,j}$ 表示 Alex 多走了一步走到了 $i$，目前轮到 $j$ 走，此时的最短路。  

做完了。

---

### 题解 3：【题解】CF29E

- 作者：C6H14（UID 128433）
- 发布时间：2021-10-11 20:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d5f08nu7

## 一点废话

[题目传送门](https://www.luogu.com.cn/problem/CF29E)

[My blog](https://www.luogu.com.cn/blog/128433/#)

看到最短路标签自信写了个Dijkstra，写到一半发现假掉了……

~~针不戳~~

## 思路

**前置知识：BFS求最短路。**

### 假掉的最短路算法

按照题意，假如从 $1$ 号十字路口到 $n$ 号十字路口的最短路长度为奇数，那么就是答案，因为此时两人相遇时必定在街道中央相遇。

~~这两人什么神奇的视力。~~

但是当最短路长度为偶数时就暴毙了……因为可以让一个人在某两个位置消磨时光，等另一个人走过去后才出来（如样例3），这就不是从 $1$ 号十字路口到 $n$ 号十字路口的最短路了。

### 正解

> 首先，我们打个暴力；加点剪枝；加个记忆化，A了！——[crxis](https://www.luogu.com.cn/user/14512)

辺权为 $1$，可以考虑用BFS求最短路。

但是直接搜时间复杂度太高，所以剪一下枝：

用 $f[x][y][0/1]$ 记录Alice在 $x$，Bob在 $y$，当前轮到Alice/Bob走的状态是否搜索过，假如 $f[x][y][0/1]$ 不为 $0$，就不用搜了。

显然 $1 \leqslant x,y \leqslant n$，每个 $(x,y)$ 最多遍历一次，每次遍历到搜边时又最多遍历n条边（去重边的话），那么时间复杂度最大是 $O(n^3)$。

再看一眼题目，发现要输出路径……

可以直接拿 $f[x][y][0/1]$ 记录是从哪一个状态搜索过来的，节省空间。

## 代码

```cpp
struct edge
{
	int u,v,n;
} e[20005];
int n,m,h[505],l,st[100005],f[505][505][2];//f用于记录从哪个状态过来
queue<int> qx,qy,q;//qx记录Alice的位置，qy记录Bob的位置，q同时记录步数和轮到谁走了
inline void add(int u,int v)//链式前向星加边
{
	e[++l].u=u,e[l].v=v;
	e[l].n=h[u],h[u]=l;
}
int main()
{
	n=read(),m=read();
	for (int i=1;i<=m;++i)
	{
		int u=read(),v=read();
		add(u,v),add(v,u);
	}
	qx.push(1);
	qy.push(n);
	q.push(1);
	f[1][n][1]=-1;
	while (!q.empty())//t存储当前轮到谁走了，s存储步数
	{
		int x=qx.front(),y=qy.front(),t=q.front()&1,s=q.front()>>1,v;
		if (x==n && y==1 && t==1)
		{
			write(s,'\n');
			int tx=n,ty=1,i=1;
			write(1,' ');
			while (tx>0 && ty>0)
			{
				if (i)
					st[++st[0]]=tx,ty=f[tx][ty][i];//st存储Bob的路径
				else
					write(ty,' '),tx=f[tx][ty][i];
				i^=1;
			}
			putchar('\n');
			for (int i=1;i<=st[0];++i)
				write(st[i],' ');
			return 0;
		}
		qx.pop(),qy.pop(),q.pop();
		if (t)
		{
			for (int b=h[x];b;b=e[b].n)//Alice走
			{
				v=e[b].v;
				if (f[v][y][t^1])
					continue;
				qx.push(v);
				qy.push(y);
				q.push(s<<1|(t^1));
				f[v][y][0]=x;
			}
		}
		else
		{
			for (int b=h[y];b;b=e[b].n)//Bob走
			{
				v=e[b].v;
				if (f[x][v][t^1] || x==v)
					continue;
				qx.push(x);
				qy.push(v);
				q.push((s+1)<<1|(t^1));
				f[x][v][1]=y;
			}
		}
	}
	write(-1);
	return 0;
}
}
```

---

