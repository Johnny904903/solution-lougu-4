# AT_abc488_d [ABC488D] Moving Rooms

- 难度：提高+/省选−（difficulty=4）
- 标签：搜索, 图论, 倍增, 拓扑排序, 基环树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc488_d

## 题目描述

$ N $  個の部屋があり、部屋  $ 1,2,\dots,N $  と番号が付けられています。 また  $ N $  人の人がいて、人  $ 1,2,\dots,N $  と番号が付けられています。

はじめ、各  $ i=1,2,\dots,N $  について人  $ i $  は部屋  $ i $  にいます。

以下の操作を考えます。

- 操作： $ i=1,2,\dots,N $  について同時に、現在部屋  $ i $  にいる人が全員部屋  $ P_i $  に移動する。

整数の組  $ (x,y)\ (1 \leq x \lt y \leq N) $  であって、以下の条件を満たすものの個数を求めてください。

- 条件：操作を  $ 1 $  回以上の好きな回数行うことで、人  $ x $  と人  $ y $  が同じ部屋にいるようにできる。

## 输入格式

入力は以下の形式で標準入力から与えられる。

> $ N $  $ P_1 $   $ P_2 $   $ \dots $   $ P_N $

## 输出格式

答えを出力せよ。

## 样例

### 样例输入 #1

```text
6
4 5 4 1 2 3
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
10
3 1 4 1 5 9 2 6 5 3
```

### 样例输出 #2

```text
9
```

### 样例输入 #3

```text
15
13 10 9 12 15 10 3 15 12 6 14 2 3 13 3
```

### 样例输出 #3

```text
49
```

## 提示

### Sample Explanation 1

条件を満たす組は  $ (1,3),(4,6) $  の  $ 2 $  つです。

例えば操作を  $ 1 $  回行うと、人  $ 1 $  は部屋  $ 1\to 4 $ 、人  $ 3 $  は部屋  $ 3\to 4 $  と移動します。 また操作を  $ 2 $  回行うと、人  $ 4 $  は部屋  $ 4 \to 1 \to 4 $ 、人  $ 6 $  は部屋  $ 6 \to 3 \to 4 $  と移動します。

### Constraints

- $ 2 \leq N \leq 2 \times 10^5 $
- $ 1 \leq P_i \leq N $
- 入力は全て整数

## 题解（共 20 篇，已抓取 20 篇）

### 题解 1：ABC488D 题解

- 作者：InterestingSoooul（UID 1378097）
- 发布时间：2026-12-13 15:07
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/qa23y0d0

# ABC488D 题解
竞选最复杂做法，$132$ 行史山代码，但思路还是很简单清晰的。

## 题意
$n(2 \le n \le 2 \times 10 ^ 5)$ 个人在 $n$ 个点，每一天，每个点 $i(1 \le i \le n)$ 都会跳到 $a_i$。求有多少对点在某一个时刻位置相同。

## 分析
$n$ 个点 $n$ 条边，说明是基环树（每个连通块中有一个环）的形态，同时每个点的出度为 $1$。根据样例 2 画图可得：

