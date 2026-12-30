# AT_abc119_d [ABC119D] Lazy Faith

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc119_d

## 题目描述

在一条东西方向延伸的道路旁，沿路建有 $A$ 家神社和 $B$ 座寺庙。从西端起第 $i$ 家神社位于距离道路西端 $s_i$ 米处，从西端起第 $i$ 座寺庙位于距离道路西端 $t_i$ 米处。

请回答以下 $Q$ 个问题。

第 $i$ 个问题（$1 \leq i \leq Q$）：如果从距离道路西端 $x_i$ 米的地点出发，并可以在道路上自由移动，访问一座神社和一座寺庙所需的最小移动距离是多少米？（途中可以经过多于一座神社或寺庙也没有关系。）

## 输入格式

输入通过标准输入按以下格式给出。

> $A$ $B$ $Q$  
> $s_1$ $s_2$ $\ldots$ $s_A$  
> $t_1$ $t_2$ $\ldots$ $t_B$  
> $x_1$ $x_2$ $\ldots$ $x_Q$

## 输出格式

输出共 $Q$ 行。第 $i$ 行输出第 $i$ 个问题的答案。

## 样例

### 样例输入 #1

```text
2 3 4
100
600
400
900
1000
150
2000
899
799
```

### 样例输出 #1

```text
350
1400
301
399
```

### 样例输入 #2

```text
1 1 3
1
10000000000
2
9999999999
5000000000
```

### 样例输出 #2

```text
10000000000
10000000000
14999999998
```

## 提示

### 限制条件

- $1 \leq A, B \leq 10^5$
- $1 \leq Q \leq 10^5$
- $1 \leq s_1 < s_2 < \ldots < s_A \leq 10^{10}$
- $1 \leq t_1 < t_2 < \ldots < t_B \leq 10^{10}$
- $1 \leq x_i \leq 10^{10}$
- $s_1, \ldots, s_A, t_1, \ldots, t_B, x_1, \ldots, x_Q$ 均互不相同。
- 所有输入值均为整数。

### 样例解释 1

有 $2$ 家神社和 $3$ 座寺庙，神社分别位于距离西端 $100,\ 600$ 米处，寺庙分别位于 $400,\ 900,\ 1000$ 米处。

- 问题 1：从距离西端 $150$ 米处出发，最优方案是先向西走 $50$ 米到神社，再向东走 $300$ 米到寺庙。
- 问题 2：从距离西端 $2000$ 米处出发，最优方案是先向西走 $1000$ 米到寺庙，再向西走 $400$ 米到神社。途中会经过一座寺庙，但没有关系。
- 问题 3：从距离西端 $899$ 米处出发，最优方案是先向东走 $1$ 米到寺庙，再向西走 $300$ 米到神社。
- 问题 4：从距离西端 $799$ 米处出发，最优方案是先向西走 $199$ 米到神社，再向西走 $200$ 米到寺庙。

### 样例解释 2

道路很长，可能需要移动的距离会超过 $32$ 位整数的范围。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：[AT4303][ABC119D] Lazy Faith

- 作者：AgrumeStly（UID 128369）
- 发布时间：2020-11-15 16:48
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/zhfu8q01

AT4303 [ABC119D] Lazy Faith[题解][二分]
=

