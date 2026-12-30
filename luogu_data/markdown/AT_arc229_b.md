# AT_arc229_b [ARC229B] Halving Subtraction

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc229_b

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1,A_2,\dots,A_N)$。

你可以对 $A$ 进行如下操作，次数不限（也可以不进行操作）：

- 选择一个正整数 $x_0$，令 $x=x_0$。然后按顺序对于 $i=1,2,\ldots,N$，进行如下操作：
    - 将 $x$ 从 $A_i$ 中减去，并将 $x$ 替换为 $x := \left\lfloor \frac{x}{2} \right\rfloor$。

判断是否有可能通过若干此类操作，使序列 $A$ 的所有元素都变为 $0$；如果可以，求使所有元素变为 $0$ 的最少操作次数。

给定 $T$ 组测试数据，请分别解决每组测试。

## 输入格式

输入从标准输入读入，格式如下：

$T$
$\text{case}_1$
$\text{case}_2$
$\vdots$
$\text{case}_T$

每组测试数据的格式如下：

$N\ A_1\ A_2\ \ldots\ A_N$

## 输出格式

按顺序输出每组测试数据的答案，每组一行。

对于每组测试数据，如果可以使所有 $A$ 元素都变为 $0$，输出所需的最少操作次数；如果无法达成，输出 $-1$。

## 样例

### 样例输入 #1

```text
4
2
10 4
2
0 1
3
0 0 0
5
16 7 2 1 0
```

### 样例输出 #1

```text
2
-1
0
3
```

## 提示

### 样例解释 1

以第一组测试数据为例：

通过如下两次操作，可以使所有 $A$ 元素变为 $0$：

- 选择 $x_0=3$。此时 $A=(10,4)$ 变为 $A=(7,3)$。
- 选择 $x_0=7$。此时 $A=(7,3)$ 变为 $A=(0,0)$。

无法使用更少次数的操作使 $A$ 全为 $0$，因此第一行输出 $2$。

### 数据范围

- $1\le T\le 10^4$
- $1\le N\le 30$
- $0\le A_i\le 10^9$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_arc229_b [ARC229B] Halving Subtraction

- 作者：zhao_ry514114（UID 1117719）
- 发布时间：2026-09-06 15:32
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vcyxkpez

## 思路

考虑一次操作，假设最开始选择的数为 $x$。

那么这一轮对整个数组减去的数依次为 $x,\lfloor\frac{x}{2}\rfloor,\lfloor\frac{x}{2^2}\rfloor,\cdots$。

假设总共进行了 $k$ 次操作，第 $j$ 次选择的初始值为 $x_j$。

那么对于数组中的第 $i$ 项，有 $A_i=\sum_{j=1}^{k}\lfloor\frac{x_j}{2^{i-1}}\rfloor$。

接下来考虑相邻的两项 $A_{i-1}$ 和 $A_i$。

对于任意一个整数 $x$，都有 $\lfloor\frac{x}{2^{i-2}}\rfloor=2\lfloor\frac{x}{2^{i-1}}\rfloor$ 或 $2\lfloor\frac{x}{2^{i-1}}\rfloor+1$。

因此一次操作对 $A_{i-1}-2A_i$ 的贡献只能是 $0$ 或 $1$。

于是进行 $k$ 次操作后，一定满足 $0\le A_{i-1}-2A_i\le k$。

所以首先必须有 $A_{i-1}\ge 2A_i$。

如果存在某个位置不满足这个条件，那么显然无解。

### 最少操作次数

如果满足上面的条件，对于每一个 $i$，令 $d_i=A_{i-1}-2A_i$。

由于每次操作对 $d_i$ 最多贡献 $1$，所以至少需要 $d_i$ 次操作。

因此答案至少为 $\max d_i$。

另一方面，可以把每个 $d_i$ 理解为所有操作选择的 $x$ 中，对应二进制位为 $1$ 的数量。

不同二进制位可以独立决定，因此可以构造出这些 $x$，使得每一个位置恰好有 $d_i$ 个 $1$。

所以当数组不全为 $0$ 时，最少操作次数就是 $\max(1,\max_{i=2}^{n}(A_{i-1}-2A_i))$。

