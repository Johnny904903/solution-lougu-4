# AT_abc187_f [ABC187F] Close Group

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc187_f

## 题目描述

给定一个有 $N$ 个顶点 $M$ 条边的简单无向图。该图的顶点编号为 $1, 2, \dots, N$，第 $i$ 条边连接顶点 $A_i$ 和顶点 $B_i$。

请你求出，在满足以下条件的前提下，通过去除 $0$ 条或多条边后，图的连通分量个数可能的最小值。

**条件**  
对于任意满足 $1 \leq a < b \leq N$ 的顶点对 $(a, b)$，如果顶点 $a$ 和顶点 $b$ 属于同一个连通分量，则顶点 $a$ 和顶点 $b$ 之间必须直接有一条边相连。

## 输入格式

输入以如下格式从标准输入中给出。

> $N$ $M$  
> $A_1$ $B_1$  
> $\vdots$  
> $A_M$ $B_M$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3 2
1 2
1 3
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4 6
1 2
1 3
1 4
2 3
2 4
3 4
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
10 11
9 10
2 10
8 9
3 4
5 8
1 8
5 6
2 5
3 6
6 9
1 9
```

### 样例输出 #3

```text
5
```

### 样例输入 #4

```text
18 0
```

### 样例输出 #4

```text
18
```

## 提示

### 限制条件

- 所有输入均为整数。
- $1 \leq N \leq 18$
- $0 \leq M \leq \frac{N(N-1)}{2}$
- $1 \leq A_i < B_i \leq N$
- 如果 $i \neq j$，则 $(A_i, B_i) \neq (A_j, B_j)$

### 样例解释 1

如果不去除任何边，则 $(2, 3)$ 这对顶点不满足条件。去除其中一条边后，顶点 $2$ 和顶点 $3$ 不再连通，条件得以满足。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：[ABC187F] Close Group 题解

- 作者：ZBH_799（UID 951739）
- 发布时间：2024-03-08 21:32
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/xrfmiz3g

## 题目分析
对于此题，看到数据范围 $1 \le N \le 18$，再加上题目中要求的最少的连通块数量，便可以想到状压 DP。设 $dp_{\mathbb{S}}$ 表示目前考虑到的点所组成的集合为 $\mathbb{S}$ 时，所需要的最小连通块数量，那么最终答案自然就是 $dp_{\mathbb{U}}$（$\mathbb{U}$ 是点组成的全集）。接下来推导初始化和状态转移：
### 1. 初始化
对于我们设计的状态，可以想到初始化的内容：将符合条件的点集合的状态设为 $1$，其他的设为极大值。那么，怎么判断一个点集是否符合条件呢？我们可以选择枚举每一个集合，接着枚举集合中的每一个点，看看他是否和集合内的其他点相连。可是这么做的时间复杂度为 $O(N^2 2^N)$，虽然可以接受，但仍能优化。

我们设 $edge_i$ 表示与 $i$ 相连的所有的组成的集合状态。每当输入一条连接 $x$ 和 $y$ 的边时，就往 $edge_x$ 和 $edge_y$ 中分别加入 $y$ 和 $x$。另外，对于每个点 $i$，都需要在 $edge_i$ 中加入它自己。接下来，我们要做的其实和前面提到的初始化方法大致相同，只不过省去了枚举其他集合内的点的步骤，而是将其换成验证目前枚举的集合是否是当前枚举的点连边集合（$edge$）的子集（想一想为什么）。

这样，我们就把初始化的问题解决了。
### 2. 状态转移
回到题目，题目支持的操作为删边，也就是说，我们在状态转移时只能从当前枚举到的集合的子集中去找。设现在枚举到了 $\mathbb{S}$，我们枚举它的子集 $\mathbb{D}$，那么，$\mathbb{S}$ 就被分为了 $\mathbb{D}$ 和 $\mathbb{S}-\mathbb{D}$ 两部分，接着就对这两部分分别进行操作即可。形式化地讲，就是：
$$dp_{\mathbb{S}}=\min{(dp_{\mathbb{D}}+dp_{\mathbb{S}-\mathbb{D}})}(\mathbb{D} \subset \mathbb{S})$$

完结撒花！

## AC code：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=1<<18;
int n,m,edge[20],dp[maxn+5];
int main(){
	memset(dp,0x3f,sizeof dp);
	scanf("%d %d",&n,&m);
	for(int i=1;i<=m;i++){
		int x,y;
		scanf("%d %d",&x,&y);
		edge[x]|=1<<(y-1),edge[y]|=1<<(x-1);
	}
	for(int i=1;i<=n;i++){
		edge[i]|=1<<(i-1);
	}
	dp[0]=0;
	int N=(1<<n)-1;
	for(int i=1;i<=N;i++){
		bool flag=true;
		for(int j=1;j<=n;j++){
			if((i&(1<<(j-1)))&&(edge[j]&i)!=i){
				flag=false;
			}
		}
		if(flag){
			dp[i]=1;
		}
	}
	for(int i=1;i<=N;i++){
		for(int j=i;j;j=i&(j-1)){
			dp[i]=min(dp[i],dp[j]+dp[i^j]);
		}
	}
	printf("%d",dp[N]);
	return 0;
}
```

