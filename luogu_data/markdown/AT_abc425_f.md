# AT_abc425_f [ABC425F] Inserting Process

- 难度：提高+/省选−（difficulty=4）
- 标签：状压 DP
- 提供者：洛谷
- 时间限制：2500 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc425_f

## 题目描述

给定一个长度为 $N$ 的，仅包含小写英文字母的字符串 $T$。
你现在有一个初始为空的字符串 $s$，以及一个初始为空的序列。你需要进行如下操作 $N$ 次：
- 在 $s$ 的任意位置（包括开头与末尾）插入一个任意字符，并将新的 $s$ 添加到你的序列末尾。

你需要保证最后得到的 $s$ 恰好为 $T$。问最终你可以得到多少种不同的序列。答案对 $998244353$ 取模。

称两个序列相同，当且仅当它们长度相同且所有对应位置的元素相同。

## 输入格式

第一行共含一个正整数 $N$。

第二行共含一个字符串 $T$。

## 输出格式

输出一行一个非负整数，表示答案对 $998244353$ 取模的结果。

## 样例

### 样例输入 #1

```text
3
aab
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
7
atcoder
```

### 样例输出 #2

```text
5040
```

### 样例输入 #3

```text
22
atcoderbeginnercontest
```

### 样例输出 #3

```text
115732070
```

## 提示

保证正整数 $1\le N\le 22$，且 $T$ 为仅含小写英文字母的字符串。

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：_Acheron_（UID 984018）
- 发布时间：2025-09-28 17:36
- 点赞：22
- 原文链接：https://www.luogu.com.cn/article/9bo59xd5

## 前言

明明有并不算很困难的套路 $O(n^3)$ 做法，为什么出成了 $O(n2^n)$？

本篇题解讲解 $O(n^3)$ 做法。

## 思路

记读入的字符串为 $a$。

考虑什么情况下删除不同位置的字符，得到的字符串一样？不难发现，如果两个字符相同，并且其在一个连续段内，那么得到的字符串相同。

换句话说，如果删除字符 $i$ 和字符 $j(i<j)$ 得到的字符串相同，那么 $[i,j]$ 内的所有字符都相同。

所以为了不算重，我们强制钦定，每次删除的字符和前一个字符都不一样，求有多少种删除方式。

相当于给每个字符赋一个删除时间 $t_i$，那么限制相当于对于每个 $i$，在 $i$ 前的最后面的满足 $t_j>t_i$ 的位置 $j$，要求 $a_j\ne a_i$。

考虑使用区间 dp。令 $f_{i,j}$ 表示确定了 $[i,j]$ 内的相对大小，且强制钦定 $[i,j]$ 内的所有位置的删除时间都比 $i-1$ 小的方案数。答案即为 $f_{1,n}$。

转移时，枚举区间 $[i,j]$ 最后一个被删除的位置 $k$。因为 $t_{i-1}>t_k$，而 $[i,k-1]$ 内的位置的 $t$ 都更小，那么需要满足 $a_{i-1}\ne a_k$。然后可以发现 $[i,k-1]$ 和 $[k+1,j]$ 内部已经独立了，两边不会相互影响，所以只需要考虑两个区间内的相对顺序即可。

所以有 $f_{i,j}\gets f_{i,k-1}\times f_{k+1,j}\times \dbinom{j-i}{k-i}$。

于是就做完了。

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=25;
const int mod=998244353;
int n,f[N][N],C[N][N];
char a[N];
int main(){
	scanf("%d%s",&n,a+1);
	for(int i=0;i<=n;i++){
		C[i][0]=1;
		for(int j=1;j<=i;j++) C[i][j]=(C[i-1][j]+C[i-1][j-1])%mod;
	}
	for(int i=1;i<=n+1;i++) f[i][i-1]=1;
	for(int len=1;len<=n;len++){
		for(int i=1;i<=n-len+1;i++){
			int j=i+len-1;
			for(int k=i;k<=j;k++){
				if(a[i-1]==a[k]) continue;
				f[i][j]=(f[i][j]+1ll*f[i][k-1]*f[k+1][j]%mod*C[j-i][k-i]%mod)%mod;
			}
		}
	}
	printf("%d",f[1][n]);
	return 0;
}
```

---

### 题解 2：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：Debug618（UID 558147）
- 发布时间：2025-09-28 17:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ycn5wzz9

## 思路

注意到 $N \le 22$，于是考虑状压。设状态第 $i$ 位为 $0$ 代表这个字符还没有添加，$1$ 则代表已经添加。那么显然，如果某一状态第 $i$ 位是 $1$，即这一位已添加，可以由这一位不添加转移而来，方案数叠加。

但是这时会有一个问题，当 $T$ 串出现相同字符时可能会导致添加在**不同的位置**但是**结果相同**，这时会重复计算。仔细想一想会发现，这种情况只会在添加的相邻字符相同时发生，不管加在哪都一样，于是可以随便挑一个方案转移，其他的不管。

例如对于 `abb` 这几个字符，在 `ab` 之间插入 `b` 和在 `ab` 后插入 `b` 的结果是一样的。

最后输出把所有字符都加上去的方案数，即 $dp_{2^N-1}$ 即可。

## Code

```cpp
#include <bits/stdc++.h>
using namespace std; 

