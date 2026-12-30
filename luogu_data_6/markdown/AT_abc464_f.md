# AT_abc464_f [ABC464F] Random Vault Heist

- 难度：省选/NOI−（difficulty=6）
- 标签：期望, 折半搜索 meet in the middle
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc464_f

## 题目描述

Kowasugi 银行有 $N$ 个保险箱。第 $i$ 个保险箱里有 $A_i$ 日元。

有一天，一名劫匪闯入银行。劫匪会重复以下操作，直到他偷到的钱总额达到至少 $X$ 日元为止：

- 从尚未被打开的保险箱中，等概率随机选择一个，打开它，并偷走里面所有的钱。

请计算这个劫匪最终偷走的钱数的期望值，并对 $998244353$ 取模输出。

期望值模 $998244353$ 的定义：  
可以证明，本题中所要求的期望值始终是一个有理数。此外，在本题的约束条件下，可以证明当该值表示为最简分数 $\frac{P}{Q}$ 时，$Q \not\equiv 0 \pmod{998244353}$。因此，必存在唯一一个整数 $R$，满足 $R \times Q \equiv P \pmod{998244353}$，且 $0 \le R < 998244353$。请输出该 $R$。

## 输入格式

输入以如下格式从标准输入中给出：

> $N$   $X$   $A_1$   $A_2$   $\ldots$   $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 5
3 10
```

### 样例输出 #1

```text
499122188
```

### 样例输入 #2

```text
3 2
1 1 1
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
11 60
2 3 5 7 11 13 17 19 23 29 31
```

### 样例输出 #3

```text
525950964
```

## 提示

### 样例解释 1

第一次打开保险箱有两种选择。  
如果第一次打开第 $1$ 号保险箱，那么劫匪还会再打开第 $2$ 号保险箱，所以一共偷得 $13$ 日元。  
如果第一次打开第 $2$ 号保险箱，那么一开始总额就达到 $X$ 日元，因此总共偷得 $10$ 日元。  
由此，期望值是 $\frac{13 + 10}{2} = \frac{23}{2}$。

### 样例解释 2

无论以何种顺序打开保险箱，当打开了两个保险箱后，偷的钱数都是 $2$ 日元。因此，期望值为 $2$。

### 约束条件

- $1 \le N \le 40$
- $1 \le A_i \le 10^{16}$
- $1 \le X \le \sum_{i=1}^{N} A_i$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：MoCaRabbit（UID 886055）
- 发布时间：2026-06-30 22:04
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/cvcxtnnq

上好的阳光青提。

根据期望的线性性，我们可以对每个数分别计算它被开到的概率。

于是我们就要统计除了第 $i$ 个数以外的数选择出的数的和小于 $X$ 的方案数。

然后你发现这玩意只和其它数选择的个数和它们的和有关，设除了 $i$ 以外的数选了 $t$ 个，那么这种方案对答案的贡献就是 $\dfrac{t!\times (n-t-1)!}{n!}a_i$。

因为 $a_i$ 只要不属于之前选的那个集合就行，所以对于每个集合 $T$ 统计贡献就是 $\dfrac{|T|!\times (n-|T|-1)!}{n!}(S-\sum_{x\in T}x)$，其中 $S$ 为整个序列的和。

所以直接考虑折半搜索，将前半段的所有子集按大小分类存下来，后半段同理，枚举前半段所有子集 $A$。

我们可以对后半段大小相同的子集 $B$ 按子集的和排序，这样我们枚举一个 $A$ 就可以二分出哪些集合 $B$ 可以被选（也就是 $\sum_{x\in A}x+\sum_{x\in B}x<X$ 这个条件）。

然后对于一个 $A$，我们批量统计那些符合条件的 $B$ 的贡献和。因为$|T|=|A|+|B|$，所以 $\dfrac{|T|!\times (n-|T|-1)!}{n!}$ 是固定的，现在主要是统计 $(S-\sum_{x\in T}x)$ 的和。

$S$ 的贡献就直接统计方案数。$\sum_{x\in T}x=\sum_{x\in A}x+\sum_{x\in B}x$，对于 $A$ 那一部分的贡献可以也直接统计方案数计算，对于 $B$ 那一部分，我们可以排完序之后再统计一下前缀和就行了。

具体实现看代码。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long 
const int mod=998244353;
inline int power(int x,int y){
	if(y==0) return 1;
	int tot=power(x,y>>1);
	if(y&1) return tot*tot%mod*x%mod;
	else return tot*tot%mod;
}
int n,sum,SSS,a[110],fac[110],inv[110];
vector<int>A[110],B[110],SB[110];
signed main() {
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>SSS,fac[0]=1;
	for(int i=1;i<=n;i++) cin>>a[i],sum=(sum+a[i])%mod,fac[i]=fac[i-1]*i%mod;
	for(int i=0;i<=n;i++) inv[i]=power(fac[i],mod-2);
	int m=n/2,M=n-m;
	for(int s=0;s<(1<<m);s++){
		int sum=0;
		for(int j=0;j<m;j++) if(s&(1<<j)) sum+=a[j+1];
		A[__builtin_popcount(s)].push_back(sum);
	}
	for(int s=0;s<(1<<M);s++){
		int sum=0;
		for(int j=0;j<M;j++) if(s&(1<<j)) sum+=a[m+j+1];
		B[__builtin_popcount(s)].push_back(sum);
	}
	for(int i=0;i<=M;i++){
		sort(B[i].begin(),B[i].end());
		SB[i].resize(B[i].size());
		if(!B[i].empty()) SB[i][0]=B[i][0]%mod;
		for(int j=1;j<B[i].size();j++) SB[i][j]=(SB[i][j-1]+B[i][j]%mod)%mod;
	}
	int ans=0;
	for(int sa=0;sa<=m;sa++){
		for(int i=0;i<A[sa].size();i++){
			int S=A[sa][i];
			if(S>=SSS) continue; 
			for(int j=0;j<=M;j++){
				if(sa+j==n) continue;
				int pos=upper_bound(B[j].begin(),B[j].end(),SSS-S-1)-B[j].begin();
				if(pos==0) continue;
				pos--;
				int f=fac[sa+j]*fac[n-sa-j-1]%mod*inv[n]%mod;
				ans=(ans+((sum-S%mod+mod)%mod*(pos+1)%mod-SB[j][pos]+mod)*f%mod)%mod;
			}
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 2：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：__ACat__（UID 1372804）
- 发布时间：2026-06-29 13:32
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/3yek5qv9

赛时不会折半搜索，哦弄。

upd：发现自己有好多错别字，AI 一下子挑出十多个。

### 概率部分
每次都是选择一个没开过的箱子，理解比较麻烦，可以变为随机一个开箱子序列 $a$，从 $a_1$ 开始开箱，直到总和达到了 $X$ 元就停。

求强盗所偷总金额的期望值。

我们可以这么想：一个盒子的贡献为 $a_i$ 乘上盒子 $i$ 被打开的概率 $P(i)$。

那么答案就为 $\sum a_iP(i)$。

---
##### 求 $P_i$

对于一个开箱序列：
$$
a_1,a_2,\cdots,a_i,\cdots,a_n
$$
设 $i$ 前面的数 $a_1,a_2,\cdots,a_{i-1}$ 为集合 $S$。

那么 $i$ 能被开的基础条件就为 $\texttt{Sum}(S)<x$，其中 $\texttt{Sum}(S)$ 表示集合 $S$ 中所有数的和。

满足基础条件后，$i$ 前面的数可以随便排列，方案为 $|S|!$，$i$ 后面的不会影响 $i$，所以也可以随便排列，方案为 $(n-|S|-1)!$。

排列的总方案数为 $n!$。

故箱子 $i$ 能被开~盒~的概率：
$$
P(i)=\sum_{S,i\notin S,\texttt{Sum}(S)<x}\frac{|S|!(n-|S|-1)!}{n!}
$$

___
##### 进一步转化
发现 $P(i)$ 不好求。

那就换个求和顺序。

对每个满足 $\texttt{Sum(S)}<X$ 的集合 $S$，它会让哪些箱子被打开？

答案是所有不在 $S$ 中的箱子。

这些箱子的价值总和就为：
$$
All-\texttt{Sum}(S)
$$
其中 $All=\sum a_i$。

那么答案就变为：
$$
\sum_{S,\texttt{Sum}(S)<x} \frac{|S|!(n-|S|-1)!}{n!}\times(All-\texttt{Sum}(S))
$$
### 折半搜索优化
作者第一次见这个东西，所以会讲一些。

我们都知道直接枚举子集时间复杂度可达 $O(2^n)$。

如果 $n=40$ 的话，直接 T 飞了。

折半搜索，顾名思义，就是可以把时间降到 $O(2^{n/2}n)$。

具体就是把 $n$ 个元素分成两半：左边 $\lfloor n/2\rfloor$ 个，右边 $\lceil n/2\rceil$ 个。

分别求出左边和右边的所有子集后，通过一些方式，如双指针，前缀和优化，快速求出答案。

举个经典例子：给你 $n \leq 40$ 个数，问是否存在若干个数的和等于 $S$。

---
对于这题，直接套入折半搜索，用前缀和还有双指针维护即可，可做到 $O(2^{n/2}n)$。

具体来讲，预处理：
* $La_i$ 序列存**左边**集合大小为 $i$ 的所有 $\texttt{Sum}(S)$ 按大小从小排序。
* $Lp_i$ 序列存**左边**集合大小为 $i$ 的所有 $\texttt{Sum}(S)$ 按大小从小排序后**的前缀和**。
* $Ra_i$  序列存**右边**集合大小为 $i$ 的所有 $\texttt{Sum}(S)$ 按大小从小排序。
* $Rp_i$ 序列存**右边**集合大小为 $i$ 的所有 $\texttt{Sum}(S)$ 按大小从小排序后**的前缀和**。

~然后，还不会就看代码吧。~
:::success[64 行的代码]
```cpp
#include<bits/stdc++.h>
#define fi first
#define se second
#define pi pair<int,int>
#define cint const int &
#define cll const ll &
typedef long long ll;
using namespace std;
const int N=50;
const int mod=998244353;
ll n,x;
ll a[N],All;
vector<ll> La[N],Lp[N],Ra[N],Rp[N];
ll jc[N],ijc[N],inv[N];
ll ans;
void fact(){
	inv[1]=jc[0]=ijc[0]=1;
	for(int i=2;i<=N-4;i++) inv[i]=(mod-mod/i)*inv[mod%i]%mod;
	for(int i=1;i<=N-4;i++) jc[i]=jc[i-1]*i%mod;
	for(int i=1;i<=N-4;i++) ijc[i]=ijc[i-1]*inv[i]%mod; 
}
void solve(vector<ll> v[N],vector<ll> pre[N],ll *a,int n){
	for(int s=0;s<(1<<n);s++){
		ll cnt=0,sum=0;
		for(int j=1;j<=n;j++)
			if(s>>(j-1)&1)
				cnt++,
				sum+=a[j];
		if(sum>=x) continue;
		v[cnt].push_back(sum);
	}
	for(int i=0;i<=n;i++){
		sort(v[i].begin(),v[i].end());
		for(ll it:v[i])
			pre[i].push_back(it%mod);
		for(int j=1;j<pre[i].size();j++)
			pre[i][j]=(pre[i][j]+pre[i][j-1])%mod;
	}
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	fact(); 
	cin>>n>>x;
	for(int i=1;i<=n;i++) cin>>a[i],All+=a[i];
	int Ll=n/2,Rl=n-Ll;
	solve(La,Lp,a,Ll);
	solve(Ra,Rp,a+Ll,Rl);
	for(int i=0;i<=Ll;i++){
		for(int j=0;j<=Rl;j++){
			int r=Ra[j].size()-1;
			for(int l=0;l<La[i].size();l++){
				while(r>=0&&Ra[j][r]+La[i][l]>=x) r--;
				if(r<0) break;
				int sz=i+j;
				ll SUM=((r+1)*(All%mod-La[i][l]%mod+mod)%mod-Rp[j][r]%mod+mod)%mod;
				ans=(ans+jc[sz]*jc[n-sz-1]%mod*SUM%mod)%mod;
			}
		}
	}
	cout<<ans*ijc[n]%mod;
	return 0;
}
```
:::
代码确实好短。

---

### 题解 3：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：RainRecall（UID 761125）
- 发布时间：2026-06-28 11:31
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/16bykf04

竞选最神秘做法，神秘原因：不会拆期望。

考虑直接求出总和然后除以 $n!$。我们发现这个特别不好求，又因为 $n\le 40$，考虑折半搜索。我们使用折半搜索可以算出选定一个大小为 $i$ 且总和 $\ge X$ 的集合的总和之和，这部分容易 $O(2^\frac{n}2n)$ 实现。因为还有次序，所以我们可以将这个值乘 $i!$，记为 $f_i$。

但是我们发现问题，这样算出的 $f_i$ 可能会多算在 $i$ 之前就已经大于等于 $X$ 的情况，于是我们考虑容斥，把它减掉。我们设 $g_i$ 表示真正的选 $i$ 个恰好结束的答案，我们考虑怎么进行计算。经过一些推式子，我们有：

$$g_i=f_i-\sum_{j=1}^{i-1}A(n-j,i-j)g_j+(S\times gcnt_j-g_j)(i-j)A(n-j-1,i-j-1)$$

其中 $A(n,m)=\frac{n!}{(n-m)!}$ 代表排列数。

这个式子是什么意思？我们考虑枚举取了 $j$ 个就结束，那么对于这 $j$ 个，应该总的多算情况是 $g_j$ 乘上其它 $i-j$ 个随便选的方案，也就是 $A(n-j,i-j)$。但是我们算多的是总和，也就是说这 $i-j$ 个随便选的元素其实也在被算多。这个看上去不好处理，但是实际上，对于选定的一种 $j$ 个数的方案，其剩下的 $n-j$ 个数每一个数都在 $(i-j)A(n-j-1,i-j-1)$ 种 $i$ 个数停止的方案多算，那么多算的总和就是乘上除去这 $j$ 个数以外的数的和在所有方案中的总和，设选定 $j$ 个数 的方案是 $gcnt_j$，所有数总和是 $S$，那么这个值就是 $(S\times gcnt_j-g_j)$。

最后一个问题，怎么算 $gcnt$？我们发现刚才的折半搜索也可以求出 $f_i$ 对应的 $fcnt$，再进行一个容斥就好了：

$$gcnt_i=fcnt_i-\sum_{j=1}^{i-1}gcnt_j\times A(n-j,i-j)$$

最后答案就是 $\frac{1}{n!}\sum\limits_{i=1}^ng_i(n-i)!$。时间复杂度 $O(2^\frac{n}2n)$。

::::success[实现的并不精细的代码]

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 1100005
using namespace std;
const int mod=998244353;
int n,x,a[45],f[45],g[45],fcnt[45],gcnt[45];
vector<int>A[21],B[21];
int fac[N];
int qpow(int x,int y){
	int ans=1;
	while(y){
		if(y&1)ans=ans*x%mod;
		x=x*x%mod;y>>=1;
	}
	return ans;
}
int P(int n,int m){
	return fac[n]*qpow(fac[n-m],mod-2)%mod;
}
int rr=0;
signed main(){
	fac[0]=1;
	for(int i=1;i<N;++i)fac[i]=fac[i-1]*i%mod;
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n>>x;
	for(int i=1;i<=n;++i)cin>>a[i],rr=(rr+a[i])%mod;
	int mid=n/2;
	for(int i=0;i<(1<<mid);++i){
		int sum=0;
		for(int j=1;j<=mid;++j){
			if((i>>j-1)&1)sum+=a[j];
		}
		A[__builtin_popcount(i)].push_back(sum);
	}
	for(int i=0;i<(1<<n-mid);++i){
		int sum=0;
		for(int j=mid+1;j<=n;++j){
			if((i>>(j-mid-1))&1)sum+=a[j];
		}
		B[__builtin_popcount(i)].push_back(sum);
	}
	for(int i=0;i<=20;++i){
		sort(A[i].begin(),A[i].end());
		sort(B[i].begin(),B[i].end());
		//cout<<i<<":\n";
		//for(int c:A[i])cout<<c<<" ";cout<<'\n';
		//for(int c:B[i])cout<<c<<" ";cout<<'\n'; 
	} 
	for(int i=1;i<=n;++i){
		for(int j=0;j<=min(i,mid);++j){
			if(i-j>n-mid||!A[j].size()||!B[i-j].size())continue;
			//cout<<i<<" "<<j<<'\n'; 
			int now=B[i-j].size(),s=0;
			for(int c:A[j]){
				while(now>0&&B[i-j][now-1]+c>=x)--now,s=(s+B[i-j][now])%mod;
			//	cout<<"qwq "<<c<<'\n'; 
				fcnt[i]+=B[i-j].size()-now;
				fcnt[i]%=mod;
				f[i]+=c%mod*(B[i-j].size()-now)+s;
				f[i]%=mod;
			//	cout<<f[i]<<'\n'; 
			}
		}
	}
	for(int i=1;i<=n;++i){
	//	cout<<fcnt[i]<<" "<<f[i]<<'\n';
	} 
	int ans=0;
	for(int i=1;i<=n;++i){
		g[i]=f[i]*fac[i]%mod;
		gcnt[i]=fcnt[i]*fac[i]%mod;
		for(int j=1;j<i;++j){
			gcnt[i]=(gcnt[i]-gcnt[j]*P(n-j,i-j)%mod+mod)%mod;
			g[i]=(g[i]-g[j]*P(n-j,i-j)%mod-(rr%mod*gcnt[j]%mod-g[j]+mod)*(i-j)%mod*P(n-j-1,i-j-1)%mod+mod*2)%mod;
		}
		ans=(ans+g[i]*fac[n-i])%mod;
	}
	cout<<ans*qpow(fac[n],mod-2)%mod;
	return 0;
}

```

