# AT_soundhound2018_summer_final_d Propagating Edges

- 难度：提高+/省选−（difficulty=4）
- 标签：并查集, Kruskal 重构树, 最近公共祖先 LCA, 启发式合并
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_soundhound2018_summer_final_d

## 题目描述

给定一个有 $N$ 个顶点、$0$ 条边的无向图。请处理 $Q$ 个如下类型的查询：

- add 查询（$type = 1, u, v$）：如果 $u$ 和 $v$ 之间没有边，则在 $u$ 和 $v$ 之间添加一条边。
- complete 查询（$type = 2, u, v = 0$）：对于所有顶点对 $a, b$，如果 $u, a, b$ 三者连通，且 $a, b$ 之间没有边，则在 $a, b$ 之间添加一条边。
- check 查询（$type = 3, u, v$）：给定 $u, v$，如果 $u$ 和 $v$ 之间直接有边，则输出 `Yes`，否则输出 `No`。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $Q$  
> $type_1$ $u_1$ $v_1$  
> $type_2$ $u_2$ $v_2$  
> $\vdots$  
> $type_Q$ $u_Q$ $v_Q$

## 输出格式

对于每个 check 查询，请输出 `Yes` 或 `No`。

## 样例

### 样例输入 #1

```text
3 6
1 1 2
1 2 3
3 1 2
3 1 3
2 1 0
3 1 3
```

### 样例输出 #1

```text
Yes
No
Yes
```

### 样例输入 #2

```text
3 6
2 3 0
3 1 3
1 3 1
2 3 0
1 1 2
3 2 1
```

### 样例输出 #2

```text
No
Yes
```

### 样例输入 #3

```text
8 20
1 3 6
2 6 0
2 2 0
2 7 0
1 7 3
3 2 6
1 4 2
3 3 7
1 2 6
2 4 0
2 2 0
3 3 1
2 8 0
2 8 0
1 8 2
2 7 0
3 5 4
1 4 2
3 5 7
3 2 3
```

### 样例输出 #3

```text
No
Yes
No
No
No
Yes
```

## 提示

### 限制条件

- $2 \leq N \leq 100,\!000$
- $1 \leq Q \leq 200,\!000$
- $type_i = 1, 2, 3$
- $1 \leq u_i \leq N$
- 对于 add 和 check 查询，$1 \leq v_i \leq N$ 且 $u_i \neq v_i$
- 对于 complete 查询，$v_i = 0$
- 输入的所有值均为整数

### 样例说明 1

在第 $1$、$2$ 个查询中，分别在 $(1, 2)$、$(2, 3)$ 之间添加了边。然后，在第 $5$ 个查询中，在 $(1, 3)$ 之间添加了边。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：AT_soundhound2018_summer_final_d 解题报告

- 作者：yuchanxianqwq（UID 1011568）
- 发布时间：2026-07-15 16:04
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/drq1wcgq

## 前言

这个东西是不是比较容易。看到题面已经可以往并查集、启发式合并方面想了。

## 析

我们把一操作叫做“合并”，二操作叫做“坍缩”，完全导出子图叫做“团”。

并查集维护连通性，没的说。

然后我们解决坍缩操作。

::::error[我们考虑在并查集上戳标记]

首先只能采用启发式合并。不这样就不仅仅是编码复杂度的问题了。

这样我们会认为这题看似非常可做，但是如果戳过标记，又有新的集合并进来，需要使用时间戳，维护起来其实很炸。

::::

有没有使用隐式时间戳的方式呢？

其实有的。先挖个坑，后面再讲它为何是“隐式时间戳”方法。我们对每一个连通块维护一个不定长数组（即 `vector <int>`）。它的代表元（老老老祖宗）就是数组的头。同时，对每一个元素维护它的所属集合，其中处在的位置，它还是代表元时团的最终大小。

于是合并时就不仅启发式合并并查集，还要启发式合并不定长数组，同时对小的（被兼并的）数组中元素运维这三个辅助量。别忘了把边塞进哈希表里统计是否未经坍缩直接相连。

坍缩时就对数组头的起始团大小进行更改即可。

查询时先访问哈希表，排除不在一个团中的情况。

考虑那些点曾作为代表元（数组头）被坍缩以同时覆盖 $x$ 与 $y$。发现只可能是 $x$ 与 $y$ 或它们的祖先。于是可以暴力蹦跳，逐一考察。考察的标准是要在不定长数组中处于 $x$ 与 $y$ 的前边，且可以同时覆盖 $x$ 和 $y$ 的点。实现时不需要任何形式的 LCA，因为启发式合并时只有两棵树深度平衡才会增加 1，这伴随着树大小的翻倍，无疑是迅速的。事实上，并查集森林的最大深度为 $\log_2 n$ 级别。正确性上也没有丝毫弊病：只有 LCA 到根链上的点才可能计入答案。

