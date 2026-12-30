# AT_abc489_e [ABC489E] Two Santas

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 树状数组, 扫描线
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc489_e

## 题目描述

AtCoder 国有家 $1,$ 家 $2,\ldots,$ 家 $M$，共 $M$ 栋房子，这些房子呈环状排列。具体来说，对于任意满足 $1\le i\le M-1$ 的整数 $i$，家 $i$ 右边相邻的房子是家 $i+1$；家 $M$ 右边相邻的房子是家 $1$。

有 $2$ 个不可区分的圣诞老人，每个圣诞老人都会按照以下 $N$ 种配送计划中的某一种来配送礼物。第 $i$ 种配送计划 $(1\le i\le N)$ 由两个整数 $S_i,L_i$ 表示，含义如下：

- 从家 $S_i$ 出发，重复进行 $L_i$ 次“给当前所在的房子配送 $1$ 份礼物，然后移动到右边相邻的房子”。

圣诞老人的目标是给所有房子都配送至少 $1$ 份礼物。同一栋房子收到多份礼物也没有关系。

求圣诞老人们能够达成目标的计划选择方式有多少种。不过，两种计划选择方式，当且仅当存在某个 $i$，使得一种选择方式中存在遵循第 $i$ 个配送计划的圣诞老人，而另一种选择方式中不存在时，才被视为不同。

## 输入格式

输入按以下形式从标准输入给出。

