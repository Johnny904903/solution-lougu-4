# AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 线段树, 分块
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc437_f

## 题目描述

在一个二维平面上有 $N$ 棵圣诞树。第 $i$ 棵 $(1 \leq i \leq N)$ 圣诞树的位置为坐标 $(X_i, Y_i)$。

你会得到 $Q$ 个询问。请依次处理这些询问。每个询问有以下两种类型之一：

- 类型 $1$：格式为 `1 i x y`。将第 $i$ 棵圣诞树的位置更改为 $(x, y)$。
- 类型 $2$：格式为 `2 L R x y`。输出坐标 $(x, y)$ 到第 $L,L+1,\ldots,R$ 棵圣诞树中距离最远的那棵的曼哈顿距离。

其中，坐标 $(x_1, y_1)$ 与坐标 $(x_2, y_2)$ 的曼哈顿距离定义为 $|x_1-x_2|+|y_1-y_2|$。

## 输入格式

输入按如下格式从标准输入给出：

> $N$ $Q$  
> $X_1$ $Y_1$  
> $X_2$ $Y_2$  
> ⋮  
> $X_N$ $Y_N$  
> $\text{query}_1$  
> $\text{query}_2$  
> ⋮  
> $\text{query}_Q$

第 $i$ 个询问 $\text{query}_i$ 具有如下两种格式之一：

> $1$ $i$ $x$ $y$

> $2$ $L$ $R$ $x$ $y$

## 输出格式

根据问题描述的要求，输出每个类型 $2$ 的询问的答案，并用换行分隔。

## 样例

### 样例输入 #1

```text
3 4
-1 -1
1 2
-2 1
2 1 2 0 0
2 1 3 -1 2
1 1 0 1
2 1 3 -1 2
```

### 样例输出 #1

```text
3
3
2
```

### 样例输入 #2

```text
5 7
-9 5
-2 -9
10 -6
9 8
2 9
1 3 -9 -6
2 3 4 2 7
1 4 -2 -10
2 1 2 0 -10
2 3 4 10 -9
2 3 4 8 7
2 5 5 0 2
```

### 样例输出 #2

```text
24
24
22
30
9
```

## 提示

### 样例解释 1

初始时，第 $1$、$2$、$3$ 棵圣诞树分别位于坐标 $(-1,-1)$、$(1,2)$、$(-2,1)$。

各个询问的处理如下：

- 对于第一个询问，坐标 $(0,0)$ 到第 $1$ 和 $2$ 棵树的曼哈顿距离分别为 $2$ 和 $3$，最大值为 $3$，因此输出 $3$。
- 对于第二个询问，坐标 $(-1,2)$ 到第 $1$、$2$、$3$ 棵树的曼哈顿距离分别为 $3$、$2$、$2$，最大值为 $3$，因此输出 $3$。
- 第三个询问将第 $1$ 棵树的坐标更改为 $(0,1)$。此时 $1$、$2$、$3$ 棵树的坐标依次为 $(0,1)$、$(1,2)$、$(-2,1)$。
- 对于第四个询问，坐标 $(-1,2)$ 到第 $1$、$2$、$3$ 棵树的曼哈顿距离分别为 $2$、$2$、$2$，最大值为 $2$，因此输出 $2$。

### 数据范围

- $1 \leq N, Q \leq 2 \times 10^5$
- $-10^9 \leq X_i, Y_i \leq 10^9$
- $1 \leq i \leq N$
- $1 \leq L \leq R \leq N$
- $-10^9 \leq x, y \leq 10^9$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 作者：miyachn（UID 1295276）
- 发布时间：2025-12-22 19:12
- 点赞：23
- 原文链接：https://www.luogu.com.cn/article/0pug0z9m

## 题目大意

平面上有 $N$ 个点，每个点有一个坐标 $(X_i, Y_i)$。现在有 $Q$ 个操作，分为两种类型：

1. 将第 $i$ 个点的坐标修改为 $(x, y)$。
2. 查询下标在 $[L, R]$ 区间内的所有点中，到给定点 $(x, y)$ 的曼哈顿距离的最大值。

曼哈顿距离定义为 $|x_1 - x_2| + |y_1 - y_2|$。

---

对于单个点 $(X_i, Y_i)$ 和查询点 $(x, y)$，其曼哈顿距离为：
$
|X_i - x| + |Y_i - y| = \max\{ |(X_i + Y_i) - (x + y)|, |(X_i - Y_i) - (x - y)| \}
$
这是因为对于任意实数 $\Delta x, \Delta y$，有 $|\Delta x| + |\Delta y| = \max\{ |\Delta x + \Delta y|, |\Delta x - \Delta y| \}$。

因此，我们可以定义每个点的四个变换值：
- $A_i = X_i + Y_i$
- $B_i = X_i - Y_i$
- $C_i = -X_i + Y_i$
- $D_i = -X_i - Y_i$

实际上，$C_i$ 和 $D_i$ 分别与 $B_i$ 和 $A_i$ 有关，但为了计算方便，我们仍维护这四个值。

对于查询点 $(x, y)$，我们同样定义：
- $a = x + y$
- $b = x - y$
- $c = -x + y$
- $d = -x - y$

那么，区间 $[L, R]$ 内所有点到 $(x, y)$ 的最大曼哈顿距离为：
$
\max\left\{ \max_{i \in [L,R]} |A_i - a|, \max_{i \in [L,R]} |B_i - b|, \max_{i \in [L,R]} |C_i - c|, \max_{i \in [L,R]} |D_i - d| \right\}
$
而 $\max_{i \in [L,R]} |A_i - a| = \max\{ |\max A - a|, |\min A - a| \}$，其他同理。

我们需要维护区间内 $A_i, B_i, C_i, D_i$ 的最大值和最小值。使用线段树即可。

每个线段树节点存储 `mx1, mn1, mx2, mn2, mx3, mn3, mx4, mn4`：对应 $A_i, B_i, C_i, D_i$ 的最大值和最小值。

### 时间复杂度

- 总时间复杂度：$O((N + Q) \log N)$，满足题目要求。

