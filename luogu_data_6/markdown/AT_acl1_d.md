# AT_acl1_d Keep Distances

- 难度：省选/NOI−（difficulty=6）
- 标签：贪心, 倍增
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_acl1_d

## 题目描述

数轴上有 $N$ 个点，第 $i$ 个点的坐标为 $X_i$。这些点按照坐标递增的顺序编号。也就是说，对于所有 $i$（$1 \leq i \leq N-1$），都有 $X_i < X_{i+1}$。另外，给定一个整数 $K$。

请处理 $Q$ 个查询。

对于第 $i$ 个查询，给定整数 $L_i, R_i$。这里，点的集合 $s$ 被称为**好集合**，当且仅当满足以下所有条件。请注意，好集合的定义会随着每个查询而变化。

- $s$ 中包含的点，必须是 $X_{L_i}, X_{L_i+1}, \ldots, X_{R_i}$ 中的某些点。
- 对于 $s$ 中任意两个不同的点，它们之间的距离至少为 $K$。
- $s$ 的大小在满足上述条件的集合中最大。

对于每个查询，求所有好集合的并集的大小。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $K$ $X_1$ $X_2$ $\cdots$ $X_N$ $Q$ $L_1$ $R_1$ $L_2$ $R_2$ $\vdots$ $L_Q$ $R_Q$

## 输出格式

对于每个查询，输出所有好集合的并集的大小，每行一个结果。

## 样例

### 样例输入 #1

```text
5 3
1 2 4 7 8
2
1 5
1 2
```

### 样例输出 #1

```text
4
2
```

### 样例输入 #2

```text
15 220492538
4452279 12864090 23146757 31318558 133073771 141315707 263239555 350278176 401243954 418305779 450172439 560311491 625900495 626194585 891960194
5
6 14
1 8
1 13
7 12
4 12
```

### 样例输出 #2

```text
4
6
11
2
3
```

## 提示

### 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq K \leq 10^9$
- $0 \leq X_1 < X_2 < \cdots < X_N \leq 10^9$
- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq L_i \leq R_i \leq N$
- 输入均为整数。

### 样例解释 1

对于第 $1$ 个查询，最多可以选择 $3$ 个点组成集合。好集合有 $\{1,4,7\}$ 和 $\{1,4,8\}$ 这两种。因此，所有好集合的并集大小为 $|\{1,4,7,8\}|=4$。对于第 $2$ 个查询，最多只能选择 $1$ 个点组成集合。好集合有 $\{1\}$ 和 $\{2\}$ 这两种。因此，所有好集合的并集大小为 $|\{1,2\}|=2$。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_acl1_d Keep Distances

- 作者：PizzaYY（UID 581316）
- 发布时间：2024-12-10 10:08
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/nwxn0m5u

## 思路

首先思考如何达到最大的长度。我们可以把问题具象为在一个数轴上跳，显然，每个点往右边第一个的和他距离大于等于 $k$ 的点是最优的。

考虑在这一条路径（设这条路径为路径一，长度为 $len$）上扩展出所有合法的点。

我们从右端点往左跳，每次跳左边最后一个合法的点（设这条路径为路径二）。

设路径一上的第 $i$ **小**的点在**所有点中编号**为 $p_i$，路径二上的第 $i$ **小**的点在**所有点中编号**为 $q_i$，容易用反证法证明，$p_i\le q_i\le p_{i+1}$（也就是两条路径互相交叉），如下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/q8r6dgc0.png)

其中，黑色为第一条路径，蓝色为第二条路径。

不难发现，红色的段内的点是合法的，因为这段的长度是小于 $k$ 的，并且这些点在路径上时一定能往右边跳到第一条路径和第二条路径上，往左边同理。而其他的点一定不可以。

也就是说，答案为 $\sum\limits_{i=1}^{len}(q_i-p_i+1)=\sum\limits_{i=1}^{len}q_i-\sum\limits_{i=1}^{len}(p_i-1)$。

现在这道题就很简单了，倍增维护每个点的前驱后继，求路径和即可。

