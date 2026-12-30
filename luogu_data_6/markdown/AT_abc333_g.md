# AT_abc333_g [ABC333G] Nearest Fraction

- 难度：省选/NOI−（difficulty=6）
- 标签：Stern-Brocot 树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc333_g

## 题目描述

给定一个小于 $1$ 的正实数 $r$ 和一个正整数 $N$。

请你在所有满足 $0\leq p\leq q\leq N$ 且 $\gcd(p,q)=1$ 的整数对 $(p,q)$ 中，找到使 $|r-\dfrac{p}{q}|$ 最小的那一组 $(p,q)$。

如果存在多个这样的 $(p,q)$，请输出 $\dfrac{p}{q}$ 最小的那一组。

## 输入格式

输入以以下格式从标准输入给出。

> $r$ $N$

## 输出格式

请输出满足题目条件的 $(p,q)$，以空格分隔，按顺序输出 $p$ 和 $q$。

## 样例

### 样例输入 #1

```text
0.333
33
```

### 样例输出 #1

```text
1 3
```

### 样例输入 #2

```text
0.45
5
```

### 样例输出 #2

```text
2 5
```

### 样例输入 #3

```text
0.314159265358979323
10000
```

### 样例输出 #3

```text
71 226
```

### 样例输入 #4

```text
0.007735339533561113
7203576162
```

### 样例输出 #4

```text
34928144 4515398949
```

## 提示

## 限制条件

- $0<r<1$
- $r$ 以十进制小数形式给出，小数点后最多 $18$ 位。
- $1\leq N\leq 10^{10}$
- $N$ 是整数

## 样例解释 1

$\left|0.333-\dfrac{1}{3}\right|=\dfrac{1}{3000}$。不存在满足 $\left|0.333-\dfrac{p}{q}\right|<\dfrac{1}{3000}$ 且 $0\leq p\leq q\leq 33,\gcd(p,q)=1$ 的 $(p,q)$，因此应输出 `1 3`。

## 样例解释 2

$\left|0.45-\dfrac{1}{2}\right|=\left|0.45-\dfrac{2}{5}\right|=\dfrac{1}{20}$。不存在满足 $\left|0.45-\dfrac{p}{q}\right|<\dfrac{1}{20}$ 且 $0\leq p\leq q\leq 5,\gcd(p,q)=1$ 的 $(p,q)$，且 $\dfrac{1}{2}>\dfrac{2}{5}$，因此应输出 `2 5`。

## 样例解释 3

$\left|0.314159265358979323-\dfrac{71}{226}\right|=\dfrac{3014435336501}{113000000000000000000}$。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：我要玩原神

- 作者：LastDate（UID 1013955）
- 发布时间：2023-12-17 14:29
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/jc7n2nkf

【前言】

**人生苦短，我用 Python**。

---------