## 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll INF=1e18;
const int N=200009;
struct Node {
    ll mx1,mx2,mx3,mx4;
    ll mn1,mn2,mn3,mn4;
};
Node tree[N*4];
ll n,q,X[N],Y[N];
Node merge(Node a,Node b){
    Node res;
    res.mx1=max(a.mx1,b.mx1); res.mn1=min(a.mn1,b.mn1);
    res.mx2=max(a.mx2,b.mx2); res.mn2=min(a.mn2,b.mn2);
    res.mx3=max(a.mx3,b.mx3); res.mn3=min(a.mn3,b.mn3);
    res.mx4=max(a.mx4,b.mx4); res.mn4=min(a.mn4,b.mn4);
    return res;
}
Node build_node(int i){
    Node res;
    res.mx1=res.mn1=X[i]+Y[i];
    res.mx2=res.mn2=X[i]-Y[i];
    res.mx3=res.mn3=-X[i]+Y[i];
    res.mx4=res.mn4=-X[i]-Y[i];
    return res;
}
void build(int p,int l,int r){
    if(l==r){
        tree[p]=build_node(l);
        return;
    }
    int mid=(l+r)>>1;
    build(p<<1,l,mid);
    build(p<<1|1,mid+1,r);
    tree[p]=merge(tree[p<<1],tree[p<<1|1]);
}
void update(int p,int l,int r,int x){
    if(l==r){
        tree[p]=build_node(l);
        return;
    }
    int mid=(l+r)>>1;
    if(x<=mid) update(p<<1,l,mid,x);
    else update(p<<1|1,mid+1,r,x);
    tree[p]=merge(tree[p<<1],tree[p<<1|1]);
}
Node query(int p,int l,int r,int ql,int qr){
    if(ql<=l&&r<=qr) return tree[p];
    int mid=(l+r)>>1;
    if(qr<=mid) return query(p<<1,l,mid,ql,qr);
    if(ql>mid) return query(p<<1|1,mid+1,r,ql,qr);
    return merge(query(p<<1,l,mid,ql,qr),query(p<<1|1,mid+1,r,ql,qr));
}
ll calc_max(Node &t,ll x,ll y){
    ll res=-INF;
    res=max(res,abs(x+y-t.mn1));
    res=max(res,abs(x+y-t.mx1));
    res=max(res,abs(x-y-t.mn2));
    res=max(res,abs(x-y-t.mx2));
    res=max(res,abs(-x+y-t.mn3));
    res=max(res,abs(-x+y-t.mx3));
    res=max(res,abs(-x-y-t.mn4));
    res=max(res,abs(-x-y-t.mx4));
    return res;
}
int main(){
    cin>>n>>q;
    for(int i=1;i<=n;i++) cin>>X[i]>>Y[i];
    build(1,1,n);
    while(q--){
        int op; cin>>op;
        if(op==1){
            int i; ll x,y;
            cin>>i>>x>>y;
            X[i]=x; Y[i]=y;
            update(1,1,n,i);
        }
        else{
            int l,r; ll x,y;
            cin>>l>>r>>x>>y;
            Node t=query(1,1,n,l,r);
            cout<<calc_max(t,x,y)<<"\n";
        }
    }
    return 0;
}
```

---

### 题解 2：题解：【ABC437】F - Manhattan Christmas Tree 2

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2025-12-20 21:53
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/hccyzm81

# 题解：【ABC437】F - Manhattan Christmas Tree 2

题面：[【ABC437】F - Manhattan Christmas Tree 2](https://atcoder.jp/contests/abc437/tasks/abc437_f)

## 题目简述

有 $N$ 棵圣诞树在二维平面上，第 $i$ 棵的坐标为 $(X_i, Y_i)$。需要处理 $Q$ 个操作，分为两种类型：

1. **更新操作**：将第 $i$ 棵树的位置改为新坐标 $(x, y)$。

2. **查询操作**：输出从坐标 $(x, y)$ 到区间 $[L, R]$ 内所有树的最大曼哈顿距离（曼哈顿距离定义为 $|x_1 - x_2| + |y_1 - y_2|$）。

### 数据范围

- $1 \leq N, Q \leq 2 \times 10^5$；

- $-10^9 \leq X_i, Y_i \leq 10^9$；

- $1 \leq i \leq N$；

- $1 \leq L \leq R \leq N$；

- $-10^9 \leq x, y \leq 10^9$

- 所有输入值均为整数。

## 知识点简述

**注**：这里只是简述线段树，如果你还没有学过线段树，建议先学习[线段树](https://oi-wiki.org/ds/seg/)，做[线段树 1](https://www.luogu.com.cn/problem/P3372)、[线段树 2](https://www.luogu.com.cn/problem/P3373)等练习题。当然，你也可以尝试理解这一篇题解。

刚刚看到题的你可能会发现选择的数据结构需要满足更新操作和查询操作都是 $O(\log N)$ 就可以了，满足条件的无非就是**树状数组**或者**线段树**。但是只要稍稍进一步思考就会发现，这道题最终需要用到的是**区间最值操作**，因此，更好的选择应该是**线段树**（因为树状数组在“区间最值操作”上**处理起来会特别麻烦**），接下来浅谈一下**线段树**。

### 线段树

线段树是一种二叉树数据结构，用于高效处理数组的区间查询与更新。线段树将每个长度不为 $1$ 的区间划分成左右两个区间递归求解，把整个线段划分为一个树形结构，通过合并左右两区间信息来求得该区间的信息。这种数据结构可以方便的进行大部分的区间操作。因为使用了**二分**，复杂度为 $O(\log N)$。

1. **存储**：用数组模拟完全二叉树，根节点表示整个区间，左右子节点平分父节点区间，叶子节点对应单个元素；

2. **构建**：由底向上更新；

3. **查询**：查询区间完全覆盖节点区间时，返回节点值；否则递归查询，返回左右子节点的合并结果；

4. **更新**：可以这样想，先找到需要更新的叶子节点，更新完成后，再从当前更新的叶子节点逐层向上更新到根节点。

## 主要思路

看数据范围，坐标的分布达到了恐怖的 $10^9$，因此不可能枚举坐标求解（~~除非真的想不通~~）；再看 $N$ 和 $Q$ 的范围是 $1 \leq N, Q \leq 2 \times 10^5$，这不是标准的 $O(N \log N)$ 的复杂度吗？因此预先可以确定，正解的时间复杂度应该大概为 $O(N \log N)$ 甚至更优。

学过绝对值的你应该知道，曼哈顿距离的定义 $|x_1 - x_2| + |y_1 - y_2|$ 可以转化为以下四种形式：

- $(x_1 + y_1) - (x_2 + y_2)$

- $(x_1 + y_1) + (x_2 - y_2)$

- $-(x_1 - y_1) - (x_2 + y_2)$

- $-(x_1 - y_1) + (x_2 - y_2)$

既然正解的时间复杂度应该大概为 $O(N \log N)$，有 $N$ 个点需要初始化，那单个点初始化的复杂度不就是 $O(\log N)$ 或者 $O(1)$ 吗？那在满足查询操作单次 $O(\log N)$ 的情况下，满足条件的数据结构应当是**线段树**了。

### 坐标处理

因为每两点的曼哈顿距离 $= \max((x_1 + y_1) - (x_2 + y_2), (x_1 + y_1) + (x_2 - y_2), -(x_1 - y_1) - (x_2 + y_2), -(x_1 - y_1) + (x_2 - y_2))$，去掉括号化简一下后得到 $\max(x_1 + y_1 - x_2 - y_2, x_1 + y_1 + x_2 - y_2, -x_1 + y_1 - x_2 - y_2, -x_1 + y_1 + x_2 - y_2)$。不难发现，式子中实际用到的值有 $x + y$，$x - y$，$-x + y$，$-x - y$，把它们依次设为 $A \sim D$，就可以得到每两点的曼哈顿距离 $= \max(A_1 - A_2, B_1 - B_2, C_1 - C_2, D_1 - D_2)$。

看起来有点复杂了，实际上你就只需要知道——最后是建四棵线段树（$A \sim D$）就行了。

### 数据结构（线段树）

和上面的推导一样，建四棵线段树，分别维护每个值的**区间最值**，更新时以 $O(\log N)$ 的复杂度**同步修改**四棵树，查询时取四棵树结果的最大值就是答案了。

### 查询计算

对于点 $(x,y)$，同样计算 $A \sim D$（为方便表示，此时把它表示为 $q_1 \sim q_4$）。此时，定义 $p_1 \sim p_4$ 为原来树上每个点的 $A \sim D$，最大距离 $\displaystyle = \max(\min_{k = 1}^{4}(q_k - p_k), \max_{k = 1}^{4}(p_k - q_k))$。最终答案取四个变换结果的最大值即可。

## 代码解析

### 线段树的定义

首先，二话不说，放上线段树的定义（~~如果你学过线段树，这一段就跳过吧~~，没有学过或没有掌握线段树的一定认真看，~~本蒟蒻自认为注释已经写得很清楚了~~）：

```cpp line-numbers
class Tree {
public:
    // 存单个节点
    struct node {
        ll maxx, minn;
        // 初始化空节点（极值）
        // 一定注意：maxx 存最小值，minn 存最大值，不要存反了（否则更新了就会跟没更新一样）
        node() : maxx(-9e18), minn(9e18) {}
        // 初始化叶子节点
        node(ll v) : maxx(v), minn(v) {}
        // 方便结构化绑定时直接取到最大值和最小值（不进行初始化操作）
        node(ll _GET1, ll _GET2) : maxx(_GET1), minn(_GET2) {}
    };
    
private:
    ll n;
    vector<node> t;

public:
    // 初始化线段树
    Tree(ll size) {
        n = 1;
        // 确保树是完全二叉树
        while (n < size) {
            n <<= 1;  // 即 n *= 2
        }
        // 完全二叉树 -> 初始大小为 n*2
        t.assign(n * 2, node());
    }

private:
    // 将两个子节点信息合并到父节点
    inline node merge(node& x, node& y) {
        node res;
        res.maxx = max(x.maxx, y.maxx);
        res.minn = min(x.minn, y.minn);
        return res;
    }

public:
    // 将位置 idx 的值更新为 v
    inline void upd(ll idx, ll v) {
        // 先定位到叶子节点并更新值
        idx += n;
        t[idx] = node(v);
        // 再向上逐层更新所有节点（一直到根节点）
        idx >>= 1; // 即 idx /= 2
        while (idx != 0) {
            // 合并左右子节点的信息更新当前节点
            t[idx] = merge(t[idx << 1], t[idx << 1 | 1]);
            idx >>= 1;
        }
        return;
    }

