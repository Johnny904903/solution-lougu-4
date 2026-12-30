# AT_arc144_c [ARC144C] K Derangement

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc144_c

## 题目描述

给定正整数 $N,\ K$。请你从 $1$ 到 $N$ 的整数中构造一个排列 $A = (A_1, A_2, \ldots, A_N)$，使其满足以下条件，并输出字典序最小的一个。

- 对于任意 $i$（$1 \leq i \leq N$），都有 $|A_i - i| \geq K$。

如果不存在满足条件的排列，请输出 `-1`。

**什么是数列的字典序？**  
判断两个不同数列 $S$ 和 $T$ 的大小的方法如下：

记 $S$ 的第 $i$ 个元素为 $S_i$。若 $S$ 字典序小于 $T$，记作 $S < T$，大于则记作 $S > T$。

1. 取 $S$ 和 $T$ 中较短的那个数列的长度为 $L$，依次比较 $i=1,2,\dots,L$ 时 $S_i$ 和 $T_i$ 是否相等。
2. 如果存在 $S_i \neq T_i$ 的 $i$，取最小的这样的 $i$ 为 $j$，比较 $S_j$ 和 $T_j$，若 $S_j < T_j$，则 $S < T$，否则 $S > T$，算法结束。
3. 如果所有 $i$ 都有 $S_i = T_i$，则比较 $S$ 和 $T$ 的长度，若 $S$ 更短，则 $S < T$，否则 $S > T$，算法结束。

## 输入格式

输入为一行，包含两个整数：

> $N$ $K$

## 输出格式

输出满足条件的排列 $A$ 中字典序最小的一个，格式如下：

> $A_1$ $A_2$ $\ldots$ $A_N$

如果不存在这样的排列，输出 `-1`。

## 样例

### 样例输入 #1

```text
3 1
```

### 样例输出 #1

```text
2 3 1
```

### 样例输入 #2

```text
8 3
```

### 样例输出 #2

```text
4 5 6 7 8 1 2 3
```

### 样例输入 #3

```text
8 6
```

### 样例输出 #3

```text
-1
```

## 提示

### 数据范围

- $2 \leq N \leq 3 \times 10^5$
- $1 \leq K \leq N - 1$

### 样例解释 1

满足条件的排列有 $(2, 3, 1)$ 和 $(3, 1, 2)$ 两个。例如 $(2, 3, 1)$ 满足：

- $|A_1 - 1| = 1 \geq K$
- $|A_2 - 2| = 1 \geq K$
- $|A_3 - 3| = 2 \geq K$

因此满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：[ARC144C] K Derangement

- 作者：Tendou_Eous（UID 549131）
- 发布时间：2025-02-27 20:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ncfk3039

我是打表仙人。显而易见的有当 $2k > n$ 时非法。让我们打个暴力代码出来。（此处省略一份 $O(n!)$ 暴力代码）让我们试试 `6 3` 的输出结果：`4 5 6 1 2 3`。再让我们试试 `12 3` 的输出结果：`4 5 6 1 2 3 10 11 12 7 8 9`。是不是有点初见端倪？再来一组：`8 2` 的输出：`3 4 1 2 7 8 5 6`。现在你可以看出规律了。把 $n$ 分成几段长度为 $2k$ 的段，每段结构为：

$$
2k \times x + k + 1,2k \times x + k + 2,2k \times x + k + 3,...,2k \times x + k + k, \\
2k \times x + 1,2k \times x + 2,2k \times x + 3,...,2k \times x + k
$$

其中 $x$ 表示这是第几段，从 $0$ 开始计数。但是这是 $2k \mid n$ 的情况。

那么 $2k \nmid n$ 呢？试试 `8 3`。输出为 `4 5 6 7 8 1 2`。再来 `10 3`。输出为 `4 5 6 1 8 9 10 2 3 7`。多打几组，你会发现，前面 $[1,n - 2k]$ 平安无事，依然是上面的规律。直到 $n - 2k + 1$ 这个位置。我们发现它输出了 $[n - 2k + 1,n - k]$ 的 $k$ 个数，究其原因是，如果都到这了还按照原来的规律输出，最后几个一定是 $p_i = i$ 不合法的。所以我们需要提早把它输出以避免非法情况。至于最后的 $k$ 个数，把没输出的按照大小输出即可。可以证明一定合法。

