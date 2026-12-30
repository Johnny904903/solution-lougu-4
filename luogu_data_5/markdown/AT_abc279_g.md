# AT_abc279_g [ABC279G] At Most 2 Colors

- 难度：提高+/省选−（difficulty=5）
- 标签：线性 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc279_g

## 题目描述

有一个 $1 \times N$ 的网格，每个格子从左到右编号为 $1,2,\dots,N$。

高桥君准备了 $C$ 种颜色的颜料，并用这 $C$ 种颜色中的任意一种给每个格子上色。  
这样涂色后，任意连续的 $K$ 个格子中，最多只会出现 $2$ 种颜色。  
严格来说，对于所有满足 $1 \le i \le N-K+1$ 的整数 $i$，格子 $i,i+1,\dots,i+K-1$ 中最多只会出现 $2$ 种颜色。

问高桥君有多少种不同的涂色方法？  
由于答案可能非常大，请输出其对 $998244353$ 取模的结果。

## 输入格式

输入为一行，包含三个整数。

> $N$ $K$ $C$

## 输出格式

请输出一个整数，表示答案。

## 样例

### 样例输入 #1

```text
3 3 3
```

### 样例输出 #1

```text
21
```

### 样例输入 #2

```text
10 5 2
```

### 样例输出 #2

```text
1024
```

### 样例输入 #3

```text
998 244 353
```

### 样例输出 #3

```text
952364159
```

## 提示

## 限制条件

- 输入均为整数。
- $2 \le K \le N \le 10^6$
- $1 \le C \le 10^9$

## 样例解释 1

对于该输入，格子为 $1 \times 3$。  
在所有可能的 $27$ 种涂色方法中，去掉所有格子都涂不同颜色的 $6$ 种方案，剩下 $21$ 种方案满足任意连续 $3$ 个格子最多只出现 $2$ 种颜色。

## 样例解释 2

由于 $C=2$，无论如何涂色，任意连续 $K$ 个格子中最多只会出现 $2$ 种颜色。

## 样例解释 3

请输出对 $998244353$ 取模的结果。

由 ChatGPT 4.1 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：[ABC279G] At Most 2 Colors 题解

- 作者：JSQ_（UID 778847）
- 发布时间：2024-02-03 19:02
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/si4j0oo4

## 思路

很明显，这是一个计数 DP 的题

设 $f_i$ 表示前 $i$ 个格子染色的方案数，考虑第 $i$ 个格子的染色情况：

* 如果 $i$ 前面 $k-1$ 个格子一共染了 $2%$ 种颜色，那么第 $i$ 个格子只能冉这 $2$ 种颜色之一。用 $i$ 前面 $k - 1$ 个格子的染色方案总数减去 $i$ 前面只有 $1$ 种颜色的方案数就是第 $i$ 个格子染两种颜色的方案数，让 $i$ 前面 $k - 2$ 个格子和 $i - k + 1$ 染成一样，就是染 $1$ 种颜色的方案数，即：
$$f_i=(f_i-f_{\max(1,i-k+1)}) \times 2$$
* 如果 $i$ 前面 $k - 1$ 个格子有 $1$ 种颜色，那么第 $i$ 个格子可以染成任意颜色，即：
$$f_i=f_{\max(1,i-k+1)} \times c$$

所以 
$$f_i=2 \times f_{i-1}+(c-2) \times f_{\max(1,i-k+1)}$$ 
因为第一个格子可以自由选择，所以 DP 的初始状态 $f_1=c$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using cint = const int;

cint mod = 998244353, N = 1e6 + 5;

