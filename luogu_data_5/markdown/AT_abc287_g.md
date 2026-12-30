# AT_abc287_g [ABC287G] Balance Update Query

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 二分, 树状数组, 分块
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc287_g

## 题目描述

高桥君有 $N$ 种类的卡牌，每种卡牌各有 $10^{100}$ 张。最初，第 $i$ 种卡牌的得分为 $a_i$，可用张数为 $b_i$。

现在给出 $Q$ 个如下形式的查询，请按顺序处理：

- `1 x y` ：将第 $x$ 种卡牌的得分设为 $y$。
- `2 x y` ：将第 $x$ 种卡牌的可用张数设为 $y$。
- `3 x` ：如果可以选择 $x$ 张卡牌，且满足每种卡牌选择的数量不超过其可用张数，则输出所能获得的最大得分总和，否则输出 $-1$。

## 输入格式

输入按以下格式从标准输入给出。$\mathrm{query}_i$ 表示第 $i$ 个查询。

> $N$  
> $a_1$ $b_1$  
> $\vdots$  
> $a_N$ $b_N$  
> $Q$  
> $\mathrm{query}_1$  
> $\vdots$  
> $\mathrm{query}_Q$

## 输出格式

设第 $3$ 类查询共有 $M$ 个。请输出 $M$ 行，第 $i$ 行输出第 $i$ 个 $3$ 类查询的答案。

## 样例

### 样例输入 #1

```text
3
1 1
2 2
3 3
7
3 4
1 1 10
3 4
2 1 0
2 3 0
3 4
3 2
```

### 样例输出 #1

```text
11
19
-1
4
```

## 提示

### 限制条件

- $1 \leq N, Q \leq 2 \times 10^5$
- $0 \leq a_i \leq 10^9$
- $0 \leq b_i \leq 10^4$
- 对于第 $1$ 类查询，$1 \leq x \leq N, 0 \leq y \leq 10^9$
- 对于第 $2$ 类查询，$1 \leq x \leq N, 0 \leq y \leq 10^4$
- 对于第 $3$ 类查询，$1 \leq x \leq 10^9$
- 至少包含一个第 $3$ 类查询
- 所有输入均为整数

### 样例解释 1

对于第 $1$ 个 $3$ 类查询，可以选择第 $2$ 种卡牌 $1$ 张、第 $3$ 种卡牌 $3$ 张，得分总和为 $11$，这是最大值。  
对于第 $2$ 个 $3$ 类查询，可以选择第 $1$ 种卡牌 $1$ 张、第 $3$ 种卡牌 $3$ 张，得分总和为 $19$，这是最大值。  
对于第 $3$ 个 $3$ 类查询，无法选择 $4$ 张卡牌，因此输出 $-1$。  
对于第 $4$ 个 $3$ 类查询，可以选择第 $2$ 种卡牌 $2$ 张，得分总和为 $4$，这是最大值。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc287_g [ABC287G] Balance Update Query

- 作者：Qfaiser（UID 1112689）
- 发布时间：2026-07-19 11:29
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/dk9v6jds

## solution

动态开点权值线段树上二分。

题意：有 $n$ 种卡牌，支持修改某种卡牌得分 $a_i$ 或张数 $b_i$，询问 $x$ 张卡的得分最大和。

用权值线段树：以 $a_i$ 为下标，维护得分为 $a_i$ 的卡牌总得分、总张数。
* 操作一：相当于在 $a_x$ 减去 $b_x$，在 $y$ 加上 $b_x$。
* 操作二：相当于在 $a_x$ 加上 $y-b_x$。
* 操作三：贪心显然从 $a_i$ 大的选，也就是从权值线段树的右边开始，选前 $x$ 张，线段树上二分找到“最右边的张数和 $>x$ 的位置”，二分时优先选右儿子，右儿子不够再选左儿子，可以在二分时计算贡献。

值域较大，可以动态开点或离散化。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define mid ((l+r)>>1)
#define int long long
const int N=2e5+5;
int n, rt, tot, a[N], b[N], sum[N*32], cnt[N*32], ls[N*32], rs[N*32], q;
void upd (int &rt, int l, int r, int A, int B) {
	if (!rt) rt=++tot;
	sum[rt]+=A*B, cnt[rt]+=B;
	if (l==r) return ;
	if (A<=mid) upd(ls[rt], l, mid, A, B);
	else upd(rs[rt], mid+1, r, A, B);
}
int find (int u, int l, int r, int x) {
	if (l==r) return l*x; // l：当前每张得分，x：张数
	if (cnt[rs[u]]>=x) return find(rs[u], mid+1, r, x); // 优先选右
	else return sum[rs[u]]+find(ls[u], l, mid, x-cnt[rs[u]]);
}
signed main () {
	cin >> n;
	for (int i=1; i<=n; ++i)
		cin >> a[i] >> b[i],
		upd(rt, 0, 1e9, a[i], b[i]);
	cin >> q;
	for (int op, x, y; q--; ) {
		cin >> op >> x;
		if (op==1) 
			cin >> y, upd(rt, 0, 1e9, a[x], -b[x]),
			a[x]=y, upd(rt, 0, 1e9, y, b[x]);
		else if (op==2) 
			cin >> y, upd(rt, 0, 1e9, a[x], y-b[x]), b[x]=y;
		else 
			if (cnt[rt]<x) cout << "-1\n";
			else cout << find(1, 0, 1e9, x) << '\n';
	}
	return 0;
}
```

---

### 题解 2：ABC287G 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-06-05 10:41
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/82himxyb

线段树上二分入门题。

考虑一个贪心：每次询问按 $a_i$ 从大到小选。正确性显然。

考虑动态开点值域线段树，每个结点 $[l, r]$ 存 $\sum\limits_{a_i \in [l, r]} b_i$ 和 $\sum\limits_{a_i \in [l, r]} a_i b_i$。线段树上二分找到第一个 $\sum\limits_{i = p}^{\infty} b_i > x$ 的 $p$，那么 $a_i \in [p + 1, \infty]$ 的 $a_i$ 全选，$a_i = p$ 选的数量根据还能选多少数而定。

时间复杂度 $O((n + q) \log V)$。

[code](https://atcoder.jp/contests/abc287/submissions/41994277)

---

### 题解 3：题解：AT_abc287_g [ABC287G] Balance Update Query

- 作者：skimlight（UID 1035321）
- 发布时间：2026-10-03 13:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pebrhbj2

单点修改、全局前 $K$ 大查询。

权值线段树的每个节点维护两个信息：当前分数区间内的卡片总数 $cnt$ 和卡片分数总和 $sum$。

对于查询操作，在线段树上二分：优先查右子树（高分数），如果右子树总数大于等于 $x$，则递归右子树；否则取右子树全部，并递归左子树找剩下的。

```cpp
#include <bits/stdc++.h>
#define lc i << 1
#define rc i << 1 | 1
using namespace std;
using ll = long long;
const int N = 4e5 + 5;
int n, Q;
int a[N], b[N];
int q_type[N], q_x[N], q_y[N];
int val[N], res;
ll cnt[N * 4], s[N * 4];