> [AT4303](https://www.luogu.com.cn/problem/AT4303)

translation
-

有 $a$ 个点 $s$，有 $b$ 个点 $t$，问从点 $x$ 出发到达至少一个 $a$ 和一个 $b$ 的最短距离是多少。

solution
-

我们先举一个简单的例子，假如我们有 $2$ 个点 $s$ 分别在 $3,6$ 和 $2$ 个点 $t$ 分别在 $2,5$，$x$ 从 $4$ 出发。

先画一个图更好的理解

![1](https://i.loli.net/2020/11/15/7spJN9YZVDUqKP6.png)

那么我们现在有 $4$ 种选择：

- 选择 $s_1$ 和 $t_1$
- 选择 $s_2$ 和 $t_2$
- 选择 $s_1$ 和 $t_2$
- 选择 $s_2$ 和 $t_1$

那么可以想想，还有其他的选择吗？并没有！

因为要选择最短的路线，如果在 $t_1$ 左边或 $s_2$ 右边还有点的话，若选择它肯定距离长，肯定要舍。

所以总结，只有这四种选法：

- 左 $s$ 左 $t$
- 右 $s$ 右 $t$
- 左 $s$ 右 $t$
- 右 $s$ 左 $t$

所以只要将这 $4$ 种选法都算出来，取 $\min$ 即可。

那如何算？

第一个问题：

如何找到在 左/右 边离 $x$ 最近的 $s/t$？

这里我们就要用到 **二分**

~~众所周知~~ 用二分可以用 `lower_bound` 和 `upper_bound` 函数。

我们在这里简单介绍一下这两种函数。

- `lower_bound`  
	此函数通过二分的原理，在 $a$ 数组中找到第一个 $\leq x$ 的数。  
    使用：`lower_bound(a + 1, a + n + 1, x)`
- `upper_bound`  
	使用方法与 `lower_bound` 类似，但是找到第一个 $\le x$ 的数。
    
那么我们找到在 左/右 边离 $x$ 最近的 $s/t$ 就很容易了。

code
-

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <cmath>
#include <string>
#include <cstring>
#define int long long
using namespace std;

const int NR = 1e5 + 5;
int a, b, q;
int s[NR], t[NR];

void solve() {
	int x;
	cin >> x;
	int ss = lower_bound(s + 1, s + a + 1, x) - s;
	int sm = lower_bound(t + 1, t + b + 1, x) - t;
	int ans = 9e18;
	//左社左寺
	if (ss > 1 && sm > 1) {
		ans = min(ans, max(x - s[ss - 1], x - t[sm - 1]));
	}
	//右社右寺
	if (ss <= a && sm <= b) {
		ans = min(ans, max(s[ss] - x, t[sm] - x));
	}
	//左社右寺
	if (ss > 1 && sm <= b) {
		if (x - s[ss - 1] <= t[sm] - x) //如果左比右近或两边距离出发点相等，就先走左边
			ans = min(ans, (x - s[ss - 1]) * 2 + (t[sm] - x));
		else
			ans = min(ans, (t[sm] - x) * 2 + (x - s[ss - 1]));
	}
	//右社左寺
	if (ss <= a && sm > 1) {
		if (s[ss] - x <= x - t[sm - 1]) //如果右比左近，就先走右边
			ans = min(ans, (s[ss] - x) * 2 + (x - t[sm - 1]));
		else
			ans = min(ans, (x - t[sm - 1]) * 2 + (s[ss] - x));
	}
	cout << ans << endl;
	return;
}

signed main() {
	cin >> a >> b >> q;
	for (int i = 1; i <= a; i++) cin >> s[i];
	for (int i = 1; i <= b; i++) cin >> t[i];
	sort(s + 1, s + a + 1);
	sort(t + 1, t + b + 1);
	while (q--) solve();
	return 0;
}
```

---

### 题解 2：题解 AT4303 【[ABC119D] Lazy Faith】

- 作者：qss_（UID 191762）
- 发布时间：2020-11-15 22:25
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/d8h0rnvr

一道二分练习题，思维难度较大。

### 思路
先把所有的建筑物排序一遍，一共只有四种情况：

1.去最靠近自己的**左**边的神社和寺庙（神社，寺庙可互换）

![](https://cdn.luogu.com.cn/upload/image_hosting/em39w23u.png)

可以发现，最短路程是**离你远的那一个**到你的距离

2.去最靠近自己的**右**边的神社和寺庙（神社，寺庙可互换）

![](https://cdn.luogu.com.cn/upload/image_hosting/tc94t0h8.png)

可以发现，最短路程还是**离你远的那一个**到你的距离


3.去最靠近自己的**左**边的神社和最靠近自己的**右**边的寺庙（神社，寺庙**不**可互换）

![](https://cdn.luogu.com.cn/upload/image_hosting/1r8jvl9d.png)

这时候就有意思了，你会发现你总会走寺庙和神社之间的路程，但是先去离你近的会让总路程更少

最短路程是**离你近的那一个**到你的距离**加上两者之间**的距离

4.去最靠近自己的**右**边的神社和最靠近自己的**左**边的寺庙（神社，寺庙**不**可互换）

![](https://cdn.luogu.com.cn/upload/image_hosting/yp847aog.png)

这时候就又有意思了，你会发现你又总会走寺庙和神社之间的路程，但是先去离你近的又会让总路程更少

最短路程还是**离你近的那一个**到你的距离**加上两者之间**的距离

### 总结

最近的神庙：$s$ (shenmiao)

最近的神庙：$t$ (temple)

你的位置：$q$

左神社左寺庙：$max(q-s,q-t)$

右神社右寺庙：$max(s-q,t-q)$

左神社右寺庙：$max(q-s,t-q)$

右神社左寺庙：$max(s-q,q-t)$

### 实现

STL人，STL魂，STL都是大懒人！

我们当然是用$lower\_bound$来实现（偷懒）啦！

$lower\_bound(1, r, key)$会返回该数组中下标$l$与$r$之间第一个**大于等于**$key$的数的**下标**，如果没有，**返回的下标不在$l$和$r$之间**

具体$l$和$r$的用法有点像$sort$，详见下方代码

我们可以利用这个来找出最靠近右边的建筑

左边只需要下标$-1$（第一个小于等于$key$的前一个数就是最后一个大于$key$的）

**注意：该函数不会默认将数组排序**，所以需要手动加上$sort$，还要**特判**哦

这里就不展开啦~如想了解更多去翻别人的$blog$吧~

-----

### 代码：

```cpp
#include<cstdio>
#include<iostream>
#include<algorithm>
using namespace std;
#define LL long long
// lower_bound <= 注意，是小于等于

LL A, B, Q;
LL a[100005], b[100005], q;

int main()
{
	scanf("%lld%lld%lld", &A, &B, &Q);
	for (int i = 1; i <= A; i++)
		scanf("%lld", &a[i]);
	for (int i = 1; i <= B; i++)
		scanf("%lld", &b[i]);
		
	sort(a+1, a+A+1);// 别忘sort
	sort(b+1, b+B+1);
		
	while (Q--)// 查询次数
	{
		scanf("%lld", &q);// 每次的位置
		LL sa = lower_bound(a+1, a+A+1, q) - a;// 最靠近的神社
		LL sb = lower_bound(b+1, b+B+1, q) - b;// 最靠近的寺庙
		LL ans = 9223372036854775807;// 防被卡（笑
		if (sa <= A && sb <= B)// 左神社左寺庙
			ans = min(ans, max(a[sa] - q, b[sb] - q));
		if (sa > 1 && sb > 1)// 右神社右寺庙
			ans = min(ans, max(q - a[sa-1], q - b[sb-1]));
		if (sa <= A && sb > 1)// 左神社右寺庙
			ans = min(ans, a[sa] - b[sb-1] + min(a[sa] - q, q - b[sb-1]));
		if (sa > 1 && sb <= B)// 右神社左寺庙
			ans = min(ans, b[sb] - a[sa-1] + min(q - a[sa-1], b[sb] - q));
		printf("%lld\n", ans);
	}
	return 0;
}
```

---

### 题解 3：[ABC119D] Lazy Faith题解

- 作者：CCX_CoolMint（UID 570770）
- 发布时间：2024-10-16 21:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a4ufahzx

关于这道题，题解区全都是二分的做法，在这里我提供一个不需要二分的方法且非常好理解！

首先我们考虑一个坐标如何达到目标，即前往一家神社和一家寺庙。发现最优情况只有可能是如下四种情况之一：

- 前往该坐标左侧的神社和左侧的寺庙
- 前往该坐标右侧的神社和左侧的寺庙
- 前往该坐标左侧的神社以后，立马折回，向右前往该坐标右侧的寺庙**或**前往该坐标右侧的寺庙以后，立马折回，向左前往该坐标左侧的神社
- 前往该坐标左侧的寺庙以后，立马折回，向右前往该坐标右侧的神社**或**前往该坐标右侧的神社以后，立马折回，向左前往该坐标左侧的寺庙

这是显然的。那么对于这四种情况，它们所花费的移动距离是多少？令左侧神社为 $Ls$，左侧寺庙为 $Lt$，右侧神社为 $Rs$，右侧寺庙为 $Rt$。$X$ 表示一座神社或一座寺庙与该坐标的距离，那么对应的四种情况的移动距离如下：

- $max(X_{Ls},X_{Lt})$
- $max(X_{Rs},X_{Rt})$
- $min(2X_{Ls}+X_{Rt},2X_{Rt}+X_{Ls})$
- $min(2X_{Lt}+X_{Rs},2X_{Rs}+X_{Lt})$

这样就做完了。时间复杂度瓶颈在排序，为 $O(n log n)$，其中 $n=A+B+Q$.

关于具体实现，可以先将所有的坐标（包括神社、寺庙以及询问三种类型的坐标）做上标记（标记他们属于什么类型的坐标），再进行排序。之后对于每一个询问类型的坐标，从前往后、从后往前遍历两遍，找到它们左侧、右侧的神社、寺庙。然后像上面一样计算他们所需要的移动距离，四种情况取最小值即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
ll a,b,q,la,lb,ra,rb,ans;
struct node
{
	ll id,x;
	char op;
}c[1001000];
struct node2
{
	ll la,lb,ra,rb;
}tj[1001000];
bool cmp(node u,node v)
{
	return u.x<v.x;
}
int main()
{
	cin>>a>>b>>q;
	for(int i=1;i<=a;i++) cin>>c[i].x,c[i].op='A';
	for(int i=a+1;i<=a+b;i++) cin>>c[i].x,c[i].op='B';
	for(int i=a+b+1;i<=a+b+q;i++)
	{
		cin>>c[i].x;
		c[i].id=i-a-b;
	}
	sort(c+1,c+1+a+b+q,cmp);
	for(int i=1;i<=a+b+q;i++)
	{
		if(!c[i].id)
		{
			if(c[i].op=='A') la=c[i].x;
			else lb=c[i].x;
		}
		else
		{
			if(la) tj[c[i].id].la=c[i].x-la;
			else tj[c[i].id].la=-1;
			if(lb) tj[c[i].id].lb=c[i].x-lb;
			else tj[c[i].id].lb=-1;
		}
	}
	for(int i=a+b+q;i>=1;i--)
	{
		if(!c[i].id)
		{
			if(c[i].op=='A') ra=c[i].x;
			else rb=c[i].x;
		}
		else
		{
			if(ra) tj[c[i].id].ra=ra-c[i].x;
			else tj[c[i].id].ra=-1;
			if(rb) tj[c[i].id].rb=rb-c[i].x;
			else tj[c[i].id].rb=-1;
		}
	}
	for(int i=1;i<=q;i++)
	{
		ans=LLONG_MAX;
		if(tj[i].la!=-1&&tj[i].lb!=-1) ans=min(ans,max(tj[i].la,tj[i].lb));
		if(tj[i].ra!=-1&&tj[i].rb!=-1) ans=min(ans,max(tj[i].ra,tj[i].rb));
		if(tj[i].la!=-1&&tj[i].rb!=-1) ans=min(ans,min(tj[i].la*2+tj[i].rb,tj[i].rb*2+tj[i].la));
		if(tj[i].ra!=-1&&tj[i].lb!=-1) ans=min(ans,min(tj[i].ra*2+tj[i].lb,tj[i].lb*2+tj[i].ra));
		cout<<ans<<endl;
	}
	return 0;
}
```

---

### 题解 4：题解 AT4303 【[ABC119D] Lazy Faith】

- 作者：Black_Porridge（UID 200060）
- 发布时间：2020-11-15 17:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0jwpegl7

~~在whk的追杀下仓促写下此题解~~

## 解题思路：

我认为本题的关键步骤有两个：

- 分别查找起点左边和右边最靠近起点的神社和寺庙；
- 分类讨论行走的情况。

第一个问题很好解决。由于此题的数据可能到达 $10^5$ 数量级，所以显然我们不能使用 $O(n^2)$ 的爆力查找，而应该运用二分查找，使程序的时间复杂度降至 $O(n$ $logn)$ 。这里我们可以使用 $lower$_ $bound$ 函数查找到起点右侧最靠近它的寺庙 $x_i$ 和神社 $y_j$，而左侧最靠近它的寺庙和神社自然就是 $x_{i-1}$ 和$y_{j-1}$了。

第二个问题可以分四种情况讨论：社左庙左；社左庙右；社右庙左；社右庙右。我们只需保证在起点左侧的寺庙或者神社的下标大于 $0$ ，右侧的小于等于 $a$ 或者 $b$ 即可。具体实现可参照代码。

## 代码：

```
#include <iostream>
#include <algorithm>
#include <cstdio>
#include <cmath>
using namespace std;
const int N = 1e5 + 10;

int a, b, q, maxx, maxy;

long long x[N], y[N];

int main()
{
	cin >> a >> b >> q;
	for(int i = 1; i <= a; i++)
		cin >> x[i];
	for(int i = 1; i <= b; i++)
		cin >> y[i];
	sort(x + 1, x + a + 1);
	sort(y + 1, y + b + 1); 
	for(int i = 1; i <= q; i++)
	{
		long long k, ans = 9e18;
		cin >> k;
		int x1 = lower_bound(x + 1, x + a + 1, k) - x, y1 = lower_bound(y + 1, y + b + 1, k) - y;
		//l x l y
		if(x1 > 1 and y1 > 1)
		ans = min(ans, k - min(x[x1 - 1], y[y1 - 1]));
		//l x r y
		if(y1 <= b and x1 > 1)
		ans = min(ans, min(k - x[x1 - 1], y[y1] - k) + abs(x[x1 - 1] - y[y1]));
		//l y r x
		if(x1 <= a and y1 > 1)
		ans = min(ans, min(x[x1] - k, k - y[y1 - 1]) + abs(x[x1] - y[y1 - 1]));
		//r x r y
		if(x1 <= a and y1 <= b)
		ans = min(ans, max(x[x1] - k, y[y1] - k));
		cout << ans << endl;
		 
	} 
	return 0;
 }

---

