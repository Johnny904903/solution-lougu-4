# AT_arc160_c [ARC160C] Power Up

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 状态合并
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc160_c

## 题目描述

给定一个由正整数组成的 $N$ 元素多重集 $A=\lbrace A_1,A_2,\dots,A_N \rbrace$。

你可以任意次数（也可以不进行操作）重复以下操作：

- 选择一个在 $A$ 中出现次数不少于 $2$ 的正整数 $x$。从 $A$ 中删除 $2$ 个 $x$，并向 $A$ 中添加 $1$ 个 $x+1$。

请你求出最终可能得到的 $A$ 的不同多重集的个数，并对 $998244353$ 取模后输出。

## 输入格式

输入以以下格式从标准输入给出。

> $N$ $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4
1 1 2 4
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
5
1 2 3 4 5
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
13
3 1 4 1 5 9 2 6 5 3 5 8 9
```

### 样例输出 #3

```text
66
```

## 提示

## 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq A_i \leq 2 \times 10^5$

## 样例解释 1

最终可能得到的 $A$ 有 $\lbrace 1,1,2,4 \rbrace$、$\lbrace 2,2,4 \rbrace$、$\lbrace 3,4 \rbrace$ 共 $3$ 种。$\lbrace 3,4 \rbrace$ 可以通过如下方式得到：

- 选择 $x=1$，从 $A$ 中删除 $2$ 个 $1$，添加 $1$ 个 $2$，此时 $A=\lbrace 2,2,4 \rbrace$。
- 选择 $x=2$，从 $A$ 中删除 $2$ 个 $2$，添加 $1$ 个 $3$，此时 $A=\lbrace 3,4 \rbrace$。

由 ChatGPT 4.1 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：ARC160C

- 作者：541forever（UID 360977）
- 发布时间：2023-05-23 19:07
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/wl5kfcli

因为我们只关心最后集合的状态个数，因此我们可以钦定合并顺序是从小到大的，因为如果从大往小可能会有后效性。

注意到，值域较小，考虑暴力 dp，记 $dp_{i,j}$ 表示合并到 $i$ 这个值，现有 $j$ 个 $i$ 的方案数。转移可以考虑到 $dp_{i,j}$ 可以转移到 $dp_{i+1,cnt_{i+1}+k}$ 其中 $k \le \lfloor{ j\over2}\rfloor$。

这个状态看上去有 $O(n^2)$ 个，考虑将第二维记作第 $i$ 位增加了 $j$ 个，记 $cnt_i$ 表示 $i$ 这个值在 $a_i$ 中出现的次数，$A$ 为 $a$ 中最大的数，则状态数变为 $\sum_{i=1} ^{A+\log N} {{\sum_{j=1}^i 2^j\times cnt_j}\over 2^i}\le 2N$。转移可以考虑差分每次用后缀和算出 $dp_i$。

[Code](https://atcoder.jp/contests/arc160/submissions/41647792)

---

### 题解 2：人类智慧复杂度 || solution - AT_arc160_c

- 作者：littlebug（UID 541634）
- 发布时间：2025-03-29 19:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/svhoo0gg

人类智慧还是太强大了，人类注意力还是太强大了，让我这种非人类怎么活呀/ll

## Solution

首先有一个显然的 $O(n^2)$ dp。

> 规定 $c_i$ 为 $a$ 中 $i$ 出现的次数。设 $f_{i,j}$ 为考虑前 $i$ 个数，第 $i$ 个数有 $j$ 个的方案数，那么显然有转移：
>
> $$f_{i,j} = \sum _{k \ge 2(j - a_i)} f_{i-1,k}$$

但是注意到实际上状态数远远达不到，所以复杂度是要比这个低上很多的，看起来类似于启发式合并吧（？），所以大概 $O(n \log n)$ 左右，总之很小就是了。

在实现上可以把 dp 数组滚掉，同时因为全部是赋值操作，所以不需要全部清空。然后注意到 $f$ 数组没啥用，所以只维护后缀和数组即可，不过这个优化加不加无所谓都能过。

[事实](https://atcoder.jp/contests/arc160/submissions/64273976)证明只跑了 6ms，快得可怕。

## Code

```cpp
int n,a[N],c[N],s[2][N];

