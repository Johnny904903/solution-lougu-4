# CF38H The Great Marathon

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 图论, 离散化, 最短路, Floyd 算法
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF38H

## 题目描述

- 在一个 $n$ 个点，$m$ 条边的无向连通图（有边权）上，有 $n$ 个运动员参加马拉松。
- 第 $i$ 个运动员起点为 $i$ 号点，每个运动员有自己的终点，终点可以为起点外的任何一点，多个运动员可以对应同一个终点。
- 每个运动员走最短路径抵达终点，用时为途径边权和。计算排名时，用时短的靠前；用时一样则起点编号小的靠前。
- 选择两个数 $g\in [g_1,g_2]，s\in [s_1,s_2]$。取第 $1$ 到第 $g$ 名为金牌，第 $g+1$ 到第 $g+s$ 名为银牌，其余为铜牌。
- 求一共有多少种不同的奖牌分配方案。两个方案不同当且仅当至少有一人获得的奖牌不同。保证答案在 $64$ 位有符号整数的范围内。

## 输入格式

第一行两个整数 $n$ 和 $m$。$(3\le n\le 50, n-1\le m\le 1000)$

接下来 $m$ 行，每行三个整数 $u,v,c$，表示 $u$ 和 $v$ 间有条长度 $c$ 的无向边。无重边、自环。$(1\le u,v\le n,u\neq v,1\le c\le 1000)$

最后一行四个整数 $g_1,g_2,s_1,s_2$。$(1\le g_1\le g_2,1\le s_1\le s_2, g_2+s_2<n)$

## 输出格式

一行一个整数，表示方案数。

## 样例

### 样例输入 #1

```text
3 2
1 2 1
2 3 1
1 1 1 1
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
4 5
1 2 2
2 3 1
3 4 2
4 1 2
1 3 3
1 2 1 1
```

### 样例输出 #2

```text
19
```

### 样例输入 #3

```text
3 3
1 2 2
2 3 1
3 1 2
1 1 1 1
```

### 样例输出 #3

```text
4
```

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：CF38H 题解

- 作者：liangbowen（UID 367488）
- 发布时间：2023-09-22 12:04
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/x0wt0moe

