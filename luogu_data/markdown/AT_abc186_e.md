# AT_abc186_e [ABC186E] Throne

- 难度：提高+/省选−（difficulty=4）
- 标签：扩展欧几里德算法
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc186_e

## 题目描述

在圆周上有 $N$ 把椅子排成一圈。其中有一把是“玉座”。

高桥君一开始坐在距离玉座顺时针数第 $S$ 把椅子上，并重复以下操作：

操作：从当前所坐的椅子出发，顺时针移动 $K$ 把椅子并坐下。

请问高桥君第一次能够坐到玉座是在第几次操作之后？如果永远无法坐到玉座，请输出 $-1$。

请回答 $T$ 组测试用例。

## 输入格式

输入从标准输入中读入。第 $1$ 行为：

> $T$

接下来 $T$ 行，每行表示一个测试用例，格式如下：

> $N$ $S$ $K$

## 输出格式

对于每个测试用例，输出答案。每个测试用例输出一行。

## 样例

### 样例输入 #1

```text
4
10 4 3
1000 11 2
998244353 897581057 595591169
10000 6 14
```

### 样例输出 #1

```text
2
-1
249561088
3571
```

## 提示

### 限制条件

- $1 \leq T \leq 100$
- $2 \leq N \leq 10^9$
- $1 \leq S < N$
- $1 \leq K \leq 10^9$

### 样例解释 1

在第 $1$ 个测试用例中，有 $10$ 把椅子，高桥君最初坐在距离玉座顺时针数第 $4$ 把椅子上。顺时针移动 $3$ 把椅子的操作进行 $2$ 次后，他可以坐到玉座上。在第 $2$ 个测试用例中，高桥君永远无法坐到玉座，因此输出 $-1$。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解 [ABC186E] Throne

- 作者：cjh20090318（UID 577880）
- 发布时间：2024-01-19 23:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/n8h47751

