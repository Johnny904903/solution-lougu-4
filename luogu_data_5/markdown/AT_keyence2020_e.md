# AT_keyence2020_e Bichromization

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_keyence2020_e

## 题目描述

有一个包含 $N$ 个顶点和 $M$ 条边的连通无向图。第 $i$ 条边（$1 \leq i \leq M$）连接顶点 $U_i$ 和顶点 $V_i$，且为双向边。此外，给定 $N$ 个整数 $D_1, D_2, \ldots, D_N$。

请判断是否存在一种方案，可以为该图的每个顶点分配白色或黑色，并为每条边分配一个 $1$ 到 $10^9$ 之间的整数权值，使得满足以下条件。如果存在，请给出一种满足条件的分配方案。

- 被分配为白色和黑色的顶点都至少有一个。
- 对于每个顶点 $v$（$1 \leq v \leq N$），满足以下条件：
  - 从顶点 $v$ 出发，经过若干条边，移动到一个与 $v$ 分配颜色不同的顶点时，所需的最小总代价恰好为 $D_v$。

其中，图上的移动代价指的是经过的所有边的权值之和。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$ $D_1$ $D_2$ $\ldots$ $D_N$ $U_1$ $V_1$ $U_2$ $V_2$ $\vdots$ $U_M$ $V_M$

## 输出格式

如果无法分配，输出一行 `-1`。

如果可以分配，输出一种分配方案，格式如下：

> $S$  
> $C_1$  
> $C_2$  
> $\vdots$  
> $C_M$

其中：

- 第 $1$ 行的 $S$ 是一个长度为 $N$ 的字符串，第 $i$ 个字符（$1 \leq i \leq N$）为 `W` 表示顶点 $i$ 分配为白色，为 `B` 表示分配为黑色。
- 第 $i+1$ 行（$1 \leq i \leq M$）的 $C_i$ 表示第 $i$ 条边分配的权值（输出为整数）。

## 样例

### 样例输入 #1

```text
5 5
3 4 3 5 7
1 2
1 3
3 2
4 2
4 5
```

### 样例输出 #1

```text
BWWBB
4
3
1
5
2
```

### 样例输入 #2

```text
5 7
1 2 3 4 5
1 2
1 3
1 4
2 3
2 5
3 5
4 5
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
4 6
1 1 1 1
1 2
1 3
1 4
2 3
2 4
3 4
```

### 样例输出 #3

```text
BBBW
1
1
1
2
1
1
```

## 提示

## 限制条件

- $2 \leq N \leq 100\,000$
- $1 \leq M \leq 200\,000$
- $1 \leq D_i \leq 10^9$
- $1 \leq U_i, V_i \leq N$
- 给定的图是连通的，不包含自环和重边。
- 所有输入值均为整数。

## 样例解释 1

如输出样例所示进行颜色和权值分配时，例如从顶点 $5$ 出发，经过顶点 $4$ 再到顶点 $2$，可以到达一个与顶点 $5$ 颜色不同的顶点，此时总代价为 $7$，满足条件。对其他顶点也可以验证满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：AT5751 Solution

- 作者：Natori（UID 545529）
- 发布时间：2022-04-11 13:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/yeejpfr2

个人感觉这道构造题比较有意思。

# 分析

既然是构造题，就先考虑构造方案。

题目中提到**最短路**，分析这个关键词，发现对于原图，一定存在一个**最短路森林**，因此能用这个最短路森林来满足题目中所给的限制，不在最短路森林中的边可以将边权直接设为题中的边权上限 $10^9$，也就是 $+ \infty$。

考虑用父亲表示法存储这个最短路森林。

那么对于原图中的一条边 $(u,v)$：

- 如果 $D[u]=D[v]$，并且有一个点尚未被染色，那么我们就让这两个点的颜色互不相同，并让这条边的边权等于 $D[u]$。

- 否则，如果 $D[u]>D[v]$，并让 $v$ 做 $u$ 的父亲，并让 $u$、$v$ 同色，边权设为 $D[u]-D[v]$。当然，若 $D[u]<D[v]$，直接交换 $u$、$v$ 即可。

当然点的颜色可以用 $1$ 和 $-1$ 来表示```白```和```黑```，这个不必赘述。

不难发现如果最后所有的点都有颜色，那么这一定是一组合法的方案，否则一定不存在合法方案。

# 代码

## 变量解释

- $n$、$m$、$D$ 题中变量

- $p_i$ 用于排序后顺序处理的数组，见代码

- $fa_i$ 点 $i$ 在最短路森林中的父亲（最短路森林使用父亲表示法）

- $color_i$ 原图中点 $i$ 被染上的颜色，只有 $1$、$-1$ 两个值

- $edgeid_i$ 用于存储边与点的关联，具体见代码

- $w_i$ 边 $i$ 的边权

## code

