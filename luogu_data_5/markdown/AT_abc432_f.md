# AT_abc432_f [ABC432F] Candy Redistribution

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc432_f

## 题目描述

有 $N$ 个孩子，编号为 $1$ 到 $N$。

第 $i$ 个孩子有 $A_i$ 颗糖果。

你的目标是用尽量少的操作，使得最终所有 $N$ 个孩子分到的糖果数量相同。

每次操作可以：

- 选择两个不同的孩子 $x,y$，再选择一个不超过孩子 $x$ 当前拥有的糖果数的正整数 $z$，从 $x$ 手里拿走 $z$ 颗糖果，给到 $y$。

请判断是否存在一系列操作，使得最终所有 $N$ 个孩子拥有相同数量的糖果。如果存在，请给出一种将操作次数最少的方案。

## 输入格式

从标准输入读入，格式如下：

> $N$  $A_1$  $\dots$  $A_N$

## 输出格式

如果不存在任何一种使所有 $N$ 个孩子分到相同数量糖果的操作方案，输出 `-1`。

如果存在，请输出操作最少的一种方案，格式如下：

> $q$  
> $x_1$  $y_1$  $z_1$  
> $\vdots$  
> $x_q$  $y_q$  $z_q$  

其中 $q$ 表示操作次数，$x_i, y_i, z_i$ 分别表示第 $i$ 次操作选择的 $x, y, z$。

如果方案不唯一，输出任意一种都视为正确。

## 样例

### 样例输入 #1

```text
4
1 7 4 8
```

### 样例输出 #1

```text
3
2 3 1
2 4 1
4 1 4
```

### 样例输入 #2

```text
2
100 3
```

### 样例输出 #2

```text
-1
```

## 提示

### 样例解释 1

本样例的操作过程如下：

1. 从第 $2$ 个孩子拿 $1$ 颗糖果，给到第 $3$ 个孩子。此时每个孩子的糖果数为 $1, 6, 5, 8$。
2. 从第 $2$ 个孩子拿 $1$ 颗糖果，给到第 $4$ 个孩子。此时每个孩子的糖果数为 $1, 5, 5, 9$。
3. 从第 $4$ 个孩子拿 $4$ 颗糖果，给到第 $1$ 个孩子。此时每个孩子的糖果数为 $5, 5, 5, 5$。

最终，所有孩子都有 $5$ 颗糖果。

### 数据范围

- $2 \leq N \leq 20$
- $1 \leq A_i \leq 10^8$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc432_f [ABC432F] Candy Redistribution

- 作者：miyachn（UID 1295276）
- 发布时间：2025-11-22 10:29
- 点赞：19
- 原文链接：https://www.luogu.com.cn/article/r0kk11bx

# 题解 P2128 【糖果分配】
## 题目大意
有 $N$ 个孩子，第 $i$ 个孩子有 $A_i$ 颗糖果。每次操作可以选择两个不同的孩子 $x,y$ 和一个正整数 $z$（不超过 $x$ 的糖果数），从 $x$ 处拿走 $z$ 颗糖果给 $y$。

目标是通过最少的操作次数使得所有孩子糖果数相同。
 
 ---

这题的关键在于发现每次操作的本质是让两个孩子的糖果数差值发生变化。设最终每个孩子应该有 $T = \frac{\sum A_i}{N}$ 颗糖果，令 $d_i = A_i - T$。

如果总和不能被 $N$ 整除，直接输出 `-1`。如果所有 $d_i$ 都是 $0$，输出 `0`。

考虑所有 $d_i \neq 0$ 的孩子，我们可以把这些孩子分成若干组，每组内的孩子可以通过一系列操作让组内所有 $d_i$ 都变成 $0$。

对于大小为 $k$ 的组，最少需要 $k-1$ 次操作。所以如果我们能把所有 $d_i \neq 0$ 的孩子分成 $p$ 组，那么总操作次数就是 $(m - p)$，其中 $m$ 是 $d_i \neq 0$ 的孩子数量。

### 状压DP
由于 $N \leq 20$，我们可以用**状态压缩 DP** 来求解最优分组。

设 $dp[S]$ 表示处理完集合 $S$ 中的孩子所需的最少操作次数。对于每个状态 $S$：

1. 如果 $S$ 中所有孩子的 $d_i$ 之和为 $0$，那么 $S$ 可以作为一个独立的组，需要 $|S|-1$ 次操作
2. 否则，我们枚举 $S$ 的所有子集 $T$，如果 $T$ 满足条件1，那么 $dp[S] = \min(dp[S], dp[T] + dp[S \setminus T])$

### 构造方案

在 DP 过程中记录每个状态是如何转移的，然后通过 DFS 递归构造具体的操作方案。

对于每个独立的组，我们只需要在需要糖果的孩子和有多余糖果的孩子之间直接进行转移即可。

