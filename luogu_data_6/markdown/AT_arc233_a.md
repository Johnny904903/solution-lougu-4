# AT_arc233_a [ARC233A] Strange Subset Sum

- 难度：省选/NOI−（difficulty=6）
- 标签：鸽笼原理, 快速傅里叶变换 FFT, 分类讨论, bitset
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc233_a

## 题目描述

这是一道**交互题**（即你的程序将会通过标准输入输出与评测机进行交互）。

你将会得到一个正整数 $N$。

对于一个包含正整数的集合 $X$，当它的一个子集和为 $N$ 时我们称它是 $X$ 的特殊子集。

交互库中有一个隐藏的集合 $A$ 满足下列的所有要求，但你不能直接知道 $A$ 中每个元素的值。
- $|A|=\left\lfloor\frac{N}{2}\right\rfloor$
- $A$ 中的每一个元素都是一个介于 $1$ 到 $N - 1$ 之间的整数。

你可以最多向评测机询问下列问题 $\left\lfloor\frac{3N}{4}\right\rfloor$ 次。

- 选择一个在 $1$ 到 $N - 1$ 之间的整数 $a$，并询问 $a$ 是否存在于集合 $A$ 中。

考虑隐藏的集合 $A$ 是否有一个特殊子集。如果有，则求出具有最少元素个数的特殊子集。

你需要解决 $T$ 组测试数据。

## 输入格式

无

## 输出格式

无

## 提示

### 交互说明

这是一道交互题（即你的程序将会通过标准输入输出与评测机进行交互）。

首先，从标准输入中接受测试数据组数 $T$。

接着是 $T$ 组测试数据，每组测试数据按照下列的方式进行。

从标准输入中读入整数 $N$。

> $N$

接着，你可以进行最多 $\left\lfloor\frac{3N}{4}\right\rfloor$ 次询问。向标准输出中以如下格式进行输出：

> $?\ a$

在这里，$a$ 必须要满足下列条件：
- $1 \le a \le N - 1$
- a 是个整数。

当 $a$ 在 $A$ 集合中，评测机将从标准输入中返回 `Yes`，反之则回复 `No`。

不过，当 $a$ 不满足上述条件或询问次数超限时，评测机将会返回 `-1`。

如果评测机返回了 `-1`，你的程序已经被判定为错误的。在这个时候，你应当立即终止程序的运行。

若 $A$ 不存在特殊子集，则令 $S=-1$；否则令 $S$ 为特殊子集中元素个数的最小值。  
一旦求出 $S$，按以下格式输出到标准输出：

> $! S$

当还有下一个测试数据时则继续处理，当处理完最后一个测试数据时，立即终止你的程序。

### 注意事项

- **每次输出后都要换行，并刷新标准输出。否则可能会被判定为 TLE。**
- **如果程序在交互过程中输出了格式错误的内容或提前终止，判定结果将不确定。**
- 处理完最后一个测试数据后，请立即终止程序。否则判定结果将不确定。
- 交互库非自适应。对于每个测试数据，评测机在交互开始前就已经确定了集合 $A$。

### 交互样例

以下是 $ N=6,A=\lbrace1,2,4\rbrace $ 的样例交互。此时 $ \left\lfloor\frac{3N}{4}\right\rfloor=4 $，因此最多可以提出 $ 4 $ 次询问。

输入输出解释

输入 `1`，首先给出测试用例个数 $ T $。

输入 `6`，然后给出整数 $ N $。

输出 `? 2`，询问 $ a=2 $。

输入 `Yes`，由于 $ 2 $ 包含在 $ A $ 中，所以评测机返回 `Yes`。

输出 `? 5`，询问 $ a=5 $。

输入 `No`，由于 $ 5 $ 不包含在 $ A $ 中，所以评测机返回 `No`。

输出 `? 3`，询问 $ a=3 $。

输入 `No`，由于 $ 3 $ 不包含在 $ A $ 中，所以评测机返回 `No`。

