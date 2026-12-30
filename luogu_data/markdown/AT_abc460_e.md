# AT_abc460_e [ABC460E] x + y ≡ x + y

- 难度：提高+/省选−（difficulty=4）
- 标签：数论, 最大公约数 gcd
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc460_e

## 题目描述

对两个正整数 $a,b$，定义 $\operatorname{concat}(a,b)$ 为 $a,b$ 连接书写时得到的整数。严格来说， $\operatorname{concat}(a,b)$ 的定义如下：

- 将 $a,b$ 在十进制下转换成的字符串 $A,B$ 顺次连接得到字符串 $C$。此时 $C$ 在十进制下转换成的整数即为 $\operatorname{concat}(a,b)$。

例如当 $a=123$ 和 $b=45$ 时，$\operatorname{concat}(a,b)=12345$。

给定正整数 $N,M$，你需要求满足 $\operatorname{concat}(x,y)\equiv x+y \pmod{M}$ 的数对 $(x,y)(x,y\le N)$ 的个数除以 $998244353$ 的余数。

给定 $T$ 个测试用例，你需要分别求出答案。

## 输入格式

输入以如下格式给出，其中 $\mathrm{case}_i$ 为第 $i$ 个测试用例。

> $T$
> 
> $\mathrm{case}_1$
>
> $\mathrm{case}_2$
>
> $\vdots$
>
> $\mathrm{case}_T$

对于每个测试用例，输入格式如下。

> $N$ $M$

## 输出格式

输出 $T$ 行，第 $i$ 行表示第 $i$ 个测试用例的答案。

对于每个测试用例，输出一个整数，为满足要求的 $(x,y)$ 的个数除以 $998244353$ 的余数。

## 样例

### 样例输入 #1

```text
4
3 2
123 456
20260530 460
123456789123456789 998244353
```

### 样例输出 #1

```text
3
0
922576091
422081792
```

## 提示

### 样例解释 1
对于第 $1$ 个测试用例，三个数对 $(x,y)$ 满足要求：$ (2,1),(2,2),(2,3)$。

### 数据范围
- $1\leq T\leq 10^4 $
- $1\leq N\leq 10^{18} $
- $2\leq M\leq 10^9 $
- 所有输入都是整数。

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-05-31 16:41
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/np6inyi6

:::epigraph[——Air2011]
【数据删除】 Air 不会数论。
:::

没事我过样例了啊哈哈哈哈哈。

---

注意到 $\mathrm{concat}(x,y)=10^b\times x+y$，其中 $b$ 为 $y$ 的位数。

则 $\mathrm{concat}(x,y)\equiv x+y\pmod{M}$ 等价于 $10^b\times x+y\equiv x+y\pmod{M}$。

化简，得 $(10^b-1)\times x\equiv0\pmod{M}$。即 $(10^b-1)\times x$ 为 $M$ 的倍数。

考虑这个 $b$ 非常的烦，但是它又非常的小（只有 $18$），所以可以考虑枚举。

那么 $10^b-1$ 中已经有了 $\gcd(10^b-1,M)$ 这部分的因子，要使原式为 $M$ 的倍数，则 $x$ 必须为 $\frac{M}{\gcd(10^b-1,M)}$ 的倍数。由于 $x$ 的范围始终为 $1$ 到 $n$，则 $x$ 的可能的选择方案为 $\lfloor n\div\frac{M}{\gcd(10^b-1,M)}\rfloor$。

我们再考虑 $y$ 的可能的方案。由于我们对 $y$ 的限制只有要求它是 $b$ 位数，则 $y$ 的可能方案为 $\min(n+1,10^b)-10^{b-1}$。枚举 $b$ 并将这两个式子相乘即可。

注意 $n$ 非常大，long long 开不下，所以我们最好用 __int128。但即使这样也有可能会爆，所以我们还需要不断取模。

