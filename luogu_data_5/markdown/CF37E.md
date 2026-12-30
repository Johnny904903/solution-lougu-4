# CF37E Trial for Chief

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF37E

## 题目描述

科学家们在破译了伯兰字典后，成功读懂了当时编年史家的记录。例如，他们了解到古代伯兰部落酋长的选拔方式。

一旦选出了足够的竞选者，就会在他们之间进行如下测试：部落首领拿出一块由横纵条纹划分成相同大小方格的石板（石板由 $N$ 行 $M$ 列组成），并将每个方格涂成黑色或白色。然后，每位竞选者会得到一块同样大小但全为白色的石板。在一天之内，竞选者可以将任意一组相互连通的方格涂成某种颜色。所谓连通，是指这组方格中任意两格之间存在一条只经过该组方格的路径，且路径上任意相邻方格都有公共边。每位竞选者的目标是将自己的石板涂成与首领一样的样式。最先完成的人就能成为新的酋长。

科学家已经找到了由古代伯兰部落首领涂好的这块石板。请帮助他们确定，如果要将自己的石板按照给定方式涂色，至少需要多少天。

## 输入格式

第一行包含两个整数 $N$ 和 $M$（$1 \leq N, M \leq 50$），表示石板的行数和列数。接下来的 $N$ 行每行包含 $M$ 个字符，表示石板最终的涂色情况。字符 $W$ 表示该方格应为白色，$B$ 表示应为黑色。

## 输出格式

输出一个整数，表示将石板涂成指定样式所需的最少操作次数，每次操作涂色一块相互连通的区域。

## 样例

### 样例输入 #1

```text
3 3
WBW
BWB
WBW
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
2 3
BBB
BWB
```

### 样例输出 #2

```text
1
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：CF37E Trial for Chief 题解

- 作者：jianhe（UID 613794）
- 发布时间：2024-08-04 20:33
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ir5tfy0a

**upd**：修改了两处笔误。

第一次独立想出了一道 *2600，写篇题解纪念一下。

和 [qoj 5416](https://qoj.ac/problem/5416) 类似的思路，考虑将得到给定图案的过程 **倒过来** 做，则题面变成了：对于给定的图案，每次可以把一个相同颜色的四连通区域染成白色或黑色，求最少的染色次数使颜色均为白色。

那我们考虑给定图案中 **黑色图案组成的连通块**，其实要求的就是：把连通块 **合并** 所需的最少染色次数。

那么我们就对于每一个单元格，与周围四个方格连边，若颜色相同边权为 $0$，否则为 $1$。

然后跑最短路即可。注意 `dijkstra` 会被卡常，而 `spfa` 可轻松通过。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define fi first
#define se second
const ll N=55,M=500010,inf=1e9;
ll n,m,px,py,ct,ans=1e9,h[M],dis[M],a[N][N];
ll dx[]={-1,0,0,1};
ll dy[]={0,-1,1,0};
bool vis[M];
char c;
vector<pair<ll,ll> > e[M];
bool check(ll x,ll y){return 1<=x&&x<=n&&1<=y&&y<=m;}
void add(ll u,ll v,ll w){e[u].push_back({v,w});}
void spfa(ll s){
	ll res=0;
	for(int i=1;i<=n*m;i++) dis[i]=inf,vis[i]=0;
	dis[s]=vis[s]=1;
	queue<ll> q;q.push(s);
	while(!q.empty()){
		int u=q.front();
    	q.pop(),vis[u]=0;
    	for(auto ed:e[u]){
      		int v=ed.fi,w=ed.se;
      		if(dis[v]>dis[u]+w){
				dis[v]=dis[u]+w;
        		if(!vis[v]) q.push(v),vis[v]=1;
      		}
    	}
	}
	for(int i=1;i<=n;i++)
		for(int j=1;j<=m;j++)
			if(!a[i][j]) res=max(res,dis[(i-1)*m+j]);
	ans=min(ans,res);
}
int main(){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=m;j++){
			cin>>c;
			if(c=='W') a[i][j]=1;
		}
	for(int i=1;i<=n;i++)
		for(int j=1;j<=m;j++)
			for(int k=0;k<4;k++)
				if(check(px=i+dx[k],py=j+dy[k]))
					add((i-1)*m+j,(px-1)*m+py,(a[i][j]!=a[px][py]));
	for(int i=1;i<=n*m;i++) spfa(i);
	cout<<ans;
	return 0;
}
```

