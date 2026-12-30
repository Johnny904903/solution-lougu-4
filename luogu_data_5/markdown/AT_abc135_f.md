# AT_abc135_f [ABC135F] Strings of Eternity

- 难度：提高+/省选−（difficulty=5）
- 标签：字符串, 图论建模, 哈希 hashing
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc135_f

## 题目描述

给定两个由小写英文字母组成的字符串 $s$ 和 $t$。请判断满足下述条件的非负整数 $i$ 的个数是否有限，如果有限，请求出满足条件的 $i$ 的最大值。

- 存在某个非负整数 $j$，使得将 $t$ 连续连接 $i$ 次得到的字符串，是将 $s$ 连续连接 $j$ 次得到的字符串的子串。

## 输入格式

输入以以下格式从标准输入读入。

> $s$ $t$

## 输出格式

如果满足条件的非负整数 $i$ 的个数有限，则输出满足条件的 $i$ 的最大值；如果有无穷多个满足条件的 $i$，则输出 $-1$。

## 样例

### 样例输入 #1

```text
abcabab
ab
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
aa
aaaaaaa
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
aba
baaab
```

### 样例输出 #3

```text
0
```

## 提示

## 注释

- 若字符串 $a$ 是字符串 $b$ 的子串，意味着存在整数 $x$（$0 \leq x \leq |b| - |a|$），对于任意整数 $y$（$1 \leq y \leq |a|$），都有 $a_y = b_{x+y}$。
- 对于任意字符串，将其连接 $0$ 次得到的字符串视为空字符串。根据上述定义，空字符串是任意字符串的子串。因此，对于任意两个字符串 $s$ 和 $t$，$i = 0$ 一定满足题目中的条件。

## 约束

- $1 \leq |s| \leq 5 \times 10^5$
- $1 \leq |t| \leq 5 \times 10^5$
- $s$ 和 $t$ 均由小写英文字母组成。

## 样例解释 1

将 $t$ 连续连接 $3$ 次得到的字符串 `ababab`，是将 $s$ 连续连接 $2$ 次得到的字符串 `abcabababcabab` 的子串，因此 $i = 3$ 满足条件。而将 $t$ 连续连接 $4$ 次得到的字符串 `abababab`，无论将 $s$ 连接多少次，都不会作为其子串出现，因此 $i = 4$ 不满足条件。同理，任意大于等于 $5$ 的整数也不满足条件。因此，满足条件的非负整数 $i$ 的个数是有限的，其最大值为 $3$。

## 样例解释 2

对于任意非负整数 $i$，将 $t$ 连续连接 $i$ 次得到的字符串，都是将 $s$ 连续连接 $4i$ 次得到的字符串的子串。因此，满足条件的非负整数 $i$ 有无穷多个。

## 样例解释 3

如注释所述，$i = 0$ 一定满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解 AT4819 【[ABC135F] Strings of Eternity】

- 作者：MikukuOvO（UID 208081）
- 发布时间：2020-03-08 20:37
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/meh17xk1

如果$|S|>|T|$，不难发现只要将$S$倍长，那么最长重复子串就一定在$SS$中，否则就一定是无穷，找这个可以通过$hash$来实现，否则我们将$S$倍长到$T$的两倍即可，实现时为了方便判断无穷需要多倍长几遍。

```cpp
const int N=2e7+5;
const int base=131;
const ll mod=192608179;

string a,b;
int tag[N];
ll ha[N],hb[N],fac[N];

ll gethash(int x)
{
    if(x+b.size()>a.size()) return -1;
    return (ha[x+b.size()-1]-ha[x-1]*fac[b.size()]%mod+mod)%mod;
}
int main()
{
    fio();
    cin>>a>>b;
    while(a.size()<b.size()*2) a=a+a;
    a=a+a,a=a+a,a=a+a;
    fac[0]=1,ha[0]=a[0]-'a',hb[0]=b[0]-'a';
    for(int i=1;i<a.size();++i) fac[i]=fac[i-1]*base%mod;
    for(int i=1;i<a.size();++i) ha[i]=(ha[i-1]*base%mod+a[i]-'a')%mod;
    for(int i=1;i<b.size();++i) hb[i]=(hb[i-1]*base%mod+b[i]-'a')%mod;
    for(int i=0;i<a.size();++i) tag[i]=hb[b.size()-1]==gethash(i);
    int ans=0;
    for(int i=a.size()-b.size();i>=0;--i) if(tag[i]) tag[i]+=tag[i+b.size()],ans=max(ans,tag[i]);
    if(ans+1>=a.size()/b.size()) print(-1);
    else print(ans);
    end();
}
```