const int MOD = 998244353; 

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 
	
	int n; 
	string s; 
	cin >> n >> s; 
	vector<int> dp((1 << n) + 5); 
	dp[0] = 1; 
	for (int i = 1; i < 1 << n; i++) {
		char last = ' '; // 记录上一个添加的字符
		for (int j = 0; j < n; j++) if (i >> j & 1) {
			if (s[j] != last) { // 这里选择对于相邻相同字符的第一个进行转移，当然你也可以选最后一个，不嫌麻烦也可以选中间某一个
				last = s[j]; 
				(dp[i] += dp[i ^ 1 << j]) %= MOD; 
			}
		}
	}
	cout << dp[(1 << n) - 1]; 
	return 0; 
}

```

代码十分简洁，可惜赛时被 E 带偏想到排列组合了，即使看到数据这么小也没往状压上面想 555

---

### 题解 3：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：qfy123（UID 817365）
- 发布时间：2025-09-28 09:26
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ey1yakgx

# Solution
简单状压 dp。

发现在其中一个状态下，对于一个字母而言，只可能有出现或者不出现两种情况，于是压成二进制，那么最终状态 $U$ 就可以表示成二进制 $n$ 位全为 $1$ 的数。比如：样例 $1$ 中 $101_{(2)}$ 和 $110_{(2)}$ 均表示 `ab` 这个字符串；$U = 111_{(2)}$。

很容易写出如下的转移方程：$dp_S \gets \sum_{x \in S} dp_{S \setminus \{x\}}$，初始值 $dp_{\emptyset} = 1$。但直接这么转移会算重。还是上面的例子，不同的状态可能会构成相同的子串。

于是我们要往转移里加入一些限制。发现我们每次都是通过去掉一个字符找到上一个状态。假设我们这一次去掉的字符和上一个去掉的字符相同，就说明这两次所找的上一个状态构成的字串相同。这种情况下只算第一次即可。

加上这个限制之后，答案即为 $dp_{U}$。
# Code
```cpp
const int mod = 998244353;
const int N = 1 << 22;
int n, dp[N];
inline void solve(){
	n = R();
	string s = Rs();
	int st = (1 << n) - 1;
	dp[0] = 1;
	rep(i, 0, st){
		char pre = '$';
		rep(j, 0, n - 1) if(i >> j & 1){
			if(pre != s[j]) dp[i] = (dp[i] + dp[i ^ (1 << j)]) % mod;
			pre = s[j];
		}
	}
	out(dp[st], '\n');
}
```

---

### 题解 4：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：AnotherDream（UID 1208546）
- 发布时间：2025-10-01 08:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lo2sqhvl

## 题意简述
有一个字符串 $s$，问你从一个空串开始，每次在任意位置添加一个字符到达 $s$ 的方案数有多少。
## 思路
因为 $N$ 很小，所以可以直接状压。

初始的空串状态显然是 $1$。  
对于每个子串，枚举被删掉的字符然后直接从上一个状态转移就行了。

但是有一个细节，就是如果说删掉不同字符之后剩下的字符串相同，那么只能进行一次转移。  
直接暴力判断显然是不行的。  
我们可以记录它的上一个字符，如果说这个字符和上一个字符一样，那么删掉之后它们还是一样的。
## 代码
``` cpp
#include <bits/stdc++.h>
using namespace std;
#define fir first
#define sec second
#define debug cerr<<"The code runs successfully.\n";
#define endl '\n'
#define TRACE 1
#define tcout TRACE && cout
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
#define int long long
const int P = 998244353; 
const int Base = 33331;
#ifdef int
const int INF = 0x3f3f3f3f3f3f3f3f;
#else
const int INF = 0x3f3f3f3f;
#endif
const int N = 1 << 23, M = 1e6 + 10;
string s;
int n;
int dp[N];
signed main() {
	fst;
	cin>>n>>s;
	dp[0]=1;//初始状态
	for(int i=1;i<(1<<n);i++) {
		char lst=' ';//这里记录上一个字符
		for(int j=0;j<n;j++) {
			if(i>>j&1) {
				if(lst==s[j]) continue;//删掉之后相同
				lst=s[j];
				dp[i]+=dp[i^(1<<j)];//状态转移
				dp[i]%=P;
			}
		}
	}
	cout<<dp[(1<<n)-1]<<endl;
	return 0;
}