## 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[25],d[25],T,s;
vector<int> v;
int dp[1<<20],fa[1<<20];
vector<pair<pair<int,int>,int> > ans;
int cnt(int x){
	int r=0;
	while(x){r+=x&1;x>>=1;}
	return r;
}
void dfs(int msk){
	int c=cnt(msk);
	if(!c)return;
	if(fa[msk]==-1){
		vector<int> p;
		for(int i=0;i<v.size();i++)
			if(msk>>i&1) p.push_back(v[i]);
		while(1){
			int x=-1,y=-1;
			for(int i=0;i<p.size();i++){
				if(d[p[i]]>0) x=p[i];
				if(d[p[i]]<0) y=p[i];
			}
			if(x==-1||y==-1) break;
			int z=min(d[x],-d[y]);
			ans.push_back(make_pair(make_pair(x+1,y+1),z));
			d[x]-=z;
			d[y]+=z;
		}
	}else{
		int s1=fa[msk],s2=msk^s1;
		dfs(s1);
		dfs(s2);
	}
}
int main(){
	scanf("%d",&n);
	for(int i=0;i<n;i++){
		scanf("%d",&a[i]);
		s+=a[i];
	}
	if(s%n!=0){
		puts("-1");
		return 0;
	}
	T=s/n;
	for(int i=0;i<n;i++) d[i]=a[i]-T;
	int fl=1;
	for(int i=0;i<n;i++) if(d[i]!=0)fl=0;
	if(fl){
		puts("0");
		return 0;
	}
	for(int i=0;i<n;i++)
		if(d[i]!=0)v.push_back(i);
	int m=v.size();
	for(int i=1;i<(1<<m);i++)dp[i]=1000;
	for(int i=1;i<(1<<m);i++){
		long long t=0;
		int c=0;
		for(int j=0;j<m;j++)
			if(i>>j&1){
				t+=d[v[j]];
				c++;
			}
		if(t==0){
			dp[i]=c-1;
			fa[i]=-1;
			for(int j=(i-1)&i;j;j=(j-1)&i){
				if(dp[j]+dp[i^j]<dp[i]){
					dp[i]=dp[j]+dp[i^j];
					fa[i]=j;
				}
			}
		}
	}
	int fm=(1<<m)-1;
	if(dp[fm]>=1000){
		puts("-1");
		return 0;
	}
	for(int i=0;i<n;i++) d[i]=a[i]-T;
	dfs(fm);
	printf("%d\n",ans.size());
	for(int i=0;i<ans.size();i++)
		printf("%d %d %d\n",ans[i].first.first,ans[i].first.second,ans[i].second);
	return 0;
}
```

## 复杂度分析

- 状态数：$O(2^m)$，其中 $m$ 是 $d_i \neq 0$ 的孩子数量
- 子集枚举：$O(3^m)$
- 总复杂度：$O(3^m)$

---

### 题解 2：AT_abc432_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-11-16 21:13
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/jgz87h6y

状压 DP。恶心点在于还要还原方案 /tuu 而且码量不小。

显然要先把所有糖果的数量总和算出来，不是 $n$ 的倍数直接无解。否则算出平均值。

首先我们会发现一个特别，啊，显然的性质，就是一次糖果的传递，比如说 $x$ 给 $y$ 多少颗糖，经过这次操作后 $x$ 和 $y$ 这两个人之中一定有一个人已经到达了平均值，不排除两人都到的情况。

这个性质可以延伸出另一个性质，那就是说，一颗糖果绝对不会经过一个人的交手。这样说是不是很模糊啊，那我换种方式，就是说一个糖果最多只会拥有过两个主人，不会说 $x$ 给了 $y$，$y$ 又给了 $z$，那何必呢，直接让 $x$ 给 $z$ 不就得了。

所以根据这些性质，如果你当前只考虑了一部分的人，这之中必定最多只有一个人糖果数还没达标。

于是这样就可以定义状态，$dp_{st,i}$ 表示当前考虑了 $st$ 这个二进制压缩集合中的人的糖果情况，且还有 $i$ 这位虽然经过过操作但是糖果数还没达标的人。当然了也有全部达标的情况，这个时候我们就让 $i$ 这一位表示成 $0$，也就是目前考虑过的人中没有人的糖果数还没达标啦！

最终答案就是 $dp_{2^n-1,0}$。

初始时肯定全赋初值为 $\infty$。找最初就糖果数达标的作为起始 $strt$，让 $dp_{strt,0} = 0$，这就是初值。

接下来考虑转移。

首先枚举 $st$，特殊转移第二维是 $0$ 的情况——枚举 $i$，只要 $dp_{st,i} > dp_{st,0}$，就可以转移 $dp_{st,i} = dp_{st,0}$，顺便记录路径方便后面找方案。

接下来枚举 DP 的第二维 $i$，这里用的是扩散型，对，上面用的也是扩散型。再枚举一个 $j$，要新加一个 $j$ 进来，当然 $j$ 一定不能在 $st$ 中或者等于 $i$。并且还有一点很重要的，你会算出 $Di$ 和 $Dj$ 两个标识符，表示 $i$ 和 $j$ 这两个人距离糖果数达标还需要多少。你必须保证 $Di$ 和 $Dj$ 的正负号是不一样的——不然你很有可能给不起！

之后就是判断了，要是 $Di$ 和 $Dj$ 正好相互补上，就能弄出 DP 转移第二维是 $0$ 的情况，$st$ 就会加上 $i$ 和 $j$ 两个人；如果 $Di$ 的绝对值更小一些，就考虑让 $i$ 达标，让 $j$ 去成全 $i$，把 $i$ 包含进 $st$ 并让第二维是 $j$；反之如果 $Dj$ 的绝对值更小一些，久石让 $j$ 达标，让 $i$ 成全 $j$，把 $j$ 包含到 $st$ 里头，第二维还是 $i$。在这个转移的过程中，要记得及时记录路径，以及要判断这种转移优不优，别越弄越劣了就行。

这样转移环节就结束了，思维难度不高，但是由于有多种情况，代码还有点儿长。

最后输出答案即可，额外再跑一个 DFS 倒着回来找方案，后序遍历顺序输出方案的具体情况即可。

于是这题就搞完啦！有些小细节需要注意一下，本人补题时调了将近一个小时。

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
const int N = (1<<20)+5;
const int Inf = 0x3f3f3f3f;
struct node{int x,y,z;}g[N][30];
int n,a[30],s[N],c[N],sum,strt,dp[N][30];
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void DFS_rtans(int x,int y){
    if(x==strt&&y==0)return;
    if(x==-1||y==-1)return;
    auto [p,q,o]=g[x][y];
    if(p==0)DFS_rtans(x,0);
    else{
        if(y==0)DFS_rtans((x^(1<<p-1)^(1<<q-1)),p);
        else if(y==q)DFS_rtans(x^(1<<p-1),p);
        else DFS_rtans(x^(1<<q-1),p);
        if(o>0)cout<<p<<" "<<q<<" "<<o<<"\n";
        else cout<<q<<" "<<p<<" "<<-o<<"\n";
    }return;
}
int main(){
    n=read();
    for(int i=1;i<=n;i++)
        a[i]=read(),sum+=a[i];
    if(sum%n!=0){cout<<"-1\n";return 0;}sum/=n;
    for(int st=0;st<(1<<n);st++)
        for(int i=1;i<=n;i++)
            if((st>>i-1)&1)s[st]+=a[i],c[st]++;
    for(int i=1;i<=n;i++)
        if(a[i]==sum)strt|=(1<<i-1);
    memset(dp,0x3f,sizeof(dp));dp[strt][0]=0;
    for(int st=0;st<(1<<n);st++)
        for(int i=0;i<=n;i++)g[st][i]={-1,-1,-1};
    for(int st=0;st<(1<<n);st++){
        if(dp[st][0]!=Inf)for(int i=1;i<=n;i++)
            if(!((st>>i-1)&1)&&dp[st][0]<dp[st][i])
                dp[st][i]=dp[st][0],g[st][i].x=0;
        for(int i=1;i<=n;i++){
            if(dp[st][i]==Inf)continue;
            for(int j=1;j<=n;j++){
                int di=s[st|(1<<i-1)]-c[st|(1<<i-1)]*sum;
                int dj=a[j]-sum,ds=min(abs(di),abs(dj));
                if(((st>>j-1)&1)||((di<0)==(dj<0)))continue;
                if(ds==abs(di)&&ds==abs(dj)){
                    if(dp[st][i]+1<dp[st|(1<<i-1)|(1<<j-1)][0])
                        dp[st|(1<<i-1)|(1<<j-1)][0]=dp[st][i]+1,
                        g[st|(1<<i-1)|(1<<j-1)][0]={i,j,di};
                }else if(ds==abs(di)){
                    if(dp[st][i]+1<dp[st|(1<<i-1)][j])
                        dp[st|(1<<i-1)][j]=dp[st][i]+1,
                        g[st|(1<<i-1)][j]={i,j,di};
                }else if(ds==abs(dj)){
                    if(dp[st][i]+1<dp[st|(1<<j-1)][i])
                        dp[st|(1<<j-1)][i]=dp[st][i]+1,
                        g[st|(1<<j-1)][i]={i,j,-dj};
                }else;
            }
        }
    }cout<<dp[(1<<n)-1][0]<<"\n";
    DFS_rtans((1<<n)-1,0);
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：题解：AT_abc432_f [ABC432F] Candy Redistribution

- 作者：__czy（UID 1179295）
- 发布时间：2025-11-22 21:57
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/0xrw3ufm

## 这是一道 DP 题，让我这个蒟蒻来练习一下 DP

题意： 有 $N$ 个小朋友，编号从 $1$ 到 $N$。

第 $i$ 个小朋友手里有 $A_{i}$ 颗糖果。

你的任务是通过尽可能少的操作，让最终 $N$ 个小朋友手里的糖果数都一样。

- 每次操作，选出两个不同的小朋友 $x,y$，再选一个正整数 $z$(不超过第 $x$ 个小朋友手里的糖果数)。从第 $x$ 个小朋友那里拿走 $z$ 颗糖果，给到第 $y$ 个小朋友手里。

请判断是否存在一系列操作，使得最终所有 $N$ 个小朋友的糖果数相同。如果存在，请找出操作次数最少的一组方案。

思路：

首先判断无解的情况：如果糖果的总数不是 $n$ 的正整数倍，那么一定没法让没过小朋友的糖果数相同，输出 $-1$。

那么有解的情况怎么办呢，首先一种常见的处理方法就是，先把原来的值减去平均值，然后看一下怎么能把每个数都变成 $0$。

然后好像又没啥思路了……

但是有一个非常显然的贪心是，每一个总和（减去平均值后）为 $0$ 的一段，最优情况下最多的操作次数就是这个段的长度减一。为什么呢，我们考虑把这一段的全部正数都加到一个负数上，然后在把这个数多出来的分给其他负数，那么这样就都是 $0$ 了，这样就只有段的长度减一次操作了。

知道这个贪心后，一个暴力就出来了，我全排列一下，看一看每种排列的最小操作次数是多少，就解决问题了。

但是这样的复杂度显然是不正确的，发现瓶颈就是枚举全排列的这一过程。

## 考虑优化

我们可以用 DP 来实现这个过程。

我们考虑状态压缩。

$f_{S}$ 表示已经确定集合 $S$ 的排列后最多能把原数列分成几个总和是 $0$ 的段。

那么转移就很好想了，但是有点难描述，不明白的可以看看代码的实现。

## 代码

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define mkp make_pair
#define pii pair<int, int>
#define ls(k) z[k].son[L]
#define rs(k) z[k].son[R]
#define lson ls(k), l, mid
#define rson rs(k), mid + 1, r
#define ui unsigned int
#define ull unsigned long long
#define lb lower_bound
#define ub upper_bound
#define mii map<int, int>
#define mll map<ll, ll>
#define mset multiset
#define low(k) (k) & (-(k))
using namespace std;
typedef long long ll;
const int L = 0, R = 1;
const int N = 21;
int f[1 << N], sum[1 << N], pos[1 << N];
int n, avg;
int a[N];
vector<int> p;
inline int read(){
	int x = 0, f = 1;
	char ch = getchar();
	while(ch < '0' || ch > '9'){
		if(ch == '-') f = -1;
		ch = getchar();
	}
	while(ch <= '9' && ch >= '0'){
		x = x * 10 + ch - '0';
		ch = getchar();
	}
	return x * f;
}
inline void write(int x)
{
  if(x < 0)
    putchar('-'),x = -x;
  if(x > 9)
    write(x / 10);
  putchar(x % 10 + '0');
  return;
}
int main(){
	n = read();
	for(int i = 0; i < n; ++i){
		a[i] = read();
		avg += a[i];
	} 
	if(avg % n != 0){
		puts("-1");
		return 0;
	}
	avg /= n;
	for(int i = 0; i < n; ++i)
		a[i] -= avg;
	for(int S = 1; S < (1 << n); ++S){
		for(int i = 0; i < n; ++i){
			if((S >> i) & 1){
				sum[S] = sum[S ^ (1 << i)] + a[i];
				int c = (sum[S] == 0);
				if(f[S ^ (1 << i)] + c >= f[S]){
					f[S] = f[S ^ (1 << i)] + c;
					pos[S] = i;
				}
			}
		}
	}
	int now = (1 << n) - 1;
	cout << n - f[now] << '\n';
	while(now){
		p.push_back(pos[now]);
		now ^= (1 << pos[now]);
	}
	reverse(p.begin(), p.end());
	for(int l = 0, r; l < p.size(); l = r + 1){
		r = l;
		int tmp = a[p[l]];
		while(tmp != 0){
			r++;
			tmp += a[p[r]];
		}
		int neg = -1;
		for(int i = l; i <= r; ++i)
			if(a[p[i]] < 0){
				neg = i;
				break;
			}
		for(int i = l; i <= r; ++i){
			if(a[p[i]] > 0 && i != neg){
				cout << p[i] + 1 << ' ' << p[neg] + 1 << ' ' << a[p[i]] << '\n';
				a[p[neg]] += a[p[i]];
				a[p[i]] = 0;
			}
				
		}
		for(int i = l; i <= r; ++i){
			if(a[p[i]] < 0 && i != neg){
				cout << p[neg] + 1 << ' ' << p[i] + 1 << ' ' << -a[p[i]] << '\n';
				a[p[neg]] -= a[p[i]];
				a[p[i]] = 0;
			}
		}
	}
	return 0;
}
```

