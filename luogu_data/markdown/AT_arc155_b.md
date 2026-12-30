# AT_arc155_b [ARC155B] Abs Abs Function

- 难度：提高+/省选−（difficulty=4）
- 标签：数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc155_b

## 题目描述

给定一个由两个非负整数组成的二元组集合 $S$，以及一个非负整数 $x$，定义 $f_S(x)$ 为
$$
f_S(x)=\min_{(a,\,b)\in S} \left|\,|x-a|-b\,\right|
$$

有一个由两个非负整数组成的二元组集合 $T$。初始时 $T=\lbrace (A,\,B)\rbrace$。

请处理 $Q$ 个查询。对于第 $i$ 个查询，给出三个非负整数 $t_i,\,a_i,\,b_i$，请按如下方式处理：

- 当 $t_i=1$ 时，向 $T$ 中添加二元组 $(a_i,\,b_i)$。
- 当 $t_i=2$ 时，输出满足 $a_i\leq x\leq b_i$ 的所有非负整数 $x$ 中 $f_T(x)$ 的最小值。

## 输入格式

输入按以下格式从标准输入读入。

> $Q\ A\ B\ t_1\ a_1\ b_1\ t_2\ a_2\ b_2\ \cdots\ t_Q\ a_Q\ b_Q$

## 输出格式

对于每个 $t_i=2$ 的查询，按顺序每行输出一个答案。

## 样例

### 样例输入 #1

```text
4 0 5
1 3 11
2 7 8
1 8 2
2 8 9
```

### 样例输出 #1

```text
2
1
```

### 样例输入 #2

```text
2 1 2
1 2 3
2 2 6
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
20 795629912 123625148
2 860243184 892786970
2 645778367 668513124
1 531411849 174630323
1 635062977 195695960
2 382061637 411843651
1 585964296 589553566
1 310118888 68936560
1 525351160 858166280
2 395304415 429823333
2 583145399 703645715
2 97768492 218377432
1 707220749 459967102
1 210842017 363390878
2 489541834 553583525
2 731279777 811513313
1 549864943 493384741
1 815378318 826084592
2 369622093 374205455
1 78240781 821999998
2 241667193 243982581
```

### 样例输出 #3

```text
26468090
3491640
25280111
9543684
0
22804896
20649370
19245624
4849993
484865
```

## 提示

### 数据范围

- $1\leq Q\leq 2\times 10^5$
- $0\leq A,B\leq 10^9$
- $t_i$ 为 $1$ 或 $2$
- $0\leq a_i,b_i\leq 10^9$
- 当 $t_i=2$ 时，$a_i\leq b_i$
- 至少存在一个 $t_i=2$ 的查询
- 所有输入的值均为整数

### 样例解释 1

执行第 2 个查询时，$T=\lbrace(0,\,5),\ (3,\,11)\rbrace$，例如 $x=7$ 时，$f_T(7)=\min\lbrace\,|\ |7-0|-5|,\ |\ |7-3|-11|\,\rbrace=\min\lbrace 2,\,7\rbrace=2$。同理，$f_T(8)=3$。因此，第 2 个查询的答案为 $\min\lbrace 2,\,3\rbrace=2$。执行第 4 个查询时，$T=\lbrace(0,\,5),\ (3,\,11),\ (8,\,2)\rbrace$，在 $8\leq x\leq 9$ 时，$f_T(x)$ 在 $x=9$ 取得最小值 $f_T(9)=1$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_arc155_b [ARC155B] Abs Abs Function

- 作者：RainRecall（UID 761125）
- 发布时间：2025-05-22 22:10
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/f2lhlpfy

有一个关键点部分题解没有提到，在这里补充一下。

首先 $||j-x_i|-y_i|$ 当 $j\le x_i$ 时为 $|j-(x_i-y_i)|$，否则为 $|j-(x_i+y_i)|$。此时我们发现还带有一个  $j$ 的限制，不好维护。

这个时候就到了我说的关键点了，我们发现：

- 当 $j>x_i$ 时，$|j-(x_i-y_i)|=|j-x_i+y_i|$ 一定不优于 $j\le x_i$ 时的最小值，这是因为题目保证 $y_i\ge 0$，从而 $|j-x_i+y_i|=j-x_i+y_i>y_i$，也就是 $j=x_i$ 的取值。

- 同理，当 $j\le x_i$ 时候，带入 $j>x_i$ 的式子，也是不优的。