这里还需要和 $1$ 取最大值，因为只要数组中存在非零元素，就至少需要进行一次操作。

如果整个数组本来就全是 $0$，答案显然为 $0$。

## 代码

```cpp
#include <bits/stdc++.h>
#define rep(i,j,k) for (int i = (j); i <= (k); i ++)
#define per(i,j,k) for (int i = (j); i >= (k); i --)
#define uint unsigned int
#define ll long long
#define ull unsigned long long
#define db double
#define ldb long double
#define mkp make_pair
#define eb emplace_back
#define e_ emplace
#define ls (p << 1)
#define rs (p << 1 | 1)
//#define int ll
using namespace std;
const int N = 35;
//const int MOD = 998244353;
//const int MOD = 1000000007;
const int INF = 0x3f3f3f3f;
const ll LINF = 4e18;
int T;
int n, mx;
int a[N];

signed main () {
    //freopen (".in", "r", stdin);
    //freopen (".out", "w", stdout);
    ios::sync_with_stdio (0);
    cin.tie (0);
    cin >> T;
    while (T --) {
        mx = 1;
        cin >> n;
        bool ck = true, em = true;
        rep (i, 1, n) {
            cin >> a[i];
            if (a[i] != 0) em = false;
            if (i != 1) {
                if (a[i - 1] < a[i] * 2) ck = false;
                mx = max (mx, a[i - 1] - a[i] * 2);
            }
        }
        if (!ck) cout << -1 << '\n';
        else if (em) cout << 0 << '\n';
        else cout << mx << '\n';
    }
    return 0;
}
```

## 复杂度

每组数据只需要遍历一次数组。

时间复杂度为 $O(N)$。

## 如何想到

一开始可以先考虑一次操作对相邻两个位置的影响。假设这一轮在前一个位置减去 $x$，那么后一个位置减去的是 $\lfloor\frac{x}{2}\rfloor$。

由于向下取整的性质，$x$ 相对于 $\lfloor\frac{x}{2}\rfloor$ 只可能有两种情况：

$x=2\lfloor\frac{x}{2}\rfloor$ 或 $x=2\lfloor\frac{x}{2}\rfloor+1$。

也就是说，一次操作中，前一个位置减去的数一定是后一个位置减去的数的 $2$ 倍或者 $2$ 倍加 $1$。所以如果观察 $A_{i-1}-2A_i$，一次操作只能让这个差值减少 $0$ 或 $1$。

这样问题就变成了不断把这些差值缩小到 $0$。因此首先要求 $A_{i-1}-2A_i\ge0$，否则无论如何都不可能消掉；而一个差值每次最多减少 $1$，所以至少需要 $A_{i-1}-2A_i$ 次操作。

于是自然想到答案与所有 $A_{i-1}-2A_i$ 的最大值有关，最终得到 $\max(1,\max(A_{i-1}-2A_i))$。

---

### 题解 2：题解：AT_arc229_b [ARC229B] Halving Subtraction

- 作者：Trent900（UID 1145280）
- 发布时间：2026-09-07 21:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/mav3kywt

显然反过来看问题：$cur$ 一开始任定一个值，后来下标不断减，$cur$ 可以变成 $2cur$ 或者 $2cur + 1$，然后接着减。

依旧转换思考系，我们发现这个操作其实等效于在一个数组 $p_i = a_i - 2a_{i + 1}$ 上进行 $-1$ 操作。

那么最大操作次数其实是 $\max p_i$。但是由于我们没有考虑 $p_n$，所以至少需要用一次操作，答案就是 $\max(1, \max p_i)$。

---

### 题解 3：题解：AT_arc229_b [ARC229B] Halving Subtraction

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-09-08 22:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0eo6zuc0

直接看整个数组野心太大，先把视角放到两个相邻的数上。

如果我们进行了一次操作，它们所减去的数分别是 $2x+[0,1]$ 和 $x$。前面的写法表示在这个区间内随便选一个数加上。

如果我们进行了 $k$ 次操作，它们所减去数的总和分别是 $2s+[0,k]$ 和 $s$。

