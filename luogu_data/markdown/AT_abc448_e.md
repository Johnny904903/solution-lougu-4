# AT_abc448_e [ABC448E] Simple Division

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 倍增, 分治, 矩阵加速, 逆元
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc448_e

## 题目描述

给定整数 $N$ 和 $M$。请计算 $\lfloor N/M \rfloor$ 除以 $\color{red}{10007}$ 的余数。
其中，$\lfloor x \rfloor$ 表示不超过 $x$ 的最大整数。例如，$\lfloor 3.14 \rfloor=3$，$\lfloor 10 \rfloor = 10$。

本题中，$N$ 并未直接给出，而是以行程编码（Run-Length Encoding）的方式输入：
具体地，$N$ 通过 $K$ 组数字 $c_i$ 和整数 $l_i$ 的序列表示。
恢复原始的 $N$ 的步骤如下：

- 初始时，令字符串 $S$ 为空串。
- 对于 $i=1,2,\dots,K$，重复以下操作：
    - 在 $S$ 的末尾追加 $l_i$ 个数字 $c_i$。
- 最终，将 $S$ 作为一个整数解释，该整数就是 $N$。

## 输入格式

输入从标准输入读取，格式如下：

> $K\ M\ c_1\ l_1\ c_2\ l_2\ \cdots\ c_K\ l_K$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
6 7
3 1
1 1
6 1
2 2
7 2
6 2
```

### 样例输出 #1

```text
3797
```

### 样例输入 #2

```text
1 1
1 1
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
10 9999
9 419921892
9 923650333
6 476449815
1 8837775
2 141135534
5 462618481
3 202652735
0 771538044
4 321458589
0 570032864
```

### 样例输出 #3

```text
8437
```

## 提示

### 样例解释 1

本例输入中，$N=316227766$，$M=7$。
$\lfloor 316227766/7 \rfloor = 45175395$，将其对 $10007$ 取余后得到 $3797$，即为最终答案。

### 数据范围

- $1 \le M \le 10^4$
- $1 \le K \le 10^5$
- $c_i$ 为数字 $0,1,2,3,4,5,6,7,8,9$ 中的一个
- $1 \le l_i \le 10^9$
- $c_1 \neq 0$
- $M,K,l_i$ 均为整数。

由 ChatGPT 5 翻译

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：wrz_pussycat296（UID 1918972）
- 发布时间：2026-03-11 22:45
- 点赞：24
- 原文链接：https://www.luogu.com.cn/article/y9lm6lam

## 思路

我们发现 $\lfloor \frac{n}{m}\rfloor$ 有下取整运算不好算，但是可以转化为 $\frac{n}{m}-\frac{n\bmod m}{m}$。

于是我们要先把 $n\bmod 10007$ 和 $n\bmod m$ 算出来。

考虑如何计算。在后面添加 $l$ 个 $c$ 其实就相当于把原来的数乘上 $10^l$ 再加上后面的 $l$ 个 $c$。

考虑分治，对于 $10^l$，可以进行如下运算：如果 $l$ 为奇数，那么 $10^l=10^{l-1}\times 10$，否则为 $10^{l\div 2}\times 10^{l\div 2}$，然后递归下去。

对于 $l$ 个 $c$，可以进行如下运算：如果 $l$ 为奇数，那么答案为 $l-1$ 个 $c$ 乘上 $10$ 再加上 $c$，否则为  $l\div 2$ 个 $c$ 乘上 $10^{l\div 2}$ 再加上 $l\div 2$ 个 $c$，然后同样递归下去。

这样我们就把 $n\bmod 10007$ 和 $n\bmod m$ 都算好了。

之后要计算的就是 $(n\bmod 10007)\times \frac{1}{m}+(n\bmod m)\times \frac{1}{m}$ 对 $10007$ 取模的值。

考虑到这里需要除法，不好算，那么用费马小定理可知原式可以转化为 $(n\bmod 10007)\times m^{10005}+(n\bmod m)\times m^{10005}$ 对 $10007$ 取模的值。

然后我们就完美的解决了这道题了。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
long long r(int a,int p,long long z){
    if(p==1)return a;
    long long n;
    if(p%2==0){
        n=r(a,p/2,z)%z;
        return n*n%z;
    }
    else {
        n=r(a,p-1,z)%z;
        return n*a%z;
    }
}
long long rt(int a,int p,long long z){
    if(p==1)return a;
    long long n;
    if(p%2==0){
        n=rt(a,p/2,z)%z;
        return (n*r(10,p/2,z)+n)%z;
    }
    else{
        n=rt(a,p-1,z)%z;
        return (n*10+a)%z;
    }
}
signed main(){
    int n,m,a,b,c=0,d=0;
    cin>>n>>m;
    int e=r(m,10005,10007);
    for(int i=1;i<=n;i++){
        cin>>a>>b;
        c=(c*r(10,b,10007)+rt(a,b,10007))%10007;
        d=(d*r(10,b,m)+rt(a,b,m))%m;
    }
    int f=(c*e-d*e)%10007;
    if(f<0)f+=10007;
    cout<<f;
}
```

