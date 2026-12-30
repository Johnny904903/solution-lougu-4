# AT_arc206_c [ARC206C] Tree Sequence

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc206_c

## 题目描述

长度为 $N$ 的整数序列 $B = (B_1, \ldots, B_N)$，其中每个元素 $B_i$ 满足 $1 \leq B_i \leq N$，被称为好序列，当且仅当它满足以下条件：

- 对于每一个区间 $[l, r]$（$1 \leq l \leq r \leq N$），存在一个整数 $x$（$l \leq x \leq r$），使得以下条件成立：
    - 准备一个包含 $N$ 个顶点（从 $1$ 到 $N$ 编号）、没有边的图。对于每一个 $l \leq i \leq r$，如果 $i \neq x$，就在顶点 $i$ 和顶点 $B_i$ 之间连一条边。此时，顶点 $l, l+1, \ldots, r$ 构成一棵树。即这些顶点是连通的。

给定一个长度为 $N$ 的序列 $A = (A_1, \ldots, A_N)$，其中每个元素要么是 $1$ 到 $N$ 之间的整数，要么是 $-1$。请你计算，有多少种方法可以将 $A$ 中所有的 $-1$ 替换为 $1$ 到 $N$ 之间的整数，使得序列 $A$ 成为一个好序列。答案对 $998244353$ 取模。

## 输入格式

输入为标准输入，格式如下：

> $N$  $A_1$  $\cdots$  $A_N$

## 输出格式

输出一个整数，表示有多少种不同的替换方式使序列 $A$ 成为好序列，结果对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
3
-1 -1 -1
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
3
-1 3 -1
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
6
2 3 -1 -1 -1 -1
```

### 样例输出 #3

```text
21
```

## 提示

### 样例解释 1

满足题目条件的替换有如下七种：

- $(1,1,2)$
- $(2,1,2)$
- $(2,2,2)$
- $(2,3,1)$
- $(2,3,2)$
- $(2,3,3)$
- $(3,1,2)$

以 $A=(1,1,2)$ 为例，区间 $[1,2]$ 可以通过选取 $x=1$ 来验证。此时连接了顶点 $2$ 和 $A_2=1$，顶点 $1,2$ 形成一棵树。

其余区间 $[1,1]$、$[2,2]$、$[3,3]$、$[2,3]$、$[1,3]$ 也都能满足条件，所以 $(1,1,2)$ 为好序列。

### 样例解释 2

满足条件的替换有如下三种：

- $(2,3,1)$
- $(2,3,2)$
- $(2,3,3)$

### 数据范围

- 所有输入值均为整数。
- $1 \leq N \leq 2 \times 10^5$
- $1 \leq A_i \leq N$ 或 $A_i = -1$。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：[ARC206C] Tree Sequence 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2025-09-29 22:25
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/mqc2x10g

简单找性质题。

对于所有区间这个限制很严格，尝试放松限制。考察区间长度 $=2$，即对于 $A_i,A_{i+1}$ 两个数，条件等价于 $A_i=i+1\lor A_{i+1}=i$，其中 $\lor$ 表示析取，即只需要满足两个条件中的一个。发现只要长度 $=2$ 的条件满足了，所有条件自然地就满足了——每相邻两个元素之间都有一条边，一段长度为 $k$ 的区间就会被一条长度为 $k-1$ 的链连起来。

于是就可以 DP 了：设 $f_{i,0/1}$ 表示当前考虑了前 $i$ 个元素，是否满足 $A_i=i+1$。$f_{i-1}\to f_i$ 时只要对于 $i$，两个条件满足一个就可以转移。转移系数的推导是简单的，具体可以参考代码。时间复杂度 $O(n)$。

代码中的数组是 0-indexed 的。

放代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int P=998244353;
inline int add(int x,int y){
  int s=x+y; if(s>=P)s-=P; return s;
}
inline void self_add(int &x,int y){
  if((x+=y)>=P)x-=P;
}
int main(){
  ios::sync_with_stdio(false);
  cin.tie(0); cout.tie(0);
  int n; cin>>n;
  vector<int> a(n);
  for(auto &i:a)cin>>i,i-=i>0;
  vector<int> f(2); f[1]=1;
  for(int i=0;i<n;i++){
    vector<int> g(2);
    if(~a[i]){
      if(a[i]==i-1)self_add(g[0],add(f[0],f[1]));
      // 往前满足条件
      else if(a[i]==i+1)self_add(g[1],f[1]);
      // 往后满足条件
      else self_add(g[0],f[1]);
      // 上一个元素往后的条件必须满足，这个元素往前后的条件都一定不满足
    } // a[i] 的值确定
    else{
      // 类似于前面，只是每种转移多了一个系数
      if(i)self_add(g[0],add(f[0],f[1]));
      self_add(g[0],1ll*f[1]*(n-((bool)i)-(i<n-1))%P);
      if(i+1<n)self_add(g[1],f[1]);
    } // a[i] 的值可以随便选
    f=move(g);
  }
  cout<<add(f[0],f[1])<<endl;
  return 0;
}
```

