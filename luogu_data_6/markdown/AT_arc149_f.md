# AT_arc149_f [ARC149F] Rational Number System

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc149_f

## 题目描述

设 $r > 1$ 为有理数，$p$ 为 $r$ 的分子，$q$ 为 $r$ 的分母。即 $p, q$ 是正整数，满足 $r = \frac{p}{q}$ 且 $\gcd(p, q) = 1$。

正整数 $n$ 的 **$r$ 进制展开** 定义为满足以下所有条件的整数序列 $(a_1, \ldots, a_k)$：

- $a_i$ 是 $0$ 到 $p-1$ 之间的整数；
- $a_1 \neq 0$；
- $n = \sum_{i=1}^k a_i r^{k-i}$。

可以证明，任意正整数 $n$ 都有唯一的 $r$ 进制展开。

------

给定正整数 $p, q, N, L, R$，其中 $p, q$ 满足 $1.01 \leq \frac{p}{q}$。

将所有不超过 $N$ 的正整数，按其 $\frac{p}{q}$ 进制展开的字典序从小到大排列，输出第 $L, L+1, \ldots, R$ 个正整数。

注意，正整数的输入输出均使用通常的十进制表示。

::::info[什么是数列的字典序？]
设数列 $A = (A_1, \ldots, A_{|A|})$，$B = (B_1, \ldots, B_{|B|})$，若满足下列 1 或 2，则称 $A$ 的字典序小于 $B$：

1. $|A| < |B|$ 且 $(A_1, \ldots, A_{|A|}) = (B_1, \ldots, B_{|A|})$；
2. 存在整数 $1 \leq i \leq \min\{|A|, |B|\}$，同时满足：
   - $(A_1, \ldots, A_{i-1}) = (B_1, \ldots, B_{i-1})$；
   - $A_i < B_i$。
::::

## 输入格式

输入通过标准输入给出，格式如下：

> $p$ $q$ $N$ $L$ $R$

## 输出格式

输出 $R-L+1$ 行。第 $i$ 行输出所有不超过 $N$ 的正整数，按 $\frac{p}{q}$ 进制展开的字典序从小到大排列时，第 $L+i-1$ 个正整数。

输出正整数时请使用十进制表示。

## 样例

### 样例输入 #1

```text
3 1 9 1 9
```

### 样例输出 #1

```text
1
3
9
4
5
2
6
7
8
```

### 样例输入 #2

```text
3 2 9 1 9
```

### 样例输出 #2

```text
1
2
3
4
6
9
7
8
5
```

### 样例输入 #3

```text
3 2 9 3 8
```

### 样例输出 #3

```text
3
4
6
9
7
8
```

### 样例输入 #4

```text
10 9 1000000000000000000 123456789123456789 123456789123456799
```

### 样例输出 #4

```text
806324968563249278
806324968563249279
725692471706924344
725692471706924345
725692471706924346
725692471706924347
725692471706924348
725692471706924349
653123224536231907
653123224536231908
653123224536231909
```

## 提示

### 约束条件

- $1 \leq p, q \leq 10^9$
- $\gcd(p, q) = 1$
- $1.01 \leq \frac{p}{q}$
- $1 \leq N \leq 10^{18}$
- $1 \leq L \leq R \leq N$
- $R - L + 1 \leq 3 \times 10^5$

### 样例解释 1

$9$ 以下正整数的 $3$ 进制展开如下：

```
1: (1), 2: (2), 3: (1, 0), 4: (1, 1), 5: (1, 2), 6: (2, 0), 7: (2, 1), 8: (2, 2), 9: (1, 0, 0)。
```

### 样例解释 2

$9$ 以下正整数的 $\frac{3}{2}$ 进制展开如下：

```
1: (1), 2: (2), 3: (2, 0), 4: (2, 1), 5: (2, 2), 6: (2, 1, 0), 7: (2, 1, 1), 8: (2, 1, 2), 9: (2, 1, 0, 0)。
```

例如 $6$ 的 $\frac{3}{2}$ 进制展开为 $(2, 1, 0)$，因为 $2 \cdot \left(\frac{3}{2}\right)^2 + 1 \cdot \frac{3}{2} + 0 \cdot 1 = 6$。

