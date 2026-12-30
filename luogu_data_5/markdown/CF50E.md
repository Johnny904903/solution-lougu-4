# CF50E Square Equation Roots

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF50E

## 题目描述

小学生 Petya 学习二次方程。学校课程中出现的方程通常很简单：

$$
x^{2} + 2bx + c = 0
$$

其中 $b$、$c$ 是自然数。Petya 发现，有些方程有两个实数根，有些只有一个根，还有一些没有实数根。此外，不同的二次方程可能会有公共的根。

现在 Petya 想知道，对于所有满足 $1 \leq b \leq n$ 且 $1 \leq c \leq m$ 的 $b$ 和 $c$，上述类型的所有方程一共会有多少个不同的实数根。请你帮助 Petya 找出这个数字。

## 输入格式

输入一行包含两个整数 $n$ 和 $m$，分别表示 $b$ 和 $c$ 的上界。$(1 \leq n, m \leq 5000000)$。

## 输出格式

输出一个整数，表示这些方程所有不同实数根的个数。

## 样例

### 样例输入 #1

```text
3 3
```

### 样例输出 #1

```text
12
```

### 样例输入 #2

```text
1 2
```

### 样例输出 #2

```text
1
```

## 提示

在第二个样例中，有以下方程：

$b=1$，$c=1$：$x^2+2x+1=0$；根为 $x=-1$。

$b=1$，$c=2$：$x^2+2x+2=0$；无实根。

总体来说只有一个根。

在第三个样例中，分析如下：

$b=1$，$c=1$：$x^2+2x+1=0$；根为 $x=-1$。

$b=1$，$c=2$：$x^2+2x+2=0$；无实根。

$b=1$，$c=3$：$x^2+2x+3=0$；无实根。

$b=2$，$c=1$：$x^2+4x+1=0$；根为 ![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF50E/3991ec922d7c769ae489eea64c57c2bbb41b0c54.png)

$b=2$，$c=2$：$x^2+4x+2=0$；根为 ![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF50E/5d07b9483ebb741bb80c778aae623d469ac94a4a.png)

$b=2$，$c=3$：$x^2+4x+3=0$；根为 $x_1=-3, x_2=-1$。

$b=3$，$c=1$：$x^2+6x+1=0$；根为 ![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF50E/30c496d75cf97e85908b57bf3d939afa2185247b.png)

$b=3$，$c=2$：$x^2+6x+2=0$；根为 ![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF50E/6c503238cbe1ecf3a5382e37b1c706ca9a71b27d.png)

$b=3$，$c=3$：$x^2+6x+3=0$；根为 ![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF50E/7103d2deaa4e6cd061273d09630c96da35ced6a7.png)

总共有 $13$ 个根，因为 $-1$ 重复出现了一次，所以不同的根有 $12$ 个。

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：CF50E Square Equation Roots 题解

- 作者：MyukiyoMekya（UID 51376）
- 发布时间：2021-04-15 21:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4sw2q3n6

根据小学数学我们知道 $x=\dfrac {-2b\pm2\sqrt{b^2-c}}{2}$，所以 $x=-b\pm\sqrt{b^2-c}$

显然对于每个 $b$ 有 $1\le c \le \min(m,b^2)$ 的 $c$ 都可以是解的 $c$ ，然后考虑去重根。

我们把 $x$ 分两类讨论，一类是 $x=p+\sqrt q$ ，另一类 $x$ 是整数，

我们发现枚举 $b$ 的时候算到的所有 $p+\sqrt q$ 都不会出现重复，因为 $p$ 是有理数而 $\sqrt q$ 是无理数，必须 $p$ 和 $q$ 都相同才会一样。

所以我们要把 $x$ 是整数的部分进行去重，这时候 $\sqrt {b^2-c}$ 是个整数，设 $b^2-c=k^2$ ，一波不等式操作得出：
$$
\sqrt {\max(0,b^2-m)}\le k \le \sqrt {b^2-1}
$$
所以我们搞个数组把 $-b+k$ 和 $-b-k$ 的位置都加个 $1$ ，然后最后看哪些位置被多算了（大于 $1$ ），那就减掉。

发现就是 $2n$ 次区间加然后一堆单点查，差分就行，复杂度 $\mathcal O(n)$ （假定 sqrt 是 $\mathcal O(1)$ 的）。

```cpp
// This code wrote by chtholly_micromaker(MicroMaker)
#include <bits/stdc++.h>
#define reg register
#define int long long
#define ln std::puts("")
#define lsp std::putchar(32)
const int MaxN=1e7+50;
template <class t> inline void read(t &s){s=0;
reg int f=1;reg char c=getchar();while(!isdigit(c)){if(c=='-')f=-1;c=getchar();}
while(isdigit(c))s=(s<<3)+(s<<1)+(c^48),c=getchar();s*=f;return;}
template<class t,class ...A> inline void read(t &x,A &...a){read(x);read(a...);}
template <class t> inline void write(t x){if(x<0)putchar('-'),x=-x;
int buf[21],top=0;while(x)buf[++top]=x%10,x/=10;if(!top)buf[++top]=0;
while(top)putchar(buf[top--]^'0');return;}
int b[MaxN<<1|5],*f=b+MaxN;
signed main(void)
{
	int n,m;read(n,m);
	reg int ans=0;
	for(int b=1;b<=n;++b)
	{
		ans+=std::min(b*b,m)*2;
		reg int r=std::sqrt(b*b-1),l=std::ceil(std::sqrt(std::max(0ll,b*b-m)));
		if(l<=r)
			++f[-b+l],--f[-b+r+1],++f[-b-r],--f[-b-l+1];
	}
	for(int i=-MaxN;i<=MaxN;++i)
		f[i]+=f[i-1],f[i]&&(ans-=f[i]-1);
	write(ans),ln;
	return 0;
}
```

