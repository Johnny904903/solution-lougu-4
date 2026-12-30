# AT_abc419_f [ABC419F] All Included

- 难度：省选/NOI−（difficulty=6）
- 标签：AC 自动机, 状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc419_f

## 题目描述

给定 $N$ 个小写英文字母字符串 $S_1, S_2, \ldots, S_N$，以及一个整数 $L$。

请你求出长度为 $L$ 的所有小写英文字母字符串中，包含 $S_1, S_2, \ldots, S_N$ 作为子串的字符串个数，答案对 $998244353$ 取模。

什么是子串？一个字符串 $S$ 的**子串**是指通过从 $S$ 的开头删除零个或多个字符、从结尾删除零个或多个字符后得到的字符串。
例如，`ab`、`bc` 和 `bcd` 都是 `abcd` 的子串，而 `ac`、`dc` 和 `e` 不是 `abcd` 的子串。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $L$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 4
ab
c
```

### 样例输出 #1

```text
153
```

### 样例输入 #2

```text
2 6
abc
cde
```

### 样例输出 #2

```text
54
```

### 样例输入 #3

```text
5 50
bbfogggj
zkbach
eedirhyc
ffgd
oemmswj
```

### 样例输出 #3

```text
689020583
```

## 提示

### 样例解释 1

满足条件的字符串有如 `abcz` 和 `cabc`。`acbd` 不包含 `ab` 作为子串，因此不满足条件。

### 数据范围

- $1 \leq N \leq 8$
- $1 \leq L \leq 100$
- $N$ 和 $L$ 均为整数。
- 每个 $S_i$ 是长度在 $1$ 到 $10$ 之间的字符串，仅包含小写英文字母。
- $S_i \neq S_j\ (i \neq j)$。

由 ChatGPT 4.1 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：题解：AT_abc419_f [ABC419F] All Included

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-08-25 15:21
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/q7mj0yfu

第一次实现 ABC 切掉 ABCDEF，也是第一次 Performance $2000+$，纪念一下。

看来集训了那么久起到效果了啊。

---

看到**所有的串都是子串**就可以往 AC 自动机上状压 dp 想了。

设 $dp_{i,j,k}$ 代表已确定了 $[1,i]$ 位，在 AC 自动机的第 $j$ 个位置，包含子串集合为 $\left \{ k \right \} $ 的情况。

比较棘手的是如何确定走到一个位置时，哪些串被包含了。考虑以下方案：

![](https://cdn.luogu.com.cn/upload/image_hosting/4sihcztx.png)

这时，$2$ 号节点的 fail 指针肯定是指向 $3$ 号节点的，考虑类似于 fail 指针改变一个节点指向的节点一样，把 $3$ 号点的到达时包含的子串也上传到 $2$ 号节点上来。

接下来的 dp 是简单的。注意初始化的问题。

用 $n,k,S,T$ 分别表示原题的 $N$，$L$，字符集大小，字符串长度和，时间复杂度 $O(2^nkST)$。

## 代码

人生中第一次独立写 AC 自动机，居然写出来了。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

struct node{
	int son[30];	//一些地方直接指向 fail 指针  
	int fail;	//代表 fail 指针  
	int ed;	//代表这是哪个串  
	int fa;	//代表父亲  
	int x;	//代表来的字符  
}Trie[100];	//开得很大 相信跑下 
int idx=0;	//就是 0 的这个位置  

int dp[300][300][300];	//dp[i][j][k] 代表 前 i 个位置、在 j 号节点、包含 k 的情况  

string s;
int m;
void insert(int id0,int id1,int id2){
//	cout<<'#'<<id0<<' '<<id1<<' '<<id2<<endl;
	if(id1==m+1){
		Trie[id0].ed=(1<<id2);	//改一种方法  
		return;
	}
	int nxt=Trie[id0].son[s[id1]-'a'+1];
	if(!nxt)	Trie[id0].son[s[id1]-'a'+1]=++idx,nxt=idx;
	Trie[nxt].fa=id0;
	Trie[nxt].x=s[id1]-'a'+1; 
	insert(nxt,id1+1,id2);	//代表字典树的构建  
}
void BFS(){
	queue<int> q;
	q.push(0);
	while(!q.empty()){
		int u=q.front();
		q.pop();
		Trie[u].fail=Trie[Trie[Trie[u].fa].fail].son[Trie[u].x];
		Trie[u].ed|=Trie[Trie[u].fail].ed;
		if(Trie[u].fail==u)	Trie[u].fail=0;
		for(int i=1;i<=26;i++){
			if(!Trie[u].son[i]){
				Trie[u].son[i]=Trie[Trie[u].fail].son[i];
			}
			else	q.push(Trie[u].son[i]);
		}
	}
}
const int mod=998244353;
int n,k;
signed main(){
	cin>>n>>k;
	for(int i=0;i<n;i++){
		cin>>s;
		m=s.size();
		s=' '+s;
		insert(0,1,i);
//		cout<<endl;
	} 
	BFS(); 
//	for(int i=0;i<=idx;i++){
//		cout<<'!'<<i<<' '<<Trie[i].fa<<' '<<Trie[i].fail<<' '<<Trie[i].x<<' '<<Trie[i].ed<<endl;;
//	}
//	cout<<Trie[1].son[3]<<endl;
//	cout<<Trie[2].son[3]<<endl;
	dp[0][0][0]=1;	//最初始的情况 
	for(int i=0;i<k;i++){
		for(int j=0;j<=idx;j++){
			for(int k1=0;k1<(1<<n);k1++){
				dp[i][j][k1]%=mod;
				for(int l=1;l<=26;l++){
					dp[i+1][Trie[j].son[l]][k1|Trie[Trie[j].son[l]].ed]+=dp[i][j][k1];
				}
			}
		}
	} 
	int include13=0;
	for(int j=0;j<=idx;j++){
//		for(int k1=0;k1<(1<<n);k1++){
			include13+=dp[k][j][(1<<n)-1];
			include13%=mod;
//		}
	}
	cout<<include13<<endl;
	return 0;
}//ABC419F 
```

---

### 题解 2：题解：AT_abc419_f [ABC419F] All Included

- 作者：Tomwsc（UID 1418967）
- 发布时间：2025-12-16 21:43
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/or2uilsd

简单题，赛后补个题解。

## 思路

注意到数据范围很小，因此先想到一个暴力的 dp。但是如果只是普通的 dp，表达不了现在的字符串的模样，因此考虑在 trie 或 ACAM 上 dp，又因为需要表示子串之间的包含关系，所以选择 ACAM。

分析 dp 的状态。首先肯定有一维表示的是现在 dp 到第几个字符。然后你观察到 $n$ 很小，所以可以考虑在处理 fail 时状压一下把每一个字符串是否出现搞出来。于是状态就呼之欲出了：

设 $f_{i, j, k}$ 表示此时枚举到字符串的第 $j$ 位、 枚举到 ACAM 上的节点 $i$、且当前状态为 $k$ 的方案数。转移是简单的：

$$f_{i, j, k\operatorname{OR} \operatorname{state\ of}j}\leftarrow \sum f_{i-1, fa_j,k}$$

初始值为：$f_{0, 0, 0} = 1$。其中 $\operatorname{state\ of}j$ 表示 $j$ 号节点的状压成的状态。

