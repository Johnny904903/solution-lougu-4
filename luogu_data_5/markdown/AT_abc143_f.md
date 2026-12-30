# AT_abc143_f [ABC143F] Distinct Numbers

- 难度：提高+/省选−（difficulty=5）
- 标签：二分, 前缀和, 双指针 two-pointer
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc143_f

## 题目描述

高桥君有 $N$ 张卡片。第 $i$ 张卡片上写着整数 $A_i$。

高桥君会选择一个整数 $K$，然后重复以下操作若干次：

- 选择恰好 $K$ 张上面写着互不相同整数的卡片，并吃掉它们（被吃掉的卡片会消失）。

对于每个 $K=1,2,\ldots,N$，请你求出最多可以进行多少次上述操作。

## 输入格式

输入以以下格式从标准输入读入：

> $N$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

请输出 $N$ 个整数。第 $t$ 个数表示 $K=t$ 时最多可以进行的操作次数。

## 样例

### 样例输入 #1

```text
3
2 1 2
```

### 样例输出 #1

```text
3
1
0
```

### 样例输入 #2

```text
5
1 2 3 4 5
```

### 样例输出 #2

```text
5
2
1
1
1
```

### 样例输入 #3

```text
4
1 3 3 3
```

### 样例输出 #3

```text
4
1
0
0
```

## 提示

## 限制条件

- $1 \leq N \leq 3 \times 10^5$
- $1 \leq A_i \leq N$
- 输入均为整数

## 样例解释 1

当 $K=1$ 时，可以如下进行操作：
- 选择第 1 张卡片并吃掉
- 选择第 2 张卡片并吃掉
- 选择第 3 张卡片并吃掉

当 $K=2$ 时，可以如下进行操作：
- 选择第 1 张卡片和第 2 张卡片并吃掉

当 $K=3$ 时，无法进行操作。请注意不能同时选择第 1 张卡片和第 3 张卡片。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_abc143_f [ABC143F] Distinct Numbers

- 作者：pipilong2024（UID 1258210）
- 发布时间：2026-03-14 10:58
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/74s8m0dl

>本题解复杂度为 $O(N \log N)$，不保证最优，但适合新手。
### 前言
打完有十分钟手都还是抖的。  
校周赛最后一题放了这道题，较早时间想到了正解，细节调了好久没调对，最后十分钟静下心来一点一点模拟，终于调对了，查了查原题一看发现是蓝题，有点小激动，第一次场切蓝题（我似乎场切绿的次数都不超过五次），尽管是 IOI 赛制。
### 题目大意
给定一个有 $N$ 个元素序列 $A$，对于每一个正整数 $K(1 \le k \le n)$，求**最多**可以完成多少次操作（每个询问之间相互独立）。

一次操作定义为从序列内取出 $K$ 个不相同的数（取出后就消失了不会放回去）。
### 题目分析
先看数据范围 $N \le 3 \times 10^5$，显然算法复杂度不能超过 $N\log N$，但是不可避免地我们需要枚举 $K$，所以要么在线以 $\log N$ 的复杂度内求出答案或是离线统一求解。  
在本题中，第一种方式更容易实现。

注意到答案只与每种数字出现的个数有关，所以我们只存储一个数出现次数即可，而不在乎原先的数是什么。

下面为了方便表示，我们定义 $\operatorname{cnt}$ 表示原序列中**不同的数**的个数，$b$ 序列是将原序列中**所有数出现的次数降序排列**后得到的序列。  
举个例子，假设原序列是 $\{1,1,4,5,1,4\}$，显然 `1` 出现了 $3$ 次，`4` 出现了 $2$ 次，`5` 出现了 $1$ 次，所以 $\operatorname{cnt}=3,b=\{3,2,1\}$。

先考虑 $K$ 不同值的答案。

