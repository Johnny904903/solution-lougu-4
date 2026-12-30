# AT_arc216_a [ARC216A] Reversi 3

- 难度：省选/NOI−（difficulty=6）
- 标签：差分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc216_a

## 题目描述

给定长度为 $N$ 的字符串 $A$ 和 $B$，它们仅包含字符 `0` 和 `1`。记 $A_i$ 表示字符串 $A$ 的第 $i$ 个字符。

你可以进行以下操作任意次（也可以不操作）。

- 选择一个整数 $i\ (2 \leq i \leq N-1)$，满足 $A_{i-1} = A_{i+1}$，然后翻转 $A_i$（将 `1` 变为 `0` 或将 `0` 变为 `1`）。

请判断是否可以通过若干次操作将 $A$ 变为 $B$，如果可以，求出所需操作的最小次数。

共有 $T$ 组测试数据，请对每一组数据分别求解。

## 输入格式

从标准输入读取，格式如下：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每组测试数据格式为：

> $N$  
> $A$  
> $B$

## 输出格式

对每组测试数据，按顺序输出答案。

如果无法将 $A$ 变为 $B$，输出 `-1`。

如果可以，输出所需操作的最小次数。

## 样例

### 样例输入 #1

```text
4
4
0001
0111
6
101101
011100
5
10101
10101
10
0101000101
0011100111
```

### 样例输出 #1

```text
2
-1
0
6
```

## 提示

### 样例解释 1

对于第一组测试数据，可以通过两次操作将 $A$ 变为 $B$，如下：

1. 选择 $i = 2$，$A$ 变为 `0101`。
2. 选择 $i = 3$，$A$ 变为 `0111`。

对于第二组测试数据，无论进行多少次操作，都无法将 $A$ 变为 $B$。

### 数据范围

- $1 \leq T \leq 2 \times 10^5$
- $3 \leq N \leq 10^6$
- $A$ 和 $B$ 均为长度为 $N$ 的只包含 `0` 和 `1` 的字符串。
- $T$ 和 $N$ 均为整数。
- 所有测试数据中 $N$ 的总和不超过 $10^6$。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc216_a [ARC216A] Reversi 3

- 作者：stripe_python（UID 928879）
- 发布时间：2026-04-02 08:06
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/1a80wu09