int main() {
	ll n, c, k, f[N];//不开 long long 见祖宗
	cin >> n >> k >> c;
	f[1] = c;
	for (int i = 2; i <= n; i++) 
		f[i] = ((2 * f[i - 1]) % mod + ((c - 2) * f[max(1ll, i - k + 1)]) % mod) % mod; //记得取模
	cout << f[n] % mod;

	return 0;
}
```

---

### 题解 2：AT_abc279_g题解

- 作者：cyt_OoO（UID 345087）
- 发布时间：2023-10-10 18:57
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/mxgp9phe

有点妙的 dp，感觉和大家的有点不同。



首先我们有个朴素的 dp，设 $f_{i,j}$ 表示前 $i$ 个格子中，从第 $j$ 个格子到第 $i$ 个格子都是同样颜色，且第 $j-1$ 个格子和第 $j$ 个格子颜色不同，满足 $1$ 到 $i$ 都合法的方案数，则



$$f_{i,j}=f_{i-1,j} \left[j<i\right]$$	

（第 $i$ 个格子要和第 $i-1$ 个格子颜色相等）



$$f_{i,i}=\left( \sum_{j=i-k+2}^{i-1} f_{i-1,j} \right) + \left( \sum_{j=1}^{i-k+1}f_{i-1,j} \times\left(c-1\right) \right)$$	

（如果第 $j-1$ 个格子到第 $i$ 个格子的格子数小于等于 $k$，则强制第 $i$ 个格子与第 $j-1$ 个格子同色，否则只需强制第 $i$ 个格子与第 $i-1$ 个格子不同色即可）



直接做是 $O(n^2)$ 的。



发现第一部分可以**直接继承**，于是可以把第一维省掉。



直接用前缀和算第二部分，代码中的 $g_i$ 为前缀和数组。



注意 $f_1$ 转移到 $f_i$ 时可能要特判，因为此时只出现过一种颜色。



这题就做完了。



代码真的很短。

```c++
int main(){
	scanf("%lld %lld %lld",&n,&K,&c);
	f[1]=g[1]=c;
	for(R i=2; i<=n; ++i){
		LL x=max(i-K+1,(LL)1);
		f[i]=g[i-1]-g[x]+g[x]*(c-1)%mo;//唯一的转移
		f[i]=(f[i]+mo)%mo;
		g[i]=(g[i-1]+f[i])%mo;
	}
	printf("%lld\n",g[n]);
}
```

如有错请指出，谢谢。

---

### 题解 3：社论：AT_abc279_g [ABC279G] At Most 2 Colors

- 作者：Jordan_Pan（UID 1002571）
- 发布时间：2025-10-15 18:15
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/acol2ows

## 0

紫题何意味？

## 1

来个无脑做法。

先来考虑暴力 $O(nm)$ 怎么做。

我的状态不太一样，经过观察可以发现，如果需要出现第三种颜色，就需要保证它前面 $m-1$ 个颜色全部相同，于是把最后一段相同颜色的长度计入状态。

记 $f_{i,j}$ 为前 $i$ 个数，最后一段相同颜色的长度为 $j$ 的方案数。

转移可以分情况讨论，如果第 $i$ 个数和前一个数相同，可以从 $f_{i-1,j}$ 转移到 $f_{i,j+1}$；

如果不相同，再分如果最后一段的长度 $\ge m-1$，或者这是第一段（前面全是同一种颜色），可以从 $f_{i-1,j}\times(k-1)$ 转移到 $f_{i,1}$；

如果最后一段的长度不够长，为了保持两种颜色的限制，必须和这个相同颜色段前面的颜色相同，可以从 $f_{i-1,j}$ 转移到 $f_{i,1}$。

然后对于 $i\ge m$ 的 dp 状态是本质相同的，可以全部合并到 $f_{i,m-1}$ 上面。

:::info[代码]

```cpp
constexpr int _=5e6+5,mod=998244353;
void Add(int &x,int y){if((x+=y)>=mod)x-=mod;}
int n,m,k,ff[2][_],cur,ans;
#define f ff[cur]
#define g ff[cur^1]
int main(){
    rd(n),rd(m),rd(k);--m;//注意这里 m 自减一
    f[1]=k%mod;
    for(int i=2;i<=n;++i){
        cur^=1;
        for(int j=1;j<=m;++j)f[j]=0;
        for(int j=1;j<m;++j){
            Add(f[j+1],g[j]);
            if((i-1)^j)Add(f[1],g[j]);
            else Add(f[1],1ll*g[j]*(k-1)%mod);
        }
        Add(f[m],g[m]);
        Add(f[1],1ll*g[m]*(k-1)%mod);
    }
    for(int j=1;j<=m;++j)Add(ans,f[j]);
    printf("%d\n",ans);
}
```

:::

## 2

瞪一下这个代码，发现真正有效的改变的 dp 值只有 $f_{i,1}$ 和 $f_{i,m}$ 两个位置，从 $f_{i-1,j}$ 转移到  $f_{i,j+1}$。相当于一个循环位移的过程。

所以我们可以不把下标整体加一，而是把所谓的 $1$ 的相对位置减一。

这样就只需要修改上面的两个值了，他们的转移又只与全局和还有单点的值有关。

~~于是把代码改得非常丑。~~

:::info[代码]

```cpp
constexpr int _=5e6+5,mod=998244353;
void Add(int &x,int y){if((x+=y)>=mod)x-=mod;}
void Dec(int &x,int y){if((x-=y)<0)x+=mod;}
int n,m,k,f[_],sum,pos,ans;
int main(){
    rd(n),rd(m),rd(k);--m;//注意这里 m 自减一
    if(k==1)return printf("1\n"),0;
    f[1]=k%mod;pos=1;sum=f[1];
    for(int i=2;i<=n;++i){
        --pos;
        if(!pos)pos=m;
        int jzq=pos-1;
        if(!jzq)jzq=m;
        int gm=f[pos],gp=f[1];
        int val=(sum-gm+mod)%mod;
        Dec(sum,f[pos]);f[pos]=0;
        Add(f[pos],val),Add(sum,val);
        Add(f[jzq],gm),Add(sum,gm);
        Add(f[pos],1ll*gm*(k-1)%mod),Add(sum,1ll*gm*(k-1)%mod);
        if(i<=m)Add(f[pos],1ll*gp*(k-2)%mod),Add(sum,1ll*gp*(k-2)%mod);
    }
    for(int j=1;j<=m;++j)Add(ans,f[j]);
    printf("%d\n",ans);
}
```

:::

---

### 题解 4：[ABC279G] At Most 2 Colors 题解

- 作者：vegetaBle_king（UID 477443）
- 发布时间：2022-12-08 12:11
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/k3vc0agu

在[博客](https://yjh965.github.io/post/abc279g-at-most-2-colors-ti-jie/)食用更佳。

首先可以想到设 $f_i$ 为长度为 $i$ 的网格的个数。

然后考虑转移，具体考虑第 $i$ 个格子染成什么颜色。可以分成两种情况：

- 第 $i$ 个格子前 $k - 1$ 个格子颜色相同。这样当前格可以染成任意颜色。

- 否则，前 $k - 1$ 个格子里共出现过两种颜色。这样当前格只能在这两种颜色之中选择。

显然，每一个长度为 $i - k + 1$ 的网格都与一个长度为 $i - 1$ 且后 $k - 1$ 个格子颜色相同的网格形成**双射**，因为我们可以把前者的最后一个格子再复制 $k - 2$ 次接在后面形成后者，且满足要求。所以后者的方案数即为 $f_{i - k + 1}$。

而容斥可得长度为 $i - 1$ 且后 $k - 1$ 个格子里共出现过两种颜色的网格个数即为 $f_{i - 1} - f_{i - k + 1}$。

可得转移方程：

$$f_{i} = 2(f_{i - 1} - f_{i - k + 1}) + c \times f_{i - k + 1}$$

整理后可得

$$f_{i} = 2f_{i - 1} + (c - 2)f_{i - k + 1}$$

然后考虑 $f_{1 \sim k}$ 的初始化。

$f_i$ 其实就是在 $c$ 种颜色中选择两种颜色，然后用这两种颜色染 $i$ 个格子的方案数，$\binom c2 2^i$。但是这样会计重，只使用一种颜色的方案会算 $c - 1$ 次，所以得

$$f_{i} = \binom c2 2^i - c(c - 2) \ (i \le k)$$

答案为 $f_{n}$。时间复杂度为 $O(n)$。

可以发现，虽然方程中出现了 $\binom c2, c - 2$ 这样的东西，但是把 $c = 1$ 的情况代入进去是完全没有问题的。

---

### 题解 5：AT_abc279_g 题解

- 作者：王熙文（UID 353688）
- 发布时间：2022-11-27 11:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3m4f0i37

没有场切，wtcl。赛后看到了一个很妙的题解，于是来记录一下。

## 思路

设 $dp_{i,1/2}$ 表示到第 $i$ 个位置，**最后 $k-1$ 个**（如果不够就算全部）中有 $1/2$ 种颜色的方案数。

首先思考一下，为什么要用 $k-1$ 个而不是 $k$ 个作为状态？这样其实是为了更好地转移。对于一个位置 $i$，如果我们知道了 $i$ 的选择和 $i-1$ 的最后 $k-1$ 个的颜色个数，就能知道 $i$ 的最后 $k$ 个的颜色个数。但是如果只知道 $i-1$ 的最后 $k$ 个的颜色个数，放到 $i$ 这里来，$i-k$ 的颜色已经不算做 $i$ 的颜色个数里了，就会出现问题（比如 $i-k$ 是 $i-1$ 的最后 $k$ 个唯一的颜色）。

对于 $dp_{i,1}$，有如下的转移：

$$dp_{i,1}=C+\sum\limits_{j=1}^{i-k+1} \left( dp_{j,1} \times (C-1) + dp_{j,2}\right)$$

解释一下。首先一种方案是最后 $i$ 个都为一种颜色，方案数为 $C$。否则**枚举最后一个不相同的位置 $j$**。如果 $j$ 的最后 $k-1$ 个为一种颜色，则 $j+1$ 的颜色（它的颜色即为后面到 $i$ 所有的颜色）可以是剩下的 $C-1$ 种（颜色不能相同，因为枚举限制了不相同）。如果 $j$ 的最后 $k-1$ 个有两种颜色，则 $j+1$ 只能选择这两种颜色了。而 $j$ 一定是这两种的一种，所以 $j+1$ 只能是另一种。

对于 $dp_{i,2}$，有如下的转移：

$$dp_{i,2}=\sum\limits_{j=i-k+2}^{i-1} \left( dp_{j,1} \times (C-1) + dp_{j,2}\right)$$

可以发现它的转移和上面的转移类似。思路仍然是枚举最后一个不相同的位置 $j$。因为这一段要有两种颜色，所以枚举的范围变成了 $i$ 前面的 $k-1$ 个位置。转移的意义等与上面相同。

转移时需要使用前缀和优化，复杂度为 $\mathcal O(n)$。

最后的答案即为两种情况之和，$dp_{n,1}+dp_{n,2}$。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define mod 998244353
using namespace std;
int n,k,c;
int dp[1000010][3],sum[1000010][3]; // 到 i 最后 k-1 个颜色个数为 1/2 的方案
signed main()
{
	cin>>n>>k>>c;
	dp[1][1]=c%mod,dp[1][2]=0;
	sum[1][1]=c%mod,sum[1][2]=0;
	for(int i=2; i<=n; ++i)
	{
		dp[i][1]=(c+(i-k+1<=0?0:sum[i-k+1][1]*(c-1)+sum[i-k+1][2]))%mod;
		// c 为全都为一个颜色，否则枚举最后一个不同的位置
		// 如果这个位置前面只有一种颜色，那么这个位置加一的颜色（即为后面所有颜色）有 c-1 种
		// 如果这个位置前面有两种颜色，那么这个位置加一的颜色只有两种选择，而它不能和前面的相同，所以只有一种
		dp[i][2]=((sum[i-1][1]-sum[max(i-k+1,0ll)][1]+mod)*(c-1)+(sum[i-1][2]-sum[max(i-k+1,0ll)][2]+mod))%mod;
		// 这里同理，枚举最后一个不同的位置，区别是枚举的范围
		sum[i][1]=(sum[i-1][1]+dp[i][1])%mod;
		sum[i][2]=(sum[i-1][2]+dp[i][2])%mod;
	}
	cout<<(dp[n][1]+dp[n][2])%mod;
	return 0;
}
```

