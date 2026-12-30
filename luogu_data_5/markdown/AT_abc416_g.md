# AT_abc416_g [ABC416G] Concat (1st)

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 排序, 字典树 Trie
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc416_g

## 题目描述

给定 $N$ 个字符串 $S_1,\ldots,S_N$。

对于所有长度为 $K$ 的数列 $(A_1,\ldots,A_K)$，其中每个元素满足 $1 \leq A_i \leq N$，定义字符串 $f(A_1,\ldots,A_K)$ 为 $S_{A_1}+S_{A_2}+\dots+S_{A_K}$，其中 $+$ 表示字符串的连接操作。

请你求出所有 $N^K$ 个数列对应的 $f(A_1,\ldots,A_K)$ 中，字典序最小的字符串。

## 输入格式

输入按以下格式从标准输入给出。

> $N$ $K$  
> $S_1$  
> $\vdots$  
> $S_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3 2
abc
xxx
abc
```

### 样例输出 #1

```text
abcabc
```

### 样例输入 #2

```text
4 3
abcd
abc
ab
a
```

### 样例输出 #2

```text
aaa
```

### 样例输入 #3

```text
3 2
cba
cb
c
```

### 样例输出 #3

```text
cbac
```

## 提示

### 限制条件

- $1 \leq N \leq 10^5$
- $1 \leq K \leq 10^5$
- $S_i$ 是由小写英文字母组成的、长度不超过 $10$ 的字符串
- $N,K$ 为整数

### 样例解释 1

- $f(1,1) = $ `abcabc`
- $f(1,2) = $ `abcxxx`
- $f(1,3) = $ `abcabc`
- $f(2,1) = $ `xxxabc`
- $f(2,2) = $ `xxxxxx`
- $f(2,3) = $ `xxxabc`
- $f(3,1) = $ `abcabc`
- $f(3,2) = $ `abcxxx`
- $f(3,3) = $ `abcabc`

在这些字符串中，字典序最小的是 `abcabc`。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：AT_abc416_g 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-07-27 19:40
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/4lnt389f

[也许是双倍经验？哇，居然是“AT 原题在 AT”！](https://www.luogu.com.cn/problem/AT_abc225_f)

题目就是说，给你 $n$ 个字符串 $s_i$。现在你可以其中选择 $k$ 个字符串（可以重复选择）并将它们按顺序一一连起来，问最终得到的字符串中字典序最小的那个是多少，输出它。

乍一看，诶，是不是一个排序的事儿？G 这么简单？高高兴兴敲完代码，呃完蛋，最后一个样例过不了！

所以啦，当然没有这么简单！

首先我们的这 $n$ 个字符串肯定要排序。但是怎么排序呢？当然不能用最普通的判断法！

让我们使出终极大招——如果要判断 $s < t$（这里的 $<$ 指的是新型判断法），必须满足 $s+t < t+s$（这里的 $<$ 指的是正常的字符串字典序判断法）！但如果 $s+t = t+s$ 呢？那么直接按正常的字符串字典序判断法就行！

我们用这玩意儿排序！写成 `cmp` 比较函数。

接下来呢？考虑 $k$ 为无穷大的情况，那么肯定是对排完序过后的 $s_1$ 一直不断重复！

但是 $k$ 实际上并不是无穷大啊。怎么办？

也很简单，那我们就查看后缀需要被替换成什么呗！

具体来说就是，当前我们维护出一个后缀 $ans$（一开始是空串），然后先令一个 $tmp = s_1 + ans$。接下来我们上擂台，让 $s_2 \sim s_n$ 一一试试看，能不能超过 $tmp$。当然，这里用的都是正常的字典序比较法。一直延续这个后缀即可。

什么时候结束？这不是显然意见的嘛！当然是等到 $s_1$ 稳居擂台，没人打得下去的时候啦。那么前面就可以一直填 $s_1$ 直到 $k$ 用尽了！

代码超级短的，甚至 D 代码都比它长。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 1e5+5;
int n,k;string s[N],ans;
bool cmp(string s1,string s2){
    return (s1+s2==s2+s1?s1<s2:s1+s2<s2+s1);
}
int main(){
    cin>>n>>k;
    for(int i=1;i<=n;i++)cin>>s[i];
    sort(s+1,s+n+1,cmp);ans="";
    while(k>0&&ans.size()<s[1].size()){
        string tmp=s[1]+ans;k--;
        for(int i=2;i<=n;i++)tmp=min(tmp,s[i]+ans);ans=tmp;
    }
    while(k--)cout<<s[1];cout<<ans<<"\n";
    return 0;
}
```

最后求各位留一个小小的赞，真是太谢谢啦！

---

### 题解 2：题解：AT_abc416_g [ABC416G] Concat (1st)

- 作者：WilliamFranklin（UID 330901）
- 发布时间：2025-07-28 23:30
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/s0jssn8f

### Solution

我们先定义一些符号，方便理解：

- $S[k]$，其中 $S$ 为一个字符串，$k$ 为一个整数，且 $1 \le k \le |S|$，表示字符串 $S$ 从左往右数第 $k$ 个字符。

- $S[1 \sim k]$ 表示 $S$ 的前 $k$ 个字符组成的字符串。

- $A + B$，其中 $A,B$ 都是字符串，表示 $A$ 与 $B$ 顺次拼接。