---

### 题解 4：AT_abc464_f 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2026-06-29 18:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/234umh8j

误以为每一种合法情况出现的概率相同，导致写炸了。

奶龙夺取了我的拆贡献能力，因此这把我们不拆。不拆的话可以枚举最后一个选择的数 $m$，一种选择的方案是合法的条件就变成了前面选择的数的和在 $[X-m,X-1]$ 这个区间内。

暴力做法是枚举前面选择的集合 $S$，$S$ 被选择的概率就是 $\displaystyle\frac{|S|!}{n^{\underline{|S|}}}=\frac{1}{C_n^{|S|}}$。然后乘上选择的元素之和，就是 $\displaystyle\frac{m+\sum_{x\in S}x}{C_n^{|S|}}$。这样是 $O(n2^n)$。

然后优化一下，折半搜索求出两边选择的每一种方案，然后枚举 $|S|$，枚举左半部分，然后双指针求出右半部分合法的区间，按照上面的式子维护即可。最后是 $O(n^2 2^{n/2})$。

```cp
#include<bits/stdc++.h>
#define int long long
#define mod 998244353
#define N 45
using namespace std;
int n,m,ans,a[N],fac[N],inv[N],f[N];
vector<pair<int,int> >v1,v2[N];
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
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	fac[0]=1;
	for(int i=1;i<=n;i++) cin>>a[i],fac[i]=fac[i-1]*i%mod;
	inv[n]=Pow(fac[n],mod-2)%mod;
	for(int i=n-1;i>=0;i--) inv[i]=inv[i+1]*(i+1)%mod;
	int lim=(n+1)/2;
	for(int s=0;s<(1<<lim);s++)
	{
		int sum=0;
		for(int i=1;i<=lim;i++) if((s>>i-1)&1) sum+=a[i];
		v1.push_back({sum,s});
	}
	for(int s=0;s<(1<<n-lim);s++)
	{
		int sum=0;
		for(int i=1;i<=n-lim;i++) if((s>>i-1)&1) sum+=a[i+lim];
		v2[__builtin_popcount(s)].push_back({sum,s});
	}
	sort(v1.begin(),v1.end());
	for(int i=0;i<=n;i++)	sort(v2[i].begin(),v2[i].end());
	for(int i=0;i<n;i++) f[i]=inv[n]*fac[i]%mod*fac[n-i-1]%mod;
	for(int ban=1;ban<=n;ban++)
	{
		int l[N],r[N],sum[N],cnt[N];
		for(int i=0;i<=n-lim;i++) l[i]=v2[i].size(),r[i]=v2[i].size()-1,sum[i]=cnt[i]=0;
		for(auto now:v1)
		{
			if(ban<=lim&&((now.second>>ban-1)&1)) continue;
			int pop=__builtin_popcount(now.second);
			for(int i=0;i<=n-lim;i++)
			{
				while(l[i]>0&&now.first+v2[i][l[i]-1].first>=m-a[ban])
				{
					l[i]--;
					if(ban<=lim||(!((v2[i][l[i]].second>>ban-lim-1)&1))) sum[i]=(sum[i]+v2[i][l[i]].first)%mod,cnt[i]++;
				}
				while(r[i]>-1&&now.first+v2[i][r[i]].first>m-1)
				{
					if(ban<=lim||(!((v2[i][r[i]].second>>ban-lim-1)&1))) sum[i]=(sum[i]-v2[i][r[i]].first)%mod,cnt[i]--;
					r[i]--;
				}
				if(cnt[i]==0) continue;
				int tot=(sum[i]+(now.first+a[ban])%mod*cnt[i])%mod,bit=i+pop;
				ans=(ans+f[bit]*tot)%mod;
			}
		}
	}
	cout<<(ans+mod)%mod;
	return 0;
}
```