---

### 题解 2：题解：AT_abc187_f [ABC187F] Close Group

- 作者：yizhishenjing（UID 1412604）
- 发布时间：2025-08-13 22:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rjiphk4e

# 前言

本蒟蒻太弱了，第一眼还以为是图论，然而经过我的不懈思考（~~事实上是去问老师解法~~），也是成功写出来了，管理员大大求过。
# 题目分析
**首先，怎么想到用状压 DP 来写这道题呢？**  
* 题目数据中 $N \le 18$，一般来说正常的图论的数据范围没有这么小。
* 由于需要判断连通块，如果使用并查集无法得到最小删的边数，难以操作。
* 显然可以通过枚举每一个连通块的状态来进行判断，是直观并且好操作的。

综上，这道题用状压 DP 容易解决（上面内容好好想想）。

**如何用状压 DP 呢？**

1. 考虑枚举状态 ```mask```（```mask``` 中第 ```i```和第 ```j``` 个位置都为 1 表示 ```i,j``` 属于一个连通块 ），能判断 ```mask``` 作为一个连通块是否合法。
2. 对状态 ```mask``` 进行预处理，枚举状态 ```mask``` 中 ```i``` 和 ```j```并判断属于同一个连通块是否直接有边相连。
3. 枚举 ```mask```的子集 ```T```，转移方程为 $$dp_{mask \cup \{T\}} \gets dp_T+dp_{mask-T}$$。
4. 最后输出 $dp_{2^n-1}$ 即可。

