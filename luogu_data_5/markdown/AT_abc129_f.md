# AT_abc129_f [ABC129F] Takahashi's Basics in Education and Learning

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc129_f

## 题目描述

给定一个长度为 $L$ 的等差数列 $s_0, s_1, s_2, \ldots, s_{L-1}$。

这个等差数列的首项为 $A$，公差为 $B$。也就是说，$s_i = A + B \times i$。

请将这个数列的每一项转化为没有前导零的十进制表示，然后依次连接起来，得到一个新的整数。例如，数列 $3, 7, 11, 15, 19$ 连接后得到的整数是 $37111519$。请计算这个整数除以 $M$ 的余数。

## 输入格式

输入从标准输入中给出，格式如下：

> $L$ $A$ $B$ $M$

## 输出格式

输出将数列各项连接后得到的整数除以 $M$ 的余数。

## 样例

### 样例输入 #1

```text
5 3 4 10007
```

### 样例输出 #1

```text
5563
```

### 样例输入 #2

```text
4 8 1 1000000
```

### 样例输出 #2

```text
891011
```

### 样例输入 #3

```text
107 10000000000007 1000000000000007 998244353
```

### 样例输出 #3

```text
39122908
```

## 提示

### 限制条件

- 输入均为整数。
- $1 \leq L, A, B < 10^{18}$
- $2 \leq M \leq 10^9$
- 等差数列的所有元素均小于 $10^{18}$。

### 样例解释 1

考虑的等差数列为 $3, 7, 11, 15, 19$，连接后得到 $37111519$，用 $10007$ 取余得到 $5563$，所以答案为 $5563$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：AT4781 [ABC129F] Takahashi's Basics in Education and Learning

- 作者：Rushroom（UID 407564）
- 发布时间：2022-04-11 22:35
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/jlrscttd

~~题目名字好长~~

### 前置芝士

