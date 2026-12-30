# AT_abc478_f [ABC478F] Min-First Search

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 二分, 单调栈
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc478_f

## 题目描述

给定一棵由 $N$ 个顶点 $1,2,\ldots,N$ 构成的树 $T$。按照以下过程，可以得到一个 $(1,2,\ldots,N)$ 的排列 $P$，记为 $f(T)$。

* 初始时，令序列 $P$ 为空序列 $()$，集合 $S={1}$。
* 重复以下操作 $N$ 次：

  * 令 $x$ 为 $S$ 中的最小值。从 $S$ 中删除 $x$，并将 $x$ 添加到 $P$ 的末尾。
  * 设顶点 $x$ 在树 $T$ 中相邻的顶点为 $v_1,v_2,\ldots,v_k$。对于每个 $i=1,2,\ldots,k$，如果 $v_i$ 尚未出现在 $P$ 中，则将 $v_i$ 加入 $S$。

给定一个 $(1,2,\ldots,N)$ 的排列

$$
Q=(Q_1,Q_2,\ldots,Q_N),
$$

求满足

$$
f(T)=Q
$$

的树 $T$ 的数量，并对 $998244353$ 取模。

特别地，两棵树被认为不同，当且仅当存在某一对顶点 $(u,v)$，使得这两棵树中一棵包含边 $(u,v)$，而另一棵不包含边 $(u,v)$。

## 输入格式

第一行一个正整数 $N$,表示 $N$ 个顶点。

第二行 $N$ 个正整数 $Q_1,Q_2,\cdots,Q_N$。

## 输出格式