---

### 题解 5：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-06-28 17:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/bxe2dqst

首先注意到不管怎么样，取出来一个总和没到达目标的集合的时候，总是可以在剩下的里面等概率选择一个算贡献。

然后等概率随机选择一个开箱等价于将原序列随机重排以后按顺序依次开箱，假定我们在前 $i$ 个位置放的数字的和小于 $X$，那么就还能再开一个。

每个数字出现在 $i+1$ 位的概率是 $\frac1n$，然后每个大小为 $i$ 的集合填充在前 $i$ 个位置的概率是 $\frac1{\binom{n-1}{i}}$。

除了被填充在集合里的数都可以被填在这个位置做贡献，假设有 $d$ 个满足条件的集合，所有集合的元素和之和是 $s$，所有数字之和是 $a$，那么总贡献容易得到是 $ad-s$。

乘上对应的概率就可以得到第 $i$ 位贡献的期望，逐个处理即可。

现在的问题是怎么求大小恰好是 $i$ 的满足条件的集合个数以及元素和。

数据范围明示了，折半搜索即可。

实现较为繁琐，时间复杂度 $O(n2^{\frac{n}2})$。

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
int a[45];
int n,k;
vector<int>ve1[25];
void dfs1(int id,int sm,int x){
    if(id==21||id==n+1){
        ve1[x].push_back(sm);
        return;
    }
    dfs1(id+1,sm,x);
    if(sm+a[id]>=k)return;
    dfs1(id+1,sm+a[id],x+1);
}
vector<int>ve2[25];
vector<int>qzh[25];
void dfs2(int id,int sm,int x){
    if(id==n+1){
        ve2[x].push_back(sm);
        return;
    }
    dfs2(id+1,sm,x);
    if(sm+a[id]>=k)return;
    dfs2(id+1,sm+a[id],x+1);
}
bool cmp(int x,int y){
    return x>y;
}
int t[45];
int sm[45];
int A[45];
int inv[45];
int C(int n,int m){
    return A[n]*inv[m]%mod*inv[n-m]%mod;
}
inline void solve(){
    cin>>n>>k;
    int sum=0;
    for(int i=1;i<=n;i++)
    cin>>a[i],sum+=a[i],sum%=mod;
    dfs1(1,0,0);
    if(21<=n)
    dfs2(21,0,0);
    else ve2[0].push_back(0);
    for(int i=0;i<=20;i++){
        sort(ve1[i].begin(),ve1[i].end());
        sort(ve2[i].begin(),ve2[i].end(),cmp);
        int flc=0;
        for(int j:ve2[i])flc+=j%mod,flc%=mod;
        for(int j:ve2[i])
        qzh[i].push_back(flc),flc-=j%mod,flc%=mod,flc+=mod,flc%=mod;
        qzh[i].push_back(0);
    }
    int ans=0;
    for(int qwq=0;qwq<n;qwq++){
        for(int i=0;i<=qwq;i++){
            int j=qwq-i;
            if(i>20||j>20)continue;
            for(int l=0,r=0;l<ve1[i].size();l++){
                while(r<ve2[j].size()&&ve2[j][r]+ve1[i][l]>=k)r++;
                if(r==ve2[j].size())break;
                t[qwq]+=ve2[j].size()-r;
                sm[qwq]+=(qzh[j][r]%mod+(ve2[j].size()-r)*(ve1[i][l]%mod)%mod)%mod;
                t[qwq]%=mod;
                sm[qwq]%=mod;
            }
        }
        int flc=sum*t[qwq]%mod-sm[qwq];
        flc%=mod;
        flc+=mod;
        flc%=mod;
        ans=(ans+flc*qpow(C(n-1,qwq))%mod)%mod;
    }
    cout<<ans*qpow(n)%mod;
}
signed main(){
    A[0]=1;
    for(int i=1;i<=40;i++)
    A[i]=A[i-1]*i%mod;
    inv[40]=qpow(A[40]);
    for(int i=40;i;i--)
    inv[i-1]=inv[i]*i%mod;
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
// 身体下意识的就动了起来。
// 对修塔尔克我感到非常抱歉。

// 但是我很害怕啊。
// 我很害怕啊，芙莉莲。
// 那家伙是货真价实的，我的弟子——

// 会成为一个
// 不得了的战士。
```

---

### 题解 6：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：leather_handbag（UID 1025679）
- 发布时间：2026-06-28 11:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/n544rl2d

## 思路

设排列 $S$ 为保险箱的排列顺序，强盗会拿走保险箱排列的一个前缀。

考虑容斥，设集合 $U$ 为排列后缀表示强盗没有拿走的保险箱。

满足：

$$\sum_{i\in U}a_i\le a_{sum}-x$$

概率为：

$$\frac{(|U|-1)!(N-|U|)!}{N!}$$

答案期望即为：

$$a_{sum}-\sum_{\sum_{i\in U}a_i\le a_{sum}-x}\left(\sum_{i\in U}a_i\right)\frac{(|U|-1)!(N-|U|)!}{N!}$$

折半枚举集合并双指针优化，时间复杂度 $O(n2^{\frac{n}{2}})$。

---

### 题解 7：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：NebulaX（UID 1665868）
- 发布时间：2026-06-28 11:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3tok7rwp

## 题意简述

有 $N$ 个数，大小为 $A_i$。随机挑选数，直到它们的和 $\ge X$。求和的期望。

## 主要思路

### 初步的思考

作为蒟蒻，考场上看到题目，确实会很懵。~~我怎么知道顺序先后、选了哪些？~~

好在数据范围还是有突破口的，发现 $1 \le N \le 40$，或许枚举真的是有希望的。

但是纯粹的枚举显然是不行的。哪怕枚举是否选择，也需要 $2^{40}$ 次，显然复杂度炸飞。

但是 $40$ 同时也是一个比较特别的数，能让我们想到**折半搜索**。

::::error[一些不太正确的尝试]

如果想要直接看正确的思路，请跳过这部分。这是一些考场上的思考过程，可能有助于避雷或者拓展思路（？）。

通过折半搜索，我们可以得到两份 $k$（选择数），$sum$（数值总和）。令左侧为 $k_1$，$sum_1$。右侧为 $k_2$，$sum_2$。

我最多同时枚举一个 $sum$ 和两个 $k$，再多，时间复杂度就要炸了。

既然如此，我的概率必然和数值无关，否则没办法计算。怎么办呢？依然是没有思路的。

看一下需要符合的要求吧，或许会有点灵感。只要满足 $\sum_{j \in S} A_j < X$ 且 $\sum_{j \in S} A_j + A_i \ge X$（$i$  是最后一个被选中的，共 $k + 1$ 个数被选中），那么就结束了。

试一下枚举 $i$，此时：

- 前 $k$ 个数（组合 $S$）随便排列，不影响结果，有 $k!$ 种顺序。
- $i$ 我们已经枚举得到，$1$ 种。
- 剩下的 $N-1-k$ 个数爱怎么排怎么排，有 $(N-1-k)!$ 种顺序。

$$P = \frac{k! \times 1 \times (N-1-k)!}{N!} = \frac{1}{N \cdot \binom{N-1}{k}}$$

我们确实可以得到一个不包含数值的概率。

计算的时候，我们需要在含有 $i$ 的一边筛选出不含 $i$ 的所有集合，然后枚举 $k_1$、$k_2$、$sum_1$（假设已经筛选完了），通过二分得到答案。

理论上可能并非不行（我在考场上放弃了这个想法，没有实现过，或许常数小也不是不可能？）。但是筛选本身应该会非常繁琐，时间复杂度也是 $O(2^{20})$ 级别的。

如果有兴趣，可以考虑尝试一下。
::::
### 正解思路

首先有一个预备的知识点：

> $$\text{如果有两个随机变量 } A \text{ 和 } B\text{，那么：} E(A + B) = E(A) + E(B)$$

虽然看起来非常废话，但是哪怕 $A$ 和 $B$ 互相影响，也是可以用的。

我们将最终总和的期望，拆为对每一个合法中间状态（ $sum < X$）的期望贡献的累加：

$$E(\text{总金额}) = E(\text{第 1 步}) + E(\text{第 2 步}) + \dots + E(\text{第 } N \text{ 步})$$

利用这个性质，顺序就不重要了。最终的答案，就是所有满足 $sum < X$ 的合法状态 $S$ 的累加和：
$$\text{Ans} = \sum_{S: sum < X} P(S) \times E_{\text{next}}$$

$ P(S) = \frac{1}{\binom{N}{k}}$（所有集合的选择可能性是均等的，共 $\binom{N}{k}$ 种可能性，$S$ 是其中一个）

$E_{\text{next}} = \frac{sum_{\text{remain}}}{N - k}$（其中 $sum_{\text{remain}} = \text{tot} - sum(S)$，剩下未选数字的总和）

所以我们只要暴力枚举 $k_1$、$k_2$、$sum_1$，寻找所有 $sum_2 < X - sum_1$，可以（通过预处理前缀和）得到所有符合条件的 $sum_2$ 的和，通过单调性得到个数。 

## 代码实现

::::warning[TLE 的核心代码]
```cpp
	for (int k1 = 0; k1 <= n / 2; k1++) 
        for (int sum1 : g[0][k1]) 
		{
            int sm1 = sum1 % mod; 
            
            for (int k2 = 0; k2 <= n - n / 2; k2++) {
                if (k1 + k2 == n) continue;

                int p = qpow(C[n][k1 + k2], mod - 2);
                int inv = qpow(n - k1 - k2, mod - 2);

                int pos = lower_bound(g[1][k2].begin(), g[1][k2].end(), x - sum1) - g[1][k2].begin() - 1;
                if (pos < 0) continue;

                int sum2 = cal[k2][pos];
                int num = pos + 1;

                int e = (num * tot % mod - num * sm1 % mod - sum2) % mod;
                e = (e % mod + mod) % mod;

                ans = (ans + p * e % mod * inv % mod) % mod;
            }
        }
```
::::

如果你像我一样暴力，就会获得 TLE 的好成绩。建议把能算的在外面算掉，并且用双指针代替二分。

::::success[AC 代码]{open}
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 40 + 5, MAXK = 20 + 5, mod = 998244353;

vector <int> cal[MAXK];
vector <int> g[2][MAXK];
int n, x, ans, tot, a[N], C[N][N];

// 快速幂求逆元
int qpow(int x, int y) 
{
    if (y == 0) return 1;
    int now = qpow(x, y / 2) % mod;
    if (y % 2 == 0) return now * now % mod;
    else return now * now % mod * x % mod;
}

// 折半搜索：id为左右半部分标识，sum为当前总和，k为选中箱子个数
void dfs(int s, int t, int id, int sum, int k) 
{
    if (s > t) 
	{
        g[id][k].push_back(sum);
        return;
    }
    dfs(s + 1, t, id, sum + a[s], k + 1);
    dfs(s + 1, t, id, sum, k);
}

signed main() 
{
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);

    cin >> n >> x;
    for (int i = 1; i <= n; i++) 
	{
        cin >> a[i];
        tot = (tot + a[i]) % mod; 
    }

    C[0][0] = 1;
    for (int i = 1; i <= n; i++) 
	{
        C[i][0] = 1;
        for (int j = 1; j <= i; j++) 
            C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % mod;
    }

    dfs(1, n / 2, 0, 0, 0);
    dfs(n / 2 + 1, n, 1, 0, 0);

	// 预处理后前缀和
    for (int k = 0; k <= n - n / 2; k++) 
	{
        sort(g[1][k].begin(), g[1][k].end());
        if (g[1][k].empty()) continue;
        cal[k].push_back(g[1][k][0] % mod);
        for (size_t i = 1; i < g[1][k].size(); i++) 
            cal[k].push_back((cal[k][i - 1] + g[1][k][i]) % mod);
    }

    // 双指针匹配
    for (int k1 = 0; k1 <= n / 2; k1++) 
	{
        sort(g[0][k1].begin(), g[0][k1].end());

        for (int k2 = 0; k2 <= n - n / 2; k2++) 
		{
            if (k1 + k2 == n) continue;

            int p = qpow(C[n][k1 + k2], mod - 2);
            int inv_n_k = qpow(n - k1 - k2, mod - 2);
            int pos = (int)g[1][k2].size() - 1;

            for (int sum1 : g[0][k1]) 
			{
                while (pos >= 0 && g[1][k2][pos] >= x - sum1) 
                    pos--;
                if (pos < 0) break; // 如果最小的也装不下了，后面更不可能

                int num = pos + 1, sum2 = cal[k2][pos], sm1 = sum1 % mod;
                int rem = (num * tot % mod - num * sm1 % mod - sum2) % mod;
                rem = (rem % mod + mod) % mod;
                
                int e = rem * inv_n_k % mod;
                ans = (ans + p * e % mod) % mod;
            }
        }
    }

    cout << (ans % mod + mod) % mod << "\n";
    return 0;
}
```
::::

### 注意事项
请一定一定要及时取模（并且注意负数），否则会不断 WA。~~不要问我怎么知道的。~~

## 一些可以学习到的东西

作为蒟蒻，这道题我在考场上并没有写出来。（果然大部分情况下还是没办法场切蓝题吗 QwQ）。但是为了下一次写出来（或者遇到类似的题，至少能找到正确方向），还是可以学到一些东西的。

1. 如果遇到题目需要枚举，发现数据范围完全枚举太大了，但是如果除以 $2$ 刚好，不妨考虑一下**折半搜索**。

2. 如果是期望 / 概率题，在过程中计算、只考虑下一步，往往会比在结尾黏黏糊糊一长串东西好处理（？）

3. 至于二分或是双指针，更多是一个实现的工具，似乎并没有太多特别的。但是，排列组合真的很重要啊。

---

### 题解 8：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-06-30 10:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fgf2r2x9

赛后看题解才发现，赛时认为会 TLE 的做法就是官解。
## 题意简述
给定 $\{a_n\}$ 和 $x$。反复随机挑选 $\{a_n\}$ 中的，要求不重复，一直到和大于等于 $x$ 时停止。求最后和的期望。

## 思路
考虑 $a_i$ 的贡献。设一开始选的序列已经确定，依次选第 $p_1,p_2,\dots,p_n$ 个数。则 $a_{p_k}$ 能产生贡献的充要条件即 $\sum_{i=1}^{k-1} a_{p_i} < x$。

设集合 $S = \{p_1,p_2,\dots,p_{k-1}\}$。对于所有 $n!$ 种排列，$S$ 内的元素可以任排，$S$ 外不含 $p_k$ 的元素可以任排。故 $S$ 出现的概率 $P(S) = \dfrac{|S|!(n-|S|-1)!}{n!}$。

设期望为 $E$，则：

$$\begin{aligned}E &= \sum_{i=1}^n a_i \sum_{\substack{S \subseteq \{1,2,\dots,n\} \setminus \{i\} \\ \sum_{k \in S} a_k < x}} P(S) \\ &= \sum_{S \subseteq \{1,2,\dots,n\}} P(S) \sum_{i \notin S} a_i \\ &= \sum_{S \in \{1,2,\dots,n\}} P(S) (\sum_{i=1}^n a_i - \sum_{i \in S} a_i)\end{aligned}$$

~~注意到 $n \le 40$ 且本题时限三秒，~~ 考虑使用折半搜索。将 $U = \{1,2,\dots,n\}$ 分成左半集合 $L$ 和右半集合 $R$（$L \cap R = \varnothing$，$L \cup R = U$）。处理出 $L$ 和 $R$ 中所有子集和小于 $x$ 的子集集合 $L'$ 和 $R'$。

按集合元素和从小到大枚举 $L'$ 中的所有集合 $l$。此时我们发现，$r \in R'$ 的最大值要求缩小了，可以使用双指针维护合法的集合 $r$。由于 $P(S) = P(l \cup r)$ 只和 $|l| + |r|$ 有关，用数组存储所有满足 $|r| = i$ 的集合数量 $c_i$ 以及元素和之和 $s_i$ 即可，删除集合 $r$ 时只需要将数组内对应数据清除。

最后枚举 $l$ 时枚举 $|r|$。设 $t = \sum_{i=1}^n a_i$，大小为 $m$ 的所有集合 $S$ 的 $P(S)$ 为 $p(m)$，则 $l$ 对答案的贡献即：

$$\sum_{i=0}^{|R|} p(|l| + i)((t - \sum_{j \in l} a_j)c_i - s_i)$$

所有贡献相加即得答案。若取 $|L| = \lfloor \frac{n}{2} \rfloor$，时间复杂度为 $O(2^{\frac{n}{2}} n)$，空间复杂度为 $O(2^{\frac{n}{2}})$，足以通过本题。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr ll MOD = 998244353;
ll fastpow(ll a, ll b) {
  ll res = 1;
  while (b) {
    if (b & 1)
      res = res * a % MOD;
    a = a * a % MOD;
    b >>= 1;
  }
  return res;
}
int n, lc, rc;
ll a[47];
ll x;
vector<pair<ll, int>> l, r; // {集合元素之和，大小}
ll sum, tot = 0;
ll fac[47];
ll ifac[47];
void init() {
  fac[0] = 1;
  for (int i = 1; i <= n; i++)
    fac[i] = fac[i - 1] * i % MOD;
  ifac[n] = fastpow(fac[n], MOD - 2);
  for (int i = n - 1; i >= 0; i--)
    ifac[i] = ifac[i + 1] * (i + 1) % MOD;
}
inline ll p(int s) { return fac[s] * fac[n - 1 - s] % MOD * ifac[n] % MOD; }
ll c[27];
ll s[27];
ll ans = 0;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> x;
  init();
  for (int i = 1; i <= n; i++) {
    cin >> a[i];
    tot += a[i];
  }
  lc = n >> 1;
  rc = n - lc;
  for (int i = 0; i < (1 << lc); i++) {
    sum = 0;
    for (int j = 1; j <= lc; j++)
      if (i & (1 << (j - 1)))
        sum += a[j];
    if (sum < x)
      l.emplace_back(make_pair(sum, __builtin_popcount(i)));
  }
  for (int i = 0; i < (1 << rc); i++) {
    sum = 0;
    for (int j = lc + 1; j <= n; j++)
      if (i & (1 << (j - lc - 1)))
        sum += a[j];
    if (sum < x)
      r.emplace_back(make_pair(sum, __builtin_popcount(i)));
  }
  sort(l.begin(), l.end());
  sort(r.begin(), r.end());
  for (auto k : r) {
    c[k.second]++;
    s[k.second] = (s[k.second] + k.first) % MOD;
  }
  auto it = r.end() - 1;
  for (auto k : l) {
    while (it >= r.begin() && it->first >= x - k.first) {
      c[it->second]--;
      s[it->second] = (s[it->second] + MOD - it->first % MOD) % MOD;
      it--;
    }
    for (int i = 0; i <= rc; i++)
      ans = (ans + p(k.second + i) *
                       ((((tot - k.first) % MOD) * c[i] + MOD - s[i]) % MOD)) %
            MOD;
  }
  cout << ans << '\n';
}
```
upd on 26/7/1：修复了一处笔误。

---

### 题解 9：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：wenhaoran11（UID 1461518）
- 发布时间：2026-06-29 10:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/34i5kdoi

## 前言
什么叫折半搜索的英文给我翻译成了中间相遇？
## 题解
因为不能直接深搜来做，所以我们可以降低搜索来 $2$ 倍时间复杂度。

我们将 $a$ 的所有排列展出来，也就是说你每次都会在一个排列里选择一个前缀，所以这样的话顺序就不重要了。那么如何判断下一个能不能取呢？如果 $sum_i < x$ 就能继续选了。

答案就是 $ans = \sum_{S}^{sum < x} \frac{1}{\binom{n}{k}} \times \frac{tot - sum_s}{n-k}$。第一个是所选到这个排列的概率，第二个是用总和除以方案数算期望。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=45,K=25,mod=998244353;
int n,x,tot=0,ans=0,a[N],fac[N],inv[N];
vector<int> mp[2][N];
vector<int> sum[N];
int qpow(int a,int b){
	int res=1;
	while(b){
		if(b&1) res=(res*a)%mod;
		a=(a*a)%mod;
		b>>=1;
	}
	return res;
}
int C(int n,int m){
	if(n<0||m<0||n<m) return ~(-1);
	return fac[n]*inv[m]%mod*inv[n-m]%mod;
}
void dfs(int s,int t,int id,int sum,int k){
	if(s>t){
		mp[id][k].push_back(sum);
		return;
	}
	dfs(s+1,t,id,sum+a[s],k+1);
	dfs(s+1,t,id,sum,k);
}
signed main(){
	fac[0]=1;
	for(int i=1;i<=N-2;i++){
		fac[i]=(fac[i-1]*i)%mod;
	}
	inv[N-2]=qpow(fac[N-2],mod-2);
	for(int i=N-3;i>=0;i--){
		inv[i]=(inv[i+1]*(i+1))%mod;
	}
	scanf("%lld%lld",&n,&x);
	for(int i=1;i<=n;i++){
		scanf("%lld",&a[i]);
		tot=(tot+a[i])%mod;
	}
	dfs(1,n/2,0,0,0);
	dfs(n/2+1,n,1,0,0);
	for(int k=0;k<=n-n/2;k++){
		sort(mp[1][k].begin(),mp[1][k].end());
		if(mp[1][k].empty()) continue;
		sum[k].push_back(mp[1][k][0]);
		for(int i=1;i<(int)mp[1][k].size();i++){
			sum[k].push_back((mp[1][k][i]+sum[k][i-1])%mod);
		}
	}
	for(int k1=0;k1<=n/2;k1++){
		sort(mp[0][k1].begin(),mp[0][k1].end());
		for(int k2=0;k2<=n-n/2;k2++){
			if(k1+k2==n) continue;
			int pos=mp[1][k2].size()-1;
			int Cnk=qpow(C(n,k1+k2),mod-2)%mod;
			int nk=qpow(n-k1-k2,mod-2)%mod;
			for(auto sum1 : mp[0][k1]){
				while(pos>=0&&mp[1][k2][pos]>=x-sum1){
					pos--;
				}
				if(pos<0) break;
				int num=pos+1,sum2=sum[k2][pos];
				int res=(num*tot%mod-num*(sum1%mod)%mod-sum2%mod)%mod;
				res=(res+mod)%mod;
				res=((res*Cnk)%mod)%mod;
				res=(res*nk%mod)%mod;
				ans=(ans+res%mod)%mod;
			}
		}
	}
	printf("%lld",ans);
	return ~(-1);
}
```
## 警示后人
算逆元要提前算出来，不要每次都算一遍。

