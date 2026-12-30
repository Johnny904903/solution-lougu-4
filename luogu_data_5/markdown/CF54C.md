# CF54C First Digit Law

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 概率论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF54C

## 题目描述

在概率论中，存在一个被称为本福德定律的悖论：“在许多来源于实际的数据随机数列表中，以数字 $1$ 开头的数出现的频率远高于其它数字作为首位的情况”（这是该定律最简单的表述形式）。

刺猬在 Codeforces 上读到过这个定律后，对此产生了兴趣，并希望深入研究它。他特别关注如下类似问题：有 $N$ 个随机变量，第 $i$ 个随机变量可以取区间 $[L_{i},R_{i}]$ 内的任意整数（该区间内的所有数出现的概率相等）。也就是说，第 $i$ 个量可以等概率地取 $[L_{i},R_{i}]$ 之间的任意整数，其概率均为 $1/(R_{i}-L_{i}+1)$。

刺猬想知道这样一种事件发生的概率：这些值当中至少有 $K\%$ 的数以 $1$ 为首位数字。换句话说，我们考虑这些随机变量的某组确定取值，仅保留每个值的首位数字（即最高有效数字，MSD）。然后统计首位为 $1$ 的次数，如果至少占这些 $N$ 个值的 $K\%$，那么这组数就被称为“好”的。你需要计算这些随机变量的所有可能取值中，得到“好”组的概率。

## 输入格式

第一行包含一个整数 $N$，表示随机变量的数量（$1 \leq N \leq 1000$）。接下来的 $N$ 行每行包含一对整数 $L_{i},R_{i}$，分别描述一个随机变量。保证 $1 \leq L_{i} \leq R_{i} \leq 10^{18}$。

最后一行为一个整数 $K$（$0 \leq K \leq 100$）。

输入文件中所有数字均为整数。

请不要在 C++ 中使用 %lld 读写 64 位整数，建议使用 cin（也可以用 %I64d）。

## 输出格式

输出所求概率。结果的小数绝对误差或相对误差不超过 $10^{-9}$。

## 样例

### 样例输入 #1

```text
1
1 2
50
```

### 样例输出 #1

```text
0.500000000000000
```

### 样例输入 #2

```text
2
1 2
9 11
50
```

### 样例输出 #2

```text
0.833333333333333
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：CF54C题解

- 作者：_masppy_（UID 599287）
- 发布时间：2023-11-14 10:29
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/k5535ici

###  题目链接：[Link](https://www.luogu.com.cn/problem/CF54C)

&nbsp;

### 题目大意：
有一个长度为 $n$ 的序列 $a$，已知 $a_i \in [l_i,r_i]$，求序列 $a$ 中 有至少 $x\%$ 的数最高位为 $1$ 的概率。

&nbsp;

### 解题思路：
个人感觉算是一道没那么绕的题。$dp$ 状态比较好想，可以定义 $dp[i][j]$ 为序列前 $i$ 个数中至少有 $j$ 个数最高位为 $1$ 的概率。转移方程如下：
$$dp[i][j]=\begin{cases}1&j=0\\dp[i-1][j]+dp[i-1][j-1] \times\dfrac{\text{区间内1的个数}}{r_i-l_i+1}&j>0\end{cases}$$

区间内 $1$ 的个数也不是很难统计，枚举 $10^k$，判断 $[10^k,2\times 10^k-1]$ 之间有多少属于 $[l_i,r_i]$ 即可。

核心代码如下：
```cpp
	dp[0][0]=1.0;
	for(int i=1;i<=n;i++){
		ll num=0;
		ll l,r;
		scanf("%lld%lld",&l,&r);
		
		ll x=1ll;
		while(x*2ll<=l) x*=10ll;
		while(x<=min(999999999999999999,r)){
			num+=min(r-max(l,x)+1ll,min(x,x+x-l));
			x*=10ll;//枚举10^k
		}
		if(r==1000000000000000000) num++;//特殊判断1e18
		dp[i][0]=1.0;
		for(int j=1;j<=i;j++){//转移
			dp[i][j]=dp[i-1][j]+(dp[i-1][j-1]-dp[i-1][j])*num/(r-l+1.0);
		}
	}