```

---

### 题解 5：[ABC425F] Inserting Process 题解

- 作者：xvl_（UID 760266）
- 发布时间：2025-09-29 16:22
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9e5x6p49

[题目传送门](https://www.luogu.com.cn/problem/AT_abc425_f)

一道记忆化搜索题。

对于一个长度为 $n$ 的字符串，它的答案肯定是由所有它的**不重复**的长度为 $n-1$ 的字符串转移过来的。因此可以直接记忆化搜索，子序列的个数也就是状态个数是 $2^N$ 的。

记忆化搜索时如果记录字符串的话复杂度会变成 $O(2^n\times n^2)$ 的，又由于状态都是 $s$ 的子序列，因此可以直接用一个 $0\le x< 2^N$ 的整数表示某一位有没有选，转移成另一个状态时直接将某一位变成 $0$ 即可，此时复杂度为 $O(2^n\times n)$。

需要注意记忆化搜索转移状态时的去重。

```cpp
#include <bits/stdc++.h>

const long long IMX = 1ll << 30;
const long long LMX = 1ll << 60;

const long long MOD1 = 998244353;
const long long MOD2 = 1000000007;
const long long MOD3 = 1000000009;

using ll = long long;
using i128 = __int128;
using ld = long double;
using f128 = __float128;

namespace xvl_ {
    #define SP(n, x) std :: setprecision(n) << std :: fixed << x
    #define DEBUG(x) std :: cerr << #x << " = " << x << '\n'
    #define fst first
    #define snd second
    template <typename T> T Max(T a, T b) { return a > b ? a : b; } template <typename T, typename... Args> T Max(T a, Args... args) { return a > Max(args...) ? a : Max(args...); }
    template <typename T> T Min(T a, T b) { return a < b ? a : b; } template <typename T, typename... Args> T Min(T a, Args... args) { return a < Min(args...) ? a : Min(args...); }
}
using namespace std;
using namespace xvl_;
const int N = 23, MOD = MOD1;
ll n, ans;
string s;
unordered_map <ll, ll> mp;
ll solve(ll x) {
    if (!x) return 1;
    if (mp[x]) return mp[x];
    ll res = 0;
    for (int i = n - 1, lst = -1; i >= 0; i--) {
        if ((x >> i) & 1) {
            if (lst == -1 or s[n - i - 1] != s[lst]) res = (res + solve(x - (1ll << i))) % MOD;
            lst = n - i - 1;
        }
    }
    return mp[x] = res;
}
int main() {
    // freopen("InName.in", "r", stdin);
    // freopen("OutName.out", "w", stdout);
    ios :: sync_with_stdio(0);
    cin.tie(nullptr);
    cin >> n >> s;
    ans = solve((1 << n) - 1);
    cout << ans;
    return 0;
}
```

---

### 题解 6：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：aCssen（UID 534296）
- 发布时间：2025-09-28 17:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r97e94r9

### Solution

问题实际上就是要确定一个子序列序列，每次在原先的子序列上加上一个数，求这些子序列代表的串展示出来是不同的方案数。

如果所有子序列代表的串都不同，也就是没有相同字符，那么容易得到答案是 $n!$（第一次是从 $n$ 个数里选，第二次是从剩下的 $n-1$ 个数里选，以此类推）

现在出现相同的问题就是会重复计数，数据范围提示状压 dp，设 $f_S$ 表示选到了 $S$ 的方案数，转移是枚举一个数去掉，问题就在于两个可以转移的集合表出了相同的性质，也就是它们代表了同一个串，那么同一个串的状态只转移一次就是对的，因为实际问题就是 $S$ 表出的串对应的问题答案，它们对应同一个串，自然有着相同的答案。每步都如此操作，每步都不会出现算重的情况。

直接钦定每个串对应的最小集合才计算是错误的，比如一串 a 而现在要算 $\{3,4,5\}$，任意一个可能更新它的集合都不是最小的。

可以精细实现，以下代码复杂度是 $\mathcal{O}(2^n n\log n)$。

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
#include<atcoder/all>
using namespace atcoder;
using mint=modint998244353;
mint f[1<<22];
int id[1<<22],B=13331,MOD=19260817;
ll Hash[1<<22];
char c[22];
void Yorushika(){
	int n=read(),cnt=0;
	for(int i=0;i<n;i++) c[i]=getchar();
	for(int S=1;S<1<<n;S++)
		for(int j=0;j<n;j++) if(S&(1<<j)) Hash[S]=(1ll*Hash[S]*B+c[j])%MOD;
	f[0]=1;
	for(int S=1;S<1<<n;S++){
		vector<int>T;
		for(int i=0;i<n;i++) if(S&(1<<i))
			T.push_back(S^(1<<i));
		sort(T.begin(),T.end(),[](int A,int B){return Hash[A]<Hash[B];});
		for(int i=0;i<T.size();i++)
			if(!i||(i&&Hash[T[i]]!=Hash[T[i-1]])) f[S]+=f[T[i]];
	}
	printf("%d",f[(1<<n)-1]);
}
int main(){
	int Tc=1;
	while(Tc--) Yorushika();
	return 0;
}
```