signed main()
{
    read(n),_::r(a,n);

    int mx=-1;
    rep(i,1,n) ++c[a[i]],mx=max(mx,a[i]);
    n=mx+20; // +20 是因为有可能在两个 mx 合并的时候导致结果 >mx

	s[0][c[1]]=1;
    int lst=c[1];
    bool fl=0;
    rep(i,2,n)
    {
    	fl=!fl;
    	s[fl][c[i]+(lst>>1)+1]=0;
        rpe(j,c[i]+(lst>>1),c[i]) s[fl][j]=mod_(s[fl][j+1]+s[!fl][max(j-c[i]<<1,c[i-1])]);
        lst=c[i]+(lst>>1);
    }
    
    write(s[fl][0]);

    return 0;
}
```

---

华风夏韵，洛水天依！

---

### 题解 3：宝宝拟真唐

- 作者：Tomwsc（UID 1418967）
- 发布时间：2026-09-10 14:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oyrvgrpz

感觉这题其实真的挺有启发意义的。

一开始考虑封闭式子的推导，发现显然推不动，此时我们不妨考虑一下 DP。

设计一个朴素的 DP。即 $f_{i, j}$ 表示考虑了 $[1, i]$ 且第 $i$ 个数当前有 $j$ 个的方案数。转移是朴素的，只需要维护 $f_{i-1}$ 的后缀和就可以优化成 $\mathcal O(n^2)$。但是注意到每次数量的减少量级都是 $\log$ 的，这启发我们分析总的状态数。

对于总状态数的计算，不妨拆一下每个数的贡献，即：

$$\sum_{i=1}^{V}\sum_{j}\frac{tot_i}{2^j}$$

这个的总量就是 $\mathcal O(n)$ 的。因此在暴力 DP 的同时优化状态数量即可做到线性。

有点唐啊！

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using uint = unsigned int;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

#define fi first
#define se second

#define rep(i, j, k) for (int i = (j); i < (k); i++)
#define rrep(i, j, k) for (int i = (j); i > (k); i--)
#define _rep(i, j, k, l) for (int i = (j); i < k; i += l)
#define _rrep(i, j, k, l) for (int i = (j); i > k; i -= l)
#define __rep(i, j, k) for (int i = (j); i <= (k); i++)
#define __rrep(i, j, k) for (int i = (j); i >= (k); i--)
#define ___rep(i, j, k, l) for (int i = (j); i <= k; i += l)
#define ___rrep(i, j, k, l) for (int i = (j); i >= k; i -= l) 

constexpr ll inf = (1ll << 62);
constexpr int N = 4e5 + 10, P = 998244353;

template <typename T> void chkmax(T& a, T b) { a = max(a, b); }
template <typename T> void chkmin(T& a, T b) { a = min(a, b); }

void solve() {
	int n;
	cin >> n;
	vector<int> tot(N);
	rep(i, 0, n) {
		int a;
		cin >> a;
		tot[a]++;
	}
	vector<vector<ll>> f(N);
	f[0].resize(n + 1);
	f[0][0] = 1;
	int cur = 0;
	__rep(i, 1, 4e5) {
		cur >>= 1;
		cur += tot[i];
		f[i].resize(cur + 1);
		auto s = move(f[i - 1]);
		__rrep(j, int(s.size()) - 2, 0) (s[j] += s[j + 1]) %= P;
		// cerr << s.size() << "\n";
		__rrep(j, int(f[i].size() - 1), tot[i]) {
			if (2 * (j - tot[i]) < int(s.size())) {
				f[i][j] = s[2 * (j - tot[i])];
			}
		}
	}
	ll ans = 0;
	rep(i, 0, f[4e5].size()) (ans += f[4e5][i]) %= P;
	cout << ans << "\n";
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	int t = 1;
	// cin >> t;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 4：题解：AT_arc160_c [ARC160C] Power Up

- 作者：Lucyna_Kushinada（UID 695194）
- 发布时间：2025-02-10 19:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kwoxuyn4

我们可以钦定一个从小到大合并的顺序，以更方便地 dp。

对于数字 $i$，能影响到其出现次数的只有 $i-1$，于是我们设 $dp_{i,j}$ 表示合并到**数字** $i$ 时，其出现次数为 $j$ 的集合数，同时令 $cnt_i$ 为原始时 $i$ 的出现次数，还有 $lst_{i-1}$ 为 $i-1$ 的最大出现次数（能合并就合并）。

所以 $dp_{i,j+cnt_i}=\displaystyle\sum_{k=2\times j}^{lst_{i}}dp_{i-1,k}$，$lst_i=cnt_i+\lfloor\frac{lst_{i-1}}{2}\rfloor$，答案就是 $\displaystyle\sum_{i=cnt_v}^{lst_{v}}dp_{v,i}$，其中 $v$ 为可以理论合并出的最大值（可以看作 $n+\log_2 n$），$dp_{v,cnt_v}$ 是不去主动合并出 $v$ 的方案数。

不过这个会超时，我们考虑优化一下。

首先把 $j+cnt_i$ 都换元为 $j$，得到 $dp_{i,j}=\displaystyle\sum_{k=2\times (j-cnt_i)}^{lst_{i}}dp_{i-1,k}$。

这显然可以方便地使用后缀和优化，又因为 $lst_i$ 对 $lst_{i+1}$ 贡献最多只有其一半，而且 $\sum cnt_i$ 不超过 $2 \times 10^5$，所以我们可以把复杂度看作 $O(n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define rep(i,l,r) for(int i=(l);i<=(r);++i)
#define per(i,l,r) for(int i=(r);i>=(l);--i)
#define pr pair<int,int>
#define fi first
#define se second
#define pb push_back

#define N 202502
#define int long long

const int lim=2e5+20;
const int mod=998244353;
int n,a[N],cnt[N],dp[N],s[N];

signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);

    cin>>n;

    rep(i,1,n){
        cin>>a[i];
        cnt[a[i]]++;
    }

    s[0]=1;

    int lst=0;
    rep(i,0,lim){
        lst=cnt[i]+lst/2;

        rep(j,0,cnt[i]-1){
            dp[j]=0;
        }

        rep(j,cnt[i],lst){
            dp[j]=s[(j-cnt[i])*2];
        }

        s[lst]=dp[lst];
        per(j,0,lst-1){
            s[j]=(s[j+1]+dp[j])%mod;
        }
    }

    cout<<s[0];

    return 0;
}
```

