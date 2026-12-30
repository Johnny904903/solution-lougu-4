# AT_agc045_a [AGC045A] Xor Battle

- 难度：提高+/省选−（difficulty=5）
- 标签：线性基
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc045_a

## 题目描述

有 $2$ 个人，编号分别为 $0$ 和 $1$。还有一个初始值为 $0$ 的变量 $x$。接下来这两个人要进行一个游戏。游戏共进行 $N$ 轮，在第 $i$ 轮（$1 \leq i \leq N$）中，将进行如下操作：

- 编号为 $S_i$ 的人可以选择以下两种操作之一：
  - 用 $x \oplus A_i$ 替换 $x$。这里 $\oplus$ 表示按位异或运算。
  - 什么都不做。

编号为 $0$ 的人的目标是让最终 $x=0$，而编号为 $1$ 的人的目标是让最终 $x \neq 0$。

请判断当两个人都采取最优策略时，最终 $x$ 是否等于 $0$。

对于每组输入，请回答 $T$ 个测试用例。

## 输入格式

输入从标准输入读入。输入的第一行为：

> $T$

接下来有 $T$ 个测试用例。每个测试用例如下格式：

> $N\\ A_1\ A_2\ \cdots\ A_N\\ S$

## 输出格式

对于每个测试用例，如果最终 $x=0$，输出 `0`，否则输出 `1`。每个测试用例输出一行。

## 样例

### 样例输入 #1

```text
3
2
1 2
10
2
1 1
10
6
2 3 4 5 6 7
111000
```

### 样例输出 #1

```text
1
0
0
```

## 提示

### 限制

- $1 \leq T \leq 100$。
- $1 \leq N \leq 200$。
- $1 \leq A_i \leq 10^{18}$。
- $S$ 是仅由 `0` 和 `1` 组成的长度为 $N$ 的字符串。
- 输入的所有数均为整数。

### 样例解释 1

对于第 $1$ 个测试用例，如果编号为 $1$ 的人将 $x$ 替换为 $0 \oplus 1=1$，无论编号为 $0$ 的人怎么操作，最终 $x \neq 0$。对于第 $2$ 个测试用例，无论编号为 $1$ 的人做哪种操作，只要编号为 $0$ 的人采取合适的操作，都可以让 $x=0$。

由 ChatGPT 4.1 翻译。

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_agc045_a [AGC045A] Xor Battle

- 作者：Lachiva（UID 1621202）
- 发布时间：2026-09-23 19:32
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/cyqvaims

作为一个只打过 ABC 的蒟蒻，看了一下大佬们的题解，觉得看不懂欸qwq。所以决定写一篇蒟蒻能懂的题解awa。
#### 前置芝士：线性基

线性基是一个支持这些操作的工具↓
- 插入一个数；
- 查询一个数能否被当前集合中的数异或表示；
- 维护一个集合的异或空间（即所有能由集合内元素异或得到的数）。

##### 举个例子：
线性基数组 `b[3..0]`，初始全为 $0$。

注：以下数字均为二进制。
| 插入数字 | 过程 | 结果 |
|---|---|---|
| 1001 | 第 3 位为 1，`b[3]` 空 | `b[3] = 1001` |
| 1010 | 第 3 位为 1，与 `b[3]` 异或 → 0011；第 1 位为 1，`b[1]` 空 | `b[1] = 0011` |
| 0010 | 第 1 位为 1，与 `b[1]` 异或 → 0001；第 0 位为 1，`b[0]` 空 | `b[0] = 0001` |
| 0001 | 第 0 位为 1，与 `b[0]` 异或 → 0000 | 不用存 |
| 1000 | 第 3 位为 1，与 `b[3]` 异或 → 0001；再与 `b[0]` 异或 → 0000 | 不用存 |

最终线性基：

```
b[3] = 1001
b[1] = 0011
b[0] = 0001
```

这三个数就能异或出原来五个数能表示的所有结果。