---

### 题解 7：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：Exscallop64_（UID 732034）
- 发布时间：2025-09-28 13:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/yk7rlyu8

## 题目简述

给定一个长度为 $n$ 的字符串 $s$，求有多少长度为 $n + 1$ 的字符串序列 $t_0,t_1,\dots,t_n$ 满足：

+ $t_0$ 为空串。
+ 对于任意的 $i=1,2,\dots,n$，$t_i$ 是在 $t_{i-1}$ 任意位置插入一个字符得到的。
+ $t_n = s$。

答案取模 $998244353$。

## 思路

注意到 $n \le 22$，启示我们可以有 $2^n$ 的复杂度，即状压 DP。

考虑从插入字符改为不断地在 $s$ 中删除字符使其最后变为空串，令 $dp_{S}$ 表示当前所有还有字符的位置集合为 $S$ 时的答案，则枚举 $i \in S$，$dp_{S} \to dp_{S \setminus \{i\}}$，用状压表示集合即可。

但是，手玩一下样例，发现 `aab` 先删除第一个 `a` 和先删除第二个 `a` 其实本质相同，也就是说，对于两个相邻的且相同的字符而言，先删前面的和先删后面的一样，所以用上述的 DP 会重复计数。

这时我们不妨强制规定删除顺序，对于两个相邻的且相同的字符，我们强制要求先删除前面的，如此即可避免重复计数。

时间复杂度的话，枚举状态 $O(2^n)$，转移 $O(n)$，共计 $O(n2^n)$。

