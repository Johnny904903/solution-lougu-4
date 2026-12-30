# AT_abc474_f Increment All Divisors

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 莫比乌斯反演
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc474_f

## 题目描述

给定一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\cdots,A_n)$。

你可以对 $A$ 执行以下操作任意次数。

+ 选择一个整数 $i$，满足 $1\le i\le N$。对于 $i$ 的每个正整数约数 $j$，将 $A_j$ 加 $1$。

判断是否可以在进行若干次操作后，使得 $A$ 的所有元素相等。如果可以，求出所需的最少操作次数。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$
>
> $A_1 A_2 \cdots A_n$

## 输出格式

如果可以使 $A$ 的所有元素相等，输出所需的最少操作次数；否则，输出 $−1$。

## 样例

### 样例输入 #1

```text
3
4 7 4
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
5
1 3 4 5 6
```

### 样例输出 #2

```text
5
```

### 样例输入 #3

```text
2
5 2
```

### 样例输出 #3

```text
-1
```

## 提示

### 样例说明 1

第 $1$ 次操作选择 $i=3$，则 $A=(5,7,5)$。

第 $2$ 次操作选择 $i=3$，则 $A=(6,7,6)$。

第 $3$ 次操作选择 $i=3$，则 $A=(7,7,7)$。

无法在少于 $3$ 次操作内使 $A$ 的所有元素相等，因此答案为 $3$。

### 约束条件

- $1\le N\le 2\times 10^5$
- $1\le A_i\le 10^9$
- 所有输入值均为整数

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：Increment All Divisors

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-09-07 13:06
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/mwoe7t9q

橙题做法。

设最终要使得所有数均为 $k$，第 $i$ 个数需要增加 $x_i$ 次，则有：

+ $x_n=k-A_n$；
+ 对于所有 $1 \le i < n$，$x_i=k-A_i-\sum_{j=2}^{\lfloor n/i \rfloor} x_{ij}$。

容易发现，所有的 $x_i$ 都可以写成 $p_ik-q_i$ 的形式，且 $p_i,q_i$ 可以通过上面的递推以 $O(n \log n)$ 的时间复杂度求出来。

所有的 $x_i$ 显然应该大于 $0$，即所有 $p_ik \ge q_i$。

求出满足这些不等式的最小整数 $k$，并输出 $\sum_{i=1}^{n} (p_ik-q_i)$ 即可。

