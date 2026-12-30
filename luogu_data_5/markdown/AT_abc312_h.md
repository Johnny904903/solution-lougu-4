# AT_abc312_h [ABC312Ex] snukesnuke

- 难度：提高+/省选−（difficulty=5）
- 标签：哈希 hashing, KMP 算法, 均摊分析, 调和级数
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc312_h

## 题目描述

高桥君需要为编号为 $1,\ldots,N$ 的 $N$ 个人决定昵称。

第 $i$ 个人希望自己的昵称是 $S_i$。为了避免给多人取相同的昵称，高桥君按照以下步骤为 $N$ 个人决定昵称：

- 按照 $i=1,\ldots,N$ 的顺序，依次为第 $i$ 个人决定昵称：
  - 令变量 $k_i=1$。
  - 只要“将 $S_i$ 重复 $k_i$ 次得到的字符串”已经被某个人作为昵称使用，就将 $k_i$ 增加 $1$ 并继续判断。
  - 将“$S_i$ 重复 $k_i$ 次得到的字符串”作为第 $i$ 个人的昵称。

请你求出为 $N$ 个人决定昵称后得到的 $k_1,\ldots,k_N$。

## 输入格式

输入按以下格式从标准输入读入。

> $N$  
> $S_1$  
> $\vdots$  
> $S_N$

## 输出格式

请按照题目中的操作，为 $N$ 个人决定昵称后，按顺序用空格分隔输出 $k_1,\ldots,k_N$。

## 样例

### 样例输入 #1

```text
3
snuke
snuke
rng
```

### 样例输出 #1

```text
1 2 1
```

### 样例输入 #2

```text
4
aa
a
a
aaa
```

### 样例输出 #2

```text
1 1 3 2
```

### 样例输入 #3

```text
5
x
x
x
x
x
```

### 样例输出 #3

```text
1 2 3 4 5
```

## 提示

## 限制条件

- $N\geq 1$
- $S_i$ 仅由小写英文字母组成，且长度不少于 $1$
- 所有 $S_i$ 的长度之和不超过 $2\times 10^5$

## 样例解释 1

- 首先为第 $1$ 个人决定昵称。
  - 令 $k_1=1$。
  - $S_1$ 重复 $k_1$ 次得到的字符串 `snuke` 还没有被任何人使用，所以第 $1$ 个人的昵称为 `snuke`。
- 接着为第 $2$ 个人决定昵称。
  - 令 $k_2=1$。
  - $S_2$ 重复 $k_2$ 次得到的字符串 `snuke` 已经被第 $1$ 个人使用，所以将 $k_2$ 增加到 $2$。
  - $S_2$ 重复 $k_2$ 次得到的字符串 `snukesnuke` 还没有被任何人使用，所以第 $2$ 个人的昵称为 `snukesnuke`。
- 最后为第 $3$ 个人决定昵称。
  - 令 $k_3=1$。
  - $S_3$ 重复 $k_3$ 次得到的字符串 `rng` 还没有被任何人使用，所以第 $3$ 个人的昵称为 `rng`。

因此，$k_1,k_2,k_3$ 分别为 $1,2,1$。

## 样例解释 2

- 第 $1$ 个人的昵称为 `aa`。
- 第 $2$ 个人的昵称为 `a`。
- 第 $3$ 个人的昵称，`a`、`aa` 已经被其他人使用，所以为 `aaa`。
- 第 $4$ 个人的昵称，`aaa` 已经被其他人使用，所以为 `aaaaaa`。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：[ABC312Ex] snukesnuke 题解

- 作者：TerminaL_h（UID 598026）
- 发布时间：2023-08-01 09:42
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ft2mgz37

因为具有相同循环节的字符串可能在分别翻倍多次后变成一样的，所以首先，我们需计算出每个字符串的最小循环节和循环次数，把循环节相同的字符串归到一类处理。

> 字符串的最小循环节可用 kmp 算法求得：若 $S$ 的前缀数组最后一项 $ne_{\lvert S\rvert}\ne 0$ 且 $(n-ne_{\lvert S\rvert})\mid n$ ，则最小循环节长度为 $n-ne_{\lvert S\rvert}$，否则为 $n$。

