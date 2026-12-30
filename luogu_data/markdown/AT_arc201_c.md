# AT_arc201_c [ARC201C] Prefix Covering

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 字典树 Trie
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc201_c

## 题目描述

由字符 `A` 和字符 `B` 组成的字符串被称作 AB 字符串。

一个 AB 字符串集 $X$ 是好的，当且仅当：
- 对于任意长度为 $10^{100}$ 的 AB 字符串，$X$ 中有至少一个串是它的前缀。

给你 $N$ 个不同的 AB 字符串 $S_1,S_2,\cdots,S_N$，对于每个 $k=1,2,\cdots,N$，求 $\{S_1,S_2,\cdots,S_k\}$ 有多少个子集是好的，对 $998244353$ 取模。

## 输入格式

第一行一个整数 $N(1\le N\le 2\times 10^5)$。\
接下来 $N$ 行，每行一个由 `A` 和 `B` 组成的字符串 $S_i$。

保证 $\sum_{i=1}^n \vert S_i\vert\le 5\times 10^5$。

## 输出格式

输出 $N$ 行，第 $i$ 行输出一个整数表示 $k=i$ 时的答案。

## 样例

### 样例输入 #1

```text
6
A
B
BA
BB
AA
AB
```

### 样例输出 #1

```text
0
1
2
5
10
25
```

### 样例输入 #2

```text
10
A
B
AABA
AABB
AB
AA
AAA
BB
AAB
BA
```

### 样例输出 #2

```text
0
1
2
4
8
20
41
82
170
425
```

## 提示

**样例 1 解释**

- $k=1$：没有子集是好的。
- $k=2$：有一个好的子集：$\{S_1,S_2\}$
- $k=3$：有两个好的子集：$\{S_1,S_2\},\{S_1,S_2,S_3\}$
- $k=4$：有五个好的子集：$\{S_1,S_2\},\{S_1,S_2,S_3\},\{S_1,S_2,S_4\},\{S_1,S_3,S_4\},\{S_1,S_2,S_3,S_4\}$

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：OneWan（UID 621382）
- 发布时间：2025-06-23 11:41
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/yhs9xj75

# 简要题意

$n$ 个串（仅含有 $A,B$），分别为 $s_i$，令 $S(i)=\{s_1,s_2,…,s_i\}$。

对于 $k=1,2,…,n$，问 $S(k)$ 有多少个子集 $T$ 满足以下条件，对于任意长度为 $10^{100}$ 的串 $SS$ 均存在 $T$ 中的一个元素是 $SS$ 的前缀。

# 题解

将题目中的 $k$ 固定也就转换成了：一个满二叉树，有 $k$ 个点可以染色（白/黑），需要保证根节点到每个叶子节点的路径中都必须有一个黑色节点，求合法染色方案。

那么这里，比较容易的想到树形dp，令 $size_x$ 为子树 $x$ 中可染色点的数量，$son_{u,0/1}$ 表示点 $u$ 的左/右儿子编号，$dp_u$ 表示子树 $u$ 的合法染色方案数，那么有：

当 $u$ 可以染色时，$dp_u=dp_{son_{u,0}}\times dp_{son_{u,1}}+2^{size_u-1}$。

当 $u$ 不可以染色时，$dp_u=dp_{son_{u,0}}\times dp_{son_{u,1}}$。

相对应的，原题中 $k$ 是从 $1$ 到 $n$ 的，也就是说依次增加可染色的点，每次增加一个点，需要修改这个点到根上的所有dp值，但是由于 $\sum|S|\le5\times10^5$，所以修改的总次数不超过 $5\times10^5$，故可通过本题。

如何实现？

对答案有影响的点是可被染色的点到根节点路径上的点，所以其它的点不需要考虑。又因为是AB串，所以使用 `trie` 即可。

