# AT_arc200_c [ARC200C] Movie Theater

- 难度：提高+/省选−（difficulty=5）
- 标签：图论建模, 拓扑排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc200_c

## 题目描述

给定正整数 $N$ 和长度为 $N$ 的正整数序列 $L=(L_1,L_2,\ldots,L_N),R=(R_1,R_2,\ldots,R_N)$。这里保证 $L_1,L_2,\ldots,L_N,R_1,R_2,\ldots,R_N$ 互不相同。

某电影院有 $N$ 个座位，左右排成一行。从左到右第 $i$ 个座位称为座位 $i$。

有 $N$ 个人（编号 $1$ 到 $N$）来到电影院。你需要为每个人分配一个座位。若将第 $i$ 个人分配到座位 $P_i$，则第 $i$ 个人会在时刻 $L_i$ 经过座位 $1,2,\ldots,P_i-1$ 并坐到座位 $P_i$，在时刻 $R_i$ 经过座位 $1,2,\ldots,P_i-1$ 离开座位。

第 $i$ 个人的**不满度**定义为在时刻 $L_i$ 到 $R_i$ 之间（不包括 $L_i,R_i$）被其他人经过座位 $P_i$ 的次数。

请你在所有使 $1,2,\ldots,N$ 的排列 $P$ 中，找到总不满度最小且字典序最小的 $P$。

有 $T$ 组测试数据，请分别输出答案。

## 输入格式

输入按以下格式从标准输入读入。

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组测试数据格式如下：

> $N$  
> $L_1$ $R_1$  
> $L_2$ $R_2$  
> $\vdots$  
> $L_N$ $R_N$

## 输出格式

输出 $T$ 行。

第 $i$ 行输出第 $i$ 组测试数据中，使所有人的不满度总和最小且字典序最小的排列 $P$，用空格分隔。

## 样例

### 样例输入 #1

```text
3
3
1 5
2 3
4 6
4
1 5
2 6
3 7
4 8
6
6 10
2 11
7 8
1 9
3 4
5 12
```

### 样例输出 #1

```text
2 1 3
1 2 3 4
2 4 1 5 3 6
```

## 提示

### 数据范围

- $1\leq T\leq 500$
- $1\leq N\leq 500$
- $1\leq L_i < R_i \leq 2N$
- $L_1,L_2,\ldots,L_N,R_1,R_2,\ldots,R_N$ 互不相同
- 所有测试数据中 $N$ 的总和不超过 $500$
- 输入的所有值均为整数

### 样例解释 1

对于第 $1$ 组测试数据，若 $P=(2,1,3)$，过程如下：

- 时刻 $1$：第 $1$ 个人坐到座位 $2$。
- 时刻 $2$：第 $2$ 个人坐到座位 $1$。
- 时刻 $3$：第 $2$ 个人离开座位 $1$。
- 时刻 $4$：第 $3$ 个人坐到座位 $3$，第 $1$ 个人的不满度增加 $1$。
- 时刻 $5$：第 $1$ 个人离开座位 $2$。
- 时刻 $6$：第 $3$ 个人离开座位 $3$。

此时总不满度为 $1$。无法使总不满度小于 $1$，且 $P=(2,1,3)$ 是所有总不满度为 $1$ 的排列中字典序最小的。因此答案为 $P=(2,1,3)$。

对于第 $2$ 组测试数据，无论如何分配，所有人的总不满度都是 $6$。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc200_c [ARC200C] Movie Theater

- 作者：WorldMachine（UID 879904）
- 发布时间：2025-06-19 09:34
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/jh9vts17

考虑第 $i$ 个人和第 $j$ 个人之间的贡献。

- 若 $[L_i,R_i]$ 和 $[L_j,R_j]$ 不相交，则不会产生贡献；
- 若 $[L_i,R_i]$ 和 $[L_j,R_j]$ 相交但不包含，则贡献恒为 $1$；
- 若 $[L_i,R_i]$ 包含了 $[L_j,R_j]$，则 $j$ 的座位在 $i$ 前面更优，否则会产生 $2$ 的贡献。

