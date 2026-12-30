# AT_KeioPC2025_h Takosan Takusan

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 最短路, 位运算
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_KeioPC2025_h

## 题目描述

给定一个有 $N$ 个顶点、$M$ 条边的简单连通无向图，顶点编号为 $1$ 到 $N$，边编号为 $1$ 到 $M$。每条边 $i$ 连接顶点 $u_i$ 和顶点 $v_i$，并且有一个整数 $A_i$ 标记。

现在，有一个“章鱼小香肠”在顶点 $1$。章鱼小香肠一开始有 $1$ 条腿。它打算通过反复执行以下操作前往顶点 $N$：

1. 选择当前顶点连接的一条边，设其编号为 $i$。
2. 记当前腿数为 $x$。选择一个整数 $y$，使得 $x \le y$ 且 $y\ \mathrm{OR}\ A_i = A_i$ 成立（$\mathrm{OR}$ 表示按位或运算）。然后将腿的数量增加到 $y$，并经过边 $i$ 移动到另一端的顶点。

请判断章鱼小香肠是否能够到达顶点 $N$。如果可以，输出它首次到达顶点 $N$ 时腿的本数可能的最小值和最大值（以空格隔开，输出一行）。如果无论怎样都无法到达顶点 $N$，请输出 `-1 -1`。

## 输入格式

输入按以下格式从标准输入读入：

> $N\ M$  
> $u_1\ v_1\ A_1$  
> $u_2\ v_2\ A_2$  
> $\vdots$  
> $u_M\ v_M\ A_M$

## 输出格式

输出一行，依次输出章鱼小香肠首次到达顶点 $N$ 时腿数的最小值和最大值，用空格隔开。如果无法到达，则输出 `-1 -1`。

## 样例

### 样例输入 #1

```text
4 4
1 2 6
2 3 1
3 4 4
1 4 7
```

### 样例输出 #1

```text
1 7
```

### 样例输入 #2

```text
4 4
1 2 100
1 3 200
2 4 1
3 4 5
```

### 样例输出 #2

```text
-1 -1
```

### 样例输入 #3

```text
6 10
3 5 1
1 5 2
1 3 3
3 4 4
1 6 5
4 6 6
5 6 7
2 4 8
2 5 9
1 2 10
```

### 样例输出 #3

```text
1 7
```

## 提示

### 样例说明 1

一开始，章鱼小香肠在顶点 $1$，有 $1$ 条腿。例如，可以按照以下方式移动：

- 选择边 $4$，取 $y=1$，则以 $1$ 条腿到达顶点 $4$。

这样可以以 $1$ 条腿到达顶点 $4$。或者，还可以：

- 选择边 $4$，取 $y=7$，则以 $7$ 条腿到达顶点 $4$。

这样可以以 $7$ 条腿到达顶点 $4$。这就是到达顶点 $4$ 时腿数最小值和最大值的实现方式。

### 数据范围

- $2 \le N \le 2 \times 10^5$
- $1 \le M \le 2 \times 10^5$
- $1 \le u_i, v_i \le N$
- $0 \le A_i < 2^{30}$
- 输入图为简单连通无向图
- 所有输入均为整数

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_KeioPC2025_h Takosan Takusan

- 作者：angsaide（UID 1837536）
- 发布时间：2026-11-16 19:56
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/b38itmw4

思路：我们观察到**走一条边不会让权值变小**，所以可以按权值从小到大的顺序取出每个点去松弛其他点，这实现起来与 dijkstra 极为相像。

接下来想如何更新，设当前权值为 $x$，边权为 $w_i$。如果当前的 $x\mathbin{|} w_i=w_i$，那么最小权值 $y$ 还是 $x$。否则，我们从高位往低位贪心，找到第一个位置 $p$ 使得 $x$ 的第 $p$ 位为 $1$ 且 $w_i$ 的第 $p$ 为 $0$。因为 $y\mathbin{|}w_i=w_i$，所以 $y$ 的第 $p$ 位必须为 $0$。但是为了保证 $y\ge x$，需要再从高位到低位扫一遍，找到第一个位置 $q$ 使得 $x$ 的第 $q$ 位为 $0$ 且 $w_i$ 的第 $q$ 为 $1$。将 $q$ 置为 $1$，$q$ 以下的位置为 $0$，更新权值 $y$。如果**不存在这个 $q$，则说明该边不可走**。