假设我们进行完这么多次操作后已经达成要求了，那么这两个数就都会变成 $0$。因此它们初始的数就分别是 $2s+[0,k]$ 和 $s$。

所以对于相邻的两个数 $A_i$ 和 $A_{i+1}$，计算 $A_i-2A_{i+1}$。若其为负，无解。否则将所有的该数取最大值，就是答案。

注意处理一下特殊情况，然后本题就做完了。刚才那一步的证明较简单，不多赘述。

::::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,a[35];
void work(){
	cin>>n;
	for (int i=1;i<=n;i++) cin>>a[i];
	int mx=0,ok=0;
	if (a[n]) ok=1;
	for (int i=1;i<n;i++){
		if (a[i]) ok=1;
		if (a[i]<2*a[i+1]){
			cout<<"-1\n";
			return ;
		} 
		mx=max(mx,a[i]-2*a[i+1]);
	}
	cout<<max(mx,ok)<<"\n";
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	
	int t;
	cin>>t;
	while (t--) work();
	return 0;
}
```

::::

---

### 题解 4：题解：AT_arc229_b [ARC229B] Halving Subtraction

- 作者：thprtnauod（UID 1545898）
- 发布时间：2026-09-07 12:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a8d2ghiy

[题目](https://atcoder.jp/contests/arc229/tasks/arc229_b)

这是一个比较巧妙的 $O(TN)$ 做法。

首先观察一下题目，发现某个 $x_0$ 会对第 $i$ 位造成 $\lfloor\frac{x_0}{2^{i-1}}\rfloor$ 的贡献。对 $i+1$ 位造成 $\lfloor\frac{x_0}{2^{i}}\rfloor$ 的贡献，而他们有递推关系：
$$
\lfloor\frac{x_0}{2^{i-1}}\rfloor=2\times\lfloor\frac{x_0}{2^{i}}\rfloor+x_{0_{i-1}}
$$
其中 $x_{0_{i}}$ 就表示 $x_0$ 在二进制下，第 $i$ 位是不是 1。我们将所有操作的 $x_0$ 造成的这些贡献全部加起来就会得到：
$$
A_i=2\times A_{i+1}+w_i
$$
其中 $w_i$ 表示所有 $x_0$ 在二进制下，第 $i-1$ 位是 1 的个数。$A$ 就是原数组。这里可能有点难理解，就是我们先枚举序列的每个位置，再将每次操作选择的 $x_0$ 都写出一个式子，然后将这些式子全部相加就可以得到  $A_i$ 与 $A_{i+1}$ 的关系。移项得到：
$$
w_i=A_i-2\times A_{i+1}
$$
其中 $w_i$ 不可能小于 0，所以如果 $2\times A_{i+1}>A_i$，那么就直接无解。否则答案就是 $\max_{i=1}^{n}w_i$。因为不同二进制位之间独立，我们可以把每个 $w_i$ 个 1 任意分配给所有操作，所以下界可达。

这个 $w_n$ 需要讨论一下，因为这涉及到 $A_{n+1}$，而 $A_{n+1}$ 是不存在的。但是我们在操作的时候其实可以假装他存在，只是 $A_{n+1}$ 不用也想办法让他变成 0。我们为了最小化 $w_n$，可以选择直接让 $A_{n+1}=\lfloor\frac{A_{n}}{2}\rfloor$，这样的话 $w_n$ 就只会是 0 或 1，具体只需看 $A_n$ 的奇偶性。

最后一个小细节，就是如果所有的 $w_i$ 都是 0，且 $A$ 不全为 0，那么就至少需要一次操作。

代码如下：
```cpp
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;

const int N = 40;

int t, n, a[N];

