# AT_abc206_e [ABC206E] Divide Both

- 难度：提高+/省选−（difficulty=4）
- 标签：莫比乌斯反演, 容斥原理
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc206_e

## 题目描述

给定整数 $L, R\ (L \le R)$，请你求满足以下所有条件的整数对 $(x, y)$ 的数量。

- $L \le x, y \le R$。
- 设 $g$ 为 $x, y$ 的最大公约数，则需满足：
  - $g \neq 1$，且 $\frac{x}{g} \neq 1$，且 $\frac{y}{g} \neq 1$。

## 输入格式

输入以如下格式从标准输入中给出。

> $L$ $R$

## 输出格式

请输出满足条件的整数对的数量。

## 样例

### 样例输入 #1

```text
3 7
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4 10
```

### 样例输出 #2

```text
12
```

### 样例输入 #3

```text
1 1000000
```

### 样例输出 #3

```text
392047955148
```

## 提示

## 限制条件

- 输入均为整数。
- $1 \le L \le R \le 10^6$。

## 样例解释 1

下面给出一些整数对的例子。
- $(x, y) = (4, 6)$ 满足条件。
- $(x, y) = (7, 5)$ 的 $g=1$，不满足条件。
- $(x, y) = (6, 3)$ 的 $\frac{y}{g}=1$，不满足条件。
满足条件的有 $(x, y) = (4, 6), (6, 4)$ 共 $2$ 组。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc206_e [ABC206E] Divide Both

- 作者：许卿安（UID 677609）
- 发布时间：2026-09-12 13:42
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/o9adl8ha

大家的做法都好简单，分享一下我的复杂做法/kel

题目即求 $\sum\limits_{i=l}^r\sum\limits_{j=l}^r[\gcd(i,j)\neq1][i\nmid j][j\nmid i]$。

考虑容斥，记 $f(n,m)$ 表示 $\sum\limits_{i=1}^n\sum\limits_{j=1}^m[\gcd(i,j)\neq1][i\nmid j][j\nmid i]$，则答案为 $f(r,r)-f(l-1,r)-f(r,l-1)+f(l-1,l-1)=f(r,r)-2f(l-1,r)+f(l-1,l+1)$。