时间复杂度 $O((n+q)\log n)$，轻松通过。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2e5+5;
int n,k,a[N],fl[N][18],sl[N][18],sr[N][18],fr[N][18];
signed main()
{
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>k;
	for(int i = 1;i<=n;i++)
		cin>>a[i];
	int p = 1;
	for(int i = 1;i<=n;i++)
	{
		while(a[p]<=a[i]-k) p++;
		fl[i][0] = p-1,sl[i][0] = p-1;
//		cout<<"fl"<<i<<' '<<p-1<<'\n';
	}
	p = n;
	for(int i = n;i;i--)
	{
		while(a[p]>=a[i]+k) p--;
		fr[i][0] = p+1,sr[i][0] = p;
//		cout<<"fr"<<i<<' '<<p+1<<'\n'; 
	}
	for(int j = 1;j<18;j++)
		for(int i = 1;i<=n;i++)
			fl[i][j] = fl[fl[i][j-1]][j-1],sl[i][j] = sl[i][j-1]+sl[fl[i][j-1]][j-1],
			fr[i][j] = fr[fr[i][j-1]][j-1],sr[i][j] = sr[i][j-1]+sr[fr[i][j-1]][j-1]; 
	int q;
	cin>>q;
	while(q--)
	{
		int l,r;
		cin>>l>>r;
		int suml = l-1,sumr = r;
		p = l;
		for(int i = 17;~i;i--)
			if(fr[p][i]<=r&&fr[p][i]) suml+=sr[p][i],p = fr[p][i]; 
		p = r;
		for(int i = 17;~i;i--)
			if(fl[p][i]>=l) sumr+=sl[p][i],p = fl[p][i];
		cout<<sumr-suml<<'\n';
	}
	return 0;
}
```

---

### 题解 2：ACL1-problem D

- 作者：良心WA题人（UID 132424）
- 发布时间：2023-04-15 08:27
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/os3b92k1

## 前言

VP 出现之前模拟赛考过的原题了。感觉很炫酷，可惜不是赛时，要不然爽翻。不过模拟赛大概是搬的这题，赛时也碰不到原题倒是了。

## 题意

每次可以从一个点到达一个和这个点距离超过 $k$ 的点，每次给出 $l$ 和 $r$，要求你找出在区间 $[l,r]$ 内所有最长路经过的点的并集的数量。

## 思路

先考虑最长路怎么求。可以贪心地去求一个当前点能跳到的最近的点，一直跳下去，不难证明一定是最长路。那么我们考虑从左往右贪心地跳的结果以及从右往左贪心地跳的结果。


![](https://cdn.luogu.com.cn/upload/image_hosting/3c1ynbic.png)

首先，红色的部分一定是最长路能经过的，证明显然。现在考虑黑色的部分一定不会被最长路经过。

不妨考虑假设法，若黑色的部分能被最长路经过，则设最长路中间有一段黑色，那么一定会跳过最左和最右的两部分红色，且中间不可能经过别的红点，除非跳过一段黑色。那么无论如何，从黑色部分切换到红色部分一定是不优于原方案的。所以，计算红色部分的长度即可。

红色长度的计算是很 easy 的。直接倍增，存储一个下标和，用从右往左跳的减去从左往右跳的。注意红色部分是闭区间，但是我们直接减算的是左开右闭，所以要加上区间个数个点。时间复杂度 $O((n+q)\log_2n)$。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int NN=2e5+4;
ll s[2][NN][24];
int to[2][NN][24],a[NN];
int main()
{
	int n,k;
	scanf("%d%d",&n,&k);
	for(int i=1;i<=n;i++)
	{
		scanf("%d",&a[i]);
		s[0][i][0]=s[1][i][0]=i;
	}
	for(int i=1;i<=n;i++)
	{
		to[0][i][0]=lower_bound(a+1,a+1+n,a[i]+k)-a;
		to[1][i][0]=upper_bound(a+1,a+1+n,a[i]-k)-a-1;
	}
	to[0][n+1][0]=n+1;
	for(int i=0;i<=1;i++)
		for(int k=1;k<=20;k++)
			for(int j=0;j<=n+1;j++)
			{
				to[i][j][k]=to[i][to[i][j][k-1]][k-1];
				s[i][j][k]=s[i][j][k-1]+s[i][to[i][j][k-1]][k-1];
			}
	int q;
	scanf("%d",&q);
	while(q--)
	{
		int l,r;
		scanf("%d%d",&l,&r);
		int u=l;
		ll res=0;
		for(int i=20;~i;i--)
			if(to[0][u][i]<=r)
			{
				res-=s[0][u][i]-(1<<i);
				u=to[0][u][i];
			}
		res-=u-1;
		u=r;
		for(int i=20;~i;i--)
			if(to[1][u][i]>=l)
			{
				res+=s[1][u][i];
				u=to[1][u][i];
			}
		printf("%lld\n",res+u);
	}
	return 0;
}
```