这样做为什么对呢？（填坑）。我们在使用不定长数组的时候，并没有对任何操作进行延迟下放，加点、坍缩都是即时的。一个点的祖宗永远会处在集合的更前面。也就是说，集合的下标就是时间戳。

## 码

::::correct[AC]
```cpp
#include<bits/stdc++.h>
#define int long long
#define y1 qht_yjx
#define hash ZhaoAk
#define maxn 200005
#define endl "\n"
#define nullptr 0
#define I ios::sync_with_stdio (nullptr);
#define AK cin.tie (nullptr);
#define CSP cout.tie (nullptr);


using namespace std;


int lmt = 200000;


struct BCJ
{
	int fa[maxn] ,siz[maxn];
	
	void init ()
	{
		for (int i = 1 ;i <= lmt ;i ++)
			fa[i] = i ,siz[i] = 1;
		return ;
	}
	
	int find (int x)
	{
		return (fa[x] == x) ? x : find (fa[x]);
	}
	
//	void merge (int x ,int y)
//	{
//		int fx = find (x) ,fy = find (y);
//		if (fx != fy)
//			fa[fx] = fy;
//		return ;
//	}

	vector <int> jiu_zhu (int x) // 旧主，以前的代表元
	{
		vector <int> res;
		while (x != fa[x])
		{
			x = fa[x];
			res.push_back (x);
		}
		return res;
	}

} s;


map <int ,int> mp[maxn];


int n ,q;


vector <int> vec[maxn];


int dqh[maxn] ,bel[maxn] ,pos[maxn];


signed main()
{
	I AK CSP

	freopen ("internet.in" ,"r" ,stdin); // 模拟赛的文件 IO
	freopen ("internet.out" ,"w" ,stdout);

	cin >> n >> q;
	s.init ();
	for (int i = 1 ;i <= n ;i ++) // 初始化
	{
		vec[i].push_back (i);
		dqh[i] = 1;
		bel[i] = i;
		pos[i] = 0;
	}
	while (q --)
	{
		int opt ,x ,y;
		cin >> opt >> x >> y;
		if (opt == 1)
		{
			mp[x][y] = mp[y][x] = 1;
			int fx = s.find (x) ,fy = s.find (y);
			if (fx == fy)
				continue ;
			if (s.siz[fx] < s.siz[fy]) // 启发式
				swap (fx ,fy);
			for (int i = 0 ;i < vec[fy].size () ;i ++)
			{
				vec[fx].push_back (vec[fy][i]);
				bel[vec[fy][i]] = fx;
				pos[vec[fy][i]] = vec[fx].size () - 1; // 随即更新
			}
			vec[fy].clear ();
			s.fa[fy] = fx;
            s.siz[fx] += s.siz[fy];
            s.siz[fy] = 0;
		}
		if (opt == 2)
		{
			int fx = s.find (x);
			dqh[fx] = vec[fx].size (); // 只更新团大小，当前弧状物
		}
		if (opt == 3)
		{
			if (mp[x].find(y) != mp[x].end())
			{
				cout << "Yes" << endl;
				continue ;
			}
			if (s.find (x) == s.find (y))
			{
				if ((pos[x] + dqh[x] - 1 >= pos[y] && pos[y] > pos[x]) || (pos[y] + dqh[y] - 1 >= pos[x] && pos[x] > pos[y])) // 老资历，能管辖
				{
					cout << "Yes" << endl;
					continue ;
				}
				vector <int> awa = s.jiu_zhu (x);
				for (int i = 0 ;i < awa.size () ;i ++)
				{
					int AWA = awa[i];
					if (pos[AWA] + dqh[AWA] - 1 >= pos[y] && pos[AWA] + dqh[AWA] - 1 >= pos[x] && pos[AWA] < pos[y] && pos[AWA] < pos[x]) // 老祖宗，能管辖
					{
						cout << "Yes" << endl;
						goto end;
					}
				}
				vector <int> qwq = s.jiu_zhu (y);
				for (int i = 0 ;i < qwq.size () ;i ++)
				{
					int QWQ = qwq[i];
					if (pos[QWQ] + dqh[QWQ] - 1 >= pos[y] && pos[QWQ] + dqh[QWQ] - 1 >= pos[x] && pos[QWQ] < pos[y] && pos[QWQ] < pos[x])
					{
						cout << "Yes" << endl;
						goto end;
					}
				}
			}
			cout << "No" << endl;
			end:;
		}
	}

	return !!!!! ("ShZhao" && "SHzhao");
}
//Code by Lyyq.
//wage.

```
预期时间复杂度 $O(n \log n + q \log n)$。
::::

---

### 题解 2：题解：AT_soundhound2018_summer_final_d Propagating Edges

- 作者：suzhikz（UID 800499）
- 发布时间：2025-02-08 20:56
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/9uh3ifgw

