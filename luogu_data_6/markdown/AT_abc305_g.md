# AT_abc305_g [ABC305G] Banned Substrings

- 难度：省选/NOI−（difficulty=6）
- 标签：字符串, 动态规划 DP, 矩阵加速, 矩阵乘法, AC 自动机
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc305_g

## 题目描述

给定一个由 $M$ 个长度不超过 $6$ 的仅由字母 $\texttt a$ 和 $\texttt b$ 组成的非空字符串集合 $S=\{s_1, s_2, ..., s_M\}$。

求有多少个字符串 $T$ 满足以下条件：

- 长度为 $N$ 且仅由字母 $\texttt a$ 和 $\texttt b$ 组成。
- 对于任意 $s_i\in S$，$T$ 中不包含 $s_i$ 作为连续的子串。

由于答案可能很大，所以对 $998244353$ 取模。

## 输入格式

输入共 $M+1$ 行，第一行包括两个整数 $N$ 和 $M$，表示字符串长度和非空字符串集合大小。接下来 $M$ 行，每行一个字符串 $s_i$。

## 输出格式

输出仅包含一个整数，表示满足条件的字符串 $T$ 的个数对 $998244353$ 取模后的结果。

## 样例

### 样例输入 #1

```text
4 3
aab
bbab
abab
```

### 样例输出 #1

```text
10
```

### 样例输入 #2

```text
20 1
aa
```

### 样例输出 #2

```text
17711
```

### 样例输入 #3

```text
1000000007 28
bbabba
bbbbaa
aabbab
bbbaba
baaabb
babaab
bbaaba
aabaaa
aaaaaa
aabbaa
bbaaaa
bbaabb
bbabab
aababa
baaaba
ababab
abbaba
aabaab
ababaa
abbbba
baabaa
aabbbb
abbbab
baaaab
baabbb
ababbb
baabba
abaaaa
```

### 样例输出 #3

```text
566756841
```

## 提示

$1\leq N\leq 10^{18}$

$1\leq M\leq 126$

$N$ 和 $M$ 是整数。

$s_i$ 是由字母 $a$ 和 $b$ 组成的长度不超过 $6$ 的非空字符串。

$s_i \neq s_j$（$1\leq i<j\leq M$）。

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT_abc305_g [ABC305G] Banned Substrings 题解

- 作者：Snow_Fairy（UID 902351）
- 发布时间：2025-05-19 16:45
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/a69nuoz9

### 题目大意
给你一堆字符串 $S_i$，然后让你统计满足以下条件的字符串 $T$ 的数量：
- 只由 $\texttt a$ 和 $\texttt b$ 组成。
- 不包含任意一个 $S_i$。


### 解题思路
考虑 AC 自动机，dp，矩阵快速幂。

由于字符串长度在 $6$ 以内，所以自动机的节点数小于 $2^7$。

首先设 $dp_{i, c}$ 为 $T$ 的长度为 $i$ 且在自动机上遍历到 $c$ 节点，那么显然可以从 $dp_{i - 1, f_c}$ 转移过来，其中 $f_c$ 为 $c$ 的上一个结点。

然后我们就可以构建矩阵，只要他不是字符串的结尾，都给他赋值为 $1$。

