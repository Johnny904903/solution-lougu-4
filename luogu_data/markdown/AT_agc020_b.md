# AT_agc020_b [AGC020B] Ice Rink Game

- 难度：提高+/省选−（difficulty=4）
- 标签：递推, 二分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：524288 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc020_b

## 题目描述

在滑冰场上，一名大人主持和 $N$ 名小孩进行游戏。游戏分为 $K$ 轮，第 $i$ 轮主持人会说：

- 请组成 $A_i$ 人的小组！

然后，尚未被淘汰的小孩会尽量多地组成每组有 $A_i$ 人的小组。每个人只能加入一个小组。不能加入小组的小孩会被淘汰，其他人进入下一轮。可能出现某一轮没有人被淘汰的情况。

最终，即第 $K$ 轮后，剩下 $2$ 个人，他们成为胜者。

你得到了 $A_1, A_2, \ldots, A_K$ 的值，但并不知道 $N$ 的具体值。请你推测游戏开始时小孩的人数 $N$ 可能的最小值和最大值。或者，判断不存在可能的 $N$。

## 输入格式

输入从标准输入按以下格式给出：

> $K$ $A_1$ $A_2$ $...$ $A_K$

## 输出格式

请输出可能的 $N$ 的最小值和最大值，中间用一个空格隔开。如果不存在可能的 $N$，仅输出 $-1$。

## 样例

### 样例输入 #1

```text
4
3 4 3 2
```

### 样例输出 #1

```text
6 8
```

### 样例输入 #2

```text
5
3 4 100 3 2
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
10
2 2 2 2 2 2 2 2 2 2
```

### 样例输出 #3

```text
2 3
```

## 提示

### 限制条件

- $1 \leq K \leq 10^5$
- $2 \leq A_i \leq 10^9$
- 所有输入值均为整数。

### 样例解释 1

例如，游戏开始时有 $6$ 个小孩时，游戏过程如下：

- 第 $1$ 轮，$6$ 个小孩组成两个 $3$ 人小组，无人淘汰。
- 第 $2$ 轮，$6$ 个小孩组成一个 $4$ 人小组，有 $2$ 人被淘汰。
- 第 $3$ 轮，$4$ 个小孩组成一个 $3$ 人小组，有 $1$ 人被淘汰。
- 第 $4$ 轮，$3$ 个小孩组成一个 $2$ 人小组，有 $1$ 人被淘汰。
- 最后剩下的两个人获胜。

### 样例解释 2

这种情况不存在。例如，如果游戏开始时小孩人数不足 $100$ 人，在第 $3$ 轮所有人都会被淘汰。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_agc020_b [AGC020B] Ice Rink Game

- 作者：czh___（UID 1123452）
- 发布时间：2026-08-02 21:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/u24ugpro

### 题意
初始有 $n$ 个人，每次经过 $a_i$ 时，设当前还剩下 $x$ 个人，会保留 $\lfloor\frac{x}{a_i}\rfloor\times a_i$ 人，要求最后刚好剩 $2$ 人，求 $n$ 的最小值和最大值或者输出 `-1` 表示无解。
### 题解
容易发现，第 $i$ 轮后留下的人数一定是 $a_i$ 的倍数，又因为 $2\le a_i\le10^9$，所以只有当 $a_n=2$ 时才可能有解，特判即可。

继续分析，如果最后的答案为 $minn$ 和 $maxn$，容易发现，对于任意的 $x(minn\le x\le maxn)$ 都是可以满足条件的，所以最后的答案一定是个区间。

进一步思考，因为 $a_n=2$，所以最后传给 $a_n$ 的数不是 $2$ 就是 $3$，这让我们想到要逆着递推，往前传一个区间，初始时 $l=2$，$r=3$，当某个时刻 $l>r$，直接输出无解即可。