---

### 题解 10：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：ANDER_（UID 1226854）
- 发布时间：2026-06-28 15:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3ur0qi72

容易得出：

$$
E = \frac{1}{n}\sum_{\substack{S \isin [n]\\ \sum_{j\isin S}A_j < X}}\frac{\sum_{i \not \isin S}A_i}{\binom{n - 1}{|S|}}
$$

我们来解释一下它的含义。

假设你已经取了一个集合 $S$ 里的点，满足 $\sum S < X$。对于任意 $x \not \isin S$，考虑操作序列数量就能求出下一步取到 $x$ 的概率：

$$
\frac{|S|!(n - |S| - 1)!}{n!} = \frac{1}{n\binom{n - 1}{|S|}}
$$

套一个期望就能得到上面的式子。

定义 $S_{all} = \sum_i A_i$，做一下变换：

$$
E = \frac{1}{n}\left(S_{all}\sum_{\substack{S \isin [n]\\\sum_{j\isin S}A_j < X}}\frac{1}{\binom{n - 1}{|S|}} - \sum_{\substack{S \isin [n]\\\sum_{j\isin S}A_j < X}}\frac{\sum_{j \isin S}A_j}{\binom{n - 1}{|S|}}\right)
$$

问题就转为求一下这两个和式的值。