接下来，我们即可逐个计算 $k_i$：当遍历到第 $i$ 个字符串时，若第 $i$ 个字符串循环了 $sk_i$ 次自己的最小循环节，那么我们在*记录了这个循环节的每个循环次数是否出现过*的 map / set 中查询 $sk_i,2sk_i,3sk_i,4sk_i\cdots$，若 $xsk_i$ 为其中第一个没有在 map / set 中出现的数，则 $x$ 就是第 $i$ 个字符串的答案 $k_i$。

但是直接这样枚举显然会被卡飞，我们需要一些优化方法：虽然某个循环节出现过的循环次数不是连续的，但同一个 $sk_i$ 每次的查询是连续的（$1$ 倍，$2$ 倍，$3$ 倍 $\cdots$），于是我们可以记录每个循环节每个 $sk_i$ 的查询进行到了几倍，这样每次查询的倍数都是递增的，时间复杂度降为了 $O\left(\sum\limits_{i=1}^{n}\frac{n}{i}\right)=O(n\log n)$。

总时间复杂度 $O(\lvert S \rvert + n\log n)$。

```cpp
#include <iostream>
#include <unordered_map>
#include <unordered_set>

#define size(x) s[x].size()

using namespace std;

const int N = 2e5 + 10;

int n;
string s[N], cir[N];            // 原字符串，循环节
int ne[N], len[N], sk[N];       // kmp 前缀数组，循环节长度，循环次数
unordered_map<string, int> id;  // 循环节字符串映射到 mex 下标
int idx;                        // 不同的循环节个数
unordered_set<int> mex[N];      // 已出现过的循环节循环次数
unordered_map<int, int> jmp[N]; // 某个循环节每次跳某步当前已经枚举到的倍数

inline void speedup()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
}

inline void kmp(int x)
{
    for (int i = 1, j = 0; i < size(x); i++)
    {
        while (j && s[x][i] != s[x][j])
            j = ne[j - 1];
        if (s[x][i] == s[x][j])
            j++;
        ne[i] = j;
    }
    len[x] = size(x) % (size(x) - ne[size(x) - 1]) == 0 ? size(x) - ne[size(x) - 1] : size(x);
    sk[x] = size(x) / len[x];
    cir[x] = s[x].substr(0, len[x]);
}

inline void init()
{
    for (int i = 1; i <= n; i++)
        kmp(i);
    for (int i = 1; i <= n; i++)
        if (!id[cir[i]])
            id[cir[i]] = ++idx;
}

int main()
{
    speedup();
    cin >> n;
    for (int i = 1; i <= n; i++)
        cin >> s[i];
    init();
    for (int i = 1; i <= n; i++)
    {
        int tmp = id[cir[i]];
        while (mex[tmp].count(++jmp[tmp][sk[i]] * sk[i]))
            ;
        cout << jmp[tmp][sk[i]] << "\n";
        mex[tmp].insert(jmp[tmp][sk[i]] * sk[i]);
    }
    return 0;
}
```

---

### 题解 2：题解：AT_abc312_h [ABC312Ex] snukesnuke

- 作者：swordofsky（UID 1069890）
- 发布时间：2026-09-23 20:25
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/vwsl9ply

## 本写法在线且不用 kmp

#### 搜索优化 + 哈希

首先我们先找到每个字符串的最小循环节，这样只有同一循环节的字符串才有可能被重复。找最小循环节直接调和级数哈希找最小前缀长度，注意长度必须被总长整除。每个循环节用 map 离散化。

其次我们有暴力写法：对于每个字符串，记录 $p$ 为最小循环节在此内重复的次数，每次将重复系数 $k=k+p$，判断另一个 map 里有没有一个跟此串重复过后相同的串，用最小循环节和 $p$ 判断，有则继续跳。

显然这是很暴力的，考虑到若两个串的最小循环节和 $p$ 都一样（也就是重复前字符串一样），重复系数可以从上一个重复系数开始搜索，此时仅需再来一个 map 即可。

