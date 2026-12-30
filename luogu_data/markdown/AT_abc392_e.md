# AT_abc392_e [ABC392E] Cables and Servers

- 难度：提高+/省选−（difficulty=4）
- 标签：并查集
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc392_e

## 题目描述

[problemUrl]: https://atcoder.jp/contests/abc392/tasks/abc392_e

有编号为 $1$ 到 $N$ 的 $N$ 台服务器和编号为 $1$ 到 $M$ 的 $M$ 根电缆。  
电缆 $i$ 双向连接服务器 $A_i$ 和服务器 $B_i$。

请通过执行若干次（可以是 $0$ 次）以下操作，使得所有服务器之间都能通过电缆直接或间接连通：

- 操作：选择一根电缆，将其一端连接到另一台服务器

请输出操作的最小次数，以及达到最小次数的操作序列。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$  
$A_1$ $B_1$  
$A_2$ $B_2$  
$\vdots$  
$A_M$ $B_M$

## 输出格式

设最小操作次数为 $K$。请输出 $K+1$ 行：  
第 $1$ 行输出 $K$；  
第 $i+1$ 行（$1 \leq i \leq K$）按顺序输出第 $i$ 次操作的电缆编号、操作前连接的服务器编号、操作后连接的服务器编号，以空格分隔。

若存在多个符合条件的解，输出任意一个均可。

## 样例

### 样例输入 #1

```text
4 5
1 1
1 2
2 1
3 4
4 4
```

### 样例输出 #1

```text
1
1 1 3
```

### 样例输入 #2

```text
4 3
3 4
4 1
1 2
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
5 4
3 3
3 3
3 3
3 3
```

### 样例输出 #3

```text
4
1 3 5
2 3 4
3 3 2
4 3 1
```

## 提示

### 约束条件

- $2 \leq N \leq 2 \times 10^5$
- $N-1 \leq M \leq 2 \times 10^5$
- $1 \leq A_i,B_i \leq N$
- 输入均为整数

### 样例解释 1

