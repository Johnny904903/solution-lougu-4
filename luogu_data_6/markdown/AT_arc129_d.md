# AT_arc129_d [ARC129D] -1+2-1

- 难度：省选/NOI−（difficulty=6）
- 标签：数学, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc129_d

## 题目描述

给定一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\cdots,A_N)$。

你可以任意次数重复以下操作：

- 选择一个整数 $i$（$1 \leq i \leq N$），并分别对 $A_{i-1},A_i,A_{i+1}$ 加上 $-1,2,-1$。这里，$A_0$ 视为 $A_N$，$A_{N+1}$ 视为 $A_1$。

请判断是否可以将 $A$ 的所有元素都变为 $0$，如果可以，请求出所需的最小操作次数。

## 输入格式

输入从标准输入按以下格式给出：

> $N$ $A_1$ $A_2$ $\cdots$ $A_N$

## 输出格式

如果无法将 $A$ 的所有元素都变为 $0$，输出 `-1`。如果可以，输出所需的最小操作次数。

## 样例

### 样例输入 #1

```text
4
3 0 -1 -2
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
3
1 0 -2
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
4
1 -1 1 -1
```

### 样例输出 #3

```text
-1
```

### 样例输入 #4

```text
10
-28 -3 90 -90 77 49 -31 48 -28 -84
```

### 样例输出 #4

```text
962
```

## 提示

### 限制条件

- $3 \leq N \leq 200000$
- $-100 \leq A_i \leq 100$
- 输入的所有值均为整数

### 样例解释 1

可以按如下方式进行 $5$ 次操作：

- 选择 $i=2$ 进行操作，$A=(2,2,-2,-2)$。
- 选择 $i=3$ 进行操作，$A=(2,1,0,-3)$。
- 选择 $i=3$ 进行操作，$A=(2,0,2,-4)$。
- 选择 $i=4$ 进行操作，$A=(1,0,1,-2)$。
- 选择 $i=4$ 进行操作，$A=(0,0,0,0)$。

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ARC129D -1+2-1 题解

- 作者：OIer_Eternity（UID 508129）
- 发布时间：2024-08-19 19:17
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/48wdyzqr

# Description

给定一个环序列 $\{a_1,a_2,\cdots,a_n\}$，其中 $a_n$ 的下一位是 $a_1$。

现在可以进行若干次操作，每次操作任意选定一个位置 $i\in[1,n]$，并将该位置的权值加上 $2$，前后相邻位置的权值分别减去 $1$。

求将该序列全部变为 $0$ 所需要的最少操作次数，若无解则输出 `-1`。

# Solution

（事实上这题只需观察性质即可，并不需要推特别复杂的式子）

首先很容易观察到每一次操作不会改变 $\sum a_i$，因此若 $\sum a_i\not=0$ 则无解。

但仅仅有这一个性质还不够，而对于此类问题，可以考虑从差分数组或前缀和数组中寻找性质。

在经过探究后，可以发现本题的操作性质出现在前缀和数组之中。

记 $s_i=\sum\limits_{j=1}^i a_j$，我们考虑每次操作对前缀和数组 $\{s_1,s_2,\cdots,s_n\}$ 的影响，经过简单的推导可以发现：

- 若选择的位置 $k\in[2,n-1]$，前缀和数组将会变为 $\{s_1,s_2,\cdots,s_{k-1}-1,s_k+1,s_{k+1},\cdots,s_n\}$。

- 若选择的位置 $k=1$，前缀和数组将会变为 $\{s_1+2,s_2+1,s_3+1,\cdots,s_n+1,s_n\}$。

- 若选择的位置 $k=n$，前缀和数组将会变为 $\{s_1-1,s_2-1,s_3-1,\cdots,s_n-2,s_n\}$。

可以发现 $\sum s_i$ 的变化量始终是 $n$ 的倍数，那么说明若前缀和的和不为 $n$ 的倍数则无解。

接着考虑如何计算最少的操作次数。

首先我们先花费 $\dfrac{|\sum s_i|}n$ 的代价将 $\sum s_i$ 变为 $0$，因为只有这么做才有可能满足条件。