> $N$ $M$  
> $S_1$ $L_1$  
> $S_2$ $L_2$  
> $\vdots$  
> $S_N$ $L_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
6 10
1 4
1 5
9 2
6 5
3 5
8 9
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
3 6
4 3
2 2
5 1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
25 50
31 27
6 12
40 36
46 17
15 36
40 4
9 49
28 13
17 23
35 37
20 4
6 30
25 48
7 15
16 9
10 19
7 42
50 40
19 31
27 27
4 2
24 24
40 17
15 3
46 23
```

### 样例输出 #3

```text
43
```

## 提示

### 样例解释 1

例如，一个圣诞老人遵循第 $2$ 种配送计划，另一个圣诞老人遵循第 $4$ 种配送计划时，家 $1,$ 家 $2,$ 家 $3,$ 家 $4,$ 家 $5$ 会由前者配送礼物，家 $6,$ 家 $7,$ 家 $8,$ 家 $9,$ 家 $10$ 会由后者配送礼物。

除此之外，选择第 $4$ 种和第 $6$ 种配送计划，或者选择第 $5$ 种和第 $6$ 种配送计划时，也能给所有房子配送至少 $1$ 份礼物，因此输出 `3`。

### 样例解释 2

无论怎样选择配送计划，都无法给家 $1$ 配送礼物。

### 约束

- $2\le N\le2\times10^5$
- $2\le M\le2N$
- $1\le S_i\le M$
- $1\le L_i<M$
- $(S_i,L_i)\ne(S_j,L_j)\ (1\le i<j\le N)$
- 输入均为整数

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT_abc489_e [ABC489E] Two Santas

- 作者：Oscar32（UID 927747）
- 发布时间：2026-12-26 13:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mfexbwnq

首先，为了方便计算，先按照 $S_i$ 排序。

接着考虑，如果固定右端点，前面有几个是可行的。

分讨：

$1.$ 如果当前 $S_i+L_i-1 < M$，则前面没有合适的搭配。因为需要有一个圣诞老人绕一圈，但 $1 \le L_i <M$。

$2.$ 如果当前 $S_i+L_i-1 \ge M$，那么先计算它最后到的的点 $T$。合适的搭配就是所有 $1 \le S_j \le T+1$ 且 $S_j+L_j-1 \ge S_i-1$ 的 $j$ 的数量。前者可以用二分求出 $j$ 的范围，挂上询问标签，后者可以用树状数组区间加，单点查。

代码如下：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n,m,ans=0;
struct node{
	int x,y;
}a[200010];
int tmp[200010];
bool cmp(node a,node b){
	if(a.x==b.x)return a.y<b.y;
	return a.x<b.x;
}
int c[400010];
int lowbit(int x){
	return (x&-x);
}
void add(int x,int y){
	while(x<=4e5){
		c[x]+=y;
		x+=lowbit(x);
	}
}
int query(int x){
	int ret=0;
	while(x){
		ret+=c[x];
		x-=lowbit(x);
	}
	return ret;
}
vector <int> qry[200010];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>a[i].x>>a[i].y;
	}
	sort(a+1,a+n+1,cmp);
	for(int i=1;i<=n;i++){
		tmp[i]=a[i].x;
	}
	for(int i=1;i<=n;i++){
		if(a[i].x+a[i].y-1>=m){
			int to=a[i].y-(m-a[i].x)-1;
			int id=upper_bound(tmp+1,tmp+n+1,to+1)-tmp-1;
			qry[id].push_back(a[i].x);
		}
	}
	for(int i=1;i<=n;i++){
			add(a[i].x,1);
			add(min(m+1,a[i].x+a[i].y+1),-1);
		for(int j:qry[i])ans+=query(j);
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 2：题解：AT_abc489_e [ABC489E] Two Santas

- 作者：ycc160229（UID 1224036）
- 发布时间：2026-12-22 16:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y24hisxy

这道题是一个环，所以我们把他转化到数轴上去看一下（注：我没用破环成链复制两份法），那么我们第 $i$ 个方案在数轴上就是 $[S_i,S_i+L_i-1]$（为了方便理解，我们定义 $E_i$ 为第 $i$ 条线段的终点，也就是 $E_i=S_i+L_i-1$）。  
那么这个问题就变为：给定 $N$ 个线段，问有多少方法选择两个线段，使得存在一个长度为 $M$ 的区间，满足它的每一个位置都被至少一个选择的线段覆盖。

我们可以把线段存成两份，一份按照 $S_i$ 排序，一份按照 $E_i$ 排序（这一份的数组是 $S'$ 和 $E'$，还有至于为什么把线段存成两份，看下面处理第一个条件的部分）。

~~有一个老套路：~~ 固定一个选择的线段，然后求另一个线段可以是哪些。  
我们固定了一个线段，假设它是 $[S_i,E_i]$，那么发现另一条线段（假设是 $[S'_j,E'_j]$）需要满足两个条件：
1. 它可以接上固定的线段，即 $E'_j+1\geq S_i$；
2. 它可以和固定的线段一起覆盖一个长度为 $M$ 的区间，即 $S'_j \leq E_i-M+1$。

对于第一个条件，我们在第一个数组中从后往前遍历并依次尝试固定这个线段，同时维护一个指针 $j$，初始值为 $j=N$，并不断判断是否$E'_j+1\geq S_i$，如果是那么就 $j \leftarrow j-1$。此时，所有指针 $j$ 遍历过的线段（除了第 $j$ 个线段）都是满足第一个条件的。

对于第二个条件，我们再制造一个树状数组。每次 $j \leftarrow j-1$ 之前，都把树状数组的第 $S'_j$ 个位置打一个标记（即使已经有了也要再打一个）。然后我们每次固定一个线段，指针 $j$ 维护完就查询 $E_i-M+1$ 及这个位置之前有多少个标记，此时，这些标记对应的所有线段和这个固定的线段 $i$ 组合都能够配对。

::::success[[AC](https://atcoder.jp/contests/abc489/submissions/81617452 "提交记录")代码]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
int N, M, tree[800005];
long long ans;
struct plan {
    int S, L, E;
}A[200005], B[200005];
void change(int x) {
    while (x <= 2 * M)
        tree[x]++, x += (x & -x);
}
int getsum(int x) {
    int ans = 0;
    while (x) {
        ans += tree[x];
        x -= (x & -x);
    }
    return ans;
}
int main() {
    scanf("%d%d", &N, &M);
    for (int i = 1;i <= N;i++) {
        scanf("%d%d", &A[i].S, &A[i].L);
        A[i].E = A[i].S + A[i].L - 1;
        B[i] = A[i];
    }
    sort(A + 1, A + N + 1, [](plan a, plan b)->bool {return a.S < b.S;});
    sort(B + 1, B + N + 1, [](plan a, plan b)->bool {return a.E < b.E;});
    for (int i = N, j = N;i >= 1;i--) {
        while (j && A[i].S <= B[j].E + 1)change(B[j--].S);
        if (A[i].E - M >= 0)
            ans += getsum(A[i].E - M + 1);
    }
    printf("%lld", ans);
    return 0;
}
```
::::

---

### 题解 3：题解：AT_abc489_e [ABC489E] Two Santas

- 作者：LeslieDantes（UID 677089）
- 发布时间：2026-12-22 14:06
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/v1r0ieyh

## 题意描述

一个长度为 $m$ 的环上有 $n$ 个给定区间，求有多少种选两个区间的方法，使得这两个区间的并集是整个环。

题目保证没有一个单独的区间会覆盖整个环。（因为 $L_i < m$）

*注：下文中“元素”指的是原问题环上的 $m$ 个元素，“位置”指的是破环成链后的 $2m$ 个位置。*

upd on 12.24：之前写的有点小错误，自己发现后改了一下。

## 题解

### Part 1

首先环比较难处理，所以**破环成链**。每个元素被复制成两份，$i$ 和 $i+m$ 对应同一个元素。所以区间并集是整个环意味着对每个 $i \le m$，$i$ 和 $i+m$ 中至少有一个被覆盖。