```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;
using pii = pair<int, int>;

const int MAXN = 22, MOD = 998244353;

int n, dp[1 << MAXN];
string s;

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> s;
  dp[(1 << n) - 1] = 1;
  for(int state = (1 << n) - 1; state >= 0; state--){
    for(int i = 0, last = -1; i < n; i++){
      if(state >> i & 1){
        if(last == -1 || s[i] != s[last]) (dp[state ^ (1 << i)] += dp[state]) %= MOD;
        last = i;
      }
    }
  }
  cout << dp[0];
  return 0;
}
``````

---

### 题解 8：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：jackzhangcn2013（UID 1059739）
- 发布时间：2025-10-01 15:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/iywdpfb7

# 解法

考虑状压 DP。

首先，如果一个一个添字符是很难做的，那我们可以反着来，考虑一个一个删字符。

设 $f_{S}$ 表示已经删除了的字符集合为 $S$，总共有多少种可能的删除方法。

对于每个 $f_{S}$，很明显他能对所有比 $S$ 多删了一个字符的 $f_{T}$ 造成贡献，可以 $O(n)$ 枚举，所以总时间复杂度为 $O(n2^n)$。

但你以为这样就结束了吗？不，如果你尝试运行样例，你就会发现答案比正确答案多了一点。

为什么呢？我们可以发现，有些删除字符的操作序列看起来是一样的。比如有字符串 `aabb`，先删第 $1$ 位和先删第 $2$ 位是一样的。为了解决这种情况，我们规定如果当前字符串有多个字符相同，那么就必须从最左边开始删，这样问题就解决了。

# 代码

```cpp
#include <bits/stdc++.h>
#define int long long
const int N = 25;
const int Mod = 998244353;
using namespace std;
int n;
string t;
int f[1 << N];
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout.tie(nullptr);
    cin >> n >> t;
    f[0] = 1;
    for (int S = 0; S < 1 << n; S++)
    {
        int pre = -1;
        for (int i = 0; i < n; i++)
        {
            if (S & (1 << i))
            {
                continue;
            }
            if (pre == -1 || t[i] != t[pre])
            {
                int T = S | (1 << i);
                f[T] += f[S];
                f[T] %= Mod;
            }
            pre = i;
        }
    }
    cout << f[(1 << n) - 1];
    return 0;
}
```

---

### 题解 9：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：dingxiongyue（UID 728614）
- 发布时间：2025-09-29 13:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/owyll777

# 题解：AT_abc425_f [ABC425F] Inserting Process

## 思路：

发现加字母的过程不好dp，于是可以逆向思维逐个删去字母。

记 $f_{mask}$ 为由字符串 $t$ 逐个删去字母得到字符串 $\sum _ {i = 1,i \in mask} ^ n t_i$ 的方案数，则有状态转移方程为：
$$
f_{mask} = \sum _ {i \notin mask} f_{mask \cup i}
$$
有个细节就是会出现像这样的问题，如字符串 `ab` 可以由字符串 `aab` 删除第一个**或**第二个 `a` 转移，为避免这种情况，规定对于所有极长由相同字符组成的字串，只有第一个位置转移即可。

时间复杂度 $O(N2^N)$。

## 代码：

[AC记录](https://atcoder.jp/contests/abc425/submissions/69721347)

```cpp
#include <iostream>

#define int long long
const int N = 25, mod = 998244353;
int n;
int f[1 << N];
std::string s;
char lst;
inline int read() {
    int x = 0, f = 1;
    char ch = getchar();
    while (ch < '0' || ch > '9') {
        if (ch == '-') f = -1;
        ch = getchar();
    }
    while (ch >= '0' && ch <= '9') {
        x = (x << 1) + (x << 3) + (ch ^ 48);
        ch = getchar();
    }
    return x * f;
}

inline void write(int x) {
    if (x < 0) putchar('-'), x = -x;
    if (x > 9) write(x / 10);
    putchar(x % 10 + '0');
}

signed main() {
    n = read();
    std::cin >> s;
    s = " " + s;
    f[(1 << n) - 1] = 1;
    for (int mask = (1 << n) - 1; ~mask; mask--) {
        lst = ' ';
        for (int i = 1; i <= n; i++) 
            if (lst != s[i] && (mask & (1 << i - 1))) {
                (f[mask ^ (1 << i - 1)] += f[mask]) %= mod;
                lst = s[i];
            }
    } 
    write(f[0]);
    putchar('\n');
    return 0;
} 
```

---

### 题解 10：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：残阳如血（UID 726139）
- 发布时间：2025-09-28 13:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j76zdl9t

正难则反，将加入字符转换为删除字符。

受到 $n$ 小范围的启发，考虑维护剩余的字符位置集合 $S$。每次转移的时候删除一个字符转移即可。

但是这样可能会出现得到重复字符串的问题，所以强制钦定一个连续的字符段只能删除最左边的字符。

---

具体地，令 $f(S)$ 表示剩余字符集合为 $S$ 的方案数，然后直接转移即可。

初始化 $f(\varnothing)=1$，答案即为 $f(\{1,2,\cdots,|T|\})$。

[AC Link](https://atcoder.jp/contests/abc425/submissions/69695712)。

---

### 题解 11：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：lyc2049（UID 397537）
- 发布时间：2025-09-28 11:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2vt1rsle

首先，观察到数据范围是 $n\le22$ ，显然可以想到状压。考虑将串 $T$ 的每一位对应一个二进制位，将插入过程转化为向每一位填入的过程，1表示该位已经被填入，0表示该位还未被填入。设 $f[i]$ 表示填到 $i$ 状态时的方案数，那么答案就是 $f[2^n-1]$.

考虑转移的过程，一个naive的想法是 $f[i]$ 可以由 $f[i \oplus (1<<(j-1))] $  $ [i\land(1<<(j-1))==1]$ ，但这么做会出问题，它会把一些情况算重，比如样例一：
```
aab对应111
a_b和_ab分别对应101和011
这两种情况是本质相同的，但它们会被重复计算
```

于是考虑处理这种情况。注意到只有当有一串连续相同字符的时候会出现这种情况，于是考虑在状压的过程中记录上一个转移的字符，判断当前字符是否与其相同，再做转移即可。具体见代码。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define pb push_back
#define pii pair<int,int>
#define fi first
#define se second
#define mk make_pair
#define endl '\n'
bool mtt;
int stt=clock();
const int N=25,mod=998244353;
int n,f[1<<22|1];
string s;

bool mtd;

signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>s; s=" "+s;
	f[0]=1;
	for(int i=1;i<(1<<n);i++){
		int now=0;
		for(int j=1;j<=n;j++)
			if(i&(1<<(j-1))){
				if(s[j]!=s[now]) f[i]=(f[i]+f[i^(1<<(j-1))])%mod;
				now=j;
			}
	}
	cout<<f[(1<<n)-1]<<endl;
	cerr<<"time:"<<1.*(clock()-stt)/CLOCKS_PER_SEC<<"s\n";
	cerr<<"memory:"<<(&mtd-&mtt)/1024./1024<<"MB\n";
	return 0;
}
```