---

### 题解 2：题解：AT_arc206_c [ARC206C] Tree Sequence

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-09-03 15:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ipss61rs

注意到如果长度为 $2$ 的区间都无法满足条件那么长度 $\ge 2$ 的区间就更不能满足条件了，因为后者可以由前者拼出。因此只用考虑前者。

于是就可以 DP。设 $f_{i,1/0}$ 为考虑前 $i$ 个数，第 $i$ 个数是否是 $i + 1$ 的方案数。转移根据 $a_i$ 确定：

- 若 $a_i = -1$：
  - 对于 $f_{i,0}$ 而言，如果前一个状态是 $f_{i-1,1}$ 那么 $a_i$ 除了 $i + 1$ 随便填，如果前一个状态是 $f_{i-1,0}$ 那么为了保证连通性 $a_i$ 只能填 $i - 1$。转移为 $f_{i,0} = f_{i-1,1} \times (n - 1) + f_{i-1,0}$。
  - 对于 $f_{i,1}$ 而言，前一个状态必须为 $f_{i-1,1}$，转移为 $f_{i,1} = f_{i-1,1}$。
- 反之若 $a_i = i + 1$ 那么转移为 $f_{i,1} = f_{i-1,1}$。
- 反之若 $a_i = i - 1$ 那么转移为 $f_{i,0} = f_{i-1,0} + f_{i-1,1}$。
- 反之转移为 $f_{i,0} = f_{i-1,1}$。

初始状态 $f_{0,1} = 1$。

时间复杂度 $O(n)$。