---

### 题解 2：题解：CF50E Square Equation Roots

- 作者：心灵震荡（UID 649315）
- 发布时间：2026-02-08 19:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9kt5pbz7

# CF50E Square Equation Roots

https://www.luogu.com.cn/problem/CF50E

直接解方程 $x^2 + 2bx + c = 0$ 得到 $x_1 = -b + \sqrt{b^2 - c}, x_2 = -b - \sqrt{b^2 - c}$。

考虑什么情况下会产生冲突。如果 $\sqrt{b^2 - c}$ 是无理数，那不可能存在另一个方程的解为 $x_1$ 或 $x_2$，这比较显然。于是只需要考虑解是整数的情况。

记 $k^2 = b^2 - c$，根据 $c$ 的取值范围有 $b^2 - m \le k^2 \le b^2 - 1$，从而 $k \in [\sqrt{\max(0, b^2 - m)}, \sqrt{b^2 - 1}]$。所以一个 $b$ 会对两个区间 $[-b + \sqrt{\max(0, b^2 - m)}, -b + \sqrt{b^2 - 1}]$ 和 $[-b - \sqrt{b^2 - 1}, -b - \sqrt{\max(0, b^2 - m)}]$ 的每个整数产生一次贡献。

差分+前缀和即可。

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
const int N = 5000000 * 2 + 5;

int n, m, s[N * 2], ans;

void upd(int l, int r)
{
	s[l + N - 5]++, s[r + 1 + N - 5]--;
}

signed main()
{
	ios :: sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> m;
	for(int b = 1; b <= n; b++)
	{
		ans += min(b * b, m) * 2ll;
		int pl = ceil(sqrtl(max(0ll, b * b - m))), pr = sqrtl(b * b - 1);
		upd(-b + pl, -b + pr);
		upd(-b - pr, -b - pl);
	}
	for(int i = 0; i < N * 2; i++)	
	{
		if(i > 1) s[i] += s[i - 1];
		if(s[i]) ans -= (s[i] - 1);
	}
	cout << ans;
	return 0;
}
```

---

### 题解 3：题解：CF50E Square Equation Roots

- 作者：KID2695（UID 544696）
- 发布时间：2025-10-27 11:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6vatxxtl

根据一元二次方程求根公式有:

$$x=\dfrac{-2b\pm\sqrt{4b^2-4c}}{2}=\dfrac{-2b\pm2\sqrt{b^2-c}}{2}=-b\pm\sqrt{b^2-c}$$

我们发现 $x$ 的绝对值不超过 $2b$，也就是上限为 $10^7$。

然后又发现按照 $x$ 是否是整数可以把 $x$ 分成两类，而且非整数类的 $x$ 一定不重。

我们开个数组 $f$ 表示每一个整数根被算了几次。

根据最开始的式子，我们枚举 $b$，然后考虑不枚举 $c$ 怎么快速计算所有的 $x$，并把整数根放到数组 $f$ 上。

我们发现对于每一个 $b$ 可以产生的根为 $2\min(b^2,m)$，这里很好想就不赘述了。但是这些根会因为整数根而算重，于是我们发现整数根有 $-b\pm\sqrt{\max(b^2-m,0)}\leq x\leq -b\pm\sqrt{b^2-1}$，发现是连续的两段，直接区间加，差分一下就好了。

最后去重是简单的。

```cpp
#include<iostream>
#include<cstdio>
#include<cstring>
#include<string>
#include<algorithm>
#include<cmath>
#define ll long long
#define int long long
#define FOR(i,a,b) for(int i=(a);i<=(b);++i)
#define RFOR(i,a,b) for(int i=(a);i>=(b);--i)
#define rop(i,a,b) for(int i=(a);i<(b);++i)
#define rep(i,a,b) for(int i=(a);i>(b);--i)
using namespace std;
int iread(){int x=0,y=1;char c=getchar();while(c<'0'||c>'9'){if(c=='-') y=-1;c=getchar();}while('0'<=c&&c<='9'){x=(x<<3)+(x<<1)+(c^'0');c=getchar();}return x*y;}
ll lread(){ll x=0,y=1;char c=getchar();while(c<'0'||c>'9'){if(c=='-') y=-1;c=getchar();}while('0'<=c&&c<='9'){x=(x<<3)+(x<<1)+(c^'0');c=getchar();}return x*y;}
const int N=1e7+5;
int f[5000+(N<<1)];
signed main(){int T=1;while(T--){
	int n=iread();
	int m=iread();
	int ans=0;
	FOR(b,1,n){
		ans+=min(b*b,m)*2;
		int l=ceil(sqrt(max(0ll,b*b-m))),r=floor(sqrt(b*b-1));
		if(l<=r){
			
		++f[-b+l+N];
		--f[-b+r+1+N];
		
		++f[-b-r+N];
		--f[-b-l+1+N];
			
		}
	}
	
	FOR(i,0,N+N){
		f[i]+=f[i-1];
		if(f[i]) ans-=(f[i]-1);
	}
	printf("%lld\n",ans);
}return 0;}
```

---