int get_id(int v) {
    int pos = lower_bound(val + 1, val + res + 1, v) - val;
    if (pos <= res && val[pos] == v) {
        return pos;
    }
    return -1;
}
void update(int i, int l, int r, int x, ll k) {
    if (l == r) {
        cnt[i] += k;
        s[i] += k * val[l];
        return;
    }
    int mid = (l + r) / 2;
    if (x <= mid) {
        update(lc, l, mid, x, k);
    } 
    else {
        update(rc, mid + 1, r, x, k);
    }
    cnt[i] = cnt[lc] + cnt[rc];
    s[i] = s[lc] + s[rc];
}
ll query(int i, int l, int r, ll k) {
    if (k <= 0) {
        return 0;
    }
    if (l == r) {
        return k * val[l];
    }
    int mid = (l + r) / 2;
    if (cnt[rc] >= k) {
        return query(rc, mid + 1, r, k);
    } 
    else {
        return s[rc] + query(lc, l, mid, k - cnt[rc]);
    }
}
int main() {
    ios_base::sync_with_stdio(false), cin.tie(0);
    cin >> n;
    for (int i = 1; i <= n; ++i) {
        cin >> a[i] >> b[i];
        val[++ res] = a[i];
    }
    cin >> Q;
    for (int i = 1; i <= Q; ++i) {
        cin >> q_type[i];
        if (q_type[i] == 1) {
            cin >> q_x[i] >> q_y[i];
            val[++ res] = q_y[i];
        } 
        else if (q_type[i] == 2) {
            cin >> q_x[i] >> q_y[i];
        } 
        else {
            cin >> q_x[i];
        }
    }
    sort(val + 1, val + res + 1);
    res = unique(val + 1, val + res + 1) - (val + 1);
    for (int i = 1; i <= n; ++i) {
        update(1, 1, res, get_id(a[i]), b[i]);
    }
    for (int i = 1; i <= Q; ++i) {
        if (q_type[i] == 1) {
            int x = q_x[i], y = q_y[i];
            update(1, 1, res, get_id(a[x]), -b[x]);
            a[x] = y;
            update(1, 1, res, get_id(a[x]), b[x]);
        } 
        else if (q_type[i] == 2) {
            int x = q_x[i], y = q_y[i];
            update(1, 1, res, get_id(a[x]), -b[x]);
            b[x] = y;
            update(1, 1, res, get_id(a[x]), b[x]);
        } 
        else {
            ll x = q_x[i];
            if (cnt[1] < x) {
                cout << -1 << "\n";
            } 
            else {
                cout << query(1, 1, res, x) << "\n";
            }
        }
    }

    return 0;
}
```

---

### 题解 4：题解：AT_abc287_g [ABC287G] Balance Update Query

- 作者：xpg007（UID 1024680）
- 发布时间：2026-07-17 07:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r2vppw6f

## 题目概括：

[AT_abc287_g [ABC287G] Balance Update Query](https://www.luogu.com.cn/problem/AT_abc287_g)

有 $N$ 种卡牌，维护其数量与分数，要求可以进行单种类的数量修改和分数修改，查询时对于 $x$， 选出 $x$ 张牌使得它们的分数之和最大，若无法选出则输出 `-1`。

## 思路分析：

1. 很显然肯定是要优先选择分数大的牌，所以一定是一个贪心。

2. 考虑卡牌的种类很好维护，甚至并不需要维护因为我们不关心选的都是哪些种类的牌，我们只关心他们的分数，所以很自然的，我们肯定要维护分数。

3. 这里需要支持单张的张数修改和分数修改以及区间查询，很显然是一个线段树，又因为之前我们分析过是一个贪心，所以一定是从大到小贪，再结合维护分数，很容易想到权值线段树，也叫值域线段树。

4. 那具体我们要维护什么呢，显然权值线段树保证了良好的顺序，所以我们直接在它的上面二分就好了，我们需要维护的信息是什么呢？不妨维护每种分数的卡牌有多少张，以及每种分数的卡牌目前的总分数便于求值。

5. 对于卡牌数量的修改，直接在线段树对应分数上修改即可，对于卡牌分数的修改，我们可以先清除原来卡牌分数上这种卡牌的贡献，然后再在新的分数位置添加这种卡牌的贡献。

6. 在区间查询时，我们只需要简单二分，注意权值线段树的右子树一定比左子树更优所以如果选择张数 $x$ 小于等于右子树大小，那么一定贪心去选右子树，否则全选右子树剩下的再去选左子树，注意处理整棵树都被选和叶子节点的处理。

7. 无解的判定很简单，只要卡牌张数之和小于需要选的卡牌数量 $x$，那么就输出 `-1`。

8. 最后注意要离散化，而且要把之后修改的分数也一起离散化掉。

## 具体实现流程：

1. 一些变量，`node` 存初始状态，`command` 存后面的操作，`node2` 是权值线段树。
```cpp
struct node{
	int a, b;
}a[200001];
struct command{
	int op, x, y;
}b[200001];
struct node2{
	int l, r, cnt, v;
}tree[1600001];
int t[400001], pos;
```

2. 建立离散化之后需要的从编号映射到具体数值的映射。
```cpp
int find(int x){
	return lower_bound(t + 1, t + pos + 1, x) - t;
}
```

3. 权值线段树的维护
```cpp
void push_up(int p){
	tree[p].cnt = tree[lc].cnt + tree[rc].cnt;
	tree[p].v = tree[lc].v + tree[rc].v;
}
void build(int l, int r, int p){
	tree[p].l = l;
	tree[p].r = r;
	if (l == r)
		return;
	int mid = (l + r) / 2;
	build(l, mid, lc);
	build(mid + 1, r, rc);
	push_up(p);
}
void update(int l, int r, int p, int x, int del, int sco){
	if (l == r){
		tree[p].cnt += del;
		tree[p].v += del * sco;
		return;
	}
	int mid = (l + r) / 2;
	if (x <= mid)
		update(l, mid, lc, x, del, sco);
	else
		update(mid + 1, r, rc, x, del, sco);
	push_up(p);
}
int query(int l, int r, int p, int x){
	if (tree[p].cnt <= x)
		return tree[p].v;
	if (l == r)
		return x * t[l];
	int mid = (l + r) / 2;
	if (tree[rc].cnt >= x)
		return query(mid + 1, r, rc, x);
	else
		return tree[rc].v + query(l, mid, lc, x - tree[rc].cnt);
}
```

4. 读入数据。
```cpp
int n, q, id = 0;
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> a[i].a >> a[i].b;
		t[++id] = a[i].a;
	}
	cin >> q;
	for (int i = 1; i <= q; i++) {
		cin >> b[i].op;
		if (b[i].op == 1 || b[i].op == 2) {
			cin >> b[i].x >> b[i].y;
			if (b[i].op == 1)
				t[++id] = b[i].y;
		}
		else
			cin >> b[i].x;
	}