观察一下，发现第二个操作就是把一个块变成完全图。

而询问要求两个点直接连边。

如果把一个块变成完全图，比较好的想法就是把这些东西用一个并查集存起来。

但是有的时候我们有边的两个点不一定能组成一个完全图。

发现这种情况两个点有边当且仅当有一操作把这两个点连起来了，于是用 map 存一下即可。

我们先用数组存边，然后二操作时在遍历这个联通快，记得弹出用过的边，这样复杂度最多就是边的个数，搜索复杂度 $O(m)$。

加上 map，复杂度是 $O(n\log_2n)$。


```cpp
#include<iostream>//Are dreams merely lost wings in the concrete jungle？
#include<algorithm>
#include<cmath>
#include<iomanip>
#include<cstdio>
#include<string>
#include<deque>
#include<stack>
#include<queue>
#include<vector>
#include<stdio.h>
#include<map>
#include<set>
#include<string.h>
#include<random>
#include<time.h>
#include<stdlib.h>
#include<bitset>
#define il inline
#define reg register
#define ll long long
#define popcount __builtin_popcount
using namespace std;
//#define int __int128
inline void read(int &n){int x=0,f=1;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){x=x*10+ch-'0';ch=getchar();}n=x*f;}
inline void read(ll &n){ll x=0,f=1;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){x=x*10+ch-'0';ch=getchar();}n=x*f;}
const int N=1e5+5; 
int n,m,fa[N];
vector<int>g[N];
map<int,int>ma[N];
int find(int x){
	if(fa[x]==x)return x;return fa[x]=find(fa[x]);
}
int rt;
void dfs(int x){
	fa[find(x)]=find(rt);
	queue<int>q;
	for(int i=g[x].size()-1;i>=0;i--){
		int v=g[x][i];
		if(g[v].size())
		q.push(v);
		g[x].pop_back();
	} 
	while(!q.empty()){
		int x=q.front();q.pop();
		if(g[x].size())dfs(x);
	}
}
int main(){
	read(n);read(m);
	for(int i=1;i<=n;i++)fa[i]=i;
	int op,u,v;
	while(m--){
		read(op);read(u);
		read(v);
//		if(op!=2)read(v);
		if(op==1){
			ma[u][v]=ma[v][u]=1;
			u=find(u);v=find(v);
			g[u].push_back(v);g[v].push_back(u);
		}else if(op==2){
			rt=u;dfs(find(u)); 
		}else{
			if(find(u)==find(v)||ma[u][v]){
				puts("Yes");
			}else{
				puts("No");
			}
		}
	}
	return 0;
}
/*
10 16
1 3 7
1 1 6
3 10 3
1 3 10
1 5 10
2 7
2 6
3 6 10
3 10 3
1 4 6
2 1
2 3
2 3
1 4 10
2 10
3 6 7
*/
```

---

### 题解 3：题解：AT_soundhound2018_summer_final_d Propagating Edges

- 作者：#SUSPENDED#（UID 1152799）
- 发布时间：2026-07-17 19:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dwiah9qg

并查集好题，就是细节有点多。本篇题解将 $type=1/2/3$ 的操作称为操作 $1/2/3$。

这道题假如没有操作 $2$ 是非常简单的。

考虑加上操作 $2$ 怎么做。首先看到无向图连通性，可以使用一个**并查集**来维护，每一次执行操作 $1$ 的时候就将两点连通，那么操作 $2$ 就可以方便快捷的找到连通块了。

一种简单的想法是直接在并查集的根上打一个标记，但是这有一个问题，就是假如接下来合并的时候有另一个并查集接了上来，那么那个并查集显然不应该被认为是被执行了操作 $2$ 的。

为了解决这个问题，我们可以考虑在节点上打一个**撤销标记**。但是这里的撤销标记不仅仅是一个 `bool` 那么简单，不然你把它所在并查集的根又打了一个标记怎么办。解决这一个问题，我认为大致有两种方法：

- 记录**时间戳**。
  
  具体表现为每一次撤销标记撤销的时间，每一次操作标记操作的时间。假如一个节点被多次操作，容易发现只有**最靠后**的时间是有用的，所以取最大值即可。我们认为一次操作对于一个子树**有效**当且仅当它没有被子树中与其相连的节点撤销掉。那么容易发现我们可以把操作 $3$ 的节点 $u, v$ 在并查集上的 LCA 求出来之后，只要 LCA 到根的节点中有一次操作是有效的就存在一条边。
- 记录操作**次数**。

  具体表现为记录每一个节点撤销父亲的操作次数。一个节点撤销父亲的次数是容易计算的，也就是合并上去的时候父亲的操作次数嘛。然后父亲再次被操作的时候，父亲的操作次数加一之后就**大于**它的操作次数了，相当于它被操作到了。于是我们可以仿照上面的做法，把 LCA 求出来往上跳，只要有一个节点的操作有效就存在一条边。