那我们就无所谓取值范围了，因为即使带错了式子也不影响答案，我们两个式子一起带入就好了。

所以把一组 $(x_i,y_i)$ 拆成两个数：$x_i+y_i$ 和 $x_i-y_i$，问题就变为了求集合里的任意一个数到 $[a,b]$ 中任意一点的距离的最小值。

根据初中的绝对值知识，我们知道，如果区间内存在集合中的数，则答案为 $0$；否则，答案一定是到两端点距离的最小值。

所以我们用 STL 的 set 维护集合，查询时二分再分类讨论就可以了。注意判断一些 set 的边界情况，防止爆掉。时间复杂度 $O(n \log n)$。

---

### 题解 2：AT_arc155_b

- 作者：Scrolling_Ball（UID 510392）
- 发布时间：2023-06-08 17:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jo33szcz

很显然，这道题比 a 和 c 都简单得多。

拿到这道题，因为查询很奇怪，我们就先看查询。（为了简洁一点就用 $x$ 和 $y$ 代替 $j_{first}$ 和 $j_{second}$ 了）

$$\min_{a\le i\le b}^{j\in S}||i-x|-y|$$

因为有个绝对值，咱们就把它分讨一下：

$$
||i-x|-y|=
\begin{cases}
|i-(x+y)|&i\ge x\\
|i-(x-y)|&\text{others}
\end{cases}
$$

所以对于 add 操作，我们就可以把存 $(a,b)$ 这个二元组改成存 $a+b$ 和 $a-b$ 啦。

再看回我们推的那个式子，对于查询 $a\sim b$ 这个区间，$i$ 的取值显然只有两种情况：

1.如果集合内有数在 $a\sim b$ 这个区间里面，答案就为 $0$。

2.如果没有，那么选区间里面的数是肯定没有选 $a$ 和 $b$ 优的。

于是呢，我们就需要一个能够自动排序的数据结构。

