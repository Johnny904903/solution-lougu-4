# AT_abc479_g [ABC479G] Tuning

- 难度：省选/NOI−（difficulty=6）
- 标签：数学, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc479_g

## 题目描述

给定长度为 $N$ 的整数序列 $A=(A_1,A_2,\dots,A_N)$ 和 $B=(B_1,B_2,\dots,B_N)$。  
现在考虑满足以下条件的长度为 $N$ 的**有理数**序列 $c=(c_1,c_2,\dots,c_N)$ 和 $d=(d_1,d_2,\dots,d_N)$。

- 对于所有 $1 \le i,j \le N$，都有 $(A_i+c_i)(B_j+d_j) = (A_j+c_j)(B_i+d_i)$。

求 $\displaystyle \sum_{i=1}^{N} \left( |c_i| + |d_i| \right)$ 的最小可能值。

可以证明，这个问题的答案可以用一个最简分数 $p/q$ 表示，其中分母 $q$ 是正整数，分子 $p$ 是非负整数。  
请输出 $p$ 和 $q$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N\ A_1\ A_2\ \dots\ A_N\ B_1\ B_2\ \dots\ B_N$

## 输出格式

当本题的答案可以表示为最简分数 $p/q$（分母为正整数，分子为非负整数）时，输出：

> $p\ q$

## 样例

### 样例输入 #1

```text
3
4 1 -8
3 1 -6
```

### 样例输出 #1

```text
1 4
```

### 样例输入 #2

```text
2
2 2
3 3
```

### 样例输出 #2

```text
0 1
```

### 样例输入 #3

```text
10
855263 -919070 120736 -779959 -789624 789495 -541451 139160 -406547 32421
-612084 -707431 843213 834659 -424146 549941 -799392 -553082 732456 357127
```

### 样例输出 #3

```text
635454493436 120459
```

## 提示

### 样例解释 1

例如，可以取 $c=(0,0,0),\ d=(0,-\frac{1}{4},0)$，此时有 $\sum_{i=1}^{N}\left( |c_i|+|d_i| \right) = \frac{1}{4}$。  
并且，$\sum_{i=1}^{N}\left( |c_i|+|d_i| \right)$ 无法比这个更小。

### 样例解释 2

如果答案为 $0$，应表示为 $0/1$，因此输出 `0 1`。

### 数据范围

- 所有输入值均为整数。
- $2 \le N \le 2 \times 10^5$
- $|A_i|,\ |B_i| \le 10^6$

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc479_g [ABC479G] Tuning

- 作者：snowQAQ（UID 964469）
- 发布时间：2026-10-14 08:27
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/uunai0eg

先变一下式子：
$$
\frac{(B_i+d_i)}{(A_i+c_i)}=\frac{(B_j+d_j)}{(A_j+c_j)}
$$

如果我们把 $(A_i+c_i)$ 看成横坐标，$(B_i+d_i)$ 看成纵坐标，这就相当于将一些点平移到一条正比例函数上。也就是说有一个点 $(A_i,B_i)$，要通过平移纵坐标 $c_i$ 个单位长度或平移横坐标 $d_i$ 个单位长度。

设正比例函数为直线 $y=kx$。

如果你画一条直线，会发现：
- $k>1$ 移动 $d_i$ 更优。
- $k<1$ 移动 $c_i$ 更优。
- $k=1$ 移动哪个都行。

具体看一张图片：

