# AT_abc450_e [ABC450E] Fibonacci String

- 难度：提高+/省选−（difficulty=4）
- 标签：递归, 前缀和, Fibonacci 数列
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc450_e

## 题目描述

给定字符串 $X$ 和 $Y$，定义字符串序列 $S_1, S_2, \dots$ 如下：

- $S_1 = X$
- $S_2 = Y$
- 对于 $i \geq 3$，$S_i$ 为 $S_{i-1}$ 与 $S_{i-2}$ 的连接（按此顺序）。

对于每个 $i = 1, 2, \ldots, Q$，请回答下述问题。

问题：给定整数 $L_i, R_i$ 以及字符 $C_i$，请统计字符 $C_i$ 在 $S_{10^{18}}$ 的第 $L_i$ 个到第 $R_i$ 个字符中出现了多少次。

## 输入格式

输入通过标准输入给出，格式如下：

> $X\\ Y\\ Q\\ L_1\ R_1\ C_1\\ L_2\ R_2\ C_2\\ \vdots\\ L_Q\ R_Q\ C_Q$

## 输出格式

输出 $Q$ 行。  
第 $i$ 行输出字符 $C_i$ 在 $S_{10^{18}}$ 的第 $L_i$ 到第 $R_i$ 个字符中出现的次数。

## 样例

### 样例输入 #1

```text
a
b
6
2 7 a
1 3 b
3 7 b
1 9 c
1 1000000000000000000 b
1000000000000000000 1000000000000000000 a
```

### 样例输出 #1

```text
3
2
3
0
618033988749894848
1
```

## 提示

### 样例解释 1

$S_3, S_4, S_5$ 分别为 `ba`, `bab`, `babba`。

$S_{10^{18}}$ 是 `babbababbabba...`，第 2 到第 7 个字符包含了 3 个 `a`。

### 数据范围

- $X$ 和 $Y$ 是由小写英文字母组成的字符串，长度在 $1$ 到 $10^4$ 之间（包括 $1$ 和 $10^4$）。
- $1 \leq Q \leq 10^5$
- $1 \leq L_i \leq R_i \leq 10^{18}$
- $C_i$ 为小写英文字母。
- 所有给出的数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：miyachn（UID 1295276）
- 发布时间：2026-03-22 16:45
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/rhtjv208

## 题目大意  
定义 $S_1 = X$，$S_2 = Y$，$S_i = S_{i-1} + S_{i-2}$。给定 $L, R$ 和一个字符 $C$，求 $S_{10^{18}}$ 中区间 $[L, R]$ 内 $C$ 出现的次数。

## 解法  
由于 $S_i$ 的长度增长非常快，直接构造整个字符串显然不可行。我们可以利用递推关系：$S_i$ 的长度以及每个字符的出现次数都可以通过 $S_{i-1}$ 和 $S_{i-2}$ 递推得到。  

查询时采用递归处理：如果当前区间完全落在 $S_{i-1}$ 的范围内，就递归进入 $S_{i-1}$ 处理；否则，先累加 $S_{i-1}$ 的整段贡献，再对剩余部分递归到 $S_{i-2}$ 中处理。递归到底层 $S_1$ 或 $S_2$ 后直接统计即可。