上面这两种实现方法都要注意一点：千万要特别判断 $u, v$ 有**祖先关系**的情况，不然就会出现很多莫名其妙的挂法。我实现上面的判断操作的时候，是直接把 $u, v$ 两个点到根的路径拉出来了，似乎这种写法常数很大？

注意我们之前的并查集使用了祖先关系，所以**不能**做路径压缩这些破坏祖先关系的优化，但是做按秩合并或者启发式合并都是可以的，时间复杂度 $O(n\log n)$。

```cpp
#include <bits/stdc++.h>
#define endl '\n'
using namespace std;

const int N = 1e5 + 5; 
int n, q;
map<pair<int, int>, bool> mp; 

struct dsu {
	int fa[N], v[N], siz[N], back[N];
	void init() { for(int i = 1; i <= n; i ++ ) fa[i] = i, siz[i] = 1; }
	int find(int x) { return fa[x] == x ? x : find(fa[x]); }
	vector<int> path(int x) {
		if(fa[x] == x) {
			vector<int> k;
			k.push_back(x);
			return k;
		}
		vector<int> p = path(fa[x]);
		p.push_back(x);
		return p;
	}
	void merge(int x, int y) {
		x = find(x), y = find(y);
		if(x == y) return;
		if(siz[x] > siz[y]) {
			fa[y] = x;
			siz[x] += siz[y];
			back[y] = v[x];
		} else {
			fa[x] = y;
			siz[y] += siz[x];
			back[x] = v[y];
		} 
	}
	bool same(int u, int v) {
		if(find(u) != find(v)) return false;
		vector<int> pu = path(u), pv = path(v);
		int ptr = 0;
		while(pu[ptr] == pv[ptr] && ptr + 1 < pu.size() && ptr + 1 < pv.size()) ptr ++ ;
		for(int i = 0; i < ptr - 1; i ++ ) {
			if(this -> v[pu[i]] - back[pu[i + 1]] > 0) return true;
		}
		if(pu[ptr] == pv[ptr]) {
			if(ptr > 0 && this -> v[pu[ptr - 1]] - back[pu[ptr]] > 0) return true;
			if(ptr + 1 == pu.size()) return this -> v[pv[ptr]] - back[pv[ptr + 1]] > 0;
			else return this -> v[pu[ptr]] - back[pu[ptr + 1]] > 0; 
		} else {
			int vu = this -> v[pu[ptr - 1]] - back[pu[ptr]];
			int vv = this -> v[pv[ptr - 1]] - back[pv[ptr]];
			if(vu > 0 && vv > 0) return true;
		}
		return false;
	}
} u;

int main() {
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n >> q;
	u.init();
	for(int i = 1; i <= q; i ++ ) {
		int op, u, v;
		cin >> op >> u >> v;
		if(op == 1) {
			::u.merge(u, v);
			mp[{u, v}] = true;
		} else if(op == 2) {
			::u.v[::u.find(u)] ++ ;
		} else {
			if(u == v || ::u.same(u, v) || mp[{u, v}] || mp[{v, u}]) cout << "Yes\n";
			else cout << "No\n";
		}
	}
	return 0;
}
```

---

### 题解 4：题解：AT_soundhound2018_summer_final_d Propagating Edges

- 作者：__YiChaQAQ__o_O（UID 1159944）
- 发布时间：2026-07-15 18:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t58fqfsd

先说一下解决第二类测试点的方法：简单的 `map` 加上些许的哈希即可做出来。
```cpp
map<int,bool> bian;
bian[x*N+y]=1;
bian[y*N+x]=1;
if (bian[x*N+y]==1)
cout<<"Yes\n";
//这里提供的是 4 ~ 6 测试点做法
```
将操作 $1$ 合并看为并查集，如果进行操作 $2$ 就直接将点 $x$ 所在的并查集的根打上标记即可，但是这样还是有些问题，比如两个打上标记的并查集 $3,4,5,6$ 和 $7,8,9$ 进行合并，假设他们的根分别为 $3$ 和 $7$，合并后他们的根为 $7$，因为 $7$ 已经打上过标记了，所以此时询问 $3$，$3$，$6$ 会输出 `Yes`。

对于此，只需要每次合并时新建一个节点将此并查集的根设为新节点即可：

那么如何压缩路径呢？这点很简单，只要不压缩被标记的点即可。