~~大部分代码没啥用处~~

## 温馨提示

这里状态压缩的时候，$i$ 的循环最好从 $0$ 开始，但是输入的时候下标要从 $0$ 并且输出的时候要加上一。（算是警示后人了，自己调了好久）。

---

### 题解 4：题解：AT_abc432_f [ABC432F] Candy Redistribution

- 作者：nw1BnQ（UID 1994739）
- 发布时间：2025-11-24 13:31
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/i77my52q

题意：给定一个长度为 $n$ 的序列 $\{a_i\}$，$a_i\le 10^8,n\le 20$，每次有一个操作 $(u,v,w)$，将 $a_u\leftarrow a_u-w,a_v\leftarrow a_v+w$，$u,v,w$ 都是你任选的，求最小操作次数使得所有数都相同。

选择两个点操作的题目，可以进行图论建模，每个操作 $(u,v,w)$ 我们可以在 $u$ 和 $v$ 之间连一条边，考虑结束的状态，那么一定是连成了若干个联通块。

我们有第一个结论，每个联通块只需要 $n-1$ 条边。我们有这样的两种构造：

1. 第一种：将该联通块所有点按点权从大至小排序，计算出平均数 $mid$，若 $a_i>mid$，则向 $a_{i+1}$ 给出 $a_i-mid$ 的权值，这个构造的证明由归纳法易得。
2. 第二种：第一步，在联通块中任意找一个点，记为原点；第二步，对于所有 $a_i>mid$ 的点，给出 $a_i-mid$ 的权值到原点；第三步，对于所有 $a_i\le mid$ 的点，由原点给出 $mid-a_i$ 的权值于它。

