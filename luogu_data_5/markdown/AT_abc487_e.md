# AT_abc487_e [ABC487E] D//v//sible

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 二分, 数论, 欧拉降幂, 欧拉函数
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc487_e

## 题目描述

以下の条件をすべて満たす正の整数  $ n $  が  $ K $  個以上存在するかを判定し、存在する場合はそのうち  $ K $  番目に小さい値を  $ 998244353 $  で割ったあまりを、存在しない場合は  $ -1 $  を出力してください。

- $ n $  の十進表記には `9` 以外の数字が現れない。
- $ n $  は  $ A $  で割り切れるが、 $ B $  では割り切れない。

## 输入格式

入力は以下の形式で標準入力から与えられる。

> $ A $   $ B $   $ K $

## 输出格式

答えを出力せよ。

## 样例

### 样例输入 #1

```text
11 37 3
```

### 样例输出 #1

```text
99999999
```

### 样例输入 #2

```text
487 237169 1
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
488701 752601 1000000000000
```

### 样例输出 #3

```text
301003277
```

### 样例输入 #4

```text
1296 271441 7
```

### 样例输出 #4

```text
-1
```

## 提示

### Sample Explanation 1

条件をすべて満たす正の整数のうち、小さいほうから  $ 3 $  個を挙げると  $ 99,\ 9999,\ 99999999 $  です。

### Sample Explanation 2

条件をすべて満たす正の整数は存在しません。

### Constraints

- $ 2 \leq A,B \leq 10^6 $
- $ 1 \leq K \leq 10^{12} $
- 入力される値はすべて整数

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：ABC487E 题解

- 作者：fenghaoyu7（UID 1492463）
- 发布时间：2026-12-05 21:59
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/f3f62jzx

