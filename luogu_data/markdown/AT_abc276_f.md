# AT_abc276_f [ABC276F] Double Chance

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc276_f

## 题目描述

有 $N$ 张卡片，分别为卡片 $1$、卡片 $2$、$\ldots$、卡片 $N$，每张卡片 $i$（$1\leq i\leq N$）上写有一个整数 $A_i$。

对于 $K=1,2,\ldots,N$，请解决以下问题。

> 有一个袋子，里面装有卡片 $1$、卡片 $2$、$\ldots$、卡片 $K$ 共 $K$ 张卡片。  
> 重复以下操作 $2$ 次，依次记录下来的数为 $x, y$：
>
> > 从袋子中随机取出一张卡片，记录卡片上写的数。之后，将卡片**放回袋子**。
>
> 输出 $\max(x, y)$ 的期望值，对 $998244353$ 取模（见注释）。
> 其中，$\max(x, y)$ 表示 $x$ 和 $y$ 中较大的那个值。

## 输入格式

输入以以下格式从标准输入读入。

> $N$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出 $N$ 行。第 $i$ 行（$1\leq i\leq N$）输出当 $K=i$ 时问题的答案。

## 样例

### 样例输入 #1

```text
3
5 7 5
```

### 样例输出 #1

```text
5
499122183
443664163
```

### 样例输入 #2

```text
7
22 75 26 45 72 81 47
```

### 样例输出 #2

```text
22
249561150
110916092
873463862
279508479
360477194
529680742
```

## 提示

### 注释

可以证明，所求的期望值一定是有限且有理数。并且，在本题的约束下，将其表示为互质的两个整数 $P, Q$ 的分数 $\frac{P}{Q}$ 时，存在唯一的整数 $R$ 满足 $R\times Q\equiv P\pmod{998244353}$ 且 $0\leq R<998244353$。请输出这个 $R$。

### 约束条件

- $1\leq N\leq 2\times 10^5$
- $1\leq A_i\leq 2\times 10^5$
- 输入均为整数

### 样例解释 1

例如，当 $K=2$ 时，答案如下计算。袋子中有卡片 $1$ 和卡片 $2$，分别写有 $A_1=5$ 和 $A_2=7$。
- 第一次取出卡片 $1$，第二次也取出卡片 $1$，则 $x=y=5$，$\max(x, y)=5$。
- 第一次取出卡片 $1$，第二次取出卡片 $2$，则 $x=5$，$y=7$，$\max(x, y)=7$。
- 第一次取出卡片 $2$，第二次取出卡片 $1$，则 $x=7$，$y=5$，$\max(x, y)=7$。
- 第一次取出卡片 $2$，第二次也取出卡片 $2$，则 $x=y=7$，$\max(x, y)=7$。
这些情况发生的概率均等，因此期望值为 $\frac{5+7+7+7}{4}=\frac{13}{2}$。  
由于 $499122183\times 2\equiv 13\pmod{998244353}$，所以输出 $499122183$。

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ABC276F 题解

- 作者：liangbowen（UID 367488）
- 发布时间：2023-05-26 19:44
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/suj65vlv

## 前言