01 序列邻位 trick 大合集。此事在[知识点征集第二期](https://www.luogu.com.cn/article/iddgejd7)亦有记载。

> 给出长为 $n$ 的 01 串 $a_i$ 和 $b_i$。一次操作选择一个下标 $2 \le i< n$，满足 $a_{i-1}=a_{i+1}$，然后翻转 $a_i$。最小化将 $a_i$ 变为 $b_i$ 的操作次数并输出，或报告无解。
>
> 多测，$\sum n \le 10^6$，2 秒，1024 MB。

显然 $a_1$ 和 $a_n$ 不会被变换，故 $a_1 \ne b_1 \lor a_n \ne b_n$ 直接无解。

对于第 $i$ 个位置，我们记录 $x_i$ 表示 $a_i, a_{i-1}$ 是否相同，即令 $x_i=a_i \oplus a_{i-1}$，做一个异或差分。当选定下标 $i$ 时：

- 操作条件 $a_{i-1}=a_{i+1} \iff x_i=x_{i-1}$；
- 翻转 $a_i$ 后，$x_i,x_{i-1}$ 同时翻转。
- 因此，对 $x$ 的操作描述为：将两个相邻元素翻转，如即`11` 变 `00`，`00` 变 `11`。

这么做还是不直观。根据经典 trick 将奇数位取反，即 $x_i \gets x_i \oplus (i \bmod 2)$，则相邻同项取反化为交换相邻 01。

上述变换也应用在 $b_i$ 上得到 $y_i$。若 $x_i,y_i$ 中 `1` 的数目不同则无解。否则为简单贪心。根据绝对值四边形不等式 $a<b<c<d \implies |a-b|+|c-d|<|a-c|+|b-d|$，从左侧开始逐一匹配 $x_i,y_i$ 中的 1 即为最优。

复杂度 $O(n)$。

```cpp line-numbers
const int N = 1e6 + 5;
int n, x[N], y[N];
string a, b;

void _main() {
    cin >> n >> a >> b, a = ' ' + a, b = ' ' + b;
    if (a[1] != b[1] || a[n] != b[n]) return cout << -1 << '\n', void();
    x[1] = 1, y[1] = 1;
    for (int i = 2; i <= n; i++) x[i] = a[i] ^ a[i - 1];
    for (int i = 1; i <= n; i += 2) x[i] ^= 1;
    for (int i = 2; i <= n; i++) y[i] = b[i] ^ b[i - 1];
    for (int i = 1; i <= n; i += 2) y[i] ^= 1;
    vector<int> p, q;
    for (int i = 1; i <= n; i++) if (x[i] == 1) p.emplace_back(i);
    for (int i = 1; i <= n; i++) if (y[i] == 1) q.emplace_back(i);
    if (p.size() != q.size()) return cout << -1 << '\n', void();
    i64 res = 0;
    for (int i = 0; i < (int)p.size(); i++) res += abs(p[i] - q[i]);
    cout << res << '\n';
}
```

---

### 题解 2：ARC216A 解题报告

- 作者：Bolaris0717（UID 359113）
- 发布时间：2026-04-04 15:47
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/lc6g8jq6

不会那个奇数位取反的 trick，给一个奇怪的思考角度。其实就是把[这篇数据结构做法](https://www.luogu.com.cn/article/m45d3x07)优化成 $O(n)$。

考虑类似归纳一样逐位满足条件，比如我们已经满足了 $a$ 和 $b$ 长为 $i$ 的前缀相等，现在考虑如何满足 $a_{i}=b_{i}$。也就是考虑如何翻转 $i$ 这个位置。由于 $i-1$ 已经固定了，所以只需考虑是否该翻转 $i+1$，这形成了一个子问题，可以递归解决。这样能做到 $O(n^2)$。

```cpp
auto solve = [&](string a, string b) {
    auto flip = [&](int p) -> LL {
        if (p == 0 || p == n - 1) return infLL;
        int q = p;
        while (q < n - 1 && a[q - 1] != a[q + 1]) {
            q += 1;
        }
        if (q == n - 1) return infLL;
        for (int i = q; i >= p; --i) {
            a[i] ^= 1;
        }
        return q - p + 1;
    };

    LL ans = 0;
    for (int i = 0; i < n; ++i) {
        if (a[i] != b[i]) {
            ans += flip(i);
            if (ans >= infLL) {
                return infLL;
            }
        }
    }
    return ans;
};
```

考虑优化。

考虑加速 `flip(p)` 中找 $q$ 的步骤，容易发现得到的 $q$ 一定是单调递增的，即 `flip(p)` 得到的 $q$ 一定是严格小于 `flip(p+1)` 的 $q$。那么只要维护一个变量 $spt$ 表示当前最远 $q$，每次找 $q$ 时从 $spt + 1$ 开始找即可。

考虑如何优化区间翻转，注意到我们对 $a_i$ 的查询分成两类：第一种是在判断是否要 `flip(i)` 时查询 $a_i$，第二种是在 `flip(p)` 找 $q$ 时查 $a_i$。前者可以用差分优化，后者查的位置 $i$ 一定满足 $i \ge spt$，$i > spt$ 部分不会被修改，$i = spt$ 特判一下即可。

```cpp
auto solve = [&](string a, string b) {
    int spt = -1, tg = 0;
    vector<int> tag(n);
    auto flip = [&](int p) -> LL {
        if (p == 0 || p == n - 1) return infLL;
        // a[0, p] is updated.
        int q = max(spt + 1, p);
        if (p < spt) {
            a[spt] ^= 1;
            while (q < n - 1 && a[q - 1] != a[q + 1]) {
                q += 1;
            }
            a[spt] ^= 1;
        } else {
            while (q < n - 1 && a[q - 1] != a[q + 1]) {
                q += 1;
            }
        }
        if (q == n - 1) return infLL;
        spt = max(spt, q);
        a[p] ^= 1, tg ^= 1, tag[spt] ^= 1;
        return q - p + 1;
    };

    LL ans = 0;
    for (int i = 0; i < n; ++i) {
        a[i] ^= tg; // update a[i]
        if (a[i] != b[i]) {
            ans += flip(i);
            if (ans >= infLL) {
                return infLL;
            }
        }
        tg ^= tag[i];
    }
    assert(a == b);
    return ans;
};
```

---

### 题解 3：ARC216A

- 作者：int4399（UID 977901）
- 发布时间：2026-03-22 23:00
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/m45d3x07

疑似唯一单老哥最不用脑子的做法。

首先如果 $a_1\ne b_1\lor a_n\ne b_n$，显然无解。

不妨先考虑几个边界条件。对于 $a_2$，若 $a_1\ne a_3$，我们显然需要把 $a_3\gets a_1$ 才能操作 $a_2$；若 $a_2\ne a_4$，我们必须把 $a_4\gets a_2$ 才能操作 $a_3$，这构成一个链，也就是想反转 $2$ 必须反转一个区间。拓展到一般情况，也就是想反转 $i$ 必须反转 $[i,y](a_{y-1}=a_{y+1})$。

我们发现贪心地让这个区间越短越好，因为长的那一段在之后考虑不劣。

接下来扔掉脑子，维护 $a_i,[a_{i-1}=a_{i+1}]$，支持区间异或，单点查 $a_i$，查 $[l,r]$ 最左边的 $1$，单点改即可，复杂度 $O(n\log n)$。

```
#include <bits/stdc++.h>
#define mid (l+r>>1)
using namespace std;
const int N=1e6+5;
int n;
string a,b;
struct SGT{
	int tr[N<<2],v[N<<2],tag[N<<2];
	void build(int u,int l,int r){
		if(l==r) tr[u]=a[l-1]==a[l+1],v[u]=a[l]-'0';
		else build(u<<1,l,mid),build(u<<1|1,mid+1,r),tr[u]=tr[u<<1]|tr[u<<1|1],v[u]=v[u<<1]^v[u<<1|1];
	}void modify(int u,int l,int r,int p){
		if(l==r){tr[u]^=1;return;}
		if(p<=mid) modify(u<<1,l,mid,p);
		else modify(u<<1|1,mid+1,r,p);
		tr[u]=tr[u<<1]|tr[u<<1|1];
	}int query(int u,int l,int r,int L,int R){
		if(!tr[u]||r<L||l>R) return -1;
		if(l==r) return l;
		int x=query(u<<1,l,mid,L,R);
		return ~x?x:query(u<<1|1,mid+1,r,L,R);
	}void pushdown(int u,int l,int r){if(!tag[u]) return;tag[u<<1]^=1,tag[u<<1|1]^=1,v[u<<1]^=mid-l+1&1,v[u<<1|1]^=r-mid&1,tag[u]=0;}
	void change(int u,int l,int r,int L,int R){
		if(L<=l&&r<=R){v[u]^=(r-l+1&1),tag[u]^=1;return;}pushdown(u,l,r);
		if(L<=mid) change(u<<1,l,mid,L,R);
		if(mid<R) change(u<<1|1,mid+1,r,L,R);
		v[u]=v[u<<1]^v[u<<1|1];
	}int ask(int u,int l,int r,int p){
		if(l==r) return v[u];pushdown(u,l,r);
		if(p<=mid) return ask(u<<1,l,mid,p);
		return ask(u<<1|1,mid+1,r,p);
	}
}T;
long long solve(long long ans=0){
	cin>>n>>a>>b,a='|'+a+'|',b='|'+b+'|';
	for(int i=1;i<=n*4;i++) T.tag[i]=0;
	T.build(1,1,n);
	if(a[1]!=b[1]||a[n]!=b[n]) return -1;
	for(int i=2;i<n;i++){
		int e=T.ask(1,1,n,i);
		if(e+'0'==b[i]) continue;
		int y=T.query(1,1,n,i,n-1);if(y<0) return -1;
		ans+=y-i+1;
		T.change(1,1,n,i,y);
		T.modify(1,1,n,i-1),T.modify(1,1,n,y+1);
		if(i!=y) T.modify(1,1,n,i),T.modify(1,1,n,y);
	}return ans;
}
int main(){
	int t;cin>>t;while(t--) cout<<solve()<<'\n';
	return 0;
}
```

---

### 题解 4：题解：AT_arc216_a [ARC216A] Reversi 3

- 作者：xubaichuan（UID 1331997）
- 发布时间：2026-03-26 19:40
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/6o8sn00m

发现自己不怎么会做 01 串变换问题，写篇题解记录一下。QwQ

---

约定 $x \oplus y$ 表示 $x$ 异或 $y$，$\mathrm{flip}(x)$ 表示翻转 $x$，$\mathrm{swap}(x, y)$ 表示交换 $x,y$。

对这种 01 串变换问题，最一般的思路就是构造一个 01 串 $A'$，可以和 $A$ 唯一对应，然后把对 $A$ 的复杂操作转化为交换 $A'$ 的相邻元素。最常见的构造方法有两种：

1. 令 $A'_i = A_i \oplus A_{i+1}$。
2. 令 $A'_i = A_i \oplus (i \bmod 2)$。

考虑这道题。

首先注意到 $A_1$ 是固定的，特判掉 $A_1 \neq B_1$ 的情况。

接下来令

$$A^{|1|}_i = A_i \oplus A_{i+1}$$
$$B^{|1|}_i = B_i \oplus B_{i+1}$$

则 $A_i = A_{i+2} \Leftrightarrow A^{|1|}_i = A^{|1|}_{i+1}$；$\mathrm{flip}(A_{i+1}) \Leftrightarrow \mathrm{flip}(A^{|1|}_i), \mathrm{flip}(A^{|1|}_{i+1})$。即，同时翻转两个相邻且相同的元素。

::::info[小细节]
注意 $A, B$ 的长度为 $n$，但 $A^{|1|}, B^{|1|}$ 的长度为 $n-1$。不过这道题里 $A_1$ 和 $B_1$ 是固定且相等的，所以 $A^{|1|} = B^{|1|}$ 可以推出 $A = B$，不需要额外判断。
::::

这并不是我们想要的形式。继续令

$$A^{|2|}_i = A^{|1|}_i \oplus (i \bmod 2)$$
$$B^{|2|}_i = B^{|1|}_i \oplus (i \bmod 2)$$

则 $A^{|1|}_i = A^{|1|}_{i+1} \Leftrightarrow A^{|2|}_i \neq A^{|2|}_{i+1}$；$\mathrm{flip}(A^{|1|}_i), \mathrm{flip}(A^{|1|}_{i+1}) \Leftrightarrow \mathrm{swap}(A^{|2|}_i, A^{|2|}_{i+1})$。（读者自行理解不难）

这就是我们想要的形式，即原问题的操作等价于 $\mathrm{swap}(A^{|2|}_i, A^{|2|}_{i+1})$。换句话说，我们需要通过交换相邻元素把 $A^{|2|}$ 变成 $B^{|2|}$。

显然，原问题有解等价于 $A^{|2|}$ 和 $B^{|2|}$ 的 $1$ 一样多。

找到 $A^{|2|}$ 中所有的 $1$ 的位置 $p_1, p_2, \cdots, p_k$，$B^{|2|}$ 中所有 $1$ 的位置 $q_1, q_2, \cdots, q_t$，有解当且仅当 $k = t$。手玩一下发现，若有解，则答案为 $\sum \limits_{i=1}^k |p_i - q_i|$。

代码：

```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 1e6 + 50;

int T, n, p[N], q[N];
string a, b;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	
	cin >> T;
	while (T--) {
		cin >> n >> a >> b;
		a = " " + a;
		b = " " + b;
		
		if (a[1] != b[1] || a[n] != b[n]) {
			cout << -1 << '\n';
			continue;
		}
		
		int k = 0, t = 0;
		for (int i = 1; i < n; i++) {
			if (a[i] ^ a[i + 1] ^ i % 2) {
				p[++k] = i;
			}
			if (b[i] ^ b[i + 1] ^ i % 2) {
				q[++t] = i;
			}
		}
		
		if (k != t) {
			cout << -1 << '\n';
			continue;
		}
		
		long long ans = 0;
		for (int i = 1; i <= k; i++) {
			ans += abs(p[i] - q[i]);
		}
		
		cout << ans << '\n';
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc216_a [ARC216A] Reversi 3

- 作者：RainbowQAQ（UID 1158927）
- 发布时间：2026-04-25 21:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lf9keeck

[更好的阅读方式](https://www.cnblogs.com/RainbowQAQ/p/19930592)

---

显然 $A_1\neq B_1\vee A_n\neq B_n$ 输出 `-1`。

首先只考虑 A 串的东西，设 $a_i=A_i\oplus A_{i-1}$ 那么若 $A_i$ 可以取反当且仅当 $a_{i-1}=a_{i}$，取反之后仍有 $a_{i-1}=a_i$。

但是这样做还不够明显，我们把奇数位的数都给取反（`00` 变为 `10`），那这样就好看了，同 A 的东西有 $b_i$ 让所有的 $a_i=b_i$ 的操作次数就是答案。

$\mathscr{Code:}$

```cpp
#include <bits/stdc++.h>

#define LL long long
//#define int LL
#define pb push_back
#define PII pair<int, int>
#define i64 unsigned long long
#define YY puts("Yes"), exit(0)
#define NN puts("No"), exit(0)
using namespace std;
const int Mod = 1e9 + 7;
const int Inf = 0x3f3f3f3f;
const LL InfLL = 0x3f3f3f3f3f3f3f3f;
//char buf[1 << 21], *p1 = buf, *p2 = buf;
//#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, 1 << 21, stdin), p1 == p2) ? EOF : *p1++)
//#define getchar() gc()
LL read() {
	LL s = 0; char ch = getchar(); bool fu = false;
	while (ch < '0' || ch > '9') ch == '-' ? fu = true : 0, ch = getchar();
	while (ch >= '0' && ch <= '9') s = (s << 1) + (s << 3) + (ch ^ 48), ch = getchar();
	return fu ? -s : s;
}

const int N = 1e6 + 10;
int n, a[N], b[N];
char A[N], B[N];

inline void Main() {
	n = read();
	scanf("%s\n%s", A + 1, B + 1);
	if (A[1] != B[1] || A[n] != B[n]) {
		puts("-1");
		return;
	}
	for (int i = 2; i <= n; ++i) {
		a[i] = A[i - 1] ^ A[i];
		b[i] = B[i - 1] ^ B[i];
	}
	a[1] = b[1] = 1;
	vector<int> vec1, vec2;
	for (int i = 1; i <= n; i += 2)
		a[i] ^= 1, b[i] ^= 1;
	for (int i = 1; i <= n; ++i) {
		if (a[i]) vec1.push_back(i);
		if (b[i]) vec2.push_back(i);
	}
	if (vec1.size() != vec2.size()) {
		puts("-1");
		return;
	}
	LL ans = 0;
	for (int i = 0; i < vec1.size(); ++i)
		ans += abs(vec1[i] - vec2[i]);
	printf("%lld\n", ans);
}

signed main() {
//	freopen("input.in", "r", stdin);
//	ios::sync_with_stdio(false);
//	cin.tie(0), cout.tie(0);
	int T = read();
	while (T--)
		Main();
	return 0;
}
```

---

### 题解 6：题解：AT_arc216_a [ARC216A] Reversi 3

- 作者：thousands_of_years（UID 907667）
- 发布时间：2026-03-28 07:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hg3cgi7k

## solution
我们称 $i$ 位置 成立 为该位置满足 $i-1，i+1$ 位置颜色相同，使得当前节点颜色可以变化。

我们发现，对于一个点 $i$ 成立，那么必然能使 $i-1，i+1$ 成立，颜色为左右两边的颜色，
没思路了？我们去寻找限制更强的地方。

容易发现 $1,n$ 位置无法被修改，
那么 $2$ 位置只有让 $3$ 位置满足 $1$ 位置颜色，当前位置才能够被修改。

那么如果 $3$ 位置也无法满足颜色需求，那么 $3$ 位置也需要更改，因为 $2$ 位置的更改需要 $3$ 位置的更改，所以我们可以把 $2$ 位置看成固定的值，那么形式又变成位置 $1,2$，递归下去即可，直到满足，将 $2$ 位置更改为正确值，固定 $2$ 位置值，照样处理 $3$ 位置，依次进行。

可这是 $O(n^2)$ 的，我们得优化它。

分析递归过程其实是区间翻转操作，那么之前遍历过 $i-1,i+1$ 的颜色关系无变化，还是不同颜色，我们可以直接从上一次的终点开始。

这个就是双指针。

可是我一点不想写数据结构，那么关于区间翻转，由于我们是扫描式的从左往右，差分即可，不过这样就有些细节。

至于为什么只往一边跑最优，双指针给出了答案，因为区间翻转的一端是我们正在扫描的一端，如果向左翻转，我们无法将它恢复原样。

时间复杂度为 $O(n)$。
## code
```cpp
#include<bits/stdc++.h>
using namespace std;
//#define int long long
#define endl "\n"
const int N=1e6+9;
int n,a[N],b[N];
bool col[N];
char ch[N];
void solve()
{
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>ch[i],col[i]=0;
	for(int i=1;i<=n;i++)
	{
		if(ch[i]=='1')
			a[i]=1;
		else
			a[i]=0;
	}
	for(int i=1;i<=n;i++)
		cin>>ch[i];
	for(int i=1;i<=n;i++)
	{
		if(ch[i]=='1')
			b[i]=1;
		else
			b[i]=0;
	}
	if(a[1]!=b[1] || a[n]!=b[n])
	{
		cout<<-1<<endl;
		return ;
	}
	int now=0;//翻转标记
	long long ans=0;
	for(int i=2,j=0;i<n;i++)
	{
		if((a[i]^now)!=b[i])
		{
			
			if(j>=i)
			{
				j++;
				if(j>=n)
				{
					cout<<-1<<endl;
					return ;
				}
				if((a[j-1]^1)!=a[j+1]){
					j++;
					while(a[j-1]!=a[j+1] && j<=n)
						j++;
					if(j>=n)
					{
						cout<<-1<<endl;
						return ;
					}
				}
				ans+=(j-i+1);
				now^=1;
				col[j]^=1;
			}
			else
			{
				a[i]^=now;
				j=i;
				while(a[j-1]!=a[j+1] && j<=n)
					j++;
				if(j>=n)
				{
					cout<<-1<<endl;
					return ;
				}
				ans+=(j-i+1);
				now^=1;
				col[j]^=1;
			}
		}
		a[i]=b[i];
		now^=col[i];
	}
	cout<<ans<<endl;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	int T;
	cin>>T;
	while(T--)
	{
		solve();
	}
	return 0;
}
```

---

### 题解 7：题解：AT_arc216_a [ARC216A] Reversi 3

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-04-30 18:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e5py5t2p

~~严肃被绿题创飞。~~

转换抹多的题。我们发现原序列 $a_1$ 和 $a_n$ 不会变，那么若 $a_1 \ne b_1$ 或 $a_n \ne b_n$ 直接无解。考虑讲两个序列变成前缀亦或差分，并将奇数项取反（**这是常用 trick ，用于 01 串翻转之类的**），注意到原问题转换为了移动 $a$ 序列中的 $1$ 使其变成 $b$ 序列（手模一下就知道为什么了），当两序列中的 $1$ 数量不同直接无解，否则从记录每个 $a$ 中 $1$ 的位置于 $vec1$ 数组，$b$ 中每个 $1$ 的位置于 $vec2$，答案即为 $\sum |vec1_i - vec2_i|$，就是移动 $1$ 所需的步数。

答案需要开 `long long`。

[code](https://atcoder.jp/contests/arc216/submissions/75368339)

---

### 题解 8：题解：AT_arc216_a [ARC216A] Reversi 3

- 作者：nbwnd（UID 722094）
- 发布时间：2026-03-27 16:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pkx08wlj

### solution

一个的 Ad-hoc 题。

比较显然的，我们需要想办法刻画一下这个操作。

按正常思路走，你大概率会想到上图，然后你把翻转一个数定义为行走一条路径，最后你发现不会建图？

然后大脑就在这里死掉惹。

官解也是抽象，那么短，一点思路的引入也没有，难以理解为啥会有这种想法。

依旧考虑刻画操作，我们考虑把距离为一的条件转化。

于是就有了官解的第一次转化，构造一个新的 $t$，令 $t_i=s_i\oplus s_i+1$。

于是我们有了第一个等价的操作，找到一个位置 $i$ 使得 $t_i=t_i+1$ 同时翻转 $i,i+1$ 这两位。

好像是可以开始做了？

还是不会，再次转化。

我们发现 $0,1$ 的数量是动态的，这是一个难点，它使这个操作看起来不那么直观。

我们考虑再构造一个 $l$ 使得 $l$ 与 $t$ 的所有奇数位或者偶数位不相同，那么我们的操作等价于，找到一个位置 $i$ 使得 $l_i\ne l_i+1$ 同时翻转 $i,i+1$ 这两位。

直观了许多，你发现这个操作对于 $l$ 的本质就是将某个 $0/1$ 移动了一位，因为我们每一次更改的位置的值是不同的，所以 $0,1$ 的数量不会改变，那么贪心得到最后的答案就是 $\sum |p_i-q_i|$，其中 $p_i,q_i$ 表示 $A,B$ 的 $l$ 序列中编号由小到大的 $0/1$ 的位置。

那么无解条件也是容易的，如果 $A,B$ 的两端不同显然无解，如果 $l$ 中 $0$ 的数量不同也无解。

### code

```cpp
#include<bits/stdc++.h>
//吹き込んだそよ風が
//窓辺の花を揺らして
//仰ぐ今日の空は
//あの時描いた青だった
namespace fast_IO {
#define IOSIZE 1000000
	char ibuf[IOSIZE], obuf[IOSIZE], *p1 = ibuf, *p2 = ibuf, *p3 = obuf;
#define getchar() ((p1==p2)and(p2=(p1=ibuf)+fread(ibuf,1,IOSIZE,stdin),p1==p2)?(EOF):(*p1++))
#define putchar(x) ((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
#define isdigit(ch) (ch>47&&ch<58)
#define isspace(ch) (ch<33)
	template<typename T> inline T read() { T s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s * w; }
	template<typename T> inline bool read(T &s) { s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s *= w, true; }
	template<typename T> inline void print(T x) { if (x < 0) putchar('-'), x = -x; if (x > 9) print(x / 10); putchar(x % 10 + 48); }
	inline bool read(char &s) { while (s = getchar(), isspace(s)); return true; }
	inline bool read(char *s) { char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) *s++ = ch, ch = getchar(); *s = '\000'; return true; }
	inline void print(char x) { putchar(x); }
	inline void print(char *x) { while (*x) putchar(*x++); }
	inline void print(const char *x) { for (int i = 0; x[i]; i++) putchar(x[i]); }
	inline bool read(std::string& s) { s = ""; char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) s += ch, ch = getchar(); return true; }
	inline void print(std::string x) { for (int i = 0, n = x.size(); i < n; i++) putchar(x[i]); }
	inline bool read(bool &b) { char ch; while(ch=getchar(), isspace(ch)); b=ch^48; return true; }
	inline void print(bool b) { putchar(b+48); }
	template<typename T, typename... T1> inline int read(T& a, T1&... other) { return read(a) + read(other...); }
	template<typename T, typename... T1> inline void print(T a, T1... other) { print(a), print(other...); }
	struct Fast_IO { ~Fast_IO() { fwrite(obuf, p3 - obuf, 1, stdout); } } io;
	template<typename T> Fast_IO& operator >> (Fast_IO &io, T &b) { return read(b), io; }
	template<typename T> Fast_IO& operator << (Fast_IO &io, T b) { return print(b), io; }
#define cout io
#define cin io
#define endl '\n'
} using namespace fast_IO;
using namespace std;
#define int long long 
//NO all in 
//NEVER get mad
//pay attention
//Clear all when start testing a new data

