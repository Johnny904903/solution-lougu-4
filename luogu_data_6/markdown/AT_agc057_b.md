# AT_agc057_b [AGC057B] 2A + x

- 难度：省选/NOI−（difficulty=6）
- 标签：数学, 贪心
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc057_b

## 题目描述

给定一个正整数序列 $A = (A_1, A_2, \ldots, A_N)$ 和一个正整数 $X$。你可以对该数列进行任意多次如下操作（也可以一次都不做）：

- 选择一个下标 $i$（$1 \leq i \leq N$）以及一个非负整数 $x$，满足 $0 \leq x \leq X$。将 $A_i$ 修改为 $2A_i + x$。

请你求出通过若干次操作后，$\max\{A_1, A_2, \ldots, A_N\} - \min\{A_1, A_2, \ldots, A_N\}$ 可能取得的最小值。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$ $X$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出通过若干次操作后，$\max\{A_1, A_2, \ldots, A_N\} - \min\{A_1, A_2, \ldots, A_N\}$ 可能取得的最小值。

## 样例

### 样例输入 #1

```text
4 2
5 8 12 20
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
4 5
24 25 26 27
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
4 1
24 25 26 27
```

### 样例输出 #3

```text
3
```

### 样例输入 #4

```text
10 5
39 23 3 7 16 19 40 16 33 6
```

### 样例输出 #4

```text
13
```

## 提示

## 限制条件

- $2 \leq N \leq 10^5$
- $1 \leq X \leq 10^9$
- $1 \leq A_i \leq 10^9$

## 样例解释 1

将 $A_i$ 变为 $2A_i + x$ 的操作记作 $(i, x)$。一种最优的操作序列如下：
- $(1, 0)$，$(1, 1)$，$(2, 2)$，$(3, 0)$
操作后 $A = (21, 18, 24, 20)$，此时 $\max\{A_1, A_2, A_3, A_4\} - \min\{A_1, A_2, A_3, A_4\} = 6$，可以达到。

## 样例解释 2

一种最优的操作序列如下：
- $(1, 5)$，$(1, 5)$，$(2, 5)$，$(2, 1)$，$(3, 2)$，$(3, 3)$，$(4, 0)$，$(4, 3)$
操作后 $A = (111, 111, 111, 111)$，此时 $\max\{A_1, A_2, A_3, A_4\} - \min\{A_1, A_2, A_3, A_4\} = 0$，可以达到。

## 样例解释 3

如果一次操作都不做，则 $\max\{A_1, A_2, A_3, A_4\} - \min\{A_1, A_2, A_3, A_4\} = 3$，可以达到。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：AT_agc057_b [AGC057B] 2A + x 题解

- 作者：tis00（UID 781528）
- 发布时间：2025-03-09 20:14
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/o6pzndci

怎么全是 $O(n\log n\log A)$ 的？只好由本蒟蒻献上一 $O(n(\log n+\log A))$ 的做法了。

首先，把 $A_i$ 操作 $k$ 次后，令 $L_i$ 为 $A_i$ 的最小可能值，$R_i$ 为 $A_i$ 的最大可能值，则一定有 $L_i=2^kA_i，R_i=L_i+(2^k-1)x$。

最终答案即为 $\max\{\max\{L_i\}-\min\{R_i\},0\}$。

令 $s=\max\{A_i\}-\min\{A_i\}$，则如果把每个 $A_i$ 都最优地操作了一次，那么 $s\leftarrow \max\{2s-v,0\}$。

如果 $s<v$，那么经过若干次操作后一定有 $s=0$。

如果 $s\ge v$，那么操作不优。

现在考虑至少一个 $A_k$ 不操作的情形。

容易发现，这个 $A_k$ 一定是 $\max\{A_i\}$。

于是先把其他 $A_i$ 向 $A_k$ 靠拢，即不断操作，直到 $2L_i>A_k$。

此时的 $\max\{\max\{L_i\}-\min\{R_i\},0\}<A_k$。

有一种贪心策略：把 $R_i$ 最小的取出，并做一次操作。

如果不操作它，那么 $\min\{R_i\}$ 一定不增，$\max\{L_i\}$ 也一定不降，故一定不优。

又因为操作满足交换律，故操作它是全局最优。

重复这种贪心策略 $n$ 次即可。