---

### 题解 2：题解 CF37E Trial for Chief

- 作者：XL4453（UID 223559）
- 发布时间：2021-11-08 15:57
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/49tjqrl8

### 题意：

给一张全白的图，每一次可以选一块连续的染成黑色或白色，求到给定的最终结果的最少染色次数。

---
### 解题思路：

提供一种不一样的理解方式。

由于原问题中是每一次是将一片染成一样的颜色，那么我们考虑这个过程的逆过程，也就是将最终状态还原到白色的，容易发现每一个正操作都有唯一的逆操作与之对应（也就是每一种涂色都可以还原）。

显然每一次涂色（还原）一定是涂连续的一整块，否则有可能会在后面要求重新补上，方案数一定不会更优。

那么每一次涂色就是将一个连续的块和两边的不一样的颜色连在了一起（注意这里可以重复在一块上操作，也就是样例一的那一种操作方式），考虑将所有的联通块连到一起，然后在每两个之间建立一条边权为 $1$ 的边，最后对于每一个点跑一遍最短路到最远的联通块的距离就是以这个点为第一次染色需要用的最少染色次数。

随后发现，其实没有必要那么复杂，求出联通块并将其连到一起其实可以直接用建立边权为 $0$ 的边来代替。  

本题数据范围很小，没有必要用堆优化。

---

注意不要用 next 作为变量名。

---
### 代码：
```cpp
#include<queue>
#include<cstdio>
#include<cstring>
using namespace std;
const int MAXN=500005;
int n,m,f[55][55],head[MAXN],next_[MAXN],num[MAXN],w[MAXN],d[MAXN],B,dx[5]={1,-1,0,0},dy[5]={0,0,1,-1},tot,ans=2147483647;
bool v[MAXN];
queue<int> q;
char c;
char get(){
	char c1=getchar();
	while(c1==' '||c1=='\n'||c1=='\r')c1=getchar();
	return c1;
}
int id(int x,int y){return (x-1)*m+y;}
void add(int x,int y,int z){
	next_[++tot]=head[x];head[x]=tot;num[tot]=y;w[tot]=z;
	next_[++tot]=head[y];head[y]=tot;num[tot]=x;w[tot]=z;
}
void SPFA(int s){
	for(int i=1;i<=n*m;i++)d[i]=1e9;
	q.push(s);
	d[s]=1;v[s]=1;
	while(!q.empty()){
		int now=q.front();
		q.pop();
		v[now]=0;
		for(int i=head[now];i;i=next_[i]){
			if(d[now]+w[i]<d[num[i]]){
				d[num[i]]=d[now]+w[i];
				if(v[num[i]]==0){
					q.push(num[i]);
					v[num[i]]=1;
				}
			}
		}
	}
	int now_ans=0;
	for(int i=1;i<=n;i++)
	for(int j=1;j<=m;j++)
	if(f[i][j]==0)
	now_ans=max(now_ans,d[id(i,j)]);
	ans=min(ans,now_ans);
}
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=n;i++)
	for(int j=1;j<=m;j++){
		c=get();
		if(c=='W')f[i][j]=1;
		else f[i][j]=0,B=1;
	}
	if(B==0)return 0&printf("0\n");
	for(int i=1;i<=n;i++)
	for(int j=1;j<=m;j++)
	for(int k=0;k<=3;k++)
	if(i+dx[k]<=n&&i+dx[k]>=1&&j+dy[k]<=m&&j+dy[k]>=1)
	add(id(i,j),id(i+dx[k],j+dy[k]),(f[i][j]==f[i+dx[k]][j+dy[k]]?0:1));
	for(int i=1;i<=n*m;i++)SPFA(i);
	printf("%d\n",ans);
	return 0;
}
```