接下来考虑如何递推，假设 $1<i<n$ 且后 $n-i$ 个已经推完了（因为第 $n$ 个的 $l$ 和 $r$ 已经确定了），现在到了第 $i$ 个，也就是说现在我们要找一个区间，使区间内的每一个数 $x$ 都满足 $l\le\lfloor\frac{x}{a_{i-1}}\rfloor\times a_{i-1}\le r$，化简得：
$$\frac{l}{a_{i-1}}\le \lfloor\frac{x}{a_{i-1}}\rfloor\le \frac{r}{a_{i-1}}$$
因为 $\lfloor\frac{x}{a_{i-1}}\rfloor$ 一定是整数，所以我们可以对上面的式子变形，可以得到：
$$\lceil\frac{l}{a_{i-1}}\rceil\le \lfloor\frac{x}{a_{i-1}}\rfloor\le\lfloor\frac{r}{a_{i-1}}\rfloor$$
现在左右都可以算了，那么 $\lfloor\frac{x}{a_{i-1}}\rfloor$ 的上下界就固定了，容易得到 $x$ 的取值范围：$\lceil\frac{l}{a_{i-1}}\rceil\times a_{i-1}\le x\le \lfloor\frac{r}{a_{i-1}}\rfloor\times a_{i-1}+a_{i-1}-1$（因为是下去整，所以 $x$ 可以取到它的下一个倍数减一），不难发现，$x$ 的范围就是要往下传的 $l$ 和 $r$。
### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[100010],l=2,r=3; // i = n 时的情况
int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++)
        cin>>a[i];
    if(a[n]>2){ // 特判
        cout<<-1;
        return 0;
    }
    for(int i=n-1;i>=1;i--){
        int ll=ceil(l*1.0/a[i]),rr=r/a[i]; // 计算 x 的左右边界
        l=ll*a[i]; // 新的左边界
        r=rr*a[i]+a[i]-1; // 新的右边界
        if(l>r){ // 特判
            cout<<-1;
            return 0;
        }
    }
    cout<<l<<" "<<r;
    return 0;
}
```
拜拜！

---

### 题解 2：[AGC020B] Ice Rink Game 题解

- 作者：Ender_NaCl（UID 245959）
- 发布时间：2023-06-16 22:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vpyarhrv

一道简单的递推，标的绿题，大概只有橙或黄（虽然有些细节卡了我好几次）。

已知最后还剩 $2$ 人，求初始人数，考虑逆向推。

由于最终的答案是一个 $[l,r]$ 区间，所以可以考虑**求出经过每个 $a_i$ 前能取到的人数的区间 $[l,r]$，进行递推**。

于是就抽离出了一个小的问题，**已知经过 $a_i$ 后能取到的人数区间为 $[L,R]$，求经过 $a_i$ 前能取到的人数区间 $[l,r]$**。

稍微思考一下，不难想出， $l = a_i \times p$ 以及 $r = a_i \times (q + 1) - 1$ 

![](https://cdn.luogu.com.cn/upload/image_hosting/cdbkych2.png)

考虑几种无解情况：

- $R < a_i$，这不用多说

- $[L,R]$ 被夹在 $a_i$ 的两个倍数之间，暂且叫它特殊情况吧，待会特判一下

除去这两种，容易算出：

$p = \left\lceil\dfrac{L}{a_i}\right\rceil$

$q = \left\lfloor\dfrac{R}{a_i}\right\rfloor$

- 对于特殊情况，根据上式算出 $p$，$q$ 后必有 $p > q$，舍去即可

上代码

```cpp
#include <iostream>

using namespace std;

const int N = 100010;     
long long a[N],l[N],r[N];

int main()
{
	int n,i;
	cin>>n;
	for(i = n;i >= 1;i--) cin>>a[i]; //逆向存储方便递推 
	l[0] = r[0] = 2;
	for(i = 1;i <= n;i++)
	{
		if(r[i - 1] < a[i]) break;
		long long p = l[i - 1] / a[i] + (l[i - 1] % a[i] != 0?1:0),q = r[i - 1] / a[i];
		if(p > q) break;
		l[i] = p * a[i];
		r[i] = (q + 1) * a[i] - 1;
	}
	if(l[n] == 0) cout<<-1;
	else cout<<l[n]<<' '<<r[n];
	return 0;
}
```

---

### 题解 3：【题解】AT3856 [AGC020B] Ice Rink Game

- 作者：Dimly_dust（UID 316896）
- 发布时间：2020-03-27 20:21
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/e4gi2ezk

- 算法：**分治 $\&$ 递推**

- $L_i,R_i$表示第$i$轮过后的最小人数和最大人数。

- 令$X_i,Y_i$表示区间$[L_i,R_i]$中最小的$a_i$倍数和最大的$a_i$倍数。

所以得递推式如下：

$
\begin{cases} 
L_{i-1}=X_i\\
R_{i-1}=Y_i+a_i-1\\
X_i=\frac{L_i}{a_i}\\
Y_i=\frac{R_i}{a_i}\\
\end{cases}$

其中$X_i$为上取整，$Y_i$为下取整。

**最终答案为：$L_0,R_0$。**

所以可得代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
long long lef=2,rig=2;
int n,ans[100010];
int main()
{
	cin>>n;
	for(int i=1; i<=n; i++)
	{
		cin>>ans[i];
	}
	for(int i=n; i>=1; i--)
	{
		lef=((lef-1)/ans[i]+1)*ans[i];
		rig=rig/ans[i]*ans[i]+ans[i]-1;
	}
	if(lef>rig)cout<<-1;
	else cout<<lef<<" "<<rig;
	return 0;
}
```

---