[submisson](https://atcoder.jp/contests/abc474/submissions/79015790)

---

### 题解 2：题解：AT_abc474_f Increment All Divisors

- 作者：__EternalLife__（UID 1068781）
- 发布时间：2026-09-07 12:44
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/u3fkh9n7

切不了绿，退役吧。

令 $c_i$ 表示选择操作 $i$ 的次数，$f(i)$ 表示 $a_i$ 被加了多少次，则
$$
f(i)=\sum_{j=ki,k\in \N^+} c_j=c_i+\sum_{d=ki,k>1}c_j
$$
故题目转化为要求一个 $X$，使得对于 $\forall i\in[1,n]$，满足
$$
A_i+f(i)=X \Longrightarrow f(i)=X-A_i
$$
令 $S_i=\sum_{d=ki,k>1}c_j$，则 
$$
c_i+S_i=f(i)=X-A_i\\
c_i=X-A_i-S_i
$$
因为有 $c_i\geq 0$，故 $X\geq A_i+S_i$。

如果我们能求出 $S_i$，那么 $X$ 的范围也就能求，这题也就解决了。遗憾的是，我们并不能求出 $S_i$，因为求 $S_i$ 就得知道 $c_j$，想求 $c_j$ 就得知道 $X$，死循环。

那么考虑将 $c_i$ 转化为关于 $X$ 的一次函数形式，于是令
$$
c_i=a_iX+b_i
$$
则
$$
S_i=\sum_{d=ki,k>1}c_j=\left(\sum_{d=ki,k>1}a_j\right)X+\sum_{d=ki,k>1}b_j
$$
$$
a_i=1-\sum_{d=ki,k>1}a_j,b_i=-A_i-\sum_{d=ki,k>1}b_j
$$
然后你就能逆推求出 $a_i,b_i$ 了。

由于 $c_i\geq0\Longrightarrow a_iX+b_i\geq0$，则
$$
\begin{cases}
X\geq \left\lceil-\frac{a_i}{b_i}\right\rceil &a_i>0\\\\
X\le \left\lfloor-\frac{a_i}{b_i}\right\rfloor &a_i<0
\end{cases}
$$
那么可以求出 $X$ 的范围，而题目要求最小化 $\sum_{i=1}^n c_i=\left(\sum_{i=1}^na_i\right)X+\sum_{i=1}^nb_i$，一次函数求最值，不用教了吧。
:::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int maxn=2e5+10;
int n,A[maxn];
int a[maxn],b[maxn];
int l,r=1e18;
int Ceil(int n,int d){//向上取整 
	if(n>=0) return (n+d-1)/d;
	return n/d;
}
int Floor(int n,int d){//向下取整 
	if(d<0) n=-n,d=-d;
	if(n>=0) return n/d;
	return -(-(n+d-1)/d);
}
int suma,sumb;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>A[i];
	for(int i=n;i>=1;i--){
		a[i]=1; b[i]=-A[i];
		for(int j=i*2;j<=n;j+=i) a[i]-=a[j],b[i]-=b[j];
		suma+=a[i]; sumb+=b[i];
	}
	bool fl=0;
	for(int i=1;i<=n;i++){
		if(a[i]>0) l=max({l,A[i],Ceil(-b[i],a[i])});
		else if(a[i]<0) r=min(r,Floor(-b[i],a[i]));
		else{
			if(b[i]<0) fl=1;
		}
	}
	if(l>r||fl){//无解条件 
		cout<<-1; return 0;
	}
	cout<<min(l*suma+sumb,r*suma+sumb);
 	return 0;
}
```
:::

---

### 题解 3：abc474f 题解

- 作者：yang_cm（UID 715447）
- 发布时间：2026-09-06 19:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vi4tx34h

设 $x_i$ 表示选择 $i$ 增加的次数，显然 $x_i$ 是非负整数。

假设最终所有数都变为 $C$。

因为 $1$ 是所有数的约数，所以无论是什么操作都会使得第 $1$ 项增加 $1$。即总操作次数

$$
K=\sum x_i=C-A_1.
$$

本题要求最小化 $K$，根据上式，即最小化 $C$。

试图求出 $C$ 的范围。

---

只有当选择的 $i$ 是 $j$ 的倍数时，才能使 $A_j$ 增加 $1$。

即 $A_j$ 的总增加量为

$$
\sum_{j|i}x_{i}
$$

即

$$
\sum_{j|i}x_{j}=C-A_j
$$

记 $d_j=C-A_j$，有

$$
d_j=\sum_{j|i}x_{j}
$$

---

莫比乌斯反演

$$
x_j=\sum_{j|i}\mu\left(\frac{i}{j}\right)d_i
$$

即

$$
x_i=\sum_{m=1}^{\lfloor n/i\rfloor}\mu(m)d_{im}
$$

带入 $d$ 的定义

$$
x_i=\sum_{m=1}^{\lfloor n/i\rfloor}\mu(m)(C-A_{im})
$$

整理

$$
x_i=C\sum_{m=1}^{\lfloor n/i\rfloor}\mu(m)-\sum_{m=1}^{\lfloor n/i\rfloor}\mu(m)A_{im}
$$

定义

$$
M_i=\sum_{m=1}^{\lfloor n/i\rfloor}\mu(m),\\
B_i=\sum_{m=1}^{\lfloor n/i\rfloor}\mu(m)A_{im}
$$

于是

$$
x_i=C\cdot M_i-B_i
$$

---

$x_i$ 是非负整数，故

$$
C\cdot M_i-B_i\ge 0
$$

这给出了 $C$ 的上下界，即

- $M_i>0$ 时，$C\ge\lceil B_i/M_i\rceil$.

- $M_i<0$ 时，$C\le\lfloor B_i/M_i\rfloor$.

- $M_i=0$ 时，要求 $B_i\le 0$，否则无解.

此外，元素只会增加，故

$$
C\ge \max A_i
$$

如果 $C$ 的取值范围为空，无解；如果不为空，取最小整数，答案就是 $C-A_1$。

---

预处理莫比乌斯函数前缀和 $S_i=\sum_{j=1}^i\mu(j)$。

此时 $M_i=S_{\lfloor n/i\rfloor}$。

对于 $B_i$，直接暴力计算，调和级数 $\mathcal{O}(n\log n)$.

总复杂度也是 $\mathcal{O}(n\log n)$ 的。

:::success[参考实现]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int MAXN = 2e5 + 10;

int n, A[MAXN], mu[MAXN], smu[MAXN], B[MAXN];
vector<int> pri;

bool vis[MAXN];

void pre() {
   mu[1] = 1;
   for (int i = 2; i <= n; i ++) {
      if (!vis[i]) {
         pri.push_back(i);
         mu[i] = -1;
      }
      for (int j : pri) {
         if (i * j > n) break;
         vis[i * j] = true;
         if (i % j == 0) {
            mu[i * j] = 0;
            break;
         } else mu[i * j] = -mu[i];
      }
   }
   for (int i = 1; i <= n; i ++) smu[i] = smu[i - 1] + mu[i];
   for (int i = 1; i <= n; i ++)
      for (int m = 1; m <= n / i; m ++)
         B[i] += mu[m] * A[i * m];
}

signed main() {
   cin.tie(0) -> sync_with_stdio(0);
   cin >> n;
   for (int i = 1; i <= n; i ++) cin >> A[i];
   pre();
   int L = 0, R = (1LL << 62);
   for (int i = 1; i <= n; i ++) L = max(L, A[i]);
   for (int i = 1; i <= n; i ++) {
      int M = smu[n / i];
      if (M > 0) L = max(L, (int)ceil(1.0 * B[i] / M));
      else if (M < 0) R = min(R, (int)floor(1.0 * B[i] / M));
      else if (B[i] > 0) {
         cout << -1 << '\n';
         return 0;
      }
   }
   if (L > R) cout << -1 << '\n';
   else cout << L - A[1] << '\n';
}
```
:::

---

### 题解 4：题解：AT_abc474_f Increment All Divisors

- 作者：AC_borten_qwq（UID 1750607）
- 发布时间：2026-09-07 22:42
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/4lg1i7ju

## 思路

这个题还是很巧妙的呢。

我们可以设定最后都加成 $d$，那么需要动用操作 $i=n$ 的次数就一定是 $d-a_n$ 次，这里我们称 $e_n$ 为需要动用的。然后，我们推广到一般情况，我们需要动用操作 $i=u$ 的次数就一定是 $d-a_u-\sum_{x=2}^{n\div x}e_{x\times u}$。

那么由于一直都是在减一次式，所以最终的结果也是关于 $d$ 的一次式。我们可以存为 $b_i\times d+c_i$。

