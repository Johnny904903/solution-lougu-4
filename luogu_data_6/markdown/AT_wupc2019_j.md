# AT_wupc2019_j Color Ball

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP, 容斥原理
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_wupc2019_j

## 题目描述

有 $N$ 个颜色各不相同的筒，每个筒中装有与筒颜色相同的 $a_1, a_2, \dots, a_N$ 个球。所有筒中的球加起来共有 $M$ 个。

每个筒的宽度恰好能放下一个球。保证没有空筒。

绫子想到了如下的玩法：她要将筒中的球取出并重新放入，要求满足以下条件：

- 每个筒中球的数量与初始状态相同。
- 每个筒中球的颜色都与该筒的颜色不同。

请问有多少种满足条件的放球方式？请输出答案对 $10^9+7$ 取模后的结果。

注意，同色球之间不区分，但要区分每个筒中球的排列顺序。

## 输入格式

输入从标准输入读入，格式如下：

```
N M
a_1 a_2 \dots a_N
```

## 输出格式

请输出满足条件的方案数，输出一行。

## 样例

### 样例输入 #1

```text
2 4
2 2
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
3 5
2 2 1
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
4 15
2 2 1 10
```

### 样例输出 #3

```text
0
```

## 提示

## 限制条件

- $1 \leq N \leq 2000$
- $1 \leq M \leq 2000$
- $1 \leq a_i \leq M$
- $\sum a_i = M$
- 所有输入均为整数。

## 样例解释 1

