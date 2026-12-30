# AT_joisc2018_k 図書館 (Library)

- 难度：提高+/省选−（difficulty=5）
- 标签：二分, 分治, 随机化
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joisc2018_k

## 题目描述

数百年后，JOI 城市已成废墟。探险家 IOI-chan 正在探索曾经建造图书馆的区域。根据勘探结果，已知以下信息：

- 图书馆的书架上共有 $N$ 本书。这些书从左到右排成一列。
- 这 $N$ 本书编号为 $1$ 至 $N$。但书架上书籍的排列顺序可能与书的编号顺序不同。
- 通过一次操作，可以一次性取走书架上连续放置的若干本书。

不幸的是，IOI-chan 未能在图书馆中找到旧书。但她发现了一台管理图书馆书架操作的机器。如果我们指定一个或多个书的编号并向机器发送查询，机器会返回仅取走这些书所需的最少操作次数。

IOI-chan 希望通过向机器发送查询来确定书架上书籍的排列顺序。然而，由于无论书籍顺序是正序还是倒序，机器返回的答案都相同，她无需指定书籍是从左到右还是从右到左排列。

由于机器年代久远，她最多只能向机器发送 20000 次查询。

**任务**

编写一个程序，通过向机器发送最多 20000 次查询，确定书架上书籍的排列顺序。无需指定书籍是从左到右还是从右到左排列。

### 实现细节

你需要实现以下函数。程序应包含函数定义 `int Query(const std::vector<int>& M);` 和 `void Answer(const std::vector<int>& res);`。程序不应当引入外部头文件。请使用不低于 C++17 的语言版本提交代码。

- `void Solve(int N)`

  对于每个测试用例，该函数将被调用一次。

  - 参数 $N$ 表示书架上书籍的数量 $N$。

你的程序可以调用以下函数。

- `int Query(const std::vector<int>& M)`

  - 如果指定了一个或多个书的编号，该函数返回仅取走这些书所需的最少操作次数。

  - 从书架上取走的书籍由参数 $M$ 指定，$M$ 是一个大小为 $N$ 的向量。对于每个 $i$（$1 \le i \le N$），若 $M[i-1] = 0$，则表示不取走第 $i$ 本书；若 $M[i-1] = 1$，则表示取走第 $i$ 本书。若 $M$ 的大小与 $N$ 不同，你的程序将被视为 **Wrong Answer [1]**。对于每个 $i$，$M[i-1]$ 的值应为 0 或 1。至少应存在一个 $i$（$1 \le i \le N$）满足 $M[i-1] = 1$。若以上两个条件中至少有一个未满足，你的程序将被视为 **Wrong Answer [2]**。若函数 `Query` 被调用超过 20000 次，你的程序将被视为 **Wrong Answer [3]**。

- `void Answer(const std::vector<int>& res)`

  - 使用此函数，你的程序应输出书架上书籍的排列顺序。无需指定书籍是从左到右还是从右到左排列。
  - 参数 $res$ 是一个大小为 $N$ 的向量，用于描述书架上书籍的排列顺序。对于每个 $i$（$1 \le i \le N$），从左数第 $i$ 本书的编号为 $res[i-1]$。若 $res$ 的大小与 $N$ 不同，你的程序将被视为 **Wrong Answer [4]**。$res[i-1]$ 应为介于 1 和 $N$ 之间的整数（含端点）。若此条件未满足，你的程序将被视为 **Wrong Answer [5]**。此外，整数 $res[0], res[1], \dots, res[N-1]$ 应互不相同。若此条件未满足，你的程序将被视为 **Wrong Answer [6]**。

当函数 `Solve` 结束时，若调用函数 `Answer` 的次数不等于 1，你的程序将被视为 **Wrong Answer [7]**。

若函数 `Solve` 所指定的书籍顺序与书架上实际的书籍顺序不同，你的程序将被视为 **Wrong Answer [8]**。无需指定书籍是从左到右还是从右到左排列。

**重要提示**

- 你的程序可以为内部使用实现其他函数，或使用全局变量。
- 你的程序不应使用标准输入和标准输出。你的程序不应以任何方式与其他文件通信。但你的程序可以向标准错误输出调试信息。

## 输入输出样例 #1

### 输入 #1

```
5
4
2
5
3
1
```

### 输出 #1

```

```

## 输入格式

从标准输入读取以下数据：

- 第一行包含整数 $N$，表示书架上书籍的数量。
- 接下来的 $N$ 行中，第 $i$ 行（$1 \le i \le N$）包含整数 $A_i$。这表示从左数第 $i$ 本书的编号为 $A_i$。