$n \le 40$ 想到折半搜索加双指针，预处理一些东西很容易就能做到 $\Theta(n2^{n / 2})$。

::::success[代码]
``` cpp line-numbers
#include <bits/stdc++.h>

// #define MSOD
using namespace std;
using ll = long long;

const int N = 45;
const ll M = 998244353; 

int n;
ll X;
ll a[N], fac[N], inv[N], invc[N];
vector<ll> smr[N], pre[N];
vector<pair<ll, int>> sml;
ll qp(ll a, ll b) {
	ll res = 1;
	while(b) {
		if(b & 1) res *= a, res %= M;
		a *= a, a %= M;
		b >>= 1;
	}
	return res;
}
void TEST() {
	cin>>n>>X;
	ll all = 0;
	for(int i = 0 ; i < n ; i ++) cin>>a[i], all += a[i], all %= M;
	for(int i = 0 ; i < n ; i ++) invc[i] = fac[i] * fac[n - i - 1] % M * inv[n - 1] % M;
	int c0 = n / 2, c1 = n - n / 2;
	for(int S = 0 ; S < (1 << c1) ; S ++) {
		ll sm = 0;
		for(int i = 0 ; i < c1 ; i ++) if((S >> i) & 1) sm += a[c0 + i];
		smr[__builtin_popcountll(S)].push_back(sm);
	}
	for(int i = 0 ; i <= c1 ; i ++) {
		if(smr[i].empty()) continue;
		sort(begin(smr[i]), end(smr[i]));
		ll now = 0;
		for(int j = 0 ; j < (int)smr[i].size() ; j ++) {
			now += smr[i][j] % M, now %= M;
			pre[i].push_back(now);
			// cout<<now<<" ";
		}
		// cout<<endl;
	}
	for(int S = 0 ; S < (1 << c0) ; S ++) {
		ll sm = 0;
		for(int i = 0 ; i < c0 ; i ++) if((S >> i) & 1) sm += a[i];
		sml.push_back({sm, __builtin_popcount(S)});
	}
	ll s0 = 0, s1 = 0;
	sort(begin(sml), end(sml), greater<pair<ll, int>>());
	for(int i = 0 ; i <= c1 ; i ++) {
		if(smr[i].empty()) continue;
		int r = 0;
		for(auto [sm, sz] : sml) {
			if(X - sm <= 0 || sz + i >= n) continue;
			while(r < (int)smr[i].size() && smr[i][r] < X - sm) r ++;
			// cout<<sm<<" "<<sz<<" "<<r<<endl;
			if(r == 0) continue;
			s0 += (ll)r * invc[sz + i] % M, s0 %= M;
			s1 += invc[sz + i] * (sm % M * r % M + pre[i][r - 1]) % M, s1 %= M;
		}
		// cout<<s0<<" "<<s1<<endl;
	}
	ll ans = all * s0 % M - s1 + M;
	ans %= M;
	cout<<(ans * qp(n, M - 2)) % M;
	return;
}
/*

2 4
2 3
*/
signed main() {
	ios::sync_with_stdio(false), cout.tie(0), cin.tie(0);
	int TC = 1;
#ifdef MSOD
	cin>>TC;
#endif
	fac[0] = fac[1] = inv[0] = inv[1] = 1;
	for(int i = 2 ; i < N ; i ++) fac[i] = fac[i - 1] * i % M, inv[i] = (M - M / i) * inv[M % i] % M;
	for(int i = 2 ; i < N ; i ++) inv[i] = inv[i - 1] * inv[i] % M;
	while(TC --) TEST();
	return 0;
}
```
::::