# AC Code
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
int zs[100][100];
int dp[(1<<20)+10];
int n,w,m;
void work(int mask){
	dp[mask]=1;
		for(int i=0;i<n;i++){//枚举i 
			if((1<<i)&mask){
				for(int j=0;j<n;j++){//枚举j 
					if((1<<j)&mask){
						if(zs[i][j]==0){//如果i、j，属于一个联通块但没有边相连，说明当前mask不合法 
							dp[mask]=0x3f3f3f3f;
							return ;
						}
					}
				}
			}
		}
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=0;i<n;i++) zs[i][i]=1;
	for(int i=1;i<=m;i++){
		int x,y;
		cin>>x>>y;
		x-=1,y-=1;
		zs[x][y]=zs[y][x]=1;
	}
	memset(dp,0x3f,sizeof(dp));
	dp[0]=0;
	for(int mask=1;mask<(1<<n);mask++){
		work(mask);//进行预处理当前状态 
		for(int T=mask;T;T=((T-1)&mask)){//枚举mask的子集 
			dp[mask]=min(dp[mask],dp[T]+dp[mask-T]); 
		}
	}
	cout<<dp[(1<<n)-1];
	return 0;
} 
```

---

### 题解 3：ABC187F题解

- 作者：黑部奈叶香（UID 714821）
- 发布时间：2022-12-21 22:03
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/0fpzik07

这题正解是状压，但题解里给出了另一个做法。

本题答案为补图的最小色数。

证明：如果原图中两点有边则可以染上相同颜色，否则一定说明这条边被移除了。否则显然两个点不能涂一样的颜色。

观察到上述问题转化到补图上就是图上任意一条边不能染上一样的颜色，于是变为图的最小色数问题。

暴力建出补图之后枚举颜色数，尝试对每个点用 dfs 进行模拟染色过程，如果不合法则增加颜色数即可。

时间复杂度不会算，但是因为点数很小所以能通过。目前是最优解。

当然最小色数问题能在 $ \mathcal{O}(2^n \times n) $ 的精确复杂度内解决，此处不详述。

代码：

```cpp
#include <iostream>
using namespace std;
int map[110][110]={0};
int v=4;
int color[110]={0};
int result=10000; 
int ok(int depth,int c)
{
	for(int i=1;i<=v;i++)
    {
		if(map[i][depth]==1||map[depth][i]==1)
        {
			if(color[i]==c)
				return 0;
			if(color[i]==0)
				continue;
		}
	}
	return 1;
} 
void  dfs(int depth,int color_s)
{
	if(color_s>=result)
		return ;
	if(depth>v)
    {    
		result=result<color_s?result:color_s;
		return ;
	}
	for(int i=1;i<=color_s;i++)
    {
		if(ok(depth,i)==1)
        {
			color[depth]=i;
			dfs(depth+1,color_s);
			color[depth]=0;
		}	
	}
	color[depth]=color_s+1;
	dfs(depth+1,color_s+1);
	color[depth]=0;	
}
int main()
{
	cin>>v;
    int m;
    cin>>m;
    while(m--)
    {
    int u,v;
    cin>>u>>v;
    map[u][v]=map[v][u]=1;
    }
    for(int i=1;i<=v;i++)
    for(int j=1;j<=v;j++)
    if(i!=j)
    map[i][j]^=1;
	dfs(1,0);
	cout<<result;
}
```

---

### 题解 4：题解：AT_abc187_f [ABC187F] Close Group

- 作者：Lijunzhuo（UID 734720）
- 发布时间：2026-11-22 22:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xqkyn3vh

做了几道难的图计数题突然感觉这个很简单。

我们记 $E_s$ 表示点集 $s$ 是否构成一个团，$F_s$ 表示点集 $s$ 划分的最佳答案。则有：
$$F_s=\min_{t\subseteq s}(F_t+F_{s-t})$$

这个东西直接枚举子集的子集，故时间复杂度为 $O(3^n)$，可以通过此题。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=18,M=1<<N,MOD=998244353;
int n,m,E[M],F[M],A[N];
/*
E[s]:s里面的边是否为一个团
F[s]:s分成若干个团的答案。 
*/
int read()
{
	int x=0;char c=getchar();
	while(c<'0'||c>'9') c=getchar();
	while(c>='0'&&c<='9')
		x=(x<<1)+(x<<3)+c-'0',c=getchar();
	return x;
}
int main()
{
	n=read(),m=read();
	for(int i=1;i<=m;i++)
	{
		int x=read()-1,y=read()-1;
		A[x]|=(1<<y),A[y]|=(1<<x);
	}
	E[0]=1; 
	for(int i=1;i<(1<<n);i++)
	{
		int low=i&(-i),j=i^low;
		int v=__builtin_ctz(low);
		if(E[j]&&(A[v]&j)==j)
			E[i]=1;
	}
	for(int i=1;i<(1<<n);i++)
	{
		if(E[i])
		{
			F[i]=1;
			continue;
		}
		F[i]=0x3f3f3f3f;
		for(int j=i;j;j=(j-1)&i)
			F[i]=min(F[i],F[j]+F[i^j]);
	}
	printf("%d\n",F[(1<<n)-1]);
	return 0;
}
```