而接下来的操作就是选择 $[1,n-1]$ 中的任意位置 $p$，并将 $s_p$ 减去 $1$，$s_{p+1}$ 加上 $1$。

而若需要进行该种操作，$s_i$ 的任意前缀和必须不小于 $0$。

则我们可以计算出 $s_i$ 的 $n$ 个前缀和中最小的值 $\text{Min}$。

若 $\text{Min}$ 为负数，我们需要通过一些操作将其变为 $0$。

可以发现若我们同时选择位置 $1$ 和位置 $n$ 进行操作，$s_1$ 会被加上 $1$，$s_{n-1}$ 则会被减去 $1$。

因此我们只需要花费 $-2\times\text{Min}$ 的代价让 $s_1\leftarrow s_1-\text{Min}$  即可（因为 $\text{Min}<0$）。

最后只需加上选择 $[1,n-1]$ 中的任意位置 $p$，将 $s_p$ 减去 $1$，$s_{p+1}$ 加上 $1$ 的代价即可，详细过程可以结合代码理解。

# AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
int n;
long long a[200005],sum;
int main(){
    scanf("%d",&n);
    for (int i=1;i<=n;i++) scanf("%lld",&a[i]),a[i]+=a[i-1],sum+=a[i];
    if (sum%n||a[n]) return !puts("-1");
    sum/=n;
    for (int i=1;i<n;i++) a[i]-=sum;
    if (sum>0) a[n-1]-=sum;
    else a[1]-=sum;
    sum=abs(sum);
    long long cnt=0,Min=0;
    for (int i=1;i<=n;i++) cnt+=a[i],Min=min(Min,cnt);
    a[1]-=Min,a[n-1]+=Min,sum-=2*Min;
    long long cnt_p=0;
    for (int i=1;i<=n;i++){
        sum+=cnt_p;
        if (a[i]>0) cnt_p+=a[i];
        else cnt_p+=a[i];
    }
    printf("%lld\n",sum);
    return 0;
}
```

---

### 题解 2：[ARC129D] -1+2-1 题解

- 作者：Egg_eating_master（UID 305027）
- 发布时间：2023-03-27 15:46
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/5oew8zn3

牛逼推式子题！

首先，当 $\sum a\not=0$ 时显然无解。

设 $x_i$ 表示 $i$ 被选择的次数，那么根据题意有

$$2\times x_i-x_{i-1}-x_{i+1}+a_i=0$$

设 $d_i=x_i-x_{i-1}$，上述式子可写成

$$d_{i+1}-d_i=a_i$$

所以

$$d_i-d_1=\sum_{j=1}^{i-1}(d_{j+1}-d_j)=\sum_{j=1}^{i-1} a_j$$

因此

$$\sum_{i=1}^n(d_i-d_1)=\sum_{i=1}^n\sum_{j=1}^{i-1}a_j=\sum_{i=1}^n (n-i)\times a_i$$

$$\sum_{i=1}^nd_i=n\times d_1+\sum_{i=1}^n (n-i)\times a_i$$

另一方面，$\sum d_i=\sum (x_i-x_{i-1})=0$，所以

$$d_1=-\dfrac{\sum\limits_{i=1}^n (n-i)\times a_i}{n}$$

如果求出来 $d_1$ 不是整数，那么无解；否则就可以求出所有的 $d$。

根据定义，$x_i=x_{i-1}+d_i$，所以

$$x_i=x_1+\sum_{j=2}^i d_j\ge 0$$

我们需要构造出一组方案使得 $\sum x$ 最小，相当于要让 $x_1$ 最小。根据上面的这个限制求出其最小值即可。

时间复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 200005;
int n;
int a[maxn];
int d[maxn];
int x[maxn];
int sum;
int res;
int ans;
signed main() {
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> a[i], sum += a[i];
    if (sum != 0) {cout << -1 << endl; return 0;}
    for (int i = 1; i < n; i++) res += a[i] * (n - i);
    if (res % n) {cout << -1 << endl; return 0;}
    d[1] = -res / n;
    for (int i = 2; i <= n; i++) d[i] = d[i - 1] + a[i - 1];
    res = 0;
    for (int i = 2; i <= n; i++) {
        res += d[i];
        x[1] = max(x[1], -res);
    }
    for (int i = 2; i <= n; i++) x[i] = x[i - 1] + d[i];
    for (int i = 1; i <= n; i++) ans += x[i];
    cout << ans << endl;
    return 0;
}
```