输出 `! 2`，你知道答案是 $ 2 $ 了，输出它。

### 数据范围

- $1 \le T \le 5 \times 10 ^ 4$
- $4 \le N \le 2 \times 10 ^ 5$
- 所有数据的 $N$ 之和不超过 $ 2\times 10^5$。
- 所有输入的值都为整数。

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_arc233_a [ARC233A] Strange Subset Sum

- 作者：Shellchen（UID 935896）
- 发布时间：2026-11-16 21:40
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/mj1p1jjt

**注意：以下的内容不是闲话，是题解正文的一部分。**

> hsz 讲课讲了这个题。
>
> 思考一段时间。『我想到了一个做法。』
>
> 『不妨 $n$ 是奇数。很明显如果答案不是 $2$，应该是每对和为 $n$ 的数恰好有一个。』
>
> 『询问一遍 $1\sim\lfloor\frac n2\rfloor$，有一部分数有一部分没有，遍历更小的子集全部询问一遍 $n$ 减去对应的数，如果两个对应的数存在性相同那直接输出 $2$。』
>
> 『如果这样没有结束，那整个集合你就都知道了，于是就能做了。』
>
> 『如果 $n$ 是偶数，那么 $\frac n2$ 也一定有，多问一次即可。』
>
> 「全知道了之后你要怎么做？」
>
> 『啊？』

没错我被最后一步卡住了。

注意到如果答案是 $4$ 或者更大，设这个最小子集是 $a+b+S$，其中 $S$ 是很多个数之和。那么集合中一定不可能有 $S$，于是就一定有 $n-S$，可以把 $a+b$ 替换成 $n-S$，矛盾。所以答案最大是 $3$，判掉 $2$ 之后直接 bitset 优化背包即可。