将电缆 $1$ 原本连接服务器 $1$ 的一端改为连接服务器 $3$，即可使所有服务器连通。  
![图](https://img.atcoder.jp/abc392/2fd7d931a5f5364363cb4e1a33f6d061.png)  
其他可行操作包括："将电缆 $5$ 原本连接服务器 $4$ 的一端改为连接服务器 $1$" 或 "将电缆 $2$ 原本连接服务器 $2$ 的一端改为连接服务器 $3$"，这些操作都能使服务器连通，因此均为正确答案。

### 样例解释 2

可能不需要进行任何操作。

翻译由 DeepSeek R1 完成

## 题解（共 23 篇，已抓取 23 篇）

### 题解 1：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：wuzebang2009（UID 1501877）
- 发布时间：2025-02-15 22:21
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/by0mxiu3

这道题主要是想让你求一种连线方法可以将所有点连成一个集合。思路很简单，我们可以用并查集找出重边和自环，然后在枚举每条多余边是否能把两个还没在一个集合的连通块连接在一起。

代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;

int n,m;
int fa[200010];
vector<pair<int,int>> ver;//记录重边自环

int find(int x){
    if(x==fa[x]) return fa[x]=x;
    fa[x]=find(fa[x]);
    return fa[x];
}

int main(){
    cin>>n>>m;
    int c[200010]={0},a[200010]={0};
    for(int i=1;i<=n;i++) fa[i]=i;
    for(int i=1;i<=m;i++){
        int x,y;
        cin>>x>>y;
        if(fa[find(x)]==find(y)){//记录是否有多余边
            c[i]=1,a[i]=x;
        }
        else{
            fa[find(x)]=find(y);
        }
    }
    int cnt=0;
    vector<int> group;
    for(int i=1;i<=n;i++){
        if(fa[i]==i) {cnt++;group.push_back(i);}
    }
    cout<<cnt-1<<endl;
    int i,k;
    for(k=i=1;i<=m;i++){
        if(!c[i]) continue;//不是多余边
        while(k<=n && find(k)==find(a[i])) k++;
        if(k>n) break;
        fa[find(k)]=find(a[i]);
        printf("%d %d %d\n",i,a[i],k);
    }
}
```

---

### 题解 2：AT_abc_392_e题解

- 作者：cwd2023（UID 1241410）
- 发布时间：2025-02-10 15:10
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/x1k17uol

## AT_abc_392_e 题解
### by cwd2023


---

### 思路：
#### 算法：
首先，不难看出这是一道有关**连通块**的题目，最终目标是将所有电脑合并为一个连通块。其实，有关连通块的算法就那么几个，又考虑到后面有联通块之间的合并，所以算法大概率是**并查集**。
#### 哪些边要更改？
很明显，在**环内**的边是要更改的，因为有没有它这个环内剩余的节点都能构成连通块。用并查集刚好可以判环。

具体地，每输入一条边时若两端点不在同一集合内，那么合并两个集合并给这条边打上标记表示不用更改，否则后面处理。

```cpp
for(ll i=1,u,v;i<=m;i++){
		cin>>u>>v,to[i]=u;
		u=find(u),v=find(v);
		if(u!=v)fa[u]=v,flg[i]=1,ans--;//ans 作用看下文
	}
```

#### 更改顺序：
更改边时，任意两个连通块被连接的贡献都是一，例如 $4$ 个连通块则需要更改 $3$ 次。所以更改边的顺序可以任意选择，而且答案一定是连通块数量减一。对应上文中 $ans$ 代表连通块数量，初始化为 $n$。

虽说如此，但你总不能随机连边吧？我们总得有个顺序，具体是什么你随意，但本人是按照连通块编号从小到大连的。

```cpp
while(k<=n&&find(k)==find(to[i]))k++;
//只要 k 与 i 在同一个块中就换一个 k。
```
### 细节：
1. 记得初始化并查集的 $fa$ 数组。
2. 记得初始化 $ans$。
3. 合并集合时不要忘记前找到 $father$。
4. 遍历边是，当 $k>n$ 要跳出循环。
### 代码：
#### 详细注释：

```cpp
#include<bits/stdc++.h>
typedef long long ll;
#define N 200010
using namespace std;
ll n,m,fa[N],to[N],ans;
//n，m 是题目中给的，fa 是并查集，to 是任意记录下边的一个端点。
bool flg[N];//不用处理的标记。
ll find(ll x){return x==fa[x]?x:fa[x]=find(fa[x]);}
int main(){
	cin>>n>>m,ans=n;//细节 2
	for(ll i=1;i<=n;i++)fa[i]=i;//细节 1
	for(ll i=1,u,v;i<=m;i++){
		cin>>u>>v,to[i]=u;//这里 to[i]=v 也可以。
		u=find(u),v=find(v);
		if(u!=v)fa[u]=v,flg[i]=1,ans--;
	}
	for(ll i=1;i<=n;i++)fa[i]=find(i);//细节 3
	cout<<ans-1<<"\n";
	for(ll i=1,k=1;i<=m;i++){
//k 是一个不与 i 在同集合内的点。
		if(flg[i])continue;//如果打了不用处理的标记就过。
		while(k<=n&&find(k)==find(to[i]))k++;
//只要 k 与 i 在同一个块中就换一个 k。
		if(k>n)break;//细节 4
		fa[find(k)]=fa[to[i]];//细节 3
		cout<<i<<" "<<to[i]<<" "<<k<<"\n";
	}
	return 0;
}
```

#### 无注释：

```cpp
#include<bits/stdc++.h>
typedef long long ll;
#define N 200010
using namespace std;
ll n,m,fa[N],to[N],ans；
bool flg[N];
ll find(ll x){return x==fa[x]?x:fa[x]=find(fa[x]);}
int main(){
	cin>>n>>m,ans=n;
	for(ll i=1;i<=n;i++)fa[i]=i;
	for(ll i=1,u,v;i<=m;i++){
		cin>>u>>v,to[i]=u;
		u=find(u),v=find(v);
		if(u!=v)fa[u]=v,flg[i]=1,ans--;
	}
	for(ll i=1;i<=n;i++)fa[i]=find(i);
	cout<<ans-1<<"\n";
	for(ll i=1,k=1;i<=m;i++){
		if(flg[i])continue;
		while(k<=n&&find(k)==find(to[i]))k++;
		if(k>n)break;
		fa[find(k)]=fa[to[i]];
		cout<<i<<" "<<to[i]<<" "<<k<<"\n";
	}
	return 0;
}
```
最后，希望本篇题解对你有所帮助，感谢观看。

**望管理员通过！**

---

### 题解 3：题解：AT_abc392_e [abc392E] Cables and Servers

- 作者：fede（UID 782458）
- 发布时间：2025-02-09 19:23
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/keyatxmr

# 正文

## 分析

最开始，一定有许多互不相连集合（这里将最开始联通的块成为集合），为了让这些互不相连的集合连成一块，我们需要拆掉一些原有的线。

为了保证图是联通的，我们只需要留下不**多余**的线。

**多余**是什么意思呢？   
设若 $A,B$ 两点已经联通了，此时又加进来一条连接 $A,B$ 的边，那么这条边就是多余的，它即使不存在也不会改变原来的联通情况。

我们可以让这些**多余**的边发挥作用，将它们连接到不同的集合。

另外，易得最开始的集合个数即为操作次数。

## 思路

两点是否联通可以用**并查集**实现。

找出**多余**的线，把这些线放到一个**工作集合**当中。

遍历**工作集合**当中的这些**多余**的线，找到可以发挥作用的线，将其连到不同的集合。

怎么连到不同的集合？   
我们可以先将不同的集合处理出来，将它们的根储存在 $S$ 数组中，再使用双指针类似尺取法的方式，就可以找到不同的集合。具体方法是这样的：
- 设现在总共有 $k$ 个集合，那么 $l=1,r=k$。
- 像 $\text{Kruskal}$ 算法，从**工作集合**中不断选边。
- 若当前这条边的端点 $x$ 与 $S_r$ 不是同个集合，那么两个集合合并，$S_r$ 这个独立的集合就不存在了，留下了 $x$ 所在的集合，$r$ 即减少 $1$。再选下一条边……
- 否则，若当前这条边的端点 $x$ 与 $S_l$ 不是同个集合，那么两个集合合并，$S_l$ 这个独立的集合就不存在了，留下了 $x$ 所在的集合，$l$ 即增加 $1$。再选下一条边……
- 直到 $l=r$，说明集合已经合并完了。

## 代码

时间复杂度 $O(n)$，空间复杂度 $O(n)$，华丽通过。

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=1e6+10;
struct node{
	int x,y;
};
node a[N];
queue<int> b;
int n,m;
int fa[N];
int ct[N],k;
int find(int x){
	if(x==fa[x]){
		return x;
	}
	return fa[x]=find(fa[x]);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		fa[i]=i;
	}
	for(int i=1;i<=m;i++){
		cin>>a[i].x>>a[i].y;
		int fx=find(a[i].x),fy=find(a[i].y);
		if(fx==fy){
			b.push(i);
			continue;
		}
		fa[fx]=fy;
	}
	for(int i=1;i<=n;i++){
		if(fa[i]==i){
			ct[++k]=i;
		}
	}
	cout<<k-1<<endl;
	int l=1,r=k;
	while(!b.empty()&&l!=r){
		int id=b.front();
		b.pop();
		int fx=find(a[id].x);
		cout<<id<<' '<<a[id].y<<' ';
		if(fx==ct[r]){
			cout<<ct[l]<<endl;
			fa[ct[l]]=fx;
			l++;
		}else{
			cout<<ct[r]<<endl;
			fa[ct[r]]=fx;
			r--;
		}
	}
	return 0;
}
```

---

### 题解 4：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：Fall_Dream（UID 1373205）
- 发布时间：2025-02-14 17:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/p3xa1hls

并查集。

### 题意

给定一个图。（可能有自环 & 重边）你可以改变一条边的任意一端至别的点。求最少的操作次数使图连通，并给出方案。方案格式如下：$ans$ 行每行如 `pos x y`，意为将第 $pos$ 个边的 $x$ 端转到 $y$。（使用 SPJ）

### 思路

分析可得，最优的方案每次操作都会使连通块的数量 $-1$。所以最少的操作次数一定是连通块的数量 $-1$。可以考虑并查集，每次遍历生成树外的边，（即可以随便动的边）然后取任意一个点，改向别的连通块中的任意一个点就做完了。

### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int N=5e5+5;
int fa[N],n,m,ans,from[N];
bitset<N> vis;//可以随便动吗
int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
signed main(){
	cin>>n>>m,ans=n-1;//连通块初始 n-1 个
	iota(fa+1,fa+n+1,1);
	for(int i=1,u,v,ru,rv;i<=m;i++){
		cin>>u>>v,ru=find(u),rv=find(v),from[i]=v;
		if(ru!=rv)ans--,fa[ru]=rv,vis[i]=1;//合并两个连通块
	}
	int j=1;//别的连通块的点
	cout<<ans<<"\n";
	for(int i=1;i<=m;i++)
		if(!vis[i]){
			while(j<=n&&find(j)==find(from[i]))j++;//找
			if(j>n)break;
			cout<<i<<" "<<from[i]<<" "<<j<<"\n";
			fa[find(j)]=fa[from[i]];
		}
	return 0;
}
```

复杂度：并查集 $O(n \log n)$，$j$ 往后移 $O(n)$，总计 $O(n \log n)$。

---

### 题解 5：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：jimmy0926（UID 1162093）
- 发布时间：2025-02-16 09:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vjsdsiel

## 题解：AT_abc392_e [ABC392E] Cables and Servers
### 思路讲解
首先用 Kruskal 算法保留下最多的边。

然后遍历每条没有成功加入的边，保留起点，将终点连到另一个连通块。

最后输出改动的边就好啦~

### 代码实现
```cpp
#include<bits/stdc++.h>
const int N = 2e5 + 10;
int n, m, fa[N];
bool vis[N];
struct Edge {
	int u, v, i;
} e[N];
std::queue <int> que;

int find(int x) {
	return x == fa[x] ? x : fa[x] = find(fa[x]);
}

void merge(int x, int y) {
	fa[find(x)] = find(y);
}

void kruskal() {
	for(int i = 1; i <= n; i++)
		fa[i] = i;
	int cnt = n - 1;
	for(int i = 1; i <= m; i++) {
		int u = find(e[i].u), v = find(e[i].v);
		if(u != v){
			merge(u, v);
			cnt--;
			vis[i] = true;
		}
	}
	printf("%d\n", cnt);
    for (int i = 1; i <= n; ++i)
        if (fa[i] == i)
            que.push(i);
    for (int i = 1; i <= m && cnt; ++i) {
        if (vis[i])
            continue;
        --cnt;
        int u = e[i].u;
        if (que.front() == find(u)) {
            que.push(que.front());
            que.pop();
        }
        merge(que.front(), u);
        printf("%d %d %d\n", i, u, que.front());
        que.pop();
    }
}
int main(){
	scanf("%d%d", &n, &m);
	for(int i = 1; i <= m; i++){
		scanf("%d%d", &e[i].u, &e[i].v);
		e[i].i = i;
	}
	kruskal();
	return 0;
}
/*
que 保留现有连通块的编号，
每次遍历到一条边，只需要取出队头
（若队头为本身的连通块编号则轮换一下）
即可，时间复杂度 O(1)。
*/
```
时间复杂度：$\Theta(m \log n)$。

完结撒花~

---

### 题解 6：ABC392 E 题解

- 作者：chenxi2009（UID 1020063）
- 发布时间：2025-02-09 12:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0az0bkrc

## 思路
操作的次数就是连通块数 $-1$，因为 $N-1$ 条边肯定是足够把图连通的，没连通只能说明这些边拿来连环了。\
我们要实现的就是拿这些边把所有连通块连起来。

考虑维护并查集，对每一条边检查，如果加入这条边前 $A_i$ 与 $B_i$ 未连通，这条边就是有用边不能拆；否则标记为无用边。\
然后依次考虑每一条无用边，如果当前连通块数 $>2$，就把无用边的一头接到另一个连通块上。

那怎么找到另一个连通块呢？\
方法非常多样，例如可以开一个双段队列并把每个连通块在并查集里的根推入队列，每一次队头和队尾之一肯定不和无用边一个块，合并然后把它从队伍里删去就好了。其他实现方式有随机访问元素等。

时间复杂度 $O((N+M)\alpha(N))$，其中 $\alpha(x)$ 为反阿克曼函数。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,a[300000],b[300000],f[300000],cnt;
bool rbs[300000];
deque<int>q;
int find(int x){
    return x == f[x] ? x : f[x] = find(f[x]);
}
int main(){
    scanf("%d%d",&n,&m);
    for(int i = 1;i <= n;i ++) f[i] = i;
    for(int i = 1;i <= m;i ++){
        scanf("%d%d",&a[i],&b[i]);
        if(find(a[i]) == find(b[i])) rbs[i] = true;//废边标记
        else f[f[a[i]]] = f[b[i]];
    }
    for(int i = 1;i <= n;i ++) if(find(i) == i) cnt ++,q.push_back(i);//链表存储并查集根
    printf("%d\n",cnt - 1);
    for(int i = 1;i <= m && cnt > 1;i ++){
        if(!rbs[i]) continue;
        if(q.back() == find(a[i])){//如果队尾就是这条边的连通块，那就只能连队头，否则可以连队尾
            printf("%d %d %d\n",i,a[i],q.front());
            f[q.front()] = f[a[i]];//队头不再是一个并查集树根了，提出队列
            q.pop_front();
        }
        else{
            printf("%d %d %d\n",i,a[i],q.back());
            f[q.back()] = f[a[i]];
            q.pop_back();
        }
        cnt --;
    }
    return 0;
}
```

---

### 题解 7：AT_abc392_e

- 作者：HasNoName（UID 847051）
- 发布时间：2025-02-15 13:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7l4gi34q

### 思路
首先，可以发现如果设连通块的数量为 $P$ 则答案应为 $P-1$。

但是题目还需要输出具体构造。

感受一下会发现这个方法数是非常多的。

然后考虑对于每一个连通块，将所有多余的边存起来。对于每次合并两个连通块再将对应的多余边合并起来，在这个过程中再损失一条边即可。

但这样的复杂都显然不对。

所以可以用优先队列将每个连通块多余边的数量排序，每次取出最多的和次多的合并。

考虑为什么这样复杂度是对的。

在输入时，数量少的会加在多的后面。所以当一个连通块合并之后，在合并时就很难移动了。所以复杂度时 $O(N)$ 量级的。

在后续的合并中，每个边最多只会移动一次，所以显然是 $O(N)$ 的。

但用了优先队列，所以复杂度总共是 $O(N\log N)$ 的。
### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=500005;
struct T
{
	int x,id;
};
struct Q
{
	int x,w;
	bool operator<(const Q b)const
	{
		return w<b.w;
	}
};
int fa[N];
vector<T>v[N];
priority_queue<Q>q;
int find(int x)
{
	if(x==fa[x])return x;
	return fa[x]=find(fa[x]);
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=n;i++)fa[i]=i;
	for(int i=1;i<=m;i++)
	{
		int x,y;
		cin>>x>>y;
		if(find(x)==find(y))
			v[find(x)].push_back({x,i});
		else
		{
			int xx=find(x),yy=find(y);
			if(v[xx].size()>v[yy].size())
			{
				int len=v[yy].size();
				for(int j=0;j<len;j++)
					v[xx].push_back(v[yy][j]);
				fa[yy]=xx;
			}
			else
			{
				int len=v[xx].size();
				for(int j=0;j<len;j++)
					v[yy].push_back(v[xx][j]);
				fa[xx]=yy;
			}
		}
	}
	for(int i=1;i<=n;i++)
		if(find(i)==i)q.push({i,v[i].size()});
	cout<<q.size()-1<<'\n';
	while(q.size()>1)
	{
		int x=q.top().x;
		q.pop();
		int id=q.top().x,len=q.top().w;
		q.pop();
		for(int i=0;i<len;i++)
			v[x].push_back(v[id][i]);
		int t=len;
		len=v[x].size();
		if(t)cout<<v[x][len-1].id<<' '<<v[x][len-1].x<<' '<<x<<'\n';
		else cout<<v[x][len-1].id<<' '<<v[x][len-1].x<<' '<<id<<'\n';
		v[x].pop_back();
		q.push({x,len-1});
	}
	return 0;
}
```

---

### 题解 8：[ABC392E] Cables and Servers 题解

- 作者：蒟蒻炒扇贝（UID 19228）
- 发布时间：2025-02-14 20:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9n1xqek3

我们先求出哪些边是可以删掉的，假如在连这条边之前，这两个点就已经联通了，那自然是没有什么连的必要的。

紧接着，我们算出这幅图里联通块的个数，不难发现这个个数再减去一就是我们所需要的边数。

接下来一一处理之前可以删掉的边即可，每次找到一个还没有“归队”的那个联通块的根，和那个可以删掉的边所属的联通块合并即可。

这个过程可以考虑用并查集和 ```set``` 维护，我们用并查集维护每个联通块，把没有被合并的联通块的根都扔进 ```set``` 里。每次合并后把那个被合并掉的根从 ```set``` 里删掉即可。时间复杂度 $O(n\log n)$。
```cpp
//Coded by weak_shell
#include<bits/stdc++.h>
using namespace std;
#define pir pair<int,int>
#define fs first
#define sc second
int read()
{
 	int x=0,fh=1;
	char ch=getchar();
	while(!isdigit(ch))
	{
	 	if(ch=='-')fh=-1;
		ch=getchar();
	}
	while(isdigit(ch))
	{
	 	x=(x<<1)+(x<<3)+ch-'0';
		ch=getchar();
	}
	return x*fh;
}
const int MAXN=2e5+5;
int n,m,cnt,heads[MAXN];
struct node
{
	int x,y,id;
}a[MAXN];
struct dsu
{
	int fa[MAXN];
	void init(int n)
	{
		for(int i=1;i<=n;i++)fa[i]=i;
	}
	int findf(int x)
	{
		if(fa[x]==x)return x;
		return fa[x]=findf(fa[x]);
	}
	void uni(int x,int y)
	{
		int xx=findf(x),yy=findf(y);
		if(xx==yy)return;
		fa[xx]=yy;
	}
};
dsu G;
int cmp(node a,node b)
{
	if(G.findf(a.y)==G.findf(b.y))return G.findf(a.x)<G.findf(b.x);
	return G.findf(a.y)<G.findf(b.y);
}
signed main()
{
	cin>>n>>m;
	G.init(n);
	for(int i=1;i<=m;i++)
	{
		int x,y;
		cin>>x>>y;
		if(G.findf(x)==G.findf(y))a[++cnt]=node{x,y,i};	
		else G.uni(x,y);
	}
	sort(a+1,a+1+cnt,cmp);
	set<int>s;
	for(int i=1;i<=n;i++)s.insert(G.findf(i));
	cout<<s.size()-1<<endl;
	cnt=s.size()-1;
	for(int i=1;i<=cnt;i++)
	{
		auto it=s.begin();
		int v=G.findf(a[i].x);
		if(*it==v)it++;//注意两个联通块不能相同
		int u=*it;
		cout<<a[i].id<<" "<<a[i].x<<" "<<*it<<endl;
		G.uni(a[i].x,*it);
		if(G.findf(u)==u)s.erase(v);
		else s.erase(u);
	}
}

