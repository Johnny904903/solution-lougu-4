# CF48E Ivan the Fool VS Gorynych the Dragon

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF48E

## 题目描述

很久很久以前，在一个遥远的王国……好了，让我们从伊万傻瓜遇到恶龙戈里内奇开始说起。伊万拔出他的魔法宝剑，战斗开始了。一开始戈里内奇有 $h$ 个头和 $t$ 条尾巴。每一次挥剑，伊万可以砍掉若干个头（从 $1$ 到 $n$，但不得多于恶龙当前拥有的头数），或者砍掉若干条尾巴（从 $1$ 到 $m$，但不得多于恶龙当前拥有的尾巴数）。与此同时，虽然很可怕，但恶龙戈里内奇也可以长出新的头和尾巴。新长出来的头和尾巴的数量，由这次砍掉的头或尾的数量唯一决定。

当头和尾巴的总数超过 $R$ 时，恶龙戈里内奇将进行最后一击，并消灭伊万。这也是伊万希望能尽快砍掉所有恶龙的头和尾，从而取得胜利的原因。但事情也可能出现第三种发展：双方都不能战胜对方，战斗将永无休止地持续下去。

故事是这样讲的，说起来简单做起来难。你的任务是写一个程序，判断战斗的结果。注意伊万每次都连续出击。每一次出击后，恶龙会依照砍掉的头或尾巴的数量长出新的头和尾巴。如果在一次出击后，恶龙失去了所有头和尾，且无法再长出来，则伊万获胜。如果不能击败恶龙，但可以无限制地和恶龙僵持下去，那伊万就会选择这种策略；如果在任何情况下恶龙都能赢，伊万则会尽可能抵抗得最久。

伊万总会采取最优策略（傻瓜总是幸运的），即：

- 如果伊万能获胜，他会以最少的出击次数获胜；
- 如果无法击败恶龙，但可以与其无限僵持下去，那伊万会选择这种策略；
- 如果恶龙必胜，伊万能做的就是拖延战斗的时间。

## 输入格式

第一行包含三个整数 $h$、$t$ 和 $R$（$0 \leq h, t, R \leq 200$，$0 < h + t \leq R$），表示戈里内奇初始的头数、尾数，以及戈里内奇还未发动致命一击时头和尾总数的上限。

接下来一行包含一个整数 $n$（$1 \leq n \leq 200$）。

接下来 $n$ 行，每行包含两个非负整数 $h_{i}\ t_{i}$，表示当本次砍掉 $i$ 个头时，戈里内奇会相应长出 $h_i$ 个头和 $t_i$ 条尾。

接下来一行包含一个整数 $m$（$1 \leq m \leq 200$）。

接下来 $m$ 行，每行包含两个非负整数 $h'_{i}\ t'_{i}$，表示当本次砍掉 $i$ 条尾时，戈里内奇会相应长出 $h'_i$ 个头和 $t'_i$ 条尾。

所有输入数据均不超过 $200$。

## 输出格式

若伊万能获胜，则第一行输出 "Ivan"；若恶龙获胜，则第一行输出 "Zmey"；若战斗将无限持续下去，则第一行输出 "Draw"。

第二行输出伊万出击的次数。

## 样例

### 样例输入 #1

```text
2 2 4
2
1 0
0 1
3
0 1
0 1
0 0
```

### 样例输出 #1

```text
Ivan
2
```

### 样例输入 #2

```text
2 2 4
1
0 1
1
1 0
```

### 样例输出 #2

```text
Draw
```

### 样例输入 #3

```text
2 2 5
1
1 1
1
3 0
```

### 样例输出 #3

