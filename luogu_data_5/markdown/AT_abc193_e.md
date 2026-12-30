# AT_abc193_e [ABC193E] Oversleeping

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc193_e

## 题目描述

有一列往返于城市 $A$ 和城市 $B$ 之间的火车。火车在时刻 $0$ 从城市 $A$ 出发，之后按照以下流程循环：

- 用 $X$ 秒移动到城市 $B$；
- 在城市 $B$ 停留 $Y$ 秒；
- 用 $X$ 秒移动回城市 $A$；
- 在城市 $A$ 停留 $Y$ 秒。

更严格地说，这些时间段被视为半开区间。即，对于 $n = 0, 1, 2, \dots$，有：

- 在满足 $(2X + 2Y)n \leq t < (2X + 2Y)n + X$ 的时刻 $t$，火车正在前往城市 $B$；
- 在满足 $(2X + 2Y)n + X \leq t < (2X + 2Y)n + X + Y$ 的时刻 $t$，火车停在城市 $B$；
- 在满足 $(2X + 2Y)n + X + Y \leq t < (2X + 2Y)n + 2X + Y$ 的时刻 $t$，火车正在返回城市 $A$；
- 在满足 $(2X + 2Y)n + 2X + Y \leq t < (2X + 2Y)(n + 1)$ 的时刻 $t$，火车停在城市 $A$。

高桥君乘坐火车，并在时刻 $0$ 从城市 $A$ 出发，打算在城市 $B$ 下车。高桥君在时刻 $0$ 出发后，按照以下循环：

- 睡 $P$ 秒；
- 醒 $Q$ 秒。

这些时间段同样被视为半开区间。即，对于 $n = 0, 1, 2, \dots$，有：

- 在满足 $(P + Q)n \leq t < (P + Q)n + P$ 的时刻 $t$，高桥君在睡觉；
- 在满足 $(P + Q)n + P \leq t < (P + Q)(n + 1)$ 的时刻 $t$，高桥君是清醒的。

只有当火车停在城市 $B$，且高桥君是清醒的时，他才能在城市 $B$ 下车。

请判断高桥君是否有可能在城市 $B$ 下车。如果可以，请求出最早能下车的时刻。如果不能，请输出 `infinity`。

已知在本题的约束下，答案一定为整数。

给定 $T$ 组数据，请分别输出每组的答案。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\rm case_1$  
> $\rm case_2$  
> $\hspace{9pt}\vdots$  
> $\rm case_T$

每组数据格式如下：

> $X$ $Y$ $P$ $Q$

## 输出格式

输出 $T$ 行。  
第 $i$ 行输出第 $i$ 组数据的答案。如果存在能在城市 $B$ 下车的时刻，输出最小的那个时刻（整数）；如果不存在，输出 `infinity`。

## 样例

### 样例输入 #1

```text
3
5 2 7 6
1 1 3 1
999999999 1 1000000000 1
```

### 样例输出 #1

```text
20
infinity
1000000000999999999
```

## 提示

### 数据范围

- 所有输入均为整数
- $1 \leq T \leq 10$
- $1 \leq X \leq 10^9$
- $1 \leq Y \leq 500$
- $1 \leq P \leq 10^9$
- $1 \leq Q \leq 500$

### 样例解释 1

用 $[a, b)$ 表示区间 $a \leq t < b$。对于第 $1$ 组数据，火车在城市 $B$ 停车的时刻为 $[5, 7), [19, 21), [33, 35), \dots$，高桥君清醒的时刻为 $[7, 13), [20, 26), [33, 39), \dots$，因此他第一次能在时刻 $20$ 在城市 $B$ 下车。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：ABC193E

- 作者：dyj133446（UID 567729）
- 发布时间：2022-12-07 12:14
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/0vbcem6m