    // 区间查询
    inline node get(ll l, ll r) {
        // 二话不说，先转到线段树底层索引
        l += n, r += n;
        // 存储累计的结果
        node _l, _r;
        // 由底向上
        while (l <= r) {
            // 右子节点
            if (l & 1) { // 即 l % 2 == 1
                _l = merge(_l, t[l]);
                l++; // 下一个区间
            }
            l >>= 1; // 移到父节点
            // 左子节点
            if (!(r & 1)) { // 即 r % 2 == 0
                _r = merge(t[r], _r);
                r--; // 前一个区间
            }
            r >>= 1; // 移到父节点
        }
        // 合并结果
        node res = merge(_l, _r);
        return res;
    }
};
```

### 初始化坐标和线段树

切记，切记，切记！要**更新每棵线段树**。

```cpp line-numbers
for (ll i = 0; i < n; i++) {
    cin >> a[i] >> b[i];
    res[i] = { a[i] + b[i], a[i] - b[i], -a[i] + b[i], -a[i] - b[i] };
    for (ll k = 0; k < 4; k++) {
        tree[k].upd(i, res[i][k]);
    }
}
```

### 处理查询

**更新操作**：将第 $i$ 棵树的位置改为新坐标 $(x, y)$。

**特别注意**：因为线段树使用的 0-based（即以 $0$ 作为第一个编号）序列，所以读入的时候**一定，必须，must**转换成 0-based 序列（~~别问我为什么，要问就再好好读一下[原题面](https://atcoder.jp/contests/abc437/tasks/abc437_f)~~）。

```cpp line-numbers
if (op == 1) {
    ll t, x, y;
    cin >> t >> x >> y;
    t--; // 转换为 0-based 索引（不然会炸掉）
    a[t] = x, b[t] = y;
    res[t] = { x + y, x - y, -x + y, -x - y };
    for (ll k = 0; k < 4; k++) {
        tree[k].upd(t, res[t][k]);
    }
}
```

**查询操作**：给定区间 $[L, R]$ 和查询点 $(x, y)$，输出从该点到区间内所有树的最大曼哈顿距离。

**再次特别注意：** 转换成 0-based 序列，~~原因不用多说~~。

```cpp line-numbers
if (op == 2) { // 处理方法见“主要思路”中的“查询计算”
    ll l, r, x, y;
    cin >> l >> r >> x >> y;
    l--, r--; // 转换为 0-based 索引（不然会炸掉）
    // 计算查询点的 4 个变换值
    vector<ll> v = { x + y, x - y, -x + y, -x - y };
    ll ans = -9e18; // 取 -INF，因为更新的是最大值。
    for (ll i = 0; i < 4; i++) {
        auto [maxx, minn] = tree[i].get(l, r);
        if (minn != 9e18) {
            ans = max(ans, v[i] - minn); // v[i] - 最小值（即“主要思路”中的 q_k - p_k）
        }
        if (maxx != -9e18) {
            ans = max(ans, maxx - v[i]); // 最大值 - v[i]（即“主要思路”中的 p_k - q_k）
        }
    }
    cout << ans << endl;
}
```

## 时间复杂度

代码肝完了，来看一下时间复杂度是否符合我们之前的预期 $O(N \log N)$。

### 数据结构（线段树）

- 单点更新：$O(\log N)$

- 区间查询：$O(\log N)$

### 实际操作

- **初始化**时，更新 $N$ 个点，所以是 $O(N \log N)$；

- **处理查询**时，单次 $O(\log N)$（区间查询），$Q$ 次共计 $O(Q \log N)$。

综上，代码的时间复杂度非常完美，是 $O((N + Q) \log N)$。

## 完整代码

:::success[Code]
```cpp line-numbers
// Date: 2025-12-20
// Writer: Jason_wzc.
#include <iostream>
#include <vector>
#include <algorithm>
#include <climits>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