而每个联通块都需要 $n-1$ 条边将其联通，故 $n-1$ 是每个联通块答案的下界，又注意到 $n\le 20$，所以我们有一个很自然的 $dp$。

$dp_i$ 表示二进制表示为 $i$ 的这些点被联通的最小操作次数是多少。那么 $dp_i=dp_j+dp_{i \oplus j}$，这里需要 $j$ 和 $i\oplus j$ 可以分别构成一个联通块。但是你会发现，你并不在意 $i$ 状态内联通块的分布形态，无论给哪个联通块加点，这个点的贡献都为 $1$，同时你发现新开一个联通块也不必在意联通块的分布形态的。所以**我们可以考虑一个点一个点的转移**，要么给某个联通块加一个点，要么新开一个联通块，新的 $dp$ 方程为 $dp_i=dp_{i\oplus 2^j}+1$ 或 $dp_i=dp_{i\oplus 2^j}$。是否加 $1$ 取决于 $i\oplus 2^j$ 是否内部可以构成若干个完整的连通块。

我们可以在 $O(n\cdot2^n)$ 的时间内解决这个问题。

问题看似解决了，但并没有完全解决，我们还有一个问题，每个操作 $(u,v,w)$ 应该是一条单向边，我们为什么把它连成双向边了呢？因为这道题目里联通块的性质非常的好，我只要知道哪些点之间有操作关系，就能很优秀的构造出下界的情况。