输出一行表示答案，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
5
1 3 4 2 5
```

### 样例输出 #1

```text
8
```

### 样例输入 #2

```text
20
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
```

### 样例输出 #2

```text
868586527
```

### 样例输入 #3

```text
30
1 16 23 14 18 10 12 21 27 30 17 28 4 9 20 13 22 11 19 3 25 26 6 7 2 8 5 24 15 29
```

### 样例输出 #3

```text
910753763
```

## 提示

### 样例解释 1

例如，对于如下图所示的一棵树 $T$，有 $f(T)=Q$。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc478_f/3328e6721bb00235cb7a3be72d6416afd4420ea43e8f2bae852d71bc3e01329a.png)

求取 $f(T)$ 的过程如下图所示：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc478_f/45e57a8d719ac5ba1e00de6f030a56a64d0ba55b18ee266e2d3f2bdce6741842.png)

包括这棵树在内，共有如下图所示的 $8$ 棵树满足条件。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc478_f/8c1849f68b4f6b4c1f10da155f3966987a71f61b9545216fba67c64e5a153efb.png)

因此答案为 `8`。

### 样例解释 2

求满足条件的树的数量，并将答案对 $998244353$ 取模。

### 数据范围

* $1\le N\le 2\times10^5$
* $1\le Q_i\le N\quad(1\le i\le N)$
* 当 $1\le i<j\le N$ 时，有 $Q_i\ne Q_j$
* $Q_1=1$
* 输入中的所有值均为整数。

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：manboo（UID 1276888）
- 发布时间：2026-10-04 16:21
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/8kkuemy2

定义节点 $u$ 的父节点为 $f_u$，满足 $f_u$ 是与 $u$ 相连的点中，最早出现在 $Q$ 里的点。

求树的个数，其实就是给每个节点分配父节点，求分配的合法方案数。

设 $Q_i$ 的父节点为 $Q_j(j < i)$，在 $Q_j$ 加入到 $Q$ 中时，会把 $Q_i$ 加入到待选集合 $S$ 中。为了让 $Q_i$ 在轮到 $i$ 时，能从 $S$ 中取出加入到 $Q$ 中，需要满足 $Q_{j + 1}, Q_{j + 2}, \dots, Q_{i - 1}$ 都小于 $Q_i$（不然 $Q_i$ 会被提前取出），同时 $Q_i$ 是目前 $S$ 中最小的。发现第二个条件等价于，对于 $i$ 后面的 $Q_{i'}$ 的第一个条件。

因此，$Q_i$ 的父节点是 $Q_j$，只需要满足第一个条件即可。即，对于每个 $i$，求满足 $\max(Q_{j + 1}, Q_{j + 2}, \dots, Q_{i - 1}) < Q_i$ 的 $j$ 的数量。

设 $lst_i$ 表示满足 $j < i$ 且 $Q_j > Q_i$ 的最大 $j$。那么合法的父节点数量为 $(i - 1) - (lst_i - 1) = i - lst_i$，因为 $lst_i \sim i - 1$ 都是合法的。

单调栈维护单调下降子序列下标即可。

```cpp
int n, ans = 1, q[N];
int lst[N];
stack<int> st;
signed main(){
	n = read();
	for(int i = 1; i <= n; i++){
		q[i] = read();
		while(!st.empty() && q[st.top()] < q[i]) st.pop();
		if(st.empty()) lst[i] = 1;
		else lst[i] = st.top();
		st.push(i);
		if(i > 1) ans = (ans * (i - lst[i])) % mod;
	}
	print(ans);
	return 0;
}
```

---

### 题解 2：gunmu

- 作者：zhangjizhi_zako（UID 723989）
- 发布时间：2026-10-04 16:09
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/qs5lpi2m

省流：简略证明一点东西，SGT + 二分。

---

通过一些观察与猜测，可以发现 $(19!)\%998244353=868586527$，再加上前面的 $8$，可以猜测答案是由很多个数相乘得到的结果。

我们可以这么考虑：去找每个数可能的父亲，答案为父亲数之积。可以证明，对于一个排列，无论第 $i$ 个数前面组成的形态如何，他可能的父亲是一定的。

那么是哪些呢？

可以证明，其可能的父亲为位置从 $lst$ 到 $i-1$ 的数，其中 $lst$ 为 $[1,i-1]$ 中最后一个比他大的数的位置。

:::info[Proof]
首先证明在 $lst$ 之前的数不行。不难发现，如果你这么干，那么 $lst$ 必会在 $i$ 之后，不满足条件。

随后，在 $lst$ 之后的数，由于都比他们大，不管怎么排都会在他们后面。
:::

也就是说，你需要找到每个数的 $lst$。

由于我不会各种高级数据结构，这里我采用 SGT（或 ST 表）+ 二分的做法。具体来说，二分 $mid$，判断 $\min_{j=mid}^{i-1} a_i$ 是否大于 $a_i$，随后二分即可。

注意有时不一定存在 $lst$，此时其应当为 $1$。（可以让任意数的当他父亲）

[Code](https://atcoder.jp/contests/abc478/submissions/79743763)

---

### 题解 3：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：Wangchenxi2013（UID 1401495）
- 发布时间：2026-10-04 19:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/rc3rzec2

第一次切 F，纪念一下。
## 思路
首先 1 一定是要在最前面的，证明显然。

考虑其它点，发现一个点一定比他的父节点晚遍历到，也是可以考虑它的父节点的选择可能。

而且对于一个点，它一定不可能选择一个在给出的排列中在它前面且比它大的点前面的点的，这个可以考虑反证法：假如这两点为 $i$ 和 $j$，且 $p_i>p_j$ 与 $i<j$，其中 $p_i$ 代表 $i$ 在给出的排列中的位置。那么 $i$ 被加入集合的时间一定不比 $j$ 晚，假如同时在集合中，肯定也是会优先考虑 $i$ 的，与 $p_i>p_j$ 的假设矛盾，证毕。

于是除了 1 以外的所有点最远只能取到它前面第一个比它大的点，考虑单调栈维护即可。

## 代码
```c++
#include<bits/stdc++.h>
using namespace std;
#define int long long 
const int N=2e5+10;
const int mod=998244353;
int n,a[N],s[N],head;
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	if(a[1]!=1){
		cout<<0;return 0;
	}
	s[1]=1;
	head=1;
	int ans=1;
	for(int i=2;i<=n;i++){
		while(head&&a[s[head]]<=a[i])head--;
		if(head)ans*=(i-s[head]);
		else ans*=(i-1);
		ans%=mod;
		s[++head]=i;
	}
	cout<<ans;
}
```

---

### 题解 4：ABC478F 单调栈+数学归纳法

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-10-04 14:19
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/6th8zdcn

## 背景
这次 ABC 有点意思，单调栈和单调队列都出啊。可是，我被 D 硬控了 1h……

更多背景看[这里](https://www.luogu.com.cn/article/j1wvloqv)。

本题解适合想要保留部分独立思考的选手。

这是我的折叠框写法 V4。

## 正文
::::info[Question 1]
显然这个序列产生类似于优先队列。

观察序列中的第 $i$ 个数 $x=Q_i$，如果要把它加到树上，那么它选择的父节点 $f$ 在序列中需要满足什么必要条件呢？
::::
::::warning[Hint 1 分析]
从根节点到 $x$ 的路径上，会经过哪些点？
::::
::::success[Solution 1]
我们发现 $x$ 选择的父节点 $f$ 有一个必要条件：
- $f$ 在序列中必须出现在 $x$ 的前面。
::::
::::info[Question 2]
题目定义两棵树不同就是有任意一条边不同，也就是给每个点选一个父节点。在 $x$ 前面出现的 $f$ 中，哪些可以作为 $x$ 的父节点呢？
::::
::::warning[Hint 2 观察]
现在我们有了一个序列。
![](https://cdn.luogu.com.cn/upload/image_hosting/3deeisul.webp)

在序列中，如果 $f$ 出现不晚于 $y$，$y$ 出现不晚于 $x$，那么 $y$ 需要满足什么条件，这个序列才可能成立？
::::
::::success[Solution 2]
可以发现，当 $f$ 弹出之后，会把 $x$ 加入优先队列；而 $y$ 先弹出，说明 $y$ 的编号一定比 $x$ 小。

因此，$f$ 最早只能是 $x$ 前面第一个比它大的数；如果再早，中间就会出现一个编号比 $x$ 大的 $y$。

令 $i$ 为 $x$ 在序列中的位置，$k$ 为 $i$ 左边最近一个满足 $Q_k>Q_i$ 的位置。若不存在，规定 $k=1$。

那么 $x$ 的父节点位置 $p$ 必须满足 $k\le p<i$。也就是说，父节点可以选位置 $k,k+1,\dots,i-1$，共 $i-k$ 种。
::::
::::info[Question 3]
怎么证明满足前两个条件，一定是充分可以构造出这个序列的呢？
::::
::::warning[Hint 3 归纳]
使用归纳法。假设前 $i-1$ 次已经正确弹出，即弹出的序列恰好是 $Q_1,Q_2,\dots,Q_{i-1}$。

现在证明第 $i$ 次弹出 $x=Q_i$。

这时要满足两个条件：
- 此时 $x$ 在集合 $S$ 内。
- 此时 $S$ 中，没有比 $x$ 更小的元素。
::::
::::success[Solution 3]
对于第一条：因为 $x$ 的父节点位置 $p<i$，前面都正常弹出，所以父节点已经弹出，并把 $x$ 加入了 $S$。而前 $i-1$ 步没有弹出 $x$，所以此时 $x$ 仍在 $S$ 中。

对于第二条：只有当一个数 $z$ 在 $x$ 后面出现（位置 $j>i$），且 $z<x$，才有可能抢在 $x$ 前面弹出。但这时，由于 $x$ 比 $z$ 大且在 $z$ 前面，所以 $i$ 是 $j$ 左边一个“比 $z$ 大”的位置。设 $j$ 左边最近一个大于 $z$ 的位置为 $k_j$，则 $k_j\ge i$。根据父节点选择规则，$z$ 的父节点位置 $p_j\ge k_j\ge i$，即父节点位置至少是 $i$，在前 $i-1$ 步中还没弹出。父节点没弹出，所以 $z$ 还没进入 $S$。

因此，所有 $j>i$ 且 $Q_j<Q_i$ 的元素都不在 $S$ 中；而 $j<i$ 的元素早已弹出。所以当前 $S$ 中除了 $x$ 外，所有元素都大于 $x$。第 $i$ 步取最小值，必然取出 $x=Q_i$。

归纳基础：$i=1$ 时初始 $S=\{1\}$，而 $Q_1=1$，第一步弹出 $1$，成立。
::::
## 实现
::::warning[实现细节]
因为父节点的选择只依赖于“左边最近一个大于它的位置”，与后续选择无关，所以可以使用乘法原理计算方案数。

用单调栈维护 $k$。对于第 $i$ 个位置：
- 若栈为空，说明左边没有比 $Q_i$ 大的数，规定 $k=1$，可选个数为 $i-1$；
- 否则，栈顶就是 $k$，可选个数为 $i-k$。

将所有选择数相乘即可。
::::
::::success[AC Code]
```cpp
#include<iostream>
#include<stack> 
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
using namespace std;
const int MOD=998244353;
int a[200005];
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n;
	cin>>n;
	stack<int>stk;
	LL ans=1;
	F(i,1,n){
		cin>>a[i];
		while(!stk.empty()&&a[stk.top()]<a[i]){
			stk.pop();
		}
		if(i==1){
			stk.push(i);
			continue;
		}
		if(stk.empty()){
			(ans*=(i-1))%=MOD;
		}else{
			(ans*=(i-stk.top()))%=MOD;
		}
		stk.push(i);
	} 
	cout<<ans;
	return 0;
}
```
[AC Code](https://atcoder.jp/contests/abc478/submissions/79759225)。
::::
## 附记
预估难度：上位绿。

AI：本文用 DeepSleep 进行语言润色，且第三部分中部分繁琐的证明用 DeepSleep 进行形式化。

---

### 题解 5：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：CuteLightningBall（UID 920406）
- 发布时间：2026-10-04 19:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8ka7wqzt

E 题使用已死算法被卡飞，F 题赛后一秒过，愤怒喵！

看着非常不可做，从前往后还是从后往前都有些困难。那就按值域从小到大还是从大到小看呗。

发现只有最大的元素很有性质。全局来看，我们最不愿意选的点就是 $n$ 点。但是 $n$ 也可能在排列的中间，而不一定在最后一个位置，这是为什么呢？因为遍历完位于她之前的所有结点后只能选择她，然后才能继续。在排列上看，她把区间划为两半。前一半和后一半的过程本质相同，递归下去。她可以接在前一半的任何节点上，具体位置也不影响后续。所以再乘上前一半的节点个数就好了。

这里使用 ST 表找区间最大值位置。也可用单调栈优化至线性复杂度。

code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+8,M=998244353;
int n,a[N],lg[N],st[N][18],pos[N][18];
int maxpos(int l,int r)
{
	int d=lg[r-l+1];
	int mx=max(st[l][d],st[r-(1<<d)+1][d]);
	if(mx==st[l][d])	return pos[l][d];
	return pos[r-(1<<d)+1][d];
}
int solve(int l,int r)
{
	if(l>=r)	return 1;
	int p=maxpos(l,r);
	return solve(l,p-1)*(p-l+1)%M*solve(p+1,r)%M;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		st[i][0]=a[i];
		pos[i][0]=i;
	}
	for(int i=2;i<=n;i++)	lg[i]=lg[i>>1]+1;
	for(int i=1;i<18;i++)
		for(int j=1;j<=n;j++)
		{
			st[j][i]=max(st[j][i-1],st[j+(1<<(i-1))][i-1]);
			if(st[j][i]==st[j][i-1])	pos[j][i]=pos[j][i-1];
			else	pos[j][i]=pos[j+(1<<(i-1))][i-1];
		}
	cout<<solve(2,n);
	return 0;
}
```