### 题解 4：题解：AT_agc020_b [AGC020B] Ice Rink Game

- 作者：Genka（UID 1218883）
- 发布时间：2026-08-02 21:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xortfhq8

:::info[题意]
有 $k$ 个小朋友，一共进行 $k$ 轮游戏，每次游戏会进行分组，每组人数为 $a_i$ 个，没有分到小组的就淘汰，最后剩下两个人，让你求总人数的最大值和最小值。
如果不可能剩下两个人就输出 $-1$。
:::

::::info[题解]{open}
我们要求总人数也就是初始人数，又考虑到最后还剩下两个人，不难想到倒推。

由于是求最小值和最大值，我们不难想到求一个区间 $[L, R]$ 为总人数，这个区间怎么求？
显然，我们从后往前递推当前的区间 $[L, R]$，我们最初初始化为 $[2, 2]$，这是确定的。
我们先算 $L$。我们稍微想一下就会推出：$L=\lceil\frac{L}{a_i}\rceil \times a_i$。
至于 $R$，显然，它不能到 $(\lfloor\frac{R}{a_i}\rfloor+1) \times a_i$，那么就是 $(\lfloor\frac{R}{a_i}\rfloor+1) \times a_i-1$ 了。

但是，还没完，我们要特判无解输出 $-1$ 的情况：

1. $a_k \gt 2$，最后剩的一定是 $a_k$ 的倍数，因此显然无解。
2. 在递推过程中 $L \gt R$，也显然无解。

那么这道题就做完了。
:::success[AC code]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int k, a[100010], L = 2, R = 2;
signed main() {
    cin >> k;
    for (int i = 1; i <= k; i ++)
        cin >> a[i];
    if (a[k] > 2)
        return cout << -1, 0;
    for (int i = k; i >= 1; i --) {
        int l = ceil(L * 1.0 / a[i]);
        int r = R / a[i];
        L = l * a[i];
        R = r * a[i] + a[i] - 1;
        if (L > R)
            return cout << -1, 0;
    }
    cout << L << ' ' << R;
    return 0;
}
```
:::
::::

:::warning[注意]
要开 `long long`！
:::

---

### 题解 5：题解：AT_agc020_b [AGC020B] Ice Rink Game

- 作者：YBLI（UID 1793040）
- 发布时间：2026-07-20 21:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vctsph87

# 题解：AT_agc020_b [AGC020B] Ice Rink Game
## 题目大意
 $n$ 个人进行游戏，每轮只保留最大的 $a[i]$ 倍数的人，最后一轮过后剩余 $2$ 人，输出最小的人数 $l$ 和最大的人数 $r$，或输出 $−1$。
## 题目思路
这道题可以反向模拟推导出答案。  
设当前人数 $x$，每组 $a$ 人。  
淘汰零散小孩后剩余：$y = a\cdot \lfloor \tfrac{x}{a} \rfloor$。  
$y$ 是不超过 $x$ 的最大 $a$ 的倍数。  
以此推出：$y \le x \le y+a-1,\ x\equiv y \pmod a$。  
以此来倒推出答案。  
如果最小值大于最大值，肯定出错。
## code:
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
ll a[1000005],k,l,r;
int main(){
	cin>>k;
	for(int i=1;i<=k;i++){
		cin>>a[i];
	}
	l=2,r=2;
	for(int i=k;i>=1;i--){
		int modl=l%a[i];
		int modr=r%a[i];
		r+=a[i]-modr-1;
		if(modl!=0) l+=a[i]-modl;
		if(a[i]-modl>l){
			cout<<-1;
			return 0;
		}
		if(l>r){
			cout<<-1;
			return 0;
		}
	}
	cout<<l<<' '<<r;
}
```

---

### 题解 6：题解：AT_agc020_b [AGC020B] Ice Rink Game

- 作者：残阳如血（UID 726139）
- 发布时间：2025-09-15 16:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/x2lkcd1w

递推？不会。

注意到 $K \le 10^5$，启示可以使用带 $\log$ 的算法。

容易注意到答案具有可二分性。

::::info[可二分性证明]{open}
用类似递归的思想来证明。

假设当前正在进行第 $i$ 轮游戏，而人数分别为 $s,t(s\ge t)$。

在游戏结束后，人数变化为
$$
\begin{aligned}
s&\to \left\lfloor\dfrac{s}{a_i}\right\rfloor a_i\\
t&\to \left\lfloor\dfrac{s}{a_i}\right\rfloor a_i
\end{aligned}
$$

不妨令 $f_i(x)=\left\lfloor\dfrac{x}{a_i}\right\rfloor a_i$，可以证明 $f_i(x)$ 在全局满足单调不降。

:::info[证明 $f_i(x)$ 单调不降]
由于题目保证 $a_i>0$，所以只在这种情况下讨论。