const int N=1e6+15;

int n;
int a[N],b[N];
int resa[N],resb[N];
int stka[N],stkb[N];
int topa,topb;

void solve()
{
	topa=topb=0;
	cin>>n;
	string s;
	cin>>s,s=' '+s;
	for(int i=1;i<=n;i++) a[i]=s[i]-'0';
	cin>>s,s=' '+s;
	for(int i=1;i<=n;i++) b[i]=s[i]-'0';
	if(a[1]!=b[1]||a[n]!=b[n])
	{
		cout<<-1<<endl;
		return;
	}
	for(int i=1;i<n;i++) resa[i]=a[i]^a[i+1];
	for(int i=1;i<n;i++) resb[i]=b[i]^b[i+1];
	for(int i=1;i<n;i++) 
		if(i%2==0) resa[i]^=1,resb[i]^=1;
	for(int i=1;i<n;i++)
	{
		if(resa[i]==0) stka[++topa]=i;
		if(resb[i]==0) stkb[++topb]=i;
	}
	if(topa!=topb)
	{
		cout<<-1<<endl;
		return;
	}
	int ans=0;
	for(int i=1;i<=topa;i++) ans+=abs(stka[i]-stkb[i]);
	cout<<ans<<endl;
}

signed main()
{
	int T=1;
	cin>>T;
	while(T--)
		solve();
	return 0;
}
//NO all in 
//NEVER get mad
//pay attention
//Clear all when start testing a new data
```

---

### 题解 9：题解：AT_arc216_a [ARC216A] Reversi 3

- 作者：mahaorui2012（UID 923953）
- 发布时间：2026-03-25 19:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x5gzlm5c

# 思路

首先，一定有 $a_1=b_1,a_n=b_n$，否则无解。

相邻项信息，考虑差分数组。令 $a'_i=a_i\oplus a_{i+1},b'_i=b_i\oplus b_{i+1}$，则 $a_i=a_{i+2}\iff a'_i=a'_{i+1}$。又因为保证 $a_1=b_1$，差分数组相等等价于原数组相等。相当于，每次可以取反 $a'$ 里相邻的相等两项，问至少取反多少次，可以使 $a'$ 和 $b'$ 相等。

称将 $a'_i,a'_{i+1}$ 取反为对 $a'_i$ 进行了一次操作。

考虑极端元素。$a'_1$ 仅能与 $a'_2$ 一起操作，这样确定了 $a'_1$ 的操作方法，$a'_2$ 就必须进行一些操作。为了能使 $a_2'$ 进行这些条件，又需要额外进行一些操作，以此类推。细节见代码。

# AC CODE

```c++
#include <iostream>
using namespace std;

