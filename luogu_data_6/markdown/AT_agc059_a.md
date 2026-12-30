# AT_agc059_a [AGC059A] My Last ABC Problem

- 难度：省选/NOI−（difficulty=6）
- 标签：Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc059_a

## 题目描述

考虑一个只由字符 `A`、`B`、`C` 组成的字符串 $t$。对于该字符串，可以进行如下操作：

- 任意选择一个子串 $t[l:r]$，以及字符 $($`A`$,$`B`$,$`C`$)$ 的任意一种排列 $(X, Y, Z)$。这里，$t[l:r]$ 表示从第 $l$ 个字符到第 $r$ 个字符组成的子串，$l$ 和 $r$ 可以任意选择。然后，将 $t[l:r]$ 中的每个 `A` 替换为 $X$，每个 `B` 替换为 $Y$，每个 `C` 替换为 $Z$。

例如，对于字符串 $t = $ `ACBAAC`，可以选择子串 $t[3:6]$ 和排列 $(X, Y, Z) = ($`C`$,$`B`$,$`A`$)$。执行该操作后，字符串变为 `ACBCCA`。

阿丽娜喜欢所有字符都相同的字符串。她将字符串 $t$ 的“美丽度”定义为：将其所有字符变为相同所需的最少操作次数。

给定一个长度为 $N$、只包含字符 `A`、`B`、`C` 的字符串 $S$。请回答 $Q$ 个询问。第 $i$ 个询问如下：

- 给定整数 $L_i$ 和 $R_i$，请你求出子串 $t = S[L_i:R_i]$ 的美丽度。

## 输入格式

输入从标准输入按以下格式给出。

> $N$ $Q$ $S$ $L_1$ $R_1$ $L_2$ $R_2$ $\vdots$ $L_Q$ $R_Q$

## 输出格式

输出共 $Q$ 行。第 $i$ 行输出第 $i$ 个询问的答案。

## 样例

### 样例输入 #1

```text
6 4
ABCCCA
3 5
2 3
1 3
1 6
```

### 样例输出 #1

```text
0
1
2
2
```

## 提示

### 限制条件

- $1 \leq N \leq 10^5$
- $S$ 只包含字符 `A`、`B`、`C`。
- $1 \leq Q \leq 10^5$
- $1 \leq L_i \leq R_i \leq N$
- 输入中的所有数均为整数。

### 样例解释 1

对于第一个询问，字符串为 $t = $ `CCC`，已经全部相同，答案为 $0$。  
对于第二个询问，字符串为 $t = $ `BC`，可以选择子串 $t[2:2]$ 和排列 $(X, Y, Z) = ($`A`$,$`C`$,$`B`$)$，一次操作即可变为 `BB`。  
对于第三个询问，字符串为 $t = $ `ABC`，可以选择子串 $t[2:3]$ 和排列 $(X, Y, Z) = ($`C`$,$`A`$,$`B`$)$，一次操作可变为 `AAB`，再选择子串 $t[1:2]$ 和排列 $(X, Y, Z) = ($`B`$,$`A`$,$`C`$)$，第二次操作可变为 `BBB`。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：at_agc059_a

- 作者：Rainbow_qwq（UID 151935）
- 发布时间：2022-10-21 08:06
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/h4v69nd0

首先一个串相邻相同的可以缩成一个字符，不影响答案，假设缩完有 $n$ 段。每次操作会使一些相邻段字符变得相同，可以看做段减少了。发现每次操作最多减少两个段，能不能达到这个上界？

