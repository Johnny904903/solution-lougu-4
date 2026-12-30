# CF38E Let's Go Rolling!

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF38E

## 题目描述

在一条从左到右延伸的数轴上，$n$ 个弹珠位于坐标 $x_{1}, x_{2}, ..., x_{n}$ 上。我们假设弹珠的体积无限小，即在本题中每个弹珠都被视作质点。你可以在其中一些弹珠上插针，第 $i$ 个弹珠插针的花费为 $c_{i}$，$c_{i}$ 可能为负数。当你完成选择并插好针后，弹珠会按照如下规则向左滚动：若弹珠上插了针，则该弹珠不动；否则该弹珠一直向左滚动，直到遇到最近的一个有针的弹珠并停在那里。如果左侧没有任何有针的弹珠，则该弹珠会滚到左无穷远，这会导致你需要支付无穷大的罚款。如果没有弹珠滚向无穷远，则罚金包括两部分：

- 所有插针弹珠的花费之和；
- 每个弹珠移动距离的总和，即每个弹珠初始位置和最终位置之差的绝对值之和。

你的任务是选择在某些弹珠上插针，使得你需要支付的罚金尽可能小。

## 输入格式

第一行包含一个整数 $n$（$1 \leq n \leq 3000$），表示弹珠的数量。接下来的 $n$ 行中，每一行包含两个整数 $x_{i}$ 和 $c_{i}$（$-10^{9} \leq x_{i}, c_{i} \leq 10^{9}$），分别表示第 $i$ 个弹珠的位置和在其上插针的花费。每组数据之间用空格隔开。每个描述单独一行。任意两个弹珠不会处于相同的位置。

## 输出格式

输出一个整数，表示你需要支付的最小罚金。

## 样例

### 样例输入 #1

```text
3
2 3
3 4
1 2
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
4
1 7
3 1
5 10
6 1
```

### 样例输出 #2

```text
11
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：CF38E Let's Go Rolling!

- 作者：LIUYIFAN5（UID 1055807）
- 发布时间：2025-12-02 09:15
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/iobhwth2

### 题意

有 $n$ 个弹珠，对于第 $i$ 个弹珠，有两种选择：

1. 定住，花费 $c_i$。
2. 不定，花费为这个弹珠到**左侧第一个定住弹珠**的距离，设这个左侧第一个定住弹珠为 $j$，即花费为 $x_i-x_j$。

### 思路

一眼线性 dp。

考虑分类讨论每一个弹珠定住或是不定住的情况，这里我定义了两个 dp 数组。

定义 $dp_{i,j}$ 为第 $i$ 个弹珠（不定住），上一个定住的弹珠位置在 $j$ 的最小花费，$f_{i}$ 表示第 $i$ 个弹珠定住的最小花费。

这个定义想到是不难的，转移式子也不难想。

~~可以先尝试自己写写看再看代码。~~

### 做法

$dp_{i,j}= \min (dp_{i,j},f_{j}+\sum_{k=j+1}^{i} (x_k-x_j))$。

$f_{i} = \begin{cases}
\min (f_{i},f_{j}+c_i) & j=i-1 \\
\min (f_{i},dp_{i-1,j}+c_i) & 1 \le j <i-1 \\
\end{cases}$

这样做是 $O(n^3)$ 的，考虑优化：很简单 上面这段 $\sum_{k=j+1}^{i} (x_k-x_j)$ 前缀和拆掉即可。

不妨令 $s_i$ 表示 $\sum_{k=1}^{i} x_i$。

则 $dp_{i,j}= \min(dp_{i,j},f_{j}+(s_i-s_j)-x_j \times (i-j))$。

### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,dp[3005][3005],f[3005],s[3005],ans=1e18;
struct node{
	int x,c;
}a[3005];
bool cmp(node p,node q){
	return p.x<q.x;
}
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i].x>>a[i].c; 
	sort(a+1,a+n+1,cmp);
	for(int i=1;i<=n;i++)s[i]=s[i-1]+a[i].x;
	memset(dp,0x3f,sizeof(dp));
	memset(f,0x3f,sizeof(f)); 
	f[1]=a[1].c; 
	dp[1][1]=a[1].c;
	for(int i=2;i<=n;i++){
		for(int j=1;j<i;j++){
			dp[i][j]=min(dp[i][j],f[j]+(s[i]-s[j])-a[j].x*(i-j));
//			cout<<i<<" "<<j<<" "<<dp[i][j]<<endl;
			if(j==i-1)f[i]=min(f[i],f[j]+a[i].c);
			else f[i]=min(f[i],dp[i-1][j]+a[i].c); 
		}
		//cout<<f[i]<<" ";
	}
	for(int i=1;i<n;i++){
		ans=min(ans,dp[n][i]);
	}
	cout<<min(ans,f[n]);
}
```