```

5. 离散化，这里我选择了手写。
```cpp
sort(t + 1, t + id + 1);
	for (int i = 1; i <= id; i++)
		if (pos == 0 || t[i] != t[pos])
			t[++pos] = t[i];
```

6. 建树，插入初始状态。
```cpp
build(1, pos, 1);
    for (int i = 1; i <= n; i++)
        update(1, pos, 1, find(a[i].a), a[i].b, a[i].a);
```

7. 处理操作，上面已经说了。
```cpp
for (int i = 1; i <= q; i++){
		if (b[i].op == 1) {
			update(1, pos, 1, find(a[b[i].x].a), -a[b[i].x].b, a[b[i].x].a);
            update(1, pos, 1, find(b[i].y), a[b[i].x].b, b[i].y);
			a[b[i].x].a = b[i].y;
		}
		else if (b[i].op == 2) {
			update(1, pos, 1, find(a[b[i].x].a), b[i].y - a[b[i].x].b, a[b[i].x].a);
			a[b[i].x].b = b[i].y;
		}
		else
			if (b[i].x > tree[1].cnt)
				cout << -1 << '\n';
			else
				cout << query(1, pos, 1, b[i].x) << '\n';
	}
```

## 完整代码：
```cpp
#include <bits/stdc++.h>
#define int long long
#define lc p*2
#define rc p*2+1
using namespace std;
struct node{
	int a, b;
}a[200001];
struct command{
	int op, x, y;
}b[200001];
struct node2{
	int l, r, cnt, v;
}tree[1600001];
int t[400001], pos;
int find(int x){
	return lower_bound(t + 1, t + pos + 1, x) - t;
}
void push_up(int p){
	tree[p].cnt = tree[lc].cnt + tree[rc].cnt;
	tree[p].v = tree[lc].v + tree[rc].v;
}
void build(int l, int r, int p){
	tree[p].l = l;
	tree[p].r = r;
	if (l == r)
		return;
	int mid = (l + r) / 2;
	build(l, mid, lc);
	build(mid + 1, r, rc);
	push_up(p);
}
void update(int l, int r, int p, int x, int del, int sco){
	if (l == r){
		tree[p].cnt += del;
		tree[p].v += del * sco;
		return;
	}
	int mid = (l + r) / 2;
	if (x <= mid)
		update(l, mid, lc, x, del, sco);
	else
		update(mid + 1, r, rc, x, del, sco);
	push_up(p);
}
int query(int l, int r, int p, int x){
	if (tree[p].cnt <= x)
		return tree[p].v;
	if (l == r)
		return x * t[l];
	int mid = (l + r) / 2;
	if (tree[rc].cnt >= x)
		return query(mid + 1, r, rc, x);
	else
		return tree[rc].v + query(l, mid, lc, x - tree[rc].cnt);
}
signed main(){
	int n, q, id = 0;
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> a[i].a >> a[i].b;
		t[++id] = a[i].a;
	}
	cin >> q;
	for (int i = 1; i <= q; i++) {
		cin >> b[i].op;
		if (b[i].op == 1 || b[i].op == 2) {
			cin >> b[i].x >> b[i].y;
			if (b[i].op == 1)
				t[++id] = b[i].y;
		}
		else
			cin >> b[i].x;
	}
	sort(t + 1, t + id + 1);
	for (int i = 1; i <= id; i++)
		if (pos == 0 || t[i] != t[pos])
			t[++pos] = t[i];
	build(1, pos, 1);
    for (int i = 1; i <= n; i++)
        update(1, pos, 1, find(a[i].a), a[i].b, a[i].a);
	for (int i = 1; i <= q; i++){
		if (b[i].op == 1) {
			update(1, pos, 1, find(a[b[i].x].a), -a[b[i].x].b, a[b[i].x].a);
            update(1, pos, 1, find(b[i].y), a[b[i].x].b, b[i].y);
			a[b[i].x].a = b[i].y;
		}
		else if (b[i].op == 2) {
			update(1, pos, 1, find(a[b[i].x].a), b[i].y - a[b[i].x].b, a[b[i].x].a);
			a[b[i].x].b = b[i].y;
		}
		else
			if (b[i].x > tree[1].cnt)
				cout << -1 << '\n';
			else
				cout << query(1, pos, 1, b[i].x) << '\n';
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc287_g [ABC287G] Balance Update Query

- 作者：fan_xiaoyi（UID 1495223）
- 发布时间：2026-07-15 11:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rgzudc83

# AT_abc287_g [ABC287G] Balance Update Query
## 思路
这个修改和查询一眼数据结构。  
首先观察题面，发现 $x$，也就是卡牌的位置是不重要的，作为下标没有任何意义。  
而卡牌张数会重复，所以考虑将卡牌面值作为下标建线段树。  
然后这个值域比较大，考虑离线下来离散化。  
思考如何进行三种操作：
+ 操作一：记录原来的面值以及要改成的面值，原来面值减去这种卡牌的张数，现在面值加上这种卡牌的张数。
+ 操作二：记录原来的张数和要改成的张数，这种卡牌的面值加上两者的差即可。
+ 操作三：放下面讲。

卡牌肯定尽量选面值大的，且面值非负所以一定将可选的全部选完。  
在能选的基础上能选的越多总和越大，具有单调性考虑二分。  
找到最大的一个值，使得选完这个值之后超出能选的张数，选卡牌直到这个值的上一个值，然后再将剩余的全选这个值即可。  
输出 -1 的情况就是所有卡牌都不够选了，单独拿一个变量维护总卡牌数即可。    
三种操作的时间复杂度分别是 $O(\log n),O(\log n),O(\log n\log V)$，其中 $V$ 代表值域，可以通过。
## 代码
```cpp
#include<bits/stdc++.h>
#define fir first
#define sec second
#define int long long
#define pii pair<int,int>
#define double long double
#define tomin(a,b) a=min(a,b)
#define tomax(a,b) a=max(a,b)
#define fep(i,s,e) for(int i=s;i<e;i++)
#define pef(i,s,e) for(int i=s;i>e;i--)
#define rep(i,s,e) for(int i=s;i<=e;i++)
#define per(i,s,e) for(int i=s;i>=e;i--)
namespace FastIO{
	template<typename T>inline void read(T &x){
		x=0;int f=1;char c=getchar();
		for(;!isdigit(c);c=getchar())if(c=='-')f=-1;
		for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);x*=f;
	}
	inline void read(char &c){
        c=getchar();
        while(isspace(c))c=getchar();
    }
    inline void read(std::string &s){
        s.clear();char c=getchar();
		for(;isspace(c);c=getchar());
		for(;!isspace(c)&&c!=EOF;c=getchar())s+=c;
    }
	template<typename T,typename...Args>
    void read(T &x,Args&...args){
        read(x);read(args...);
    }
	template<typename T>void print(T x){
		if(x<0)x=-x,putchar('-');
		if(x>9)print(x/10);
		putchar((x%10)^48);
	}
	inline void print(char c){
		putchar(c);
	}
	inline void print(std::string s){
		fep(i,0,s.size())putchar(s[i]);
	}
	inline void print(const char*s){
    	while(*s)putchar(*s++);
	}
	template<typename T,typename...Args>
    void print(const T &x,const Args&...args){
        print(x);print(args...);
    }
}
using namespace std;
using namespace FastIO;
const int N=2e5+47;
int n,q,a[N],b[N],t[N],x[N],y[N];
vector<int>v;
unordered_map<int,int>mp;
int pm[N*2],cnt[N*2];
struct segment_tree{
	int c[N*8],V[N*8];
	void push_up(int p){
		c[p]=c[p*2]+c[p*2+1];
		V[p]=V[p*2]+V[p*2+1];
	}
	void build(int s,int t,int p){
		if(s==t){
			c[p]=cnt[s];
			V[p]=pm[s]*c[p];
			return;
		}
		int mid=(s+t)/2;
		build(s,mid,p*2);
		build(mid+1,t,p*2+1);
		push_up(p);
	}
	void update(int x,int k,int s,int t,int p){
		if(s==t){
			c[p]+=k;
			V[p]+=k*pm[x];
			return;
		}
		int mid=(s+t)/2;
		if(x<=mid)update(x,k,s,mid,p*2);
		if(mid<x)update(x,k,mid+1,t,p*2+1);
		push_up(p);
	}
	pii getsum(int l,int r,int s,int t,int p){
		if(l<=s&&t<=r)return {c[p],V[p]};
		int mid=(s+t)/2;
		pii res={0,0};
		if(l<=mid){
			pii lres=getsum(l,r,s,mid,p*2);
			res.fir+=lres.fir;res.sec+=lres.sec;
		}
		if(mid<r){
			pii rres=getsum(l,r,mid+1,t,p*2+1);
			res.fir+=rres.fir;res.sec+=rres.sec;
		}
		return res;
	}
}G;
signed main(){
	read(n);
	rep(i,1,n){
		read(a[i],b[i]);
		v.push_back(a[i]);
	}
	read(q);
	rep(i,1,q){
		read(t[i]);
		if(t[i]==1){
			read(x[i],y[i]);
			v.push_back(y[i]);
		}
		if(t[i]==2){
			read(x[i],y[i]);
		}
		if(t[i]==3){
			read(x[i]);
		}
	}
	sort(v.begin(),v.end());
	int tot=0;
	fep(i,0,v.size()){
		if(i!=0&&v[i]==v[i-1])continue;
		mp[v[i]]=++tot;pm[tot]=v[i];
	}
	int now=0;
	rep(i,1,n){
		cnt[mp[a[i]]]+=b[i];
		now+=b[i];
	}
	G.build(1,tot,1);
	rep(i,1,q){
		if(t[i]==1){
			int las=a[x[i]],cur=y[i];a[x[i]]=y[i];
			G.update(mp[las],-b[x[i]],1,tot,1);
			G.update(mp[cur],b[x[i]],1,tot,1);
		}
		if(t[i]==2){
			int las=b[x[i]],cur=y[i];b[x[i]]=y[i];
			G.update(mp[a[x[i]]],cur-las,1,tot,1);
			now+=cur-las;
		}
		if(t[i]==3){
			if(now<x[i]){puts("-1");continue;}
			int l=1,r=tot,ans=0,L=0,cnt=0;
			while(l<=r){
				int mid=(l+r)/2;
				pii res=G.getsum(mid,tot,1,tot,1);
				if(res.fir>x[i]){
					l=mid+1;L=mid;
				}
				else r=mid-1;
			}
			pii res=G.getsum(L+1,tot,1,tot,1);
			ans=res.sec;cnt=res.fir;
			if(cnt<x[i]){
				ans+=pm[L]*(x[i]-cnt);
			}
			print(ans,'\n');
		}
	}
}
```

---

### 题解 6：Balance Update Query

- 作者：Svemit（UID 503792）
- 发布时间：2024-02-28 13:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/agmq3zt9

[更好的阅读体验](https://www.cnblogs.com/Svemit/p/18044955)

[link](https://atcoder.jp/contests/abc287/tasks/abc287_g)

省选前写点简单题攒 rp。

显然每次选择，我们应该将所有物品从大到小排序，每次选择最大的 $x$ 个。

也就是每次要求前 $x$ 大的数的和，随手写个平衡树可以做到这一操作，但是我不会，这里选择权值线段树来存贮每个数的个数，用线段树上二分解决前 $x$ 大的数的和。

注意离散化和数组大小。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 4e5 + 5;

int n, q;
int a[N], b[N];
struct oper {
	int op, x, y;
} Q[N];
vector<int> nums;

struct SegT {
	int l, r, siz;
	ll sum;
	#define l(x) tr[x].l
	#define r(x) tr[x].r
	#define siz(x) tr[x].siz
	#define sum(x) tr[x].sum 
} tr[N << 2];

void build(int l, int r, int x) {
	tr[x] = {l, r};
	if (l == r) {
		return;
	}
	int mid = (l + r) / 2;
	build(l, mid, x * 2), build(mid + 1, r, x * 2 + 1);
}

void pushup(int x) {
	siz(x) = siz(x * 2) + siz(x * 2 + 1);
	sum(x) = sum(x * 2) + sum(x * 2 + 1);
}

void update(int x, int p, int v) {
	if (l(x) == r(x)) {
		siz(x) += v;
		sum(x) += 1ll * nums[p - 1] * v;
		return;
	}
	int mid = (l(x) + r(x)) / 2;
	if (p <= mid) update(x * 2, p, v);
	else update(x * 2 + 1, p, v);
	pushup(x);
}

ll query(int x, int k) {
	if (!k) return 0;
	if (l(x) == r(x)) {
		return 1ll * k * nums[l(x) - 1];
	}
	int mid = (l(x) + r(x)) / 2;
	if (siz(x * 2 + 1) >= k) return query(x * 2 + 1, k);
	else return sum(x * 2 + 1) + query(x * 2, k - siz(x * 2 + 1));
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    cin >> n;
    for (int i = 1; i <= n; i ++) {
    	cin >> a[i] >> b[i];
    	nums.push_back(a[i]);
    }
    cin >> q;
    for (int i = 1; i <= q; i ++) {
    	int op, x, y = 0;
    	cin >> op >> x;
    	if (op == 1) {
    		cin >> y;
    		nums.push_back(y);
    	}
    	else if (op == 2) {
    		cin >> y;
    	}
    	Q[i] = (oper){op, x, y};
    }

    sort(nums.begin(), nums.end());
    nums.erase(unique(nums.begin(), nums.end()), nums.end());

    build(1, (int)nums.size(), 1);

    for (int i = 1; i <= n; i ++) {
    	a[i] = lower_bound(nums.begin(), nums.end(), a[i]) - nums.begin() + 1;
    	update(1, a[i], b[i]);
    }
    for (int i = 1; i <= q; i ++) {
    	int op = Q[i].op, x = Q[i].x, y = Q[i].y;
    	if (op == 1) {
    		y = lower_bound(nums.begin(), nums.end(), y) - nums.begin() + 1;
    		update(1, a[x], -b[x]);
    		a[x] = y;
    		update(1, a[x], b[x]);
    	}
    	else if (op == 2) {
    		update(1, a[x], y - b[x]);
    		b[x] = y;
    	}
    	else {
    		if (siz(1) < x) {
    			cout << -1 << '\n';
    		}
    		else {
    			cout << query(1, x) << '\n';
    		}
    	}
    }
    return 0;
}
```

---

### 题解 7：ABC287G 题解

- 作者：xzy090626（UID 562119）
- 发布时间：2024-02-21 12:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3dette9r

来点高复杂度低常数做法。

可以将所有的价值（包括 $A_i$ 和询问中的修改）离散化一下，这一步是 $(n+q)\log (n+q)$ 的。同时要记录离散化后的值所对应的原值。

接着我们考虑如何动态维护。看到单点修改想到树状数组（其实平衡树也可以嘿嘿），我们可以在树状数组上以离散化后的价值为下标、以数量为存储的值来维护。对于前两种操作，我们只需要 $O(\log (n+q))$ 维护一下就行了。

对于第三种操作，考虑树状数组上二分。从后往前走，看什么时候从最大值到当前二分值的区间内的数量 $\ge x$。然后再减掉多余的部分。这一步是 $O(\log^2 (n+q))$ 的。

注意到一个小问题，就是给定的 $A_i$ 有可能为 $0$，树状数组按照正常的存法会出错。我们可以考虑将每个价值都加一，最后输出的时候将答案减去 $x$，就没有问题了。

时间复杂度：$O((n+q)\log^2(n+q))$。常数很小，只跑了 160 毫秒，不比平衡树和线段树慢。

```cpp
#include<bits/stdc++.h>
#define int long long
#define pii pair<int,int>
#define x first
#define y second
using namespace std;
const int N = 5e5 + 7;
int n,q;
pii s[N];
int c[N];
int lowbit(int x){return x&(-x);}
void add(int x,int y){
	for(;x<N;x+=lowbit(x)) c[x] += y;
}
int ask(int x){
	int res = 0;
	for(;x;x-=lowbit(x)) res += c[x];
	return res;
}
int qry(int l,int r){
	return ask(r) - ask(l-1);
}
int ft[N];
struct query{
	int op;
	int x,y;
}Q[N];
vector<int>vec;
int cc[N];
void add1(int x,int y){
	for(;x<N;x+=lowbit(x)) cc[x] += y;
}
int ask1(int x){
	int res = 0;
	for(;x;x-=lowbit(x)) res += cc[x];
	return res;
}
int qry1(int l,int r){
	return ask1(r) - ask1(l-1);
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(nullptr);
	cout.tie(nullptr);
	cin>>n;
	for(int i=1;i<=n;++i){
		cin>>s[i].x>>s[i].y;
		s[i].x++;
		vec.push_back(s[i].x);
	}
	cin>>q;
	for(int i=1;i<=q;++i){
		cin>>Q[i].op>>Q[i].x;
		if(Q[i].op!=3) cin>>Q[i].y;
		if(Q[i].op==1) Q[i].y++,vec.push_back(Q[i].y);
	}
	sort(vec.begin(),vec.end());
	auto rr = unique(vec.begin(),vec.end());
	for(int i=1;i<=n;++i){
		int tmp = lower_bound(vec.begin(),rr,s[i].x) - vec.begin() + 1;
		ft[tmp] = s[i].x;
		s[i].x = tmp;
		add(s[i].x,s[i].y);
		add1(s[i].x,ft[s[i].x]*s[i].y);
	}
	for(int i=1;i<=q;++i){
		if(Q[i].op==1){
			int tmp = lower_bound(vec.begin(),rr,Q[i].y) - vec.begin() + 1;
			ft[tmp] = Q[i].y;
			Q[i].y = tmp;
		}
	}
	for(int i=1;i<=q;++i){
		int x;
		if(Q[i].op==1){
			x = s[Q[i].x].x;
			int tt = s[Q[i].x].y;//num of Q[i].x
			add(x,-tt);add(Q[i].y,tt);
			add1(x,-tt*ft[x]);
			add1(Q[i].y,ft[Q[i].y]*tt);
			s[Q[i].x].x = Q[i].y;
		}
		else if(Q[i].op==2){
			x = s[Q[i].x].x;
			int tt = s[Q[i].x].y;
			add(x,Q[i].y-tt);
			add1(x,ft[x]*(Q[i].y-tt));
			s[Q[i].x].y = Q[i].y;
		}
		else{
			x = Q[i].x;
			//cerr<<qry(1,N-5)<<'\n';
			int l = 1,r = N - 5,cur = -1;
			while(l<=r){
				int mid = (l+r)/2;
				if(qry(mid,N-5)>=x) cur = mid,l = mid + 1;
				else r = mid - 1;
			}
			if(cur==-1) cout<<-1<<'\n';
			else{
				int ans = qry1(cur,N-5);
				int tmp = qry(cur,N-5);
				ans -= (tmp-x) * ft[cur];
				cout<<ans-x<<'\n';
			}
		}
	}
	return 0;
}
```
代码不太好看。

---

### 题解 8：[ABC287G] Balance Update Query 题解

- 作者：yqr123YQR（UID 554886）
- 发布时间：2023-12-09 16:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/x6842zn8

### 题意
维护一个序列，从大到小排序，支持每次删除任意个相同的数及查询前 $k$ 个的和。

### 思路
一眼平衡树。~~为什么会有人写分块或线段树上二分？~~

### 实现
**显然**采用 `FHQ-Treap` 实现。~~赛时用美丽的 `Splay` 你会喜获 $18$ 个 `TLE`……~~

关于“按排名分裂”，需要对模板稍加调整，细节见代码。

### 代码
```cpp
#include<stdio.h>
#include<random>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
const int maxn = 200000, bufsize = 220005;
char gtchar()
{
	static char buf[bufsize], *p1 = buf, *p2 = buf;
	return p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, bufsize, stdin)) == buf? EOF: *p1++;
}
int read()
{
	int ret = 0;
	char ch = gtchar();
	while(ch < '0' || ch > '9') ch = gtchar();
	while(ch >= '0' && ch <= '9') ret = (ret << 3) + (ret << 1) + (ch ^ 48), ch = gtchar();
	return ret;
}
mt19937 rnd(rand());
struct fhq_treap
{
	struct node
	{
		int l, r, cnt, size, pri;
		ll sum, value;
	}tr[maxn + 1 << 1];
	int root, size;
	#define l(k) tr[k].l
	#define r(k) tr[k].r
	#define c(k) tr[k].cnt
	#define s(k) tr[k].size
	#define p(k) tr[k].pri
	#define sum(k) tr[k].sum
	#define v(k) tr[k].value
	void pushup(int k)
	{
		sum(k) = sum(l(k)) + sum(r(k)) + v(k) * c(k);
		s(k) = s(l(k)) + s(r(k)) + c(k);
	}
	void split_value(int k, int value, int &l, int &r)
	{
		if(!k) return l = r = 0, void();
		if(v(k) <= value) l = k, split_value(r(k), value, r(k), r);
		else r = k, split_value(l(k), value, l, l(k));
		pushup(k);
	}
	void split_rank(int k, int rank, int &l, int &r)//这里我们指定 l 的子树大小刚好大于等于 rank。
	{
		if(!k) return l = r = 0, void();
		if(rank <= 0) return l = 0, r = k, void();//因为 rank < 0 只可能在 k 为右儿子时成立，此时相当于分裂出的左子树大小已经大于 rank 了，不用再补充，当前子树要全部归到右子树。
		if(rank <= s(l(k))) r = k, split_rank(l(k), rank, l, l(k));
		else l = k, split_rank(r(k), rank - s(l(k)) - c(k), r(k), r);
		pushup(k);
	}
	int merge(int a, int b)
	{
		if(!a || !b) return a + b;
		int ret;
		if(p(a) <= p(b)) ret = a, r(a) = merge(r(a), b);
		else ret = b, l(b) = merge(a, l(b));
		pushup(ret);
		return ret;
	}
	void insert(int value, int cnt)
	{
		if(!cnt) return;
		int l, r, mid;
		split_value(root, value, l, r), split_value(l, value - 1, l, mid);
		if(mid) c(mid) += cnt;
		else mid = ++size, c(mid) = cnt, v(mid) = value, p(mid) = rnd();
		pushup(mid);
		root = merge(merge(l, mid), r);
	}
	void del(int value, int cnt)
	{
		if(!cnt) return;
		int l, r, mid;
		split_value(root, value, l, r), split_value(l, value - 1, l, mid);
		if(c(mid) > cnt) c(mid) -= cnt, pushup(mid);
		else mid = 0;
		root = merge(merge(l, mid), r);
	}
	int qmax(int k)
	{
		while(r(k)) k = r(k);
		return v(k);
	}
	ll query(int rank)
	{
		if(rank > s(root)) return 1;
		int l, r;
		split_rank(root, rank, l, r);
		ll ret = sum(l) - (ll) (s(l) - rank) * qmax(l);//此处因为已经取负了，所以要剔除的应该是最大的（对应原本最小的）。
		root = merge(l, r);
		return ret;
	}
	#undef l
	#undef r
	#undef c
	#undef s
	#undef p
	#undef sum
	#undef v
}treap;
int n, q, a[maxn + 5], b[maxn + 5];
int main()
{
	n = read();
	for(int i = 1; i <= n; i++) a[i] = read(), b[i] = read(), treap.insert(-a[i], b[i]);//因为 FHQ-Treap 原本的中序遍历是从小到大，所以要取负。
	q = read();
	for(int i = 1, op, x, y; i <= q; i++)
	{
		op = read(), x = read();
		if(op != 3) y = read();
		if(op == 1) treap.del(-a[x], b[x]), treap.insert(-(a[x] = y), b[x]);
		else if(op == 2) treap.del(-a[x], b[x]), treap.insert(-a[x], b[x] = y);
		else printf("%lld\n", -treap.query(x));
	}
	return 0;
}
```

---

### 题解 9：ABC287G 题解

- 作者：Yealin（UID 706523）
- 发布时间：2023-12-09 12:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yfpwybop

## Solution 

~~考场少写一个加号痛失 AC。~~

首先不难想到值域分块：将询问和 $a$ 数组离线下来进行离散化，然后进行分块，对于每一块维护 $sum$ 表示这一块的和，$cnt$ 表示这个块的数字个数。对于 $1$ 操作和 $2$ 操作，单点修改即可。对于 $3$ 操作，倒着遍历每一个即可。

注意值有可能相同，时间复杂度为 $O(n\sqrt n)$。

```cpp
#include<bits/stdc++.h> 
#define int long long 
#define x first 
#define y second 
#define debug() puts("-----") 
using namespace std; 
typedef pair<int,int> pii; 
const int N=4e5+10,M=N<<1;  
int n,m; 
pii a[N]; 
int L[M],R[M]; 
int b[M],num=0; 
int id[M],len=0;
int tot[M],val[M]; 
int cnt[M],sum[M]; 
struct Master{ 
	int opt,x,y; 
}q[N]; 
void modify(int x,int k,int w){ 
	cnt[id[k]]+=w; 
	sum[id[k]]+=val[a[x].x]*w; 
	a[x].y+=w; tot[a[x].x]+=w; 
} 
void modify_w(int x,int k,int w){ 
	int id1=id[k],id2=id[w]; 
	sum[id1]-=val[k]*a[x].y,cnt[id1]-=a[x].y; 
	sum[id2]+=val[w]*a[x].y,cnt[id2]+=a[x].y; 
//	cout<<id1<<" "<<id2<<endl; 
	tot[k]-=a[x].y; a[x].x=w; tot[w]+=a[x].y; 
} 
int query(int x){ 
	int ans=0; 
	for(int i=id[num];i>=1;i--){ 
		if(x>=cnt[i]) x-=cnt[i],ans+=sum[i]; 
		else{ 
			int l=L[i],r=R[i]; 
			for(int j=r;j>=l;j--){ 
//				cout<<val[j]<<" "<<tot[j]<<endl; 
				if(x>=tot[j]) x-=tot[j],ans+=val[j]*tot[j]; 
				else{ ans+=x*val[j],x=0; break; } 
			} break; 
		} 
	} if(x>0) ans=-1; return ans; 
} 
signed main(){ 
	scanf("%lld",&n); memset(L,0x3f,sizeof L); 
	for(int i=1;i<=n;i++) scanf("%lld%lld",&a[i].x,&a[i].y),b[++num]=a[i].x; 
	scanf("%lld",&m); for(int i=1;i<=m;i++){ 
		scanf("%lld%lld",&q[i].opt,&q[i].x); 
		if(q[i].opt!=3) scanf("%lld",&q[i].y); 
		if(q[i].opt==1) b[++num]=q[i].y; 
	} sort(b+1,b+num+1); num=unique(b+1,b+num+1)-b-1; len=sqrt(num); 
	for(int i=1;i<=num;i++) id[i]=(i-1)/len+1,L[id[i]]=min(L[id[i]],i),R[id[i]]=max(R[id[i]],i); 
	for(int i=1,x;i<=m;i++) if(q[i].opt==1) x=q[i].y,q[i].y=lower_bound(b+1,b+num+1,q[i].y)-b,val[q[i].y]=x; 
	for(int i=1,x;i<=n;i++){ 
		x=a[i].x; 
		a[i].x=lower_bound(b+1,b+num+1,a[i].x)-b; 
		tot[a[i].x]+=a[i].y,val[a[i].x]=x; 
		cnt[id[a[i].x]]+=a[i].y; 
		sum[id[a[i].x]]+=val[a[i].x]*a[i].y; 
	} for(int i=1;i<=m;i++){ 
		if(q[i].opt==1) modify_w(q[i].x,a[q[i].x].x,q[i].y); 
		else if(q[i].opt==2) modify(q[i].x,a[q[i].x].x,q[i].y-a[q[i].x].y); 
		else printf("%lld\n",query(q[i].x)); 
	} return 0; 
} /*
5
1 2
1 3 
1 4 
1 5 
1 6 
2
1 1 0
3 6
*/
```

---

### 题解 10：AT_abc287_g

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-07-15 11:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gbhd7kzx

线段树二分板子题。
## 做法
考虑把每个牌的得分离散化后做到线段树上，然后贪心的从后往前选。每次优先考虑选右子树节点。如果右子树不够选，就到右子树去考虑。否则完全选完右子树的所有点后将剩余的选择次数留给左子树去选。

线段树维护一个得分范围内的数量和得分和。

```
info query(int root,int x)
{
    if(tree[root].data.num<=x)return tree[root].data; //当前子树完全够 x，直接全选
    if(tree[root].l==tree[root].r) return {x,x*val[tree[root].l]};//不够但没有子树了，选完 x 个
    if(tree[root*2+1].data.num>=x) return query(root*2+1,x);//右子树不够选（左子树没有选择预算）

    //左子树可以选
    info res=tree[root*2+1].data;//全选完右子树
    res=merge(res,query(root*2,x-tree[root*2+1].data.num));//去左子树选，记得去掉右子树消耗的
    return res;
}
```
## 代码
::::success[Accepted code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=4e5+10;
int n,m,a[N],b[N],T;
unordered_map<int,int>idx;
int val[N];
struct Seg{
	struct info{
		int num,sum;
		void clear()
		{
			num=sum=0; 
		}
	};
	struct S{
		int l,r;
		info data;
	}tree[N*4];
	info merge(info x,info y)
	{
		x.num+=y.num;
		x.sum+=y.sum;
		return x;
	}
	void build(int root,int l,int r)
	{
		tree[root].l=l,tree[root].r=r;
		tree[root].data.clear();
		if(l==r)return;
		int mid=(l+r)/2;
		build(root*2,l,mid);
		build(root*2+1,mid+1,r); 
	}
	void updata(int root,int p,int k)
	{
		if(tree[root].l==tree[root].r)
		{
			tree[root].data.num+=k;
			tree[root].data.sum=tree[root].data.num*val[tree[root].l];
			return ;
		}
		int mid=(tree[root].l+tree[root].r)/2;
		if(p<=mid)updata(root*2,p,k);
		else updata(root*2+1,p,k);
		tree[root].data=merge(tree[root*2].data,tree[root*2+1].data);
	}
	info query(int root,int x)
	{
		if(tree[root].data.num<=x)return tree[root].data; 
		if(tree[root].l==tree[root].r) return {x,x*val[tree[root].l]};
		if(tree[root*2+1].data.num>=x) return query(root*2+1,x);
		info res=tree[root*2+1].data;
		res=merge(res,query(root*2,x-tree[root*2+1].data.num));
		return res;
	}
}A;
int x[N],y[N],op[N];
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n;
    vector<int>xs;
    for(int i=1;i<=n;i++)
    {
    	cin>>a[i]>>b[i];
    	xs.push_back(a[i]);
	}
	cin>>T;
	for(int i=1;i<=T;i++)
	{
		cin>>op[i];
		cin>>x[i];
		if(op[i]==3)continue;
		cin>>y[i];
		if(op[i]==1)
		{
    		xs.push_back(y[i]);
		}
	}
	sort(xs.begin(), xs.end());
	xs.erase(unique(xs.begin(), xs.end()), xs.end());
    for(auto v:xs)
    {
    	idx[v]=++m;
    	val[m]=v;
	}
	A.build(1,1,m);
	for(int i=1;i<=n;i++)
	{
		A.updata(1,idx[a[i]],{b[i]});
	}
	for(int i=1;i<=T;i++)
	{
		if(op[i]==1)
		{
			A.updata(1,idx[a[x[i]]],{-b[x[i]]});
			a[x[i]]=y[i];
			A.updata(1,idx[a[x[i]]],{b[x[i]]});
		}
		else if(op[i]==2)
		{
			A.updata(1,idx[a[x[i]]],{-b[x[i]]});
			b[x[i]]=y[i];
			A.updata(1,idx[a[x[i]]],{b[x[i]]});
		}
		else
		{
			if(A.tree[1].data.num<x[i])cout<<"-1\n";
			else cout<<A.query(1,x[i]).sum<<"\n";
		}
	}
	return 0;
}
```
::::

---

### 题解 11：题解：AT_abc287_g [ABC287G] Balance Update Query

- 作者：dulinfan2023（UID 935574）
- 发布时间：2026-03-26 21:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tolv44tt

## 思路

先离散化卡片的得分和每一个修改的得分。

记录离散化结果为 $x$ 的数为 $q_x$。

操作 $3$ 的询问代表找到分数最大的 $k$ 张卡片的分数之和。

考虑树状数组。

用 $2$ 个树状数组保存得分 $\le x$ 的所有卡片的数量和总和。

先把 $a_i$ 和 $b_i$ 加入树状数组。

$op=1\:\texttt{or}\:2$ 时，修改 $a_i$ 或者 $b_i$，把原先的 $a_i$ 和 $b_i$ 减掉并加上新的 $a_i$ 和 $b_i$。

$op=3$ 时，考虑二分 $x$ 使得得分在 $[q_x,10^9]$ 的数量 $\ge k$ 的 $x$ 的最大的位置，并求出得分在 $[q_x,10^9]$ 的卡片的得分的总和即可，时间复杂度 $O((n+q)\log^2(n+q))$。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef int i32;
#define int long long
#define debug() cout<<"ayccpn"<<'\n'
#define mkp make_pair
#define pb push_back
#define ft first
#define sd second
typedef pair<int,int> pii;
typedef pair<int,pii> piii;
int n,Q,a[200005],b[200005],c[400005],lsh,k,o[400005];
map<int,int> mp;
struct Fenwick{
	int tree[400005];
	int l(int u){ return u&-u; }
	void add(int pos,int x){ while(pos<=4e5)tree[pos]+=x,pos+=l(pos); }
	int query(int pos){
		int res=0;
		while(pos)res+=tree[pos],pos-=l(pos);
		return res;
	}
}bit,bit2;
struct query{
	int op,x,y;
}e[200005];
int binary(){
	int l=1,r=4e5,ans=1;
	while(l<=r){
		int mid=l+r>>1;
//		cout<<l<<" "<<r<<" "<<mid-1<<" "<<bit.query(mid-1)<<" "<<4e5<<" "<<bit.query(4e5)<<'\n';
		if(bit.query(4e5)-bit.query(mid-1)>=k)ans=mid,l=mid+1;
		else r=mid-1;
	}
	return bit2.query(4e5)-bit2.query(ans-1)-o[ans]*((bit.query(4e5)-bit.query(ans-1))-k);
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i]>>b[i],c[i]=a[i];
	lsh=n;
	cin>>Q;
	for(int i=1;i<=Q;i++){
		cin>>e[i].op>>e[i].x;
		if(e[i].op<=2)cin>>e[i].y;
		if(e[i].op==1)c[++lsh]=e[i].y;
	}
	sort(c+1,c+1+lsh);
	c[0]=2e18;
	for(int i=1;i<=lsh;i++){
		mp[c[i]]=mp[c[i-1]]+(c[i]!=c[i-1]),o[mp[c[i]]]=c[i];
//		cout<<c[i]<<" "<<mp[c[i]]<<'\n';
	}
	for(int i=1;i<=n;i++)bit.add(mp[a[i]],b[i]),bit2.add(mp[a[i]],a[i]*b[i]);//,cout<<"1 "<<mp[a[i]]<<" "<<b[i]<<'\n',cout<<"2 "<<mp[a[i]]<<" "<<a[i]*b[i]<<'\n';
//	for(int i=1;i<=10;i++)cout<<i<<" "<<bit.query(i)<<" "<<bit2.query(i)<<'\n';
	for(int i=1;i<=Q;i++){
		int pos=e[i].x;
		if(e[i].op==1){
//			cout<<"ayakioi"<<'\n';
			bit.add(mp[a[pos]],-b[pos]),bit2.add(mp[a[pos]],-a[pos]*b[pos]);
			a[pos]=e[i].y;
			bit.add(mp[a[pos]],b[pos]),bit2.add(mp[a[pos]],a[pos]*b[pos]);
		}
		else if(e[i].op==2){
//			cout<<"ljkakioi"<<'\n';
			int nw=b[pos];
			bit.add(mp[a[pos]],-b[pos]),bit2.add(mp[a[pos]],-a[pos]*b[pos]);
			b[pos]=e[i].y;
			bit.add(mp[a[pos]],b[pos]),bit2.add(mp[a[pos]],a[pos]*b[pos]);
		}
		else{
//			cout<<"lflakioi"<<'\n';
			if(bit.query(4e5)<pos){
				cout<<-1<<'\n';
				continue;
			}
			k=pos;
			cout<<binary()<<'\n';
		}
	}
}