---

### 题解 5：题解：AT_abc187_f [ABC187F] Close Group

- 作者：shaotianyu（UID 781761）
- 发布时间：2026-08-21 16:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fqcqev8s

### 题意

给定一张 $n$ 个点的图，问最少能划分为几个子图，使得每个子图都是完全图。其中 $n \le 18$。

### 分析

判断一个子图是否是完全图是容易的，直接 $O(n^2)$ 检查两两之间是否连边就行。

设 $f_{S}$ 是集合 $S$ 的元素构成的子图的最少划分数量。则一开始我们可以先判断每一个 $S$ 是否已经是完全图，如果是，则令 $f_S=1$。否则令 $f_S=+\infty$。

接下来就考虑每个集合 $S$，显然可以从两个集合 $T$ 和 $S \backslash T$ 合并转移而来，于是可以写出转移式。

$$
f_S=\min _{T \subseteq S}(f_T+f_{S \backslash T})
$$

时间复杂度 $O(n^22^n+3^n)$。

### 代码

```cpp
#include<bits/stdc++.h>
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define per(i,a,b) for(int i=(a);i>=(b);i--)
using namespace std;
const int N=18;

int u,v,n,m,f[1<<N],g[N][N];

signed main(){
	cin>>n>>m;
	while(m--){
		cin>>u>>v;u--,v--;
		g[u][v]=g[v][u]=1;
	}
	memset(f,0x3f,sizeof(f));
	rep(msk,0,(1<<n)-1){
		bool flag=1;
		rep(i,0,n-1) if(msk>>i&1) rep(j,0,n-1) if(msk>>j&1) if(i!=j&&g[i][j]==0) flag=0;
		if(flag) f[msk]=1;
	}
	rep(s,0,(1<<n)-1) for(int t=s,com=t;t;t=com&(t-1)) f[s]=min(f[s],f[s^t]+f[t]);
	cout<<f[(1<<n)-1];
	return 0;
}
```

---

### 题解 6：AT_abc187_f [ABC187F] Close Group 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-10-04 17:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qwobtr86

题意就是要通过删边，分割成一些零散的完全图，并且还要要求完全图的个数**最少**。

首先由于 $n$ 只有 $18$，联想到状压嘛。

定义 $g_u$ 表示从 $u$ 出发可以到达的点的集合，包括 $u$ 自己。

如何判断一张图是否为**完全图**？可以通过枚举所有点的组合 $st$，然后用 $f_{st}$ 记录下来是否（用 $0/1$ 表示）是一张完全图。不过 $f$ 的计算方法还没说呢——别急，只要把所有满足 $u \in st$ 的 $g_u$ 全都做一遍 `&` 运算，看看这个值再 `&` 上 $st$ 后的值是否等于 $st$ 就可以啦！或者最开始就拿 $st$ 去作为初值，然后一个个 `&` 这些 $g_u$ 也可以。

知道了如何判断一张图是否为完全图后，就可以开干了！

定义 $dp_{st}$ 表示当前 $st$ 中的所有数字都已经匹配完合适的完全图的情况下，答案最小是多少。初值的话，$dp_{0}=0$，其他的如果 $f_{st} = 1$ 则 $dp_{st}=1$ 否则 $dp_{st} = \infty$。

转移？简单，枚举 $st$ 以及它的子集 $d$，然后判断一下这次新加的部分（即 $st-d$）所对应的 $f$ 值（也就是 $f_{st-d}$）是否为 $1$，为 $1$ 就可以转移 $dp_{st} = \min(dp_{st} , dp_{d} + 1)$ 就可以啦！

最终答案即为 $dp_{2^n-1}$。

最开始判断的部分的时间复杂度是 $O(n \times 2^n)$，没问题，后面枚举子集的时间复杂度不太会算，但是能过就行了对吧。

---

刚才没说的，这里说一下如何枚举一个二进制数的子集。

