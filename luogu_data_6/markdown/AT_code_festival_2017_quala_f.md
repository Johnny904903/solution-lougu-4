# AT_code_festival_2017_quala_f Squeezing Slimes

- 难度：省选/NOI−（difficulty=6）
- 标签：线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_code_festival_2017_quala_f

## 题目描述

有 $A$ 只史莱姆横向排成一行。最初，所有史莱姆的大小都是 $1$。

すぬけ君可以重复进行以下操作：

- 选择一个正的偶数 $M$。选择连续的 $M$ 只史莱姆，将它们分别按照从左到右的第 $(1, 2)$、$(3, 4)$……、$(M - 1, M)$ 只史莱姆组成一组，两两配对。然后，每组中的 $2$ 只史莱姆合成为 $1$ 只史莱姆，合成后的史莱姆大小等于合成前两只史莱姆大小之和。合成后得到 $M/2$ 只史莱姆，并保持合成前各组的顺序不变。

すぬけ君的目标是让史莱姆恰好剩下 $N$ 只，并且第 $i$ 只史莱姆的大小恰好为 $a_i$（$1 \leq i \leq N$）。请你求出すぬけ君达成目标所需的最小操作次数。

注意，$A$ 不作为输入给出，而是 $A = a_1 + a_2 + \cdots + a_N$。

## 输入格式

输入按如下格式从标准输入读入：

> $N$ $a_1$ $a_2$ $\cdots$ $a_N$

## 输出格式

请输出すぬけ君达成目标所需的最小操作次数。

## 样例

### 样例输入 #1

```text
2
3 3
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4
2 1 2 2
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
1
1
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
10
3 1 4 1 5 9 2 6 5 3
```

### 样例输出 #4

```text
10
```

## 提示

## 限制条件

- $1 \leq N \leq 10^5$
- $a_i$ 是整数。
- $1 \leq a_i \leq 10^9$

## 样例解释 1

可以按如下方式进行操作。操作对象的史莱姆用粗体表示。

- (1, **1**, **1**, **1**, **1**, 1) → (1, **2**, **2**, 1)
- (**1**, **2**, **2**, **1**) → (**3**, **3**)

## 样例解释 2

可以按如下方式进行操作：

- (**1**, **1**, 1, 1, 1, 1, 1) → (**2**, 1, 1, 1, 1, 1)
- (2, 1, **1**, **1**, **1**, **1**) → (2, 1, **2**, **2**)

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解 Squeezing Slimes

- 作者：Jsxts_（UID 94777）
- 发布时间：2023-09-08 16:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gi15izfl

提供另一个角度（可能更易于理解）的思路。

首先将操作逆序，即每次将一个区间的数都分成两个数。

我们从左到右贪心地考虑，发现一个 $i$ 最多要 $\lceil\log_2a_i\rceil$ 次操作（记为 $b_i$）。那么是否可以和它左边的操作合并以减少次数呢？

容易发现一个数只有两种可能会优的分解策略：每一次分解时都使得分解出的数升序或降序。如 $7\to 4,3\to2,2,2,1\to1,1,1,1,1,1,1$ 或 $7 \to 3,4\to 1,2,2,2\to1,1,1,1,1,1,1,1$。

那么当 $i$ 往 $i-1$ 合并时，容易发现当 $i-1$ 使用第一种策略时会使可以一起分解的次数减少 $1$。所以我们尽可能使用第二种。

但是当 $b_{i-1}\ge b_i$ 且 $a_i$ 不为 $2$ 的幂时，$i$ 使用第二种就会使一起分解次数减 $1$（会被自己分解出来的 $1$ 隔开）。此时显然用第一种不会劣（就算后面次数少了也不劣）。所以这时我们使用第一种，并将 $lst$（代表上一个可以一起分解的次数）减一。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int inf = 1e9;
const ll INF = 1e15;
const int N = 1e5;
inline int read() {
	int s = 0,f = 1;char ch = getchar();
	while (!isdigit(ch)) f = ch == '-' ? -1 : 1, ch = getchar();
	while (isdigit(ch)) s = (s << 3) + (s << 1) + ch - '0', ch = getchar();
	return s*f;
}
int main() {
	int n = read(),lst = 0;
	ll ans = 0;
	for (int i = 1;i <= n;i ++ ) {
		int x = read(),t = ceil(log2(x));
		if ((1 << t) != x && lst >= t) t --;
		ans += max(0,t - lst), lst = t;
	}
	cout << ans;
	return 0;
}
```

---

### 题解 2：题解 AT3559 【Squeezing Slimes】

- 作者：Labelray（UID 52211）
- 发布时间：2018-08-20 21:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0zzrybbk

这个合并的过程很像线段树维护区间和时的 `push_up` 的过程，所以对于一个数$x$，就可以将它当做一棵线段树整个的和来考虑，那么这个线段树维护的区间中每个数都是$1$，最少合并次数就是这棵树的树高$\log_2{x}$

这样就可以求出来一个序列$d_i=$合并出$a_i$最少的操作次数

对于一个$d_i$序列，如$2, 3, 5, 1, 0, 2, 4, 3$，对答案做出贡献的其实只有$5, 4$这两个画出折线图的话在顶峰的数，这样就可以很容易的求出答案了，记得考虑一下这棵树满不满，如果不满的话在下降序列中需要先减1再和之后的数比较

```
#include <iostream>
#include <cstdio>
#include <cmath>
using namespace std;