---

### 题解 5：[ABC432F] Candy Redistribution

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-04-03 10:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ygrxsnzq

宝宝题。

### 思路：

令 $d$ 为目标值，$b_i = a_i - d$，先扔掉 $b_i = 0$ 的，然后考虑一组 $b$ 和为 $0$ 的集合 $S$（且其内不存在子集使得和也为 $0$），你发现，$b_i < 0$ 那些缺的人至少要给它一次操作，而多糖的人分出去至少要一次操作，于是答案下界是 $|S|$，但是还可以更优，考虑进行一次匀出去与填满的重合，对于所有 $b_i > 0$ 的，将多的先汇聚到一个人身上，然后最后这个人依此去给少糖的补，此时贡献是 $|S| - 1$，不会更优。

于是问题转化为将集合划分为尽可能多的和为 $0$ 的集合，可以直接 $O(3^n)$ 跑状压，需要轻微卡常；也可以每次新加一个人的方式做到 $O(n 2^n)$。

---

### 题解 6：题解：AT_abc432_f [ABC432F] Candy Redistribution

- 作者：shaotianyu（UID 781761）
- 发布时间：2025-11-27 14:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2xbp8zr8

无解显然是糖果无法均分的时候。


看到 $N ≤ 20$，可以往指数级别的复杂度想。


### 简单情况

首先，对于一个孩子的集合，如果他们的糖果可以均分，并且均分之后每个人获得的糖果数等于全局均分之后的糖果数，那么他一定能够按照这样的方式完成糖果分配：


- 设集合 $S$ 中的孩子的糖果数量平均值为 $x$。
- 选定任意一个人为“中心”。
- 对于任意 $a_i>x$ 将 $(a_i-x)$ 个糖果由 $i$ 给到“中心”。
- 对于任意 $a_i<x$ 将 $(x-a_i)$ 个糖果由“中心”给到 $i$。
- 则能在 $(|S|-1)$ 次操作完成糖果分配。 


但显然直接对全集做这样的操作大概率不是最优的，于是考虑状压 DP。


### DP


定义 $dp_i$ 是子集 $i$ 完成糖果分配的最少次数。


则有 $dp_{i|j}=dp_i+dp_{j}$，其中 $i∩j= \phi$。在转移的同时记录路径。



### 时间复杂度

预处理：$O(n2^n)$。


转移：$O(\sum {n \choose k}2^k)=O((2+1)^n)=O(3^n)$。


### 优化

1.对于本来就达到平均数的孩子可以直接丢掉。


2.在转移的时候，如果一个集合本来就无法完成糖果分配（即平均值不等于目标值），就不需要再转移了，直接跳过。


虽然理论复杂度为 $O(3^n)$，但实际很难卡到，这样写是可以过的。


### 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N=22;
int a[N],b[N],dp[1<<N],to[1<<N][2];
int n,m,x,all,sum,d[N]; 

void dfs(int sta){
	if(sta==-1) return ;
	if(to[sta][0]!=-1) dfs(to[sta][0]),dfs(to[sta][1]);	
	else{
		int center=-1;
		for(int i=1;i<=n;i++){
			if(sta>>(i-1)&1){
				if(center==-1) center=i;
				else if(a[i]>x) printf("%d %d %d\n",d[i],d[center],a[i]-x);
			}
		}
		for(int i=1;i<=n;i++) if((sta>>(i-1)&1)&&center!=i&&a[i]<x) printf("%d %d %d\n",d[center],d[i],x-a[i]);
	}
}

