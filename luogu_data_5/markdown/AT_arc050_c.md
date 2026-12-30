# AT_arc050_c [ARC050C] LCM 111

- 难度：提高+/省选−（difficulty=5）
- 标签：倍增, 数论, 矩阵加速, 最大公约数 gcd
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc050_c

## 题目描述

[problemUrl]: https://atcoder.jp/contests/arc050/tasks/arc050_c

由 $A$ 个数字 $1$ 排成的整数称为 $x$。另外，由 $B$ 个数字 $1$ 排成的整数称为 $y$。求 $x$ 和 $y$ 的最小公倍数除以 $M$ 的余数。

## 输入格式

输入以以下格式从标准输入给出。

```
A  B  M
```

## 输出格式

输出 $x$ 和 $y$ 的最小公倍数除以 $M$ 的余数。

## 样例

### 样例输入 #1

```text
2 3 100
```

### 样例输出 #1

```text
21
```

### 样例输入 #2

```text
2 2 121
```

### 样例输出 #2

```text
11
```

### 样例输入 #3

```text
10000000000 1 10007
```

### 样例输出 #3

```text
825
```

## 提示

**【数据范围】**

- $1 \leqq A,\ B \leqq 10^{18}$
- $2 \leqq M \leqq 10^9$

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：AT_arc050_c [ARC050C] LCM 111 题解

- 作者：jianhe（UID 613794）
- 发布时间：2024-10-16 20:45
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/8wl4w1qe

### 前言：
9.15 校内限时训练 T1。是为数不多没有垫底的场（