显然，set 是一个最好的选择。（vector 也可以，就是会 [TLE](https://atcoder.jp/contests/arc155/submissions/42075510) 而已）

然后就做完啦，上代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int q, n = 0;
set<int> s;
int main()
{
	cin >> q;
	int x, y;
	cin >> x >> y;
	s.insert(x + y);
	s.insert(x - y);
	while(q -- )
	{
		int op, a, b;
		cin >> op >> a >> b;
		if(op == 1)
		{
			s.insert(a + b);
			s.insert(a - b);
		}
		else
		{
			if(*s.rbegin() <= a)//rbegin是最大值。如果最大值都比a小，lower_bound是搜不出来值的，所以就要特判。
			{
				printf("%d\n", a - *s.rbegin());
				continue;
			}
			auto it = s.lower_bound(a);
			int k = *it;
			if(it != s.begin())it -- ;//如果搜出来是第一个，那是没有比a小的值的。
			if(k <= b)puts("0");//在区间内输出0。
			else printf("%d\n", min(k - b, abs(a - *it)));//a与最大的比a小的值的差跟b与最小的比b大的值取最小。
		}
	}
	return 0;
}
```

---

### 题解 3：[ARC155B] Abs Abs Function 题解

- 作者：ljlawa（UID 495495）
- 发布时间：2023-06-08 16:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sh6tq2gn

### [题目链接](https://www.luogu.com.cn/problem/AT_arc155_b)

题面还是比较清晰的，给你 $q$ 个操作，加入二元组 $(a,b)$ 或者查询 $\min_{a\le i\le b}^{j\in S}||i-j_{first}|-j_{second}|$，以及初始有二元组 $(a,b)$。

~~看到这种题就会想到数据结构。~~

我们先将 $||i-j_{first}|-j_{second}|$ 拆开。

若 $i \ge j_{first}$，原式 $= |i-(j_{.first}+j_{.second})|$。

若 $i \le j_{first}$，原式 $= |(j_{first} - j_{second})-i|$。

然后发现我们只需要用到 $j_{first} - j_{second}$ 和 $j_{first} + j_{second}$。所以在添加操作里面我们只需要将这两个数添加进去，考虑用 $set$ 维护，问题就迎刃而解了。

查询：使用查询 $set$ 中第一个 $\ge a$ 的数 $res$，如果它 $\le b$，那么答案显然可以达到最小的 $0$。否则答案在 $res - b$ 和 $a-s[res.id-1]$ 中取最小。注意边界问题。

```cpp
#include <bits/stdc++.h>

using namespace std;

int q, a, b, t;
set <int> s;

void add (int a, int b)
{
	s.insert (a - b);
	s.insert (a + b);
}

void query (int a, int b)
{
	int res = *s.lower_bound(a);
	if (res <= b && res != *s.end()) { cout << 0 << endl; return ; }
	int ans = INT_MAX;
	if (res != *s.begin()) ans = min (ans, a - *(-- s.lower_bound(a)));
	if (res != *s.end()) ans = min (ans, res - b);
	cout << ans << endl;
}

signed main()
{
	cin >> q >> a >> b;
	add (a, b);
	while (q --)
	{
		cin >> t >> a >> b;
		if (t == 1) add (a, b);
		else query (a, b);
	}
	return 0;
}

```

---

### 题解 4：题解[ARC155B] Abs Abs Function

- 作者：Augury（UID 401461）
- 发布时间：2023-03-16 16:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8j0ysn2z

# 题解——[[ARC155B] Abs Abs Function](https://www.luogu.com.cn/problem/AT_arc155_b)

## 题意

你有一个集合 $S$，要求支持两种操作

1. 插入一个二元组 $(a,b)$
2. 给定一个 $c$ 一个 $d$，查询

$$
\min_{c\le x\le d}^{(a,b)\in S}||x-a|-b|
$$

## 做法

考虑这个式子变形

显然，这是个带有绝对值的式子，考虑把它拆开

当 $x\ge a$ 时：
$$
\begin{array}{c}
||x-a|-b|\\ = |x-a-b|\\ = |x-(a+b)|\\ = |a+b-x|
\end{array}
$$

当 $x<a$ 时：
$$
\begin{array}{c}
||x-a|-b|\\ = |a-x-b|\\ = |a-b-x|
\end{array}
$$

所以我们把问题转换成了求
$$
\min_{c\le x\le d}^{(a,b)\in S}\min\{|a-b-x|,|a+b-x|\}
$$

的值。

当然，这个式子看起来很丑。我们考虑一个新的集合 $T$：
$$
T=\{a-b|(a,b)\in S\}\cup\{a+b|(a,b)\in S\}
$$

问题就转化成了求
$$
\min_{c\le x\le d}^{y\in T}|x-y|
$$

的值。

然后大力分讨。

如果 $\exists x,c\le x\le d且 x\in T$，显然答案为 $0$。

否则，考虑找到
$$
\max_{y<c}^{y\in T}y
$$
和
$$
\min_{z>d}^{z\in T}z
$$
然后求出
$$
\min\{c-y,z-d\}
$$
即可，显然 $\min\{c-y,z-d\}$ 就是我们要求的答案。

这个式子的值可以方便地用 $\text{set}$ 维护。

具体细节见代码。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int inf=0x3f3f3f3f3f3f3f3f;
int n,t,a,b;
set<int>st;
signed main(){
	scanf("%lld",&n);
	st.insert(inf);
	st.insert(-inf);
	scanf("%lld%lld",&a,&b);
	st.insert(a-b);//插入值
	st.insert(a+b);
	for(int i=1;i<=n;i++){
		scanf("%lld%lld%lld",&t,&a,&b);
		if(t==1){
			st.insert(a-b);
			st.insert(a+b);
		}
		else{
			if((*st.lower_bound(a))<=b)puts("0");
			else{
				auto it1=st.upper_bound(a);//求出T中小于a的最大的值
				it1--;
				auto it2=st.upper_bound(b);//求出T中大于b的最小的值
				int ans=min(a-*it1,*it2-b);
				cout<<ans<<'\n';
			}
		}
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc155_b [ARC155B] Abs Abs Function

- 作者：Jerrycyx（UID 545986）
- 发布时间：2025-06-07 17:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rbf22l0p

## 分析

小清新，我喜欢😊。

先拆绝对值（为方便，用 $x_i$、$y_i$ 来代替二元组的两个元素）：

$$
\min_{j \in [a, b], (x_i, y_i) \in T}
\begin{cases}
\lvert j - (x_i + y_i) \rvert, &x_i \le j\\
\lvert j - (x_i - y_i) \rvert, &x_i > j
\end{cases}
$$

初看可以拆成两个 `set`，一个专门存 $(x_i + y_i)$，另一个专门存 $(x_i - y_i)$，每次在里面找最接近的值。但是这样会很麻烦，因为需要多次 `lower_bound`，划分很多次区间。

但是实际上，一个 `set` 就够了，每次把 $(x_i + y_i)$ 和 $(x_i + y_i)$ 都存进去。

> 证明：对于 $\lvert j - (x_i + y_i) \rvert$ 和 $\lvert j - (x_i - y_i) \rvert$，当 $x_i \le j$ 时前者更优；当 $x_i > j$ 时，后者更优。即：**误加入另一个值，对正确值的最优性无影响**。
>
> 首先把两个绝对值平方（数学经典套路），平方后值的大小可以代表元绝对值的大小：
>
> $\lvert j - (x_i + y_i) \rvert^2 = \lvert (j - x_i) - y_i \rvert^2 = (j - x_i)^2 \boxed{- 2(j - x_i)y_i } + y_i^2$，设所框部分为 $①$。
>
> $\lvert j - (x_i - y_i) \rvert^2 = \lvert (j - x_i) + y_i \rvert^2 = (j - x_i)^2 \boxed{+ 2(j - x_i)y_i} + y_i^2$，设所框部分为 $②$。
>
> 在比大小时，相同的部分（没被框起来的 $(j - x_i)^2 + y_i^2$）可以互相抵消，所以有用的只有 $①$ 和 $②$。
>
> 题目保证 $y_i \ge 0$，当 $y_i = 0$ 时 $① = ②$，不影响最优性；否则，$①$ 和 $②$ 的符号只与 $(j-x_i)$ 有关。
> 
> + $x_i \le j$ 时，$(j - x_i) \ge 0$，$① \le 0$ 且 $② \ge 0$，$① \le ②$，此时 $\lvert j - (x_i + y_i) \rvert \le \lvert j - (x_i - y_i) \rvert$
> + $x_i > j$ 时，$(j - x_i) < 0$，$① > 0$ 且 $② < 0$，$① > ②$，此时 $\lvert j - (x_i + y_i) \rvert > \lvert j - (x_i - y_i) \rvert$
>
> 综上所述，对于 $\lvert j - (x_i + y_i) \rvert$ 和 $\lvert j - (x_i - y_i) \rvert$，当 $x_i \le j$ 时前者更优（或相等）；当 $x_i > j$ 时，后者更优。
>
> 证毕。

## 代码

小学数学题，设 $t \in T$：

+ 若存在 $t \in [a, b]$，那么 $\min_{j \in [a, b]}\{j - t\} = 0$
+ 否则就找最接近这个区间 $[a, b]$ 的两个点 $t_p < a$ 和 $t_q > b$，然后取 $\min(a - t_p, t_q - b)$ 为答案。

用 `set` 时要注意 $t_p$ 和 $t_q$ 是否存在，否则会 RE。

```cpp
#include <cstdio>
#include <set>
using namespace std;

const int MAXQ = 2e5 + 5;

int main()
{
	set<int> s;
	int q; scanf("%d", &q);
	int ta, tb; scanf("%d%d", &ta, &tb);
	s.insert(ta + tb), s.insert(ta - tb);
	for (int i = 1; i <= q; i++)
	{
		int op, a, b;
		scanf("%d%d%d", &op, &a, &b);
		if (op == 1) s.insert(a + b), s.insert(a - b);
		if (op == 2)
		{
			auto it = s.lower_bound(a);
			if (it == s.end()) // 所有 t 都小于 a，即不存在 t 属于 [a, b]，且存在 t_p 而不存在 t_q
				printf("%d\n", a - *prev(it));
			else if (*it > b) // 不存在 t 属于 [a, b]，且存在 t_q
			{
				int ans = *it - b;
				if (it != s.begin()) // 存在 t_p
					ans = min(ans, a - *prev(it));
				printf("%d\n", ans);
			}
			else printf("0\n"); //存在 t 属于 [a, b]
		}
	}
	return 0;
}
```

---

### 题解 6：AT_arc155_b [ARC155B] Abs Abs Function 题解

- 作者：yqr123YQR（UID 554886）
- 发布时间：2025-04-23 15:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9948x6w9

### 分析
显然，若 $a,b\geqslant0$，则 $|a-b|\leqslant a+b=|-a-b|$，所以：
$$
\begin{align*}
f_S(x)&=\min_{(a,b)\in S}||x-a|-b|\\
&=\min_{(a,b)\in S}\left\{|x-a-b|,|a-x-b|\right\}\\
&=\min_{(a,b)\in S}\left\{|x-(a+b)|,|x-(a-b)|\right\}
\end{align*}
$$
也就是说，令 $T'=\{a+b,a-b~|~(a,b)\in T\}$，$f_T(x)=\min_{a\in T'}|x-a|$，只需要存下 $T'$，就能很容易地解决原问题。

当询问 $x\in[a,b]$ 时，若 $\exists p\in T'\wedge p\in[a,b]$，则答案为 $0$（$x=p$ 时取到）；否则在 $T'$ 中寻找 $a$ 的前驱 $a_{pre}$（不存在即 $-\infin$）和 $b$ 的后继 $b_{suf}$（不存在即 $\infin$），答案为 $\min(a-a_{pre},b_{suf}-b)$。
### 代码
[submission.](https://atcoder.jp/contests/arc155/submissions/65133986)

---

### 题解 7：ARC155B 小清新 set 题

- 作者：EyanDZ（UID 121995）
- 发布时间：2023-11-29 22:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j72i95pu

ARC 的这类题目都比较小清新，有一点思维含金量，只要突破了这层障碍就可以很轻松 AC 掉。

考虑化简 $||i-a_j|-b_j|$ 这个绝对值式子。

首先，讨论 $i>a_j$ 时候的情况：则式子为 $|i-a_j-b_j|$。显然记 $c_j=a_j+b_j$ 然后查询区间 $[l,r]$ 中有没有这样的 $c$，如果没有的话就看看离左右端点有多长。

讨论 $i\le a_j$，那么原式= $|a_j-i-b_j|$。其实也是 $|i-a_j+b_j|$，也是和上面的流程类似。

感觉不够简洁，毕竟这个东西真的维护很麻烦，考虑再次简化式子。

观察到 $b_j$ 是一个非负整数，所以发现，其实 $a_j-i<0$ 也没有什么关系，绝对值肯定会很大。如果 $i>a_j$ 的式子就算代入一个 $i<a_j$ 也没关系，顶多搞出一个负数让你的绝对值不优。显然这样算答案是不漏不错的。

于是把所有 $c,d$ 丢进 `set` 里面然后直接查询即可。

```cpp
#include<bits/stdc++.h>
#define fo(i,a,b) for(I i(a),_ed(b);i<=_ed;++i)
using namespace std;using I=int;using LL=long long;using V=void;
I q,a,b,t;
set<I>s;
I fmin(){
//	for(auto&i:s)printf("%d ",i);
//	puts("");
	auto p=s.lower_bound(a);
	if(p!=s.end()&&*p<=b)return 0;
	I ans=(p==s.begin()?1<<30:a-*prev(p));
	p=s.lower_bound(b);
	ans=min(ans,(p==s.end())?1<<30:(*p-b));
	return ans;
}
I main(){ios::sync_with_stdio(0);cin.tie(0);
	cin>>q>>a>>b;s.insert(a+b);s.insert(a-b);
	fo(i,1,q){
		cin>>t>>a>>b;
		if(t==1)s.insert(a+b),s.insert(a-b);
		else printf("%d\n",fmin());}
	return 0;}
```

---

### 题解 8：Abs Abs Function

- 作者：Rushroom（UID 407564）
- 发布时间：2023-02-04 21:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/opy73sdb

# 题意

有一个非负整数对的集合 $T$，初始时 $T={A,B}$。每次操作，要么向 $T$ 中加入一个元素，要么给定区间 $[l,r]$，查询 $\min\limits_{x\in [l,r],(a,b)\in T} \lvert\lvert x-a \rvert -b \rvert$。
$q \le 2\cdot 10^5,A,B,l,r \le 10^9$

# 题解

查询的东西函数图像画出来是一个 W。其实可以转化成 $\min\{\lvert a+b-x\rvert,\lvert a-b-x\rvert\}$。刚好它要求的也是 min，所以就拆成两个数 $a+b$ 和  $a-b$，查询改为 $\min\limits_{x\in [l,r],y\in T} \lvert x-y\rvert$。
这个东西用 set 维护一下就行了。

# Code

```cpp
ll q, t, a, b;
set<ll>s;
void solve() {
    cin >> q >> a >> b;
    s.insert(a + b), s.insert(a - b);
    while (q--) {
        cin >> t >> a >> b;
        if (t == 1)s.insert(a + b), s.insert(a - b);
        else {
            auto p = s.lower_bound(a);
            ll ans = MAXN;
            if (p != s.end()) {
                int x = *p;
                if (x <= b)ans = 0;
                else ans = x - b;
            }
            if (p != s.begin()) {
                p--;
                int x = *p;
                ans = min(ans, a - x);
            }
            cout << ans << endl;
        }
    }
}
```

---