每次插入字典树时存储路径上的点，最后根据dp方程更新对应的dp值即可。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;
const i64 P = 998244353;
int tot, nxt[1000005][2], siz[1000005];
bool exist[1000005];
i64 dp[1000005], p2[500005];
void clear() {
	for (int i = 0 ; i <= tot ; i++) {
		nxt[i][0] = nxt[i][1] = siz[i] = dp[i] = exist[i] = 0;
	}
	tot = 0;
}
stack<int> stk;
void insert(string &s) {
	int p = 0;
	for (int i = 0 ; i < int(s.size()) ; i++) {
		int k = s[i] - 'A';
		if (!nxt[p][k]) nxt[p][k] = ++tot;
		if (!nxt[p][k ^ 1]) nxt[p][k ^ 1] = ++tot;
		stk.push(p);
		p = nxt[p][k];
	}
	exist[p] = true;
	stk.push(p);
}
void work() {
	while (!stk.empty()) {
		int p = stk.top();
		stk.pop();
		if (nxt[p][0] == 0) {
			siz[p] = exist[p];
			dp[p] = exist[p];
		} else {
			siz[p] = siz[nxt[p][0]] + siz[nxt[p][1]] + exist[p];
			dp[p] = (dp[nxt[p][0]] * dp[nxt[p][1]] + p2[siz[p] - 1] * exist[p]) % P;
		}
	}
}
void solve() {
	int n;
	cin >> n;
	clear();
	for (int i = 0 ; i < n ; i++) {
		string s;
		cin >> s;
		insert(s);
		work();
		cout << dp[0] << "\n";
	}
}  

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
	p2[0] = 1;
	for (int i = 1 ; i <= 500000 ; i++) {
		p2[i] = p2[i - 1] * 2 % P;
	}
	int T = 1;
	// cin >> T;
	while (T--) {
		solve();
	}
	return 0;
}
```

---

### 题解 2：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：ylch（UID 759881）
- 发布时间：2025-10-05 23:02
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/eb5ihkly

> 引用名言：在提高组，看到字符串的相关题目，几乎可以闭眼建字典树，然后通过分析性质与建模将问题转化为树上 dp 问题。

题目感觉翻译得有点抽象，判断子集 $X$ 合法的核心条件应该是：**无论**这个长为 $10^{100}$ 的 AB 字符串 $S$ **形态如何**，**都一定有**一个 $s_i \in X$，满足 $s_i$ 是 $S$ 的前缀。

对于本题，首先考虑如果固定 $k$ 怎么做。

思考题目中说的“任意长度为 $10^{100}$ 的 AB 字符串”如果建成字典树就可以近似认为是一棵无限深度的完全二叉树，要满足“$X$ 中有至少一个串是它的前缀”其实意思是把 $X$ 中所有字符串放到树上后，**所有**根到叶子的路径上都有串结尾标记。

这其实可以抽象为：在一棵完全二叉树上，可以给其中 $k$ 结点任意黑白染色，求最终每条根到叶子的路径上都至少有一个黑色点的方案数。

这样就是一个经典的树形 dp 问题了。设 $f_i$ 表示以 $i$ 为根的子树的合法染色方案数，$c_i$ 表示以 $i$ 为根的子树中可以染色的点个数（就是字符串结尾标记的个数），结点 $i$ 的左右儿子分别为 $l_i,r_i$，则转移如下：

- 若 $i$ 是某个字符串的结尾：$f_i=f_{l_i} \times f_{r_i} + 2^{c_i-1}$（两个加数分别为结点 $i$ 不染黑/染黑的方案数）；

- 否则，$f_i=f_{l_i} \times f_{r_i}$。

考虑从 $1 \sim n$ 枚举 $k$，每次把新的 $S_k$ 加入字典树中，每次只需要修改与 $S_k$ 有关的结点的 $f$ 值即可，可以用数组记录并回溯（事实上有关结点是从新加入串的结尾结点到根结点这一条连续路径上的所有点）。

由于保证 $\sum |S_i| \le 5 \times 10^5$，所以这样不超时。

感觉整体思路还是很顺畅的~

[提交记录](https://atcoder.jp/contests/arc201/submissions/69912845)

---

### 题解 3：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：Infter（UID 386547）
- 发布时间：2025-06-23 13:19
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/4s05nbvg

字典树的入门好题！

看到任意无限长的字符串都有其中一个元素作为前缀，我们考虑建一棵字典树，将串串依次插进树中，动态维护答案。

我们在字典树上的每个节点 $i$ 上记录一个值 $f_i$ 表示在对于这个子树内结束的字符串组成的集合 $S$，有多少个 $S$ 的子集满足任意一个以 $i$ 为前缀的无限长字符串都以子集中的一个元素作为前缀。

于是我们发现每一次的答案就是 $f_1$（根节点为 $1$）。我们想想怎么维护它。

对于新插进的一个字符串，设它在 $p$ 结尾，那从根到 $p$ 的路径上的每一个节点的 $f$ 可能改变，我们只需一个一个更新就好了。

例如一个 $p$ 的祖先 $q$，首先对于 $q$ 的所有子集来讲本身就是一种方案，将 $p$ 加入也是一种方案，因此 $f_q:=2f_q$。

但这统计的情况都是 **$p$ 可有可无**的情况。对于把 $p$ 删了就不行的方案我们还要计算。

对于这种情况必须满足 $p$ 到 $q$ 之间只有 $p$ 被选了，并且 $p$ 的儿子们没有把父亲的活抢了。

但这样不以 $p$ 为前缀的字符串就无法覆盖，因此我们还得把答案乘上 $q$ 到 $p$ 的路上，**反方向**的的子树的 $f$，表示这个方向的子串有多少种覆盖的方案。

因此我们得出了 $p$ 对 $q$ 的贡献：

$$
f_q:=f_q+(2^{sz_p}-f_p)\prod_{i\in path(p,q), i\ne p} f_{son_{i, \neg c}}
$$

其中 $2^{sz_p}$ 是因为要枚举子树内的不抢父亲活的子集。

得出这个式子之后只要从底向上更新就可以了。

对于 $f_p$ 来讲，它要多算上一种选了 $p$ 本身的方案，因此是 $f_p:=f_p+2^{sz_p}$。

注：这里的 $sz$ 都是算上 $p$ 之前的。


代码：

```cpp
/*
 * @FilePath: /Programs/C/ARC201/C.cpp
 * @Author: Infter
 * @Date: 2025-06-22 19:54:36
 * @LastEditTime: 2025-06-22 21:42:10
 */