然后由于我们对于每个数都要操作非负整数数次，则需要 $b_i\times d\ge -c_i$。如果 $b_i=0$，则需要 $-c_i\le 0$，否则一定无解。不然，就一定会解出一个范围。最后我们看是否有满足所有范围的数即可，没有就直接输出 $-1$。

如果有解，因为每操作 $1$ 次都会把 $a_1$ 加一，所以我们用有解范围最小值减去 $a_1$ 即可。

## 代码

```cpp
//code by AC_borten_qwq(1750607)
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,a[200005],b[200005],c[200005],l,r=1e18;
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++)
	cin>>a[i];
	l=a[1];
	for(int i=n;i>=1;i--){
		b[i]=1,c[i]=-a[i];
		for(int j=i+i;j<=n;j+=i)
		b[i]-=b[j],c[i]-=c[j];
		if(b[i]==0){
			if(c[i]<0){
				cout<<-1;
				return 0;
			}
		}
		else{
			double jl=-c[i]*1.0/b[i];
			if(b[i]>0)l=max(l,(int)ceil(jl));
			else r=min(r,(int)jl);
		}
	}
	if(l>r)cout<<-1;
	else cout<<l-a[1];
}
```

[AC 记录](https://atcoder.jp/contests/abc474/submissions/79036939)

---

### 题解 5：题解：AT_abc474_f Increment All Divisors

- 作者：KingGojianOfYue（UID 765376）
- 发布时间：2026-09-07 21:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ckekr6dm

令 $tag_i$ 表示第 $i$ 个位置操作多少次，$c$ 表示目标的相同值。

我们有：$\sum_{n|d}tag_d=c-a_n$。则最终的每个 $tag_i$ 都可以变成 $kc+b$ 的形式，将其限制为非负即可，若最终无解输出 $-1$。

而已知 $\sum_{n|d}tag_d=c-a_n$ 求每个 $tag_n$ 显然可以直接 Dirichlet 差分，套模板即可，最终复杂度是 $O(n\ln n\ln n)$。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int N=2e5+5;
bitset<N>b;
pair<long long,long long>p[N];
int n;long long a[N],ans,c;
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n;for(int i=1;i<=n;++i)cin>>a[i],p[i]=make_pair(1,-a[i]);
	for(int i=2;i<=n;++i)if(!b[i])
		for(int j=1,ij=i;ij<=n;p[j].first-=p[ij].first,p[j].second-=p[ij].second,b[ij]=true,ij+=i,++j);
	for(int i=1;i<=n;++i){
		if(p[i].first>0&&p[i].second<0)c=max(c,(-p[i].second+p[i].first-1)/p[i].first);
	}for(int i=1;i<=n;++i){
		if(p[i].first*(__int128)c+p[i].second<0)return cout<<-1,0;
	}cout<<c-a[1];
	return 0;
}
```

---

### 题解 6：题解：AT_abc474_f Increment All Divisors

- 作者：Lovya（UID 555868）
- 发布时间：2026-09-07 09:21
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/mfsp6glh

设我们对第 $i$ 个数进行了 $x_i$ 次操作，最终所有元素都变为 $T$。显然，$T\ge \max \limits_i A_i$。

故有 $A_k+\sum \limits_{k \mid i} x_i=T$。

设 $S_k$ 表示所有 $k$ 的倍数下标被操作的总次数，即 $S_k=\sum \limits_{m=1}^{\lfloor \frac{N}{k} \rfloor} x_{mk}$。

所以，有 $A_k+S_k=T$，即：

$$S_k = T - A_k \quad \text{(1)}$$

$$\because S_k=\sum \limits_{m=1}^{\lfloor \frac{N}{k} \rfloor} x_{mk}$$

$$
\therefore
S_k=x_k+x_{2k}+x_{3k}+\cdots+x_{\lfloor \frac{N}{k} \rfloor k}
$$

$$
\Downarrow
$$

$$
x_k=S_k-(x_{2k}+x_{3k}+\cdots+x_{\lfloor \frac{N}{k} \rfloor k}) \quad \text{(2)}
$$

如果我们从 $N$ 到 $1$ 倒序计算，那么当计算 $x_k$ 时，所有 $m \ge 2$ 的 $x_{mk}$ 都已经算出来了。

由 $(2)$ 式可得：

$$
x_k=S_k-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} x_{mk} \quad \text{(3)}
$$

将 $(1)$ 式代入可得：

$$
x_k =(T - A_k)-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} x_{mk}  \quad \text{(4)}
$$

假设对于每个更大的下标 $mk$，我们已经有：

$$x_{mk} = a_{mk} \cdot T - b_{mk}$$

故，代入 $(4)$ 得：

$$
\begin{aligned}
x_k & =(T - A_k)-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} x_{mk}
\\ 
& = (T - A_k)-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} (a_{mk} \cdot T - b_{mk})
\\
& = (T - A_k)-T \sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} a_{mk} + \sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} b_{mk}
\\
& = (1-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} a_{mk})T-(A_k-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} b_{mk})
\end{aligned}
$$

故有：

$$
x_k=(1-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} a_{mk})T-(A_k-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} b_{mk}) \quad \text{(5)}
$$

于是我们得到了 $x_k$ 的线性形式 $x_k=a_k\cdot T+b_k$，由 $(5)$ 得 $a_k,b_k$ 的线性推导式：

$$
\begin{cases}
a_k=1-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} a_{mk}
\\
b_k=A_k-\sum \limits_{m=2}^{\lfloor \frac{N}{k} \rfloor} b_{mk}
\end{cases}
$$

于是我们就可以递推得到所有 $a_k$ 与 $b_k$。

由于 $x_j$ 的定义，所以，所有 $x_j$ 都满足 $x_j=a_j\cdot T-b_j\ge0$。

$$
\because a_j\cdot T-b_j\ge0
$$

$$
\therefore a_j\cdot T\ge b_j
$$

然后分类讨论：

1. $a_j>0$

   $$
   \therefore T\ge \frac{b_j}{a_j}
   $$

   因为 $T$ 必须是整数，所以 $T$ 必须 $\ge \frac{b_j}{a_j}$ 的上取整，即：

   $$
   T \ge \left\lceil \frac{b_j}{a_j} \right\rceil
   $$

   $\left\lceil \frac{b_j}{a_j} \right\rceil$ 就是一个下界。

3. $a_j<0$

   $$
   \therefore T\le \frac{b_j}{a_j}
   $$

   因为 $T$ 必须是整数，所以 $T$ 必须 $\le \frac{b_j}{a_j}$ 的下取整，即：

   $$T \le \left\lfloor \frac{b_j}{a_j} \right\rfloor$$

   $\left\lfloor \frac{b_j}{a_j} \right\rfloor$ 就是一个上界。

4. $a_j=0$

   不等式退化为 $-b_j \ge 0$，即 $b_j \le 0$。

   如果此时 $b_j > 0$，则没有任何 $T$ 能满足 $x_j \ge 0$，直接判定为无解。

故，我们取 $L=\max \limits_{a_j>0} \Set{\left\lceil \frac{b_j}{a_j} \right\rceil},R=\min \limits_{a_j<0} \Set{\left\lfloor \frac{b_j}{a_j} \right\rfloor}$，$L,R$ 分别就是 $T$ 的下界和上界。

由 $(1)$ 式有 $S_k = T - A_k$，又 $S_k=\sum \limits_{m=1}^{\lfloor \frac{N}{k} \rfloor} x_{mk}$。

我们令 $k=1$，故 $S_1=\sum \limits_{i=1}^N x_i=ans$。又 $S_1=T-A_1$，所以 $ans=T-A_1$。

如果 $L > R$，说明不存在同时满足所有下界和上界的整数 $T$，输出 $-1$。

否则，最小的合法 $T$ 就是 $L$（因为总操作数 $ans= T - A_1$，随 $T$ 增大而增大，取最小 $T$ 可使操作数最少）。

于是这道题做完了。

:::info[code]{open}
```cpp line-numbers
#include<iostream>
#include<cstdio>
#include<cmath>
using namespace std;
int n,A[200005];
long long l,r,a[200005],b[200005];
int main()
{
	scanf("%d",&n);
	for(int i=1;i<=n;i++)
	{
		scanf("%d",&A[i]);
		l=max(l,1LL*A[i]);
	}
	r=1e17;
	for(int i=n;i;i--)
	{
		a[i]=1;
		b[i]=A[i];
		for(int j=(i<<1);j<=n;j+=i)
		{
			a[i]-=a[j];
			b[i]-=b[j];
		}
		if(a[i]>0)
			l=max(l,(b[i]+a[i]-1)/a[i]);
		if(a[i]<0)
			r=min(r,b[i]/a[i]);
		if(a[i]==0&&b[i]>0)
		{
			printf("-1");
			return 0;
		}
	}
	if(l>r)
		printf("-1");
	else
		printf("%lld",l-A[1]);
	return 0;
}
```
:::

---

### 题解 7：题解：AT_abc474_f Increment All Divisors

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-09-07 17:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/mqkzskye

首先，设我们对 $i$ 操作了 $x_i$ 次。

既然要所有元素都想等，那就设所有元素都加成 $y$，然后有：

$$
a_i + \sum\limits_{1 \leq j \leq n,i|j} x_j = y
$$

然后高斯消元，复杂度 $\mathcal{O}(n^3)$，可以光荣 TLE。

但是这个东西很明显是可以莫比乌斯反演的，直接莫反就可以代替高斯消元，然后方程就变成了 $x_i+b=ky$ 的形式。

然后根据 $k$ 的正负分讨：

- $k \gt 0$：由于 $x_i \geq 0$，有 $b \leq ky$，$y \geq \frac{k}{b}$。
- $k=0$：与 $y$ 无关但是如果 $b \gt 0$ 意味着无解。
- $k \lt 0$：类似 $k \gt 0$，有 $y \geq \frac{k}{b}$。

由于我们希望 $y$ 在合法的前提下尽可能小，所以只取 $k \gt 0$，然后尝试把 $x$ 解出来，解不出来就是无解，否则答案是 $\sum x_i$，然后这道题就做完啦！

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;
using u64 = unsigned long long;
using u32 = unsigned;

using i128 = __int128;
using u128 = unsigned __int128;

mt19937_64 mrand((u64)random_device{}() << 32 ^ random_device{}() ^
	chrono::high_resolution_clock::now().time_since_epoch().count());
template<class T = i64,class T2>T rnd(T l,T2 r){
return uniform_int_distribution<T>(l,r)(mrand);}

int main (){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);

	int n;
	cin >> n;

	if (n == 1){
		cout << "0\n";
		return 0;
	}

	vector<int> mu(n + 1),prm(n + 1,1),prms;
	mu[1] = 1;
	vector<vector<int>> c(n + 1);

	for (int i = 2;i <= n;i++){
		if (prm[i]) mu[i] = -1,prms.push_back(i);
		for (auto j:prms){
			if (i * j > n) break;
			prm[i * j] = 0;
			if (!(i % j)){mu[i * j] = 0;break;}
			mu[i * j] = -mu[i];
		}
	}

	vector<int> a(n + 1);

	i64 ma = 0,ans = 0;

	for (int i = 1;i <= n;i++)
		cin >> a[i],ma = max<int>(ma,a[i]);

	//给方程组x_i+x_{2i}+x_{3i}+……+a_i=y解出最小的y
	//但是如何求解？
	//让所有x都消失
	//莫反，得到n个方程，第i个方程x_i+b=ky
	//肯定有k=0的项，可以解出这些x，碰上负的就倒闭
	//x非0的项有b<=ky，把约束条件加进去，然后找满足要求的y中最小的
	for (int i = 1;i <= n;i++){
		i64 cnt = 0,muc = 0;
		for (int j = i;j <= n;j += i) c[j].push_back(i),cnt += a[j] * mu[j / i],muc += mu[j / i];
		if (!muc){
			if (cnt > 0){
				cout << "-1\n";
				return 0;
			}
			continue;
		}
		i64 k = muc,b = cnt;

		if (k > 0){
			//b/k<=y
			ma = max(ma,(b + k - 1) / k);
		}else{
			//b/k>=y，不管
		}
	}

	for (int i = n;i;i--){
		if (a[i] > ma){
			cout << "-1\n";
			return 0;
		}
		ans += ma - a[i];
		for (auto j:c[i]) a[j] += ma - a[i];
	}

	cout << ans << '\n';
}
```