如果选择的两个区间有交点或者恰好首尾相接，那么不难发现它们的并集也是一个区间，所以这对区间满足要求等价于**它们的并集区间长度至少为 $m$**。

但是问题在于，会不会一对满足要求的区间的并集不是区间呢？事实上，如果我们钦定，没有跨过 $m$ 和 $1$ 的区间放在 $[l,r]$ 位置，跨过 $m$ 和 $1$ 的区间放在 $[l,r+m]$ 位置（对应到题目的输入中就是 $[s_i,s_i+l_i-1]$），那么**一对合法区间的并集必然是一个区间**。

下面的证明是严谨证明，略显繁琐，但其实自己画个图也是很容易感性地悟出来的，可以忽略这个证明。

:::info[严谨证明]
反证，假设一对合法区间 $(A,B)$ 的并集不是区间，也就是它们既不相交也不首尾相接。

直接考虑 $m$ 元素，根据上面的钦定方法，没有区间会覆盖 $2m$ 这个位置（这也说明代码中算到 $2m-1$ 就行），那么 $m$ 位置就必须被覆盖。根据假设，恰好其中一个区间 $A$ 覆盖 $m$ 位置。

- 如果 $B$ 在 $A$ 左边，那么一定有一个 $1<p<m$ 位置不被两个区间覆盖（否则这两个区间会首尾相接），那么 $p+m$ 位置必须被覆盖。考虑最大的这样的 $p$，则 $A$ 的起点就是 $p+1$，所以 $A$ 覆盖 $[p+1,p+m]$，与题目保证没有单独区间覆盖整个环矛盾！

- 如果 $B$ 在 $A$ 右边，这显然是不可能的，因为根据上文的钦定方法，区间左端点一定在 $[1,m]$ 内，而 $m$ 位置被 $A$ 覆盖了。

综上，假设不成立。
:::

所以，问题变成，求**有多少对相交区间的并集长度至少为 $m$**。

### Part 2

对于一个区间 $[l_1,r_1]$，我们算满足 $l_2 \le r_1-m+1$ 且 $r_2 \ge l_1-1$ 的区间数即可。这里肯定不会出现一个区间恰好包含另一个区间的情况，因为区间长度严格小于 $m$。

我们从 $m$ 开始向右枚举右端点 $r$，每次将所有左端点为 $r-m+1$ 的区间的右端点加入集合 $S$，然后枚举右端点为 $r$ 的区间的左端点 $l$，相当于求 $S$ 中 $\ge l-1$ 的元素个数。用树状数组维护 $S$ 即可。

## 代码

```cpp
#include<iostream>
#include<vector>
using namespace std;
vector<int> gl[800005] , gr[800005];
int n , m , f[800005];
void assign(int x)
{
	for (; x < m * 2; x += x & -x) f[x] ++;
}
int query(int x)
{
	if (x <= 0) return 0;
	int ret = 0;
	for (; x; x -= x & -x) ret += f[x];
	return ret;
}
int main()
{
	cin >> n >> m;
	for (int i = 1; i <= n; i++)
	{
		int l , r; scanf("%d%d" , &l , &r);
		r += l - 1;
		gl[l].push_back(r);
		gr[r].push_back(l);
	}
	long long ans = 0;
	int cnt = 0;
	for (int i = m; i < m * 2; i++)
	{
		for (int j : gl[i - m + 1]) assign(j) , cnt ++;
		for (int j : gr[i]) ans += cnt - query(j - 2);
	}
	cout << ans;
	return 0;
}

//夹带私货：强烈推荐大家看姜文导演的7部电影，部部都是经典，尤其是《让子弹飞》《太阳照常升起》和《一步之遥》直接封神！
```

---

### 题解 4：ABC489E solution

- 作者：firefly_szy（UID 1386224）
- 发布时间：2026-12-21 00:31
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/idhqirr3

## 思路
注意到是一个环，断环成链，因为覆盖完一圈再覆盖就没有任何意义，所以只需要接两段出来，每个可覆盖区间搞两个分别放在两段的对应位置。

考虑两个区间 $A=(s_A,L_A)$ 和 $B=(s_B,L_B)$，它们能合起来覆盖整个环，当且仅当 $B$ 的起点和 $A$ 能接上，同时 $B$ 的终点也要能和 $A$ 接上。形式化地，需要满足 $s_B\in[s_A+1,s_A+L_A]$ 并且 $s_B+L_B\ge s_A+M$。

考虑对每个 $A$，要统计满足起点在 $[s_A+1,s_A+L_A]$ 内、终点 $\ge s_A+M$的 $B$ 的个数。

