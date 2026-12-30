# AT_arc178_b [ARC178B] 1 + 6 = 7

- 难度：提高+/省选−（difficulty=4）
- 标签：数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc178_b

## 题目描述

给定三个正整数 $A_{1}$、$A_{2}$、$A_{3}$。请你求满足以下所有条件的正整数三元组 $(X_{1}, X_{2}, X_{3})$ 的个数，并将答案对 $998244353$ 取模。

- $X_{1}$ 是一个十进制下有 $A_{1}$ 位的正整数。
- $X_{2}$ 是一个十进制下有 $A_{2}$ 位的正整数。
- $X_{3}$ 是一个十进制下有 $A_{3}$ 位的正整数。
- $X_{1} + X_{2} = X_{3}$。

每个输入文件包含 $T$ 组测试数据，请你分别求解每组数据。

## 输入格式

输入以以下格式从标准输入读入。

> $T$  
> $\text{case}_{1}$  
> $\text{case}_{2}$  
> $\vdots$  
> $\text{case}_{T}$

每组数据为一行，包含三个整数：

> $A_{1}$ $A_{2}$ $A_{3}$

## 输出格式

请输出 $T$ 行，第 $i$ 行输出第 $i$ 组数据的答案。

## 样例

### 样例输入 #1

```text
4
1 1 1
1 6 7
167 167 167
111 666 777
```

### 样例输出 #1

```text
36
45
731780675
0
```

## 提示

### 数据范围

- $1 \leq T \leq 10^{5}$
- $1 \leq A_{i} \leq 10^{9}$
- 输入均为整数。

### 样例解释 1

对于第 $1$ 组数据，例如 $(X_{1}, X_{2}, X_{3}) = (1, 6, 7), (2, 1, 3)$ 等都满足条件。而 $(X_{1}, X_{2}, X_{3}) = (6, 7, 13), (3, 4, 5)$ 等则不满足条件。满足条件的三元组共有 $36$ 种，因此输出 $36$。对于第 $3$ 组数据，注意要对 $998244353$ 取模。对于第 $4$ 组数据，也可能不存在满足条件的三元组。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：ARC178B

- 作者：imfbust（UID 549309）
- 发布时间：2024-11-11 19:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/dc2wt27i

假设 $a_1\le a_2$ 。可以肯定的是 $a_1$ 位数加 $a_2$ 位数不可能的到位数小于 $a_2$ 或位数大于 $a_2+1$ ，遇到时直接输出 $0$ 。

我们令 $tmp1$ 为 $a_1$ 位数的个数，$tmp2$ 同理。

$tmp1=10^{a_1}-10^{a_1-1},tmp2=10^{a_2}-10^{a_2-1}$ 。

分类讨论：

- 当 $a_1\ne a_2,a_3=a_2+1$ 时， $X$ 可以取该位数内任意的数，而 $Y$ 仅可取 $[10^{a_3}-X,10^{a_3}-1]$ 内的数。，$ans=\sum_{i=10^{a_1-1}}^{10^{a_1}-1}i=\frac{(10^{a_1-1}+10^{a_1}-1)\times tmp1}{2}$。
- 当 $a_1\ne a_2,a_3=a_2$ 时，可通过计算补集，$ans=tmp1\times tmp2-\sum_{i=10^{a1-1}}^{10^{a1}-1}i=tmp1\times tmp2-\frac{(10^{a_1-1}+10^{a_1}-1)\times tmp1}{2}$。
- 当 $a_1=a_2,a_3=a_2+1$ 时，当 $X\in[10^{a_1-1},9\times10^{a_1-1}-1]$ 时，$Y\in[10^{a_1}-X,10^{a_1}-1]$ ， $Y$ 共有 $X$ 种取法。当 $X\in[9\times10^{a_1-1},10^{a_1}-1]$ 时，由于 $Y$ 可取的最小值为 $10^{a_1-1}$ ， $X+Y\ge10^{a_3}$ ，所以 $Y$ 的取值有 $tmp2$ 种。所以 $ans=tmp2\times10^{a_1-1}+\sum_{i=10^{a_1-1}}^{9\times10^{a_1-1}-1}i=tmp2\times10^{a_1-1}+\frac{(10^{a_1}-1)\times(8\times10^{a_1-1})}{2}$ 。
- 当 $a_1=a_2,a_3=a_2$ 时，可通过计算补集， $ans=tmp1\times tmp2-tmp2\times10^{a_1-1}+\sum_{i=10^{a_1-1}}^{9\times10^{a_1-1}-1}i=tmp1\times tmp2-tmp2\times10^{a_1-1}+\frac{(10^{a_1}-1)\times(8\times10^{a_1-1})}{2}$ 。