## 输出格式

当程序成功终止时，样例评测器将以下信息写入标准输出。（引号实际不会输出。）

- 若你的程序被视为正确，样例评测器将以如下格式输出调用函数 `Query` 的次数：“Accepted : 100.”
- 若你的程序被视为 **Wrong Answer**，样例评测器将以如下格式输出其类型：“Wrong Answer [1].”

若你的程序被视为多种类型的 **Wrong Answer**，样例评测器仅报告其中一种。

## 提示

### 样例 1 解释

调用 `Query({1,1,1,0,0})` 得到 $2$。再调用 `Answer({4,2,5,3,1})`。

在本题中，无需指定书籍是从左到右还是从右到左排列。因此，若你的程序调用 `Answer({1,3,5,2,4})`，且其参数顺序为逆序，仍被视为正确。

### 数据范围

所有输入数据满足以下条件。关于 $N$ 和 $A_i$ 的含义，请参见“样例评测器的输入”。

- $1 \le N \le 1000$。
- $1 \le A_i \le N$（$1 \le i \le N$）。
- $A_i \ne A_j$（$1 \le i < j \le N$）。

### 子任务

共有 2 个子任务。每个子任务的得分及额外约束如下：

**子任务 1（19 分）**

- $N \le 200$。

**子任务 2（81 分）**

无额外约束。

翻译由 Qwen3-235B 完成

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_joisc2018_k 図書館 (Library)

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-07-03 09:43
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/kijfntc5

~~最新研究发现，IOI-chan 和 星野アイ 都是爱酱。~~