如果还不熟悉线性基，可以看这里→ [OI Wiki 线性基](https://oi-wiki.org/math/basis/)。
#### 题外话

说实话这题刚看的时候我都懵了，因为两个人目标相反，而且每轮还能选择异或或者不异或（~~要不是标签提示和大佬们的题解我都不会想到线性基~~）

正着想了好久没想出来，突然觉得可以直接正难则反。所以其实只要从最后一轮倒着往前想，思路会一下子清楚很多。

---
#### 1. 思路
首先要想编号 $0$ 胜的话，最后一轮结束之后，满足的数字只有 $0$。

然后我们往前倒推。假设现在已经到了第 $i$ 轮开始之前，当前数字是 $x$。我们想知道：对于哪些 $x$，编号 $0$ 是有必胜策略的。那么 $x$ 就叫作能赢的数字。

##### 一、编号 $0$ 操作
如果后面的能赢的数字集合是 $V$，那么这一轮之后，能赢的数字就是：
- 原来 $V$ 里面的所有数字；
- 这些数字分别异或 $a_i$ 之后得到的所有数字。

换句话说，就是把 $a_i$ 加入这个集合，让集合里所有数字和 $a_i$ 异或之后的结果也都在里面。这个性质正好就是异或线性基能维护的东西。所以遇到 $0$，我们就相当于把 $a_i$ 插入线性基。

##### 二、编号 $1$ 操作

编号 $0$ 要保证无论编号 $1$ 怎么选，最后自己都能赢。

也就是说，当前数字 $x$ 必须同时满足两个条件：
- $x$ 本身在后面的能赢数字集里；
- $x$ 异或 $a_i$ 之后，也还在后面的能赢数字集里。

那什么时候这两个条件能同时成立呢？

那就要看 $a_i$ 能不能被后面的能赢数字集表示出来。

1. 如果 $a_i$ 已经能被这个集合表示，那么这个集合对异或封闭，$x$ 在里面，$x$ 异或 $a_i$ 也一定在里面。所以集合不变。

2. 如果 $a_i$ 不能被这个集合表示，那就不存在任何一个 $x$，能同时让 $x$ 和 $x$ 异或 $a_i$ 都在集合里。这时候编号 $1$ 就赢了。

所以遇到 $1$ 操作的时候，我们就查一下 $a_i$ 能不能被当前线性基表示。如果不能，直接输出 $1$，说明编号 $1$ 必胜。如果能，就继续往前推。

---
#### 2. 具体做法
从最后一轮往前扫。

准备一个线性基，一开始是空的：

- 编号 $0$ 操作时，就把对应的 $a_i$ 插入线性基。

- 编号 $1$ 操作时，就查询 $a_i$ 能不能被当前线性基表示。如果不能表示，说明编号 $1$ 必胜，输出 $1$。

如果从后往前全部扫完，都没有出现不能表示的情况，那就说明初始数字 $0$ 时编号 $0$ 有必胜策略，输出 $0$。

---
#### 3. 时间复杂度：
线性基插入和查询为 $O(\log A)$，总时间复杂度为 $O(N\log A)$，空间 $O(\log A)$。

---
#### 4. 代码：
添加了一些注释，方便理解~
```cpp
#include <bits/stdc++.h>
using namespace std;
const int lg = 61;    // 线性基最大位数（10^18 < 2^60）
long long t, n, a[205], b[lg];    // b 是线性基数组
// 向线性基中插入 x，成功插入返回 1
bool insert(long long x) {
    for (int i = lg - 1; i >= 0; i--) {
        if (!((x >> i) & 1)) continue;    // 当前位为 0，跳过
        if (b[i] == 0) return b[i] = x, 1;    // 该位为空，放入 x
        x ^= b[i];    // 消去当前位
    }
    return 0;    // x 能被已有基表示
}
// 查询 x 是否能由当前线性基异或表示
bool check(long long x) {
    for (int i = lg - 1; i >= 0; i--) {
        if (!((x >> i) & 1)) continue;
        if (b[i] == 0) return 0; // 无法表示
        x ^= b[i];
    }
    return 1; // 可以表示
}
int main() {
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin >> t;
    while (t--) {
        cin >> n;
        for (int i = 1; i <= n; i++) cin >> a[i];
        string s; cin >> s;     // s[i - 1] 表示第 i 轮谁操作
        memset(b, 0, sizeof b);     // 多测不清空，爆零两行列qwq
        bool ans = 0;     // ans = 1 表示编号 1 必胜
        // 从后往前倒推
        for (int i = n; i; i--) {
            if (s[i - 1] == '0') insert(a[i]);    // 编号 0 操作，把 a[i] 加入线性基
            else if (!check(a[i])) {    // 编号 1 操作，查询 a[i] 能否被表示
                ans = 1;    // 编号 1 必胜
                break;
            }
        }
        cout << ans << "\n";
    }
    return 0;
}
```
作者大大太菜了，希望这篇题解对你有帮助，有问题欢迎评论区指出awa~

---

### 题解 2：题解：AT_agc045_a [AGC045A] Xor Battle

- 作者：E_M_T（UID 1397028）
- 发布时间：2024-10-10 17:21
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/vcwiwp6t

考虑最后一个决策点的必胜状态。

设经过 $n-1$ 次操作后的数为 $x$，则有：

* 若 $s_n$ 为 $1$，则编号 $1$ 必胜。

即此时若 $x=0$，则 $x\gets x\oplus a_i$，因为有 $a_i\not = 0$。

否则不操作即可。

* 若 $s_n$ 为 $0$，则满足 $x=0$ 或 $x=a_n$ 时编号 $0$ 必胜。

考虑往前推 $n-1$ 处的必胜状态，设经过 $n-2$ 次操作后数为 $x'$。

以下情况默认 $s_n=0$，否则无讨论意义。

* 若 $s_{n-1}$ 为 $0$，则满足 $x'=0$ 或 $x'=a_n$ 或 $x'=a_{n-1}\oplus a_n$ 或 $x'=a_{n-1}$ 时编号 $0$ 必胜。
* 若 $s_{n-1}$ 为 $1$，则满足 $x'\not =0$ 或 $x'\not =a_n$ 或 $x'\not =a_n\oplus a_{n-1}$ 或 $x'\not =a_{n-1}$ 时编号 $1$ 必胜。

维护编号 $0$ 的必胜状态显然比维护编号 $1$ 的要容易。

于是令 $S_i$ 表示进行 $i-1$ 次操作后编号 $0$ 必胜的 $x$ 取值的集合。

则有：

$$S_i=\left\{\begin{matrix}
\{x\mid x\in S_{i+1} \vee x\oplus a_i \in S_{i+1} \}  & s_i=0, \\
\{x\mid x\in S_{i+1} \wedge x\oplus a_i   \in S_{i+1} \} & s_i=1.
\end{matrix}\right.$$

初始值 $S_n=\left\{\begin{matrix}
\{0,a_n\}  & s_n=0, \\
\varnothing & s_n=1.
\end{matrix}\right.$

于是暴力做法是使用 $n$ 个 `set` 来维护 $S$，[代码](https://www.luogu.com.cn/paste/q34fyc2n)。



T 了，考虑优化。

发现如果仅考虑 $s_i=0$， $S_i$ 其实就是 $a_i\sim a_n$ 这一段元素选择若干个之后异或和的取值集合。

第一反应应该是建线性基。

然后考虑 $s_i=1$ 对这个线性基的影响：

* 若 $a_i\in S_{i+1}$，则一定有 $\forall x\in S_{i+1},x\oplus a_i\in S_{i+1}$。线性基没有受到影响。

* 若 $a_i\not \in S_{i+1}$，则一定有 $\not \exists x\in S_{i+1},x\oplus a_i \in S_{i+1}$。此时有 $S_i=\varnothing$。

仅用线性基的定义证明是容易的。

因为第二个情况下可以直接输出答案了，所以 $s_i=1$ 的情况不会影响线性基。

于是维护一个线性基，支持插入和查询一个元素是否能被线性基组成出来。

```cpp
#include<bits/stdc++.h>
#define sd std::
#define int long long
#define inf 0x3f3f3f3f
#define linf 1e18
#define il inline
#define db double
#define ldb long double
#define F(i,a,b) for(int i=(a);i<=(b);i++)
#define f(i,a,b) for(int i=(a);i>=(b);i--)
#define MIN(x,y) (x<y?x:y)
#define MAX(x,y) (x>y?x:y)
#define me(x,y) memset(x,y,sizeof x)
#define pii sd pair<int,int>
#define umap(x,y) sd unordered_map<x,y>
#define pque(x) sd priority_queue<x>
#define X first
#define Y second
#define kg putchar(' ')
#define Fr(a) for(auto it:a)
#define dbg(x) sd cout<<#x<<": "<<x<<sd endl
il int read(){int w=1,c=0;char ch=getchar();for(;ch>'9'||ch<'0';ch=getchar()) if(ch=='-') w=-1;for(;ch>='0'&&ch<='9';ch=getchar()) c=(c<<3)+(c<<1)+ch-48;return w*c;}
void printt(int x){if(x>9) printt(x/10);putchar(x%10+48);}
il void print(int x){if(x<0) putchar('-'),printt(-x);else printt(x);}
il void put(int x){print(x);putchar('\n');}
il void printk(int x){print(x);kg;}
const int N=1e5+10;
int n;
int d[66];
void insert(int x)
{
	f(i,62,0)
	{
		if(!(x&(1ll<<i))) continue;
		if(d[i]) x^=d[i];
		else
		{
			d[i]=x;
			break;
		}
	}
}
int find(int x)
{
	f(i,62,0)
	{
		if(!(x&(1ll<<i))) continue;
		if(d[i]) x^=d[i];
		else return 0;
	}
	return 1;
}
int a[N];
char s[N];
il void solve()
{
	n=read();
	F(i,1,n) a[i]=read();
	F(i,0,65) d[i]=0;
	scanf("%s",s+1);
	f(i,n,1)
	{
		if(s[i]=='0') insert(a[i]);
		else if(!find(a[i])) return puts("1"),void();
	}
	puts("0");
}
signed main()
{
	int T=1;
	T=read();
	while(T--) solve();
    return 0;
}


```

---

### 题解 3：题解：AT_agc045_a [AGC045A] Xor Battle

- 作者：Philia093_SR（UID 1806691）
- 发布时间：2026-07-12 20:58
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/q7jakxd7

考虑 DP。

$dp_{i,j}$ 表示第 $i$ 轮开始，变量值 $j$，双方用最优策略，$x=0$ 是否必然发生。（$x=1$ 为必然）

初始：$dp_{n+1,0}=1$，其他 $dp_{n+1,j}=0$。

转移：
$$
\left\{\begin{matrix}
dp_{i,j}=dp_{i+1,j\oplus a_i}~\&~dp_{i+1,j},&(s_i=0)\\
dp_{i.j}=dp_{i+1,j\oplus a_i}~\mid~dp_{i+1,j},&(s_i=1)
\end{matrix}\right.
$$
答案：$dp_{1,0}$。

复杂度太高，考虑优化。

为真的 dp 构成一个集合。具体地，$S_i=\{j\mid dp_{i,j}=1\}$。

初始： $S_{n+1}=\{0\}$。

转移：
$$
\left\{\begin{matrix}
S_i=S_{i+1}\cup (S_{i+1}\oplus a_i),&s_i=0\\
S_i=S_{i+1}\cap (S_{i+1}\oplus a_i),&s_i=1
\end{matrix}\right.
$$
（其中 $S\oplus a=\{x\oplus a\mid x\in S\}$）

上述可用线性基维护。

详细地，令 $S=V\oplus c$，$V$ 是线性子空间（异或封闭），$c$ 是偏移量。

当 $s_i=0$，即 $S_i=S_{i+1}\cup (S_{i+1}\oplus a_i)$，讨论 $2$ 种情况：

- $A\in V$，有 $S\oplus A=S$，集合不变。

- $A\notin V$，并集为 $\text{span}(V,A)\oplus c$。$\text{span}$ 表示合并 $V$ 和 $A$ 后的新空间。

  代码上，相当于将 $A$ 插入线性基，偏移量不变。

当 $s_i=1$，即 $S_i=S_{i+1}\cap (S_{i+1}\oplus a_i)$，同样 $2$ 种：

- $A\in V$，同理，集合不变。

- $A\notin V$，则 $A$ 与 $S$ 无交集，即 $\varnothing$。

  如此之后任意操作集合保持 $\varnothing$ 不变，dp 全为 $0$。

观察到偏移量 $c$ 不变，恒为 $0$。

最终检查 $0\in S_1$。因为只要不为空集合一定包含 $0$（初始为 $\{0\}$），则等价于检查 $S_1\ne\varnothing$。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 202;
int n;
long long a[N];
string s;

struct linear_basis {                          // 线性基 
	long long base[60];
	
	linear_basis() {
		memset(base, 0, sizeof(base));
	}
	
	bool insert(long long x) {
		for (int i = 59; i >= 0; --i) {
			if ((x >> i) & 1) {
				if (!base[i]) {
					base[i] = x;
					return 1;
				}
				x ^= base[i];
			}
		} 
		return 0;
	}
	
	bool contains(long long x) {
		for (int i = 59; i >= 0; --i) {
			if ((x >> i) & 1) {
				if (!base[i]) {
					return 0;
				}
				x ^= base[i];
			}
		}
		return 1;
	}
};

bool solve() {
	cin >> n;
	for (int i = 0; i < n; ++i) {
		cin >> a[i];
	}
	cin >> s;
	
	linear_basis lb;
	for (int i = n - 1; i >= 0; --i) {
		if (s[i] == '0') {
			lb.insert(a[i]);                   // 插入 
		} else {
			if (!lb.contains(a[i])) {          // 检查存在性 
				return 1;                      // 不存在，那么空集，后续 dp 恒为 0，答案为 1 
			}
		}
	}
	return 0;                                  // 说明不是空集，答案为 0 
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	
	int t;
	cin >> t;
	while (t--) {
		cout << solve() << '\n';
	} 
	
	return 0;
} 
```

---

### 题解 4：题解 [AGC045A] Xor Battle

- 作者：Jsxts_（UID 94777）
- 发布时间：2023-03-08 14:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/83qnt3lp

线性基好题。

考虑从后往前枚举，设 $S_i$ 表示前 $i$ 步做完后 $0$ 必胜的 $x$ 集合。

那么当 $p_i=0$ 时， $S_i$ 相当于 $S_{i+1}$ 并上 $S_{i+1}$ 中所有数与 $a_i$ 的异或值，即 $S_i=S_{i+1}\cup \{x\oplus a_i|x\in S_{i+1}\}$。而当 $p_i=1$ 时，$S_i=\{x|x\in S_{i+1}$ 且 $x \oplus a_i\in S_{i+1}\}$。

根据 $S$ 的性质，发现 $S$ 是所有 $p_i=0$ 的 $a_i$ 取若干个异或得到的数的集合，并且若 $x\in S_i,y\in S_i$，则 $x\oplus y\in S_i$，所以当 $p_i=1$ 时，如果 $a_i\in S_{i+1}$，则所有 $x\oplus a_i\in S_{i+1}$，即 $S_i=S_{i+1}$。而当 $a_i\notin S_{i+1}$ 时，对于任意的 $x$，$x$ 和 $x\oplus a_i$ 不可能同时在集合里（由上面性质），所以 $S_i=\emptyset$，即 $1$ 获胜。

我们可以维护集合 $S$ 的线性基，这样插入和查询是否 $a_i\notin S_{i+1}$ 都很方便。
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int inf = 2e9;
inline ll read() {
	ll s = 0,f = 1;char ch = getchar();
	while (!isdigit(ch)) f = ch == '-' ? -1 : 1, ch = getchar();
	while (isdigit(ch)) s = (s << 3) + (s << 1) + ch - '0', ch = getchar();
	return s*f;
}
ll a[210];
struct Linear_Basis {
	ll p[65];
	bool ins(ll x) {
		for (int i = 62;~i;i -- ) {
			if (!(x >> i & 1)) continue;
			if (!p[i]) {
				p[i] = x;
				return 1;
			}
			x ^= p[i];
		}
		return 0;
	}
}L;
char s[210];
int main() {
	int T = read();
	while (T -- ) {
		int n = read();
		for (int i = 1;i <= n;i ++ ) a[i] = read();
		scanf("%s",s+1);
		for (int i = 0;i <= 62;i ++ ) L.p[i] = 0; 
		for (int i = n;i;i -- ) {
			if (L.ins(a[i]) && s[i] == '1') {
				puts("1");
				goto bre;
			}
		}
		puts("0");
		bre:;
	}
	return 0;
}
```

---

### 题解 5：题解：AT_agc045_a [AGC045A] Xor Battle

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-11-19 08:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tha2aiqi

线性基。

首先手玩一下不难发现，对于一个集合 $s$，如果 $a$ 和 $b$ 能被 $s$ 中的数异或出来，那么 $a \oplus b$ 也行，并且这个是充要条件，证明的话考虑直接拆式子之后直接异或即可。

那么我们只需验证每个 $s_i = 1$ 的 $a_i$ 能否被他后面的 $s_i = 0$ 的 $a_i$ 异或出来即可，都能那么就是 $0$，否则是 $1$。实现的话倒着做加线性基。做完了。

[code](https://atcoder.jp/contests/agc045/submissions/80929021)

---

### 题解 6：题解：AT_agc045_a [AGC045A] Xor Battle

- 作者：stripe_python（UID 928879）
- 发布时间：2026-11-16 20:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6q98kurh

扫描 $i=n\to 1$ 用线性基维护玩家 $0$ 必胜的线性空间 $U$，初始 $U=\{0\}$。

- 若 $S_i=0$，将 $x=a_i$ 插入线性基 $U$。
- 若 $S_i=1$，判定 $x \in U$ 是否成立。只要 $x\notin U$，玩家 $0$ 无法防御对手的两种决策，直接判 $1$ 胜。

若玩家 $1$ 无法取胜，由于 $0 \in U$ 故玩家 $0$ 必胜。

复杂度 $O(n \log V)$。[submission](https://atcoder.jp/contests/agc045/submissions/80892512)。

---

### 题解 7：[AGC045A] Xor Battle

- 作者：Zr_Climber（UID 1031718）
- 发布时间：2026-10-28 14:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ewjlqyn6

按照套路，每个人都知道做出选择后的胜负情况，所以我们倒序处理。

下记编号为 $0$ 的人是甲，另一人是乙。

我们假设最后的数是 $0$，如果到开头仍然是 $0$，那么说明正序遍历时甲会胜利，否则乙获胜。

每人的操作相当于取一些值异或起来，可以使用**线性基**。遍历时依次插入，如果当前是乙操作并且所选的数 $x$ 不能用线性基表示，说明甲无法找到一组异或和等于 $x$ 的数，乙就获胜了。

时间复杂度 $O(N\log \max A)$。

[代码与记录](https://atcoder.jp/contests/agc045/submissions/80438608)

---

### 题解 8：题解：AT_agc045_a [AGC045A] Xor Battle

- 作者：mahaorui2012（UID 923953）
- 发布时间：2026-01-19 20:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1hagnrfk

# 思路

首先不是 SG 函数，那么就得倒着分析过程。

发现只有 $s_i=0$ 的情况很好看：

- 在第 $n$ 次，若 $s_n=0$，则需要在第 $n-1$ 次操作结束后 $x\in \{0,a_n\}$。
- 在第 $n-1$ 次，若 $s_{n-1}=s_n=0$，则需要在第 $n-2$ 次操作结束后 $x\in \{0,a_n,a_{n-1},a_n\oplus a_{n-1}\}$。
- 记 $S_i$ 为第 $i$ 次操作前为了 $0$ 胜利 $x$ 可以的取值，则若 $s_k=0$，$S_k=\{x|v\in S_{k+1},x=v \text{或} x=v\oplus a_k\}$，即往 $S_{i+1}$ 中插入一个数然后计算哪些数能被 $S_{i+1}$ 中元素任意组合异或得到。

维护一个集合能异或出来哪些数，自然地想到线性基。

在 $s_i=1$ 的时候，类似地，分析 $x$ 的取值。在第 $k$ 次，若 $s_k=1$，$x\notin S_{k+1}$ 则不操作即可，否则发现有两种情况：

- $s_k\in S_{k+1}$。

那么，若操作之前 $x\in S_{k+1}$，则操作后仍有 $x\in S_{k+1}$。综上，$S_k=S_{k+1}$。

- $s_k\notin S_{k+1}$

若操作之前 $x\in S_{k+1}$，直接令 $x\leftarrow x\oplus S_{k+1}$ 即可让 $x\notin S_{k+1}$，所以 $S_k=\emptyset$，即 $S_1=\emptyset$、

综上，出现了第二种情况则 $1$ 胜利，否则 $0$ 胜利。直接模拟即可。

# AC CODE

```cpp
#include <iostream>
#define int long long
using namespace std;

const int N=205,LOGN=62;

int arr[N];
bool s[N];

int d[LOGN];
void insert(int x){
	for(int i=LOGN-1;i>=0;--i){
		if(x&(1ll<<i)){
			if(!d[i]){
				d[i]=x;
				return ;
			}else{
				x^=d[i];
			}
		}
	}
}
bool canget(int x){
	for(int i=LOGN-1;i>=0;--i){
		if(x&(1ll<<i)){
			if(!d[i]){
				return false;
			}else{
				x^=d[i];
			}
		}
	}return true;
}

signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);

	int t;
	cin>>t;
	while(t--){
		int n;
		cin>>n;
		for(int i=1;i<=n;++i){
			cin>>arr[i];
		}for(int i=1;i<=n;++i){
			char c;
			cin>>c;
			s[i]=(c-'0');
		}
		for(int i=0;i<LOGN;++i){
			d[i]=0;
		}bool flag=true;
		for(int i=n;i>=1;--i){
			if(!s[i]){
				insert(arr[i]);
			}else{
				if(canget(arr[i])){
					continue;
				}else{
					flag=false;
					break;
				}
			}
		}cout<<(flag?"0\n":"1\n");
	}
	return 0;
}
```

---