```

不过这种方法的内存占用...

![](https://cdn.luogu.com.cn/upload/image_hosting/1a79ekki.png)

和各路大神们的 `0B` 似乎还是差了些，于是考虑对于 $dp$ 数组优化。

发现转移似乎只和 $i$ 与 $i-1$ 有关，显然可以滚动数组，于是将 $j$ 改为从大往小枚举，把 $dp$ 数组转成 $1$ 维。

代码如下：
```cpp
int main(){
	scanf("%d",&n);
	
	dp[0]=1.0;
	for(int i=1;i<=n;i++){
		ll num=0,l,r;
		scanf("%lld%lld",&l,&r);
		
		ll x=1ll;
		while(x*2ll<=l) x*=10ll;
		while(x<=min(inf-1,r)){
			num+=min(r-max(l,x)+1ll,min(x,x+x-l));
			x*=10ll;
		}
		if(r==inf) num++;
		for(int j=i;j>=1;j--) dp[j]+=(dp[j-1]-dp[j])*num/(r-l+1.0);
	}
	scanf("%lf",&m);
	
	y=m/100.0;
	x=n*y;
	if(n*y>(double)(x)) x++;
	
	printf("%.10f",dp[x]);
	return 0;
}

```

![](https://cdn.luogu.com.cn/upload/image_hosting/gmrrfau1.png)

嘻

---

### 题解 2：题解 CF54C 【First Digit Law】

- 作者：smoothset（UID 212040）
- 发布时间：2020-08-11 09:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/t7xgkf4p

#### 思路

首先对于这个区间 $[l, r]$ 之间的数我们可以用差分的方式将它们开头是$1$的概率求出来

令 $dp[i]$ 表示有 $i$ 个数的第$1$位是$1$的概率

然后呢再用一个概率 $dp$ ，考虑每个区间的贡献，将其概率求出来

最后再暴力枚举 $[1, n]$ 累加满足条件的概率即可
#### 代码
具体实现见代码
~~~cpp
typedef long long ll;
ll count(ll n)
{
    ll ans = 0, x = 1, cnt = 0, high = 0, num = n;
    while (num)
    {
        high = num % 10;
        num /= 10;
        cnt++;
    }
    cnt--;
    for (int i = 1; i <= cnt; i++, x *= 10)
        ans += x;
    if (high > 1)
        ans += x;
    else if (high == 1)
        ans += n - x + 1;
    return ans;
}
const int N = 1005;
double p[N], dp[N], ans;
int n, k;
ll l, r;
int main()
{
    ios :: sync_with_stdio(0);
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        cin >> l >> r;
        ll tmp = count(r) - count(l - 1);
        p[i] = 1.0 * tmp / (r - l + 1);
    }
    cin >> k;
    dp[0] = 1;
    for (int i = 1; i <= n; i++)
        for (int j = n; j >= 0; j--)
        {
            dp[j] = dp[j] * (1 - p[i]);//当它不贡献时
            if (j > 0)
                dp[j] += dp[j - 1] * p[i];
        }
    for (int i = 0; i <= n; i++)
        if (i * 100 >= n * k)
            ans += dp[i];
    printf ("%.15f", ans);
    return 0;
}
~~~
[最后安利一下我的博客](https://blog.csdn.net/qq_43537070/article/details/107928701)

---

### 题解 3：CF54C

- 作者：vvauted（UID 486187）
- 发布时间：2022-08-23 17:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wft7s8wm

- [CF54C First Digit Law](https://www.luogu.com.cn/problem/CF54C)

概率 $dp$ 入门题。

设 $f(x)$ 是 $[1,x]$ 中 $1$ 开头数字的个数，显然需要求的 $[l_i,r_i]$ 中 $1$ 开头数字的个数 $g(l_i,r_i)$ 就可以通过差分得到，而 $f(x)$ 可以通过简单数位 dp 得到。

显然对于第 $i$ 个数字来说，它为 $1$ 开头的数字的概率 

$$p_i =\frac {g(l_i,r_i)}{r-l+1}$$

可以 $O(n\lg V)$ 得到，那么剩下的部分即为我们使用这个概率做背包。

> $f_{i,j}$ 为考虑了前 $i$ 个数，其中有 $j$ 个 $1$ 开头的数字的概率，那么第 $i$ 位只有两种可能：是或者不是。易推得转移方程：

> $$f_{i,j}=p_if_{i-1,j-1}+(1-p_i)f_{i-1,j}$$

> 是 $1$ 开头数字的概率是 $p_i$，不是的概率是 $1-p_i$，与前面的概率用乘法法则乘得，而两个事件相互独立，用加法法则加起。

**Code**

```cpp
#include <bits/stdc++.h>
#define Maxn 1005
#define Nep(i, l, r) for(int i = l; i != r; ++ i)
#define Rep(i, l, r) for(int i = l; i <= r; ++ i)
#define rep(i, l, r) for(int i = l; i < r; ++ i)
#define Lep(i, l, r) for(int i = l; i >= r; -- i)
#define lep(i, l, r) for(int i = l; i > r; -- i)
#define Max(a, b) a = std :: max(a, b)
#define ll long long
#define ull unsigned long long
#define int long long