- $S^n$，其中 $S$ 为字符串，$n$ 为非负整数，表示将 $n$ 个 $S$ 顺次拼接。

- $T_k$ 表示 $K = k$ 时的字符串答案。

- $A \prec B$，其中 $A,B$ 都为字符串，表示 $A + B < B + A$ 或 $A + B = B + A\wedge A < B$。

- $A \preceq B$，其中 $A,B$ 都为字符串，与 $A \prec B$ 相似，仅仅多了 $A = B$ 的情况。

首先我们可以证明出 $\prec$ 是有传递性的。

:::::::info[证明 1]
证明这个需要用到一个性质：$A + B < B + A \Longleftrightarrow A^{\infty} < B^{\infty}$。

对于这个性质的会证明的可以略过证明。

::::::info[证明 1.1]

首先，我们证明 $A + B < B + A \Longrightarrow A^{\infty} < B^{\infty}$。

- $|A| = |B|$，那么显然成立。

- $|A| < |B|$，那么一定存在 $k$，使得 $(A + B)[k] < (B + A)[k]$。
  - 若 $k \le |A|$，那么显然成立。

  - 若 $|A| < k \le |B|$，首先表明 $A$ 为 $B$ 的前缀，并且保证 $B[1 \sim k - 1]$ 一定为 $A^x + C$，且 $C$ 为 $A$ 的一个前缀，那就意味着 $A^{x + 1} < B$，所以成立。
 
  - 若 $|B| < k \le |A| + |B|$，同上面差不多，此时 $B$ 一定可以被表示为 $A^x + C$，$C$ 为 $A$ 的一个前缀，那么画图不难得出 $A^{x + 1} < B^2$。
 
- $|A| > |B|$，同 $|A| < |B|$ 的情况是类似的。

然后我们再证明 $A + B < B + A \Longleftarrow A^{\infty} < B^{\infty}$。

- $|A| = |B|$，那么显然成立。

- $|A| < |B|$，设 $L = \text{lcm}\{|A|, |B|\}$，那么一定存在 $k$，使得 $(A^{\frac{L}{|A|}})[k] < (B^{\frac{L}{|B|}})[k]$，剩下的证明就是将上面对应情况的反过来。

- $|A| > |B|$，与 $|A| > |B|$ 同理。

综上，证毕。
::::::

那么由此，我们再分情况证明若 $A \prec B \wedge B \prec C \Longrightarrow A \prec C$。

- $A \prec B$ 满足条件 $1$，$B \prec C$ 满足条件 $1$。由这两个式子易得 $A^{\infty} < B^{\infty}$ 且 $B^{\infty} < C^{\infty}$，所以 $A^{\infty} < C^{\infty}$，所以 $A \prec C$。

- $A \prec B$ 满足条件 $1$，$B \prec C$ 满足条件 $2$。由 $A + B < B + A$ 得 $A^{\infty} < B^{\infty}$，由 $B < C$ 得 $B^{\infty} < C^{\infty}$，所以 $A \prec C$。

其余两种情况同理。

综上，证毕。

:::::::

证明完这个东西具有传递性后，$\preceq$ 显然也具有传递性。那也就一定存在 $S_{min}$ 使得 $S_{min}$ 在 $S_i$ 中满足 $\preceq$ 关系是最小的。

那么我们考虑 $K = +\infty$ 得情况。

很容易得出 $T_{\infty} = (S_{min})^{\infty}$。

那么我们考虑题目中正常的情况，当 $K$ 有限时，我们考虑 $T_K$ 一定为 $T_{\infty}$ 的一个前缀。

:::::::info[证明 2]
我们利用反证法：

若 $T_K$ 为最优解，但不是 $T_{\infty}$ 的一个前缀，那么：

- 若 $T_K > T_{\infty}$，则 $T_K < (S_{min})^K$，即 $(S_{min})^K$ 更优，所以不成立。

- 若 $T_K < T_{\infty}$，则 $(T_K)^{\infty} < T_{\infty}$，不满足 $T_{\infty}$ 最优，所以不成立。

综上，$T_K$ 一定为 $T_{\infty}$ 的一个前缀，证毕。
:::::::

所以有了这个结论，我们就可以直接 dp 了，这个是简单的，不细说了。

时间复杂度 $O(N|S|\log_2{N} + {|S|}^2K)$。

:::::::warning[警告/注意]
也许有些读者会认为 $T_K$ 不应该是 $(S_{min})^{K - 1} + C$ 吗，其中 $C$ 为 $S_{min}$ 的一个前缀。

但这个是错的，因为我已经试过了。

例如字符串 $A = \texttt{bba}, B = \texttt{b}, K = 2$，那么我们发现 $A \prec B$，若我们用上面的方法的话，将得到 $\texttt{bbab}$，但实际上 $T_K = \texttt{bb}$。
:::::::

十分好的题，只是证明一大坨。

::::success[AC Code]

