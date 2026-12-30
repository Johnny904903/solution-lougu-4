# AT_abc457_e [ABC457E] Crossing Table Cloth

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 线段树, 二分, 树状数组, ST 表, 扫描线, 离线处理, 哈希表
- 提供者：洛谷
- 时间限制：2500 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc457_e

## 题目描述

有 $N$ 个格子水平排列成一行。最左边的第 $i$ 个格子（$1 \le i \le N$）被称为第 $i$ 个格子。

有 $M$ 块布。覆盖第 $i$ 块布时，会覆盖第 $L_i$ 个格子到第 $R_i$ 个格子。

现在有 $Q$ 个询问。对于第 $q$ 次询问（$1 \le q \le Q$），给定整数 $S_q$ 和 $T_q$，请回答以下问题。

- 是否可以从这 $M$ 块布中恰好选择两块，铺在格子上，使得满足如下条件：
    - 从第 $S_q$ 个格子到第 $T_q$ 个格子之间的所有格子都被至少一块布覆盖，且其他格子都没有被任何布覆盖。

## 输入格式

输入按以下格式从标准输入给出：

> $N$  $M$  $L_1$  $R_1$  $L_2$  $R_2$  $\vdots$  $L_M$  $R_M$  $Q$  $S_1$  $T_1$  $S_2$  $T_2$  $\vdots$  $S_Q$  $T_Q$

## 输出格式

对于每个询问，输出答案，每行一个。

对于每个询问，如果存在满足条件的两块布，输出 `Yes`；否则输出 `No`。

## 样例

### 样例输入 #1

```text
4 3
1 3
1 1
2 4
4
1 4
2 4
1 3
1 1
```

### 样例输出 #1

```text
Yes
No
Yes
No
```

### 样例输入 #2

```text
7 10
2 6
2 5
3 6
1 6
1 2
5 6
2 3
3 7
2 3
1 2
10
1 2
3 5
1 4
1 5
1 5
5 7
1 6
2 3
5 7
2 4
```

### 样例输出 #2

```text
Yes
No
No
Yes
Yes
No
Yes
Yes
No
No
```

## 提示

### 样例说明 1

对于第一个询问，可以选择第 $1$ 块和第 $3$ 块布来满足条件。

对于第三个询问，可以选择第 $1$ 块和第 $2$ 块布来满足条件。

对于第二个和第四个询问，没有选择两块布能满足条件。

### 约束条件

- $1 \le N \le 2 \times 10^5$
- $2 \le M \le 2 \times 10^5$
- $1 \le L_i \le R_i \le N$
- $1 \le Q \le 2 \times 10^5$
- $1 \le S_q \le T_q \le N$
- 所有输入数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 20 篇，已抓取 20 篇）

### 题解 1：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-05-10 09:50
- 点赞：29
- 原文链接：https://www.luogu.com.cn/article/2k58x85b

看到很多人都在用 `set`、ST 表、BIT 之类的 Data-Structure 做。

这里讲一个不需要 DS 的做法。

首先，对于每个询问 $[s_q,t_q]$，分两种情况讨论：

- 存在 $i$ 满足 $[l_i,r_i]=[s_q,t_q]$：

  现在要看是否存在 $j \neq i$ 满足 $s_q \leq l_j \leq r_j \leq t_q$。

  $l_j \leq r_j$ 是天然满足的，把限制拆成 $s_q \leq l_j,r_j \leq t_q$。

  很明显，$r_j$ 越小，条件越容易满足，那我们去找 $\min\limits_{l_j \geq s_q}\{r_j\}$，如果这个值本身就已经小于 $t_q$ 了，那答案就是 `Yes`，而这个  $\min\limits_{l_j \geq s_q}\{r_j\}$ 只需要记 $msr_i = \min\limits_{l_j \geq i}\{r_j\}$，这个可以在预处理的时候从后往前扫一遍算出来，查询的时候去 $msr$ 里边查表即可。

  求 $msr$ 的代码：

  ```cpp
	for (;m--;){
		int L,R;
		cin >> L >> R;

		msr[L] = min(msr[L],R);
	}

	for (int i = n;i;i--)
		msr[i] = min(msr[i],msr[i + 1]);
  ```

  $\min\limits_{l_j \geq s_q}\{r_j\}=t_q$ 为什么不行？因为这个时候，你无法保证 $j \neq i$。

  那么，此时肯定不存在任何一个 $j$ 满足 $s_q \lt l_j \leq r_j \leq t_q$。

  现在就只能在 $l_j=s_q$ 的 $j$ 中找 $r_j$ 最小的，$r_j=t_q$ 的 $k$ 中找 $l_k$ 最大的，注意不要找到 $i$ 自己，如果 $r_j \leq t_q$ 或者 $s_q \leq l_k$，那答案就是 `Yes`，否则就是 `No`。

- 不存在 $i$ 满足 $[l_i,r_i]=[s_q,t_q]$：

  这一部分比较简单，找出满足 $l_j=s_q,r_j \leq t_q$ 中找出 $r_j$ 最大的 $j$，满足 $r_k=t_q,l_k \geq s_q$ 中找出 $l_k$ 最小的 $k$，如果 $r_j+1 \leq l_k$，就说明它俩可以覆盖，答案为 `Yes`，否则为 `No`。