const int N=1000005;

int a[N],b[N]; 

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	
	int t;
	cin>>t;
	while(t--){
		int n;
		cin>>n;
		for(int i=1;i<=n;++i){
			char c;
			cin>>c;
			a[i]=c-'0';
		}for(int i=1;i<=n;++i){
			char c;
			cin>>c;
			b[i]=c-'0';
		}if(a[1]!=b[1] || a[n]!=b[n]) cout<<"-1\n";
		else{
			--n;
			for(int i=1;i<=n;++i) a[i]^=a[i+1];
			for(int i=1;i<=n;++i) b[i]^=b[i+1];
			int cnt=0,s=0,t=0;//cnt：当前数操作次数。
			long long ans=0;//当前数操作的所有方向（0->1 或 1->0）必然相同，记为 s->t。
			for(int i=1;i<=n;++i){
        if(cnt){//上一个数进行了操作
					cnt+=(s^a[i]);
					cnt+=(t^b[i]);
					cnt=max(cnt-1,0);
					swap(s,t);
				}else{//上一个数没有操作
					s=a[i];t=b[i];
					cnt=(a[i]^b[i]);
				}
//				cout<<".:>> "<<i<<' '<<s<<' '<<t<<' '<<cnt<<'\n'; 
				ans+=cnt;
			}if(cnt>0) cout<<"-1\n";
			else cout<<ans<<'\n';
		}
	}
	return 0; 
} 
```

---

### 题解 10：AT_arc216_a [ARC216A] Reversi 3 题解

- 作者：Iris_Aurora（UID 319214）
- 发布时间：2026-03-25 08:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/278k59uu

> 给定长度为 $n$ 的 $01$ 字符串 $A,B$，你可以进下以下操作若干次：
>
> - 选择一个位置 $i(i\in [2,n-1])$ 满足 $A_{i-1}= A_{i+1}$，然后将 $A_i$ 取反。
>
> 问将 $A$ 变成 $B$ 的最小操作次数，若无法完成输出 $-1$。
>
> $1\le T\le 2\times 10^5$。

首先你看到隔一个位置相等这个条件我们想异或，令 $X_i=A_{i}\oplus A_{i+1}$，那么可以操作 $i$ 的条件就变为 $X_i=X_{i-1}$，操作 $i$ 的影响就是 $X_i,X_{i-1}$ 同时取反。

发现相邻位置**相等**这个条件不好处理，于是考虑按照位置的奇偶定义 $Y_i$：

- $i\bmod 2=0$：$Y_i=X_i$。
- $i\bmod 2=1$：$Y_i=1-X_i$。

那么此时操作 $i$ 的条件就是 $Y_i\not = Y_{i-1}$，操作 $i$ 的影响就是 $Y_{i},Y_{i-1}$ 同时取反，我们不妨将其视作交换。

那么问题就变为给定两个 $01$ 序列，每次可以交换相邻的两个数，问使得第一个序列变成第二个的最小操作次数。

显然可以完成的充要条件是两个序列中 $1$ 的个数相等，我们把两个序列中 $1$ 的位置升序拉出来并一一作差累加距离即可。

注意如果字符串 $A_1\not=B_1\lor A_n\not = B_n$ 那么是无法完成的，因为我们无法改变这两个位置。

```c++
#include<bits/stdc++.h>
#define FL(i,a,b) for(int i=(a);i<=(b);i++)
#define FR(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
#define ull unsigned long long
#define ld long double
#define PII pair<int,int>
using namespace std;
const int MAXN = 1e6 + 10;