:::success[CODE]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e+5 + 5, mod = 998244353;
int n;
int a[maxn], f[maxn][2];
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n;
    if (n == 1) {
        cout << 1;
        return 0;
    }
    f[0][1] = 1;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        if (a[i] == -1) {
            f[i][0] = (f[i - 1][1] * (n - 1) % mod + f[i - 1][0]) % mod;
            f[i][1] = f[i - 1][1];
        } else if (a[i] == i + 1) f[i][1] = f[i - 1][1];
        else if (a[i] == i - 1) f[i][0] = (f[i - 1][0] + f[i - 1][1]) % mod;
        else f[i][0] = f[i - 1][1];
    }
    cout << (f[n][0] + f[n][1]) % mod;
    return 0;
}
```

:::

欢迎找错，欢迎 hack。

---

### 题解 3：题解：AT_arc206_c [ARC206C] Tree Sequence

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-28 15:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nq8atw5w

## Solution

首先可以发现，长度为 $2$ 的区间限制是最紧的。

换句话说，保证了长度为 $2$ 的区间符合条件（即存在这个 $x$），就可以保证所有区间都符合条件。但是保证了更大的区间符合条件，长度为 $2$ 的区间不一定满足条件。因此我们只考虑长度为 $2$ 的区间。

设一个区间 $[i,i+1]$。如果 $a_i\neq i+1$，那么必须满足 $a_{i+1}=i$。如果 $a_{i+1}\neq i$，那么必须满足 $a_i=i+1$。这个是填数的方式。

为了简化问题，我们先考虑一个全是 $-1$ 的序列怎么填。

- 若 $a_1\neq 2$，根据上面的填数方式，$a_2=1,a_3=2,\dots,a_n=n-1$，填法是唯一确定的。
- 若 $a_1=2$，则 $a_2$ 随便填，那么假设 $a_2$ 是第一个要填的位置，变成了一个相同的子问题，递归即可。

由第一条，一个关键的问题是如果出现了一个 $a_i\neq i+1$，后面的 $j$ 必须都满足 $a_j=j-1$。

这个东西用搜索实现非常方便，记 $f_{u,s}$ 表示填到第 $u$ 位，前面的数是否（$s=1,0$）都满足 $a_i=i+1$。

根据 $s$ 取值和 $a_u$ 的值是否固定来调整策略，记忆化搜索即可。

## Code

```cpp
// Code By CommandSR (uid 844860)
#include <bits/stdc++.h>
#define int long long
#define pb push_back
#define sz(x) ((int)x.size())
#define F(i,a,b) for (int i=(a);i<=(b);++i)
#define D(i,a,b) for (int i=(a);i>=(b);--i)
#define FIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
using namespace std;
void ckmax(int &x,int y) {x=(x>y)?(x):(y);}
void ckmin(int &x,int y) {x=(x<y)?(x):(y);}
const int N = 2e5 + 5, mod = 998244353;
int n, a[N], f[N][2];
int dfs(int u, int s) {
	// 0 < u-1, 1 = u-1
	if (f[u][s] != -1) return f[u][s];
	if (u == n) {
		if (s) return f[u][s] = (a[u] == -1 ? n : 1);
		else return f[u][s] = (a[u] == -1 || a[u] == n-1);
	}
	if (s) {
		if (a[u] == -1) return f[u][s] = (dfs(u+1, 0) * (n-1) % mod + dfs(u+1, 1)) % mod;
		else if (a[u] == u+1) return f[u][s] = dfs(u+1, 1);
		else return f[u][s] = dfs(u+1, 0);
	} else {
		if (a[u] == -1 || a[u] == u-1) return f[u][s] = dfs(u+1, 0);
		else return f[u][s] = 0;
	}
}
void sol() {
	memset(f, -1, sizeof f);
	cin >> n;
	F(i, 1, n) cin >> a[i];
	cout << dfs(1, 1) % mod << '\n';
}
signed main() {
	FIO
	int T = 1; 
	F(_, 1, T) sol();
	return 0;
}
```

---

### 题解 4：题解：AT_arc206_c [ARC206C] Tree Sequence

- 作者：elsc（UID 750618）
- 发布时间：2025-11-13 16:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/suqo0ycq

对于 $A_i$ 和 $A_{i+1}$，它们合法当且仅当 $A_i = i + 1$ 或 $A_{i + 1} = i$。记 $A_i \rarr A_{i+1}$ 表示 $A_i = i + 1$，$A_{i-1} \larr A_i$ 表示 $A_i = i - 1$，推广到整个序列，一定是 $A_1 \rarr A_2 \rarr \cdots\rarr A_x \larr \cdots \larr A_{n-1} \larr A_n$ 的形式才合法，否则一定存在诸如 $... \larr A_i, A_{i+1} \rarr ...$ 的结构，违背上述准则。对于 $A_x$，显然任何值都可以。

直接枚举 $x$，判断 $[1,x-1]$ 和 $[x+1,n]$ 是否能满足上述形式。考虑到同一个序列可能会有两个合法的 $x$ 存在，钦定 $A_x \ne x+1$ 以避免算重。

```cpp
#include <bits/stdc++.h>
using namespace std;

#define L(i, j, k) for(int i = (j), _e = (k); i <= _e; ++i)
#define R(i, j, k) for(int i = (j), _e = (k); i >= _e; --i)
#define db(...) fprintf(stderr, __VA_ARGS__)
typedef long long ll; typedef pair<int, int> pii;

constexpr int N = 2e5 + 5;
int n;
int a[N];
bool pre[N], suf[N];

int main() {
    ios::sync_with_stdio(false); cin.tie(0);
    cin >> n; L(i, 1, n) cin >> a[i];
    pre[0] = true; L(i, 1, n) pre[i] = pre[i - 1] && (a[i] == -1 || a[i] == i + 1);
    suf[n + 1] = true; R(i, n, 1) suf[i] = suf[i + 1] && (a[i] == -1 || a[i] == i - 1);
    ll ans = 0;
    L(i, 1, n - 1) if (pre[i - 1] && suf[i + 1]) ans += (a[i] == -1 ? n - 1 : (int)(a[i] != i + 1));
    if (pre[n - 1]) ans += (a[n] == -1 ? n : 1);
    cout << ans % 998244353 << '\n';
}

