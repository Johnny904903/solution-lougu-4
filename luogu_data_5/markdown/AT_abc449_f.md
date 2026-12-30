# AT_abc449_f [ABC449F] Grid Clipping

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 离散化, 扫描线
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc449_f

## 题目描述

有一个包含 $H$ 行 $W$ 列的网格。第 $r$ 行从上往下数，第 $c$ 列从左往右数，称为单元格 $(r,c)$。每个单元格被涂成黑色或白色：对于 $k=1,2,\ldots,N$，单元格 $(R_k,C_k)$ 是黑色，其余 $HW-N$ 个单元格均为白色。

请你计算，这个网格中有多少个 $h$ 行 $w$ 列的矩形区域，使得该区域内所有单元格都是白色。

更严格地说，求满足以下所有条件的整数对 $(r_0,c_0)$ 的数量：

- $1 \le r_0 \le H-h+1$
- $1 \le c_0 \le W-w+1$
- 对于所有满足 $0 \le i < h,\ 0 \le j < w$ 的整数对 $(i,j)$，单元格 $(r_0+i, c_0+j)$ 都是白色。

## 输入格式

输入从标准输入读入，格式如下：

> $H$ $W$ $h$ $w$ $N$ $R_1$ $C_1$ $R_2$ $C_2$ $\vdots$ $R_N$ $C_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3 4 2 2 3
1 3
2 4
3 1
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4 4 3 2 2
2 2
3 4
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
449 449 3 14 0
```

### 样例输出 #3

```text
194892
```

### 样例输入 #4

```text
31 9 5 7 10
14 8
8 4
18 8
12 1
8 5
9 6
18 1
14 7
5 6
26 7
```

### 样例输出 #4

```text
12
```

## 提示

### 样例解释 1

下图中红色框出的两个矩形区域都满足要求。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc449_f/539ee889081b32d027fa0f3cdee1dd65993e0db4e18edb5b348a9d4781fce167.png)

### 样例解释 2

没有任何矩形区域满足所有条件。

### 数据范围

- $1 \le h \le H \le 10^9$
- $1 \le w \le W \le 10^9$
- $0 \le N \le 2 \times 10^5$
- $1 \le R_k \le H$
- $1 \le C_k \le W$
- $(R_{k_1}, C_{k_1}) \neq (R_{k_2}, C_{k_2})\ (k_1 \neq k_2)$
- 所有输入值都是整数。

由 ChatGPT 5 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：Jason20090916（UID 702147）
- 发布时间：2026-03-20 18:04
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qa2b195d

# 前置知识
[扫描线求面积并](https://www.luogu.com.cn/problem/P5490)
# 题意
给定一个 $H$ 行 $W$ 列的网格，将其中 $k$ 个点 $(R_k, C_k)$ 染成黑色，网格其余点为白色。问**恰好**高 $h$ 行 $w$ 列的矩形区域中，满足区域内只有白色点的矩形的个数。
# 思路
考虑数高 $h$ 行 $w$ 列的矩形的左上角的点的数量。  
所有可能左上角的数量 $total = (H − h + 1) (W − w + 1)$。  
如果一个点 $(r, c)$ 是黑色，那么 $x \in [r - h + 1, r]$ 且 $y \in [c - w + 1, c]$ 的点 $(x, y)$ 都不能用作左上角的点。  
所以对于每个点 $(r, c)$，建一个以 $(r - h + 1, c - w + 1)$ 为左上角，$(r, c)$ 为右下角的矩形（且注意矩形不能超过该网格）。  
令 $S$ 为新建的矩形的并集面积，答案即 $total - S$。  
并集面积扫描线维护即可。

---

### 题解 2：题解：[ABC449F] Grid Clipping

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-03-14 22:42
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/efruvlfn

按照 [ABC413G](https://www.luogu.com.cn/problem/AT_abc413_g) 的经验，直接往 $10^9$ 上扑肯定会死的很惨。

正难则反。我们要求的其实是**总方案数**减**包含黑格的矩形个数**。

总方案数就是 $(H - h + 1) \times (W - w + 1)$，但包含黑格的矩形个数直接处理会重，总不能容斥吧？

但你会发现，对于一个 $(x, y)$，只要有一个黑格 $(X,Y)$ 满足矩形 $[X - h + 1, X] \times [Y - w + 1, Y]$ 中有它，就会对答案有贡献。

考虑把这些矩形摆到平面上，我们需要查询它们共覆盖了多少个格子。

其实就是[矩形面积并](https://www.luogu.com.cn/problem/P5490)。做完了。

:::success[Code]

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int h, H, w, W, n, m;

// 线段树，略 

int main() {
	scanf("%d%d%d%d%d", &H, &W, &h, &w, &n);
	if (!n) {	// 注意 corner case 
		printf("%lld\n", (H - h + 1) * (W - w + 1LL));
		return 0;
	}
	for (int i = 1, r, c, x1, y1, x2, y2 ; i <= n ; i++) {
		scanf("%d%d", &r, &c);
		x1 = c - w + 1, x2 = c, y1 = r - h + 1, y2 = r;
		x1 = max(x1, 1), y1 = max(y1, 1), x2 = min(x2, W - w + 1) + 1, y2 = min(y2, H - h + 1) + 1;
		// 注意，矩形的边界不能超。+1 / -1 的事取决于你怎么打。
		 
		// 矩形面积并，略
	}
	ll ans = 0; 
	// 矩形面积并，略 
	printf("%lld\n", (H - h + 1) * (W - w + 1LL) - ans);
	return 0;
}
```

:::

---

### 题解 3：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：kaikai_qwq（UID 1106246）
- 发布时间：2026-03-16 18:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ucyf19p8

### 前言

本篇题解顺便纪念一下这个彩笔第一次 ABCDEF & AT 上青。

### 思路

可以发现，对于 $H$ 行 $W$ 列的矩阵，其左上角的前 $H - h + 1$，前 $W - w + 1$ 列的组成的矩阵（以下将这个矩阵称为 $A$），每个点都可以对应一个向右下的 $h$ 行 $w$ 列的矩阵。容易发现，可以用 $A$ 的面积，减去 $A$ 中点对应的矩阵中包含黑点的点个数，即是答案。

对于一个黑点 $(r, c)$，$A$ 中 $r - h + 1\le x\le r, c - w + 1\le y\le c$ 的点 $(x, y)$ 对应的矩阵都含有这个黑点，于是，可以将每个黑点转换成一个矩阵。

那么，这些黑点矩阵的面积并，就是 $A$ 中点对应的矩阵中包含黑点的点个数，用 $A$ 的面积减去即是答案。

矩阵面积并使用扫描线实现。

### 代码