---

### 题解 11：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：Hoshino_Echo（UID 547238）
- 发布时间：2026-06-28 23:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/o7773fcw

是拆期望好题，我们有救了！

经过这个题还是学到了不少东西来着。

我们对于这个题，我们设 $p_i$ 代表 $a_i$ 被选中的概率。那么答案显然为 $\sum_{i=1}^{n} a_ip_i$。我们完成了拆贡献。我们要求的便是计算贡献。

我们把这个题等价，等价于对于所有 $1 \sim n$ 的排列盗贼按顺序取第 $i$ 个被选中的排列数。

我们形象考虑，什么情况下 $i$ 会被打开。我们设 ${f_i}_x$ 代表不包括第 $i$ 个箱子我们选择 $k$ 个箱子总和不到的种数。那么我们再这之后接第 $i$ 个箱子，显然我们发现答案为 $\sum_{j=0}^{n-1} {f_i}_j \times k! \times (n-k-1)!$。

理所当然，最后求得 $p_i$ 还要除以 $n!$。然后我们发现 $p_i = \sum_{k=0}^{N-1} \frac{{f_i}_k}{N \times \binom{N-1}{k}}$。

然后我们再次转化，我们要求的是 $\sum_{i=1}^{n} a_ip_i$，化式子有 $ \sum_{k=0}^{N-1} \frac{1}{N \times \binom{N-1}{k}} \times \sum_{i=1}^{N} A_i \times {f_i}_k$。