void solve() {
	cin >> n;
	bool az = 1;
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
		if (a[i]) az = 0;
	}
	if (az) { cout << "0\n"; return; }
	ll ans = 0;
	for (int i = 1; i < n; i++) {
		if (1LL * a[i + 1] * 2 > a[i]) {
			cout << "-1\n";
			return;
		}
		ans = max(ans, a[i] - 1LL * 2 * a[i + 1]);
	}
	cout << max(max(ans, (ll)a[n] % 2), 1ll) << '\n';
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(nullptr);
	cin >> t;
	while (t--) solve();
	return 0;
}
```
[通过记录](https://atcoder.jp/contests/arc229/submissions/79038737)

---

### 题解 5：题解：AT_arc229_b [ARC229B] Halving Subtraction

- 作者：xieqx0709（UID 1036190）
- 发布时间：2026-09-07 11:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hgjbqsa2

### 题意
给你一个序列 $a$，你可以进行无数次操作。每次操作你需要选择一个整数 $x_0$，让 $x=x_0$，对于 $i$ 从 $1$ 到 $n$，把 $a_i$ 减去 $x$，然后 $x$ 变为 $\displaystyle \left\lfloor \frac x2\right\rfloor$。问你是否能让 $a$ 全为 $0$，并求出最少的操作数。

### 思路
我们先考虑第 $n$ 位对答案的影响。当 $a_n>0$ 时，让 $x$ 到第 $n$ 位时恰好为 $a_n$ 显然时最优的，仅需一次操作，这次操作的 $x_0$ 范围在 $a_n \times 2^{n-1}$ 和 $a_n \times (2^n-1)$ 之间。

然后我们可以从后往前贪心考虑。设当前位为 $i$，当前操作总次数为 $sum$，则可知：
 - $a_{i+1} \times 2 > a_i$ 时，必定无解。
 - $a_{i+1} \times 2 \le a_i \le a_{i+1} \times 2 +sum$ 时，我们没有必要更多的操作。
 - $a_{i+1} \times 2+sum< a_i$ 时，我们要通过额外操作使第 $i$ 位减 $a_i-a_{i+1} \times 2-sum$。因为 $i$ 以后的位置我们已经考虑完了，所以额外的操作不能对后面的位置产生影响，我们只能让 $x$ 到第 $i$ 位时为 $1$，这样 $x$ 在第 $i+1$ 位时为 $0$。因为每次操作只能让 $a_i$ 减 $1$，所以我们需要额外 $a_i-a_{i+1} \times 2-sum$ 次操作（```sum+=a[i]-a[i+1]*2-sum```，即 ```sum=a[i]-a[i+1]*2```），这些操作的 $x_0$ 范围在 $2^{i-1}$ 与 $2^i-1$ 之间。

上面的上界是 $a_{i+1} \times 2+sum$ 是因为有 $sum$ 次影响第 $i$ 位之后的操作，它们都可以使 $x$ 在第 $i$ 位时是奇数。

当然上面的 $x_0$ 是啥也不重要，我们只要求最小操作数就行了。

最后输出 $sum$，时间复杂度 $\mathcal{O}(T \times n)$。

### 代码
学校打不开 AT 就不放了。

---

### 题解 6：题解：AT_arc229_b [ARC229B] Halving Subtraction

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-09-07 19:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s3gl9jl9

比较诈骗的题。

考虑一下相邻的项，发现如果一次操作中 $a_{i + 1}$ 减去 $x$ 那么 $a_i$ 就可以选择减去 $2 \times x$ 或 $2 \times x + 1$。所以 $a_i - 2 \times a_{i + 1}$ 这一项每次操作最多也只能削减 $1$。

因此答案为 $\max_{i=1}^{n-1} \{ \max \{1, a_i - 2 \times a_{i + 1} \}\}$，显然这个同时也是答案的上界。

如果 $\exist i \in [1,n-1],a_i - 2 \times a_{i + 1} < 0$ 则无解。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 32;
int T, n;
int a[maxn];
inline void GOGOGO() {
    cin >> n;
    bool flag = 1;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        if (a[i]) flag = 0;
    }
    if (flag) {
        cout << 0 << '\n';
        return;
    }
    int ans = 1;
    for (int i = 1; i < n; i++) {
        int d = a[i] - 2 * a[i + 1];
        if (d < 0) {
            cout << -1 << '\n';
            return;
        }
        ans = max(ans, d);
    }
    cout << ans << '\n';
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> T;
    while (T--) GOGOGO();
    return 0;
}
```

