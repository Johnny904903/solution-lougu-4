# AT_abc482_f [ABC482F] Mod M Divisor

- 难度：省选/NOI−（difficulty=6）
- 标签：图论, 数论, 广度优先搜索 BFS, 图论建模, 最短路
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc482_f

## 题目描述

给定正整数 $ N $ 和 $ M $。对于每个 $ k = 0, 1, \dots, M-1 $，解决以下问题。

- 判断是否存在满足下列条件的正整数 $ t $。如果存在，求最小的 $ t $。
  - $ N^t $ 存在一个正因数 $ x $，使得 $ x \equiv k \pmod{M} $。

## 输入格式

从标准输入读入数据，格式如下：

> $ N $   $ M $

## 输出格式

输出 $ M $ 行。第 $ i $ 行对应 $ k=i-1 $：如果存在满足题目描述中条件的正整数 $ t $，则输出最小的 $ t $；否则输出 $ -1 $。

## 样例

### 样例输入 #1

```text
6 7
```

### 样例输出 #1

```text
-1
1
1
1
2
2
1
```

### 样例输入 #2

```text
4 8
```

### 样例输出 #2

```text
2
1
1
-1
1
-1
-1
-1
```

### 样例输入 #3

```text
1 5
```

### 样例输出 #3

```text
-1
1
-1
-1
-1
```

## 提示

### 样例 1 说明

例如，当 $ k=3 $ 时，$ x=3 $ 是 $ N^1=6 $ 的一个因数，且满足 $ x\equiv k \pmod{M} $，因此满足条件的最小正整数 $ t $ 为 $ t=1 $。

### 数据范围

- $ 1 \leq N \leq 10^{14} $。
- $ 1 \leq M \leq 4 \times 10^5 $。
- $ N $ 和 $ M $ 均为整数。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ABC482F - Mod M Divisor

- 作者：xiaoPanda（UID 207412）
- 发布时间：2026-11-04 11:05
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/vzr746vn

## Problem
给出 $N,M$，对于每个 $k=0,1,...,M-1$，求最小的 $t$ 使得存在 $N^t$ 的约数 $x$ 满足 $x\equiv k\ (\text{mod}\ M)$，若不存在 $t$ 满足条件输出 $-1$。

$1\le N\le  10^{14},1\le M\le 4\times 10^5$
## Solution
$N^t$ 的任意约数 $x$ 可写成

$$x=\prod_{i=1}^{t}x_i$$

其中 $x_i$ 为 $N$ 的约数。

于是原问题变成：**每次可以乘一个 $N$ 的约数，最少乘几次，才能使当前数模 $M$ 等于 $k$ ？**

记 

$$N=\prod_{i=0}^{d-1} p_i^{a_i}$$

每次乘以一个 $N$ 的约数可以看成

选择 $e_0$，乘以 $p_0^{e_0}$；选择 $e_1$，乘以 $p_1^{e_1}$；......；选择 $e_{d-1}$，乘以 $p_d^{e_{d-1}}$，其中 $0\le e_i\le a_i$。

设状态 $(i,r)$ 表示：

+ 当前余数为 $r$；
+ 下一个准备处理质因子 $p_i$。

从状态 $(i,r)$ 出发，枚举 $e\in[0,a_i]$，转移到

$$
\left((i+1)\bmod d,\ r\cdot p_i^e\bmod M\right).
$$

+ 当 $i=0$ 时，表示开始乘一个新的 $N$ 的约数，代价为 $1$；
+ 当 $i\ne 0$ 时，表示继续完成当前这个约数，代价为 $0$。

因此边权只有 $0$ 和 $1$，可以使用 0-1 BFS。
起点为：
$$
(0,\ 1\bmod M),
$$
初始距离为 $0$。

对于答案 $k$，在所有状态 $(i,k)$ 中取最小距离。
由于题目要求 $t$ 是正整数，而距离 $0$ 表示没有乘任何约数，所以需要和 $1$ 取最大值：
$$
ans_k=\min_{0\le i<d}\max(1,\ dist[i][k]).
$$
如果所有距离都是无穷大，则输出 $-1$。

正确性证明：
+ 0-1 BFS 中的一条路径，对应若干个 $N$ 的约数的乘积。
+ 走完一个完整的循环，表示乘完一个约数；
+ 停在中间阶段，等价于把剩余质因子的指数都取 $0$，仍然是一个合法约数；

因此路径长度就是所乘约数的个数。
于是最短路距离就是题目要求的最小 $t$。

时间复杂度为 

