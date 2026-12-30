# AT_abc449_e [ABC449E] A += v

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 倍增, 二分, 平衡树, 树状数组, 前缀和, 离线处理
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc449_e

## 题目描述

给定整数 $N, M$ 和一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$，序列中每个元素都在 $1$ 到 $M$ 之间（包含 $1$ 和 $M$）。

对这个整数序列 $A$ 重复执行如下操作 $10^{100}$ 次：

- 记 $v$ 为 $1$ 到 $M$ 中，在 $A$ 中出现次数最少的整数。如果存在多个这样的 $v$，取最小的那个。然后将 $v$ 加到 $A$ 的末尾。

有 $Q$ 个询问。第 $i$ 个询问给定整数 $X_i$，请你在执行操作 $10^{100}$ 次之后，输出 $A_{X_i}$ 的值。

## 输入格式

输入从标准输入给出，格式如下：

> $N$ $M$  
> $A_1$ $A_2$ $\ldots$ $A_N$  
> $Q$  
> $X_1$  
> $X_2$  
> $\vdots$  
> $X_Q$

## 输出格式

输出 $Q$ 行。

第 $i$ 行输出第 $i$ 个询问的答案。

## 样例

### 样例输入 #1

```text
3 3
1 1 2
8
1
2
3
4
5
6
7
8
```

### 样例输出 #1

```text
1
1
2
3
2
3
1
2
```

### 样例输入 #2

```text
7 30
20 26 3 14 4 4 9
10
31
9
21
23
97
99
30
79
57
3
```

### 样例输出 #2

```text
30
2
18
21
7
9
29
19
27
3
```

## 提示

### 样例解释 1

初始时，$A=(1,1,2)$。每次操作后，$A$ 的变化如下：

- 第一次操作：$A$ 中 $1,2,3$ 的出现次数分别为 $2,1,0$，所以 $v=3$，将 $v$ 加入 $A$ 末尾，$A=(1,1,2,3)$。
- 第二次操作：$A$ 中 $1,2,3$ 的出现次数分别为 $2,1,1$，所以 $v=2$，将 $v$ 加入 $A$ 末尾，$A=(1,1,2,3,2)$。
- 第三次操作：$A$ 中 $1,2,3$ 的出现次数分别为 $2,2,1$，所以 $v=3$，将 $v$ 加入 $A$ 末尾，$A=(1,1,2,3,2,3)$。
- $\vdots$

重复很多次后，$A$ 变为 $A=(1,1,2,3,2,3,1,2,\ldots)$。

### 约束条件

- $1\le N,M\le 5\times 10^5$
- $1\le A_i \le M$
- $1\le Q\le 2\times 10^5$
- $1\le X_i \le 10^{18}$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 20 篇，已抓取 20 篇）

### 题解 1：题解：【ABC449】E - A += v

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-03-14 22:24
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/ytitalgu

# 题解：【ABC449】E - A += v

题面：[【ABC449】E - A += v](https://atcoder.jp/contests/abc449/tasks/abc449_e)。

## 题目简述

给定整数 $N, M$ 和一个长度为 $N$ 的整数序列 $A = (A_1, A_2, \ldots, A_N)$，其中每个元素都在 $1$ 到 $M$ 之间（包含两端）。

对该整数序列 $A$ 执行以下操作 $10^{100}$ 次：

- 令 $v$ 为 $1$ 到 $M$ 之间的整数，它在 $A$ 中出现次数最少。如果有多个这样的 $v$，则取其中最小的一个。然后将 $v$ 追加到 $A$ 的末尾。

你将获得 $Q$ 个查询。第 $i$ 个查询给出一个整数 $X_i$，要求找出在执行 $10^{100}$ 次操作后，$A_{X_i}$ 的值。

### 数据范围

- $1 \leq N, M \leq 5 \times 10^5$；

- $1 \leq A_i \leq M$；

- $1 \leq Q \leq 2 \times 10^5$；

- $1 \leq X_i \leq 10^{18}$。

## 解题思路

**关键点：经过无限次操作后，序列会进入周期为 $M$ 的循环（$1, 2, \cdots, M$ 重复）。** 

解释：当所有数出现次数相同时，下一次会选最小的数，让它次数多1；接下来就是剩余数里面最小的那个，依此类推，从而形成 $1 \sim M$ 的循环。初始不平衡在一定次数以后会消失，后续序列就会进入这个周期。

得到了这个关键点，问题就变得简单了，但是因为一开始每个数字出现次数不一样，所以前面几个新加的数字跟这个循环存在偏移。查询的时候，如果问的位置不在初始数列里，就算一下它偏移了多少，然后在循环里找到对应的数字。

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

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    int n, m;
    cin >> n >> m;
    vector<ll> a(n + 1); // 编码：(当前出现次数) * m + 数值
    vector<ll> b(n + 1); // 原始值
    vector<ll> c(m + 1); // 出现次数
    for (int x, i = 1; i <= n; i++) {
        cin >> x; // 出现次数越少、数值越小的数字，编码值越小
        a[i] = ll(c[x]) * m + x, b[i] = x, c[x]++;
    }
    sort(a.begin() + 1, a.end());
    for (int i = 1; i <= n; i++) {
        a[i] -= i; // 现在代表：当新添加的元素数量达到这个值时，排序位置在 i 之前的元素的影响将被“覆盖”
    }
    int times;
    cin >> times;
    while (times--) {
        ll k;
        cin >> k;
        if (k <= n) { // 在原序列里
            cout << b[k] << endl;
        } else { // 二分查找边界值
            k += (lower_bound(a.begin() + 1, a.end(), k - n) - a.begin() - 1 - n);
            cout << (k - 1) % m + 1 << endl;
        }
    }
    return 0;
}
```
:::

## 参考资料

本题解在以下**一个方面**参考了资料：

1. “题目简述”部分，参考 Vjudge 由 LLM（gpt-4.1-mini）翻译的[题面](https://vjudge.net/problem/AtCoder-abc449_e#author=GPT_zh)。

## 附录

感谢你看到了这里，不过能不能留下一个点赞、收藏、评论和关注呢？非常感谢。

---

### 题解 2：题解：AT_abc449_e [ABC449E] A += v

- 作者：guoguo160（UID 1128559）
- 发布时间：2026-03-17 22:27
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/dw01i0ts

# ABC449E 题解

## 题意

注意观察，题目的意思是选取 $1$ 到 $m$ 中，出现次数最小的数，不是说序列中出现的次数最小的数。

## 分析

我们考虑把数字用它的次数作为它的值，列出一张图表，这里以样例一作为示例。

![](https://raw.gitcode.com/guoguo160/PicUpload/raw/main/Pic2/20260317220856893.png)

最后，我们会不断轮换添加 $1$ 到 $3$。

相当于是，我们先轮换加入 $3$ 直到 $3$ 的出现次数等于 $2$ 的出现次数为止。

然后，我们轮换加入 $2$ 和 $3$ 直到 $2$ 和 $3$ 的次数不是最小了的为止，也就是等于 $1$ 的次数时停下。

最后轮换加入 $1$ 到 $3$。

也就是我们可以把这个单个加入的过程转化为一个一个序列加入末尾的形式。

目前的问题就转化成了，我们怎么维护这个末尾加入的序列。

因为题目中说，如果次数相等，那么选取值最小的，所以我们维护的末尾加入的序列是需要单调递增的。

我们考虑朴素暴力做法如下方代码，毕竟是暴力，比较好懂。

```cpp
#include <bits/stdc++.h>

#define int long long 

#define PII pair<int, int>

#define mkp make_pair

using namespace std;

const int N = 5e5 + 10;

vector<PII> ask;
int answer[N];
int n, m, q;
set<PII> st_un; 
int tot_sz;
set<int> nw;
int a[N];
int cnt[N];

signed main() {
    cin >> n >> m;
    for (int i = 1; i <= n; ++i) {
        cin >> a[i];
        cnt[a[i]]++;
    }
    for (int i = 1; i <= m; ++i) {
        st_un.insert(mkp(cnt[i], i));
    }
    cin >> q;
    for (int i = 1; i <= q; ++i) {
        int qr;
        cin >> qr;
        ask.push_back(mkp(qr, i));
    }
    sort(ask.begin(), ask.end());
    int t_t = 0, pos = n;
    while (t_t < ask.size() && ask[t_t].first <= n) {
        answer[ask[t_t].second] = a[ask[t_t].first];
        t_t++;
    }
    while (t_t < ask.size()) {
        while (!st_un.empty() && (*(st_un.begin())).first == tot_sz) {
            nw.insert((*(st_un.begin())).second);
            st_un.erase(st_un.begin());
        }
        if (st_un.size() == 0) {
            vector<int> arr;
            arr.push_back(0);
            while (!nw.empty()) {
                arr.push_back(*nw.begin());
                nw.erase(nw.begin());
            }
            while (t_t < ask.size()) {
                int rr = ask[t_t].first - pos;
                rr %= m;
                if (rr == 0) rr = m;
                answer[ask[t_t].second] = arr[rr]; 
                t_t++;
            }
            break;
        }
        else {
            tot_sz++;
            int orig = pos;
            pos += nw.size();
            vector<int> arr;
            arr.push_back(0);
            auto it = nw.begin();
            while (it != nw.end()) {
                arr.push_back(*it);
                it++;
            }
            while (t_t < ask.size() && ask[t_t].first <= pos) {
                answer[ask[t_t].second] = arr[ask[t_t].first - orig];
                t_t++;
            }
        }
    }
    for (int i = 1; i <= q; ++i) {
        cout << answer[i] << "\n";
    }
    return 0;
}
```

显然，它会超时。

我们考虑这个算法到底慢在哪里。

慢在一次一次的拷贝中。

这是因为我们选用的 set 不支持单点访问。

所以，我们需要换一个数据结构。

这个数据结构，支持单点插入，单点查询，还要维护一个有序数列。

平衡树就可以维护。

当然，也可以用值域树状数组还有二分来维护。

这里采用 fhq-treap 实现。

## Code

```cpp
#include <bits/stdc++.h>

#define int long long 

#define PII pair<int, int>

#define mkp make_pair

using namespace std;

const int N = 5e5 + 10;

struct Node {
    int val, ord;    // 值和虚拟值
    int lson, rson;  // 左儿子和右儿子
    int sz;          // 子树大小
    Node() { val = ord = lson = rson = sz = 0; }
};

Node z[N];  // 这是一棵树
int tree_root;   // 根节点
int node_cnt;
mt19937 rnd(time(0));

void update(int now) { 
    z[now].sz = z[z[now].lson].sz + z[z[now].rson].sz + 1; 
}