---

### 题解 3：AT_arc129_d

- 作者：#SUSPENDED#（UID 578590）
- 发布时间：2024-11-05 21:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/oa57148v

给个很好理解的做法。

原有的操作还是太难看了，考虑变化为前缀和。然后就会发现，操作变成了在前缀和数组 $s$ 上选一个位置 $i$，$s_i\to s_i-1,s_{i+1}\to s_i+1$。

但是发现一个问题：一个环的前缀和怎么定义？这是困难的，但是不妨换一个角度，考虑 $a_i$ 是 $s_i$ 的差分数组，于是可以令 $s_i+a_i=s_{i\bmod n+1}$。这样当 $\sum a_i\not=0$ 时会出现矛盾，但是这个情况显然无解。

完成了 $s$ 的定义后就简单了。最后要还原成 $a_i=0$，变成 $s$ 则是 $s_i$ 全部相等。首先 $\sum s_i\bmod n>0$ 则无解，否则直接能操作就操作，直接模拟即可。具体地，只需要将整个环枚举两次即可。

code：

```cpp
int n,m;
ll a[N];
void Yorushika(){
	read(n);
	a[1]=0;
	rep(i,1,n){
		int x;read(x);
		if(i<n){
			a[i+1]=a[i]+x;
		}else{
			if(a[1]!=a[n]+x){
				puts("-1");
				return;
			}
		}
	}
	ll s=0;
	rep(i,1,n){
		s+=a[i];
	}
	if(s%n){
		puts("-1");
		return;
	}
	ll t=s/n,ans=0;
	rep(i,1,n){
		ll x=max(a[i]-t,0ll);
		a[i]-=x,a[i%n+1]+=x,ans+=x;
	}
	rep(i,1,n){
		ll x=max(a[i]-t,0ll);
		a[i]-=x,a[i%n+1]+=x,ans+=x;
	}
	printf("%lld\n",ans);
}
signed main(){
	int t=1;
	//read(t);
	while(t--){
		Yorushika();
	}
}
```

---

### 题解 4：ARC129D 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-12 22:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wukp99wv

挺有趣的题。自己推出来感觉挺有意思的。

首先显然若 $\sum\limits_{i=0}^{n-1} a_i \ne 0$ 就无解。

设 $b_i$ 为 $i$ 的操作次数。可得：

$$-b_{i-1} + 2b_i - b_{i+1} = a_i$$

整理得：

$$b_i = \frac{b_{i-1} + b_{i+1} - a_i}{2}$$

发现因为有 $i - 1$ 和 $i + 1$ 不好处理。考虑一个通用套路就是设 $b_i = x_i b_{i-1} + c_i$，得：

$$b_i = \frac{b_{i-1} + x_{i+1} b_{i} + c_{i+1} - a_i}{2}$$

整理得：

$$b_i = \frac{1}{2 - x_{i+1}} b_{i-1} + \frac{1}{2 - x_{i+1}} (c_{i+1} - a_i)$$

那么 $x_i = \frac{1}{2 - x_{i+1}}$，解得 $\forall i \in [1, n], x_i = 1$。那么：

$$b_i = b_{i-1} + c_{i+1} - a_i$$

得到：

$$c_i = c_{i+1} - a_i$$

发现 $b_i$ 是一个类似前缀和的形式，$b_n - b_0 = \sum\limits_{i=0}^{n-1} c_i - \sum\limits_{i=0}^{n-1} a_i = 0$，所以 $\sum\limits_{i=0}^{n-1} c_i = 0$。