class Tree {
public:
    struct node {
        ll maxx, minn;
        node() : maxx(-9e18), minn(9e18) {}
        node(ll v) : maxx(v), minn(v) {}
        node(ll _GET1, ll _GET2) : maxx(_GET1), minn(_GET2) {}
    };
private:
    ll n;
    vector<node> t;
public:
    Tree(ll size) {
        n = 1;
        while (n < size) {
            n <<= 1;
        }
        t.assign(n * 2, node());
    }
private:
    inline node merge(node& x, node& y) {
        node res;
        res.maxx = max(x.maxx, y.maxx);
        res.minn = min(x.minn, y.minn);
        return res;
    }
public:
    inline void upd(ll idx, ll v) {
        idx += n;
        t[idx] = node(v);
        idx >>= 1;
        while (idx != 0) {
            t[idx] = merge(t[idx << 1], t[idx << 1 | 1]);
            idx >>= 1;
        }
        return;
    }
    inline node get(ll l, ll r) {
        l += n, r += n;
        node _l, _r;
        while (l <= r) {
            if (l & 1) {
                _l = merge(_l, t[l]), l++;
            }
            l >>= 1;
            if (!(r & 1)) {
                _r = merge(t[r], _r), r--;
            }
            r >>= 1;
        }
        node res = merge(_l, _r);
        return res;
    }
};

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    ll n, times;
    cin >> n >> times;
    vector<ll> a(n), b(n);
    vector<vector<ll>> res(n, vector<ll>(4));
    vector<Tree> tree(4, Tree(n));
    for (ll i = 0; i < n; i++) {
        cin >> a[i] >> b[i];
        res[i] = { a[i] + b[i], a[i] - b[i], -a[i] + b[i], -a[i] - b[i] };
        for (ll k = 0; k < 4; k++) {
            tree[k].upd(i, res[i][k]);
        }
    }
    while (times--) {
        ll op;
        cin >> op;
        if (op == 1) {
            ll t, x, y;
            cin >> t >> x >> y;
            t--;
            a[t] = x, b[t] = y;
            res[t] = { x + y, x - y, -x + y, -x - y };
            for (ll k = 0; k < 4; k++) {
                tree[k].upd(t, res[t][k]);
            }
        } else {
            ll l, r, x, y;
            cin >> l >> r >> x >> y;
            l--, r--;
            vector<ll> v = { x + y, x - y, -x + y, -x - y };
            ll ans = -9e18;
            for (ll i = 0; i < 4; i++) {
                auto [maxx, minn] = tree[i].get(l, r);
                if (minn != 9e18) {
                    ans = max(ans, v[i] - minn);
                }
                if (maxx != -9e18) {
                    ans = max(ans, maxx - v[i]);
                }
            }
            cout << ans << endl;
        }
    }
    return 0;
}
```
:::

## 参考资料

本题解在以下**两个方面**使用了 GenAI（DeepSeek），并保证**自身在文章中的贡献不低于 GenAI 的贡献**：

1. “突破口与主要思路”部分文字的**润色**；

2. 规范 LaTax 公式及其它 Markdown 渲染的**格式**。

本题解在以下**两个方面**参考了资料：

1. “题目简述”部分，参考 Vjudge 由 LLM（gpt-4.1-mini）翻译的[题面](https://vjudge.net/problem/AtCoder-abc437_f#author=GPT_zh)；
   
3. “知识点简述”部分，参考了 OI-wiki 上[线段树](https://oi-wiki.org/ds/seg/)的内容。

## 附录

感谢你看到了这里，不过能不能留下一个点赞、收藏、评论和关注呢？非常感谢。

（本蒟蒻第一次写题解，希望管理员大大可以审核通过吧）

---

### 题解 3：题解：AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 作者：Chase12345（UID 946909）
- 发布时间：2025-12-22 20:56
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vejy0yrf

感谢 ABC 福利场。

# 题面翻译成人话
平面上 $n$ 个点 $(x_i,y_i)$，$i \in [1,n]$。操作：
* `1 i x y`，第 $i$ 个点更新 $(x_i,y_i) \to (x,y)$。
* `2 L R x y`，求：
  $$
  \max_{i \in [L,R]} |x-x_i|+|y-y_i|
  $$

# Solution
神秘的老师说这是个切比雪夫距离。

哎还好数学还行，不然就炸了。

注意到四个不等式，都是很好证明的：
$$
|x-x_i|+|y-y_i| \ge (x-x_i)+(y-y_i)\\
|x-x_i|+|y-y_i| \ge (x_i-x)+(y-y_i)\\
|x-x_i|+|y-y_i| \ge (x-x_i)+(y_i-y)\\
|x-x_i|+|y-y_i| \ge (x_i-x)+(y_i-y)
$$

然后由绝对值的定义，显然至少有一个取等号。同时，这个也是个最大的。也就是说，有一个恒等式：
$$
|x-x_i|+|y-y_i| =\max\left\{x-x_i+y-y_i,-x+x_i+y-y_i,x-x_i-y+y_i,-x+x_i-y+y_i\right\}
$$
所以显然可以用线段树维护这四个值。然后每次直接取所有要求的值的最大值即可。

代码太丑了。自己在[这](https://atcoder.jp/contests/abc437/submissions/71869284)里看。

---

### 题解 4：题解：AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 作者：细数繁星（UID 824363）
- 发布时间：2025-12-22 18:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1l5y9b6j

[更好的体验。](http://touchfish.xin/blog/?p=53)

> 说点闲话。
>
> 我打比赛的时候甲流了，特别困和头疼，奥司他韦吃错时间了出了副作用——还恶心，打到 D 题时手已经开始抖了。不过在恶劣的身体条件下以坚强的毅力打过了 ABCDE，本题（F 题）一眼瞪出做法。但在疾病作用下代码实现和调试能力大大削弱，导致最后没能按时 AC，比赛结束 10min 后才过。
>
> 本来设想是打到 C 题退赛的。

来，拆式子！

注意到要求：

$$
\max_{i=l}^r |x-x_i|+|y-y_i|
$$
分类讨论！可以看到，有：

- $x+y-x_i-y_i$。
- $x-y-x_i+y_i$。
- $y-x+x_i-y_i$。
- $-x-y+x_i+y_i$。

可以关注到第一个和第四个就是求 $x_i+y_i$ 的最值，第二个和第三个就是求 $x_i-y_i$ 的最值。那么转化为区间最值问题，维护四颗线段树，求 $x_i+y_i$ 和 $x_i-y_i$ 的最值就可以了。

至于正负是无必担心的，这是为什么可以自己思考一下。

[AC 记录。](https://atcoder.jp/contests/abc437/submissions/71879759)

---

### 题解 5：题解：AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 作者：Wyh_dailyAC（UID 1666970）
- 发布时间：2025-12-22 08:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dkkd7jzl

## 背景

赛时第一次切 F 纪念。

## 思路

首先，曼哈顿距离是一个很不好维护的东西，所以我们需要一个方便维护的距离。

那就是切比雪夫距离——这种距离好维护，且能与曼哈顿距离相转化（见 OI-Wiki）。

即如果有点 $(x_i, y_i）$，那么其转化为 $(x_i + y_i, x_i - y_i)$ 后，两点间的切比雪夫距离 $\max(|x_i + y_i - (x_j + y_j)|, |x_i - y_i - (x_j - y_j)|)$ 即为原图原来两点的曼哈顿距离。

基于上述变换，我们可以将问题转化为：

对于查询点 $(x, y)$，计算对应的 $U_q = x + y$ 和 $V_q = x - y$。
我们需要在区间 $[L, R]$ 内找到：

最大的 $|U_i - U_q|$，即 $\max(U_{\max} - U_q, U_q - U_{\min})$

最大的 $|V_i - V_q|$，即 $\max(V_{\max} - V_q, V_q - V_{\min})$

然后取两者的最大值作为答案。

根据上式，我们显然需要维护每个区间的 $U_{\min}$、$U_{\max}$、$V_{\min}$、$V_{\max}$。

开四个线段树，或者是用结构体同时维护 / 更新点上四个信息即可。

## Code

~~本 Code 被动地被 Copilot 润色。~~

```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const ll INF = 4e18;