```text
Zmey
2
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：Ivan the Fool VS Gorynych the Dragon 题解

- 作者：wjh2011（UID 700547）
- 发布时间：2023-09-20 16:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pvzmu81x

由于这题数据范围不大，所以我们可以直接枚举状态 $(i,j)$ 至少要几步才能到达，这里可以用 bfs 或 dijkstra 解决。

如果从 $(h,t)$ 可以到 $(0,0)$，那么直接输出 `Ivan` 和 $dis_{0,0}$。

否则我们把所有 $i+j>R$ 的 $(i,j)$ 合并成一个点，然后建反图并从这个点开始跑拓扑排序。如果到 $(h,t)$ 的路径上有环，输出 `Draw`，否则输出 `Zmey` 和这个点到 $(h,t)$ 的距离。

代码如下：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define N 405
#define PII pair<int, int>
int h, t, n, m, k, ans, h_n[N], t_n[N], h_m[N], t_m[N], dis[N * N], in[N * N];
vector<int> G[N * N], E[N * N];
bool vis[N * N];
int get(int x, int y) { return x * 400 + y; }
void dijkstra() {
	memset(vis, 0, sizeof(vis));
	memset(dis, 0x3f, sizeof(dis));
	priority_queue<PII,vector<PII>,greater<PII>> q;
	dis[get(h, t)] = 0;
	q.push({0, get(h, t)});
	while (q.size()) {
		int x = q.top().second;
		q.pop();
		if (vis[x]) continue;
		vis[x] = 1;
		for (int y : G[x]) {
			if(dis[y] > dis[x] + 1) {
				dis[y] = dis[x] + 1;
				q.push({dis[y], y});
			}
		}
	}
}
int topo_sort() {
    memset(vis, 0, sizeof(vis));
    queue<PII> q;
    for (int i = 0; i <= k; i++)
        for (int j = 0; i + j <= k; j++) {
            int x = get(i, j);
            for (int y : G[x]) {
                E[y].push_back(x);
                in[x]++;
            }
        }
    q.push({100000, 0});
	while (q.size()) {
        PII tmp = q.front();
        q.pop();
        if (vis[tmp.first]) continue;
        vis[tmp.first] = 1;
        if (tmp.first == get(h, t)) return tmp.second;
        for (int y : E[tmp.first]) {
            in[y]--;
            if (!in[y]) q.push({y, tmp.second + 1});
        }
    }
    return -1;
}
int main() {
	cin >> h >> t >> k;
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> h_n[i] >> t_n[i];
	cin >> m;
	for (int i = 1; i <= m; i++) cin >> h_m[i] >> t_m[i];
	for (int i = 0; i <= k; i++)
		for (int j = 0; i + j <= k; j++) {
			for (int l = 1; l <= min(n, i); l++) G[get(i, j)].push_back(get(i - l + h_n[l], j + t_n[l]));
			for (int l = 1; l <= min(m, j); l++) G[get(i, j)].push_back(get(i + h_m[l], j - l + t_m[l]));
		}
	for (int i = 0; i <= k; i++)
		for (int j = 0; i + j <= k; j++)
			for (int l = 0; l < G[get(i, j)].size(); l++) {
				int x = G[get(i, j)][l];
				if (x / 400 + x % 400 > k) G[get(i, j)][l] = 100000;
			}
	dijkstra();
	if (dis[0] < 1e9) {
		cout << "Ivan\n" << dis[0];
		return 0;
	}
	int x = topo_sort();
    if (x == -1) cout << "Draw";
    else cout << "Zmey\n" << x;
	return 0;
}
```

---

### 题解 2：CF48E 题解

- 作者：DiDi123（UID 280604）
- 发布时间：2023-09-01 20:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/w1xifkvg

# 分析

发现这个题所有的数的范围都比较小，考虑暴力建图。

我们设龙有 $i$ 个头和 $j$ 条尾巴的状态为 $c_{i,j}$，那么我们依次考虑砍掉 $1\sim \min(n,i)$ 个头和 $1\sim \min(m,j)$ 条尾巴，并且从 $c_{i,j}$ 向这些状态连边。
 
我们令 $sw=c_{0,0}$，表示 $\text {Ivan}$ 胜利的状态；令所有的 $c_{i,j}=sl(i+j>R)$，表示 $\text {Ivan}$ 失败的状态。

那么我们判断 $\text {Ivan}$ 是否胜利就是判断在图上是否有一条从 $c_{h,t}$ 出发的路径能到达 $sw$，如果有，我们还需要找到最短的路径长度，这样跑 bfs 即可。

