# AT_abc440_f [ABC440F] Egoism

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 二分, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc440_f

## 题目描述

在 AtCoder 牧场，马匹自己洗澡。有些马洗澡后会清理干净，有些马则会留下一地污渍。

这里有 $N$ 匹马，编号从 $1$ 到 $N$ 。第 $i$ 匹马（$1 \leq i \leq N$）的心情值是 $A_i$ ，整洁度是 $B_i$ （其中 $B_i$ 是 $1$ 或 $2$）。

晚上，$N$ 匹马各洗一次澡。设 $p_j$ 是在第 $j$ 回（$1 \leq j \leq N$）中洗澡的马的编号。马 $p_j$ 的满意度如下：

- 若 $j \geq 2$ ，则为马 $p_j$ 的心情值与马 $p_{j-1}$ 的整洁度的乘积。
- 若 $j = 1$ ，则为马 $p_j$ 的心情值。

在 $Q$ 天中，每天会给出一个询问，请按顺序处理。第 $k$ 天（$1 \leq k \leq Q$）的询问如下：

- 将马 $W_k$ 的心情值改为 $X_k$ ，整洁度改为 $Y_k$ （其中 $Y_k$ 为 $1$ 或 $2$）。修改后，如果可以任意决定 $N$ 匹马洗澡的顺序，求当晚 $N$ 匹马洗澡的最大可能总满意度。

## 输入格式

输入内容由标准输入提供，格式如下：

>$N$ $Q\\$
$A_1$ $B_1\\$
$\vdots\\$
$A_N$ $B_N\\$
$W_1$ $X_1$ $Y_1\\$
$\vdots\\$
$W_Q$ $X_Q$ $Y_Q$

## 输出格式

输出 $Q$ 行。第 $k$ 行（ $1 \leq k \leq Q$ ）应该包含第 $k$ 天的查询答案。

## 样例

### 样例输入 #1

```text
4 4
1 2
10 1
3 1
7 2
2 7 1
1 3 1
2 2 1
3 1000000 2
```

### 样例输出 #1

```text
32
27
18
2000015
```

### 样例输入 #2

```text
10 10
340019 2
598908 1
177330 2
575439 2
916653 2
451275 2
762769 2
36625 2
273231 2
367619 2
8 334230 2
8 835378 1
4 777076 2
6 61501 1
4 516395 1
4 35678 2
5 751493 1
3 815798 1
2 369777 2
5 941470 2
```

### 样例输出 #2

```text
9417616
10146681
10549955
9708906
8847525
8463663
7860112
8606740
8516097
9236070
```

## 提示

#### 样例解释 #1
对于第一天的查询，如果马匹按照 $3,1,4,2$ 的顺序洗澡，则每匹马的满意度如下：

- 马 $3$ 的满意度为 $3$
- 马 $1$ 的满意度为 $1 \times 1 = 1$
- 马匹 $4$ 的满意度为 $7 \times 2 = 14$
- 马 $2$ 的满意度是 $7 \times 2 = 14$

本例中的总满意度为 $32$ 。

对于第二天的查询，如果马匹按照 $4,2,1,3$ 的顺序洗澡，则每匹马的满意度如下：

- 马 $4$ 的满意度为 $7$
- 马 $2$ 的满意度是 $7 \times 2 = 14$
- 马匹 $1$ 的满意度为 $3 \times 1 = 3$
- 马 $3$ 的满意度是 $3 \times 1 = 3$

本例中的总满意度为 $27$。

对于第三天的查询，如果马匹按照 $4,3,2,1$ 的顺序洗澡，则总满意度为 $18$。

对于第四天的查询，如果马匹洗澡的顺序为 $4,3,1,2$ ，则总满意度为 $2000015$。

#### 数据范围
- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq A_i \leq 10^6$ 
- $B_i$ 是 $1$ 或 $2$。
- $1 \leq W_k \leq N$ 
- $1 \leq X_k \leq 10^6$
- $Y_k$ 是 $1$ 或 $2$。
- 所有输入值均为整数。

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：ABC440F 题解

- 作者：Danielcdo（UID 971103）
- 发布时间：2026-01-10 21:40
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/2lvr6yxl

### 前言
最近在刷 ds，赛时遇到了这题，也算是缘分吧。

### 初步分析
首先，我们需要知道什么样的顺序是最优的，通过观察价值计算方法可知，总价值可以表示为 $sum+s$，其中 $sum$ 表示马的总心情和（这对于不同顺序来说是定值），$s$ 表示我们选择贡献翻倍的马的心情和（因为每只马的贡献为心情乘上一个系数 1 或 2）。

### 发现结论

接着，考虑什么样的马集合满足集合内都可以贡献翻倍，说明这些马前面都有一个清洁度为 2 的马。假设集合中有 $x$ 个清洁度为 1 的马，$y$ 个清洁度为 2 的马，所有马中有 $cnt$ 个清洁度为 2 的马：

那么考虑排列集合中的马，由于我们想要使用的集合外部的清洁度 2 的马尽可能少，所以集合中 2 的马一定都会对它后面的马产生贡献。所以，集合中还没有受到贡献的马就还剩 $x$ 个，由于集合外 2 的马有 $cnt-y$ 个，所以需要满足 $x\le cnt-y$ 才能通过加入集合外的马使这 $x$ 只受到贡献。也就是需要满足 $x+y\le cnt$，由于要使 $s$ 最大，所以选择当前马中最大的 $cnt$ 只即可。

### 数据结构维护
由于操作有单点修改，前 $k$ 大查询，所以考虑使用权值线段树维护（甚至不用离散化）。普通的修改，使用线段树二分查询。

但是你这样写完后会发现过不了第一个样例的后两个查询，因为我们还少考虑了一个特殊情况。那就是当我们选的集合全是 2 的马时，这些马不可能都做成功翻倍贡献，其中一定有一只会做不了。因此，我们需要将这只马删掉，然后换另一只 1 的马加入集合。由于仍然要使答案最大，所以只需换下最小的 2 马，换上最大的 1 马即可。这里的方法很多，我甚至用了个 set 来找到最大的 1 马，显然做复杂了。总时间复杂度 $O(n \log n)$。

### 代码
线上比赛时间紧迫，码风不够美观，请见谅。
```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <queue>
#include <stack>
#include <map>
#include <vector>
#include <cmath>
#include <cstring>
#include <set>
#include <ctime>
#include <cstdlib>
#define int long long
using namespace std;
int read()
{
	char c=getchar();
	int f=1,x=0;
	while(c<'0'||c>'9')
	{
		if(c=='-') f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9')
	{
		x=(x<<1)+(x<<3)+(c^'0');
		c=getchar();
	}
	return x*f;
}
void print(int x)
{
	if(x<0)
	{
		putchar('-');
		x=-x;
	}
	if(x>9) print(x/10);
	putchar(x%10+'0');
}
const int N=2e5+5,M=1e6+5,inf=1e18;
int n,m,cnt,sum,res,a[N][2];
struct Segment_Tree
{
	int tr[M<<2],sum[M<<2],ct[M<<2],mn[M<<2];
	void update(int p,int s,int t,int x,int v,int o)
	{
		if(s==t)
		{
			tr[p]+=v;
			sum[p]+=v*s;
			ct[p]+=o;
			mn[p]=inf;
			if(tr[p]-ct[p]) mn[p]=s;
			return;
		}
		int mid=(s+t)>>1;
		if(x<=mid) update(p<<1,s,mid,x,v,o);
		else update(p<<1|1,mid+1,t,x,v,o);
		tr[p]=tr[p<<1]+tr[p<<1|1];
		sum[p]=sum[p<<1]+sum[p<<1|1];
		ct[p]=ct[p<<1]+ct[p<<1|1];
		mn[p]=min(mn[p<<1],mn[p<<1|1]);
	}
	pair<int,int> query(int p,int s,int t,int x)
	{
		if(s==t)
		{
			if(!ct[p]) res=min(res,s);
			return make_pair(x*s,min(ct[p],x));
		}
		int mid=(s+t)>>1;
		if(tr[p<<1|1]>=x)
		{
			return query(p<<1|1,mid+1,t,x);
		}
		pair<int,int> pr=query(p<<1,s,mid,x-tr[p<<1|1]);
		res=min(res,mn[p<<1|1]);
		return make_pair(sum[p<<1|1]+pr.first,pr.second+ct[p<<1|1]);
	}
}tr;
multiset<int> s;
signed main()
{
	for(int i=1;i<=4e6;i++) tr.mn[i]=inf;
	cin>>n>>m;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i][0]>>a[i][1];
		cnt+=a[i][1]-1;
		sum+=a[i][0];
		tr.update(1,1,1e6,a[i][0],1,2-a[i][1]);
		if(a[i][1]==1) s.insert(a[i][0]); 
	}
	while(m--)
	{
		int w,x,y;
		cin>>w>>x>>y;
		int o1=0,o2=0;
		if(a[w][1]==1)
		{
			auto it=s.lower_bound(a[w][0]);
			s.erase(it);
			o1--;
		}
		if(y==1)
		{
			s.insert(x);
			o2++;
		}
		if(a[w][1]==2&&y==1) cnt--;
		if(a[w][1]==1&&y==2) cnt++;
		sum+=x-a[w][0];
		tr.update(1,1,1e6,a[w][0],-1,o1);
		tr.update(1,1,1e6,x,1,o2);
		a[w][0]=x;
		a[w][1]=y;
		res=inf;
		pair<int,int> pr=tr.query(1,1,1e6,cnt);
		int ans=pr.first+sum;
		if(!pr.second&&cnt)
		{
			ans-=res;
			if(cnt<n)
			{
				auto it=s.end();
				it--;
				ans+=(*it);
			}
		}
		print(ans);
		putchar('\n');
	}
	return 0;
}
```