:::success[AC Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll M=100;
ll cnt[M][26],len[M];
string x,y;
ll n,m,Q;
ll calc(int idx,ll pos,int ch){
	if(pos<=0) return 0;
	if(idx==1){
		ll res=0;
		for(ll i=0;i<min((ll)x.size(),pos);i++) if(x[i]-'a'==ch) res++;
		return res;
	}
	if(idx==2){
		ll res=0;
		for(ll i=0;i<min((ll)y.size(),pos);i++) if(y[i]-'a'==ch) res++;
		return res;
	}
	if(pos<=len[idx-1]) return calc(idx-1,pos,ch);
	else return cnt[idx-1][ch]+calc(idx-2,pos-len[idx-1],ch);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin>>x>>y;
	n=x.size(),m=y.size();
	len[1]=n,len[2]=m;
	int mxn=2;
	while(len[mxn]<1e18){
		mxn++;
		len[mxn]=len[mxn-1]+len[mxn-2];
	}
	for(int i=0;i<n;i++) cnt[1][x[i]-'a']++;
	for(int i=0;i<m;i++) cnt[2][y[i]-'a']++;
	for(int i=3;i<=mxn;i++)
		for(int c=0;c<26;c++)
			cnt[i][c]=cnt[i-1][c]+cnt[i-2][c];
	cin>>Q;
	while(Q--){
		ll l,r;
		char c;
		cin>>l>>r>>c;
		int ch=c-'a';
		ll ans=calc(mxn,r,ch)-calc(mxn,l-1,ch);
		cout<<ans<<endl;
	}
	return 0;
}
```
:::

---

### 题解 2：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：FantasySegmentTree（UID 766025）
- 发布时间：2026-03-23 14:08
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/h2qr14v8

首先是套路的 $L$ 到 $R$ 转化为 $ans_R - ans_{L-1}$。

我们注意到一个性质：当 $x > y \geq 2$ 时，$S_x$ 一定有一个前缀 $S_y$。

打表观察到到 $91$ 个字符串时，字符串的长度一定会超过 $10^{18}$，因此我们只需要考虑前 $90$ 个字符串即可。

又因为第一个性质，因此我们可以考虑二分出最后一个 $x_1$，使得 $|S_{x_1}|<R_i$，然后利用预处理出的信息统计答案，接着重复步骤寻找最后一个 $x_2$，使得 $|S_{x_2}| < R_i - |S_{x_1}|$，以此类推，直到剩余长度 $L \leq |S_1| + |S_2|$ 为止。这个时候就可以直接遍历剩余字符串并计算了。

代码如下。

```
#include <iostream>
using namespace std;

string s, t;

long long lens, lent, m, cnt[92][26], siz[92];

long long solve(long long x, char c) {
	if(x <= lens + lent) {
		long long cnt = 0;
		for(long long i = 0; i < min(x, lent); i++) if(t[i] == c) cnt++;
		if(x > lent) for(long long i = 0; i < x - lent; i++) if(s[i] == c) cnt++;
		return cnt;
	}
	long long l = 3, r = 91, ans = 0;
	while(l <= r) {
		long long mid = (l + r) >> 1;
		if(siz[mid] <= x) ans = mid, l = mid + 1;
		else r = mid - 1;
	}
	return cnt[ans][c - 'a'] + solve(x - siz[ans], c);
}

int main() {
	cin >> s >> t;
	lens = s.size(), lent = t.size();
	for(long long i = 0; i < lens; i++) {
		cnt[1][s[i] - 'a']++;
	}
	for(long long i = 0; i < lent; i++) {
		cnt[2][t[i] - 'a']++;
	}
	siz[1] = lens, siz[2] = lent;
	for(long long i = 3; i <= 91; i++) {
		for(long long j = 0; j < 26; j++) cnt[i][j] = cnt[i - 1][j] + cnt[i - 2][j];
		siz[i] = siz[i - 1] + siz[i - 2];

	}
	cin >> m;
	while(m--) {
		long long l, r;
		char tt;
		cin >> l >> r >> tt;
		cout << solve(r, tt) - solve(l - 1, tt) << endl; 
	}
}
```

---

### 题解 3：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：sLMxf（UID 752953）
- 发布时间：2026-03-22 14:23
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/poekqxep

首先最多遍历到 $88$ 层。

不妨定义 `solve(int n,int l,int r,int x)` 表示 $S_n$ 的 $[l,r]$ 中 $x$ 的出现次数。

如果 $n\le 2$ 可以使用前缀和。

考虑 $S_n$ 的组成，应该是 $S_{n-1}|S_{n-2}$。
- 如果 $[l,r]$ 都在左半边，即 $r\le len_{n-1}$，递归返回 `solve(n-1,l,r,x)`。
- 如果都在右半边（$l>len_{n-1}$），递归返回 `solve(n-2,l-len[n-1],r-len[n-1],x)`。
- 否则必然跨过中间，返回 `solve(n-1,l,len[n-1],x)+solve(n-2,1,r-len[n-1],x)`。

然而这么做显然是会 TLE 的，因为拆分可能将时间复杂度变为 $2^n$ 级别。

考虑添加这样一行优化：

```cpp
if(l==1&&r==len[n]) return dp[n][x];
```

其中，`dp[n][x]` 表示 $S_n$ 中 $x$ 的出现次数。

因为跨过中间后，左右便有一个端点确定了，如果再进行一次拆分，有一半可以直接计算，所以时间复杂度变成了 $O(n)$。

总时间复杂度 $O(qn)$。$n$ 是层数。
:::success[E]
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
int len[105],dp[105][30],cnt[3][100005][30];
int solve(int n,int l,int r,int x)
{
	if(l==1&&r==len[n]) return dp[n][x];
	if(n<=2) return cnt[n][r-1][x]-cnt[n][l-2][x];
	if(r<=len[n-1]) return solve(n-1,l,r,x);
	if(l>len[n-1]) return solve(n-2,l-len[n-1],r-len[n-1],x);
	return solve(n-1,l,len[n-1],x)+solve(n-2,1,r-len[n-1],x);
}
signed main()
{
	string x,y;
	cin>>x>>y;
	len[1]=x.size();
	len[2]=y.size();
	memset(cnt,0,sizeof cnt);
	for(int i=0;i<len[1];i++)
	{
		dp[1][x[i]-'a']++;
		for(int c=0;c<26;c++)
			cnt[1][i][c]=cnt[1][i-1][c];
		cnt[1][i][x[i]-'a']++;
	}
	for(int i=0;i<len[2];i++)
	{
		dp[2][y[i]-'a']++;
		for(int c=0;c<26;c++)
			cnt[2][i][c]=cnt[2][i-1][c];
		cnt[2][i][y[i]-'a']++;
	}
	int p;
	for(int i=3;i<=100;i++)
	{
		len[i]=len[i-1]+len[i-2];
		for(int c=0;c<26;c++)
			dp[i][c]=dp[i-1][c]+dp[i-2][c];
		if(len[i]>=1e18) {p=i;break;}
	}
	int q;
	cin>>q;
	while(q--)
	{
		int l,r;char k;
		cin>>l>>r>>k;
		cout<<solve(p,l,r,k-'a')<<'\n';
	}
	return 0;
}
```
:::

---

### 题解 4：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：yedalong（UID 1237680）
- 发布时间：2026-03-23 13:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7q7c9dot

做太久了，我真是个败犬！

这个斐波那契数列的增长速度我们是不能小瞧的，在第 $92$ 项左右就可以达到 $10^{18}$，因此我们可以直接暴力做。

然后我们考虑递归做。首先，那个字符串的第 $i$ 项包含几个 $X$ 和 $Y$ 可以预处理出来，原理跟斐波那契一样。同样的，第 $i$ 项有多长也可以预处理出来。于是，统计第 $i$ 个数列的前 $x$ 个字符中有多少个 $L_i$ 我们可以进行递归。由于第 $i$ 项是第 $i-1$ 项和第 $i-2$ 项拼成的，因此如果 $x$ 属于第 $i-1$ 项的范围直接递归即可，不然的话答案加上 $i-1$ 项的贡献，并继续递归第 $i-2$ 项。

讲起来有点绕口，可以参考一下代码的实现。
:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define int long long
int q,l,r,qa[10005][27],qb[10005][27],n,m,qzh[105],suma[105],sumb[105],cnt;
char ch;
string a,b;
int dfs(int now,int x,char ch){
	if(!x) return 0;
	if(now==1) return qa[x][ch-'a'];
	if(now==2) return qb[x][ch-'a'];
	if(x>=qzh[now-1]) return suma[now-1]*qa[n][ch-'a']+sumb[now-1]*qb[m][ch-'a']+dfs(now-2,x-qzh[now-1],ch);
	return dfs(now-1,x,ch);
}
int work(int x,char ch){
	auto t=lower_bound(qzh+2,qzh+1+cnt,x)-qzh;
	return dfs(t,x,ch);
}
signed main(){
	cin>>a>>b;
	n=a.size(),m=b.size();
	a=' '+a,b=' '+b;
	for(int i = 1;i<=n;i++)
		for(int j = 0;j<26;j++)
			qa[i][j]=qa[i-1][j]+(a[i]=='a'+j);
	for(int i = 1;i<=m;i++)
		for(int j = 0;j<26;j++)
			qb[i][j]=qb[i-1][j]+(b[i]=='a'+j);
	qzh[1]=n,qzh[2]=m,suma[1]=1,sumb[2]=1;
	for(int i = 3;;i++){
		qzh[i]=qzh[i-1]+qzh[i-2],cnt=i;
		suma[i]=suma[i-1]+suma[i-2];
		sumb[i]=sumb[i-1]+sumb[i-2];
		if(qzh[i]>1e18) break;
	}
	cin>>q;
	while(q--){
		cin>>l>>r>>ch;
		cout<<work(r,ch)-work(l-1,ch)<<'\n';
	}
	return 0;
}
/*
a b ba bab babba babbabab
*/

---

### 题解 5：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：woden（UID 1124941）
- 发布时间：2026-03-23 16:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/98shj8dm

设 $s_i$ 表示第 $i$ 个字符串，$f_i$ 表示 $s_i$ 的长度，$cnt_{i,c}$ 表示第 $i$ 个字符串中字符 $c$ 的个数。易知 $f_i=f_{i-1}+f_{i-2}$，$cnt_{i,c}=cnt_{i-1,c}+cnt_{i-2,c}$。

我们发现 $f$ 的增长速度极快，即使初始字符串长度都为 $1$，该数列也最多只有不到一百项就会超过 $10^{18}$，不妨设数列共有 $m$ 项小于 $10^{18}$。

我们考虑令 $Q(k,x,c)$ 表示在 $s_k$ 的前 $x$ 个字符中 $c$ 的个数，则对于询问 $(l,r)$，答案为 $Q(m,r,c)-Q(m,l-1,c)$。

考虑如何求出 $Q(k,x,c)$。

注意 $s_k$ 分为 $s_{k-1}$ 和 $s_{k-2}$ 两部分。若 $x\le f_{k-1}$，则 $s_{k-2}$ 对答案没有任何贡献，答案为 $Q(k-1,x,c)$。若 $x>f_{k-1}$，则答案为 $cnt_{k-1,c}+Q(k-2,x-f_{k-1},c)$。

在 $k=1$ 或 $k=2$ 时，我们直接用前缀和求出答案。

不知道为什么递归挂了，所以写了迭代。
::::success[code]
```cpp
const int N=1e4+10;
string a,b;
int f[100],m;
int cnt[100][30];
int pre[2][N][30];
int query(int k,int x,char ch){
	int res=0;
	while(k>2){
		if(x<=f[k-1]){
			k--;
		}else{
			res+=cnt[k-1][ch-'a'+1];
			x-=f[k-1];
			k-=2;
		}
	}
	if(k==1){
		res+=pre[0][min(x,(int)a.size())][ch-'a'+1];
	}else{
		res+=pre[1][min(x,(int)b.size())][ch-'a'+1];
	}
	return res;
}
signed main(){
	cin>>a>>b;
	f[1]=a.size(),f[2]=b.size();
	a=' '+a;
	b=' '+b;
	for(int i=1;i<a.size();i++){
		cnt[1][a[i]-'a'+1]++;
		for(int j=1;j<=26;j++){
			pre[0][i][j]=pre[0][i-1][j]+(a[i]-'a'+1==j);
		}
	}
	for(int i=1;i<b.size();i++){
		cnt[2][b[i]-'a'+1]++;
		for(int j=1;j<=26;j++){
			pre[1][i][j]=pre[1][i-1][j]+(b[i]-'a'+1==j);
		}
	}
	for(m=3;f[m-1]<=1e18;m++){
		f[m]=f[m-1]+f[m-2];
	}
	m--;
	for(int i=3;i<=m;i++){
		for(int j=1;j<=26;j++){
			cnt[i][j]=cnt[i-1][j]+cnt[i-2][j];
		}
	}
	int q;
	cin>>q;
	while(q--){
		int l,r;
		char ch;
		cin>>l>>r>>ch;
		cout<<query(m,r,ch)-query(m,l-1,ch)<<endl;
	}
	return 0;
}
```
::::

---

### 题解 6：题解：[ABC450E] Fibonacci String

- 作者：rocktom（UID 1575066）
- 发布时间：2026-03-22 19:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c9pf65x7

# 题目翻译：
给你两个字符串 $X$ 和 $Y$。定义一个序列 $S_1,S_2,\dots$如下：  

- $S_1 = X$
- $S_2 = Y$
- 对于 $i \ge 3$ 的 $S_i$，$S_i$ 是将 $S_{i-1}$ 和 $S_{i-2}$ 按顺序拼接而成的。

现有 $q$ 个询问，每次询问会给出 $l,r,c$，需求出 $S_{10^{18}}$ 的第 $l$ 至第 $r$ 个字符中，字符 $c$ 出现了多少次。  
# 思路：
观察数据范围，$1 \le l \le r \le 10^{18}$，显然我们不能直接模拟。不难想到我们实际上并不需要模拟到 $S_{10^{18}}$，只需模拟到**长度恰好比 $\max r$ 大一点的 $S_x$ 就可以了**。在最坏情况下，也就是 $S_1$ 和 $S_2$ 的长度都为 $1$ 且 $\max r=10^{18}$ 时 $x$ 取到最大值。经过打表计算 $x$ 的最大值为 $88$。   
由于 $x$ 的最大值小于 $100$，因此我们可以暴力模拟并预处理。设 $len_i$ 表示 $S_i$ 的长度，$cnt_{i,c}$ 表示 $S_i$ 中字符 $c$ 出现了多少次。如果我们要求 $len_j$ 和 $cnt_{j,c}$，直接 $len_j=len_{j-1}+len_{j-2}$ 和 $cnt_{j,c}=cnt_{j-1,c}+cnt_{j-2,c}$ 就可以了。  
那怎么求答案呢？首先，根据前缀和思想 $[l,r]$ 之间字符 $c$ 的数量可以通过 $[1,r]$ 之间的数量减去 $[1,l]$ 之间的数量得到。问题变成了求 $[1,x]$ 之间之间字符 $c$ 的数量。那这个可以用递归解决。设 $f_{i,x,c}$ 表示目前已经看到了 $S_i$，还要求 $[1,x]$ 之间字符 $c$ 的数量。显然有以下转移：  
  
$f_{i,x,c}=\begin{cases}X中前x个字符 & i=1\\Y中前x个字符 & i = 2\\f_{i-1,x,c} & i\ge3且x\le len_{i-1}\\cnt_{i-1,c}+f_{i-2,x-len_i,c} & i\ge3且x>len_{i-1}\end{cases}$  

这里解释一下最后一种情况，在 $i\ge3$ 且 $x>len_{i-1}$ 的情况下，要求的部分分为了两部分，一部分是 $S_{i-1}$ 里字符 $c$ 的数量，另一部分是 $S_{i-2}$ 中前 $x-len_{i-1}$ 个字符中字符 $c$ 的数量。所以最后一种情况需返回 $cnt_{i-1,c}+f_{i-2,x-len_i,c}$。  
时间复杂度 $O((|X|+|Y|)\log\max r+q\log\max r)$。
# 代码：
仅展示关键部分。  
预处理：
```cpp
const ll inf = 1e18;
int n = (int)(strlen(s + 1)), m = (int)(strlen(t + 1));
len[1] = n, len[2] = m;
for (int i = 1; i <= n; i++)
	cnt[1][s[i] - 'a']++;
for (int i = 1; i <= m; i++)
	cnt[2][t[i] - 'a']++;
int id = 0;
for (int i = 3; ; i++) {
	len[i] = len[i - 1] + len[i - 2];
	if (len[i] > inf) {//这里为了方便直接模拟到长度大于1e18的字符串为止
		id = i;
		break;
	}
	for (int j = 0; j < 26; j++)
		cnt[i][j] = cnt[i - 1][j] + cnt[i - 2][j];
}
```
计算答案：
```cpp
using ll = long long;
ll calc(int p, ll x, char c) {
	if (p == 1) {
		ll ret = 0;
		for (int i = 1; i <= x; i++)
			if (s[i] == c)
				ret++;
		return ret;
	}
	if (p == 2) {
		ll ret = 0;
		for (int i = 1; i <= x; i++)
			if (t[i] == c)
				ret++;
		return ret;
	}
	if (x <= len[p - 1])
		return calc(p - 1, x, c);
	else
		return cnt[p - 1][c - 'a'] + calc(p - 2, x - len[p - 1], c);
}
```

---

### 题解 7：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：YGBC_（UID 1787314）
- 发布时间：2026-03-22 12:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yzxjs2at

考虑到数据很大，但斐波那契串的数量很少，而 $S_i$ 又由 $S_{i-1}$ 与 $S_{i-2}$ 拼接而成，考虑分治地去计数。

我们预处理出每个斐波那契串的大小和字母出现次数，到 $10^{18}$ 时停止，记最后一个串为母串，由于斐波那契串的构造逻辑，这个串一定是 $S_{10^{18}}$ 的开头，定义函数 `query(p,l,r,L,R)` 为这时递归到了 $S_p$，在母串的 $[l,r]$ 处，目标区间为 $[L,R]$ 时目标字符 $c$ 的出现个数，如果已经到了原串 $X,Y$ 直接计算（前缀和可以做到 $O(1)$，但我赛时暴力算似乎没被卡），如果当前区间被目标区间覆盖，直接返回这个串的答案，否则将 $S_p$ 分割成 $S_{p-1}$ 和 $S_{p-2}$，递归下去求解，和线段树的逻辑极为相似。

复杂度不太会证，但是由于斐波那契递推的发散速度极快，相隔两次就会翻倍，所以也能很快的递归下去，所以递归层数和发散次数就当作是是 $\log V$ 级别的，时间复杂度就大概为 $O(Q\log V)$ 的，前面的预处理不是瓶颈。

`query` 函数非常像线段树，代码也非常好写。

``` cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

string X,Y;
int Q,top;
int sumx[10000][200],sumy[10000][200];
int siz[1000],cnt[1000][200];

inline int query(int p,int l,int r,int L,int R,int c)
{
	if(L<=l&&r<=R) return cnt[p][c];
	if(p==1){
		int lp=max(L,l),rp=min(R,r);
		int res=sumx[rp-l+1][c]-sumx[lp-l][c];
		return res;
	}
	if(p==2){
		int lp=max(L,l),rp=min(R,r);
		int res=sumy[rp-l+1][c]-sumy[lp-l][c];
		return res;
	}
	int cut=l+siz[p-1]-1, res=0;
	if(L<=cut) res+=query(p-1,l,cut,L,R,c);
	if(R>cut) res+=query(p-2,cut+1,r,L,R,c);
	return res;
}

signed main() 
{
	ios::sync_with_stdio(false);
	cin.tie(0); cout.tie(0);
	
	cin>>X>>Y>>Q;
	
	siz[1]=X.size();
	siz[2]=Y.size();
	
	for(int i=1;i<=siz[1];i++){
		sumx[i][X[i-1]]++; cnt[1][X[i-1]]++;
		for(int j='a';j<='z';j++){
			sumx[i][j]+=sumx[i-1][j];
		}
	} 
	for(int i=1;i<=siz[2];i++){
		sumy[i][Y[i-1]]++; cnt[2][Y[i-1]]++;
		for(int j='a';j<='z';j++){
			sumy[i][j]+=sumy[i-1][j];
		}
	} 
	
	for(int i=3;;i++){
		siz[i]=siz[i-1]+siz[i-2];
		for(int j='a';j<='z';j++){
			cnt[i][j]=cnt[i-1][j]+cnt[i-2][j];
		}
		if(siz[i]>1e18){
			top=i; break;	
		}
	}
	
	while(Q--){
		int L,R; char C; cin>>L>>R>>C;
		cout<<query(top,1,siz[top],L,R,C)<<'\n';
	}

	return 0;
}
```

---

### 题解 8：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：Hsl_Beat（UID 816987）
- 发布时间：2026-03-22 16:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3xair9ek

首先发现需要查询的字符串长度也就到 $10^{18}$，大概九十多次操作就超过这个长度了。

所以我们考虑把查询改为从开头到当前位置的该字符个数，然后用前缀和来维护 $S_i$ 中对于每个小写字母的出现次数。

具体来说就是我们可以递归查询答案，每次看一下查询的位置和对应的 $S_i$ 的长度关系，如果发现当前的位置超过了字符串的长度就直接返回前缀和数组存储的东西，否则我们先把前一个 $S_{i - 1}$ 里面的字符数量加上，然后递归到前一个字符串查找超出的部分就好了。

虽然是绿，但是场上写了一万年。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
signed main()
{
    string s, t;
    cin >> s >> t;
    vector<vector<int>> pre1(s.length() + 1, vector<int>(26, 0)), pre2(t.length() + 1, vector<int>(26, 0));
    for (int i = 0; i < s.length(); i++) {
        for (int j = 0; j < 26; j++) {
            pre1[i + 1][j] = pre1[i][j];
        }
        pre1[i + 1][s[i] - 'a']++;
    }
    for (int i = 0; i < t.length(); i++) {
        for (int j = 0; j < 26; j++) {
            pre2[i + 1][j] = pre2[i][j];
        }
        pre2[i + 1][t[i] - 'a']++;
    }
    vector<int> len(101, 0);
    vector<vector<int>> cnt(101, vector<int>(26));
    len[1] = s.length();
    len[2] = t.length();
    for (int j = 0; j < 26; j++) {
        cnt[1][j] = pre1[s.length()][j];
        cnt[2][j] = pre2[t.length()][j];
    }
    for (int i = 3; i <= 100; i++) {
        len[i] = min((int)(2e18), len[i - 1] + len[i - 2]);
        for (int j = 0; j < 26; j++) {
            cnt[i][j] = min((int)(2e18), cnt[i - 1][j] + cnt[i - 2][j]);
        }
    }
    function<int(int, int, int)> query = [&](int x, int k, int idx) -> int {
        if (k <= 0) {
            return 0;
        }
        if (k >= len[x]) {
            return cnt[x][idx];
        }
        if (x == 1) {
            return pre1[min((int)s.length(), k)][idx];
        } else if (x == 2) {
            return pre2[min((int)t.length(), k)][idx];
        }
        if (k <= len[x - 1]) {
            return query(x - 1, k, idx);
        } else {
            return cnt[x - 1][idx] + query(x - 2, k - len[x - 1], idx);
        }
    };
    int T;
    cin >> T;
    while (T--) {
        int l, r;
        char c;
        cin >> l >> r >> c;
        cout << query(100, r, c - 'a') - query(100, l - 1, c - 'a') << '\n';
    }
    return 0;
}
```

---

### 题解 9：【题解】ABC450E Fibonacci String

- 作者：Eason_lyx（UID 930718）
- 发布时间：2026-03-21 23:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0el2nfvq

## 思路
我们知道，虽然要统计 $S_{10^{18}}$ 的字符数量，但是 $L,R \leq 10^{18}$，并且 $S_i$ 的其中一个前缀就是 $S_{i-1}$。故只要找到 $S_k$，满足 $S_k$ 的长度不小于 $R$ 即可。故只用分析到 100 项左右即可。
::::info[为什么是（约）第 100 项]
$S$ 的长度是按照斐波那契数列增长规律增长的。  
而斐波那契数列增长规律约为 $1.618^n$。  
稍加计算得出 100 项足够。  
同时根据搜索得出斐波那契数列第 100 项约是 $3 \times 10^{20}$，足够。
::::

然后递归计算出现次数即可。

具体算法实现步骤如下：  
1. 计算 $S_1,S_2$ 中各个字母出现的次数。
2. 计算最小的 $k$，满足 $S_k$ 的长度不小于 $10^{18}$。
3. 递推计算 $S_3,S_4,\cdots,S_k$ 的长度和各个字母出现的次数。
4. 对于每一组询问，利用前缀和思路计算答案。

递归部分，利用递推式 $S_i=S_{i-1}+S_{i-2}$，分别递归即可。详见代码中的函数 `calc`。

具体实现，详细注释见代码。
## 代码
```cpp
//time:2026/3/21
//author: Eason_lyx
//problem:[ABC450E]Fibonacci String
//algorithm:递归、前缀和 
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
const int N=105;//斐波那契数列增长非常快，约100项长度就超过1e18 
ull len[N];//表示字符串S_i的长度
ull cnt[N][26];//表示字符c在字符串S_i中出现的总次数
string S1,S2;
ull calc(int k,ull pos,char c){//计算S_k前pos个字符中出现c的次数 
	if(pos==0)return 0;//递归边界条件1: pos=0
	if(k==1){//递归边界条件2:k=1 此时暴力枚举即可 
		ull res=0;
		for(ull i=0;i<pos&&i<S1.size();i++)
			if(S1[i]==c)res++;
		return res;
	}
	if(k==2){//递归边界条件3:k=2 此时暴力枚举即可
		ull res=0;
		for(ull i=0;i<pos&&i<S2.size();i++)
			if(S2[i]==c)res++;
		return res;
	}
	if(pos<=len[k-1])//递归前半段 
		return calc(k-1,pos,c);
	else//从中间分开 前面直接返回预处理的结果 后面递归 
		return cnt[k-1][c]+calc(k-2,pos-len[k-1],c);
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin>>S1>>S2;
	len[1]=S1.size();
	len[2]=S2.size();
	for(int c=0;c<26;c++){
		for(char ch:S1)if(ch-'a'==c)cnt[1][c]++;
		for(char ch:S2)if(ch-'a'==c)cnt[2][c]++;
	}//预处理S1&S2各个字符出现次数 
	int maxK=2;
	while(len[maxK]<(ull)1e18){
		maxK++;
		len[maxK]=len[maxK-1]+len[maxK-2];
		if(len[maxK]>(ull)4e18)len[maxK]=(ull)4e18;
		for(int c=0;c<26;c++){
			cnt[maxK][c]=cnt[maxK-1][c]+cnt[maxK-2][c];
			if(cnt[maxK][c]>(ull)4e18)cnt[maxK][c]=(ull)4e18;
		}
	}//预处理长度小于1e18的S_i的各个字符出现次数&长度 
	int Q;
	cin>>Q;
	while(Q--){ 
		ull L,R;
		char C;
		cin>>L>>R>>C;
		ull ansR=calc(maxK,R,C);//计算[1,R]出现c的次数 
		ull ansL=calc(maxK,L-1,C);//计算[1,L-1]出现c的次数
		cout<<ansR-ansL<<"\n";//两者相减得到答案 
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：hlb44（UID 1027430）
- 发布时间：2026-03-22 12:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qxss6j5s

能够发现 $len_n = len_{n-1} + len_{n-2}$，即 $cnt_{n,c} = cnt_{n-1,c} + cnt_{n-2,c}$（$cnt_{n,c}$ 表示 $S_n$ 中字符 $c$ 的个数）。

询问 $[l,r]$ 区间的答案即为 $[1,r]$ 的答案减去 $[1,l)$ 的答案（前缀和思想）。

重点，如何求 $S_n$ 中前 $x$ 个字符中字符 $c$ 的出现次数。

如果 $x$ 完全在左边 $S_{n-1}$ 中，则递归查 $S_{n-1}$；否则如果 $x$ 跨过了 $S_{n-1}$，则答案为 $S_{n-1}$ 中字符 $c$ 的数量加上递归查右边 $S_{n-2}$ 的前 $x - len_{n-1}$ 个字符中 $c$ 的数量。

一直递归下去，直到落到 $S_1$ 或 $S_2$，直接查前缀和。

事实证明，斐波那契到 $10^{18}$ 仅需要 $85$ 层，根本不用担心超时。

代码：
::::info[有注释]{close}
```cpp
#include<bits/stdc++.h>
using namespace std;
#define fo(i,begin,end) for(int i=begin;i<=end;++i)
typedef long long ll;
const int MAXL=1e5+5,MAXM=105;
string x,y;
int Q,lenx,leny,prex[MAXL][26],prey[MAXL][26],M,c;
ll len[MAXM],cnt[MAXM][26],L,R;
char C;
// 求 S_n 前 x 个字符中 c 的数量
ll calc(int n,ll x,int c){
	if(n==1) return prex[x][c];
	if(n==2) return prey[x][c];
	if(x<=len[n-1]) return calc(n-1,x,c);
	return cnt[n-1][c]+calc(n-2,x-len[n-1],c);
}
// 前缀和封装
ll prefix(ll x,int c){
	if(!x) return 0;
	return calc(M,x,c);
}
int main(){
	cin>>x>>y;
	lenx=x.size(),leny=y.size();
	// 预处理 S1 前缀和
	fo(i,1,lenx){
		fo(j,0,25) prex[i][j]=prex[i-1][j];
		prex[i][x[i-1]-'a']++;
	}
	// 预处理 S2 前缀和
	fo(i,1,leny){
		fo(j,0,25) prey[i][j]=prey[i-1][j];
		prey[i][y[i-1]-'a']++;
	}
	// 初始化斐波那契
	len[1]=lenx,len[2]=leny,M=2;
	fo(j,0,25) cnt[1][j]=prex[lenx][j],cnt[2][j]=prey[leny][j];
	// 递推到 >1e18
	while(len[M]<=1e18){
		M++,len[M]=len[M-1]+len[M-2];
		fo(j,0,25) cnt[M][j]=cnt[M-1][j]+cnt[M-2][j];
	}
	cin>>Q;
	while(Q--){
		cin>>L>>R>>C;
		c=C-'a';
		cout<<prefix(R,c)-prefix(L-1,c)<<'\n';
	}
	return 0;
}
```
::::
```cpp
#include<bits/stdc++.h>
using namespace std;
#define fo(i,begin,end) for(int i=begin;i<=end;++i)
typedef long long ll;
const int MAXL=1e5+5,MAXM=105;
string x,y;
int Q,lenx,leny,prex[MAXL][26],prey[MAXL][26],M,c;
ll len[MAXM],cnt[MAXM][26],L,R;
char C;
ll calc(int n,ll x,int c){
	if(n==1) return prex[x][c];
	if(n==2) return prey[x][c];
	if(x<=len[n-1]) return calc(n-1,x,c);
	return cnt[n-1][c]+calc(n-2,x-len[n-1],c);
}
ll prefix(ll x,int c){
	if(!x) return 0;
	return calc(M,x,c);
}
int main(){
	cin>>x>>y,lenx=x.size(),leny=y.size();
	fo(i,1,lenx){
		fo(j,0,25) prex[i][j]=prex[i-1][j];
		prex[i][x[i-1]-'a']++;
	}
	fo(i,1,leny){
		fo(j,0,25) prey[i][j]=prey[i-1][j];
		prey[i][y[i-1]-'a']++;
	}
	len[1]=lenx,len[2]=leny,M=2;
	fo(j,0,25) cnt[1][j]=prex[lenx][j],cnt[2][j]=prey[leny][j];
	while(len[M]<=1e18){
		M++,len[M]=len[M-1]+len[M-2];
		fo(j,0,25) cnt[M][j]=cnt[M-1][j]+cnt[M-2][j];
	}
	cin>>Q;
	while(Q--) cin>>L>>R>>C,c=C-'a',cout<<prefix(R,c)-prefix(L-1,c)<<'\n';
	return 0;
}
```

---

### 题解 11：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：linzeyu2012（UID 672613）
- 发布时间：2026-03-22 12:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/co076ghv

[题目传送门](https://www.luogu.com.cn/problem/AT_abc450_e)

声明:定义 $|a|$ 表示字符串 $a$ 的长度。

这道题利用了斐波那契数列的一些性质。

题目中让我们查找的字符串为 $s_{10^{18}}$ ，无法直接枚举，但是每一次查询都有 $l,r \le 10^{18} $ ，可以从这里切入。

我们可以把问题转化一下，定义在 $[l,r]$ 内字符 $c$ 出现的个数为 $\operatorname{count}(l,r,c)$ 。

不难看出，$\operatorname{count}(l,r,c) = \operatorname{count}(1,r,c) - \operatorname{count}(1,l-1,c)$。

这时，我们需要想到快速求出 $\operatorname{count}(1,x,c)$ 的方法。

我们可以再定义一个 $times_{pos,ch}$ 表示在第 $pos$ 个字符串内，字符 $ch$ 的出现次数，并记 $ cnt_{x,ch} $ 表示在字符串 $x$ 内 $ch$ 字符出现的个数，记 $ cnt_{y,ch} $ 表示在字符串 $y$ 内 $ch$ 字符出现的个数。

有如下的式子:

$$    times_{0,ch}=cnt_{x,ch}  $$
$$    times_{1,ch}=cnt_{y,ch}  $$
$$    times_{pos,ch}=times_{pos-1,ch}+times_{pos-2,ch} $$

但查询还是不好处理，怎么办呢？

我们可以使用递归搜索。

定义 $\operatorname{query}(ch,pos,k)$ 表示在 $[1,pos]$ 区间内,在查询到第 $k$ 个字符串时，字符 $ch$ 的出现次数。

可以分类讨论:

- 当 $k=0$ 时，查询在 $[1,\min(pos,|x|)]$ 中字符 $ch$ 的出现次数即可。
-  当 $k=1$ 时，查询在 $[1,\min(pos,|y|)]$ 中字符 $ch$ 的出现次数即可。
-  当 $[1,pos]$ 区间完全在第 $k-1$ 个字符串内时，$\operatorname{query}(ch,pos,k)=\operatorname{query}(ch,pos,k-1)$。
-  当 $[1,pos]$ 区间不完全在第 $k-1$ 个字符串内时，$\operatorname{query}(ch,pos,k)=times_{k-1,ch}+\operatorname{query}(ch,pos,k-2)$。

接下来就可以处理查询了。

代码:
```cpp
/*
*/
#include<bits/stdc++.h>
//#define crh380a
using namespace std;
typedef long long ll;
string x,y; 
ll cnt[150][30];
vector<ll> sigma_len;
ll ctoi(char ch){return ch-'a'+1;} 
#ifdef crh380a
ll f[1000000];
#else
#endif
void init_fib(){
	sigma_len.push_back(x.size()),sigma_len.push_back(y.size());
	for(char i:x) cnt[0][ctoi(i)]++;
	for(char i:y) cnt[1][ctoi(i)]++;
	int pos=2;
	while(1){
		int nowsz=sigma_len.size();
		ll las1=sigma_len[nowsz-1];
		ll las2=sigma_len[nowsz-2];
		sigma_len.push_back(las1+las2);
		for(int i=1;i<=26;i++) cnt[pos][i]=cnt[pos-1][i]+cnt[pos-2][i];
		pos++;
		if(las1+las2>ll(1e18)) break; 
	}
}
ll query(char ch,ll pos,ll k){//1-pos  ch  目前查找到s[k]的出现次数 
	int hash=ctoi(ch);
	if(!k){//查找x 
		ll xlen=x.size();
		ll minlen=min(pos,xlen);
		int cnt=0;
		for(int i=0;i<minlen;i++) if(ctoi(x[i])==hash) cnt++;
		return cnt;
	}else if(k==1){//查找y
		ll ylen=y.size(); 
		ll minlen=min(pos,ylen);
		int cnt=0;
		for(int i=0;i<minlen;i++) if(ctoi(y[i])==hash) cnt++;
		return cnt;
	}
	ll lenlas=sigma_len[k-1];
	if(pos<=lenlas){//全部在s[k]里面 
		return query(ch,pos,k-1); 
	}else return cnt[k-1][hash]+query(ch,pos-lenlas,k-2);
}
int main(){
	cin>>x>>y;
	init_fib();
	ll q;
	#ifdef crh380a
	f[1]=1,f[2]=1;
	for(int i=3;;i++){
		f[i]=f[i-1]+f[i-2];
		if(f[i]>=ll(1e18)){
			cout<<i<<'\n';
			break;
		}
	}
	#else
	#endif
	cin>>q;
	while(q--){
		ll l,r;
		cin>>l>>r;
		char ch;
		cin>>ch;
		cout<<query(ch,r,sigma_len.size())-query(ch,l-1,sigma_len.size())<<"\n";
	}	
	return 0;
}

```

---

### 题解 12：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：TP2010（UID 1636468）
- 发布时间：2026-03-22 09:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w5ydmuyw

[题目传送门](https://www.luogu.com.cn/problem/AT_abc450_e)

## 解析

首先，可以考虑把问题差分掉，以简化问题。$ans_{l,r,c}=ans_{1,r,c}-ans_{1,l-1,c}$。

我们发现直接按照这个构造字符串的方式，形成了一个树形结构可以直接求解。

我们考虑预处理出每个 $S_i$ 中每个 $c$ 出现的个数，以及 $S_i$ 的长度 $len_i$。

注意到，$S_i$ 是会包含 $S_{i-1}$ 这个前缀的，所以 $S_{10^{18}}$ 这个范围可以缩小，由于斐波那契数列在第 $89$ 项就超过了 $l,r$ 的最大值，只要预处理 $up\le 90$ 项就可以了。

从 $now=up$ 开始，查询前缀 $[1,x]$，如果 $x\le len_{now-1}$ 就往前缀 $now-1$ 跳，否则就往后缀 $now-2$ 跳，同时加上 $now-1$ 中 $c$ 的次数，把 $x$ 减去 $len_{i-1}$。

最后，跳到了 $S_1$ 或 $S_2$，可以再提前预先出在 $S_1$ 和 $S_2$ 的前缀中 $c$ 出现的次数，在这个地方把最后一点处理掉。

那么，每次也只会跳不到 $90$ 步，总复杂度为 $O(|\sum|(n+m)+q)$。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define int long long 
const int M=100,N=200050,inf=2e18;
char X[N],Y[N];
int Q,lx,ly,cnt[26][M],len[M],up;
int tx[26][N],ty[26][N];
inline void init(){
    len[1]=lx;
    for (int i=1;i<=lx;i++) {
        cnt[X[i]-'a'][1]++;
        for (int j=0;j<26;j++) tx[j][i]=tx[j][i-1];
        tx[X[i]-'a'][i]++;
    }
    len[2]=ly;
    for (int i=1;i<=ly;i++) {
        cnt[Y[i]-'a'][2]++;
        for (int j=0;j<26;j++) ty[j][i]=ty[j][i-1];
        ty[Y[i]-'a'][i]++;
    }//预处理前缀的信息

    for (int i=3;;i++){
        len[i]=len[i-1]+len[i-2];
        for (int j=0;j<26;j++)  cnt[j][i]=cnt[j][i-1]+cnt[j][i-2];
        if (len[i]>=inf) {up=i;break;}
    }
}
inline int solve(int x,int c){
    int ans=0,now=up;
    while (now>2)
        if (x<=len[now-1]) now--;
        else ans+=cnt[c][now-1],x-=len[now-1],now-=2;
    if (now==1) ans+=tx[c][x];
    else ans+=ty[c][x];
    return ans;
}
signed main(){
    scanf("%s%s%lld",X+1,Y+1,&Q);
    lx=strlen(X+1),ly=strlen(Y+1);
    init();
    for (int i=1;i<=Q;i++) {
        int l,r;char c[5];
        scanf("%lld%lld%s",&l,&r,c);
        printf("%lld\n",solve(r,c[0]-'a')-solve(l-1,c[0]-'a'));//差分
    }
    return 0;
}
```
:::

---

### 题解 13：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：__Lavender__（UID 1208773）
- 发布时间：2026-03-23 16:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xlvptztr

首先显然将区间询问差分成两个前缀询问 $P_k$，答案为 $P_r-P_{l-1}$，考虑计算 $P_k$。

注意到一个性质：$\forall i \in [3,+\infty)$，$S_{i-1}$ 是 $S_i$ 的前缀。所以我们不需要处理到 $S_{10^{18}}$，只需要处理到最小的 $i$ 使 $|S_i|>P$，此时前 $P$ 个就是答案。

我们考虑将前 $P$ 个拆分成两段，一段是使 $S_{i-1}$，另一段是剩余的散段。首先第一段好处理，只需要知道 $S_j$ 中有多少 $S_1,S_2$ 和 $S_1,S_2$ 中有多少待查询的字符即可。考虑后一段，因为有 $S_i=S_{i-1}+S_{i-2}$ 所以后一段一定是 $S_{i-2}$ 的长度为 $P-|S_{i-1}|$ 一个前缀，所以我们再查询 $P'=P-|S_{i-1}|$ 并相加即可。

```cpp line-numbers
#include<iostream>
#include<algorithm>
#define int unsigned long long
using namespace std;
const int F=105,N=1e4+5;
string a,b;
int cnta[F],cntb[F],len[F],ca[N][30],cb[N][30];
//cnta[i]表示S_i中有几个整的S_1,cntb同理
//len[i]表示S_i的长度
//ca表示S_1中前i个里有几个字符j
void init(){
	cnta[1]=cntb[2]=1;
	len[1]=a.size();
	len[2]=b.size();
	for(int i=3;i<=89;i++){
		cnta[i]=cnta[i-1]+cnta[i-2];
		cntb[i]=cntb[i-1]+cntb[i-2];
		len[i]=len[i-1]+len[i-2];
	}
	ca[0][a[0]-'a']=cb[0][b[0]-'a']=1;
	for(int i=1;i<a.size();i++){
		for(int k=0;k<26;k++)	ca[i][k]=ca[i-1][k];
		ca[i][a[i]-'a']++;
	}
	for(int i=1;i<b.size();i++){
		for(int k=0;k<26;k++)	cb[i][k]=cb[i-1][k];
		cb[i][b[i]-'a']++;
	}
}
int query(int x,char c){
	if(x<=b.size()){
		if(x)	return cb[x-1][c-'a'];
		else	return 0;
	}
    int idx=lower_bound(len+1,len+88,x)-len;
//idx即上文的i
    int ret=cnta[idx-1]*ca[a.size()-1][c-'a']+cntb[idx-1]*cb[b.size()-1][c-'a'];
//第一段
    x-=len[idx-1];//P‘
	idx-=2;
    if(idx==1)	ret+=ca[x-1][c-'a'];//只有第一段不符合前缀规律，特判掉
    else	ret+=query(x,c);
	return ret;
}
signed main(){
	cin>>a>>b;
	init();
	int q;
	cin>>q;
	while(q--){
		int l,r;
		char c;
		cin>>l>>r>>c;
		cout<<query(r,c)-query(l-1,c)<<"\n";
	}
	return 0;
}
```

---

### 题解 14：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-03-23 14:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l3y5c5si

# 题意
给定字符串 $s_1$，$s_2$。使用如下方法构造所有字符串：$s_i=s_{i-1}+s_{i-2}$，其中 $+$ 为字符串拼接。多次询问 $s_\infty$ 的第 $l$ 到 $r$ 个字符中有多少个指定字符。

# 做法
首先把区间计数变成前缀计数，令 $f(x)$ 为长度为 $l$ 的前缀中的指定字符数，则答案为 $f(r)-f(l-1)$。

由于所有字符串都是递归构造的，考虑递归求解。

先递推预处理 $len_i$ 表示 $s_i$ 的长度，$sum_{i,j}$ 表示 $s_i$ 中 $j$ 的出现次数。由于 $len$ 增长很快，预处理到 $len$ 超过 $10^{18}$ 即可停止。

递归，设 $recur(i,j,k)$ 表示求 $s_i$ 的长度为 $j$ 的前缀中有多少个字符 $k$：
* 递归边界：$i\le 2$ 使用前缀和预处理，直接回答。
* 否则 $s_i$ 被划分为 $s_{i-1}$ 和 $s_{i-2}$：
  * 若 $j\le len_{i-1}$：则 $j$ 在 $s_{i-1}$ 中，递归 $recur(i-1,j,k)$。
  * 否则：$j$ 在 $s_{i-2}$ 中，整个 $s_{i-1}$ 都在前缀里，故递归 $recur(i-2,j,k)+sum_{i-1,k}$。

时间复杂度：可证明是 $O(\log n)$。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int unsigned long long
#define endl '\n'
using namespace std;
const int N=100005;
char a[N],b[N];
int sum[N][35],len[N],n,m,suma[N][35],sumb[N][35],w,q;
int qcnt(int z,int p,int x){ // 递归
	if(!p)return 0;
	if(z==1){
		return suma[p][x]; // 递归边界
	}
	if(z==2){
		return sumb[p][x]; // 递归边界
	}
	if(p<=len[z-1])return qcnt(z-1,p,x); // 左边
	return qcnt(z-2,p-len[z-1],x)+sum[z-1][x]; // 右边
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>*(char(*)[2147483647])(a+1)>>*(char(*)[2147483647])(b+1);
	n=strlen(a+1),m=strlen(b+1);
	len[1]=n;
	len[2]=m;
	for(int i=3;i<=100000;i++){
		len[i]=len[i-1]+len[i-2]; // 预处理字符串长度
	}
	for(int i=1;i<=n;i++)a[i]&=31,++sum[1][a[i]]; // &31 可将字母变为数字
	for(int i=1;i<=m;i++)b[i]&=31,++sum[2][b[i]];
	for(int i=3;i<=100000;i++){
		for(int j=1;j<=26;j++)sum[i][j]=sum[i-1][j]+sum[i-2][j]; // 预处理每种字符在 s_i 中出现次数
	}
	for(int i=1;i<=100000;i++){
		suma[i][a[i]]=1;
		for(int j=1;j<=26;j++)suma[i][j]+=suma[i-1][j]; // 预处理 a 中每个前缀指定字符数
	}
	for(int i=1;i<=100000;i++){
		sumb[i][b[i]]=1;
		for(int j=1;j<=26;j++)sumb[i][j]+=sumb[i-1][j]; // b 同理
	}
	for(int i=1;i<=100000;i++){
		w=i;
		if(len[i]>1000000000000000000)break; // 从该位置开始递归
	}
	cin>>q;
	while(q--){
		int x,y;
		cin>>x>>y;
		char z;
		cin>>z;
		z&=31;
		cout<<qcnt(w,y,z)-qcnt(w,x-1,z)<<'\n'; // 回答询问
	}
	return 0;
}
```
:::

---

### 题解 15：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-03-22 22:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zkmwz0y1

## 前言

本题是经典的斐波那契数列 trick 与类线段树递归的结合，思维难度不大，但是我赛时代码调不出来导致没过。

## 解题思路

首先我们会发现，由于 $S_n=S_{n-1}+S_{n-2}$，那么 $S_{n-1}$ 一定是 $S_{n}$ 的前缀。

接着，考虑到斐波那契数列惊人的增长速度，打表发现在数列第一项和第二项均为 $1$ 时，数列第 $88$ 项就超过了 $10^{18}$，结合上述与前缀相关的性质，我们可以忽略掉 $S_{10^{18}}$ 这一条件，最多考虑 $S_{88}$ 的答案即可。

之后，我们考虑用类似于线段树查询的分治方式计算每个询问。此时我们不妨将 $n-1$ 看作 $n$ 的左儿子，将 $n-2$ 看作 $n$ 的右儿子递归计算答案。实现时像线段树一样，如果与某一区间两端点相等则直接返回区间和（由于左端点一定为 $1$，区间和就是前缀和），全包含在某一区间就只查一个儿子，有跨区间就一起查。为了避免递归到底部时多次计算答案，预处理 $X,Y$ 中字符出现次数的前缀和即可快速返回计算结果。这样就做完了本题。

## 参考代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 1e5 + 5, ST = 1e18; 
string x, y; 
int q, lx, ly, fib[100], prex[N][30], prey[N][30], sum[N][30], SZ; 
void init() {
   for(int i = 1; i <= lx; i++) for(int j = 1; j <= 26; j++) prex[i][j] = prex[i - 1][j] + (x[i] - 'a' + 1 == j); 
   for(int i = 1; i <= ly; i++) for(int j = 1; j <= 26; j++) prey[i][j] = prey[i - 1][j] + (y[i] - 'a' + 1 == j); 
   for(int i = 1; i <= 26; i++) sum[1][i] = prex[lx][i], sum[2][i] = prey[ly][i]; 
   fib[1] = lx, fib[2] = ly; 
   int nw = 3;  
   while(true) {
      fib[nw] = fib[nw - 1] + fib[nw - 2]; 
      for(int i = 1; i <= 26; i++) sum[nw][i] = sum[nw - 1][i] + sum[nw - 2][i]; 
      if(fib[nw] > ST) break; 
      ++nw; 
   }        
   SZ = nw;         
   return; 
} 
int qry(int p, int ql, int qr, char qc) {
   if(p == 1) return prex[qr][qc - 'a' + 1] - prex[ql - 1][qc - 'a' + 1]; 
   if(p == 2) return prey[qr][qc - 'a' + 1] - prey[ql - 1][qc - 'a' + 1];  
   if(1 == ql && qr == fib[p]) return sum[p][qc - 'a' + 1]; //完全一样就直接返回！
   int mid = fib[p - 1]; 
   if(qr <= mid) return qry(p - 1, ql, qr, qc); 
   if(ql > mid) return qry(p - 2, ql - mid, qr - mid, qc); 
   return qry(p - 1, ql, mid, qc) + qry(p - 2, 1, qr - mid, qc); 
}
signed main() {
   cin.tie(0) -> sync_with_stdio(false), cout.tie(0);   
   cin >> x >> y >> q; 
   lx = x.size(), ly = y.size(), x = " " + x, y = " " + y; 
   init(); 
   for(int i = 1, l, r; i <= q; i++) {
      char c; cin >> l >> r >> c;  
      cout << qry(SZ, l, r, c) << '\n'; 
   } 
   return 0;
}
```

---

### 题解 16：题解：AT_abc450_e [ABC450E] Fibonacci String

- 作者：Ado_qwq（UID 2122762）
- 发布时间：2026-03-22 15:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g4wwjccz

[题目传送门](https://atcoder.jp/contests/abc450/tasks/abc450_e/)

观察一下拼接方式，发现从第 $2$ 个位置开始任意前缀都不会改变。

那我们只需要处理到长度 $\ge R$ 的 $S$ 就好了，只有 $O(\log R)$ 个。

预处理一下每个字符在 $X$ 和 $Y$ 中出现次数的前缀和，再处理一下每个字符在每个 $S_i$ 中的出现次数。

递归查询前缀答案，如果当前已经是 $S_1$ 或者 $S_2$，直接去查前缀和数组。否则根据当前剩余长度与 $|S_{i-1}|$ 的关系判断是往 $i-1$ 走还是加上 $S_{i-1}$ 的答案后往 $i-2$ 走。

询问直接差分一下变成两个前缀答案相减。

时间复杂度 $O((|X|+|Y|)|\Sigma|+q \log R)$。
::::info[Code]
发现有人好像不太会写这种东西所以贴一下，个人认为写的比较好看。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e4+10;
int n,q,len[N],sum1[N][26],sum2[N][26],cnt[N][26];
string s,t;
inline int query(int p,int x,int c){
  if(p==1)return sum1[x][c];
  if(p==2)return sum2[x][c];
  if(x<=len[p-1])return query(p-1,x,c);
  else return query(p-2,x-len[p-1],c)+cnt[p-1][c];
}
signed main(){
  cin>>s>>t>>q;
  len[1]=s.size(),len[2]=t.size();
  s=' '+s,t=' '+t;
  for(int i=1;i<=len[1];++i){
    for(int j=0;j<26;++j)
    sum1[i][j]=sum1[i-1][j];
    ++sum1[i][(int)(s[i]-'a')];
  }
  for(int i=1;i<=len[2];++i){
    for(int j=0;j<26;++j)
    sum2[i][j]=sum2[i-1][j];
    ++sum2[i][(int)(t[i]-'a')];
  }
  for(int i=0;i<26;++i)cnt[1][i]=sum1[len[1]][i];
  for(int i=0;i<26;++i)cnt[2][i]=sum2[len[2]][i];
  for(n=3;1;++n){
    len[n]=len[n-1]+len[n-2];
    for(int j=0;j<26;++j)cnt[n][j]=cnt[n-1][j]+cnt[n-2][j];
    if(len[n]>1e18)break;
  }
  int l,r;
  char c;
  while(q--){
    cin>>l>>r>>c;
    cout<<query(n,r,c-'a')-((l!=1)?query(n,l-1,c-'a'):0)<<"\n";
  }
  return 0;
}
```

---