int n;
ll ans;
char s[MAXN],t[MAXN];
vector<int>E1,E2;

int main(){
	int Num;
	scanf("%d",&Num);
	while(Num--){
		scanf("%d",&n),ans=0;
		scanf("%s%s",s+1,t+1);
		if(s[1]!=t[1]||s[n]!=t[n]){
			puts("-1");
			continue;
		}
		E1.clear(),E2.clear();
		FL(i,1,n-1){
			int op1=(i&1?(s[i]==s[i+1]):(s[i]!=s[i+1])),op2=(i&1?(t[i]==t[i+1]):(t[i]!=t[i+1]));
			if(op1) E1.push_back(i);
			if(op2) E2.push_back(i);
		}
		if((int)E1.size()!=(int)E2.size()){
			puts("-1");
			continue;
		}
		for(int i=0;i<(int)E1.size();i++) ans+=abs(E1[i]-E2[i]);
		printf("%lld\n",ans);
	}
} 
```

---

### 题解 11：题解：AT_arc216_a [ARC216A] Reversi 3

- 作者：CuteLightningBall（UID 920406）
- 发布时间：2026-03-29 15:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9d78f43h

头一次过配分 700 的题，发篇题解庆祝一下。

首先，要保证 $A_1=B_1,A_n=B_n$，否则无解。

然后思考这个交换的实质是什么。就是连续三个数，如果对称，就翻转中间的数。容易发现一次翻转不改变对称性，只是改变了它和它的左边和右边的关系。

于是考虑对 $A,B$ 同时进行“差分”变换，注意这是异或意义的差分，不是直接减。令 $A'_i=A_i \land A_{i-1},B'_i=B_i \land B_{i-1}$。问题转化为了给定两个序列，一次操作是在位置 $i$ 和 $i+1$ 上相等的情况下，同时翻转。

问题简明了许多，但还是不好做。电光火石之间，想到：“如果强制位置 $i$ 和 $i+1$ 上**不等**的情况下，可以同时翻转”，是不是很好做呢。这就是移动那个为 $1$ 的位。然后变成 ABC 的 B 题了。怎么把相等转不等？很简单，不改变操作的情况下可以直接改变初值，对 $A',B'$ 同时做“奇数位翻转，偶数位不管”的变换。然后直接按照**不等**的情况跑。由于 $A',B'$ 对应位的相对情况不变，所以这样能保障正确性。

最后优美地做完了。注意：不要在判出无解后马上 return 0，调了我半小时。

---

### 题解 12：【题解】AT_arc216_a [ARC216A] Reversi 3

- 作者：_MengShang_（UID 549934）
- 发布时间：2026-03-25 23:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/iq4fzm0t

考场思路，感觉可能有亿点做复杂了。

首先，操作不能改变两端的字符，所以必须有 $a_1=b_1\land a_n=b_n$，否则直接输出 $-1$。

定义差分数组 $d,e$，$d_i=[a_i\neq a_{i+1}],e_i=[b_i\neq b_{i+1}]$。

考虑此时的操作：

- 对 $a_i$ 进行一次操作会同时翻转 $d_{i-1},d_i$；
- 操作的约束变为 $d_{i-1}=d_i$。

于是单次操作可以描述为 **选择两个相邻且相等的差分位，将它们同时取反**。

为了方便处理，尝试引入 **带符号前缀和** $p$：

$$
p_k=\sum_{j=1}^k(-1)^j d_j
$$

**引理 $1$**：一次对 $d_{i-1},d_{i}$ 的操作只会改变 $p_{i-1}$，且 $p_{i-1}\leftarrow p_{i-1}\pm 1$。

**证明**：注意操作的前提是 $d_{i-1}=d_i$。设 $d_{i-1}=d_i=c$，记$\delta=(1-c)-c=1-2c=\pm 1$，则：

- 若 $k<i-1$，$p_k$ 显然不变；
- 若 $k=i-1$，$p_k\leftarrow p_k+(-1)^{i-1}\delta$；
- 若 $k=i$，$p_k\leftarrow p_k+(-1)^{i-1}\delta+(-1)^i\delta$，而 $(-1)^{i-1}\delta+(-1)^i\delta=(-1)^{i-1}(\delta-\delta)=0$，即 $p_{i}$ 不变。
- 若 $k>i$，由前缀和的性质，$p_i$ 不变 $p_k$ 也不变。

**推论**：$p_{n-1}$ 为定值。由引理 $1$ 易得（不存在 $p_{n}$）。

先给出结论，如果可以把 $A$ 转换为 $B$，最小的操作次数为：

$$
\sum_{i=1}^{n-2} |p_i-q_i|
$$

其中，$q$ 与 $B$ 序列的关系同 $q$ 与 $A$ 序列，且必须有 $p_{n-1}=q_{n-1}$（由上一个推论），否则无法把 $A$ 转化为 $B$。

一种理解是每次操作最多使一个 $p_i$ 改变 $1$，那么在 $1\sim n-2$ 的每个位置分别调整，需要 $|p_i-q_i|$ 次操作，可以通过构造方案达到操作数下界，否则一定无解（如果有严谨证明达到下界的可以放一下，我场上直接猜结论过了）。

---