- $K>\operatorname{cnt}$，显然答案为 $0$，凑不出多于 $\operatorname{cnt}$ 个不同的数。
- $K=\operatorname{cnt}$，答案为所有数字中出现次数最少的数字的出现次数（~~是不是很拗口我也这么觉得，无奈笔者文凭有限只能这么表达了，您如果有更简洁的表达方式欢迎提出改~~），即 $b_{\operatorname{cnt}}$。
- $K=\operatorname{cnt}-1$，这一步非常关键，建议读者先尝试自行推导。
  - 若 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}}{1} \le b_{\operatorname{cnt}-2}$，则答案为 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}}{1}$（显然该式可以化简，但是我特地将其变形成这样可以方便瞪出正解）。每次取数时优先取 $b$ 序列前 $K$ 个数，当 $b_K$（即 $b_{\operatorname{cnt}-1}$） 取完后，用 $b_{\operatorname{cnt}}$ 代替。可以证明，当 $b_{\operatorname{cnt}}$ 取完之前，其余 $K-1$ 个数一定还未取完，当 $b_{\operatorname{cnt}}$ 取完后，就凑不出 $K$ 个不同的数，无法再取了。
  - 若 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}}{1} \gt b_{\operatorname{cnt}-2}$ 且 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+b_{\operatorname{cnt}-2}}{2} \le b_{\operatorname{cnt}-3}$，则答案为 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+b_{\operatorname{cnt}-2}}{2}$。与上面类似，当 $b_{\operatorname{cnt}-1}$ 或 $b_{\operatorname{cnt}-2}$ 取完后，就用 $b_{\operatorname{cnt}}$ 补上。
    :::warning[这是一个警告]
      需要注意的是，“真正合法”的取法并不是优先将 $b_{\operatorname{cnt}-1}$ 和 $b_{\operatorname{cnt}-2}$ 取完后再用 $b_{\operatorname{cnt}}$ 代，这样会导致后面可能出现两数相同（都为 $b_{\operatorname{cnt}}$ 原先的数）。
 
    但是可以证明是存在一种取法使得答案为 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+b_{\operatorname{cnt}-2}}{2}$ 的，具体取法读者可以自行思考或是查阅资料。
 
    虽然本题并没有要求输出方案，但上面是一个极其容易想错的点，所以我特地提了一嘴。
    :::
  - 若 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+b_{\operatorname{cnt}-2}}{2} \gt b_{\operatorname{cnt}-3}$ 且 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+b_{\operatorname{cnt}-2}+b_{\operatorname{cnt}-3}}{3} \le b_{\operatorname{cnt}-4}$，则答案为 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+b_{\operatorname{cnt}-2}+b_{\operatorname{cnt}-3}}{3}$。不做解释，建议自行理解。
  - $\dots$
  - 若 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+\dots+b_{\operatorname{X}+1}}{\operatorname{K}-\operatorname{X}} \gt b_{\operatorname{X}}$ 且 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+\dots+b_{\operatorname{X}+1}+b_{\operatorname{X}}}{\operatorname{K}-\operatorname{X}+1} \le b_{\operatorname{X}-1}$，则答案为 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+\dots+b_{\operatorname{X}+1}+b_{\operatorname{X}}}{\operatorname{K}-\operatorname{X}+1}$，这是一个通式，适用于任意的 $K$。

- $K=\operatorname{cnt}-2$，大体与上面相同，读者可以自行理解。
  - $\dots$
  - 若 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+\dots+b_{\operatorname{X}+1}}{\operatorname{K}-\operatorname{X}} \gt b_{\operatorname{X}}$ 且 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+\dots+b_{\operatorname{X}+1}+b_{\operatorname{X}}}{\operatorname{K}-\operatorname{X}+1} \le b_{\operatorname{X}-1}$，则答案为 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+\dots+b_{\operatorname{X}+1}+b_{\operatorname{X}}}{\operatorname{K}-\operatorname{X}+1}$。

- $\dots$

- $K = 1$，显然答案为 $N$，每一次随便取一个数即可，带入上面通式，也可以理解为 $X=1$。