**code:**

````cpp
#include<bits/stdc++.h>
#define niyuan 499122177
#define mod 998244353
using namespace std;
long long ksm(long long a,long long b){
    long long res=1;
    while(b){
        if(b&1) res=res*a%mod;
        b>>=1;
        a=a*a%mod;
    }
    return res;
}
int main(){
    int t;
    scanf("%d",&t);
    while(t--){
        long long a1,a2,a3,ans;
        scanf("%lld%lld%lld",&a1,&a2,&a3);
        if(a1>a2) swap(a1,a2);
        if(a3<a2||a3>a2+1){
            printf("0\n");
            continue;
        }
        long long tmp1=9*ksm(10,a1-1)%mod;
        long long tmp2=9*ksm(10,a2-1)%mod;
        if(a1!=a2&&a3==a2+1) ans=(ksm(10,a1-1)+ksm(10,a1)-1)%mod*tmp1%mod*niyuan%mod;
        else if(a1!=a2&&a3==a2) ans=(tmp1*tmp2%mod-(ksm(10,a1-1)+ksm(10,a1)-1)%mod*tmp1%mod*niyuan%mod+mod)%mod;
        else if(a1==a2&&a3==a2+1) ans=(tmp2*ksm(10,a1-1)%mod+(ksm(10,a1)-1)%mod*8%mod*ksm(10,a1-1)%mod*niyuan%mod)%mod;
        else ans=(tmp1*tmp2%mod-(tmp2*ksm(10,a1-1)%mod+(ksm(10,a1)-1)%mod*8%mod*ksm(10,a1-1)%mod*niyuan%mod)%mod+mod)%mod;
        printf("%lld\n",ans);
    }
    return 0;
}
````

---

### 题解 2：题解：AT_arc178_b [ARC178B] 1 + 6 = 7

- 作者：Cloote（UID 248359）
- 发布时间：2024-05-21 11:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4c6mjyi2

## 题目大意

统计满足 $X+Y=Z$ 且 $X,Y,Z$ 在十进制下分别是 $a_1,a_2,a_3$ 位数的三元组个数，方案数对 $998244353$ 取模。

数据范围：$a_i\le 10^9$

## 分析

看到有关数位的方案数统计，或许会想到数位 dp。但是本题最大可能有 $10^9$ 位，这显然是无法用数位 dp 解决的。因此考虑推式子。

首先有个直觉是若 $X,Y$ 中有一个固定，那么另一个的取值范围会是一个区间。为了方便统计方案数，我们先令 $X\le Y$。

接下来还是一个直觉或是经验（？），假设两数相加中位数最多的那一个数有 $k$ 位，那么最后的和要么是 $k$ 位，要么是 $k+1$ 位。比较好理解，因为最高位上进的值不会超过 $1$。通过这个结论进行分类讨论。

### 1. $a_3=a_2$

此时 $X,Y$ 的取值范围分别是 $10^{a_1-1}\le X \le 10^{a_1}-1$,$10^{a_2-1}\le Y \le 10^{a_2}-1-X$。此时的方案数就是 $\sum\limits_{X=10^{a_1-1}}^{10^{a_1}-1} \max(0,10^{a_2}-1-X-10^{a_2-1}+1)=\sum\limits_{X=10^{a_1-1}}^{10^{a_1}-1} \max(0,9^{a_2-1}-X)$。把取 $0$ 的那一段去掉然后用一下等差数列求和时间复杂度就会降到 $O(\log a_2)$。

取 $0$ 的那一段也很好处理，取不到 $0$ 的 $X$ 的范围显然是 $[10^{a_1-1},\min(10^{a_1}-1,9^{a_2-1}-1)]$。分类讨论一下 $\min$ 中的取值，容易发现后者只有在 $a_1=a_2$ 的时候能取到。按照这两个式子分别化简即可。

### 2. $a_3=a_2+1$

呆呆地再推一遍式子显然很呆，由于 $X+Y$ 的和的位数不是 $a_2$ 就是 $a_2+1$，因此直接容斥一下，用总方案数 - $a_3=a_2$ 的方案数即可。

## 总结

建议评级：绿