```

---

### 题解 9：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：chaqjs（UID 1043606）
- 发布时间：2025-02-11 21:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/545mdhyr

首先肯定是图论题。

我们简化一下题面：有 $k$ 个联通块，问多少次操作能使他们连通。

显然，让他们连通最少需要 $k - 1$ 条边。

我们发现这其实是一个最简单的生成树，注意不是最小生成树。

这也就意味着我们只需要用一个并查集来保证连通性即可。

所以我们枚举每一条边，检查它是否在同一连通块内，不在则合并。

我们在加边的时候应特殊处理一下。

我们对每一条边开一个结构体，包括 $l$，$r$ 表示左右端点，还有一个 `bool` 变量 $f$，表示这条边左右是否连通。在读入的时候判断一下，如果左右端点的祖先不同，则将 $f$ 标记为 $1$，说明这个边使左右两侧连通。否则让其中一个点祖先的父亲设为另一个点的祖先。其实说白了就是将左右两个连通块合并。

接下来找到有几个连通块。

注意 $k=1$ 时说明不需要连任何边。

接下来我们尝试将每个连通块与第一个连通块合并。

具体看代码。

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long

const int N = 2e5 + 5;
const int Mod = 1e9 + 7;

struct edge{
	int l, r;
	bool f;
};

int n, m;
edge a[N];
int fa[N];
int k, p[N];
bool vis[N];

int find(int x) {// 找到 x 节点的祖先 
	if (fa[x] != x) fa[x] = find(fa[x]);
	return fa[x];
}

signed main() {
	cin.tie(0)->sync_with_stdio(0);

	cin >> n >> m;
	for (int i = 1; i <= n; i++)
		fa[i] = i; // 初始时我们令每个点的父亲是他自己 
	for (int i = 1; i <= m; i++) {
		cin >> a[i].l >> a[i].r;// 读入这条边的左右端点 
		int u = find(a[i].l);// 找到右端点的祖先 
		int v = find(a[i].r);// 找到左端点的祖先 
		if (u != v) fa[u] = v;// 将左右合并 
		else a[i].f = 1;// 标记这条边的左右两边是连通的 
	}
	
	for (int i = 1; i <= n; i++)// 找到有几个连通块 
		if (fa[i] == i)// 说明 i 这个点是某个连通块的祖先 
			p[++k] = i;// p 数组记录第 i 个连通块的祖先节点 
	
	if (k == 1) {
		cout << 0 << "\n";
		return 0;
	}
	cout << k - 1 << "\n";
	
	int pos = 2;// 表示当前连通块编号 
	for (int i = 1; i <= m; i++) {
		if (a[i].f) {
			if (find(a[i].l) != p[1]) {// 检查这个边的左端点是否与第一个连通块 
				vis[find(a[i].l)] = 1;// 标记这个连通块已经与主连通块连通 
				fa[find(a[i].l)] = p[1];// 合并 
				cout << i << " " << a[i].l << " " << p[1] << "\n";
			}
			else {
				while (vis[p[pos]] == 1 && pos <= k) pos++;// 在已访问过的连通块中找到已经与主连通块连通的一个副连通块，尝试与它合并 
				if (pos > k) return 0;// 如果已经全部连通了，说明已经没必要再操作了，直接退出 
				vis[p[pos]] = 1;// 标记 
				fa[p[pos]] = p[1];// 合并 
				cout << i << " " << a[i].l << " " << p[pos] << "\n";
			}
		}
	}

	return 0;
}
```