void sol() {
    ll N, Q;
    cin >> N >> Q;
    #define lc(u) u << 1
    #define rc(u) u << 1 | 1
    vector<ll> X(N + 1), Y(N + 1), U(N + 1), V(N + 1);
    for (ll i = 1; i <= N; ++i) {
        cin >> X[i] >> Y[i];
        U[i] = X[i] + Y[i];
        V[i] = X[i] - Y[i];
    }
    struct Node { ll mnU, mxU, mnV, mxV; };
    auto mergeNode = [&](const Node &a, const Node &b) -> Node {
        return { min(a.mnU, b.mnU), max(a.mxU, b.mxU),
                 min(a.mnV, b.mnV), max(a.mxV, b.mxV) };
    };
    vector<Node> tr(4 * N + 10, {INF, -INF, INF, -INF});
    function<void(ll, ll, ll) > build = [&](ll u, ll l, ll r) {
        if (l == r) {
            tr[u] = { U[l], U[l], V[l], V[l] };
            return;
        }
        ll mid = (l + r) >> 1;
        build(lc(u), l, mid);
        build(rc(u), mid + 1, r);
        tr[u] = mergeNode(tr[lc(u)], tr[rc(u)]);
    };
    function<void(ll, ll, ll, ll, ll, ll) > update = [&](ll u, ll l, ll r, ll pos, ll uu, ll vv) {
        if (l == r) {
            tr[u] = { uu, uu, vv, vv };
            return;
        }
        ll mid = (l + r) >> 1;
        if (pos <= mid) update(lc(u), l, mid, pos, uu, vv);
        else update(rc(u), mid + 1, r, pos, uu, vv);
        tr[u] = mergeNode(tr[lc(u)], tr[rc(u)]);
    };
    function<Node(ll, ll, ll, ll, ll) > query = [&](ll u, ll l, ll r, ll L, ll R) -> Node {
        if (L <= l && r <= R) return tr[u];
        ll mid = (l + r) >> 1;
        if (R <= mid) return query(lc(u), l, mid, L, R);
        if (L > mid) return query(rc(u), mid + 1, r, L, R);
        return mergeNode(query(lc(u), l, mid, L, R), query(rc(u), mid + 1, r, L, R));
    };
    build(1, 1, N);
    while (Q--) {
        ll tpe; cin >> tpe;
        if (tpe == 1) {
            ll i; ll x, y; cin >> i >> x >> y;
            ll uu = x + y, vv = x - y;
            update(1, 1, N, i, uu, vv);
        } else {
            ll L, R; ll x, y; cin >> L >> R >> x >> y;
            ll Uq = x + y, Vq = x - y;
            Node res = query(1, 1, N, L, R);
            ll ans = 0;
            ans = max(ans, res.mxU - Uq);
            ans = max(ans, Uq - res.mnU);
            ans = max(ans, res.mxV - Vq);
            ans = max(ans, Vq - res.mnV);
            cout << ans << "\n";
        }
    }
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr), cout.tie(nullptr);
    sol();
}
```

---

### 题解 6：【推式子、线段树】ABC437F

- 作者：WanderOvO（UID 158879）
- 发布时间：2025-12-22 08:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kvp7z7wz

# 【推式子、线段树】ABC437F

[原题链接](https://atcoder.jp/contests/abc437/tasks/abc437_f)

## 题意

二维平面上有 $N$ 棵圣诞树。棵圣诞树。第 $i$  $(1\le i\le N)$ 棵圣诞树位于坐标 $(X_i,Y_i)$ 处。圣诞树位于坐标 $(X_i,Y_i)$ 处。

给你 $Q$ 个查询。请按顺序处理这些查询。每个查询都是下列查询之一：

- 键入 $1$ ：以 `1 i x y` 的形式给出。将 $i$ \-圣诞树的坐标改为 $(x,y)$ 。
- 输入 $2$ : 以 `2 L R x y` 的形式给出。输出从坐标 $(x,y)$ 到 $L,L+1,\ldots,R$ 圣诞树中最远的一棵圣诞树的曼哈顿距离。

这里，坐标 $(x_1,y_1)$ 与坐标 $(x_2,y_2)$ 之间的曼哈顿距离定义为 $|x_1-x_2|+|y_1-y_2|$ 。

## 思路

先是发现 E 题有点读不懂，但 F 题一堆过的，所以过来看 F 题。

首先曼哈顿距离有一个经典的套路，就是把绝对值拆成 $\max$，具体来说，假如我们考虑 $(x, y)$ 这个点和某个 $(X_i, Y_i)$ 的距离的话，可以这样：

$$|X_i - x| + |Y_i - y| = \max \begin{cases}  (X_i - x) + (Y_i - y) \\  (X_i - x) - (Y_i - y) \\  -(X_i - x) + (Y_i - y) \\  -(X_i - x) - (Y_i - y)  \end{cases}$$

为啥这是对的？因为 $|X_i - x|$ 和 $|Y_i - y|$ 这两个绝对值都是非负的，而一个绝对值号拆开后的两种情况中，较大的那个肯定是非负的，所以这四个式子里最大的那个就是曼哈顿距离。

我们把带 $i$ 的放在一起整理一下，有：

$$|X_i - x| + |Y_i - y| =\max \begin{cases}  (X_i + Y_i) - (x + y) \\  (X_i - Y_i) - (x - y) \\  (-X_i + Y_i) - (-x + y) \\  (-X_i - Y_i) - (-x - y)  \end{cases}$$

所以本质上我们只需要分别维护区间 $[L,R]$ 里最大的 $X_i + Y_i, X_i - Y_i, -X_i + Y_i, -X_i - Y_i$，然后和 $(x, y)$ 算一下，取这四个结果里的最大值，就是 $[L, R]$ 里离 $(x, y)$ 最远的点的曼哈顿距离了。

由于本题需要支持单点修改，所以可以使用线段树，单点赋值 + 区间 max 即可，复杂度 $O(Q\log N)$。

## 代码

```cpp
#include <bits/stdc++.h>

#define ls (k << 1)
#define rs (k << 1 | 1)

using namespace std;

typedef long long LL;
typedef pair<LL, LL> PLL;

const int N = 2e5 + 10;
const LL INFLL = 1e18;

/*
绝对值拆成 max，维护即可
*/

struct SegmentTree {
    LL tr[4 * N], n;
    
    void pushup(int k) {
        tr[k] = max(tr[ls], tr[rs]);
    }
    
    void build(int l, int r, int k, LL a[]) {
        if (l == r) {
            tr[k] = a[l];
            return;
        }
        
        int mid = (l + r) / 2;
        build(l, mid, ls, a);
        build(mid + 1, r, rs, a);
        
        pushup(k);
    }
    
    void modify(int l, int r, int pos, int val, int k) {
        if (l == r) {
            tr[k] = val;
            return;
        }

        int mid = (l + r) / 2;
        if (pos <= mid) {
            modify(l, mid, pos, val, ls);
        } else {
            modify(mid + 1, r, pos, val, rs);
        }
        pushup(k);
    }
    
    LL query(int l, int r, int ql, int qr, int k) {
        if (ql <= l && r <= qr) {
            return tr[k];
        }
        
        int mid = (l + r) / 2;
        LL res = -INFLL;
        if (ql <= mid) {
            res = query(l, mid, ql, qr, ls);
        }
        if (qr > mid) {
            res = max(res, query(mid + 1, r, ql, qr, rs));
        }
        pushup(k);
        return res;
    }
    
    void init(int sz, LL a[]) {
        n = sz;
        build(1, n, 1, a);
    }
};

SegmentTree tr1, tr2, tr3, tr4;
LL n, q;
LL a[N];

void solve() {
    cin >> n >> q;
    vector<LL> x(n + 1), y(n + 1);
    for (int i = 1; i <= n; i++) {
        cin >> x[i] >> y[i];
    }

    for (int i = 1; i <= n; i++) {
        a[i] = x[i] + y[i];
    }
    tr1.init(n, a);
    for (int i = 1; i <= n; i++) {
        a[i] = x[i] - y[i];
    }
    tr2.init(n, a);
    for (int i = 1; i <= n; i++) {
        a[i] = -x[i] + y[i];
    }
    tr3.init(n, a);
    for (int i = 1; i <= n; i++) {
        a[i] = -x[i] - y[i];
    }
    tr4.init(n, a);

    while (q--) {
        LL op, i, l, r, xx, yy;
        cin >> op;
        if (op == 1) {
            cin >> i >> xx >> yy;
            x[i] = xx;
            y[i] = yy;
            tr1.modify(1, n, i, xx + yy, 1);
            tr2.modify(1, n, i, xx - yy, 1);
            tr3.modify(1, n, i, -xx + yy, 1);
            tr4.modify(1, n, i, -xx - yy, 1);
        } else {
            cin >> l >> r >> xx >> yy;
            LL res = 0;
            res = max({
                tr1.query(1, n, l, r, 1) - (xx + yy),
                tr2.query(1, n, l, r, 1) - (xx - yy),
                tr3.query(1, n, l, r, 1) - (-xx + yy),
                tr4.query(1, n, l, r, 1) - (-xx - yy)
            });
            cout << res << "\n";
        }
    }
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios_base::sync_with_stdio(false);
    cin.tie(0);

    int T = 1;
    // cin >> T;
    while (T--) {
        solve();
    }

    return 0;
}
```

---

### 题解 7：AT_abc437_f

- 作者：Trent900（UID 1145280）
- 发布时间：2025-12-20 22:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gd0bacqk

切比雪夫距离是什么？
# ABC437F
这个不难。考虑给出任意一个点 $(x_2,y_2)$，点 $(x_1,y_1)$ 离它的曼哈顿距离就是
$$
x_1+y_1-x_2-y_2
$$
$$
-x_1+y_1+x_2-y_2
$$
$$
x_1-y_1-x_2+y_2
$$
$$
-x_1-y_1+x_2+y_2
$$
中的最大值。

可以开四棵线段树维护每个点 $(x_1,y_1)$ 的贡献，每次查询点 $(x_2,y_2)$ 只要取**每棵线段树的区间最大值与该点本身对应贡献的和**中最大值即可。
```cpp
#include<bits/stdc++.h>
#define int long long
#define ll __int128
#define double long double
using namespace std;