### 题目大意  
[题目传送门](https://www.luogu.com.cn/problem/AT_abc193_e)  
多组数据。一个人坐公交从 $A$ 站坐到 $B$ 站，公交车先用 $x$ 秒到 $B$ 站，然后在 $B$ 站停 $y$ 秒，再用 $x$ 秒到 $A$ 站，再在 $A$ 站停 $y$ 秒，如此循环往复。而这个人先睡眠 $p$ 秒，再醒来 $q$ 秒，如此循环往复。求这个人最早何时能在 $B$ 站下车，若永远不能，输出 $infinity$。
### 题目分析  
令公交车往返两地 $a$ 次，此人已循环过程 $b$ 次，公交车停在 $B$ 地 $m$ 秒，此人醒来 $n$ 秒下车，可得等式：  
$2a(x+y)+x+m=b(p+q)+p+n$  
经整理得：  
$2a(x+y)+(-b)(p+q)=(p+n)-(x+m)$  
于是我们想到**扩欧**。  
先解方程 $2a(x+y)+(-b)(p+q)=\gcd(2(x+y),p+q)$  
令 $i=x+m,j=p+n$  
枚举 $i,j$，求出 $a$ 的最小正整数解，代入第一个式子求解，取最小值输出，时间复杂度 $O(yq+\log(\max(2(x+y),p+q))$。  
### AC代码  
```cpp
#include<bits/stdc++.h>
using namespace std;
bool flag;
long long t,x,y,p,q,d,a,b,minn=0x7fffffffffffffff;
long long ans;
void Exgcd(long long a,long long b,long long &x,long long &y)
{
	if(!b)
	{
		d=a,x=1,y=0;
		return;
	}
	Exgcd(b,a%b,x,y);
	long long tx=x;
	x=y;
	y=tx-a/b*y;
}
int main()
{
	cin>>t;
	for(int t1=1;t1<=t;t1++)
	{
		cin>>x>>y>>p>>q;
		minn=0x7fffffffffffffff;
		flag=0;
		Exgcd(2*(x+y),p+q,a,b);
		for(long long i=x;i<x+y;i++)
		{
			for(long long j=p;j<p+q;j++)
			{
				if((j-i)%d!=0)continue;
				flag=1;
				long long k=(j-i)/d;
				long long aa=a*k;
				aa=(aa%((p+q)/d)+((p+q)/d))%((p+q)/d);
				minn=min(minn,aa*2*(x+y)+i);
			}
		}
		if(!flag)cout<<"infinity";
		else cout<<minn;
		cout<<'\n';
	}
	return 0;
}
```  
## 别慌，还有优化  
我们可以直接枚举 $j-i$,算出最小的 $i$ 代入求最小值，时间复杂度 $O(y+q+\log(\max(2*(x+y),p+q))$。  
代码：  
```cpp
#include<bits/stdc++.h>
using namespace std;
bool flag;
long long t,x,p,d,a,b,minn=0x7fffffffffffffff;
int y,q;
long long ans;
void Exgcd(long long a,long long b,long long &x,long long &y)
{
	if(!b)
	{
		d=a,x=1,y=0;
		return;
	}
	Exgcd(b,a%b,x,y);
	long long tx=x;
	x=y;
	y=tx-a/b*y;
}
int main()
{
	cin>>t;
	for(int t1=1;t1<=t;t1++)
	{
		cin>>x>>y>>p>>q;
		minn=0x7fffffffffffffff;
		flag=0;
		Exgcd(2*(x+y),p+q,a,b);
		for(long long i=p-(x+y-1);i<=p+q-1-x;i++)
		{
			if(i%d!=0)continue;
			flag=1;
			long long k=i/d;
			long long aa=a*k;
			aa=(aa%((p+q)/d)+((p+q)/d))%((p+q)/d);
			if(i>=p-x)minn=min(minn,aa*2*(x+y)+x);
			else minn=min(minn,aa*2*(x+y)+x+(p-x-i));
		}
		if(!flag)cout<<"infinity";
		else cout<<minn;
		cout<<'\n';
	}
	return 0;
}
```

---

### 题解 2：题解：AT_abc193_e [ABC193E] Oversleeping

- 作者：Aurelia_Veil（UID 1717150）
- 发布时间：2026-07-06 10:55
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/0yvx7x4n

# 题解：AT_abc193_e [ABC193E] Oversleeping

> 不错的题目，代码与题目相互呼应，声光交融，指尖灵动，即使是我，也感到心潮澎湃。

秒出，挺简单的。

首先形式化题目：

可以把问题简化成一个关于余数的条件。

设： $ A = 2X + 2Y $（火车一个完整往返的周期），$ B = P + Q $（一个睡眠—清醒周期）。

我们要求最小的非负整数 $t$，使得以下两个条件同时成立：
1. $X \le (t \bmod A) \le X + Y - 1$（火车停在城市 $B$ 的区间）
2. $P \le (t \bmod B) \le P + Q - 1$（清醒的区间）

如果存在这样的 $t$，输出最小的那个；否则输出 `infinity`。

能够看出，就是扩展中国剩余定理的基本形式，即：

$$
\begin{cases}
t\equiv K\pmod{2X+2Y}\\
t\equiv H\pmod{P+Q}\\
\end{cases}
$$

且满足：

$$
K \in \{X,X+1,\dots,X+Y-1\}\\
H \in \{P,P+1,\dots,P+Q-1\}
$$

再次发现数据范围：

> - $1 \leq X \leq 10^9$
> - $1 \leq Y \leq 500$
> - $1 \leq P \leq 10^9$
> - $1 \leq Q \leq 500$

可知区间的大小最高为 $500$。

容易想出，直接枚举！

枚举范围同上 $K$ 和 $H$ 的范围区间。

代码容易写（代码套用的原来的模板，可能有冗余变量）：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e5+111;
__int128 qpow(__int128 a,__int128 b,__int128 c){
	__int128 ans=0;
	while(b){
        if(b&1) ans+=a,ans%=c;
        b>>=1,a<<=1,a%=c;
    }
    return ans;
}
__int128 gcd(__int128 a,__int128 b,__int128 &x,__int128 &y){
	if(b==0){
		x=1;
		y=0;
		return a;
	}
	__int128 k=gcd(b,a%b,y,x);
	y-=a/b*x;
	return k;
}
int a[N],b[N];
int n;
int excrt(){
	__int128 m=b[1],ans=a[1];
	__int128 x,y;
	__int128 ai=m,bi=b[2],c=(a[2]-ans%bi+bi)%bi;
	__int128 kkk=gcd(ai,bi,x,y),bg=bi/kkk;
	if(c%kkk!=0){
		return -1;
	}
	x=((x*c/kkk)%bg+bg)%bg;
	ans+=x*m;
	m*=bg;
	ans=(ans%m+m)%m;
	return (ans+m)%m;
}
signed main(){
	int T;
	scanf("%d",&T);
	while(T--){
		int xx,yy,p,q;
		scanf("%lld%lld%lld%lld",&xx,&yy,&p,&q);
		b[1]=2*xx+2*yy;
		b[2]=p+q;
		n=2;
		int ans=0x3f3f3f3f3f3f3f3f;
		for(int kx=0;kx<yy;kx++){
			for(int ky=0;ky<q;ky++){
				int sum=1;
				bool v=0;
				a[1]=xx+kx;
				a[2]=p+ky;
				for(__int128 i=1;i<=n;i++){
					if(a[i]!=0){
						v=1;
					}
					__int128 x,y;
					sum=sum*b[i]/gcd(sum,b[i],x,y);
				}
				if(v==0){
					ans=min(ans,sum);
					continue;
				}
				int k=excrt();
				if(k==-1){
					continue;
				}
				ans=min(ans,k);
			}
		}
		if(ans==0x3f3f3f3f3f3f3f3f){
			printf("infinity\n");
			continue;
		}
		printf("%lld\n",ans);
	}
	return 0;
}
```

---

### 题解 3：[ABC193E] Oversleeping 题解

- 作者：Copyright_C（UID 498837）
- 发布时间：2024-01-01 16:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/s9uz2vq9

~~考场上死也想不来，烦死了，什么丿题~~

------------

### 题意

公交在 A 站和 B 站之间来回，最开始从 A 站出发，每次路程上用 $X$ 秒，在站点停 $Y$ 秒。而乔坤每次先睡眠 $P$ 秒，再醒来 $Q$ 秒，如此循环往复。求这个人最早何时能在 B 站下车，若永远不能，输出 `infinity`。

### 解析

设公交往返两站 $a$ 次，停在 B 站 $m$ 秒；乔坤已睡 $b$ 个回合，醒来 $n$ 秒，则：
$$
2a(X+Y)+X+m=b(P+Q)+P+n
$$

整理得：
$$
2a(X+Y)-b(P+Q)=(P+n)-(X+m)
$$

回忆起 **扩展欧几里得** 可以求解形如 $ax+by=\gcd(a,b)$ 的方程，所以我们可以先跑一遍扩欧解方程 $2a(X+Y)+(-b)(P+Q)=\gcd(2(X+Y),P+Q)$，解出 $a$ 和 $b$ 的值。

观察一下题面的数据范围，~~非常的智慧~~：
$$
\begin{aligned}
& 1\le T\le 10 \\
& 1\le X\le10^9 \\
& 1\le Y\le500 \\
& 1\le P\le10^9 \\
& 1\le Q\le500
\end{aligned}
$$

这让我们可以干什么呢？可以枚举！

因为公交每次停靠的时间不多于 $500$，乔坤每次醒来的时间不多于 $500$，这说明 $m,n\le500$，又因为 $T\le10$，所以我们可以直接枚举 $m,n$。令 $d=\gcd(2\times(X+Y),P+Q),t=\dfrac{P+Q}{d}$，我们要求解的答案就是：
$$
\min_{X\le i\le X+Y-1,\ P\le j\le P+Q-1,\ d\ \mid\  a\times(j-i)}\left\{2\left(\frac{a\times(j-i)}{d}\bmod t\right)\left(X+Y\right)+i\right\}
$$

~~突然发现 LaTeX 真高大上~~

### 实现

代码就呼之欲出了。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

int exgcd(int a, int b, int &x, int &y) {
	if (b == 0) {
		x = 1;
		y = 0;
		return a;
	}
	int res = exgcd(b, a % b, x, y);
	int t = x;
	x = y;
	y = t - a / b * y;
	return res;
}

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(nullptr);
	int T;
	cin >> T;
	while (T--) {
		int x, y, p, q;
		cin >> x >> y >> p >> q;
		int ans = LONG_LONG_MAX, a, b;
		int d = exgcd(2 * (x + y), p + q, a, b);
		for (int i = x; i < x + y; i++)
			for (int j = p; j < p + q; j++)
				if ((j - i) % d == 0) {
					int k = a * (j - i) / d, t = (p + q) / d;
					k = (k % t + t) % t;
					ans = min(ans, (k << 1) * (x + y) + i);
				}
		if (ans == LONG_LONG_MAX) cout << "infinity\n";
		else cout << ans << '\n';
	}
	return 0;
}
```

------------

2024/1/3 upd. 修正部分 LaTeX 格式。

2024/3/10 upd. 修正部分内容。

---

### 题解 4：[ABC193E] Oversleeping

- 作者：cloud2764scallop_eve（UID 571143）
- 发布时间：2024-01-01 15:50
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/thyvgd88

## 前置芝士
exgcd 或 excrt。
## 解法一：exgcd
这道题的说明异常明显，对题目中给出的式子进行计算推导，最终是可以化成 exgcd 中类似于 $ax + by = \gcd(a, b)$ 的形式的。但是因为~~我太菜了~~，不会具体的推导过程与证明，所以可以看看[这篇题解](https://www.luogu.com.cn/blog/dongyinjie001/solution-at-abc193e)。
### 代码
需要注意的是，由于数据无比大，所以要定义 `const long long INF = 0x3f3f3f3f3f3f3f3f`。
```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;
const ll INF = 0x3f3f3f3f3f3f3f3f;
bool flag;
ll x, y, q, p, d, a, b, ans;
void Exgcd(ll a, ll b, ll &x, ll &y) {
	if (!b) {
		d = a, x = 1, y = 0;
		return;
	}
	Exgcd(b, a % b, x, y);
	ll t = x;
	x = y, y = t - a / b * y;
}
int main() {
	int T;
	scanf("%d", &T);
	while (T--) {
		scanf("%lld%lld%lld%lld", &x, &y, &p, &q);
		ans = INF, flag = 0;
		Exgcd(2 * (x + y), p + q, a, b);
		for (ll i = p - (x + y - 1); i <= p + q - 1 - x; i++) {
			if (i % d != 0) continue;
			flag = 1;
			ll k = i / d, t = a * k;
			t = (t % ((p + q) / d) + ((p + q) / d)) % ((p + q) / d);
			if (i >= p - x) ans = min(ans, t * 2 * (x + y) + x);
			else ans = min(ans, t * 2 * (x + y) + x + (p - x - i));
		}
		if (!flag) puts("infinity");
		else printf("%lld\n", ans);
	}
	return 0;
}
```
## 解法二：excrt
为了方便表示，我们设高桥下车的时间为 $t$。

观察题目中要求，其实有两点：  
1. 火车恰好在 B 站；
2. 高桥醒着。

那么就有了 $t$ 需要满足的条件：
$\begin{cases}
t \equiv x + i \pmod{(2x + 2y)}\\
t \equiv P + j \pmod{(P + Q)}
\end{cases}$

这是一个区间，不过所幸数据很小，可以直接不加优化枚举。

由于没有说明 $2x+2y$ 和 $P + Q$ 互质，所以是 excrt。
### 代码
同样，请注意 `INF` 的赋值与**多测清零和赋值**。
```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;
const ll mod = 1e9 + 7, INF = 0x3f3f3f3f3f3f3f3f;
ll x, y, p, q, ans;
ll a[15],b[15];
ll qmul(ll a, ll b, ll mod) {
	ll res = 0;
	while (b) {
		if (b & 1) res = (res + a) % mod;
		a = (a + a) % mod;
		b >>= 1;
	}
	return res;
}
ll exgcd(ll a, ll b, ll &x, ll &y) {
	if (!b) {
		x = 1, y = 0;
		return a;
	}
	ll d = exgcd(b, a % b, x, y);
	ll t = x;
	x = y, y = t - (a / b) * y;
	return d;
}
ll excrt(ll n, ll ai[], ll bi[]) {
	ll x, y;
	ll m = bi[1], ans = ai[1];
	for (int i = 2; i <= n; i++) {
		ll a = m, b = bi[i], c = (ai[i] - ans % b + b) % b;
		ll gcd = exgcd(a, b, x, y), bg = b / gcd;
		if (c % gcd != 0) return -1;
		x = qmul(x, c / gcd, bg);
		ans += x * m;
		m *= bg;
		ans = (ans % m + m) % m;
	}
	return (ans % m + m) % m;
}
int main() {
	int T;
	scanf("%d", &T);
	while (T--) {
		bool flag = 0;
		ans = INF;
		scanf("%lld%lld%lld%lld", &x, &y, &p, &q);
		for (int i = x ; i < x + y ; i++) {
			for (int j = p ; j < p + q ; j++) {
				a[1] = i, b[1] = 2 * (x + y);
				a[2] = j, b[2] = p + q;
				ll res = excrt(2, a, b);
				if (res == -1) continue;
				flag = 1;
				ans = min(ans, res);
			}
		}
		if (!flag) puts("infinity");
		else printf("%lld\n", ans);
	}
	return 0;
}
```
> 这里的两重循环也是可以像法一一样化为一重的，~~但我太懒了~~，可以自行尝试。

---

### 题解 5：题解：AT_abc193_e [ABC193E] Oversleeping

- 作者：ForgetOIDuck（UID 464712）
- 发布时间：2024-07-08 08:44
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2nlyc9kq

### 思路：
设公交车在 A,B 站内往返了 $ m $ 次，这次进行到第 $ a $ 秒；这人睡着睡醒 $ n $ 次，这次进行到第 $ b $ 秒。

则可以列出方程
 $$ 
2m(x+y)+a=n(p+q)+b\\
\downarrow\\
2m(x+y)-n(p+q)=b-a
 $$ 
。

设 $ d=\gcd(2(x+y),p+q) $，由此可得 $ b-a $ 必须是 $ d $ 的倍数。


并且我们可以通过求方程
 $$ 
2m(x+y)-n(p+q)=d
 $$ 
的解来求 $ m,n $ 的最小解。

设 $ b-a=kd $，则 $ k=\dfrac{b-a}{d} $，原方程变为
 $$ 
2km(x+y)-nk(p+q)=kd
 $$ 

发现 $ y,q\le500 $，而 $ x\le a<x+y $， $ p\le b<p+q $，所以 $ a,b $ 的取值范围是很小的，可以枚举 $ a,b $ 来确定 $ m $ 的最小非负整数解，进而带入第一个式子求出最小答案。

设 $ 2(x+y)=t_1d$，$p+q=t_2d $，原式变为
 $$ 
kmt_1-nkt_2=k
 $$ 
。

考虑能将 $ km $ 最多减去多少以达到 $ km $ 的最小非负整数解，设为 $ t $。

相应地，需要将 $ n $ 减去某个数以保持等式成立，设为 $ t^\prime $。

原式变为
 $$ 
(km-t)t_1-(kn-t^\prime)t_2=k\\
\downarrow\\
kmt_1-tt_1-knt_2+t^\prime t_2=k=kmt_1-knt_2\\
\downarrow\\
tt_1=t^\prime t_2\\
\downarrow\\
t^\prime=\dfrac{t t_1}{t_2}
 $$ 
。

由于 $ t_1,t_2 $ 互质，所以 $ t $ 必须为 $ t_2 $ 的倍数，设 $ t=k^\prime t_2 $。

则 $ m $ 的最小值为 $ km-t=km-k^\prime t_2 $。

因为这些数都是非负整数，所以 $ m $ 的最小值可以表示为 $ km \mod t_2 $。设最小值为 $ m^\prime $。

答案为 $ 2m^\prime(x+y)+a $。

时间复杂度 $ O(\log n+n^2) $。

### AC 代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll t, x, y, p, q, ans;
ll exgcd(ll a, ll b, ll &x, ll &y) {
	if (b == 0) {
		x = 1;
		y = 0;
		return a;
	}
	ll t, d = exgcd(b, a % b, x, t);
	y = x - a / b * t;
	x = t;
	return d;
}
int main() {
	cin >> t;
	while (t -- ) {
		cin >> x >> y >> p >> q;
		ll a, b, d = exgcd(2 * (x + y), p + q, a, b);
		//cout << a << ',' << b << endl;
		ans = 0x3f3f3f3f3f3f3f3f;
		for (ll i = x; i < x + y; i ++ ) for (ll j = p; j < p + q; j ++ ) {
			if ((j - i) % d) continue;
			ll k = (j - i) / d, t = (p + q) / d, na = ((a * k) % t + t) % t;
			ans = min(ans, na * 2 * (x + y) + i);
		}
		if (ans == 0x3f3f3f3f3f3f3f3f) puts("infinity");
		else cout << ans << endl;
	}
}
```

---

### 题解 6：AT_abc193_e 题解

- 作者：tabelog_AFO（UID 922589）
- 发布时间：2023-06-06 16:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zzakm8qr

[ABC193E] Oversleeping / [洛谷](https://www.luogu.com.cn/problem/AT_abc193_e) / [AtCoder](https://atcoder.jp/contests/abc193/tasks/abc193_e)

[更好的阅读体验](https://www.luogu.com.cn/blog/tabelog/solution-at-abc193-e)

#### 题目大意
多组数据。一个人坐公交从 A 站坐到 B 站，公交车先用 $x$ 秒到 B 站，然后在 B 站停 $y$ 秒，再用 $x$ 秒到 A 站，再在 A 站停 $y$ 秒，如此循环往复。而这个人先睡眠 $p$ 秒，再醒来 $q$ 秒，如此循环往复。求这个人最早何时能在 B 站下车，若永远不能，输出`infinity`。

#### 思路
可以看出是中国剩余定理。

冷知识：可以直接运用 AtCoder 提供的`math`库里的`crt()`函数就可以了。

#### 复杂度
- 时间复杂度 $\Theta(txp)$
- 空间复杂度 $\Theta(t)$

#### 代码
```cpp
#include <bits/stdc++.h> 
#include <atcoder/math>
using namespace std;
typedef long long ll;
int main() {
    int t;
    cin>>t;
    while (t--) {
        ll x,y,p,q;
        cin>>x>>y>>p>>q;
        ll ans=LLONG_MAX;
        for (ll i=x;i<x+y;i++) {
            for (ll j=p;j<p+q;j++) {
                auto [t,lcm]=atcoder::crt({i,j},{(x+y)*2,p+q});
                if (lcm==0) continue;
                ans=min(ans,t);
            }
        }
        if (ans==LLONG_MAX) cout<<"infinity\n";
        else cout<<ans<<"\n";
    }
    return 0;
}
```

---