int genrand() {
    return 1ll * ((1ll * rnd() % 998244353) ^ 20121014) * 1919812 % 1000000007;
}

int newnode(int val) {
    ++node_cnt;
    z[node_cnt].sz = 1;
    z[node_cnt].val = val;
    z[node_cnt].lson = z[node_cnt].rson = 0;
    z[node_cnt].ord = genrand();
    return node_cnt;
}

void split(int root, int key, int& lroot, int& rroot) {
    if (root == 0) {
        lroot = rroot = 0;
        return;
    }
    if (z[root].val <= key) {
        // 左子节点小于等于key
        lroot = root;
        split(z[root].rson, key, z[lroot].rson, rroot);
        update(lroot);
    } else {
        // z[root].val > key
        //  说明右子节点都可以
        rroot = root;
        split(z[root].lson, key, lroot, z[rroot].lson);
        update(rroot);
    }
}

int merge(int lroot, int rroot) {
    //合并ltree 和 rtree，保证 lroot 的值小于 rroot的值
    if (lroot == 0 || rroot == 0) {
        return lroot ^ rroot;//返回整颗子树
    }
    if (z[lroot].ord < z[rroot].ord) {
        //注意我们维护的是小根堆 所以 rroot 在 lroot 的右下方
        z[lroot].rson = merge(z[lroot].rson, rroot); //把右下方和右树合并
        update(lroot);
        return lroot;
    }
    else {
        //z[lroot].ord > z[rroot].ord
        // 注意我们维护的是小根堆，所以 lroot在 rroot的左下方。因此左树被合并到 root.lson上（即z[r].val < z[ltree_rtre] .ord)中...以此类推......然后更新节点
        z[rroot].lson = merge(lroot, z[rroot].lson);
        update(rroot);
        return rroot;
    }
}

void insert(int val) {
    //插入
    int x, y;
    split(tree_root, val, x, y);
    tree_root = merge(merge(x, newnode(val)), y);
}

void del(int val) {
    //删除值为 val 的元素
    int x, y, tree3;
    split(tree_root, val, x, tree3);
    split(x, val - 1, x, y); //现在 y 树中所有节点都等于 val
    y = merge(z[y].lson, z[y].rson);
    tree_root = merge(merge(x, y), tree3);
}

int getrank(int val) {
    //查询 val 的排名
    int x, y;
    split(tree_root, val - 1, x, y);
    int ans = z[x].sz + 1;
    tree_root = merge(x, y);//合并
    return ans;
}

int getval(int rnk) {
    //查询排名为 rnk 的东西是是什么
    int now = tree_root;
    while (now) {
        if (rnk == z[z[now].lson].sz + 1) {
            //排名刚好是左儿子加上 1，说明就是这里
            return z[now].val;
        }
        if (rnk <= z[z[now].lson].sz) {
            //说明在左儿子内部
            now = z[now].lson;
        }
        else {
            //说明在右儿子内部
            rnk -= (z[z[now].lson].sz + 1);
            now = z[now].rson;
        }
    }
    return 0;
}

int prv(int val) {
    //查询前驱
    int x, y;
    split(tree_root, val - 1, x, y);
    int now = x;
    while (now && z[now].rson) {
        now = z[now].rson;
    }
    tree_root = merge(x, y);
    return z[now].val;
}

int nxt(int val) {
    int x, y;
    split(tree_root, val, x, y);
    int now = y;
    while (now && z[now].lson) {
        now = z[now].lson;
    }
    tree_root = merge(x, y);
    return z[now].val;
}

vector<PII> ask;
int answer[N];
int n, m, q;
set<PII> st_un; 
int tot_sz;
set<int> nw;
int a[N];
int cnt[N];

signed main() {
    cin >> n >> m;
    for (int i = 1; i <= n; ++i) {
        cin >> a[i];
        cnt[a[i]]++;
    }
    for (int i = 1; i <= m; ++i) {
        st_un.insert(mkp(cnt[i], i));
    }
    cin >> q;
    for (int i = 1; i <= q; ++i) {
        int qr;
        cin >> qr;
        ask.push_back(mkp(qr, i));
    }
    sort(ask.begin(), ask.end());
    //开始处理询问
    int t_t = 0, pos = n;
    while (t_t < ask.size() && ask[t_t].first <= n) {
        answer[ask[t_t].second] = a[ask[t_t].first];
        t_t++;
    }
    while (t_t < ask.size()) {
        while (!st_un.empty() && (*(st_un.begin())).first == tot_sz) {
            insert((*(st_un.begin())).second);
            st_un.erase(st_un.begin());
        }
        if (st_un.size() == 0) {
            while (t_t < ask.size()) {
                //处理t_t的位置
                int rr = ask[t_t].first - pos;
                rr %= m;
                if (rr == 0) rr = m;
                answer[ask[t_t].second] = getval(rr); 
                t_t++;
            }
            break;
        }
        else {
            tot_sz++;
            int orig = pos;
            pos += (m - st_un.size());
            while (t_t < ask.size() && ask[t_t].first <= pos) {
                answer[ask[t_t].second] = getval(ask[t_t].first - orig);
                t_t++;
            }
        }
    }
    for (int i = 1; i <= q; ++i) {
        cout << answer[i] << "\n";
    }
    return 0;
}
```

---

### 题解 3：我讨厌 UB 以及我喜欢树状数组

- 作者：long__long（UID 1164409）
- 发布时间：2026-03-17 23:53
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/t86qsm4s

禁食后人，一个赋值的式子左边修改的变量不能在右边出现！！！即不能写出
```cpp
a[++cnt]=a[cnt-1]
```
状物，这样本地测没问题但交到 AT 上会爆炸。于是我首次达成 ABC 只过四题成就。

回到正题。我们观察发现，添加的数可以按照各数字的出现次数分成一些段，每段是很多次循环，并且循环节是递增的且越来越长，每段的循环节比前面多一些数。

这样说可能不好理解，那我们举个例子。例如 $1,2$ 出现了 $0$ 次，$3,4$ 出现了 $2$ 次，$5$ 出现了 $5$ 次，那么我们就可以将添加的数分成 $3$ 段，第一段是 $1,2,1,2$，第二段是 $1,2,3,4,1,2,3,4,1,2,3,4$，第三段是 $1,2,3,4,5,1,2,3,4,5,1,2,...$

我们要求添加的数中的第 $x$ 个，就可以先找到它在哪一段，假设它在这一段中是第 $y$ 个，这一段的循环节长度为 $l$，那么我们就是要找到这一段的循环节中第 $((y-1)\bmod l)+1$ 小的数。

在哪一段很好找，因为每一段的长度我们都是可以算的。对于后面这个问题，我们可以将询问排序，这样就转化成动态维护一个集合，支持插入和查询第 $k$ 小。平衡树太难打了，我们选择权值树状数组。

很容易想到二分找第一个前缀和大于等于 $k$ 的下标，不过我们有更好的选择，那就是倍增。观察到倍增时是从前往后枚举二进制位，减去 $\mathrm{lowbit}$ 就恰好是上一次倍增到的位置，于是便不需要调用查询函数，直接访问树状数组就行了，省去一个 $\log$。

虽然这题代码实现也有些细节，但还是照例不想放。

题外话：本来觉得这题没有蓝，结果我题解居然写了这么多，那蓝也挺合理。

---

### 题解 4：线段树 不是我害了你 而是这平衡树害了你啊

- 作者：Daybreak_Firefly（UID 1053726）
- 发布时间：2026-03-16 11:11
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1sr7thrz

线段树数组开小，吃了发罚时，写多平衡树再写线段树真的很便秘。

首先玩玩样例可以大概得到一个序列变化的规律：
- 将所有次数最少的数，不断轮回，与此同时次数最少的数的个数会变多。

记录此时 $j$ 为次数最少的数的个数，记录 $\text{sum}(j)$ 为：为了达到这个 $j$ 所需要的序列长度。

显然 $k$ 越大，$j$ 越大。所以可以离线处理，将 $k$ 从小到大排序。

目前的 $k$ 包含了 $j$ 个数，我们需要得到这 $j$ 个数第 $\left( k - \text{sum}(j) \right) \bmod j$ 小的数作为答案，显然可以开个线段树维护。

记得 $k \le n$ 时特判，其实也可以写二分和主席树在线完成。

---

### 题解 5：题解：[ABC449E] A += v

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-03-14 21:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vmnlmhyq

AtCoder Beginning Contest 449 之原题大赛：[CF1181D](https://www.luogu.com.cn/problem/CF1181D)。

有一个显然的性质，手玩就可以发现：后面添加的数，第一轮加入**所有出现次数为 $0$ 的数**，第二轮加入**所有出现次数不超过 $1$ 的数**，直到一轮加入了所有数后，每一轮加入**一整个 $A$ 数组**。每一轮加入的那些数从小到大加入。

其实做到这就做完了。我们可以用 vector 存下**出现次数为 $i$ 的数** 的集合 $f_i$，此时我们只需要维护一个神秘的数据结构 $S$，使得它可以快速处理**出现次数不超过 $i$ 的数** 的集合。

但是直接处理复杂度飞起来，于是考虑离线下来排序，这样只需要一个 $S$ 了，然后按照题目模拟即可。

但现在要考虑 $S$ 怎么处理了。它要做两个事情：

- 插入一个数。
- 查询第 $k$ 小。

这砸平衡树就可以了。但是有个东西叫 [pbds](https://oi-wiki.org/lang/pb-ds/tree/)，可以省一堆码量。

:::success[Code]

```cpp
#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
using namespace std;
using namespace __gnu_pbds;
typedef long long ll;

tree <int, null_type, less <int>, rb_tree_tag, tree_order_statistics_node_update> v;

int n, m, q, a[500010];
pair <ll, int> qu[200010];	// 离线询问 
int ans[200010];
vector <int> f[500010];
int tot = 0, c[500010];
// tot: 出现次数最大值     c[i]: i 的出现次数 

