# AT_abc035_d [ABC035D] トレジャーハント

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc035_d

## 题目描述

高桥君居住的国家有 $N$ 个城镇，以及 $M$ 条连接城镇之间的单向道路，每个城镇编号为 $1$ 到 $N$。第 $i$ 条道路允许从 $a_i$ 号城镇移动到 $b_i$ 号城镇，移动需要 $c_i$ 分钟。

高桥君手头没有钱，他决定进行一次持续 $T$ 分钟的寻宝之旅。高桥君在开始的第 $0$ 分钟时位于 $1$ 号城镇，并且在第 $T$ 分钟结束时也必须回到 $1$ 号城镇。如果高桥君在第 $i$ 号城镇停留 $1$ 分钟，他的所持金会增加 $A_i$ 日元。

请你求出在 $T$ 分钟的寻宝之旅中，高桥君所能获得的最大金额。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$ $T$  
> $A_1$ $A_2$ … $A_N$  
> $a_1$ $b_1$ $c_1$  
> $a_2$ $b_2$ $c_2$  
> ⋮  
> $a_M$ $b_M$ $c_M$

- 第 $1$ 行包含三个整数，分别表示城镇数、道路数和寻宝的总分钟数 $N, M, T$，满足 $2 \leq N \leq 10^5$，$1 \leq M \leq \min(N(N-1), 10^5)$，$1 \leq T \leq 10^9$。
- 第 $2$ 行包含 $N$ 个整数，第 $i$ 个整数 $A_i$ 表示在第 $i$ 号城镇每停留 $1$ 分钟可以获得的金额，$1 \leq A_i \leq 10^5$。
- 接下来的 $M$ 行，每行包含三个整数 $a_i, b_i, c_i$，表示第 $i$ 条道路的信息：可以从 $a_i$ 号城镇到 $b_i$ 号城镇，花费 $c_i$ 分钟，$1 \leq a_i, b_i \leq N$，$a_i \neq b_i$，$1 \leq c_i \leq 10^5$。
- 对于任意 $i \neq j$，要么 $a_i \neq a_j$，要么 $b_i \neq b_j$。

## 输出格式

请输出高桥君通过寻宝所能获得的最大金额。输出一个整数并换行。

## 样例

### 样例输入 #1

```text
2 2 5
1 3
1 2 2
2 1 1
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
2 2 3
1 3
1 2 2
2 1 1
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
8 15 120
1 2 6 16 1 3 11 9
1 8 1
7 3 14
8 2 13
3 5 4
5 7 5
6 4 1
6 8 17
7 8 5
1 4 2
4 7 1
6 1 3
3 1 10
2 6 5
2 4 12
5 1 30
```

### 样例输出 #3

```text
1488
```

## 提示

## 部分分

本题设有部分分。

- 对于满足 $1 \leq N \leq 200$ 的数据集，答对可得 $50$ 分。
- 对于没有额外限制的数据集，答对可再得 $50$ 分，总计 $100$ 分。

## 样例解释 1

- 从第 $0$ 分钟开始，花 $2$ 分钟从 $1$ 号城镇移动到 $2$ 号城镇。
- 从第 $2$ 分钟开始，在 $2$ 号城镇停留 $2$ 分钟，获得 $6$ 日元。
- 从第 $4$ 分钟开始，花 $1$ 分钟从 $2$ 号城镇回到 $1$ 号城镇。
- 第 $5$ 分钟时回到 $1$ 号城镇，寻宝结束。
- 该情况满足部分分的限制。

## 样例解释 2

- 从第 $0$ 分钟开始，在 $1$ 号城镇停留 $3$ 分钟最优，可获得 $3$ 日元。
- 该情况满足部分分的限制。

## 样例解释 3

- 该情况满足部分分的限制。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_abc035_d [ABC035D] トレジャーハント

- 作者：违规用户名1448886（UID 1448886）
- 发布时间：2025-12-27 16:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/klt55lty

## [[ABC035D] トレジャーハント](https://www.luogu.com.cn/problem/AT_abc035_d) 题解
### $\texttt{题意 / Introduction}$
一个有向图，有边权 $c_i$、点权 $w_i$。

每在点 $i$ 停留 $j$ 分钟，可以获得 $w_i\times j$ 的收益，求最大收益。

### $\texttt{思路 / Idea}$
:::info[变量名定义]{open}
- $dis_{u,v}$：点 $u$ 到 $v$ 的最短路；
- $w_i$：点 $i$ 的点权；
- $q_i$：在点 $i$ 停留所有时间可得到的收益。
:::

注意到：如果你的目的地是点 $p$，那么在 $1\to p$ 和 $p\to 1$ 的路径中停留肯定不是最优的。

:::info[证明]

如果去到点 $k$ 停留并回来的答案最优，有两种情况：

1. $p=k$，结论显然成立；

2. $p\ne k$，那么在到达 $p$ 之前不妨直接停留在 $k$，无需去到 $p$。

故结论成立。
:::