---

### 题解 5：被人类智慧击杀了

- 作者：NewMarchqwq（UID 380730）
- 发布时间：2024-11-24 16:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xek27lj6

人类智慧分析复杂度题，会不了半点。鉴定为脑子退化了。

设 $c_x$ 为 $A$ 中 $x$ 的个数。首先我们有 $\Theta(n^3)$ dp：令 $F(i,j)$ 表示数字 $i$ 给数字 $i+1$“进位”$j$ 个的方案数，那么有 $F(i,j)=\sum_{k\ge\max(0,2j-a_i)}F(i-1,k)$。进一步地可以把它优化成 $\Theta(n^2)$：设 $G(i)$ 为 $F(i)$ 的后缀和，则 $F(i,j)=G(i-1,\max(0,2j-a_i))$。

于是我花了两天想怎么把它优化成小于平方的状态，甚至真想出了一个分块做法……因为看起来现在的状态是平方的。/fn

转念一想，考虑计算状态数。显然到 $i$ 的状态数 $q_i=\left\lfloor\frac{q_{i-1}+c_i}{2}\right\rfloor$。计算每个 $c_x$ 对状态数的贡献，发现它在 $x$ 会被贡献 $c_x$ 次，在 $x+1$ 会被贡献 $\left\lfloor\frac{c_x}2\right\rfloor$ 次……最后就是 $c_x(1+\frac12+\frac14+\cdots+\frac1{2^t})\le 2c_x$ 是线性的！又根据 $\sum c=n$，我们发现总状态数是线性的！

于是记录每个 $q_i$，dp 只到 $q_i$ 即可。数组开不下可以滚动。

没了。

---

### 题解 6：AT_arc160_c Power Up

- 作者：TernaryTree（UID 362750）
- 发布时间：2024-01-23 21:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qrqdq2u3

期末结束力，做点水题唤醒思维。

一眼 dp，注意到是两两合并类问题，大胆猜测设计一个暴力 dp 的状态数量是对的。于是有了 $f_{i,j}$ 表示只考虑值域 $1\sim i$ 的数，最终合出来 $i$ 有 $j$ 个的方案数。

注意到只考虑 $1\sim i$ 的情况下，$i$ 的个数一定会比初始时候多，因为不考虑 $i$ 合成 $i+1$ 的情况。

则有

$$f_{i,cnt_i+j}=\sum_{k=2j} f_{i-1,k}$$

令 $g_{i,j}=f_{i,cnt_i+j}$，化上式为

$$g_{i,j}=\sum_{k=\max(2j-cnt_{i-1},0)}f_{i-1,k}$$

后面的用后缀和优化一下可以 $\Theta(1)$ 转移。我们考虑这样的 dp 实际有值的状态数有多少：设 $v_i$ 表示 $g_i$ 底下有多少个 $j$ 有值。则有

$$
\begin{aligned}
2j-cnt_{i-1}&\le v_{i-1}\\
j&\le\dfrac{ v_{i-1}+cnt_{i-1}}2\\
v_i&=\dfrac{ v_{i-1}+cnt_{i-1}}2
\end{aligned}
$$