这篇题解是数论做法，@[wanggk](https://www.luogu.com.cn/user/252664) 巨佬想到了与官方题解一样的矩阵做法，快来膜拜她~

### 题意：
给定三个整数 $A,B,M$。

令 $x=\overbrace{111\ldots 1}^{A\text{\tt个}},y=\overbrace{111\ldots 1}^{B\text{\tt个}}$。

求 $x,y$ 的最小公倍数对 $M$ 取模后的结果。

（题面里打成了“求 $A,B$ 的最小公倍数对 $M$ 取模后的结果”。）

### 思路：
我们知道 $[x,y]=\frac{xy}{(x,y)}$。

但数据范围很大，考虑如何缩小。

注意到对于 $x=\overbrace{111\ldots 1}^{n\text{\tt个}},y=\overbrace{111\ldots 1}^{2n\text{\tt个}}$，有 $\frac{y}{x}=1\overbrace{000\ldots 0}^{n-1\text{\tt个}}1$（是个整数）。

举个例子，$111111 \div 111 = 1001$。

那么类似于递归版快速幂的想法，把 $2n$ 大小的问题化为 $n$ 大小的问题，可以快速求出 $x$ 在模意义下的值。

于是你飞快地写出了以下代码，然后 WA $\times 2$：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll __int128
long long a,b,m;
ll x,y,ans;
ll ksm(ll a,ll b){
	ll ct=1;
	while(b){
		if(b&1) ct=(ct*a)%m;
		a=(a*a)%m;b>>=1;
	}
	return ct;
}
ll calc(ll x){//计算x个1模m的值
	if(x==1) return 1;
	ll ct=calc(x/2),res=0;
	if(x&1) res=(ksm(10,x-1)+m)%m;
	return ((((res+ct*ksm(10,x/2)%m)%m+m)%m+ct)%m+m)%m;
}
void exgcd(ll a,ll b){
	if(b==0){x=1,y=0;return;}
	exgcd(b,a%b);
	ll t=x;x=y,y=t-y*(a/b);
}
void print(ll a){
	if(a>9) print(a/10);
	cout<<(int)(a%10);
}
int main(){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	cin>>a>>b>>m;
	if(a==b) print(calc(a));
	else exgcd(calc(__gcd(a,b)),m),print((((calc(b)*((x%m+m)%m))%m+m)%m*calc(a))%m+m)%m;
	return 0;
}
```

为什么不能过呢？因为它不一定存在逆元。

那么计算的时候我们换一个做法。

举个例子，$111111111111 \div 111 = 1001001001$。

可以注意到除完后的数字非常有特点。

因此我们可以把除以公因数的步骤一起做，即求 $\frac{b}{(a,b)}$ 在模 $10^{(a,b)}$ 下的值，最后再乘上 $x$ 在模 $m$ 下的值。

### 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
ll a,b,m,x,y,ans;
ll ksm(ll a,ll b){
	ll ct=1;
	while(b){
		if(b&1) ct=(ct*a)%m;
		a=(a*a)%m;b>>=1;
	}
	return ct;
}
ll calc(ll x,ll p){//当p=10时：计算x个1对m取模的值
	if(x==1) return 1;//当p=__gcd(a,b)时：计算除掉gcd后对m取模的值
	ll ct=calc(x/2,p),res=0;//类似于递归版快速幂
	if(x&1) res=ksm(p,x-1);
	return ((res+ct*ksm(p,x/2)%m)%m+ct)%m;//拼起来
}
int main(){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	cin>>a>>b>>m;
	if(a==b) cout<<calc(a,10);
	else cout<<(calc(a,10)*calc(b/__gcd(a,b),ksm(10,__gcd(a,b))))%m;
	return 0;
}
```

---

### 题解 2：题解：AT_arc050_c [ARC050C] LCM 111

- 作者：Risen_Wind（UID 427045）
- 发布时间：2025-01-20 20:47
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/72onbne5

一道比较简单的题。~~（我绝对不会告诉你这题我改了很久）~~

题目意思很简单，我就不过多解释了，我们直接进入正题。

题目要我们求 $a$ 个 $1$ 组成的数与 $b$ 个 $1$ 组成的数的最小公倍数除以 $m$ 后的余数。先不考虑多的，我们先设定一个函数 $\operatorname{change}(x)$ 表示由 $x$ 个 $1$ 组成的数，也就是这个：

$$\operatorname{change}(x)=\underbrace{111111...11}_{x\text{个}1}$$

写的更加数学化一点就是：

$$\operatorname{change}(x)=\frac{10^x-1}{9}$$

那么我们要求的答案就是：

$$\operatorname{lcm}(\operatorname{change}(a),\operatorname{change}(b))\bmod m$$

同时又有 $\operatorname{lcm}(x,y)=x\times y\div\operatorname{gcd}(x,y)$。

所以说：

$$ans=\operatorname{change}(a)\times\operatorname{change}(b)\div\operatorname{gcd}(\operatorname{change(a)},\operatorname{change(b)})\bmod m$$

但我们仔细发现：$\operatorname{gcd}(\operatorname{change}(a),\operatorname{change}(b))$ 这东西也不好求啊，如果我们能把它转化成 $a$ 和 $b$ 之间的关系就好了。

那么接下来，让我们用感性的思维去看一看这个式子，直觉告诉我们：$\operatorname{gcd}(\operatorname{change}(a),\operatorname{change}(b))=\operatorname{change}(\operatorname{gcd}(a,b))$。以下是证明过程。

**证明：** 假设 $\underbrace{1111...11}_{t\text{个}1}$ 同时是 $\underbrace{11111...11}_{a\text{个}1}$ 与 $\underbrace{111111...11}_{b\text{个}1}$ 的公因数，则：

$$\underbrace{111111...11}_{b\text{个}1}=\underbrace{1111...11}_{t\text{个}1}\times1\underbrace{000...00}_{t-1\text{个}0}1\underbrace{000...00}_{t-1\text{个}0}1...1\underbrace{000...00}_{t-1\text{个}0}1\\\underbrace{11111...11}_{a\text{个}1}=\underbrace{1111...11}_{t\text{个}1}\times1\underbrace{000...00}_{t-1\text{个}0}1\underbrace{000...00}_{t-1\text{个}0}1...1\underbrace{000...00}_{t-1\text{个}0}1$$

第一个式子中 $\underbrace{000...00}_{t-1\text{个}0}1$ 这样的循环一共有 $\frac{b}{t}$ 个，第二个式子中这样的循环则有 $\frac{a}{t}$ 个，因为要有整数个循环，所以 $\frac{b}{t}$ 和 $\frac{a}{t}$ 都是整数，所以 $t$ 是 $a,b$ 的公因数。而我们要 $\underbrace{1111...11}_{t\text{个}1}$ 最大，所以 $t$ 就要是 $a,b$ 的最大公因数，即 $t=\operatorname{gcd}(a,b)$。

由上，我们可以得到：

$$\operatorname{gcd}(\underbrace{11111...11}_{a\text{个}1},\underbrace{111111...11}_{b\text{个}1})=\underbrace{111111...11}_{t\text{个}1}=\underbrace{111111...11}_{\operatorname{gcd}(a,b)\text{个}1}$$

转化一下就成了：

$$\operatorname{gcd}(\operatorname{change}(a),\operatorname{change}(b))=\operatorname{change}(\operatorname{gcd}(a,b))$$

所以，我们得到了这样一个等式：

$$ans=\operatorname{change}(a)\times\operatorname{change}(b)\div\operatorname{change}(\operatorname{gcd}(a,b))$$

但这样我们又要算三遍 $\operatorname{change}(x)$，有没有什么办法可以优化？

这里呢我是采用了**倍分**的思想。

在上面的证明过程中，我们将 $\underbrace{111111...11}_{b\text{个}1}$ 拆成了 $\underbrace{1111...11}_{t\text{个}1}\times1\underbrace{000...00}_{t-1\text{个}0}1\underbrace{000...00}_{t-1\text{个}0}1...1\underbrace{000...00}_{t-1\text{个}0}1$，我们沿用这个思路，如果我们把 $\operatorname{change}(a)$ 归为一类，$\operatorname{change}(b)\div\operatorname{change}(\operatorname{gcd}(a,b))$ 归为一类，那我们就只需要解决后半部分值的问题就行了，后半部分又该怎么做呢？

我们将这个式子转化一下，就成了:

$$
\begin{equation}\begin{split}&\operatorname{change}(b)\div\operatorname{change}(t)\\&=\underbrace{111111...11}_{b\text{个}1}\div\underbrace{1111...11}_{t\text{个}1}\\&=1\underbrace{000...00}_{t-1\text{个}0}1\underbrace{000...00}_{t-1\text{个}0}1...1\underbrace{000...00}_{t-1\text{个}0}1\end{split}\end{equation}$$

而这又有 $\frac{b}{t}$ 个循环，因为 $t=\operatorname{gcd}(a,b)$，所以就有 $b\div\operatorname{gcd}(a,b)$ 个循环。到这，整个思路就彻底结束了。

**代码实现：**

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int a,b,m;
int gcd(int x,int y) {
	if(y==0) {
		return x;
	}
	return gcd(y,x%y);
}
int qpow(int x,int y) {//快速幂
	int z=1;
	while(y) {
		if(y&1) {
			z=z*x%m;
		}
		y>>=1;
		x=x*x%m;
	}
	return z;
}
int answer(int x,int y) {
	int now=1,po=qpow(10,y),ans=0;
	while(x) {
		if(x&1) {
			ans=(ans*po%m+now)%m;
		}
		x>>=1;
		now=(now*po%m+now)%m;
		po=po*po%m;
	}
	return ans;
}
signed main() {
	cin>>a>>b>>m;
	int g=gcd(a,b);
	cout<<answer(a,1)*answer(b/g,g)%m;//一共有b/g个循环，每次要乘10^g
	return 0;
}
```

---

### 题解 3：题解：AT_arc050_c [ARC050C] LCM 111

- 作者：wangyizhi（UID 571247）
- 发布时间：2025-01-08 23:25
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/gu466hph

**题目传送门：**
[**洛谷**](https://www.luogu.com.cn/problem/AT_arc050_c) || 
[**AtCoder**](https://atcoder.jp/contests/arc050/tasks/arc050_c)

### 前言

简单数学题。

### ~~题意：略~~

### 题目分析

题目要我们求这两个数的 $\operatorname{lcm}$，那我们可以考虑最基本的求法：$\operatorname{lcm}(x,y)=\frac{x}{\gcd(x,y)}\cdot y$。

考虑如何求 $\gcd(x,y)$。考虑最朴素的辗转相除法，令$A>B$，有：

$$$(1+10+...+10^{A-1})-10^{A-B}(1+10+...+10^{B-1})=1+10+...+10^{A-B-1}$$$

于是我们就会发现，在我们求 $\gcd(x,y)$ 的时候，就是类似于 $A$ 和 $B$ 求 $\gcd$。

于是就可以得到：$\gcd(x,y)=1+10+...+10^{\gcd(A,B)-1}$。

接下来求 $\frac{x}{\gcd(x,y)}$。发现就是把其中的每一段 $1+10+...+10^{\gcd(A,B)-1}$ 替换成相同位上的 $1$。于是这一块就可以化成：$1+10^{\gcd(A,B)}+...+10^{\gcd(A,B)\cdot (\frac{A}{\gcd(A,B)}-1)}$。最后再把它和 $y$ 乘起来就可以了。

考虑如何计算这两个式子。发现这两的式子都可以归成 $1+B+B^2+...+B^{n-1}$ 的形式。可以倍增处理，这里就不细讲的，可以看代码。

于是这题就做完了。

## code

```cpp
#include<iostream>
#include<algorithm>
using namespace std;
using ll=long long;
using ld=long double;
ll qpow(ll a,ll b,ll m)
{
	if(!b) return 1;
	if(b==1) return a%m;
	ll res=qpow(a,b>>1,m);
	if(b&1) return res*res%m*a%m;
	return res*res%m;
}
ll calc(ll n,ll b,ll m)
{
	ll res=0,pw=1;
	for(ll i=0,k=0;(1ll<<i)<=n;pw=(pw+pw*qpow(b,1ll<<i,m)%m)%m,i++) if(n&(1ll<<i))
		res=(res+pw*qpow(b,k,m)%m)%m,k|=(1ll<<i);
	return res;
}
int main()
{
	ll a,b,m;
	cin>>a>>b>>m;
	ll d=__gcd(a,b);
	cout<<calc(a/d,qpow(10,d,m),m)*calc(b,10,m)%m<<"\n";
	return 0;
}
```

---

### 题解 4：[ARC050C] LCM 111 题解

- 作者：ToBeDetermined（UID 725640）
- 发布时间：2024-11-15 19:56
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/3w8259my

## 一句话题解

转化两个大数的 $\gcd$，再用倍增求答案。

## 题意

[题目](https://www.luogu.com.cn/problem/AT_arc050_c)  

给你 $a, b, m$，其中 $1 \leq a, b \leq 10^{18}, 2 \leq m \leq 10^9$，让你求 $a$ 个 $1$ 拼接起来的数和 $b$ 个 $1$ 拼接起来的数的最小公倍数。

## 思路

我们构造一个函数 $\mathrm{one}(x)$ 表示 $x$ 个 $1$ 拼接起来，用数学语言表述就是：  

$$
\mathrm{one}(x) = \frac{10^x - 1}{9}
$$  

同时又有 $\mathrm{lcm}(a, b) = a \cdot b \div \gcd(a, b)$，那么我们要求的就转化成了：  

$$
\mathrm{one}(a) \cdot \mathrm{one}(b) \div \gcd(\mathrm{one}(a), \mathrm{one}(b))
$$  

因为 $\mathrm{one}(a)$ 与 $\mathrm{one}(b)$ 都比较好求，所以此时的问题就转移到了怎么求 $\gcd(\mathrm{one}(a), \mathrm{one}(b))$ 上来。

我们尝试感性理解一下。可以发现：  

$$
\gcd(\mathrm{one}(a), \mathrm{one}(b)) = \mathrm{one}(\gcd(a, b))
$$  

此时答案就变成了：  

$$
\mathrm{one}(a) \cdot \mathrm{one}(b) \div \mathrm{one}(\gcd(a, b))
$$  

我们把这个式子分成两组：  

$$
\mathrm{one}(a)
\\
\mathrm{one}(b) \div \mathrm{one}(\gcd(a, b))
$$  

对于每一组单独用倍增计算即可。详见代码。  

[提交记录 | 快得飞起](https://atcoder.jp/contests/arc050/submissions/57132805)  

## AC Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int a, b, p, d;

int gcd(int a, int b) {
    if (b == 0) return a;
    return gcd(b, a % b);
}

int qpow(int x, int y) { // 快速幂
    int ans = 1;
    while (y) {
        if (y & 1) ans = (ans * x) % p;
        y >>= 1;
        x = (x * x) % p;
    }
    return ans;
}

int cal(int x, int y) { // 倍增计算答案
    int now = 1, npow = qpow(10, y), ans = 0;
    while (x) {
        if (x & 1) ans = ((ans * npow) % p + now) % p;
        x >>= 1;
        now = ((now * npow) % p + now) % p;
        npow = (npow * npow) % p;
    }
    return ans;
}

void solve() {
    cin >> a >> b >> p;
    d = gcd(a, b);
    cout << cal(a, 1) * cal(b / d, d) % p << endl; // 对于第二组，gcd(a, b) 是一个循环节，一共有 b / gcd(a, b) 个循环。
    return;
}

signed main() {
    cin.tie(0);
    cout.tie(0);
    int T = 1;
    while (T--) solve();
    return 0;
}
```

## 最后

问我为什么不推式子？如果你直接开始推式子，你会推出一个带分母的式子。有分母就要求逆元，但是本题中并未保证模数的性质，所以不能直接求逆元。

---

### 题解 5：题解：AT_arc050_c [ARC050C] LCM 111

- 作者：_Kenma_（UID 750163）
- 发布时间：2024-10-23 22:24
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/0i1dxwys

# arc050c 解题报告

## 前言

这里提供一种矩阵乘法做法。

问就是因为根本看不懂现有的一篇题解。

## 思路分析

首先因为 lcm 没什么好的性质，考虑转化为 gcd 求解。

设 $f_i$ 表示 $i$ 个 $1$ 拼接形成的数。

所以我们实际上要求 $\frac{f_a\cdot f_b}{\gcd(f_a,f_b)}$。

开始发掘性质了。

### 性质 1

$$\gcd(f_a,f_b)=f_{\gcd(a,b)}$$

考虑证明。

钦定 $a\ge b$，根据更相减损术，有：

$$\gcd(f_a,f_b)=\gcd(f_a-f_b,f_b)=\gcd(10^bf_{a-b},f_b)$$

因为 $f_b$ 不是 $2$ 或 $5$ 的因数，所以：

$$\gcd(f_a,f_b)=\gcd(f_{a-b},f_b)$$

同理可以将减法推广：

$$\gcd(f_a,f_b)=\gcd(f_{a\bmod b},f_b)$$

利用辗转相除法求到边界情况：

$$\gcd(f_a,f_b)=\gcd(f_{\gcd(a,b)},f_0)=f_{\gcd(a,b)}$$

证毕。

### 性质2

当 $b\mid a$ 时，$\frac{f_a}{f_b}$ 形如：$100\cdots0100\cdots0100\cdots01$，其中 $00\cdots01$ 周期长度为 $b$，周期个数为 $\frac{a}{b}$。

证明显然，不再赘述。

~~其实打个表也能看出来。~~

有了这两个性质，这个题就好做了。

设 $g_{i,j}$ 表示 $00\cdots01$ 的周期长度为 $i$，周期个数为 $j$，那么 $\frac{f_a\cdot f_b}{\gcd(f_a,f_b)}=g_{\gcd(a,b),\frac{a}{\gcd(a,b)}}\cdot g_{1,b}$。

然后考虑 $g$ 的递推。不难发现：

$$g_{i,j}=10^jg_{i,j-1}+1$$

这肯定可以矩阵加速。

设初始矩阵为：

$$\begin{bmatrix}
  g_{i,j}& g_{i,j-1} & 1
\end{bmatrix}$$

转移矩阵为：

$$\begin{bmatrix}
  10^i& 1& 0\\
  0& 0& 0&\\
  1& 0& 1
\end{bmatrix}$$

做完了。

总体复杂度为 $O(\log v)$。有些常数。

## 代码实现

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std; 
int x,y,mod;
struct node{
	long long h[4][4];
	node(){
		memset(h,0,sizeof(h));
	}
	node operator *(const node &a)const{
		node ans;
		for(int i=1;i<=3;i++){
			for(int j=1;j<=3;j++){
				for(int k=1;k<=3;k++){
					ans.h[i][j]=(ans.h[i][j]+h[i][k]*a.h[k][j]%mod)%mod;
				}
			}
		}
		return ans;
	}
}a,b,c;
node binpow(node a,int b){
	if(b==0) return c;
	node res=binpow(a,b/2);
	if(b&1) return (res*res)*a;
	else return res*res;
}
int qpow(int a,int b){
	if(b==0) return 1;
	int res=qpow(a,b/2);
	if(b&1) return res*res%mod*a%mod;
	else return res*res%mod;
}
int f(int x,int len,int tim){
	if(tim==1) return 1;
	if(tim==2) return qpow(10,len)+1;
	a.h[1][1]=qpow(10,len)+1;
	a.h[1][2]=1;
	a.h[1][3]=1;
	b.h[1][1]=qpow(10,len);
	b.h[1][2]=1;
	b.h[3][1]=1;
	b.h[3][3]=1;
	c.h[1][1]=1;
	c.h[2][2]=1;
	c.h[3][3]=1;
	a=a*binpow(b,tim-2);
	return a.h[1][1];
}
signed main(){
	cin>>x>>y>>mod;
	cout<<f(x,__gcd(x,y),x/__gcd(x,y))*f(y,1,y)%mod<<'\n';
	return 0;
}
```

## 后记

祝 CSP2024 rp++

---

### 题解 6：题解：AT_arc050_c [ARC050C] LCM 111

- 作者：STL_Yu（UID 1408198）
- 发布时间：2026-10-05 16:20
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/w9bdmy48

# [题解：AT_arc050_c [ARC050C] LCM 111](https://atcoder.jp/contests/arc050/tasks/arc050_c)
## 思路
超级厉害的题目。校内一场模拟赛的 T5。  
首先我们发现其实 $x=\frac{10^A-1}{9}$，$y=\frac{10^B-1}{9}$。先考虑计算 $\operatorname{gcd}(x,y)$，因为 $\operatorname{lcm}(x,y)=x \cdot y/\operatorname{gcd}(x,y)$。~~不~~难发现，$\operatorname{gcd}(x^n-1,x^m-1)=x^{\operatorname{gcd}(n,m)}-1$。
::::info[引理 1]
引理：$\operatorname{gcd}(a+b,b)=\operatorname{gcd}(a,b)$。  
证明：我们设 $\operatorname{gcd}(a+b,b)=d$，则 $d\mid a+b$，$d\mid b$，$d\mid a+b-b$，$d\mid a$。所以 $d$ 定是 $a$ 的因数，我们只需要对 $a$ 和 $b$ 求 $\operatorname{gcd}$ 即可。故引理 1 得证。
::::
::::info[证明]
我们不妨设 $n>m$。  
$\operatorname{gcd}(x^n-1,x^m-1)=\operatorname{gcd}(x^m(x^{n-m}-1)+x^m-1,x^m-1)$。根据引理 1，我们可以知道 $\operatorname{gcd}(x^m(x^{n-m}-1)+x^m-1,x^m-1)=\operatorname{gcd}(x^m(x^{n-m}-1),x^m-1)$。运用伟大的辗转相除法，我们可以得知 $\operatorname{gcd}(x^m(x^{n-m}-1),x^m-1)=\operatorname{gcd}(x^{n-m}-1,x^m-1)=x^{\operatorname{gcd}(n,m)}-1$。  
故得证。
::::
接下来带入原式子。我们设 $9r_1=10^A-1$，$9r_2=10^B-1$。则 $\operatorname{gcd}(9r_1,9r_2)=10^{\operatorname{gcd}(A,B)}-1$，$\operatorname{gcd}(r1,r2)=\frac{10^{\operatorname{gcd}(A,B)}-1}{9}$。  
所以 $\operatorname{lcm}(r1,r2)=\frac{r1\cdot r2}{\operatorname{gcd}(r1,r2)}=\frac{\frac{(10^A-1)}{9}\cdot\frac{(10^B-1)}{9}}{\frac{10^{\operatorname{gcd}(x,y)}-1}{9}}$。我们设 $c=\operatorname{gcd}(A,B)$，$ac=A$，$bc=B$。则上述式子可以化为 $\frac{(10^{ac}-1)\cdot(10^{bc}-1)}{9\cdot(10^{c}-1)}=\frac{10^c-1}{9}\cdot\frac{10^{ac}-1}{10^c-1}\cdot\frac{10^{bc}-1}{10^c-1}$。  
对 $10^{ca}-1$进行因式分解，$10^{ca}-1=(10^c)^a-1$。令 $x=10^c$。则 $x^a-1=(x-1)(x^{a-1}+x^{a-2}+\cdots+x^1+x^0)=(x-1)\sum_{i=0}^{a-1}x^i=(10^c-1)\sum_{i=0}^{a-1}10^{ic}$。同理，$10^{bc}-1=(10^c-1)\sum_{i=0}^{b-1}10^{ic}$。而 $10^c-1$ 显然等于 $(10-1)\sum_{i=0}^{c-1}10^i=9\cdot\sum_{i=0}^{c-1}10^i$。则 $\frac{10^c-1}{9}\cdot\frac{10^{ac}-1}{10^c-1}\cdot\frac{10^{bc}-1}{10^c-1}=\sum_{i=0}^{c-1}10^i\cdot\sum_{i=0}^{a-1}10^{ic}\cdot\sum_{i=0}^{b-1}10^{ic}$。
::::info[因式分解证明]
我们来证明 $a^b-1=(a-1)\sum_{i=0}^{b-1}a^i$。  
证：将原式展开得到 $(a-1)\sum_{i=0}^{b-1}a^i=a\sum_{i=0}^{b-1}a^i-\sum_{i=0}^{b-1}=\sum_{i=1}^{b}a^i-\sum_{i=0}^{b-1}a^i=a^b-1$。故证毕。
::::
带入式子计算即可，注意这里需要进行一个小倍增，压一压时间。
## AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
ll a,b,mod;
ll fpow(ll a,ll b){
    ll p=mod;
    ll ans=1;
    while(b){
        if(b&1){
          ans*=a; 
          ans=ans%p;
        }
        a*=a;
        a%=p;
        b=b>>1;
    }
    return ans;
}
ll slv1(ll n,ll m){
    if(n==0)return 1;
    ll res=slv1(n>>1,m);
    res=(res+fpow(fpow(10,(n>>1)),m)*(res-1+mod))%mod;
    if(n&1)(res+=fpow(fpow(10,n),m))%=mod;
    return res;

}
ll slv2(ll n){
    if(n==0)return 1;
    ll res=slv2(n>>1);
    res=(res+fpow(10,n>>1)*(res-1+mod)%mod)%mod;
    if(n&1)(res+=fpow(10,n))%=mod;
    return res;

}
signed main(){
    cin>>a>>b>>mod;
    ll c=__gcd(a,b);a=a/c,b=b/c;
    cout<<slv2(c-1)*slv1(a-1,c)%mod*slv1(b-1,c)%mod;
    return 0;
}
```

---

### 题解 7：AT_arc050_c

- 作者：Modest_xi（UID 717476）
- 发布时间：2025-07-19 17:18
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/baxa4kmz

哇，也是写上 ARC 的题目了，献祭某个隔壁机位 hjy 的阳寿也是一遍过好吧。

题目也是十分简洁，看到 $10^{18}$ 个 $1$，也是太大了好吧，直接考虑 $\log$ 级的算法。

算了，还是好好的推一下吧，免得后来的 OIer 看到这篇题解大骂作者。

（以上废话）

---


对于 $k$ 个 $1$，大家容易想到 $\frac{10^k-1}{9}$ 这是比较误导这道题思考的一个固有思维。我们跳出这个思维定式，两个很大的数，还都只由 $1$ 组成，我们在草稿上列几个求一下 $\operatorname{lcm}$。

发现 $a$ 个 $1$ 和 $b$ 个 $1$ 的 $\operatorname{lcm}$ 是 $a$ 个 $1$ 乘 $b$ 个 $1$ 除以 $\gcd(a,b)$ 个 $1$。（也比较好理解，因为每一次辗转相除几个 $1$，发现实则辗转相除 $a$ 和 $b$）

那么我们就可以得到这题的核心推导式。

$$\gcd(a,b)=\underbrace{111...11} _{\gcd(a,b)个}$$

所以。

$$\operatorname{lcm}(a,b)=\frac{\underbrace{111...11} _{a个}\times \underbrace{111...11} _{b个}}{\underbrace{111...11} _{\gcd(a,b)个}}$$

因此答案就是，$\underbrace{111...11} _{a个}\times\frac{ \underbrace{111...11} _{b个}}{\underbrace{111...11} _{\gcd(a,b)个}}$。



---


对于 $\underbrace{111...11} _{a个}$，因为它非常大，不可能直接表示出来再取模，我们可以把这个数看作一个递推式的值，即 $f_i=f_{i-1}\times 10+1$ 的第 $a$ 项，因为加减乘可直接取模，所以我们考虑维护整个数组，再过程中取模。

有聪明的人就要问了，$a\le 10^{18}$ 这太大了，$f_a$ 根本算不出来。这里就要引用一个名叫矩阵的东西了。

不清楚的同学可以了解一下[矩阵快速幂](https://www.luogu.com.cn/problem/P3390)，这是模板题链接，体面上有对其详细的介绍。

然后我们设计出一个矩阵。

$$\begin{bmatrix}
  10&1\\
  0&1
\end{bmatrix}^k \times \begin{bmatrix}
 f_0\\1

\end{bmatrix}=\times \begin{bmatrix}
 f_k\\1

\end{bmatrix}$$

因此对于求 $f_k$，介绍对 $\begin{bmatrix}
  10&1\\
  0&1
\end{bmatrix}$ 进行快速幂处理再乘上 $\begin{bmatrix}
 f_0\\1
\end{bmatrix}$ 就行了（矩阵乘法不满足交换律，所以不要乘反了）。

---
对于 $\frac{ \underbrace{111...11} _{b个}}{\underbrace{111...11} _{\gcd(a,b)个}}$ 发现最后的答案一定是形如 $\underbrace{\underbrace{000...0} _{\gcd(a,b)个}1} _{\frac{b}{\gcd(a,b)} 个}$。

说人话就是，$\frac{ \underbrace{111...11} _{28个}}{\underbrace{111...11} _{4个}}=\underbrace{\underbrace{000...0} _{3个}1} _{7个}=0001000100010001000100010001$。

再对于 $\underbrace{\underbrace{000...0} _{\gcd(a,b)个}1} _{\frac{b}{\gcd(a,b)} 个}$ 我们发现它也满足递推式的形式，即 $g_i=g_{i-1}\times 10^{\gcd(a,b)}+1$。

维护整个式子同样可以用矩阵快速幂。


$$\begin{bmatrix}
  10^{\gcd(a,b)}&1\\
  0&1
\end{bmatrix}^k \times \begin{bmatrix}
 g_0\\1

\end{bmatrix}=\times \begin{bmatrix}
 g_k\\1

\end{bmatrix}$$

合理，先对 $10^{\gcd(a,b)}$ 进行普通的快速幂，再对 $\begin{bmatrix}
  10^{\gcd(a,b)}&1\\
  0&1
\end{bmatrix}^k $ 进行矩阵快速幂，最后乘上 $\begin{bmatrix}
 g_0\\1
\end{bmatrix}=\times \begin{bmatrix}
 g_k\\1
\end{bmatrix}$ 即可。


---

整体代码。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int a,b,mod;
struct M{
	int a[105][105];
	int x,y;
	M()
	{
		memset(a,0,sizeof a);
		x=y=0;
	}
};
M cf(M A,M B)
{
	M res;
	res.x=A.x;
	res.y=B.y;
	for(int i=1;i<=A.x;i++)
	{
		for(int j=1;j<=B.y;j++)
		{
			for(int k=1;k<=A.y;k++)
			{
				res.a[i][j]+=A.a[i][k]*B.a[k][j];
				res.a[i][j]%=mod;
			}
		}
	}
	return res;
}
M LVM_J(M x,int k)
{
	M cnt=x;
	M res=x;
	k--;
	while(k)
	{
		if(k&1)res=cf(res,cnt);
		k>>=1;
		cnt=cf(cnt,cnt);
	}
	return res;
}
int LVM(int x,int k)
{
	int cnt=x;
	int res=x;
	k--;
	while(k)
	{
		if(k&1)res=(res*cnt)%mod;
		k>>=1;
		cnt=(cnt*cnt)%mod;
	}
	return res;
}
M f(int k)//鐢熸垚{{10^k,1},{0,1}}鐨勭煩闃?
{
	M res;
	res.x=res.y=2;
	res.a[1][1]=LVM(10,k);
	res.a[1][2]=1;
	res.a[2][1]=0;
	res.a[2][2]=1;
	return res;
}
M g()
{
	M res;
	res.x=1;
	res.y=2;
	res.a[1][1]=0;
	res.a[2][1]=1;
	return res;
}
signed main()
{
	ios::sync_with_stdio(0);
	cout.tie(0);
	cin.tie(0);
	cin>>a>>b>>mod;
	cout<<(cf(LVM_J(f(1LL),a),g()).a[1][1]*cf(LVM_J(f(gcd(a,b)),b/gcd(a,b)),g()).a[1][1])%mod;
	return 0;
}
```

---

### 题解 8：题解：AT_arc050_c [ARC050C] LCM 111

- 作者：TheShuMo（UID 304558）
- 发布时间：2025-09-14 15:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z6j2g39u

#### 题意

给你两个数 $a, b$，其中 $a$ 由 $A$ 个 $1$ 组成，$b$ 由 $B$ 个 $1$ 组成。

问你 $\operatorname{lcm}(a,b) \bmod m$ 的值。

#### sol

考虑 $\operatorname{lcm}(a,b)$ 的本质，熟知 $\operatorname{lcm}(a,b)=\frac{ab}{(a,b)}$，于是我们拆开原式子。

不妨设 $a_x$ 表示由连续 $x$ 个 $1$ 组成的数字。我们有以下结论：$\forall x, y \in \N^+, x > y, 有 \gcd(a_x,a_y)=a_{\gcd(x,y)}$。
证明是容易的，考虑 $\gcd(a_x,a_y)=\gcd(a_x-a_y,a_y)=\gcd(10^{x-y}a_{x-y},a_y)$，又显然有 $\forall x,2\nmid a_x, 5\nmid a_x$，所以 $\gcd(10^{x-y}a_{x-y},a_y)=\gcd(a_{x-y},a_y)$，然后就化归到了下标上的 $\gcd$。

于是我们只需要求 $a_A \bmod m$ 和 $\frac{a_B}{a_{\gcd(A,B)}} \bmod m$ 的值，注意到前后者都有一个固定的循环节，所以可以用矩阵加速递推来求出其值，实现是容易的。

[submission](https://atcoder.jp/contests/arc050/submissions/69293950)

---

### 题解 9：题解：AT_arc050_c [ARC050C] LCM 111

- 作者：maxiaomeng（UID 588753）
- 发布时间：2025-12-11 16:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ej060wvp

# 题意
给定 $A$，$B$，$M$，求 $A$ 个 $1$ 连接而成的十进制数与 $B$ 个 $1$ 连接而成的十进制数的最小公倍数对 $M$ 取模。

如输入 `2 3 100`，因为 $\operatorname{lcm}(11,111)=1221$，$1221\bmod 100=21$，所以输出 `21`。
# 做法
下文令 $F(i)$ 表示 $i$ 个 $1$ 连接而成的十进制数，如 $F(3)=111$，$F(0)=0$。$a|b$ 表示 $a$ 整除 $b$。

看到两个数 LCM，想到先求出 GCD 再用两数乘积除以 GCD。

先打表找规律：
```cpp
1 1 1 1 1 1 1 1 1 
1 11 1 11 1 11 1 11 1 
1 1 111 1 1 111 1 1 111 
1 11 1 1111 1 11 1 1111 1 
1 1 1 1 11111 1 1 1 1 
1 11 111 11 1 111111 1 11 111 
1 1 1 1 1 1 1111111 1 1 
1 11 1 1111 1 11 1 11111111 1 
1 1 111 1 1 111 1 1 111111111 
```
不难发现：$\operatorname{gcd}(F(i),F(j))=F(\operatorname{gcd}(i,j))$。
:::info[证明（如无法理解可跳过）]
$F(A)=10^{A\bmod B}F(B\lfloor\frac{A}{B}\rfloor)+F(A\bmod B)$。由于 $F(B)|F(B\lfloor\frac{A}{B}\rfloor)$，$0\le F(A\bmod B)\le F(B)$，故 $F(A)\bmod F(B)=F(A\bmod B)$，利用该式子辗转相除即可。
:::
现在要求 $F$ 函数值。由于 $M$ 是给定的，逆元不一定存在，所以不能使用等比数列求和公式+快速幂解决。

不过快速幂启发想到类似于快速幂的倍增，设要求 $F(n)$：
1. $n=1$：$F(n)=1$。
2. $n$ 是奇数：$F(n)=10F(n-1)+1$。
3. $n$ 是偶数：$F(n)=10^\frac{n}{2} F(\frac{n}{2})+F(\frac{n}{2})$（即由两个 $F(\frac{n}{2})$ 拼起来），$10^\frac{n}{2}$ 可用快速幂求出。

这样可以不用逆元求出 $F$ 函数值。

不过还有一个问题，$\operatorname{lcm}(F(A),F(B))=\frac{F(A)F(B)}{F(\operatorname{gcd}(A,B))}$，$F(\operatorname{gcd}(A,B))$ 不一定有逆元。

此时仍然需要避免除法。显然 $F(\operatorname{gcd}(A,B))|F(A)$，则只需要不用除法计算 $\frac{F(A)}{\operatorname{gcd}(A,B))}$ 的结果，最后再乘上 $F(B)$ 即可。

例如 $\frac{F(6)}{F(2)}=\frac{111111}{11}=10101=010101$，可以发现规律：若 $y|x$，则 $\frac{F(x)}{F(y)}$ 是 $y-1$ 个 $0$ 和一个 $1$ 拼在一起的循环节重复 $\frac{x}{y}$ 次（证明太简单，不再赘述）。

这东西其实就是 $F(\frac{x}{y})$，只不过基数由 $10$ 改为 $10^{y}$，照样求。

:::success[code]
```
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
int x,y,mod,g;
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
int f(int x,int base){ // x 是重复次数，base 是基数
	if(x==1)return 1; // 递归终止条件
	if(x&1)return (f(x-1,base)*base%mod+1)%mod; // 奇数则末尾分出一个1
	int t=f(x>>1,base); // 偶数则分出两半
	return (t*fp(base,x>>1)%mod+t)%mod;
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
	cin>>x>>y>>mod;
	g=__gcd(x,y);
	cout<<f(x/g,fp(10,g))*f(y,10)%mod; // 计算结果
    return 0;
}
```
:::

---