不妨枚举每个点 $u$ 的答案 $q_u=(T-dis_{1,u}-dis_{u,1})\times w_u$。

最终我们所要输出的就是 $\max\limits_{i=1}^{N} q_i$。

回看数据范围：
- $2\le N\le 10^5$；
- $1\le M\le \min(N(N−1),10^5)$；
- $1\le c_i\le 10^5$。

$N,M$ 都比较大，再加上 $c_i>0$，可以用两次 Dijkstra 计算 $dis_{1,1\sim N}$ 以及 $dis_{1\sim N,1}$。

### $\texttt{代码 / Code}$
[AC 记录](https://atcoder.jp/contests/abc035/submissions/me?f.Task=abc035_d&f.LanguageName=&f.Status=AC&f.User=xiaoshangjie)

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int MAXN=1e5+5;
const ll INF=1e18;
//邻接表结构（正向图+反向图）
struct Edge
{
    int v,w,nxt;
}e1[MAXN],e2[MAXN];
int h1[MAXN],h2[MAXN],cnt1,cnt2;
//手写小根堆
struct HeapNode
{
    ll dis;
    int u;
}hp[MAXN<<2];
int hp_sz;
int n,m,T;
ll A[MAXN];
ll d1[MAXN],d2[MAXN]; // d1:1->x最短路, d2:x->1最短路
int vis[MAXN];

//堆操作：插入
void heap_push(ll dis,int u)
{
    hp[++hp_sz].dis=dis;
    hp[hp_sz].u=u;
    int i=hp_sz;
    while(i>1)
    {
        if(hp[i].dis<hp[i>>1].dis)
        {
            swap(hp[i],hp[i>>1]);
            i>>=1;
        }
        else break;
    }
}
//堆操作：弹出堆顶
void heap_pop()
{
    hp[1]=hp[hp_sz--];
    int i=1,j;
    while((i<<1)<=hp_sz)
    {
        j=i<<1;
        if(j+1<=hp_sz&&hp[j+1].dis<hp[j].dis) j++;
        if(hp[j].dis<hp[i].dis)
        {
            swap(hp[i],hp[j]);
            i=j;
        }
        else break;
    }
}

//添加正向边（1->x）
void add_edge1(int u,int v,int w)
{
    e1[++cnt1].v=v;
    e1[cnt1].w=w;
    e1[cnt1].nxt=h1[u];
    h1[u]=cnt1;
}
//添加反向边（x->1）
void add_edge2(int u,int v,int w)
{
    e2[++cnt2].v=v;
    e2[cnt2].w=w;
    e2[cnt2].nxt=h2[u];
    h2[u]=cnt2;
}

//Dijkstra求1到所有点的最短路
void dijkstra1()
{
    for(int i=1;i<=n;i++)
    {
        d1[i]=INF;
        vis[i]=0;
    }
    hp_sz=0;
    d1[1]=0;
    heap_push(0,1);
    while(hp_sz>0)
    {
        int u=hp[1].u;
        ll dis=hp[1].dis;
        heap_pop();
        if(vis[u]) continue;
        vis[u]=1;
        for(int i=h1[u];i;i=e1[i].nxt)
        {
            int v=e1[i].v;
            int w=e1[i].w;
            if(d1[v]>d1[u]+w)
            {
                d1[v]=d1[u]+w;
                heap_push(d1[v],v);
            }
        }
    }
}

//Dijkstra求所有点到1的最短路（反向图）
void dijkstra2()
{
    for(int i=1;i<=n;i++)
    {
        d2[i]=INF;
        vis[i]=0;
    }
    hp_sz=0;
    d2[1]=0;
    heap_push(0,1);
    while(hp_sz>0)
    {
        int u=hp[1].u;
        ll dis=hp[1].dis;
        heap_pop();
        if(vis[u]) continue;
        vis[u]=1;
        for(int i=h2[u];i;i=e2[i].nxt)
        {
            int v=e2[i].v;
            int w=e2[i].w;
            if(d2[v]>d2[u]+w)
            {
                d2[v]=d2[u]+w;
                heap_push(d2[v],v);
            }
        }
    }
}

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    
    cin>>n>>m>>T;
    for(int i=1;i<=n;i++) cin>>A[i];
    for(int i=1;i<=m;i++)
    {
        int a,b,c;
        cin>>a>>b>>c;
        add_edge1(a,b,c);
        add_edge2(b,a,c);
    }
    //计算正向/反向最短路
    dijkstra1();
    dijkstra2();

    //枚举每个点x，计算最大收益
    ll ans=0;
    for(int x=1;x<=n;x++)
    {
        // 1->x->1的最小移动时间超过T，跳过
        if(d1[x]+d2[x]>T) continue;
        // 剩余时间全部在x停留，计算收益
        ll t=T-(d1[x]+d2[x]);
        ll q=A[x]*t;
        if(q>ans) ans=q;
    }
    
    // 输出答案
    cout<<ans<<endl;
    return 0;
}