---

### 题解 2：qwq

- 作者：极寒神冰（UID 115779）
- 发布时间：2021-03-03 13:57
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/p6xkciq9

(不知道为什么在后台公式炸了前台就没事

(这里字符串默认第一个位置从$0$开始)

简化一下题意:$t$在$s'$中连续出现的最大次数是多少,其中$s'$是字符串$s$的无限重复.

对于$0$到$\left |s\right|-1$的每一个整数$i-1$,假设我们已经知道$s'$子串第$i$个字符到第$i+\left| t \right|-1$个字符是否等于$t$ ( $match_i=1$代表匹配上).然后可以直接通过模拟在$O(\left|s\right|)$中找到答案.

因为$s'$是具有周期性的.用图论的术语来说,答案是有向图的最长路径:

- 这张图有 $\left|s\right|$ 个顶点,分别称作 $0,1,\cdots,\left|s\right|-1$ 
- 该图具有有向边 $i \to (i+ \left| t \right| ) \bmod \left|s \right| \mbox{if }  match_i =1$ .否则没有边.

剩下的任务是求出所有的 $match_0,\cdots ,match_{\left|s\right|-1}$ .显然不能naive的暴力比较$s'$和$t$,这样最坏复杂度是$O((|s|+|t|)\times |t|)$.当然事实上有很多算法可以在线性时间解决这个问题

[KNP algorithm(a link to Wikipedia article)](https://en.wikipedia.org/wiki/Knuth%E2%80%93Morris%E2%80%93Pratt_algorithm)

[Z algorithm (A link to GeeksforGeeks article)](https://www.geeksforgeeks.org/z-algorithm-linear-time-pattern-searching-algorithm/)

(事实上你谷也有 [【模板】KMP字符串匹配](https://www.luogu.com.cn/problem/P3375),[【模板】扩展 KMP（Z 函数）](https://www.luogu.com.cn/problem/P5410)

否则，你还可以使用 $hash$ 解决,但是注意不要用自然溢出,否则将会被卡.推荐模数为 $10^{16}+61$ 

以上大部分翻译自官方题解.

附上菜鸡的代码

```
signed main()
{
	scanf("%s%s",s+1,t+1);
	n=strlen(s+1),m=strlen(t+1);
	for(;n<(m<<1);cpy(s+1+n,s+1,n),n<<=1); 
	cpy(s+1+n,s+1,n),n<<=1;
	for(int i=2,j=0;i<=m;i++)
	{
		while(j&&t[i]!=t[j+1]) j=nxt[j];
		if(t[i]==t[j+1]) j++;
		nxt[i]=j;
	}
	for(int i=1,j=0;i<=n;i++)
	{
		while(j&&s[i]!=t[j+1]) j=nxt[j];
		if(s[i]==t[j+1]) j++;
		if(j==m) {
			tmp[i]=tmp[i-m]+1;
			ckmax(ans,tmp[i]);
		}
	}
	if(ans>=n/m-1) puts("-1");
	else printf("%lld\n",ans);
}
```

---

### 题解 3：题解：AT_abc135_f [ABC135F] Strings of Eternity

- 作者：Bc2_Ch1ckenPr1nce（UID 814343）
- 发布时间：2026-10-13 19:25
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/9i9ejdt3

Just For Fun：这是我给出题意简述的极少数题目。

## Brief

给定两个由小写字母组成的字符串 $s, t$。

令 $s^{\infty}$ 表示将 $s$ 重复无穷次得到的字符串，$t^i$ 表示将 $t$ 重复 $i$ 次得到的字符串。

求最大的非负整数 $i$，使得 $t^i$ 是 $s^{\infty}$ 的子串。

如果这样的 $i$ 有无穷多个，输出 $-1$。

## Solution

令 $n = |s|$，$m = |t|$。

在 $s^{\infty}$ 中找 $t_i$ 就等价于在 $s^{\infty}$ 中找到一个起始位置，从这个位置开始能连续匹配 $t$ 共 $i$ 次。

对于每一个 $s$ 的位置 $u \in [0, n)$，容易得到若从 $u$ 开始能匹配一次 $t$，则下一次匹配的起始位置即为 $(u + m) \bmod n$。

不妨考虑图论建模：若从 $u$ 开始能匹配一次 $t$，则连一条 $u \to (u + m) \bmod n$ 的有向边。

如果此图存在一个环，则表明从环上某一个位置开始可以无限次匹配 $t$，此时满足条件的 $i$ 有无穷多个，输出 $-1$。

否则，容易证明图由若干条有向链组成（因为图中每个节点最多只有一条出边），根据匹配关系，答案就是图上的**最长链**。

最后，记得将 $s$ 重复拓展到足够长，建议是 $2n + 2m$。为了保证对于原始 $s$ 的每个起始位置 $u$ 及其后继位置 $(u + m) \bmod n$，都有足够的长度来检查长度为 $m$ 的子串是否等于 $t$，避免边界越界，所以保守地扩展到 $2n + 2m$。

## Code

简单讲一下代码实现。

**注意 $u$ 是 0-index。**

首先匹配的起始位置 $u$ 显然可以哈希维护。

记录状态 $\text{sta}_u = 0/1/2$ 来表示点 $u$ 未被访问/正在访问/已完成。

DP 状态：令 $f_i$ 表示从节点 $u$ 出发的最长匹配次数。

对每个未访问的节点 $u$，进行深度优先搜索：

如果遇到一个 $\text{sta}_u = 1$ 的点，就表明存在环，输出 $-1$。

如果 $\text{sta}_u = 2$，直接返回 $f_u$ 即可。

如果位置 $u$ 能匹配 $t$：若位置 $(u + m) \bmod n$ 也能匹配 $t$，那么表明能继续匹配下去，$f_u = 1 + \text{Dfs}((u + m) \bmod n)$。若位置 $(u + m) \bmod n$ 不能匹配 $t$，则匹配链条中断，$f_u = 1$。

这些做完之后记得标记 $\text{sta}_u = 2$。

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using ull = unsigned long long;

const int kMaxN = 5e6 + 20;
const ull kBase = 131, kMod = 998244353;

int n, m, on, ans, sta[kMaxN], f[kMaxN];
string s, t, os;
ull hash1[kMaxN], mul1[kMaxN], hash2[kMaxN], mul2[kMaxN];
bool match[kMaxN], no;

ull Get1(int l, int r) {
  return (hash1[r] - hash1[l - 1] * mul1[r - l + 1] % kMod + kMod) % kMod;
}

ull Get2(int l, int r) {
  return (hash2[r] - hash2[l - 1] * mul2[r - l + 1] % kMod + kMod) % kMod;
}

int Dfs(int u) {
  if (sta[u] == 1) {
    no = 1;
    return 0;
  }
  if (sta[u] == 2) {
    return f[u];
  }
  sta[u] = 1;
  int next = (u + m) % on;
  if (match[u + 1]) {
    if (match[next + 1]) {
      f[u] = 1 + Dfs(next);
    } else {
      f[u] = 1;
    }
  } else {
    f[u] = 0;
  }
  sta[u] = 2;
  return f[u];
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> s >> t, n = s.size(), m = t.size();
  on = n, os = s;
  for (; n < 2 * on + 2 * m; s += os, n += on);
  s = ' ' + s, t = ' ' + t;
  mul1[0] = 1;
  for (int i = 1; i <= n; ++ i) {
    mul1[i] = mul1[i - 1] * kBase % kMod;
    hash1[i] = (hash1[i - 1] * kBase % kMod + (s[i] - 'a')) % kMod;
  }
  mul2[0] = 1;
  for (int i = 1; i <= m; ++ i) {
    mul2[i] = mul2[i - 1] * kBase % kMod;
    hash2[i] = (hash2[i - 1] * kBase % kMod + (t[i] - 'a')) % kMod;
  }
  ull ht = Get2(1, m);
  for (int i = 1; i + m - 1 <= n; ++ i) {
    match[i] = (Get1(i, i + m - 1) == ht);
  }
  ans = 0;
  for (int i = 0; i < on; ++ i) {
    if (!sta[i]) {
      Dfs(i);
    }
    if (no) {
      break;
    }
  }
  if (no) {
    cout << "-1\n";
  } else {
    for (int i = 0; i < on; ++ i) {
      ans = max(ans, f[i]);
    }
    cout << ans << '\n';
  }
  return 0;
}
```

---

### 题解 4：题解：AT_abc135_f [ABC135F] Strings of Eternity

- 作者：zenith_once（UID 1125242）
- 发布时间：2025-10-31 20:56
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/9cbhj0bh

### sol
显然需要倍长字符串 $s$，令其至少长度为 $t$ 的两倍。利用哈希来判断那些相同。用一个数组来记录相同的位置再处理就行了。对于无限个解的情况在最后判断即可。
### code
码风不好，见谅。
```cpp
#include<bits/stdc++.h>
#define LL long long
#define int LL
#define rep(i,j,k) for(int i=j;i<=k;i++)
#define dow(i,j,k) for(int i=j;i>=k;i--)
using namespace std;
int read()
{
    int x=0,f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9')
	{
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9')
	{
        x=x*10+ch-'0';
        ch=getchar();
    }
    return x*f;
}
void write(int x)
{
    if(x<0)
	{
        putchar('-');
        x=-x;
    }
    if(x>9) write(x/10);
    putchar(x%10+'0');
}

const int N=1e7+5,p=131,mod=998244353;
string s,t;
int _pow[N],f[N];
int hs1,hs2[N];
int get(int l,int r)
{
	return ((hs2[r]-hs2[l-1]*_pow[r-l+1]%mod)%mod+mod)%mod; //警钟长鸣： 由于得到的可能是负数，要加上mod再模 
}
signed main()
{
	cin>>t>>s;
	int n=s.size();
	s=" "+s;
	t=t+t;
	while(2*s.size()>t.size()) t=t+t;
	t=t+t; // 倍长，为了以防万一多复制一边 
	int m=t.size();
	t=" "+t;
	_pow[0]=1;
	rep(i,1,m) _pow[i]=_pow[i-1]*p%mod;
	rep(i,1,n) hs1=(hs1*p+s[i])%mod;
	rep(i,1,m) hs2[i]=(hs2[i-1]*p%mod+t[i])%mod;//处理hash 
	rep(i,1,m)
	{
		int l=i,r=i+n-1;
		if(r>m) break;
		int hss=get(l,r);
		if(hss==hs1) f[i]=1;
	}
	int cnt=0,ans=0;
	rep(i,1,n)
	{
		int now=i;
		while(now<=m)
		{
			if(f[now]) cnt++;
			else ans=max(ans,cnt),cnt=0;
			now+=n;
		}
		ans=max(ans,cnt);
		cnt=0;
	}
	if(ans+1>=m/n) puts("-1"); //无解 
	else cout<<ans;
	return 0;
}
```

---

### 题解 5：题解：AT_abc135_f [ABC135F] Strings of Eternity

- 作者：MoLing_qwq（UID 710811）
- 发布时间：2025-04-29 20:09
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tw06bafk

题目大意：给定两个字符串 $s,t$。记 $f(s,x)$ 代表将 $x$ 个 $s$ 拼接得到的字符串。求最大的 $k$ 使得存在 $j$ 使 $f(t,k)$ 是 $f(s,j)$ 的子串。

首先固定 $k$ 时 $j$ 当然越大越好，因此可以不妨设 $j$ 趋近于无穷大，设这时的 $f(s,j)$ 为 $S$。

考虑此时 $t$ 在 $S$ 中的哪里作为子串出现，发现出现的位置每 $|s|$ 位就会循环一次。考虑找出这些位置，设为 $[l_i,r_i]$，则连边 $l_i\to r_i+1$（下标模 $|s|$）。

连边形成的图中，一条边对应 $t$ 在 $S$ 中的一次出现；一条长为 $k$ 的链对应 $t$ 在 $S$ 中的连续 $k$ 次出现；一个环对应 $t$ 循环地覆盖了 $S$。

于是答案就是这个图中的最长链的长度，这个容易求出。

现在只需找出：$t$ 在 $S$ 中的哪里作为子串出现。直接在无穷的 $S$ 中找肯定不行，但是可以在某个 $f(s,j)$ 中找。发现只要 $|f(s,j)|\ge |s|+|t|$ 就可以找全了。判断某个子串是否为 $t$ 只需要使用字符串哈希即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 1000009
int n,m;
char s[N],t[N];
#define ll long long
const ll bs=182376,md=998244353;
ll p[N],f[N],g;
#define w(l,r) ((f[r]-f[(l)-1]*p[(r)-(l)+1]%md+md)%md)
bool u[N],vis[N];int dp[N],ans;
void dfs(int p,int t){
	if(vis[p])return;
	vis[p]=1;
	if(u[p]){
		int nxt=(p+m-1)%n+1;
		if(nxt==t){puts("-1");exit(0);}
		dfs(nxt,t);
		dp[p]=dp[nxt]+1;
	}
	else dp[p]=0;
}
int main(){
	scanf("%s%s",s+1,t+1);
	for(n=1;s[n+1];++n);for(m=1;t[m+1];++m);
	for(int i=n+1;i<=n+m;++i)s[i]=s[(i-1)%n+1];
	p[0]=1;
	for(int i=1;i<=n+m;++i)p[i]=p[i-1]*bs%md,f[i]=(f[i-1]*bs+s[i])%md;
	for(int i=1;i<=m;++i)g=(g*bs+t[i])%md;
	for(int i=1;i<=n;++i)if(w(i,i+m-1)==g)u[i]=1;
	for(int i=1;i<=n;++i)dfs(i,i);
	for(int i=1;i<=n;++i)ans=max(ans,dp[i]);
	printf("%d\n",ans);
	return 0;
}
```

---

### 题解 6：AT_abc135_f 题解

- 作者：_zaa_（UID 716965）
- 发布时间：2023-11-17 08:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ldk2o9pg

## 解题思路
显然，这道题最开始我们需要倍长原字符串 $s$，让他的长度起码大于 $2\times M$ 这样可以避免判断不了`-1`、匹配数少了等情况。

不妨用 KMP 匹配一遍，看看 $S$ 中那些位置能和 $T$ 进行匹配，我们设当前位置是 $x$ 满足了匹配要求，则匹配数就应该是 $x-|T|$ 位子上的匹配数加上 $1$，可以记录一个 $dp$ 来存每个位置上的答案，特别的对于无解的情况就是我们的答案大于等于 $\frac {|S|}{|T|}-1$。 

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
inline int read(){
	int x=0,f=1;
	char ch;
	ch=getchar();
	while(ch<'0'||ch>'9'){
		if(ch=='-') f=-f;
		ch=getchar();
	}
	while(ch>='0'&&ch<='9'){
		x=x*10+(ch-'0');
		ch=getchar();
	}
	return x*f;
}
const int N=5014514;
int n;
bool flag[N];
char S[N],T[N],s[N];
int p[N];
int dp[N];
int ans=0;
signed main(){
	//freopen("AT_abc135_f.in","r",stdin);
	//freopen("zaa.out","w",stdout);
	scanf("%s%s",S+1,T+1);
	int N=strlen(S+1),M=strlen(T+1);
	int ggg=1;
	for(int i=1;i<=N;i++){
		s[i]=S[i];
	}
	while((ggg-5)*N<M*2){//倍长，多复制几遍，防止出问题
		ggg++;
		for(int i=1;i<=N;i++){
			s[i+(ggg-1)*N]=S[i];
		}
	}
	n=ggg*N;
	int j=0;
    for(int i=1;i<M;++i){
        while(j>0&&T[j+1]!=T[i+1])
			j=p[j];
        if(T[i+1]==T[j+1])
			++j;
		p[i+1]=j;
    }
    j=0;
    for(int i=0;i<n;++i){//KMP板子
        while(j>0&&T[j+1]!=s[i+1])
			j=p[j];
        if(T[j+1]==s[i+1])
			++j;
        if(j==M){
			flag[i-M+2]=1;
			j=p[j];
		}
    }
	for(int i=1;i<=M;i++){
	
		dp[i]=flag[i];
		ans=max(ans,dp[i]);
	}
	for(int i=M+1;i<=n;i++){//计算每个位置上的答案
		if(flag[i])dp[i]=dp[i-M]+1;
		ans=max(ans,dp[i]);
	}
	if(ans>=n/M-1)puts("-1");//判断无解条件
	else printf("%d\n",ans);
	return 0;
}
```

---

### 题解 7：论入门 OIer 如何沦落到暴力写挂

- 作者：EnofTaiPeople（UID 502410）
- 发布时间：2022-11-16 20:01
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/5hqcfpo9

### Part1 前言
显然我是入门 OIer，只会本题的大常数暴力做法。

显然这是一道水题，但我还是会暴力写挂。

真是沦落了！

### Part2 问题转化
首先，可能会出现 $|S|<|T|$ 的情况，我们需要将其补至 $|S|\ge|T|$，于是，$T$ 有两种情况：

1. $T$ 可以是两个 $S$ 拼起来的中间结果；
2. $T$ 是 $S$ 的子串。

由于有 1 的存在，我们需要将 $S$ 再复制一遍，查询 $T$ 的最大连续出现次数，记为 $res_1$。

然而，$T$ 可能会能进行进一步复制，这样的话，我们将 $S$ 在复制一遍，接在后面，记此时的答案为 $res_2$。

注意到 $S$ 复制了多次，可以证明，如果 $res_2>res_1$，则答案趋于 $+\infty$，这时需要输出 `inf`，否则，输出 $res_1$。

### Part3 具体实现
发现我们只需要求 $T$ 在 $S$ 中的最大连续出现次数，可以对 $S$ 建后缀自动机，然后在上面跳就可以了，如果发现节点为空，就说明该串已经不能在加一次了。

然而，后缀自动机的 $O(n|\sum|)$ 的空间有点寄，虽然也没有卡空间。

但是，我居然错了两处！一处连续状态转移的判定 `ln[y]+1==ln[t[y][p]]+1`，一处 `memset(t,0,sizeof(cnt));`，神奇的是，这样还只 `WA` 了一个点！

好了，其实改完之后是可以通过的：
```cpp
#include<icecream>
using namespace std;
string S,T,s;
const int N=8e6+6;好像空间卡得有点紧，但只有 900MB。
struct sfxatmt{suffix-automaton
    int t[N][28],f[N],ln[N],ls,cnt;
    sfxatmt(){ls=cnt=1;}
    void clear(){
        while(cnt){
            memset(t[cnt],0,sizeof(t[cnt]原来这里是“cnt”));
            f[cnt]=ln[cnt]=0,--cnt;
        }ls=cnt=1;
    }
    void append(int p){
        int x=++cnt,y,z,r;ln[x]=ln[ls]+1;
        for(y=ls;y&&!t[y][p];t[y][p]=x,y=f[y]);
        if(!y)f[x]=1;
        else if(ln[y]+1==ln[z=t[y][p]]原来这里有一个”+1“)f[x]=z;
        else{
            ln[r=++cnt]=ln[y]+1,f[r]=f[z];
            memcpy(t[r],t[z],sizeof(t[r]));
            while(y&&t[y][p]==z)t[y][p]=r,y=f[y];
            f[x]=f[z]=r;
        }ls=x;
    }
    int get(string &s){
        int x=1,res=-1;
        while(x){
            ++res;
            for(char c:s)x=t[x][c-'a'+1];
            在后缀自动机上跳状态，x=0 就结束
        }return res;
    }
}A;
int r1,r2;
int main(){
    ios::sync_with_stdio(false);
    cin>>S>>T;
    if(S.size()<T.size()){
        for(s=S;s.size()<T.size();s+=S);
        不停地复制！不停地复制！不停地复制！不停地复制！不停地复制！
    }else S+=S;
    S+=S;
    for(char c:S)A.append(c-'a'+1);
    r1=A.get(T),S+=S,A.clear();
    for(char c:S)A.append(c-'a'+1);
    r2=A.get(T);
    if(r2>r1)puts("-1");
    else printf("%d\n",r1);
    return 0;
}
```

---

### 题解 8：题解：AT_abc135_f [ABC135F] Strings of Eternity

- 作者：haokai_luo（UID 1188089）
- 发布时间：2026-10-14 08:40
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/mqkzkcl1

### **思路**

1. 因为题面不对 $j$ 做限制，问题转化为求最大的 $i$ 使得 $t$ 连续 $i$ 次是 $s$ 连续无限次的子串。
2. 令 $ss$ 表示 $s$ 重复若干次的字符串，显然当 $|ss|>|s|+|t|$ 时，可以表示出 $t$ 位于 $s$ 任意下标时的子串。
3. 枚举下标 $i$ 作为 $t$ 的起点，如果发现 $t$ 与 $ss$ 的子串相同（用哈希比较），将 $i$ 与 $i+|t|$ 连单向边。
4. 跑拓扑求最长链即可，如果有环，说明可以重复无限次，输出 $-1$。
5. 这题卡自然溢出，要换一个模数。
6. 时间复杂度：$O(|s|+|t|)$。

### **代码**

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,ans,u,v,idx,dp[2000005],in[2000005];//因为复制了字符串，所以多开一点数组 
bool vis[2000005];
const long long base=131,mod=998244353;
long long hashing,hs[2000005],pw[2000005];
string s="",tt,t;
vector<int> ve[2000005];
queue<int> qu;
long long get(int l,int r){
	return ((hs[r]-hs[l-1]*pw[r-l+1]%mod)%mod+mod)%mod;//要处理负数的情况 
}
long long re_get(int l1,int r1,int l2,int r2){
	return (get(l1,r1)*pw[r2-l2+1]%mod+get(l2,r2))%mod;
}
void topo(){
	for(int i=1;i<=n;i++){
		if(!in[i]){
			qu.push(i);
		}
	}
	while(qu.size()){
		u=qu.front();
		qu.pop();
		for(int i=0;i<ve[u].size();i++){
			v=ve[u][i];
			dp[v]=max(dp[v],dp[u]+1);//更新最长链 
			in[v]--;
			if(!in[v]){
				qu.push(v);
			}
		}
	}
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>tt>>t;
	while(s.size()<tt.size()+t.size()){
		s+=tt;//复制字符串 
	}
	n=s.size();
	m=t.size();
	s=" "+s;
	t=" "+t;
	pw[0]=1;
	for(int i=1;i<=n;i++){
		hs[i]=(hs[i-1]*base+s[i])%mod;//哈希 
		pw[i]=(pw[i-1]*base)%mod;
	}
	for(int i=1;i<=m;i++){
		hashing=(hashing*base+t[i])%mod;//字符串 t 的哈希值 
	}
	for(int i=1;i<=n;i++){//也可以枚举 ss 的下标 
		idx=i;
		if(idx+m-1<=n){
			if(get(idx,idx+m-1)==hashing){
				idx=idx+m;
				if(idx>n){
					idx-=n;
				}
			}
		}else{
			if(re_get(idx,n,1,m-(n-idx+1))==hashing){
				idx=idx+m;
				if(idx>n){
					idx-=n;
				}
			}
		}
		if(idx!=i){
			vis[i]=1;
			ve[i].push_back(idx);//建图 
			in[idx]++;
		}
	}
	topo();//拓扑排序 
	for(int i=1;i<=n;i++){
		if(in[i]){//入度没有消除 -> 没有进入队列 -> 有环 
			cout<<-1;
			return 0;
		}
	}
	for(int i=1;i<=n;i++){
		ans=max(ans,dp[i]);
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 9：题解：AT_abc135_f [ABC135F] Strings of Eternity

- 作者：Segment_Furina（UID 679775）
- 发布时间：2024-04-05 22:34
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/tssmqpvz

[原题链接](https://www.luogu.com.cn/problem/AT_abc135_f)

### 简要题意

给定字符串 $s,t$，求最大整数 $k$，使 $t$ 首尾相接复制 $k$ 次是 $s$ 首尾相接复制无穷次的子串，若 $k$ 是无穷大则输出 $-1$。

### Solution

以下字符串下标均以 $0$ 开头。

设初始时 $s$ 长度为 $n$，$t$ 长度为 $m$。

首先我们先将 $s$ 复制一遍接在结尾，然后不断重复直到长度达到 $m$ 的两倍。

然后用滚动哈希遍历一遍 $s$ 所有开头下标在 $0\sim n-1$ 之间且长度为 $m$ 的子串，对于每个 $s_{i\sim i+m-1}$ 等于 $t$ 的 $i$，标记 $tag_i=1$。

具体的滚动哈希请见代码。注意：哈希不要 unsigned long long 自然溢出，会被毒瘤的 atcoder 卡掉。

然后我们就是要求一个最长的序列 $p$，使得对于所有 $i\geq 2$，有 $p_i-p_{i-1}\equiv m\pmod n$，且 $tag_{p_i}$ 和 $tag_{p_{i-1}}$ 都为 $1$。

我们可以对于所有满足上述条件的 $p_i$ 和 $p_{i-1}$ 之间连一条边（$p_{i-1}$ 连向 $p_i$）。显然，最终会形成若干条链和若干个环组成。如果出现环，则答案为 $-1$，否则为最长的链长。

### AC Code
```c++
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5,mod=998244353;
string s,t;
int n,m,ans=0,Next[N],sum=0,c=0;
long long p=1,h1=0,h2=0;
bool tag[N],isHead[N],vis[N];
int main(){
	cin>>s>>t;
	n=s.size(),m=t.size();
	while(s.size()<m*2)s+=s;
	s+=s;
	for(int i=0;i<m;++i)h1=(h1*131+s[i])%mod;
	for(int i=0;i<m;++i)h2=(h2*131+t[i])%mod;
	for(int i=1;i<m;++i)p=p*131%mod;
	if(h1==h2)tag[0]=1,c++;
	for(int i=1;i<n;++i){
		h1=(h1-p*s[i-1]%mod+mod)%mod,h1=(h1*131+s[i+m-1])%mod;
		if(h1==h2)tag[i]=1,c++;
	}
	for(int i=0;i<n;++i)Next[i]=-1;
	for(int i=0;i<n;++i)
		if(!vis[i]&&tag[i]){
			isHead[i]=1;
			for(int j=i,pre=-1;tag[j];pre=j,j=(j+m)%n){
				if(pre!=-1)Next[pre]=j,isHead[j]=0;
				if(vis[j])break;
				vis[j]=1;
			}
		}
	for(int i=0;i<n;++i)
		if(isHead[i]){
			int cnt=0;
			for(int j=i;j!=-1;j=Next[j])cnt++;
			ans=max(ans,cnt),sum+=cnt;
		}
	if(sum<c)ans=-1;
	cout<<ans;
	return 0;
}
```

---

### 题解 10：AT_abc135_f

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-08-20 15:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qeb1m77r

串串结合简单图论建模的好题。
## 做法
首先 $s$ 循环的次数不重要，即认为是在一个无线循环的 $s$ 上。$t$ 在 $s$ 上一共有 $|s|$ 个本质不同的起点，从一个起点 $i$ 出发，$[i,i+|t|-1]$ 的部分如果与 $t$ 完全相同则说明可以从起点 $i$ 到起点 $(i+|t|-1)\bmod |s|+1$。

![](https://cdn.luogu.com.cn/upload/image_hosting/uqhb2g85.png)

如图，从蓝色格子出发接下来 $|t|$ 个格子完全相同。然后对于红色格子，它可以是从蓝色格子匹配完后 $t$ 的循环次数 $+1$ 继续匹配。然后从 $i$ 向 $(i+|t|-1)\bmod |s|+1$ 连边建图。如果不是 DAG 说明出现环则存在无线匹配的方案，输出 $-1$。否则在图上找到最长路，最长路最后一个节点表示从此后无法在匹配所以答案是最长路长度 $-1$。

判断区间是否相同直接前缀和然后哈希即可。
## 代码
::::success[Accepted code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e6+10;
const int mod=19491001;
const int B=131;
const int BB=1331;
int mypow(int a,int k)
{
	if(k==0)return 1;
	int res=a;k--;
	while(k)
	{
		if(k&1)res=(res*a)%mod;
		a=(a*a)%mod;
		k>>=1;
	}
	return res;
}
string s,t,ss;
int p[N],pp[N],n,m;
int ind[N],f[N];
vector<int>G[N];
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>s>>t;n=s.size();
	ss=s+s;
	while(ss.size()<2*t.size())ss+=s; 
	for(int i=1;i<=ss.size();i++)
	{
		p[i]=ss[i-1]-'a'+1;
		pp[i]=ss[i-1]-'a'+1;
		p[i]+=p[i-1]*B%mod;p[i]%=mod;
		pp[i]+=pp[i-1]*BB%mod;pp[i]%=mod;
	}
	int xx=0,yy=0;
	for(auto v:t)
	{
		xx=xx*B%mod;
		yy=yy*BB%mod;
		xx+=(v-'a'+1);
		yy+=(v-'a'+1);
		xx%=mod;
		yy%=mod;
	}
	for(int l=1;l<=n;l++)
	{
		int r=l+t.size()-1;
		int x=p[r]-(p[l-1]*mypow(B,r-l+1)%mod);
		int y=pp[r]-(pp[l-1]*mypow(BB,r-l+1)%mod);
		
		x=(x%mod+mod)%mod;
		y=(y%mod+mod)%mod;
		if(x==xx&&y==yy)
		{
			G[l].push_back(r%n+1);
			ind[r%n+1]++;
		}
	}
	queue<int>q;
	int ans=0,cnt=n;
	for(int i=1;i<=n;i++)if(!ind[i])q.push(i);
	while(q.size())
	{
		int u=q.front();q.pop();
		f[u]++;
		cnt--;
		ans=max(ans,f[u]);
		for(auto v:G[u])
		{
			ind[v]--;
			f[v]=max(f[v],f[u]);
			if(!ind[v])q.push(v); 
		}
	}
	ans--;
	if(cnt)ans=-1;
	cout<<ans;
    return 0;
}
```
::::

---

### 题解 11：AT_abc135_f [ABC135F] Strings of Eternity

- 作者：_Yonder_（UID 696078）
- 发布时间：2025-01-04 19:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/r7tf5vga

板子题。

先将 $s$ 补至 $|s|\ge|t|$。

子串有两种情况，一是两个 $s$ 拼起来的中间段，二是 $s$ 原本的子串。

于是将 $s$ 复制一遍，求此时答案。具体的，从后往前跑哈希，当与 $t$ 匹配成功时 $f_i=f_{i+|t|}+1$，答案即为最大的 $f_i$。

对于判断无穷，我们将 $s$ 再复制一遍，若是答案变大了即为无穷。

---