[Code](https://atcoder.jp/contests/abc457/submissions/75660834):

```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;
using u64 = unsigned long long;
using u32 = unsigned;

using i128 = __int128;
using u128 = unsigned __int128;

mt19937_64 mrand((u64)random_device{}() << 32 ^ random_device{}() ^
	chrono::high_resolution_clock::now().time_since_epoch().count());
template<class T = i64,class T2>T rnd(T l,T2 r){
return uniform_int_distribution<T>(l,r)(mrand);}

int main (){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);

	int n,m;
	cin >> n >> m;

	vector<vector<int>> l(n + 1),r(n + 1);
	vector<int> msr(n + 2,1e9);

	for (;m--;){
		int L,R;
		cin >> L >> R;

		msr[L] = min(msr[L],R);

		l[L].push_back(R);
		r[R].push_back(L);
	}

	for (int i = n;i;i--){
		msr[i] = min(msr[i],msr[i + 1]);
		sort(l[i].begin(),l[i].end());
		sort(r[i].begin(),r[i].end());
	}

	int q;
	cin >> q;

	for (;q--;){
		int L,R;
		cin >> L >> R;

		int x = upper_bound(l[L].begin(),l[L].end(),R) - l[L].begin();
		int y = lower_bound(r[R].begin(),r[R].end(),L) - r[R].begin();

		if (x&&l[L][x - 1] == R){
			if (x > 1||y + 1 < (int)r[R].size()||msr[L] < R)
				cout << "Yes\n";
			else
				cout << "No\n";
			continue;
		}

		cout << (x&&y != (int)r[R].size()&&r[R][y] <= l[L][x - 1] + 1?"Yes":"No") << '\n';
	}
}
```

都看到这了还不点个赞，

~~那还是人吗？~~

---

### 题解 2：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：manboo（UID 1276888）
- 发布时间：2026-05-10 16:36
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/ddvsixnr

题意概述：

$n$ 个格子水平排列为一行，有 $m$ 块布，第 $i$ 块布可以覆盖区间 $\left[l_i,r_i\right]$。进行 $q$ 次询问，每次给定整数 $S_i,T_i$，判断是否可以恰好选择两块布，使得区间 $\left[S_i,T_i\right]$ 内任意一格都被至少一块布覆盖，区间外任意一格都没有被任何布覆盖。$1\le n,m,q\le2\times10^5,1\le l_i\le r_i\le n,1\le S_i\le T_i\le n$。

不难发现，对于询问 $S,T$，选择两块布 $i,j$ 满足题目条件，不妨设 $l_i\le l_j$，该方案必然属于以下两种方案之一：

- 方案一：$S=l_i\le l_j-1\le r_i<r_j=T$。即，布 $i$ 覆盖 $S$ 而不覆盖 $T$，布 $j$ 覆盖 $T$ 而不覆盖 $S$，布 $i,j$ 覆盖 $\left[S,T\right]$。这里不用考虑 $i,j$ 是否相等，因为 $l_i\le l_j-1$ 就已经决定了 $i\ne j$。

- 方案二：$i\ne j,S=l_i\le l_j\le r_j\le r_i=T$。即，布 $i$ 只覆盖 $\left[S,T\right]$，布 $j$ 覆盖在 $\left[S,T\right]$ 之内，且两布不相等。这里，只是说 $i\ne j$，不代表 $l_i\ne l_j,r_i\ne r_j$。

两种方案交集为空，并集为所有满足题目条件的方案。

不难发现，两种方案都要用到以 $S$ 为左端点的布，和以 $T$ 为右端点的布，因此考虑用 $a_l$ 存储所有以 $l$ 为左端点的布的右端点 $r$，用 $b_r$ 存储所有以 $r$ 为右端点的布的左端点 $l$，其内部从小到大排序，注意不可以去重，即使有重复的也可以在方案二里用到。

对于方案一，贪心地让 $r_i$ 尽可能大，$l_j$ 尽可能小，只要 $r_i<T$ 的最大 $r_i$ 与 $l_j>S$ 的最小 $l_j$ 满足 $l_j-1\le r_i$，那么就是合法的。这可以通过二分查找来实现。

对于方案二，首先需要满足存在**至少**一块布的覆盖区间为 $\left[S,T\right]$，其次需要快速判断区间 $\left[S,T\right]$ 内是否存在布 $j$ 满足 $S\le l_j\le r_j\le T$ 且 $i\ne j$。转换一下：

- 存在**至少**两块布的覆盖区间为 $\left[S,T\right]$，此时必然合法。

- 不存在布的覆盖区间为 $\left[S,T\right]$，此时必然不合法。

- 存在**恰好**一块布的覆盖区间为 $\left[S,T\right]$，并且存在布 $j$ 满足 $S\le l_j\le r_j<T$ 或 $S<l_j\le r_j\le T$。

对于前两种情况，可以开个 map 记录所有覆盖区间的个数。

对于第三种情况，我们先考虑条件一：存在布 $j$ 满足 $S\le l_j\le r_j<T$。

换句话说，就是在所有左端点大于或等于 $S$ 的布中，最小右端点需要小于 $T$。

设函数 $f_r\left(l\right)$ 表示以 $l$ 为左端点的布中的最小右端点，函数 $g_r\left(l\right)$ 表示左端点大于或等于 $l$ 的布中的最小右端点，那么 $g_r\left(l\right)$ 就是 $f_r\left(l\right)$ 的后缀最小值，即：

$$g_r\left(l\right)=\min\limits_{i=l}^n f_r\left(i\right)=\min\left(g_r\left(l+1\right),f_r\left(l\right)\right)$$

读入时预处理 $f_r$ 函数，然后从后往前枚举 $l$ 即可预处理得到 $g_r$ 函数。

当 $g_r\left(S\right)<T$ 时，条件一成立；否则不成立。

考虑条件二：存在布 $j$ 满足 $S\le l_j\le r_j<T$。

换句话说，就是在所有右端点小于或等于 $T$ 的布中，最大左端点需要大于 $S$。

设函数 $f_l\left(r\right)$ 表示以 $r$ 为右端点的布中的最大左端点，函数 $g_l\left(r\right)$ 表示右端点小于或等于 $r$ 的布中的最大左端点，同理可以读入时预处理 $f_l$ 函数，然后从前往后枚举 $r$ 预处理得到 $g_l$ 函数：

$$g_l\left(r\right)=\max\limits_{i=1}^r f_l\left(i\right)=\max\left(g_l\left(r-1\right),f_l\left(r\right)\right)$$

当 $g_l\left(T\right)>S$ 时，条件二成立；否则不成立。

当两个条件满足至少一个时，第三种情况合法；否则不合法。

方案一、二同样只要满足其一，答案即为 `Yes`；否则答案为 `No`。

代码如下：

```c++
typedef pair<int,int> pir;
const int N=200005;
int n,m;
int fr[N],gr[N],fl[N],gl[N];
vector<int> a[N],b[N];
map<pir,int> cnt;
int q,S,T;
inline bool proposal_1()
{
	// 方案一 
	int ri=0,lj=0;
	auto it_ri=lower_bound(a[S].begin(),a[S].end(),T);
	if(it_ri==a[S].begin()) return false;
	it_ri--,ri=*it_ri;
	auto it_lj=upper_bound(b[T].begin(),b[T].end(),S);
	if(it_lj==b[T].end()) return false;
	lj=*it_lj;
	return lj-1<=ri;
}
inline bool proposal_2()
{
	// 方案二 
	int t=cnt[{S,T}];
	if(t>=2) return true;
	if(!t) return false;
	return gr[S]<T||gl[T]>S;
}
int main()
{
	memset(fr,0x3f,sizeof(fr));
	memset(fl,0,sizeof(fl));
	n=read(),m=read();
	for(int i=1;i<=m;i++)
	{
		int l=read(),r=read();
		fr[l]=min(fr[l],r);
		fl[r]=max(fl[r],l);
		a[l].push_back(r);
		b[r].push_back(l);
		cnt[{l,r}]++;
	}
	gr[n]=fr[n];
	for(int l=n-1;l;l--) gr[l]=min(gr[l+1],fr[l]);
	gl[1]=fl[1];
	for(int r=2;r<=n;r++) gl[r]=max(gl[r-1],fl[r]);
	for(int i=1;i<=n;i++) sort(a[i].begin(),a[i].end()),sort(b[i].begin(),b[i].end());
	q=read();
	for(int i=1;i<=q;i++)
	{
		S=read(),T=read();
		if(proposal_1()||proposal_2()) puts("Yes");
		else puts("No");
	}
	return 0;
}
```

---

### 题解 3：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：Jason20090916（UID 702147）
- 发布时间：2026-05-10 22:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/gugd8pn8

对于成功的情况进行分讨。
1. 使用两张布拼起来。
2. 一张布恰好完全覆盖，再随意选一张被完全包含在 $[S, T]$ 内的布。

对于第一种情况，选的布里面肯定有一张的左端点在 $S$，另一张右端点在 $T$。  
分别记录下以 $x$ 为左右端点时，另一端点的位置。贪心的选择能用的最长的布。  
对于第二种情况，我们可以将询问离线下来，从大到小枚举 $S_i$，并将 $L_j \ge _i$ 的 $R_j$ 用树状数组记下来。查询 $R \le T_i$ 的数量是否 $\ge 2$。  
注意这是一个格子覆盖问题而非线段覆盖问题，存在 $R_i + 1 = L_j$ 的情况。
::::success[Code]
```cpp
#include<bits/stdc++.h>
#define ll long long
#define pii pair<int, int>
#define fi first
#define se second
using namespace std;

const int MAXN = 2e5 + 9;

int n, m, q;
string ans[MAXN];
vector<pii> vl[MAXN], vr[MAXN];
pair<pii, int> nq[MAXN];
struct FWT {
	int t[MAXN];
	int lowbit(int x) {
		return x & (-x);
	}
	void add(int x, int v) {
		while(x <= n) {
			t[x] += v;
			x += lowbit(x);
		}
	}
	int query(int x) {
		int res = 0;
		while(x) {
			res += t[x];
			x -= lowbit(x);
		}
		return res;
	}
} fwt;
void solve() {
	cin >> n >> m;
	for(int i = 1; i <= m; i++) {
		int l, r;
		cin >> l >> r;
		vl[r].push_back({l, i});
		vr[l].push_back({r, i});
	}
	cin >> q;
	for(int i = 1; i <= q; i++) {
		cin >> nq[i].fi.fi >> nq[i].fi.se;
		nq[i].se = i;
	}
	for(int i = 1; i <= n; i++) sort(vr[i].begin(), vr[i].end()), sort(vl[i].begin(), vl[i].end());
	sort(nq + 1, nq + q + 1);
	for(int i = q, lst = n + 1; i; i--) {
		int ql = nq[i].fi.fi, qr = nq[i].fi.se, id = nq[i].se;
		while(lst > ql) {
			lst--;
			for(auto it : vr[lst]) fwt.add(it.fi, 1);
		}
		bool flag1 = 0, flag2 = 0;
		auto itl = upper_bound(vr[ql].begin(), vr[ql].end(), (pii){qr, m + 1});
		if(itl != vr[ql].begin()) {
			itl--;
			flag1 = 1;
		}
		auto itr = lower_bound(vl[qr].begin(), vl[qr].end(), (pii){ql, 0});
		if(itr != vl[qr].end()) flag2 = 1;
		if(!flag1 || !flag2) ans[id] = "No";
		else if(itl -> se != itr -> se) {
			if(itl -> fi + 1 >= itr -> fi) ans[id] = "Yes";
			else ans[id] = "No";
		}
		else {
			if(fwt.query(qr) >= 2) ans[id] = "Yes";
			else ans[id] = "No";
		}
	}
	for(int i = 1; i <= q; i++) cout << ans[i] << '\n';
	return;
}

int main() {
	solve();
 	return 0;
}

```

::::

---

### 题解 4：本场 ABC 写出了 0 题！ABC457E 题解

- 作者：cjdst（UID 1055148）
- 发布时间：2026-05-10 21:44
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/s40cvhpx

1h40min 没调出来一道绿。我真的是人类吗。

注意到区间 $[s,t]$ 能被覆盖，当且仅当至少满足以下两个条件之一：

- 存在 $i,j$ 满足 $i\not=j,s=L_i\le R_i\le t,s\le L_j\le R_j=t,R_i+1\ge L_j$。形如下图：

:::info[情况 1]
![](https://cdn.luogu.com.cn/upload/image_hosting/wyf0egvx.png)
:::

- 存在 $i,j$ 满足 $i\not= j,s=L_i\le L_j\le R_j\le R_i=t$。形如下图：

:::info[情况 2]
![](https://cdn.luogu.com.cn/upload/image_hosting/r4ijizqn.png)
:::

我们分类讨论两种情况。

#### 情况 1

$i\not= j$ 有点烦人，考虑去掉这个限制。

我们可以将限制改为 $s=L_i\le R_i\red{\lt} t$，$s\le L_j\le R_j=t$。这样如果满足限制，那么 $R_i\lt R_j$，$i,j$ 一定不相等。

但是这个限制会漏计算 $L_i=L_j=s,R_i=R_j=t$ 的情况。但又注意到满足情况 2，所以不影响。

我们可以开一个数据结构，记录以 $i$ 为左端点，可能的右端点，与以 $i$ 为右端点，可能的左端点。显然这个数据结构可以用 $2m$ 个 `set` 实现。

查询时，我们只需要找到以 $s$ 为左端点，右端点 $\lt t$ 的最大值，以及以 $t$ 为右端点，左端点 $\ge s$ 的最小值，比较这两个的大小即可。

#### 情况 2

$i\not= j$ 有点烦人，考虑去掉这个限制。

我们可以将这个限制改为两个限制：

- 存在 $i$ 满足 $s=L_i,R_i=t$。
- 存在至少 $2$ 个 $i$ 满足 $s\le L_i\le R_i\le t$。

显然和之前的限制等价。

对于第一个限制，我们开个 `set` 记录 $L_i,R_i$，然后直接查询即可。

对于第二个限制，是一个二维偏序问题，可以将询问离线后扫描线解决。

:::success[code]
```cpp
#include <bits/stdc++.h>
namespace cjdst{
	typedef long long ll;
	typedef unsigned long long ull;
	typedef std::pair <int, int> pii;
	typedef std::pair <ll, ll> pll;

	template <typename T>
	class Fenwick_Tree{
		std::vector <T> tr;
		int n;

		public:

		Fenwick_Tree(){}
		Fenwick_Tree(int n){
			tr.resize(n + 5, 0);
			this -> n = n;
		}
		void modify(int idx, T val){
			idx++;
			for(int i = idx; i <= n; i += (i & (-i))) tr[i] += val;
		}
		T query(int idx){
			idx++; 
			T ans = 0;
			for(int i = idx; i; i -= (i & (-i))) ans += tr[i];
			return ans;
		}
	};
	
	void init(){
		std::ios::sync_with_stdio(0);
		std::cin.tie(0);
		std::cout.tie(0);
	}
	
	struct node{
		int l, r, id;
		bool operator < (const node b) const{
			return l < b.l;
		}
		bool operator > (const node b) const{
			return l > b.l;
		}
	};
	
	void solve(){
		int n, m, q;
		std::cin >> m >> n;
		std::vector <pii> a(n + 5);
		std::vector <std::set <int>> x(m + 5), y(m + 5);
		Fenwick_Tree <int> tr(m + 5);
		std::set <pii> st;
		for(int i = 1; i <= n; i++){
			std::cin >> a[i].first >> a[i].second;
			x[a[i].first].insert(a[i].second);
			y[a[i].second].insert(a[i].first);
			st.insert({a[i].first, a[i].second});
		}
		std::sort(a.begin() + 1, a.begin() + n + 1);
		std::cin >> q;
		std::vector <node> query(q + 5);
		std::vector <int> ans(q + 5);
		for(int i = 1; i <= q; i++){
			int l, r;
			std::cin >> l >> r;
			query[i] = {l, r, i};
			if(x[l].empty() || y[r].empty()) continue;
			auto idx1 = x[l].upper_bound(r), idx2 = y[r].lower_bound(l);
			idx1--;
			if(idx2 != y[r].end() && *idx2 >= l && *idx1 >= l && *idx1 < r){
				if(*idx1 + 1 >= *idx2){
					ans[i] = 1;
				}
			}
		}
		std::sort(query.begin() + 1, query.begin() + q + 1);
		std::vector <node> q1(n + 5);
		int ct = 0;
		std::priority_queue <node, std::vector <node>, std::greater <node>> pq, qq;
		std::vector <int> cur(q + 5);
		int l = 1, ql = 1;
		for(int i = 1; i <= n; i++){
			tr.modify(a[i].second, 1);
			pq.push({a[i].first, a[i].second, 0});
		}
		for(int i = 1; i <= m; i++){
			while(!pq.empty() && pq.top().l < i){
				tr.modify(pq.top().r, -1);
				pq.pop();
			}
			
			while(ql <= q && query[ql].l <= i){
				cur[query[ql].id] = tr.query(query[ql].r);
				ql++;
			}
			
		}
		std::sort(query.begin() + 1, query.begin() + q + 1, [](node x, node y){
			return x.id < y.id;
		});
		for(int i = 1; i <= q; i++){
			std::cout << ((ans[i] || (st.count({query[i].l, query[i].r}) && cur[i] > 1)) ? "Yes\n" : "No\n");
		}
	}
}


int main(){
	cjdst::init();
	int T = 1;
	// std::cin >> T;
	for(int _ = 1; _ <= T; _++){
		cjdst::solve();
	}
	std::cout.flush();

	return 0;
}
```
:::

时间复杂度：$O(n\log n)$，假设 $n,m,q$ 同阶。

---

### 题解 5：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-05-10 17:07
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/rdy8x6ew

记 $S$ 为 $m$ 个线段构成的集合。

考虑两种情况：
- $[s,t]$ 和某一个线段。
- $[s,r_1]$ 和 $[l_2,t]$。满足 $r_1+1\ge l_2$。

### $[s,t]$ 和某一个线段

开一个 `map<pair<int,int>,int> cnt` 记录 $[l,r]$ 线段出现次数。

如果 $[s,t]$ 出现次数 $>1$ 那么肯定是满足的。

否则一定是 $[s+1,t]$ 或 $[s,t-1]$ 的子区间。

如果没有，考虑记录 $M_i$ 表示 $\displaystyle\min_{[i,r]\in S}r$。对 $M_i$ 做后缀和即可，记为 $Mr_i$。

满足 $Mr_{s+1}\le t$ 或 $Mr_{s}\le t-1$ 即可。
```cpp
if(cnt[{s,t}]){
    bool f=0;
    if(cnt[{s,t}]>1)f=1;
    if(minr[s+1]<=t)f=1;
    if(minr[s]<=t-1)f=1;
    if(f==1)cout<<"Yes\n";
    else cout<<"No\n";
    continue;
}
```

### $[s,r_1]$ 和 $[l_2,t]$。满足 $r_1+1\ge l_2$

考虑贪心，尽可能最大化 $r_1$，这样不劣。

那么找到一个满足条件的 $l_2$ 即可。


这个很好维护。$dl_x$ 表示满足 $l_i=x$ 的 $[i,r_i]$ 对，$dr_x$ 表示满足 $r_i=x$ 的 $[i,l_i]$ 对。
```cpp
auto it=dl[s].upper_bound({0,t});
if(it==dl[s].begin()){
    cout<<"No\n";
    continue;
}
it--;
if(it==dl[s].end()){
    cout<<"No\n";
    continue;
}
int id=(*it).id;
int L1=l[id],R1=r[id];
auto it2=dr[t].upper_bound({0,R1+1});
if(it2==dr[t].begin()){
    cout<<"No\n";
    continue;
}
it2--;
int L2=(*it2).val,R2=r[(*it2).id];
if(it2!=dr[t].end()&&s<=L2&&!(R1<L2-1)){
    if(L1!=L2||R1!=R2)cout<<"Yes\n";
    else cout<<"No\n";
}
else cout<<"No\n";
```
### 完整代码
:::info[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
const int maxn=2e5+10;
int l[maxn],r[maxn];
// struct segl{
//     int l,r;
//     friend bool operator<(segl a,segl b){
//         if(a.l!=b.l)return a.l<b.l;
//         return a.r<b.r;
//     }
// };
// struct segr{
//     int l,r;
//     friend bool operator<(segr a,segr b){
//         if(a.r!=b.r)return a.r<b.r;
//         return a.l<b.l;
//     }
// };
struct info{
    int id,val;
    friend bool operator==(info a,info b){
        return a.val==b.val;
    }
    friend bool operator<(info a,info b){
        return a.val<b.val;
    }
};
set<info> dl[maxn],dr[maxn];
map<pair<int,int>,int> cnt;
int minr[maxn];
signed main() 
{
    int n,m;
    cin>>n>>m;
    for(int i=1;i<=m;i++){
        cin>>l[i]>>r[i];
        dl[l[i]].insert({i,r[i]});
        dr[r[i]].insert({i,l[i]});
        cnt[{l[i],r[i]}]++;
    }
    memset(minr,0x7f,sizeof(minr));
    for(int i=n;i>=1;i--){
        minr[i]=minr[i+1];
        for(auto [gunmu,r]:dl[i]){
            minr[i]=min(minr[i],r);
        }
    }
    int q;
    cin>>q;
    while(q--){
        int s,t;
        cin>>s>>t;
        // cout<<s<<' '<<t<<endl;
        // seg1: [s,R1]
        // seg2: [L2,t]
        // R1>=L2-1
        // 贪心，seg1 尽量长
        // 找到 s,R1
        if(cnt[{s,t}]){
            bool f=0;
            if(cnt[{s,t}]>1)f=1;
            if(minr[s+1]<=t)f=1;
            if(minr[s]<=t-1)f=1;
            if(f==1)cout<<"Yes\n";
            else cout<<"No\n";
            continue;
        }
        auto it=dl[s].upper_bound({0,t});
        if(it==dl[s].begin()){
            cout<<"No\n";
            continue;
        }
        it--;
        if(it==dl[s].end()){
            cout<<"No\n";
            continue;
        }
        int id=(*it).id;
        int L1=l[id],R1=r[id];
        auto it2=dr[t].upper_bound({0,R1+1});
        if(it2==dr[t].begin()){
            cout<<"No\n";
            continue;
        }
        it2--;
        int L2=(*it2).val,R2=r[(*it2).id];
        if(it2!=dr[t].end()&&s<=L2&&!(R1<L2-1)){
            if(L1!=L2||R1!=R2)cout<<"Yes\n";
            else cout<<"No\n";
        }
        else cout<<"No\n";
    }
    return 0;
}

```
:::

---

### 题解 6：AT_abc457_e [ABC457E] 严肃竞争最劣解

- 作者：shiziyu111（UID 615607）
- 发布时间：2026-05-10 14:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gnhfgyi1

很显然，如果要满足上述要求的话，只有两种可能：

1. 一个从 $s$ 到 $p_1$，另一个从 $p_2$ 到 $t$，其中 $p_1\geq p_2-1$。
2. 一个从 $s$ 到 $t$，另一个在 $s$ 到 $t$ 的区间中。

两种情况的图如下：
![](https://cdn.luogu.com.cn/upload/image_hosting/gnpkof49.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/itmz9u6p.png)

第一种情况不难判断，只需要找到以 $s$ 为开头的最大的 $p_1$ 和以 $t$ 为结尾的最小的 $p_2$，再判断 $p_1$ 和 $p_2-1$ 的大小关系即可，这一点可以二分。

第二种情况稍微难一点，要找到是否有在 $s$ 和 $t$ 范围内的线段，考虑将以点 $i$ 开头的结尾最小的线段维护起来，这样只需比较区间最小值与 $t$ 的关系即可，用线段树维护。

# Code
码风过于感人。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
struct node{
	int id;
	int s,t;
}a[N];
struct node2{
	int id, a;
};
vector<node2> st[N],en[N];
bool cmp(node2 aa,node2 bb)
{
	if(a[aa.id].s==a[bb.id].s) 
	{
		return aa.id<bb.id;
	}
	return a[aa.id].s<a[bb.id].s;
}
bool cmp2(node2 aa,node2 bb)
{
	if(a[aa.id].t==a[bb.id].t) 
	{
		return aa.id<bb.id;
	}
	return a[aa.id].t<a[bb.id].t;
}
struct tree{
	int l,r;
	int minn;
}tr[N<<2];;
void push_up(int u)
{
	tr[u].minn=min(tr[u<<1].minn,tr[u<<1|1].minn);
}
void build(int u,int l,int r)
{
	tr[u].l=l;
	tr[u].r=r;
	if(l==r)
	{
		tr[u].minn=1e18;
		return;
	 } 
	int mid=(l+r)>>1;
	build(u<<1,l,mid);
	build(u<<1|1,mid+1,r);
	push_up(u);
}

void modify(int u,int pos,int k)
{
	if(tr[u].l==tr[u].r)
	{
		tr[u].minn=min(tr[u].minn,k);
		return;
	}
	int mid=(tr[u].l+tr[u].r)>>1;
	if(pos<=mid)
	{
		modify(u<<1,pos,k);
	}
	else
	{
		modify(u<<1|1,pos,k);
	}
	push_up(u);
}
int query(int u,int l,int r)
{
	if(l>r)
	{
		return 1e18;
	 } 
	if(tr[u].l>=l&&tr[u].r<=r)
	{
		return tr[u].minn;
	}
	int mid=(tr[u].l+tr[u].r)>>1;
	int ans1=1e18,ans2=1e18;
	if(l<=mid)
	{
		ans1=query(u<<1,l,r);
	}
	if(r>mid)
	{
		ans2=query(u<<1|1,l,r);
	}
	return min(ans1,ans2);
}
signed main()
{
	int n,m;
	scanf("%lld%lld",&n,&m);
	build(1,1,n);
	for(int i=1;i<=m;i++)
	{
		scanf("%lld%lld",&a[i].s,&a[i].t);
		a[i].id=i;
		st[a[i].s].push_back({i,a[i].t});
		en[a[i].t].push_back({i,a[i].s});
		modify(1,a[i].s,a[i].t);
	}
	for(int i=1;i<=n;i++)
	{
		sort(st[i].begin(),st[i].end(),cmp2);
		sort(en[i].begin(),en[i].end(),cmp);
	}
	int q;
	scanf("%lld",&q);
	while(q--)
	{
		int s,t;
		scanf("%lld%lld",&s,&t);
		int l=0,r=st[s].size()-1,ans=-1;/*;st[s].size();*/
		while(l<=r)
		{
			int mid=(l+r)>>1;
			if(st[s][mid].a<=t)
			{
				l=mid+1;
				ans=mid;
			}
			else
			{
				r=mid-1;
			}
		}
		if(ans==-1)
		{
			printf("No\n");
			continue;
		}
		int p1=ans;
		l=0,r=en[t].size()-1,ans=-1;
		while(l<=r)
		{
			int mid=(l+r)>>1;
			if(en[t][mid].a>=s)
			{
				r=mid-1;
				ans=mid;
			}
			else
			{
				l=mid+1;
			}
		}
		if(ans==-1)
		{
			printf("No\n");
			continue;
		}
		int p2=ans;
		if(st[s][p1].id==en[t][p2].id)
		{
			if(p1>0||p2<en[t].size()-1||query(1,s+1,t)<=t)//防止被神秘数据阴一手
			{
				printf("Yes\n");
			}
			else
			{
				printf("No\n");
			}
		}
		else
		{
			//cout<<st[s][p1].a<<" "<<en[t][p2].a<<"\n";
			if(st[s][p1].a<en[t][p2].a-1)
			{
				printf("No\n");
				continue;
			}
			printf("Yes\n");
		}
	}
	return 0;
}
/*
7 10
2 6
2 5
3 6
1 6
1 2
5 6
2 3
3 7
2 3
1 2
1
1 5
*/
```

---

### 题解 7：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：#SUSPENDED#（UID 1152799）
- 发布时间：2026-05-10 10:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/80fgzwxz

评级：本题为思维不高，corner case 较多，码量不小的题目，并且需要运用 ST 表，建议评中位绿。

首先，一个很重要的观察就是：假如一条线段可以被两条毛巾覆盖，那么必定左端点和右端点都被覆盖了。~~说了跟没说一样~~

于是可以想到对于每一个左端点，记录其通过一条毛巾可以覆盖到的右端点，对于每一个右端点同样记录可以覆盖到的左端点。接着就是大力分讨情况了。

1. 假如没有左端点在查询区间左端点的毛巾，或者没有右端点在查询区间右端点的毛巾，必定不合法。
2. 下面讨论左右端点都有的情况。我们可以在距离数组上找出左端点的毛巾在区间内最远可以覆盖到哪里，右端点在区间内最远可以覆盖到哪里。

假如我们找出的这两个区间可以完全覆盖，就做完了？其实，这道题没有这么简单，~~不然怎么是 E~~。于是，这道题还有如下的一些细节：

如果左端点查出来的覆盖到的最远端点是右端点，也就是有一条毛巾正好覆盖了整个区间，这是不合法的，需要分讨下面的情况。

- 尝试把左端点所匹配的区间最右边往左挪一位，如果区间还是可以完全覆盖，那么答案是 `Yes`。
- 尝试把右端点所匹配的区间最左边往右挪一位，如果区间还是可以完全覆盖，那么答案是 `Yes`。
- 如果有一条毛巾被这个区间完全覆盖，那么加上它就形成了两条，那么答案是 `Yes`。
- 如果有两条毛巾覆盖的都正好是当前查询区间，那么答案也是 `Yes`。
- 否则容易发现没有任何一种合法的调整方法，答案是 `No`。

假如查出来的可以完全覆盖，并且端点不与查询区间的端点重合，那么答案就是 `Yes`。假如不能完全覆盖，那么答案必定是 `No`。注意还需要特判一下能不能找到合法的端点，如果找不到答案就是 `No`。

对于寻找是否有区间被包含在给定区间内这一个问题，我们可以使用 ST 表来解决。对于每一个左端点可以得到的最小右端点记为这个点的值，然后查询左右端点之间的最小值，如果这个最小值小于右端点，那么就有一条线段被完全覆盖。下面是代码：

```cpp
#include <bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;

const int N = 2e5 + 5;
vector<int> rp[N], lp[N];
int n, m, q, st[N][22], lg2[N];
map<pair<int, int>, int> mp;

void init() {
	for(int i = 2; i <= n; i ++ ) lg2[i] = lg2[i / 2] + 1;
	for(int i = 1; i <= n; i ++ ) {
		if(!rp[i].empty()) st[i][0] = rp[i][0];
		else st[i][0] = 0x3f3f3f3f;
	}
	for(int i = 1; i <= lg2[n]; i ++ ) {
		for(int j = 1; j <= n - (1 << i) + 1; j ++ )
			st[j][i] = min(st[j][i - 1], st[j + (1 << (i - 1))][i - 1]);
	}
}

int query(int l, int r) {
	if(l > r) return 0x3f3f3f3f;
	int k = lg2[r - l + 1];
	return min(st[l][k], st[r - (1 << k) + 1][k]);
}

signed main() {
	ios :: sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin >> n >> m;
	for(int i = 1; i <= m; i ++ ) {
		int l, r; cin >> l >> r;
		rp[l].push_back(r);
		lp[r].push_back(l);
		mp[make_pair(l, r)] ++ ;
	}
	for(int i = 1; i <= n; i ++ ) {
		sort(rp[i].begin(), rp[i].end());
		sort(lp[i].begin(), lp[i].end());
	}
	init();
	cin >> q;
	for(int i = 1; i <= q; i ++ ) {
		int s, t; cin >> s >> t;
		if(rp[s].empty() || lp[t].empty()) {
			cout << "No\n";
			continue;
		}
		int k = -1, d = -1, L, R, mid, p1, p2;
		L = 0, R = rp[s].size() - 1;
		while(L <= R) {
			mid = L + R >> 1;
			if(rp[s][mid] <= t) L = mid + 1, k = rp[s][mid], p1 = mid;
			else R = mid -1;
		}
		L = 0, R = lp[t].size() - 1;
		while(L <= R) {
			mid = L + R >> 1;
			if(lp[t][mid] >= s) R = mid - 1, d = lp[t][mid], p2 = mid;
			else L = mid + 1;
		}
		if(k == -1 || d == -1 || k < d - 1) cout << "No\n";
		else if(k == t && d == s && mp[{s, t}] == 1) {
    	bool ok = false;
    	if(p1 > 0 && rp[s][p1 - 1] >= d - 1) ok = true;
    	if(p2 < (int)lp[t].size() - 1 && lp[t][p2 + 1] <= k + 1) ok = true;
    	if(query(s + 1, t - 1) < t) ok = true;
    	cout << (ok ? "Yes" : "No") << '\n';
		}
		else cout << "Yes\n";
	}
	return 0;
}

```

---

### 题解 8：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：azky2026（UID 1534256）
- 发布时间：2026-05-11 08:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gybz7b6f

## 题意

  在 $1\sim N$ 的范围内有 $M$ 块布，每块布恰好覆盖一个连续区间，有 $Q$ 个查询，每个查询询问：对于某个区间，有没有恰好两块布可以覆盖整个区间（允许重叠）。
## 思路

什么时候会判 `Yes`？先把问题拆成两种情况想。

**情况一：有一块布直接就是 $[S, T]$。**

那第二块布随便选一个完全落在区间里的就行。所以要看 $[S, T]$ 里面到底有多少块布，如果 $\ge 2$ 块就 `Yes`。

统计一个区间内包含了多少布，这是个经典二维偏序，直接上莫队。维护当前区间 $[ql, qr]$，每次移动端点时，看看以这个端点为左/右端点的布的另一端是不是也在区间内，是就加上。

**情况二：两块布一左一右拼起来。**

想让覆盖范围最大，贪心地选：左端点在 $S$ 的布里挑右端点最远的，右端点在 $T$ 的布里挑左端点最靠左的。如果右边那块能接上左边那块——也就是 $R_{\max} \ge L_{\min} - 1$——就能拼出 $[S, T]$。中间有重叠无所谓。

二分找到这两个极值，判一下就行。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

vector<int> blk;

struct Query {
    int l, r, id;
    bool operator<(const Query& x) const {
        if (blk[l] != blk[x.l]) return blk[l] < blk[x.l];
        return (blk[l] & 1) ? r < x.r : r > x.r; // 奇偶排序
    }
};

vector<Query> que;
vector<unordered_set<int>> e;
vector<vector<int>> c, d;
vector<pair<int, int>> quel;
vector<int> l, r, ans;
int n, m, k, q, ql = 1, qr = 0, sum = 0;

void addl(int x) {
    int idx = upper_bound(c[x].begin(), c[x].end(), qr) - c[x].begin();
    sum += idx;
}

void addr(int x) {
    int idx = upper_bound(d[x].begin(), d[x].end(), ql - 1) - d[x].begin();
    sum += (int)d[x].size() - idx;
}

void dell(int x) {
    int idx = upper_bound(c[x].begin(), c[x].end(), qr) - c[x].begin();
    sum -= idx;
}

void delr(int x) {
    int idx = upper_bound(d[x].begin(), d[x].end(), ql - 1) - d[x].begin();
    sum -= (int)d[x].size() - idx;
}

signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);

    cin >> n >> m;
    k = sqrt(n);
    e.resize(n + 1);
    l.resize(m + 1);
    r.resize(m + 1);
    c.resize(n + 1);
    d.resize(n + 1);
    blk.resize(n + 1);

    for (int i = 1; i <= m; i++) {
        cin >> l[i] >> r[i];
        e[l[i]].insert(r[i]);
        c[l[i]].push_back(r[i]);
        d[r[i]].push_back(l[i]);
    }
    for (int i = 1; i <= n; i++) {
        sort(c[i].begin(), c[i].end());
        sort(d[i].begin(), d[i].end());
        blk[i] = (i - 1) / k + 1;
    }

    cin >> q;
    ans.resize(q + 1);
    que.resize(q + 1);
    quel.resize(q + 1);
    for (int i = 1; i <= q; i++) {
        cin >> que[i].l >> que[i].r;
        quel[i] = {que[i].l, que[i].r};
        que[i].id = i;
    }
    sort(que.begin() + 1, que.end());

    for (int i = 1; i <= q; i++) {
        while (qr < que[i].r) addr(++qr);
        while (ql > que[i].l) addl(--ql);
        while (qr > que[i].r) delr(qr--);
        while (ql < que[i].l) dell(ql++);
        ans[que[i].id] = sum; // 完全落在区间内的布料数量
    }

    for (int i = 1; i <= q; i++) {
        auto [L, R] = quel[i];

        // 情况一：存在 [L,R] 这块布，且内部还有至少一块
        if (e[L].count(R) && ans[i] > 1) {
            cout << "Yes\n";
            continue;
        }

        // 情况二：两块布拼接
        if (c[L].empty() || d[R].empty()) {
            cout << "No\n";
            continue;
        }

        int idx1 = lower_bound(c[L].begin(), c[L].end(), R) - c[L].begin() - 1;
        if (idx1 < 0) { cout << "No\n"; continue; }

        int idx2 = upper_bound(d[R].begin(), d[R].end(), L) - d[R].begin();
        if (idx2 == (int)d[R].size()) { cout << "No\n"; continue; }

        if (c[L][idx1] < d[R][idx2] - 1)
            cout << "No\n";
        else
            cout << "Yes\n";
    }
    return 0;
}
```

算法时间复杂度为 $\Theta(n\sqrt{n}\log n)$。

---

### 题解 9：AT_abc457_e 解题报告

- 作者：jinhungqian（UID 1279572）
- 发布时间：2026-05-10 21:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9zzpaet4

# AT_abc457_e 解题报告

作者提示：**相接**定义为 $x \ge y$，或两者刚好相邻。

## 形式化题面

给你 $n$ 个格子和 $m$ 块布，第 $i$ 块布覆盖 $[l_i,r_i]$ 这个区间。

回答 $q$ 个问题，第 $i$ 个问题给出 $s_i$ 和 $t_i$，让你求出能否用两块布恰好覆盖 $[s_i,t_i]$ 这个区间，而不覆盖其他任何格子。

## 分析

这两块布的覆盖可以分为两种情况：

1. 一个覆盖 $[s,x]$，另一个覆盖 $[y,t]$，还需满足 $x$ 与 $t$ **相接**（不是单纯的符号关系）。~~我就是因为这个找半天没找出来。~~

2. 有一个区间直接覆盖 $[s,t]$，直接找出另一个区间被 $[s,t]$ 包含即可。

   

### 判断

   对于第一种情况，我们要找出 $x$ 在小于等于 $t$ 的情况下的最大值和 $y$ 在大于等于 $s$ 下的最小值，若被查到的都是一个区间，就说明该区间就是 $[s,t]$。可以直接判断有没有另一个区间被 $[s,t]$ 包含，不然就判断是否相接。

## 算法分析

   

找在这些约束条件下的最大值可以直接用二分写。

至于包含，只要枚举开始编号即可。

## 算法复杂度

$O(m+qn\log m)$。

~~很丑。~~

## 代码

``` cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
#define fastio ios::sync_with_stdio(0);cin.tie(0),cout.tie(0)
#define endl "\n"
const int N=2e5+5;
int n,m,q;
struct ridx{
	int to,idx;
};
vector<ridx> ltor[N],rtol[N];
bool cmp1(ridx x,ridx y){
	return x.to<y.to;
}
bool cmp2(ridx x,ridx y){
	return x.to>y.to;
}
bool bh(int s,int t){
	int cnt=0;
	for(int i=s;i<=t;i++){
		if(ltor[i].empty()) continue;
		int ans=-1;
		int l,r;
		l=0,r=ltor[i].size()-1;
		while(l<=r){
			int mid=(l+r)>>1;
			if(ltor[i][mid].to<=t){
				ans=mid;
				l=mid+1;
			}
			else{
				r=mid-1;
			}
		}
		ans++;
		cnt+=ans;
		if(cnt>1){
			return true;
		}
	}
	return false;
}
bool query(int s,int t){
	if(ltor[s].empty()||rtol[t].empty()){
		return false;
	}
	int totj=-1,totans,totid;
	int l,r;
	l=0,r=ltor[s].size()-1;
	while(l<=r){
		int mid=(l+r)>>1;
		if(ltor[s][mid].to<=t){
			totj=mid;
			l=mid+1;
		}
		else{
			r=mid-1;
		}
	}
	if(totj==-1) return false;
	totans=ltor[s][totj].to;
	totid=ltor[s][totj].idx;
	int tosj=-1,tosans,tosid;
	l=0,r=rtol[t].size()-1;
	while(l<=r){
		int mid=(l+r)>>1;
		if(rtol[t][mid].to>=s){
			tosj=mid;
			l=mid+1;
		}
		else{
			r=mid-1;
		}
	}
	if(tosj==-1) return false;
	tosans=rtol[t][tosj].to;
	tosid=rtol[t][tosj].idx;
	if(totid==tosid){
		return bh(s,t);
	}
	return totans>=tosans-1;
}
int main(){
	fastio;
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int l,r;
		cin>>l>>r;
		ltor[l].push_back({r,i});
		rtol[r].push_back({l,i});
	}
	for(int i=1;i<=n;i++){
		if(!ltor[i].empty()){
			sort(ltor[i].begin(),ltor[i].end(),cmp1);
		}
		if(!rtol[i].empty()){
			sort(rtol[i].begin(),rtol[i].end(),cmp2);
		}
	}
	cin>>q;
	while(q--){
		int s,t;
		cin>>s>>t;
		if(query(s,t)){
			cout<<"Yes\n";
		}
		else{
			cout<<"No\n";
		}
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：Shellchen（UID 935896）
- 发布时间：2026-05-10 19:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/aswuzjfr

分类讨论。对于每个询问 $[l,r]$：

- 如果有一块恰好是 $[l,r]$ 的布：判断是否有布被它包含，如果有就是 `Yes`，没有就用下一种情况的方法。
- 如果没有恰好是 $[l,r]$ 的布：找到以 $r$ 结尾，且开头在 $l$ 右边且最大的一块布，判断是否有一块 $l$ 开头，且结尾跨过这块布的布。注意刚好贴着也算。

第一种情况就是一个二维偏序，但是只需要判断是否被偏序，按左端点排序后记录右端点最小值即可。第二种情况对每个点开两个 `vector`，分别记录左 / 右端点是该值的布的右 / 左端点，查询时二分即可。复杂度 $O(q \log m)$。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define lowbit(x) ((x)&(-(x)))
const int N=3e5+10,mod=998244353;
vector<int>ll[N],rr[N];
map<pair<int,int>,bool>px;
vector<pair<int,int>>vec;
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		int l,r;
		cin>>l>>r;
		vec.push_back({l,r});
		ll[l].push_back(r);
		rr[r].push_back(l);
	}
	sort(vec.begin(),vec.end(),greater<pair<int,int>>());
	int mn=1e18;
	for(auto v:vec)
	{
		if(v.se>=mn) px[v]=1;
		mn=min(mn,v.se);
	}
	for(int i=1;i<=n;i++)
	{
		sort(ll[i].begin(),ll[i].end());
		sort(rr[i].begin(),rr[i].end());
	}
	int q;
	cin>>q;
	while(q--)
	{
		int l,r;
		cin>>l>>r;
		if(!rr[r].size()||!ll[l].size())
		{
			cout<<"No\n";
			continue;
		}
		auto itl=lower_bound(rr[r].begin(),rr[r].end(),l);
		if(itl==rr[r].end())
		{
			cout<<"No\n";
			continue;
		}
		int tl=*itl;
		if(tl==l&&px[{l,r}])
		{
			cout<<"Yes\n";
			continue;
		}
		int fl=lower_bound(ll[l].begin(),ll[l].end(),tl-1)-ll[l].begin(),fr=lower_bound(ll[l].begin(),ll[l].end(),r+1)-ll[l].begin()-1;
		if(fl>fr||(fl==fr&&tl==l&&ll[l][fl]==r)) cout<<"No\n";
		else cout<<"Yes\n";
	}
	return 0; 
}
```
:::

---

### 题解 11：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：SharkTree（UID 1747567）
- 发布时间：2026-05-10 14:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fol39d5m

## 思路

提供一种在线做法。

### 思路概述

显然对于一个询问，选出的两块布必然满足：

- 有一块布左端点为 $S$
- 有一块布右端点为 $T$

可以先找出这样的两块布，再判断它们能否铺满整个区间。

### 预处理

用两个相同的数组存每一块布，其中一个以左端点为第一关键字，右端点为第二关键字升序排序，记为 `a`，另一个以右端点为第一关键字，左端点为第二关键字升序排序，记为 `b`。

接着对 `a` 数组预处理出一个 `minR` 数组，表示从第 $i$ 块布开始，所有布中最小的右端点值。

### 查询

首先在 `a` 数组里二分出所有左端点为 $S$ 的布，从中选出右端点 $\le T$ 且最大的那块布。

记该块布右端点为 $r_a$，编号为 `ida`。

同理在 `b` 数组里二分出所有右端点为 $T$ 的布，从中选出左端点 $\ge S$ 且最小的那块布。

记该块布左端点为 $l_b$，编号为 `idb`。

如果没有这样的区间，直接输出 `No`。

接下来分两种情况~~大~~讨论。

1. `ida`$\ne$`idb` 这时只需判断两块布之间有没有缝隙，即 $l_b \le r_a+1$ 即可。
2. `ida`=`idb` 这时还得再找一块布，有三种情况，左端点为 $S$，右端点为 $T$，或者左右端点都不到 $S$ 和 $T$，可以利用 `minR` 数组快速判断。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define For(i,j,k) for(int i=j;i<=k;i++)
#define Fro(i,j,k) for(int i=j;i>=k;i--)
#define pb push_back
using namespace std;
const int N=2e5+10;
struct node{int l,r,id;};
bool cmpa(node x,node y){
    if(x.l==y.l) return x.r<y.r;
    return x.l<y.l;
}
bool cmpb(node x,node y){
    if(x.r==y.r) return x.l<y.l;
    return x.r<y.r;
}
node a[N],b[N];
int n,m,q,s,t,minR[N];
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin>>n>>m;
    For(i,1,m){
        cin>>a[i].l>>a[i].r;
        a[i].id=i;
        b[i]=a[i];
    }
    sort(a+1,a+m+1,cmpa);
    sort(b+1,b+m+1,cmpb);
    minR[m]=a[m].r;
    Fro(i,m-1,1) minR[i]=min(a[i].r,minR[i+1]);
    cin>>q;
    For(qid,1,q){
        cin>>s>>t;
        int bg=lower_bound(a+1,a+m+1,s,[](const node&x,int v){return x.l<v;})-a;
        int ed=upper_bound(a+1,a+m+1,s,[](int v,const node&x){return v<x.l;})-a;
        int idxA=-1,rA=-1,idA=-1;
        if(bg<ed){
            int pos=upper_bound(a+bg,a+ed,t,[](int v,const node&x){return v<x.r;})-a;
            if(pos!=bg){
                idxA=pos-1;
                rA=a[idxA].r;
                idA=a[idxA].id;
            }
        }
        if(idA==-1){cout<<"No\n";continue;}
        int bg2=lower_bound(b+1,b+m+1,t,[](const node&x,int v){return x.r<v;})-b;
        int ed2=upper_bound(b+1,b+m+1,t,[](int v,const node&x){return v<x.r;})-b;
        int idxB=-1,lB=-1,idB=-1;
        if(bg2<ed2){
            int pos=lower_bound(b+bg2,b+ed2,s,[](const node&x,int v){return x.l<v;})-b;
            if(pos!=ed2){
                idxB=pos;
                lB=b[idxB].l;
                idB=b[idxB].id;
            }
        }
        if(idB==-1){cout<<"No\n";continue;}
        if(idA!=idB) cout<<(lB<=rA+1?"Yes\n":"No\n");
        else{
            bool ok=0;
            if(idxA>bg) ok=1;//还有左端点为S，右端点<=T的布
            else if(idxB+1<ed2) ok=1;//还有右端点为T，左端点>=S的布
            else{
                int p=lower_bound(a+1,a+m+1,s+1,[](const node&x,int v){return x.l<v;})-a;
                if(p<=m&&minR[p]<=t-1) ok=1;//利用minR数组判断是否存在落在[S+1,T-1]区间中的布
            }
            cout<<(ok?"Yes\n":"No\n");
        }
    }
    return 0;
}
```

---

### 题解 12：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：CommandSR（UID 844860）
- 发布时间：2026-05-10 13:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5w75wya3

## Solution

感觉实现细节挺多的。

需要选恰好两个区间覆盖区间 $[l,r]$，发现只有以下两种情况：

- 选一条左端点在 $l$，右端点 $\le r$ 的线段，再选一条右端点在 $r$，左端点 $\ge l$ 的线段，要求两者相交。

- 选一条左端点在 $l$，右端点在 $r$ 的线段，再选一条线段包含于 $[l,r]$。

对于第一种情况，预处理时把左端点在 $l$ 的线段都插进 $l$ 对应的 vector，查询时在里面二分出最后一个右端点 $\le r$ 的线段。同理找出另一条线段，如果两者有交就满足条件。

对于第二种情况，用 map 检查是否存在一条线段刚好是 $[l,r]$，然后查是否有包含在其中的区间。

查包含的区间的方法是所有线段按左端点排序，然后二分出第一个线段满足 $L_i\ge l$，查 $R_i$ 的后缀最小值是否 $\le r$ 即可。

corner 有点多，二分查不到的时候都是无解。

[提交记录](https://atcoder.jp/contests/abc457/submissions/75651788)

---

### 题解 13：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-05-10 13:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/56nlxefl

超级大肘二分题。

对于每组询问分类讨论：

- 若 $M$ 块布里存在区间 $[S_i,T_i]$，则只要存在另一个区间满足其被 $[S_i,T_i]$ 包含即可。
- 反之，则必定要存在区间 $[S_i, x]$ 与 $[y,T_i]$，满足 $x < T_i,y > S_i,x + 1 \ge y$，这样可以刚好覆盖 $[S_i,T_i]$ 且不覆盖别的格子。

对于第一种情况，为了防止对 $[S_i,T_i]$ 重复计数，先利用 map 记录 $[S_i,T_i]$ 的区间个数，如果 $\ge 2$ 输出 `Yes`，反之再二分找出是否存在以 $S_i$ 为左端点且右端点 $\le T_i$ 的区间，如果存在那么输出 `Yes`，反之用 ST 表求出所有左端点属于区间 $[S_i + 1, T_i]$ 的区间的最小右端点，如果其 $\le T_i$ 也输出 `Yes`。

对于第二种情况，开 $2 \times N$ 个 vector 存所有左端点为 $L$ 的区间的右端点，以及所有右端点为 $R$ 的区间的左端点，每个 vector 内部分别排序，对于每组询问二分一个最大的符合条件 $x < T_i$ 的 $x$ 和一个最小的符合条件 $y > S_i$ 的 $y$，检查是否满足 $x + 1 \ge y$ 即可。

时间复杂度 $O(n \log n)$。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
#define pii pair<int, int>
using namespace std;
const int maxn = 2e+5 + 5, inf = 1e17;
int n, m, q;
vector<int> l[maxn], r[maxn];
map<pii, int> st;
int lg2[maxn];
int mn[maxn][20];
inline int find_l(int L, int R) {
    int ll = 0, rr = l[L].size() - 1, res = -1;
    while (ll <= rr) {
        int mid = (ll + rr) / 2;
        if (l[L][mid] < R) {
            res = l[L][mid];
            ll = mid + 1;
        } else rr = mid - 1;
    }
    return res;
}
inline int find_r(int L, int R) {
    int ll = 0, rr = r[R].size() - 1, res = -1;
    while (ll <= rr) {
        int mid = (ll + rr) / 2;
        if (r[R][mid] > L) {
            res = r[R][mid];
            rr = mid - 1;
        } else ll = mid + 1;
    }
    return res;
}
inline int query(int l, int r) {
    if (l > r) return inf;
    int d = lg2[r - l + 1];
    return min(mn[l][d], mn[r - (1ll << d) + 1][d]);
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    for (int i = 1; i <= m; i++) {
        int x, y;
        cin >> x >> y;
        l[x].push_back(y), r[y].push_back(x);
        st[{x, y}]++;
    }
    for (int i = 1; i <= n; i++) {
        sort(l[i].begin(), l[i].end());
        sort(r[i].begin(), r[i].end());
        if (!l[i].empty()) mn[i][0] = l[i][0];
        else mn[i][0] = inf;
    }
    for (int i = 2; i <= n; i++) lg2[i] = lg2[i >> 1] + 1;
    for (int j = 1; (1ll << j) <= n; j++) {
        for (int i = 1; i + (1ll << j) - 1 <= n; i++) {
            mn[i][j] = min(mn[i][j - 1], mn[i + (1ll << (j - 1))][j - 1]);
        }
    }
    cin >> q;
    while (q--) {
        int L, R, x = -1, y = -1;
        cin >> L >> R;
        x = find_l(L, R), y = find_r(L, R);
        if (st.count({L, R})) {
            int cnt = (x != -1) + st[{L, R}];
            if (cnt >= 2) {
                cout << "Yes" << '\n';
                continue;
            }
            if (query(L + 1, R) <= R) {
                cout << "Yes" << '\n';
                continue;
            }
        }
        // cout << "x: " << x << " y: " << y << '\n';
        if (x == -1 || y == -1) {
            cout << "No" << '\n';
            continue;
        }
        if (x + 1 >= y) cout << "Yes" << '\n';
        else cout << "No" << '\n';
    }
    return 0;
}
```

:::
[submission](https://atcoder.jp/contests/abc457/submissions/75653496)

---

### 题解 14：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：_Yonder_（UID 696078）
- 发布时间：2026-05-10 11:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7td8imn2

先找到 $L_i=S\land R_i\le T$ 的 $R_i$ 分别为最大次大的 $i$。再找到 $R_i=T\land L_i\ge S$ 的 $L_i$ 分别为最小次小的 $i$。用 ```vector``` 加二分就行了。

要么就是一个 $L_i=S\land R_i=T$，一个 $S\le L_i\le R_i\le T$。那么你考虑维护 $p_k$ 表示 $L_i=k\sim n$ 时最小的 $R_i$ 的 $i$，当 $p_l,p_{l+1}\le T$ 时就可以加入 $p_l$ 或 $p_{l+1}$。

然后暴力组合这几个线段判断就行了。

---

### 题解 15：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：Karmallis（UID 1760930）
- 发布时间：2026-05-10 21:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bzylnqv4

我们有两种情况，第一种是可以从两个端点分别扩展一张布，第二种则是有一整张布覆盖了整个区间，然后剩下的一张布可以在区间中随便选一张。

对于第一种情况，我们考虑用排序过的数组（此处直接用了 `set`）把布离散化到端点上，在计算的时候分别对于左端点和右端点对布求前驱后缀，贪心地选取能选的最长的两张布然后算一下能不能覆盖；

对于第二种情况，我们直接糊一个二维数点上去即可。

::::success[AC Code]
```cpp
#include<bits/stdc++.h>
using namespace std;mt19937_64 rnd(time(0));using uint=unsigned int;using ll=long long;using ull=unsigned long long;using dl=__int128;
#define lowbit(x) ((x)&-(x))

template<int N,int rclim> struct tree{
	vector<int> tr;
	bool hasrc;
	void insert(int x){
		if(hasrc){
			for(;x<N;x+=lowbit(x)) tr[x]++;
		}
		else{
			tr.insert(upper_bound(tr.begin(),tr.end(),x),x);
			if(tr.size()<rclim) return;
			hasrc=1;
			auto tmp=move(tr);
			tr.assign(N,0);
			for(auto y:tmp) insert(y);
		}
	}
	void erase(int x){
		if(hasrc){
			for(;x<N;x+=lowbit(x)) tr[x]--;
		}
		else{
			tr.erase(lower_bound(tr.begin(),tr.end(),x));
		}
	}
	int sum(int x){
		if(hasrc){
			int res=0;
			for(;x;x-=lowbit(x)) res+=tr[x];
			return res;
		}
		else{
			return upper_bound(tr.begin(),tr.end(),x)-tr.begin();
		}
	}
};

constexpr ull B=1428571,I=9964865885124592595ull;
constexpr ll inf=0x3f3f3f3f3f3f3f3f;
constexpr int N=2e5+9,R=998244353,rclim=384;
int n,m,qq,ql,qr,pa[N],sz[N],de[N],hf[N],mxd,disc[N],top[N],low[N],in[N];
ll ans,a[N],b[N],c[N];
basic_string<int> adj[N],bdj[N],ndj[N];
stack<int> stk;
queue<int> q;

multiset<ll> rc[N],lc[N];
map<int,int> vis[N];

tree<N,rclim> tr[N];

void insert(int x,int y){
	for(;x<N;x+=lowbit(x)) tr[x].insert(y);
}

void erase(int x,int y){
	for(;x<N;x+=lowbit(x)) tr[x].erase(y);
}

int sum(int x,int y){
	int res=0;
	for(;x;x-=lowbit(x)) res+=tr[x].sum(y);
	return res;
}

int sum(int l,int r,int x,int y){
	return sum(r,y)-sum(l-1,y)-sum(r,x-1)+sum(l-1,x-1);
}

signed main(){
	cin.tie(0)->sync_with_stdio(0);
	for(auto& at:lc) at.insert(inf),at.insert(-inf);
	for(auto& at:rc) at.insert(inf),at.insert(-inf);
	cin>>n>>m;
	for(int i=1,l,r;i<=m;i++){
		cin>>l>>r;
		rc[l].insert(r);
		lc[r].insert(l);
		insert(l,r);
		vis[l][r]=1;
	}
	cin>>qq;
	for(int i=1,l,r;i<=qq;i++){
		cin>>l>>r;
		if(vis[l][r]){
			erase(l,r);
			if(sum(l,r,l,r)) cout<<"Yes\n";
			else cout<<"No\n";
			insert(l,r);
		}
		else{
			ll la=*prev(rc[l].upper_bound(r));
			ll ra=*lc[r].lower_bound(l);
			if(ra>r||la<l) cout<<"No\n";
			else if(ra<=la+1) cout<<"Yes\n";
			else cout<<"No\n";
		}
	}
	return 0;
}
```

::::

---

### 题解 16：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：W_C_B_H（UID 527300）
- 发布时间：2026-05-10 13:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8rza6gku

首先注意到若询问 $[S_q,T_q]$ 有解，则满足条件的两块布一定是以下两种情况之一：

- 一块布为 $[S_q,x]$，另一块布为 $[y,T_q]$，其中 $S_q<x,y<T_q$ 且 $x\ge y-1$（样例 1 的第一个询问属于该情况）；
- 一块布为 $[S_q,T_q]$，另一块布为 $[S_q,T_q]$ 的子区间（样例 1 的第三个询问属于该情况）。

对于第一种情况，我们维护两个集合：$A_i$ 表示左端点为 $i$ 的所有布的右端点集合，$B_i$ 表示右端点为 $i$ 的所有布的左端点集合。显然贪心地选择「左端点为 $S_q$ 且右端点 $<T_q$ 的布中右端点最大者」和「右端点为 $T_q$ 且左端点 $>S_q$ 的布中左端点最小者」最有可能满足条件，故可以使用 `set` 维护，`lower_bound` 查询。

对于第二种情况，其等价于「左端点为 $S_q$ 的布中存在一块右端点为 $T_q$ 的布」且「存在至少两块包含于 $[S_q,T_q]$ 的布」，其中前者可以利用前面的 `set`（$A_{S_q}$）的 `find` 函数。如果将每一块布根据端点坐标抽象为坐标系上的点 $(L_i,R_i)$，则后者相当于「存在至少两个点的 $x$ 坐标 $\ge S_q$ 且 $y$ 坐标 $\le T_q$」，问题转化为二维偏序，于是我们可以离线处理。具体地，将抽象出的点按 $R_i$ 升序排序，将子询问「$x$ 坐标 $\ge S_q$ 且 $y$ 坐标 $\le T_q$ 的点的数量」按 $T_q$ 升序排序；遍历 $t=1\sim N$，使用树状数组维护一个序列，其中第 $j$ 个位置表示「目前 $x$ 坐标等于 $j$ 的点的数量」，每次插入所有 $y$ 坐标等于 $t$ 的点，并回答所有 $T_q=t$ 的询问。

总复杂度 $O(M\log M+Q(\log N+\log M+\log Q))$，总之能过。

[Submission](https://atcoder.jp/contests/abc457/submissions/75688019) & Code：

```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define pii pair<int, int>
#define fi first
#define se second
const int N = 200005;
struct node {
    int id, s, t, ans;
} c[N];
int n, m, l[N], r[N], q, bit[N];
pii d[N];
set<int> a[N], b[N];
void add(int x, int k) { for (; x <= n; x += x & -x) bit[x] += k; }
int query(int x) {
    int ret = 0;
    for (; x; x -= x & -x) ret += bit[x];
    return ret;
}
signed main() {
    cin >> n >> m;
    for (int i = 1; i <= m; i++) {
        cin >> l[i] >> r[i];
        a[l[i]].insert(r[i]);
        b[r[i]].insert(l[i]);
        d[i] = {l[i], r[i]};
    }
    sort(d + 1, d + 1 + m, [](pii x, pii y){ return x.se < y.se; });
    cin >> q;
    for (int i = 1; i <= q; i++) {
        c[i].id = i;
        cin >> c[i].s >> c[i].t;
    }
    sort(c + 1, c + 1 + q, [](node x, node y){ return x.t < y.t; });
    for (int i = 1, j = 1; i <= m && j <= q; i++) {
        add(d[i].fi, 1);
        if (i == m || d[i + 1].se ^ d[i].se) {
            for (; j <= q && c[j].t <= d[i].se; j++) {
                c[j].ans = i - query(c[j].s - 1);
            }
        }
    }
    sort(c + 1, c + 1 + q, [](node x, node y){ return x.id < y.id; });
    for (int i = 1; i <= q; i++) {
        auto it1 = a[c[i].s].lower_bound(c[i].t);
        auto it2 = b[c[i].t].lower_bound(c[i].s);
        if (it1 != a[c[i].s].begin() && it2 != b[c[i].t].end() && *prev(it1) - *it2 >= -1) puts("Yes");
        else if (a[c[i].s].find(c[i].t) != a[c[i].s].end() && c[i].ans >= 2) puts("Yes");
        else puts("No");
    }
    return 0;
}
```

---

### 题解 17：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：Ashankamiko（UID 1101262）
- 发布时间：2026-05-10 11:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tegegimb

这题不是个纯二分吗？怎么做出来的人那么少？还有，这标签都啥啊，线段树、树状数组？~~这题其实很水的。~~
## 思路
首先，很容易想到要找到两个区间能覆盖 $[S_q,T_q]$ 有这几种情况：
- 直接有 $2$ 个及以上的区间能直接覆盖 $[S_q,T_q]$，白给。当然，大多数情况都不会像这样。
- 这两个区间肯定得覆盖到 $S_q$ 和 $T_q$，不然白费。因此直接在所有能刚好覆盖到其中一端的区间中找在 $[S_q,T_q]$ 间覆盖尽可能多的。
- 还有第三种情况，或许某一个区间都不覆盖两端？那就说明肯定有一个区间得完整覆盖，所以这种情况就相当于只有 $1$ 个区间能刚好覆盖 $[S_q,T_q]$。很容易想到找右端点尽可能小的，那么直接找所有左端点在 $S_q$ 右边的区间中右端点最小的，判断在不在 $[S_q,T_q]$ 间就行。同时也需要像第二种情况那样讨论。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define in cin
#define out cout
#define int long long
#define ios ios::sync_with_stdio(false), in.tie(nullptr), out.tie(nullptr)
const int N = 2e5 + 5;
vector <int> l[N], r[N];
map <pair <int, int>, int> cnt;
int n, m, suf[N];
void solve() {
	int s, t;
	in >> s >> t;
	if (cnt[{s, t}] >= 2) {
		out << "Yes\n";
		return;
	}
	if (cnt[{s, t}] == 1) {
		if (l[s].size() && l[s][0] < t) out << "Yes\n";
		else if (r[t].size() && r[t].back() > s) out << "Yes\n";
		else if (suf[s + 1] < t) out << "Yes\n";
		else out << "No\n";
		return;
	}
	auto itl = upper_bound(l[s].begin(), l[s].end(), t), itr = lower_bound(r[t].begin(), r[t].end(), s);
	if (itl == l[s].begin() || itr == r[t].end()) {
		out << "No\n";
		return;
	}
	itl--;
	if (*itl >= *itr - 1) out << "Yes\n";
	else out << "No\n";
}
signed main() {
	ios;
	in >> n >> m;
	while (m--) {
		int x, y;
		in >> x >> y;
		l[x].push_back(y), r[y].push_back(x), cnt[{x, y}]++;
	}
	for (int i = 1; i <= n; i++)
		sort(l[i].begin(), l[i].end()), sort(r[i].begin(), r[i].end());
	suf[n + 1] = LLONG_MAX;
	for (int i = n; i; i--)
		if (l[i].size()) suf[i] = min(suf[i + 1], l[i][0]);
		else suf[i] = suf[i + 1];
	int q;
	in >> q;
	while (q--) solve();
	return 0;
}
```

---

### 题解 18：abc457e

- 作者：Liyunze123（UID 816821）
- 发布时间：2026-05-10 10:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hme3ei16

分情况讨论。

若存在 $k$ 满足 $s_i=l_k$ 且 $t_i=r_k$，此时只需要找到另一条 $s_i \le l_j \le r_j \le t_i$ 的 $j$。

对于每个 $i$，维护 $lj=i$ 时最小的 $r_j$，即为 $f_i$，若 $(s_i,t_i]$ 中存在 $j$ 使得 $f_j \le t_i$，则答案为 `Yes`。可以用线段树或 ST 表维护。若 $l_j=s_i$ 的 $j$ 中，存在一个 $r_j < t_i$ 或两个 $r_j \le t_i$ 则答案为 `Yes`。均不满足则答案为 `No`。

若没有 $k$ 满足 $l_k=s_i$ 且 $r_k=t_i$，则在 $l_j=s_i$ 的 $j$ 中找到 $\le t_i$ 且最大的 $r_j$，记为 $A$，在 $r_j=t_i$ 的 $j$ 中找 $\ge s_i$ 且最小的 $l_j$，记为 $B$。若没有符合条件的 $A$ 或 $B$ 或 $A<B$，则答案为 `No`。否则答案为 `Yes`。

代码：
```
#include<bits/stdc++.h>
using namespace std;
int n,m,q,l,r,tr[800010];
vector<int>st[200010],ed[200010];
void add(int i,int l,int r,int k,int t){
	if(l==r){tr[i]=min(tr[i],t);return;}
	int m=(l+r)/2;
	if(k<=m)add(i*2,l,m,k,t);
	else add(i*2+1,m+1,r,k,t);
	tr[i]=min(tr[i],t);
}
int query(int i,int l,int r,int ql,int qr){
	if(ql>r||qr<l||ql>qr)return 0x3f3f3f3f;
	if(ql<=l&&qr>=r)return tr[i];
	int m=(l+r)/2;
	return min(query(i*2,l,m,ql,qr),query(i*2+1,m+1,r,ql,qr));
}
int find(int i,int j){
	if(!st[i].size())return 0;
	return st[i][lower_bound(st[i].begin(),st[i].end(),j)-st[i].begin()]==j;
}
int main(){
	scanf("%d%d",&n,&m),memset(tr,0x3f,sizeof(tr));
	for(int w=1;w<=m;w++)scanf("%d%d",&l,&r),st[l].push_back(r),ed[r].push_back(l);
	for(int w=1;w<=n;w++){
		sort(st[w].begin(),st[w].end()),sort(ed[w].begin(),ed[w].end());
		if(st[w].size())add(1,1,n,w,st[w][0]);
	}
	scanf("%d",&q);
	while(q--){
		scanf("%d%d",&l,&r);
		if(find(l,r)){
			int ans=query(1,1,n,l+1,r);
			if(ans<=r){printf("Yes\n");continue;}
			if(st[l].size()&&st[l][0]<r||st[l].size()>=2&&st[l][1]<=r)printf("Yes\n");
			else printf("No\n");
		}else{
			if(!st[l].size()||!ed[r].size()||st[l][0]>r||ed[r][ed[r].size()-1]<l)printf("No\n");
			else{
				int L=st[l][upper_bound(st[l].begin(),st[l].end(),r)-st[l].begin()-1],R=ed[r][lower_bound(ed[r].begin(),ed[r].end(),l)-ed[r].begin()];
				if(L+1>=R)printf("Yes\n");
				else printf("No\n");
			}
		}
	}
	return 0;
}
```

---

### 题解 19：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-05-10 21:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c1i2ulbc

## 题意简述
给定 $n$ 和 $m$ 以及 $m$ 个区间 $[l_i,r_i]$。有 $q$ 个询问，每次给出一个区间 $[s,e]$，问是否存在 $i$ 和 $j(i \ne j)$ 使得 $[l_i,r_i] \cup [l_j,r_j] = [s,e]$。

## 思路
对于查询 $[s,e]$，分两种情况讨论。

1. $m$ 个区间中存在 $[s,e]$。\
此时只需要存在另一个区间 $[l',r'] \subseteq [s,e]$ 即可，即完全包含于 $[s,e]$ 的区间数量至少 $2$ 个。
2. $m$ 个区间中不存在 $[s,e]$。\
考虑 $s$ 和 $e$ 两个位置，它们只能被诸如 $[s,r']$ 和 $[l',e]$ 的区间包含。我们只需要满足 $[s,r'] \cup [l',e] = [s,e]$，即 $r' \ge l' - 1$。为使条件尽可能满足，根据贪心的原理应取最大的 $r'$ 和最小的 $l'$。当然完全包含于 $[s,e]$ 的区间数量也要至少 $2$ 个。

设 $R_i$ 表示所有左端点为 $i$ 的区间右端点集合，$L_i$ 表示所有右端点为 $i$ 的区间左端点集合。

对于完全包含于 $[s,e]$ 的区间数量，我们可以将所有询问离线并按 $s$ 降序排序。每次 $s$ 从 $s'+1$ 变为 $s'$ 时添加所有 $R_{s'}$ 中的数，并对于所有查询左端点为 $s'$ 的查询算出 $[s',e']$ 中右端点的数量。我们需要实现单点加和区间查，可以使用树状数组维护。

对于第二种情况的 $l'$ 和 $r'$，可以将 $R_s$ 和 $L_e$ 预先排序后二分查找最大小于等于 $e$ 的 $r'$ 和最小大于等于 $s$ 的 $l'$。

若 $n,m,q$ 同阶，时间复杂度为 $O(n \log n)$，空间复杂度 $O(n)$。

## 代码
细节比较多，但整体难度不大。
```cpp
#include <bits/stdc++.h>
using namespace std;
int n, m, q;
vector<int> lp[200007];
vector<int> rp[200007];
int l, r;
struct qry {
  int s, e;
  int idx;
  qry(int _s = 0, int _e = 0, int i = 0) : s(_s), e(_e), idx(i) {}
  bool operator<(const qry &oth) const { return s > oth.s; }
} a;
vector<qry> qr[200007];
struct Fenwick {
  int val[200007];
#define lowbit(x) ((x) & -(x))
  void update(int x, int d) {
    while (x <= n) {
      val[x] += d;
      x += lowbit(x);
    }
  }
  int query(int x) {
    int ans = 0;
    while (x) {
      ans += val[x];
      x -= lowbit(x);
    }
    return ans;
  }
#undef lowbit
} t;
int cnt, mxr, mnl;
bitset<200007> ans;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> m;
  while (m--) {
    cin >> l >> r;
    rp[l].emplace_back(r);
    lp[r].emplace_back(l);
  }
  for (int i = 1; i <= n; i++) {
    sort(lp[i].begin(), lp[i].end());
    sort(rp[i].begin(), rp[i].end());
  }
  cin >> q;
  for (int i = 1; i <= q; i++) { // 离线
    cin >> a.s >> a.e;
    a.idx = i;
    qr[a.s].emplace_back(a);
  }
  for (int l = n; l >= 1; l--) { // 减少左端点
    for (auto r : rp[l]) // 添加所有区间右端点
      t.update(r, 1);
    for (auto &qu : qr[l]) {
      mxr = mnl = -1;
      cnt = t.query(qu.e);
      if (cnt < 2 || rp[qu.s].empty() || lp[qu.e].empty()) { // 一定无解情况
        ans[qu.idx] = false;
        continue;
      }
      auto it1 = upper_bound(rp[qu.s].begin(), rp[qu.s].end(), qu.e);
      if (it1 != rp[qu.s].begin()) // 注意特判边界
        mxr = *(--it1);
      else {
        ans[qu.idx] = false;
        continue;
      }
      auto it2 = lower_bound(lp[qu.e].begin(), lp[qu.e].end(), qu.s);
      if (it2 != lp[qu.e].end())
        mnl = *it2;
      else {
        ans[qu.idx] = false;
        continue;
      }
      ans[qu.idx] = mxr >= mnl - 1;
    }
  }
  for (int i = 1; i <= q; i++)
    cout << (ans[i] ? "Yes\n" : "No\n");
}
```

---

### 题解 20：题解：AT_abc457_e [ABC457E] Crossing Table Cloth

- 作者：_Frommyvalleyuphard_（UID 957205）
- 发布时间：2026-05-10 17:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2aqkq6lz

对于两个区间能完全覆盖一个区间 $[l,r]$，只有 $2$ 种情况。

第 $1$ 种，两个区间为 $[l,y]$ 和 $[x,r]$，且 $y≥x-1$。

第 $2$ 种，两个区间为 $[l,r]$ 和 $[x,y]$，且 $l≤x,y≤r$。

对于第 $1$ 种，我们需要去维护两个集合，选择左点为 $l$，右点尽量大的但不超过 $r$ 的，右边的同理，如果满足 $y≥x-1$ 即可，但如果 $y=r$ 且 $x=l$，则需要考虑是否为第 $2$ 种情况，因为可能在 $y=r,x=l$ 时选择的是同一个区间。

对于第 $2$ 种，我们分 $3$ 种情况。

第 $1$ 种，$x=l,y=r$，只需要判断 $[l,r]$ 这个区间是否出现 $≥2$ 次。

第 $2$ 种，$l＜x≤r,y=r$，只需要找出以 $r$ 为右点，最近的左点是否满足 $l＜x≤r$ 即可。

第 $3$ 种，其他，其他情况只需要满足区间的左端点在 $[l,r]$ 之间，且右端点 $＜r$即可，因为右端点一定不小于左端点。我们可以预处理 $[l,l+2^k-1]$ 为左点，右点的最小值，然后查询实现。

复杂度为 $O(n \log n)$ 级别。

代码：

```
#include<bits/stdc++.h>
using namespace std;
set<int> l[300000],r[300000];map<int,int> p[300000];int n,m,q,x,y,mdt[300000],st[300000][20],ri[300000],ge[300000];
int main(){
	cin>>n>>m;
	for(int j=0;j<n;j++){
		ri[j]=2147483647;ge[j]=-2147483647;
	}
	for(int j=0;j<m;j++){
		cin>>x>>y;x--;y--;l[x].insert(y);r[y].insert(x);ri[x]=min(ri[x],y);p[x][y]++;ge[y]=max(ge[y],x);
	}
	for(int j=0;j<n;j++){
		st[j][0]=ri[j];
	}
	for(int j=1;j<20;j++){
		for(int k=0;k<=n-(1<<j);k++){
			st[k][j]=min(st[k][j-1],st[k+(1<<j)/2][j-1]);
		}
	}
	for(int j=0;j<n;j++){
		l[j].insert(j-1);r[j].insert(j+1);
	}
	cin>>q;
	for(int j=0;j<q;j++){
		cin>>x>>y;x--;y--;
		set<int>::iterator a1=l[x].upper_bound(y),a2=r[y].lower_bound(x);a1--;
		int b1=*a1,b2=*a2;
		if(b1==x-1 || b2==y+1){
			cout<<"No\n";
		}else if(b1<b2-1){
			cout<<"No\n";
		}else if(b1==y && b2==x){
			int ca=-1;
			for(int k=0;k<20;k++){
				if(x+(1<<k)-1<=y){
					ca=k;
				}else{
					break;
				}
			}
			if(min(st[x][ca],st[y-(1<<ca)+1][ca])<y || p[x][y]>=2 || ge[y]>x){
				cout<<"Yes\n";
			}else{
				cout<<"No\n";
			}
		}else{
			cout<<"Yes\n";
		}
	}
}
```

---