考虑其意义。我们发现对于每个集合，不在其中的 $a_i$ 被算了一遍。然后折半搜索加上二分即可。

---

### 题解 12：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-06-28 15:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1lklz24h

首先我们发现，对于 $n!$ 种排列，每一种都有一个唯一确定的停止为止，且每一种的概率相同，于是期望转计数。  
然后，对于某一个保险箱，它在一个排列种会被打开当且仅当它前面的所有保险柜的和小于 $x$。于是我们考虑枚举。  
注意到 $n \le 40$，折半搜索的标志，思考发现可做，于是折半搜索，后统计答案，做完了。  
时间复杂度 $O(2^{n/2} n^2)$。  
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
#define sort stable_sort
const ll mod=998244353;
ll read()
{
    ll k=0,f=1;
    char c=getchar();
    while(c<'0'||c>'9')
    {
        if(c=='-')f=-1;
        c=getchar();
    }
    while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
    return k*f;
}
ll fpow(ll x,ll y)
{
    ll res=1;
    while(y)
    {
        if(y&1)res=res*x%mod;
        x=x*x%mod;
        y>>=1;
    }
    return res;
}
ll fac[45],ifac[45];
void init()
{
    fac[0]=ifac[0]=1;
    for(int i=1;i<=43;++i)fac[i]=fac[i-1]*i%mod;
    ifac[43]=fpow(fac[43],mod-2);
    for(int i=42;i>=1;--i)ifac[i]=ifac[i+1]*(i+1)%mod;
}
struct Node
{
    ll s,v;
    int k;
}r[1<<20];
int n,lk[1<<20],lres[25],rres[25];
ll X,a[45],sum=0,pre[1<<20],ls[1<<20];
int main()
{
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    init();
    n=read(),X=read();
    for(int i=0;i<n;++i)a[i]=read(),sum+=a[i];
    int mid=n/2,rd=n-mid;
    int lcnt=(1<<mid);
    for(int i=0;i<lcnt;++i)
    {
        ll s=0;
        int k=0;
        for(int j=0;j<mid;++j)if((i>>j)&1)s+=a[j],k++;
        ls[i]=s;lk[i]=k;
    }
    int rcnt=(1<<rd);
    for(int i=0;i<rcnt;++i)
    {
        ll s=0;
        int k=0;
        for(int j=0;j<rd;++j)if((i>>j)&1)s+=a[mid+j],k++;
        r[i].s=s;r[i].k=k;r[i].v=s%mod;
    }
    sort(r,r+rcnt,[](Node x,Node y){return x.k==y.k?x.s<y.s:x.k<y.k;});
    memset(lres,-1,sizeof(lres));
    for(int i=0;i<rcnt;++i)
    {
        int k=r[i].k;
        if(lres[k]==-1)lres[k]=i;
        rres[k]=i;
    }
    for(int k=0;k<=rd;++k)
    {
        if(lres[k]==-1)continue;
        pre[lres[k]]=r[lres[k]].v;
        for(int i=lres[k]+1;i<=rres[k];++i)pre[i]=(pre[i-1]+r[i].v)%mod;
    }
    ll ssum=sum%mod,ans=0;
    for(int i=0;i<lcnt;++i)
    {
        int k1=lk[i];
        ll sum1=ls[i],limit=X-sum1;
        if(limit<=0)continue;
        ll tsm=(ssum-sum1%mod+mod)%mod;
        for(int k2=0;k2<=rd;++k2)
        {
            if(lres[k2]==-1)continue;
            int l=lres[k2],rr=rres[k2];
            int pos=lower_bound(r+l,r+rr+1,limit,[](Node x,ll v){return x.s<v;})-r;
            if(pos==l)continue;
            int cnt=pos-l,k=k1+k2;
            ll p1=tsm*fac[k]%mod*fac[n-1-k]%mod*cnt%mod;
            ll p2=fac[k]*fac[n-1-k]%mod*pre[pos-1]%mod;
            (ans+=p1-p2)%=mod;
        }
    }
    cout<<(ans+mod)%mod*ifac[n]%mod;
    return 0;
}
```

---

### 题解 13：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：kaikai_qwq（UID 1106246）
- 发布时间：2026-06-28 11:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y3lsveei

### 思路

显然，期望 $E = \sum_{i = 1}^n A_i\times P(i\ 被打开)$。

对于每一个 $i$，都有 $\frac{1}{n}$ 的概率在第 $k(1\le k\le n)$ 个位置打开。

设 $f(i, k)$ 表示去掉 $A_i$ 选择 $k$ 个总和 $<X$ 的方案数，则 $P(i\ 被打开 \mid i\ 在第\ k\ 个打开) = \frac{f(i, k - 1)}{\binom{n - 1}{k - 1}}$。

结合可得：

$$
E = \sum_{i = 1}^n A_i\times \frac{1}{n}\sum_{k = 1}^n \frac{f(i, k - 1)}{\binom{n - 1}{k - 1}}
$$

交换顺序，可得：

$$
E = \frac{1}{n}\sum_{k = 1}^n\frac{1}{\binom{n - 1}{k - 1}}\times \sum_{i = 1}^n A_i\times f(i, k - 1)
$$

现在，考虑怎么求 $g(k) = \sum_{i = 1}^n A_i\times f(i, k - 1)$。

一个 $|T| = k - 1$ 且 $\sum_{x\in T}x < X$ 的集合 $T$，可以为 $g(k)$ 贡献 $\sum_{i = 1}^n A_i - \sum_{x\in T}x$。

设长度为 $k - 1$ 的总和 $<X$ 的集合数量为 $cnt(k - 1)$，这些集合的总和为 $sum(k - 1)$，则这些集合为 $g(k)$ 贡献 $\sum_{i = 1}^nA_i\times cnt(k - 1) - sum(k - 1)$。

对于 $sum(k)$ 和 $cnt(k)$，不难用折半搜索求出（这算是折半搜索的模板了，不会可以看一看[这一题](https://www.luogu.com.cn/problem/P4799)）。

https://atcoder.jp/contests/abc464/submissions/77041549

---

### 题解 14：题解：AT_abc464_f [ABC464F] Random Vault Heist

- 作者：_Lerche_（UID 1448462）
- 发布时间：2026-06-29 19:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5wj8blbc

水水估值；竞选最垃圾做法。首先期望转计数。

考虑拆贡献，$a_x$ 会在多少种开箱顺序里面产生贡献？一种顺序能产生贡献，当且仅当他之前的箱子价值之和 $<X$，此时 $a_x$ 会产生一次贡献。

这样就好办了，考虑枚举 $a_x$ 之前选择的物品集合 $S$，设 $w(S)=\sum_{i\in S}a_i$，答案为：

$$\dfrac{1}{n!}\sum_{i=1}^n a_i\sum_{S}[i\notin S \land w(S) < X](|S|)!(n-|S|-1)!$$

如果你直接对着这个做就会有一个特别石且跑的很慢的一个错误算法，我们考虑从枚举 $a_i$ 变成枚举 $S$ 进一步优化一下：

$$\dfrac{1}{n!}\sum_{S}[w(S)<X](|S|)!(n-|S|-1)!\sum_{i\notin S}a_i$$

这个就简单一点了。注意到 $n\le 40$，考虑折半搜索。枚举序列前一半的一个子集 $P$，后一半的一个子集 $Q$，令 $S = Q\cup T$。

因为最后的答案和集合大小的阶乘有关，考虑先枚举一个 $|P|,|Q|$，将所有 $P,Q$ 都按照 $w(S)$ 的值排序，做一个双指针即可。

时间复杂度为 $O(2^{n/2}n^2)$，但是跑的飞快（？），[submission](https://atcoder.jp/contests/abc464/submissions/77032200)。

---