int main() {
	cin >> n >> m;
	for (int i = 1 ; i <= n ; i++) cin >> a[i], c[a[i]]++;
	for (int i = 1 ; i <= m ; i++)
		tot = max(tot, c[i]), f[c[i]].push_back(i);
	cin >> q;
	for (int i = 1 ; i <= q ; i++)
		cin >> qu[i].first, qu[i].second = i;
	sort(qu + 1, qu + q + 1);
	ll t = n, l = 0;
	for (int i = 1 ; i <= q ; i++) {
		if (qu[i].first <= n) {		// 如果查询原 A[i] 
			ans[qu[i].second] = a[qu[i].first];
			continue;
		}
		while (l <= tot && t < qu[i].first) {
			// 一直插入，直到 A 元素个数大于等于此次查询下标 
			for (auto x : f[l]) v.insert(x);
			t += v.size(), ++l;
		}
		if (t < qu[i].first)	// n 个数全放进去了 
			ans[qu[i].second] = (qu[i].first - t - 1) % m + 1;
		else ans[qu[i].second] = *v.find_by_order(qu[i].first - (t - v.size() + 1));
	}
	for (int i = 1 ; i <= q ; i++) cout << ans[i] << endl;
	return 0;
}
```

:::

---

### 题解 6：题解：AT_abc449_e [ABC449E] A += v

- 作者：Karieciation（UID 688417）
- 发布时间：2026-03-18 11:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8kzyl8hk

# 思路

我们换句话描述一下它的放数方式：

- 首先，放入出现过 $0$ 的数；
- 其次，放入只出现过 $1$ 次的数；
- ……
- 放入只出现过 $10^{100}-1$ 次的数。

我们发现对于一个数来说，在最开始只能最多放入 $n$ 次，我们再次转化：

- 首先，放入出现过 $0$ 的数；
- 其次，放入只出现过 $1$ 次的数；
- ……
- 放入只出现过 $n-1$ 次的数；
- 依次放入 $1,~2,~3,~\dots,~m$，重复 $10^{100}-n$ 次。

看到这里，我们就应该想到这道题需要离线处理，因为后面的操作对之前的操作有继承性，设 $i$ 出现了 $cnt_i$ 次， 对于数 $i$，从第 $cnt_i+1$ 次插入开始就会一直留在刚刚插入的数的序列中，显然根据题意，我们要求刚刚插入的数的序列升序。

我们维护一个当前序列的长度 $p$，判断对于一个数而言是否在我们需要特殊处理的区间中，对于具体找出这个位置的数，我们维护一个长度为 $m$ 树状数组，对于第 $i$ 个位置的前缀和为截止到第 $i$ 个位置时在刚刚插入的数的序列中的位置，序列从 $1$ 开始编号，如果 $i$ 不在序列，前缀和要求与 $i-1$ 相等，这样我们就可以通过树状数组上二分得出当前位置确切的数值。


# $Code$
```cpp
#include <cstdio>
#include <algorithm>
#include <vector>
#define ll unsigned long long
#define ui unsigned int
#define N 500005
using namespace std;
const ui _2[19]= { 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536, 131072, 262144 } ;
template<typename T> void read(T& x) {
	x=0;
	char ch=getchar();
	while(ch<'0'||ch>'9')
		ch=getchar();
	while(ch>='0'&&ch<='9')
		x=(x<<3)+(x<<1)+(ch&15), ch=getchar();
}
template<typename T, typename... Args> void read(T& x, Args&... args) {
	read(x);
	read(args...);
}
template<typename T> void write(T x) {
	if(x==0) {
		putchar('0');
		return ;
	}
	ui a[25], t=0;
	while(x)
		a[++t]=x%10, x/=10;
	while(t)
		putchar(a[t--]|48);
}
ui n, m, a[N], q, j, cnt[N], f[N], ans[N], g[N], lgm;
ll x[N], p;
vector<ui> G[N];
void update(ui i) {
	for(; i<=m; i+=(i&-i))
		++f[i];
}
ui getsum(ui i) {
	ui res=0;
	while(i)
		res+=f[i], i-=(i&-i);
	return res;
}
bool cmp(ui a, ui b) {
	return x[a]<x[b];
}
int main() {
	read(n, m);
	p=n, q=m;
	while((q>>=1))
		++lgm;
	for(ui i=1; i<=n; ++cnt[a[i++]])
		read(a[i]);
	for(ui i=1; i<=m; ++i)
		G[cnt[i]].push_back(i);
	read(q);
	for(ui i=1; i<=q; g[i]=i, ++i)
		read(x[i]);
	sort(g+1, g+1+q, cmp);
	for(ui k=1; k<=q; ++k) {
		ui i=g[k];
		if(x[i]<=n)
			ans[i]=a[x[i]];
		else {
			while(true) {
				if(p>=x[i]) {
					ui M=getsum(m);
					ui w=M+x[i]-p;
					ui k=_2[lgm], s=0, t=lgm, l;
					while(t--) {
						if(k>m || f[k]+s>w)
							k-=_2[t];
						else if(f[k]+s<w)
							s+=f[k], k+=_2[t];
						else
							l=k, k-=_2[t];
					}
					if(f[k]+s==w)
						l=k;
					ans[i]=l;
					break;
				}
				if(j<=n) {
					for(ui t : G[j])
						update(t);
					++j;
					p+=getsum(m);
				}
				else {
					ans[i]=(x[i]-p-1)%m+1;
					break;
				}
			}
		}
	}
	for(ui i=1; i<=q; ++i)
		write(ans[i]), putchar('\n');
	return 0;
}
```

---

### 题解 7：题解：AT_abc449_e [ABC449E] A += v

- 作者：#SUSPENDED#（UID 757647）
- 发布时间：2026-03-16 21:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s9gzicr2

## 前情提要
太恶心了，根本想不到 DS 做法，于是我就对着这个神秘的做法条了 $\text{1.5h}$，还吃了 $3$ 发罚时，最终导致 ABCE 遗憾离场。

膜拜 DS 做法大佬。

实测最慢 $\text{235ms}$，不喜勿喷。
## 题意简述
给出一个初始长度为 $N$ 的序列 $A$（$1 \le A_i \le M$）。然后对 $A$ 做 $10^{100}$ 次操作。
- 每次操作，首先需要找到 $1 \sim M$ 的一个值 $v$，要求 $v$ 在 $A$ 中出现次数最少（如果有多个这样的 $v$，那么取最小的那一个）。然后将 $v$ 添加到序列的末尾。

询问 $Q$ 次，每次给出一个 $X_i$，问操作后 $A_{X_i}$ 是多少。

- $1 \le N, M \le 5 \times 10^5$，$1 \le Q \le 2 \times 10^5$，$1 \le X_i \le 10^{18}$。
## 温馨提示
注意 $X_i$ 的数据范围，所以不开 ____ ____ 见 __。
## 前置知识
- [计数排序](https://oi-wiki.org/basic/counting-sort/)
- 实现上会用到 $\text{pair}$ 的比较规则，就是先前再后。
## 正题开始
记 $cnt_x$ 表示 $x$ 在当前的 $A$ 中有多少个。

题目要求操作非常多次，我们不可能直接模拟，于是我们尝试找规律，发现当 $cnt_1 = cnt_2 = \cdots = cnt_M$ 时，会一直重复 $+ 1$ 一直到 $+ M$（即 $+ 1, + 2, \cdots, + M, + 1, + 2, \cdots, + M, \cdots$）。  
于是当 $X_i \le N$ 或者 $X_i \ge K$ 时显然可求（$K$ 是第一个陷入循环的下标）。

于是现在的任务变成了求 $K$ 和 $N < X_i < K$ 的答案。

考虑模拟加数的过程。  
假设升序排序后的 $cnt$ 为 $now$，对应的下标为 $pos$。
- 那么，首先操作会一直增加 $pos_1$，直到 $now_1 = now_2$ 为止。
- 然后，操作会反复从小到大增加 $pos_1$ 和 $pos_2$（即 $pos_1 < pos_2$ 时先增加 $pos_1$ 再增加 $pos_2$，$pos_1 > pos_2$ 时反过来），直到 $now_1 = now_2 = now_3$ 为止。
- 再然后，操作会反复从小到大增加 $pos_1 \sim pos_3$，直到 $now_1 = now_2 = now_3 = now_4$ 为止。
- $\cdots$
- 最终，$now_1 = now_2 = now_3 = \cdots = now_M$。这意味着 $cnt_1 = cnt_2 = \cdots = cnt_M$（容易发现加数过程中 $now$ 单调性不变），于是就陷入了最开始的循环。

直接模拟是不行的，因为 $pos_i$ 是按顺序插入的，直接维护的时间复杂度为平方级。还需要找性质。

我们发现，$cnt_1 \sim cnt_M$ 最多有 $\sqrt{N}$ 量级的取值。

::::info
如何证明？

我们知道两点，一是 $\sum cnt_i = n$，二是 $cnt_i \ge 0$ 且 $cnt_i$ 是整数。

那么，根据贪心性质，我们有 $cnt_i$ 越小越好，因为一个 $cnt_i$ 越大，剩下的 $cnt_i$ 就越向 $0$ 集中。

那么 $cnt_i$ 一定有 $0, 1, 2, 3, \cdots, mx$，易知在上述策略下 $mx$ 是 $\sqrt{N}$ 量级的，于是 $cnt_i$ 最多有 $\sqrt{N}$ 量级的取值。
::::

于是我们考虑对相同的 $now_i$ 统一进行“上浮”的处理，效率会提升很多。
## 实现方法
离线询问，对 $cnt_i$ 和 $X_i$ 升序排序。

记 $P$ 为当前上浮的有 $now_1 \sim now_P$，$lev$ 记录当前的 $now_P$（因为我们不可能一个一个增加 $now$），$K$ 表示当前的步数。
- 如果 $X_i \le N$，直接输出即可。
- 否则我们可以计算出上浮多少层，直接上浮即可（插入序列的处理在后文中会提到）。更新 $P$、$lev$ 和 $K$。
- 如果 $X_i \le K$，那么结果 $O(1)$ 可求。
- 否则 $X_i$ 已经陷入到无限循环当中，结果 $O(1)$ 可求。

如何维护当前的插入序列（有序的 $pos$）？  
只需要在批量增加（改变 $P$）的时候统一做一次计数排序即可。
## 时间复杂度
- $O((Q + M) \times \sqrt{N})$。
## 空间复杂度
- $O(N + M + Q)$。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;

#define EOL '\n'
#define int long long
#define double long double
#define sqrt sqrtl

int arr[500010], cnt[500010], ans[200010], inloop[500010];
pair<int, int> blk[500010];
bool box[500010];

signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(NULL);
	cout.tie(NULL);
	int n, m;
	cin >> n >> m;
	for (int i = 1; i <= n; ++i)
	{
		cin >> arr[i];
		++cnt[arr[i]];
	}
	for (int i = 1; i <= m; ++i)
	{
		blk[i] = make_pair(cnt[i], i);
	}
	sort(blk + 1, blk + m + 1);
	vector<pair<int, int>> queries;
	int q;
	cin >> q;
	for (int i = 1; i <= q; ++i)
	{
		int x;
		cin >> x;
		queries.push_back(make_pair(x, i));
	}
	sort(queries.begin(), queries.end());
	int k = n, p = 0, lev = 0;
	for (pair<int, int> query: queries)
	{
		int x = query.first, i = query.second;
		if (x <= n)
		{
			ans[i] = arr[x];
			continue;
		}
		while (x > k && p < m)
		{
			while (p < m && x > k + p * (blk[p + 1].first - lev))
			{
				k += p * (blk[p + 1].first - lev);
				++p;
				lev = blk[p].first;
				inloop[p] = blk[p].second;
			}
			fill(box + 1, box + m + 1, false);
			for (int i = 1; i <= p; ++i)
			{
				box[inloop[i]] = true;
			}
			for (int i = 1, j = 0; i <= m && j < p; ++i)
			{
				if (box[i])
				{
					inloop[++j] = i;
				}
			}
			if (p == m)
			{
				break;
			}
			int u = (x - k + p - 1) / p;
			lev += u;
			k += p * u;
		}
		if (x <= k)
		{
			ans[i] = inloop[p - (k - x)];
		}
		else
		{
			ans[i] = (x - k) % m;
			if (!ans[i])
			{
				ans[i] = m;
			}
		}
	}
	for (int i = 1; i <= q; ++i)
	{
		cout << ans[i] << EOL;
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc449_e [ABC449E] A += v

- 作者：IcyDragon（UID 1178907）
- 发布时间：2026-03-16 13:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ueilcr9r

## 思路

树状数组 + 二分。

这题的操作可以视为每次将数量并列最少的 $k$ 个整数按从小到大的顺序加入序列末尾（$k$ 次操作），然后它们的出现次数就都 $+1$ 了。

然后重复执行以上操作，直到所有整数的出现次数相同，之后的操作就是将 $1 \sim M$ 中的每个数加入 $A$ 了。

考虑离线处理，把所有操作按查询的下标排序，分三个类型：

1. $X_i \le N$ 的询问，直接得到答案；
2. $X_i > N$ 且 $X_i$ 是在所有整数的出现次数相同之前加入序列的；
3. $X_i$ 是在所有整数的出现次数相同之后加入序列的，直接就是简单的找规律。

我们按顺序处理即可。

1、3 类型的询问很简单，第 2 类型的询问这样处理：

由于每个整数的出现次数不超过 $N$ 次，多以我们枚举出现次数为 $0 \sim N-1$ 的数字，每次直接模拟把它们的出现次数 $+1$。

假设在这之前，我们已经将 $A$ 的长度变成了 $N'$，且这一次有 $k$ 个整数出现次数并列最小，那么这轮结束后，$A$ 的长度将会变成 $N' + k$，我们便可以解决所有 $X_i \le N'+k$ 的询问。

我们可以用树状数组来维护计数数组，记录每个出现过的次数，然后再树状数组上二分找到第 $t$ 小值。

## 代码

[记录](https://atcoder.jp/contests/abc449/submissions/74139790)

```cpp
#include<iostream>
#include<algorithm>
#include<vector>
using namespace std;