时间复杂度 $O(T\log_{10}N\log_2M)$，因为你要枚举 $b$ 并求一下最大公约数。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int __int128
using namespace std;
int read()
{
	int x=0,f=1;char c=getchar();
	while(c<'0'||c>'9')
	{
		if(c=='-')f=-f;
		c=getchar();
	}
	while(c>='0'&&c<='9')x=x*10+c-'0',c=getchar();
	return x*f;
}
void write(int x)
{
	if(x<0)x=-x,putchar('-');
	if(x>9)write(x/10);
	putchar(x%10+'0');
}
const int N=1000002,mod=998244353;
int mygcd(int x,int y)
{
	if(!y)return x;
	return mygcd(y,x%y);
}
int n,m,ans;
void work()
{
	n=read(),m=read(),ans=0;
	for(int i=10;i<=n*10;i*=10)
	{
		int x=mygcd(m,i-1);
		int y=m/x;
		ans=(ans+(((int)(n/y))%mod)*((min(n+1,i)-i/10)%mod))%mod;
	}
	write(ans),putchar('\n');
}
signed main()
{
	int t=read();
	while(t--)work();
	return 0;
}
```

:::

---

### 题解 2：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：Bestart（UID 1062290）
- 发布时间：2026-05-31 11:56
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/439d4mor

你说的对，但这么简单的题我居然没有场切。

---

$ \gdef\so{\Longrightarrow} $
$ \gdef\bal{\begin{aligned}} $
$ \gdef\eal{\end{aligned}} $

记 $d$ 为 $y$ 的位数（十进制下）。

于是 $\mathrm{concat}(x,y)=x\times 10^d + y$。

题目条件转化为：

$$

\bal
&x \times 10^d + y \equiv x + y \pmod M
\\\so\ &x \times (10^d - 1) \equiv 0 \pmod M
\eal

$$

可以枚举 $d$ 来统计答案。因为 $d$ 的最大值为 $\lfloor \lg n \rfloor+1 \leq 19$。其中 $\lg n=\log_{10} n$。

对于一个固定的 $d$，有序数对 $(x,y)$ 需要满足：

1. $10^{d-1} \leq y \lt 10^d$。
2. $x \times (10^d - 1) \equiv 0 \pmod M$。
3. $1\leq x,y\leq N$。

转化一下第二个条件可以得到 $x \bmod \gcd(10^d-1,M) = 0$。

:::info[转化过程]

设 $x\times (10^d - 1) = q M$。

同时提取公因数 $\gcd(10^d - 1 , M)$ 得：

$$

x\times \frac{(10^d - 1)}{\gcd(10^d-1,M)} = q \times \frac{M}{\gcd(10^d-1,M)}

$$

因为 $\displaystyle \gcd\left(\frac{(10^d - 1)}{\gcd(10^d-1,M)}\ ,\ \frac{M}{\gcd(10^d-1,M)}\right) = 1 $，所以 $x$ 为 $\displaystyle \frac{M}{\gcd(10^d-1,M)}$ 的倍数。

:::

所以满足条件的 $x$ 有 $ \displaystyle \left\lfloor \frac{N}{\gcd(10^d-1,M)} \right\rfloor $ 个。

满足条件的 $y$ 有 $
\big(\min(10^d - 1 , N) - 10^{d-1} + 1\big)$ 个。

于是得到答案为：

$$

\sum_{d=1}^{\lfloor \log_{10} n \rfloor+1}

\big(\min(10^d - 1 , N) - 10^{d-1} + 1\big)
\times
\left\lfloor \frac{N}{\gcd(10^d-1,M)} \right\rfloor

$$

记得开 `__int128` 或多取模。

:::success[代码]

[ATcoder 提交记录](https://atcoder.jp/contests/abc460/submissions/76296606)。

```cpp
/*

Start Code At 2026-05-30 21:01:46 .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf , 1 , fread_cnt , stdin) , p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db    = double ;
using i128  = __int128 ;
using ll    = long long ;
using ldb   = long double ;
using uint  = unsigned int ;
using ui128 = unsigned __int128 ;
using ull   = unsigned long long ;

#define inline
//#define int long long

mt19937 rnd( chrono :: system_clock :: now() .time_since_epoch() .count() ) ;

const uint fread_cnt = 1 << 20 | 10 ;
const uint mod = 998244353 ;
const uint MN = 1e6 + 10 ;
const int inf = 1e9 + 7 ;
//const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template <typename T = int>
inline T read() 
{
	bool f = 0 ;  T x = 0 ;  char ch = gc() ;
	
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	
	return f ? -x : x ;
}


ull n , m ;

inline ull gcd (ull x , ull y) 
{
	while(x ^= y ^= x ^= y %= x) ;  // 很高级（划掉）的 gcd
	return y ;
}

inline ull gcd (ull x , ui128 y) 
{
	while(x ^= y ^= x ^= y %= x) ;
	return y ;
}

inline ull lcm (ull x , ull y) 
{
	return x / gcd(x , y) * y ;
}

inline uint qpow (ull a , ull b = mod - 2 , uint p = mod) 
{
	uint res = 1 ;
	
	a %= p ;
	while(b) 
	{
		if(b & 1)  res = res * a % p ;
		a = a * a % p , b >>= 1 ;
	}
	
	return res ;
}

inline ull sumpf (ull x , ull y) 
{
	-- x ;
	
//	y = (i128) y * (y + 1) % mod * (2 * y + 1) % mod * qpow(6) % mod ;
//	x = (i128) x * (x + 1) % mod * (2 * x + 1) % mod * qpow(6) % mod ;
	
	return (y + mod - x) % mod ;
}


inline bool solve() 
{
	
	cin >> n >> m ;
	
	ull lr = 1 , ans = 0 ;
	
	ui128 www = 10 ;
	for( ; www <= n ; www *= 10) 
	{
		ull r = www ;
		
		ull x = m / gcd(m , r - 1) ;
		
		ull res = n / x ;
		res %= mod ;
		res = (ui128) res * ((r - lr) % mod) % mod ;
		
		ans = (ans + res) % mod ;
		
		lr = r ;
	}
	
	www /= 10 ;
	
	if(n >= www) 
	{
		www *= 10 ;
		
		ui128 r = www ;
		
		ull x = m / gcd(m , r - 1) ;
		
		ull res = n / x ;
		res %= mod ;
		res = (ui128) res * ((n + 1 - lr) % mod) % mod ;
		
		ans = (ans + res) % mod ;
	}
	
	cout << ans << '\n' ;
	
	return 0 ;
}

signed main()
{
//	freopen(".in" , "r" , stdin) ;
//	freopen(".out" , "w" , stdout) ;
	
	cin.tie(0) -> sync_with_stdio(0) ;
	
//	system("fc .out .ans") ;
	
	int t = 1 ;   cin >> t ;   while(t --)  solve() ;
	
//	while(!solve()) ;
	
//	solve() ;
	
	return 0 ;
}
```

---

### 题解 3：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-31 13:18
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/nq649hap

比较简单的。

---

定义 $siz(x)$ 为 $x$ 在十进制下的位数。

那么拼接数字就是 $x\times 10^{siz(y)}+y\equiv x+y\pmod m$。

改写一下变成 $x\times(10^{siz(y)}-1)\equiv 0\pmod m$。

枚举 $k$ 作为位数，统计范围内合法 $x$ 的数量，算出 $siz(y)=k$ 的 $y$ 的数量，于是没了。

时间复杂度 $O(\log n)$。

```cpp
inline void solve(){
    int n=read(),m=read();
    int x=9,sum=10;
    int ans=0;
    while(sum/10<=n){
        int flc=min(n-sum/10+1,sum-sum/10);
        x%=m;
        if(x==0)ans=(ans+flc%mod*n%mod)%mod;
        else{
            int qwq=__gcd(m,x);
            int nx=m/qwq;
            ans=(ans+flc%mod*(n/nx))%mod;
        }
        sum*=10;
        x*=10;
        x+=9;
    }
    print(ans),puts("");
}
// 不论是谁，原本都没有打算要作恶。
// 大家都只是怀抱著再理所当然不过的小小心愿。
```

---

### 题解 4：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：_TwilightSnow_（UID 846041）
- 发布时间：2026-05-31 14:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/9luc3su8

赛时因爆 long long 调试 $40$ 分钟，怒失此题，因此写此题解。

破防了。

考虑将柿子转化为 $x + y \equiv x \times 10^{len_y} + y \pmod m$（$len_y$ 为 $y$ 的长度，例如 $123$ 的长度为 $3$）。那么，可以得到 $x \equiv x \times 10^{len_y} \pmod m$，即 $x \times (10^{len_y} - 1) \equiv 0 \pmod m$，等同于 $m | x \times (10^{len_y} - 1)$。那么考虑枚举 $len_y$，算出 $10^{len_y} - 1$ 与 $m$ 的最大公因数 $g$，那么剩下的 $\frac{m}{g}$ 就需要依靠 $x$ 凑出，设其为 $t$，所以 $x$ 就必定是 $t$ 的倍数，那么对数就是 $\lfloor \frac{n}{t} \rfloor \times (\min\{10^{len_y} - 1, n\} - 10^{len_y - 1} + 1)$（$x$ 的数量乘上 $y$ 的数量，因为最大只能取到 $n$，所以 $10^{len_y} - 1$ 要和 $n$ 取最小值），时间复杂度是 $\log$ 级的（因为有一个最大公因数）。

注意到这里如果 $n = 10^{18}$ 时长度为 $19$，而 $10^{19}$ 次方会爆 long long，所以我们考虑是用 __int128（其实不用也是可以的，只需要特判一下，但是我懒 qwq）。

:::success[Code]
```
#include <bits/stdc++.h> 
using namespace std; 
#define int long long 
#define rep(i, s, t) for (int i = s; i <= t; i++) 
#define pre(i, s, t) for (int i = s; i >= t; i--) 
const int MD = 998244353; 
int n, m; 
__int128 pw[20]; 
int gln(int x) { 
	int tot = 0; 
	while (x) tot++, x /= 10; 
	return tot; 
} 
void sol() { 
	cin >> n >> m; 
	int ln = gln(n), res = 0; 
	rep(i, 1, ln) { 
		__int128 g = __gcd((__int128)(pw[i] - 1), (__int128)m); 
		int t = (int)((__int128)m / g); 
		__int128 cnt = min(pw[i] - 1, (__int128)n); 
		__int128 a = ((__int128)n / t) % MD; 
		__int128 b = (cnt - pw[i - 1] + 1) % MD; 
		res = (res + (int)((a * b) % MD)) % MD; 
	} 
	cout << res << '\n'; 
} 
signed main() { 
	ios::sync_with_stdio(0); 
	cin.tie(0), cout.tie(0); 
	int t; cin >> t; 
	pw[0] = 1; 
	rep(i, 1, 19) pw[i] = pw[i - 1] * 10; 
	while (t--) sol(); 
	return 0; 
}
```
:::

不曾想，以前的不开 long long 见祖宗已经演化成了不开 __int128 见祖宗了吗？

---

### 题解 5：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：__pyx__（UID 991302）
- 发布时间：2026-05-31 10:14
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/9nwdctwo

再复习中考我要变成痴呆儿。  
红红红黑红紫紫。

---

$y$ 十进制下的位数为 $l$，则 $\mathrm{concat}(x, y) = x \times 10^l + y$。

那么 $ x \times 10^l + y \equiv x + y \pmod{M} $，即 $ x \times 10^l \equiv x \pmod{M} $，即 $ x \times (10^l-1) \equiv 0 \pmod{M} $。

考虑到与 $y$ 的关系只有 $l$ 的大小，直接枚举 $l$ 来算就行了。

差不多是这样吧。怎么算看代码会比较好理解。

::::success[code]
```cpp
#include<bits/stdc++.h>
#define int __int128
#define mod 998244353
using namespace std;
inline int read(){
	int x=0;char ch=getchar();
	int f=1;
	for(;ch>'9'||ch<'0';ch=getchar())if(ch=='-')f=-1;
	for(;ch>='0'&&ch<='9';){
		x=(x<<1)+(x<<3)+(ch^48);
		ch=getchar();
	}
	return x*f;
}
int ans=0;
signed main(){
	int t=read();
	while(t--){
		ans=0;
		int n=read(),m=read();
		int nn=n,w=0;
		while(nn){
			w++,nn/=10;
		}
		int ss=1;
		for(int i=1;i<=w;i++){
			ss*=10;
			int x=ss-1;
			int y=m/__gcd(m,x);
			int sum=(ss-ss/10)%mod;
			if(i==w)sum=(n-ss/10+1)%mod; 
			x=n/y;x%=mod; 
			ans+=sum*x%mod;
			ans%=mod;
		}
		cout<<(long long)ans<<'\n';
	}
	return 0;
}



```

::::

---

### 题解 6：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-05-31 16:08
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/anjb6692

$$
\gdef \updots {\substack{\cdot \hspace{0.6em}\\[-0.7em] \cdot \\[-0.7em]\hspace{0.6em} \cdot\\[-0.7em]}}
\gdef \so  { \implies }
\gdef \P   { \mathbb{P} }
\gdef \id  { \mathrm{id} }
\gdef \lcm { \mathrm{lcm} }
\gdef \or  { \mathbin{ \hbox{ \rm or } } }
\gdef \xor { \mathbin{ \hbox{ \rm xor } } }
\gdef \and { \mathbin{ \hbox{ \rm and } } }

\gdef \inv #1{ { #1 ^ {-1} } }

\gdef \abs #1{ \left \lvert #1 \right \rvert }

\gdef \paren #1{ \left \lparen #1 \right \rparen }
\gdef \brack #1{ \left \lbrack #1 \right \rbrack }
\gdef \brace #1{ \left \lbrace #1 \right \rbrace }
\gdef \ceil #1{ \left \lceil #1 \right \rceil }
\gdef \floor #1{ \left \lfloor #1 \right \rfloor }

\gdef \Vert #1{ \left \lVert #1 \right \rVert }
\gdef \vector #1#2{ \begin{bmatrix} #1 \\ #2 \end{bmatrix} }

% \gdef \FirstStirling #1#2{ \begin{bmatrix} #1 \\ #2 \end{bmatrix} }
% \gdef \SecondStirling #1#2{ \begin{Bmatrix} #1 \\ #2 \end{Bmatrix} }

\gdef \zc #1#2{\lfloor\frac{#1}{#2}\rfloor}
\gdef \dzc #1#2{\lfloor\dfrac{#1}{#2}\rfloor}
\gdef \eps {\varepsilon}
\gdef \ph {\varphi}
\gdef \ba {\begin{aligned}}
\gdef \ea {\end{aligned}}
\gdef \lcm {\mathrm{lcm}}

\gdef \d {\cdot}
\gdef \etc {\cdots}
\gdef \Etc {\cdots\cdots}
\gdef \O {\mathcal{O}}
\gdef \w {\omega}
\gdef \sl {\displaystyle}
\gdef \inv {^{-1}}
\gdef \bc {\begin{cases}}
\gdef \ec {\end{cases}}
$$

$x$ 的位数为 $\floor{\lg x}+1$。

那么 $\operatorname{concat}(x,y)=x\left(\floor{\lg y}+1\right)+y$。

$$\ba x\left(\floor{\lg y}+1\right)+y&\equiv x+y\pmod m\\x(\floor{\lg y}+1)&\equiv x\pmod m\\x\floor{\lg y}&\equiv 0\pmod m\ea$$


于是可以枚举 $l=\floor{\lg y}$，则：

$$\bc xl\equiv 0\pmod m\\x\le n\ec$$

$$\ba xl&=km\\x&=\dfrac{km}l\\x&=\dfrac{ka\d\gcd(m,l)}{b\d \gcd(m,l)}\quad(\gcd(a,b)=1)\\x&=\dfrac{bt\d a}{b}=at\\x&=t\d \dfrac{m}{\gcd(m,l)
}\ea$$
$$\ba t\d \dfrac{m}{\gcd(m,l)}\le n\\
t\le\floor{\dfrac{n\gcd(m,l)}{m}}\ea $$
$t$ 的可能数即为 $x$ 的可能数。注意需要满足 $t\ge 1$。


最后乘上 $\min(n,10l -1)-l+1$，表示 $\floor{\lg y+1}=l$ 的 $y$ 数量。
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int __int128
#define endl '\n'
constexpr int mod=998244353;
int gcdll(int a,int b){
    if(b==0)return a;
    return gcdll(b,a%b);
}
signed main() 
{
    int T;
    long long readT;
    cin>>readT;
    T=readT;
    while(T--){
        int n,m;
        long long readn,readm;
        cin>>readn>>readm;
        n=readn,m=readm;
        int ans=0;
        for(int y=1;y<=n;y*=10){
            ans+=n*gcdll(y*10-1,m)/m%mod*max((__int128)0,(min(n,y*10-1)-y+1)%mod)%mod;
            ans%=mod;
        }
        long long wans=ans;
        cout<<wans<<endl;
    }
    
    return 0;
}

```

---

### 题解 7：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：wanghuwang666（UID 1179108）
- 发布时间：2026-05-31 13:52
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/kokfopin

题意：给定 $N$ 和 $M$，找到 $x,y\in[1,N]$ 满足 $\operatorname{concat} (x,y)\equiv x+y \pmod{M}$ 的对数喵。

首先 $\operatorname{concat}(x,y)=x\times10^{\operatorname{sum}(y)}+y$，$\operatorname{sum}(y)$ 表示 $y$ 十进制下的位数喵。所以可以推式子喵。

$$
x\times10^{\operatorname{sum}(y)}+y\equiv x+y \pmod{M}\Longrightarrow 
(10^{\operatorname{sum}(y)}-1)x\equiv 0 \pmod{M}
$$

我们枚举 $a=10^{\operatorname{sum}(y)}-1$ 喵，计算的就是同余方程 $ax\equiv 0 \pmod{M}$ 中 $x$ 的解的个数喵，再乘上满足 $\operatorname{sum}(y)$ 等于我们枚举的定值的 $y$ 的个数喵，加到答案里喵。

因为 $ax\equiv 0 \pmod{M}\Longrightarrow ax+My'=0$，记 $d=\gcd(a,M)$，这个二元一次方程很特殊，$x$ 的通解为 $x=k\dfrac{M}{d}(k\in \mathbb{Z} )$，所以解要满足下面的条件喵。

$$
1\le k\dfrac{M}{d}\le N\Longrightarrow 1\times\dfrac{d}{M}\le k\le N\times\dfrac{d}{M}
\Longrightarrow 1\le k\le N\times\dfrac{d}{M}
$$

而 $y$ 的个数就是满足位数为 $\operatorname{sum}(y)$ 的数的个数（即一位数的个数，两位数的个数……）可以很简单地求出喵。

::::success[核心代码]
```cpp
void solve(){
	__int128 n,m;
	read(n);read(m);
	int t=sum(n);
	__int128 k=1;
	__int128 ans=0;
	for(int i=1;i<=t;i++){
		k*=(__int128)10;
		__int128 d=gcd(k-1,m);
		__int128 l=1;
		__int128 r=d*n/m;
		ans+=(r-l+1)*(min(n,k-1)-k/10+1)%998244353;
		ans%=998244353;
	}
	prin(ans);
	putchar('\n');
}
```
::::

---

### 题解 8：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-05-31 11:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/92zqamhy

我们令 $y$ 在十进制下的长度为 $|y|$。根据进制，我们可以表示 $\mathrm{concat}(x,y)=x \times 10^{|y|}+y$。根据 $\mathrm{concat}(x,y)\equiv x + y \pmod{M}$，得：
$$
x \times 10^{|y|}+y\equiv x + y \pmod{M}
$$
两边同时减去 $y$ 得：
$$
x \times 10^{|y|}\equiv x \pmod{M}
$$
将右边的 $x$ 移到左边：
$$
x \times (10^{|y|}-1)\equiv 0 \pmod{M}
$$
可以发现 $x$ 的选取情况与 $y$ 无关，只需要枚举 $|y|$。记当前的 $|y|$ 为 $d$，$y\in[10^{d-1},\mathrm{min}(10^d-1,N))$，记 $L=10{d-1}$，$R=\mathrm{min}(10^d-1,N)$。记 $g=\mathrm{gcd}(10^d-1,m)$，则 $|y|$ 为 $d$ 时的情况数为 $(R-L+1)\times (N \div (M\div g))$。只需每次累加即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int unsigned long long
int T, mod = 998244353, p10[20];
signed main()
{
	p10[0] = 1;
	for (int i = 1; i <= 19; i ++ ) p10[i] = p10[i - 1] * 10;
	cin >> T;
	while (T -- )
	{
		int n, m;
		cin >> n >> m;
		int ans = 0;
		for (int i = 1; i <= 19; i ++ )
		{
			int l = p10[i - 1];
			int r = min(p10[i], n + 1);
			if (l >= r) continue;
			int g = __gcd(p10[i] - 1, m);
			ans = (ans + ((r - l) % mod) * ((n / (m / g)) % mod)) % mod;
		}
		cout << ans << endl;
	}
	return 0;
}
```

---

### 题解 9：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：ZhangShao111（UID 2082156）
- 发布时间：2026-05-31 18:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lzvlzs42

在[此](https://blog.csdn.net/ZhangShao0607/article/details/161568982)食用更佳

# Solution

令 $w$ 为 $y$ 在十进制下的位数，即 $w=\lfloor \lg y \rfloor+1$，则 $\text{concat}(x,y)=x \times 10^w+y$。由 $\text{concat}(x,y)\equiv x+y$（$\text{mod}$ $M$）得

$$
\begin{aligned}
M \mid (\text{concat}(x,y)-x-y) & \Rightarrow M \mid (x \times 10^w-x) \\
& \Rightarrow M \mid x(10^w-1) \\
& \Rightarrow \frac{M}{\gcd(M,10^w-1)} \mid x
\end{aligned}
$$

即符合条件的 $x$ 的个数 $\lfloor \frac{N \gcd(M,10^w-1)}{M} \rfloor$ 仅与 $w$ 有关。而满足 $w=\lfloor \lg y \rfloor+1$ 的 $y$ 个数为 $10^w-10^{w-1}$，且需满足 $y \le N$，故当 $y$ 位数为 $w$ 时，答案 $\text{ans}_w=\lfloor \frac{N \gcd(M,10^w-1)}{M} \rfloor (\min(N,10^w-1)-(10^{w-1}-1))$。从 $1$ 到 $\lfloor \lg N \rfloor+1$ 遍历 $w$，并将答案累加。

当 $w$ 取 $\lfloor \lg N \rfloor+1$ 时，$10^w$ 可以达到 $10^{\lfloor \lg N \rfloor+1}=10^{\lfloor \lg N \rfloor} \times 10 \approx 10N \le 10^{19}$，所以记得开 $\text{unsigned long long int}$。

# Code

```cpp
#include<bits/stdc++.h>
#define int unsigned long long
using namespace std;
const int mod=998244353;
int n,m,ans;
int gcd(int x,int y){
    if(!y) return x;
    return gcd(y,x%y);
}
void solve(){
    ans=0;
    cin>>n>>m;
    for(int i=1,now=1;now<=n;i++,now*=10){
        int w=gcd(m,now*10-1);
        int k=m/w;
        ans+=(n/k)%mod*((min(n,now*10-1)-now+1)%mod)%mod,ans%=mod;
    }
    cout<<ans<<"\n";
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    int t;
    cin>>t;
    while(t--){
        solve();
    }
    return 0;
}
```

---

### 题解 10：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：bcbgszyzh（UID 726902）
- 发布时间：2026-05-31 18:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wmp2v6hy

赛时没调出来，要掉大 Rating 了（悲）。
## 思路
思维题。设正整数 $N$ 的位数为 $lena$ 位，我们令循环变量 $i$ 从 $1$ 到 $lena$。则 $\text{concat}(a,b)=10^{i}\times a+b$ 除以 $M$ 的余数和 $a+b$ 除以 $M$ 的余数相同，则 $10^{i}\times a+b-(a+b)=10^{i}\times a+b-a-b=(10^{i}-1)\times a$ 能被 $M$ 整除。所以 $999\cdots 9\times a$ 能被 $M$ 整除（$9$ 的个数是 $i$ 个）。我们让 $N$ 除以 $N$ 和 $999\cdots 9\times a$ 的最大公约数（$9$ 的个数是 $i$ 个），再用容斥原理计算出在恰好 $i$ 位的正整数中可以被除完最大公约数后的 $N$ 整除的个数即可。时间复杂度 $\mathcal{O}(T)$。
## 代码
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
int main(){
  long long t;
  scanf("%lld",&t);
  while(t--){
    long long n,m;
    scanf("%lld%lld",&n,&m);
    __int128 N=n,M=m;
    __int128 sum=0,x=1;
    __int128 zeroinint128=0;
    for(int i=1;i<=20;++i){
      sum=(sum+n/(m/__gcd(M,10*x-1))*max(zeroinint128,min(n-x+1,9*x)))%998244353;
      x*=10;
    }
    printf("%lld\n",(long long)sum%998244353);
  }
	return 0;
}
```

---

### 题解 11：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：Xue_Zhoujun_RhF6（UID 1341270）
- 发布时间：2026-05-31 12:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kguo55me

# 题解 [ABC460E] x + y ≡ x + y

## 题意简述

给定 $T$ 组数据，每组数据有正整数 $N,M$，求模 $998244353$ 意义下满足 $1 \le x, y \le N$ 与 $\operatorname{concat}(x,y)\equiv x+y \pmod M$ 的正整数对 $x,y$ 的个数，其中 $\operatorname{concat}(x,y)$ 表示将 $x$ 与 $y$ 拼接后的数。

## 数学推导

设 $y$ 有 $l$ 位，则有：$\operatorname{concat}(x,y)=10^l x+y$。

代入同余式：$10^l x+y\equiv x+y \pmod M$。

化简：$10^l x\equiv x \pmod M$。

即：$(10^l-1) x\equiv 0 \pmod M$。

所以知道了 $y$ 的位数就能算出 $x$ 的解的个数。

注意到 $y\le 10^{18}$，考虑枚举 $y$ 的位数 $l$。

- 对于固定了 $l$ 的 $x$ 的解数 $\mathrm{cnt}_x$

设 $S=10^l-1$，则有 $Sx\equiv 0 \pmod M$。

令 $G=\gcd\left(S, M\right)$，有 $\frac SG x\equiv 0 \pmod {\frac MG}$，即 $\frac MG\mid \frac SG \times x$。

根据 $\gcd$ 的性质，此时必有 $\frac SG\perp \frac MG$，所以 $x$ 必须为 $\frac MG$ 的倍数。

显然，对于 $1\le x\le N$，合法的 $x$ 共有 $\left\lfloor\frac{N}{M/G}\right\rfloor$ 个。

- 对于位数为 $l$ 的 $y$ 的个数 $\mathrm{cnt}_y$

容易想到固定位数 $y$ 的闭区间上限为 $\min\left(N, 10^l-1\right)$，下限为 $10^{l-1}$。

所以个数为：$\min\left(N, 10^l-1\right)-10^{l-1}+1$。

---

综上，设 $N$ 的位数为 $L$，枚举每个 $1\le l\le L$，其对答案的贡献为：

$\left\lfloor\frac{N}{M/ \gcd (10^l-1, M)}\right\rfloor\times\left(\min\left(N, 10^l-1\right)-10^{l-1}+1\right)$。

## 实现细节

1. $y$ 最大有 $19$ 位，会溢出 `long long`。
2. 每次相乘前取模。

## 复杂度分析

### 空间复杂度

仅使用常数个变量，为 $\mathcal O(1)$。

### 时间复杂度

一次 `__gcd` 的复杂度为 $\mathcal O(\log M)$，枚举次数为 $O(\log N)$，所以总时间复杂度为 $\mathcal O\left(T\log N\log M\right)$。

## 关键代码

```cpp
using I = __int128; 
auto solve(I N, I M)  {
  I L = to_string((long long)N).size(); 
  I ans=0, baseMax=10, baseMin=1; 
  for (int l=1; l<=L; ++l, baseMax*=10, baseMin*=10) {
    I cnt_y=(min(N, baseMax-1)-baseMin+1)%MOD; 
    I cnt_x=N/(M/__gcd(baseMax-1, M))%MOD; 
    ans=(ans+cnt_x*cnt_y%MOD)%MOD; 
  }
  return ans; 
}
```

## 后记

为数不多的赛时思路就很顺的 ABC E。

---

### 题解 12：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：Hungry_STS（UID 1208635）
- 发布时间：2026-05-31 18:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hvkwbsn3

# [ABC460E] x + y ≡ x + y
## 题意简述
给你一个范围 $[1,N]$，让你求二元组 $(X,Y)$ 的数量，满足以下条件：

1. $X,Y \in [1,N]$。
2. $X$ 与 $Y$ 在十进制下顺序连接起来的数与 $X+Y$ 对于模 $M$ 同余。

方案数对 $998244353$ 取模。

## 思路讲解
前置芝士：基本的数论与排列组合知识。

考虑到设 $l_Y$ 为 $Y$ 在十进制下的长度，那么题目给的关系式就相当于 $X \times 10^{l_Y}+Y \equiv X+Y \pmod M$。

容易发现这个式子就可以继续化成 $X \times 10^{l_Y} \equiv X \pmod M$，由同余的定义知，这就意味着 $M | X \times (10^{l_Y}-1)$。

继续转化，设 $g=\gcd(M,10^{l_Y}-1)$，那么条件又可以变成 $\frac{M}{g} | X$。

:::success[证明]{open}
因为 $g$ 已经把 $M$ 与 $10^{l_Y}-1$ 的所有公因数提出来了，所以 $\frac{M}{g}$ 这部分因数只能被包含在 $X$ 里。 
:::

考虑到只有 $l_Y$ 范围比较小，考虑枚举 $l_Y$，那么就可以轻松求出 $\frac{M}{g}$，此时 $X$ 的方案数既为 $\lfloor \frac{N}{M/g} \rfloor$，最后再乘上 $Y$ 的方案数累加起来就行了。

:::warning
因为 $N$ 最大是 $19$ 位的，所以说求 $10^{l_Y}-1$ 一定要记得开 unsigned long long，不然可能会爆（我没试过，但应该会卡）。
:::

## AC Code
:::success[AC Code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define ull unsigned long long
#define MSOD
//#define READ_IN_FILE
#define endl '\n'
#define FAST ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
using namespace std;
const int N=2e5+10,MOD=1e9+7,inf=0x3f3f3f3f;
const ull P=998244353;
double mylog(int x,int y)
{
	return log(x)/log(y);
}
long long qpow(long long a,long long b,long long mod=LLONG_MAX)
{
	long long num=1;
	while(b)
	{
		if(b&1)num=num*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return num;
}
ull n,m,ans,k;
void solve()
{
	ans=0,k=0;
	cin>>n>>m;
	int tmp=n;
	while(tmp)k++,tmp/=10;
	ull p10=1;
	for(int i=1;i<=k;i++)
	{
		p10*=10;
		ull num=m/__gcd(m,(p10-1)%m);
		ull cnta=((num<=n)?(n/num):0)%P,cntb=((min(n,p10-1)>=p10/10)?(min(n,p10-1)-p10/10+1):0)%P;
		ans=(ans+cnta%P*cntb%P)%P;
	}
	cout<<ans<<'\n';
}
signed main()
{
	FAST
#ifdef READ_IN_FILE
	freopen(".in","r",stdin);
	freopen(".out","w",stdout);
#endif
	int _T_=1;
#ifdef MSOD
	cin>>_T_;
#endif
	while(_T_--)solve();
	return 0;
}
```
:::

---

### 题解 13：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：xixisuper（UID 580107）
- 发布时间：2026-05-31 15:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rrict0vd

简单题。

## 思路

首先我们不妨把题目中定义的 $\text{concat(a,b)}$ 转写成 $a\times10^{\left\lceil\log_{10}(b+1)\right\rceil}+b$，容易得知这两者是等价的。

那么问题变成了，找到所有 $x,y\in [1,N]\cap\N$ 的数对 $(x,y)$，满足条件：

$$
x\times10^{\left\lceil\log_{10}(y+1)\right\rceil}+y\equiv x+y\pmod M
$$

一眼便看出这个东西实际上对 $y$ 只有一个在十进制下数码位数的限制，所以我们直接枚举这个长度 $k$，显然可以很轻松的算出十进制下长为 $k$ 的数的个数。

那么只剩下 $x$ 的部分了，现在问题转变为，在已知 $k$ 的情况下，满足下述条件的 $x$ 有多少个：

$$
10^kx\equiv x\pmod M
$$

移项可得：

$$
(10^k-1)x\equiv0\pmod M
$$

所以左侧的数是 $M$ 的倍数。统计这样的 $x$ 也很简单，我们只需要得到 $g=\gcd(10^k-1,M)$，那么就可知 $x$ 必定是 $\frac{M}{g}$ 的倍数，也就有 $\left\lfloor\frac{Ng}{M}\right\rfloor$ 个。

把每种 $k$ 下 $x$ 的个数与 $y$ 的个数依乘法原理乘起来再相加即是答案。

最后归到时间复杂度分析，需要枚举数码长度和求 $\gcd$，故时间复杂度是 $O(T\log N\log M)$ 的，显然可以通过。

## 代码

[Accept Submission.](https://atcoder.jp/contests/abc460/submissions/76267562)

---

### 题解 14：AT_abc460_e 题解

- 作者：zifuneko（UID 868157）
- 发布时间：2026-05-31 11:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m3c7n8ci

## 题意

求出不大于 $N\ (1\le N\le10^{18})$ 的正整数对 $(x,y)$ 的个数模 $998244353$，使得

$$
\mathrm{concat}(x, y) \equiv x + y \pmod{M}
$$

其中 $\mathrm{concat}(x,y)$ 指将 $y$ 拼接到 $x$ 后面。

## 分析

这是一道**数学**题。

不妨设 $d(y)$ 表示 $y$ 的十进制**位数**。则原式 $\mathrm{concat}(x, y) \equiv x + y \pmod{M}$ 可以表示为
$$
x \cdot 10^{d(y)} + y \equiv x + y \pmod{M}
$$
根据同余式线性运算，消掉 $y$
$$
x \cdot 10^{d(y)} \equiv x \pmod{M}
$$
移项
$$
x \cdot 10^{d(y)} - x \equiv 0  \pmod{M}
$$
提取公因式
$$
(10^{d(y)} - 1)\cdot x \equiv 0  \pmod{M}
$$

> 同余式除法约分性质（来自 OIWiki）
>
> ![](https://cdn.luogu.com.cn/upload/image_hosting/iyn5rohs.png)
>
> 换言之（来自百度）
>
> ![](https://cdn.luogu.com.cn/upload/image_hosting/hiiihv9o.png)

利用此性质，系数化为 $1$ 后得到
$$
x \equiv 0 \pmod{\dfrac{M}{\gcd(M,10^{d(y)} - 1)}}
$$
由于 $x \le N$，故满足条件的 $x$ 的数量为（$x$ 的贡献）
$$
\left\lfloor \dfrac{N}{M/\gcd(M,10^{d(y)} - 1)} \right\rfloor
$$
$x$ 的贡献考虑完了，考虑 $y$ 的贡献，即 $d(y)$ 位的 $y$ 有多少个？

【回答】即区间为 $[10^{d(y)-1},10^{d(y)}-1]$ 的，但不能超过 $N$。所以 $y$ 的贡献为
$$
\min(N,10^{d(y)}-1)-10^{d(y)-1}+1
$$
因此，我们化简后 $x$ 的贡献和 $y$ 的贡献均**仅由** $y$ 中的位数 $d(y)$ 决定。根据 $1 \leq N \leq 10^{18}$ 那么位数就 $1\le d(y)\le19$，很小考虑直接枚举 $d(y)$ 统计答案。铺垫了这么多，答案即为每位 $x$ 的贡献与 $y$ 的贡献的乘积和，即
$$
\boxed{
\sum_{k=1}^{d(N)}
(\min(N,10^{k}-1)-10^{k-1}+1)
\left\lfloor 
\dfrac{N}{M/\gcd(M,10^{k} - 1)} 
\right\rfloor
\bmod 998244353}
$$
但还要处理一些细节溢出的问题，由于需要预处理 $10^{19}$ 以统计 $19$ 位数，因此 long long 不够，需要 unsigned long long，并且 $x$ 的贡献和 $y$ 的贡献相乘可能会爆 ULL，这里我使用 __int128 处理。

## 实现

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int unsigned long long

const int MOD = 998244353;
signed main()
{
    int T; cin >> T;
    vector<int> p(20); // 预处理 10^k
    p[0] = 1; for(int i = 1; i <= 19; i++) p[i] = p[i - 1] * 10;
    while(T--)
    {
        int N, M, ans = 0; 
        cin >> N >> M;
        for(int k = 1; k <= 19; k++)
        {
            if(p[k - 1] > N) break;
            int cntX = N / (M / __gcd(M, p[k] - 1)); // x 的贡献
            int cntY = min(N, p[k] - 1) - p[k - 1] + 1; // y 的贡献
            ans = (ans + (__int128)cntX * cntY % MOD) % MOD;
        }
        cout << ans << endl;
    }
    return 0;
}
```

---

### 题解 15：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-05-31 06:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kjm2uqoh

首先，这个 $\operatorname{concat}(x,y)$ 看上去就很恶心，所以我们要把它表示成代数的形式，然后就得到了这样一个公式：

$$\operatorname{concat}(x,y)=x \times 10^{\lfloor\log_{10}y\rfloor+1}+y$$

要求的是满足 $x+y \equiv \operatorname{concat}(x,y) \pmod M$ 的 $x,y$ 的数量，展开 $\operatorname{concat}(x,y)$，得：

$$x+y \equiv x \times 10^{\lfloor\log_{10}y\rfloor+1}+y \pmod M$$

左右两边同时减去 $y$，得：

$$x \equiv x \times 10^{\lfloor\log_{10}y\rfloor+1} \pmod M$$

移向，得：

$$x \times (10^{\lfloor\log_{10}y\rfloor+1}-1) \equiv 0 \pmod M$$

也就是说 $(x,y)$ 满足题目要求的充要条件是 $x \times (10^{\lfloor\log_{10}y\rfloor+1}-1)$ 是 $m$ 的倍数。

结论：$x$ 是 $\frac{m}{\gcd(10^{\lfloor\log_{10}y\rfloor+1}-1,m)}$ 的倍数。

那么我们枚举 $v=\lfloor\log_{10}y\rfloor$，满足要求的 $x$ 会有 $\lfloor\frac{n}{\frac{m}{\gcd(10^{v+1}-1,m)}}\rfloor$ 个，满足要求的 $y$ 有 $\min(n+1,10^{v+1})-10^v$ 个，把这俩值乘起来就是答案。

最终答案：

$$$\sum\limits_{v=0}^{\lfloor\log_{10}n\rfloor}\lfloor\frac{n}{\frac{m}{\gcd(10^{v+1}-1,m)}}\rfloor \times \min(n+1,10^{v+1})-10^v$$$

[AC Code](https://atcoder.jp/contests/abc460/submissions/76270945)：

```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;
using u64 = unsigned long long;
using u32 = unsigned;

using i128 = __int128;
using u128 = unsigned __int128;

mt19937_64 mrand((u64)random_device{}() << 32 ^ random_device{}() ^
	chrono::high_resolution_clock::now().time_since_epoch().count());
template<class T = i64,class T2>T rnd(T l,T2 r){
return uniform_int_distribution<T>(l,r)(mrand);}

constexpr int mod = 998244353;

int main (){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);

	int T;
	cin >> T;

	for (;T--;){
		i64 n,m,ans = 0;
		cin >> n >> m;

		for (i64 i = 1;i <= n;i *= 10){
			//x=x*i*10(mod m)
			ans = (ans + n / (m / __gcd((i % m * 10 % m - 1 + m) % m,m)) % mod * 1LL * ((min(n + 1,min(n + 1,i * 5) * 2) - i) % mod)) % mod;
			if (i > n / 10) break;
		}

		cout << ans << '\n';
	}
}
```

---

### 题解 16：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-05-31 19:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zhcyywcs

## 题意简述
定义 $\operatorname{concat}(a,b)$ 表示 $a$ 和 $b$ 在十进制下拼接所得的新数。给定 $n,m$，求有多少对 $(a,b)$ 满足：

- $1 \le a,b \le n$。
- $\operatorname{concat}(a,b) \equiv a + b \pmod m$。

## 思路
令 $k = \lfloor \lg b \rfloor + 1$，则 $\operatorname{concat}(a,b) = 10^ka + b$。

考虑枚举 $k$，原条件等价于 $m \mid (10^k - 1)a$ 且 $10^{k-1} \le b \le \min\{10^k-1,n\}$。

对于 $a$，由于 $10^k - 1$ 已经贡献了 $m$ 的因数 $\gcd(m,10^k-1)$，$a$ 需要贡献剩余的因数 $\frac{m}{\gcd(m,10^k-1)}$，即 $\frac{m}{\gcd(m,10^k-1)} \mid a$。总方案数为 $\lfloor \frac{n \gcd(m,10^k-1)}{m} \rfloor$。

对于 $b$，由于 $10^{k-1} \le b \le \min\{10^k-1,n\}$。当 $10^{k-1} > n$ 时不合法，否则方案数为 $\min\{10^k-1,n\} - 10^{k-1} + 1$。

根据乘法原理将 $a$ 和 $b$ 的方案数相乘即得到 $k$ 一定时的答案。根据加法原理，对于所有 $k$ 将答案相加即可。时间复杂度为 $O(\lg n \log m)$。

## 代码
注意开 `unsigned long long`。
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = unsigned long long;
constexpr ll MOD = 998244353;
ll gcd(ll a, ll b) { return b == 0 ? a : gcd(b, a % b); }
int t;
ll n, m;
ll pw[20]; // 预处理 10^k
ll ly, hy, q, ans;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  pw[0] = 1;
  for (int i = 1; i <= 19; i++)
    pw[i] = pw[i - 1] * 10;
  cin >> t;
  while (t--) {
    cin >> n >> m;
    ans = 0;
    for (int k = 1; k <= 19; k++) {
      ly = pw[k - 1];
      hy = min(n, pw[k] - 1);
      if (ly > hy) // 边界条件
        continue;
      q = m / gcd(m, pw[k] - 1);
      ans = (ans + (hy - ly + 1) % MOD * ((n / q) % MOD) % MOD) % MOD;
    }
    cout << ans << '\n';
  }
}
```

---

### 题解 17：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：Hsl_Beat（UID 816987）
- 发布时间：2026-05-31 10:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wiwwmx4h

我说 E 题比 D 题简单应该没人有意见。

我们来看看题目的要求：

$$
x \times 10^k + y \equiv x + y \pmod{m}
$$

这里 $k$ 是 $y$ 的位数，然后我们把两边减去 $y$，然后把 $x$ 挪过去：

$$
x \times (10 ^ k - 1) \equiv 0 \pmod{m}
$$

那么 $m$ 除掉 $\gcd(m, 10^k - 1)$ 之后， $x$ 必定是这个东西的倍数，这其实也等价于：

$$
x \equiv 0 \pmod{m / \gcd(m, 10^k - 1)}
$$

到这里做法就很简单了，我们只需要枚举 $y$ 的位数 $k$，可以得到 $y$ 当前的范围，并且 $x$ 的取值显然就有 $\lfloor \frac{n}{m / \gcd(m, 10^k - 1)} \rfloor$ 种，两个乘一乘就好。

注意会爆 ll。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int unsigned long long // 偷懒
const int mod = 998244353;
void solve()
{
    int n, m;
    cin >> n >> m;
    int ans = 0, tp = 1;
    for (int i = 1; i <= 19; i++) {
        int lb = tp;
        if (lb > n) {
            break;
        }
        tp *= 10;
        int rb = tp - 1;
        if (rb > n) {
            rb = n;
        }
        ans = (ans + ((n / (m / (int)__gcd(tp - 1ll, m))) % mod) * ((rb - lb + 1ll) % mod) % mod) % mod;
    }
    cout << ans << '\n';
}
signed main()
{
    int T;
    cin >> T;
    while (T--) {
        solve();
    }
    return 0;
}
```

---

### 题解 18：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：Amoribus（UID 935976）
- 发布时间：2026-05-31 10:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zp5nx7lw

考虑 $y$ 的位数 $len$。

$$x\times 10^{len}+y \equiv x+y\pmod m\\x\times (10^{len-1})\equiv 0\pmod m$$

枚举 $len$，对于一个 $len$，$y\in S_1=[10^{len-1},\min(n,10^{len}-1)]$。令 $k=\dfrac{m}{\gcd(10^{len-1},m)}$，则 $x\in S_2=\{x=tk|x\leq n,t\geq 1\}$。

只要对于所有 $len$，求出 $|S_1|\times |S_2|$ 的和即可。

注意 $len$ 可能达到 $19$，要用 __int128。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int __int128
#define rep(x,y,z) for(int x=y;x<=z;x++)
const int mod=998244353;
int T,n,m;
int pw[29];
inline int read(){
	int w=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9'){
		if(c=='-') f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9') w=w*10+c-'0',c=getchar();
	return w*f;
}
inline void write(int x){
	if(x<0) putchar('-'),x=-x;
	if(x<10) putchar(x+'0');
	else write(x/10),putchar(x%10+'0');
}
void solve(){
	n=read(),m=read();
	pw[0]=1;
	rep(i,1,19) pw[i]=pw[i-1]*10;
	int mxl=to_string((long long)n).size();
	int ans=0;
	rep(i,1,mxl){
		int k=__gcd(pw[i]-1,m);
		int t=m/k;
		ans=(ans+(n/t)%mod*((min(n,pw[i]-1)%mod+mod-pw[i-1]%mod+1)%mod)%mod)%mod;
	}
	write(ans);
	puts("");
}
signed main()
{
	T=read();
	while(T--) solve();
	return 0;
}
```

---

### 题解 19：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-05-31 09:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/50p8tj61

设 $\operatorname{len}(y)$ 为 $y$ 在十进制下的位数。

原来的条件变为 $x \cdot 10^{\operatorname{len}(y)} + y \equiv x+y \pmod M$，简单转化为 $x \cdot (10^{\operatorname{len}(y)} - 1) \equiv 0 \pmod M$。

经典结论：方程 $p \cdot x \equiv 0 \pmod M$ 满足 $1\le x \le N$ 的整数解有 $\left\lfloor \dfrac{N \cdot \gcd(p,M)}{M} \right\rfloor$ 个。

于是枚举 $t=\operatorname{len}(y)$，这样的 $y$ 共有 $\min(N,10^t-1)-10^t+1(N \ge 10^t)$ 个。这样的 $x$ 共有 $\left\lfloor\dfrac{N \cdot \gcd(10^t-1,M)}{M}\right\rfloor$ 个，乘起来即可。

submisson: <https://atcoder.jp/contests/abc460/submissions/76270884>

---

### 题解 20：题解：AT_abc460_e [ABC460E] x + y ≡ x + y

- 作者：medal_dreams（UID 1271321）
- 发布时间：2026-05-31 09:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gmpy64v8

赛时想错了差点写出来。

### 简要题意

> 给定 $n,m$，求有多少个二元组 $(x,y)$ 满足 $1 \le x, y \le n$ 且 $x \times 10^{\left\lfloor \log_{10} y + 1 \right\rfloor} + y \equiv x + y \pmod m$。

### 思路

考虑化简式子，我们有：

$$
x \times 10^{\left\lfloor \log_{10} y + 1 \right\rfloor} + y \equiv x + y \pmod m
\\
x \times 10^{\left\lfloor \log_{10} y + 1 \right\rfloor} \equiv x \pmod m
\\
x \times (10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1) \equiv 0 \pmod m
$$

所以我们有 $m | x \times (10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1)$。

直接枚举 $x$ 是不优的，发现 $y$ 我们只在乎 $10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1$，其实也就是 $9,99,999,\cdots$。

所以我们可以枚举 $10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1$，此时选择 $y$ 的可能个数就是 $\min(n,10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1) - \left\lfloor\frac{(10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1)}{10} \right\rfloor$，让 $m$ 除以 $\gcd(m, 10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1)$，设这个数为 $k$，我们只需要找 $\sum_{i | k \land 1 \le i \le n} 1$ 了，这个的个数就是 $\left\lfloor \frac{n}{k} \right\rfloor$。

所以每一次枚举的答案就是 $\left\lfloor \frac{n}{k} \right\rfloor \times \min(n,10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1) - \left\lfloor\frac{(10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1)}{10} \right\rfloor$。

注意取模和因为数太大，可能要开 `__int128` 即可。

然后因为可能有 $n = 15$，但枚举到 $99$ 这种情况，这样也存在 $6$ 个 $y$ 满足 $10^{\left\lfloor \log_{10} y + 1 \right\rfloor} - 1 = 99$，所以枚举上界应该是 $n \times 10$。

### 代码

<https://atcoder.jp/contests/abc460/submissions/76287968>

---

### 题解 21：AT_abc460_e x + y ≡ x + y

- 作者：xiaoyang222（UID 1220111）
- 发布时间：2026-05-31 07:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lfq0hu1r

记 $c_x$ 表示 $x$ 的位数，$t_x=10^{c_x}$，那么 $\mathrm{concat}(a,b)=a \times t_b + b$。

那么原式转换为 $x \times t_y + y \equiv x + y \pmod{M}$。$y$ 消掉，$x$ 挪到左边，得 $x \times (t_y-1)\equiv 0 \pmod{M}$。

发现只和 $y$ 的位数有关，那么考虑枚举 $y$ 的位数。由于右边是 $0$，所以 $x$ 必然是 $\dfrac{M}{\gcd(t_y-1,M)}$ 的某个倍数。然后就做完了，小心取模。

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
#include <cmath>
using namespace std;
typedef __int128 ll;
const int MOD=998244353;
const int N=1e5+5;
ll gcd(ll a,ll b){
	return b==0?a:gcd(b,a%b);
}
ll pow2(ll a,int b){
	ll ans=1;
	while (b){
		ans*=a;
		--b;
	}
	return ans;
}
void solve(){
	ll n,m;long long a,b;
	cin >> a >> b;
	n=a,m=b;
	int t=0;ll l,r,d;
	for (;pow2(10,t)<=n;++t);
	ll ans=0;
	for (int i=1;i<=t;++i){
		l=pow2(10,i-1);r=min(n,pow2(10,i)-1);
		d=m/gcd(m,pow2(10,i)-1);
		ans=(ans+(n/d)%MOD*((r-l+1)%MOD)%MOD)%MOD;
	}
	cout<<(long long)ans<<"\n";
}
//y实际值无关，与位数有关
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	int t;
	cin >> t;
	for (int i=0;i<t;++i) solve();
	cout.flush();
	return 0;
}
```

---