---

### 题解 8：题解：AT_abc474_f Increment All Divisors

- 作者：GYqun1（UID 1175606）
- 发布时间：2026-09-07 11:50
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/9dfijqdo

## 题意

给定一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\dots,A_N)$。

你可以执行以下操作无限多次：

- 选定一个下标 $i$，对于所有下标 $j$ 满足 $j \mid i$，将 $A_j$ 加上 $1$。

判断是否可能使 $A$ 中所有元素相等，如果可能，输出所需最小操作次数。

$N \le 2 \times 10^5$。

## 思路

设最终所有元素的值为 $k$，选择位置 $i$ 的操作次数为 $x_i$，则 $x_i$ 一定可以被表示为 $v1_i \cdot k + v2_i$ 的形式。

:::success[证明]
我们按照 $i=N,N-1,\dots,1$ 的顺序归纳证明。

首先对于位置 $i \in [\left \lfloor \frac{n}{2} \right \rfloor + 1,n]$，因为 $2i > N$，所以 $x_i = k - a_i = 1 \cdot k + (-a_i)$。

对于其他位置 $i$，因为其所有倍数 $j = 2i,3i,\dots$，$x_j$ 已经被表示成 $v1_j \cdot k + v2_j$ 的形式，所以

$\begin{aligned}
x_i
&= k-A_i-\sum_{j=2i,3i,\dots}x_j\\
&= k-A_i-\sum(v1_j \cdot k+v2_j)\\
&=\left(1-\sum{v1_j} \right)k
+\left(-A_i-\sum{v2_j}\right)
\end{aligned}$