CODE：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353, N = 132;
queue<int> q;
int n, m, c[N][2], fail[N], u, cnt;
bool vis[N];
struct mat {
	int n, m, a[N][N] = {};
	inline mat operator * (const mat b) {
		mat res;
		res.n = n, res.m = b.m;
		for (int i = 0; i <= n; i++) {
			for (int j = 0; j <= b.m; j++) {
				for (int k = 0; k <= m; k++)
					res.a[i][j] = (res.a[i][j] + a[i][k] * b.a[k][j] % mod) % mod;
			}
		}
		return res;
	}
} x, ans;
inline void insert(string str) {
	u = 0;
	for (char x : str) {
		if (!c[u][x - 'a']) {
			c[u][x - 'a'] = ++cnt;
		}
		u = c[u][x - 'a'];
	}
	vis[u] = 1;
}
inline void get_fail() {
	for (int i = 0; i < 2; i++) {
		if (c[0][i]) {
			q.push(c[0][i]);
		}
	}
	while (!q.empty()) {
		u = q.front(), q.pop(), vis[u] |= vis[fail[u]];
		for (int i = 0; i < 2; i++)
			if (c[u][i]) {
				fail[c[u][i]] = c[fail[u]][i];
				q.push(c[u][i]);
			} else {
				c[u][i] = c[fail[u]][i];
			}
	}
}
signed main() {
	ios::sync_with_stdio(false);
	ios_base::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> m;
	while (m--) {
		string a;
		cin >> a;
		insert(a);
	}
	get_fail();
	x.n = x.m = ans.n = cnt, ans.m = 0, ans.a[0][0] = 1;
	for (int i = 0; i <= cnt; i++) {
		if (!vis[i]) {
			for (int j = 0; j < 2; j++) {
				x.a[c[i][j]][i] = 1;
			}
		}
	}
	while (n) {
		if (n & 1) {
			ans = x * ans;
		}
		x = x * x;
		n >>= 1;
	}
	int res = 0;
	for (int i = 0; i <= cnt; i++) {
		if (!vis[i]) {
			res = (res + ans.a[i][0]) % mod;
		}
	}
	cout << res;
	return 0;
}
```

---

### 题解 2：题解：AT_abc305_g [ABC305G] Banned Substrings

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-18 22:24
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/jym6mdxt

[abc 出原题蚌埠住了](https://www.luogu.com.cn/discuss/1293149)。

---

强化问题为给定若干个串，求长度为 $n$ 且不存在以给定串为子串的字符串数量。

多模匹配于是建 ACAM，然后把树边和 fail 树边看成转移边，于是可以 dp。

不能完整匹配所以在结束处打标记，把有标记的节点的转移边全部扔掉即可。记得要下传标记。

然后这个 dp 显然是可以变成转移矩阵的，于是把转移矩阵构造出来，跑一遍矩阵快速幂即可。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mod 998244353
using namespace std;
#define N 1505
int tp;
int tr[N+5][35];
int tre[N+5];
int fail[N+5];
void ins(string s){
    int flc=0;
    for(int i=0;i<s.size();i++){
        int nxt=s[i]-'a';
        if(!tr[flc][nxt])
        tr[flc][nxt]=++tp;
        flc=tr[flc][nxt];
    }
    tre[flc]=1;
}
void fail_(){
    queue<int>q;
    for(int i=0;i<2;i++)
    if(tr[0][i])q.push(tr[0][i]);
    while(!q.empty()){
        int x=q.front();
        q.pop();
        for(int i=0;i<2;i++)
        if(tr[x][i]){
            fail[tr[x][i]]=tr[fail[x]][i];
            tre[tr[x][i]]|=tre[fail[tr[x][i]]];
            q.push(tr[x][i]);
        }else tr[x][i]=tr[fail[x]][i];
    }
}
int a[N][N];
int b[N][N];
int ret[N][N];
void zc(){
    memset(b,0,sizeof b);
    for(int i=0;i<=tp;i++)
    for(int j=0;j<=tp;j++)
    for(int k=0;k<=tp;k++)
    b[i][k]=(b[i][k]+a[i][j]*a[j][k]%mod)%mod;
    for(int i=0;i<=tp;i++)
    for(int j=0;j<=tp;j++)
    a[i][j]=b[i][j];
}
void c(){
    memset(b,0,sizeof b);
    for(int i=0;i<=tp;i++)
    for(int j=0;j<=tp;j++)
    for(int k=0;k<=tp;k++)
    b[i][k]=(b[i][k]+ret[i][j]*a[j][k]%mod)%mod;
    for(int i=0;i<=tp;i++)
    for(int j=0;j<=tp;j++)
    ret[i][j]=b[i][j];
}
signed main(){
    int n,k;
    cin>>n>>k;
    while(k--){
        string flc;
        cin>>flc;
        ins(flc);
    }
    fail_();
    for(int i=0;i<=tp;i++)
    for(int j=0;j<2;j++)
    if(!tre[i]&&!tre[tr[i][j]])
    ret[i][tr[i][j]]++,
    a[i][tr[i][j]]++;
    n--;
    while(n){
        if(n&1)
        c();
        n>>=1;
        zc();
    }
    int flc=0;
    for(int i=0;i<=tp;i++)
    flc=(flc+ret[0][i])%mod;
    cout<<flc;
    return 0;
}
//「为什么妮戈兰会被当作犯人啊？不管怎么想都很奇怪吧，与其说那家伙会做绑架这么麻烦的事情，不如说她肯定当场就把人烧一烧吃掉了。」

// 不，这也很难说啊。
// 缇亚忒虽然心中这么想，但并没说出口。
```

---

### 题解 3：[ABC305G] Banned Substrings

- 作者：Disjoint_cat（UID 549499）
- 发布时间：2023-06-27 14:05
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/pqqxfd4v