具体地，把所有 $B$ 按终点从大到小排序，把所有 $A$ 的查询按阈值 $s_A+M$ 从大到小排序。然后从大到小处理查询，用一个 BIT 维护当前终点已经满足条件的 $B$ 的起点。每处理一个查询，先把终点 $\ge s_A+M$ 的 $B$ 全部加入 BIT，再查询起点落在 $[s_A+1,s_A+L_A]$ 内的个数，累加到答案。

每一对可行区间会被正反各数一次，所以最后答案需要除以 $2$。

复杂度 $O(N\log N)$。

~然后你就可以第 65 个过 E，非常厉害！~

## 代码

::::success[code]
```cpp
// code by Umbrella.
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define rep(i,l,r) for(int i=(l);i<=(r);i++)
#define per(i,r,l) for(int i=(r);i>=(l);i--)
#define pii pair<int,int>
#define fir first
#define sec second
#define pb push_back
#define mkp make_pair
namespace Umbrella{
	int n,m;
	struct Node{
		int s,len;
	}a[200005];
	struct Point{
		int st,ed;
	}pt[400005];
	struct Query{
		int l,r,t;
	}qr[200005];
	struct BIT{
		int n,tr[1000005];
		int lowbit(int x){ return x&-x; }
		void init(int x){
			n=x;
			rep(i,1,n){
				tr[i]=0;
			}
		}
		void add(int idx,int v){
			while(idx<=n){
				tr[idx]+=v;
				idx+=lowbit(idx);
			}
		}
		int sum(int idx){
			int res=0;
			while(idx>0){
				res+=tr[idx];
				idx-=lowbit(idx);
			}
			return res;
		}
		int qry(int l,int r){
			return sum(r)-sum(l-1);
		}
	}t;
	void solve(){
		cin>>n>>m;
		rep(i,1,n){
			cin>>a[i].s>>a[i].len;
		}
		int tot=0;
		rep(i,1,n){
			pt[++tot]={a[i].s,a[i].s+a[i].len};
			pt[++tot]={a[i].s+m,a[i].s+m+a[i].len};
		}
		rep(i,1,n){
			qr[i]={a[i].s+1,a[i].s+a[i].len,a[i].s+m};
		}
		sort(pt+1,pt+tot+1,[](Point a,Point b){
			return a.ed>b.ed;
		});
		sort(qr+1,qr+n+1,[](Query a,Query b){
			return a.t>b.t;
		});
		t.init(2*m+5);
		int ans=0;
		int p=0;
		rep(i,1,n){
			while(p<tot&&pt[p+1].ed>=qr[i].t){
				p++;
				t.add(pt[p].st,1);
			}
			ans+=t.qry(qr[i].l,qr[i].r);
		}
		cout<<ans/2;
	}
}
signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int _T=1;
//	cin>>_T;
	while(_T--){
		Umbrella::solve();
	}
	return 0;
}
```
::::

看起来长而已啦~

---

### 题解 5：题解：AT_abc489_e [ABC489E] Two Santas

- 作者：___Mitsui_Hisashi___（UID 1420536）
- 发布时间：2026-12-25 21:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6k0jgc0u

# Analysis

考虑观察选计划 $i$ 后剩余的情况：首先它一定是一个圆弧，按题目的给法，起点 $g_i=(s_i+l_i-1)\bmod m +1$，长度 $k_i=m-l_i$。我们称这段为缺口，则等价于计划 $i$ 与计划 $j$ 的并集覆盖全部，也就是缺口 $i$ 包含于计划 $j$。又由于 $l<m$，故一定不会选两个相同计划，那么最终答案就是总的合法有序对数再除以 $2$。

我们破环成链，用区间表示。计划 $i$ 为 $[s_i,s_i+l_i)$，缺口 $i$ 为 $[g_i,g_i+k_i)$，又注意到例如样例中缺口 4 包含于计划 6，但 $[1,6)\not\sube[8,17)$，所以将缺口 $i$ 复制两份 $[g_i,g_i+k_i)$ 和 $[g_i+m,g_i+k_i+m)$（若 $g_i+k_i+m>2m$ 直接跳过即可）。

:::info[缺口 $i$ 的两个备份一定不会被计划 $j$ 包含两次]
若被包含两次，即 $s_j\le g_i$ 且 $s_j+l_j\ge g_i+k_i+m$，得 $l_j\ge k_i+m>m$，与 $l_j<m$ 矛盾。
:::

区间 $[a,b)$ 包含于 $[l,r)$，也就是二维偏序，考虑使用扫描线。将所有区间排在一起并按左端点升序排序，若左端点相同则计划在缺口前。用线段树维护当前已扫过计划区间中右端点出现的次数，若为计划区间 $[l,r)$，则在位置 $r$ 单点 $+1$；若为缺口区间 $[a,b)$，$\text{ans}$ 加上 $[b,2m]$ 的和。最终输出 $\frac{\text{ans}}2$。