$$O(\sqrt N+M\sum a_i)$$

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
using db=double;
using ll=long long;
using vi=vector<int>;
using pii=pair<int,int>;
using ull=unsigned long long;
using i128=__int128;
using pll=pair<ll,ll>;         
#define ft first
#define sd second
#define gc getchar
#define pb push_back
#define pf push_front
#define emp emplace_back
#define mp make_pair
#define sz(a) (int)a.size()
#define FOR(i,a,b) for(int i=a;i<=b;i++)
#define ROF(i,a,b) for(int i=a;i>=b;i--)
#define lowbit(x) ((x)&(-x))
const int N=1e6+7;
const ll mod=998244353;
const ll INF=(1ll<<60);
const int inf=1e9;
const int K=207;
vector<pii>fac;
deque<int>q;
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    int n,m,x;
    cin>>n>>m;x=n;
    if(n==1)
    {
        FOR(i,0,m-1)cout<<(i==(1%m)?1:-1)<<endl;
        return 0;
    }
    for(int p=2;p*p<=x;p++)
    {
        if(x%p==0)
        {
            int e=0;
            while(x%p==0)x/=p,e++;
            fac.pb({p%m,e});
        }
    }
    if(x>1)fac.pb({x%m,1});
    int d=fac.size();
    vector<int>dist(d*m,INF);
    q.pb(1%m),dist[1%m]=0;
    while(!q.empty())
    {
        int id=q.front();
        q.pop_front();
        int i=id/m,r=id%m;
        int ni=(i+1==d?0:i+1);
        FOR(e,0,fac[i].sd)
        {
            int nid=ni*m+r;
            int nd=dist[id]+(i==0);
            if(nd<dist[nid])
            {
                dist[nid]=nd;
                if(i==0)q.pb(nid);
                else q.pf(nid);
            }
            r=r*fac[i].ft%m;
        }
    }
    FOR(k,0,m-1)
    {
        int ans=INF;
        FOR(i,0,d-1)
        {
            if(dist[i*m+k]!=INF)
                ans=min(ans,max(1ll,dist[i*m+k]));
        }
        cout<<(ans==INF?-1:ans)<<endl;
    }
    return 0;
}
```

---

### 题解 2：题解：AT_abc482_f [ABC482F] Mod M Divisor

- 作者：bilibili_bozi（UID 1045470）
- 发布时间：2026-11-25 20:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ggtxcls3

# 题解：AT_abc482_f [ABC482F] Mod M Divisor
## 思路
其实比较简单但是平常不容易想到。

关键在于发现直接分解质因数再乘上 $m$ 是不会超时的。（好吧不是特别难想到）

#### 为什么？？
其实质因数的数量肯定小于 $\log x$ 这个是显然的。

### 引入动态规划

然后我们继续思考直接想到构造一个 dp 问题，我们可以直接想成在一个环上面跑做转移。也就是说吧所有因数首尾相接然后成为一个环，然后我们对于上面的每一个因数考虑选或者不选，然后选的乘起来变为题目里面 $n^t$ 的一个因数。

然后你会发现我们的 $t$ 实际上就是每转一圈，我们的代价就会加 $1$。

接着我们具体构出 dp 状态与转移。
### 状态与转移
设立 $i,j$ 表示到环的第 $i$ 个因数，前面算下来乘对 $m$ 取模之后为 $j$ 最少几圈。

怎么转移成为了当前最后的问题。你会发现可能会转很多圈才能达到某个状态的最优值。所以我们想到这个可以用最短路。

直接使用双端队列优化 bfs 你会发现我们可以直接从当前位置往环上的下一个位置走。然后就可以自然得到第二个状态会到哪里。也就是说存在两种情况。
- 选择当前的因数，然后转移到 $j \times x$ 然后取模之后得到的新的第二状态，第一状态直接加一，也就是到环的下一个位置。
- 直接第二状态不变，然后到环的下一个位置。

你会发现代价在环的最后一个位置重新到第一个位置时会有 $1$。我们直接在开头放置一个 $1$ 因数作为一个停留点。直接在这里往后走的时候加上代价。

然后就是套路的发现代价为 $0,1$ 所以我们双端队列一下。
:::info[不会双端队列优化]
我们把代价为 $1$ 的正常放到队列末尾。

对于代价为 $0$ 的直接放到队头下一次就直接遍历。

这样可以保证第一次走到一定最优秀。
:::
还有一点就是我们需要压缩一下环，也就是说我们对于某一种质因数在环上直接记录是哪个因数以及有多少个。转移直接枚举选多少个。这样可以保证时间空间的合理性。

然后你就会发现优化过后的每个状态只走一遍。然后就完全可以通过了。

## 代码
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll INF=1e17;//极大值习惯不到极限
ll n,//输入
po[60][60];//某个因数为底数的幂运算
ll m,//输入的
dp[20000000/400005][400005],//dp我懒得详细计算了，直接最大除下来
ans[400005];//答案记录
struct S{
	ll a,b;//记录这个因数是a出现了b次
};
vector<S> g;
void init(){
	ll x=n;
	g.push_back({1,1});//除了思路板块讲的其实还完全用不着，主要是对于没有因数的时候也就是刚好为1有很多地方特判太麻烦了
	for(ll i=2;i*i<=x;i++){//分解一手
		if(x%i==0){
			g.push_back({i,0});
			while(x%i==0){
				g[g.size()-1].b++;
				x/=i;
			}
		}
	}
	if(x!=1){
		g.push_back({x,1});
	}
	for(ll i=0;i<g.size();i++){
		po[i][0]=1;
		for(ll j=1;j<=g[i].b;j++){
			po[i][j]=po[i][j-1]*g[i].a%m;//预处理次数
		}
	}
}
deque<S> q;
int main(){
	cin>>n>>m;
	for(int i=0;i<m;i++)ans[i]=INF;
	init();
	for(int i=0;i<g.size();i++){
		for(int j=0;j<m;j++){
			dp[i][j]=INF;//极大值
		}
	}
	q.push_back({0,1});//从环的第一个位置进入然后目前乘积为1，n^0（实际上这个是不和法的，题目里说到正整数t，但是后面必须用到，到时候直接特判）
	dp[0][1]=0;
	while(!q.empty()){
		ll a=q.front().a,b=q.front().b;//对首
		q.pop_front();
		for(ll i=0,da,db;i<=g[a].b;i++){//da db记录转移到哪个状态，枚举当前环上具体要几次这个因数
			da=(a+1)%g.size();//环的下一个地方
			db=b*po[a][i]%m;//我选了多少次
			if(dp[da][db]>dp[a][b]+(a==0)){//更为优秀，实际上这个时候dp[da][db]必定为INF，因为01bfs是可以保证的，随便想一下就看得懂
				dp[da][db]=dp[a][b]+(a==0);//跟新贡献
				if(a==0)q.push_back({da,db});//是否有贡献
				else q.push_front({da,db});
			}
		}
	}
	for(int i=0;i<g.size();i++){
		for(int j=0;j<m;j++){
			ans[j]=min(max(dp[i][j],1ll),ans[j]);//刚好余数为j的，这里与1取max可以发现这才是合法的。n^0的因数肯定是n^1的因数何况是1万能因数
		}
	}
	for(int i=0;i<m;i++){
		if(ans[i]==INF)ans[i]=-1;//无答案
		cout<<ans[i]<<"\n";
	}
	return 0;
}
/*
由于我们每个状态只会遍历一次所以我们的时间复杂度大概看成mlogn
其实因数数量肯定小于logn但是这么算是可以过的
*/
```