---

### 题解 3：转化图论-CF37E-解题报告

- 作者：i207M（UID 58302）
- 发布时间：2018-07-07 19:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/t2psneu8

~~此题竟然没有题解，赶快来一发~~

题意是给你一张$NM$的图，每个点有黑色和白色，初始全为白色，每次可以把一个相同颜色的连续区域染色，求最少的染色次数；

首先是结论：每个点向四个方向建边，如果颜色一样边权为0，否则为1，从每个点出发，跑一遍最短路，答案即为$min(maxDistoBlackPoint)+1$；（特判全白）

证明可以这么想：

每经过一个不同的颜色，就要多染一次色，于是图上的点到最远的黑点的距离+1就是至少染色的次数；

染色这样，先染距离<=mx的，再染<=ans-1...<=0的，一共mx+1次；

为啥是黑色？因为初始是白的；

```cpp
#include<iostream>
#include<cstdio>
#include<cstdlib>
#include<cmath>
#include<cstring>
#include<string>
#include<algorithm>
#include<vector>
#include<map>
#include<set>
#include<list>
#include<queue>
#include<stack>
#include<bitset>
#include<deque>
using namespace std;
#define ll long long
#define inf 0x3f3f3f3f
#define ri register int
#define il inline
#define fi first
#define se second
#define mp make_pair
#define pi pair<int,int>
#define mem0(x) memset((x),0,sizeof (x))
#define mem1(x) memset((x),0x3f,sizeof (x))
#define gc getchar
template<class T>void in(T &x) {
    x = 0; bool f = 0; char c = gc();
    while (c < '0' || c > '9') {if (c == '-') f = 1; c = gc();}
    while ('0' <= c && c <= '9') {x = (x << 3) + (x << 1) + (c ^ 48); c = gc();}
    if (f) x = -x;
}
#undef gc
#define N 10000
#define M N<<3
int n, m;
bool hvb;
bool p[N][N];
int ans = inf;
int xx[] = { -1, 0, 1, 0}, yy[] = {0, 1, 0, -1};
il getn(int x, int y) {
    return m * (x - 1) + y;
}
int v[M], u[M], w[M], nx[M];
int cnt, head[N];
il void add(int uu, int vv, int ww) {
    u[++cnt] = uu, v[cnt] = vv, w[cnt] = ww, nx[cnt] = head[uu];
    head[uu] = cnt;
}
int d[N];
int vis[N];
void spfa(int s) {
    mem1(d);
    mem0(vis);
    queue<int>q;
    d[s] = 0;
    vis[s] = 1;
    q.push(s);
    while (!q.empty()) {
        int x = q.front(); q.pop();
        for (ri i = head[x]; i; i = nx[i]) {
            if (d[v[i]] > d[x] + w[i]) {
                d[v[i]] = d[x] + w[i];
                if (!vis[v[i]]) {
                    vis[v[i]] = 1;
                    q.push(v[i]);
                }
            }
        }
        vis[x] = 0;
    }
}
vector<int> bl;
signed main() {
    in(n), in(m);
    char tc[3];
    for (ri i = 1; i <= n; ++i) {
        for (ri j = 1; j <= m; ++j) {
            scanf("%1s", tc);
            p[i][j] = (tc[0] == 'B');
            hvb |= p[i][j];
            if (p[i][j]) bl.push_back(getn(i, j));
        }
    }
    if (!hvb) {
        puts("0");
        return 0;
    }
    for (ri i = 1; i <= n; ++i) {
        for (ri j = 1; j <= m; ++j) {
            for (ri k = 0; k < 4; ++k) {
                int tx = i + xx[k], ty = j + yy[k];
                if (tx < 1 || tx > n || ty < 1 || ty > m) continue;
                add(getn(i, j), getn(tx, ty), p[i][j] != p[tx][ty]);
            }
        }
    }
    for (ri i = 1; i <= n; ++i) {
        for (ri j = 1; j <= m; ++j) {
            int k = getn(i, j);
            spfa(k);
            int tmp = 0;
            for (ri h = 0, hi = bl.size(); h < hi; ++h) {
                tmp = max(tmp, d[bl[h]]);
            }
            ans = min(ans, tmp);
        }
    }
    printf("%d", ans + 1);
    return 0;
}
```