最后就是怎么计算最大值。不难发现，让权值尽可能大，令权值等于边权即可。合法的方案一定是从 $n$ 的某个邻点 $v$ 走 $v \to n$  这条边到 $n$ 的，将这些边取最大值即可。

**注意**：**更新最短路时 $n$ 点不需要转移。**

AC code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
void fre()
{
	freopen("path.in","r",stdin);
	freopen("path.out","w",stdout);
}
const int MAXN=1e6+10;
ll n,m,val[MAXN];
ll ver[MAXN],nex[MAXN],head[MAXN],edge[MAXN],tot;
void add(int x,int y,ll z)
{
	ver[++tot]=y;
	nex[tot]=head[x];
	head[x]=tot;
	edge[tot]=z;
}
ll lowbit(ll x)
{
	return x&(-x);
}
ll dis[MAXN],vis[MAXN],diss[MAXN],viss[MAXN],dian[MAXN],tott,dian1[MAXN];
priority_queue<pair<ll,ll>>q,qq;
ll get(ll x,ll a)
{
	if(x>a)return 4e18;
	if((x|a)==a)return x;
	ll p=-1;
	for(int i=59; i>=0; i--)
	{
		if(((x>>i)&1)&&!((a>>i)&1))
		{
			p=i;
			break;
		}
	}
	if(p==-1)return x;
	ll q=-1;
	for(int i=p+1; i<=59; i++)
	{
		if(!((x>>i)&1)&&((a>>i)&1))
		{
			q=i;
			break;
		}
	}
	if(q==-1)return 4e18;
	ll xx=x&(~((1ll<<(q+1))-1));
	return xx|(1ll<<q);
}
void dij()
{
	for(int i=1; i<=n; i++)
	{
		dis[i]=4e18;
	}
	dis[1]=1;
	q.push({-1,1});
	while(!q.empty())
	{
		ll u=q.top().second,vall=-q.top().first;
		q.pop();
		if(vis[u]||u==n)continue;
		vis[u]=1;
		for(int i=head[u]; i; i=nex[i])
		{
			ll y=ver[i],z=edge[i],fg=0;
			if(z<vall)continue;
			ll zz=get(vall,z);
			if(dis[y]>zz)
			{
				dis[y]=zz;
				q.push({-dis[y],y});
			}
		}
	}
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		ll x,y,z;
		cin>>x>>y>>z;
		add(x,y,z);
		add(y,x,z);
	}	
	dij();
	ll ans=-4e18;
	if(dis[n]>=4e18)
	{
		dis[n]=-1;
	}