---

### 题解 3：题解：AT_abc482_f [ABC482F] Mod M Divisor

- 作者：Kael_thas（UID 1042557）
- 发布时间：2026-12-12 16:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zj05ewwb

首先转化题意，我们发现 $N^t$ 的一个约数可以转化为 $t$ 个 $N$ 的约数的积，所以问题就转化为选择个数最少的 $N$ 的约数相乘使得乘积 $x$ 满足 $x \equiv k \pmod{M}$。

显然有一种将余数作为点，约数作为边的建图的做法，复杂度为 $O(M\times \operatorname{d}(N))$，其中 $\operatorname{d}(i)$ 表示 $i$ 的约数个数。

显然不够优秀，于是考虑转化这个方法。我们发现每次选择一个 $N$ 的约数可以转化为每次钦定 $N$ 中每个质因数的次数。然后设计状态 $dis_{i,k}$，$k$ 表示当前选出的所有数乘积模 $M$ 的值和，$i$ 表示下一个要钦定指数的质因数。所以问题转化为进行 $t$ 轮选择，累计计算 $dis$ 的值，我们可以把当前的质因数与下一个质因数相连接，然后建立一个原点 $0$，每次到达原点时相当于已经选择了一个约数。对于边权，从 $0$ 出发的为 $1$，其余为 $0$，表示记录次数，容易发现建图之后图为一个环。

考虑做法，可以用 dij，但是有更好的做法，因为考虑到边权只有 $0/1$，所以可以用双端队列 bfs，优化掉一个 $\log$。

筛质因数的复杂度为 $O(\sqrt N)$，搜索的复杂度为 $O(M\log N)$，总时间复杂度为 $O(\sqrt N+M\log N)$。

code：
```
#include<bits/stdc++.h>
#define ll long long
#define pii pair<int,int>
const int N=4e5+10,inf=0x3f3f3f3f;
using namespace std;
ll n;
int m;
int dis[22][N];
vector<pii> e;
deque<pii> dq; 
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	ll num=n;
	if(n==1){
		for(int k=0;k<m;k++)cout<<(k==1%m?1:-1)<<'\n';
		return 0;
	}
	for(int i=2;1ll*i*i<=num;i++){
		if(num%i)continue;
		int cnt=0;
		while(num%i==0)num/=i,cnt++;
		e.push_back({i%m,cnt});
	}
	if(num>1)e.push_back({(int)(num%m),1});
	int d=e.size();
	memset(dis,0x3f,sizeof dis);
	dis[0][1%m]=0;
	dq.push_back({0,1%m});
	while(!dq.empty()){
		int u=dq.front().first,cnt=dq.front().second;dq.pop_front();
		int v=(u+1==d?0:u+1),dist=dis[u][cnt]+(u==0);
		for(int j=0;j<=e[u].second;j++){
			if(dist<dis[v][cnt]){
				dis[v][cnt]=dist;
				if(u==0)dq.push_back({v,cnt});
				else dq.push_front({v,cnt});
			}
			cnt=(ll)cnt*e[u].first%m;
		}
	}
	for(int i=0;i<m;i++){
		int ans=inf;
		for(int j=0;j<d;j++){
			if(dis[j][i]!=inf)ans=min(ans,max(1,dis[j][i]));	
		}
		cout<<(ans==inf?-1:ans)<<endl;
	}
	return 0;
}
```

---

### 题解 4：AT_abc482_f

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-12-20 10:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sdfvci5v

确实好题。

首先，容易想到唯一分解定理：

$$
N=\prod p_i^{e_i}
$$

问题就被转化成了，对于每一个 $p_i$，求一个 $0\le a_i\le te_i$，使得：

$$
\prod p_i^{a_i}\equiv k\pmod m
$$

图论建模一下，相当于连出来了若干条边权为 $\left\lceil\frac{a_i}{e_i}\right\rceil$ 的边。考虑优化这个东西，一个很智慧的方式就是，我们连出 $k\to k\times p_i\times j\bmod m(0\le j\le e_i)$ 的边，接着设状态 $(i,k)$ 为前 $i$ 个质因数，表示出余数 $k$ 的最小值。我们发现在这个图上的答案一定为 $1$，相当于是逛了一圈。

那么：绕几圈就意味着答案是多少，假设质因数个数为 $c$，把状态 $(c,k)\to(0,k\times p_i\times j\bmod m)$ 上，边权为 $1$，其它边的边边权为 $0$，跑 01 Bfs 即可。

:::success[AC code]
```cpp
const int N = 4e5 + 8;
ll n;
int m;
int dis[18][N];
vector<PII> pri;
deque<PII> dq;
int main()
{
	read(n); read(m);
	rep(i, 2, n / i) if(n % i == 0) {
		int c = 0;
		while(n % i == 0) n /= i, c++;
		pri.pb(mkp(i % m, c));
	}
	if(n) pri.pb(mkp(n % m, 1));
	memset(dis, 0x3f, sizeof(dis));
	dis[0][1 % m] = 0;
	dq.pb(mkp(0, 1 % m));
	while(!dq.empty()) {
		int i = dq.front().fir, k = dq.front().sec;
		int ni = (i + 1) % pri.size(), nk = k;
		dq.pop_front();
		rep(j, 0, pri[i].sec) {
			if(dis[i][k] + (i == 0) < dis[ni][nk]){
				dis[ni][nk] = dis[i][k] + (i == 0);
				if(i == (int)pri.size() - 1) dq.pb(mkp(ni, nk));
				else dq.pf(mkp(ni, nk));
			}
			nk = 1ll * nk * pri[i].fir % m;
		}
	}
	rep(k, 0, m - 1) {
		int ans = INF;
		rep(i, 0, (int)pri.size() - 1)
			ans = min(ans, max(1, dis[i][k]));
		if(ans == INF) puts("-1");
		else print(ans), print('\n');
	} 
	return 0;
}
```
:::