[双倍经验](https://www.luogu.com.cn/article/f0mmo5p6)。本题需要头文件 `#include"library.h"`。

---

$n\le 1000$ 然后限制给 $20\times 1000$，看起来就像是给 $O(n\log n)$ 过的。

然后这个操作讲的东西，显然相邻可以一起取走，返回的是连续段的数量。

返回连续段的数量，那么如果有一大堆连续段你也不清楚真实结构，所以其实没有得到啥有意义的信息，但是可以拿来判相邻关系。

想一个暴力试试，考虑逐位进行确定。

首先我们把一个点给挖掉，询问剩下的所有点，如果没有中断那么说明这个点在边上。

从这个局面开始扩展，我们选择另一个点和这个起始点，此时我们可以利用相邻关系确定下一个节点。依次做下去就可以确定完整的结构了，操作次数 $O(n^2)$ 根本过不了。

考虑二分判断下一个节点所在的区间来优化。

我们对于一个询问集合把已经确定的点给踢掉询问一次，然后加上你要问相邻的这个点再询问一次，显然如果存在相邻点我们就不需要而外单独操作了，于是我们可以判断这个集合内是否存在相邻点。

操作次数 $O(n\log n)$，然后 $n$ 非常小怎么实现都可以。

区间要压一压把无用的二分给扔掉，不然会被卡饿啊。

```cpp
#include<bits/stdc++.h>
#include"library.h"
using namespace std;
int Query(const vector<int>&M);
void Answer(const vector<int>&res);
int query(vector<int>ve){
    int flc=3;
    for(int i:ve)flc&=i+1;
    if(flc==1)return 0;
    if(flc==2)return 1;
    return Query(ve);
}
bool chk(vector<int>ret,vector<int>ve,int l,int r,int x){
    for(int i=0;i<ve.size();i++)
    ve[i]=0;
    for(int i=l-1;i<r;i++)
    ve[i]=1;
    for(int i:ret)
    ve[i-1]=0;
    int flc=query(ve);
    ve[x-1]=1;
    return query(ve)==flc;
}
void Solve(int N){
    bitset<1005>vis;
    if(N==1){
        vector<int>ans;
        ans.push_back(1);
        Answer(ans);
        return;
    }
    vector<int>ret;
    vector<int>ask;
    for(int i=0;i<N;i++)
    ask.push_back(1);
    for(int i=0;i<N;i++){
        ask[i]=0;
        int flc=query(ask);
        if(flc==1){
            ret.push_back(i+1);
            vis[i+1]=1;
            break;
        }
        ask[i]=1;
    }
    for(int i=0;i+2<N;i++){
        int l=1,r=N;
        while(l<r){
            int mid=(l+r)>>1;
            if(chk(ret,ask,l,mid,ret[i]))r=mid;
            else l=mid+1;
            while(vis[l])l++;
            while(vis[r])r--;
        }
        ret.push_back(r);
        vis[r]=1;
    }
    bitset<1005>b;
    b.set();
    b[0]=0;
    for(int i:ret)b[i]=0;
    ret.push_back(b._Find_first());
    Answer(ret);
}
// 有句话叫做免钱的最贵。
// 这是句是在告诫他人，一般来说能免费到手的东西，之后都必须支出额外费用，结果付出比原本还多的代价。

// 虽然免费这个词听起来非常甜美诱人，虽然不用出钱具有至高无上的吸引力；
// 但是愿意免费提供，就代表对方能获得某种金钱之外的好处。

// 而那种时候，那些好处大多都会比金钱还要昂贵。

// 所以才说免钱的最贵。
```

---

### 题解 2：题解：AT_joisc2018_k 図書館 (Library)

- 作者：tybbs（UID 527303）
- 发布时间：2025-07-02 11:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n1ehh8pe

随机化做法。

我们尝试还原一条边。对于一个子图，我们可以通过询问结果判断这个子图的导出子图中是否有未还原的边。具体的，设询问结果为 $ans$，询问子图为 $S$，如果 $|S|-ans$ 不等于子图中已经还原的边的条数，那么还有未还原的边。

如果子图 $S$ 中还有未还原的边，随机把 $S$ 划分成 $X$ 和 $Y$，并判断 $X$ 和 $Y$ 中是否有未还原的边。如果有，递归下去；如果没有，重新随机。

直接实现上述做法发现大约需要 $25000$ 次操作，无法通过。可以加入以下剪枝：

1. 发现询问有少量重复。对询问子图的结果记忆化，操作数下降到 $22000$ 左右。
2. 如果一个点左右的边都被还原了，我们随机子图时不应该加入这个点。加入这个优化后，操作数降到 $18000$ 左右，可以通过。

[代码实现](https://loj.ac/s/2348102) 见此。

---

### 题解 3：什么是导出子图呢？

- 作者：NATO（UID 443649）
- 发布时间：2025-06-27 14:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t4x3cnfp

感觉这个翻译有点神秘啊。。。

题意即为有一个长度为 $n$ 的排列 $p$，$p_i$ 表示第 $i$ 本书在 $p_i$ 这个位置上，我们认为位置 $i$ 和 $i+1$ 是有边的，现在给定 $n$，你可以询问至多 $2\times10^4$ 次，每次选择一些书，交互库会告诉你这些书所在位置的导出子图连通块数量。

~~看懂了题是最困难的一步。~~

考虑这个次数大概是 $2n\log n+O(n)$ 的级别，猜测是一个二分加上别的什么东西。

考虑我们如何找到和一个位置相邻的书籍。

可以想到询问集合 $S$ 和 $S$ 加上这个位置，如果连通块数量相同，则 $S$ 内存在点与该位置相邻。借此我们可以设计出一个每次问一半的二分确定一个点的做法，时间复杂度 $2n\log n$。

最后你只要找到一个点的位置即可，考虑问 $n$ 次第 $i$ 次集合用除了 $i$ 以外的所有点，连通块数量为 $1$ 即为两边的一个，之后二分即可。

次数 $2n\log n+n$，随便过。

#### 代码：


```cpp
#include<bits/stdc++.h>
#define ll int
#include "library.h"
using namespace std;
bool vis[1005];
void Solve(int N)
{
	vector<ll>q(N),ans(N);
	if(N==1)
	{
		ans[0]=1;
		Answer(ans);
		return;
	}
	for(ll i=1;i<=N;++i)vis[i]=0;
	for(ll i=1;i<=N;++i)
	{
		for(auto &it:q)it=1;
		q[i-1]=0;
		if(Query(q)==1)
		{
			vis[i]=1,ans[0]=i;
			break;
		}
	}
	for(ll t=1;t<N;++t)
	{
		vector<ll>ls;
		for(ll i=1;i<=N;++i)if(!vis[i])ls.emplace_back(i);
		while(ls.size()!=1)
		{
			vector<ll>a,b;
			ll cot=0;
			for(auto it:ls)
				if(cot==(ll)ls.size()/2)
				b.emplace_back(it);
				else ++cot,a.emplace_back(it);
			for(auto &it:q)it=0;	
			for(auto it:a)q[it-1]=1;
			ll sz=Query(q);
			for(auto &it:q)it=0;
			q[ans[t-1]-1]=1;	
			for(auto it:a)q[it-1]=1;
			if(Query(q)==sz)swap(ls,a);
			else swap(ls,b);
		}
		ans[t]=ls[0];
		vis[ls[0]]=1;
	}
	Answer(ans);
}
```

---

### 题解 4：题解：AT_joisc2018_k 図書館 (Library)

- 作者：Purslane（UID 120947）
- 发布时间：2024-06-25 13:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d2s2q54y

# Solution

考虑找出每个数在排列中相邻的数。

有一个很朴素的想法：考虑集合 $S$，和另外一个不在 $S$ 中的元素 $x$。查询 $S$ 和 $S \cup \{x\}$，设结果为 $cnt1$ 和 $cnt2$。那么 $x$ 在 $S$ 中有 $cnt1+1-cnt2$ 个相邻元素。

不妨只找相邻的比他大的数。那么可能有 $0/1/2$ 个相邻。

那你想的就是直接二分，找到 $0$、$1$ 和 $2$ 的分界点，这样就可以找到和哪些数相邻。

但是你发现，二分中判断判断一次要消耗 $2$ 次询问，因此最后操作数是 $4 n \log_2 n$ 左右的，无法通过。

这时候使用整体二分即可，这样二分的过程中询问 $S$ 可以省下来。

总的询问次数变为：$O(n) + 2 n \log_2 n$，可以通过（$O(n)$ 是因为，你再整体二分第一层要询问 $1$ 次，第二层 $2$ 次，第三层 $4$ 次，……，最下面一层 $O(n)$ 次，求和还是 $O(n)$）

特判 $n=1$ 的情况。

```cpp
#include<bits/stdc++.h>
#include "library.h"
#define ffor(i,a,b) for(int i=(a);i<=(b);i++)
#define roff(i,a,b) for(int i=(a);i>=(b);i--)
using namespace std;
const int MAXN=1000+10;
int n,suf[MAXN];
vector<int> G[MAXN];
void solve(int l,int r,vector<pair<int,int>> vc) {
    if(l>r) return ;
    vector<pair<int,int>> legal;
    for(auto pr:vc) if(pr.second) legal.push_back(pr);
    if(l==r) {
        for(auto pr:legal) G[l].push_back(pr.first),G[pr.first].push_back(l);
        return ;
    }
    int mid=l+r>>1,cnt;
    vector<int> qr(n);
    ffor(i,mid+1,r) qr[i-1]=1;
    cnt=Query(qr);
    vector<pair<int,int>> L,R;
    for(auto pr:legal) {
        if(pr.first>=mid+1) R.push_back(pr);
        else {
            auto QR=qr;
            QR[pr.first-1]=1;
            int x=Query(QR);
            R.push_back({pr.first,cnt+1-x});
            L.push_back({pr.first,pr.second-(cnt+1-x)});
        }
    }
    solve(l,mid,L),solve(mid+1,r,R);
    return ;
}
vector<int> ans;
void output(int u,int lst) {
    ans.push_back(u);
    int sum=0;
    for(auto v:G[u]) sum+=v;
    if(sum!=lst) output(sum-lst,u);
    return ;
}
void Solve(int N) {
    n=N;
    if(n==1) return Answer({1}),void();
    vector<int> qr(n);
    ffor(i,1,n) qr[i-1]=1;
    ffor(i,1,n-1) suf[i]=Query(qr),qr[i-1]=0;
    suf[n]=1;
    vector<pair<int,int>> vc;
    ffor(i,1,n-1) vc.push_back({i,suf[i+1]+1-suf[i]});
    solve(1,n,vc);
    ffor(i,1,n) if(G[i].size()==1) return output(i,0),Answer(ans),void();
}
```

---

### 题解 5：JOISC2018K 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2023-12-08 12:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fm3wiqpi

# JOISC2018K 题解

[Problem Link](https://www.luogu.com.cn/problem/AT_joisc2018_k)

**题目大意**

> 交互器有一个 $1\sim n$ 的排列 $p$，你每次可以询问 $S$ 里的元素在 $p$ 上构成了几个连续段。
>
> 在 $20000$ 次询问内还原出排列。
>
> 数据范围：$n\le 1000$。

**思路分析**

考虑增量法，注意到询问 $S$ 和 $S\cup \{x\}$ 后连续段数的变化情况。

先用 $2n$ 次询问求出排列的一个端点。

然后动态维护已知前缀 $P$，对于未确定集合 $Q$，二分成两个集合 $(X,Q\text{\\}X)$，询问 $X$ 和 $P\cup X$ 即可知道 $X$ 里有没有前缀的下一个元素，不断操作即可。

交互次数 $2(n+n\log n)$，但事实上后面的 $\log |Q|$ 取不到 $10$，因此可以通过。

时间复杂度 $\mathcal O(n^2\log n)$。

**代码呈现**

```cpp
#include<bits/stdc++.h>
#include "library.h"
using namespace std;
void Solve(int N) {
	if(N==1) { Answer({1}); return ; }
	int st=-1;
	vector <int> rest;
	auto Adj=[&](int x,vector <int> V) -> int {
		vector <int> q(N,0);
		for(int v:V) q[v]=1;
		int d=Query(q);
		q[x]=1;
		return d-Query(q)+1;
	};
	for(int i=0;i<N;++i) {
		vector <int> V;
		for(int j=0;j<N;++j) if(i!=j) V.push_back(j);
		int t=Adj(i,V);
		if(t==1) { st=i,rest=V; break; }
	}
	vector <int> ans{st};
	while((int)ans.size()<N) {
		auto Ne=[&](int x,vector <int> V) -> int {
			while(V.size()>1) {
				int mid=V.size()>>1;
				vector <int> V0(V.begin(),V.begin()+mid),V1(V.begin()+mid,V.end());
				V=Adj(x,V0)?V0:V1;
			}
			return V[0];
		};
		int u=ans.back(),v=Ne(u,rest);
		rest.erase(lower_bound(rest.begin(),rest.end(),v));
		ans.push_back(v);
	}
	for(int &u:ans) ++u;
	Answer(ans);
}
```

---

### 题解 6：AT_joisc2018_k 図書館 (Library) 题解

- 作者：Rosaya（UID 191748）
- 发布时间：2023-06-15 09:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hmpg3jpu

### 题意

你需要实现函数 ```void Solve(int N)``` 来还原一个排列。

你可以使用 ```int Query(const std::vector<int>& M)``` 操作获取 $M$ 中所有点的导出子图的连通块数量。

你可以最多进行 $20000$ 次 ```Query``` 操作来还原整个序列。

### 思路

比较简单的题，对于 $i$ 来说，我们只需要求出与 $i$ 相连的所有点即可。

具体的，我们希望定位 $i<j$ 的边 $(i,j)$。

考虑分治，记 $f(i,l,r,k)$ 表示 $i$ 与 $[l,r]$ 中的 $k$ 个点相邻，其中 $k \in [0,2],i \le l \le r$。

若 $k=0$，则没有相邻点，可以直接退出。

若 $l=r$，则存在边 $(i,l)$。

否则记 $mid= \left\lfloor \dfrac{l+r}{2} \right\rfloor,S=[l,mid]$，先询问 $S$ 的连通块数量，再询问 $S \cup \{i\}$ 的连通块数量，就可以计算出 $i$ 与 $[l,mid]$ 中有几个点相邻，递归处理即可。

询问数量 $O(n \log n)$，常数比较小。

### 代码

```cpp
#include<bits/stdc++.h>
#include"library.h"
using namespace std;

int n;
vector<int> que,res,adj[1005];

inline void dfs(int u,int fa)
{
	res.push_back(u);

	for(int i=0;i<adj[u].size();i++)
	{
		int v=adj[u][i];

		if(v==fa)
			continue;

		dfs(v,u);
	}
}

inline void getstring(int l,int r)
{
	que.clear();

	for(int i=1;i<=n;i++)
	{
		if(l<=i&&i<=r)
			que.push_back(1);
		else
			que.push_back(0);
	}
}

inline void getans(int pos,int l,int r,int cnt)
{
	if(!cnt)
		return;

	if(l==r)
	{
		adj[pos].push_back(l);
		adj[l].push_back(pos);
		return;
	}

	int mid=(l+r)>>1;
	getstring(l,mid);
	int k=Query(que);
	que[pos-1]=1;
	int sum=k+1-Query(que);
	getans(pos,l,mid,sum);
	getans(pos,mid+1,r,cnt-sum);
}

inline void sol(int pos)
{
	getstring(pos+1,n);
	int k=Query(que);
	que[pos-1]=1;
	int sum=k+1-Query(que);
	getans(pos,pos+1,n,sum);
}

void Solve(int N)
{
	n=N;

	for(int i=1;i<n;i++)
		sol(i);

	for(int i=1;i<=n;i++)
	{
		if(adj[i].size()<2)
		{
			dfs(i,0);
			Answer(res);
			return;
		}
	}
}

```

---