那么就有

$$

\begin{aligned}
\sum v_i&=\dfrac12\sum v_{i-1}+cnt_{i-1}\\

\sum v_i&=\dfrac12\sum v_i+\dfrac12 \sum cnt_i\\
\dfrac12\sum v_i&=\dfrac12 \sum cnt_i\\

\sum v_i&= \sum cnt_i=n\\
\end{aligned}
$$

综上我们证明了所有有用的状态只有线性种，所以总 $\Theta(n)$ 做完了。

```cpp
#include <bits/stdc++.h>
#define int long long

using namespace std;

const int maxn = 5e5 + 10;
const int mod = 998244353;

int n, m = 4e5;
int a[maxn];
int cnt[maxn]; 
vector<int> f[maxn], g[maxn];

signed main() {
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
		cnt[a[i]]++;
	}
	f[1].resize(1), g[1].resize(1);
	f[1][0] = g[1][0] = 1;
	for (int i = 2; i <= m; i++) {
		for (int j = 0; ; j++) {
			int l = max(j * 2 - cnt[i - 1], 0ll);
			if (l < f[i - 1].size()) {
				f[i].push_back(g[i - 1][l]);
				continue;
			}
			break;
		}
		g[i] = f[i];
		for (int j = (int) g[i].size() - 2; ~j; j--) (g[i][j] += g[i][j + 1]) %= mod;
	}
	cout << f[m][0] << endl;
	return 0;
}

```

---

### 题解 7：ARC160C

- 作者：Mars_Dingdang（UID 279197）
- 发布时间：2023-05-24 22:07
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/k4m9gi40

## 题目描述
给出一个大小为 $N$ 的可重集 $ A=\lbrace\ A_1,A_2,\dots,A_N\ \rbrace $。

你可以执行若干次如下操作（也可以不执行）。

- 将两个 $x$ 合并成一个 $x+1$。

输出最终可能的集合个数对 $998244353$ 取模的结果。

## 大体思路
计数题，一眼 DP。

令 $f(i,j)$ 表示当前对数 $i$ 进行操作，$i$ 可以对下一位贡献 $j$ 个数的集合个数。记 $num_i$ 表示数 $i$ 的出现次数，很显然有
$$f(i,\dfrac {num_i+j}{2})=\sum_{k=j}f(i-1,k)$$

这样转移需要 $O(n)$，一个简单的后缀和优化即可做到 $O(1)$ 转移。

然后就是 DP 状态的精细实现，大概类似 IOI2022 鲶鱼塘那题，用一个 `vector` 存状态，这样由于每次能贡献的数的个数都是加上一个不大的数除以 $2$，又由于最大的数不超过 $O(\max+\log)$，因此记 $N=\max+\log$，则状态数不超过 $\sum_{i=1}^N num_i(1+\dfrac 1 2 +\dfrac 1 4+\cdots)=2N$，即线性。