---

### 题解 6：AT_abc279_g 题解

- 作者：Melo.VVちゃん（UID 750292）
- 发布时间：2025-11-08 10:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/p4jn0uam

首先很明显地设 $dp_{i,j}$ 为当前我涂完了前 $i$ 个位置，最后一个极长连续段是 $[j,i]$ 的方案数。

转移考虑从 $i-1$ 过来，分两种情况，

- 若 $i$ 与 $i-1$ 颜色相同，即 $j\le i - 1$，有 $dp_{i,j}=dp_{i-1,j}$。
- 否则更新 $dp_{i,i}$，考虑枚举 $dp_{i-1,j}$，发现若 $j\le i-k+1$，那么 $[i-k+1,i]$ 这里只会有 $i - 1$ 和 $i$ 两种颜色，让两者不同即可，否则说明这一段除了 $i$ 已经有了两种颜色，那么 $i$ 只能与 $j-1$ 那一段颜色相同，所以有 $dp_{i,j}=(c-1)\times(\displaystyle\sum_{j\le \max(1,i-k+1)}dp_{i-1,j})+ \displaystyle\sum_{j>\max(1,i-k+1)}^{i-1}dp_{i-1,j}$。

发现 $j<i$ 的部分是直接继承，值永远不会再发生变化，而 $j=i$ 可以由 $j<i$ 推出，所以直接写一个前缀和即可省去第二位的枚举，$\mathcal{O}(n)$。