#include <bits/stdc++.h>
using namespace std;

#define int long long
constexpr int MAXN = 5e5 + 5;
constexpr int MOD = 998244353;
int son[MAXN][2], tot = 1;
int sz[MAXN];
int f[MAXN];

int qpow(int x, int y) {
    int ans = 1;
    while (y) {
        if (y & 1) ans = ans * x % MOD;
        x = x * x % MOD;
        y >>= 1;
    }
    return ans;
}

void insert(string s) {
    int p = 1;
    vector<pair<int, int>> vec;
    for (char c : s) {
        sz[p]++;
        (f[p] *= 2) %= MOD;
        int t = c - 'A';
        vec.push_back(make_pair(p, t));
        if (!son[p][t])
            son[p][t] = ++tot;
        p = son[p][t];
    }
    
    reverse(vec.begin(), vec.end());
    int cur = (qpow(2, sz[p]) - f[p] + MOD) % MOD;
    (f[p] += qpow(2, sz[p])) %= MOD;
    sz[p]++;
    for (auto [x, t] : vec) {
        cur = cur * f[son[x][!t]] % MOD;
        (f[x] += cur) %= MOD;
    }
}

int n;

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);

    cin >> n;
    for (int i = 1; i <= n; i++) {
        string s;
        cin >> s;
        insert(s);
        cout << f[1] << endl;
    }

    return 0;
}
```

---

### 题解 4：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：qyy_（UID 537547）
- 发布时间：2025-12-13 10:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3el6lrj5

### [AT_arc201_c Prefix Covering](https://www.luogu.com.cn/problem/AT_arc201_c)

#### solution

先考虑只有 $k=n$ 的情况怎么做。

把所有串搬到 Trie 上。题意即转化为，你有一颗无限大的二叉树和 $n$ 个可以染色的点，问最终使得所有叶子到根的路径上都至少有一个点被染色的方案数。

显然可以 dp。设 $f_u$ 为考虑 $u$ 的子树中的染色方案数。$u$ 不染色时：

$$
f_u\gets f_{v1}\times f_{v2}
$$

当 $u$ 染色时，$u$ 子树内的其它点可以任意选择染或不染：

$$
f_u\gets 2^{siz_u-1}
$$

其中 $v1,v2$ 是 $u$ 的左右儿子，$siz_u$ 是 $u$ 子树内可以染色的点的个数。

而对于每个 $k$ 计算答案也很简单，每次加入一个串时只有那个点到根路径上的点的 dp 值会改变。插入时顺便更新即可。

复杂度 $O(\sum |S|)$。

#### code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int maxn=200005,maxL=500004,mod=998244353;
inline int ad(int x,int y){return x+=y,(x>=mod)?(x-mod):x;}
int n;
int pw[maxn];
string s;
int len;bool a[maxL];
namespace Trie{
	int Liz,rt,tr[maxL][2],siz[maxL],f[maxL];
	inline void upd(int u){f[u]=ad(1ll*f[tr[u][0]]*f[tr[u][1]]%mod,(siz[u]>siz[tr[u][0]]+siz[tr[u][1]])?pw[siz[u]-1]:0);}
	void ins(int &u,int dep){
		if(!u) u=++Liz;
		if(dep<len) ins(tr[u][a[dep]],dep+1);
		siz[u]++;
		upd(u);
	}
	inline int Ans(){return f[1];}
}using namespace Trie;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	pw[0]=1;for(int i=1;i<=n;i++) pw[i]=ad(pw[i-1],pw[i-1]);
	for(int i=1;i<=n;i++){
		cin>>s;len=s.size();
		for(int j=0;j<len;j++) a[j]=s[j]-'A';
		ins(rt,0);
		cout<<Ans()<<'\n';
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-06-23 07:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zxtmssos

挺简单的 **Trie+dp** 题目，为什么我在往[超现实树](https://www.luogu.com.cn/problem/P6776)上面想？

---

考虑建出字典树，然后再字典树上暴力 dp，具体来说，要记录每一个节点的 dp 值，有以下转移：

- $dp_{i}=[i\text{ 是某一个字符串的末尾}]\times2^{sum_i-1}$（$sum_i$ 表示的是在字典树上经过 $i$ 的字符串数目）。表示如果这里是一个字符串的末尾那么选上这里的结尾，其余的可选可不选。
- $dp_{i}\gets dp_i+dp_{lson}\times dp_{rson}$。代表在不选该节点的情况下，考虑让两棵子树都完备（指完全覆盖字符串的所有可能性）。

复杂度显然是 $O(n+\sum|S_i|)$。


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N=5*114514;
const int mod=998244353;
int pow2[N];
void init(){
	pow2[0]=1;
	for(int i=1;i<=500000;i++){
		pow2[i]=pow2[i-1]*2%mod;
	}
}
struct node{
	int lson,rson;
	int lst;
	int num;	//节点的个数  
}Trie[N];
int dp[N];
int idx=1;	//要把 0 节点空出来  
int n;
string s;
int final;
void insert(int id,int l){
//	cout<<'#'<<id<<' '<<l<<' '<<Trie[id].lson<<' '<<Trie[id].rson<<endl; 
	if(l==final){
		Trie[id].lst=1;
		Trie[id].num++;
		dp[id]=dp[Trie[id].lson]*dp[Trie[id].rson]%mod;
		int new_=Trie[id].lst*pow2[Trie[id].num-1]%mod;
		dp[id]+=new_;
		dp[id]%=mod;
		return;
	}
	if(s[l]=='A'){
//		cout<<'a'<<endl;
		if(!Trie[id].lson)	Trie[id].lson=++idx;
		insert(Trie[id].lson,l+1);
	}
	else{
//		cout<<'b'<<endl;
		if(!Trie[id].rson)	Trie[id].rson=++idx;
		insert(Trie[id].rson,l+1);
	}
	Trie[id].num=Trie[Trie[id].lson].num+Trie[Trie[id].rson].num+Trie[id].lst;
	dp[id]=dp[Trie[id].lson]*dp[Trie[id].rson]%mod;
	int new_=Trie[id].lst*pow2[Trie[id].num-1]%mod;
	dp[id]+=new_;
	dp[id]%=mod;
}
signed main(){
	init();
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>s;
		final=s.size();
		insert(1,0);
		cout<<dp[1]<<endl;
	} 
	cout<<endl;
	return 0;
}//ARC201C 
```