[AC记录](https://atcoder.jp/contests/abc448/submissions/74014735)

---

### 题解 2：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：ywrow（UID 948733）
- 发布时间：2026-03-09 20:31
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/0v18iiph

## 题意大意  

给定游程编码表示的整数 $N$ 和整数 $M$，游标编码即由 $K$ 组 $(c_i, l_i)$ 描述，表示数字 $c_i$ 重复 $l_i$ 次，求 $\left\lfloor \frac{N}{M} \right\rfloor \bmod 10007$。  
由于 $l_i$ 可达 $10^9$，所以无法直接构造 $N$。

## 解题思路

维护 $N \bmod (M \times 10007)$。设 $\text{Mod} = M \times 10007$，则答案为 $\frac{N \bmod \text{Mod}}{M} \bmod 10007$ 。

#### 为什么模数是 $M \times 10007$？

题目要求的是商 $Q = \lfloor N/M \rfloor$ 对 $10007$ 取模的结果。

- 若只对 $M$ 取模，只能得到余数，商的信息完全丢失。
- 若只对 $10007$ 取模，由于中间过程涉及整除，模运算性质不直接适用。

为了方便，我们设 $P = 10007$，我们维护 $R = N \bmod (M \times P)$。
根据带余除法，存在整数 $k$ 使得 $N = k \cdot (M \cdot P) + R$。
两边同时除以 $M$ 并向下取整：
$$ \lfloor \frac{N}{M} \rfloor = k \cdot P + \lfloor \frac{R}{M} \rfloor $$
对上式取模 $P$：
$$ \lfloor \frac{N}{M} \rfloor \bmod P = (k \cdot P + \lfloor \frac{R}{M} \rfloor) \bmod P = \lfloor \frac{R}{M} \rfloor \bmod P $$
因为 $0 \le R < M \times P$，所以 $0 \le \lfloor \frac{R}{M} \rfloor < P$。
这意味着 $\lfloor \frac{R}{M} \rfloor$ 本身就是小于 $P$ 的非负整数，直接等于它模 $P$ 的结果。

**结论**：只要算出 $N \bmod (M \times 10007)$，将其除以 $M$ 取整，即为答案。直接计算需除以 9，但 $M$ 可能含因数 3，导致模逆元不存在。解决方法：

1. 计算 $r = 10^y \bmod (9 \times \text{Mod})$。  
2. 由于 $10^y \equiv 1 \pmod{9}$，$r-1$ 必能被 9 整除，故 $\frac{r-1}{9}$ 为整数。

每段数字 $x$ 重复 $y$ 次的数值可表示为：  
$$
x \times \frac{10^y - 1}{9}
$$

### 状态更新公式  

维护当前余数 $\text{ans}$：  
$$
\text{ans} = (\text{ans} \times r + x \times \frac{r-1}{9}) \bmod \text{Mod}
$$
其中 $r = 10^y \bmod (9 \times \text{Mod})$。

::::success[Code]{open}

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll T,m,ans,Mod;
ll qpow(ll a,ll b,ll mod){
    ll res=1;
    while(b){
        if(b&1)res=res*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return res;
}
int main(){
    cin>>T>>m;
    Mod=m*10007;
    while(T--){
        ll x,y;
        cin>>x>>y;
        ll r=qpow(10,y,Mod*9);
        ans=(ans*r%Mod+x*(r-1)/9)%Mod;
    }
    cout<<(ans/m)%10007;
    return 0;
}
```

::::

---

### 题解 3：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：jokersen（UID 1602807）
- 发布时间：2026-03-11 17:11
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qhk6emud

提供一个主观认为好理解的做法。

除 $m$ 向下取整再模 $p$ 和模 $m\times p$ 再除 $m$ 显然等价，只需要求 $N \bmod (m\times p)$ 即可。

不难发现在 $N$ 后面加一个数 $c$ 等价于将 $N$ 变为 $10N+c$。

注意到：

$$
\begin{bmatrix}
10&c\\
0&1
\end{bmatrix}
\times
\begin{bmatrix}
N\\
1
\end{bmatrix}
=
\begin{bmatrix}
10N+c\\
1
\end{bmatrix}
$$

矩阵快速幂，做完了。

:::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,P;
struct Mat{
	int a[2][2];
	Mat(){clear();}
	void set(){a[0][0]=a[1][1]=1;}
	void clear(){memset(a,0,sizeof a);}
}x,ans;
Mat operator*(Mat x,Mat y){
	Mat res;res.clear();
	for(int i=0;i<2;i++)
		for(int j=0;j<2;j++)
			for(int k=0;k<2;k++)
				res.a[i][j]=(res.a[i][j]+1ll*x.a[i][k]*y.a[k][j])%P;
	return res;
}
Mat qpow(Mat x,int y){
	Mat res;res.set();
	while(y){
		if(y&1) res=res*x;
		x=x*x,y>>=1;
	}
	return res;
}
int main(){
	ans.a[1][0]=1;
	scanf("%d%d",&n,&m),P=m*10007;
	for(int c,l;n--;)
		scanf("%d%d",&c,&l),
		x.a[0][0]=10,x.a[0][1]=c,
		x.a[1][0]=0,x.a[1][1]=1,
		ans=qpow(x,l)*ans;
	printf("%d\n",ans.a[0][0]/m);
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：Zilljy258（UID 547725）
- 发布时间：2026-03-10 17:02
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/02supi06

模拟长除法加倍增优化。

题目要求 ${N \over M} \bmod 10007$，其中 $N$ 所包含的数字段数 $K \leq 10^5$ 且 $M \leq 10^4$，很容易联想到用高精度除法的思想解决问题，从左到右处理 $N$，快速处理每一整段，即模拟长除法。

由于每一段答案受到前面的余数影响，我们需要维护当前余数 $r$ 和当前商 $q$ 对 $10007$ 的模。对于每一段数字 $d$ 和长度 $L$，从当前 $r$ 开始，连续处理 $L$ 个 $d$，得到新的余数 $r_2$ 以及商对 $10007$ 的模 $ans_2$。然后将 $ans_2$ 拼接到 $ans$ 后面：

$
ans = (ans \times 10^L + ans_2) \bmod 10007
$

最后更新 $r = r_2$。

接下来讲如何快速计算从某个余数 $r$ 开始连续处理 $L$ 个相同数字 $d$ 的结果。由于 $M$ 较小，但是每一段连续相同数字最长为 $10^9$，直接维护显然不可以，所以可以考虑使用倍增来优化空间。我们可以预处理出对于每个数字 $d$，从每个可能的余数 $r$ 开始，连续处理 $2^k$ 个 $d$ 后的结果。前面我们提到过，结果需要维护两个值：新余数以及商。

对于 $k=0$，$r = ( r \times 10 + d ) \bmod M$，$q = {( r \times 10 + d) \over M} \bmod 10007$。

对于 $k>0$，第 $2^k$ 步从两个 $2^{k-1}$ 步转移：先得到 $(r_{mid}, val_1)$，再从 $r_{mid}$ 得到 $(r, val_2)$，则合并后的商为 $(val_1 \times 10^{2^{k-1}} + val_2) \bmod 10007$，其中 $10^{2^{k-1}}$ 可以通过快速幂计算。

以下是代码。

```cpp
#include<iostream>
#include<cstdio>
#define mod 10007

using namespace std;

const int K=1e5+10;
const int M=1e4+10;

int ks,m;
int c[K];
long long l[K]; 

struct Ftime{
	long long r;
	long long as;
}f[K][10][32];

long long ksm(long long a,long long b){
	long long ans=1;
	while(b){
		if(b&1) ans=(ans*a)%mod;
		a=(a*a)%mod;
		b>>=1;
	}
	return ans;
}

void init(){
	long long as1,r1;
	
	for(int d=0;d<10;++d){
		
		for(int r=0;r<m;++r){
			f[r][d][0].as=((long long)(r*10ll+d)/m)%mod;
			f[r][d][0].r=(r*10ll+d)%m;
		}
		
		for(int k=1;k<31;++k){
			for(int r=0;r<m;++r){
				as1=f[r][d][k-1].as;
				r1=f[r][d][k-1].r;
				f[r][d][k].as=(as1*ksm(10,(1ll<<k-1))%mod+f[r1][d][k-1].as)%mod;
				f[r][d][k].r=f[r1][d][k-1].r;
			}
		}
	}
	
	return ;
}

int main(){
	
	scanf("%d%d",&ks,&m);
	
	for(int i=1;i<=ks;++i){
		scanf("%d%lld",&c[i],&l[i]);
	}
	
	init();
	
	long long ans=0;
	long long ansr=0;
	
	for(int i=1;i<=ks;++i){
		for(int k=30;k>=0;--k){
			if((1ll<<k)<=l[i]){
				l[i]-=(1<<k);
				ans=(ans*ksm(10,1ll<<k)%mod+f[ansr][c[i]][k].as)%mod;
				ansr=f[ansr][c[i]][k].r;
			}
		}
	}
	
	printf("%lld",ans);
	
	return 0;
}
```


时间复杂度 $\mathcal{O}((M \times 10 \times log_2 L) + K \times log_2 L)$，空间复杂度 $\mathcal{O}(M \times 10 \times log_2 L)$，可以通过此题。

---

### 题解 5：AT_abc448_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-03-08 21:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mhh9qfy8

我不会同余，我不会快速幂。

E 好难。

---

首先有一个并不显而易见的结论：`((n*k)%(m*k))/k` 的值与 $\lfloor n \rfloor \pmod m$ 相同（其中 $n,m,k$ 均为正整数）。

诶那就好办了啊，题目要求的是 $\lfloor \frac{n}{m} \rfloor \pmod {10007}$，利用上面那个结论我们知道所求其实就是 `(n%(10007*m))/m`。于是我们只需要求出 $n$ 对 $10007m$ 取模的值，就一切都好办了！

根据题目给出 $n$ 的编码方式，我们可以将整个 $n$ 分成 $k$ 个数字的和，每个数值分别是 $\underbrace{c c \dots c}_{l} \times 10^{ \text{Suf-digit} } \pmod {10007m}$。显然我们只需要对于一个 $x$ 能快速求出 $10^x$ 或 $x$ 个 $1$ 在模 $10007m$ 运算下的值即可。

我们可以用类似倍增的方式求解：令 $f_x$ 表示 $10^{(2^x)} \pmod {10007m}$，$g_x$ 表示 $\underbrace{1 1 \dots 1}_{2^x} \pmod {10007m}$。$f$ 和 $g$ 预处理出来后，就只需要 $O(\log x)$ 的时间复杂度即可求出 $10^x \pmod {10007m}$ 或 $\underbrace{1 1 \dots 1}_{x} \pmod {10007m}$！

有了这些就足够做完这道题啦 qwq 记得取模哦！

::::success[[submission](https://atcoder.jp/contests/abc448/submissions/73948286) & code]{open}

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
using namespace std;
const int N = 1e5+5;
struct Num{LL c,l;}a[N];
LL m,n,MOD,s0,Resn;
LL p10[N],p11[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void Init(){
    p10[0]=10,p11[0]=1;
    for(int i=1;i<=60;i++)
        p10[i]=p10[i-1]*p10[i-1]%MOD,
        p11[i]=(p11[i-1]*p10[i-1]+p11[i-1])%MOD;
    return;
}
LL sol_10(LL len){
    LL res=1;
    for(int i=0;i<=60;i++)
        if((len>>i)&1)res=res*p10[i]%MOD;
    return res;
}
LL sol_11(LL len){
    LL res=0;
    for(int i=0;i<=60;i++)
        if((len>>i)&1)res=(res*p10[i]+p11[i])%MOD;
    return res;
}
int main(){
    n=read(),m=read();
    MOD=m*10007;Init();
    for(int i=1;i<=n;i++)
        a[i].c=read(),a[i].l=read();
    for(int i=n;i>=1;s0+=a[i].l,i--){
        LL add=sol_11(a[i].l)*a[i].c%MOD;
        add=add*sol_10(s0)%MOD;
        Resn=(Resn+add)%MOD;
    }cout<<Resn/m<<"\n";
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 6：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：wyh120715（UID 1199409）
- 发布时间：2026-03-13 21:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gwisdqi7

[题目传送门（AtCoder）](https://atcoder.jp/contests/abc448/tasks/abc448_e)

[题目传送门（Luogu）](https://www.luogu.com.cn/problem/AT_abc448_e)

## 思路

题目中让我们求 $\left\lfloor\frac{N}{M}\right\rfloor$ 的值。我们不妨把它转化成下面这个式子：

$$\left\lfloor\frac{N}{M}\right\rfloor = \frac{N - N \bmod M}{M}$$

其中除法可以用逆元解决，求 $N \bmod 10007$ 也很简单，我们成功将问题转化成了求 $(N \bmod M) \bmod 10007$。

但是不幸的是，本题 $N$ 特大（$1 \le N < 10^{10^{14} + 1}$），常规方法肯定不可行。

假设我们正在将 $l_i$ 个 $c_i$ 插入到之前的 $N$ 中，令 $r$ 的值为当前 $N \bmod M$ 的值，可得：

$$r := (r \times 10^{l_i} + \underbrace{\overline{c_ic_ic_i\dots c_i} }_{l_i \text{ 个 } c_i}) \bmod M$$

问题又被转化成了求 $\underbrace{\overline{c_ic_ic_i\dots c_i}}_{l_i \text{ 个 } c_i} \bmod M$ 的值。而这个式子又可以被转化为 $\displaystyle(\frac{10^{l_i} - 1}{9} \times c_i) \bmod M$。

对于 $10^{l_i}$ 我们可以用快速幂轻松地计算。但问题是，由于 $9$ 和 $M$ 不一定互质，所以我们没办法使用逆元。

~~怎么办呢？？？使用 Python！~~

我们仔细想一想，$9$ 的倍数模一个 $9$ 的倍数，得到的答案也一定是 $9$ 的倍数，我们可以让 $\displaystyle\frac{10^{l_i} - 1}{9} \times c_i$ 模 $9 \times M$，因为得到的数一定是 $9$ 的倍数，所以直接除以 $9$ 即可得到 $\displaystyle(\frac{10^{l_i} - 1}{9} \times c_i) \bmod M$。规避了逆元的计算。

细节看代码。

## 代码

[AC 记录](https://atcoder.jp/contests/abc448/submissions/74055940)

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 1e5 + 5, MOD = 10007;
int c[N], l[N];
void exgcd(long long a, long long b, long long &x, long long &y)
{
    if(b == 0)
    {
        x = 1;
        y = 0;
    }else{
        exgcd(b, a % b, x, y);
        long long t = x - (a / b) * y;
        x = y;
        y = t;
    }
}
long long inv(long long n, long long mod)
{
    long long x = 0, y = 0;
    exgcd(n, mod, x, y);
    return (x % mod + mod) % mod;
}
long long quickPow(long long a, long long b, long long mod)
{
    long long result = 1;
    a = a % mod;
    while(b > 0)
    {
        if(b & 1)result = (result * a) % mod;
        a = (a * a) % mod;
        b >>= 1;
    }
    return result;
}
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int k, m;
    cin >> k >> m;
    long long n = 0, r = 0;
    for(int i = 1; i <= k; i++)
    {
        cin >> c[i] >> l[i];
        n = ((n * quickPow(10, l[i], MOD)) % MOD + (quickPow(10, l[i], MOD) - 1 + MOD) * inv(9, MOD) * c[i] % MOD) % MOD;
        r = ((r * quickPow(10, l[i], m)) % m + ((quickPow(10, l[i], 9 * m) - 1 + 9 * m) % (9 * m) / 9) * c[i] % m) % m;
    }
    cout << (n - r % MOD + MOD) * inv(m, MOD) % MOD;
    return 0;
}
```

---

### 题解 7：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：recloud（UID 1268457）
- 发布时间：2026-03-13 11:18
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/72rrxfay

## 题意：

给你 $n$ 和 $m$。

求 $\lfloor\frac{n}{m}\rfloor \mod 10007$。

由于 $n$ 很大，将使用 $K$ 组数字 $c_i$ 和整数 $l_i$ 组成的对序列表示。

还原方法就是按照顺序每次在后面加入 $l_i$ 个 $c_i$。

## 做法：

这个取模性质非常好，我们直接把取模放进去，就会有式子：

$\lfloor\frac{n \mod 10007}{m \mod 10007}\rfloor\mod10007$

下取整非常烦，我们考虑拆开。

$\lfloor\frac{n}{m}\rfloor=\frac{n-(n\mod m)}{m}$。

直接把下面的 $m\mod10007$ 用逆元解掉。

对于 $n$，考虑每次加入一对 $c_i$ 和 $l_i$ 前都要取模，那么直接维护在一个小于模数的数后面加入 $l$ 个数字 $c$ 后接着取模的值，倍增预处理即可。

复杂度 $O(k\log l)$。

## 代码：

```
/*
雲璃猫猫が好きです
すべての生命よ,歌のように輝いています
截剣式、斬、断、破です!
*/
#include<bits/stdc++.h>
#include<bits/extc++.h>
#define int long long
#define INF 1e18
#define lb long double
#define ls (id<<1)
#define rs (id<<1|1)
#define rep(i,l,r,k) for(int i=(l);i<=(r);i+=(k))
#define dep(i,r,l,k) for(int i=(r);i>=(l);i-=(k))
#define tep(ch,cr) for(auto ch:cr)
#define mk make_pair
#define me(a,b) memset(a,b,sizeof(a))
#define pb push_back
#define pr putchar
#define fi first
#define se second
#define wl while
#define max(a,b)((a)>(b)?(a):(b))
#define min(a,b)((a)<(b)?(a):(b))
#define debug puts("____________________________________________________________________________")
#define ce continue
#define bk break
#define sr sort
#define re return
#define vd void()
using namespace std;
random_device rd;
unsigned int seed=rd();
mt19937 Rand(seed);
typedef pair<int,int> pii;
const int M=35,N=10,mod=1e4+7;
__gnu_pbds::gp_hash_table<string,int>ml;
inline int read(){int sum=0,k=1;char c=getchar();
	while(c>'9'||c<'0'){if(c=='-')k=-1;c=getchar();
	}while(c>='0'&&c<='9'){sum=sum*10+c-48;c=getchar();
	}return sum*k;
}inline void wr(int x){if(x<0) putchar('-'),x=-x;
	if(x>9) wr(x/10);return void(putchar(x%10+'0'));}

int k,m,r1,r2;
//r1:n
//r2:n%m
int np[mod+1][N][M],nm[mod+1][N][M];
inline int qp(int x,int y,int md,int res=1){
	wl(y){
		if(y&1) res=res*x%md;
		x=x*x%md;y>>=1;
	}re res;
}
inline void init(void){
//处理加入2^0=1个数
	rep(i,0,mod-1,1) rep(j,0,9,1){
		np[i][j][0]=(i*10+j)%mod;
		nm[i][j][0]=(i*10+j)%m;
	}
//基础倍增
	rep(k,1,29,1) rep(i,0,mod,1) rep(j,0,9,1)
		np[i][j][k]=np[np[i][j][k-1]][j][k-1],
		nm[i][j][k]=nm[nm[i][j][k-1]][j][k-1];
}
inline void work(void){
	k=read(),m=read();
	init();
	wl(k--){
		int c=read(),l=read();
		dep(i,29,0,1) if(l>=(1<<i)){
			r1=np[r1][c][i];
			r2=nm[r2][c][i];
			l-=(1<<i);
		}
	}
	wr((r1-r2+mod)%mod*(qp(m,mod-2,mod))%mod),pr(10);
	re vd;
}
inline void test(int x){int T=x;wl(T--) work();}

signed main(){
	test(1);
	return 0;
}
/*

*/
```

---

### 题解 8：题解：AT_abc448_e [ABC448E] Simple Division 小清新除法

- 作者：hlw7902（UID 970712）
- 发布时间：2026-03-09 21:30
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/y9kq2y95

较有思考量的一道 E 题。这里提供一种矩阵加速做法。
### 0x00 前置知识
[矩阵快速幂](https://www.luogu.com.cn/problem/P3390)。
### 0x01 题目简述
给定整数 $N$ 和 $M$，求 $\lfloor N/M \rfloor \operatorname{mod}10007$。  
$N$ 由以下方法构成：对于 $i=1,2,\dots,K$，将 $l_i$ 个数位 $c_i$ 加到 $N$ 末尾。
### 0x02 分析与思路


显然，我们**从低位往高位**跑，依次将 $l_i$ 个 $d_i$ 加入数 $N$ 中。但有 $l_i\leq10^9$，且 $K\leq10^5$，想要一个一个加是不可能的。

设当前已经添加了 $dg$ **位**数字，$\operatorname{F}(d,j)$ 表示所有位上数字均为 $d$ 的 $j$ 位数。

对于快速获取 $\operatorname{F}(d,j)$，我们可以尝试使用**矩阵加速**来优化。设初始矩阵
$A=\begin{pmatrix}0&d\end{pmatrix}$，转移矩阵 $B=\begin{pmatrix}10&0\\1&1\end{pmatrix}$，则最终矩阵 $C=A\times B^j$。可知我们所需的 $\operatorname{F}(d,j)=C_{1,1}$。

所以每段相同数字的和 $sum_i$ 为 $\operatorname{F}(c_i,dg+l_i)-\operatorname{F}(c_i,dg)$。则 $N=\sum_{i=1}^n sum_i$。

因为我们只关心 $\lfloor N/M \rfloor$ 对 $10007$ 的模数，所以在矩阵快速幂中，将模数设为 $10007M$ 即可。

时间复杂度约为对数级别。虽然常数较大，但仍能通过。

附上 AC Code。
### 0x03 AC Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+10;
int m,k,len[N],d[N],mod;
struct mat{
	int a[3][3];
	mat(){
		memset(a,0,sizeof a);
	}
}bs;
mat operator *(const mat &x,const mat &y){
	mat z;
	for(int i=1;i<=2;i++){
		for(int j=1;j<=2;j++){
			for(int k=1;k<=2;k++){
				z.a[i][j]=(z.a[i][j]+x.a[i][k]*y.a[k][j])%mod;
			}
		}
	}
	return z;
}
mat quiq(mat ori,int x){//矩阵快速幂 
	mat tmp=bs;
	while(x){
		if(x&1)ori=ori*tmp;
		tmp=tmp*tmp;
		x>>=1;
	}
	return ori;
}
signed main(){
	bs.a[1][1]=10,bs.a[2][1]=bs.a[2][2]=1;//转移矩阵初始化 
	cin>>k>>m;
	mod=10007*m;//跑快速幂的时候用的模数 
	for(int i=1;i<=k;i++){
		cin>>d[i]>>len[i];	
	}
	int dg=0,res=0;
	for(int i=k;i>=1;i--){
		mat ori;ori.a[1][2]=d[i];//初始矩阵 
		int bk=quiq(ori,dg).a[1][1],fr=quiq(ori,dg+len[i]).a[1][1];
		res=(res+((fr-bk)%mod+mod)%mod)%mod;
		dg+=len[i];
	}
	cout<<res/m;
	return 0;
}
```

---

### 题解 9：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-03-14 08:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3dvp4ml5

### 思路
题目要求 $\lfloor \frac{N}{M} \rfloor \bmod 10007$。
利用恒等式：
$$ \left\lfloor \frac{N}{M} \right\rfloor \bmod P = \left\lfloor \frac{N \bmod (M \times P)}{M} \right\rfloor $$
其中 $P=10007$。

### 做法
1. 令模数 $MOD = M \times 10007$。
2. 由于 $N$ 长度极大，不能直接展开。需分段计算 $N \bmod MOD$。
3. 对于每一段数字 $c$ 重复 $l$ 次，其值为 $\underbrace{cc\dots c}_{l} = c \times \sum_{i=0}^{l-1} 10^i$。使用 **递归分治**（类似快速幂）计算该段的值 `rep(c, l, MOD)`。
4. 最终答案为：总余数除以 $M$。

---

### 题解 10：AT_abc448_e Simple Division 题解

- 作者：Mr_RedStone（UID 766436）
- 发布时间：2026-03-09 13:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oz1b02p7

### [题目传送门](https://atcoder.jp/contests/abc448/tasks/abc448_e)

## 思路

记录一下赛时思路（~~显然想麻烦了~~）。以下文段中令 $p=10007$。

显然 $N$ 是一个超级大数，考虑存其模 $p$ 意义下的值。转化这个向 $N$ 后面添加 $l_i$ 个 $c_i$ 的操作：

$$
N\leftarrow 10^{l_i}\cdot N+c_i\cdot F(l_i) \pmod p
$$

其中 $F(l_i)$ 用于生成一个长度为 $l_i$ 的所有数位为 $1$ 的数字，例如 $F(5)=11111$。显然 $F(x)=10\cdot F(x-1)+1$，由于 $1 \le l_i \le 10^9$，使用**矩阵乘法**快速处理 $F(x)$。

接下来处理 $\lfloor\frac{N}{M}\rfloor \pmod p$。容易发现其**不等于** $N\cdot M^{-1}\pmod p$。考虑推式子，设 $N=k\cdot M+r,0\le r <M$：

$$
\lfloor\frac{N}{M}\rfloor \equiv (N-r)\cdot M^{-1}\pmod p
$$

因此维护一个模 $p$ 意义下的 $N$ 和一个模 $m$ 意义下的 $N$（即 $r$），再使用费马小定理计算出 $M$ 模 $p$ 意义下的逆元 $M^{-1}=M^{p-2}$ 即可。

## 代码

### [AC 记录](https://atcoder.jp/contests/abc448/submissions/73928125)

```cpp
#include<bits/stdc++.h>
using namespace std;
const int mod=10007;
int nm,np,m,k;
struct Matrix{
	int v[2][2],mod;
	Matrix(){
		memset(v,0,sizeof(v));
	}
	friend Matrix operator *(const Matrix& a,const Matrix& b){
		Matrix c;
		c.mod=a.mod;
		for(int i=0;i<2;i++){
			for(int j=0;j<2;j++){
				for(int k=0;k<2;k++){
					c.v[i][j]+=a.v[i][k]*b.v[k][j]%c.mod;
					c.v[i][j]%=c.mod;
				}
			}
		}
		return c;
	}
};
int fpow(int a,int b,int mod){
	int ret=1;
	while(b){
		if(b&1) ret=ret*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return ret;
}
Matrix fpow(Matrix a,int b){
	Matrix ret=a;
	b--;
	while(b){
		if(b&1) ret=ret*a;
		a=a*a;
		b>>=1;
	}
	return ret;
}
int main(){
	scanf("%d %d",&k,&m);
	Matrix Fm,bm,Fp,bp;
	Fm.v[1][0]=1;
	Fm.mod=m;
	bm.v[0][0]=10;
	bm.v[0][1]=bm.v[1][1]=1;
	bm.mod=m;
	Fp=Fm,Fp.mod=mod;
	bp=bm,bp.mod=mod;
	for(int i=1;i<=k;i++){
		int l,c;
		scanf("%d %d",&c,&l);
		nm=nm*fpow(10,l,m)%m;
		nm=(nm+c*(fpow(bm,l)*Fm).v[0][0]%m)%m;
		np=np*fpow(10,l,mod)%mod;
		np=(np+c*(fpow(bp,l)*Fp).v[0][0]%mod)%mod;
	}
	m=fpow(m,mod-2,mod);
	printf("%d",(np+mod-nm%mod)%mod*m%mod);
	return 0;
}

```

---

### 题解 11：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：CommandSR（UID 844860）
- 发布时间：2026-03-11 20:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oe38mvzx

## Solution

$\lfloor\frac{N}{M}\rfloor = \frac{N-N\bmod M}{M}$，考虑怎么快速算这个 $N\bmod M$。

因为值域较大所以不好直接算，可以设 $P=10007M$，在 $\bmod P$ 意义下计算 $N$。

每次在后面接 $l$ 个 $c$，相当于 $N\leftarrow N\times 10^l+x$，$x$ 是 $l$ 个 $c$ 拼一起，也就是 $\frac{c}{9}(10^l-1)$，只需快速幂计算 $10$ 的幂即可。

## Code

```cpp
// Code By CommandSR (uid 844860)
#include <bits/stdc++.h>
#define int long long
#define db double
#define pc putchar
#define pb push_back
#define pii pair<int,int>
#define mkp make_pair
#define sz(x) ((int)x.size())
#define dout cerr
#define F(i,a,b) for (int i=(a);i<=(b);++i)
#define D(i,a,b) for (int i=(a);i>=(b);--i)
#define TM cerr<<fabs(&Med-&Mbe)/1048576.0<<"MB "<<1.0*clock()/CLOCKS_PER_SEC*1000<<"ms\n";
#define FIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
using namespace std;
bool Mbe;
void ckmax(int &x,int y) {if(y>x)x=y;}
void ckmin(int &x,int y) {if(y<x)x=y;}
void rd(int &x) {x=0;bool f=0;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-')f=1;ch=getchar();}while(ch>='0'&&ch<='9')x=(x<<1)+(x<<3)+(ch^48),ch=getchar();if(f)x=~x+1;}
void wr(int x) {if(x<0)pc('-'),x=~x+1;if(x>9)wr(x/10);pc(x%10+'0');}
int qpow(int x, int k, int mod) {
	int res = 1;
	while (k) {
		if (k & 1) res = res * x % mod;
		x = x * x % mod, k >>= 1;
	}
	return res;
}
#define fi first
#define se second
int k, m;
vector<pii> ops;
void sol() {
	cin >> k >> m;
	F(i, 1, k) {
		int c, l; cin >> c >> l;
		ops.pb({c, l});
	}
	int mt = m * 10007;
	int cur = 0, sum = 0;
	D(i, k-1, 0) {
		int c = ops[i].fi, l = ops[i].se;
		int p10 = qpow(10, l, 9*mt);
		int tmp = c * ((p10-1) / 9 % mt) % mt * qpow(10, sum, mt) % mt;
		(cur += tmp) %= mt;
		sum += l;
	}
	int ans = (cur - cur % m) / m % 10007;
	cout << ans << '\n';
}
bool Med;
signed main() {
	FIO
	int T = 1; 
	F(_, 1, T) sol();
//	TM
	return 0;
}
```

---

### 题解 12：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：chenlc（UID 1610733）
- 发布时间：2026-03-11 17:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g7mpeuuj

## 思路
首先暴力肯定是不行的，因为 $N$ 高达 $10^{14}$，暴力会超时。

---

先把要求的进行转换：

我们要求的是：$\lfloor N \div M \rfloor \pmod{10007}$。

令 $N = qM + r$，则 $\lfloor N \div M \rfloor = q$。

那么，现在求的就变成了 $q \pmod{10007}$。

由于 $N \equiv qM + r \pmod{10007 \times M}$。

如果我们能计算出 $N \pmod{10007 \times M}$，假设它为 $x$，那么就可以发现 $x = (q \pmod{10007}) \times M + r$。

这样，答案 $q$ 就等于 $x \div m \pmod{10007}$。

---

得出这个结论之后，就很好做了。方法很多，我用的是分治。

对于每一段数字 $c_i$ 重复 $l_i$ 次：$c_i \times \underbrace{11\dots1}_{l_i \text{个}}$。

所以我们可以先分治计算 $l_i$ 个 $1$，具体如下：
- 若 $n$ 为偶数：$f(n) = f(n \div 2) \times (10^{n \div 2} + 1)$
- 若 $n$ 为奇数：$f(n) = f(n-1) \times 10 + 1$

最后再把计算结果拼接即可。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
long long mod;
long long k, m;
long long c[100005];
long long l[100005];
long long power(long long num){
	long long res = 1;
	long long base = 10;
	while(num > 0){
		if(num % 2 == 1){
			res = res * base % mod;
		}
		base = base * base % mod;
		num /= 2;
	}
	return res;
}
long long f(long long siz){ // 计算 111...1 % mod
	if(siz <= 0){
		return 0;
	}
	if(siz == 1){
		return 1;
	}
	
	if(siz % 2 == 0){
		long long val = f(siz / 2);
		long long p = power(siz / 2);
		return val * (p + 1) % mod; 
	}
	else{
		return (f(siz - 1) * 10 + 1) % mod;
	}
}
int main(){
	cin >> k >> m;
	for(long long i = 1; i <= k; i++){
		cin >> c[i] >> l[i];
	}
	mod = 10007 * m;
	long long mul = 0;
	for(long long i = 1; i <= k; i++){
		long long noww = f(l[i]) * c[i] % mod;
		long long p = power(l[i]);
		mul = ((mul * p) % mod + noww) % mod;
	}
	cout << (mul / m) % 10007 << '\n';
}
```

---

### 题解 13：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：IcyDragon（UID 1178907）
- 发布时间：2026-03-11 12:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0jx64zur

## 思路

我们可以发现 $N = q_1 M + r_1$（$q_1$ 是商，$r_1$ 是余数），然后我们要求的答案就变成了 $q_1 \operatorname{mod} 10007$。

再变一变：$N = q_2 \times M \times 10007 + r_2$（$q_2$ 是商，$r_2$ 是余数）

两边除以 $M$：$\frac{N}{M} = q_2 \times 10007 + \frac{r_2}{M}$。

然后，我们就得到了非常重要的结论：

$$
\lfloor \frac{N}{M} \rfloor = \lfloor \frac{r_2}{M} \rfloor
$$

（就是 $N$ 除以 $10007M$ 的余数除以 $M$ 下取整即为答案）

然后，问题就来到了如何求出 $N$。

假设我们原来已有一个 $N$，现在要往后面拼接 $l$ 个 $c$，那么显然，$N' = n \times 10^l + \underbrace{111...1}_{l\ \text{个}\ 1} \times c$。

计算 $10^l$ 次方可以用快速幂解决，那么 $\underbrace{111...1}_{l\ \text{个}\ 1}$ 该如何求呢？

我们设 $p_i = \underbrace{111...1}_{2^i\ \text{个}\ 1}$，$p_0 = 1$（显然）。

然后，$p_i = p_{i-1}\times 10^{2^{i-1}}+p_{i-1}$，这样，在后面求答案时，就可以倍增求了。

**注意取模，开 `long long`！！！**

## 代码

[记录](https://atcoder.jp/contests/abc448/submissions/73948458)

```cpp
#include<iostream>
#include<cctype>
using namespace std;

__int128 mod = 10007;

__int128 _p[110],_p1[110];

template <typename Type>
Type read(){
	Type s=0,f=1;
	int c = getchar();
	for(; !isdigit(c); c = getchar()){
		if(c == '-'){
			f = -1;
		}
	}
	for(; isdigit(c); c = getchar()){
		s = s*10+c-'0';
	}
	return s * f;
}
template<typename Type>
void write(Type i){
	if(i < 0){
		putchar('-');
		i = -i;
	}
	if(i > 9){
		write(i/10);
	}
	putchar((i%10)+'0');
}
template<typename Type>
Type qpow(Type a,Type b,Type mod = mod){
	Type s = 1;
	while(b){
		if(b & 1){
			s = s*a%mod;
		}
		a = a*a%mod;
		b >>= 1;
	}
	return s;
}
void init_q1(__int128 mod = mod){
	_p[0] = 10;
	_p1[0] = 1;
	for(int i = 1; i <= 30; i++){
		_p[i] = _p[i-1]*_p[i-1]%mod;
		_p1[i] = _p1[i-1]*(_p[i-1]+1)%mod;
	}
}
__int128 q1(int p,__int128 mod = mod){
	__int128 s = 0;
	for(int i = 0; i <= 30; i++){
		if(p>>i & 1){
			s = (s*_p[i]+_p1[i])%mod;
		}
	}
	return s;
}

int main(){
	int k,c,l;
	__int128 m,ans = 0;
	k = read<int>();m = read<__int128>();
	mod *= m;
	init_q1();
	while(k--){
		c = read<int>();l = read<int>();
		ans = (ans*qpow<__int128>(10,l)%mod+c*q1(l)%mod)%mod;
	}
	write(ans/m);
	return 0;
}
```

---

### 题解 14：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：Rnfmabj（UID 93707）
- 发布时间：2026-03-12 13:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vzwvvw2m

唐了。居然一直在想倍增，实际上写两个快速幂即可。

将整数 $X$ 改写成 $X=K·M+Y$ 的形式，用 `std::pair` 维护 $(K,Y)$。

这样一来我们就会写这种形式下的两个数相乘和两个数相加了。

我们现在需要支持乘上 $10^L$ 和加上一个 $ccc...c$，考虑怎么算这两个东西。 

对于 $10^L$，我们可以写一个以 $10$ 为底的快速幂，反正我们会乘法了，思路略。

对于 $ccc...c$，我们继续试图使用快速幂处理，先把他变成 $c·111...1$，发现让一个数 $X$ 后面接 $L$ 个 $1$ 只需要先让 $X$ 乘上 $10^L$ 再加上 $L$ 个 $1$ 就好，这是废话，但有了这句话我们就可以用快速幂拼出任意长度的 $111...1$ 了。

计算 $ccc...c$ 的过程里涉及到了计算 $L$ 为 $2$ 的整次幂时的 $10^L$，直接套第一个快速幂最后的复杂度就是 $O(K\log^2L)$ 的，能过。把这些整次幂的结果存起来就能压到 $O(K\log L)$。

```cpp
using ll = long long;
using pll = pair<ll, ll>;
const ll mod=10007,maxn=10005;
ll n,m;
pll mul(pll x,pll y){
	pll res(0,0);
	res.fi=x.fi*y.fi*m+x.se*y.fi+x.fi*y.se;
	res.se=x.se*y.se%m;
	res.fi+=x.se*y.se/m;
	res.fi%=mod;
	return res;
}
pll add(pll x,pll y){
	pll res(x.fi+y.fi,x.se+y.se);
	res.fi+=res.se/m;
	res.fi%=mod;
	res.se%=m;
	return res;
}
pll ksm1(ll k){
	pll res;
	res.fi=1/m,res.se=1%m;
	pll x;
	x.fi=10/m,x.se=10%m;
	while(k){
		if(k&1)res=mul(res,x);
		x=mul(x,x);
		k>>=1;
	}
	return res;
}

pll lst[50];

pll ksm2(ll k){
	pll res(0,0);
	pll x;
	x.fi=1/m,x.se=1%m;
	ll cur=0;
	while(k){
		if(k&1){
			res=mul(res,lst[cur]);
			res=add(res,x);
		}
		pll pre=x;
		x=mul(x,lst[cur]);
		x=add(x,pre);
		cur++;
		k>>=1;
	}
	return res;
}

void solve(){
	cin>>n>>m;
	pll x(0,0);
	rep(i,0,31){
		lst[i]=ksm1(1ll<<i);
	}
	rep(i,1,n){
		ll c,l;
		cin>>c>>l;
		x=mul(x,ksm1(l));
		pll cur(c/m,c%m);
		cur=mul(cur,ksm2(l));
		x=add(x,cur);
	}
	cout<<x.fi<<endl;
	return ;
}
```

有没有 $O(K)$ 的做法呢？

有的兄弟有的，使用[光速幂](https://www.cnblogs.com/rnfmabj/p/loj162.html)可以通过根号时间预处理的方式做到固定底数的 $O(1)$ 快速幂。再写一下就能百尺竿头更进一步，总时间复杂度 $O({\sqrt L}+K)$。

```cpp
using ll = long long;
using pll = pair<ll, ll>;
const ll mod=10007,maxn=32005,block=32000;
ll n,m;
pll mul(pll x,pll y){
	pll res(0,0);
	res.fi=x.fi*y.fi*m+x.se*y.fi+x.fi*y.se;
	res.se=x.se*y.se%m;
	res.fi+=x.se*y.se/m;
	res.fi%=mod;
	return res;
}
pll add(pll x,pll y){
	pll res(x.fi+y.fi,x.se+y.se);
	res.fi+=res.se/m;
	res.fi%=mod;
	res.se%=m;
	return res;
}

pll A[maxn],B[maxn],C[maxn],D[maxn];

pll ksm1(ll k){
	return mul(B[k/block],A[k%block]);
}

pll ksm2(ll k){
	return add(mul(D[k/block],ksm1(k%block)),C[k%block]);
}

void solve(){
	cin>>n>>m;
	pll x(0,0);
	
	A[0].fi=1/m,A[0].se=1%m;
	B[0]=A[0];
	A[1].fi=10/m,A[1].se=10%m;
	rep(i,2,block)A[i]=mul(A[i-1],A[1]);
	B[1]=A[block];
	rep(i,2,block)B[i]=mul(B[i-1],B[1]);
	C[1]=A[0];
	rep(i,2,block){
		C[i]=mul(C[i-1],A[1]);
		C[i]=add(C[i],C[1]);
	}
	D[1]=C[block];
	rep(i,2,block){
		D[i]=mul(D[i-1],A[block]);
		D[i]=add(D[i],D[1]);
	}
	
	rep(i,1,n){
		ll c,l;
		cin>>c>>l;
		x=mul(x,ksm1(l));
		pll cur(c/m,c%m);
		cur=mul(cur,ksm2(l));
		x=add(x,cur);
	}
	cout<<x.fi<<endl;
	return ;
}
```

实测 $O(K\log^2L)$ 写法 494ms，$O(K\log L)$ 写法 67ms，$O(\sqrt L+K)$ 写法 16ms。

---

### 题解 15：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：xiao7_Mr_10_（UID 961149）
- 发布时间：2026-03-11 14:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hwromhv1

模数很小，依据取模的状态设计倍增加速。

可以对 $0$ 到 $9$ 每个数位都开一个 st 表，这里对于一个倍增表设 $f_{i,j}$ 表示余数 $i$ 跳跃 $2^j$ 次后的余数，设 $g_{i,j}$ 表示余数 $i$ 跳跃 $2^j$ 所得到的答案。

转移是平凡的，初始化枚举状态填表，转移时按照正常倍增递推从 $j-1$ 转移，查询答案依据倍增信息跳表，注意需要乘上跳了 $2^x$ 次的系数，即 $10^{2^x}$。

时间复杂度 $O(n d \log V)$，其中 $d=10$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int mod=1e4+7,N=1e5+5;
struct Point{
	int x,y;
}a[N];
int n,m,pow2[N],st[10][10005][32],maxn=31,st1[10][10005][32];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin >> n >> m;pow2[0]=10;
	for(int i = 1;i <= maxn;i++)pow2[i]=pow2[i-1]*pow2[i-1]%mod;
	for(int i = 0;i < 10;i++){
		for(int j = 0;j < m;j++){
			int now = j*10+i;
			st[i][j][0]=now%m;
			st1[i][j][0]=(now/m)%mod;
		}
		for(int j = 0;j + 1 < maxn;j++){
			for(int k = 0;k < m;k++){
				st[i][k][j+1]=st[i][st[i][k][j]][j];
				st1[i][k][j+1]=(st1[i][k][j]*pow2[j]+st1[i][st[i][k][j]][j])%mod;
			}
		}
	}int ans1=0,ans2=0;
	for(int i = 1;i <= n;i++){
		cin >> a[i].x >> a[i].y;
		for(int j = 0;j < maxn;j++){
			if(a[i].y&(1<<j)){
				ans1=(ans1*pow2[j]+st1[a[i].x][ans2][j])%mod;
				ans2=st[a[i].x][ans2][j];
			}
		}
	}cout << ans1 << "\n";
	return 0;
}

```

---

### 题解 16：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：__Creeper__（UID 1023500）
- 发布时间：2026-03-08 13:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/f6kwc1i1

## 题目大意
给定大整数 $N$ 的运行长度编码（$K$ 对 $(c_i, l_i)$，表示将数字 $c_i$ 连续写 $l_i$ 次拼接成 $N$），以及整数 $M$，求 $\lfloor \frac{N}{M} \rfloor \bmod 10007$。其中：
- $1 \le M \le 10^4$，$1 \le K \le 10^5$，$1 \le l_i \le 10^9$；
- $c_i$ 是 $0 \sim 9$ 的数字，且第一个数字 $c_1 \neq 0$。

## 思路
### 问题转化
直接处理极大数 $N$ 是不可能的（长度可达 $10^5 \times 10^9$），因此需要通过数论性质将问题转化为模运算问题：

设 $N = q \times M + r$（其中 $0 \le r < M$），则 $q = \lfloor \frac{N}{M} \rfloor$，我们需要求 $q \bmod 10007$。

根据模运算的性质，对 $M \times 10007$ 取模可得：
$$N \equiv q \times M + r \pmod{M \times 10007}$$
由于 $0 \le r < M$，因此：
$$q = \frac{(N \bmod (M \times 10007)) - (N \bmod M)}{M}$$
此时计算出的 $q$ 恰好是 $\lfloor \frac{N}{M} \rfloor \bmod 10007$（因为分母是 $M$，分子是 $M$ 的倍数，且模 $M \times 10007$ 保证结果在 $10007$ 范围内）。

### 大数取模
要计算 $N \bmod P$（$P$ 为 $M$ 或 $M \times 10007$），需利用运行长度编码的特性逐段计算：
假设当前已计算出前 $i-1$ 段拼接后的数模 $P$ 为 $res$，现在处理第 $i$ 段 $(c, l)$（即添加 $l$ 个 $c$）：
- 拼接 $l$ 个 $c$ 等价于：$res \gets res \times 10^l + c \times \underbrace{111\dots1}_{\text{l个1}}$；
- 对结果取模 $P$，即 $res \gets (res \times 10^l + c \times S(l)) \bmod P$，其中 $S(l) = \underbrace{111\dots1}_{\text{l个1}}$。

因此需要实现两个核心函数：
1. **快速幂计算 $10^l \bmod P$**：用二进制快速幂，时间复杂度 $\mathcal{O}(\log l)$；
2. **快速计算 $S(l) = \underbrace{111\dots1}_{\text{l个1}} \bmod P$**：同样用二进制拆分思想，时间复杂度 $\mathcal{O}(\log l)$。

#### 快速计算 $S(l) \bmod P$ 的推导
$S(l)$ 满足递推关系：
- $S(1) = 1$；
- $S(2) = 1 \times 10 + 1 = S(1) \times 10 + 1$；
- $S(2k) = S(k) \times (10^k + 1)$；
- $S(2k+1) = S(2k) \times 10 + 1 = S(k) \times (10^k + 1) \times 10 + 1$。

## Code
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

namespace Creeper {
    const int N = 1e4 + 5, mod = 10007; 
    int n, m, k;

    // 快速幂：计算10^b mod p
    int qp(int b, int p) { 
        int res = 1, a = 10 % p;
        while (b) {
            if (b & 1) {
                res = res * a % p;
            }
            a = a * a % p;
            b >>= 1;
        }
        return res;
    }

    // 计算l个1组成的数 mod p（即S(l) mod p）
    int get(int b, int p) { 
        int res = 0, a = 10 % p, aa = 1 % p; // a=10^1 mod p, aa=S(1) mod p
        while (b) {
            if (b & 1) { 
                res = (res * a % p + aa) % p;
            }
            aa = (aa * a + aa) % p; // S(2k) = S(k)*(10^k + 1)
            a = a * a % p;
            b >>= 1;
        }
        return res;
    }

    void solve() {
        cin >> k >> m;
        vector<pair<int, int>> a;
        for (int i = 1; i <= k; i++) {
            int c, l;
            cin >> c >> l;
            a.push_back({c, l}); 
        }

        // 第一步：计算N mod m（即r = N % M）
        int r = 0;
        for (auto [c, l]: a) {
            int p = qp(l, m); // 10^l mod m
            int sum = get(l, m); // S(l) mod m
            r = (r * p % m + sum * c % m) % m; // 逐段计算N mod m
            r = (r % m + m) % m;
        }

        // 第二步：计算N mod (m*mod)（即N mod (M*10007)）
        int r2 = 0, m2 = m * mod;
        for (auto [c, l]: a) {
            int p = qp(l, m2); // 10^l mod (M*10007)
            int sum = get(l, m2); // S(l) mod (M*10007)
            r2 = (r2 * p % m2 + sum * c % m2) % m2; // 逐段计算N mod (M*10007)
            r2 = (r2 % m2 + m2) % m2;
        }

        // 计算q = (r2 - r)/m 即[N/M] mod 10007
        cout << (r2 - r) / m;
    }
}

signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    int T = 1;
    // cin >> T;
    while (T--) Creeper::solve();
}
```

---

### 题解 17：题解：[ABC448E] Simple Division

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-03-08 12:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wkg4ud87

定义两个量：$L = \lfloor \frac N M \rfloor \bmod 10007$，$R = N \bmod M$。则 $N$ 为 $L \cdot M + R$。

那么一次操作做完后 $N$ 为 $10^l \cdot (L \cdot M + R) + g(l) \cdot c$。其中 $g(l)$ 为由 $l$ 个 $1$ 组成的数字。

注意到 $\lfloor \frac N M \rfloor \bmod 10007 = \frac {N \bmod (10007 \cdot M)} M$，所以你可以让 $L$ 对 $10007 \cdot M$ 取模。

当然还有关于 $g(l)$ 的问题。这可以 $O(\log^2 l)$ 解决。把这堆 $1$ 折成两半分别算。注意最好折成相同的两半，如果剩了单独算。具体的，设 $k = \lfloor \frac x 2 \rfloor$。

$$
g(x) = \begin{cases}
  1 & x = 1 \\
  g(k) \cdot 10^k + g(k) & 2 \mid x \\
  g(k) \cdot 10^{k+1} + 10^k + g(k) & \text{otherwise}
\end{cases}
$$

那么做完了。时间复杂度 $O(n \log^2 l_i)$。

:::warning[注意]{open}
求 $g(x)$ 不用打记忆化，不然时间复杂度会变成 $O(\log^2 l \log (N\log l))$，虽然也能过。
:::

:::success[Code]
```
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int p = 10007;
ll Pow(ll a, ll b, int p) {
	ll res = 1;
	for ( ; b ; b >>= 1) {
		if (b & 1) res = res * a % p;
		a = a * a % p;
	}
	return res;
}

int k, m;

ll g(int x) {
	if (x == 1) return 1;
	if (x & 1) {
		ll k = g(x / 2), l = Pow(10, x / 2, p * m);
		return (k * l * 10 + l + k) % (p * m);
	} else {
		ll k = g(x / 2), l = Pow(10, x / 2, p * m);
		return (k * l + k) % (p * m);
	}
}

int main() {
	cin >> k >> m;
	ll L = 0, R = 0;
	for (ll c, l ; k-- ; ) {
		cin >> c >> l;
		ll tmp = (L * m + R) * Pow(10, l, p * m) + c * g(l);
		L = tmp / m % p, R = tmp % m % p;
	}
	cout << L << endl;
	return 0;
}
```
:::

---

### 题解 18：震惊！Rina 大小姐竟然在 ABC 的 E 题上花了一个小时？

- 作者：淑媛·小娜Rina（UID 1105993）
- 发布时间：2026-03-07 22:15
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/w968l3de

看起来人畜无害的一道 ABC 的 E 题硬是给我卡了一个小时才做出来。

如果没有“整除 $m$”的步骤，这道题目就是一个很板的矩阵题，但是这道题目加上了这个限制，就变得困难了很多。

我的做法是利用结构体，将一个整数 $n$ 表示成 $a \times m + b$ 的格式，其中 $a,b \in \mathbb{Z},b < m$。然后再在结构体内重定义加法与乘法：

- $(a \times m + b) + (c \times m + d)=(a + c + \lfloor \frac{b + d}{m} \rfloor) \times m + (b + d) \bmod m$。
- $(a \times m + b) \times (c \times m + d)=(a \times c \times m + b \times c + a \times d+ \lfloor \frac{b \times d}{m} \rfloor) \times m + (b \times d) \bmod m$。

这样，就能把一个数字表示为可以运算的结构体形式了。

设 $num = \underbrace{111 \dots 1}_{l \text{ 个 1}}$，每次操作就相当于先乘以 $10^l$ 再加上 $c \times num$，全部操作执行完后数字的 $a$ 部分即为最终结果。

那么如何快速求出 $num$ 的值呢？如果使用 DP 的话，那么 $dp_i = dp_{i-1} \times 10 + 1$，容易发现每一项只和前一项有关，这样可以考虑矩阵加速，将单次操作的时间复杂度由 $O(l)$ 降至 $O(\log l)$。

构造矩阵 
$$
N = \begin{bmatrix} 10 & 0 \\ 1 & 1 \end{bmatrix}_{2 \times 2}
$$
则 $num = (N^l)_{2,1}$。

代码如下：
```cpp
#include <bits/stdc++.h>
using namespace std;
int m,k,l,c;
const int mod=10007;
struct Num {
	long long res,rem;
	Num operator +(const Num x) const {
		Num ress;
		ress.res=(res+x.res+(rem+x.rem)/m)%mod;
		ress.rem=(rem+x.rem)%m;
		return ress;
	}
	Num operator *(const Num x) const {
		Num ress;
		ress.res=(res*x.res%mod*m%mod+rem*x.res+res*x.rem+rem*x.rem/m)%mod;
		ress.rem=rem*x.rem%m;
		return ress;
	}
} num;
struct mat {
	int n,m;
	Num arr[3][3];
	mat operator *(const mat x) const {
		mat res;
		res.n=n;
		res.m=x.m;
		for (int i=1;i<=res.n;i++) {
			for (int j=1;j<=res.m;j++) {
				res.arr[i][j].res=0;
				res.arr[i][j].rem=0;
				for (int k=1;k<=m;k++) {
					res.arr[i][j]=res.arr[i][j]+(arr[i][k]*x.arr[k][j]);
				}
			}
		}
		return res;
	}
};
Num qpnum(Num a,int b) {
	if (b==1) return a;
	Num tmp=qpnum(a,b/2);
	Num tmpp=tmp*tmp;
	if (b%2) return tmpp*a;
	return tmpp;
}
mat qpmat(mat a,int b) {
	if (b==1) return a;
	mat tmp=qpmat(a,b/2);
	mat tmpp=tmp*tmp;
	if (b%2) return tmpp*a;
	return tmpp;
}
int main() {
	scanf("%d%d",&k,&m);
	num.res=0;
	num.rem=0;
	Num n10,n1,n0;
	n10.res=10/m;
	n10.rem=10%m;
	n1.res=1/m;
	n1.rem=1%m;
	n0.res=0;
	n0.rem=0;
	mat mt;
	mt.n=2;
	mt.m=2;
	mt.arr[1][1]=n10;
	mt.arr[1][2]=n0;
	mt.arr[2][1]=n1;
	mt.arr[2][2]=n1;
	while (k--) {
		scanf("%d%d",&c,&l);
		num=num*qpnum(n10,l);
		if (l==1) {
			num.res=(num.res+(num.rem+c)/m)%mod;
			num.rem=(num.rem+c)%m;
		}
		else {
			mat mtt=qpmat(mt,l);
			Num add=mtt.arr[2][1],mul;
			mul.res=c/m;
			mul.rem=c%m;
			num=num+(add*mul);
		}
	}
	printf("%lld",num.res);
}
```

---

### 题解 19：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-03-10 14:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uotiyfyw

# 题意
给定 $n$ 和 $m$，求 $\lfloor \frac{n}{m}\rfloor\bmod 10007$。

但 $n$ 以特殊形式给出。给定 $k$ 个一位数字 $x_i$ 和整数 $y_i$，则 $n$ 由 $y_1$ 个 $x_1$、$y_2$ 个 $x_2$……$y_k$ 个 $x_k$ 顺次连接而成。

# 做法
因为 $10007$ 是质数，而 $m\le 10000\lt 10007$，可用逆元处理除法，但只能处理整除，不能处理向下取整除。

考虑把 $n\bmod 10007$ 减掉 $n\bmod m$ 的余数，之后用 $m$ 整除（即乘以 $m$ 的逆元）即可。

现在问题在于如何求 $n\bmod 10007$ 和 $n\bmod m$ 的余数。

因为 $m$ 不一定是质数，可能没有逆元，无法用等比数列求和公式。

考虑类似快速幂的倍增：令 $f(i)$ 表示 $i$ 个 $1$ 连接而成的数：
* 若 $i=1$：$f(1)=1$。
* 若 $i$ 为奇数：$f(i)=10f(i-1)+1$。
* 否则：$f(i)=10^{\frac{i}{2}}f(\frac{i}{2})+f(\frac{i}{2})$。


这样不用逆元求得连续一段相同数的取模结果，乘以对应数位拼起来即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=100005,mod=10007,inv9=1112;
int k,m,a[N],b[N],r=0,s=0;
inline int fp(int x,int y,int mod){ // 快速幂
	int r=1;
	while(y){
		if(y&1)(r*=x)%=mod;
		(x*=x)%=mod;
		y>>=1;
	}
	return r;
}
inline int dbsl(int x,int mod){ // 获取 x 个 1 对 mod 取模结果
	if(x==1)return 1;
	if(!(x&1)){
		int z=dbsl(x>>1,mod);
		return (z*fp(10,x>>1,mod)%mod+z)%mod;
	}
	return (dbsl(x-1,mod)*10%mod+1)%mod;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>k>>m;
	for(int i=1;i<=k;i++) cin>>a[i]>>b[i];
	for(int i=1;i<=k;i++){ // 获取 n % m
		(r*=fp(10,b[i],m))%=m;
		(r+=dbsl(b[i],m)*a[i]%m)%=m;
	}
	for(int i=1;i<=k;i++){ // 获取 n % mod
		(s*=fp(10,b[i],mod))%=mod;
		(s+=dbsl(b[i],mod)*a[i]%mod)%=mod;
	}
	(s+=mod-r)%=mod; // 去除余数
	cout<<s*fp(m,mod-2,mod)%mod<<'\n'; // 乘以逆元
	return 0;
}
```
:::

---

### 题解 20：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：Charged_Charge（UID 1497480）
- 发布时间：2026-03-10 15:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gzejs25o

## 思路：
注意到 $N$ 很大，不能直接用其进行求解，所以考虑拆掉它。

$N = M \times \left\lfloor\dfrac{N}{M}\right\rfloor + (N \bmod M) = M \times \left\lfloor\dfrac{N}{M}\right\rfloor + r$

$a\equiv M \times \left\lfloor\dfrac{N}{M}\right\rfloor + r\pmod{M\times 10007}$

$a - r\equiv M \times \left\lfloor\dfrac{N}{M}\right\rfloor\pmod{M\times 10007}$

$\dfrac{a - r}{M}\equiv\left\lfloor\dfrac{N}{M}\right\rfloor\pmod{10007}$

现在只用快速算出 $a = N \bmod (M\times 10007)$ 和 $r = N \bmod M$ 即可。

想要算 $N$ 必须知道两个东西，一个是 $10^l\bmod p$，还有一个是 $\sum\limits_{i=0}^{l-1}10^i \bmod p$。因为对于每一次的拼接操作需要用到这个。

直接拼接显然是不行的，因为 $l_i \le 10^9$ 无法枚举，于是 `DFS`。分治一下，当位数为奇数，调用 `DFS` 时让位数减一，当位数为偶数，让位数除以二。奇数部分回溯时，$10^x = 10^{x - 1}\times 10$，$\sum\limits_{i = 0}^x 10^i = \sum\limits_{i = 0}^{x - 1} 10^i + 10^x$；偶数部分回溯时，$10^x = 10^{\tfrac{x}{2}}\times 10^{\tfrac{x}{2}}$，$\sum\limits_{i = 0}^x 10^i = \sum\limits_{i = 0}^{\tfrac{x}{2}} 10^i + 10^{\tfrac{x}{2}}\times\sum\limits_{i = 0}^{\tfrac{x}{2}} 10^i$。如此，便可以快速算出 $a$ 和 $r$。

## AC 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int k, m, mod;
pair<int, int> dfs(int a, int b, int p) {
	if (b == 0) {
		return {1 % p, 0};
	}

	if (b % 2 == 0) {
		auto mid = dfs(a, b / 2, p);
		return {mid.first * mid.first % p, mid.second + mid.first * mid.second % p};
	} else {
		auto mid = dfs(a, b - 1, p);
		return {mid.first * a % p, mid.second + mid.first % p};
	}
}

signed main() {
	cin >> k >> m;
	mod = m * 10007;
	int a = 0, r = 0;

	for (int i = 1; i <= k; i++) {
		int c, l;
		cin >> c >> l;
		auto s1 = dfs(10, l, mod);
		auto s2 = dfs(10, l, m);
		a = (a * s1.first + c * s1.second) % mod;
		r = (r * s2.first + c * s2.second) % m;
	}

	cout << (((a - r + mod) % mod) / m) % 10007;
	return 0;
}
```

---

### 题解 21：题解：AT_abc448_e [ABC448E] Simple Division

- 作者：std__int64_t（UID 1713700）
- 发布时间：2026-03-07 23:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j9w2l8oq

[题目传送门](https://atcoder.jp/contests/abc448/tasks/abc448_e)。

首先我们发现 $\lfloor \frac{n}{m}\rfloor=\frac{n}{m}-\frac{n\bmod m}{m}$，因此考虑求出 $\frac{n}{m}$ 和 $\frac{n\bmod m}{m}$ 对 $10007$ 取模后的结果即可。由于 $m\le10000$，因此我们只需要使用逆元求出 $\frac1m\bmod10007$ 的值然后乘上两个分母即可。

我们发现，往 $a$ 之后添加 $l$ 个 $c$ 等价于 $a\gets 10^l\times a+\underset{l个1}{\underbrace{11\dots1}}\times c$。$10^l\times a\bmod m$ 直接用快速幂即可，关键问题就是 $\underset{l个1}{\underbrace{11\dots1}}\bmod m$ 怎么求。我们先令这个东西为 $f(l)$，利用分治思想，显然，
$$
f(l)=\begin{cases}
(10^{\frac{l}{2}}\times f(\frac{l}{2})+f(\frac{l}{2}))\bmod m&2\mid l\\
(10\times f(l-1)+1)\bmod m&2\nmid l
\end{cases}
$$

能够知道这样的时间复杂度是 $O(\log l)$ 的。那么就做完了。

---