### 样例解释 3

输入样例 2 的输出中，第 $3$ 到第 $8$ 个即为答案。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：ARC149F 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2024-05-14 15:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3e9fc0eu

[Problem Link](https://www.luogu.com.cn/problem/AT_arc149_f)

**题目大意**

> 给定 $p,q$，求 $1\sim n$ 中在 $\dfrac pq$ 进制下字典序第 $L\sim R$ 小的数。
>
> 数据范围：$n\le 10^9,\dfrac pq\le 1.01$。

**思路分析**

考虑把 $1\sim n$ 建 Trie，那么在一个数字串后面加一个字符 $c$ 相当于 $px\to qx+c$，例如 $n=23,\dfrac pq=1.5$ 的数字 Trie 形如下图：

![](https://img.atcoder.jp/arc149/88325a3ed9162c4859e2ac019d029292.png)

注意到该 Trie 的 dfs 序即为字典序，因此我们在 Trie 树上 dfs，我们只要求出若干连续的儿子的子树大小之和，最终找到第 $L$ 个点后按 dfs 序连续输出 $R-L+1$ 个数即可。

又因为这棵 Trie 的 bfs 序即为 $1\sim n$，因此这些儿子 $[x,y)$的子树在每一层上的标号都是连续的。

因此我们遍历每一层，求出 $[x,y)$ 在该层的第一个儿子，这是简单的，求出区间内节点数即可，可以 $\mathcal O(d)$ 求值。

时间复杂度 $\mathcal O(d^2\log p)$。

**代码呈现**

```cpp
#include<bits/stdc++.h>
#define ll long long
#define LL __int128
using namespace std;
ll p,q,n,L,R;
ll son(ll u) { return u?min((LL)n+1,(LL)(u+q-1)/q*p):1; }
ll f(ll x,ll y) { //sum siz[x,y)
	ll ans=0;
	for(;x<y;x=son(x),y=son(y)) ans+=y-x;
	return ans;
}
void dfs(ll u) {
	if(R<=0) exit(0);
	--L,--R;
	if(L<=0) printf("%lld\n",u);
	if(u%q) return ;
	ll x=son(u),y=min(n,!u?p-1:x+p-1),z=x;
	if(L>0) {
		ll l=x+1,r=y+1;
		while(l<=r) {
			ll mid=(l+r)>>1;
			if(f(x,mid)<L) z=mid,l=mid+1;
			else r=mid-1;
		}
	}
	if(z>x) {
		ll t=f(x,z);
		L-=t,R-=t;
	}
	for(ll v=z;v<=y;++v) dfs(v);
}
signed main() {
	scanf("%lld%lld%lld%lld%lld",&p,&q,&n,&L,&R);
	++L,++R,dfs(0);
	return 0;
}
```

---

### 题解 2：ARC149F Rational Number System 题解

- 作者：Nathaly（UID 225625）
- 发布时间：2023-04-14 22:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5ubvazqd

## 题解

首先考虑，如果给定正整数 $x$，怎么把它转化成 $\frac{p}{q}$ 进制数。这显然就是，每次提取 $x\bmod p$ 作为当前位，然后令 $x\gets \lfloor\frac{x}{p}\rfloor\times q$。这同时也说明了 $\frac{p}{q}$ 进制数的长度不会超过 $\log_{\frac{p}{q}} N\le 4200$。

非整数进制的一个很大的麻烦是，它的一个表示 $(a_1,a_2,\dots,a_k)$ 不一定对应一个整数。但有一个很强的性质：对于一个正整数 $x=(a_1,a_2,\dots,a_k)$，所有的 $(a_1,a_2,\dots,a_i)$，其中 $1\le i\le k$，对应的都是整数。

也就是说，可以用这样的方法生成所有正整数：从数字 $0$ 开始，每次取出一个已经被生成出来的数 $x$，若 $q\mid x$，则 $\frac{px}{q},\frac{px}{q}+1,\dots,\frac{px}{q}+p-1$ 这些数都可以通过在 $x$ 的 $\frac{p}{q}$ 进制表示的末尾添加上一个数来生成。

这个生成的过程形成了一个 Trie 的结构，并且这棵 Trie 的 BFS 序一定是 $1,2,\dots,N$。考虑现在要求出 Trie 上字典序第 $L$ 大的路径对应的数字，从前往后逐位确定，每次进行一个二分，假设当前需要 check 的是 $m$，我们需要支持的就是查询 Trie 上当前节点的编号 $\ge m$ 的所有儿子的子树大小之和。由于 BFS 序是按顺序排列的，所以这些子树内深度相同的点形成了一段区间。只需要算出这段区间的左右端点即可，而这是好算的。单次 check 的时间复杂度是 $O(\log_{\frac{p}{q}} N)$，而至多需要查询 $\log_{\frac{p}{q}} N\times \log p$ 次，于是这一部分的时间复杂度是 $O(\log^2_{\frac{p}{q}} N\times\log p)$。

现在我们知道了字典序第 $L$ 小的节点是哪个，需要求出第 $(L+1)\dots R$ 小的节点。模拟 DFS 并回溯的过程即可做到 $O(R-L)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define For(Ti,Ta,Tb) for(int Ti=(Ta);Ti<=(Tb);++Ti)
#define Dec(Ti,Ta,Tb) for(int Ti=(Ta);Ti>=(Tb);--Ti)
#define Debug(...) fprintf(stderr,__VA_ARGS__)
using ll = __int128;
int p, q; ll n, L, R;
istream& operator>>(istream& is, ll& x) {
    long long y; is >> y;
    x = y;
    return is;
}
ostream& operator<<(ostream& os, ll& x) {
    return os << (long long)(x);
}
ll Pre(ll x) {
    return x - x % q;
}
ll Next(ll x) {
    return x + (q - x % q) % q;
}
ll Count(ll l, ll r) {
    ll res = 0;
    while (l <= r) {
        res += r - l + 1;
        l = Next(l), r = Pre(r);
        l = l / q * p, r = min(n, r / q * p + p - 1);
    }
    return res;
}
vector<ll> ans;
void DFS(ll u, ll st, bool push = 1) {
    if (u > n) return;
    if (int(ans.size()) >= R - L + 1) {
        for (ll x : ans) cout << x << '\n';
        exit(0);
    }
    if (u && push) ans.push_back(u);
    if (u % q) return;
    if (!u) st = max(st, ll(1));
    For(i, st, p - 1) {
        if (u / q * p + i > n) break;
        DFS(u / q * p + i, 0);
    }
}
int main() {
    ios::sync_with_stdio(false), cin.tie(nullptr);
    cin >> p >> q >> n >> L >> R;
    ll u = 0, k = L;
    while (k) {
        if (u) --k;
        if (!k) break;
        ll l = u / q * p + (u ? 0 : 1), r = u / q * p + p - 1, st = l;
        while (l < r) {
            ll mid = (l + r) / 2;
            if (Count(st, mid) >= k) r = mid;
            else l = mid + 1;
        }
        if (l > st) k -= Count(st, l - 1);
        u = l;
    }
    ans.push_back(u);
    ll pre = -1;
    while (1) {
        DFS(u, pre + 1, 0);
        pre = u % p, u = u / p * q;
    }
    return 0;
}
```

---

### 题解 3：神仙提

- 作者：Spasmodic（UID 121027）
- 发布时间：2022-10-22 09:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/m968ztz3

容易证明 $\forall n\in \mathbb N^+$，$n$ 的 base-r expression 存在且唯一。考虑建立一个 trie 表示 $1\sim n$ 的 base-r expression，例如 $n=23,r=\frac{3}{2}$ 如下图所示：

![](https://img.atcoder.jp/arc149/88325a3ed9162c4859e2ac019d029292.png)

那么我们利用 dfs 就可以轻松找出 $x$ 在树上的后继，问题转化为查询字典序第 $l$ 小的数。

考虑 dfs，每次对儿子二分查找，转化为如何快速计算儿子子树大小的前缀和，这个显然可以在 $O(d)$ 时间内找出，$d$ 为树的深度。

复杂度是 $O(d^2\log n+len)$，$len$ 为区间长度。

代码很好写，不放了。

---