综上所述，对于一操作，我们只需要在并查集的基础上每次合并新建一个节点作为根，进行二操作标记该并查集的根节点即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define R read()
#define int long long
int R{
	int re=0,fg=1;
	char c;
	while (1){
		c=getchar();
		if (('0'<=c and c<='9') or c=='-')	break;
	}
	if (c=='-')	c='0',fg=-1;
	while (1){
		re=re*10+c-'0';
		c=getchar();
		if (!(('0'<=c and c<='9') or c=='-'))	break;
	}
	return re*fg;
}
const int N=3e5+5;
int fa[N];
bool flag[N];
int findfa(int x){
	if (x==fa[x])	return x;
	int v=findfa(fa[x]);
	if (!flag[fa[x]])	fa[x]=fa[fa[x]];
	return v;
}
int findmax(int x){
	if (x==fa[x]){
		return (flag[x]==1)?x:0;
	}	
	int w=findmax(fa[x]);
	if (!flag[fa[x]])	fa[x]=fa[fa[x]];
	return max(w,(flag[x]==1)?x:0);
}
map<int,bool> bian;
signed main(){
	int n,T;
	n=R,T=R;
	for (int i=1;i<=3e5;i++)	fa[i]=i;
	while (T--){
		int opera=R,x=R,y=R;
		if (opera==1){
			bian[x*N+y]=1;
			bian[y*N+x]=1;
			fa[findfa(x)]=fa[findfa(y)]=++n;
		}
		if (opera==2)
			flag[findfa(x)]=1;
		if (opera==3){
			if (bian[x*N+y]==1)
				cout<<"Yes\n";
			else{
				if (findmax(x)==findmax(y) and findmax(x))
					cout<<"Yes\n";
				else	cout<<"No\n";
			}
		}
	}
}
```

---

### 题解 5：题解：AT_soundhound2018_summer_final_d Propagating Edges

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-07-15 15:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/01gibq4w

### 做法 1
模拟赛代码交错。`freopen()` 写挂。何意味？遂记。

给个赛时做法，写了个并查集维护并查集。

第一个并查集维护团，第二个维护团集合。

操作 1 直接合并两个**团的集合**。

操作 2 直接暴力遍历 $u$ 所在团的集合 $S$，然后将其中的所有团合并（**注意是合并团而非团的集合**），接下来就能清空 $S$。因为当前 $S$ 是已经合并了的。

操作 3 只需要查询两个点是否在一个团内。


需要维护并查集子树表示的集合。考虑启发式合并。做到 $O(n\log n)$。

当然同学还尝试了 $O(n\alpha (n)\operatorname{set}(n))$。其中 $\operatorname{set}(n)$ 是维护可删除集合的复杂度。使用哈希（`std::unordered_set<int>`）做到 $O(1)$。常数过大不推荐。
:::success[code]
```cpp
#include<bits/extc++.h>
using namespace std;
using namespace __gnu_pbds;
const int maxn=2e6+10;
gp_hash_table<int,gp_hash_table<int,int>> G;
int f[maxn],f2[maxn];
vector<int> st[maxn];
inline void init(){
	for(int i=1;i<maxn;i++){
		f[i]=i;
		f2[i]=i;
		st[i].push_back(i);
	}
}
inline int find(int x){
	if(f[x]==x)return x;
	return f[x]=find(f[x]);
}
inline int find2(int x){
	if(f2[x]==x)return x;
	return f2[x]=find2(f2[x]);
}
inline void merge2(int x,int y){
	f2[find2(x)]=find2(y);
}
void merge(int x,int y){
	int fx=find(x),fy=find(y);
	if(fx==fy)return;
	if(st[fx].size()>st[fy].size())swap(fx,fy);
	for(auto i:st[fx])st[fy].push_back(i);
	st[fx].clear();
	f[fx]=fy;
}
#define endl '\n'
signed main(){
	// freopen("internet.in","r",stdin);
	// freopen("internet.out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	int n,q;
	cin>>n>>q;
	init();
	while(q--){
		int t,u,v;
		cin>>t>>u>>v;
		if(t==1){
			if(u>v)swap(u,v);
			G[u][v]=1;
			merge(find2(u),find2(v));//find2 表示团
			// cout<<"merge "<<find2(u)<<' '<<find2(v)<<endl;
		}
		else if(t==2){
			int fu=find2(u);
			int Fu=find(find2(u));
			for(auto i:st[Fu])merge2(fu,i);
			st[Fu].clear();
			st[Fu].push_back(fu);//打包成新的团
		}
		else if(t==3){
			if(u>v)swap(u,v);
			if(G[u][v])cout<<"Yes\n";
			else{
				if(find2(u)==find2(v))cout<<"Yes\n";
				else cout<<"No\n";
			}
		}
	}
	return 0;

}
```
:::
### 做法 2

还是启发式合并。但是直接用并查集维护点。对于操作 2 在点上打标记即可。**不能路径压缩**。然后查询就是在并查集上做 LCA。LCA 这部分暴力做就行。因为树高 $O(\log n)$。

  我没有实现这部分代码。下面是 @[Xie_Yu_Fei](https://www.luogu.com.cn/user/1477642) 实现的：
:::success[code2]
  ```cpp
  #include<bits/stdc++.h>