code:

```cpp
#include<bits/extc++.h>
#define int long long
using namespace std;
const int maxn = 3e5 + 5;
int n,k;
int p[maxn];
bool b[maxn];
vector<int>ans;
signed main()
{
    scanf("%lld%lld",&n,&k);
    if ((k << 1) > n)
        return printf("-1"),0;
    fill(b + 1,b + n + 1,1);
    for (int s = 1; s + (k << 1) - 1 <= n && ans.size() < n - (k << 1); s += (k << 1))
    {
        int t = s + (k << 1);
        for (int i = s + k; i < t && ans.size() < n - (k << 1); i++)
        {
            b[i] = 0;
            ans.push_back(i);
        }
        for (int i = s; i < s + k && ans.size() < n - (k << 1); i++)
        {
            b[i] = 0;
            ans.push_back(i);
        }
    }
    for (int i = n - k + 1; i <= n; i++)
    {
        b[i] = 0;
        ans.push_back(i);
    }
    for (int i = 1; i <= n; i++)
        if (b[i])
            ans.push_back(i);
    for (auto i : ans)
        printf("%lld ",i);
    return 0;
} 
```

---

### 题解 2：题解 - ARC144C K Derangement

- 作者：hopeful_imitation（UID 478829）
- 发布时间：2023-10-05 20:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y4l6uzfs

# 题解 - ARC144C K Derangement

背景：本人是打表也瞪不出规律，看题解区都是找规律大神，发一篇比较有确定性的解法。

## 题意简述

找到字典序最小的长度为 $n$ 的排列 $a$，满足 $\forall 1\le i\le n$，$|a_i-i|\ge k$。$n$、$k$ 给定，$2\le n\le 3\times 10^5$，$1\le k\le n$。无解输出 `-1`。

## 解析

无解是容易判的：$2k>n$。考虑构造一组字典序不一定最小的可行解：$\{k+1,k+2,\ldots,n,1,2,\ldots,k\}$。那么无解也就显然：第 $n-k$ 位的 $n$ 和第 $n-k+1$ 位的 $1$ 相邻的情景不存在，也就是 $n-k+1-1<k$，即 $2k>n$。

来，减小这个排列的字典序：$\{k+1,k+2,\ldots,n,1,2,\ldots,k\}$。

我希望把 $1$ 提前。我们第一次在点 $k+1$ 处可以选 $1$，这以后的每一处都可以选 $1$。但是 $k+1$ 以后还能不能选 $2k+1$？

意思就是，在前面一大段的 $i$ 我们都选择 $a_i=k+i$。能不能把最后 $\{1,2,\ldots,k\}$ 的头 $1$ 先在前面输出，而在最后放上点 $2k+1$？

如果可以，我们就放，否则，就不放。

这点启发我们想到在逐位考虑 $a_i$ 时维护一个最小的值 $v$，它在 $j<i$ 的 $a_j$ 中没有出现过。如果它可以在 $a_i$ 处出现并且 $i+k$ 可以延迟出现，也就是 $v\le i-k\land i+k\le n-k$，我们输出 $v$，延迟出现 $i+k$。否则我们继续延迟 $v$，输出 $i+k$。

最后把剩余未出现的数升序输出即可。

时间复杂度：$1\sim n$ 逐位考虑 $a_i$，$v$ 移动 $n$ 次，时间为 $O(n)$。

## 代码

```cpp
int main() {
  int N(0), K(0);
  cin >> N >> K;
  if (2 * K - 1 >= N) {
    cout << -1 << endl;
    return 0;
  }
  vector<bool> vis(N);
  int id(0);
  for (int i(0); i != N - K; ++i) {
    if (i + K <= N - 1 - K && id != N && id <= i - K) {
      cout << id + 1 << ' ';
      vis[id] = true;
      while (id != N && vis[id]) ++id;
    } else {
      cout << i + K + 1 << ' ';
      vis[i + K] = true;
    }
  }
  while (id != N) {
      cout << id + 1 << ' ';
      vis[id] = true;
      while (id != N && vis[id]) ++id;
  }
  cout << endl;
  return 0;
}
```

