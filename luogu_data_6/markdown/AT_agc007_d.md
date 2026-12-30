# AT_agc007_d [AGC007D] Shik and Game

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc007_d

## 题目描述

在一条直线上进行游戏。开始时，玩家位于坐标 $0$，手中有 $N$ 个糖果。坐标 $E$ 处有出口。除了玩家外，这条直线上还有 $N$ 只熊，第 $i$ 只熊静止在坐标 $x_i$。玩家可以以不超过 $1$ 的速度在直线上移动。

当玩家给熊 $1$ 个糖果时，熊会在 $T$ 单位时间后在原地吐出 $1$ 枚硬币。也就是说，如果在时刻 $t$ 给熊 $1$ 个糖果，则在时刻 $t+T$，该熊的位置会出现 $1$ 枚硬币。游戏的目标是给所有 $N$ 只熊都发放糖果，并收集所有 $N$ 枚硬币后从出口离开。要给熊糖果，玩家必须与熊处于同一位置。此外，每只熊最多只能被喂一次糖果。硬币在出现后，玩家只要到达硬币所在位置即可收集，且硬币不会在被收集前消失。

Shic 是这个游戏的高手。Shic 给熊糖果和捡硬币所需的时间极短，可以忽略不计。给定游戏的设定，请求出 Shic 收集所有硬币并从出口离开所需的最短时间。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $E$ $T$ $x_1$ $x_2$ $\ldots$ $x_N$

## 输出格式

输出 Shic 收集所有硬币并从出口离开所需的最短时间的整数。

## 样例

### 样例输入 #1

```text
3 9 1
1 3 8
```

### 样例输出 #1

```text
12
```

### 样例输入 #2

```text
3 9 3
1 3 8
```

### 样例输出 #2

```text
16
```

### 样例输入 #3

```text
2 1000000000 1000000000
1 999999999
```

### 样例输出 #3

```text
2999999996
```

## 提示

## 限制条件

- $1 \leq N \leq 100,\!000$
- $1 \leq T, E \leq 10^9$
- $0 < x_i < E$
- $x_i < x_{i+1}$（$1 \leq i < N$）
- 所有输入值均为整数。

## 部分得分

- 对于 $600$ 分的数据集，$N \leq 2,\!000$。

## 样例说明 1

一边朝出口前进，一边遇到熊就喂糖果，并在原地等待硬币出现是最优策略。此时，移动需要 $9$ 单位时间，$3$ 次等待共 $3$ 单位时间，总共需要 $12$ 单位时间。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解 AT2171 【Shik and Game】

- 作者：C_S_X_（UID 49107）
- 发布时间：2019-08-03 22:21
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/aicstnna

考虑这是一个怎样的过程，我们发现，每个
$
[0,E]
$的数轴上的位置要么被经过一次，要么被经过三次。我们想象一下操作的过程，首先连续往右走一段给熊喂糖果，然后等到一个合适的时机，回头把硬币捡起来，再往右走，然后一直重复这个动作。

于是设计状态
$
f_i
$
表示第1到
$
i
$
只熊的硬币都已经捡起来了并到了
$
x_i
$
位置，且其他熊的糖还没喂的最小花费。

$$
f_i=\min \{ f_j+a_i-a_j+\max\{2(a_i-a_{j+1}),T\}\}
$$

T是因为我可以选择在这个位置不走等着他吐硬币。
发现
$
a_i-a_j
$
的求和其实就是
$
x_n
$
，以这一项不看，最后加上E即可。

$$
f_i=\min \{ f_j+\max\{2(a_i-a_{j+1}),T\}\}
$$

分类讨论：

- $
2(a_i-a_{j+1}) \leq T
$

$
f_i=\min \{ f_j+T\}
$

- $
2(a_i-a_{j+1}) > T
$

$
f_i=\min \{ f_j+2(a_i-a_{j+1})\}
$

由于$a_i-a_{j+1}$在$a_i$增大时是单调递增的，所以维护一个队列，满足条件1的j留在队列里，每次队首转移，所有出队的j都满足条件2，记录一下它们的最小值，复杂度$O(n)$

