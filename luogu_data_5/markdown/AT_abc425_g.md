# AT_abc425_g [ABC425G] Sum of Min of XOR

- 难度：提高+/省选−（difficulty=5）
- 标签：字典树 Trie, 位运算
- 提供者：洛谷
- 时间限制：2500 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc425_g

## 题目描述

有两个正整数 $N,M$，和一个长度为 $N$ 的非负整数序列 $A$。

求 $\displaystyle \sum_{x=0}^{M-1} \min_{1\le i\le N} \left(x\oplus A_i \right)$。

其中 $\oplus$ 表示位异或。

## 输入格式

第一行，两个数 $N,M$。

第二行 $N$ 个数，代表序列 $A$。

## 输出格式

输出仅一行，上式的答案。

## 样例

### 样例输入 #1

```text
2 4
1 2
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
6 5
0 1 2 3 4 5
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10 8762
347 883 264 816 533 306 190 880 624 279
```

### 样例输出 #3

```text
34912221
```

## 提示

$1\le N\le 2\times 10^5$

$1\le M\le 10^9$

$0\le A_i \le 10^9$

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：codwarm（UID 775993）
- 发布时间：2025-10-01 17:31
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/q3ce794q

# **G - Sum of Min of XOR**

自己想的一个比较不同的做法。

好写好理解。$0$ 观察。$0$ 注意力。

## 题意

令 $m = M - 1$。

求 $\displaystyle \sum_{x=0}^{m} \min_{1\le i\le N} \left(x\oplus a_i \right)$。

$M,a_i \le 10 ^ 9,N \le 2\times10^5$。

## 做法

若 $m$ 比较小，则可以建 trie 树，遍历 $0$ 到 $m$，从高位到低位，每次能往相同的走就尽量走。

不能的话则第 $i$ 位会为答案增加一个 $2^i$ 的贡献。

这启发我们去计算 trie 每一个树上的节点产生了多少贡献。

即大概是求一个节点会被多少个数走到，然后有多少个数会向 $0/1$ 走。

但这似乎有点困难。

因为走到一个节点上的数是多个区间。

还有 $m$ 的限制，这导致了一个节点向 $0/1$ 走的数的个数还不一样。

想想看，如果 $m=2^k-1$，那么可以保证的是 trie 树上任何一个节点

向 $0/1$ 走的数个数都是一样的。

在 dfs 的过程中维护当前位和走到当前节点的数的个数即可。

容易想到我们可以把 $[0,m]$ 拆成若干个长度为 $2^k$ 的区间来做。

具体来说，就是先找到一个极大的区间 $[0,2^k-1]$，然后继续去拆 $[2^k,m]$。

对于一个 $[x,x + 2^k-1]$ 的区间，我们可以先在 trie 树上找到他们共同的父亲，然后再跑 dfs。

这样就等价于 $m=2^k-1$ 的问题了。

```cpp
int n,m,a[N];
int son[N * 32][2],tot;
void insert(int x)
{
	int p = 0;
	for (int j = 30;j >= 0;j--)
	{
		int ch = (x >> j & 1);
		if (!son[p][ch]) son[p][ch] = ++tot;
		p = son[p][ch];
	}
}
ll ans = 0;
void solve(int x,int w,int cnt)
{
	if (!son[x][0] && !son[x][1]) return;
	if (son[x][0] && son[x][1])
	{
		solve(son[x][0],w-1,cnt/2);
		solve(son[x][1],w-1,cnt/2);
	}
	else if (son[x][0])
	{
		ans += ((1ll<<w) * cnt / 2);
		solve(son[x][0],w-1,cnt);	
	}
	else{
		ans += ((1ll<<w) * cnt / 2);
		solve(son[x][1],w-1,cnt);
	}
}

void solvemain()
{
	cin >> n >> m;
	m--;
	rep(i,1,n) cin >> a[i],insert(a[i]); 

	for (int i = 30;i >= 0;i--)
		if (m >> i & 1)
		{
			int p = 0,cnt = (1<<i);
			for (int j = 30;j >= i;j--)
			{
				int ch = (m >> j & 1);if(j==i)ch=0;
				if (son[p][ch])p=son[p][ch];
				else p = son[p][!ch],ans += cnt * (1ll<<j); 
			}
			solve(p,i - 1,cnt);		
		}
	
	int p = 0,cnt = 1; // 还剩下一个 [m,m]
	for (int j = 30;j >= 0;j--)
	{
		int ch = (m >> j & 1);
		if (son[p][ch])p=son[p][ch];
		else p = son[p][!ch],ans += cnt * (1ll<<j); 
	}	
	cout << ans << endl;
}
```

---

### 题解 2：题解：[ABC425G] Sum of Min of XOR

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-09-28 19:42
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/a40nmman

01 字典树是一定要建的。

$O(M\log \max A)$ 的做法，不必多说。

设 $0$ 为根，$l_i$ 为 $i$ 号点的左儿子（对应 $0$），$r_i$ 为 $i$ 号点的右儿子（对应 $1$），字典树建 $30$ 层。

为什么要建 $30$ 层？因为 $10^9<2^{30}$。

- - -

设 $f(id,m,dep)$ 表示在看 $id$ 号点，其 $m$ 一定在 $[0,2^{dep+1})$ 的范围内 $\sum_{x=0}^{\color{red}m} \min_{1\le i\le N}(x\oplus A_i)$ 的结果。显然答案为 $f(0,M-1,29)$。

下面分类讨论。

- 当 $id$ 号点是叶子时，直接返回 $0$。
- 当 $id$ 号点只有左儿子时：
  - 当 $m<2^{dep}$，全都不用在此层做贡献，返回 $f(l_{id},m,dep-1)$。
  - 否则其中 $2^{dep}$ 个数都可以不为答案做贡献，但 $[2^{dep},m]$ 的数都要做贡献，所以返回 $f(l_{id},2^{dep}-1,dep-1)+f(l_{id},m-2^{dep},dep-1)+2^{dep}(m-2^{dep}+1)$。
- 当 $id$ 号点只有右儿子时：
  - 当 $m<2^{dep}$ 时，全都要在此层做贡献，返回 $f(r_{id},m,dep-1)+(m+1)\cdot2^{dep}$。
  - 否则前 $2^{dep}$ 个数都要为答案做贡献，其余不用，所以返回 $f(r_{id},2^{dep}-1,dep-1)+f(r_{id},m-2^{dep},dep-1)+2^{2dep}$。
- 当 $id$ 号点有两个儿子时：
  - 当 $m<2^{dep}$ 时，全都往左儿子走，返回 $f(l_{id},m,dep-1)$。
  - 否则前 $2^{dep}$ 个数往左走，其余往右走，所以返回 $f(l_{id},2^{dep}-1,dep-1)+f(r_{id},m-2^{dep},dep-1)$。

- - -

这样看着会 T，实则会 T。考虑优化。

注意到 T 的原因是在只有一个儿子时重复递归一个点，但总有一次遍历时 $m=2^{dep}-1$。而在 $m=2^{dep}-1$ 时遍历后 $m$ 一定也是这样的形式。

那么我们给 $m=2^{dep}-1$ 时专门搞记忆化即可。

时间复杂度 $O(N\log \max A)$。