---

### 题解 10：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：lw393（UID 1033990）
- 发布时间：2025-02-16 11:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cq46amxd

可恶的排序，使我原地死去。。。

很显然的一道并查集的题目。

要求全连通，所以我们直接先处理目前的已有的连通块，在并查集合并的过程中去处理块内多余的边。把块内所有多余的边交给 father 统一处理（注意要启发式合并，不然会[爆空间](https://atcoder.jp/contests/abc392/submissions/62833163)，主要就是看我 bing 函数注释的那一行）。

然后就是按照块内的多余边的数量排序，然后把各个块按顺序合并即可，注意输出格式。

代码：

 ```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5;

int father[N];
int temp_father[N];
vector<tuple<int, int, int> > cnt[N];

void init(int n){ for(int i = 1; i <= n; i++) father[i] = i; }

int find(int x) { return father[x] == x ? x : father[x] = find(father[x]); }

bool bing(int a, int b){
    int x = find(a), y = find(b);
    if(x == y) return 0;
    if(cnt[y].size() > cnt[x].size()) swap(x, y);
    father[y] = x;
    cnt[x].insert(cnt[x].end(), cnt[y].begin(), cnt[y].end());
    cnt[y].clear();
    return 1;
}



void solve(){
    int n, m;
    cin >> n >> m;
    init(n);
    int ans = n;
    for(int i = 1; i <= m; i++){
        int u, v;
        cin >> u >> v;
        if(bing(u, v)) ans--;
        else cnt[find(u)].push_back({u, v, i});
    }
    vector<pair<int, int> >v;
    int pos = 1;
    for(int i = 1; i <= n; i++) 
        if(find(i) == i) v.push_back({cnt[i].size(), i});
    cout << v.size() - 1 << '\n';
    sort(v.begin(), v.end(), greater<pair<int, int> >());
    for(auto x : v){
        for(auto [uu, vv, i] : cnt[x.second]){
            if(pos < v.size()) cout << i << ' ' << uu << ' ' << v[pos++].second << '\n';
        }
    }

}

int main(){
    int t = 1;
    //cin >> t;
    while(t--){
        solve();
    }
    return 0;
}
```

---

### 题解 11：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：smart_kai（UID 1035942）
- 发布时间：2025-02-15 19:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k2h8j4yx

想要连接几个块，想到使用并查集。用并查集维护块的连接情况，枚举每条边，如果一条边连接的两端已经在同一个连通块内，那么这条边就应该用来连接其他块。枚举这些边，选择另外一个块，将他们连接即可。

```cpp
#include <bits/stdc++.h>
#define ll long long
#define fro for
#define all(a) a.begin(), a.end()
#define vi vector<int>
#define pi pair<int, int>
#define ui unordered_map<int, int>
using namespace std;

// 用的是jiangly的模板
struct DSU {
    std::vector<int> f, siz;
    
    DSU() {}
    DSU(int n) {
        init(n);
    }
    
    void init(int n) {
        f.resize(n);
        std::iota(f.begin(), f.end(), 0);
        siz.assign(n, 1);
    }
    
    int find(int x) {
        while (x != f[x]) {
            x = f[x] = f[f[x]];
        }
        return x;
    }
    
    bool same(int x, int y) {
        return find(x) == find(y);
    }
    
    bool merge(int x, int y) {
        x = find(x);
        y = find(y);
        if (x == y) {
            return false;
        }
        siz[x] += siz[y];
        f[y] = x;
        return true;
    }
    
    int size(int x) {
        return siz[find(x)];
    }
};

int n, m;
pair<int, int> g[200010];
vector<int> rem;

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    cin >> n >> m;
    DSU dsu;
    dsu.init(n);
    for (int i=1; i<=m; i++)
    {
        cin >> g[i].first >> g[i].second;
        if (!dsu.merge(g[i].first-1, g[i].second-1))
            rem.push_back(i);
    }
    set<int> st;
    for (int i=0; i<n; i++)
    {
        if (st.find(dsu.find(i))==st.end()) st.insert(dsu.find(i));
    }
    int minOperations = st.size() - 1;
    cout << minOperations << "\n";
    for (int _=0; _ < minOperations; _++)
    {
        int cur = rem.back(), mergeto = *st.rbegin();
        cout << cur << " ";
        if (dsu.find(g[cur].first-1) == dsu.find(mergeto) && dsu.find(g[cur].second-1) == dsu.find(mergeto))
            mergeto = *st.begin();
        if (dsu.find(g[cur].first-1) == dsu.find(mergeto))
        {
            cout << g[cur].second << " " << mergeto+1 << "\n";
            dsu.merge(dsu.find(g[cur].second-1), dsu.find(mergeto));
        }
        else 
        {
            cout << g[cur].first << " " << mergeto+1 << "\n";
            dsu.merge(dsu.find(g[cur].first-1), dsu.find(mergeto));
        }
        st.erase(mergeto); rem.pop_back();
    }
    return 0;
}
```

---

### 题解 12：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：__FL__（UID 967074）
- 发布时间：2025-02-15 13:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q7tsrv1r

赛时卡我九发都没过。
## 题意
给定一个图，问最少修改次能使这个图连通。每次修改只能修改一条边的一个端点。同时需要你给出一个可能的方案。
## 思路
如果不需要方案，容易想到用并查集维护连通情况。一个性质是，在 $N-1\le M$ 的前提下，如果这个图拥有大于 $1$ 个连通块，则我们总是可以找到一个操作，使得连通块数量减 $1$，证明显然。因此图的连通块个数 $-1$ 就是答案。

于是方案就好想了。在连一条边的过程中，如果两个端点的祖先已经相同，则说明这条边不能对连通块个数作出贡献，我们称它是“无用的”。最后我们修改这些“无用的”边，连接到**它不属于的**一个连通块上，当连通块数量为 $1$ 时停止。细节可以参照代码。
## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,fa[200005],ans;
pair<int,int>b[200005];
set<int>s;
vector<pair<int,pair<int,int>>>unl;
void init()
{
	for (int i = 1; i <= n; i++)
		fa[i] = i;
}
int find(int a)
{
	if (fa[a] != a) fa[a] = find(fa[a]);
	return fa[a];
}
int main()
{
	ios_base::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin >> n >> m;
	init();
	for (int i = 1; i <= m; i++)
	{
		cin >> b[i].first >> b[i].second;
		int f1 = find(b[i].first);
		int f2 = find(b[i].second);
		if (f1 != f2) fa[f2] = f1;
		else unl.push_back({i,b[i]});
	}
	for (int i = 1; i <= n; i++)
		if (fa[i] == i)
			s.insert(i);
	ans = s.size();
	cout << ans-1 << '\n';
	for (auto i: unl)
	{
		if (ans == 1) return 0;
		auto x = i.second;
		int f = find(x.first);
		if (f == *s.begin())
		{
			cout << i.first << ' ' << x.second << ' ' << *s.rbegin() << '\n';
			fa[*s.rbegin()] = f;
			s.erase(*s.rbegin());
			ans--;
		}
		else
		{
			cout << i.first << ' ' << x.second << ' ' << *s.begin() << '\n';
			fa[*s.begin()] = f;
			s.erase(*s.begin());
			ans--;
		}
	}
	return 0;
}
```

---

### 题解 13：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-02-08 22:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/27x2x63v

## AT_abc392_e [ABC392E] 网线和服务器 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc392_e)

### 题目大意

给定 $N$ 个服务器和 $M$ 条网线，其中 $N - 1 \le M$。第 $i$ 根网线连接了 $A_i$ 和 $B_i$。不保证一开始构成的图连通、没有自环和重边。

现在要求通过最少数量的操作，操作被定义为改变给出的第 $i$ 条边的一个端点 $v_原$ 到另一个端点 $v_新$，使得通过这些操作，图连通。

输出格式形如 `i v原 v新`。

### 思路

显然我们一定可以知道图中有几个连通块，无论是通过 BFS 还是并查集，假设没有操作时图中有 $D$ 个连通块。

我们想要让图连通，就要在连通块之间添加边使得它们合并直至一个包含全图的连通块。显然每一条块外边最多消除一个连通块，所以操作次数最少为 $D - 1$。

但是这道题并没有到此为止，我们需要给出一个具体的连接方法。我们知道改变的边要到块之间去，我们还要考虑这些块外边从哪里来，它们应该是从块内不必要的边而来。那些块内的边是不必要的呢？即去除也不会损坏块连通性的边。

设连通块大小为 $S$，有 $S - 1$ 边必须留下。这些边是在生成树上的“树边”，而块内其它边则会导致环的出现，是“环边”。

我们可以在处理的时候记录下环边的数量、编号和端点，并标记这个环边属于哪个连通块。等到这个连通块需要和其它块构建边时，就可以使用这些环边。

### 实现

理论成立，实践开始。

首先是如何找到环边，可以读入、建图之后用 BFS 找到所有连通块然后用生成树，但是这显然没必要。

我们回忆通过并查集形成连通块的过程：每次读入一条边，判断这条边两端是否还没有属于同一个连通块，如果没有就连接，反之说明这条边是“冗余的”，记录到该并查集的环边之中。

我使用了一个 `more` 数组记录每个连通块内的环边编号、端点，存储在并查集根对应的位置。

```cpp
int fa[200005], sz[200005];
vector<tuple<int, int, int> > more[200005];
int find(int u)
{
	return fa[u] == u ? u : fa[u] = find(fa[u]);
}
void merge(int x, int y)
{
	x = find(x), y = find(y);
	if (sz[x] < sz[y]) swap(x, y);
	fa[y] = x;
	sz[x] += sz[y];
	sz[y] = 0;
	more[x].insert(more[x].end(), more[y].begin(), more[y].end());
	more[y].clear();
}
```

输入并处理每条边。

```cpp
scanf("%d%d", &N, &M);
for (int i = 1; i <= N; i++) fa[i] = i, sz[i] = 1;
for (int i = 1; i <= M; i++)
{
	scanf("%d%d", &A, &B);
	if (find(A) == find(B)) more[find(A)].push_back(make_tuple(i, A, B));
	else merge(A, B);
}
```

至于连接的时候采用环边的哪个端点，其实无所谓，因为都在一个连通块内。

接下来我们通过寻找 `fa[i] == i` 的节点找到了连通块的“代表节点”和每个连通块的环边，该如何分配它们呢？

一个想法是按照编号过每个连通块。如果这个块没有环边就说明需要其他人来连接它，有则寻找需要连接的连通块。但这样实现起来很麻烦。

如果我们能保证先处理一定有环边的块就好了，这样可以把所有或者部分环边分出去后，一定能保证所有没有或者有环边的块接入进来，就不必处理他们了。

所以一个想法是，按照边数排序，然后先处理边多的，这样，当前块一定会新连到比当前块更靠后的块（即边更少的），等到当前块使用完毕或被连块全部连完，就认为已经结束了。

```cpp
vector<pair<int, int> > blks; // 用于排序 
for (int i = 1; i <= N; i++)
	if (fa[i] == i)
		blks.push_back({-more[i].size(), i}); // 负数和 first 可以允许它使用默认 sort 
sort(blks.begin(), blks.end());
// 开始输出 
printf("%d\n", blks.size() - 1);
for (int i = 0, j = 1; i < blks.size() && j < blks.size(); i++) // i ： 发起连的块  j ： 被连接的块 
{
	int now = blks[i].second;
	for (int k = 0; k < more[now].size() && j < blks.size(); k++) // 注意这里的 j++ 可能结束循环 
	{
		int id = get<0>(more[now][k]), oldv = get<1>(more[now][k]), newv = blks[j].second; // get<1> 和 get<2> 均可 
		printf("%d %d %d\n", id, oldv, newv);
		j++;
	}
}
```

### AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
int N, M, A, B;
int fa[200005], sz[200005];
vector<tuple<int, int, int> > more[200005];
vector<pair<int, int> > blks;
int find(int u)
{
	return fa[u] == u ? u : fa[u] = find(fa[u]);
}
void merge(int x, int y)
{
	x = find(x), y = find(y);
	if (sz[x] < sz[y]) swap(x, y);
	fa[y] = x;
	sz[x] += sz[y];
	sz[y] = 0;
	more[x].insert(more[x].end(), more[y].begin(), more[y].end());
	more[y].clear();
}
int main()
{
	scanf("%d%d", &N, &M);
	for (int i = 1; i <= N; i++) fa[i] = i, sz[i] = 1;
	for (int i = 1; i <= M; i++)
	{
		scanf("%d%d", &A, &B);
		if (find(A) == find(B)) more[find(A)].push_back(make_tuple(i, A, B));
		else merge(A, B);
	}
	for (int i = 1; i <= N; i++)
		if (fa[i] == i)
			blks.push_back({-more[i].size(), i});
	sort(blks.begin(), blks.end());
	printf("%d\n", blks.size() - 1);
	for (int i = 0, j = 1; i < blks.size() && j < blks.size(); i++)
	{
		int now = blks[i].second;
		for (int k = 0; k < more[now].size() && j < blks.size(); k++)
		{
			int id = get<0>(more[now][k]), oldv = get<1>(more[now][k]), newv = blks[j].second;
			printf("%d %d %d\n", id, oldv, newv);
			j++;
		}
	}
	return 0;
}
```

---

### 题解 14：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：NyaingCBC（UID 581015）
- 发布时间：2025-02-08 21:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nybn7wii

## 思路分析

首先并查集生成出来一个生成森林，非树边放到一边备用。

接下来找出剩下多少个连通块，存到 `set` 中方便操作。枚举非树边，然后从 `set` 中任意取出一个与这条边不同集合的集合，重定向一下这条边，将两个集合合并。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct node {
	int l, r, id;
	node(int li = 0, int ri = 0, int ii = 0) :l(li), r(ri), id(ii) {}
};
int n, m, f[200005]; vector<node>ps, np;
vector<int>ans; set<int>hs; int pto;
inline int find(int p) {
	return p != f[p] ? f[p] = find(f[p]) : p;
}
inline bool merge(int l, int r) {
	l = find(l); r = find(r);
	if (l == r) return 1;
	f[l] = r; return 0;
}
vector<int>pp;
signed main() {
	ios::sync_with_stdio(0);
	cin >> n >> m;
	for (int i = 1, a, b; i <= m; ++i)
		cin >> a >> b, ps.emplace_back(a, b, i);
	for (int i = 1; i <= n; ++i) f[i] = i;
	for (int i = 0; i != m; ++i)
		if (merge(ps[i].l, ps[i].r))
			np.emplace_back(ps[i]);
	for (int i = 1; i <= n; ++i) hs.emplace(find(i));
	for (const node& tmp : np) {
		if (hs.size() == 1) break;
		int bt = find(tmp.l);
		for (int ps : hs) {
			if (ps != bt) {
				ans.emplace_back(tmp.id);
				ans.emplace_back(tmp.l);
				ans.emplace_back(ps);
				merge(ps, bt);
				hs.erase(ps); break;
			}
		}
	}
	cout << ans.size() / 3;
	for (int i = 0; i != ans.size(); ++i)
		if (i % 3 == 0)cout << endl << ans[i];
		else cout << " " << ans[i];
}
```

---

### 题解 15：abc392_e题解

- 作者：_recollector_（UID 795344）
- 发布时间：2025-02-10 12:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fkwgwmok

我们用并查集把每一个连通块记录下来，把对图的联通性没有影响标记。

我们记录并查集中每个 $fa_i = i$ 的 $i$，放入 $root$ 数组中。

我们遍历每一条标记边，把他所指向的点改成另一个联通块中的点，直到只剩下一个连通块。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
int fa[N],a[N],b[N];
bool used[N];
int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
vector<int>root,tmp;
signed main()
{
    int n,m;
    cin>>n>>m;
    for(int i=1;i<=n;++i)fa[i]=i;
    for(int i=1;i<=m;++i)
    {
        cin>>a[i]>>b[i];
        int x=find(a[i]),y=find(b[i]);
        if(x!=y)
        {
            fa[x]=y;
            used[i]=1;
        }
    }
    for(int i=1;i<=n;++i)
        if(find(i)==i)
            root.emplace_back(i);
    cout<<root.size()-1<<'\n';
    int cnt=root.size()-1;
    for(int i=1;i<=m&&cnt;++i)
        if(!used[i])
        {
            if(root.back()==find(a[i]))
            {
                root.pop_back();
                fa[root.back()]=find(a[i]);
                cout<<i<<' '<<b[i]<<' '<<root.back()<<'\n';
                root.pop_back();
                root.emplace_back(find(a[i]));
                --cnt;
                
            }
            else
            {
                fa[root.back()]=find(a[i]);
                cout<<i<<' '<<b[i]<<' '<<root.back()<<'\n';
                root.pop_back();
                --cnt;
            }
        }
}
```

---

### 题解 16：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：RpUtl（UID 731650）
- 发布时间：2025-02-15 08:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9mwgxbxy

# 思路分析

因为 $m\ge n-1$，所以一定可以构造一组合法的方案。

我们先将原图建出，此时的原图由 $k$ 个联通块构成，我们对每个联通块 DFS，划分出块内的树边和非树边。容易发现，不管如何改动非树边，这个块的联通性都不会改变，所以只需要考虑改动非树边让块与块之间联通。

思考这样一个过程：求出每个块 $u$ 内的非树边数量，记为 $S_u$，并不断取出两个联通块 $A,B$，其中需要保证 $S_A\ge 0$，将 $A$ 中的一条非树边的一个端点改到 $B$ 上一点，这样就连接了 $A,B$。令 $S_A\gets S_A+S_B-1$，将块 $B$ 删除。

因为 $m\ge n-1$，所以在任意时刻，图要么联通，要么存在非树边，因此块 $A$ 是一定可以找到的，每进行上述一轮过程就会改动一条边，联通块个数就会减少 $1$，所以可以构造出答案为 $k-1$ 的情况。

答案不可能小于 $k-1$，否则图一定不连通。

思考如何快速构造合法方案，我们用并查集求出每个块的代表元，然后按照 $S_u$ 排序，每次取出 $S_u$ 最大和次大的两个块进行连接，也就是排序后的第一和第二个块，再把合并后的块放回去。因为是最大和次大，所以所合并后的块就是 $S_u$ 最大的块，因次没必要每一轮都排序。

我们把求出的所有非树边按照联通块代表元排序后的位置进行排序，需要用非树边时只需要从前往后取就可以，一定合法。

时间复杂度 $O(n\log n)$。

# Code


```cpp
#include <iostream>
#include <cstdio>
#include <vector>
#include <algorithm>
using namespace std;
const int N=2e5+10;
int n,m,a[N],b[N],f[N],rt[N],k,rest[N],p,mk[N];
vector<int>vec[N];
int found(int x){
	return f[x]==x?x:f[x]=found(f[x]); 
}
bool cmp(int a,int b){
	return vec[a].size()>vec[b].size();
} 
int main(){
	scanf("%d %d",&n,&m);
	for(int i=1;i<=n;i++)f[i]=i;
	for(int i=1;i<=m;i++){
		scanf("%d %d",a+i,b+i);
		int u=found(a[i]);
		int v=found(b[i]);
		if(u!=v)f[u]=v;
		else mk[i]=1;
	}
	for(int i=1;i<=m;i++)if(mk[i])vec[found(a[i])].push_back(i);
	for(int i=1;i<=n;i++)if(found(i)==i)rt[++k]=i;
	printf("%d\n",k-1);
	sort(rt+1,rt+1+k,cmp);
	for(int i=1;i<=k;i++)for(auto j:vec[rt[i]])rest[++p]=j;
	for(int i=2;i<=k;i++){
		printf("%d %d %d\n",rest[i-1],a[rest[i-1]],rt[i]);
	}
	return 0;
}
```

如有错误，请指出。

---

### 题解 17：ABC392E Cables and Servers 题解

- 作者：T_TLucas_Yin（UID 835809）
- 发布时间：2025-02-14 19:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3j91n72e

其实这题可以近似地看成怎么拉边都行。

方法显而易见，可以使用并查集。按任意顺序枚举给定的所有边，若该边连接的两个服务器尚不联通，就把这条边连入图中；否则把这条边的编号记录下来。

枚举完后，找到目前所有联通块的根节点，加入到一个集合中。然后任意取一条上一步存下的重边，把它的任意一端连向任意一个联通块的根节点（除了该边的另一端点所在的连通块），存下这一步操作的信息，从集合中删除新连接的两联通块中的任意一个，然后取下一条边判断。（真的很任意了）

最后根据存下的操作信息输出就可以了。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,x[1000005],y[1000005],f[1000005];
int p[1000005],top;
int Find(int k){
	if(f[k]==k) return k;
	return f[k]=Find(f[k]);
}
map<int,bool> ma;
struct node{
	int x,sy,ey;
}a[1000005];
int tot;
int main(){
	scanf("%d %d",&n,&m);
	for(int i=1;i<=n;i++) f[i]=i;
	for(int i=1;i<=m;i++){
		scanf("%d %d",&x[i],&y[i]);
		if(Find(x[i])!=Find(y[i])) f[Find(x[i])]=Find(y[i]);
		else p[++top]=i;
	}
	for(int i=1;i<=n;i++) if(f[i]==i) ma[i]=1;
	int j=1;
	while(ma.size()>1){
		int k=Find(x[p[j]]);
		for(map<int,bool>::iterator i=ma.begin();i!=ma.end();i++){
			if(i->first==k) continue;
			a[++tot]={p[j],y[p[j]],i->first};
			f[i->first]=k,ma.erase(i->first);
			break;
		}
		j++;
	}
	printf("%d\n",tot);
	for(int i=1;i<=tot;i++) printf("%d %d %d\n",a[i].x,a[i].sy,a[i].ey);
	return 0;
}
```

---

### 题解 18：AT_abc392_e [ABC392E] Cables and Servers 题解

- 作者：linjunye（UID 745970）
- 发布时间：2025-02-14 17:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nc7cymc3

### 题目大意

给定一个无向图，你可以选择一条边，改变这条边的其中一条端点，求要让图变成连通图所需的最小改变次数。

### 思路

看到“连通图”，应该不难想到它与并查集相关。

那么我们就把做法尽力往并查集上去靠。

我们分析改变的性质，首先我们发现，只有当一条边是“多余的”，那么才会用它来连接两个连通块。并且，只要它连接了，我们就不会再改变它了。

如何确定一条边是“多余的”？我们发现，只要加入这条边，它所在的连通块就变成了环，那么它就是“多余的”，因为删掉它并不会改变这个连通块的连通性。

那么如何判断这条边加入后变成了一条环？我们就直接用并查集，如果这条边的两点是在一个连通块上的，那么它肯定构成了环。

确定了“多余边”之后，我们要考虑如何用它来连接两个连通块了。

那么我们考虑用 `set<int>` 来存储连通块，因为其本身的删除较为方便，所以更适合。

那么，我们只用再容器中找到另外一个连通块，将它们相连即可。具体的，我们将这个点的一个端点连接到另一个连通块的其中一点。如何求另一个连通块的其中一点？这有很多做法，我的做法比较直接：直接连接这个连通块的祖先（就是最顶端的点）即可，具体可以看代码。

相连前，我们可以把要连接的两个连通块编号先从容器中删去，相连之后再加入新的编号。如此循环往复，直到只有一个连通块为止。

### 代码

思路清晰后，代码其实也是不难写的。

```cpp
#include<bits/stdc++.h>
// #define int long long
using namespace std;
const int N=2000010;
int n,m;
struct Edge{
	int id;
	int u,v;
}e[N];
int tot;
int u,v;
int fa[N];
int find(int x){//朴素的并查集
	if(fa[x]==x)return fa[x];
	return fa[x]=find(fa[x]);
}
void merge(int x,int y){
	int fx=find(x);
	int fy=find(y);
	if(fx==fy)return;
	fa[fx]=fy;
	return;
}
set<int>s;//set方便erase的操作使得我选择它而不选vector
struct Ans{
	int id;
	int pre,nxt;
	Ans(int id,int pre,int nxt)://构造函数，这样就可以写成push(Ans(x,y,z))而不是push({x,y,z})了（虽然也不方便）
		id(id),pre(pre),nxt(nxt)
	{}
};
vector<Ans>ans;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)fa[i]=i;
	for(int i=1;i<=m;i++){
		cin>>u>>v;
		if(find(u)==find(v)){//成环了
			tot++;//记录
			e[tot].id=i;
			e[tot].u=u;
			e[tot].v=v;
			continue;
		}
		merge(u,v);//合并
	}
	for(int i=1;i<=n;i++)
		if(find(i)==i)
			s.insert(i);
	for(int i=1;i<=tot;i++){
		if(s.size()==1)break;//结束
		int id=find(e[i].u);
		int res=-1;//找另一个连通块
		for(auto x:s){//其实并不大，因为最多只会与id重复一次，所以最多循环2次
			if(id==x)continue;
			res=x;
			break;
		}
		ans.push_back(Ans(e[i].id,e[i].u,res));//记录答案，res就是文中提到的“祖先节点”，因为fa[res]=res
		s.erase(id);//删除id
		s.erase(res);//删除另一个连通块
		merge(id,res);//连接
		s.insert(find(id));//加入新的编号
	}
	cout<<ans.size()<<"\n";
	for(auto [id,pre,nxt]:ans)cout<<id<<" "<<pre<<" "<<nxt<<"\n";//这里开了auto，其实本义就是将ans的三个值（按顺序）分别导入到 id,pre,nxt 中，这样写起来很方便
	return 0;
}
```

---

### 题解 19：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：jhgfds_（UID 1024004）
- 发布时间：2025-02-14 15:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/874xbq0m

注意到每操作一次，连通块个数减少一个。于是操作次数为连通块个数减一。

考虑怎么操作，我们遍历连通块内多余的边，遍历连通块，如果当前遍历到的边不在当前连通块内，则将其中一个端点改为当前连通块的一个点，合并这两个连通块。

code：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
void read(int &x){
    x=0;
    char c=getchar_unlocked();
    while(!isdigit(c))c=getchar_unlocked();
    while(isdigit(c))x=(x<<1)+(x<<3)+(c^48),c=getchar_unlocked();
}
int n,m,a[200005],b[200005];
vector<int>v1;
int fa[200005];
int gr(int x){
    return fa[x]==x?x:(fa[x]=gr(fa[x]));
}
bool mg(int x,int y){
    x=gr(x),y=gr(y);
    if(x==y)return 0;
    fa[x]=y;
    return 1;
}
set<int>s;
void slv(){
    read(n),read(m);
    for(int i=1;i<=n;i++)fa[i]=i;
    for(int i=1;i<=m;i++){
        read(a[i]),read(b[i]);
        if(!mg(a[i],b[i])){
            v1.push_back(i);
        }
    }
    for(int i=1;i<=n;i++)s.insert(gr(i));
    cout<<s.size()-1<<endl;
    for(auto x:v1){
        for(auto y:s){
            if(y!=gr(a[x])){
                cout<<x<<" "<<a[x]<<" "<<y<<endl;
                mg(y,gr(b[x]));
                s.erase(y);
                break;
            }
        }
    }
}
signed main(){
    slv();
    return 0;
}
```