typedef long long lld;

template<typename Type>
struct BIT{
	int t[500100],n=500000;
	int lowbit(int x){
		return x & -x;
	}
	void add(int x,int k){
		for(; x <= n; x += lowbit(x)){
			t[x] += k;
		}
	}
	int query(int x){
		int s = 0;
		for(; x >= 1; x -= lowbit(x)){
			s += t[x];
		}
		return s;
	}
	int find(int x){
		int l=0,r=500001,m;
		while(l+1 < r){
			m = l+r>>1;
			if(query(m) >= x){
				r = m;
			}else{
				l = m;
			}
		}
		return r;
	}
};
struct Query{
	lld x;
	int id;
	bool operator < (const Query& o) const {
		return x < o.x;
	}
}q[500100];
int a[500100],c[500100],ans[500100];
vector<int> b[500100];
BIT<int> t;

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int n,m,k,_t;
	cin>>n>>m;
	for(int i = 1; i <= n; i++){
		cin>>a[i];
		c[a[i]]++;
	}
	for(int i = 1; i <= m; i++){
		b[c[i]].push_back(i);
	}
	cin>>k;
	for(int i = 1; i <= k; i++){
		cin>>q[i].x;
		q[i].id = i;
	}
	sort(q+1,q+k+1);
	int j = 1;
	while(j<=k && q[j].x<=n){
		ans[q[j].id] = a[q[j].x];
		j++;
	}
	lld _n = n;
	for(int i = 0; i<n && j<=k; i++){
		for(int v : b[i]){
			t.add(v,1);
		}
		_t = t.query(m);
		while(j<=k && q[j].x<=_n+_t){
			ans[q[j].id] = t.find(q[j].x-_n);
			j++;
		}
		_n += _t;
	}
	for(; j <= k; j++){
		ans[q[j].id] = (q[j].x-_n)%m==0 ? m : (q[j].x-_n)%m;
	}
	for(int i = 1; i <= k; i++){
		cout<<ans[i]<<'\n';
	}
	return 0;
}
```

---

### 题解 9：题解：AT_abc449_e [ABC449E] A += v / [SNOW] - 83

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-03-16 10:32
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/0qt2img3

省流：CF1181D，后面忘了。

这里给出一个铸币做法。

---

询问不超过 $n$ 的直接查表。

考虑把这个东西放在桶上做，绘制柱状图。

此时后续的填入方式容易发现其实是顺序把低洼的地方填平。

于是我们把需要修改的点的集合不变的情况划分在一组里面，容易发现这个集合的更新次数是 $O(\sqrt n)$ 量级的。

把每一个集合对应在原序列上的左右点处理出来，询问的时候可以进行二分确认集合。

然后问题转变为查询集合第 $k$ 大。

其实是可以上平衡树的，空间复杂度 $O(n)$，时间复杂度 $O(n\log n + n\sqrt n)$。

然后你发现 pbds 常数过于好笑，AT 上 TLE 而 CF 上 MLE，噔噔咚。

考察原先这个集合其实是前缀不断加点，于是这个东西其实是前缀第 $k$ 大。

主席树做完了。

如果询问的时刻区间内所有点都填平了，这个是好做的，直接特判返回就好了。

```cpp
#include<bits/stdc++.h>
#include<bits/extc++.h>
using namespace __gnu_pbds;
#define lowbit(x) x&(-x)
#define mod 998244353
#define int long long
using namespace std;
int a[500005];
int t[500005];
struct fish{
    int x,id;
}b[500005];
bool cmp(fish x,fish y){
    return x.x>y.x;
}
vector<pair<int,int>>ve;
vector<int>ev;
#define N 500005
struct his_tr{
    int tr[(N<<5)+10];
    int ls[(N<<5)+10];
    int rs[(N<<5)+10];
    int top=0;
    int cop(int x){
        int ret=++top;
        tr[ret]=tr[x];
        ls[ret]=ls[x];
        rs[ret]=rs[x];
        return ret;
    }
    void pushup(int x,int l,int r){
        tr[x]=tr[ls[x]]+tr[rs[x]];
    }
    int build(int a[],int l,int r){
        int x=++top;
        if(l==r){
            tr[x]=a[l];
            return x;
        }
        int mid=(l+r)>>1;
        ls[x]=build(a,l,mid);
        rs[x]=build(a,mid+1,r);
        pushup(x,l,r);
        return x;
    }
    int upd(int x,int l,int r,int t){
        x=cop(x);
        if(l==r){
            tr[x]++;
            return x;
        }
        int mid=(l+r)>>1;
        if(t<=mid)ls[x]=upd(ls[x],l,mid,t);
        if(t>mid)rs[x]=upd(rs[x],mid+1,r,t);
        pushup(x,l,r);
        return x;
    }
    int qry(int x,int y,int l,int r,int k){
        if(l==r)return l;
        int mid=(l+r)>>1;
        if(tr[ls[x]]-tr[ls[y]]<k)return qry(rs[x],rs[y],mid+1,r,k-(tr[ls[x]]-tr[ls[y]]));
        return qry(ls[x],ls[y],l,mid,k);
    }
};
struct kth{
    int a[N];
    int rt[N];
    map<int,int>mp,pm;
    int top;
    int n;
    his_tr tr;
    void build(int flc[],int qwq){
        n=qwq;
        rt[0]=tr.build(a,1,n);
        for(int i=1;i<=n;i++)
        a[i]=flc[i],mp[a[i]]=1;
        for(auto i:mp)mp[i.first]=++top,pm[top]=i.first;
        for(int i=1;i<=n;i++)a[i]=mp[a[i]];
        for(int i=1;i<=n;i++)
        rt[i]=tr.upd(rt[i-1],1,n,a[i]);
    }
    int qry(int l,int r,int k){
        return pm[tr.qry(rt[r],rt[l-1],1,n,k)];
    }
}tr;
int bd[500005];
void solve(){
    int n,m;
    cin>>n>>m;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        t[a[i]]++;
    }
    if(m==1){
        int q;
        cin>>q;
        while(q--)cout<<1<<'\n';
        return;
    }
    int mx=0;
    for(int i=1;i<=m;i++)
    mx=max(mx,t[i]);
    for(int i=1;i<=m;i++)
    b[i]={mx-t[i],i};
    sort(b+1,b+1+m,cmp);
    ve.push_back({n,-1});
    ev.push_back(-1);
    b[m+1].x=b[m].x;
    for(int i=1;i<=m;i++){
        bd[i]=b[i].id;
        if(b[i].x==b[i+1].x)continue;
        ve.push_back({ve[ve.size()-1].first+(b[i].x-b[i+1].x)*(i),b[i].id});
        ev.push_back(i);
    }
    tr.build(bd,m);
    int M=m;
    m=ve.size()-1;
    int q;
    cin>>q;
    while(q--){
        int x;
        cin>>x;
        if(x<=n){
            cout<<a[x]<<'\n';
            continue;
        }
        if(x>ve[m].first){
            x-=ve[m].first;
            cout<<(x%M?x%M:M)<<'\n';
            continue;
        }
        pair<int,int>flc={x,0};
        int p=lower_bound(ve.begin(),ve.end(),flc)-ve.begin();
        x-=ve[p-1].first;
        x%=ev[p];
        if(x==0)x=ev[p];
        cout<<tr.qry(1,ev[p],x)<<'\n';
    }
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
// 不对，不对，骗人，不要。

// 她梦呓般喃喃自语。