---

### 题解 12：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：Tomori_N（UID 808222）
- 发布时间：2025-09-28 10:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wgy8pbwu

我们先有一个状压 dp。我们设二进制数 $s$ 的第 $i$ 位表示是否有被插入过。

有转移方程如下。

$$
dp_i=\sum dp_s
$$

其中，$s$ 是 $i$ 删掉某一位的 $1$ 得到的数。可以理解为，这一步选择了这个位置。

但事实上并没有这么简单，因为我们在删除字符的时候，有可能会重复，重复的方案只能计算一次。所以我们要使用哈希判重。我们遇到相同的字符串时，只从其中的一次进行转移。

随便挑一个转移，这样是对的吗？由于字符串相同，所以他们的上一次转移路径相同，换言之，他们的 $dp$ 值相同。所以随便选一个转移就可以了。

核心代码如下。

```cpp
  dp[0] = 1;
  for(int i = 1;i<(1<<n);i++){
		map<string,bool> m;
		string now = "";
		for(int j = 0;j<n;j++){
			if((i >> j) & 1){
				now += a[j];
			}		
		}
		int cnt = 0;
		string popipa = now;
		for(int j = 0;j<n;j++){
			if((i >> j) & 1){
				int s = i - (1 << j);
				now = popipa;
				now.erase(cnt,1);
				cnt++;
				if(m[now] == 1) continue;
				else{
					m[now] = 1;
					dp[i] = (dp[i] + dp[s]) % MOD;
				}
			}
		}
	}
```
但是很遗憾，这份代码的复杂度是 $O(n^22^n)$ 的，因为 ```erase``` 函数的复杂度是 $O(n)$ 的。

我们怎么优化掉一层 $O(n)$ 呢？有一个关键观察：如果一个字符串，他在删除不同位置的字符，能得到相同的新字符串，那么这些字符的位置肯定是相邻的。那么我们就可以用一个变量记录上一个可删除的字符，判断是否相同即可，就省去了字符串操作带来的 $O(n)$。

核心代码如下。

```cpp
    dp[0] = 1;
	for(int i = 0;i<(1<<n);i++){
		char pre = '?';
		for(int j = 0;j<n;j++){
			if((i >> j) & 1){
				if(a[j] != pre){
					int s = i - (1<<j);
					dp[i] = (dp[s] + dp[i]) % MOD;
					pre = a[j];
				}
			}
		}
	} 
```

---

### 题解 13：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：five_rice_water（UID 901471）
- 发布时间：2025-09-28 10:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/r9fvvc17

状压套路题。

因为正着加字符不方便判重，考虑倒着计算。

$f_i$ 表示当前字符串为 $i$ 状态的方案数。

算重的时候有一个限制。

如果当前的字符串中有连续几个相同的字符，那么始终删除最左边的那个。

这样就不会算重了。

具体实现可以看代码。

代码中的 $pre$ 含义就是上一个 $1$ 的位置。

