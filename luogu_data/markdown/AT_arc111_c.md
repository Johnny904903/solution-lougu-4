# AT_arc111_c [ARC111C] Too Heavy

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 排序, 置换
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc111_c

## 题目描述

有 $N$ 个人，编号为 $1$ 到 $N$，以及 $N$ 个编号同样为 $1$ 到 $N$ 的行李。第 $i$ 个人的体重为 $a_i$，第 $j$ 个行李的重量为 $b_j$。一开始，第 $i$ 个人拿着编号为 $p_i$ 的行李。你可以进行如下操作若干次（可以为 $0$ 次），使得最终每个人都拿着与自己编号相同的行李。

- 选择 $i, j\ (i \neq j)$，交换第 $i$ 个人和第 $j$ 个人手中的行李。

但是，如果某个人拿着的行李重量**大于等于**自己的体重，他就会感到疲劳，之后不能再参与任何操作（即不能再被选为 $i$ 或 $j$）。特别地，如果 $a_i \leq b_{p_i}$，那么这个人一开始就无法参与任何操作。

请判断是否存在满足条件的操作序列。如果存在，请构造一个**操作次数最少**的方案。

## 输入格式

输入为标准输入，格式如下：

> $N$ $a_1$ $a_2$ $\ldots$ $a_N$ $b_1$ $b_2$ $\ldots$ $b_N$ $p_1$ $p_2$ $\ldots$ $p_N$

## 输出格式

如果无论如何都无法满足条件，输出 `-1`。如果可以满足条件，请输出如下格式的操作序列：

> $K$ $i_1$ $j_1$ $i_2$ $j_2$ $ \ldots $ $i_K$ $j_K$

其中 $K$ 为操作次数，$i_t, j_t$ 表示第 $t$ 次操作选择的两个人的编号。

如果有多种方案，输出任意一种均可。

## 样例

### 样例输入 #1

```text
4
3 4 8 6
5 3 1 3
3 4 2 1
```

### 样例输出 #1

```text
3
3 4
1 3
4 2
```

### 样例输入 #2

```text
4
1 2 3 4
4 3 2 1
4 3 2 1
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
1
58
998244353
1
```

### 样例输出 #3

```text
0
```

## 提示

### 限制

- $1 \leq N \leq 200000$
- $1 \leq a_i, b_i \leq 10^9$
- $p$ 是 $1, \ldots, N$ 的一个排列
- 输入的所有数均为整数

### 样例解释 1

初始状态下，第 $1,2,3,4$ 个人拿着的行李重量分别为 $1,3,3,5$，所以一开始没有人疲劳。首先让第 $3$ 个人和第 $4$ 个人交换行李，此时 $1,2,3,4$ 号人的行李重量分别为 $1,3,5,3$，仍然没有人疲劳。接着让第 $1$ 个人和第 $3$ 个人交换行李，此时 $1,2,3,4$ 号人的行李重量分别为 $5,3,1,3$，此时第 $1$ 个人疲劳。最后让第 $4$ 个人和第 $2$ 个人交换行李，此时 $1,2,3,4$ 号人的行李重量分别为 $5,3,1,3$，没有新增疲劳的人。这样所有人都拿到了正确的行李，并且操作次数最少，因此这是一个正确的输出。

### 样例解释 2

无法通过任何操作满足条件。

### 样例解释 3

初始状态下已经满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：AT_arc111_c

- 作者：albertting（UID 1024213）
- 发布时间：2026-08-31 18:54
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nxy38hpi

怎么题解区全都放到图上了，完全没必要吧（

闲话：拿到题直接秒了。

### 思考

我们发现体重越小的人限制越紧，于是从小到大排序后进行匹配。只有存在初始时刻就动不了并且行李没归位的才不合法。

然后发现很对啊！

证一下！

#### 构造正确性证明

设 $S$ 为「还没拿到自己行李的人的集合」。我们需要保证：

> **$S$ 中的每个人当前都是能动的**（即手中行李重量严格小于自身体重）。

首先，初始时刻，$S$ 里恰好都满足 $p_i\neq i$ 的人。由不合法条件，他们全都满足 $a_i>b_{p_i}$，所以都能动。

假设某时刻合法，取出 $S$ 中体重最小的人 $i$，设他此时拿着行李 $x\;(x\neq i)$。因为 $i\in S$，所以 $b_x<a_i$。

再设当前拿着行李 $i$ 的人是 $j$。由于 $j$ 手里是 $i\neq j$，$j$ 也还没归位；又因为上面的约束对 $S$ 中所有人都成立，$j$ 必然也在 $S$ 里且能动，即 $b_i<a_j$。  

把 $i$ 和 $j$ 交换：
- $i$ 拿到自己的行李 $i$，归位，从 $S$ 中移除；
- $j$ 改拿行李 $x$。因为 $a_i$ 是 $S$ 中最小的，有 $a_j\ge a_i$，而 $b_x<a_i$，所以 $b_x<a_j$，$j$ 仍然能动。

若碰巧 $x=j$（即 $i$ 原本就拿的是 $j$ 的行李），则 $j$ 也同时归位。无论哪种情况，剩余的人仍然满足约束。