#define int long long
#define endl '\n'
#define YUANSHEN ios_base::sync_with_stdio(0);
#define QIDONG cin.tie(0);
#define mod 998244353
#define inf 1e14
using namespace std;
const int maxn=1e5+10;

int n,q,tim=0; 

struct node{int fa,siz,dep,h,in;}d[maxn];

void init(){for(int i=0;i<=n;i++)d[i].fa=i,d[i].siz=1,d[i].dep=0,d[i].h=0,d[i].in=0;}

int find(int x){
	int res;
	if(d[x].fa!=x)res=find(d[x].fa),d[x].dep=d[d[x].fa].dep+1;
	else res=x,d[x].dep=0;
	return res;
}

void merge(int x,int y){
	x=find(x),y=find(y); if(x==y)return;
	if(d[x].siz>d[y].siz)swap(x,y);
	d[x].fa=y,d[y].siz+=d[x].siz,d[x].in=tim;
}

bool Judge(int x,int y){
	int u=find(x),v=find(y); if(u!=v)return false;
	if(d[x].dep<d[y].dep)swap(x,y);
	while(d[x].dep-1>d[y].dep)x=d[x].fa;
	if(y==d[x].fa&&d[y].h&&d[x].in<d[y].h)return true; 
	if(d[x].dep==d[y].dep+1)x=d[x].fa;
	while(d[x].fa!=d[y].fa)x=d[x].fa,y=d[y].fa;
	for(;d[x].fa!=x;x=d[x].fa,y=d[y].fa)if(d[d[x].fa].h&&d[x].in<d[d[x].fa].h&&d[y].in<d[d[y].fa].h)return true;
	return false;
} 

map<pair<int,int>,int> mp;

signed main(){
	YUANSHEN QIDONG
	// freopen("internet.in","r",stdin);
	// freopen("internet.out","w",stdout);
	cin>>n>>q; init();
	while(q--){
		int type,u,v; cin>>type>>u>>v;
		if(type==1)++tim,merge(u,v),mp[{u,v}]=1,mp[{v,u}]=1;
		else if(type==2)d[find(u)].h=++tim;
		else {
			if(mp.find({u,v})!=mp.end())cout<<"Yes"<<endl;
			else if(Judge(u,v))cout<<"Yes"<<endl;
			else cout<<"No"<<endl;
		}
	}
	return 0;
}

  ```
  :::

---

### 题解 6：题解：AT_soundhound2018_summer_final_d Propagating Edges

- 作者：SuperCowHorse（UID 541069）
- 发布时间：2024-08-20 19:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vt2rthcb

不知道为什么要用启发式合并，明明不用也能过呀？

Update：被 Hack 了。看来还是要的。

---

首先看到题目，很容易想到并查集。

对于操作 $1$，我们用一个 `map`，记录 $u,v$ 之间是否有连边，然后再用并查集，把它俩所属集合给合并了。

对于操作 $2$，我们可以定义一个 $bel$ 数组，$bel_u$ 表示 $u$ 所属的**团**，即集合 $bel_u$ 中，所有元素两两之间都已连边。暴力修改并查集中的所有元素的 $bel$ 值，表示在 $bel_u$ 集合中，所有的点之间都有连边。

对于操作 $3$，只需要判定 $bel_u$ 和 $bel_v$ 是否相等，或者 `map` 中是否存在 $u,v$ 的边即可。

这里用了 $n$ 个 `vector`，维护每一个并查集中的元素。

Code:
```cpp
#include<bits/stdc++.h>
#define pb push_back
typedef long long ll;
using namespace std;
const int maxn=1e5+5;
int n,Q,fa[maxn],t[maxn],bel[maxn];
vector<int>now[maxn];
map<pair<int,int>,bool>p;
inline void init(){for(int i=1;i<=n;++i){fa[i]=i;bel[i]=i;now[i].pb(i);}}
inline int find(int x){return x==fa[x]?x:fa[x]=find(fa[x]);}
inline void merge(int p,int q){
	int u=find(p),v=find(q);
	if(u==v) return;
	if(v!=0){//操作 1
		fa[v]=u;
		for(int i=0;i<now[v].size();++i){
			now[u].pb(now[v][i]);//合并并查集
		}
		now[v].clear();
	}
	else{//操作 2
		for(int i=0;i<now[u].size();++i){
			bel[now[u][i]]=u;//暴力修改 bel 值
		}
	}
}
signed main(){
	scanf("%d%d",&n,&Q);
	init();
	for(int op,u,v;Q;--Q){
		scanf("%d%d%d",&op,&u,&v);
		if(op==1){
			p[{u,v}]=p[{v,u}]=1;//用 map 记录 u,v 之间有连边
			merge(u,v);
		}
		else if(op==2){
			merge(u,v);
		}
		else{
			printf(bel[u]==bel[v]||p[{u,v}]?"Yes\n":"No\n");
		}
	}
	return 0;
}
```
---

以上是错误的解法。可以被 [此帖](https://www.luogu.com.cn/discuss/994775) Hack 成 $O(n^2)$。以下是正解。

操作一仍和之前一样。

操作二我们记录一个 $bel$ 数组，表示 $x$ 节点现在在哪一个团中。使用启发式合并，我们可以将复杂度减至 $O(n\log n)$。

操作三需要运用并查集找祖先的思想，我们把 $bel$ 数组看成并查集的 $fa$ 数组，把团之间的连边看成是并查集的连边，然后用 $\operatorname{find}$ 查询即可。

具体见注释。

Code:
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int maxn=1e5+5;
int n,Q,fa[maxn],g[maxn],bel[maxn];
vector<int>now[maxn];
inline void init(){
	for(int i=1;i<=n;++i){
		fa[i]=i;g[i]=1;bel[i]=i;now[i].push_back(i);
	}
}
inline int find(int x){return x==fa[x]?x:fa[x]=find(fa[x]);}
inline void merge(int u,int v){
	u=find(u);v=find(v);
	if(v!=0){//操作 1
		if(u==v) return;
		if(g[u]<g[v]) swap(u,v);
		g[u]+=g[v];fa[v]=u;
		for(auto x:now[v]) now[u].push_back(x);//启发式合并
		now[v].clear();
	}
	else{
		for(auto x:now[u]) bel[x]=u;
		now[u].clear();now[u].push_back(u);//注意！这里要把数组清空，否则可能重复赋值，还会被卡成 O(n^2)
	}
}
map<int,bool>mp[maxn];
inline int find1(int x){return x==bel[x]?x:bel[x]=find1(bel[x]);}//类似并查集，找 x 所属的团
signed main(){
//	freopen("a.out","r",stdin);
	scanf("%d%d",&n,&Q);init();
	for(int op,u,v,i=1;i<=Q;++i){
		scanf("%d%d%d",&op,&u,&v);
		if(op==1){
			merge(find1(u),find1(v));
			mp[u][v]=mp[v][u]=1;
		}
		else if(op==2){
			merge(find1(u),v);
		}
		else{
			printf((mp[u][v]||find1(u)==find1(v))?"Yes\n":"No\n");
		}
	}
	return 0;
}
```