记 $S$ 表示 ACAM 的节点个数，则时间复杂度：$O(2^NLS)$。

## 代码

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

constexpr ll inf = (1ll << 62);
constexpr int N = 100;

int n, l;
struct acam {
	struct Trie {
		int c[26], fail, x;
	} trie[N];
	int tot = 0;

	int get(char c) { return c - 'a'; }

	void insert(string s, int id) {
		int p = 0;
		for (auto i : s) {
			if (!trie[p].c[get(i)]) {
				trie[p].c[get(i)] = ++tot;
			}
			p = trie[p].c[get(i)];
		}
		trie[p].x |= 1 << id;
	}

	void build() {
		queue<int> q;
		for (int i = 0; i < 26; i++) {
			if (trie[0].c[i]) {
				q.push(trie[0].c[i]);
				trie[trie[0].c[i]].fail = 0;
			}
		}
		while (!q.empty()) {
			int u = q.front();
			q.pop();
			for (int i = 0; i < 26; i++) {
				if (!trie[u].c[i]) trie[u].c[i] = trie[trie[u].fail].c[i];
				else {
					q.push(trie[u].c[i]);
					trie[trie[u].c[i]].fail = trie[trie[u].fail].c[i];
					trie[trie[u].c[i]].x |= trie[trie[trie[u].c[i]].fail].x;
				}
			}
		}
	}
} ac;

template <typename T>
concept Can_bit = requires(T x) { x >>= 1; };

template <int MOD>
struct modint {
    int val;
    
    static int norm(long long x) { 
        x %= MOD;
        if (x < 0) x += MOD;
        return (int)x;
    }
    static constexpr int get_mod() { return MOD; }
    
    modint() : val(0) {}
    modint(long long x) : val(norm(x)) {}
    modint(int x) : val(norm(x)) {}
    
    modint inv() const {
        assert(val != 0);
        int a = val, b = MOD, u = 1, v = 0;
        while (b) {
            int t = a / b;
            a -= t * b; swap(a, b);
            u -= t * v; swap(u, v);
        }
        return modint(u);
    }
    
    modint operator-() const { return modint(val == 0 ? 0 : MOD - val); }
    
    bool operator==(const modint& o) const { return val == o.val; }
    bool operator!=(const modint& o) const { return val != o.val; }
    bool operator<(const modint& o) const { return val < o.val; }
    bool operator<=(const modint& o) const { return val <= o.val; }
    bool operator>(const modint& o) const { return val > o.val; }
    bool operator>=(const modint& o) const { return val >= o.val; }
    
    modint& operator+=(const modint& o) { 
        val = (val + o.val) % MOD;
        return *this;
    }
    
    modint& operator-=(const modint& o) { 
        val = norm(val - o.val);
        return *this;
    }
    
    modint& operator*=(const modint& o) { 
        val = (int)((long long)val * o.val % MOD);
        return *this;
    }
    
    modint& operator/=(const modint& o) { 
        return *this *= o.inv();
    }
    
    friend modint operator+(modint a, const modint& b) { return a += b; }
    friend modint operator-(modint a, const modint& b) { return a -= b; }
    friend modint operator*(modint a, const modint& b) { return a *= b; }
    friend modint operator/(modint a, const modint& b) { return a /= b; }
    
    friend istream& operator>>(istream& is, modint& a) {
        long long v;
        is >> v;
        a.val = norm(v);
        return is;
    }
    
    friend ostream& operator<<(ostream& os, const modint& a) {
        return os << a.val;
    }
    
    template <typename T>
    modint pow(T b) const {
        assert(b >= 0);
        modint x = *this, res = 1;
        while (b) {
            if (b & 1) res *= x;
            x *= x;
            b >>= 1;
        }
        return res;
    }
};

using M107 = modint<1000000007>;
using M998 = modint<998244353>;

using Mint = M998;

template <typename Mint>
struct Comb {
    vector<Mint> fact, invfact;
    int n;
    
    Comb(int _n) : n(_n) {
        fact.resize(n + 1);
        invfact.resize(n + 1);
        fact[0] = 1;
        for (int i = 1; i <= n; i++) fact[i] = fact[i-1] * i;
        invfact[n] = fact[n].inv();
        for (int i = n; i >= 1; i--) invfact[i-1] = invfact[i] * i;
    }
    
    Mint C(int n, int k) {
        if (k < 0 || k > n) return 0;
        return fact[n] * invfact[k] * invfact[n-k];
    }
    
    Mint A(int n, int k) {
        if (k < 0 || k > n) return 0;
        return fact[n] * invfact[n-k];
    }
    
    Mint binom(int n, int k) { return C(n, k); }
    Mint perm(int n, int k) { return A(n, k); }
};