:::info[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll unsigned long long
const int N=2e5+5,B=131;
ll n,a[N],hs[N],pw[N],cnt;
struct P{
    ll a[N];
    bool operator<(const P &b)const{
        return a[1]<b.a[1];
    }
};
unordered_map<string,ll>dfn;
unordered_map<ll,ll>nxt[N];
map<ll,map<ll,ll>>mp;
string s,t;
ll geths(ll l,ll r){
    return hs[r]-hs[l-1]*pw[r-l+1];
}
ll fd(ll x,ll k){
    if(!mp[dfn[t]][x]) return x;
    return fd(x+k,k);
}
int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    pw[0]=1;
    for(int i=1;i<N;i++){
        pw[i]=pw[i-1]*B;
    }
    for(int i=1;i<=n;i++){
        cin>>s;
        for(int j=1;j<=s.size();j++){
            hs[j]=hs[j-1]*B+s[j-1];
        }
        t="";
        for(int j=1;j<=s.size();j++){
            t+=s[j-1];
            if(s.size()%j) continue;
            bool f=1;
            for(int k=j+j;k<=s.size();k+=j){
                if(geths(1,j)!=geths(k-j+1,k)){
                    f=0;
                    break;
                }
            }
            if(f){
                break;
            }
        }
        if(!dfn.count(t)) dfn[t]=++cnt;
        ll p=s.size()/t.size();
        a[i]=nxt[dfn[t]][p]=fd(nxt[dfn[t]][p]+p,p);
        mp[dfn[t]][a[i]]=1;
        cout<<a[i]/p<<' ';
    }
    return 0;
}
```
:::

---

### 题解 3：题解：AT_abc312_h [ABC312Ex] snukesnuke

- 作者：Wxb2010（UID 1415227）
- 发布时间：2026-01-04 09:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3r8w5wxg

# 前言

前置知识：[kmp](https://www.luogu.com.cn/problem/P3375)，调和级数。

有关结论：一个字符串的最小正周期 $T$ 为其长度 $len$ 减去其最长 border 长度 $fail_{len}(nxt_{len})$。

# 分析

首先可以发现，如果有两个串分别形如 $AA,AAA$（$A$ 代表一个字符串），那么会互相影响，这启示我们通过循环节考虑。

假设当前的串长度为 $len$，利用 kmp 算法求得其最小正周期为 $T$，若有 $T|len$，则该串循环节长度即为 $T$，否则为 $len$。

下面改令 $T$ 表示其循环节长度。

再有一个观察：如果两个串的循环节不同，那么两个串之间一定互不影响。

那么可以利用 map、哈希等方式给每种循环节分配一个编号，编号相同的之间才会有影响。记当前的编号为 $id$。

于是问题可以转化为如下形式：

给定若干个正整数集合，每次指定一个集合 $S_{id}$，并给出一个正整数 $K=\frac{len}{T}\le len$，求解最小的、不在该集合中的、是 $K$ 的倍数的数，并插入集合。

由于各个集合之间相互独立，不妨只考虑一个。

如果我们每次都从小到大枚举倍数，那么每次给出 $K=1$，查询次数就会卡至 $O(n^2)$，

如果用 set 维护连续段，那 $K=2$ 也可以直接卡掉。

发现被卡的原因是浪费了很多时间在枚举已知不行的数上，考虑避免这一部分浪费。

考虑对于同一个 $K$，若当下 $xK$ 已经出现在集合中，那么以后枚举这个 $x$ 将无效。

也就是说，对于相同的 $K$，答案具有单调性。

那么可以采取最暴力的方式：暴力记录每一个 $K$ 当前的答案。（由于有若干个不同的集合，所以内层要开哈希表，未出现的不维护）

同时还有一个结论：一个集合中的 $maxn\le \sum K$（此处 $\sum K$ 为与该集合有关的 $K$）。

:::info[简证]
考虑归纳证明。每次查询一个 $K$ 导致 $maxn$ 增长时，新的 $\max\le maxn+K$。
:::

那么，对于一个集合中的总查询次数，应为 $O(\sum_{i=1}^{n}\frac{maxn}{i})$，即为 $O((\sum K)\ln{n})$。

则全局查询次数为 $O((\sum K)\ln{n})$。

记 $A=\sum len\ge \sum K$，则根据使用的 STL 不同，有复杂度为 $O(A\log{n})$ 与 $O(A\log^2{n})$ 的做法。

# 实现

:::info[code]
```cpp
#include<bits/stdc++.h>
#include<bits/extc++.h>
using namespace std;
#define N 200005
#define ull unsigned long long