#### 最优性证明

每一次交换至少让一个人（当前取出的 $i$）拿到自己的行李。

把初始排列 $p$ 分解成若干个循环。对于一个长度为 $k$ 的循环，无论如何都至少需要 $k-1$ 次交换才能全部归位（这是排列交换的经典下界）。

而我们的贪心过程，每处理循环中的一个人，就把他固定到正确位置，剩下的 $k-1$ 个人仍然形成一个连续的循环。因此一个 $k$ 元循环恰好消耗 $k-1$ 次交换，达到下界。

总次数 $=\sum (|cycle|-1)=N-\#\text{cycles}$，是最优的。

### Code

易懂的代码。

```cpp
// Author: albertting
// Time: 2026/08/31 18:07:21
#include <bits/stdc++.h>
#define __Made return
#define in 0
#define China__ ;
#define ll long long
#define ld long double
#define lll __int128
#define pb push_back
#define uset unordered_set
#define umap unordered_map
using namespace std;



int main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0), clog.tie(0);
    
    int n;
    cin >> n;
    vector<int> a(n + 1), b(n + 1);
    for(int i = 1; i <= n; i++) cin >> a[i];
    for(int i = 1; i <= n; i++) cin >> b[i];
    
    vector<int> cur(n + 1), pos(n + 1);
    for(int i = 1; i <= n; i++) {
        int p; cin >> p;
        cur[i] = p;
        pos[p] = i;
    }
    
    for(int i = 1; i <= n; i++) {
        if(cur[i] != i && a[i] <= b[cur[i]]) {
            cout << -1 << '\n';
            return 0;
        }
    }
    
    vector<char> done(n + 1, 0);
    using node = pair<int, int>;
    priority_queue<node, vector<node>, greater<node> > pq;
    for(int i = 1; i <= n; i++) {
        if(cur[i] != i) pq.push({a[i], i});
        else done[i] = 1;
    }
    
    vector<pair<int, int> > ops;
    ops.reserve(n);
    
    while(!pq.empty()) {
        auto [w, i] = pq.top(); pq.pop();
        if(done[i] || cur[i] == i) continue;
        
        int j = pos[i];
        int xi = cur[i];
        
        swap(cur[i], cur[j]);
        pos[xi] = j;
        pos[i]  = i;
        
        ops.pb({i, j});
        done[i] = 1;
        if(cur[j] == j) done[j] = 1;
    }
    
    cout << ops.size() << '\n';
    for(auto& [x, y] : ops) cout << x << ' ' << y << '\n';

    __Made in China__
}

```

---

### 题解 2：题解：AT_arc111_c [ARC111C] Too Heavy

- 作者：Wyh_dailyAC（UID 1666970）
- 发布时间：2026-08-31 17:26
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/f6hbi8zw

## Sol

黄。

---

一个数可以换多次，这就导致 DP 的转移或者状态数都可能会非常鬼畜，因此考虑贪心。

先把一开始就无法参与交换的排除掉，这部分位置如果不对位就直接 $-1$。

考虑贪心的大致策略，显然第一眼可以让 $a_i$ 小的先对位以防止其中途死了，但是由于 $b_i$ 大的在中途的影响可能是更大的，所以 $b_i$ 大的优先滚的策略大概会更科学。

观察样例再结合一点点思考，可以证明，目前没对位的最大 $b_{\max}$ 总能先滚，因为我们前面判过 $-1$，这就意味着目前的没对位最大值一定还是可以动的，而目前的没对位的 $b_i$ 总是 $\le b_{\max}$ 的，且这些位置都可以动，所以直接将其对位基本上就可以了。

具体地，取出目前 $b_{p_i}$ 最大的 $i$，并交换 $i$ 和 $p_i$，这样 $p_i$ 位置就对上了其所应得的行李。这个策略绝对可以进行（上文已经说明），且不会导致中途某个数死了，且最优（最优的解释见下文）。

---

接下来是实现问题。

你有可能憋出来一版错误代码（其实是我憋出来的 /ll）：

:::error[错误代码]{open}

```cpp line-numbers
#include <bits/stdc++.h>
#define sfr return cerr << "safe\n", 0;
#define sf_void return cerr << "safe\n", void();
using namespace std;
using ll = long long;
using i128 = __int128;
using pr = pair<int, int>;
using prt = tuple<int, int>;
using tpt = tuple<int, int, int>;
const int N = 2e5 + 10;

int n, a[N], b[N], p[N], lst[N];

auto main() -> signed {
    ios::sync_with_stdio(false);
    cin.tie(nullptr), cout.tie(nullptr);
    cin >> n;
    for (int i = 1; i <= n; ++i) cin >> a[i];
    for (int i = 1; i <= n; ++i) cin >> b[i];
    for (int i = 1; i <= n; ++i) cin >> p[i];
    for (int i = 1; i <= n; ++i) {
        if (a[i] <= b[p[i]] && p[i] != i) {
            cout << "-1\n";
            return 0;
        }
    }
    iota(lst + 1, lst + n + 1, 1);
    sort(lst + 1, lst + n + 1, [&](const int &i, const int &j) {
        return b[p[i]] > b[p[j]];
    });
    int aans = 0;
    vector<pr> ans;
    for (int i = 1; i <= n; ++i) {
        if (p[lst[i]] == lst[i]) continue;
        ans.emplace_back(lst[i], p[lst[i]]); // << "\n";
        swap(p[lst[i]], p[p[lst[i]]]);
        ++aans;
    }
    cout << aans << "\n";
    for (auto &[v1, v2] : ans) cout << v1 << " " << v2 << "\n";
}
```