因此对于包含区间 $[L_j,R_j]\subset[L_i,R_i]$，要求 $P_j<P_i$，把图建出来是一个 DAG，那就是要求字典序最小的**逆拓扑序**，也就是 [CF825E](https://www.luogu.com.cn/problem/CF825E)。

每次取出编号最小的零度点的做法是有问题的，因为会有一个编号较小的点在一个编号较大的点的后面的情况。为了使编号小的位置分配到较小的值，建反图，每次取出编号最大的零度点，并从 $n$ 到 $1$ 赋值，这样把大的数先消耗掉，剩下的就是小的数。

（如果你用的假贪心正着做甚至可以过样例，因为这个吃了一发罚时）

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 505;
int T, n, l[N], r[N], d[N], tot, p[N];
basic_string<int> G[N];
priority_queue<int> Q;
int main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> T;
	while (T--) {
		cin >> n;
		for (int i = 1; i <= n; i++) cin >> l[i] >> r[i];
		for (int i = 1; i <= n; i++) {
			for (int j = 1; j <= n; j++) {
				if (i != j && l[i] < l[j] && r[i] > r[j]) G[i] += j, d[j]++;
			}
		}
		for (int i = 1; i <= n; i++) if (!d[i]) Q.push(i);
		tot = 0;
		while (Q.size()) {
			int u = Q.top(); Q.pop(), p[u] = ++tot;
			for (int v : G[u]) if (!--d[v]) Q.push(v);
		}
		for (int i = 1; i <= n; i++) cout << n - p[i] + 1 << ' ';
		cout << '\n';
		for (int i = 1; i <= n; i++) G[i].clear(), d[i] = 0;
	}
}
```

---

### 题解 2：题解：AT_arc200_c [ARC200C] Movie Theater

- 作者：masterhuang（UID 365021）
- 发布时间：2025-07-26 22:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/enn25s6e

## C (Movie Theater)

### 题意

给定 $n$ 和两个长为 $n$ 的序列 $l_{1\sim n},r_{1\sim n}$。

一家电影院有 $n$ 个座位，从左到右排成一排。

$n$ 个人依次来这家电影院看电影。你为每个人分配了一个座位。假设 $p_i$ 是分配给 $i$ 的座位。

$i$ 在 $l_i$ 到达，穿过座位 $1, 2, \dots, p_i - 1$ 坐到座位 $p_i$。在 $r_i$ 离开，穿过座位 $1, 2, \dots, p_i - 1$ 离开。

在开区间 $(l_i,r_i)$ 的时间段内，其他人穿过座位 $p_i$ 的次数就是 $i$ 的不满意。

求 $1\sim n$ 的字典序最小排列 $p$，使得从 $1$ 到 $n$ 的所有人的总不满意度最小。

$1\le n\le {\color{red}{5\times 10^5}},1\le l_i,r_i\le 2n$，保证所有 $l_i,r_i$ 互不相同。

### 题解

这里给出一个 $\mathcal{O}(n\log n)$ 的做法。

- 前置题目 [CF825E](https://www.luogu.com.cn/problem/CF825E)，[此题代码](https://codeforces.com/contest/825/submission/330942651)。

这题发现对一对点算贡献比较好刻画。

考虑第 $i$ 个人和第 $j$ 个人之间的贡献。令 $S_i=[l_i,r_i]$。

*   若 $S_i$ 和 $S_j$ 不相交，则不会产生贡献；
*   若 $S_i$ 和 $S_j$ 相交但不包含，则贡献恒为 $1$；
*   若 $S_i$ 包含了 $S_j$，则 $j$ 的座位在 $i$ 前面更优，否则会产生 $2$ 的贡献。

因此对于包含区间 $S_j \sube S_i$，要求 $p_j < p_i$，把图建出来是一个 **DAG**，那就是要求字典序最小的 **逆拓扑序**，也就是前置题目。

具体做法就是把图 **建反图**，每次找到入度被清零的 **编号最大** 的点，**拓扑序倒序** 放入这个点，用堆维护编号最大。

> 这个做法看着很违反直觉，具体证明和思路最后再说。

---

但是这样直接建图是 $\mathcal{O}(n^2)$ 的，我们考虑 **数据结构优化建图**。

**反图的连边** 是形如 $l_i\le l_j,r_j\le r_i\Rightarrow i\to j$。

考虑二维数点咋做这题就咋做。

按照 $r$ 从小到大扫描，每次 **加入** 就往 $l_x$ **前缀** 对应树状数组节点加入点 $x$。

加入就是类似前缀和连边。设当前树状数组某个点 $i$ 代表了 $b_i=u$，那么新建点 $v$，连边 $v\to u,v\to x$，然后 $b_i=v$。

然后 **查询** 就找到 $l_x$ **后缀** 对应的树状数组节点，连边 $x\to b_i$ 即可。

前缀对应的树状数组节点形如 `for(;w;w&=(w-1))`，后缀形如 `for(;w<=2*n;w+=w&-w)`。

这样点边数均为 $\mathcal{O}(n\log n)$。然后注意加入的 **虚点** 用队列而不是堆维护，避免退化到 $\mathcal{O}(n\log^2 n)$。

[$\bf{record}$](https://atcoder.jp/contests/arc200/submissions/67962950)

---

来看最小的 **逆拓扑序**，最朴素的想法是每次找到入度被清零的，编号最小的点加入。

- 但是小的点藏在很大的点后面就坠机了。

考虑逆序字典序的限制依次形如：$1$ 放的位置最小，$2$ 放的位置最小，一直到 $n$ 放的位置最小。

考虑 **原图中出度** 为 $0$ 的所有点，把其他的放入 $n$ 一定劣与放最大的。并且这些点的放置不影响其他点！

于是每次放最大的，删除递归即可。就是上面说的过程。

---

### 题解 3：题解：AT_arc200_c [ARC200C] Movie Theater

- 作者：FS_NEO（UID 537654）
- 发布时间：2025-11-13 23:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3j0gwaq6

考虑一对区间 $(i,j)$ 对答案的贡献，显然：

*  若相离，贡献为 $0$；
*  若相交但不包含，贡献为 $1$；
*  若包含，贡献为 $2 \times [P_{in}>P_{out}]$。

为了最小化答案，我们应该让包含关系的内部区间的 $P_i$ 小。于是从内部区间向外部区间连边，最优方案就是 DAG 的拓扑序。由于要最小化 $P$ 的字典序，用菜肴制作的套路跑反图最大字典序解决。

```cpp

