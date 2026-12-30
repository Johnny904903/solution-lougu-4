# AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 难度：省选/NOI−（difficulty=6）
- 标签：组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc223_d

## 题目描述

现有**特殊卡** $A$ 张、**普通卡** $B$ 张。
由这 $A+B$ 张卡片构成的全排列共有 $(A+B)!$ 种，等概率随机选出其中一种排列，按从上到下的顺序叠成牌堆。
先从牌堆顶部抽取 $K$ 张作为初始手牌。

若手牌中至少存在 $1$ 张**特殊卡**，就重复执行下述操作，否则停止操作：
1. 舍弃手牌中 $1$ 张**特殊卡**，被舍弃的卡片永久移出游戏，既不在手牌也不返回牌堆。
2. 设当前牌堆剩余卡片数为 $c$，从牌堆顶部取 $\min(c,2)$ 张卡牌加入手牌。

求最终手牌的卡片数量的数学期望，结果对 $998244353$ 取模。

共 $T$ 组测试用例，请全部求解。

> ##### 对于答案模 $998244353$ 的说明
> 本题保证所求期望值为有理数，可写作既约分数 $\dfrac{P}{Q}$，且分母 $Q$ 与模数 $998244353$ 互质。
> 我们需要求出唯一整数 $R$，满足：
> $$R \times Q \equiv P \pmod{998244353},\quad 0 \le R < 998244353$$
> 请输出 $R$ 作为答案。

## 输入格式

标准输入格式如下：
> $T$
> 
> $\mathrm{case}_1$
> 
> $\mathrm{case}_2$
> 
> $\vdots$
> 
> $\mathrm{case}_T$

每组测试用例 $\mathrm{case}_t$ 格式为：
> $A\ B\ K$

## 输出格式

共输出 $T$ 行，第 $t$ 行输出第 $t$ 组用例的答案。

## 样例

### 样例输入 #1

```text
4
2 2 3
1 2 1
10 20 4
20 10 4
```

### 样例输出 #1

```text
2
332748119
944679050
774829082
```

## 提示

#### 样例说明
###### 第一组测试用例：
- 初始手牌中至少存在 $1$ 张特殊卡，此时牌堆中仅剩 $1$ 张卡牌；
- 执行 $1$ 次操作后：手牌还剩 $1$ 张特殊卡、$2$ 张普通卡；
- 再执行一次操作：手牌中无特殊卡，仅剩 $2$ 张普通卡，停止操作。
- 最终手牌固定 $2$ 张，期望为 $2$。

###### 第二组测试用例：
- 初始抽 $1$ 张牌。
   - 抽到特殊卡：最终手牌 $2$ 张；
   - 抽到普通卡：最终手牌 $1$ 张。
- 总期望：$\dfrac{1}{3} \times 2 + \dfrac{2}{3} \times 1 = \dfrac{4}{3}$。
- $\dfrac{4}{3}$ 在模 $998244353$ 下等价于 $4 \times 3^{-1} \bmod 998244353 = 332748119$。

#### 题目限制
- $1 \le T \le 10^5$
- $1 \le A,B$
- $1 \le K \le A+B \le 10^7$
- 所有测试用例的 $A+B$ 总和不超过 $10^7$
- 输入全部为整数

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 作者：Exoplanetary_Mirage（UID 1270894）
- 发布时间：2026-07-09 12:48
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/8zlelq6d

我好菜。

注意到假如摸到第 $j$ 张牌就寄了且前面摸到了 $i$ 张抽牌那么需要满足 $j=k+i$。