int n,len,fail[N],K,cnt,now;
__gnu_pbds::cc_hash_table<ull,int>mp;
__gnu_pbds::cc_hash_table<int,int>nxt[N];
set<int>st[N];
char s[N];

void kmp(){
    fail[0]=-1;
    for(int i=0,j=-1;i<len;){
        if(j==-1||s[i]==s[j]) fail[++i]=++j;
        else j=fail[j];
    }
}

void insert(){
    scanf(" %s",s),len=strlen(s),kmp();
    if(len%(len-fail[len])==0) K=len-fail[len];//找最小周期
    else K=len;
    ull hsh=0;
    for(int i=0;i<K;i++) hsh=hsh*29+s[i]-'a'+1;
    if(!mp[hsh]) mp[hsh]=++cnt;//分配编号
    now=mp[hsh],K=len/K;//自带倍数 
    int &pl=nxt[now][K];//暴力记录即可
    for(++pl;;++pl){
        if(st[now].find(K*pl)!=st[now].end()) continue;
        printf("%d ",pl),st[now].insert(K*pl);break;
    }
}

int main(){
    scanf("%d",&n);
    for(int i=1;i<=n;i++) insert();
    return 0;
}
```

:::

---

### 题解 4：[ABC312Ex] snukesnuke

- 作者：Genius_Star（UID 979266）
- 发布时间：2025-04-18 10:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ec2xp7wj

[**或许更好的阅读体验。**](https://www.cnblogs.com/rgw2010/p/18825266)

### 思路：

考虑求出每个字符串 $s_i$ 的严格最小正周期 $t_i$，那么若 $t_i \ne t_j$，则 $s_i$ 与 $s_j$ 无论叠加多少次都绝对不可能相等。

故我们只需要考虑 $t_i$ 相同的那些字符串。

设 $|t_i| = len$，对于最小正周期为 $t_i$ 的字符串，不难发现只需要用到这些字符串的长度，且由于这些长度都是 $len$ 的倍数，先考虑除以 $len$ 减小值域。

那么现在问题变为，支持集合动态加一个数，查询一个数最小的倍数使得不在集合中。

考虑动态对于每个长度 $x$，维护 $ans_x$ 表示最小的 $k$ 使得，$kx \notin S$；初始 $ans_x = 1$，然后考虑加入一个数 $n$ 后，只会对满足 $x \mid n$ 的 $ans_x$ 造成影响，暴力去更新即可。

由于 $\sum |s_i| \le 2 \times 10^5$，复杂度均摊下来是对的。

[**link**](https://atcoder.jp/contests/abc312/submissions/64960674)

### 完整代码：

```cpp
 #include<bits/stdc++.h>