/*

		2025.11.13

  * Happy Zenith Noises *

*/
#include<bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define pb push_back
#define RG register
using namespace std;
typedef pair<int,int>P;
typedef pair<int,P>PP;
const int MAXN=1005;
int n,l[MAXN],r[MAXN],in[MAXN],ans[MAXN],tot;
vector<int>g[MAXN];
void solve(){
	cin>>n;tot=n;
	for(int i=1;i<=n;i++)cin>>l[i]>>r[i],in[i]=0,g[i].clear();
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			if(l[j]>l[i]&&r[j]<r[i])g[i].pb(j),in[j]++;
		}
	}
	priority_queue<int>q;
	for(int i=1;i<=n;i++)if(!in[i])q.push(i);
	while(!q.empty()){
		int x=q.top();q.pop();ans[x]=tot--;
		for(int i:g[x]){
			in[i]--;
			if(!in[i])q.push(i);
		}
	}
	for(int i=1;i<=n;i++)cout<<ans[i]<<" ";cout<<"\n";
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	int T;cin>>T;
	while(T--)solve();
	return 0;
}

```

---

### 题解 4：题解：AT_arc200_c [ARC200C] Movie Theater

- 作者：Galois_Field_1048576（UID 360265）
- 发布时间：2025-06-25 16:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q1yg1bu4

我们来看看两个人到底会产生多少不满度。如果区间完全嵌套 $I_a \subset I_b$，如果 $a$ 先于 $b$ 则贡献 $0$，反之为 $2$。如果 $I_a \cap I_b \ne \varnothing$ 且非前述情况，则不满度固定为 $1$。于是只需要包含关系最小就好。

我们对于每个没有被标号的点 $u$，让所有满足 $I_v \subset I_u$ 的 $v$ 先取得标号，而如何确定 $I_v$ 及被其包含的标号是一个一模一样的子问题。因此递归即可。

```cpp
void solve() {
    int n;
    cin >> n;
    vector<array<int, 2>> a(n);
    for (auto &[i, j] : a) cin >> i >> j;
    vector<int> ans(n);
    int here = 1;
    for (int i : range(n))
        if (ans[i] == 0) {
            auto recur = [&](auto &&slf, int i) -> void {
                for (int j : range(i + 1, n))
                    if (ans[j] == 0 && a[j][0] >= a[i][0] && a[j][1] <= a[i][1]) slf(slf, j);
                ans[i] = here, here++;
            };
            recur(recur, i);
        }
    for (int i : ans) cout << i << " ";
    cout << endl;
}
```

---

### 题解 5：题解：AT_arc200_c [ARC200C] Movie Theater

- 作者：SDSXC（UID 592664）
- 发布时间：2025-06-18 22:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ryen6dlk

为啥这题官解是 $O(n^3)$ 的啊。有一个朴素实现 $O(n^2)$ ，精细实现 $O(n\log n)$ 的做法。

首先我们还是像原题解一样观察到如果两个区间互相包含，那么小的一定要排在大的前面，否则随便排。

看到这个约束条件我们不难想到拓扑排序，但问题是直接用堆优化拓扑排序得到的是原排列的逆排列字典序最小的方案，所以我们套用经典结论，只要反向连边，求解字典序最大的方案，然后倒序输出就对了。

这个东西朴素实现是 $O(n^2)$ 的连边，$O(n\log n)$ 拓扑排序。如果使用一些主席树优化建图并精细实现或者一些其他类似的科技可以做到 $O(n\log n)$。

$O(n^2)$ 的代码，$O(n\log n)$ 的我没写。


```cpp
#include<bits/stdc++.h>
#define N 509
using namespace std;
basic_string<int> g[N];
priority_queue<int> pq;
int l[N],r[N],n;
int p[N],tot;
int in[N];
void solve(){
	cin>>n;tot=0;
	for(int i=1;i<=n;i++){
		g[i].clear();
		cin>>l[i]>>r[i];
		for(int j=1;j<i;j++){
			if(l[i]<l[j]&&r[i]>r[j]) g[i]+=j,in[j]++;
			else if(l[i]>l[j]&&r[j]>r[i]) g[j]+=i,in[i]++;
		}
	}
	for(int i=1;i<=n;i++)if(!in[i]) pq.push(i);
	while(!pq.empty()){
		int u=pq.top();pq.pop();p[u]=n+1-(++tot);
		for(int v:g[u]){
			--in[v];
			if(!in[v]) pq.push(v);
		}
	}
	for(int i=1;i<=n;i++) cout<<p[i]<<" ";cout<<"\n";
}
int main(){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	int T;cin>>T;while(T--) solve();
	return 0;
}
```

---

### 题解 6：AT arc200 C - Movie Theater 题解

- 作者：Rosabel（UID 1367429）
- 发布时间：2025-06-18 15:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/klrr4wom

个人认为本场比赛最简单的题目。

一般遇到最小化总贡献的采取手段之一是观察每一个子贡献。这里的体现是二元组 $(i,j)$。当两个区间相交但不包含时，无论 $p$ 的大小关系如何，贡献一定为 $1$。当两个区间包含时，小区间的 $p$ 大于大区间的 $p$ 贡献为 $2$，反之为 $0$。当两个区间相离时，贡献一定为 $0$。所以我们能够根据 $p$ 调整的情况是包含。贪心地想，尽可能让所有这样的情况都取到 $0$。由于所有端点均不相同，所以区间包含关系是严格偏序。也就是不可能形成自环。那么必然有拓扑序。那么此时可以已经可以通过区间包含关系建边跑拓扑排序得到一组解了。

接下来是本题第二个要点。笔者一开始的思路是对原图进行拓扑排序 + 小根堆。发现这么排序下来是对排列顺序最小化字典序。而题目中所要求的 $p$ 是排列顺序的逆排列。那么此时可以对反图进行拓扑排序 + 大根堆。严格证明可以参考 CF825E 的一些题解。这里给个感性证明。由于是对反图进行拓扑排序 + 大根堆，所以一个较小的数会在尽可能晚的时候被弹出。在 $p$ 上的体现是对应位置的 $p$ 为尽可能的小。

[code](https://atcoder.jp/contests/arc200/submissions/66808850)

---

### 题解 7：[ARC200C] Movie Theater

- 作者：zhangbo1000（UID 760291）
- 发布时间：2025-06-18 12:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mynq5w50

先分类讨论：

- 两个人的时间完全没有交集。
  - 显然对答案无影响。
- 两个人的时间交叉但不包含。
  - 不妨设两人分别为 $i,j,L_i<L_j$，那么：
    - 如果 $i$ 坐在 $j$ 前面，那么 $j$ 来的时候会挡 $i$ 一下。
    - 否则，$i$ 走的时候会挡 $j$ 一下，因此这两个人不管怎么坐都对答案影响一样。
  - 所以这样两个人的位置也不需要考虑。
- 两个人的时间存在包含关系：
  - 如果时间短的人坐在时间长的人前，对答案完全没影响；否则，他会挡住后者两次，因此，他应该坐在前面。

因此，我们可以在 $O(n^2)$ 时间处理出若干组限制 $(i,j)$：$i$ 应该坐在 $j$ 前面。我们暂且称这种情况为“若 $j$ 的座位还未安排，$j$ 限制 $i$”。

区间的包含关系不会成环，所以我们有办法满足所有限制条件：倒序安排每个座位给当前编号最大的，不被限制的人。

有的人可能想到另一种贪心思路：正序安排每个座位给当前编号最小的，不限制他人的人。

这是错误的，因为可能出现 $j$ 限制 $i$ 而 $j<i$ 的情况，这种情况下前一种策略可以尽可能提前 $j$ 的位置，而后一种策略会优先安排不限制他人的编号小的人。

这么说可能有点抽象，来看一个例子：总共 $4$ 人，$1$ 限制 $3$，$1$ 限制 $4$，那么前一种策略会把 $1$ 号座位给 $2$，然后 $2$ 号座位给 $3$，然后 $3$ 号座位给 $4$，最后 $1$ 坐在了 $4$ 号座位，答案为 `4 1 2 3`，而后一种策略能够因为 $1$ 比 $2$ 大因此直接把 $2$ 安排到最后，得到真正的最优解 `3 4 1 2` 而不是优先安排 $2$ 这个不限制他人的人。

[代码和评测记录。](https://atcoder.jp/contests/arc200/submissions/66841338)

---

### 题解 8：题解：AT_arc200_c [ARC200C] Movie Theater

- 作者：NegetiveEdgeWeight（UID 1210193）
- 发布时间：2026-06-28 18:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5ul1r21t

对于两个人 $i<j$，可以分讨区间的相交范围：

- 如果 $[l_i,r_i],~[l_j,r_j]$ 不相交，那么显然没有贡献。
- 如果 $[l_i,r_i],~[l_j,r_j]$ 相交但不包含，那么一定会有一个人经过另一个人，贡献为 $1$。
- 如果 $[l_i,r_i]$ 包含 $[l_j,r_j]$，那么如果把 $j$ 排在 $i$ 前面就没有贡献，否则有 $2$ 的贡献。

所以就可以将 $i\to j$ 建一条边然后跑拓排然后就做完了......吗？

发现正着做是假的，应为这样子算出的是第一个位置尽量小的序列，而我们要的是 $1$ 在尽可能前面的序列。

所以建反图然后开大根堆从 $n$ 到 $1$ 分配位置就做完了。
:::success[Code]
```cpp
#include<bits/stdc++.h>
#define For(a,b,c) for(int a=(int)b;a<=(int)(c);a++)
#define Fov(e,g) for(auto e:g)
#define ms(a) memset(a,0,sizeof (a))
#define stdpq priority_queue
#define pb push_back
using namespace std;
constexpr int N=1e5+5,MOD=998244353;
int n,l[N],r[N],deg[N],ans[N];
vector<int> g[N];
void solve(){
	cin>>n;
	ms(deg);
	For(i,1,n)
		g[i].clear();
	For(i,1,n)
		cin>>l[i]>>r[i];
	For(i,1,n){
		For(j,1,n){
			if(i==j)
				continue;
			if(l[j]<l[i]&&r[i]<r[j]){
				g[j].pb(i);
				deg[i]++;
			}
		}
	}
	stdpq<int> pq;
	For(i,1,n)
		if(!deg[i])
			pq.push(i);
	int pos=n;
	while(!pq.empty()){
		int u=pq.top();
		pq.pop();
		ans[u]=pos--;
		Fov(v,g[u]){
			deg[v]--;
			if(!deg[v])
				pq.push(v);
		}
	}
	For(i,1,n)
		cout<<ans[i]<<" \n"[i==n];
}
int main(){
	int t;
	cin>>t;
	while(t--)
		solve();
	return 0;
}
```
:::

---

### 题解 9：题解：AT_arc200_c [ARC200C] Movie Theater

- 作者：rain_cloud（UID 736486）
- 发布时间：2025-10-01 20:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jhu314qo

## [AT_arc200_c [ARC200B] Movie Theater](https://www.luogu.com.cn/problem/AT_arc200_c)

此题还是很有做的价值的，提供了两个 trick。第一点是处理这种问题时可以考虑两个对象的贡献。

我们取 $[l_i,r_i]$ 和 $[l_j,r_j]$，分类讨论后发现被顺序影响的只有以下一种情况。

当 $[l_i,r_i]$ 与 $[l_j,r_j]$ 中有一个为对方真子集时，那么为真子集的那个区间一定在前面最优，这样产生0贡献，否则产生2贡献。

所以只需要考虑这种情况就可以了。

第二点是处理这种考虑前驱后继顺序的东西时，可以建图连边，转换成在 DAG 上跑拓扑排序。

但是这个题要求的不是点的字典序，而是反序列的字典序。所以我们可以建反图跑拓扑排序的堆优化。

总体时间复杂度为 $O(t\times(n^2+n\log n))$。足以通过本题。

谢谢阅读！

---

### 题解 10：题解：AT_arc200_c [ARC200C] Movie Theater

- 作者：wangyibo201026（UID 363006）
- 发布时间：2025-09-16 15:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nnls58sr

比较难崩的一个题。

首先你发现，两个区间可能会产生贡献是在什么条件下：这两个区间相交。

仔细思考，如果两个区间不包含但相交，无论如何也救不了了。但是如果两个区间是包含关系，那还有就，假设 $i$ 包含了 $j$，那么将其连边，必定会生成一个 DAG（区间包含关系），只需要求一个最小逆拓扑序即可。

这是一个经典问题，不能正着用小根堆做，正确的做法是建反图用大根堆做。

## Code

Code：

```cpp
#include <bits/stdc++.h>
 