考虑到有个题 [[Kubic] ABC](https://www.luogu.com.cn/problem/P7919)，那题的结论是每次都可以增加两个段，于是我就思考是不是每次都可以减少两个段。

经过一通手玩（也可以打表），发现 $n\ge 5$ 的时候都可以找到一种方式减少两个段，也就是 $n\to n-2$。

$n=4$ 的时候，发现每种情况 `ABAC` `ABAB` `ABCA` 都需要恰好两步。于是 $n$ 是偶数的情况解决。

$n=3$ 的时候，有 `ABA` `ABC` 两种，答案只和首尾是否相同有关，而中间的每一步都不会改变首尾。首尾相同为 1 步，不相同为两步。于是判断一下就好了。于是 $n$ 是奇数的情况解决。

[code](https://atcoder.jp/contests/agc059/submissions/37021156)

---

### 题解 2：题解：AT_agc059_a [AGC059A] My Last ABC Problem

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-02-19 17:20
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/a2ms0kb9

# AT_agc059_a

## 前言

我去又被硬控了。好题。

## 思路

你认为你只需要对每个区间内的块计数，但是你不知道怎么快速算。于是你打了一份暴力。

:::error[code 1]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

const int N = 1e5 + 5;

int n, q, a[N];

int main(){
	cin >> n >> q;
	
	a[0] = -1;
	string _; cin >> _; for (int i = 1; i <= n; i ++ ) a[i] = _[i - 1] - 'A';
	
	while (q -- ){
		int l, r; cin >> l >> r;
		int cnt = 0;
		for (int i = l; i < r; i ++ ) if (a[i] != a[i + 1]) cnt ++;
		cout << cnt + 1 << "\n";
	}
}
```
:::

你发现连样例都过不去，信心 -1。

你突然发现最终合并到一起，有一块不用改变，所以答案要减一。

:::error[code 3]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

const int N = 1e5 + 5;

int n, q, a[N];

int main(){
	cin >> n >> q;
	
	a[0] = -1;
	string _; cin >> _; for (int i = 1; i <= n; i ++ ) a[i] = _[i - 1] - 'A';
	
	while (q -- ){
		int l, r; cin >> l >> r;
		int cnt = 0;
		for (int i = l; i < r; i ++ ) if (a[i] != a[i + 1]) cnt ++;
		cout << cnt << "\n";
	}
}
```
:::

你发现样例还是过不去，信心 -1。

你尝试着阅读样例解释。

你发现最终不用改变的可能是一类块，所以最终减少的不一定是 1，也可能是 `A/B/C` 的块的数量。

:::error[code 4]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

const int N = 1e5 + 5;

int n, q, a[N];

int main(){
	cin >> n >> q;
	
	a[0] = -1;
	string _; cin >> _; for (int i = 1; i <= n; i ++ ) a[i] = _[i - 1] - 'A';
	
	while (q -- ){
		int l, r; cin >> l >> r;
		int fa = 0, fb = 0, fc = 0;
		for (int i = l; i < r; i ++ ){
			if (a[i] != a[i + 1] && a[i] == 0) fa ++;
			if (a[i] != a[i + 1] && a[i] == 1) fb ++;
			if (a[i] != a[i + 1] && a[i] == 2) fc ++;
		}
		
		if (a[r] == 0) fa ++;
		if (a[r] == 1) fb ++;
		if (a[r] == 2) fc ++;
		
		cout << min({fa + fb, fa + fc, fb + fc}) << "\n";
	}
}
```
:::

你发现过样例了，信心 +1。

你发现又 WA 又 TLE 了，信心 -2。

你突然发现了快速求区间内有多少个块的数量的方法，只需要前缀和，然后判断左端点是否处于块内即可。这是一个重大的突破，信心 +3。

:::error[code 5]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

const int N = 1e5 + 5;

int n, q, a[N], pre[3][N];

int f(int op, int l, int r){
	if (a[l] == op && a[l - 1] == op) return pre[op][r] - pre[op][l - 1] + 1;
	return pre[op][r] - pre[op][l - 1];
}

int main(){
	cin >> n >> q;
	
	a[0] = -1;
	string _; cin >> _; for (int i = 1; i <= n; i ++ ) a[i] = _[i - 1] - 'A';
	
	for (int i = 1; i <= n; i ++ ){
		pre[0][i] = pre[0][i - 1];
		pre[1][i] = pre[1][i - 1];
		pre[2][i] = pre[2][i - 1];
		if (a[i] != a[i - 1]) pre[a[i]][i] ++;
	}
	
	while (q -- ){
		int l, r; cin >> l >> r;
		
		int fa = f(0, l, r);
		int fb = f(1, l, r);
		int fc = f(2, l, r);
		
		cout << min({fa + fb, fb + fc, fa + fc}) << "\n";
	}
}
```
:::

你突然发现一次操作是可以减少两个块的，设总块数位 $f$，最终答案为 $\lceil \frac{f}{2} \rceil$，信心 +1。

保险起见，你只是把新的部分加在了 `min` 的最后。

:::error[code 6]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

const int N = 1e5 + 5;

int n, q, a[N], pre[3][N];

int f(int op, int l, int r){
	if (a[l] == op && a[l - 1] == op) return pre[op][r] - pre[op][l - 1] + 1;
	return pre[op][r] - pre[op][l - 1];
}

int main(){
	cin >> n >> q;
	
	a[0] = -1;
	string _; cin >> _; for (int i = 1; i <= n; i ++ ) a[i] = _[i - 1] - 'A';
	
	for (int i = 1; i <= n; i ++ ){
		pre[0][i] = pre[0][i - 1];
		pre[1][i] = pre[1][i - 1];
		pre[2][i] = pre[2][i - 1];
		if (a[i] != a[i - 1]) pre[a[i]][i] ++;
	}
	
	while (q -- ){
		int l, r; cin >> l >> r;
		
		int fa = f(0, l, r);
		int fb = f(1, l, r);
		int fc = f(2, l, r);
		
		cout << min({fa + fb, fb + fc, fa + fc, (fa + fb + fc) / 2}) << "\n";
	}
}
```
:::

还是 WA 了，信心 -5，你快要放弃了。

你生气了，决定分类讨论。

此处我们设 $s$ 为缩块之后的序列，设 $t=r-l+1$。

:::info[例子]
`ABBCAA` 缩块后是 `ABCA`。
:::

### 第一种情况

考虑 $s_l \neq s_r$。

此时，每一次操作选中 $[ l+1, r ]$，块数会 -2。

若 $2 \mid t$ 则 $2 \mid t - 2$，那么消 $\frac{t - 2}{2}$ 次之后就会剩下 $s_l$ 和 $s_r$，总次数为 $\frac{t - 2}{2} + 1 = \frac{t}{2}$

若 $2 \nmid t$ 则 $2 \nmid t - 2$，那么消 $\frac{t - 2}{2}$ 次之后就会剩下 $s_l$ 和 $s_r$，总次数为 $\frac{t - 3}{2} + 2 = \frac{t + 1}{2}$

整理得此时答案为 $\lceil \frac{t}{2} \rceil$，信心 +1。

### 第二种情况

考虑 $s_l = s_r$。

此时由于缩块了，所以 $s_{l+1} \neq s_r$，转化为第一类问题。

最后一次合并的时候会把第一个数带进去，所以此时答案为 $\lceil \frac{t - 1}{2} \rceil$，信心 +1。

---

最后整理得答案为 $\lceil \frac{t - [ s_l  = s_r ]}{2} \rceil$，信心 +10。

于是你写出了代码，并 AC 了，信心变化：$x \rightarrow \inf$。

## code

```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

const int N = 1e5 + 5;

int n, q, a[N], pre[3][N];

int f(int op, int l, int r){
	if (a[l] == op && a[l - 1] == op) return pre[op][r] - pre[op][l - 1] + 1;
	return pre[op][r] - pre[op][l - 1];
}

int main(){
	cin >> n >> q;
	
	a[0] = -1;
	string _; cin >> _; for (int i = 1; i <= n; i ++ ) a[i] = _[i - 1] - 'A';
	
	for (int i = 1; i <= n; i ++ ){
		pre[0][i] = pre[0][i - 1];
		pre[1][i] = pre[1][i - 1];
		pre[2][i] = pre[2][i - 1];
		if (a[i] != a[i - 1]) pre[a[i]][i] ++;
	}
	
	while (q -- ){
		int l, r; cin >> l >> r;
		
		int fa = f(0, l, r);
		int fb = f(1, l, r);
		int fc = f(2, l, r);
		
		cout << min({fa + fb, fb + fc, fa + fc, (fa + fb + fc - (a[l] == a[r]) + 1) / 2}) << "\n";
	}
}
```

---

### 题解 3：[AGC059A] My Last ABC Problem

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-09-04 08:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/v4ksocrx

[**或许更好的阅读体验。**](https://www.cnblogs.com/rgw2010/p/22751253)

好好好，喜欢对脑电波。

### 思路：

首先可以将相同字符缩成一段，那么每次操作 $[l, r]$ 时可以将 $l$ 和 $r$ 分别变成和 $s_{l - 1}, s_{r + 1}$ 相同的字符，那就可以合并了，相当于删除了两个字符。

而显然的，一次最多删两个字符，至少可以删一个，因为可能 $s_l = s_r$ 且 $s_{l - 1} \ne s_{r + 1}$ 或者 $s_{l - 1} = s_{r + 1}$ 且 $s_l \ne s_r$；事实证明，对于一个长度 $n \ge 5$ 的字符串，一定可以找到 $l, r$ 满足 $s_l = s_r$ 或者 $s_{l - 1} = s_{r + 1}$（此时可以删两个），这是显然的。

当 $n = 4$ 的时候，手摸一下，发现答案恰好是 $2$，于是偶数时答案是 $\frac{n}{2}$。

否则，最后剩下 $n = 3$ 的时候，显然最后只剩下 $s_1, s_i, s_n$（因为前面删不掉 $s_1, s_n$），于是需要判断 $s_1$ 与 $s_n$ 是否相同即可，相同的话直接操作中间的 $s_i$，否则要操作两次；所以应该是 $\frac{n - 3}{2} + 1 + [s_1 \ne s_n] = \lceil \frac{n - 1 + [s_1 \ne s_n]}{2} \rceil$。

但是这还是把整个段相同字符缩在一起的长度，对于区间 $[l, r]$，考虑 $[s_i \ne s_{i - 1}]$ 时代表了一个段的开头，于是预处理 $[s_i \ne s_{i - 1}]$ 的前缀和 $S$，则区间 $[l, r]$ 缩段后的长度为 $S_r - S_l + 1$。

于是时间复杂度为 $O(n)$。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define fi first
#define se second
#define lowbit(x) (x) & (-(x))
#define popcnt(x) __builtin_popcount(x)
using namespace std;
typedef unsigned long long ull;
typedef long long ll;
const int N = 1e5 + 10;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
    if(x < 0){
        putchar('-');
        x = -x;
    }
    if(x > 9)
      write(x / 10);
    putchar(x % 10 + '0');
}
int n, q, l, r;
int S[N];
char s[N];
int main(){
    n = read(), q = read();
    scanf("%s", s + 1);
    for(int i = 1; i <= n; ++i)
      S[i] = S[i - 1] + (s[i] != s[i - 1]);
    while(q--){
        l = read(), r = read();
        int len = S[r] - S[l] + 1;
        if(len == 1){
            puts("0");
            continue;
        }
        if(len & 1)
          write(((len - 1) >> 1) + (s[l] != s[r]));
        else
          write(len >> 1);
        putchar('\n');
    }
    return 0;
}
```

---

### 题解 4：[AGC059A] My Last ABC Problem

- 作者：Maverik（UID 767740）
- 发布时间：2023-05-26 10:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jdyvaaez

## statement
给出一个长度为 $N$ 的字符串 $S$，$S$ 仅含 `A,B,C`。每次操作选择 $l,r$ 和 $(X,Y,Z)$，$X,Y,Z $ 都是 `A,B,C` 其中之一，且互不相同。接着对于 $S_{[l,r]}$，将 `A` 变成 $X$，`B` 变成 $Y$，`C` 变成 $Z$。

$Q$ 组询问，每次询问 $L,R$，求将 $S_{[L,R]}$ 都变成同一字符的最小操作次数。$1\le N,Q \le 10^5$

## solution

对于操作序列 $a_{1\dots n}$，将其首尾相连，操作同等地对环进行即可。因为对于一个操作区间，对这个区间进行置换，等价于对区间外的字符进行逆置换。


设环的颜色段数为 $n$，显然一次操作减少颜色段数量上界为 $2$。

结论是：**除颜色段形如 $ABC$ 与 $AB$ 外，每次操作都能够减少两个颜色段。**

可以如下考虑此结论：

操作场景分为形如 $AB\dots AB$ 与 $AB\dots BA / ABA$ 两类考虑，发现通过一次操作可以分别变成 $AA\dots BB$ 与 $AA\dots AA/AAA$，均减少两个颜色段。

通过若干次此类操作，如果仍未同色，其一定变为 $ABC$ 或者 $AB$ 的形式，分别需要 $2$ 次与 $1$ 次减少一个颜色段的操作。

综上所述，最多会进行一次减少一个颜色段的操作。

因此对于询问 $l,r$，答案为 $\left\lceil\frac{\left(\sum_{i=l}^{r-1} s_{i} \neq s_{i+1}\right)+\left[s_{l} \neq s_{r}\right]}{2}\right\rceil$。

---

### 题解 5：【题解】AGC059A My Last ABC Problem

- 作者：ღꦿ࿐（UID 161697）
- 发布时间：2022-12-07 13:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/317tbd8r

蜜蜂的解释是智慧的！

给出一个比较容易想到的解释方式。

首先把一个同颜色段缩成一个字母肯定不影响答案。

将某个串的所有位置变的相同就是 $a_1=a_2=a_3=\dots = a_n$。

最后有 $n-1$ 个相等的相邻位置，我们要改变所有相邻的不相同位置。

让相邻的 $\texttt{AB}$ 为 \( ， $\texttt{BA}$ 为 \) 

让相邻的 $\texttt{AC}$ 为 \[， $\texttt{CA}$ 为 \] 

让相邻的 $\texttt{BC}$ 为 \{， $\texttt{CB}$ 为 \} 

那么 ABCCBC 可以看作 ( { } { 。

那每次都可以消掉两个对应（左右或右左）的括号消去，即将二者中间那段的字母进行变换， $\texttt{AB\{CC\}BC}$      使  $\texttt C\to\texttt B$。

这样无论如何都不会改变开头的和结尾的字母。 

这样总是可以消去到只剩三个括号（四段字母）。

若剩下四段，则把不同的两个改成出现多的那种即可。

若剩下三段，若首尾相同则只需要一次，否则需要两次。

若剩下两段，只需要一次。

若剩下一段，不需要。

综上所述，答案为 $\lceil \frac{d + [a_l\neq a_r]}{2}\rceil$。

蜜蜂的神秘解释：

可以看作一个环状序列，这样无论如何每次都能减少 2 个不同位置（如有）。

所以答案就是上述。

拿个前缀和算下段数就行了，时间复杂度 $O(n+q)$。



```cpp
read(n , q);
read(S + 1) ;
cnt[1] = 1 ; 
rep(i,2,n) {
    cnt[i] = cnt[i - 1] + (S[i] != S[i - 1]) ;
}
while(q --) {
    static int l , r; 
    read(l , r);
    static int dif ; 
    dif = cnt[r] - cnt[l - 1] - (S[l] != S[l - 1]) ; 
    wrt(S[l] == S[r] ? (dif + 1) / 2 : dif / 2 + 1 , '\n') ; 
}

```

---

### 题解 6：题解：AT_agc059_a [AGC059A] My Last ABC Problem

- 作者：_Flame_（UID 542309）
- 发布时间：2024-07-22 16:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5f0yab7b

### $\text{solution}$

聪明题。

首先可以发现，给定的区间 $[l,r]$ 内相同字符一定同时变化，不影响结果，所以我们把每一段相邻且相同的字符缩成一个，使得相邻字符不等。

考虑将缩完的串划分成小段并将每一段变为同一字符。

- 小段长度为 $3$，发现只有两种，手玩可知，形如 `ABA` 的需要一次变换，形如 `ABC` 的需要两次变换。
- 小段长度为 $4$，发现形如 `ABAB`，`ABAC`，`ABCA` 的三种情况都需要两次变换。
- 小段长度 $\ge 5$，这种情况一定可以通过上面两种情况消除为长度为 $3$ 或 $4$ 的。

每次缩完的串长度会减少 $2$，分类讨论最后的情况即可。

---

### 题解 7：[AGC059A] My Last ABC Problem

- 作者：enucai（UID 169574）
- 发布时间：2022-12-07 11:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/11n3ix2y

## A - My Last ABC Problem

考虑给你一个串，怎么计算答案。

结论：一个串的最小操作步数为 $\lceil\dfrac{(\sum_{i=l}^{r-1}s_i\not=s_{i+1})+[s_l\not=s_r]}{2}\rceil$。

关注相邻两个字符不同的对数，我们发现一次操作最多能让这个对数 $-2$（操作段内的对数不变，两边的各 $-1$）。

注意开头与结尾也是相邻的，所以答案的下界就显而易见了。

操作时只要每次操作一个能让这样对数 $-2$ 的串即可。

提交记录：[link](https://atcoder.jp/contests/agc059/submissions/37025776)。

---