```c++
//思路见题解
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int Mod = 998244353;
const int N = 22;
string s;
int n,f[1<<N],pre;
signed main(){
	cin>>n>>s;
	const int maxn = (1<<n)-1;
	f[maxn] = 1;
	for(int i = maxn; i>=0; i--){
		pre = -1;
		for(int j = 0; j<n; j++){
			if((i&(1<<j))==0) continue;
			if(j!=0 && pre!=-1 && s[j]==s[pre]) continue;
			(f[i^(1<<j)] += f[i])%=Mod;
			pre = j;
		}
	}
	cout<<f[0]<<endl;
	return 0;
} 
```

---

### 题解 14：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：Igunareo（UID 841638）
- 发布时间：2025-09-28 09:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f4cttb5u

这个 $n\le 22$ 的数据范围一看就是那种正解 $O(n2^n)$ 不知道为啥还去卡 $O(n^22^n)$ 的玩意儿吧，结合题面大致就能猜到它是个状压DP状物。

然后应该普遍就能想到是把每个字符当前在不在串里压成状态，按每一步加一个或者是删一个字符转移状态。

限制是有一步形成的字符串不一样才算不同方案，所以这样做会产生一个问题就是在相同字符组成的连续段中删（或加）不同的字符是等效的，这个时候我们只算连续段末尾的字符的贡献来去重。

注意到如果从空串开始去重会比较麻烦，所以我选择的是从满串倒着删，按剩下字符的数量从多到少做就完了，感觉没啥难点。

```cpp
#include<bits/stdc++.h>
#define mod 998244353
#define int long long
using namespace std;
char x[30];
int dp[1<<22];
signed main(){
	int n;
	scanf("%lld",&n);
	scanf("%s",x+1);
	dp[(1<<n)-1]=1;
	for(int i=(1<<n)-1;i>=0;i--){
		int last=0;
		for(int j=1;j<=n;j++)if(i&(1<<(j-1))){
			if(!last||x[j]!=x[last])dp[i-(1<<(j-1))]=(dp[i-(1<<(j-1))]+dp[i])%mod;
			last=j;
		}
	}
	printf("%lld\n",dp[0]);
	return 0;
}
```

---

### 题解 15：ABC425F Inserting Process

- 作者：arrow_king（UID 536743）
- 发布时间：2025-09-28 08:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wl5miiaw

easiest ABC F ever.

正难则反，考虑从 $T$ 向下删字符，每次可以任意选择一个字符删掉，但是如果当前字符处于一个相同字符连续段里是不可区分的，因此我们钦定每次删除的字符必然是当前字符串连续段的第一个，这样就可以不重不漏地完成计数。

设 $dp_{S}$ 表示删除了 $S$ 集合内的位置的方案数，每次枚举一个满足上述限制的位置删掉即可，最终的答案是 $dp_{\varnothing}$，复杂度 $O(n2^n)$。

```cpp
int n;
ll dp[1<<22];
char s[N+5];
int main() {
	n=read();
	scanf("%s",s);
	dp[0]=1;
	for(int S=0;S<(1<<n);++S) {
		int lst=-1;
		for(int i=0;i<n;++i) {
			if(getbit(S,i)) continue;
			if(lst!=-1&&s[i]==s[lst]) continue;
			lst=i;
			(dp[S^(1<<i)]+=dp[S])%=mod;
		}
	}
	printf("%lld\n",dp[(1<<n)-1]);
	return 0;
}
```

---

### 题解 16：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：maxiaomeng（UID 588753）
- 发布时间：2025-09-28 13:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ge7m83q5

题意：求所有长度为 $N+1$ 的字符串序列 $s$ 的个数，满足 $s_0$ 为空串，$s_{n+1}$ 为一个长度为 $N$ 的字符串 $T$。

因为 $N\le 22$ 想到状压，而插入的反操作是删除，删除一些字符则会得到子序列。因此定义 $f_{S}$ 代表子序列中保留的字符下标集合为 $S$ 的答案个数。

转移方程：$f_S=\sum_{j\in S}f_{S-j}$，$f_{\varnothing}=1$。