---

### 题解 3：题解：AT_acl1_d Keep Distances

- 作者：ExoplanetaryMigrate（UID 1424067）
- 发布时间：2026-11-11 22:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/c5f3rlmn

由于我倍增过敏且我模拟赛 T1 写倍增被卡飞了，因此这篇题解不用倍增且能做到 $O(n+q)$。

部分思路来自 GPT 6.1 Sol，保证人类贡献远大于 AI 贡献。

首先考虑一个贪心，每次选距离当前点最近的能选的，先从左到右选 $m$ 个点 $a_1,\dots,a_m$，再从右到左选 $m$ 个点 $b_1,\dots,b_m$，都按下标升序。显然，这样一定是大小最大的。

考虑某个最优方案 $c$，一定有 $a_i \leq c_i \leq b_i$，这是容易用反证法证明的。

因此，对于 $[a_i,b_i]$ 内的所有点都能出现在最优方案中，因此答案为 $b_i-a_i+1$ 之和。使用倍增是容易维护的。

~~好了，愚蠢的单老哥做法到此结束。~~

首先为了方便设 $x_{n+1}=\infty$，用双指针预处理出每个点右边最近可以选的点 $nxt_i$。

考虑将 $i$ 与 $nxt_i$ 连边，形成一棵树，以 $n+1$ 为根，深度为 $0$。那么每个点的深度就是以它开头的后缀最多能选的点数。而且由于本题的性质，深度随下标不增。

考虑将询问离线挂左端点上。这样左端开始的贪心就能很方便地维护。考虑怎么解决 $r$ 的限制。

dfs 到 $l$ 时，用 $s_d$ 记录当前路径上深度为 $d$ 的点（显然是单调递增的）。现在需要求这条链上最后一个下标 $\leq r$ 的点。设 $D=dep_r$，根据贪心肯定要尽量选深度大的点，分讨：

- $s_D \leq r$：就是最后一个能选的点。
- $s_D > r$：超出边界，不能选，只能选 $s_{D+1}$ 作为最后一个能跳到的点。

放个图帮助理解：

:::info[图片]