第 $n+1$ 次时，根据鸽巢原理，一定有数被操作两次及以上，而 $2L_i>A_k$，故 $4L_i-A_k>A_k>\max\{\max\{L_i\}-\min\{R_i\},0\}$，一定不优。

如果 $s<x$，那么输出 $0$，否则输出 $s$。

代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+5;
const int INF=2e18;
int n,x,a[N]; 
struct Node{
	int l,r;
	Node(){}
	Node(int l,int r):l(l),r(r){}
	bool friend operator<(const Node A,const Node B){
		return A.r>B.r;
	}
} A[N];
priority_queue<Node> Q;
signed main(){
	scanf("%lld%lld",&n,&x);
	int mx=0,mn,ans;
	for(int i=1;i<=n;i++) scanf("%lld",&a[i]),A[i]=Node(a[i],a[i]),mx=max(mx,a[i]);
	for(int i=1;i<=n;i++) while(A[i].l*2<=mx) A[i].l*=2,A[i].r=A[i].r*2+x;
	for(int i=1;i<=n;i++) Q.push(A[i]);
	mn=INF,mx=0;
	for(int i=1;i<=n;i++) mx=max(mx,A[i].l),mn=min(mn,A[i].r);
	ans=mx-mn;
	for(int i=1;i<=n;i++){
		Node t=Q.top();Q.pop();
		if(t.r>=INF) break;
		t.l*=2,t.r=t.r*2+x;Q.push(t);
		ans=min(ans,(mx=max(mx,t.l))-Q.top().r); 
	}
	printf("%lld",ans<x?0:ans);
	return 0;
}
```

运行时长仅 $26ms$。

---

### 题解 2：[AGC057B] 2A + x 题解

- 作者：hj23308（UID 211279）
- 发布时间：2023-02-14 20:33
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/bcmtn9vk

[题目传送门](https://www.luogu.com.cn/problem/AT_agc057_b)

### $\mathcal{Description}$

给定一个长度为 $ n $ 的正整数序列 $ A $，你可以进行若干次操作，使得 $ \max \{ A_1, A_2, \ldots  A_n \} - \min \{ A_1, A_2, \ldots  A_n \} $ 最小。

每次操作选择两个整数 $ i $ 和 $ v \left( 0 \le v \le x \right) $，$ A_i \gets 2A_i + v $。

### $\mathcal{Solution}$

对于一个 $ A_i $，在其上进行 $ k $ 次操作后，结果一定在区间一个区间 $ \left[ L_i, R_i \right] $ 内，且可以取到区间内每一个整数。其中  $ L_i = 2^k A_i, R_i = L_i + \left( 2^k - 1 \right) x $。

我们可以对于每个 $ A_i $ 分配一定数量的操作（不关注每次操作具体的 $ v $），答案即为 $ \max(0, \max\{ L_i \} - \min\{ R_i \}) $。

不难发现，在一次操作后 $ \max\{ L_i \} $ 和 $ \min\{ R_i \} $ 不降。贪心的考虑，每次对 $ R_i $ 最小的 $ i $ 进行操作，这样一定可以增加 $ \min\{ R_i \} $，如果 $ \max\{ L_i \} $ 增加也是迟早的事，显然不比选其他 $ i $ 劣。

这个最小的 $ R_i $ 可以用堆来维护，并在每次操作前更新 $ \mathrm{ans} = \min( \mathrm{ans}, \max\{ L_i \} - \min\{ R_i \} )$，在爆 `int` 或 $ \mathrm{ans} \le 0 $ 之后跳出循环，输出 $ \mathrm{ans} $ 即可 AC 此题。

时间复杂度 $ O(n \log n) $，空间复杂度 $ O(n \log n) $。

### $ \mathcal{Code} $

```c++
#include<bits/stdc++.h>
using namespace std;

struct node {
	long long l, r;
	
	node(long long l, long long r) : l(l), r(r) {};
	
	bool operator <(const node& rhs) const { return r > rhs.r; }
};