注意取模。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define rep(ii,aa,bb) for(re int ii = aa; ii <= bb; ii++)
#define Rep(ii,aa,bb) for(re int ii = aa; ii >= bb; ii--)
typedef long long ll;
typedef unsigned long long ull;
typedef double db;
typedef pair<int, int> PII;
const int maxn = 3e5 + 5;
namespace IO_ReadWrite {
	#define re register
	#define gg (p1 == p2 && (p2 = (p1 = _buf) + fread(_buf, 1, 1<<21, stdin), p1 == p2) ? EOF :*p1++)
	char _buf[1<<21], *p1 = _buf, *p2 = _buf;
	template <typename T>
	inline void read(T &x){
		x = 0; re T f=1; re char c = gg;
		while(c > 57 || c < 48){if(c == '-') f = -1;c = gg;}
		while(c >= 48 &&c <= 57){x = (x<<1) + (x<<3) + (c^48);c = gg;}
		x *= f;return;
	}
	inline void ReadChar(char &c){
		c = gg;
		while(!isalpha(c)) c = gg;
	}
	template <typename T>
	inline void write(T x){
		if(x < 0) putchar('-'), x = -x;
		if(x > 9) write(x/10);
		putchar('0' + x % 10);
	}
	template <typename T>
	inline void writeln(T x){write(x); putchar('\n');}
}
using namespace IO_ReadWrite;
int n, a[maxn], num[maxn];
vector<int> f[maxn];
const ll mod = 998244353;
int main () {
	read(n);
	rep(i, 1, n) {
		read(a[i]);
		num[a[i]] ++;
	}
	f[0].push_back(1);
	rep(i, 1, 200050) {
		f[i].resize((num[i] + f[i - 1].size()) / 2 + 1);
		for(int j = 0; j < f[i - 1].size(); ++ j)
			(f[i][(j + num[i]) / 2] += f[i - 1][j]) %= mod;
		for(int j = f[i].size() - 2; j >= 0; -- j)
			(f[i][j] += f[i][j + 1]) %= mod;
	}
	writeln(f[200049][0]);
	
	return 0;
}
```

---

### 题解 8：题解：AT_arc160_c [ARC160C] Power Up

- 作者：rxr2018360074（UID 1176168）
- 发布时间：2026-10-07 15:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pnaloyfx

什么合成大西瓜？

设 $dp_{i,j}$ 为考虑前 $i$ 个数，且第 $i$ 个数在合成完之后**恰好**有 $j$ 个时整个序列能合成的集合种类数。$cnt_i$ 为数 $i$ 在原序列中的个数，$up_i$ 为**最多**能合成的数 $i$ 个数 $+$ 原序列中 $i$ 的个数。

那么考虑从哪里转移过来，显然对于所有的 $k\ge2(j-cnt_i)$ 都可以通过合成得到当前状态，即
$$dp_{i,j}=\sum_{k\ge2(j-cnt_i)}^{up_{i-1}}dp_{i-1,k}$$
那么就有人要疑惑了：对于 $j<cnt_i$ 的情况，难道不需要将原序列中直接取出来的这种可能性算上吗？

要注意，$k=0$ 也是允许的，也就是对于 $j<cnt_i$ 的情况，在 $k=0$ 时不从上一个转移过来，自然就包含了“将原序列直接取出来”着一种可能性。

回到正题，我们发现，上面这个式子是可以用后缀和优化的，同时它之和 $i$ 与 $i-1$ 有关，所以可以再顺手搞一个滚动数组优化。

时间复杂度上，我们考虑每一种数会带来多大影响，假设其有 $x$ 个，那么在 dp 中它会产生 $x+\frac{x}{2}+\frac{x}{4}+...$ 这么多个状态，显然这个和的上界是 $2x$，而 $\sum x=n$，转移又是 $O(1)$ 的，所以总时间复杂度是 $O(n)$ 的。

代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int mx=200000;
const int mod=998244353;
int val[mx+50],cnt[mx+50],up[mx+50];
long long dp[mx+50];
long long suf[mx+50];
int main(){
	int n;
	cin>>n;
	for(int i=1;i<=n;i++)cin>>val[i],cnt[val[i]]++;
	suf[0]=1;
	for(int i=1;i<=mx+20;i++){
		up[i]=up[i-1]/2+cnt[i];
		for(int j=0;j<cnt[i];j++)dp[j]=0;
		for(int j=cnt[i];j<=up[i];j++)dp[j]=suf[(j-cnt[i])*2];
		suf[up[i]]=dp[up[i]];
		for(int j=up[i]-1;j>=0;j--)suf[j]=(suf[j+1]+dp[j])%mod;
	}
	cout<<suf[0];
	return 0;
}
``````

---

### 题解 9：题解：AT_arc160_c [ARC160C] Power Up

- 作者：CatFromMars（UID 350270）
- 发布时间：2025-11-09 21:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9lu6usmx

考虑判定毫无前途，考虑从小到大构造这个集合。设 $f[i, j]$ 为目前合并出的最大值是 $(i+1)$ 有 $j$ 个的方案数，那么转移有 $f[i, \lfloor\frac{c_{i} +j}{2}\rfloor] = \sum\limits_{k = j}^n f[i - 1, k]$。

这乍一看是 $O(n^2)$ 的，我们精细分析下，令 $(i - 1)$ 时刻 $j$ 值域为 $[V_1, V_2]$，那么 $i$ 时刻 $j$ 的值域就为 $[\frac{c_{i}}{2}, \frac{V_2 + c_{i}}{2}]$，初始值域为 $[0, 0]$。这样一共会进行 $O(n)$ 轮。第一轮值域 $[\frac{c_1}{2}, \frac{c_1}{2}]$，第二轮 $[\frac{c_2}{2}, \frac{c_1}{4} +\frac{c_2}{2}]$，以此类推，最后值域大小总和是 $\sum\limits c_i(1+\frac{1}{2}+\frac{1}{4} + \dots)$，也就是 $O(n)$ 级别的。

实现上第一维滚动掉，记录每一轮第二维值域，维护前缀和。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 3e5 + 30, Mod = 998244353;
void upd(int &x, int y) {
	x = ((x + y >= Mod) ? (x + y - Mod) : (x + y));
}
int a[N + 10], n, c[N + 10];
int f[N + 10], g[N + 10], h[N + 10];

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for(int i = 1; i <= n; i++) cin >> a[i], c[a[i]]++;

	f[0] = 1;
	int V1 = 0, V2 = 0;
	for(int i = 1; i <= N; i++) {
		if(!V1) h[0] = f[0]; else h[V1 - 1] = 0;
		for(int j = max(V1, 1); j <= V2; j++)
			h[j] = h[j - 1], upd(h[j], f[j]);
		for(int j = 0; j <= V2; j++)
			upd(g[(c[i] + j) / 2], (h[V2] - ((j <= V1) ? 0 : (h[j - 1])) + Mod) % Mod);
		V1 = c[i] / 2, V2 = (V2 + c[i]) / 2;
		for(int j = V1; j <= V2; j++) {
			f[j] = g[j];
			g[j] = 0;
		}
	}

	int sum = 0;
	for(int i = V1; i <= V2; i++) upd(sum, f[i]);
	cout << sum << '\n';
}
```