```cpp
#include<cstdio>
#include<algorithm>
using namespace std;
inline int read(){
	int f=1,x=0;
	char c=getchar();
	while(c<'0'||c>'9') {
		if(c=='-')f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9') {
		x=x*10+c-'0';
		c=getchar();
	}
	return f*x;
}
inline void write(int x){
	if(x<0)x=-x,putchar('-');
	if(x>9)write(x/10);
	putchar(x%10+'0');
}
inline void swap(int &x,int &y){
	x^=y^=x^=y;
}
const int N=1e5+10,M=2e5+10;
int n,m,D[N];
int p[N],fa[N],color[N];
int edge_id[N],w[M];
bool cmp(int x,int y){
	return D[x]<D[y];
}
int main(){
	n=read(),m=read();
	for(int i=1;i<=n;i++){
		p[i]=i;
		D[i]=read();
	}
	sort(p+1,p+1+n,cmp);
	for(int i=1,u,v;i<=m;i++){
		u=read(),v=read();
		if(D[u]==D[v]){
			if(!color[u]&&!color[v])
				color[u]=1;
			if(!color[u])
				color[u]=-color[v];
			if(!color[v])
				color[v]=-color[u];
			if(color[u]==-color[v])
				w[i]=D[u];
		}
		else{
			if(D[u]<D[v])
				swap(u,v);
			fa[u]=v;
			edge_id[u]=i;
		}
	}
	for(int i=1,x;i<=n;i++){
		x=p[i];
		if(!color[x]){
			if(!fa[x]){
				printf("-1");
				return 0;
			}
			color[x]=color[fa[x]];
			w[edge_id[x]]=D[x]-D[fa[x]];
		}
	}
	for(int i=1;i<=n;i++)
		putchar(color[i]==1?'B':'W');
	for(int i=1;i<=m;i++)
		putchar('\n'),write(w[i]?w[i]:1e9);
	return 0;
}
```

添加了对变量的解释，希望能对大家有帮助$\text{qwq}$

---

### 题解 2：题解：AT_keyence2020_e Bichromization

- 作者：WaterM（UID 943083）
- 发布时间：2026-05-03 23:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q5eh99pi

搞笑题。

那首先我想不明白她 checker 怎么写啊。

因为想不明白，所以考虑我 $d_u$ 只通过走一条边实现。

注意到我可以在 $u$ 的邻居中，找到一个 $d_v\le d_u$ 的，然后使得 $u, v$ 异色，连权值为 $d_u$ 的边。连一条就够了。

剩下来没动过的边赋为 $10^9$ 就行。

那这个构造是充要的，因为如果一个点 $u$ 的所有邻居都有 $d_v>d_u$，那么我若令 $u, v$ 异色，边权赋为 $d_u$，那 $v$ 就会选择这条边，从而爆掉 $d_v$。

如果 $u$ 及其邻居都同色，那我 $u$ 想出去一定经过邻居，然后 $d_u$ 不应该比 $d_v$ 小。然后就爆干净了。

时间复杂度 $O(n)$。

稍微注意一下赋颜色的细节。

---

### 题解 3：题解 AT5751 【Bichromization】

- 作者：谁是鸽王（UID 113460）
- 发布时间：2020-03-09 21:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lrz8ogd4

## 【题解】Bichromization(构造)

[咕咕咕](https://www.luogu.com.cn/problem/AT5751)

删边操作直接令其=1e9就好了，图的构造肯定先想想直接构造成树怎么做，我们直接令需要满足$D_i$的条件的那些最短路就=一条边。那么直接弄出一颗WB相间的森林即可，并且令父边=$D_i$。

但是每棵树的根节点没有父边啊！仔细思考发现，找到一个连接两个相等的$D$的并令其中一个为根即可。这样一条父边满足了两个$D_i$的条件的限制。

充分性是显然的，下证必要性

能够如上构造方案的充要条件是存在一条两端D相等的边。

这其实是两个条件，点和边。

先证最小的那条需要满足条件的路径的两端的D相同，不然一定有一个无法满足D的条件。设这条路径长度为len。

再证这条路径经过的点数=2，这也是显然的，因为如果>2，中间的一个点是无法满足条件的，因为这条路径两端是一W一B，一定有一个使得他的最短路<len，那么他永远无法满足条件。

具体实现直接bfs就好了。

```cpp
//@winlere
#include<iostream>
#include<cstdio>
#include<cstring>
#include<algorithm>
#include<queue>

using namespace std;  typedef long long ll;
inline int qr(){
	int ret=0,f=0,c=getchar();
	while(!isdigit(c)) f|=c==45,c=getchar();
	while( isdigit(c)) ret=ret*10+c-48,c=getchar();
	return f?-ret:ret;
}
const int maxn=1e5+5;
const int inf=1e9;
struct E{
	int to,nx;
}e[maxn<<2];
int head[maxn],ans[maxn<<1],usd[maxn],n,m,cnt,D[maxn];
char col[maxn];
void add(int fr, int to){
	static int cnt=1;
	e[++cnt]=(E){to,head[fr]}; head[fr]=cnt;
	e[++cnt]=(E){fr,head[to]}; head[to]=cnt;
}
queue< int > q;

int main(){
	n=qr(); m=qr();
	for(int t=1;t<=n;++t)D[t]=qr();
	for(int t=1,a,b;t<=m;++t){
		a=qr(),b=qr(),add(a,b);
		if(D[a]==D[b]&&!col[a]&&!col[b]) q.push(a),q.push(b),col[a]='W',col[b]='B',ans[t]=D[a];
	}
	while(q.size()){
		int now=q.front(); q.pop();
		for(int t=head[now];t;t=e[t].nx)
			if(!col[e[t].to]&&D[e[t].to]>=D[now])
				col[e[t].to]="WB"[col[now]=='W'],ans[t>>1]=D[e[t].to],q.push(e[t].to);
	}
	for(int t=1;t<=n;++t)
		if(col[t]==0)
			return puts("-1"),0;
	puts(col+1);
	for(int t=1;t<=m;++t)
		printf("%d\n",ans[t]?ans[t]:inf);
	return 0;
}

```

---