时间复杂度 $\mathcal O(n\log n)$，轻松通过。

# Code

```cpp line-numbers
#include"bits/stdc++.h"
#define int long long
#define M ((L + R) >> 1)
#define ls u << 1
#define rs u << 1 | 1
using namespace std;
const int N = 8e5 + 5;
int n, m;
struct range {
	int l, r;
	bool p;
};
vector<range>a;
int w[N << 2];
void pushup(int u) {
	w[u] = w[ls] + w[rs];
}
bool inrange(int L, int R, int l, int r) {
	return (L >= l) && (R <= r);
}
bool outrange(int L, int R, int l, int r) {
	return (L > r) || (R < l);
}
int caory(int u, int L, int R, int l, int r) {
	if (inrange(L, R, l, r))
		return w[u];
	else if (!outrange(L, R, l, r))
		return caory(ls, L, M, l, r) + caory(rs, M + 1, R, l, r);
	else
		return 0;
}
void update(int u, int L, int R, int pos, int x) {
	if (L == R) {
		w[u] += x;
		return;
	}
	if (pos <= M)
		update(ls, L, M, pos, x);
	else
		update(rs, M + 1, R, pos, x);
	pushup(u);
}
signed main() {
	cin.tie(0);
	cout.tie(0);
	ios::sync_with_stdio(0);
	cin >> n >> m;
	for (int i = 1, s, l; i <= n; i++) {
		cin >> s >> l;
		a.push_back({s, s + l, 1});
		int g = (s + l - 1) % m + 1, k = m - l;
		a.push_back({g, g + k});
		if (g + k + m <= 2 * m)
			a.push_back({g + m, g + k + m});
	}
	sort(a.begin(), a.end(), [](range &x, range &y) {
		if (x.l == y.l)
			return x.p > y.p;
		return x.l < y.l;
	});
	int ans = 0;
	for (auto [l, r, p] : a) {
		if (p)
			update(1, 1, 2 * m, r, 1);
		else
			ans += caory(1, 1, 2 * m, r, 2 * m);
	}
	cout << ans / 2;
	return 0;
}
```

---

### 题解 6：题解：AT_abc489_e [ABC489E] Two Santas

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-12-24 22:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wlmxu1e3

欸，看我分块冲冲冲。