---

### 题解 3：ARC144C

- 作者：lowbit（UID 398886）
- 发布时间：2023-10-05 19:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nijw12us

首先 $2k>n$ 无解，因为此时 $a_k$ 无法填入满足的数。

由于求字典序最小，我们可以从前往后贪心地填。

有一个直接的想法，把每 $k$ 个数分为一组，每次选能填的数中最小的。

按照这种方法，构造出的序列是这样的：

$$a_i = \begin{cases} i-k & 2\nmid c_i \\ i+k & 2\mid c_i \end{cases}$$

其中 $c_i$ 表示 $i$ 所处组的编号。

$\!$

显然，这个构造是不合法的，我们需要调整，且希望改动尽量少的元素。考虑无解的条件，只需修改最后 $2k$ 个即可。

观察发现，对于 $i\in [n-2k+1,n-k]$ 这段 $a_i$ 只能填 $i+k$，否则会与前面冲突或导致后面 $a_{i+k}$ 处无数可填。

最后 $k$ 个就把剩余的数从小到大填进去，易证必然合法且最优。

提供一个简便的写法，用 set 维护最后剩下的 $k$ 个数。
```cpp
set <int> s;
rep(i, 1, n) s.insert(i);
rep(i, 1, n-k-k) {
	int x = (i-1)/k&1 ? i-k : i+k;
	printf("%d ", x);
	s.erase(x);
}
rep(i, n-k-k+1, n-k) printf("%d ", i+k), s.erase(i+k);
while(k--) {
	printf("%d ", *s.begin());
	s.erase(s.begin());
}
```

---

### 题解 4：AT_arc144_c

- 作者：ZepX_D（UID 464004）
- 发布时间：2022-11-20 08:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/8brzts3l

## 思路
我们首先打表找规律，可以打出以下表
```
n k
5 3  ：无解
6 3  : 4 5 6 1 2 3
7 3  : 4 5 6 7 1 2 3
8 3  : 4 5 6 7 8 1 2 3
9 3  : 4 5 6 7 8 9 1 2 3
10 3 : 4 5 6 1 8 9 10 2 3 7
11 3 : 4 5 6 1 2 9 10 11 3 7 8
12 3 : 4 5 6 1 2 3 10 11 12 7 8 9
13 3 : 4 5 6 1 2 3 10 11 12 13 7 8 9
14 3 : 4 5 6 1 2 3 10 11 12 13 14 7 8 9
15 3 : 4 5 6 1 2 3 10 11 12 13 14 15 7 8 9
16 3 : 4 5 6 1 2 3 10 11 12 7 14 15 16 8 9 13
17 3 : 4 5 6 1 2 3 10 11 12 7 8 15 16 17 9 13 14
18 3 : 4 5 6 1 2 3 10 11 12 7 8 9 16 17 18 13 14 15
19 3 ：4 5 6 1 2 3 10 11 12 7 8 9 16 17 18 19 13 14 15 
```
可以看出 $ n = 6 $ 到 $ n = 9 $ 是插入操作，$ n = 10 $ 到 $ n = 12 $ 是插入加交换，而且在 $ n = 12 $ 及以后前六个数就固定为 $ 4\ 5\ 6\ 1\ 2\ 3 $ 了，我们就可以得出当 $ n = 2 \times k $ 时正好有解，往后 $ k $ 个是插入，再往后 $ k $ 个为插入加交换，每 $ 2 \times k $ 个为一个循环，且每循环一次前面就会多 $ 2 \times k $ 个数固定住。

那我们就可以当 $ n \ge 4 \times k $ 时选前 $ 2 \times k $ 个数放到前面固定住，直到 $ n < 4 \times k $ 时再分两种情况，$ 2 \times k \le n \le 3 \times k $ 时直接插入， $ 3 \times k < n < 4 \times k $ 时先处理出来 $ n = 3\times k $ 的排列再往后加上交换操作