```

---

### 题解 12：AT_abc287_g [ABC287G] Balance Update Query 题解

- 作者：harmis_yz（UID 993404）
- 发布时间：2023-12-09 12:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kxkfo2it

## 分析

一眼分块。

用值域分块来维护。先把所有的值离散化，使得至于不大于 $n+q$。统计一下每个值的数量，每个块包含值的数量，每个块的价值和。修改值的时候先把原来值的数量，块包含的数量，块的价值剪掉被修改值的贡献，然后在新的值上面更新。修改数量直接改数量的变化贡献即可。

找前 $x$ 大的值之和从值域上限开始枚举，照常暴力散区间、整块。

复杂度 $O(q \sqrt{V})$。

注：离散化之后注意贡献是离散化之前的值，要还原。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define re register
#define il inline

const int N=2e5+10;
int n,q;
int a[N],b[N];
struct node{
	int op,x,y;
}Q[N];
int cnt[N<<1],sum[N],val[N],len;
int y[N<<1],c[N<<1],idx;

il int get(int x){return (x-1)/len+1;}
il int query(int x){
	int bl=get(1),br=get(idx);
	int ans=0;
	if(bl==br){
		for(re int i=idx;i>=1;--i){
			if(x<=cnt[i]){ans+=x*y[i];return ans;}
			else{ans+=cnt[i]*y[i],x-=cnt[i];}
		}
		if(x==0) return ans;
		return -1;
	}
	for(re int i=idx;i>=(br-1)*len+1;--i){
		if(x<=cnt[i]){ans+=x*y[i];return ans;}
		else{ans+=cnt[i]*y[i],x-=cnt[i];}
	}
	for(re int bk=br-1;bk>=bl+1;--bk){
		if(x<=sum[bk]){
			for(re int i=bk*len;i>=(bk-1)*len+1;--i){
				if(x<=cnt[i]){ans+=x*y[i];return ans;}
				else{ans+=cnt[i]*y[i],x-=cnt[i];}
			}
			return -1;
		}
		else{ans+=val[bk],x-=sum[bk];}
	}
	for(re int i=bl*len;i>=1;--i){
		if(x<=cnt[i]){ans+=x*y[i];return ans;}
		else{ans+=cnt[i]*y[i],x-=cnt[i];}
	}
	if(x==0) return ans;
	return -1;
}
il void read(){
	cin>>n;
	for(re int i=1;i<=n;++i) cin>>a[i]>>b[i],c[++idx]=a[i];
	cin>>q;
	for(re int i=1;i<=q;++i){
		cin>>Q[i].op;
		if(Q[i].op==3) cin>>Q[i].x;
		else cin>>Q[i].x>>Q[i].y;
		if(Q[i].op==1) c[++idx]=Q[i].y;
	}
	sort(c+1,c+idx+1),idx=unique(c+1,c+idx+1)-(c+1);
	for(re int i=1,x;i<=n;++i) x=a[i],a[i]=lower_bound(c+1,c+idx+1,a[i])-c,y[a[i]]=x;
	for(re int i=1;i<=q;++i){
		if(Q[i].op==1){
			int x=Q[i].y;
			Q[i].y=lower_bound(c+1,c+idx+1,Q[i].y)-c;
			y[Q[i].y]=x;
		}
	}
	return ;
}
il void solve(){
	len=sqrt(idx);
	for(re int i=1;i<=n;++i){
		cnt[a[i]]+=b[i];
		sum[get(a[i])]+=b[i];
		val[get(a[i])]+=b[i]*y[a[i]];
	}
	for(re int i=1;i<=q;++i){
		if(Q[i].op==1){
			cnt[a[Q[i].x]]-=b[Q[i].x];
			sum[get(a[Q[i].x])]-=b[Q[i].x];
			val[get(a[Q[i].x])]-=b[Q[i].x]*y[a[Q[i].x]];
			
			a[Q[i].x]=Q[i].y;
			
			cnt[a[Q[i].x]]+=b[Q[i].x];
			sum[get(a[Q[i].x])]+=b[Q[i].x];
			val[get(a[Q[i].x])]+=b[Q[i].x]*y[a[Q[i].x]];			
		}
		else if(Q[i].op==2){
			cnt[a[Q[i].x]]+=(Q[i].y-b[Q[i].x]);
			sum[get(a[Q[i].x])]+=(Q[i].y-b[Q[i].x]);
			val[get(a[Q[i].x])]+=(Q[i].y-b[Q[i].x])*y[a[Q[i].x]];
			
			b[Q[i].x]=Q[i].y;
		}
		else if(Q[i].op==3){
			cout<<query(Q[i].x)<<"\n";
		}
	}
	return ;
}

signed main(){
	read(),solve();
	return 0;
}
```

---