// 直到声音转为働哭，紧紧攀在我身上不停落泪。
```

严肃掉 35 分，呜呜呜。

---

### 题解 10：题解：AT_abc449_e [ABC449E] A += v

- 作者：jianghz（UID 928326）
- 发布时间：2026-03-17 23:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mx2ipag9

将所有元素的出现次数排序，然后发现把所有操作离线下来肯定是好的。

- 首先小于等于 $n$ 的不需要处理。
- 否则，找到我们要补充的数中最大的是多少，这里可以二分，把每次操作存在三元组里。具体上，需要包含**阈值**，**第 $k$ 大**，**查询编号**。

其中，**阈值**表示需要出现次数前几小的数。**第 $k$ 大**表示取模之后的大小，这样可以在树状数组中求 $k$ 大。查询编号就不用解释了。

接下来，对于每一个询问，把这个询问阈值前面的所有元素都放进一个树状数组里。答案就是你的询问的**第 $k$ 大**的元素。

具体怎么用树状数组求第 $k$ 大，给出一个模板。
```cpp
ll kth(ll k)
{
    ll idx = 0;
    for (ll i = 1 << 22; i; i >>= 1){
        ll nex = idx + i;
        if (nex <= m && t[nex] < k) {
            k -= t[nex];
            idx = nex;
        }
    }
    return idx + 1;
}
```
注意这里是权值树状数组。

给出代码，有不懂可以问我。

```cpp
#include <bits/stdc++.h>
using ll = long long;
using LL = __int128;
constexpr ll N = 5e5 + 5;
namespace JIANGHZ
{
    ll m, t[N];
    void add(ll x, ll d) { 
        while (x <= m) {
            t[x] += d;
            x += (x & -x);
        }
    }
    ll kth(ll k)
    {
        ll idx = 0;
        for (ll i = 1 << 22; i; i >>= 1){
            ll nex = idx + i;
            if (nex <= m && t[nex] < k) {
                k -= t[nex];
                idx = nex;
            }
        }
        return idx + 1;
    }
    ll a[N], b[N], cnt[N], pre[N], qs[N], ans[N];
    std::pair < ll, ll > p[N];
    std::tuple < ll, ll, ll > qu[N];
    void solve()
    {
        ll n; std::cin >> n >> m;
        for (ll i = 1; i <= n; i++) std::cin >> a[i];
        for (ll i = 1; i <= n; i++) cnt[a[i]]++;
        for (ll i = 1; i <= m; i++) b[i - 1] = cnt[i];
        std::sort(b, b + m);
        for (ll i = 1; i <= m; i++) pre[i] = pre[i - 1] + b[i - 1];
        for (ll i = 1; i <= m; i++) p[i - 1] = {cnt[i], i};
        std::sort(p, p + m);
        ll q; std::cin >> q;
        for (ll i = 0; i < q; i++) std::cin >> qs[i];
        ll ct = 0;
        for (ll i = 0; i < q; i++) {
            if (qs[i] <= n){
                ans[i] = a[qs[i]];
                continue;
            }
            ll k = qs[i] - n;
            ll s = k - 1;
            ll mn = b[0];
            ll mx = b[m - 1] + s;
            while (mn < mx) {
                ll mid = (mn + mx + 1) / 2;
                ll pos = std::upper_bound(b, b + m, mid) - b;
                LL tot = (LL)pos * mid - pre[pos];
                if (tot <= s) mn = mid;
                else mx = mid - 1;
            }
            ll res = mn;
            ll pos = std::upper_bound(b, b + m, res) - b;
            LL sum = (LL)pos * res - pre[pos];
            if (pos > s - sum) qu[ct++] = {res, s - sum + 1, i};
            else qu[ct++] = {res + 1, 1, i};
        }
        std::sort(qu, qu + ct);
        ll idx = 0;
        for (ll i = 0; i < ct; i++){
            auto [thr, k, qui] = qu[i];
            while (idx < m && p[idx].first <= thr) {
                add(p[idx].second, 1);
                idx++;
            }
            ans[qui] = kth(k);
        }
        for (ll i = 0; i < q; i++) std::cout << ans[i] << std::endl;
    }
    void MAIN()
    {
        ll t = 1; /*std::cin >> t;*/ while (t--) solve();
    }
};
int main() { return JIANGHZ::MAIN(), 0; }
```

---

### 题解 11：竞选此题最搞笑、最复杂的做法

- 作者：Amoribus（UID 935976）
- 发布时间：2026-03-15 08:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/04lglfu1

对于每个询问，二分找到最大的 $p$ 使得将所有数加到 $\geq p$ 之后，要查询的序号就在下一轮加数使得所有数 $\geq p+1$ 的过程中。

由于我们要竞选此题最搞笑，最复杂的做法，我们在寻找最大的 $p$ 的过程中使用树状数组维护 $\sum s,\sum 1$，每次查询所有数要加到 $\geq mid$ 的话要加几次。你发现这个过程根本不需要树状数组。但我们不管。时间复杂度 $O(q\log^2n)$。

然而这还不够，找到 $p+1$ 之后，我们要查询全局 $\leq p$ 中排名为 $k$ 的数，这启发我们离线下来对 $p$ 做扫描线。查询的时候用线段树二分或者权值树状数组二分。但是反正我们已经用了 2log 的算法了，干脆写了二分套权值树状数组。

因此，总复杂度为 $O((n+q)\log^2n)$。 能去掉一只 log 但我赛时就写的这个，反正也过了。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define rep(x,y,z) for(int x=y;x<=z;x++)
#define pii pair<int,int>
#define fir first
#define sec second
const int N=2e6+7;
int n,m,q;
int a[N],val[N];
struct BIT{
	int c[N];
	void add(int x,int v){
		while(x<N){
			c[x]+=v;
			x+=x&-x;
		}
	}
	int query(int x){
		int s=0;
		while(x){
			s+=c[x];
			x-=x&-x;
		}
		return s;
	}
	int solvekth(int k){
		int l=1,r=N-1,ret=0;
		while(l<=r){
			int mid=l+r>>1;
			if(k>query(mid)) l=mid+1;
			if(k<=query(mid)) r=mid-1,ret=mid;
		}
		return ret;
	}
}T1,T2,T3;
int check(int mid){
	if(mid==0) return 0;
	int cc=T2.query(min(mid,m+1));
	int tot=cc*(mid)-T1.query(min(mid,m+1));
	return tot;
}
struct QUERY{
	int k,qid;
};
struct qry{
	int v,k,qid;
}E[N<<1];
int ANS[N],b[N<<1],tt,totb;
vector<QUERY> Q[N<<1];
vector<int> add[N<<1];
void solve(int xi,int qid){
	int l=0,r=1e13,pos=-1,res=0;
	while(l<=r){
		int mid=l+r>>1;
		int tmp=check(mid);
		if(tmp<xi) l=mid+1,pos=mid;
		else r=mid-1;
	}
	res=check(pos);
	xi-=res;
	E[++tt]={pos,xi,qid};
}
signed main()
{
	cin>>n>>m;
	rep(i,1,n) cin>>a[i],val[a[i]]++;
	rep(i,1,m) val[i]++;
	rep(i,1,m) T1.add(val[i],val[i]);
	rep(i,1,m) T2.add(val[i],1);
	cin>>q;
	rep(i,1,q){
		int xi;
		cin>>xi;
		if(xi<=n){
			ANS[i]=a[xi];
			continue;
		}
		xi-=n;
		solve(xi,i);
	}
	rep(i,1,m) b[++totb]=val[i];
	rep(i,1,tt){
		b[++totb]=E[i].v;
	}
	sort(b+1,b+totb+1);
	totb=unique(b+1,b+totb+1)-b-1;
	rep(i,1,m) val[i]=lower_bound(b+1,b+totb+1,val[i])-b;
	rep(i,1,tt) E[i].v=lower_bound(b+1,b+totb+1,E[i].v)-b;
	rep(i,1,m) add[val[i]].push_back(i); 
	rep(i,1,tt) Q[E[i].v].push_back({E[i].k,E[i].qid});
	rep(v,1,totb){
		for(auto t:add[v]) T3.add(t,1);
		for(auto [k,qid]:Q[v]){
			ANS[qid]=T3.solvekth(k);
		}
	}
	rep(i,1,q){
		cout<<ANS[i]<<"\n";
	}
	return 0;
}
```
注意这个二分的上界 $r=10^{13}$ 是可以被 hack 掉的，解决方案是令 $r=10^{18}$ 并使用 __int128。但是数据太水，所以我还是过了。

---

### 题解 12：题解：AT_abc449_e [ABC449E] A += v

- 作者：_pig_（UID 989034）
- 发布时间：2026-03-16 18:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hq608jvx

$\Large\text{Solution}$

写这个的时候脑抽成啥了。

把颜色按出现次数从少到多分层，显然会一层一层推过去。

维护一下这几层，以及按出现次数排的数组。中间有些同层的数顺序不用在意，因为等会儿查询时会把它们放一起查。

二分一下最高到哪一层是被推平了的，然后用次数取模一下这一层有多少个数（推上来的也要算），算出要取这一层的第几大，主席树查一下。

$\Large\text{Code}$
```cpp
#include <bits/stdc++.h>
#define int long long
#define x first
#define y second
#define ls(u) tr[u].ls
#define rs(u) tr[u].rs
#define val(u) tr[u].val
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef pair <int, int> pii;
typedef pair <int, pii> piii;
const double PI = acos (-1);
const double eps = 1e-10;
const int N = 5e5 + 10, M = 2e5 + 10;
//const int mod = 1e9 + 7;
//const int mod = 998244353;
int a[N], cnt[N], ord[N], len[N], ful[N], idx;
pii tep[N];
// int count(int x)
// {
//     return cnt[ord[p[x]]] * p[x] - s[p[x]];
// }
int root[N];
struct node
{
    int ls, rs;
    int val;
} tr[N * 80];
void pushup(int u)
{
    val (u) = val (ls (u)) + val (rs (u));
}
void insert(int p, int &u, int l, int r, int x)
{
    u = ++idx;
    if (l == r)
    {
        tr[u].val++;
        return;
    }
    int mid = l + r >> 1;
    if (x <= mid)
        insert (ls (p), ls (u), l, mid, x), rs (u) = rs (p);
    else
        insert (rs (p), rs (u), mid + 1, r, x), ls (u) = ls (p);
    pushup (u);
}
int query(int pl, int pr, int l, int r, int k)
{
    if (l == r) return l;
    int mid = l + r >> 1;
    if (tr[ls (pr)].val - tr[ls (pl)].val >= k)
        return query (ls (pl), ls (pr), l, mid, k);
    else return query (rs (pl), rs (pr), mid + 1, r, k - (tr[ls (pr)].val - tr[ls (pl)].val));
}//以上为主席树板子 2
vector <int> val[N];
signed main()
{
    cin.tie (0);
    ios :: sync_with_stdio (false);
    int n, m;
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
        cin >> a[i], cnt[a[i]]++;
    for (int i = 1; i <= m; i++)
        val[cnt[i]].push_back (i);
    int cur = 0;
    for (int i = 0; i <= m; i++)
        for (int j : val[i])
            ord[++cur] = j;//排序
    for (int i = 1; i <= m; i++)
        insert (root[i - 1], root[i], 1, m, ord[i]);//建树
    // cout << query (root[0], root[1], 1, n, 1) << "\n";
    len[0] = val[0].size (), ful[0] = 0;
    for (int i = 1; i <= m + 1; i++)
        len[i] = len[i - 1] + val[i].size (), ful[i] = ful[i - 1] + len[i - 1];//预处理长度和填平需要多少次
    // for (int i = 1; i <= m; i++)
    //     cout << cnt[i] << " ";
    // cout << "\n";
    // for (int i = 1; i <= m; i++) 
    //     cout << ord[i] << " ";
    // cout << "\n";
    // for (int i = 0; i <= m + 1; i++)
    //     cout << len[i] << " " << ful[i] << "\n";
    int q;
    cin >> q;
    while (q--)
    {
        int x;
        cin >> x;
        if (x <= n)
        {
            cout << a[x] << "\n";
            continue;
        }
        x -= n;
        int l = 0, r = m, res = m + 1;
        while (l <= r)
        {
            int mid = l + r >> 1;
            if (ful[mid] < x) res = mid, l = mid + 1;
            else r = mid - 1;
        }//二分
        x -= ful[res];
        x = x % len[res];
        if (x == 0) x = len[res];
        // cout << res << " " << x << " ";
        cout << query (root[0], root[len[res]], 1, m, x) << "\n";
    }
    return 0;
}
```