signed main(){
	memset(dp,0x3f,sizeof(dp)); 
	memset(to,-1,sizeof(to)); 	
	scanf("%d",&m);
	for(int i=1;i<=m;i++) {
		scanf("%d",&b[i]);
		sum+=b[i];
	}
	if(sum%m){
		cout<<"-1\n";
		return 0;
	}
	x=sum/m;
	for(int i=1;i<=m;i++) if(b[i]!=x) a[++n]=b[i],d[n]=i;
	if(n==0){
		printf("0\n");
		return 0;
	}
	all=(1<<n)-1;
	for(int sub=all,com=sub;sub;sub=com&(sub-1)){
		int y=0,cnt=0;
		for(int i=0;i<n;i++){
			if(sub>>i&1){
				cnt++;
				y+=a[i+1];
			}
		}
		if(y==cnt*x) dp[sub]=cnt-1;
	}
	for(int i=0;i<=all;i++){
		if(dp[i]==0x3f3f3f3f) continue;
		for(int j=i,com=j;j;j=com&(j-1)){
			if(dp[i]>dp[j]+dp[i^j]){
				dp[i]=dp[j]+dp[i^j];
				to[i][0]=j,to[i][1]=i^j;
			}
		}
	}
	printf("%d\n",dp[all]);
	dfs(all);
	return 0;
}
```

---

### 题解 7：题解：AT_abc432_f Candy Redistribution

- 作者：ljy05（UID 629740）
- 发布时间：2025-11-22 14:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/spqqzffl

### 题意
有 $N$ 个人，第 $i$ 个人有 $A_i$ 颗糖，每次选一个人把他的糖给一些给另外一个人，求最少几次让每个人的糖数相同。

### 解法
求出每个人的目标糖果数 $tgt=\frac{A_1 + \cdots A_N}{N}$。如果 $tgt$ 不是整数直接无解。

考虑每个人向所有被他给糖的人连边，边权就是给了多少个。

发现每种操作图都可以转换为一些链，也就是链是最优的，这样就可以方便的 dp：

:::info[方法]
显然有环是不优的，因为可以将环上所有边减去环上边权的最小值，环就断了。所以它变成了一个 DAG。

将每个点的出度改为 $0$ 或 $1$：

![](https://cdn.luogu.com.cn/upload/image_hosting/5n8ysi8s.png)

（虽然这会导致其他点的出度增加，但由于是 DAG，只需要按照拓扑序修改即可。）

同理将每个点的入度改为 $0$ 或 $1$：

![](https://cdn.luogu.com.cn/upload/image_hosting/3fvv7mfk.png)

于是操作图就变成了一些链。
:::

设 $sum_i$ 表示集合 $i$ 中的人一共有几颗糖。

设 $dp_i$ 表示现在被加入链中的人的集合为 $i$ 的最小操作次数，$dpf_i$ 表示链尾是第几个人。假设集合 $i$ 中，除了 $dpf_i$ 这个人之外，都分配到了 $tgt$ 颗糖。

枚举链尾进行转移，如果 $sum_{i-dpf_i}=tgt\times(|i|-1)$，也就是前 $|i|-1$ 个人刚好平均分，则 $dp_i=dp_{i-dpf_i}$，否则 $dp_i=dp_{i-dpf_i}+1$。

方案就是 $dpf_{i-dpf_i}$ 给 $dpf_i$ 糖。
### 代码
```cpp
#include<bits/stdc++.h>
#define ll long long
#define M 998244853
using namespace std;
int dp[1100000],dpf[1100000];
int sum[1100000];
vector<tuple<int,int,int> > vo;
int a[30];
int tgt;
int n;
int lb(int x){
	return x&-x;
}
void sol(int x){
	int prv=x-(1<<dpf[x]-1);
	if(prv==0) return ;
	sol(prv);
	int popc=__builtin_popcount(prv);
	if(sum[prv]!=tgt*popc) vo.push_back(make_tuple(dpf[prv],dpf[x],sum[prv]-tgt*popc));
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++) scanf("%d",&a[i]);
	for(int i=1;i<=n;i++) tgt+=a[i];
	if(tgt%n!=0){
		printf("-1\n");
		return 0;
	}
	tgt/=n;
	for(int i=1;i<=n;i++) sum[1<<i-1]=a[i];
	for(int i=1;i<(1<<n);i++) sum[i]=sum[lb(i)]+sum[i-lb(i)];
	for(int i=1;i<(1<<n);i++){
		dp[i]=1e9;
		int popc=__builtin_popcount(i);
		if(sum[i]<tgt*popc) continue;
		for(int j=1;j<=n;j++){
			if((i>>j-1)&1){
				int tdp=dp[i-(1<<j-1)];
				if(sum[i-(1<<j-1)]!=tgt*(popc-1)) tdp++;
				if(dp[i]>tdp){
					dp[i]=tdp;
					dpf[i]=j;
				}
			}
		}
	}
	sol((1<<n)-1);
	printf("%d\n",vo.size());
	for(auto i:vo){
		printf("%d %d %d\n",get<0>(i),get<1>(i),get<2>(i));
	}
    return 0;
}
```

---

### 题解 8：题解：AT_abc432_f [ABC432F] Candy Redistribution

- 作者：longyitongxue（UID 1145420）
- 发布时间：2026-11-15 11:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6uck4b2x

HaoBa 题，发现自己正好错过了这场 ABC，一年后我为这题写题解。

- - -

首先如果糖果总数不是 $N$ 的倍数的话，肯定会有孩子多拿或少拿糖果，无解，输出 $-1$。然后我们求出每个孩子当前拥有的糖果数与平均值的差，本题的目标就是通过转移糖果，把这些差值全部变成 $0$。

然后我们有一个结论——一组与平均值的差值和为 $0$ 的孩子，最少只要人数 $-\:1$ 次操作：我们选组内一个差值为负数的孩子当中转站，把组内所有差值为正数的孩子的糖果全部搬给这个中转站的孩子，再让中转站用糖果补上组内其他差值为负数的孩子的缺口。由于每个组的人数加起来肯定是 $N$，前面又有每组操作次数为人数 $-\:1$，那么最终答案就是 $N\!\:-$ 组数。显然我们想要让答案最小，就要让分组尽可能多。我们找到一组差值和为 $0$ 的孩子就马上分一组，可以证明这种方法能让我们的分组数尽可能多。

由于题目满足 $N\le20$，我们使用状态压缩 DP 来实现上面的过程。我们用 $\text{mask}$ 表示已经用掉了哪些孩子，定义 $dp_{\text{mask}}$ 为 $\text{mask}$ 里所有孩子的差值最多能分出来多少组。接着我们预处理 $\text{sum}_{\text{mask}}$，表示 $\text{mask}$ 里所有差值的和，递推式很显然就是 $\text{sum}_{\text{mask}}=\text{sum}_{\text{mask}\setminus\{i\}}+$ 当前位孩子的差值。如果当前这个 $\text{sum}$ 正好是 $0$，我们就立马切出一组，组数 $+1$，否则就不增加组。因此状态转移方程就是 $dp_{\text{mask}}=\max(dp_{\text{mask}\setminus\{i\}}+[\text{sum}_{\text{mask}}=0])$。

最后，我们用一个 $\text{ans}$ 数组记下让 $dp_{\text{mask}}$ 取到最大值时最后加入的孩子 $i$。之后我们就根据上面得到的分组，模拟糖果调整的具体过程并输出操作即可。

时间复杂度 $\mathcal O(N\cdot2^N)$，空间复杂度 $\mathcal O(2^N)$，可以通过本题。

AC Code：<https://atcoder.jp/contests/abc432/submissions/80868382>

*PS：本文使用了 AI 优化表达，但本文的整体内容均为本人所写。*

---

### 题解 9：AT_abc432_f [ABC432F] Candy Redistribution 题解

- 作者：lucasincyber（UID 867577）
- 发布时间：2025-12-16 17:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/549is6ki

[题目传送门](https://www.luogu.com.cn/problem/AT_abc432_f)
## 思路
好题。

无解很好判。如果 $\sum a_i$ 为 $n$ 的倍数则一定有解，否则一定无解。令 $t = \displaystyle \frac{\sum a_i}{n}$，则最终需要将每一个 $a_i$ 都变为 $t$。

对于一个可行解 $(x_1, y_1, z_1), (x_2, y_2, z_2), \cdots, (x_k, y_k, z_k)$，若以 $(x_1, y_1), (x_2, y_2), \cdots, (x_k, y_k)$ 作为一张 $n$ 个点的无向图的边，则对于每一个连通分量 $V$，必须满足 $\sum \limits_{u \in V} a_u = t \times |V|$，其中 $|V|$ 为连通分量 $V$ 中的点数。

定义 **合法的** 代表满足 $\sum \limits_{u \in V} a_u = t \times |V|$ 的集合。

对于每一个合法的连通分量 $V$ 进行考虑。设 $v_1, \cdots, v_k$ 代表 $V$ 中的所有元素按降序排列后的结果，则我们可以构造出一种最优方案：对于每一个 $1 \le i \le k$ 的 $i$，$i$ 多了多少颗糖果，就把它给 $i + 1$。因为满足 $\sum \limits_{u \in V} a_u = t \times |V|$ 的条件，所以当 $i = n$ 时，多的糖果数一定为 $0$。此时，这个连通分量需要 $|V| - 1$ 此操作。

回到原问题，其实就是把 $1 \sim n$ 划分为若干合法子集，使得 $V_1 \cup V_2 \cup \cdots \cup V_k = \{1, 2, \cdots, n\}$ 且 $V_1 \cap V_2 \cap \cdots \cap V_k = \varnothing$，然后对于每一个 $V$ 独立进行上述操作。那我们会发现这种情况下的答案为 $ans = \sum \limits_{i=1}^k (|V_i| - 1) = \sum \limits_{i=1}^k |V_i| - k = n - k$。所以最小化操作数 $ans$ 即为最大化合法子集数。

这个问题可以用状压 DP 解决。设 $dp_S$ 代表将集合 $S$ 通过划分成合法子集的最大数量。考虑最后一个放入 $S$ 的数 $u$，若 $S$ 本身为合法子集，则不需要为 $u$ 多划分一个，否则就需要。预处理 $f_S$ 代表 $S$ 是否为合法子集，则：
$$
dp_S = \max_{u \in S} (dp_{\complement_S \{u\}} + f_S)
$$
最后如何将方案输出呢？在每次更新 $dp$ 时存他的前继，最后倒过来向前找即可。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 25, M = (1 << 20) + 1;

struct node
{
	int x, y, z;
};

int n;
int a[N], dp[M], lst[M];
bool st[M];
vector<node> ans;

int main()
{
	memset(dp, -0x3f, sizeof(dp));
	scanf("%d", &n);
	int sum = 0;
	for (int i = 0; i < n; i++)
		scanf("%d", &a[i]), sum += a[i];
	if (sum % n != 0)
	{
		printf("-1\n");
		return 0;
	}
	sum /= n;
	for (int j = 0; j < (1 << n); j++)
	{
		int res = 0;
		for (int i = 0; i < n; i++)
			if ((j >> i) & 1) res += (a[i] - sum);
		if (res == 0) st[j] = 1;
	}
	dp[0] = 0;
	for (int j = 1; j < (1 << n); j++)
	{
		int now = st[j];
		for (int i = 0; i < n; i++)
		{
			if ((j >> i) & 1)
			{
				int tmp = dp[j - (1 << i)] + now;
				if (dp[j] < tmp)
				{
					dp[j] = tmp;
					lst[j] = i;
				}
			}
		}
	}
	int S = (1 << n) - 1;
	vector<pair<int, int> > tmp;
	while (S > 0)
	{
		int t = lst[S];
		tmp.push_back({a[t], t});
		S -= (1 << t);
		if (st[S])
		{
			sort(tmp.begin(), tmp.end());
			int res = tmp[tmp.size() - 1].first - sum;
			for (int i = tmp.size() - 1; i; i--)
			{
				int nx = tmp[i].second, ny = tmp[i - 1].second;
				ans.push_back({nx + 1, ny + 1, res});
				res += tmp[i - 1].first - sum;
			}
			tmp.clear();
		}
	}
	printf("%d\n", n - dp[(1 << n) - 1]);
	for (node i : ans) printf("%d %d %d\n", i.x, i.y, i.z);
	return 0;
}
```