int read() {
	int x = 1, res = 0, ch = getchar();
	while(ch < '0' || ch > '9') { if(ch == '-') x = -1; ch = getchar(); }
	while(ch >= '0' && ch <= '9') res = (res << 3) + (res << 1) + (ch ^ 48), ch = getchar();
	return x * res;
}

double a[Maxn], f[Maxn];
int p[Maxn];

int calc(int x) {
    if(x == 0) return 0;
    p[0] = 1; Rep(i, 1, 18) p[i] = p[i - 1] * 10; int xx = x; 
    std :: vector <int> g; while(x) g.push_back(x % 10), x /= 10;
    int l = g.size() - 1; int ans = 0;
    rep(i, 0, l) ans += p[i]; if(g[l] == 1) ans += xx - p[l] + 1; 
    else ans += p[l]; return ans;
}

double solve(int x, int y) {
    return (calc(x) - calc(y - 1)) * 1.0 / (x - y + 1);
}

signed main() {
    int n = read(), m, l, r; 
    Rep(i, 1, n) l = read(), r = read(), a[i] = solve(r, l);
    m = ceil(read() * n * 1.0 / 100); f[0] = 1;
    Rep(i, 1, n) Lep(j, n, 0) f[j] = f[j] * (1 - a[i]) + (j > 0) * f[j - 1] * a[i];
    double ans = 0; Rep(i, m, n) ans += f[i]; printf("%.9g", ans);
}
```

---

### 题解 4：【题解】CF54C

- 作者：C6H14（UID 128433）
- 发布时间：2022-04-26 22:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pwoe0yyt

## 一点废话

[题目传送门](https://www.luogu.com.cn/problem/CF54C)

[My blog](https://www.luogu.com.cn/blog/128433/#)

## 思路

假设第 $i$ 位是以 $1$ 开头的数字概率为 $p_i$，且前 $i$ 位共有 $j$ 个数开头为 $1$ 的概率为 $f_{i,j}$，显然可以转移：

$$
f_{i,j}=\begin{cases}(1-p_i) \cdot f_{i-1,0}&x=0\\(1-p_i) \cdot f_{i-1,j-1} + p_i \cdot f_{i-1,j}&x>3\end{cases}
$$

怎么求 $p_i$ 呢？

考虑 $1$ 到 $a_i$ 中有多少个开头为 $1$ 的数，假设 $a_i$ 的位数为 $x+1$。

那么在 $1$ 到 $10^x-1$ 中一共有 $\begin{matrix}\underbrace{11\dots1}\\x-1\text{个}\end{matrix}$ 个开头为 $1$ 的数；若 $a_i$开头为 $1$，则在 $10^x-1$ 到 $a_i$ 中一共有 $a_i \% 10^x$ 个开头为 $1$ 的数；若 $a_i$ 开头不为 $1$，则在 $10^x$ 到 $a_i$ 中一共有 $10^x$ 个开头为 $1$ 的数。

注意一下可能爆 long long 即可。

时间复杂度 $O(n^2)$，妥妥能过。

## 代码

```cpp
__int128 f[105][105][105];
ll n,k;
int main()
{
	f[0][0][0]=1;
	for (int i=0;i<100;++i)
		for (int j=0;j<=i;++j)
			for (int k=0;k<=i;++k)
				f[i+1][j+1][max(k,j+1)]+=f[i][j][k],f[i+1][0][k]+=f[i][j][k];
	while (~scanf("%lld%lld",&n,&k))
	{
		__int128 ans=0;
		for (int i=0;i<=n;++i)
			for (int j=k;j<=n;++j)
				ans+=f[n][i][j];
		write(ans,'\n');
	}
	return 0;
}