---

### 题解 20：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2025-02-14 14:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7utpfl80

简单构造题。

首先按照输入的顺序加边，用一个并查集维护，找出所有多余的边。不妨直接规定含有一号点的一个连通块为大连通块，然后将并查集剩下的的每一个小连通块的根节点都加进 `set` 里去。这时这个 `set` 的大小就是操作次数。

因为每重连一次边，最多合并两个连通块，`set` 内元素只会少一个。

这里给出一种构造：

枚举每一条多余边，如果这条边当前位于大连通块中，那么任意取一个小连通块与它合并；如果这条边位于小连通块中，那么直接与大连通块合并。然后从 `set` 中移除被合并的小连通块。

代码：

```cpp
namespace AC{
	struct Dsu{
		vector<int>f,r;int si;
		Dsu(int n=0):si(n),f(n),r(n,1){iota(f.begin(),f.end(),0);}
		int&father(int x){return f[x];}
		int size(int x=-1){return x==-1?si:r[find(x)];}
		void clear(){for(int i=0;i<si;i++)f[i]=i,r[i]=1;}
		int find(int x){return x==f[x]?x:f[x]=find(f[x]);}
		void merge(int x,int y){x=find(x),y=find(y),x!=y?r[x]>r[y]?(f[y]=x,r[x]+=r[y]):(f[x]=y,r[y]+=r[x]):0;}
		bool check(int x,int y){return find(x)==find(y);}
	};
	vector<array<int,2>>x[200010];
void solve(){
	int n,m;
	cin>>n>>m;
	Dsu dsu(n+1);
	for(int i=1;i<=m;i++){
		int u,v;
		cin>>u>>v;
		if(dsu.check(u,v)){
			x[u].push_back({i,v});
			continue;
		}
		dsu.merge(u,v);
	}
	set<int>st;
	for(int i=1;i<=n;i++)if(!dsu.check(i,1))st.insert(dsu.find(i));
	cout<<st.size()<<endl;
	for(int i=1;i<=n;i++){
		if(st.size()==0)break;
		for(auto&[k,j]:x[i])if(dsu.check(i,1)){
			if(st.size()){
				int beg=*(st.begin());
				dsu.merge(i,beg);
				cout<<k<<' '<<j<<' '<<beg<<endl;
				st.erase(beg);
			}
		}
		else if(st.size()){
			st.erase(dsu.find(i));
			dsu.merge(i,1);
			cout<<k<<' '<<j<<' '<<1<<endl;
		}
	}
}
}
```