设 $c_0 = c_n = t$，那么 $i \in [1, n - 1], c_i = t - \sum\limits_{j=i}^{n-1} a_j$，$c_0 = t$。因为 $\sum\limits_{i=0}^{n-1} c_i = 0$，所以 $t$ 可以解出来，如果 $t$ 是小数就无解。

那我们现在得到了每个 $c_i$，剩下的就是求 $\sum\limits_{i=0}^{n-1} b_i$ 的最小值，并要求 $b_i = b_{i-1} + c_i, \forall i \in [0, n - 1], b_i \ge 0$。

设 $b_0 = k$，那 $b_i$ 和 $\sum\limits_{i=0}^{n-1} b_i$ 是关于 $k$ 的一次函数，并且斜率都为正。因此我们二分最小的 $k$ 使得 $\forall i \in [0, n - 1], b_i \ge 0$，得到 $k$ 后一遍递推即可求出答案。

时间复杂度 $O(n \log V)$，$V$ 为值域。

[code](https://atcoder.jp/contests/arc129/submissions/41326577)

---

### 题解 5：题解：AT_arc129_d [ARC129D] -1+2-1

- 作者：终焉折枝（UID 837396）
- 发布时间：2026-09-28 10:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uyoosp85

## AT_arc129_d *2300

[D - -1+2-1](https://atcoder.jp/contests/arc129/tasks/arc129_d)

给出一个 $a_i$ 的序列，给出操作，选择下标 $i$，使得 $A_i + 2$，$A_{i - 1} - 1, A_{i + 1} - 1$。最终求一个最少的操作次数，使得序列全部变为 $0$。

$1 \le n \le 2000, -100 \le A_i \le 100$。

---

因为选择每次操作进行操作之后，序列的 $\sum$ 是不变的，那么对于是否合法的第一个条件就是初始的 $\sum$ 一定要是 $0$。

其次考虑这个操作对序列的变化，考虑到对于原序列的操作是 $-1 + 2 - 1$，这个显然是复杂的，我们考虑转到其他的部分。定义 $c_i$ 表示 $i$ 这个位置进行了多少次操作，那么对于所有操作完成之后，这个位置应该变为 $0$，有：

$$
2 \times c_i - c_{i - 1} - c_{i + 1} + a_i = 0
$$

考虑对 $c_i$ 作差分，定义 $d_i = c_i - c_{i - 1}$，那么上式可变形为：

$$
(c_{i + 1} - c_i) - (c_i - c_{i - 1}) = a_i \implies d_{i + 1} - d_i = a_i
$$

对两边进行求和，$\sum (d_j - d_{j - 1})$ 是一个裂项，中间消除一下，得到：

$$
d_i - d_1 = \sum_{j = 1} ^ {i - 1} a_j \implies d_i = d_1 + \sum_{j = 1} ^ {i - 1} a_j
$$

由于 $c_i$ 是环形差分，必定满足 $\sum_{i = 1} ^ n d_i = 0$，将 $d_i$ 代入求和：

$$
\sum_{i = 1} ^ n (d_1 + \sum_{j = 1} ^ {i - 1} a_j) = n \times d_1 + \sum_{j = 1} ^ n (n - j) a_j = 0
$$

展开得 $n \times d_1 + n \sum a_i - \sum a_i \times i = 0$，解方程得：

$$
d_1 = \frac{\sum a_i \times i - n \sum a_i}{n}
$$

如果解出来 $d_1$ 不是整数则不合法，求出 $d_1$ 后即可递推求出所有的 $d_i$。
最后考虑求解 $c_i$，设 $S_1 = 0$，$S_i = \sum_{j = 2}^i d_j$，则有 $c_i = c_1 + S_i$。由于操作次数不能为负，需满足 $c_i \ge 0$，因此取最小合法的非负整数 $c_1 = \max(0, -\min_{i \in [1, n]} S_i)$，依次解出所有 $c_i$ 求和即可。

时间复杂度 $\mathcal{O}(n)$。

---

### 题解 6：题解：AT_arc129_d [ARC129D] -1+2-1

- 作者：Aohana（UID 1343201）
- 发布时间：2026-09-14 17:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qa4ce6sr

### Sol

先考虑无解情况，就是 $\sum_{i = 1}^n a_i \neq 0$，因为这里的所有操作都不改变总和。

接下来，我们考虑一般情况。

我们设操作了第 $i$ 个点 $x_i$ 次，最后就是需要 $\sum_{i = 1}^n x_i$ 最小并且满足：

$$
2 \times x_i - x_{i - 1} - x_{i + 1} + a_i = 0
$$

然后，对于这种问题，我们比较固定的分析方法是从前缀和或者差分的角度考虑。

这里，我将用差分的角度来解决这个题，设 $d_i = x_i - x_{i - 1}$。

利用他是差分数组那么 $x_i = x_1 + \sum_{j = 2}^i d_j$。

显然，想要让 $\sum_{i = 1}^n x_i$ 最小，则令 $x_1$ 最小即可，并且上面这个式子就一定要 $\geq 0$。

因为操作次数不能是负数。

在这个限制条件的基础上，去求 $x_1$ 的最小值就可以得到整道题的答案。

现在的问题，就转化成了如何去求解 $d$ 数组。

首先，设 $d$ 数组后，最后合法的条件就变为了 $d_{i + 1} - d_{i} = a_i$。

那这样子的话，我们发现只要知道了 $d_1$，我们就知道了整个 $d$ 数组。

利用 $d$ 数组是差分数组的性质，我们可以做如下推导：

$$
\sum_{i = 1}^n (d_i - d_1) = \sum_{i = 1}^n \sum_{j = 1}^{i - 1} (d_{j + 1} - d_{j}) = \sum_{i = 1}^n \sum_{j = 1}^{i - 1} a_j = \sum_{i = 1}^n (n - i) \times a_i
$$

$$
\sum_{i = 1}^n d_i = n \times d_1 + \sum_{i = 1}^n (n - i) \times a_i
$$

那么移项，就可以直接求出来 $d_1$ 了，整个 $d$ 数组我们就都知道了。

特别地，如果说 $d_1$ 不是整数，那么就无解了。

```
#include <cstdio>
#include <cstring>
#include <iostream>
#include <algorithm>

using namespace std;

typedef long long LL;

const int N = 200010;

int n;
int a[N];
LL d[N], x[N];

int main()
{
	scanf("%d", &n);
	
	int s = 0;
	for (int i = 1; i <= n; i ++ ) 
	{
		scanf("%d", &a[i]);
		s += a[i];
	}
	
	if (s)
	{
		puts("-1");
		return 0;
	}
	
	LL d1 = 0;
	for (int i = 1; i <= n; i ++ ) d1 += (n - i) * a[i];
	
	if (d1 % n)
	{
		puts("-1");
		return 0;
	}
	
	d[1] = -d1 / n;
	for (int i = 2; i <= n; i ++ ) d[i] = d[i - 1] + a[i - 1];
	
	LL x1 = 0;
	for (int i = 2; i <= n; i ++ )
	{
		x1 += d[i];
		x[1] = max(x[1], -x1);
	}
	
	for (int i = 2; i <= n; i ++ ) x[i] = x[i - 1] + d[i];
	
	LL res = 0;
	for (int i = 1; i <= n; i ++ ) res += x[i];
	printf("%lld\n", res);
	
	return 0;
}
```

---

### 题解 7：题解：AT_arc129_d [ARC129D] -1+2-1

- 作者：TP2010（UID 1636468）
- 发布时间：2026-10-12 08:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ub3fqtdr

先判总和是否为 $0$。

考虑分析前缀和数组的变化。

如果选择了 $[2,n-1]$，则会对 $A_{i-1},A_i$ 做 $-1,+1$。

如果选择了 $1$，则为 $+2,+1,+1,\dots,+1,+1,0$。

如果选择了 $n$，则为 $-1,-1,-1,\dots,-1,-2,0$。

然后可以发现总和的变化量始终是 $n$ 的倍数。

所以我们可以判一下前缀和之和是否是 $n$ 的倍数。

然后，我们就根据总和把后面两个操作做了，把总和调整为 $0$，然后再做第一个。

此时，我们要保证前缀和均 $\ge 0$ 才可以只用操作 $1$ 完成。

记前缀和最小的一个为 $m$。

我们需要让 $m\ge 0$，可以考虑同时用前面两种操作，则 $A_1,A_{n-1}$ 分别 $+1,-1$，那么所有前缀和也会加一。

复杂度 $O(n)$。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define LG(x) (31^__builtin_clz(x))
#define ll long long 
#define pii pair<int,int>
#define x first
#define y second
const int N=200005,mod=998244353;

namespace Fastio{
    #define SIZIO (1<<22)
    #define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
    #define pc(c) ((wrp==wbuf+SIZIO)&&(fwrite(wbuf,1,SIZIO,stdout),wrp=wbuf),(*wrp++)=c)
    char buf[SIZIO+1],*rp1,*rp2;
    char wbuf[SIZIO+1],*wrp=wbuf;
    inline int read(){
        int d=0,f=0;char ch=gc();
        while (!isdigit(ch)) f|=(ch=='-'),ch=gc();
        while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
        return f?-d:d;
    }
    inline void read(char &c){c=gc();while(c<33||c>126) c=gc();}
    inline void cmax(int &x,int y) {(x<y)&&(x=y);} 
    inline void cmin(int &x,int y) {(x>y)&&(x=y);} 
};using namespace Fastio;
inline void add(int &x,int y) {x+=y;(x>=mod)&&(x-=mod);}

int n;
ll a[N],b[N];

signed main(){
    n=read();
    for (int i=1;i<=n;i++) a[i]=a[i-1]+read();
    if (a[n]) {puts("-1");return 0;}
    ll ans=0;ll sum=0;
    for (int i=1;i<=n;i++) sum+=a[i];
    if (sum%n) {puts("-1");return 0;}
    if (sum<0){
        ans=-sum/n;a[1]+=ans*2;
        for (int i=2;i<n;i++) a[i]+=ans;
    }
    if (sum>0) {
        ans=sum/n;a[n-1]-=ans*2;
        for (int i=1;i<n-1;i++) a[i]-=ans;
    }

    ll mn=1e18;
    for (int i=1;i<=n;i++) b[i]=b[i-1]+a[i],mn=min(b[i],mn);
    if (mn<0){
        ans-=mn*2,a[1]-=mn,a[n-1]+=mn;
    }
    for (int i=1;i<n;i++){
        if (a[i]<0) {puts("-1");return 0;}
        ans+=a[i],a[i+1]+=a[i];
    }
    printf("%lld\n",ans);
    return 0;
}
```
:::

---

### 题解 8：题解：AT_arc129_d [ARC129D] -1+2-1

- 作者：FstAutoMaton（UID 677234）
- 发布时间：2025-09-26 15:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/m7yt6em0

## [[ARC129D] -1+2-1](https://www.luogu.com.cn/problem/AT_arc129_d)

很厉害的推式子题，要多训式子了。

下面默认下标为 $0$ 时是 $n$，为 $n+1$ 时是 $1$。

可以先非常典型的设 $x_i$ 表示 $i$ 操作了多少次（$x_i\geq 0$），那么答案就是 $\sum_{i=1}^{n}x_i$。

考察 $x$ 的性质，不难发现有 $2\times x_i-x_{i-1}-x_{i+1}+a_i=0$。

发现上面的式子有个同构，设 $b_i=x_i-x_{i-1}$，有 $b_{i+1}-b_i=a_i$。

接着考察性质，发现本题中 $\sum_{i=1}^{n} a_i$ 如果不等于 $0$ 一定无解，所以我们只要考虑 $\sum_{i=1}^{n}a_i=0$ 的情况。

发现把若干个 $a$ 加起来的结果会产生相消，所以不妨加起来：

$$b_i-b_1=\sum_{j=1}^{i-1}a_j$$

再发现 $\sum_{i=1}^{n}b_i$ 是等于 $0$ 的，所以不妨把上面那个式子也加起来：

$$\sum_{i=1}^{n}b_i-b_1=\sum_{i=1}^{n}\sum_{j=1}^{i-1}a_j=\sum_{i=1}^{n}(n-i)a_i$$

把 $-nb_1$ 移到右边去就构造出了 $\sum_{i=1}^{n}b_i$，于是有：

$$\sum_{i=1}^{n}b_i=nb_1+\sum_{i=1}^{n}(n-i)a_i=0$$

解个方程有：

$$b_1=-\frac{\sum_{i=1}^{n}(n-i)a_i}{n}$$

接着我们就可以递推出 $b$ 数组的所有值了。

接着考虑解决 $x$，因为 $x_i=x_{i-1}+b_i$，所以只需要确定 $x_1$ 的最小值即可。

由于我们有 $x_i\geq 0$ 的性质，所以说只要递推一遍，将 $b$ 的前缀和中最小的数的相反数和 $0$ 取 ```max``` 即可，具体实现细节可看代码。

总时间复杂度 $\operatorname{O}(n)$。

[code](https://atcoder.jp/contests/arc129/submissions/69620996)

---

### 题解 9：题解：AT_arc129_d [ARC129D] -1+2-1

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-09 05:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6vpbtmld

首先注意到我们的操作不会改变环上所有数的和，因此如果所有数的和不是 $0$ 一定无解。

设 $x_i$ 表示 $i$ 位置被操作了多少次，有：

$$- x_{i - 1} + 2x_{i} - x_{i + 1} + a_i = 0$$

即：

$$- x_{i - 1} + 2x_{i} - x_{i + 1} = -a_i$$

有多少个未知数呢？$n$ 个。

这样的方程有多少个呢？$n$ 个。

于是想到高斯消元。

但理论上高斯消元的复杂度是 $O(n^3)$ 的，我们该怎么办呢？

这个时候就需要灵活运用高斯消元了：我们消元的时候只需要处理两个方程里非 $0$ 位就行了，而非 $0$ 位个数很少，因此实际复杂度其实只有 $O(n)$。

到这里结束了吗？并没有。

如果你真的去写了高斯消元，你发现消到最后一行的时候把所有未知数都消没了，得到了一个形如 $0 = 0$ 的东西，我们失败了吗？

并没有。

根据高斯消元的性质，我们知道：如果消出了 $0 = 0$，代表方程组有多解。

存在多解？为啥呢？

我们发现：如果一个形如 $x_1, x_2, x_3, \cdots, x_n$ 的消除次数符合题目要求，那么 $x_1 + k, x_2 + k, x_3 + k, \cdots, x_n + k$ 一定也符合要求。

这时我们该怎么办呢？

考虑直接指定 $x_n = 0$，这样消到最后就有解了。

于是我们的高斯消元就完成了，我们求出了所有 $x_i$ 的值，下一步呢？

$x_i$ 不可能存在小数，因此如果存在小数，一定是无解的。

$x_i$ 也不可能是负数，因此如果最后求出的 $x_i$ 有负数，我们就把所有 $x_i$ 整体平移一下，然后所有 $x_i$ 的和就是答案了。

这个办法相比题解区其他方法要麻烦好多，提出这个方法仅供思维拓展，不建议使用。

---

### 题解 10：[ARC129D] -1+2-1 题解

- 作者：Phartial（UID 376161）
- 发布时间：2023-03-30 14:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1gsvx062

不是很懂为啥这题有 2300.jpg

首先显然在经过一次操作后 $\displaystyle\sum_{i=1}^na_i$ 不变，所以有解的充分条件为 $\displaystyle\sum_{i=1}^na_i=0$。

我们设 $x_i$ 表示我们对下标 $i$ 进行了 $x_i$ 次这样的操作，那么我们有一系列方程，其中每个方程都形如 $a_i-x_{i-1}-x_{i+1}+2x_i=0$。考虑通过 $x_1,x_2$ 推出后续的数，我们有：

$$
x_i=a_{i-1}-x_{i-2}+2x_{i-1}
$$

于是可以得到：

$$
\begin{aligned}
  x_1&=x_1\\
  x_2&=x_2\\
  x_3&=a_2-x_1+2x_2\\
  x_4&=a_3-x_2+2x_3&=a_3+2a_2-2x_1+3x_2\\
  &\vdots
\end{aligned}
$$

定理 1：对所有 $i\ge 2$，$x_i$ 必定可以表示为 $v_i-(i-2)x_1+(i-1)x_2$ 的形式，且 $v_i=a_{i-1}-v_{i-2}+2v_{i-1}$。

证明：

考虑归纳。我们在上面列出的方程中已经证明了对 $i=2,3$ 来说定理 1 成立，对 $i\ge 4$，我们有：

$$
\begin{aligned}
  x_i
  &=a_{i-1}-x_{i-2}+2x_{i-1}\\
  &=a_{i-1}-(v_{i-2}-(i-4)x_1+(i-3)x_2)+2(v_{i-1}-(i-3)x_1+(i-2)x_2)\\
  &=a_{i-1}-v_{i-2}+(i-4)x_1-(i-3)x_2+2v_{i-1}-2(i-3)x_1+2(i-2)x_2\\
  &=(a_{i-1}-v_{i-2}+2v_{i-1})+[i-4-2(i-3)]x_1+[-(i-3)+2(i-2)]x_2\\
  &=v_i-(i-2)x_1+(i-1)x_2\\
\end{aligned}
$$

故得证。

考虑 $x_{n+1}$，我们知道它等于 $v_{n+1}-(n-1)x_1+nx_2$，但同时由于 $a_i$ 的循环性，它也等于 $x_1$。于是有 $x_1-x_2=\dfrac{v_{n+1}}{n}$，因为 $x_1,x_2$ 都为整数，所以有解的充要条件是 $n\mid v_{n+1}$。以下设 $d=\dfrac{v_{n+1}}{n}=x_1-x_2$。

那么我们可以使用 $x_1$ 和 $d$ 得出剩下所有 $x_i$。具体的，我们有：

$$
\begin{aligned}
  x_i
  &=v_i-(i-2)x_1+(i-1)x_2\\
  &=v_i-(i-2)x_1+(i-1)(x_1-d)\\
  &=v_i-(i-1)d+x_1\\
\end{aligned}
$$

因为我们要求 $x_i\ge 0$ 的同时使得 $\displaystyle\sum_{i=1}^nx_i$ 的值最小，且 $x_i$ 都为 $x_1$ 加上一个数，所以我们需要让 $x_1$ 最小，因此有：

$$
x_i=v_i-(i-1)d+x_1\ge 0\\
x_1\ge (i-1)d-v_i\\
x_1=\max((i-1)d-v_i)
$$

注意到 $x_1\ge 0$，所以最后 $x_1$ 还要和 $0$ 取 $\max$。然后直接算出剩下的 $x_i$，累加答案即可。

```cpp
#include <numeric>
#include <iostream>

using namespace std;
using LL = long long;

const int kN = 2e5 + 2;

int n, a[kN];
LL v[kN], x1, ans;

int main() {
  ios_base::sync_with_stdio(0), cin.tie(0);
  cin >> n;
  for (int i = 1; i <= n; ++i) {
    cin >> a[i];
  }
  if (accumulate(a + 1, a + n + 1, 0) != 0) {
    cout << "-1";
    return 0;
  }
  for (int i = 3; i <= n + 1; ++i) {
    v[i] = a[i - 1] - v[i - 2] + 2 * v[i - 1];
  }
  if (v[n + 1] % n != 0) {
    cout << "-1";
    return 0;
  }
  LL d = v[n + 1] / n;
  for (int i = 2; i <= n; ++i) {
    x1 = max(x1, (i - 1) * d - v[i]);
  }
  for (int i = 1; i <= n; ++i) {
    ans += x1 - (i - 1) * d + v[i];
  }
  cout << ans;
  return 0;
}
```

---