在 $x$ 变大时，$\dfrac{x}{a_i}$ 变大。又由于高斯函数（即向下取整函数）时单调不降的，故 $\left\lfloor\dfrac{x}{a_i}\right\rfloor$ 是单调不降的。乘上一个正数不会改变增减性。

$\Box$

感兴趣的可以来 [AGC020B 示意](https://www.desmos.com/calculator/gjkzjks3zh?lang=zh-CN) 来看 $f_i(x)$ 的图像，可以发现和高斯函数的图像是相似的。
:::

由于 $s\ge t$，那么 $f_i(s)\ge f_i(t)$，那么下一轮游戏中仍然保持着相同的偏序关系。

然后一直进行下去，使用满足前者不小于后者，故单调性成立，可以二分。

::::

那么我们二分两次，第一次找到最小的使剩余人数 $\ge 2$ 的初始人数，第二次找到最大的使剩余人数 $\le 2$ 的初始人数，两者中间的部分就是答案区间。注意答案可能为 $\varnothing$，需要特判。

时间复杂度 $O(k\log V)$，其中 $V$ 是值域大小。

[AC Link](https://atcoder.jp/contests/agc020/submissions/69366202)。

---

### 题解 7：题解：AT_agc020_b [AGC020B] Ice Rink Game

- 作者：Roy_Kafe（UID 553659）
- 发布时间：2025-06-18 15:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x2cp1j79

虽然说复杂度多了一个 $\log$，但是完全不需要思考。

定义函数 $f(x)$ 表示初始有 $x$ 人，执行完题目中所述游戏后剩下的人数。

对于两个数字 $x, y$，若 $x < y$，则有 $f(x) \leq f(y)$，原因是任意一次减员后原来更多的人群不会变成（严格）更少的那一群。

那么 $f$ 函数单调不降，二分出 $f(x) = 2$ 的 $x$ 对应的区间即可。

```cpp
 /* NE_Cat 4.3 */
#include <bits/stdc++.h>
#define lowbit(x) ((x) & (-(x)))
using namespace std;

const int N = 100010;
int n; long long a[N], res[2] = {-1, -1};
inline long long check(long long x)
{
	for(int i = 1; i <= n; ++i) x = x / a[i] * a[i];
	return x;
}

int main()
{
//	freopen("text.in", "r", stdin);
//	freopen("prog.out", "w", stdout);
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for(int i = 1; i <= n; ++i) cin >> a[i];
	long long l = 1, r = 1e18;
	while(l <= r)
	{
		long long mid = (l + r) >> 1;
		if(check(mid) <= 2) res[1] = mid, l = mid + 1;
		else r = mid - 1;
	}
	l = 1, r = 1e18;
	while(l <= r)
	{
		long long mid = (l + r) >> 1;
		if(check(mid) >= 2) res[0] = mid, r = mid - 1;
		else l = mid + 1;
	}
	if(check(res[0]) == 2) cout << res[0] << " " << res[1] << '\n';
	else cout << -1 << '\n';
	return 0;
}
/*

*/
```

---

### 题解 8：AT_agc020_b [AGC020B] Ice Rink Game 题解

- 作者：_zhx（UID 784712）
- 发布时间：2023-11-01 19:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b83v4zab

# AT_agc020_b [AGC020B] Ice Rink Game 题解

## 题目大意

$n$ 个人进行游戏，每轮只保留最大的 $a[i]$ 倍数的人，最后一轮过后剩余 $2$ 人，输出最小的 $l_i$ 和最大的 $r_i$，或输出 $-1$。

### 题目思路

我们分别用 $l_i$ 和 $r_i$ 表示 $i$ 轮后的最大人数。

设 $x_i$ 和 $y_i$ 为 $l_i\sim r_i$ 中最小的 $a[i]$ 的倍数和最大的 $a[i]$ 的倍数。

得出以下式子：

$l_{i-1}=\left\lceil\ x_i \right\rceil$；

$r_{i-1}=\left\lfloor\ y_i+a_i-1 \right\rfloor$；

$\left\lceil\ x_i \right\rceil=l_i \div a_i$；

$\left\lfloor\ y_i \right\rfloor=r_i \div a_i$；

最后，答案是 $l_0$ 和 $r_0$。

所以，我们**不需要用数组**。

code：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+10;
long long n,a[N],l=2,r=2;
int main()
{
	cin>>n;
	for(int i=n;i>=1;i--) cin>>a[i];
	for(int i=1;i<=n;i++)
	{
		l=((l-1)/a[i]+1)*a[i];
		r=r/a[i]*a[i]+a[i]-1;
	}
	if(l>r) cout<<"-1\n",exit(0);
	cout<<l<<' '<<r;
	return 0;
}

```

---