复杂度 $O(\frac {n^2}w)$。注意要手写 bitset。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ui unsigned int
#define i128 __int128_t
#define u128 __uint128_t
#define i16 short
#define u16 unsigned i16
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#define ll long long
#define ull unsigned ll
#define i32 signed
#define u32 unsigned
#ifdef int
#define inf (int)(1e18)
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#else
#define inf (int)(1e9)
#define infl (ll)(1e18)
#define popc(x) __builtin_popcount(x)
#define ctz(x) __builtin_ctz(x)
#define clz(x) __builtin_clz(x)
#define popcl(x) __builtin_popcountll(x)
#define ctzl(x) __builtin_ctzll(x)
#define clzl(x) __builtin_clzll(x)
#define pll pair<ll,ll>
#endif
#define push emplace
#define insert emplace
#define pb emplace_back
#define pf emplace_front
#define ppb pop_back
#define ppf pop_front
const int N=1e6+10,mod=1e9+7;
struct bits
{
	vector<ull>a;
	int len;
	bits():len(0){}
	void reset(){a.assign(len+10,0);}
	void set(){a.assign(len+10,0xffffffffffffffffull);}
	void resetlen(int n){len=(n+63>>6)+5;reset();}
	void setlen(int n){len=(n+63>>6)+5;set();}
	void set(int tp){int p=(tp>>6),q=(tp&63);a[p]|=(1ull<<q);}
	void reset(int tp){int p=(tp>>6),q=(tp&63);a[p]&=(0xffffffffffffffffull^(1ull<<q));}
	bool get(int tp){int p=(tp>>6),q=(tp&63);return a[p]>>q&1;}
	bits& operator|=(const bits& rhs){for(int i=0;i<len;i++) a[i]|=rhs.a[i];return *this;}
	bits& operator&=(const bits& rhs){for(int i=0;i<len;i++) a[i]&=rhs.a[i];return *this;}
	bits& operator^=(const bits& rhs){for(int i=0;i<len;i++) a[i]^=rhs.a[i];return *this;}
	bits& operator<<=(const int& n){int p=(n>>6),q=(n&63);for(int i=len-1;i>=0;i--) a[i]=((i>=p?a[i-p]:0)<<q)|(q?(((i>=p+1?a[i-p-1]:0)>>(64-q))&((1ull<<q)-1)):0);return *this;}
	bits& operator>>=(const int& n){int p=(n>>6),q=(n&63);for(int i=0;i<len;i++) a[i]=((i+p<len?a[i+p]:0)>>q)|(q?(((i+p+1<len?a[i+p+1]:0)&((1ull<<q)-1))<<(64-q)):0);return *this;}
	friend bits operator|(bits a,const bits& b){a|=b;return a;}
	friend bits operator&(bits a,const bits& b){a&=b;return a;}
	friend bits operator^(bits a,const bits& b){a^=b;return a;}
	friend bits operator<<(bits a,const int& b){a<<=b;return a;}
	friend bits operator>>(bits a,const int& b){a>>=b;return a;}
}bs;
void solve()
{
	int n;
	cin>>n;
	vector<int>v0,v1;
	if(n%2==0)
	{
		cout<<"? "<<n/2<<endl;
		string s;
		cin>>s;
		if(s=="No"){cout<<"! 2"<<endl;return;}
	}
	for(int i=1;i*2<n;i++)
	{
		cout<<"? "<<i<<endl;
		string s;
		cin>>s;
		if(s=="Yes") v1.pb(i);
		else v0.pb(i);
	}
	if(v1.size()>v0.size()) for(auto v:v0)
	{
		cout<<"? "<<n-v<<endl;
		string s;
		cin>>s;
		if(s=="No"){cout<<"! 2"<<endl;return;}
	}
	else for(auto v:v1)
	{
		cout<<"? "<<n-v<<endl;
		string s;
		cin>>s;
		if(s=="Yes"){cout<<"! 2"<<endl;return;}
	}
	bs.resetlen(n);
	bs.set(0);
	for(auto v:v1) bs|=bs<<v;
	for(auto v:v0) bs|=bs<<n-v;
	if(n%2==0) bs|=bs<<n/2;
	if(bs.get(n)) cout<<"! 3"<<endl;
	else cout<<"! -1"<<endl;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
}
```
:::

---

### 题解 2：题解：AT_arc233_a [ARC233A] Strange Subset Sum

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-10-28 21:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2jztey8u

交交的互。

首先判断答案为 $2$ 的情况，先问出来 $\forall i \le \lfloor \frac n 2 \rfloor$ 是否在集合中。为了保证询问次数按照分讨，如果在的比不在的少，在对于所有在的问是否有 $n - i$ 也在集合中，有的话答案就是 $2$；如果不在的更少，那么问是否所有不在集合中的 $i$ 的 $n - i$ 在不在，如果存在一个 $i$ 使得 $i$ 和 $n - i$ 都不在，不难发现存在 $k$ 使得 $k$ 和 $n - k$ 都在，此时答案也为 $2$。

上面就可以在 $\lfloor \frac {3n} 4 \rfloor$ 次之内判断是否有答案为 $2$ 的情况。对于答案不是 $2$，不难发现对于每个 $i$，$i$ 和 $n - i$ 只有一个在集合中，由于我们之前问了 $\forall i \le \lfloor \frac n 2 \rfloor$ 是否在集合中，那么我们就可以确定出在集合中的所有元素了。对于剩下的求答案，手玩一下发现当答案有解时一定是 $3$，考虑直接暴力 bitset 判断能不能凑出 $n$，可以说明答案是 $3$，否则无解。做完了。

[code](https://atcoder.jp/contests/arc233/submissions/80388753)

---

### 题解 3：题解：AT_arc233_a [ARC233A] Strange Subset Sum

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2026-11-04 15:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/h72fz33m

答案只有 $-1,2,3$。

设 $m=\lceil\frac{n}{2}\rceil$，先把 $[m,n)$ 的全询问一遍。当 $n$ 为偶数的时候，如果 $n/2$ 未出现，则因为得出现 $m$ 个数，而一共只有 $m-1$ 个配对，所以答案一定是 $2$。

否则，如果 $[m,n)$ 里，未出现的比较多，则对于出现的 $x$ 询问 $n-x$。若 $n-x$ 出现过，就直接报告 $2$。否则如果出现的比较多，则对于未出现的 $x$ 询问 $n-x$，若 $n-x$ 未出现，则类似 $n$ 为偶数且 $n/2$ 未出现的情况，此时根据鸽笼原理一定存在一个配对。

对于剩余情况，则说明没询问的一定是都出现了或者都未出现。此时相当于已经求出了整个集合，直接 NTT 或者 bitset 优化 DP 即可做到 $\mathcal O(n\log n)$ 或者 $\mathcal O(n^2/w)$ 判断答案是否为 $3$。

接下来补一下答案只有 $-1,2,3$ 的证明。~~打表发现是对的，Proof by Code。~~

反证，设最小的子集 $S$ 有 $k\geq 4$ 个元素。

取 $x=\max S$，再从 $S$ 中最小的两个元素里选一个 $y$，使得 $z=n-x-y\neq x$。

注意到：$x+y\gt x$，所以 $x+y\notin S$。$z$ 是剩下 $k-2\geq2$ 个元素的和，因此比它们都大；又有 $z\gt y$ 且 $z\neq x$，所以 $z\notin S$。

由于不存在大小为 $2$ 的解，且 $|A|=\lfloor\frac{n}{2}\rfloor$，每对 $(i,n-i)$ 中恰好选一个。因此 $x+y$ 和 $z=n-x-y$ 至少有一个属于 $A$。

若 $x+y\in A$，就把 $S$ 中的 $x,y$ 合并成 $x+y$。否则 $z\in A$，就把剩余的 $k-2$ 个元素合并成 $z$。

两种情况都得到更小的子集，与假设 $S$ 是最小的矛盾。

所以答案只能是 $-1,2,3$。

---

### 题解 4：题解：AT_arc233_a [ARC233A] Strange Subset Sum

- 作者：ylnx_（UID 1664562）
- 发布时间：2026-10-26 16:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v9520xr8

### 思路

首先最小答案是 $2$，然后可以想到一件事，如果 $x$ 存在集合且 $n-x$ 存在集合，则有解，若 $x$ 不存在，$n-x$ 也不存在，根据鸽巢原理，也有解。

然后很容易想到每一对和为 $n$ 的都必须问其中的一个，不然情况覆盖不完全，总是无法找到正确答案的，所以把前 $n÷2$ 个都问了，思考后面一半的状态怎么定，回顾上面的形式，一对和为 $n$ 的数关于集合的状态如果是一样的就会有一个 $2$ 的解，这启发我们在不在集合对询问没有影响，有影响的是状态，所以在问出来的数中，如果在集合的更少，就去问在集合的数的配对数在不在集合，如果不在的更少，就去问不在集合的，这样最大次数是合法的。

考虑如果问完之后没有解，怎么做，首先这是一个背包，但是值域的原因，这个东西肯定是做不了的，所以考虑找答案的上下界。首先最小答案肯定是 $3$，考虑有没有大于 $3$ 的答案的情况发生，事实是没有，为什么？

首先我们是有一个约束的，若 $x$ 在集合，则 $n-x$ 不在集合，不然早退出了，然后令最小答案是 $k$，有一个方案 $\Sigma _{i=1}^{k} a_i=n$，对于任意两个 $a_i$ 和 $a_j$，会有约束 $a_i+a_j$ 不存在，则 $n-a_i-a_j$ 存在，这个形式显然很不对，因为 $n-a_i-a_j$ 存在，就会导致答案变成 $3$，所以最小答案是 $3$。

然后显然这个东西背包转移一下就可以了，用 bitset 优化。

代码如下：

```c++
#include<bits/stdc++.h>
#define int long long
#define rep(i,l,r) for(int i=l;i<=r;i++)
#define per(i,l,r) for(int i=l;i>=r;i--)
#define pb push_back
#define ull unsigned long long
using namespace std;
const int N=2e5+5;
int t;
int n;
int vis[N];
void solve(){
	cin>>n;
	rep(i,1,n-1)vis[i]=0;
	int cnt=0;
	rep(i,1,(n)/2){
		cout<<"? "<<i<<endl;
		string res;
		cin>>res;
		if(res=="Yes")vis[i]=1,cnt++;
	}
	if(cnt<=(n)/4){
		rep(i,1,(n)/2){
			if(i==n-i)continue;
			if(vis[i]){
				cout<<"? "<<n-i<<endl;
				string res;
				cin>>res;
				if(res=="Yes"){
					cout<<"! "<<2<<endl;
					return ;
				}
			}else if(i!=n-i)vis[n-i]=1;
		}
	}else{
		rep(i,1,(n)/2){
			if(!vis[i]){
				cout<<"? "<<n-i<<endl;
				string res;
				cin>>res;
				if(res=="No"){
					cout<<"! "<<2<<endl;
					return ;
				}
				if(n-i!=i)vis[n-i]=1;
			}
		}
	}
	bitset<N>dp[2];
	rep(i,1,n-1){
		if(vis[i]){
			if(dp[1][n-i]){
				cout<<"! "<<3<<endl;
				return ; 
			}
			dp[1]|=dp[0]<<i;
			dp[0][i]=1;
		}
	}
	cout<<"! "<<-1<<endl;
	return ;
}
signed main(){
//    ios::sync_with_stdio(0);
//    cin.tie(0),cout.tie(0);
    cin>>t;
    while(t--)solve();
    return 0;
}
```

---

### 题解 5：题解：AT_arc233_a [ARC233A] Strange Subset Sum

- 作者：__pyx__（UID 991302）
- 发布时间：2026-10-31 08:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5pcd3qn0

upd：CSP 飞升了。

---

速通题解攒 rp。

面向数据编程。首先你发现肯定需要 $i$ 和 $n-i$ 配对，就分成了大的和小的两组。如果 $n$ 是偶数会多出一个数 $\frac{n}{2}$ 。

然后你先判断是否能只由两个数组成。没有什么好的办法，直接把小的全问一遍，然后判断 $0$ 和 $1$ 哪个少，就问那些对应的大的。如果 $n$ 是偶数还要问一下 $\frac{n}{2}$。

判断能否三个数组成，就是是否存在两个小的数加起来是一个不存在的数。需要判一下 $n$ 是偶数时的 $\frac{n}{2}$。然后我直接 bitset 大转移。

显然不能只由三个以上的数组成吧，但我是不会证明。。。

感觉比较难写。

::::info[code]
```
#include<bits/stdc++.h>
using namespace std;
int n;
int v[200010];
int k;
vector<int> v1,v0;
bitset<200010> b1,b2;
signed main(){
	int t;
	cin>>t;
	while(t--){
		cin>>n;
		v1.clear(),v0.clear();
		int p=(n-1)/2;
		int k1=0,k0=0;
		for(int i=1;i+i<n;i++){
			cout<<"? "<<i<<endl;
			string op;cin>>op;
			if(op=="Yes"){
				v[i]=1,k1++;
				v1.push_back(i);
			}
			else {
				v[i]=0,k0++;
				v0.push_back(i);
			}
		}
		int g=0;
		if(k0<=k1){
			for(int i=0;i<k0;i++){
				int x=n-v0[i];
				cout<<"? "<<x<<endl;
				string op;cin>>op;
				if(op=="No")g++;
			}
			if(g){
				cout<<"! "<<2<<endl;
				for(int i=1;i<=n;i++)v[i]=0;
				continue;
			}
			else if(n%2==0){
				cout<<"? "<<n/2<<endl;
				string op;cin>>op;
				if(op=="No"){
					cout<<"! "<<2<<endl;
					for(int i=1;i<=n;i++)v[i]=0;
					continue;
				}
				else v[n/2]=1;
			}
		}
		else {
			for(int i=0;i<k1;i++){
				int x=n-v1[i];
				cout<<"? "<<x<<endl;
				string op;cin>>op;
				if(op=="Yes")g++;
			}
			if(g){
				cout<<"! "<<2<<endl;
				for(int i=1;i<=n;i++)v[i]=0;
				continue;
			}
			else if(n%2==0){
				cout<<"? "<<n/2<<endl;
				string op;cin>>op;
				if(op=="No"){
					cout<<"! "<<2<<endl;
					for(int i=1;i<=n;i++)v[i]=0;
					continue;
				}
				else v[n/2]=1;
			}
		}
		
		b1.reset();b2.reset();
		for(int i=1;i<=p;i++)if(!v[i])b2[i]=1;
		for(int i=p+1;i<=n;i++)if(v[n-i])b2[i]=1;
		for(int i=1;i<=p+1;i++)if(v[i])b1[i]=1;
//		for(int i=1;i<=n;i++)cout<<b2[i]<<" ";cout<<'\n';
		
		int f=0;
		for(int i=1;i<=p;i++)if(v[i]){
			b1[i]=0;
			b2[n-i]=0;
			b1<<=i;
			if((n-i)%2==0&&v[(n-i)/2])b2[n-(n-i)/2]=0;
//			for(int i=1;i<=n;i++)cout<<b1[i]<<" ";cout<<'\n';
//			for(int i=1;i<=n;i++)cout<<b2[i]<<" ";cout<<'\n';
			if((b1&b2).count())f=1;
			if((n-i)%2==0&&v[(n-i)/2])b2[n-(n-i)/2]=1;
			b1>>=i;
			b1[i]=1;
			b2[n-i]=1;
		}
		if(f)cout<<"! "<<3<<endl;
		else cout<<"! "<<-1<<endl;
		for(int i=1;i<=n;i++)v[i]=0;
	}
	
	return 0;
}