using namespace std;

#define int long long
#define fir first
#define sec second
#define mkp make_pair 
#define pb push_back
#define lep( i, l, r ) for ( int i = ( l ); i <= ( r ); ++ i )
#define rep( i, r, l ) for ( int i = ( r ); i >= ( l ); -- i )
 
typedef long long ll;
typedef long double ld;
typedef unsigned long long ull;
typedef pair < int, int > pii;
 
namespace IO{
	const int SIZE=1<<21;
  static char ibuf[SIZE],obuf[SIZE],*iS,*iT,*oS=obuf,*oT=oS+SIZE-1;
  int qr;
  char qu[55],c;
  bool f;
	#define getchar() (IO::iS==IO::iT?(IO::iT=(IO::iS=IO::ibuf)+fread(IO::ibuf,1,IO::SIZE,stdin),(IO::iS==IO::iT?EOF:*IO::iS++)):*IO::iS++)
	#define putchar(x) *IO::oS++=x,IO::oS==IO::oT?flush():0
	#define flush() fwrite(IO::obuf,1,IO::oS-IO::obuf,stdout),IO::oS=IO::obuf
	#define puts(x) IO::Puts(x)
	template<typename T>
    inline void read(T&x){
    	for(f=1,c=getchar();c<48||c>57;c=getchar())f^=c=='-';
    	for(x=0;c<=57&&c>=48;c=getchar()) x=(x<<1)+(x<<3)+(c&15); 
    	x=f?x:-x;
    }
    template<typename T>
    inline void write(T x){
      if(!x) putchar(48); if(x<0) putchar('-'),x=-x;
      while(x) qu[++qr]=x%10^48,x/=10;
      while(qr) putchar(qu[qr--]);
    }
    inline void Puts(const char*s){
    	for(int i=0;s[i];i++)
			putchar(s[i]);
		putchar('\n');
	}
	struct Flusher_{~Flusher_(){flush();}}io_flusher_;
}
using IO::read;
using IO::write;

