# AT_abc431_e [ABC431E] Reflection on Grid

- 难度：提高+/省选−（difficulty=4）
- 标签：广度优先搜索 BFS
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc431_e

## 题目描述

给定一个有 $H$ 行 $W$ 列的网格。我们将第 $i$ 行第 $j$ 列的格子称为 $(i, j)$。每个格子上至多放有一面镜子。

高桥站在 $(1,1)$ 格子的左侧，青木站在 $(H,W)$ 格子的右侧。高桥手持手电筒，从 $(1,1)$ 格子的左侧向右照射光线。这里认为手电筒的光不会发散，是一条直线光。

高桥的目标是通过利用网格中的镜子将手电筒的光传递给青木。

镜子的放置有三种类型。当光线照射到镜子时，光线会根据镜子的类型改变方向。每种镜子，对于不同的入射方向，其出射方向如下图所示。

- A型（未放置镜子）

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc431_e/648607f97d7d3f431635b01d3abd1bda014150867e4e4afaf974f3755ee8213e.png)

- B型（镜子放置在左上与右下的对角线上）

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc431_e/4282f4f664de6966d7166bbafdd8f71dd5491316a5720f5018fc8e0cef5d80e4.png)

- C型（镜子放置在右上与左下的对角线上）

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc431_e/7ccbf73ab8ccf06e18de7c209beb2c6979332fb961dfa89a868e5ca4f7b35a62.png)

网格上的镜子放置情况由 $H$ 个长度为 $W$ 的字符串 $S_1,S_2,\ldots,S_H$ 给出。当 $S_i$ 的第 $j$ 个字符为 `A` 时，表示 $(i,j)$ 格子为A型；为 `B` 时为B型；为 `C` 时为C型。

高桥可以进行如下操作任意次以将光线传递给青木：

- 选择一个格子，并将该格子的镜子类型更换为不同的类型。

请你求出将光线传递给青木至少需要多少次操作。

共有 $T$ 组测试数据，请分别求解每组的答案。

## 输入格式

输入由标准输入给出，格式如下：

> $T$   $\mathrm{case}_1$   $\mathrm{case}_2$   $\vdots$   $\mathrm{case}_T$

每组测试数据格式如下：

> $H$   $W$   
> $S_1$   
> $S_2$   
> $\vdots$   
> $S_H$

## 输出格式

输出 $T$ 行，第 $i$ 行输出第 $i$ 组测试数据的答案。

## 样例

### 样例输入 #1

```text
4
3 4
ABCB
CACC
BCBA
2 2
CB
AA
1 10
BCBCBCBCBC
10 10
CCAABACAAA
CCCBACACCA
BACAABCBBA
ACCCAACCCA
CCAAAACCBA
AACBBACCAA
BCCCACBBAB
CBBCAACCCC
CBBCCBCBCA
BBACABBACC
```

### 样例输出 #1

```text
0
2
10
5
```

## 提示

### 样例解释 1

对于第一组数据，不需要进行任何操作即可将光线传递给青木。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc431_e/3995b5b9abac4083da7220d53536da2d1474f0f3e773c52336f515667a45dc38.png)

对于第二组数据，通过将 $(1,1)$ 处的镜子类型更换为A型、$(2,2)$ 处的镜子类型更换为B型，可以如图所示地将光线传递给青木。无法通过一步或更少的操作实现目标，因此答案为 $2$。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc431_e/60160fc87854af696999b5748ca9a6f7e5f9a3eefa75576dce968935dfd43667.png)

### 数据范围

- $1\leq T$
- $1\leq H,W$
- $HW\leq 2\times 10^5$
- $S_i$ 为仅由`A`、`B`、`C`组成的长度为 $W$ 的字符串。
- $T$、 $H$ 、$W$ 均为整数。
- 所有测试数据中 $HW$ 之和不超过 $2\times 10^5$。

由 ChatGPT 5 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：tokitsukaze（UID 236937）
- 发布时间：2025-11-15 18:00
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/vavrsyqj

**分享一个很好写的做法。**

### Solution

考虑建图跑最短路。

钦定一个网格拥有两条边：右边的边，下面的边。将右边的边记为 $0$，下面的边记为 $1$。即 $(x,y,0)$ 表示网格 $(x,y)$ 右边的边，$(x,y,1)$ 表示网格 $(x,y)$ 下面的边。

假设当前网格为 $(i,j)$。

对于类型 A：

- 从左到右，建边：$(i,j-1,0) \to (i,j,0)$，从右到左就是反向边；
- 从上到下，建边：$(i-1,j,1) \to (i,j,1)$，从下到上就是反向边。

同理，对于类型 B：

- 从左到下，建边：$(i,j-1,0) \to (i,j,1)$，从下到左就是反向边；
- 从上到右，建边：$(i-1,j,1) \to (i,j,0)$，从右到上就是反向边。

对于类型 C：

- 从左到上，建边：$(i,j-1,0) \to (i-1,j,1)$，从上到左就是反向边；
- 从下到右，建边：$(i,j,1) \to (i,j,0)$，从右到下就是反向边。

上述建边的边权为：若走法为类型 A，但网格 $(i,j)$ 不为字符`A`，那么边权为 $1$，否则边权为 $0$。其他类型同理。

连完边就可以跑最短路了。记左上角网格的坐标为 $(1,1)$，右下角网格的坐标为 $(n,m)$：

- 起点为 $(1,0,0)$，即网格 $(1,1)$ 左边的网格 $(1,0)$ 的右边的边。
- 终点为 $(n,m,0)$，即网格 $(n,m)$ 右边的边。

最短路直接拖的 *Dijkstra* 板子，所以复杂度为 $O(nm \log nm)$。