---

### 题解 10：题解：AT_abc432_f [ABC432F] Candy Redistribution

- 作者：im_gay（UID 1173109）
- 发布时间：2025-12-07 19:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s4fvl6dw

赛时匠心打造线性做法，可惜假了。

---

设 $b_i = a_i - \dfrac{\sum a_i}{n}$。

这样，$\sum b_i=0$，原问题等价于让所有 $b_i \to 0$。

设 $\text{dp}_S$ 表示解决完集合 $S$ 的最少次数。

1. 如果 $\sum\limits_{i \in S} b_i = 0$：需要 $|S|-1$ 次操作。

构造方案：将 $S$ 内 $b_i$ 降序排序，依次传递即可。

2. 否则：$\text{dp}_S = \min\limits_{T \subsetneq S} (\text{dp}_T + \text{dp}_{S \backslash T})$。

容易证明正确性，子集枚举是 $\mathcal O(3^n)$，似乎没卡。

---

### 题解 11：题解：AT_abc432_f [ABC432F] Candy Redistribution

- 作者：lzbzl（UID 973789）
- 发布时间：2025-11-25 09:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ie0zn5fs

## F Candy Redistribution
### 题意
给定一个序列 $a$ 及其长度 $n$，每次操作可以从 $a_x$ 中取 $z$ 加入 $a_y$ 中，其中 $1 \le x,y \le n$ 且 $z$ 为正整数，求将序列 $a$ 中所有数都变为同一个数的最小操作次数和任一操作次数最小的方案。