```cpp
#include "bits/stdc++.h"
#define f(i ,m ,n ,x) for (int i = (m) ; i <= (n) ;  i += (x))

template < typename T > inline void Read ( T &x ) {
    x = 0 ;
    bool flag (0) ; char ch = getchar () ;
    while (! isdigit (ch)) {
        flag = ch == '-' ;
        ch = getchar () ;
    } while (isdigit (ch)) {
        x = (x << 1) + (x << 3) + (ch ^ 48) ;
        ch = getchar () ;
    } flag ? x = -x : 0 ;
} template < typename T ,typename ...Args >
inline void Read ( T &x ,Args &...tmp ) { Read (x) ,Read (tmp...) ;}

const int N = 1e6 + 25 ,mod = 998244353 ;
int n ,k ,c ,dp[N] ,pre[N] ;

int main (void) {
    Read (n ,k ,c) ; dp[1] = pre[1] = c ;
    f (i ,2 ,n ,1) 
        dp[i] = (1ll * (c - 1) * pre[std :: max (1 ,i - k + 1)] % mod + (1ll * pre[i - 1] - 1ll * pre[std :: max (1 ,i - k + 1)] + mod) % mod) % mod ,
        pre[i] = (1ll * pre[i - 1] + 1ll * dp[i]) % mod ;
    //std :: cerr << dp[1] << ' ' << dp[2] << '\n' ;
    int ans = 0 ;
    f (i ,1 ,n ,1) ans = (1ll * ans + 1ll * dp[i]) % mod ;
    std :: cout << ans << '\n' ;
    return 0 ;
}
```

---

### 题解 7：题解：AT_abc279_g [ABC279G] At Most 2 Colors

- 作者：Wy_x（UID 735416）
- 发布时间：2025-10-10 22:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lpwiz9jk

## Solution：

对于本题，我们将染色视为填数。具体地，对于每个位置，染第 $i$ 种色视为填数 $i$。

观察题目，我们设 $dp[i][j]$ 表示前 $i$ 个数中，末尾相同的数**恰好**有 $j$ 个的合法方案数。

换言之，区间 $[i-j+1,i]$ 中的数全部相同，而若 $j \ne k-1$，还需满足 $a[i-j] \ne a[i]$。  

令 $j \le \min(i,k-1)$。若 $j> k-1 $，视为 $j=k-1$。$j$ 上界不设为 $k$ 的原因是 $dp[i][k]$ 不会参与后续转移，$k-1$ 就够用了。$j>k$ 同理。而且这样可以简化后续转移。


最终答案为 $ans=\sum_{j=1}^{k-1} dp[n][j]$。

----------------------------

设 $a[i]$ 表示第 $i$ 个数填 $a[i]$。

容易得到非边界情况的转移，就是在序列末尾增添一个与前 $j-1$ 个数相同的数，方案数不变：

$$dp[i][j]=dp[i-1][j-1]$$

边界情况：

$$dp[i][k-1]=dp[i-1][k-2]+dp[i-1][k-1]$$

我们最大只记录到 $k-1$，如果原先末尾已经有 $k-1$ 个相同的数，再加一个相同的数，末尾就有 $k$ 个相同的数，但我们视为 $k-1$ 个。

$$
\begin{equation*}
  \begin{aligned}
dp[i][1] &= \sum_{j=1}^{\min(i-1,k-2)}{dp[i-1][j]}+dp[i-1][\min(i,k-1)] \times (c-1) \\
           &= \sum_{j=1}^{\min(i-1,k-2)}{dp[i-1][j]}+dp[i-1][\min(i,k-1)]+dp[i-1][\min(i,k-1)] \times (c-2) \\ 
           &= \sum_{j=1}^{\min(i,k-1)}{dp[i-1][j]}+dp[i-1][\min(i,k-1)] \times (c-2) \\  
  \end{aligned}
\end{equation*}$$

现在末尾只有一个相同的数，有两种情况：当 $j < \min(i,k-1)$ 时，我们只能填 $a[i-j]$；当 $j = \min(i,k-1)$ 时，这个数可以填除 $a[i]$ 的所有数，也就是共 $c-1$ 种方案。

----------------------------

发现每次转移只会有 $dp[i][1]$ 和 $dp[i][k-1]$ 会发生实质性修改。由 $dp[i][j]=dp[i-1][j-1]$，考虑网格图表示。 

以 $n=7 , k=6$ 为例。**注意**红边转移时需要乘 $c-1$。