个人感觉难点在于脑筋急转弯一下发现要么 $a_3=a_2$ 要么 $a_3=a_2+1$。只要思路清晰，推式子什么的都不算难。关键在于不能一上来就直接考虑怎么就 $X$ 或者 $Y$ 的取值范围，而是要先让一个数的范围与另一个数有关，再化简。

---

### 题解 3：题解：AT_arc178_b [ARC178B] 1 + 6 = 7

- 作者：ilibilib（UID 1039659）
- 发布时间：2024-05-28 12:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wj3q3eq6

## 分析：

这是一个很简单的数学题。

这里假设 $A_1$ 为 $x$ 位数，$A_2$ 为 $y$ 位数，$A_3$ 为 $z$ 位数，求有多少 $A_1+A_2=A_3$。

##### 什么时候答案为 $0$？

显然 $2$ 个 $x$ 位数加起来不会得到一个 $x+2$ 位数，也不会得到 $x-1$ 位数。

所以有：

```cpp
if(z>max(x,y)+1||z<max(x,y)) {cout<<0<<'\n';continue;}
```

所以 $z$ 只可能等于 $\max(x,y)$ 或 $\max(x,y)+1$。

为了方便，这里假设 $x\geq y$，即 $z$ 等于 $x$ 或 $x+1$。

##### 我们来考虑 $x\neq y$ 时，如何得到一个 $x+1$ 位数？

因为不可能得到一个 $x+2$ 位数，所以我们只用 $A_1+A_2$ 大于等于 $x+1$ 位数最小值即可，设其为 $mn$。

$$A_1\geq mn -A_2$$

$x$ 位的最大值应该位 $mn-1$，所以 $mn-A_2$ 到 $mn-1$ 这 $A_2$ 个数都是合法的。

所以方案数为 $\sum A_2$，这就是一个等差数列求和问题了。

##### 如果 $x=y$ 呢？

$mn-A_2$ 到 $mn-1$ 这 $A_2$ 个数不一定都可取，$mn-A_2$ 可能小于 $x$ 位数的最小值。$x$ 位的最小值应该为 $\frac{mn}{10}$。

$$A_2>\frac{9mn}{10}$$

这一部分可取的 $A_1$ 不再是 $mn-A_2$ 到 $mn-1$ 了，而是 $\frac{mn}{10}$ 到 $mn-1$ 了，这一部分就是常数列。

而前面一部分我们依旧用等差数列求和解决。

##### 那么要得到 $x$ 位数呢？

取补集即可。

## code：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353;
int ksm(int a,int b)
{
    int c=1;
    while(b)
    {
        if(b&1) c=(c*a)%mod;
        a=(a*a)%mod;
        b>>=1;
    }
    return c;
}
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    int T;
    cin>>T;
    while(T--)
    {
        int x,y,z,ans=0,a,b,mn1,mx1,mn2,mx2;
        cin>>x>>y>>z;
        if(z>max(x,y)+1||z<max(x,y)) {cout<<0<<'\n';continue;}
        if(y>x) swap(x,y);

        mn1=ksm(10,x-1);mx1=ksm(10,x)-1;
        a=(mx1-mn1+1)%mod;

        mn2=ksm(10,y-1);mx2=ksm(10,y)-1;
        b=(mx2-mn2+1)%mod;

        if(x!=y) ans=((((mn2+mx2)*b)%mod)*ksm(2,mod-2))%mod;
        else ans=(((mn1+b)*(b-mn1+1)%mod)*ksm(2,mod-2)+(((mn1-1)*a)%mod))%mod;
        if(x==z) ans=((a*b%mod)-ans)%mod;
        ans=((ans%mod)+mod)%mod;
        cout<<ans<<'\n';
    }
    return 0;
}
```

---

### 题解 4：题解：AT_arc178_b [ARC178B] 1 + 6 = 7

- 作者：maxiaomeng（UID 588753）
- 发布时间：2025-12-12 21:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6dmvcbrc

下文令 $x$、$y$ 表示两个加数的位数，$z$ 表示和的位数，且钦定 $x>y$。

首先要知道，**两个数字相加，进位最多只会进 $1$**，因此若 $z\ne x+1$ 且 $z\ne x$ 则无解。

否则由于 $z=x+1$ 的情况是 $z=x$ 的情况的反面，只考虑 $z=x$（即最高位不进位） 的情况就行。

考虑对于一个已经确定的 $y$ 位数 $u$，有多少个 $x$ 位数 $v$ 满足要求。

举例子辅助思考：若 $x=3,y=2$，则当 $u=1$ 时 $v$ 可取 $[100,998]$，$u=2$ 时 $v$ 可取 $[100,997]$，……，$u=100$ 时 $v$ 可取 $[100,899]$。

发现：$v$ 能取的个数等于所有 $x$ 位数个数减去 $u$，这是个等差数列，使用等差数列求和公式就行。

你以为这就完了吗？其实还有一种非常刁钻的情况：$x=y$。此时等差数列首项可能是负的。

这种情况令等差数列首项为 $0$ 即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int mod=998244353,inv2=499122177;
int t,x,y,z;
inline int fp(int x,int y){ // 快速幂
	x%=mod;
	int r=1;
	while(y){
		if(y&1)r=r*x%mod;
		x=x*x%mod;
		y>>=1;
	}
	return r;
}
inline int sum(int l,int r){ // 公差为 1 的等差数列求和
	return (r+l)%mod*(r+mod-l+1)%mod*inv2%mod;
}
inline void solve(){
	cin>>x>>y>>z;
	if(x<y)swap(x,y);
	if(z!=x&&z!=x+1){
		cout<<"0\n";
		return;
	}
	int lx=fp(10,x-1),ly=fp(10,y-1),rx=(fp(10,x)+mod-1)%mod,ry=(fp(10,y)+mod-1)%mod,w=0; // x 位数和 y 位数取值范围
	int tx=(rx+mod-lx+1)%mod,ty=(ry+mod-ly+1)%mod;
	if(x!=y)w=sum((tx+mod-ry)%mod,(tx+mod-ly)%mod);
	else w=sum(0,(tx+mod-ly)%mod); // 两种情况
	if(z==x+1)cout<<(tx*ty%mod+mod-w)%mod<<'\n';
	else cout<<w<<'\n';
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>t;
	while(t--)solve();
	return 0;
}
```
:::