所以 $v1_i=1-\sum{v1_j},v2_i=-A_i-\sum{v2_j}$，证毕。
:::

显然 $x_i \ge 0$，也就是 $v1_i \cdot k + v2_i \ge 0$，移项得到 $v1_i \cdot k \ge -v2_i$。

- 当 $v1_i>0$ 时 $k \ge \frac{-v2_i}{v1_i}$，即 $k \ge \left \lceil \frac{-v2_i}{v1_i} \right\rceil$。

- 当 $v1_i<0$ 时 $k \le \frac{-v2_i}{v1_i}$，即 $k \le \left \lfloor \frac{-v2_i}{v1_i} \right \rfloor$。

- 当 $v1_i=0$ 时只要判断 $v2_i$ 是否大于等于 $0$，若不是则直接无解。

我们可以维护对于 $k$ 的下界和上界 $l$ 和 $r$，倒序枚举下标 $i$，对于每个计算出的 $v1_i$ 与 $v2_i$，计算只关注下标 $i$ 时 $k$ 的上界或下界并对 $l$ 取 max 或对 $r$ 取 min，最后只要判断 $l$ 是否小于等于 $r$ 即可判断是否有解。

对于最小操作次数，因为 $1$ 是所有数的因数，所以位置 $1$ 的增加量就是所有位置的操作次数之和，取 $l-A_1$ 即为答案。

时间复杂度 $\sum_{i=1}^{N}\left\lfloor\frac{N}{i}\right\rfloor=O(N\log N)$