---

### 题解 2：题解 CF38E 【Let's Go Rolling!】

- 作者：基地A_I（UID 147511）
- 发布时间：2019-10-27 10:16
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/uxyeu8tg

## 前言

这题还是有点意思的。

**题意**： 给你 $n$ （$n<=3000$）  个弹珠，它们位于数轴上。给你弹珠的坐标 $x_i$ 在弹珠 $i$ 上面花费 $C_i$ 的钱 可以使弹珠在原地不动 ($-10^9<=x_i,C_i<=10^9$)，游戏开始时，所有的弹珠向左滚动，直到碰到定在原地不动的弹珠，其花费是其滚动的距离。总花费=开始前的花费+弹珠滚动的花费，问最小的花费是多少

## 题解

首先划分出阶段,，我们可以先将弹珠排序，前 $i$ 个弹珠，最后一个固定的弹珠是 $j$ $(j<i)$

$=>$ 设 $f_{i,j}$ 表示 前 $i$ 个弹珠，最后一个固定的弹珠是 $j$ $(j<i)$ 的最小花费

可以这样想，当最后一个定点 $j$ 在 $i$ 时，是不是就要在 $i$ 的前面找到一个最小的定点继承 所以要找 $1<=k<i$ 中 $f_{i-1,k}$ 最小的这个点，然后加上定 $i$ 点的花费 

而当最后一个定点 $j$ 不在 $i$ 时 只要在 $f_{i-1,j}$ 的基础上加上点 $i$ 到点 $j$ 的距离  
 
转移：

- $f_{i,j}=\min\{f_{i-1,k}\} + C_i (i==j)$

- $f_{i,j}=f_{i-1,j}+x_i-x_j (j<i)$

Code