重新结合上面的式子，可以发现问题变为了通过将 $b$ 序列内后 $\operatorname{cnt}-\operatorname{K}$ 个数加到前 $\operatorname{K}$ 个数上，使得前 $\operatorname{K}$ 个数里最小的数最大。  
也就是我们需要找到最小的 $X$，使得 $\frac{b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+\dots+b_{\operatorname{X}+1}+b_{\operatorname{X}}}{\operatorname{K}-\operatorname{X}+1} \le b_{\operatorname{X}-1}$，由于分数不好计算，化简，即 $b_{\operatorname{cnt}}+b_{\operatorname{cnt}-1}+\dots+b_{\operatorname{X}+1}+b_{\operatorname{X}} \le b_{\operatorname{X}-1} \times (\operatorname{K}-\operatorname{X}+1)$。不等式左边那一坨可以用前缀和优化，同时整体具备单调性，找 $X$ 可以二分答案。

这样总时间复杂度就是 $O(N \log N)$，其它的细节可以参考代码。
### Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn = 3e5 + 10;
int n, b[maxn], s[maxn];
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for (int i = 1, x; i <= n; i++) cin >> x, b[x]++;
	sort(b + 1, b + n + 1, greater<>()); //降序排序
	/*
	这里可能需要说明一下，b 数组一开始的下标是值域，值表示出现次数。
	排序后下标就乱了，仅是按值降序排序。
	由于我们并不在乎每个元素实际的值，所以这样的操作是可取的。
	*/
	int cnt = n;
	for (int i = 1; i <= n; i++) {
		if (b[i]) continue;
		cnt = i - 1;
		break;
	}
	//统计不同的个数，由于 b 数组后端一定是一堆 0（即某数为出现），所以一旦找到 0 就可以直接 break
	for (int i = 1; i <= cnt; i++) s[i] = s[i - 1] + b[i]; //预处理前缀和
	for (int k = 1; k <= n; k++) {
		if (k > cnt) {
			cout << "0\n";
			continue;
		}
		int l = 2, r = k, ans = 1; //ans 就是上文中的 X
		while (l <= r) {
			int mid = (l + r) >> 1;
			if (s[cnt] - s[mid - 1] <= b[mid - 1] * (k - mid + 1)) ans = mid, l = mid + 1;
			else r = mid - 1;
		}//运用上面的式子二分 
		cout << (s[cnt] - s[ans - 1]) / (k - ans + 1) << "\n";
	}
	return 0;
}
```
### 后记
第一次把一个自己一眼看出正解的题的题解写的这么详细。

现在静下心来，这题似乎难度只有中绿上绿，我终是没有自己想象的那么强，但那天早上最后几分钟通过后查到原题是蓝的激动感，现在仍记忆犹新。

---

### 题解 2：[ABC143F] Distinct Numbers

- 作者：yemuzhe（UID 726577）
- 发布时间：2023-12-21 20:09
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/20u92kyw

[题目传送门](/problem/AT_abc143_f)

### 解法

这里给出一种严格线性做法。

观察到答案只和原数字出现的次数相关，使用 $cnt _ i$ 统计原数字 $i$ 的出现次数。

继续发掘性质。发现如果取了 $x$ 次，那么对于任意 $cnt _ i$，它最多且可以被取 $\min \{cnt _ i, x\}$ 次。

*（可略过）*必要性是显然的。至于充分性，对于每个 $i$，我们考虑对于当前取的数个数最少的 $\min \{cnt _ i, x\}$ 次，都让它们取一个 $i$。

这样就保证了当前取的数的个数最多的和最少的相差不超过 $1$，这样显然保证方案合法且最优。

---

对于 $\min \{cnt _ i, x\}$，可以分类讨论：

1. 如果 $cnt _ i \le x$，则它们总共被取的次数为 $\sum _ {cnt _ i \le x} cnt _ i$。
2. 否则，它们总共被取次数为 $\sum _ {cnt _ i > x} x = k \sum _ {cnt _ i > x} 1$。

这分别是前缀和与后缀和的形式。

我们可以处理出每个 $cnt _ i$ 分别出现了多少次（套娃），记为 $ccnt _ i$。

令 $pcnt _ x = \sum _ {i = 1} ^ x ccnt _ i \cdot i$，$scnt _ x = \sum _ {i = x + 1} ^ n ccnt _ i$（这里的 $i$ 其实相当于上文的 $cnt _ i$），则总共被取次数为 $f (x) = pcnt _ x + k \cdot scnt _ {x + 1}$。

---

发现对于一组 $(k, x)$ 合法，当且仅当 $k \cdot x \le f (x)$（当前取走的次数不能超过总共可被取的次数）。

那怎么统计答案呢？其实不用二分，注意到随着 $k$ 的增大，答案会单调不增，可以考虑跑一遍双指针。

时间复杂度：$O (n)$。

### AC Code

```cpp
#include <cstdio>
#define N 300005
using namespace std;