---

### 题解 5：AT_abc482_f [ABC482F] Mod M Divisor 题解

- 作者：lucasincyber（UID 867577）
- 发布时间：2026-12-20 08:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5g019f3e

[题目传送门](https://www.luogu.com.cn/problem/AT_abc482_f)
## 思路
首先考虑将 $n$ 分解质因数。令 $n = \prod \limits_{i = 1}^d p_i^{k_i}$，那么 $n$ 的任意一个因数一定可以被表示为若干个 $p_i$ 相乘。

然后会有一个 $\mathcal{O}(\sqrt n + md(n))$ 的做法，其中 $d(n)$ 为 $n$ 的因数个数。考虑对于每一个 $p_i$，我选择乘 $q_i$ 遍（$0 \le q_i \le k_i$）。然后设状态 $(i, r)$ 代表当前在尝试钦定 $q_i$ 的大小，并且当前的余数为 $r$。考虑使用一个 bfs，依次考虑每一个质因数。我们发现，我们从 $(i, r)$ 转移到 $(i + 1, r \times p_i^{q_i} \bmod m)$。特别地，如果 $i = n$，那么下一次就会回到 $1$，这也说明我们需要多用一个 $n$，所以 $n^t$ 应该变为 $n^{t + 1}$。

那如果设 $dist_{i, r}$ 代表到达 $(i, r)$ 的最短距离，就有两种情况：如果当前 $i = n$，那么距离加一；否则距离不变。这样我们只需要对于每一个余数找到它对应的 $dist$ 即可。由于这样构成的图中有 $0, 1$ 两种边权，所以需要使用 01 bfs。而在这种情况下，每一个点只有一条出边，所以 bfs 的时间复杂度就为其状态数，也就是 $\mathcal{O}(m \sum k_i)$，而因为 $\sum k_i \le \log n$，所以总时间复杂度为 $\mathcal{O}(\sqrt n + m \log n)$。
## 代码
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 4e5 + 5, inf = 1e18;

struct point
{
	int id, rem;
};

int n, m, cur;
int pr[55], cnt[55], dist[55][N];

void factorize(int x)
{
	for (int i = 2; i <= x / i; i++)
	{
		if (x % i == 0)
		{
			pr[++cur] = i;
			while (x % i == 0) x /= i, cnt[cur]++;
		}
	}
	if (x > 1) pr[++cur] = x, cnt[cur] = 1;
}

int fastPow(int a, int b)
{
	a %= m;
	int res = 1;
	while (b > 0)
	{
		if (b & 1) res = res * a % m;
		a = a * a % m;
		b >>= 1;
	}
	return res;
}

signed main()
{
	scanf("%lld%lld", &n, &m);
	if (n == 1)
	{
		for (int i = 0; i < m; i++)
		{
			if (i == 1 % m) printf("1\n");
			else printf("-1\n");
		}
		return 0;
	}
	factorize(n);
	memset(dist, 0x3f, sizeof(dist));
	deque<point> dq;
	dq.push_front({1, 1 % m});
	dist[1][1 % m] = 0;
	while (dq.size())
	{
		point u = dq.front();
		dq.pop_front();
		int now = u.id % cur + 1;
		for (int i = 0; i <= cnt[u.id]; i++)
		{
			int nrem = u.rem * fastPow(pr[u.id], i) % m;
			if (dist[now][nrem] >= inf)
			{
				dist[now][nrem] = dist[u.id][u.rem] + (u.id == 1);
				if (u.id == 1) dq.push_back({now, nrem});
				else dq.push_front({now, nrem});
			}
		}
	}
	for (int i = 0; i < m; i++)
	{
		int res = inf;
		for (int j = 1; j <= cur; j++)
			res = min(res, max(1ll, dist[j][i]));
		if (res >= inf) printf("-1\n");
		else printf("%lld\n", res);
	}
	return 0;
}
```

---

### 题解 6：题解AT_abc482_f【[ABC482F] Mod M Divisor】

- 作者：clo201111（UID 1123752）
- 发布时间：2026-11-14 17:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4x5nzm1t

首先，对 $N$ 进行质因数分解：
$$N = p_1^{e_1} p_2^{e_2} \cdots p_s^{e_s}$$
那么 $N^t$ 的任意正约数 $x$ 都可以表示为：
$$x = p_1^{a_1} p_2^{a_2} \cdots p_s^{a_s}, \quad 0 \le a_i \le t e_i$$
因此问题转化为：寻找最小的 $t$，使得存在非负整数指数向量 $(a_1, \dots, a_s)$ 满足 $a_i \le t e_i$，且
$$\prod_{i=1}^s p_i^{a_i} \equiv k \pmod M$$

核心观察：将问题建模为图上的 BFS。定义状态为当前乘积模 $M$ 的余数 $r$。初始时 $r = 1$（对应空乘积）。每一步，我们可以选择某个质因子 $p_i$，将当前余数 $r$ 乘以 $p_i$ 得到新余数 $rp_i \bmod M$。这对应于在约数中多乘一个质因子 $p_i$。从 $1$ 出发，经过 $d$ 步 BFS 首次到达余数 $k$，意味着存在一种指数选择使得乘积除以 $M$ 和 $k$ 同余，且指数总和 $\sum a_i = d$。

由于每个质因子 $p_i$ 在 $N$ 中的指数为 $e_i$，要使得 $a_i \le t e_i$ 对所有 $i$ 成立，只需取 $t = \lceil d / e_{\max} \rceil$。当 $k = 1$ 时，$d = 0$，但题目要求正整数 $t$，故特判输出 $1$。若 $N = 1$，则 $N^t = 1$，约数只有 $1$，仅 $k \equiv 1 \pmod M$ 有解。

BFS 从余数 $1$ 开始，每次尝试乘每个不同的质因子 $p_i$，扩展到新余数。

时间复杂度 $O(M\ln N + \sqrt{N})$。

---

### 题解 7：题解：AT_abc482_f [ABC482F] Mod M Divisor

- 作者：xuan_never（UID 1017253）
- 发布时间：2026-11-02 21:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3c7jzk0u

CSP 爆炸后情绪低靡，对着这个题也做了好久。

## 思路
题目相当于选择 $t$ 个 $N$ 的因数，使得这 $t$ 个数乘积 $x$ 满足 $x\equiv k\pmod M$，找最小的 $t$。

到这里发散出了挺多方向，我最终的方向（对我来说有些难想到）是：由一些在 $t-1$ 个因数的积中取得的 $k$ 再乘上一个因数进行转移。

不幸的是，$N$ 因数个数非常多，直接枚举是无法接受的。这里有一个比较经典的解决方法：对 $N$ 分解质因数，对每个质因数分别转移。  
具体的，设分解后 $N=\prod_{i=1}^c{p_i}^{e_i}$，由 $t-1$ 个因数的状态转移了前 $i$ 个质因数得到的状态集合为 $T_{t,i}$，那么转移就是
$$
T_{t,0}=T_{t-1,c}\\
T_{t,i}=T_{t,i-1}\cup\bigcup_{j=1}^{e_i}(T_{t,i-1}\times {p_i}^j)
$$

于是惊奇地发现这个转移是 $\mathcal O(\Omega(N))=\mathcal O(\log N)$（$N$ 的可重质因数个数）的，总复杂度是 $\mathcal O(\sqrt N+M\log N)$。

## 做法
上述方法中，我是按对于 $t$ 的一个状态集合进行同时转移的，后续的“分别转移”也是维护集合，那开 `vector` 维护就好。

说到“同时转移”，提一下上一场 ABC F，我的做法也是对一些状态集合进行同时转移的，不过在洛谷题解区似乎没有[我的做法](https://atcoder.jp/contests/abc481/submissions/80336555)，~~这是你谷的一大损失啊~~。

:::success[代码]
```cpp
#include <bits/stdc++.h>
namespace xuan_never {
using namespace std;
// #define int long long
typedef long long ll;
#define fi first
#define se second
#define b_s basic_string
const int maxm(4e5 + 5);
ll n; int m;
int f[maxm], g[maxm];
vector<b_s<int>> p;
b_s<int> li, tli, nli;
int dis[maxm];
void init() {}
void mian() {
	init();
	cin >> n >> m;
	if (m == 1) return cout << "1\n", void();
	f[1] = 1;
	for (int i = 2; 1ll * i * i <= n; ++i) if (n % i == 0) {
		ll v = 1;
		p.emplace_back(b_s<int>());
		while (n % i == 0)
			n /= i, v *= i, p.back() += v % m;
	}
	if (n > 1) p.emplace_back(b_s<int>{int(n % m)});
	memset(dis, -1, sizeof(dis[0]) * m);
	li += 1, dis[1] = 0;
	while (!li.empty()) {
		int d = dis[li[0]];
		nli.clear();
		for (const b_s<int>&q : p) {
			tli = li;
			for (int v : q) {
				for (int i : tli) {
					int j = 1ll * v * i % m;
					if (!~dis[j])
						li += j,
						nli += j,
						dis[j] = d + 1;
				}
			}
		}
		swap(nli, li);
	}
	dis[1] = 1;
	for (int i = 0; i < m; ++i)
		cout << dis[i] << '\n';
}
#undef int
} using namespace xuan_never;
int main() {
	cin.tie(nullptr)->sync_with_stdio(false), cout.tie(nullptr);
//	init();
	int T = 1;
//	cin >> T;
	while (T--) mian();
	return 0;
}
```
:::

:::warning[警示后人]
你也许需要特判 $N=1,M=1$ 的情况！
:::

---

### 题解 8：CSP-S估分发现挂了100pts于是愤慨写题解

- 作者：_32thanks（UID 1924115）
- 发布时间：2026-11-03 21:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wjr1ou6b

## 题意
给定 $n$ 和 $m$ 两个数，对于所有满足 $0 \le k \lt m$ 的整数 $k$，问最小的 $t$，使存在一个数 $x$ 满足 $x \mid n^t$，且 $x \equiv k \pmod {m}$。

## 思路
挺好的一道图论建模题。

显然，枚举所有的 $t$ 和所有的 $x$ 是十分不现实的。对于 $n$，我们将其分解质因数：
$$
n=\prod p_{i}^{a_i}
$$
则对于一个可能的合法的 $x$，其满足：
$$
x=\prod p_{i}^j(0 \le j \le a_i)
$$
然而，这里枚举 $j$ 仍然十分暴力。而且我们发现，对于一个先前求出来的余数 $y$，可以十分简便地转移到 $y \times p_i^{j} \mod m$ 中，则可以想到状态转移。我们定义状态 $(j,r)$ 表示当前做到第 $j$ 个质因数，且此时得出的余数为 $r$。则对于任意满足 $0 \le e \le a_j$ 的指数 $e$，有以下转移：
$$
(j,r) \to ((j+1)\bmod D,r \times p_j^{e} \bmod m)
$$
其中 $D$ 表示 $n$ 的不同的质因数的个数。而对于这种状态定义，用简单的 dp 难以处理，则我们想到图论建模，将所有状态当成一个点，所有合法转移当成一条有向边即可。那么边权怎么分配？可以想到，每跑完一轮 $D$，就意味着我们对 $n^t$ 的指数 $t$ 加上 $1$，所以我们将所有从 $j$ 为 $0$ 的状态点出发的边的边权设为 $1$，其余设为 $0$，表示每跑完一边 $D$ 就要将 $t$ 加 $1$。统计答案方面，对这个图跑一遍最短路，然后对于要求的 $k$，答案即为：
$$
ans_k=\min_{1 \le j \le D} dis_{(j,k)}
$$
其中 $dis_{(j,r)}$ 表示到达状态点 $(j,r)$ 的最短路。

然而想到这一步还没完。除了要特判 $n=1$ 或 $m=1$ 的情况外，这个图的点数和边数为 $O(D \cdot m)$，而 $D$ 是 $O(\log n)$ 级别的，跑 dijkstra 会 TLE 掉，即使能过也十分极限（反正我 T 了整整 2 个点）。观察到这里的边权只有 $0$ 和 $1$ 两种，则我们可以用复杂度十分优秀的 0-1 BFS，不仅时间复杂度更优还可以不用建图，好处多多。

# AC Code
```cpp
#include<bits/stdc++.h>

using namespace std;

#define int long long
#define uint unsigned long long
#define inf (LLONG_MAX>>1)

constexpr int maxlg=40;
constexpr int maxm=4e5+10;
constexpr int maxn=maxm*maxlg;

int n,m;
int D;
vector<pair<int,int>> prims;

int getid(int j,int r)
{
    return j*m+r;
}

int dis[maxn];
bool vis[maxn];

deque<pair<int,int>> q;

signed main()
{
    scanf("%lld%lld",&n,&m);

    for(int i=2;i*i<=n;++i)
    {
        if(n%i==0)
        {
            int cnt=0;
            while(n%i==0)
            {
                ++cnt;
                n/=i;
            }
            prims.emplace_back(i,cnt);
        }
    }
    if(n>1) prims.emplace_back(n,1);
    D=prims.size()-1;
    
    for(int i=0;i<(D+1)*m;++i)
    {
        dis[i]=inf;
        vis[i]=0;
    }
    q.emplace_front(0,1%m);
    int s=getid(0,1%m);
    dis[s]=0;
    while(!q.empty())
    {
        auto [j,r]=q.front();
        q.pop_front();
        int u=getid(j,r);
        if(vis[u]) continue;
        vis[u]=1;
        int cur=1;
        for(int i=0;i<=prims[j].second;++i,cur=(cur*prims[j].first)%m)
        {
            int nj=(j+1)%(D+1),nr=(r*cur)%m;
            int v=getid(nj,nr);
            int w=(j==0);
            if(w)
            {
                if(dis[v]>dis[u]+1)
                {
                    dis[v]=dis[u]+1;
                    q.emplace_back(nj,nr);
                }
            }
            else
            {
                if(dis[v]>dis[u])
                {
                    dis[v]=dis[u];
                    q.emplace_front(nj,nr);
                }
            }
        }
    }

    for(int r=0;r<m;++r)
    {
        int ans=inf;
        for(int j=0;j<=D;++j)
        {
            int idx=getid(j,r);
            ans=min(ans,dis[idx]);
        }
        if(ans==inf) ans=-1;
        if(ans==0) ans=1;
        printf("%lld\n",ans);
    }
    return 0;
}
```

---

### 题解 9：题解：AT_abc482_f [ABC482F] Mod M Divisor

- 作者：IceFireELSE（UID 1148266）
- 发布时间：2026-11-03 19:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3h63k8ws

# [ABC482F Mod M Divisor](https://atcoder.jp/contests/abc482/tasks/abc482_f)

## 题目描述

给定正整数 $N$ 和 $M$。对于每个 $k=0,1,\dots,M-1$，求解：

- 判断是否存在正整数 $t$，满足：
  - 存在 $N^t$ 的一个正因数 $x$，使得 $x \equiv k \bmod M$。

若存在，求出最小的这样的 $t$，否则输出 $-1$。

数据范围：$1 \le N \le 10^{14},1 \le M \le 4\times 10^5$。

## 题目分析

看上去，第一反应是，典型的数论题？这个题面确实很像啊。但是还不能下定论。

我们首先拆解题目：$t$ 对 $x$ 的限制体现在什么地方？我们对 $N$ 分解质因数：$N = p_1^{a_1}p_2^{a_2}\dots p_D^{a_D}$。于是 $x$ 就变成了 $N^t$ 的数个（指数有上界）质因数的乘积。$t$ 对它的指数上界产生影响。

然后看 $k$ 的性质。一般来说，我们习惯于线性处理，即按顺序分别处理 $0$ 到 $M-1$。但是，在这里，似乎 $k$ 之间并没有什么线性的关系 —— 没有什么递推的关系。

但是我们又不可能对每个 $k$ 独立处理：只看一个 $k$，就会发现从它身上无法直接推导出应该选择哪些质因数。

奇怪。我们发现这道题让我们得到的 $x$（求 $t$ 的重要一步） 和 $k$ 之间似乎没有好用的联系。它们在数论的角度上是非常不融洽的：一个是因数，生活在指数空间；一个是余数，生活在同余空间。两者之间的映射不是同态，数论工具很难直接对齐。

所以：**从数论角度，我们找不到什么工具去解决它。**

那么，我们应该怎么办呢？

在正解不会的时候，可以先想一想暴力。

我们随意选择一堆质因数乘起来。这个东西必然对应一个 $k$。我们可以暴力 `DFS` 枚举，然后求出它对应的 $k$ 和 $t$。这个做法显然无法通过本题，但至少正确性是保证的。

在实现这个暴力之前：我们应该怎么处理 $t$ 不存在的情况？或者说，**什么时候，$t$ 是不存在的**？

一般的 `DFS` 枚举方法，是从 $1(t = 0)$ 开始，在已经获得的基础上乘下一个质因数，然后更新那个新的 $k$。

所以：从 $t=0$ 这个基础条件出发，能够到达的 $k$ 是有限的。对于一个 $k$，$t$ 不存在，说明没有任何一个可达到的基础能够导向这个 $k$。

这样有一个问题：不同的路径可以到达同一个 $k$，然而新的路径可能反而更优（使用了不同的质因数）。这是判断是否截断 `DFS` 的困难之处。我们是否有一种做法，可以保证第一次到达某个 $k$ 的时候，一定是最优的？也就是说，$t$ 是最小的？或者更干脆一点……在某种意义上，是不是也是**最短的**？

> 我们随意选择一堆质因数乘起来。这个东西必然对应一个 $k$。

我们把“已经选了哪些质因子、各选了几次”从状态里拿掉，只保留当前余数。

**于是它们与质因数的关系不大了。我们获得了一个纯净的 $k$。**

**而在这个 $k$ 上乘一个确定的质因数，将会导向另一个确定的 $k$。**

**这就是 $k$ 之间的关系。它们靠乘质因数建立联系。**

这种关系，看起来像什么？

我们所说的“导向”“到达”“路径”，**都可以被化到图上**。每轮 `DFS`，我们都是沿着上一个 `k` 到下一个 `k` 的边走的。这个边的特征是质因数 $p$。而为了满足“第一次到达时，保证路程最短”的要求，我们使用 `BFS`。当然，我们不必非得建图，只需要像一般的 `BFS` 那样，把信息都存在状态里面就可以了。

那么现在我们要做的似乎是：对于每个 $k$，按照各个 $p$ 建边，我们在 `BFS` 的时候记录当前各个质因数选的个数，同时还可以顺便把 $t$ 维护了。**实际上，这种说法并不严谨，因为真正的点并不是 $k$，下文会解释这一点。**

但是这样我们占用的空间就太大了。**瓶颈在记录当前选择质因数的个数**。考虑将其优化掉。

我们现在真的需要记录当前选择质因数的个数吗？它直接关系到 $t$，怎么不必要呢？

可是每一步我们只会改变这一堆计数中的一个，我们能不能只记这一个？

如果只记这一个，我们似乎就只能选这个质因数了。其实这样本质上回到了 `DFS`—— 截断问题回归，并且不能保证最优了。

这是因为 `DFS` 的选择是盲目的。如果我们规定好选择的方向和顺序，规定好什么时候停止这个方向，就好多了。于是我们想到：能否限定、分层 $t$？

这样，我们就维护当前层数 $t$、当前质因数 $p$、当前步数 $d$ 和当前余数 $k$。每一步要么在限定范围内继续选择当前质因数，要么选择下一个质因数，要么进入下一层。

我们这里说明一个关键问题：**所谓的“第一次到达时，保证路程最短”，是不是指“第一次到达某个 $k$ 时，保证路程最短”**？并不是。我们考虑分层图，对于分层的图，同一个点（即编号相同）可能有多种不同的副本（“状态”）。而我们不能保证，第一次到达这些点的时候对应的就是这个点的最短路径。我们到达其他状态的点的时候，或许反而得到更短的路程。

换句话说：**“第一次到达时，保证路程最短”针对的是某种“状态”**。对于经典的免除边权类的分层图，它就是“免除边权 $a$ 次的点 $p$”；而对于本题，它就是 $(p,d,k)$。而 $t$ 究竟是什么？它看上去是“状态”，但是，它是我们要最小化的东西，是可以通过点与点之间跳跃的过程维护出来的量，实际上，它是**路程**。

也就是说：状态，相当于“点的带特征的副本”，是在算法处理过程中真正的“点”；而我们要的最终结果，是原来的点的所有副本的结果，在本题中取最小值。

于是我们需要把**状态**作为真正的点，例如，我们的 `vis` 数组，用来表示点的访问情况的数组，就应该是 `vis[p][d][k]` 了，而每次到达一个新的状态（出队且 `vis` 未标记），我们都更新相应的 $k$ 的答案。

但是这样仍然会产生许多状态的冗余。我们还有一种优化方法：对于同一个质因数连续跳链，为什么不能压缩成一条边呢？这样，我们就不必记录 $d$ 了，因为它已经被包含在边里面了。于是我们可以建立特征为 $p_i^{b}(b \lt a_i)$ 的边，从而使状态压缩为 $(p,k)$。

这个 $t$，既然是路程，怎么维护呢？我们给每个边设置一个边权，跨越不同 $t$ 的边，即我从 $p$ 最大的状态跳到 $p$ 最小的状态所经过的边，边权为 $1$，否则均为 $0$。注意：我们可以不选择一个质因数，也就是说，**我们需要 $p^0$ 这种边**。

这是 `01-BFS`。

但是，有人可能会问：这不没用什么特高深的算法吗？这不还是暴力吗？

> 质因数分解 $O(\sqrt N)$，$\sqrt N\le 10^7$。\
> 状态 $(p,k)$ 共 $D\cdot M$ 个，$D\le 12$，$M\le 4\times 10^5$，约 $4.8\times 10^6$。\
> 每个状态连出 $a_p+1$ 条边，总边数 $M\sum(a_p+1)$，$\sum a_p\le 46$（$2^{46}\le 10^{14}<2^{47}$），$D\le 12$，所以 $\sum(a_p+1)\le 58$，总边数 $\le 2.32\times 10^7$。\
> `0-1BFS` 时间 $O(V+E)$，约 $2.8\times 10^7$，空间 $O(DM+M)$ 约 10 MB，可过。

:::info[AI 使用说明]
本题解利用 Deepseek 润色和给出时间复杂度。已经检查过其时间复杂度的计算。
:::

---

### 题解 10：题解：AT_abc482_f [ABC482F] Mod M Divisor

- 作者：lhm_gdf7nh8（UID 1046421）
- 发布时间：2026-11-02 17:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oz4r6btq

# ABC482F 题解
---

## [题意](https://atcoder.jp/contests/abc482/tasks/abc482_f)简述

### 问题描述

给定正整数 $N$ 和 $M$。对于每个 $k \in [0, M-1]$，求满足以下条件的最小正整数 $t$：
- 存在 $N^t$ 的一个正因数 $x$，使得 $x \equiv k \pmod M$。

如果不存在这样的 $t$，输出 $-1$。

### 数据范围

$$1 \le N \le 10^{14}$$
$$1 \le M \le 4 \times 10^5$$

## 分析

考虑 $N$ 的质因数分解：
$$
N = \prod_{i=1}^{s} p_i^{e_i}
$$

那么对于 $N^t$ 的任意正因数 $x$：

$$
x = \prod_{i=1}^{s} p_i^{c_i}, \quad 0 \le c_i \le t \cdot e_i
$$
于是我们可以从 $1$（即所有因子指数为 $0$）出发，每次可以选择一个质因子 $p_i$，给它的指数增加 $1$ 至 $e_i$ 次， $t$ 步之后，就能得到 $N^t$ 的所有因数。

## 实现

我们要找的就是从余数 $1\bmod M$ 出发，到达各个余数的最少步数 $t$。

需要注意的是：在同一个步数 $t$ 内，所有质因子的指数可以**同时增加**。

那么在同一层中：对于当层生成的新的余数，它也可以继续参与当层的乘法组合，而非等到下一层 `BFS`。

---

考虑如何使当前层拓展的余数可以在当前层继续拓展。

我用的方法是维护两个 `vector`：

- `cur`：当前层（第 $t$ 步）可以继续用来扩展的余数集合。
- `nxt`：下一层（第 $t+1$ 步）新产生的余数集合。

初始化 `cur = {1 % M}`， `dis[1 % M] = 1`。

对于 `cur` 中的每个余数，遍历每个质因子 $p$ 及其指数上限 $e$：

当前余数连续至多 $e$ 次乘以 $p$，得到一系列新余数。

对于这些新的余数：

如未访问过，标记访问、距离 `dis` 置为当前层的深度，
并将其加入 `cur`（当前层继续拓展）和 `nxt`（下一层拓展）。

这样同层 `BFS` 的问题就解决了。

---
:::info[一些剪枝]
这里浅讲一下代码第 `53` 行的剪枝（$118ms \to 42ms$）：

当 `dis[t] < dep` 时，`t` 在更浅层已经到达过。
由于 `BFS` 按层递增，`t` 在更早层被处理时，它的所有 `p` 幂次已在此之前被扩展过了。
因此从当前 `cur[i]` 继续乘 `p` 得到的更高幂次，也已经被更早层的扩展发现，不会漏解。

::::
---

最后注意一下 $M=1$ 时的边界即可，这里我是用 `start = 1 % M` 处理的。

## Code

代码由本人编写，相关注释由 `Deepseek` 辅助完成。


```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=300050,mod=998244353;
ll n;
unsigned int m;
struct Node{
    ll p;   // 质因子对 m 取模后的值
    int e;  // 该质因子的指数上限
};
vector<Node> a;

vector<int> dis; // dis[i] 记录到达余数 i 所需的最小步数
vector<ll> nxt,cur; // BFS 队列：cur为当前层集合，nxt为下一层集合

int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>m;
    dis.resize(m,-1);
    int st=1%m;// 初始化，1 % m 的答案特判为 1（因为 1 是 N^0 的因数，而题目要求 t 是正整数）
    dis[st]=1;
    nxt.push_back(st);
    // 对 N 进行质因数分解
    for(ll i=2;i*i<=n;i++){
        int e=0;
        while(n%i==0){
            n/=i;
            e++;
        }
        if(e){
            a.emplace_back((Node){i%m,e}); // 存入质因子模 m 的值及最大指数
        }
    }
    if(n){ // 如果分解后 n > 1，说明剩下的是一个质数，指数为 1
        a.emplace_back((Node){n%m,1});
    }
    
    int dep=1; // 当前 BFS 的层数，即步数 t
    while(!nxt.empty()){
        cur=nxt;                 // 取出上一轮（当前层）新发现的余数
        vector<ll>().swap(nxt);  // 清空 nxt 准备接收下一层的点
        for(auto [p,e_]:a){
            int sz=cur.size();   // 固定当前质因子开始遍历时的 cur 大小
            for(int i=0;i<sz;i++){
                auto t=cur[i];
                int e=e_;
                while(e--){
                    t=t*p%m; // 连续乘当前质因子
                    if(dis[t]==-1){
                        dis[t]=dep;       // 记录最小步数
                        nxt.push_back(t); // 加入下一层
                        cur.push_back(t); // 关键：加入当前层，实现同层动态扩展。
                    }else if(dis[t]<dep){
                        /* 剪枝：如果这个余数在更早的层就被访问过了，
                        说明继续乘下去产生的状态一定不会比之前更优，直接 break */
                        break;
                    }
                }
            }
        }
        dep++; // 步数增加，进入下一层
    }
    
    // 输出结果
    for(auto ans:dis){
        cout<<ans<<'\n';
    }
    return 0;
}
```
[AC记录](https://atcoder.jp/contests/abc482/submissions/80557990)。

::::info[GenAI 使用说明]

本文使用 `Deepseek` 辅助，仅用于修改错别字、调整排版、添加注释与格式规范；算法思路、正确性说明、代码实现及最终审核均由作者完成，作者贡献大于 AI。

::::

---