---

### 题解 6：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：pipilong2024（UID 1258210）
- 发布时间：2026-10-04 11:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d6dsmeb2

我啥时候会这种数数题了？

## Solution
容易发现，题目中的搜索方式即为将传统意义上的 bfs 中的队列替换为优先队列，且优先队列的排序方式为按编号升序。但是发现这个并没有什么用。

不妨钦定无根树 $T$ 的根为 $1$，那么搜索顺序变为从根开始向下搜，每次从 $S$ 中编号最小的节点 $u$ 加入 $P$，并将 $u$ 的所有子节点加入 $S$。

为方便表示，若 $Q_i=j$，则记 $P_j=i$。不难得到，对于任意 $x$，均有 $P_{Q_x}=x$。

记节点 $i$ 的父亲为 $f_i$，显然必满足 $P_{f_i}<P_i$。那么若不考虑 $Q$ 搜索顺序的约束，对于每个 $i(1 \lt i \le n)$，$P_{f_i}$ 均有 $P_j(1 \le j \lt i)$ 共 $i-1$ 种取值。且对于 $f$ 每种不同的取值，都会唯一对应一种树 $T$。这是容易证明的，不少题目都是通过输入 $i$ 的父亲来建立有根树的。

下面考虑加入 $Q$ 搜索顺序的约束后，有哪些 $f$ 的取值是不合法的。

容易发现，对于数 $i,j$，若满足 $j<i$ 且 $Q_j>Q_i$，那么必有 $P_{f_{Q_i}}\ge P_{Q_j}$。否则若 $P_{f_{Q_i}} \lt P_{Q_j}$，即 $f_{Q_i}$ 比 $Q_j$ 更早加入 $P$，那么又因为 $Q_i<Q_j$，则 $Q_i$ 必然也比 $Q_j$ 更早加入 $P$，但这与 $i>j$ 矛盾，得证。

如此，对于数 $u$，记 $v$ 为满足 $v<u$ 且 $Q_v>Q_u$ 最大的数（若没有则取 $1$），则存在 $P_{Q_v} \le P_{f_{Q_u}} \lt P_{Q_u}$（即  $v \le P_{f_{Q_u}} \lt u$），即 $f_{Q_u}$ 只能是 $Q_v,Q_{v+1},\dots,Q_{u-1}$ 中的一个，共 $u-v$ 种取值，同时其中的每种取值必然均合法，由于已经保证了 $v$ 是满足条件中最大的数，合法性证明不难，此处略。