## 前言
![](https://cdn.luogu.com.cn/upload/image_hosting/swp4rfk9.webp)
蒟蒻第一次进 1100 名！！！
## 题目大意
找出第 $K$ 个满足以下条件的数字：

- 数字中只包含 9。
- 这个数字可以整除 $A$，但不能整除 $B$。
## 思路
蒟蒻是 xxs，所以一下子想到了找规律。

不难发现，一个只包含 9 的数字模一个数是有周期的。这个也很好证明。就是因为状态时有限的。

然而，也不难发现，只包含 9 的数字模 $A$ 的周期必须包含 0，因为如果这样就代表没有一个只包含 9 的数字可以整除 $A$，也就没有一个满足要求了。这样的话输出 `-1`。

那如果只包含 9 的数字模 $B$ 的周期不包含 0 该怎么处理呢？只需要把模 $B$ 的周期设成极大值就可以了，这样既不改变答案，也让我们的计算变得更方便。

现在，我们定义一个值，叫总周期。这是什么？这代表我们每过这么多个只包含 9 的数字就有一个即整除 $A$ 又整除 $B$ 的数字。这个也很好算，就是模 $A$ 的周期和模 $B$ 的周期的最小公倍数。

然而，如果总周期和模 $A$ 的周期相同，则没有一个合法的，输出 `-1`。

我们再看一下有多少组。这个很好算，设模 $A$ 的周期为 $cnta$，总周期为 $zhouqi$，则组数为：
$$
\lfloor K\div(zhouqi\div cnta - 1)\rfloor
$$
剩出来满足条件的数字个数为
$$
K \operatorname{mod} (zhouqi\div cnta - 1)
$$
$zhouqi\div cnta - 1$ 是什么？就是每一组中满足条件的数字有多少个。

接下来，就有一个很容易错的地方了：计算答案数字有几个 9。

设组数为 $zu$，剩出来满足条件的数字个数为 $yu$，我们不难想到一个式子：
$$
zu\times zhouqi+yu\times cnta
$$
以我们的直觉来说，这应该是错的。我们可以想到，当 $yu=0$ 时，我们刚刚好划分了这些组。而最后一个组的过渡部分（最后一个合法数字到这个组中唯一一个整除 $A$ 又整除 $B$ 的数字部分）是可以省略的，所以对于 $yu=0$ 时，答案还要减 $cnta$。

知道了数字个数，我们就要求答案了，又不难发现，设数字个数为 $geshu$，则就是：
$$
10^{geshu}-1
$$
这里用快速幂，还要取模。

至此，就做完了，运算过程中可能有些数很大，所以我开了 `__int128`。

## code
[submission](https://atcoder.jp/contests/abc487/submissions/81320315)

改良版 + 注释：
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int __int128//开__int128
#define Need_to_read_and_write_film 0
#define Need_IOS 1
#define DEBUG 0
#define st first
#define nd second
#define lb(x) ((x)&-(x))
typedef long long ll;
typedef unsigned long long ull;
typedef unsigned int ui;
typedef double db;
typedef long double ldb;
typedef __int128 i128;
const int N=1000010;
const int mod=1e9+7,MOD=998244353;
const double eps=1e-7;
const int int_inf=INT_MAX;
const ll ll_inf=LLONG_MAX;
const int small_int_inf=2e9;
const ll small_ll_inf=9e18;
mt19937 randint(1);
void read_and_write_film(){
	#if Need_to_read_and_write_film
		freopen("name.in","r",stdin);
		freopen("name.out","w",stdout);
	#endif
}
void IOS(){
	#if Need_IOS
		ios::sync_with_stdio(0);
		cin.tie(0),cout.tie(0);
	#endif
}
int vis[N];
signed a,b;
ll k;
int lcm(int a,int b){return a*1ll*b/__gcd(a,b);}
int ksm(int x,int y){
	int ans=1;
	while(y){
		if(y&1) ans=(ans*1ll*x)%MOD;
		x=(x*1ll*x)%MOD;
		y>>=1;
	}
	return ans;
}
signed main(){
	read_and_write_film();
	IOS();
	cin >> a >> b >> k;
	int num=0,cnta=0;
	vis[num]=1;
	//----找周期----
	while(1){
		cnta++;
		num=(num*10%a+9)%a;
		if(vis[num]==1){
			if(num!=0){
				cout << -1;//不包含0（因为在开始时已将 vis[0]=1）
				return 0;
			}
			break;
		}
		vis[num]=1;
	}
	memset(vis,0,sizeof vis);//重置，再做 B 的
	num=0;
	int cntb=0;
	vis[num]=1;
	while(1){
		cntb++;
		num=(num*10%b+9)%b;
		if(vis[num]==1){
			if(num!=0){
				cntb=cnta*(k+1);
			}
			break;
		}
		vis[num]=1;
	}
	int zhouqi=lcm(cnta,cntb);//总周期
	if(zhouqi==cnta){//特判
		cout << -1;
		return 0;
	}
	int shang=k/(zhouqi/cnta-1),yu=k%(zhouqi/cnta-1);
	int geshu=shang*zhouqi+yu*cnta;
	if(yu==0) geshu-=cnta;
	cout << (ll)((ll)(ksm(10,geshu)+MOD-1)%MOD);//别忘了要 +MOD！
	//具体没看懂代码可以再看一遍思虑
	return 0;
}
```

---

### 题解 2：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：Bob1108（UID 981437）
- 发布时间：2026-12-07 20:46
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ww343zpk

### 题意
我们要找到第 $k$ 个形如 $10^m - 1$ 的数字，满足这个数字在是 $A$ 的倍数，但是不是 $B$ 的倍数。求出这个数字在模 $998244353$ 意义下的答案。

### 做法
我们不妨考虑这个指数 $m$。很明显，$m$ 满足一下两个条件：

- $10^m \equiv 1 \pmod{A}$；
- $10^m \not\equiv 1 \pmod{B}$。

首先我们根据欧拉定理可知，如果 $\gcd(A, m) \ne 1$ 的话那么无解；接下来我们考虑根据欧拉定理，$10^{\phi(m)} \equiv 1 \pmod{A}$，那么我们可以一直做下去找到最小的 $pa$ 满足这个式子。由于 $A \le 10^6$ 我们直接枚举找到 $pa$ 即可。那么，所有满足 $10 ^ m \equiv 1 \pmod{A}$ 的 $m$ 一定是 $pa$ 的倍数。

接下来我们考虑 $B$ 的限制。先考虑 $\gcd(10, B) = 1$，那么我们放照着来，一定存在最小的 $pb$ 满足 $10 ^ m \equiv 1 \pmod{B}$。那么，所有满足**题目要求**的 $m$ **一定不是** $pb$ 的倍数。那么我们问题就转化为如何求出第 $k$ 个是 $pa$ 倍数，但是不是 $pb$ 倍数的数。我们令 $g = \gcd(pa, pb)$，$now = \frac{pb}{g}$，那么把 $m$ 拆成 $pa \times t$，一定满足 $t$ 不是 $pb$ 的倍数，那么答案又一次转化为如何求出第 $k$ 个不是 $now$ 倍数的数。这个随便算算就行。

最后考虑 $\gcd(10, B) \ne 1$，根据我们前面类似的分析，可以得出最小答案就是 $k$。

最后我们根据上面的做法求出来的 $m$ 快速幂输出一下即可。复杂度 $O(V)$，瓶颈在于枚举 $pa$ 和 $pb$。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

ll a, b, k;
const ll mod = 998244353;

ll gcd(ll x, ll y) {
	if (y == 0) return x;
	return gcd(y, x % y);
}

ll getphi(ll x) {
	int cnt = 0;
	for (int i = 1; i <= x; i ++) {
		if (gcd(i, x) == 1) cnt ++;
	}
	return cnt;
}

ll qpow(ll x, ll y, ll p) {
	ll res = 1;
	while (y) {
		if (y & 1) res = res * x % p;
		x = x * x % p;
		y >>= 1;
	}
	return res;
}

int main() {
	
	cin >> a >> b >> k;
	if (gcd(a, 10) != 1) {
		cout << "-1\n";
		return 0;
	}
	ll pa = 1, pb = 1;
	for (pa = 1; pa <= a; pa ++) {
		if (qpow(10, pa, a) == 1) {
			break ;
		}
	}
	for (pb = 1; pb <= b; pb ++) {
		if (qpow(10, pb, b) == 1) {
			break ;
		}
	}
	ll m;
	if (gcd(b, 10) != 1) {
		m = k;
	} else {
		ll GCD = gcd(pa, pb);
		ll now = pb / GCD;
		if (now == 1) {
			cout << "-1\n";
			return 0;
		}
		m = ((k - 1) / (now - 1) * now) + ((k - 1) % (now - 1)) + 1;
	}
	ll len = m * pa;
	ll val = qpow(10, len, mod) - 1; val = (val + mod) % mod;
	cout << val << "\n";
	
	return 0;
}
```

---

### 题解 3：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-12-07 19:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/yn1dkr7w

[$\mathcal{Link}$](https://atcoder.jp/contests/abc487/tasks/abc487_e)

这玩意不应该是黄吗？

## 思路

首先注意到 $k$ 个 $9$ 是 $10^k-1$。

因为 $k$ 个 $9$ 是 $A$ 的倍数，故 $10^k \equiv 1 \pmod A$。

根据欧拉定理，当 $\gcd(10,A)=1$ 时，$10^{\varphi(A)} \equiv 1 \pmod A$；当 $\gcd(10,A)>1$ 时，原式无解，故直接输出 `-1`。

求出 $\varphi(A)$ 后，用根号的时间枚举它的每一个因数，判断原式是否成立。记使得 $10^k \equiv 1 \pmod A$ 成立的最小的 $k$ 为 $tA$，则 $2tA,3tA,\cdots$ 都使得原式成立。

同理，对 $B$ 也做这个操作。但是要注意，当 $\gcd(10,B)>1$ 时，直接输出 $10^{k\times tA}$ 即可。若 $tA$ 是 $tB$ 的倍数，直接输出 `-1`。

最后是输出答案。在 $\operatorname{lcm}(a,b)$ 中，出现了 $\frac{b}{\gcd(a,b)}-1$ 个符合条件的 $k$。通过商和余数算出答案，具体见代码。

## 代码

:::success[[AC](https://atcoder.jp/contests/abc487/submissions/81303756)]

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define _i128 __int128
#define oo 1000000000000000000
#define pii pair<int, int>
#define fi first
#define se second
#define for1(i, a, b) for (int i = (a); i <= (b); i++)
#define for2(i, a, b) for (int i = (a); i >= (b); i--)
#define pr(x) cout << #x << " = " << (x) << "\n"
const int N = 2e5 + 5, mod = 998244353;
int TT = 1;

int qpow(int a, int x, int mod)
{
    int res = 1;
    while (x){
        if (x & 1) res = res * a % mod;
        a = a * a % mod;
        x >>= 1;
    }
    return res;
}

void solve()
{
    int A, B, k; cin >> A >> B >> k;
    if (__gcd(A, 10ll) > 1) return cout << -1 << "\n", void();
    int phiA = A, phiB = B, a = A, b = B;
    for (int i = 2; i * i <= A; i++)
        if (A % i == 0){
            phiA = phiA / i * (i - 1);
            while (A % i == 0) A /= i;
        }
    if (A > 1) phiA = phiA / A * (A - 1);
    int tA = phiA;
    for (int i = 1; i * i <= phiA; i++)
        if (phiA % i == 0){
            if (qpow(10, i, a) == 1) tA = min(tA, i);
            if (qpow(10, phiA / i, a) == 1) tA = min(tA, phiA / i);
        }
    if (__gcd(B, 10ll) > 1) return cout << qpow(10, tA * k, mod) - 1 << "\n", void();
    for (int i = 2; i * i <= B; i++)
        if (B % i == 0){
            phiB = phiB / i * (i - 1);
            while (B % i == 0) B /= i;
        }
    if (B > 1) phiB = phiB / B * (B - 1);
    int tB = phiB;
    for (int i = 1; i * i <= phiB; i++)
        if (phiB % i == 0){
            if (qpow(10, i, b) == 1) tB = min(tB, i);
            if (qpow(10, phiB / i, b) == 1) tB = min(tB, phiB / i);
        }
    if (tA % tB == 0) return cout << -1 << "\n", void();
    int tmp = tB / __gcd(tA, tB) - 1, div = (k - 1) / tmp, lft = (k - 1) % tmp + 1;
    cout << qpow(10, tA * (div * (tmp + 1) + lft), mod) - 1 << "\n";
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    //freopen(".in", "r", stdin);
    //freopen(".out", "w", stdout);
    //cin >> TT;
    while (TT--)
        solve();

    return 0;
}
```

:::

---

### 题解 4：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-12-07 13:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/o5ajh150

讨论 $A,B,K \le 10^{14}$ 该怎么做。

以下设 $f(x)=10^x-1$，即位数为 $x$ 的全是 $9$ 的数的值。

由欧拉定理，$10^{\varphi(x)} \equiv 1 \pmod x$，所以有 $x \mid f(\varphi(x))$。

这告诉我们，**位数为 $\varphi(x)$ 的数满足条件**。

又注意到，如果 $y$ 为满足 $x \mid f(y)$ 的最小的 $y$，则 $x \mid f(yk)$，$k$ 为正整数。

设有两个非互质的数 $u,v$，由 $x \mid f(u)$，$x \mid f(v)$，显然有 $x \mid f(u - v)$。发现是辗转相除法，可以得到 $x \mid f(\gcd(u,v))$，显然更优。

这又告诉我们，**最优的 $f(y)$ 一定满足 $y\mid \varphi(x)$**。

于是我们可以 $O(\sqrt A$ 求出满足 $x \mid f(y)$ 时 $y$ 是谁的倍数。接下来就变成了：求第 $K$ 个满足是 $u$ 的倍数但不是 $v$ 的倍数的数。

这里 $u,v$ 分别为 $A,B$ 求完后应要满足位数是谁的倍数。设 $t = \frac v {\gcd(u,v)}$，显然：

```cpp
if (k % (t - 1) == 0) ans = k / (t - 1) * t - 1;
else ans = k / (t - 1) * t + k % (t - 1);
```

于是做完了，时间复杂度 $O(\sqrt A + \sqrt B + \log A + \log B)$。

注意特判一些边界（如 $A$ 是 $2$ 或 $5$ 倍数则无解，以及 $B$ 是 $2$ 或 $5$ 倍数的情况）。这里没开 `__int128`。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

ll a, b, k;
ll gcd(ll x, ll y) {return !y ? x : gcd(y, x % y);}
ll Pow(ll a, ll b, ll p) {
	a %= p;
	ll res = 1;
	for ( ; b ; b >>= 1) {
		if (b & 1) res = res * a % p;
		a = a * a % p;
	}
	return res;
}

ll phi(ll x) {
	ll ans = x;
	for (ll i = 2 ; i * i <= x ; i++)
		if (x % i == 0) {
			while (x % i == 0) x /= i;
			ans /= i;
			ans *= i - 1;
		}
	if (x > 1) ans /= x, ans *= x - 1;
	return ans;
}

ll calc(ll x) {
	if (x % 2 == 0 || x % 5 == 0) return 0;
	ll p = phi(x), ans = p;
	for (ll i = 1 ; i * i <= p ; i++)
		if (p % i == 0) {
			if (Pow(10, i, x) == 1) ans = min(ans, i);
			if (Pow(10, p / i, x) == 1) ans = min(ans, p / i);
		}
	return ans;
}

int main() {
	cin >> a >> b >> k;
	if (a % 2 == 0 || a % 5 == 0) return puts("-1") & 0;
	ll u = calc(a), v = calc(b); 
	if (!v) {
		printf("%lld\n", Pow(10, k * u, 998244353) - 1);
		return 0;
	}
	if (u % v == 0) return puts("-1") & 0;
	ll t = v / gcd(u, v);
	ll ans;
	if (k % (t - 1) == 0) ans = k / (t - 1) * t - 1;
	else ans = k / (t - 1) * t + k % (t - 1);
	printf("%lld\n", Pow(10, ans * u, 998244353) - 1);
	return 0;
}
```

---

### 题解 5：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：CJR_Rain（UID 1382345）
- 发布时间：2026-12-10 20:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rcrmsa2t

# 前言

原本想要给出一个思维难度较低的做法，是从零想这题的时候第一个冒出来的做法，也是第一个成功实现的做法。但是从练习的角度来看，本文将给出的做法启发性更强，更加优雅，还是本着优中选优的原则吧。

由于作者本人太菜，本文做法的推导只用到了基本数论知识。

# 正文

首先将题目转化为找到第 $k$ 小的正整数 $p$，使得 $10^p\equiv 1\pmod{a},10^p\not\equiv 1\pmod{b}$。

我们考虑满足前者的 $p$，显然 $\exist k,10^p+ka=1$，由裴蜀定理，$10^p\perp a$，也即 $10\perp a$（这么平凡的转化居然这么有用！）。

$10\not\perp a$ 则无解，于是我们将讨论范围限制在了 $10\perp a$，我们考虑对“从 $1$ 开始连续地考察 $p$ 的取值”这一过程进行图论建模：

建出 $a$ 个点（0-based），开始时有一标志在点 $10\bmod a$ 上，每次 $p$ 自增后，都移动标志从点 $u$ 至点 $v=10u\bmod a$，并连边 $u\rightarrow v$，重复该过程直到标志访问一访问过的点。

我们可以将标志访问过的点导出成一个图 $G=(V,E)$，其余点是 $10^p\bmod a$ 无法取到的，不考虑。

我们考虑 $10\perp p$ 在 $G$ 上产生的性质，最可用的一个就是 $10$ 在模 $p$ 意义下有逆元 $10^{-1}$，故 $G$ 上每个点 $u,d(u)^-=1$，且 $G$ 本来就有 $\forall u,d(u)^+=1$，故 $G$ 是一个环！

由此，“直到标志访问一访问过的点”可转化为“直到标志回到点 $10\bmod a$”。

我们或许还要讨论，点 $1$ 是否还在环上。不必担心，能够访问点 $10\bmod a$ 的点为 $10\times 10^{-1}\bmod a=1$，且由鸽巢原理，我们早晚会回到点 $10\bmod a$ 的，故点 $1$ 必然在环上。

进一步地，访问点 $1$ 时的 $p$ 为 $c=|V|$。

现在我们可以求出所有满足 $10^p\equiv 1\pmod{a}$ 的正整数 $p=ct,t\in\mathbb{Z}^+$，但我们还需要从中排除所有 $10^p\equiv 1\pmod{b}$ 的 $p$。

当然，我们可以重复前文的判断及其图论建模，其中的结论是不变的。于是若 $10\perp b$，设建出来的图 $G'=(V',E'),d=|V'|$，则所有满足 $10^p\equiv 1\pmod{b}$ 的正整数 $p=dt,t\in\mathbb{Z}^+$（若 $10\not\perp b$ 则直接求第 $k$ 小的 $10^{ct}-1,t\in\mathbb{Z}^+$）。

现在我们从 $p=ct,t\in\mathbb{Z}^+$ 中排除 $d\mid ct\iff f=\frac{d}{\gcd(c,d)}\mid t$，设我们排除了 $g$ 个数，则 $g$ “正确”当且仅当：

$$
0<k-g(f-1)<f
$$

移项得：

$$
\frac{k}{f-1}>g>\frac{k-f}{f-1}=\frac{k-1}{f-1}-1,\quad f\ne 1
$$

于是考虑取 $g=\lfloor\frac{k-1}{f-1}\rfloor$（$f=1$ 则直接判无解），验证其“正确”：

$$
\frac{k}{f-1}>\frac{k-1}{f-1}\ge g=\lfloor\frac{k-1}{f-1}\rfloor>\frac{k-1}{f-1}-1,\quad f\ne 1
$$

求出 $g$ 后，答案为：

$$
10^{c(gf+[k-g\{f-1\}])}-1
$$

上文的分析已经把题目分析得比较透彻，导致我们的代码可以较为简洁：

::::info[代码]
```cpp
#include <bits/stdc++.h>

using std::cin;
using std::cout;
using std::cerr;

template <typename T>
using U = std::make_unsigned_t<T>;
using ll = long long;
using i128 = __int128_t;
using u128 = __uint128_t;

constexpr int mod = 998244353;

int calc(int m) {
	if (std::__gcd(10, m) != 1) {
		return -1;
	}
	int u = 10 % m, p = 1;
	while (u != 1) {
		u = 10 * u % m;
		p++;
	}
	return p;
}

int qpow(ll a, ll b) {
	ll t = 1;
	for ( ; b; (a *= a) %= mod, b >>= 1) {
		if (b & 1) {
			(t *= a) %= mod;
		}
	}
	return t;
}

int solve() {
	int a, b; ll k;
	cin >> a >> b >> k;
	int c = calc(a), d = calc(b);
	if (c == -1) {
		return -1;
	}
	if (d == -1) {
		return qpow(10, c * k) - 1;
	}
	int f = d / std::__gcd(c, d); 
	if (f == 1) {
		return -1;
	}
	ll g = (k - 1) / (f - 1);
	return qpow(10, c * (g * f + (k - g * (f - 1)))) - 1;
}

int main() {
	cin.tie(nullptr)->sync_with_stdio(false);
	cout << solve();
}
```
::::

时间复杂度：$O(a+b+\log ak)$。

---

### 题解 6：题解：ABC487E

- 作者：xuz_true（UID 1727687）
- 发布时间：2026-12-06 09:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/blfcnvrt

### 题目大意

求第 $k$ 小的，全部由 $9$ 组成的，能被 $A$ 整除的，不能被 $B$ 整除的正整数，对 $998244353$ 取模。

### 思路

首先考虑，全部由 $9$ 组成就是 $10^p-1$ 的形式。

然后若 $A \equiv 0\ (\bmod\ 2)$ 或 $A \equiv 0\ (\bmod\ 5)$，显然无解，因为 $10^p-1$ 显然不含有 $2$ 或 $5$ 因子。

于是考虑最小的解，即为 $10^p-1$ 且 $10^p-1 \equiv 0\ (\bmod\ A)$。

于是 $10^p \equiv 1\ (\bmod\ A)$。此时 $A$ 与 $10$ 互质。

发现 $p=\varphi(A)$ 时成立，所以从 $1$ 到 $\varphi(A)$ 枚举判断即可。

还有一个显然的性质，设 $p$ 为最小解，则有 $10^{k\times p} \equiv 1\ (\bmod\ A)$。

而如果 $r \ne k\times p$，则不可能使 $10^r \equiv 1\ (\bmod\ A)$。

:::info[证明]
$10^{k\times p}=(10^p)^k$，所以第一个显然。

设 $r\bmod p=x$，$\lfloor\frac{r}{p}\rfloor=q$。\
则 $10^r\equiv 10^{q\times p+x}\equiv 10^x\ (\bmod\ A)$。

又 $p$ 是最小满足条件的数，$x<p$，故 $x$ 必然不满足 $10^x \equiv 1\ (\bmod\ A)$。

证毕。
:::

所以设最小成立的 $p=m$，成立的 $P=K\times m$，$K$ 为正整数。

如果不考虑 $B$ 的限制，即 $B \equiv 0\ (\bmod\ 2)$ 或 $B \equiv 0\ (\bmod\ 5)$，那么这道题就已经做完了，如下所示：

```cpp
if(b%2==0 || b%5==0)return cout<<(qpow(10,k*x,mod)-1+mod)%mod<<'\n',0;
//其中x是最小p值
```

考虑 $B$ 限制的实质。设 $10^p \equiv 1\ (\bmod\ B)$ 的最小正整数解为 $n$。

令 $y=\frac{n}{\gcd(n,m)}$。

若 $y=1$，则对于所有对 $A$ 成立的解，都对 $B$ 成立，所以无解。

否则可以看做每 $y$ 个解有一个不合法。

设 $P=x\times m$，当 $y=5$ 时如下所示：

```
x 1 2 3 4 5 6 7 8 9 10 ...
  1 1 1 1 0 1 1 1 1 0 ...
```

$1$ 表示合法，$0$ 表示不合法。

简单计算，要求 $1$ 的个数为题目中的 $k$，则最终一共要取的 $K=k+\frac{(k-1)}{(y-1)}$。

至此这题做完了。

还有什么地方讲的不清楚就看代码吧。

:::success[AC code]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define NO return(cout<<"-1\n",0)
typedef long long ll;
const int mod = 998244353;
int a,b;ll k;
inline ll qpow(ll x,ll y,ll M){ll r=1;for(;y;y>>=1,x=x*x%M)if(y&1)r=r*x%M;return r;}
//快速幂，x^y mod M
inline ll phi(ll x){
    ll r=x;
    for(int i=2;1LL*i*i<=x;i++){
        if(x%i==0){
            while(x%i==0)x/=i;
            r=r/i*(i-1);
        }
    }
    if(x>1)r=r/x*(x-1);
    return r;
}
//求phi值
inline ll get(ll x){
    ll r=phi(x);for(int i=1;i<=r;i++)if(qpow(10,i,x)==1)return i;
    return r;
}
//找最小解
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);cin>>a>>b>>k;
    if(a%2==0 || a%5==0)NO;ll x=get(a);//x为A的最小解
    if(b%2==0 || b%5==0)return cout<<(qpow(10,k*x,mod)-1+mod)%mod<<'\n',0;
    ll y=get(b),g=__gcd(x,y);y/=g;
    //算y
    if(y==1)NO;ll K=k+(k-1)/(y-1);
    cout<<(qpow(10,K*x,mod)-1+mod)%mod<<'\n';
    return 0;
}
```
:::

---

### 题解 7：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：ybc_zhb（UID 2317904）
- 发布时间：2026-12-10 15:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7pl5kvt2

一道很有思维难度和代码细节的题。
## 题目描述
给定 $a,b,k$，数字全部都是 $9$，求出第 $k$ 小的数，使得可以整除 $a$ 但是不可以整除 $b$ 的值。
## 思维
我们考虑对于问题的子问题，如何求出第一个能被 $a$ 整除的数。  
我们考虑暴力枚举位数 $i$，对于 $10^i-1$，判断是否能被 $a$ 整除，如果可以，记录出来，否则我们用一个桶数组，统计余数，如果余数有重复，那么一定是无解，输出 $-1$，否则统计，而因为 $a_i \leq 10^6$，所以至多有 $10^6$ 个余数（抽屉原理），所以时间复杂度就是 $O(a)$，同理，可以求出 $b$ 的最小能到的值。  
然后我们设最小能被 $a$ 整除的数的位数是 $x$，$b$ 是 $y$，我们要求出第 $k$ 小的数，首先，如果 $x \bmod y = 0$，那么所有能被 $a$ 整除的数都可以被 $b$ 整除，无解，否则，我们考虑如何快速求出第 $k$ 小的数，我们考虑对于 $\operatorname{lcm}(x,y)$ 为一组，加上剩下的位数，可以快速的求出来第 $k$ 小的数。
## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define MAX 0x3f3f3f3f3f3f3f3f
#define MIN -0x3e3e3e3e3e3e3e3f
using namespace std;
int read ()
{
	int f = 1 , res = 0;
	char c = getchar ();
	while ( c < '0' || c > '9' )
	{
		if ( c == '-' )
		{
			f = -1;
		}
		c = getchar ();
	}
	while ( c >= '0' && c <= '9' )
	{
		res = ( res << 3 ) + ( res << 1 ) + ( c ^ '0' );
		c = getchar ();
	}
	return f * res;
}
int qpow ( int a , int b , int mod )
{
	int res = 1 , sum = a;
	while ( b != 0 )
	{
		if ( b & 1 )
		{
			res = res * sum % mod;
		}
		sum = sum * sum % mod;
		b /= 2;
	}
	return res;
}
int a , b , k , sum [ 1000010 ] , ans1 , ans2;
signed main()
{
	a = read ();
	b = read ();
	k = read ();
	for ( int i = 1 ; ; i++ )
	{
		int x = qpow ( 10 , i , a );
		x--;
		if ( x == 0 )
		{
			ans1 = i;
			break;
		}
		else
		{
			if ( sum [ x ] == 1 )
			{
				printf ( "-1" );
				return 0;
			}
			else
			{
				sum [ x ] = 1;
			}
		}
	}
	memset ( sum , 0 , sizeof ( sum ) );
	for ( int i = 1 ; ; i++ )
	{
		int x = qpow ( 10 , i , b );
		x--;
		if ( x == 0 )
		{
			ans2 = i;
			break;
		}
		else
		{
			if ( sum [ x ] == 1 )
			{
				printf ( "%lld" , qpow ( 10 , k * ans1 , 998244353 ) - 1 );
				return 0;
			}
			else
			{
				sum [ x ] = 1;
			}
		}
	}
//	printf ( "%lld %lld" , ans1 , ans2 );
	if ( ans1 % ans2 == 0 )
	{
		printf ( "-1" );
		return 0;
	}
	int x = ans2 / __gcd ( ans1 , ans2 );
	printf ( "%lld" , qpow ( 10 , ( k + ( k - 1 ) / ( x - 1 ) ) * ans1 , 998244353 ) - 1 );
	return 0;
}

```
## 总结
这是一道又有思维难度，又有代码细节的题目，对于暴力枚举的可行较难想到，对于代码最后的分组边界容易出错，是一道很好的题。  
提示：如果错了 $4$ 个点，把第一个样例的 $k=3$ 改成 $k=2$ 可以测试出问题。

---

### 题解 8：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：Water_LemonSSj（UID 703682）
- 发布时间：2026-12-07 19:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kqaoqdd3

[原题链接](https://atcoder.jp/contests/abc487/tasks/abc487_e)

### 0x01 思路

设 $x_i=\underbrace{999\dots}_{i\text{个}9}$ ，我们发现 $x_i=10^i-1$ 。

首先注意到 $a,b \le 10^6$ ，不难想到通过 $O(a+b)$ 枚举的方式找到 $x_i \bmod a$ 与 $x_i \bmod b$ 的循环节。

注意，有两种情况是无解的，一是循环中不包括 $a | x_i$ 即 $l_a$ 不存在，一是 $l_b | l_a$，此时是无解的，需要特判。若循环中不包括 $b | x_i$，则可以忽略 $b$ 的影响。

所以目前我们已知每 $l_a$ 个 $x_i$ 有一个符合条件，每 $l_b$ 个 $x_i$ 不符合条件，即每 $\text{lcm}(l_a,l_b)$ 个 $x_i$ 会有一个多算。

对于 $x_i$，它之前有 $\frac{i}{l_a}-\frac{i}{\text{lcm}(l_a,l_b)}$ 个符合条件。我们使用二分就能求出自己及之前的 $x_i$ 符合条件的 $\ge k$ 的最小的那个数，即第 $k$ 个满足条件的 $x_i$（$O(1)$ 的数学推导也可以）。

我们知道了答案的数位，我们便用快速幂求出答案即可，时间复杂度 $O(a+b+\log ans)$。

### 0x02 代码

:::success[AC代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long Int;
typedef unsigned long long ull;
#define debug cout<<"---Successfully---\n"
#define PII pair<int ,int >
#define PLL pair<Int ,Int >
#define endl '\n'
#define ssj 0
const int N=1000010;
const int mod=998244353;
const int Inf=1e9;
const Int INF=1e18;
bool vis[N];
Int round(Int mod){
	for(int i=0;i<mod;i++) vis[i]=0;
	Int now=0,cnt=0;vis[0]=1;
	while(++cnt){
		now=(now*10+9)%mod;
		if(vis[now]) break;
		vis[now]=1;
	}
	if(!now) return cnt;
	return -1;
}
Int gcd(Int a,Int b){
	if(!b) return a;
	return gcd(b,a%b);
}
Int cal(Int a,Int k){
	Int res=1;
	while(k){
		if(k&1) res=res*a%mod;
		a=a*a%mod;
		k>>=1;
	}
	return res;
}
signed main(){
	Int A,B,K;
	cin>>A>>B>>K;
	Int rA=round(A),rB=round(B);
	if(rA==-1) return cout<<-1<<endl,0;
	Int l=0,r=2*INF,R=rB==-1?2*INF:rA/gcd(rA,rB)*rB;
	if(R==rA) return cout<<-1<<endl,0;
	while(l<=r){
		Int mid=(l+r)>>1,w=mid/rA-mid/R;
		if(w<K) l=mid+1;
		else r=mid-1;
	}
	cout<<(cal(10,l)+mod-1)%mod<<endl;
	return ssj;
}
```
:::

---

### 题解 9：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：FantasySegmentTree（UID 766025）
- 发布时间：2026-12-08 19:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xi0pl90p

数竞最牛了。

首先可以发现 $2 \mid A, 5 \mid A, 2 \mid B, 5 \mid B$ 都不行。

考虑 $g_A$ 为 $10^k \bmod A$ 的最小周期，那么 $\{(10^1-1) \bmod A, (10^2-1) \bmod A, \cdots, (10^{g_A}-1) \bmod A\}$ 就互不相同。可以证明其中必然存在一个 $1 \leq t_A \leq g_A$，使得 $10^{t_A}-1 \equiv 0 \pmod A $。

:::success[Proof]
考虑 $\{(10^1 - 1), (10^2 - 1), \cdots, (10^{g_A+1}-1)\}$ 这一集合，根据抽屉原理，其中必然存在 $p \ne q$，使得 $10^p-1 \equiv 10^q - 1 \pmod A$，那么 $10^p - 10^q \equiv 0 \pmod A$。不妨设 $p>q$，则 $10^p - 10^q = (10^{p-q}-1)10^q$ 是 $A$ 的倍数，又 $A \nmid 10^q$，而 $p-q<(g_A+1)-1=g_A$，因此 $10^{p-q}-1$ 就是一个满足条件的数。
:::

同理，必然存在一个 $1 \leq t_B \leq g_B$，使得 $10^{t_B}-1 \equiv 0 \pmod B$。且在 $A$ 和 $B$ 的一个周期中，这样的数仅有 $1$ 个。如果 $B$ 的周期长度为 $g_B=1$ 则所有 $10^{t}-1$ 都能被 $B$ 整除，就无解了。

考虑 $g_{AB}=\gcd(g_A, g_B)$，如果 $t_A \not\equiv t_B \pmod{ g_{AB}}$ 一定无解。否则每 $\operatorname{lcm}(g_A,g_B)$ 个数就会重复一遍。直接算就行。

---

### 题解 10：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：Gavinzhou（UID 1320771）
- 发布时间：2026-12-07 22:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3eo5pp40

考虑正难则反。

先求出最小的 $fira$ 满足 $10^{fira}-1 \equiv 0 \pmod a$ 和最小的 $firb$ 满足 $10^{firb}-1 \equiv 0 \pmod b$。设 $firab$ 为最小的满足$10^{firab}-1 \equiv 0 \pmod a$ 和 $10^{firab}-1 \equiv 0 \pmod b$ 的数。可以推出 $firab=\operatorname{lcm}(fira,firb)$。

分类讨论：
1. $fira$ 不存在，此时答案显而易见为 $-1$。

2. $firb$ 不存在，意味没有任何全 9 数被 B 整除，此时答案为 $10^{k\times fira}-1$。

3. $fira, firb$ 都存在。


   1. 如果 $fira=firb$，此时答案显而易见为 $-1$。


   2. 否则合法的 m 是形如 $t\cdot fira$，但是不能是 $s\cdot firab$。也就是在所有 A 的候选里，扣掉同时也是 B 的倍数的那些。二分即可。


代码：

```cpp
//Write by Luogu_Gavinzhou AT_Gavin_Guo
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
int mod=998244353;
int a,b,k;
int qpow(int x,int y){
    if(y==0) return 1;
    if(y==1) return x%mod;
    int c=qpow(x,y/2);
    if(y&1) return c*c%mod*x%mod;
    else return c*c%mod;
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>a>>b>>k;
    int fira=0;
    int cur=9;
    for(int i=1;i<=a;i++){
        if(cur%a==0) {
            fira=i;
            break;
        }
        cur=cur*10+9;
        cur%=a;
    }
    if(fira==0){
        cout<<-1;
        return 0;
    }
    int firb=0;
    cur=9;
    for(int i=1;i<=b;i++){
        if(cur%b==0) {
            firb=i;
            break;
        }
        cur=cur*10+9;
        cur%=b;
    }
    if(firb==0){
        cout<<(qpow(10,fira*k)-1+mod)%mod;
        return 0;
    }
    int firab=lcm(fira,firb);
    int l=1,r=fira*k*8;
    if(firab==fira){
        cout<<-1;
        return 0;
    }
    while(l<=r){
        int mid=(l+r)/2;
        if(mid/fira-mid/firab>=k) r=mid-1;
        else l=mid+1;
    }
    cout<<(qpow(10,l)-1+mod)%mod;
    return 0;
}


```

---

### 题解 11：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：DF_G（UID 1369879）
- 发布时间：2026-12-10 16:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1tuuvlas

我们设 $S$ 为 $9999\cdots 9$，设它有 $k-1$ 位，那么实际上 $S=10^k-1$。\
由于 $S$ 可以整除 $A$，不能整除 $B$，所以
$$
10^k\equiv1 \pmod A\\
10^k\not\equiv1 \pmod B
$$
我们设 $d_A,d_B$ 分别为第一个满足 $10^{d_A}\equiv 1 \pmod A$ 和第一个满足 $10^{d_B}\equiv 1 \pmod B$ 的数。得到 $d_A\le A,d_B\le B$。（其实是个显然）
::::info[证明]{open}
假设 $d_A>A$。\
考虑对于 $A$ 个数 $10^0,10^1,\dots,10^A$。在取模 $A$ 的情况下最多有 $A$ 个可能，由于抽屉原理，必然有
$$
10^i\equiv 10^j \pmod A
$$
由于 $\gcd(10,A)=1$，所以
$$
10^{j-i}\equiv 1 \pmod A
$$
由于 $j-i\le A$，所以存在一个小于 $<A<d_A$ 的正整数 $j-i$ 成立。\
所以假设不成立。
::::
注意可能不存在 $d_A,d_B$，证明忽略了这个情况。当 $d_A$ 不存在时无解，$d_B$ 不存在时答案就是 $10^{d_A\times k}-1$。\
考虑一般情况。那么如果直接取 $10^{d_A\times k}-1$，因为序列中可能存在 $d_B$ 的倍数。一个数 $10^m-1$ 可以被 $A$ 整除，那么 $d_A|m$。需要剔除满足 $x=c_1d_A=c_2d_B$ 的情况。容易得到答案就是
$$
10^{d_A\times(k+ \lfloor \frac{k-1}{\frac{d_B}{\gcd(A,B)}-1}\rfloor)}-1
$$
```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int Mod = 998244353;
int A,B,k;
int ksm(int a,int b,int p) {
    int res = 1;
    a %= p;
    while(b) {
        if(b & 1) res = res * a % p;
        a = a * a % p;
        b >>= 1;
    }
    return res;
}

int ord(int S) {
    if(S == 1) return 1;
    if(!(S % 2) || !(S % 5)) return -1;
    for(int i = 1;i <= S;i ++) {
        if(ksm(10,i,S) == 1) return i;
    }
    return -1;
}

void solve() {
	scanf("%lld%lld%lld",&A,&B,&k);
	A = ord(A);
	B = ord(B);
	if(A == -1 || A == B) {
		puts("-1");
		return;
	}
	if(B == -1) {
		printf("%lld\n",ksm(10,A * k,Mod) - 1);
		return;
	}
	int g = __gcd(A,B);
	B /= g;
	if(B == 1) {
		puts("-1");
		return;
	}
	k = k + (k - 1) / (B - 1);
	printf("%lld\n",ksm(10,A * k,Mod) - 1);
}
signed main() {
    int T = 1;
    while(T --) solve();
    return 0;
}
```

---

### 题解 12：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2026-12-09 15:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9r4pj1cp

不需要阶，$φ$ 什么的。下文所有数为自然数。

题意：$10^x≡1\pmod a$，$10^x\not\equiv1\pmod b$，求第 $k$ 小 $x$。

考虑 $10^x≡1\pmod p$ 的解。显然 $10^x\bmod p$ 有周期性，对于周期长度 $r$，有 $x=x_{min}+qr(q\in\mathbb{N})$。因为 $a\le10^6$，直接枚举求 $x_{min},r$。

直接做发现比较难。注意到 $10^0≡1$，即 $x_{min}=0$，$x=qr$。然后做完了。

:::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll P=998244353;
ll a,b,k;
ll f(ll x){
    for(ll i=1,b=10;i<x;
    i++,b=b*10%x)
    if(b==1) return i;
    return 0;
}
ll g(ll b){
    ll a=10,s=1;
    while(b){
        if(b&1) s=s*a%P;
        a=a*a%P,b>>=1;
    }
    return s;
}
ll sl(){
    ll x=f(a);
    if(!x) return 0;
    ll y=f(b);
    if(!y) return g(k*x);
    y=y/__gcd(x,y)-1;
    if(!y) return 0;
    return g((k+(k-1)/y)*x);
}
int main(){
    scanf("%lld%lld",&a,&b);
    scanf("%lld",&k);
    printf("%lld",sl()-1);
    return 0;
}

---

### 题解 13：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：CASCwty（UID 761444）
- 发布时间：2026-12-09 15:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ly8po2ou

欧拉降幂还是算了，毕竟我不会。

## sol

不考虑 $B$ 的情况，考虑只有 $A$ 如何找一个答案串。这个东西肯定是有一个周期的。比如对于 $37$，其为 $999,999999,999999999$ 以此类推。

转化成数学问题，我们就是要求一个最小的 $x$ 使得 $10^x \equiv 1 \pmod A$，发现 $A,B$ 较小，根据鸽巢原理，如果存在最小的 $x$，$x$ 必然在 $[0,A]$ 范围，否则就是无解。

那么我们可以在 $O(A)$ 的时间里面求出 $x$，我们考虑现在求出了对于 $A$ 和 $B$ 的 $x$ 值，我们把这个记为 $c,d$。对其分类讨论一下。

- $c$ 无解，显然输出 `-1`。
- $c$ 有解，$d$ 无解，答案就是 $10^{kc}-1$。
- $c$ 有解，$d$ 有解，存在 $2$ 类情况：
  - $\gcd(c,d)=d$ 时，任何 $10^{kc}-1$ 都不符合，输出 `-1`。
  - 对于其他的情况，考虑只有答案串长度为 $\text{lcm}(c,d)$ 的正整数倍的时候才不合法。那么这时候把 $\dfrac{\text{lcm}(c,d)}{c}-1$ 个分一组，我们记 $G=\dfrac{\text{lcm}(c,d)}{c}-1$，那么第 $K$ 个显然在第 $\lceil\dfrac{K}{G}\rceil$ 组，组内的构成是容易的，这个仔细写一下就可以了，具体可以看代码。

:::success[AC code & [submission](https://atcoder.jp/contests/abc487/submissions/81313370)]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int a,b;
ll k;
int t1,t2;
const int N(1e6+5);
const int mod(998244353);
int vis[N];
inline int get(int x){
	for(int i(0);i<x;++i) vis[i]=0;
	int now(1),res(0);
	for(;now<=x;now=now*10) ++res;
	now%=x;
	for(;;){
		if(now==1) return res;
		if(!vis[now]) vis[now]=1;
		else return -1;
		now=now*10%x;
		++res;
	}
}
inline int ksm(int a,ll b){
	int res(1); a%=mod;
	for(;b;b>>=1,a=1ll*a*a%mod) if(b&1) res=1ll*res*a%mod;
	return res;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>a>>b>>k;
	if(a%2==0) cout<<-1<<"\n";
	else{
		t1=get(a),t2=get(b);
		if(t1==-1){
			cout<<-1<<"\n";
			return 0;
		}
		if(t2==-1){
			cout<<(ksm(ksm(10,t1),k)-1+mod)%mod<<"\n";
			return 0;
		}
		if(t1%t2==0){
			cout<<-1<<"\n";
			return 0;
		}
		int g(__gcd(t1,t2));
		int ans(ksm(ksm(ksm(10,t1),t2/g),(k-1)/(t2/g-1)));
		ans=1ll*ans*ksm(ksm(10,t1),(k-1)%(t2/g-1)+1)%mod;
		cout<<(ans-1+mod)%mod<<"\n"; 
		return 0;
	}
	return 0; 
}
```
:::

---

### 题解 14：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-12-08 22:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ceqqxtiw

转化一下题意，实际上是需要求出第 $K$ 个正整数 $p$ 使得：
1. $10^p \equiv 1 \pmod A$
2. $10^p \not\equiv 1 \pmod B$

我们通过暴力枚举可以得出最小的 $a,b$ 使得 $10^a \equiv 1 \pmod A，10^b \equiv 1 \pmod B$。时间复杂度 $\mathcal{O}(n)$。

那么 $p$ 必须是 $a$ 的倍数且不是 $b$ 的倍数。

对于区间 $[1,\operatorname{lcm}(a,b)]$，它内部有 $\frac{\operatorname{lcm}(a,b)}{a}$ 个 $a$ 的倍数，有一个 $a,b$ 的公倍数。所以它内部有 $\frac{\operatorname{lcm}(a,b)}{a}-1$ 个满足条件的 $p$。对于区间 $[\operatorname{lcm}(a,b)+1,2\times \operatorname{lcm}(a,b)]$ 也是一样的。

于是我们就能算出第 $K$ 个 $p$ 是多少了。输出答案时，只需要输出 $(10^p-1) \bmod 998244353$ 即可。由于 $10^p$ 一定不会是模数的倍数，也可以输出 $10^p \bmod 998244353 -1$。这部分可以用快速幂解决。

::::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int a,b,k,c,d; 
const int mod=998244353;
int qpow(int x,int k){
	if (k==0) return 1;
	int o=qpow(x,k/2);
	return o*o%mod*(k%2?x:1)%mod;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
	
    cin>>a>>b>>k;
    if (a%5==0 || a%2==0) return cout<<-1,0;
    for (int i=1,pi=10%a;i<=a;i++){
    	if (pi==1){
    		c=i;
    		break;
		}
		pi=pi*10%a;
	}
	for (int i=1,pi=10%b;i<=b;i++){
    	if (pi==1){
    		d=i;
    		break;
		}
		pi=pi*10%b;
	}
	if (d==0){
		cout<<qpow(10,c*k)-1;
		return 0;
	} 
	int lcm=c*d/__gcd(c,d);
	int cnt=lcm/c-1;
	if (cnt==0) return cout<<-1,0;
	int m=(k-1)%cnt+1;
	int e=(k-m)/cnt*lcm+c*m;
	cout<<qpow(10,e)-1;
    return 0;
}
```

::::

---

### 题解 15：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-12-07 07:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zt91wjaq

首先 $n$ 个 $9$ 拼在一起就是 $10^n-1$。

$x \mid (10^n-1)$ 的条件就是 $10^n \equiv 1 \pmod x$。更进一步的：

+ 若 $\gcd(x,10) \ne 1$，则不存在 $n$ 满足条件。
+ 否则所有满足 $n \mid \operatorname{ord}_x(10)$ 的 $n$ 满足条件。

回到原题：

+ 若 $\gcd(A,10) \ne 1$，无解。
+ 否则设 $c=\operatorname{ord}_A(10)$：
  + 若 $\gcd(B,10) \ne 1$，则 $n=Kc$；
  + 否则设 $d=\operatorname{ord}_B(10)$：
    + 若 $c \mid d$，则无解。
    + 否则设 $e=\dfrac{d}{\gcd(c,d)}$：
      + $n=K\left(d+\left\lfloor\dfrac{d-1}{e-1}\right\rfloor\right)$
     
若有解，答案为 $10^n-1$。

时间复杂度 $O(\sqrt{V} + \log p)$。

https://atcoder.jp/contests/abc487/submissions/81305493

---

### 题解 16：题解：AT_abc487_e [ABC487E] D//v//sible

- 作者：Bestart（UID 1062290）
- 发布时间：2026-12-06 14:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lhay5ng6

好题啊，真的好题。

这个题解好像写的比较劣质，被打回我也可以接受。

---

求这个正整数 $n$ 相当于求一个 $n=10^N-1,N\in\N^+$。

那么

$$
10^N=k_1A+1\neq k_2B+1
$$

赛时我比较傻逼，把这玩意变成了

$$
10^N=k_1A+1\neq k_2\operatorname{lcm}(A,B)+1
$$

纯变繁了说是。于是调了一个小时，赛后 18min 通过……

---

正文。

$$
\begin{aligned}
&10^{N}=kA+1\\
\iff&10^N\equiv 1\pmod {A}
\end{aligned}
$$

记满足此条件的 $N$ 的最小值为 $a$。

事实上，这个 $a$ 就是 $A$ 关于 $10$ 的阶。当然，若 $\gcd(A,10)\neq 1$ 则没有阶。

~~我怎么没想到，纯打表发现了这个东西的所有性质，然后赛后看别人讨论才想过来这玩意就是阶。~~

既然是阶，那么显然有 $a\mid \varphi(A)$。由于这里 $A,B\leq 10^6$，所以直接暴力枚举 $a$ 判断即可。

同理，对于 $B$ 求出一个 $b$。

那么原来的条件

$$
10^N=k_1A+1\neq k_2B+1
$$

变成了

$$
N=k'_1a\neq k'_2b
$$

于是求一个 $v=\frac{b}{\gcd(a,b)}$，那么每 $v$ 个 $a$ 的倍数，就会出现 $v-1$ 个满足条件的 $N$。

于是第 $K$ 个满足的 $N$ 是

$$
A\left(K+\left\lfloor\frac{K-1}{v-1}\right\rfloor\right)
$$

剩下没啥了。

:::success[代码]

这个是赛时唐了写的求了 $\operatorname{lcm}(A,B)$ 阶的代码。

```cpp
/*

Start Code At <DATETIME> .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, fread_cnt, stdin), p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db = double ;
using ll = long long ;
using ldb = long double ;
using uint = unsigned int ;
using ull = unsigned long long ;

#define inline
//#define int long long

mt19937_64 rnd(chrono :: system_clock :: now() .time_since_epoch() .count()) ;
const size_t fread_cnt = 1<<20 ;
const size_t MN = 1e6 + 10 ;
const int mod = 998244353 ;
const int inf = 1e9 + 7 ;
//const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template<typename T=int>
inline T read()
{
	T x = 0 ;  bool f = 0 ;  char ch = gc() ;
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	return f ? -x : x ;
}


inline ll qpow (ll a , ll b = mod-2 , int p = mod) {
	ll res = 1 ;  a %= p ;
	while(b) {
		if(b&1)  res = res*a%p ;
		a = a*a%p , b >>= 1 ;
	}
	return res ;
}
inline ll qqpow (__int128 a , ll b = mod-2 , ll p = mod) {
	__int128 res = 1 ;  a %= p ;
	while(b) {
		if(b&1)  res = res*a%p ;
		a = a*a%p , b >>= 1 ;
	}
	return static_cast<ll>(res) ;
}
inline ll mygcd (ll x , ll y) {
	if(x == 0)  return y ;
	while(x ^= y ^= x ^= y %= x) ;
	return y ;
}
inline ll mylcm (ll x , ll y) {
	return x*y/mygcd(x,y) ;
}
inline ll phi (ll x) {
	ll res = x ;
	for(ll i = 2 ; i*i <= x ; ++ i) {
		if(x % i == 0) {
			res -= res/i ;
		}
		while(x % i == 0)  x /= i ;
	}
	if(x > 1)  res -= res/x ;
	return res ;
}

ll k , a , b , lc , lim ;

inline bool solve()
{
	
	cin >> a >> b >> k , lc = mylcm(a,b) ;
	if(a % 2 == 0 || a % 5 == 0)  return cout << -1 << '\n' , 0 ;
	lim = 1 ;  ll v = 1 , z = phi(a) ;
	while(lim <= z) {
		v = v*10 % a ;
		if(v == 1)  break ;
		++ lim ;
	}
	if(v != 1)  return cout << -1 << '\n' , 0 ;
	v = 1 ;
	for(int i = 1 ; i <= lim ; ++ i)  v = v*10 % lc ;
	if(v == 1)  return cout << -1 << '\n' , 0 ;
	if(b % 2 == 0 || b % 5 == 0) {
		return cout << (qpow(10,lim*k%(mod-1),mod)+mod-1)%mod << '\n' , 0 ;
	}
	z = phi(lc) ; ll res = z ;
	for(ll i = 1 ; i*i <= z ; ++ i) {
		if(z%i == 0) {
			v = i ;
			if(qqpow(10,v,lc) == 1) {
				res = min(res , v) ;
			}
			v = z/i ;
			if(qqpow(10,v,lc) == 1) {
				res = min(res , v) ;
			}
		}
	}
	v = res/mygcd(lim,res) ;
	if(v > k)  cout << (qpow(10,lim*k%(mod-1),mod)+mod-1)%mod << '\n' ;
	else {
		a = (k-1)%(v-1) , b = (k-1)/(v-1) ;
		cout << (qpow(10,(b*v%(mod-1)+a+1)%(mod-1)*lim%(mod-1))+mod-1)%mod << '\n' ;
	}
	
	return 0 ;
}

signed main()
{
//	freopen(".in" , "r" , stdin) ;
//	freopen(".out" , "w" , stdout) ;
	
	cin .tie(0) -> sync_with_stdio(0) ;
	
//	system("fc .out .ans") ;
	
//	int __T_ ;  cin >> __T_ ;  while(__T_ --)  solve() ;
	
//	while(!solve()) ;
	
	solve() ;
	
	return 0 ;
}

```

:::

---