### 思路
首先最小操作数一定不大于 $n-1$，跟均分纸牌是一个思路。其中一个可行的方案是，设操作完后所有数都变为 $w$，则先将所有大于 $w$ 的数集中在一个大于 $w$ 的 $a_i$ 中，再从中取数补齐小于 $w$ 的数，操作次数最小，为 $n-num$，其中 $num$ 为等于 $w$ 的 $a_i$ 数量。

所以我们只需要将所有数分成不同的小团体，让每个小团体总和都为 $w$ 的倍数且团体数尽量多。因为每个小团体内的操作次数为 $len-1$，其中 $len$ 为小团体大小。这样就可以保证操作次数最小。用贪心加 DP 即可。先 DP 出小团体个数及每个小团体的位置，然后按照上面的补齐方案输出即可。

代码：
```cpp
//
//  main.cpp
//  Zak's_file
//
//  Created by Timera Zak on 28.03.2023.
//
#include<bits/stdc++.h>
#define int long long
#define inf 0x3f3f3f3f3f3f3f3f
#define mod 1000000007
#define pii pair<int,int>
#define fir first
#define sec second
using namespace std;

const int N=21;

int n,f[(1<<N)+3],sm[(1<<N)+3],ps[(1<<N)+3],sum,a[N];

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=0;i<n;i++)cin>>a[i],sum+=a[i];
    if(sum%n!=0)
    {
        cout<<-1;
        return 0;
    }
    sum/=n;
    for(int i=0;i<n;i++)a[i]-=sum;
    for(int S=1;S<(1<<n);S++)
    {
        for(int i=0;i<n;i++)
        {
            if((S>>i)&1)
            {
                sm[S]=sm[S^(1<<i)]+a[i];
                int c=(sm[S]==0);
                if(f[S]<=f[S^(1<<i)]+c)
                {
                    f[S]=f[S^(1<<i)]+c;
                    ps[S]=i;
                }
            }
        }
    }
    vector<int>p;
    int now=(1<<n)-1;
    cout<<n-f[now]<<"\n";
    while(now)
    {
        p.push_back(ps[now]);
        now^=(1<<ps[now]);
    }
    reverse(p.begin(),p.end());

    for(int l=0,r;l<p.size();l=r+1)
    {
        r=l;
        int tmp=a[p[l]];
        while(tmp!=0)
        {
            r++;
            tmp+=a[p[r]];
        }
        int neg=-1;
        for(int i=l;i<=r;i++)if(a[p[i]]<0){neg=i;break;}
        for(int i=l;i<=r;i++)
            if(a[p[i]]>0 && i!=neg)
            {
                cout<<p[i]+1<<" "<<p[neg]+1<<" "<<a[p[i]]<<"\n";
                a[p[neg]]+=a[p[i]];
                a[p[i]]=0;
            }
        for(int i=l;i<=r;i++)
            if(a[p[i]]<0 && i!=neg)
            {
                cout<<p[neg]+1<<" "<<p[i]+1<<" "<<-a[p[i]]<<"\n";
                a[p[neg]]+=a[p[i]];
                a[p[i]]=0;
            }
    }
    
    return 0;
}
```

---

### 题解 12：题解：AT_abc432_f [ABC432F] Candy Redistribution

- 作者：rzh01014（UID 776262）
- 发布时间：2025-11-22 22:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s459w691

## 前言：
没有场切，赛时假了。但赛后立马想到了正解。
## 做法：
第一眼看过去，题目像是一道均分纸牌的题目，但均分纸牌只能相邻交换，而本题可以随便换。  
我们需要构造出最小的交换方案。  
我们易想到 $n-1$ 次交换方案的构造方法，即构造一条链，使得链上前半段都是大于平均值的，后半段小于平均值的。将前面多的传给下一个，共 $n-1$ 次交换。  
设平均值为 $sum$，若 $sum$ 非整数则无解。令 $dlt_i=sum-a_i$，对于某个集合 $s$，有 $\sum_{i\in s}dlt_i=0$，即可构造出交换数为 $|s|-1$ 次的方案。  
因此对于整集 $N$，我们尽可能多去把它划分开来，且满足子集的 $\sum dlt_i=0$。  
对于这个直接状压 DP，枚举子集判断其是否合法并求出最小交换次数。  
复杂度为 $O(3^n)$。

---