int n;
long long x, l, ans = LLONG_MAX;
priority_queue<node> q;

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	
	cin >> n >> x;
	for (int i = 0; i < n; i++) {
		long long v;
		cin >> v, l = max(l, v);
		q.push(node(v, v));
	}
	while (ans > 0) {
		auto v = q.top();
		if (v.r >= 1e18) break;
		ans = min(ans, l - v.r), l = max(l, v.l * 2);
		q.pop(), q.emplace(v.l * 2, v.r * 2 + x);
	}
	cout << max(ans, 0ll);
	
	return 0;
}
```

---

### 题解 3：题解：AT_agc057_b [AGC057B] 2A + x

- 作者：喵仔牛奶（UID 560516）
- 发布时间：2024-06-22 13:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/lh36cc56

题解好像没有怎么说明为什么操作到 $10^{18}$ 后终止是对的，那我来补充一下。

# Solution

# Part I

设 $a$ 操作 $k$ 次，则最终得到的 $a'$ 可以取 $[a_i\cdot 2^k,a_i\cdot 2^k+x(2^k-1)]$ 中的任意值。容易归纳证明。

这样可以干什么呢？这样之后，我们对 $a$ 的操作就可以从「操作了什么」变为简单的「操作了几次」。

# Part II

设最大值为 $t$，我们有以下性质：
- 若 $t$ 进行操作，则其他数必定操作至少一次。

证明是容易的。操作 $t$ 后，再操作其他数不会使最大值变大，所以进行操作不会是答案变劣。

所有数至少操作一次，那就可以拆出一次全局操作。我们考虑**全体操作一次**对答案的贡献，设原来答案为 $s$，全体操作一次后答案为 $(2s-x)$，证明显然。

观察发现仅当 $s<x$ 时全体操作使答案变优，而且操作若干次后答案变为 $0$。相反地，当 $s\geq x$ 时，我们肯定不会进行全体操作，**也就是不会操作** $\boldsymbol{t}$。

得出结论：设在不操作 $t$ 的情况下得出的答案为 $s$，最终的答案是 $\begin{cases}0&s<x\\s&s\geq k\end{cases}$。

也就是说，我们只需要计算出不操作 $t$ 的情况下的答案即可。

# Part III

设 $A_i$ 操作了 $k_i$ 次，设 $L_i=A_i\cdot 2^{k_i}$，$R_i=L_i+x(2^{k_i}-1)$，显然 $A_i$ 操作后的范围是 $[L_i,R_i]$。

答案为 $\max\{\max L_i-\min R_i,0\}$，证明显然。我们每次取 $R_i$ 最小的操作，这样是最优解，这也是显然的。

拿个堆维护，当堆定是原先的最大值时结束贪心。因为 $R_i$ 每次翻倍，所以这样只会贪心 $\mathcal{O}(n\log a)$ 次。

这样就得到了不操作 $t$ 的情况下的答案，判一下是不是 $<x$ 就可以了。

时间复杂度 $\mathcal{O}(n\log n\log a)$。

代码见下文。

# Part IV

回到开头，为啥操作到 $10^{18}$ 不判断 $<x$ 也时对的呢？考虑 $s$ 与 $x$ 的差值 $\Delta=x-s$，那么 $s\gets 2s-x$ 后 $\Delta\gets x-(2s-x)=2\Delta$。

$\Delta$ 每次翻倍，再额外操作 $\log$ 次即可省去判断。每次操作 $R_i$ 翻倍，正好要操作到 $A_i^2\approx10^{18}$。

# Code

```cpp
#include <bits/stdc++.h>
#define REP(i, l, r) for (int i = (l); i <= (r); ++ i)
#define DEP(i, r, l) for (int i = (r); i >= (l); -- i)
#define fi first
#define se second
#define pb emplace_back
#define mems(x, v) memset((x), (v), sizeof(x))
using namespace std;
namespace Milkcat {
	typedef long long LL;
	typedef pair<LL, LL> pii;
	const int N = 1e6 + 5;
	LL n, k, x, mx, L, rs; priority_queue<pii, vector<pii>, greater<pii>> q;
	int main() {
		cin >> n >> k, rs = 1e18;
		REP(i, 1, n)
			cin >> x, L = max(L, x), q.emplace(x, x);
		mx = L;
		while (rs > 0) {
			LL r = q.top().fi, l = q.top().se; q.pop();
			if (r > mx) break;
			rs = min(rs, L - r), L = max(L, l * 2);
			q.emplace(r * 2 + k, l * 2);
		}
		rs = max(rs, 0LL);
		cout << (rs < k ? 0 : rs) << '\n';
		return 0;
	}
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	int T = 1;
	while (T --) Milkcat::main();
	return 0;
}
```

---

### 题解 4：AT_agc057_b

- 作者：_edge_（UID 208653）
- 发布时间：2022-12-01 14:10
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/chbz635k

AGC 的好题！

~~当然我是不会做的。~~

题意就是让你不停操作，操作方式题面中给出了，然后要使得 $\max-\min$ 最小。

首先，我们观察知道，$a$ 数组的每个数至多操作 $\log$ 次。

在 $\log$ 之后就会炸掉，反正炸 long long 了。

可以证明在 long long 范围内肯定能找到一组最优解，这东西我不会证 (悲。

然后我们思考，操作了 $j$ 次之后，$a_i$ 能到达的下界是 $a_i \times 2^j$，上界是 $a_i \times 2^j+2^j \times x-1$，这里面的数肯定都能到达，这东西证明不难，相当于把他展开之后会得到 $2^0 \times v + 2^1 \times v + 2^2 \times v + \cdots +2^{j-1} \times v$ 。

读者可以感性理解上面两个证明。

好，那么也就是说我们目前知道的是 $a_i$ 操作之后能到达的是一段区间，那么怎么求答案呢？

我们思考这样一个子问题，对于每一个 $a_i$ 能取的数是 $[L_i,R_i]$，怎么取才能让答案最小呢？

肯定是 $\max{L_i}-\min{R_i}$，具体的，对于每一个大于 $\min{R_i}$ 的都往左移动肯定更优。

那么现在的问题在于，他能取到的区间是不固定的，是会动态变化的。

但是不难发现，这东西的 $R$ 肯定是单调递增的，为了使得上面那个柿子变优秀，我们每次取 $R$ 最小的来操作一次即可。

具体的流程就是先把几个数放到堆里面，初始区间长度为 $1$，然后对于一个 $R$ 小的就进行操作，这东西可以用堆来快速维护。

建议反复思考这题，挺好的一道思维题。

回顾这道题，首先要发现他所能到达的是一段区间，然后利用贪心原则把 $R$ 小的都拿出来搞，这样就好了，注意维护 $L$ 的最大值。

```cpp
#include <bits/stdc++.h>
#define int long long 
using namespace std;
const int INF=1e5+5;
struct _node_queue {
	int l,r,id;
	bool operator < (const _node_queue &x) const {
		return x.r<r;
	}
};
priority_queue <_node_queue> q;
int n,k,R,A,ans;
signed main()
{
	ios::sync_with_stdio(false);
	cin>>n>>k;ans=9e18;
	for (int i=1;i<=n;i++) {
		int x=0;cin>>x;
		q.push({x,x,i});
		A=max(A,x);
	}
	while ("If the world loves me") {
		auto it=q.top();q.pop();
		if (it.r>3e18) break;
		ans=min(ans,max(0ll,A-it.r));
		A=max(A,it.l*2);
		q.push({it.l*2,it.r*2+k,it.id});
	}
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 5：题解：AT_agc057_b [AGC057B] 2A + x

- 作者：P_Bisector（UID 914391）
- 发布时间：2026-02-15 14:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/42belw7n

假设我们手上已经有了一个构造，我们将最小的变成 $a_i$ 变为 $2a_i+x$，最大的 $a_i$ 变为 $2a_i$（其它忽略），此时极差 $d$ 变成 $\max\{2d-x,0\}$。假设 $d<x$，那么 $2d-x$ 小于于 $d$，显然可以经过若干次操作使极差变为 $0$。否则，越进行上述操作极差越大。假设这个构造是由另一个构造经过上述操作得来的，那么每一个数字都少操作一次，极差一定更小。因此在答案非零时一定有一个数字未被操作过。易得这个数字是原来的最大值。

接下来就好办多了。求出每一个 $a_i$ 经过操作后紧贴这个数字以下和紧贴这个数字以上的情况，然后枚举序列最小值即可。

::::info[code]
```cpp
#include<bits/stdc++.h>
#define B7 __int128
#define pb push_back
#define point pair<int,int>
#define U6 unsigned long long
#define x first
#define y second
#define Qin ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
#define mpr make_pair
using namespace std;void solve();void init();
void file(string s){freopen((s+".in").c_str(),"r",stdin);freopen((s+".out").c_str(),"w",stdout);}
int main(){Qin;init();int t,M=0;M?(cin>>t,0):t=1;while(t--)solve();return 0;}
#define int long long
const int inf=1e18,N_=100050,mod=998244353,P=1e9+7,N=1e6+50,N2=5050;
void init(){}
int a[N],n,x,b[N];
struct segment{
	int l,r;
}A[N];
segment next(segment a){
	return {a.l*2,a.r*2+x};
}
segment pre(segment a){
	return {a.l/2,(a.r-x)/2};
}
int operator&(segment a,segment b){
	if(a.r>=b.l-1)return 1;
	else return 0;
}
bool cmp(segment a,segment b){
	return (a.l!=b.l)?(a.l<b.l):(a.r>b.r);
}
void solve(){
	cin>>n>>x;
	for(int i=1;i<=n;i++)cin>>a[i];
	sort(a+1,a+1+n);
	for(int i=1;i<n;i++){
		A[i]={a[i],a[i]};
		while(A[i].r<a[n]){
			A[i]=next(A[i]);
		}
		if(pre(A[i])&A[i]){
			// cout<<i<<" "<<"A\n";
			b[i]=a[i]=a[n];
		}else if(A[i].l<=a[n]){
			// cout<<i<<" "<<"B\n";
			b[i]=a[i]=a[n];
		}else{
			// cout<<i<<" "<<"C\n";
			a[i]=pre(A[i]).r;
			b[i]=A[i].l;
		}
	}
	for(int i=1;i<=n;i++)A[i]={a[i],b[i]};//,cout<<"("<<a[i]<<","<<b[i]<<") ";
	sort(A+1,A+1+n,cmp);
	int mx=a[n],ans=inf;
	for(int i=1;i<=n;i++){
		ans=min(ans,mx-A[i].l);
		mx=max(mx,A[i].r);
	}
	// cout<<ans<<endl;
	if(2*ans-x<ans){
		cout<<0<<endl;
	}else{
		cout<<ans<<endl;
	}
}
```
::::

---

### 题解 6：[AGC057B] 2A + x

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-09-04 10:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u9ryzzb6

[**或许更好的阅读体验。**](https://www.cnblogs.com/rgw2010/p/22751253)

### 思路：

先将 $a$ 从小到大排序，然后分析下性质，如果 $a_n$ 操作过了，那么显然前面的 $a_i$ 一定会操作至少一次，这是不劣的；所以要么 $a_n$ 没操作，要么整个序列都操作了。

如果可以使得序列的极差 $D <X$，那么显然操作整体操作一次后一定可以将 $D$ 变小，所以经过若干次操作后答案一定是 $0$。

否则一定不会操作最大值，因为是倍增形的，每次操作后极差 $2mx - (2(mx - D) + X) = 2D - X \ge D$，会比之前大。

于是只需要考虑不操作最大值的时候的解，即先将 $a$ 从小到大排序，那么显然是要算出每个 $a_i$ 操作到距离 $a_n$ 最近的点，如果能变成 $a_n$，那就直接变；否则设到 $a_n$ 左右分别是 $l_i, r_i$，那么问题转化为每个点选 $l_i, r_i$，使得极差最小了。

则将 $l$ 从小到大排序，枚举最小值，那么显然当前 $i$ 前面的 $l_j(j < i)$ 都选的 $r_j$，于是容易算出极差。

考虑怎么求距离 $a_n$ 最新的点，对于一个数 $a_i$，每次是一个区间扩展的过程：$[a_i, a_i] \to [2a_i, 2a_i + X] \to [4a_i, 4a_i + 3X] \to \cdots$，这是一个倍增的过程最多有 $O(\log w)$ 个区间。

如果算出来这个极差 $<X$ 就可以操作成 $0$，否则就是这个答案，时间复杂度为 $O(n \log w)$。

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
struct Node{
    ll l, r;
    inline bool operator<(const Node&rhs)const{
        return l < rhs.l;
    }
}A[N];
ll ans;
ll n, X, cnt;
ll a[N];
int main(){
    n = read(), X = read();
    for(int i = 1; i <= n; ++i)
      a[i] = read();
    sort(a + 1, a + n + 1);
    ans = a[n] - a[1];
    for(int i = 1; i < n; ++i){
        bool flag = 0;
        ll l = a[i], r = a[i];
        ll L = 0, R = 0;
        while(1){
            if(l <= a[n] && a[n] <= r){
                flag = 1;
                break;
            }
            if(l > a[n]){
                L = (r - X) >> 1;
                R = l;
                break;
            }
            l = (l << 1), r = (r << 1) + X;
        }
        if(flag)
          continue;
        A[++cnt] = {L, R};
        // cerr << L << ' ' << R << '\n';
    }
    sort(A + 1, A + cnt + 1);
    A[++cnt] = {a[n], a[n]};
    ll mx = a[n];
    for(int i = 1; i <= cnt; ++i){
        ans = min(ans, mx - A[i].l);
        mx = max(mx, A[i].r);
    }
    write(ans < X ? 0 : ans);
    return 0;
}
```

---

### 题解 7：题解：AT_agc057_b [AGC057B] 2A + x

- 作者：Rotating_Lines（UID 1048371）
- 发布时间：2025-11-20 21:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hxv86gj1

# 题解

对于一些神秘题我们考虑先从简单情况入手。我们考虑两个数 $x,y$ 怎么做。如果 $x<<y$ 那么我们一定是先让 $x$ 变大；如果 $x<y<2x$ 那么考虑令 $d=y-x$，如果 $d<k$ 那么通过一定的操作我们能够让两者相同，否则每次的差距只会越来越大，所以不操作最优。我们考虑将 $x$ 扩展能够得到 $[2x,2x+k]$，每次都是一段区间。如果区间能够包含 $y$ 那么就没有贡献，否则我们肯定是找到 $y$ 前面区间的右端点和后面区间的左端点进行选择最优。

对于多个数的情况考虑一个特殊的数，也就是序列最大值，假设叫 $t$。如果我们最后得到的序列 $x$ 被操作了 $q$ 次，那么其他数起码都要操作 $q$ 次。证明考虑如果再条一步一定会离 $t'$ 更近。所以我们可以让 $t$ 固定，去考虑剩下的数。因为 $t$ 固定了，所以我们肯定是让其他数尽量靠近它才更优。于是就变成了若干上面两个数的问题，只不过现在对于一个数我们有两种选择，要么选前面区间的右端点 $lp_i$，要么选后面区间的左端点 $rp_i$，最后要让选出的数极差最小。这个问题我们可以按 $lp_i$ 排序，然后我们去考虑答案区间左端点的位置。假设是 $lp_i$，那么对于 $i+1$ 到 $n-1$ 的数我们选 $lp$ 一定不劣，剩下的一定会选 $rp$，于是我们维护一个前缀 $rp$ 最大值即可。

---

### 题解 8：ATagc057b

- 作者：SMTwy（UID 280635）
- 发布时间：2022-10-25 07:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ensbry9b

某个值 $a$ 进行 $k$ 次操作后，可选的值域范围，下界是 $2$ 的 $k$ 次方乘 $a$。上界是下界加上 $2$ 的 $k$ 次方乘 $X$ 减一。

先将所有值调整到与初始最大值最近的位置，注意下界不要超过初始最大值。

如果此刻这个值的下界和上界可以包含初始最大值，那这个值在此后的所有操作中完全可以等价初始最大值。

因为此刻初始最大值没有进行任何操作，它是必须要考虑的，所以必然存在，那么可以与它相等的就直接令与它相等即可。所以可以直接把这个值扔掉。当然不扔也没有关系，这不会影响最后答案。

求最小差值自然是看最小的上界和最大的下界的差值，无论在什么时候这个差值小于 $X$，就代表答案可以是 $0$。

因为两个值同时乘 $2$ 之后差值也乘 $2$，可以将较小的那个加上 $X$ 来缩小差值直到为 $0$。

在数轴表现为最小的上界在不断乘 $2$ 中会不断逼近最大的下界。

其它的所有值随着它们的变动一起乘 $2$ 即可，无论怎么变动，如果都同时乘 $2$，最小和最大一直不会变。

如果不小于，就将按照顺序尝试将每个区间连带之前的区间一起乘 $2$ 去寻找新的最大下界和最小上界比较最小。

这个枚举每个断点 $O(n)$ 跑一遍即可，再继续乘下去，差距不会缩小的依旧不会缩小。注意倒序枚举断点，这样最小上界是 $O(1)$ 继承，最大下界就是断点的下界乘 $2$。

这个思路是同机房大佬sandom给我的，说实话我认为帅炸了，这种做法正确性肯定没问题。复杂度是稳定的排序复杂度，真正求答案时只需要 $O(n)$ 扫一遍即可。

目前在这仅有的几个人的提交里，就是三十毫秒和三秒的差距。


```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int mx=1e5+1000;
const ll Inf=1e17;
int n,x,a[mx];
ll po[mx],ans=Inf;
int tot=0;
struct N{
    ll data;int cnt;
}s[mx];
bool cmp1(N a,N b){
    return a.data<b.data;
}
inline void prepare(){
    int cnt=0,pos=n;
    for(int i=1;i<=n-1;++i){
        cnt=0;
        if(a[i]*2<=a[n]){
            while(a[i]*2<=a[n]){a[i]*=2;cnt++;}
            ll uo=a[i]+(po[cnt]-1)*x;
            if(a[n]>=a[i] && a[n]<=uo)continue;
            s[++tot].data=a[i];s[tot].cnt=cnt;      
        }
        else{pos=i;break;}
    }
    for(int i=pos;i<=n;++i){s[++tot].data=a[i];s[tot].cnt=0;}
}
void MYH(){
    scanf("%d%d",&n,&x);
    for(int i=1;i<=n;++i)scanf("%d",&a[i]);
    sort(a+1,a+n+1);po[0]=1;po[1]=2;
    for(int i=2;i<=30;++i){po[i]=po[i-1]*2;}
    prepare();sort(s+1,s+tot+1,cmp1);
    ll maxl=s[tot].data;ll minr=Inf;
    for(int i=1;i<=tot;++i){minr=min(minr,s[i].data+(po[s[i].cnt]-1)*x);}
    if(maxl-minr<x){printf("0\n");return ;}
    ans=min(ans,maxl-minr);
    for(int i=1;i<=tot;++i)minr=min(minr,s[i].data+(po[s[i].cnt]-1)*x);
    if(maxl*2-minr<ans){printf("0\n");return ;}
    minr=s[tot].data+(po[s[tot].cnt]-1)*x;
    for(int i=tot-1;i>=1;--i){
        minr=min(minr,s[i+1].data+(po[s[i+1].cnt]-1)*x);
        maxl=s[i].data*2;
        if(maxl-minr<x){printf("0\n");return ;}
        ans=min(ans,maxl-minr);
    }
    printf("%lld\n",ans);

}
int main(){
    // freopen("2.in","r",stdin);
    // freopen("2.out","w",stdout);
    MYH();
    return 0;
}
```

---

### 题解 9：题解：AT_agc057_b [AGC057B] 2A + x

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-13 03:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z19qlyat

首先对于某个数 $A_i$，如果它操作了 $p$ 次，那么它的最小值应该是 $A_i \times 2^p$，最大值应该是 $(A_i + x) \times 2^p - x$。

不难想到，在最大值和最小值之间所有的数都能取到。

对于每个 $A_i$，我们令其操作后的最小值为 $a_i$，最大值为 $b_i$，则我们最终的结果其实是 $\max a - \min b$。

我们把所有数都扔进优先队列里按照 $b$ 从小到大排序，每次找一个最小的 $b$，操作它，扔回优先队列中。如此反复，即可得到答案。

现在问题在于：一个数被操作 $\log$ 次之后就会溢出，我们能在溢出之前找到答案吗？

可以的。考虑如果我们把整个序列都操作一次，原先的答案是 $s$，操作一次后会变成 $2s - x$。显然当且仅当 $s < x$ 时我们会执行这样一次整体操作。再操作一次会变成 $4s - 3x$，以此类推。最后一定会变成一个 $x - 2^p(x - s)$ 的形式，其中 $p$ 是操作次数。本题中 $x \le 10^9$，因此 $p \le \log_210^9$，整体操作次数不会超过 $\log$ 级别，因此不会溢出。

[code](https://atcoder.jp/contests/agc057/submissions/59719702)

---