```

---

### 题解 5：题解 CF54C 【First Digit Law】

- 作者：Mihari（UID 125355）
- 发布时间：2020-08-11 10:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ypr82un6

# 题目

[传送门](https://www.luogu.com.cn/problem/CF54C)

人话表述：

给你一个 $n$ 表示数列 $a$ 有多少个数；

对于每个数，给出 $l_i,r_i$ 表示数 $a_i\in [l_i,r_i]$；

给出 $k$，让你求数列 $a$ 中有至少 $\frac{n\times k}{100}$ 个数最高位为 $1$ 的概率并输出；

# 题解

巧妙的数位 $DP$ + 概率 $DP$ + 背包（虽然说题目表述不清就是了

可以利用 $l_i,r_i$ 求出 $a_i$ 最高位为 $1$ 的概率 $p_i$.

现在我们已经有了每一位出现合法数字的概率，考虑怎么拼凑出答案

关注题目，“求在 $n$ 个数中，至少有 $k$ 个数最高位为 $1$ 的概率”，发现有点像背包

考虑定义状态 $f[i][j]$ 表示前 $i$ 个数中，有 $j$ 个数的最高位为 $1$ 的概率，那么我们可以写出转移：

对于 $j=0$，实际上只可能由 $f[i-1][0]$ 一种情况转移过来，而这一位也只能选择 $0$，那么就有状转
$$
f[i][0]=f[i-1][0]\times (1-p[i])
$$
对于 $j>0$，有两种情况：

- 这一位选非 $1$ 开头的数字，由 $f[i-1][j]$ 转移；
- 这一位选择 $1$ 开头的数字，由 $f[i-1][j-1]$ 转移；

这两种情况相互独立，用加法连接，那么有转移
$$
f[i][j]=f[i-1][j]\times (1-p[i])+f[i-1][j-1]\times p[i]
$$
最后统计答案，由于都是独立，也直接相加即可

```cpp
https://www.cnblogs.com/Arextre/p/13473866.html
```

---

### 题解 6：CF54C First Digit Law

- 作者：baka24（UID 635570）
- 发布时间：2023-11-14 20:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/69mxxpg8

### 第一步，算出 $l_i-r_i$ 的区间内有 $w_i$ 个数是 $1$ 开头的

方法很多，推荐一种先分别算出 $1-l$ 之间和 $1-r$ 之间 $1$ 开头的数的数量再相减。

当我们求取 $1-x$ 之间开头为 $1$ 的数时，先算出位数 $t$，当 $x$ 首位不为 $1$ 时，答案为 $\sum\limits_{i=0}^{t-1}10^i $,否则答案为 $x-10^{t-1}+\sum\limits_{i=0}^{t-2}10^i$.

### 第二步，算出至少需要几个数是 $1$ 开头。
根据题意可得：
$$\text{需求数量=}\lceil \frac{k\times n}{100} \rceil$$

### 第三步，计算具体概率

设 $f_{i,j}$ 表示只看前 $i$ 段区间，符合条件的数的数量。$p_i$ 为第 $i$ 段区间选中 $1$ 开头的数的概率：$p_i=\frac{w_i}{r_i-l_i+1}$.

**转移**：

我们发现截至 $i$ 选中了 $j$ 个数的概率有两种情况

1. 本来就选中了 $j$ 个，第 $i$ 次没选中
2. 本来选中了 $j-1$ 个，第 $i$ 次选中了

所以可得：
$f_{i,j}=f_{i-1,j}\times(1-p_i)+f_{i-1,j-1}\times p_i$

边界：$f_{i,0}=1$

选 $0$ 个怎么选都是肯定成功。


```
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int MAXN=1010;
int n,k,l[MAXN],r[MAXN],cnt;
double w[MAXN],s[MAXN];
double f[MAXN],ans;
int Pow(int x,int y){
    int rt=1;
    while(y){
        if(y%2)rt*=x;
        x=x*x;
        y/=2;
    }
    return rt;
}
int num_1(int x){
    if(x==0)return 0;
    int rt=0,cnt=0,tmp=x;
    while(tmp){
        cnt++;
        tmp/=10;
    }
    for(int i=1;i<cnt;i++){
        rt+=Pow(10,i-1);
    }
    if(x/Pow(10,cnt-1)>1)rt+=Pow(10,cnt-1);
    else{
        rt+=x-(Pow(10,cnt-1)-1);
    }
    return rt;
}
signed main(){
    scanf("%lld",&n);
    for(int i=1;i<=n;i++){
        scanf("%lld%lld",&l[i],&r[i]);
    }
    scanf("%lld",&k);
    int num=(k*n-1)/100+1;
    if(k==0)num=0;
    for(int i=1;i<=n;i++){
        int tmp=num_1(r[i])-num_1(l[i]-1);
        if(tmp>0&&tmp<r[i]-l[i]+1){
            w[++cnt]=tmp;s[cnt]=r[i]-l[i]+1;
        }
        if(tmp==r[i]-l[i]+1&&num)num--;
    }
    f[0]=1;
    for(int i=1;i<=cnt;i++){
        for(int j=i;j>=1;j--){
            f[j]=f[j]*(s[i]-w[i])/s[i]+f[j-1]*w[i]/s[i];
        }
    }
    printf("%.10f",f[num]);
    return 0;
}
···

