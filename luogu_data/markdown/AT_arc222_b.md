# AT_arc222_b [ARC222B] Circular RPS

- 难度：提高+/省选−（difficulty=4）
- 标签：分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc222_b

## 题目描述

现在举行了一场有 $a+b+c$ 名参与者的“剪刀石头布”锦标赛。这里，$a$、$b$、$c$ 是非负整数，且有 $3\leq a+b+c$。

在比赛中，所有参与者先站成一个圈。接着，每位参与者各自选择出“石头”、“剪刀”或“布”中的一种手势。

对于每位参与者，如果他出的手势能够同时击败他左边和右边的邻居所出的手势，那么他就成为一名优胜者。可能没有优胜者，也可能有两位或更多优胜者。

更正式地说，参与者会成为优胜者，当且仅当满足下列之一：

- 该参与者出了“石头”，且左邻与右邻都出了“剪刀”。
- 该参与者出了“剪刀”，且左邻与右邻都出了“布”。
- 该参与者出了“布”，且左邻与右邻都出了“石头”。

已知：

- 有 $a$ 名参与者出了“石头”。
- 有 $b$ 名参与者出了“剪刀”。
- 有 $c$ 名参与者出了“布”。

在这样的条件下，要求你求出本场比赛中最多可能出现多少名优胜者。

共有 $T$ 组测试数据，请你逐组输出答案。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每一组测试用例如下：

> $a\ b\ c$

## 输出格式

每组测试用例输出一行。

对于每组测试用例，输出本场比赛中最多可能出现的优胜者人数。

## 样例

### 样例输入 #1

```text
6
3 1 2
2 2 2
123 456 789
10 0 0
10 0 100
100 0 10
```

### 样例输出 #1

```text
2
1
578
0
9
10
```

## 提示

### 样例解释 1

说明第一组样例。假设 6 名参与者的出手顺序如下图所示。图中，“石头”用字母 A 表示，“剪刀”用字母 B 表示，“布”用字母 C 表示。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc222_b/65a936998bf4e965cfc1f5d2fc321995154678dc8696f97499ac260e9c3aa7b1.png)

在这个排列中，有 3 人出了“石头”，1 人出了“剪刀”，2 人出了“布”，与输入一致，此时本场比赛有 2 名优胜者，均为出了“布”的参与者。

### 数据范围

- $1\leq T\leq 5\times 10^5$
- $0\leq a,b,c\leq 10^9$
- $3\leq a+b+c$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_arc222_b [ARC222B] Circular RPS

- 作者：wrz_pussycat296（UID 1918972）
- 发布时间：2026-06-16 13:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kufvwnsv

## 思路

这种题，我们可以举个例子（比如说 $a=b=c$）入手。