写法上，可以将每个网格进行标号，方便计算节点编号。具体可以参考代码，很好写。

### Code

[AC记录](https://atcoder.jp/contests/abc431/submissions/70792084)

:::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int INF=0x3f3f3f3f;
const ll LLINF=0x3f3f3f3f3f3f3f3fLL;
const int MAX=8e5+10;
struct Dijkstra
{
	#define type int
	const type inf=INF;
	struct node
	{
		int id;
		type v;
		friend bool operator <(node a,node b){return a.v>b.v;}
	};
	static const int N=MAX;
	vector<node> mp[N];
	type dis[N];
	int n,vis[N];
	void init(int _n)
	{
		n=_n;
		for(int i=0;i<=n;i++) mp[i].clear();
	}
	void add_edge(int x,int y,type v){mp[x].push_back({y,v});}
	void work(int s)
	{
		int i,to;
		type w;
		priority_queue<node> q;
		for(i=0;i<=n;i++)
		{
			dis[i]=inf;
			vis[i]=0;
		}
		dis[s]=0;
		q.push({s,type(0)});
		while(!q.empty())
		{
			node t=q.top();
			q.pop();
			if(vis[t.id]) continue;
			vis[t.id]=1;// this node has already been extended
			for(auto &it:mp[t.id])
			{
				to=it.id;
				w=it.v;
				if(dis[to]>dis[t.id]+w)
				{
					dis[to]=dis[t.id]+w;
					if(!vis[to]) q.push({to,dis[to]});
				}
			}
		}
	}
	#undef type
}dij;
char s[MAX];
void add_edge(int a,int b,int x,
			  int c,int d,int y,
			  int w,vector<vector<int>>& id)
{
	dij.add_edge(id[a][b]+x,id[c][d]+y,w);
	dij.add_edge(id[c][d]+y,id[a][b]+x,w);
}
int main()
{
	int T,n,m,i,j,tot;
	scanf("%d",&T);
	while(T--)
	{
		scanf("%d%d",&n,&m);
		vector<vector<int>> id(n+2,vector<int>(m+2,0));
		vector<string> mp;
		mp.push_back("");
		for(i=1;i<=n;i++)
		{
			scanf("%s",s);
			mp.push_back(" "+string(s));
		}
		tot=1;
		for(i=0;i<=n;i++)
		{
			for(j=0;j<=m;j++)
			{
				id[i][j]=tot;
				tot+=2;
			}
		}
		dij.init(tot+2);
		for(i=1;i<=n;i++)
		{
			for(j=1;j<=m;j++)
			{
				// right=0, down=1
				add_edge(i,j-1,0,i,j,0,mp[i][j]!='A',id);
				add_edge(i-1,j,1,i,j,1,mp[i][j]!='A',id);
				add_edge(i,j-1,0,i,j,1,mp[i][j]!='B',id);
				add_edge(i-1,j,1,i,j,0,mp[i][j]!='B',id);
				add_edge(i,j-1,0,i-1,j,1,mp[i][j]!='C',id);
				add_edge(i,j,1,i,j,0,mp[i][j]!='C',id);
			}
		}
		dij.work(id[1][0]+0);
		printf("%d\n",dij.dis[id[n][m]+0]);
	}
	return 0;
}
```
:::

---

### 题解 2：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：Fall_Dream（UID 1373205）
- 发布时间：2025-11-13 20:16
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/713ks2b6

显然的 bfs。\
定义状态 $(x,y,dir,d)$ 为：坐标 $(x,y)$，方向 $dir$（$0$ 往右，$1$ 往下，$2$ 往左，$3$ 往上），已经走了 $d$ 步。\
然后首先从 $(1,1)$ 开始反射。\
由于 $(1,1)$ 只能往右或下，所以将 $(1,2,0,x)$ 状态和 $(2,1,1,x)$ 扔进 queue，其中 $x$ 为是否需要修改当前格子以到达期望位置。

然后就是 bfs 转移了。枚举改成的状态为 $\texttt{A,B,C}$（如果本来就是这个就不用增加步数）然后实行对应的 push 即可。

**看着很简单？并非，接下来是一大堆细节。**

1. 需要特判 $n,m=1$ 的情况，不特判会 WA \* 2；
2. 到终点格子时一定要把方向扭到右。如果你懒，直接使用 `ans+(f(dir,v[n][m])!=0)` 并直接输出会被 hack（因为可能有后面的节点不用转方向），所以要取 $\min$ 然后最后输出。
3. 方向转移比较难写，但是之前用这么特殊的方式定义方向是有用的。可以发现碰到 B 棱镜时将 $dir$ 异或上 $1$、碰到 C 棱镜时将 $dir$ 异或上 $3$ 就可以快速的转移方向了。代码里由于方便写了一个函数专门转方向；
4. 需要判断转方向后会不会超界。

### code（使用 deque 进行 01bfs）

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
struct node{int x,y,dir,d;};
int dx[]={0,1,0,-1},dy[]={1,0,-1,0};//方向
int f(int dir,char c){if(c=='A') return dir;if(c=='B') return dir^1;return dir^3;}//转向
void solve(){
	int n,m,ndir,nx,ny,nd;
	cin>>n>>m;
	vector<string>v(n+3);
	vector<vector<vector<int>>>dis(n+3,vector<vector<int>>(m+3,vector<int>(4,1e18)));
	for(int i=1;i<=n;i++) cin>>v[i],v[i]=" "+v[i];
	if(n==1&&m==1){//细节 1
		if(v[1][1]=='A') cout<<"0\n";
		else cout<<"1\n";
		return;
	}
	deque<node>q;
	q.push_front({1,2,0,(v[1][1]!='A')});
	q.push_front({2,1,1,(v[1][1]!='B')});
	dis[1][2][0]=(v[1][1]!='A');
	dis[2][1][1]=(v[1][1]!='B');
	int ans=1e18;
	while(!q.empty()){
		auto [x,y,dir,d]=q.front();q.pop_front();
		if(x>n||y>m||x<1||y<1) continue;//细节 4
		if(ans+1<d) break;
		if(x==n&&y==m) ans=min(ans,d+(f(dir,v[n][m])!=0));//细节 2
		ndir=f(dir,v[x][y]),nx=x+dx[ndir],ny=y+dy[ndir],nd=d;
		if(1<=nx&&nx<=n&&1<=ny&&ny<=m&&dis[nx][ny][ndir]>nd)
			dis[nx][ny][ndir]=nd,q.push_front({nx,ny,ndir,nd});
		for(auto C:{'A','B','C'}) if(v[x][y]!=C){
			ndir=f(dir,C),nx=x+dx[ndir],ny=y+dy[ndir],nd=d+1;
			if(1<=nx&&nx<=n&&1<=ny&&ny<=m&&dis[nx][ny][ndir]>nd)
				dis[nx][ny][ndir]=nd,q.push_back({nx,ny,ndir,nd});	
		}
	}
	cout<<ans<<"\n";
}
signed main(){
	cin.tie(0)->sync_with_stdio(0);
	int t;cin>>t;
	while(t--) solve();
}
```

优先队列 bfs 复杂度较劣~~且刚学 01 bfs~~，所以赛时没写这东西，所以代码留给别的题解。

---

### 题解 3：AT_abc431_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-11-09 13:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fomn3qim

所以我请问呢为什么我赛时没有做出来。为什么。

你考虑去沿着这个方向走，然后去暴力枚举看你要把当前这个位置的镜子调成哪种形式，代价什么的可以算出来，就打出一个暴力。

这样显然过不了，考虑使用 DP 来优化这个东西，但是你会发现不好去 DP，因为这个东西可能会在图里绕圈圈这种的，乱跑，而 DP 的顺序是比较严格的，你处理完这一行你就不能再碰这一行了，也碰不得了，但这里就是可能会绕回来，所以不好 DP。

咋办咋办。

采取一个折中方案，用记忆化搜索的形式，就，还是那个暴力的做法，我们暴力去跑，但是呢我们要做个记录，记录一下，哎，这个位置这种方向的光线已经有过了，好的你不用再来了，浪费时间。

接着你再去看看这个代价！只有 $0$ 或者 $1$ 对不对。想到了什么。嗯？$0/1$ BFS！对极了就是这个东西，你把你这暴力的思想往上一套，加个记忆化，这题就搞定啦！

说的好绕，不过编起来倒不大难，看代码吧。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
using namespace std;
const int N = 2e5+5;
struct node{int x,y,dir,stp;};
int T,n,m,dp[4][N];
vector<char> a[N];
int dx[4]={1,0,-1,0},dy[4]={0,1,0,-1};
int zh[3][4]={{0,1,2,3},{1,0,3,2},{3,2,1,0}};
deque<node> q;
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    T=read();
    while(T--){
        n=read(),m=read();
        for(int i=1;i<=n;i++)a[i].resize(m+1);
        for(int i=1;i<=n*m;i++)
            for(int j=0;j<4;j++)dp[j][i]=-1;
        for(int i=1;i<=n;i++)
            for(int j=1;j<=m;j++)cin>>a[i][j];
        while(!q.empty())q.pop_front();
        q.push_front({1,1,1,0});
        while(!q.empty()){
            auto [x,y,dir,stp]=q.front();
            int id=(x-1)*m+y;q.pop_front();
            if(x==n&&y>m){cout<<stp<<"\n";break;}
            if(x<1||x>n||y<1||y>m)continue;
            if(dp[dir][id]!=-1)continue;dp[dir][id]=stp;
            for(int i=0;i<4;i++){
                int x2=x+dx[i],y2=y+dy[i],chr=(a[x][y]-'A');
                if(i==zh[chr][dir])q.push_front({x2,y2,i,stp});
                else q.push_back({x2,y2,i,stp+1});
            }
        }
    }
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 4：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：KingGojianOfYue（UID 765376）
- 发布时间：2025-11-11 22:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/13pslipp

哈哈，笑死我了，场上因为这个糖题消耗了近 $1h$ 导致没时间打 F 题。

考虑最短路：我们直接看每个位置的上下左右，则容易得到要从 $(1,1)$ 的左走到 $(n,m)$ 的右，$(i,j)$ 的右与 $(i,j+1)$ 的左连 $0$ 的边，$(i,j)$ 的下与 $(i,j+1)$ 的上连 $0$ 的边。

对于每个位置，若不修改，则可以直接能互相到达的方向连权值为 $0$ 的边，反之连权值为 $1$ 的边，然后直接 01bfs 就完了。时间复杂度为 $O(nm)$。

这时候我们遇到了一个问题：万一现在改了之后有后效性怎么办？我们举几个例子，发现就算有，那也是不优的，所以直接做就完了。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int N=2e5+5;
#define up 0
#define right 1
#define down 2
#define left 3
int n,m,T,dis[(N<<2)+N],vis[(N<<2)+N];
string s[N];
struct node{int to,dis;};
vector<node>e[(N<<2)+N];
inline int calc(int i,int j,int typ){return (((i-1)*m+j-1)<<2)+typ+1;}
inline void add(int u,int v,int w){e[u].push_back((node){v,w}),e[v].push_back((node){u,w});}
deque<node>q;
inline void bfs(int s){
	for(int i=1;i<=n*m*4;++i)dis[i]=0x3f3f3f3f,vis[i]=false;
	dis[s]=0;q.push_back((node){s,0});
	while(!q.empty()){
		node u=q.front();q.pop_front();
		if(vis[u.to])continue;vis[u.to]=true;
		for(auto it:e[u.to]){
			if(dis[it.to]>dis[u.to]+it.dis){
				dis[it.to]=dis[u.to]+it.dis;
				if(it.dis==0)q.push_front((node){it.to,dis[it.to]});
				else q.push_back((node){it.to,dis[it.to]});
			}
		}
	}
}
inline void solve(){
	cin>>n>>m;
	for(int i=1;i<=n;++i)cin>>s[i],s[i]='#'+s[i];
	for(int i=1;i<=n;++i){
		for(int j=1;j<=m;++j){
			switch(s[i][j]){
				case'A':{
					add(calc(i,j,up),calc(i,j,down),0);
					add(calc(i,j,right),calc(i,j,left),0);
					add(calc(i,j,up),calc(i,j,right),1);
					add(calc(i,j,down),calc(i,j,left),1);
					add(calc(i,j,up),calc(i,j,left),1);
					add(calc(i,j,down),calc(i,j,right),1);
					break;
				}
				case'B':{
					add(calc(i,j,up),calc(i,j,down),1);
					add(calc(i,j,right),calc(i,j,left),1);
					add(calc(i,j,up),calc(i,j,right),0);
					add(calc(i,j,down),calc(i,j,left),0);
					add(calc(i,j,up),calc(i,j,left),1);
					add(calc(i,j,down),calc(i,j,right),1);
					break;
				}
				case'C':{
					add(calc(i,j,up),calc(i,j,down),1);
					add(calc(i,j,right),calc(i,j,left),1);
					add(calc(i,j,up),calc(i,j,right),1);
					add(calc(i,j,down),calc(i,j,left),1);
					add(calc(i,j,up),calc(i,j,left),0);
					add(calc(i,j,down),calc(i,j,right),0);
					break;
				}
				default:break;
			}
		}
	}
	for(int i=1;i<=n;++i){
		for(int j=1;j<m;++j){
			add(calc(i,j,right),calc(i,j+1,left),0);
		}
	}
	for(int i=1;i<n;++i){
		for(int j=1;j<=m;++j){
			add(calc(i,j,down),calc(i+1,j,up),0);
		}
	}
	bfs(calc(1,1,left));
	cout<<dis[calc(n,m,right)]<<'\n';
	for(int i=0;i<=(n*m*4);++i)e[i].clear();
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>T;
	while(T--)solve();
	return 0;
}
```

---

### 题解 5：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：#SUSPENDED#（UID 1357674）
- 发布时间：2025-11-16 22:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ufkim9zt

~~怎么又是赛后题解，我赛时就想不到吗。~~

01 BFS。

每个格子都可以花费 $1$ 的代价更改它的状态，也可以不更改。  
于是就变成了 01 BFS 的模板，注意分类即可。

设 $f_{i,j,k}$ 表示在 $(i,j)$ 这个格子上，光线从 $k$ 方向射过来的最小更改次数。  
规定上为 $0$，右为 $1$，下为 $2$，左为 $3$。  
我这里加上了一个虚拟格子 $(H,W+1)$，答案就是 $f_{H,W+1,3}$。

对于每个格子 $(i,j)$：

* 新方向和原方向相对的不可转移；
* 如果 $S_{i,j}$ 为 `A`，则新的光线不变向花费为 $0$，否则为 $1$；
* 如果 $S_{i,j}$ 为 `B`，则向右和向下，向左和向上互相转换花费为 $0$，否则为 $1$；
* 如果 $S_{i,j}$ 为 `C`，则向右和向上，向左和向下互相转换花费为 $0$，否则为 $1$。

注意：$H$ 和 $W$ 的范围不定，可以用动态数组存矩阵。清空不要使用 `memset` 全部清空，不然会 T 两个点，建议手动循环赋值或控制 `memset` 的赋值空间大小。

## Code

```cpp
#include<bits/stdc++.h>
#define ull unsigned long long
#define ll long long
#define pb push_back
#define eb emplace_back
#define mkp(x,y) make_pair((x),(y))
#define pii pair<int,int>
#define pil pair<int,ll>
#define pli pair<ll,int>
#define pll pair<ll,ll>
#define fi first
#define se second
#define fir first
#define sec second
#define il inline
#define re register
#define rep(x,st,en) for(int x=st;x<=en;++x)
#define down(x,st,en) for(int x=st;x>=en;--x)
//#define mp(x,y) make_pair((x),(y))
//#define int long long
using namespace std;
const int dx[4]={-1,0,1,0},dy[4]={0,1,0,-1};//方向数组 
struct node{//队内节点
	int x,y,z; 
};
int T;
int n,m;
string g[200005];//动态数组 
int f[200050][4];
char s[200005];
il int id(int x,int y){
	return (x-1)*m+y-1;
}
il void bfs(){
	rep(i,0,n*m+5){
		f[i][0]=f[i][1]=f[i][2]=f[i][3]=0x3f3f3f3f;//手动赋值成最大值 
	}
	deque<node> q;//双端队列 
	q.pb({1,1,3});//出发点 
	f[id(1,1)][3]=0;
	while(q.size()){
		int x=q.front().x,y=q.front().y,z=q.front().z;
		q.pop_front();
		rep(i,0,3){
			if(i==z)continue;//方向相对 
			int nx=x+dx[i],ny=y+dy[i];
			if((nx<1||ny<1||nx>n||ny>m)&&(nx!=n||ny!=m+1))continue;//越界 
			if(g[x][y]=='A'){
				if(abs(i-z)==2&&f[id(x,y)][z]<f[id(nx,ny)][z]){
					f[id(nx,ny)][z]=f[id(x,y)][z];q.push_front({nx,ny,z});//不修改，花费为0，从队首入队 
				}else if(f[id(x,y)][z]+1<f[id(nx,ny)][(i+2)&3]){//(i+2)&3表示i相对的方向 
					f[id(nx,ny)][(i+2)&3]=f[id(x,y)][z]+1;q.push_back({nx,ny,(i+2)&3});//花费为1，从队尾入队 
				}
			}else if(g[x][y]=='B'){
				if(((z==1&&i==0)||(i==1&&z==0)||(z==2&&i==3)||(i==2&&z==3))&&f[id(x,y)][z]<f[id(nx,ny)][(i+2)&3]){
					f[id(nx,ny)][(i+2)&3]=f[id(x,y)][z];q.push_front({nx,ny,(i+2)&3});//不修改 
				}else if(f[id(x,y)][z]+1<f[id(nx,ny)][(i+2)&3]){
					f[id(nx,ny)][(i+2)&3]=f[id(x,y)][z]+1;q.push_back({nx,ny,(i+2)&3});
				}
			}else if(g[x][y]=='C'){
				if(((z==3&&i==0)||(i==3&&z==0)||(z==2&&i==1)||(i==2&&z==1))&&f[id(x,y)][z]<f[id(nx,ny)][(i+2)&3]){
					f[id(nx,ny)][(i+2)&3]=f[id(x,y)][z];q.push_front({nx,ny,(i+2)&3});//不修改 
				}else if(f[id(x,y)][z]+1<f[id(nx,ny)][(i+2)&3]){
					f[id(nx,ny)][(i+2)&3]=f[id(x,y)][z]+1;q.push_back({nx,ny,(i+2)&3});
				}
			}
		}
	}
}
signed main(){
	scanf("%d",&T);
	while(T--){
		scanf("%d%d",&n,&m);
		rep(i,1,n){
			scanf("%s",s+1);
			g[i]=" ";
			rep(j,1,m){
				g[i].pb(s[j]);
			}
		}
		bfs();//01 BFS
		printf("%d\n",f[id(n,m+1)][3]);//答案 
	}
	return 0;
}

```

[AC 记录](https://atcoder.jp/contests/abc431/submissions/71017071)

---

### 题解 6：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：lzdll（UID 925129）
- 发布时间：2025-11-12 20:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7zu3onvq

## 思路
这道题看上去非常长，其实就是简单的双端队列 BFS。跟 [P4667](https://www.luogu.com.cn/problem/P4667) 差不多。

简单介绍一下双端队列 BFS。它可以做到在一个边权只有 $0$ 和 $1$ 的图上进行单源最短路。每一次入队时，如果边权是 $1$ 则从队尾入队，如果是 $0$ 就从队头入队。

然后这道题基本就做完了，三种镜子各建立一个花费数组，然后双端队列 BFS 即可。

注意本题多测，不要使用 `memset` 赋值。

## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200005;
int T,n,m;
int mp[N];
inline int hax(int i,int j) {
	return i*m+j;
}
deque<pair<int,int> >q;
int dis[4][N],ans;
int dx[]= {0,1,0,-1},dy[]= {1,0,-1,0};
bool cost[3][4][4];
void bfs() {
	while(!q.empty())q.pop_front();
	q.push_back({0,hax(0,0)});
	dis[0][hax(0,0)]=0;
	ans=0xccfccfccfccfccf;
	while(!q.empty()) {
		int d=q.front().first,x=q.front().second/m,y=q.front().second%m;
		q.pop_front();
		if(x==n-1&&y==m-1) {
			ans=min(ans,cost[mp[hax(n-1,m-1)]][d][0]+dis[d][hax(n-1,m-1)]);
		}
		for(int i=0; i<4; ++i) {
			int xx=x+dx[i],yy=y+dy[i];
			if(xx<0||yy<0||xx>=n||yy>=m)continue;
			int w=cost[mp[hax(x,y)]][d][i];
			if(dis[i][hax(xx,yy)]>dis[d][hax(x,y)]+w) {
				dis[i][hax(xx,yy)]=dis[d][hax(x,y)]+w;
				if(w==1) q.push_back({i,hax(xx,yy)});
				else q.push_front({i,hax(xx,yy)});
			}
		}
	}
}
signed main() {

	std::ios::sync_with_stdio(0),cin.tie(0);
	memset(cost,1,sizeof cost);
	cost[0][0][0]=cost[0][1][1]=cost[0][2][2]=cost[0][3][3]=0;
	cost[1][0][1]=cost[1][1][0]=cost[1][3][2]=cost[1][2][3]=0;
	cost[2][0][3]=cost[2][1][2]=cost[2][3][0]=cost[2][2][1]=0;
	cin>>T;
	while(T--) {
		cin>>n>>m;
		for(int i=0; i<n; ++i) {
			for(int j=0; j<m; ++j) {
				char ch;
				cin>>ch;
				mp[hax(i,j)]=ch-'A';
				for(int x=0;x<4;++x) dis[x][hax(i,j)]=0x3f3f3f3f3f3f3f;
			}
		}
		bfs();
		cout<<ans<<"\n";
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：Rainsleep（UID 666796）
- 发布时间：2025-11-12 09:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wyiff2y9

[cnblog](https://www.cnblogs.com/Rainsheep/p/19206153)

自然的想法是 dp，但是需要考虑后效性。不难看出这个图中重复到达一个状态一定是不优的，所以用喜欢的方法怎么做都行，注意到边权只有 $0,1$ 所以直接 01bfs 复杂度就是 $O(nm)$ 的，实现上有一点小技巧。

我令 $0 \sim 3$ 分别表示上右下左，那么：

（令前后光束朝向分别为 $k_1, k_2$）

+ 当 $k_1 \oplus k_2 = 2$，无法转移（没有镜像反射的可能）
+ 当 $s[nx][ny] = A$ 时，若 $k_1 \oplus k_2 = 0$ 时边权为 $0$，其余为 $1$。
+ 当 $s[nx][ny] = B$ 时，若 $k_1 \oplus k_2 = 3$ 时边权为 $0$，其余为 $1$。
+ 当 $s[nx][ny] = C$ 时，若 $k_1 \oplus k_2 = 1$ 时边权为 $0$，其余为 $1$。

应该能避免一些复杂的写法。

[code](https://atcoder.jp/contests/abc431/submissions/70839561)

---

### 题解 8：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-11-11 18:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vzga4sqy

首先想一下 dp，发现有后效性，高斯消元又不行，观察一下发现是求路径最短，考虑最短路。

首先，把每个格点拆成上下左右四个，于是有三种连边方式，参考题面中的三张图。

- A，直接上连下，左连右。

- B，左连下，上连右。

- C，左连上，下连右。

边权也是好办的，用原来的镜子的连边的边权就为 $0$，否则就是 $1$。

注意！光线必须从最后一个点的右边出去。

:::info[code]

```cpp

#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+7;
int n,m;
inline int id(int p,int i,int j)
{
	return (i-1)*m+j+p*n*m;
}
struct Node
{
	int to,val;
};
vector<Node> edge[N];
int dis[N];
inline void add(int i,int j,int w)
{
	edge[i].push_back({j,w});
	edge[j].push_back({i,w});
}
priority_queue< pair<int,int> > q;
/*
 2
0 1
 3
*/
inline void solve()
{
	cin>>n>>m;
	char s[n+2][m+2];
	for(int i=1;i<=n*m*4;i++) edge[i].clear(),dis[i]=1e9;
	memset(s,' ',sizeof(s));
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			cin>>s[i][j];
			if(s[i][j]=='A')
			{
				add(id(0,i,j),id(1,i,j),0);
				add(id(2,i,j),id(3,i,j),0);
				add(id(0,i,j),id(3,i,j),1);
				add(id(0,i,j),id(2,i,j),1);
				add(id(2,i,j),id(1,i,j),1);
				add(id(3,i,j),id(1,i,j),1);
			}
			else if(s[i][j]=='B')
			{
				add(id(0,i,j),id(1,i,j),1);
				add(id(2,i,j),id(3,i,j),1);
				add(id(0,i,j),id(3,i,j),0);
				add(id(0,i,j),id(2,i,j),1);
				add(id(2,i,j),id(1,i,j),0);
				add(id(3,i,j),id(1,i,j),1);
			}
			else
			{

				add(id(0,i,j),id(1,i,j),1);
				add(id(2,i,j),id(3,i,j),1);
				add(id(0,i,j),id(3,i,j),1);
				add(id(0,i,j),id(2,i,j),0);
				add(id(2,i,j),id(1,i,j),1);
				add(id(3,i,j),id(1,i,j),0);
			}
			if(i<n)add(id(3,i,j),id(2,i+1,j),0);
			if(j<m)add(id(1,i,j),id(0,i,j+1),0);
		}
	}
	q.push({0,id(0,1,1)});
	dis[id(0,1,1)]=0;
	while(!q.empty())
	{
		int x=q.top().second;
		q.pop();
		for(auto A:edge[x])
		{
			int v=A.to;
			int w=A.val;
			if(dis[v]>dis[x]+w)
			{
				dis[v]=dis[x]+w;
				q.push({-dis[v],v});
			}
		}
	}
	cout<<dis[id(1,n,m)]<<'\n';
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0); 
	int T;
	cin>>T;
	while(T--) solve();
}
```


:::

---

### 题解 9：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：CommandSR（UID 844860）
- 发布时间：2025-11-11 14:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/owzxqev0

## 题意

[link](https://www.luogu.com.cn/problem/AT_abc431_e)

## 题解

对每个点的光路四个方向分成四个状态，即拆点，建图，每个点向四个方向连边，如果对应反射类型和当前格子相同相同边权就是 $1$ 否则就是 $0$。

可以直接跑最短路，复杂度 $O(m\log m)$，因为 $HW \le 2\times10^5$，所以边数 $m$ 是 $10^6$ 规模的，可以通过。

## Code

```cpp
#include <bits/stdc++.h>
//#define int long long
#define ll long long
#define pc putchar
#define db double
#define sz(x) ((int)x.size())
#define F(i, a, b) for (int i = (a); i <= (b); ++i)
#define D(i, a, b) for (int i = (a); i >= (b); --i)
#define TM cerr<<fabs(&Med-&Mbe)/1048576.0<<"MB "<<1.0*clock()/CLOCKS_PER_SEC*1000<<"ms\n";
#define FIO ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
using namespace std;
inline ll rd() {
	ll x = 0; bool f = 1; char ch = getchar();
	while (ch < '0' || ch > '9') { if (ch == '-') f = 0; ch = getchar(); }
	while (ch >= '0' && ch <= '9') x = (x << 1) + (x << 3) + (ch ^ 48), ch = getchar();
	return (f ? x : (-x));
}
inline void wr(ll x) {
	if (x < 0) pc('-'), x = -x;
	if (x > 9) wr(x / 10);
	pc(x % 10 + '0');
}
const int dx[4] = {-1, 1, 0, 0}, dy[4] = {0, 0, -1, 1};
const int dx2[4] = {0, 0, -1, 1}, dy2[4] = {-1, 1, 0, 0}, dd2[4] = {2, 3, 0, 1};
const int dx3[4] = {0, 0, 1, -1}, dy3[4] = {1, -1, 0, 0}, dd3[4] = {3, 2, 1, 0};
int n, m;
vector<vector<char>> a;
struct V {
	int x, y, d;
};
V calc(int x, int y, int d, char op) {
	int xx=x, yy=y, dd=d;
	if (op == 'A') {
		dd = d;
		xx = x + dx[d];
		yy = y + dy[d];
	} else if (op == 'B') {
		dd = dd2[d];
		xx = x + dx2[d];
		yy = y + dy2[d];
	} else if (op == 'C') {
		dd = dd3[d];
		xx = x + dx3[d];
		yy = y + dy3[d];
	}
	return {xx,yy,dd};
}
const int inf = 1e9;
#define id(i,j,k) (k*n*m+(i-1)*m+j)
int maxm;
int hd[4*200000+5], ec;
struct E {
	int to, val, nxt;
} e[12*2000000+5];
void AE(int u, int v, int w) {
	e[++ec] = {v, w, hd[u]}, hd[u] = ec;
}
int dis[4*200000+5];
bool vis[4*200000+5];
struct O {
	int id, val;
	friend bool operator < (O u, O v) {
		return u.val > v.val;
	}
};
void Dij(int S) {
	F(i, 1, maxm) vis[i] = 0, dis[i] = inf;
	priority_queue<O> q;
	q.push({S, 0}), dis[S] = 0;
	while (!q.empty()) {
		int u = q.top().id; q.pop();
		if (vis[u]) continue; vis[u] = 1;
		for (int i = hd[u]; i; i = e[i].nxt) {
			int v = e[i].to;
			if (dis[v] > dis[u] + e[i].val) {
				dis[v] = dis[u] + e[i].val;
				q.push({v, dis[v]});
			}
		}
	}
}
void GOGO() {
	FIO
	cin >> n >> m;
	maxm = id(n,m,3)+1;
	F(i, 1, maxm) hd[i] = 0; ec = 0;
	a.resize(n+2);
	F(i, 1, n) {
		a[i].resize(m+2);
		F(j, 1, m) {
			cin >> a[i][j];
		}
	}
	F(i, 1, n) F(j, 1, m) F(d, 0, 3) {
		F(k, 0, 2) {
			V u = calc(i,j,d,'A'+k);
			int xx = u.x, yy = u.y, dd = u.d;
			if (xx == n && yy == m+1) {
				AE(id(i,j,d), maxm, ('A'+k==a[i][j])?0:1);
				continue;
			}
			if (xx < 1 || xx > n || yy < 1 || yy > m) continue;
			AE(id(i,j,d), id(xx,yy,dd), ('A'+k==a[i][j])?0:1);
		}
	}
	Dij(id(1,1,3));
	cout << dis[maxm] << '\n';
}
signed main() {
	FIO
	int T; cin >> T;
	F(_, 1, T) GOGO();
	return 0;
}
```

---

### 题解 10：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：jianghz（UID 928326）
- 发布时间：2025-11-16 09:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n8swiw9x

观察一个性质：如果我们修改了某一个镜子的朝向，那么光不会再经过这里。

证明很简单，如果光还会经过这里，我们必然可以不修改或修改为另一个状态，这样显然更优。

考虑使用 Dijkstra。我们设左上顶点的编号是 $(1, 1)$，光只能从 $(1, 0)$ 向左发射，不然会越界。光在进入一个结点时，我们求出不修改镜面状态反射的方向，以及修改后反射的方向，代价则为是否修改。最后判断光是否到了 $(n, m + 1)$。

具体实现细节中值的注意的是，每个位置的 dis 数组要存储光的方向。

[代码](https://atcoder.jp/contests/abc431/submissions/70852995)

---

### 题解 11：[ABC431E] Reflection on Grid 题解

- 作者：EasonCyx（UID 684354）
- 发布时间：2025-11-09 17:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w7a50ph8

# 题解
[题目传送门](https://www.luogu.com.cn/problem/AT_abc431_e)
## 思路
写一个转换光线方向的函数。当镜面类型为 A 时，光线方向不变。当镜面类型为 B 且光线水平，或镜面类型为 C 且光线方向垂直时，光线方向右转 $90$ 度。否则左转 $90$ 度。

考虑最短路算法，队列中记录点的坐标，离开点时的方向和改变类型的点的个数。
## AC Code
``` cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
inline int read()
{
	int x = 0,p = 1;
	char c = getchar();
	while(c > '9' || c < '0')	p = c == '-' ? -1 : 1,c = getchar();
	while(c >= '0' && c <= '9')	x = (x << 1) + (x << 3) + (c ^ 48),c = getchar();
	return p * x;
}
template<typename _Tp> inline void _write(_Tp x) { if(x > 9) _write(x / 10); putchar(x % 10 | 48); }
template<typename _Tp> inline void write(_Tp x) { if(x < 0) putchar('-'),x = -x; _write(x); }
template<typename _Tp> inline void writeln(_Tp x) { write(x); puts(""); }
const int N = 2e5 + 10;
int n,m;
int dx[] = {0,1,0,-1};
int dy[] = {1,0,-1,0};
const int inf = 21e8;
struct point
{
	int x,y,d,step;
	bool operator < (const point& p) const { return step > p.step; }
};
int change(int d,char c)
{
	if(c == 'A')	return d;
	if((c == 'B' && (d == 0 || d == 2)) || (c == 'C' && (d == 1 || d == 3)))	return (d + 1) % 4;
	return (d + 3) % 4;
}
void solve()
{
	n = read(); m = read();
	vector<vector<char> > mp(n + 1,vector<char>(m + 1));
	vector<vector<vector<int> > > dst(n + 1,vector<vector<int> >(m + 1,vector<int>(4,inf))); 
	for(int i = 1;i <= n;i++,getchar())
		for(int j = 1;j <= m;j++)
			mp[i][j] = getchar();
	priority_queue<point> q; q.push((point){1,0,0,0});
	dst[1][0][0] = 0; int ans = inf;
	while(!q.empty())
	{
		point u = q.top(); q.pop();
		if(dst[u.x][u.y][u.d] != u.step)	continue;
		u.x += dx[u.d]; u.y += dy[u.d];
		if(u.x == n && u.y == m + 1) { ans = min(ans,u.step); continue; }
		if(u.x < 1 || u.y < 1 || u.x > n || u.y > m)	continue;
		for(char c = 'A';c <= 'C';c++)
		{
			point v = u;
			if(mp[v.x][v.y] != c)	v.step++;
			v.d = change(v.d,c);
			if(dst[v.x][v.y][v.d] <= v.step)	continue;
			q.push(v);
			dst[v.x][v.y][v.d] = v.step;
		}
	}
	writeln(ans);
}
signed main()
{
	int T = read();
	while(T--)	solve();
	return 0;
}
```
[Atcoder提交记录](https://atcoder.jp/contests/abc431/submissions/64291359)

---

### 题解 12：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：Debug618（UID 558147）
- 发布时间：2025-11-11 18:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/baigzytw

## 思路

可以转化为一个最短路问题求解。

考虑怎么设定光线的状态。显然，状态需要包含当前光线的位置 $(x,y)$。其次，光线的方向也需要考虑，因为不同的方向会造成不同的结果。于是一个状态可以用三元组 $(x,y,r)$ 表示，意义是“光线**即将**沿方向 $r$ 射入位置 $(x,y)$”。（当然你也可以用其他定义方式，不过下文都使用这种方式义）

举个例子，对于以下这张图：

![](https://cdn.luogu.com.cn/upload/image_hosting/7npgc5co.png)

假设左侧格子的位置是 $(2,3)$，右侧格子位置是 $(2,4)$，那么光线在射入左侧格子前状态为 $(2,3,\text{down})$，在射出左侧格子后状态为 $(2,5,\text{right})$。

接下来考虑光线怎么走。在普通的网格最短路中可以朝四个或八个方向走，而这道题目的行走方式是：如果这个格子有类型 `B` 的镜子，则**向右射入**格子的光线会向下射出，**向下射入**的光线会向右射出等等（注意，方向在这里指的是光线的朝向，不要理解错了）。于是可以仿照网格最短路，每次枚举光线即将射入的格子的镜子类型，计算出光线在经过这个格子后的状态信息，然后就变成了经典最短路问题。

## Code

```cpp
#include <bits/stdc++.h>
using namespace std; 