---

### 题解 4：题解：CF37E Trial for Chief

- 作者：ZHR100102（UID 947153）
- 发布时间：2025-10-16 20:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/62uj8r4w

[Blog](https://www.cnblogs.com/zhr0102/p/18888128)

不错的图论结论题。

注意到正着考虑不好想，因此考虑**倒序操作**，将终态设为起点，初态设为终点。

不难发现倒序操作后只有对某个**极大同色连通块**操作才是最优的，并且如果某个连通块不同色就无法进行操作。因为如果不选极大同色连通块，则选的一定是一个子连通块，一定被某个更大的连通块所包含，在大连通块被操作之后就不会让小连通块一起改变，花费一定更多。

因此原问题被转化为：有黑白两种颜色，每次你能反转一个极大同色连通块的颜色，求全部变成白色的最小操作次数。

发现反转的过程很像 **BFS 逐层拓展**的过程，如果一直选一个点所在的连通块反转，那么就相当于以该连通块为起点扩展一层 BFS，则最终需要的反转次数就是**从该连通块到其余连通块的最大距离**。

可以证明**选多个点为反转中心一定是不优的**，因为最终某个子图操作下界就是**子图直径的一半（上取整）**，多个子图拼起来并不会让最终方案更优，反而会让步数更多。

因此用 BFS 求出所有连通块，枚举每个点为起点跑 BFS 取最远距离即可；或者用 01 BFS 来实现也是可以的。注意如果最后变成的是黑色，要多花一步变成白色，这个可以根据最远距离的奇偶性判断。

时间复杂度 $O(n^2m^2)$。

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc(x) (tr[x].ls)
#define rc(x) (tr[x].rs)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
using pi=pair<int,int>;
const int N=55,inf=0x3f3f3f3f;
int gox[]={0,0,1,-1};
int goy[]={1,-1,0,0};
int n,m,dis[N][N],ans=inf;
bitset<N>a[N],vis[N];
int h,t;
pi q[100005];
bool legal(int x,int y)
{
    return (1<=x&&x<=n&&1<=y&&y<=m);
}
void solve(int sx,int sy)
{
    int res=0;
    memset(dis,0x3f,sizeof(dis));
    dis[sx][sy]=0;
    h=t=50000;
    q[t++]={sx,sy};
    for(int i=1;i<=n;i++)vis[i].reset();
    while(t-h)
    {
        pi u=q[h++];
        int x=u.fi,y=u.se;
        if(vis[x][y])continue;
        vis[x][y]=1;
        for(int i=0;i<4;i++)
        {
            int tx=x+gox[i],ty=y+goy[i],w=(a[x][y]^a[tx][ty]);
            if(legal(tx,ty)&&dis[tx][ty]>dis[x][y]+w)
            {
                dis[tx][ty]=dis[x][y]+w;
                if(w==0)q[--h]={tx,ty};
                else q[t++]={tx,ty};
            }
        }
    }
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)
            res=max(res,dis[i][j]);
    ans=min(ans,(((res&1)^(a[sx][sy]&1))==0?res:res+1));
}
int main()
{
    //freopen("sample.in","r",stdin);
    //freopen("sample.out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            char c;
            cin>>c;
            a[i][j]=(c=='W'?0:1);
        }
    }
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)
            solve(i,j);
    cout<<ans;
    return 0;
}
```

---

### 题解 5：题解 CF37E 【Trial for Chief】

- 作者：thecold（UID 247650）
- 发布时间：2020-07-28 10:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p44j0ctv

[CF37E Trial for Chief](https://www.luogu.com.cn/problem/CF37E)

本题做法为最短路连边方式为每个点向上下左右四个点进行连边，如果颜色相同则为0，不同则为1.

原因：我们可以认为边权的含义是已经将当前节点染成目标颜色，将其相邻格子也染成目标颜色的所需代价，那么相同颜色的我们就一起染了不就好了

所以我们枚举最后一个染色的格子，跑一遍单源最短路

### 其中每跑一遍要记录一些最远的黑色格点的距离，并对每次枚举出来的结果取最小值。



------------

## 每次跑一边记录最远黑色格点是为了干啥呢？

为了看一下当我最后一次染色为（i ， j）时，所需要的最小代价。

## 而对这些最远黑色格点的距离取min干啥？

为了找到最优解

但是最后别忘了加1，因为我们枚举的那个点其实也是需要被染上色的

分为两种情况：

第一种是最后染上黑色，那肯定最后也是需要染色的

第二种是最后染成了白色，为什么这个时候可能成为最优解呢，我们看第一个样例即可

### 这个样例也就充分证明了为啥不是求连通块个数

所以最后一个枚举到的一定会染色，所以要ans + 1

# 但是全白就特判成0就好了


$$Code$$

```
#include<cstdio>
#include<cctype>
#include<algorithm>
#include<queue>
#include<cstring>
#include<map>
#include<vector>
using namespace std;
inline int read()
{
	int res = 0;
	char c;
	bool flag = true;
	c = getchar();
	while(!isdigit(c))
	{
		if(c == '-')	flag = false;
		c = getchar();
	}
	while(isdigit(c))
	{
		res = res * 10 + (c ^ 48);
		c = getchar();
	}
	return flag ? res : -res;
}
const int Max_n = 55;
char c[Max_n][Max_n];
int n , m , tmp , ans = 0x3f3f3f3f, dx[4] = {0 , 0 , 1 , -1} , dy[4] = {1 , -1 , 0 , 0} , dis[Max_n][Max_n];
int con[Max_n][Max_n][Max_n][Max_n];
struct node{
	int x , y;
	node(int a , int b)
	{
		x = a , y = b;
	}
	node()
	{
	}
};
vector<node> v[Max_n][Max_n];
bool vis[Max_n][Max_n];
int main()
{
	n = read() , m = read();
	for(int i = 0 ; i < n ; ++ i)
		scanf("%s" , c[i]);
	for(int i = 0 ; i < n ; ++ i)
		for(int j = 0 ; j < m ; ++ j)
			for(int k = 0 ; k < 4; ++ k)
			{
				int nexi = i + dx[k] , nexj = j + dy[k];
				if(nexi < 0 || nexi >= n || nexj < 0 || nexj >= m)	continue;
				v[i][j].push_back((node){nexi , nexj});
			}
	for(int i = 0 ; i < n ; ++ i)
		for(int j = 0 ; j < m ; ++ j)
		{
			memset(dis , 0x3f3f3f3f , sizeof(dis));
			memset(vis , false , sizeof(vis));
			tmp = 0;
			dis[i][j] = 1;
			deque<node> q;
			q.push_front(node(i , j));
			while(!q.empty())
			{
				node now = q.front();
				q.pop_front();
				if(vis[now.x][now.y])	continue;
				vis[now.x][now.y] = true;
				if(c[now.x][now.y] == 'B')	tmp = max(tmp , dis[now.x][now.y]);
				int sz = v[now.x][now.y].size();
				for(int i = 0 ; i < sz ; ++ i)
				{
					node nex = v[now.x][now.y][i];
					if(vis[nex.x][nex.y])	continue;
					dis[nex.x][nex.y] = min(dis[nex.x][nex.y] , dis[now.x][now.y] + (c[now.x][now.y] != c[nex.x][nex.y]));
					c[now.x][now.y] != c[nex.x][nex.y] ? q.push_back(nex) : q.push_front(nex);
				}
			}
			ans = min(ans , tmp);
		}
	printf("%d" , ans);
	return 0;
}
```

---

### 题解 6：题解：CF37E Trial for Chief

- 作者：vector_returning（UID 507348）
- 发布时间：2026-08-21 14:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qndsep0u

对于每个同色连通块，考虑将其视为一个点，构成一个新图。  

新图中的某两个点之间有边，当且仅当它们在原字符矩阵上也是相邻的。   

注意到新图中，所有的边都必然连接一个黑色点和一个白色点。  

故，新图是一个二分图。  

令 $dis_{i,j}$ 表示 $i,j$ 之间的距离。  

考虑钦定一个点 $S$ 作为中心点，然后令 $D_i$ 表示 $dis_{S,i}$，即 $i$ 与 $S$ 的距离。  

考虑将所有点按照 $D$ 值升序排列，结果记为 $p_1,p_2,\cdots,p_n$。  

那么依次枚举 $i=n,n-1,\cdots,1$，执行：   
- 对于所有 $D$ 值小于等于 $D_{p_i}$ 的点，颜色设置为为 $p_i$ 的颜色。

由于是二分图的缘故，到 $S$ 距离一致的点，其颜色必然一样。  

这样就是一组合法解，答案是距离 $S$ 最远的黑色点到达 $S$ 的距离加 $1$。  

枚举 $S$，最小化这个最远距离即可。  

这样得到了一个答案的上界（记为 $X+1$），现在证明这个就是下界。  

考虑到，单次染色只能染色同一种颜色，且由于 $S$ 到最远的黑色点的距离为 $X$，也就是有 $X+1$ 层，而一次操作不能跨层，就算跨层，跨了奇数个层，那么必然还需要在偶数层上补一次操作，故至少需要染色 $X+1$ 次。  

```cpp
#include <bits/stdc++.h>
#include <cassert>
using namespace std;
#define FOR(i,a,b) for(auto i=(a);i<=(b);i++)
#define REP(i,a,b) for(auto i=(a);i>=(b);i--)
#define FORK(i,a,b,k) for(auto i=(a);i<=(b);i+=(k))
#define REPK(i,a,b,k) for(auto i=(a);i>=(b);i-=(k))
#define pb push_back
#define mkpr make_pair
typedef long long ll;
typedef pair<int,int> pii;
typedef pair<ll,ll> pll;
typedef vector<int> vi;
template<class T>
void ckmx(T& a,T b){
    a=max(a,b);
}
template<class T>
void ckmn(T& a,T b){
    a=min(a,b);
}
template<class T>
T gcd(T a,T b){
    return !b?a:gcd(b,a%b);
}
template<class T>
T lcm(T a,T b){
    return a/gcd(a,b)*b;
}
#define gc getchar()
#define eb emplace_back
#define pc putchar
#define ep empty()
#define fi first
#define se second
#define pln pc('\n');
#define islower(ch) (ch>='a'&&ch<='z')
#define isupper(ch) (ch>='A'&&ch<='Z')
#define isalpha(ch) (islower(ch)||isupper(ch))
template<class T>
void wrint(T x){
    if(x<0){
        x=-x;
        pc('-');
    }
    if(x>=10){
        wrint(x/10);
    }
    pc(x%10^48);
}
template<class T>
void wrintln(T x){
    wrint(x);
    pln
}
template<class T>
void read(T& x){
    x=0;
    int f=1;
    char ch=gc;
    while(!isdigit(ch)){
        if(ch=='-')f=-1;
        ch=gc;
    }
    while(isdigit(ch)){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=gc;
    }
    x*=f;
}
void ioopti(){
    ios::sync_with_stdio(0);
    cin.tie(0);
}
const int maxn=55;
int n,m;
char s[maxn][maxn];
int id(int i,int j){
    return (i-1)*m+j;
}
struct UF{
    int fa[maxn*maxn];
    int get(int x){
        return x==fa[x]?x:fa[x]=get(fa[x]);
    }
    void init(){
        FOR(i,1,n*m)fa[i]=i;
    }
    void ms(int a,int b){
        a=get(a),b=get(b);
        if(a!=b)fa[a]=b;
    }
}uf;
vector<int> g[maxn*maxn];
const int dx[4]={0,0,1,-1},dy[4]={1,-1,0,0};
bool chk(int i,int j){
    return i>=1&&j>=1&&i<=n&&j<=m;
}
void solve(int id_of_test){
	scanf("%d%d",&n,&m);
    FOR(i,1,n){
        scanf("%s",s[i]+1);
    }
    {
        bool ans0=1;
        FOR(i,1,n){
            FOR(j,1,m){
                ans0&=(s[i][j]=='W');
            }
        }
        if(ans0){
            puts("0");
            return;
        }
    }
    uf.init();
    FOR(i,1,n){
        FOR(j,1,m){
            FOR(dir,0,3){
                int fi=i+dx[dir],fj=j+dy[dir];
                if(!chk(fi,fj))continue;
                if(s[i][j]==s[fi][fj]){
                    uf.ms(id(i,j),id(fi,fj));
                }
            }
        }
    }
    FOR(i,1,n){
        FOR(j,1,m){
            FOR(dir,0,3){
                int fi=i+dx[dir],fj=j+dy[dir];
                if(!chk(fi,fj))continue;
                if(s[i][j]!=s[fi][fj]){
                    int a=uf.get(id(i,j)),b=uf.get(id(fi,fj));
                    g[a].eb(b);
                    g[b].eb(a);
                }
            }
        }
    }
    int ans=1e9;
    FOR(st,1,n*m){
        if(uf.get(st)!=st)continue;
        vi dis(n*m+5,1e9);
        dis[st]=0;
        queue<int> q;
        q.push(st);
        dis[st]=0;
        while(!q.empty()){
            int u=q.front();
            q.pop();
            for(int v:g[u]){
                if(dis[v]>dis[u]+1){
                    dis[v]=dis[u]+1;
                    q.push(v);
                }
            }
        }
        int res=0;
        FOR(i,1,n){
            FOR(j,1,m){
                if(s[i][j]=='B'){
                    ckmx(res,dis[uf.get(id(i,j))]);
                }
            }
        }
        ckmn(ans,res);
    }
    printf("%d\n",ans+1);
}
int main()
{
	int T;
	T=1;
	FOR(_,1,T){
		solve(_);
	}
	return 0;
}
/*
1. 对题意的理解能否和样例对的上？  
2. 每一步操作，能否和自己的想法对应上？  
3. 每一步操作的正确性是否有保证？  
4. 是否考虑到了所有的 case？特别是极限数据。
5. 变量的数据类型是否与其值域匹配？
6. 时间复杂度有保证吗？
7. 空间多少 MB？  
*/
```

---

### 题解 7：题解：CF37E Trial for Chief

- 作者：Wei_Han（UID 658884）
- 发布时间：2025-07-11 22:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0gdc51vo

这真是 *2600 吗。

考虑将最初所有四联通颜色块缩起来，然后向周围不同连通块连边，那答案就是选一个起点然后 bfs，所得最大层数的最小值。

一开始以为只是个暴力，然后 $n\le 50$ 就过了，具体实现可以不缩点，向旁边相同颜色点连权为 $0$ 的边跑 01bfs 也可以，注意最后必须走到全白色，新加一个白点特判即可，复杂度 $O(n^2m^2)$。

```cpp
const ll N=1e6+5,M=2e4+5;
ll n,m,dis[N],id[55][55],cnt,vis[N],b[N];char a[55][55];
vector<pii> g[N];
inline bool ck(ll x,ll y){return x>=1&&x<=n&&y>=1&&y<=m;}
inline void bfs(ll x)
{
    deque<ll> q;q.push_back(x),dis[x]=0;
    while(q.size())
    {
        ll x=q.front();q.pop_front();if(vis[x]) continue;vis[x]=1;
        for(auto [y,w]:g[x]) if(dis[y]>dis[x]+w) 
            dis[y]=dis[x]+w,(w?q.push_back(y):q.push_front(y));
    }
}
signed main(){
    read(n,m);fo(1,i,n) fo(1,j,m) cin>>a[i][j],id[i][j]=++cnt,b[cnt]=(a[i][j]=='B');++cnt;
    fo(1,i,n) fo(1,j,m)
    {
        if(ck(i-1,j)) g[id[i][j]].pb(mk(id[i-1][j],a[i-1][j]!=a[i][j]));
        if(ck(i+1,j)) g[id[i][j]].pb(mk(id[i+1][j],a[i+1][j]!=a[i][j]));
        if(ck(i,j-1)) g[id[i][j]].pb(mk(id[i][j-1],a[i][j-1]!=a[i][j]));
        if(ck(i,j+1)) g[id[i][j]].pb(mk(id[i][j+1],a[i][j+1]!=a[i][j]));
        g[cnt].pb(mk(id[i][j],a[i][j]=='B'));
    }
    ll ans=inf;
    fo(1,i,cnt-1)
    {
        fo(1,i,cnt) dis[i]=inf,vis[i]=0;
        bfs(i);ll opt=0;for(auto [y,w]:g[cnt]) opt=max(opt,dis[y]+w);
        ans=min(ans,opt);
    }
    wr(ans),pr;
    return 0;
}
```

---

### 题解 8：题解：CF37E Trial for Chief

- 作者：JimmyLee（UID 667121）
- 发布时间：2024-05-04 08:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/raibwed9

# 题目分析

## 题意

给一张全白的图，每次可以将一个四联通块染黑或染白，求转化到目标最少染色次数。

## 分析

考虑倒着想，由目标染回原图。

易得倒着染回去和正着染的最少**染色次数相同**。

所以我们考虑从最后的图入手。

---

考虑从某一个点 $(i,j)$ 开始染色。

尝试进行建图。

在同样的颜色间转移的代价是 $0$。

如果颜色不同，就需要至少进行一次染色，所以代价是 $1$。

建图跑最短路即可。

每次跑完后用距离最大的**黑**点更新答案。（因为原图是白色，所以只统计黑点）

并且默认一开始需染一次色，所以 $dis_s=1$。

---

发现边权只有 $0$ 和 $1$。

可以考虑使用 [0-1 BFS](https://oi-wiki.org/graph/bfs/#%E5%8F%8C%E7%AB%AF%E9%98%9F%E5%88%97-bfs) 求最短路。（其实用 0-1BFS 求的话可以不用建图）

时间复杂度 $O((nm)^2)$。

# Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define maxn 52

string tmp;

int mp[maxn][maxn];

#define pos(i, j) (m*((i)-1)+j)
#define chk(i, j) ((i)&&(j)&&(i<=n)&&(j<=m))

vector<pair<int, int> > e[maxn*maxn];

deque<int> dq;
int dis[maxn*maxn];
int bfs(int x, int n, int m)
{
    memset(dis, 0x3f, sizeof dis);
    dis[x]=1;
    dq.emplace_back(x);
    while(!dq.empty())
    {
        auto u=dq.front();
        dq.pop_front();
        for(auto [v, w]:e[u])
            if(dis[v]>dis[u]+w)
            {
                dis[v]=dis[u]+w;
                if(w) dq.emplace_back(v);
                else dq.emplace_front(v);
            }
    }
    int ans=0;
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)
            if(mp[i][j]) ans=max(ans, dis[pos(i, j)]);
    return ans;
    
}

int main()
{
    int n, m;
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    {
        cin>>tmp;
        for(int j=1;j<=m;j++)
            mp[i][j]=(tmp[j-1]=='B');
    }
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)
        {
            if(chk(i-1, j)) e[pos(i, j)].emplace_back(pos(i-1, j), mp[i][j]!=mp[i-1][j]);
            if(chk(i+1, j)) e[pos(i, j)].emplace_back(pos(i+1, j), mp[i][j]!=mp[i+1][j]);
            if(chk(i, j-1)) e[pos(i, j)].emplace_back(pos(i, j-1), mp[i][j]!=mp[i][j-1]);
            if(chk(i, j+1)) e[pos(i, j)].emplace_back(pos(i, j+1), mp[i][j]!=mp[i][j+1]);
        }
    int ans=numeric_limits<int>::max();
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)
            ans=min(ans, bfs(pos(i, j), n, m));
    cout<<ans;
}
```

---