:::

结果：

![](https://cdn.luogu.com.cn/upload/image_hosting/8grv0f4x.png)

这个是什么原因呢？

原因是，$b_{\max}$ 应该动态维护。

因为，如果静态做这题的话，当前遍历的 $i$ 会主动地去固定后面满足 $b_{p_j}\le b_{p_i}$ 的 $j$，而 $i$ 本身可能不会被固定，这就导致排列是乱的。

而动态维护可以解决这个问题，此时固定的位置会被排除，而没固定（或者说没对位）的 $b_i$ 最大的位置仍然在被处理。同时这个处理方式满足最小的操作次数，因为每个不对位的位置至少要被交换一次，而在此构造方法中，每个不对位的位置最多会被动地被交换一次，因此这个操作次数是最小化的。

显然可以优先队列维护。$O(n\log n)$ 时间。

:::success[Code]{open}

```cpp line-numbers
#include <bits/stdc++.h>
#define sfr return cerr << "safe\n", 0;
#define sf_void return cerr << "safe\n", void();
using namespace std;
using ll = long long;
using i128 = __int128;
using pr = pair<int, int>;
using prt = tuple<int, int>;
using tpt = tuple<int, int, int>;
const int N = 2e5 + 10;

int n, a[N], b[N], p[N]; // lst[N];

auto main() -> signed {
    ios::sync_with_stdio(false);
    cin.tie(nullptr), cout.tie(nullptr);
    cin >> n;
    for (int i = 1; i <= n; ++i) cin >> a[i];
    for (int i = 1; i <= n; ++i) cin >> b[i];
    for (int i = 1; i <= n; ++i) cin >> p[i];
    for (int i = 1; i <= n; ++i) {
        if (a[i] <= b[p[i]] && p[i] != i) {
            cout << "-1\n";
            return 0;
        }
    }
    // iota(lst + 1, lst + n + 1, 1);
    // sort(lst + 1, lst + n + 1, [&](const int &i, const int &j) {
    //     return b[p[i]] > b[p[j]];
    // });
    int aans = 0;
    vector<pr> ans;
    priority_queue<pr> Q;
    for (int i = 1; i <= n; ++i) {
        if (p[i] == i) continue;
        Q.emplace(b[p[i]], i);
    }
    // for (int i = 1; i <= n; ++i) {
    //     if (p[lst[i]] == lst[i]) continue;
    //     ans.emplace_back(lst[i], p[lst[i]]); // << "\n";
    //     swap(p[lst[i]], p[p[lst[i]]]);
    //     ++aans;
    // }
    while (!Q.empty()) {
        auto [bb, i] = Q.top(); Q.pop();
        if (p[i] == i) continue;
        ans.emplace_back(i, p[i]);
        swap(p[i], p[p[i]]);
        ++aans;
        Q.emplace(b[p[i]], i);
    }
    cout << aans << "\n";
    for (auto &[v1, v2] : ans) cout << v1 << " " << v2 << "\n";
}
```

:::

结果：

![](https://cdn.luogu.com.cn/upload/image_hosting/eh0sny18.png)

---

### 题解 3：ARC111C Too Heavy 题解

- 作者：蒟酱（UID 310818）
- 发布时间：2023-02-18 08:42
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/176qq37l

无解的情况：当且仅当一个人手上的物品不是自己的物品，并且这个物品的质量大于自己的体重，这个不是自己的东西就卡手了，换不出去，无解。  
甲手上是乙的物品。乙的手上是丙的物品，丙的手上是丁的物品，丁的手上是甲的物品，那么甲乙丙丁就形成了一个环，置换环。由于每个人手上的物品（即 $p_i$）是个排列，所以原序列肯定可以划分为多个置换环，那么只要思考对于每个置换环怎么做就行了。  
找到环内体重最大的，然后按照环的顺序每次把下一个人和体重最大的交换手中的物品就行了。  
在这个交换过程中会不会出现卡手的情况呢？除去体重最大的那个人，环内的其他人都只交换了一次。如果一次都不能交换已经判定过了。而体重最大的如果会卡手，那这个物品是比环内所有人的体重都大的，而这种情况也判定过了。所以无解的情况只有一种。
```cpp
#include<iostream>
#include<cstdio>
#include<algorithm>
#include<cstring>
#define siz(x) int((x).size())
#define all(x) std::begin(x),std::end(x)
using std::cin;using std::cout;
using pii=std::pair<int,int>;
using bsi=std::basic_string<int>;
constexpr int N=200001;
int n,a[N],b[N],p[N];
bool t[N];
bsi r;
std::vector<pii>ans;
signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	std::ios::sync_with_stdio(false);cin.tie(nullptr);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=1;i<=n;i++)cin>>b[i];
	for(int i=1;i<=n;i++)
		if(cin>>p[i],p[i]!=i&&b[p[i]]>=a[i])
			return cout<<"-1",0;
	for(int i=1;i<=n;i++)if(!t[i]){
		r.clear();
		for(int j=i;!t[j];j=p[j])
			t[j]=true,r+=j;
		int k=*max_element(all(r),[](int x,int y){
			return a[x]<a[y];});
		for(int j=k;p[j]!=k;j=p[j])
			ans.emplace_back(k,p[j]);
	}
	cout<<siz(ans)<<'\n';
	for(auto[u,v]:ans)cout<<u<<' '<<v<<'\n';
	return 0;
}
```

---

### 题解 4：[ARC111C] Too Heavy 题解

- 作者：Remilia1023（UID 625206）
- 发布时间：2022-11-23 08:54
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/xn0bhzam

显然有一种无解的情况，初始时 $\exists i, i \not= p_i \wedge a_i\le b_{p_i}$，即 $i$ 没有提自己的行李，并且 $i$ 的重量小于等于 $i$ 提的行李的重量，此时 $i$ 无法参与任何交换。

接下来讨论有解的情况，此时满足 $\forall i\in[1,n],a_i> b_{p_i}$ 。将 $i$ 与 $p_i$ 连边，因为 $p$ 是 $1\cdots n$ 的排列，会得到 $C$ 个环，最终的目标是得到 $n$ 个自环，此时 $\forall i\in[1,n],i=p_i$。

可以对于每个环分别考虑，先找到每个环 $a_i$ 最小的人 $x$，以及 $p_y=x$ 的人 $y$，交换 $p_x,p_y$。因为 $a_x$ 是环中最小的，所以 $a_x\le a_y$，在有解的前提下，保证了 $b_{p_x}<a_x$。因此，交换后，原来的 $b_{p_x}<a_y$，$y$ 可以继续参与交换，而 $x=p_x$，$x$ 已经满足条件，会使环的长度减小 $1$。形象地理解，环在 $x$ 处由 $\cdots y\rightarrow x\rightarrow z\cdots$ 变为了 $\cdots y\rightarrow z\cdots ,x\rightarrow x$。

重复此操作，直到环长变为 $1$。

可以发现，这样的策略保证除了最开始提到的情况之外都是有解的。由于每次环的长度减小 $1$，而目标是得到 $n$ 个自环，所以需要 $n-C$ 次操作，这样刚好能取到答案下界，感性理解，最优的操作下每次操作要么使 $1$ 个人，要么使 $2$ 个人满足条件，前者只需操作一步，后者就是一个长度为 $2$ 的环，也只需要操作一步，与上面的策略操作次数相同。

```cpp
#include <bits/stdc++.h>
using namespace std;

namespace IO{
// 这里是一个快读板子，就省去了
}

const int N = 3e5;
int n, top, vis[N], p[N], a[N], b[N], cyc[N], rev[N];
using pii = pair<int, int>;
vector<pii> opt;

bool cmp(int x, int y)
{
  return a[x] < a[y];
}

int main()
{
  qcin >> n;
  for (int i = 1; i <= n; i++) qcin >> a[i];
  for (int i = 1; i <= n; i++) qcin >> b[i];
  for (int i = 1; i <= n; i++) {
    qcin >> p[i];  rev[p[i]] = i;
    if (a[i] <= b[p[i]] && i != p[i])
      return qcout << -1 << endl, 0;  // 判断无解
  }
  for (int i = 1; i <= n; i++)
    if (!vis[i] && i != p[i]) {
      top = 0;
      int u = i;
      while (!vis[u]) {   // 找环
        vis[u] = 1;
        cyc[++top] = u;
        u = p[u];
      }
      sort(cyc + 1, cyc + top + 1, cmp);  // 每次找到最小的 ai
      for (int j = 1; j <= top - 1; j++) {
        u = cyc[j];
        opt.emplace_back(pii{u, rev[u]});
        p[rev[u]] = p[u];
        rev[p[u]] = rev[u];
      }
    }
  qcout << opt.size() << endl;
  for (pii u : opt)
    qcout << u.first << ' ' << u.second << endl;
  return 0;
}
不懂的可以评论区问我哦，如有错误请指出qwq
```

---

### 题解 5：题解：AT_arc111_c [ARC111C] Too Heavy

- 作者：Staque（UID 592463）
- 发布时间：2026-03-23 16:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vpll7ujo

首先根据经典结论，对 $(i, p_i)$ 连边一定会形成若干个环，每一次有效的移动就是把一个环拆成两个，直到拆成 $n$ 个自环。次数的话就是 $n - k$，其中 $k$ 是环数，证明显然。如果初始状态有拿着别人的行李且无法交换的，显然无解，否则我们按照 $b_{p_i}$ 从大到小考虑，因为 $b_{p_i} < a_i$，而 $b_{p_i}$ 又是最大的未匹配 $b_i$，所以换过来的行李也不会拿不动，把 $i$ 和 $p_i$ 手里的东西交换，使得 $p_i$ 不用再交换，以此类推下一次也是一样合法的，这样就做完了。


::::success[AC Code]

```
#include <bits/stdc++.h>

bool MED;
using i64 = long long;
using namespace std;

#define PII pair<int, int>
#define fir first
#define sec second
const int N = 200005;

int n, top, a[N], b[N], p[N], vis[N];
PII stk[N];
priority_queue<PII> pq;

void Main() {
    cin >> n;
    for(int i = 1; i <= n; i++)
        cin >> a[i];
    for(int i = 1; i <= n; i++)
        cin >> b[i];
    for(int i = 1; i <= n; i++)
        cin >> p[i];
    for(int i = 1; i <= n; i++)
        if(p[i] != i && a[i] <= b[p[i]]) {
            cout << -1;
            return ;
        } else if(p[i] != i) {
            pq.push({b[p[i]], i});
        }
    while(!pq.empty()) {
        auto u = pq.top();
        pq.pop();
        if(vis[u.sec] || u.sec == p[u.sec]) continue;
        stk[++top] = {u.sec, p[u.sec]};
        vis[p[u.sec]] = 1;
        swap(p[u.sec], p[p[u.sec]]);
        pq.push({b[p[u.sec]], u.sec});
    }
    cout << top << "\n";
    for(int i = 1; i <= top; i++)
        cout << stk[i].fir << ' ' << stk[i].sec << "\n";
}

bool MST;
signed main() {
    ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
    fprintf(stderr, "%.3lf MB\n", (&MED - &MST) / 1048576.0);
    int TC = 1; while(TC--) Main();
    return 0;
}
```

::::

---

### 题解 6：题解：AT_arc111_c [ARC111C] Too Heavy

- 作者：Owenzjg（UID 515971）
- 发布时间：2026-10-20 19:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pdsrzdwv

贪心，我们把自己的行李和自己的编号不匹配，即还没有达到目标的人中体重最大的称为最大者。

每次让最大者把自己手中的货物给到正确的人，与之交换，直到他拿到自己的货物，即他已经不是最大者了。

考虑正确性。

如果方案是可达的，那么这样的交换每一次都至少可以使一个目标达成方案，如果恰好互相是对方的，那么可以使两个达成方案。显然是没有浪费任何步骤的，所以是好的。

如果过程中出现了体重最大的人都无法拿下的情况，那么考虑他作为体重最大的人都无法拿下，那个给出这个行李的人体重更小，肯定更无法拿下，所以必定无解。

于是可以实现，实现得似乎比较丑陋，定义了好几个函数，见谅。

参考代码：

```cpp
#include <bits/stdc++.h>
using namespace std;

const int maxn = 2e5+10;
pair<int,int> a[maxn];
int w[maxn];
int b[maxn],p[maxn];
int n;

bool check(int x){
    return b[p[x]] >= w[x];
}
pair<int,int> ans[maxn];
int top=0;
bool cmp(pair<int,int> a,pair<int,int> b){
    return a.first > b.first;
}
int main(){
 //   freopen("_.in","r",stdin);

    ios::sync_with_stdio(0);
    cin.tie(0);

    cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i].first , a[i].second=i , w[i]=a[i].first;
    for(int i=1;i<=n;i++) cin>>b[i];
    for(int i=1;i<=n;i++) cin>>p[i];

    sort(a+1,a+1+n,cmp);
    for(int i=1;i<=n;i++){
        int x=a[i].second;
        while(x != p[x]){
            int y=p[x];
            ans[++top]={x,y};
           // cout<<x<<" "<<y<<"\n";
            if(check(y) || check(x)){
                cout<<-1;return 0;
            }
            swap(p[y],p[x]);
        }
    }
    cout<<top<<"\n";
    for(int i=1;i<=top;i++) cout<<ans[i].first<<" "<<ans[i].second<<"\n";
    return 0;
}
```

本文使用 ChatGPT 辅助检查错别字并规范 Markdown、LaTeX 排版。

---

### 题解 7：题解：AT_arc111_c [ARC111C] Too Heavy

- 作者：终焉折枝（UID 837396）
- 发布时间：2026-09-25 16:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/499osn11

### Arc111_c *1750

[C - Too Heavy](https://atcoder.jp/contests/arc111/tasks/arc111_c)

给出 $n$ 个人，每一个人都有体重 $a_i$，行李重量 $b_i$，现在拿的是 $p_i$ 人的行李，当这个人拿到的行李的重量大于等于当前体重的时候就无法继续执行交换两个人的行李的操作，问最少需要交换的次数，并给出任意一种构造方式。

$1 \le n \le 2 \times 10 ^ 5$。

---

我的做法好像是 $\mathcal{O}(n)$ 的。

首先不难发现行李之间会构成置换环，置换环之间独立，简单模拟发现置换环的操作次数是环大小减去 $1$，那么最终的操作次数是好确定的，感性理解，每次操作可以使得一个人的行李归位。

对于不合法的情况，也是好确定的，只要最开始拿到的行李不卡死在手上，这就是一定有构造方案的。

接下来考虑给出构造，我的第一个思路是遍历环，根据定义 $a \to b$ 的这条边代表 $a$ 这个人拿着 $b$ 的行李，如果交换这两个人那么会使得 $b$ 拿到自己的行李，$b$ 就封死了，不能进行接下来的操作，那么环变更，$a \to p_b$，模拟这样的操作。不断在环上转，直到操作次数达到 $sz -1 $。

核心代码如下：

```c++
inline void dfs(int u){
    int nxt = p[u];
    int cnt = 0;
    vis[u] = 1;
    while(nxt != u){
        vis[nxt] = 1;
        cnt ++;
        nxt = p[nxt];
    }
    if(cnt == 1){
        ans.push_back({u, p[u]});
        return;
    }
    int swp = 0, lst = u;
    nxt = p[u];
    while(swp != cnt){
        if(b[p[nxt]] < a[lst]){
            ans.push_back({lst, nxt});
            p[lst] = p[nxt];
            swp ++;
        }
        lst = nxt;
        nxt = p[nxt];
    }
}
```

但是这样获得了遗憾的 $31 / 47$ 通过，问题出在哪？

原来是已经归位的不能进行交换，需要打上标记。于是就通过了：

```c++
inline void dfs(int u){
    int nxt = p[u];
    int cnt = 0;
    vis[u] = 1;
    while(nxt != u){
        vis[nxt] = 1;
        cnt ++;
        nxt = p[nxt];
    }
    if(cnt == 1){
        ans.push_back({u, p[u]});
        return;
    }
    int swp = 0, lst = u;
    nxt = p[u];
    while(swp != cnt){
        if(b[p[nxt]] < a[lst] && !used[lst]){
            ans.push_back({lst, nxt});
            used[nxt] = 1;
            p[lst] = p[nxt];
            swp ++;
        }
        lst = nxt;
        nxt = p[nxt];
    }
}
```

耗时 54ms，可这真的是对的吗？我陷入沉思...坏事了，好像会被 hack 到 $n ^ 2$。

我们考虑用一个大单环，这样因为前一个打标记，会使得我们的程序在上面一直转圈。

于是我开始思考如何做到严格 $\mathcal{O}(n)$。

> 对于不合法的情况，也是好确定的，只要最开始拿到的行李不卡死在手上，这就是一定有构造方案的。

对啊，那么这样的话，一定不会出现卡死在手上的情况！那么我们每次遍历一个环，找到这个环内的最大的体重的人，用他作为工具人，以他为起点直接向后一路用 $mx$ 交换即可得到最终的答案。

> 这人咕咕嘎嘎说啥呢？

简单来说就是我们如果有 $a$ 这人是体重最大的，那么对于 $a \to b \to c \to a$ 的这样的情况，我们先把 $b$ 的答案直接还给 $b$，$a$ 拿到 $b$ 现在拿的行李，$a$ 一定不会卡死（$a$ 要是卡死了那么 $b$ 早就被卡死了），这个时候再用 $a$ 去和他当前手里拿的行李对应的人进行交换...

这样我们就做到了严格的 $\mathcal{O}(n)$ 做法。

```c++
#include<bits/stdc++.h>
using namespace std;

#ifdef ZHONGYAN_ZHEZHI
#include<algo/debug.h>
#else
#define debug(...) 42
#endif

const int N = 20000005;
int n;
int a[N], b[N], p[N];

/*
2:30
置换环的问题
感觉不合法的情况应该只有 a[i] <= b[p[i]] 的时候
2:43
想法是把置换环建图建出来，然后遍历每个置换环算答案。
3:06
置换环直接相邻的交换，符合条件的换，不符合的不换
换的记录指针，下一次跳过，这样是 O(n) 的
3:30
虽然过了但是。。。草，好像不对。
3:47
原来可以直接构造啊，那简单多了。
*/

bool vis[N], used[N];
pair<int, int> ans[N];
int tot = 0;

inline void dfs(int u){
    int nxt = p[u];
    int mx = u;
    vis[u] = 1;
    while(nxt != u){
        vis[nxt] = 1;
        if(a[nxt] > a[mx]) mx = nxt;
        nxt = p[nxt];
    }
    if(p[mx] == mx) return;
    int cur = p[mx];
    while(cur != mx){
        ans[++ tot] = {mx, cur};
        cur = p[cur];
    }
}

inline void solve(){
    cin >> n;
    for(int i = 1;i <= n;i ++) cin >> a[i];
    for(int i = 1;i <= n;i ++) cin >> b[i];
    for(int i = 1;i <= n;i ++) cin >> p[i];
    for(int i = 1;i <= n;i ++){
        if(i != p[i] && a[i] <= b[p[i]]){
            cout << -1 << '\n';
            return;
        }
    }
    for(int i = 1;i <= n;i ++){
        if(!vis[i]) dfs(i);
    }
    cout << tot << '\n';
    for(int i = 1;i <= tot;i ++){
        cout << ans[i].first << ' ' << ans[i].second << '\n';
    }
}

int main(){
    #ifdef ZHONGYAN_ZHEZHI
    // freopen("test.in", "r", stdin);
    // freopen("ans1.out", "w", stdout);
    #endif
    cin.tie(0) -> ios::sync_with_stdio(0);
    int T = 1;
    // cin >> T;
    while(T --) solve();
    #ifdef ZHONGYAN_ZHEZHI
        cerr << "Time: " << 1.0 * clock() / CLOCKS_PER_SEC << " s\n ";
    #endif
    return 0;
}
```

时间复杂度 $\mathcal{O}(n)$。

---

### 题解 8：题解：AT_arc111_c [ARC111C] Too Heavy

- 作者：Aohana（UID 1343201）
- 发布时间：2026-09-14 13:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/h6mnom9j

### Solution

先考虑一下什么时候无解。

显然是存在初始时某个人行李重量大于等于自己的体重，且这个物品不是自己的。

然后，我们再考虑一般情况。

这个问题直觉告诉我们可能和图论是有关的，考虑进行转化。

比如说，如果 A 拿了 B 的行李。B 拿了 C 的行李，C 拿了 A 的行李。

那么他们三个人就构成一个环。

我们只需要把环内体重最大的人作为一个中转站，这样这个环上的所有人都可以和对应的人进行交换。

毕竟我们已经把不合法情况特判掉了，那么现在环上的所有人的行李重量一定小于自身体重。

也一定是小于体重最大的人的体重的，所以中途不会出现无法交换的情况。

交换的过程中，简单记录一下方案即可，详见代码。

```
#include <cstdio>
#include <cstring>
#include <iostream>
#include <algorithm>

#define x first
#define y second

using namespace std;

typedef pair <int, int> PII;

const int N = 200010;

int n;
int a[N], b[N], p[N];
int id[N];
bool st[N];
int circle[N];
PII ans[N];
int tot;

bool cmp(int x, int y)
{
	return a[x] < a[y];
}

int main()
{
	scanf("%d", &n);
	for (int i = 1; i <= n; i ++ ) scanf("%d", &a[i]);
	for (int i = 1; i <= n; i ++ ) scanf("%d", &b[i]);
	for (int i = 1; i <= n; i ++ ) 
	{
		scanf("%d", &p[i]);
		id[p[i]] = i;
	}
	
	for (int i = 1; i <= n; i ++ ) 
		if (a[i] <= b[p[i]] && i != p[i])
		{
			puts("-1");
			return 0;
		}
	
	for (int i = 1; i <= n; i ++ )
		if (!st[i] && i != p[i])
		{
			int v = i, cnt = 0;
			while (!st[v])
			{
				st[v] = true;
				circle[ ++ cnt] = v;
				v = p[v];
			}
			
			sort(circle + 1, circle + 1 + cnt, cmp);
			for (int j = 1; j < cnt; j ++ )
			{
				int u = circle[j];
				ans[ ++ tot] = {u, id[u]};
				p[id[u]] = p[u];
				id[p[u]] = id[u];
			}
		}
	
	printf("%d\n", tot);
	for (int i = 1; i <= tot; i ++ ) printf("%d %d\n", ans[i].x, ans[i].y);
	return 0;
}
```

---

### 题解 9：题解：AT_arc111_c [ARC111C] Too Heavy

- 作者：wjyppm1403（UID 578829）
- 发布时间：2025-10-25 21:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u0c2w3cf

先特判掉非法位置无法交换导致卡死在自己手里的无解情况。

考虑最终状态是让 $p_{i}=i$，考虑每个 $i$ 向 $p_i$ 连边，就可以得到依照 $n$ 个边的图，最终目标就是将这个图里面修改包含 $n$ 个自环，有引理：

> 把一个长度为 $n$ 的环变成 $n$ 个自环，最少需要 $n-1$ 次交换操作。

具体来说，我们可以通过固定一个点，让后不断交换到正确的位置即可。

![](https://cdn.luogu.com.cn/upload/image_hosting/g81ku4y9.png)

因此，总的最小交换次数就是：$(\sum_{i\in S} len_i -1)=n-|S|$。其中 $S$ 表示置换环的集合，$len$ 表示置换环长度。


我们现在能够知道答案下界，但是我们不知道能否取到这个下界。大胆猜想一定能够取到，考虑贪心的构造，我们每一个环考虑，每次选择没有匹配中物品种类最小的，然后让它变成自环。这样处理下去一定能构造出解。模拟即可，时间复杂度 $O(n)$。

~~这个唐不会变成自环怎么处理连边关系导致过来看题解。~~

---

### 题解 10：题解：AT_arc111_c [ARC111C] Too Heavy

- 作者：TP2010（UID 1636468）
- 发布时间：2026-10-12 08:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/53xujh57

如果有开始就拿不动且拿错的情况，可以直接判掉。然后，我们再把拿不动且没拿错的人忽略掉。

考虑分为两类人。

- 第一类：$a_i> b_i$。

  - 我们可以注意到，如果第一类的 $i$ 拿对了，他是不会和别人换的，可以把这部分忽略。

- 第二类：$a_i\le b_i$，且 $i$ 拿错了行李。

考虑先满足第二类人：

对于 $a_i<b_i$，如果 $p_j=i$，此时 $i$ 和 $j$ 可以直接交换，且 $j$ 手上的 $b$ 会减小，$i$ 直接退出，所以不会变劣。

然后我们就把所有第二类人解决了。

进一步观察到，$p$ 可以形成若干个环，只有环内的可以交换。

剩下的就要避免出现第一类人累死的情况，我们只要让每个环内都从 $a$ 最大的人开始换即可，每次让最大的人把行李交给所属的人，这样就可以解决。

至于是否最优？

一个置换环用交换的方式一次可以断成两个环，那么就需要至少 $n-1$ 次交换。这里我们确实是达到了这个下界。

复杂度线性。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define LG(x) (31^__builtin_clz(x))
#define ll long long 
#define pii pair<int,int>
#define x first
#define y second
const int N=200005,inf=1e9+7;

namespace Fastio{
    #define SIZIO (1<<22)
    #define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
    #define pc(c) ((wrp==wbuf+SIZIO)&&(fwrite(wbuf,1,SIZIO,stdout),wrp=wbuf),(*wrp++)=c)
    char buf[SIZIO+1],*rp1,*rp2;
    char wbuf[SIZIO+1],*wrp=wbuf;
    inline int read(){
        int d=0;char ch=gc();
        while (!isdigit(ch)) ch=gc();
        while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
        return d;
    }
    inline void read(char &c){c=gc();while(c<33||c>126) c=gc();}
    inline void cmax(int &x,int y) {(x<y)&&(x=y);} 
    inline void cmin(int &x,int y) {(x>y)&&(x=y);} 
};using namespace Fastio;

int n,a[N],b[N],p[N],ip[N];
vector <pii> ver;

inline void Swap(int i,int j){
    swap(ip[p[i]],ip[p[j]]),swap(p[i],p[j]);
    ver.push_back({i,j});
}

int vis[N],stk[N],tp;

signed main(){
    n=read();
    for (int i=1;i<=n;i++) a[i]=read();
    for (int i=1;i<=n;i++) b[i]=read();
    for (int i=1;i<=n;i++) p[i]=read(),ip[p[i]]=i;
    for (int i=1;i<=n;i++) if (a[i]<=b[p[i]]&&p[i]!=i) {puts("-1");return 0;}
    for (int i=1;i<=n;i++) if (a[i]<b[i]&&p[i]!=i) Swap(i,ip[i]);
    for (int i=1;i<=n;i++){
        if (p[i]!=i){
            int x=i,pos=0,mx=0;tp=0;
            while (!vis[x]) {
                vis[x]=1,stk[++tp]=x;
                if (a[x]>a[mx]) mx=x,pos=tp;
                x=p[x];
            }
            for (int j=pos%tp+1;j!=pos;j=j%tp+1) Swap(mx,stk[j]);
        }
    }
    printf("%d\n",ver.size());
    for (pii i:ver) printf("%d %d\n",i.x,i.y);
    return 0;
}
```
:::

---

### 题解 11：题解：AT_arc111_c [ARC111C] Too Heavy

- 作者：StarRoam（UID 541499）
- 发布时间：2025-03-27 15:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ymkki3eu

[题目传送门](https://www.luogu.com.cn/problem/AT_arc111_c)


 - 我们首先考虑无解的情况，即此时有一对交换不且位置并不匹配。


 - 接着考虑如何构造方案，此时有一个贪心思想：我们只要尽量拿重量小的物品作为交换的中转站即可，每次选择没有匹配的人中物品重量最小的一个，向拥有他所对应的物品的人进行交换，因为这样所交换的物品重量是单调不降的，则两人之间一定可以交换。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=2e5+5;
int n,p[N];
ll a[N],b[N];
int trk[N];
struct Data{
	ll w;
	int num;
}t[N];
struct ANS{
	int x,y;
}ans[N];
bool cmp(Data px,Data py){
	return px.w<py.w;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	for(int i=1;i<=n;i++)
		cin>>b[i];
	for(int i=1;i<=n;i++)
	{
		cin>>p[i];
		if(b[p[i]]>=a[i]&&i!=p[i]){
			cout<<"-1";
			return 0;
		}
		t[i]=Data{b[p[i]],i};
		trk[p[i]]=i;
	}
	sort(t+1,t+n+1,cmp);
	int cnt=0;
	for(int i=1;i<=n;i++)
	{
		int now=t[i].num;
		while(now!=trk[now])
		{
			int x=now,y=trk[now];
			ans[++cnt]=ANS{x,y};
			swap(p[x],p[y]);
			trk[p[x]]=x,trk[p[y]]=y;
		}
	}
	cout<<cnt<<"\n";
	for(int i=1;i<=cnt;i++)
		cout<<ans[i].x<<" "<<ans[i].y<<"\n";
	return 0;
}
```

---

