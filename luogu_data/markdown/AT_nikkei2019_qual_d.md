# AT_nikkei2019_qual_d Restore the Tree

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_nikkei2019_qual_d

## 题目描述

有一棵包含 $N$ 个顶点的有根树（请参见注释）。这些顶点编号为 $1$ 到 $N$。除根以外的每个顶点，都有一条从其父节点指向它的有向边。注意，根节点不一定是顶点 $1$。

高桥君在这张图上又添加了 $M$ 条新的有向边。每条新添加的边 $u \rightarrow v$，都是从某个顶点 $u$ 指向其后代顶点 $v$。

现在给出高桥君添加边之后的 $N$ 个顶点、$N-1+M$ 条边组成的有向图。更具体地，给出 $N-1+M$ 对整数 $(A_1, B_1),\ldots,(A_{N-1+M}, B_{N-1+M})$，表示第 $i$ 条边是从顶点 $A_i$ 指向顶点 $B_i$。

请你还原出原来的有根树。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$ $A_1$ $B_1$ $\ldots$ $A_{N-1+M}$ $B_{N-1+M}$

## 输出格式

请输出 $N$ 行。第 $i$ 行输出一个整数：如果顶点 $i$ 是原树的根，则输出 `0`，否则输出顶点 $i$ 在原树中的父节点编号。

可以证明，原树是唯一确定的。

## 样例

### 样例输入 #1

```text
3 1
1 2
1 3
2 3
```

### 样例输出 #1

```text
0
1
2
```

### 样例输入 #2

```text
6 3
2 1
2 3
4 1
4 2
6 1
2 6
4 6
6 5
```

### 样例输出 #2

```text
6
4
2
0
6
2
```

## 提示

### 注释

关于“树”及相关图论术语，请参考 [Wikipedia 文章](https://ja.wikipedia.org/wiki/%E6%9C%A8_(%E6%95%B0%E5%AD%A6))。

### 约束条件

- $3 \leq N$
- $1 \leq M$
- $N + M \leq 10^5$
- $1 \leq A_i, B_i \leq N$
- $A_i \neq B_i$
- 如果 $i \neq j$，则 $(A_i, B_i) \neq (A_j, B_j)$
- 输入的图是通过在 $N$ 个顶点的有根树上，按照题目条件添加 $M$ 条边得到的。

### 样例解释 1

输入的图如下所示。  
![](https://img.atcoder.jp/nikkei2019-qual/ee05880ceecf703f656dd50bf22c573f.png)  
可以认为这是在 $1 \rightarrow 2 \rightarrow 3$ 这棵有根树上添加了一条 $1 \rightarrow 3$ 的边。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：AtCoder NIKKEI 2019-D solution

- 作者：igAC（UID 780168）
- 发布时间：2023-07-13 16:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ti7bu3m4

# $\text{Describe}$

[洛谷 link](https://www.luogu.com.cn/problem/AT_nikkei2019_qual_d)

[ATlink](https://atcoder.jp/contests/nikkei2019-qual/tasks/nikkei2019_qual_d)

简要题意：

$n$ 个节点组成了一棵有根树，后面又增加了 $m$ 条有向边。

于是就成了 $n+m-1$ 条边的有向图，输入给定这个图。

这 $m$ 条边都是从原树的一个节点连上了自己的后代。

请求出原树的结构（对于节点 $1 \sim n$ 输出每个节点的父亲，如果是根节点则输出 $0$）。

Translated by WSXZCLXS

~~麻烦管理把上面这段翻译也提交了吧，谢谢。~~

# $\text{Solution}$

简单图论题。

由于 $m$ 条边都是由深度小的向深度大的连边。

所以根节点一定是唯一没有入度的点。

接下来我们就可以进行拓扑排序。

因为先遍历的节点是深度较小的节点，所以拓扑排序删掉的最后一条入边的起点就是这个节点的父亲。

具体实现可参考代码。

# $\text{Code}$

```cpp
#include<bits/stdc++.h>
#define ll long long
#define N 100005
using namespace std;
int read(){
	int x=0,f=1,ch=getchar();
	for(;!isdigit(ch);ch=getchar()) f=(ch=='-')?-1:1;
	for(;isdigit(ch);ch=getchar()) x=(x<<3)+(x<<1)+(ch^48);
	return x*f;
}
int n,m,in[N],out[N],fa[N];
int head[N],tot;
struct Edge{
	int to,nxt;
}e[N<<1];
void add_edge(int x,int y){
	e[++tot].to=y;
	e[tot].nxt=head[x];
	head[x]=tot;
}
void topo(){
	queue<int>q;
	for(int i=1;i<=n;++i){
		if(!in[i]){
			q.push(i);
			fa[i]=0;
		}
	}
	while(!q.empty()){
		int x=q.front();q.pop();
		for(int i=head[x];i;i=e[i].nxt){
			int y=e[i].to;
			if(!(--in[y])){
				q.push(y);
				fa[y]=x;
			}
		}
	}
}
int main(){
	n=read(),m=read();
	for(int i=1;i<=n+m-1;++i){
		int x=read(),y=read();
		add_edge(x,y);
		++out[x],++in[y];
	}
	topo();
	for(int i=1;i<=n;++i) printf("%d\n",fa[i]);
	return 0;
}
```

---

### 题解 2：题解：AT_nikkei2019_qual_d Restore the Tree

- 作者：Heldivis（UID 732379）
- 发布时间：2025-01-11 13:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/thnoi859

## Restore the Tree

对于 $u_i \to v$ 的边，其实限制的就是 $d(v) = \max \{d(u_i)\} + 1$，然后通过跑拓扑就可以算出每个点的深度。

然后一个树上 $u$ 是 $v$ 的父节点的条件是 $d(v) = d(u) + 1$ 且 $v,u$ 之间连边。

于是发现 $d(v)$ 是由最大的 $d(u)+ 1$ 得到的，即拓扑中最后一个访问的 $u$，也即删掉后使 $v$ 没有入度的那个点。拓扑时记录 $p_v = u$ 即可。

```cpp
n = read(), m = read();
for (int i = 1, x, y; i < n + m; ++i)
  x = read(), y = read(), e[x].push_back(y), ++deg[y];
for (int i = 1; i <= n; ++i)
  if (!deg[i]) q.push(i);
while (q.size()) {
  int x = q.front(); q.pop();
  for (const int &y : e[x])
    if (!--deg[y]) p[y] = x, q.push(y);
}
for (int i = 1; i <= n; ++i) printf("%d\n", p[i]);
```

---

### 题解 3：AT_nikkei2019_qual_d 题解

- 作者：_Flame_（UID 542309）
- 发布时间：2023-07-23 14:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5ojwyat9

## $\text{solution}$

求原树的结构，即要求出原树上每一个点的父亲，很像一个拓扑排序的题。

考虑先找到根节点，由于每条边都是有向边，且都连上自己的后代，所以当一个点入度为零时，它一定是原树的根。

然后我们发现如果一个点 $u$ 向一个点 $v$ 连边时，$u$ 一定是 $v$ 的祖先，必定在 $v$ 之前输出，这个时候就可以进行拓扑排序了。

从根往下遍历，对于每一个点，最后一条遍历到的入边的起点为这个点的父亲，每遍历到一条边更新答案，最后输出即可。

[code](https://www.luogu.com.cn/paste/ebm48rde)

---