---

### 题解 13：题解：AT_abc449_e [ABC449E] A += v

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-03-16 07:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4p4ltw0i

这个题比 F 难了不止一点吧，至少我做 ABCDF 的时间和小于做 E 的时间。细节好多。头疼不是很能想清楚，重构代码花了太多时间。痛失 $2400$ perf。

这是一种相对好写的做法。

首先把出现 $0$ 次的直接往后补，然后改成出现 $1$ 次。这样子存下来的数不会超过 $N+M$，没什么问题。用 $n$ 表示这样操作后数列里数的个数。

然后对 $X$ 从小到大扫描线。分类讨论：

+ $X \leq n$，那么直接输出原数列里数的个数。

+ $X>n$，找到一个出现次数 $k$ 使得把所有出现次数 $\leq k'$ 的数补到 $k'$ 会 $\ge X$，但是把所有出现次数 $\leq k$ 的数补到 $k$ 会 $< X$（注意原来出现的 $>k'$ 和 $>k$ 的数也要算进去）。$k'$ 是原数列中更多的一个数的出现次数。

扫描线的时候 $k$ 是单增的。有性质：所有数提到 $k$ 之后会从小到大轮着往上提，不会有新数加进来也不会有数离开，直到提到 $k'$。

维护当前出现数的种数和个数即可。因为要求 $K$ 小值，所以我用了平衡树。

```cpp
#include<bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
#define int long long
using namespace std;
using namespace __gnu_pbds;
int n, m, q, a[1000005], buk[1000005], ans[1000005], pos, cnt, awa;
vector<int> vec[1000005];
vector< pair<int, int> > Q;
set<int> S;
tree<int, null_type,less<int>, rb_tree_tag, tree_order_statistics_node_update> tr;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n >> m;
	for (int i = 1; i <= n; i++){
		cin >> a[i];
		buk[a[i]]++;
	}
	for (int i = 1; i <= m; i++){
		if (!buk[i]){
			a[++n] = i;
			++buk[i];
		}
		vec[buk[i]].emplace_back(i);
	}
	cin >> q;
	for (int i = 1; i <= q; i++){
		int x;
		cin >> x;
		Q.emplace_back(make_pair(x, i)); 
	}
	sort(Q.begin(), Q.end());
	for (int i = 1; i <= q; i++){
		int x = Q[i - 1].first;
		if (x <= n){
			ans[Q[i - 1].second] = a[x];
			continue;
		}
		while (pos <= m && (cnt + vec[pos].size()) * pos < x - (n - awa - vec[pos].size() * pos)){
			for (auto u : vec[pos])
				tr.insert(u);
			cnt += vec[pos].size();
			awa += vec[pos].size() * pos;
			++pos;
		}
		int qwq = x - (n - awa) - cnt * (pos - 1) - 1;
		ans[Q[i - 1].second] = *tr.find_by_order(qwq % cnt);
	}
	for (int i = 1; i <= q; i++)
		cout << ans[i] << "\n";
	return 0;
}
```

---

### 题解 14：题解：AT_abc449_e [ABC449E] A += v

- 作者：HawkWang（UID 854262）
- 发布时间：2026-03-16 16:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1mzkds5x

简单题面，不解释了。

简单数据结构扫描线，一维表示不同的数字，另一维表示出现次数。从出现次数少往多扫描，用一颗平衡树或树状数组维护当前的循环轮换数字，查询排名即可，对于下标过少或过多的直接特殊处理即可。

口胡强制在线做法，只需要可持久化平衡树或主席树即可。

屑作者不会写树状数组倍增，直接两只老哥二分。

```cpp
#include<bits/stdc++.h>
#define int long long
#define double long double
#define pb emplace_back
#define pii pair <int, int>
#define root 1, 1, n
#define id(x) (((x) - 1) / B + 1)
#define L(x) (B * ((x) - 1) + 1)
#define R(x) (B * (x) < n ? B * (x) : n)
#define chkmx(a, b) (a = max(a, (b)))
#define chkmn(a, b) (a = min(a, (b)))
#define mid ((l + r) / 2)
using namespace std;
const int N = 5e5 + 5, mod = 1e9 + 7;
int n, m, q, a[N], b[N], ans[N], cnt[N], bit[N];
vector <int> height[N];
vector <pii> qst;
void add(int p, int x){
  for (; p <= m; p += p & -p) bit[p] += x;
}
int query(int p){
  int ret = 0;
  for (; p; p -= p & -p) ret += bit[p];
  return ret;
}
int kth(int k){
  int l = 1, r = m, ans = -1;
  while (l <= r){
    if (query(mid) >= k) ans = mid, r = mid - 1;
    else l = mid + 1;
  }
  return ans;
}
signed main(){
  cin.tie(0)->sync_with_stdio(0);
  cin >> n >> m;
  for (int i = 1; i <= n; i ++){
    int x; cin >> x;
    a[i] = x;
    cnt[x] ++;
  }
  int top = 0;
  for (int i = 1; i <= m; i ++){
    if (cnt[i] == 0) add(i, 1);
    chkmx(top, cnt[i]);
    height[cnt[i]].pb(i);
  }
  cin >> q;
  int all = top * m;
  for (int i = 1; i <= q; i ++){
    int x;
    cin >> x;
    qst.pb(x, i);
  }
  sort(qst.begin(), qst.end());
  int len = n, H = 1;
  for (auto [pos, id] : qst){
    if (pos <= n){
      ans[id] = a[pos];
      continue;
    }
    if (pos > all){
      pos -= all;
      pos = (pos - 1) % m + 1;
      ans[id] = pos;
      continue;
    }
    while (len + query(m) < pos){
      len += query(m);
      for (auto it : height[H]){
        add(it, 1);
      }
      H ++;
    }
    ans[id] = kth(pos - len);
  }
  for (int i = 1; i <= q; i ++) cout << ans[i] << '\n';
  return 0;
}
```

---

### 题解 15：题解：AT_abc449_e [ABC449E] A += v

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-03-16 13:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uh15pzfl

# 题意
给定长度为 $n$ 的数组 $a$，执行无限次操作：每次在数组末尾追加 $1\sim m$ 中出现次数最小的数，如果有多个则选最小的那个。

设得到的数组为 $b$，多次询问：给定 $i$，求 $b_i$。
# 做法
赛时没调出来，赛后改了三个字符过了。

首先，如果 $i\le n$，则显然 $b_i=a_i$。否则令 $i\gets i-n$。

:::info[观察样例一中每个数的出现次数和选择的数：]
```cpp
2,1,0 -> 3
===
2,1,1 -> 2
2,2,1 -> 3
===
2,2,2 -> 1
3,2,2 -> 2
3,3,2 -> 3
===
3,3,3 -> 1
4,3,3 -> 2
4,4,3 -> 3
===
...
```
:::
发现如下规律：
1. 操作可被分为若干轮（在上面用 `===` 分隔的为一轮）。
2. 第 $i$ 轮后，出现次数小于等于 $i-1$ 的所有数出现次数变为 $i$，并且这样的数被从小到大追加。
3. 由第二条知，$n$ 轮后所有数出现次数相同，此后进入 $1\sim m$ 无限循环。

使用二分可快速求出每一轮的长度，即可得到什么时候第 $n$ 轮结束，故无限循环的部分很好处理。

但非循环部分长度可达 $O(nm)$，无法直接模拟。

因为刚才求出了每一轮的长度，可以二分出每个询问在第几轮。

接下来根据第二条规律，需要对于每个 $k$，维护 $a$ 中出现次数小于 $k$ 的数从小到大排序，并支持**下标访问**。可按轮数离线下来使用**树状数组二分**或**平衡树**维护，代码使用了 C++ 自带的平衡树 `__gnu_pbds::tree`（只有 GCC 编译器可用）。

时间复杂度为 $O(n\log n)$，可过。