交换操作的话比较简单，每次是倒数第 $ 2 \times k $ 个数变为倒数第 $ k $ 个数，再记录一下倒数第 $ k $ 个数，再把倒数第 $ k $ 个数变为要插入的数，最后把记录的数添加到排列末尾就行了，说的有点绕，还是看代码吧

## code
```cpp
#include <cmath>
#include <cstdio>
#include <iostream>

using namespace std;

int n,k,a[600010];
void print(int l,int r)
{
	for (int i = l+k;i <= r;i++) printf("%d ",i);
	for (int i = l;i < l+k;i++) printf("%d ",i);
}

int main()
{
	cin >> n >> k;
	if (n < 2*k) printf("-1");
	else
	{
		int l = 0;
		while(n-l >= 4*k)//大于等于4k，选前2k个数打印出来
			print(l+1,l+2*k),l += 2*k;
		if (n-l <= 3*k)//直接插入
		{
			for (int i = l+k+1;i <= n;i++) printf("%d ",i);
			for (int i = l+1;i <= l+k;i++) printf("%d ",i);
		}
		else
		{
			int cnt = 0;
			for (int i = l+k+1;i <= l+3*k;i++) a[++cnt] = i;
			for (int i = l+1;i <= l+k;i++) a[++cnt] = i;//先把n = 3k处理出来
			for (int i = l+3*k+1;i <= n;i++)//插入+交换
			{
				swap(a[cnt-k+1],a[cnt-2*k+1]);
				cnt++;a[cnt] = a[cnt-k];a[cnt-k] = i;
			}
			for (int i = 1;i <= cnt;i++) printf("%d ",a[i]);
		}
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc144_c [ARC144C] K Derangement

- 作者：yinianxingkong（UID 748694）
- 发布时间：2026-07-17 19:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6hunhvud

@qinhuanmma 没做出来，遂来搓了一个做法。

---

$|A_i-i|\ge k$ 等价于 $A_i\ge i+k$ 或 $A_i\le i-k$。

你可以看作有一个以 $i$ 为中心的大小为 $2k-1$ 的窗口是不能选的。随着 $i$ 增加窗口滑动。

根据窗口的特征，容易想到 $n<2k$ 无解，$n=2k$ 时前 $k$ 个是 $i+k$ 后 $k$ 个是 $i-k$。

当 $n>2k$ 时情况略有不同。不过当 $n\ge 4k$ 时，前 $2k$ 个的情况独立，直接处理，后面的讨论基于 $n<4k$。

当 $n\le 3k$ 时就是样例 2，无法给后面的数让出空间，所以只能前 $n-k$ 个取 $i+k$，再将 $1$ 至 $k$ 放到后面。

当 $n>3k$ 时，情况如图：

![](https://cdn.luogu.com.cn/upload/image_hosting/cata6c8b.png)

容易说明这样做字典序最小。

模拟即可。

核心代码：

```cpp
cin>>n>>k;
if(2*k>n)cout<<"-1";
else{
  for(int l=1,r;l<=n;l=r+1){
    r=l+2*k-1;
    if(n-r>=2*k){
      for(int i=1;i<=k;i++)cout<<l+k+i-1<<' ';
      for(int i=1;i<=k;i++)cout<<l+i-1<<' ';
    }else{
      r=n;
      if(r-l+1<=3*k){
        for(int i=1;i<=r-l+1-k;i++)cout<<l+k+i-1<<' ';
        for(int i=1;i<=k;i++)cout<<l+i-1<<' ';
      }else{
        int len=r-l+1-3*k;
        for(int i=1;i<=k;i++)cout<<l+k+i-1<<' ';
        for(int i=1;i<=len;i++)cout<<l+i-1<<' ';
        for(int i=1;i<=k-len;i++)cout<<l+2*k+len+i-1<<' ';
        for(int i=1;i<=len;i++)cout<<l+3*k+i-1<<' ';
        for(int i=1;i<=k-len;i++)cout<<l+len+i-1<<' ';
        for(int i=1;i<=len;i++)cout<<l+2*k+i-1<<' ';
      }
    }
  }
}
```

---