那么现在唯一的问题就是在于快速找 $v$，这其实是不难的，不妨开一个线段树，每次从 $(Q_u,N]$ 中找一个最大值（即 $v$），再将 $u$ 的值挂到 $Q_u$ 上。

然后就做完了。
:::info[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn = 2e5 + 10, mod = 998244353;
int n, q[maxn];
namespace SegTree {
	struct Tree {
		int tr[4 * maxn];
		void modify(int x, int l, int r, int q, int val) {
			if (l == r) {
				tr[x] = max(tr[x], val);
				return;
			}
			int mid = (l + r) >> 1;
			if (q <= mid) modify(x << 1, l, mid, q, val);
			else modify(x << 1 | 1, mid + 1, r, q, val);
			tr[x] = max(tr[x << 1], tr[x << 1 | 1]);
		}
		int query(int x, int l, int r, int ql, int qr) {
			if (ql > r || qr < l) return 0;
			if (ql <= l && r <= qr) return tr[x];
			int mid = (l + r) >> 1;
			return max(query(x << 1, l, mid, ql, qr),
			           query(x << 1 | 1, mid + 1, r, ql, qr));
		}
	};
}
using namespace SegTree;
Tree T;
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> q[i];
	int ans = 1;
	for (int i = 1; i <= n; i++) {
		int tmp = max(i - max(T.query(1, 1, n, q[i] + 1, n), 1LL), 1LL);
		//i=1 时 tmp 会算出来 0，这个时候乘一下直接炸掉了，所以外层还要对 1 做一个 max
		//内层的 max 是因为当找不到值时 query 会返回 0，但是显然 f_i 只有 i-1 种取值，自己不能是自己的父亲 
		ans = ans * tmp % mod;
		T.modify(1, 1, n, q[i], i);
	}
	cout << ans;
	return 0;
}
```
:::

---

### 题解 7：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：hiebb（UID 1389228）
- 发布时间：2026-10-04 07:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/i784lbno

考虑对每个点求合法父亲的数量。

一个显然的条件是 $f_i<i$，但这样不一定合法。考虑一个 $j<i,Q_j>Q_i$，则 $Q_i,Q_j$ 一定不能在一同在 $S$ 中出现，否则会先取出 $Q_i$ 而非 $Q_j$。因此，还需要满足 $f_i\ge l_i$，其中 $l_i$ 为上述最大的 $j$，不存在则为 $1$。最后的答案就是 $i-l_i$ 的积。$l_i$ 用单调栈维护即可。

时间复杂度 $O(n)$。
:::success[code]
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N=2e5+5,mod=998244353;
int n,q[N],ans=1;
stack<int>st;
signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++) cin>>q[i];
    for(int i=1;i<=n;i++){
        while(!st.empty()&&q[st.top()]<q[i]) st.pop();
        if(i>1) ans=1ll*ans*(i-(st.empty()?1:st.top()))%mod;
        st.push(i);
    }
    cout<<ans<<'\n';
    return 0;
}/*
*/
```
:::

---

### 题解 8：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-10-04 06:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/utex3v5b

注意到这样一个事情：如果存在数对 $(i,j)$ 满足 $Q_i > Q_j$，那么 $Q_j$ 的父亲一定是 $Q_i,Q_{i+1},\dots,Q_{j-1}$ 的其中一个，因为如果 $Q_j$ 的父亲在 $Q$ 序列中先于 $Q_i$ 出现就会优先扩展 $Q_j$ 而非 $Q_i$，而选择 $Q_i,Q_{i+1},\dots,Q_{j-1}$ 中任何一个做父亲都不会出现矛盾。

单调栈求出每个元素左边第一个比它大的元素的位置，乘法原理即可。

:::success[CODE]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e+5 + 5, mod = 998244353;
int n, ans = 1, stot;
int a[maxn], stk[maxn];
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        while (stot && a[stk[stot]] < a[i]) {
            // cout << "l: " << stk[stot] << '\n';
            stot--;
        }
        if (i != 1) ans = ans * min(i - stk[stot], i - 1) % mod;
        stk[++stot] = i;
    }
    cout << ans;
    return 0;
}
```

:::

---

### 题解 9：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-10-04 10:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g4wkwrtp

[$\mathcal{Link}$](https://atcoder.jp/contests/abc478/tasks/abc478_f)

第三次场切 F。

## 思路

很好玩的性质题。

我们从简单情况入手。

如果 $Q_i< Q_{i-1}$，那么 $i$ 只能连在 $i-1$ 之后，仅 $1$ 种。

如果 $Q_i> Q_{i-1}$ 且 $Q_i< Q_{i-2}$，那么 $i$ 可以连在 $i-2$ 或 $i-1$ 之后，有 $2$ 种。

如果 $Q_i> Q_{i-1}$，$Q_i> Q_{i-2}$ 且 $Q_i< Q_{i-3}$，那么 $i$ 可以连在 $i-3$，$i-2$ 或 $i-1$ 之后，有 $3$ 种。

$\cdots$

如果 $Q_i$ 大于前面所有数，那么有 $i-1$ 种。

我们注意到，$i$ 对答案的贡献与前面第一个比 $Q_i$ 大的数有关，记为 $l_i$。

则答案为 $\prod_{i=2}^n \min(i-1,i-l_i)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define _i128 __int128
#define oo 1000000000000000000
#define pii pair<int, int>
#define fi first
#define se second
#define for1(i, a, b) for (int i = (a); i <= (b); i++)
#define for2(i, a, b) for (int i = (a); i >= (b); i--)
#define pr(x) cout << #x << " = " << (x) << "\n"
const int N = 2e5 + 5, mod = 998244353;
int TT = 1;
int a[N], l[N];
int st[N], top;

void solve()
{
	int n; cin >> n;
	for1(i, 1, n){
		cin >> a[i];
		while (top && a[i] > a[st[top]]) top--;
		l[i] = st[top];
		st[++top] = i;
	}
	int ans = 1;
	for1(i, 2, n) ans = ans * min(i - 1, i - l[i]) % mod;
	cout << ans << "\n";
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    //freopen(".in", "r", stdin);
    //freopen(".out", "w", stdout);
    //cin >> TT;
    while (TT--)
        solve();

    return 0;
}
```

