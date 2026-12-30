# AT_arc194_d [ARC194D] Reverse Brackets

- 难度：提高+/省选−（difficulty=5）
- 标签：树形 DP, 哈希 hashing, 组合数学, 排列组合
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc194_d

## 题目描述

满足以下任一条件的字符串定义为**合法括号序列**：
- 空字符串
- 存在某个正确括号序列 $A$，将 `(`、$A$、`)` 按此顺序连接形成的字符串
- 存在非空的正确括号序列 $A$ 和 $B$，将 $A$ 和 $B$ 按此顺序连接形成的字符串

给定一个长度为 $N$ 的合法括号序列 $S$。你可以进行任意次以下操作：
- 选择 $S$ 的一个连续子字符串（该子字符串本身必须是合法括号序列），将其 _反転_ 。

这里，将 $S$ 的第 $l$ 到第 $r$ 个字符组成的连续子字符串 _反転_ 的定义如下：
- 对于满足 $l \leq i \leq r$ 的所有整数 $i$，同时将 $S_i$ 替换为：若 $S_{l+r-i}$ 是 `(` 则替换为 `)`，若 $S_{l+r-i}$ 是 `)` 则替换为 `(`。（注意：此处的 _反転_ 定义与通常的 _反转_ 不同）

请计算操作结束后可能存在的不同 $S$ 的数量，结果对 $998244353$ 取模。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$  
> $S$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
6
(())()
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
2
()
```

### 样例输出 #2

```text
1
```

## 提示

### 约束条件
- $1 \leq N \leq 5000$
- $|S|=N$
- $S$ 是正确括号序列

### 样例解释 1

例如，通过以下操作可以将 $S$ 变为 `()(())`：
- 选择 $S$ 的第 $1$ 到第 $6$ 个字符作为连续子字符串（这是一个合法括号序列）。此时 $S$ 变为 `()(())`。

其他可以生成的 $S$ 只有 `(())()`。因此答案为 $2$。

翻译由 DeepSeek R1 完成

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：AT_arc194_d 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2025-03-10 23:12
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/xo7m3wc3

推荐类似题目：[CF149D](https://www.luogu.com.cn/problem/CF149D)。

每次翻转区间内的括号，不妨考虑交换相邻的两个括号，也就相当于冒泡排序，所以就等于括号可以重排。

考虑 dp。设状态 $f_{l,r}$ 表示区间 $[l,r]$ 的答案，由于区间的枚举没有规律，因此需要用 dfs 进行求解。

对于括号序列，我们可以这么 dp。先对括号序列用栈进行一次匹配，求得每个括号匹配的那个括号，记录这个括号的下标，记作 $match_i$。

+ 边界情况：$l+1=r$，说明这个区间是一对括号，此时 $f_{l,r}$ 显然为 $1$。

+ 如果 $match_l=r$，说明 $[l,r]$ 外面是一对括号里面包着一坨括号，类似这样 $\texttt{\red(()(())\red)}$。此时直接求解 $[l+1,r-1]$，由于外面套一个括号对答案没有影响，因此 $f_{l,r}=f_{l+1,r-1}$。

+ 否则，$[l,r]$ 肯定是一坨括号连在一起，类似这样 $\texttt{\red(()\red)\red(()()\red)}$。于是直接求解红色的括号，那么 $f_{l,r}$ 就是这几个小括号的答案乘在一起。但是发现括号是可以重排的，因此答案还需要乘上这些括号重排的个数。

计算一个长度为 $n$ 的序列不同的排列个数，答案就是 $n!$，序列中每一种数字重复的话都会重复贡献，因此还要除以每一种数字的重复次数的阶乘。换句话讲，假设其中有 $cnt$ 种数字，每种数字出现 $m_i$ 次，那么排列个数就是 $\displaystyle\frac{n!}{m_1!\cdot m_2!\dots m_{cnt}!}$。

但是如果你这么做就想过题的话，还是太简单了。对于 $\texttt{\red(()(())\red)\red((())()\red)}$ 这组数据，按照我们刚才的计算方法，$f_{1,8}=2,f_{9,16}=2$。因为 $[1,8],[9,16]$ 不相同，所以 $f_{1,16}=2\cdot f_{1,8}\cdot f_{9,16}=8$。这显然是不对的，因为 $[1,8]$ 和 $[9,16]$ 里面的括号是本质上相同的，会重复统计一次，因此正确答案应该是 $4$。

所以，我们在每次 dfs 求解完后，需要对当前区间内的括号按某种方法进行排序来规避这个问题，例如选用括号的哈希值从小到大进行排序。

绝对不会告诉你我赛时括号匹配的时候栈开成 `char` 了导致没过。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mod 998244353
#define N 5005
using namespace std;
struct Data{int l,r,Hash;};
int n,f[N][N],match[N],fac[N],inv[N],a[N],vis[N];
char c[N],tmp[N];
bool cmp(Data x,Data y){return x.Hash<y.Hash;}
int Hash(int l,int r)//计算[l,r]的Hash
{
	int res=0;
	for(int i=l;i<=r;i++)
	{
		res=res*2%mod;
		if(c[i]==')') res+=2;
		else res++;
	}
	return res%mod;
}
void fun()//括号匹配
{
	int s[N];
	int len=0;
	for(int i=1;i<=n;i++)
	{
		if(len&&c[s[len]]=='('&&c[i]==')')
		{
			match[s[len]]=i;
			match[i]=s[len];
			len--;
		}
		else s[++len]=i;
	}
	return;
}
int get(vector<int>&v)//计算排列个数
{
	int len=0,cnt,res;
	for(int i:v) a[++len]=i;
	sort(a+1,a+len+1);
	len=unique(a+1,a+len+1)-a-1;
	for(int i=0;i<v.size();i++) v[i]=lower_bound(a+1,a+len+1,v[i])-a;
	for(int i=1;i<=len;i++) vis[i]=0;
	for(int i:v) vis[i]++;
	cnt=v.size();
	res=fac[cnt];
	for(int i=1;i<=len;i++) res=res*inv[vis[i]]%mod;
	return res;
}
void cpy(int l,int r,vector<Data>&v)//对括号进行排序，把排序后的信息复制到原字符数组
{
	int now=l;
	for(int i=0;i<v.size();i++)
	{
		for(int j=now;j<=now+v[i].r-v[i].l;j++) tmp[j]=c[j-now+v[i].l];
		now=now+v[i].r-v[i].l+1;
	}
	for(int i=l;i<=r;i++) c[i]=tmp[i];
	return;
}
void dfs(int l,int r)//dfs求解
{
	if(l+1==r)
	{
		f[l][r]=1;
		return;
	}
	if(match[l]==r)
	{
		dfs(l+1,r-1);
		f[l][r]=f[l+1][r-1];
		return;
	}
	int now=l,res=1;
	vector<int>v;
	vector<Data>tmp;//把每对括号的信息存在tmp里面
	while(now<=r)
	{
		dfs(now,match[now]);
		res=res*f[now][match[now]]%mod;
		v.push_back(Hash(now,match[now]));
		tmp.push_back(Data{now,match[now],Hash(now,match[now])});
		now=match[now]+1;
	}
	res=res*get(v)%mod;
	f[l][r]=res;
	sort(tmp.begin(),tmp.end(),cmp);
	cpy(l,r,tmp);
	return;
}
int Pow(int x,int y)
{
	int res=1;
	while(y)
	{
		if(y&1) res=res*x%mod;
		x=x*x%mod;
		y>>=1;
	}
	return res;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>c[i];
	fac[0]=1;
	for(int i=1;i<=n;i++) fac[i]=fac[i-1]*i%mod;
	for(int i=0;i<=n;i++) inv[i]=Pow(fac[i],mod-2);
	fun();
	dfs(1,n);
	cout<<f[1][n];
	return 0;
}
```