![](https://cdn.luogu.com.cn/upload/image_hosting/sg5rmakc.webp)

说明每个点在跳足够多次之后一定会跳到环里面，并在环里面一直转圈。那么设环长为 $x$，只要一对点进环的时间模 $x$ 意义下相等，那么一对点就符合题意。

对于每个连通块分别计算（判断连通块用并查集）：拓扑排序判环，计算进环的时间可以先建反图，再在环上任取一点，计算这个点按反图走到每个点的时间（可以 BFS 求最短路），并将最短路对环长 $x$ 取模，最后看每个 $y(0 \le y < x)$，计算有多少对点的最短路都为 $y$，累加答案即可。以样例二举例：

![](https://cdn.luogu.com.cn/upload/image_hosting/uh8uy6qn.webp)

## 代码
```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <algorithm>
using namespace std;

long long in[200002], dis[200002], cnt[200002], father[200002];
bool vis[200002], vis2[200002];
vector <long long> g[200002], gg[200002], v[200002];
queue <long long> q;

long long query(long long x) // 并查集板子
{
    if (father[x] == x)
    {
        return x;
    }
    father[x] = query(father[x]);
    return father[x];
}

void merge(long long x, long long y)
{
    x = query(x);
    y = query(y);
    father[x] = y;
}

int main()
{
	long long n;
	cin >> n; 
	for (long long i = 1; i <= n; ++i)
	{
        father[i] = i;
	}
	for (long long i = 1; i <= n; ++i)
	{
	      long long x;
        cin >> x;
        g[i].push_back(x);
        gg[x].push_back(i); // 反图
        in[x] += 1;
        merge(x, i); // 维护连通块
	}
	for (long long i = 1; i <= n; ++i)
	{
        father[i] = query(i);
        v[father[i]].push_back(i); // 每个连通块放进一个 vector
	}
    long long ans = 0;
    for (long long x = 1; x <= n; ++x)
    {
        if (vis2[x] == false) // 如果这个点没走过（即访问到了一个新连通块）
        {
            for (long long i = 0; i < v[father[x]].size(); ++i)
            {
                long long now = v[father[x]][i];
                if (in[now] == 0)
                {
                    q.push(now); // 拓扑排序
                }
            }
            long long len = v[father[x]].size();
          	while (q.size() > 0)
          	{
                long long now = q.front();
                q.pop();
                len -= 1; // 能访问到的点不在环里
                vis[now] = true;
                for (long long i = 0; i < g[now].size(); ++i)
                {
                    in[g[now][i]] -= 1; 
                    if (in[g[now][i]] == 0)
                    {
                        q.push(g[now][i]);
                    }
                }
          	}
            for (long long i = 0; i < len; ++i)
            {
                cnt[i] = 0; // 计算每个最短路的值出现了几次的数组
            }
            long long y;
            for (long long i = 0; i < v[father[x]].size(); ++i)
            {
                long long now = v[father[x]][i];
                if (vis[now] == false) // 随便找一个不在环里的点跑最短路
                {
                	y = now;
                	q.push(y);
                	break;
				}
            }
            for (long long i = 0; i < v[father[x]].size(); ++i)
            {
                long long now = v[father[x]][i];
                dis[now] = 1e9;
            }
            dis[y] = 0;
            while (q.size() > 0) // 反图上 BFS 求最短路
            {
                long long now = q.front();
                q.pop();
                if (vis2[now] == true)
                {
                    continue;
                }
                vis2[now] = true;
                for (long long i = 0; i < gg[now].size(); ++i)
                {
                    long long nxt = gg[now][i];
                    q.push(nxt);
                    dis[nxt] = min(dis[nxt], dis[now] + 1);
                }
            }
            for (long long i = 0; i < v[father[x]].size(); ++i)
            {
                long long now = v[father[x]][i];
                dis[now] %= len; // 对环长取模
                cnt[dis[now]] += 1; // 计数
            }
            for (long long i = 0; i < len; ++i)
            {
                ans += (cnt[i] - 1) * cnt[i] / 2; // 组合计数，计算最短路都为 i 的点的对数
            }
        }
    }
    cout << ans;
    
	return 0; // 完结撒花！！
} 
```

---

### 题解 2：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：zgfjyy2015（UID 1781973）
- 发布时间：2026-12-13 15:15
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/de8gylm8

# 思路
看到很多人都想到图论了。考试时我因为想到环去了，最后没打出来。这里提供一个更简单的思路：倍增。

注意到，操作次数足够多时，他一定会以固定的周期移动。那怎么实现无限次操作呢？显然使用倍增即可。
# 代码
```cpp
#include <bits/stdc++.h>

#define int long long
#define pi pair<int, int>
#define fis first
#define sec second
#define For(i, lt, rt) for (int i = lt; i <= rt; ++i)
#define Rep(i, lt, rt) for (int i = rt; i >= lt; --i)
#define ms(arr, val) memset(arr, val, sizeof arr)

using namespace std;

const int N = 2e5 + 5;

int n, p[N];
int st[N][25], ans[N];

signed main() {
    
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);

    cin >> n;

    for (int i = 1; i <= n; ++i) {
        cin >> p[i];

        st[i][0] = p[i];
    }

    for (int i = 1; i <= 20; ++i) for (int j = 1; j <= n; ++j) st[j][i] = st[st[j][i - 1]][i - 1];

    for (int i = 1; i <= n; ++i) 
        ans[st[i][20]]++;

    int res = 0;

    for (int i = 1; i <= n; ++i) res = res + (ans[i] - 1) * ans[i] / 2;

    cout << res;
    
    return 0;
}
```

---

### 题解 3：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-12-13 19:27
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ljt4kkiu

### 题目大意

有 $N$ 个人，初始时第 $i$ 个人在 $i$ 号房间。执行一次操作时，会将房间 $i$ 里的所有人移至房间 $P_i$。问有多少对人，在执行若干次操作后可以在一个房间里。

### $\mathcal{O}(n\log n)$

想象一次一次操作的动态过程。

我们发现，执行操作后，答案一定不会更劣。这是因为本来在同一个房间的人一定还会在同一个房间，只是会不断吞并进来新的人。

因此，只需要输出执行足够多次操作之后的答案数。接下来考虑我们到底要执行多少次操作。

将每一个转移关系看成一条边，从 $i$ 指向 $P_i$。整个图是一个基环树森林。

这个树的深度不超过 $N$。也就是说，当操作了 $N$ 次之后，所有人都会在环上。此时他们会不断地沿着环跑，不再并入新的结点，能遇上的早遇上了，遇不上的肯定遇不上。

因此我们只需要执行超过 $N$ 次的操作就行。考虑倍增，方式类似于倍增求 LCA 的预处理。

在执行完这些操作之后，如果一个节点上有 $x$ 个人，会对答案产生 $\frac{x(x-1)}{2}$ 的贡献，累加即可。

::::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define N 200005
int n;
int a[N][25];
int ans[N],sum;
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
	
    cin>>n;
    for (int i=1;i<=n;i++) cin>>a[i][0];
    for (int p=1;p<=21;p++) for (int i=1;i<=n;i++) a[i][p]=a[a[i][p-1]][p-1];
    for (int i=1;i<=n;i++) ans[a[i][21]]++;
    for (int i=1;i<=n;i++) sum+=ans[i]*(ans[i]-1)/2;
    cout<<sum;
    return 0;
}
```
::::

### $\mathcal{O}(n)$

如果你在追求更优的时间复杂度，或者只是跟我一样赛时饭堂了，这道题也是可以 $\mathcal{O}(n)$ 解决的。

接下来我们对于单独的一棵基环树考虑。

对于它的树部分，如果有两个节点深度相同，它们一定能遇上。并且，如果有两个点深度之差等于环长，它们也能遇上，因为先到的点已经转了一圈又回来了。

由此可知，如果两个点的深度模环长同余，它们一定能遇上。

我们断环为链，即删去一条环上边，则整个图变成一棵树。对于深度模环长同余的点，它们一定能遇上，否则不可能遇上。于是我们便可以统计答案。

接下来说一下代码的具体实现。

从任意一个点都能走到环上。而且对于它的反图，从环上任意一个点都能走到其他所有点。

于是我们先从任意一个点开始，在原图上 dfs，最终能找到一个环上的点。接下来再从这个环上的点开始，在反图上 dfs，沿途记录深度，以及自己属于哪个连通块。最后统计答案。

`a[i]` 表示题目所给的 $P_i$。  
`g` 是反图。  
`vis` 记录每个节点属于哪个连通块。  
`vis1` 是临时的，不是所有地方都有数，用于计算环长。  
`vis2` 记录深度。  
`len` 记录环长。  
`ans` 表示每个连通块里都有哪些节点。

::::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define N 200005
int n,m,sum;
int a[N];
vector <int> g[N],ans[N];
int vis[N],vis1[N],vis2[N],len[N]; 
void dfs2(int x,int cnt,int f){
	vis2[x]=cnt,vis[x]=f;
	for (int i=0;i<g[x].size();i++){
		int t=g[x][i];
		if (!vis2[t]) dfs2(t,cnt+1,f);
	}
}
void dfs1(int x,int cnt){
	if (vis1[x]) return len[x]=cnt-vis1[x],dfs2(x,0,x);
	vis1[x]=cnt;
	dfs1(a[x],cnt+1);
}
int c[N];
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
	
    cin>>n;
    for (int i=1;i<=n;i++) cin>>a[i],g[a[i]].push_back(i);
    for (int i=1;i<=n;i++) if (!vis2[i]) dfs1(i,1);
    for (int i=1;i<=n;i++) ans[vis[i]].push_back(i);
    for (int i=1;i<=n;i++){
    	for (int j=0;j<ans[i].size();j++){
    		int x=ans[i][j];
    		c[vis2[x]%len[i]]++;
		}
		for (int j=0;j<len[i];j++) sum+=c[j]*(c[j]-1)/2,c[j]=0;
	}
	cout<<sum;
    return 0;
}
```

::::

完结撒花！

---

### 题解 4：奇技淫巧

- 作者：zhangjizhi_zako（UID 723989）
- 发布时间：2026-12-13 14:53
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/h069fn8f

牛逼题。

---

$O(n)$ 的基环树都会，不说。

给出一种奇技淫巧的方法：

就是你可以发现，最后他们都在环上跑。

并且越到后面，人堆的数量会变少。

到了最后，就变成很多个人堆，并且他们永远不会再合并。

那你直接操作很多次不就行了吗？

想一想操作次数大概需要多少。

不难发现，一个人最多跳 $O(n)$ 次就会跳到一个环上。

那么操作 $n$ 次便一定可以满足。

怎么快速进行操作呢？直接倍增即可。

当然也不一定非要操作 $n$ 次，只要操作次数大于等于 $n$ 就没问题，直接跳 $2^{20}$ 次即可。

::::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+10;
int n,a[N][25],mx,pos[N],sz[N];
signed main()
{
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i][0];
	for(int j=1;j<=20;j++)
	{
		for(int i=1;i<=n;i++)
		{
			a[i][j]=a[a[i][j-1]][j-1];
		}
	}
	for(int i=1;i<=n;i++)
	{
		pos[i]=a[i][20];
		sz[pos[i]]++;
	}
	int ans=0;
	for(int i=1;i<=n;i++)
	{
		ans+=sz[i]*(sz[i]-1)/2;
	}
	cout<<ans;
}
```

::::

---

### 题解 5：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：lhm_gdf7nh8（UID 1046421）
- 发布时间：2026-12-13 09:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rp627g6m

# [ABC488D](https://atcoder.jp/contests/abc488/tasks/abc488_d)题解

## 题目大意
有 $N$ 个房间和 $N$ 个人，初始时人 $i$ 在房间 $i$。每次操作会**同时**将所有当前在房间 $i$ 的人移动到房间 $P_i$（即所有人按照一个固定的置换 $P$ 同步移动）。问有多少对 $(x,y)$（$x<y$），可以通过**若干次**该操作使两人最终处于同一个房间。

## Solution

两个人到达同一个房间之后就永远都会在一起。

显然在走很多步后所有人都会陷入一种“循环”，即不再对答案产生贡献。

直接用[倍增](https://oiwiki.org/basic/binary-lifting/)求出每一个人走 $2^{18}$ 步后所在的房间。

对于一个到达房间`A`的人，这个房间在他到达之前有 $\mathrm{cnt}_A$ 个人，他可以和这 $\mathrm{cnt}_A$ 个人各组成一对。

即对最终答案贡献 $\mathrm{cnt}_A$，再将该房间的人数更新为 $cnt_A+1$。

## [Code](https://atcoder.jp/contests/abc488/submissions/81463785)

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=200050;
ll ans,cnt[N];
int n,fa[N][19];
int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++){cin>>fa[i][0];}
    for(int i=1;i<=18;i++){
        for(int u=1;u<=n;u++){
            fa[u][i]=fa[fa[u][i-1]][i-1];
        }
    }
    for(int i=1;i<=n;i++){
        ans+=cnt[fa[i][18]]++;
    }
    cout<<ans<<'\n';
    return 0;
}
```