---

### 题解 10：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：Swordmaker（UID 1518144）
- 发布时间：2026-10-04 07:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/utdfprbn

赛时不开这题，赛后发现本题极唐，痛失 rating。

结论：一个点只可能连接在当前**最后**一个值**大于**它的节点的位置及以后。

考虑反证：设当前节点位置为 $i$，值为 $f_i$，上一个权值大于它的节点位置为 $j$，值为 $f_j$，上一个权值大于 $f_j$ 的节点位置为 $k$，若 $i$ 位置上的节点挂在 $[k,j)$ 之间的位置，由于 $f_i<f_j$，则必有 $i<j$，与 $i>j$ 矛盾，证毕。

所以只需用单调栈维护每个点前最后一个大于其的节点的位置即可，复杂度 $O(n)$。

[code](https://atcoder.jp/contests/abc478/submissions/79755272)

---

### 题解 11：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：ylnx_（UID 1664562）
- 发布时间：2026-10-04 17:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kt4tksqj

### 思路

对于当前的一个点 $x$，我们可以想到，它可以成为前面任意一个点的子节点，但是有可能不合法，那思考怎么放合法，可以想到，钦定一个 $y$，它比 $x$ 先被遍历到，然后分讨 $y$ 和 $x$ 的大小关系。

首先如果 $y$ 大于 $x$，那么 $x$ 必须是 $y$ 的子孙节点，因为如果不是的话，那就可以找到一个数 $z$，让 $x$ 成为 $z$ 的子节点后，$x$ 就会先被遍历，所以 $x$ 必须是 $y$ 的子孙节点。

然后是 $y$ 小于 $x$，那么可以随便放，因为怎么放，$y$ 都先被 $x$ 遍历。

那么我们可以想到，对于一个 $a_i$，令 $l_i$ 为 $i$ 左边最后一个大于 $a_i$ 的位置，$[l_i,i-1]$ 这个区间里面的节点都可以是 $a_i$ 的父节点，这个东西显然可以用单调栈维护，时间复杂度 $O(n)$。

代码如下：

```c++
#include<bits/stdc++.h>
#define int long long
#define rep(i,l,r) for(int i=l;i<=r;i++)
#define per(i,l,r) for(int i=l;i>=r;i--)
#define pb push_back
#define ull unsigned long long
using namespace std;
const int N=2e5+5;
const int mod=998244353;
struct seg1{
    int sum[4*N];
    void merge(int x){
        sum[x]=sum[x*2]+sum[x*2+1];
        return ;
    }
    void update(int x,int l,int r,int pos){
        if(l==r){
            sum[x]++;
            return ;
        }
        int mid=l+r>>1;
        if(pos<=mid)update(x*2,l,mid,pos);
        else update(x*2+1,mid+1,r,pos);
        merge(x);
        return ;
    }
    int query(int x,int l,int r,int L,int R){
        if(l>=L&&r<=R)return sum[x];
        int mid=l+r>>1;
        int ans=0;
        if(L<=mid)ans+=query(x*2,l,mid,L,R);
        if(mid<R)ans+=query(x*2+1,mid+1,r,L,R);
        return ans;
    }
}seg;
int n;
int a[N];
int l[N];
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n;
    rep(i,1,n)cin>>a[i];
    int ans=1;
    stack<int>s;
    per(i,n,1){
        while(s.size()&&a[i]>a[s.top()])l[s.top()]=i,s.pop();
        s.push(i);
    }
    while(s.size())l[s.top()]=1,s.pop();
    rep(i,2,n)ans=ans*(i-l[i])%mod;
    cout<<ans;
    return 0;
}
```

---

### 题解 12：abc478f

- 作者：zcEscortJ（UID 1159681）
- 发布时间：2026-10-03 21:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ijy05fcw

有意思题。

点是一个个取下来的，所以构造树的时候就一个个加上去。选择的父亲不同，方案就会不同。

考虑一个点能连到哪个父亲。设我们在处理点 $i$，想要将 $j$ 作为父节点。

其实条件只有一个，**在 $j+1 \sim i-1$ 中存在某个数 $k$ 小于 $i$ 不行**。因为在 $j$ 被选出后，$i$ 会立刻进入 $S$ 中，也就是说 $k$ 一定**不晚于** $i$ 进入 $S$。此时 $i<k$，意味着 $i$ 应当先于 $k$ 被选。

也就是说，假设点 $x$ 的下标为 $p_x$，$1 \sim p_i-1$ 中最后一个满足 $j>i$ 的 $j$ 的下标为 $p_j$，那么 $p_j \sim p_i-1$ 中的所有点都是合法的选项。此是 $i$ 的选择有 $p_i-p_j$ 种。

可以~~想当然的~~发现，所有点的选择都是独立的。毕竟我们之前发现的选择的方案数与实际树的形态没有关系。所以他们之间的答案应当**相乘**。

现在，问题转化为对于每个点 $i$ 求 $1 \sim p_i-1$ 中最后一个满足 $j>i$ 的 $j$ 的下标为 $p_j$。

显然这个答案与那些 $<i$ 的点没有关系，于是考虑按点编号的大小从大到小加点，将这些点的**下标**放到一个`set`里。由于此时`set`中所有的下标对应的数都 $>i$，因此我们找到的第一个小于 $p_i$ 的下标就是 $p_j$。

注意 $1$ 的情况。然后没了。复杂度 $O(n \log n)$。

ps：经过赛后交流，第二个部分也可以用单调栈实现。复杂度 $O(n)$。

::::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 2e5+5 , mod = 998244353 ;
int n ;
set < int > s ;
pair < int , int > a[N] ;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin >> n ;
    for( int i = 1 ; i <= n ; i ++ ) cin >> a[i].first , a[i].second = i ;
    sort( a+1 , a+n+1 ) ;
    int ans = 1 ;
    for( int i = n ; i >= 2 ; i -- )
    {
        auto pl = s.upper_bound( a[i].second ) ;
        if( pl == s.begin() ) ans = ans*(a[i].second-1)%mod ;
        else ans = ans*(a[i].second-*(prev(pl)))%mod ;
        s.insert( a[i].second ) ;
    }
    cout << ans ;
    return 0;
}
/*
*/
```
::::

---

### 题解 13：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：T0mato（UID 2068658）
- 发布时间：2026-10-04 10:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bqbqs8fx

# AT ABC 478 F 题解

我们发现题目说了这么长的规则，其实就是从节点 $1$ 开始，每次选一个目前能到达的节点编号最小的那一个去访问，直到访问完整棵树。

## 思路

我们首先发现，既然题目给出的序列 $a$ 是访问的顺序，那我们也按照题目的顺序来数有多少个不同的树。我们把构造出一个合法的树想成是每次把一个加入的节点接在别的节点下面。所以题目要求的总方案数就是 $a_i$ 可以接的方案数的乘积（有点绕，慢慢理解一下）。

其实从题目的第二个样例也可以观察出，$868586527 = 19! \bmod 998244353$。这更加确定了我们的思路是对的。 

那我们如何知道 $a_i$ 这个节点可以接在哪些节点呢？首先，必须接在 $j < i$ 的节点。然后在 $(j, i]$ 这个区间，最大值必须是 $a_i$。因为需要保持 $a_i$ 是这些节点里面最后访问到的。

我们成功把一个计数问题转换成了 RMQ 问题。我们需要对于每个 $a_i$ 找到 $a_j > a_i$ 且 $j < i$ 的最靠右下标 $j$，如果没有就让 $j$ 等于 $0$。最后就是把 $\max(1,i-j)$ 乘起来。记得取模。

## 代码

```cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair<ll,ll>
#define fi first
#define se second
#define endl '\n'
#define pb push_back
using namespace std;
const ll inf = 1e9;
const ll N = 200050;
const ll mod = 998244353;