[题目传送门！](https://www.luogu.com.cn/problem/AT_abc261_f)

[更好的阅读体验？](https://www.cnblogs.com/liangbowen/p/17435683.html)

非常好的数据结构优化题。

## 思路

对于第 $x$ 次询问，答案为 $\dfrac{\sum\limits_{i=1}^x\sum\limits_{j=1}^x \max(a_i, a_j)}{x^2}$。分母显然可以用逆元求，所以看上面那一坨。

![](https://cdn.luogu.com.cn/upload/image_hosting/q76bb9bo.png)

看上面这幅图就比较显然了，我们只需要在线维护数据结构，支持：

+ 求出有多少个 $a_j \le a_i$。
+ 求出所有满足 $a_j > a_i$ 的 $\sum a_j$。
+ 加入一个元素 $a_i$。

注意到 $\forall a_i \le 2 \times 10^5$，所以直接上权值树状数组即可，一个维护数量，一个维护总和。

## 代码

```cpp
#include <iostream>
#include <cstdio>
using namespace std;
const int N = 2e5 + 5, mod = 998244353;
int inv(int x, int y = mod - 2)
{
	int ans = 1;
	while (y)
	{
		if (y & 1) ans = 1ll * ans * x % mod;
		x = 1ll * x * x % mod;
		y >>= 1;
	}
	return ans;
}
struct BIT { //权值树状数组 
	int idx[N];
	int lowbit(int x) {return x & -x;}
	void update(int i, int k) {for (; i < N; i += lowbit(i)) (idx[i] += k) %= mod;}
	int query(int i) {int ans = 0; for (; i; i -= lowbit(i)) ans = (ans + idx[i]) % mod; return ans;}
} cnt, sum;
int main()
{
	int n, total = 0, ans = 0;
	scanf("%d", &n);
	for (int i = 1; i <= n; i++)
	{
		int a;
		scanf("%d", &a);
		ans += (2ll * cnt.query(a) + 1) * a % mod;         ans %= mod;
		ans += (2ll *(total - sum.query(a)) % mod + mod) % mod; ans %= mod;
		
		printf("%d\n", 1ll * ans * inv(1ll * i * i % mod) % mod);
		total = (total + a) % mod;
		cnt.update(a, 1), sum.update(a, a);
	}
	return 0;
}
```

希望能帮助到大家！

---

### 题解 2：ABC276F

- 作者：Semorius（UID 271096）
- 发布时间：2022-11-17 21:05
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/bvpkeajj

设 $b_x$ 表示第 $x$ 次操作的期望权值，由题意可得：
$$b_x=x^{-2}\times \sum\limits_{1 \leq i,j \leq x}\max(a_i,a_j)$$

前面的部分可通过求逆元直接获得。设后面那部分为 $c_x$，递推计算 $c_x$ 的值，只需要计算新增添的数 $a_x$ 对 $c_x$ 的影响。对于 $a_1$ 到 $a_{x-1}$ 中所有小于 $a_x$ 的数 $a_i$，$\max(a_i,a_x)=a_x$，否则 $\max(a_i,a_x)=a_i$，于是开两个树状数组维护 $a_1$ 到 $a_{x-1}$ 中小于等于 $a_x$ 的数的个数 $\text{cnt}$，以及 $a_1$ 到 $a_{x-1}$ 中比 $a_x$ 大的数的和 $\text{sum}$。由于选到相同的两个数调换顺序为两种情况，所以：
$$c_x=c_{x-1}+\text{cnt}\times a_x\times2+\text{sum}\times2+a_x$$

注意不要少取模，时间复杂度 $O(n \log n)$

```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
const ll SIZE = 200005;
const ll mod = 998244353;
ll n;
ll a[SIZE];
ll cnt[SIZE];
ll sum[SIZE];

inline ll rd(){
	ll f = 1, x = 0;
	char ch = getchar();
	while(ch < '0' || ch > '9'){
		if(ch == '-') f = -1;
		ch = getchar();
	}
	while(ch >= '0' && ch <= '9'){
		x = (x << 1) + (x << 3) + (ch ^ 48);
		ch = getchar();
	}
	return f*x;
}

ll lowbit(ll x){
	return x & (-x);
}

void addc(ll x, ll val){
	for(ll i = x; i <= 200000; i += lowbit(i)) cnt[i] += val;
}

void adds(ll x, ll val){
	for(ll i = x; i <= 200000; i += lowbit(i)) sum[i] = (sum[i] + val) % mod;
}

int askc(ll x){
	ll jl = 0;
	for(ll i = x; i; i -= lowbit(i)) jl += cnt[i];
	return jl;
}

int asks(ll x){
	ll jl = 0;
	for(ll i = x; i; i -= lowbit(i)) jl = (jl + sum[i]) % mod;
	return jl;
}

ll power(ll x, ll y){
	ll jl = 1;
	while(y){
		if(y&1) jl = (jl * x) % mod;
		x = (x * x) % mod;
		y >>= 1;
	}
	return jl;
}

int main(){
	n = rd();
	for(ll i = 1; i <= n; i++){
		a[i] = rd();
	}
	ll jl = a[1], ss = a[1]; printf("%lld\n", a[1]);
	addc(a[1], 1);
	adds(a[1], a[1]);
	for(ll i = 2; i <= n; i++){
		ll x = askc(a[i]);
		jl = (jl + ((x * a[i] % mod) * 2ll % mod)) % mod;
		x = ((ss - asks(a[i])) % mod + mod) % mod;
		jl = (jl + (x * 2ll % mod)) % mod;
		jl = (jl + a[i]) % mod;
		printf("%lld\n", (jl * power(i*i%mod, mod-2) % mod));
		addc(a[i], 1);
		adds(a[i], a[i]);
		ss = (ss + a[i]) % mod;
	}
	return 0;
}
```

---

### 题解 3：AT_ABC276F 题解

- 作者：whhsteven（UID 118109）
- 发布时间：2022-11-06 11:30
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5d5oae0b

由题目描述和期望的定义知，对于一个固定的 $K$，答案是 $\dfrac{\sum_{i=1}^K\sum_{j=1}^K\max(A_i,A_j)}{K^2}$。

$K = 1$ 时答案显然是 $A_1$。接下来，考虑增量计算答案。

分母的处理是平凡的。考察分子。

当 $K = K_0$ 的结果已计算，现在令 $K = K_0 + 1$，并加入 $A_{K_0 + 1}$ 时，分子增加了以下三个部分：

- 对于所有先前加入的 $A_i \le A_{K_0 + 1}$，$A_{K_0 + 1}$ 都会作为较大值在 $(i, K_0 + 1)$ 和 $(K_0 + 1, i)$ 处各贡献 $1$ 次；

- $A_{K_0 + 1}$ 会在 $(K_0 + 1, K_0 + 1)$ 处贡献 $1$ 次；

- 对于所有先前加入的 $A_i > A_{K_0 + 1}$，$A_i$ 都会作为较大值在 $(i, K_0 + 1)$ 和 $(K_0 + 1, i)$ 处各贡献 $1$ 次。

第一种贡献需要知道先前加入的 $A_i \le A_{K_0 + 1}$ 的 $i$ 的数目，第三种贡献需要知道先前加入的 $A_i > A_{K_0 + 1}$ 的 $A_i$ 的和。任写一种支持维护前后缀权值和的数据结构即可。

&nbsp;

[AT 提交记录](https://atcoder.jp/contests/abc276/submissions/36249590)

---

### 题解 4：题解：AT_abc276_f [ABC276F] Double Chance

- 作者：__Creeper__（UID 1023500）
- 发布时间：2026-04-26 13:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ji717z35

## 思路

根据题意，对于第 $K$ 次询问，答案为：

$$\dfrac{\sum\limits_{i=1}^K\sum\limits_{j=1}^K \max(A_i, A_j)}{K^2}$$

$\frac{1}{K^2}$ 显然可以用费马小定理求逆元，考虑分子计算。

当我们从 $K-1$ 个元素扩展到 $K$ 个元素，加入新元素 $A_i$ 时，新增的 $\max$ 和由三部分组成：

- 前面小于等于 $A_i$ 的数 $y$，取 $\max$ 显然为 $A_i$。
- 前面大于 $A_i$ 的数 $y$，取 $\max$ 显然为 $y$。
- 当前两次都取 $A_i$，取 $\max$ 为 $A_i$。

所有小于 $A_i$ 的数的总贡献为小于 $A_i$ 的个数乘 $A_i$ 再乘 $2$（$A_i$ 可以和小于 $A_i$ 的数顺序调换，所以乘 $2$）。

所有大于 $A_i$ 的数的总贡献为大于 $A_i$ 的数的总和乘 $2$（同理）。

最后再加上 $A_i$，这是两次都取到 $A_i$ 的贡献。

注意到 $1 \le A_i \le 2 \times 10^5$，值域区间求个数和区间和，可以用两个权值树状数组分别维护。

## Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

namespace Creeper{
	const int N = 2e5 + 5, mod = 998244353;
	int n, a[N], ans;
	struct Tree{
		int t[N];
		int lowbit(int x) {return x & (-x);}
		void modify(int x, int y) {while (x < N) {t[x] += y; x += lowbit(x);}}
		int qry(int x) {int res = 0; while (x) {res += t[x]; x -= lowbit(x);} return res;}
	}A, B;
	int qp(int a, int b, int p) {
		int res = 1;
		while (b) {
			if (b & 1) res *= a; res %= p;
			a *= a; a %= p; 
			b >>= 1;
		}
		return res;
	}
	void solve() {
		cin >> n;
		for (int i = 1; i <= n; i++) {
			cin >> a[i];
			ans += (2 * A.qry(a[i]) % mod + 1) * a[i] % mod + ((B.qry(200000) % mod - B.qry(a[i]) % mod) % mod + mod) % mod * 2 % mod;
			ans %= mod;
			cout << ans * qp(i * i % mod, mod - 2, mod) % mod << '\n';
			A.modify(a[i], 1);
			B.modify(a[i], a[i]);
		}
	}
}

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int T = 1;
	// cin >> T;
	while (T--) Creeper::solve();
}
```

---

### 题解 5：题解 [ABC276F] Double Chance

- 作者：Find_Yourself（UID 173864）
- 发布时间：2022-11-21 13:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ixcavs38

很容易想到分类。

我们可以把 $1$ 到 $i-1$ 的球分为两类，一类是权值小于 $val_i$，另一类是权值大于 $val_i$。

对于第一类，$sum$ 加上小于 $val_i$ 的球的个数乘以 $val_i$。

对于第二类，$sum$ 加上所有大于 $val_i$ 的球的权值。

这显然可以用两个树状数组维护。

最后再乘上总方案数的逆元即可。

复杂度 $O(n\log n)$。

### code:

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N = 2e5 + 5, mod = 998244353;
ll n, a[N], c[3][N];
int lbt(int x) {
	return x & (-x);
}
void update(int i, ll k, int id) {
	for (; i <= 2e5; i += lbt(i)) c[id][i] = (c[id][i] + k) % mod;
}
ll getsum(int i, int id) {
	ll res = 0;
	for (; i > 0; i -= lbt(i)) res = (res + c[id][i]) % mod;
	return res;
}
ll ksm(ll x, ll y) { //求逆元
	ll res = 1;
	while (y) {
		if (y & 1) res = res * x % mod;
		y >>= 1;
		x = x * x % mod;
	}
	return res;
}
int main() {
	ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; ++i) cin >> a[i];
	ll sum = 0;
	for (ll i = 1; i <= n; ++i) {
		sum = (sum + getsum(a[i], 0) * a[i] % mod * 2 % mod) % mod; //小于
		sum = (sum + (getsum(2e5, 1) - getsum(a[i], 1) + mod) % mod * 2 % mod) % mod; //大于
		sum = (sum + a[i]) % mod; //选了两次都是自己
		cout << sum * ksm(i * i % mod, mod - 2) % mod << endl;
		update(a[i], 1, 0);
		update(a[i], a[i], 1);
	}
	return 0;
}
```

---

### 题解 6：[ABC276F] Double Chance 题解

- 作者：Y2y7m（UID 377440）
- 发布时间：2022-11-11 17:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/we2zaroj

考场上差一点就切掉了啊啊啊啊啊。

期望即为价值乘以概率，先考虑概率。

总的情况永远是 $n^2$ 的，非常简易，不用考虑，在输出时计算一下逆元即可。对于选择 $i$, $j$($i\neq j$) 两个球的选法只有两种，就是先选 $i$ 还是先选 $j$。当 $i=j$ 时有一种。

现在计算每个球加入袋子对总价值的影响，设在该球加入袋子中权值不大于该球权值的球数为 $c$，权值大于该球权值的球的权值总和为 $s$，该球权值为 $d$，则增加的价值为：

$$c\times d\times2 + 2\times s+d$$

用权值树状数组和 ```vector``` 维护一下即可（其实你两棵树状数组也可以）。

```cpp
#include <bits/stdc++.h>

using namespace std;
#define int long long
const int maxn=2e5+10;
const int mod=998244353;
int n;
int a[maxn];
int q_pow(int a,int b)
{
	int ans=1;
	while(b)
	{
		if(b%2==1)
		{
			ans*=a;
			ans%=mod;
		}
		a*=a;
		a%=mod;
		b/=2;
	}
	return ans;
}
struct node
{
	int t[maxn];
	int lowbit(int x)
	{
		return x&-x;
	}
	void change(int i,int d)
	{
		while(i<=200000)
		{
			t[i]+=d;
			i+=lowbit(i);
		}
	}
	int sum(int i)
	{
		int ans=0;
		while(i)
		{
			ans+=t[i];
			i-=lowbit(i);
		}
		return ans;
	}	
}t1,t2;

vector<int> vec;
signed main()
{
	ios::sync_with_stdio(false);
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>a[i];
	int ans=0;
	for(int i=1;i<=n;i++)
	{
		int cnt=t2.sum(a[i]);
		if(cnt<0) cnt=0;
		int t=(t1.sum(2e5)-t1.sum(a[i]))*2;
		ans+=t;
		ans+=a[i];
		ans+=cnt*a[i]*2;
		t1.change(a[i],a[i]);
		t2.change(a[i],1);
		ans%=mod;
		cout<<ans*q_pow(i*i%mod,mod-2)%mod<<endl;
	}
	return 0;
}

```

---

### 题解 7：题解：AT_abc276_f [ABC276F] Double Chance

- 作者：FindFar（UID 1042481）
- 发布时间：2026-09-24 08:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3zvyfpx9

比较容易发现的是，你最后要求的答案是

$$
\frac{\sum_{i=1}^{x}\sum_{j=1}^{x}\max(a_i,a_j)}{x^2}
$$

我们对于 $x^2$ 直接用逆元求即可，而上面的 $\sum_{i=1}^{x}\sum_{j=1}^{x}\max(a_i,a_j)$ 只能使用数据结构去求。

我们考虑将当前的 $n$ 个数字划分成两个部分

1. 小于等于当前的 $a_i$ 的数字。我们令他们的数量为 $num$，那么他们的贡献就是 $num \times a_i \times 2$。
2. 大于当前的 $a_i$ 的数字。我们令他们的和为 $sum$，那么他们的贡献就是 $sum$。

这其实就比较显然了，我们需要两个可以维护 $sum$ 和 $num$ 的结构，两个权值树状数组即可。

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define lowbit(x) (x&-x)

using namespace std;

const int N=2e5+5;
const int mod=998244353;
int n,a[N],sum=0,ans=0;

int qpow(int x,int p){
	int ans=1;
	while(p){
		if(p&1){
			ans=ans*x%mod;
		}
		x=x*x%mod;
		p>>=1;
	}
	return ans;
}
int cn[N],su[N];
void add(int (&tr)[N],int x,int p){
	for(int i=x;i<N;i+=lowbit(i)){
		tr[i]=(p+tr[i])%mod;
	}
}
int query(int (&tr)[N],int x){
	int ans=0;
	for(int i=x;i>0;i-=lowbit(i)){
		ans=(ans+tr[i])%mod;
	}
	return ans;
}
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		ans=(ans+(2*query(cn,a[i])+1)*a[i]%mod)%mod;
		ans=(ans+(2*(sum-query(su,a[i])))%mod+mod)%mod;
		sum=(sum+a[i])%mod;
		cout<<ans*qpow(i*i%mod,mod-2)%mod<<"\n";
		add(cn,a[i],1);add(su,a[i],a[i]);
	}
	
	return 0;
}
```
:::

---

### 题解 8：题解：AT_abc276_f [ABC276F] Double Chance

- 作者：KMYC（UID 1428495）
- 发布时间：2025-10-20 22:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7d2dqh2v

首先只有一个数时，答案是它本身。当有 $n$ 个数时，最后的期望值肯定等于所有最大值之和除以 $n^2$。

考虑新的数 $x$ 进来会对答案产生什么影响。当两张牌上是 $x$ 和 $y$，若 $x \le y$，则产生 $y$ 的贡献，若 $x>y$，则产生 $x$ 的贡献，可以用两个树状数组分别维护之前有几个数比 $x$ 小，之前大于 $x$ 的数之和。

然后算个逆元就结束了。

记得经常取模。

```c++
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353;
const int N=2e5+10;
int qpow(int base,int index){
	int ret=1ll;
	while(index){
		if(index&1ll) ret*=base,ret%=mod;
		base*=base,base%=mod,index/=2ll;
	}
	return ret;
}
int n,p1[N],p2[N],sum,cnt;
int lowbit(int x){ return x&-x; }
void add(int i,int x){
	for(;i<=200000;i+=lowbit(i)) p1[i]++,p2[i]+=x,p2[i]%=mod;
}
int query1(int i){
	int res=0;
	for(;i;i-=lowbit(i)) res+=p1[i],res%=mod;
	return res;
}
int query2(int i){
	int res=0;
	for(;i;i-=lowbit(i)) res+=p2[i],res%=mod;
	return res;
}
signed main(){
	cin>>n;
	for(int i=1,a;i<=n;i++){
		cin>>a;
		sum+=a,sum%=mod;
		add(a,a);
		cnt+=(a*query1(a)%mod)*2ll%mod; 	 cnt%=mod;
		cnt+=((sum-query2(a)+mod)%mod*2ll+mod)%mod; cnt%=mod;
		cnt-=a;
		cnt=(cnt%mod+mod)%mod;
		cout<<(cnt*qpow(i*i%mod,mod-2)+mod)%mod<<endl;
	}
	return 0;
}
```

---

### 题解 9：题解：AT_abc276_f [ABC276F] Double Chance

- 作者：lx2009（UID 1569314）
- 发布时间：2025-10-16 14:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e699r5v7

这道题我感觉板的，不需要什么思维。

你考虑 $k=i$ 时先后取有 $k^2$ 种方案，把每一种方案的结果累加就可以了，那难道要 $O(n^2)$ 扫一遍吗，我们只需要知道比它小又或相等的数有多少个，然后快速求和比它大的数就可以了，理论上这道题要用平衡树写，但是观察到 $A_i$ 最多是 $2 \times 10^5$，直接在 $[1,2 \times 10^5]$ 上建立线段树就可以了，维护两颗线段树，一个维护区间 $1$ 的个数，一个维护区间和就做完了。

同时这道题还浅浅考了一下有理数取模，用费马小定理快速幂就可以了。

**Code:**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define maxn 200001
#define mod 998244353
int a[maxn],n;
int sum[4*maxn];
int num[4*maxn];
int M=0;
int qpow(int x,int t){
	int res=1;
	while(t){
		if(t&1)res*=x,res%=mod;
		x*=x; x%=mod; t>>=1;
	}
	return res;
}
void pushup(int p,int l,int r){
	sum[p]=sum[p<<1]+sum[p<<1|1];
	num[p]=num[p<<1]+num[p<<1|1];
	return;
}
void build(int l,int r,int p){
	if(l==r){
		sum[p]=0;
		num[p]=0;
		return;
	}
	int mid=(l+r)>>1;
	build(l,mid,p<<1);
	build(mid+1,r,p<<1|1);
	pushup(p,l,r);
	return;
}
void update1(int l,int r,int s,int c,int p){
	if(r<s||l>s)return;
	if(l==r&&l==s){
		sum[p]+=c;
		return;
	}
	int mid=(l+r)>>1;
	if(mid>=s)update1(l,mid,s,c,p<<1);
	if(mid<s)update1(mid+1,r,s,c,p<<1|1);
	pushup(p,l,r);
}
int query1(int l,int r,int s,int t,int p){
	if(l>t||r<s)return 0;
	if(l>=s&&r<=t){
		return sum[p];
	}
	int mid=(l+r)>>1;
	int res=0;
	if(mid>=s)res+=query1(l,mid,s,t,p<<1);
	if(mid<t)res+=query1(mid+1,r,s,t,p<<1|1);
	return res;
}
void update2(int l,int r,int s,int c,int p){
	if(r<s||l>s)return;
	if(l==r&&l==s){
		num[p]+=c;
		return;
	}
	int mid=(l+r)>>1;
	if(mid>=s)update2(l,mid,s,c,p<<1);
	if(mid<s)update2(mid+1,r,s,c,p<<1|1);
	pushup(p,l,r);
}
int query2(int l,int r,int s,int t,int p){
	if(l>t||r<s)return 0;
	if(l>=s&&r<=t){
		return num[p];
	}
	int mid=(l+r)>>1;
	int res=0;
	if(mid>=s)res+=query2(l,mid,s,t,p<<1);
	if(mid<t)res+=query2(mid+1,r,s,t,p<<1|1);
	return res;
}
int p(int a,int b){
	a%=mod; b%=mod;
	return (qpow(a,mod-2)*b)%mod;
}
signed main(){
	scanf("%lld",&n);
	for(int i=1;i<=n;i++)scanf("%lld",&a[i]),M=max(M,a[i]);
	build(1,M,1);	
	int res=0;
	for(int i=1;i<=n;i++){
		int tot=query2(1,M,1,a[i],1);
		res+=tot*a[i]*2; res%=mod;
		res+=query1(1,M,a[i]+1,M,1)*2;  res%=mod;
		res+=a[i]; res%=mod; 
		update1(1,M,a[i],a[i],1);
		update2(1,M,a[i],1,1);
		printf("%lld\n",p(i*i,res));
	}
	return 0;
}
```

---

### 题解 10：AT_abc276_f [ABC276F] Double Chance 题解

- 作者：JiaY19（UID 320933）
- 发布时间：2022-11-11 11:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h1470s8a

### 思路

由于题目中需要我们求的东西是最大值。

可以发现，如果一个数比当前的加入的数小，那么贡献即为当前加入的一个数。

如果一个数比当前的加入的数大，那么贡献即为更大的那个数。

所以相当与我们需要很快的计算出比一个数小的数的个数与比一个数大的数的和。

很容易想到使用权值线段树，来对这个东西进行维护。

具体来说，每个节点存储权值和与个数和两个东西。

查询时就可以直接在线段树上查询即可。

### Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
 
const int N = 200010;
const int M = 200000;
const int mod = 998244353;
 
int n, m, ans;
 
struct Tree
{
    int val , num;
} t[N * 4];
 
inline int read()
{
    int asd = 0 , qwe = 1; char zxc;
    while(!isdigit(zxc = getchar())) if(zxc == '-') qwe = -1;
    while(isdigit(zxc)) asd = asd * 10 + zxc - '0' , zxc = getchar();
    return asd * qwe;
}
 
inline void push_up(int p)
{
    t[p].val = t[p * 2].val + t[p * 2 + 1].val;
    t[p].num = t[p * 2].num + t[p * 2 + 1].num;
    t[p].val %= mod, t[p].num %= mod;
}
 
inline void update(int p , int l , int r , int k)
{
    if(l == r)
        return t[p].val += k, t[p].num++, t[p].val %= mod, t[p].num %= mod, void();
    int mid = (l + r) / 2;
    if(mid >= k) update(p * 2, l, mid, k);
    else update(p * 2 + 1, mid + 1, r, k);
    push_up(p);
}
 
inline int ask1(int p, int l, int r, int ls, int rs)
{
    if(ls <= l && r <= rs)
        return t[p].val;
    int mid = (l + r) / 2 , ans = 0;
    if(ls <= mid)
        ans += ask1(p * 2, l, mid, ls, rs);
    if(rs > mid)
        ans += ask1(p * 2 + 1, mid + 1, r, ls, rs);
    return ans % mod;
}
 
inline int ask2(int p, int l, int r, int ls, int rs)
{
    if (ls <= l && r <= rs)
        return t[p].num;
    int mid = (l + r) / 2, ans = 0;
    if (ls <= mid)
        ans += ask2(p * 2, l, mid, ls, rs);
    if (rs > mid)
        ans += ask2(p * 2 + 1, mid + 1, r, ls, rs);
    return ans % mod;
}
 
inline int power(int x , int y)
{
    int res = 1;
    while(y)
    {
        if(y & 1)
            res = res * x % mod;
        x = x * x % mod, y /= 2;
    }
    return res;
}
 
signed main()
{
    n = read();
    for (int i = 1; i <= n;i++)
    {
        int x = read();
        ans += 2 * x * ask2(1, 1, M, 1, x);
        ans += 2 * ask1(1, 1, M, x + 1, M);
        ans += x, update(1, 1, M, x), ans %= mod;
        printf("%lld\n", ans * power(i * i % mod, mod - 2) % mod);
    }
    return 0;
}
```

---