:::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define FAST_IO ios::sync_with_stdio(0),cin.tie(0),cout.tie(0)
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define req(i,a,b) for(int i=(a);i>=(b);i--)
#define int long long
#define pii pair<int,int>
#define fir first
#define sec second
#define MAXN 200005
const int INF=1e18;
int n;
int a[MAXN];
pii v[MAXN];
// x=k*v1+v2
signed main()
{
	FAST_IO;
	cin>>n;
	int mx=-1;
	rep(i,1,n) cin>>a[i],mx=max(mx,a[i]);
	int l=mx,r=INF;
	req(i,n,1)
	{
		v[i]={1,-a[i]};
		rep(j,2,n/i)
		{
			v[i].fir-=v[i*j].fir;
			v[i].sec-=v[i*j].sec;
		}
		if(!v[i].fir) {if(v[i].sec<0) {l=INF+1;break;}}
		else if(v[i].fir>0) l=max(l,(-v[i].sec+v[i].fir-1)/v[i].fir);
		else /*v[i].fir<0*/ r=min(r,-v[i].sec/v[i].fir);
		if(l>r) break;
	}
	if(l>r) cout<<"-1\n";
	else cout<<l-a[1]<<'\n';
	return 0;
}
```
:::

---

### 题解 9：题解：AT_abc474_f Increment All Divisors

- 作者：wuyuncheng（UID 1227964）
- 发布时间：2026-09-09 20:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jm3efvr2

[题目传送门](https://www.luogu.com.cn/problem/AT_abc474_f)

我们设 $A_i$ 被 $+1$ 的次数为 $t_i$，最终整个序列中的所有元素变为 $x$。依照题意可以得出，$t_i=x-A_i-\sum_{j=2}^{\lfloor N/i \rfloor}t_{ij}$。

容易发现，$t_i$ 可以表示为一个关于 $x$ 的一次式，且 $t_i \ge 0$。这样我们就可以得到一个关于 $x$ 的一元一次不等式组，直接模拟求解即可。具体请看代码。

最后如果可以解出满足要求的最小正整数 $x$，则答案为 $x-A_1$，否则为 $-1$。

```cpp line-numbers
#include <bits/stdc++.h>
#define ll long long
using namespace std;