ll n,a[N],t[4*N],sum;

void build(ll lb,ll rb,ll p){
    if (lb == rb){
        t[p] = a[lb];
        return;
    } ll mid = lb+(rb-lb)/2;
    build(lb,mid,2*p); build(mid+1,rb,2*p+1);
    t[p] = max(t[2*p],t[2*p+1]);
}
ll qmax(ll l,ll r,ll lb,ll rb,ll p){
    if (l > r || lb > rb) return -inf;
    if (l <= lb && r >= rb) return t[p];
    ll mid = lb+(rb-lb)/2;
    if (r <= mid) return qmax(l,r,lb,mid,2*p);
    else if (l > mid) return qmax(l,r,mid+1,rb,2*p+1);
    else return max(qmax(l,mid,lb,mid,2*p),qmax(mid+1,r,mid+1,rb,2*p+1));
}
// 上面是线段树RMQ的板子，因为我懒所以没用ST表
// ST表可以少一个log，但是把log当常数看没问题。

int main(){
    ios::sync_with_stdio(0); cin.tie(0); cout.tie(0); 
    cin >> n;
    for (ll i = 1; i <= n; i++) cin >> a[i];
    build(1,n,1);
    sum = 1;
    // 直接从3开始，因为a[1]和a[2]都只有一种方案
    for (ll i = 3; i <= n; i++){
        ll lb = 1,rb = i,ans = 0;
        // 二分出左边界
        while (lb <= rb){
            ll mid = lb+(rb-lb)/2;
            if (qmax(mid+1,i,1,n,1) > a[i]){
                lb = mid+1;
            } else {
                ans = mid;
                rb = mid-1;
            }
        }
        // 把答案乘上去
        sum = (sum*max(1LL,i-ans))%mod;
    }
    cout << sum;
    return 0;  
}

```

时间复杂度：$O(N \log^2 N)$

可以优化至：$O(N \log N)$

---

### 题解 14：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：Subway_hub（UID 1032797）
- 发布时间：2026-10-04 08:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xe7qvpv0

好玩的分析题。

::::info[Hint1]{}
很经典的正难则反，从 $Q$ 反推有多少 $T$。
::::

::::info[Hint2]{}
思考一下，对于任意一个 $Q_i$ 被加入 $S$ 中，那么一定是它的某个邻居加入 $S$ 带动它加入。
::::

::::info[Hint3]{}
在一棵树中，每个节点有且仅有一个在它之前被弹出的邻居。
::::

::::info[Hint4]{}
思考一下，钦定 $Q_j$ 为 $Q_i$ 的父节点，满足 $Q_j$ 是 Hint3 中的那个邻居。

显然 $Q_j$ 要小于 $Q_i$，那么从中我们可以推出什么？
::::

::::success[100pts]{}
从 Hint4 出发，那么满足的条件有：

* 一定形成在 $Q_i$ 前面有一段区间 $Q_{j+1}, Q_{j+2}, \dots, Q_{i-1}$。
* 而且 $\forall x \in (j,i), \quad Q_{x}<Q_{i}$。

所以方案数一定出自于此。

令 $L_i$ 表示左边第一个比它大的数：

* 若 $j < L_i$，按照上面结论一定不合法。
* 若 $j \ge L_i$，则对于位置 $i$ 有 $i - L_i$ 种选择。

最后 $Ans = \prod_{i=1}^{n}(i-L_i) \pmod{998244353}$。
::::

::::success[Code]{}
```cpp
    constexpr ll N = 2e5 + 5, mod = 998244353;
    int a[N], stk[N], top;
    void Main() {
        int n;
        cin >> n;
        for (int i = 1; i <= n; ++i)
            cin >> a[i];
        ll ans = 1;
        for (int i = 1; i <= n; ++i) {
            while (top && a[stk[top]] < a[i])
                --top;
            if (i >= 2) {
                int l = top ? stk[top] : 1;
                ans = ans * (i - l) % mod;
            }
            stk[++top] = i;
        }
        cout << ans;
    }