做完了，枚举 $j$，那么相当于摸到 $j-k$ 张抽牌的方案数。转化为格路计数，初始在 $(0,0)$，摸一张抽牌 $(x,y)\to (x+1,y)$，摸一张普通牌 $(x,y)\to (x,y+1)$，不能碰到 $y=x+k$，[经典问题](https://www.luogu.com.cn/problem/P1641)。

注意到没判断牌抽完的情况，不过这也是简单的，相当于走到 $(a,b)$ 的方案数，那么同理算一下即可。

最后答案要乘上 $\frac1{a+b\choose a}$。

[submission](https://atcoder.jp/contests/arc223/submissions/77293802)

---

### 题解 2：题解：AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 作者：q1uple（UID 539133）
- 发布时间：2026-07-02 07:37
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ejlu2wmr

考虑期望转计数。首先考虑迄今为止抽了 $a$ 张抽牌，$b$ 张普通牌。停止时的条件应该是 $b=a+k$，并且前面没有满足 $b=a+k$，
考虑格路计数，发现就是不能碰 $b=a+k$ 这条直线。首先考虑总的是 ${a+b-1 \choose a} -{a+b-1 \choose a-1}$，钦定了最后一步往上，在乘上剩下的组合数是 ${A-a+B-b\choose A-a}$

特殊情况是 $b<a+k$，这个看成往回走 ${A+B \choose A} -{A+B \choose A+k}$。然后就做完了。

```cpp
void solve(){
    cin>>a>>b>>k;
    int n=a+b;
    fac[0]=1;
    rep(i,1,n) fac[i]=1ll*fac[i-1]*i%mod;
    infac[n]=qp(fac[n],mod-2);
	atrep(i,1,n) infac[i-1]=infac[i]*i%mod;
    int ans=0;
    for(int i=0;i<=a&&i+k<=b;i++){
        int j=i+k;
		ans+=(C(i+j-1,i)-C(i+j-1,i-1)+mod)%mod*C(a-i+b-j,a-i)%mod*j%mod;
		ans%=mod;
    }
    if(a+k>b){
		ans+=(C(a+b,a)-C(a+b,b-k)+mod)%mod*b%mod;
		ans%=mod;
	}
    ans=ans*infac[a+b]%mod*fac[a]%mod*fac[b]%mod;
    cout<<ans<<endl;
}
main(){
```

---

### 题解 3：题解：AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 作者：zt17（UID 677553）
- 发布时间：2026-06-29 12:04
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/94vl8d0r

赛时代码改了 $O(1)$ 个位置就过了，怎么回事呢？

---

接下来把 draw card（共 $A$ 张）叫 A 类牌，normal card（共 $B$ 张）叫 B 类牌。

首先把有标号去了转成无标号，容易发现每个无标号的方案它的发生概率对应成有标号的方案数都是 $A!B!$，所以可以转换成无标号，总方案数变成 $\frac{(A+B)!}{A!B!} = \dbinom{A+B}{A}$。

感觉这个抽卡机制太魔幻了，而且要算得是最终留在手里面的期望牌数。注意到，一张 A 类牌的作用其实是让手上的牌数加 1，假设牌堆顶前 $i$ 张牌有 $cntA$ 张 A，$cntB$ 张 B，那么你抽取前 $i$ 张后最多能在手上留下来 $k+cntA$ 张牌。也就是说，如果抽取前 $i$ 张牌以后游戏结束，需要满足 $cntA + k = cntB$。

那么我们现在其实要找牌对第一个满足 $cntA+k = cntB$ 的位置。把牌堆转换成从 $(0,0)$ 走到 $(A,B)$ 的一条格路，发现要找的位置就是第一个触碰到直线 $y = x+k$ 的点。我们设这个点为 $(y_0-k,y_0)$，这种方案的牌数为 $y_0$。

我们枚举这个点，然后找出 $y_0 = i$ 的方案数乘上 $i$ 记入答案并在最后除以 $\dbinom{A+B}{A}$。

当 $y_0 = i$ 时，我们相当于要求从 $(0,0)$ 到 $(i-k,i)$ 且之前从未碰到过直线 $y = x+k$ 的路径数。令 $X = i-k,Y = i$，我们可以转换为 $(0,0) \rightarrow (X,Y-1) \rightarrow (X,Y) \rightarrow (A,B)$。第一个箭头还有限制不能碰到过直线 $y = x+k$，用反射容斥可以得出答案为 $\dbinom{X+Y}{X} - \dbinom{X+Y}{X-1}$；第三个箭头的方案数为 $\dbinom{A+B-X-Y}{A-X}$。

还有一个问题是可能有路径从始至终都没有碰到过直线 $y = x+k$，我们把总路径数减去碰到过的路径数后乘上 $B$。

时间复杂度为 $O(B)$，需要预处理 $O(A+B+X)$ 的阶乘以及逆元，精细实现可以只用预处理 $O(A+B)$ 范围内的，可以线性求。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<int,ll> pii;
#define fi first
#define se second

const int M = 2e7+10,mod = 998244353;

ll qpow(ll a,int b)
{
    ll ret=1;
    while(b)
    {
        if(b&1) ret = ret * a % mod;
        a = a*a % mod;
        b >>= 1;
    }
    return ret;
}

ll f[M],invf[M];
void init_f(int n)
{
    f[0] = 1;
    for(int i=1;i<=n;i++) f[i] = f[i-1] * i % mod;
    invf[n] = qpow(f[n],mod-2);
    for(int i=n-1;i>=0;i--) invf[i] = invf[i+1] * (i+1) % mod;
}
ll C(int n,int m)
{
    if(n < m || m < 0 || n < 0) return 0;
    return f[n] * invf[m] % mod * invf[n-m] % mod;
}

int k,a,b;

ll to(int a,int b,int c,int d)
{
    if(a>c||b>d) return 0;
    return C(c+d-a-b,c-a);
}

void solve()
{
    cin >> a >> b >> k;
    ll ans=0,sum=C(a+b,a);
    for(int y=k;y<b;y++)
    {
        int x=y-k;
        ll now = (C(x+y-1,x) - C(x+y-1,x-1) + mod) % mod;
        now = now * to(x,y,a,b) % mod;
        sum = (sum - now + mod) % mod;
        ans = (ans + now*y % mod) % mod;
    }
    ans = (ans + sum*b % mod) % mod;
    ans = ans * qpow(C(a+b,a),mod-2) % mod;
    cout << ans << '\n';
}

signed main()
{
    init_f(2e7);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    int T;
    cin >> T;
    while(T--)
    {
        solve();
    }
    return 0;
}
```
[Submission (AC 341ms)](https://atcoder.jp/contests/arc223/submissions/77066210)

---

### 题解 4：题解：AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 作者：残阳如血（UID 726139）
- 发布时间：2026-07-07 19:21
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/u7fba3yb

首先可以发现可以转化为无标号。

为了更好地刻画题目，引入能量 $E$ 的概念，描述继续摸卡的能力：
- 初始能量 $E\gets K$。
- 遇见普通卡 $E\gets E-1$。
- 遇见抽卡卡，等价于可以多摸一张，$E\gets E+1$。
- 显然当 $E=0$ 时，终止。

由上面可以很容易发现如果要继续，则始终满足普通卡数 $<$ 抽卡卡数 $+\,K$。

可以联想到 Catalan 数，那么以抽卡卡数为 $x$ 轴，普通卡数为 $y$ 轴，那么等价于从 $(0,0)$ 出发，不能触碰到直线 $y=x+K$。

直线上的每个整点对应着一种得分情况，假设在 $(u,u+K)$ 终止，得分为 $u+K$，方案数可以如下计算：
- $(0,0)\leadsto(u,u+K)$，终点外不触碰直线，$\dbinom{2u + K - 1}{u}-\dbinom{2u + K - 1}{u-1}$。
- $(u,u+K)\leadsto(A,B)$，随便走，$\dbinom{A + B - 2u - K}{A-u}$。

另外可能直接在不触碰直线的情况下到达 $(A,B)$，$\dbinom{A+B}{A}-\dbinom{A+B}{A+K}$。

根据期望线性性，所有情况的得分之和除以总方案数即为答案。

:::success[Code]
```cpp
using mint = modint998244353;
constexpr int N = 2e7 + 10;
constexpr int MOD = 998244353;

mint fact[N], inv_fact[N];

void init() {
  fact[0] = 1;
  for (int i = 1; i < N; ++i) fact[i] = fact[i - 1] * i;
  inv_fact[N - 1] = fact[N - 1].inv();
  for (int i = N - 2; ~i; --i) inv_fact[i] = inv_fact[i + 1] * (i + 1);
}

mint C(int n, int m) {
  return 0 <= m && m <= n ? fact[n] * inv_fact[m] * inv_fact[n - m] : 0;
}

void solve() {
  int A, B, K; std::cin >> A >> B >> K;
  mint sum = 0;
  if (B < A + K) sum += B * (C(A + B, A) - C(A + B, A + K));
  for (int u = 0; u <= std::min(A, B - K); ++u)
    sum += (u + K) * C(A + B - 2 * u - K, A - u) * (C(2 * u + K - 1, u) - C(2 * u + K - 1, u - 1));
  std::cout << (sum / C(A + B, A)).val() << "\n";
}
```
:::

---

### 题解 5：AT_arc223_d Xpectation of Cards in Hand with Laboratory 题解

- 作者：zrl123456（UID 1115784）
- 发布时间：2026-06-30 23:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/skrrqxmo

:::::success[Hint 1]
我们根据牌组是否为空分类讨论，考虑观察操作结束的充要条件后考虑使用单线反射容斥。
:::::
:::::success[Hint 2]
利用同样的方式解决另外一种情况。
:::::
#### 对应 Hint 1：  
我们发现最终有个 $\min(c,2)$ 比较烦人，我们先考虑根据牌组最终是否为空进行分类讨论。

对于牌组最终不空的情况，我们考虑观察操作结束的充要条件，设手牌中抽奖牌有 $i$ 张（包括已经用掉的），普通牌有 $j$ 张，那么我们考虑观察每次进行一次抽奖后手牌中牌数的变化，容易发现每次都会增加 $1$，那么进行 $i$ 次抽奖手牌中就会有 $k+i$ 张，那么我们要让手牌中全部是普通牌那么就需要满足 $j=k+i$。  

考虑我们得到这个后可以干什么，我们不妨枚举 $i$。我们不妨将其刻画到坐标系上，那么我们就需要从 $(0,0)$ 不断向右或向上走到 $(i,i+k)$ 且中途不触碰 $j=k+i$ 这条直线，容易发现最后一步一定是向上，那么我们将最终坐标从 $(i,i+k)$ 转化到 $(i,i+k-1)$，根据单线反射容斥我们可以得到这个东西的方案数为 $\binom{i+k-1}i-\binom{i+k-1}{i-1}$。  

我们考虑进一步求出这种情况的贡献，从 $(i,i+k)$ 进一步走到 $(a,b)$ 的方案数我们容易得到就是 $\binom{a-i+b-(i+k)}{a-i}$，同时这种情况下最终会有 $i+k$ 张手牌，这三项乘起来就是这种情况的答案。
#### 对应 Hint 2：  
我们考虑通过同样的方式解决另外一种情况，我们容易得到这种情况下一定是 $j<k+i$ 在任何时候都成立，那么首先我们肯定有 $b<k+a$。

那么我们考虑同样根据单线反射容斥的结论得到这类的方案数，我们容易直接得到一共有 $\binom{a+b}a-\binom{a+b}{a+k}$ 种情况，同时最终会贡献 $b$，那么这种情况我们也讨论完了。  

这样我们就做完了这道题。  
时空复杂度均为 $\Theta(a+b)$。

:::::success[code]
```cpp
#include<bits/stdc++.h>
#define inl inline
#define int long long
#define lll __int128
#define fst ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define rep(i,x,y) for(int i=x;i<=(y);++i) 
#define per(i,x,y) for(int i=x;i>=(y);--i)
#define rpr(i,x,y,z) for(int i=x;i<=(y);i+=z)
#define epe(i,x,y,z) for(int i=x;i>=(y);i-=z)
#define repe(i,x,y) for(i=x;i<=(y);++i) 
#define endl '\n'
#define INF 1e16
#define pb push_back
#define pob pop_back
#define pf push_front
#define pof pop_front 
#define fi first
#define se second
#define lcm(x,y) x/__gcd(x,y)*y
#define ull unsigned long long
#define prr make_pair
#define pii pair<int,int> 
#define gt(s) getline(cin,s)
#define at(x,y) for(const auto &x:y)
#define ff fflush(stdout)
#define mt(x,y) memset(x,y,sizeof(x))
#define idg isdigit
#define fp(s) string ssss=s;freopen((ssss+".in").c_str(),"r",stdin);freopen((ssss+\
".out").c_str(),"w",stdout);
#define sstr stringstream 
#define all(x) x.begin(),x.end()
#define mcy(a,b) memcpy(a,b,sizeof(b))
#define ui unsigned
#define si signed
#define eb emplace_back
#define pff(x) ((x)*(x))
#define eush emplace
#define double long double
#define pdi pair<double,int>
#ifdef __unix__
#define gc getchar_unlocked
#else
#define gc _getchar_nolock
#endif
#ifdef __unix__
#define pc putchar_unlocked
#else
#define pc _putchar_nolock
#endif
using namespace std;
const int N=2e7+5,MOD=998244353;
int fac[N],iv[N],inv[N];
inl int binom(int a,int b){
	if(a<b||a<0||b<0) return 0;
	return fac[a]*inv[b]%MOD*inv[a-b]%MOD;
}
inl int ibinom(int a,int b){
	if(a<b||a<0||b<0) return 0;
	return inv[a]*fac[b]%MOD*fac[a-b]%MOD;
}
inl int addm(int a){
	if(a>=MOD) return a-MOD;
	return a;
}
inl void solve(){
	int a,b,k,ans=0;
	cin>>a>>b>>k;
	rep(i,0,a) (ans+=(i+k)*addm(binom((i<<1)+k-1,i)+MOD-binom((i<<1)+k-1,i-1))%MOD*binom(a-i+b-(i+k),a-i))%=MOD;
	if(b<a+k) (ans+=b*addm(binom(a+b,a)-binom(a+b,a+k)+MOD))%=MOD;
	cout<<ans*ibinom(a+b,a)%MOD<<endl;
}
signed main(){
	fst;
	int t;
	cin>>t;
	fac[0]=iv[1]=inv[0]=1;
	rep(i,1,1e7) fac[i]=fac[i-1]*i%MOD;
	rep(i,2,1e7) iv[i]=(MOD-MOD/i)*iv[MOD%i]%MOD;
	rep(i,1,1e7) inv[i]=inv[i-1]*iv[i]%MOD;
	while(t--) solve(); 
	return 'T'^'0'^'m'^'l'^'e';
} 
```
:::::

---

### 题解 6：题解：AT_arc223_d Xpectation of Cards in Hand with Laboratory

- 作者：cbcyh（UID 1597658）
- 发布时间：2026-07-26 16:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rr043yuf

一个不错的 trick 是把期望转为计数。  
首先，若整个过程一共抽到过 $x$ 张特殊卡，那么整个过程抽到的普通卡肯定就有 $x+K$ 张。  
:::info[证明]
设普通卡数量减去特殊卡数量为 $k$。  
如果一张特殊卡抽出两张普通卡，那么就不能连锁抽下去了，此时这张特殊卡对 $k$ 的贡献为 $1$。  
如果一张特殊卡抽出两张特殊卡，那么只考虑这张特殊卡，对 $k$ 的贡献为 $-1$。因为抽出的两张卡的贡献会被单独考虑。  
如果一张特殊卡抽出一张普通卡和一张特殊卡，那么这张特殊卡对 $k$ 的贡献为 $0$。  
初始时的特殊卡都会触发一连串的连锁反应，但是最终都会以第 $1$ 种情况结束。  
接下来使用归纳法，按照从分支到源点的顺序，对于一个非分支结束的点，如果是第 $3$ 种情况，那么自身的贡献 $0$ 和连出去的特殊卡的贡献 $1$，加起来贡献还是 $1$。否则这个点肯定是第 $2$ 种情况，但是这两个分支的贡献都是 $1$，加上自身的贡献 $-1$，这个点及其分支的贡献还是 $1$。  
综上，每个分支对 $k$ 的贡献为 $1$，那么普通卡和特殊卡数量的差等于初始时普通卡的数量加上初始时特殊卡的数量，也就是初始时所有卡的数量，即 $K$。证毕。
:::  
以特殊卡数量为 $x$ 轴，普通卡数量为 $y$ 轴，建立平面直角坐标系。不难发现，不考虑抽光的情况下，抽卡结束的条件是 $y-x=K$，也就是碰到 $y=x+K$ 这条直线。  
问题转化为：  
> 给定一个直角坐标系上的直线，从原点出发，每次随机向右或向上 $1$ 个单位，与直线第 $1$ 次相交后结束，求这样的路径期望长度。

求期望长度，可以转化为每种长度乘这种长度的路径数，最后再除掉所有路径数。  
枚举相交时的 $x$，则相交的点为 $(x,x+K)$。又因为只能向右向上，但是该点左侧的点为 $(x-1,x+K)$，在直线上方，所以走到 $(x,x+K)$ 只可能是从 $(x,x+K-1)$ 这个点走过来，只需要求到 $(x,x+K-1)$ 的方案数就行了。  
没有任何限制肯定是好求的，但是我们要求不碰到 $y=x+K$ 这条直线，怎么办呢？  
取 $(x,x+K-1)$ 关于直线 $y=x+K$ 的对称点 $(x-1,x+K)$，不碰到直线 $y=x+K$ 走到 $(x,x+K-1)$ 的方案数就是走到 $(x,x+K-1)$ 的方案数减走到 $(x-1,x+K)$ 的方案数。  
:::warning[为什么？]
因为是对称点，所以每一条走到 $(x-1,x+K)$ 的路径都能对称成为走到 $x,x+K-1$ 的路径，然而点 $(x-1,x+K)$ 在直线 $y=x+K$ 上方，所以走到这个点肯定要碰到直线 $y=x+K$，对称过去的路径也是会碰到的，因此可以这么算方案数。  
:::  
抽完所有牌对应的点为 $(A,B)$，不碰直线 $y=x+K$ 走到这个点的方案数大致同上，要注意该点关于直线 $y=x+K$ 的对称点为 $(B-K，A-K)$。  
:::warning[一些细节]
枚举一个点并求出方案数来之后，不要忘记除了这条路径上用到的卡牌，还有没抽到的牌，这些牌可以任意排列，任意排列的方案数应该被考虑进答案。  
按上述方法求出来的方案数，还应该乘所有牌任意排列的方案数。  
当然，上面提到的随机排列的方案数绝对不是用阶乘来算，$x$ 张特殊卡，$y$ 张普通卡任意排列的方案数应该为 $x+y\choose x$ 或 $x+y\choose y$。
:::
时间复杂度为 $\mathcal{O}((A+B)\log(A+B))$，写得好就是 $\mathcal{O}(A+B)$。  
:::success[code & [AC link](https://atcoder.jp/contests/arc223/submissions/77738429)]
```
#include <bits/stdc++.h>
using namespace std;
#define ll long long