[同余方程](https://www.luogu.com.cn/problem/P1082)板子题，没过的可以先去看看。

## 题意

翻译给的很清楚。

## 分析

看到这个转圈圈的就很容易想到同余方程。

为了方便处理，我们就将编号全部减 $1$，于是编号就变成 $0 \sim N-1$。

然后就可以很容易的列出同余方程：

$$
S + Kx \equiv 0\pmod{N}
$$

移项可得：

$$
Kx \equiv -S \pmod{N}
$$

将右边加上 $N$ 使得右边非负：

$$
Kx \equiv N-S \pmod{N}
$$

然后直接求解 $x$ 即可。

## 代码

```cpp
//the code is from chenjh
#include<cstdio>
using namespace std;
typedef long long LL;
LL x,y;
LL exgcd(const LL&a,const LL&b){//扩展欧几里得求解同余方程。
	if(!b){
		x=1,y=0;
		return a;
	}
	LL d=exgcd(b,a%b);
	LL z=x;
	x=y;
	y=z-y*(a/b);
	return d;
}
int mian(){
	LL a,b,s;//a 指的是 K，b 指的是 N。
	scanf("%lld%lld%lld",&b,&s,&a);
	LL g=exgcd(a,b),t=(b-s)%b;
	if(t%g) puts("-1");//判断无解的情况。
	else printf("%lld\n",(x%b+b)%b*(t/g)%(b/g));
	return 0;
}
int main(){
	int T;scanf("%d",&T);
	while(T--) mian();
	return 0;
}
```

---

### 题解 2：题解： AT_abc186_e [ABC186E] Throne

- 作者：Hog_Dawa_IOI（UID 776640）
- 发布时间：2023-10-12 19:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pvziqhcc

一道推式子题，恶心（最讨厌数学题了）。     
我们使用小学生都会的做法，设经过 $x$ 次移动后能到达编号为 $1$ 的椅子，可得出 $s+1+xk$ 被 $n$ 取模的余数是 $1$。    
即 $n \mathrel{|} (s+xk)$。     
设 $(s+xk) \div n=y$，则 $s+xk=yn$。     
由于 $s,x,n$ 都已知，相当于常数，这个方程变为一个我们熟悉的二元一次方程，而我们的任务相当于解这个不定方程，使得 $x$ 为正整数且最小。   
解不定方程，大家会想到什么？扩展欧几里得啊！    
于是这道题就被完美解决了。    
代码很丑，千万别参考。    
```cpp
#include<stdio.h>
long long t,n,s,k;
long long gcd(long long x,long long y){while(y){long long r=x%y;x=y,y=r;}return x;}
void fc(long long a,long long b,long long &x,long long &y)
{
	if(!b) {x=1,y=0;return;}
	fc(b,a%b,y,x),y-=a/b*x;
}
int main()
{
    scanf("%lld",&t);
    while(t--)
    {
        scanf("%lld%lld%lld",&n,&s,&k);
        long long a=k,b=-n,c=-s,num=gcd(a,b);
        if(c%num!=0) {printf("-1\n");continue;}
        long long x,y;
        fc(a,b,x,y),x*=c/num,y*=c/num;
        if(b/num>0) printf("%lld\n",(x+b/num)%(b/num));
        else printf("%lld\n",-((b/num)-(x+b/num)%(b/num)));
    }
}
```

---

### 题解 3：题解：AT_abc186_e [ABC186E] Throne

- 作者：WASETL（UID 1367045）
- 发布时间：2026-05-05 10:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m0kh5tx3

根据题意，我们把座位在 $0$ 至 $n - 1$ 之间按照顺时针顺序编号。初始时位于 $s$ 号座位。若前一次在 $p$ 号座位 $(p + k) \bmod n$ 号座位。目标是 $0$ 号座位，所以我们设最少移动次数为 $x$ 次，列出方程 $s + kx \equiv 0 \ (\bmod \ n)$。转换一下就是 $kx \equiv n - s \ (\bmod \ n)$，使用扩展欧几里得算法求解即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int exgcd(int a, int b, int &x, int &y) {
	if(b == 0) {
		x = 1, y = 0;
		return a;
	}
	int d = exgcd(b, a % b, x, y);
	int z = x; x = y; y = z - y * (a / b);
	return d;
}
int T, n, s, k, x, y;
signed main() {
	ios :: sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> T;
	while(T --) {
		cin >> n >> s >> k;
		int d = exgcd(k, n, x, y);
		int t = (n - s) % n;
		if(t % d) {
			cout << -1 << '\n';
			continue;
		}
		x = x * t / d;
		x = (x % n + n) % n % (n / d);
		cout << x << '\n';
	}
	return 0;
}
```

---

### 题解 4：题解：AT_abc186_e [ABC186E] Throne

- 作者：cpc_pd_prc（UID 1192554）
- 发布时间：2025-06-22 18:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xhk2cfs9

# 解题思路
题目让我们找出一个最小的 $x$ 使得：

$$
x \times k + s + 1 \equiv 1 \pmod n
$$

两边同时减去 $1$：

$$
x \times k + s \equiv 0 \pmod n
$$

再同时减去 $s$：

$$
x \times k \equiv n-s \pmod n
$$

所以一定存在一个数字 $y$ 使得：

$$
x \times k + y \times n = n-s
$$


我们设 $z = \gcd(k,n)$

根据裴蜀定理，该方程只在 $n-s$ 是 $z$ 的倍数的时候才有解。

最后，有扩展欧几里得求一下答案就行了。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int t,n,s,k;
int exgcd(int a,int b,int &x,int &y)
{
	if(b==0)
	{
		x=1,y=0;
		return a;
	}
	int x1,y1,r;
	r=exgcd(b,a%b,x1,y1);
	x=y1;
	y=(x1-(a/b)*y1);
	return r;
}//扩展欧几里得板子
signed main()
{
	cin>>t;
	while(t--)
	{
		cin>>n>>s>>k;//输入
		int z=__gcd(k,n);//计算最大公因数
		if((n-s)%z!=0)//无解
		printf("-1\n");//输出-1
		else
		{
			k/=z;n/=z;
			int x,y;
			exgcd(k,n,x,y);
			int ans=(x*(n-s/z))%n;
			if(ans<0)
			ans+=n;
			printf("%lld\n",ans);
		}
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc186_e [ABC186E] Throne

- 作者：__Cby___（UID 734049）
- 发布时间：2024-05-28 23:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zgk2vw9o

## 思路
围成一圈，很容易想到同余方程。  
我们设经过 $x$ 次操作后能够到达编号为 $1$ 的椅子，易得：  
$$xk+s+1\equiv1\pmod {n}$$  
同时减去 $s+1$，得：  
$$xk\equiv n-s\pmod{n}$$  
然后这个东西就可以用逆元求解了。   
注意到我们首先应当把 $n,k,s$ 约分。约分后若 $\gcd(n,k)\neq1$ 显然无解。  
## 代码
```cpp
#include <iostream>
#include <cmath>
using namespace std;
long long int fp(long long int a, long long int b, long long int p) {
	a %= p;
	long long int ans = 1;
	while (b) {
		if (b & 1) {
			ans *= a;
			ans %= p;
		}
		a *= a;
		a %= p;
		b >>= 1;
	}
	return ans;
}
long long int phi(long long int n) {
	long long int ans = n;
	for (int i = 2; i * i <= n; i++) {
		if (n % i == 0) {
			ans = ans / i * (i - 1);
			while (n % i == 0) {
				n /= i;
			}
		}
	}
	if (n > 1)ans = ans / n * (n - 1);
	return ans;
}
long long int gcd(long long int a, long long int b) {
	while (a ^= b ^= a ^= b %= a);
	return b;
}
int main() {
	int T;
	cin >> T;
	while (T--) {
		long long int n, s, k;
		cin >> n >> s >> k;
		int t = gcd(n, gcd(s, k));
		n /= t;
		s /= t;
		k /= t;
		if (gcd(n, k) != 1) {
			cout << -1 << '\n';
			continue;
		}
		cout << (n - s) * fp(k, phi(n) - 1, n) % n << '\n';
	}
	return 0;
}
```

---

### 题解 6：ABC186E题解

- 作者：黑部奈叶香（UID 714821）
- 发布时间：2022-12-21 21:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5s56q4vy

在不压行的前提下抢到了最优解？

不难发现首先可以把三个数同时约分，约分后如果 $ \gcd(n,k) $ 不等于 $ 1 $ 则显然无解。

否则问题转化为求 $ s+xk \equiv 0 (\bmod n) $ 的最小正整数解，也就是 $ xk \equiv n-s (\bmod n) $。这样就转化为了乘法逆元的形式。

如果不知道乘法逆元，请左转 [板子题](https://www.luogu.com.cn/problem/P3811) 和 [P1082](https://www.luogu.com.cn/problem/P1082)。

因为已经保证互质的条件，直接算出逆元即可。

这里偷懒用了 atcoder 自带的逆元库实现。

时间复杂度 $ \mathcal{O}(T\log{n}) $，可以通过。

代码：

```cpp
#import<atcoder/all>
using namespace std;
int t,n,s,k,g;
int main()
{
	cin>>t;
	while(t--)
    {
        cin>>n>>s>>k;
		g=gcd(n,gcd(s,k));
		n/=g,s/=g,k/=g;
		cout<<(gcd(n,k)!=1?-1:(atcoder::inv_mod(k,n)*(n-s))%n)<<'\n';
	}
}
```

---

### 题解 7：题解：AT_abc186_e [ABC186E] Throne

- 作者：fly_bamboo（UID 987924）
- 发布时间：2025-12-07 13:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p0bqudtq

一道扩展欧几里得，没学过的不建议做。

众所周知扩展欧几里得是用来求解`ax+by=c`等同类二元一次方程的诡异算法，所以我们只要推出来这个式子就结束了。

我们看这道题，拿第一个样例`10 4 3`画个图解释一下：

![](https://cdn.luogu.com.cn/upload/image_hosting/obuvlfjr.png)

可得两次行动后，高桥到达玉座，那么我们设高桥行动了 $a$ 次到达玉座，玉座是编号为 $10$ 的椅子，列出方程：
$(4+3\times a -1)\bmod 10+1=10$。

可以瞪出来 $a=2$。

那么我们将 $n,k,s$ 带入得到通解方程：
$(s+a\times k - 1) \bmod n+1=n$。

可在方程里塞一个取模是特别难解的，所以我们考虑设一个未知数 $b$，把这个取模顶替掉。

考虑到此处取模就是为了判倍数，所以我们把方程的形式转换一下：

$n-s-a\times k=b\times n$。

移项变成：

$a\times k+b\times n=n-s$。

你看，这不就变成`ax+by=c`了吗？

我们直接用扩展欧几里得求这个就可以了。

考虑到扩欧求出的是任意解，而题目要的是第一次，所以我们要调解。

我们对 $a$ 即移动次数有限制，必须是**最小的正整数**。

所以当调出来的答案是负数时，因为方程的右边不能变，所以我们考虑把左边两项带有 $a$ 的一项减去$n$ 和 $k$ 的最小公倍数，另一项加上，然后直到带有 $a$ 的一项变为正数。

同理，当答案不是最小的正整数时，我们将一项减，一项加即可。

最后调出答案输出即可！记得判无解。

代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int x,y;
int exgcd(int a,int b,int &x,int &y)//扩欧板子
{
    if(b==0)
    {
        x=1,y=0;
        return a;
    }
    int d=exgcd(b,a%b,y,x);
    y-=(a/b)*x;
    return d;
}
signed main()
{
//	ios::sync_with_stdio(false);
//	cin.tie(0);
//	cout.tie(0);
	int t;
	cin>>t;
	while(t--)
	{
		int n,s,k;
		cin>>n>>s>>k;
		s=n-s;
		int gcd=__gcd(k,n);
		if(s%__gcd(k,n)!=0)
		{
			cout<<"-1\n";
			continue;//无解
		}
		x=0,y=0;
		exgcd(k,n,x,y);
		int ansx=x*(s/gcd),ansy=y*(s/gcd);
		int lcm=k*(n/gcd);
		if(ansx<0)
		{
			int cnt=-(ansx-lcm/k)/(lcm/k);
			ansx+=cnt*(lcm/k);
		}//调解小于0的情况
		int cnt=ansx/(lcm/k);
		ansx-=cnt*(lcm/k);//调解不是最小值的情况
		cout<<ansx<<'\n';
	}
	return 0;
}
```

---

### 题解 8：[ABC186E] Throne 题解

- 作者：Oracynx（UID 754324）
- 发布时间：2024-11-13 18:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kmh79bcb

## [ABC186E] Throne 题解

### 思路分析

显然，题目让我们寻找一个最小的 $c$，使得：$((n - s) + ck) \bmod n = 0$。

令 $a = n - s$，则 $a + ck \equiv 0 \pmod{n}$。

同余方程板子。

我选用逆元或扩展欧几里得法求解即可。

详见 OI-wiki：<https://oi-wiki.org/math/number-theory/inverse>。

### 代码实现

```cpp
#include <cstdio>
long long n, s, k;
long long gcd(long long x, long long y)
{
    for (;;)
    {
        if (x == 0 || x == y)
        {
            return y;
        }
        else if (y == 0)
        {
            return x;
        }
        else if (x > y)
        {
            x %= y;
        }
        else if (y > x)
        {
            y %= x;
        }
    }
}
void exGcd(long long a, long long b, long long &x, long long &y)
{
    if (b == 0)
    {
        x = 1, y = 0;
        return;
    }
    exGcd(b, a % b, y, x);
    y -= a / b * x;
}
inline void solve()
{
    scanf("%lld%lld%lld", &n, &s, &k);
    s = n - s;
    long long g = gcd(k, n);
    if (s % g != 0)
    {
        printf("-1\n");
        return;
    }
    n /= g;
    s /= g;
    k /= g;
    long long x, y;
    exGcd(k, n, x, y);
    x = x < 0 ? x + n : x;
    printf("%lld\n", s * x % n);
}
int main()
{
    int t;
    scanf("%d", &t);
    for (int i = 1; i <= t; i++)
    {
        solve();
    }
    return 0;
}
```

---

### 题解 9：[ABC186E] Throne

- 作者：Genius_Star（UID 979266）
- 发布时间：2024-06-05 21:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uk8v4vzv

### 思路：

明显我们需要找到一个最小的 $x$，满足：

$$s+xk \equiv 0 \pmod n$$

将 $s$ 移项过去：

$$xk \equiv  n- s \pmod n$$

然后左右两边同时乘上一个 $k^{-1}$，得：

$$x \equiv k^{-1} (n-s) \pmod n$$

因为 $n$ 不一定是质数，故不能使用费马小定理求解逆元，需要使用扩展欧几里得算法。

若没有逆元，即 $\gcd(k,n) \ne 1$ 时，则无解。

时间复杂度为 $O(T \log n)$。

**注意要先同除一个 $n,s,k$ 的最大公因数。**

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define Add(x,y) (x+y>=mod)?(x+y-mod):(x+y)
#define lowbit(x) x&(-x)
#define full(l,r,x) for(auto it=l;it!=r;it++) (*it)=x
#define open(s1,s2) freopen(s1,"r",stdin),freopen(s2,"w",stdout);
using namespace std;
typedef long long ll;
typedef double db;
mt19937 R(time(0));
inline ll Rand(ll l,ll r){
	if(l==r)
	  return l;
	return R()%(r-l+1)+l;
}
inline ll read(){
    ll x=0,f=1;
    char c=getchar();
    while(c<'0'||c>'9'){
        if(c=='-')
          f=-1;
        c=getchar();
    }
    while(c>='0'&&c<='9'){
        x=(x<<1)+(x<<3)+(c^48);
        c=getchar();
    }
    return x*f;
}
inline void write(ll x){
	if(x<0){
		putchar('-');
		x=-x;
	}
	if(x>9)
	  write(x/10);
	putchar(x%10+'0');
}
ll T,n,s,k,t,ans;
void exgcd(ll a,ll b,ll &x,ll &y) {
    if(!b){
    	x=1;
		y=0;
		return ;
	}
    exgcd(b,a%b,y,x);
	y-=a/b*x;
}
ll inv(ll a,ll mod){
	ll x,y;
	exgcd(a,mod,x,y);
	x=(x%mod+mod)%mod;
	return x;
}
void solve(){
	n=read(),s=read(),k=read();
	t=__gcd(n,__gcd(s,k));
	n/=t,s/=t,k/=t;
	if(__gcd(n,k)!=1){
		puts("-1");
		return ;
	}
	write((n-s)*inv(k,n)%n);
	putchar('\n');
}
int main(){
	T=read();
	while(T--)
	  solve();
	return 0;
}
```

---