```cpp
#include<bits/stdc++.h>
#define FOR(i,a,b) for (register ll i=(a);i<=(b);i++)
#define For(i,a,b) for (register ll i=(a);i>=(b);i--)
#define mem(i,j) memset(i,j,sizeof(i))
using namespace std;
typedef long long ll;
const ll N=2e5+5;
ll n,E,T,x[N],f[N],Ans,k=1e18;
ll l=1,r=1,q[N];
ll read()
{
	ll x=0,f=1;
	char c=getchar();
	while (c<'0'||c>'9') {if (c=='-') f=-1;c=getchar();}
	while (c>='0'&&c<='9') {x=(x<<1)+(x<<3)+c-'0';c=getchar();}
	return f*x;
}
int main()
{
	mem(f,0x3f);
	n=read(),E=read(),T=read();
	FOR(i,1,n) x[i]=read();
	f[0]=0;
	FOR(i,1,n)
	{
		while (l<=r&&2*(x[i]-x[q[l]+1])>T)
		{
			k=min(k,f[q[l]]-2*x[q[l]+1]);
			l++;
		}
		f[i]=min(f[i],f[q[l]]+T);
		f[i]=min(f[i],k+2*x[i]);
		q[++r]=i;
	}
	Ans=f[n]+E;
	printf("%lld\n",Ans);
	return 0;
}
```

---

### 题解 2：单调队列太困难——AT_agc007_d 题解

- 作者：_Fireflies_（UID 918478）
- 发布时间：2026-07-17 14:44
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/uoftuda5

单调队列太困难。