---

### 题解 2：AT_arc194_d

- 作者：Nightsky_Stars（UID 468817）
- 发布时间：2025-03-14 17:30
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/97i9tey6

# 思路

首先考虑把括号序变成树状结构，由于每一括号序都唯一对应一棵树，那么答案就是对每个节点可以重排儿子，问有多少种树的形态。但是树可能会重复，我们可以用树哈希去重（[不会树哈希的点这里](https://oiwiki.com/graph/tree-hash/)），然后来求答案。

设子树的个数为 $n$，重复的个数为 $m$，显然答案为：$\frac{A_{n}^{n}}{A_{m}^{m}}$。

# CODE


```cpp
#include<bits/stdc++.h>
using namespace std;
typedef unsigned long long ll;
const ll k=std::mt19937_64(time(nullptr))();
const ll maxn=5e3+10;
ll n,ans,h[maxn],jc[maxn],inv[maxn],mod=998244353;
vector<ll> e[maxn];
stack<ll> s;
unordered_map<ll,ll> mp;
ll js(ll x){//随机数
  x^=k;
  x^=x<<13;
  x^=x>>7;
  x^=x<<17;
  x^=k;
  return x;
}
ll ksm(ll x,ll k){
	ll res=1;
	while(k){
		if(k&1) res=res*x%mod;
		x=x*x%mod;
		k>>=1;
	}
	return res;
}
void dfs(ll u){
	h[u]=1;//求当前节点的哈希值
	for(auto v:e[u]){//计算子树哈希值
		dfs(v);
		h[u]+=js(h[v]);
	}
	mp.clear();
	for(auto v:e[u]){
		mp[h[v]]++;
	}
	ans=ans*jc[e[u].size()]%mod;//子节点排列总数
	for(auto i:mp){
		ans=ans*inv[i.second]%mod;//相同子树结构去重
	}
}
int main(){
	#ifdef ONLINE_JUDGE
	ios::sync_with_stdio(0);
	#endif
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	s.push(0);
	for(ll i=1;i<=n;i++){//括号序列转为树结构
		char x;
		cin>>x;
		if(x=='(') e[s.top()].emplace_back(i),s.push(i);
		else s.pop();
	}
	ans=1;
	jc[0]=1;//求n的阶乘的逆元
	for(ll i=1;i<=n;i++){
		jc[i]=jc[i-1]*i%mod;
	}
	inv[n]=ksm(jc[n],mod-2);
	for(ll i=n;i>=1;i--){
		inv[i-1]=inv[i]*i%mod;
	}
	dfs(0);
	cout<<ans<<"\n";
	#ifndef ONLINE_JUDGE
	system("pause");
	#endif
	return 0;
}
```

---

### 题解 3：题解：AT_arc194_d [ARC194D] Reverse Brackets

- 作者：suzhikz（UID 800499）
- 发布时间：2025-03-14 21:34
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3l2ms4f9

其实是第一个能独立口胡的思维紫题？

首先发现长度比较短，能接受平方级别的算法。

然后发现题目这种操作就是将一段合法括号序列对称一下。发现这种操作类似于冒泡排序。

现将一个大串转化为小串，满足每个小串的第一个字符和最后一个是匹配的且小串要尽量长。

我们这样转化后就可以离散下，然后就变成了有重复物品的排列问题。答案就是排列数乘上每个小串的答案。这样我们就可以不断分治下去做了。

转化长这样，可以画张图理解。


```cpp
  stack<int>s;
	for(int i=1;i<=n;i++){
		if(c[i]=='('){
			s.push(i);
		}else{
			rr[s.top()]=i;rr[i]=s.top();s.pop();
		}
	}
```

如何判断两个串是否本质相同（即能通过操作变得相同）？这个东西可以用和哈希直接做。


```cpp
int C[N][N];
il pii dfs(int l,int r){//第一个是哈希，第二个是答案
//	cout<<l<<' '<<r<<endl;
	if(r==l+1)return make_pair(1,1);
	int k=l+1;
	map<int,int>ans,cnt;
	while(k<r){
		pii tmp=dfs(k,rr[k]);k=rr[k]+1;
		ans[tmp.first]=tmp.second;
		cnt[tmp.first]++;
	}
	ll re=1,has=1,pre=0;
	for(auto i:ans){
		has=(has+1ll*i.first*cnt[i.first]%MOD)%MOD;
		re=1ll*re*qpow(i.second,cnt[i.first])%mod;
		re=1ll*re*C[pre+cnt[i.first]][cnt[i.first]]%mod;
		pre+=cnt[i.first];
	}
	has=1ll*has*P%MOD;
	return make_pair(has,re);
}
int main(){
	for(int i=0;i<N;i++){
		C[i][0]=1;
		for(int j=1;j<=i;j++){
			C[i][j]=(C[i-1][j-1]+C[i-1][j])%mod;
		}
	}
	read(n);
	scanf("%s",c+1);
	stack<int>s;
	for(int i=1;i<=n;i++){
		if(c[i]=='('){
			s.push(i);
		}else{
			rr[s.top()]=i;rr[i]=s.top();s.pop();
		}
	}
	cout<<dfs(0,n+1).second;
	return 0;
}
```

---

### 题解 4：ARC194D 题解

- 作者：sodalyghat（UID 287076）
- 发布时间：2025-03-14 22:17
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/790zhxka

### 分析
先考虑贡献如何计算。把括号序列建成树，那么 $f_u$ 就是对于每一个儿子 $v$ 先乘上其内部的方案，然后由于其翻转方式的定义，显然儿子之间的顺序可以是任意的，因此直接阶乘算一下就好。考虑这样有什么问题。可以发现两个儿子如果其内部构成相同，那么儿子之间排序的时候是会计算重复的。然后就是考虑如何判断两个儿子本质是否相同了，这个显然可以哈希做。但是这个哈希和平常的哈希有些不同，因为我们定义的相等是不一样的。我们需要构造一种方式使得两个子树只要同构就是相等的。这里我选择的是对儿子的哈希值排序。具体实现，我没有把树建出来，而是每次现求子树的区间。
### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
namespace Luo_ty{
	const int MAXN = 5005, mod = 998244353;
	char ch[MAXN];
	ull h[MAXN], base[MAXN];
	int _h[MAXN], _base[MAXN];
	ull hash(int l, int r){
		return h[r] - h[l - 1] * base[r - l + 1];
	}
	int _hash(int l, int r){
		return (_h[r] - 1ll * _h[l - 1] * _base[r - l + 1] % mod + mod) % mod; 
	}
	int f[MAXN][MAXN];
	int stk[MAXN], top;
	struct node{
		int len;
		int _hash;
		ull hash;
	};
	bool cmp(node a, node b){
		return a.hash < b.hash;
	}
	int pre[MAXN], _pre[MAXN];
	int ksm(int a, int pow){
		int ans = 1;
		while(pow){
			if(pow & 1) ans = 1ll * ans * a % mod;
			a = 1ll * a * a % mod;
			pow >>= 1; 
		}
		return ans;
	}
	node solve(int l, int r){
		if(r - l == 1){
			f[l][r] = 1;
			return (node){2, _hash(l, r), hash(l, r)};
		}
		int top = 0, lst = l, num = 0;
		vector<node> now;
		f[l][r] = 1;
		for(int i = l;i <= r;i++){
			if(ch[i] == '('){
				top++;
			}
			else{
				top--;
			}
			if(top == 0){
				if(i == r && lst == l){
					node tmp = solve(l + 1, r - 1);
					f[l][r] = f[l + 1][r - 1];
					int _hnow = '(';
					ull hnow = '(';
					_hnow = (1ll * _hnow * _base[tmp.len] + tmp._hash) % mod;
					hnow = hnow * base[tmp.len] + tmp.hash;
					_hnow = (1ll * _hnow * _base[1] + ')') % mod;
					hnow = hnow * base[1] + ')';
					return (node){r - l + 1, _hnow, hnow}; 
				}
				node tmp = solve(lst, i);
				now.push_back(tmp);
				num++;
				f[l][r] = 1ll * f[l][r] * f[lst][i] % mod;
				lst = i + 1;
			}
		}
		f[l][r] = 1ll * f[l][r] * pre[num] % mod;
		sort(now.begin(), now.end(), cmp);
		ull hnow = '(';
		int _hnow = '(';
		int cnt = 0;
		ull last = 0;
		lst = 0;
		for(node i : now){
			if(i.hash == last && i._hash == lst){
				cnt++; 
			}
			else{
				f[l][r] = 1ll * f[l][r] * _pre[cnt] % mod;
				cnt = 1;
			}
			last = i.hash;
			lst = i._hash;
			hnow = hnow * base[i.len] + i.hash;
			_hnow = (1ll * _hnow * _base[i.len] + i._hash) % mod;
		}
		f[l][r] = 1ll * f[l][r] * _pre[cnt] % mod;
		hnow = hnow * base[1] + ')';
		_hnow = (1ll * _hnow * _base[1] + ')') % mod; 
		now.clear(); 
		return (node){r - l + 1, _hnow, hnow};
	}
	int main(){
		int n;
		scanf("%d%s", &n, ch + 1);
		pre[0] = 1;
		for(int i = 1;i <= n;i++){
			pre[i] = 1ll * pre[i - 1] * i % mod;
		}
		_pre[n] = ksm(pre[n], mod - 2);
		for(int i = n - 1;~i;i--){
			_pre[i] = 1ll * _pre[i + 1] * (i + 1) % mod;
		}
		base[0] = 1;
		base[1] = 31;
		_base[0] = 1;
		_base[1] = 131;
		for(int i = 2;i <= n;i++){
			base[i] = base[i - 1] * base[1];
			_base[i] = 1ll * _base[i - 1] * _base[1] % mod;
		}
		for(int i = 1;i <= n;i++){
			h[i] = h[i - 1] * base[1] + ch[i];
			_h[i] = (1ll * _h[i - 1] * _base[1] + ch[i]) % mod;
		}
		solve(1, n);
		printf("%d", f[1][n]);
		return 0;
	}
}
int main(){
	return Luo_ty::main();
}//International Milan is the best team.
```

---

### 题解 5：题解：AT_arc194_d [ARC194D] Reverse Brackets

- 作者：ForgetOIDuck（UID 464712）
- 发布时间：2025-07-26 18:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q2qgjea3

~~因为我没办法独立切紫（差一点），所以建议降蓝。~~

### 题意

给定一个长度为 $n$ 的合法括号序列，可以任意次操作某一个合法括号序列子串使其旋转 $180^\circ$（我们就称之为翻转）。求最终可能的原串方案数。

### 思路

注意到一些性质：

- 一个合法括号序列 `T` 肯定为 `(A)(B)...(C)` 的形式，其中 `A,B,C...` 为合法括号序列。翻转后 `A,B,C...` 肯定还是合法括号序列，并且其内部的括号序列不会跑到外面来。

- 可以证明，我们可以通过任意次操作改变 `A,B,C...` 使其成为你想要的顺序，其内部的括号序列顺序也可以任意改变。

若我们建树，令 `A,B,C...` 都为 `T` 的儿子，那么问题转化为：求一棵有根树的不同形态数量，其中可以将儿子任意重排。

之所以可以建树是因为合法括号序列与建出来的树是一一对应的（和欧拉序有点像）。

但是建完树发现可能有多个根。于是我们在整个合法括号序列外面统一加一对括号，这样就只有一个根了。

很明显可以树形 dp。设 $dp_x$ 为以 $x$ 为根子树内的答案。

这个东西是可重集的排列数，若 $x$ 有 $n$ 个儿子，第 $i$ 个儿子为 $son_i$；有 $k$ 种**本质相同**的子树形态，第 $i$ 种的个数为 $c_i$，则有：
$$
dp_x=\frac{(\sum\limits_{i=1}^k c_i)!}{\prod\limits_{i=1}^k (c_i!)}\times \prod\limits_{i=1}^{n}dp_{son_i}
$$
对于这个公式的解释：我们先将所有儿子**不考虑本质相同地**任意重排，总方案数就是总儿子数量的排列数；由于每种子树相互独立，之后我们对每种子树 $i$ 分开考虑。

若其他儿子已经确定了位置，那么子树 $i$ 肯定只有一种填入方案。但是在刚刚计算总方案数中由于我们给每个儿子都编了号导致这一种填入方案被算了 $c_i!$ 次，所以要除掉。

求两棵子树是否本质相同，我们使用哈希。

注意维护哈希时**一定要在树上维护，不能提前在括号序列上维护**，因为两棵本质相同的子树在合法括号序列上的形态可能是不一样的。我就因为这个吃了七发时。

这里我直接在树形 dp 时让儿子根据其哈希值**排序**并按照顺序连接起来，更新 $x$ 的哈希值，这样只要某棵子树的哈希值与 $x$ 相等那就和 $x$ 的子树本质相同。同时排序还刚好方便我们对本质相同的子树个数进行处理。

别忘了算完儿子的哈希值连接起来，最后给 $x$ 在外面增加自己的那对括号。

如果你害怕出题人卡你哈希可以使用双哈希。

时间复杂度 $O(n\log n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
ll n, len, rt, p2[5002], cnt[5002], az[5002], jc[5002], inv[5002];
vector<ll> stk[5002];
char s[5002];
struct node {
	ll dp, l, r, hs;
	vector<ll> son;
}tr[5002];
bool cmp(ll bz, ll cz) {
	return tr[bz].hs < tr[cz].hs; 
}
ll qmi(ll x, ll y) {
	ll res = 1;
	while (y) res = res * (y & 1 ? x : 1) % mod, x = x * x % mod, y >>= 1;
	return res;
}
void dfs(ll x) {
	ll l = tr[x].son.size();
	if (!l) return tr[x].dp = tr[x].hs = 1, void(0);
	for (ll i = 0; i < l; i ++ ) dfs(tr[x].son[i]);
	sort(tr[x].son.begin(), tr[x].son.end(), cmp); // 给儿子按照哈希值排序
	tr[x].dp = jc[l];
	for (ll i = 0, c = 1; i < l; i ++, c ++ ) { // c表示当前与 i 本质相同的子树个数
		if (i == l - 1 || tr[tr[x].son[i]].hs != tr[tr[x].son[i + 1]].hs)
			tr[x].dp = tr[x].dp * inv[c] % mod, 
			c = 0;
		tr[x].dp = tr[x].dp * tr[tr[x].son[i]].dp % mod;
		tr[x].hs = (tr[x].hs * (tr[tr[x].son[i]].r - tr[tr[x].son[i]].l + 1) % mod + tr[tr[x].son[i]].hs) % mod;
	}
	tr[x].hs = (tr[x].hs * 2 + 1) % mod;
}
int main() {
	cin >> n;
	for (ll i = 1; i <= n; i ++ ) cin >> s[i];
	jc[0] = 1;
	for (ll i = 1; i <= n; i ++ ) jc[i] = jc[i - 1] * i % mod;
	inv[n] = qmi(jc[n], mod - 2);
	for (ll i = n - 1; ~i; i -- ) inv[i] = inv[i + 1] * (i + 1) % mod;
  // 线性预处理阶乘及逆元
	s[0] = '(', s[n + 1] = ')';
	for (ll i = 0; i <= n + 1; i ++ ) {
		if (i) p2[i] = p2[i - 1] * 2 % mod;
		else p2[i] = 1;
		if (s[i] == '(') stk[++ len].push_back(i);
		else {
			tr[++ rt] = {1, stk[len][stk[len].size() - 1], i};
			stk[len][stk[len].size() - 1] = rt;
			for (ll j = 0; j < stk[len + 1].size(); j ++ ) tr[rt].son.push_back(stk[len + 1][j]);
			stk[len + 1].clear();
			len --;
		}
		// 这里使用栈来更新每个点及其儿子
	}
	dfs(rt);
	cout << tr[rt].dp;
}

```

---

### 题解 6：ARC194 D - Reverse Brackets 题解

- 作者：dengchengyu（UID 727630）
- 发布时间：2025-03-29 17:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vex9pfr0

## **D - Reverse Brackets**

首先考虑把括号序变成树状结构，排序以后二分加递归即可。

由于每一括号序都唯一对应一棵树，那么答案就是对每个节点可以重排儿子，问有多少种树的形态。

设 $f_i$ 表示以 $i$ 为子树的树形态个数。那么设与儿子 $j$ 形态相同的儿子子树共 $cnt$ 种，当前已经考虑完了 $c$ 个儿子，有转移：
$$
f_i\gets f_i\times f_j^{cnt}\times \binom {c+cnt} {cnt}
$$
使用树哈希或者括号序用来判断形态相同的儿子子树，复杂度 $O(n\log n)$ 或 $O(n^2\log n)$。

代码用树哈希被卡了，用 `string` 存括号序就过了。

---

### 题解 7：题解：AT_arc194_d [ARC194D] Reverse Brackets

- 作者：Shunpower（UID 399150）
- 发布时间：2025-03-13 20:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/auicrhf7

简单题。

考虑怎么刻画这个神秘的操作。容易想到括号串分治树（一个节点表示一个形如 `(ABCD...)` 的合法括号串的最外层括号，儿子就是内部的最外层括号串 `A,B,C,D`，以此类推）。

为了规约成树，我们可以在整个括号串外面套一层括号，显然不影响答案。

容易发现这个操作在树上形如选中一段连续的儿子，然后将这些儿子的顺序反转，这些儿子内部的儿子顺序也翻转。

显然我们可以转化为允许只翻转一段连续的儿子。进一步地我们可以转化为允许重排每个点的儿子。

于是我们只需做这样一个问题：允许重排每个点的儿子，求有多少种不同的无标号有根树。

考虑树形 dp，$f_x$ 表示 $x$ 子树内的方案数。但我们在向上的时候需要考虑到同构的树可能产生的重复贡献。

考虑同构树能形成的方案集合都是一样的，但是不同构的树产生的方案集合绝对不可能有交集（否则根据定义它们一定同构）。所以我们可以一次把所有同构的树一起放进来，计算一类同构树内部产生的方案数，再在外面套一个多重集排列数就可以了。显然一类同构树内部可以以任何方式有序地排列，产生的贡献为 $f_x^{cnt}$。

判定树同构直接用树哈希就好了。因为树是有根的所以其实非常方便。

警惕树哈希的模数和题目模数不同导致能过样例但是 WA 烂。差点因为这个没过。

时间复杂度 $\mathcal O(n\log n)$。$\log$ 来自多重集桶哈希和 `map` 区分同构树。应该可以规避掉做成线性吧？

```cpp
int n;
string s;
int pre[N],nxt[N];
stack <int> st;
vector <int> p[N];
int tot,rt;
int divide(int l,int r){
	tot++;
	if(l+1==r) return tot;
	int pos=l+1;
	int x=tot;
	while(pos<r){
		p[x].pb(divide(pos,nxt[pos]));
		pos=nxt[pos]+1;
	}
	return x;
}
ll hsh[N];
const int base=20070737;
const int mod2=998244353;
const int mod=1e9+7;
ll fac[N];
ll dp[N];
ll qpow(ll b,int p,int k){
	if(!p) return 1;
	ll d=qpow(b,p>>1,k);
	if(p&1) return 1ll*d*d%k*b%k;
	else return 1ll*d*d%k;
}
void dfs(int x){
	dp[x]=1;
	for(auto y:p[x]){
		dfs(y);
		(dp[x]*=dp[y])%=mod2;
		(hsh[x]+=qpow(base,hsh[y],mod2))%=mod2;
	}
	(dp[x]*=fac[p[x].size()])%=mod2;
	map <int,int> bol;
	for(auto y:p[x]) bol[hsh[y]]++;
	for(auto i:bol) (dp[x]*=qpow(fac[i.se],mod2-2,mod2))%=mod2;
}
int main(){
#ifdef Shun
	freopen(".in","r",stdin);
	freopen(".out","w",stdout);
#endif
	ios::sync_with_stdio(false);
	cin>>n;
	cin>>s;
	s='@'+('('+s+')');
	n+=2;
	fac[0]=1;
	fr1(i,1,n) fac[i]=1ll*fac[i-1]*i%mod2;
	fr1(i,1,n){
		if(s[i]==')'){
			nxt[st.top()]=i;
			pre[i]=st.top();
			st.pop();
		}
		else st.push(i);
	}
	rt=divide(1,n);
	dfs(rt);
	cout<<dp[rt]<<endl;
	ET;
}
//ALL FOR Zhang Junhao.
```

---

### 题解 8：Solution ARC194D Reverse Brackets

- 作者：UniGravity（UID 582360）
- 发布时间：2025-03-09 21:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mho4lbew

### 问题描述

给定一个长度为 $N$ 的合法括号序列，你可以执行若干次操作，每次选择一个是合法括号序列的字串并将其反转。求可以得到的不同的最终串的数量。

### 题解

考虑建树表示括号之间嵌套的关系，套路地，我们 dfs 下去，每次只解决某个区间内的子问题。

对于某个点的叶子，反转等价于随意交换它的子结点。考虑通过组合数计算贡献。

由于最后统计的是不同串的数量，因此当两个子结点的子树的结构相同时可能会算重。考虑通过树上哈希找出相同的子树，假设某个结构出现次数为 $c$，其内部的答案为 $ans$，则贡献是 $ans^c$。对于结构不同的点，直接乘上多重组合数计算穿插方式即可。

时间复杂度 $O(n^2)$。实现时通过 map 去重和判断。

```cpp
const int N=5005,P=998244353,P1=1000000000000000201,B=1000000207;
int fac[N],ifac[N];
il int fpow(int x,int n){int a=1;while(n){if(n&1)a=a*x%P;x=x*x%P,n>>=1;}return a;}
il int C(int n,int m){return 1ll*fac[n]*ifac[m]%P*ifac[n-m]%P;}
int n;char a[N];
il pii dfs(int l,int r){
    if(l>r)return mkp(1,1);
    int c=0,pre=0;
    map<int,int>mp,cnt;
    forto(i,l,r){
        if(a[i]=='('){
            if(c==0)pre=i;
            c++;
        }else{
            c--;
            if(c==0){
                pii f=dfs(pre+1,i-1);
                cnt[f.second]++,mp[f.second]=f.first;
            }
        }
    }
    int c0=0,ans=1,nc,hsh=1;
    for(pii p:mp){
        nc=cnt[p.first];
        hsh=(hsh+(__int128)p.first*nc%P1)%P1;
        ans=1ll*ans*fpow(p.second,nc)%P;
        c0+=nc,ans=1ll*ans*C(c0,nc)%P;
    }
    hsh=(__int128)hsh*B%P;
    return mkp(ans,hsh);
}

signed main(){
    n=read(),scanf("%s",a+1);
    fac[0]=ifac[0]=1;forto(i,1,n)fac[i]=1ll*i*fac[i-1]%P,ifac[i]=fpow(fac[i],P-2);
    printf("%lld\n",dfs(1,n).first);
    return 0;
}
```

---

### 题解 9：题解：AT_arc194_d [ARC194D] Reverse Brackets

- 作者：cougarmace（UID 339335）
- 发布时间：2026-11-10 19:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p7ehp65i

::::info[简述题意]
给出一个合法的括号对，可以选取一个是合法括号对的连续子区间经行如下操作，将区间内的括号对顺序反转，并且将每个括号反转。
::::
可以发现有个性质，一个合法的区间反转之后依旧是合法的，并且区间内的括号对顺序反转了。

记 $k_i$ 为一个子合法连续括号区间。

具体而言，如果一个区间内的最外层括号对为 $(k_1,k_2,k_3\dots)$，经行一次操作后其就会变成 $(\dots k_3,k_2,k_1)$，对于 $k_i$ 里面的括号序列也要经行这样操作。

于是有以下结论：操作不会改变区间的所属关系，但会改变区间的相对顺序。

考虑建树，每个节点对应的就是一个合法括号对区间，它的子节点对应的是这个区间内最外层的合法括号对区间。

经过若干次操作可以改变任意节点的子节点顺序，那么题目就转变成了求这棵树有多少种可能的情况。

然后就可以跑dp了，定义 $f_u$ 为 $u$ 子树可能有多少种情况。但是要考虑存在子树相同的情况，这时候可以用哈希给判掉。最后的式子也就是 $f_u=\frac{siz_u!}{\prod_i cnt_i}\prod f_v$。其中 $v$ 表示 $u$ 的子节点，$cnt$ 表示对应哈希值的计数。

::::info[AC CODE]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll maxn=1e6+10,base=1145141,mod=998244353;

ll qpow(ll x,ll y);
ll c(ll n,ll m);
void dfs(ll u);

struct node{
	ll l,r;
	unsigned long long hsh;
}a[maxn];
ll n,stk[maxn],top,cnt;
ll pw[maxn],f[maxn],fc[maxn];
char s[maxn];
vector<ll>edge[maxn];

int main(){
	pw[0]=fc[0]=f[0]=1;
	scanf("%lld%s",&n,s+1);
	for(int i=1;i<=n;i++){
		pw[i]=pw[i-1]*base;
		fc[i]=fc[i-1]*i%mod;
		f[i]=1;
		if(s[i]=='(')stk[++top]=i;
		else{
			a[stk[top]]={stk[top],i,i-stk[top]};
			edge[stk[top-1]].push_back(stk[top]);
			top--;
		}
	}dfs(0);
	cout<<f[0];
	return 0;
}

void dfs(ll u){
//	cout<<u<<' ';
	map<unsigned long long,ll>mp;
	vector<unsigned long long>hh;
	for(ll v:edge[u]){
		dfs(v);
		f[u]*=f[v];
		f[u]%=mod;
//		a[u].hsh*=base,a[u].hsh+=a[v].hsh;
		hh.push_back(a[v].hsh);
		mp[a[v].hsh]++;
	}f[u]*=fc[edge[u].size()];
	f[u]%=mod;
	stable_sort(hh.begin(),hh.end());
	for(unsigned long long hsh:hh){
		a[u].hsh*=base,a[u].hsh+=hsh;
	}
	for(auto it:mp){
		f[u]*=qpow(fc[it.second],mod-2);
		f[u]%=mod;
	}//cout<<u<<' '<<f[u]<<endl;
}

ll qpow(ll x,ll y){
	if(y==0)return 1;
	if(y==1)return x;
	ll tmp=qpow(x,y/2);
	return tmp*tmp%mod*(y&1?x:1)%mod;
}

ll c(ll n,ll m){
	return fc[m]*qpow(fc[n],mod-2)%mod*qpow(fc[m-n],mod-2)%mod;
}
```
::::

---

### 题解 10：题解：AT_arc194_d [ARC194D] Reverse Brackets

- 作者：ax_by_c（UID 622711）
- 发布时间：2025-04-28 19:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ai0yiiam

操作相当于将串旋转。

建出括号树，相当于可以任意重排兄弟间的顺序。

那么就是一个可重排列，用树哈希判重即可。

时间复杂度 $O(n\log n)$，瓶颈在于排序判重。

补充对解法进一步的说明：

可重排列：

有 $k$ 种颜色，分别有 $a_1,\dots,a_k$ 个，求可构成不同的排列个数。

答案：$\frac{(\sum{i=1}^{n}a_i)!}{\prod_{i=1}^{n}a_i!}$。

树哈希：

有哈希函数 $F(x)$，则 $u$ 的哈希值 $h_u$ 等于 $F(\sum_{v\in son(u)}h_v+1)$。

推荐使用代码中的哈希函数。

```cpp
#include<bits/stdc++.h>
#define rep(i,l,r) for(int i=(l);i<=(r);i++)
#define per(i,r,l) for(int i=(r);i>=(l);i--)
#define repll(i,l,r) for(ll i=(l);i<=(r);i++)
#define perll(i,r,l) for(ll i=(r);i>=(l);i--)
#define pb push_back
#define ins insert
#define clr clear
using namespace std;
namespace ax_by_c{
typedef unsigned long long ull;
typedef long long ll;
const ll mod=998244353;
const int N=5005;
ull F(ull x){
	x^=x<<13;
	x^=x>>7;
	x^=x<<17;
	return x;
}
const ull R=F(F(F(F(F(F(F(F(F(F(F(F(F(F(F(F(F(F(F(F(F(1)))))))))))))))))))));
ll fac[N],inv[N];
ll ksm(ll a,ll b,ll p){
	a=a%p;
	ll r=1;
	while(b){
		if(b&1)r=r*a%p;
		a=a*a%p;
		b>>=1;
	}
	return r%p;
}
void Init(int n){
	fac[0]=1;
	rep(i,1,n)fac[i]=fac[i-1]*i%mod;
	inv[n]=ksm(fac[n],mod-2,mod);
	per(i,n,1)inv[i-1]=inv[i]*i%mod;
}
int n,stk[N],top,mch[N];
char s[N];
vector<int>g[N];
ll ans;
ull dfs(int u){
	int p=u+1;
	while(p<mch[u]){
		g[u].pb(p);
		p=mch[p]+1;
	}
	vector<ull>hs;
	for(auto v:g[u])hs.pb(dfs(v));
	sort(hs.begin(),hs.end());
	ull h=1,lst=R;
	int cnt=0;
	ans=ans*fac[(int)hs.size()]%mod;
	for(auto it:hs){
		if(it==lst)cnt++;
		else ans=ans*inv[cnt]%mod,cnt=1;
		lst=it;
		h+=it;
	}
	ans=ans*inv[cnt]%mod;
	return F(h);
}
void slv(){
	scanf("%d",&n);
	scanf("%s",s+1);
	Init(n);
	rep(i,1,n){
		if(s[i]=='(')stk[++top]=i;
		else mch[stk[top]]=i,mch[i]=stk[top],top--;
	}
	ans=1,mch[0]=n+1,dfs(0);
	printf("%lld\n",ans);
}
void main(){
	int T=1;
//	int csid=0;scanf("%d",&csid);
//	scanf("%d",&T);
	while(T--)slv();
}
}
int main(){
	string __name="";
	if(__name!=""){
		freopen((__name+".in").c_str(),"r",stdin);
		freopen((__name+".out").c_str(),"w",stdout);
	}
	ax_by_c::main();
	return 0;
}
```

---

### 题解 11：AT_arc194_d Reverse Brackets 题解

- 作者：xieziheng（UID 401215）
- 发布时间：2025-03-14 22:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d56oo83d

赛后 10 分钟调出来，真是小丑。

对括号串的结构建树。

下面的描述中，我们说的树都是有根、点无标号但是儿子之间有顺序关系的树。

一个很重要的观察是，题目给的操作相当于可以随意换儿子之间的顺序。

那么这道题就很简单了，直接树哈希，然后找到每个点各个子树的等价类划分，组合数算一下，乘起来就做完了。

代码赛时写的太丑了就不放了。

---