```
::::

---

### 题解 15：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-10-04 13:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rw3zaohp

选择父亲 $f_i$。

考虑一下咋个做。

蛙神已经过了吓哭。

大概是这样的算法：

```cpp
vector <int> f(vector <int> Tree[], int n){
    set <int> st;
    vector <int> perm, vis(n + 1, 0);
    st.insert(1);
    vis[1] = 1;
    while(st.size()){
        int u = *st.begin();
        st.erase(u);
        perm.push_back(u);
        for(auto v : Tree[u]){
            if(vis[v]) continue;
            vis[v] = 1;
            st.insert(v);
        }
    }
    return perm;
}
```


设顶点 $Q_j$ 的父亲出现位置为 $f_j$：
1. $f_j < j $。
2. 假设 $i<j$ 且 $Q_i > Q_j$。如果 $Q_j$ 在第 $i$ 步前加入了 $S$，那么 $Q_j<Q_i$，$Q_j$ 先输出。可是由于 $i < j$ 所以 $Q_j$ 后输出。矛盾。


设 $l_j=\max\{i<j\land Q_i>Q_j\}$。使用你喜欢的数据结构维护。

约束：$\max(l_j,1)\le f_j<j$。

那么答案就是 $\displaystyle \prod_{j=2}^nj-\max(l_j,1)$。

```cpp
#include<bits/stdc++.h>
#define endl '\n'
using namespace std;
const int maxn = 2e5 + 10;
const int mod = 998244353;
struct node{
    int l, r, max;
}t[maxn * 4];
#define ls id << 1
#define rs id << 1 | 1
void up(int id){
    t[id].max = max(t[ls].max, t[rs].max);
}
void build(int id, int l, int r){
    t[id].l = l, t[id].r = r, t[id].max = 0;
    if(l == r) return ;
    int mid = (l + r) >> 1;
    build(ls, l, mid);
    build(rs, mid + 1, r);
}
void insert(int id, int pos, int x){
    if(t[id].l > pos || pos > t[id].r) return ;
    if(t[id].l == t[id].r){
        t[id].max = x;
        return ;
    }
    insert(ls, pos, x);
    insert(rs, pos, x);
    up(id);
}
int query(int id, int l, int r){
    if(t[id].l > r || l > t[id].r) return 0;
    if(l <= t[id].l && t[id].r <= r) return t[id].max;
    return max(query(ls, l, r), query(rs, l, r));
}
int q[maxn], l[maxn];
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    int n;
    cin >> n;
    for(int i = 1; i <= n; i++) cin >> q[i];
    build(1, 1, n);
    for(int i = 1; i <= n; i++){
        l[i] = query(1, q[i], n);
        insert(1, q[i], i);
    }
    long long ans = 1;
    for(int i = 2; i <= n; i++){
        ans *= (i - max(l[i], 1));
        ans %= mod;
    }
    cout << ans;
    return 0;
}