:::success[code]
```
#include<bits/stdc++.h>
#include<ext/pb_ds/tree_policy.hpp>
#include<ext/pb_ds/assoc_container.hpp> // 引入 tree 需要的头文件
#define int long long
#define pr pair<int,int>
#define fi first
#define se second 
#define endl '\n'
using namespace std;
const int N=500005;
int n,m,a[N],b[N],s[N],x[N],q,z[N],ans[N],cw,len[N],pt;
pr p[N],w[N];
using namespace __gnu_pbds; // 引入命名空间
tree<int, 
     null_type, 
	 less<int>, 
	 rb_tree_tag,
	 tree_order_statistics_node_update> tr; // 定义支持下标访问的平衡树
vector<int>g[N]; // 离线使用的桶，第 i 个桶存储所有在第 i 轮的询问
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i],++b[a[i]]; // 获取每个数在 a 中出现次数
	for(int i=1;i<=m;i++)p[i]=pr(b[i],i);
	sort(p+1,p+m+1); // 排序
	for(int i=1;i<=n;i++){
		int l=lower_bound(p+1,p+m+1,pr(i,0xc0c0c0c0c0c0c0c0))-p-1; // 获取第 i 轮长度及其前缀和
		len[i]=l;
		s[i]=s[i-1]+l;
	}
	cin>>q;
	for(int i=1;i<=q;i++){ // 处理询问
		cin>>x[i];
		if(x[i]<=n)ans[i]=a[x[i]]; // 小于等于 n 直接处理
		else{
			z[i]=lower_bound(s+1,s+n+1,x[i]-n)-s; // 否则获取轮数
			if(z[i]==n+1)ans[i]=(x[i]-n-s[n]-1)%m+1; // 如果超过 n 轮则已进入无限循环，直接处理，否则由下面的代码处理
		}
	}
	for(int i=1;i<=q;i++){
		if(!ans[i]){ // 未处理该询问
			g[z[i]].push_back(i); // 按轮数离线
		}
	}
	for(int i=1;i<=n;i++){
		while(pt<m&&p[pt+1].fi<i)tr.insert(p[pt+1].se),++pt; // 使用双指针在平衡树中插入所有出现次数小于 i 的数
		for(auto j:g[i]){
			ans[j]=*tr.find_by_order(x[j]-n-s[i-1]-1); // 使用平衡树的下标访问获取答案
		}
	}
	for(int i=1;i<=q;i++)cout<<ans[i]<<'\n'; // 输出答案
	return 0;
}
```
:::

---

### 题解 16：题解：AT_abc449_e [ABC449E] A += v

- 作者：lkrqwq（UID 764666）
- 发布时间：2026-03-16 09:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7vmer84o

比 F 难。

先把 $i \le n$ 判掉。

尝试刻画出追加的序列长什么样。它肯定是先从小到大追加出现次数为 $0$ 的数，然后追加出现次数为 $1$ 的数等等。以此类推，我们在第 $t$ 轮会把在原序列中出现次数 $\le t$ 的数从小到大追加到 $a$ 后面。等到所有数的出现次数均为原序列中出现次数的最大值时，我们就会重复地追加 $1 \sim m$。

如何判断一个下标 $i$ 在哪一轮被追加呢？我们定义 $l_t$ 为在第 $t$ 轮追加掉出现次数 $\le t$ 的数后，追加的总数量为多少，直接在 $l$ 中二分就能找出轮次，设为 $v$，则问题转换为在第 $v$ 轮排名为 $i - n - l_{v - 1}$ 的数是多少，可以离线下来将数按出现次数加入树状数组再查询排名即可。

剩下 $i > n + l_{\text{max}}$ 的情况直接输出 $\{1, 2, 3, \ldots, m, 1, 2, \ldots\}$ 中排名为 $i - n - l_{\text{max}}$ 的数即可。

时间复杂度 $O(n \log m)$。