```cpp
// int下INF=0x3f3f3f3f
// long long 下 INF=1e19 
#include<algorithm>
#include<iostream>
#include<cstdio>
#include<cmath>
#define int long long
#define INF 1e19
using namespace std;
inline int read() {
	int x=0,f=1; char ch=getchar();
	while(ch<'0' || ch>'9') { if(ch=='-') f=-1; ch=getchar(); }
	while(ch>='0'&&ch<='9') { x=(x<<3)+(x<<1)+(ch^48); ch=getchar(); }
	return x * f;
}
const int N = 3007;
int n;
int f[N][N];
struct Marbles {	//弹珠 
	int x,c;
}a[N];
bool cmp(Marbles x,Marbles y) {
	return x.x < y.x;
}
signed main()
{
	n = read();
	for(int i=1;i<=n;++i)
		a[i].x = read(), a[i].c = read();
	sort(a+1, a+1+n, cmp);
	int minn;
	f[1][1] = a[1].c;
	for(int i=2;i<=n;++i) {
		minn = INF;
		for(int j=1;j<i;++j) {
			f[i][j] = f[i-1][j] + a[i].x - a[j].x;
			minn = min(minn, f[i-1][j]);
		}
		f[i][i] = minn + a[i].c;
	}
	int ans = INF;
	for(int i=1;i<=n;++i)
		ans = min(ans, f[n][i]);
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 3：题解：CF38E Let's Go Rolling!

- 作者：Youchenrui（UID 1067721）
- 发布时间：2025-10-16 14:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tadv9wrz

### 题意简化：
有 $n$ 颗弹珠，在一个从左到右延伸的数轴上，将弹珠视为数轴上的点。每颗弹珠以一单位每秒的速度向右移动，你可以固定住第 $i$ 颗弹珠，其花费为 $c_i$，它会挡住左侧的弹珠，答案为所有弹珠移动的距离加上固定弹珠的花费，问最小花费。
### 知识点归纳：
动态规划，前缀和。

### 思路：
当我们看到所有弹珠都想右移动时，我们自然的想到 $dp$。$dp_{i}$ 表示前 $i$ 个弹珠中，固定第 $i$ 个弹珠时，左侧所有弹珠的最小罚款。又因为弹珠从左到右移动，所以当前值由左边转移而来，那么我们就枚举当前值的下标 $i$，与上一个固定的弹珠的下标 $j$。观察当前产生的额外的值，为上一个固定的弹珠到当前弹珠区间内弹珠滚过来的总路程，我们可以用前缀和快速得到，用 $sum_i$ 表示前 $i-1$ 个弹珠到第 $i$ 个弹珠的总路程，易得转移方程：$dp_i=sum_{i-1}-sum_j-a_{j.x}\times(i-1-j)$。
其时间复杂度为 $O(n^2)$。

---

### 题解 4：CF38E题解

- 作者：Aurora_Lights（UID 180406）
- 发布时间：2025-06-26 17:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/eo8fcr18

首先将弹珠按坐标从小到大排序。设 $f_i$ 表示前 $i$ 颗弹珠，强制固定第 $i$ 颗弹珠的最小代价，则有显然的转移：

$$f_i=\min_{1\le j <i}f_j+\sum_{k=j+1}^{i-1}(x_k-x_j)+c_i$$

将和式展开，使用前缀和维护 $x_k$ 的和，可以做到 $O(n^2)$。可以在最后再放入一颗弹珠 $n+1$ 并令 $c_{n+1}=0$，可以避免边界问题。


```cpp
#include<iostream>
#include<cstdio>
#include<algorithm>
#define int long long
using namespace std;
struct P{
    int x,c;
    bool operator<(const P &A)const{
        return x<A.x;
    }
}a[10010];
int n,s[10010],f[10010];
signed main(){
    cin>>n;
    for(int i=1;i<=n;i++)
        cin>>a[i].x>>a[i].c;
    sort(a+1,a+n+1);
    n++;
    a[n].x=a[n-1].x+1;
    a[n].c=0;
    for(int i=1;i<=n;i++){
        s[i]=s[i-1]+a[i].x;
        f[i]=f[i-1]+a[i].c;
        for(int j=1;j<i;j++)
            f[i]=min(f[i],f[j]+(s[i-1]-s[j])-a[j].x*(i-j-1)+a[i].c);
        // cout<<f[i]<<endl;
    }
    cout<<f[n];
    return 0;
}
```

---

### 题解 5：题解：CF38E Let's Go Rolling!

- 作者：A2ure_Sky（UID 665592）
- 发布时间：2025-06-26 12:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6hz8mtcr

# [CF38E Let's Go Rolling!](https://www.luogu.com.cn/problem/CF38E)

考虑 $\text{DP}$。

先将弹珠按坐标升序排序。

定义 $f_i$ 为最后一个选择原地不动的是第 $i$ 个弹珠的最小答案。

考虑转移。由于 $n\leq 3000$，可以直接枚举上一个原地不动的弹珠 $j$，转移方程
为：
$$
f_i=\min\{f_j+calc(i-1,j) | 1\leq j < i \}
$$
其中第一个弹珠必须选择原地不动： $f_1=c_1$，以及 $calc(i,j)$ 为 $(j,i]$ 区间内的弹珠向左滚动的代价之和。

推导一下 $calc(i,j)$：
$$
\begin{aligned}
calc(i,j)
&=\sum_{k=j+1}^{i} (x_k-x_j)\\
&=-(i-j)\cdot x_j + \sum_{k=j+1}^{i}x_k
\end{aligned}
$$
用前缀和优化即可。

最终答案为 $\max \{ f_i+calc(n,i)|1\leq i \leq n \}$。

记得开 `long long`。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int INF=1e18;
const int N=3005;
int n;
int f[N],s[N];
struct node{
    int x,c;
    bool operator < (const node& b) const {return x < b.x;}
}a[N];
inline int calc(int i,int j){return s[i]-s[j]-a[j].x*(i-j);}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
    cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i].x>>a[i].c;
    sort(a+1,a+n+1);
    for(int i=1;i<=n;i++) s[i]=s[i-1]+a[i].x;
    int ans=INF;
    for(int i=1;i<=n;i++){
        f[i]=INF;
        if(i==1) f[i]=a[i].c;
        for(int j=1;j<i;j++) f[i]=min(f[i],f[j]+calc(i-1,j)+a[i].c);
        ans=min(ans,f[i]+calc(n,i));
    }
    cout<<ans;
	return 0;
}
```

