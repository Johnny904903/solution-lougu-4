# AT_agc036_c [AGC036C] GP 2

- 难度：省选/NOI−（difficulty=6）
- 标签：组合数学, 排列组合
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc036_c

## 题目描述

有一个长度为 $N$ 的数列 $x=(x_0,x_1,\cdots,x_{N-1})$。最开始，对于所有的 $i$（$0 \leq i \leq N-1$），都有 $x_i=0$。

すぬけさん将**恰好**进行 $M$ 次如下操作：

- 选择两个不同的下标 $i,j$（$0 \leq i,j \leq N-1,\ i \neq j$）。然后，将 $x_i$ 替换为 $x_i+2$，并将 $x_j$ 替换为 $x_j+1$。

请计算，最终数列 $x$ 可能出现的不同状态有多少种。由于答案可能非常大，请输出其对 $998244353$ 取模的结果。

## 输入格式

输入从标准输入读取，格式如下：

> $N$ $M$

## 输出格式

输出最终数列 $x$ 可能出现的不同状态的数量，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
2 2
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
3 2
```

### 样例输出 #2

```text
19
```

### 样例输入 #3

```text
10 10
```

### 样例输出 #3

```text
211428932
```

### 样例输入 #4

```text
100000 50000
```

### 样例输出 #4

```text
3463133
```

## 提示

## 限制条件

- $2 \leq N \leq 10^6$
- $1 \leq M \leq 5 \times 10^5$
- 输入的所有数均为整数。

## 样例解释 1

经过 $2$ 次操作后，$x$ 可能的状态有以下 $3$ 种：

- $x=(2,4)$
- $x=(3,3)$
- $x=(4,2)$

例如，如果想得到 $x=(3,3)$，可以按如下方式操作：

- 第 $1$ 次操作：选择 $i=0, j=1$，$x$ 从 $(0,0)$ 变为 $(2,1)$。
- 第 $2$ 次操作：选择 $i=1, j=0$，$x$ 从 $(2,1)$ 变为 $(3,3)$。

由 ChatGPT 4.1 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：The solution of「AT_agc036_c [AGC036C] GP 2」

- 作者：wendywan（UID 1357680）
- 发布时间：2025-12-26 19:42
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/txv3dlbb

## $\textup{[AGC036C] GP 2}$

> [$\textup{luogu}$](https://www.luogu.com.cn/problem/AT_agc036_c) | [$\textup{ATcoder}$](https://atcoder.jp/contests/agc036/tasks/agc036_c?lang=en)

数学题。

---

## $\textup{Solution}$

::::success[$\textup{Conclusion.}$]

$$
\large \sum_{ \substack{ i = 0 \\ i \equiv M \pmod{2} } }^{M} C_{N}^{i} \cdot C_{ \frac{3M - i}{2} + N - 1}^{N - 1} - N \cdot C_{M + N - 2}^{N - 1}
$$

:::warning[$\textup{Tips.}$]
数组开到 $2 \times 10^6$。

且如果 $M \ge N$，要注意循环终止条件与 $M$ 和 $N$ 奇偶性。
:::
::::

:::info[$\textup{Proof.}$]

注意到性质有三：

+ $\sum_{i \ :1 \to N} a_i = 3 M$

+ $\max_{i \ : 1 \to N} a_i \le 2M$

+ 总序列中奇数项的个数小于等于 $M$，且个数的奇偶性与 $M$ 相同。

由三，考虑枚举奇数项个数 $i$，即加一操作个数。

那么加二操作个数即为 $M + \frac{M - i}{2}$ 次。

考虑将 $N + \frac{3 \times M - i}{2}$ 个数分配到 $N$ 个位置上，代数式即：

$$
\large C_{N + \frac{3 \times M - i}{2} - 1}^{N - 1}
$$

然而还要考虑选那些位置作为奇数，乘上 $C_N^i$。

发现这样计算的所有加一加二操作如果堆到同一个数上就会不合法，即序列中 $\exists i$ 使得 $a_i \ge 2 \times M$。

考虑去掉重复计算的数，然而显然一个序列至多有一个不合法的数，不妨钦定为 $a_1$。

总和为 $3M$，对 $a_1$ 减去 $2M + 1$，转化为将 $M - 1$ 个相同的球放入 $N$ 个盒子中，即

$$
\large C_{M - 1 + N - 1}^{M - 1}
$$

考虑每个数都可能不合法，最后再乘上 $N$。

:::

---

:::success[$\textup{Code}$]

[$\textup{Submission Record}.$](https://atcoder.jp/contests/agc036/submissions/71979159)

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN = 3e6 + 5;
const int MOD = 998244353;
int N, M, ans = 0;

int fac[MAXN], inv[MAXN];

void pre(){
    fac[0] = fac[1] = inv[0] = inv[1] = 1;
    for( int i = 2; i < MAXN; i ++ ){
        fac[i] = fac[i - 1] * i % MOD;
        inv[i] = ( MOD - MOD / i ) * inv[MOD % i] % MOD;
    }
    for( int i = 1; i < MAXN; i ++ ) inv[i] = inv[i] * inv[i - 1] % MOD;
}

int C( int a, int b ){
    return fac[a] * inv[b] % MOD * inv[a - b] % MOD;
}

signed main(){
    cin >> N >> M;
    pre();
    
    int st = min( M, N );
    if( st % 2 != M % 2 ) st --;//特判超过 & 奇偶性不相同情况

    for( int i = st; i >= 0; i -= 2 ){
        ans += C( N, i ) % MOD * C( ( 3 * M - i ) / 2 + N - 1, N - 1 ) % MOD;
        ans %= MOD;
    }   
    ans = ( ans - N * C( M + N - 2, N - 1 ) % MOD + MOD ) % MOD;//减去非法情况
    cout << ans;
    return 0;
}
```
:::

---