首先说结论，大概就是，如果要枚举 $st$ 这个数的子集，只需要定义变量 $d = st$，然后每次让 $d = (d-1) \operatorname{and} st$ 直到 $d$ 为 $0$，那么 $d$ 所遍历过的所有值都是 $st$ 的子集，且不会遗漏！

直接套用这个结论就可以了，想知道证明的就继续看吧。

::::info[感性证明]
问题就在于，`d = (d-1) & st` 这东西是咋跑遍所有子集的。你看，一开始 $d=st$（最大的子集，就是它自己）。每次减 $1$，二进制里会把最右边的 $1$ 变成 $0$，后面的 $0$ 变成 $1$（比如 $(1010)_2-(1)_2=(1001)_2$），但这时候可能会冒出 $st$ 里没有的 $1$。这时候跟 $st$ 做个 `&` 运算，就可以把那些不该有的 $1$ 全干掉了，这不就正好是下一个比当前小的子集嘛！所以就这么一步一步地跑，就可以遍历掉所有子集了，一个不多，一个不少！
::::

::::info[理性证明]
我们分两步，依次来证明。

1. 所有遍历到的 $d$ 都是 $st$ 的子集：  

   由 $d = (d-1) \operatorname{and} st$，根据按位与运算性质：  
   $$\forall i, \ (d)_i = 1 \implies (st)_i = 1$$  
   故 $d$ 必为 $st$ 的子集。

2. 所有子集都会被遍历到：  
	
	- 设 $st$ 二进制中 $1$ 的个数为 $k$，则子集总数为 $2^k$；且这 $k$ 个 $1$ 占据位置 $(i_1, i_2, \dots, i_k)$，也就是说，在 $st$ 的二进制表示下，只有这些位上的数字是 $1$。  
	- 迭代过程 $d = (d-1) \operatorname{and} st$ 的本质是：在这 $k$ 个位置上做“二进制递减”，从$st$ 本身开始，每次减 $1$（等价于 $k$ 位二进制数减 $1$），再通过 $\operatorname{and} st$ 筛除无关位，最终到 $0$。
   - 换句话说，把这 $k$ 个有 $1$ 的位置提取出来，然后把其他是 $0$ 的位置全都“变消失”，然后依次递减。
	- 一个 $k$ 位二进制数从 $2^k - 1$ 减到 $0$，恰好经过 $2^k$ 个不同值（含起点和终点）。因此，迭代生成的 $d$ 的数量必为 $2^k$ 个，与子集总数 $2^k$ 相符，故所有子集都会被遍历到。
    
综上，得证。
::::

---