---

### 题解 10：[ARC160C] Power Up 题解

- 作者：elswzl（UID 755096）
- 发布时间：2024-02-19 10:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7bwyud4p

## 题意
给你一个自动排序的可重集，每次操作可以取出可重集内相同的两个 $x$ 并插入一个 $x+1$ ，问在任意多次操作后有多少种不同的可重集。
## 思路
这种类型的题因为输入过大无法搜索，那么一般就是贪心或者动态规划。而且这个题是求个数的，基本可以确定是动态规划了。

首先可以想到最简单的 $N^2$ 动态规划：

定义 $f_{i,j}$ 表示当可重集内仅仅存在大于 $i$ 的数并且一共有 $j$ 个 $i$ 时，最终不同的可重集数量。

转移式子也很好想（注：按照我的习惯，我定义 `tong` 表示数字的出现次数）：

 $$f_{i,j}=\sum_{k=tong[i+1]}^{tong[i+1]+\lfloor \frac{j}{2}\rfloor}f_{i+1,k}$$
 
 一个显然的优化是前缀和。另外我们发现，枚举到每一个 $i$ 时，其 $j$ 的上限是比 $N$ 小很多的。计算发现，其上限的总和是 $O(N)$ 级别的。至此，时间优化到了 $O(N)$ 级别的。
 
空间滚动数组即可。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353,N=4e5+10;;
int n,tong[N],m=4e5,num[N];
int f[5][N],fs[5][N];
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		int x;
		scanf("%lld",&x);
		tong[x]++;
	}
	f[m&1][0]=f[m&1][1]=1;
	for(int i=1;i<=m;i++){
		num[i]=max(0ll,num[i-1]/2)+tong[i]+1;
	}
	for(int i=m-1;i>=1;i--){
		f[i&1][0]=f[i&1^1][tong[i+1]];
		for(int j=1;j<=num[i];j++)f[i&1][j]=((fs[i&1^1][tong[i+1]+j/2]-fs[i&1^1][tong[i+1]-1])%mod+mod)%mod;
		fs[i&1][0]=f[i&1][0];
		for(int j=1;j<=num[i];j++){
			fs[i&1][j]=(f[i&1][j]+fs[i&1][j-1])%mod;
		}
	}
	cout<<(f[1&1][tong[1]]+mod)%mod<<"\n";
	return 0;
}
```

---

### 题解 11：ARC160C题解

- 作者：xqh07（UID 333785）
- 发布时间：2023-10-05 22:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1rx5wwas

计数题，无关排列组合，需要状态转移，一眼 dp。

先不考虑空间限制，设 $dp_{i,j} $ 表示**值为 $i$ 的数在合并前有 $j$ 个**的方案数，记 $a_i$ 为初始时 $i$ 的数量，设 $y$ 为 $i-1$ 在可重集中的最大出现次数，则有转移方程：

$dp_{i,a_{i}+j} = \sum_{k = j \times 2}^{y} dp_{i-1,k}$

通过简单的后缀和优化，可做到 $O(1)$ 转移。通过简单的滚动数组优化，可将状态数压为 $O(n)$。

又因为最大的数不超过 $mx + \log n$，所以总状态数不超过 $ n \times 2$，时间复杂度为线性。 

# Code：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353;
int n, x, mx, y, a[300005], dp[300005], res, s[300005], mn = 1e9;
signed main()
{
	scanf("%lld", &n);
	for(int i = 1; i <= n; i++)
	{
		scanf("%lld", &x);
		++a[x];
		mx = max(mx, x);
		mn = min(mn, x);
	}
	y = a[mn];
	for(int j = y; j >= 0; j--) s[j] = 1;
	for(int i = mn + 1; i <= mx + 50; i++)
	{
		y = a[i] + (y / 2);
		for(int j = 0; j < a[i]; j++) dp[j] = 0;
		for(int j = a[i]; j <= y; j++) dp[j] = s[(j - a[i]) * 2];
		s[y] = dp[y];
		for(int j = y - 1; j >= 0; j--) s[j] = (s[j + 1] + dp[j]) % mod;
	}
	printf("%lld\n", s[0]);
	return 0;
}

```