:::
欢迎找错，欢迎 hack。

---

### 题解 7：题解：AT_arc229_b [ARC229B] Halving Subtraction

- 作者：Shellchen（UID 935896）
- 发布时间：2026-09-07 18:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xpt9yi0p

这个唐题为什么能卡我将近 40min，并且还吃了 $6$ 发罚时？？？

首先一个显然的东西：如果你把 $a_i$ 减去了 $x$，$a_{i-1}$ 就至少要减去 $2x$，所以存在 $2a_i>a_{i-1}$ 时无解。

之后我们假设 $x_0$ 必须是 $2$ 的幂且不超过 $2^{n-1}$，$x=1$ 的位置为操作的结尾位置。于是我们可以非常容易地得出各个位置对应的结尾位置为它的次数 $f_i$：从最后一位开始倒序枚举 $i$，该位的操作次数就是剩下的 $a_i$，往前暴力模拟操作即可。

之后我们发现，不同结尾位置的操作是可以加在一起同时进行的。感性理解一下：$[16,8,4,2,1,0]$ 和 $[4,2,1,0,0,0]$ 加在一起相当于 $[20,10,5,2,1,0]$，不是结尾位置的就是直接除以 $2$，是结尾位置的就是把多出来的 $1$ 向下取整掉了。

当然，同样结尾位置的操作是不能合并的，因为两个 $1$ 你向下取整不掉。例外：结尾位置为 $n$ 的操作可以合并，因为下一个位置不需要是 $0$。

因此，如果序列不是全 $0$，答案为：$\max(1,\max_{i=1}^{n-1}f_i)$。

复杂度 $O(TN^2)$。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ui unsigned int
#define i128 __int128_t
#define u128 __uint128_t
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#ifdef int
#define inf 1e18
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#else
#define ll long long
#define inf 1e9
#define infl 1e18
#define popc(x) __builtin_popcount(x)
#define ctz(x) __builtin_ctz(x)
#define clz(x) __builtin_clz(x)
#define popcl(x) __builtin_popcountll(x)
#define ctzl(x) __builtin_ctzll(x)
#define clzl(x) __builtin_clzll(x)
#define pll pair<ll,ll>
#endif
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define sin(x) sinl(x)
#define cos(x) cosl(x)
#define tan(x) tanl(x)
#define push emplace
#define pb emplace_back
#define pf emplace_front
const int N=1e6+10,mod=1e9+7;
int a[N];
void solve()
{
	int n;
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i];
	for(int i=2;i<=n;i++) if(a[i]*2>a[i-1])
	{
		cout<<-1<<'\n';
		return;
	}
	if(!a[1])
	{
		cout<<0<<'\n';
		return;
	}
	int s=1;
	for(int i=n;i>=1;i--)
	{
		if(i!=n) s=max(s,a[i]);
		int x=a[i];
		for(int j=i;j>=1;j--) a[j]-=x,x*=2;
	}
	cout<<s<<'\n';
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
}
```
:::

---

### 题解 8：题解：AT_arc229_b [ARC229B] Halving Subtraction

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-09-07 22:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lm14pk00

## 题意简述

多组询问。每组给你一个序列 $\{a_n\}$，问能否通过以下操作使得 $a_i = 0(1 \le i \le n)$。如果可以还需要求出最少次数。

- 给定 $x$，对 $i = 1,2,\dots,n$ 依次执行：
  - 令 $a_i \gets a_i - x$。
  - 令 $x \gets \lfloor \frac{x}{2} \rfloor$。

询问组数不超过 $10^4$，$n \le 30$，$0 \le a_i \le 10^9$。

## 思路

如果存在答案，设答案为 $k$。由于 $2 \lfloor \frac{x}{2} \rfloor = x - (x \bmod 2)$，而 $x \bmod 2 \in \{0,1\}$，故 $k \ge a_i - 2a_{i+1}$，且 $2a_{i+1} > a_i$ 时一定无解。

当 $a_i = 0$ 恒成立时不需要操作，答案为 $0$，否则需要至少一次操作。我们证明，$2a_{i+1} 
\le a_i$ 恒成立时，$m = \max \{1,\max_{i=1}^{n-1} a_i - 2a_{i+1}\}$ 的解存在。

::::info[证明]{open}
考虑构造，设 $f_{i,j}$ 表示第 $j$ 次操作对 $a_i$ 减去的值。

$f_{n,j}$ 显然容易构造，令 $f_{n,1} = a_n$，$f_{n,i} = 0(2 \le i \le m)$ 即可。

假设我们已经构造完了 $f_{k,j}(k > i)$，现在需要构造 $f_{i,j}$。令 $f_{i,j} = 2f_{i+1,j} + [j \le a_i - 2a_{i+1}]$。显然 $\lfloor \frac{f_{i,j}}{2} \rfloor = f_{i+1,j}$，且根据定义即 $m \ge a_i - 2a_{i+1}$，$\sum_{i=1}^m f_{i,j} =  a_i - 2a_{i+1} + \sum_{i=1}^m 2f_{i+1,j} = a_i$。故该构造方式成立。
::::

所以本题结论即为：

- 若存在 $2a_{i+1} > a_i$，答案不存在。
- 否则，若 $a_i = 0$ 恒成立，则答案为 $0$。
- 否则，答案为 $\max \{1,\max_{i=1}^{n-1} a_i - 2a_{i+1}\}$。

单组询问时间复杂度 $O(n)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
int t, n;
int a[37];
int ans;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> t;
  while (t--) {
    cin >> n;
    ans = 0;
    for (int i = 1; i <= n; i++)
      cin >> a[i];
    for (int i = 1; i < n; i++)
      if ((a[i + 1] << 1) > a[i]) { // 不合法
        ans = -1;
        break;
      } else
        ans = max(ans, a[i] - (a[i + 1] << 1));
    if (ans == -1)
      cout << "-1\n";
    else if (*max_element(a + 1, a + n + 1) == 0) // 全 0
      cout << "0\n";
    else
      cout << max(ans, 1) << '\n';
  }
}
```