---

### 题解 5：题解：AT_arc178_b [ARC178B] 1 + 6 = 7

- 作者：DanielDingDang（UID 479448）
- 发布时间：2024-05-23 20:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/45uull2a

提供一个官方题解没有讲到的做法。（是全网第一份吗？）

我们可以先把 $A_1,A_2,A_3$ 排序，保证 $A_1\le A_2\le A_3$。

显然，有两种情况可能满足条件：
- $A_2=A_3$
- $A_2+1=A_3$

接下来，我们分情况讨论。

首先是 $A_2=A_3$ 的情况。经过打表找规律可以发现，对于 $X=10^{A_1-1}\sim 10^{A_1}$，方案数是 $d=-1$ 的等差数列。

对于另一种情况，方案数则是一个 $d=1$ 的等差数列。

这两个等差数列的值是有上界的，到了这个上界就不再会增加了。我们很容易计算出这个 bound 的值。

于是，我们便能很快通过这道题目。

```
#include <bits/stdc++.h>
#define int long long

using namespace std;

const int mod = 998244353;

int qmi(int a, int b)
{
	int res = 1;
	while (b)
	{
		if (b & 1) res = res * a % mod;
		a = a * a % mod, b >>= 1;
	}
	return res;
}

void get(int& x)
{
	x = (x % mod + mod) % mod;
}

signed main()
{
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	int T, a, b, c;
	cin >> T;
	while (T -- )
	{
		cin >> a >> b >> c;
		if (a > b) swap(a, b);
		if (b == c)
		{
			int ex = qmi(10, b) - qmi(10, b - 1) - qmi(10, a - 1); get(ex);
			int len = qmi(10, a) - qmi(10, a - 1); get(len);
			if (a == b) len = ex;
			int sx = ex - len + 1; get(sx);
			int res = (sx + ex) % mod * len % mod * qmi(2, mod - 2); get(res);
			cout << res << endl;
		} 
		else if (b + 1 == c)
		{
			int sx = qmi(10, a - 1), ex = qmi(10, a) - 1;
			int len = ex - sx + 1; get(len);
			int res = (sx + ex) % mod * len % mod * qmi(2, mod - 2); get(res);
			if (a == b)
			{
				int tp = qmi(10, c - 1) - qmi(10, a - 1);
				int tsx = 1, tsy = ex - tp, len = tsy - tsx + 1; get(tsy);
				int res2 = (tsx + tsy) % mod * len % mod * qmi(2, mod - 2); get(res2);
				get(res2);
				res -= res2;
				get(res);
			}
			cout << res << endl;
		}
		else cout << 0 << endl;
	}
	return 0;
}
```

---