int N, a, qwq, now, ans;

int main(){
	scanf("%d", &N);
	for(int i=1; i<=N; i++){
		scanf("%d", &qwq);
		a=log2(qwq);
		if((1<<a)<qwq){
			if(now>a)	now=a;
			else		a++;
			
		}
		if(a>now)	ans+=a-now, now=a;
		if(a<now)	now=a;
	}
	printf("%d", ans);
	return 0;
}
```

---

### 题解 3：AT_code_festival_2017_quala_f

- 作者：DJRzjl（UID 304532）
- 发布时间：2023-03-10 10:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y8gfix4a

考虑合并一个体积为 $w$ 的史莱姆，合并过程类似一颗线段树，答案为线段树的层数 $\lceil\log_2w \rceil$。

那么合并这 $n$ 个史莱姆的答案上界就是 $lim=\sum_{i=1}^n\lceil \log_2a_i\rceil$。

显然在很多情况下我们可以通过对相邻的史莱姆一起操作来使答案更小。

考虑把第 $i$ 个史莱姆合成时对应的线段树的左，右深度记做 $l_i,r_i$。

答案即为 $lim-\sum_{i=2}^n \min(r_{i-1},l_i)$。

对于一个二的幂，$l_i,r_i$ 都等于 $\log_2a_i$。

否则 $l_i,r_i$ 中有一个 $\lfloor \log_2a_i \rfloor$，另一个为 $\lfloor \log_2a_i\rfloor+1$。

设计一个 $f_{i,0/1}$ 简单 dp 即可。

#### [Code](https://atcoder.jp/contests/code-festival-2017-quala/submissions/36174268)

---

### 题解 4：题解 AT3559 【Squeezing Slimes】

- 作者：μηδσ（UID 358418）
- 发布时间：2020-12-18 20:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vtsp939h

## Definition

~~这道题我开始读了半天~~

给出一个目标数列，看对初始序列进行多少次合并过后可以达到目标数数列

输入一个$N$表示目标数列的长度，

输入$a_1,a_2,a_3,a_4,\cdots,a_N$表示目标数列

其中初始数列的长度$A = \sum\limits_{i=1}^{N}a_i$

## Solution

对于每一个数进行考虑，他的操作次数最多为$\log_{2}{a_i}$

比如我要得到一个10，那么我可以进行如下操作

$\{1,1,1,1,1,1,1,1,1,1\}\rightarrow
\{2,2,2,2,2\}\rightarrow
\{4,4,2\}\rightarrow
\{8,2\}\rightarrow
\{10\}$

不过当数多起来的时候就会又很多的浪费，如果一个数十$2^n$那么无论进行多少次操作都没事，否则每一次操作只能是往左或者往右

然后贪心，从左往右，记录前面给了后面多少，多余的一次能往前就往前

思路已经非常清楚了，线面直接看代码

## Code

~~~cpp
#include <cstdio>
#include <iostream>
#include <algorithm>

#define re register
#define rep(a, b, c) for(re long long a = b;a <= c;a++)
#define per(a, b, c) for(re long long a = b;a >= c;a--)

using namespace std;
const int MAXN = 100005;

int a[MAXN], b[MAXN], c[MAXN];
int n, res, lst, tmp;

int main(){
	scanf("%d",&n); 
	rep(i, 1, n){
		int x;
		scanf("%d",&x); 
		a[i] = x;
		b[i] = -1;
		while(a[i]){
			++b[i];
			a[i] >>= 1;
		}
		c[i] = ((x & -x) != x);
		res += b[i] + c[i];
	}
	rep(i,1,n){
		tmp = min(lst, b[i]);
		res -= tmp;
		lst -= tmp;
		if(lst && c[i]){
			--res;
			--c[i];
		}
		lst = b[i] + c[i];
	}
	printf("%d\n",res);
	return 0;
}
~~~

---