[problem](https://www.luogu.com.cn/problem/CF38H) & [blog](https://www.cnblogs.com/liangbowen/p/17722018.html)。

远古场翻到的一个不错的题，提供一个好想很多的做法。

---

求出任意两点的路径**在全部路径中是第几个**。然后随便找两个人，钦定他们是 Au 吊车尾与 Cu Rank1。这样子就可以直接求出全部人可以是否可以拿 Au Ag Cu 了。

然后就是傻子 DP 了，往状态里塞 Au 与 Ag 的人数，转移随便转移，方案数即 $\sum\limits_{g1\le i\le g2, s1 \le j\le s2} dp_{n,i,j}$。答案即全部方案数的和。

[code](https://codeforces.com/contest/38/submission/224554197)，时间复杂度 $O(n^5)$ 但常数比较小的。

---

### 题解 2：CF38H 解题报告（杂题选做）

- 作者：Hoks（UID 551100）
- 发布时间：2024-11-11 17:07
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/c13iuu5b

## 前言
CF 远古好题。

摘自 [杂题选做](https://www.luogu.com.cn/training/597433)。
## 思路分析
$n$ 这么小，不妨想的暴力一点。

既然跑步走的是最短路，那么我们直接给最短路搞出来就行了。

接着我们发现计算方案时运动员跑到哪个点是**不重要**的。

**这并不会区分方案。**

也就是最短路的长度的具体值是不重要的，我们只关心一个**偏序**的问题。

那如果说我们要**尝试**给一个运动员金牌，直接拉到极限让他跑他**可能的最短的路程**就行了。

也就是对于运动员 $i$，他可能跑的路程最小/大值若是 $l_i,r_i$ 的话，如果我们要尝试给他金牌，那么就直接让他跑 $l_i$ 的距离即可，如果这都不行就说明他不可能拿金牌了。

类似的铜牌我们可以这样处理。

通过这样的思考，我们考虑直接钦定金牌线和银牌线来做。

这样的话我们就限定住了左右的两个端点，设这两个端点为 $L,R$，那么对于 $l_i<L$ 的人就能拿金牌，$r_i>R$ 的人就能拿铜牌。

这个时候我们还要判断一下一个人能不能拿银牌，也就是他能不能跑的距离 $x\in(L,R)$。

这个也是好处理的，我们找到这个人能跑的 $\min(x),x>L$ 即可。

如果 $x<R$，那么就是他可以拿银牌。

这个时候记得特判一下，我们钦定的两个人是只能拿固定的牌的。

然后注意到题目里说两个人如果距离相同，比起始点。

这个也是好处理的，我们直接给距离乘 $n$ 再加上起始点编号就可以对比了，本质而言，这种 trick 就是在状压。

最后考虑怎么数数，$f_{i,j,k}$ 表示前 $i$ 个人 $j$ 个金牌，$k$ 的银牌的方案数，根据上面的是否能转移转一下，最后直接遍历可能的金牌/银牌数量加就行了。
## 代码

```cpp
#include<bits/stdc++.h>
#define ls (p<<1)
#define rs (ls|1)
#define mid ((l+r)>>1)
#define int long long
using namespace std;
const int N=50+10,V=1e6,M=35,INF=1e9+10,mod=1e9+7;
int n,m,ans,l1,l2,r1,r2,mx[N],mn[N],md[N],d[N][N],f[N][N][N];
namespace Fast_IO
{
	static char buf[1000000],*paa=buf,*pd=buf,out[10000000];int length=0;
	#define getchar() paa==pd&&(pd=(paa=buf)+fread(buf,1,1000000,stdin),paa==pd)?EOF:*paa++
	inline int read()
	{
		int x(0),t(1);char fc(getchar());
		while(!isdigit(fc)){if(fc=='-') t=-1;fc=getchar();}
		while(isdigit(fc)) x=(x<<1)+(x<<3)+(fc^48),fc=getchar();
		return x*t;
	}
	inline void flush(){fwrite(out,1,length,stdout);length=0;}
	inline void put(char c){if(length==9999999) flush();out[length++]=c;}
	inline void put(string s){for(char c:s) put(c);}
	inline void print(int x)
	{
		if(x<0) put('-'),x=-x;
		if(x>9) print(x/10);
		put(x%10+'0');
	}
	inline bool chk(char c) { return !(c>='a'&&c<='z'||c>='A'&&c<='Z'||c>='0'&&c<='9'); }
	inline bool ck(char c) { return c!='\n'&&c!='\r'&&c!=-1&&c!=' '; }
	inline void rd(char s[],int&n)
	{
		s[++n]=getchar();
		while(chk(s[n])) s[n]=getchar();
		while(ck(s[n])) s[++n]=getchar();
		n--;
	}
}
using namespace Fast_IO;
inline void calc(int l,int r)
{
	memset(f,0,sizeof f);f[0][0][0]=1;
	for(int i=1;i<=n;i++)
	{
		int g=0,s=0,b=0;
		if(mn[i]==l) g=1;
		else if(md[i]==r) s=1;
		else
		{
			if(mn[i]<l) g=1;
			if(md[i]<r) s=1;
			if(mx[i]>r) b=1;
		}
		for(int j=0;j<=i;j++)
			for(int k=0;j+k<=i;k++)
			{
				if(j&&g) f[i][j][k]+=f[i-1][j-1][k];
				if(k&&s) f[i][j][k]+=f[i-1][j][k-1];
				if(b) f[i][j][k]+=f[i-1][j][k];
			}
	}for(int i=l1;i<=r1;i++) for(int j=l2;j<=r2;j++) ans+=f[n][i][j];
}
inline void solve()
{
	n=read();m=read(),memset(d,0x3f,sizeof d);for(int k=1;k<=n;k++) d[k][k]=0;
	for(int i=1,u,v,w;i<=m;i++) u=read(),v=read(),w=read(),d[v][u]=d[u][v]=min(d[u][v],w);
	l1=read();r1=read(),l2=read(),r2=read();
	for(int k=1;k<=n;k++) for(int i=1;i<=n;i++) for(int j=1;j<=n;j++)
		d[i][j]=min(d[i][j],d[i][k]+d[k][j]);memset(mn,0x3f,sizeof mn);
	for(int i=1;i<=n;i++) for(int j=1;j<=n;j++) d[i][j]=d[i][j]*n+i-1;
	for(int i=1;i<=n;i++) for(int j=1;j<=n;j++) if(i!=j) mn[i]=min(mn[i],d[i][j]),mx[i]=max(mx[i],d[i][j]);
	for(int i=1;i<=n;i++)
	{
		memset(md,0x3f,sizeof md);
		for(int j=1;j<=n;j++) if(i!=j)
			for(int k=1;k<=n;k++) if(k!=j&&d[j][k]>mn[i])
				md[j]=min(md[j],d[j][k]);
		for(int j=1;j<=n;j++) if(j!=i) calc(mn[i],md[j]);
	}print(ans);
}
signed main()
{
	int T=1;
	// T=read();
	while(T--) solve();
	genshin:;flush();return 0;
}
```

---

### 题解 3：CF38H The Great Marathon 题解

- 作者：mzgwty（UID 79075）
- 发布时间：2021-10-26 18:03
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/wbg43bay

题目挺有趣的

首先我们跑一遍 Floyd，求出任意两点间最短路，然后我们记 $l_i=\min\limits_{j\ne i} dis_{i,j}$,$r_i=\max\limits_{j\ne i}dis_{i,j}$

我们可以知道，一个人如果拿了 Au，那么我们可以强制让他的耗时变成 $l_i$，如果他拿了 Cu，那么我们可以强制让他的耗时变成 $r_i$

这样一来，我们就可以 $O(n^2)$ 枚举 Au 线的下界和 Cu 线的上界了

接着我们跑一遍 DP，记 $f_{i,j,k}$ 为前 $i$ 个人中已经有 $j$ 个人拿 Au， $k$ 个人拿 Ag 的方案数，转移时看看这个人能否拿 Au,Ag,Cu，进行转移即可

但这样还不够，这样计算的时候会出现没人刚好是 Au 线或者 Cu 线，所以我们还需要容斥一下，形式上就像二维前缀和转移那样，结果为 $calc(a,c)-calc(a-1,c)-calc(a,c+1)+calc(a-1,c+1)$

另外，题目中说如果时间相同按编号排，我们把 $dis_{i,j}$ 赋成 $dis_{i,j}\times n+i$ 即可

```cpp
inline ll C(ll G,ll B,ll L,ll R) {
	memset(f,0,sizeof(f));
	f[0][0][0]=1;
	for(int i=1;i<=n;++i) {
		bool g=0,s=0,b=0;
		for(int j=1;j<=n;++j)
			if(i!=j&&dis[i][j]!=INF) {
				if(dis[i][j]<=G) g=1;
				if(dis[i][j]>=B) b=1;
				if(dis[i][j]>L&&dis[i][j]<R) s=1;
			}
		for(int j=0;j<=n;++j)
			for(int k=0;j+k<=n;++k)
				if(f[i-1][j][k]) {
					if(g) f[i][j+1][k]+=f[i-1][j][k];
					if(s) f[i][j][k+1]+=f[i-1][j][k];
					if(b) f[i][j][k]+=f[i-1][j][k];
				}
	}
	ll ans=0;
	for(int i=g1;i<=g2;++i)
		for(int j=s1;j<=s2;++j)
			ans+=f[n][i][j];
	return ans;
}

inline ll calc(ll G,ll B) {
	return C(G,B,G,B)-C(G-1,B,G,B)-C(G,B+1,G,B)+C(G-1,B+1,G,B);
}
```

---

### 题解 4：CF38H 题解

- 作者：albertting（UID 1024213）
- 发布时间：2026-09-07 21:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g17ruqlc

写了一个世纪的题目，好好写篇题解总结一下！

### 思考

首先我们显然需要 Floyd 一下求出所有点对间最短路，不说了。

最开始我的想法是枚举 Au bottom 和 Cu top 两个线。

枚举这两条线之后，我们可以进行 dp，对于每个人求出它是否有可能 Au/Ag/Cu 然后进行转移，转移方程式包含当前总人数，Au 数量和 Cu 数量。可以发现这个东西**在这两条线的情况下**是不重的，最后把合法的 Au 数量和 Cu 数量区间里面的 dp 值加一下统计就行了。

但是这有一个很坏的事情，一是复杂度来到惊人的 $O(n^7)$，二是很明显线不同会有重复情况而**我们及其难以去重**。

怎么办呢？

直接定线是不可能了，但是我们可以枚举 Au bottom 和 Cu top 两个人啊！

这样复杂度就可以降到 $O(n^5)$，能过。

具体怎么处理呢？

我们首先定下来这两个人一定是 Au/Cu，dp 转移要注意。

其次知道人不知道线肯定不行啊！要不然何以 dp？

观察一下发现，以 Au 为例，Au bottom 直接取这个人能够达到的路径长度最小值即可！

为什么呢？

分类讨论一下：

1. 降低线不造成 Ag 反超：这个显然是对的；
2. 降低线造成 Ag 反超。

Ag 反超？原 Au bottom 岂不是掉到 Ag？显然和我们之前的描述是不符的，也没有算不对的顾虑。

Cu bottom 也是一样的逻辑。于是我们就可以愉快通过了。

哦对了要离散化一下因为同距离编号小的在前！

### [Code](https://codeforces.com/contest/38/submission/389751076)

```cpp
// Author: albertting
// Time: 2026/09/07 20:34:34
#include <bits/stdc++.h>
#define __Made return
#define in 0
#define China__ ;
#define ll long long
#define ld long double
#define lll __int128
#define pb push_back
#define eb emplace_back
#define uset unordered_set
#define umap unordered_map
using namespace std;


int main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0), clog.tie(0);

    int n, m;
    cin >> n >> m;
    vector<vector<int> > dis(n + 2, vector<int>(n + 2, 1e7));
    for(int i = 1; i <= m; i++) {
        int u, v, w;
        cin >> u >> v >> w;
        dis[u][v] = dis[v][u] = w;
    }
    for(int i = 1; i <= n; i++) dis[i][i] = 0;
    for(int k = 1; k <= n; k++)
        for(int i = 1; i <= n; i++)
            for(int j = 1; j <= n; j++)
                if(dis[i][j] > dis[i][k] + dis[k][j])
                    dis[j][i] = dis[i][j] = dis[i][k] + dis[k][j];

    vector<pair<int, int> > ord;
    ord.reserve(n * n);
    for(int i = 1; i <= n; i++)
        for(int j = 1; j <= n; j++)
            ord.eb(dis[i][j], i);
    sort(ord.begin(), ord.end());
    ord.erase(unique(ord.begin(), ord.end()), ord.end());
    for(int i = 1; i <= n; i++)
        for(int j = 1; j <= n; j++)
            dis[i][j] = lower_bound(ord.begin(), ord.end(), pair<int, int>{dis[i][j], i}) - ord.begin();
    
    vector<int> mn(n + 2, 1e7), mx(n + 2);
    for(int i = 1; i <= n; i++) {
        for(int j = 1; j <= n; j++) {
            if(i == j) continue;
            mn[i] = min(mn[i], dis[i][j]);
            mx[i] = max(mx[i], dis[i][j]);
        }
    }
    int g1, g2, s1, s2;
    cin >> g1 >> g2 >> s1 >> s2;
    vector<vector<vector<ll> > > dp(n + 2, vector<vector<ll> >(n + 2, vector<ll>(n + 2, 0)));
    ll ans = 0;
    for(int Au = 1; Au <= n; Au++) {
        for(int Cu = 1; Cu <= n; Cu++) {
            if(Au == Cu) continue;
            int AuLine = mn[Au];
            int CuLine = mx[Cu];
            clog << Au << ' ' << Cu << ' ' << AuLine << ' ' << CuLine << '\n';
            if(AuLine >= CuLine) continue;
            dp[0][0][0] = 1;
            for(int i = 1; i <= n; i++) {
                bool AuAble = 0, AgAble = 0, CuAble = 0;
                if(i == Au) AuAble = 1;
                else if(i == Cu) CuAble = 1;
                else for(int j = 1; j <= n; j++) {
                    if(i == j) continue;
                    if(dis[i][j] <= AuLine) AuAble = 1;
                    else if(dis[i][j] >= CuLine) CuAble = 1;
                    else AgAble = 1;
                }
                for(int j = 0; j <= i; j++) {
                    for(int k = 0; k <= i - j; k++) {
                        if(AuAble && j) dp[i][j][k] += dp[i - 1][j - 1][k];
                        if(AgAble) dp[i][j][k] += dp[i - 1][j][k];
                        if(CuAble && k) dp[i][j][k] += dp[i - 1][j][k - 1];
                    }
                }
            }
            ll sum = 0;
            for(int g = g1; g <= g2; g++) {
                for(int b = 0; b <= n; b++) {
                    int s = n - g - b;
                    if(s1 <= s && s <= s2) sum += dp[n][g][b];
                }
            }
            ans += sum;
            for(int i = 0; i <= n; i++)
                for(int j = 0; j <= n; j++)
                    ranges::fill(dp[i][j], 0);
        }
    }
    cout << ans;
    
    __Made in China__
}

```

---

### 题解 5：题解：CF38H The Great Marathon

- 作者：Lyx8058（UID 1135241）
- 发布时间：2026-04-29 16:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z8az913i

### 题目链接

[The Great Marathon](https://www.luogu.com.cn/problem/CF38H)

### 思路

处理每个点可以取得的成绩，然后通过合适手段使其两两不同。

考虑枚举金牌倒一和铜牌第一，现在的问题是怎么不重不漏地计算所有方案。

可知两个分界线将所有人成绩划分成三段，不同的方案是某一方案通过改变某些选手的成绩将其脱离原来的奖牌分段。

那么枚举的金牌倒一分界线需要取其最佳成绩，铜牌倒一分数线需要取其最劣成绩。

考虑如何证明：

> 极值点的定义是在一方案分配为 $(G, S, B)$ 的集合里面，需要保证其三集合里任意一个集合元素顺序不能发生互换。新方案产生会伴随新分界点产生，故只需要考虑重复情况即可。
>
> 为了防止方案重复，我们让方案里的每一位金牌选手都跑最快的成绩，每一位铜牌选手都跑最慢的成绩，这样银牌选手的区间显然是最大的。
>
> 这样的分配方案中，每一次金牌选手中都会产生最慢的最快成绩，铜牌选手中都会产生最快的最慢成绩，因此不会重复。而这两项就是我们的分界线。
>
> 漏选问题：和上面简述的差不多。假如某一情况为 `B C`（`B`、`C` 均为人物编号），表示铜牌的录取，从前到后顺次排名。如果产生了一个 `C B` 的铜牌录取，那么方案重复，如上考虑。如果产生了一个 `C` 的铜牌，而 `B` 去了银牌/金牌，那么肯定代表 `C` 的最劣成绩劣于 `B` 的某一成绩，方案不会漏选，而是会枚举 `B` 的分布情况。

证毕。

接下来考虑分界线后的某一人能否达到金银铜：

:::success[约定]
接下来以 $l$ 表示金牌最后一名的最优成绩，$r$ 表示铜牌第一名的最劣成绩。

以 $x$ 表示以 $i$ 为起点的某一可能达到的成绩。
:::

考虑枚举起点后枚举所有 $x$。

- 金：需要满足 $x < l$。

- 银：满足 $l < x < r$。

- 铜：满足 $x > r$。

随后定义 $f_{i, j, k}$ 表示前 $i$ 个人获得了 $j$ 枚金牌，$k$ 枚银牌的方案数。暴力转移即可。答案为 $\sum_{g_1\leq g \leq g_2, s_1\leq s \leq s_2}{f_{n, g, s}}$。

总复杂度为 $O(n ^ 5)$，常数比较小。

### 代码

```cpp
#include <bits/stdc++.h>

#define int long long
using namespace std;
const int N = 55;
int n, m;
int dis[N][N];
int g1, g2, s1, s2;
int f[N][N][N];
int ans = 0;
int inf;
signed main() {
    ios ::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    memset(dis, 0x3f, sizeof(dis));
    inf = dis[0][0];
    for (int i = 1; i <= n; i++) dis[i][i] = 0;
    for (int i = 1; i <= m; i++) {
        int u, v, c;
        cin >> u >> v >> c;
        dis[u][v] = dis[v][u] = min(c, dis[v][u]);
    }
    cin >> g1 >> g2 >> s1 >> s2;
    for (int k = 1; k <= n; k++) {
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j]);
            }
        }
    }
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) {
            if (i == j)
                continue;
            if (dis[i][j] < inf) {
                dis[i][j] = dis[i][j] * 1000 + i;
            }
        }
    }
    for (int g = 1; g <= n; g++) {
        for (int b = 1; b <= n; b++) {
            if (g == b) continue;
            int l = LLONG_MAX, r = 0;
            for (int i = 1; i <= n; i++) {
                if (i != g)
                    l = min(l, dis[g][i]);
                if (i != b && dis[b][i] < inf)
                    r = max(r, dis[b][i]);
            }
            if (l >= r)
                continue;
            memset(f, 0, sizeof(f));
            f[0][0][0] = 1;
            for (int i = 1; i <= n; i++) {
                bool G = false, S = false, B = false;
                for (int j = 1; j <= n; j++) {
                    if (i == j)
                        continue;
                    if (i == g) {
                        G = true;
                        break;
                    }
                    if (i == b) {
                        B = true;
                        break;
                    }
                    if (dis[i][j] < l) {
                        G = true;
                    } else if (dis[i][j] > r) {
                        B = true;
					} else {
                        S = true;
					}
                }
                for (int j = 0; j <= i; j++) {
                    for (int k = 0; k + j <= i; k++) {
                    	if (!f[i - 1][j][k]) continue;
                        if (G)
                            f[i][j + 1][k] += f[i - 1][j][k];
                        if (S)
                            f[i][j][k + 1] += f[i - 1][j][k];
                        if (B)
                            f[i][j][k] += f[i - 1][j][k];
                    }
                }
            }
            for (int x = g1; x <= g2; x++) {
                for (int y = s1; y <= s2; y++) {
                    ans += f[n][x][y];
                }
            }
        }
    }
    cout << ans << '\n';
    return 0;
}
```

---

### 题解 6：题解：CF38H The Great Marathon

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-11-15 10:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tenlxy0a

先跑 Floyd 求出最短路，然后考虑钦定两个人的成绩，表示他们分别是金牌最后一名和铜牌第一名。

注意到拿金牌一定是拿最优成绩，拿铜牌一定是拿最坏成绩，所以这里枚举量是 $\mathcal O(n^2)$ 的。

然后有了分数线之后可以知道每个人可以拿什么牌子，直接 DP 一下。设 $f_{i,j,k}$ 表示前 $i$ 个人拿了 $j$ 个金牌和 $k$ 个银牌的方案数，直接转移就是 $\mathcal O(n^3)$ 的。

复杂度 $\mathcal O(n^5)$ 但是常数不大可以通过。

---

### 题解 7：CF38H The Great Marathon 题解

- 作者：Reunite（UID 377760）
- 发布时间：2024-02-09 19:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k9985d7n

怎么说呢，还是一下子对 $n=50$ 这种范围不够敏感。

## 一
---

注意到我们只在乎金银铜的获得情况，而不关心具体的路径长度，因此我们可以考虑钦定两个人，使其为金牌最低线和铜牌最高线。我们**钦定**这两个人的用时为：

$$mn\_time_{u}=\min_{w \neq u}dis_{u,w}$$

$$mx\_time_{v}=\min_{w \neq v}dis_{v,w}$$

考虑为什么这样是对的。我们纵观所有的得牌情况，以金牌线为例，如果有一个人能取得的 $mn\_time$ 要比钦定的大，但他拿了金牌，看似不合法，但我们只是在这种情况下没有计入，在钦定他自己作为金牌线时则能够计入，因此是不重不漏的。

---
## 二
---

剩下的就简单了，钦定完分数线后，预处理每个人是否能获得金牌、银牌、铜牌。暴力设 $f_{i,j,k}$ 表示前 $i$ 个人，获得了 $j$ 枚金牌，$k$ 枚银牌，转移是朴素的。

总时间复杂度为 $O(n^5)$，带上 $\frac{1}{8}$ 的常数，所以很稳。代码就不放了。

---

### 题解 8：题解：CF38H The Great Marathon

- 作者：ax_by_c（UID 622711）
- 发布时间：2025-11-14 14:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/v3d9j5fn

先求出距离直接变成每个人选一个数，不难让所有数互不相同。

考虑判断一个分牌方案是否可行，让金牌选手全部选最小数，铜牌选手全部选最大数，那么只要银牌选手都能选在金牌线和铜牌线之间的数。

直接枚举金牌线和铜牌线，那么每个人能选的牌是确定的，背包即可，时间复杂度 $O(n^5)$。

:::success[点击查看参考代码]
```cpp
#include<bits/stdc++.h>
#define TIME chrono::duration_cast<chrono::milliseconds>(chrono::high_resolution_clock::now().time_since_epoch()).count()
#define rep(i,l,r) for(int i=(l);i<=(r);i++)
#define per(i,r,l) for(int i=(r);i>=(l);i--)
using namespace std;
namespace ax_by_c{
typedef long long ll;
constexpr int intinf=1e9;
constexpr int N=55;
int n,m,dis[N][N],mn[N],mx[N],l1,r1,l2,r2;ll f[2][N][N];
void main(){
    scanf("%d%d",&n,&m);rep(i,1,n)rep(j,1,n)dis[i][j]=((i==j)?(0):(intinf));
    rep(_,1,m){int u,v,w;scanf("%d%d%d",&u,&v,&w),w*=n,dis[u][v]=min(dis[u][v],w),dis[v][u]=min(dis[v][u],w);}
    rep(k,1,n)rep(i,1,n)rep(j,1,n)dis[i][j]=min(dis[i][j],dis[i][k]+dis[k][j]);
    rep(i,1,n){mn[i]=intinf,mx[i]=0;rep(j,1,n)if(i!=j)dis[i][j]+=i,mn[i]=min(mn[i],dis[i][j]),mx[i]=max(mx[i],dis[i][j]);}
    scanf("%d%d%d%d",&l1,&r1,&l2,&r2);
    ll ans=0;
    rep(x,1,n)rep(y,1,n){
        rep(p,0,n)rep(q,0,n)f[0][p][q]=0;f[0][0][0]=1;
        rep(i,1,n){
            rep(p,0,n)rep(q,0,n)f[i&1][p][q]=0;
            if((i==x||mn[i]<mn[x])&&i!=y)rep(p,0,n)rep(q,0,n)f[i&1][p+1][q]+=f[(i-1)&1][p][q];
            if((i==y||mx[i]>mx[y])&&i!=x)rep(p,0,n)rep(q,0,n)f[i&1][p][q+1]+=f[(i-1)&1][p][q];
            bool F=0;rep(j,1,n)if(i!=j)if(mn[x]<dis[i][j]&&dis[i][j]<mx[y])F=1;
            if(F&&i!=x&&i!=y)rep(p,0,n)rep(q,0,n)f[i&1][p][q]+=f[(i-1)&1][p][q];
        }
        rep(p,l1,r1)rep(q,l2,r2)ans+=f[n&1][p][n-p-q];
    }
    printf("%lld\n",ans);
}
}
int main(){
    auto ST=TIME;
    ax_by_c::main();
    auto ED=TIME;
    cerr<<"\nTIME:"<<ED-ST<<'\n';
    return 0;
}
/*
g++ -O2 -std=c++14 -static -Wall -Wextra "-Wl,--stack=256000000" A.cpp -o A.exe
A.exe
*/
```
:::

---