```

---

### 题解 5：题解：AT_arc206_c [ARC206C] Tree Sequence

- 作者：BeBanned（UID 635780）
- 发布时间：2025-09-26 11:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ydvae5aj

简单题。

这种限制首先思考限制紧的再思考限制松的。先看限制 $[i,i+1]$，这个需要保证 $i$ 连向 $i+1$，而 $i+1$ 任意，或者 $i+1$ 连向 $i$ 而 $i$ 任意。

注意到对于每个 $i\in [1,n-1]$，都需要满足 $i$ 和 $i+1$ 连通，于是整个结构必然是连通的，于是其他限制自然就满足了。换句话说，我们认为这 $n-1$ 个长度为 $2$ 的限制支配了其他限制。

于是我们的限制只在相邻两个之间，考虑 dp，设 $f_{i,0/1/2}$ 代表考虑前 $i$ 个位置，$i$ 位置连向了 $i-1$ 还是 $i+1$ 还是其他的。转移是平凡的，注意特判 $1$ 和 $n$ 位置的转移即可。

于是我们就做完了。

---

### 题解 6：题解：AT_arc206_c [ARC206C] Tree Sequence

- 作者：Qiuliyang（UID 1303297）
- 发布时间：2025-10-08 16:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rjv0w7my

# 题解：AT_arc206_c [ARC206C] Tree Sequence

## 题目大意
给定一个序列 $a$，对于每个 $a_i$ 都有 $1 \le a_i \le n$ 或 $a_i = -1$。

定义一个序列是“好的”当且仅当对于每个区间 $[l,r]$ 都存在一个整数 $x（l \le x \le r$），使得对于每一个 $l \le i \le r$，如果 $i \neq x$，就在顶点 $i$ 和顶点 $a_i$ 之间连一条边。此时，顶点 $l,l+1,\dots,r$ 构成一棵树。

现在对于每个 $a_i$，若 $a_i = -1$ 则可以将 $a_i$ 变为 $[1,n]$ 中的任意整数。

问有多少种方法使得最终的序列是一个“好的”序列。

## 题目分析
### 题目性质
不难发现，要想区间长度为 $2$ 的区间都满足要求，那么必须有其中一个数为另一个数的下标。

我们注意到，若 $a_x = x+1$，那么要想区间 $[x-1,x]$ 满足要求，则需 $a_{x-1} = x$。以此类推，整个序列将会是一个“类单峰序列”。

也就是说，所有合法序列都可以表示为：有一个 $a_x$ 为其峰顶。

$$a_i  \begin{cases} = i+1 &i < x \\ \in[1,n] &i = x \\ = i-1 &i > x \end{cases}$$

### 答案统计
我们现在来统计答案。

要是**只存在一个** $1 \le x \le n$ 满足 $a_x \neq x-1$ 且 $a_x \neq x+1$，那么 $a_x$ 为峰顶，判断一下是否有 $l - r > 1$（$l$，$r$ 的定义见下文），就可以直接输出 $1$了。

要是**存在不止一个** $1 \le x \le n$ 满足 $a_x \neq x-1$ 且 $a_x \neq x+1$，那么不存在合法序列，直接输出 $0$。

要是**不存在一个** $1 \le x \le n$ 满足 $a_x \neq x-1$ 且 $a_x \neq x+1$，那么我们记 $l$ 为最大的满足 $a_{l-1} = l$ 的数，$r$ 为最小的满足 $a_{r+1} = r$ 的数。

不难发现，可能的峰顶都在区间 $[l,r]$ 中。

要是 $l - r > 1$ 那么是不存在合法序列的，我们直接输出 $0$。

否则，我们统计答案。

不难发现，要是 $a_x$ 为峰顶，那么 $a_x$ 取 $x-1$ 时和 $a_{x-1}$ 为峰顶，$a_{x-1}$ 取 $x$ 时得到的序列是相同的，$a_x$ 取 $x+1$ 时同理，所以我们要去掉这些重复的特殊情况！

这里我们可以两边都不统计，最后统一计算。

因为相邻两个之间都会有一种特殊情况，所以若是 $a_x$ 为峰顶，那么可以取 $n-2$ 个数，既不能取 $x-1$ 和 $x+1$！

所以 $ans = (r-l+1) \times (n-2)$。

现在来计算特殊情况，因为每两个相邻的之间都会有一种特殊情况，所以 $ans \gets ans + r-l$。

但是，$a_l$ 时可以取到 $l-1$的，同理 $a_r$ 是可以取到 $r+1$ 的，我们在前面统计时没有算进去，所以 $ans \gets ans + 2$。

最后输出 $ans$ 就行了！

## AC code
```cpp
#include<iostream>
using namespace std;
#define int long long
const int mod = 998244353;
int n,a[200005],l,r,pos,ans;
signed main()
{
	cin >> n;
	l = 1,r = n;
	for(int i = 1; i <= n; i++)
	{
		cin >> a[i];
		if(a[i] == -1) continue;
		if(a[i] == i+1) l = max(l,i+1);
		else if(a[i] == i-1) r = min(r,i-1);
		else if(!pos) pos = i;
		else
		{
			cout << 0 << endl;
			return 0;
		}
	}
	if(l - r > 1)
	{
		cout << 0 << endl;
		return 0;
	}
	if(pos)
	{
		cout << 1 << endl;
		return 0;
	}
	ans = r-l;
	ans += ((r-l+1)*(n-2))%mod;
	ans %= mod;
	ans += 2;
	ans %= mod;
	cout << ans << endl;
	return 0;
}
```

---

### 题解 7：题解：AT_arc206_c [ARC206C] Tree Sequence

- 作者：leather_handbag（UID 1025679）
- 发布时间：2025-10-08 21:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7eixfxfe

## 思路
题目中说要构成树，但考虑构成树比较复杂，于是先考虑链是否可行。如果要构成链，则对于 $a_i$，它需要为 $i+1$ 或 $i-1$，只有一个位置 $x$ 不需要，而且 $x$ 左边必须向左连，右边必须向右连，否则链就会断开。

预处理一个前缀链和后缀链，找到 $x$ 的位置，非 $x$ 的位置计算答案即刻。

---

### 题解 8：题解：AT_arc206_c [ARC206C] Tree Sequence

- 作者：zengziqvan（UID 935908）
- 发布时间：2025-09-26 09:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4v0ef2as

首先注意到一个性质：相邻两个数 $i,i+1$，$A_i$ 填 $i+1$ 与 $A_{i+1}$ 填 $i$ 至少有一个满足。且如果一个区间内所有相邻数字都满足该条件则该区间合法。

于是设 $f_{i,j}$ 表示填完前 $i$ 个位置且第 $i$ 个位置填 $j$ 的方案数。

转移大力分讨：

- 如果 $A_i=i-1$ 则 $f_{i,j}\gets \displaystyle\sum_{k=1}^{n} f_{i-1,k}$。

- 否则如果 $A_i\ne -1$ 则 $f_{i,j}\gets f_{i-1,i}$。

- 否则：

$$f_{i,j}\gets \begin{cases}\displaystyle \sum_{k=1}^{n}f_{i-1,k}&j=i-1\\f_{i-1,i}&\operatorname{otherwises} \end{cases}$$

使用线段树大力维护即可做到 $O(n\log n)$。

[submission](https://atcoder.jp/contests/arc206/submissions/69534227)

---

### 题解 9：题解：AT_arc206_c [ARC206C] Tree Sequence

- 作者：coding_goat（UID 928805）
- 发布时间：2025-09-28 19:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ta1hzqlo

我们考虑最小的组合：$[a_i,a_{i+1}]$，那么一定有一个 $a_i=i+1$ 或者是 $a_{i+1}=i$。我们令 $a_i=i+1$ 为 `R`，$a_{i}=i-1$ 为 `L`，否则为 `X`。那么序列会形如若干个 `R`，零或一个 `X`，若干个 `L` 组成。

我们来看一些特殊的情况，比如在出现 `L` 之后出现了 `R`，那么就证明这个序列改不好了。答案为 $0$。如果给出的序列里面有出现 `X`，那么就只能老实左边全填 `R` 右边全填 `L` 了。如果这个 `X` 出现在两侧（不一定相邻）都有 `R` 或者都有 `L` 的地方，那么也是不行的，因为不符合我们推出来的结论。

那么我们首先 `X` 能出现的地方是最后一个 `R` 的后面（记作 `l`）以及第一个 `L` 前面（记作 `r`）。考虑出现过 `X` 时，要保证 `X` 不会变成 `L` 和 `R`，那么每个位置有 $n-2$ 种情况。这里情况总数为 $(n-2)(r-l+1)$。

其次考虑 `X` 变成 `L` 或 `R`，考虑这个区间里能出现 $[0,r-l+1]$ 个 `L`，因为 `L` 连续，则这里有 $(r-l+2)$ 种情况。

合并一下变成 $(n-1)(r-l+1)+1$ 种情况。

```cpp
#include<bits/stdc++.h>

