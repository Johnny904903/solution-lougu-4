# AT_abc411_g [ABC411G] Count Cycles

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 状压 DP
- 提供者：洛谷
- 时间限制：6000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc411_g

## 题目描述

给定一个 $N$ 个点、$M$ 条边的无自环的无向图，第 $i$ 条边连通点 $U_i$ 和点 $V_i$，求其中环的个数。

形式化地，找出边集 $\{ e_1,e_2,\cdots,e_k\}\subseteq\{1,2,\cdots,M\}(k\ge 2)$ 的个数，满足
- 存在一个 $(e_1,e_2,\cdots,e_k)$ 的排列 $(e'_1,e'_2,\cdots,e'_k)$ 和一个结点数列 $(v_1,v_2,\cdots,v_k)$，满足：
  - $v_1,v_2,\cdots,v_k$ 互不相同；
  - $\forall 1\le i\le k,e'_i$ 连通点 $v_i$ 和点 $v_{(i\bmod N)+1}$。

答案对 $998244353$ 取模。

## 输入格式

第一行两个整数 $N,M(2\le N\le 20,2\le M\le 2\times 10^5)$。\
接下来 $M$ 行，每行两个整数 $U_i,V_i(1\le U_i<V_i\le N)$。

## 输出格式

一行一个整数输出答案取模后的结果。

## 样例

### 样例输入 #1

```text
3 4
1 3
1 2
2 3
1 3
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
4 2
1 4
2 3
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
5 15
1 5
3 4
2 3
2 4
3 5
4 5
2 5
2 3
1 3
4 5
2 5
4 5
1 2
3 4
1 5
```

### 样例输出 #3

```text
166
```

## 提示

**样例 1 解释**

如图，总共有 $3$ 个环。边旁的数字表示边的编号，红边标记环内的边。

![](https://img.atcoder.jp/abc411/04b030a3842b2a8a0570502f1a691681.png)

从左到右对应边集 $\{1,2,3\},\{2,3,4\},\{1,4\}$。

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：dyc2022（UID 504093）
- 发布时间：2025-07-08 14:10
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/8nu1xvzm

[更好的阅读体验](https://www.cnblogs.com/dyc2022/p/18972926)
***
这是一个图上计数问题，数据范围很小，我们考虑进行状压 dp。

一个简单环原则上是不能经过重边的，因此我们要把二元环单独计数。

考虑大小 $>2$ 的环怎么数。我们会发现，对于一个环，从任何一个点开始走一圈都是合法的。因此我们需要钦定一个环的起点是环上编号最大的点，使得一个环只会在一个点上产生贡献。

然而我们会发现至此还是错的。一个环从一个点出发可以顺时针走，也可以逆时针走。但是这样以来还是很好办，因为一个环会稳定地算成 $2$ 个，最后输出时除以 $2$ 就好了。

那么我们模仿旅行商问题设计状态。令 $G_{i,j}$ 为图上 $i,j$ 之间边的数量，设 $f_{S,i}$ 表示从 $S$ 中编号最大的节点出发（不妨称其为 $st$），走到 $i$ 点的方案数量。那么最后统计答案时枚举环上的最后一个点 $i$，将 $f_{S,i} \times G_{i,st}$ 计入答案。

至于如何转移，可以枚举下一个点 $j$，则 $i \to j$ 的方案数为 $G_{i,j}$，因此有转移：

$$f_{S \cup \{j\},j} = f_{s \cup \{j\},j} + f_{S,i} \times G_{i,j}(j \not \isin S, i \isin S)$$

那么这道题就做完了，复杂度为 $O(2^n n^2)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
#define N 21
using namespace std;
const int MOD=998244353,inv2=MOD+1>>1;
int n,m,G[N][N],dp[1<<N][N],ans;
void add(int &x,int y){x+=y,x-=x>=MOD?MOD:0;}
main()
{
    scanf("%lld%lld",&n,&m);
    for(int i=1,u,v;i<=m;i++)
        scanf("%lld%lld",&u,&v),G[u][v]++,G[v][u]++;
    for(int i=1;i<=n;i++)
        for(int j=i+1;j<=n;j++)add(ans,G[i][j]*(G[i][j]-1)%MOD);
    for(int st=3;st<=n;st++)
    {
        memset(dp,0,sizeof(dp)),dp[1<<st-1][st]=1;
        for(int S=1<<st-1;S<(1<<st);S++)
            for(int i=1;i<=st;i++)if(S&(1<<i-1))
            {
                if(__builtin_popcountll(S)>2)add(ans,dp[S][i]*G[st][i]%MOD);
                for(int j=1;j<=st;j++)if(!(S&(1<<j-1)))
                    add(dp[S|(1<<j-1)][j],dp[S][i]*G[i][j]%MOD);
            }
    }
    ans=ans*inv2%MOD,printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 2：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：xuanfeng101（UID 1390034）
- 发布时间：2025-06-23 15:51
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/xnoiff0m

## 前言
[相似原题 CF11D](https://codeforces.com/problemset/problem/11/D)，~~本质上就是一题~~。

## 题解
首先观察到点数 $N \le 20$ 极少，不难想到**状态压缩**，于是我们可以用 $S$ 表示当前**将要成环的点集**，但是我们发现，仅仅抽象出一个环上的点集，我们并不知道从哪里开始，而且一个环有多种表示方式，这就给我们状态转移和合法环计算带来了麻烦，于是，我们可以考虑一种叫做**按秩转移**技巧，也就是我们考虑每个状态 $\operatorname{lowbit}(S)$ 作为起点，也就是**标号最小的点**表示，这样顺时针与逆时针会被计算两次，最后除去即可。

那么我们就可以设 $f_{s, i}$ 表示状态为 $S$ 从 $\operatorname{lowbit}(S)$ 出发，到第 $i$ 个点的方案数，考虑如何转移，对于当前状态，我们可以枚举 $i$ 的出边的端点，如果该标号点大于 $\operatorname{lowbit}(S)$ 或者该点这个状态已经存在，我们就跳过；等于 $\operatorname{lowbit}(S)$ 时，这个环就形成了**闭合**，乘上边数统计答案即可；那么再就是一个全新的点 $t$，那么就转移状态为 ：
$$
f_{s + (1 << t), t} = f_{s + (1<<t),t} + f_{s, i} \times g_{i, t}
$$
其中，$g_{i, t}$ 表示 $i$ 与 $t$ 之间的边数。

到这里，本题基本上也就做完了，不过需要注意的是这样统计会有**一条边连接两个点**的情况，所以答案减去**边数**再除以 $2$ 即可。
## 时间复杂度
$O(2 ^ NN ^ 2)$

## Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 21, P = 998244353;
int f[1 << N][21];
int st[N][N], n, m;
int ans;

int lowbit(int x)
{
    return x & -x;
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= m; i ++ )
    {
        int a, b;
        cin >> a >> b;
        a -- , b -- ;
        st[a][b] ++ , st[b][a] ++ ;
    }
    for (int i = 0; i < n; i ++ ) f[1 << i][i] = 1;
    for (int i = 0; i < 1 << n; i ++ )
        for (int j = 0; j < n; j ++ )
        {
            if (!f[i][j]) continue;
            for (int k = 0; k < n; k ++ )
            {
                if (!st[k][j] || lowbit(i) > (1 << k)) continue;
                if (lowbit(i) == (1 << k)) ans = (ans + f[i][j] * st[k][j] % P) % P;
                else if (!(i & (1 << k))) f[i | (1 << k)][k] = (f[i | (1 << k)][k] + f[i][j] * st[k][j] % P) % P;
            }
        }
    cout << (((ans - m) % P + P) * 499122177 % P) % P;
    return 0;
}
```

---

### 题解 3：AT_abc411_g

- 作者：Rain_zyl（UID 565742）
- 发布时间：2025-06-21 21:37
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/jodjru6t

对 $n\le 20$ 的无向图的环计数，环指二元环或简单环。

一个很简单的想法是状压 $dp$，$dp_{S,st,ed}$ 表示起点为 $st$，终点为 $ed$ 的链的方案数，状态 $O(2^nn^2)$，转移 $O(n)$，总复杂度 $O(2^nn^3)$，过不了。

起点终点的限制不能删，只能处理 $S$，我们把环放在编号最小的点上计数，这样复杂度是 $O(\sum\limits_{i=1}^{n}2^ii^2)=O(2^nn^2)$。


```cpp
#include<bits/stdc++.h>
#define ll long long
//#define int ll
#define L x<<1
#define R x<<1|1
#define mid ((l+r)>>1)
#define lc L,l,mid
#define rc R,mid+1,r
#define Root 1,1,m
#define OK Ll<=l&&r<=Rr
#define rep(x,y,z) for(int x=(y);x<=(z);x++)
#define per(x,y,z) for(int x=(y);x>=(z);x--)
#define repn(x) rep(x,1,n)
#define repm(x) rep(x,1,m)
#define pb push_back
#define e(x) for(int i=h[x],y=to[i];i;i=nxt[i],y=to[i])
#define E(x) for(auto y:p[x])
#define Pi pair<int,int>
#define ui unsigned ll
#define YY puts("Yes"),exit(0)
#define NN puts("No"),exit(0)
#define yy return puts("Yes"),void()
#define nn return puts("No"),void()
inline int read(){int s=0,w=1;char c=getchar();while(c<48||c>57) {if(c=='-') w=-1;c=getchar();}while(c>=48&&c<=57)s=(s<<1)+(s<<3)+c-48,c=getchar();return s*w;}
inline void pf(int x){if(x<0) putchar('-'),x=-x;if(x>9)pf(x/10);putchar(x%10+48);}
using namespace std;
const int N=1.1e6+5,M=1.3e7+5,inf=(1LL<<30)-1,mod=998244353;
const ll llf=1e18;
inline void add(int &a,int b){((a+=b)>=mod) and (a-=mod);}
inline int Add(int a,int b){return add(a,b),a;}
inline int mul(int a,int b){return 1LL*a*b%mod;}
inline void Mul(int &a,int b){a=mul(a,b);}
inline void red(int &a,int b){add(a,mod-b);}
inline int Red(int a,int b){return red(a,b),a;}
inline int qp(int a,ll b){if(!b)return 1;int c=qp(a,b>>1LL);Mul(c,c);if(b&1)Mul(c,a);return c;}
inline int INV(int x){return qp(x,mod-2);}
int n,m,c[25][25];
int dp[N][25],Val[N];
inline bool che(int s,int p){return (s>>p)&1;}
inline int val(int p){return 1<<p;}
int ct[N],iv[N];
inline void Main(){
	n=read(),m=read();
	rep(i,1,n<<1)iv[i]=INV(i);
	int S=(1<<n)-1;
	repm(i){
		int x=read(),y=read();
		c[x][y]++;
	}
	int ans=0;
	repn(i)Val[(1<<i-1)]=i;
	rep(s,1,S)ct[s]=ct[s-(s&-s)]+1;
	repn(x)rep(y,x+1,n){
		c[y][x]=c[x][y];
		int C=c[x][y];
		add(ans,mul(C,mul(C-1,INV(2))));
	}
	repn(st){
		memset(dp,0,sizeof(dp));
		int cc=n-st+1;
		S=(1<<cc)-1;
		dp[1][st]=1;
		rep(s,1,S)rep(ed,st,n)if(dp[s][ed]){
			if(ct[s]>2)add(ans,mul(dp[s][ed],mul(iv[2],c[st][ed])));
			rep(i,st+1,n)if(!che(s,i-st)){
				add(dp[s|val(i-st)][i],mul(dp[s][ed],c[ed][i]));
				
			}
		}
	}
	cout <<ans;
}
signed main(){
	int T=1;
	while(T--)Main();
	return 0;
}
```

---

### 题解 4：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：I_am_kunzi（UID 765452）
- 发布时间：2026-07-13 20:04
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/39zditin

# AT_abc411_g 题解

### 题目思路

首先我们发现 $ n \le 20$，而且每个点至多可以走一遍，于是考虑状压 DP。

首先我们发现，如果不加条件限制，我们可以从任意点开始遍历同一个环，所以我们不妨限制每一轮的起点 $ i$，表示本轮只考虑 $ i \sim n $ 的点，则每个环只会在环上最小编号为起点时被计算一次。这样既考虑了所有情况，又保证不会重复。

按照状压 DP 的思路，我们需要起点、当前走过的点集、终点限制一条路径，此时若要成环，则只需再连接起点到终点的这一条路径。这里需要特殊计算只有两个点的环，因为不能重复选择同一条边。

然而我们发现状压时会恰好把每个环算两次，因为除了两个点的环，剩下的所有环都可以从起点左侧和右侧分别 DP 一次，则我们只需要将在最后将答案除以 $ 2 $ 即可。

最后考虑时间复杂度，钦定起点为 $ n - i $ 后，剩余点还有 $ i $ 个，状压 DP 复杂度为 $ O(2 ^ i i ^ 2)$，总复杂度为 $ \displaystyle O(\sum_{i = 1} ^ n 2 ^ i i ^ 2) = O(2 ^ n n ^ 2)$。

对于时间复杂度，由于 $ \displaystyle \sum_{i = 1} ^ n 2 ^ i = 2 ^ {n + 1} - 2$，则放缩后可发现 $ \displaystyle \sum_{i = 1} ^ n 2 ^ i i ^ 2 \le \sum_{i = 1} ^ n 2 ^ i n ^ 2 = (2 ^ {n + 1} - 2) n ^ 2$，故原复杂度成立。

### 题目代码

::::success[AT_abc411_g [ABC411G] Count Cycles]
```cpp
const long long mod = 998244353;
long long dp[1 << 20][21];
long long a[25][25];
int n , m;
long long pop[1 << 20];
signed main()
{
	read(n , m);
	for(int i = 1 ; i <= m ; i++)
	{
		int x , y;
		read(x , y);
		a[x][y]++;
		a[y][x]++;
	}
	for(int i = 0 ; i < (1 << n) ; i++)
	{
		for(int j = 1 , S = i ; j <= n ; j++ , S /= 2)
		{
			pop[i] += S & 1;
		}
	}
	long long ans = 0;
	for(int st = 1 ; st <= n ; st++) // 起点
	{
		for(int i = 0 ; i < n - st ; i++)
		{
			dp[1 << i][i + st + 1] = a[st][i + st + 1];
		}
		for(int S = 0 ; S < (1 << (n - st)) ; S++) // 状压
		{
			for(int i = 0 ; i < n - st ; i++) // 枚举下一个点
			{
				if((S >> i) & 1)
				{
					continue;
				}
				for(int j = 0 ; j < n - st ; j++)
				{
					if(((S >> j) & 1) && a[i + st + 1][j + st + 1])
					{
						dp[S + (1 << i)][i + st + 1] += dp[S][j + st + 1] * a[i + st + 1][j + st + 1];
						dp[S + (1 << i)][i + st + 1] %= mod;
					}
				}
			}
		}
		for(int S = 0 ; S < (1 << (n - st)) ; S++)
		{
			if(pop[S] <= 1)
			{
				continue;
			}
			for(int i = 0 ; i < n - st ; i++)
			{
				if((S >> i) & 1)
				{
					ans += dp[S][i + st + 1] * a[st][i + st + 1];
					ans %= mod;
				}
			}
		}
		for(int S = 0 ; S < (1 << (n - st)) ; S++)
		{
			for(int i = 0 ; i < n - st ; i++)
			{
				dp[S][i + st + 1] = 0;
			}
		}
	}
	for(int i = 1 ; i <= n ; i++)
	{
		for(int j = i ; j <= n ; j++)
		{
			ans += a[i][j] * (a[i][j] - 1);
			ans %= mod;
		}
	}
	ans = (ans * ksm(2 , mod - 2 , mod)) % mod;
	printnl(ans);
	return 0;
}
```
::::

---

### 题解 5：AT_abc411_g [ABC411G] Count Cycles

- 作者：_Arlecchino__（UID 1228834）
- 发布时间：2026-01-05 17:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j4ngofej

## AT\_abc411\_g \[ABC411G] Count Cycles

哇塞真的好题。

看标签之前根本想不到状压。

### 题意

求出无向图内简单环的数量。

是有重边的，答案还要 $998244353$ 取模。

### 思路

可以把环拆开想，想成一条链。

令链的起点为最小点，再记录当时的终点，首尾相连就是环了。

所以设 $f[i][j]$ 表示走过的点集状态为 $j$，从其中的最小点出发，终点停留在 $i$ 点的链路数量。

接着考虑转移。

先分别枚举 $i$ 和 $j$，然后再枚举 $j$ 能到的下一位点 $k$，此时就有三种情况：

- 如果 $k$ 小于了 $j$ 中的最小点，也就是链路的起点改变了，一定不能操作。

- 如果 $k$ 恰好等于 $j$ 中的最小点，那么首尾相接，构成了合法的环，答案就应该加上 $f[i][j] \times con[i][k]$，其中 $con[i][k]$ 表示从 $i$ 到 $k$ 的边的数量。

- 如果 $k$ 不在 $j$ 中，那我们就可以延长链路，新链路的终点就是 $k$，点集是 $j + 2^{k - 1}$，所以 $f[k][j|(1<<(k-1))]$ 就应该加上 $f[i][j] \times con[i][k]$。

最后答案还要减掉 $m$ 再除以 $2$，因为是无向图，每一条边都会被算一次贡献，共 $m$ 条；每个环在顺时针和逆时针情况都被计算了一次，所以除以 $2$。

然后就做完啦。

记得步步取模（最后除以 $2$ 可以用乘法逆元解决）。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
int n,m,a,b,ans,con[55][55];
int f[25][1<<20];
//f[i][j]表示已经走了状态为j的点集，起点为lowbit(j)，且停留在i的方案数
int qpow(int x,int y){
    int z=1;
    if(y==0)return z;
    while(y){
        if(y&1)z=z*x%mod;
        y>>=1;
        x=x*x%mod;
    }
    return z;
}
int lowbit(int x){
    return x&(-x);
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=m;i++){
        cin>>a>>b;
        con[a][b]++;
        con[b][a]++;
    }
    for(int i=1;i<=n;i++)f[i][(1<<(i-1))]=1;
    for(int i=1;i<(1<<n);i++){
        for(int j=1;j<=n;j++){
            if(((1<<(j-1))&i)==0)continue;
            for(int k=1;k<=n;k++){
                if(k==j||!con[j][k])continue;
                if(lowbit(i)>(1<<(k-1)))continue;
                if((1<<(k-1))&i){
                    if((1<<(k-1))==lowbit(i))(ans+=f[j][i]*con[j][k]%mod)%=mod;
                }else{
                    f[k][i|(1<<(k-1))]+=f[j][i]*con[j][k]%mod;
                    f[k][i|(1<<(k-1))]%=mod;
                }
            }
        }
    }
    cout<<(ans-m)*qpow(2,mod-2)%mod;
    return 0;
}
```

---

### 题解 6：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：残阳如血（UID 726139）
- 发布时间：2025-09-16 11:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/62uzpwiz

数据范围很小，考虑状压 DP。

套路地，令 $f(u,S)$ 表示经过结点集合为 $S$，终点为 $u$ 的路径条数。但是我们可以发现一个问题，对于 $(1,2,3)$ 和 $(3,1,2)$ 的环，两者本质相同，但是会被重复计算。故我们强制钦定 $S$ 中编号最小的结点作为起点，这样子 $(3,1,2)$ 会合并到 $(1,2,3)$ 的统计中。

然后进行转移。依次枚举 $S,u,v$。如果 $v$ 比 $S$ 中编号最小的结点的编号还要小，这种情况需要排除。若 $v=\min\{S\}$，那么就说明起点与终点相同，找到了一个环。若 $v\not\in S$，那么就用 $f(u,S)$ 去更新 $f(v,S\cup\{v\})$。

为了确保时间复杂度严格为 $O(n^22^n)$，用邻接矩阵存储两点之间的边数，然后后面计算中需要考虑重边的多次贡献。

[AC Link](https://atcoder.jp/contests/abc411/submissions/69378125)。

---

### 题解 7：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：CocoonBroken（UID 1040109）
- 发布时间：2026-07-14 08:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/txsxrwmd

题意已经够简洁了不在赘述。

观察题面发现 $2 \le N \le 20$，启示我们使用状压 DP 解决。

我们要统计环的数量，需要知道选了哪些点和这些点的连接顺序，但是发现这样还是算重。我们再固定一个起点，发现这样最后只会将一个环计入两遍，可以固定所选节点中所以定义 $dp_{S,i}$ 为选了 $S$ 中的点，起点为 $S$ 中编号最大的点，最后到达 $i$ 的方案数。把大小为 $2$ 的环单独处理（应为用上面的统计方法不太适用）。用桶记录每种边的出现次数那么有转移 $dp_{S,i}\gets dp_{T,j}+num_{j,i}$，其中 $(T\bigcup \{ j \} = S,j \notin T,i\in S)$。

最后枚举所有大小大于 $2$ 的集合，每个集合答案为 $dp_{S,t}\times num_{t,s}$，单独处理大小为 $2$ 的集合，累加就是最后的答案。

总时间复杂度 $\mathcal{O}(n^2 2^n)$。

代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define IOS ios::sync_with_stdio(false);cin.tie(0);cout.tie(0)
#define endl '\n'
const int N=20;
const int M=2e5+5;
#define ll long long
const ll mod=998244353;
const ll inv2=(mod+1ll)>>1;
int n,m;
int num[N][N];
ll dp[N][1<<N];
inline int count(int x){
	int cnt=0;
	while(x)cnt+=(x&1),x>>=1;
	return cnt;
}
inline void solve(){
	cin>>n>>m;
	for(int i=1;i<=m;++i){
		int x,y;
		cin>>x>>y;
		--x;--y;
		++num[x][y];
		++num[y][x];
	}
	for(int i=0;i<n;++i)dp[i][1<<i]=1;
	for(int i=1;i<(1<<n);++i){
		int s;
		for(int j=n-1;j>=0;--j)
			if((i>>j)&1){s=j;break;}
		for(int j=0;j<s;++j){
			if(!((i>>j)&1))continue;
			for(int k=0;k<=s;++k){
				if(j==k)continue;
				if(!((i>>k)&1))continue;
				dp[j][i]+=1ll*num[k][j]*dp[k][i^(1<<j)]%mod;
				dp[j][i]%=mod; 
			}
		}
	} 
	ll res=0;
	for(int i=0;i<n;++i)
		for(int j=i+1;j<n;++j)
			res+=1ll*num[i][j]*(num[i][j]-1ll)%mod,res%=mod;
	for(int i=0;i<(1<<n);++i){
		int cnt=count(i);
		if(cnt<=2)continue;
		int s;
		for(int j=n-1;j>=0;--j)
			if((i>>j)&1){s=j;break;}
		for(int t=0;t<s;++t)
			if((i>>t)&1)
				res+=1ll*num[t][s]*dp[t][i]%mod,res%=mod;
	}
	cout<<res*inv2%mod<<endl;
	return;
}
int main(){
	IOS;
	int _=1;
	while(_--)solve();
	return 0;
} 
/*天依天依天*/
```

[记录](https://atcoder.jp/contests/abc411/submissions/77466680)。

---

### 题解 8：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：pyz51（UID 1188369）
- 发布时间：2026-07-13 19:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xteagcl1

[题目传送门](https://www.luogu.com.cn/problem/AT_abc411_g)

[Atcoder](https://atcoder.jp/contests/abc411/tasks/abc411_g)

[AC 记录](https://atcoder.jp/contests/abc411/submissions/77464588)

# 题意简述

~~原题意挺简的。~~

给定一个 $N$ 个点、$M$ 条边的无自环的无向图，第 $i$ 条边连通点 $U_i$ 和点 $V_i$，求其中环的个数。

答案对 $998244353$ 取模。

# 题解

首先可以固定一个点 $s$ 作为环上的最大值，这样可以避免大量重复。

随后以 $s$ 为起点跑一个状压 dp，令 $dp_{u,mask}$ 是当前状态为 $mask$，走到点 $u$ 上的路径个数。转移时设 $u$ 能走到 $v$，在 $v=s$ 并且当前走过的点数大于 $2$ 时统计答案，否则在 $mask$ 不含 $v$ 时，$dp_{v,mask|1<<(v-1)}=dp_{u,mask}\times g_{u,v}$，其中 $g_{u,v}$ 为从 $u$ 到 $v$ 的边数。

但是在上面没有统计长度为 $2$ 的环。我们枚举两个点 $x$、$y$，从 $g_{x,y}$ 中选两条边，一条去一条回，答案就是 $C_{g_{x,y}}^2$。

最后发现路径为 $e_1\to e_2\to e_3\to\cdots\to e_k\to e_1$ 和 $e_1\to e_k\to e_{k-1}\to\cdots\to e_2\to e_1$ 的两个环点集相同，但都被统计了，所以答案还要乘 $2$ 的逆元。

# AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5;
const int M=2e5+5;
const int inf=2147483647;
const long long lof=9223372036854775807;
#define ll long long
#define bug cout<<"...here..."<<endl;
#define mem(a,b) memset(a,b,sizeof a)
#define CLOSE ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
#define F first
#define S second
#define lowbit(x) (x&-x)
inline ll read(){
    ll x=0,f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9'){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=getchar();
    }
    return x*f;
}
int Stack[105];
inline void print(ll x){
    int cnt=0;
    if(x<0) putchar('-'),x=-x;
    while(x){
        Stack[++cnt]=x%10;
        x/=10;
    }
    while(cnt--) putchar((char)Stack[cnt+1]+'0');
    return;
}
#define int ll
const int mod=998244353;
int n,m,dp[1<<20][25];
int g[25][25],ans;
signed main(){
    CLOSE
    cin>>n>>m;
    for(register int i=1;i<=m;++i){
        int u,v;
        cin>>u>>v;
        ++g[u][v],++g[v][u];
    }
    for(register int i=1;i<n;++i){
        for(register int j=i+1;j<=n;++j){
            if(g[i][j]>1){
                ans=1ll*ans+(1ll*g[i][j]*(g[i][j]-1));//统计长度为2的环
                ans%=mod;
            }
        }
    }
    for(register int i=3;i<=n;++i){//枚举最大值
        int s=i;
        dp[(1<<s-1)][s]=1;
        for(register int mask=(1<<s-1);mask<(1<<s);++mask){
            int cnt=__builtin_popcount(mask);
            for(register int j=1;j<=s;++j){
                if(!dp[mask][j]) continue;
                for(register int k=1;k<=s;++k){
                    if(!g[j][k]) continue;
                    if(k==s){
                        if(cnt<=2) continue;
                        ans=(1ll*ans+(1ll*g[j][k]*dp[mask][j]%mod))%mod;//统计答案
                        continue;
                    }
                    if(k!=j&&!(mask&(1<<k-1))){
                        dp[mask|(1<<k-1)][k]=(1ll*dp[mask|(1<<k-1)][k]+1ll*dp[mask][j]*g[j][k]%mod)%mod;//转移
                    }
                }
                dp[mask][j]=0;//清空
            }
        }
    }
    cout<<1ll*ans*499122177%mod;//乘2的逆元
    return 0;
}
```

---

### 题解 9：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：reinforest（UID 814556）
- 发布时间：2026-01-12 21:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vvehklfp

双倍经验 CF11D。

先去重边。

枚举环的起点 $i$，考虑设 $f_{S,j}$ 表示已经走过了 $S$，现在的终点是 $j$ 的方案数，这个和旅行商问题是差不多的。

转移考虑从 $j$ 开始往后寻找位置，如果有连边 $(j,k)$ 且 $k \notin S$，那么 $f_{S,j}$ 可以转移到 $f_{S\cup\{k\},k}$。特殊判断 $k$ 为 $i$ 的情况，这个时候相当于找到了一个环，直接累加答案就行。

但是这样会算重，比较好的去重方法是将方案在编号最小的节点产生贡献，即将 $i$ 作为起点的答案计算完之后，将点 $i$ 在图中删除，并令 $i$ 变为 $i+1$。

但是这样答案还是多了，考虑一条边在以上的过程中被计算了一次，同时一个“环”在以上的过程中计算了 $2$ 次（顺时针转一次，逆时针转一次）。

因此最终的答案还要减去边的条数，再除以二。

写完代码发现时间复杂度为 $O(\sum\limits_{i=1}^n 2^i i^2)$，以下为这个复杂度是 $O(2^n n^2)$ 的证明：

$$\begin{aligned}
s &= \sum_{i=1}^n 2^ii^2

\\ 2s &= \sum_{i=1}^n 2^{i+1}i^2

\\ 2s-s &= \sum_{i=1}^n 2^{i+1} i^2 - \sum_{i=1}^n 2^{i}i^2
\\&= \sum_{i=1}^n 2^{i+1} i^2 - \sum_{i=0}^{n-1} 2^{i+1}(i+1)^2
\\&= 2^{n+1}n^2+\sum_{i=1}^{n-1} 2^{i+1} i^2-\sum_{i=1}^{n-1} 2^{i+1}(i+1)^2-2
\\&= 2^{n+1}n^2-2 + \sum_{i=1}^{n-1}2^{i+1}(i^2-(i+1)^2)
\\&= 2^{n+1}n^2-2 - \sum_{i=1}^{n-1}2^{i+1}(2i+1)
\\ &=  O(2^nn^2)
\end{aligned}$$

```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr long long modd=998244353,inv=499122177;
int n,m;
long long dp[1<<20][21],tot[21][21];
vector<int> G[21];
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=m;i++){
        int x,y;
        cin>>x>>y;
        G[x].push_back(y);
        G[y].push_back(x);
        tot[x][y]++;tot[y][x]++;
    }
    long long ans=0;
    for(int i=1;i<=n;i++){
        dp[1<<(i-1)][i]=1;
        long long res=0;
        for(int s=(1<<(i-1))*2;s<(1<<n);s+=(1<<(i-1))){
            for(int j=i;j<=n;j++){
                dp[s][j]=0;
            }
        }
        for(int s=(1<<(i-1));s<(1<<n);s+=(1<<(i-1))){
            for(int j=i;j<=n;j++){
                if(s&(1<<(j-1))){
                    for(int k=i;k<=n;k++){
                        if(k==i)res=(res+tot[j][k]*dp[s][j]%modd)%modd;
                        if(s&(1<<(k-1)))continue;
                        if(k<i)continue;
                        dp[s|(1<<(k-1))][k]=(dp[s|(1<<(k-1))][k]+tot[j][k]*dp[s][j]%modd)%modd;
                    }
                }
            }
        }
        ans=(ans+res)%modd;
    }
    cout<<(((ans-m)*inv)%modd+modd)%modd<<"\n";
    return 0;
}
```

---

### 题解 10：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：scguo（UID 931664）
- 发布时间：2025-06-22 15:57
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/o5p7xvpp

[题目](https://www.luogu.com.cn/problem/AT_abc411_g)

这题 $n \le 20$，直接无脑状压就行了。

定义 $f_{i , j}$ 为所选的环的状态为 $i$，最后一个选的是 $j$。

每次枚举一个 $s$，作为环的起点，再枚举一个 $j$，作为最后一个点，如果当前的环中只有 $s$ 和 $j$，那么，这就是一个二元环，也就是一条重边，直接特判加上。在统计答案的时候要记得判断集合中不止这两个点。

那么我们直接枚举一个新增点 $k$，进行扩散型即可。

统计答案的时候，当前的状态的贡献是 $f_{i , j} \times cnt_{i , j}$，$cnt$ 是两点之间边的数量，因为不仅需要计算普通的贡献，重边也要加进来。

初始时 $f_{2 ^ s , s}$ 为 $1$，最后的答案要除以 $2$，因为每个环会正着算一次，反着算一次。

### Code

```cpp
#include <bits/stdc++.h>

using namespace std;

const int kN = 20, kM = 998244353;
int cnt[kN][kN], f[1 << kN][kN], n, m, ans;

int main() {
  cin.tie(0)->sync_with_stdio(false);
  cin >> n >> m;
  for (int i = 0, x, y; i < m; i++) {
    cin >> x >> y, x--, y--;
    cnt[x][y]++, cnt[y][x]++; // 统计边数
  }
  for (int i = 0; i < n; i++) {
    for (int j = i + 1; j < n; j++) {
      ans = (ans + 1LL * cnt[i][j] * (cnt[i][j] - 1)) % kM; // 提前处理二元环
    }
  }
  for (int s = 0; s < n; s++) {
    fill(f[0], f[1 << s + 1], 0); // 清空
    f[1 << s][s] = 1; // 初始化
    for (int i = 1 << s; i < 1 << s + 1; i++) { // 枚举状态
      for (int j = 0; j <= s; j++) { // 最后一个点
        if (i != (1 << s | 1 << j)) { // 如果不是二元环
          ans = (ans + 1LL * f[i][j] * cnt[s][j]) % kM; // 统计答案
        }
        for (int k = 0; k <= s; k++) { // 新增转移
          if (!(i >> k & 1)) { // 没有出现过
            f[i | 1 << k][k] = (f[i | 1 << k][k] + 1LL * f[i][j] * cnt[j][k]) % kM; // 扩散型转移
          }
        }
      }
    }
  }
  for (int i = 1, w = 2; i <= kM - 2; i <<= 1) { // 最后的答案要除以2
    if (i & kM - 2) {
      ans = 1LL * ans * w % kM;
    }
    w = 1LL * w * w % kM;
  }
  cout << ans << '\n'; // 输出
  return 0;
}
```

---

### 题解 11：AT abc411 G - Count Cycles 题解

- 作者：Rosabel（UID 1367429）
- 发布时间：2025-06-22 11:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z7rwwmbx

刚开始看完题还没看数据范围的时候感觉很不可做……然后看到数据范围……

数据范围一眼状压。设计好状态 $f_{i,S,j}$ 表示初始节点为 $i$，链上节点形成的集合为 $S$，结束节点为 $j$ 的方案数。这样状态是 $\Theta(2^nn^2)$的，转移需要枚举节点，是 $\Theta(n)$ 的。总复杂度 $\Theta(2^nn^3)$。

然后发现我们似乎重算了很多东西，一个环顺时针逆时针以及在不同节点上会算多遍。解决顺时针逆时针的问题将答案除以 $2$ 即可。至于不同节点，**只要在计算最终答案时（即成环）钦定第一个节点是该集合中编号最小的就好**。还有是边会算重，将最后答案 $-m$ 可以避免。

于是我们得到一个 $\Theta(2^nn^3)$ 的做法：

```cpp
REP(S,0,(1<<n)-1)REP(j,0,n-1)REP(k,0,n-1){
    if(!(S&(1<<j)))continue;
	if(S&(1<<k))continue;
	int T=S^(1<<k);
	add(f[T][k],1ll*f[S][j]*E[j][k]%mod);
}
```

但是这是过不去的，会 T。那么观察还有什么优化的点。注意到上述【钦定第一个节点是该集合中编号最小】操作只在计算成环答案时体现。不妨将其同样放在计算 $f$ 上，由于这是一个计数限制，在计算 $f$ 时体现在约束 $S$ 上，不难发现此时枚举 $iS$ 的复杂度由 $\Theta(2^nn)$ 降到了 $\Theta(2^n)$，消去了一个 $n$，所以此时总复杂度变为 $\Theta(2^nn^2)$。

```cpp
REP(S,0,(1<<n)-1){
	if(lowbit(S)!=(1<<i))continue;// 新增代码，使复杂度降低一个 n
	REP(j,0,n-1)REP(k,0,n-1){
        if(!(S&(1<<j)))continue;
		if(S&(1<<k))continue;
		int T=S^(1<<k);
		add(f[T][k],1ll*f[S][j]*E[j][k]%mod);
	}
}
```

---

### 题解 12：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：aTawa（UID 1394479）
- 发布时间：2026-07-13 17:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c5697dbl

[洛谷 链接](https://www.luogu.com.cn/problem/AT_abc411_g) 

[atcoder 链接](https://atcoder.jp/contests/abc411/tasks/abc411_g)

## 简要题意

给定一个 $N$ 个点、$M$ 条边的无自环的无向图，第 $i$ 条边连通点 $U_i$ 和点 $V_i$，求其中环的个数。

形式化地，找出边集 $\{ e_1,e_2,\cdots,e_k\}\subseteq\{1,2,\cdots,M\}(k\ge 2)$ 的个数，满足

- 存在一个 $(e_1,e_2,\cdots,e_k)$ 的排列 $(e'_1,e'_2,\cdots,e'_k)$ 和一个结点数列 $(v_1,v_2,\cdots,v_k)$，满足：
  - $v_1,v_2,\cdots,v_k$ 互不相同；
  - $\forall 1\le i\le k,e'_i$ 连通点 $v_i$ 和点 $v_{(i\bmod N)+1}$。

答案对 $998244353$ 取模。$N,M(2\le N\le 20,2\le M\le 2\times 10^5)$。$U_i,V_i(1\le U_i<V_i\le N)$。

## 思路

模拟赛 T2。

思考描述一个环，可以将这个环断成链。下面代码的写法是将点集合中最大的点视为起点。同时，一种 `lowbit` 写法是将最小的点视为起点。

这样，我们可以先枚举点集合中的最大点，再枚举其范围内的点集合。

点集合的转移同旅行商问题。以现有点集合为第一维状态，最后位于的点为第二维状态，情况的数量为值设计状态转移方程。

对当前情况统计答案，就是当前情况的数量 $\times$ 当前所在点至起点的边的数量。

需要单独计算二元环，对于任意两点 $u$ 和 $v$，两点之间边数是 $g_{u,v} = g_{v,u} = c$，对答案的贡献是 $\binom{c}{2}$。

然而还未结束：在大于二元的环中，指定起点后的边序列翻转位置，所代表的环仍是同一个。如 $4,1,2,3$ 和 ${4,3,2,1}$。所以在统计时需要除以二。当然，在模意义下需要乘逆元。

## 代码

```cpp
/*
先统计二元组
枚举最大位置k  
枚举最大位置小于等于k的集合 
如果集合数量大于2,枚举集合中的元素，统计答案
枚举经过的点，枚举没有经过的点，推dp 
*/ 
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define pii pair<int,int>
#define f(i,a,b) for(int i=(a);i<=(b);i++)
#define Dl(a) cout << #a << " : " << a << "\n";
#define D(a) cout << #a << " : " << a;
#define Da(a,i,j) cout << #a << " : ";f(idx,i,j){cout << a[idx] <<" ";}
const int N = 21;
const int M = (1 <<20);
const int MOD = 998244353;
int dp[M][N];
int g[N][N];
int n,m; 
int ans;
signed main(){
	// freopen("circle.in","r",stdin);
	// freopen("circle.out","w",stdout);
	cin >> n >> m;
	int inv2 = MOD+1 >>1; 
	f(i,1,m){
		int u,v;
		cin >> u >> v;
		g[u][v] ++;
		g[v][u] ++;
	} 
	f(i,1,n){
		f(j,i+1,n){
			ans = (ans + g[i][j] * (g[i][j] - 1) / 2) % MOD; 
		}
	} 
	f(k,3,n){
		memset(dp,0,sizeof dp);
		dp[1 << (k-1)][k] = 1;
		f(st,1,(1 << k) - 1){
			if (__builtin_popcount(st) > 2){
				f(i,1,k){
					if ((st >> (i-1)) & 1){
						ans = (ans + dp[st][i] * g[k][i] % MOD * inv2) % MOD;
					}
				}
			}
			f(i,1,k){
				if (!((st >> (i-1)) & 1)){
					f(j,1,k){
						if ((st >> (j-1)) & 1){
							dp[st | (1 << (i-1))][i] = (dp[st | (1 << (i-1))][i] + dp[st][j] * g[i][j]) % MOD;
						}
					}
				}
			}
		}
	}
	cout << ans;
	return 0;
}

```

---

### 题解 13：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：Engulf（UID 482728）
- 发布时间：2025-07-07 00:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/me3ioen8

环计数问题，看到 $n \le 20$ 可以考虑状压 dp 解决。

注意到本题 $m \le 2\cdot 10^5$，图非常稠密，重边很多，使用邻接矩阵存图，记 $g_{i, j}$ 表示 $i, j$ 之间的边数。

设 $f_{i, S}$ 表示经过点集 $S$，最后到达点 $i$ 的方案数。

从 $1$ 到 $n$ 枚举与 $i$ 相邻的 $j$，
- 若 $j \not\in S$，可以从当前状态转移，$f_{j, S \bigcup \{j\}} \leftarrow f_{j, S \bigcup \{j\}} + f_{i, S} \cdot g_{i, j}$；
- 若 $j \in S$，找到了环，答案 $A \leftarrow A + f_{i, S} \cdot g_{i, j}$。

上述的转移没有问题，但是重复计算了很多环，为了限制每个环只被计算一次，可以在统计答案处加以限制。

不妨只在 $2^j = \text{lowbit}(S)$，即 $j$ 是 $S$ 中编号最小的点时记录这个环，跳过所有已经在 $S$ 中的 $j$，且转移时只允许往编号更大的点转移（不改变 $\text {lowbit}$）。也就是说 $j \ge \text{lowbit}(S) \wedge j \not\in S$ 时才去转移。

这样找出的都是完整的环，而不是一个链套一个环。

但这样算依然会重复，由于我们存图时无向图存两条边，会多算 $m$ 个其实不存在的二元环，还有就是顺时针和逆时针个算了一次（这样一来统计答案的时候多的数值是 $2m$），所以最终的答案是 $\dfrac{A - m}{2}$。

时间复杂度 $O(n^22^n)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using pii = pair<int, int>;

#ifdef ONLINE_JUDGE
#define debug(...) 0
#else
#define debug(...) fprintf(stderr, __VA_ARGS__), fflush(stderr)
#endif

const int N = 21, mod = 998244353, inv2 = 499122177;

int n, m;
int g[N][N];

int f[N][1 << N];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m;
    for (int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        u--, v--;
        g[u][v]++, g[v][u]++;
    }

    for (int i = 0; i < n; i++)
        f[i][1 << i] = 1;

    int ans = 0;
    for (int st = 0; st < (1 << n); st++)
        for (int i = 0; i < n; i++) {
            if (!(st >> i & 1)) continue;
            for (int j = 0; j < n; j++) {
                if (!g[i][j]) continue;
                if ((1 << j) < (st & -st)) continue;
                if ((1 << j) == (st & -st)) ans = (ans + 1ll * f[i][st] * g[i][j]) % mod;
                else if (!(st >> j & 1))
                    f[j][st | (1 << j)] = (f[j][st | (1 << j)] + 1ll * f[i][st] * g[i][j]) % mod;
            }
        }

    cout << 1ll * (ans - m + mod) * inv2 % mod  << "\n";

    return 0;
}
```

---

### 题解 14：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：WaterM（UID 943083）
- 发布时间：2025-06-22 22:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wguy4ohj

这里 $n \le 20$ 启发我们能用高维 DP 或状压。

我们联想到旅行商问题（TSP）。TSP 中，是固定了一个起点（$0$ 号点），然后定义 $f_{i, mask}$ 表示走了一条 $0 \to i$ 的链，其中经过的点集合为 $mask$。

这一题中，我们要数环的个数。环的个数，一定可以表示为：
$$ \sum_{x=0}^{n-1}一定经过x号点，但不经过[0, x)号点的环的个数 $$

现在就很直观了。设 $g_{i, j}$ 为 $i, j$ 之间的边数。我们考虑枚举这个 $x$，在这一层循环内 DP。设 $f_{i, mask}$ 表示 $x\to i$，且点集为 $mask$ 的链的个数。  
转移很自然，即：
$$ f_{i, mask} \to f_{j, mask \cup\{j\}} \cdot g_{i, j}(j \notin mask) $$
注意，每次 DP 的范围是 $x \sim n-1$。

统计答案时，枚举终点 $i$，枚举走过的集合 $mask$，答案就是 $\sum f_{i, mask} \cdot g_{i, x}$。  
注意，每次枚举完 $x$ 要清空 DP 数组。

我们仔细考虑一下环长为 $2$ 的情况。你会将两个点来回走一遍。正确答案应该是 $\binom{g_{i, j}}{2}$ 而不是 DP 的那样。统计答案的时候特判一下就行。  
然后，我们发现 DP 的时候，一个环会被顺时针逆时针算两次，遂除以 $2$（乘上 $2$ 的逆元）。

状态数是 $O(n2^n)$ 的，转移是 $O(n)$ 的，外层还有 $O(n)$ 的循环，故总复杂度 $O(n) \cdot O(n) \cdot O(n2^n)=O(n^32^n)$。

真的是这样吗？  
我们冷静分析一下，时间复杂度实际上是 $\sum_{x=0}^{n-1}O(x2^x)$ 的。这里用复合数列求和的技巧算一算，结果是 $O(n^22^n)$ 的。可以通过本题。

[submission.](https://atcoder.jp/contests/abc411/submissions/66965323)

闲话：主播赛时没仔细算复杂度，结果瞎写了一个东西给艹过去了。后来仔细审视了一下，发现 DP 那一层实际上是 $O(x^22^n)$ 的而不是正确的 $O(x^22^x)$ 的。（这里 $x$ 可以理解为代码中的 $n-x$），故复杂度是小常数 $O(n^32^n)$。

[正确的枚举状态的方式](https://atcoder.jp/contests/abc411/submissions/67008703)：
```cpp
upw(t, 0, (1 << n-x) - 1) {
  int S = t << x;
  /...
}
```

---

### 题解 15：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-06-22 12:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lxu0h8tu

# 题意

求 $n$ 个点 $m$ 条边的无向图中简单环数量。可以有重边，没有自环。

$1\leq n\leq 20$，$1\leq m\leq 2\times 10^5$。

# 做法

有一个显然的 $\mathcal O(2^nn^3)$ 的朴素状压 DP。

设 $f_{s,i,mask}$ 表示开头为 $s$ 目前结尾为 $i$ 包含了 $mask$ 集合里的点，形成了一条**链**的方案数。转移枚举下一个点乘上两点之间边的个数即可。

最后把所有可能的开头结尾枚举一遍，乘上开头结尾间连边的数量，相加。

注意二元环一条边不能重复选，所以二元环的情况需要单独列出来跑一遍。

注意一个长度为 $l$ 的链这样子算会多算 $2l$ 次，逆时针顺时针 $2$ 种，起点 $l$ 种。

时间复杂度 $\mathcal O(2^nn^3)$，空间复杂度 $\mathcal O(2^nn^2)$，两者都爆了。具体见 <https://atcoder.jp/contests/abc411/submissions/66940223>。

优化空间考虑把枚举起点放在最外面。时间复杂度 $\mathcal O(2^nn^3)$，空间复杂度 $\mathcal O(2^nn)$，空间复杂度可以接受。具体见 <https://atcoder.jp/contests/abc411/submissions/66941950>。

我们考虑钦定 $s$ 作为起点之后，就把 $s$ 从图中删去，即我们只计算环中编号 $\min$ 作为起点的情况。复杂度是类似等比数列的形式，即 $\mathcal O(\sum\limits_{i=1}^n 2^ii^2)$ 即 $\mathcal O(2^nn^2)$。

# 代码

<https://atcoder.jp/contests/abc411/submissions/66944616>

```cpp
#include <bits/stdc++.h>
using namespace std;
#define getchar() p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, 1000000, stdin), p1 == p2) ? EOF : *p1++
char buf[1000000], *p1 = buf, *p2 = buf;
template <typename T>
void read(T &x)
{
    x = 0;
    int f = 1;
    char c = getchar();
    for (; c < '0' || c > '9'; c = getchar())
        if (c == '-')
            f = -f;
    for (; c >= '0' && c <= '9'; c = getchar())
        x = x * 10 + c - '0';
    x *= f;
}
template <typename T, typename... Args>
void read(T &x, Args &...y)
{
    read(x);
    read(y...);
}
template <class T>
void write(T x)
{
    static int stk[30];
    if (x < 0)
        putchar('-'), x = -x;
    int top = 0;
    do
    {
        stk[top++] = x % 10, x /= 10;
    } while (x);
    while (top)
        putchar(stk[--top] + '0');
}
template <class T>
void write(T x, char lastChar) { write(x), putchar(lastChar); }
template <int P>
class mod_int
{
    using Z = mod_int;

private:
    static int mo(int x) { return x < 0 ? x + P : x; }

public:
    int x;
    int val() const { return x; }
    mod_int() : x(0) {}
    template <class T>
    mod_int(const T &x_) : x(x_ >= 0 && x_ < P ? static_cast<int>(x_) : mo(static_cast<int>(x_ % P))) {}
    bool operator==(const Z &rhs) const { return x == rhs.x; }
    bool operator!=(const Z &rhs) const { return x != rhs.x; }
    Z operator-() const { return Z(x ? P - x : 0); }
    Z pow(long long k) const
    {
        Z res = 1, t = *this;
        while (k)
        {
            if (k & 1)
                res *= t;
            if (k >>= 1)
                t *= t;
        }
        return res;
    }
    Z &operator++()
    {
        x < P - 1 ? ++x : x = 0;
        return *this;
    }
    Z &operator--()
    {
        x ? --x : x = P - 1;
        return *this;
    }
    Z operator++(int)
    {
        Z ret = x;
        x < P - 1 ? ++x : x = 0;
        return ret;
    }
    Z operator--(int)
    {
        Z ret = x;
        x ? --x : x = P - 1;
        return ret;
    }
    Z inv() const { return pow(P - 2); }
    Z &operator+=(const Z &rhs)
    {
        (x += rhs.x) >= P && (x -= P);
        return *this;
    }
    Z &operator-=(const Z &rhs)
    {
        (x -= rhs.x) < 0 && (x += P);
        return *this;
    }
    Z operator-() { return -x; }
    Z &operator*=(const Z &rhs)
    {
        x = 1ULL * x * rhs.x % P;
        return *this;
    }
    Z &operator/=(const Z &rhs) { return *this *= rhs.inv(); }
#define setO(T, o)                                  \
    friend T operator o(const Z &lhs, const Z &rhs) \
    {                                               \
        Z res = lhs;                                \
        return res o## = rhs;                       \
    }
    setO(Z, +) setO(Z, -) setO(Z, *) setO(Z, /)
#undef setO
        friend istream &
        operator>>(istream &is, mod_int &x)
    {
        long long tmp;
        is >> tmp;
        x = tmp;
        return is;
    }
    friend ostream &operator<<(ostream &os, const mod_int &x)
    {
        os << x.val();
        return os;
    }
};
const int P = 998244353;
using Z = mod_int<P>;
int n, m;
Z d[20][20];
Z f[20][1 << 20];
int main()
{
    read(n, m);
    while (m--)
    {
        int u, v;
        read(u, v);
        u--, v--;
        d[u][v]++, d[v][u]++;
    }
    Z ans = 0;
    for (int i = 0; i < n; i++)
    {
        for (int j = 0; j < n; j++)
        {
            if (i == j)
                continue;
            ans += d[i][j] * (d[j][i] - 1) / 2;
        }
    }
    for (int s = 0; s < n; s++)
    {
        memset(f, 0, sizeof(f));
        f[s][1 << s] = 1;
        for (int S = 0; S < 1 << n; S++)
        {
            for (int i = s; i < n; i++)
            {
                if (f[i][S] == 0)
                    continue;
                if (!(S >> i & 1))
                    continue;
                for (int j = s + 1; j < n; j++)
                {
                    if (S >> j & 1)
                        continue;
                    f[j][S | (1 << j)] += f[i][S] * d[i][j];
                }
            }
        }
        for (int S = 0; S < 1 << n; S++)
        {
            if (__builtin_popcount(S) <= 2)
                continue;
            for (int i = s + 1; i < n; i++)
                ans += f[i][S] * d[i][s];
        }
    }
    cout << ans / 2 << '\n';
    return 0;
}
```

---

### 题解 16：题解：ABC411 G - Count Cycles

- 作者：折雾赴海（UID 1690315）
- 发布时间：2025-06-21 22:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/20tdnemn

关注到数据范围较小，考虑状压 DP。

定义 $f_{s,i}$ 表示经过了集合 $s$ 中的节点，最后到达顶节点 $i$ 的路径数量。定义 $c_{i,j}$ 表示表示节点 $i$ 与 $j$ 之间的边数。

对于与节点 $i$ 直接相连的每个节点 $j$，若 $j$ 的编号小于当前路径中已遍历节点的最小编号，则该节点 $j$ 不符合要求。根据我们的规则，如果 $j$ 不是路径中的第一个节点，那么它的编号就不能成为新的最小值。

转移：
$$f_{s∪{j},j}=f_{s∪{j},j}+f_{s,i} \times c_{i,j} $$

然后遍历所有可能的环（状态 $s$ 大小 $\ge3$），对每个环 $s$，累加所有可能的路径数 $f_{s,i}\times c_{i,s}$（其中 $i$ 是环上的点，且能直接连回 $s$）。

因为每个长度 $\geq 3$ 的环都会被算两次：
- 一次是顺时针方向（比如 $s\to a\to b\to s$）
- 一次是逆时针方向（比如 $s\to b\to a\to s$）

所以得到的和要整体除以 $2$。


贴上我奇丑无比的代码。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int MOD=998244353;
int a,b,x,y;
int c[22][22];
int z;
int f[1<<20][20];
int inv2=499122177; 
int main(){
    cin>>a>>b;
    while(b--){
        cin>>x>>y;
        --x;--y;
        c[x][y]++;
        c[y][x]++;
    }
    for(int i=0;i<a;i++)
        for(int j=i+1;j<a;j++)
            z=(z+1LL*c[i][j]*(c[i][j]-1))%MOD;
    for(int s=3;s<=a;s++){
        memset(f,0,sizeof(f));
        f[1<<(s-1)][s-1]=1;
        for(int m=1<<(s-1);m<(1<<s);m++){
            int p=__builtin_popcount(m);
            for(int i=0;i<s;i++){
                if(~m>>i&1)continue;
                if(p>=3)z=(z+1LL*f[m][i]*c[i][s-1])%MOD;
                for(int j=0;j<s;j++){
                    if(m>>j&1)continue;
                    f[m|1<<j][j]=(f[m|1<<j][j]+1LL*f[m][i]*c[i][j])%MOD;
                }
            }
        }
    }
    z=1LL*z*inv2%MOD;
    cout<<z;
}
```

---

### 题解 17：AT_abc411_g

- 作者：aaron0919（UID 818165）
- 发布时间：2025-06-23 21:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/byb5imng

# [AT_abc411_g](https://www.luogu.com.cn/problem/AT_abc411_g)

[双倍经验。](https://codeforces.com/problemset/problem/11/D)

## 描述

给定一个有重边的无向图，求图中简单环的数目。简单环是指没有重复顶点或边的环。

## 思路

**用邻接矩阵存边数，复杂度带 $M$ 就会炸！**

一看 $N\le20$，所以考虑状态压缩。

设一个 $f_{i,s}$ 表示当前在点 $i$，走过的点的集合是 $s$ 的时候且**起点是 $s$ 中编号最小的节点**的时候，有多少种走法。

这样当前在 $u$ 时枚举出点 $v$ 是起点时，就更新答案。

转移是显然的，注意重边。

## 实现

注意长度为 $2$ 的环，其他环会被计算两次（因为固定起点可以向两个方向走）。

[赛时代码，打的很惊悚。](https://atcoder.jp/contests/abc411/submissions/66967596)

---

### 题解 18：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：_Weslie_（UID 511959）
- 发布时间：2025-06-23 22:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/udvj65lh

原题：CF11D（需要加上判重边）。

ABC 真名应该是 AtCoder 原题大赛吧，这么会出原题。虽然但是我比赛时忘取模了掉了 $43$ 分。

## Solution AT_abc411_g

### Idea

设 $dp_{i,j,k}$ 为走过的点状态为 $i$，起点为 $j$，当前最后一个点为 $k$ 的方案数。

空间复杂度太大，无法接受。

考虑优化。

设 $\operatorname{lowbit}(i)$ 为 $i$ 二进制下最低的 $1$ 位的位编号。

设 $dp_{i,j}$ 为起点为 $\operatorname{lowbit}(i)$，终点为 $j$，走过的点集状态为 $i$ 的方案数。

这显然是一个状压 dp。

接下来考虑转移。设当前点为 $u$，下一个点为 $v$。

若当前状态 $i$ 没有访问过 $v$。那么设 $t$ 为当前状态加入 $v$ 之后，访问点集的状态，那么 $dp_{t,v}=dp_{i,u}\times vis_{u,v}$，其中 $vis_{u,v}$ 为 $(u,v)$ 之间边的数量。

如果 $v$ 点已经访问过，考虑答案统计。如果 $v=\operatorname{lowbit}(i)$，显然答案应加上 $vis_{u,\operatorname{lowbit}(i)}\times dp_{i,u}$。

最后，要去除二元环，并且一个环会被统计两次（路径起点终点互换），所以答案最终要先减 $m$ 后除以 $2$。

### Code

```
#include<bits/stdc++.h>
#define ll long long
using namespace std;
int n,m;ll dp[21][1<<21],ans;
int vis[25][25];
const int mod=998244353;
ll qpow(ll a,ll b){
	ll res=1;
	while(b){
		if(b&1)res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
inline int lowbit(int x){return x&-x;}
signed main(){
    cin>>n>>m;
	for(int i=1;i<=m;++i){
        int u,v;
        cin>>u>>v;
		vis[u][v]++;vis[v][u]++;
	}
	for(int i=1;i<=n;++i)dp[i][1<<(i-1)]=1;
	for(int i=0;i<(1<<n);++i){
		for(int j=1;j<=n;++j){
			for(int k=1;k<=n;++k){
				if(!vis[k][j]||lowbit(i)>1<<(k-1))continue;
				if(1<<(k-1)&i){
					if(1<<(k-1)==lowbit(i))(ans+=dp[j][i]*vis[j][k]%mod)%=mod;
				}else (dp[k][i^1<<(k-1)]+=dp[j][i]*vis[j][k]%mod)%=mod;
			}
		}
	}
    cout<<(ans-m+mod)%mod*qpow(2,mod-2)%mod;
	return 0;
}
```

---

### 题解 19：题解：AT_abc411_g [ABC411G] Count Cycles

- 作者：CuteSheep128（UID 553501）
- 发布时间：2025-06-22 10:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ls0jxofv

原题。

好的，如你所见，我们要求一个图的简单环数量。

首先有个很奶龙的状压 $\texttt{DP}$，考虑记录 $dp_{S,j}$，为目前在 $j$，经过的点集为 $S$ 的方案数，显然问题很多，因为我们不知道起点，而且一个环有多个起点还会算重。

那么考虑强制钦定目前 $S$ 中最小的点为起点 $st$，对与目前的 $j$，考虑枚举出边 $v$。

-  若 $v<st$ 非法不进行转移
-  若 $v=st$ 这已经是一个环，将 $f_{S,j}$ 记入贡献。
-  若 $v$ 已经走过，那么不符合简单环的定义，非法不转移。
-  若 $v$ 未被走过，$f_{S|2^v,v}\gets f_{S,j}$。

由于一个环会被统计两次（顺时针，逆时针），还有一条边组成的简单环，所以需要把答案减去 $m$，再除以 $2$。

你得到了一个 $O(2^n(n^2+m))$ 的做法。

把两点间边的数量记下来就可以优化掉 $m$ 了。

$O(m+2^nn^2)$ 可过。

---

