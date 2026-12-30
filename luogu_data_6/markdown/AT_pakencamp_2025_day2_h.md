# AT_pakencamp_2025_day2_h Sunk Islands

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2025_day2_h

## 题目描述

**本题为交互题。**

在“パ研洋”上漂浮着 $N$ 个岛屿，编号为 $1,2,\dots,N$。

还有 $N-1$ 座桥，第 $i$ 条桥连接岛屿 $U_i$ 和 $V_i$。这里，任意一个岛屿都可以通过某些桥经过若干次抵达其他任意岛屿。

“K 运営長”打算将这些岛屿全部纳入自己的支配，但他并不知道桥的结构。因此，他打算多次向了解桥结构的“パンサーカメレオン”的パ太郎提问，以此推断出桥的连接方式。

提问流程如下：

1. “K 运営長”选择 1 个及以上、最多 $N$ 个岛屿，并告知パ太郎。
2. パ太郎会按照以下要求，在这 $N$ 个岛屿中沉没一些岛屿，然后告诉 K 运営長最多能保留下多少座未被沉没的岛屿。
    - 所有未被沉没的岛屿，必须都包含在 K 运営長选择的集合内。
    - 保留下来的所有岛屿必须构成连通块，即任意两个保留下来的岛屿间，都可以通过桥经过若干次到达。
    - 任意一个保留下来的岛屿，其相邻未沉没的岛屿不超过 2 个。
   
注意，这是パ太郎的思想实验，实际不会将岛屿沉没。

但由于パ太郎也很忙，他最多只会回答 $L$ 次提问。

给定岛屿数和允许向パ太郎提问的最大次数，要求编程实现 K 运営長推断所有桥连接关系的策略。

## 输入格式

首先，标准输入给出 $N,L$。

```
N L
```

接下来，你可以与パ太郎进行至多 $L$ 次交互，每次提问的输出格式如下：

假设你选择的岛屿集合为 $s_1,s_2,\dots,s_n$，则应输出：

```
? n s_1 s_2 ... s_n
```

之后，パ太郎会返回整数 $X$，输入格式如下：

```
X
```

这里 $X$ 含义如下：

- 若 $X\ne -1$，则表示回答为 $X$。
- 若 $X=-1$，则表示你提问的次数超过了 $L$ 次，或者提问格式不正确。
    - 此时，程序已被判为不正确，请立即终止程序。

当你确定得出了所有桥的整体结构之后，请按如下格式在一行内输出，且该输出不计入次数限制：

```
! u_1 v_1 u_2 v_2 ... u_{N-1} v_{N-1}
```

其中每对 $u_i,v_i$ 表示一座桥连接的两个岛屿，且同一座桥不可重复输出。输出后，程序需立即终止。

如任一次输出不满足上述任何规定，会收到输入 `-1`。

```
-1
```

此时程序已被判为错误，请立即终止程序。

## 输出格式

见上文描述。

## 提示

## 子任务

1. （5 分） $L=33000$
2. （25 分） $L=10000$
3. （20 分） $L=6400$
4. （50 分） $L=4600$

## 注意事项

- **每次输出后，都要在末尾加上换行并立刻刷新输出缓冲区，否则可能会因 TLE 被判超时。**
- 当输出答案或收到 `-1` 时，请立即终止程序，否则结果不可预期。
- 多余的换行被视为输出格式不正确。
- **评测环境为非自适应（non-adaptive）**，即所有岛屿的桥连接在对话开始前就已确定，不会因过程中交互而改变。

## 输入输出样例说明

以 $N=5, U=(1,2,2,2), V=(2,3,4,5), L=10$ 为例，交互示例如下：

| 输入输出        | 内容                                    | 说明                                                   |
| ---------------| --------------------------------------- | ------------------------------------------------------ |
| 输入           | `5 10`                                  | 首先输入 $N,L$                                         |
| 输出           | `? 2 1 2`                               | 向パ太郎提问 $s=\{1,2\}$                               |
| 输入           | `2`                                     | 保留 $1,2$，沉没其他岛屿，最大为 2                     |
| 输出           | `? 4 1 3 4 5`                           | 提问 $s=\{1,3,4,5\}$                                   |
| 输入           | `1`                                     | 只可保留 $1$，沉没其他岛屿                             |
| 输出           | `? 4 2 3 4 5`                           | 提问 $s=\{2,3,4,5\}$                                   |
| 输入           | `3`                                     | 可保留 $2,3,4$，沉没 $5$                               |
| 输出           | `! 1 2 3 2 5 2 2 4`                    | 提交答案并终止程序。                                   |