---

### 题解 2：题解：AT_abc440_f [ABC440F] Egoism

- 作者：Tomwsc（UID 1418967）
- 发布时间：2026-01-13 13:05
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nz9zcxi6

无脑题，赛时因为神秘 UB 被硬控。

注意到题面可以转换成一些马对答案的贡献可以翻倍，但只能有 $k$ 匹马翻倍，$k$ 是 $b_i=2$ 的马的个数。

此时直接上一个贪心，把前 $k$ 大都给翻倍答案必然最优。但是 $b_i=2$ 的马不能给自己翻倍，所以如果前 $k$ 大的马都为 $b_i=2$，那么必须选择一个 $b_i=1$ 的且 $a_i$ 最大的马把 $b_i=2$ 中且 $a_i$ 最小的马换掉。然后做完了。

考虑去维护这个东西，发现上个 FHQ-Treap 就完事了。不过得开三倍空间！！！

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

constexpr ll inf = (1ll << 62);
constexpr int N = 6e5 + 10;

mt19937 rng(time(0));

int n, q;

template <typename T>
struct FHQ_Treap {
	int tot = 0, root = 0;
	struct Node {
		int l, r, sz, rnd;
		T val, sum;
	};
	vector<Node> tree;

	FHQ_Treap(int n) {
		tree.resize(n);
		tree[0] = {0, 0, 0, 0, 0, 0};
	}

	int New(T x) {
		++tot;
		tree[tot].l = tree[tot].r = 0;
		tree[tot].sz = 1;
		tree[tot].rnd = rng();
		tree[tot].val = tree[tot].sum = x;
		return tot;
	}

	void pushup(int p) {
		tree[p].sz = tree[tree[p].l].sz + tree[tree[p].r].sz + 1;
		tree[p].sum = tree[tree[p].l].sum + tree[tree[p].r].sum + tree[p].val;
	}

	void splitbysz(int p, int k, int& l, int& r) {
		if (!p) {
			l = r = 0;
			return;
		}
		if (tree[tree[p].l].sz + 1 <= k) {
			l = p;
			splitbysz(tree[p].r, k - tree[tree[p].l].sz - 1, tree[l].r, r);
		} else {
			r = p;
			splitbysz(tree[p].l, k, l, tree[r].l);
		}
		pushup(p);
	}

	void splitbyval(int p, int k, int& l, int& r) {
		if (!p) {
			l = r = 0;
			return;
		}
		if (tree[p].val >= k) {
			l = p;
			splitbyval(tree[p].r, k, tree[l].r, r);
		} else {
			r = p;
			splitbyval(tree[p].l, k, l, tree[r].l);
		}
		pushup(p);
	}

	int merge(int x, int y) {
		if (!x || !y) {
			return x + y;
		}
		if (tree[x].rnd < tree[y].rnd) {
			tree[x].r = merge(tree[x].r, y);
			pushup(x);
			return x;
		} else {
			tree[y].l = merge(x, tree[y].l);
			pushup(y);
			return y;
		}
	}

	int size() {
		return tree[root].sz;
	}

	void print(int u) {
		if (!u) return;
		print(tree[u].l);
		cout << tree[u].val << " ";
		print(tree[u].r);
	}

	void insert(T x) {
		int p = New(x);
		int l, r;
		splitbyval(root, x, l, r);
		root = merge(l, merge(p, r));
	}

	void erase(T x) {
		int l, m1, m2, r;
		splitbyval(root, x, l, r);
		splitbyval(l, x + 1, l, m1);
		splitbysz(m1, 1, m1, m2);
		root = merge(l, merge(m2, r));
	}

	T minn() {
		int p = root;
		while (tree[p].r) {
			p = tree[p].r;
		}
		return tree[p].val;
	}
};