---

### 题解 21：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：jzs_thy（UID 917930）
- 发布时间：2025-02-15 20:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hwyptihy

# 题解：AT_abc392_e [ABC392E] Cables and Servers

题目大意：给出 $n$ 个点和 $m$ 条边，可以改变任意条边的一个端点，使得所有点在一个连通块内。求出满足要求的最少操作次数并输出一个方案。

最少操作次数肯定要尽可能多地利用题目原有的边。可以在输入边时进行判断：若这条边连接的两点不在同一连通快内，则将两点所在的连通快合并，并标记这条边，直接计入最终答案里。

然后先考虑计算次数。最差的情况没有一条初始边可以利用，需要进行 $n-1$ 次操作。每有一条边被记录就将答案 -1，处理完就是答案。

最后输出方案。用变量 $v$ 记录修改后的端点，枚举每条边，如果边的第一个端点和 $v$ 不在同一个连通快内，就把边的第一个端点改为 $v$ 所在的端点并输出答案，否则增加 $v$ 的值寻找符合条件的点。

时间复杂度为 $O(n+m)$，可以通过。

```cpp
#include <bits/stdc++.h>
using namespace std;
int to[200010],st[200010];
bool fl[200010];
int n,m;
int find(int k)
{
	if(k==to[k]) return to[k];
	return to[k]=find(to[k]);
}
int main()
{
	cin>>n>>m;
	int ans=n-1;
	for(int i=1;i<=n;i++) to[i]=i;
	for(int i=1;i<=m;i++)
	{
		int u,v;
		cin>>u>>v;
		st[i]=u;
		u=find(u),v=find(v);
		if(u!=v) to[find(u)]=find(v),fl[i]=1,ans--;
	}
	cout<<ans<<'\n';
	int v=1;
	for(int i=1;i<=m;i++)
	{
		if(fl[i]) continue;
		while(v<=n&&find(v)==find(st[i])) v++;
		if(v>n) break;
		to[find(v)]=find(st[i]);
		cout<<i<<' '<<st[i]<<' '<<v<<'\n';
	}
	return 0;
}
```

