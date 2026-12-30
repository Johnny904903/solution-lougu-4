# AT_abc423_f [ABC423F] Loud Cicada

- 难度：提高+/省选−（difficulty=5）
- 标签：组合数学, 容斥原理
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc423_f

## 题目描述

AtCoder 岛上有 $N$ 种蝉。第 $i$ 种蝉（$1 \leq i \leq N$）只有在年份是 $A_i$ 的倍数时才会发生大爆发。

在第 $1$ 年到第 $Y$ 年的 $Y$ 年中，求恰好有 $M$ 种蝉发生大爆发的年份有多少个。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $M$ $Y$ $A_1$ $\cdots$ $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3 2 16
4 2 3
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
2 1 122333444422333
1429 73651
```

### 样例输出 #2

```text
87266392324
```

### 样例输入 #3

```text
20 3 832725971730072237
19639596380058 49098990950145 32732660633430 114564312217005 68738587330203 45825724886802 252041486877411 180029633483865 108017780090319 72011853393546 468077047058049 297867211764213 212762294117295 127657376470377 85104917646918 723391799998803 612100753845141 389518661537817 278227615384155 166936569230493
```

### 样例输出 #3

```text
24231
```

## 提示

### 样例解释 1

在第 $1$ 年到第 $16$ 年，每种蝉发生大爆发的年份如下：

- 第 $1$ 种蝉在 $4,8,12,16$ 年发生大爆发。
- 第 $2$ 种蝉在 $2,4,6,8,10,12,14,16$ 年发生大爆发。
- 第 $3$ 种蝉在 $3,6,9,12,15$ 年发生大爆发。

在 $1$ 到 $16$ 年中，恰好有两种蝉大爆发的年份共有 $4$ 次，分别是 $4,6,8,16$ 年。

### 样例解释 2

答案可能无法用 32 位整数存下。

### 样例解释 3

输入数值可能无法用 32 位整数存下。

### 约束条件

- $1 \leq M \leq N \leq 20$
- $1 \leq Y \leq 10^{18}$
- $1 \leq A_i \leq 10^{18}$（$1 \leq i \leq N$）
- 所有输入数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：AT_abc423_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-09-18 21:18
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/t9ddv3pt

嗯这题不难。

其实很显然的，由于 $n$ 和 $m$ 都只有 $20$ 的数量级那么暴力是完全可以的。即，支持指数复杂度。

那就很简单了啊！可以考虑类似状压的，枚举当前爆发的蝉的分布情况。然后算出爆发了多少只蝉，记为 $cnt$。

如果 $cnt<m$ 那么显然这种情况对最终答案毫无贡献——爆发的蝉的只数都够不到要求只数的边呐，怎么可能会产生答案呢？

剩下的就是 $cnt \ge m$ 的情况咯。当然，得先算出当前选中的这些蝉的爆发时间周期的最小公倍数，即 $\operatorname{lcm}$。如果计算 $\operatorname{lcm}$ 的中途发现数值已经超过 $K$ 了，那么 OK，用一个 $vis$ 变量记录下来，然后 `break`。如果记录了 $vis$ 说明什么？说明这些类型的蝉不可能在 $K$ 年及以前同时爆发。那么也是没有贡献的，跳过好了。

算完 $\operatorname{lcm}$（以下为了方便描述，定义算出来的最小公倍数为 $lcm$）后就是重要的计算环节啦！首先处理简单的，如果 $cnt = m$，那么很简单，直接让 $ans \to ans + \lfloor \frac{K}{lcm} \rfloor$ 即可。

但是如果 $cnt > m$，那么对不起，复杂一些。咱得上组合数！具体的，我们要从这 $cnt$ 只蝉里边挑出 $m$ 只才是正确答案，因此还有 $\binom{cnt}{m}$ 的系数啦。由于范围比较小，可以用杨辉三角预处理一下。

但是显然不能所有都加，也不能所有都减，要不然答案会爆炸。手玩几组小数据可以发现这与 $cnt-m$ 的奇偶性有关。具体的，如果其是一个奇数，那么这里就要用减法；如果其是一个偶数，那么这里就要用加法。

稍微理解一下，当差为 $0$ 的时候是加法，那么差为 $1$ 的时候当然就是减法咯，然后又是加法、减法、加法、减法……容易发现奇数都是减，偶数都是加。

加或减的具体内容当然就是 $\lfloor \frac{K}{lcm} \rfloor \times \binom{cnt}{m}$ 啦。

然后本题就结束了……吗？不不不，并没有！

因为数据范围比较大，虽然最终答案不会爆炸，但是中途计算的过程中可能会爆 `long long`。但是不需要高精，只需要简单开个 `__int128` 就行啦。

代码不长哟。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define fr first
#define se second
#define pb push_back
using namespace std;
const int N = 25;
LL m,n,Y,a[N],Ans;
__int128 c[N][N],Sum;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
LL Count(LL x){LL c=0;while(x)c+=x%2,x/=2;return c;}
__int128 GCD(__int128 x,__int128 y){
    if(x<y)swap(x,y);
    return (!y?x:GCD(y,x%y));
}
__int128 LCM(__int128 x,__int128 y){
    if(!x||!y)return max(x,y);
    return x*y/GCD(x,y);
}
int main(){
    n=read(),m=read(),Y=read();
    for(LL i=1;i<=n;i++)a[i]=read();
    c[0][0]=1;for(LL i=1;i<=n;i++){
        c[i][0]=1,c[i][i]=1;
        for(LL j=1;j<n;j++)c[i][j]=c[i-1][j]+c[i-1][j-1];
    }
    for(LL st=0;st<(1<<n);st++){
        LL cnt=Count(st);
        if(cnt<m)continue;
        __int128 lcm=0;
        LL tmp=st;bool vis=0;
        for(LL i=1;i<=n;tmp/=2,i++){
            if(tmp%2)lcm=LCM(lcm,a[i]);
            if(lcm>Y){vis=1;break;}
        }
        if(vis)continue;
        if(cnt==m)Sum+=(Y/lcm);
        else if((cnt-m)%2==1)Sum-=Y/lcm*c[cnt][m];
        else Sum+=Y/lcm*c[cnt][m];
    }
    Ans=Sum;cout<<Ans<<"\n";
    return 0;
}
```