int sx[]={1,-1,1,-1};
int sy[]={1,1,-1,-1};
int fx[]={-1,1,-1,1};
int fy[]={-1,-1,1,1};

const int N=2e5+7;
struct SGT{
    int val[N<<2];
    #define ls (x<<1)
    #define rs ((x<<1)|1)
    #define mid ((l+r)>>1)
    void push_up(int x){val[x]=max(val[ls],val[rs]);}
    void build(int x,int l,int r,int *arr){
        if(l==r) return val[x]=arr[l],void();
        build(ls,l,mid,arr); build(rs,mid+1,r,arr);
        push_up(x);
    }
    void modify(int x,int l,int r,int q,int k){
        if(l==r) return val[x]=k,void();
        if(q<=mid) modify(ls,l,mid,q,k);
        else       modify(rs,mid+1,r,q,k);
        push_up(x);
    }
    int getmx(int x,int l,int r,int ql,int qr){
        if(ql<=l&&r<=qr) return val[x];
        int res=-1e18;
        if(ql<=mid) res=max(res,getmx(ls,l,mid,ql,qr));
        if(mid<qr)  res=max(res,getmx(rs,mid+1,r,ql,qr));
        return res;
    }
};
SGT Misaka[4];
int n,q,x[N],y[N],in[4][N];

signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    
    cin>>n>>q;
    for(int i=1;i<=n;i++){
        cin>>x[i]>>y[i];
        for(int k=0;k<4;k++) in[k][i]=sx[k]*x[i]+sy[k]*y[i];
    }
    for(int k=0;k<4;k++) Misaka[k].build(1,1,n,in[k]);

    while(q--){
        int opt; cin>>opt;
        if(opt==1){
            int i,x,y; cin>>i>>x>>y;
            for(int k=0;k<4;k++) Misaka[k].modify(1,1,n,i,x*sx[k]+y*sy[k]);
        }
        else{
            int l,r,x,y; cin>>l>>r>>x>>y; int res=0;
            for(int k=0;k<4;k++) res=max(res,Misaka[k].getmx(1,1,n,l,r)+fx[k]*x+fy[k]*y);
            cout<<res<<"\n";
        }
    }
    
    return 0;
}
```

---

### 题解 8：题解：AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 作者：DerRichter（UID 768951）
- 发布时间：2025-12-22 18:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j9atex2g

## 题意
给定二维平面上的 $n$ 个点，每次有两种操作：
- `1 i x y`：将第 $i$ 个点的坐标修改为 $(x, y)$；
- `2 L R x y`：求第 $L$ 个到第 $R$ 个点中，离点 $(x, y)$ 的曼哈顿距离最远的距离。

## 思路
我们将操作二的输入的点定为 $(x_0, y_0)$，则要求的值为：

$$
\max_{L \le i \le R} |x_0 - x_i| + |y_0 - y_i|
$$

不好直接处理。但是关于两个实数 $a, b$，有如下定律：

$$
|a| + |b| = \max \{ a + b, -a + b, a - b, -a - b\}
$$

读者自证不难。

代入上式可知，只需分别求出 $x_i + y_i, x_i - y_i$ 的最值即可。

:::info
```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int MAXN = 2e5 + 10;
const ll INF = 1e18;

struct Node {
  ll mi, mx;
};

struct SegTree {
  Node dat[MAXN << 2], E = {INF, -INF};
  Node comb(const Node &dat1, const Node &dat2) {
    return {min(dat1.mi, dat2.mi), max(dat1.mx, dat2.mx)};
  }
  void update(int root, int l, int r, int pos, ll val) {
    if (l == r) {
      dat[root] = {val, val};
      return;
    }
    int mid = l + r >> 1;
    if (pos <= mid) update(root << 1, l, mid, pos, val);
    else update(root << 1 | 1, mid + 1, r, pos, val);
    dat[root] = comb(dat[root << 1], dat[root << 1 | 1]);
  }
  Node query(int root, int l, int r, int L, int R) {
    if (L <= l && R >= r) return dat[root];
    if (L > r || R < l) return E;
    int mid = l + r >> 1;
    return comb(query(root << 1, l, mid, L, R), query(root << 1 | 1, mid + 1, r, L, R));
  }
} T1, T2;

int n, q;

int main() {
  cin.tie(0)->sync_with_stdio(0);
  cin >> n >> q;
  for (int i = 1, x, y; i <= n; i++) {
    cin >> x >> y;
    T1.update(1, 1, n, i, x + y);
    T2.update(1, 1, n, i, x - y);
  }
  for (int op, x, y; q--; ) {
    cin >> op;
    if (op == 1) {
      int i;
      cin >> i >> x >> y;
      T1.update(1, 1, n, i, x + y);
      T2.update(1, 1, n, i, x - y);
    } else {
      int l, r;
      cin >> l >> r >> x >> y;
      Node res1 = T1.query(1, 1, n, l, r);
      Node res2 = T2.query(1, 1, n, l, r);
      cout << max({res1.mx - x - y, x + y - res1.mi, res2.mx - x + y, -res2.mi - y + x}) << '\n';
    }
  }
  return 0;
}
```
:::

---

### 题解 9：题解：AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 作者：eXquisite_crYstalZ（UID 551673）
- 发布时间：2025-12-22 14:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yhi8bbu8

线段树分别维护区间内 $x_i+y_i,x_i-y_i,-x_i+y_i,-x_i-y_i$ 的最大值对应的四个 $(x_i,y_i)$，即区间内所有点中右上角、右下角、左上角、左下角的四个点。询问的时候只需要和这四个点比较就行。

普通的证明需要拆绝对值，这里写一个比较直观的证明：

设满足 $x_i+y_i$ 最大的点为点 $P$。询问的 $(x,y)$ 为点 $O$。

可以证明不论 $P$ 与 $O$ 的相对位置关系如何，所有在 $O$ 右上方的点与 $O$ 的曼哈顿距离都不超过点 $P$。

1. 首先若 $x+y>x_P+y_P$，$O$ 的右上方不会有点，否则这个点将会成为新的点 $P$。

2. 若 $P$ 在 $O$ 的右上方，所有在 $O$ 右上方的点显然不如点 $P$，因为曼哈顿距离计算方式为 $x_i+y_i-x-y$，而 $P$ 满足 $x_i+y_i$ 最大。

![](https://cdn.luogu.com.cn/upload/image_hosting/o54lthut.png)

3. 若 $P$ 在 $O$ 的左上方，首先要满足 $x+y \le x_P+y_P$，不然就是情况一了。这时候找到一个点 $Q$ 满足在 $O$ 右上方且 $x_Q+y_Q=x_P+y_P$，与情况二同理，所有在 $O$ 右上方的点不如点 $Q$；而且看图能发现 $Q$ 也不如 $P$。

![](https://cdn.luogu.com.cn/upload/image_hosting/l1xlct8t.png)

4. 若 $P$ 在 $O$ 的右下方，此情况与情况三类似。

5. 若 $P$ 在 $O$ 的左下方，被情况一包含。

综上，只需要记录点 $P$，$O$ 右上角的点都不需要看了，其他的三个方向同理，记录 $x_i-y_i,-x_i+y_i,-x_i-y_i$ 最大的三个点即可。

```cpp
#include <cstdio>
#include <iostream>
#include <cstring>
#include <algorithm>