[提交记录](https://atcoder.jp/contests/abc449/submissions/74100833)

---

### 题解 17：【离线、树状数组】ABC449E

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-03-15 09:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4lim711i

# 【离线、树状数组】ABC449E

## 简要题意

给定长度为 $N$ 的序列 $A$，元素范围 $[1, M]$。不断执行以下操作：找到目前在 $A$ 出现次数最少的数 $v$（如果有多个，取数值最小的），将其加到 $A$ 末尾。

$10^{100}$ 次操作后，有 $Q$ 个询问，每个询问给定一个位置 $X_i$，求 $A_{X_i}$ 的数值。

## 思路

我们可以把每种数字的出现次数想象成不同高度的水桶。每次操作都会向最矮的桶里加水。当有多个最矮的桶时，我们从编号最小的桶开始加。随着操作进行，原本最矮的一批数字会逐渐涨到和严格第二矮的一批数字相同的高度。

设目前序列中有 $l$ 个元素了，当前最少的出现次数为 $c_1$，拥有这个次数的数字种类有 $cnt$ 个。设当前所有数字中，出现次数最少的出现次数为 $c_2$。要让这 $cnt$ 种数字全部达到 $c_2$ 次出现，需要执行 $(c_2 - c_1) \times cnt$ 次操作。我们把这个过程叫做一个阶段。

在这 $cnt$ 种数字的次数都达到 $c_2$ 之前，这 $cnt$ 个数字会以**从小到大**的顺序循环被加到序列后边。那么如果某个 $X_i \in [l, l + (c_2 - c_1) \times cnt]$，且 $X_i - l$ 对 $cnt$ 的余数是 $k$，则 $X_i$ 处的值就是这 $cnt$ 个数里的第 $k$ 小的数，特别的，当 $k = 0$ 时是第 $cnt$ 小的数。

因此，我们考虑将所有询问按 $X_i$ 排序，随着填坑进度的推移，依次回答落在当前阶段内的询问。

我们可以使用优先队列等数据结构维护当前**还不是并列出现次数最少的那些数字**的出现频率 ，方便我们快速求上述的 $c_2$。使用权值树状数组（或者其他类似有序集合的结构）维护**目前出现次数并列最少**的那些数字，用树状数组二分快速查询这些数字中第 $k$ 小的数值。

关于复杂度：

- 初始优先队列 $O(M \log M)$。
- 每个数字最多进入一次树状数组，故总共 $M$ 次对树状数组的修改。
- 询问离线需要排序 $O(Q \log Q)$。
- 每个询问在树状数组上查询一次第 $k$ 小，如果是用树状数组二分实现的则总共 $O(Q\log M)$，如果是用二分 + 树状数组前缀和实现的则为 $O(Q\log^2M)$。虽然 $M$ 是 $5 \times 10^5$ 但 $Q$ 只有 $2 \times 10^5$，因此怎么写都能过。

总复杂度：$O((M+Q) \log M + Q \log Q)$。

## 代码

本题实现起来稍微有点恶心，可能需要边写边打注释梳理关键部分的逻辑。

```cpp
#include <bits/stdc++.h>

#ifdef LOCAL_DEBUG
    #define dbg(x) (cout << #x <<  " = " << x << endl)
#else
    #define dbg(x)
#endif

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;

struct Query {
    LL x, id;

    bool operator<(const Query &o) const {
        return x < o.x;
    }
};

struct Fenwick {
    vector<int> tr;
    int n;

    void init(int sz) {
        n = sz;
        tr.assign(n + 1, 0);
    }

    int lowbit(int x) {
        return x & -x;
    }

    void modify(int pos, int val) {
        while (pos <= n) {
            tr[pos] += val;
            pos += lowbit(pos);
        }
    }

    int query(int pos) {
        int res = 0;
        while (pos) {
            res += tr[pos];
            pos -= lowbit(pos);
        }
        return res;
    }

    int query_kth(int k) {
        int pos = 0;
        for (int i = 1 << __lg(n); i; i >>= 1) {
            if (pos + i <= n && tr[pos + i] < k) {
                pos += i;
                k -= tr[pos];
            }
        }
        return pos + 1;
    }
};

void solve() {
    LL n, m;
    cin >> n >> m;
    vector<LL> a(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }    

    int q;
    cin >> q;
    vector<Query> queries(q + 1);
    for (int i = 1; i <= q; i++) {
        cin >> queries[i].x;
        queries[i].id = i;
    }

    sort(queries.begin() + 1, queries.end());

    vector<LL> res(q + 1, 0);
    Fenwick fen;
    fen.init(m + 1);

    vector<int> appear_cnt(m + 1, 0);
    for (int i = 1; i <= n; i++) {
        appear_cnt[a[i]]++;
    }

    // 按照出现次数为第一关键字，数值为第二关键字排序
    priority_queue<PII, vector<PII>, greater<PII>> pq;
    for (int i = 1; i <= m; i++) {
        pq.push({appear_cnt[i], i});
    }

    int pt = 1;
    // 先把 x[i] <= n 的那些回答了
    while (pt <= q && queries[pt].x <= n) {
        LL id = queries[pt].id, x = queries[pt].x;
        res[id] = a[x];
        pt++;
    }

    LL c1 = pq.top().first, cnt;
    LL max_idx = n; // 目前已经填好的数的最大下标
    while (pt <= q && !pq.empty()) {
        // 把目前所有出现次数并列最小的扔到有序集合中
        while (!pq.empty()) {
            auto tp = pq.top();

            if (tp.first == c1) {
                fen.modify(tp.second, 1);
                pq.pop();
            } else {
                break;
            }
        }

        // 有序集合中已经维护的数的种类数，他们的出现次数现在都是并列最小的
        cnt = fen.query(m);

        LL last_max_idx = max_idx;
        if (!pq.empty()) {
            // 后边还有数，则可以把目前有序集合里这些数慢慢增加至都出现 c2 次
            LL c2 = pq.top().first;
            max_idx += (c2 - c1) * cnt;
            c1 = c2;
        } else {
            // 现在所有数出现次数都一样了，直接把 max_idx 拉满
            max_idx = 2e18;
        }

        // 所有不超过 max_idx 的询问都可以算了
        while (pt <= q) {
            LL x = queries[pt].x, id = queries[pt].id;
            if (x <= max_idx) {
                LL offset = x - last_max_idx;
                offset %= cnt;
                if (offset == 0) {
                    offset = cnt;
                }
                res[id] = fen.query_kth(offset);
                pt++;
            } else {
                break;
            }
        }
    }

    for (int i = 1; i <= q; i++) {
        cout << res[i] << "\n";
    }
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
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

### 题解 18：题解：AT_abc449_e [ABC449E] A += v

- 作者：W_C_B_H（UID 527300）
- 发布时间：2026-03-16 20:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e6e9zz2k

$1\le X_i\le N$ 的询问显然可以直接回答。如果把 $1\sim M$ 的出现次数画成如下的类似柱状图的东西：

```
出现次数
 4 |
 3 |    x
 2 | x  x
 1 | x  x     x
 0 L------------ i
     1  2  3  4
```

手动模拟可知操作的过程就是从下往上、从左到右填补空缺的过程。记初始时 $i$ 的出现次数为 $cnt_i$，则 $M\cdot\max\{cnt_i\}-N$ 次操作后 $[1,M]$ 中每个数都在 $A$ 中出现了恰好 $\max\{cnt_i\}$ 次，这也是所有数值出现次数第一次“齐平”，接下来的操作序列（即每次操作插入的数）是 $1,2,\dots,M$ 的无限循环，故 $X_i>M\cdot\max\{cnt_i\}$ 的询问答案即为 $(X_i-1)\bmod M+1$。

因此可以使用这样的流程：

- 处理出每组 $(i,cnt_i)$ 并按 $cnt_i$ 升序排序。
- 由于不需要在线处理，故先处理能被特判掉的询问，将其 $ans$ 赋为对应值，然后对所有询问按 $X_i$ 升序排序。
- 按层从 $\min\{cnt_i\}$ 到 $\max\{cnt_i\}-1$ 处理，记当前层数为 $i$：
  - 将所有 $cnt_j=i$ 的 $j$ 插入平衡树 $T$ 中。前面按 $cnt_i$ 升序排序即为了让此处所有插入的总复杂度在 $O(M\log M)$。
  - 记此时 $S_{i+1}=|T|$ 表示第 $i+1$ 层的空位数，也表示满足 $cnt_j<i$ 的 $j$ 的数量。记 $sum=\sum_{j=1}^{i}S_j$ 表示前 $i$ 层空位数。
  - 若一个询问 $X_k$ 满足 $sum<X_k\le sum+S_{i+1}$，说明它落在第 $i+1$ 层，其答案即为第 $i+1$ 层的第 $X_k-sum$ 个空位中，对应的值是 $T$ 中排名为 $X_k-sum$ 的元素。同理，前面按 $X_i$ 升序排序是为了让此处所有询问的总复杂度在 $O(Q\log M)$。
- 最后按原顺序输出每个询问的答案。

总复杂度 $O(N+(M+Q)\log M+Q\log Q)$。实现时注意 $N,M$ 不要打混了，场上因为这个吃了两发罚时。另外本题双倍经验为 [CF1181D Irrigation](https://www.luogu.com.cn/problem/CF1181D)。

Code：

```cpp line-numbers
#include<bits/stdc++.h>
#include<bits/extc++.h>
using namespace std;
using namespace __gnu_pbds;
#define int long long
const int N=500005, Q=200005;
struct pos
{
    int id,x,ans;
}cnt[N],qry[Q];
int n,m,a[N],q,mn=0x3f3f3f3f,mx=0;
tree<int,null_type,less<int>,rb_tree_tag,tree_order_statistics_node_update>T;
signed main()
{
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    {
        cin>>a[i];
        cnt[a[i]].x++;
    }
    for(int i=1;i<=m;i++)
    {
        cnt[i].id=i;
        mn=min(mn,cnt[i].x);
        mx=max(mx,cnt[i].x);
    }
    cin>>q;
    for(int i=1;i<=q;i++)
    {
        qry[i].id=i;
        qry[i].ans=0;
        cin>>qry[i].x;
        if(qry[i].x<=n)
        {
            qry[i].ans=a[qry[i].x];
        }
        else if(qry[i].x>mx*m)
        {
            qry[i].ans=(qry[i].x-1)%m+1;
        }
    }
    sort(cnt+1,cnt+1+m,[](pos _x,pos _y){ return _x.x<_y.x; });
    sort(qry+1,qry+1+q,[](pos _x,pos _y){ return _x.x<_y.x; });
    for(int i=mn,j=1,k=1,sum=0; i<mx; i++)
    {
        for(; j<=m && cnt[j].x==i; j++)
        {
            T.insert(cnt[j].id);
        }
        sum+=j-1;
        for(; k<=q && qry[k].x-n<=sum; k++)
        {
            if(qry[k].ans)
            {
                continue;
            }
            qry[k].ans=*T.find_by_order(qry[k].x-n-(sum-j+1)-1);
        }
    }
    sort(qry+1,qry+1+q,[](pos _x,pos _y){ return _x.id<_y.id; });
    for(int i=1;i<=q;i++)
    {
        cout<<qry[i].ans<<"\n";
    }
    return 0;
}
```

---

### 题解 19：题解：AT_abc449_e [ABC449E] A += v

- 作者：Evelyn_Morey（UID 1059074）
- 发布时间：2026-03-17 14:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4yxkwnq8

场上最后 30s 调出来了但是 C++ 卡死了所以赛后 1min 通过（

首先考虑把所有数以出现次数为第一关键字，本身大小为第二关键字排序。

然后我们就能发现：每次加数字一定是一次加一段前缀，且这段前缀中所有数的出现次数是一样的。

那么我们就能够求出这次询问的数是处在哪一段前缀，然后就是要求这段前缀中以本身大小为关键字的第 $x$ 小。

考虑将所有询问离线然后从小到大排序，这样子就可以一段一段地加入数，然后用线段树二分解决第 $x$ 小的问题。

放出场上的神秘代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,a[500010],c[500010],b[500010],mp[500010],q,cnt,d[500010],lst,ans[500010];
vector<int>e[500010];
struct node{
	int vl,id;
}g[500010];
int tr[8000010];
bool cmp(node x,node y){
	return x.vl<y.vl;
}
void upd(int u,int l,int r,int x){
	if(l==r){
		tr[u]=1;
	}
	else if(!(x<l||r<x)){
		int mid=(l+r)>>1;
		if(x<=mid)upd(u<<1,l,mid,x);
		else upd(u<<1|1,mid+1,r,x);
		tr[u]=tr[u<<1]+tr[u<<1|1];
	}
}
int que(int u,int l,int r,int x){
	if(l==r){
		return l;
	}
	int mid=(l+r)>>1;
	if(tr[u<<1]>=x)return que(u<<1,l,mid,x);
	else return que(u<<1|1,mid+1,r,x-tr[u<<1]);
}
signed main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i],mp[a[i]]++;
	for(int i=1;i<=m;i++)e[mp[i]].push_back(i);
	for(int i=0;i<=n;i++){
		sort(e[i].begin(),e[i].end());
		for(int j=0;j<e[i].size();j++){
			b[++cnt]=e[i][j];
		}
	}
	c[0]=n,c[1]=1+n,d[1]=n;
	for(int i=2;i<=m;i++){
		c[i]=c[i-1]+(i-1)*(mp[b[i]]-mp[b[i-1]]);
		if(c[i]==c[i-1])d[i]=d[i-1];
		else d[i]=c[i-1];
	}
	c[m+1]=c[m]; 
	cin>>q;
	for(int i=1;i<=q;i++)cin>>g[i].vl,g[i].id=i;
	sort(g+1,g+q+1,cmp);
	for(int i=1;i<=q;i++){
		int x=g[i].vl;
		if(x<=n)ans[g[i].id]=a[x];
		else{
			int sum=upper_bound(c+1,c+m+1,x)-c;
			int now=lower_bound(c+1,c+m+1,x)-c;
			if(c[now]>x)now--;
			if(c[sum-1]==x)sum--;
			if(lst!=sum){
				for(int j=lst+1;j<sum+(c[sum]==x);j++){
					upd(1,1,m,b[j]);
				}
				lst=sum-1+(c[sum]==x); 
			}
			x-=c[now]-1;
			if(c[sum]==g[i].vl)x=(x-1)%(sum)+1;
			else x=(x-1)%(sum-1)+1; 
			ans[g[i].id]=que(1,1,m,x);
		}
	}
	for(int i=1;i<=q;i++)cout<<ans[i]<<"\n";
	return 0;
}
```

---

### 题解 20：题解：AT_abc449_e [ABC449E] A += v

- 作者：dami826（UID 524091）
- 发布时间：2026-03-16 22:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lpxcrflr

前面忘了，赛时边界弄错吃 4 发。

![](https://cdn.luogu.com.cn/upload/image_hosting/83ocrdo0.png)

题意显然可以转化为：有一个这样的类似俄罗斯方块的图，有 $m$ 根柱子，第 $i$ 个柱子的高度是 $i$ 的出现次数：

![](https://cdn.luogu.com.cn/upload/image_hosting/x3ok8qz6.png)

题目的加数法就是从低到高从左到右在每个空位上填方块，问你第几次填的是从左到右第几列。

首先小于等于 $n$，大于 $m\max cnt_i$ 的均可以特判处理，前者直接输出即可，后者把多出的方块数对 $m$ 取模即可（注意 $m$ 的倍数输出 $m$ 而非 $0$，我就在这寄了）

考虑中间部分，直接离线然后排序，用双指针找到对应的这一层，注意到从底向上哪一列可以取这件事的总变化量显然是 $O(m)$ 的（因为只会在每个柱顶变化一次），考虑用树状数组维护这个东西，然后对于每个询问二分找到前缀和大于等于所需求的方块数的第一个位置，即为答案。

时间复杂度 $O(n + m \log m + q \log^2 m)$

有一些细节到代码里看吧。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,q,s[500010],cnt[500010],ans[200010],ss[500010];
struct bit{
	int tree[500010];
	inline int lowbit(int x){
		return x&(-x);
	}
	void update(int g,int x){
		for(int i=g;i<=m;i+=lowbit(i)){
			tree[i]+=x;
		}
	}
	int search(int g){
		int res=0;
		for(int i=g;i>=1;i-=lowbit(i)){
			res+=tree[i];
		}
		return res;
	}
}tr; 
vector<pair<int,int> > qur;
vector<int> v[500010];
signed main(){
	scanf("%lld %lld",&n,&m);
	for(int i=1;i<=n;i++){
		scanf("%lld",&s[i]);
		ss[s[i]]++;
	}
	for(int i=1;i<=m;i++){
		v[ss[i]].emplace_back(i);
		cnt[ss[i]+1]++;//表示在柱高+1处这个位置变为空白
	}
	for(int i=1;i<=n+1;i++){
		cnt[i]+=cnt[i-1];
	}//第一次前缀和，因为我只在柱高+1处变为了空白，后面也是空白，做一次前缀和将其变为每层的实际空白数
	for(int i=1;i<=n+1;i++){
		cnt[i]+=cnt[i-1];
	}//第二次前缀和，变成前缀的实际空白数
	scanf("%lld",&q);
	for(int i=1;i<=q;i++){
		int x;
		scanf("%lld",&x);
		qur.emplace_back((pair<int,int>){x,i});
	}
	sort(qur.begin(),qur.end());
	int nowv=0;
	for(int i=0;i<qur.size();i++){
		if(qur[i].first<=n){
			ans[qur[i].second]=s[qur[i].first];
			continue;
		}
		while(nowv<=n+1&&cnt[nowv]<qur[i].first-n){
			for(int j=0;j<v[nowv].size();j++){
				tr.update(v[nowv][j],1);
			}
			nowv++;
		}
		if(qur[i].first-n-cnt[nowv-1]>m){
			ans[qur[i].second]=(qur[i].first-n-cnt[nowv-1]-1)%m+1;
			continue;
		}
		int l=1,r=m;
		while(l<r){
			int mid=(l+r)>>1;
			if(tr.search(mid)>=qur[i].first-n-cnt[nowv-1]){
				r=mid;
			}
			else{
				l=mid+1;
			}
		}
		if(tr.search(l)<qur[i].first-n-cnt[nowv-1]){
			l++;
		}
		ans[qur[i].second]=l;
	}
	for(int i=1;i<=q;i++){
		printf("%lld\n",ans[i]);
	}
	return 0;
} 
```

---