如果觉得本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc423_f [ABC423F] Loud Cicada

- 作者：wing_heart（UID 542128）
- 发布时间：2025-09-25 11:02
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/k9vqrr8u

# [F - Loud Cicada](https://www.luogu.com.cn/problem/AT_abc423_f)

[更好的阅读体验](https://www.cnblogs.com/wingheart/p/19093140)

## 题意

给你 $n$ 个数 $a_i$，问有多少个 $x \in [1,Y]$ 满足 $a_i \mid x$ 的 $i$ 的个数等于 $m$。

$n ,m \le 20, a_i,Y \le 10^{18}$。

## 思路

$a_i \mid x$ 的 $x$ 有 $\lfloor \frac{Y}{a_i} \rfloor$ 个。

显然可以枚举 $i$ 的集合 $S$，然后计算 $\lfloor \frac{Y}{\text{lcm}(a_i ,i\in S)} \rfloor$。

然后算容斥系数。

容斥系数可以手推出来：

设 $f_k$ 表示 $|S| = k$ 的容斥系数。

假设 $m=2$。

$f_2 = 1$。

$|S|=3$ 的方案应该总共被计算 $0$ 次，现在已经被计算了 $\binom{3}{2}$ 次，所以 $f_3 = - \binom{3}{2}$。

$|S|=4$ 的方案应该总共被计算 $0$ 次，现在已经被计算了 $\binom{4}{2} - \binom{3}{2} \binom{4}{3}$ 次，所以 $f_4 = -\binom{4}{2} + \binom{3}{2} \binom{4}{3}$。

即 $f_m=1, f_k = - \sum_{i=m}^{k-1} \binom{k}{i} f_i$。

于是就可以 $O(2^n n + n^2)$ 做了。

------------

> 注意，本段全是废话：

什么广义容斥原理、什么莫比乌斯变换，我完全看不懂啊，原来的定理如何证明和怎么运用到这题都不懂，有空必须学习一下，数学实在是太差了。

注意一些爆 long long 的问题。甚至会爆 __int128。我的解决方法是计算过程对一个大质数取模，因为最终答案显然 $< Y$，所以是正确的吧（？。

> 注意上面这个是错的。

但是亲爱的，你告诉我，只 WA 一个 `01-02.txt` 是什么意思？

似乎在学术版看到了和我一样的做法。为啥直接用 __int128 是对的啊？

反正能过，就直接用 __int128 吧。

-------------

大神们都说这是二项式反演，我苦思冥想不能理解。那么我们使用二项式反演推一推。

唉，AI 还是太强了，就是理解能力有点奇怪。

设 $f_k$ 表示恰好有 $i$ 个 $a_i$，$a_i\mid x$ 的 $x$ 的个数。

答案就是 $f_m$。

但是 $f_k$ 不好求。

设 $g_k$ 表示满足至少有 $k$ 个 $a_i$，$a_i \mid x$ 的 $x$ 的个数。

$$
g_i = \sum_{j\ge i} f_j
$$

但是 $g_k$ 也不好求。

设 $h_k = \sum_{|S| = k} \lfloor \frac{Y}{\text{lcm}(a_i ,i\in S)} \rfloor$。考虑 $h_k$ 算重了多少。

一个有 $c$ 个 $a_i \mid x$ 的 $x$ 会被算 $\binom{c}{k}$ 次。

所以：

$$h_i = \sum_{j \ge i} \binom{j}{i} f_j$$

然后根据二项式反演，有；

$$
f_i = \sum_{j \ge i} (-1)^{j-i} \binom{j}{i} h_j
$$

------------

证明二项式反演：

感谢 @[CuteNess](https://www.cnblogs.com/CuteNess/) 的帮助！

$F_S$ 表示恰好 $i \in S, a_i \mid x$ 的 $x$ 的个数。

$G_S$ 表示 $\forall i \in S, a_i \mid x$ 的 $x$ 的个数。$G_S = \lfloor \frac{Y}{\text{lcm}(a_i ,i\in S)} \rfloor$。

那么 $G_S = \sum_{S \subseteq T} F_T$。

然后子集反演，得到 $F_S = \sum_{S \subseteq T} (-1)^{|T|-|S|} G_T$。

$$
\begin{aligned}
f_k & = \sum_{|S| = k} F_S \\
& = \sum_{|S| = k} \sum_{S \subseteq T} (-1)^{|T|-|S|} G_T \\
\end{aligned}
$$

$h_j = \sum_{|S| = j} G_S$。

一个大小为 $j$ 的 $T$ 就会被 $\binom{j}{k}$ 个 $S$ 算到。

所以 $f_k = \sum_{j \ge k} (-1)^{j-k} G_T$。

## code

```cpp
#include<bits/stdc++.h>
#define sf scanf
#define pf printf
#define rep(x,y,z) for(int x=y;x<=z;x++)
#define per(x,y,z) for(int x=y;x>=z;x--)
using namespace std;
typedef long long ll;
typedef __int128 lll;
namespace wing_heart {
	constexpr int N=21;
	int n,m;
	ll a[N],s;
	ll gcd(ll a,ll b) { return b ? gcd(b,a%b) : a; }
	ll getlcm(int t) {
		lll p=1;
		rep(i,1,n) if((t>>(i-1))&1) {
			p=(lll)p*a[i]/gcd(p,a[i]);
			if(p>s) return -1; 
		}
		return p;
	}
	lll ans;
	ll c[N][N];
    void main() {
		sf("%d%d%lld",&n,&m,&s);
		rep(i,1,n) sf("%lld",&a[i]);
		c[0][0]=1;
		rep(i,1,n) {
			c[i][0]=1;
			rep(j,1,i) c[i][j]=c[i-1][j-1]+c[i-1][j];
		}
		rep(i,1,(1<<n)-1) {
			int k=__builtin_popcount(i);
			if(k<m) continue;
			ll lcm=getlcm(i);
			if(lcm==-1) continue;
			ll op = (k-m)&1 ? -1 : 1;
			ans+=(lll)op*c[k][m]*(s/lcm);
		}
		pf("%lld\n",(ll)ans);
    }
}
int main() {
    #ifdef LOCAL
    freopen("in.txt","r",stdin);
    freopen("my.out","w",stdout);
    #endif
    wing_heart :: main();
}
```

---

### 题解 3：solution - AT_abc423_f

- 作者：littlebug（UID 541634）
- 发布时间：2025-09-14 22:13
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/33p934l5

> 组合意义天地灭，代数推导保平安！

因为不会容斥，所以采取了更无脑的反演做法。

---

注意到 **exactly** $M$，所以显然是二项式反演。

套路地，令 $f_n$ 为恰好满足 $n$ 条限制的方案数，$g_n$ 为至少 $n$ 条限制的方案数，则：

$$
\begin{aligned}
g_n & = \sum _{i=n} ^N \binom i n f_i \\
f_n & = \sum _{i=n} ^N (-1)^{i-n} \binom i n g_i
\end{aligned}
$$

然后求 $g_i$，枚举原序列每个大小为 $i$ 的子集 $S$，有：

$$
g_i = \sum _{|S|=i} \left\lfloor \frac k {{\rm lcm} _{x \in S} \{x\}} \right\rfloor
$$

于是：

$$
f_n = \sum _{|S| \ge n} (-1)^{|S|-n} \binom {|S|} n \left\lfloor \frac k {{\rm lcm} _{x \in S} \{x\}} \right\rfloor
$$

显然可以 $O(2^n)$ 枚举每个子集 $S$ 求。

---

注意开 int128，以及实时判断 $\rm lcm$ 是否 $\ge Y$。

代码：

```cpp
// === / 走吧 就算我们无法让大雨停下 还有我 陪你在雨里放肆奔跑啊 / ===

int n,m,k,a[N],g[N],l[(1<<20)+712],C[30][30];

il void solve()
{
	read(n,m,k),_::r(a-1,n);
	
	rep(i,0,29)
	{
		C[i][0]=C[i][i]=1;
		rep(j,1,i-1) C[i][j]=C[i-1][j-1]+C[i-1][j];
	}
	
	int f=0,po;
	l[0]=1;
	rep(s,1,(1<<n)-1)
	{
		l[s]=lcm(l[s-(s&-s)],a[__builtin_ctz(s)]);
		if(l[s]>k) l[s]=-1;
		if(l[s]<0 || (po=popc(s))<m) continue;
		
		f+=(int)C[po][m]*(po-m&1?-1:1)*(k/l[s]);
	}
	
	write(f);
}
```

---

华风夏韵，洛水天依！

---

### 题解 4：AT_abc243_f 题解

- 作者：stripe_python（UID 928879）
- 发布时间：2025-09-15 20:35
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/5f8bgy3i

闲话：感谢这场的 F 属于本人的讲课内容，直接秒掉喜提 rk280，可惜未能 AK。

二项式反演做法。

## 二项式反演

这部分内容摘自 [OI 中的数学基础](https://stripepython.github.io/2025/08/05/OI%20%E4%B8%AD%E7%9A%84%E6%95%B0%E5%AD%A6%E5%9F%BA%E7%A1%80/)中组合数学部分。

如果某些计数问题的限制是“某些物品恰好若干个”，就可以考虑使用二项式反演。

设 $f_n$ 表示恰好使用 $n$ 个不同元素形成特定结构的方案数，$g_n$ 表示从这 $n$ 个不同元素中选出若干个元素形成特定结构的方案数。

已知 $f_n$ 求 $g_n$ 是简单的，枚举选出多少个元素有
$$
g_n=\sum_{i=0}^{n} C_n^i f_i
$$
反着做却是困难的，这个过程就叫**二项式反演**。有公式：
$$
f_n=\sum_{i=0}^{n} C_n^i (-1)^{n-i}g_i
$$
二项式反演的作用就是把“恰好”转化为“钦定”。

:::success[证明]
> 组合意义天地灭，代数推导保平安。

我们先给出一个引理
$$
C_n^r C_r^k=C^k_n C^{r-k}_{n-k}
$$
组合意义和代数推导都易证。

把上述式子展开：
$$
\begin{aligned}
f_n&=\sum_{i=0}^{n} C_n^i (-1)^{n-i} [\sum_{j=0}^{i} C_i^j f_j]\\
&=\sum_{i=0}^{n} \sum_{j=0}^{i} C_n^i C_i^j (-1)^{n-i} f_j \\
&= \sum_{j=0}^{n} \sum_{i=j}^{n} C_n^i C_i^j (-1)^{n-i} f_j \\
&= \sum_{j=0}^{n} [f_j \times \sum_{i=j}^{n} C_n^i C_i^j (-1)^{n-i} ]
\end{aligned}
$$
根据引理可得
$$
\begin{aligned}
f_n&=\sum_{j=0}^{n} [f_j \times \sum_{i=j}^{n} C_n^j C_{n-j}^{i-j} (-1)^{n-i} ]\\
&=\sum_{j=0}^{n} [C_n^j f_j \times \sum_{i=j}^{n}C_{n-j}^{i-j} (-1)^{n-i} ]\\
\end{aligned}
$$
作换元，令 $k=i-j$，则 $i=k+j$，即有
$$
\begin{aligned}
f_n&=\sum_{j=0}^{n} [C_n^j f_j \times \sum_{k=0}^{n-j}C_{n-j}^{k} (-1)^{n-j-k} ]\\
&=\sum_{j=0}^{n} [C_n^j f_j \times \sum_{k=0}^{n-j}C_{n-j}^{k} (-1)^{n-j-k}1^k ]
\end{aligned}
$$

当且仅当 $n=j$ 时 $\sum_{k=0}^{n-j}C_{n-j}^{k} (-1)^{n-j-k}1^k$ 为 $1$，故：
$$
f_n=f_n
$$
证毕。
:::

## 题解

回到本题。设 $g_x$ 表示钦定 $x$ 种蝉爆发的方案数。状压枚举集合 $S$，则

$$
g_x=\sum _{\operatorname{popcount}(S) = x} \lfloor \dfrac{Y}{\operatorname{lcm}_{i \in S} a_i} \rfloor
$$

解释一下，对于集合 $S$ 中的所有元素 $i$，求出 $a_i$ 的最小公倍数，则集合 $S$ 中的所有蝉爆发的充要条件就是年份为最小公倍数的倍数。在 $Y$ 以内共有 $\lfloor \dfrac{Y}{\operatorname{lcm}_{i \in S} a_i} \rfloor$ 个年份。

然后二项式反演启动：

$$
f_m=\sum_{i=m}^{n} C_m^i (-1)^{i}g_i
$$

做完了。复杂度 $O(n2^n)$，杨辉三角 $O(n^2)$ 预处理组合数即可。注意 $\operatorname{lcm}$ 最好开个 `__int128`。

## 代码

```cpp
#define popcount __builtin_popcount
const int N = 25;
int n, m;
long long y, a[N], g[N], c[N][N];

void _main() {
	cin >> n >> m >> y;
	for (int i = 1; i <= n; i++) cin >> a[i];
	for (int i = 0; i <= n; i++) c[i][0] = 1, c[i][i] = 1;
	for (int i = 0; i <= n; i++) {
		for (int j = 1; j < i; j++) c[i][j] = c[i - 1][j] + c[i - 1][j - 1];
	}
	for (int s = 0; s < (1 << n); s++) {
		__int128 x = 1;
		for (int i = 1; i <= n; i++) {
			if (s >> (i - 1) & 1) x = x / __gcd<__int128>(x, a[i]) * a[i];
			if (x > y) break;  // 注意这句
		} g[popcount(s)] += y / x;  
	}
	long long res = 0;
	for (int i = m; i <= n; i++) {
		if ((m - i) & 1) res -= c[i][m] * g[i];
		else res += c[i][m] * g[i];
	} cout << res;
}
```

---

### 题解 5：题解：AT_abc423_f [ABC423F] Loud Cicada

- 作者：gw2204（UID 1213511）
- 发布时间：2026-10-27 16:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b731lgb9

#### solution

处理这题时，考虑一个常见的小技巧，令 $ans1$ 表示选中个数大于等于 $M$ 个的年份，令 $ans2$ 表示选中个数大于等于 $M+1$ 个的年份，那么最终答案就是 $ans1 - ans2$

现在思考大于等于 $M$ 个的年份个数怎么处理，不难想到容斥，从选 $M$ 个开始枚举到选 $N$ 个。考虑容斥的本质，就是排除掉多余的贡献，让每一位贡献都是 **1** 。我们让系数 $f_x$ 表示选了 $x$ 个数 $(x \ge M)$ ，最小公倍数为 $lcm$ ，该情况在容斥时对最终结果贡献为 $f_x* \lfloor \frac{Y}{lcm} \rfloor$

现在思考这个 $f_x$ 要怎么求，初始时 $f_M = 1$ ，因为是从选 $M$ 个开始考虑的。之后 $f_x = 1 - \sum\limits_{i=M}^{x-1} \binom{x}{i}*f_i$ ，这条公式表示对于一个位置的贡献，我期望他最后贡献的次数是 **1** ，那么就要减掉在之前计算时产生的多余的贡献

#### code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 30;
int n, m, K, C[N][N], a[N], f[N], ans1, ans2;
int get() {
	int res = 0;
	f[m] = 1;
	for (int i = m + 1; i <= n; i++) {
		f[i] = 1;
		for (int j = m; j < i; j++) {
			f[i] -= f[j] * C[i][j];
		}
	}
	for (int S = 0; S < (1 << n); S++) {
		int cnt = 0;
		__int128 lcm = 1;
		bool bl = 1;
		for (int i = 1; i <= n; i++) {
			if (S & (1 << (i - 1))) {
				cnt++;
				lcm = lcm / __gcd(lcm, (__int128)a[i]) * a[i];
				if (lcm > K) {
					bl = 0;
					break;
				}
			}
		}
		if (!bl) continue;
		if (cnt < m) continue;
		res += f[cnt] * (K / lcm);
	}
	return res;
}
signed main() {
	cin >> n >> m >> K;
	for (int i = 1; i <= n; i++) scanf("%lld", &a[i]);
	C[1][1] = C[1][0] = 1;
	for (int i = 2; i <= n; i++) {
		C[i][0] = 1;
		for (int j = 1; j <= n; j++) {
			C[i][j] = C[i - 1][j - 1] + C[i - 1][j];
		}
	}
	ans1 = get();
	m++;
	ans2 = get();
	cout << ans1 - ans2;
}
```

---

### 题解 6：题解：AT_abc423_f [ABC423F] Loud Cicada

- 作者：Cube114514（UID 1901131）
- 发布时间：2026-10-26 09:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uvpobdv1

一道经典计数题，但是我写的时候根本不会二项式反演，纯推出来的。所以本题解适合没有学过二项式反演或不熟的 OIer 品鉴。如果想练习二项式反演，建议配合题解区其他题解食用，谢谢！

## 思路

首先观察到数据范围 $1 \le M \le N \le 20$，发现可以使用状压解决，用状压表示有哪些蝉大爆发，然后就可以用容斥原理解决。

我们开始思考如何统计答案。枚举状态 $i$ 为哪些蝉同时爆发的情况，令 $S=\{k : i \text{ 的第 } k \text{ 位为 } 1\}$ 为当前状态下大爆发的蝉种集合，$j=|S|$ 为 $i$ 的二进制中 $1$ 的数量，则有以下统计：

- 当 $j < M$ 时，不可能凑出恰好 $M$ 种，无贡献，跳过。
- 当 $j \ge M$ 时，根据容斥原理，状态 $i$ 对答案的贡献为：

$$
(-1)^{j-M}\binom{j}{M}\left\lfloor \frac{y}{\operatorname{lcm}_{k \in S} a_k} \right\rfloor
$$

::::info[推导过程]

将 $j = M$ 和 $j > M$ 分开讨论：

1. 首先看基本情况 $j = M$。此时 $S$ 自己就是一个 $M$ 元集合，不需要再扣掉任何多余的情况，贡献就是这些蝉都爆发的年数，即 $\left\lfloor \frac{y}{\operatorname{lcm}_{k \in S} a_k} \right\rfloor$。此时 $(-1)^{j-M}$ 与 $\binom{j}{M}$ 均为 $1$，与公式一致。
2. 再看 $j > M$。$S$ 中的 $j$ 种蝉一共包含了 $\binom{j}{M}$ 个 $M$ 元子集，每个子集都要单独做一次容斥，符号为 $(-1)^{j-M}$，所以贡献为 $(-1)^{j-M} \binom{j}{M} \left\lfloor \frac{y}{\operatorname{lcm}_{k \in S} a_k} \right\rfloor$。$j=M$ 正是它的特例，因为 $\binom{M}{M}=1$、$(-1)^{0}=1$。

画了一张图：

![](https://cdn.luogu.com.cn/upload/image_hosting/uj5nu02s.webp)

::::

特别地，当 $\operatorname{lcm}_{k\in S}a_k>y$ 时，$\left\lfloor y/\operatorname{lcm}\right\rfloor=0$，当前状态贡献为 $0$，可以直接跳过；公式本身也能算出正确答案。

## 代码实现

枚举 $2^N$ 个状态，对每个状态进行 lcm，但是需要进行记忆化递推优化，当 lcm 大于 $y$ 时直接返回 $-1$ 表示越界，复杂度 $O(2^N\log\max a_k)$，$N\le 20$ 时可行。

::::info[AC 代码]

仅供参考，谢谢。

```c++
#include <bits/stdc++.h>
#define int long long

using namespace std;

const int N = 25;
const int MAXS = 1 << 20;
int c[N], fac[N];
__int128 f[MAXS];

int get(int x) {
    int ans = 0;
    while (x)
        ans += (x & 1), x >>= 1;
    return ans;
}

__int128 lcm(int x, int y) {
    if (f[x] != 0) return f[x];
    int t = x & (x - 1);
    int i = 1;
    while (x) {
        if (x & 1) {
            if (t == 0) {
                if (c[i] > y) return f[x] = -1;
                return f[x] = c[i];
            } __int128 tmp = lcm(t, y);
            if (tmp > y or tmp == -1) return f[x] = -1;
            return f[x] = c[i] / __gcd((__int128)c[i], tmp) * tmp;
        } x >>= 1, i++;
    } return 0;
}

int C(int a, int b) {
    return fac[a] / fac[a - b] / fac[b];
}

int mobi(int x) {
    if (x % 2 == 0) return 1;
    return -1;
}

void print(__int128 x) {
    if (x == 0) { putchar('0'); return; }
    if (x < 0) putchar('-'), x = -x;
    char buf[40]; int len = 0;
    while (x) buf[len++] = char('0' + (int)(x % 10)), x /= 10;
    while (len) putchar(buf[--len]);
}

signed main() {
    int n, m, y;
    cin >> n >> m >> y;
    fac[0] = 1;
    for (int i = 1; i <= n; i++)
        cin >> c[i], fac[i] = fac[i - 1] * i;
    __int128 ans = 0;
    for (int i = 0; i < (1 << n); i++) {
        int j = get(i);
        if (j < m) continue;
        if (lcm(i, y) == -1) continue;
        ans += (y / lcm(i, y)) * C(j, m) * mobi(j - m);
    } print(ans), putchar('\n');
    return 0;
}
```

::::

## 声明

本文使用了 Deepseek V4.1 Flash 1017 进行语言与表达优化润色。

---

### 题解 7：题解：AT_abc423_f [ABC423F] Loud Cicada

- 作者：zhangxiaoyu008（UID 461043）
- 发布时间：2026-01-13 15:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qs45z3pb

成功遇到 2025 暑假刚刚学习过的内容——二项式反演，直接场切。

求恰好考虑将其变为 $ \ge $。

令恰好有 $i$ 种蝉发生大爆发的年份有 $g_i$ 个，$\ge i$ 种蝉发生大爆发的年份有 $f_i$ 个。

容易得到：$\displaystyle f_n = \sum_{i = n}^N \binom{i}{n} g_i$。

由二项式定理可得，$\displaystyle g_n = \sum_{i = n}^N \binom{i}{n} (-1)^{i-n} f_i$。

不用开 `__int128`，考虑在 $\text{lcm}$ 超过 $Y$ 时直接退出即可。

:::info[$\large{\mathbf{Code}}$]{open}
[Here](https://www.luogu.me/paste/ptwvdu2b)
:::

---

### 题解 8：[ABC423F] Loud Cicada 题解

- 作者：tcqwq（UID 532560）
- 发布时间：2025-09-15 19:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8lbgbbzu

挺久没做过子集反演了。

设 $F_s$ 表示，如果 $s$ 的第 $i$ 位为 $\bold0$ 则第 $i$ 只蝉爆发，否则**不爆发**。$F_s$ 并不好求。

于是考虑子集反演。又设 $G_s$ 表示，如果 $s$ 的第 $i$ 位为 $\bold0$ 则第 $i$ 只蝉爆发，否则**无所谓**。 

易得 $G_s=\lfloor \frac{y}{\operatorname{lcm} s} \rfloor$。这里 $\operatorname{lcm} s$ 指集合中的所有 $a_i$ 的最小公倍数。

求 $G_s$ 时，如果最小公倍数已经超过了 $y$，则 $G_s$ 一定为 $0$，需要及时跳出，否则会爆 LL。

那么，对于 $0 \le s \le 2^n-1$，$G_s$ 相当于在 $\bold{1}$ 的位置做了变动，有 $G_s = \sum_{t \subseteq s} F_t $。

$G$ 就是 $F$ 的高维前缀和。反推可以在 $O(n2^n)$ 内解决。

时间复杂度 $O(n2^n\log V)$，$\log$ 在求 $G_s$ 时的 $\gcd$。当然可以通过优化去掉这只 $\log$。

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 1050000
#define int long long
int n,m,y,a[N],f[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>n>>m>>y;
	for(int i = 0;i < n;i++) cin>>a[i];
	for(int p = 0;p < (1 << n);p++){
		int l = 0;
		for(int i = 0;i < n;i++){
			if(p & (1 << i)) continue;
			if(l == 0) l = a[i];
			if(l <= y){
				if(a[i] / __gcd(a[i],l) > y / l) l = y + 1;
				else l = a[i] / __gcd(a[i],l) * l;
			}
		}
		if(l == 0) f[p] = 0;
		else f[p] = y / l;
	}
	for(int i = 0;i < n;i++)
		for(int p = 0;p < (1 << n);p++)
			if(p & (1 << i)) f[p] -= f[p ^ (1 << i)];
	int ans = 0;
	for(int p = 0;p < (1 << n);p++){
		int cnt = 0;
		for(int i = 0;i < n;i++)
			if(p & (1 << i)) cnt++;
		if(cnt == n - m) ans += f[p];
	}
	cout<<ans<<endl;
}
```
::::

---

### 题解 9：[ABC423F] Loud Cicada 题解

- 作者：ToBeDetermined（UID 725640）
- 发布时间：2025-09-15 08:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hb3upl3t

:::info[赛时]

看到这个题先乱写了一个状压，发现显然没有正确性，然后开始乱推容斥，后面发现自己想复杂了，想到了本文的做法，但是因为太慌了在一直在乱写，调半天没过样例，最后在 85 分钟才做出来，菜死了。

:::

看到 $n \le 20$ 显然状压。首先容易想到设 $f_i$ 表示**一定出现**的蝉种类形成的集合为 $i$ 的年份数量（没有被选中的蝉**不一定出现**），$g_i$ 表示**出现**的蝉种类形成的集合为 $i$ 时的年份数量（没有被选中的蝉**一定不出现**），$l_i$ 表示**出现**的蝉种类形成的集合为 $i$ 时，每种蝉出现年份的最小倍数，显然有 $f_i = \lfloor \frac{y}{l_i} \rfloor$。若精细实现（$l_i$ 由 $l_{i \oplus lowbit(i)}$ 转移而来），可以做到 $O(2^n)$ 计算 $f_i$ 与 $l_i$（忽略 $\gcd$ 的时间复杂度）。

然而，我们要求的是 $g_i$。容易发现，有 $f_i = \sum_{i \subseteq j} g_j$，即 $g_i = f_i - \sum_{i \subset j} g_j$。于是考虑倒序枚举 $i$，再枚举满足 $i \subset j$ 的 $j$ 进行转移，可是这样是 $O(3^n)$ 的，显然不行。不过这个时候你发现，这一部分可以用 [[ARC205E] Subset Product Problem](https://www.luogu.com.cn/problem/AT_arc205_e) 里教的 trick 解决，这里不再详细展开。于是这道题就做完了。

但是这个东西的时间复杂度是多少呢？如果我们固定 $i$ 的前 $\frac n 2$ 位，枚举后 $\frac n 2$ 位的子集，此时的时间复杂度是 $O(3^{\frac n 2})$。而 $i$ 的前 $\frac n 2$ 一共有 $2^{\frac n 2}$ 种情况，所以时间复杂度是 $O(6^{\frac n 2})$。再加上计算 $f_i$ 与 $l_i$，总时间复杂度是 $O(2^n + 6^{\frac n 2})$。状压本身常数小，所以跑起来并不是很卡。

[赛时提交记录](https://atcoder.jp/contests/abc423/submissions/69343283)，没有精细实现，时间复杂度 $O(n2^n + 6^{\frac n 2})$。

:::info[关于官方题解]

官方题解与本文的区别在于计算 $g_i$ 的方式不同。官方题解中，定义「一致条件 $S$」表示 $S$ 中的蝉**出现**（没有被选中的蝉**一定不出现**），「部分条件 $S$」 表示 $S$ 中的蝉**一定出现**（没有被选中的蝉**不一定出现**）。它是这样计算 $g_i$ 的（机翻）：

> 一旦求出满足各个部分条件的元素个数，通过应用零变换的逆变换（也称为梅比乌斯变换），就可以得到满足各个一致条件的元素个数，从而得到答案。简单来说，就是「对于条件 $1, \dots, k$ 使用一致条件，对于条件 $k + 1, \dots, n$ 使用部分条件」这样的条件设置方式，并逐步将部分条件中的元素每次增加 $1$ 转换为一致条件进行计算。

时间复杂度 $O(n2^n)$。

:::

---

### 题解 10：题解：AT_abc423_f [ABC423F] Loud Cicada

- 作者：youakioi（UID 696748）
- 发布时间：2026-10-26 11:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sd4d2rvi

看到恰好，想到二项式反演。

所以设 $f_i$ 表示 $i$ 种蝉爆发的年份有多少个。

设 $h_i$ 表示枚举大小为 $i$ 的子集，满足子集中的蝉爆发的年份有多少个。

注意到 $f$ 中的年份是不可重的，但是 $h$ 中对于一个年份可以在不同的子集中算到。

更好理解的，看式子。

根据定义不难得出 $h$ 的求法。

$h_i=\sum_{|s|=i,s\in \{1,2,\dots n\}} \lfloor \frac Y {lcm_{j\in s} a_j} \rfloor$

接下来是找到 $f$ 和 $h$ 的关系。

对于一个恰好有 $i$ 种蝉爆发的年份来说，他可能被所有包含在这 $i$ 种蝉的子集统计到，记子集的大小为 $j$，总共会统计 $\binom{i}{j}$ 次，反过来，我们就可以推出 $h$ 的另一种求法。

$h_i=\sum _{j=i}^{n} \binom{j} {i}f_j$

然后就是二项式反演。

有 $f_m=\sum _{j=m}^{n} (-1)^{j-m} \binom{j}{m} h_j$。

注意到 $n,m$ 很小，可以直接暴力枚举子集求出 $h$，然后再暴力求出 $f$，其中 $lcm$ 部分的数可能很大，需要使用 __int128 存，然后大于 $Y$ 的时候就可以跳过。

给一个二项式反演的推导。

:::info[推导]
$f_m=\sum _{j=m}^{n} (-1)^{j-m} \binom{j}{m} h_j$

将 $h$ 的递推式代入。

$f_m=\sum _{j=m}^{n} (-1)^{j-m} \binom{j}{m}\sum _{k=j}^n \binom {k}{j} f_k$

有 $m\le j \le k\le n$，可以将 $k$ 移到前面。

$f_m=\sum_{k=m}^n f_k\sum_{j=m}^k(-1)^{j-m} \binom j m\binom {k}{j}$。

然后讨论后面的部分 $\sum_{j=m}^k(-1)^{j-m} \binom j m\binom {k}{j}$ 

后面的 $\binom j m\binom {k}{j}$ 可以写成 $\binom{k} m\binom {k-m}{j-m}$。

换进去就是 $\sum_{j=m}^k(-1)^{j-m}\binom{k} m\binom {k-m}{j-m}$。

考虑换个元 $t=j-m$。

$\sum _{t=0}^{k-m} (-1)^t \binom k m \binom {k-m} t$

这个可以二项式定理搞成 $(1-1)^{k-m}$。

所以只有 $k=m$ 时后面那一坨为 $1$，也就是说 $f_m=f_m$。

推完啦。
:::
:::info[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define i28 __int128
#define endl '\n'
using namespace std;
const int N=21;
int n,m,f[N],h[N],a[N],Y,c[N][N],ans;
inline i28 lcm(i28 x,i28 y){
	if(x==-1) return -1;
	i28 tmp=x*y/__gcd(x,y);
	if(tmp>Y) tmp=-1;
	return tmp;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m>>Y;
	for(int i=0;i<=20;i++){
		c[i][0]=1;
		for(int j=1;j<=i;j++) c[i][j]=c[i-1][j]+c[i-1][j-1];//,cout<<i<<' '<<j<<' '<<c[i][j]<<endl; 
	}
//	cout<<c[5][2]<<endl;
	for(int i=1;i<=n;i++) cin>>a[i];
	for(int s=0;s<(1<<n);s++){
		i28 lc=1;
		for(int i=1;i<=n;i++) if(s&(1<<i-1)&&lc!=-1) lc=lcm(lc,a[i]);
		int o=__builtin_popcountll(s);
		if(lc!=-1) h[o]+=(Y/lc);
	}
	for(int j=m;j<=n;j++){
		int o=((j-m)&1)?-1:1;
		ans+=o*c[j][m]*h[j];
	}
	cout<<ans<<endl;
	return 0;
} 
```

:::

---

### 题解 11：题解：AT_abc423_f [ABC423F] Loud Cicada

- 作者：Trent900（UID 1145280）
- 发布时间：2026-10-03 11:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0l8tx40k

令 $F(S)$ 代表至少满足 $S$ 内条件的天数，$G(S)$ 代表刚好满足 $S$ 内条件的天数。

首先有演绎式

$$F(S) = \sum_{S \subseteq T} G(T)$$

反演得到

$$G(S) = \sum_{S \subseteq T} (-1)^{|T| - |S|} F(T)$$

但是我们想要求的其实是

$$g(s) = \sum_{|S| = s} G(S)$$

把她带进去可以得到

$$g(s) = \sum_{|S| = s}\sum_{S \subseteq T} (-1)^{|T| - |S|} F(T)$$

但是我们想把 $-1$ 提出来，所以交换求和符号

$$g(s) = \sum_{|T| \ge s}(-1)^{|T| - s}\sum_{|S| = s, S \subseteq T} F(T)$$

发现后面的求和符号直接变成组合数了

$$g(s) = \sum_{|T| \ge s}(-1)^{|T| - s}\binom{|T|}{s} F(T)$$

到这一步其实可以直接算了是吧，但是继续推，可以发现

$$g(s) = \sum_{t \ge s}(-1)^{t - s}\binom{t}{s} \sum_{|T| = t} F(T)$$

令 $f(t) = \sum_{|T| = t} F(T)$，可得

$$g(s) = \sum_{t \ge s}(-1)^{t - s}\binom{t}{s} f(t)$$

这就变成了超集二项式反演的总和形式。

---

根据上述推导过程中 $f, g$ 的定义，可以得到演绎的总和形式。

$$f(s) = \sum_{t \ge s}\binom{t}{s}g(t)$$

所以，本篇题解从代数层面印证了：**即使相同大小的集合产生的贡献不同，总和形式的二项式反演仍然可以使用。**

---

我们进一步思考。对于这题，很朴素的方法是，对于每一个 $m$ 大小的子集 $S$，分别容斥（子集反演）求出 $G(S)$ 后求和。但是这样其实是 $\mathcal{O}(2^{2n})$ 的。

但是因为我们刚刚得出的结论，所以可以跨越对 $m$ 大小子集的枚举，统一计算贡献。我们同时发现了，单价相同是使用二项式反演的充分条件，而非充要。

---

### 题解 12：关联板块：计数 -> 二项式反演

- 作者：GY程袁浩（UID 566363）
- 发布时间：2025-12-25 22:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8y79rvos

注意到恰好，考虑二项式反演。

从 $n$ 个中选 $i$ 个，钦定它们爆发，计算它们的最小公倍数。对于 $\text{lcm}=k$，一共有 $\frac{y}{k}$ 年全部爆发，累加进 $g_{i}$ 表示钦定 $i$ 个禅爆发的方案数。

对于 $g_{i}$ 反演得到 $f_{i}$，$f_{m}$ 就是答案。

时间复杂度：$O(2^{n}n \log V)$。

然后注意计算时的极端数据大小。

[通过记录](https://atcoder.jp/contests/abc423/submissions/71972426)。

---

### 题解 13：题解：AT_abc423_f [ABC423F] Loud Cicada

- 作者：正负君（UID 389884）
- 发布时间：2026-10-26 16:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zss16qqi

容斥原理、二项式反演。

## 题意

给定一个长为 $n$ 的序列 $a$ 和上界 $Y$，统计区间 $[1,Y]$ 中有多少个整数 $x$，满足在 $a$ 中**恰好**有 $m$ 个数能整除 $x$。

## 思路

选出来一个下标集合 $S$，使得 $|S|=k$，令 $g_k$ 为所有这种集合的 $\rm lcm$ 的倍数个数之和，即

$$
g_k=\sum_{|S|=k}\lfloor\frac{Y}{{\rm lcm}_{i\in S} a_i}\rfloor
$$

取 $f_j$ 表示恰好被 $j$ 个数整除的个数，接下来考虑 $g_k$ 的另一种算法。对于一个恰好被 $j$ 个数整除的数 $x$，在 $g_k$ 中被计算了 $\binom j k$ 次，所以有

$$
g_k=\sum_{j\ge k}\binom j k f_j
$$

由二项式反演得

$$
f_m=\sum_{k\ge m}(-1)^{k-m}\binom k m g_k
$$

通过 $O(2^n)$ 枚举子集，计算 $\rm lcm$ 需要 $O(n\log V)$，总时间复杂度为 $O(n2^n\log V)$。

::::success[代码]

```cpp line-numbers
#include<iostream>
#include<algorithm>
#define int long long
using namespace std;
const int N=25;
int n,m,Y,a[N];
__int128 h[N];
int gcd(int a,int b)
{
  return b?gcd(b,a%b):a;
}
void write(__int128 x)
{
  if(x==0)
  {
    cout<<0<<'\n';
    return;
  }
  string s;
  if(x<0)
  {
    cout<<'-';
    x=-x;
  }
  while(x>0)
  {
    s.push_back(char('0'+(int)(x%10)));
    x/=10;
  }
  reverse(s.begin(),s.end());
  cout<<s<<'\n';
}
signed main()
{
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  cin>>n>>m>>Y;
  for(int i=1; i<=n; ++i)cin>>a[i];
  h[0]=Y;
  int full=1<<n;
  for(int mask=1; mask<full; ++mask)
  {
    __int128 lcm=1;
    bool over=false;
    for(int i=1; i<=n; ++i)if(mask&(1<<(i-1)))
      {
        int g=gcd((int)lcm,a[i]);
        __int128 nxt=lcm/g*a[i];
        if(nxt>Y)
        {
          over=true;
          break;
        }
        lcm=nxt;
      }
    if(over)continue;
    int k=__builtin_popcount((unsigned)mask);
    h[k]+=Y/(int)lcm;
  }
  __int128 ans=0;
  for(int k=m; k<=n; ++k)
  {
    int comb=1;
    for(int i=1; i<=m; ++i)comb=comb*(k-i+1)/i;
    __int128 term=comb*h[k];
    if((k-m)%2==0)ans+=term;
    else ans-=term;
  }
  write(ans);
  return 0;
}
```

::::

---