---

### 题解 7：at_省略号 题解

- 作者：sunkuangzheng（UID 679936）
- 发布时间：2024-01-04 21:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lx3q15wx

看着就很像并查集的题，但是普通的并查集不好处理。我们考虑像 kruskal 重构树一样操作，每次合并连边时若 $u,v$ 不在同一连通块，建新点连 $u,v$ 并查集的祖先。

![](https://oi-wiki.org/graph/images/mst6.png)

（图片来源：OI-wiki 克鲁斯卡尔重构树）

每次操作 $2$ 时，我们把点 $u$ 所在连通块当前的祖先打上时间戳，如图中的 $1,2,4$。我们有结论：如果两个点 $u,v$ 之间的边是通过操作 $2$ 连的，那么根到 $\operatorname{LCA}(u,v)$ 的路径上必定有一点的时间戳小于当前时间。证明也简单：若存在，则证明 $u,v$ 在一个连通块时进行过操作 $2$；若不存在，则 $u,v$ 在合并为一个连通块后没有过包含 $u,v$ 的操作 $2$。

那么我们写个 kruskal 重构树和 $\operatorname{LCA}$，就可以 AC 这道黑题。时间复杂度 $\mathcal O(n \log n)$。

注意特判没有操作 $2$ 但是两点通过操作 $1$ 连边的情况。

```cpp
/**
 *    author: sunkuangzheng
 *    created: 04.01.2024 21:08:42
**/
#include<bits/stdc++.h>
#ifdef DEBUG_LOCAL
#include <mydebug/debug.h>
debug_helper deg;
#endif
using ll = long long;
const int N = 5e5+5;
using namespace std;
int T,n,m,u,v,op,fa[N],a[N],dep[N],tot,f[N][22];vector<int> g[N]; vector<tuple<int,int,int>> p;map<pair<int,int>,int> mp;
int fd(int x){return x == fa[x] ? x : fa[x] = fd(fa[x]);}
void dfs(int u,int fa,int w){
    w = min(a[u],w),a[u] = w,f[u][0] = fa,dep[u] = dep[fa] + 1;
    for(int i = 1;i <= 20;i ++) f[u][i] = f[f[u][i-1]][i-1];
    for(int v : g[u]) dfs(v,u,w);
}int lca(int u,int v){
    if(dep[u] < dep[v]) swap(u,v);
    while(dep[u] > dep[v]) u = f[u][__lg(dep[u] - dep[v])];
    for(int i = 20;i >= 0;i --) if(f[u][i] != f[v][i]) u = f[u][i],v = f[v][i];
    return (u == v ? u : f[u][0]);
}void los(){
    cin >> n >> m,tot = n;
    for(int i = 1;i <= 2*n;i ++) fa[i] = i;
    for(int i = 1;i <= m;i ++){
        cin >> op >> u >> v;
        if(op == 1){
            mp[{u,v}] = mp[{v,u}] = 1;
            if(fd(u) != fd(v)) 
                u = fd(u),v = fd(v),fa[u] = fa[v] = ++tot,g[tot].push_back(u),g[tot].push_back(v),a[tot] = 1e9;
        }else if(op == 2) a[fd(u)] = min(a[fd(u)],i);
        else if(fd(u) != fd(v)) p.emplace_back(0,0,i); else if(mp[{u,v}]) p.emplace_back(-1,-1,i);
        else p.emplace_back(u,v,i);
    }for(int i = 1;i <= tot;i ++) if(fd(i) == i) dfs(i,0,1e9);
    for(auto [u,v,i] : p){
        if(u == -1) cout << "Yes\n"; else if(!u) cout << "No\n";
        else cout << (a[lca(u,v)] <= i ? "Yes\n" : "No\n");
    }
}int main(){
    ios::sync_with_stdio(0),cin.tie(0);
    for(T = 1;T --;) los();
}
```

---

### 题解 8：AT_soundhound2018_summer_final_d

- 作者：Pizar（UID 163337）
- 发布时间：2024-04-24 17:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qw5sq7d0

并查集，直接记录每个连通块有哪些团，连边就启发式合并一下。

缩点的话就遍历一遍，把当前连通块的所有团缩成一个。

非团边随便记一下就行。

然后发现团也可以用并查集维护，就做完了，时间复杂度为 $O(n \log n)$。

---

### 题解 9：AT_soundhound2018_summer_final_d 题解

- 作者：FLAMEs_（UID 363272）
- 发布时间：2024-02-01 14:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ztzem2lp

睡一觉，会大大提升你的状态。去睡一觉吧，没准有些题就想出来了。

---

本文提供一个短小精悍的解法。

对于 ```add``` 操作的边，我们用一个 ```map``` 去记录它的出现（因为这类边比较特殊，可以直接记录），然后对于两个连通块进行启发式合并。这个过程中，我们需要用 $n$ 个 ```vector``` 记录每个点在哪个连通块里。

对于一次 ```complete``` 操作，我们发现，我们可以给点 $u$ 对应的 ```vector``` 当中的所有点全部丢入一个 ```set```，这个 ```set``` 表示当前容器中的节点能够组成一个团。

然后，将原来 ``` vector``` 当中的所有点全部打上点 $u$ 的标记，同时，清空原来的 ```vector``` 以保证每次合并的时间复杂度。

这时我们发现，对于一个以点 $u$ 为根的连通块内的点，我们将其分为了两部分。一部分是 ```set``` 内的点，表示这个点在所在连通块的团中，而另一部分在 ```vector``` 当中的点则代表不在。

对于一次查询，我们只需要查询这两个点之间是否有 ```add``` 操作带来的边，或者两个点的标记的值是否相等即可。

复杂度 $O(n \log^2 n)$。

又及：你可以不用将点丢入 ```set``` 内部，但是这样的话你无法清空 ```vector```，跑的会比较慢（亲测）。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef pair <int, int> Pii;
const int N = 5e5 + 5;
map <Pii, bool> os;
int n, q, fa[N], siz[N], bel[N];
vector <int> c[N]; set <int> s[N];
int find(int u) {return (fa[u] == u ? u : fa[u] = find(fa[u]));}
inline void Merge(int x, int y) {
	int fx = find(x), fy = find(y);
	if(fx == fy) return ;
	if(siz[fy] > siz[fx]) swap(fx, fy);
	siz[fx] += siz[fy]; fa[fy] = fx;
	for(auto p : c[fy]) c[fx].push_back(p);
	for(auto p : s[fy]) c[fx].push_back(p);
	c[fy].clear();
}
inline void grow(int x) {
	int fx = find(x);
	for(auto p : c[fx]) s[fx].insert(p), bel[p] = fx;
	c[fx].clear();
}
int main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> q;
	for(int i = 1; i <= n; ++ i) fa[i] = i, siz[i] = 1, c[i].push_back(i), s[i].insert(i), bel[i] = i;
	for(int i = 1, opt, u, v; i <= q; ++ i) {
		cin >> opt >> u >> v;
		if(opt == 1) {
			os[{u, v}] = os[{v, u}] = true;
			Merge(u, v);
		} else if(opt == 2) grow(u);
		else {
			if(os[{u, v}] || os[{v, u}] || bel[u] == bel[v]) cout << "Yes\n";
			else cout << "No\n";
		}
	}
	return 0;
}
```

---