int n, cnt[N], ccnt[N], pcnt[N], scnt[N];

// 取 x 次：s[x] + x * scnt[x + 1]
int calc (int x) {return pcnt[x] + x * scnt[x + 1];}

int main ()
{
	scanf ("%d", &n);
	for (int i = 1, x; i <= n; i ++) scanf ("%d", &x), cnt[x] ++;
	for (int i = 1; i <= n; i ++) ccnt[cnt[i]] ++;
	for (int i = 1; i <= n; i ++) pcnt[i] = pcnt[i - 1] + i * ccnt[i];
	for (int i = n; i; i --) scnt[i] = scnt[i + 1] + ccnt[i];
	for (int i = 1, ans = n; i <= n; i ++)
	{
		while (i * ans > calc (ans)) ans --;
		printf ("%d\n", ans);
	}
    return 0;
}
```

---

### 题解 3：AT_abc143_f题解

- 作者：Cx114514（UID 661641）
- 发布时间：2023-04-13 21:32
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/805k2n7b

## AT_abc143_f 题解

本题要求取的次数的最大值，不妨使用二分答案。

那如何设计二分条件呢？我们可以先进行一些简单的分析：

我们设从中取 $k$ 个互不相同的数字，可以取 $n$ 次。那么当一个数字的出现次数大于 $n$ 时，他最多只能被取到 $n$ 次（只因每次取出的数字互不相同），而出现次数小于等于 $n$ 时，都可以被取到。我们可以使用数组 $b$ 记录每个数字出现的次数，数组 $c$ 中记录每个出线次数对应的数字的出现次数之和，数组 $d$ 中记录每个出现次数对应的不同数字个数。那最终能被取到的数字个数即为 $\sum\limits_{i=1}^{k}$ $\mathit{c}_{i}$ $+$ $k\sum\limits_{i=k+1}^{n}$ $\mathit{d}_{i}$，中间的求和我们可以用前缀和优化，此时，如果这个数如果大于等于 $k$ $\times$ $n$ （总共要取的数字个数），则该次二分满足条件。

单次二分的时间复杂度是 $O$($\log$ $n$)，我们需要从 $1$ $\sim$ $n$ 枚举 $k$，总时间复杂度 $O$($n$ $\log$ $n$)。

下面贴上代码：
```cpp
#include <bits/stdc++.h>
using namespace std;

const int E = 3e5 + 5;

int n, k, a[E], b[E], c[E], d[E], e[E], f[E];

bool judge(int x, int y)
{
	int sum = e[x] + x * (f[n] - f[x]);
	return sum >= x * y;
}

int main()
{
	scanf("%d", &n);
	for (int i = 1; i <= n; i++)
	{
		scanf("%d", &a[i]);
		b[a[i]]++;
	}
	for (int i = 1; i <= n; i++)
	{
		c[b[i]] += b[i];
		d[b[i]]++;
	}
	for (int i = 1; i <= n; i++)//前缀和
	{
		e[i] = e[i - 1] + c[i];
		f[i] = f[i - 1] + d[i]; 
	}
	for (int i = 1; i <= n; i++)
	{
		int l = 0, r = n / i, mid, ans;
		while (l <= r)
		{
			mid = (l + r) / 2;
			if (judge(mid, i))
			{
				ans = mid;
				l = mid + 1;
			}
			else r = mid - 1;
		}
		printf("%d\n", ans);
	}
    return 0;
}