---

### 题解 12：题解：AT_arc160_c [ARC160C] Power Up

- 作者：鲤鱼江（UID 576467）
- 发布时间：2025-04-23 15:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yaziugb0

也是套路题啊。

发现最后集合与每种数合并的次数成双射，对这个过程计数。

直接 DP，设 $f_{i,j}$ 表示额外生成了 $j$ 个 $i$ 的方案，发现状态数是 $O(n)$ 级别的。

所以暴力 DP 就行了，要用前缀和优化一下。

```cpp
#include<bits/stdc++.h>

using namespace std;

const int mod=998244353;
struct modint {
    int val;
    static int norm(const int& x) { return x < 0 ? x + mod : x; }
    modint inv() const {
        int a = val, b = mod, u = 1, v = 0, t;
        while (b > 0) t = a / b, swap(a -= t * b, b), swap(u -= t * v, v);
        return modint(u);
    }
    modint() : val(0) {}
    modint(const int& m) : val(norm(m)) {}
    modint(const long long& m) : val(norm(m % mod)) {}
    modint operator-() const { return modint(norm(-val)); }
    modint& operator+=(const modint& o) { return val = (1ll * val + o.val) % mod, *this; }
    modint& operator-=(const modint& o) { return val = norm(1ll * val - o.val), *this; }
    modint& operator*=(const modint& o) { return val = static_cast<int>(1ll * val * o.val % mod), *this; }
    modint operator-(const modint& o) const { return modint(*this) -= o; }
    modint operator+(const modint& o) const { return modint(*this) += o; }
    modint operator*(const modint& o) const { return modint(*this) *= o; }
	friend std::ostream& operator<<(std::ostream& os, const modint a) { return os << a.val; }
};

const int N=3e5+10;
int a[N],n,ct[N],m;
vector < modint > f[N];

int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n;for(int i=1;i<=n;++i) cin>>a[i],m=max(a[i],m),++ct[a[i]];
	f[0].resize(1);f[0][0]=1;
	for(int i=0;i<=m+20;++i){
		int mx=f[i].size();f[i+1].resize(((mx+ct[i])>>1)+1);
		for(int j=mx-2;~j;--j) f[i][j]+=f[i][j+1];
		for(int j=0;j<mx;++j) f[i+1][(j+ct[i])>>1]+=f[i][j];
	}
	cout<<f[m+21][0]<<endl;
	return 0;
}
```

---

### 题解 13：题解：AT_arc160_c [ARC160C] Power Up

- 作者：xxxxxzy（UID 770611）
- 发布时间：2025-04-01 21:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/igznsbh4

设 $dp_{i,j}$ 表示考虑到 $i$，有 $j$ 个 $i$ 的方案数。

转移是简单的，简证为什么总状态数是 $O(n)$ 级别的。

设 $1$ 到 $V$ 的状态数为 $c_i$，记 $cnt_i$ 表示 $i$ 的出现次数，那么 $c_{i+1}=\dfrac{c_i}{2}+cnt_{i+1}$，那么每个 $cnt_i$ 最多会造成 $2n$ 贡献。

时间 $O(n)$。

```cpp
#include <bits/stdc++.h>
#define ll long long
#define IOS ios::sync_with_stdio(0), cin.tie(0), cout.tie(0)
#define pii pair<ll, ll>
#define mp make_pair
#define pb push_back
#define ld lower_bound
#define rep(i, a, b) for (int i = (a); i <= (b); i++)
#define drep(i, a, b) for (int i = (a); i >= (b); i--)
#define ud upper_bound
#define mem(s, k) memset(s, k, sizeof(s))
#define fi first
#define se second
#define ull unsigned long long
#define vec vector <int>
#define fv inline void
#define fn inline static
using u16 = unsigned short; using u32 = unsigned; using u64 = unsigned ll; using u128 = __uint128_t;
using i16 = short; using i32 = int; using i64 = ll; using i128 = __int128_t;
using namespace std;
const i32 mod = 998244353, N = 2e5 + 500;
i32 n, a[N], num[N];
vec f[N];
fv sol() {
  cin >> n;
  rep (i, 1, n) cin >> a[i], num[a[i]]++;
  f[0].pb(1);
  rep (i, 1, N - 10) {
    f[i].resize((num[i] + f[i - 1].size()) / 2 + 1);
    rep (j, 0, (i32)f[i - 1].size() - 1) (f[i][(j + num[i]) / 2] += f[i - 1][j]) %= mod;
    drep (j, (i32)f[i].size() - 2, 0) (f[i][j] += f[i][j + 1]) %= mod;
  }
  cout << f[N - 10][0] << "\n";
}
int main() {
  IOS;
  i32 T = 1;
//  cin >> T;
  while (T--) sol();
}
```