```

---

### 题解 2：AT_abc035_d

- 作者：Eirikr_（UID 562423）
- 发布时间：2023-08-25 17:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ujck8qgx

# [ABC035D] トレジャーハント



## 思路

一开始我们想到 dp，但发现 $T$ 值过大，无法把 $T$ 作为一个维度。

我们考虑以下事实：对于一条可以从 $1$ 号点出发回到 $1$ 号点的路径，我们如果只在路径数权值最大的点停留，那么能获得的钱数最大。

**最初的想法**

所以我们只需要考虑经过点 $1$ 的环有哪些，计算出每个环的总路径长度 $l_i$，统计每个环上权值最大的点的权值 $v_i$，选择 $v_i\times (T-l_i)$ 最大的那个环即可。



我们考虑以 $1$ 号点为起点，将 $1$ 号点克隆为 $n+1$ 号点作为终点（即假设 $1$ 号点与点 $p_i$ 有一条 $p_i→1$ 的边，那么我们就创建一条 $p_i→n+1$ 的边）。

对于每一次，我们从 $1→n+1$ 跑一次最短路，记录路径上权值最大的点的权值 $v$ 和路径长度 $l$，从而计算出 $v\times (T-l)$ 并且尝试更新答案。然后我们删掉这条路径。

——欸，删掉这条路径貌似不太好写，因为这条路径上的某些边同样也是其他路径上的边！所以这个方法貌似不可取。

**最终的想法**

我们换一个角度思考。既然不好考虑经过点 $1$ 的环有哪些，那么我们就从点出发——我们枚举点 $i$，如果我们发现从 $1→i$ 有路径，从 $i→1$ 也有路径，那么不就相当于有一个经过了点i的环吗？

既然我们要枚举每一个点 $i$，那么我们就假定这个点是路径上权值最大的点。那么现在我们点的权值已经确定了，我们只要考虑路径长度即可——我们要让路径长度尽可能的小！

所以我们需要找到从 $1→i$ 的最短路和 $i→1$ 的最短路。

**解题**

我们跑两边最短路，第一次求出 $1$ 到其他点的最短路，第二次求出其他点到 $1$ 的最短路（这里我们需要构建反向边，然后以 $1$ 号点为起点跑最短路）。最后我们枚举点，更新答案。

注意图中有环。

## 代码

```C++
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=100005;
const int INF=1e9;

int a[N];
int n,m,T;
int vis[N],h[N];
int dis[N],disr[N],u,w,v,ans;
struct node {
	int nxt,dis;
};

vector<node> e[N],r[N];

priority_queue<pair<int,int>> pq;

void add(int a,int b,int dis) {
	e[a].push_back((node){b,dis});
}

void add2(int a,int b,int dis) {//建立反向边 
	r[a].push_back((node){b,dis});
}


void djstr(int rt) {
	pq.push(make_pair(0,rt));
	int u=rt;	//先从起点开始查
	for(int i=1; i<=n; i++)dis[i]=INF;	//初始化边权

	dis[rt]=0;
	vis[rt]=1;
	
	while(pq.size()) {	//搜完全图
		
		u=pq.top().second;
		vis[u]=1;
		pq.pop();
		for(int i=0;i<e[u].size();i++){
			int v=e[u][i].nxt,w=e[u][i].dis;
			if(!vis[v]&&dis[u]+w<dis[v]){
				dis[v]=dis[u]+w;	//更新
				pq.push(make_pair(-dis[v],v));
			}
		}
	}
}



void djstr2(int rt) {
	memset(vis,0,sizeof vis);
	
	pq.push(make_pair(0,rt));
	int u=rt;	//先从起点开始查
	for(int i=1; i<=n; i++)disr[i]=INF;	//初始化边权

	disr[rt]=0;
	vis[rt]=1;
	
	while(pq.size()) {	//搜完全图
		
		u=pq.top().second;
		vis[u]=1;
		pq.pop();
		for(int i=0;i<r[u].size();i++){
			int v=r[u][i].nxt,w=r[u][i].dis;
			if(!vis[v]&&disr[u]+w<disr[v]){
				disr[v]=disr[u]+w;	//更新
				pq.push(make_pair(-disr[v],v));
			}
		}
	}
}

signed main(){
    
    scanf("%lld%lld%lld",&n,&m,&T);
    for(int i=1;i<=n;i++)scanf("%d",&a[i]);
    for(int i=1;i<=m;i++){
        int u,v,w;
        scanf("%lld%lld%lld",&u,&v,&w);
        add(u,v,w);
        add2(v,u,w);
    }
    
    djstr(1);
    djstr2(1);
    
    ans=0;
    
    for(int i=1;i<=n;i++){
    	if(dis[i]==INF||disr[i]==INF)continue;
    	ans=max(ans,a[i]*(T-dis[i]-disr[i]));
	}
	cout<<ans<<endl;
	
	return 0;
}

```


注意有一种情况是一直在点 $1$ 不动！（样例 $2$）

---