---

### 题解 6：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：Qfaiser（UID 1112689）
- 发布时间：2026-09-05 15:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/w70m7mdt

## solution

字典树上 dp。

题意转化：一棵极大的满二叉树，有 $k$ 个黑点，求使所有根到叶的路径都有黑点的方案数。

建字典树，将字符串依次插入，串的末字符对应黑点，在字典树上 dp 维护答案。

记 $f_u$ 表示 $u$ 子树内的合法方案数，$siz_u$ 表示 $u$ 子树大小，$ls/rs$ 表示左右儿子。

左右儿子子树内的合法方案任意组合仍合法，所以 $f_u=f_{ls}f_{rs}$，若 $u$ 是黑点则还要加 $2^{siz_u-1}$，即 $u$ 与子树内点随便组合的方案数。

实现方面，这里字典树以 $1$ 为根，这样空点的 $f$ 值自然为 $0$。

直接 dfs 会超时，这里用栈模拟树上 dp。

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=5e5+5, mod=998244353;
int n, tot=1, son[N][2], sz[N], f[N], a[N], mk[N], p[N]={1};
void insert (string s) {
	int u=1;
	for (char i:s) {
		if (!son[u][i-'A']) son[u][i-'A']=++tot;
		u=son[u][i-'A'];
	}
	mk[u]=1;
}
void DP (int u) {
	sz[u]=mk[u];
	if (son[u][0]) sz[u]+=sz[son[u][0]];
	if (son[u][1]) sz[u]+=sz[son[u][1]];
	f[u]=f[son[u][0]]*f[son[u][1]]%mod;
	if (mk[u]) f[u]=(f[u]+p[sz[u]-1])%mod;
}
signed main () {
	cin >> n;
	for (int i=1; i<=5e5; ++i) p[i]=p[i-1]*2%mod;
	for (int i=1; i<=n; ++i) {
		string s; cin >> s; insert(s);
		int u=1, cnt=1; a[1]=1;
		for (char j:s) a[++cnt]=u=son[u][j-'A'];
		while (cnt) DP(a[cnt]), cnt--;
		cout << f[1] << '\n';
	}
	return 0;
}
```

---

### 题解 7：ARC201C

- 作者：Fearlessy（UID 1268478）
- 发布时间：2025-09-29 17:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wu91c3tr

小清新字典树。

首先有一个巧妙的转化。原问题实际上等价于，一棵满二叉树，你可以对某些点进行 $01$ 染色，最终使得任意根到叶子的路径上至少有一个被染成 $1$ 的节点。求合法染色方案数。

为什么是这样？把题目中的串扔到 trie 上。那么任意根到叶子的路径就是任意极长 AB 字符串。选择某个串 $X$ 相当于在 trie 上 $X$ 的结束位置染色。那么问题成功转化。

那么这个就是树上 dp 板子了。记 $sz_i$ 表示 $i$ 子树中可染色点的个数（包括自身），$F_i$ 表示 $i$ 子树的合法染色方案。同时记 $ls_i$，$rs_i$ 表示 $i$ 的左右儿子编号。 

那么处理完 $sz_i$ 后，对于 $F_i$ 我们有：

- 若 $i$ 可被染色，$F_i = F_{ls_i} \times F_{rs_i} + 2^{sz_i-1}$。
- 否则，$F_i = F_{ls_i} \times F_{rs_i}$。

$i$ 可被染色时的方程可以理解为 $i$ 染/不染色的方案数之和。

那么就做完了。每次加入串时，对这个串影响到的 $F_i$ 重构即可。这个实现还是有些麻烦的，简洁一点的实现可以参考第一篇题解。

[Submission](https://atcoder.jp/contests/arc201/submissions/69726727)

---

### 题解 8：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：千花秋雨（UID 826079）
- 发布时间：2025-09-09 22:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nh064v41

先插入所有 $S_i$ 到 trie 上。

:::info[变量解释]

节点 $u$ 在 trie 上对应前缀字符串 $C_u$。

$end$：某个输入的 $S$ 串在 trie 上的终点。

$f_u$：仅使用 $u$ 子树内的 $end$ 点，能完全覆盖“所有以 $C_u$ 开头的无限长 AB 串”的子集数量。

$sz_u$：$u$ 子树内有几个作为 $S$ 结尾的点。

:::


$$f_u=[\exist \ ls_u,rs_u]\times f_{ls_u}\times f_{rs_u}+[u=end]\times 2^{sz_u-1}$$

:::success[第一项]

- $C_u$ 开头的无限长 AB 串可以分为两类。
  
  - $C_u+A$ 开头的字符串（对应左子树）。
  - $C_u+B$ 开头的字符串（对应右子树）。

- 要完全覆盖这两类字符串，需要满足：
  - 左子树能覆盖所有以 $C_u+A$ 开头的字符串（共 $f_{ls_u}$ 种方案）。
  - 右子树能覆盖所有以 $C_u+B$ 开头的字符串（共 $f_{rs_u}$ 种方案）。

因此有 $f_{ls_u}\times f_{rs_u}$ 种有效贡献。

:::

:::success[第二项]

当节点 $u$ 是某个输入字符串的结尾时。

- 任何以 $C_u$ 开头的无限长字符串，其前缀 $C_u$ 已经在集合中，因此必然被覆盖。
- 此时，$u$ 子树中其他的终止节点，共 $sz_u-1$ 个（$-1$ 是因为扣掉了 $u$ 本身）可以任意选择是否加入子集。

:::

---

### 题解 9：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-06-24 21:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/244a5ljs

trie 树上 dp。考虑插入一个数的时候只会修改路径上的，那么时间是 $\mathcal{O}(\sum |s_i|)$。

设 $dp_u$ 为“表示完”$u$ 子树的方案数。那么：

- 如果 $ls_u,rs_u$ 都存在，$dp_u\gets dp_{ls_u}\times dp_{rs_u}$。

- 如果 $u$ 是一个字符串的终止节点，$dp_{u}\gets dp_{u}+2^{sz_u-1}$。$sz_u$ 为子树内的终止个数。

---

### 题解 10：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：LastKismet（UID 911438）
- 发布时间：2025-06-23 08:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t174k4en

# Sol
看到这个东西第一眼容易想到自动机，实际上普通的 Trie 即可。

由于字符集大小只有 $2$，因此这甚至是一棵二叉树，虽然并没什么用。

事实上各个字符串各不相同的限制也是不必要的，这个条件只是为了防止一个节点被打上多次标记。

考虑一棵前 $k$ 个字符串建成的 Trie，考虑转换原问题，当其中某个子集满足为所有字符串的前缀时，从根节点走到第一个子节点个数小于 $2$ 的节点，必然会经过这个子集中某个字符串的结束节点。

下文使用“封锁”表示从根节点无法走非结束节点到达某个子节点个数小于 $2$ 的节点。

于是我们考虑树型 DP 解决这个问题。令 $f_x$ 表示在以 $x$ 为根的子树中上述问题的答案，那么：
* 对于不封锁 $x$ 的情况，若 $x$ 节点有两个子节点，考虑两边同时被“封锁”的方案数，也就是 $f_{\mathrm{ls}(x)}\cdot f_{\mathrm{rs}(s)}$。
* 若 $x$ 本身也为结束节点，那么考虑封锁 $x$，此时在子树内的节点均可任意封锁或不封锁，那么贡献就是 $2^{num_x-1}$，$num_x$ 表示以 $x$ 为根的子树内结束节点的数量。

最后答案即为根节点的 $f$ 值。

依次插入字符串即可，每次暴力从下到上更新，复杂度 $O(\sum|S|)$。

# Code
```cpp
int l=1;
int son[L][2],fa[L];
mint f[L],siz[L];
bool ed[L];
void insert(string s){
	int x=1;
	for(auto c:s){
		if(son[x][c-'A'])x=son[x][c-'A'];
		else fa[++l]=x,x=son[x][c-'A']=l;
	}
	ed[x]=1;
	while(x){
		siz[x]=siz[son[x][0]]+siz[son[x][1]]+ed[x];
		f[x]=f[son[x][0]]*f[son[x][1]]+(ed[x]?2^siz[x]-1:0);
		x=fa[x];
	}
}
```

---

### 题解 11：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：GCSG01（UID 1032267）
- 发布时间：2026-10-20 19:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1f7dhukp

第一次写 trie 树上 dp，记录一下。

### Solution

:::success[简要题意]
给你若干由 `A,B` 组成的字符串，对于每个 $i$，求能选出多少个字符串集合，使其满足以下性质：

1. 所有字符串的编号都不大于 $i$。
2. 将这些字符串插入 trie 树后，从任意叶子节点（可看作强行使 trie 深度为 $10^{100}$，并是满二叉树）到根的路径所构成的前缀都要至少匹配一个字符串。

:::

不难转换为一颗满二叉树，有若干点可以打上标记也可以不打，其他的点没有标记。求有多少种标记方案使得所有叶子到根的路径上存在标记。

做树形 dp，记 $f_i$ 表示以 $i$ 为根的子树满足条件的方案数。

则有转移：

1. 若 $i$ 可操作，$f_i=f_{ls}\times f_{rs}+2^{size_i-1}$。
2. 否则，$f_i=f_{ls}\times f_{rs}$。

其中，$siz_i$ 表示 $i$ 的子树内有多少个可操作点。

当我们新加入一个字符串时，等价于新增一个可操作点。

暴力修改它到根的路径上所有点的信息，由于字符串总长度 $\le 5\times 10^5$，每个字符串只会被遍历一次，因此可以通过。

### Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+5,mod=998244353;
int n,pw[N];
int trie[N][2],tot=0;
int siz[N],f[N],vis[N];
stack<int>st;
#define ls(p) trie[(p)][0]
#define rs(p) trie[(p)][1]
void insert(string s){
	int now=0;
	for(auto i:s){
		int c=i-'A';
		if(!trie[now][c])trie[now][c]=++tot;
		if(!trie[now][c^1])trie[now][c^1]=++tot;
		st.push(now),now=trie[now][c];
	}
	vis[now]=1,st.push(now);
	while(!st.empty()){
		int p=st.top();st.pop();
		if(!ls(p)||!rs(p))siz[p]=f[p]=vis[p];
		else{
			siz[p]=siz[ls(p)]+siz[rs(p)]+vis[p],siz[p]%=mod;
			f[p]=(f[ls(p)]*f[rs(p)])%mod;
			if(vis[p])f[p]+=pw[siz[p]-1],f[p]%=mod;
		}
	}
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin>>n,pw[0]=1;
	for(int i=1;i<=N-5;i++)pw[i]=pw[i-1]*2%mod;
	string s;
	for(int i=1;i<=n;i++)
		cin>>s,insert(s),cout<<f[0]<<"\n";
}
```

