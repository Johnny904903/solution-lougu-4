# AT_agc053_a [AGC053A] >< again

- 难度：提高+/省选−（difficulty=4）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc053_a

## 题目描述

有一个长度为 $N$ 的字符串 $S$，$S$ 的每个字符都是 `<` 或 `>`。

如果一个元素个数为 $N+1$ 的非负整数序列 $X_0,X_1,\ldots,X_N$ 满足对于所有 $1 \leq i \leq N$，都有以下条件，则称其为*良好的非负整数序列*：

- 当 $S_i$ 是 `<` 时：$X_{i-1} < X_i$。
- 当 $S_i$ 是 `>` 时：$X_{i-1} > X_i$。

现在给定一个良好的非负整数序列 $A$，请将其分解为尽可能多的良好的非负整数序列。也就是说，求一个正整数 $k$ 以及 $k$ 个良好的非负整数序列 $B_1,B_2,\ldots,B_k$，使得满足以下条件的 $k$ 最大，并输出其中一种方案：

- 对于所有 $0 \leq i \leq N$，$B_1,\ldots,B_k$ 的第 $i$ 项的和等于 $A_i$。

## 输入格式

输入以如下格式从标准输入读入：

> $N$  
> $S$  
> $A_0$ $A_1$ $\cdots$ $A_N$

## 输出格式

请按如下格式输出到标准输出：

> $k$  
> $B_{1,0}$ $B_{1,1}$ $\cdots$ $B_{1,N}$  
> $B_{2,0}$ $B_{2,1}$ $\cdots$ $B_{2,N}$  
> $\cdots$  
> $B_{k,0}$ $B_{k,1}$ $\cdots$ $B_{k,N}$

其中，$B_{i,j}$ 表示第 $i$ 个良好的非负整数序列 $B_i$ 的第 $j$ 项的值。

## 样例

### 样例输入 #1

```text
3
<><
3 8 6 10
```

### 样例输出 #1

```text
2
1 5 4 7
2 3 2 3
```

## 提示

### 限制条件

- $1 \leq N \leq 100$。
- $0 \leq A_i \leq 10^4$。
- $S$ 是仅由 `<` 和 `>` 组成的长度为 $N$ 的字符串。
- $A$ 是一个良好的非负整数序列，特别地，其元素个数为 $N+1$。

由 ChatGPT 4.1 翻译。

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：AGC053A 题解

- 作者：joke3579（UID 631791）
- 发布时间：2022-11-18 17:03
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/qbslg0q3

## $\text{Statement}$

给定长为 $n$ 的字符串 $S$，其由 `<` 与 `>` 组成。

我们称一个长度为 $n+1$ 的非负整数序列 $x=(x_0,x_1,\dots,x_n)$ 是好的，当且仅当对于任意 $1\le i\le n$，有：
- 若 $S_i$ 为 `<`，则 $x_{i-1} < x_i$；
- 若 $S_i$ 为 `>`，则 $x_{i-1} > x_i$；

给定一个好的非负整数序列 $A$，你需要将其拆分为尽可能多的好的非负整数序列。具体地说，你需要找到正整数 $k$ 以及 $k$ 个好的非负整数序列 $B_1,B_2,\dots,B_k$，满足对于任意 $0\le i \le n$，$\sum_{j=1}^k B_{j,i} = A_i$。

你需要最大化 $k$ 的值。输出这个值，以及你所构造的 $k$ 个长度为 $n + 1$ 的串。   
如果有多组解，输出任意一组即可。

$1\le n \le 100, 0\le a_i\le 10^4$。

## $\text{Solution}$

令 $d_i = |A_i - A_{i-1}|$。我们断言，$k = \min_{i=1}^n d_i$。

证明：   
首先证明 $k \le \min_{i=1}^n d_i$。   
由 $B$ 序列的性质，有 $d_i = \sum_{j=1}^k |B_{j,i} - B_{j,i-1}|$。由于 $B$ 是好的，因此在求和项内各项必定 $>0$。因此 $d_i = \sum_{j=1}^k |B_{j,i} - B_{j,i-1}| \ge \sum_{j=1}^k 1 = k$。因此有 $k \le \min_{i=1}^n d_i$。