//	cout<<dis[2]<<endl;
	for(int i=head[n];i;i=nex[i])
	{
		ll y=ver[i],val=edge[i];
		ll z=dis[y];
		if(z<4e18&&val>=z)
		{
			ans=max(ans,val);
		}
	}
	if(ans<=-4e18)ans=-1;
	cout<<dis[n]<<" "<<ans;
	return 0;	
}
```

---

### 题解 2：题解：AT_KeioPC2025_h Takosan Takusan

- 作者：lk_er（UID 1121403）
- 发布时间：2026-11-16 14:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0pn9703h

:::info[AI 使用说明]
本人完成题解，由 GPT 6.1 sol 模型完成润色。保证人类贡献大于百分之五十。
:::

## 题意简述

给定一张 $N$ 个点、$M$ 条边的简单连通无向图，点 $1$ 初始腿数为 $1$。经过边 $i$ 时，若当前腿数为 $x$，需选择整数 $y$ 满足

$$
x \le y,\qquad y \operatorname{OR} A_i = A_i
$$

并把腿数改为 $y$。求首次到达点 $N$ 时腿数的最小值和最大值；若不可达输出 `-1 -1`。

## 题目分析

腿数在移动过程中单调不减。因此一个自然的贪心是：在到达某个点之前，尽量让手里的腿数小。这样后面可选的 $y$ 只会更多，不会更少，具备 Dijkstra 所需的单调性。

$y \operatorname{OR} A_i = A_i$ 等价于 $y$ 的二进制位是 $A_i$ 的子集，即 $y \subseteq A_i$。于是问题转化为：给定当前腿数 $x$ 和边标记 $A_i$，在 $A_i$ 的所有二进制子集中，找不小于 $x$ 的最小值。

## 解法说明

### 最小值

魔改 Dijkstra，令 $d_u$ 表示到达点 $u$ 时能持有的最小腿数。

- 初始 $d_1 = 1$，其余为 $\infty$。
- 每次取出堆顶最小点 $t$，若 $t = N$ 则立即结束，此时 $d_N$ 即为首次到达 $N$ 的最小腿数。
- 对每条出边 $(t, j, A_i)$，令 $a = \operatorname{fnd}(d_t, A_i)$，若 $a \ne -1$ 且 $a < d_j$，则松弛 $d_j \leftarrow a$。

由于 Dijkstra 按距离单调弹出，$N$ 第一次成为堆顶时对应的就是最小腿数，且此前的路径不会经过 $N$（否则 $N$ 会更早弹出）。

### 最大值

最大值不能直接由第一次 Dijkstra 得到，因为第一次到达 $N$ 前不允许经过 $N$。

做法：在第一次 Dijkstra 的基础上，**禁止经过点 $N$** 的转移，再跑一遍 Dijkstra，得到从 $1$ 出发、不经过 $N$ 到达其他点的最小腿数 $d_v$。

然后枚举 $N$ 的所有邻边 $(v, N, w_i)$：

- 若 $d_v \le w_i$，说明可以先以最小腿数 $d_v$ 到达 $v$，再取 $y = w_i$（满足 $w_i \operatorname{OR} w_i = w_i$）一步走到 $N$；
- 所有满足条件的邻边中，$w_i$ 的最大值即为首次到达 $N$ 时腿数的最大值。

因为最后一步可以取到整条边的标记 $w_i$，所以最大值一定是某条邻边的边权。

### `fnd` 函数

#### 作用

$$
\operatorname{fnd}(x, y) = \min\{\, z \mid x \le z,\ z \operatorname{OR} y = y \,\}
$$

若不存在则返回 $-1$。这里 $x = d_t$ 是当前腿数，$y = A_i$ 是边标记。

#### 无解判断

$y$ 本身是 $y$ 的最大二进制子集。若 $y < x$，则所有子集都小于 $x$，无解，返回 $-1$；否则一定有解（取 $z = y$）。

#### 贪心构造

从 $y$ 出发，从高位到低位尝试删除每一位：

- 若删掉当前位后结果仍 $\ge x$，就删除；
- 否则保留。

由高位到低位贪心可以保证结果最小。


### 关于无穷大

原题数据开 $10^{18}$ 可以过，但是部分加强数据（~~比如正睿~~）会卡这个值。建议使用 `LLONG_MAX`，避免把合法的大腿数误判为不可达。


:::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define inf LLONG_MAX
const int N=1e6+5;
int to[N],ne[N],h[N],w[N],d[N],idx;
bool vis[N];
void add(int u,int v,int we)
{
    to[idx]=v;
    w[idx]=we;
    ne[idx]=h[u];
    h[u]=idx++;
}
int n,m;
typedef pair<int,int> PII;
inline int lowbit(int x){
    return x&-x;
}
inline int fnd(int x,int y)
{
    int ans=0;
    while(y&&(ans<x)){
        ans+=(lowbit(y));
        y-=lowbit(y);
    }
    if(ans<x) return -1;
    while(ans-lowbit(ans)){
        ans-=lowbit(ans);
    }
    return ans;
}
bool jud;
void dij()
{
    priority_queue<PII,vector<PII>,greater<PII> >q;
    q.push({1,1});
    while(q.size())
    {
        int t=q.top().second;
        q.pop();
        if(vis[t]) continue;
        vis[t]=1;
        if(t==n) return ;
        for(int i=h[t];~i;i=ne[i])
        {
            int j=to[i];
            if(jud&&j==n) continue;
            int a=fnd(d[t],w[i]);
            if(a==-1) continue;
            if(a<d[j]){
                d[j]=a;
                q.push({d[j],j});
            }
        }
    }
}
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    freopen("path.in","r",stdin);
    freopen("path.out","w",stdout);
    memset(h,-1,sizeof h);
    cin>>n>>m;
    if(n==1){
        cout<<"1"<<" "<<"1";
        return 0;
    }
    for(int i=1;i<=n;i++) d[i]=inf;
    d[1]=1;
    memset(vis,0,sizeof vis);
    while(m--)
    {
        int u,v,a;cin>>u>>v>>a;
        add(u,v,a);
        add(v,u,a);
    }
    dij();
    if(d[n]==inf) {
        cout<<"-1"<<" "<<"-1";
        return 0;
    }
    cout<<d[n]<<" ";
    jud=1;
    for(int i=1;i<=n;i++) d[i]=inf;
    d[1]=1;
    memset(vis,0,sizeof vis);
    dij();
    int ans=0;
    for(int i=h[n];~i;i=ne[i]){
        int j=to[i];
        if(w[i]>=d[j]){
            ans=max(ans,w[i]);
        }
    }
    cout<<ans;
    return 0;
}
```