---

### 题解 12：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：Toorean（UID 188850）
- 发布时间：2025-10-20 23:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e8fmtky0

好久没写过这么小清新的题了！

> 给出 $n$ 个 `AB` 串。称一个集合为好的，当且仅当任意一个 `AB` 的前缀都在集合内。对于每个 $k\in[1,n]$，求仅由 $[1,k]$ 内串构成的好集合数量。
>
> $\sum\vert S_i\vert\le 5\times 10^5$。


在 Trie 上考虑这个问题。问题实际上就是在一个满二叉树上，使得每一条叶子到根的路径上都至少有节点为末尾节点。

当一个节点上有末尾时，称为「覆盖」。当一个节点的左右儿子都被覆盖时，这个点显然就是被覆盖了。

故设 $val_i$ 表示以该点结尾的串的个数，$sz_i$ 表示 $i$ 子树内 $val_j$ 之和，即 $\sum\limits_{j\in\operatorname{subtree}(i)}val_j$，$f_i$ 表示子树 $i$ 被覆盖的方案数。考虑选/不选以当前点为结尾的串，易得转移式：

$$f_i=f_{ls}\times f_{rs}+2^{sz_{ls}+sz_{rs}}\times v_i$$

考虑每一次插入只会影响到末尾到根上节点，因此转移的复杂度是 $\mathcal O(\vert S_i\vert)$，总复杂度为 $\mathcal O(\sum\vert S_i\vert)$。