> [矩阵快速幂](https://oi-wiki.org/math/matrix/#_9)

### 弱化

容易发现，如果要在 $a$ 的后面接上 $b$，则获得的数为 $a\cdot 10^{len_b}+b$（$len_b$ 表示 $b$ 的位数）。

如果 $len_b$ 固定，则问题就很简单了，所以我们考虑一个弱化版：

> 给定一个有 $n$ 项的等差数列 $s$，求 $\sum\limits_{i=1}^n s_i\cdot 10^k$

即：$len_b$ 固定的原问题。

考虑用 **矩阵** 求解。

我们令状态矩阵为：

$$\begin{bmatrix}sum\\s_i\\1\end{bmatrix}$$

其中 $sum$ 表示到目前为止的答案（不包括 $s_i$）。

那么初始矩阵就是：

$$\begin{bmatrix}0\\A\\1\end{bmatrix}$$

再考虑转移：

设转移后的矩阵为：

$$\begin{bmatrix}sum'\\s_{i+1}\\1\end{bmatrix}$$

显然，这三项可以这么表示：

$$\begin{cases}sum'=10^{k}\cdot sum+s_i\\s_{i+1}=s_i+B\\1=1\end{cases}$$

（因为每次转移都要把 $sum$ 加上 $s_i$）

写成矩阵形式就是这样：

$$\begin{bmatrix}10^k&1&0\\0&1&B\\0&0&1\end{bmatrix} \times \begin{bmatrix}sum\\s_i\\1\end{bmatrix}=\begin{bmatrix}sum'\\s_{i+1}\\1\end{bmatrix}$$

那么，计算答案就是这样：

$$\begin{bmatrix}10^k&1&0\\0&1&B\\0&0&1\end{bmatrix}^n  \times \begin{bmatrix}0\\A\\1\end{bmatrix}=\begin{bmatrix}ans\\s_{n}\\1\end{bmatrix}$$

直接输出最后矩阵第一行第一列即可。

### 原问题

回到原问题：如果 $len_b$ 不固定怎么办？

我们发现了这样一个条件：数列中的所有数均小于 $10^{18}$，也就是说，$len_b$ 最多只有 $18$ 种情况。

我们可以 **枚举 $len_b$**，算出在 $len_b=i$ 的情况下需要迭代多少次就行了。

容易发现，迭代的次数 $=\left\lceil\dfrac{10^i-a}{b}\right\rceil$。

用 **矩阵快速幂** 加速迭代，时间复杂度 $O(\log L)$。

记得每次更新 $a$ 的值。还有，开 long long。

[**Code**](https://atcoder.jp/contests/abc129/submissions/30916080)

---

### 题解 2：[ABC129F] Takahashi's Basics in Education and Learning

- 作者：_lyx111（UID 355970）
- 发布时间：2023-01-10 14:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/woylbe6l

# [ABC129F] Takahashi's Basics in Education and Learning

[link](https://atcoder.jp/contests/abc129/tasks/abc129_f)

## 分析

先考虑当等差数列中的所有项在十进制表示下长度都相同的情况，设每一项的长度都为 $len$，那么答案就是：

$$\sum_{i=1}^{L} (A+(i-1)\times B)\times 10^{(L-i)\times len}$$

考虑用矩阵快速幂来加速计算这个值。

维护这样一个矩阵：

$$\begin{bmatrix}sum\\s\\1\end{bmatrix}$$

其中，$sum$ 表示当前已经计算完的和，$s$ 表示当前正在计算的等差数列中的项的值。

那么我们要从当前矩阵计算出下一个矩阵

$$\begin{bmatrix}sum'\\s'\\1\end{bmatrix}$$

有 $sum'=sum+10^{len}\times s,s'=s+B$，也就是：

$$\begin{bmatrix}10^{len}&1&0\\0&1&B \\0&0&1\end{bmatrix}\times\begin{bmatrix}sum\\s\\1\end{bmatrix}=\begin{bmatrix}sum'\\s'\\1\end{bmatrix}$$

初始矩阵是：

$$\begin{bmatrix}0\\A\\1\end{bmatrix}$$

那么最终的结果就可以表示为：

$$\begin{bmatrix}10^{len} & 1&0 \\0&1&B \\0&0&1\end{bmatrix}^L\times\begin{bmatrix}0 \\A\\1\end{bmatrix}$$

这个矩阵的最上面的元素就是我们要的答案了。

那么现在弱化版解决了，我们来考虑原题。题中有约束说：“等差数列中的任意一项 $\le  10^{18}$”，那么只要把位数相同的数分开处理即可（只要分成 $18$ 类）。

## 代码

~~~cpp
#include <bits/stdc++.h>
using namespace std;
long long L,A,B,M;
struct mat
{
    int n,m;
	long long x[4][4];
} ans;
mat operator * (const mat &u,const mat &v)
{
	mat res;
	res.n=u.n; res.m=v.m;
	memset(res.x,0,sizeof(res.x));
	for(int i=0;i<res.n;i++)
		for(int j=0;j<res.m;j++)
       		for(int k=0;k<u.m;k++)
				res.x[i][j]=(res.x[i][j]+u.x[i][k]*v.x[k][j]%M)%M;
    return res;
}
mat ksm(mat u,long long v)
{
	mat res=u; v--;
	while(v)
	{
		if(v&1) res=res*u;
		u=u*u; v>>=1;
	}
	return res;
}
int main()
{
	scanf("%lld%lld%lld%lld",&L,&A,&B,&M);
	ans.n=3; ans.m=1;
    ans.x[0][0]=0; ans.x[1][0]=A%M; ans.x[2][0]=1;
	long long mx=1;
    for(int i=1;i<=18;i++)
	{
        mx*=10;
        if(A<mx)
		{
			long long tot=(mx-A-1)/B+1;
	        if(tot>L) tot=L;
	        L-=tot;
	        if(tot)
	        {
		        A+=tot*B;
				mat trans;
		        trans.n=trans.m=3;
		        trans.x[0][0]=mx%M; trans.x[0][1]=1; trans.x[0][2]=0;
		        trans.x[1][0]=0; trans.x[1][1]=1; trans.x[1][2]=B%M;
		        trans.x[2][0]=0; trans.x[2][1]=0; trans.x[2][2]=1;
				ans=ksm(trans,tot)*ans;
			}
		}
    }
    printf("%lld\n",ans.x[0][0]);
    return 0;
}
~~~

[AC记录](https://atcoder.jp/contests/abc129/submissions/37921686)

## 写在最后

蒟蒻很菜，如果写的有不清楚或不对的地方望读者私信我指出，我会及时修正。

---

### 题解 3：题解：AT_abc129_f [ABC129F] Takahashi's Basics in Education and Learning

- 作者：Charged_Charge（UID 1497480）
- 发布时间：2026-10-23 20:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dx6xr7gn

## 思路：
不难想到分段做矩阵乘法。对于每一个段，二分在这一个段内原序列元素的个数。假定当前段的范围是 $10^x$ 到 $10^{x+1}-1$，那么有 $f_i=10^{x+1}f_{i-1}+A+B\times i$。我们记 $g_i=g_{i-1}+1$，转移式变为 $f_i=10^{x+1}f_{i-1}+A+B\times g_{i-1}$ 那么我们可以构造出矩阵。

$$\begin{bmatrix}10^{x+1}&B&1&0\\0&1&0&1\\0&0&1&0\\0&0&0&1\end{bmatrix}$$

用这个矩阵与

$$\begin{bmatrix}f_{i-1}\\g_{i-1}\\A\\1\end{bmatrix}$$

相乘即可得到当前位置的答案矩阵

$$\begin{bmatrix}f_i\\g_i\\A\\1\end{bmatrix}$$
对其进行矩阵加速即可立刻算出到这一段末尾时的答案。
## AC 代码：
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
ll l, a, b, nl = 1, nr = 1, nw;
int m, ls;
vector<ll> f(4);
struct node {
	ll p[4][4];
} d;
ll qm(ll a, int b) {
	ll ans = 1;
	while(b) {
		if(b & 1)  ans = ans * a;
		b >>= 1, a = a * a;
	}
	return ans;
}
bool check(ll md, int x, int op) {
	if(op == 0) if(a + b * md <= qm(10ll, x) - 1) return true;
	if(op == 1) if(a + b * md >= qm(10ll, x)) return true;
	return false;
}
node pw(node a, node b) {
	node c;
	for(int i = 0; i < 4; i++) {
		for(int j = 0; j < 4; j++) {
			c.p[i][j] = 0;
			for(int k = 0; k < 4; k++) {
				c.p[i][j] = (c.p[i][j] + (ll)(a.p[i][k] % m * (b.p[k][j] % m)) % m) % m;
			}
		}
	}
	return c;
}
vector<ll> mul(node a, vector<ll> b) {
	vector<ll> c(4);
	for(int i = 0; i < 4; i++) {
		for(int j = 0; j < 4; j++) {
			c[i] = (ll)(c[i] + (ll)(a.p[i][j] % m * (b[j] % m)) % m) % m;
		}
	}
	return c;
}
int main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> l >> a >> b >> m;
	for(int i = 0; i < 18; i++) {
		if(qm(10ll, i) > a + b * (l - 1)) break;
		ll ql = 0, qr = l - 1, nl = 0, nr = 0;
		while(ql <= qr) {
			ll mid = ql + qr >> 1ll;
			if(check(mid, i + 1, 0)) ql = mid + 1, nr = mid;
			else qr = mid - 1;
		}
		if(a + b * nr > qm(10ll, i + 1) - 1) continue;
		ql = 0, qr = l - 1;
		while(ql <= qr) {
			ll mid = ql + qr >> 1ll;
			if(check(mid, i, 1)) qr = mid - 1, nl = mid;
			else ql = mid + 1;
		}
		if(nl > nr) continue;
		d.p[0][0] = qm(10ll, i + 1), d.p[0][1] = b, d.p[0][2] = 1, d.p[0][3] = 0;
		d.p[1][0] = 0, d.p[1][1] = 1, d.p[1][2] = 0, d.p[1][3] = 1;
		d.p[2][0] = 0, d.p[2][1] = 0, d.p[2][2] = 1, d.p[2][3] = 0;
		d.p[3][0] = 0, d.p[3][1] = 0, d.p[3][2] = 0, d.p[3][3] = 1;
		f[0] = ls, f[1] = nl, f[2] = a, f[3] = 1;
		for(ll i = nr - nl + 1; i >= 1; i >>= 1) {
			if(i & 1) f = mul(d, f);
			d = pw(d, d);
		}
		ls = f[0];
	}
	cout << ls;
	return 0;
}
```

---

### 题解 4：题解：AT_abc129_f [ABC129F] Takahashi's Basics in Education and Learning

- 作者：listgv（UID 506858）
- 发布时间：2026-10-05 15:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8savespz

什么矩阵，我只看到了绝望的等差等比数列点积和。

# 初步

首先考虑数列里所有数的位数都相同的情况，不妨设有 $k$ 位，则要求的就是这么一个东西：

$$ans=\sum_{i=0}^{L-1}10^{ik}(A+B(L-1-i))$$

记 $C=A+(L-1)B,x=10^k$，则变为

$$\sum_{i=0}^{L-1}x^i(C-iB)$$

暴拆

$$
\begin{aligned}
&=\sum_{i=0}^{L-1}x^iC-\sum_{i=0}^{L-1}ix^iB
\\
&=C\sum_{i=0}^{L-1}x^i-B\sum_{i=0}^{L-1}ix^i
\end{aligned}
$$

记

$$
f(n,x)=\sum_{i=0}^{n-1}x^i
\\
g(n,x)=\sum_{i=0}^{n-1}ix^i
$$

则

$$ans=f(L,10^k)C-g(L,10^k)B$$

下面重点讲解如何求解 $f$ 和 $g$。

---

# 倍增

由于模数不一定是质数，只能老老实实用倍增法做了（实际上大部分等比数列都尽量用倍增做，公式法容易被卡，反正也没有更快）。

先考虑 $f$，假设 $2\mid n$。

$$
\begin{aligned}
f(n,x)&=\sum_{i=0}^{n-1}x^i
\\
&=\sum_{i=0}^{n/2-1}x^i+\sum_{i=n/2}^{n-1}x^i
\\
&=(1+x^{n/2})\sum_{i=0}^{n/2-1}x^i
\end{aligned}
$$

所以

$$
f(n,x)=\begin{cases}
(1+x^{n/2})f(n/2,x)&2\mid n\\
f(n-1,x)x+1&2\nmid n
\end{cases}
$$

对于 $g$，$2\mid n$ 时

$$
\begin{aligned}
g(n,x)&=\sum_{i=0}^{n-1}ix^i
\\
&=\sum_{i=0}^{n/2-1}ix^i+\sum_{i=n/2}^{n-1}ix^i
\\
&=\sum_{i=0}^{n/2-1}ix^i+x^{n/2}\sum_{i=0}^{n/2-1}(i+n/2)x^i
\\
&=(1+x^{n/2})\sum_{i=0}^{n/2-1}ix^i+(n/2)x^{n/2}\sum_{i=0}^{n/2-1}x^i
\end{aligned}
$$

所以

$$
g(n,x)=\begin{cases}
(1+x^{n/2})g(n/2,x)+(n/2)x^{n/2}f(n/2,x)&2\mid n
\\
g(n-1,x)x+f(n-1,x)x&2\nmid n
\end{cases}
$$

# 加速

朴素实现是 $O(\log^3V)$ 的，拉完了~~虽然也能过题~~。我们发现 $f,g$ 共用一个 $n$，可以一起求，在求的时候一并计算 $x^n$，轻松做到 $O(\log V)$。

具体而言我们从 $n$ 的二进制高位往低位扫，每移动一格就做一次 $\times2$（即上面公式中的 $2\mid n$ 部分），如果该位为 $1$ 就做一次 $+1$（$2\nmid n$ 部分）。可以看下面代码的 `solve` 函数。

如果你懒的话，上面讲到的这堆优化完全不用管，拿 `unordered_map` 记忆化一下用到的所有东西，也是 $O(\log V)$ 的，虽然常数大了点~~而且其实代码更长~~。

# 正解

不同的位数只有 $18$ 种，每一个都拉出来算就行了。$O(\log^2V)$。常数显著小于矩阵（矩阵常数简直要多一个 $\log$，你谷测评机看不出来，原题能快三倍，如果没有显示精度限制还能拉的更开）。

对于题解区的矩阵题解，那些说复杂度 $O(\log V)$ 的都是算错了，经过我观察题解代码都是 $O(\log^2V)$（从运行时间来看也可以发现）。可能有后人（不一定是人）能搞出来 $O(\log V)$ 做法。

# Code

:::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int L,A,B,C,mod;
int qp(int x,int y){
	int z=1;
	while(y){
		if(y&1)z=z*x%mod;
		y>>=1;
		x=x*x%mod;
	}
	return z;
}
void solve(int n,int x,int &f,int &g){//真的很短，照着式子抄就行了
	f=0,g=0;
	int xx=1,i;
	for(i=60;i>=0;--i)if(n>>i&1)break;
	for(;i>=0;--i){
		if(n>>i&1){
			g=(g+f)*x%mod;
			f=(f*x+1)%mod;
			xx=xx*x%mod;
		}
		if(i){
			g=((1+xx)*g+((__int128)(n>>i))*xx*f)%mod;
			f=(1+xx)*f%mod;
			xx=xx*xx%mod;
		}
	}
}
signed main(){
	cin>>L>>A>>B>>mod;
	C=A+(L-1)*B;
	int ans=0;
	for(int i=1;i<=C;i*=10){
		int x=i*10;
		if(A>=x)continue;
		int st=(max(0ll,i-A)+B-1)/B*B+A,ed=(min(x,C+1)-A-1)/B*B+A;
		int num=(ed-st)/B+1,f,g;
		if(st<=ed){
			ans=ans*qp(x%mod,num)%mod;
			solve(num,x%mod,f,g);
			ans=(ans+(__int128)ed*f+(mod-(__int128)B)*g)%mod;
		}
	}
	cout<<(ans%mod+mod)%mod<<"\n";
	return 0;
}
```
:::


[双倍经验](https://www.luogu.com.cn/problem/P3216)注意特判 $n=10^{18}$。

---

### 题解 5：题解：AT_abc129_f [ABC129F] Takahashi&#39;s Basics in Education and Learning

- 作者：Imerance1018（UID 1016560）
- 发布时间：2025-11-13 23:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g5un7x1e

默认数列下标从 $1$ 开始。

用 int128 AC 后才发现保证等差数列中的数小于 $10^{18}$。

## Description
给定一个长度为 $L$，首项为 $A$，公差为 $B$ 的等差数列 $\{s_L\}$，将数列中的所有数从左到右依次拼接得到一个新数，求该新数对给定 $M$ 的余数。$1 \le L,A,B < 10^{18}$。

## Solution

考虑矩阵快速幂，由于转移矩阵由当前项的位数决定，需要进行分段。

将十进制下位数相同的数字放在一起考虑，易得位数为 $x$ 的项在数列中的下标为 $[\lceil \frac{10^{x-1}-A}{B}\rceil+1,\lfloor \frac{10^{x}-1-A}{B} \rfloor+1]$。

将数列分成 $\log V$ 段后矩阵快速幂即可。由于 $L$ 和 $V$ 同阶，复杂度 $O(\log^2 V)$。

## Code
```cpp
#include<bits/stdc++.h>
#define int long long
#define ll __int128
using namespace std;
int l;
ll a,b;
int mod;
struct matrix
{
    int val[4][4];
    matrix(){memset(val,0,sizeof(val));}
    matrix operator *(const matrix &x)const
    {
        matrix res;
        for(int i=1;i<=3;i++)
            for(int k=1;k<=3;k++)
                for(int j=1;j<=3;j++)
                    res.val[i][j]=(res.val[i][j]+val[i][k]*x.val[k][j]%mod)%mod;
        return res;
    }
}G,base;

int getlen(ll x)
{
    int tot=0;
    while(x!=0)
    {
        tot++;
        x/=10;
    }
    return tot;
}
ll read()
{
    char ch=getchar();
    while(ch<'0'||ch>'9')ch=getchar();
    ll x=0;
    while(ch>='0'&&ch<='9')
    {
        x=x*10+ch-'0';
        ch=getchar();
    }
    return x;
}
void print(ll x)
{
   if(x>9)print(x/10);
    cout<<(int)(x%10);
}
signed main()
{
    cin>>l;
    a=read();
    b=read();
    cin>>mod;
    ll tmp=1;
    for(int i=1;i<getlen(a);i++)tmp*=10;
    base.val[1][1]=base.val[1][2]=a%mod,base.val[1][3]=b%mod;
    for(int i=getlen(a);i<=getlen(a+(l-1)*b);i++)
    {
        int L=(max(tmp,a+b)-a+b-1)/b+1,R=(min(tmp*10-1,a+(l-1)*b)-a)/b+1;
        G.val[1][1]=tmp*10%mod,G.val[2][1]=G.val[2][2]=G.val[3][1]=G.val[3][2]=G.val[3][3]=1;
        int x=R-L+1;
        while(x)
        {
            if(x&1)base=base*G;
            G=G*G;
            x>>=1;
        }
        tmp*=10;
    }
    cout<<base.val[1][1]<<"\n";
    return 0;
}
``````

---

### 题解 6：题解：AT_abc129_f [ABC129F] Takahashi's Basics in Education and Learning

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-02-25 11:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fuji8gd6

从 P3216 来的，不知道为啥我卡了好久。。
## 思路
考虑 DP。设 $dp_i$ 为到了等差数列的第 $i$ 个数对 $m$ 取余的结果。稍微推一下可得：
$$dp_i=(dp_{i-1}\times 10^{1+\log_{10}s_i}\bmod m+s_i)\bmod m$$
考虑用矩阵优化。设当前矩阵为：
$$\begin{bmatrix}dp_{i-1}&s_i&1\end{bmatrix}$$
则有转移矩阵：
$$\begin{bmatrix}k&0&0 \\ 1&1&0 \\ 0&b&1\end{bmatrix}$$
其中 $k=1+\log_{{10}} s_i$。

发现 $k$ 会随着 $i$ 的变化而变化，考虑枚举 $k$，对每一种 $k$ 来矩阵快速幂即可。

时间复杂度 $O(\log n)$，有个 $27$ 的常数，完全可以通过。

## 代码
```cpp
int n,a,b,p;
struct Matrix
{
	int n,m;
	int a[4][4];
	Matrix() { memset(a,0,sizeof(a)); }
	Matrix operator *(const Matrix qwq) const
	{
		Matrix res;
		res.n=n;res.m=qwq.m;
		for(int i=1;i<=res.n;i++)
			for(int j=1;j<=res.m;j++)
				for(int k=1;k<=qwq.n;k++)
					res.a[i][j]=(res.a[i][j]+a[i][k]*qwq.a[k][j]%p)%p;
		return res;
	}
}ans,base;
Matrix qpow(Matrix x,int y)
{
	Matrix res;
	res.n=res.m=x.n;
	for(int i=1;i<=res.n;i++)
		res.a[i][i]=1;
	while(y)
	{
		if(y&1) res=res*x;
		x=x*x;
		y>>=1;
	}
	return res;
}
signed main()
{
	n=read(),a=read(),b=read(),p=read();
	ans.n=1;ans.m=3;
	ans.a[1][1]=0;ans.a[1][2]=a%p;ans.a[1][3]=1;
	for(int pw=10;pw<=1e18;pw*=10)
	{
		base.n=base.m=3;
		base.a[1][1]=pw%p;base.a[3][2]=b%p;
		base.a[2][1]=base.a[2][2]=base.a[3][3]=1;
		
		if(pw>a)
		{
			int tmp=(pw-a-1)/b+1;
			if(tmp>n) tmp=n;
			n-=tmp;
			if(tmp)
			{
				a+=tmp*b;
				ans=ans*qpow(base,tmp);
			}
		}
	} 
	cout<<ans.a[1][1];
	return 0;
}
```

---

### 题解 7：AT_abc129_f [ABC129F] Takahashi&#39;s Basics in Education and Learning 题解

- 作者：hzoi_Shadow（UID 848964）
- 发布时间：2024-12-18 15:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z9tcv2uy

[题目传送门](https://www.luogu.com.cn/problem/CF633H)

# 前置知识

[矩阵加速递推](https://oi-wiki.org//math/linear-algebra/matrix/#%E7%9F%A9%E9%98%B5%E5%8A%A0%E9%80%9F%E9%80%92%E6%8E%A8)

# 解法

设 $f_{i}$ 表示将 $s_{1} \sim s_{i}$ 拼起来后的值，状态转移方程形如 $f_{i}=10^{k}f_{i-1}+s_{i}$ ，其中 $k=\left\lfloor \log_{10}s_{i} \right\rfloor+1$ 。

又因为保证等差数列中的元素 $\le 10^{18}$ ，对于每个 $k \in [1,19]$ 分别进行矩阵加速递推即可。

# 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define sort stable_sort 
#define endl '\n'
ll p;
struct Matrix
{
	ll ma[4][4];
	Matrix()
	{
		memset(ma,0,sizeof(ma));
	}
	Matrix operator * (const Matrix another)
	{
		Matrix ans;
		for(ll i=1;i<=3;i++)
		{
			for(ll j=1;j<=3;j++)
			{
				for(ll h=1;h<=3;h++)
				{
					ans.ma[i][j]=(ans.ma[i][j]+(ma[i][h]%p)*(another.ma[h][j]%p)%p)%p;
				}
			}
		}
		return ans;
	}
}f,Base;
Matrix qpow(Matrix a,ll b)
{
	Matrix ans;
	for(ll i=1;i<=3;i++)
	{
		ans.ma[i][i]=1;
	}
	while(b)
	{
		if(b&1)
		{
			ans=ans*a;
		}
		b>>=1;
		a=a*a;
	}
	return ans;
}
int main()
{
// #define Isaac
#ifdef Isaac
	freopen("in.in","r",stdin);
	freopen("out.out","w",stdout);
#endif
	ll a,b,n,cnt;
	cin>>n>>a>>b>>p;
	f.ma[1][1]=0;
	f.ma[1][2]=a;
	f.ma[1][3]=1;
	for(ull i=10;i<=1000000000000000000;i*=10)
	{
		if(a<=i)
		{
			cnt=min(n,(ll)ceil(1.0*(i-a)/b));//计算迭代次数
			n-=cnt;
			a+=cnt*b;
			if(cnt>=1)
			{
				Base.ma[1][1]=i%p;
				Base.ma[1][2]=0;
				Base.ma[1][3]=0;
				Base.ma[2][1]=1;
				Base.ma[2][2]=1;
				Base.ma[2][3]=0;
				Base.ma[3][1]=0;
				Base.ma[3][2]=b%p;
				Base.ma[3][3]=1;
				f=f*qpow(Base,cnt);
			}
		}
	}
	printf("%lld\n",f.ma[1][1]);
	return 0;
}
```

---

### 题解 8：题解：AT_abc129_f [ABC129F] Takahashi&#39;s Basics in Education and Learning

- 作者：DegChuZm（UID 652972）
- 发布时间：2024-03-26 20:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4htzfxuw

### 鲜花
纪念一下第一次自己推出矩阵。

~~而且这道题为啥把我 ```long long``` 爆了啊~~

### sol
设当前这个数的长度为 $k$，$a_i$ 为第 $i$ 个数，$s_i$ 为现在组合出来的数。

然后不难整出以下的等式：

$
\begin{cases}
   s_i = a_i \times 10^k \ +\ s_{i-1}\\
   a_i= a_{i-1}\ +\ B\\
\end{cases}
$

这一坨肯定要超时，于是考虑用矩阵优化。

$
\begin{bmatrix} \ a_i，s_i，1\ \end{bmatrix}=\begin{bmatrix} \ a_{i-1}，s_{i-1}，1\ \end{bmatrix}\times\begin{bmatrix} \ 1\ ,1\ ,\ 0\ \\\ 0,10^k,0\ \\ B\ ,0\ ,1\ \end{bmatrix}
$

但是这个 $k$ 是不固定的，所以我们考虑分段处理 $k=1,k=2...$ 的情况。

PS： 注意矩乘的时候小心你的 ```long long```，别算爆了。

### code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int mod;
int t,x,y,m,edd,k;
int n,maxx;
struct dcz{
	int mt[4][4];
};
dcz muilt(dcz xx,dcz y){
	dcz z;
	memset(z.mt,0,sizeof z.mt);
	for(int i=1;i<=3;i++){
		for(int k=1;k<=3;k++){
			for(int j=1;j<=3;j++){
				z.mt[i][j]=(z.mt[i][j]+(xx.mt[i][k]%mod*y.mt[k][j]%mod)%mod)%mod;
			}
		}
	}
	return z;
}
dcz ksm(dcz &a,int b){
	dcz ans;
	memset(ans.mt,0,sizeof ans.mt);
	for(int i=1;i<=3;i++) ans.mt[i][i]=1;
	while(b){
		if(b&1) ans=muilt(ans,a);
		b>>=1;
		a=muilt(a,a);
	}
	a = ans;
	return ans;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>k>>mod;
	dcz sb,ans;
	memset(ans.mt,0,sizeof(ans.mt));
	ans.mt[1][1]=m,ans.mt[1][3]=1;
	int x=1;
	for(int i=1;i<=18;i++){
		x*=10;
		if(x>m){
			int cnt=(x-m-1)/k+1;
			if(cnt>n) cnt=n;
			n-=cnt;
			if(cnt){
				m+=cnt*k;
				sb.mt[1][1]=1,sb.mt[1][2]=1,sb.mt[1][3]=0;
				sb.mt[2][1]=0,sb.mt[2][2]=x%mod,sb.mt[2][3]=0;
				sb.mt[3][1]=k%mod,sb.mt[3][2]=0,sb.mt[3][3]=1;
				ksm(sb,cnt);
				ans=muilt(ans,sb);
			}
		}
	}
	cout<<ans.mt[1][2];
	return 0;
}
```

---