![](https://cdn.luogu.com.cn/upload/image_hosting/u5z03f4h.png)

可以转化为

![](https://cdn.luogu.com.cn/upload/image_hosting/kpliq14y.png)

这样我们按上图转移，每次至多只会有 $2$ 个 $dp$ 值会被修改，时间复杂度为 $O(n)$，可以通过。


设 $s=\sum_{j=1}^{\min(i,k-1)}{dp[i-1][j]}$。我们需要快速求出 $s$。

由第二张图可以发现，每次 $s$ 的变化量为 $dp[i][1]$。所以对于每个 $i$，我们只需要让 $s = s+dp[i][1] $ 即可。

$dp$ 的第一维可以省略。

注意，若省略第一维，$dp$ 数组空间要开两倍。

综上，这道题就做完了。

## Code：

```cpp
#include<bits/stdc++.h>
#define int long long

using namespace std;

inline int read()
{
	int x=0,c=getchar(),f=0;
	for(;c>'9'||c<'0';f=c=='-',c=getchar());
	for(;c>='0'&&c<='9';c=getchar())
		x=(x<<1)+(x<<3)+(c^48);
	return f?-x:x;
}
inline void write(int x)
{
	if(x<0) x=-x,putchar('-');
	if(x>9)  write(x/10);
	putchar(x%10+'0');
}

const int N=1<<20;
int n,k,c;
int dp[N<<1];
const int mod=998244353;

int ksm(int x,int p)
{
    int ans=1;
    for(int i=1;i<=p;i++) ans*=x,ans%=mod;
    return ans;
}

signed main()
{
    n=read();
    k=read();
    c=read();
    if(k==2||c==2) // 特判，防止不必要的锅
    {
        cout<<ksm(c,n)<<"\n";
        return 0;
    }
    // 左右边界，区间长度为 k-1
    int l=n,r=n+k-2;
    dp[l]=c;
    int sum=c;
    for(int i=2;i<=n;i++)
    {
        l--;
        r--;
        dp[l]=(dp[min(r+1,n)]*(c-2)+sum)%mod; // 更新 dp[i][1]
        dp[r]=(dp[r]+dp[r+1])%mod;  // 更新 dp[i][k-1]
        sum+=dp[l]; // sum 的变化量为 dp[i][1]
        sum%=mod;
    }

    int ans=0;
    for(int i=l;i<=r;i++) ans+=dp[i];
    cout<<ans%mod<<"\n";
	return 0;
}

/*


1 1 1
2 2 2
3 3 3

1 2 2
1 3 3
2 1 1
2 3 3
3 1 1
3 2 2

1 1 2
1 1 3
1 2 1
1 3 1
2 1 2
2 2 1
2 2 3
2 3 2
3 1 3
3 2 3
3 3 1
3 3 2


*/


```

---

### 题解 8：题解：AT_abc279_g [ABC279G] At Most 2 Colors

- 作者：wyyinput（UID 1077933）
- 发布时间：2025-07-19 12:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ov0qqq92

令 $f_i$ 表示涂到第 $i$ 个格子的方案数。先说结论：

$$
f_i = f_{i-1} \times 2 + f_{\max(1,i-(k-1))} \times (c-2)
$$

怎么得到的？分以下两种情况：

第一种：用两种颜色填涂。所以此时有两种涂法，贡献为 $f_{i-1} \times 2$。

第二种：这格不同于前 $k-1$ 格的颜色。为什么是前 $k-1$ 格？如果小于 $k-1$  格，那么在长度为 $k$ 的区间里有超过两种颜色，不符合题意。所以这格可以染 $c$ 种颜色。不过为了避免和情况一重复，此处只可以染 $c-2$ 种颜色。贡献为 $f_{\max(1,i-(k-1))} \times (c-2)$。

式子得证。自然，$f_1$ 的初值为 $c$。

式子比较好推，但为什么 $i-(k-1)$ 要和 $1$ 取 $\max$ 呢？

如果当前长度不足 $k-1$，那么第一个格子有 $c$ 种涂法，之后的格子有且仅有 $c-2$ 种涂法。为什么？如果之后的格子取剩下两种涂法，则和第一种情况重复。

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int mod=998244353;
int n,k,c;
ll f[1000001];
int main(){
	scanf("%d%d%d",&n,&k,&c);
	f[1]=c;
	for(int i=2;i<=n;i++){
		f[i]=(f[i-1]*2%mod+f[max(1,i-(k-1))]*(c-2)%mod)%mod;
	}
	printf("%lld\n",f[n]);
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc279/submissions/67764579)

---

### 题解 9：题解：AT_abc279_g [ABC279G] At Most 2 Colors

- 作者：正负君（UID 389884）
- 发布时间：2026-09-15 14:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6xs0zog0

线性 DP。

## 题意

请用 $c$ 种颜色对一个长为 $n$ 的序列染色，要求任意长为 $k$ 的区间的颜色不超过 $2$ 种，求最终的颜色序列方案数。

## 思路 

设 $f_i$ 为区间 $[1,i]$ 的染色方案。接下来分情况讨论（不妨先讨论 $i>k$ 的情况）：

- 当 $[i-k+1,i-1]$ 只有 $1$ 种颜色，那么就是 $i-k+1$ 的颜色，所以有 $f_{i-k+1}$ 的方案，然后 $i$ 还能填 $c$ 种颜色，所以有 $f_{i}\leftarrow f_{i-k+1}\times c$；
- 当 $[i-k+1,i-1]$ 有 $2$ 种颜色，其实就是总方案数 $f_{i-1}$ 减去 $1$ 种颜色的方案数 $f_{i-k+1}$，然后 $i$ 还可以填 $2$ 种，所以有 $f_i\leftarrow 2(f_{i-1}-f_{i-k+1})$。

再来看 $[1,k]$ 的答案怎么计算。问题简化成了 $i$ 个位置，选不超过 $2$ 个颜色填，问方案数。当有 $2$ 种颜色，首先选颜色的方案有 $\binom c 2$，然后相当于填 $01$ 串，共有 $2^i$ 种方案，但是不能算 $1$ 种颜色的方案，最后把 $c$ 加上。所以实际上是 $f_i\leftarrow \binom c 2(2^i-2)+c$，化简一下就是 $f_i\leftarrow c(c-1)(2^{i-1}-1)$。

综上所述，有 $f_i=\begin{cases}
c(c-1)(2^{k-1}-1),&1\le i\le k\\
f_{i-k+1}\times c+2(f_{i-1}-f_{i-k+1})&k< i\le n\\
\end{cases}$。$f_n$ 即为答案，时间复杂度为 $O(n)$。

::::success[代码]

```cpp line-numbers
#include<iostream>
#define int long long
using namespace std;
const int N=1e6+10,mod=998244353;
int n,k,c,m,f[N];
signed main()
{
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  cin>>n>>k>>c;
  f[0]=m=1;
  for(int i=1; i<=k; ++i,m=m*2%mod)f[i]=(c*(c-1)%mod*((m-1+mod)%mod)%mod+c)%mod;
  for(int i=k+1; i<=n; ++i)f[i]=(f[i-k+1]*c%mod+2*((f[i-1]-f[i-k+1]+mod)%mod)%mod)%mod;
  cout<<f[n]<<'\n';
  return 0;
}
```

::::

---

### 题解 10：题解：AT_abc279_g [ABC279G] At Most 2 Colors

- 作者：Gcend（UID 697932）
- 发布时间：2026-07-25 15:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oy5cu80e

简单 DP。

考虑令 $f_i$ 表示涂色到第 $i$ 位的方案数。

考虑转移，有两种情况。

第一种，前 $k-1$ 个位置都是同一种颜色，那么 $f_i=f_{i-k+
1}\times C$。

第二种，前 $k-1$ 个位置有两种颜色。  
两种颜色的方案不好求，可以容斥，转化成所有方案减去只有一种颜色的方案，即 $f_{i-1}-f_{i-k+1}$。  
所以 $f_i=2\times (f_{i-1}-f_{i-k+1})$。

把两个式子合起来，$f_i=2\times f_{i-1}+(C-2)\times f_{i-k+1}$。

如果 $C=1$，就特判。

做完了。

:::success[code]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+10,p=998244353;
int f[N];
signed main(){
    int n,k,c;
    cin >>n>>k>>c;
    f[1]=c;
    if(c==1){
        cout <<1;
        return 0;
    }
    for(int i=2;i<=n;i++) f[i]=(2ll*f[i-1]%p+f[max(1ll,i-k+1)]*(c-2)%p)%p;
    cout <<f[n];
    return 0;
}
```

:::

---

### 题解 11：题解：AT_abc279_g [ABC279G] At Most 2 Colors

- 作者：kind_Ygg（UID 926886）
- 发布时间：2026-07-25 15:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7fypb6j1

### 前言
这篇题解的转移方程和目前的第一篇题解没有区别，只是在其基础上加以详细解释，~~我不会告诉你我这道题想了 1h，同学又给我讲了一遍才懂~~。
### 题意
在一个长度为 $n$ 的序列中，可以用 $c$ 种颜色给每个地方进行染色，对于任意一个染色方案，其中任意的一段长度为 $k$ 的区间中的颜色最多 2 种，求解方案数。
### 思路
套路的，设 $f_i$ 为前 $i$ 个位置的方案数是多少。接下来，我们来进行分类讨论：  
1. 对于 $[i-k+1,i-1]$ 中有一种颜色
2. 对于 $[i-k+1,i-1]$ 中有两种颜色

这个分讨是显然的。考虑对于两种情况写出转移式

第一种，我们有
$$f_i=f_{i-k+1}\times c$$
这很好理解，就是用 $i-k+1$ 这个位置上的颜色将 $[i-k+1,i-1]$ 这一段全部染成这一种颜色，对于最后位置 $i$ 显然可以乱填。但有的同学就会问了，为什么不能从 $f_{i-k}$
 转移过来呢，那 $f_i=f_{i-k}\times c^2$ 也就是对于 $[i-k+1,i-1]$ 和 $[i,i]$ 分别染色。但是，若是这样染色的话是没有正确性的，为什么呢？对于我们的那个转移式，我们已经知道 $i-k+1$ 这一位填的是什么了，并且这个状态是合法的（不是合法的我们也不会转移过来），那么我们将后面这一段全部填成与 $i-k+1$ 相同的颜色，区间从 $[i-2k+2,i-k+1]$ 不断向右移，这个区间的颜色数一定是单调不升的（可以自己画图理解），所以这些状态一定是合法的。而后面那个转移式子，实际上是可能在 $dp_j|i-k+2\le j\le i-1$ 这一段有不合法的，我们不能确保中间的颜色数是单调不升的。

对于第二种，我们有：
$$ f_i=(f_{i-1}-f_{i-k+1})\times 2$$

首先先来解决为什么容斥不是 $f_{i-1}-f_{i-k}$ 这种差分，$f_{i-1}$ 代表的是对于 $[i-k+1,i-1]$ 这一段不管颜色数量（是一种还是两种）的染色方案，而 $f_{i-k+1}$ 可以理解成将 $[i-k+1,i-1]$ 这一段全部染成和 $i-k+1$ 相同的颜色的方案数。我们发现这一减实则使用容斥求得将 $[i-k+1,i-1]$ 这一段用两种颜色混染的方案数，对于 $i$ 这个位置用这两种颜色染色即可，所以系数是 $2$。

特别的，$f_1=c$。
### AC code
```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
const int N=1e6+5;
const int mod=998244353;
int n,k,c;
int f[N];
signed main()
{
    cin>>n>>k>>c;
    f[1]=c;
    for(int i=2;i<=n;i++)
        f[i]=(f[max(i-k+1,1ll)]*c%mod+(f[i-1]-f[max(i-k+1,1ll)])*2%mod+mod)%mod;
    cout<<f[n]<<'\n';
    return 0;
}
```
注意：当 $i-k+1<1$ 时替换成 1。

---

### 题解 12：【题解】AT_abc279_g [ABC279G] At Most 2 Colors

- 作者：Xlon_WU（UID 958002）
- 发布时间：2025-10-18 22:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t73c8gr7

参考了另一篇题解，并作了一些补充。

设 $f_{i,j}$ 表示考虑前 $i$ 位，$j\sim i$ 颜色相同，且 $j-1$ 与 $i$ 颜色不同，合法方案数。

对于 $j<i$，则 $i$ 和 $i-1$ 必须染相同色，只能从 $f_{i-1,j}$ 转移；

对于 $j=i$，即 $i$ 和 $i-1$ 必须染不同色，所有 $f_{i-1,j'}$ 都能产生贡献：

- 对于和 $i$ 距离超过 $m$ 的 $j'$，随便染和 $i-1$ 不同的颜色都行，贡献为 $f_{i-1,j'}\times (c-1)$；

- 对于和 $i$ 距离小于等于 $m$ 的 $j'$，只能染成 $j'-1$ 的颜色，贡献为 $f_{i-1,j'}$。

列出式子：

$$
f_{i,j}=
\begin{cases}
f_{i,j-1},&j<i,\\
\left(\sum\limits_{j=1}^{i-m+1}f_{i-1,j'}\times (c-1)\right)+\left(\sum\limits_{j=i-m+2}^{i-1} f_{i-1,j'}\right),&j=i
\end{cases}
$$

直接按照这个式子 dp 是 $O(n^2)$ 的可以发现对于 $j<i$ 的情况直接继承 $i-1$ 的答案，每次只要更新 $j=i$ 的情况，所以第一维直接扔掉；$j=i$ 可以使用前缀和计算 $f$ 一段区间的和，每次转移只要 $O(1)$，故总时间复杂度 $O(n)$。

```cpp
#include <bits/stdc++.h>
#define mem(a,v) memset(a,v,sizeof(a))
#define endl '\n'
#define FILE(x) freopen(x".in","r",stdin),freopen(x".out","w",stdout);
#define pii pair<int,int>
#define pll pair<long long,long long>
#define st first
#define nd second
#define pb push_back
using namespace std;
using ll=long long;
using lld=long double;
const int N=5e6+10;
const ll mod=998244353;
ll n,k,c;
ll f[N],g[N]; // g 是前缀和数组
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n>>k>>c,f[1]=g[1]=c;
    for(ll i=2;i<=n;i++){
        ll l=max(i-k+1,1ll);
        f[i]=(g[i-1]-g[l]+g[l]*(ll)(c-1)%mod)%mod,
        (f[i]+=mod)%=mod,
        g[i]=(g[i-1]+f[i])%mod;
    }
    cout<<g[n];
    return 0;
}
```

---

### 题解 13：题解：AT_abc279_g [ABC279G] At Most 2 Colors

- 作者：OrinLoong（UID 539345）
- 发布时间：2025-02-21 14:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3o2mcq2x

## ATB279G At Most 2 Colors 学习笔记
[Luogu Link](https://www.luogu.com.cn/problem/AT_abc279_g)

### 前言
参考文献：[这位巨佬的题解](https://www.luogu.com.cn/article/mxgp9phe)

### 题意简述
现在有一行 $N$ 个格子和 $C$ 种颜色。每一个格子都需涂 $C$ 种颜色中的一种，并且任意相邻的 $K$ 个格子最多有两种不同的颜色。

问有多少种染色方案。答案对 $998244353$ 取模。

$2\le K\le N\le 10^6,1\le C\le 10^9$。

### 做法解析
看到一行上相邻格子这种玩意不难往连续段DP方向想。设 $f_{i,j}$ 表示前 $i$ 个格子中，$[j,i]$ 颜色相同，$A_{j-1},A_j$ 相异的合法方案数。

那么转移方程呢？有：
$$f_{i,j}=f_{i-1,j}[j<i]$$
$$f_{i,i}=\big(\sum_{j=i-k+2}^{i-1} f_{i-1,j}\big)+\big(\sum_{j=1}^{i-k+1}f_{i-1,j}\times (c-1)\big)$$

怎么理解这两个式子呢？作为连续段 dp，我们肯定要按照新开一段与否讨论。

如果不新开一个颜色段，也就是 $A_i=A_{i-1}$ 时，$f_{i,j}$ 就直接继承了 $f_{i,j-1}$——我往这长为 $K$ 的窗口里多塞一个和原来段尾相同的颜色，合法性一定有保证。

如果新开一个颜色段，我们又要分两种情况讨论：
+ 如果之前的那个颜色段足够长，也就是有 $i-j'+1\ge K$，即 $j'\le i-K+1$ 时，新的窗口中只会有那一大段 $A_{i-1}$ 色和一个 $A_i$ 色。那么 $A_i$ 的颜色就有 $c-1$ 种选择。对应的就是上文 $\sum_{j=1}^{i-k+1}f_{i-1,j}\times (c-1)$。
+ 如果之前的那个颜色段不够长，也就是说 $j'>i-K+1$，那么当前的窗口最左端就还有异于 $A_{i-1}$ 的一种颜色，$A_i$ 只能涂上这种颜色。对应的就是上文 $\sum_{j=i-k+2}^{i-1} f_{i-1,j}$。

好了我们已经会 $N^2$ 做法了。我们又发现 $f$ 的第一维**完全**可以通过前缀和去掉。然后就 $O(N)$ 了！

### 代码实现
这个前缀和似乎和平时见到的不太一样……？

这里的下标到底是原来的 $i$ 还是 $j$？

实际上，你再仔细看看上面那个式子，你就会发现所有 $j\neq i$ 的状态都可以等于那个 $j=i$ 的状态，所以我们只用记录所有 $f_{i,i}$ 就够了，也就是说只有一维下标是有用的，所以这里只记录一维。

```cpp
#include <bits/stdc++.h>
using namespace std;
namespace obasic{
    typedef long long lolo;
    template <typename _T>
    void readi(_T &x){
        _T k=1;x=0;char ch=getchar();
        for(;!isdigit(ch);ch=getchar())if(ch=='-')k=-1;
        for(;isdigit(ch);ch=getchar())x=(x<<3)+(x<<1)+ch-'0';
        x*=k;return;
    }
    template <typename _T>
    void writi(_T x){
        if(x<0)putchar('-'),x=-x;
        if(x>9)writi(x/10);
        putchar(x%10+'0');
    }
};
using namespace obasic;
const int MaxN=1e6+5,Mod=998244353;
lolo N,K,C,f[MaxN],g[MaxN];
int main(){
    readi(N),readi(K),readi(C);
    f[1]=g[1]=C;
    for(int i=2;i<=N;i++){
        lolo x=max(i-K+1,1ll);
        f[i]=(g[i-1]-g[x]+g[x]*(C-1)%Mod+Mod)%Mod;
        g[i]=(g[i-1]+f[i])%Mod;
    }
    writi(g[N]);
    return 0;
}
```

### 反思总结
善于观察式子，可能只有一维下标有用。
见到一个序列填东西，连续多少有限制，考虑连续段 dp。

---

### 题解 14：abc279g 解题报告（杂题选做）

- 作者：Hoks（UID 551100）
- 发布时间：2024-04-22 17:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ntdmy3ux

## 前言
很巧妙的题，有意思。

摘自 [杂题选做](https://www.luogu.com.cn/training/499842)。
## 思路分析
$n\le10^6$ 的计数题，主观感觉就是 $O(n)$ 的 dp。

考虑设计 $f_i$ 表示填到方格 $i$ 的方案数。

那么可以对 $i$ 这个格子进行分类讨论：
1. 前 $k-1$ 个格子已经填了两种不同的颜色。

   此时 $i$ 这个格子只能填这两种颜色之一，所以答案先加上 $f_{i-1}\times2$。
   
  	但是这样显然会计算重复，因为 $f_{i-1}$ 中还包括只染一种颜色的方案。
    
   不难发现只染一种颜色的方案数为 $f_{i-k+1}$，因为我们可以把他的最后一个格子颜色复制 $k-2$ 次拼接得到长度为 $k-1$ 的同色后缀。
   
  	那么这种方式的转移即为 $f_i\leftarrow 2\times(f_{i-1}-f_{i-k+1})$。
2. 前 $k-1$ 个格子只填了一种颜色。

   此时的方案数即为 $f_{i-k+1}$，而 $i$ 这个格子填什么都行，所以有 $c$ 种方案。
   
   简单得到方程式为 $f_i\leftarrow c\times f_{i-k+1}$。

接着来考虑预处理，因为上述两个方程式都是建立在 $i-k+1\ge1$ 的前提下的，所以要预处理出 $i\le k$ 的情况。

因为 $k$ 个方格中最多只能选两种颜色，所以其实就是一个组合问题，总方案数即为 $\binom{c}{2}2^i$。

但是这样会重复计算只选取一种颜色的情况，所以要减去 $c\times(c-2)$。

那就得到了 $f_i=\binom{c}{2}2^i-c\times(c-2),(i\le k)$。

实现时考虑偷懒，直接从 $f_{n+2}$ 开写来避免 $i-k+1<0$。

接着来合并方程式，首先我们有的方程式是：
$$ f_i=\left\{
\begin{matrix}
 f_i=2\times f_{i-1}+(c-2)\times f_{i-k+1},i>k \\
 f_i=\binom{c}{2}2^i-c\times(c-2),(i\le k)
\end{matrix}
\right.
$$

简单合并一下就可以得到：
$$f_i=2\times f_{i-1}+(c-2)\times f_{i-k+1}+c\times(c-1),i\ge2$$

其中当 $i<k$ 时，$f_{i-k+1}=0$，刚好都符合条件。

仔细观察下就会发现这个方程式还有漏洞，随便代入一个 $i=2$ 的时候，算出来的值即为 $c\times(c-1)$，正确答案应为 $c^2$。

刚好相差了一个 $c$。

不难发现这样合并之后每一项都会刚好差一个 $c$。

因为虽然每次 $f_i\times2$ 导致答案相差 $2\times c$，但比起原方程式加上的 $c\times(c-2)$，又加上了 $c\times(c-1)$，补回了差距。

所以这个式子求出来的答案刚好每项相差 $c$，直接给最后答案额外加 $c$ 即可。

记得取模。
## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+10,INF=0x3f3f3f3f3f3f3f3f,mod=998244353;
int n,k,c,f[N<<1];
namespace Fast_IO
{
    static char buf[1000000],*paa=buf,*pd=buf,out[10000000];int length=0;
    #define getchar() paa==pd&&(pd=(paa=buf)+fread(buf,1,1000000,stdin),paa==pd)?EOF:*paa++
    inline int read()
    {
        int x(0),t(1);char fc(getchar());
        while(!isdigit(fc)){if(fc=='-') t=-1;fc=getchar();}
        while(isdigit(fc)) x=(x<<1)+(x<<3)+(fc^48),fc=getchar();
        return x*t;
    }
    inline void flush(){fwrite(out,1,length,stdout);length=0;}
    inline void put(char c){if(length==9999999) flush();out[length++]=c;}
    inline void put(string s){for(char c:s) put(c);}
    inline void print(int x)
    {
        if(x<0) put('-'),x=-x;
        if(x>9) print(x/10);
        put(x%10+'0');
    }
    inline bool chk(char c) { return !(c>='a'&&c<='z'||c>='A'&&c<='Z'||c>='0'&&c<='9'); }
    inline bool ck(char c) { return c!='\n'&&c!='\r'&&c!=-1&&c!=' '; }
    inline void rd(char s[],int&n)
    {
        s[++n]=getchar();
        while(chk(s[n])) s[n]=getchar();
        while(ck(s[n])) s[++n]=getchar();
        n--;
    }
}
using namespace Fast_IO;
signed main()
{
    n=read(),k=read(),c=read();
    for(int i=n+2;i<=(n<<1);i++) f[i]=((f[i-1]<<1)+(c-2)*f[i+1-k]+c*(c-1))%mod;
    print((f[n<<1]+c)%mod);
    genshin:;flush();return 0;
}
```

---