写的有点魔怔。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define x first
#define y second
#define mp(Tx, Ty) make_pair(Tx, Ty)
#define For(Ti, Ta, Tb) for(auto Ti = (Ta); Ti <= (Tb); Ti++)
#define Dec(Ti, Ta, Tb) for(auto Ti = (Ta); Ti >= (Tb); Ti--)
#define debug(...) fprintf(stderr, __VA_ARGS__)
#define range(Tx) begin(Tx),end(Tx)
const int N = 1e5 + 5;
int n, k;
string s[N];
string inf;
bool cmp(string a, string b) {
	string c = "";
	for (auto i : a) c += i;
	for (auto i : b) c += i;
	string d = "";
	for (auto i : b) d += i;
	for (auto i : a) d += i;
	if (c == d) {
		return a < b;
	}
	return c < d;
}
int f[N * 10];
int pre[N * 10];
int g[15][15];
int main() {
	cin.tie(nullptr)->sync_with_stdio(false);
	cin >> n >> k;
	For(i, 1, n) cin >> s[i];
	sort(s + 1, s + n + 1, cmp);
	int len = (int)s[1].size();
	For(i, 0, len - 1) {
		For(j, 1, n) {
			int lenj = (int)s[j].size();
			if (lenj > len) continue;
			bool f = 1;
			For(k, 0, lenj - 1) {
				if (s[1][(i + k) % len] != s[j][k]) {
					f = 0;
					break;
				}
			}
			if (f) g[i + 1][lenj] = j;
		}
	}
	int lenk = len * k;
	For(i, 0, lenk) f[i] = -1e9;
	f[0] = 0;
	For(i, 0, lenk) {
		if (f[i] == k) break;
		int j = i % len + 1;
		For(k, 1, len) {
			if (g[j][k]) {
				if (i + k > lenk) break;
				if (f[i + k] < f[i] + 1) f[i + k] = f[i] + 1, pre[i + k] = g[j][k];
			}
		}
	}
	int now = 1e9;
	For(i, 1, lenk) {
		if (f[i] == k) {
			now = i;
			break;
		}
	}
	string ans = "";
	while (now != 0) {
		int len1 = s[pre[now]].size();
		Dec(i, len1 - 1, 0) ans += s[pre[now]][i];
		now -= len1;
	}
	reverse(range(ans));
	cout << ans;
	return 0;
}
```
::::

---

### 题解 3：AT_abc416_g [ABC416G] Concat (1st) 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2025-07-29 14:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6by7nv5l

# AT_abc416_g [ABC416G] Concat (1st) 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc416_g)。

一种不用官方题解的性质与证明的做法。

## 题意

其描述本身足够简洁，略。

## 思路

首先由于长度只有 $10$，把同一长度的串保留字典序最小的，这样就只有 $10$ 个串了。

考虑从后往前贪心。

枚举这 $10$ 个串，哪个串和当前答案串拼起来字典序最小的，就拼哪个，直到拼到 $k$ 个。

判断字典序最小，显然可以用二分加哈希。

代码实现细节，由于要往前面加，而类似 `s=t+s;` 这种代码的复杂度是 $O(|s|+|t|)$ 的，所以我们可以翻转序列变成往后加字符，这样每次就只需要 $O(V)$，这里 $V=10$。

总复杂度 $O(Vk\log n)$。

## AC 代码（非赛时）

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
#define int long long
const int N=1e6+50,B=131,mod=1e9+7;
int p[N];
void init(int n){p[0]=1;for(int i=1;i<=n;i++)p[i]=p[i-1]*B%mod;}
struct hsh
{
    int f[N],siz=0;
    void init(string &s){f[0]=1,siz=s.size()-1;for(int i=1;i<=siz;i++)f[i]=(f[i-1]*B%mod+s[i])%mod;}
    int get(int l,int r){return (f[r]-f[l-1]*p[r-l+1]%mod+mod)%mod;}
}ss[20],anss;
string s[20],ans="#";
int get(hsh &a,hsh &b,int len)
{
	if(len<=b.siz)return b.get(b.siz-len+1,b.siz);
	return (a.get(a.siz-(len-b.siz)+1,a.siz)*p[b.siz]%mod+b.get(1,b.siz))%mod;
}
bool checkmin(int i,int j)
{
	int l=0,r=min(ss[i].siz,ss[j].siz)+anss.siz,res=0;
	while(l<=r)
	{
		int mid=(l+r)>>1;
		if(get(anss,ss[i],mid)==get(anss,ss[j],mid))res=mid,l=mid+1;
		else r=mid-1;
	}
	res++;char a,b;
	if(res>ss[i].siz+anss.siz)return 1;
	if(res>ss[j].siz+anss.siz)return 0;
	if(res>ss[i].siz)a=ans[anss.siz-(res-ss[i].siz)+1];
	else a=s[i][ss[i].siz-res+1];
	if(res>ss[j].siz)b=ans[anss.siz-(res-ss[j].siz)+1];
	else b=s[j][ss[j].siz-res+1];
	return a<b;
}
signed main()
{
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n,k;cin>>n>>k;
	init(1e6);
	for(int i=1;i<=10;i++)
		for(int j=1;j<=i;j++)s[i].push_back('z');
	while(n--)
	{
		string t;cin>>t;
		s[t.size()]=min(s[t.size()],t);
	}
	for(int i=1;i<=10;i++)s[i].push_back('#'),reverse(s[i].begin(),s[i].end());
	for(int i=1;i<=10;i++)ss[i].init(s[i]);
	while(k--)
	{
		int minn=1;
		for(int i=2;i<=10;i++)
			if(checkmin(i,minn))minn=i;
		for(int i=1;i<=minn;i++)
		{
			ans.push_back(s[minn][i]);
			anss.f[anss.siz+i]=(anss.f[anss.siz+i-1]*B%mod+s[minn][i])%mod;
		}
		anss.siz+=ss[minn].siz;
	}
	ans.erase(ans.begin()),reverse(ans.begin(),ans.end());
	cout<<ans;
	return 0;
}
```