template < class type > inline void chkmin ( type &x, type y ) { x = ( x <= y ? x : y ); }
template < class type > inline void chkmax ( type &x, type y ) { x = ( x >= y ? x : y ); }

const int N = 505;

int t, n;
int l[N], r[N], p[N], in[N];
priority_queue < int > q;

int head[N], tot;

struct Node {
  int to, next;
} edges[N * N * 2];

void add ( int u, int v ) {
  tot ++;
  edges[tot].to = v;
  edges[tot].next = head[u];
  head[u] = tot;
}

void Solve () {
  cin >> t;
  while ( t -- ) {
    tot = 0;
    memset ( head, 0, sizeof ( head ) );
    memset ( in, 0, sizeof ( in ) );
    cin >> n;
    for ( int i = 1; i <= n; i ++ ) {
      cin >> l[i] >> r[i];
    }
    for ( int i = 1; i <= n; i ++ ) {
      for ( int j = 1; j <= n; j ++ ) {
        if ( i != j && l[i] <= l[j] && r[j] <= r[i] ) {
          add ( i, j );
          in[j] ++;
        }
      }
    }
    while ( !q.empty () ) {
      q.pop ();
    }
    for ( int i = 1; i <= n; i ++ ) {
      if ( !in[i] ) {
        q.push ( i );
      }
    }
    int cnt = n + 1;
    while ( !q.empty () ) {
      int x = q.top ();
      q.pop ();
      p[x] = -- cnt;
      for ( int i = head[x]; i; i = edges[i].next ) {
        in[edges[i].to] --;
        if ( !in[edges[i].to] ) {
          q.push ( edges[i].to );
        }
      }
    }
    for ( int i = 1; i <= n; i ++ ) {
      cout << p[i] << " ";
    }
    cout << '\n';
  }
}

signed main () {
#ifdef judge
  freopen ( "Code.in", "r", stdin );
  freopen ( "Code.out", "w", stdout );
  freopen ( "Code.err", "w", stderr );
#endif
  Solve ();
  return 0;
}
```

---

### 题解 11：ARC200C 题解

- 作者：Gapple（UID 481437）
- 发布时间：2025-07-26 11:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f3l32kfl

观察可以得到，若区间 $i$ 包含区间 $j$，则 $P_i > P_j$。其他情况都没有限制。

那么连一条 $i \to j$ 的边。

注意到这张图一定无环，不然就会有形如 $P_i > P_j > P_k > P_i$ 的非法情况出现。 

那么按拓扑序分别给每个节点赋上 $n, n - 1, n - 2, \cdots, 2, 1$ 即可。

注意拓扑排序时要用 `priority_queue`，这样可以保证序号更大的点 $P$ 也更大，让字典序最小。

时间复杂度：$O(n^2)$ 建图，$O(n \log n)$ 拓扑排序。

~~话说为什么 $\sum n$ 只给到了 $500$？~~

[代码](https://atcoder.jp/contests/arc200/submissions/67900796)。

---