#define pii pair<int,int> 
#define pll pair<long long,long long> 
#define ll long long
#define i128 __int128

#define mem(a,b) memset((a),(b),sizeof(a))
#define m0(a) memset((a),0,sizeof(a))
#define m1(a) memset(a,-1,sizeof(a))
#define lb(x) ((x)&-(x))
#define lc(x) ((x)<<1)
#define rc(x) (((x)<<1)|1)
#define pb(G,x) (G).push_back((x))
#define For(a,b,c) for(int a=(b);a<=(c);a++)
#define Rep(a,b,c) for(int a=(b);a>=(c);a--)
#define in1(a) a=read()
#define in2(a,b) a=read(), b=read()
#define in3(a,b,c) a=read(), b=read(), c=read()
#define in4(a,b,c,d) a=read(), b=read(), c=read(), d=read()
#define fst first 
#define scd second 
#define dbg puts("IAKIOI")

using namespace std;

int read() {
	int x=0,f=1; char c=getchar();
	for(;c<'0'||c>'9';c=getchar()) f=(c=='-'?-1:1); 
	for(;c<='9'&&c>='0';c=getchar()) x=(x<<1)+(x<<3)+(c^48);
	return x*f;
}
void write(int x) { if(x>=10) write(x/10); putchar('0'+x%10); }