[$\mathcal{Link}$](https://atcoder.jp/contests/abc489/tasks/abc489_e)

## 思路

断环为链复制两份这个就不多说了。

我们记 $T_i=S_i+L_i-1$，即第 $i$ 个 Santa 的终点。这里，$T_i$ 不需要对 $M$ 取模。

我们枚举 $i$，考虑怎么快速查找多少个符合条件的 $j$。

- 先考虑 $S_j$ 的范围。由于 $L_j<M$ 总是成立的，故一定有 $S_j\le T_i+1$；否则就要绕一整圈，走 $M$ 步。我们记 $rs$ 为满足上述条件的最大的 $j$，这个可以二分出来。

- 再考虑 $T_j$ 的范围。由于 $T$ 数组没有对 $M$ 取模，故这里一定有 $T_j\ge S_i-1+M$。

综合以上两条，我们相当于找同时满足 $i+1\le j\le rs$ 和 $T_j\ge S_i-1+M$ 的 $j$ 的数量。这个区赛时脑抽了，直接写了个分块，本质上是[这道题](https://www.luogu.com.cn/problem/P13977)改一下，$459$ ms 有惊无险。

## 代码

:::success[[AC](https://atcoder.jp/contests/abc489/submissions/81590277)]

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
const int N = 2e5 + 5;
int TT = 1;
int b[N], pos[N];
int L[N], R[N];

struct node{
    int s, t, l;
    bool operator<(const node& a) const{
        return s < a.s;
    }
} a[N];

void rebuild(int x)
{
    for1(i, L[x], R[x]) b[i] = a[i].t;
    sort(b + L[x], b + R[x] + 1);
}

int query(int l, int r, int c)
{
    if (l > r) return 0;
    int p = pos[l], q = pos[r], ans = 0;
    if (p == q){
        for1(i, l, r) ans += (a[i].t >= c);
    } else {   
        for1(i, p + 1, q - 1){
            int pos = lower_bound(b + L[i], b + R[i] + 1, c) - b;
            ans += R[i] - pos + 1;
        }
        for1(i, l, R[p]) ans += (a[i].t >= c);
        for1(i, L[q], r) ans += (a[i].t >= c);
    }
    return ans;
}

void solve()
{
	int n, m; cin >> n >> m;
    for1(i, 1, n) cin >> a[i].s >> a[i].l, a[i].t = a[i].s + a[i].l - 1;
    sort(a + 1, a + n + 1);
    int t = sqrt(n), tot = n / t;
    for1(i, 1, tot){
        L[i] = (i - 1) * t + 1;
        R[i] = i * t;
    }
    if (R[tot] < n) tot++, L[tot] = R[tot - 1] + 1, R[tot] = n;
    for1(i, 1, tot) rebuild(i);
    for1(i, 1, tot)
        for1(j, L[i], R[i])
            pos[j] = i;
    int ans = 0;
    for1(i, 1, n - 1){
        int l = i + 1, r = n, rs = 0;
        while (l <= r){
            int mid = l + r >> 1;
            if (a[mid].s <= a[i].t + 1) rs = mid, l = mid + 1;
            else r = mid - 1;
        }
        ans += query(i + 1, rs, a[i].s - 1 + m);
    }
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

:::

---

### 题解 7：题解：AT_abc489_e [ABC489E] Two Santas

- 作者：wuyuncheng（UID 1227964）
- 发布时间：2026-12-22 23:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cwlcoq5o

前置知识：[树状数组](https://oiwiki.org/ds/fenwick/)、[扫描线](https://oiwiki.org/geometry/scanning)。

简述题意：在一个长度为 $M$ 圆环上，给定 $N$ 个区间，每个区间用起点 $S_i$ 和长度 $L_i$ 表示，问有多少对区间能够**覆盖整个圆环**。

第一步显然是破环成链，即将覆盖整个环的要求转化为覆盖一条直线上的 $M$ 个点。

我们假设第一位圣诞老人走到的区间为 $[l_1, r_1]$。为了覆盖 $M$ 个点，第二位圣诞老人走的区间 $[l_2, r_2]$ 应满足 $l_2 \le r_1 + 1， r_2 \ge l_1 + M - 1$。

这时可以很自然的想到扫描线。我们可以通过对区间按左端点排序来解决第一个不等式，使用树状数组解决第二个不等式。

最后记得除以 $2$，因为答案求的是无序对。

上述做法时间复杂度为 $O(N \log N)$，可以通过本题。

```cpp line-numbers
#include <bits/stdc++.h>
#define ll long long
#define lowbit(x) (x & -x)
using namespace std;

const int N = 8e5 + 10;
pair<int, int> li[N], qry[N];
int s[N], l[N], r[N], c[N], sz;

void add(int x, int y) {
	for (int i = x; i <= sz; i += lowbit(i)) c[i] += y;
}

int query(int x) {
	int ans = 0;
	for (int i = x; i; i -= lowbit(i)) ans += c[i];
	return ans;
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	int n, m;
	cin >> n >> m;
	for (int i = 1; i <= n; i++) {
		cin >> s[i] >> l[i];
		li[i] = {s[i] + l[i], s[i]};
		li[i + n] = {s[i] + l[i] + m, s[i] + m};
	}
	for (int i = 1; i <= 2 * n; i++) {
		r[i] = li[i].second;
	}
	sort(r + 1, r + 2 * n + 1);
	sz = unique(r + 1, r + 2 * n + 1) - r - 1;
	sort(li + 1, li + 2 * n + 1, greater<pair<int, int>>());
	for (int i = 1; i <= n; i++) {
		qry[i] = {s[i] + m, i};
	}
	sort(qry + 1, qry + n + 1, greater<pair<int, int>>());
	ll ans = 0;
	int cur = 0;
	for (int i = 1; i <= n; i++) {
		int x = qry[i].first, y = qry[i].second;
		while (cur < 2 * n && li[cur + 1].first >= x) {
			cur++;
			int pos = lower_bound(r + 1, r + sz + 1, li[cur].second) - r;
			add(pos, 1);
		}
		int pos = upper_bound(r + 1, r + sz + 1, s[y] + l[y]) - r - 1;
		ans += query(pos);
	}
	cout << ans / 2 << '\n';
	return 0;
}
```

---

### 题解 8：ABC489E 离散二维数点

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-12-21 23:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gmhnj5c0

## 背景

本题解适合想要保留部分独立思考的选手。

没参赛，但我说这个环真的是太讨厌了。

## 正文

::::info[Question 1]
令起点为 $S$，长度为 $L$。

数据说明没有路线能独立成为一种方案。如果有两条路线 $i$ 和 $j$ 可以形成环，那么它们之间满足什么关系呢？
::::

::::warning[Hint 1 转换]
在 $i$ 的视角考虑 $j$，$S_j$ 和 $L_j$ 的取值都有一个区间，可以通过这些关系列式。好的列式可以尽量减少环的影响。
::::

::::success[Solution 1]

$$
S_i<p\le S_i+L_i
$$

$$
p+L_j\ge S_i+M
$$

其中 $p$ 是 $j$ 落在 $(S_i,S_i+M)$ 里的那个副本起点，即 $p=S_j$ 或 $p=S_j+M$。

第一式：$p$ 落在 $i$ 覆盖的范围内，保证 $i$ 能接到 $j$ 的起点，中间无缺口。左端开区间是因为 $p=S_i$ 表示同起点，距离 $0$，两计划并集长度 $\max(L_i,L_j)<M$，不合法。

第二式：$j$ 从 $p$ 覆盖 $L_j$ 个房子，终点 $p+L_j$ 至少到 $S_i$ 后一圈，保证 $j$ 补满剩下的部分。
::::

::::info[Question 2]
对每个 $i$，要数多少个 $j$ 同时满足上面两式？两个圣诞老人不可区分，怎么处理？
::::

::::warning[Hint 2 算法]
把每个计划复制成两个点，查询是“$x$ 在区间内，$y$ 不小于阈值”。按 $y$ 从大到小排序，树状数组维护 $x$。
::::

::::success[Solution 2]
每个计划 $j$ 复制成两个点：

$$
(x,y)=(S_j,\ S_j+L_j)
$$

$$
(x,y)=(S_j+M,\ S_j+M+L_j)
$$

按 $y$ 从大到小排序，扫到点就加入树状数组，扫到查询就查 $x$ 区间。每对会被数两次，最后除以 $2$。

同一计划的两个副本不会同时落入查询区间，因为查询区间长度 $L_i<M$，而两副本相距 $M$，所以每个 $j$ 最多被数一次。
::::

::::info[Question 3]
排序时相同 $y$ 怎么处理？区间端点怎么拆？
::::

::::warning[Hint 3 实现]
相同 $y$ 时点在前。区间拆成两个差分事件，右端点系数 $+1$，左端点系数 $-1$。
::::

::::success[Solution 3]
按 $y$ 从大到小排序，相同 $y$ 时点事件排在查询事件前面，因为条件是 $y\ge$ 阈值，等于也满足。

每个查询 $S_i<x\le S_i+L_i$ 拆成两个差分事件：在 $S_i+L_i$ 处系数 $+1$，在 $S_i$ 处系数 $-1$。扫描时遇到点就把它加入树状数组，遇到查询就按系数累加前缀和。最后答案除以 $2$。
::::

::::success[AC Code]

```cpp
#include<iostream>
#include<algorithm>
#define LL long long
#define Pir pair<int,int>
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
using namespace std;
struct Qr{
	int op,l,r,f;
	bool operator<(const Qr &nxt)const{
		if(r!=nxt.r)
			return r>nxt.r;
		return op<nxt.op;
	}
}sct[800005];
int tr[800005];
int lowbit(int x){
	return x&-x;
}
void update(int x,int y){
	while(x<=800000){
		tr[x]+=y;
		x+=lowbit(x);
	}
	return;
}
int query(int x){
	int sum=0;
	while(x>0){
		sum+=tr[x];
		x-=lowbit(x);
	}
	return sum;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n,m;
	cin>>n>>m;
	int tot=0;
	F(i,1,n){
		int s,t;
		cin>>s>>t;
		sct[++tot]={0,s,s+t,0};
		sct[++tot]={0,s+m,s+t+m,0};
		sct[++tot]={1,s,s+m,-1};
		sct[++tot]={1,s+t,s+m,1};
	}
	sort(sct+1,sct+tot+1);
	LL ans=0;
	F(i,1,tot){
		if(sct[i].op==0){
			update(sct[i].l,1);
		}else{
			ans+=sct[i].f*query(sct[i].l);
		}
	}
	cout<<ans/2;
	return 0;
}
```

::::

后记

预期难度：下位青。

AI：此文使用 DeepSleep 进行语言和 markdown 润色。

---

### 题解 9：ABC489E 题解

- 作者：qiuzhouyiiii（UID 1638505）
- 发布时间：2026-12-20 21:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2i90fq1f

首先把题目中的二元组 $(S,L)$ 转换成 $[l,r] = [S,S+L-1]$，并把所有区间按照左端点排序。观察选两个区间达成目标的条件，先钦定一个 $i$ 作为靠左的一个区间，考察另一个区间 $j$，要求 $j>i$。

第一，由于一个区间无法覆盖整个环，因此两个区间中间不能有空的位置，即 $l_j \le r_i+1$。

其次，两个区间的并覆盖的位置要 $\ge m$ 个，即 $r_j \ge l_i+m-1$。

容易发现由于区间左端点具有单调性，满足第一个条件限制的是一个前缀，可以二分得到最大的 $p$ 满足 $l_p \le r_i+1$。那么就转化为了 $j \in (i,p]$ 中 $r_j \ge l_i+m-1$ 的数量，树状数组二维数点即可，不会可移步 [Link](https://www.luogu.com.cn/problem/P10814)。将所有 $i$ 的答案累加就是最终的数量。

但你会发现当 $j \le i$ 时，有 $r_j < l_i+m-1$，因为 $r_i$ 最多是 $l_i+m-2$，$r_j$ 也不会大于这个最大值。因此 $j>i$ 这个限制没用，只需要前缀数点即可，无需将询问差分。这个人赛时没看出来。

实现上注意由于破环成链了，所以树状数组需要开到 $2m$，即 $8 \times 10^5$。

时间复杂度 $O(n \log m)$。

代码参考：https://atcoder.jp/contests/abc489/submissions/81585765

---

### 题解 10：题解：AT_abc489_e [ABC489E] Two Santas

- 作者：BGM114514（UID 705058）
- 发布时间：2026-12-22 19:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tcy3eq1g

竞选最优雅做法。

## Sol

因为思路过于顺畅，这里就直接讲做法了。

本文中的区间 $[l,r]$ 在 $r\le M$ 时定义为整点集合 $S=\set{l,l+1,\cdots,r-1,r}$，长度定义为 $|S|$。

若 $r>M$，则将区间 $[l,r](r<2M)$ 视为 $[l,M]\cup[1,r-M]$。

同样地，将点 $i$ 视作 $i \bmod M$。

首先不妨将所有方案按照 $s_i$ 从小到大排序。

不妨设 $1\le i<j\le N$，故 $s_i\le s_j$。

考虑什么时候 $[s_i,s_i+l_i-1]\cup[s_j,s_j+l_j-1]$ 可以覆盖 $1,2,\cdots,M$。

- 由于 $s_i\le s_j$，而 $l_j<M$，故 $[s_j,s_j+l_j-1]$ 不可能包含 $s_j-1$，故 $s_j-1\in [s_i,s_i+l_i-1]$，即 $s_i<s_j\land s_i+l_i\ge s_j$。

- 注意到上一条限制等价于 $i,j$ 所代表的区间覆盖的整点在环上连续。于是，由于两个区间必须覆盖 $1,2,\cdots,M$，故两区间长度和 $l_i+l_j$ 减去**不考虑回绕**的重复长度 $s_i+l_i-s_j$ 必然大于等于总长 $M$。即 $l_j-s_i+s_j\ge M$。

容易发现第二条限制包含了 $s_i<s_j$，并且两条条件都满足的组合一定能够覆盖。

::::info[证明]
限制二的漏洞在于没有考虑区间 $[s_j,s_j+l_j-1]$ 产生的回绕区间与 $[s_i,s_i+l_i-1]$ 的交集。但是限制一已经保证了两端区间首尾相接，如果回绕产生了交集，那么已经满足条件。于是得证。
::::

整理一下：

$$\begin{cases}
s_i+l_i\ge s_j\\
s_i+M\ge s_j+l_j
\end{cases}$$

这是一个经典状物，用 `vector` 存储 $i$ 在 $s_i+M$ 处对 $s_i+l_i$ 的贡献（$+1$），升序遍历下标，在 $s_j+l_j$ 处统计 $s_i+l_i\ge s_j$ 对答案的贡献。

换而言之，用时间轴维护限制二，用数据结构（这里用树状数组）维护限制一。（当然如果反过来也没关系）

时间复杂度 $\mathcal O(N+M\log M)$。

代码非常简洁，不需要任何分讨。

## Code

```cpp
#include<bits/stdc++.h>
#include<bits/extc++.h>
#include<atcoder/all>
using namespace atcoder;
using namespace __gnu_pbds;
using namespace std;
using ll=long long;
const int N=2e5+5;
int n,m;
struct wy{
	int s,l;
}a[N];
struct op{
	int typ,x;
};
vector<op> vec[N<<2];
struct BIT{
	int t[N<<2];
	void update(int pos,int k){for(;pos<=2*m;pos+=(-pos)&pos)t[pos]+=k;}
	int query(int pos){
		int res=0;
		while(pos)res+=t[pos],pos-=(-pos)&pos;
		return res;
	}
}tr;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i].s>>a[i].l,vec[a[i].s+m].push_back({0,a[i].s+a[i].l});
	for(int i=1;i<=n;i++)vec[a[i].s+a[i].l].push_back({1,a[i].s});
	long long ans=0;
	for(int i=1;i<=2*m;i++){
		for(auto &[op,x]:vec[i]){
			if(op==0)tr.update(x,1);
			else ans+=tr.query(2*m)-tr.query(x-1);
		}
	}
	cout<<ans<<endl;
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc489/submissions/81589296)

---