#define lowbit(x) x & (-x)
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define add(x, y) ((x + y >= mod) ? (x + y - mod) : (x + y))
#define dec(x, y) ((x - y < 0) ? (x - y + mod) : (x - y))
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
const int N = 2e5 + 10;
const int base = 127, mod = 1e9 + 7;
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
int n, m, t, now, cnt;
char s[N];
int poww[N], len[N], ans[N], h[N], a[N];
vector<pair<int, int>> V[N];
unordered_map<int, int> mp;
stack<int> T;
bool vis[N];
inline int get(int l, int r){
	return dec(a[r], 1ll * a[l - 1] * poww[r - l + 1] % mod);
}
inline void getn(int x, int v){
	if(x * h[x] != v)
	  return ;
	T.push(x);
	while(vis[x * h[x]])
	  ++h[x];
}
bool End;
int main(){
	poww[0] = 1;
	for(int i = 1; i < N; ++i){
		poww[i] = 1ll * base * poww[i - 1] % mod;
		h[i] = 1;
	}
	n = read();
	for(int id = 1; id <= n; ++id){
		scanf("%s", s + 1);
		m = strlen(s + 1);
		for(int i = 1; i <= m; ++i)
		  a[i] = add(s[i], 1ll * a[i - 1] * base % mod);
		for(int i = 1; i <= m; ++i){
			if(m % i == 0 && get(1, m - i) == get(i + 1, m)){
				t = i;
				now = a[i];
				break;
			}
		}
		if(!mp.count(now))
		  mp[now] = ++cnt;
		now = mp[now];
		V[now].push_back({m / t, id});
	}
	for(int now = 1; now <= cnt; ++now){
		stack<int> A;
		for(auto t : V[now]){
			ans[t.se] = h[t.fi];
			int x = h[t.fi] * t.fi;
			A.push(x), vis[x] = 1;
			for(int i = 1; i * i <= x; ++i){
				if(x % i == 0){
					getn(i, x);
					if(i * i != x)
					  getn(x / i, x);
				} 
			}
		}
		while(!A.empty()){
			int x = A.top();
			A.pop();
			vis[x] = 0;
		}
		while(!T.empty()){
			int x = T.top();
			T.pop();
			h[x] = 1;
		}
	}
	for(int i = 1; i <= n; ++i){
		write(ans[i]);
		putchar(' ');
	}
	cerr << '\n' << abs(&Begin - &End) / 1048576 << "MB";
	return 0;
}
```

---

### 题解 5：题解：AT_abc312_h [ABC312Ex] snukesnuke

- 作者：liangbowen（UID 367488）
- 发布时间：2024-08-26 13:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gaaj8tkt

[blog](https://www.cnblogs.com/liangbowen/p/18380822)。这玩意有空心橙？？？？写篇题解祭一下速杀 *2400（

---

什么时候，两个串可能会冲突？答案是他们有公共最小循环节。于是[用 KMP 求出每个串的最小循环节](https://www.cnblogs.com/liangbowen/p/18381006)。

存在一个暴力：将所有最小循环节相同的串放到一起 query，对于一个循环节长度为 $r$ 的串，遍历 $r,2r,3r,\cdots,x\cdot r$ 直到 $x\cdot r$ 没有被使用过，答案即为 $x$。这样显然是平方的。

考虑**对原串完全相同的串记忆化**。即：若有 $S_1=S_2$ 且 $S_1$ 的答案为 $x$，处理 $S_2$ 时直接从 $(x+1)$ 开始枚举。

---

正确性显然，复杂度呢？下文记 $S=\sum|s_i|$。

注意到原问题维护了 $O(n)$ 个集合，显然它弱于 $1$ 个集合的问题：

> Problem：维护集合，每次 find 最小的、不在集合内的、能够整除 $r$ 的数，并把它 insert 进集合。

一个潜在条件是 $\sum r\le S$。并且容易证明，集合最大数不会超过 $\sum r$。

对相同的 $r$ 记忆化后，一个 $r$ 最多只会遍历 $O(\dfrac Sr)$ 次，于是总复杂度 $O(\sum\limits_{r=1}^S \dfrac Sr)=O(S\log S)$。

[code](https://atcoder.jp/contests/abc312/submissions/57145979)，时间复杂度 $O(S\log^2S)$。另一篇题解使用了 hash-table 做到了 $O(S\log S)$。

---

### 题解 6：ABC312

- 作者：vector_returning（UID 507348）
- 发布时间：2023-07-29 22:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7zlmytab

纪念第一次赛时过 Ex && 做出 atc 2400+ 题目，虽然是个大水题。  
- 做法 $1$  
考虑暴力枚举 $k$，暴力判定。  
显然会寄掉。 

- 做法 $2$  
   显然同一个字符串出现两次，第二次的答案一定大于第一次。  
   其实一个字符串，只会对所有的循环节产生影响，而它本身的循环节种类显然是 $O(\sqrt{n})$ 量级的，可以参考因数数量，设本字符串长度为 $len$，那么最终造成的时间消耗是 $O(len \sqrt{len})$ 级别的。  
   复杂度瓶颈在于同一个字符串出现多次。  
   所以可以对字符串进行记忆化，对输入的字符串存储答案字符串，对最终形成的字符串（答案字符串）进行存在性标记。  
   但朴素实现复杂度不变，主要瓶颈在于存储最终的答案字符串。  
- 做法 $3$  
   考虑字典树，此时我们对于答案字符串的记忆化，不再直接存储字符串，转而使用字典树，而记忆方式则是同时记录 $k$ 和答案字符串对应的字典树坐标。  
   这样构造当前答案的时候，可以直接从原记录的字典树对应位置继续构造，而不用从头开始。  
   	复杂度 $O(len \sqrt{len})$。  
    [AC code](https://atcoder.jp/contests/abc312/submissions/44070102)  
    另外由于循环节数量实际上一般远远少于根号，所以运行时间应该是接近 log 的。

---