---

### 题解 6：CF38E 题解

- 作者：Vitamin_B（UID 743373）
- 发布时间：2024-05-15 14:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3ngt4ktc

# 思路
首先按照位置从小到大排序。

设 $dp_{i,j}$ 表示对于前 $i$ 个弹珠，最后一个停止的弹珠。当 $j<i$ 时，那么 $i$ 号弹珠要滚到 $j$ 号弹珠的位置，耗费 $x_i-x_j$，$dp_{i,j}=dp_{i-1,j}+x_i-x_j$；当 $j=i$ 时，则直接把它停住，$dp_{i,j}=(\min\limits_{k=1}^{i-1}dp_{i-1,k})+C_i$。
# 代码
```cpp
# include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair <int, int> pii;
typedef pair <ll, ll> pll;
const ll inf = 1e18;
int n, tot;
ll dp[3005][3005], minx = inf;
pll a[3005];
bool cmp (const pll& a, const pll& b) {
	return a.first != b.first ? a.first < b.first : a.second < b.second;
}
int main () {
	ios::sync_with_stdio (0);
	cin.tie (0);
	cout.tie (0);
	cin >> n;
	for (int i = 0; i < n; ++ i)
		cin >> a[i].first >> a[i].second;
	sort (a, a + n, cmp);
	dp[0][0] = a[0].second;
	for (int i = 1; i < n; ++ i) {
		dp[i][i] = inf;
		for (int j = 0; j < i; ++ j)
			dp[i][j] = dp[i - 1][j] + a[i].first - a[j].first, dp[i][i] = min (dp[i][i], dp[i - 1][j]);
		dp[i][i] += a[i].second;
	}
	for (int i = 0; i < n; ++ i)
		minx = min (minx, dp[n - 1][i]);
	cout << minx;
	return 0;
}
```

---

### 题解 7：CF38E Let's Go Rolling! 题解

- 作者：fzitb7912（UID 1238611）
- 发布时间：2024-02-22 19:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kt8ifeiw

## 分析

考虑 DP。

因为 $n \le 3000$，我们可以直接枚举插针的位置。定义状态函数 $f_i$ 表示在从左往右第 $i$ 个小球的位置上插针的最小花费。

枚举该小球右边第一个插针的位置，则 $i$ 到 $j-1$ 的小球都会滚到小球 $i$ 的位置。代价为 $\sum\limits_{k=i}^{j-1}x_k-x_i$。所以有转移方程：$f_i =\min\{f_j+\sum\limits_{k=i}^{j-1}x_k-x_i|i <j \le n+1\}+c_i$。

这是个 $O(n^3)$ 的 DP。但是不难发现 $\sum\limits_{k=i}^{j-1}x_k-x_i$ 可以用前缀和优化掉。令 $s_i=\sum\limits_{j=1}^{i}x_j-x_1$，则有 $\sum\limits_{k=i}^{j-1}x_k-x_i=s_{j-1}-s_i-(j-1-i)\times(x_i-x_1)$。

因为最左边小球的位置必定会插针，所以答案为 $f_1$。复杂度 $O(n^2)$。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define re register
#define il inline
#define pii pair<int,int>
#define x first
#define y second
#define gc getchar()
#define rd read()
#define debug() puts("------------")