---

### 题解 14：题解：AT_arc160_c [ARC160C] Power Up

- 作者：zhangjiahe__（UID 739120）
- 发布时间：2024-10-02 19:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yazxtdjx

# 题意简述：

$n$ 个数组成集合，可以将两个 $x$ 合并成 $x+1$，求最终能变成多少种集合。

# 思路：

设 $dp_{i,j}$ 为已经合并到了 $i$，最多合 $j$ 个 $i+1$ 的方案数。

则转移方程为 $dp_{i,\frac{num_i+j}{2} } = \sum_{k=j}^{} dp_{i-1,k}$，正常转移复杂度不够优，用后缀和优化到均摊 $\Theta (1)$。

# 代码：


```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n, a[300005], cnt[300005];
vector<int> dp[300005];
signed main()
{
    cin >> n;
    for(int i = 1; i <= n; i++)
    {
        cin >> a[i];
        cnt[a[i]]++; //统计每个数的数量
    }
    dp[0].push_back(1);
    for(int i = 1; i <= 200000+25; i++) //200000+25可以换成n+__lg(n)+1
    {
        dp[i].resize((cnt[i]+dp[i-1].size())/2+1); //先把dp[i]的空间定义好，否则会访问溢出
        for(int j = 0; j < dp[i-1].size(); j++)
        {
            dp[i][(j+cnt[i])/2] += dp[i-1][j]; //转移 
            dp[i][(j+cnt[i])/2] %= 998244353;
        }
        for(int j = dp[i].size()-2; j >= 0; j--)
        {
            dp[i][j] += dp[i][j+1]; //后缀和
            dp[i][j] %= 998244353;
        }
    }
    cout << dp[200024][0];
}
```

---

### 题解 15：题解：AT_arc160_c [ARC160C] Power Up

- 作者：Starry_Ocean（UID 732893）
- 发布时间：2024-09-05 21:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/omfej4gd

- 参考文章：Mars_Dingdang 的《[ARC160C](https://www.luogu.com.cn/article/k4m9gi40)》。

#### 算法考察：动态规划。

### 思路

记 $f(i,j)$ 表示操作到第 $i$ 个数可以对 $i+1$ 贡献 $j$ 个数字的方案数。稍加思考，可以得到：

$$
f(i,\frac{cnt_i+j}{2} )= \sum_{k=j}f(i-1,k)
$$

其中 $cnt_i$ 表示数 $i$ 出现的次数。

希望大家能好好推导这个等式，这是学习动态规划很重要的一部分。

好，这样的转移时间复杂度是 $O(n)$ ，显然，无法满足 $n \le 2\times10^5$，因为还要套一层循环，总的时间复杂度为 $O(n^2)$。为了解决这个问题，我们可以使用前缀和优化。这样总的时间复杂度就变成了 $O(n)$。可以通过本题。

### 代码实现

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll N = 2e5+50;//开大一点，否则会 WA
const ll mod = 998244353;
ll n,a[N],cnt[N];
vector<ll> dp[N];
int main(){
	cin>>n;
	for(ll i = 1;i <= n;++i){
		cin>>a[i];
		cnt[a[i]]++;//桶排序 
	}
	dp[0].push_back(1);
	for(ll i = 1;i <= N;++i){
		dp[i].resize((cnt[i]+dp[i-1].size())/2+1);//开设数组，类似滚动
		for(ll j = 0;j < dp[i-1].size();++j){
			(dp[i][(j+cnt[i])/2]+=dp[i-1][j])%=mod;
		} 
		for(ll j = dp[i].size()-2;j >= 0;--j){
			(dp[i][j]+=dp[i][j+1])%=mod;
		}
	}
	cout << dp[N-1][0];
	return 0;
}
```
[AC记录](https://www.luogu.com.cn/record/175971021)。

---