请注意，这只是交互的一种示例，未必足以推断所有桥的结构，且该组数据不一定符合实际评测数据的约束条件。

## 数据范围

- $N = 256$
- $1 \leq U_i,V_i\leq N\quad(1\leq i\leq N-1)$
- 任意两个岛屿均可经若干桥直达对方。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_pakencamp_2025_day2_h Sunk Islands

- 作者：ran_qwq（UID 743048）
- 发布时间：2026-08-14 15:04
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/pottv9wk

把 $1\sim n$ 依次加入，维护森林，寻找 $i$ 和 $1\sim i-1$ 的所有连边。

森林一定是二分图，考虑维护当前森林的两个独立集 $V_0,V_1$。询问 $V_*\cup\{i\}$，独立集一定没有边，如果答案不为 $1$ 表示 $i$ 和该集合有边。如果有边，在集合中二分每条边。如果剩下集合没有边就退出。

可能一个点和之前两个独立集都连通，所以每次加点要重构独立集。

树一定有 $n-1$ 条边，所以询问次数是 $n\log n+3n$ 的，实测只需 $2200$ 次左右。[代码。](https://atcoder.jp/contests/pakencamp-2025-day2/submissions/78352332)

---

### 题解 2：题解：AT_pakencamp_2025_day2_h Sunk Islands

- 作者：KingGojianOfYue（UID 765376）
- 发布时间：2026-08-14 16:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qzu62y6e

这是啥玩意。

不妨考虑随机顺序贪心划分出独立集（具体的，每加入一个点看看查询之后的结果是否为 $1$，若不是，则删去），发现最多只会有 $5$ 组。

接下来对于第 $i$ 组独立集直接遍历独立集中的每个点对前面的 $1$ 到 $i-1$ 的每组二分出连边即可。

对于精细实现二分连边：对若左半部分与该点的答案不为 $1$，则不必询问右半部分与该点的答案，直接对右半部分进行二分。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
inline int query(vector<int>&v){cout<<"? "<<v.size()<<' ';
for(auto it:v)cout<<it<<' ';cout<<endl;int x;cin>>x;return x;}
inline void answer(vector<int>&u,vector<int>&v){cout<<"! ";
for(int i=v.size()-1;~i;--i)cout<<u[i]<<' '<<v[i]<<' ';cout<<endl;}
int f[505],p[505],cnt,i,j;vector<vector<int> >v;
vector<int>au,av;mt19937 rnd(time(NULL));
void work(vector<int>c,int u){
	int si=c.size();
	if(si==1){au.push_back(c[0]),av.push_back(u);return;}
	vector<int>v1(c.begin(),c.begin()+(si>>1)),v2(c.begin()+(si>>1),c.end());
	v1.push_back(u),v2.push_back(u);
	if(query(v1)==1)return v2.pop_back(),work(v2,u);
	else{v1.pop_back(),work(v1,u);if(query(v2)!=1)v2.pop_back(),work(v2,u);}
}void solve(int n,int L){
	v.clear(),au.clear(),av.clear(),cnt=0;
	for(i=1;i<=n;++i)f[i]=0,p[i]=i;shuffle(p+1,p+n+1,rnd);
	while(cnt!=n){
		vector<int>c;
		for(i=1;i<=n;++i)if(!f[i]){c.push_back(p[i]);
		if(query(c)==1)f[i]=1,++cnt;else c.pop_back();}
		v.push_back(c);
	}for(i=0,L=v.size();i<L;++i)
	for(j=i+1;j<L;++j)for(auto it:v[j])work(v[i],it);
	answer(au,av);
}int main(){
	int n,l;cin>>n>>l;solve(n,l);
	return 0;
}
```

---

### 题解 3：题解：AT_pakencamp_2025_day2_h Sunk Islands

- 作者：180700553dd（UID 1130462）
- 发布时间：2026-08-17 10:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wtx8s7op

## 发现

发现返回最长的路径作用微乎其微，最大的用处就是检测**一个点和一个互相不连接的点集是否有连边**。于是我们有一个暴力的做法就是对于每个点暴力寻问每一个点是否和它连边，每个点最坏是询问 $n$ 次的，总共 $n^2$。

## 操作
于是我们考虑第 $i$ 个点向之前的 $i-1$ 个点连边，若前 $i-1$ 个点已经处理完并形成若干个连通块，那么：

- 我们对他进行黑白染色，**同色点之间肯定互不连边**。
- 对于一种颜色，先询问 $i$ 和**所有**该颜色点是否有连边，若有，则二分查找第一个与 $i$ 连边的点，每次询问一个**前缀**是否与 $i$ 连边。
- 找到后删除。

那么最后就是每条边会被检验一次、二分一次，每个点会被额外检测一次无效的。总共 $(n - 1)(\log n + 1) + n$ 次。

分块做法应该也类似，总之主要要把前 $i-1$ 个点划分成若干个互不连边的点集。
```cpp
#include "islands.h"
#include <vector>
#include <cstring>
#include <iostream>
using namespace std;
int query(const vector<int> &S);
void answer(const vector<int> &U, const vector<int> &V);
vector<int> U, V;
const int N = 305;
int n;
int col[N];
vector<int> ve[N];
void dfs(int x, int c){//染色
	if(col[x] != -1) return;
	col[x] = c;
	for(int v : ve[x]){
		dfs(v, !c);
	}
}
bool check(vector<int> &ve, int pre){//检验前缀
	vector<int> q;
	for(int i = 0;i <= pre;i++){
		q.push_back(ve[i]);
	}
	return (query(q) > 1);
}
void sol(int c, int x){//对于一个颜色进行操作
	while(1){
		vector<int> q;
		q.push_back(x);
		for(int i = 1;i <= n;i++){
			if(col[i] == c) q.push_back(i);
		}
		if(q.empty()) return;
		int mx = query(q);
		if(mx == 1) return;
		int l = 1, r = q.size() - 2;
		int ans = r + 1;
		while(l <= r){
			int mid = (l + r) >> 1;
			if(check(q, mid)){
				ans = mid;
				r = mid - 1;
			}else{
				l = mid + 1;
			}
		}
		ans = q[ans];
		ve[x].push_back(ans);
		ve[ans].push_back(x);
		U.push_back(x);
		V.push_back(ans);
		col[ans] = -1;
	}
}
void solve(int N, int L) {
	n = N;
	for(int i = 1;i <= n;i++){
		ve[i].clear();
	}
	U.clear(), V.clear();
	for(int i = 1;i <= n;i++){
		memset(col, -1, sizeof(col));
		for(int j = 1;j <= i - 1;j++){
			dfs(j, 0);
		}
		sol(0, i);
		sol(1, i);
	}
	answer(U, V);
}
```


xzy 太强了！%%%

感觉很套路的一道题，但是赛时不会，鉴定为我是弱智。

---

### 题解 4：题解：AT_pakencamp_2025_day2_h Sunk Islands

- 作者：stripe_python（UID 928879）
- 发布时间：2026-08-14 15:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i2kxi9a0

> 这是一道交互题。
>
> 交互库隐藏了一棵 $n$ 个点的无根树。你可以给出点集 $S$，询问 $S$ 的导出子图的直径点数。
>
> 还原树的形态。
>
> $n=256$，满分询问次数 $4600$。交互库非自适应。
>
> Bonus：询问次数 $3000$。

取树上独立集 $S$，询问 $S \cup \{x\}$ 可以确定 $x$ 在树上的相对位置：

- 答案为 $1$，则 $x$ 与 $S$ 中任意点无边。
- 答案为 $2$，则 $S$ 中存在唯一点与 $x$ 有边。
- 答案为 $3$，则 $S$ 中存在两个点与 $x$ 有边。

考虑增量法。我们维护前缀森林，并确定新点 $x$ 的位置。

对森林黑白染色，取所有黑点和所有白点作为独立集。对独立集 $S$，若 $x $ 与 $S$ 中的点有连边，则将 $S$ 从中点处划分为两个不交子集 $S_1,S_2$ 递归下去。

考虑一条边会在 $\log n$ 次询问中产生贡献，均摊下来询问次数 $n \log n$。将加点顺序和 $S$ 的顺序随机打乱，实现后的询问次数约为 $3500$。

注意到 $S \cup \{x\}$ 的答案为 $2$ 时，$S_1$ 和 $S_2$ 有且仅有一个子集需要递归。我们先递归一侧，若 $S_1 \{x\}$ 的答案不为 $1$ 就没有必要询问 $S_2 \cup \{x\}$ 了。添加剪枝后询问次数约为 $2900$，可以通过。

:::::info[代码]

```cpp line-numbers
const int N = 300;
int ask(vector<int> a) {
    cout << "? " << a.size() << ' ';
    for (int i : a) cout << i << ' ';
    cout << endl;
    int x; cin >> x;
    return x;
}
void answer(vector<int> u, vector<int> v) {
    cout << "! ";
    for (int i = 0; i < (int)u.size(); i++) cout << u[i] << ' ' << v[i] << ' ';
    cout << endl;
} 

vector<int> e[N];
int col[N];
void dfs(int u, int fa) {
    for (int v : e[u]) {
        if (v == fa) continue;
        col[v] = col[u] ^ 1, dfs(v, u);
    }
}

bool work(vector<int> a, int x) {
    if (a.empty()) return false;
    vector<int> b = a; b.emplace_back(x);
    int val = ask(b);
    if (val == 1) return false;
    if (a.size() == 1) {
        int y = a[0];
        e[x].emplace_back(y), e[y].emplace_back(x);
        return true;
    }
    shuffle(a.begin(), a.end(), rand32);
    int mid = a.size() / 2;
    vector<int> l(a.begin(), a.begin() + mid), r(a.begin() + mid, a.end());
    bool f1 = work(l, x);
    if (val == 2 && f1) return true;
    return work(r, x) | f1;
}

void _main() {
    int N, L; cin >> N >> L;
    vector<int> v;
    for (int i = 1; i <= N; i++) v.emplace_back(i);
    shuffle(v.begin(), v.end(), rand32);
    for (int i = 1; i < N; i++) {
        fill(col + 1, col + N + 1, -1);
        for (int j = 0; j < i; j++) if (col[v[j]] == -1)
            col[v[j]] = 0, dfs(v[j], -1);
        vector<int> a, b;
        for (int j = 0; j < i; j++) {
            if (col[v[j]] == 0) a.emplace_back(v[j]);
            else b.emplace_back(v[j]);
        }
        work(a, v[i]), work(b, v[i]);
    }
    vector<int> p, q;
    for (int u = 1; u <= N; u++)
        for (int v : e[u]) 
            if (u < v) p.emplace_back(u), q.emplace_back(v);
    answer(p, q);
} 
```

---

### 题解 5：题解：AT_pakencamp_2025_day2_h Sunk Islands

- 作者：wizard_Marshall（UID 474470）
- 发布时间：2026-08-14 19:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4e3rol0b

考虑具体路径长度的信息量是很少的，但独立集给的信息是很多的。

首先询问一个集合 $S$，如果得到的答案大于 $1$，则说明内部有边，否则没有。这个是清楚的。

对于给的图 $G$ 的点集 $S$，我们先问出来一个极大独立集 $A$，具体方法是每次询问 $A \cap \{x\}$，能加则加。


设 $B=S \setminus A$，然后就只剩下 $B$ 与 $A$ 以及 $B$ 内部的边需要求。

枚举 $B$ 里面的点 $x$，对于它和 $A$ 之间的边，二分判断即可。如果已知 $x$ 与某个集合之间有边，把这个集合拆成两半，先问左边是否存在边，如果没有可以直接递归右边，否则两边都需要判断。

求出来了 $A$ 和 $B$ 之间的边之后，将 $B$ 作为一个新图继续做这个过程即可，直到集合大小为 $1$。

## Code

```cpp
#include "islands.h"
using namespace std;

vector <int> u, v;
int n, L;

void find(int x, vector <int> s, int l, int r) {
    if (l == r) {
        u.push_back(s[l]);
        v.push_back(x);
        return;
    }
    int m = (l + r) / 2;
    vector <int> now;
    for (int i = l; i <= m; i++) {
        now.push_back(s[i]);
    }
    now.push_back(x);
    if (query(now) > 1) {
        find(x, s, l, m);
        now.clear();
        for (int i = m + 1; i <= r; i++) {
            now.push_back(s[i]);
        }
        now.push_back(x);
        if (query(now) > 1) {
            find(x, s, m + 1, r);
        }
    }else {
        find(x, s, m + 1, r);
    }
    return;
}


void dfs(vector <int> S) {
    int len = S.size();
    if (len <= 1)return;
    vector <int> a, b;
    for (auto i : S) {
        vector <int> c = a;c.push_back(i);
        if (query(c) == 1) {
            a.push_back(i);
        }else {
            b.push_back(i);
        }
    }
    for (auto i : b) {
        find(i, a, 0, a.size() - 1);
    }

    dfs(b);
    return;
}

void solve(int nn, int LL) {
    n = nn;L = LL;
    u.clear();v.clear();
    vector <int> s(n);
    for (int i = 0; i < n; i++) {
        s[i] = i + 1;
    }
    dfs(s);
    answer(u, v);
    return;
}
```

---

### 题解 6：题解：AT_pakencamp_2025_day2_h Sunk Islands

- 作者：xzy_AK_IOI（UID 1183074）
- 发布时间：2026-08-14 19:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8jpsqevk

zr 神秘模拟赛出了这题，但 $L=3000$。


#### 思路分析

容易得到一个 $\frac{n(n-1)}{2}$ 次的解，可以获得高贵的 5 pts。

考虑**乱搞**，我们发现我们每次可以从图中选出一些点，使这些点两两之间无连边，这是容易的，判断新加入这个点后查询的返回值是否为 $1$ 即可，这样我们可以将原图化为 $m$ 个点集，其中一个点集内的点不交。


发现我们可以把每一个点拿出来，然后扫一遍除它所在点集之前的点集，判断是否有交，若有交在逐个判断，容易发现当 $m$ 为 $\sqrt n=16$ 时最优，此时查询次数大概在 $3800\sim 3900$ 附近，通过原题已经绰绰有余，但在 zr 只能获得 70 pts。


考虑优化，设点 $i$ 与点集 $j$ 的返回值为 $k$，则当 $k=2$ 时我们发现 $i$ 与 $S_j$ 只有一个交点，这时候我们可以直接二分查找，当 $k>2$ 时我们沿用二分的思想，但当 $[l,mid]$ 有交时还要判断 $[mid+1,r]$ 是否有交。


这样次数大概在 $2800\sim 2900$ 附近，可以通过。



#### 完整代码


```cpp
#include<bits/stdc++.h>
#include "islands.h"
using namespace std;
#define lli long long
#define db long double
#define ull unsigned long long
#define F(i,k,n) for (int i=k;i<=n;i++)
#define R(i,k,n) for (int i=k;i>=n;i--)
#define pu push_back
#define mpr make_pair
#define lowb(x) (x&(-x))
#define ls(p) (p<<1)
#define rs(p) (p<<1|1)
#define mes(a,b) memset(a,b,sizeof a)
#define ui unsigned int
const int N=2e5+20;
const int mod=1e9+7;
const db eps=1e-18;
vector<int>v[N];
bool p[N];
int n,a,b,t;
int hp[N];
bool h[N];
vector<int>x,y;
void dfs(int f,int j,int l,int r){
	if (l==r){
		x.pu(f);
		y.pu(v[j][l]);
		return;	
	}
	vector<int>ll,rr;
	ll.pu(f),rr.pu(f);
	int mid=(l+r)>>1;
	F(i,l,mid) ll.pu(v[j][i]);
	F(i,mid+1,r) rr.pu(v[j][i]);
	bool p=0;
	if (query(ll)>=2) p=1,dfs(f,j,l,mid);
	if (!p || query(rr)>=2) dfs(f,j,mid+1,r);
}
void dfs2(int f,int j,int l,int r){
	if (l==r){
		x.pu(f);
		y.pu(v[j][l]);
		return;	
	}
	vector<int>ll;
	ll.pu(f);
	int mid=(l+r)>>1;
	F(i,l,mid) ll.pu(v[j][i]);
	if (query(ll)>=2) dfs2(f,j,l,mid);
	else dfs2(f,j,mid+1,r);
}
bool cmp(vector<int>a,vector<int>b){
	return (int)a.size()>(int)b.size();
}
void solve(int n,int L){
	srand(time(0));
	x.clear(),y.clear();
	F(i,0,n) p[i]=0,h[i]=0,v[i].clear();
	int num=0,m=0;
	int k=0;
	F(i,1,n){
		int x=rand()%n;
		while (h[x]){
			x=(x+1)%n;
		}
		hp[i]=x+1;
		h[x]=1;
	}
	while (num<n){
		m++;
		k=0;
		v[m].clear();
		F(j,1,n){
			if (!p[hp[j]]){
				v[m].pu(hp[j]);
				if (query(v[m])>1){
					v[m].pop_back();
				}
				else p[hp[j]]=1,num++,k++;
			}
		}
	}
	sort(v+1,v+1+m,cmp);
	F(i,1,m){
		F(j,1,i-1){
			F(k,0,(int)v[i].size()-1){
				int f=v[i][k];
				vector<int>yy;
				yy.pu(f);
				F(p,0,(int)v[j].size()-1){
					int t=v[j][p];
					yy.pu(t);
				}
				int an=query(yy);
				if (an>2){
					dfs(f,j,0,(int)v[j].size()-1);
				}
				else if (an==2){
					dfs2(f,j,0,(int)v[j].size()-1);
				} 
			}
		}
	}
	answer(x,y);
} 
```

---