namespace yzqwq{
	il int read(){
		int x=0,f=1;char ch=gc;
		while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=gc;}
		while(ch>='0'&&ch<='9') x=(x<<1)+(x<<3)+(ch^48),ch=gc;
		return x*f;
	}
	il int qmi(int a,int b,int p){
		int ans=1;
		while(b){
			if(b&1) ans=ans*a%p;
			a=a*a%p,b>>=1;
		}
		return ans;
	}
	il auto max(auto a,auto b){return (a>b?a:b);}
	il auto min(auto a,auto b){return (a<b?a:b);}
	il int gcd(int a,int b){
		if(!b) return a;
		return gcd(b,a%b);
	}
	il int lcm(int a,int b){
		return a/gcd(a,b)*b;
	}
	il void exgcd(int a,int b,int &x,int &y){
		if(!b) return x=1,y=0,void(0);
		exgcd(b,a%b,x,y);
		int t=x;
		x=y,y=t-a/b*x;
		return ;
	}
	mt19937 rnd(time(0));
}
using namespace yzqwq;

const int N=3005;
int n;
struct node{
	int x,c,s;
}a[N];
int f[N],s[N];

il bool cmp(node a,node b){
	return a.x<b.x;
}
il int getsum(int l,int r){
	return s[r]-s[l]-(r-l)*a[l].s;
}
il void solve(){
	n=rd;
	for(re int i=1;i<=n;++i) a[i]={rd,rd};
	sort(a+1,a+n+1,cmp);
	for(re int i=1;i<=n;++i) a[i].s=a[i].x-a[1].x,s[i]=a[i].s+s[i-1];
	memset(f,0x3f,sizeof(f));
	f[n+1]=0;
	for(re int i=n;i>=1;--i){
		for(re int lst=i+1;lst<=n+1;++lst){
			f[i]=min(f[i],f[lst]+getsum(i,lst-1)+a[i].c);
		}
	}
	printf("%lld\n",f[1]);
	return ;
}

signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	int t=1;while(t--)
	solve();
	return 0;
}

```

---

### 题解 8：Let's Go Rolling!

- 作者：Hisaishi_Kanade（UID 575994）
- 发布时间：2023-08-30 21:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mbfgax2k

简单题。

既然从后往前滚我们就先按照坐标升序排一个，然后倒着确定固定的点，$n\le 3000$ 可以随便枚举上一个固定的点。方便转移钦定存在 $n+1$ 这个点固定好了。

然后考虑转移，因为倒序处理，所以这个区间的 $x$ 全部大于当前的 $x_i$，所以绝对值直接拆掉 $\omega=\sum\limits_{j=i+1}^{k-1} (x_j-x_i)=-(k-i-1)x_i+\sum\limits_{j=i+1}^{k-1} x_j$。

设 $f_i$ 表示第 $i$ 个固定后 $[i,n]$ 的最小花费，显然转移是 $f_{i}=\max\{f_{j}+c_i+\omega\}$，$\omega$ 的求解可以前缀和优化。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define rep(i, l, r) for(i=l; i<=r; ++i)
#define req(i, r, l) for(i=r; i>=l; --i)
#define ll long long
int qt, i, j, n, tot, res; 
const int N=5006;
int x[N], c[N]; ll f[N];
#define p(x, y) max(a[x], a[y]) 
class echinori
{
	public:
		ll x, c;
		inline const bool operator<(const echinori &other) const
		{
			return x<other.x;;
		}
}e[N];
int main()
{
//	freopen("marble.in", "r", stdin);
//	freopen("marble.out", "w", stdout); 
	/*scanf("%d", &qt);*/qt=1; while(qt--)
	{	
		scanf("%d", &n); rep(i, 1, n) scanf("%lld %lld", &e[i].x, &e[i].c);
		sort(e+1, e+n+1);
		rep(i, 1, n) e[i].x+=e[i-1].x; f[n+1]=0;
		req(i, n, 1)
		{
			f[i]=1e18;
			rep(j, i+1, n+1)
			{
//				printf("%d %d -> %d\n", i, j, f[j]+(x[j-1]-x[i])+(j-i-1)*(x[i]-x[i-1])+c[i]);
				f[i]=min(f[j]+(e[j-1].x-e[i].x)-(j-i-1)*(e[i].x-e[i-1].x)+e[i].c, f[i]);
			}
		}
		printf("%lld\n", f[1]);
	} 
	return 0;
} 

```