![](https://cdn.luogu.com.cn/upload/image_hosting/dmu2qrya.webp)

:::

找到链的末端后，再在 dfs 时维护一下路径下标和，就能快速求出 $a_i$ 之和。

对称地，将坐标逆序并取负之后再求一遍 $b_i$ 和即可得到答案。时空复杂度 $O(n+q)$。

[submission](https://atcoder.jp/contests/acl1/submissions/80767523)

---

### 题解 4：题解：AT_acl1_d Keep Distances

- 作者：lw393（UID 1033990）
- 发布时间：2026-10-13 16:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/blo9kh4u

考虑一个贪心，先得到最终序列的长度 $m$。

只求这个显然可以做一个倍增。

然后考虑什么子序列是合法的，哪些位置能出现在这些字序列中。发现，其实就是前面可以跳的次数加上后面可以跳的次数再加一（自己）等于 $m$。

这个时候发现关键性质：

假设从 $l$ 开始贪心的序列是：$l=a_1<a_2<\cdots<a_m<r$；

从 $r$ 反着贪心的序列是：$b_1<b_2<\cdots<b_m=r$。

我们可以知道 $a_i<b_i<a_{i+1}<b_i$，不然 $m$ 就不是最长的序列长度。此时，关注 $[a_i,b_i]$ 内的点，发现中间的点都可以取到，因为取 $x\in[a_i,b_i]$，可以构造出：$a_1,\cdots,a_{i-1},x,b_{i+1},\cdots,b_m$。

所以答案就是 $\sum(b_i-a_i+1)$。

直接倍增求 $\sum b_i$，$\sum a_i$ 即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

void solve() {
	int n, k; cin >> n >> k;
	vector<array<int, 20> > nxt(n + 2), lst(n + 2), snxt(n + 2), slst(n + 2);
	vector<int> a(n + 2);
	for(int i = 1; i <= n; i++) cin >> a[i]; a[n + 1] = 0x3f3f3f3f3f3f3f3f; a[0] = -a[n + 1];
	for(int i = 1, j = 1; i <= n; i++) {
		while(a[j] - a[i] < k) j++;
		nxt[i][0] = j; snxt[i][0] = j;
	}
	for(int i = n, j = n; i >= 1; i--) {
		while(a[i] - a[j] < k) j--;
		lst[i][0] = j; slst[i][0] = j;
	}
	nxt[n + 1][0] = n + 1;
	for(int i = n + 1; i >= 1; i--)
		for(int j = 1; j < 20; j++)
			nxt[i][j] = nxt[nxt[i][j - 1]][j - 1], snxt[i][j] = snxt[i][j - 1] + snxt[nxt[i][j - 1]][j - 1];
	for(int i = 0; i <= n; i++)
		for(int j = 1; j < 20; j++)
			lst[i][j] = lst[lst[i][j - 1]][j - 1], slst[i][j] = slst[i][j - 1] + slst[lst[i][j - 1]][j - 1];
	int q; cin >> q;
	for(int i = 1; i <= q; i++) {
		int l, r; cin >> l >> r;
		int s1 = l, s2 = r, nl = l, nr = r, jmp = 1;
		for(int i = 19; i >= 0; i--)
			if(nxt[nl][i] <= r) s1 += snxt[nl][i], nl = nxt[nl][i], jmp += (1 << i);
		for(int i = 19; i >= 0; i--)
			if(lst[nr][i] >= l) s2 += slst[nr][i], nr = lst[nr][i];
		cout << s2 - s1 + jmp << '\n';
	}
}

signed main() {
	ios::sync_with_stdio(false);
	ios_base::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	// For Problem with file IO
	int t = 1;
	// cin >> t;
	while(t--) {
		solve();
	}
	return 0;
}
```

---

### 题解 5：题解：AT_acl1_d Keep Distances

- 作者：LiaoYF（UID 633466）
- 发布时间：2026-10-14 19:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rkca6dfa

## 做法

可以贪心从左到右，每次跳到最左边的距离 $\geq K$ 的，求出最多选出的数个数。这是因为如果最优解中某一次不跳到最左边的，选出第一次没有跳到最左边的，将其调整为跳到最左边，仍然合法。同时，从最右边开始跳也是对的。

考虑哪些点能成为最优解中的第 $i$ 个点。发现：它是一段区间，可以先找到最靠左的最优解的第 $i$ 个点 $L_i$，从右端点往左跳到刚好比 $L_i$ 大的点 $x$。则 $[L_i,x]$ 都是可以当第 $i$ 个点的。因为这中间的点往后跳所能跳的步数和 $L_i$ 往后跳能跳的步数都是一样的，$x$ 就是恰好使得它往后跳能跳的步数不会减少的点。

于是：相当于从 $L$ 跳得到了一个序列 $L_i$，从 $R$ 跳得到了一个序列 $R_i$，对每个 $L_i$ 找出 $R_i$ 中的后继 $x$，将答案加上 $x-L_i+1$。这是因为 $[L_i,x]$ 这些区间一定不交，假设 $L_{i+1}$ 还是跳到了 $x$ 前面，$x$ 就可以再往左跳一步，矛盾。根据这个还可以发现，每个 $R_i$ 都恰好成为一个 $L_i$ 的后继。

因此答案是 $\sum R_i-\sum L_i + res$，$res$ 就是最多能跳的步数。倍增计算即可。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define ll long long
#define ull unsigned long long
#define pii pair<ll,ll>
#define fi first
#define se second
#define i128 __int128
#define ALL(x) x.begin(),x.end()
#define file(x) freopen(x".in","r",stdin),freopen(x".out","w",stdout)
#ifdef LOCAL
#include "debug.h"
#else
#define debug(...) 42
#endif
using namespace std;
const ll INF=1e18;
const int N=200005;
const int MOD1=1e9+7,MOD2=998244353;
const int MOD=MOD1;
int n,k;
int a[N];
int f1[20][N],g1[20][N];
int f2[20][N],g2[20][N];
int nxt1[N],nxt2[N];//正 反
void solve_(){
    cin>>n>>k;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    int pos=1;
    for(int i=1;i<=n;i++){
        while(pos<=n&&a[pos]-a[i]<k){
            pos++;
        }
        if(pos<=n){
            nxt1[i]=pos;
        }
    }
    pos=n;
    for(int i=n;i>=1;i--){
        while(pos>=1&&a[i]-a[pos]<k){
            pos--;
        }
        if(pos>=1){
            nxt2[i]=pos;
        }
    }
    for(int i=1;i<=n;i++){
        f1[0][i]=g1[0][i]=nxt1[i];
        f2[0][i]=g2[0][i]=nxt2[i];
    }
    for(int t=1;t<20;t++){
        for(int i=1;i<=n;i++){
            f1[t][i]=f1[t-1][f1[t-1][i]];
            g1[t][i]=g1[t-1][i]+g1[t-1][f1[t-1][i]];
            f2[t][i]=f2[t-1][f2[t-1][i]];
            g2[t][i]=g2[t-1][i]+g2[t-1][f2[t-1][i]];
        }
    }
    int q;
    cin>>q;
    while(q--){
        int l,r;
        cin>>l>>r;
        int x=l,y=r;
        int res=1;
        int now=l;
        for(int i=19;i>=0;i--){
            if(f1[i][now]&&f1[i][now]<=r){
                res+=(1<<i);
                x+=g1[i][now];
                now=f1[i][now];
            }
        }
        now=r;
        for(int i=19;i>=0;i--){
            if(f2[i][now]&&f2[i][now]>=l){
                y+=g2[i][now];
                now=f2[i][now];
            }
        }
        cout<<(y-x+res)<<"\n";
    }
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    int testcase,multitest=0;
    if(multitest)cin>>testcase;
    else testcase=1;
    while(testcase--){
        solve_();
    }
    return 0;
}
```

---

### 题解 6：题解：AT_acl1_d Keep Distances

- 作者：心灵震荡（UID 649315）
- 发布时间：2026-10-16 11:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mpuoly1h

考虑从 $l, r$ 开始每次贪心地跳 $\ge k$ 的最小距离，会得到两条交错的链。

![](https://cdn.luogu.com.cn/upload/image_hosting/3jmmvxhf.webp)

首先这两条链肯定是交错的，证明显然。

其次，不难发现题目所求就是这些红段里的点数，也就是 $\sum (p_i - q_i + 1)$。

分别拆出 $\sum p_i$ 和 $\sum q_i$ 就行了，可以倍增简单维护。

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 2e5 + 5;
int n, k, x[N], f[N][21], sf[N][21], g[N][21], sg[N][21], l, r, q;

int main()
{
	ios :: sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> k;
	for(int i = 1; i <= n; i++) cin >> x[i];
	for(int i = 1, j = 1; i <= n; i++)
	{
		while(j <= n && x[j] - x[i] < k) j++;
		if(x[j] - x[i] >= k) f[i][0] = j, sf[i][0] = j;
	}
	for(int i = n, j = n; i >= 1; i--)
	{
		while(j >= 1 && x[i] - x[j] < k) j--;
		if(j >= 1 && x[i] - x[j] >= k) g[i][0] = j, sg[i][0] = j;
	}
	for(int j = 1; j <= 20; j++)
	for(int i = 1; i <= n; i++)
	{
		if(f[i][j - 1])
		{
			sf[i][j] = sf[i][j - 1] + sf[f[i][j - 1]][j - 1];
			f[i][j] = f[f[i][j - 1]][j - 1];
		}
		if(g[i][j - 1])
		{
			sg[i][j] = sg[i][j - 1] + sg[g[i][j - 1]][j - 1];
			g[i][j] = g[g[i][j - 1]][j - 1];
		}
	}
	cin >> q;
	while(q--)
	{
		cin >> l >> r;
		
		int p = l, q = r, s1 = l, s2 = r, cnt = 1;
		
		for(int j = 20; j >= 0; j--)
			if(f[p][j] && f[p][j] <= r) s1 += sf[p][j], p = f[p][j], cnt += (1 << j);
		for(int j = 20; j >= 0; j--)
			if(g[q][j] && g[q][j] >= l) s2 += sg[q][j], q = g[q][j];
		cout << cnt + s2 - s1 << '\n';
	}
	return 0;
}
```

---

### 题解 7：题解：AT_acl1_d Keep Distances

- 作者：xzy_AK_IOI（UID 1183074）
- 发布时间：2026-10-13 15:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yrzjcv7d

难道我真的是区？？！！


模拟赛 T2。

#### 思路分析

发现要求的相当于钦定某一个点一定取是否最优的个数，显然对于一个点，我们往左往右分别重复跳第一个距离 $\ge k$ 的点，算一下个数，容易用倍增优化做到 $\mathcal{O}(nq \log n)$。

考虑刻画可行点的形态，不难发现最左边和最右边的两个点一定最优，进一步的，它们路途中的点也一定最优，画出来图像长这样：


![](https://cdn.luogu.com.cn/upload/image_hosting/0aca6b97.webp)


发现路径一定是交错的，不然的话如果有**真**包含就会发现左右两个点它的前驱/后继可以为中间的两个点。

进一步的，图中绿色区间的点均可以通过向左/有各跳到黑/红色路径上，这样它们也是最优的，而黄色区间的点则不可能跳到绿色节点上，这样它们的方案数一定会少一个。

那么我们只需求出每一个区间长度之和即可，即 $\sum (r-l+1)=\sum r-\sum l+1$，倍增维护即可。

复杂度 $\mathcal{O}((n+q) \log n)$。


#### 完整代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define lli long long
#define db long double
#define ull unsigned long long
#define F(i,k,n) for (int i=k;i<=n;i++)
#define R(i,k,n) for (int i=k;i>=n;i--)
#define pu push_back
#define mpr make_pair
#define lowb(x) (x&(-x))
#define G(x,k,b) (x*k+b)
#define ls(p) (p<<1)
#define rs(p) (p<<1|1)
#define mes(a,b) memset(a,b,sizeof a)
#define ui unsigned int
const int N=3e5+10;
const int M=25;
const int mod=998244353;
const int inf=2e9;
int fl[N][M],fr[N][M];
int nl[N][M],nr[N][M];
int n,k;
int x[N];
int q,ql,qr;
signed main(){
	freopen("distance.in","r",stdin);
	freopen("distance.out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>k;
	F(i,1,n) cin>>x[i];
	x[0]=-inf,x[n+1]=inf;
	F(i,0,N-1) F(j,0,20) fr[i][j]=n+2;
	F(i,1,n){
		int l=-1,r=n+2,mid;
		while (l+1!=r){
			mid=(l+r)>>1;
			if (x[i]-x[mid]<k) r=mid;
			else l=mid;
		}
		fl[i][0]=l;
		nl[i][0]=i;
		l=-1,r=n+2,mid;
		while (l+1!=r){
			mid=(l+r)>>1;
			if (x[mid]-x[i]<k) l=mid;
			else r=mid;
		}
		fr[i][0]=r;
//		cout<<r<<'\n';
		nr[i][0]=i-1;
	}
	F(i,1,20){
		F(j,1,n){
			fl[j][i]=fl[fl[j][i-1]][i-1];
			fr[j][i]=fr[fr[j][i-1]][i-1];
			nl[j][i]=nl[j][i-1]+nl[fl[j][i-1]][i-1];
			nr[j][i]=nr[j][i-1]+nr[fr[j][i-1]][i-1];
		}
	}
	cin>>q;
	while (q--){
		cin>>ql>>qr;
		int ans=0;
		int x=ql;
		R(i,20,0){
			if (fr[x][i]<=qr) ans-=nr[x][i],x=fr[x][i];
		}
		ans-=(x-1); 
		x=qr;
		R(i,20,0){
			if (fl[x][i]>=ql) ans+=nl[x][i],x=fl[x][i];
		}
		ans+=x;
		cout<<ans<<'\n';
	}
	return 0;
}
```

---