---

### 题解 13：题解[ARC201C] Prefix Covering

- 作者：zhangbo1000（UID 760291）
- 发布时间：2025-06-25 13:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hl7w4uy4

字符串最常用的算法就是哈希，其次是 trie，因为枚举方案不可行，哈希不太能做，所以考虑 trie。

题目要求对于每个 $1\le k\le N$ 求解，实际上相当于依次加入 $N$ 个串，每次插入完询问一次。

考虑 trie 上题目的含义：所有足够长的串都有一个串作为前缀，相当于从根节点一直往下走，一定能走到某个串的末尾。

这是道数数题，又没有明显的通项公式，考虑 dp。

设 $dp_u$ 为使 $u$ 为根节点的子树符合条件的方案数，$l_u,r_u$ 分别为 $u$ 的左右儿子，$s_u$ 为 $u$ 为根的子树内有多少个已添加串的结尾，那么：

- 若 $u$ 为已添加的某个串的结尾，则有：
  - 不选这个串，则左右子树必须分别符合条件，方案数为 $dp_{l_u}\times dp_{r_u}$。
  - 选这个串，则子树内可以随便选了，方案数为 $2^{s_u-1}$。
- 若 $u$ 不是，则没有第二种情况，其余同上。

暴力修改复杂度为 $O(\sum_{i=1}^{N}|S_i|)$，能过。