using namespace std;

typedef long long LL;

const int N = 200010;

int n, m;
LL xx[N], yy[N];
struct Node{
    int l, r;
    LL x1, y1;
    LL x2, y2;
    LL x3, y3;
    LL x4, y4;
}tr[N * 4];

void pushup(Node &u, Node &l, Node &r){
    if(l.x1 + l.y1 > r.x1 + r.y1) u.x1 = l.x1, u.y1 = l.y1;
    else u.x1 = r.x1, u.y1 = r.y1;
    if(l.x2 - l.y2 > r.x2 - r.y2) u.x2 = l.x2, u.y2 = l.y2;
    else u.x2 = r.x2, u.y2 = r.y2;
    if(-l.x3 + l.y3 > -r.x3 + r.y3) u.x3 = l.x3, u.y3 = l.y3;
    else u.x3 = r.x3, u.y3 = r.y3;
    if(-l.x4 - l.y4 > -r.x4 - r.y4) u.x4 = l.x4, u.y4 = l.y4;
    else u.x4 = r.x4, u.y4 = r.y4;
}

void Node_pushup(int u){
    pushup(tr[u], tr[u << 1], tr[u << 1 | 1]);
}

void build(int u, int l, int r){
    if(l == r){
        tr[u] = {l, r, xx[l], yy[l], xx[l], yy[l], xx[l], yy[l], xx[l], yy[l]};
        return;
    }
    tr[u] = {l, r};
    int mid = l + r >> 1;
    build(u << 1, l, mid);
    build(u << 1 | 1, mid + 1, r);
    Node_pushup(u);
}

Node query(int u, int l, int r){
    if(tr[u].l >= l && tr[u].r <= r) return tr[u];
    else{
        int mid = tr[u].l + tr[u].r >> 1;
        if(r <= mid) return query(u << 1, l, r);
        else if(l > mid) return query(u << 1 | 1, l, r);
        else{
            Node left = query(u << 1, l, r), right = query(u << 1 | 1, l, r);
            Node res;
            pushup(res, left, right);
            return res;
        }
    }
}

void modify(int u, int i, LL x, LL y){
    if(tr[u].l == i && tr[u].r == i) tr[u] = {i, i, x, y, x, y, x, y, x, y};
    else{
        int mid = tr[u].l + tr[u].r >> 1;
        if(i <= mid) modify(u << 1, i, x, y);
        if(i > mid) modify(u << 1 | 1, i, x, y);
        Node_pushup(u);
    }
}

LL get(LL x1, LL y1, LL x2, LL y2){
    LL res = 0;
    if(x1 > x2) res += x1 - x2;
    else res += x2 - x1;
    if(y1 > y2) res += y1 - y2;
    else res += y2 - y1;
    return res;
}

int main(){
    scanf("%d%d", &n, &m);
    for(int i = 1; i <= n; i++) scanf("%lld%lld", &xx[i], &yy[i]);
    build(1, 1, n);

    while(m--){
        int op;
        scanf("%d", &op);
        if(op == 1){
            int i;
            LL x, y;
            scanf("%d%lld%lld", &i, &x, &y);
            modify(1, i, x, y);
        }else{
            int l, r;
            LL x, y;
            scanf("%d%d%lld%lld", &l, &r, &x, &y);
            Node res = query(1, l, r);
            LL ans = 0;
            ans = max(ans, get(x, y, res.x1, res.y1));
            ans = max(ans, get(x, y, res.x2, res.y2));
            ans = max(ans, get(x, y, res.x3, res.y3));
            ans = max(ans, get(x, y, res.x4, res.y4));
            printf("%lld\n", ans);
        }
    }
    return 0;
}

```

---

### 题解 10：题解：AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 作者：IcyWhisper（UID 844300）
- 发布时间：2025-12-22 13:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/us6cv86r

# 算法确定
首先我们看到 `1 i x y` 和 `2 L R x y` 这个输入的时候，运用第六感，我们就能想到一个神奇的数据结构，线段树！

# 思路
我们使用线段树，但是线段树要维护什么值是个问题，于是我们来从曼哈顿距离入手，推一下曼哈顿距离的公式。

## 公式推导
根据曼哈顿距离公式，$i$ 点和 $j$ 点之间的曼哈顿距离为 $|x_i - x_j| + |y_i - y_j|$，那么我们通过调整绝对值里减数和被减数的位置，就可以消除绝对值。那么我们可以枚举这个绝对值化简后可能的表达式。

消除绝对值后的表达式如下：

$$|x_i - x_j| + |y_i - y_j| = \max((x_i + y_i) - (x_j + y_j), (x_i - y_i) - (x_j - y_j), (-x_i + y_i) - (-x_j + y_j), (-x_i - y_i) - (-x_j - y_j))$$

## 整理
综上所述，我们的线段树需要维护：

$$x + y$$

$$x - y$$

$$-x + y$$

$$-x - y$$

的最大值和最小值，获取答案时，让最大值减最小值就可以消除绝对值。

:::success[ACCODE]
```cpp
#include <iostream>
#include <algorithm>
#include <cstring>

#define int long long

using namespace std ;
struct Node
{
    int l, r ;
    int max1, min1, max2, min2, max3, min3, max4, min4 ;
} ;

const int N = 2e5 + 5, INF = 0x3f3f3f3f3f3f3f3f ;

int n, q, posX[N], posY[N] ;
Node a[N << 2] ;

inline void update(Node& nd, Node dummy)
{
    nd.max1 = max(nd.max1, dummy.max1) ;
    nd.min1 = min(nd.min1, dummy.min1) ;
    nd.max2 = max(nd.max2, dummy.max2) ;
    nd.min2 = min(nd.min2, dummy.min2) ;
    nd.max3 = max(nd.max3, dummy.max3) ;
    nd.min3 = min(nd.min3, dummy.min3) ;
    nd.max4 = max(nd.max4, dummy.max4) ;
    nd.min4 = min(nd.min4, dummy.min4) ;
}

inline void pushup(int u)
{
    a[u].max1 = max(a[u << 1].max1, a[u << 1 | 1].max1) ;
    a[u].min1 = min(a[u << 1].min1, a[u << 1 | 1].min1) ;
    a[u].max2 = max(a[u << 1].max2, a[u << 1 | 1].max2) ;
    a[u].min2 = min(a[u << 1].min2, a[u << 1 | 1].min2) ;
    a[u].max3 = max(a[u << 1].max3, a[u << 1 | 1].max3) ;
    a[u].min3 = min(a[u << 1].min3, a[u << 1 | 1].min3) ;
    a[u].max4 = max(a[u << 1].max4, a[u << 1 | 1].max4) ;
    a[u].min4 = min(a[u << 1].min4, a[u << 1 | 1].min4) ;
}