void solve() {
	cin >> n >> q;
	vector<ll> x(n), y(n);
	FHQ_Treap<ll> tree1(N), tree2(N);
	for (int i = 0; i < n; i++) {
		cin >> x[i] >> y[i];
		tree1.insert(x[i]);
		if (y[i] == 2) {
			tree2.insert(x[i]);
		}
	}
	while (q--) {
		int id, a, b;
		cin >> id >> a >> b;
		id--;
		tree1.erase(x[id]);
		if (y[id] == 2) {
			tree2.erase(x[id]);
		}
		x[id] = a;
		y[id] = b;
		tree1.insert(a);
		if (b == 2) {
			tree2.insert(a);
		}
		int sz = tree2.size(), minn = tree2.minn();
		ll sum = tree1.tree[tree1.root].sum;
		tree1.erase(minn);
		int l, r;
		tree1.splitbysz(tree1.root, sz, l, r);
		cout << tree1.tree[l].sum * 2 + sum - tree1.tree[l].sum << "\n";
		tree1.root = tree1.merge(l, r);
		tree1.insert(minn);
	}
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

### 题解 3：AT_abc440_f Egoism

- 作者：Statax（UID 1113126）
- 发布时间：2026-01-12 19:35
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/67lm3lok

## 题解

你先考虑一个弱化版，即没有修改直接问你序列得到的最大值，那么有一个简单贪心策略就是尽可能让大的 $a_i$ 得到乘二系数。

假设整洁度为 $1$，$2$ 的马集合为 $S_1$，$S_2$。

那么答案就是 $\sum W$ 加上前 $k = |S_2|$ 大的 $W$ 之和，记为 $sum$。

不过注意有约束条件，如果我们前 $k$ 大的全在 $S_2$ 里呢？此时显然不能满足上述贪心。

现在分三种情况：

1. $S_1$ 为空：答案等于 $sum - \min(S_2)$。因为让最小的 $W$ 不乘二一定最优。
2. $S_2$ 为空：答案等于 $sum$，即没有乘二的。
3. $S_1$，$S_2$ 均不为空，如果前 $k$ 大全在 $S_2$，那么答案等于 $sum - \min(S_2) + \max(S_1)$，否则就是 $sum$。

实际上思路挺顺畅的，很好推，思路过程体感不到 1800。

然后这个东西用 `multiset` 维护集合，随便上个能求第 $k$ 大的数据结构（权值线段树、平衡树）动态维护是不是就做完了.

时间复杂度 $O((Q+n) \log (V+n))$。

## 代码

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define x first
#define y second
#define db double
#define ll long long
#define pb push_back
#define vec vector
#define eb emplace_back
#define all(x) (x).begin(), (x).end()
#define MAXN 1000005

int n, q;
int a[MAXN], b[MAXN];
ll sum;
multiset<int> s[3];

class SegmentT {
	private : 
		ll v[MAXN << 2], cnt[MAXN << 2];
#define ls (p << 1)
#define rs (p << 1 | 1)
#define mid ((l + r) >> 1)
	public :
		void push_up(int p) {
			v[p] = v[ls] + v[rs];
			cnt[p] = cnt[ls] + cnt[rs];
		}
		void upd(int x, int w, int p = 1, int l = 1, int r = 1e6) {
			if (l == r) {
				cnt[p] += w, v[p] += w * x;
				return ; 
			}	
			if (x <= mid) upd(x, w, ls, l, mid);
			else upd(x, w, rs, mid + 1, r);
			push_up(p);
		}
		ll ksum(int k, int p = 1, int l = 1, int r = 1e6) {
			if (l == r) {
				return 1ll * l * k;
			}
			if (cnt[ls] < k)
				return v[ls] + ksum(k - cnt[ls], rs, mid + 1, r);
			else 
				return ksum(k, ls, l, mid);
		}
} st;

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin >> n >> q;
	for (int i = 1; i <= n; ++i) {
		cin >> a[i] >> b[i];
		s[b[i]].insert(a[i]);
		st.upd(a[i], 1);
		sum += a[i];
	}
	 while (q--) {
		 int i, x, y;
		 cin >> i >> x >> y;
		 sum -= a[i]; sum += x;
		 st.upd(a[i], -1), st.upd(x, 1);
		 s[b[i]].erase(s[b[i]].find(a[i]));
		 s[b[i] = y].insert(a[i] = x);
		 ll rhs = sum - st.ksum(n - s[2].size());
		 if(s[1].empty()) cout << sum + rhs - *s[2].begin() << '\n';
		 else if (s[2].empty()) cout << sum << '\n';
		 else {
			 if (*s[2].begin() > *s[1].rbegin())
				 cout << sum + rhs - *s[2].begin() + *s[1].rbegin() << '\n';
			 else
				 cout << sum + rhs << '\n';
		 }
	 }
	
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc440_f [ABC440F] Egoism

- 作者：chen_yu_hang（UID 1038127）
- 发布时间：2026-01-16 16:14
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/r6m8ctx2

### 题意
给定两个长度为 $n$ 的序列 $a,b$，有 $Q$ 次操作，每次操作会给出三个数 $w,x,y$，将 $a_w\gets x,b_w\gets y$。现要你在每次操作后构造一个长度为 $n$ 的排列 $p$，使得 $a_{p_1}+\sum_{i=2}^nb_{p_{i-1}}a_{p_i}$ 最大并输出最大值。
### 思路
首先容易发现可以先把答案中的 $\sum_{i=1}^n a_{p_i}=\sum_{i=1}^n a_i$ 提出来，就剩下了 $\sum_{i=2}^n[b_{p_{i-1}}=2]a_{p_i}$，考虑如何构造能使他最大。

考虑贪心，那么 $b_i=2$ 的数就要尽量用在大的数上，定义 $b_i=2$ 的数为**好数**，$num$ 为好数的个数，定义一个数为**大数**当且仅当这个数的 $a_i$ 是前 $num$ 大的，那么就要把好数尽量放在大数的前面。

容易发现，当且仅当所有好数为大数时，一定有一个好数没用到大数上，此时就可以把一个无法用在最小的大数上的好数用在 $a_i$ 最大的非大数的数上。否则就一定可以把所有好数用在大数上面。设 $a$ 序列第 $k$ 大的数为 $f(k)$，则答案为：
$$
ans=\begin{cases}
\sum_{i=1}^na_i+\sum_{i=1}^{num-1}f(i)+f(num+1) & \text{所有好数都是大数}\\
\sum_{i=1}^na_i+\sum_{i=1}^{num}f(i) & \text{存在好数不是大数}\\
\end{cases}
$$
注意当 $num=n$ 时要特判。

现在问题变为如何快速判断所有好数都是大数和求出 $\sum_{i=1}^{num}f(i)$ 和 $\sum_{i=1}^{num-1}f(i)+f(num+1)$。

我们考虑用 multiset 来维护。

定义 $s1_0$ 表示非好数的集合，$s1_1$ 表示好数的集合，$s2_0$ 表示非大数的集合，$s2_1$ 表示大数的集合，维护是容易的。

判断所有好数都是大数只需要比较 $s1_0$ 的末尾和 $s1_1$ 的开头即可。

计算 $\sum_{i=1}^{num}f(i)$ 只要在维护 $s2_1$ 的时候顺便维护一下和就可以了。

计算 $\sum_{i=1}^{num-1}f(i)+f(num+1)$ 只要在 $\sum_{i=1}^{num}f(i)$ 上减去 $s2_1$ 的末尾，加上 $s2_0$ 的开头就行了。

时间复杂度 $O(N\log N+Q\log N)$，可以通过。

注意特判集合为空的情况。
### 代码实现
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll N=2e5+10;
multiset<ll> s1[2],s2[2];
ll a[N],b[N];
ll n,q,sum,rs;
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++) cin>>a[i]>>b[i],b[i]--;
	for(int i=1;i<=n;i++)
	{
		s1[b[i]].insert(a[i]);
		s2[0].insert(a[i]);
	}
	for(int i=1;i<=s1[1].size();i++)
	{
		s2[1].insert(*s2[0].rbegin());
		s2[0].erase(prev(s2[0].end()));
	}
	for(int i=1;i<=n;i++) sum+=a[i];
	for(auto v:s2[1]) rs+=v;
	ll w,x,y;
	while(q--)
	{
		cin>>w>>x>>y; 
		y--,sum+=x-a[w];
		if(s2[0].empty()||a[w]>(*s2[0].rbegin())) 
			rs-=a[w],s2[1].erase(s2[1].lower_bound(a[w]));
		else s2[0].erase(s2[0].lower_bound(a[w]));
		if(s2[0].empty()||x>(*s2[0].rbegin()))
			s2[1].insert(x),rs+=x;
		else s2[0].insert(x);
		s1[b[w]].erase(s1[b[w]].lower_bound(a[w]));
		s1[y].insert(x);
		while(s1[1].size()<s2[1].size())
		{
			s2[0].insert(*s2[1].begin());
			rs-=(*s2[1].begin());
			s2[1].erase(s2[1].begin());
		}
		while(s1[1].size()>s2[1].size())
		{
			s2[1].insert(*s2[0].rbegin());
			rs+=(*s2[0].rbegin());
			s2[0].erase(prev(s2[0].end()));
		}
		if(s1[1].size()==0) cout<<sum<<"\n";
		else if(s1[0].size()==0) cout<<sum+rs-(*s2[1].begin())<<"\n";
		else if((*s1[1].begin())<=(*s1[0].rbegin())) cout<<sum+rs<<"\n";
		else cout<<sum+rs-(*s2[1].begin())+(*s2[0].rbegin())<<"\n";
		a[w]=x,b[w]=y;
	}
	return 0;
}
/*
4 4
1 2
10 1
3 1
7 2
2 7 1
1 3 1
2 2 1
3 1000000 2

32
27
18
2000015

10 10
340019 2
598908 1
177330 2
575439 2
916653 2
451275 2
762769 2
36625 2
273231 2
367619 2
8 334230 2
8 835378 1
4 777076 2
6 61501 1
4 516395 1
4 35678 2
5 751493 1
3 815798 1
2 369777 2
5 941470 2

9417616
10146681
10549955
9708906
8847525
8463663
7860112
8606740
8516097
9236070
*/
```

---

### 题解 5：题解：AT_abc440_f [ABC440F] Egoism

- 作者：lourrep（UID 1066425）
- 发布时间：2026-01-15 18:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rfhhlxxx

很不错的一道题，本篇用了树状数组和二分处理，貌似可以只用 ```multiset``` 做。

### 题意

有 $n$ 匹马，第 $i$ 匹马有心态值 $a_i$ 和清洁度 $b_i$ 两个元素。

定义排列顺序为 $p$ 的马群中第 $p_i$ 匹马的满意度为 $s_{p_i}$，$s_{p_i}=a_{p_i}\times b_{p_{i-1}}$，其中 $b_{p_0}=1$。马群的总满意度 $S=\displaystyle \sum_{i=1}^{n}s_{p_i}$。

$m$ 次询问，每次询问先将第 $i$ 匹马的心态值 $a_i=x$，清洁度 $b_i=y$，可任意排列，求修改后马群可生成 $S$ 的最大值。

### 分析

从 $b_i$ 非 $1$ 即 $2$ 的角度出发，要让满意度最大，就要让 $a_i$ 较大的马排在 $b_i=2$ 的马的后面，强强联合，这是个很显然的贪心。定义马群中 $b_i=2$ 的马有 $cnt$ 匹，那就要取马群中 $a_i$ 前 $cnt$ 大的马贡献翻倍。但是有的马即 $a_i$ 在前 $cnt$ 大，又 $b_i=2$，这就很令我们懊恼。

设 $b_i=1$ 的马为一类马，$b_i=2$ 的马为二类马。

此时需要一点分类讨论，设 $a_i$ 前 $cnt$ 大的马中有 $k$ 只二类马，其和为 $A$。

- 若 $k<cnt$，说明 $a_i$ 前 $cnt$ 大的马以外存在其他二类马，则一定存在一种排列使得前 $cnt$ 大的 $a_i$ 前面都排着个二类马，则 $S_{max}=A+\displaystyle\sum_{i=1}^{n}a_i$。
- 若 $k=cnt$ 且此时不存在一类马，则除 $a_i$ 最小的马外，其余马的前面都排着个二类马，即 $S_{max}=\displaystyle\sum_{i=1}^{n}a_i\times 2-\min_{i=1}^{n}a_i$。
- 若 $k=cnt$ 且此时存在一类马，则选择一类马中 $a_i$ 最大者 $ma$ 排在代替二类马中 $a_i$ 最小者 $mi$ 翻倍，则 $S_{max}=\displaystyle\sum_{i=1}^{n}a_i+A-mi+ma$。

注意一下 $a_i$ 相同的马中一类马优先级高于二类马。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long; 
inline int rd() {
	int x = 0; bool f = 1;
	char ch = getchar();
	while(ch < 48 || ch > 57) {
		if(ch == 45) f = 0;
		ch = getchar();
	}
	while(ch <= 57 && ch >= 48) {
		x = (x << 1) + (x << 3) + (ch ^ 48);
		ch = getchar();
	}
	return f ? x : -x;
}
constexpr int N = 2e5 + 10, M = 1e6 + 3;
int n, m;
int a[N], b[N];

struct BIT {
	ll c[M];
	int siz[M];
	inline void add(int x, int k) {
		int v = x;
		for(; x > 0; x -= (x & -x)) {
			c[x] += v * k;
			siz[x] += k;
		}
	}
	inline ll qry(int x) {
		ll res = 0;
		for(; x <= 1000000; x += (x & -x)) res += c[x];
		return res;
	}
	inline int qry2(int x) {
		int res = 0;
		for(; x <= 1000000; x += (x & -x)) res += siz[x];
		return res;		
	}
}b1,b2;

multiset<int> s1;
inline void Solve() {
	n = rd(), m = rd();
	int cnt = 0;
	ll sum = 0;
	for(int i = 1; i <= n; ++i) {
		a[i] = rd(), b[i] = rd();
		if(b[i]==1) b1.add(a[i],1),s1.insert(a[i]);
		else b2.add(a[i],1),++cnt;
		sum+=a[i]; 
	}
	
	while(m--) {
		int i = rd();
		int x = rd();
		int y = rd();
		if(b[i]==1)b1.add(a[i],-1),s1.erase(s1.find(a[i]));
		else --cnt,b2.add(a[i],-1);
		sum-=a[i];
		a[i]=x,b[i]=y;
		if(b[i]==1)b1.add(a[i],1),s1.insert(a[i]);
		else b2.add(a[i],1),++cnt;
		sum+=a[i];
		ll ans=0;
		if(cnt==0)ans=sum;
		else {
			int L=0, R=1e6+1;
			while(L+1<R) {
				int mid = (L+R>>1);
				int x=b1.qry2(mid)+b2.qry2(mid);
				if(x>=cnt) L=mid;
				else R=mid;
			}
			int x=L; 
			if(b2.qry2(x)<cnt)
ans=b2.qry(x+1)+b1.qry(x+1)+1ll*(cnt-b2.qry2(x+1)-b1.qry2(x+1))*x+sum; 
			else {
					if(s1.empty())ans=b2.qry(x)+sum-x;
					else ans=b2.qry(x)+sum-x+*s1.rbegin();
			}
		}
		
		printf("%lld\n",ans);
	}
}

signed main() {
	Solve();
	return 0;
}

```