双倍经验：[P1298 最接近的分数](https://www.luogu.com.cn/problem/P1298)。本题数据范围扩大到 $n\le 10^{10}$。

作者赛前（$23$ 年春天）写过这题，但是赛时没通过。原因是 `long double` 出现了严重的精度误差，导致了[一系列问题](https://www.luogu.com.cn/discuss/747865)。

赛时死杠这个题，导致 F 题几乎没看，最后 $5$ 题遗憾收场。

------

【题解 $1$】

首先考虑 $n\le 1000$ 的做法。

考虑枚举分子和分母，暴力求最小值即可。

时间复杂度 $O(n^2)$。

【题解 $2$】

考虑 $n\le 10^6$。

枚举分母，二分分子，得到分数值小于给出的小数时分子的最大值。

和原来的分数比较即可。时间复杂度 $O(n\log n)$。

也许卡卡常能过 $1298$？

【题解 $3$】

考虑 $1298$ 数据范围 $n\le 10^7$。

容易发现当分母增大的时候，为了让分数的值尽可能接近于分子值，所以分子也会增大。

双指针滑动一下即可。时间复杂度 $O(n)$。

【题解 $4$】

理论上这个题解可过，也是作者赛时采用的方法。

特殊的，定义 $\frac{n}{0}=+\infty$。

类似于二分的思想，设下边界为 $\frac{0}{1}$，上边界为 $\frac{1}{0}$。

容易发现答案一定在下边界和上边界组成的闭区间中。

考虑令下边界的分子和分母分别为 $a$ 和 $b$，上边界的分子和分母分别为 $c$ 和 $d$。那么考虑二分出一个中值 $\frac{e}{f}$。令 $e=a+c$，$f=b+d$。那么中值为 $\frac{a+c}{b+d}$。设这个值为 $M$。

考虑判断小数是在 $[\frac{a}{b},M]$ 范围内还是在 $(M,\frac{c}{d}]$ 中。如果是左边那么令 $c=a+c$，$d=b+d$，否则令 $a=a+c$，$b=b+d$ 即可。

时间复杂度应该是 $O(\log n)$ 的吧？反正我没被卡时间。

【题解 $5$】

上述做法的时空复杂度都为理论最优，但是令人想玩原神的是，这份代码在 `ATcoder` 上会 `Wa` 掉 $7$ 个点。原因是精度不够。

`C++` 自带的 `long double` 理论上是 `128bits`，`16bytes` 的，但是在某一部分机器上为 `80bits`，`10bytes` 甚至 `64bits`，`8bytes`。猜测 `ATcoder` 的编译器采用的为第二者。

所以我们可以感受科技的力量！

那怎么办？

首先有一个东西叫做 [`Boost`](https://www.boost.org/)，但是不是特别的会用。这里稍微介绍一下。当然也有一篇写的很好的[文章](https://include-36.blog.luogu.org/fou-xiang-xie-gao-jing-du-jiu-yong-boost)。

内部提供了整数类型 `cpp_int`，`gmp_int`，`tom_int` 等。

首先你需要[下载 `Boost`](https://include-36.blog.luogu.org/gan-shou-c-nei-shen-ji-di-boost)。

然后你如果使用最为通用的 `cpp_int` 那么你需要这么用：

```cpp
using namespace std;
#include <boost/multiprecision/cpp_int.hpp>
using namespace boost::multiprecision;
void MobaiSJH(void) {
  cpp_int a, b;
  cin >> a >> b;
  cout << a + b <<'\n';
}
```

其余的如 `gmp_int`，`tom_int` 也同样如此。

这就非常的 `Amazing`。除了引用库的名字喜欢玩原神以外，就完全可以把她们当做 `int` 一类普通的类型来使用！

但是这个题目中需要使用的是浮点数，只有整数根本没有用。

很显然，`Boost` 中也提供了一类浮点数。比如说 `cpp_dec_float_100`，`mpfr_float`，`float128` 等。

但是这个东西也同样喜欢玩原神。所以也需要引用这样的东西：

```cpp
using namespace std;
#include <boost/multiprecision/cpp_dec_float.hpp>
using namespace boost::multiprecision;
void MobaiSJH() {
  cpp_dec_float_100 a, b;
  cin >> a >> b;
  cout << a + b << '\n';
}
```

那么如何保留小数位数呢？用 `iomanip` 库中的 `setprecision`！

顺便说一句。`cpp_dec_float_100` 中的 `dec` 代表十进制。她可以支持 $100$ 位 $10$ 进制的数的精度。也就是说，`cpp_dec_float_100` 的数据范围是 $(-10^{100},10^{100})$！

所以？我们只需要将题解 $4$ 中所有的 `long double` 类型替换为 `cpp_dec_float_100` 即可！

然而这样的一份代码在提交的时候会出现一些问题：`ATcoder` 并不支持 `Boost`。

那怎么办呢？将 `Boost` 中所有引用的头文件的源码复制到源文件中。这样就可以正常使用了。

这样就可以通过了。

但是在正式考试中没有 `Boost`，所以作者并不满足于此。

【题解 $6$】

在 `C++` 中，`long long` 不够用可以用 `__int128`，那么 `double` 不够用呢？回答是显然的：用 `__float128`！

`__float128` 在 `g++` 中有实现，所以在考试中可以直接使用。

`__float128` 类型定义在 `quadmath.h` 中，当然引用万能头文件也可以。`__float128` 浮点数的后缀为 `Q`，所以若需要将两个整数的商转换为 `__float128` 类型，那么只需要这样写：`__float128 flt = 1.Q * A / B`。其中 $A$ 和 $B$ 即为上述的两个整数。

当然 `__float128` 类型也和 `__int128` 类型一样没有办法直接输入输出。那么怎么办呢？对于输出 `quadmath.h` 库中提供了函数 `quadmath_snprintf`，可以将一个 `__float128` 类型转化为字符串类型。特殊的，输出 `__float128` 类型需要使用 `%.[保留位数]Qf` 占位符。

例如：

```cpp
void MobaiSJH() {
  __float128 flt;
  // ... 这里是一些对 flt 的处理
  quadmath_snprintf(s, sizeof(s), "%.30Qf", flt);
  puts(s);
}
```

输出了保留 $30$ 位小数的 `flt` 的值。

那么输入呢？也同样类似的，输入一个字符串 $s$，通过 `strtoflt128 ` 将其转化为 `__float128` 类型即可。

还有就是，在原有的 `math.h` 库中的函数末尾加上 `Q` 就得到了为 `__float128` 定制的 `quadmath.h` 库内的函数。

那么直接用即可。优点是可以直接用，无需引用外来源代码。缺点是输入输出较为麻烦。

【题解 $7$】

手写高精度小数。当然我不会去写。

【题解 $8$】

[思路来源于日文版 `ATcoder` 用户题解](https://atcoder.jp/contests/abc333/editorial/8000)。

解决 `C++` 浮点数精度问题的最好办法是：不用 `C++`。

在 `Python` 中提供了一种求解分母在 $n$ 以下的最接近浮点数的分数的值的函数。使用 `fr.limit_denominator(n)` 就可以得到答案。其中 `fr` 为 `Fraction` 类型的变量。

输出的时候使用 `print(*fr.as_integer_ratio())` 即可。其中 `fr` 为这个 `Fraction` 类型的变量。

输入的时候用 `Fraction(input())` 输入即可。

特殊的，需要在代码开头加上这样的一句话才可以通过 `Python` 的解释：`from fractions import Fraction`。

然后这个题就被 `Python` 给秒杀掉了。

完整代码：

```python
from fractions import Fraction # 引用
fr = Fraction(input())
n = int(input())
print(*(fr - Fraction("1e-100")).limit_denominator(n).as_integer_ratio())
```

只有 $4$ 行，完爆 `C++` 呀！

【评价】

`C++` 被 `Python` 薄纱。

题出的很好，但是下回不要出在比赛里。

---

### 题解 2：ABC333G

- 作者：Limie（UID 549855）
- 发布时间：2024-01-01 14:40
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/uf8nwy3x

我的2024年第一题！

### Part -1：吐槽
首先你个 ABC 考一个可以用 `python` 直接秒的东西有意义吗？？？题出的很好，下次求你别出了。

还有洛谷题解区几乎都是 `python` 选手，好像现在 CCF 支持 `python` 一样，要是 NOIP 赛场上碰上这个题你难道写 `python`？？？

### Part 0：题面
让你求出来一个小数 $r$ 的最佳有理逼近，分母 $\le n$，若有多个取最小，$r \in (0,1)$，$n \le 10^{10}$。

### Part 1：最初思路
找到一个序列包含所有分母 $\le n$ 的真分数，在上面二分，比较差值，就做完了。

你暴力做是 $O(n^2)$ 的，你以为有什么神仙优化，但其实这个序列长度就已经是 $O(n^2)$ 的了，所以找一个序列肯定是不行了。

但是这个思路对我们有一定的启发，考虑这个二分过程，你会发现我们只需要 $O(\log n)$ 个位置上的信息，于是你只需要考虑如何快速找到这个序列中第 $k$ 个位置上的分数。

下面让我们请出一个十分神奇的数据结构（或者说算法）：**Stern-Brocot 树**！

### Part 1.5：预备知识

这颗树从一个根节点开始，根节点有两个分数 $\frac{a}{b},\frac{c}{d}$ 开始，称 $\frac{a}{b}$ 为左值，$\frac{c}{d}$ 为右值。

令根节点的值为 $\frac{a+c}{b+d}$。

根节点有两个儿子，使根节点左儿子的左值与根节点的左值，右值与根节点的值相同，右儿子的左值与根节点的值相同，右儿子的右值与根节点的右值相同。

然后这样递归下去，得到的就是 **Stern-Brocot 树**。

给出一个根节点左值为 $\frac{0}{1}$，右值为 $\frac{1}{1}$ 的一张图让大家看看（只标了节点上的值）。

![](https://cdn.luogu.com.cn/upload/image_hosting/otungy6z.png)

显然你很容易就会发现这棵树按中序遍历排列后的值是从小到大的，那如何证明这一点呢？

引理 $1$： $\frac{a}{b} \le \frac{a+c}{b+d} \le \frac{c}{d}$

证明：
$$
\begin{matrix}
\frac{a}{b} \le \frac{c}{d} \\
ad \le bc \\
ab+ad \le ab+bc \\
\frac{a}{b} \le \frac{a+c}{b+d}
\end{matrix}
$$
另一半同理。

显然原命题等价于引理 $1$。

引理 $2$：中序遍历中相邻的两个分数一定满足 $bc-ad=1$。

证明：用数学归纳法，考虑中间加上一个数，易得。

引理 $3$：任意一个值都是最简分数。

证明：由数学归纳法，考虑中间加上 $\frac{a+c}{b+d}$，由于 $b(a+c)-a(b+d)=1$，易得 $(a+c,b+d)=1$。

由于这几条美好的性质，我们可以把 Stern-Brocot 树作为一个二叉搜索树使用！

练习题目：[P8058](https://www.luogu.com.cn/problem/P8058)。

#### 一个优化
由于在 Stern-Brocot 树上进行搜索时有很多时候是朝着一个方向在走，所以你可以使用倍增优化搜索。

### Part 2. 代码实现与一些技巧

首先还是按照 Part 1 的思路进行二分，但是由于二叉搜索树的性质你完全可以把二分扔到树上。

考虑搜索最优解的过程，假定根节点的值比 $r$ 大，那你就先往左跳到第一个比 $r$ 小的，再往右跳到第一个比 $r$ 大的，然后从那个点开始继续同样的过程 $\dots$

然后就是精度问题，其实你可以直接把 $r$ 换成分数，然后就做完了。

时间复杂度 $O(\log^2 n)$
### Code
```cpp
#include<bits/stdc++.h>
namespace Limie{
	#define x first
	#define y second
	using namespace std;
	typedef long long LL;
	typedef pair<int,int> PII;
	typedef unsigned long long ULL;
	typedef long double LD;
}
using namespace Limie;
LL n;
struct Fraction{
	__int128 a,b;
	void print()
	{
		cout<<(LL)a<<' '<<(LL)b<<'\n';
	}
	void clear()
	{
		if(a){
			__int128 d=__gcd(a,b);
			a/=d,b/=d;
		}else b=1;
	}
	Fraction operator-(const Fraction &w)const
	{
		Fraction x;
		x.b=b*w.b;
		x.a=a*w.b-b*w.a;
		x.clear();
		return x;
	}
	bool operator==(const Fraction &w)const
	{
		return a==w.a&&b==w.b;
	}
	bool operator>(const Fraction &w)const
	{
		return a*w.b>b*w.a;
	}
}r,ans1,ans2;
void find(Fraction a={0,1},Fraction b={1,1})//左值和右值
{
	Fraction x,y;
	x=b;
	for(int i=33;i>=0;i--){//向左倍增
		y={x.a+(a.a<<i),x.b+(a.b<<i)};
		if(y.b>n)continue;
		if(y==r)return ans1=ans2=r,void();
		if(y>r)x=y;
	}
	b=x;
	x={x.a+a.a,x.b+a.b};
	if(x.b>n)return ans2=b,void();
	for(int i=33;i>=0;i--){//向右倍增
		y={x.a+(b.a<<i),x.b+(b.b<<i)};
		if(y.b>n)continue;
		if(y==r)return ans1=ans2=r,void();
		if(r>y)x=y;
	}
	a=x;
	x={x.a+b.a,x.b+b.b};
	ans1=a,ans2=b;
	if(x.b<=n)find(a,x);
}
int main()
{
	int c=0;
	char ch;
	cin>>ch;
	cin>>ch;
	while((ch=getchar())&&ch!='\n')r.a=r.a*10+ch-'0',c++;
	r.b=1;
	while(c--)r.b*=10;
	r.clear();//将r转成分数
	cin>>n;
	ans1={0,1},ans2={1,1};
	find();
	if(r-ans1>ans2-r)ans2.print();else ans1.print();
}
```

---

### 题解 3：ABC333G 题解

- 作者：DiDi123（UID 280604）
- 发布时间：2023-12-17 16:04
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/gki2ovj5

记录一下再 AT 上交了一页才过的题。

感谢 honglandjl 教我卡精度。

这道题的想法大概就是把 $r$ 转成连分数来确定 $p$ 和 $q$。由于 $r$ 本身不好知道它和那个分数最接近，我们可以看一下 $\dfrac{1}{r}$ 和那个分数最接近。题目要求 $\left\vert r-\dfrac{p}{q}\right\vert$ 最小，相当于 $\left\vert \dfrac{1}{r}-\dfrac{q}{p}\right\vert$ 最小。我们令 $\dfrac{1}{r}=t+r'(0\leq r'<1,t\in \mathbb{N})$，那么我们的 $\dfrac{q}{p}$ 就可以表示成 $t+\dfrac{q-2tp}{p}=t+\dfrac{q'}{p}$。接下来我们需要做的就是让 $\dfrac{q'}{p}$ 尽量的接近 $r'$，即 $\dfrac{p}{q'}$ 尽量接近 $\dfrac{1}{r'}$，以此类推。

观察我们进行的操作，我们相当于把 $r$ 写成一个连分数的形式，即 $r=\dfrac{1}{t_1+\dfrac{1}{t_2+\dfrac{1}{t_3+\cdots}}}$，这样表示的过程相当于把 $r$ 一层一层的拆开，每次精度损失都不大，是一个逼近的过程。由于 $r$ 的位数是有限的，我们可以相信这个连分数最终一定会精确到 $r$。但是，题目中有一个 $n$ 的限制，导致我们不能无限逼近。于是我们可以考虑只逼近到若干位，也就是说在保证连分数化成真分数之后上下两位都小于 $n$。但是需要注意的是，不能直接每一位直接用 $\dfrac{1}{r_x}$ 这一位的取整（$r_x$ 表示精确到第 $x$ 次，此时的 $r$），因为有可能这一位在 $[1,\lfloor \dfrac{1}{r_x} \rfloor)$，但是这一位再大一点就会导致它分子或分母大于 $n$，从而被我们抛弃掉，但是它其实是比精确到 $x-1$ 次是更加的精准的。

于是我们考虑如何确定这一位在不能到达 $\lfloor \dfrac{1}{r_x}\rfloor$ 时，当前这一位的 $t$ 最大可以填到多少。首先观察到这个连分数应该是符合分子分母最大公约数为 $1$ 的性质的，因为一开始的时候分子是 $1$。其次，当我们把连分数里面的一个 $t$ 变大时，化成真分数时，整个分数的分子和分母应该都大于等于变大之前的。所以，我们可以考虑进行二分。我们二分一下当前这个位置的 $t$，使得分子分母最终都小于 $n$ 并且 $t$ 最大。

最后的时候，我把造出来的所有分数都和 $r$ 进行了比较，结果直接 WA 了六个点。发现可能是把造出来的分数转成 `long double` 类型的时候有一定的精度损失，导致最终比较错误。于是我就把 $r$ 也转成分数形式，然后直接分数比较大小。但是这样还是会 WA 掉三个点。发现是 $r$ 转成分数形式的时候我直接把 $r$ 乘上了 $10^{18}$，这样会造成 `long double` 的精度损失。而且如果一个一个乘 $10$ 还会导致精度损失更大。最终，我想到输入小数的时候用一个字符串来储存，然后直接把字符串小数点之后的部分转成整数当做 $r$ 变为分数之后的分子即可。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define mp make_pair
#define MAXN 1000010
typedef pair<int,int> pa;
typedef long double ld;
ld r,eps=1;
int cnt,n,rec[MAXN];
__int128 tr;
struct frac
{
	__int128 x=0,y;
	frac operator*(const frac &p) const
	{
		frac ans;
		ans.x=x*p.x,ans.y=y*p.y;
		return ans;
	}
	frac operator/(const frac &p) const
	{
		frac ans;
		ans.x=x*p.y,ans.y=y*p.x;
		return ans;
	}
	frac operator+(const frac &p) const
	{
		if(!x) return p;
		if(!p.x) return (*this);
		frac ans;
		__int128 tp=y*p.y/__gcd(y,p.y);
		ans.y=tp;
		ans.x=(tp/y*x+tp/p.y*p.x);
		return ans;
	}
	frac operator-(const frac &p) const
	{
		frac tp=p;
		tp.x=-tp.x;
		return ((*this)+tp);
	}
	bool operator==(const frac &p) const
	{
		return x*p.y==y*p.x;
	}
	bool operator<(const frac &p) const
	{
		return x*p.y<y*p.x;
	}
}ans[MAXN],ta,vp;
frac mf(__int128 x,__int128 y)
{
	frac ans;
	__int128 pp=__gcd(x,y);
	ans.x=x/pp,ans.y=y/pp;
	return ans;
}
frac abs(frac x)
{
	return mf(abs(x.x),abs(x.y));
}
bool work(int pos,int x)
{
	if(x>n) return false;
	frac tp=mf(1,x);
	for(int i=pos-1;i>=1;i--)
	{
		if((__int128)tp.y*rec[i]>n) return false;
		tp.x+=tp.y*rec[i];
		if(tp.x>n) return false; 
		swap(tp.x,tp.y);
	}
	ans[++cnt]=tp;
	return true;
}
string ss;
signed main()
{
	eps=1e-18;
	cin>>ss>>n;
	ld tx=0.1;
	__int128 ad=1;
	for(int i=2;i<ss.size();i++) ad*=10;
	r=stold(ss);
	for(int i=2;i<ss.size();i++)
		tr=(tr*10+ss[i]-'0');
	__int128 tt=r*n;
	ans[++cnt]=mf(tt,n);
	if(tt+1<n) ans[++cnt]=mf(tt+1,n);
	for(int i=1;i<=300;i++)
	{
		if(r<1e-10) break;
		r=1/r;
		rec[i]=r;
		work(i,rec[i]),work(i,rec[i]+1);
		int ll=1,rr=rec[i],mid;
		while(ll<=rr)
		{
			if(ll==rr) 
			{
				work(i,ll);
				break;
			}
			mid=(ll+rr+1)>>1;
			if(work(i,mid)) ll=mid;
			else rr=mid-1;
		}
		r-=rec[i];
	}
	frac tv=mf(tr,ad);
	vp=mf(1,1),ta=mf(1,1);
	for(int i=1;i<=cnt;i++)
	{
		__int128 tp=__gcd(ans[i].x,ans[i].y);
		if(tp>1) ans[i].x/=tp,ans[i].y/=tp;
		if(abs(ans[i]-tv)==vp && ans[i]<ta) ta=ans[i]; 
		else if(abs(ans[i]-tv)<vp) ta=ans[i],vp=abs(ans[i]-tv);
	}
	cout<<(int)ta.x<<' '<<(int)ta.y;
}
```

---

### 题解 4：题解：AT_abc333_g [ABC333G] Nearest Fraction

- 作者：ty_mxzhn（UID 768195）
- 发布时间：2024-09-04 07:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5cy9zfk3

题解要么是 $O(\log^2 V)$ 的要么是 python 水题解。来个 $O(\log V)$ 正经题解。

首先有个树叫做 Stern-Broot Tree。这个大家可以到 oi-wiki 上搜一下，本题不细讲其基本原理。

正常的 Stern-Broot Tree 的搜索是 $O(V)$ 的。原因在于其如果一直向左侧搜索（右侧同理），每次分母只增加 $1$。

但是 Stern-Broot Tree 的**拐弯**只有 $O(\log_{\phi}V)$ 次。原因是当每次**拐弯**时会按照斐波那契数列增长数量级。

据此已经可以写出 $O(\log_{\phi}V\log_2V)$ 的倍增做法。

但是单侧递归是有优化空间的。具体的来说，假设两个二分端点有一点不动，另一点不断缩小。我们在此考虑左端点不动右端点缩小的情况。另一种同理。

记左端点为 $\dfrac{a}{c}$，右端点为 $\dfrac{b}{d}$，目标分数为 $\dfrac{x}{y}$。

则假设递归 $k$ 次仍没有拐弯。则有 $\dfrac{ka+b}{kc+d}>\dfrac{x}{y}$。移项可得 $(ka+b)y>(kc+d)x$。

展开得 $aky+by>ckx+dx$。再次移项可得 $k(ay-cx)>dx-by$。因 $\dfrac{a}{c}<\dfrac{x}{y}$ 所以 $ay-cx< 0$，自然可以直接得到 $k<\dfrac{dx-by}{ay-cx}$。

所以直接跳到对应位置即可，时间复杂度 $O(\log V)$。

---

### 题解 5：题解：AT_abc333_g [ABC333G] Nearest Fraction

- 作者：cwfxlh（UID 340819）
- 发布时间：2024-06-24 15:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bohxvw2z

# [AT_abc333_g](https://www.luogu.com.cn/problem/AT_abc333_g)        

题解区怎么全是 python 邪道。      

本题是[Stern-Brocot 树](https://oiwiki.org/math/number-theory/stern-brocot/)的模板。oiwiki 中介绍了其构造方式与性质（每个分数都不需要约分，直接构造出来就是互质的），同时，对于每一层，其都是有序的。     

从根开始遍历，记录一下当前分数在序列中是由哪两个分数 $\frac{p_l}{q_l}$ 与 $\frac{p_r}{q_r}$ 合并生成的，当前分数就是 $\frac{p_l+p_r}{q_l+q_r}$。左儿子由 $\frac{p_l}{q_l}$ 与 $\frac{p_l+p_r}{q_l+q_r}$ 生成，右儿子由 $\frac{p_l+p_r}{q_l+q_r}$ 与 $\frac{p_r}{q_r}$ 生成，考虑 $r$ 与当前分数的大小关系，选择一侧走下去。             

但是这样走的深度是可以被卡到 $O(n)$ 的，于是优化，对于连续走同一侧的行为，二分找到走多少步，直接跳过去。发现，每调转一次方向，分子分母的大小都会至少翻一倍，于是最多跳 $O(\log n)$ 次，复杂度 $O(\log^2 n)$。        

因为比较差值容易被卡精度，所以我没有使用 double，全部使用分数。分数之间的比大小因为会爆 int128，所以使用的是 $O(\log V)$ 的做法（类似辗转相除）。    

代码：    

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int a,b,n,k1,k2,k3,k4,k5,k6,k7,k8,k9,lft,rgt,mid;
string s;
__int128 bbb=1,v1,v2;
pair<int,int>ans;
bool cmp(pair<__int128,__int128> X,pair<__int128,__int128> Y){
    if((X.first/X.second)!=(Y.first/Y.second))return (X.first/X.second)>(Y.first/Y.second);
    X.first%=X.second;
    Y.first%=Y.second;
    if(X.first==0)return false;
    if(Y.first==0)return true;
    return !cmp(make_pair(X.second,X.first),make_pair(Y.second,Y.first));
}
void upd(pair<int,int> X,pair<int,int> Y){
    v1=bbb*X.first*Y.second+bbb*Y.first*X.second;
    v2=bbb*X.second*Y.second*2ll;
    if(v2%b==0&&(v2/b)*a==v1){
        ans=X;
        return;
    }
    if(cmp(make_pair(a,b),make_pair(v1,v2)))ans=Y;
    else ans=X;
    return;
}
void dfs(pair<int,int> now,pair<int,int> lv,pair<int,int> rv){
    if(bbb*a*now.second==bbb*now.first*b){
        ans=now;
        return;
    }
    if(bbb*a*now.second<bbb*now.first*b){
        rv=now;
        lft=1;
        rgt=(n-rv.second)/lv.second;
        if(lft>rgt){
            upd(lv,now);
            return;
        }
        while(lft<rgt){
            mid=((lft+rgt)/2);
            if(bbb*a*(rv.second+lv.second*mid)<bbb*(rv.first+lv.first*mid)*b)lft=mid+1;
            else rgt=mid;
        }
        now=make_pair(rv.first+lv.first*lft,rv.second+lv.second*lft);
        dfs(now,lv,make_pair(rv.first+lv.first*(lft-1),rv.second+lv.second*(lft-1)));
    }
    else{
        lv=now;
        lft=1;
        if(rv.second!=0)rgt=(n-lv.second)/rv.second;
        else rgt=(n-lv.first)/rv.first;
        if(lft>rgt){
            upd(now,rv);
            return;
        }
        while(lft<rgt){
            mid=((lft+rgt)/2);
            if(bbb*a*(rv.second*mid+lv.second)>bbb*(rv.first*mid+lv.first)*b)lft=mid+1;
            else rgt=mid;
        }
        now=make_pair(rv.first*lft+lv.first,rv.second*lft+lv.second);
        dfs(now,make_pair(rv.first*(lft-1)+lv.first,rv.second*(lft-1)+lv.second),rv);
    }
    return;
}
signed main(){
    ios::sync_with_stdio(false);
    cin>>s>>n;
    b=1;
    for(int i=2;i<s.length();i++){
        a*=10ll;
        b*=10ll;
        a+=s[i]-'0';
    }
    k1=__gcd(a,b);
    a/=k1;
    b/=k1;
    dfs(make_pair(1,1),make_pair(0,1),make_pair(1,0));
    cout<<ans.first<<" "<<ans.second<<endl;
    return 0;
}
```

---

### 题解 6：题解：AT_abc333_g [ABC333G] Nearest Fraction

- 作者：Wei_Han（UID 658884）
- 发布时间：2026-07-17 21:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3uv0j5s2

要最接近的最简分数，考虑 Stern-Brocot 树。

在 Stern-Brocot 树上移动的次数是 $O(V)$ 的，但是拐点个数是 $O(\log V)$ 的，因为移动可以沿着边界走下去，但是每次拐弯至少都会按照斐波那契量级增加。

对于当前的三元组 $(\frac{a}{b},\frac{p}{q},\frac{c}{q})$，每次向左走，左边界不变，右边界变成 $\frac{c+ka}{d+kd}$，向右走同理，根据 $\frac{p}{q} < \frac{c+ka}{d+kd}$，可以算出 $k$ 的取值范围，每次跳最大值即可，这样我们就可以 $O(\log V)$ 的找出 $\frac{p}{q}$ 这条路径，然后找到路径上最后一个左右边界都 $\le N$ 的点即可。

为什么最优点一定在路径上呢，考虑如果 $\frac{p}{q}$ 在这个点右侧，向左走会使得数变小，但是现在 $\frac{p}{q}$ 比这个数大，所以一定不优，向左侧同理，所以不会进行额外的拐弯，复杂度 $O(\log V)$。

注意特判 $N \ge q$ 的情况。

[$\text{Submission}$](https://atcoder.jp/contests/abc333/submissions/77547147)

---

### 题解 7：[ABC333G] Nearest Fraction 题解

- 作者：Phartial（UID 376161）
- 发布时间：2023-12-17 10:38
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/84tb4fas

首先 python 有个库叫 fractions，fractions 库里有分数类 Fraction，而 Fraction 有一个成员函数 `Fraction.limit_denominator(self, max_denominator)`，它可以找到分母 $\le\mathrm{max\_denominator}$ 的最接近 `self` 的分数。

但是直接用这玩意会炸，因为当有多个分数最接近 `self` 时，`limit_denomiator` 会找到分母更小的那一个，但本题中我们需要找值更小的那一个。

有两种解决方法：第一种是给原分数减一个 $\epsilon$，使得不可能出现多个分数最接近 `self` 的情况。第二种是直接把 `limit_denominator` 的源码拷过来然后改一改。

赞美 python。以下是第二种解决方法的代码：

```python
from decimal import Decimal
from fractions import Fraction

def limit_denominator(self, max_denominator):
  if self._denominator <= max_denominator:
    return [Fraction(self)]
  p0, q0, p1, q1 = 0, 1, 1, 0
  n, d = self._numerator, self._denominator
  while True:
    a = n//d
    q2 = q0+a*q1
    if q2 > max_denominator:
      break
    p0, q0, p1, q1 = p1, q1, p0+a*p1, q2
    n, d = d, n-a*d
  k = (max_denominator-q0)//q1
  
  r = []
  if 2*d*(q0+k*q1) <= self._denominator:
    r.append(Fraction(p1, q1))
  if 2*d*(q0+k*q1) >= self._denominator:
    r.append(Fraction(p0+k*p1, q0+k*q1))
  return r

r = input()
n = int(input())
f = Fraction(Decimal(r))
ans = min(limit_denominator(f, n))
print(ans.numerator, ans.denominator)
```

---

### 题解 8：AT_abc333_g [ABC333G] Nearest Fraction 题解

- 作者：hjqhs（UID 724988）
- 发布时间：2023-12-17 10:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wszuccjw

备注：已通过审核，修改了部分表述不清楚的地方。  
Python 有一个叫做 `Fraction.limit_denominator()` 的方法，它可以找到分母小于等于 $N$ 的近似有理数。
[link](https://docs.python.org/ja/3/library/fractions.html#fractions.Fraction.limit_denominator)。
```py
# Problem: G - Nearest Fraction
# Contest: AtCoder - Toyota Programming Contest 2023#8（AtCoder Beginner Contest 333）
# URL: https://atcoder.jp/contests/abc333/tasks/abc333_g
# Memory Limit: 1024 MB
# Time Limit: 2000 ms
# Created Time: 2023-12-17 10:46:16
# Author: hjqhs
# 
# Powered by CP Editor (https://cpeditor.org)

from fractions import Fraction
r = Fraction(input())
N = int(input())
ans = (r - Fraction("1e-100")).limit_denominator(N)
print(*ans.as_integer_ratio())
```

---

### 题解 9：AT_abc333_g 题解

- 作者：joe_zxq（UID 623577）
- 发布时间：2024-01-28 11:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2uskkl10

`python` 中有很多 `C++` 没有的功能，因此总能用更简单的代码实现同样的算法。例如，`python` 里不需要写高精度。

而这道题完美地证明了这一点。这也许是 `AtCoder` 史无前例的一次 `python` 秒杀 G 题。

这道题需要使用的 `python` 函数：

| 名称 | 返回值 |
| :----------: | :----------: |
| `limit_denominator(x)` | 分母在 $x$ 以下的最接近给定浮点数的分数的值 |
| `as_integer_ratio()` | 两个比率等于给定浮点数的整数 |

代码开头写一句 `from fractions import Fraction` 进行引用即可。

```python
from fractions import Fraction
print(*(Fraction(input())-Fraction(1e-25)).limit_denominator(Fraction(input())).as_integer_ratio())
```

---