```

---

### 题解 16：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：Corrfunction（UID 1820185）
- 发布时间：2026-10-04 10:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/llumoj8k

## Statement

> 对于一个树，以 1 为根用小根堆做 BFS 遍历，按遍历顺序可生成一个 $(1, 2, \dots , N)$ 的排列。
> 
> 现给出一个按此规则生成的排列 $Q = (1, 2, \dots , N)$，问有多少种树可以生成这个排列。答案对 $998244353$ 取模。
> 
> 数据范围：$1 \leq N \leq 2 \times 10^5$

## Solution

我们可以想象现在是一个按照给出序列的顺序不断加入对应节点的过程。每个节点只能选择接在前面节点中的一个，因为若前面的节点接在后面节点上，遍历顺序一定不合法。

从样例 2 中可以注意到，递增序列中每个节点 $i$ （除了 $i = 1$）可以选择接到前 $i - 1$ 的任一节点上，这是因为我们前面的数更小，在我们按序列顺序插入节点的情境下满足前面的小数被先遍历到是天然成立的。因此答案为 $19!$。

进一步考察类似样例 1 的更复杂的情况，如 $(\dots, 5, 2, 3, 4)$，此时关注节点 4 的插入：

- 同样例 2 的逻辑，节点 4 可以接在节点 5，2，3 上都因为之间的 2，3 更小不会影响遍历顺序。

- 但若接在 5 更前面的节点上，因为此时 4 没有被比它大的数 5 隔断在外侧连通块中，导致 4 更小，会先于 5 被遍历，不合法。

因此可以得出结论了，我们找到左侧第一个 $> Q_i$ 的数的下标 $j < i$，那么 $Q_i$ 的可以选择接在 $Q_j, Q_{j + 1}, \dots, Q_{i - 1}$ 节点上，插入方式有 $i - j$ 种。

单调栈维护即可，时间复杂度：$\mathcal{O}(N)$。

## Code

```cpp
void solve() {
    int n;
    cin >> n;

    vector<int> a(n + 1);
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    stack<int> st;
    ll ans = 1;
    for (int i = 1; i <= n; i++) {
        while (!st.empty() && a[st.top()] <= a[i]) st.pop();
        int j = st.empty() ? 1 : st.top();
        if (i != 1) ans = (ans * (i - j)) % MOD;
        st.push(i);
    }

    cout << ans;
}
```

---

### 题解 17：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-10-04 15:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/52rlsny6

## 题意简述

对于一棵树 $T$，定义 $f(T) = p$ 为按照如下方式生成的序列：

- $p$ 初始为空。有一个集合 $S$，初始为 $\{1\}$。
- 反复执行以下操作 $n$ 次：取 $x = \min_{v \in S} v$，在 $p$ 的末尾添加 $x$。将 $x$ 从 $S$ 删去，并在 $S$ 中添加 $x$ 的所有不在 $p$ 中的邻接结点。

给定 $\{p_n\}$，求满足 $f(T) = p$ 的树的数量。$n \le 2 \times 10^5$。

## 思路

考虑 $p_i$ 的父亲 $f_{p_i}$ 可以是谁。

如果我们把 $T$ 的根看作 $1$，则父亲选后儿子才能添加入 $S$。故 $f_{p_i}$ 一定是某个 $p_j(j < i)$。

对于任意的满足 $p_k > p_i$ 且 $k < i$ 的 $k$，$k$ 一定在 $f_{p_i}$ 前被访问，否则根据题目条件，$p_k$ 一定会被拖到 $p_i$ 后访问。

所以 $j$ 应当满足 $\max_{k=j+1}^{i-1} p_k \le p_i$。而如果这个条件满足，则根据题目性质 $p_i$ 确实会被拖到所有 $p_k$ 之后处理，符合条件。

而 $j$ 的取值范围的左端点即 $\max_{k < i \land p_k > p_i} k$，右端点即 $i - 1$，可以使用单调栈 $O(n)$ 求出。特别地，如果不存在这样的值，则 $j$ 可取 $[1, i)$。根据乘法原理，将所有结点选父亲的方案数相乘即可。

## 代码

```cpp
#include <atcoder/all>
#include <bits/stdc++.h>
using namespace std;
using namespace atcoder;
using mint = modint998244353;
int n;
int p[200007];
stack<int> stk;
mint ans = 1;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n;
  for (int i = 1; i <= n; i++) {
    cin >> p[i];
    while (!stk.empty() && p[stk.top()] < p[i])
      stk.pop();
    if (i >= 2)
      ans *= stk.empty() ? i - 1 : i - stk.top();
    stk.emplace(i);
  }
  cout << ans.val() << '\n';
}
```

---

### 题解 18：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：talent_wei（UID 1074372）
- 发布时间：2026-10-04 11:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7f4szcx3

仔细感受一下 $f(T)$ 的生成过程，其实非常的像 dijkstra。具体的，每一次在已经发现的点中挑一个最小的，然后占领这个节点继续发现。

大概能猜出来是要 dp 计数。这个过程其实对于树高什么的都没有什么太好的性质，而且 $n$ 也很大。所以我们直接考虑最朴素的逐步的生成这颗树。

设 $f_i$ 表示只有前 $i$ 个节点，那么有多少种合法树。考虑生成 $f_{i + 1}$。考虑一个特殊的情况，$a_{i + 1} > \max(a_1,...,a_i)$，那么明显 $i + 1$ 是可以随便放的，因为无论如何他都最后被取走。这意味着，在原先的树上加一个节点，唯一的变数就是这个节点在生成序列中可能并不在最后一个，而其他的在生成序列中次序是不变的。换言之，我们只需要保证这个新加的节点在比他大的所有节点中最晚被选走的时刻之后被发现就行了。

设 $k_i$ 为 $a_{k_i}$ 比 $a_i$ 大的最大下标，$a_i$ 肯定不能放在 $k_i$ 及以前的所有节点上。反过来，$a_i$ 可以放在 $k_i$ 以后的任意节点上。那么 $f_i = f_{i - 1} \times (i - k_i) \bmod 998244353$ 。其中 $k_i \ge 1$。

答案即为 $f_n$。

时间复杂度：$O(n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define LL __int128
#define pii pair < int , int >
#define mp(i, j) make_pair(i, j)

const int N = 2e5 + 5;
const int mod = 998244353;
ll n, a[N], f[N], k[N];

void solvetask() {
	cin >> n;
	deque < int > q;
	q.push_back(1);
	for(int i = 1; i <= n; i++) {
		cin >> a[i];
		while(q.back() > 1 && a[q.back()] < a[i]) q.pop_back();
		k[i] = q.back();
		if(i > 1) q.push_back(i); 
	}
	f[1] = 1;
	for(int i = 2; i <= n; i++) 
		f[i] = f[i - 1] * (i - k[i]) % mod;
	cout << f[n] << "\n";
	return;
}

int main() {
	ios::sync_with_stdio(false);
	int T = 1;
	while(T --) solvetask();
	return 0;
}


```

---

### 题解 19：题解：AT_abc478_f [ABC478F] Min-First Search

- 作者：reinforest（UID 814556）
- 发布时间：2026-10-04 10:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cevqlk7v

设排列 $p$ 为输入的数组，可以知道对于 $p$ 的每一个前缀 $i$，$p_1,p_2,\cdots,p_i$ 在树上构成一个连通块。

因此，考虑已经加入点 $p_1,p_2,\cdots,p_{i-1}$，构成了一棵树，现在加入 $p_{i}$ 带来的贡献。

不难发现，设 $j$ 为满足 $p_j > p_i, j<i$ 的最大下标，如果 $p_i$ 与 $p_{1},p_2,\cdots,p_{j-1}$ 有连边，那么在“最小值遍历”的过程中 $p_i$ 一定出现在 $p_j$ 之前，不合法。

同时，如果 $p_i$ 与 $p_j,p_{j+1},\cdots,p_{i-1}$ 连边，由于 $j$ 的最大性保证了，$p_{j+1},p_{j+1},\cdots,p_{i-1}$ 都小于 $p_i$，所以 $p_i$ 一定出现在这些数之后，是一种合法的连接方案。

因此，设 $l_i$ 表示满足 $p_j > p_i ,j<i$ 的最大下标 $j$，答案就是 $\prod_{i=2}^n (i-l_i)$。

细节实现上，可以令 $p_1 = \infty$。

这样保证了当 $j<i$ 时全部 $p_j < p_i$ 的情况：此时 $p_i$ 可以向全部的 $p_1,p_2,\cdots,p_{i-1}$ 连边。

求出 $l_i$ 表示满足 $p_j > p_i ,j<i$ 的最大下标 $j$ 是经典的单调栈模板题。

时间复杂度线性。
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
constexpr ll N=2e5+5,modd=998244353; 
ll n,p[N],stk[N],tp,ans=1;
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>p[i];
	p[1]=N;stk[++tp]=1;
	for(int i=2;i<=n;i++){
		while(tp && p[stk[tp]]<p[i]){
			tp--;
		}
		ans=(ans*(i-stk[tp])%modd);
		stk[++tp]=i;
	}
	cout<<(ans%modd+modd)%modd<<"\n";
	return 0;
} 

```

---

