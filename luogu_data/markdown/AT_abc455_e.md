# AT_abc455_e [ABC455E] Unbalanced ABC Substrings

- 难度：提高+/省选−（difficulty=4）
- 标签：前缀和, 容斥原理, 哈希表
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc455_e

## 题目描述

给定一个长度为 $N$ 的字符串 $S$，该字符串只包含字符 `A`、`B` 和 `C`。共有 $\frac{N(N+1)}{2}$ 个非空子串。请计算其中有多少个子串满足下述条件：

- 子串中 `A`、`B`、`C` 出现的次数互不相同。

对于取自 $S$ 不同位置的相同字符串，按不同子串分别计数。

什么是子串？一个字符串 $S$ 的**子串**是指可以通过从开头删除若干个字符、从结尾删除若干个字符（可以为零）得到的字符串。例如，`AB` 是 `ABC` 的子串，而 `AC` 不是 `ABC` 的子串。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$ $S$

## 输出格式

输出满足条件的子串个数。

## 样例

### 样例输入 #1

```text
6
AABBCC
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
6
ABCABC
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10
ACABCAABAB
```

### 样例输出 #3

```text
17
```

## 提示

### 样例解释 1

从 $S$ 的开头删除 $0$ 个字符、末尾删除 $3$ 个字符，得到 `AAB`，满足条件。  
从开头删除 $1$ 个字符、末尾删除 $2$ 个字符，得到 `ABB`，满足条件。  
从开头删除 $2$ 个字符、末尾删除 $1$ 个字符，得到 `BBC`，满足条件。  
从开头删除 $3$ 个字符、末尾删除 $0$ 个字符，得到 `BCC`，满足条件。  
没有其他子串满足条件。

### 样例解释 2

没有子串满足条件。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $|S| = N$
- $N$ 为整数。
- $S$ 是一个仅由 `A`、`B`、`C` 组成的字符串。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_abc455_e [ABC455E] Unbalanced ABC Substrings

- 作者：manboo（UID 1276888）
- 发布时间：2026-04-28 07:34
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/fm6qvezt

题面概述：

给定一个长为 $n\left(1\le n\le2\times10^5\right)$ 的字符串 $S$，保证仅由大写字母 $A,B,C$ 构成，求满足 $A,B,C$ 出现次数各不相同的连续子串数量。

下称“连续子串”为“区间”。

设 $total=\frac{n\times\left(n+1\right)}{2}$ 为总的区间个数，$x$ 为字符 $A,B$ 出现次数相等的区间个数，$y$ 为字符 $B,C$ 出现次数相等的区间个数，$z$ 为字符 $A,C$ 出现次数相等的区间个数，$w$ 为字符 $A,B,C$ 出现次数相等的区间个数。

那么根据容斥原理，答案即为 $total-x-y-z+w\times2$。

为什么加两个 $w$ 呢？因为减去 $x$ 的时候，已经减掉了属于 $w$ 的那部分；而又减去 $y,z$ 的时候，就多减了两个 $w$，需要加回来。

具体见图：