```cpp
//使用线段树实现扫描线
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN = 1e6 + 10;
int qwq[MAXN * 2], n, ans;
int H, W, h, w;
struct node_line {
	int l, r, h;
	int type;
}line[MAXN * 2];
struct node_tree {
	int l, r;
	int sum, len;
}tree[MAXN * 4];
bool cmp(node_line a, node_line b) {
	return a.h < b.h;
}
void build(int u, int l, int r) {
	tree[u].l = l, tree[u].r = r;
	if (l == r) {
        return;
    }
	int mid = (l + r) / 2;
	build(u * 2, l, mid);
	build(u * 2 + 1, mid + 1, r);
}
void pushup(int u) {
	if (tree[u].sum) {
        tree[u].len = qwq[tree[u].r + 1] - qwq[tree[u].l];
    } else {
        tree[u].len = tree[u * 2].len + tree[u * 2 + 1].len;
    }
}
void update(int u, int L, int R, int w) {
	int l = tree[u].l, r = tree[u].r;
	if (qwq[r + 1] <= L || R <= qwq[l]) {
        return;
    }
	if (L <= qwq[l] && qwq[r + 1] <= R) {
		tree[u].sum += w;
		pushup(u);
		return;
	}
	update(u * 2, L, R, w);
	update(u * 2 + 1, L, R, w);
	pushup(u);
}
signed main() {
	cin >> H >> W >> h >> w;
	cin >> n;
	H = H - h + 1;
	W = W - w + 1;//转换为 A 矩阵
	int res = H * W;
	if (!n) {
		cout << res;
		return 0;
	}
	for (int i = 1; i <= n; i++) {
		int r, c;
		cin >> r >> c;
		int x11, x22, y11, y22;
		x11 = max(1ll, r - h + 1);
		x22 = min(r, H);
		y11 = max(1ll, c - w + 1);
		y22 = min(c, W);//黑点矩阵
		x22++, y22++;//加 1 是因为扫描线处理不了宽度为 0 的情况
		qwq[2 * i - 1] = x11, qwq[2 * i] = x22;
		line[2 * i - 1] = {x11, x22, y11, 1};
		line[2 * i] = {x11, x22, y22, -1};
	}
	sort(line + 1, line + 2 * n + 1, cmp);
	sort(qwq + 1, qwq + 2 * n + 1);
	int t0t = unique(qwq + 1, qwq + 2 * n + 1) - qwq - 1;
	build(1, 1, t0t - 1);
	for (int i = 1; i < 2 * n; i++) {
		update(1, line[i].l, line[i].r, line[i].type);
		ans += tree[1].len * (line[i + 1].h - line[i].h);
	}
	cout << res - ans;
	return 0;
}
```

---

### 题解 4：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：ThreePlusSeven（UID 229067）
- 发布时间：2026-03-16 11:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s7cwnnif

题意简述：在一个 $H \times W$ 的白色网格内有 N 个黑点，求有多少个大小为 $h\times w$ 的纯白矩形。

计数问题可以考虑**补集转换**。

全集，即所有 $h\times w$ 大小的矩形，个数为 $(H-h+1) \times (W-w+1)$。