void solve() {
	cin >> n >> l;
	for (int i = 0; i < n; i++) {
		string s;
		cin >> s;
		ac.insert(s, i);
	}
	ac.build();
	vector<vector<vector<Mint>>> f(l + 1, vector<vector<Mint>> (ac.tot + 1, vector<Mint> (1 << n)));
	f[0][0][0] = 1;
	for (int i = 0; i < l; i++) {
		for (int j = 0; j <= ac.tot; j++) {
			for (int k = 0; k < (1 << n); k++) {
				for (int p = 0; p < 26; p++) {
					f[i + 1][ac.trie[j].c[p]][k | ac.trie[ac.trie[j].c[p]].x] += f[i][j][k];
				}
			}
		}
	}
	Mint ans = 0;
	for (int i = 0; i <= ac.tot; i++) {
		ans += f[l][i][(1 << n) - 1];
	}
	cout << ans << "\n";
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int t = 1;
	// cin >> t;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 3：题解：AT_abc419_f [ABC419F] All Included

- 作者：zhangxiaoyu008（UID 461043）
- 发布时间：2025-08-28 09:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vk1skvpl

[本题加强版](https://www.luogu.com.cn/problem/P4045)

一个比较简单的 $\mathtt{AC}$ 自动机 + 状压 $\mathtt{DP}$。

令 $f_{i, j, S}$ 表示到了第 $i$ 位，$\mathtt{AC}$ 自动机上的结点为 $j$，包含的集合 $S$ 的方案数。

然后刷表。

$$\large f_{i + 1, {\text{tr}}_{j, k}, S \lor \text{ed}_{\text{tr}_{j, k}}} \leftarrow f_{i, j, S}$$

:::info[$\large{\mathbf{Code}}$]{open}
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
const int N = 15, M = 85, K = 105, mod = 998244353;
int n, L, idx, fail[M], tr[M][26], ed[M], f[K][M][260];
char s[N];
void update(int &v, int c) {
	v += c;
	if(v >= mod) v -= mod;
}
void insert(char *s, int id) {
	int p = 0;
	for(int i = 0; s[i]; i ++) {
		int c = s[i] - 'a';
		if(!tr[p][c]) tr[p][c] = ++ idx;
		p = tr[p][c];
	}
	ed[p] |= (1 << id);
}
queue<int> q;
void build() {
	for(int i = 0; i < 26; i ++)
		if(tr[0][i])
			q.push(tr[0][i]);
	while(!q.empty()) {
		int u = q.front();
		q.pop();
		ed[u] |= ed[fail[u]];
		for(int i = 0; i < 26; i ++)
			if(tr[u][i]) {
				fail[tr[u][i]] = tr[fail[u]][i];
				q.push(tr[u][i]);
			}
			else tr[u][i] = tr[fail[u]][i];
	}
}
int main()
{
	scanf("%d%d", &n, &L);
	for(int i = 0; i < n; i ++) {
		scanf("%s", s);
		insert(s, i);
	}
	build();
	f[0][0][0] = 1;
	for(int i = 0; i < L; i ++)
		for(int j = 0; j <= idx; j ++)
			for(int k = 0; k < (1 << n); k ++)
				if(f[i][j][k])
					for(int l = 0; l < 26; l ++) {
						int p = tr[j][l];
						update(f[i + 1][p][k | ed[p]], f[i][j][k]);
					}
	int res = 0;
	for(int i = 0; i <= idx; i ++) update(res, f[L][i][(1 << n) - 1]);
	printf("%d\n", res);
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc419_f [ABC419F] All Included

- 作者：rhn7（UID 760998）
- 发布时间：2025-08-26 00:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/nb4jl22r

不用 AC 自动机也可以 AC！

令 $dp_{l,a}$ 表示长度为 $l$ 的字符串，串 $S_i$ 匹配了 $a_i$ 位的方案数。

每次转移就枚举下一个字符 $c$，让每个 $a_i$ 变为 $nxt_{i,a_i,c}$。$nxt_{i,j,k}$ 就是 KMP 自动机，表示 $S_i$ 与当前字符串的后缀匹配的最长长度为 $j$ 时，加入字符 $k$ 后的后缀能匹配多少位。注意 $S_i$ 已经匹配完时就不用变 $a_i$ 了。

但状态数高达 $L \cdot 11^n$，考虑到有效状态很少，用记忆化搜索即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef int ll;
const ll P=998244353;
ll n,L,a[15],m[15],nxt[15],f[15][15][26];
string s;
map<pair<ll,ll>,ll> dp;
ll cal(ll a[15]){
	ll res=0;
	for(ll i=1;i<=n;i++) res=res*11+a[i];
	return res; 
}
ll dfs(ll l,ll a[15]){
	if(l>L){
		ll fl=1;
		for(ll i=1;i<=n;i++) fl&=(a[i]==m[i]);
		return fl;
	}
	if(dp.count({l,cal(a)})) return dp[{l,cal(a)}];
	ll b[15],res=0;
	for(ll i=0;i<26;i++){
		for(ll j=1;j<=n;j++) b[j]=(a[j]==m[j])?m[j]:f[j][a[j]][i];
		(res+=dfs(l+1,b))%=P; 
	}
	return dp[{l,cal(a)}]=res;
}
int main(){
	ios::sync_with_stdio(0);
	cin>>n>>L;
	for(ll t=1;t<=n;t++){
		cin>>s;m[t]=s.size();
		s=" "+s;ll i=1,j=0;
		memset(nxt,0,sizeof(nxt));
		while(i<=m[t]){
			if(s[i+1]==s[j+1]) nxt[++i]=++j;
			else (!j)?i++:j=nxt[j];
		}
		for(ll i=0;i<m[t];i++){
			for(ll j=0;j<26;j++){
				if(j==s[i+1]-'a') f[t][i][j]=i+1;
				else f[t][i][j]=f[t][nxt[i]][j];
			}
		}
	}
	cout<<dfs(1,a);
	return 0;
}
```

---

### 题解 5：题解：AT_abc419_f [ABC419F] All Included

- 作者：沃若（UID 55572）
- 发布时间：2025-08-25 14:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k9rrjr0l

## ABC 419 F - All Included

### 题目大意

给定 $N$ 个小写英文字符串 $S_i$。

求长度为 $L$ 的包含所有 $S_i$ 为子串的小写英文字符串的方案数，答案为 $998,244,353$ 取模。

### 题目标签

- 状压DP
- AC自动机
- trie 图

### 题解

考虑状压DP：当前长度为 $i$，包含 $S_i$ 作为子串的压缩后的状态为 $j (0 \leq j < 2^N)$。

我们发现，为了能够在状态直接进行转移，我们还需要维护当前的后缀，才能在追加字符的同时判断输入的字符串 $S_i$ 是否出现。

长度为 $10$ 的后缀最多可能有 $26^{10}$ 种，直接将后缀作为状态并不可行。但实际上有效的后缀很少，我们将这一问题类推到多模式字符串匹配问题，则可以想到利用AC自动机进行优化这一过程。

我们先对所有输入的模式串 $S_i$ 建立AC自动机，并加入 trie 图优化。此时状态数只有 $\sum |S_i|$ 种，且在追加字符时可以直接利用 trie 图上的边找到下一个状态。

根据AC自动机的结论，每当经过一个模板串的 endpos 在 fail 树中的子树，这个模板串就出现一次。所以我们还要做一次拓扑排序，以得到 fail 树上每个节点到根路径上，经过的所有模板串状态的并集。

具体实现请阅读参考代码。

时间复杂度：$O(|\Sigma| \cdot 2^N \cdot L \cdot \left( \sum |S_i| \right))$。

额外空间复杂度：$O(|\Sigma| \cdot \left( \sum |S_i| \right) + 2^N \cdot L \cdot \left( \sum |S_i| \right))$。

### 参考代码

```cpp
#include <bits/stdc++.h>

using namespace std;

const int MOD = 998'244'353;

struct trie {
	int c[26];
	int fail;
	int d;
	int mask;
};

int n, m;
trie t[85];
int tot;
int dp[105][85][1 << 8];

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> m;
	for (int i = 0; i < n; i++) {
		string s;
		cin >> s;
		int cur = 0;
		for (const auto& j : s) {
			int& nxt = t[cur].c[j - 'a'];
			if (nxt == 0)
				nxt = ++tot;
			cur = nxt;
		}
		t[cur].mask = 1 << i;
	}
	queue<int> q;
	for (const auto& i : t[0].c)
		if (i != 0)
			q.push(i);
	while (!q.empty()) {
		auto& cur = t[q.front()];
		q.pop();
		for (int i = 0; i < 26; i++) {
			if (cur.c[i] == 0)
				cur.c[i] = t[cur.fail].c[i];
			else {
				t[cur.c[i]].fail = t[cur.fail].c[i];
				t[t[cur.fail].c[i]].d++;
				q.push(cur.c[i]);
			}
		}
	}
	for (int i = 0; i <= tot; i++)
		if (t[i].d == 0)
			q.push(i);
	vector<int> v;
	while (!q.empty()) {
		int cur = q.front();
		q.pop();
		v.push_back(cur);
		const int f = t[cur].fail;
		if (--t[f].d == 0)
			q.push(f);
	}
	reverse(begin(v), end(v));
	for (const auto& i : v)
		t[i].mask |= t[t[i].fail].mask;
	dp[0][0][0] = 1;
	const int K = 1 << n;
	for (int i = 0; i < m; i++)
		for (int j = 0; j <= tot; j++)
			for (int k = 0; k < K; k++)
				for (const auto& c : t[j].c)
					if ((dp[i + 1][c][k | t[c].mask] += dp[i][j][k]) >= MOD)
						dp[i + 1][c][k | t[c].mask] -= MOD;
	long long res = 0;
	for (int i = 0; i <= tot; i++)
		res += dp[m][i][K - 1];
	cout << res % MOD << '\n';
	return 0;
}
```

整场比赛题解：[AtCoder Beginner Contest 419 题解 (A~F)](https://www.luogu.com.cn/article/o5k3zkxu)。

---

### 题解 6：题解：AT_abc419_f [ABC419F] All Included

- 作者：残阳如血（UID 726139）
- 发布时间：2025-12-13 15:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xxdwo3a8

多个模式串，考虑往 AC 自动机上 DP 上想。

$n\le 8$，因此我们可以状压记录当前状态下每个模式串是否被选择。我们定义 $f(i,u,S)$ 表示长度为 $i$，在 AC 自动机上的结点 $u$，已经选择的模式串集合为 $S$ 时的方案数。

假设我们新增了一个结点 $u$，那么对于 $u$ 以及所有通过 $\rm fail$ 指针可以到达的结点，以其为结尾的每个模式串都可以加入 $S$。直接跳的时间复杂度可能为退化，所以可以在建立 AC 自动机的时候预处理每个结点的贡献集合。

然后直接转移即可。

下面代码时间复杂度是 $O(L|\Sigma|2^{N}\sum|S_i|)$ 的。[AC Link](https://atcoder.jp/contests/abc419/submissions/71645204)。

---

### 题解 7：AT_abc419_f [ABC419F] All Included 题解

- 作者：andycode（UID 907368）
- 发布时间：2025-08-20 11:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/up10wyam

## 题目大意
给出 $N$ 个只包含小写字母的字符串，求有多少个长度为 $L$ 的只包含小写字母的字符串 $S$，使得给出的 $N$ 个字符串均为 $S$ 的子串。
## 思路
不会 AC 自动机的同学请移步 [OI-Wiki](https://oi-wiki.org/string/ac-automaton/)。

为了统一描述，之后本文会将字符串 $S_1,S_2,\cdots,S_N$ 统称为模式串。

看到这种多模式串匹配问题，很容易想到 AC 自动机，那么问题就转化为了求在 AC 自动机的字典图中，从根节点出发经过 $L$ 条边，并使得所有模式串都能被匹配到的路径的数量。

又注意到 $N\le 8,L\le 100,|S_i|\le 10$，数据范围极小，于是我们就可以直接建出字典图在上面进行 dp。

具体而言，我们先预处理出 $G_i$ 表示字典图中的节点（或者说状态） $i$ 能够通过跳 fail 指针匹配到的模式串的集合。设 $f_{i,j,P}$ 表示从起点开始，经过 $i$ 条边，终点为节点 $j$，且能够匹配到的模式串集合为 $P$ 的路径数。然后通过 bfs 进行转移，设当前状态为 $f_{i,j,P}$，那么对于节点 $j$ 所连向的节点 $v$，$f_{i+1,v,P\cup G_v}\gets f_{i+1,v,P\cup G_v}+f_{i,j,P}$，若 $f_{i+1,v,P\cup G_v}$ 还不在队列中，则将其加入队列。

记所有模式串的集合为 $\Omega$，所有节点的集合为 $Q$，字符集（即 $26$ 个小写英文字母）为 $\Sigma$，那么答案为 $\sum\limits_{u\in Q}f_{L,u,\Omega}$，时间复杂度为 $O(2^NL|Q||\Sigma|)$，可以轻松通过此题。注意及时取模。

[代码](https://atcoder.jp/contests/abc419/submissions/68649301)。

---

### 题解 8：题解：AT_abc419_f [ABC419F] All Included

- 作者：robertuu（UID 477597）
- 发布时间：2025-08-27 16:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tawfnruz

## [ABC419F - All Included](https://www.luogu.com.cn/problem/AT_abc419_f)

### 题目大意

给出了 $N$ 个互不相同的字符串 $S_i$，求有多少个长度为 $L$ 的字符串 $T$ 使得全部 $N$ 个给出的字符串都是其子串。

### 分析

注意到数据范围中的 $N \le 8$，可以考虑 $O(2^n)$ 和 $O(n!)$ 级别的算法，又因为是涉及“是否包含”的问题，可以优先考虑状态压缩动态规划。
DP 的决策是每次向 $T$ 的尾部加入一个字母，状态中需要保存有当前的后缀信息，以检验当前是否出现了一个给出的字符串。

DP 状态：$dp_{i,s,p}$ 表示当前处理完成了 $T$ 的前 $i$ 个字母，已经包含的 $S_i$ 构成的集合是 $s$（即状态压缩），当前的后缀状态是 $p$。

但是显然，我们不需要知道当前后缀具体是什么，只需要关心后缀是否构成 $S_i$ 的前缀。因此可以使用 Trie 树保存全部 $S_i$，在其结尾位置进行标记，使用 Trie 上的节点表示后缀状态 $p$。利用 AC 自动机的 fail 指针来进行“在某节点 $p$ 的状态后再增加某一字符”的位置转移，实现在加入字母时对后缀状态 $p$ 进行动态更新。

根据 fail 树的性质，一个节点在 fail 树中的子树中所有节点所对应的字符串都是其后缀，因此需要将结尾位置标记在 fail 树中上传，以实现“判断是否出现了某个 $S_i$”。状态转移时直接根据结尾标记的情况更新 $s$ 即可。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int mod = 998244353;
string s[9];
int cnt = 1,sons[101][26],fail[101],endstr[101];
// endstr - 结尾标记，直接保存成状态压缩集合的形式
inline int getfail(int x,int p)
{
	x = fail[x];
	while(x && !sons[x][p]) x = fail[x];
	return sons[x][p];
}
inline void init(int x,int id,int p)
{
	if(p == s[id].length())
	{
		endstr[x] |= (1<<(id-1));
		return;
	}
	if(!sons[x][s[id][p]-'a']) sons[x][s[id][p]-'a'] = ++cnt;
	init(sons[x][s[id][p]-'a'],id,p+1);
}
inline void makefail() // 创建 fail 树，上传结尾标记 endstr
{
	queue<int> q; q.push(1);
	while(!q.empty())
	{
		int x = q.front(); q.pop();
		for(int i = 0;i < 26;i++)
			if(sons[x][i])
			{
				fail[sons[x][i]] = getfail(x,i);
				endstr[sons[x][i]] |= endstr[fail[sons[x][i]]];
				q.push(sons[x][i]);
			}
	}
}
int dp[101][1<<8][101];
int main()
{
	for(int i = 0;i < 26;i++) sons[0][i] = 1;
	int n,l; cin >> n >> l;
	for(int i = 1;i <= n;i++)
	{
		cin >> s[i];
		init(1,i,0);
	}
	makefail();
	dp[0][0][1] = 1;
	for(int i = 0;i < l;i++)
		for(int j = 0;j < (1<<n);j++)
			for(int k = 1;k <= cnt;k++)
				for(int l = 0;l < 26;l++)
				{
					int nxt = 0;
					if(sons[k][l]) nxt = sons[k][l];
					else nxt = getfail(k,l);
					if(endstr[nxt])
						dp[i+1][j|endstr[nxt]][nxt] = (dp[i+1][j|endstr[nxt]][nxt] + dp[i][j][k]) % mod;
					else
						dp[i+1][j][nxt] = (dp[i+1][j][nxt] + dp[i][j][k]) % mod;
				}
	int ans = 0;
	for(int i = 1;i <= cnt;i++)
		ans = (ans + dp[l][(1<<n)-1][i]) % mod;
	cout << ans << endl;
	return 0;
}
```

时间复杂度：$O(26\cdot2^nl\cdot\sum|S_i|)$ （$\sum|S_i|$ 表示所有 $S_i$ 的长度之和，即 Trie 树的节点数）。

[AtCoder AC](https://atcoder.jp/contests/abc419/submissions/68836998)

---

### 题解 9：题解：AT_abc419_f [ABC419F] All Included

- 作者：CuteSheep128（UID 553501）
- 发布时间：2025-08-27 09:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/peo90oi7

典题。

考虑多字符串匹配的经典做法，把匹配拍到所有 $S$ 串的 AC 自动机上，那么往后接一个字符相当于走一条边。

那么考虑 AC 自动机的一个节点代表一个后缀，记下所有可以匹配上的串 $S$，这里使用状压成一个数 $k$。

那么问题转化为，一张图上从某个点开始的所有长度为 $L$ 的路径上的所有点的按位或为 $2^N-1$ 的条数。

可以 DP。

---

### 题解 10：【copied】419F

- 作者：Ivan422（UID 662425）
- 发布时间：2025-08-16 22:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2sgzu50s

闲话：出现了 AI 翻译被题面控制，导致部分人类输出了奇奇怪怪的结果。

题意：给你 $n$ 个字符串，让你生成一个长度为 $l$ 的字符串，满足这个字符串的子串包含了所有 $n$ 个字符串。求不同的 $l$ 字符串的个数。

数据范围看起来非常小，$n\le 8$ 并且 $l\le 100$。我们思考如何做这个题，显然这个范围是给你暴力或者状压的。暴力复杂度有问题，考虑如何状压。看起来虽然非常不可做，但是我们发现这个东西有关子串，那么可以使用 AC 自动机处理出这些串的模式匹配串，容易记录出一个节点可以走到多少个子串，这个东西记为 $to_p$。

然后我们考虑状压一下，设 $dp_{i,sta,p}$ 为前 $i$ 个位置，包含了 $sta$ 状态下的子串，跳到了自动机上的 $p$ 节点。显然初始值为 $dp_{0,0,0}=1$。我们枚举每一个状态，并且节点 $p$ 进行一个跳 $nxt$ 数组的操作，得出后一个字符串的状态，同时记录新的选择字符串情况 $ns$，这时我们就可以得出一个新的状态 $dp_{i+1,ns,pp}$，这里的 $pp$ 就是跳完 $nxt$ 后的节点。根据加法原理易得转移式 $dp_{i+1,ns,pp}=(dp_{i+1,ns,pp}+dp_{i,sta,p})\bmod 998244353$。

那么我们这题就几乎做完了。根据状态定义，$\sum_{i=0}^{cnt}dp_{l,2^n-1,i}\bmod 998244353$ 就是答案（也就是每一个节点作为终止节点求出的答案），这里的 $cnt$ 是 AC 自动机的节点数。

接下来我们还需要解决一个问题：对于空间的处理。因为字符串很短，只有 $10$ 的长度，所以我们发现再怎么多节点也只有不超过 $80$ 个节点。什么？你说你 RE 了？那就是你开小了。这题竟然有很多种不同的数组开的大小，大家千万不要弄错了，或者你直接像我赛时一样开 $2^8+10$。

到这里就结束了，看代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=(1<<8)+10,M=85,K=105,P=998244353;
int n,l;
int nxt[M][26],fail[M],rt,cnt,ans;
int mrk[M],ed[N],dp[K][N][M];
void insert(string s,int id){
	int p=rt;
	for(auto v:s){
		if(!nxt[p][v-'a'])nxt[p][v-'a']=++cnt;
		p=nxt[p][v-'a'];
	}
	mrk[p]|=(1<<id);
}
queue<int>q;
void getf(){
	for(int i=0;i<26;i++)if(nxt[rt][i])
		q.push(nxt[rt][i]);
	while(q.size()){
		int f=q.front();q.pop();
		for(int i=0;i<26;i++){
			int p=nxt[f][i];
			if(!p)
				nxt[f][i]=nxt[fail[f]][i];
			else{
				fail[p]=nxt[fail[f]][i];
				mrk[p]|=mrk[fail[p]];
				q.push(p);
			}
		}
	}
}
string s[15];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>l;
	for(int i=1;i<=n;i++)
		cin>>s[i],insert(s[i],i-1);
	getf();
	dp[0][0][0]=1;
	for(int i=1;i<=l;i++){
		for(int sta=0;sta<(1<<n);sta++){
			for(int p=0;p<=cnt;p++){
				if(!dp[i-1][sta][p])
					continue;
				for(int j=0;j<26;j++){
					int pp=nxt[p][j];
					int ns=sta|mrk[pp];
					dp[i][ns][pp]=(dp[i][ns][pp]+dp[i-1][sta][p])%P;
				}
			}
		}
	}
	int ans=0;
	for(int i=0;i<=cnt;i++)
		ans=(ans+dp[l][(1<<n)-1][i])%P;
	cout<<ans;
	return 0;
}
```

---

### 题解 11：题解：AT_abc419_f [ABC419F] All Included

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-08-16 19:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q05tha1m

## AT_abc419_f [ABC419F] 全部包含 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc419_f)

### 题目大意

给出 $N$ 个小写英文字母组成的字符串 $S_i$ 和正整数 $L$。问有多少种由小写英文字母组成的长为 $L$ 的字符串，每个 $S_i$ 都是它的一个子串。回答方案数对 $998244353$ 取余。

$N \le 8, L \le 100$，且每个 $S_i$ 长度不超过 $10$。

### 思路及实现

作者在场上，~~很快啊~~，就想到思路了，可惜最后一点点实现细节写错，错过半分钟，痛失 $550$ pts。

---

观察到 $N$ 很少，并且每个串在过程中只有出现过和尚未出现两种可能，所以考虑状压。

同时我们观察 $L$ 小，所以考虑类似数位 DP 的思想（但是不是数位 DP）去枚举每一位，然后结合 AC 自动机完成 DP。

---

设计状态，$dp_{i, k}$ 表示填充了前 $i$ 位，并且用二进制 $k$ 表示 $N$ 个串是否完整出现过。但是这就有一个问题，这种状态并不确定有没有串马上就要变完整。

因此，我们引入 Trie 树，提前在其中加入各个字符串，添加一维状态枚举当前在 Trie 的哪个节点上。$dp_{i,j,k}$ 表示填充前 $i$ 位，完成了 $k$，目前在 Trie 树的第 $j$ 个节点上。这样枚举接下来添加到串末的字符，从而在 Trie 上再走一步逐步构成完整的子串，或者则**失配**从其他可能的子串走起。

现在，我们可以利用 KMP 的思想，产生 AC 自动机，建立失配指针，在继续向下走不能构成完整串时改变 $j$ 到前面甚至其他模式串上，从而枚举所有可能。

DP 不需要滚动数组，并且我实现采用了从已有状态转移到后面状态。失配指针在下一个字符不是模式串需要时直接赋值给了 Trie 树数组，相当于字典图而非字典树了。

---

完成匆忙，文章如有疏漏，欢迎指正！

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
ll N, L;
string S;
inline int ti(char x) { return x - 'a'; }
ll trie[105][30], cnt = 0;
ll fail[105];
ll exist[105];
void insert(string s, ll p)
{
	ll now = 0;
	for (int i = 0; i < s.length(); i++)
	{
		ll c = ti(s[i]);
		if (trie[now][c] == 0) trie[now][c] = ++cnt;
		now = trie[now][c];
	}
	exist[now] |= (1 << p);
}
void buildac()
{
	queue<ll> q;
	for (int c = 0; c <= 25; c++)
	{
		if (trie[0][c] != 0)
		{
			q.push(trie[0][c]);
			fail[trie[0][c]] = 0;
		}
	}
	while (!q.empty())
	{
		ll now = q.front(); q.pop();
		for (int c = 0; c <= 25; c++)
		{
			if (trie[now][c] != 0)
			{
				q.push(trie[now][c]);
				fail[trie[now][c]] = trie[fail[now]][c];
				exist[trie[now][c]] |= exist[fail[trie[now][c]]];
			}
			else
				trie[now][c] = trie[fail[now]][c];
		}
	}
}
ll dp[105][105][260], ans = 0;
int main()
{
	scanf("%lld%lld", &N, &L);
	for (int i = 1; i <= N; i++)
	{
		cin >> S;
		insert(S, i - 1);
	}
	buildac();
	memset(dp, 0, sizeof(dp));
	dp[0][0][0] = 1;
	for (int i = 0; i <= L - 1; i++)
		for (int j = 0; j <= cnt; j++)
			for (int k = 0; k <= ((1 << N) - 1); k++)
			{
				if (dp[i][j][k] == 0) continue;
				for (int c = 0; c <= 25; c++)
				{
					ll nj = trie[j][c];
					ll nk = k | exist[trie[j][c]];
					dp[i + 1][nj][nk] = (dp[i + 1][nj][nk] + dp[i][j][k]) % mod;
				}
			}
	for (int j = 0; j <= cnt; j++)
		ans = (ans + dp[L][j][(1 << N) - 1]) % mod;
	printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 12：题解：AT_abc419_f [ABC419F] All Included

- 作者：DarkShadow（UID 561833）
- 发布时间：2025-08-17 10:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gmrwr5sk

## 题目大意：

给出 $N$ 个字符串，求所有长度为 $L$ 的字符串中，包含所有字符串作为子串的数量。

## 思路分析：

首先把 $N$ 个字符串建立 AC 自动机，由于 $N \le 8$，可以直接在上面做状压 DP。

设 $f_{i,j,k}$ 表示当前考虑到了第 $i$ 个字符，当前是 AC 自动机上的第 $j$ 个节点，状态为 $k$ 的方案数。

转移就直接枚举所有的字母，在自动机上转移就行了。

## 完整代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod=998244353;
int tr[105][26],fail[105],vis[105],n,l,cnt=1,dp[105][105][305];
char s[105];
queue<int> q;
void insert(int a){
	int u=1,len=strlen(s+1),t;
	for(int i=1;i<=len;i++){
		t=s[i]-'a';
		if(!tr[u][t])  tr[u][t]=++cnt;
		u=tr[u][t];
	}
	vis[u]|=(1<<a-1);
}
void bfs(){
	int u,v,t;
	fail[1]=1;
	for(int i=0;i<26;i++){
		u=tr[1][i];
		if(u){
			fail[u]=1;
			q.push(u);
		}
		else  tr[1][i]=1;
	}
	while(!q.empty()){
		u=q.front();
		q.pop();
		vis[u]|=vis[fail[u]];
		for(int i=0;i<26;i++){
			v=tr[u][i];
			if(v){
				fail[v]=tr[fail[u]][i];
				q.push(v);
			}
			else  tr[u][i]=tr[fail[u]][i];
		}
	}
}
int main(){
	int t;
	scanf("%d%d",&n,&l);
	for(int i=1;i<=n;i++){
		scanf("%s",s+1);
		insert(i);
	}
	bfs();
	dp[1][1][0]=1;
	for(int i=1;i<=l;i++)
		for(int j=1;j<=cnt;j++)
			for(int k=0;k<(1<<n);k++){
				t=dp[i][j][k];
				if(!t)  continue;
				for(int x=0;x<26;x++)
					dp[i+1][tr[j][x]][k|vis[tr[j][x]]]+=t,dp[i+1][tr[j][x]][k|vis[tr[j][x]]]%=mod;
			}
	int ans=0;
	for(int i=1;i<=cnt;i++)
		ans=(ans+dp[l+1][i][(1<<n)-1])%mod;
	printf("%d",ans);
	return 0;
}
```

---

### 题解 13：题解：AT_abc419_f [ABC419F] All Included

- 作者：lzdll（UID 925129）
- 发布时间：2025-08-25 14:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oy49jaou

## 做法
首先，注意到字符串之间可能有重叠，也就是说上一个字符串的后缀是下一个字符串的前缀，所以想到使用 AC 自动机来解决这个问题。我们只需要使用最基础的 AC 自动机，即带 fail 指针的字典树。

然后注意到 $n$ 比较小，我们考虑使用状压 DP 来解决这道题目。我们在建树的时候，给每一个点加一个 $fin$ 值，如果当前结点是字符串 $i$ 的结尾，那么他的 $fin$ 值二进制下的第 $i$ 位为 $1$。我们在算 fail 指针的时候，假设当前点为 $u$，他的 fail 指针指向 $f$，则把 $fin_u$ 二进制或上 $fin_f$，这样就可以把为当前字符串后缀的串算上了。因为我们建立了 fail 指针，所以一个字符串结束时，会跳到合适的位置，这样就能考虑到重叠的情况。

然后我们设计 $dp[i][j][k]$ 表示当前用了 $i$ 位，处于 AC 自动机的 $j$ 号结点，用的字符串集合为 $k$，其中 $k$ 是一个二进制数。由于 AC 自动机可以方便地访问儿子，所以我们刷表。我们枚举下一个字符 $c$，假设 $v$ 为 $j$ 的字符为 $c$ 的儿子，则可以得到：

$$
dp[i+1][v][k|fin_v]=dp[i+1][v][k|fin_v]+dp[i][j][k]
$$

然后就做完了。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353;
struct Tree {
	int fl;
	int vs[26];
	int fin;
} AC[1005];
int ct=0;
int n,l;
int dp[105][105*20][1<<8];
void bld(string s, int idx) {
	int ln=s.size();
	int nw=0;
	for(int i=0; i<ln; i++) {
		int c=s[i]-'a';
		if(AC[nw].vs[c]==0) {
			AC[nw].vs[c]=++ct;
		}
		nw=AC[nw].vs[c];
	}
	AC[nw].fin|=(1<<idx);
}
void gtfl() {
	queue<int>Q;
	for(int i=0; i<26; i++) {
		if(AC[0].vs[i]!=0) {
			int child=AC[0].vs[i];
			AC[child].fl=0;
			Q.push(child);
		}
	}
	while(!Q.empty()) {
		int u=Q.front();
		Q.pop();
		for(int i=0; i<26; i++) {
			if(AC[u].vs[i]!=0) {
				int child=AC[u].vs[i];
				int f=AC[u].fl;
				while(f!=0&&AC[f].vs[i]==0)f=AC[f].fl;
				if(AC[f].vs[i]!=0)f=AC[f].vs[i];
				AC[child].fl=f;
				AC[child].fin|=AC[f].fin;
				Q.push(child);
			} else {
				AC[u].vs[i]=AC[AC[u].fl].vs[i];
			}
		}
	}
}
signed main() {
	std::ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>l;
	for(int i=0; i<n; i++) {
		string s;
		cin>>s;
		bld(s,i);
	}
	gtfl();
	memset(dp,0,sizeof(dp));
	dp[0][0][0]=1;
	for(int i=0; i<l; i++) {
		for(int j=0; j<=ct; j++) {
			for(int k=0; k<(1<<n); k++) {
				for(int c=0; c<26; c++) {
					int v=AC[j].vs[c];
					int nw=k|AC[v].fin;
					dp[i+1][v][nw]=(dp[i+1][v][nw]+dp[i][j][k])%mod;
				}
			}
		}
	}
	int ans=0;
	for(int j=0; j<=ct; ++j) ans=(ans+dp[l][j][(1<<n)-1])%mod;
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 14：题解：AT_abc419_f [ABC419F] All Included

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-08-25 16:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3a2l6yo0

AC 自动机模板。

首先想，如果我们知道那个串，是不是用 AC 自动机直接匹配就可以了？但现在我们不知道这个串，但可以沿用思路。

具体地，让我们在 AC 自动机让 DP，设 $f_{i,j,S}$ 表示我们目前在 $i$ 号节点，填了 $j$ 个字符，匹配了给定串的状态为 $S$（也就是状压一下目前匹配的情况）的方案数。

然后对于 AC 自动机上的某个节点，我们记录一下有几个串以它结尾，把这个信息也状压起来，也就是根到它的匹配情况。注意这里有个细节，详见代码。

那么我们就可以枚举下一步往哪走，然后让匹配状态或上节点状态即可，复杂度 $O(|AC|2^nVl)$，其中 $|AC|$ 表示 AC 自动机大小，$V$ 是字符集的大小，在这里视作 $26$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+7;
const int M=1e4+7;
const int Mod=998244353;
inline int ks(int a,int b)
{
	int res=1;
	while(b)
	{
		if(b&1)res=res*a%Mod;
		a=a*a%Mod;
		b>>=1;
	}
	return res;
} 
struct Node
{
	int son[26];
	int fail;
	int hs;
	Node()
	{
		memset(son,-1,sizeof(son));
		fail=0;
		hs=0;
	}
}tr[N];
int cnt;
inline void insert(char *s,int id)
{
	int p=0;
	int len=strlen(s);
	for(int i=0;i<len;i++)
	{
		int c=s[i]-'a';
		if(tr[p].son[c]==-1)
			tr[p].son[c]=++cnt;
		p=tr[p].son[c];
	}
	tr[p].hs|=(1<<id);
}
inline void build()
{
	queue<int>q;
	for(int c=0;c<26;c++)
	{
		int v=tr[0].son[c];
		if(v!=-1) tr[v].fail=0,q.push(v);
		else tr[0].son[c]=0;
	}
	while(!q.empty())
	{
		int u=q.front();
		q.pop();
		tr[u].hs|=tr[tr[u].fail].hs;//细节就是这里，在构建 AC 自动机时，fail 的意义是：根到 fail 是根到 u 的后缀。那么 fail 可匹配的 u 一定可以匹配，所以要或上，否则会 WA 得很惨。
		for(int c=0;c<26;c++)
		{
			int v=tr[u].son[c];
			if(v!=-1) tr[v].fail=tr[tr[u].fail].son[c],q.push(v);
			else tr[u].son[c]=tr[tr[u].fail].son[c];
		}
	}
}
int n,l;
int f[101][81][1<<8];
signed main()
{
	scanf("%lld %lld",&n,&l);
	for(int i=0;i<n;i++)
	{
		char s[35];
		scanf("%s",s);
		insert(s,i);
	}
	build();
	f[0][0][0]=1;
	for(int i=0;i<l;i++)
	{
		for(int x=0;x<=cnt;x++)
		{
			for(int S=0;S<(1<<n);S++)
			{
				for(int p=0;p<26;p++)
				{
					int v=tr[x].son[p];
					int T=(S|(tr[v].hs));
					(f[i+1][v][T]+=f[i][x][S])%=Mod;
				}
			}
		}
	}
	int ans=0; 
	for(int i=0;i<=cnt;i++) (ans+=f[l][i][(1<<n)-1])%=Mod;
	cout<<ans;
}
```

---

### 题解 15：题解：AT_abc419_f [ABC419F] All Included

- 作者：wzhm54nr（UID 1071328）
- 发布时间：2025-08-25 15:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fx4jtrq8

这是一道简单的 ACAM 上状压 DP 题目。

观察数据范围，我们不难想到设 $f_{i,j,k}$ 表示考虑到第 $i$ 位，对模式串的匹配情况位 $j$，当前位于自动机上节点 $k$。转移是容易的。我们考虑下一个字母 $c$，那么 $f_{i,j,k}$ 显然可以转移到 $f_{i+1,j|ed_{k'},k'}$，其中 $k'=nxt_{k,c}$，$ed_{i}$ 表示自动机上节点 $i$ 对于各模式串的包含情况。

有一个细节是 $ed$ 数组的处理，需要正确处理串与串之间包含的情况。一个重要结论：一个节点 trie 树上的祖先是它的前缀，fail 树上的祖先是它的后缀。某个串的子串一定是它某个前缀的后缀，所以我们让每个 $ed_{i}|=ed_{fail_{i}}$，这样在顺着 trie 树转移时就能够不重不漏地处理串与串之间的包含关系。当然，也可以直接过滤掉被其他串包含的串，但是这样代码很丑。

:::info[采用 fail 树上转移方式解决]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=15,M=105,K=85,mod=998244353;
char s[N];
int nxt[K][26],fail[K],cnt=0;
int ed[K];
void insert(char *str,int len,int id){
	int p=0;
	for(int i=0;i<len;i++){
		int c=str[i]-'a';
		if(!nxt[p][c])  nxt[p][c]=++cnt;
		p=nxt[p][c];
	}
	ed[p]=(1<<id-1);
}
void build(){
	queue<int> q;
	for(int i=0;i<26;i++)if(nxt[0][i]) q.push(nxt[0][i]);
	while(!q.empty()){
		int u=q.front(); q.pop();ed[u]|=ed[fail[u]];
		for(int i=0;i<26;i++){
			if(nxt[u][i]){
				fail[nxt[u][i]]=nxt[fail[u]][i];
				q.push(nxt[u][i]);
			}
			else  nxt[u][i]=nxt[fail[u]][i];
		}
	}
}
int n,l,f[M][1<<10][K];
signed main(){
	scanf("%d%d",&n,&l);
	for(int i=1;i<=n;i++){
		scanf("%s",s);
		insert(s,strlen(s),i);
	}
	build();
	f[0][0][0]=1;
	for(int i=0;i<l;i++){
		for(int j=0;j<=(1<<n);j++){
			for(int k=0;k<=cnt;k++){
				if(!f[i][j][k]) continue;
				for(int c=0;c<26;c++){
					int v=nxt[k][c];
					f[i+1][j|ed[v]][v]=(f[i+1][j|ed[v]][v]+f[i][j][k])%mod;
				}
			}
		}
	}
	int ans=0;
	for(int k=0;k<=cnt;k++)  ans=(ans+f[l][(1<<n)-1][k])%mod;
	printf("%d\n",ans);
	return 0;
}
```
:::

:::info[直接过滤子串（赛时代码）]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=15,M=105,K=85,mod=998244353;
char s[N][N];
int nxt[K][26],fail[K],cnt=0;
int ed[K];
void insert(char *str,int len,int id){
	int p=0;
	for(int i=0;i<len;i++){
		int c=str[i]-'a';
		if(!nxt[p][c])  nxt[p][c]=++cnt;
		p=nxt[p][c];
	}
	ed[p]=id;
}
void build(){
	queue<int> q;
	for(int i=0;i<26;i++)if(nxt[0][i]) q.push(nxt[0][i]);
	while(!q.empty()){
		int u=q.front(); q.pop();
		for(int i=0;i<26;i++){
			if(nxt[u][i]){
				fail[nxt[u][i]]=nxt[fail[u]][i];
				q.push(nxt[u][i]);
			}
			else  nxt[u][i]=nxt[fail[u]][i];
		}
	}
}
int n,l,f[M][1<<9][K];
string str[N];bool vis[N];
int tmp=0;
signed main(){
	// freopen("in.txt","r",stdin);
	// freopen("out.txt","w",stdout);
	scanf("%d%d",&n,&l);
	for(int i=1;i<=n;i++){
		scanf("%s",s[i]);
		str[i]=s[i];
	}
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)if(i!=j)
			if(str[i].find(str[j])!=string::npos)
				vis[j]=1;
	for(int i=1;i<=n;i++)if(!vis[i])  memcpy(s[++tmp],s[i],sizeof(s[i]));
	n=tmp;
	for(int i=1;i<=n;i++)insert(s[i],strlen(s[i]),i);
	build();
	f[0][0][0]=1;
	// cout<<nxt[3][0]<<" "<<nxt[3][2]<<endl;
	for(int i=0;i<l;i++){
		for(int j=0;j<(1<<n);j++){
			for(int k=0;k<=cnt;k++){
				if(!f[i][j][k]) continue;
				for(int c=0;c<26;c++){
					int v=nxt[k][c];
					// cout<<"now:"<<i<<" "<<j<<" "<<k<<" "<<f[i][j][k]<<endl;
					// cout<<"new:"<<i+1<<" "<<(j|(1<<ed[v]))<<" "<<v<<endl;
					if(ed[v])  f[i+1][j|(1<<ed[v]-1)][v]=(f[i+1][j|(1<<ed[v]-1)][v]+f[i][j][k])%mod;
					else  f[i+1][j][v]=(f[i+1][j][v]+f[i][j][k])%mod;
				}
			}
		}
	}
	// for(int i=0;i<l;i++)for(int j=0;j<(1<<n);j++)for(int k=0;k<=cnt;k++)
		// cout<<i<<" "<<j<<" "<<k<<":"<<f[i][j][k]<<"\n";
	int ans=0;
	for(int k=0;k<=cnt;k++)  ans=(ans+f[l][(1<<n)-1][k])%mod;
	printf("%d\n",ans);
	return 0;
}
```
:::

---

### 题解 16：题解：AT_abc419_f [ABC419F] All Included

- 作者：xAlec（UID 667558）
- 发布时间：2025-08-31 14:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x2v9oc96

### Solution

显然的 ACAM。

感觉很经典（什么。

但是需要状压 dp。

记 $f_{i,j,st}$ 表示考虑到了第 $i$ 位，在 ACAM 上 $j$ 节点，字符串选择状态 $st$ 的方案数，最后答案为 $\sum\limits_{i=0}^{siz}{f_{L,i,U}}$，其中 $siz$ 为 ACAM 大小，$U$ 为全集。

那么还需要再字符串末尾记以该节点结尾的总状态，同时在 $fail$ 链顶记总状态。

转移：$\forall k \in son_j,f_{i,k,st\mid val_k} \leftarrow f_{i,k,st\mid val_k} + f_{i,j,st}$。

```cpp
#include <bits/stdc++.h>
//#define FASTIO
#define int long long
#define son(rt,x) acam[rt].son[x]
#define fail(rt) acam[rt].fail
#define val(rt) acam[rt].val
using namespace std;
#ifdef FASTIO
	static int ostk[33];
	char buf[1 << 23], *p1, *p2;
	#define getchar() (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, 1 << 23, stdin), p1 == p2) ? EOF : *p1++)
	inline int read() {
		int res = 0, f = 1;
		char ch = getchar();
		while (!isdigit(ch))
			f = ch == '-' ? -1 : 1, ch = getchar();
		while (isdigit(ch))
			res = res * 10 + (ch ^ 48), ch = getchar();
		return res * f;
	}

	inline void write(int x) {
		int top = 0;
		if (x < 0)
			x = -x, putchar('-');
		do {
			ostk[top++] = x % 10;
			x /= 10;
		} while(x);
		while(top)
			putchar(ostk[--top] + '0');
	}

	inline void print(int x, char ch) {
		write(x), putchar(ch);
	}
#endif

constexpr int N = 110;
constexpr int M = (1 << 8) + 5;
constexpr int mod = 998244353;
int n, L, cnt;
string s;
int f[N][N][M];

struct ACAM {
	int fail;
	int son[26];
	int val;
} acam[N];

inline void ins(string str, int id) {
	int now = 0;
	for (int i = 0; i < (int)str.length(); i ++) {
		int chVal = str[i] - 'a';
		if (!son(now, chVal))
			son(now, chVal) = ++cnt;
		now = son(now, chVal);
	}
	val(now) |= (1 << id);
}

inline void get() {
	queue<int> q;
	for (int ch = 0; ch < 26; ch ++) {
		if (son(0, ch)) 	
			q.push(son(0, ch));
	}
	
	while (!q.empty()) {
		int now = q.front();
		q.pop();
		val(now) |= val(fail(now));
		for (int ch = 0; ch < 26; ch ++) {
			if (!son(now, ch)) 
				son(now, ch) = son(fail(now), ch);
			else {
				fail(son(now, ch)) = son(fail(now), ch);
				q.push(son(now, ch));
			}
		}
	}
}

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n >> L;
	for (int i = 0; i < n; i ++)
		cin >> s, ins(s, i);
	get();
	const int U = (1 << n) - 1;
	f[0][0][0] = 1;
	for (int i = 1; i <= L; i ++) {
		for (int now = 0; now <= cnt; now ++) {
			for (int st = 0; st <= U; st ++) {
				for (int ch = 0; ch < 26; ch ++) {
					int j = son(now, ch);
					f[i][j][st | val(j)] = (f[i][j][st | val(j)] + f[i - 1][now][st]) % mod;
				}
			}
		}
	}
	
//	for (int now = 0; now <= cnt; now ++)
//		cout << f[L][now][U] << ' ';
//	cout << '\n';
			
	int ans = 0;
	for (int now = 0; now <= cnt; now ++)
		ans = (ans + f[L][now][U]) % mod;
	cout << ans << '\n';
	return 0;
}

```

---