[Submission](https://atcoder.jp/contests/abc425/submissions/69706661)

---

### 题解 3：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：xixisuper（UID 580107）
- 发布时间：2025-09-28 15:10
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/4o2mb6kp

水 G。

## 思路

首先考虑对于一个 $x$ 怎么计算 $\min(x\oplus A_i)$？[出门右转字典树](https://oi.wiki/string/trie/)。

我们只关心 01-trie 的形态，所以先把整个 01-trie 建下来。然后考虑对这棵 01-trie 进行 dfs。一个比较简单的思路就是在 dfs 的时候下传一个值域区间，**区间内数满足求其 $\min(x\oplus A_i)$ 时会走到当前节点**。但是有一个小问题，那就是实际上满足条件的这些数在值域上并不会连在一起，而是分开排布，如何解决？

由于我们对 trie 进行 dfs 时是从高到低位考虑，所以最开始时的区间一定是 $[0,M)$，而第一次分岔必然是分成 $[0,2^k),[2^k,M)$ 两部分区间。不难发现，当我们往下走的时候，**对答案的贡献是可以拆位进行计算的**，$2^k$ 及更大的位数我们实际上是不需要考虑的，于是你发现问题被归约为了规模更小的子问题。

可是这是理想的情况，即 $0$ 或者 $1$ 都可以走，如果其中一条边在 trie 上不存在怎么办？如果一边不能走，则我们只能把这一边的所有数全部转移到另一边，而由于我们不考虑比当前更大的位数，**所以实际上我们是把相同值域内的数多跑了一遍，而这些数在当前值域内仍旧是连续的。**

于是我们就可以在 dfs 时记录下两个值：

- `block` 表示覆盖当前整个值域的次数。
- `rest` 表示没有完全覆盖的部分（即 $[0,\text{rest})$ 内的数）。

根据 01 边的有无直接转移就好啦！

## 代码

```cpp
#include <iostream>
#include <algorithm>
#define ll long long
using namespace std;
const ll N=2e5+10;
ll trie[N<<5][2],n,ans,m,tot=1;
void dfs(ll now,ll block,ll rest,ll dep){
	if(dep<0) return;
	if(trie[now][1]!=0&&trie[now][0]!=0){
		dfs(trie[now][1],block,max(rest-(1LL<<dep),0LL),dep-1);
		dfs(trie[now][0],block+(rest>=(1LL<<dep)),(rest>=(1LL<<dep)?0:rest),dep-1);
	}
	else{
		ans+=(1LL<<dep)*(1LL<<dep)*block;
		if(trie[now][1]){
			ans+=(1LL<<dep)*min(rest,(1LL<<dep));
			dfs(trie[now][1],block*2LL+(rest>=(1LL<<dep)),rest%(1LL<<dep),dep-1);
		}
		else{
			ans+=(1LL<<dep)*max(0LL,rest-(1LL<<dep));
			dfs(trie[now][0],block*2LL+(rest>=(1LL<<dep)),rest%(1LL<<dep),dep-1);
		}
	}
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(ll i=1;i<=n;i++){
		ll now=1,a;cin>>a;
		for(ll j=31;j>=0;j--){
			ll way=(a>>j)&1;
			if(!trie[now][way]) trie[now][way]=++tot;
			now=trie[now][way];
		}
	}
	dfs(1,0,m,31);
	cout<<ans;
	return 0;
} 
```

---

### 题解 4：题解：[ABC425G] Sum of Min of XOR

- 作者：ddxrS（UID 373138）
- 发布时间：2025-09-27 23:23
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/4k52mxo3

首先，求 $\min\limits_{1\le i\le N}(x\oplus A_i)$ 可以直接在 trie 树上贪心。

依次枚举每个 $x$ 来求，可以做到 $O(M\log V)$，其中 $V$ 是值域。

考虑数位 dp。定义 $f_{i,j}$ 和 $g_{i,j}$ 分别表示考虑了前 $i$ 位且到达了 trie 树上第 $j$ 个点的方案数和答案。

枚举这一位 $p_i$ 填 $0$ 还是 $1$ 即可转移。$j$ 转移到的下一个节点，先看是否存在值为 $p_i$ 的儿子，如果存在就到这个儿子，否则到另一个儿子并增加 $2^i$ 的贡献。

然后你发现每一个 $j$ 对应的 $i$ 是确定的，所以第一维可以省去，时空复杂度均为 $O(n\log V)$。

```cpp
#include <bits/stdc++.h>
#define NO cout<<"NO\n"
#define YES cout<<"YES\n"
#define NO_ cout<<-1<<'\n'
#define int long long
#define ll long long
#define fi first
#define se second
#define pii pair<int, int>
using namespace std;
const ll INF = 0x3f3f3f3f3f3f3f3f;
const int N = 2e5 + 5, M = 1e5 + 5, mod = 1e9 + 7, inf = 0x3f3f3f3f, dir[4][2] = {{0, -1}, {-1, 0}, {0, 1}, {1, 0}};
int n, m, a[N];
int tr[N * 30][2], cnt, rot;
void insert(int &p, int x, int dep = 30) {
    if(!p) p = ++cnt;
    if(dep == -1) return;
    insert(tr[p][x >> dep & 1], x, dep - 1);
}
pii dp[N * 30];
pair<int, ll> dfs(int pos, int p, bool limit) {
    if(pos == -1) return {1, 0};
    if(!limit && dp[p].fi) return dp[p];
    int up = limit ? a[pos] : 1;
    ll tmp = 0, tmp_ = 0;
    for (int i = 0; i <= up && i <= 1; i++) {
        int to = tr[p][i], rs = 0;
        if(!to) to = tr[p][1 - i], rs = 1;
        pair<int, ll> c = dfs(pos - 1, to, limit & (i == a[pos]));
        tmp_ += c.fi * (rs << pos) + c.se, tmp += c.fi;
    }
    if(!limit) dp[p] = {tmp, tmp_};
    return {tmp, tmp_};
}
ll init(int c) {
    cnt = 0;
    while (c) a[cnt++] = c % 2, c /= 2;
    return ans = dfs(30, rot, 1).se;
}
void solve() {
    cin>>n>>m; m--;
    for(int i = 1, x; i <= n; i++) cin>>x, insert(rot, x);
    cout<<init(m)<<'\n';
}
signed main() {
#ifdef ddxrS
    freopen("sample.in", "r", stdin);
    freopen("sample.out", "w", stdout);
#endif
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    int t = 1;
    while(t--) solve();
    return 0;
}
```

---

### 题解 5：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：luckyclover（UID 918984）
- 发布时间：2025-09-28 09:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/at98pusk

对 $A$ 建一棵 01-trie。当 $M=2^k$ 时，因为第 $i$ 位是 $0$ 的数和第 $i$ 位是 $1$ 的数个数相同，于是有在 trie 上 bfs 的 $O(N\log A)$ 做法。考虑将这个做法推广到一般的 $M$。

设当前从高到低枚举到了第 $l$ 位。设 $k=\operatorname{highbit}(M)$ 表示最大的非负整数 $k$ 使得 $2^k\le M$，即 $M$ 二进制下的最高位。显然对于第 $l$ 至第 $k+1$ 位，只需贪心地在字典树上走 $0$ 边，若无法走到 $0$ 边则贡献为 $2^lM$。

对于第 $k$ 位，按最高位分为 $\left[0,2^k\right)$ 和 $\left[2^k,M\right)$ 两部分。对于 $\left[0,2^k\right)$ 的贡献，可以直接套用 $O(N\log A)$ 做法。对于 $\left[2^k,M\right)$ 部分，贪心地走 $1$ 边，若无法走 $1$ 边则贡献为 $2^k(M-2^k)$，然后转化为 $M'=M-2^k$ 的子问题。于是就对于一般的 $M$ 解决了这个问题。

时间复杂度 $O(N\log^2A)$，可以做到 $O(N\log A)$。

[submission](https://atcoder.jp/contests/abc425/submissions/69696698)

---

### 题解 6：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：michaele（UID 1251124）
- 发布时间：2025-09-30 09:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1nm44zgj

### 题解

首先，如果 $M \le 10^5$，那么是不是可以想到把 $A$ 建成一棵 01trie，然后依次在 tire 上查询每个 $x$。

我们设 $d$ 表示最多有多少层，也就是 $\log V$，其中 $V$ 是值域，那么时间复杂度就是 $O(Md)$。

那么我们可以先建出一棵 trie，然后考虑如何处理 $M \le 10^9$ 情况。

思考我们在 trie 上找异或最小值或者异或最大值，一般都是从上往下贪心的去遍历 trie，对于一个数是这样，对于一段连续的数，也是一样的，我们只关注最高位的情况。

所以我们可以将 $0 \sim val$ 这一个区间的询问当成一个询问，然后对这个询问的情况进行分类讨论。

我们设当前询问为 $0 \sim val$，保证到第 $k$ 层时 $0 \sim val$ 二进制最高位的 $1$ 处在第 $k$ 位及以下，分两种情况来讨论：

- $val < 2^k$：也就说明 $0 \sim val$ 中的所有数的第 $k$ 位都是 $0$，尽量走左子树，如果走右子树，答案要加上 $2^k \times (val + 1)$。

- $val \ge 2^k$：这时要分成两段分别处理：

  $0 \sim 2^k - 1$：和上面的情况一样，尽量走左子树，否则答案加 $2^k \times 2^k$。

  $2^k \sim val$：这一段的第 $k$ 位都是 $1$，所以应该尽量走右子树，否则答案加 $(val + 1) \times 2^k$。这一段走到下一层的时候应该减去 $2^k$，因为要保证每次到下一层时二进制最高位的 $1$ 处在第 $k - 1$ 位及以下。

我们这样去处理的话，时间复杂度最坏还是 $O(Md)$ 的，因为如果每层都分成两段，那么每到一层，询问个数都会翻倍，后面就会有 $10^9$ 个询问，这是不能接受的。



要解决这个问题，就要用到一个神奇的 trick。

假如有两个询问，都是 $0 \sim val$，那么我们将两个询问合并，再记录一个 $cnt$ 表示 $0 \sim val$ 的询问出现了多少次。这样就能将时间复杂度降到 $O(\frac {d^2} 2 \times 2^{d/2})$。



考虑证明，我们将 dfs 的层分成上 15 层和下 15 层：

对于上 15 层，我们最多分出 $2^{15}$ 个询问。

对于下 15 层，因为值域为 $2^{15}$，所以经过合并，最多也只有 $2^{15}$ 个询问。

所以在每一层的询问个数都不会超过 $2^{15}$ 个。



那么最后的时间复杂度就是 $O(\frac {d^2} 2 \times 2^{d/2} )$，其中 $\frac d 2$ 表示每层将 $2^{d / 2}$ 个询问进行合并，排序的时间复杂度。$d$ 表示一共要遍历 $d$ 层。

关于实现细节，因为每个询问都是从 $0$ 开始的，所以我们只记录右端点即可，在每个节点的询问可以用一个 vector 来储存。

### code
```
#include <iostream>
#include <algorithm>
#include <cstring>
#include <cstdio>
#include <vector>

using namespace std;

const int N = 2e5 + 10, M = N * 30;

typedef long long ll;
typedef pair <int, int> pii;

int n, m;
int a[N], t[M][2], idx;
ll ans = 0;

void insert (int x) {
    int p = 0;
    for (int i = 30; i >= 0; i --) {
        int ch = (x >> i) & 1;
        if (!t[p][ch]) t[p][ch] = ++ idx;
        p = t[p][ch];
    }
}

void dfs (vector <pii> Q, int p, int k) {
    if (k < 0) return;
    vector <pii> ql, qr;
    sort (Q.begin (), Q.end ());
    for (int i = 0; i < (int)Q.size (); i ++) {
        while (i + 1 < (int)Q.size () && Q[i].first == Q[i + 1].first) {
            Q[i + 1].second += Q[i].second;
            i ++;
        }
        int val = Q[i].first, cnt = Q[i].second;

        if (val < (1 << k)) {
            if (t[p][0]) ql.emplace_back (val, cnt);
            else {
                ans += 1ll * (val + 1) * (1 << k) * cnt;
                qr.emplace_back (val, cnt);
            }
        } else {
            if (t[p][0]) ql.emplace_back ((1 << k) - 1, cnt);
            else {
                ans += 1ll * (1 << k) * (1 << k) * cnt;
                qr.emplace_back ((1 << k) - 1, cnt);
            }
            if (t[p][1]) qr.emplace_back (val - (1 << k), cnt);
            else {
                ans += 1ll * (val - (1 << k) + 1) * (1 << k) * cnt;
                ql.emplace_back (val - (1 << k), cnt);
            }
        }
    }
    if (t[p][0] && ql.size ()) dfs (ql, t[p][0], k - 1);
    if (t[p][1] && qr.size ()) dfs (qr, t[p][1], k - 1);
}

int main () {

    cin >> n >> m;

    for (int i = 1; i <= n; i ++) {
        cin >> a[i];
        insert (a[i]);
    }

    vector <pii> Q;
    Q.emplace_back (m - 1, 1);
    dfs (Q, 0, 30);
    cout << ans << endl;

    return 0;
}
```

---

### 题解 7：神秘分治

- 作者：lrb828281（UID 815094）
- 发布时间：2025-09-28 20:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5ai9d83p

考场做法，和官解略微不同

容易想到以下贪心：当 $X$ 第 $i$ 位为 0 时只和第 $i$ 位为 0 的数匹配，$X$ 第 $i$ 位为 1 时只和第 $i$ 位为 1 的数匹配。特别的，当所有数第 $i$ 位均相同时特判

于是想到分治。先把 $a$ 数组从小到大排序，然后令 $g(m,l,r,b)=\sum\limits_{x=0}^{m-1}\min\limits_{l\le i\le r}((x\oplus a_i)\bmod 2^{b})$  
设 $f(m,b)$ 为 $0\sim m-1$ 中第 $b$ 位为 1 的数个数，$a_l\sim a_t$ 第 $i$ 位为 0，$a_{t+1}\sim a_r$ 第 $i$ 位为 1，则  
$g(m,l,r,b)=g(f(m,b),l,t,b-1)+g(m-f(m,b),t+1,r,b-1)$  
当所有数第 $i$ 位均相同时特判即可

code:
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
#define md 998244353
int n,a[200005];
ll f(int m,int bit){
	int t=m/(1<<(bit+1)),r=m%(1<<(bit+1));
	if(r>=(1<<bit))return (t-1)*(1<<bit)+r;
	else return t*(1<<bit);
}
ll solve(int m,int l,int r,int bit){
//	cout<<m<<" "<<l<<" "<<r<<" "<<bit<<endl;
	if(l>r)return 0;
	if(bit==-1)return 0;
	int t=r;
	while((a[t]&(1<<bit))&&t>=l)t--;
	if(t==l-1)return solve(m,l,r,bit-1)+1ll*(1<<bit)*(m-f(m,bit));//all 1
	if(t==r)return solve(m,l,r,bit-1)+1ll*(1<<bit)*f(m,bit);//all 0
	int k=f(m,bit);
	return solve(m-k,l,t,bit-1)+solve(k,t+1,r,bit-1);
}
int m;
int main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i];
	sort(a+1,a+n+1);
	cout<<solve(m,1,n,30);
	return 0;
}
```

---

### 题解 8：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：Imerance1018（UID 1016560）
- 发布时间：2025-09-28 23:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sfrq853j

[可能更好的阅读体验](https://www.cnblogs.com/Antares-qwq/p/19115900)

## Description

建出 01-Trie，在 01-Trie 上递归求解答案。类似最大异或和的思路，考虑当前需要求答案的区间为 $[0,R)$，字典树上节点为 $u$，值域为 $[0,2^{dep_u+1})$，则有 $0 \le R < 2^{dep_u+1}$。

对叶子节点特判后，分情况讨论：
1. $R \le 2^{dep_u}$。此时考虑当前节点是否有 $0$ 子节点，如果有就直接往 $0$ 子节点走；否则只能往 $1$ 子节点走，答案要加上 $R \times 2^{dep_u}$。
2. $R > 2^{dep_u}$。此时区间会分裂成 $[0,2^{dep_u})$，$[2^{dep_u},R)$ 两个小区间。可以再细分成 $3$ 种情况:
    1. 当前节点同时有 $0$ 与 $1$ 子节点。直接把两个区间往各自的子节点下推。注意 $[2^{dep_u},R)$ 此时就变成了 $[0,R-2^{dep_u})$。
    2. 当前节点只有 $0$ 子节点。这时两个区间都只能往 $0$ 子节点上推，答案要加上 $2^{dep_u} \times (R-2^{dep_u})$。
    3. 当前节点只有 $1$ 子节点。同上可得，答案此时需加上 $4^{dep_u}$。

但这是 $O(m)$ 的，会 T。

发现第二种情况有个相同点：答案都有一部分是某个节点 $x$ 上求和区间为 $[0,2^{dep_x+1})$ 的答案。预处理出来，就可以 $O(n \log n + \log m)$ 做了。

## Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10;

int n,m,tot=1;
int cnt[N<<5],son[N<<5][2];
int val[N<<5];
void insert(int x)
{
    int u=1;
    for(int i=30;i>=0;i--)
    {
        int &v=son[u][(x>>i)&1];
        if(!v)v=++tot;
        cnt[v]++;
        u=v;
    }
}
void build(int u,int dep)
{
    if(dep==-1)
    {
        val[u]=0;
        return;
    }
    if(cnt[son[u][0]])build(son[u][0],dep-1);
    if(cnt[son[u][1]])build(son[u][1],dep-1);
    if(cnt[son[u][0]]&&cnt[son[u][1]])val[u]=val[son[u][0]]+val[son[u][1]];
    else if(cnt[son[u][0]])val[u]=val[son[u][0]]*2+(1ll<<(2*dep));
    else if(cnt[son[u][1]])val[u]=val[son[u][1]]*2+(1ll<<(2*dep));
}
int solve(int u,int dep,int now)
{
    if(dep==-1)return 0;

    if(now<=(1ll<<dep))
    {
        if(cnt[son[u][0]])return solve(son[u][0],dep-1,now);
        else return solve(son[u][1],dep-1,now)+now*(1ll<<dep);
    }
    else
    {
        if(cnt[son[u][0]]&&cnt[son[u][1]])return val[son[u][0]]+solve(son[u][1],dep-1,now-(1ll<<dep));
        else if(cnt[son[u][0]])return val[son[u][0]]+solve(son[u][0],dep-1,now-(1ll<<dep))+(1ll<<dep)*(now-(1ll<<dep));
        else if(cnt[son[u][1]])return val[son[u][1]]+solve(son[u][1],dep-1,now-(1ll<<dep))+(1ll<<dep)*((1ll<<dep));
    }
    return 0;
}
signed main()
{
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    {
        int x;
        cin>>x;
        insert(x);
    }
    build(1,30);
    cout<<solve(1,30,m)<<"\n";
    return 0;
}
``````
``````

---

### 题解 9：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：Optimistic2（UID 768287）
- 发布时间：2025-09-28 17:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1ixdzzfa

妙妙计数题，写了好久，但想起来并不难。

题目大意：

给定 $n (n\le 2\times 10^5)$ 个数 $a_i$ 和 $m$ , 要求对于 $x\in [0,m)$ 的 $a_i \bigoplus x$ 的最小值求和， $ m,a_i\le 1e9$

遇到不怎么好处理的异或运算，一般的想法就是拆位来算。

这里要求 $a_i \bigoplus x$ 的最小值，那么我们先将原数组去重，这样没有影响。

考虑枚举 $i$ 表示 $a_i \bigoplus x$ 为最小值，那么我们发现：

对于 $a_i$ 的某一位 $w$ 如果为 $1$ ，并且存在 $j \neq i$ 并且 $a_j$ 的比 $w$ 高的位与 $a_i$ 相同且 $a_j$ 的第 $w$ 为 $0$ , 那么 $x$ 的第 $w$ 位只能为 $1$ ；

同理，若 $a_i$ 的某一位 $w$ 为 $0$ ，并且存在 $j \neq i$ 并且 $a_j$ 的比 $w$ 高的位与 $a_i$ 相同且 $a_j$ 的第 $w$ 为 $1$ , 那么 $x$ 的第 $w$ 位只能为 $0$ ；

发现这两种情况异或完之后那一位是 $0$ ，也就是说没有贡献。

那么就是说 **有些位置唯一被确定，有些位置可以任选** ，那么我们只需要在指定可以任选的位置要选什么，然后用贡献乘上方案即可。

方案只需要用类似数位 dp 的思想算即可。

https://atcoder.jp/contests/abc425/submissions/69702102

---

### 题解 10：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：aCssen（UID 534296）
- 发布时间：2025-09-28 17:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6r10ne3r

### Solution

对于一个确定的 $M$ 是经典问题，对 $a$ 从高到低建 01 trie，然后从高到低遍历 $M$ 的每一位，如果 trie 上存在与当前位相同的就走相同的，否则走不同的，答案加上 $2^i$。正确性是 $2^i > \sum_{j<i} 2^j$。

现在我们要对一个大范围的所有 $M$ 求和，同时 $M$ 也不是全 $1$ 形式所以代价无法简单计算，因此考虑数位 dp，关注的除了位数还有当前所在的 trie 的节点。

由于 $M$ 也是从高向低走的，我们会用高位的 dp 值更新低位的，因此采用顺序递推写法，设 $g_{i,x,lim}$ 表示考虑了 $i \sim \log V$ 位，有无最高位限制的所有贡献之和，转移是枚举当前位（第 $i-1$ 位）的值。若 $M$ 当前位取 $1$，那么在 trie 上会优先走 $1$，如果有 $1$ 的话就会全部走，没有任何代价，否则答案加上 $2^{i-1} \times $ 当前的方案数，因此还要记 $f_{i,x,lim}$ 表示方案数，这样就好了。

总的复杂度是 $\mathcal{O}(n \log^2 V)$，空间复杂度本来也是这个，但是可以滚动数组一下然后是 $\mathcal{O}(n \log V)$。当然，他跑的很慢。
### Code
```cpp
#include<bits/stdc++.h>
#define file(x) freopen(x".in","r",stdin);freopen(x".out","w",stdout);
using namespace std;
typedef long long ll;
namespace FastIO{
	template<typename T=int> T read(){
		T x=0;int f=1;char c=getchar();
		while(!isdigit(c)){if(c=='-') f=~f+1;c=getchar();}
		while(isdigit(c)){x=(x<<3)+(x<<1)+(c^48);c=getchar();}
		return x*f;
	}
	template<typename T> void write(T x){
		if(x<0){putchar('-');x=-x;}
		if(x>9) write(x/10);
		putchar(x%10+'0');
	}
	template<typename T> void Write(T x,char c='\n'){write(x);putchar(c);}
}
using namespace FastIO;
bool Mbe;
const int maxn=2e5+5;
ll f[2][maxn*30][2],g[2][maxn*30][2];
int trie[maxn*30][2],a[31],tot;
bool Med;
void insert(int x){
	int p=0;
	for(int i=29;i>=0;i--){
		int c=(x>>i)&1;
		if(!trie[p][c]) trie[p][c]=++tot;
		p=trie[p][c];
	}
}
void Yorushika(){
	fprintf(stderr,"%.2lf MiB\n",abs(&Med-&Mbe)/1024.0/1024,0);
	int n=read(),m=read()-1;
	for(int i=1;i<=n;i++) insert(read());
	int len=0;
	while(m) a[len++]=m%2,m>>=1;
	f[0][0][1]=1;
	for(int i=30,now=0;i>0;i--,now^=1){
		memset(f[now^1],0,sizeof(f[now^1]));
		memset(g[now^1],0,sizeof(g[now^1]));
		for(int x=0;x<=tot;x++) for(int lim:{0,1}){
			int upto=lim?a[i-1]:1;
			for(int d=0;d<=upto;d++){
				int nx=(lim&&(d==upto));
//				if(i>=5) printf("%d %d %d %lld\n",i,x,upto,f[now][x][lim]);
				if(d==0&&trie[x][0]) f[now^1][trie[x][0]][nx]+=f[now][x][lim],g[now^1][trie[x][0]][nx]+=g[now][x][lim];
				if(d==1&&trie[x][1]) f[now^1][trie[x][1]][nx]+=f[now][x][lim],g[now^1][trie[x][1]][nx]+=g[now][x][lim];
				if(d==0&&!trie[x][0]) f[now^1][trie[x][1]][nx]+=f[now][x][lim],g[now^1][trie[x][1]][nx]+=g[now][x][lim]+f[now][x][lim]*(1ll<<(i-1));
				if(d==1&&!trie[x][1]) f[now^1][trie[x][0]][nx]+=f[now][x][lim],g[now^1][trie[x][0]][nx]+=g[now][x][lim]+f[now][x][lim]*(1ll<<(i-1));
			}
		}
	}
	ll ans=0;
	for(int i=0;i<=tot;i++) for(int lim:{0,1}) ans+=g[0][i][lim];
	write(ans);
}
int main(){
	int Tc=1;
	while(Tc--) Yorushika();
	return 0;
}
```

---

### 题解 11：ABC425G Sum of Min of XOR

- 作者：arrow_king（UID 536743）
- 发布时间：2025-09-28 08:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/64vcpw56

easiest ABC G ever.

与一堆数中挑一个做异或求最小值的经典方法是建立 01-trie，从高到低遍历，每次贪心的选择使得当前位置贡献最小的方向向下搜索，直到移动到一个叶子节点。

我们考虑如果 $m=2^{30}-1$ 怎么做。此时每一位任意选择，我们对整棵 01-trie 进行搜索。走到一个位置，假设现在可用的值域是 $[l,r)$，考虑这一位是 $0$ 还是 $1$。根据这一位的取值不同，我们将选择一个方向使得让这一位异或上这个方向为 $0$。如果存在这个方向，我们直接向这个儿子向下递归；否则我们只能选择另一个方向递归，此时每个满足要求的数都会在这一位会产生一次贡献，要统计贡献的总和。然而这样做有一个问题，每一次出现上述无法选择最优方向的情况下都会重复遍历一个节点，如果遍历次数过多复杂度会退化为 $O(m)$ 的，无法接受；注意到对于同一个节点它的总贡献是相同的，考虑记忆化设 $dp_u$ 表示进入到节点 $u$ 后的总贡献即可，复杂度为 $O(n\log V)$。

考虑将上述做法拓展到 $m$ 为任意数的情形，不难发现这类似于一个数位 dp，因此考虑设 $dp_{u,0/1}$ 表示走到 $u$，当前值域是否顶满 $m$ 的上界时的总贡献是多少。如果没有顶满，转移和上面的做法完全相同；否则先求出当前位的上界，再根据上界进行转移。如果一个节点处于顶满上界的情形，那么它的当前值域一定是 $m$，因此我们额外维护目前搜到位置对应的值域就可以了，复杂度不变，空间复杂度就是 01-trie 的复杂度 $O(n\log V)$。

---

### 题解 12：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：aeifean（UID 1313387）
- 发布时间：2025-11-28 09:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8tdjkk6w

经典 Trie 树。

建出 Trie 树，类似 [kth query](https://qoj.ac/problem/12408)，将 $0 \sim m - 1$ 一起处理。

从高位向低位贪心，同时对于每个节点记录当前取最小的时候走到这个节点的左右端点 $[L,R]$，表示如果 $x \in [L, R]$，则取最小值时会走到这个节点。

接下来仅保留后 $d$ 位，记 $cl$ 表示 $L$ 的第 $d$ 位，$cr$ 表示 $R$ 的第 $d$ 位。

如果 $cl = cr$，说明会往相同的方向走，直接走就可以了，如果这一位异或结果必须为 $1$。

否则，$cl \neq cr$，则会变成两部分，$[L, 2 ^ d - 1]$ 以及 $[2 ^ d, R]$，相当于一部分减去了上界，一部分减去了下界，提前预处理出来 $[L, R] = [0, +\infty]$ 时的答案，这样的话，可以发现遍历的节点数量是 $\mathcal{O}(\log V)$ 个。

然后走的时候顺便加上每一位的贡献就可以了。

总的复杂度 $\mathcal{O}(N \log V)$。

---

### 题解 13：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：jackzhangcn2013（UID 1059739）
- 发布时间：2025-10-01 16:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ndc2jryr

# 解法

看到异或想到 01-Trie。

考虑对于每一个 $x$，求出最小的异或值。

我们可以贪心地做。假如我们已经知道了一个数，什么情况下另一个数与这个数的异或值最小呢？对了，就是在这两个数相等的时候。

所以我们在 01-Trie 上从上往下走，每次尽可能走与 $x$ 的这一二进制位一致的数即可。

但是这种方法的时间复杂度依旧过不去，怎么优化呢？

我们换种角度，从 01-Trie 节点的角度来考虑。

从上往下走，记录经过该点的 $x$ 数量 $cnt$ 和深度（从大到小） $dep$。

延续之前的贪心做法，如果两个子节点都存在，那么将所有 $x$ 放进它的下一位对应的子节点里，否则全部放进唯一的子节点里，并且对答案产生贡献。

但有个问题，怎么求出下一位为 $0$ 和 $1$ 的 $x$ 个数呢？

很明显，由于每个 $x$ 都是连续的，所以经过这个节点的 $x$ 的下一位一定是从 $0$ 到 $1$ 的，由于 $0$ 是一定会先加满才会变成 $1$，所以下一位为 $0$ 的个数为 $\min(cnt,2^{dep-1})$，为 $1$ 的个数为 $cnt-\min(cnt,2^{dep-1})$。

可以发现，$cnt$ 为 $2^{dep}$ 的节点会经常出现，所以我们可以先预处理出所有这样的节点的答案。

这样时间复杂度就可以足够通过本题了。

# 代码

```cpp
#include <bits/stdc++.h>
#define int long long
const int N = 2e5 + 5;
const int Mod = 1e9 + 7;
using namespace std;
int n, m;
int a[N];
struct node
{
    int ch[2] = {-1, -1};
    int cnt;
    int val;
} trie[N * 30];
int tot;
void insert(int x, int p)
{
    for (int i = 29; i >= 0; i--)
    {
        bool c = x & (1ll << i);
        if (trie[p].ch[c] == -1)
        {
            trie[p].ch[c] = ++tot;
            trie[tot].cnt = 1ll << i;
        }
        p = trie[p].ch[c];
    }
}
// 求走满情况下
void pre(int s)
{
    int ls = trie[s].ch[0];
    int rs = trie[s].ch[1];
    if (ls != -1 && rs != -1)
    {
        pre(ls);
        pre(rs);
        trie[s].val = trie[ls].val + trie[rs].val;
    }
    else if (ls != -1)
    {
        pre(ls);
        trie[s].val = trie[ls].val * 2 + trie[ls].cnt * trie[ls].cnt;
    }
    else if (rs != -1)
    {
        pre(rs);
        trie[s].val = trie[rs].val * 2 + trie[rs].cnt * trie[rs].cnt;
    }
}
int bfs()
{
    int ans = 0;
    queue<pair<int, int>> q;
    q.emplace(0, m);
    while (!q.empty())
    {
        auto [s, cnt] = q.front();
        q.pop();
        if (!cnt)
        {
            continue;
        }
        int ls = trie[s].ch[0];
        int rs = trie[s].ch[1];
        int nl = min(cnt, trie[s].cnt >> 1);
        int nr = cnt - nl;
        if (!nr)
        {
            if (ls != -1)
            {
                q.emplace(ls, nl);
            }
            else
            {
                q.emplace(rs, nl);
                ans += trie[rs].cnt * nl;
            }
        }
        else
        {
            if (ls != -1 && rs != -1)
            {
                ans += trie[ls].val;
                q.emplace(rs, nr);
            }
            else if (ls != -1)
            {
                q.emplace(ls, nr);
                ans += trie[ls].cnt * nr + trie[ls].val;
            }
            else if (rs != -1)
            {
                q.emplace(rs, nr);
                ans += trie[rs].cnt * nl + trie[rs].val;
            }
        }
    }
    return ans;
}
signed main()
{
    cin >> n >> m;
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i];
        insert(a[i], 0);
    }
    trie[0].cnt = 1ll << 30;
    pre(0);
    cout << bfs();
    return 0;
}
```

---

### 题解 14：abc425G || [ABC425G] Sum of Min of XOR

- 作者：AnllAn（UID 556545）
- 发布时间：2025-09-28 21:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qnqjbdzu

没想到思路乱乱地调出来了，感谢 @getaway_car 学弟提供的思路。
## 思路
先考虑 $n\log V+m\log V$ 的情况，其中 $V$ 为值域。这个就是把 $n$ 个数插入 01trie 里，然后将 $0\sim m-1$ 依次拿去跑树。

没有想到什么很好的办法能让 $0\sim m-1$ 一起去跑树，不如考虑让 $n$ 个数去算其的贡献，即去看 $A_i$ 能和哪些数组成最小值。

我们考虑和 $x$ 组成最小值的集合 $S$ 内的数有什么共同点。我们钦定一个非叶节点走向左儿子，它需要满足什么：

- 如果有两个儿子，那么这一位一定是 $0$。因为如果是 $1$ 的话它就会走向右儿子；
- 如果有一个儿子，那么它有的儿子一定是左儿子，这一位无限制。

所以对于 $x$，我们可以从下往上跑，获得一些位的限制，剩下的那些位就是可 $0$ 可 $1$ 的，但这些位其实也有隐藏限制，就是我们填完之后它的大小要 $<m$。

现在我们来求这个集合 $S$ 的总贡献，这里我用的是拆位贡献的方式，即将每一位的贡献分开进行处理。容易发现，有限制的位 $j$ 一定是没有贡献的。因为 $S_j$ 的这一位一定等于 $A_{i_j}$ 的这一位。所以我们只需要讨论无限制位的填数，这里只需要钦定这一位填 ${A_{i_j}}$ 的取反即可，因为另外一种填法一定没有贡献。然后在钦定这一位的情况下去从高往低地去算方案数。这里的细节有些多，我会在代码里给出注释，不再赘述。

注意如果 $A_i$ 有重复的话，贡献会算重。所以我们需要进行一个去重操作。

## 代码
```cpp
#include<iostream>
#include<algorithm>
#define int long long
using namespace std;
const int N=5e5+5;
int n,m,ans,tid,S,A[N],qzh[35],trie[N*35][2],fas[N*70],id[N],vu[40];
int add(int x){
	int p=0;
	for(int i=31;i>=0;i--){
		int a=(x>>i&1);
		if(!trie[p][a]) trie[p][a]=++tid;
		fas[trie[p][a]]=p;p=trie[p][a];
	}
	return p;
}
void solve(int pos,int s){
	int tot=0,X=0,M=m;
	while(pos){
		int fa=fas[pos];
		if(!(trie[fa][0]&&trie[fa][1]))
			X+=(1ll<<tot);//这里可以变道 
		else
			//这里变不了道而且一定会 1 占位
			if((s>>tot&1)) M-=(1<<tot);
		pos=fa;tot++;
	}
	for(int i=0;i<=31;i++) qzh[i]=(X>>i&1)+(i-1>=0?qzh[i-1]:0);
	for(int i=31;i>=0;i--){
		if(!(X>>i&1)) continue;//这一位不能变道
		int C=M,an=1,sum=X-(1ll<<i); 
		if(!(s>>i&1)) C-=(1ll<<i);//肯定只有不同才会对答案造成贡献
		if(C<0) continue;//这里有效那上限就炸了 
		for(int j=31;j>=0;j--){//看其它位的填写方案 
			if(!(X>>j&1)||i==j) continue;
			int qwq=sum;
			/*如果第j位不填后面就可以全填，那就可以把后面的全排列都算上；
			如果不行或者要选择填1，那就需要把j的贡献给删掉*/
			if(sum-(1ll<<j)<=C&&(1ll<<j)<=C){
				an+=(1ll<<(qzh[j-1]-(i<=j-1?1:0)));
				C-=(1ll<<j);
			}
			sum-=(1ll<<j);
		} 
		ans+=an*(1ll<<i);//an默认是1，因为里面全0也是一种方案 
	}
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);long long c;
	cin>>n>>m;m--;
	for(int i=1;i<=n;i++) cin>>A[i];
	sort(A+1,A+1+n);A[0]=-1;
	for(int i=1;i<=n;i++)
		id[i]=add(A[i]);
	for(int i=1;i<=n;i++)
		if(A[i]!=A[i-1]) solve(id[i],A[i]);
	cout<<ans;
	return 0;
}
```

---

### 题解 15：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：Wxb2010（UID 1415227）
- 发布时间：2025-09-28 15:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/05rkbuca

# 前言

[AT 传送门](https://atcoder.jp/contests/abc425/tasks/abc425_g)，[洛谷传送门](https://www.luogu.com.cn/problem/AT_abc425_g)。

前置知识：01 trie。

参考资料：[官方题解](https://atcoder.jp/contests/abc425/editorial/14087)。

# 分析

## 初步思路与规定

求一个数与若干个数异或最小值可以利用 01 trie 解决，

然而，此题中 $M$ 可达 $10^9$，需要进一步处理。

先建出 01 trie，考虑按结点计算贡献，同时将求和看作 $M$ 个询问（即有询问 $[0,M-1]$，方便表达），

利用递归解决，假设当前位于结点 $p$，目前有询问 $[l,r]$，

**子节点的高度**（高度指到叶子的距离，即二进制下第几位，叶子高度为 $0$）为 $dep$，

我们需要在当前结点计算出其子结点的贡献。

下文中，涉及到“**位**”的都是针对二进制。

## 解决问题

首先发现，询问为 $[l,r]$ 会对计算造成一些困难，

观察到，$l,r$ 的高位部分在后续不会产生贡献，可以删去，不影响答案。

在递归的过程中，将 $l$ 的 $[0,dep]$ 位都控制为 $0$ 是自然的，因此，询问区间可以简化为 $[0,r]$。

进行一些简单的分类讨论，叶子结点是递归边界，需要先用 $dep=-1$ 判掉。

::::info[当前结点有两个儿子的情况]

这种情况比较容易。

我们可以把第 $dep$ 位为 $0$ 的询问传给左儿子，

为 $1$ 的询问传给右儿子（没有这样的询问则不传），传给右儿子的时候，注意修改 $r$ 的最高位。

这种情况不会产生贡献。

::::

若当前结点仅有一个儿子，

不妨设为左儿子（右儿子只是在统计贡献时有些差异）。

若 $r<2^{dep}$，直接下传即可，没有贡献；

否则，有贡献 $2^{dep}\times(r+1-2^{dep})$，

下传时，询问区间拆分为 $[0,2^{dep}-1],[0,r-2^{dep}]$，

发现会产生类似的询问区间，这样会造成许多重复计算，

::::info[性质]{open}

除了包含 $M-1$ 的询问区间（注意，此时 $r=M-1$ 未必成立，因为修改过高位），

其它的询问区间都有 $r+1=2^{dep+1}$，则产生的两个询问区间相同。

::::

令 $dp_p$ 表示对于结点 $p$，询问区间恰为 $[0,2^{dep}-1]$ 时的答案，计算过的就利用这个数组直接返回答案，可以减少重复计算。

::::info[注]{open}
这种方法类似于数位 dp。
::::

## 复杂度分析

由于需要建 01 trie，空间复杂度是 $O(N\log{A})$，其中值域 $A=10^9$，

先分析 $\exist k,M=2^k$ 的情况，此时，拆分出来的区间都相同，每个结点的贡献仅计算一次，时间复杂度 $O(N\log{A})$。

一般地，设 $k$ 是满足 $2^k\le M$ 的最大自然数，

则包含 $M-1$ 的区间在拆分时，至多拆分出一个 $r+1\ne 2^{dep}$ 的区间，另一个（可能没有）满足 $r+1=2^{dep}$，

这些部分单独计算即可，每个高度仅有一个这样的区间，共 $\log{A}$ 个，不影响复杂度。

# 代码

[提交记录](https://atcoder.jp/contests/abc425/submissions/69704270)。

# 补充

官方题解中没有显式建出 trie 树，可以前往学习。

蒟蒻在赛时写了一个仍存在少量重复计算的方法，时间复杂度 $O(N\log^2{A})$，但好像比一个 $\log$ 没慢多少，[赛时记录](https://atcoder.jp/contests/abc425/submissions/69678338)。

---

### 题解 16：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：Redshift_Shine（UID 475403）
- 发布时间：2025-09-28 14:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ur5rfc08

少数的我能在赛时独立做出的 ABC G 题，特此纪念。

---

显然，在计算最小异或值时，可以贪心地从高位向低位枚举，因为使低位相同一定不优于使高位相同。

由此，使用序列 $A$ 建立字典树。

现在，考虑本题的子问题。

对于字典树上的第 $x$ 个节点，其下辖的节点对应二进制中从低到高的第 $b$ 位（$b\ge 0$）。在忽略该节点可以管辖的二进制位以上的位置（$b+1$ 或更高位）后，计算从 $0$ 到 $k$ 的整数对答案产生的贡献。将上述问题的结果记为 $f(x,b,k)$。若 $k<0$，$f(x,b,k)=0$。

该问题显然具有独立性，因此可以使用记忆化搜索优化。

记 $t_{x,0/1}$ 为字典树节点 $x$ 的左右儿子。若某个儿子不存在，其值等价于 $0$。

若 $t_{x,0}\neq 0\land t_{x,1}\neq 0$，则无论整数的第 $b$ 位为 $0$ 或 $1$，均可以找到一个合适的整数抵消这一位。

在此情况下，可以使用以下式子计算。

$$
f(x,b,k)=f(t_{x,0},b-1,\min(k,2^b-1))+f(t_{x,1},b-1,k-2^b)
$$

若 $t_{x,0}=t_{x,1}=0$，则该节点为叶子节点。同时，由于在本题中字典树的叶子节点一定对应一个具体的数，此时统计范围必定已经被缩小至该数本身，因此，$f(x,b,k)=0$。

若  $t_{x,0}=0\land t_{x,1}\neq 0$，则左子节点不存在。在此情况下，在第 $b$ 位为 $0$ 的情况下，其不得不对答案产生 $2^b$ 的贡献。因此，总贡献可以使用以下式子计算。

$$
f(x,b,k)=2^b\min(k+1,2^b)+f(t_{x,1},b-1,\min(k,2^b-1))+f(t_{x,1},b-1,k-2^b)
$$

对于 $t_{x,1}=0\land t_{x,0}\neq 0$ 同理，只是此处对答案产生贡献的前提是第 $b$ 位为 $1$。此时可以使用以下式子计算。

$$
f(x,b,k)=2^b\max(0,k-2^b+1)+f(t_{x,0},b-1,\min(k,2^b-1))+f(t_{x,0},b-1,k-2^b)
$$

综上所述，本题得以解决。以下实现对边界情况的处理与上述描述略有不同。

```c++
// #define Redshift_Debug
#ifdef Redshift_Debug
#define debug(...) fprintf(stderr, __VA_ARGS__)
#include <chrono>
#else
#define debug(...)
#endif
#include <iostream>
#include <map>
using namespace std;
const int N = 2e5 + 10, B = 30;
int n, m, a[N], tr[N << 5][2], idx = 1, tmn;
using ll = long long;
ll sm;
map<int, ll> mp[N << 5];
void insert(int x)
{
	int tmp = 1;
	for (int i = B, dir; ~i; i--)
	{
		dir = (x >> i & 1);
		if (!tr[tmp][dir])
			tr[tmp][dir] = ++idx;
		tmp = tr[tmp][dir];
	}
}
ll dfs(int bt, int cx, int rv)
{
	if (bt < -1)
		return 0ll;
	if (mp[cx].count(rv))
		return mp[cx][rv];
	if (!tr[cx][0] and !tr[cx][1])
	{
		return 1ll * rv * (rv + 1) / 2;
	}
	ll ret = 0;
	if (tr[cx][0] and tr[cx][1])
	{
		ret += dfs(bt - 1, tr[cx][0], min(rv, (1 << bt) - 1));
		if (rv >= (1 << bt))
			ret += dfs(bt - 1, tr[cx][1], rv - (1 << bt));
		return mp[cx][rv] = ret;
	}
	if (tr[cx][0])
	{
		if (rv >= (1 << bt))
			ret += (1ll << bt) * (rv - (1 << bt) + 1), ret += dfs(bt - 1, tr[cx][0], rv - (1 << bt));
		ret += dfs(bt - 1, tr[cx][0], min(rv, (1 << bt) - 1));
		return mp[cx][rv] = ret;
	}
	ret += (1ll << bt) * min(1 << bt, rv + 1);
	ret += dfs(bt - 1, tr[cx][1], min(rv, (1 << bt) - 1));
	if (rv >= (1 << bt))
		ret += dfs(bt - 1, tr[cx][1], rv - (1 << bt));
	return mp[cx][rv] = ret;
}
void run()
{
	cin.tie(0);
	cout.tie(0);
	ios::sync_with_stdio(0);
	cin >> n >> m;
	m--;
	tmn = 1e9;
	for (int i = 1, x; i <= n; i++)
	{
		cin >> x;
		insert(x);
		tmn = min(tmn, x);
	}
	cout << dfs(B, 1, m) << '\n';
	// cout << sm << '\n';
}
int main()
{
#ifdef Redshift_Debug
	auto st = chrono::high_resolution_clock::now();
#endif
	run();
#ifdef Redshift_Debug
	auto ed = chrono::high_resolution_clock::now();
	fprintf(stderr, "%.9lf\n", (ed - st).count() / 1e9);
#endif
}
```

---

### 题解 17：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：CuteSheep128（UID 553501）
- 发布时间：2025-09-28 14:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kphnyzt4

也许很简单？考虑固定 $x$ 我们考虑以下算法：

把所有 $a_i$ 挂在 trie 上从上往下进行遍历，若当前节点有两个儿子该位是 $0$，按照 $x$ 的这一位往下递归。

如果只有一个儿子，往这个儿子递归，并计算这个儿子的贡献。

考虑 trie 上 DP，转移是好写的。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int B=29;
int n,m;
struct node{
	int dep,ch[2],dp[2][2];
}v[5000006];
/*
two son:
*/
long long ans=0;
void dfs(int u){
	int cnt=(v[u].ch[0]!=0)+(v[u].ch[1]!=0);
	if(cnt==0){
		ans+=v[u].dp[0][1];
		return;
	}
	int L=(m>>v[u].dep)&1;
	if(cnt==2){
		int lc=v[u].ch[0],rc=v[u].ch[1];
		for(int i=0;i<2;i++){
			for(int j=0;j<2;j++){
				int nl=i;
				if(nl==1&&j>L)continue;
				if(j<L)nl=0;
				int zch=v[u].ch[j];
				v[zch].dp[nl][0]+=v[u].dp[i][0];
				v[zch].dp[nl][1]+=v[u].dp[i][1];
			}
		}
		dfs(lc);dfs(rc);
	}else{
		int ch,g;
		if(v[u].ch[0]!=0)ch=v[u].ch[0],g=0;
		else ch=v[u].ch[1],g=1;
		for(int i=0;i<2;i++){
			for(int j=0;j<2;j++){
				int nl=i;
				if(nl==1&&L<j)continue;
				if(L>j)nl=0;
				v[ch].dp[nl][0]+=v[u].dp[i][0];
				v[ch].dp[nl][1]+=v[u].dp[i][1]+v[u].dp[i][0]*(g^j)*(1<<v[u].dep);
			}
		}
		dfs(ch);
	}
}
int tot=1;
signed main(){
	cin>>n>>m;
	v[1].dep=B;
	for(int i=1;i<=n;i++){
		int x;
		cin>>x;
		int p=1;
		for(int j=B;j>=0;j--){
			bool bi=((x>>j)&1);
			if(v[p].ch[bi]==0){
				v[p].ch[bi]=++tot;
			}
			p=v[p].ch[bi];
			v[p].dep=j-1;
		}
	}
	v[1].dp[1][0]=1;
	dfs(1);
	// for(int i=1;i<=tot;i++){
	// 	cout<<"node "<<i<<"\n";
	// 	cout<<v[i].ch[0]<<" "<<v[i].ch[1]<<"\n";
	// 	cout<<v[i].dp[0][1]<<" "<<v[i].dp[0][0]<<"\n";
	// 	cout<<v[i].dp[1][1]<<" "<<v[i].dp[1][0]<<"\n";
	// }
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 18：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：ty_xyz（UID 776307）
- 发布时间：2025-09-28 08:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f1eyiwke

对于每一位分别考虑。

我们贪心地考察 $x$ 的当前位，显然是尽可能在 $A_i$ 中取当前位相同的。不考虑只有当前相反位相反的可选的情况，那么当前位相反的接下来一定**不会**也**不能**被 $x$ 取到。也就是说我们每走一位，就要将一部分 $A_i$ 丢掉。这启发我们使用 01-trie，就是一个在 01-trie 上走路的过程。那么我们找到一个 $x$ 的时间就是 $\mathcal{O}(\log A_i)$ 的。

不够优秀，考虑对所有 $x$ 一起计算。如果对于一部分数贪心地选择了一个最优前缀，那么就有一部分数再也不能被选，仍然是在 01-trie 上走路的过程。将所有数合在一起，对于当前位，将 $x$ 当前位为 $0$ 或 $1$ 的分开，走到相应 01-trie 上的儿子分别计算。细节上注意一下不能超过 $M$ 即可。只需要遍历 01-trie 的所有结点，所以复杂度为 $\mathcal{O}(n\log A_i)$。

赛后几分钟就过了。代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,nxt[10000001][2],tot;
long long ans;
void ins(int x)//trie 插入
{
	int now=0;
	for(int i=30;~i;i--)
	{
		int t=(x>>i)&1;
		if(!nxt[now][t])nxt[now][t]=++tot;
		now=nxt[now][t];
	}
}
void dfs(int st,int now,bool high,int cnt/*当前这部分数的数量，最高位到 st+1 位有相同的前缀*/,int xs)
{
	if(st<0)return;
	if(high)//有最高位限制
	{
		if(!((m>>st)&1))
		{
			if(nxt[now][0])dfs(st-1,nxt[now][0],1,cnt,xs);
			else
			{
				ans+=1ll*(1<<st)*cnt*xs;
				dfs(st-1,nxt[now][1],1,cnt,xs);
			}
		}
		else
		{
			if(!nxt[now][0])//没有当前位为 0 的右儿子
			{
				ans+=1ll*(1<<st)*(1<<st)*xs;//答案加上当前位权乘上当前位为 0 的数的数量
				dfs(st-1,nxt[now][1],0,1<<st,xs);
				dfs(st-1,nxt[now][1],1,cnt-(1<<st),xs);
			}
			else if(!nxt[now][1])//类似
			{
				ans+=1ll*(1<<st)*(cnt-(1<<st))*xs;
				dfs(st-1,nxt[now][0],0,1<<st,xs);
				dfs(st-1,nxt[now][0],1,cnt-(1<<st),xs);
			}
			else
			{
				dfs(st-1,nxt[now][0],0,1<<st,xs);
				dfs(st-1,nxt[now][1],1,cnt-(1<<st),xs);
			}
		}
	}
	else
	{
		if(!nxt[now][0])
		{
			ans+=1ll*(1<<st)*(1<<st)*xs;
			dfs(st-1,nxt[now][1],0,1<<st,xs*2);//这里其实要 dfs 两次，考虑对这一位是 0 的和这一位是 1 的都要向 nxt[now][1] 走。但是直接两遍会 TLE，所以完全一样的过程相当于给接下来乘上 2。
		}
		else if(!nxt[now][1])
		{
			ans+=1ll*(1<<st)*(1<<st)*xs;
			dfs(st-1,nxt[now][0],0,1<<st,xs*2);
		}
		else
		{
			dfs(st-1,nxt[now][0],0,1<<st,xs);
			dfs(st-1,nxt[now][1],0,1<<st,xs);
		}
	}
}
signed main()
{
	scanf("%d%d",&n,&m);
	m--;
	for(int i=1,a;i<=n;i++)
	{
		scanf("%d",&a);
		ins(a);
	}
	dfs(30,0,1,m+1,1);
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 19：题解：AT_abc425_g [ABC425G] Sum of Min of XOR

- 作者：FaILuReG_Bot（UID 486677）
- 发布时间：2025-09-29 18:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4qi9wbpn

首先考虑一个数的贡献，即通过修改一些位使得其等于其中一个 $a_i$ 的贡献。

可以发现在能够通过修改低位的情况下去修改一个高位显然是不优的。

于是我们可以建 Trie，每次对于不得不改的位统计贡献并修改该位。

接下来这个东西也可以推广到一个区间上。

令 $\operatorname{solve}(l, r, x, now, B)$ 为对于区间 $[l, r]$ 内的数，位于 Trie 的第 $x$ 个结点，当前数位的和为 $now$，当前位为第 $B$ 位时的贡献。

对于被左右任意一个子区间完全包含的，直接计算即可，否则将其按左右两个部分分别计算贡献。

但是这个东西同样相当于对每个数求了一遍，复杂度是 $O(m \log m)$ 的。

通过进一步思考我们发现，对于每一次计算答案，若分裂后的两部分在同一边往下计算并且对应的下一步中 $[l, r]$ 完全相同，则两部分完全可以合并。

发现若 $[l, r]$ 满足能够通过改变一些贡献的方式使答案满足在 Trie 中他刚好对应着一个结点的数字范围，这里的贡献就是可合并的。

于是我们将区间 $[0, m - 1]$ 按位拆为 $\log m$ 个小区间，对于每个区间去跑一遍 $\operatorname{solve}$ 即可。 

此时对于每一个小区间，树上的每个节点最多会被访问一次，因此复杂度是 $O(n \log^2 m)$ 的。

[Code](https://atcoder.jp/contests/abc425/submissions/69682881)

---