下面考虑计算所有包含黑点的矩形个数。与 [P1502 窗口的星星](https://www.luogu.com.cn/problem/P1502) 类似，考虑每个黑点对答案的**贡献**。一个矩形包含黑点  $ (r, c) $ 当且仅当它的左上角 $ (r_0, c_0) $ 满足：

- $r_0 \le r \le r_0 + h - 1$ $\Rightarrow$ $r_0 \in [r-h+1, r]$
- $c_0 \le c \le c_0 + w - 1$ $\Rightarrow$ $c_0 \in [c-w+1, c]$

考虑到 $r_0$ 和 $c_0$ 在网格上的取值范围边界：$1 \le r_0 \le H-h+1$，$ 1\le c_0 \le W-w+1 $。所以实际区间为：

- $r_0 \in [\max(1, r-h+1), \min(r, H-h+1)]$

- $c_0 \in [\max(1, c-w+1), \min(c, W-w+1)]$

对于每个黑点，所有符合条件的 $(r_0, c_0)$ 构成一个矩形，于是，只需计算所有这些矩形的面积并，即 [P5490 【模板】扫描线 & 矩形面积并](https://www.luogu.com.cn/problem/P5490)。时间复杂度为 $O(N \log N)$，可以通过本题。

注意上述模版题矩形的边界为网格交叉点，此题为网格内部，注意右边界处理。

[赛时AC记录](https://atcoder.jp/contests/abc449/submissions/74117929)。

---

### 题解 5：[ABC449F] Grid Clipping

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-04-08 20:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j1bqucmv

板子题，场切了。

### 思路：

考虑维护 $vis_{i, j}$ 表示以 $(i, j)$ 为右下角的 $h \times w$ 的全白矩形是否存在；刚开始对于 $i < w$ 与 $j < h$ 的部分的 $vis$ 是 $0$，因为其对应的矩形越界了，其它都是 $1$。

考虑加入一个在 $(x, y)$ 的黑点会造成什么影响？显然，在以 $(x, y)$ 为左上角的 $h \times w$ 矩形中的点，其不能作为 $h \times w$ 矩形的右下角了，因为一定会包含 $(x, y)$ 这个黑点。

于是相当于将一个矩形内的值赋值为 $0$，最后询问全局 $1$ 的个数。

容易发现这就是矩形面积并，直接离线下来离散化后线段树维护扫描线即可。

时间复杂度为 $O(n \log n)$ 或者 $O(n \log w)$，我赛时懒得管离散化贡献的细节，直接动态开点的。

### 完整代码：

```cpp
 #include<bits/stdc++.h>
#define mkp(x, y) make_pair(x, y)
#define lowbit(x) x & (-x)
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define ctz(x) __builtin_ctz(x)
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
bool Begin;
const int N = 1e6 + 10;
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
    int lson, rson;
    int tag, mn, cnt;
}X[N << 5];
int n, m, nn, mm, q, x, y, cnt, rt, num;
int dx[N], dy[N], h[N];
vector<pair<int, pair<int, int>>> V[N];
inline int newnode(int l, int r){
    ++num;
    X[num].cnt = r - l + 1;
    X[num].mn = 0;
    return num;
}
inline void pushup(int k, int l, int r){
    int mid = (l + r) >> 1;
    X[k].cnt = 0;
    X[k].mn = min(X[X[k].lson].mn, X[X[k].rson].mn);
    if(X[k].mn == X[X[k].lson].mn)
      X[k].cnt += (X[k].lson ? X[X[k].lson].cnt : mid - l + 1);
    if(X[k].mn == X[X[k].rson].mn)
      X[k].cnt += (X[k].rson ? X[X[k].rson].cnt : r - mid);
    // cerr << "node: " << k << ' ' << l << ' ' << r << ' ' << X[k].mn << ' ' << X[k].cnt << '\n';
    // cerr << "lson: " << X[k].lson << ' ' << X[X[k].lson].mn << '\n';
    // cerr << "rson: " << X[k].rson << ' ' << X[X[k].rson].mn << '\n';
}
inline void add(int k, int v){
    X[k].mn += v;
    X[k].tag += v;
}
inline void push_down(int k, int l, int r){
    int mid = (l + r) >> 1;
    if(X[k].tag){
        if(!X[k].lson)
          X[k].lson = newnode(l, mid);
        if(!X[k].rson)
          X[k].rson = newnode(mid + 1, r);
        add(X[k].lson, X[k].tag);
        add(X[k].rson, X[k].tag);
        X[k].tag = 0;
    }
}
inline void update(int &k, int l, int r, int ql, int qr, int v){
    if(!k)
      k = newnode(l, r);
    if(l == ql && qr == r){
        add(k, v);
        return ;
    }
    push_down(k, l, r);
    int mid = (l + r) >> 1;
    if(qr <= mid)
      update(X[k].lson, l, mid, ql, qr, v);
    else if(ql > mid)
      update(X[k].rson, mid + 1, r, ql, qr, v);
    else{
        update(X[k].lson, l, mid, ql, mid, v);
        update(X[k].rson, mid + 1, r, mid + 1, qr, v);
    }
    pushup(k, l, r);
}
inline pair<int, int> merge(pair<int, int> a, pair<int, int> b){
    pair<int, int> ans(0, 0);
    ans.fi = min(a.fi, b.fi);
    if(ans.fi == a.fi)
      ans.se += a.se;
    if(ans.fi == b.fi)
      ans.se += b.se;
    return ans;
}
inline pair<int, int> query(int k, int l, int r, int ql, int qr){
    if(!k)
      return mkp(0, qr - ql + 1);
    if(l == ql && qr == r)
      return mkp(X[k].mn, X[k].cnt);
    push_down(k, l, r);
    int mid = (l + r) >> 1;
    if(qr <= mid)
      return query(X[k].lson, l, mid, ql, qr);
    else if(ql > mid)
      return query(X[k].rson, mid + 1, r, ql, qr);
    else
      return merge(query(X[k].lson, l, mid, ql, mid), query(X[k].rson, mid + 1, r, mid + 1, qr));
}
bool End;
int main(){
    // open("A.in", "A.out");
    n = read(), m = read(), nn = read(), mm = read(), q = read();
    h[++cnt] = m, h[++cnt] = mm;
    if(mm > 1)
      h[++cnt] = mm - 1;
    for(int i = 1; i <= q; ++i){
        dx[i] = read(), dy[i] = read();
        if(dy[i] > 1)
          h[++cnt] = dy[i] - 1;
        h[++cnt] = dy[i];
        if(min(dy[i] + mm - 1, m) < m)
          h[++cnt] = min(dy[i] + mm - 1, m) + 1;
        h[++cnt] = min(dy[i] + mm - 1, m);
    }
    sort(h + 1, h + cnt + 1);
    cnt = unique(h + 1, h + cnt + 1) - (h + 1);
    int hm = lower_bound(h + 1, h + cnt + 1, m) - h;
    int hmm = lower_bound(h + 1, h + cnt + 1, mm) - h;
    for(int i = 1; i <= q; ++i){
        int l = lower_bound(h + 1, h + cnt + 1, dy[i]) - h;
        int r = lower_bound(h + 1, h + cnt + 1, min(dy[i] + mm - 1, m)) - h;
        // cerr << l << ' ' << r << ' ' << dx[i] << ' ' << min(dx[i] + nn - 1, n) << '\n';
        V[l].push_back({1, {dx[i], min(dx[i] + nn - 1, n)}});
        V[r + 1].push_back({-1, {dx[i], min(dx[i] + nn - 1, n)}});
    }
    ll ans = 0;
    for(int i = 1; i <= hm; ++i){
        // cerr << "now:" << i << ' ' << h[i] << '\n';
        for(auto t : V[i]){
            // cerr << "upd: " << t.se.fi << ' ' << t.se.se << ' ' << t.fi << '\n';
            update(rt, 1, n, t.se.fi, t.se.se, t.fi);
        }
        if(i >= hmm){
            auto t = query(rt, 1, n, nn, n);
            // cerr << "ask: " << nn << ' ' << n << ' ' << t.fi << ' ' << t.se << '\n';
            if(!t.fi)
              ans += 1ll * (h[i] - h[i - 1]) * t.se;
        }
    }
    write(ans);
    // cerr << 1.0 * (&Begin - &End) / 1024 / 1024 << "MB\n";
    return 0;
}
```

---

### 题解 6：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-03-21 09:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6k8qbdnx

如果一个黑格子 $(R, C)$ 被 $h \times w$ 的矩形包含，那么该矩形的左上角必定位于行 $[R - h + 1, R]$ 和列 $[C - w + 1, C]$ 的区域内。这相当于每个黑格子投射出了一个“禁区矩形”，所有这 $N$ 个禁区矩形的面积之并，就是所有不合法的左上角方案数。将横纵坐标离散化后，使用扫描线结合线段树（线段树节点维护区间被覆盖的真实长度 `len`），从左到右扫过所有矩形的垂直边界线。每扫到一条线，累加面积并更新新线段树。最终用总方案数 $(H - h + 1) \times (W - w + 1)$ 减去面积并即可。

---

### 题解 7：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2026-03-19 21:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ost6eufm

# AT_abc449_f 题解

前置知识：[扫描线，矩阵面积并](https://www.luogu.com.cn/problem/P5490)。

## 思路

如果 $(i,j)$ 是黑色格子，那就说明 $x \in [i-h+1,i], y \in [j-w+1,j]$ 的 $(x,y)$ 不能作为子矩阵的左上角。我们把 $x \in [i-h+1,i], y \in [j-w+1,j]$ 作为一个矩阵，求以上矩阵面积并，就是不能作为子矩阵左上角的格子数量。

整个矩阵中可以被作为子矩阵左上角的格子数量有 $(H-h+1) \times (W-w+1)$ 个，这个东西减去上面求出的矩阵面积并就是最终答案。

---

### 题解 8：ABC449F题解

- 作者：Vae_L（UID 752397）
- 发布时间：2026-03-15 10:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bghfzjub

唐。

发现直接处理不好做，考虑容斥。

对于每一个子矩形，由于大小固定，所以确定了左上端点该矩形也就确定了，总数为 $(H-h+1) \times (W-w+1)$。

考虑一个黑点造成的影响，设包含该黑点的矩形左上端点为 $(r0,c0)$，该黑点为 $(r,c)$，则发现当 $r-h+1 \leq r0 \leq r$，$c-w+1 \leq c0 \leq c$ 时，该左上端点不合法，发现这个是一个矩形的形式，贡献即为矩形面积并，可以直接扫描线处理，参考 P5490。

过了 D 之后直接开了 F，27 分钟的时候过的，最后进了前 100，上了 1kyu，也算给 OI 生涯画上了一个还算圆满的句号吧。

不知道以后还会不会打，但短期内回归文化课了，偶尔会训，大家再见。

代码如下：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
struct node{
	int l,r,add,sum;
	#define l(x) tree[x].l
	#define r(x) tree[x].r
	#define add(x) tree[x].add
	#define sum(x) tree[x].sum
}tree[5000005];
int H,W,h,w,n;
int pos[1000005];
struct line{
	int l,r,y,w;
}c[1000005];
bool cmp(line a,line b)
{
	return a.y<b.y;
}
void build(int p,int l,int r)
{
	l(p)=l;r(p)=r;
	if(l==r) return;
	int mid=(l+r)>>1;
	build(p<<1,l,mid);
	build(p<<1|1,mid+1,r);
}
void change(int p,int l,int r,int d)
{
	if(pos[r(p)+1]<=l||r<=pos[l(p)]) return;
	if(l<=pos[l(p)]&&pos[r(p)+1]<=r)
	{
		add(p)+=d;
		if(add(p)) sum(p)=pos[r(p)+1]-pos[l(p)];
		else sum(p)=sum(p<<1)+sum(p<<1|1);
		return ;
	}
	change(p<<1,l,r,d);
	change(p<<1|1,l,r,d);
	if(add(p)) sum(p)=pos[r(p)+1]-pos[l(p)];
	else sum(p)=sum(p<<1)+sum(p<<1|1);
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin>>H>>W>>h>>w>>n;
	int xma=H-h+1;
	int yma=W-w+1;
	if(xma<=0||yma<=0)
	{
		cout<<0;
		return 0;
	}
	int ecnt=0;
	int pcnt=0;
	for(int i=0;i<n;i++)
  {
		int r,cc; 
		cin>>r>>cc;
		int x1=max(1ll,r-h+1);
		int x2=min(r,xma);
		int y1=max(1ll,cc-w+1);
		int y2=min(cc,yma);
		if(x1>x2||y1>y2) continue;
		pos[++pcnt]=x1;
		pos[++pcnt]=x2+1;
		c[++ecnt]={x1,x2+1,y1,1};
		c[++ecnt]={x1,x2+1,y2+1,-1};
	}
	if(ecnt==0)
	{
		cout<<xma*yma;
		return 0;
	}
	sort(c+1,c+ecnt+1,cmp);
	sort(pos+1,pos+pcnt+1);
	int len=unique(pos+1,pos+pcnt+1)-pos-1;
	build(1,1,len-1);
	int cnt=0;
	for(int i=1;i<ecnt;i++)
	{
		change(1,c[i].l,c[i].r,c[i].w);
		int dy=c[i+1].y-c[i].y;
		if(dy>0) cnt+=sum(1)*dy;
	}
	int ans=xma*yma-cnt;
	cout<<ans;
	return 0;
}

---

### 题解 9：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-03-16 07:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gr909j14

简单题吧，先离散化。
坐标区间太大离散化的时候，看作每个点是一个区间非常好做。

从左到右扫 $j$。维护 $f_i$ 表示以 $(i,j)$ 为左上角的矩形是否合法，那么每个格子是对一个区间的 $j$ 进行禁用。问题变成，区间加，全局 $0$ 个数查询。直接维护区间最小值和区间最小值个数即可。

$O(n\log n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
#define MAXN 500005

int H,W,h,w,N,R[MAXN],C[MAXN];
int X[MAXN],xcnt,Y[MAXN],ycnt;
int Ls[MAXN],Rs[MAXN];

int add[MAXN << 2],vmin[MAXN << 2],minn[MAXN << 2];
vector< pair<int,int> > T[MAXN];

inline void push_up( int t ){
	int A = minn[t << 1],B = minn[t << 1 | 1];
	if( A < B ) vmin[t] = vmin[t << 1],minn[t] = A;
	else if( B < A ) vmin[t] = vmin[t << 1 | 1],minn[t] = B;
	else minn[t] = A,vmin[t] = vmin[t << 1] + vmin[t << 1 | 1];
}

inline void update( int t , int k ){
	minn[t] += k,add[t] += k;
}

inline void push_down( int t ){
	update( t << 1 , add[t] ),update( t << 1 | 1 , add[t] );
	add[t] = 0;
}

void build( int t , int l , int r ){
	if( l == r ){
		vmin[t] = X[l + 1] - X[l];
		return;
	}
	int mid = ( l + r ) >> 1;
	build( t << 1 , l , mid ),build( t << 1 | 1 , mid + 1 , r );
	push_up( t );
}

void modify( int t , int l , int r , int L , int R , int k ){
	if( L <= l && r <= R ){ update( t , k ); return; }
	push_down( t );
	int mid = ( l + r ) >> 1;
	if( L <= mid ) modify( t << 1 , l , mid , L , R , k );
	if( R > mid ) modify( t << 1 | 1 , mid + 1 , r , L , R , k );
	push_up( t );
}

signed main(){
	scanf("%lld%lld%lld%lld%lld",&H,&W,&h,&w,&N);
	//离散化后一个点是一个区间
	for( int i = 1 ; i <= N ; i ++ ){
		scanf("%lld%lld",&R[i],&C[i]);
		X[++xcnt] = max( 1ll , R[i] - h + 1 ),X[++xcnt] = R[i] + 1;
		Y[++ycnt] = max( 1ll , C[i] - w + 1 ),Y[++ycnt] = C[i] + 1;
	}
	X[++xcnt] = 1,X[++xcnt] = H + 1,Y[++ycnt] = 1,Y[++ycnt] = W + 1;
	X[++xcnt] = H - h + 2,Y[++ycnt] = W - w + 2;
	sort( X + 1 , X + xcnt + 1 ),xcnt = unique( X + 1 , X + xcnt + 1 ) - ( X + 1 );
	sort( Y + 1 , Y + ycnt + 1 ),ycnt = unique( Y + 1 , Y + ycnt + 1 ) - ( Y + 1 );
	for( int i = 1 ; i <= N ; i ++ ){
		Ls[i] = lower_bound( X + 1 , X + xcnt + 1 , max( 1ll , R[i] - h + 1 ) ) - X;
		Rs[i] = lower_bound( X + 1 , X + xcnt + 1 , R[i] + 1 ) - X - 1;
		int l = lower_bound( Y + 1 , Y + ycnt + 1 , max( 1ll , C[i] - w + 1 ) ) - Y;
		int r = lower_bound( Y + 1 , Y + ycnt + 1 , C[i] + 1 ) - Y;
		T[l].emplace_back( make_pair( i , 1 ) );
		T[r].emplace_back( make_pair( i , -1 ) );
	}
	int upl = lower_bound( X + 1 , X + xcnt + 1 , H - h + 2 ) - X;
	int upr = lower_bound( Y + 1 , Y + ycnt + 1 , W - w + 2 ) - Y;
	build( 1 , 1 , upl - 1 );
	int ans = 0;
	for( int i = 1 ; i < upr ; i ++ ){
		for( pair<int,int> p : T[i] ){
			// cerr << "modify" << Ls[p.first] << " " << Rs[p.first] << " " << p.second << "\n";
			modify( 1 , 1 , upl - 1 , Ls[p.first] , Rs[p.first] , p.second );
		}
		if( !minn[1] ) ans += vmin[1] * ( Y[i + 1] - Y[i] );
		// cerr << ans << "\n";
	}
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 10：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：lw393（UID 1033990）
- 发布时间：2026-03-20 22:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7swrwtkj

我们考虑数子矩形的时候数左下角，那一个有色的格子会对哪些 $h\times w$ 的子矩形产生影响？

不难得出就是以它为右上角的 $h\times w$ 的子矩形内的所有点都会影响。那么我们就可以直接拿线段树做扫描线去处理这个情况。

但是点很多怎么办呢？那就动态开点就好了。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 4e5 + 5;

int ls[N << 5], rs[N << 5], tag[N << 5], sum[N << 5], num, rt;
void add_tag(int k, int v, int l, int r) { 
	tag[k] += v; int mid = l + r >> 1;
	if(tag[k] == 0) {
		if(l == r) { sum[k] = 1; return; }
		if(ls[k]) sum[k] += sum[ls[k]];
		else sum[k] += (mid - l + 1);
		if(rs[k]) sum[k] += sum[rs[k]];
		else sum[k] += (r - mid);
	} else if(tag[k]) { sum[k] = 0; }
}
void pushup(int k, int l, int r) {
	if(tag[k]) sum[k] = 0;
	else {
		int mid = l + r >> 1; sum[k] = 0;
		if(l == r) { sum[k] = 1; return; }
		if(ls[k]) sum[k] += sum[ls[k]];
		else sum[k] += (mid - l + 1);
		if(rs[k]) sum[k] += sum[rs[k]];
		else sum[k] += (r - mid);
	}
}
void modify(int &k, int l, int r, int ql, int qr, int v) {
	if(!k) k = ++num;
	if(l >= ql && r <= qr) { add_tag(k, v, l, r); return; }
	int mid = l + r >> 1;
	if(qr <= mid) modify(ls[k], l, mid, ql, qr, v);
	else if(ql > mid) modify(rs[k], mid + 1, r, ql, qr, v);
	else modify(ls[k], l, mid, ql, mid, v), modify(rs[k], mid + 1, r, mid + 1, qr, v);
	pushup(k, l, r);
}
int query(int k, int l, int r, int ql, int qr) {
	if(tag[k]) return 0;
	if(l >= ql && r <= qr) { return (k ? sum[k] : r - l + 1); };
	int mid = l + r >> 1;
	if(qr <= mid) return query(ls[k], l, mid, ql, qr);
	else if(ql > mid) return query(rs[k], mid + 1, r, ql, qr);
	else return query(ls[k], l, mid, ql, mid) + query(rs[k], mid + 1, r, mid + 1, qr);
}

void solve() {
	int H, W, h, w, n; cin >> H >> W >> h >> w >> n;
	if(n == 0) {
		cout << (W - w + 1) * (H - h + 1) << '\n';
		return;
	}
	vector<tuple<int, int, int, int> > vec;
	for(int i = 1; i <= n; i++) {
		int x2, y2; cin >> x2 >> y2;
		int x1 = x2 - h + 1, y1 = y2 - w + 1;
		x1 = max(1ll, x1), y1 = max(1ll, y1);
		vec.push_back({y1, x1, x2, 1}); vec.push_back({y2 + 1, x1, x2, -1});
	} modify(rt, 1, H, 1, H, 0);
	vec.push_back({W - w + 2, 1, H, 0});
	sort(vec.begin(), vec.end(), [&](tuple<int, int, int, int> p, tuple<int, int, int, int> q) {
		return get<0>(p) < get<0>(q);
	});
	int ans = (H - h + 1) * (get<0>(vec[0]) - 1);
	for(int i = 0, j; i < vec.size(); i = j) {
		if(get<0>(vec[i]) > W - w + 1) break;
		for(j = i; get<0>(vec[j]) == get<0>(vec[i]); j++) {
			auto [yy, x1, x2, v] = vec[j];
			modify(rt, 1, H, x1, x2, v);
		}
		int nxty = get<0>(vec[j]);
		// cout << i << ' ' << nxty << ' ' << get<0>(vec[i]) << '\n' << query(1, 1, H, 1, H - h + 1) << '\n';
		ans += (nxty - get<0>(vec[i])) * query(1, 1, H, 1, H - h + 1);
	} cout << ans << '\n';
}

signed main() {
	ios::sync_with_stdio(false);
	ios_base::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	// For Problem with file IO
	// #ifndef CPH
	//   freopen(".in", "r", stdin);
	//   freopen(".out", "w", stdout);
	// #endif
	int t = 1;
	// cin >> t;
	while(t--) {
		solve();
	}
	return 0;
}
```

---

### 题解 11：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：zykaris（UID 1409685）
- 发布时间：2026-03-20 12:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/neknazjf

扫描线。

首先我们暴力去枚举会挂。我们考虑去对于这个要求的矩阵进行转化，考虑去求多少个满足要求的左上角。

对于每个黑节点，首先它是不可以作为这个矩形的左上角，不然这个矩形会存在黑节点。然后考虑这个黑色节点会破坏掉多少个满足要求的节点。显然，当一个节点（在黑色节点左边或上边或左上边）对于这个黑色节点的横坐标距离大于所求矩形的长度，纵坐标距离大于所求矩形的距离大于所求矩形的宽度即满足要求。

然后考虑边界限制，对于在底层和在右侧，如果空间不够产生这个矩形，那这部分是不满足要求的。

容易发现我们不满足要求的位置可以通过黑色节点向左向上扩展，我们考虑把这些地方染成黑色，然后顺手把边界不满足的也染成黑色，跑一下扫描线然后用总结点去掉染黑的位置，然后就是满足要求的左上角数量，也就是满足要求的矩形数量。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long l;

struct e {
    l x;
    int y1, y2, v;
    bool operator<(const e& o) const { return x < o.x; }
};

l v[1600005], s[1600005], t[1600005];

void u(int p, int l, int r, int ql, int qr, int d) {
    if (ql <= l && r <= qr) {
        v[p] += d;
    } else {
        int m = (l + r) >> 1;
        if (ql < m) u(p << 1, l, m, ql, qr, d);
        if (qr > m) u(p << 1 | 1, m, r, ql, qr, d);
    }
    if (v[p] > 0) s[p] = t[p];
    else s[p] = (l + 1 == r) ? 0 : s[p << 1] + s[p << 1 | 1];
}

int main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    l H, W, h, w;
    int n;
    cin >> H >> W >> h >> w >> n;
    l h1 = H - h + 1, w1 = W - w + 1;
    vector<e> q;
    vector<l> y;
    for (int i = 0; i < n; i++) {
        l r, c;
        cin >> r >> c;
        l x1 = max(1LL, r - h + 1), x2 = min(h1, r);
        l y1 = max(1LL, c - w + 1), y2 = min(w1, c);
        if (x1 <= x2 && y1 <= y2) {
            q.push_back({x1, (int)y1, (int)y2, 1});
            q.push_back({x2 + 1, (int)y1, (int)y2, -1});
            y.push_back(y1);
            y.push_back(y2 + 1);
        }
    }
    if (q.empty()) {
        cout << h1 * w1 << endl;
        return 0;
    }
    sort(q.begin(), q.end());
    sort(y.begin(), y.end());
    y.erase(unique(y.begin(), y.end()), y.end());
    int m = y.size();
    auto b = [&](int p, int l, int r, auto& f) -> void {
        if (l + 1 == r) {
            t[p] = y[l + 1] - y[l];
            return;
        }
        int mid = (l + r) >> 1;
        f(p << 1, l, mid, f);
        f(p << 1 | 1, mid, r, f);
        t[p] = t[p << 1] + t[p << 1 | 1];
    };
    b(1, 0, m - 1, b);
    l a = 0;
    for (int i = 0; i < (int)q.size(); i++) {
        if (i > 0) a += s[1] * (q[i].x - q[i - 1].x);
        int l1 = lower_bound(y.begin(), y.end(), q[i].y1) - y.begin();
        int l2 = lower_bound(y.begin(), y.end(), q[i].y2 + 1) - y.begin();
        u(1, 0, m - 1, l1, l2, q[i].v);
    }
    cout << h1 * w1 - a << endl;
    return 0;
}

```

---

### 题解 12：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：HawkWang（UID 854262）
- 发布时间：2026-03-16 16:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ublkvzss

没能场切，但由于揭了我一个知识盲区，所以是好事。

首先默认大家会矩形面积并，然后将问题转化为计算所有不能放目标矩形的坐标数，这是简单的，然后让总可放置矩形数减去不合法数便是答案。

至于知识盲区，那就是我原不知道矩形面积并不可以算负数次覆盖。

具体的，我原本让大矩形加一，然后对于不合法的矩形减一，然后很自然的去世了。

题外话，一开始我想了一个更复杂且错误的做法，有点类似最大子段和，然后成功浪费半小时。

```cpp
#include <bits/stdc++.h>
#define int long long
#define mid ((l + r) >> 1)
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)
using namespace std;
const int N = 1e6 +10, mod = 998244353;
struct area{
  int x, l, r, v;
};
vector <area> v;
vector <int> ly;
int n, s[N * 4], cnt[N * 4], csq[N * 4], pre[N * 4], suf[N * 4], H, h, W, w;
int get(int dis){
  return max(dis - w + 1, 0ll);
}
void push_up(int p, int l, int r)
{
  if (cnt[p] > 0)
    s[p] = ly[r + 1] - ly[l];
  else
    s[p] = s[ls(p)] + s[rs(p)];
}
void update(int p, int l, int r, int L, int R, int w)
{
  if (l >= L && r <= R)
  {
    cnt[p] += w;
    push_up(p, l, r);
    return ;
  }
  if (mid >= L)
    update(ls(p), l, mid, L, R, w);
  //cout << mid << " " << R << endl;
  if (mid < R)
    update(rs(p), mid + 1, r, L, R, w);
  push_up(p, l, r);
}
bool cmp(area a, area b)
{
  return a.x < b.x;
}
void print(int p, int l, int r){
  if (cnt[p] > 0){
    for (int i = ly[l]; i < ly[r + 1]; i ++) cout << 1 << ' ';
    return;
  }
  if (l == r){
    cout << 0 << ' ';
    return ;
  }
  print(ls(p), l, mid);
  print(rs(p), mid + 1, r);
}
void adsq(int x1, int y1, int x2, int y2){
  v.push_back({x1, y1, y2 + 1, 1});
  v.push_back({x2 + 1, y1, y2 + 1, -1});
  ly.push_back(y1);
  ly.push_back(y2 + 1);
}
signed main()
{
  cin.tie(0)->sync_with_stdio(0);
  cin >> H >> W >> h >> w >> n;
  // adsq(1, 1, H - h + 1, W - w + 1);
  for (int i = 1; i <= n; i ++)
  {
    int x, y; cin >> x >> y;
    adsq(max(x - h + 1, 1ll), max(y - w + 1, 1ll), min(x, H - h + 1), min(y, W - w + 1));
  }
  sort(ly.begin(), ly.end()); 
  ly.erase(unique(ly.begin(), ly.end()), ly.end());
  sort(v.begin(), v.end(), cmp);
  long long ans = 0;
  for (int i = 0; i < v.size(); i ++)
  {
    // cout << i << endl;
    v[i].l = lower_bound(ly.begin(), ly.end(), v[i].l) - ly.begin();
    v[i].r = lower_bound(ly.begin(), ly.end(), v[i].r) - ly.begin();
    update(1,0,ly.size() - 2, v[i].l, v[i].r - 1, v[i].v);
    if (i < v.size() - 1){
      int a = s[1], b = v[i + 1].x - v[i].x;
      // if (a * b){
      //   print(1, 0, ly.size() - 2);
      //   cout << endl;
      // }
      ans += a * b;
    }
  }
  cout << (W - w + 1) * (H - h + 1) - ans << endl;
  return 0;
}
```

---

### 题解 13：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-03-16 14:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0ud2yoe1

# 题意
一个 $n\times m$ 方阵中有 $k$ 个格子染黑，其余染白，求所有 $h\times w$ 子矩形中有多少个矩形中没有黑格。

# 做法
正难则反，考虑**不符合**要求的子矩形个数，最后用总子矩形个数减一下即可。

一个黑格若在 $(x,y)$，则它使得满足 $x-h+1\le X\le x$ 且 $y-w+1\le Y\le y$ 的所有 $(X,Y)$ 为左上角的矩形不符合要求。

重新给方阵染色：不符合要求的左上角格子染黑，其余染白，则求黑格个数变成了[【模板】扫描线 & 矩形面积并](https://www.luogu.com.cn/problem/P5490)（注意那题矩形**左闭右开上闭下开**）。直接按那题做即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define int long long
using namespace std;
const int N=500005;
struct line{
	int l,r,y;
	bool d;
	line(int L,int R,int Y,bool D){
		l=L,r=R,y=Y,d=D;
	}
	bool operator<(line b)const{
		return y<b.y;
	}
};
vector<line> l;
vector<int> p;
struct node{
	int l,r,c,w;
}tree[N<<3];
int n,h,w,nn,mm;
map<int,int> t;
void build(int x,int l,int r){
	tree[x].l=l,tree[x].r=r,tree[x].c=0,tree[x].w=0;
	if(l==r) return;
	int mid=(l+r)>>1;
	build(x<<1,l,mid);
	build((x<<1)|1,mid+1,r);
} // 以上为扫描线模版
inline void init(){
	cin>>nn>>mm>>h>>w>>n;
	p.push_back(0);
	nn-=h-1;
	mm-=w-1;
	for(int i=1;i<=n;i++){
		int X1,X2,Y1,Y2;
		cin>>X2>>Y2;
		X1=max(1ll,X2-h+1); // 求出黑格对应的不合法矩形
		Y1=max(1ll,Y2-w+1);
		X2=min(nn+1,X2+1);
		Y2=min(mm+1,Y2+1);
		l.push_back(line(X1,X2,Y1,1)); // 加入
		l.push_back(line(X1,X2,Y2,0));
		p.push_back(X1);
		p.push_back(X2);
	}
	sort(p.begin(),p.end()); // 离散化
	sort(l.begin(),l.end());
	p.erase(unique(p.begin(),p.end()),p.end());
	for(int i=0;i<p.size();i++) t[p[i]]=i;
	build(1,1,p.size());
} // 以下为扫描线模版
inline void update(int x){
	if(tree[x].c) tree[x].w=p[tree[x].r]-p[max(tree[x].l-1,0ll)];
	else if(tree[x].l^tree[x].r) tree[x].w=tree[x<<1].w+tree[(x<<1)|1].w;
	else tree[x].w=0;
}
void add(int x,int l,int r){
	if(l<=tree[x].l&&tree[x].r<=r){
		tree[x].c++;
		tree[x].w=p[tree[x].r]-p[max(tree[x].l-1,0ll)];
		return;
	}
	int mid=(tree[x].l+tree[x].r)>>1;
	if(l<=mid) add(x<<1,l,r);
	if(r>mid) add((x<<1)|1,l,r);
	update(x);
}
void del(int x,int l,int r){
	if(l<=tree[x].l&&tree[x].r<=r){
		tree[x].c--;
		update(x);
		return;
	}
	int mid=(tree[x].l+tree[x].r)>>1;
	if(l<=mid) del(x<<1,l,r);
	if(r>mid) del((x<<1)|1,l,r);
	update(x);
}
inline void solve(){
	int r=0;
	for(int i=0;i+1<l.size();i++){
		int L=t[l[i].l],R=t[l[i].r];
		if(l[i].d) add(1,L+1,R);
		else del(1,L+1,R);
		r+=(l[i+1].y-l[i].y)*tree[1].w;
	}
	cout<<nn*mm-r;
}
inline void _(){
	init();
	solve();
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	_();
	return 0;
}
```
:::

---

### 题解 14：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-03-16 07:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jdbxsdb4

扫描线板子。

考虑一个点 $(r,c)$ 涂黑的影响。显然是 $(r-h+1,c-w+1)$ 为左上角，$(r,c)$ 为右下角的矩形里面的点无法成为矩形的左上角。

那么把每个点贡献求出来，就变成了一个矩形面积并。用 $(H-h+1)(W-w+1)$ 减掉这个面积并即为答案。但是因为是减的，所以坐标不能超过这两个值。

当然这里是方格染色，要把右和下坐标 $+1$。

具体细节看代码。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int H, W, h, w, n, lin[2000005];
struct node{
	int l, r, h, op;
}a[2000005];
struct seg{
	int l, r, len, vl;
}tr[4000005];
void build(int u, int l, int r){
	tr[u].l = l;
	tr[u].r = r;
	tr[u].len = tr[u].vl = 0;
	if (l == r)
		return;
	int mid = (l + r) >> 1;
	build(u << 1, l, mid);
	build(u << 1 | 1, mid + 1, r);
}
void pup(int u){
	int L = tr[u].l, R = tr[u].r;
	if (tr[u].vl)
		tr[u].len = lin[R + 1] - lin[L];
	else
		tr[u].len = tr[u << 1].len + tr[u << 1 | 1].len;
}
void upd(int u, int l, int r, int x){
	int L = tr[u].l, R = tr[u].r;
	if (lin[R + 1] <= l || lin[L] >= r)
		return;
	if (l <= lin[L] && lin[R + 1] <= r){
		tr[u].vl += x;
		pup(u);
		return;
	}
	upd(u << 1, l, r, x);
	upd(u << 1 | 1, l, r, x);
	pup(u);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> H >> W >> h >> w >> n;
	if (!n){
		cout << (H - h + 1) * (W - w + 1);
		return 0;
	}
	int cnt = 0;
	for (int i = 1; i <= n; i++){
		int x, y, xx, yy;
		int r, c;
		cin >> r >> c;
		x = max(r - h + 1, 1ll);
		y = max(c - w + 1, 1ll);
		xx = min(r, H - h + 1);
		yy = min(c, W - w + 1); 
		lin[++cnt] = x;
		a[cnt] = {x, xx + 1, y, 1};
		lin[++cnt] = xx + 1;
		a[cnt] = {x, xx + 1, yy + 1, -1};
	}
	n <<= 1;
	sort(a + 1, a + n + 1, [](node a, node b){return a.h < b.h;});
	sort(lin + 1, lin + n + 1);
	int qwq = unique(lin + 1, lin + n + 1) - lin - 1;
	build(1, 1, qwq - 1);
	int ans = 0;
	for (int i = 1; i < n; i++){
		upd(1, a[i].l, a[i].r, a[i].op);
		ans += tr[1].len * (a[i + 1].h - a[i].h);
	} 
	cout << (H - h + 1) * (W - w + 1) - ans;
	return 0;
}
```

---

### 题解 15：题解：AT_abc449_f [ABC449F] Grid Clipping

- 作者：banglee（UID 681292）
- 发布时间：2026-03-19 13:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/few6kzi9

[题目传送门](https://www.luogu.com.cn/problem/AT_abc449_f)

## 思路

先想暴力，枚举每个 $(r_0,c_0)$，然后检查 $h\times w$ 区域内有没有黑格子。但 $H,W$ 到 $10^9$，显然会 TLE。

考虑正难则反。总放置方案数是 $(H-h+1)(W-w+1)$，减掉包含至少一个黑格子的方案数就行。

考虑一个黑格子 $(r,c)$ 会“毁掉”哪些放置位置。$(r_0,c_0)$ 不合法当且仅当 $r_0 \le r \le r_0+h-1$ 且 $c_0 \le c \le c_0+w-1$，解出来就是：

$$r_0 \in [\max(1, r-h+1),\ \min(H-h+1, r)],\\
c_0 \in [\max(1, c-w+1),\ \min(W-w+1, c)]$$

所以每个黑格子对应 $(r_0,c_0)$ 平面上的一个矩形。就变成一个经典的扫描线问题了。

注意到坐标范围很大，所以离散化 $y$ 坐标后拿线段树维护，时间复杂度为 $O(N \log N)$。

最后处理一些细节即可。

## Code

[Submission](https://atcoder.jp/contests/abc449/submissions/74111432)

---

### 题解 16：题解：【ABC449】F - Grid Clipping

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-03-14 23:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3u5e414q

# 题解：【ABC449】F - Grid Clipping

题面：[【ABC449】F - Grid Clipping](https://atcoder.jp/contests/abc449/tasks/abc449_f)。

## 题目简述

有一个 $H$ 行 $W$ 列的网格，其中 $N$ 个格子是黑色，其余是白色。求所有大小为 $h \times w$ 的全白子矩形个数。

### 数据范围

- $1 \leq h \leq H \leq 10^9$；
  
- $1 \leq w \leq W \leq 10^9$；
  
- $0 \leq N \leq 2 \times 10^5$；

- $1 \leq R_k \leq H$；

-  $1 \leq C_k \leq W$；

- $(R_{k_1}, C_{k_1}) \neq (R_{k_2}, C_{k_2})$。

## 解题思路

问题可以转化为求所有因为黑格的出现而不可用的左上角区域面积的并集。即用 **容斥 + 扫描线**。

每个黑格 $(r,c)$ 能够废弃的左上角范围为 $r_0 \in [\max(1, r - h + 1), \min(r, H - h + 1)]$，$c_0$ 同理。所有可能的左上角数为 $(H - h + 1)(W - w + 1)$，通过容斥原理可得：答案即总数减去面积的并集。

算这个“废弃”的左上角数可以用扫描线：每个黑格在行区间上添加或删除一个列区间的覆盖。可以使用线段树来维护每行没有被覆盖的列数，累加行宽乘以这个列数就可以得到废弃的左上角数量。当然，这一段说的是扫描线的模板。

## 完整代码

:::success[Code]
```cpp line-numbers
// Date: 2026-03-14
// Author: Jason_wzc
#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

// 维护区间加，可以查询被覆盖的区间长度
class SegTree {
private:
    int n;
    vector<ll> sumtg; // 区间总长
    vector<ll> mintg; // 最小值
    vector<ll> cnttg; // 最小值对应长度
    vector<ll> addtg; // 区间加
    inline void push_up(int idx) {
        int l = (idx << 1), r = (idx << 1) | 1;
        sumtg[idx] = sumtg[l] + sumtg[r];
        if (mintg[l] < mintg[r]) {
            mintg[idx] = mintg[l];
            cnttg[idx] = cnttg[l];
        } else if (mintg[l] > mintg[r]) {
            mintg[idx] = mintg[r];
            cnttg[idx] = cnttg[r];
        } else {
            mintg[idx] = mintg[l];
            cnttg[idx] = cnttg[l] + cnttg[r];
        }
        return;
    }
    inline void push_down(int idx) {
        if (addtg[idx] == 0) {
            return;
        }
        int l = (idx << 1), r = (idx << 1) | 1;
        addtg[l] += addtg[idx], addtg[r] += addtg[idx];
        mintg[l] += addtg[idx], mintg[r] += addtg[idx];
        addtg[idx] = 0;
        return;
    }
    void init(int idx, int l, int r, vector<ll>& a) {
        if (l == r) {
            mintg[idx] = 0;
            sumtg[idx] = a[l - 1];
            cnttg[idx] = a[l - 1];
            return;
        }
        int mid = (l + r) >> 1;
        init(idx << 1, l, mid, a);
        init(idx << 1 | 1, mid + 1, r, a);
        push_up(idx);
        return;
    }
    void add(int idx, int mxl, int mxr, int l, int r, ll k) {
        if (l <= mxl && mxr <= r) {
            mintg[idx] += k;
            addtg[idx] += k;
            return;
        }
        push_down(idx);
        int mid = (mxl + mxr) >> 1;
        if (l <= mid) {
            add(idx << 1, mxl, mid, l, r, k);
        }
        if (r > mid) {
            add(idx << 1 | 1, mid + 1, mxr, l, r, k);
        }
        push_up(idx);
        return;
    }
public:
    SegTree() {}
    SegTree(int _n) : n(_n) {
        sumtg.assign(4 * n, 0);
        mintg.assign(4 * n, 0);
        cnttg.assign(4 * n, 0);
        addtg.assign(4 * n, 0);
        return;
    }
    SegTree(vector<ll>& a) {
        n = a.size();
        *this = SegTree(n);
        init(1, 1, n, a);
        return;
    }
    inline void resize(int _n) {
        *this = SegTree(_n);
        return;
    }
    inline void resize(vector<ll>& a) {
        *this = SegTree(a);
        return;
    }
    inline void add(int l, int r, ll k) {
        add(1, 1, n, l, r, k);
        return;
    }
    inline ll get() {
        if (mintg[1] > 0) {
            return sumtg[1];
        }
        return sumtg[1] - cnttg[1];
    }
};

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    ll _h, _w, h, w, n;
    cin >> _h >> _w >> h >> w >> n;
    ll mxr = _h - h + 1;
    ll mxc = _w - w + 1;
    vector<ll> vlr = { 1, mxr + 1 }; // 最大可行行号
    vector<ll> vlc = { 1, mxc + 1 }; // 最大可行列号
    // 第一步：离散化行列坐标
    vector<tuple<ll, int, ll, ll>> res;
    for (int i = 0; i < n; i++) {
        ll r, c;
        cin >> r >> c;
        ll r1 = max(1ll, r - h + 1), r2 = min(r, mxr);
        ll c1 = max(1ll, c - w + 1), c2 = min(c, mxc);
        res.emplace_back(r1, 1, c1, c2);
        res.emplace_back(r2 + 1, -1, c1, c2);
        vlc.push_back(c1), vlc.push_back(c2 + 1);
        vlr.push_back(r1), vlr.push_back(r2 + 1);
    }
    sort(vlr.begin(), vlr.end()), vlr.erase(unique(vlr.begin(), vlr.end()), vlr.end());
    sort(vlc.begin(), vlc.end()), vlc.erase(unique(vlc.begin(), vlc.end()), vlc.end());
    // 第二步：根据离散化结果构建最大连续段长度
    vector<ll> len;
    for (int i = 0; i + 1 < vlc.size(); i++) {
        len.push_back(vlc[i + 1] - vlc[i]);
    }
    // 主操作部分：
    sort(res.begin(), res.end());
    SegTree tr(len);
    ll ara = 0, idx = 0;
    // 处理每一段连续的行区间
    for (int i = 0; i + 1 < vlr.size(); i++) {
        ll cur = vlr[i], nxt = vlr[i + 1];
        while (idx < res.size() && get<0>(res[idx]) == cur) {
            auto [tmp, tp, c1, c2] = res[idx];
            // 把列区间转化为离散化后的下标
            int l = lower_bound(vlc.begin(), vlc.end(), c1) - vlc.begin();
            int r = upper_bound(vlc.begin(), vlc.end(), c2) - vlc.begin() - 1;
            if (l <= r) { // 判断非空
                // tp = +1 表示开始覆盖
                // tp = -1 表示结束覆盖
                tr.add(l + 1, r + 1, tp);
            }
            idx++;
        }
        ara += (nxt - cur) * tr.get(); // 废弃的左上角数量 = 行区间长度 * 列上被覆盖的总长度
    }
    ll ans = mxr * mxc - ara; // 容斥原理：总可能数 - 废弃数
    cout << ans << endl;
    return 0;
}
```
:::

## 参考资料

本题解在以下**一个方面**参考了资料：

1. “题目简述”部分，参考 Vjudge 由 LLM（gpt-4.1-mini）翻译的[题面](https://vjudge.net/problem/AtCoder-abc449_f#author=GPT_zh)。

## 附录

感谢你看到了这里，不过能不能留下一个点赞、收藏、评论和关注呢？非常感谢。

---