正难则反，将式子转化为 $nm-(\sum\limits_{i=1}^n\sum\limits_{j=1}^m[\gcd(i,j)==1]+\sum\limits_{i=2}^n\sum\limits_{j=2}^m([i\mid j]+[j\mid i]-[i==j])$。

前面的式子可以用莫比乌斯反演转化为 $\sum\limits_{d=1}^{\min(n,m)}\mu(d)\left\lfloor \frac nd\right\rfloor\left\lfloor \frac md\right\rfloor$。

后面可以转化为 $\sum\limits_{i=2}^n\left\lfloor \frac mi\right\rfloor+\sum\limits_{i=2}^m\left\lfloor \frac ni\right\rfloor-\sum\limits_{i=2}^{\min(n,m)}1$。最后一项不简化是为了防止 $\min(n,m)=1$。

这样就可以 $O(n)$ 求解了。其实还可以用整除分块优化但是这题实在没必要。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int N=1e6+2;
int p[N],mu[N],s;
bool v[N];

void getmu(int n=1e6){
    mu[1]=1;
    for(int i=2; i<=n; i++){
        if(!v[i]) p[++s]=i,mu[i]=-1;
        for(int j=1; j<=s && i*p[j]<=n; j++){
            v[i*p[j]]=1;
            if(i%p[j]==0){
                mu[i*p[j]]=0;
                break;
            }
            mu[i*p[j]]=-mu[i];
        }
    }
}

int solve(int n,int m){
    int l=1,ans=0;
    for(int i=1; i<=min(n,m); i++) ans+=(n/i)*(m/i)*mu[i];
    for(int i=2; i<=n; i++) ans+=m/i;
    for(int i=2; i<=m; i++) ans+=n/i;
    for(int i=2; i<=min(n,m); i++) ans--;
    return n*m-ans;
}

signed main(){
    int l,r;cin>>l>>r;getmu();
    cout<<solve(r,r)-solve(l-1,r)*2+solve(l-1,l-1);
    return 0;
}
```

---

### 题解 2：ABC206E

- 作者：xiaoPanda（UID 207412）
- 发布时间：2022-10-21 15:07
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/yqibsq7b

## ABC206E - Divide Both(*1745）
### Problem
给出 $L,R$，问满足下列要求的数对 $(x,y)$ 有几个？

+ $L\le x,y\le R$
+ $\gcd(x,y)\not=1$
+ $x$ 不是 $y$ 的倍数并且 $y$ 不是 $x$ 的倍数

### Solution
考虑条件 $2$，不妨设 $f(w)$ 表示使得 $\gcd(x,y)=w$ 的数对个数，很明显答案即为 $\sum_{i=2}^R f(i)$，注意到 $f(w)$ 仍不好求，再设 $g(w)$ 表示使得 $\gcd(x,y)\bmod w=0$ 的数对个数，则有 $f(w)=g(w)-\sum_{i=2}^{\lfloor \frac R w\rfloor}f(iw)$，从大到小枚举计算 $f(i)$ 即可。

求 $g(w)$ 就更简单，注意到 $\forall i\in[\lceil \frac {L} w\rceil,\lfloor \frac R w\rfloor],j\in[\lceil \frac {L} w\rceil,\lfloor \frac R w\rfloor]$ 都有 $\gcd(iw,jw)\bmod w=0$ 并且 $L\le iw,jw\le R$，那么在这之中任意选两个（可重复）的答案即 $g(w)=(\lfloor \frac R w\rfloor-\lceil \frac {L-1} w\rceil)^2$，注意这里是 $L-1$，就像前缀和一样，不是 $L$。

考虑条件 $3$，先看如果 $x$ 是 $y$ 的倍数或 $y$ 是 $x$ 的倍数的个数，暴力枚举 $x$，则 $y$ 可以取 $x,2x,3x,...,\lfloor \frac R x\rfloor x$ 共 $\lfloor \frac R x\rfloor$  个数，注意到 $(x,y)$ 和 $(y,x)$ 算两种，但 $(x,x)$ 只算一种，所以满足条件的个数为 $\sum_{i=L}^R (\lfloor \frac R i\rfloor\times 2-1)$。

注意到如果 $x$ 是 $y$ 的倍数或 $y$ 是 $x$ 的倍数，那么 $\gcd(x,y)\not=1$ （ $x=1$ 是特例，要特判），所以直接拿之前的答案减去上面的式子即可，不会有多余的，综上所述，答案为 

$$\sum_{i=2}^R f(i)-\sum_{i=L}^R (\lfloor \frac R i\rfloor\times2-1)$$

再强调一遍，一定要特判一下 $x=1$。

### Code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e6+7;
int f[N];
main() 
{
    int l,r,ans=0;
    scanf("%lld%lld",&l,&r);
    for(int i=r;i>=2;i--) 
	{
        int w=r/i-ceil((l-1)/i);
        f[i]=w*w;
        for(int j=i*2;j<=r;j+=i)
            f[i]-=f[j];
        ans+=f[i];
    }
    for(int i=l;i<=r;++i) 
	{
        if(i==1)continue;
        ans-=r/i*2-1;
    }
    printf("%lld",ans);
    return 0;
}
```

---

### 题解 3：题解：AT_abc206_e [ABC206E] Divide Both

- 作者：luuia（UID 557800）
- 发布时间：2024-08-05 16:12
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/x44c4siw

来一发莫反的题解。

### Solution

题目要求如下的式子：

$$\sum_{i=l}^r\sum_{j=l}^r[\gcd(i,j) \ne 1][i \nmid j][j\nmid i]$$

首先有一步很显然的容斥，记 

$$f(n,m)=\sum_{i=1}^n\sum_{j=1}^m[\gcd(i,j) \ne 1][i \nmid j][j\nmid i]$$ 

上式的答案为 $f(r,r) - f(l-1,r) - f(r,l - 1) + f(l - 1,l - 1)$，因此我们只需要求出 $f$ 即可。

直接求不好求，我们考虑它的反面：$(i,j)$ 互质或互为倍数。这两种情况只会在 $i=1$ 或 $j=1$ 时同时出现，因此我们枚举倍数时直接从 $2$ 开始枚举即可。

- $\gcd(i,j) = 1$

经典的莫反。

$$
\begin{aligned}

&\,\,\,\,\,\,\,\sum_{i = 1}^n\sum_{j = 1}^m \,\,[\gcd(i,j) = 1] \\

&= \sum_{i = 1}^n\sum_{j = 1}^m\sum_{d \mid \gcd(i,j)}\mu(d) \\ 

&= \sum_{i = 1}^n\sum_{j = 1}^m\sum_{d=1}^{\min(n,m)}\mu(d)[d \mid i][d \mid j] \\ 

&= \sum_{d=1}^{\min(n,m)}\mu(d)\sum_{i = 1}^n\sum_{j = 1}^m[d \mid i][d \mid j] \\

&= \sum_{d=1}^{\min(n,m)}\mu(d)\lfloor\frac{n}{d}\rfloor\lfloor\frac{m}{d}\rfloor \\

\end{aligned}
$$

现在这个式子的计算是 $O(n)$ 的，只需要线性筛出 $\mu$ 然后直接计算即可。

复杂度更优的解法是对 $\lfloor\frac{n}{d}\rfloor\lfloor\frac{m}{d}\rfloor$ 进行整除分块，然后对 $\mu$ 杜教筛即可做到 $O(n^{\frac{2}{3}})$。

- $(i,j)$ 互为倍数

不妨设 $n < m$，枚举每一个数得到式子：$\sum_{i=2}^n \lfloor \frac{m}{i} \rfloor$，这求出了上半部分，加上 $\sum_{i=2}^n \lfloor \frac{n}{i} \rfloor$，再减去两个部分重复的 $n-1$ 个数得到答案，数论分块计算。

于是这题就做完了，预处理复杂度 $O(n^{\frac{2}{3}})$，单次询问 $O(\sqrt n)$。

### Code

截至发文时是最优解。


```cpp
#include<bits/stdc++.h>
using namespace std;

long long read()
{
    long long s = 0,w = 1;
    char ch = getchar();
    while(ch < '0' || ch > '9')
    {
        if(ch == '-') w = -1;
        ch = getchar();
    }
    while(ch >= '0' && ch <= '9')
    {
        s = (s << 1) + (s << 3) + (ch ^ 48);
        ch = getchar();
    }
    return s * w;
}

const int N = 10010;
long long l,r,ans,sum[N];
int T,n,tot,prime[N],mu[N];
bool vis[N];
map<int,int> m;

long long Mu(long long x) 
{
    if(x < N) return sum[x];
    if(m[x]) return m[x]; 
    int ret = 1;
    for(int i = 2,j;i <= x;i = j + 1) 
    {
        j = x / (x / i);
        ret -= Mu(x / i) * (j - i + 1);
    }
    m[x] = ret;
    return ret;
}

void euler()
{
    mu[1] = 1;
    for(int i = 2;i < N;i++) 
    {
        if(!vis[i]) {prime[++tot] = i;mu[i] = -1;}
        for(int j = 1;j <= tot && i * prime[j] < N;j++) 
        {
            vis[i * prime[j]] = true;
            if(i % prime[j]) mu[i * prime[j]] = -mu[i];
            else{mu[i * prime[j]] = 0;break;}
        }
    }
    for(int i = 1;i < N;i++) sum[i] = sum[i - 1] + mu[i];
}

long long cal(int x,int y)
{
    if(x == 0 || y == 0) return 0;
    long long res = 0;
    int n = min(x,y),m = max(x,y);
    for(int l = 2,r;l <= n;l = r + 1)
    {
        r = min(n,m / (m / l));
        res += (r - l + 1) * (m / l);
    }
    int tmp = 0;
    for(int l = 2,r;l <= n;l = r + 1)
    {
        r = n / (n / l);
        tmp += (r - l + 1) * (n / l);
    }
    res += tmp - n + 1; 
    for(int l = 1,r;l <= n;l = r + 1)
    {
        r = min(n / (n / l),m / (m / l));
        res += (Mu(r) - Mu(l - 1)) * (n / l) * (m / l);
    }
    return res;
}

int main()
{
    // freopen("input.in","r",stdin);
    l = read(),r = read(),euler();
    ans = cal(r,r) - cal(l - 1,r) * 2 + cal(l - 1,l - 1);
    ans = (r - l + 1) * (r - l + 1) - ans;
    cout << ans << endl;
    return 0;
}
```

---

### 题解 4：ABC206E 题解

- 作者：Register_int（UID 406941）
- 发布时间：2023-04-24 21:29
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/5ksz9gry

首先去掉互质对。这个直接钦定 $\gcd(i,j)$ 为 $k$ 的倍数，$f(k)$ 为 $[l,r]$ 中 $\gcd(i,j)=k$ 的数的对数，则要扣掉 $\gcd(i,j)\not=k$ 的情况，有：

$$
\begin{aligned}
f(k)=\left(\left\lfloor\dfrac rk\right\rfloor-\left\lfloor\dfrac{l-1}k\right\rfloor\right)^2-\sum^{\left\lfloor\frac rk\right\rfloor}_{i=2}f(ik)
\end{aligned}
$$

接着减去互为倍数的情况：

$$
\begin{aligned}
\sum^r_{k=\max(l,2)}2\left\lfloor\dfrac rk\right\rfloor-1
\end{aligned}
$$

做完了。

# AC 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 1e6 + 10;

int l, r;

ll f[MAXN], ans;

int main() {
	scanf("%d%d", &l, &r);
	for (int i = r; i > 1; i--) {
		f[i] = r / i - (l - 1) / i;
		if (i >= l) ans -= r / i * 2 - 1; f[i] *= f[i];
		for (int j = i << 1; j <= r; j += i) f[i] -= f[j]; ans += f[i];
	}
	printf("%lld", ans);
}
```

---

### 题解 5：题解：AT_abc206_e [ABC206E] Divide Both

- 作者：small_lemon_qwq（UID 715948）
- 发布时间：2025-06-26 11:04
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/n2790x3v

首先，若 $L=1$，则令 $L=2$。

那么答案就是 $(R-L+1)\times(R-L)$ 减 $L\le x,y\le R$ 且 $\gcd(x,y)=1$ 的对数，再减去 $L\le x=\frac 1ky\le R$ 的对数，其中 $k$ 为任意正整数。

难点在于求 $L\le x,y\le R$ 且 $\gcd(x,y)=1$ 的对数。

令 $f(g)$ 为 $L\le x,y\le R$ 且 $\gcd(x,y)=g$ 的对数。

则 $f(g)$ 为 $(\sum\limits_{i=L}^R [i\bmod g=0])^2-(\sum\limits_{i=L}^R [i\bmod g=0\wedge i> g]\times f(i))$，即答案为所有 $g$ 的倍数的答案和减去非 $g$ 的 $g$ 的倍数的答案和。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int L,R,f[1000005];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>L>>R;
	if(L==1)L++;
	if(L>R){
		cout<<0;
		return 0;
	}
	for(int i=R;i>=1;i--){
		f[i]=(R/i-(L-1)/i)*(R/i-(L-1)/i);
		for(int j=i*2;j<=R;j+=i){
			f[i]-=f[j];
		}
	}
	int ans=(R-L+1)*(R-L)-f[1];
	for(int i=L;i<=R;i++){
		ans-=(R/i-1)*2;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 6：[ABC206E] Divide Both

- 作者：sunzz3183（UID 171868）
- 发布时间：2023-04-24 20:58
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ciyk7623

# [ABC206E] Divide Both 题解

## 题意

给定 $l,r$，求：

设 $g=\gcd(i,j)$

$$ \sum_{i=l}^r \sum_{j=l}^r [g\ne 1][i\ne g][j\ne g] $$

## 分析

分两部分求，一部分是 $g\ne 1$，另一部分是 $g\ne i$ 和  $g\ne j$。

我们这里默认 $l=\max(2,l)$。

得式子

$$ \sum_{i=l}^r \sum_{j=l}^r [\gcd(i,j)\ne 1]-2\sum_{i=l}^r \sum_{j=l}^i [j|i]+(r-l+1) $$

即

$$ \sum_{k=2}^r \sum_{i=l}^r \sum_{j=l}^r[\gcd(i,j)=k]-\sum_{k=l}^r(2(\left \lfloor \frac{r}{k}  \right \rfloor -\left \lfloor \frac{l-1}{k}  \right \rfloor )-1)$$

对于前面的，记 $l^{\prime}=\left \lfloor \frac{l-1}{k}  \right \rfloor ,r^{\prime}=\left \lfloor \frac{r}{k}  \right \rfloor $

$$
\begin{aligned}
\text { 原式 } & =\sum_{k=2}^{r} \sum_{i=l^{\prime}+1}^{r^{\prime}} \sum_{j=l^{\prime}+1}^{r^{\prime}}[\operatorname{gcd}(i, j)=1] \\
& =\sum_{k=2}^{r} \sum_{i=l^{\prime}+1}^{r^{\prime}} \sum_{j=l^{\prime}+1}^{r^{\prime}} \sum_{d|i, d|j} \mu(d) \\
& =\sum_{k=2}^{r} \sum_{d=1}^{r^{\prime}} \mu(d)\left(\left\lfloor\frac{r^{\prime}}{d}\right\rfloor-\left\lfloor\frac{l^{\prime}}{d}\right\rfloor\right)^2
\end{aligned}
$$

改为枚举 $T=kd$

$$
\begin{aligned}
\text { 原式 } & =\sum_{T=2}^{r}\left(\sum_{d \neq T, d \mid T} \mu(d)\right)\left(\left\lfloor\frac{r}{T}\right\rfloor-\left\lfloor\frac{l-1}{T}\right\rfloor\right)^2 \\
& =\sum_{T=2}^{r}-\mu(T)\left(\left\lfloor\frac{r}{T}\right\rfloor-\left\lfloor\frac{l-1}{T}\right\rfloor\right)^2
\end{aligned}
$$

所以总式子为

$$ \sum_{T=2}^{r}(-\mu(T)\left(\left\lfloor\frac{r}{T}\right\rfloor-\left\lfloor\frac{l-1}{T}\right\rfloor\right)^2-[T\geq l](2(\left \lfloor \frac{r}{T}  \right \rfloor -\left \lfloor \frac{l-1}{T}  \right \rfloor )+1)) $$

### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
inline int read(){
    char ch=getchar();int x=0;bool f=1;
    while(ch<'0'||'9'<ch){if(ch=='-')f=0;ch=getchar();}
    while('0'<=ch&&ch<='9'){x=(x<<1)+(x<<3)+ch-'0';ch=getchar();}
    return f?x:-x;
}
const int N=1e6+2,M=8e5;
int cnt,prime[M],mu[N];
bool is_p[N];
void init(int n){
    mu[1]=1;
    for(int i=2;i<=n;i++){
        if(!is_p[i])prime[++cnt]=i,mu[i]=-1;
        for(int j=1;j<=cnt&&i*prime[j]<=n;j++){
            is_p[i*prime[j]]=1;
            if(!(i%prime[j]))break;
            mu[i*prime[j]]=-mu[i];
        }
    }
}
int l,r,ans;
signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    l=read();r=read();
    init(r);
    for(int i=2;i<=r;i++){
        int t=r/i-(l-1)/i;
        ans-=t*t*mu[i]+(i>=l?(t<<1)-1,0);
    }
    printf("%lld\n",ans);
    return 0;
}
```
## 结尾

感谢 `@icyM3tra` 大佬提供的帮助。

另外他还提到了另外一种方法：

$$ \because \sum_{k=1}^r \sum_{i=l}^r \sum_{j=l}^r [\gcd(i,j)=k]=(r-l+1)^2 $$

$$ 
\begin{aligned}
\therefore &\sum_{k=2}^r \sum_{i=l}^r \sum_{j=l}^r[\gcd(i,j)=k]\\
&=(r-l+1)^2-\sum_{i=l}^r \sum_{j=l}^r[\gcd(i,j)=1]
\end{aligned}
$$

---

### 题解 7：题解：AT_abc206_e [ABC206E] Divide Both

- 作者：Beacon_wolf（UID 690669）
- 发布时间：2026-03-02 18:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/h9lwea1q

注意到，当 $x = y$ 时，$\frac{x}{g} = \frac{y}{g} = 1$，永远不满足条件；

当 $x < y$ 时，$g \le x < y$，所以 $\frac{y}{g} > 1$ 自动成立，条件 $3$ 自动满足。因此只需统计 $x < y$ 的情况。

所以，我们只需要计算所有 $g \neq 1$ 的有序对总数，然后减去不满足条件 $2$ 的数对即可。

统计所有 $g \neq 1$ 的数对，定义 $f_i$ 为最大公约数恰好等于 $i$ 的数对个数。

从大到小对每个 $i$，计算 $[l, r]$ 中 $i$ 的倍数的个数 $\lfloor \frac{r}{i} \rfloor - \lfloor \frac{l-1}{i} \rfloor$，再计算两个数都是 $i$ 的倍数的有序对数量，最后减去 $gcd$ 是 $i$ 的倍数的有序对数量，所以

$$f_i = (\lfloor \frac{r}{i} \rfloor - \lfloor \frac{l-1}{i} \rfloor)^2 - \sum_{j=2i,3i,...} f_j$$

累加 $f_i$ 得到所有 $g \neq 1$ 的有序对总数。

最后就只有 $x = g$ 的不合法情况了。当 $x = g$ 时，$x$ 必须是 $y$ 的因子，且 $\gcd(x, y) = x$。

对于每个 $x \in [l, r]$，$[l, r]$ 中 $x$ 的倍数的个数为 $\lfloor \frac{r}{x} \rfloor$，每个倍数 $y$ 对应两个有序对 $(x, y)$ 和 $(y, x)$，但 $(x, x)$ 只对应一个有序对，所以需要减去 $\lfloor \frac{r}{x} \rfloor \times 2 - 1$。

复杂度 $\mathcal O(R \log R)$。

---

### 题解 8：题解：AT_abc206_e [ABC206E] Divide Both

- 作者：GWBailang（UID 559442）
- 发布时间：2026-01-28 21:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jbhmv326

这是一道“约数容斥”的模板题。

### 思路

首先先不管 $\frac{x}{g}\ne 1,\frac{y}{g}\ne 1$ 这条限制。有 gcd 的计数题的常见技巧是考虑不同的 gcd 对于答案的贡献。

我们用 $f_g(1\le g\le R)$ 表示满足 $\gcd(x,y)=g(L\le x,y\le R)$ 的数对 $(x,y)$ 的个数，用 $F_g$ 表示满足 $g|\gcd(x,y)(L\le x,y\le R)$ 的数对 $(x,y)$ 的个数。

则 $f_g=F_g-\sum\limits_{i=2}^{\left\lfloor\frac{R}{g}\right\rfloor}f_{ig}$，即 gcd 为 $g$ 的倍数的数对数量，减去 gcd 为 $g$ 的倍数但不是 $g$ 的数对数量，得到的就是 gcd 为 $g$ 的数对数量。

$F_g$ 很好求，就是所有满足 $g|x,g|y,L\le x,y\le R$ 的数对 $(x,y)$ 的数量，因此 $F_g=\left(\left\lfloor\frac{R}{g}\right\rfloor-\left\lfloor\frac{L-1}{g}\right\rfloor\right)^2$。

现在算出的答案就是 $\sum\limits_{g=2}^{R}f_g$。

最后再考虑一下 $\frac{x}{g}\ne 1,\frac{y}{g}\ne 1$ 这条限制，即 $x\ne g,y\ne g$。当 $g\lt L$ 时，由于 $L\le x,y\le R$ 这条限制，显然不存在满足条件的数对；当 $L\le g\le R$ 时，$x=g$ 和 $y=g$ 的数对分别都有 $\left\lfloor\frac{R}{g}\right\rfloor-\left\lfloor\frac{L-1}{g}\right\rfloor$ 个，$x=g$ 且 $y=g$ 的数对有 $1$ 个，因此要在刚才的答案中减去 $2\left(\left\lfloor\frac{R}{g}\right\rfloor-\left\lfloor\frac{L-1}{g}\right\rfloor\right)-1$。

最终答案为：

$$
\sum\limits_{g=2}^{R}f_g-2\left(\left\lfloor\frac{R}{g}\right\rfloor-\left\lfloor\frac{L-1}{g}\right\rfloor\right)-1
$$

### 算法实现&复杂度分析

计算所有 $F_g$ 的复杂度显然为 $O(R)$。

由于 $f_g$ 依赖 $f_{ig}(i\ge 2)$，所以我们倒序枚举 $g$。通过最基础的调和级数可知求出所有 $f_g$ 的复杂度为 $O(R\log R)$。

统计答案显然为 $O(R)$。

总复杂度为 $O(R\log R)$。

### 代码

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
int main(){
    cin.tie(0)->sync_with_stdio(0);
    int L,R;
    cin>>L>>R;

    vector<ll>F(R+1);
    for(int g=2;g<=R;g++){
		ll o=R/g-(L-1)/g;
		F[g]=o*o;
	}

	vector<ll>f(R+1);
	for(int g=R;g>=2;g--){
		f[g]=F[g];
		for(int i=2;i*g<=R;i++){
			f[g]-=f[i*g];
		}
	}// O(\sum_{i=1}^{n} \frac{n}{i}) = O(n\log n)

	ll ans=0;
	for(int g=2;g<=R;g++){
		ans+=f[g];
		if(g>=L)ans-=(R/g-(L-1)/g)*2-1;
	}
	cout<<ans<<endl;
    return 0;
}
```

---

### 题解 9：[ABC206E] Divide Both 解题记录

- 作者：Autream（UID 941431）
- 发布时间：2024-03-22 14:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f5r9e9xi

#### 题意简述

给定整数 $L,R$，求满足以下条件的数对 $(x,y)$ 的数量。
- $x,y$ 不互质
- $x \nmid y$ 且 $y \nmid x$

---

#### 题目分析
正难则反，考虑用所有的满足第一条性质的数对的数量减去不满足第二条性质的数量。

容易想到，如果不考虑第二条性质，那么我们可以枚举因子 $i \in [2,r]$，求解出 $[l,r]$ 区间内的 $i$ 的倍数的个数 $s$，然后用加法原理，两两配对，累加到答案中。

如何求解 $s$？

不妨设 $x=k \times i+b$，则 $i \mid (x-b)$，即对于每个 $j \in [1,k]$ 都有 $i \mid (x-b-j \times i)$，一共 $k$ 个数，而这个 $k$ 就是 $\lfloor\frac{r}{i}\rfloor$，对于 $k$ 个数字两两配对，即可求解出 $s=\frac{k \times (k-1)}{2}$。但是这样会有重复，如：当 $i=2,3,6$ 时，均会有数对 $(6,12)$，这个时候就需要我们标记了。可以设 $cnt_i$ 表示 $i$ 的质因子的个数，如果 $cnt_i$ 为偶数，就减去当前贡献，否则加上。那么我们对于 $i=2,3$ 的时候加上了$(6,12)$ 的贡献，在 $i=6$ 的时候就会减去一个，这样就保证了贡献不会重复（不清楚的可以手模）。

最后减去不满足第二条限制的贡献：对于每个因子 $i \in [2,r]$，减去 $[l,r]$ 中除 $i$ 外 $i$ 的倍数，即：$\lfloor\frac{r}{i}\rfloor -1$。

---
#### AC Code

```cpp
#include<bits/stdc++.h>
#define arrout(a,n) rep(i,1,n)std::cout<<a[i]<<" "
#define arrin(a,n) rep(i,1,n)std::cin>>a[i]
#define rep(i,x,n) for(int i=x;i<=n;i++)
#define dep(i,x,n) for(int i=x;i>=n;i--)
#define erg(i,x) for(int i=head[x];i;i=e[i].nex)
#define dbg(x) std::cout<<#x<<":"<<x<<" "
#define mem(a,x) memset(a,x,sizeof a)
#define all(x) x.begin(),x.end()
#define arrall(a,n) a+1,a+1+n
#define PII std::pair<int,int>
#define m_p std::make_pair
#define u_b upper_bound
#define l_b lower_bound
#define p_b push_back
#define CD const double
#define CI const int
#define int long long
#define il inline
#define ss second
#define ff first
#define itn int
CI N=1e6+5;
int l,r,ans,cnt[N];
void init() {
    rep(i,2,r) {
        if(cnt[i]!=0) {
            continue;
        }
        for(int j=i;j<=r;j+=i) {
            if(cnt[j]>=0) {
                cnt[j]++;
            }
        }
        for(int j=i*i;j<=r;j+=i*i) {
            cnt[j]=-1;
        }
    }
}
signed main() {
    std::cin>>l>>r;
    init();
    rep(i,2,r) {
        if(cnt[i]<0) {
            continue;
        }
        int s=r/i-(l-1)/i;
        s=s*(s-1)/2;
        if(cnt[i]%2) {
            ans+=s;
        } else {
            ans-=s;
        }

    }
    rep(i,std::max(l,2ll),r) {
        ans-=r/i-1;
    }
    std::cout<<ans*2;
    return 0;
}
```

---

### 题解 10：题解：AT_abc206_e [ABC206E] Divide Both

- 作者：hjyowl（UID 807041）
- 发布时间：2025-06-26 21:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4nhihzjm

### 思路

感觉是一道很有意思的容斥加一些其他东西的题。

考虑转换问题，通过还原把原本的问题变为：

在满足 $a,b \in [\frac{l}{d}, \frac{r}{d}]$ 的前提下，有多少个 $(a,b)$ 满足 $\gcd(a,b)=1$，且 $a,b \ne 1$。

接下来我们考虑计算区间内最大公约数为 $d$ 的对数。可以考虑统计所有区间内是 $d$ 的倍数的数的个数，也就是 $(cnt_d)^2$，这里 $cnt$ 表示一个数，显然会多算 $2 \times d,3\times d,4 \times d \dots$，那我们考虑直接用容斥原理减掉，最后就得到了要求的对数，注意这里 $d$ 要反着枚举。

容易发现我们会算重，所以我们要减去 $x=d$ 或 $y=d$ 的情况，因为这种情况被算了两次。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const long long N = 1000010;
long long cnt[N], ccf[N];
int main()
{
    long long l, r;
    cin >> l >> r;
    for (long long d = 1; d <= r; d++)
    {
        for (long long i = ((l + d - 1) / d) * d; i <= r; i += d)
        {
            cnt[d]++;
        }
    }
    for (long long d = r; d >= 2; d--)
    {
        ccf[d] = cnt[d] * cnt[d];
        for (long long i = 2; i <= r / d; i++)
        {
            ccf[d] -= ccf[i * d];
        }
    }
    long long res = 0;
    for (long long d = 2; d <= r; d++)
    {
        if (d < l)
        {
            res += ccf[d];
            continue;
        }
        ccf[d] -= (cnt[d] - 1) * 2 + 1;
        res += ccf[d];
    }
    cout << res;
    return 0;
}
```

---

### 题解 11：[ABC206E] Divide Both 的题解

- 作者：do_it_tomorrow（UID 1013881）
- 发布时间：2024-03-22 16:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/g306hjzt

[更好的阅读体验](https://www.doittomorrow.xyz/post/abc206e-divide-both-de-ti-jie/)
## 题目大意
求出从 $l$ 至 $r$ 中满足以下条件的 $(x,y)$ 的个数。

- $\gcd(x,y) \ne 1$ 且 $\gcd(x,y)\ne x$ 且 $\gcd(x,y)\ne y$。

其中 $1\le l\le r\le 10^6$。
## 思路
正难则反，所以可以求出所有互质或者是相互倍数的 $(x,y)$ 的对数，在将其减去所有的方案数就是答案。

设 $s_i$ 表示满足 $\gcd(a,b)=i$ 而且 $l\le a,b\le r$ 的数对 $(a,b)$ 的个数。

因为 $\gcd(a,b)=i$，所有有 $a,b\ge i$，而且有 $i \mid a,i \mid b$。

假设满足 $x\in[l,r]$ 且 $i \mid x$ 的数量为 $num$，那么以 $i$ 为**公因数**的个数就是 $num\times (num-1)$。

在以上的计算中 $j\ge i$，且两数满足 $i \mid a,i \mid b$，$j \mid a,j \mid b$ 的情况在计算 $s_i$ 和 $s_j$ 的时候都会计算，所以求出的公因数而不是最小公因数。为了求出 $i$ 为**最大**公因数时数对的个数，$s_i$ 的计算方法应该向下面这样。

$$S_i=(\lfloor r/i\rfloor-\lceil l/i \rceil)\cdot (\lfloor r/i\rfloor-\lceil l/i \rceil-1)-\sum^{\lfloor r/i\rfloor}_{j=\lceil l/i \rceil}S_{j\times i}$$

其中 $s_1$ 表示 $(x,y)$ 的 $\gcd(x,y)=1$ 的数量，即 $x,y$ 互质的数量。

对于是倍数的情况，枚举每一个数 $i$，求出 $j\in[l,r]$ 且 $i \mid j$ 的所有的可能的 $j$ 的数量，将答案减去就可以了。

因为如果 $x \mid y$，那么在 $x\ne 1,y\ne 1$ 的情况下，$\gcd(x,y)=x$ 就不会与互质的情况重复计算。

时间复杂度为：
$$O(\frac{r}{1}+\frac{r}{2}+\frac{r}{3}+\cdots +\frac{r}{r-2}+\frac{r}{r-1}+\frac{r}{r})=O(r \log r)$$

## AC Code
```c++
#include<bits/stdc++.h>
#define int long long 
using namespace std;
const int N=1e6+6;
int l,r,ans,s[N];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin>>l>>r;
	for(int i=r;i>=1;i--){
		int cnt=0,sum=0;
		for(int j=i;j<=r;j+=i){
			sum+=s[j];
			if(j>=l){
				cnt++;
			}
		}
		s[i]=cnt*(cnt-1)/2-sum;
	}
	int cnt=0;
	for(int i=max(l,2ll);i<=r;i++){
		for(int j=2*i;j<=r;j+=i){
			cnt++;
		}
	}
	int n=r-l+1;
	int ans=n*(n-1)/2;
	cout<<(ans-(cnt+s[1]))*2;
	return 0;
}
```

---

### 题解 12：ABC206E 题解

- 作者：xzy090626（UID 562119）
- 发布时间：2023-08-21 12:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y94ar8te

我们不妨先根据 $x,y$ 的大小来做：
- $x>y$ 时，实际上题目条件可以转化为 $x,y > \gcd(x,y) > 1$。结合 $x>y$ 可知，当 $y$ 不是 $x$ 的因数但是与 $x$ 不互质时，条件成立。

- $x=y$ 时，显然不可能满足条件；

- $x<y$ 时，容易知道和 $x>y$ 的答案相同。

于是，我们只需要做 $x>y$ 的这部分即可。

考虑容斥，因为 $y\mid x$ 与 $x\perp y$ 是互斥的，所以我们可以分别计算。于是我们的目标转化为了计算 $[l,x)$ 区间内 $x$ 的因数个数以及与 $x$ 互质的个数。

通过这个转化我们可以写出一个暴力。
```cpp
void solve(){
	int l,r;
	cin>>l>>r;
	for(int x=l;x<=r;++x){
		for(int j=l;j<x;++j){
			if(x%j && __gcd(x,j)>1) ans++;
		}
	}
	cout<<ans*2;
}
```
当然，这样的话复杂度是 $O((r-l)^2)$，需要一些优化。

显然，前者很容易根号枚举判断，后者可以通过容斥来求，具体参考[这个](https://zhuanlan.zhihu.com/p/564419414)（不过这个里面的代码需要优化一下），简要地说就是分解质因数（这篇文章里是 $O(\sqrt n)$ 分解的，但是我们可以通过线性筛之后用质数来分解，可以做到 $O({\sqrt n \over \log n})$ 的复杂度)，然后 dfs 枚举所有的因数，这样的复杂度也是 $O(\sqrt n)$ 的。

然后我们稍（nu）微（li）卡一卡常，就能以 $O((r-l)\sqrt r)$ 的复杂度通过这题啦。

代码太丑了不放了，可以找我私信要。

---