如果不能到达 $sw$，我们需要判断是否能平局。发现当 $\text {Ivan}$ 走到一个环中的时候就可以平局（但是我不太会判环qwq）。那就先考虑如果 $\text {Ivan}$  失败，最多需要的步数，相当于求 $c_{h,t}$ 到 $sl$ 的最长路，这个很经典，只需要在反图上跑一遍拓扑排序即可。然后我们发现，拓扑排序也能处理环！发现如果 $c_{h,t}$ 到 $sl$ 的路径上如果有环，那么拓扑排序就无法遍历到 $c_{h,t}$，这样就可以很好的处理平局的情况。

最坏情况下有 $R^2$ 个点，$R^3$ 条边，可以通过。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define MAXN 210
#define pb push_back
#define fi first
#define se second
#define mp make_pair
typedef pair<int,int> pa;
int h,t,r,ct,sl,sw,n,m;
int id[MAXN][MAXN],vis[MAXN*MAXN],ind[MAXN*MAXN],h1[MAXN],t1[MAXN],h2[MAXN],t2[MAXN];
vector <int> g[MAXN*MAXN],sg[MAXN*MAXN];
queue <pa> q;
int bfs()
{
	memset(vis,0,sizeof(vis));
	q.push(mp(id[h][t],0));
	while(!q.empty())
	{
		pa x=q.front();
		q.pop();
		if(x.fi==sw) return x.se;
		if(vis[x.fi]) continue;
		vis[x.fi]=1;
		for(auto y:g[x.fi]) q.push(mp(y,x.se+1));
	}
	return -1;
}
int topo()
{
	memset(vis,0,sizeof(vis));
	while(!q.empty()) q.pop();
	for(int i=1;i<=ct;i++)
		for(auto y:g[i]) sg[y].pb(i),ind[i]++;
	q.push(mp(sl,0));
	while(!q.empty())
	{
		pa x=q.front();
		q.pop();
		if(x.fi==id[h][t]) return x.se;
		for(auto y:sg[x.fi])
		{
			ind[y]--;
			if(!ind[y]) q.push(mp(y,x.se+1));
		}
	}
	return -1;
}
int main()
{
	cin>>h>>t>>r;
	cin>>n;
	for(int i=1;i<=n;i++) cin>>h1[i]>>t1[i];
	cin>>m;
	for(int i=1;i<=m;i++) cin>>h2[i]>>t2[i];
	sl=++ct;
	for(int i=0;i<=r;i++)
		for(int j=0;j<=r-i;j++)
			id[i][j]=++ct;
	sw=id[0][0];
	for(int i=0;i<=r;i++)
		for(int j=0;j<=r-i;j++)
		{
			for(int k=1;k<=min(n,i);k++) 
			{
				if(i-k+h1[k]+j+t1[k]>r) g[id[i][j]].pb(sl),vis[id[i][j]]=1;
				else g[id[i][j]].pb(id[i-k+h1[k]][j+t1[k]]);
			}
			for(int k=1;k<=min(m,j);k++)
			{
				if(i+h2[k]+j-k+t2[k]>r) 
				{
					if(!vis[id[i][j]]) g[id[i][j]].pb(sl);
				}
				else g[id[i][j]].pb(id[i+h2[k]][j-k+t2[k]]);
			}
		}
	int ta=bfs();
	if(ta!=-1)
	{
		puts("Ivan");
		cout<<ta;
		return 0;
	}
	ta=topo();
	if(ta!=-1)
	{
		puts("Zmey");
		cout<<ta;
	}
	else puts("Draw");
}
```

---

### 题解 3：CF48E Ivan the Fool VS Gorynych the Dragon题解

- 作者：2018ty43（UID 145017）
- 发布时间：2022-03-28 21:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/deq4766f

## 题意  
- 龙有 $h$ 个头与 $t$ 个尾巴，愚者想杀死了龙，他每次可以砍断龙 $i\in[1,n]$ 个头或 $i\in[1,m]$ 个尾巴。  
- 如果砍了 $i$ 个头，则龙会新长 $hn_i$ 个头与 $tn_i$ 个尾巴，如果砍了 $i$ 个尾巴，则龙会新长 $hm_i$ 个头与 $tm_i$ 个尾巴。  
- 当龙头加尾数大于 $R$ $(h+t>R)$ 时愚者失败，当无头且无尾 $(h=t=0)$ 时愚者胜。  
- 判断愚者如果能胜最快多快胜，无法胜利则是否能无限战斗，失败则最多打多久。
- 所有数字不超过 $200$.

## 思路
考虑 $R\le200$，最多有 $\frac{R}{2}\times \frac{R}{2}=10000$ 种状态，$10000\times (n+m) =4000000$ 种转移，可以枚举每种状态的后继。  
如果可以从 $(h,t)$ 到达 $(0,0)$，则广搜最快多块胜利。  
否则判断状态转移是否有环，有则可以在环上无限战斗。  
如果没有环，则在 DAG 上找从 $(h,t)$ 到 $(0,0)$ 的最长路。

## 代码
```cpp
#include<bits/stdc++.h>
int vis[209][209];
bool az[209][209];
struct T{int u,v;};
std::vector<T>ed[209][209];
int h,t,r,n,m,hn[209],tn[209],hm[209],tm[209];
void dfs(int u,int v)//找到所有可达状态 
{
	if(vis[u][v]||(u==0&&v==0))return;
	vis[u][v]=1;
	for(int i(1);i<=u&&i<=n;++i)if(u+v-i+hn[i]+tn[i]<=r)dfs(u-i+hn[i],v+tn[i]),az[u][v]|=az[u-i+hn[i]][v+tn[i]],ed[u-i+hn[i]][v+tn[i]].push_back((T){u,v});
	for(int i(1);i<=v&&i<=m;++i)if(u+v-i+hm[i]+tm[i]<=r)dfs(u+hm[i],v-i+tm[i]),az[u][v]|=az[u+hm[i]][v-i+tm[i]],ed[u+hm[i]][v-i+tm[i]].push_back((T){u,v});
}
int ans[209][209],quex[209*209],quey[209*209],ss,tt;
int bfs1()//如果可胜，找到胜利的最短路 
{
	while(ss<=tt)
	{
		int u(quex[ss]),v(quey[ss]);
		if(u==h&&v==t)return ans[u][v];
		++ss;
		for(T i:ed[u][v])
		{
			if(ans[i.u][i.v]==0&&(i.u!=0||i.v!=0))
			{
				ans[i.u][i.v]=ans[u][v]+1;
				quex[++tt]=i.u,quey[tt]=i.v;
			}
		}
	}
}
short vis2[209][209];
void dfs2(int u,int v)//查找是否有环 
{
	if(vis2[u][v]==1)
	{
		puts("Draw");
		exit(0);
	}
	if(vis2[u][v]==2)return;
	vis2[u][v]=1;
	for(int i(1);i<=u&&i<=n;++i)if(u+v-i+hn[i]+tn[i]<=r)dfs2(u-i+hn[i],v+tn[i]);
	for(int i(1);i<=v&&i<=m;++i)if(u+v-i+hm[i]+tm[i]<=r)dfs2(u+hm[i],v-i+tm[i]);
	vis2[u][v]=2;
}
int ac[209][209];
inline int max(int u,int v){return (u>v)?u:v;} 
int dfs3(int u,int v)//找失败的最长路 
{
	if(ac[u][v])return ac[u][v];
	for(int i(1);i<=u&&i<=n;++i)if(u+v-i+hn[i]+tn[i]<=r)ac[u][v]=max(ac[u][v],dfs3(u-i+hn[i],v+tn[i]));
	for(int i(1);i<=v&&i<=m;++i)if(u+v-i+hm[i]+tm[i]<=r)ac[u][v]=max(ac[u][v],dfs3(u+hm[i],v-i+tm[i]));
	return ++ac[u][v];
}
int main()
{
	scanf("%d%d%d",&h,&t,&r);
	az[0][0]=1;
	scanf("%d",&n);
	for(int i(1);i<=n;++i)scanf("%d%d",hn+i,tn+i);
	scanf("%d",&m);
	for(int i(1);i<=m;++i)scanf("%d%d",hm+i,tm+i);
	dfs(h,t);
	if(az[h][t])
	{
		printf("Ivan\n%d\n",bfs1());
		return 0;
	}
	dfs2(h,t);
	printf("Zmey\n%d",dfs3(h,t));
}
```

---