const int mod = 998244353;
int qpo(int a,int b) {int res=1; for(;b;b>>=1,a=(a*a)%mod) if(b&1) res=res*a%mod; return res; }
int inv(int a) {return qpo(a,mod-2); }

#define maxn 200050

int n,a[maxn];

void work() {
	in1(n);
	For(i,1,n) in1(a[i]);
	int l=0,r=n+1,flg=0;
	For(i,1,n) {
		if(a[i]==-1) continue;
		if(i<a[i]) l=max(l,i);
		if(i>a[i]) r=min(r,i);
		if(abs(i-a[i])!=1) {
			if(!flg) flg=i;
			else return cout<<0,void();
		}
	}
	if(flg) return cout<<(l<=flg&&flg<=r),void();
	else if(l>r) return cout<<0,void();
	cout<<(1ll*(r-l-1)*(n-1)+1)%mod;
}

signed main() {
//	freopen("data.in","r",stdin);
//	freopen("myans.out","w",stdout);
//	ios::sync_with_stdio(false); 
//	cin.tie(0); cout.tie(0);
	double stt=clock();
	int _=1;
//	_=read();
//	cin>>_;
	For(i,1,_) {
		work();
	}
	cerr<<"\nTotal Time is:"<<(clock()-stt)*1.0/1000<<" second(s)."<<'\n';
	return 0;
}
```

---

### 题解 10：[ARC206C]  Tree Sequence

- 作者：Tairitempest（UID 785784）
- 发布时间：2025-09-21 22:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fo0tkuth

## [ARC206C]  Tree Sequence

其实 $x$ 是多少并不重要，只要能够保证联通就可以。

考虑一个长度为 $2$ 的子区间，我们需要保证两个相邻的下标位置连了一条边，因为子区间是任意的，所以任意两个相邻的下标都会有一条边相连。

这是一个充要条件，因为当任意两个相邻的下标都有一条边相连时，我们总能在子区间内找到一条覆盖所有点的链。

显然对于一个位置 $i \in (1,n)$，其左右两侧的连接只会有三种情况：

- $i-1$ 与 $i$ 间的边来自左侧，$i$ 与 $i+1$ 间的边来自左侧。（点 $i$ 的边可以任意连接）
- $i-1$ 与 $i$ 间的边来自右侧，$i$ 与 $i+1$ 间的边来自右侧。
- $i-1$ 与 $i$ 间的边来自左侧，$i$ 与 $i+1$ 间的边来自右侧。

注意到当所有数为 $-1$ 的时候，所有点都可以作为任意连接的点，而选定的点可以连接所有点。要减掉间隙的数量，因为任意连接的点可以连接相邻的点，而这个情况在相邻的点作为任意连接的点时又统计了一次。

对于任意的情况，由上面的内容的启发，我们可以按照已经连有边的元素进行分割。

接下来我们考虑一个区间的具体情况：

- 如果最左侧的元素没有向右侧相邻元素连边，最右侧的元素也没有向左侧相邻元素连边，显然我们没有方法处理该区间。
- 如果一侧的元素向内侧相邻元素连了边，另一侧的元素却没有，我们需要用空隙一边的点来向另一边连边来填补空隙，方案数唯一。
- 否则设空隙有 $X$ 个，可以看做一个长度为 $X-1$ 的所有数为 $-1$ 的区间，有公式 $N(X-1)-(X-2)$。

从左往右扫一遍就可以了。至于第一个位置和最后一个位置，可以视作前面有一个虚拟元素连到右边，后面有一个虚拟元素连到左边，然后照做就可以了。

复杂度为 $O(N)$，可以通过此题。

---