![](https://cdn.luogu.com.cn/upload/image_hosting/hxzd8i8l.png)

我们可以发现，构造 BABABAB 这种就可以让中间所有的 A 都可以获胜。

所以在理想情况下，每两个里就有一个获胜，可实际上很难达到。但如何让答案尽可能接近呢？

我们可以先固定一个 A，一个 B，一个 C（图中被涂黑的）。在 A 和 B 之间构造 BABABA 的序列，在 B 和 C 之间构造 CBCBCB 这样的序列，在 C 和 A 之间构造 ACACAC 的。这样答案就可以达到 $(a+b+c-3)\div 2$。

然后我们可以考虑一些特殊情况。

如果一个字母的数量不小于其余两个的总和，那么对这个字母一定会有浪费。我们假设 $b\ge a+c$，此时对于 A 我们构造 BABABAB 的，所有的 A 全部利用。对于 C，构造 CBCBCBC 的，相当于利用了 $c-1$ 个 B，所以答案为 $a+c-1$。如果是别的字母的数量不小于其余两个的总和，也同理。

如果是说有一个字母没有，剩下两个字母的数量还相等，比如说 $a=0$，$b=4$，$c=4$，我们可以 BCBC 循环构造，最后每个 B 都赢了。别的字母一个字母没有，剩下两个字母的数量还相等也同理。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
long long T,a,b,c,d;
int main(){
    cin>>T;
    while(T--){
    	cin>>a>>b>>c;
    	if(a==0&&b==c)cout<<b;
    	else if(b==0&&a==c)cout<<a;
    	else if(c==0&&a==b)cout<<a;
    	else if(a>=b+c)cout<<max(d,b-1)+c;
    	else if(b>=a+c)cout<<max(d,c-1)+a;
    	else if(c>=a+b)cout<<max(d,a-1)+b;
    	else cout<<(a+b+c-3)/2;
    	cout<<'\n';
    }
}
```

[AC 记录](https://atcoder.jp/contests/arc222/submissions/76714238)

---

### 题解 2：题解：AT_arc222_b [ARC222B] Circular RPS

- 作者：piantouqu（UID 591869）
- 发布时间：2026-06-16 15:09
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/34mb6bu3

胡一下赛事的超绝糖糖做法。

设 $f(x,y)$ 为当出石头胜利的人数，出布胜利的人数分别为 $x,y$ 时，胜利最多的人数。不难发现，当 $x$ 一定时，对于 $y$，$f(x,y)$ 是凸的，并且对于 $x$，$f(x,y)$ 的最大值也是凸的。

那么我们特判掉有 0 的情况，然后直接三分就可以了，复杂度是 $O(T\log^2 V)$，勉强能过。

[code](https://atcoder.jp/contests/arc222/submissions/76724541)

---

### 题解 3：题解：AT_arc222_b [ARC222B] Circular RPS

- 作者：CommandSR（UID 844860）
- 发布时间：2026-09-01 07:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hbmotrcj

有点无聊了。

## Solution

首先考虑一般情况，先构造 $\text{BABAB\dots}$，然后构造 $\text{CBCBC\dots}$，再构造一段 $\text{ACACA\dots}$，答案是 $\frac{a+b+c-3}{2}$。

结合样例和手造数据发现有以下特殊情况：

- 有至少两个都是 $0$，答案是 $0$。
- $a=0\land b=c$，这个时候 $b,c$ 交错形成环，答案是 $b$。对称的另外两种情况同理。

## Code

```cpp
void sol() {
	cin >> a >> b >> c;
	if ((!a) + (!b) + (!c) >= 2) cout << "0\n"; 
	else if (a == 0 && b == c) cout << b << '\n';
	else if (b == 0 && a == c) cout << c << '\n';
	else if (c == 0 && a == b) cout << a << '\n';
	else if (a >= b + c) cout << max(0ll, b - 1) + c << '\n';
	else if (b >= a + c) cout << max(0ll, c - 1) + a << '\n';
	else if (c >= a + b) cout << max(0ll, a - 1) + b << '\n';
	else cout << (a + b + c - 3) / 2 << '\n';
}
```

---

### 题解 4：题解：AT_arc222_b [ARC222B] Circular RPS

- 作者：cheng2010（UID 1045879）
- 发布时间：2026-06-16 19:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mudlmwut

评价为哭了。调了 2h 赛后对拍才发现没判 $c=0,a=b$。

个人感觉严格大于 C 和 E。

先位移将 $a$ 变成最大的。

然后存在 $0$ 是简单的，先判掉。

如果 $a \ge b+c$ 是简单的，此时先将 $a$ 个 `A` 排成一圈，然后插入 `C`，最后插入 `B`。

然后考虑 $a<b+c$ 的情况，先将 `A` 放入，然后再 `A` 之间插入 `C`，中间一段用来放 `B`，就像这样：

$$
\dots CACABA \dots ABACACA \dots
$$

令 $b \leftarrow b-(a-c)$，此时 $b$ 就是剩下的 `B` 的数量。

然后考虑这样一个构造：

我们先这样：

$$
\dots CACABABABA{\color{red}{B}}CACACA \dots 
$$

其中标红的是新插入的。

然后每次从右往左选择 `C`，就像这样：

$$
\dots CA{\color{green}{C}}ABABABA{\color{red}{B}}CACA \dots 
$$

然后再插入两个 `B`：先将选中的（标绿的）`C` 删掉，然后将其替换为 `B`，然后再在红色的 `B` 的左边插入一个 `BC`，如下：

$$
\dots CACA{\color{green}{B}}ABABABA {\color{yellow}{BC}}{\color{red}{B}}CACA \dots
$$

其中绿的 `B` 是替换的，黄色的 `BC` 是新插入的，观察一下答案的变化，发现加了一。

于是就是新加入 $2$ 个 `B` 可以让答案加一。

总结一下，$a,b,c$ 都大于 $0$ 时的答案：

$$
\begin{cases}
c+b-1  & b+c \le a \\

\min(c,\lfloor \frac{b-(a-c)-1}{2} \rfloor)+a-1 & b+c>a
\end{cases}
$$

于是代码是简单的。

---

### 题解 5：题解：AT_arc222_b [ARC222B] Circular RPS

- 作者：P2441M（UID 1063026）
- 发布时间：2026-06-18 15:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qx75swc1

诡异。

设三种手势分别为 $\texttt{R},\texttt{S},\texttt{P}$。分类讨论获胜的人中有几种手势。

### $1$ 种手势

不妨设获胜的人都出 $\texttt{R}$，这些人的两边必须都出 $\texttt{S}$。

若 $n$ 为偶数且 $\texttt{R},\texttt{S}$ 各有 $\dfrac n2$ 个，则可以将 $\texttt{R},\texttt{S}$ 交替排列，答案为 $\dfrac n2$。

否则设答案为 $x$，则 $a\geq x$，而除了 $x$ 个 $\texttt{R},\texttt{S}$ 以外的人，需要多花费一个 $\texttt{S}$ 把他们包裹在两个 $\texttt{S}$ 中间，因此 $b\geq x+1$。此时答案为 $\min(a,b-1)$。

### $2$ 种手势

不妨设获胜的人都出 $\texttt{R}$ 或 $\texttt{S}$。出 $\texttt{R}$ 的人要获胜两边必须出 $\texttt{S}$，显然这些 $\texttt{S}$ 不会胜利。出 $\texttt{S}$ 的人要获胜两边必须出 $\texttt{P}$。设获胜的人中有 $x$ 个出 $\texttt{R}$，$y$ 个出 $\texttt{S}$，则

$$
\begin{cases}
a\geq x\\
b\geq x+y+1\\
c\geq y+1
\end{cases}
\Leftrightarrow
x+y\leq \min(a+c-1,b-1)
$$

构造是容易的：

$$
\texttt{S}\ \texttt{R}\ \texttt{S}\cdots\texttt{R}\ \texttt{S}\quad \texttt{P}\ \texttt{S}\ \texttt{P}\cdots\texttt{S}\ \texttt{P}
$$

这种情况答案为 $\min(a+c-1,b-1)$。注意这里要求 $a\geq 1\land b\geq 3\land c\geq 2$。

### $3$ 种手势

设获胜的人中有 $x$ 个出 $\texttt{R}$，$y$ 个出 $\texttt{S}$，$z$ 个出 $\texttt{P}$，则

$$
\begin{align*}
a&\geq x+z+1\\
b&\geq x+y+1\\
c&\geq y+z+1
\end{align*}
$$

设 $x'=x-1$，$y'=y-1$，$z'=z-1$，则相当于

$$
\begin{align*}
x'+z'&\leq a-3\\
x'+y'&\leq b-3\\
y'+z'&\leq c-3
\end{align*}
$$

其中 $x',y',z'\geq 0$。

取若干必要条件，容易得出

$$
x'+y'+z'\leq\min 
\begin{cases}
a+b-6\\
a+c-6\\
b+c-6\\
\left\lfloor\dfrac{a+b+c-9}{2}\right\rfloor
\end{cases}
$$

设这个上界为 $M$，我们证明 $x'+y'+z'$ 可以取到 $M$。

:::info[证明]

将限制转化为

$$
\begin{align*}
y'&\geq M-(a-3)\\
z'&\geq M-(b-3)\\
x'&\geq M-(c-3)
\end{align*}
$$

由于 $2M\leq (a-3)+(b-3)+(c-3)$，这三个下界之和满足

$$
3M-(a-3)-(b-3)-(c-3)\leq M
$$

所以一定存在满足 $x'+y'+z'=M$ 的分配方案。$\Box$

:::

这种情况答案为

$$
3+\min 
\begin{cases}
a+b-6\\
a+c-6\\
b+c-6\\
\left\lfloor\dfrac{a+b+c-9}{2}\right\rfloor
\end{cases}
$$

注意这里要求 $a\geq 3\land b\geq 3\land c\geq 3$。

---

直接实现即可。单个测试数据时间复杂度为 $\mathcal{O}(1)$。

:::success[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using i128 = __int128;
using ui = unsigned int;
using ull = unsigned long long;
using u128 = unsigned __int128;
using ld = long double;
using pii = pair<int, int>;

template<typename T> T lowbit(T x) { return x & -x; }
template<typename T> void chkMin(T &x, T y) { x = y < x ? y : x; }
template<typename T> void chkMax(T &x, T y) { x = x < y ? y : x; }

int tc;
ll a[3];

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> tc;
	while (tc--) {
		for (int i = 0; i < 3; ++i) cin >> a[i];
		ll sum = a[0] + a[1] + a[2], ans = 0;
		for (int i = 0; i < 3; ++i) {
			ll cur = a[i], nxt = a[(i + 1) % 3], nxt2 = a[(i + 2) % 3];
			if (~sum & 1 && cur == (sum >> 1) && nxt == (sum >> 1))
				chkMax(ans, sum >> 1);
			chkMax(ans, min(cur, nxt - 1));
			if (cur >= 1 && nxt >= 3 && nxt2 >= 2)
				chkMax(ans, min(nxt - 1, cur + nxt2 - 1));
		}
		if (min({a[0], a[1], a[2]}) >= 3) {
			ll x = a[0] - 3, y = a[1] - 3, z = a[2] - 3;
			chkMax(ans, min({x + y + z >> 1, x + y, x + z, y + z}) + 3);
		}
		cout << ans << '\n';
	}
	return 0;
}
```

:::

---

### 题解 6：题解：AT_arc222_b [ARC222B] Circular RPS

- 作者：cyq32ent（UID 435347）
- 发布时间：2026-06-16 19:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j8rjp0lw

我们可以分类讨论谁获胜了。

### 没有人获胜
只要把同一种手势都排在一起就能做到。

### 只有一种手势获胜
假如只有石头获胜，那么每个获胜的石头都需要两个剪刀邻居。假如 $c=0$，且 $a=b$，那么我们可以完美地让每个石头赢；否则，我们最多只能安排一段连续的石头和剪刀的交替，此时最多 $\min(a,b-1)$ 人赢。

### 恰好两种手势获胜
假如石头和剪刀都有人获胜，那么我们可以构造一条由获胜的石头和没获胜的剪刀交替组成的链，以及一条由获胜的剪刀和没获胜的布交替组成的链。假设石头有 $x$ 人获胜，剪刀有 $y$ 人获胜，则有 $x\leq a, x+y+z\leq b, y+1\leq c$。可得 $x+y$ 的最大值为 $\min(a+c-1,b-1)$。

### 三种手势都有人获胜
类似的，我们构造一条获胜的石头和没获胜的剪刀交替组成的链，以及一条由获胜的剪刀和没获胜的布交替组成的链，以及一条由获胜的布和没获胜的石头交替组成的链，并拼接在一起。那么我们有约束 $x+z+1\leq a,x+y+1\leq b,y+z+1\leq c$。可得最优解满足 $x+y+z=\min(\lfloor \frac{a+b+c-3}2\rfloor,a+b+c-\max(a,b,c)-3)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define c(x) D=max(D,x);
int main(){
	int t;cin>>t;while(t--){
		long long A,B,C,D=0;cin>>A>>B>>C;
		if(A==B&&!C)c(A)else c(min(A,B-1))
		if(B==C&&!A)c(B)else c(min(B,C-1))
		if(C==A&&!B)c(C)else c(min(C,A-1))
		if(A>=1&&B>=3&&C>=2)c(min(A+C-1,B-1))
		if(B>=1&&C>=3&&A>=2)c(min(B+A-1,C-1))
		if(C>=1&&A>=3&&B>=2)c(min(B+C-1,A-1))
		if(A>=3&&B>=3&&C>=3)c(min((A+B+C-3)/2,A+B+C-3-max({A,B,C})))
		cout<<D<<endl;
	}
	return 0;
}
```

---

### 题解 7：题解：AT_arc222_b [ARC222B] Circular RPS

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-08-23 19:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/24zp882f

设 A，B，C 分别为三种手势。\
发现贡献由 BAB，ACA，CBC 贡献得到。\
进一步发现，一个手势最多对上述三种中的一种产生贡献，因此我们可以构造出答案的形式：\
BABAB...BAB，ACACA...ACA，CBCBC...CBC。\
可以发现：若至少存在两种，那么我们一定可以让首尾不产生贡献，具体地，产生贡献的话挪到开头即可。\
设第一种 BA 子段有 $x$ 个，后两者同理得到 $y,z$。\
那么需要满足：
$$x+y+1\le a$$
$$x+z+1\le b$$
$$y+z+1\le c$$
产生的贡献为：$x+y+z$。\
合并得到 $2x+2y+2z+3\le a+b+c$。\
答案即为 $\frac{a+b+c-3}2$。\
特判下边界即可。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int t,a,b,c;
signed main(){
	cin>>t;
	while(t--){
		cin>>a>>b>>c;
		if(a==0&&b==c)cout<<b;
		else if(b==0&&a==c)cout<<c;
		else if(c==0&&a==b)cout<<a;
		else if(a>=b+c)cout<<max(0ll,b-1)+c;
		else if(b>=a+c)cout<<max(0ll,c-1)+a;
		else if(c>=a+b)cout<<max(0ll,a-1)+b;
		else cout<<(a+b+c-3)/2;
		cout<<'\n';
	}
}
```

---

### 题解 8：题解：AT_arc222_b [ARC222B] Circular RPS

- 作者：Comett（UID 1295777）
- 发布时间：2026-08-03 08:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/g97dvke0

# 题解：ARC222 B - Circular RPS

## 题目大意

有 $a$ 个 `A`（石头）、$b$ 个 `B`（剪刀）、$c$ 个 `C`（布）排成一个圆圈。

如果出现连续的三人组 `BAB`、`CBC` 或 `ACA`，则中间的那个人获胜。

求：在可以任意排列的情况下，**最多能有多少个获胜者**。

---

## 思路

### 1. 问题转化

一个连续三人组 `BAB` 相当于：
- 中间是 `A`，左右各一个 `B`


更一般地：
- 连续 $n$ 个 `A` 被 `B` 包围，能产生 $n$ 个获胜者，消耗 $n$ 个 `A` 和 $n+1$ 个 `B`，`CBC` 和 `ACA` 同理。

于是可以把问题抽象成三种“操作”：

| 操作 | 消耗 | 得分 |
| :---: | :---: | :---: |
| 类型 1 | $n$ 个 `A` + $(n+1)$ 个 `B` | $n$ |
| 类型 2 | $n$ 个 `B` + $(n+1)$ 个 `C` | $n$ |
| 类型 3 | $n$ 个 `C` + $(n+1)$ 个 `A` | $n$ |

同类型操作可以合并，所以每种操作最多执行一次。

---

### 2. 分类讨论

因为每种操作最多一次，所以一共有 $2^3 = 8$ 种情况（执行哪几种操作）。我们分别计算取最大值。

#### 2.1 三种操作都执行

- 先消耗 $1$ 个 `A`、$1$ 个 `B`、$1$ 个 `C` 作为启动成本
- 剩余：$x = a-1$，$y = b-1$，$z = c-1$
- 将 $x,y,z$ 排序后设 $minn \le mid \le maxn$
- 最大得分：
$$\min(minn + mid,\ \lfloor \frac{x+y+z}{2} \rfloor)$$

- $minn + mid$：最多能把最少和次少的资源配成对
- $\lfloor \frac{x+y+z}{2} \rfloor$：每得 $1$ 分需要消耗 $2$ 个字符（因为 `AB`、`BC`、`CA` 都是两个字符）

---

#### 2.2 恰好执行两种操作（以 `BAB` + `CBC` 为例）

类型 1：消耗 $n_1$ 个 `A` + $(n_1+1)$ 个 `B`，得 $n_1$ 分  
类型 2：消耗 $n_2$ 个 `B` + $(n_2+1)$ 个 `C`，得 $n_2$ 分。

可以得到：
$$\begin{cases}
n_1 \le a \\
n_1 + n_2 + 1 \le b \quad \Longrightarrow \quad n_1 + n_2 \le b - 1 \\
n_2 + 1 \le c \quad \Longrightarrow \quad n_2 \le c - 1
\end{cases}$$

最大化 $S = n_1 + n_2$，得到：
$$S = \min(b - 1,\ a + c - 1)$$

条件：$b \ge 1$ 且 $c \ge 1$。

另外两种组合另行计算即可。

---

#### 2.3 只执行一种操作（以 `BAB` 为例）

类型 1：消耗 $n$ 个 `A` + $(n+1)$ 个 `B`，得 $n$ 分。

最大得分：
$$\min(a,\ b - 1)$$

条件：$b \ge 1$。

---

#### 2.4 例外情况

当只有两种手势且数量相等时，可以形成完全交替的圆排列，使得所有同种手势都获胜。

例如 `ABABAB...AB`，所有 `A` 都获胜（因为左右都是 `B`）。

需要特殊处理：
1. $a = 0$ 且 $b = c$
1. $b = 0$ 且 $a = c$
1. $c = 0$ 且 $a = b$

此时答案直接等于那个相等的数量。

代码附注释：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

int calc_three(int a, int b, int c){
    if(a < 1 || b < 1 || c < 1) return 0;
    int x = a - 1, y = b - 1, z = c - 1;
    int mx = max({x, y, z});
    int mn = min({x, y, z});
    int mid = x + y + z - mx - mn;
    return min(mn + mid, (x + y + z) / 2);
}

// 恰好做两种：类型1 + 类型2
int calc_two(int a, int b, int c){
    if(b < 1 || c < 1) return 0;
    return min(b - 1, a + c - 1);
}

// 只做一种：类型1
int calc_one(int a, int b, int c){
    if(b < 1) return 0;
    return min(a, b - 1);
}

signed main(){
    int t;
    cin >> t;
    while(t--){
        int a, b, c;
        cin >> a >> b >> c;
        int ans = 0;
        if((a == 0 && b == c && b > 0) || (b == 0 && a == c && a > 0) || (c == 0 && a == b && a > 0)){
            ans = max({a, b, c}); //特判
        }
        ans = max(ans, calc_three(a, b, c));
        // 恰好两种（三种组合）
        ans = max(ans, calc_two(a, b, c)); // 类型1+2
        ans = max(ans, calc_two(b, c, a)); // 类型2+3
        ans = max(ans, calc_two(c, a, b)); // 类型3+1
        // 只做一种（三种类型）
        ans = max(ans, calc_one(a, b, c)); // 类型1
        ans = max(ans, calc_one(b, c, a)); // 类型2
        ans = max(ans, calc_one(c, a, b)); // 类型3
        cout << ans << '\n';
    }
    return 0;
}
```

---

### 题解 9：AT_arc222_b [ARC222B] Circular RPS 题解

- 作者：Iris_Aurora（UID 319214）
- 发布时间：2026-06-18 12:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0yhwk1aw

>有 $A+B+C$ 个人站成一个圆环，其中有 $A$ 个人出石头（$R$），$B$ 个人出剪刀（$S$），$C$ 个人出布（$P$），一个人获胜当且仅当他能同时击败相邻两人的手势。
>
>问最多的获胜人数。
>
>$1\le T\le 5\times 10^5,0\le A,B,C\le 10^9,3\le A+B+C$。

显然我们要获胜人数最多一定是形如 $SRS\cdots RSRS$ 的链，有 $x$ 个获胜的石头，$x+1$ 个剪刀。

枚举可能的胜者：

- 若只有一种人获胜，以石头为例，设有 $x$ 个，那么有 $x\le A\land x+1\le B\Rightarrow x\le \min(A,B-1)$。
- 若有两种人获胜，以石头和剪刀为例，设有 $x_R,x_S$ 个，那么 $x_R\le A\land x_R+1+x_S\le B\land  x_S+1\le C$，则 $x_R+x_S\le \min(A+C-1,B-1)$，因为要求 $x_R,x_S\ge 1$，所以要求 $A\ge 1,B\le 3,C\le 2$。
- 若有三种人获胜，设有 $x_R,x_S,x_P$ 个，那么 $x_R+x_P+1\le A\land x_R+1+x_S\le B\land x_S+1+x_P\le C$,得到 $x_R+x_S+x_P\le 3+\min(\lfloor\frac{A+B+C-9}{2}\rfloor,A+B-6,A+C-6,B+C-6)$，要求 $A,B,C\ge 3$。

然后如果只有一种人获胜还有特殊情况，如果一共只有两种人且数量相等，可以形成环。

时间复杂度 $\mathcal{O}(T)$。

```c++
#include<bits/stdc++.h>
#define FL(i,a,b) for(int i=(a);i<=(b);i++)
#define FR(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
using namespace std;

ll A,B,C,ans=0;

int main(){
	int Num;
	scanf("%d",&Num);
	while(Num--){
		scanf("%lld%lld%lld",&A,&B,&C),ans=0;
		ans=max({min(A,B-1),min(B,C-1),min(C,A-1)});
		if(!A&&B==C) ans=max(ans,B);
		if(!B&&A==C) ans=max(ans,A);
		if(!C&&A==B) ans=max(ans,A);
		if(A>=1&&B>=2&&C>=2) ans=max(ans,min(A+C-1,B-1));
		if(B>=1&&C>=2&&A>=2) ans=max(ans,min(B+A-1,C-1));
		if(C>=1&&A>=2&&B>=2) ans=max(ans,min(C+B-1,A-1));
		if(A>=3&&B>=3&&C>=3) ans=max(ans,min({(A+B+C-9)/2,A+B-6,A+C-6,B+C-6})+3);
		printf("%lld\n",ans);
	}
}
```

---