```
::::

---

### 题解 6：题解：AT_arc233_a [ARC233A] Strange Subset Sum

- 作者：int4399（UID 977901）
- 发布时间：2026-10-28 07:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zvdg7rik

题意：有一个不可重集合 $A$，满足：

- $|A|=\lfloor \frac n 2\rfloor$。

- $\forall x\in A,x\in[1,n-1]$。

你现在可以进行 $\lfloor \frac{3n}4\rfloor$ 次询问，每次询问一个 $x\in[1,n-1]$，交互库会告诉你 $x\in A$ 或 $x\notin A$，你要判断是否存在一个 $T\subseteq A$，满足 $\sum\limits_{i\in T} i=n$，若存在，求最小的 $|T|$，否则输出 $-1$。

$\frac 3 4n$ 的限制容易想到拆成 $\frac 1 2 n+\frac 1 4 n$，首先答案下界是 $2$，答案是 $2$ 的情况是平凡的，考虑什么时候答案不是 $2$。如果答案不是 $2$，那么 $i,n-i$ 一定有一个不属于 $S$，这个限制及其的强，这意味着只要存在一对 $(i,n-i)$ 都在 $S$ 里或都在 $S$ 外，那么鸽巢原理答案就是 $2$。我们先询问 $1\sim \frac n 2$，然后问出现次数较少的一半的匹配，这样即可判定答案是不是 $2$。此时我们便唯一确定了 $S$，那么可以跑一遍可行性背包判断无解，复杂度是 $O(\frac{n^2}w)$，考虑如果此时有解，答案是多少。发现此时答案一定是 $3$，考虑证明。

假设集合 $T\subseteq A$ 满足 $\sum\limits_{i\in T} i=n$，我们拿出两个元素 $(x,y)$，若 $n-x-y\in S$，我们得到大小为 $3$ 的一组解；否则 $n-x-y\in S$，则 $x+y\in S$，我们把 $x,y$ 从 $T$ 里删掉，把 $x+y$ 放进去，重复此流程直到 $|T|=3$ 即得到一组解。所以答案一定不超过 $3$。最后总复杂度 $O(\frac{n^2}w)$。

```
#include<bits/stdc++.h>
#define F(i,a,b) for(int i=(a);i<=(b);i++)
#define R(i,a,b) for(int i=(a);i>=(b);i--)
using namespace std;
const int N=2e5+5;
int T,n,vis[N];
bitset<N> f;
int ask(int x){cout<<"? "<<x<<endl;string s;cin>>s;return s=="Yes"?1:0;}
void print(int x){cout<<"! "<<x<<endl;}
vector<int> S;
void solve(){
    cin>>n,S.clear(),f.reset(),f[0]=1;F(i,1,n) vis[i]=0;
    int c1=0;F(i,1,n/2) vis[i]=ask(i),c1+=vis[i];
    if(c1<=n/4){F(i,1,n/2)if(vis[i]) vis[n-i]=ask(n-i);}
    else{F(i,1,n/2)if(!vis[i]) vis[n-i]=ask(n-i);}
    if(n%2==0&&!vis[n/2]) return print(2);
    int o=c1<=n/4?1:0;F(i,1,n/2)if(vis[i]==o&&vis[n-i]==o&&i+i!=n) return print(2);
    F(i,1,n/2)if(i+i!=n) S.push_back(vis[i]?i:n-i);if(vis[n/2]&&n%2==0) S.push_back(n/2);
    for(int v:S) f|=f<<v;print(f[n]?3:-1);
}int main(){
    cin>>T;while(T--) solve();
    return 0;
}
```

---

### 题解 7：题解：AT_arc233_a [ARC233A] Strange Subset Sum

- 作者：ylnx_（UID 1664562）
- 发布时间：2026-12-05 14:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/snrurhg5

### 思路
首先很容易看出来，如果一对和为 $n$ 的数都在集合或者都不在集合都可以有一个大小为 $2$ 的子集的解，然后把前 $n÷2$ 个问一下，然后发现是互补的，就是后面 $n÷2$ 个数里面在集合里的数量只有前面 $n÷2$ 个数里面不在集合里面的数量个，然后后 $n÷2$ 不在集合的数量同理，发现可以直接去问两个里面少的那个，就能把所有的数都问出来，而且问完之后 $i$ 和 $n-i$ 必有一个在集合，一个不在，如果不是就能根据上面的结论知道答案是 $2$，然后证明最小答案是 $2$ 或者 $3$，首先 $3$ 是存在的，但是不是每一组都存在，所以只能考虑证明 $4$ 个不行，来归纳答案，首先有 $x+y+z+u=n$，所以有约束 $n-x-y$ 不存在和 $n-z-u$ 不存在，然后根据上面的总结，因为 $n-x-y$ 不存在，所以 $x+y$ 存在，这时候聪明的小朋友发现了，若 $x+y$ 存在，则就只需要 $3$ 个就可以构造出答案了，所以没有四个的答案，然后 $5$ 个及以上的同样的手法就能搞出来了，所以不证了，所以答案只有 $[2,3]$ 或者无解。  

### 废话
赛时一直 re，原因是我转移用的 $dp_2$ 和 $dp_1$，导致赛时没切出来。    

代码如下：
```cpp
#include<bits/stdc++.h>
#define int long long
#define rep(i,l,r) for(int i=l;i<=r;i++)
#define per(i,l,r) for(int i=l;i>=r;i--)
#define pb push_back
#define ull unsigned long long
using namespace std;
const int N=2e5+5;
int t;
int n;
int vis[N];
void solve(){
	cin>>n;
	rep(i,1,n-1)vis[i]=0;
	int cnt=0;
	rep(i,1,(n)/2){
		cout<<"? "<<i<<endl;
		string res;
		cin>>res;
		if(res=="Yes")vis[i]=1,cnt++;
	}
	if(cnt<=(n)/4){
		rep(i,1,(n)/2){
			if(i==n-i)continue;
			if(vis[i]){
				cout<<"? "<<n-i<<endl;
				string res;
				cin>>res;
				if(res=="Yes"){
					cout<<"! "<<2<<endl;
					return ;
				}
			}else if(i!=n-i)vis[n-i]=1;
		}
	}else{
		rep(i,1,(n)/2){
			if(!vis[i]){
				cout<<"? "<<n-i<<endl;
				string res;
				cin>>res;
				if(res=="No"){
					cout<<"! "<<2<<endl;
					return ;
				}
				if(n-i!=i)vis[n-i]=1;
			}
		}
	}
	bitset<N>dp[2];
	rep(i,1,n-1){
		if(vis[i]){
			if(dp[1][n-i]){
				cout<<"! "<<3<<endl;
				return ; 
			}
			dp[1]|=dp[0]<<i;
			dp[0][i]=1;
		}
	}
	cout<<"! "<<-1<<endl;
	return ;
}
signed main(){
//    ios::sync_with_stdio(0);
//    cin.tie(0),cout.tie(0);
    cin>>t;
    while(t--)solve();
    return 0;
}
```

---

### 题解 8：题解：AT_arc233_a [ARC233A] Strange Subset Sum

- 作者：_ayaka_（UID 989571）
- 发布时间：2026-10-29 14:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/79zuip65

### 思路

首先可以发现，只要 $A$ 中存在一对 $x,y$ 满足 $x+y=N$，答案就是 $2$。因为单个元素至多为 $N-1$，不可能直接凑出 $N$，所以最小元素个数至少为 $2$。

对于答案不为 $2$ 的情况，其实也很显然：所有满足 $x+y=N$ 的数对都至多取了单边的 $x$ 或 $y$。我们只需要尝试用 $\left\lfloor \frac{3N}{4}\right\rfloor$ 次查询，判断是否存在某一对 $x,y$ 同时被包含在 $A$ 中。

一种可行的方案是：把可能的配对 $(x,N-x)$ 中较小的一侧记为 $x\le \left\lfloor \frac{N}{2}\right\rfloor$，较大的一侧记为 $y>\left\lfloor \frac{N}{2}\right\rfloor$。若 $N$ 为偶数，$x=\frac{N}{2}$ 时 $y=x$，不可能形成两个不同元素的配对，单独处理即可。

先花费 $\left\lfloor \frac{N}{2}\right\rfloor$ 次查询，问出所有较小侧的数是否在 $A$ 中，随后：

- 若在 $A$ 中的 $x$ 较少，就查询这些 $x$ 对应的 $y$。一旦某个 $y$ 也在 $A$ 中，就找到了一对和为 $N$ 的元素，答案即为 $2$；若这些 $y$ 都不在 $A$ 中，则由 $|A|=\left\lfloor \frac{N}{2}\right\rfloor$ 可推出其余配对的归属，从而确定整个 $A$。
- 否则，就查询不在 $A$ 中的 $x$ 对应的 $y$。只要有一个 $y$ 不在 $A$ 中，由于 $A$ 的大小固定为 $\left\lfloor \frac{N}{2}\right\rfloor$，就必然存在某个在 $A$ 中的 $x$ 与其对应的 $y$ 同时在 $A$ 中，因此答案同样为 $2$；若这些 $y$ 全在 $A$ 中，则所有配对都只取单边，整个 $A$ 也随之确定。

这样一来，查询次数最多为

$$
\left\lfloor \frac{N}{2}\right\rfloor+\min\left(c,\left\lfloor \frac{N}{2}\right\rfloor-c\right)
\le
\left\lfloor \frac{3N}{4}\right\rfloor
$$

其中 $c$ 是较小侧中在 $A$ 里的元素个数。并且在没有找到答案 $2$ 的情况下，可以推出整个集合 $A$。知道 $A$ 后，用背包 DP 求出最少取多少个元素能凑出 $N$，即可得到最终答案；若无法凑出则输出 $-1$。

背包 DP 的时间复杂度为 $O(N^2)$，使用 bitset 优化可以做到 $O\left(\frac{N^2}{w}\right)$，足以通过本题。

---