:::info[$\textup{Last}$]
审核管理员辛苦了，如果您有什么看不懂、~~我太弱了所以~~讲错了的地方，请您在评论区指出或[找我](https://www.luogu.com.cn/chat?uid=1357680)，我会一定解答并且修改本题解。

如果您觉得本文写的还不错，那可以留个赞吗?

QWQ。

谢谢你看到这里~
:::

---

### 题解 2：题解 [AGC036C] GP 2

- 作者：Scintilla（UID 126582）
- 发布时间：2021-02-20 16:15
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/urzj71xp

翻译：

有一个序列 $a_{1 \cdots n}$，初始时均为 $0$。每一次操作中，可以选择 $i \ne j$，将 $a_i$ 加上 $1$，将 $a_j$ 加上 $2$。操作共进行 $m$ 次，求最终序列有多少种可能的情况。答案对 $998244353$ 取模。

输入一行两个数 $n, m$。

输出一行，表示答案对 $998244353$ 取模的值。

$n \leq 10^6, m \leq 5 \times 10^5$。

### $\rm Solution$

等价于让我们求满足以下条件的序列 $a$ 的个数：

 - $\sum a_i = 3m$
 - $\max\{a_i\} \leq 2m$
 - $\sum a_i \mod 2 \leq m$（奇数不超过 $m$ 个）

如果没有条件 $2$，那么我们可以枚举奇数个数。奇数个数为 $k$ 时如果 $3m - k$ 是偶数，设其为 $2p$，那么考虑将奇数全部减 $1$，剩下的 $n$ 个非负偶数的和就是 $2p$，又都是偶数显然等价于 $n$ 个非负整数的和为 $p$，所以合法的方案有 $\dbinom{n}{i} \times \dbinom{p + n - 1}{n - 1}$ 个；否则为 $0$。

现在考虑如何去掉多余的，即有一个 $a_i$ 超过 $2m$ 的。发现这种数如果有，那么只有一个，可以钦定其为 $a_1$。那么将 $a_1$ 减去 $2m + 1$，又变成了 $n$ 个非负整数和为 $m - 1$，这时条件三就不用考虑了，所以共有 $n \times \dbinom{m + n - 2}{n - 1}$ 种情况。

最后输出二者之差即可。

---

### 题解 3：题解：AT_agc036_c [AGC036C] GP 2

- 作者：jycjycjyc（UID 1332272）
- 发布时间：2026-10-13 15:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/x7s28mjy

组合趣题。

模拟赛时这题被放到了 T4，结果 T3 是个紫倒是切了，T4 暴力都拿不到于是认为不可做。

赛后看到这玩意发现原来只有第一步特别难。

---

我们思考最终序列满足什么性质：

1. $\sum_{i=1}^n x_i = 3m$
2. $\forall i \in [1,n],x_i \leq 2m$
3. $\sum_{i=1}^n (x \bmod 2) \leq m$

这三条性质都是显然的。

但同时，它们也是充分的，即只要一个序列满足这三个性质，那么它就可以通过 $m$ 次操作形成。

证明详见其他题解。

---

考虑枚举一个序列，判断其是否满足上述三条性质。

发现奇数是重要的，那么设奇数的个数为 $a$。

然后我们考虑插板法。

发现奇数不好处理，偶数也不好处理，因为它们都不是任意值。

但是我们发现只要我们先给奇数位置都分配一个 $1$，再钦定给一个位置一次就给两个，那么奇偶数都好处理了。

这是个非负序列，总和为 $\frac{3m-a}{2}$，那么方案总数就是

$$
\binom{\frac{3m-a}{2}+n-1}{n-1}
$$

枚举奇数的数量并选定位置，可以得到

$$
\sum_{a=0}^{\min(n,m)} [3m \equiv a \pmod 2]\binom{n}{a}\binom{\frac{3m-a}{2}+n-1}{n-1}
$$

但是我们发现有点倒闭，插板法是无法保证每个数都不大于 $2m$ 的。性质 $2$ 并没保证。

所以我们思考如何减掉这些值。

我们发现一个性质：最多只有 $1$ 个位置，能够满足 $x_i>2m$。因为 $(2m+1)+(2m+1)=4m+2>3m$。

所以我们直接枚举这个位置的值 $v$。

然后你会发现我们枚举 $v>2m$ 后，只需要考虑性质 $1$ 即可，因为性质 $3$ 是必然满足的（压根就没有那么多数来打破性质 $3$）。

然后直接插板。

我们已经钦定了一个位置是 $v$，那么还有 $(n-1)$ 个位置。所以对于一个位置的 $v$，其贡献为

$$
\sum_{v=2m+1}^{3m} \binom{3m-v+n-2}{n-2}
$$

然后 $v$ 一共有 $n$ 个位置可选，所以最终有

$$
n\sum_{v=2m+1}^{3m} \binom{3m-v+n-2}{n-2}
$$

个不满足性质 $2$ 的序列。

那么最终的答案就是

$$
\boxed{\sum_{a=0}^{\min(n,m)} [3m \equiv a \pmod 2]\binom{n}{a}\binom{\frac{3m-a}{2}+n-1}{n-1} - n\sum_{v=2m+1}^{3m} \binom{3m-v+n-2}{n-2}}
$$

:::success[AC code]
```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int N = 3e6+1,mod = 998244353;
int n,m,fact[N],inv[N];
inline int qpow(int base,int e){
    int res = 1;
    while(e){
        if(e&1){
            res = res*base%mod;
        }
        base = base*base%mod;
        e>>=1;
    }
    return res;
}
void init(){
    fact[0] = 1;
    for(int i = 1;i<N;++i){
        fact[i] = fact[i-1]*i%mod;
    }
    inv[N-1] = qpow(fact[N-1],mod-2);
    for(int i = N-2;i>=0;--i){
        inv[i] = inv[i+1]*(i+1)%mod;
    }
}
inline int C(const int &n,const int &m){
    if(n<m){
        return 0;
    }
    return fact[n]*inv[m]%mod*inv[n-m]%mod;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin >> n >> m;
    init();
    int ans = 0;
    for(int a = (m&1);a<=min(n,m);a+=2){
        ans = (ans+C(n,a)*C((3*m-a)/2+n-1,n-1)%mod)%mod;
    }
    int res = 0;
    for(int v = 2*m+1;v<=3*m;++v){
        res = (res+C(3*m-v+n-2,n-2))%mod;
    }
    cout << (ans-n*res%mod+mod)%mod;
    return 0;
}
```
:::

---

### 题解 4：题解：AT_agc036_c [AGC036C] GP 2

- 作者：pyz51（UID 1188369）
- 发布时间：2026-10-13 15:26
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/h524bsad

[题目传送门](https://www.luogu.com.cn/problem/AT_agc036_c)

[AtCoder](https://atcoder.jp/contests/agc036/tasks/agc036_c)

[AC 记录](https://atcoder.jp/contests/agc036/submissions/80009749)

经过对题目的观察，可以发现以下三个性质：
1. 每轮数列的和增加 $3$，所以数列的和为 $3M$。
2. 每个位置每轮最多增加 $2$，所以执行 $M$ 轮后 $x_i\le 2M$。
3. 每轮中，$+2$ 不改变奇偶性，$+1$ 改变奇偶性。所以每轮恰好有一个位置的奇偶性发生改变。总共 $M$ 轮，最终奇数的位置个数不可能超过 $M$，并且位置个数的奇偶性和 $M$ 一致。

那么满足以上条件的数列是不是能通过操作得到呢？
:::success[证明]

简单说明一下，令 $a_i,b_i$ 分别为 $x_i$ 被 $+2$ 和 $+1$ 的次数，即 $x_i=2\cdot a_i+b_i$，那么 $\sum a_i,\sum b_i=M$，并且 $a_i+b_i\le M$。

首先因为数列和为 $3M$，所以一定能构造出 $M$ 个加 $1$ 和 $M$ 个加 $2$。

现在构造一下操作方案，可以先考虑奇偶性，把每个 $x_i$ 为奇数的位置做一遍加 $1$ 操作。由于性质三保证了最终奇数的位置个数（设为 $t$）不超过 $M$，并且 $t$ 的奇偶性和 $M$ 一致，所以目前 $\sum b_i=t\le M$，且 $M-t \equiv 0 \pmod 2$。

那么接下来所有 $x_i$ 的剩余部分变成了偶数，并且 $+1$ 操作的剩余操作次数是偶数，所以可以把 $+1$ 操作的剩余操作次数除以 $2$ 并看作是 $+2$ 操作。现在已经经过一次加 $1$ 操作的数小于等于 $2M-2$，其它数小于等于 $2M$，而这些数的和又等于 $3M-t$，那么 $a_i+b_i\le M$ 也是满足的。

那么就能说明一定能满足上面三个性质的数列能被操作得到。
:::

发现要满足上界的条件很难处理，所以先不管。

现在要求满足和为 $3M$，长度为 $N$，并且值为奇数的数的个数小于等于 $M$ 并且和 $M$ 奇偶性一致。

尝试转换这个序列，去掉最后的限制。枚举值为奇数的数的个数（$i$），考虑把所有奇数减去 $1$，再把每个数除以 $2$，就能得到一个和为 $\dfrac{3M-i}{2}$，长度为 $n$ 的序列。可以用插板法得到数列个数：

$$
\binom{\frac{3M-i}{2}+N-1}{N-1}
$$

显然在确定好值为奇数的位置的时候，这两个数列一一对应。

那么枚举个数 $i$，选定位置，就能得到这样的数列个数：

$$
\sum\limits_{\begin{subarray}{c}0\le i\le \min(N,M) \\ i\equiv M\pmod 2\end{subarray}} \binom{N}{i}\binom{\frac{3M-i}{2}+N-1}{N-1}
$$

现在考虑 $x_i\le 2M$ 的限制，容易发现不满足条件的数最多只有一个。

把这个数减去 $2M+1$，就能得到一个和为 $M-1$，长度为 $N$ 的数列。通过枚举位置和用插板法可以得到不满足条件的数列个数：

$$
N\binom{M-1+N-1}{N-1}=N\binom{M+N-2}{N-1}
$$

那么可以得到最终的式子：

$$
\sum\limits_{\begin{subarray}{c}0<i\le \min(N,M) \\ i\equiv M\pmod 2\end{subarray}} \binom{N}{i}\binom{\frac{3M-i}{2}+N-1}{N-1}-N\binom{M+N-2}{N-1}
$$

# AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5;
const int M=2e5+5;
const int inf=2147483647;
const long long lof=9223372036854775807;
#define ll long long
#define bug cout<<"...here..."<<endl;
#define mem(a,b) memset(a,b,sizeof a)
#define CLOSE ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
#define F first
#define S second
#define lowbit(x) ((x)&-(x))
char tmp[10000000],*pp(0),*top(0);
#define gtc() (pp==top && (top=(pp=tmp)+fread(tmp,1,100000,stdin)),*pp++)
static inline int read(){
    int x;
    char c;
    bool f=0;
    while((c=gtc())<'0') if(c=='-') f=1;
    x=c^'0';
    while((c=gtc())>='0') x=x*10+(c^'0');
    return f?(-x):x;
}
int Stack[105];
inline void print(ll x){
    int cnt=0;
    if(!x) putchar('0');
    if(x<0) putchar('-'),x=-x;
    while(x){
        Stack[++cnt]=x%10;
        x/=10;
    }
    while(cnt--) putchar((char)Stack[cnt+1]+'0');
    return;
}
#define int ll
constexpr int mod=998244353;
int n,m,inv[N*10],fac[N*10];
int qpow(int a,int b){
    int res=1;
    while(b){
        if(b&1) res=res*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return res;
}
void init(){
    fac[0]=1;
    for(int i=1;i<=N*3;++i) fac[i]=fac[i-1]*i%mod;
    inv[N*3]=qpow(fac[N*3],mod-2);
    for(int i=N*3-1;~i;--i) inv[i]=inv[i+1]*(i+1)%mod;
}
int c(int n,int m){//计算组合数
    if(m<0||m>n) return 0;
    // cerr<<inv[m]<<' ';
    return fac[n]*inv[m]%mod*inv[n-m]%mod;
}
signed main(){
    CLOSE
    // freopen("big.in","r",stdin);
    // freopen("big.out","w",stdout);
    cin>>n>>m;
    init();//预处理阶乘和阶乘逆元
    int ans=mod-n*c(m+n-2,n-1)%mod;//减去不合法的
    for(int i=(m&1);i<=min(n,m);i+=2){//枚举值为奇数的数的个数
        ans=(ans+(c(n,i)*c(((3*m-i)>>1)+n-1,n-1))%mod)%mod;
        // cerr<<i<<' '<<ans<<'\n';
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 5：AT_agc036_c题解

- 作者：LwxAkioi（UID 700759）
- 发布时间：2023-09-09 16:58
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/v1kt19rj

[题目传送门](https://www.luogu.com.cn/problem/AT_agc036_c)
## 题意
$n$ 个初始为 $0$ 的数，可以进行 $m$ 次操作，每次操作选择两个不同的元素分别加上 $1$ 和 $2$，求有多少种不同的方案。
## 题解
首先我们可以发现几个性质：

$\sum a_i = 3\times m$

$\max{a_i}\le 2\times m$

并且由于只能加 $m$ 次 $1$，所以序列中奇数的个数最多为 $m$ 个。

可以考虑枚举奇数个数。设此时奇数个数为 $k$，当 $3 \times m - k$ 是奇数时，必然还会存在另一个奇数，所以此方案不合理；当为偶数时，还剩余 $3 \times m - k$ 个数没有加上去。

可以将剩余的需加上的数看成若干次 $+2$ 操作，令 $t = \frac{3 \times m - k}{2}$，表示 $+2$ 的次数，也就是求使得 $\sum{a_i} = t$ 成立的方案数。

对于求这类问题，我们可以将其看作有 $n + t$ 个 $1$，求要使其两两合并，合成 $n$ 个数的方案数，方案数便很好求了，为 $C_{n+t-1}^{n-1}$。

总方案数为 $C_n^kC_{n+t-1}^{n-1}$。

但是会有多余的方案数，即 $\max{a_i} > 2\times m$ 的不合理情况。显然，大于 $2\times m$ 的数只可能存在一个，只需要枚举此数的位置与其余数的分配情况。

方案数为 $n\times C_{n +m-2}^{n-1}$。
## CODE
```cpp
#include <iostream>
#define int long long

using namespace std;

const int N = 5e6 + 5;
const int MOD = 998244353;

int n, m, inv[N], fac[N];

int ksm(int x, int n) {
  if (n == 0) {
    return 1;
  } else if (n % 2) {
    return x * ksm(x, n - 1) % MOD;
  }
  int temp = ksm(x, n / 2);
  return temp * temp % MOD;
}

int C(int x, int y) {
  // cout << fac[y] << ' ' << inv[x] << ' ' << inv[y - x] << '\n';
  if (x > y) {
    return 0;
  }
  return fac[y] * inv[x] % MOD * inv[y - x] % MOD;
}

signed main() {
  cin >> n >> m;
  fac[0] = fac[1] = 1;
  for (int i = 2; i < N; ++ i) {
    fac[i] = fac[i - 1] * i % MOD;
  }
  inv[N - 1] = ksm(fac[N - 1], MOD - 2);
  for (int i = N - 2; i >= 0; -- i) {
    inv[i] = inv[i + 1] * (i + 1) % MOD;
  }
  int ans = 0;
  for (int i = 0; i <= m; ++ i) {
    if ((3 * m - i) % 2) {
      continue;
    }
    int p = (3 * m - i) / 2;
    // cout << C(i, n) << '\n';
    ans = (ans + (C(i, n) * C(n - 1, n + p - 1) % MOD)) % MOD;
  }
  // cout << ans << ' ';
  ans = ((ans - n * C(n - 1, m + n - 2) % MOD) % MOD + MOD) % MOD;
  cout << ans;
}
```

---

### 题解 6：题解：AT_agc036_c [AGC036C] GP 2

- 作者：TP2010（UID 1636468）
- 发布时间：2026-08-20 20:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5dp251sq

**前言：题解区大佬都是一眼瞪出充要条件，没有怎么证明，蒟蒻实在不放心，补充证明。**

---

直接寻找合法序列的性质。

容易得到有以下几个必要条件：

1. $\sum x_i=3M$。

2. $\max\{x_i\}\le 2M$。

3. $\sum [x_i\bmod 2]\le M$。

通过第一个条件还可以推出 $\sum [x_i\bmod 2]\equiv M\pmod 2$。

---

接着尝试证明其充分性：

考虑归纳证明，从操作次数 $m\to m+1$。

边界条件 $m=1$，根据性质 $1,3$，可以得出有 $1$ 个奇数和一个偶数，序列由一个 $1$ 和 $2$ 构成，满足条件。

若 $m$ 的情况满足条件，对于 $m+1$ 的情况：

若 $m+1$ 为奇数，则此时由奇数个奇数，我们选择一个奇数和最大值，分别减 $1,2$，就一定可以满足 $\max\{x_i\}\le 2m$，$\sum [x_i\bmod 2]\le m$。如果选不出最大值以外的奇数，则把最大值减 $1$，另一个值减 $2$，此时就算最大值有 $2m+1$，减完也满足 $m$ 情况的性质。

若 $m+1$ 为偶数，则此时如果有奇数，还按照上面来；如果没有奇数，选择最大值和一个其它的位置，同时减去 $2,1$，此时在 $m$ 的局面中，最大值的限制肯定满足了，而 $m$ 是奇数，此时序列中有一个奇数，肯定满足条件。

以上的证明中默认了最大值可以减二，而最大值为 $1$ 的情况奇数有 $3(m+1)\ge m+1$，不满足性质 $3$。同时，默认了除了最大值，另外一个位置可以减 $1$，而只有最大值不为 $0$ 时，最大值为 $3(m+1)\ge 2(m+1)$ 不满足性质 $2$。

于是，我们证明了以上三个条件为充要条件。

---

计数部分：

考虑枚举奇数的数量 $k$（$k\equiv M \pmod 2$），然后给这些位置都先给一个 $1$，然后剩下 $m=\frac{3M-k}{2}$ 个球分给 $n$ 给位置。

先不考虑性质 $2$，直接插板法为 $\binom{n}{k}\binom{m+n-1}{m}$。

然后，我们钦定某些位置 $>2M$，进行容斥，显然，这样的位置最多一个，直接从总的方案里减去即可。首先，这个位置有 $n$ 种，然后还剩 $M-1$，由于性质 $3$ 一定满足，直接插板法可得方案数为 $n\binom{M+n-2}{n-1}$。

故答案为：

$$\Big(\sum_{k\le M}[(k\&1)=(M\&1)]\binom{n}{k}\binom{\frac{3M-k}{2}+n-1}{n-1}\Big)-n\binom{M+n-2}{n-1}$$

时间复杂度 $O(M+n)$。

---

### 题解 7：题解：AT_agc036_c [AGC036C] GP 2

- 作者：couil（UID 1753157）
- 发布时间：2026-12-24 23:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cltl8m75

### 前言

看到其他大佬的题解都十分简短，本蒟蒻不是很能看懂，在手推了不知道多少时间后决定来这里写一篇~~比较亲民的~~题解，**所以本篇题解极其啰嗦，如果有一定组合功底或者题目思路的可以去看其他题解了。**

### 思路分析

明显是组合的题目，原题面在经过简单的转化以后可以变成这样：给定一个长度 $N$ 的数列 $x$，在 $M$ 次操作后满足以下三条条件：

- $\sum_{i = 1} ^ {N} x_i = 3M$，每次一个元素 $+1$ 一个元素 $+2$，所以总和 $+3$，$M$ 次操作就是 $3M$。

- $\max \{ x_1, x_2, \dots, x_N \} \le 2M$，这个很好理解，最大值就是 $M$ 次 $+2$ 全堆一个元素上。

- $\sum_{i = 1} ^ {N} (x_i \mod 2) \le M$，人话就是最后不超过 $M$ 个奇数，因为这里每次操作是一个元素 $+1$ 一个元素 $+2$，每次最多新产生一个奇数（一个数加上一个偶数奇偶性不变）。

我们观察一下这三条条件，发现条件 $1$ 最好满足，条件 $3$ 也可以枚举，但是条件 $2$ 就很烦人，所以我们直接暂时给他撇了，来计算数列 $x$ 仅满足条件 $1$ 和条件 $3$ 的情况数：

枚举奇数个数从 $0$ 到 $M$（这里有一个特例，如果 $N < M$ 则枚举到 $N$）。枚举到个数为 $i$ 时，此时共有 $\binom{N}{i}$ 种位置顺序。接下来就是看看怎么计算数列每个元素分配 $3M$ 的和的方案了，由于现在有奇有偶不好算，我们直接给所有奇数 $-1$ 强行变为偶数，此时所有元素的和为 $3M - i$，而且肯定是个偶数。我们再除以 $2$，和变为 $\frac{3M - i}{2}$，此时我们进行隔板法来分配和给这 $N$ 个数，下面简单解释一下隔板法的用法：

我们要将 $\frac{3M - i}{2}$ 分配给 $N$ 个数，所以要隔 $N - 1$ 个板，并且由于每个数可以是 $0$，也就是说多个板可以在同一个位置。我们把重合的位置也单独算作一个位置，也就是额外增加了 $N - 1$ 个位置，最后从这些位置中挑 $N - 1$ 个，也就有 $\binom{\frac{3M - i}{2} + N - 1}{N - 1}$ 种方案。

计算完了特定奇数个数的方案，我们把每种个数的方案加在一起，所以当数列 $x$ 仅满足条件 $1$ 和条件 $3$ 时，方案数如下：

$$
\sum_{\substack{i = 0 \\ i \equiv M \pmod 2}} ^ {\min(M, N)} \binom{N}{i} \binom{\frac{3M - i}{2} + N - 1}{N - 1}
$$

接下来把条件 $2$ 捡回来，要判断满足所有条件的数列，只需要在原来仅满足条件 $1$ 和条件 $3$ 的方案里减去非法方案就行。我们不妨设有一个数至少是 $2M + 1$，先给它 $2M + 1$，那么剩下的数可分配的和就是 $M - 1$，我们再用隔板法分配这些数，方案就有 $
\binom{N + M - 2}{N - 1}$ 种。由于 $N$ 个数都有可能是这个数，并且超限的数至多只有 $1$ 个（如果有两个和就至少是 $4M + 2$ 很明显不可能），所以数列 $x$ 仅满足条件 $1$ 和条件 $3$ 时，不满足条件 $2$ 的非法方案数如下：

$$
N \times \binom{N + M - 2}{N - 1}
$$

我们来证明一下这些非法方案一定是满足条件 $1$ 和条件 $3$ 的：

- 隔板法是在条件 $1$ 的基础上进行计算的，所以条件 $1$ 易证。

- 除了我们所设的较大数，其余数的和至多为 $M - 1$，这里面最多只有 $M - 1$ 个奇数（$M - 1$ 个 $1$ 和剩下的 $0$），再加上较大数本身可能贡献的一个奇数，奇数个数最多为 $M$，条件 $3$ 得证。

前面我们一直在说操作后的数列一定满足这三条条件，但计数要成立，还要反过来证明：只要一个数列 $x$ 满足这三条条件，就一定能够由 $M$ 次操作得到。

记奇数位置个数为 $s$。因为 $\sum x_i = 3M$，而一个数列的和的奇偶性只由奇数个数决定，所以 $s \equiv 3M \equiv M \pmod 2$。又由条件 3 有 $s \le M$，所以 $M - s$ 是偶数。这个“偶数”很关键，后面要把剩下的 $+1$ 两两分。

我们想给每个位置安排 $a_i$ 次 $+1$ 和 $b_i$ 次 $+2$，使得 $x_i = a_i + 2 \times b_i$。显然 $a_i$ 要和 $x_i$ 同奇偶，而且 $a_i \le x_i$。另外还要保证每个位置总共参与的操作次数不超过 $M$，也就是说 $a_i + b_i = \frac{x_i + a_i}{2} \le M$，等价于 $a_i \le 2M - x_i$，所以位置 $i$ 最多能拿 $C_i = \min(x_i, 2M - x_i)$ 次 $+1$。

接下来分步操作：

- 第一步，先给每个奇数位置分一次 $+1$，也就是奇数位置先拿 $1$ 次，偶数位置先拿 $0$ 次。这一步一共用掉 $s$ 次 $+1$，并且每个奇数位置都拿得起，因为 $x_i \ge 1$，而且奇数不可能等于 $2M$，所以 $C_i \ge 1$。

- 第二步，把剩下的 $M - s$ 次 $+1$ 成对分配，因为 $M - s$ 是偶数，我们每次给同一个位置加两次 $+1$，这样不会改变这个位置的奇偶性。那容量够不够呢？我们算一下总容量：

  - 令 $S = \sum_{x_i > M}(x_i - M)$，因为所有 $x_i \le 2M$ 且 $\sum x_i = 3M$，可以推出 $S\le M$：如果只有一个位置超过 $M$，它最多是 $2M$，所以超出部分不超过 $M$；如果有至少两个位置超过 $M$，那么这些超出部分加起来最多是 $M$；没有位置超过 $M$ 时 $S = 0$，所以 $S \le M$。
 
  - 于是便有：
    $$
    \sum_{i = 1} ^ N C_i = \sum_{x_i \le M}x_i + \sum_{x_i > M}(2M - x_i) = 3M - 2S \ge M
    $$
    每个奇数位置第一步已经拿走了 $1$，扣掉这 $s$ 次以后，剩余总容量至少是 $M - s$。而且 $C_i$ 和 $x_i$ 奇偶性相同，所以奇数位置扣掉 $1$、偶数位置扣掉 $0$ 以后，每个位置的剩余容量都是偶数。因此剩余容量可以按“两格一对”来分，总对数至少是 $\frac{M - s}{2}$，一定能把剩下的 $M - s$ 次 $+1$ 两两分完。
 
  - 这么做完以后我们就得到了一组 $a_i$，并且满足以下条件：
 
    - $\sum_i a_i = M$。
   
    - $a_i \equiv x_i \pmod 2$。
   
    - $a_i \le x_i, 2M - x_i$。

    接着令 $b_i = \frac{x_i - a_i}{2}$，由 $a_i \le x_i$ 知 $b_i \ge 0$，并且 $\sum_i b_i = \frac{\sum x_i - \sum a_i}{2} = M$。由此得出 $a_i + b_i = \frac{x_i + a_i}{2} \le M$，所以每个位置总共参与的操作次数确实不超过 $M$。
 
- 第三步，把 $+1$ 和 $+2$ 配成不同位置的 $M$ 对。现在位置 $i$ 需要出现 $a_i$ 次 $+1$、$b_i$ 次 $+2$，并且 $a_i + b_i \le M$。把每个 $+1$ 看成一个左点，每个 $+2$ 看成一个右点；如果左右点不在同一个位置，就允许配成一对。左右各有 $M$ 个点，就说明一定能完美匹配。任取一堆左点：

  - 如果这堆左点只来自同一个位置 $i$，那么它们最多有 $a_i$ 个，而能和它们配对的右点有 $M - b_i$ 个。因为 $a_i + b_i \le M$，所以 $M - b_i \ge a_i$，足够。
  
  - 如果这堆左点来自至少两个不同位置，那么任意一个右点都至少能和其中一个左点配对，所以邻接的右点有全部 $M$ 个，数量也够。
 
  因为同位置的左右点不允许配对，所以每次操作的两个位置不同。这样一共得到 $M$ 对，也就是 $M$ 次操作，并且位置 $i$ 最终得到 $a_i + 2b_i = x_i$。

算完这一大堆以后，我们证明出满足三条条件的数列 $x$ 一定可以操作出来。三条条件不仅是必要的，而且是充分的。

算完这些所有东西以后，我们拿仅满足条件 $1$ 和条件 $3$ 的方案数减去不满足条件 $2$ 的方案，最后的方案数为：

$$
\sum_{\substack{i = 0 \\ i \equiv M \pmod 2}} ^ {\min(M, N)} \binom{N}{i} \binom{\frac{3M - i}{2} + N - 1}{N - 1} - N \times \binom{N + M - 2}{N - 1}
$$

这道题就可以愉快地写代码了。

### 代码实现

带模数的组合数需要求逆元来计算，因为 $998244353$ 是质数我就直接用费马小定理了，注意这里数组要开到 $2 \times 10 ^ 6$ 所以每次快速幂会超时，可以只求一次快速幂然后从后往前递推，剩下的跟上面相同，上代码。

### [AC](https://atcoder.jp/contests/agc036/submissions/81648739)  代码

```cpp
#include <iostream>
#define ll long long
using namespace std;
const int MAXN = 2e6 + 5;
const ll MOD = 998244353;
ll n, m, k, inv[MAXN], fac[MAXN]; // 我这里为了保险全开的 long long
ll Quick_Pow(ll x, ll base)
{
    ll res = 1;
    while(base)
    {
        if(base & 1)
        {
            res = res * x % MOD;
        }
        x = x * x % MOD;
        base >>= 1;
    }
    return res;
}
inline void init()
{
    fac[0] = fac[1] = 1;
    for(ll i = 2; i < MAXN; i++)
    {
        fac[i] = fac[i - 1] * i % MOD;
    }
    inv[MAXN - 1] = Quick_Pow(fac[MAXN - 1], MOD - 2); // 费马小定理求逆元
    for(ll i = MAXN - 2; i >= 0; i--)
    {
        inv[i] = inv[i + 1] * (i + 1) % MOD;
    }
    return ;
}
ll C(ll x, ll y) // 组合数函数
{
    if(x - y < 0 || y < 0)
    {
        return 0;
    }
    return (fac[x] * inv[y] % MOD * inv[x - y] % MOD);
}
int main()
{
    scanf("%lld%lld", &n, &m);
    k = min(n, m); // 防止 m > n
    init();
    ll ans = 0;
    for(ll i = 0; i <= k; i++) // 枚举计算仅满足条件 1 和条件 3 的方案
    {
        if((3 * m - i) & 1)
        {
            continue;
        }
        ans = (ans + C(n, i) % MOD * C(((3 * m - i) >> 1) + n - 1, n - 1) % MOD) % MOD;
    }
    ll ls = n * C(n + m - 2, n - 1) % MOD;
    ans = (ans + MOD - ls) % MOD; // 防止减成负数
    printf("%lld", ans);
    return 0;
}
```

*The End.*

---

### 题解 8：题解：AT_agc036_c [AGC036C] GP 2

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-10-13 15:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fdidinbo

## 题目大意
初始有 $N$ 个数，均为 $0$。  
进行恰好 $M$ 次操作，每次选择两个不同位置：
- 一个位置加 $2$；
- 另一个位置加 $1$。

求所有可能得到的最终序列 $(x_1,x_2,\dots,x_N)$ 的数量，答案对 $998244353$ 取模。  
$n \le 10^6 , m \le 5 \times 10^5$。
## Solution
我们考虑直接去刻画哪些最终序列 $x$ 是合法的，然后计数。  
根据操作的过程，显然的有序列总和为 $3m$，最大值不能超过 $2m$，奇数的个数不能超过 $m$ 个。然后我们去构造一下，发现满足这三个条件一定有解。  
于是题目变成了求满足上面三个条件的方案数。  
我们考虑枚举奇数的个数 $d$，此时去掉这 $d$ 个后，剩下的都是偶数，那么除以 $2$，插板法即可，方案数为
$$
\sum_{d}{\begin{pmatrix} n \\ d \end{pmatrix} \begin{pmatrix} \frac{3m - d}{2} + n - 1 \\ n - 1 \end{pmatrix}}
$$
但这样我们没考虑最大值小于等于 $2m$ 的限制，考虑容斥掉。最大值大于 $2n$，那么只能有一个大于 $2m$，而且此时剩下只有 $m$ 个，奇数的个数天然小于等于 $m$ 个，于是直接插板法即可，方案数为
$$
n \begin{pmatrix} m + n - 2 \\ n - 1 \end{pmatrix}
$$
最终答案为
$$
\sum_{d}{\begin{pmatrix} n \\ d \end{pmatrix} \begin{pmatrix} \frac{3m - d}{2} + n - 1 \\ n - 1 \end{pmatrix}} - n \begin{pmatrix} m + n - 2 \\ n - 1 \end{pmatrix}
$$
时间复杂度 $O(n)$。
## AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define uni unsigned int
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
const ll mod=998244353;
ll read()
{
    ll k=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
    while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
    return k*f;
}
void write(string s){for(char c:s)putchar(c);}
int St[100],Top;
void write(int x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
void write(ll x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
ll fpow(ll x,ll y=mod-2)
{
    ll res=1;
    while(y)
    {
        if(y&1)res=res*x%mod;
        x=x*x%mod;
        y>>=1;
    }
    return res;
}
ll fac[3000010],ifac[3000010];
void init()
{
    fac[0]=ifac[0]=1;
    for(int i=1;i<=3000000;++i)fac[i]=fac[i-1]*i%mod;
    ifac[3000000]=fpow(fac[3000000],mod-2);
    for(int i=2999999;i>=1;--i)ifac[i]=ifac[i+1]*(i+1)%mod;
}
ll C(ll x,ll y){return x>=y&&y>=0?fac[x]*ifac[y]%mod*ifac[x-y]%mod:0;}
int n,k;
int main()
{
    //freopen("big.in","r",stdin);
    //freopen("big.out","w",stdout);
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    init();
    n=read(),k=read();
    ll ans=0;
    for(int i=0;i<=min(n,k);++i)
    {
        if((3*k-i)%2==1)continue;
        (ans+=C(n,i)*C((3*k-i)/2+n-1,n-1)%mod)%=mod;
    }
    (ans-=n*C(k+n-2,n-1)%mod)%=mod;
    write((ans%mod+mod)%mod);
    return 0;
}
```

---

### 题解 9：AT_agc036_c [AGC036C] GP 2 题解

- 作者：Mr_RedStone（UID 766436）
- 发布时间：2026-02-25 14:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vjdew143

## 思路

操作后的序列应满足如下条件，且这些条件是充要的：

1. 对于 $\forall i\in[1,N-1],0\le x_i \le 2M$。
2. $\sum_{i=0}^{N-1}x_i=3M$
3. 值为奇数的 $x_i$ 个数不超过 $M$。

### 解法一：总方案减不合法方案

先不考虑条件 $1$，由于奇数个数不超过 $M$，则可以枚举奇数个数 $d$。显然，剩余 $n-d$ 个数都为偶数，则此时 $3M-d$ 应当为偶数（每个奇数减去 $1$）。设其为 $2p$，则问题转化为把 $2p$ 分成 $n$ 个非负偶数（且考虑顺序）的方案数。

$n$ 个非负偶数和为 $2p$ 等价于 $n$ 个非负整数和为 $p$，因此不考虑条件 $1$ 的总方案数如下：

$$
\sum_{d=0}^{\min(N,M)}
\begin{cases}
\begin{aligned}
&\binom{N}{d}\binom{p+N-1}{N-1} &,3M-d \equiv 0\pmod 2\\
&0 &,3M-d \equiv 1\pmod 2
\end{aligned}
\end{cases}
$$

再考虑删掉存在 $x_i>2M$ 的情况。不难想到若存在，则有且仅有一个 $x_i>2M$。当其出现时，剩下 $n-1$ 个数的总和 $<M$，此时序列中最多出现 $M$ 个奇数，即条件 $3$ 必定满足。把该 $x_i$ 减掉 $2M-1$ 后，问题又变为将 $M-1$ 分成 $n$ 个非负整数的方案数，这一部分总数如下：

$$
N\cdot\binom{M+N-2}{N-1}
$$

最终答案为两部分相减。

### 解法二：容斥+插板

考虑设 $x_i=2a_i+b_i,b_i\in\{0,1\}$，其中 $a_i,b_i$ 都为整数（用 $b_i$ 决定**奇偶性**）。若枚举奇数个数 $d$ 则应当满足 $\sum a_i=\frac{3M-d}{2},\sum b_i=d$，这样满足了数列总和为 $3M$ 的限制。

接下来满足条件 $1$，即任意 $x_i$ 不超过 $2M$。应有 $a_i\le M-\frac{b_i}{2}$。则有如下两种情况：

1. $x_i$ 为偶数，则 $a_i\le M$。
2. $x_i$ 为奇数，则 $a_i\le M-\frac{1}{2}$。由于 $a_i$ 为整数，则等价于 $a_i\le M-1$。

考虑把它容斥掉。已经枚举了 $d$ 为奇数个数，则有 $N-d$ 个偶数。枚举奇数中超过限制的 $a_i$ 个数，记作 $p$，枚举偶数中超过限制的 $a_i$ 个数，记作 $q$。这 $p$ 个 $a_i$ 都 $\ge M$，$q$ 个 $a_i$ 都 $\ge M+1$。将其从总和中减去，问题转化为把 $\frac{3M-d}{2}-pM-q(M+1)$ 分成 $N$ 个非负整数的方案数（考虑顺序）。

如此，可以得到答案：

$$
\sum_{d=0}^{\min(N,M)}\binom{N}{d}\sum_{p=0}^d\sum_{q=0}^{N-d}(-1)^{p+q}\binom{d}{p}\binom{N-d}{q}\binom{\frac{3M-d}{2}-pM-q(M+1)+N-1}{N-1}
$$

由于要满足 $pM+q(M+1)\le \frac{3M-d}{2}$，因此 $p,q$ 仅可能为 $0,1$，时间复杂度可以接受。

## 代码

:::info[解法一]

### [AC 记录](https://atcoder.jp/contests/agc036/submissions/73603030)

```cpp
#include<bits/stdc++.h>
using namespace std;
const int mod=998244353;
const int NR=3e6+5;
int n,m;
int f[NR],inv[NR],finv[NR];
int C(int n,int m){
	if(n<m) return 0;
	return 1ll*f[n]*finv[m]%mod*finv[n-m]%mod;
}
int main(){
	scanf("%d %d",&n,&m);
	f[0]=1,inv[1]=1,finv[0]=1;
	for(int i=1;i<=n+3*m;i++){
		f[i]=1ll*f[i-1]*i%mod;
		if(i>1) inv[i]=1ll*(mod-mod/i)*inv[mod%i]%mod;
		finv[i]=1ll*finv[i-1]*inv[i]%mod;
	}
	int ans=0;
	for(int d=0;d<=min(n,m);d++){
		if((3*m-d)&1) continue;
		int p=(3*m-d)>>1;
		ans+=1ll*C(n,d)*C(p+n-1,n-1)%mod;
		ans%=mod;
	}
	printf("%d",(ans+mod-1ll*n*C(m+n-2,n-1)%mod)%mod);
	return 0;
}
```
:::

:::info[解法二]
### [AC 记录](https://atcoder.jp/contests/agc036/submissions/73605183)

```cpp
#include<bits/stdc++.h>
using namespace std;
const int mod=998244353;
const int NR=3e6+5;
int n,m;
int f[NR],inv[NR],finv[NR];
int C(int n,int m){
	if(n<m) return 0;
	return 1ll*f[n]*finv[m]%mod*finv[n-m]%mod;
}
int main(){
	scanf("%d %d",&n,&m);
	f[0]=1,inv[1]=1,finv[0]=1;
	for(int i=1;i<=n+3*m;i++){
		f[i]=1ll*f[i-1]*i%mod;
		if(i>1) inv[i]=1ll*(mod-mod/i)*inv[mod%i]%mod;
		finv[i]=1ll*finv[i-1]*inv[i]%mod;
	}
	int ans=0;
	for(int d=0;d<=min(n,m);d++){
		if((3*m-d)&1) continue;
		int sum=0;
		int S=(3*m-d)>>1;
		for(int p=0;p<=d;p++){
			if(p*m>S) break;
			for(int q=0;q<=n-d;q++){
				if(q*(m+1)>S-p*m) break;
				sum+=(mod+1ll*C(d,p)*C(n-d,q)%mod*C(S-p*m-q*(m+1)+n-1,n-1)%mod*((p+q)&1?-1:1))%mod;
				sum%=mod;
			}
		}
		ans+=1ll*C(n,d)*sum%mod;
		ans%=mod;
	}
	printf("%d",ans);
	return 0;
}
```
:::

---

### 题解 10：AT_agc036_c

- 作者：TanX_1e72（UID 482007）
- 发布时间：2023-09-09 16:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xwnivty1

考虑构造出来的序列 $a$ 的特征，因为每次会给 $a_i$ 加 $1$，$a_j$ 加 $2$，所以每次操作后 $\sum a_i$ 会加上 $3$。  

所以有 $\sum a_i =3m$。  

又因为每次操作只给一个数加 $1$，所以每次操作要么给序列加入一个奇数，要么使原来的一个奇数变成偶数。  

所以序列中的奇数个数设为 $k$，$k$ 的奇偶性与 $m$ 相同，即 $k=\sum a_i\bmod 2$，$k\equiv m\pmod 2$。  

考虑枚举奇数个数 $k$，假设这 $k$ 个数一开始就各加上了 $1$，然后把剩下的两次加 $1$ 当成一次加 $2$ 来看。  

于是便只剩下 $\frac{3m-k}{2}$ 次加 $2$ 操作，便变成了把 $\frac{3m-k}{2}$ 分成 $n$ 个非负整数。  

求把 $p$ 个数分为 $n$ 个非负整数的方案，就等于把 $p+n$ 个数分为 $n$ 个正整数。  
考虑有一个全为 $1$ 的，长度为 $p+n$ 的数列，把其分割成 $n$ 段，即可得到需要的 $n$ 个正整数。  
因为要分成 $n$ 段，所以割 $n-1$ 次，方案就是 $C_{p+n-1}^{n-1}$ 种。  

所以答案为 $\sum_{k\equiv m\pmod2}^{m} C_{n}^{i}\cdot C_{\frac{3m-k}{2}+n-1}^{n-1}$。  

但是这样还是不对，因为题目中说 $i\ne j$，所以这个数列里的数不能出现大于 $2m$ 的数。  

但是大于 $2m$ 的数最多也只有一个，把它减掉 $2m+1$ 即可转换为把 $m-1$ 分为 $n$ 个非负整数。  

方案数为 $C_{n+m-2}^{m}\cdot n$，减掉它就可以了。  

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353;
const int N=2e6+9;
int fac[N],inv[N];
int qpow(int a,int k)
{
    int now=1;
    while(k)
    {
        if(k&1) now=(now*a)%mod;
        a=(a*a)%mod;
        k>>=1;
    }
    return now;
}
int C(int a,int b)
{
    if(b>a)
    return 0;
    return (fac[a]*inv[b]%mod)*inv[a-b]%mod;
}
int n,m,ans;
signed main()
{
    fac[0]=1;
    for(int i=1;i<N;i++)
    {
        fac[i]=(fac[i-1]*i)%mod;
    }
    inv[N-1]=qpow(fac[N-1],mod-2);
    for(int i=N-1;i>=1;i--)
    inv[i-1]=(inv[i]*i)%mod;
    cin>>n>>m;
    for(int i=m%2;i<=m;i+=2)
    {
        ans=(ans+C(n,i)*C((3*m-i)/2+n-1,n-1)%mod)%mod;
    }
    ans=((ans-n*C(n+m-2,n-1)%mod)%mod+mod)%mod;
    cout<<ans;
    return 0;
}
```

---

### 题解 11：题解：AT_agc036_c [AGC036C] GP 2

- 作者：_2eyks（UID 1658782）
- 发布时间：2025-12-30 21:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n944ozre

考虑转化题目的条件，等价于序列 $a$ 需要满足如下条件：

- $\sum a_i=3m$。
- $\sum[2\nmid a_i]\leq m$。
- $\max a_i\leq2m$。

如果只有第一个条件，等价于方程 $x_1+x_2+\dots+x_n=3m$ 的**非负整数**解个数。显然这个数是

$$n+3m\choose3m$$

如果只有第一个和第二个条件，考虑枚举 $\sum[2\nmid a_i]$ 的值，将这些数减去 $1$ 之后，就变成了第一个条件的问题（这个时候求的是未知数全为**偶数**，且全为**非负整数**的解的个数，所以 $2\mid\frac{3m-i}{2}$）。那么这个数就是

$$\sum_{i=0}^m[2\mid\frac{3m-i}{2}]{n\choose i}{n+\frac{3m-i}{2}-1\choose n-1}$$

如果再加上第三个条件怎么做？考虑容斥掉，假设 $\max a_i>2m$，那么这个最大值肯定只有一个，不放假设它是 $a_1$（最后乘以 $n$ 的系数即可）。让 $a_1\leftarrow a_1-2m$，那么剩下的问题就是总和为 $m$ 的**非负整数**解个数。最终答案就是

$$n{n+m-2\choose n-1}-\sum_{i=0}^m[2\mid\frac{3m-i}{2}]{n\choose i}{n+\frac{3m-i}{2}-1\choose n-1}$$

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define fr first
#define sc second
#define pii pair<int,int>
#define fo(i,l,r) for(int i=l;i<=r;i++)
#define ro(i,r,l) for(int i=r;i>=l;i--)
const int N=5e6+5,M=998244353;
int n,m,fac[N],ifac[N],rs;
int qpow(int x,int y){
    int s=x,rs=1;
    while (y){
        if (y&1)
            rs=rs*s%M;
        s=s*s%M,y>>=1;
    }
    return rs;
}
int C(int x,int y){
    if (x<0||y<0||x<y)
        return 0;
    return fac[x]*ifac[y]%M*ifac[x-y]%M;
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>m;
    fac[0]=1;
    fo(i,1,N-5)
        fac[i]=fac[i-1]*i%M;
    ifac[N-5]=qpow(fac[N-5],M-2);
    ro(i,N-6,0)
        ifac[i]=ifac[i+1]*(i+1)%M;
    fo(i,0,m)
        if ((3*m-i)&1^1){
            int p=(3*m-i)/2;
            (rs+=C(n,i)*C(n+p-1,n-1)%M)%=M;
        }
    (rs+=(M-n*C(n+m-2,n-1)%M)%M)%=M;
    cout<<rs<<'\n';
    return 0;
}
```

---

### 题解 12：题解：AT_agc036_c [AGC036C] GP 2

- 作者：Shellchen（UID 935896）
- 发布时间：2025-12-22 18:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c8ug85tl

这题的 $a$ 数列显然满足以下几个性质。

- $\displaystyle\sum^n_{i=1}a_i=3m$
- $\displaystyle\max^n_{i=1}a_i \le 2m$
- $\displaystyle\sum^n_{i=1}a_i \bmod 2 \le m$

说人话就是：

- 整个序列的和 $=3m$。
- 整个序列的最大值 $\le 2m$。
- 奇数不超过 $m$ 个。

似乎没有别的了。

于是考虑容斥，先算出满足第一个性质的序列总数，再减去不满足第二、三条的。

对于满足第一个性质的序列总数，显然插板法即可，不懂的话建议 bdfs（因为篇幅有限）。答案为 $\dbinom{3m+n-1}{n-1}$。

对于不满足第二条的，枚举最大值即可。显然最大值只会出现一次。设最大值为 $k$，则剩下的 $n-1$ 个数有 $\dbinom{3m-k+n-2}{n-2}$ 种情况。再乘上最大值的位置有 $n$ 种，总答案为 $\dbinom{3m-k+n-2}{n-2} \times n$。对所有 $k \in [2m+1,3m]$ 计算答案求和即可。

对于不满足第三条的，显然奇数个数在 $[m+2,n]$ 中，且奇偶性必然与 $m$ 相同。设有 $k$ 个奇数，则有 $\dbinom{n}{k}$ 种奇数的位置。设将所有奇数减去 $1$，则剩余 $n$ 个偶数，总和为 $3m-k$。再将所有数除以 $2$，于是方案数为 $\dbinom{\frac{3m-k}{2}+n-1}{n-1}$。总方案数 $\dbinom{n}{k} \times \dbinom{\frac{3m-k}{2}+n-1}{n-1}$，枚举 $k$ 求和即可。

如果不满足第二条，则所有数最多散布在 $m+1$ 个数中，且不可能有 $m+1$ 个奇数，所以不存在既不满足第二条又不满足第三条的情况。所以就我们做完了！

:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=3e6+10,mod=998244353;
int a[N];
int qpow(int a,int b)
{
	int s=1;
	while(b)
	{
		if(b&1) s=s*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return s;
}
int fc[N],ifc[N];
void init()
{
	fc[0]=ifc[0]=1;
	for(int i=1;i<=3e6;i++)
	{
		fc[i]=fc[i-1]*i%mod;
		ifc[i]=ifc[i-1]*qpow(i,mod-2)%mod;
	}
}
int C(int a,int b)
{
	if(a<b) return 0;
	return fc[a]*ifc[b]%mod*ifc[a-b]%mod;
}
signed main()
{
	init();
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n,m;
	cin>>n>>m;
	int s=C(3*m+n-1,n-1);
	for(int i=2*m+1;i<=3*m;i++)
	{
		int t=n*C(3*m-i+n-2,n-2)%mod;
		s=(s-t+mod)%mod;
	}
	for(int i=m+2;i<=n;i+=2)
	{
		int x=(3*m-i)/2;
		int t=C(x+n-1,n-1)*C(n,i)%mod;
		s=(s-t+mod)%mod;
	}
	cout<<s;
    return 0;
}
```
:::

---

### 题解 13：题解：AT_agc036_c [AGC036C] GP 2

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-11-14 17:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j84d4u8s

本题相当于要对这样的序列进行计数：

- $\sum_{i=1}^{n}a_i=3\times m$
- $\max\left\{ a_i\right \}\le 2\times m$
- $\sum_{i=1}^{n} a_i\pmod2\le m$

看到这种题可以往容斥的角度上面去思考。本题考虑对第二个限制进行容斥。

首先考虑去掉第二个限制。枚举奇数位置的个数 $i$，数量为 $C_n^i$。接下来相当于这些位置被填上了 $1$，$n$ 个位置都再填一个偶数。相当于有 $\frac{3\times m-i}{2}$ 个球要用 $n-1$ 个板隔开。

接下来考虑不满足第二个限制的情况，发现此时**必然满足**第三个限制。原因留给读者思考。相当于在某一个盒子内放置了 $2\times m+1$ 个球，剩下的隔板。仍然要枚举是拿一个盒子放多了，不过可以简简单单乘以 $n$ 搞定。

设 $n,m$ 同阶，通过线性求逆元可以做到 $O(n+\log V)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
} 
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' '); 
} 
inline void write2(int x){
	write(x),putchar('\n');
}
const int N=5e6+15;
const int mod=998244353;
int jc[N];
int inv[N];
inline int qpow(int x,int y){
	if(y==0)	return 1;
	if(y==1)	return x;
	int ret=qpow(x,y/2);
	ret=ret*ret%mod;
	if(y&1)	ret=ret*x%mod;
	return ret;
}
void init(){
	jc[0]=1;
	for(int i=1;i<=5000000;i++){
		jc[i]=jc[i-1]*i%mod; 
	}
	inv[5000000]=qpow(jc[5000000],mod-2);
	for(int i=5000000;i>=1;i--){
		inv[i-1]=inv[i]*i%mod;
	}
	inv[0]=1;
//	cout<<inv[2]<<' '<<inv[3]<<endl;
}
int C(int x,int y){
	if(y<0)	return 0;
	if(y>x)	return 0;
	return jc[x]*inv[y]%mod*inv[x-y]%mod;
}
int n,m;
int include13,include13_fAKe;	//include13 代表第一次计算的答案 include13_fAKe 代表后面应当减去的答案  
#undef int
int main(){
	#define int long long
	init(); 
//	cout<<C(5,3)<<endl; 
	n=read(),m=read();
	//长度确定 和确定 最大值容斥 奇数个数较小 
	//和 为 3m 最大值 <=2m 奇数 <=m
	for(int i=0;i<=min(n,m);i++){
		if((3*m-i)%2!=0)	continue;
		//钦定数量的位置为奇数 然后是插板法 
		include13+=C(n,i)*C((3*m-i)/2+n-1,n-1)%mod;
		include13%=mod;
//		cout<<(3*m-i)/2+n<<' '<<n<<endl;
//		cout<<'&'<<include13<<endl;
	} 
	//第二部分 直接钦定一个位置为 2m+1 也就锁定了奇数最多 m 个 
	include13_fAKe=n*C(m+n-2,n-1)%mod;
	write2((include13-include13_fAKe+mod)%mod);
	return 0; 
}//一定要挽回罗琪钧的遗憾啊，一定会挽回罗琪钧的遗憾的！ 
```

---

### 题解 14：题解：AT_agc036_c [AGC036C] GP 2

- 作者：yzq_yzq（UID 560006）
- 发布时间：2025-02-26 08:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wiwuwt4a

小清新组合题。

因为答案跟加的过程没关系，考虑直接对最后的序列计数。

可以发现最后 $a$ 满足三个性质，和为 $3m$ ，奇数不超过 $m$ 个，然后最大值不超过 $2m$ ，最大值限制是因为每次操作 $i≠j$ ，假如 $>2m$ 构造不出来。

考虑先枚举奇数个数 $x$ ，假如不限制最大值，那么答案是好算的，令 $p = \frac {3m-x} {2}$ ，那么就是先选 $x$ 个奇数，然后把 $p$ 个 $2$ 给到 $n$ 个数上，是 $\binom {n}{x}\binom{n+p-1}{n-1}$ 。假如 $3m-x$ 是奇数特判一下。

接着考虑最大值限制，发现存在最大值 $>2m$ 时，最大值肯定只有一个，而且其它数的和是 $<m$ 的，那么肯定就能满足奇数个数 $\leq m$ ，那先选定一个数给它加到 $2m+1$ ,剩下的随便放，于是不合法的方案就是 $n\binom{n+m-2}{n-1}$ 。

---

### 题解 15：题解：AT_agc036_c [AGC036C] GP 2

- 作者：_Flame_（UID 542309）
- 发布时间：2024-08-15 21:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jlzbss8j

### $\text{solution}$

要满足三个条件：

- $\sum a_i=3\times m$

- $\max\limits_{i=1}^{n} a_i\le 2\times m$

- $a_i \bmod 2=b_i,\sum b_i\le m$

第一条显然永远符合，考虑满足第三条的情况下减去不满足第二条的数量。

枚举奇数个数 $i$，$3\times m-i$ 显然偶，设 $x=\frac{3\times m-i}{2}$，方案数为 $C_{n}^{i}\times C_{n-1+x}^{n-1}$。

减去不满足第二条的，大于 $2\times m$ 的数显然只会有一个，枚举此数的位置与其余数的分配情况，方案数为 $n\times C_{n+m-1}^{n-1}$。

两者相减即为答案。

---

### 题解 16：AT_agc036_c

- 作者：Robin_kool（UID 555381）
- 发布时间：2024-02-06 20:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p5unmwgo

题目中所说的所有方案要满足：

+ $\sum a_i=3m$

+ $\max_{i=1}^n a_i \leq 2m$

+ $a_i \bmod 2 = b_i, \sum b_i \leq m$

转换一下题意，发现一定有 $\sum_{i=1}^n a_i = 3m$。

发现第二条性质有点难想，不妨先考虑满足第三条的情况，再减去不满足第二条性质的情况总数。

枚举奇数个数 $k$，如果 $3m - k$ 是奇数，必然会存在另一个奇数，从而违背上述性质。因此 $3m-k$ 为偶数，设 $x=\frac{3k-m}{2}$，不难发现总方案数等于 $n$ 个整数的和为 $x$，最后别忘了乘上选出 $k$ 个奇数的方案，即 $C(n,k)$。

再计算不合法的方案数，即有数 $a_i \geq 2m$，根据鸽巢原理，最多只有 $1$ 个数。将 $a_i\gets a_i-1$ 便可满足，然后在剩下的 $n$ 个数内凑出 $m-1$ 的方案。

组合数学过水，不多叙述。

---