:::

---

### 题解 3：题解：AT_KeioPC2025_h Takosan Takusan

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-11-16 16:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jpcflupg

考虑先把最短路给跑出来，你发现这个玩意转移出去一定是不会变小的，于是可以 dij，那拍个 dij 就没了，第一问搞定。

第二问的话，显然答案不会超过最后移动的那个边的边权，把终点一圈的点全部尝试转移一遍，这里肯定是要火力全开拉满转移的，取最优解即可。

一些坑点是模拟题意的问题，在终点要截断不要继续转移，然后注意要特判一些边可能并不可行，包括最后的一条边，有可能起点抵达的最短路就超过了限制。不过坑点样例里都有。

复杂度 $O(n\log n)$ 瓶颈在 dij。

下面这个是赛时过了的代码……哪里防抄袭了……

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
vector<pair<int,int>>ve[500005];
bool vis[500005];
int dis[500005];
void solve(){
	int n,m;
	cin>>n>>m;
	while(m--){
		int u,v,w;
		cin>>u>>v>>w;
		ve[u].push_back({v,w});
		ve[v].push_back({u,w});
	}
	for(int i=1;i<=n;i++)
	dis[i]=(1ll<<60);
	priority_queue<pair<int,int>>q;
	q.push({0,1});
	dis[1]=1;
	while(!q.empty()){
		int x=q.top().second;
		q.pop();
		if(vis[x])continue;
		vis[x]=1;
		if(x==n)continue;
		for(auto i:ve[x]){
			int qwq=i.second;
			for(int j=1ll<<59;j;j>>=1)
			if((qwq&j)&&qwq-j>=dis[x])qwq-=j;
			if(qwq<dis[x])continue;
			if(dis[i.first]>qwq)
			dis[i.first]=qwq,q.push({-dis[i.first],i.first});
		}
	}
	if(!vis[n]){
		cout<<"-1 -1";
		return;
	}
	cout<<dis[n]<<' ';
	int mx=0;
	for(auto i:ve[n])
	if(vis[i.first]&&dis[i.first]<=i.second)
	mx=max(mx,i.second);
	cout<<mx<<'\n';
}
signed main(){
	// freopen("path.in","r",stdin);
	// freopen("path.out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t=1;
	//	cin>>t;
	while(t--)solve();
	return 0;
}
/*
照度ゼロ　その奥で
浅い呼吸をしている
正義なんてものは
始めからここにはない
*/
```

---

### 题解 4：题解：AT_KeioPC2025_h Takosan Takusan

- 作者：stripe_python（UID 928879）
- 发布时间：2026-11-16 15:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yi3gd75c

令 $f(x,a)$ 为 $\ge x$ 且 $\subseteq a$ 的最小数。

设 $d_u$ 为走到 $u$ 点的最小 $x$。位于 $u$ 时遍历出边 $u \overset{w}\to v$，用 $f(d_u,w)$ 更新 $d_v$。算法过程类似 dij，每次从堆中取出最小的 $f_u$ 向后转移。注意 $u=n$ 时不要转移。

直接高位向低位贪心求 $d$ 可以 $O(n \log n \log V)$。进一步归纳可证 $d_u$ 都形如 $2^k$，位运算可以 $O(n\log n)$。第一问的答案就是 $d_n$。

对于第二问，枚举 $n$ 的入边 $u \overset{w}\to n$，必有 $x\subseteq w$。我们希望 $u$ 处的 $x$ 值尽量小，故直接用 $d_u \le w$ 判定，若成立则用 $w$ 更新答案即可。

---