![](https://cdn.luogu.com.cn/upload/image_hosting/trfkz6q5.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

$S_{total}=S_{yellow}+S_{red}+S_{blue}+S_{pink}+S_{green},S_{x}=S_{red}+S_{green},S_y=S_{blue}+S_{green},S_z=S_{pink}+S_{green},S_w=S_{green}$，则题目所求 $S_{yellow}=S_{total}-S_x-S_y-S_z+S_{w}\times2$。

设 $A_i,B_i,C_i$ 分别表示前 $i$ 个字符中，字符 $A,B,C$ 的出现次数。

不难发现，区间 $\left(l,r\right]$ 的字符 $A,B$ 出现次数相等，当且仅当 $A_r-A_l=B_r-B_l\Leftrightarrow A_r-B_r=A_l-B_l$。

因此，对于每个 $i$，令 $AB_i=A_i-B_i$，则 $x\leftarrow x+\sum\limits_{j=0}^{i-1}\left[AB_j=AB_i\right]$，当且仅当 $AB_j$ 与 $AB_i$ 相等时，$\left[AB_j=AB_i\right]$ 的值为 $1$；否则该值为 $0$。

$\sum\limits_{j=0}^{i-1}\left[AB_j=AB_i\right]$ 是可以用 map 来维护的，令键值对里的键为 $AB$，值为 $AB$ 的数量即可，具体见代码。

那么 $y,z$ 同理可以求出。

至于 $w$，区间 $\left(l,r\right]$ 的字符 $A,B,C$ 出现次数相等，当且仅当 $A_r-A_l=B_r-B_l=C_r-C_l\leftarrow A_r-B_r=A_l-B_l\operatorname{and}B_r-C_r=B_l-C_l$。

因此，对于每个 $i$，令 $BC_i=B_i-C_i$，则 $w\leftarrow w+\sum\limits_{j=0}^{i-1}\left[AB_j=AB_i\operatorname{and}BC_j=BC_i\right]$，当且仅当 $AB_j$ 与 $AB_i$ 相等且 $BC_j$ 与 $BC_i$ 相等时，$\left[AB_j=AB_i\operatorname{and}BC_j=BC_i\right]$ 的值为 $1$；否则该值为 $0$。

后者同样用 map 维护，令键值对里的键为 $\{AB,BC\}$，值为 $\{AB,BC\}$ 的数量即可。

话不多说，上代码。

```c++
typedef long long ll;
typedef pair<int,int> pir;
const int N=2e5+10;
int n;
char s[N];
map<int,ll> AB,BC,AC;
map<pir,ll> abc;
int A,B,C,cntab,cntbc,cntac;
ll x,y,z,w;
int main()
{
	n=read(),scanf("%s",s+1);
	AB[0]=1,BC[0]=1,AC[0]=1;
	abc[{0,0}]=1;
    // 初始存在空区间，值为0，次数为1 
	for(int i=1;i<=n;i++)
	{
		if(s[i]=='A') A++;
		else if(s[i]=='B') B++;
		else C++;
		cntab=A-B,cntbc=B-C,cntac=A-C;
		x+=AB[cntab],y+=BC[cntbc],z+=AC[cntac],w+=abc[{cntab,cntbc}];
		AB[cntab]++,BC[cntbc]++,AC[cntac]++,abc[{cntab,cntbc}]++;
	}
	print((ll)n*(n+1)/2-(x+y+z)+w*2),putchar('\n');
	return 0;
}
```

---

### 题解 2：题解：AT_abc455_e [ABC455E] Unbalanced ABC Substrings

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-04-28 08:22
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/j3gqhl4b

光速理解并打出正解结果写挂调一万年以至于怀疑做法说是。

---

正难则反，考虑数字符数量相同的串。

字符数量相同也就意味着前缀和意义下两个或三个字符首尾做差后得到的差值相同。形式化的，$A_r-A_{l-1}=B_r-B_{l-1}$。

这个条件容易转化成内部做差，即 $A_r-B_r=A_{l-1}-B_{l-1}$。

于是直接把这个差值作为代表，开个桶记录合法的另一个端点即可。注意要插入 $0$ 下标的贡献。

上面分讨的是两个字符，扩展到三个字符相同只需要把代表扩展到二维即可，`map` 里面存个 `pair` 就好。

有了上面两个值，容斥一下即可得到答案。

```cpp
#include<bits/stdc++.h>
#define eps (1e-12)
#define inf ((int)1e18)
#define lowbit(x) ((x)&(-(x)))
#define mod 998244353
#define int long long
#define N 200005
using namespace std;
inline char get_char(bool op);
inline int read();
inline void print(int x);
inline int qpow(int a,int b=mod-2);
inline int gcd(int a,int b);
int fa[N<<1];
int find(int x){
    return x==fa[x]?x:fa[x]=find(fa[x]);
}
int qzh[3][N];
int n;
int chk(int x,int y){
    map<int,int>mp;
    mp[0]=1;
    int ret=0;
    for(int i=1;i<=n;i++){
        ret+=mp[qzh[x][i]-qzh[y][i]];
        mp[qzh[x][i]-qzh[y][i]]++;
    }
    return ret;
}
int chk2(int x=0,int y=1,int z=2){
    map<pair<int,int>,int>mp;
    int ret=0;
    mp[{0,0}]=1;
    for(int i=1;i<=n;i++){
        ret+=mp[{qzh[x][i]-qzh[y][i],qzh[x][i]-qzh[z][i]}];
        mp[{qzh[x][i]-qzh[y][i],qzh[x][i]-qzh[z][i]}]++;
    }
    return ret;
}
inline void solve(){
    cin>>n;
    string s;
    cin>>s;
    s=" "+s;
    for(int i=1;i<=n;i++){
        for(int j=0;j<3;j++)
        qzh[j][i]=qzh[j][i-1];
        qzh[s[i]-'A'][i]++;
    }
    cout<<n*(n+1)/2-chk(0,1)-chk(0,2)-chk(1,2)+2*chk2();
}
signed main(){
    int t=1;
    // t=read();
    while(t--)solve();
    return 0;
}
inline int gcd(int a,int b){
    int flc=min(__builtin_ctz(a),__builtin_ctz(b)),tmp;
    b>>=__builtin_ctz(b);
    while(a){
        a>>=__builtin_ctz(a);
        tmp=b-a;
        if(a<b)b=a;
        a=abs(tmp);
    }
    return (b<<flc);
}
inline char get_char(bool op=1){
    if(op)return getchar();
    static char buf[1000000],*p1=buf,*p2=buf;
    return p1==p2&&(p2=(p1=buf)+fread(buf,1,1000000,stdin),p1==p2)?EOF:*p1++;
}
inline int read(){
    int sum=0,fish=1;
    char c=get_char();
    while((c<'0'||c>'9')&&c!='-')c=get_char();
    if(c=='-')fish=-1,c=get_char();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=get_char();
    return sum*fish;
}
inline void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
inline int qpow(int a,int b){
	int ans=1;
	while(b){
		if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
	}
	return ans;
}
// ——我要阻挠你们。
// 她想起那个堕鬼族可憎的扭曲笑容。

// 啊，原来如此。她直到现在才深深地明白。

// 她们的确受到了阻碍。
// 守护家人的战役、赌上性命的战场全部都被夺走了。
// 而那家伙在夺来的战场上恣意奋战到最后一刻。
// 对于这样的费奥多尔，她终究还是没能还以颜色。

// 她应该道谢才行。

// 或者说，应该道歉才行。
```

---

### 题解 3：题解：AT_abc455_e [ABC455E] Unbalanced ABC Substrings

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-04-28 06:39
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/fttajlob

这道题显然正着难做，那就考虑用总方案数减去不合法的。不合法的定义是有两个相同。我们记 $preA$、$preB$、$preC$ 为当前一共出现的 `A`、`B`、`C` 的个数。有下列不合法情况：

- $preA_r - preB_r=preA_{l-1} - preB_{l-1}$，记为式 $AB$。
- $preA_r - preC_r=preA_{l-1} - preC_{l-1}$，记为式 $AC$。
- $preB_r - preC_r=preB_{l-1} - preC_{l-1}$，记为式 $BC$。

分别记为集合 $A$、$B$、$C$。

易得出 $\left| A \cup B \cup C \right|= \left| A \right| + \left| B \right| + \left| C \right| - \left| A \cap B \right| - \left| A \cap C \right| - \left| B \cap C \right| + \left| A \cap B \cap C \right|$。

注意到：$AB+BC=AC$，说明 $\left| A \cap C \right|$、$\left| B \cap C \right|$、$\left| A \cap B \cap C \right|$ 都可以转化为 $\left| A \cap B \right|$。

则式子变为 $\left| A \cup B \cup C \right|= \left| A \right| + \left| B \right| + \left| C \right| - 2 \times \left| A \cap B \right|$。

按照式子分别计算即可。

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
struct HashPair
{
	template < class T1, class T2 >
	size_t operator()(const pair < T1, T2 > & p) const
	{
		auto hash1 = hash < T1 >{}(p.first);
		auto hash2 = hash < T2 >{}(p.second);
		return hash1 ^ (hash2 << 1);
	}
};
int preA[200005], preB[200005], preC[200005];

int main()
{
	int n;
	string s;
	cin >> n >> s;
	
	for (int i = 0; i < n; i ++ )
	{
		preA[i + 1] = preA[i] + (s[i] == 'A');
		preB[i + 1] = preB[i] + (s[i] == 'B');
		preC[i + 1] = preC[i] + (s[i] == 'C');
	}
	
	ll ansA = 0, ansB = 0, ansC = 0;
	unordered_map < int, int > cntAB, cntAC, cntBC;
	cntAB[0] = cntAC[0] = cntBC[0] = 1;
	
	for (int j = 1; j <= n; j ++ )
	{
		int diff = preA[j] - preB[j];
		ansA += cntAB[diff];
		cntAB[diff] ++ ;
	}
	
	for (int j = 1; j <= n; j ++ )
	{
		int diff = preA[j] - preC[j];
		ansB += cntAC[diff];
		cntAC[diff] ++ ;
	}
	
	for (int j = 1; j <= n; j ++ )
	{
		int diff = preB[j] - preC[j];
		ansC += cntBC[diff];
		cntBC[diff] ++ ;
	}
	
	ll ansABC = 0;
	unordered_map < pair < ll, ll >, int, HashPair > cntABC;
	cntABC[{0, 0}] = 1;
	
	for (int j = 1; j <= n; j ++ )
	{
		int d1 = preA[j] - preB[j];
		int d2 = preA[j] - preC[j];
		ansABC += cntABC[{d1, d2}];
		cntABC[{d1, d2}] ++ ;
	}
	
	cout << (ll)n * (n + 1) / 2 - (ansA + ansB + ansC - 2 * ansABC) << endl;
}
```

---

### 题解 4：题解 ABC455E - Unbalanced ABC Substrings

- 作者：JuRuoOIer（UID 476093）
- 发布时间：2026-04-26 16:33
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/hi2djdza

# 题解 ABC455E - Unbalanced ABC Substrings

[其他题](https://www.luogu.com.cn/article/f17bmlii)

自评：上位绿。

手速场毁我青春，只有不到 $1900$ perf。好在号上没分。

## 简要题意

给定字符集为 `ABC`、长度为 $n$ 的字符串，求其中有多少个子串满足 `A`、`B`、`C` 的出现次数互不相同。

数据范围：$n\le 2\times 10^5$。

## 做法

首先“子串中出现次数”联想到前缀和，于是可以把三种字母出现次数的前缀和分别求出来（设为 $s_{i,0/1/2}$）。则子串 $[l,r]$ 符合题意的充要条件是 $s_{l-1,0}-s_{l-1,1}\neq s_{r,0}-s_{r,1}\land s_{l-1,0}-s_{l-1,2}\neq s_{r,0}-s_{r,2}\land s_{l-1,1}-s_{l-1,2}\neq s_{r,1}-s_{r,2}$，即 $l-1$ 和 $r$ 位置上任意两个不同字母的前缀和的差不同。

于是考虑枚举 $r$ 并找到合法的 $l-1$ 的数量。但直接统计是比较难的，故考虑统计不合法的数量。但此时不能直接加起来，因为会算重，例如 `A`、`B` 的次数之差与 `B`、`C` 的次数之差都相等时会算两遍。

于是我们想起来小学奥数中的经典题目：$x$ 个人喜欢篮球，$y$ 个人喜欢足球，$z$ 个人喜欢排球，$u$ 个人既喜欢篮球又喜欢足球，$v$ 个人既喜欢篮球又喜欢排球，$w$ 个人既喜欢足球又喜欢排球，$n$ 个人三种都喜欢，求多少人至少喜欢一种。答案众所周知是 $x+y+z-u-v-w+n$，因为 $u,v,w$ 在 $x+y+z$ 中各统计了两次，需要减掉一次；而 $n$ 在 $x+y+z$ 中统计了三次，减掉 $u+v+w$ 也是减掉了三次，故还需要加一次。或者也可以画出韦恩图来做。

我们发现这个东西和我们刚才要求的东西是一样的，于是使用七个 map 分别维护所有可能的 $x,y,z,u,v,w,n$，求出来之后拿总数减就做完了。

时间复杂度 $O(n\log n)$。

```cpp
//Please ignore those headfiles.I write them just because
//DEV-C++ won't support completion if i use <bits/stdc++.h>
#include<iostream>
#include<cstdio>
#include<cstdlib>
#include<cstring>
#include<ctime>
#include<cmath>
#include<cctype>
#include<string>
#include<algorithm>
#include<vector>
#include<map>
#include<unordered_map>
#include<set>
#include<queue>
#define ll long long
#define ull unsigned long long
#define lf double
#define ld long double
#define LL __int128
#define ui unsigned int
using namespace std;
struct node{
	ll dx,dy,dz;
};
bool operator <(node x,node y){
	return x.dx==y.dx?(x.dy==y.dy?x.dz<y.dz:x.dy<y.dy):x.dx<y.dx;
}
ll n,pre[200010][3],ans;
string s;
map<node,ll> mp[7];
int main(){
	ios::sync_with_stdio(0);
	cin>>n>>s;
	mp[0][{0,0,0}]++;
	mp[1][{0,0,0}]++;
	mp[2][{0,0,0}]++;
	mp[3][{0,0,0}]++;
	mp[4][{0,0,0}]++;
	mp[5][{0,0,0}]++;
	mp[6][{0,0,0}]++;
	s=" "+s;
	for(int i=1;i<=n;i++){
		pre[i][0]=pre[i-1][0];
		pre[i][1]=pre[i-1][1];
		pre[i][2]=pre[i-1][2];
		pre[i][s[i]-'A']++;
		ans+=mp[0][{pre[i][1]-pre[i][0],0,0}]+mp[1][{0,pre[i][2]-pre[i][0],0}]+mp[2][{0,0,pre[i][2]-pre[i][1]}]+mp[6][{pre[i][1]-pre[i][0],pre[i][2]-pre[i][0],pre[i][2]-pre[i][1]}];
		ans-=mp[3][{pre[i][1]-pre[i][0],pre[i][2]-pre[i][0],0}]+mp[4][{pre[i][1]-pre[i][0],0,pre[i][2]-pre[i][1]}]+mp[5][{0,pre[i][2]-pre[i][0],pre[i][2]-pre[i][1]}];
		mp[0][{pre[i][1]-pre[i][0],0,0}]++;
		mp[1][{0,pre[i][2]-pre[i][0],0}]++;
		mp[2][{0,0,pre[i][2]-pre[i][1]}]++;
		mp[3][{pre[i][1]-pre[i][0],pre[i][2]-pre[i][0],0}]++;
		mp[4][{pre[i][1]-pre[i][0],0,pre[i][2]-pre[i][1]}]++;
		mp[5][{0,pre[i][2]-pre[i][0],pre[i][2]-pre[i][1]}]++;
		mp[6][{pre[i][1]-pre[i][0],pre[i][2]-pre[i][0],pre[i][2]-pre[i][1]}]++;
	}
	cout<<n*(n+1)/2-ans;
	return 0;
}
```

---

### 题解 5：题解：AT_abc455_e [ABC455E] Unbalanced ABC Substrings

- 作者：drac1（UID 1754349）
- 发布时间：2026-04-28 11:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6jzdfxcr

## 题目思路

我们的答案为：总字串数 $-$ 不合法的字串数。

直接数“都不同”比较麻烦，所以我们反过来数“不合法”的子串：

- `x = y`。
- 或 `x = z`。
- 或 `y = z`。

我们使用前缀和思路。

- `cntA[i]` 表示前 `i` 个字符里 `A` 的个数。
- `cntB[i]` 表示前 `i` 个字符里 `B` 的个数。

要让他们相等就是 `cntA[r] - cntB[r] = cntA[l] - cntB[l]`。

所以只要两个前缀的 `A-B` 差值相同，这两个前缀之间的子串就满足 `A` 和 `B` 个数相等。

::::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
void solve();
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T = 1;
    // cin >> T;
    while (T--) solve();
    return 0;
}
#define int long long
void solve() {
    int n;
    string s;
    cin >> n >> s;
    map<int, int> ab, ac, bc;
    map<pair<int, int>, int> cnt;
    int a = 0, b = 0, c = 0;
    int ans = 0;
    ab[0] = 1;
    ac[0] = 1;
    bc[0] = 1;
    cnt[{0, 0}] = 1;
    for (char t : s) {
        if (t == 'A') a++;
        if (t == 'B') b++;
        if (t == 'C') c++;
        int x = a - b;
        int y = a - c;
        int z = b - c;
        ans += ab[x];
        ans += ac[y];
        ans += bc[z];
        ans -= 2 * cnt[{x, y}];
        ab[x]++;
        ac[y]++;
        bc[z]++;
        cnt[{x, y}]++;
    }
    cout << n * (n + 1) / 2 - ans << '\n';
}
```
::::

---

### 题解 6：AT_abc455_e 题解

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-04-25 22:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/llrdbpoi

[luogu](https://luogu.com.cn/problem/AT_abc455_e) [AtCoder](https://atcoder.jp/contests/abc455/tasks/abc455_e)

# Solution

这题直接求，似乎找不到什么很好的办法，所以要正难则反，求出不符合要求的，也就是至少两个字母数量相等的，这里就要用到容斥原理。

设满足字母 `A` 和 `B` 的数量相同的子序列数量为 $cntab$，满足字母 `A` 和 `B` 的数量相同的子序列数量为 $cntac$，满足字母 `A` 和 `B` 的数量相同的子序列数量为 $cntbc$，满足三个字母的数量相同的子序列数量为 $cntabc$，根据容斥，题目的答案就是 $\frac{n \times (n-1)}{2} - (cntab+cntac+cntbc-2 \times cntabc)$。

那问题就变成如何求 $\frac{n \times (n-1)}{2} - (cntab+cntac+cntbc-2 \times cntabc)$ 了。可以保留一个前缀和数组 $pre_{i,j}$，表示前 $i$ 位中，第 $j+1$ 个字母出现的次数。

则：一个区间 $[l,r]$ 不满足要求当且仅当 $\exists 0 \le i,j \le 2,pre_{r,i}-pre_{r,j}=pre_{l-1,i}-pre_{l-1,j}$，因为变换一下式子就是 $pre_{r,i} - pre_{l-1,i}=pre_{r,j}-pre_{l-1,j}$，就是普通前缀和了。

那么 $cntab,cntac,cntbc,cntabc$ 就非常好求了，对于 $cntab,cntac,cntbc$，直接用一个 `map` 把式子里的值扔进去，对于求值，假设现在在求 $cntxx$，如果这个值有 $x$ 个，则 $cntxx \gets cntxx + \frac{x \times (x-1)}{2}$。

这样，$cntab,cntac,cntbc$ 就求出来了，但 $cntabc$ 还没求出来，方法差不多，维护一对数 $(pre_{i,0}-pre_{i,1},pre_{i,1}-pre_{i,2})$ 就可以了，同样用 `map`。

最后，按前面的式子 $\frac{n \times (n+1)}{2} - cntab - cntac - cntbc + 2 \times cntabc$ 计算就可以了，注意 `map` 要清空。

# Code

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef char ch;
typedef string str;
typedef double db;
typedef __int128 i128;
const ll inf=9e18,maxn=2e5+1;
const i128 Inf=1e35;
ll n,pre[maxn][3],pred[maxn],pred2[maxn];
str s;
map<ll,ll> mp;
map<pair<ll,ll>,ll> mp2;
ll calc(ll a,ll b)
{
    ll cnt=0;
    for(int i=0;i<=n;i++) pred[i]=pre[i][a]-pre[i][b];
    mp.clear();
    for(int i=0;i<=n;i++) mp[pred[i]]++;
    for(auto it:mp) cnt+=(it.second*(it.second-1))/2;
    return cnt;
}
ll calc2()
{
    ll cnt=0;
    for(int i=0;i<=n;i++) pred[i]=pre[i][0]-pre[i][1],pred2[i]=pre[i][1]-pre[i][2];
    for(int i=0;i<=n;i++) mp2[make_pair(pred[i],pred2[i])]++;
    for(auto it:mp2) cnt+=(it.second*(it.second-1))/2;
    return cnt;
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>s;
    for(int i=0;i<n;i++)
    {
        for(int j=0;j<3;j++) pre[i+1][j]=pre[i][j]+(s[i]-'A'==j);
    }
    cout<<n*(n+1)/2-calc(0,1)-calc(0,2)-calc(1,2)+2*calc2();
}
```
:::

---

### 题解 7：ABC455E 题解

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-04-28 12:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xpuxx1st

发现直接做非常困难，不如考虑哪些区间不合法。我们令 $cnt_1,cnt_2,cnt_3$ 表示当前 `B` 和 `A`，`C` 和 `A`，`C` 和 `B` 的数量差。

考虑枚举区间右端点。如果之前某个时刻的 $cnt_1$ 等于现在的 $cnt_1$，说明这段 `A` 和 `B` 的数量相同。$cnt_2,cnt_3$ 同理。那么用 map 然后容斥一下就做完了。

[记录](https://atcoder.jp/contests/abc455/submissions/75253050)。

---

### 题解 8：题解：AT_abc455_e [ABC455E] Unbalanced ABC Substrings

- 作者：aganlive（UID 1658761）
- 发布时间：2026-04-28 11:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pmd7827c

# AT_abc455_e [ABC455E] Unbalanced ABC Substrings 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc455_e)

## 思路

这道题我们发现就是用预处理都是 $O(N^2)$，所以转变思路：用总体减部分，这里就是用总共的子串减去不符合条件的子串。

先前缀和，记 $C_{A_i}$ 为第 $i$ 位前出现了几个 `A`，`B` 和 `C` 以此类推。

我们已经知道了总共的子串有 $\dfrac{N(N+1)}{2}$ 个，那么只需要推不符合条件的子串即可。

我们假设一个子串 $sub$ 是不符合要求的，设它的左端点为 $l$，右端点为 $r$，如果是这里的 `A` 和 `B` 的个数一样（记作 $AB$，后面同理），那么：

$$C_{A_r} - C_{A_{l-1}} = C_{B_r} - C_{B_{l-1}}$$

移项可得：

$$C_{A_r} - C_{B_r} = C_{A_{l-1}} - C_{B_{l-1}}$$

由此可知：如果符合当前条件，则 $sub$ 是一个不符合条件的子串，$BC$ 和 $CA$ 同理。所以我们就用 `map` 存储 $C_{A_i} - C_{B_i}$，$C_{B_i} - C_{C_i}$，$C_{C_i} - C_{A_i}$ 这些差值出现的次数，如果在后面计算时遇到了，则记录。另外还要存一个键为 $C_{A_i} - C_{B_i} \, 和 \, C_{B_i} - C_{C_i}$ 的 `map`，用于存储 $ABC$ 出现次数都相等的子串。

接下来，不符合条件的子串即为 $AB + BC + CA - 2 \times ABC$，容斥原理：$AB$，$BC$ 和 $CA$ 把 $ABC$ 算了 $3$ 遍，所以减去 $2$ 遍。最后用 $\dfrac{N(N+1)}{2} - (AB + BC + CA - 2 \times ABC)$ 即可。

## 完整代码

```cpp line-numbers
#include <iostream>
#include <string>
#include <map>
using namespace std;
int n, c[4][200001];
string s;
long long sub, AB, BC, CA, ABC;
map <long, long long> ab, bc, ca;
map <pair <long long, long long>, long long> abc;
int main() {
	cin >> n >> s;
	sub = 1ll * n * (n + 1) / 2;
	ab.insert({0, 1});
	bc.insert({0, 1});
	ca.insert({0, 1});
	abc.insert({{0, 0}, 1});
	for (unsigned int i = 0; i < s.length(); i++) {
		c[1][i+1] = c[1][i];
		c[2][i+1] = c[2][i];
		c[3][i+1] = c[3][i];
		c[s[i]-'A'+1][i+1]++;
		int diff = c[1][i+1] - c[2][i+1];
		AB += ab[diff];
		ab[diff]++;
		diff = c[2][i+1] - c[3][i+1];
		BC += bc[diff];
		bc[diff]++;
		diff = c[3][i+1] - c[1][i+1];
		CA += ca[diff];
		ca[diff]++;
		diff = c[1][i+1] - c[2][i+1];
		int diff2 = c[2][i+1] - c[3][i+1];
		ABC += abc[{diff, diff2}];
		abc[{diff, diff2}]++;
	}
	cout << sub - (AB + BC + CA - 2 * ABC);
	return 0;
}
```

[AC](https://atcoder.jp/contests/abc455/submissions/75272364) 记录

---

### 题解 9：ABC455E 题解

- 作者：BGM114514（UID 705058）
- 发布时间：2026-04-25 22:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cnwnsspm

## 题意

给你一个长为 $n$ 的**仅由字符 $A,B,C$ 构成的**字符串 $s$，求出其有多少个子串满足子串中 $A,B,C$ 的出现次数互不相同。

## Sol
下文用 $s_{l\sim r}$ 表示 $s$ 中从下标 $l$ 到下标 $r$ 的子串。

首先这题有一个弱化版。

------

考虑只有两种字符 $A,B$。

有一个经典 trick：对下标 $i$ 两种字符的前缀出现次数 $pre_A,pre_B$ 作差 $dif_i$，存进 map 里，则此时以当前下标 $i$ 为结尾的**不合法**字符串数量等价于 map 中键值为 $dif_i$ 元素的值。

::::info[证明]{open}
考虑任意 $j$ 满足 $0\le j <i$ 且 $dif_j=dif_i$，下证 $s_{j+1\sim i}$ 不满足条件。

设 $j$ 的两种字符前缀出现总次数为 $pre'_A,pre'_B$。

由 $dif_j=dif_i$，得

$$pre'_A-pre'_B=pre_A-pre_B$$

移项，

$$pre'_A-pre_A=pre'_B-pre_B$$

即 $A$ 在 $s_{j+1\sim i}$ 中出现次数等于 $B$ 在该子串中出现次数，不满足条件。
::::

遍历所有 $i$，累加完答案后再更新 map。

------

回归到原问题，发现单纯一个 map 无法解决问题，因为一个串可能存在多个 $dif$ 相等。于是考虑容斥，开七个 map，记录容斥所需信息即可。

具体实现看代码。

## Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=2e5+5;
string s;
int n,ans=0,pre[3];
struct tp{
    int a,b,c;
	bool operator<(const tp& tmp)const{
		if(a!=tmp.a)return a<tmp.a;
		if(b!=tmp.b)return b<tmp.b;
		return c<tmp.c;
	}
};
map<tp,int> mp;
map<pair<int,int>,int> mp4,mp5,mp6;
map<int,int> mp1,mp2,mp3;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n;
	cin>>s;s=" "+s;
	mp[{0,0,0}]=1;//三个 dif 都相等
	mp4[{0,0}]=1,mp5[{0,0}]=1,mp6[{0,0}]=1;//>= 两个 dif 相等的子串
	mp1[0]=1,mp2[0]=1,mp3[0]=1;//>= 一个 dif 相等的子串
	for(int i=1;i<=n;i++){
		if(s[i]=='A')pre[0]++;if(s[i]=='B')pre[1]++;if(s[i]=='C')pre[2]++;
		int c1=pre[1]-pre[0],c2=pre[2]-pre[1],c3=pre[2]-pre[0];//三个 dif
		int sum=mp1[c1]+mp2[c2]+mp3[c3]
		-mp4[{c2,c3}]-mp5[{c1,c3}]-mp6[{c1,c2}]
		+mp[{c1,c2,c3}];
		ans+=i-sum;
		mp[{c1,c2,c3}]++;
		mp4[{c2,c3}]++,mp5[{c1,c3}]++,mp6[{c1,c2}]++;
		mp1[c1]++,mp2[c2]++,mp3[c3]++;//更新
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 10：题解：AT_abc455_e [ABC455E] Unbalanced ABC Substrings

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-04-28 13:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jvo20e61

# 题意
给定一个仅由 `A`、`B` 和 `C` 组成的字符串，求满足三种字符出现次数**各不相等**的子串数。

# 做法
由于各不相等很难搞，所以考虑正难则反：有两种出现次数相等。

考虑钦定哪两种字符出现次数相等，分别计算出这样的子串数，然后加起来。

然而这样会把三种字符出现次数都相等的子串多算两次（使用韦恩图辅助理解），减掉即可。

![](https://cdn.luogu.com.cn/upload/image_hosting/61mr59tq.png)

现在考虑如何计算。令某种字符 $x$ 出现次数前缀和为 $cnt_{x}$。

以钦定 `A` 和 `B` 出现次数相同为例，则若 $i<j,cnt_{A,i}-cnt_{B,i}=cnt_{A,j}-cnt_{B,j}$，则区间 $(i,j]$ 对应的子串满足要求，可使用桶维护。

至于三种字符出现次数均相同，则相当于 `A` 和 `B` 出现次数相同且 `B` 和 `C` 出现次数相同，可用和上面类似的方法，但用 `map<pair<int,int> >`。

这题字符集很小，如果字符集稍大，则需使用 Stirling 数反演，此处不再赘述。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define pr pair<int,int>
#define fi first
#define se second
#define endl '\n'
using namespace std;
const int N=200005;
int n,s[N][5],ab,ac,bc,abc,res;
char a[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>*(char(*)[2147483647])(a+1); // 输入
	for(int i=1;i<=n;i++)a[i]&=3; // 把 ABC 变成 123 方便统计
	for(int i=1;i<=n;i++){
		for(int j=1;j<=3;j++)s[i][j]=s[i-1][j]+(a[i]==j); // 前缀和
	}
	{ // 钦定 A 和 B 出现次数相等，大括号限定作用域，不同作用域间变量不冲突
		map<pr,int>cnt; // 这里为了方便，对四种情况的统计都用了 map
		cnt[pr(0ll,0ll)]=1;
		for(int i=1;i<=n;i++){
			ab+=cnt[pr(s[i][1]-s[i][2],0ll)]; // A 出现次数前缀和减去 B 出现次数前缀和需相等
			++cnt[pr(s[i][1]-s[i][2],0ll)]; 
		}
	}
	{ // 同理
		map<pr,int>cnt;
		cnt[pr(0ll,0ll)]=1;
		for(int i=1;i<=n;i++){
			bc+=cnt[pr(s[i][2]-s[i][3],0ll)];
			++cnt[pr(s[i][2]-s[i][3],0ll)];
		}
	}
	{ // 同理
		map<pr,int>cnt;
		cnt[pr(0ll,0ll)]=1;
		for(int i=1;i<=n;i++){
			ac+=cnt[pr(s[i][1]-s[i][3],0ll)];
			++cnt[pr(s[i][1]-s[i][3],0ll)];
		}
	}
	{ // 同理
		map<pr,int>cnt;
		cnt[pr(0ll,0ll)]=1;
		for(int i=1;i<=n;i++){
			abc+=cnt[pr(s[i][1]-s[i][2],s[i][2]-s[i][3])];
			++cnt[pr(s[i][1]-s[i][2],s[i][2]-s[i][3])];
		}
	}
	res=n*(n+1)>>1; // 因为正难则反，用总情况减去不合法的
	res-=ab+bc+ac-abc-abc; // 不合法情况为钦定任意两个字符相等，减去钦定所有字符相等的两倍
	cout<<res;
	return 0;
}
```
:::

---

### 题解 11：题解：AT_abc455_e [ABC455E] Unbalanced ABC Substrings

- 作者：Jian_ak5ac_simple（UID 1343796）
- 发布时间：2026-04-28 12:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s51rnby2

# [AT_abc455_e [ABC455E] Unbalanced ABC Substrings](https://atcoder.jp/contests/abc455/tasks/abc455_e)

题意清晰，不再赘述。

## 思路

正难则反，使用容斥原理，统计 `A` 与 `B` 出现次数相同的子串，`A` 与 `C` 出现次数相同的子串，`C` 与 `B` 出现次数相同的子串，以及 `A` 与 `B` 还有 `C` 出现次数相同的子串的数量。

可又怎么统计呢？我们可以先定义三个前缀和数组 $a$ 与 $b$ 还有 $c$，分别表示 `A` 与 `B` 还有 `C` 的出现次数，我们以统计 `A` 与 `B` 出现次数相同的子串为例，那么我们就可得到一下式子：

$$a_r-a_{l-1}=b_r-b_{l-1}$$
$$a_r-b_r=a_{l-1}-b_{l-1}$$

我们可以使用哈希来统计每一个 $a_i-b_i$ 的出现次数，其他的两个同理，统计 `A` 与 `B` 还有 `C` 出现次数相同的子串时可以用结构体来储存 $a_i-b_i$ 与 $b_i-c_i$ 即可，想通代码就很简单了。

## 代码

::::success[AC CODE]
```cpp
#include<bits/stdc++.h>
#include<cmath>
#define ll long long
#define fr(i,a,b) for(int i=(a);i<=(b);i++)
using namespace std;
const int N = 3e5+2;
ll n,a[N],b[N],c[N];
string s;
ll ans,ab,ac,bc,abc,u;
map<ll,ll> mab,mac,mbc;
map<pair<ll,ll>,ll> m;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>s;
	fr(i,1,n)
		a[i] = a[i-1]+(s[i-1]=='A'),
		b[i] = b[i-1]+(s[i-1]=='B'),
		c[i] = c[i-1]+(s[i-1]=='C');
	ans = 1ll*n*(n+1)/2;
	fr(i,0,n)mab[a[i]-b[i]]++,mac[a[i]-c[i]]++,mbc[b[i]-c[i]]++,m[{a[i]-b[i],b[i]-c[i]}]++;
	for(auto &p:mab)ab+=p.second*(p.second-1)/2;
    for(auto &p:mac)ac+=p.second*(p.second-1)/2;
    for(auto &p:mbc)bc+=p.second*(p.second-1)/2;
    for(auto &p:m)abc+=p.second*(p.second-1)/2;
	cout<<ans-ab-ac-bc+2*abc;
	return 0;
}


```

::::

---