[代码及评测记录。](https://atcoder.jp/contests/arc201/tasks/arc201_c)

---

### 题解 14：题解：AT_arc201_c [ARC201C] Prefix Covering

- 作者：lw393（UID 1033990）
- 发布时间：2025-06-23 13:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/v6zx6k0x

前置知识：字典树，树形 dp。

这道题目算是经典字典树套路题了，但是注意题目中要求的是集合数，所以元素应当不重复。

这颗字典树应当是一颗二叉树。对于节点 $u$ 而言：

若 $l_u, r_u$ 分别为它的左儿子（A）和右儿子（B）的编号；

$end_u$ 为是否有以 $u$ 节点为终止字符串；

$c_u$ 为在 $u$ 节点子树内终止的不重复字符串个数；

$f_u$ 表示在 $u$ 子树内所拥有的字符串可以组合出多少种集合 $P$ 使得任意字符串 $S$ 在 $S$ 拥有 $u$ 代表的字符串的前缀时，都在 $P$ 中存在 $S$ 的某一前缀。

那么，我们有：

1. 若 $l_u,r_u$ 均并不存在，则 $f_u = end_u, c_u = end_u$；
2. 若有一个存在，我们有 $f_u = f_{l_u} \times f_{r_u} + [end_u = 1]\times 2^{c_u - 1}, c_u = c_{l_u} + c_{r_u} + end_u$。

解释：

对于情况 1，得出结论是简单的。

而对于情况 2， $f_{l_u} \times f_{r_u}$ 是由乘法原理得到，而在 $end_u = 1$ 时，我们可以在选择了 $u$ 节点时，随意选择子树内的任意节点，方案数是子集个数，即 $2^{c_u - 1}$。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int N = 1e5 + 5, mod = 998244353;

int fast_power(int a, int b){
  int ans = 1;
  while(b){
    if(b & 1) ans = ans * a % mod;
    a = a * a % mod;
    b >>= 1;
  }
  return ans;
}

struct node{
  int vis[2], end, dp, c, father;
}trie[N * 50];
int num = 1;

void insert(string s){
  int p = 1;
  for(int i = 0; i < s.length(); i++){
    int c = s[i] - 'A';
    if(trie[p].vis[c] == 0) trie[p].vis[c] = ++num, trie[num].father = p;
    p = trie[p].vis[c];
  }
  trie[p].end = 1;
  while(p != 0){
    if(trie[p].vis[0] == 0 && trie[p].vis[1] == 0) { trie[p].c = trie[p].end, trie[p].dp = trie[p].end; }
    else {
      int l = trie[p].vis[0], r = trie[p].vis[1];
      trie[p].c = trie[l].c + trie[r].c + trie[p].end;
      trie[p].dp = trie[l].dp * trie[r].dp % mod;
      if(trie[p].end) (trie[p].dp += fast_power(2, trie[p].c - 1)) %= mod;
    }
    p = trie[p].father;
  }
}

void solve(){
  int n; cin >> n;
  for(int i = 1; i <= n; i++){
    string s; cin >> s;
    insert(s);
    cout << trie[1].dp << '\n';
  }
}

signed main(){
  int t = 1;
  //cin >> t;
  while(t--){
    solve();
  }
  return 0;
}
```

---