const int N = 20001000;
const ll mod = 998244353;

int test, a, b, k;
ll s[N], sinv[N], inv[N], ans;
inline void init ();
inline void solve ();

int main () {
	for (init(), scanf ("%d", &test); test--; solve ());
	return 0;
}

inline ll C (int n, int m) { if (m < 0 || n < m) return 0ll;
	return s[n] * sinv[n - m] % mod * sinv[m] % mod;
}
inline ll C2 (int n, int m) { if (m < 0 || n < m) return 0ll;
	return s[m] * s[n - m] % mod * sinv[n] % mod;
}

inline void solve () { scanf ("%d %d %d", &a, &b, &k); ans = 0ll;
	for (int i = 0; i <= a; i++) { ll ret = (C (2 * i + k - 1, i) + mod - C (2 * i + k - 1, i - 1)) % mod;
		ans = (ans + (ll)(i + k) * ret % mod * C (a - i + b - i - k, a - i) % mod) % mod;
	} if (b < a + k) ans += (ll)b * ((C (a + b, a) + mod - C (a + b, a + k)) % mod) % mod; 
	printf ("%lld\n", ans * C2 (a + b, a) % mod);
	return;
}

inline void init () { s[0] = sinv[0] = inv[0] = 1ll;
	for (int i = 1; i <= 20000000; i++) { s[i] = s[i - 1] * i % mod;
		if (i == 1) inv[i] = 1ll; else inv[i] = (mod - mod / i) * inv[mod % i] % mod;
		sinv[i] = sinv[i - 1] * inv[i] % mod;
	}
}
```
:::

---

### 题解 7：题解：AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 作者：Zjh6666（UID 740966）
- 发布时间：2026-11-04 08:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5hjvgvkl

格路计数神题。

考虑将原问题转化为格路计数，那么后来又进行了 $x$ 轮，选了 $x$ 张特殊牌，$k+x$ 张普通牌，就相当于要到达 $(x,k+x)$，且中间不能碰到 $y=x+k$ 这条线。

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/htr6cxw0.webp)

因为不能碰到，所以最后一步一定是向上走，因为如果是向右走那他上一次在的位置就不合法了。

于是上述条件就等价于要到达 $(x,k+x-1)$，且中间不能越过 $y=x+k-1$ 这条线。不能越过是因为越过了就相当于要再往上走一步，就会碰到 $y=x+k$ 这条线了，到达 $(x,k+x-1)$ 是因为最后一步一定向上。

容易发现，这跟卡特兰数非常像，考虑第一次越过的点 $(p,p+k)$，可以发现，此时走了 $p$ 步向右，$p+k$ 步向上，那么要到达 $(x,x+k-1)$ 就还剩 $x-p$ 步向右，$x-p-1$ 步向上。

考虑将剩余的路线翻转，向右变成向上，向上变成向右，那么总共就会向右 $p+(x-p-1)=x-1$ 步，向上 $(p+k)+(x-p)=x+k$ 步，就一定会到达 $(x-1,x+k)$ 了。

可以发现，对于每个不合法的路径，都能对应一条从 $(0,0)$ 到 $(x-1,x+k)$ 的路径，每条从 $(0,0)$ 到 $(x-1,x+k)$ 的路径一定会超过 $y=x+k-1$，因为终点都超过了，那么取超过的第一个点，将他翻转下来，就对应能一条不合法路径了。

所以方案数就等于 $C_{x+x+k}^{x}-C_{x+x+k-1}^{x-1}$ 了。

但是我们发现上面的是当 $a+k\le b$ 的情况。

![image-3.png](https://cdn.luogu.com.cn/upload/image_hosting/aiid5cvz.webp)

对于 $a+k>b$ 的情况，我们发现还要算一种从 $(0,0)$ 走到 $(a,b)$ 且不碰 $y=x+k$ 的方案数。

同理，我们可以看成不超过 $y=x+k-1$，因为超过就一定会碰到了。

同样考虑第一次超过的点 $(p,p+k)$。可以发现，此时走了 $p$ 步向右，$p+k$ 步向上，那么要到达 $(a,b)$ 就还剩 $a-p$ 步向右，$b-p-k$ 步向上。

同样考虑将剩余的路线翻转，向右变成向上，向上变成向右，那么总共就会向右 $p+(b-p-k)=b-k$ 步，向上 $(p+k)+(a-p)=a+k$ 步，就一定会到达 $(b-k,a+k)$ 了。

同理，对于每个不合法的路径，都能对应一条从 $(0,0)$ 到 $(b-k,a+k)$ 的路径，那么这部分的方案即为 $C_{a+b}^a-C_{a+b}^{a+k}$。

---

### 题解 8：水题解

- 作者：Yu_Chengxuan（UID 782210）
- 发布时间：2026-07-27 11:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b7zmq0gg

下面称“普通卡”为“杀”，“特殊卡”为“无中生有”。

我们发现打出“杀”等价于亏损一张牌，而打出“无中生有”等价于获得一张牌。设当前抽到了 $x$ 张“杀”，$y$ 张“无中生有”，则停止条件应该是 $x = y + k$。

考虑枚举 $y$，问题转化为一个格路计数问题：从 $(0, 0)$ 出发，抽到了“无中生有”则 $(x, y) \to (x, y + 1)$，抽到了“杀”则 $(x, y) \to (x + 1, y)$，限制是不能碰到 $x = y + k$，要求走到 $(y + k, y)$ 的方案数。

这个问题是经典问题，在此不多赘述。方案数之和乘上 $\frac{1}{a + b \choose a}$ 就是最终答案。

---

### 题解 9：题解：AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 作者：EricWan（UID 377873）
- 发布时间：2026-07-01 10:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1ed4qqxd

差 10min 调出来，严肃坠机。

设有 $m=A$ 个卡和 $B$ 个砖头排成一排（设 $n=A+B$），先抽 $k$ 个，卡可以再抽两个物品，直到卡用完。问期望获得砖头数。

枚举前 $k$ 个物品里面有 $i$ 个卡，后面又多取了 $j$ 次的情况。发现如果没有取玩，方案数比较好判断，因此只枚举 $1\le j\le\left\lceil\frac{n-k}2\right\rceil-1$，再加上前 $k$ 个物品没有卡的情况，用总方案数减这些情况就是取完的情况。

考虑这样做的方案数怎么算，每次多取两个物品，就有两种方案不变卡的数量，各有一种情况让卡的数量加一或减一。因为第 $j$ 次取完后恰好结束，所以第 $j$ 次不可以拿到卡，所以第 $j-1$ 次结束后恰好剩一个卡。刻画一种格路计数，横坐标为额外取物次数，纵坐标为还剩下的卡数，那么初始在 $(0,i)$，需要走到 $(j,0)$，在走到终点前不能接触 $x$ 轴，转化一下，相当于走到 $(j-1,1)$ 不能接触 $x$ 轴，反射容斥，得到走到 $(j-1,1)$ 减走到 $(j-1,-1)$。把整个纸转一下发现这个就是组合数，推出来横坐标移动 $x$，纵坐标向下移动 $y$ 的方案数是 $\binom{2x}{x-y}$。带回刚才的反射容斥，发现这一部分对和的方案数是：

$$\sum_{i=0}^k\sum_{j=1}^{\min\{m+1,\left\lceil\frac{n-k}2\right\rceil-1\}}\binom ki\binom{2j-2}{j-i}\binom{2j-2}{j-i-2}\binom{n-k-2j}{m-j}$$

答案和为：

$$\sum_{i=0}^k\sum_{j=1}^{\min\{m+1,\left\lceil\frac{n-k}2\right\rceil-1\}}\binom ki\binom{2j-2}{j-i}\binom{2j-2}{j-i-2}\binom{n-k-2j}{m-j}(k+j)$$

对于啥都不能取，方案数是 $\binom{n-k}{n-m-k}$，每个方案答案为 $k$。

对于能取完，方案数是 $\binom nm$ 减上面全部方案数，每个方案的答案为 $n-m$。

因此问题就是快速计算上面两个复杂的式子。

方法是这样的：观察到对于 $j$ 的限制更复杂，同时还有更多项元素只于 $j$ 有关，因此交换两个循环，发现内部是一个范德蒙德卷积，然后就做完了，懒得写过程了，结果直接看代码吧。

复杂度 $O(n)$。

:::success[代码]
```cpp
// Problem: D - Xpectation of Cards in Hand with Laboratory
// Contest: AtCoder - AtCoder Regular Contest 223
// URL: https://atcoder.jp/contests/arc223/tasks/arc223_d
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include <bits/stdc++.h>
// #include <bits/extc++.h>
#define multiple_cases(T) signed T; cin >> T; while (T--)
#define variable_name(x) #x
#define all(x) (x).begin(), (x).end()
#define adebug(a, b, c) #a << "[" << (b) << "..." << (c) << "] = " << vector<typename decay<decltype(*((a) + (b)))>::type>((a) + (b), (a) + (c) + 1)
#define file_io(a) (freopen(#a ".in", "r", stdin), freopen(#a ".out", "w", stdout))
#ifdef assert
#undef assert
#endif
#define assert(x) if (!(x)) { std::cerr << "Assertion failed: " << #x << ", line " << __LINE__ << std::endl; exit(1); } else;
using namespace std;
// using namespace __gnu_cxx;
// using namespace __gnu_pbds;
const int mod = 998244353;
template<typename T, typename Tb>
T quickpower(T a, Tb b) {
	if (b < 0) b = b % (mod - 1) + mod - 1;
	T c = 1;
	while (b) {
		if (b & 1) {
			c *= a;
			c %= mod;
		}
		a *= a;
		a %= mod;
		b >>= 1;
	}
	return c;
}
template<typename T, typename Tb>
T auto_quickpower(T a, Tb b) {
	T c = 1;
	while (b) {
		if (b & 1) {
			c *= a;
		}
		a *= a;
		b >>= 1;
	}
	return c;
}
namespace quick_io {
	template<typename... Args>
	ostream& operator<<(ostream& os, const tuple<Args...>& t);
	template<typename T, typename Alloc>
	ostream &operator<<(ostream &A, const vector<T, Alloc> &b);
	template<typename T, typename Alloc>
	ostream &operator<<(ostream &A, const deque<T, Alloc> &b);
	template<typename T1, typename T2>
	ostream &operator<<(ostream &A, const pair<T1, T2> &b);
	template<typename T, typename Compare, typename Alloc>
	ostream &operator<<(ostream &A, const set<T, Compare, Alloc> &b);
	template<typename T, typename Compare, typename Alloc>
	ostream &operator<<(ostream &A, const multiset<T, Compare, Alloc> &b);
	template<typename T, typename T2, typename Compare, typename Alloc>
	ostream &operator<<(ostream &A, const map<T, T2, Compare, Alloc> &b);
	template<typename T, typename T2, typename Compare, typename Alloc>
	ostream &operator<<(ostream &A, const multimap<T, T2, Compare, Alloc> &b);
	template<typename T, typename Hash, typename KeyEqual, typename Alloc>
	ostream &operator<<(ostream &A, const unordered_set<T, Hash, KeyEqual, Alloc> &b);
	template<typename T, typename Hash, typename KeyEqual, typename Alloc>
	ostream &operator<<(ostream &A, const unordered_multiset<T, Hash, KeyEqual, Alloc> &b);
	template<typename T, typename T2, typename Hash, typename KeyEqual, typename Alloc>
	ostream &operator<<(ostream &A, const unordered_map<T, T2, Hash, KeyEqual, Alloc> &b);
	template<typename T, typename T2, typename Hash, typename KeyEqual, typename Alloc>
	ostream &operator<<(ostream &A, const unordered_multimap<T, T2, Hash, KeyEqual, Alloc> &b);
	template<typename T, typename Alloc>
	ostream &operator<<(ostream &A, const vector<T, Alloc> &b) {
		A << "[";
		for (typename vector<T, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "]";
	}
	template<typename T, typename Alloc>
	ostream &operator<<(ostream &A, const deque<T, Alloc> &b) {
		A << "[";
		for (typename deque<T, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "]";
	}
	template<typename T1, typename T2>
	ostream &operator<<(ostream &A, const pair<T1, T2> &b) {
		return A << '(' << b.first << ',' << b.second << ')';
	}
	template<typename T, typename Compare, typename Alloc>
	ostream &operator<<(ostream &A, const set<T, Compare, Alloc> &b) {
		A << "{";
		for (typename set<T, Compare, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "}";
	}
	template<typename T, typename Compare, typename Alloc>
	ostream &operator<<(ostream &A, const multiset<T, Compare, Alloc> &b) {
		A << "{";
		for (typename multiset<T, Compare, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "}";
	}
	template<typename T, typename T2, typename Compare, typename Alloc>
	ostream &operator<<(ostream &A, const map<T, T2, Compare, Alloc> &b) {
		A << "{";
		for (typename map<T, T2, Compare, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "}";
	}
	template<typename T, typename T2, typename Compare, typename Alloc>
	ostream &operator<<(ostream &A, const multimap<T, T2, Compare, Alloc> &b) {
		A << "{";
		for (typename multimap<T, T2, Compare, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "}";
	}
	template<typename T, typename Hash, typename KeyEqual, typename Alloc>
	ostream &operator<<(ostream &A, const unordered_set<T, Hash, KeyEqual, Alloc> &b) {
		A << "{";
		for (typename unordered_set<T, Hash, KeyEqual, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "}";
	}
	template<typename T, typename Hash, typename KeyEqual, typename Alloc>
	ostream &operator<<(ostream &A, const unordered_multiset<T, Hash, KeyEqual, Alloc> &b) {
		A << "{";
		for (typename unordered_multiset<T, Hash, KeyEqual, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "}";
	}
	template<typename T, typename T2, typename Hash, typename KeyEqual, typename Alloc>
	ostream &operator<<(ostream &A, const unordered_map<T, T2, Hash, KeyEqual, Alloc> &b) {
		A << "{";
		for (typename unordered_map<T, T2, Hash, KeyEqual, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "}";
	}
	template<typename T, typename T2, typename Hash, typename KeyEqual, typename Alloc>
	ostream &operator<<(ostream &A, const unordered_multimap<T, T2, Hash, KeyEqual, Alloc> &b) {
		A << "{";
		for (typename unordered_multimap<T, T2, Hash, KeyEqual, Alloc>::const_iterator it = b.begin(); it != b.end(); ++it) {
			if (it != b.begin()) A << ",";
			A << *it;
		}
		return A << "}";
	}
	void print_tuple(ostream&, const tuple<>&) {}
	template<typename T, typename... Rest>
	void print_tuple(ostream& os, const tuple<T, Rest...>& t) {
		os << get<0>(t);
	    if (sizeof...(Rest) > 0) {
			os << ",";
			print_tuple(os, reinterpret_cast<const tuple<Rest...>&>(t));
		}
	}
	template<typename... Args>
	ostream& operator<<(ostream& os, const tuple<Args...>& t) {
		os << "(";
	    print_tuple(os, t);
		return os << ")";
	}
	template<typename T1, typename T2>
	istream &operator>>(istream &A, pair<T1, T2> &b) {
		return A >> b.first >> b.second;
	}
	template<typename T>
	void print_array(T b, T e, string s = " ") {
		while (b != e) {
			cout << *b;
			b++;
			if (b != e) {
				cout << s;
			}
		}
	}
	template<typename T>
	void auto_print(T &b, size_t n, string s = " ") {
		for (size_t i = 1; i < n; i++) {
			cout << b[i] << s;
		}
		cout << b[n];
	}
	template<typename T>
	void auto_print(T &b, string s = " ") {
		for (auto i : b) {
			cout << i << s;
		}
	}
	template<typename T>
	void print_n(T b, size_t n, string s = " ") {
		if (n == 0) return;
		cout << *b;
		for (size_t i = 1; i < n; i++) {
			b++;
			cout << s << *b;
		}
	}
	template<typename T>
	void read_array(T b, T e) {
		while (b != e) {
			cin >> *b;
			b++;
		}
	}
	template<typename T>
	void auto_read(T &b, size_t n) {
		for (size_t i = 1; i <= n; i++) {
			cin >> b[i];
		}
	}
	template<typename T>
	void read_n(T b, size_t n) {
		cin >> *b;
		for (size_t i = 1; i < n; i++) {
			b++;
			cin >> *b;
		}
	}
	template <typename T>
	std::string to_string(const T& value) {
		std::ostringstream oss;
		oss << value;
		return oss.str();
	}
	std::string debug_index() {
		return "";
	}
	template <typename first_t, typename... rest_t>
	std::string debug_index(const first_t& first, const rest_t&... rest) {
		return "[" + to_string(first) + "]" + debug_index(rest...);
	}
	template <typename T>
	auto get_value(T&& arr) -> decltype(std::forward<T>(arr)) {
		return std::forward<T>(arr);
	}
	template <typename T, typename first_t, typename... rest_t>
	auto get_value(T&& arr, first_t&& first, rest_t&&... rest) {
		return get_value(
			std::forward<T>(arr)[std::forward<first_t>(first)],
			std::forward<rest_t>(rest)...
		);
	}
	#define debug(first, ...) #first << debug_index(__VA_ARGS__) << " = " << get_value(first, ##__VA_ARGS__)
	#define spc << ' ' <<
	#undef quick_io_int_length_limit
	#undef quick_io_int_radix_type
	#undef quick_io_length_type
}
using namespace quick_io;
namespace MATH {
	template<typename Ta, typename Tb, typename Tm>
	Ta quickpower(Ta a, Tb b, Tm MOD) { // MOD \in P
		if (b < 0) {
			b = b % (MOD - 1) + MOD - 1;
		}
		a %= MOD;
		Ta c = 1;
		while (b) {
			if (b & 1) {
				c *= a;
				c %= MOD;
			}
			a *= a;
			a %= MOD;
			b >>= 1;
		}
		return c;
	}
	template<typename T>
	T gcd(T a, T b) {
		if (b == T(0))
			return a;
		return gcd(b, a % b);
	}
	template<typename T>
	T lcm(T a, T b) {
		return a * b / gcd(a, b);
	}
	template<typename T, typename T1, typename T2>
	T exgcd(T a, T b, T1 &x, T2 &y) {
		if (b == 0) {
			x = 1;
			y = 0;
			return a;
		}
		T ans = exgcd(b, a % b, x, y);
		T1 X = y;
		T2 Y = (T2)x - ((T2)a / (T2)b) * y;
		x = X;
		y = Y;
		return ans;
	}
	int log2_(char k) { return 31 - __builtin_clz((unsigned int)k); }
	int log2_(unsigned char k) { return 31 - __builtin_clz((unsigned int)k); }
	int log2_(short k) { return 31 - __builtin_clz((unsigned int)k); }
	int log2_(unsigned short k) { return 31 - __builtin_clz((unsigned int)k); }
	int log2_(int k) { return 31 - __builtin_clz((unsigned int)k); }
	int log2_(unsigned int k) { return 31 - __builtin_clz((unsigned int)k); }
	int log2_(long long k) { return 63 - __builtin_clzll((unsigned long long)k); }
	int log2_(unsigned long long k) { return 63 - __builtin_clzll((unsigned long long)k); }
	template<typename T, typename T2>
	void build_power(T *power_array, T2 power_base, size_t len) {
		power_array[0] = 1;
		for (size_t i = 1; i <= len; i++) {
			power_array[i] = power_array[i - 1] * (T)power_base;
		}
	}
	template<typename T1, typename T2>
	void build_factorial(int n, T1 *f, T2 *inv) {
		f[0] = 1;
		for (int i = 1; i <= n; i++) {
			f[i] = f[i - 1] * (T1)i;
		}
		if (inv == nullptr) {
			return;
		}
		inv[n] = T2(1) / T2(f[n]);
		for (int i = n - 1; i >= 0; i--) {
			inv[i] = inv[i + 1] * (T2)(i + 1);
		}
	}
	template<typename T1, typename T2>
	T1 C(size_t n, size_t m, T1 *f, T2 *i) {
		if (m > n) return 0;
		return f[n] * (T1)i[m] * (T1)i[n - m];
	}
}
namespace modulo_int {
	#define mint_int long long
	void exgcd(mint_int& x, mint_int& y, mint_int n, mint_int m) {
		if (m) {
			exgcd(y, x, m, n % m);
			y -= n / m * x;
		} else {
			x = 1;
			y = 0;
		}
	}
	mint_int mint_exgcd_a, mint_exgcd_b;
	#define mint_mod mod
	struct mint {
		mint_int n;
		mint() : n(0) {}
		mint(const mint_int &_n) { n = (_n % mint_mod + mint_mod) % mint_mod; }
		template<typename T> const mint operator+(const T &x) const { return n + mint(x).n; }
		template<typename T> const mint operator-(const T &x) const { return n - mint(x).n; }
		template<typename T> const mint operator*(const T &x) const { return n * mint(x).n; }
		template<typename T> const mint operator%(const T &x) const { return n % mint(x).n; }
		template<typename T> const mint operator|(const T &x) const { return n | mint(x).n; }
		template<typename T> const mint operator&(const T &x) const { return n & mint(x).n; }
		template<typename T> const mint operator^(const T &x) const { return n ^ mint(x).n; }
		template<typename T> const mint operator/(const T &x) const {
			exgcd(mint_exgcd_a, mint_exgcd_b, mint(x).n, mint_mod);
			return n * mint_exgcd_a;
		}
		template<typename T> mint &operator+=(const T x) { return *this = *this + (mint)x; }
		template<typename T> mint &operator-=(const T x) { return *this = *this - (mint)x; }
		template<typename T> mint &operator*=(const T x) { return *this = *this * (mint)x; }
		template<typename T> mint &operator/=(const T x) { return *this = *this / (mint)x; }
		template<typename T> mint &operator%=(const T x) { return *this = *this % (mint)x; }
		template<typename T> mint &operator|=(const T x) { return *this = *this | (mint)x; }
		template<typename T> mint &operator&=(const T x) { return *this = *this & (mint)x; }
		template<typename T> mint &operator^=(const T x) { return *this = *this ^ (mint)x; }
		mint &operator++() { return *this = n + 1; }
		mint &operator--() { return *this = n - 1; }
		mint operator++(signed) {
			n = ((n + 1 == mint_mod) ? 0 : (n + 1));
			return n - 1;
		}
		mint operator--(signed) {
			n = (n ? (n - 1) : (mint_mod - 1));
			return n + 1;
		}
		template<typename T> bool  operator<(const T &b) { return n <  mint(b).n; }
		template<typename T> bool operator<=(const T &b) { return n <= mint(b).n; }
		template<typename T> bool  operator>(const T &b) { return n >  mint(b).n; }
		template<typename T> bool operator>=(const T &b) { return n >= mint(b).n; }
		template<typename T> bool operator==(const T &b) { return n == mint(b).n; }
		template<typename T> bool operator!=(const T &b) { return n != mint(b).n; }
		operator mint_int() const { return n; }
		mint operator-() const { return -n; }
		const mint &operator+() const { return *this; }
	};
	istream &operator>>(istream &A, mint &b) {
		mint_int c;
		A >> c;
		b = c;
		return A;
	}
	ostream &operator<<(ostream &A, const mint &b) {
		return A << b.n;
	}
	#undef mint_mod
	#undef mint_int
}
// namespace std {
	// template<> struct   is_integral<         __int128> : public true_type {};
	// template<> struct   is_integral<unsigned __int128> : public true_type {};
	// template<> struct     is_signed<         __int128> : public true_type {};
	// template<> struct     is_signed<unsigned __int128> : public false_type {};
	// template<> struct   is_unsigned<         __int128> : public false_type {};
	// template<> struct   is_unsigned<unsigned __int128> : public true_type {};
	// template<> struct   make_signed<         __int128> { using type = __int128; };
	// template<> struct   make_signed<unsigned __int128> { using type = __int128; };
	// template<> struct make_unsigned<         __int128> { using type = unsigned __int128; };
	// template<> struct make_unsigned<unsigned __int128> { using type = unsigned __int128; };
// }
namespace fast_ios {
	// #define fast_ios_buffer_enough
	// #define fast_is_buffer_enough
	// #define fast_os_buffer_enough
	// #define fast_ios_jump_invisible
	// #define fast_is_jump_invisible
	// #define fast_os_jump_invisible
	#ifdef fast_ios_buffer_enough
		#define fast_is_buffer_enough
		#define fast_os_buffer_enough
	#endif
	#ifdef fast_ios_jump_invisible
		#define fast_is_jump_invisible
		#define fast_os_jump_invisible
	#endif
	template<size_t buffer_size = 65536>
	struct fast_reader_t {
		// short, int, long, long long, __int128
		// unsigned short, int, long, long long, __int128
		// very safe if there are no overflow
		size_t cursor;
		unsigned char c;
		unsigned char buffer[buffer_size];
		inline fast_reader_t() : cursor(buffer_size), c(EOF) {}
		inline unsigned char &get() {
			#ifndef fast_is_buffer_enough
			if (cursor < buffer_size) {
			#endif
				return c = buffer[cursor++];
			#ifndef fast_is_buffer_enough
			}
			for (size_t i = fread(buffer, 1, buffer_size, stdin); i < buffer_size; i++) {
				buffer[i] = EOF;
			}
			return c = buffer[(cursor = 0)++];
			#endif
		}
		inline void unget() {
			cursor--;
		}
		template<typename T>
		typename enable_if<is_integral<T>::value
						&& is_unsigned<T>::value
						&& !is_same<T, unsigned char>::value
						 , fast_reader_t&>::type
		inline operator>>(T &x) {
			x = 0;
			while (get() < '0' || c > '9');
			do {
				x = (x << 3) + (x << 1) + (c ^ '0');
			} while (get() >= '0' && c <= '9');
			#ifndef fast_is_jump_invisible
			unget();
			#endif
			return *this;
		}
		template<typename T>
		typename enable_if<is_integral<T>::value
						&& is_signed<T>::value
						&& !is_same<T, char>::value
						 , fast_reader_t&>::type
		inline operator>>(T &x) {
			typename make_unsigned<T>::type x_ = 0;
			bool sign = false;
			while ((get() < '0' || c > '9') && c != '-' && c != '+');
			if (c == '-') {
				sign = true;
				get();
			} else if (c == '+') {
				get();
			}
			do {
				x_ = (x_ << 3) + (x_ << 1) + (c ^ '0');
			} while (get() >= '0' && c <= '9');
			x = x_;
			if (sign) {
				x = -x;
			}
			#ifndef fast_is_jump_invisible
			unget();
			#endif
			return *this;
		}
		inline fast_reader_t &operator>>(char &x) {
			while (!isgraph(get()));
			x = c;
			return *this;
		}
		inline fast_reader_t &operator>>(unsigned char &x) {
			while (!isgraph(get()));
			x = c;
			return *this;
		}
		inline fast_reader_t &operator>>(string &x) {
			x = "";
			while (get() <= 32);
			do {
				x += c;
			} while (get() > 32);
			#ifndef fast_is_jump_invisible
			unget();
			#endif
			return *this;
		}
		inline fast_reader_t &operator>>(char *x) {
			while (get() <= 32);
			do {
				*(x++) = c;
			} while (get() > 32);
			*x = 0;
			#ifndef fast_is_jump_invisible
			unget();
			#endif
			return *this;
		}
		template<typename T>
		typename enable_if<is_floating_point<T>::value, fast_reader_t&>::type
		inline operator>>(T &x) {
			x = 0;
			bool sign = false;
			while ((get() < '0' || c > '9') && c != '-' && c != '+' && c != '.');
			if (c == '-') {
				sign = true;
				get();
			} else if (c == '+') {
				get();
			} else if (c == '.') {
				unget();
			}
			if (c != '.') do {
				x = x * 10 + (c ^ '0');
			} while (get() >= '0' && c <= '9');
			if (c == '.') {
				T f = 0.1;
				while (get() >= '0' && c <= '9') {
					x += (c ^ '0') * f;
					f /= 10;
				}
			}
			if (sign) {
				x = -x;
			}
			unget();
			return *this;
		}
	};
	template<size_t buffer_size = 65536>
	struct fast_writer_t {
		// short, int, long, long long, __int128
		// unsigned short, int, long, long long, __int128
		size_t cursor;
		unsigned char buffer[buffer_size];
		inline fast_writer_t() : cursor(0) {}
		inline ~fast_writer_t() {
			if (cursor) {
				flush();
			}
		}
		inline void flush() {
			__builtin_fwrite(buffer, 1, cursor, stdout);
			cursor = 0;
		}
		inline void put(unsigned char c) {
			buffer[cursor++] = c;
			#ifndef fast_os_buffer_enough
			if (cursor == buffer_size) {
				flush();
			}
			#endif
		}
		template<typename T>
		typename enable_if<is_integral<T>::value
						&& is_unsigned<T>::value
						&& !is_same<unsigned char, T>::value,
						fast_writer_t&>::type
		inline operator<<(const T &x) {
			if (x >= T(10)) {
				*this << x / T(10);
			}
			put('0' ^ x % T(10));
			return *this;
		}
		template<typename T>
		typename enable_if<is_integral<T>::value
						&& is_signed<T>::value
						&& !is_same<char, T>::value,
						fast_writer_t&>::type
		inline operator<<(const T &x) {
			if (x >= T(0)) {
				return *this << (typename make_unsigned<T>::type)x;
			} else {
				put('-');
				return *this << (typename make_unsigned<T>::type)(-x);
			}
		}
		inline fast_writer_t &operator<<(char x) {
			put(x);
			return *this;
		}
		inline fast_writer_t &operator<<(unsigned char x) {
			put(x);
			return *this;
		}
		inline fast_writer_t &operator<<(const string &x) {
			for (string::const_iterator it = x.cbegin(); it != x.cend(); it++) {
				put(*it);
			}
			return *this;
		}
		inline fast_writer_t &operator<<(const char *x) {
			while (*x) {
				put(*(x++));
			}
			return *this;
		}
		inline fast_writer_t &operator<<(const unsigned char *x) {
			while (*x) {
				put(*(x++));
			}
			return *this;
		}
	};
	fast_reader_t<> ewin;
	fast_writer_t<> ewout;
}
#define __USING__SAFE_FOR_LOOP__ 1
#define __USING__PSEUDO_CODE_EXTEND__OF__FOR_LOOP__
namespace __pseudo_code_extend {
	namespace __for_loop {
		namespace safe { // safe for only to mod
			struct fft_translator {};
			struct ffdt_translator {};
			template<typename T>
			struct fft_range {
				struct iterator {
					T x;
					bool e;
					const fft_range *base;
					const T &operator*() const { return x; }
					bool operator!=(const iterator &b) const { return x != b.x || e != b.e; }
					iterator &operator++() {
						if (x == base->e) e = true;
						else ++x;
						return *this;
					}
				};
				T b, e;
				iterator begin() const { return {b, false, this}; }
				iterator end() const { return {e, true, this}; }
			};
			template<typename T2, typename T>
			fft_range<T2> operator,(fft_range<T2> ans, T &&e) {
				ans.e = e;
				return ans;
			}
			template<typename T>
			fft_range<std::decay_t<T> > operator,(T &&b, fft_translator) {
				fft_range<std::decay_t<T> > ans;
				ans.b = b;
				return ans;
			}
			template<typename T>
			struct ffdt_range {
				struct iterator {
					T x;
					bool e;
					const ffdt_range *base;
					const T &operator*() const { return x; }
					bool operator!=(const iterator &b) const { return x != b.x || e != b.e; }
					iterator &operator++() {
						if (x == base->e) e = true;
						else --x;
						return *this;
					}
				};
				T b, e;
				iterator begin() const { return {b, false, this}; }
				iterator end() const { return {e, true, this}; }
			};
			template<typename T2, typename T>
			ffdt_range<std::decay_t<T2> > operator,(ffdt_range<T2> ans, T &&e) {
				ans.e = e;
				return ans;
			}
			template<typename T>
			ffdt_range<std::decay_t<T> > operator,(T &&b, ffdt_translator) {
				ffdt_range<std::decay_t<T> > ans;
				ans.b = b;
				return ans;
			}
		}
		namespace fast {
			struct fft_translator {};
			struct ffu_translator {};
			struct ffdt_translator {};
			struct ffdu_translator {};
			template<typename T>
			struct fft_range {
				struct iterator {
					T x;
					const T &operator*() const { return x; }
					bool operator!=(const iterator &b) const { return x != b.x; }
					iterator &operator++() { ++x; return *this; }
				};
				T b, e;
				iterator begin() const { return {b}; }
				iterator end() const { return {e}; }
			};
			template<typename T>
			struct ffu_range_begin { T b; };
			template<typename T2, typename T>
			fft_range<T2> operator,(fft_range<T2> ans, T &&e) {
				++(ans.e = e);
				return ans;
			}
			template<typename T>
			fft_range<std::decay_t<T> > operator,(T &&b, fft_translator) {
				fft_range<std::decay_t<T> > ans;
				ans.b = b;
				return ans;
			}
			template<typename T2, typename T>
			fft_range<T2> operator,(ffu_range_begin<T2> ans_u, T &&e) {
				fft_range<T2> ans;
				ans.b = ans_u.b;
				ans.e = e;
				return ans;
			}
			template<typename T>
			ffu_range_begin<std::decay_t<T> > operator,(T &&b, ffu_translator) {
				return {b};
			}
			template<typename T>
			struct ffdt_range {
				struct iterator {
					T x;
					const T &operator*() const { return x; }
					bool operator!=(const iterator &b) const { return x != b.x; }
					iterator &operator++() { --x; return *this; }
				};
				T b, e;
				iterator begin() const { return {b}; }
				iterator end() const { return {e}; }
			};
			template<typename T>
			struct ffdu_range_begin { T b; };
			template<typename T2, typename T>
			ffdt_range<T2> operator,(ffdt_range<T2> ans, T &&e) {
				--(ans.e = e);
				return ans;
			}
			template<typename T>
			ffdt_range<std::decay_t<T> > operator,(T &&b, ffdt_translator) {
				ffdt_range<std::decay_t<T> > ans;
				ans.b = b;
				return ans;
			}
			template<typename T2, typename T>
			ffdt_range<T2> operator,(ffdu_range_begin<T2> ans_u, T e) {
				ffdt_range<T2> ans;
				ans.b = ans_u.b;
				ans.e = e;
				return ans;
			}
			template<typename T>
			ffdu_range_begin<std::decay_t<T> > operator,(T &&b, ffdu_translator) {
				return {b};
			}
		}
	}
}
#ifdef __USING__PSEUDO_CODE_EXTEND__OF__FOR_LOOP__
#if __USING__SAFE_FOR_LOOP__
#define to , __pseudo_code_extend::__for_loop::safe::fft_translator() ,
#define up_to to
#define down_to , __pseudo_code_extend::__for_loop::safe::ffdt_translator() ,
#else
#define to , __pseudo_code_extend::__for_loop::fast::fft_translator() ,
#define up_to to
#define down_to , __pseudo_code_extend::__for_loop::fast::ffdt_translator() ,
#endif
#define until , __pseudo_code_extend::__for_loop::fast::ffu_translator() ,
#define up_until until
#define down_until , __pseudo_code_extend::__for_loop::fast::ffdu_translator() ,
#define to_safe , __pseudo_code_extend::__for_loop::safe::fft_translator() ,
#define until_safe , __pseudo_code_extend::__for_loop::fast::ffu_translator() ,
#define up_to_safe to_safe
#define up_until_safe until_safe
#define down_to_safe , __pseudo_code_extend::__for_loop::safe::ffdt_translator() ,
#define down_until_safe , __pseudo_code_extend::__for_loop::fast::ffdu_translator() ,
#define to_fast , __pseudo_code_extend::__for_loop::fast::fft_translator() ,
#define until_fast , __pseudo_code_extend::__for_loop::fast::ffu_translator() ,
#define up_to_fast to_fast
#define up_until_fast until_fast
#define down_to_fast , __pseudo_code_extend::__for_loop::fast::ffdt_translator() ,
#define down_until_fast , __pseudo_code_extend::__for_loop::fast::ffdu_translator() ,
#endif
template<typename T_key,
		 typename T_value,
		 typename head_container = vector<size_t>,
		 typename nxt_container = vector<size_t>,
		 typename data_container = vector<T_value>,
		 typename index_type = size_t>
struct basic_fs {
	// front star, without initialization
	data_container data;
	nxt_container nxt;
	head_container head;
	index_type cnt;
	basic_fs() : cnt(0) {}
	struct data_t {
		T_key key;
		basic_fs* base;
		struct iterator {
			index_type pos;
			data_t* base;
			T_value &operator*() { return base->base->data[pos]; }
			iterator &operator++() { pos = base->base->nxt[pos]; return *this; }
			operator index_type&() { return pos; }
		};
		iterator end() { return {0, this}; }
		iterator begin() { return {base->head[key], this}; }
		void push_back(const T_value &value) {
			base->data[++base->cnt] = value;
			base->nxt[base->cnt] = base->head[key];
			base->head[key] = base->cnt;
		}
		bool empty() { return base->head[key] == 0; }
		size_t size() {
			size_t ans = 0;
			for (size_t i = base->head[key]; i; i = base->nxt[i]) {
				ans++;
			}
			return ans;
		}
		void clear() { base->head[key] = 0; }
		friend ostream &operator<<(ostream &os, const data_t &a) {
			os << "[";
			size_t i = a.base->head[a.key];
			while (i) {
				os << a.base->data[i];
				i = a.base->nxt[i];
				if (i) {
					os << ",";
				}
			}
			return os << "]";
		}
	};
	data_t operator[](const T_key &x) { return {x, this}; }
};
template<typename T,
		 size_t index_range,
		 size_t value_size = index_range>
using array_fs = basic_fs<size_t,
						  T,
						  int[index_range],
						  int[value_size],
						  T[value_size],
						  int>;
namespace graph_algorithm {
	// directivity "d"/"u", weightiness "w"/"u"
	template<typename T, typename is_t>
	void read_graph_d_u(T &&e, int m, is_t &is) {
		int u, v;
		while (m--) {
			is >> u >> v;
			e[u].push_back(v);
		}
	}
	template<typename T, typename is_t>
	void read_graph_d_w(T &&e, int m, is_t &is) {
		int u, v, w;
		while (m--) {
			is >> u >> v >> w;
			e[u].push_back({v, w});
		}
	}
	template<typename T, typename is_t>
	void read_graph_u_u(T &&e, int m, is_t &is) {
		int u, v;
		while (m--) {
			is >> u >> v;
			e[u].push_back(v);
			e[v].push_back(u);
		}
	}
	template<typename T, typename is_t>
	void read_graph_u_w(T &&e, int m, is_t &is) {
		int u, v, w;
		while (m--) {
			is >> u >> v >> w;
			e[u].push_back({v, w});
			e[v].push_back({u, w});
		}
	}
	template<typename T>
	void read_graph_d_u(T &&e, int m) {
		read_graph_d_u(e, m, cin);
	}
	template<typename T>
	void read_graph_d_w(T &&e, int m) {
		read_graph_d_w(e, m, cin);
	}
	template<typename T>
	void read_graph_u_u(T &&e, int m) {
		read_graph_u_u(e, m, cin);
	}
	template<typename T>
	void read_graph_u_w(T &&e, int m) {
		read_graph_u_w(e, m, cin);
	}
}
namespace my_random {
	std::chrono::high_resolution_clock::duration::rep time_nano() {
		return std::chrono::high_resolution_clock::now().time_since_epoch().count();
	}
	template<typename T = unsigned long long>
	struct xorshift {
		T seed;
		unsigned char a, b, c;
		xorshift(const T &_seed,
				 unsigned char _a = 5,
				 unsigned char _b = 11,
				 unsigned char _c = 54)
			: seed(_seed),
			  a(_a),
			  b(_b),
			  c(_c) {
			operator()();
			operator()();
			operator()();
			operator()();
		}
		xorshift(T &&_seed = time_nano(),
				 unsigned char _a = 5,
				 unsigned char _b = 11,
				 unsigned char _c = 54)
			: seed(_seed),
			  a(_a),
			  b(_b),
			  c(_c) {
			operator()();
			operator()();
			operator()();
			operator()();
		}
		const T &operator()() {
			return seed ^= (seed ^= (seed ^= seed << a) >> b) << c;
		}
	};
}
#define lowbit(x) ((x)&-(x))
template<typename T, typename BIT_index = size_t, typename container = vector<BIT_index> >
struct BIT {
	container t;
	BIT() {}
	BIT(const BIT_index &n) : t(n, 0) {}
	BIT(T *a, const size_t &n) : t(a, next(a, n)) {
		for (BIT_index i = 1; i < n; i++) {
			if (i + lowbit(i) < n) {
				t[i + lowbit(i)] += t[i];
			}
		}
	}
	template<typename ite>
	BIT(const ite &b, const ite &e) : t(b, e) {
		BIT_index n = t.size();
		for (BIT_index i = 1; i < n; i++) {
			if (i + lowbit(i) < n) {
				t[i + lowbit(i)] += t[i];
			}
		}
	}
	BIT(const BIT_index &n, const T &a) : t(n, a) {
		for (BIT_index i = 1; i < n; i++) {
			if (i + lowbit(i) < n) {
				t[i + lowbit(i)] += t[i];
			}
		}
	}
	void clear(const BIT_index &len = 0) {
		t = container(len, 0);
	}
	size_t size() {
		return t.size();
	}
	void update(BIT_index x, const T k) {
		if (x == 0) {
			t[0] += k;
		}
		#ifndef BIT_limit
			#define __BIT_hd_limit(x) (x < t.size())
		#else
			#define __BIT_hd_limit(x) (BIT_limit(x))
		#endif
		while (x != 0 && __BIT_hd_limit(x)) {
			t[x] += k;
			x += lowbit(x);
		}
		#undef __BIT_hd_limit
	}
	T query(BIT_index x) {
		T ans = t[0];
		while (x) {
			ans += t[x];
			x ^= lowbit(x);
		}
		return ans;
	}
	T query(const BIT_index l, const BIT_index r) {
		return query(r) - (l ? query(l - 1) : T(0));
	}
	T operator[](const BIT_index b) {
		return query(b, b);
	}
	void resize(const BIT_index n) {
		BIT_index m = t.size();
		if (n <= t.size()) {
			t.erase(t.begin() + n, t.end());
			return;
		}
		t.insert(t.end(), n - m, 0);
		for (BIT_index i = 0; i < n; i++) {
			if (i + lowbit(i) >= m && i + lowbit(i) < n) {
				t[i + lowbit(i)] += t[i];
			}
		}
	}
};
#undef lowbit
template<typename T>
typename decay<decltype(*declval<T>())>::type range_sum(T a, const T &b) {
	if (a == b) return *T();
	typename decay<decltype(*declval<T>())>::type ans = *(a++);
	while (a != b) {
		ans += *(a++);
	}
	return ans;
}
template<typename T>
typename decay<decltype(*declval<T>())>::type range_prod(T a, const T &b) {
	if (a == b) return *T();
	typename decay<decltype(*declval<T>())>::type ans = *(a++);
	while (a != b) {
		ans *= *(a++);
	}
	return ans;
}
template<typename T>
typename decay<decltype(*declval<T>())>::type range_bor(T a, const T &b) {
	if (a == b) return *T();
	typename decay<decltype(*declval<T>())>::type ans = *(a++);
	while (a != b) {
		ans |= *(a++);
	}
	return ans;
}
template<typename T>
typename decay<decltype(*declval<T>())>::type range_band(T a, const T &b) {
	if (a == b) return *T();
	typename decay<decltype(*declval<T>())>::type ans = *(a++);
	while (a != b) {
		ans &= *(a++);
	}
	return ans;
}
template<typename T>
typename decay<decltype(*declval<T>())>::type range_bxor(T a, const T &b) {
	if (a == b) return *T();
	typename decay<decltype(*declval<T>())>::type ans = *(a++);
	while (a != b) {
		ans ^= *(a++);
	}
	return ans;
}
template<typename T, typename T2>
void range_plus(T a, const T &b, const T2 &c) { while (a != b) { *a += c; a++; } }
template<typename T, typename T2>
void range_minus(T a, const T &b, const T2 &c) { while (a != b) { *a -= c; a++; } }
template<typename T, typename T2>
void range_multiplies(T a, const T &b, const T2 &c) { while (a != b) { *a *= c; a++; } }
template<typename T, typename T2>
void range_divides(T a, const T &b, const T2 &c) { while (a != b) { *a /= c; a++; } }
template<typename T, typename T2>
void range_negate(T a, const T &b) { while (a != b) { *a = -*a; a++; } }
template<typename T, typename T2>
void range_band(T a, const T &b, const T2 &c) { while (a != b) { *a &= c; a++; } }
template<typename T, typename T2>
void range_bor(T a, const T &b, const T2 &c) { while (a != b) { *a |= c; a++; } }
template<typename T, typename T2>
void range_bxor(T a, const T &b, const T2 &c) { while (a != b) { *a ^= c; a++; } }
template<typename T, typename T2>
void range_bnot(T a, const T &b) { while (a != b) { *a = ~*a; a++; } }
template<typename T1, typename T2>
typename decay<typename common_type<T1, T2>::type>::type std_max(const T1 &a, const T2 &b) { return a > b ? a : b; }
template<typename T1, typename T2>
typename decay<typename common_type<T1, T2>::type>::type std_min(const T1 &a, const T2 &b) { return a < b ? a : b; }
template<typename T>
void std_swap(T &x, T &y) { swap(x, y); }
template<typename T1, typename T2>
T1 &ckmin(T1 &a, const T2 &b) { if (b < a) { a = b; } return a; }
template<typename T1, typename T2>
T1 &ckmax(T1 &a, const T2 &b) { if (b > a) { a = b; } return a; }
template<typename T> // const reference to reference
T &crtr(const T& x) { return (T&)x; }
void sios() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
}
#define int long long
#if 1
using ll = long long;
using ull = unsigned long long;
using i8 = int8_t;
using u8 = uint8_t;
using i16 = int16_t;
using u16 = uint16_t;
using i32 = int32_t;
using u32 = uint32_t;
using i64 = int64_t;
using u64 = uint64_t;
using i128 = __int128_t;
using u128 = __uint128_t;
using pii = pair<int, int>;
using vi = vector<int>;
using vvi = vector<vi>;
using vpii = vector<pii>;
using sti = set<int>;
using mpii = map<int, int>;
using usti = unordered_set<int>;
using umpii = unordered_map<int, int>;
using msti = multiset<int>;
using umsti = unordered_multiset<int>;
using sos = ostream;
using sis = istream;
using soss = ostringstream;
using siss = istringstream;
#endif
#define min(x, y) ((x) < (y) ? (x) : (y))
#define max(x, y) ((x) > (y) ? (x) : (y))
#define mmin(x, y) ((x) < (y) ? (x) : (y))
#define mmax(x, y) ((x) > (y) ? (x) : (y))
#define Cpre(x) mint fac[(x) + 5], inv[(x) + 5]; struct Cpre##x##_t { Cpre##x##_t() { build_factorial(x, fac, inv); } } Cpre##x;
#define lowbit(x) ((x) & -(x))
#define abs(x) ((x) < 0 ? -(x) : (x))
// #define swap(a,b) a ^= b ^= a ^= b
#define INF 1e18
#define bin(a,b) bitset<a>(b)
#define getbit(a, b) (((a) >> (b)) & 1)
#define cde(...) cout << debug(__VA_ARGS__) << endl
#define dmi << '-' <<
#define dpl << '+' <<
#define dmu << '*' <<
#define ddi << '/' <<
#define dor << '|' <<
#define dan << '&' <<
#define dxo << '^' <<
#define dno << '!' <<
#define dco << ',' <<
#define ddo << '.' <<
#define mpow auto_quickpower<mint>
ostream &cans(cout);
// #define cout cerr
using namespace MATH;
using modulo_int::mint;
using namespace graph_algorithm;
using namespace my_random;
using fast_ios::ewin;
using fast_ios::ewout;
// #define cin ewin
// #define cout ewout
Cpre(10000005);
#define C(n, m) C(n, m, fac, inv)
int n, m, k;
signed main() {
	multiple_cases(T) {
		mint ans = 0, cnt = 0;
		cin >> m >> n >> k;
		n += m;
		if (min(m + 1, (n - k + 1) / 2) > 0) {
			int l = min(m + 1, (n - k + 1) / 2) - 1;
			for (int j = 1; j <= l; j++) {
				mint tmpc = C(2 * j - 2 + k, j) - C(2 * j - 2 + k, j - 2);
				// for (int i = 0; i <= k; i++) {
					// tmpc += (C(2 * j - 2, j - i) - C(2 * j - 2, j - i - 2)) * C(k, i);
				// }
				ans += tmpc * (k + j) * C(n - k - 2 * j, m - j);
				cnt += tmpc * C(n - k - 2 * j, m - j);
			}
		}
		ans += k * C(n - k, n - m - k);
		cnt += C(n - k, n - m - k);
		ans += (C(n, m) - cnt) * (n - m);
		cout << ans / C(n, m) << endl;
	}
	return 0;
}
```
:::

---

### 题解 10：AT_arc223_d

- 作者：Cute_Fish（UID 1121412）
- 发布时间：2026-11-02 11:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oxqd71gh

不妨记状态 $(a,b,d)$ 表示到当前轮，已有过 $a$ 张特殊卡，$b$ 张普通卡，使用了 $d$ 张特殊卡。显然有 $a+b=K+2d$。那么移项可得 $d=\frac{a+b-K}{2}$，所以能推出，当前还剩下 $\frac{a-b+K}{2}$ 张特殊卡。

此时可得，结束时的状态满足 $b=a+K$。不妨枚举最终状态的 $a$，问题转换为从 $(0,0)$ 到 $(n,m)$ 只能向上或者向右，不碰到直线 $y=x+K$ 有多少种方案。根据格路计数的结论有：

$$ans=\dbinom{n+m}{n}-\dbinom{n+m}{n+k}$$

于是就做到了时空线性求解。实现上要特殊处理一下，省略掉最后必须向上的那一步，因为终点 $(n,m)=(a,a+K)$ 也满足 $y=x+K$。最后还要加上能全取完的情况。

:::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int mod = 998244353;
const int N = 1e7 + 5;
int fac[N], inv[N];
inline int ksm(int a, int b, int mod)
{
    int res = 1;
    while (b)
    {
        if (b & 1)
            res = 1ll * res * a % mod;
        a = 1ll * a * a % mod;
        b >>= 1;
    }
    return res;
}
inline int C(int n, int m)
{
    if (n < 0 || m < 0 || n < m)
        return 0;
    return 1ll * fac[n] * inv[m] % mod * inv[n - m] % mod;
}
inline int calc(int n, int m, int k)
{
    return (1ll * C(n + m, n) - 1ll * C(n + m, n+ k) + mod) % mod;
}
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    fac[0] = 1;
    for (int i = 1; i < N; i++)
        fac[i] = 1ll * fac[i - 1] * i % mod;
    inv[N - 1] = ksm(fac[N - 1], mod - 2, mod);
    for (int i = N - 2; i >= 1; i--)
        inv[i] = 1ll * inv[i + 1] * (i + 1) % mod;
    inv[0] = inv[1] = 1;
    int T;
    cin >> T;
    while (T--)
    {
        int a, b, k;
        cin >> a >> b >> k;
        int res = 0;
        for (int i = 0; i <= a && i + k <= b; i++)
        {
            int tmp = calc(i, i + k-1, k);
            tmp = 1ll * tmp * (i + k) % mod;
            tmp = 1ll * tmp * C(a + b - 2 * i - k, a - i) % mod;
            (res += tmp) %= mod;
        }
        if (a + k > b)
        {
            int tmp = calc(a, b, k);
            tmp = 1ll * tmp * b % mod;
            (res += tmp) %= mod;
        }
        res = 1ll * res *ksm(C(a + b, a),mod-2,mod)% mod;
        cout << res << "\n";
    }
}
```
:::

---

### 题解 11：题解：AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-08-25 13:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uh4xgajq

为了看的顺眼对 $A,B,K$ 小写化处理。\
定义 $count(x)$ 游戏在**牌堆还没有抽完时结束**，并且结束的那一刻，一共已经抽到了 $x$ 张普通卡。\
通过定义我们得知：
- $k\le x$：因为前 $k$ 张牌中普通牌贡献为 $1$，特殊牌贡献一定不小于 $1$，因为带来的抽取次数是 $2$ 次。除非达不到上界，比如全部都是普通牌只有 $1$ 张的情况，不过这种情况是不会在牌堆还没有抽完时结束，所以是非法的。
- $x\le b$：显然
- $x\le a+k$：这代表特殊牌使用次数不超过上限
- $2x<a+b+k$：表示抽不完

接下来开始计算 $count(x)$：\
我们知道：**牌堆还没有抽完时结束**，代表着结束位置满足 $x=k+y$，$y$ 为抽到的特殊牌的个数，而且结束位置是第一个满足 $x=k+y$ 的位置。\
根据这个限制，转化为网格路径问题：\
抽到特殊牌记为 $u$ 坐标 $+1$，抽到普通牌记为 $v$ 坐标 $+1$，求 $(0,0)$ 撞上直线 $v=k+u$ 的第一个交点为 $(x-k,x)$ 的路径数，这里 $u$ 为行坐标，$v$ 为列坐标。\
路径只能在初始抽完 $k$ 张或某轮完整抽完两张后碰到直线，不会在一轮抽两张的中间碰到直线，可以用奇偶性证明。\
考虑一件事：合法的路径一定会经过 $(x-k,x-1)$ 这个位置，转为问题为从 $(0,0)$ 到达该点不经过 $v=k+u$ 的路径数。\
考虑容斥：合法 $+$ 非法方案数：$\binom{2x-k-1}{x-1}$。\
考虑非法方案数：\
将一个点 $(a,b)$ 沿着 $v=k+u$ 对称得到点为 $(b-k,a+k)$。\
将非法路径从起点到第一次碰到直线的整段路径整体对称，一定能得到一条从 $(-k,k)$ 到 $(x-k,x-1)$ 的路径，你会发现这是一一对应的。
![](https://cdn.luogu.com.cn/upload/image_hosting/u9i22oq0.png)\
所以方案数为 $\binom{2x-k-1}{x}$，所以总方案数为：
$$count(x)=(\binom{2x-k-1}{x-1}-\binom{2x-k-1}{x})\binom{a+b-2x+k}{b-x}$$
后面一坨是因为从交点到 $u+v=a+b$ 还有剩余的路径方案。\
然后枚举 $x\in[k,\min(b,a+k,\lfloor\frac{a+b+k-1}{2}\rfloor)]$ 统计答案即可，然后统计所有的 $count(x)$ 之和，记为 $cnt$。\
前面考虑过所有牌堆还没有抽完时结束的方案，剩下的牌堆必然贡献 $b$ 个普通牌，所以答案为 $b(\binom{a+b}{b}-cnt)$，两部分答案加起来即可。\
代码中对 $count(x)$ 进行了等价化简，其他部分实现略有不同。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e7+50,p=998244353;
int qpow(int x,int y){
	int res=1;
	while(y){
		if(y&1)res=1ll*res*x%p;
		x=1ll*x*x%p,y/=2;
	}
	return res;
}
int fac[N],ifac[N];
int C(int x,int y){
	if(x<0||y<0||x<y)return 0;
	return 1ll*fac[x]*ifac[y]%p*ifac[x-y]%p;
}
int inv[N];
int a,b,k;
int count(int x){
	return 1ll*k*inv[2*x-k]%p*C(2*x-k,x)%p*C(a+b-2*x+k,b-x)%p;
}
void solve(){
	scanf("%d%d%d",&a,&b,&k);
	int cnt=0,ans=0;
	for(int i=k;i<=min(b,a+k);i++){
		if(2*i-k==a+b)continue;
		int res=count(i);
		cnt=(cnt+res)%p;
		ans=(ans+1ll*res*i%p)%p;
	}
	int tot=C(a+b,b);
	ans=(ans+1ll*b*((tot-cnt+p)%p)%p)%p;
	ans=1ll*ans*qpow(tot,p-2)%p;
	printf("%d\n",ans);
}
int main(){
	fac[0]=1;
	for(int i=1;i<=2e7;i++){
		fac[i]=1ll*fac[i-1]*i%p;
	}
	ifac[N-50]=qpow(fac[N-50],p-2);
	for(int i=2e7-1;i>=0;i--){
		ifac[i]=1ll*(i+1)*ifac[i+1]%p;
	}
	for(int i=1;i<=2e7;i++){
		inv[i]=1ll*ifac[i]*fac[i-1]%p;
	}
	int t;
	scanf("%d",&t);
	while(t--){
		solve();
	}
}
```

---

### 题解 12：题解：AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 作者：WaterM（UID 943083）
- 发布时间：2026-07-04 10:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/772xtf4w

首先这个题你不能想到拆贡献。吗的为什么我一做这种题就想不到精妙的刻画然后对着一个算重的式子调了一百年。

首先有没有标号是一样的。

你注意到假如我枚举一个 $c$ 表示初始 $K$ 个中有几个抽奖牌。然后我接下来（不算前 $K$ 张）抽了 $x$ 张抽奖牌，$y$ 张普通牌之后不能再抽了，相当于 $2(x+c)\le x+y$，也即 $y\ge x+2c$。

就是从 $(0,0)$ 每次向右或向上走一步，第一次碰到 $y=x+2c$ 就停止。或者走到 $(A, B)$。

注意到这个不需要分奇偶讨论，因为 $(x, x+2c)$ 满足横纵坐标和为偶数。

然后又注意到我枚举 $c$ 是不必要的，我既然都格路计数了，那么就把 $K$ 画到格子里面。

从 $(0, 0)$ 开始，不准你碰 $y=x+K$。

这样我出中心为 $(0, 0)$，半径为 $K$ 的切比雪夫正方形的时候，设此时坐标为 $(c, K-c)$，我离上面那条线恰好为 $2c$。符合刚刚的讨论。

也就是我从 $(0, 0)$ 开始，走到 $y=x+K$ 或 $(A, B)$。一种末态的权值，要乘上纵坐标（代表结束时普通卡的张数）和剩下来几张牌的安排。枚举即可。

时间复杂度 $O(A+B)$。

---

### 题解 13：题解：AT_arc223_d [ARC223D] Xpectation of Cards in Hand with Laboratory

- 作者：HawkWang（UID 854262）
- 发布时间：2026-07-01 21:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8pspn05u

提供一种基于格路计数的做法。

先枚举长度，然后注意到普通卡的个数等于 $K$ 加摸过的抽卡个数。

而且对于每一段摸到的前缀，都满足都满足一个类似括号序的关系，只是不合法的临界点在 $K$ 上，因此可以抽象出一个模型。

在平面坐标中走整点，只能走向上或向右，不能经过直线 $y=x+b$，求从原点到某一点的方案数。

前面都是简单的，但在全抽时的方案数有点难算，直接单步容斥，总方案减去前面的就是全抽时的。

```cpp
if (k >= b){
    cout << b << '\n';
    return;
  }
  int ans = 0, all = fac[a + b], iall = qpow(all, mod - 2);
  for (int len = k; len <= min(b, a + k); len ++){
    int more = len - k;
    if (len == b){
      int cnt = all;
      ans += cnt * iall % mod * len % mod;
      ans %= mod;
      break;
    }
    int walk = (more ? (C(len - 1 + more, more) - C(len - 1 + more, more - 1) + mod) % mod : 1);//这就是格路计数，和卡特兰数很像
    int cnt = C(a, more) * C(b, len) % mod * fac[a + b - len - more] % mod * fac[len] % mod * fac[more] % mod * walk % mod;
    ans += cnt * iall % mod * len % mod;
    all = (all - cnt + mod) % mod;
    ans %= mod;
  }
```

---