---

### 题解 9：Let's Go Rolling!

- 作者：Great_Neck_South（UID 546301）
- 发布时间：2023-08-28 09:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ryvr13g0

分析：

先将数组按 $x$ 坐标从小到大排序。然后我们发现第一个弹珠必须原地不动，否则所有弹珠都会一直向左滚动。

考虑暴力。

暴力很好想，直接枚举每一个弹珠是否原地不动，然后对于要向左滚动的弹珠找一下左边第一个不动的弹珠，加一下距离即可。

正解：

考虑 dp。

令 $dp_j,_i$ 表示当前第 $i$ 个弹珠为最后一个原地不动的，第 $j$ 个为倒数第二个原地不动的。

令 $sum_i$ 表示从 $1$ 到 $i$ 的 $x$ 的加和。

转移：

可以从 $dp_k,_j$ 转移到 $dp_j,_i$，转移时加上 $[j+1,i-1]$ 区间的弹珠向左移动到第 $j$ 个弹珠的位置和距离和。可以用 $sum$ 数组快速计算。

答案为 $dp_j,_i$ 加上 $[i+1,n]$ 区间内弹珠滚动到 $i$ 的距离和的最小值。

这样，时间复杂度是 $O(n^3)$ 的，会超时。

考虑优化。

我们发现转移中的 $dp_k,_j$，我们并不需要知道 $k$ 是多少，而 $[j+1,i-1]$ 区间的弹珠向左移动到第 $j$ 个弹珠的位置和距离和必然是定值，所以可以维护一个最大值数组。

令 $mi_j$ 表示 所有 $dp_k,_j$ 的最大值。

这样就可以降到 $O(n^2)$ 了。

记得开 long long。

code：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int maxn=3010;
struct node{
	int x,c;
	bool operator <(const node &cmp) const{
		return x<cmp.x;
	}
};

node a[maxn];
int dp[maxn][maxn];
int sum[maxn];
int mi[maxn];

int get(int j,int i){
	return (sum[i-1]-sum[j])-(i-j-1)*a[j].x;
}

signed main(){
	int n;
	scanf("%lld",&n);
	
	for (int i=1;i<=n;i++) scanf("%lld%lld",&a[i].x,&a[i].c);
	sort(a+1,a+1+n);
	
	for (int i=1;i<=n;i++) sum[i]=sum[i-1]+a[i].x;
	
	for (int i=1;i<=n;i++){
		mi[i]=1e18;
		for (int j=1;j<=n;j++) dp[i][j]=1e18;
	}
	
	for (int i=1;i<=n;i++){
		if (i==1){
			dp[1][1]=min(dp[1][1],a[1].c);
			mi[1]=min(mi[1],dp[1][1]); 
		}else dp[1][i]=min(dp[1][i],a[1].c+a[i].c+get(1,i)),mi[i]=min(mi[i],dp[1][i]);
	}
	
	if (n==1){
		printf("%lld\n",a[1].c); return 0;
	}
	
	if (n==2){
		printf("%lld\n",dp[2][1]); return 0;
	}
	
	for (int j=2;j<=n;j++){
		for (int i=j+1;i<=n;i++){
			if (i==j+1){
				dp[j][i]=min(dp[j][i],mi[j]+a[i].c);
				mi[i]=min(mi[i],dp[j][i]);
				continue;
			} 
			dp[j][i]=min(dp[j][i],mi[j]+get(j,i)+a[i].c);
			mi[i]=min(mi[i],dp[j][i]);
		}
	}


	int ans=1e18;
	
	ans=min(ans,a[1].c+get(1,n+1));
	for (int j=1;j<=n;j++){
		for (int i=j+1;i<=n;i++){
			if (i<n) ans=min(ans,dp[j][i]+get(i,n+1));
			else ans=min(ans,dp[j][i]);
		}
	}
	
	printf("%lld\n",ans);
	return 0;
}
```

---