只有如下图所示的两球互换的方式满足条件，因此答案为 1。  
![](https://img.atcoder.jp/wupc2019/j_sample1_98ba0shj8amur03y.png)

## 样例解释 2

如下图所示，答案为 4。  
![](https://img.atcoder.jp/wupc2019/j_sample2_mhbk98uaz6yz1525.png)

## 样例解释 3

无论如何放球，都无法满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_wupc2019_j Color Ball

- 作者：CR3mPAG（UID 1034238）
- 发布时间：2026-07-28 19:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/josqx4mg

直接计数是比较难以处理“某颜色不能出现在某组”的限制的，所以考虑[容斥](https://oi-wiki.org/math/combinatorics/inclusion-exclusion-principle/)。

我们钦定每种颜色 $i$ 有 $m_i$ 个球“违规”放入了自己的筒 $i$。那么每个颜色的方案数为 $\binom{a_i}{m_i}$。此时已占用了 $k=\sum m_i$ 个位置。剩余 $m-k$ 个位置，每个颜色剩余 $a_i-m_i$ 个，没有任何限制。即将多重集 $\left\{ a_i - m_i \right\}_{i=1}^{n}$ 排列到 $m-k$ 个有序位置上，排列数显然为：
$$
(-1)^k\Bigg(\prod_{i=1}^{n}\binom{a_i}{m_i}\Bigg)\frac{(m-k)!}{ \prod_{i=1}^{n}(a_i-m_i)!}.
$$
对于所有 $m_i$ 求和，有：
$$
\begin{aligned}
\operatorname{Ans}=\sum_{m_1=0}^{a_1}\dots\sum_{m_n=0}^{a_n} (-1)^k\Bigg(\prod_{i=1}^{n}\binom{a_i}{m_i}\Bigg)\frac{(m-k)!}{ \prod_{i=1}^{n}(a_i-m_i)!},k=\sum m_i.
\end{aligned}
$$
把 $\binom{a_i}{m_i}$ 写成 $\frac{a_i!}{m_i!(a_i-m_i)!}$：
$$
\begin{aligned}
\operatorname{Ans} &=\sum_{m_1,\dots,m_n}(-1)^k(m-k)!\prod_{i=1}^{n}\frac{a_i!}{m_i!(a_i-m_i)!} \cdot \frac{1}{(a_i-m_i)!} \\
     &= \Bigg( \prod_{i=1}^{n}a_i!  \Bigg)\sum_{m_1,\dots,m_n}(-1)^k(m-k)! \prod_{i=1}^{n}\frac{1}{m_i!\big((a_i-m_i)!\big)^2}
\end{aligned}.
$$
令
$$
dp_{i,m}=\frac{1}{m! \cdot \big( (a_i-m_i)! \big)^2}\pmod{10^9 + 7},
$$
并定义
$$
f_k = \sum_{\substack{m_1,\dots,m_n\\ \sum m_i = k}} \;\prod_{i=1}^n dp_{i,m_i}.
$$
则答案可写作
$$
\operatorname{Ans} = \left(\prod_{i=1}^n a_i!\right) \sum_{k=0}^{m} (-1)^k \cdot (m-k)! \cdot f_k \pmod{10^9+7}.
$$
现在问题转化为计算 $f_{0\ldots m}$。每种颜色 $i$ 相当于一个物品，其可能的 $m$ 取值为 $0,1,\dots,a_i$，对应的权值为 $dp_{i,m}$。我们需要求出所有颜色的权值卷积，即多项式乘积的系数。

$f$ 的计算用背包就行了。设 $f_t$ 表示当前已处理的颜色，违规球总数恰好为 $t$ 的权值和。初始化 $f_0=1$，其余均为 $0$。转移很简单($tmp$ 为转移时的临时数组，转移完后统一赋值给 $f$)：
$$
tmp_t = \sum_{m=0}^{\min(t,a_i)} f_{t-m} \cdot dp_{i,m}.
$$

::::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=1e9+7;
const int N=2e3+5;
int fac[N],inv[N];
int quick_pow(int a,int b)
{
    int ans=1;
    while(b)
    {
        if(b&1)
            ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return ans;
}
void init()
{
    fac[0]=1;
    for(int i=1;i<N;i++)
        fac[i]=fac[i-1]*i%mod;
    inv[N-1]=quick_pow(fac[N-1],mod-2);
    for(int i=N-2;i>=0;i--)
       inv[i]=inv[i+1]*(i+1)%mod; 
}
int n,m,a[N],faca=1,dp[N][N],f[N],tmp[N];
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++)
        cin>>a[i];
    init();
    for(int i=1;i<=n;i++)
        faca=faca*fac[a[i]]%mod;
    for(int i=1;i<=n;i++)
    {
        memset(dp[i],0,sizeof(dp[i]));
        for(int j=0;j<=a[i];j++)
            dp[i][j]=inv[j]*inv[a[i]-j]%mod*inv[a[i]-j]%mod;
    }
    f[0]=1;
    for(int i=1;i<=n;i++)
    {
        memset(tmp,0,sizeof(tmp));
        for(int j=0;j<=a[i];j++)
        {
            for(int t=j;t<=m;t++)
                tmp[t]=(tmp[t]+f[t-j]*dp[i][j])%mod;
        }
        for(int j=0;j<=m;j++)
            f[j]=tmp[j];
    }
    int ans=0;
    for(int i=0;i<=m;i++)
    {
        int tt=f[i]*fac[m-i]%mod;
        if(i%2==1)
            ans=(ans-tt+mod)%mod;
        else
            ans=(ans+tt)%mod;
    }
    cout<<ans*faca%mod;
    return 0;
}
```
::::

---

### 题解 2：AtCoder WUPC2019 J 题解

- 作者：NanamiNanami（UID 525085）
- 发布时间：2023-06-27 21:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hc3tqcsn

UPD：修复了部分笔误。

考虑容斥。

设 $F(k)$ 为钦定 $k$ 个球在与自己同色的筒中的方案数，$G(k)$ 为恰好 $k$ 个球在与自己同色的筒中的方案数，二项式反演一下
$$
F(k) = \sum_{i=k}^n \binom{i}{k} G(i)
$$

$$
G(k) = \sum_{i=k}^n (-1)^{i-k} \binom{i}{k} F(i)
$$

如何计算 $F(i)$？

先给同种颜色的球上标号，这样才能用组合数计算方案。

设 $f_{i,j}$ 为考虑前 $i$ 个筒，其中留在自己筒内的球有 $j$ 个的方案数。

转移就是枚举当前筒选 $k$ 个，表示这 $k$ 个要留在筒内，再从 $a_i$ 个位置中钦定 $k$ 个，注意是带标号的。同时还要考虑顺序，所以再乘上 $k!$。

$$
f_{i,j} = \sum_{k=0}^{\min(a_i,j)} f_{i-1,j-k} \binom{a_i}{k}^2 k!
$$

那么

$$
F(i) = f_{n,i} (m-i)!
$$

最终答案是

$$
\frac{G(0)}{\prod_{i=1}^n (a_i!)}
$$

由于 $\sum_{i=1}^N a_i = M$，所以复杂度是 $O(NM)$ 的。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define uint unsigned long long
#define PII pair<int,int>
#define MP make_pair
#define fi first
#define se second
#define pb push_back
#define eb emplace_back
#define SET(a,b) memset(a,b,sizeof(a))
#define CPY(a,b) memcpy(a,b,sizeof(b))
#define rep(i,j,k) for(int i=(j);i<=(k);++i)
#define per(i,j,k) for(int i=(j);i>=(k);--i)
int read() {
	int a=0, f=1; char c=getchar();
	while(!isdigit(c)) {
		if(c=='-') f=-1;
		c=getchar();
	}
	while(isdigit(c)) a=a*10+c-'0', c=getchar();
	return a*f;
}
const int N=2005, mod=1e9+7;
int n, m, a[N], fac[N], inv[N], f[N][N];
int fp(int a,int b) {
	int c=1;
	for(;b;a=a*a%mod,b>>=1) if(b&1) c=c*a%mod;
	return c;
}
void prework() {
	fac[0]=inv[0]=1;
	for(int i=1;i<=m;++i) fac[i]=fac[i-1]*i%mod;
	inv[m]=fp(fac[m],mod-2);
	for(int i=m-1;i;--i) inv[i]=inv[i+1]*(i+1)%mod;
}
int C(int n,int m) {
	if(n<m) return 0;
	return fac[n]*inv[m]%mod*inv[n-m]%mod;
}
signed main() {
	n=read(), m=read();
	rep(i,1,n) a[i]=read();
	prework();
	f[0][0]=1;
	for(int i=1;i<=n;++i) for(int j=0;j<=m;++j) {
		if(j==0) f[i][j]=f[i-1][j];
		else for(int k=0;k<=min(a[i],j);++k) {
			(f[i][j]+=f[i-1][j-k]*C(a[i],k)%mod*C(a[i],k)%mod*fac[k]%mod)%=mod;
		}
	}
	int ans=0;
	for(int i=0;i<=m;++i) {
		if(i&1) (ans-=f[n][i]*fac[m-i]%mod-mod)%=mod;
		else (ans+=f[n][i]*fac[m-i]%mod)%=mod;
	}
	rep(i,1,n) (ans*=inv[a[i]])%=mod;
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 3：题解：AT_wupc2019_j Color Ball

- 作者：LastKismet（UID 911438）
- 发布时间：2026-07-29 20:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bc0t73l1

你把所有桶首尾相接可以唯一映射一个排列。考虑贡献延后，球可以往前放。前面的空位数量恰等于前面要往后放的球个数。

故而 $f(i,j)$ 表示考虑到段 $i$ 有 $j$ 个球要往后放的方案数，转移枚举当前段几个球放在前面，再枚举之前几个球放在当前段。可以分析出复杂度 $O(n^3)$。~~然后就过了。~~

考虑优化，瓶颈在于为保证不放在原桶必须确定球的去向，考虑对其做容斥，钦定若干球放在自己桶内，最后统一填入未钦定的所有球，视同色球作不同使统一填入时无需考虑各种类个数，只需维护已钦定球的个数即可。可以分析出复杂度 $O(n^2)$。

:::info[$O(n^3)$ 代码]
```cpp
const int N=2005;

int n,m;
int a[N],s[N];
mint f[N][N];

mint C[N][N];
void INIT(){}
void MAIN(){
	read(n,m);
	rep(i,1,n)read(a[i]),s[i]=s[i-1]+a[i];
	f[0][0]=1;
	rep(i,0,m){C[i][0]=1;rep(j,1,i)C[i][j]=C[i-1][j]+C[i-1][j-1];}
	rep(i,1,n)rep(j,0,s[i-1])if(f[i-1][j].x){
		rep(x,0,min(j,a[i]))rep(y,0,min(j,a[i])){
			f[i][j+a[i]-x-y]+=f[i-1][j]*C[j][x]*C[a[i]][y]*C[a[i]-x+j-y][a[i]-x];
		}
	}put(f[n][0]);
}
```
:::

```cpp
const int N=2005;

int n,m;
int a[N],s[N];
mint f[N][N];

mint C[N][N],fc[N],iv[N];
void INIT(){
	n=2000;
	fc[0]=1;rep(i,1,n)fc[i]=fc[i-1]*i;
	iv[n]=1/fc[n];per(i,n,1)iv[i-1]=iv[i]*i;
	rep(i,0,n){C[i][0]=1;rep(j,1,i)C[i][j]=C[i-1][j]+C[i-1][j-1];}
}
void MAIN(){
	read(n,m);
	f[0][0]=1;
	rep(i,1,n){
		read(a[i]);
		s[i]=s[i-1]+a[i];
		rep(j,0,s[i-1])rep(k,0,a[i])f[i][j+k]+=f[i-1][j]*C[a[i]][k]*C[a[i]][k]*fc[k];
	}
	mint ans;
	rep(i,0,m)ans+=(i&1?-1:1)*f[n][i]*fc[m-i];
	rep(i,1,n)ans*=iv[a[i]];
	put(ans);
}
```

---