---

### 题解 9：题解：AT_arc229_b [ARC229B] Halving Subtraction

- 作者：_Reborn（UID 2005005）
- 发布时间：2026-09-07 08:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hqtdpvs6

观察性质。

先从合法性判断入手。我们发现说显然 $A_i \ge 2A_{i+1}$。不然肯定不合法。

我们考虑 $A_i-2A_{i+1}$。我们注意到答案至少是（非全 $0$）：
$$
\max(1,\max_{i=1}^{n-1} \{A_i-2A_{i+1}\})
$$
原因是考虑一次操作最多只能让 $A_i-2A_{i+1}$ 减少一，那么答案至少是这个值。

然后考虑构造一种方案可以到这个值。先令每次减的最少，也就是 $X_n=0$，每次操作 $X_{i}=2X_{i+1}$，至于是否加一取决于当前是否需要让 $A_i-2A_{i+1}$ 减小 $1$。最后剩余的一定是形如 $2^{n-1}A_n,2^{n-2}A_n,\cdots,2A_n,A_n$ 的序列，把这个序列加进某次操作里即可。

复杂度 $O(Tn)$。

然后需要注意一些小的边界，比如说一定要判非全 $0$，一定要在非全 $0$ 时对 $1$ 取 $\max$。
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
void solve() {
  ll n, a[31], b[31], Ans = 0; 
  memset(a, 0, sizeof(a));
  memset(b, 0, sizeof(b));
  cin >> n;
  bool flag = 1;
  for(int i = 1; i <= n; ++i) {cin >> a[i]; if(a[i] != 0) flag = 0; }
  if(flag) {cout << 0 << '\n'; return; }
  for(int i = 1; i < n; ++i) {
    b[i] = a[i] - a[i + 1] * 2;
    Ans = max(Ans, b[i]);
    if(b[i] < 0) {cout << -1 << '\n'; return; }
  }
  if(Ans == 0) {cout << 1 << '\n'; return;}
  cout << Ans << '\n';
}
int main() {
  int t; cin >> t; while(t--) solve();
  return 0;
} 
```

---