提供我的代码，附[提交记录](https://atcoder.jp/contests/abc187/submissions/69819786)。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define fr first
#define se second
#define pb push_back
using namespace std;
const int N = 20;
const int K = (1<<18)+5;
int n,m,g[N],dp[K];bool f[K];
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
int main(){
    n=read(),m=read(),f[0]=1;
    for(int i=1;i<=n;i++)g[i]|=(1<<i-1);
    for(int i=1;i<=m;i++){
        int x=read(),y=read();
        g[x]|=(1<<y-1),g[y]|=(1<<x-1);
    }
    for(int st=0;st<(1<<n);st++){
        int tmp=st;
        for(int i=1;i<=n;i++)
            if(st&(1<<i-1))tmp&=g[i];
        if(tmp==st)f[st]=1;
    }dp[0]=0;
    for(int st=1;st<(1<<n);st++)
        dp[st]=(f[st]?1:0x3f3f3f3f);
    for(int st=0;st<(1<<n);st++)
        for(int d=st;d;d=(d-1)&st)
            if(f[st-d])dp[st]=min(dp[st],dp[d]+1);
    cout<<dp[(1<<n)-1]<<"\n";
    return 0;
}
```

虽然不会证复杂度，但好像还跑得飞快。

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 7：题解：AT_abc187_f [ABC187F] Close Group

- 作者：zhouhc（UID 2182603）
- 发布时间：2026-12-12 14:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pvqp6h45

一道状压 DP。

设 $dp_S$ 表示如果要使得点集 $S$ 合法，最少要分成几个连通分量。

首先预处理出点集 $T$ 是否单独成一个连通分量。就是枚举点集，暴力的两两判断。这里是 $O(n^22^n)$ 的，又暴力又神秘。

转移方程：枚举 $S$ 的子集 $T$，若 $T$ 是连通分量，则 $dp_S=\min(dp_S,dp_{S-T}+1)$，因为两个连通分量可直接分开。这里的 $S-T$ 指 $S$ 去掉子集 $T$。

最后输出 $dp_{2^n-1}$。初始化：极大值，然后 $dp_0=0$。

[AC](https://atcoder.jp/contests/abc187/submissions/81413680) CODE：
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 20;
int n, m;
int e[N][N], g[1 << N];//g[s]表示点集s是否连通分量
int dp[1 << N]; 
int main() {
    memset(dp, 63, sizeof dp);
    cin >> n >> m;
    for (int i = 1; i <= m; ++i) {
        int a, b;
        cin >> a >> b;
        e[a][b] = e[b][a] = 1;
    }
    for (int s = 0; s < 1 << n; ++s) {
        vector<int> p;
        for (int i = 0; i < n; ++i) {
            if (s & (1 << i)) {
                p.push_back(i + 1);
            }
        }//取出每个点
        g[s] = 1;
        for (int i = 0; i < p.size(); ++i) {
            for (int j = i + 1; j < p.size(); ++j) {
                if (!e[p[i]][p[j]]) {
                    g[s] = -1;
                }
            }
        }
    }
    dp[0] = 0;
    for (int s = 0; s < 1 << n; ++s) {
        for (int k = s; k; k = s & (k - 1)) {
            if (g[k] == -1) continue;
            dp[s] = min(dp[s], dp[s ^ k] + 1);//转移
        }
    }
    cout << dp[(1 << n) - 1] << endl;
    return 0;
}
```

---

### 题解 8：题解：AT_abc187_f [ABC187F] Close Group

- 作者：_Kenma_（UID 750163）
- 发布时间：2024-10-23 15:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/teopy2m1

# AT_abc187_f 解题报告

## 前言

CSP 2024 前的最后一道 DP 题。

## 思路分析

看到数据范围想到状压。

设 $f_s$ 表示点集为 $s$ 的最少联通块数量。

然后可以枚举子集转移：

$$f_s=\min_{t}^{t\subseteq s} f_t+f_{s\oplus t}$$

考虑初始化。当 $s$ 点集构成一个完全图时，$f_s=1$，否则 $f_s=+\infty$。

做完了。

总体复杂度 $O(2^nn^2+3^n)$。

因为常数小，时限松，所以能跑过去。

## 代码实现
```cpp

#include<bits/stdc++.h>
using namespace std;
int n,m,x,y,vis[19][19];
vector<int> v;
bool check(){
	if(v.size()==1) return true;
	for(int i=0;i<v.size();i++){
		for(int j=0;j<v.size();j++){
			if(i==j) continue;
			if(!vis[v[i]][v[j]]) return false;
		}
	}
	return true;
}
int f[1000005],g[1000005];
int main(){
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		cin>>x>>y;
		vis[x][y]=1;
		vis[y][x]=1;
	}
	for(int s=1;s<(1<<n);s++){
		v.clear();
		for(int i=1;i<=n;i++){
			if(s&(1<<(i-1))) v.push_back(i);
		}
		if(check()) g[s]=1;
	}
	memset(f,0x3f,sizeof(f));
	f[0]=0;
	for(int s=1;s<(1<<n);s++){
		if(g[s]){
			f[s]=1;
			continue;
		}
		for(int t=s;t;t=(t-1)&s){
			f[s]=min(f[s],f[s^t]+f[t]); 
		} 
	}
	cout<<f[(1<<n)-1];
	return 0;
}

```

## 后记

CSP rp++

---

### 题解 9：题解：AT_abc187_f [ABC187F] Close Group

- 作者：Meickol（UID 729895）
- 发布时间：2024-09-06 11:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w3bpj5wk

看一眼数据范围，发现 $1 \le N \le 18$，考虑状压 DP。

设 $f_j$ 表示状态为 $j$ 时，最少分成的连通块的数量。



首先预处理 $f$ 数组，根据题意给出的连边关系，将原本就能构成一个连通块的状态的 $f$ 值赋值为 $1$。

处理代码如下：

```c++
map<int,int> mp[N];
cin>>n>>m;
rep(i,1,m){
    int a,b;
    cin>>a>>b;
    mp[a][b]++,mp[b][a]++;
}
int maxj=(1<<n)-1;
memset(f,INF,sizeof f);
f[0]=0;
rep(j,0,maxj){
    bool flag=1;
    rep(i,1,n){
        if(!(j&(1<<(i-1)))) continue;
        rep(k,1,n){
            if(i==k) continue;
            if(!(j&(1<<(k-1)))) continue;
            if(!mp[i][k]){
                flag=false;
                break;
            }
        }
    }
    if(flag) f[j]=1;
}
```



接下来，假如当前状态为 $j$，显然可以通过枚举其子状态 $jj$，状态 $j$ 可由其子状态 $jj$ 和 $j-jj$ 凑出，即 `f[j]=min(f[j],f[jj]+f[j-jj]);`

于是 DP 转移可写成

```c++
for(int j=0;j<=maxj;j++){
    for(int jj=0;jj<j;jj++){
        if(j&jj) f[j]=min(f[j],f[jj]+f[j-jj]);
    }
}
```



然而这样写完交上去会 TLE，因为上面这份代码时间复杂度为 $\mathcal{O}(2^{2n})$。

思考一下会发现，这样写其实会 $jj$ 会枚举到很多无效状态，于是可以改写成下面这份代码，优化子状态的枚举。时间复杂度为 $\mathcal{O}(3^n)$。

```c++
for(int j=0;j<=maxj;j++){
    for(int jj=j;jj;jj=(jj-1)&j){
        f[j]=min(f[j],f[jj]+f[j-jj]);
    }
}
```



**最终代码**

```c++
#define rep(x,y,z) for(int x=y;x<=z;x++)
typedef long long LL;
const int N=19,INF=0x3f3f3f3f;
int n,m;
int f[1<<N];
void solve(){
	map<int,int> mp[N];
	cin>>n>>m;
	rep(i,1,m){
		int a,b;
		cin>>a>>b;
		mp[a][b]++,mp[b][a]++;
	}
	int maxj=(1<<n)-1;
	memset(f,INF,sizeof f);
	f[0]=0;
	rep(j,0,maxj){
		bool flag=1;
		rep(i,1,n){
			if(!(j&(1<<(i-1)))) continue;
			rep(k,1,n){
				if(i==k) continue;
				if(!(j&(1<<(k-1)))) continue;
				if(!mp[i][k]){
					flag=false;
					break;
				}
			}
		}
		if(flag) f[j]=1;
	}
	rep(j,0,maxj){
		for(int jj=j;jj;jj=(jj-1)&j){
			f[j]=min(f[j],f[jj]+f[j-jj]);
		}
	}
	cout<<f[maxj];
}
```

---

### 题解 10：Atcoder ABC 187 F - Close Group 题解

- 作者：Glacial_Shine（UID 363139）
- 发布时间：2023-04-10 19:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z1s29gz0

更好的[阅读体验](https://blog.csdn.net/weixin_46700592/article/details/129416557?spm=1001.2014.3001.5502)。

---

# 题意

给 $n$ 个点（$n\leq18$），$m$ 条边（$m\leq\frac{n\cdot(n-1)}{2}$）你一个简单无向图，删去一些边（可以是 $0$），使得图满足以下性质：

- 任意两点 $a$，$b$，如果 $a$，$b$ 连通，那么 $a$，$b$ 之间有边。

求满足条件最少的连通块数量。
# 思路

题目数据很小，状压走起！

首先我们设 $f_v$ 表示当顶点集合为 $v$ 时，最少的连通块数量。

然后我们先暴力枚举点集 $v$，判断这个点集 $v$ 是否为完全图。

此时我们想怎么转移。

我们可以发现当 $v'$ 为 $v$ 的子集时，$f_v=\min(f_{v'}+f_{v-v'})$。

所以此时我们就要枚举 $v'$。

我们先把 $v'=v$，然后我们接下来每次都把 $v'=(v'-1)\operatorname{and}v$，此时 $(v'-1)\operatorname{and}v$ 肯定是 $v$ 的子集，因为如果 $v'-1$ 中二进制下有一位为 $1$ 且 $v$ 的这一位为 $0$，那么在 $(v'-1)\operatorname{and} v$ 的时候这个 $1$ 就不见了，因为 $1\operatorname{and}0=0$。

接下来我们来算一下时间复杂度。

在枚举 $v'$ 的时候，因为 $v$ 和 $v'$ 的在二进制下每一位的关系只有三种情况，$1/0$，$1/1$，$0/0$，也就是说，把所有枚举的情况乘起来，就是 $3^n$，虽然 $3^n > 3 \times 10^8$，但是因为常数很小，所以还是可以过。

# 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,mp[25][25],f[2621445];
int main() {
    int u,v;
    scanf("%d%d",&n,&m);
    for(int i=1;i<=m;i++)
        scanf("%d%d",&u,&v),mp[u][v]=mp[v][u]=1;
    bool flag;
    memset(f,0x3f,sizeof(f));
    f[0]=0;
    for(int i=1;i<=(1<<n)-1;i++) {
        flag=true;
        for(int j=1;j<n;j++)
            if((i>>(j-1))&1)
                for(int l=j+1;l<=n;l++)
                    if((i>>(l-1))&1&&(!mp[j][l])) {
                        flag=false;
                        break;
                    }
        if(flag)
            f[i]=1;
    }
    for(int i=1;i<=(1<<n)-1;i++)
        for(int j=i;j;j=(j-1)&i)
            f[i]=min(f[i],f[j]+f[i^j]);
    printf("%d",f[(1<<n)-1]);
    return 0;
}
```

---

### 题解 11：ABC187F题解

- 作者：StеlІаwіnD（UID 222865）
- 发布时间：2023-01-11 08:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p5yzs7kv

[没说更好的阅读体验](https://www.cnblogs.com/1358id/p/15430402.html)

状压 DP。

看到这个 $n\leq18$ ，立刻想到状压 DP。

考虑转移方程，一个状态可以由两个子状态转移而来，所以 $f_i=f_{i-j}+f_j$。

如果 $i-j$ 和 $j$ 这两个状态可以合并，那么等于说是 $i$ 这个状态本身是个完全图。那么我们判断一下这个 $i$ 是不是完全图，是的话 $f_i=1$。

再去看如何判断完全图。显然，对于 $i$ 中出现的每个点，都与 $i$ 中所有点有连边。那我们存图的时候，对于每个点用状态压缩的方式存储他和哪些点有边相连。判断的时候只需要判断 $e_u \operatorname{and} i=i$ 是否成立即可。时间复杂度 $O(n\times 2^n)$。

[代码](https://paste.ubuntu.com/p/7gk5JHs36F/)

---

### 题解 12：AT_abc187_f [ABC187F] Close Group 题解

- 作者：_32_qwq（UID 556362）
- 发布时间：2024-02-18 11:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l8s3u3n7

条件转化成完全图。

$n\le 18$，所以可以考虑状压 dp。

于是可以先处理出每个状态是否可行，时间复杂度 $O(2^n)$。

记忆化搜索，$dfs(state)$ 表示的是当前加入的点的状态是 $state$ 的答案。

容易想到枚举补集，时间复杂度 $O(3^n)$。

---