[洛谷题目传送门](https://www.luogu.com.cn/problem/AT_agc007_d)

[AT 题目传送门](https://atcoder.jp/contests/agc007/tasks/agc007_d)


## 思路：

显然一个点的金币要么激活后一直等到金币出来然后再走，要么走到一个点一路激活后折返回来取金币。

考虑 DP，设 $f_i$ 表示已经收集了前 $i$ 个熊的金币并到达 $x_i$，其余点未激活的最小时间。

要么走到一个点后回头取金币，要么每次都在原地等到金币后再走，分别对应 $\max$ 中的两种转移：$f_i=\min_{j=0}^{i-1} (f_j+(x_i-x_j)+\max(2(x_i-x_{j+1}),T))$。

首先你一定会从 $0$ 走到 $E$，于是任何一种方案的 $\max$ 前面的 $x_i-x_j$ 求和起来肯定是 $E$，提出来最后再加上就行。

所以只需要考虑 $\min_{j=1}^{i-1}(f_j+\max(2(x_i-x_{j+1}),T))$ 了。

直接做是 $O(n^2)$ 的。

考虑优化它，单调队列好难啊，直接考虑线段树吧，反正带个 $\log$ 也随便过。

先处理 $T \ge 2(x_i-x_{j+1})$ 这一类即以 $f_i+T$ 为代价的一类，直接把 $f_i+T$ 扔到一个 ```multiset``` 里自动排序就行。

再考虑 $T < 2(x_i-x_{j+1})$ 这一类即以 $f_i+2(x_i-x_{j+1})$ 为代价的一类。显然对于一个固定的 $j$，$x_i-x_j$ 是随着 $i$ 变大而不断变大的，所以在 $2(x_i-x_{j})$ 超过 $T$ 时直接把 $f_j+T$ 从 ```multiset``` 里删掉，以 $2(x_i-x_{j+1})$ 为权值加进线段树里面。

每一轮线段树中需要更新距离代价，即给全部节点加上从上一个点移动到这一个点的代价，即 $2(x_i-x_{i-1})$。转移时取 ```multiset``` 中最小值和线段树中最小值的小者即可。

每轮转移后记得把 $f_i+T$ 加进 ```multiset``` 中。

时间复杂度 $O(n \log n)$，注意 $f$ 的初始化需要初始化为非常大的数，$10^9$ 是不够大的。

::::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int ll
#define ll long long
#define pb emplace_back
#define pr pair<int,int>
#define mp make_pair
#define endl "\n"
inline int read(){int x=0,f=1;char ch=getchar();while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}return x*f;}
void write(int x){if(x<0)putchar('-'),x=-x;if(x<10)putchar(x+'0');else write(x/10),putchar(x%10+'0');}
int n,e,t;
int m[100005];
int f[100005]; 
int l=0;
multiset<int>q1; 

#define le q<<1
#define ri q<<1|1
#define zqj tre[q].l
#define yqj tre[q].r 
struct xds{
	int l,r;
	int mina;
	int add;
}tre[400005];
void pushup(int q){
	tre[q].mina=min(tre[le].mina,tre[ri].mina);
}
void pushdown(int q){
	if(tre[q].add!=0){
		tre[le].mina+=tre[q].add;
		tre[le].add+=tre[q].add;
		tre[ri].mina+=tre[q].add;
		tre[ri].add+=tre[q].add;
		tre[q].add=0; 
	}
}
void build(int q,int l,int r){
	tre[q]={l,r,0,0};
	if(l==r) return ;
	int mid=l+r>>1;
	build(le,l,mid);
	build(ri,mid+1,r);
	pushup(q);
}
void update(int q,int ml,int mr,int k){
	if(ml<=zqj&&mr>=yqj){
		tre[q].mina+=k;
		tre[q].add+=k;
		return ;
	}
	pushdown(q);
	int mid=zqj+yqj>>1;
	if(ml<=mid) update(le,ml,mr,k);
	if(mr>mid) update(ri,ml,mr,k);
	pushup(q);
}
int query(int q,int ml,int mr){
	if(ml<=zqj&&mr>=yqj) return tre[q].mina;
	pushdown(q);
	int mid=zqj+yqj>>1,ans=1e18;
	if(ml<=mid) ans=min(ans,query(le,ml,mr));
	if(mr>mid) ans=min(ans,query(ri,ml,mr));
	return ans;
}

signed main(){
	n=read();
	e=read();
	t=read();
	for(int i=1;i<=n;i++) m[i]=read();
	f[0]=0;
	m[0]=0; 
	build(1,1,n);
	for(int i=1;i<=n;i++) f[i]=1e18;
	q1.insert(f[0]+t);
	for(int i=1;i<=n;i++){
		if(l>=1) update(1,1,l,2*(m[i]-m[i-1]));
		while(l<i&&2*(m[i]-m[l+1])>t){
			q1.erase(q1.find(f[l]+t));
			update(1,l+1,l+1,2*(m[i]-m[l+1])+f[l]);
			l++;
		}
		if(!q1.empty()) f[i]=min(f[i],*q1.begin()); 
		if(l!=0) f[i]=min(f[i],query(1,1,l));
		q1.insert(f[i]+t);
	}
	cout<<f[n]+e;
	return 0;
}



```

::::


[AC 记录](https://atcoder.jp/contests/agc007/submissions/77538022)

单调队列太困难。

---

### 题解 3：题解AT2171 [AGC007D] Shik and Game

- 作者：louhao088（UID 343748）
- 发布时间：2021-09-10 21:25
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/86xm4r1d

一道简单的 dp 。


------------


首先根据题意，如果要往回走那一定要走到之前第一个只走到一次的位置，不然之后还要再走回来，回来，肯定不会变优。

那么我们设 $f[i]$ 表示收到前 i 个糖果的最小时间，那么他必然在第 $x[i]$ 这个位置。

那么很容易推出：

$f[i]=\min(f[j]+x[i]-x[j]+\max(2\times(x[i]-x[j+1]),T))$。

其中

$x[i]-x[j]$ 表示第一遍从 j 走到 i。

$2\times(x[i]-x[j+1])$ 表示再走回去再走回来，与 $T$ 取大的是因为至少要T才能吃到糖果。


------------

首先对于 $x[i]-x[j]$ ，所有 $f[n]$ 必然是从头走到尾，只要加上 $x[n]$ 就好了。

对于剩下的我们分类讨论，我们只要枚举 $2\times(x[i]-x[j+1])$ 大于 $T$ 的转折点。

因为 $x[i]$ 单调递增，所以这个转折点 $l$ 必然也递增。可以做到 $O(n)$，我们要记录这一段的 $f[j]-x[j+1]$ 的最小值，答案只要加上 $x[i]$ 就好了。

对于后面一段，答案是 $f[j]+T$ ,因为 $f[j]$ 单调递增（都能拿后面的糖果了，前面肯定已经拿到了）。我们只要取 j 最小，即 $f[l+1]+T$。

故最后每次答案只要在上述两个之中取较大值。

再在最后加上 $x[n]$ 就可以了。

最终复杂度 $O(n)$。

------------
代码非常短
```cpp
#include<bits/stdc++.h>
using namespace std;
//static char buf[1000000],*p1=buf,*p2=buf;
//#define getchar() p1==p2&&(p2=(p1=buf)+fread(buf,1,1000000,stdin),p1==p2)?EOF:*p1++
#define re register
#define int long long
const int maxn=1e5+5,M=34005;
inline int read()
{
	char ch=getchar();bool f=0;int x=0;
	for(;!isdigit(ch);ch=getchar())if(ch=='-')f=1;
	for(;isdigit(ch);ch=getchar())x=(x<<1)+(x<<3)+(ch^48);
	if(f==1)x=-x;return x;
}
inline void print(int x)
{
    static int a[55];int top=0;
    if(x<0) putchar('-'),x=-x;
    do{a[top++]=x%10,x/=10;}while(x);
    while(top) putchar(a[--top]+48);
}
int n,m,t,a[maxn],f[maxn],Min;
signed main()
{
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	n=read(),m=read();t=read();
	for(int i=1;i<=n;i++)a[i]=read();int l=0,Min=1e15;
	for(int i=1;i<=n;i++)
	{
		while(2*(a[i]-a[l+1])>=t&&l<n)Min=min(Min,f[l]-2*a[l+1]),l++;
		f[i]=Min+2*a[i];f[i]=min(f[i],f[l]+t);
	}
	cout<<f[n]+m<<endl;
 	return 0;
}

```

---

### 题解 4：AGC007D

- 作者：tZEROちゃん（UID 219791）
- 发布时间：2023-08-29 10:14
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ivbmn2av

考虑 dp。

不妨设 $dp_i$ 表示第 $1$ 到 $i$ 只熊的硬币都已经捡起来了，现在到了 $a_i$ 位置，且其他熊的糖还没喂的最小花费。

状态转移是显然的：

$$ dp_i = \min\Big(dp_j + a_i - a_j + \max\big(T, 2(a_i - a_{j + 1})\big)\Big)$$

但你枚举 $i, j$ 转移的复杂度是平方级别的，过不掉。

怎么办捏。

首先那个 $a_i - a_j$ 并没有什么用处，所以你直接给答案加上 $E$ 就行。

然后我们看那个 $\max$，可以把他拆开，变成 $t > 2(a_i - a_{j + 1})$ 和 $t\le 2(a_i - a_{j + 1})$。

然后你对一个固定的 $i$ 找到一个临界值 $p$，使得前者的范围为 $j>p$，后者的范围为 $j\le p$ 。

显然 $p$ 是不减的，所以我们可以维护这个 $p$。

对于后者，我们变形为 $dp_i = 2a_i + \min(dp_j - 2a_{j + 1})$。设 $f_i = \min(dp_i - 2a_{i + 1})$，指针指一下就行，总复杂度就 $O(n)$ 了。

```cpp
#define int long long

const int N = 1e5 + 10;
int a[N], dp[N];

signed main() {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  int n, E, T, j = 0; cin >> n >> E >> T;
  rep (i, 1, n) cin >> a[i];
  memset(dp, 0x3f, sizeof dp);
  dp[0] = 0; int mn = 0x3f3f3f3f3f3f3f3f;
  rep (i, 1, n) {
    while (T <= 2 * (a[i] - a[j + 1])) {
      mn = min(mn, dp[j] - 2 * a[j + 1]); ++j;
    }
    dp[i] = min({dp[i], dp[j] + T, 2 * a[i] + mn});
  }  
  cout << E + dp[n];
  return ~~(0 ^ 0);
}
```

---

### 题解 5：AT2171 [AGC007D] Shik and Game 题解

- 作者：xixike（UID 158846）
- 发布时间：2021-12-20 20:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qg3pf2ee

[更好的阅读体验](https://www.cnblogs.com/xixike/p/15712797.html)

## Description

[Luogu传送门](https://www.luogu.com.cn/problem/AT2171)

## Solution

考虑一下 Shik 走路的全过程——不停地来回走。

有的路段只经过了一次，有的经过了三次。

那么我们设 $f_i$ 表示拿到了前 $i$ 个金币所花费的最小时间，由于是最小时间，那么他必定在 $a_i$ 这个位置上。

转移方程：
$$
f_i = \min\{f_j + (a_i - a_j) + \max(2(a_i - a_{j + 1}), T)\}
$$
这是什么意思呢？

- 第一个 $a_i - a_j$ 表示的是从 $a_j$ 走到 $a_i$ 花费的时间。

- $2(a_i - a_{j + 1})$ 指折返回去再走回来，所以要乘 2。
- $T$ 是因为可能折回去之后还没有金币，所以还得等到 $T$，所以要取 $\max$。

不难发现，$a_i - a_j$ 的和就是 $a_n$，所以可以不用管，最后输出答案的时候加上 $E$ 即可。

再来看如何转移，要分类讨论一下：

- $2(a_i - a_{j + 1}) > T$ 时，$f_i = f_j + T$.
- $2(a_i - a_{j + 1}) \leq T$ 时，$f_i = f_j + 2(a_i - a_{j + 1})$.

容易发现，对于固定的 $i$，$a_i - a_{j + 1}$ 在 $j = 1 \sim i - 1$ 时是单调递减的，所以直接单调队列跑一遍即可，或者拿个指针扫一遍也行。

## Code

```cpp
#include <bits/stdc++.h>
#define ll long long

using namespace std;

namespace IO{
    inline ll read(){
        ll x = 0;
        char ch = getchar();
        while(!isdigit(ch)) ch = getchar();
        while(isdigit(ch)) x = (x << 3) + (x << 1) + ch - '0', ch = getchar();
        return x;
    }

    template <typename T> inline void write(T x){
        if(x > 9) write(x / 10);
        putchar(x % 10 + '0');
    }
}
using namespace IO;

const ll N = 1e5 + 10;
ll n, E, T, l, mins = 1e18;
ll a[N], f[N];
ll q[N], head, tail;

signed main(){
    n = read(), E = read(), T = read();
    for(ll i = 1; i <= n; ++i) a[i] = read();
    memset(f, 0x3f, sizeof(f));
    f[0] = 0;
    head = 1, tail = 1;
    for(int i = 1; i <= n; ++i){
        while(head <= tail && 2 * (a[i] - a[q[head] + 1]) > T)
            mins = min(mins, f[q[head]] - 2 * a[q[head] + 1]), head++;
        f[i] = min(f[i], min(f[q[head]] + T, mins + 2 * a[i]));
        q[++tail] = i;
    }
    write(f[n] + E);
    return 0;
}
```

$$
\_EOF\_
$$

---

### 题解 6：AtCoder agc007_d - Shik and Game

- 作者：chenxia25（UID 138400）
- 发布时间：2020-02-08 11:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/f3zpm9ql

>### [洛谷题目页面传送门](https://www.luogu.org/problem/AT2171) & [AtCoder题目页面传送门](https://atcoder.jp/contests/agc007/tasks/agc007_d)

>有$1$根数轴，Shik初始在位置$0$。数轴上有$n$只小熊，第$i$只在位置$a_i$。Shik每秒可以向左移动$1$个单位长度、原地不动或向右移动$1$个单位长度。Shik第$1$次到某个小熊的位置$s$秒后，小熊会在原地生产$1$个金币，Shik必须再次到达此小熊的位置才能收集金币。求Shik收集完所有金币后到达位置$m$所花的最小秒数。

>$n\in\left[1,10^5\right],a_i\in(0,m),a_i<a_{i+1}$。

考虑最优情况下，Shik的路线会是怎样的。如果Shik经过了一些小熊，回头收集了这些小熊中后面一部分的金币，然后继续往终点走，留下前面一部分金币等到以后再收，这样肯定不是最优的（感性理解）。可以推出若一个小熊的金币被收了，那么它前面的所有小熊的金币都被收了，即被收了金币的小熊序列是所有小熊序列的一个前缀。考虑将某时刻的前缀分成若干个区间，每个区间内的小熊都是在一次回头中被收了金币的，于是我们就可以DP了。

设$dp_i$表示Shik收完了前$i$个小熊的金币并回到了位置$a_i$所花的最小秒数。不妨设$a_0=0$为起点。那么显然边界是$dp_0=0$，目标是$dp_n+m-a_n$。转移的话，枚举当前被收了金币的小熊前缀被划分的最后一个区间的左端点的前一个小熊$j$，即最后一次回头之前$[1,j]$已经被收了。那么最后一次回头收的是$[j+1,i]$。显然，路线是这样的：先将前$j$个小熊的金币收完，回到位置$a_j$，然后$a_j\to a_i$经过$[j+1,i]$使它们生产金币，然后$a_i\to a_{j+1}$回头到第$j+1$个小熊，等待若干秒直到第$j+1$个小熊生产金币，然后$a_{j+1}\to a_i$依次收完$[j+1,i]$的金币并回到位置$a_i$。那么状态转移方程就很好列了：

$$dp_i=\min_{j=0}^{i-1}\left\{dp_j+(a_i-a_j)+(a_i-a_{j+1})+\max\left(0,s-2(a_i-a_{j+1})\right)+(a_i-a_{j+1})\right\}$$

即

$$dp_i=\min_{j=0}^{i-1}\left\{dp_j+3a_i-a_j-2a_{j+1}+\max\left(0,s-2a_i+2a_{j+1}\right)\right\}$$

暴力转移显然是$\mathrm O\left(n^2\right)$的，于是考虑优化。注意到方程里有个$\max$很不好处理，于是分类讨论，分成$s-2a_i+2a_{j+1}\ge0$和$s-2a_i+2a_{j+1}<0$这$2$种。此时方程变为了：（化简后）

$$dp_i=\min\left(\min_{j\in[0,i),s-2a_i+2a_{j+1}\ge0}\{dp_j+a_i-a_j+s\},\min_{j\in[0,i),s-2a_i+2a_{j+1}<0}\{dp_j+3a_i-a_j-2a_{j+1}\}\right)$$

将关于决策变量$j$的放到一起，关于状态变量$i$的和常量放到一起，得

$$dp_i=\min\left(\min_{j\in[0,i),2a_{j+1}\ge 2a_i-s}\{(dp_j-a_j)+(a_i+s)\},\min_{j\in[0,i),2a_{j+1}<2a_i-s}\{(dp_j-a_j-2a_{j+1})+3a_i\}\right)$$

$2$个$\min$的条件里的$2a_{j+1}$显然有单调性，所以$2$个$\min$取的$j$都构成区间。特殊地，对于第$2$个$\min$，是前缀，即左端点为$0$的区间。又因为$2a_i-s$也有单调性，所以第$1$个$\min$的区间左端点单调递增，对于每个$i$，这个左端点可以two-pointers求出。于是对于第$1$个$\min$维护单调队列，对于第$2$个$\min$维护前缀最小值，$\mathrm O(n)$。

下面贴代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long//防爆int 
const int inf=0x3f3f3f3f3f3f3f3f;
const int N=100000;
int n/*小熊个数*/,m/*终点*/,s/*小熊被Shik碰到至生产金币之间的秒数*/;
int a[N+1];//小熊的位置 
int dp[N+1];//dp[i]表示Shik收完了前i个小熊的金币并回到了位置a[i]所花的最小秒数 
int q[N],head,tail;//对于第1个min维护的单调队列 
signed main(){
	cin>>n>>m>>s;
	for(int i=1;i<=n;i++)cin>>a[i];
	q[tail++]=0;//i=1,j=0满足2a[j+1]>=2a[i]-t，归第1个min，于是压入单调队列 
	int now=-1/*第2个min取的j构成的区间（前缀）的右端点*/,mn=inf/*当前的前缀最小值*/;
	for(int i=1;i<=n;i++){
		while(now+1<i&&2*a[now+2]<2*a[i]-s)now++,mn=min(mn,dp[now]-a[now]-2*a[now+1]);//将now往后移 
		while(head<tail&&q[head]<=now)head++;//维护单调队列，弹出过时元素 
		while(head<tail&&dp[q[tail-1]]-a[q[tail-1]]>=dp[i-1]-a[i-1])tail--;//维护单调队列队尾严格单调递增性 
		q[tail++]=i-1;//将j=i-1入队 
		dp[i]=min(dp[q[head]]-a[q[head]]+a[i]+s,mn+3*a[i]);//状态转移方程 
	}
	cout<<dp[n]+m-a[n]<<"\n";//目标 
	return 0;
}
```

---

### 题解 7：[AGC007D] Shik and Game 题解

- 作者：win114514（UID 1067102）
- 发布时间：2023-08-24 21:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7g1l9biv

[更好的阅读体验。](https://www.cnblogs.com/Al-lA/p/17655260.html)

一道有意思的 $\text{dp}$ 呀。

### 思路

我们容易发现，一个点最多会往回走一次。

也就是每一个点最多被遍历三次。

因此，我们可以考虑每个点的贡献。

$$dp_i=\min_{j=1}^{i-1}dp_j+x_i-x_j+\max(2\times(x_i-x_{j+1}),T)$$

其中，$dp_i$ 表示前 $i$ 个金币全部取完，此时位于第 $i$ 个位置。

这个式子很容易维护。

我们不妨分类讨论。

1. $2\times(x_i-x_{j+1})>T$

    那么，我们只要维护 $dp_i-x_i-2\times x_{j+1}$ 的最小值即可。
1. $2\times(x_i-x_{j+1})\le T$

    由于 $n$ 只有 $10^5$，那么我们用暴力维护上述式子。
    
    因为 $2\times(x_i-x_{j+1})$ 是在不断变大的。
    
    那么我们只需要用堆维护一下（也可以用单调队列，堆更好写）。

代码就很好写了。

### Code

[AC记录](https://atcoder.jp/contests/agc007/submissions/44897335)。

---