然后证明 $k$ 可以取到所确定的最大值。   
我们可以将 $A$ 序列的每个值均匀地分给 $k$ 个 $B$ 序列。即 $B_{i,j} = \left\lfloor\frac{A_j + i - 1}k\right \rfloor$。容易发现通过这样的分法可以使 $k = \min_{i=1}^n d_i$。

因此我们证明了断言。  
证明同样给出了构造方法，因此我们可以在 $O(nk)$ 的时间复杂度内完成构造。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define rep(i,s,t) for (register int i = (s), i##_ = (t) + 1; i < i##_; ++ i)
int n, a[105], k = 1e9; 
char ch[105];
signed main() {
	ios::sync_with_stdio(false), cin.tie(0), cout.tie(0);
	cin >> n >> ch + 1; rep(i,0,n) cin >> a[i];
	rep(i,1,n) k = min(k, abs(a[i] - a[i - 1]));
	cout << k << '\n';
	rep(i,1,k) {
		rep(j,0,n) cout << (a[j] + i - 1) / k << ' ';
		cout << '\n';
	}
}
```

---

### 题解 2：题解：AT_agc053_a [AGC053A] >< again

- 作者：Kazeno_Akina_as_umap（UID 612567）
- 发布时间：2025-11-13 08:08
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/6f33syf5

好题啊，但是差点被 $N\le 100$ 骗了（这个范围的用意居然是为了保证输出复杂度）。

考虑一个 $k$ 的上界。注意到无论大于还是小于，其要求都是严格的，也就是以大于为例，有 $b_i\ge b_{i+1}+1$。那么也就是说有 $a_i\ge a_{i+1}+k$（把对位的 $k$ 个不等式加起来即可）。

因此 $k$ 的上限就是 $\min_{0\le i\le n-1} |a_i-a_{i+1}|$。

考虑如何取到这样一个构造。

对于每一个 $a_i$，我们把它分解为 $a_i \bmod k$ 个 $\lfloor \frac{a_i}{k} \rfloor +1$，剩下的部分是 $\lfloor \frac{a_i}{k} \rfloor$。此时由于 $k$ 的值 $\le$ 相邻两项的差，故拆完之后 $\lfloor \frac{a_i}{k} \rfloor$ 和 $\lfloor \frac{a_{i+1}}{k} \rfloor$ 至少是相差 $1$ 的，从而一切严格限制均能被满足。直接输出即可。

---

### 题解 3：题解：AT_agc053_a [AGC053A] >< again

- 作者：EforEffort（UID 879274）
- 发布时间：2026-08-03 11:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zhc53oxx

这道题的解法思路比较直接，关键在于先确定 $k$ 的值，否则分解过程将无法进行。

题目要求 $k$ 尽可能大。我们通过观察数组中**相邻**两个数字的**差**值来限制 $k$。因为每次分解后的序列中，相邻位置之间会插入一个符号，所以必须满足 $s[i] \le s[i+1] + 1$ 或 $s[i+1] \le s[i] + 1$。因此，$k$ 的最大值就是原数组 $a$ 中所有相邻元素差的绝对值的最小值。这样，$k$ 便唯一确定了。

确定 $k$ 后，分解就变得简单了。由于本题有 spj，我们可以采用尽量平均分配的策略：每个位置先分得 $a[i] / k$ 个，然后将剩余的余数从第一个位置开始逐个加 $1$，直到余数分配完毕。

上代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 205;
int n;
string str;
int a[N];
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> str;
	for (int i = 1; i <= n + 1; i++) cin >> a[i];
	int minn = 1e9;
	for (int i = 1; i <= n; i++) minn = min(minn, abs(a[i + 1] - a[i])); // 求 k
	cout << minn << "\n";
	for (int i = 1; i <= minn; i++) {
		for (int j = 1; j <= n + 1; j++) {
			int val = a[j] / minn;
			if (a[j] % minn >= i) val++; // 将余数逐个分配
			cout << val << " ";
		}
		cout << "\n";
	}
	return 0;
}

---

### 题解 4：solution-at-agc053-a

- 作者：abensyl（UID 641163）
- 发布时间：2023-07-17 15:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f2jgsape

原题：[AGC053A >< again](https://www.luogu.com.cn/problem/AT_agc053_a)。

一道构造好题。

## 思路

先考虑求出 $k$ 的值，可以使用二分查找。

在二分时，我们的判断条件应该是前后两数在最有情况下不同，那么也就是说换种说法，令 $mid$ 表示二分中点，$a_i$ 需要满足下述两个条件：

- 若两数之间的符号是大于号，要求前数与后数除以 $mid$ 后取整值不相同，且前数对 $mid$ 取模的取模的值要大于后数；  
- 若两数之间的符号是小数号，要求前数与后数除以 $mid$ 后取整值不相同，且前数对 $mid$ 取模的取模的值要小于后数；  

在查找到 $k$ 的值之后，那么需要构造数列方案，这个过程比较简单，对于 $j\in [1,a_i \bmod r]$，$b_{i,j}=\lfloor{a_i\over k}\rfloor+1$，对于 $j\in [(a_i \bmod r)+1,n]$，$b_{i,j}=\lfloor{a_i\over k}\rfloor$。

最后输出构造好的 $b$ 数组即可。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 1e4+3;
int n,a[N],m[N];
short g[N][N];
string s;
bool check(int u) { //二分 check 函数
	bool flag=1;
	for(int i=2;i<=n;++i) {
		if(abs(a[i]/u-a[i-1]/u)>1) continue;
		if(a[i]/u==a[i-1]/u) flag=0;
		if(a[i-1]%u>a[i]%u&&s[i-1]=='<') flag=0;
		if(a[i-1]%u<a[i]%u&&s[i-1]=='>') flag=0;
	} return flag;
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	++n;
	cin>>s;
	s=" "+s;
	a[0]=-1e9;
	for(int i=1;i<=n;++i) cin>>a[i];
	int l=1,r=10000;
	while(l<=r) {
		int mid=l+r>>1;
		if(check(mid)) l=mid+1;
		else r=mid-1;
	}	cout<<r<<'\n';
    //二分查找 k
	for(int i=1;i<=n;++i) m[i]=a[i]%r;
	for(int i=1;i<=n;++i) {
		for(int j=1;j<=m[i];++j)
			g[j][i]=a[i]/r+1;
		for(int j=m[i]+1;j<=r;++j)
			g[j][i]=a[i]/r;
	} //构造答案
	for(int i=1;i<=r;++i) {
		for(int j=1;j<=n;++j) {
			cout<<g[i][j]<<' ';
		} cout<<'\n';
	} //输出答案
	return 0;
}
```

[我的 AC 记录。](https://www.luogu.com.cn/record/116016533)

---

### 题解 5：题解：AT_agc053_a [AGC053A] >< again

- 作者：Y0uS1r（UID 556914）
- 发布时间：2026-01-22 19:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uqtzxlxu

令 $d_i=\lvert A_i-A_{i-1}\rvert$。对于 $\forall i,d_i=\sum\limits_{j=1}^k \lvert B_{j,i}-B_{j,i-1}\rvert\geq k$。故 $k\leq \min\limits_{i=1}^nd_i$。

考虑怎么构造，直接对于每个 $A_i$，平均分成 $k$ 份，即分为 $A_i\bmod k$ 个 $\lfloor \frac{A_i}{k}\rfloor+1$，其余为 $\lfloor \frac{A_i}{k}\rfloor$。注意到此时因为 $A_i-A_{i-1}\geq k$（不妨 $A_i>A_{i-1}$），那么 $\lfloor \frac{A_i}{k}\rfloor\geq \lfloor \frac{A_{i-1}}{k}\rfloor+1$。最坏情况下，$\lfloor \frac{A_i}{k}\rfloor= \lfloor \frac{A_{i-1}}{k}\rfloor+1$，此时 $A_i\bmod k\geq A_{i-1}\bmod k$。因此这个构造是合法的。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 105; int n, a[N], ans[N][N], k; string s;
int main() {
    cin >> n >> s; n, s = '@' + s; for(int i = 1; i <= n + 1; i++) cin >> a[i];
    k = INT_MAX; for(int i = 1; i <= n; i++) k = min(k, abs(a[i] - a[i+1]));
    printf("%d\n", k);
    for(int i = 1; i <= k; i++) {
        for(int j = 1; j <= n + 1; j++)
            if(i <= a[j] % k) printf("%d ", a[j] / k + 1); else printf("%d ", a[j] / k);
        printf("\n");
    }
    return 0;
}
```

---