const int N = 2e5 + 10;
ll a[N], k[N], b[N];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }
    for (int i = n; i >= 1; i--) {
        k[i] = 1;
        b[i] = -a[i];
        for (int j = 2 * i; j <= n; j += i) {
            k[i] -= k[j];
            b[i] -= b[j];
        }
    }
    ll l = 0, r = 4e18;
    for (int i = 1; i <= n; i++) {
        if (k[i] > 0) {
            ll x = (-b[i] + k[i] - 1) / k[i];
            l = max(l, x);
        } else if (k[i] < 0) {
            ll x = b[i] / -k[i] - (b[i] % -k[i] && b[i] < 0);
            r = min(r, x);
            if (r < 0) {
                cout << -1 << '\n';
                return 0;
            }
        } else if (b[i] < 0) {
            cout << -1 << '\n';
            return 0;
        }
    }
    if (l > r) {
        cout << -1 << '\n';
        return 0;
    }
    cout << l - a[1] << '\n';
    return 0;
}
```

---

### 题解 10：AT abc474 F - Increment All Divisors 题解

- 作者：Rosabel（UID 1367429）
- 发布时间：2026-09-06 21:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/i5suezxb

我怎么一道 AtCoder 蓝题都做了 3h 啊，我是不是要完蛋了。

令每个元素要到达的值为 $T$，在第 $i$ 个元素上操作的数量为 $f(i)$。则有：
$$
T=A_i+\sum_{1\le j\le \lfloor\frac{n}{i}\rfloor}f(ij)
$$
。令 $g(i)=\sum_{1\le j\le \lfloor\frac{n}{i}\rfloor}f(ij)$，则有：
$$
g(i)=T-A_i
$$
。由莫比乌斯反演可得：
$$
f(i)=\sum_{1\le j\le \lfloor\frac{n}{i}\rfloor}g(ij)\mu(j)
$$
。显然，我们得到的 $f(i)$ 是关于 $T$ 的一次函数形如 $f(i):y=k_iT+b_i$。注意到这里的 $f(i)$ 需要满足非负，所以即要求若干个不等式组 $k_iT+b_i\ge 0$。分讨一下 $k_i$ 的正负性可以得到 $T$ 的范围。

注意到每一次操作都会使 $A_1$ 变化 $1$，所以题目要我们求的实际上是 $g(1)=T-A_1$。当 $T$ 取最小值时可以得到最优解。

---

### 题解 11：题解：AT_abc474_f Increment All Divisors

- 作者：cmleric（UID 939211）
- 发布时间：2026-09-08 21:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lcuu8ulw

题目描述大意就是给定一个序列，每次可以选择一个下标 $ i $ 进行操作，每次操作可以将满足条件 $ d \mid n $ 的下标 $ d $ 的元素统一加上 $ 1 $，问是否可以让这个序列所有元素相等。  
首先我们反过来想，假设最后所有元素相等了，设最后相等的这个数为 $ D $，对于任意一个元素 $ a_i $，其差值 $ D - a_i $ 全部由 $ i $ 的倍数贡献，我们假设对第 $ i $ 个元素操作了 $ x_i $ 次，此时有 $ \sum\limits_{d \mid i}x_i = D - x_d $，这个时候有一个线代思路，即列出来所有的方程组，求矩阵的秩，查看是否存在唯一解。但是这个方法复杂度会炸，所以我们对于倍数关系考虑用莫比乌斯反演。  
首先我们宏定义一下
$$
1.f(i) = x_i\\
2.F(i) = D - a_i\\
3.g(i) = a_i
$$
定义关系有
$$
F(i) = \sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor}f(i \times k)
$$
根据莫比乌斯反演有
$$
f(i) = \sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor}\mu(k)F(i \times k)
$$
代入函数 $ F $ 的定义式可得
$$
f(i) = D\sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor}\mu(k) - \sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor}\mu(k)a_{ik}
$$
故我们求得左右两项即可。  
其次我们确定这个序列是否一定有解，我们可以来求 $ D $ 的范围。
对于每一项，我们有
$$
f(i) \ge 0
$$
故可以得到当 $ \sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor} \mu(k) > 0 $ 时
$$
D \ge \left\lceil \frac{\sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor}\mu(k)a_{ik}}{\sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor}\mu(k)} \right\rceil
$$
同理得当 $ \sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor} \mu(k) < 0 $ 时
$$
D \le \left\lfloor \frac{\sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor}\mu(k)a_{ik}}{\sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor}\mu(k)} \right\rfloor
$$
当 $ \sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor} \mu(k) = 0 $ 时
$$
\sum\limits_{k \le \left\lfloor \frac{n}{i} \right\rfloor}\mu(k)a_{ik} \le 0
$$
最后一个式子的 $ D $ 没有任何关系，所以是固定的值，一旦出现这种情况而不满足式子，就是无解。  
然而最后有
$$
D \ge \max \{ a_i \}
$$
千万不要漏掉最后一个条件，会吃罚时的。  
此时我们会得到 $ D $ 的一个满足所有条件的确切范围，由于要最小操作次数，所以我们取到 $ D $ 的最小值。  
那么答案到底是什么呢？其实我们发挥一下注意力就可以发现，无论什么元素操作，总会影响到序列的第一项，这是因为 $ 1 $ 是所有数的因数，于是答案就是 $ D - a_1 $。  
其实这道题目并不难，就是莫反那里的式子并不十分规整，样式也非常奇怪，所以很难注意到。我在做的时候也是恰巧注意到反过来的形式比较像莫反。最后求 $ D $ 的取值范围其实就很顺畅了。  
#### Code
```cpp
#include<bits/stdc++.h> 
#define MX 200000
#define inf 0x3f3f3f3f3f3f3f3f
#define int long long 
using namespace std; 
int n,a[MX + 10],mx = -inf,L,R = inf; 
int mu[MX + 10],sum[MX + 10],prime[MX + 10],k; 
int m[MX + 10],c[MX + 10]; 
bitset<MX + 10> vis; 
void Euler()
{
	mu[1] = 1;
	for (int i = 2;i <= MX;i++) 
	{ 
		if (!vis[i]) 
		{ 
			prime[++k] = i; 
			mu[i] = -1; 
		}
		for (int j = 1;j <= k && i * prime[j] <= MX;j++) 
		{ 
			vis[i * prime[j]] = true; 
			if (i % prime[j] == 0) 
			{ 
				mu[i * prime[j]] = 0; 
				break; 
			}
			mu[i * prime[j]] = -mu[i]; 
		} 
	}
}
int cv(int a,int b)//ceil
{
	if (a >= 0) return (a + b - 1) / b;
	return a / b;
}
int fv(int a,int b)//floor
{
	if (a >= 0) return a / b;
	return -((-a + b - 1) / b);
}
signed main() 
{ 
	Euler();
	cin >> n;
	for (int i = 1;i <= n;i++) 
	{ 
		cin >> a[i]; 
		mx = max(mx,a[i]); 
	}
	for (int i = 1;i <= n;i++)
	{ 
		sum[i] = sum[i - 1] + mu[i]; 
	}
	for (int i = 1;i <= n;i++)
	{ 
		m[i] = sum[n / i]; 
	}
	for (int i = 1;i <= n;i++)
	{ 
		for (int j = i;j <= n;j += i) 
		{ 
			c[i] += mu[j / i] * a[j]; 
		} 
	}
	L = mx;//注意
	for (int i = 1;i <= n;i++)
	{
		if (m[i] > 0)
		{
			L = max(L,cv(c[i],m[i]));
		}
		else if (m[i] < 0)
		{
			R = min(R,fv(-c[i],-m[i]));
		}
		else
		{
			if (c[i] > 0)
			{
				cout << -1 << '\n';
				return 0;
			}
		}
	}
	if (L > R)
	{
		cout << -1 << '\n';
		return 0;
	} 
	cout << L - a[1] << '\n';
	return 0;
}
```
有兴趣的可以看一下我对这场的复盘  
https://www.luogu.com.cn/article/15mrodn9

---

### 题解 12：题解：AT_abc474_f Increment All Divisors

- 作者：jianghz（UID 928326）
- 发布时间：2026-09-07 22:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/flj8o153

### Solution ABC474F

> 给定长度为 $n$ 的数组 $a$，你可以进行如下操作若干次：
选择整数 $1\le i \le n$，对 $\forall j > 0 \vee j | i$， $a_i\leftarrow a_i+1$。

设最终所有数都等于 $T$，第 $i$ 个数加 $x_i$ 次，显然有等式 $x_i+\sum_{i|j\vee j>i}x_j + a_i=T$，即 $x_i=T-\sum_{i|j\vee j>i}x_j - a_i$。

这启发我们从后向前解 $x$ 的值。

> 观察：发现 $x_i$ 是关于 $T$ 的一次函数。

设 $x_i=k_iT+b_i$，显然 $k_i=1-\sum_{i|j\vee j>i}k_j$，$b_i=-a_i-\sum_{i|j\vee j>i}b_j$。

然后我们来求 $T$ 的范围，保证 $x_i \ge 0$，可以根据 $k_i$ 的正负分类讨论。

设 $T$ 的取值范围为 $[\ell, r]$。
- 当 $k_i=0$ 时：考察 $b_i$ 的正负，负的话就无解。
- 当 $k_i>0$ 时：此时斜率为正，可以得到 $T\ge$ 某个数，更新 $\ell$。
- 当 $k_i<0$ 时：与 $k_i>0$ 类似，更新 $r$。

答案是 $\sum k_i \ell + \sum b_i$。之所以是 $\ell$，可以感性理解为让最终所有数小一定优于所有数都大。

时间复杂度是调和级数的，与 $\ln n$ 同阶，总时间复杂度 $\mathcal{O}(n\log n)$。

```cpp
#include <bits/stdc++.h>
using ll = long long;
constexpr int N = 2e5 + 5;
namespace JIANGHZ
{
    ll florr(ll a, ll b) {
        if (b == 0) return 114514;
        if (b < 0) a = -a, b = -b;
        if (a >= 0) return a / b;
        else return - ((-a + b - 1) / b);
    }
    ll ceil(ll a, ll b) {
        if (b == 0) return 114514;
        if (b < 0) a = -a, b = -b;
        if (a >= 0) return (a + b - 1) / b;
        else return - (-a / b);
    }
    ll k[N], b[N], a[N];
    void MAIN()
    {
        int n; std::cin >> n;
        ll mx = 0;
        for (int i = 1; i <= n; i++) {
            std::cin >> a[i];
            mx = std::max(mx, a[i]);
        }
        for (int i = n; i >= 1; i--) {
            ll sk = 0, sb = 0;
            for (int j = 2 * i; j <= n; j += i) {
                sk += k[j]; sb += b[j];
            }
            k[i] = 1 - sk;
            b[i] = -a[i] - sb;
        }
        ll l = mx, r = 9e18;
        for (int i = 1; i <= n; i++) {
            if (k[i] == 0) {
                if (b[i] < 0) {
                    std::cout << -1 << std::endl;
                    return;
                }
            } else if (k[i] > 0) {
                l = std::max(l, ceil(-b[i], k[i]));
            } else {
                r = std::min(r, florr(-b[i], k[i]));
            }
        }
        if (l > r) { 
            std::cout << -1 << std::endl; return;
        }
        ll sk = 0, sb = 0;
        for (int i = 1; i <= n; i++) {
            sk += k[i]; sb += b[i];
        }
        std::cout << l * sk + sb << std::endl;
    }
};
int main() { int t = 1; /*std::cin >> t;*/ while (t--) JIANGHZ::MAIN(); return 0; }
```

---

### 题解 13：题解：AT_abc474_f Increment All Divisors

- 作者：DF_G（UID 1369879）
- 发布时间：2026-09-08 16:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tbz6a2zb

注意到如果位置 $i$ 使用 $x_i$ 次操作，那么位置 $j$ 的增加量为
$$d_j=\sum_{k~\text{satisfy}~j|k}x_k①$$
设最后统一为 $a_i=T$，那么有
$$d_j=T-a_j②$$
联立易得
$$T-a_j=\sum_{k~\text{satisfy}~j|k}x_k$$
当 $j=n$ 时，能被影响的只有位置 $n$ 此时 $T-a_n=x_n$。对于每一个位置 $x_i$，都可以转化成
$$T-a_i=x_i+\sum_{k~\text{satisfy}~j|k 且 k≠j}x_k$$
进一步可以得到
$$x_i=T-a_i-\sum_{k~\text{satisfy}~j|k 且 k≠j}x_k$$
那这样只需要知道 $T$ 和 $\sum_{k~\text{satisfy}~j|k ,k≠j}x_k$ 就可以了啊。但是这样显然会超时，不妨令 
$$x_i=\alpha_i\times T-\beta_i$$
经过等量代换可以得到
$$x_i =  T - A_i - \sum_{k>i, i|k} (\alpha_k \times T - \beta_k)$$

那么带入可以得到
$$x_i = [1 - \sum_{k>i, i|k} \alpha_k] \times T + [ - A_i + \sum_{k>i, i|k} \beta_k ]$$
易得
$$\begin{cases}
\alpha_i = 1 - \sum_{k>i, i|k} \alpha_k\\
\beta_i = A_i - \sum_{k>i, i|k} \beta_k 
\end{cases}$$
```
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N = 200005;
const int INF = 1000000000000000000LL;
int n,a[N],x[N],y[N];