void build(int u, int l, int r)
{
    a[u].l = l, a[u].r = r ;
    if (l == r)
        a[u].max1 = a[u].min1 = posX[l] + posY[l], 
        a[u].max2 = a[u].min2 = posX[l] - posY[l], 
        a[u].max3 = a[u].min3 = -posX[l] + posY[l], 
        a[u].max4 = a[u].min4 = -posX[l] - posY[l] ;
    else
    {
        int mid = l + r >> 1 ;
        build(u << 1, l, mid), build(u << 1 | 1, mid + 1, r) ;
        pushup(u) ;
    }
}

void modify(int u, int pos, long long x, long long y)
{
    if (a[u].l == a[u].r)
        a[u].max1 = a[u].min1 = x + y, 
        a[u].max2 = a[u].min2 = x - y, 
        a[u].max3 = a[u].min3 = -x + y, 
        a[u].max4 = a[u].min4 = -x - y ;
    else
    {
        int mid = a[u].l + a[u].r >> 1 ;
        if (pos <= mid) modify(u << 1, pos, x, y) ;
        else modify(u << 1 | 1, pos, x, y) ;
        pushup(u) ;
    }
}

Node query(int u, int L, int R)
{
    if (L <= a[u].l && a[u].r <= R)
        return a[u] ;

    Node res ;
    int mid = a[u].l + a[u].r >> 1ll ;    

    res.max1 = res.max2 = res.max3 = res.max4 = -INF ;
    res.min1 = res.min2 = res.min3 = res.min4 = INF ;
    
    if (L <= mid) update(res, query(u << 1, L, R)) ;
    if (mid < R) update(res, query(u << 1 | 1, L, R)) ;
    return res ;
}

inline int OhGodFinally(int L, int R, long long x, long long y)
{
    Node nd = query(1, L, R) ;
    int res = -INF ;
    
    res = max(res, (x + y) - nd.min1) ;
    res = max(res, nd.max1 - (x + y)) ;
    res = max(res, (x - y) - nd.min2) ;
    res = max(res, nd.max2 - (x - y)) ;
    res = max(res, (-x + y) - nd.min3) ;
    res = max(res, nd.max3 - (-x + y)) ;
    res = max(res, (-x - y) - nd.min4) ;
    res = max(res, nd.max4 - (-x - y)) ;
    
    return res ;
}

signed main()
{
	ios::sync_with_stdio(false), cin.tie(0) ;

    cin >> n >> q ;
    for (int i = 1 ; i <= n ; i ++ )
        cin >> posX[i] >> posY[i] ;
    build(1, 1, n) ;
	
    while (q -- )
    {
        int op, x, y, l, r ;

        cin >> op ;
        if (op == 1)
            cin >> l >> x >> y, modify(1, l, x, y) ;
        else if (op == 2)
            cin >> l >> r >> x >> y, cout << OhGodFinally(l, r, x, y) << '\n' ;
    }

	return 0 ;
}
```
:::

---

### 题解 11：题解：AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 作者：reinvnt（UID 1420984）
- 发布时间：2025-12-22 09:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qjlmzh32

## 前言
~~吐槽一下，现在 ABC 真的是越来越水了。~~
## Solution
首先看到这道题是单点修改和区间查询时，聪明的你就该想到线段树了，那我们该维护什么呢？对于 $i$ 和 $j$ 两点，设 $ans$ 表示两者的曼哈顿距离，则 $ans=\max(\{x_i+y_i-x_j-y_j,x_i+y_i+x_j-y_j,x_i+y_i-x_j+y_j,x_i+y_i+x_j+y_j\})$，所以我们可以维护在区间 $[l,r]$ 内，$x_i+y_i$、$x_i-y_i$、$-x_i+y_i$、$-x_i-y_i$ 的最大值，每次查询时将四种情况的值取最大值即可。

这种做法修改时间复杂度都是 $O(\log n)$，总时间复杂度为 $O(q \times \log n)$，可以通过本题。
## Code
[传送门](https://atcoder.jp/contests/abc437/submissions/71909809)

---

### 题解 12：题解：AT_abc437_f [ABC437F] Manhattan Christmas Tree 2

- 作者：wurang（UID 836786）
- 发布时间：2025-12-22 07:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xz3l4fhj

线段树简单题。

看到区间操作，可以确定是线段树，要求区间最大 $\left|X-x_i\right|+\left|Y-y_i\right|$，单点更新。

看见绝对值，考虑拆成最大值（这个互拆很常见），分讨四种情况得：

$$
\left|X-x_i\right|+\left|Y-y_i\right| = \max\left(\left(X + Y\right) + \left(-x_i - y_i\right), \left(X - Y\right) + \left(-x_i + y_i\right),\left(-X + Y\right) + \left(x_i - y_i\right),\left(-X - Y\right) + \left(x_i + y_i\right)\right)
$$

因为 $X$ 与 $Y$ 是常量，不用管，所以只需要维护 $\left(-x_i - y_i\right)$，$\left(-x_i + y_i\right)$，$\left(x_i - y_i\right)$，$\left(x_i + y_i\right)$ 的最大值即可。

:::success[[submission](https://atcoder.jp/contests/abc437/submissions/71863911) & code]
```cpp
#include <bits/stdc++.h>
#define int long long
#define _ 300005
#define ls (p << 1)
#define rs (ls | 1)
#define mid ((t[p].l + t[p].r) >> 1)
using namespace std;

inline int rd(){int x=0,f=1;char ch=getchar();while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}return x*f;}

struct node{int l, r, mx[4];} t[4*_];
inline void push_up(int p){t[p].mx[0] = max(t[ls].mx[0], t[rs].mx[0]);t[p].mx[1] = max(t[ls].mx[1], t[rs].mx[1]);t[p].mx[2] = max(t[ls].mx[2], t[rs].mx[2]);t[p].mx[3] = max(t[ls].mx[3], t[rs].mx[3]);}

void build(int p, int l, int r)
{
    t[p].l = l; t[p].r = r;
    if (l == r)
    {
        int x = rd(), y = rd();
        t[p].mx[0] = -x - y;
        t[p].mx[1] = -x + y;
        t[p].mx[2] = x - y;
        t[p].mx[3] = x + y;
        return;
    }
    build(ls, l, mid);
    build(rs, mid + 1, r);
    push_up(p);
}

void upd(int p, int pos, int x, int y)
{
    if (t[p].l == t[p].r)
    {
        t[p].mx[0] = -x - y;
        t[p].mx[1] = -x + y;
        t[p].mx[2] = x - y;
        t[p].mx[3] = x + y;
        return;
    }
    if (pos <= mid) upd(ls, pos, x, y);
    else upd(rs, pos, x, y);
    push_up(p);
}

int query(int p, int l, int r, int x, int y)
{
    if (l <= t[p].l && t[p].r <= r)
    {
        return max({x + y + t[p].mx[0], x - y + t[p].mx[1], -x + y + t[p].mx[2], -x - y + t[p].mx[3]});
    }
    if(r <= mid) return query(ls, l, r, x, y);
    else if (l > mid) return query(rs, l, r, x, y);
    else return max(query(ls, l, r, x, y), query(rs, l, r, x, y));
}

int n, q, f, i, l, r, x, y;

signed main()
{
    n = rd(), q = rd();
    build(1, 1, n);
    // cout << t[1].mx[0] << " " << t[1].mx[1] << " " << t[1].mx[2] << " " << t[1].mx[3] << "\n";
    while(q--)
    {
        f = rd();
        if(f == 1) i = rd(), x = rd(), y = rd(), upd(1, i, x, y);
        else l = rd(), r = rd(), x = rd(), y = rd(), cout << query(1, l, r, x, y) << "\n";
    }
    return 0;
}
/*
(x + y) + (-x_i - y_i)
(x - y) + (-x_i + y_i)
(-x + y) + (x_i - y_i)
(-x - y) + (x_i + y_i)
*/
```
:::

---