### 题外话

关于为什么不能从前往后考虑，其实是应该可以的，但是显然贪心是错的。

考虑 dp，设 $dp_{i,j}$ 表示当前总长度为 $i$，已经拼了 $j$ 个的字典序最小的字符串。

转移就是 $dp_{i,k}=\min\{dp_{j,k-1}+s_{i-j}\}$，其中 $s_{u}$ 表示长度为 $u$ 的串（多个的话取字典序最小的）。

由于长度最多只有 $10$ 所以转移是 $O(Vk)$ 的，同时第一维可以滚动到只有 $10$ 位，空间不会炸。

判断最小依然需要二分加哈希。

我们不需要真的转移字符串，那样是 $O(n)$ 的，我们转移其哈希数组即可。

为了方便输出答案，可能还需要记录决策点。

但是显然也是 $O(n)$ 的，这个时候就要请出可持久化线段树来转移哈希数组了。

总复杂度似乎是 $O(Vk\log^2 n)$ 的。

这太麻烦了，没写过代码，可能是假的（若假了请告知）。

---

### 题解 4：题解：AT_abc416_g [ABC416G] Concat (1st)

- 作者：Crazyouth（UID 766339）
- 发布时间：2025-07-27 16:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ajj59obe

## 分析

我们参考 [CF632C](https://codeforces.com/problemset/problem/632/C) 的过程，考虑先给这些串按照那道题中的方法排序，即对于串 $a,b$，若 $a+b<b+a$ 则把 $a$ 排在 $b$ 前面（这里 $+$ 定义为两个字符串连接起来，$<$ 定义为字典序更小）。排序后我们先考虑 $k=\infty$ 的情况，也就是我们要让这些串重复无穷多次字典序尽可能小，我们会注意到把最小串重复无穷多次就是最小的，证明如下：

- 设这个无穷串为 $I$，且它以 $S_x$ 开头，则因为我们要让它之后的字典序也尽可能小，那么 $I=S_x+I$，由此我们发现 $I$ 必定是某个串重复无穷多次。
- 设我们有某个 $y$，考虑 $S_y$ 重复 $|S_1|$ 次和 $S_1$ 重复 $|S_y|$ 次这两个串，它们长度相等，并且因为 $S$ 排过序，所以前者大于后者，故前者重复无穷多次大于后者重复无穷多次，所以 $S_1$ 重复无穷多次是最小的。

接下来证明答案必定是 $I$ 的一个前缀：

- 设最终答案为 $A$，若 $A>I$，那么 $A>I>kS_1$（这里 $kS_1$ 表示 $S_1$ 重复 $k$ 次），与 $A$ 字典序最小矛盾；
- 否则，有 $A<I$，那么如果它不是 $I$ 的一个前缀，那么 $A$ 重复无穷多次就比 $I$ 小了，与 $I$ 是最小的无穷长串矛盾。

所以我们只需要找到串起来 $k$ 个串使得它是 $I$ 的前缀并且最短就是答案了。

把问题看成用 $k$ 个串覆盖一个尽可能短的前缀，考虑 $f_{i,j}$ 表示当前串了 $i$ 个串并且下一个还没有覆盖的位置位于一个循环节中的第 $j$ 位，我们可以通过预处理找到每一个这种 $j$ 能转移到的位置，这种转移至多 $O(|S|^2)$ 个，则总复杂度 $O(|S|^2k)$。

## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N=1e5+10;
string s[N];
int dp[N][20];
vector<int> G[20];
int main()
{
	int n,k;
	cin>>n>>k;
	for(int i=1;i<=n;i++) cin>>s[i];
	sort(s+1,s+n+1,[](string a,string b){return a+b<b+a;});
	string str=s[1]+s[1];
	for(int i=1;i<=n;i++)
	{
		for(int j=0;j<s[1].size();j++)
		if(str.substr(j,s[i].size())==s[i]) G[j].push_back(j+s[i].size());
	}
	for(int i=0;i<s[1].size();i++) sort(G[i].begin(),G[i].end()),unique(G[i].begin(),G[i].end());
	memset(dp,0x3f,sizeof dp);
	dp[0][0]=0;
	for(int i=1;i<=k;i++)
	{
		for(int j=0;j<s[1].size();j++)
		{
			for(auto l:G[j])
			{
				if(l>=s[1].size())
				dp[i][l%(int)s[1].size()]=min(dp[i][l%(int)s[1].size()],dp[i-1][j]+1);
				else
				dp[i][l]=min(dp[i][l],dp[i-1][j]);
			}
		}
	}
	int ans=1e9;
	for(int i=0;i<s[1].size();i++)
	{
		if(dp[k][i]<1e9)
		ans=min(ans,dp[k][i]*(int)s[1].size()+i);
	}
	while(ans>=s[1].size())
	{
		cout<<s[1];
		ans-=s[1].size();
	}
	for(int i=1;i<=ans;i++) cout<<s[1][i-1];
}

---

### 题解 5：题解：AT_abc416_g [ABC416G] Concat (1st)

- 作者：masterhuang（UID 365021）
- 发布时间：2025-07-27 12:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zryhdbiv

不妨 $n,k$ 同阶。设最大字符串长度为 $L$，我结合两个题解的做法，这里给出一个 $\mathcal{O}(nL+L^2)$ 的好想好写做法。

## 官方题解结论

定义偏序关系 $A\prec B$ 表示 $(A+B,A)<(B+A,B)$，其中 $<$ 是字典序 $<$，而 $()$ 比较表示 `pair` 比较。

那么答案一定是 $\left(\min\limits_{\prec} S_{i}\right)^{\infty}$ 的前缀。

---

证明就考虑先证 $k\to \infty$ 的时候答案是 $\left(\min\limits_{\prec} S_{i}\right)^{\infty}$。

然后 $k$ 有限的时候，若答案 $ans_k$ 不是其前缀，则 $ans_k^{\infty}<\left(\min\limits_{\prec} S_{i}\right)^{\infty}$ 矛盾。

## [maspy 题解](https://atcoder.jp/contests/abc416/editorial/13546) 结论

注意到 $B<C\Leftrightarrow A+B<A+C$，但是 $B<C\nLeftrightarrow B+A<C+A$。

于是我们可以从后往前贪心，具体得：

* 初始化 $ANS$ 为空字符串。

* 选择 $S_i$，使得 $S_i + ANS$ 字典序最小，然后贪心插入 $ANS\gets S_i + ANS$。

这篇是可以直接维护的，具体参考链接里的题解。

## 结合

但是我们不如把两者结合起来。

记 $T=\min\limits_{\prec} S_{i}$，那么 $T^{\infty}$ 的前缀一定是 $T^{k}+T[1\sim x]$，

这表明了 $ans$ 非 $T^k$ 部分一定是 $T$ 的一个前缀，即长度 $\le |T|$。

于是我们执行第二篇题解的过程，直到长度达到 $|T|$，再往前加 $T^k$ 补齐次数即可。

代码好写的，跑得飞快。

[$\bf{record}$](https://atcoder.jp/contests/abc416/submissions/67986265)

#### 花絮

注意到赛事的 [这份代码](https://atcoder.jp/contests/abc416/submissions/67949542) 和我的做法是等价的，不过他没有像我这样发现这么多东西，感觉是猜结论选手。

不过还是要感谢这份代码，启发我想到这个思路。

---

### 题解 6：题解：AT_abc416_g [ABC416G] Concat (1st)

- 作者：lxyyw（UID 721429）
- 发布时间：2025-08-01 17:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i9icqwfo

我们充分发扬人类智慧：

把样例三中的 $k$ 放大，发现答案总是 `cbacbacbac...bac`。

假设 $n=3,k=15$，答案串前 $14$ 个都是 `cba` 这个串，只有在最后一个接了一个 `c`。为什么？显然你用 `cba` 的话后面会多出两个字母，肯定是不优的。

也就是说，我们要是确定答案串后面是什么，那你前面就无脑扔最优的串，所以我们可以从后往前来模拟这个加串的过程。

对于每一次循环，都将所有的字符串按照字典序排个序，然后取最小的那个，把它扔到当前答案串的前面。那么排序判断条件是什么？显然是在比较两个字符串 $a,b$ 的时候，看看 $a+ans$ 和 $b+ans$ 哪个小就行了。

循环的次数我们可以算出来，$15$ 以内差不多，所以代码就可以写出来了。

```cpp
#include <bits/stdc++.h>
using namespace std;
int n, k;
string s[100005], ans, c;
bool cmp(string a, string b)
{
	string a1 = a + ans, b1 = b + ans;
	return a1 <= b1;
}
int main()
{
	cin >> n >> k;
	for(int i = 1; i <= n; i++)
		cin >> s[i];
	for(int i = 1; i <= min(15, k); i++)
	{
		sort(s + 1, s + n + 1, cmp);
		ans = s[1] + ans;
		c = s[1];
	}
	for(int i = 1; i <= k - 15; i++)
		cout << c;
	cout << ans;
	return 0;
}
```

假如我们算不出来上界是在 $15$ 左右，可以把 `sort` 时的 $log$ 吃掉，不难发现只需要枚举一遍，和当前最优的比较一下就可以了，最后再排序一下。

```cpp
#include <bits/stdc++.h>
using namespace std;
int n, k;
string s[100005], ans, c;
bool cmp(string a, string b)
{
	string a1 = a + ans, b1 = b + ans;
	return a1 <= b1;
}
int main()
{
	cin >> n >> k;
	for(int i = 1; i <= n; i++)
		cin >> s[i];
	for(int i = 1; i <= min(100, k); i++)
	{
		int mi = 1;
		for(int j = 1; j <= n; j++)
			if(s[j] + ans < s[mi] + ans)
				mi = j;
		ans = s[mi] + ans;
	}
	sort(s + 1, s + 1 + n, cmp);
	for(int i = 1; i <= k - 100; i++)
		cout << s[1];
	cout << ans;
	return 0;
}
```

---

### 题解 7：题解：AT_abc416_g [ABC416G] Concat (1st)

- 作者：xzy090626（UID 562119）
- 发布时间：2025-07-29 19:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sq6ct8tv

提示：这篇题解中部分内容借鉴了官方题解的思路，但是相较而言省略了部分推导过程，直接进入做法部分。

首先，我们有一些前置的约定/定义：
- 以下的所有大写字母代表字符串；

- $X+Y$ 代表 $X$ 和 $Y$ 拼接起来形成的字符串；

- $X^n$ 代表 $X$ 重复 $n$ 次形成的字符串；

- $X<Y$ 代表 $X$ 的字典序小于 $Y$（注意，**本文中的 $<$ 不等同于 $\prec$**）。

- 以下设 $n,k$ 同阶。

我们考虑套路地定义一种全序关系：字符串 $X,Y(X\neq Y)$ 满足 $X\prec Y$ 当且仅当 $X+Y<Y+X$ 或 $(X+Y=Y+X) \land X< Y$。容易发现，它能构成一种全序关系，且**具有传递性**。因此，我们可以以 $O(n|S_i|\log n)$ 的复杂度将所有字符串按照它来排序。设排序后最小的字符串为 $T$。

举例而言，当 $X$ 为 `a`，$Y$ 为 `ab` 的时候，$X<Y$ 是成立的，但 $X\prec Y$ 不成立。

下面所说的字符串之间的比较，都以这种全序关系为准。

---

现在，我们给出本题的一个重要结论：答案串一定是 $T^{+\infty}$ 的一个前缀。

官方题解中对此给出了严谨的证明以及循序渐进的推导过程，但是我个人倾向于在赛时通过观察样例发现这一点（这个性质其实非常自然）。当然也可以这么理解：我们刚刚定义的全序关系使得答案串无法找到一个位置满足它与 $T^{+\infty}$ 对应位置的字符不同，否则这个位置所使用的 $S_i$（显然不是 $T$）一定比 $T$ 更小，矛盾。

这样，我们有了这条性质，就只需要找到可以构造出的前缀中最短的即可。可以考虑 dp，设 $f_i$ 代表当前答案串长度为 $i$，使用了最多的 $S_i$ 的个数。这样每次枚举 $j\in[i-10,i-1]$、尝试让前缀串的 $[j+1,i]$ 作为一个新的 $S_i$ 拼入串中即可。至于如何取前缀串的某一区间，可以直接暴力把前缀串做出来。

这里可以使用字符串哈希，当然也可以用 map 直接实现，复杂度为 $O(n|S_i|^2\log n)$。当然，如果这里你使用哈希、且前面不排序而是直接找到最小的 $T$，那也可以做到 $O(n|S_i|^2)$。


代码仅作参考，跑了九百多毫秒，不能要了。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 1e6 + 7;
string s[N],t;
int dp[N];
int n,k;
map<string,int>mp;
signed main(){
	memset(dp,0xcf,sizeof dp);
	ios::sync_with_stdio(0);
	cin.tie(nullptr);
	cout.tie(nullptr);
	cin>>n>>k;
	for(int i=1;i<=n;++i){
		cin>>s[i];
		mp[s[i]] = 1;
	}
	sort(s+1,s+n+1,[&](auto x,auto y){
		return (x+y<y+x) || (x<y && x+y==y+x);
	});
	string S = " ";
	for(int i=1;i<=k;++i) S += s[1];
	dp[0] = 0;
	for(int i=1;i<(int)S.size();++i){
		string cur;
		for(int j=i;j>=i-10 && j;--j){
			cur = S[j] + cur;
			if(mp[cur]) dp[i] = max(dp[i],dp[j-1]+1);
		}
		cout<<S[i];
		if(dp[i]==k) return 0;
	}
	return 0;
}
```

---

### 题解 8：Solution AT_abc416_g [ABC416G] Concat (1st)

- 作者：UniGravity（UID 582360）
- 发布时间：2025-07-27 10:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/caqyh91x

直接从前往后贪其实有点困难，但是发现从后往前贪心是正确的。即后面的选择不会影响前面。

考虑每次往答案串 $S$ 前加入一个字符串 $T$，显然只要找出字典序最小的 $T+S$。可以通过二分 hash 的方式比较两个串，这样做是 $O(KN\log |S|)$ 的。

注意到题目给出的性质：所有串长度均不超过 $10$。发现对于长度相等的串可以直接贪心，此时字典序最小的那个一定优于其它的串。因此有用的串只有 $10$ 个。于是做完了。

[代码。](https://atcoder.jp/contests/abc416/submissions/67967120)

---

### 题解 9：G - Concat (1st)

- 作者：qqqaaazzz_qwq（UID 616711）
- 发布时间：2025-07-26 22:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rb0p6oxj

`96:07` 一遍通过此题，纪念。

发现字符串的长度参差不齐，非常难受，所以我们考虑一种古老的方法：逐位确定答案。

当前前缀可能成为某个 $f$ 的前缀，充要条件为：**这个串可以被划分成“若干个给定字符串”和“某个给定字符串的一个前缀”**。

举个例子：

```
n = 2
bbab
bbba

S = "bbabbbbabba" is ok

because

bbab|bbba|bba(b)
```

所以现在问题是如何快速判断当前生成的字符串 $s$ 是不是合法的。

不妨设计一个 DP，$f_i$ 表示 $s_{1\sim i}$ 能不能被划分成若干个给定字符串。在末尾加上某个字符之后，看看是否存在一个断点 $j$，满足 $f_j=1$ 且 $s_{j+1} \sim s_i$ 是某个给定字符串的前缀。更新 $f$ 数组也是容易的。这样我们就解决了 $k=\infty$ 的问题。

当 $k \neq \infty$ 的时候，我们相当于在这个长长的字符串里面找到最小的 $i$，满足 $s_{1 \sim i}$ 可以被划分成 $k$ 个给定字符串。其实只需要将 $f$ 数组的含义改为“最多划分成多少个给定字符串”就好啦，当 $f_i \geq k$ 的时候，把 $s_{1\sim i}$ 输出即可。 

可能需要一些实现上的细节，比如判断 $s_{j+1} \sim s_i$ 是否合法，可以随着 $i$ 的增大动态更新 $j+1$ 走到字典树上的位置。这样时间复杂度为 $\Theta(maxlen^2 k)$，轻松通过。

```cpp
#include <bits/stdc++.h>
#define FAST ios::sync_with_stdio(false);cin.tie(0);cout.tie(0)
using namespace std;
/*
孤独摇滚！
好看
by qqqaaazzz

ABC 416

我们尝试确定下一位是什么，然后看看加上之后是否可行，
如果可行那么最多塞多少个串 
先最小化字典序，然后最小化长度 
*/
int n,k;
string s[1000010];
int f[1000010];//f[i] 表示这个前缀最多被切成多少份？ 
int walk[1000010];//walk[i] 表示走到现在走到哪里啦？ 
struct Node{
	int c[26];
	bool end;
	int minn;//最小的儿子 
};
Node t[1000010];
int idx;

signed main()
{
	cin >> n >> k;
	for (int i=1;i<=n;i++){
		cin >> s[i];
		int cur = 0;
		for (auto j : s[i]){
			if(t[cur].c[j-'a']==0) t[cur].c[j-'a'] = ++idx;
			cur = t[cur].c[j-'a'];
		}
		t[cur].end = 1;
	}
	for (int i=0;i<=idx;i++){
		t[i].minn = 1e9;
		for (int j=0;j<26;j++){
			if(t[i].c[j]){
				t[i].minn = j;
				break;
			}
		}
	}
	memset(f,-0x3f,sizeof(f));
	//开始动态构造
	f[0] = 0;
	walk[0] = 0;
	for (int i=1;;i++){
		int l = max(0,i-10);
		int can = 1e9;
		for (int j=l;j<=i-1;j++){
			if(f[j]>=0&&walk[j]!=-1){
				can = min(can,t[walk[j]].minn);
			}
		}
		char res = can+'a';
		cout << res;
		//计算 f[i]
		for (int j=l;j<=i-1;j++){
			if(walk[j]==-1) continue;
			if(t[walk[j]].c[can]==0){
				walk[j] = -1;
				continue;
			}
			walk[j] = t[walk[j]].c[can];
			if(f[j]>=0&&t[walk[j]].end) f[i] = max(f[i],f[j]+1);
		}
		walk[i] = 0;
		if(f[i]==k) return 0;
	} 
	return 0;
}
```

---

### 题解 10：[AT_abc416_g] [ABC416G] Concat (1st) 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2026-02-01 20:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nimpz1ws

读完题目并观察样例，首先想到答案一定形如某个 $S_i$ 不断循环，大概证明方法是往这个循环串里面塞一个其他的 $S_j$，如果更优那还不如直接用 $S_j$ 的循环串。

关于找到最小的循环串，可以直接暴力匹配，直到两个串都恰好循环到末尾，单次比较是 $\mathcal{O}(\operatorname{lcm}(|S_i|,|S_j|))$ 的。

然后直接 dp 来凑这个循环串，设 $f_{i,j}$ 表示已经放了 $i$ 个串，最后一个是循环节第 $j-1$ 位的最少循环节个数，有 $f_{i,j}+b_{j,c}\to f_{i+1,c}$，其中 $b_{j,c}$ 表示用一个 $S_x$ 从循环节第 $j$ 位跳到循环节第 $c-1$ 位，最少需要跨过多少个循环节，可以 $\mathcal{O}(nm^2)$ 暴力求出，其中 $m\le 10$。dp 也是这个复杂度。

于是最终时间复杂度 $\mathcal{O}(nm^2)$。

:::info[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
#define pob pop_back
#define mp make_pair
using namespace std;
typedef long long ll;
typedef double db;
const ll maxn=100007,ee=1e18;
ll n,k,m,f[maxn][17],mat[17][17],ans;
string s[maxn],T;
void ups(ll &a,ll b){a=min(a,b);}
bool comp(string &a,string &b){
	ll c1=0,c2=0,la=a.size(),lb=b.size();
	for(ll i=0;;i++){
		if(a[c1]<b[c2]) return 1;
		else if(a[c1]>b[c2]) return 0;
		c1=(c1+1)%la,c2=(c2+1)%lb;
		if(!c1&&!c2) return (la<lb);
	}
	return 0;
}
int main(void){
	//freopen("data.in","r",stdin);
	//freopen("data.out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>k,T.push_back(127);
	for(ll i=1;i<=n;i++){
		cin>>s[i];
		if(comp(s[i],T)) T=s[i];
	}
	m=T.size();
	for(ll i=1;i<=4;i++) T=T+T;
	memset(mat,0x3f,sizeof(mat));
	for(ll i=1;i<=n;i++){
		for(ll j=0,len;j<m;j++){
			len=s[i].size();
			if(T.substr(j,len)==s[i]){
				ups(mat[j][(j+len)%m],(j+len)/m-j/m);
			}
		}
	}
	memset(f,0x3f,sizeof(f));
	f[0][0]=0;
	for(ll i=1;i<=k;i++){
		for(ll j=0;j<m;j++)
			for(ll c=0;c<m;c++) ups(f[i][c],f[i-1][j]+mat[j][c]);
	}
	ans=ee;
	for(ll i=0;i<m;i++)if(f[k][i]<=k) ans=min(ans,f[k][i]*m+i);
	for(ll i=0;i<ans;i++) cout<<T[i%m];
	cout<<"\n";
	return 0;
}
```
:::

---

### 题解 11：【copied】题解：AT_abc416_g [ABC416G] Concat (1st)

- 作者：Ivan422（UID 662425）
- 发布时间：2025-07-27 21:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qymkl4us

这是一道比 F 简单的题，请放心食用。

题意：你有 $n$ 个字符串，你可以任意在这 $n$ 个字符串选择 $k$ 次连接成一个字符串，可以**重复选择**。这会组成 $n^k$ 个**可能重复**的字符串，问其中字典序最小的字符串是什么。

数据范围：$n,k\leq 10^5$，字符串长度 $\leq 10$。

这题的突破点就在这个字符串长度上。我们先考虑如何拼凑出字典序最小的字符串。简化问题，让所有字符串长度都相等，那么我们发现**选取字典序最小的字符串**来拼接 $k$ 次就是最优的。那么根据这一点，我们就可以把 $n$ 个字符串缩成 $10$ 个以下的字符串。

之后我们考虑怎么样才能最优**不同长度**字符串的拼接问题。我们发现，可以构造一个贪心的算法：设原有的拼接 $i$ 次的字符串为 $f_i$，不断在字符串的**前面**增加，就能构造出最优字符串。

为什么**一定要在前面**呢？因为加在后面**不一定能构造出**字典序最小的字符串，这点样例已经给了提示。我们发现，在样例（见最后一个样例）中，存在一种**前缀包含**的情况，这时字典序最小并不是**单个字符串**字典序最小的情况，而是考虑**重复后**可能的最小字典序。你可以尝试用最后一个样例的各个字符串来不停重复，就会发现**字典序最小**的字符串重复后**不再是**字典序最小的了。反之，当你往原先字符串往前加，就能充分利用**原字符串字典序小**的性质。结合样例体会可以更加容易理解。

之后我们直接倒着做，往前加字符串，结果你无法通过。因为字符串的长度最终会达到 $10k$，是 $10^6$ 量级的。如果直接赋值最小字典序的字符串，时间**无法接受**。~~这点蒟蒻已经替各位大佬尝试过了。~~

::::info[错误代码]{open}
```cpp lines=20-23
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+10,M=15;
int n,k;
string t,f[N];
vector<string>sz[M],us;
signed main(){
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>t;
		int len=t.size();
		sz[len].push_back(t);
	}
	for(int i=1;i<=10;i++)if(sz[i].size()){
		sort(sz[i].begin(),sz[i].end());
		us.push_back(sz[i][0]);
	}
	for(int i=0;i<k;i++){
		string minn="zzzzzzzzzz"+f[i];
        // 超时部分
		for(auto s:us) 
			minn=min(minn,s+f[i]);
		f[i+1]=minn;
	}
	cout<<f[k];
	return 0;
}
```

::::

之后是人类智慧时间！首先，我们考虑优化赋值部分。注意到普通字符串**在前面增加字符**一般是使用**赋值**的操作。这是无法接受的。但是每一次增加的字符串只有 $10$ 个以内的字符，我们可以翻转存储字符串，每一次只在字符串**后面加**就可以在规定时间内完成，注意最后输出要翻回来。

然后，我们对于字符串的比对不够优。注意到每一个更新后的字符串后半部分都是原先的 $f_{i-1}$。这里可以只截取其中的部分字符，只要满足把需要比对的字符串填充到 $100$ 个长度即可。至于为什么是 $100$ 个，只是为了让字符串对齐，其实开到 $50$ 也是可以的。什么？你说开到 $11$ 会被卡掉两个点？所以是要保险一点的。

最后是完整代码。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+10,M=15;
int n,k;
string t,f;
vector<string>sz[M],us;
signed main(){
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>t;
		int len=t.size();
		sz[len].push_back(t);
	}
	for(int i=1;i<=10;i++)if(sz[i].size()){
		sort(sz[i].begin(),sz[i].end());
		us.push_back(sz[i][0]);
	}
	for(int i=1;i<=k;i++){
		string cho="|",cc;
		for(auto s:us){
			string range=s;
			for(int j=f.size()-1;j>=0&&range.size()<100;j--)
				range+=f[j];
			if(range<cho)
				cho=range,cc=s;
		}
		reverse(cc.begin(),cc.end());
		f+=cc;
	}
	reverse(f.begin(),f.end());
	cout<<f;
	return 0;
}

```

---