但是不同集合可能对应相同子序列，如 `aab` 保留第一个字符和第二个字符，与保留第一个字符和第三个都产生 `ab`，因此对所有子序列求哈希，这样转移时相同的子序列只算一次。

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=25,M=4194304,mod1=998244353,mod2=1000000007,base=1125;
int n,f[M],h[M],H[M];
string s;
inline int com(int x){
	int r=0;
	for(int i=0;i<s.size();i++){
		if(x&(1ll<<i))r=(r*base%mod1+s[i])%mod1;
	}
	return r;
}
inline int Com(int x){
	int r=0;
	for(int i=0;i<s.size();i++){
		if(x&(1ll<<i))r=(r*base%mod2+s[i])%mod2;
	}
	return r;
}
vector<tuple<int,int,int> >p;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
	cin>>n>>s;
	f[0]=1;
	for(int i=0;i<(1ll<<n);i++)h[i]=com(i);
	for(int i=0;i<(1ll<<n);i++)H[i]=com(i);
	for(int i=1;i<(1ll<<n);i++){
//		if(i%100000==0)cerr<<i<<'\n';
		p.clear();
		for(int j=0;j<n;j++){
			if(i&(1ll<<j)){
				p.emplace_back(h[i^(1ll<<j)],H[i^(1ll<<j)],i^(1ll<<j));
			}
		}
		p.erase(unique(p.begin(),p.end(),[&](tuple<int,int,int>x,tuple<int,int,int>y){
			auto[a,b,c]=x;
			auto[d,e,f]=y;
			return a==d&&b==e;
		}),p.end());
		for(auto[a,b,c]:p){
			f[i]+=f[c];
			if(f[i]>mod1)f[i]-=mod1;
		}
	}
	cout<<f[(1ll<<n)-1];
    return 0;
}
```

---

### 题解 17：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：I_Love_DS（UID 1118614）
- 发布时间：2025-09-28 12:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jegy2wkx

糖题。

构造 $s$ 数列的过程，可以视作从 $t$ 字符串每次删去一个，列成一个序列，问有多少种本质不同的方案。

由于 $n\le 22$，考虑状压 DP。设 $f_i$ 表示状态为 $i$ 时，有多少种方案。直接枚举现在有的位置，当前答案加上删去这个字符的答案即可。

但是你会发现过不了样例。因为字符串是 `aab` 的时候，删第一个和删第二个其实是一样的。考虑在同样字符的时候，只转移第一个。做完了。

```cpp
#include <bits/stdc++.h>
#define ll long long
#define pii pair <int, int>
#define pll pair <ll, ll>
#define fi first
#define se second

using namespace std;

const int N = 5e5 + 50, p = 998244353;

int n, f[1 << 24];
char a[35];

void init() {

}

void solve() {
	scanf("%d%s", &n, a);
	f[0] = 1;
	for (int i = 1; i < 1 << n; i++) {
		int lst = -1; // 上一个有效位置
		for (int j = 0; j < n; j++) {
			if ((i >> j & 1) ^ 1) continue;
			if (lst != -1 && a[lst] == a[j]) continue;
			(f[i] += f[i - (1 << j)]) %= p;
			lst = j;
		}
	}
	printf("%d\n", f[(1 << n) - 1]);
}

int main() {
	init();
	int t = 1;
	// scanf("%d", &t);
	while (t--) solve();
	return 0;
}
```

题外话：这场全是板题，导致我上了将近 $100$ 分。

---

### 题解 18：题解：AT_abc425_f [ABC425F] Inserting Process

- 作者：zengziqvan（UID 935908）
- 发布时间：2025-09-28 08:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u9tnl3ht

设 $f_S$ 表示字符串填写状态为 $S$ 的方案数。

我们发现如果去掉字符 $s_i$ 得到的字符串与去掉字符 $s_j$ 得到的字符串相同当且仅当 $s_i$ 与 $s_j$ 在同一个 **极长连续相等子段** 里。

于是我们转移时钦定在同一个极长连续相等子段中只能选择一个字符。

具体地，转移时记录一个 $lst$ 表示上一个字符是谁，如果当前字符与 $lst$ 相等则不转移。

使用填表法转移，时间复杂度 $O(n2^n)$。

```c++
#include<bits/stdc++.h>
using namespace std;
const int N=23,Mo=998244353;
int n,f[(1<<N)]={1};char a[30];
main() { 
	scanf("%d%s",&n,a+1);
	for(int S=1;S<(1<<n);++S) {
		char lst='$';
		for(int j=1;j<=n;++j) {
			if((lst!=a[j])&&(S>>(j-1)&1)) 
				(f[S]+=f[S^(1<<j-1)])%=Mo,lst=a[j];
		}
	}
	cout<<f[(1<<n)-1]<<"\n";
	return 0;
}
```

---