int fdiv(int p,int q) {
    if(p >= 0) return p / q;
    return -((-p + q - 1) / q);
}
int cdiv(int p,int q) {
    if(p >= 0) return (p + q - 1) / q;
    return -((-p) / q);
}

signed main() {
    scanf("%lld",&n);
    int mx = 0;
    for(int i = 1;i <= n;i ++) {
        scanf("%lld",&a[i]);
        mx = max(mx,a[i]);
    }

    for(int i = n;i >= 1;i --) {
        int v = 1;
        for(int k = 2 * i;k <= n;k += i) v -= x[k];
        x[i] = v;
    }
    for(int i = n;i >= 1;i --) {
        int v = a[i];
        for(int k = 2 * i;k <= n;k += i) v -= y[k];
        y[i] = v;
    }

    int L = mx,R = INF;
    bool ok = true;
    for(int i = 1;i <= n;i ++) {
        if(x[i] == 0) {
            if(y[i] > 0) { 
				ok = false; 
				break; 
			}
        } else if(x[i] > 0) {
            L = max(L,cdiv(y[i],x[i]));
        } else {
            int p = -x[i];
            R = min(R,fdiv(-y[i],p));
        }
    }
    if(!ok || L > R) { 
		puts("-1"); 
		return 0; 
	}

    int sx = 0,sy = 0;
    for(int i = 1;i <= n;i ++) { 
		sx += x[i];
		sy += y[i];
	}

    int T;
    if(sx > 0) T = L;
    else if(sx < 0) T = R;
    else T = L;

    __int128 ans = (__int128)T * sx - sy;
    printf("%lld\n",(long long)ans);
    return 0;
}
```

---