---

### 题解 22：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：梦见云月（UID 920947）
- 发布时间：2025-02-09 19:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6zalcveb

### 思路：

简单并查集。

首先，我们按照题意，将一条线连的两个服务器合并在一起。

若已经合并在了一起，我们对这条边打上标记。

随后，我们会发现形成了 $k$ 个集合，显然每个集合中只会有一个点的权值和它所在的集合编号相同，我们通过枚举把这些点找出来，共有 $k$ 个，以便于进行后续操作。

钦定我们刚才所找出的第一个点为 $r$。

设立一个指针 $pos$，开始枚举所有有标记的边。

若这条边所属的集合没有被合并到第一个集合，即集合 $r$，我们直接进行合并。

否则，我们考虑沿着 $pos$ 向后拓展，若找到了一个还没有被合并过的集合则进行合并。

以上做法正确性显然。

### 代码：


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m;

struct node{
	int op,l,r;
}a[200005];

int fa[200006];
inline int find(int x){
	if (fa[x]!=x){
		fa[x]=find(fa[x]);
	}
	return fa[x];
}

int r[200005];

int tot;
int vis[200005];


signed main(){
	cin>>n>>m;
	for (int i=1;i<=n;i++){
		fa[i]=i;
	}
	for (int i=1;i<=m;i++){
		cin>>a[i].l>>a[i].r;		
		int u=find(a[i].l);
		int v=find(a[i].r);
		if (u!=v){
			fa[u]=v;
			a[i].op=0;
		}
		else{
			a[i].op=1;
		}
	}	
	for (int i=1;i<=n;i++){
		if (fa[i]==i){
			r[++tot]=i;
		}
	}
	if (tot==1){
		cout<<0;
		return 0;
	}
	cout<<tot-1<<endl;
	int pos=2;
	for (int i=1;i<=m;i++){
		if (a[i].op){
			if (find(a[i].l)!=r[1]){
				vis[find(a[i].l)]=1;
				fa[find(a[i].l)]=r[1];
				cout<<i<<' '<<a[i].l<<' '<<r[1]<<'\n';
			}
			else{
				while (vis[r[pos]]==1 && pos<=tot){
					pos++;
				}
				if (pos>tot){
					return 0;
				}
				cout<<i<<' '<<a[i].l<<' '<<r[pos]<<'\n';
				fa[r[pos]]=r[1];
				vis[r[pos]]=1;
			}
		}
	}
	return 0;
}
```

---

### 题解 23：题解：AT_abc392_e [ABC392E] Cables and Servers

- 作者：_Linver_（UID 706806）
- 发布时间：2025-02-15 14:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ctbqr6m3

考虑将服务器作为顶点、电缆作为边构成的图。

对于每个连通分量，找到属于它的顶点以及**多余**的边。

这通过 DFS 或 BFS 实现，也可以用并查集来完成。  

修改**多余**边的一端总是会减少连通分量的数量。反之，无论边如何修改，连通分量的数量最多只会改变一个。

因此，重复这种修改可以最小化所需的操作次数。

可以通过优先考虑具有更多**多余**边的连通分量来实现点。

```cpp
#include <bits/stdc++.h>
#include <atcoder/dsu>
#define int long long
using namespace std;
inline int read()
{
    int f = 0, ans = 0;
    char c = getchar();
    while (!isdigit(c))
        f |= c == '-', c = getchar();
    while (isdigit(c))
        ans = (ans << 3) + (ans << 1) + c - 48, c = getchar();
    return f ? -ans : ans;
}
void write(int x)
{
    if (x < 0)
        putchar('-'), x = -x;
    if (x > 9)
        write(x / 10);
    putchar(x % 10 + '0');
}
constexpr int N = 2e5 + 5;
int n, m;
pair<int, int> e[N];
signed main()
{
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    n = read(), m = read();
    atcoder::dsu d(n + 1);
    vector<int> id;
    for (int i = 1; i <= m; ++i)
    {
        int u = read(), v = read();
        e[i] = {u, v};
        if (d.same(u, v))
            id.emplace_back(i);
        else
            d.merge(u, v);
    }
    set<int> ldr;
    vector<tuple<int, int, int>> ans;
    for (int i = 1; i <= n; ++i)
        if (d.leader(i) == i)
            ldr.insert(i);
    for (int &i : id)
    {
        if (size(ldr) == 1)
            break;
        ldr.erase(d.leader(e[i].first));
        ans.push_back({i, e[i].second, *begin(ldr)});
        d.merge(d.leader(e[i].first), *begin(ldr));
        ldr.erase(begin(ldr));
        ldr.insert(d.leader(e[i].first));
    }
    write(size(ans)), putchar('\n');
    for (auto &[x, y, z] : ans)
        write(x), putchar(' '), write(y), putchar(' '), write(z), putchar('\n');
    return 0;
}
```

---