const int INF = 1e9; 

struct Node {
	int x, y, rot, dist; 
	
	Node (int x = 0, int y = 0, int rot = 0, int dist = 0) : x(x), y(y), rot(rot), dist(dist) {}
	
	bool operator < (const Node &cmp) const {
		return dist > cmp.dist; 
	}
}; 

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 
	
	// 用 0~3 分别表示上、下、左、右
	int ds[4][2] = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}}; 
	
	int t; 
	cin >> t; 
	while (t--) {
		int n, m; 
		cin >> n >> m; 
		vector<string> s(n + 1); 
		for (int i = 1; i <= n; i++) {
			cin >> s[i]; 
			s[i] = " " + s[i]; 
		}
		priority_queue<Node> q; 
		vector<vector<vector<int>>> dis(n + 5, vector<vector<int>>(m + 5, vector<int>(4, INF))); 
		q.emplace(1, 1, 3, 0); // 初始的时候，光线即将射入位置 (1,1)，方向为向右
		dis[1][1][3] = 0; 
		while (!q.empty()) {
			auto [x, y, rot, dist] = q.top(); 
			if (x == n && y == m + 1) { // 如果射出网格就输出距离作为答案。可以不用判断方向，因为在位置合法的情况下，只有一种方向能够到达终点
				cout << dist << '\n'; 
				break; 
			}
			q.pop(); 
			for (int i = 0; i < 3; i++) { // 枚举当前方格的镜子类型，0~2 分别表示 A~C
				int trot = rot ^ i + (bool) i, tx = x + ds[trot][0], ty = y + ds[trot][1], tdist = dist + (i != s[x][y] - 'A'); 
				// 使用比较巧妙的方式计算射出当前方格后的光线方向，看不懂可以自己手算一下。如果懒也可以直接 if 判断
				if ((tx < 1 || tx > n || ty < 1 || ty > m) && !(tx == n && ty == m + 1) || tdist >= dis[tx][ty][trot]) continue; // 如果状态不合法就跳过，注意即将射入 (n,m+1) 的光线是合法的，因为那是终点
				q.emplace(tx, ty, trot, tdist); 
				dis[tx][ty][trot] = tdist; 
			}
		}
	}
	return 0; 
}

```

*完结撒花！*

---

### 题解 13：题解：AT_abc431_e [ABC431E] Reflection on Grid

- 作者：XiaoZi_qwq（UID 527070）
- 发布时间：2025-11-11 16:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y9f24atp

首先，我们可以预处理每一个方向遇到每一种镜子会变成哪种方向。

然后，因为点数只有 $2\times 10^5$，乘上 $4$ 个方向，也就是说总状态数也只有 $8 \times 10^5$ 个，完全可以搜索。

其次，我们发现：在当前节点走向下一个节点时。如果不修改方向（镜子），那么花费为 $0$；修改方向（镜子），花费为 $1$。这是典型的 $01$ bfs 求最短路的题目。

最后，多测记得清空。

[AC code](https://atcoder.jp/contests/abc431/submissions/70789722)

---