```
这样我们就愉快地 AC 了这道题了。

---

### 题解 4：ABC143F 题解

- 作者：liangbowen（UID 367488）
- 发布时间：2023-06-29 17:01
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/vqf4j1ug

## 前言

[题目传送门！](https://www.luogu.com.cn/problem/AT_abc143_f)

[更好的阅读体验？](https://www.cnblogs.com/liangbowen/p/17514668.html)

很有趣的题。提供一种和现有题解略微不同的做法。 

## 思路

突破点在于反着想。**当最多能取** $x$ **次时，每次我取的不同数字的数量，最多是多少**。

统计一下每个数字出现的次数 $cnt_i$。那么这个最多次数应为

$$\left\lfloor\dfrac{\sum\min(cnt_i, x)}x\right\rfloor$$

不妨设其为 $T(x)$，则 $[T(x+1) + 1, T(x)]$ 的答案都是 $x$。

于是直接求即可。唯一的问题是如何快速求 $T(x)$。发现所有 $T(i)$ 都得求出来，所以套个指针扫一遍即可，具体看代码。

线性复杂度。

## 代码

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
using namespace std;
const int N = 3e5 + 5;
int a[N], tt[N], cnt[N];
long long tmp[N], f[N], ans[N];
int main()
{
	int n;
	scanf("%d", &n);
	for (int i = 1; i <= n; i++) scanf("%d", &a[i]), tt[i] = a[i];
	
	sort(a + 1, a + n + 1), sort(tt + 1, tt + n + 1);
	int cur = unique(tt + 1, tt + n + 1) - tt - 1;
	for (int i = 1; i <= n; i++) a[i] = lower_bound(tt + 1, tt + cur + 1, a[i]) - tt;
	
	for (int i = 1; i <= n; i++) cnt[a[i]]++;
	sort(cnt + 1, cnt + cur + 1);
	for (int i = 1, j = 0; i <= cur; i++)
		while (j < cnt[i])
			tmp[++j] = cur - i + 1;
	long long sum = 0;
	for (int i = 1; i <= n; i++) sum += tmp[i], f[i] = sum / i;
	
	for (int i = 0; i <= n; i++)
		for (int j = f[i + 1] + 1; j <= f[i]; j++)
			ans[j] = i;
	for (int i = 1; i <= n; i++) printf("%lld\n", ans[i]);
	return 0;
}
```

希望能帮助到大家！

---

### 题解 5：题解：AT_abc143_f [ABC143F] Distinct Numbers

- 作者：StarRoam（UID 541499）
- 发布时间：2025-02-08 22:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6sl5841d