![](https://cdn.luogu.com.cn/upload/image_hosting/11it7ehf.webp)


红色直线是 $y=x$，蓝色直线是 $y=3x$，绿色直线是 $y=\frac{1}{3}x$。

可以直观的发现，确实是这个规律。

那么有人就要问了：我学过小学五年级数学。应该是垂线段最短啊。

那么再看一张图。

![](https://cdn.luogu.com.cn/upload/image_hosting/qz3cfq9m.webp)


如果你想要垂直，那你需要两条黄色线段加起来。很明显，这样做劣于直接使用紫色线段。

具体可以看黄色竖线和蓝线，紫线夹起来的直角三角形。

因为 $k>1$，所以黄色线段的长度大于紫色线段。紫色线段肯定更优。

那接下来就可以变式了。我们要求的就是：

就假设 $k<1$。

$c_i=\lvert kA_i-B_i\rvert$
$$
\begin{align*}
\sum_{i=1}^n c_i&=\sum_{i=1}^n\lvert kA_i-B_i\rvert\\
&=\sum_{i=1}^n A_i\left\lvert k-\frac{B_i}{A_i}\right\rvert
\end{align*}
$$
让这个值最小。

相当于求：\
$w_i=A_i$\
$x_i=\frac{B_i}{A_i}$\
$f(k)=\sum_{i=1}^n w_i\lvert k-x_i\rvert$ 最小值。

先说结论：
先按 $x_i$ 从小到大排序。\
$W=\sum w_i$\
在 $\sum w_i$ 前缀和第一次大于等于 $\frac{W}{2}$ 时最小。

:::success[证明]
设\
$pre_i=\sum_{j=1}^i w_j$，\
$suf_i=\sum_{j=i}^n w_j$。

先假设最终 $k$ 的位置 $t$ 在某个 $x_i$ 上。

如果 $t$ 向右一步，答案 $ans$ 会增加 $pre_i$。然后减少 $suf_{i+1}$。因为 $pre_i\geq \frac{W}{2}$，$suf_{i+1}\le\frac{W}{2}$，所以 $ans^*\geq ans$。

如果 $t$ 向左一步，答案 $ans$ 会减少 $pre_{i-1}$。然后增加 $suf_i$。因为 $pre_{i-1}< \frac{W}{2}$，$suf_i>\frac{W}{2}$，所以 $ans^*> ans$。

$ans^*$ 为改变后的答案。

所以 $ans$ 在 $t$ 的位置最小。
:::

改一下，证明有地方错了。

改一下，图画错了qwq。

---

### 题解 2：题解：AT_abc479_g [ABC479G] Tuning

- 作者：zhangxiaoyu008（UID 461043）
- 发布时间：2026-10-13 16:17
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/yws3op6l

最简单的一次 G and 第一次场切 G。

首先特殊处理一下把所有 $A$ 或所有 $B$ 都操作到 $0$ 的情况。

以后的说明中假设 $A$ 和 $B$ 都没有全部操作到 $0$。

容易发现原题等价于把 $A$ 操作到 $S_1, S_2, \cdots, S_n$，把 $B$ 操作到 $kS_1, kS_2, \cdots, kS_n \ (k \neq 0)$。

这里再考虑一下边界，如果某个 $S_i = 0$ 是否还是成立呢？

答案是肯定的。

:::info[证明]
根据题目中的 $(A_i + c_i)(B_j + d_j) = (A_j + c_j)(B_i + d_i)$，如果 $A_i + c_i$ 为 $0$，那我们令 $j$ 为任意一个使 $A_j + c_j \neq 0$ 的值，就可以得到 $B_i + d_i$ 也为 $0$。
:::

我们重新整理一下题目的式子，$\displaystyle\sum_{i = 1}^n (|S_i - A_i| + |kS_i - B_i|)$。

根据你初一所学，如果 $|k| \ge 1$，那么都取后面的零点，否则，都取前面的零点（实现上，我们不需要根据 $|k|$ 分类讨论，因为只要求最小值。）

如果都取前面的零点，即令所有 $S_i = A_i$，则式子变为 $\displaystyle\sum_{i = 1}^n |kA_i - B_i|$。

我们把 $k$ 当做自变量，那么根据你初一所学，使这个函数取得最小值的 $k$ 一定是 $\displaystyle\frac{B_i}{A_i}$ 的形式（没有意义的不用管，因为没有意义的一定为定值）。

如果都取后面的零点，即令所有 $S_i = \displaystyle\frac{B_i}{k}$，则式子变为 $\displaystyle\sum_{i = 1}^n |\frac{B_i}{k} - A_i|$。

我们把 $\displaystyle\frac{1}{k}$ 当做自变量，那么根据你初一所学，使这个函数取得最小值的 $\displaystyle\frac{1}{k}$ 一定是 $\displaystyle\frac{A_i}{B_i}$ 的形式（没有意义的不用管，因为没有意义的一定为定值），换句话说，就是 $k$ 一定是 $\displaystyle\frac{B_i}{A_i}$ 的形式（此处可能会把没有意义变为有意义的，因为求的最小值，所以不影响；但也有可能将有意义的变为没有意义，此时 $A_i = 0$，$\displaystyle\frac{1}{k} = 0$，显然不行，因为 $k$ 是不为 $0$ 的实数）。

我们发现以上两种情况的 $k$ 都是 $\displaystyle\frac{B_i}{A_i}$ 的形式，并且发现 $\displaystyle\sum_{i = 1}^n |\frac{B_i}{k} - A_i| = \frac{\sum_{i = 1}^n |kA_i - B_i|}{|k|}$，所以我们把所有的（有意义的）$\displaystyle\frac{B_i}{A_i}$ 拿出来排序，从小到大扫一遍，就可以维护出 $k$ 取当前值时，$\displaystyle\sum_{i = 1}^n |kA_i - B_i|$ 的所有绝对值展开出来的 $k$ 前面的系数和常数项。

:::info[赛时代码（加了注释，方便大家看懂）]{open}
```cpp
typedef long long ll;
const int N = 200010;
const ll inf = 1e15;
int n, a[N], b[N], p[N], tot;
ll s, c;
struct Frac{
	ll p, q;
	bool operator< (const Frac &W)const{
		return (__int128)p * W.q < (__int128)q * W.p;
	}
}res;
int main()
{
	read(n);
	for(int i = 1; i <= n; i ++) read(a[i]), s += abs(a[i]);
	for(int i = 1; i <= n; i ++) {
		read(b[i]);
		if(a[i] < 0) a[i] = -a[i], b[i] = -b[i]; // 把所有 A_i 变成非负的，方便后续考虑
		c += abs(b[i]);
	}
	res = {min(s, c), 1}, s = c = 0; // 特殊处理所有 A 或所有 B 操作到 0 的情况
	for(int i = 1; i <= n; i ++) {
		if(!a[i]) s += abs(b[i]); // 若 A_i = 0，则值恒为 |B_i|
		else {
			p[tot ++] = i;
			s += b[i], c -= a[i]; // 否则因为 k 从 -inf 开始考虑，A_i > 0，所以展开绝对值应为 B_i - kA_i
		}
	}
	sort(p, p + tot, [&](int x, int y) {
		return (ll)b[x] * a[y] < (ll)b[y] * a[x];
	});
	for(int i = 0; i < tot; i ++) {
		res = min(res, (Frac){b[p[i]] * c + a[p[i]] * s, a[p[i]]}); // 都取前面的零点 c * (B / A) + s = (cB + sA) / A
		res = min(res, (Frac){b[p[i]] * c + a[p[i]] * s, abs(b[p[i]])}); // 都取前面的后面的零点 (c * (B / A) + s) / abs(B / A) = (cB + sA) / abs(B)
		s -= b[p[i]] << 1, c += a[p[i]] << 1; // 后面展开绝对值应为 kA_i - B_i
	}
	printf("%lld %lld\n", res.p / __gcd(res.p, res.q), res.q / __gcd(res.p, res.q));
	return 0;
}
```
:::

---

### 题解 3：题解：AT_abc479_g [ABC479G] Tuning

- 作者：Zjh6666（UID 740966）
- 发布时间：2026-11-10 22:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q8k97lqt

神秘分讨题。

首先发现题目中的式子很奇怪，于是考虑转化，将 $i,j$ 写到两边。

于是就变成了 $\frac{a_i+c_i}{b_i+d_i}=\frac{a_j+c_j}{b_j+d_j}$。

可以发现，其实就是让 $a,b$ 成比例。

考虑数形结合，其实也就是把 $(a_i,b_i)$ 这个点平移到 $y=kx$ 这条斜线上。

![image-11.png](https://cdn.luogu.com.cn/upload/image_hosting/41aorkai.webp)

考虑点 $(a,b)$，可以发现当 $|k|\ge 1$ 时一定是横向平移，因为如果先横向再竖向那么竖向的长度一定大于继续横向，其实也就青色竖线的长度一定大于橙色横线。

当 $|k|<1$ 时，同理，也就是一定竖向平移，因为紫色横线一定比绿色竖线长。横向一定不优。

然后我们就可以分成两种情况考虑了。

1. 当 $|k|\ge1$ 时，一定横向，也就是 $d_i=0$。

    那么原式就转化为 $a_i+c_i=kb_i$，$c_i=|kb_i-a_i|$。

    考虑将 $k$ 的系数变成 $1$，变成 $c_i=b_i|k-\frac{a_i}{b_i}|$。

    容易发现这就变成了一个经典的[模型](https://www.luogu.com.cn/problem/P10452)，直接取 $k$ 等于 $\frac{a_i}{b_i}$ 的中位数即可。

2. 当 $|k|<1$ 时，一定竖向，也就是 $c_i=0$。

    那么原式就转化为 $a_i=kb_i+kd_i$，$d_i=|\frac{a_i-kb_i}{k}|=|\frac{a_i}{k}-b_i|$。

    同样将 $k$ 的系数变为 $1$，得到 $d_i=a_i|\frac{1}{k}-\frac{b_i}{a_i}|$。

    同理，$\frac{1}{k}$ 取中位数即可。

还得特判一下 $a,b$ 全为 $0$ 的情况。

---

### 题解 4：题解：AT_abc479_g [ABC479G] Tuning

- 作者：xieqq（UID 1850255）
- 发布时间：2026-11-07 14:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5vlby83z

VP 的时候犯唐推式子推错了，喜提 12 AC，41 WA，特地写一篇题解巩固一下。

题目不多赘述，直接进入正题，首先原题目中下标 $i$，$j$ 在等式的两边，不好处理，考虑变形。

$(A_i + c_i)(B_j + d_j) = (A_j + c_j)(B_i + d_i)$ 等价于所有点 $(X_i,Y_i)=(A_i+c_i,B_i+d_i)$ 共线。非垂线情形下可写成 $\frac{B_i+d_i}{A_i+c_i}=k\in\mathbb Q$，即 $Y_i=kX_i$ 对 $\forall i$ 成立；垂线情形会在下文交换 $A,B$ 后覆盖。

不妨看成一次函数令 $X_i = A_i + c_i, Y_i = B_i + d_i$ 那么就有 $Y_i = kX_i$ 考虑将贡献变形 $f(X) = |c_i| + |d_i| = |X_i - A_i| + |Y_i - B_i| = |X_i - A_i| + |kX_i - B_i|$，这是一个绝对值一次函数，那么在 $X_i = A_i$ 或者 $X_i = \frac{B_i}{k}$ 时取最小值，因为 $k$ 在分母上我们分类讨论。

当 $|k| \le 1$ 时，$X_i = A_i$ 时，$f(X) = |kA_i - B_i|$ 当 $X_i = \frac{B_i}{k}$ 时 $f(X) = |\frac{B_i}{k} - A_i| = \frac{|kA_i - B_i|}{|k|} \ge |kA_i - B_i|$ 所以此时最小是 $|kA_i - B_i|$。  

当 $|k| \ge 1$ 时，对称的此时的最小值是 $\frac{|kA_i - B_i|}{|k|}$。

两种情况统一一下，此时的最小值是 $|kA_i - B_i| \times \min(1, \frac{1}{|k|})$。

再观察一下，发现 $|k| \ge 1$ 时，原式等价于将 $A, B$ 的位置互换，就是 $|kB_i - A_i|$ 这样两种情况等式的形式就统一了。注意这只是把两种情况分别化成 $F_A,F_B$ 形式，最终要两边分别求最小值后取较小值。

先看交换前的一种：令 $F_A(k) = \sum_i|kA_i - B_i|$。当 $A_i \neq 0$ 时，$F_A(k) = \sum_i |A_i| \times |k - \frac{B_i}{A_i}|$；$A_i=0$ 的项为常数 $|B_i|$，单独累加。将 $\frac{B_i}{A_i}$ 当作数轴上的点，那么就是一个选取一个点使得所有的点到该点的距离最小，没有前面的系数就是中位数，带了系数的话跑加权中位数即可。另一种完全对称，令 $F_B(t)=\sum_i|tB_i-A_i|$，$B_i=0$ 的项单独累加，同样跑加权中位数；最终答案为 $\min(\min_k F_A(k),\min_t F_B(t))$。具体做法不再赘述，时间复杂度 $\mathcal{O}(n\log n)$ 瓶颈在排序。

---

### 题解 5：题解：AT_abc479_g [ABC479G] Tuning

- 作者：jokersen（UID 1602807）
- 发布时间：2026-11-02 19:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l89699y3

$$
(A_i+c_i)(B_j+d_j)=(A_j+c_j)(B_i+d_i)\\[5pt]
\lrArr \frac{A_i+c_i}{B_i+d_i}=\frac{A_j+c_j}{B_j+d_j}
$$

设 $\dfrac{A_i+c_i}{B_i+d_i}=k\lrArr kd_i-c_i=A_i-kB_i$。

讨论下 $|k|$ 与 $1$ 的大小关系：

- $|k|\ge1$，$|c|+|d|\ge\dfrac{|c|}{|k|}+|d|\ge \dfrac{|c-dk|}{|k|}$。

- $|k|<1$，$|c|+|d|\ge|c|+|k||d|\ge|c-dk|$。

可以分别在 $c=0,d=0$ 时取等。

问题变为求 $\displaystyle\sum_{i}|A_i-kB_i|$ 和 $\displaystyle\sum_{i}|\frac{A_i}{k}-B_i|$ 的最小值。

分别变为 $|B_i||\dfrac{A_i}{B_i}-k|,|A_i||\dfrac{1}{k}-\dfrac{B_i}{A_i}|$，两者是同理的，只需考虑一种。

考虑 $|B_i||\dfrac{A_i}{B_i}-k|$，相当于数轴上存在 $|B_i|$ 个位置为 $\dfrac{A_i}{B_i}$ 的点，确定一个位置使得距离所有点距离和最小。

最优位置是权值为 $|B_i|$ 的加权中位数，即按 $|B_i|$ 排序后第一个满足 $\displaystyle2\sum_{j=1}^i|B_j|\ge\sum_{j=1}^n|B_j|$ 的 $\dfrac{A_i}{B_i}$。

```cpp
#include<bits/stdc++.h>
using namespace std;using ll=long long;
bool cmp(ll x,ll y,ll p,ll q){return y&&q?((__int128)x*q-(__int128)y*p)*y*q<0:q;}
int n;array<int,2>a[200005];pair<ll,int>work(){
	ll A=0,B=1,S=0,G;for(int i=1;i<=n;S+=abs(a[i++][1]));
	sort(a+1,a+n+1,[](auto x,auto y){return cmp(x[0],x[1],y[0],y[1]);});
	for(int i=1;S>0&&i<=n;(S-=abs(a[i][1])*2)<=0?A=a[i][0],B=a[i][1]:0,i++);S=0;
	for(int i=1;i<=n;i++) S+=abs(a[i][0]*B-a[i][1]*A);G=gcd(S,B=abs(B));return {S/G,B/G};
}
int main(){
	for(int i=scanf("%d",&n);i<=n;scanf("%d",&a[i++][0]));
	for(int i=1;i<=n;scanf("%d",&a[i++][1]));auto [p1,q1]=work();
	for(int i=1;i<=n;swap(a[i][0],a[i][1]),i++);auto [p2,q2]=work();
	cmp(p2,q2,p1,q1)?p1=p2,q1=q2:0,printf("%lld %d",p1,q1);
	return 0;
}
```

---

### 题解 6：题解：AT_abc479_g [ABC479G] Tuning

- 作者：FantasySegmentTree（UID 766025）
- 发布时间：2026-11-02 19:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qy9firxs

解析几何（数学线性规划？）典题。

首先可以令 $p_i=A_i+c_i,q_i=B_i+d_i$，则 $p_iq_j=p_jq_i$。原题等价于求 $|p_i-A_i|+|q_i-B_i|$ 的最小值，不妨设 $k-\dfrac{q_i}{p_i}(1 \leq i \leq n)$，那么原题要求的就是也就是点 $(A_i,B_i)$ 到直线 $y=kx$ 上点的最小曼哈顿距离。

![](https://cdn.luogu.com.cn/upload/image_hosting/i86sgssc.webp)

我们知道与某一个点的曼哈顿距离相等的点在一个斜向正方形上，如图。当 $|k|>1$ 时，横向的值更小，因此取横向值；当 $|k|<1$ 时，纵向值更小，因此取纵向值。

我们可以来推一下这题的式子。对于点 $(A_i,B_i)$，其到直线 $y=kx$ 的距离为 $\min\left(\left|kA_i-B_i\right|,\left|A_i-\dfrac{B_i}{k}\right|\right)=\left|kA_i-B_i\right|\cdot\min\left(1, \dfrac{1}{k}\right)$。

也就是说，可以将 $\min\left(1, \dfrac{1}{k}\right)$ 这一项提出来，前面就变成了 $\displaystyle\sum_{i=1}^n \left|kA_i-B_i\right|$，这就是典题了。可以考虑先将 $A_i$ 统一为正数，然后按照 $\dfrac{B_i}{A_i}$ 排序后依次求每个断点的值即可。

需要注意由于输出是分数，要将答案用分数进行存储。

下面是代码，有英文注释。

```
#include <bits/stdc++.h>
#define N 200005
using namespace std;

const __int128 inf = (__int128)100000000000000000000000000000;

typedef long long ll;

ll n, a[N], b[N], cnt;

__int128 SA[N], SB[N];

struct frac {
	__int128 num, div;
	bool operator < (const frac r) { return num * r.div < div * r.num; }
	frac operator + (const frac r) { return (frac) {num * r.div + div * r.num, div * r.div}; }
	frac operator - (const frac r) { return (frac) {num * r.div - div * r.num, div * r.div}; }
	frac operator * (const frac r) { 
		__int128 xx = num * r.num, yy = div * r.div, g = __gcd(xx, yy);
		xx /= g, yy /= g;
		return (frac) {num * r.num, div * r.div};
	}
	bool operator == (const frac r) { return num * r.div == div * r.num; }
}p[N]; // class of frac

__int128 _gcd(__int128 x, __int128 y) {
	if(y == 0) return x;
	return _gcd(y, x % y);
}

void f(frac &x) {
	__int128 trr = _gcd(x.num, x.div);
	x.num /= trr, x.div /= trr;
}

__int128 _abs(__int128 x) {
	if(x < 0) return -x;
	return x;
}



int main() { 
//	freopen("test.in", "r", stdin);
//	freopen("wa.out", "w", stdout);
	cin >> n;
	for(ll i = 1; i <= n; i++) cin >> a[i];
	frac tot = {0, 1};
	for(ll i = 1; i <= n; i++) {
		cin >> b[i];
		if(a[i] == 0) {
			tot.num += _abs(b[i]);
			continue;
		}
		cnt++;
		p[cnt].num = b[i], p[cnt].div = a[i];
		if(p[cnt].div < 0) p[cnt].div = -p[cnt].div, p[cnt].num = -p[cnt].num;
	}
	sort(p + 1, p + cnt + 1);
	for(ll i = 1; i <= cnt; i++) SA[i] = SA[i - 1] + p[i].div;
	for(ll i = 1; i <= cnt; i++) SB[i] = SB[i - 1] + p[i].num;
	frac ans = {inf, 1};
	for(ll pos = 1; pos <= cnt; pos++) {
		frac anss = {0, 1};
		anss = anss + (frac) {p[pos].num * SA[pos] - p[pos].div * SB[pos], p[pos].div}; // negative
		f(anss); // num / gcd, div / gcd
		anss = anss + (frac) {p[pos].div * (SB[cnt] - SB[pos]) - p[pos].num * (SA[cnt] - SA[pos]), p[pos].div}; // positive
		f(anss);
		anss = anss + tot; // A=0
		f(anss);
		if((frac){1, 1} < p[pos] || p[pos] < (frac){-1, 1}) anss = anss * (frac){_abs(p[pos].div), _abs(p[pos].num)}; // min(1,1 / k)
		f(anss);
		if(anss < ans) ans = anss;
	}
	if(ans == (frac){inf, 1}) ans = {0, 1}; // All Zero
	else { // the case k = inf
		frac anst =  {SA[cnt], 1};
		if(anst < ans) ans = anst;
	}
	cout << (ll)ans.num << " " << (ll)ans.div;
}
```

---

### 题解 7：题解：AT_abc479_g [ABC479G] Tuning

- 作者：shenshi2011（UID 1418132）
- 发布时间：2026-10-18 10:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/boisz8mj

~~好一个数学题。~~

题目说 $ (A_i+c_i)(B_j+d_j)=(A_j+c_j)(B_i+d_i) $ 对于任意 $i,j$ 成立，考虑分离参数，把与 $i$ 有关和与 $j$ 有关的分开，那就是除法，得到 $\frac{A_i+C_i}{B_i+D_i} = \frac{A_j+C_j}{B_j+D_j}$，这很显然等价于 $\frac{A_i+C_i}{B_i+D_i}$ 是确定的常数。

设 $\frac{A_i+C_i}{B_i+D_i} = \frac{p}{q}$，则

$$ pD_i = qA_i +qC_i - pB_i $$

故

$$ |C_i| +|D_i| = |D_i| +|\frac{qA_i +qC_i - pB_i}{p}| = \frac{1}{|p|}(|p||C_i| +|q||A_i+C_i-\frac{p}{q}B_i|)$$

此时把 $C_i$ 看作主元，根据中位数定理，要进行以下分类讨论。

这里只讨论 $|p| \geq |q|$ 的情况，另一种情况同理，~~读者自证不难~~。

当 $|p| \geq |q|$ 时，这一坨东西的中位数为 $0$，也就是让系数大的那一坨变成 $0$，此时有 $|C_i| +|D_i| = |\frac{q}{p}A_i-B_i|$。

故

$$ \sum_{i=1}^{n}{|C_i| +|D_i|} = \sum_{i=1}^{n}{|\frac{q}{p}A_i-B_i|} = \sum_{i=1}^{n}{|A_i||\frac{q}{p}-\frac{B_i}{A_i}|}$$

再次根据中位数定理，让 $\frac{q}{p}$ 为这 $|A_i|$ 个 $\frac{B_i}{A_i}$ 的中位数即可，求出最值。

这里注意一个细节，就是 $|A_i|$ 可能是 $0$。这个时候直接跳过就可以了，对求值没有影响。

另一半是同理可得的。

但是有一个问题，就是我们在讨论的时候是有范围限定的，比如 $|p| \geq |q|$，但如果这个时候算出来最优的解不在这个范围内呢？

我们知道，一坨绝对值函数求和，图像应该是可能出现平台的单谷函数，如果求出的最值点不在定义域内，那么取端点处，也就是 $-1,1$ 一定能得到定义域内的最小值。

如果对于两种情况都求出了定义域内最小值，取最小值一定是全局最小值。原因是我们第一步讨论就交代了一个事实，在 $|p| \geq |q|$ 范围内的 $\frac{p}{q}$ ，带入这个范围内的表达式一定比带入另一个范围内的表达式优秀。如果算出来的解在自己定义域外，一定在另一个定义域内，那这个值一定不优秀于另一个定义域内的最小值，所以是正确的。

AC Code：
```cpp
#include <bits/stdc++.h>
#define SZ(x) ((int)(x).size())
#define fi first
#define se second
#define all(x) (x).begin(),(x).end()
#define pb push_back
#define mk make_pair
#define rep(i,l,r) for(int i = (l);i <= (r);i++)
#define per(i,l,r) for(int i = (r);i >= (l);i--)
#define Mod(x) ((x) % P)
#define ModE(x) ((x) %= P)
#define FastIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
using namespace std;
using large = __int128;
using ll = long long;
using db = double;
using uint = unsigned int;
using ull = unsigned long long;
using PII = pair<int,int>;
using PLL = pair<ll,ll>;
static mt19937 mrand(random_device{}());
constexpr int infI = 1 << 30;
constexpr ll infL = 1ll << 60;
constexpr db eps = 1e-10;

const int N = 2e5 + 10;

int n;

ll a[N],b[N];

struct Frac{
    ll p,q;
    void normalise(){
        if(q < 0){
            p = -p,q = -q;
        }
        ll x = __gcd(p,q);
        p /= x,q /= x;
    }
    bool operator < (const Frac& x) const {
        __int128 p1 = p, q1 = q;
        __int128 p2 = x.p, q2 = x.q;
        if (q1 < 0) { p1 = -p1; q1 = -q1; }
        if (q2 < 0) { p2 = -p2; q2 = -q2; }
        return p1 * q2 < p2 * q1;
    }

    Frac(){}

    Frac(ll _p,ll _q){
        p = _p,q = _q;
    }
};

vector<pair<Frac,ll>> vec;

int main(){
    scanf("%d",&n);
    rep(i,1,n) scanf("%lld",&a[i]);
    rep(i,1,n) scanf("%lld",&b[i]);
    //|p|>=|q|时
    ll sumA = 0;
    rep(i,1,n) {
        if(a[i] == 0){
            continue;
        }else{
            vec.pb(mk(Frac(b[i],a[i]),llabs(a[i])));
            sumA += llabs(a[i]);
        }
    }
    sort(all(vec));
    ll tmp = 0;
    Frac res1 = {1,1};
    rep(i,0,SZ(vec) - 1){
        tmp += vec[i].se;
        if(tmp * 2 >= sumA) {
            res1 = vec[i].fi;
            break;
        }
    }
    res1.normalise(); 
    ll sum1 = 0;
    rep(i,1,n) {
        sum1 += llabs(res1.p * a[i] - res1.q * b[i]);
    }
    Frac val1 = {sum1,llabs(res1.q)};
    val1.normalise();
    //|p|<=|q|
    vec.clear();
    ll sumB = 0;
    rep(i,1,n) {
        if(b[i] == 0) continue;
        else{
            vec.pb(mk(Frac(a[i],b[i]),llabs(b[i])));
            sumB += llabs(b[i]);
        }
    }
    sort(all(vec));
    tmp = 0;
    Frac res2 = {1,1};
    rep(i,0,SZ(vec) - 1){
        tmp += vec[i].se;
        if(tmp * 2 >= sumB) {
            res2 = vec[i].fi;
            break;
        }
    }
    res2.normalise();
    ll sum2 = 0;
    rep(i,1,n) {
        sum2 += llabs(res2.q * a[i] - res2.p * b[i]);
    }
    Frac val2 = {sum2,llabs(res2.q)};
    val2.normalise();
    ll sum3 = 0,sum4 = 0;
    rep(i,1,n) sum3 += llabs(a[i] - b[i]);
    rep(i,1,n) sum4 += llabs(a[i] + b[i]);
    Frac res = min({val1,val2,{sum3,1},{sum4,1}});
    printf("%lld %lld",res.p,res.q);
    return 0;
}
```

---

### 题解 8：abc479g

- 作者：wmy18929355137（UID 723036）
- 发布时间：2026-10-11 23:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8buugj3u

第一次切 G 题，发个题解炫耀一下（）

前置知识：初中数学。
## 题意：
给你两个整数数列 $A=(A_1,A_2,\dots,A_N)$ 和 $B=(B_1,B_2,\dots,B_N)$。

对所有满足对任意的 $1 \le i,j \le N$ 均有 $(A_i+c_i)(B_j+d_j)=(A_j+c_j)(B_i+d_i)$ 成立的两个 **有理数数列** $c=(c_1,c_2,\dots,c_N)$ 和 $d=(d_1,d_2,\dots,d_N)$，请你求出 

$$\displaystyle \sum_{i=1}^{N} \left ( |c_i|+|d_i| \right )$$

的最小可能值。

请你输出最小值化为最简分数后的分子与分母。

---

很明显可以将条件化为 $\displaystyle\frac{A_i+c_i}{B_i+d_i}=k$，其中 $i \in [1,n]$，且 $k$ 为一个常数。

将分母乘到等号右边，然后将未知量扔到等号左边，已知量都扔到右边，有：

$$kd_i-c_i=A_i-kB_i$$

容易看出这是一个类似于一次函数的式子，于是下面对 $|k|$ 的大小分类讨论。

1. $|k| \leq 1$，要让 $|c_i| + |d_i|$ 最小，肯定是让 $c_i$ 承担所有，此时 $\displaystyle \sum_{i=1}^{N} \left ( |c_i|+|d_i| \right )\geq \displaystyle \sum_{i=1}^{N} |A_i-kB_i|$。
2. $|k| > 1$，要让 $|c_i| + |d_i|$ 最小，肯定是让 $kd_i$ 承担所有，此时 $\displaystyle \sum_{i=1}^{N} \left ( |c_i|+|d_i| \right )\geq \displaystyle \sum_{i=1}^{N} \left|\frac{A_i-kB_i}{k}\right|=\sum_{i=1}^{N} \left|\frac{1}{k}A_i-B_i\right|$。

发现我们现在只用解决一个子问题：求出
$$f(a)=\displaystyle \sum_{i=1}^{N} \left|ax_i-y_i\right|$$ 在 $[-1,1]$ 上的最小值。注意到当 $x_i \neq 0$ 时有：

$$\displaystyle \sum_{i=1}^{N} \left|ax_i-y_i\right|=\sum_{i=1}^{N} x_i\left|a-\frac{y_i}{x_i}\right|$$ 

观察一下上面的式子，一堆带权绝对值相加，这不就初联典中典题目？

于是有个显然的结论就是 $f$ 是下凸的，当 $a$ 取到加权中位数时最小，然后判断一下这个中位数是否在 $[-1,1]$ 里，如果在就直接算，如果不在就取最近的一个边界即可。

把子问题解决完后，按照上面两种情况算完取个 min 就行了。

---

### 题解 9：AtCoder Beginner Contest 479 G - Tuning 题解

- 作者：MZMTab（UID 1046687）
- 发布时间：2026-10-12 08:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y62ollns

~~这个题怎么感觉不怎么是题，还是我的做法太小众猎奇了~~。

文中的 $a_i,b_i$ 即题中的 $A_i,B_i$。

当 $(a_i+c_i) \neq 0$ 时，对式子变形：

$$
\begin{align*}
(a_i+c_i)(b_j+d_j)&=(a_j+c_j)(b_i+d_i)\\
\frac{b_i+d_i}{a_i+c_i}&=\frac{b_j+d_j}{a_j+a_j}
\end{align*}
$$

即对于所有的 $i$，$\frac{b_i+d_i}{a_i+c_i}$ 均相等。不妨令

$$
k= \frac{b_i+d_i}{a_i+c_i}
$$

可以发现与点斜式 $y-y_0=k(x-x_0)$ 相同。将 $c_i$ 视为横坐标，$d_i$ 视为纵坐标。即可得 $d_i-(-b_i)=k[c_i -(-a_i)]$。

可以看作是平面上有 $n$ 点 $(-a_i,-b_i)$，过每一点引斜率为 $k$ 的直线。最小化直线上 $\lvert x \rvert+\lvert y \rvert$，即 $\lvert c_i \rvert +\lvert d_i \rvert$ 的最小值。

只要有一个 $c_i +a_i \neq 0$ 即可用上面的证明得到 $d_i-(-b_i)=k[c_i -(-a_i)]$。如果所有的 $c_i+a_i=0$ 可以发现 $d_i$ 可以取任意值，故答案为 $\sum _{i=1}^n \lvert a_i \rvert$。

由经典结论最小化直线上的 $\lvert x \rvert + \lvert y \rvert$ 即到原点的曼哈顿距离，必然在直线与 $x$ 轴或 $y$ 轴的交点处取得最小值。也取最小值时就是说 $c_i=0$ 或 $d_i=0$。

:::info[证明该结论]

不妨将直线写为 $ax+by+c=0$。

故 $\lvert ax+by\rvert =\lvert c \rvert$。由 $\lvert x\rvert +\lvert y \rvert \ge \lvert x+y \rvert$，可得 $\lvert a \rvert \lvert x \rvert + \lvert b \rvert \lvert y \rvert \ge \lvert c \rvert$。再放缩，令 $M=\max (\lvert a\lvert,\lvert b \rvert)$，则有

$$
\begin{align*}
M (\lvert x \rvert + \lvert y\rvert) &\ge \lvert c \rvert \\
\lvert x \rvert + \lvert y \rvert & \ge \frac{ \lvert c \rvert }{M}
\end{align*}
$$

检验一下下界可达：

令 $x=0$，$y_0=-\frac{c}{b}$，$\lvert y_0\rvert= \frac{\lvert c\rvert}{\lvert b \rvert }$；令 $y=0$，$x_0=-\frac{c}{a}$，$\lvert x_0\rvert= \frac{\lvert c\rvert}{\lvert a \rvert }$。

然后我们发现，

$$
\min (\lvert x_0 \rvert,\lvert y_0 \rvert) = \frac{\lvert c \rvert}{\max (\lvert a\rvert ,\lvert b\rvert )}
$$

恰为下界。$\square$

:::

令 $c_i=0$，得 $d_i= a_ik-b_i$；令 $d_i=0$，得 $c_i=\frac{b_i}{k}-a_i$。故最终答案关于 $k$ 的函数为

$$
f(k)=\sum _{i=1} ^n \min \left(\left\lvert a_ik-b_i\right\rvert, \left\lvert\frac{b_i}{k}-a_i\right\rvert\right)
$$

令 $f_i(k)=\min(a_ik-b_i,\frac{b_i}{k}-a_i)$。故

$$
\begin{align*}
f_i(k)&=\min \left(\left\lvert a_ik-b_i\right\rvert, \left\lvert\frac{b_i}{k}-a_i\right\rvert\right)\\
&= \left\lvert\frac{b_i}{k}-a_i\right\rvert\min(1,\lvert k\rvert)\\
&= \begin{cases}
\lvert a_ik-b_i \rvert , -1 \le k \le 1 \land k \neq 0\\
\left\lvert\frac{b_i}{k}-a_i\right\rvert , k \lt -1 \lor k \gt 1 
\end{cases}
\end{align*}
$$

函数 $y=\frac{b}{x}-a$ 和 $y=ax-b$ 的零点（如果存在）均为 $\frac{b}{a}$。也就是说上个函数有至多四段，$(-\infty,-1)$ 和 $(1,\infty)$ 上为双曲线的绝对值；$(-1,1)$ 上为一次函数的一部分，存在四个不可导点 $0,-1,1,\frac{b_i}{a_i}$，仅有 $0$ 一个可去间断点。由于 $\lim \limits_{k \to 0}f_i(k)= \lvert b_i \rvert$，故 $\lim \limits_{k \to 0} f(k)= \sum \limits_{i=1}^n \lvert b_i\rvert$，显然当 $b_i+d_i$ 均等于 $0$ 时可以取到。不妨补充定义 $f_i(0) = \lvert a_i \rvert$，即上述解析式去掉 $k \neq 0$。

我们可以分三段 $(-\infty,-1),[-1,1],(1,\infty)$ 求分别求最值。在第一、三段内均为双曲线 $\frac{A}{x}+B$，而在第二段内均为一次函数 $y=Ax+B$。在范围内二者均单调，求 $f(x)$ 的每个不可导点的函数值即可。由于 $\lim \limits_{k \to \infty}f(x)= \sum \limits_{i=1}^n \lvert a_i\rvert$，单独考虑。直接求复杂度 $\mathcal O (n^2)$。

先放个暴力的 python 代码：

```python
from fractions import Fraction

n=int(input())
a=list(map(int,input().split(' ')))
b=list(map(int,input().split(' ')))


ans=Fraction(100000000000000)

for i in range(n):
    k=Fraction(b[i],a[i])
    res=Fraction(0)
    for i in range(n):
        res+=min(abs(a[i]*k-b[i]),abs(b[i]/k-a[i]))
    ans=min(ans,res)

print(ans.numerator,ans.denominator)
```

上述做法的瓶颈在于求每个函数值，由于 $f_i(k)$ 至多分为四段，$f(k)$ 总共为 $\mathcal O(n)$ 段，每段内部都是简单的双曲线或者一次函数，跨过间断点时变化时容易处理的，三次分别求出 $(-\infty,-1),(-1,1),(1,\infty)$ 三段的最小值即可。

~~由于中间不小心推错了以为代码写错了到处打补丁，一个不小心写成屎山了，代码仅供参考~~。

:::info[code]

```cpp
#include <bits/stdc++.h>
#include <atcoder/all>
using namespace std;
using ll=long long;
using ull=unsigned long long;
using pii=pair<int,int>;
template<typename tp> inline void cmin(tp &a,tp b){(b<a)&&(a=b);}
template<typename tp> inline void cmax(tp &a,tp b){(b>a)&&(a=b);}
template<typename tp> inline tp pmin(tp a,tp b){return a<b?a:b;}
template<typename tp> inline tp pmax(tp a,tp b){return a>b?a:b;}
template<typename tp,typename...args> inline tp pmin(tp a,args...x){return pmin(a,pmin(x...));}
template<typename tp,typename...args> inline tp pmax(tp a,args...x){return pmax(a,pmax(x...));}
template<typename... args> inline void debug(const char *f,args...x){fprintf(stderr,f,x...);}
template<typename tp> inline void read(tp &x){
    x=0;char ch=getchar();
    while(ch<'0'||ch>'9') ch=getchar();
    while (ch>='0'&&ch<='9'){x=x*10+(ch^48);ch=getchar();}
}
template<typename tp> inline void write(tp x, char ed=' '){
    static char stk[30];
    int top=0;
    do stk[++top]=(x%10)^48,x/=10; while(x);
    while(top) putchar(stk[top--]);
    putchar(ed);
}
using mint=atcoder::modint998244353;
bool _a;
const int N=2e5+10;
struct frac{
    ll x,y;
    frac(const ll _x=0,const ll _y=1):x(_x),y(_y){redution();}
    bool operator<(const frac &o)const{
        return __int128_t(x)*o.y<__int128_t(o.x)*y;
    }
    bool operator>(const frac &o)const{
        return __int128_t(x)*o.y>__int128_t(o.x)*y;
    }
    frac &operator+=(const frac &o){
        x=x*o.y+y*o.x;
        y=y*o.y;
        redution();
        return *this;
    }frac &operator-=(const frac &o){
        x=x*o.y-y*o.x;
        y=y*o.y;
        redution();
        return *this;
    }frac &operator*=(const frac &o){
        x=x*o.x;
        y=y*o.y;
        redution();
        return *this;
    }frac &operator/=(const frac &o){
        x=x*o.y;
        y=y*o.x;
        redution();
        return *this;
    }
    friend frac operator+(const frac &a,const frac&b){return frac(a)+=b;}
    friend frac operator-(const frac &a,const frac&b){return frac(a)-=b;}
    friend frac operator*(const frac &a,const frac&b){return frac(a)*=b;}
    friend frac operator/(const frac &a,const frac&b){return frac(a)/=b;}
    frac &redution(){
        if(y<0){
            x=-x;
            y=-y;
        }
        ll d=__gcd(abs(x),y);
        if(d!=0){
            x/=d;
            y/=d;
        }
        return *this;
    }
};
ostream &operator<<(ostream &f,const frac &x){
    f<<x.x<<"/"<<x.y<<"="<<(long double)(x.x)/x.y;
    return f;
}
struct ns{
    frac x;
    int id;
    friend bool operator<(const ns &a,const ns &b){
        return a.x<b.x;
    }
    friend bool operator>(const ns &a,const ns &b){
        return a.x>b.x;
    }
};
bool _b;
int main(){
    debug("%lf\n",abs(&_a-&_b)/1024.0/1024.0);
    cin.tie(0)->sync_with_stdio(0);
    int n;
    cin>>n;
    vector<ll> a(n),b(n);
    for(int i=0;i<n;i++) cin>>a[i];
    for(int i=0;i<n;i++) cin>>b[i];
    frac ans(1,0);
    vector<ns> f,g,h;
    f.reserve(n);
    g.reserve(n);
    h.reserve(n);
    auto ik=[&](int i) -> frac {
        return frac(b[i],a[i]);
    };
    for(int i=0;i<n;i++){
        while(i<n&&a[i]==0&&b[i]==0){
            swap(a[i],a[n-1]);
            swap(b[i],b[n-1]);
            n--;
        }
        if(i>n)break;
        if(a[i]==0) continue;
        frac k(ik(i));
        if(k<-1){
            f.push_back((ns){k,i});
        }else if(k>-1 && k < 1){
            g.push_back((ns){k,i});
        }else if(k>1){
            h.push_back((ns){k,i});
        }
    }
    sort(f.begin(),f.end());
    sort(g.begin(),g.end());
    sort(h.begin(),h.end(),greater<ns>());
    {// first
        ll A=0,B=0;
        for(int i=0;i<n;i++){
            if(b[i]/frac(-100000000)-a[i]<0){
                A-=b[i];
                B+=a[i];
            }else{
                A+=b[i];
                B-=a[i];
            }
        }
        for(auto y:f){
            int i=y.id;
            ans=min(ans,(A/ik(i))+B);
            if(b[i]/frac(-100000000)-a[i]<0){
                A+=2*b[i];
                B-=2*a[i];
            }else{
                A-=2*b[i];
                B+=2*a[i];
            }
        }
    }
    {// second
        ll A=0,B=0;
        for(int i=0;i<n;i++){
            if(-b[i]-a[i]*frac(9999999,10000000)>0){
                A+=a[i];
                B-=b[i];
            }else{
                A-=a[i];
                B+=b[i];
            }
        }
        for(auto y:g){
            int i=y.id;
            ans=min(ans,(A*ik(i))+B);
            if(-b[i]-a[i]*frac(9999999,10000000)>0){
                A-=2*a[i];
                B+=2*b[i];
            }else{
                A+=2*a[i];
                B-=2*b[i];
            }
        }
    }
    {
        frac res(0);
        for(int i=0;i<n;i++){
            res+=abs(a[i]+b[i]);
        }
        ans=min(ans,res);
    }
    {
        frac res(0);
        for(int i=0;i<n;i++){
            res+=abs(a[i]-b[i]);
        }
        ans=min(ans,res);
    }
    {
        frac res(0);
        for(int i=0;i<n;i++){
            res+=abs(a[i]);
        }
        ans=min(ans,res);
    }
    {// third
        ll A=0,B=0;
        for(int i=0;i<n;i++){
            if(b[i]/frac(100000000)-a[i]<0){
                A-=b[i];
                B+=a[i];
            }else{
                A+=b[i];
                B-=a[i];
            }
        }
        for(auto y:h){
            int i=y.id;
            ans=min(ans,(A/ik(i))+B);
            if(b[i]/frac(100000000)-a[i]<0){
                A+=2*b[i];
                B-=2*a[i];
            }else{
                A-=2*b[i];
                B+=2*a[i];
            }
        }
    }

    ans.redution();
    printf("%lld %lld",ans.x,ans.y);
    debug("\n%ld\n",clock());
    return 0;
}
```

:::

---

### 题解 10：题解：AT_abc479_g [ABC479G] Tuning

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-10-13 09:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dnt5or3u

$(A_i,B_i)$ 看作 $(x_i,y_i)$，题目转化为将每个点移动到 $(x'_i,y'_i)$，代价是曼哈顿距离 $|c_i|+|d_i|$。不难发现题目条件等价于所有点过同一条过原点的直线 $y=kx$。

手玩一下不难发现代价计算方案只与斜率绝对值和 $1$ 的大小有关。当 $|k|\leq 1$ 的时候，所有点一定纵向移动到线上不劣。而 $|k|>1$ 的情况我们可以把所有点关于 $y=x$ 对称之后再做一遍。

因此问题转化成

- 找一个 $k$ 满足 $|k|\leq 1$，最小化 $f(k)=\sum_{i=1}^n|y_i-kx_i|$。

你把所有数按照 $\frac{y_i}{x_i}$ 排序，式子写成

$$\sum_{i=1}^n|x_i|\big|k-\frac{y_i}{x_i}\big|$$

等价于数轴上有 $n$ 个点 $\frac{y_i}{x_i}$，找一个 $k$ 最小化带权距离和。这是一个经典问题，直接选取 $|x_i|$ 前缀和的中位数处的 $\frac{y}{x}$ 作为 $k_0$ 即可。

由于这个函数是显然是凸的，于是把 $k_0$ 强行推入 $[-1,1]$ 就是目标答案。全程分数部分只需要做比大小就可以解决本题，记得开 $\rm int128$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define MAXN 600005
#define int long long

int n,A[MAXN],B[MAXN],id[MAXN],sx[MAXN],sy[MAXN],x[MAXN],y[MAXN];

struct frac{
	int x,y;
	frac(){ x = y = 0; }
	frac( int X , int Y ){
		if( Y < 0 ) Y = -Y,X = -X;
		int g = gcd( X , Y );
		x = X / g,y = Y / g; 
	}
	inline bool operator <( const frac &b ) const{
		return (__int128)x * b.y < (__int128)y * b.x;
	}
}ans;

inline frac simplify( frac A ){ return frac( A.x , A.y ); }

inline frac calc(){
	int pre = 0;
	vector< pair<frac,int > > T;
	for( int i = 1 ; i <= n ; i ++ ){
		if( A[i] == 0 ) pre += abs( B[i] );
		else T.emplace_back( make_pair( frac( B[i] , A[i] ) , A[i] ) );
	}
	if( !T.size() ) return frac( pre , 1 );
	sort( T.begin() , T.end() );
	int tot = 0;
	for( int i = 0 ; i < T.size() ; i ++ ) tot += abs( T[i].second );
	int sum = 0,id = 0;
	for( int i = 0 ; i < T.size() ; i ++ ){
		sum += abs( T[i].second );
		if( 2 * sum >= tot ){
			id = i;
			break;
		}
	}
	frac D = frac( -1 , 1 ),U = frac( 1 , 1 ),tar = T[id].first;
	if( tar < D ) tar = D;
	if( U < tar ) tar = U;
	frac res; res.x = tar.y * pre;
	for( int i = 1 ; i <= n ; i ++ ){
		if( A[i] == 0 ) continue;
		res.x += abs( tar.y * B[i] - tar.x * A[i] );
	}
	res.y = tar.y;
	return res;
}

inline void solve(){
	scanf("%lld",&n);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&A[i]);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&B[i]);
	//平移向量使得所有点都位于过原点的同一条直线上
	//代价的计算方式只与直线的斜率与 pm1 的大小有关
	//sum|yi - k*xi| 随着 k 从 -1 到 1 的变化是凸的
	frac p1 = calc();
	for( int i = 1 ; i <= n ; i ++ ) swap( A[i] , B[i] );
	frac p2 = calc();
	frac res = p1 < p2 ? p1 : p2;
	res = simplify( res );
	printf("%lld %lld\n",res.x,res.y);
}

signed main(){
	solve();
	return 0;
}
```
::::

---

### 题解 11：（*600，蓝，数学）AT_abc479_g [ABC479G] Tuning

- 作者：joe_zxq（UID 623577）
- 发布时间：2026-11-07 08:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vfgi56z0

ABC 真是没题可出了。

--------------------------------------

### 固定斜率

令
$$
P_i=A_i+c_i,\qquad Q_i=B_i+d_i.
$$
题目条件变为
$$
P_iQ_j=P_jQ_i\qquad(1\le i,j\le N).
$$
因此所有点 $(P_i,Q_i)$ 在同一条过原点的直线上。

### 讨论单点最值

若该直线可写成
$$
Q_i=kP_i,\qquad |k|\le 1,
$$
则
$$
c_i=P_i-A_i,\qquad d_i=kP_i-B_i.
$$
固定 $k$ 时各维独立，单点需最小化
$$
|P_i-A_i|+|kP_i-B_i|.
$$
由三角不等式，
$$
|P_i-A_i|+|kP_i-B_i|
\ge |(kP_i-B_i)-k(P_i-A_i)|
=|B_i-kA_i|.
$$
取 $P_i=A_i$ 可达到该下界，因此
$$
\min_{P_i}\left(|P_i-A_i|+|kP_i-B_i|\right)=|B_i-kA_i|.
$$
于是这一类的最小值为
$$
\min_{|k|\le 1}\sum_{i=1}^N |B_i-kA_i|.
$$

若斜率绝对值大于 $1$，令
$$
u=\frac{1}{k},
$$
则 $|u|\le 1$，并可参数化为
$$
P_i=uQ_i.
$$
此时
$$
c_i=uQ_i-A_i,\qquad d_i=Q_i-B_i.
$$
同理，
$$
|uQ_i-A_i|+|Q_i-B_i|\ge |A_i-uB_i|,
$$
取 $Q_i=B_i$ 可达到下界。因此另一类最小值为
$$
\min_{|u|\le 1}\sum_{i=1}^N |A_i-uB_i|.
$$

所以答案等于
$$
\min\left(
\min_{|t|\le 1}\sum_{i=1}^N |B_i-tA_i|,
\min_{|t|\le 1}\sum_{i=1}^N |A_i-tB_i|
\right).
$$

### 加权中位数

考虑一般形式
$$
G(X,Y)=\min_{|t|\le 1}\sum_{i=1}^N |Y_i-tX_i|.
$$
若 $X_i\ne 0$，则
$$
|Y_i-tX_i|
=|X_i|\left|t-\frac{Y_i}{X_i}\right|.
$$
若 $X_i=0$，该项为常数 $|Y_i|$，不影响最优 $t$。

因此令权重
$$
w_i=|X_i|,
$$
位置
$$
r_i=\frac{Y_i}{X_i},
$$
问题变成加权绝对偏差最小化。其最优解是 $r_i$ 的加权中位数；若该中位数不在 $[-1,1]$ 内，则向区间投影，即取端点 $-1$ 或 $1$。

### 分数计算

设最优
$$
t=\frac{u}{v},\qquad v>0,
$$
则目标值为
$$
\sum_{i=1}^N \left|Y_i-\frac{u}{v}X_i\right|
=
\frac{\sum_{i=1}^N |vY_i-uX_i|}{v}.
$$
将其约分后得到最简分数。两类问题各求一次，取较小值，输出其分子与分母即可。

复杂度为
$$
O(N\log N),
$$
空间复杂度为
$$
O(N).
$$

### 代码

::::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define ll long long
#define lll __int128

const ll N = 5e5 + 5;

ll n;
vector<ll> a, b;

struct frac {
	ll up, dwn;
	bool operator < (const frac& oth) const {
		return (lll)up * (lll)oth.dwn < (lll)oth.up * (lll)dwn;
	}
};

frac calc(vector<ll> x, vector<ll> y) {
	vector<frac> vec;
	ll wsum = 0;
	for (ll i = 0; i < n; i++) {
		if (x[i] == 0) {
			;
		} else {
			if (x[i] < 0) {
				x[i] = -x[i], y[i] = -y[i];
			}
			vec.push_back({ y[i], x[i] });
			wsum += x[i];
		}
	}
	frac res = { 0, 1 };
	sort(vec.begin(), vec.end());
	ll cur = 0;
	for (frac f : vec) {
		cur += f.dwn;
		if (cur * 2 >= wsum) {
			if (f.up > f.dwn) {
				res = { 1, 1 };
			} else if (f.up < -f.dwn) {
				res = { -1, 1 };
			} else {
				res = f;
			}
			break;
		}
	}
	ll s = 0;
	for (ll i = 0; i < n; i++) {
		s += abs(res.up * x[i] - res.dwn * y[i]);
	}
	ll g = __gcd(s, res.dwn);
	s /= g, res.dwn /= g;
	return { s, res.dwn };
}

void solve() {
	cin >> n;
	for (ll i = 1, x; i <= n; i++) {
		cin >> x;
		a.push_back(x);
	}
	for (ll i = 1, x; i <= n; i++) {
		cin >> x;
		b.push_back(x);
	}
	frac ans = min(calc(a, b), calc(b, a));
	cout << ans.up << " " << ans.dwn << "\n";
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	solve();
	return 0;
}
```
::::

---

### 题解 12：ABC479G 题解

- 作者：LaplaceDuck（UID 1064058）
- 发布时间：2026-10-12 23:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9al30mhf

# ABC479G 题解

### 思路
将题目所给的式子变形得 $\frac{A_i+c_i}{B_i+d_i}=\frac{A_j+c_j}{B_j+d_j}$，这式子有几何意义：任意点 $(A_i+c_i,B_i+d_i)$ 都在同一条过原点的直线上。设这一条直线的斜率为 $k$，则 $d_i=k(A_i+c_i)-B_i$，$\sum|c_i|+|d_i|=\sum|c_i|+|k|\cdot|c_i+A_i-\frac{B_i}{k}|$。经过分类讨论，得知当 $|k|\leq1$ 时，$|c_i|+|k|\cdot|c_i+A_i-\frac{B_i}{k}|$ 的最小值为 $|k|\cdot|A_i-\frac{B_i}{k}|=|A_i|\cdot|k-\frac{B_i}{A_i}|$；当 $|k|>1$ 时，$|c_i|+|k|\cdot|c_i+A_i-\frac{B_i}{k}|$ 的最小值为 $|A_i-\frac{B_i}{k}|$，令 $t=k^{-1}$，则 $|t|\geq1$，$|A_i-\frac{B_i}{k}|=|B_it-A_i|=|B_i|\cdot|t-\frac{A_i}{B_i}|$，发现两种情况的 $k$ 和 $t$ 可以类似处理。余下部分，是初一绝对值题目的经典结论，求坐标的中位数代入计算即可。注意要特判分母为 $0$ 的情况，此时式子为定值。另外，通分后数字较大，应用 $\_\_\mathrm{int128}$。

### 代码
以下是赛时代码。
```cpp
#include <bits/stdc++.h>
#define fi first
#define se second

using namespace std;

typedef __int128 ll; typedef pair <int, int> pii;

ll gcd(ll a, ll b)
{
	if (a == 0) return b; return gcd(b % a, a);
}

struct Frac
{
	ll up, down;
};

Frac operator + (Frac a, Frac b)
{
	ll nu = a.up * b.down + a.down * b.up, nd = a.down * b.down;
	
	ll g = gcd(nu, nd); nu /= g; nd /= g; return Frac {nu, nd};
}

Frac operator - (Frac a, Frac b)
{
	ll nu = a.up * b.down - a.down * b.up, nd = a.down * b.down;
	
	ll g = gcd(nu, nd); nu /= g; nd /= g; return Frac {nu, nd};
}

Frac operator * (Frac a, Frac b)
{
	ll nu = a.up * b.up, nd = a.down * b.down;
	
	ll g = gcd(nu, nd); nu /= g; nd /= g; return Frac {nu, nd};
}

Frac operator / (Frac a, Frac b)
{
	ll nu = a.up * b.down, nd = a.down * b.up;
	
	ll g = gcd(nu, nd); nu /= g; nd /= g; return Frac {nu, nd};
}

bool operator < (Frac a, Frac b)
{
	if (a.down < 0)
	{
		a.down *= -1; a.up *= -1;
	}
	
	if (b.down < 0)
	{
		b.down *= -1; b.up *= -1;
	}
	
	return a.up * b.down < a.down * b.up;
}

const int MAXN = 2e5 + 5;

int N; pii P[MAXN];

Frac abs(Frac a)
{
	return Frac {abs(a.up), abs(a.down)};
}

bool cmp1(pii a, pii b)
{
	return Frac {a.fi, a.se} < Frac {b.fi, b.se};
}

bool cmp2(pii a, pii b)
{
	return Frac {a.se, a.fi} < Frac {b.se, b.fi};
}

void print128(ll x)
{
	if (x == 0)
	{
		cout << '0'; return;
	}
	if (x < 0)
	{
		cout << '-'; x = -x;
	}
	
	string s;
	
	while (x > 0)
	{
		s += char('0' + x % 10); x /= 10;
	}
	
	reverse(s.begin(), s.end()); cout << s;
}

int main()
{
	cin >> N;
	
	for (int i = 1; i <= N; i ++) cin >> P[i].fi; for (int i = 1; i <= N; i ++) cin >> P[i].se;
	
	vector <pii> vec; for (int i = 1; i <= N; i ++) if (P[i].se != 0) vec.push_back(P[i]);
	
	sort(vec.begin(), vec.end(), cmp1);
	
	ll sumB = 0, tmp = 0; for (auto x : vec) sumB += abs(x.se); Frac tar;
	
	for (int i = 0; i < vec.size(); i ++)
	{
		tmp += abs(vec[i].se);
		
		if (tmp >= (sumB + 1) / 2)
		{
			tar = Frac {vec[i].fi, vec[i].se}; break;
		}
	}
	
	Frac ans1 = {0, 1};
	
	for (int i = 1; i <= N; i ++)
	{
		if (P[i].se != 0) ans1 = ans1 + Frac {abs(P[i].se), 1} * abs(Frac {tar - Frac {P[i].fi, P[i].se}}); else ans1 = ans1 + Frac {abs(P[i].fi), 1};
	}
	
	vec.clear(); for (int i = 1; i <= N; i ++) if (P[i].fi != 0) vec.push_back(P[i]);
	
	sort(vec.begin(), vec.end(), cmp2);
	
	ll sumA = 0; tmp = 0; for (auto x : vec) sumA += abs(x.fi);
	
	for (int i = 0; i < vec.size(); i ++)
	{
		tmp += abs(vec[i].fi);
		
		if (tmp >= (sumA + 1) / 2)
		{
			tar = Frac {vec[i].se, vec[i].fi}; break;
		}
	}
	
	Frac ans2 = {0, 1};
	
	for (int i = 1; i <= N; i ++)
	{
		if (P[i].fi != 0) ans2 = ans2 + Frac {abs(P[i].fi), 1} * abs(Frac {tar - Frac {P[i].se, P[i].fi}}); else ans2 = ans2 + Frac {abs(P[i].se), 1};
	}
	
	if (ans1 < ans2)
	{
		print128(ans1.up); cout << " "; print128(ans1.down);
	}
	else
	{
		print128(ans2.up); cout << " "; print128(ans2.down);
	}
	
	return 0;
}
```

---