提交记录：[Submission](https://atcoder.jp/contests/abc440/submissions/72388832)

完结散花。

---

### 题解 6：AT_abc440_f 题解

- 作者：RainRecall（UID 761125）
- 发布时间：2026-01-12 22:55
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y1yydk58

赛时思路很对，可惜没调完。

入手点在于整洁度为 $1$ 或 $2$，我们想成每个马的情绪值已经被计入答案一次，整洁度为 $2$ 的马则可以把排在它后面的马的情绪值额外多计入答案一次。

贪心地想，我们假设当前有 $k$ 个马的整洁度为 $2$，那么肯定是尽可能让情绪值前 $k$ 大的被计入是最优的。我们发现大多数情况下确实是可以满足的。比如这个：

![](https://cdn.luogu.com.cn/upload/image_hosting/mqt5zlkv.png)

这是一个 $k=4$ 的情况，$x$ 连向 $y$ 的箭头表示 $x$ 排在 $y$ 前面，圈起来的是 $b_i=2$ 的。

这个顺序只要不连出环就没问题，所以你发现即使是情绪值最大的马整洁度为 $2$ 也不一定有关系：

![](https://cdn.luogu.com.cn/upload/image_hosting/yn5bjt8n.png)

最后发现只有一个情况不行了，就是我们前 $k$ 大全都整洁度为 $2$，这个时候必须舍弃一个了，我们舍弃掉第 $k$ 大的那个，并替换为 $k+1$ 大（  $k=n$ 则无法替换）。

这样我们就明白怎么做了，加上带修后，我们用一个值域线段树来维护，查询前 $k$ 大和之类信息时在线段树上二分即可。时间复杂度 $O(n\log n)$。

注意特判 $k=0$。[Submission](https://atcoder.jp/contests/abc440/submissions/72385267)。

---

### 题解 7：题解：AT_abc440_f [ABC440F] Egoism

- 作者：ZHR100102（UID 947153）
- 发布时间：2026-01-20 11:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0itev0sr

[Blog](https://www.cnblogs.com/zhr0102/p/19499887)


写这题的感觉堪比吃了一斤鸵鸟史。

注意到乘积的其中一项只能是 $1, 2$，考虑直接把 $2$ 的系数分配给心情值大的马。

一般情况下这些 $2$ 是可以全部分完的，但是如果 $2$ 的系数全在心情值最大的那几个身上，就有一个无法被分完。此时需要删掉心情值最大的那几个中，最小的心情值；然后再加上其余心情值里，最大的心情值。

可以使用权值线段树 + 线段树上二分维护。细节很多，讲了也没啥用，直接看代码吧。

时间复杂度 $O(n\log V)$。

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc (p << 1)
#define rc ((p << 1) | 1)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
typedef __int128 i128;
using pi = pair<int, int>;
const int N = 1000005, V = 1000000 + 1;
struct Node{
    int l, r;
    ll sm, cnt2, mx, num;
};
struct Segtree{
    Node tr[4 * N];
    void pushup(Node &p, Node ls, Node rs)
    {
        p.sm = ls.sm + rs.sm;
        p.cnt2 = ls.cnt2 + rs.cnt2;
        p.mx = max(ls.mx, rs.mx);
        p.num = ls.num + rs.num;
    }
    void build(int p, int ln, int rn)
    {
        tr[p] = {ln, rn, 0, 0, 0, 0};
        if(ln == rn) return;
        int mid = (ln + rn) >> 1;
        build(lc, ln, mid);
        build(rc, mid + 1, rn);
        pushup(tr[p], tr[lc], tr[rc]);
    }
    void update(int p, int pos, int typ, int x)
    {
        if(tr[p].l == pos && tr[p].r == pos)
        {
            if(typ == 1) tr[p].sm += x * pos, tr[p].num += x;
            else tr[p].cnt2 += x;
            if(tr[p].num == 0) tr[p].mx = 0;
            else tr[p].mx = pos;
            return;
        }
        int mid = (tr[p].l + tr[p].r) >> 1;
        if(pos <= mid) update(lc, pos, typ, x);
        else update(rc, pos, typ, x);
        pushup(tr[p], tr[lc], tr[rc]);
    }
    Node query(int p, int ln, int rn)
    {
        if(ln <= tr[p].l && tr[p].r <= rn) return tr[p];
        int mid = (tr[p].l + tr[p].r) >> 1;
        if(rn <= mid) return query(lc, ln, rn);
        if(ln >= mid + 1) return query(rc, ln, rn);
        Node tmp;
        pushup(tmp, query(lc, ln, rn), query(rc, ln, rn));
        return tmp;
    }
    int binary(int p, int k, int &cur)
    {
        if(cur + tr[p].num < k)
        {
            cur += tr[p].num;
            return -1;
        }
        if(tr[p].l == tr[p].r) return tr[p].l;
        int res = binary(lc, k, cur);
        if(res != -1) return res;
        res = binary(rc, k, cur);
        return res;
    }
} tr1;
ll n, q, a[N], b[N], cnt2;
void solve()
{
    ll lst = n - cnt2;
    int tmp = 0;
    int p = tr1.binary(1, lst, tmp);
    int pre = tr1.query(1, 0, p).cnt2;
    ll ans = tr1.tr[1].sm;
    if(cnt2 == 0)
    {
        cout << ans << "\n";
        return;
    }
    ans += tr1.query(1, p + 1, V).sm;
    tmp = 0;
    int nowp = tr1.binary(1, tr1.query(1, 0, p).num + 1, tmp);
    if(!pre)
    {
        tmp = 0;
        int nowp = tr1.binary(1, tr1.query(1, 0, p).num + 1, tmp);
        ans -= nowp;
        ans += tr1.query(1, 0, p).mx;
    }
    else
        ans += (cnt2 - tr1.query(1, p + 1, V).num) * p;
    cout << ans << "\n";
}
int main()
{
    //freopen("sample.in", "r", stdin);
    //freopen("sample.out", "w", stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    tr1.build(1, 0, V);
    cin >> n >> q;
    for(int i = 1; i <= n; i++)
    {
        cin >> a[i] >> b[i];
        tr1.update(1, a[i], 1, 1);
        if(b[i] == 2) tr1.update(1, a[i], 2, 1), cnt2++;
    }
    for(int i = 1; i <= q; i++)
    {
        int id, x, y;
        cin >> id >> x >> y;
        tr1.update(1, a[id], 1, -1);
        if(b[id] == 2) tr1.update(1, a[id], 2, -1), cnt2--;
        a[id] = x; b[id] = y;
        tr1.update(1, a[id], 1, 1);
        if(b[id] == 2) tr1.update(1, a[id], 2, 1), cnt2++;        
        solve();
    }
    return 0;
}
```

---

### 题解 8：题解：AT_abc440_f [ABC440F] Egoism

- 作者：FReQuenter（UID 527598）
- 发布时间：2026-01-10 21:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g32oiynf

题意：

> 给定 $\{A,B\},B_0=1,B_i\in\{1,2\}$，求重新排列 $\{A,B\}$ 之后的 $\max \sum_{i=1}^{n}A_iB_{i-1}$
>
> 带修

相当于你有若干次机会让数列中的一些数翻倍，然后数列求和。

显然我们应该翻最大的那些。

但是考虑到，有些东西会限制我们不能翻最大的那些。

比如序列中只有一个 $B_i=2$ 并且 $A_i=\max A$，我们就只能让次大值翻倍。

考虑这相当于什么：引入一个 $A_0$，就等价于给每个 $A_i$ 从大到小指定一个前驱，如果这个前驱是 $B_i=2$ 则 $A_i$ 有额外贡献。图最后连出来需要是基环树。

那么，什么时候我们不能翻最大的那些？放到图上考虑。

结论：设有 $k$ 个 $B_i=2$，那么答案是 $\sum A$ 加上 $A$ 中最大的 $k$ 个。如果这些元素恰好和 $B_i=2$ 构成的集合完全相同，那么删掉 $A$ 的第 $k$ 大，加上 $k+1$ 大。

就是恰好不管怎么取最大的那些，每个最大的那些 构成的集合 恰好就是 $B_i=2$ 构成的集合。因为找不出链的起点。

其它情况，都可以有一个 不是最大的那些 的 $B_i=2$ 作为链的起点，之后接上所有的 $B_i=2$，$B_i=2$ 之后接上我们想要翻倍的元素。

证毕

代码很好写，线段树上二分/平衡树做到 $O(n\log n)$。或者用点STL/pbds。

因为人比较懒写了[树状数组+二分的双 log](https://atcoder.jp/contests/abc440/submissions/72370082)，就不放了，稍微注意一下边界。这点东西调了半小时属于是退役之后手生真没救了

应该是属于想起来比较自然的题

---

### 题解 9：题解：AT_abc440_f [ABC440F] Egoism

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-01-13 21:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qxm919eg

直接设 $b_0=1,p_0=0$，答案的式子形如最大化：
$$
\sum_{i=1}^n a_{p_i}\times b_{p_{i-1}}
$$

由于 $b$ 的取值只有 $[1,2]$，不妨将式子修改为：
$$
\sum a_i + \sum_{i=1}^n a_{p_i}\times[b_{p_{i-1}}=2]
$$

前面的 $\sum a$ 很好维护，就不解释了，我们着重看后面。

设 $tot=\sum [b_i=2]$，即 $2$ 的个数。

若 $tot=n$，那么显然不论怎么放都只有第一个数不会被加两次，直接把最小的数放在第一个即可。

若 $tot<n$，我们猜测我们总能取到全局前 $tot$ 大，但这不完全对。唯一的问题出在若全部都取 $b_i=2$ 的 $i$，那总有一个 $i$ 不能被贡献两次，那么我们不妨贪心地把最小的 $a_i$ 删掉，放在序列开头，再去取全局前 $tot$ 大，就总能对应一种合法的分配方式了。

直接用平衡树或者线段树维护即可。我这里为了方便用的是二分套树状数组，比较劣，但也完全可过。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned ll
const int M=1e6+5,N=2e5+5;
int n,Q,a[N],b[N];
ll ans;
multiset<int>s;
struct BIT{
	ll tr[M];
	int lowbit(int x){return x&(-x);}
	void add(int x,ll v){
		while(x<M){
			tr[x]+=v;
			x+=lowbit(x);
		}
	}
	ll query(int x){
		ll res(0);
		while(x){
			res+=tr[x];
			x-=lowbit(x); 
		}
		return res;
	}
}T1,T2;
void push(int i){
	if(b[i]==2)s.insert(a[i]);
	T1.add(a[i],1);
	T2.add(a[i],a[i]);
	ans+=a[i];
}
void del(int i){
	if(b[i]==2)s.erase(s.find(a[i]));
	T1.add(a[i],-1);
	T2.add(a[i],-a[i]);
	ans-=a[i];
}
int find(int x){
	int l(1),r(1e6);
	while(l<r){
		int mid((l+r+1)>>1);
		if(n-T1.query(mid-1)>=x)l=mid;
		else r=mid-1;
	}
	return r;
}
int main(){
	scanf("%d%d",&n,&Q);
	for(int i=1;i<=n;++i){
		scanf("%d%d",&a[i],&b[i]);
		push(i);
	}
	while(Q--){
		int x,y,z;
		scanf("%d%d%d",&x,&y,&z);
		del(x);
		a[x]=y,b[x]=z;
		push(x);
		if(s.empty()){
			printf("%lld\n",ans);
			continue;
		}
		if(s.size()==n){
			printf("%lld\n",ans*2-*s.begin());
			continue;
		}
		ll sum=ans;
		int p=find(s.size()),t=*s.begin();
		sum+=ans-T2.query(p)+1ll*(s.size()-n+T1.query(p))*p;
		if(t>=p)p=find(s.size()+1),sum+=p-t;
		printf("%lld\n",sum);
	}
	return 0;
}
```

::::

---

### 题解 10：题解：AT_abc440_f [ABC440F] Egoism

- 作者：Recall_cpp（UID 813724）
- 发布时间：2026-01-18 09:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qbgg1pla

先考虑怎么放是最优的。

对于每个整洁度为 $2$ 的马，应该去选一个没被选过的情绪最大的马放它前面。

设现在有 $k$ 匹整洁度为 $2$ 的马，我们取出情绪前 $k$ 大的马。

- 若这 $k$ 匹马有整洁度为 $1$ 的马，则一定存在一组方案，使得这 $k$ 匹马前面均有一匹整洁度为 $2$ 的马。

- 如果这 $k$ 匹马均为整洁度为 $2$ 的马，则没有方案让这 $k$ 匹马的前面均有一匹整洁度为 $2$ 的马，这时，我们要牺牲掉一匹马，去换前面的一匹马。

牺牲的肯定是情绪最小的一匹，换的肯定是前面情绪最大的一匹。

然后用权值线段树或平衡树维护所有马，支持单点修改，维护最大值、最小值、子树内整洁度为 $2$ 的马的个数，情绪值总和。

如果用平衡树的话，单点修改操作可以额外维护一个父亲，然后修改就是删去这个点再加回来。

注意，在删去这个点时，一定要 pushup 这个点的父亲到根的一整条链。

代码如下。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define p_q priority_queue
#define pb push_back
#define mk make_pair
#define pii pair<ll,ll> 
#define ve vector
#define endl '\n'
#define fi first
#define se second
#define INF 0x3f3f3f3f
#define lowbit(x) (x&(-x))
namespace cute_fzj_kuai_ruarua{
	int n,q,root;
	ll a[200005],y[200005],sum[200005],key[200005];
	int siz[200005],f[200005],cnt[200005],ls[200005],rs[2000005];
	void pushup(int x){
		siz[x]=siz[ls[x]]+siz[rs[x]]+1;
		cnt[x]=cnt[ls[x]]+cnt[rs[x]]+(y[x]==2);
		sum[x]=sum[ls[x]]+sum[rs[x]]+a[x];
		if(ls[x]) f[ls[x]]=x;
		if(rs[x]) f[rs[x]]=x;
	}
	void split_val(int x,int v,int &l,int &r){
		if(!x){
			l=0;
			r=0;
			return ;
		}
		if(a[x]<=v){
			l=x;
			split_val(rs[x],v,rs[x],r);
		}else{
			r=x;
			split_val(ls[x],v,l,ls[x]);
		}
		pushup(x);
	}
	void split(int x,int v,int &l,int &r){
		if(!x){
			l=0;
			r=0;
			return ;
		}
		if(siz[ls[x]]>=v){
			r=x;
			split(ls[x],v,l,ls[x]);
		}else{
			l=x;
			split(rs[x],v-siz[ls[x]]-1,rs[x],r);
		}
		pushup(x);
	}
	int merge(int x,int y){
		if(!x||!y) return x|y;
		if(key[x]>key[y]){
			rs[x]=merge(rs[x],y);
			pushup(x);
			return x;
		}else{
			ls[y]=merge(x,ls[y]);
			pushup(y);
			return y;
		}
	}
	void print(int x){
		if(!x) return ;
		print(ls[x]);
		cout<<x<<":\n";
		cout<<a[x]<<" "<<f[x]<<' '<<ls[x]<<" "<<rs[x]<<" "<<cnt[x]<<" "<<siz[x]<<endl;
		print(rs[x]);
	}
	void main(){
		srand(time(0));
		cin>>n>>q;
		for(int i=1;i<=n;i++){
			cin>>a[i]>>y[i];
			key[i]=rand();
			siz[i]=1;
			cnt[i]=(y[i]==2);
			sum[i]=a[i];
			int x,z;
			split_val(root,a[i]-1,x,z);
			root=merge(x,merge(i,z));
		}
		ll tot=0;
		for(int i=1;i<=n;i++) tot+=a[i];
		while(q--){
			int id,a_,y_;
			cin>>id>>a_>>y_;
			tot-=a[id];
			tot+=a_;
			if(f[id]){
				if(ls[f[id]]==id){
					ls[f[id]]=merge(ls[id],rs[id]);
				}else rs[f[id]]=merge(ls[id],rs[id]);
				int now=f[id];
				while(now){
					pushup(now);
					now=f[now];
				}
			}else root=merge(ls[id],rs[id]);
			a[id]=a_;
			y[id]=y_;
			siz[id]=1;
			cnt[id]=(y[id]==2);
			sum[id]=a[id];
			ls[id]=0;
			rs[id]=0;
			f[id]=0;
			int x,z;
			split_val(root,a[id]-1,x,z);
			root=merge(x,merge(id,z));
			int k=cnt[root];
			split(root,n-k,x,z);
			if(!k){
				cout<<tot<<endl;
				root=merge(x,z);
				continue;
			}
			if(cnt[z]!=k){
				cout<<sum[z]+tot<<endl;
				root=merge(x,z);
			}
			else{
				ll now=x;
				ll ans=tot+sum[z];
				while(rs[now]) now=rs[now];
				ans+=a[now];
				now=z;
				while(ls[now]) now=ls[now];
				ans-=a[now];
				cout<<ans<<endl;
				root=merge(x,z);
			}
		}
	}
}
using namespace cute_fzj_kuai_ruarua;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cute_fzj_kuai_ruarua::main();
	return 0;
}
```

---

### 题解 11：题解：AT_abc440_f [ABC440F] Egoism

- 作者：Berd__（UID 959419）
- 发布时间：2026-01-17 12:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q8vcbird

### 形式化题意
给定序列 $\{a,b\},b_i\in\{1,2\}$（带 $Q$ 次修改），重新排列 $a,b$，使得排列后的 $\sum_{i=1}^n a_i b_{i-1}$ 最大，求最大值。

特别的，$b_0=1$。

### 思路
想到我们可以让最大的 $a_i$ 去乘最大的 $b_i$（当然也就是那些 $b_i=2$ 的）。

但是有时我们做不到所有最大值乘到一起，比如下面这组数据：

```
4
1 1
2 1
3 1
4 2
```

这时因为 $a$ 中的最大值和 $b$ 中的最大值在同一匹马身上，我们只能让 $a$ 的次大值乘 $2$。

设 $b$ 中有 $k$ 个 $2$，这种情况只会在 $a$ 的前 $k$ 大所对的 $b_i$ 都是 $2$ 时出现，其余情况直接把 
$a$ 的前 $k$ 大乘 $2$ 即可。

由于有修改，用线段树或 `multiset` 维护即可。（个人推荐 `multiset`，更加好写）

---

### 题解 12：题解：【ABC440】F - Egoism

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-01-06 14:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u13d5540

# 题解：【ABC440】F - Egoism

题面：[【ABC440】F - Egoism](https://atcoder.jp/contests/abc440/tasks/abc440_f)。

## 题目简述

~~由于题意较长，用了折叠块。~~

:::info[题意简述]

共有 $N$ 匹马，编号 $1, 2, \dots, N$，第 $i$ 匹马有**心情值** $A_i$ 和**整洁度** $B_i$（$B_i \in \{1, 2\}$）。晚上 $N$ 匹马依次洗澡，顺序为排列 $p_1, \dots, p_N$。第 $p_j$ 匹马的**满意度**为：

$$
S_j =
\begin{cases}
A_{p_j}, & j = 1 \\
A_{p_j} \cdot B_{p_{j - 1}}, & j \geq 2
\end{cases}
$$

总满意度为 $\displaystyle \sum_{j = 1} ^ N S_j$。

给定 $Q$ 天，第 $k$ 天的查询：

- 更新第 $W_k$ 匹马：$A_{W_k} \gets X_k$，$B_{W_k} \gets Y_k \in \{1, 2\}$。

- 在可以任意安排洗澡顺序的条件下，求**最大总满意度**。

:::

### 数据范围

:::info[数据范围]

- $1 \leq N \leq 2 \times 10^5$；

- $1 \leq Q \leq 2 \times 10^5$；

- $1 \leq A_i \leq 10^6$；

- $B_i \in \{1, 2\}$；

- $1 \leq W_k \leq N$；

- $1 \leq X_k \leq 10^6$；

- $Y_k \in \{1, 2\}$；

- 所有输入均为整数。

:::

## 主要思路

观察可以发现，总满意度为心情值的和 $sum$ 加上额外值 $extra$。由于 $sum$ 是固定的，那么需要解决的就是最大化 $extra$ 的值了。

### 最优排序策略

设 $B = 2$ 的马有 $M$ 匹。由于第一匹马无前置，若 $M > 0$，则第一匹马应安排 $B = 2$ 的马（否则浪费一个 $B = 2$ 的乘数效果，导致不是最优）。

最好的情况下，每个 $B = 2$ 的马后紧跟一匹心情值尽可能高的马。

- 在 $M \leq N - 1$ 的时候，最多 $M$ 匹马获得额外乘数，第一匹马取剩余中心情值最小的；

- 在 $M \geq N - 1$ 的时候，额外值为 $sum$ 和“最小 $B$ 为 $2$ 的心情值”的差。

### 维护

用集合 $l$ 维护最小的心情值，集合 $r$ 维护最大的心情值，变量 $t$ 记录总和。

$z$ 记录 $B = 1$ 的马数，来判断 $r$ 中是否全部满足 $B = 2$。

更新时，先移除修改的马，更新它的属性，再插入到合适集合中。可以通过一个函数来调整 $l$、$r$ 两个集合**边界上的元素**，使 $r$ 的大小始终为 $M$。

### 计算答案

计算额外值 $extra$：

- 在 $r$ 中有 $B = 1$ 的马时，说明 $M \leq N - 1$，额外值为 $t$（即总和）；

- 在 $r$ 中全为 $B = 2$ 的马时，说明 $M \geq N - 1$，则额外值为用一匹 $B = 1$ 的大心情值替换一个 $B = 2$ 的小心情值的结果。

答案就是心情值的和 $sum$ 加上这里的额外值 $extra$。

## 代码解析

### 数据初始化

首先是定义：

```cpp line-numbers
vector<ll> a, b; // 输入数据
struct Compare { // 比较器
    inline bool operator()(ll x, ll y) const {
        if (a[x] == a[y]) {
            return x < y; // 按序号排序
        }
        return a[x] < a[y]; // 按心情值排序
    }
};
ll w, z, t;
multiset<ll, Compare> l, r; // 最小、最大心情值集合的定义
```

然后是数据的读入和调整：

```cpp line-numbers
a.resize(n + 1), b.resize(n + 1);
for (int i = 1; i <= n; i++) {
    cin >> a[i] >> b[i];
    w += b[i] - 1; // 累加 B = 2 时的数量（B = 2 时这个值为 1）
    sum += a[i]; // 心情值之和
    l.insert(i); // 因为第 8 行的调整，所以先全部放进 l 集合中
}
make(); // 调整 l 和 r 的大小
```

### 调整集合大小函数

定义调整集合大小的函数为 `make()`，确保 $r$ 的大小恰好等于 $B = 2$ 的马的数量 $w$：

```cpp line-numbers
inline void make() {
    // 如果 r 的大小超过 w，则将 r 中最小的元素移入 l
    while (r.size() > w) {
        auto p = r.begin();
        t -= a[*p], z -= (b[*p] == 1);
        l.insert(*p), r.erase(p);
    }
    // 如果 r 的大小小于 w，则将 l 中最大的元素移入 r
    while (r.size() < w) {
        auto p = --l.end();
        t += a[*p], z += (b[*p] == 1);
        r.insert(*p), l.erase(p);
    }
    return;
}
```

### 维护

```cpp line-numbers
if (l.find(u) != l.end()) {
    l.erase(l.find(u));
} else {
    r.erase(r.find(u));
    t -= a[u]; // 更新 r 的心情值和
    z -= (b[u] == 1); // 更新 r 中 B = 1 的马的数量
}
sum += x - a[u]; // 更新总和 sum
w += y - b[u]; // 更新 B = 2 的马数量 w
a[u] = x, b[u] = y;
if (l.empty() || a[*(--l.end())] < x) { // 如果 l 为空或者新心情值 x 大于 l 中最大的心情值，则插入 r
    r.insert(u);
    t += x; // 更新 r 的心情值总和
    z += (y == 1); // 更新 r 中 B = 1 的马的数量
} else { // 否则插入 l
    l.insert(u);
}
make(); // 调整 l 和 r 的大小
```

### 处理额外值并得到答案

```cpp line-numbers
ll extra = t;
if (!z && extra) { // 在 r 中全为 B = 2 的马时
    extra -= a[*r.begin()]; // 减去 r 中最小的心情值
    if (!l.empty()) {
        extra += a[*(--l.end())]; // 加上 l 中最大的心情值
    }
}
ll ans = sum + extra; // 最终结果
```

## 时间复杂度

- 单次更新：$O(\log N)$。

综上，代码的整体复杂度 $O((N + Q) \log N)$。

## 完整代码

:::success[Code]
```cpp line-numbers
// Date: 2026-01-10
// Writer: Jason_wzc
#include <iostream>
#include <vector>
#include <algorithm>
#include <set>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

vector<ll> a, b;
struct Compare {
    inline bool operator()(ll x, ll y) const {
        if (a[x] == a[y]) {
            return x < y;
        }
        return a[x] < a[y];
    }
};
ll w, z, t;
multiset<ll, Compare> l, r;

inline void make() {
    while (r.size() > w) {
        auto p = r.begin();
        t -= a[*p], z -= (b[*p] == 1);
        l.insert(*p), r.erase(p);
    }
    while (r.size() < w) {
        auto p = --l.end();
        t += a[*p], z += (b[*p] == 1);
        r.insert(*p), l.erase(p);
    }
    return;
}

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    ll n, times;
    cin >> n >> times;
    ll sum = 0;
    a.resize(n + 1), b.resize(n + 1);
    for (int i = 1; i <= n; i++) {
        cin >> a[i] >> b[i];
        w += b[i] - 1, sum += a[i], l.insert(i);
    }
    make();
    while (times--) {
        ll u, x, y;
        cin >> u >> x >> y;
        if (l.find(u) != l.end()) {
            l.erase(l.find(u));
        } else {
            r.erase(r.find(u));
            t -= a[u], z -= (b[u] == 1);
        }
        sum += x - a[u];
        w += y - b[u];
        a[u] = x, b[u] = y;
        if (l.empty() || a[*(--l.end())] < x) {
            r.insert(u);
            t += x, z += (y == 1);
        } else {
            l.insert(u);
        }
        make();
        ll extra = t;
        if (!z && extra) {
            extra -= a[*r.begin()];
            if (!l.empty()) {
                extra += a[*(--l.end())];
            }
        }
        cout << sum + extra << endl;
    }
    return 0;
}
```
:::

## 参考资料

本题解在以下**一个方面**参考了资料：

1. “题目简述”部分，参考 Vjudge 由 LLM（gpt-4.1-mini）翻译的[题面](https://vjudge.net/problem/AtCoder-abc440_f#author=GPT_zh)。

## 附录

感谢你看到了这里，不过能不能留下一个点赞、收藏、评论和关注呢？非常感谢。

---

### 题解 13：题解：AT_abc440_f [ABC440F] Egoism

- 作者：banglee（UID 681292）
- 发布时间：2026-01-13 13:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nrfvbhcg

## AT_abc440_f [ABC440F] Egoism 题解
[题目传送门](https://www.luogu.com.cn/problem/AT_abc440_f)

## 思路

设洗澡顺序为排列 $p = (p_1, p_2, \dots, p_N)$，则总满意度为：
$$
\mathrm{f}(p) = A_{p_1} + \sum_{i=2}^{N} A_{p_i} \cdot B_{p_{i-1}}
$$

可重写为：
$$
\mathrm{f}(p) = \sum_{i=1}^{N} A_i + \sum_{i=2}^{N} A_{p_i} \cdot (B_{p_{i-1}} - 1)
$$

因为 $B_j \in \{1, 2\}$，所以 $(B_j - 1) \in \{0, 1\}$。因此，第二项的值等于所有满足 $B_{p_{i-1}} = 2$ 的 $A_{p_i}$ 之和。

为了最大化总满意度，所以要让尽可能多的大 $A$ 值出现在 $B=2$ 的马之后。

定义两个集合 $S_1 = \{ i \mid B_i = 1 \}$，$S_2 = \{ i \mid B_i = 2 \}$。

令 $n_1 = |S_1|$, $n_2 = |S_2|$。

这个时候最优策略分为两种情况，分类讨论一下：
1. 序列以 $S_2$ 中的马结尾，此时只有 $n_2 - 1$ 匹 $S_2$ 中的马后面有马，额外收益为所有 $A_i$ 中最大的 $n_2 - 1$ 个数之和。
2. 序列以 $S_1$ 中的马结尾，此时所有 $n_2$ 匹 $S_2$ 中的马后面都有马，额外收益为所有 $A_i$ 中最大的 $n_2$ 个数之和。

可以用两个 `multiset` 分别维护 $S_1$ 和 $S_2$，一个树状数组维护值域 $[1, 10^6]$ 上的计数与加权和；

## Code
提供一种不用线段树写的做法。

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct tree {
	int m,cnt[1000005],sum[1000005];
	void init(int n) {
		m=n;
		memset(cnt,0,sizeof(cnt));
		memset(sum,0,sizeof(sum));
	}
	int lowbit(int x) {
		return x&(-x);
	}
	void update(int x,int y) {
		for (int i=x;i<=m;i+=lowbit(i))
			cnt[i]+=y,sum[i]+=x*y;
	}
	int query1(int x) {
		int res=0;
		for (int i=x;i;i-=lowbit(i))
			res+=cnt[i];
		return res;
	}
	int query2(int x) {
		int res=0;
		for (int i=x;i;i-=lowbit(i))
			res+=sum[i];
		return res;
	}
	int query3(int k) {
		if (k<=0) return 0;
		int cntt=query1(m);
		if (k>=cntt) return query2(m);
		int idx=0,cur=0,tar=cntt-k;
		for (int i=1<<20;i>0;i/=2)
			if (idx+i<=m && cur+cnt[idx+i]<=tar) idx+=i,cur+=cnt[idx];
		return query2(m)-(query2(idx)+(tar-cur)*(idx+1));
	}
}c;
int n,q,sum,a[200005],b[200005];
multiset<int> s1,s2;
void add(int i) {
	c.update(a[i],1);
	sum+=a[i];
	if (b[i]==1) s1.insert(a[i]);
	else s2.insert(a[i]);
}
void remove(int i) {
	c.update(a[i],-1);
	sum-=a[i];
	if (b[i]==1) s1.erase(s1.find(a[i]));
	else s2.erase(s2.find(a[i]));
}
int solve() {
	if (n==1) return a[1];
	int n1=s1.size(),n2=s2.size(),ans=-2e18;
	if (n2>0) ans=max(ans,sum+c.query3(n2-1));
	if (n1>0) {
		int v=sum+c.query3(n2);
		if (n2>0) {
			int mins2=*s2.begin(),maxs1=*s1.rbegin();
			if (mins2>maxs1) v-=(mins2-maxs1);
		}
		ans=max(ans,v);
	}
	return ans;
}
signed main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n>>q;
	c.init(1000005);
	for (int i=1;i<=n;i++)
		cin>>a[i]>>b[i],add(i);
	while (q--) {
		int w,x,y;
		cin>>w>>x>>y;
		remove(w);
		a[w]=x,b[w]=y;
		add(w);
		cout<<solve()<<'\n';
	}
	return 0;
}
```

:::info[AI 使用说明]{open}
本题解在写作完成后使用 DeepSeek 进行了润色。
:::

---

### 题解 14：题解：AT_abc440_f [ABC440F] Egoism

- 作者：_Frommyvalleyuphard_（UID 957205）
- 发布时间：2026-01-13 11:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ku1l6gyn

一个比较懒人喜欢的题解

首先，因为 $b_i∈[1,2]$，所以，至少每个马都拥有贡献 $a_i$，这样最少的贡献就是 $\sum_{i=1}^n a_i$，然后，我们考虑 $b_i=2$，为了使得贡献大，我们尽可能让前面的贡献到 $2$ 倍，设一共有 $p$ 个 $b_i=2$。

通过一些例子发现，当 $a_i$ 最大的 $p$ 个数，如果有相同的第 $p$ 名的 $a_i$，$b_i$ 小优先。这样，假如这 $p$ 个数的 $b_i$ 都是 $2$，那么表示就有至少一个不能选，而后面的至少就要选一个，最好情况下，第 $p$ 名不选，选第 $p+1$ 名，其他正常选，否则，就选这 $p$ 个。

这样可以通过树状数组维护，我们把树状数组开成一个至少需要 $2×10^6+1$ 的桶，维护 $3$ 个树状数组。第一个是维护区间总共有几个元素，第二个维护区间贡献，第三个维护区间总共有几个 $b_i=2$ 的元素，这样就能做了，方法就是树状数组和二分，记得考虑 $p=0$ 和 $p=n$，$p=n$时候，就是选前 $p-1$ 个，$p=0$ 就不用选，维护全部相等的那个，相当于求前 $p+1$个，然后去掉第 $p$ 个即可。复杂度 $O(n \log^2 n)$，当然也可以用线段树，这里展示树状数组。

代码：

```
#include<bits/stdc++.h>
using namespace std;
long long tr[4000005][3],us[4000005][2];const long long ma=4000000;
void ad(long long c,long long t,long long f){
	long long j=t;
	while(j<=ma){
		tr[j][c]+=f;j+=j&(-j);
	}
}
long long su(long long c,long long l,long long r){
	long long j=r,k=l-1,sum=0;
	while(j>0){
		sum+=tr[j][c];j-=j&(-j);
	}
	while(k>0){
		sum-=tr[k][c];k-=k&(-k);
	}
	return sum;
}
int main(){
	long long n,q,x,y,z;cin>>n>>q;
	for(long long j=0;j<n;j++){
		cin>>us[j][0]>>us[j][1];
		ad(0,us[j][0],1);ad(1,us[j][0],us[j][0]);
		if(us[j][1]==2){
			ad(2,us[j][0],1);
		}
	}
	for(long long j=0;j<q;j++){
		cin>>x>>y>>z;x--;
		ad(0,us[x][0],-1);ad(1,us[x][0],-us[x][0]);
		if(us[x][1]==2){
			ad(2,us[x][0],-1);
		}
		ad(0,y,1);ad(1,y,y);
		if(z==2){
			ad(2,y,1);
		}
		us[x][0]=y;us[x][1]=z;
		long long ans=su(1,1,ma),co=0,fl=0,l=1,r=ma,l2=1,r2=ma;
		co+=su(2,1,ma);
		l=1,r=ma;
		while(l<r){
			long long mi=(l+r+1)/2;
			if(su(0,mi,ma)>=co){
				l=mi;
			}else{
				r=mi-1;
			}
		}
		while(l2<r2){
			long long mi2=(l2+r2+1)/2;
			if(su(0,mi2,ma)>=co+1){
				l2=mi2;
			}else{
				r2=mi2-1;
			}
		}
		if(co==n){
			ans-=(su(0,l,ma)-co)*l;
			ans+=su(1,l,ma);
			ans-=l;
		}else if(co==0){
		}else if(su(0,l,ma)!=su(2,l,ma)){
			ans-=(su(0,l,ma)-co)*l;
			ans+=su(1,l,ma);
		}else{
			ans-=(su(0,l2,ma)-co-1)*l2;
			ans+=su(1,l2,ma);
			ans-=l;
		}
		cout<<ans<<endl;
	}
}
```

---

### 题解 15：题解：AT_abc440_f [ABC440F] Egoism

- 作者：lzdll（UID 925129）
- 发布时间：2026-01-18 20:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fa9nbsea

很水的一道题，可惜赛时没看。

## 做法
我们先考虑最优策略。首先最终的答案至少是 $\sum a_i$。然后有一些马比较整洁，即 $b_i=2$，可以使下一匹额外产生贡献。

先猜一下，假设 $b_i=2$ 的个数为 $cnt$，则我们可以额外贡献 $a_i$ 的前 $cnt$ 大。但是这样显然是不完全的，如果这前 $cnt$ 大的都是 $b_i=2$ 的，则无法全部贡献，此时取出 $b_i=2$ 中最小的，换上 $b_i=1$ 最大的即可。此外如果全都是 $b_i=2$ 的要特判一下。

然后发现这就是最优策略。使用权值线段树维护即可。需要维护前 $k$ 大的和，还需要维护第 $k$ 大的数用于判断特殊情况：若全局第 $cnt$ 大就是 $b_i=2$ 中的最小值，则需要替换。另外还需要对 $b_i=1$ 和 $b_i=2$ 开两个 `multiset` 维护最大值和最小值。
## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1000005;
int n,q,a[N],b[N];
int cnt,sum;
multiset<int>s[2];
#define lo (nw<<1)
#define ro (nw<<1|1)
#define md ((l+r)>>1)
struct node {
	int cnt,sum;
};
struct tree {
	node t[N<<2];
	void add(int nw,int l,int r,int x,int k) {
		if(l==r) {
			t[nw].cnt+=k;
			t[nw].sum+=k*x;
			return ;
		}
		if(x<=md) add(lo,l,md,x,k);
		else add(ro,md+1,r,x,k);
		t[nw].cnt=t[lo].cnt+t[ro].cnt;
		t[nw].sum=t[lo].sum+t[ro].sum;
	}
	int ask_sum(int nw,int l,int r,int k) {
		if(l==r) return k*l;
		if(k<=t[ro].cnt) return ask_sum(ro,md+1,r,k);
		else return t[ro].sum+ask_sum(lo,l,md,k-t[ro].cnt);
	}
	int ask_kth(int nw,int l,int r,int k) {
		if(l==r) return l;
		if(k<=t[ro].cnt) return ask_kth(ro,md+1,r,k);
		else return ask_kth(lo,l,md,k-t[ro].cnt);
	}
} tot,t2;

signed main() {
	std::ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>q;
	for(int i=1; i<=n; ++i) {
		cin>>a[i]>>b[i];
		sum+=a[i];
		cnt+=(b[i]==2);
		s[b[i]-1].insert(a[i]);
		tot.add(1,1,1000000,a[i],1);
		if(b[i]==2) t2.add(1,1,1000000,a[i],1);
	}
	while(q--) {
		int i,x,y;
		cin>>i>>x>>y;
		//del
		tot.add(1,1,1000000,a[i],-1);
		if(b[i]==2) t2.add(1,1,1000000,a[i],-1);
		auto it=s[b[i]-1].find(a[i]);
		s[b[i]-1].erase(it);
		sum-=a[i],cnt-=(b[i]==2);
		//add
		a[i]=x,b[i]=y;
		tot.add(1,1,1000000,a[i],1);
		if(b[i]==2) t2.add(1,1,1000000,a[i],1);
		s[b[i]-1].insert(a[i]);
		sum+=a[i],cnt+=(b[i]==2);
		//calc
		int ans=sum+tot.ask_sum(1,1,1000000,cnt);
		if(cnt&&n-cnt&&tot.ask_kth(1,1,1000000,cnt)==t2.ask_kth(1,1,1000000,cnt)) ans=ans-(*s[1].begin())+(*--s[0].end());
		if(cnt==n) ans-=(*s[1].begin());
		cout<<ans<<"\n";
	}
	return 0;
}
```
[赛后提交记录](https://atcoder.jp/contests/abc440/submissions/72443886)

---

### 题解 16：简单题

- 作者：GY程袁浩（UID 566363）
- 发布时间：2026-01-13 17:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jgdh9wcg

简单题。先不考虑修改，对于静态问题由于 $b_{i} \in \{1,2\}$，且第一个马的贡献为 $a_{i}$，因此所有 $a_{i}$ 都会被贡献一次，化简问题，我们将答案加 $\sum a_{i}$，此时 $b_{i}\in \{0,1\}$。如果一个马在 $b_{i}=2$ 的马后面才有贡献，那么贪心的将 $a_{i}$ 大的马放在 $b_{i}=2$ 的马后面一个位置。但是这个时候最左边 $b_{i}=2$ 的马必然不能贡献，贪心选 $a_{i}$ 最小的 $b_{i}=2$ 作为第一个 $b_{i}=2$ 的马，证明考虑 Exchange argument。

考虑维护上述过程，需要维护 $\sum a_{i}$，$b_{i}=2$ 的马的数量，$b_{i}=2$ 的 $a_{i}$ 最小的马的数量。对于 $a_{i}=2$ 的马用 `multiset` 维护 $a_{i}$ 即可，以及我们需要支持加数，删数，查询前 $k$ 大和。注意到数据范围 $10^{6}$ 直接权值线段树加线段树上二分就做完了。

时间复杂度 $O((n+Q) (\log V+\log n))$。

[通过代码](https://atcoder.jp/contests/abc440/submissions/72378260)。

---

### 题解 17：题解：AT_abc440_f [ABC440F] Egoism

- 作者：xiao7_Mr_10_（UID 961149）
- 发布时间：2026-01-13 17:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/letrbyw5

嘻嘻象题。

看到 $B_i$ 最大只有 $2$，所以可以把总贡献拆成 $A_i$ 的总和加上放在 $B_i= 2$ 后面的 $A_j$ 的总和。

考虑如何放置，令 $B_i = 2$ 的总数为 $m$。

- 如果 $A_i$ 的前 $m$ 大都是 $B_i = 2$，这说明不能取到的额外贡献前 $m$ 大之和，取前 $m-1$ 大之和然后再考虑取一下 $B_i = 1$ 这一部分最大的 $A_i$。

- 否则可以直接通过排列取到 $A_i$ 前 $m$ 大之和。

由于是全局问题，使用值域线段树维护即可，时间复杂度 $O(n \log V)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e6+5;
struct Point{
	int x,y;
}a[N];
int n,m,q,maxn=1e6;
struct Tree{
	int sum,cnt,maxn;
};
struct tree{
	Tree c[N*4];
	void updata(int x){
		c[x].sum=c[x<<1].sum+c[x<<1|1].sum;
		c[x].cnt=c[x<<1].cnt+c[x<<1|1].cnt;
	}
	void change(int x,int l,int r,int s,int k){
		if(l==r){
			c[x].sum+=k*l,c[x].cnt+=k;
			return;
		}int mid=(l+r)>>1;
		if(s<=mid)change(x<<1,l,mid,s,k);
		else change(x<<1|1,mid+1,r,s,k);updata(x); 
	}
	int query(int x,int l,int r,int k){
		if(k<=0)return 0 ;
		if(l==r)return l * min(c[x].cnt,k);int mid=(l+r)>>1;
		if(c[x<<1|1].cnt>=k)return query(x<<1|1,mid+1,r,k);
		return query(x<<1,l,mid,k-c[x<<1|1].cnt)+c[x<<1|1].sum;
	}
	int querymax(int x,int l,int r){
		if(l==r)return l;int mid=(l+r)>>1;
		if(c[x<<1|1].cnt>0)return querymax(x<<1|1,mid+1,r);
		return querymax(x<<1,l,mid);
	}
	int querymin(int x,int l,int r){
		if(l==r)return l;int mid=(l+r)>>1;
		if(c[x<<1].cnt>0)return querymin(x<<1,l,mid);
		return querymin(x<<1|1,mid+1,r);
	}
}tr1,tr2,tr3;int sum,cnt;
void xg(int x,int k,int op){
	tr1.change(1,1,maxn,x,k);sum+=k*x;
	if(op)tr2.change(1,1,maxn,x,k),cnt+=k;
	else tr3.change(1,1,maxn,x,k);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin >> n >> q;
	for(int i = 1;i <= n;i++){
		cin >> a[i].x >> a[i].y;
		xg(a[i].x,1,a[i].y-1);
	}
	while(q--){
		int id,x,y;
		cin >> id >> x >> y;
		xg(a[id].x,-1,a[id].y-1);
		a[id]=(Point){x,y};
		xg(a[id].x,1,a[id].y-1);
		if(!cnt) cout << sum << "\n";
		else if(cnt==n) cout << sum + tr1.query(1,1,maxn,n) - tr1.querymin(1,1,maxn) << "\n";
		else {
			int mul = tr1.query(1,1,maxn,cnt);
			if(tr2.query(1,1,maxn,cnt)==mul) mul = tr1.query(1,1,maxn,cnt-1) + tr3.querymax(1,1,maxn);
			cout << sum + mul << "\n";
		}
	}
	return 0;
}
```

---