[ 题目传送门](https://www.luogu.com.cn/problem/AT_abc143_f)

本题中，先对种类个数进行预处理。

令 $cnt_i$ 表示：第 $i$ 种元素的个数。

令 $m$ 表示：元素的种类个数。

当一次选 $k$ 个，能选 $t$ 次时

- 对于 $cnt_i \ge t$，对于这 $t$ 次的贡献最多只有 $t$ 个。
- 对于 $cnt_i < t$，对于这 $t$ 次的贡献只能有 $cnt_i$ 个。
- 而对于所选数的总数应该为 $k \times t$ 个。
  
所以合法方案应该满足：

$$\sum_{i=1}^{m} \min(cnt_i,t) \ge k \times t$$

对于不等式左边，我们可以用前缀和与二分求出，易发现答案具有单调性，所以总时间复杂度为 $O(n \log n)$。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
inline int read(){
	int f=1,k=0;
	char c=getchar();
	while(!isdigit(c))
	{
		if(c=='-') f=-1;
		c=getchar();
	}
	while(isdigit(c))
		k=(k<<1)+(k<<3)+(c^48),c=getchar();
	return k*f;
}
const int N=3e5+5;
int n,m,ct[N],a[N],sum[N];
bool check(int k,int t)
{
	int num=lower_bound(a+1,a+m+1,t)-a-1;
	return (sum[num]+(m-num)*t>=k*t);
}
int main(){
	n=read();
	for(int i=1;i<=n;i++)
		ct[read()]++;
	for(int i=1;i<=n;i++)
		if(ct[i]>0) a[++m]=ct[i];
	sort(a+1,a+m+1);
	for(int i=1;i<=m;i++)
		sum[i]=sum[i-1]+a[i];
	int ans=n;
	for(int i=1;i<=n;i++)
	{
		while(ans>0&&check(i,ans)==false) ans--;
		printf("%d\n",ans);
	}
	return 0;
}
```

---

### 题解 6：题解：AT_abc143_f [ABC143F] Distinct Numbers

- 作者：__3E24AC7002AD9292__（UID 820837）
- 发布时间：2024-11-20 16:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/89nhxszr

一眼题，看完题很快想到了思路。

不难发现，如果相同的一个数字出现超过 $t$ 次，则只保留其中 $t$ 个后计算所有剩余数字个数 $s$，且如果 $t\leq\lfloor\frac{s}{i}\rfloor$，那么 $\lfloor\frac{s}{i}\rfloor$ 就是最大操作次数。证明不难。

不难发现 $k$ 在增加时合法的最大 $t$ 单调递减，作双指针维护 $t$，然后同时维护 $s$ 的值即可。

```cpp
n=read();
for (int i=1;i<=n;i++)
    a[i]=read(),mp[a[i]]++;
for (int i=1;i<=n;i++)
    if (mp[i]) c[mp[i]]++;
for (int i=1,t=n,s=n,g=0;i<=n;i++){
    while (t>s/i) g+=c[t],s-=g,t--;
    cout<<s/i<<'\n';
}
```

---

### 题解 7：ABC143F

- 作者：CarroT5656（UID 607102）
- 发布时间：2023-10-02 17:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3gfwafq3

考虑二分答案。

设当前每次要取 $k$ 个数，二分到可以取 $l$ 次。求是否合法。

我们令 $t_i$ 表示数字 $i$ 在数组中出现的次数。

那么一共能取到 $\sum\min(t_i,l)$ 个数。判断这个数是否大于等于 $k\times l$ 即可。

这样单次检查的时间复杂度为 $O(n)$，还要算上 $k$ 的枚举，$l$ 的二分的时间。总的复杂度就已经达到了 $O(n^2\log n)$。显然需要优化。

发现时间复杂度的瓶颈在于检查的地方。

不难想到可以先给 $t_i$ 排序，那么在和式中，就可以明确地分开 $t_i$ 和 $l$ 对和式的贡献。

用前缀和优化掉，就可以做到 $O(\log n)$ 的快速检查（还需要算上找到临界点的时间）。

发现找临界点实际上会被算很多遍，而 $l$ 也有一个上限 $n$。把这个临界点预处理出来就好了。

这样就可以做到 $O(1)$ 检查。

时间复杂度 $O(n\log n)$，可以通过。

**Code**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define pb push_back
#define N 300005
ll n,a[N],t[N],s[N],pos[N];//s:前缀和，pos:临界点
bool check(ll k,ll l){
	return s[pos[l]]+l*(n-pos[l])>=k*l;
} 
int main(){
	scanf("%lld",&n);
	for(ll i=1;i<=n;i++) scanf("%lld",&a[i]),t[a[i]]++;
	sort(t+1,t+n+1);
	for(ll i=1;i<=n;i++) s[i]=s[i-1]+t[i];
	for(ll i=1;i<=n;i++) pos[i]=upper_bound(t+1,t+n+1,i)-t-1;
	for(ll i=1;i<=n;i++){
		ll l=0,r=n/i,ans=0;
		while(l<=r){
			ll mid=(l+r)>>1;
			if(check(i,mid)) l=mid+1,ans=mid;
			else r=mid-1;
		}
		printf("%lld\n",ans);
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc143_f [ABC143F] Distinct Numbers

- 作者：Aurora5090（UID 825828）
- 发布时间：2026-09-15 00:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/g5vphkqq

提供一个 $O(n)$ 的线性做法，和题解区的另一个线性做法本质一样，写起来也很简洁。

有两个必要条件，合起来会变成充要条件：
1. 如果有 $N'$ 个可用元素，那么最多可以分出 $r = \lfloor N'/K \rfloor$ 组。
2. 如果一个数字出现了 $c$ 次，那么它至多出现在 $c$ 个组里；  
如果目前只能分出 $r$ 个组，那么这种数字只能提供 $\min(c, r)$ 个可用元素。

我们循环迭代这两个条件，直到它们都满足，此时的组数就是答案：

```cpp
  int all = n, r = n; // all 表示可用元素数量 N'
  for (int k = 1; k <= n; k++) {
    while (all / k < r) { // 直到条件 1 和 2 同时满足
      all -= cnt[r];
      r--;
    }
    cout << (all / k) << '\n';
  }
```

注意代码里的 $\text{cnt}_i$ 表示有多少颜色的数量 $\ge i$。[完整代码](https://atcoder.jp/contests/abc143/submissions/79267295)。

严格的正确性说明依赖 Gale–Ryser 定理，可以看这个 [推销](https://www.cnblogs.com/aurora5090/p/22914142)。

具体原理是把这种分组视作二分图，要求：
- 左部图每个点的度数均为 $K$；
- 右部每个点 $i$ 代表一个颜色，度数不超过其出现次数。

给定了对左右部度数的限制，判断这个二分图是否可以被构造。

Gale-Ryser 定理说，要满足左部有 $X$ 个度数为 $K$ 的节点，右部度数的共轭序列 $\text{cnt}_i$ 必须满足对于 $x = 1,2 \dots X$，均有：

$$\sum_{i=1}^{x} \text{cnt}_i \ge x \cdot K$$

而由于此处 $\text{cnt}_i$ 不增，故上式左侧的前缀和 $f(x)$ 是上凸的，我们只要检查 $f(X)$ 处是否满足即可。

---

### 题解 9：[ABC143F] Distinct Numbers 题解

- 作者：大眼仔Happy（UID 537046）
- 发布时间：2024-05-16 15:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uae95wlz

[题目传送门](https://www.luogu.com.cn/problem/AT_abc143_f)

第一眼给人的感觉就是当 $k$ 越来越大的时候，能取的数量是单调不升的，即答案满足某些单调性。于是可以套路分治。

假设当前枚举的次数是 $t$，即判断 $\sum\min({\rm cnt}_ i,t)$ 是否大于等于 $k\times t$，我同学说有点像[这道题](https://www.luogu.com.cn/problem/P3586)。当然了求和这一部分是可以 $O(n)$ 预处理出来的，于是时间复杂度应该是 $O(n\log n)$。

但是其实是分治学傻了。我们再观察一下式子，次数为 $t$ 时的最大答案应该为 $R(t)=\bigg\lfloor\dfrac{\sum\min({\rm cnt}_ i,t)}{t}\bigg\rfloor$，然后 $L(t)=R(t+1)+1$，$[L(t),R(t)]$ 这个区间的答案就都是 $t$ 了，于是就是 $O(n)$ 了。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3e5+5;
int inline read()
{
	int num=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){num=(num<<3)+(num<<1)+(ch^48);ch=getchar();}
	return num*f;
}
int n,num,sum;
int cnt[N],tcnt[N],T[N],ans[N];
int main(){
	n=read();
	for(int i=1;i<=n;i++)cnt[read()]++;
	for(int i=1;i<=n;i++)
	{
		sum+=cnt[i];
		tcnt[cnt[i]]++;
	}
	for(int i=n;i>=1;i--)
	{
		num+=tcnt[i];
		sum-=tcnt[i]*i;
		T[i]=(sum+num*i)/i;
	}
	for(int i=0;i<=n;i++)
		for(int j=T[i+1]+1;j<=T[i];j++)
			ans[j]=i;
	for(int i=1;i<=n;i++)printf("%d\n",ans[i]);
	return 0;
}
```

---