---

### 题解 6：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：Baiqiwei（UID 1359100）
- 发布时间：2026-12-13 14:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bs32kf45

# 题解：ABC488D 移动房间
[题目传送门](https://atcoder.jp/contests/abc488/tasks/abc488_d)
## 读题
将题目的输入抽象成一个图。\
给定一个 $N$ 个节点，每个节点出度只有 $1$ 的图。\
初始每个节点上站着一个人，每一秒，这些人同时向出边方向移动一条边。\
如果在某一秒，人 $x$ 和人 $y$ 相遇，则他们可以对答案产生贡献值 $1$，两个人最多只能产生一次贡献，此后的不会计算。
## 分析
每个节点出度只有 $1$，则一个点怎么走，最后都会陷入一个循环。在这个循环之前，它走的路径是树上的边，之后就一直在环里绕圈子。\
![image.png](https://cdn.luogu.com.cn/upload/image_hosting/mtbpb3tr.webp)
绘图工具：mspaint。\
因此，两个人一旦相遇，之后就永远在一起。在进入环之后，两个人一旦未能在一起，之后就永远保持一个距离，永远相遇不了。如果两个人不在同一个弱连通分量（有向图忽略边方向所得无向图的连通分量），则从一开始就永无相遇之时。\
这里每个弱连通分量单独考虑。\
确定一个相遇点至关重要，因为这种图，两个在同一弱连通分量上的人，相遇以后，一直在环内绕，会把环内的所有点反复走过无数次。\
这个相遇点在环上，目前来看，只有两个人到这个点的距离相等，才可相遇。\
真的吗？不，如图所示，点 $A$ 和点 $B$ 到 $C$ 距离不相等，最后也能相遇。
![image.png](https://cdn.luogu.com.cn/upload/image_hosting/ysra9iuj.webp)
注意到，$B$ 到 $C$ 的距离，可以是 $1$，也可以反复绕圈，即 $4,7,10,13,\cdots$，间隔是环长。\
也就是说，如果 $A$ 到相遇点的距离是 $x$，$B$ 到相遇点的距离是 $y$，环长为 $l$，那么 $x\equiv y\pmod l$，即 $x$ 和 $y$ 对 $l$ 同余。\
那好办，$x\bmod l=y\bmod l$。建反图，用正图拓扑，求所有在环上的点，用反图把在环上的没求过距离的点 DFS 求出到相遇点（这里选择环上编号最小的点）的距离和所属弱连通分量，然后根据每个环上点所属弱连通分量，求出每个弱连通分量的环长，最后根据每个点所属弱连通分量，和到环上编号最小的点的距离模环长的值，为这个点打上**标签**。统计每个弱连通分量内同一标签的点的数量，如果这个数量是 $x$，则答案累加 $\frac{x(x-1)}{2}$，也就是组合数 $x$ 个东西取出 $2$ 个不同的东西的方案数。
## 步骤
1. 读入。
2. 正图拓扑，求出哪些点在环上。
3. 反图环上点 DFS，求出距离、所属弱连通分量。
4. 求每个弱连通分量环上的点的数量，也就是环长。
5. 求每个弱连通分量上的点的**标签**，并统计。
6. 根据每个弱连通分量上的统计结果算出答案贡献。
7. 输出答案。
## 代码
:::info[展开以查看]
```cpp
#include<bits/stdc++.h>
using namespace std;
int in[200009],p[200009];
int dis[200009],vis[200009];
int bel[200009];
vector<int>rev[200009],block[200009];
int topo_q[200009],f,r,cnt;
void topo()
{
    while(f<r)
    {
        int tmp=topo_q[++f];
        int nxt=p[tmp];
        in[nxt]--;
        if(in[nxt]==0)topo_q[++r]=nxt;
    }
}
vector<int>cyc,c[200009];
void dfs(int i)
{
    vis[i]=1;
    for(int k:rev[i])
    {
        if(!vis[k])
        {
            bel[k]=bel[i];
            dis[k]=dis[i]+1;
            dfs(k);
        }
    }
}
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    int n;
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        cin>>p[i];
        rev[p[i]].push_back(i);
        in[p[i]]++;
    }
    f=r=0;
    for(int i=1;i<=n;i++)
    {
        if(!in[i])topo_q[++r]=i;
    }
    topo();
    //此时入度!=0的点是环上的点
    //每个联通分量只有一个环，穷举这个点，标记整个弱连通分量并求出距离
    //然后对于每个弱连通分量，环的长度L，统计tong[0-L-1](弱连通分量之间必须清空)，最后累计答案
    for(int i=1;i<=n;i++)
    {
        if(in[i])
        {
            cyc.push_back(i);
        }
        if(in[i] && !vis[i])
        {
            bel[i]=++cnt;
            dfs(i);
        }
    }
    for(int i=1;i<=n;i++)block[bel[i]].push_back(i);
    for(int i:cyc)
    {
        c[bel[i]].push_back(i);
    }
    long long ans=0;
    for(int i=1;i<=n;i++)
    {
        if(block[i].size()==0)continue;
        int len=c[i].size();
        const int LEN=len;
        int tong[LEN]={0};
        for(int k:block[i])
        {
            tong[dis[k]%len]++;
        }
        for(int i=0;i<len;i++)
        {
            ans+=1ll*tong[i]*(tong[i]-1)/2;
        }
    }
    cout<<ans;
}
```
:::
![image.png](https://cdn.luogu.com.cn/upload/image_hosting/4h8i1pv1.webp)
[Record](https://atcoder.jp/contests/abc488/submissions/81471914)\
请注意：每次新开一个桶数组会超时，所以要以环长为数组长度，所以要新开一个常量，以表示环长。更稳妥的做法是声明一个向量，构造时提前定好长度。
## 时空复杂度
### 时间复杂度
1. 读入，时间复杂度 $O(n)$。
1. 正图拓扑，求出哪些点在环上，每个点最多入队出队一次，时间复杂度 $O(n)$。
1. 反图环上点 DFS，求出距离、所属弱连通分量，求过的不再求，时间复杂度 $O(n)$。
1. 求每个弱连通分量环上的点的数量，也就是环长。此处求过的不再求，时间复杂度 $O(n)$。
1. 求每个弱连通分量上的点的标签，并统计，时间复杂度 $O(n)$。
1. 根据每个弱连通分量上的统计结果算出答案贡献，时间复杂度由环长而定，最坏情况 $O(n)$。
1. 输出答案，时间复杂度 $O(1)$。

总时间复杂度：$O(n)$。
### 空间复杂度
所有创建的普通数组，长度都在 $2\times10^5$ 左右，空间复杂度 $O(n)$。\
所有创建的向量，长度都在 $2\times10^5$ 左右，空间复杂度 $O(n)$。\
所有创建的向量数组，总元素个数不超过 $n$，因此空间复杂度 $O(n)$。

总空间复杂度：$O(n)$。
## 拓展
这道题中的这种图叫**基环树**，基环树指 $n$ 个点和 $n$ 条边构成的图。这里是有向图上的基环树。

有向图上基环树的性质：每个弱连通分量都有且只有一个环，且有任意棵树，每棵树的根节点都在环上。

---

### 题解 7：我太区了

- 作者：Oscar32（UID 927747）
- 发布时间：2026-12-13 13:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/krixmg37

题意就是每个房间的人可以跳一次到另一个房间。求有几个 $(x,y)$ 满足 $x$ 和 $y$ 可以在任意多次跳跃在同一个房间。

首先发现最多跳 $n$ 次就能跳到同一房间，如果没有跳到就永远不会相遇。但是如果模拟 $n$ 次跳跃一定会超时。

再发现如果两人在某次跳跃后相遇，那么之后的跳跃它们一定会在同一个房间。所以无需模拟 $n$ 次，只需倍增，枚举 $j$，查看跳跃 $2^j$ 次之后有几个人相遇，稍微容斥一下就行了。

定义 $f[i][j]$ 为 $i$ 号房间的人跳跃 $2^j$ 能够跳到的地方。转移就是 $f[i][j]=f[f[i][j-1]][j-1]$。$f[i][0]$ 为输入的 $P_i$。

代码如下。
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n,st[200010][21],ans=0,lst=0;
int cnt[200010];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>st[i][0];
	}
	for(int j=1;j<=20;j++){
		for(int i=1;i<=n;i++){
			st[i][j]=st[st[i][j-1]][j-1];
		}
	}
	for(int j=0;j<=20;j++){
		for(int i=1;i<=n;i++) cnt[i]=0;
		for(int i=1;i<=n;i++) cnt[st[i][j]]++;
		int now=0;
		for(int i=1;i<=n;i++) now+=cnt[i]*(cnt[i]-1)/2;
		ans+=now-lst;
		lst=now;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 8：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：hwq202314（UID 1187280）
- 发布时间：2026-12-13 11:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/828ah27n

```
虽然我已经退役了，但我也要每周六打一场ABC！
```

::::info[Fun Fact]

怎么大家代码都这么短啊。

怎么都是 $O(n\log n)$ 的做法啊。

怎么 $O(n\log n)$ 跑得比我 $O(n)$ 还快啊。

哦，建图太慢导致的，怒了，怎么 $n \le 2 \times 10^5$，那我写了这么一坨 $O(n)$ 又是为了什么？

看来得写一篇题解发泄一下了。

::::

::::info[中文题意]

共有 $n$ 间编号为 $1,2,\dots,n$ 的房间。此外，还有 $N$ 名编号为 $1,2,\dots,n$ 的人。

初始时，对于每个 $i=1,2,\dots,n$ ，第 $i$ 个人位于房间 $i$ 中。

考虑以下操作。

- 操作：对于 $i=1,2,\dots,N$ 个人，当前位于房间 $i$ 的所有人同时移至房间 $p_i$ 。

求满足以下条件的整数对 $(x,y)\ (1 \leq x \lt y \leq N)$ 的个数。

- 条件：通过执行该操作任意次数（至少一次），可以使人员 $x$ 和人员 $y$ 处于同一房间。

::::

下面给出一种 $O(n)$ 做法。

看完题之后肯定能想到建一张有向图：原图中每个点 $i$ 指向 $p_i$。因为每个点出度都是 $1$，所以每个连通分量是一棵内向基环树——恰好包含一个环，环上挂着若干棵树。

这张图上可能会有环，环上每个位置的点无论操作多少遍都不会到达同一个位置。原因是环上的移动是一个循环置换，两个不同环点在同步操作下距离保持不变，因此永远不会重合。

那些初始不在环上的点（下面称为叶子）经过一定操作后一定会到达最近环上一点，而且距离唯一。

那我们可以先把叶子找出来，然后剩下的一定是环上的点。具体地，在原图上统计每个点的入度，用拓扑排序不断删去入度为 $0$ 的点，最后剩下的点就是所有环点。

我们给环上每个点 $i$ 设置一个时间戳 $pos_i$，按环的顺序依次编号为 $0,1,\dots,L-1$，其中 $L$ 为环长。对于叶子节点 $a$，设它沿原图方向第一次到达的环点为 $b$，距离为 $dis_{a,b}$，则定义
$$
pos_a=(pos_b-dis_{a,b})\bmod L.
$$

然后统计有多少个点的 $pos$ 相同。因为同一基环树中，经过足够多步后，两个点的位置分别为
$$
(t+pos_x)\bmod L,\qquad (t+pos_y)\bmod L,
$$
它们能到达同一个房间当且仅当 $pos_x=pos_y$。不同基环树中的点则永远不可能同房。

所以如果有 $c$ 个点的 $pos$ 相同，那么对答案的贡献值就是从这 $c$ 个点中取 $2$ 个点的方案数，即
$$
\binom{c}{2}=\frac{c(c-1)}{2}.
$$
对每个基环树分别统计并累加即可。

这道题就这么解决了。每个点遍历次数是 $O(1)$ 的，所以时间复杂度就是 $O(n)$ 的。

为了方便求 $dis_{a,b}$，代码中建的是反向图，即 $p_i \to i$ 建边。

::::success[[AC](https://atcoder.jp/contests/abc488/submissions/81468494) 代码]
```cpp
// Problem: D - Moving Rooms
// Contest: AtCoder - AtCoder Beginner Contest 488
// URL: https://atcoder.jp/contests/abc488/tasks/abc488_d
// Memory Limit: 1024 MB
// Time Limit: 2000 ms

#include <bits/stdc++.h>

namespace Qwarth {

using i64 = long long;

const int N = 200007;

int n;
int p[N], ind[N], q[N], pos[N], c[N];
int hd[N], nx[N], go[N], idx;
std::pair< int, int > q2[N];

void main() {
	std::cin >> n;
	for (int i = 1; i <= n; ++i) {
		std::cin >> p[i];
		++ind[p[i]];
		nx[++idx] = hd[p[i]], go[idx] = i, hd[p[i]] = idx;
		pos[i] = -1;
	}
	int hh = 1, tt = 0;
	for (int i = 1; i <= n; ++i) {
		if (!ind[i]) {
			q[++tt] = i;
		}
	}
	while (hh <= tt) {
		int u = q[hh++];
		if (!--ind[p[u]]) {
			q[++tt] = p[u];
		}
	}
	i64 ans = 0;
	for (int i = 1; i <= n; ++i) {
		if (!ind[i] || ~pos[i]) {
			continue;
		}
		int L = 0, cur = i;
		hh = (tt = 0) + 1;
		do {
			c[pos[cur] = L++] = 1;
			q2[++tt] = { cur, pos[cur] };
			cur = p[cur];
		} while (cur ^ i);
		while (hh <= tt) {
			auto [u, t] = q2[hh++];
			t = !t ? L - 1 : t - 1;
			for (int x = hd[u]; x; x = nx[x]) {
				if (!ind[go[x]]) {
					++c[t];
					q2[++tt] = { go[x], t };
				}
			}
		}
		for (int j = 0; j < L; ++j) {
			ans += 1LL * c[j] * (c[j] - 1) / 2;
		}
	}
	std::cout << ans << '\n';
}
}  // namespace Qwarth

int main() {
	// freopen(".in", "r", stdin);
	// freopen(".out", "w", stdout);
	std::ios::sync_with_stdio(false);
	std::cin.tie(nullptr);
	int _T = 1;
	// std::cin >> _T;
	while (_T--) {
		Qwarth::main();
	}
	return 0;
}
```
::::

其实还有一种不用建图的写法，代码短并且常数小，思路大致相同，放在下面了。

::::success[更厉害的写法]
```cpp
// Problem: D - Moving Rooms
// Contest: AtCoder - AtCoder Beginner Contest 488
// URL: https://atcoder.jp/contests/abc488/tasks/abc488_d
// Memory Limit: 1024 MB
// Time Limit: 2000 ms

#include <bits/stdc++.h>

namespace Qwarth {

using i64 = long long;

const int N = 200007;

int n;
int p[N], d[N], q[N], pos[N], pre[N], c[N];

void main() {
	std::cin >> n;
	for (int i = 1; i <= n; ++i) {
		std::cin >> p[i];
		++d[p[i]];
	}
	int hh = 1, tt = 0;
	for (int i = 1; i <= n; ++i) {
		if (!d[i]) {
			q[++tt] = i;
		}
	}
	while (hh <= tt) {
		int u = q[hh++];
		if (!--d[p[u]]) {
			q[++tt] = p[u];
		}
	}
	for (int i = 1; i <= n; ++i) {
		if (d[i]) {
			pos[i] = i, pre[p[i]] = i;
		}
	}
	while (tt) {
		int u = q[tt--];
		pos[u] = pre[pos[p[u]]];
	}
	i64 ans = 0;
	for (int i = 1; i <= n; ++i) {
		ans += c[pos[i]]++;
	}
	std::cout << ans << '\n';
}
}  // namespace Qwarth

int main() {
	// freopen(".in", "r", stdin);
	// freopen(".out", "w", stdout);
	std::ios::sync_with_stdio(false);
	std::cin.tie(nullptr);
	int _T = 1;
	// std::cin >> _T;
	while (_T--) {
		Qwarth::main();
	}
	return 0;
}
```
::::

::::info[AI 使用说明]

由于我原文很多地方过于口语化，本题解在写作完成后使用 DeepSeek 进行了润色。我保证我在文章中的贡献不低于 Deepseek 的贡献。

::::

---

### 题解 9：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：Timmy1224（UID 738368）
- 发布时间：2026-12-13 11:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ywk49tyx

发现可以将题目抽象成一个基环森林，在不同的基环树上的点不会相遇，于是一个个考虑。对于同一个基环树上的人，最终都会走到环上，而且两个人相遇之后就不会分开。所以看环上的每个点，最终会有多少人即可。

具体实现如下：先拓扑排序或 dfs 找到基环树的环，然后遍历环上每个点的子树，计算子树上的点会和环上的哪个点相遇，将那个点的 $cnt$ 加一。$cnt$ 数组就是环上点最终会有的人数。设一个基环树的环有 $m$ 个点，那么这颗基环树的贡献就是 $\sum_{i=1}^{m} \frac{cnt_i \times (cnt_i - 1)}{2}$，将所有贡献加起来就好了。

因为每棵基环树点数之和为 n，所以时间复杂度是 $O(n)$。

```cpp line-numbers
#include <bits/stdc++.h>

using namespace std;
typedef long long ll;

const int N = 500010;
int n, e[N], cnt[N];
bool vis[N], vis2[N];
vector<int> p, rev[N];

void dfs(int u, int &U, bool &ok) {
	vis[u] = true;
	if(!vis[e[u]]) {
		dfs(e[u], U, ok);
		if(ok) p.push_back(u), vis2[u] = true;
		if(u == U) ok = false;
	}
	else {
		p.push_back(u), vis2[u] = true, U = e[u];
		if(u == U) ok = false;
	}
}
void dfs2(int u, int id, int dep, int sz) {
	vis[u] = true;
	cnt[((id - dep) % sz + sz) % sz]++;
	for (auto v : rev[u]) if(!vis2[v])
		dfs2(v, id, dep + 1, sz);
}
void TEST() {
	scanf("%d", &n);
	for (int i = 1; i <= n; i++) {
		int j; scanf("%d", &j);
		e[i] = j; rev[j].push_back(i);
	}
	ll ans = 0;
	for (int i = 1; i <= n; i++) if(!vis[i]) {
		int U = -1; bool ok = true;
		p.clear(); dfs(i, U, ok);
		reverse(p.begin(), p.end());
		int sz = p.size();
		for (int j = 0; j < sz; j++) cnt[j] = 0;
		int id = 0;
		for (auto j : p) dfs2(j, id, 0, sz), id++;
		for (int j = 0; j < sz; j++)
			ans += 1ll * cnt[j] * (cnt[j] - 1) / 2ll;
	}
	printf("%lld\n", ans);
}

int test = 1;
int main () {
	//scanf("%d", &test);
	for (; test--; ) TEST();
	return 0;
} 

```

---

### 题解 10：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：pressure（UID 753944）
- 发布时间：2026-12-13 08:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p51xc9in

### 题目大意

每一次操作时每一个房间 $i$ 的所有人转移至 $p_i$ 房间，问对于每两个人而言，经过若干次操作后是否能到一个房间

### 思路推导

注意到这题是所有人转移到另一个房间，也就是两个经过若干次操作能到一起人再经过更多次操作还是会在同一个房间。

那么我们又会发现，这是一个有 $n$ 个节点 $n$ 条边的有向图，那么不难想到这是一个基环树，而且是一个基环树森林，每一个基环树为内向基环树。

如果我们按照房间的转移，让房间 $i$ 指向 $p_i$，那假设经过了 $n$ 次操作（可以证明最少只需要  $n$ 次）后，会发现所有的人都在环上跑，所以我们只需要记录每一个点经过多次操作后的相位（也就是在环上的顺序）。

那这题就简单了，最开始我们用拓补排序剥掉非环的点，记录剥掉的顺序，之后我们把每一个环遍历一遍，记录相位，之后按照剥掉的顺序倒着循环，每一个点到环上的距离为 $a$，那么相当于是在环上后退了 $a$ 步，相位减去 $a$ 就行了。

最后我们记录每一个点所在的环和相位，把环和相位都相等的点记录，如果某一个环和相位有 $x$ 个点相同，那么贡献就是 $\frac {x(x-1)}{2}$，最后相加所有贡献就行。

### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,p[200010],in[200010],d[200010],h,t,cc,ans,orcine,u,z,cid[200010],ph[200010],ln[200010],ix[200010];
map<pair<int,int>,int> mp;
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        cin>>p[i];
        in[p[i]]++;
    }
    h=1;t=0;
    for(int i=1;i<=n;i++)
    {
        if(in[i]==0) d[++t]=i;
    }
    while(h<=t)
    {
        u=d[h++];
        in[p[u]]--;
        if(in[p[u]]==0) d[++t]=p[u];
    }
    cc=0;
    for(int i=1;i<=n;i++)
    {
        if(in[i]>0)
        {
            cc++;
            u=i;z=0;
            while(in[u]>0)
            {
                in[u]=0;
                cid[u]=cc;
                ix[u]=z;
                z++;
                u=p[u];
            }
            ln[cc]=z;
            u=i;
            do
            {
                ph[u]=ix[u];
                u=p[u];
            }
            while(u!=i);
        }
    }
    for(int i=t;i>=1;i--)
    {
        u=d[i];
        cid[u]=cid[p[u]];
        ph[u]=(ph[p[u]]-1+ln[cid[u]])%ln[cid[u]];
    }
    for(int i=1;i<=n;i++)
    {
        mp[make_pair(cid[i],ph[i])]++;
    }
    for(map<pair<int,int>,int>::iterator it=mp.begin();it!=mp.end();++it)
    {
        ans+=it->second*(it->second-1)/2;
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 11：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：jqQt0220（UID 678175）
- 发布时间：2026-12-14 15:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6vlra7op

考虑直接按题意建图。这个图每个点出度都为 1，并且从任意一个点开始一定会走到确定的一个环里。显然几个人聚合后不可能再分开了，所有人进入环之后也不会有别人加入。所以只需要考虑足够多次操作（大概 $n$ 次就够了）之后每个位置聚了多少人。

设一个位置最后聚了 $x$ 人，那么就有 $C_x^2=\dfrac{x(x-1)}{2}$ 对。至于怎么求最后每个位置的人数，考虑倍增，设 $f(i,j)$ 表示从 $i$ 开始走 $2^j$ 步到达的地方，$f(i,0)=p_i$，转移为 $f(i,j)=f(f(i,j-1),j-1)$。最后取一个比较大的 $j$（比如 $24$）计算每个 $f(i,j)$ 出现次数即可。

时间复杂度 $O(n\log n)$。

::::success[代码]
```cpp
#define ll long long
typedef pair<int,int> pii;
const int _mxn=2e5+5;
int n,nx[_mxn][32];
ll cnt[_mxn];
int main()
{
    ___();
    cin>>n;
    for(int i=1;i<=n;i++)
        cin>>nx[i][0];
    for(int j=1;j<=24;j++)
        for(int i=1;i<=n;i++)
            nx[i][j]=nx[nx[i][j-1]][j-1];
    for(int i=1;i<=n;i++)
    {
        cnt[nx[i][24]]++;
    }
    ll ans=0;
    for(int i=1;i<=n;i++)
    {
        ans+=cnt[i]*(cnt[i]-1)/2;
    }
    cout<<ans<<endl;
    return 0;
}
```
::::

---

### 题解 12：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：lsrsrl（UID 900910）
- 发布时间：2026-12-14 12:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i75hxv03

### 思路

注意到操作 $n$ 次操作以后，就会无限陷入循环。（因为在第 $n+1$ 次操作时，有抽屉原理，每个人必然跳到之前跳过的一个房间）且不可能再有新的人进入别人的房间，因此我们只需要考虑执行 $n$ 次操作即可。

如果纯模拟，就是 $O(n^2)$ 的复杂度，显然是不能接受的。

考虑使用倍增的做法，第 $i$ 次尝试跳 $2^i$ 次。

问题：如何预处理跳每个人 $2^i$ 次的操作？

又注意到，$2^i=2^{i-1}+2^{i-1}$，所以跳 $2^i$ 次等于 跳两个 $2^{i-1}$ 次。

递推式：
```cpp
	for (int i = 1; i <= 20; i++)
		for (int j = 1; j <= n; j++) pp[i][j] = pp[i - 1][pp[i - 1][j]];
  ```

我们又知道跳一次的结果，所以我们能推出跳 $2^i$ 次的结果。

又有 $n$ 的二进制拆分唯一，所以能通过若干次 $2^i$ 跳跃推出来跳 $n$ 次的结果。

最后统计每个房间的人数，每个房间内的所有人都是可以互相到达的。所以最后的答案就是 $C_{\text{x}}^{2}$，其中 $x$ 为房间人数。

时间复杂度 $O(n \log n)$。

::::success[code]
```cpp
#include <bits/stdc++.h>
#define int long long

const int N = 2e5;
using namespace std;

int n, ans;
int cnt[N + 5];
int p[N + 5];
int ren[N + 5];
int pp[25][N + 5];
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> p[i];
	for (int i = 1; i <= n; i++) ren[i] = i;
	for (int i = 1; i <= n; i++) pp[0][i] = p[i];
	for (int i = 1; i <= 20; i++)
		for (int j = 1; j <= n; j++) pp[i][j] = pp[i - 1][pp[i - 1][j]];
	int now = 0;
	int nn = n;
	while (n > 0) {
		if (n % 2 == 0) {
			n /= 2;
			now++;
			continue;
		}
		for (int i = 1; i <= nn; i++) ren[i] = pp[now][ren[i]];
		n /= 2;
		now++;
	}
	for (int i = 1; i <= nn; i++) cnt[ren[i]]++;
	for (int i = 1; i <= nn; i++) ans += cnt[i] * (cnt[i] - 1) / 2;
	cout << ans<< "\n";
	return 0;
}
```

---

### 题解 13：题解 --- AT_abc488_d [ABC488D] Moving Rooms

- 作者：TCLD（UID 1493836）
- 发布时间：2026-12-14 09:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uqlipsg2

### $\mathcal{Analysis}$

不难发现，按照移动方向建边后是**内向基环树**森林，转移的次数足够多（比如 $n$ 次），就不会再两个不在一起的人变成在一起的情况。于是，对于每个人，看看他走 $n$ 步之后在哪里，就把他到达的房间 $sz$ 加一。答案即为

$$
\sum_{i=1}^{n}\frac{sz_{i}(sz_{i}-1)}{2}.
$$

具体如何求节点 $i$ 走 $n$ 步之后在哪里？可以一个基环树一个基环树处理。先处理出每个点对应的环上的祖先、这个点的深度、环上有哪些节点（按边指示的顺序）、节点对应的环上的编号（与环上储存的节点形成映射）、环的大小。用 $n$ 减去深度即为剩余步数 $rem$，然后从祖先开始，利用取模算出走 $rem$ 步到达的点。为了方便取模，储存环上的点时下标可以从 $0$ 开始。

### $\texttt{Code}$

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
#define pb push_back

const int MAXN = 200005;

int n, to[MAXN], ind[MAXN], ances[MAXN], dpt[MAXN], pos[MAXN];
vector<int> graph[MAXN], vis, cir;
queue<int> q;
bool inc[MAXN];
ll sz[MAXN], ans;

void dfs(int u, int d, int anc) {
	dpt[u] = d, ances[u] = anc; vis.pb(u);
	for (int& v : graph[u]) {dfs(v, d + 1, anc);}
}

int main() {
	cin.tie(0)->sync_with_stdio(0);
	cin >> n;
	for (int i = 1; i <= n; i++) {cin >> to[i]; ind[to[i]]++;}
	for (int i = 1; i <= n; i++) {if (!ind[i]) {q.push(i);}}
	while (q.size()) {
		int u = q.front(); q.pop();
		int v = to[u]; if (!--ind[v]) {q.push(v);}
	}
	for (int i = 1; i <= n; i++) {
		if (ind[i]) {inc[i] = 1;}
		else {graph[to[i]].pb(i);}
	}
	for (int i = 1; i <= n; i++) {
		if (inc[i]) {
			vis.clear(); cir.clear();
			int csz = 0;
			for (int u = i; inc[u]; inc[u] = 0, u = to[u])
				{dfs(u, 0, u); pos[u] = csz++; cir.pb(u);}
			for (int& u : vis)
				{sz[cir[(pos[ances[u]] + n - dpt[u]) % csz]]++;}
		}
	}
	for (int i = 1; i <= n; i++) {ans += sz[i] * (sz[i] - 1) / 2;}
	cout << ans << "\n";
	return 0;
}
```

---

### 题解 14：ABC488D 题解

- 作者：qiuzhouyiiii（UID 1638505）
- 发布时间：2026-12-12 21:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/36qj5ui4

场上写的线性做法。

显然 $i \to p_i$ 连一条边的话会构成一堆内向基环树，一直走的话会在环上跑，那么造成贡献的就会是最终到环上时一起走的人。

对于每一个连通块分别处理，假设环上有 $m$ 个点，先给这些点按走的顺序编号 $0,1,\cdots,m-1$。对于挂在环上的树上的点，设 $num_u$ 为 $u$ 到环上时，遇到了初始就在环上跑的 $num_u$ 号人。那么就有 $num_u = (num_{fa}-1) \bmod m$，因为要多花一次移动到环上，自然遇到的就是环上的上一个。有点绕可以画样例的图理解一下，这个 $num_u$ 可以树上递推求出。

然后如果和 $i$ 一起走的有 $b_i$ 个，答案就要加上 $b_i \times (b_i-1)/2$，这里需要建一个桶，由于 $\sum m \le n$，直接枚举 $i$ 计算和清空也不会爆。

实现上有一些细节。可以使用拓扑排序把在环上的点找到，对于不在环上的点 $i$，在另一个图上连 $p_i \to i$ 方便树形 DP。其余就是要注意每找一个连通块要清空一些东西，具体细节见代码。

时间复杂度 $O(n)$。

Code：https://atcoder.jp/contests/abc488/submissions/81443817.

---

### 题解 15：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：zhangruotian（UID 1683313）
- 发布时间：2026-12-13 11:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/374hmxt5

这里提供一个 $O(n)$ 的~~臭而长~~做法

# 思路

对每个 $i \to P_i$ 建边有向边，再存反图。

考虑每个弱连通块单独处理。

可以证明每个弱连通块里**有且只有一个**环。

::::info[证明过程在这里]
这是一个**函数图**，如果知道函数图的可以跳过。

如果有两个环（多个也一样），那么这两个环之间肯定有一条路径。

这条路径的特点是这是一条单向的链。

如图所示：

![链.png](https://cdn.luogu.com.cn/upload/image_hosting/et2uxm0m.webp)

为什么不会出现两个方向的边都有呢？这是因为一个点只对应唯一一个后继。所以这个叫函数图的原因就是它跟函数的每一个 $x$ 都对应唯一一个 $y$。

由于它的方向很有秩序，令 $S$ 表示这条链的起点，如图的点 $1$ 和 $6$。

那么这个 $S$ 会接其中一个环。那么我们会发现，这个点就会有两个后继，此处不论环的方向。如图：

![环.png](https://cdn.luogu.com.cn/upload/image_hosting/0vyxe4aw.webp)

路径上标了 $1$ 的说明 $S$ 连接了两个后继。

多个环也是这样。

根据抽屉原理，可以发现一个弱连通块里一定有一个环。证毕
::::

那么一个弱连通块一定这样的：

1. 一个环
2. 环上每个节点都反向挂一个树，每个树之间不相交。

先在原图上拓扑找环。找到一个环之后。将每个环上的节点记录下来。反向跑 BFS。记录每个点是从环上哪个走来的，记作 $rt_x$，$x$ 是当前节点编号。这里的 $rt_x$ 不是环上点的编号，而是从 $0$ 到 $L-1$ 重新编号的（这里的 $L$ 是环长），方便后面取模统计答案。

如果你看了证明过程，那么第二个图的第一个例子 $S$ 对应 $0$，$A$ 对应 $1$，以此类推。循环同构是等价的。

同时还要记录走过来的步数，记作 $dst_x$。

观察一对 $(x,y)$ 能否相遇。设走了 $k$ 步，此时两个人都已经上环了。那么 $x$ 应该在 $(rt_x+k-dst_x) \bmod L$，$y$ 在 $(rt_y+k-dst_y) \bmod L$。那么可以得出，如果：

$$
(rt_x+k-dst_x) \equiv (rt_y+k-dst_y) \pmod L
$$

那么两个人就能相遇。

对上面式子左右两边同时消掉 $k$，得：

$$
(rt_x-dst_x) \equiv (rt_y-dst_y) \pmod L
$$

记录一下每个余数的个数，统计答案即可。

::::success[[AC code](https://atcoder.jp/contests/abc488/submissions/81448098)]
```cpp
// Copyright 2026 (C) FFT_lg2
//All rights reserved
#include<bits/stdc++.h>
using namespace std;

#define int long long
template<class T>
void gmax(T &x,T y){x=max(x,y);}
template<class T>
void gmin(T &x,T y){x=min(x,y);}

vector<int> g[200005];

void solve(){
    int n;cin>>n;
    vector<int> p(n+1),d(n+1);
    for(int i=1;i<=n;i++) {
        cin>>p[i];
        g[p[i]].push_back(i);
        d[p[i]]++;
    }
    auto que_cl=[&](queue<int> &que){while(que.size()) que.pop();};
    queue<int> q;
    for(int i=1;i<=n;i++) if(!d[i]) q.push(i);
    while(q.size()){
        int x=q.front();q.pop();
        if(!(--d[p[x]])) q.push(p[x]);
    }
    int ans=0;
    vector<int> vis(n+1),dst(n+1),rt(n+1);
    for(int i=1;i<=n;i++) if(!vis[i]&&d[i]){
        vector<int> cyc;
        int cur=i;
        while(!vis[cur]) cyc.push_back(cur),vis[cur]=1,cur=p[cur];
        que_cl(q);
        int cc=0;
        for(auto cp:cyc) q.push(cp),rt[cp]=cc++;
        vector<int> cnt(cc);
        while(q.size()){
            int x=q.front();q.pop();
            int mod=(rt[x]-dst[x]%cc+cc)%cc;
            cnt[mod]++;
            for(auto y:g[x]) if(!vis[y])
                dst[y]=dst[x]+1,rt[y]=rt[x],q.push(y);
        }
        for(auto xx:cnt) ans+=(xx-1)*xx/2;
    }
    cout<<ans<<endl;
}

signed main(){
    cin.tie(0)->sync_with_stdio(0);
    solve();
}
```
::::

---

### 题解 16：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：wht_1218（UID 1065052）
- 发布时间：2026-12-13 10:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nhjrdwv2

神秘基环树做法。

按照 $i\rightarrow a_i$ 建边，容易发现原图是一个内向基环树森林。设环长为 $l$，容易发现一个点走到环中后再走一圈，即 $l$ 步，能相遇的点就都相遇了。

所以考虑给环上的点按反图的环的顺序赋初始的 $dis_i$ 为 $0\sim l-1$，然后让在环上点子树的点的 $dis_i$ 为根的 $dis$ 加上距根的边数。

容易发现这样情况下对点 $x,y$，若 $dis_x\equiv dis_y \pmod l$，则 $(x,y)$ 能相遇，维护一个桶即可。

时间复杂度 $O(n)$，但是跑不过 $O(n\log n)$。

[代码。](https://atcoder.jp/contests/abc488/submissions/81441598)

---

### 题解 17：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-12-13 09:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f0c4tcsy

容易发现跳 $n$ 次之后能聚在一起等价于任意步数可以聚在一起。因为这是一个基环树。

所以考虑倍增，计算 $f_{k,x}$。表示从 $x$ 开始跳 $2^k$ 到达的位置。

$f_{k,x}=f_{k-1, f_{k-1,x}}$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define fir(i, l, r) for(int i = l; i <= r; i++)
#define fpr(i, r, l) for(int i = r; i >= l; i--)
#define full(v) v.begin(), v.end()
#define endl '\n'
const int maxn = 2e5 + 10;
int p[maxn], nxt[22][maxn], t[maxn], n;
int get(int x){
	int cur = x;
	fir(i, 0, 21) if(n >> i & 1) cur = nxt[i][cur];
	return cur;
}
signed main(){
	ios :: sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	// freopen(".in", "r", stdin);
	// freopen(".out", "w", stdout);
	cin >> n;
	fir(i, 1, n) cin >> p[i];
	fir(i, 1, n) nxt[0][i] = p[i];
	fir(j, 1, 21) fir(i, 1, n) nxt[j][i] = nxt[j - 1][nxt[j - 1][i]];
	fir(i, 1, n) t[get(i)]++;
	long long ans = 0;
	fir(i, 1, n) ans += 1ll * t[i] * (t[i] - 1) / 2;
	cout << ans;
	return 0;
}

```

---

### 题解 18：题解：AT_abc488_d [ABC488D] Moving Rooms

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-12-13 09:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q1n8p2n4

所有 $i \to P_i$ 连边，每个连通块都是一个基环树。

对于每个连通块分别考虑：

+ 环上结点按顺序依次打上 $0,1,\cdots,l-1$ 的标记，其中 $l$ 为环长。
+ 对于一个结点 $u$，设 $H_u$ 为从 $u$ 出发走到的第一个环上结点，特别地，若 $u$ 在环上则 $H_u=u$。设 $f_u$ 为 $(u,H_u)$ 之间的边数，$g_u$ 为结点 $H$ 的标记。
+ 两个结点 $u,v$ 上的人能到一个房间，当且仅当 $f_u+g_u \equiv f_v+g_v \pmod l$。
  
  该结论的证（扯）明（淡）如下：
  + $f_u+g_u \equiv f_v+g_v \pmod l$ 情况下：
    1. 若 $H_u=H_v$ 且 $f_u=f_v$，则它们会在 $H_u$ 方向子树的 LCA 相遇。
    2. 否则，设 $f_u \ge f_v$（小于时可以交换），当 $u$ 上的人走到 $H_u$ 时，$v$ 上的人已经在环上走了一定距离，恰好到达 $H_u$。
  + 在 $f_u+g_u \not\equiv f_v+g_v \pmod l$ 的情况下，显然 1 不会发生，2 的情况下，当 $u$ 上的人走到 $H_u$ 时，$v$ 上的人已经在环上但不在 $H_u$，他们会在环上一直绕圈而永远不会相遇。
+ 综上，对于每个连通块开桶统计一下其中所有点的 $(f_u+g_u) \bmod l$ 即可。

对于基环树找环，可以直接 DFS 解决。$H_u,f_u,g_u$ 也可以类似在树上 DFS 解决。

时间复杂度 $O(n)$。

https://atcoder.jp/contests/abc488/submissions/81436623

---

当然这个题也可以倍增。

发现两个结点 $u,v$ 上的人如果可以相遇，那么最多移动 $\max(f_u,f_v) < n$ 次可以相遇。且此后一直在同一结点上。

只需要倍增预处理每个结点上的人移动 $n$ 次后到达的结点即可。

时间复杂度 $O(n \log n)$。多一只老哥但是应该可过。

---

### 题解 19：AT_abc488_d

- 作者：SMZ_smz（UID 1408524）
- 发布时间：2026-12-12 22:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bmnkq1x4

## 题意简述

有 $N$ 个房间，每个房间里初始有一个人。对于第 $i$ 房间，都有一个指向的房间 $P_i$。

定义一次操作为：对于每一个房间，该房间里的所有人移动到原房间指向的房间。

求有多少个无序二元组 $(i,j)$，满足最初在第 $i$ 个房间里的人与最初在第 $j$ 个房间里的人在进行若干次操作后会待在同一房间内。

## 思路

考虑到如果两个人已经处在同一个房间，不论再进行几次操作两个人始终都会待在一起，所以经过无数次操作之后，哪些人会处在一个房间中就已经确定了。

操作无数次是不可能的，我们考虑一个稍微紧一点的上界。

原来的图可以视为一个基环森林。对于每一个人，经过若干次操作后都会进入这个基环森林中的一个环（包括自环）。当所有人都进入环了后，所有人的位置就确定了下来。所以，执行完 $N$ 次操作后就能确定哪些人会处在同一房间。

但是直接模拟肯定会超时，我们考虑优化。

我们发现这个操作的本质是在树上跳父亲节点。学过最近公共祖先的倍增写法就会知道，我们可以通过倍增的方法加速跳跃。具体地，我们预处理出每一个节点操作 $2^{j}$ 后会是哪一个节点。细节可以看下面的代码。

答案的计算比较容易。把每个最终房间中的人数算出来两两组队即可。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
string s;
ll n;
ll f[200010][20];
ll cnt[200010];
int main()
{
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>f[i][0];
	for(int j=1;j<=19;j++)
		for(int i=1;i<=n;i++)
			f[i][j]=f[f[i][j-1]][j-1];//就是LCA的预处理方法
	for(int i=1;i<=n;i++)
		cnt[f[i][19]]++;//并不一定要恰好跳n次，大于等于n就行
	ll sum=0;
	for(int i=1;i<=n;i++)
		sum+=cnt[i]*(cnt[i]-1)/2;//统计结果
	cout<<sum;
	return 0;
}
```

### 通过记录

![](https://cdn.luogu.com.cn/upload/image_hosting/4vfkwt3s.webp)

---

### 题解 20：题解：Moving Rooms

- 作者：kgai（UID 1843790）
- 发布时间：2026-12-12 22:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dqyp5883

# [AT_abc488_d](https://luogu.com.cn/problem/AT_abc488_d) 题解

## 题目大意

有 $N$ 个房间，房间 $i$ 的人走一步会移动到房间 $P_i$。问有多少个点对 $(x,y)$（$1\le x<y\le N$），使得 $x$ 房间的人和 $y$ 房间的人在走了某一个**相同的**步数后能够来到同一房间。

## 思路

当然本题有 $O(N)$ 做法，但是 $O(N\log N)$ 的倍增做法是最简单、最易理解的。

显然：如果两个人在某一刻走到了同一个房间内，那么他们之后怎么走也总是在同一个房间内。

因此，“某一个相同的步数”可以被转换为“一个足够大的相同步数”。

又有一个性质：如果两个人走了 $N$ 步没遇上，那以后肯定遇不上。

为什么呢？事实上，题目中给的图，**每个连通块中都存在恰好一个环**。较易证明，故此处不证。

既然已经走了 $N$ 步，那么两个人肯定已经在环里了。那么如果这时候两个人还没遇上，那就表明在环上的两个不同位置或者根本就不在同一个环上，再怎么转也遇不上了。

结合以上两条性质，我们可以将“足够长的相同步数”进一步刻画为“都走 $N$ 步”。

那么只需要搞出从每个点开始，走 $N$ 步后到达的那一个点，再搞个桶统计一下就可以。

但是一步一步走肯定超时。我们考虑“跳着走”。使用倍增的方式，每一次走的长度，相当于前面所走的路程之和。这样就只需要 $O(N\log N)$，可以过。

## 再细一点讲

- Q1：得到节点 $i$ 在走 $N$ 步到达的节点 $a_i$ 过后，如何统计答案？
- A1：开一个桶数组 $c$，$c_i$ 代表 $a$ 中出现了多少次元素 $i$。答案就是：
  $$
  \sum_{i=1}^n\frac{c_i\times (c_i-1)}{2}
  $$
- Q2：如何倍增“走”$N$ 步？
- A2：定义 $f(i,j)$ 为 $i$ 走 $2^j$ 后到达的节点编号。则 $f(i,0)=P_i$，$f(i,j)=f(f(i,j-1),j-1)$。$j$ 最多只用到 $\lceil\log_2 N\rceil$，故只需 $O(N\log N)$ 处理。实际实现中不需要算 $\log_2 N$，直接取 $\lceil\log_2(2\times10^5)\rceil=18$ 即可。

## 代码

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10, M=18+1;
int n, p[N][M];
int cnt[N];
signed main()
{
	cin >>n;
	for(int i=1; i<=n; i++)
		cin >>p[i][0];
	for(int i=1; i<M; i++)
		for(int j=1; j<=n; j++)
			p[j][i] = p[p[j][i-1]][i-1];
	for(int i=1; i<=n; i++)
		cnt[p[i][M-1]] ++;
	int ans = 0;
	for(int i=1; i<=n; i++){
		int tmp = cnt[i];
		ans += tmp * (tmp - 1) / 2;
	}
	cout <<ans <<endl;
	return 0;
}

```
:::

---