[Luogu](https://www.luogu.com.cn/problem/AT_abc305_g)，[Atcoder](https://atcoder.jp/contests/abc305/tasks/abc305_g)。

# ABC305G Banned Substrings

## 题意

给定正整数 $n$ 和 $m$ 以及 $m$ 个字符串 $s_1\sim s_m$。

求满足以下条件的，长度为 $n$，只含字母 $\texttt{a}$ 和 $\texttt{b}$ 的字符串 $S$ 的个数 $\bmod\ 998244353$：

- $\forall1\le i\le m$，$s_i$ 不是 $S$ 的连续字串。

$n\le10^{18},m\le126,s_i$ 只含字母 $\texttt{a}$ 和 $\texttt{b}$，$L=\left\vert s_i\right\vert\le6$。

## 解法

完全不需要 AC 自动机。

### 朴素

显然想到 dp，令 $dp_{i,T}$ 为长度为 $i$，最后 $5$ 个字母为 $T$ 的符合条件的字符串个数。

转移不难写，时间复杂度为 $\Theta(n\cdot2^{L-1})$。

### 正解

$n$ 很大，要把这个 $n$ 优化掉。

看到这种递推式的题，想到矩阵优化。

先搞出转移矩阵 $M$。

如果一个状态 $X$ 可以转到另一个状态 $Y$（当然不能让某个 $s_i$ 成为子串），令 $M_{X,Y}=1$，否则 $M_{X,Y}=0$。

然后我们算出 $M^{n-5}$，把结果的所有点的值加起来即可。

（如果 $n\le5$，直接特判并暴力枚举即可。）

时间复杂度 $\Theta(\log n\cdot(2^{L-1})^3)$。

## Code

[Here](https://atcoder.jp/contests/abc305/submissions/42169340)

---

### 题解 4：题解：AT_abc305_g [ABC305G] Banned Substrings

- 作者：std__int64_t（UID 1713700）
- 发布时间：2026-09-05 17:39
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/tnhuyt3l

#### Problem
给定 $m$ 个字符串 $s_1\sim s_m$，求有多少个长度为 $n$ 的字符串不包含 $s_1\sim s_m$ 中的任意一个字符串。字符串 $s$ 包含字符串 $t$ 当且仅当 $t$ 为 $s$ 的某一个**连续**子串。

#### Constraints
$n\le 10^{18}, m \le 126, \sum_{i=1}^m|s_i|\le 6$，字符串只由 AB 组成。

#### Hint
::::info[提示]
考虑建出 AC 自动机，然后使用 dp 去处理。
:::::info[进一步提示]
考虑什么时候节点 $i$ 会转移到节点 $j$，再根据节点数 $\le 2^7=128$，弄一个_____ 去处理。
:::::

设 $dp_{i,j}$ 表示长度为 $i$ 且能够走到 AC 自动机上节点 $j$ 的方案数。于是显然：
```
dp[0][1] = 1;

if (!flag[son[j][k]]) // flag 是 AC 自动机上根据 fail 传递的标记
	dp[i][son[j][k]] = (dp[i][son[j][k]] + dp[i - 1][j]) % mod;
```

~~然后你发现你通过了[文本生成器](https://www.luogu.com.cn/problem/P4052)。~~

然后考虑矩阵优化第一维，考虑第二维 $i$ 什么时候会转移到 $j$，那么显然能够得到两个限制：

```
flag[j] == 0
且存在 0 <= k < 2，使得 son[i][k] = j
```

把这个限制写成一个矩阵，第 $i$ 行第 $j$ 列表示 $i,j$ 是否满足上述条件，然后直接矩阵快速幂即可。

~~然后你又非常不小心的把代码复制了四边 AC 了[四倍经验](https://www.luogu.com.cn/discuss/1293149)。~~

---

### 题解 5：[ABC305G] Banned Substrings 题解

- 作者：Neil_Qian（UID 367359）
- 发布时间：2023-06-13 14:50
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/67fu57xm

# [ABC305G] Banned Substrings 题解

## 题目描述

给定 $m$ 个仅由 `a` 和 `b` 构成的长度不超过 $6$ 的字符串 $s_i$，问有多少个长度**恰好**为 $n$ 的仅由 `a` 和 `b` 构成的字符串 $t$，使得任意的 $i$ **不满足** $s_i$ 是 $t$ 的子串（即连续子序列）。$n\le 10^{18},m\le126$。

## 解决方案

### 暴力

暴力不用说了吧，枚举每个位置即可，时间复杂度为 $O(2^n\times \sum|s_i|)$。

### 一些提示

多模式串匹配？AC自动机啊！

$n\le 10^{18}$？矩阵快速幂啊！

### 正解

一种估计与众不同的做法。（请先阅读提示）

多模式串匹配，先将所有 $s_i$ 构建到AC自动机上，并且计算失配指针。设 $ch_{i,0/1}$ 表示当前结点为 $i$，下一个字符为 `a` 或 `b` 的下一个结点（可能是失配）。因为所有字符串长度在 $6$ 以内，所以AC自动机的结点数不到 $2^7<130$。显然，字符串 $t$ 的匹配情况与在AC自动机上所在的结点有关。

求方案数，想到动态规划。$dp_{i,j}$ 表示长度为 $i$，在AC自动机 $j$ 结点。采用刷表法 $dp_{i,j}$ 可以推到 $dp_{i+1,ch_{j,0/1}}$，前提是 $ch_{j,0/1}$ 不是一个字符串的成功匹配结点，即没有结束标记。然后就可以愉快地动态规划了！

但是，$n\le 10^{18}$，这有点离谱了吧！想想动态规划的优化方法：单调队列、斜率、四边形不等式......需要优化力度很大，而且转移简单，那不就是矩阵快速幂优化动态规划吗？很容易从上面的实则得到转移矩阵，然后矩阵快速幂就可以了。设AC自动机上有 $cnt$ 个结点，则时间复杂度为 $O(cnt^3logn)$，可以通过。

### 一些可能的错误

注意：AC自动机要跳失配指针，所以结束标记要随着失配指针传递！

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;typedef long long ll;
const ll MOD=998244353,N=132;string s;queue<ll> q;
ll n,m,ch[N][2],fail[N],u,cnt,ret,i,j,k;bool suc[N];
struct mat{
	ll n,m,a[N][N];
	mat(){memset(a,0,sizeof(a));}
	mat operator *(const mat b){
		mat res;res.n=n,res.m=b.m;
		for(i=0;i<=n;i++)for(j=0;j<=b.m;j++)for(k=0;k<=m;k++)
			(res.a[i][j]+=a[i][k]*b.a[k][j]%MOD)%=MOD;
		return res;
	}
}x,ans;
inline void insert(const string str){//插入字符串
	u=0;
	for(char c:str){
		if(!ch[u][c-'a'])ch[u][c-'a']=++cnt;
		u=ch[u][c-'a'];
	}
	suc[u]=1;
}
inline void build(){//构建fail指针
	for(i=0;i<2;i++)if(ch[0][i])q.push(ch[0][i]);
	while(!q.empty()){
		u=q.front(),q.pop(),suc[u]|=suc[fail[u]];//一个易错点
		for(i=0;i<2;i++)
			if(ch[u][i])fail[ch[u][i]]=ch[fail[u]][i],
				q.push(ch[u][i]);
			else ch[u][i]=ch[fail[u]][i];
	}
}
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0),cin>>n>>m;//读入优化
	while(m--)cin>>s,insert(s);
	build(),x.n=x.m=ans.n=cnt,ans.m=0,ans.a[0][0]=1;
	for(i=0;i<=cnt;i++)if(!suc[i])//构建矩阵
		for(j=0;j<2;j++)x.a[ch[i][j]][i]++;
	while(n){//矩阵快速幂
		if(n&1)ans=x*ans;
		x=x*x,n>>=1;
	}
	for(i=1;i<=n;i++)ans=x*ans;
	for(i=0;i<=cnt;i++)if(!suc[i])(ret+=ans.a[i][0])%=MOD;//统计答案
	return cout<<ret<<"\n",0;
}
```

---

### 题解 6：AT_abc305_g [ABC305G] Banned Substrings题解

- 作者：zpy12345（UID 920886）
- 发布时间：2026-10-08 21:11
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/79h91e0t

# [[ABC305G] Banned Substrings](https://atcoder.jp/contests/abc305/tasks/abc305_g)

- [N 倍经验](https://www.luogu.com.cn/discuss/1293149)。
- [My blog](https://blog.csdn.net/weixin_46785057/article/details/167348288?sharetype=blogdetail&sharerId=167348288&sharerefer=PC&sharesource=weixin_46785057&spm=1011.2480.3001.8118)！

好题！

考虑对所有的字符串建立 AC 自动机，设 $dp_{i,j}$ 表示字符串 $T$ 长度为 $i$ 且走到 AC 自动机上 $j$ 位置的字符串 $T$ 的数量。有转移 $dp_{i,j}=dp_{i-1,fa_j}$。这里的 $fa_j$ 表示能够走到 $j$ 的点，包括 $j$ 在字典树上的父亲与失配时可以走到 $j$ 的点。注意如果 $j$ 或 $j$ 的子串中有集合 $S$ 中的字符串则 $dp_{i,j}=0$，这个可以通过从 $fail$ 指针递推出来。

同时由于每个字符串长度不大于 $6$，所以 AC 自动机的节点数不会超过 $2^7$。

矩阵加速即可。
:::success[Code]{open}
```cpp
#include<bits/stdc++.h>
using namespace std;
const int mod=998244353;
long long n,m;
int ch[130][2],fail[130],cnt=0;
bool bj[130];
void dfs(int x,int now,string &s,int l)
{
	if(now>=l) 
	{
		bj[x]=1;
		return ;
	}
	if(s[now]=='a') 
	{
		if(!ch[x][0]) ch[x][0]=++cnt;
		dfs(ch[x][0],now+1,s,l);
	}
	else 
	{
		if(!ch[x][1]) ch[x][1]=++cnt;
		dfs(ch[x][1],now+1,s,l);
	}
}
vector<int> a[205];
void solve()
{
	queue<int> q;
	a[ch[0][0]].push_back(0);a[ch[0][1]].push_back(0);
	if(ch[0][0]) q.push(ch[0][0]);
	if(ch[0][1]) q.push(ch[0][1]);
	while(!q.empty())
	{
		int x=q.front();
		q.pop();
		bj[x]|=bj[fail[x]];
		for(int i=0;i<=1;i++)
			if(!ch[x][i]) ch[x][i]=ch[fail[x]][i],a[ch[x][i]].push_back(x);
			else a[ch[x][i]].push_back(x),fail[ch[x][i]]=ch[fail[x]][i],q.push(ch[x][i]);
	}
}
struct js
{
	int a[130][130],n,m;
}op,c;
js operator *(js x,js y)
{
	js z;
	z.n=x.n,z.m=y.m;
	for(int i=1;i<=x.n;i++)
		for(int j=1;j<=y.m;j++)
		{
			z.a[i][j]=0;
			for(int k=1;k<=x.m;k++)
				z.a[i][j]=(z.a[i][j]+x.a[i][k]*1ll*y.a[k][j]%mod)%mod;
		}
	return z;
}
js ksm(js x,long long y)
{
	if(y==1) return x;
	js mid=ksm(x,y>>1);
	if(y&1) return mid*mid*x;
	return mid*mid;
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	while(m--)
	{
		string s;
		cin>>s;
		dfs(0,0,s,s.length());
	}
	solve();
	c.n=cnt+1,c.m=1,c.a[1][1]=1;
	op.n=op.m=cnt+1;
	for(int j=0;j<=cnt;j++) 
	{
		if(bj[j]) continue ;
		for(int k=0;k<a[j].size();k++) 
			op.a[j+1][a[j][k]+1]=1;
	}
	c=ksm(op,n)*c;
	long long ans=0;
	for(int j=0;j<=cnt;j++)
		if(!bj[j]) ans=(ans+c.a[j+1][1])%mod;
	cout<<ans;
	return 0;
}
```

---

### 题解 7：AT_abc305_g [ABC305G] Banned Substrings 题解

- 作者：_•́へ•́╬_（UID 90693）
- 发布时间：2023-06-13 22:10
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qawairkt

典。

## 思路

把禁止串放一起建 AC 自动机。

设 $f_{i,j}$ 表示长度为 $i$ 的串匹配到 AC 自动机的第 $j$ 个点且还没出现过禁止串的方案数。

矩阵加速即可。

## [code](https://atcoder.jp/contests/abc305/submissions/42150967)

```cpp
#include<stdio.h>
#include<deque>
#define N 777
#define mod 998244353
using namespace std;
long long n;int m,sz,tre[N][2],fail[N],sum;char s[9];bool ban[N];
struct matrix
{
	int a[N][N];
	inline void operator*=(const matrix&kkk)
	{
		int ans[N][N]={};
		for(int i=0;i<=sz;++i)for(int j=0;j<=sz;++j)if(a[i][j])
			for(int k=0;k<=sz;++k)
				ans[i][k]=(ans[i][k]+(long long)(a[i][j])*kkk.a[j][k])%mod;
		for(int i=0;i<=sz;++i)for(int j=0;j<=sz;++j)a[i][j]=ans[i][j];
	}
}a,ans;
main()
{
	scanf("%lld%d",&n,&m);
	for(int j;m--;)
	{
		scanf("%s",s);j=0;
		for(int i=0;s[i];j=tre[j][s[i++]!='a'])
			if(!tre[j][s[i]!='a'])tre[j][s[i]!='a']=++sz;
		ban[j]=1;
	}
	fail[tre[0][0]]=fail[tre[0][1]]=0;deque<int>q;
	if(tre[0][0])q.emplace_back(tre[0][0]);
	if(tre[0][1])q.emplace_back(tre[0][1]);
	for(int i;q.size();)
	{
		i=q.front();q.pop_front();ban[i]|=ban[fail[i]];
		if(tre[i][0])fail[tre[i][0]]=tre[fail[i]][0],
			q.emplace_back(tre[i][0]);
		else tre[i][0]=tre[fail[i]][0];
		if(tre[i][1])fail[tre[i][1]]=tre[fail[i]][1],
			q.emplace_back(tre[i][1]);
		else tre[i][1]=tre[fail[i]][1];
	}
	for(int i=0;i<=sz;++i)if(!ban[i])
		++a.a[i][tre[i][0]],++a.a[i][tre[i][1]];
	ans.a[0][0]=1;
	for(;n;n>>=1,a*=a)if(n&1)ans*=a;
	for(int i=0;i<=sz;++i)if(!ban[i])sum=(sum+ans.a[0][i])%mod;
	printf("%d",sum);
}
```

---

### 题解 8：题解：AT_abc305_g [ABC305G] Banned Substrings

- 作者：xjsmsms（UID 723205）
- 发布时间：2026-06-02 20:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y1ab11el

题面转化一下就是给你 $m$ 个模式串，给你文本串的长度 $n$，让你求有多少种文本串，满足文本串中不包含任何一个模式串。

这个问题一眼是 ACAM 问题。套路地，我们建出来 ACAM 设 $dp_{i,j}$ 表示当前考虑了文本串 $i$ 个位置，后缀对应在 trie 树上的节点编号是 $j$，转移只能用填表法。$dp_{i,u} = \sum{dp_{i-1,v}}$，其中 $v$ 是 trie 树上 $u$ 的下一个节点。但是 $n \le 10^{18}$，不可做。但是这个转移中 $dp_{i-1,v}$ 与 $dp_{i,u}$ 是线性相关的。加上模式串的长度最多为 $126$ 且只有两种字符，这告诉我们 trie 树的总结点数量最多为 $127$，于是我们想到矩阵快速幂优化 dp。

具体地，考虑初始情况时 $f_0 = \begin{bmatrix} 1 & 0 & 0 & \dots & 0 \end{bmatrix}$，转移一次就是 $f_1 = f_0 \times \text{A}$，其中 $\text{A}$ 是转移矩阵。答案就是 $f_n = f_0 \times \text{A}^n$。

那么转移矩阵 $\text{A}$ 怎么推呢。定义 $\text{A}$ 是一个 $M \times M$ 大小的矩阵（$M$ 是 trie 树最大结点个数）。然后 $\text{A}_{u,v} = k$ 表示从 $u$ 到 $v$ 一共有 $k$ 种合法的方案，即不包含任何一个模式串的方案数。计算 $\text{A}$ 的时候，枚举 $u$ 和下一个节点 $v$，然后判断在 trie 树上打没打过标记就行了。

时间复杂度是 $O(M^3 \log N)$。

```cpp
#include<bits/stdc++.h>
#define ll long long 
#define rep(i,a,n) for(int i = (a);i<=(n);++i)
#define endl '\n'

using namespace std;

template<typename T>inline void read(T &x){
	char c = getchar();
	short int t = 1;x = 0;
	for(;!isdigit(c);c = getchar())if(c == '-')t=-1;
	for(;isdigit(c);c = getchar())x = (x<<1) + (x<<3) + (c^48);
	x*=t;
}

const int N = 200,mod = 998244353;

ll n = 0;
int k = 0,trie[N][3],fail[N],tot = 0;
bool vis[N];
char t[N];

int gt(char c){
	return c - 'a' + 1;
}

void ins(char *t){
	int p = 0,len = strlen(t+1);
	rep(i,1,len){
		int ch = gt(t[i]);
		if(trie[p][ch] == 0){
			trie[p][ch] = ++tot;
		}
		p = trie[p][ch];
	}
	vis[p] = 1;
}

void bd(){
	queue<int> q;
	rep(i,1,2){
		if(trie[0][i]){
			q.push(trie[0][i]);
			fail[trie[0][i]] = 0;
		}
	}
	while(!q.empty()){
		int u = q.front();
		q.pop();
		rep(i,1,2){
			int v = trie[u][i];
			if(v){
				fail[v] = trie[fail[u]][i];
				q.push(v);
				vis[v] |= vis[fail[v]];
			}else{
				trie[u][i] = trie[fail[u]][i];
			}
		}
	}
}
struct mat{
	ll res[N][N];
	mat(){
		memset(res,0,sizeof res);
	}
	void init(){
		rep(i,0,tot) res[i][i] = 1;
	}
};

mat mul(mat &a,mat &b){
	mat c;
	rep(i,0,tot){
		rep(j,0,tot){
			rep(k,0,tot){
				c.res[i][j] = (c.res[i][j] + a.res[i][k]*b.res[k][j]) % mod;
			}
		}
	}
	return c;
}

mat ksm(mat a,ll b){
	mat res;
	res.init();
	while(b){
		if(b & 1){
			res = mul(res,a);
		}
		a = mul(a,a);
		b>>=1;
	}
	return res;
}

signed main(){
	read(n);read(k);
	rep(i,1,k){
		scanf(" %s",t+1);
		ins(t);
	}
	bd();
	
	mat a;
	rep(u,0,tot){
		if(vis[u]) continue;
		rep(i,1,2){
			int v = trie[u][i];
			if(vis[v]) continue;
			a.res[u][v]++;
		}
	}	
	
	mat ans = ksm(a,n);
	ll cnt =0 ;
	rep(i,0,tot){
		if(vis[i]) continue;
		cnt = (cnt + ans.res[0][i]) % mod;
	}
	cout <<cnt<<endl;	
	return 0;
}

/*
我们要知道的是 n<=15 可以考虑状压，n 特别大 m <= 300 可以考虑矩阵快速幂。

这道题 m 是上界粗略估算 800 是不合理的，因为只有 a 和 b 两个字符，极限树高也就是 127.
开了过高的数组，会在编译的时候，刚把 ksm 和 mat 两个函数放入运行栈，直接爆栈内存了。
*/
```

---

### 题解 9：题解：AT_abc305_g [ABC305G] Banned Substrings

- 作者：MixxxxTion（UID 1575461）
- 发布时间：2026-09-27 12:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nztpw6g1

第一眼看到 $10^{18}$ 次已经猜到矩阵快速幂了，然后发现只有 `a` 和 `b`，那后 $6$ 位就会有 $64$ 种情况，发现 $64^3 \cdot \log_210^{18}$ 显然不会超时，然后哦开始推式子。

其实式子也是显然的，设从 $x$ 转移到 $y$，这里 $x$ 和 $y$ 指添加字符前后 $6$ 位压缩成整数（显然在 $[0,63]$之间），然后值为 $1$ 的条件就是 $x$ 和 $y$ 都不能包含不合法的，并且 $x>>1$（$x$ 的前 $5$ 位）和 $y\&31$（$y$ 的后 $5$ 位）必须一样，其余的值为 $0$。

最后记得 $n\le 5$ 时直接暴力即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,q,b[64];
string s[135],c[64]={
    "aaaaaa","aaaaab","aaaaba","aaaabb","aaabaa","aaabab","aaabba","aaabbb",
    "aabaaa","aabaab","aababa","aababb","aabbaa","aabbab","aabbba","aabbbb",
    "abaaaa","abaaab","abaaba","abaabb","ababaa","ababab","ababba","ababbb",
    "abbaaa","abbaab","abbaba","abbabb","abbbaa","abbbab","abbbba","abbbbb",
    "baaaaa","baaaab","baaaba","baaabb","baabaa","baabab","baabba","baabbb",
    "babaaa","babaab","bababa","bababb","babbaa","babbab","babbba","babbbb",
    "bbaaaa","bbaaab","bbaaba","bbaabb","bbabaa","bbabab","bbabba","bbabbb",
    "bbbaaa","bbbaab","bbbaba","bbbabb","bbbbaa","bbbbab","bbbbba","bbbbbb"
};//后6位的所有情况
struct node{
    int f[64][64];
    node(){
        for(int i=0;i<64;i++){
            for(int j=0;j<64;j++){
                f[i][j]=0;
            }
        }
    }
    friend node operator*(node a,node b){//矩阵乘法
        node res;
        for(int i=0;i<64;i++){
            for(int j=0;j<64;j++){
                for(int k=0;k<64;k++){
                    res.f[i][j]=(res.f[i][j]+a.f[i][k]*b.f[k][j])%998244353;
                }
            }
        }
        return res;
    }
}ans,f;
node mi(node x,int y){//矩阵快速幂
    node ans;
    for(int i=0;i<64;i++)ans.f[i][i]=1;
    while(y){
        if(y&1)ans=ans*x;
        x=x*x;
        y>>=1;
    }
    return ans;
}
int dfs(int x,string res){//暴力
    for(int i=1;i<=q;i++){
        if(res.find(s[i])!=-1)return 0;
    }
    if(x>n)return 1;
    return dfs(x+1,res+"a")+dfs(x+1,res+"b");
}
signed main(){
    cin>>n>>q;
    for(int i=0;i<64;i++)b[i]=1;
    if(n<=5){//n<=5时直接暴力算
        for(int i=1;i<=q;i++)cin>>s[i];
        cout<<dfs(1,"");
        return 0;
    }
    while(q--){
        string s;
        cin>>s;
        for(int i=0;i<64;i++){
            if(c[i].find(s)!=-1)b[i]=0;//找得到，说明不合法
        }
    }
    for(int i=0;i<64;i++){
        ans.f[0][i]=b[i];
    }
    for(int i=0;i<64;i++){
        for(int j=0;j<64;j++){
            if(b[i]&&b[j]&&(i>>1)==(j&31))f.f[i][j]=1;//匹配并且双方都合法
        }
    }
    ans=ans*mi(f,n-6);
    int res=0;
    for(int i=0;i<64;i++)res+=ans.f[0][i];
    cout<<res%998244353;
    return 0;
}
```
:::

---

### 题解 10：题解：AT_abc305_g [ABC305G] Banned Substrings

- 作者：a1a2a3a4a5（UID 658008）
- 发布时间：2025-10-03 20:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wjyfh1v8

[更好的阅读体验](https://www.cnblogs.com/a1a2a3a4a5/p/19124997)

$f_{i,a/b,a/b,a/b,a/b,a/b}$：$i$ 长度的字符串，且最后五个顺次的字符为这些 $a/b$ 的方案数。

转移可以直接枚举 $s_i$，发现转移只与后五位有关，直接上个矩乘就完了。

初始化跑暴力 dfs。

从刷表角度构造矩阵即可。~~自己推。~~

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
void xie(int x,int shen=1)
{
	if(shen>6) return ;
	xie(x/2,shen+1);
	putchar('0'+x%2);
	if(shen==1) putchar('\n');
}
const int QAQ=130,ovo=33;
const ll mo=998244353;
string s[QAQ];
ll n;
int a[QAQ][8],m,len[QAQ],xian;
int ya[QAQ],no[9][QAQ];
int jie(int xian,int l,int r)
{
	xian>>=(l-1);
	
	xian&=((1<<(r-l+1))-1);//
	return xian;
}
int bx[QAQ];
void yln()
{
	for(int s=0;s<(1<<6);s++)
	{
		int emm=1;
		for(int l=1;l<=6&&emm;l++)
			for(int r=l;r<=6&&emm;r++)
				if(no[r-l+1][jie(s,l,r)]) emm=0;
		if(!emm) bx[s]=1;
//		,xie(s);
	}
}
int f[8][QAQ],U;
void dfs(int x,int xian)
{
//	cout<<x<<'\n';
	int emm=1;
	for(int l=1;l<=x-1&&emm;l++)
		for(int r=l;r<=x-1&&emm;r++)
			if(no[r-l+1][jie(xian,l,r)]) emm=0;
//	if(!emm) cout<<"wocao";
	f[x-1][xian]+=emm;
	if(x>5) return ;
	
	xian<<=1;
	xian&=U;
	dfs(x+1,xian|1);
	dfs(x+1,xian);
}
#define jia(x,y) (x=((x)+(y))%mo)
vector<int> to[ovo];
struct xxx
{
	ll jz[ovo][ovo];
	void csh()
	{
		for(int i=0;i<=31;i++)
			for(int j=0;j<=31;j++)
				jz[i][j]=0;
	}
	void dw()
	{
		csh();
		for(int i=0;i<=31;i++)
			jz[i][i]=1;
	}
} zy,nw;
xxx operator *(xxx a,xxx b)
{
	xxx c;c.csh();
	for(int i=0;i<=31;i++)
		for(int j=0;j<=31;j++)
			for(int k=0;k<=31;k++)
				jia(c.jz[i][j],a.jz[i][k]*b.jz[k][j]);
	return c;
}
xxx ksm(xxx x,ll k)
{
	xxx da;
	da.dw();
	for(;k;k/=2,x=x*x) if(k%2==1) da=da*x;
	return da;
}
void roxy()
{
	zy.csh();
	for(int i=0;i<=31;i++)
		for(int v:to[i])
			zy.jz[i][v]=1;
	for(int i=0;i<=31;i++) nw.jz[0][i]=f[5][i];
//	,cout<<f[5][i]<<" ";
}
signed main()
{
//	freopen("shuju.in","r",stdin);
//	freopen("wode.out","w",stdout);
	cin>>n>>m;
	for(int i=0;i<5;i++) U|=(1<<i);
	for(int i=1;i<=m;i++) cin>>s[i],len[i]=s[i].size();
	for(int i=1;i<=m;i++)
	{
		for(int j=1;j<=len[i];j++)
		{
			a[i][j]=s[i][j-1]-'a';
			ya[i]=(ya[i]<<1);
			if(s[i][j-1]=='b') ya[i]|=1;
		}
		no[len[i]][ya[i]]=1;
	}
	dfs(1,0);
	yln();
	
	for(int s=0;s<32;s++)
	{
		if(!bx[(s<<1)|1]) to[s].push_back(((s<<1)&U)|1);
		if(!bx[s<<1]) to[s].push_back(((s<<1)&U));
	}
	if(n<=4)
	{
		int ans=0;
		for(int s=0;s<32;s++) jia(ans,f[n][s]);
		cout<<ans;
		return 0;
	}
//	for(int i=1;i<=n;i++) cout<<
	
	roxy();
	nw=nw*ksm(zy,n-5);
	
	int ans=0;
	for(int s=0;s<32;s++) jia(ans,nw.jz[0][s]);
	cout<<ans;
	return 0;
}
```

---