---

### 题解 7：CF54C First Digit Law 题解

- 作者：Svemit（UID 503792）
- 发布时间：2023-08-24 09:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ncudvssk

[题目传送门](https://www.luogu.com.cn/problem/CF54C)

# Solution：

一个比较简单的数位 dp处理技巧加上一个暴力的 dp。

设 $p_i$ 为区间 $[l_i, r_i]$ 中出现 $1$ 开头的数的概率。

考虑 $solve(x)$ 函数为求出 $[1, x]$ 中开头为 $1$ 的个数。

显然低于 $x$ 的位数的数是全部能取到的，这时候开头为 $1$ 的个数有 $\sum_{i=1}^{len - 1} 10^{i-1}$ 个，再考虑位数等于 $x$ 的位数的数。

如果 $x$ 的开头大于 $2$ 的话，显然这一位的是可以全部取到的，小于 $2$ 的话就加上 $x - 10^{len - 1} + 1$ 即可。

算出概率后就可以直接 dp 了。

设 $f[i][j]$ 为前 $i$ 个区间有 $j$ 个 $1$ 开头的数的概率。

显然有方程：

$$f[i][j] = f[i-1][j] \times (1-p[i]) + f[i-1][j-1] \times p[i]$$

[代码](https://codeforces.com/contest/54/submission/220094551)

---

### 题解 8：CF54C First Digit Law

- 作者：wind_whisper（UID 449265）
- 发布时间：2021-12-20 13:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/72ic93pd

## $\text{Description}$
给出 $n$ 个数，然后给出 $n$ 行，每行 $l_i,r_i$，代表第 $i$ 个数在区间 $[l_i,r_i]$ 中，求一个概率使得这 $n$ 个数中有 $k\%$ 的数是 $1$ 开头的.  
$n\le1000,1\le l_i\le r_i\le10^{18}$.
## $\text{Solution}$
设 $f_x$ 为 $[1,x]$ 符合条件的数的个数，$sum_x=\sum_{x=0}^x 10^i$，$w_x$ 为满足 $10^i\le x$ 的最大的 $i$.  
就有：
$$f_x=\min(2\times10^{w_x}-1,x)-10^{w_x}+1+sum_{w_x-1}$$

那么第 $i$  个数符合条件的概率就是 $\dfrac{f_{r_i}-f_{l_i-1}}{r_i-l_i+1}$.  
求出每个变量的概率之后，简单 $n^2$ dp即可.  
细节上，注意 $10^{18}$ 乘 $10$ 会爆 longlong，所以求 $w_x$ 判断时要乘转除.  
## $\text{Code}$
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
//#define double long double
#define debug(...) fprintf(stderr,__VA_ARGS__)
const int N=1050;
const int mod=1e9+7;
inline ll read(){
  ll x(0),f(1);char c=getchar();
  while(!isdigit(c)){if(c=='-')f=-1;c=getchar();}
  while(isdigit(c)){x=(x<<1)+(x<<3)+c-'0';c=getchar();}
  return x*f;
}

int n,m,k;
ll sum[20],mi[20];
double dp[N][N],p[N];
ll calc(ll x){
  if(x==0) return 0;
  int o=0;
  while(x/mi[o]>=10) ++o;
  return (o?sum[o-1]:0)+min(x,2*mi[o]-1)-mi[o]+1;
}
signed main(){
  #ifndef ONLINE_JUDGE
  freopen("a.in","r",stdin);
  freopen("a.out","w",stdout);
  #endif
  mi[0]=sum[0]=1;
  for(int i=1;i<=18;i++){
    mi[i]=mi[i-1]*10;sum[i]=sum[i-1]+mi[i];
  }
  n=read();
  for(int i=1;i<=n;i++){
    ll l=read(),r=read();
    p[i]=1.0*(calc(r)-calc(l-1))/(r-l+1);
    //printf("i=%d p=%lf\n",i,p[i]);
  }
  dp[0][0]=1;
  for(int i=0;i<n;i++){
    for(int j=0;j<=i;j++){
      dp[i+1][j+1]+=dp[i][j]*p[i+1];
      dp[i+1][j]+=dp[i][j]*(1-p[i+1]);
    }
  }
  int k=read();
  double res=0.0;
  for(int i=(n*k+99)/100;i<=n;i++) res+=dp[n][i];
  printf("%.10lf",res);
  return 0;
}
/*

*/

```

---

