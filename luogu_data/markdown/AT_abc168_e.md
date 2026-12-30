# AT_abc168_e [ABC168E] ∙ (Bullet)

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc168_e

## 题目描述

有 $N$ 条沙丁鱼被钓上来了。第 $i$ 条沙丁鱼的美味度为 $A_i$，香气度为 $B_i$。

现在要从中选择至少 $1$ 条沙丁鱼放入同一个冷藏箱，但不能同时选择两条互相不和的沙丁鱼。

当且仅当第 $i$ 条和第 $j$ 条沙丁鱼满足 $A_i \cdot A_j + B_i \cdot B_j = 0$ 且 $i \neq j$ 时，这两条沙丁鱼互相不和。

请问有多少种选择沙丁鱼的方法？由于答案可能非常大，请输出对 $1000000007$ 取模的结果。

## 输入格式

输入以如下格式从标准输入给出。

> $N$  
> $A_1$ $B_1$  
> $A_2$ $B_2$  
> $\vdots$  
> $A_N$ $B_N$

## 输出格式

输出对 $1000000007$ 取模的答案。

## 样例

### 样例输入 #1

```text
3
1 2
-1 1
2 -1
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
10
3 2
3 2
-1 1
2 -1
-3 -9
-8 12
7 7
8 1
8 2
8 4
```

### 样例输出 #2

```text
479
```

## 提示

### 限制条件

- 输入均为整数。
- $1 \leq N \leq 2 \times 10^5$
- $-10^{18} \leq A_i, B_i \leq 10^{18}$

### 样例解释 1

满足条件的选法共有 $5$ 种：
- 只选第 $1$ 条
- 选第 $1$ 条和第 $2$ 条
- 只选第 $2$ 条
- 选第 $2$ 条和第 $3$ 条
- 只选第 $3$ 条

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_abc168_e [ABC168E] ∙ (Bullet)

- 作者：wendywan（UID 1357680）
- 发布时间：2025-10-04 12:48
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/9oty6jah

# 题解：AT_abc168_e [ABC168E] ∙ (Bullet)

[luogu link ->](https://www.luogu.com.cn/problem/AT_abc168_e)

[at link ->](https://atcoder.jp/contests/abc168/tasks/abc168_e)

知识点：（组合）数学。

*这篇题解会讲的比较细致清楚，如果闲啰嗦请移步楼上巨佬的文章。*

---

# $\textup{Description}$

有 $n$ 条鱼，每条有 $A$ 和 $B$ 两个值。

问：有多少种方案使得放在一起的鱼中没有任意两条鱼 $i$ 和 $j$ 会使得 $
A_i \cdot A_j + B_i \cdot B_j = 0
$。

---

# $\textup{Solution}$

**首先**，看见奇怪的乘积柿子可以试图移项进行一些操作。

我们将原式变为，并称这个为每条鱼的价值：

$$
\frac{A_i}{B_i} = -\frac{B_j}{A_j}
$$

这说明什么？

当一条鱼的 $A$ 值和 $B$ 值相除得到的价值与另一条鱼的价值取反再取倒数相等，它们就不能被放在一起。

**接下来**，我们考虑如何统计答案。

我们先不考虑非法情况，那么总情况数就是 $2^n$ 对吧。

为什么呢？

因为每种鱼都有选和不选两种情况。那如果将这个想法放在非法和合法混在一起的方案中呢？

那原来相乘的一坨鱼，就不能放在一起乘了，得分开然后相加。

那这样实现就非常容易了。

注意，有可能会有多条鱼约分后价值相同，为了方便于是就一起统计。

:::info[举个栗子]{open}
没有~~懒得~~看懂上面那一大段文字可以直接看这里。

我们设有两种鱼 $x$ 和 $y$ 分别有 $c$ 和 $d$ 条，且这两条鱼的价值（定义如上）正好就是相反数取倒数的非法关系。

那么显然当前贡献就是：
$$
2^c \times ans_{lst} + 2^d \times ans_{lst} = (2^c+2^d) \times ans_{lst}
$$

吗？

其实还要减一，因为两边都是空集的情况被计算两次。

最终式子是这样的：
$$
(2^c+2^d - 1) \times ans_{lst}
$$

还没看懂那就看代码~~没救了~~吧。
:::

**最后**，讲一下实现。

开一个 $map$ 存每条鱼的价值，记得存最简分数形式，并且自己定好负号等细节应该在哪里标记。

注意要特判一下 $x$ 和 $y$ 全为 $0$ 的情况，且最后要减掉全空的情况。

然后就维护一个 $ans$ 不停累乘就可以了。

---

# $\textup{Code}$
[AC 记录](https://atcoder.jp/contests/abc168/submissions/69942192)。

代码有注释，请放心食用。

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN = 2e5 + 5;
const int MOD = 1000000007;
int N, ans = 1, cnt;
int pow2[MAXN];
struct node{
    int x, y;
    bool operator < ( const node & b ) const {
		return x == b.x ? y < b.y : x < b.x;
	}
}fi[MAXN];

map<node, int> mp;

node pre( int x, int y ){
    int k = __gcd( abs( x ), abs( y ) ) == 0 ? 1 : __gcd( abs( x ), abs( y ) );
    x /= k, y /= k;//化成最简分数
    if( y < 0 || ( x < 0 && y == 0 ) )
        x = -x, y = -y;//统一价值正负号位置
    return { x, y };
}
signed main(){
    pow2[0] = 1;
    for( int i = 1; i < MAXN; i ++ )
        pow2[i] = pow2[i - 1] * 2 % MOD;
    //预处理2的幂：这个真的是必要的，如果直接用位运算会炸掉的！
    cin >> N;
    for( int i = 1; i <= N; i ++ ){
        cin >> fi[i].x >> fi[i].y;
        if( fi[i].x == 0 && fi[i].y == 0 ){
            cnt ++;//统计为0情况
            continue;
        }
        fi[i] = pre( fi[i].x, fi[i].y );
        mp[fi[i]] ++;//加入map
    }
    for( int i = 1; i <= N; i ++ ){//逐种同价值的鱼进行统计答案
        int x = fi[i].x, y = fi[i].y;
        ans = ( ans * ( ( pow2[mp[{ x, y }] + mp[{ -x, -y }]] + pow2[mp[{ y, -x }] + mp[{ -y, x }]] - 1 ) % MOD ) ) % MOD;//统计答案记得减一!
        mp[{ x, y }] = mp[{ -x, -y }] = 0;
        mp[{ y, -x }] = mp[{ -y, x }] = 0;
        //将已经加过的部分去除
    }
    cout << ( ( ans + cnt ) % MOD + MOD - 1 ) % MOD;
    return 0;
}
```
---

# 放在最后

如果您有什么看不懂、~~我太弱了所以~~讲错了的地方，请您在评论区指出，我会一定解答并且修改本题解。

如果您觉得写的还不错，那可以留个赞吗?

QWQ。

感谢阅读。

---

### 题解 2：题解：AT_abc168_e [ABC168E] ∙ (Bullet)

- 作者：hyxgg（UID 1046894）
- 发布时间：2024-11-14 20:59
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/l4rg0m0e

[题目](https://www.luogu.com.cn/problem/AT_abc168_e)

## 思路
$A_iA_j+B_iB_j=0$ 化简得 $\frac{A_i}{B_i}=-\frac{B_j}{A_j}$。

那么我们将所有的 $\frac{A_i}{B_i}$ 化成最简分数，开个 `map` 存个数，$\frac{A_i}{B_i}$ 的个数为 $mp_{A_i,B_i}$。

为保证统一，如果 $\frac{A_i}{B_i}$ 为负，则让 $A_i$ 为负，$B_i$ 为正（反之亦可）。

那么对于每个 $\frac{A_i}{B_i}=-\frac{B_j}{A_j}$，其总方案数就是 $2^{mp_{A_i,B_i}}+2^{mp_{-B_i,A_i}}$。

答案则为所有上面的东西的乘积，最后减去 $1$（不能全不选）。

## 特判
对于 $A_i$，$B_i$ 均为 $0$ 的情况，则他不能和其他另外任何一只鱼一起，答案最后加上其个数即可。

对于 $A_i$，$B_i$ 中有且仅有一个为 $0$ 的情况，我们直接将 $A_i$ 和 $B_i$ 为零的情况分别塞进 $mp_{0,1}$ 或 $mp_{1,0}$ 里，然后和上面一起处理就行了。

## 代码
代码如下，有问题评论区见。
```
#include<iostream>
#include<cstdio>
#include<algorithm>
#include<map>
#define ll long long
using namespace std;
const ll mod=1000000007;
ll gcd(ll a,ll b){
	while(b!=0){
		ll t=b;
		b=a%b;
		a=t;
	}
	return a;
}
map<pair<ll,ll>,ll>mp;
ll n,a[200005],b[200005];
int main(){
	scanf("%lld",&n);
	for(ll i=1;i<=n;i++){
		scanf("%lld%lld",&a[i],&b[i]);
		ll dg=gcd(a[i],b[i]);
		if(a[i]==0||b[i]==0){
			if(a[i]==0&&b[i]==0){
				mp[{0,0}]++;
				continue;
			}
			else if(a[i]==0){
				mp[{0,1}]++;
			}
			else mp[{1,0}]++;
			continue;
		}
		if(dg!=0)a[i]/=dg,b[i]/=dg;
		if(b[i]<0)b[i]=-b[i],a[i]=-a[i];
		mp[{a[i],b[i]}]++;
	}
	
	ll ans=1;
	
	for(ll i=1;i<=n;i++){
		ll da=0,tt=1,ds=mp[{a[i],b[i]}];
		if(a[i]==0||b[i]==0)continue;
		if(ds){
			for(ll i=1;i<=ds;i++)tt*=2,tt%=mod;
			mp[{a[i],b[i]}]=0;
		}
		da+=tt;
		da%=mod;
		ll nb=a[i],na=-b[i];
		if(nb<0)na=-na,nb=-nb;
		ds=mp[{na,nb}],tt=1;
		if(ds){
			for(ll i=1;i<=ds;i++)tt*=2,tt%=mod;
			mp[{na,nb}]=0;
		}
		if(da)da--;
		
		da+=tt;
		ans*=da%mod;
		ans%=mod;
	}
	
	ll da=1;
	for(ll i=1;i<=mp[{1,0}];i++){
		da*=2;
		da%=mod;
	}
	da--;
	ll dda=da;
	da=1;
	for(ll i=1;i<=mp[{0,1}];i++){
		da*=2;
		da%=mod;
	}
	ans*=(da%mod+dda%mod)%mod;
	ans%=mod;
	ans+=mp[{0,0}];
	ans%=mod;
	ans--;
	ans+=mod;
	ans%=mod;
	printf("%lld",ans); 
	return 0;
}
```

---

### 题解 3：题解：AT_abc168_e [ABC168E] ∙ (Bullet)

- 作者：Lijunzhuo（UID 734720）
- 发布时间：2025-08-05 01:57
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qjgktr0b

我们把式子变形：
$$\dfrac{A_i}{B_i}=-\dfrac{B_j}{A_j}$$
然后我们分类讨论：  
若 $A_i$ 与 $B_i$ 都为 $0$，那么要么选择其中的一个，要么不选，所以这一类方案数为 $A_i$ 于 $B_i$ 都为 $0$ 的沙丁鱼的条数；  
否则，对于每一对互相不合的组 $\dfrac{A_i}{B_i}$ 和 $-\dfrac{B_j}{A_j}$，假设这两组分别有 $x$ 和 $y$ 条沙丁鱼，从这两组中选择沙丁鱼的方案数为 $2^x+2^y-1$，将所有组的选择方案数相乘，然后减去全都不选的方案数 $1$。  
所以，答案就是这两种情况的方案数之和。  
代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200005,MOD=1000000007;
struct node
{
	int x,y;
	bool operator<(const node&b)const
	{
		return x==b.x?y<b.y:x<b.x;
	}
};
int gcd(int a,int b)
{
	return b?gcd(b,a%b):a;
}
int n,X[N],Y[N],sum,pw[N],ans=1;
map<node,int>M;
signed main()
{
	scanf("%lld",&n);
	pw[0]=1;
	for(int i=1;i<=n;i++)
		pw[i]=pw[i-1]*2%MOD;
	for(int i=1;i<=n;i++)
	{
		scanf("%lld%lld",&X[i],&Y[i]);
		if(X[i]==0&&Y[i]==0)
		{
			++sum;
			continue;
		}
		int xygcd=gcd(X[i],Y[i]);
		X[i]/=xygcd,Y[i]/=xygcd;
		M[{X[i],Y[i]}]++;
	}
	for(int i=1;i<=n;i++)
	{
		if(X[i]==0&&Y[i]==0)
			continue;
		int x=X[i],y=Y[i];
		ans=ans*(pw[M[{x,y}]+M[{-x,-y}]]+pw[M[{y,-x}]+M[{-y,x}]]-1)%MOD;
		M[{x,y}]=0,M[{y,-x}]=0,M[{-x,-y}]=0,M[{-y,x}]=0;
	}
	printf("%lld\n",(ans+sum-1+MOD)%MOD);
	return 0;
}
```
[提交记录](https://atcoder.jp/contests/abc168/submissions/68222466)。

---

### 题解 4：题解：AT_abc168_e [ABC168E] ∙ (Bullet)

- 作者：chenlc（UID 1610733）
- 发布时间：2026-06-16 16:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2nb4cuce

## 思路
不难发现，若两条鱼 $i$，$j$ 互相不和，且 $x_i,y_i,x_j,y_j \ne 0$，则：
$$\frac{x_i}{y_i} = -\frac{y_j}{x_j}$$

假设一分数为 $\frac{A}{B}$ 的鱼有 $cnt1$ 个，与之互相不和的（也就是分数为 $-\frac{B}{A}$）的有 $cnt2$ 条，那么这一组选择的情况如下：
- 选分数为 $\frac{A}{B}$ 的鱼共有 $2^{cnt1} - 1$ 种；
- 选分数为 $-\frac{B}{A}$ 的鱼共有 $2^{cnt2} - 1$ 种；
- 不选有一种。

根据乘法原理，将所有的方案数相乘，最后将方案数减去一条鱼也不选的情况即可。

这就完了？我们发现无法通过所有数据。这是因为含有 $0$ 要特殊处理：
- 若 $x_i$，$y_i$ 中**有一个零**，则 $x_i$ 为 $0$ 的与 $y_i$ 为 $0$ 的互相不和；
- 若 $x_i$，$y_i$ **均为零**，则这一条鱼与任何鱼都互相不和，最后单独加上即可。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
const long long mod = 1e9 + 7;
long long n;
long long all_zero;
long long x_zero, y_zero;
long long ans = 1;
long long x[200005], y[200005];
long long pow2[200005];
map<pair<long long, long long>, int> mp;
map<pair<long long, long long>, bool> vis;
int main(){
	pow2[0] = 1;
	for(long long i = 1; i <= 2e5; i++){
		pow2[i] = pow2[i - 1] * 2 % mod;
	}
	
	scanf("%lld", &n);
	for(long long i = 1; i <= n; i++){
		scanf("%lld%lld", &x[i], &y[i]);
		
		if(x[i] == 0 && y[i] == 0){
			all_zero++;
			continue;
		}
		if(x[i] == 0){
			x_zero++;
			continue;
		}
		if(y[i] == 0){
			y_zero++;
			continue;
		}
		
		long long nx = x[i] / __gcd(x[i], y[i]), ny = y[i] / __gcd(x[i], y[i]);
		mp[make_pair(nx, ny)]++;
	}
	for(long long i = 1; i <= n; i++){
		if(x[i] == 0 || y[i] == 0){
			continue;
		}
		
		long long nx = x[i] / __gcd(x[i], y[i]), ny = y[i] / __gcd(x[i], y[i]);
		
		if(vis[make_pair(nx, ny)] == true || vis[make_pair(-nx, -ny)] == true || vis[make_pair(-ny, nx)] == true || vis[make_pair(ny, -nx)] == true){
			continue;
		}
		
		vis[make_pair(nx, ny)] = true;
		vis[make_pair(-nx, -ny)] = true;
		vis[make_pair(-ny, nx)] = true;
		vis[make_pair(ny, -nx)] = true;
		
		long long cnta = mp[make_pair(nx, ny)] + mp[make_pair(-nx, -ny)];
		long long cntb = mp[make_pair(-ny, nx)] + mp[make_pair(ny, -nx)];
		
		ans *= (pow2[cnta] - 1 + pow2[cntb] - 1 + 1);
		ans = (ans + mod) % mod;
		// printf("%lld %lld %lld\n", i, cnta, cntb);
	}
	ans *= (pow2[x_zero] - 1 + pow2[y_zero] - 1 + 1);
	ans += all_zero;
	ans--; // 减去全零的情况
	
	ans = (ans + mod) % mod;
	printf("%lld", ans);
}
```

---

### 题解 5：题解：AT_abc168_e [ABC168E] ∙ (Bullet)

- 作者：chrispang（UID 786127）
- 发布时间：2026-01-31 22:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/my0v610a

## 题目大意

给定 $n$ 枚蒟蒻果冻，每一枚蒟蒻果冻都有两个属性：蒟值与蒻值，为方便描述，下称 $x_i$ 与 $y_i$。

你需要从中选出一些蒟蒻果冻来吃，但是不能存在两只蒟蒻果冻 $i$ 和 $j$ 满足：$x_i\times x_j+y_i\times y_j=0(i\ne j)$，同时你还要注意不能不选蒟蒻果冻，求问有多少种方案数。

## 题目分析

首先先观察题目要求的柿子：$x_i\times x_j+y_i\times y_j=0(i\ne j)$，凭什么一个多项式里的两个整式中每个整式都包含了两个未知数，我们要想办法使得这个多项式中的整式只包含一个未知数。当然也难不倒我们，变：

$$
\frac{x_i}{x_j}=-\frac{y_j}{x_j}(i\ne j)
$$

也就是说，我们选择的蒟蒻果冻中，不能存在一个蒟蒻果冻的**属性比值**等于另一个蒟蒻果冻的**属性比值**的倒数的相反数，其中属性比值指 $\frac{x}{y}$。

那太好了，我们只要找到满足上述条件对应的两**堆**蒟蒻果冻，然后将它们分别处理就好了。

为什么是两堆呢？因为可能存在属性比值相同的蒟蒻果冻（注意这里属性比值相同并不代表 $x,y$ 值相同）。

::::info[举个栗子]

唉我们不吃蒟蒻果冻了，吃栗子：

假设我们当前统计出来的方案数为 $p$，有两种蒟蒻果冻分别有 $a$ 堆与 $b$ 堆，且这两种蒟蒻果冻刚好不能出现在同一方案中，那么它们的贡献就是：

$$
2^a\times p+2^b\times p-1=(2^a+2^b)\times p-1
$$

为什么要 $-1$ 呢？因为可能存在两堆蒟蒻果冻都不选的情况，但你算了两次，所以要减去一次。

::::

你说怎么维护堆数，用 `map`（别告诉我你不会）。

## 代码实现

代码是**模仿**[这篇题解](https://www.luogu.com.cn/article/9oty6jah)的，因此你可以去那篇题解再看一遍思路（绝对比我好）。

::::success[代码]
```cpp line-numbers
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 2e5 + 10;
const int mod = 1e9 + 7;

int n, ans = 1, cnt;
int pow2[N];

struct node {
	int x, y;
	bool operator < ( const node & b ) const {
		return x == b.x ? y < b.y : x < b.x;
	}
} p[N];

node pre(int x, int y) {
    int k = __gcd(abs(x), abs(y)) == 0 ? 1 : __gcd(abs(x), abs(y));
    x /= k, y /= k; // 使得属性比值相同 
    if (y < 0 || (x < 0 && y == 0))
        x = -x, y = -y; // 统一价值正负号位置
    return { x, y };
}

map<node, int> mp;

signed main() {
	pow2[0] = 1;
	for (int i = 1; i < N; i++)
		pow2[i] = pow2[i - 1] * 2 % mod;
	
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> p[i].x >> p[i].y;
		if (p[i].x == 0 && p[i].y == 0) {
			cnt++;
			continue;
		}
		p[i] = pre(p[i].x, p[i].y);
		mp[p[i]]++;
	}
	
	for (int i = 1; i <= n; i++) {
		int x = p[i].x, y = p[i].y;
		ans = (ans * ((pow2[mp[{x, y}] + mp[{-x, -y}]] + pow2[mp[{y, -x}] + mp[{-y, x}]] - 1) % mod)) % mod;
		mp[{x, y}] = mp[{-x, -y}] = mp[{y, -x}] = mp[{-y, x}] = 0;
	}
	
	cout << ((ans + cnt) % mod + mod - 1) % mod << endl;
	
	return 0;
} 
```
::::

---

### 题解 6：AT_abc168_e [ABC168E] ∙ (Bullet) 题解

- 作者：Super_Cube（UID 481893）
- 发布时间：2024-11-28 16:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xhf9d449

# Solution

对限制进行变形得到 $\dfrac{A_i}{B_i}=-\dfrac{B_j}{A_j}$，因为限制间互不影响，考虑把每一种分数拿出来单独计算。

设分数 $\dfrac{A_i}{B_i}=c$ 有 $x$ 个，$-\dfrac{1}{c}$ 有 $y$ 个，那单看这一种分类方案为 $2^x+2^y-1$（去掉空集），最终答案即用乘法原理把这些组内相互限制的方案乘起来。因为可能同时存在 $c$ 与 $-\dfrac{1}{c}$，就会算重，要注意一下（比如打标记）。

别忘了至少选出一条鱼的限制！所以还要减去不选鱼的方案。

除法统计分数的个数好像会炸精度，所以用 `std::map<std::pair<long,long>,int>` 进行统计就好了。

不过 $\dfrac{-a}{b}=\dfrac{a}{-b}$，要记得钦定分子或分母非负进行统计，还有当分母为 $0$ 时的特殊情况。

最重要的是 $\dfrac{0}{0}$，它们不能与任何其它鱼放一起，要单独计算。

# Code

```cpp
#include<bits/stdc++.h>
typedef long long ll;
const int mod=1e9+7;
int base[200005];
std::map<std::pair<ll,ll>,int>mp;
int n,ans,c0;
int main(){
	scanf("%d",&n);
	base[0]=1;
	for(int i=1;i<=n;++i){
		if((base[i]=base[i-1]<<1)>=mod)base[i]-=mod;
		static ll x,y,d;
		scanf("%lld%lld",&x,&y);
		if(!x&&!y){
			++c0;
			continue;
		}
		d=std::__gcd(x,y);
		x/=d;y/=d;
		if(y<0)x=-x,y=-y;
		if(!y&&x<0)x=-x;
		++mp[std::pair<ll,ll>(x,y)];
	}
	ans=1;
	for(const auto&i:mp){
		static int res;res=base[i.second];
		static ll x,y;
		x=-i.first.second;y=i.first.first;
		if(y<0)x=-x,y=-y;
		if(!y&&x<0)x=-x;
		if(mp.count(std::pair<ll,ll>(x,y))){
			if((res+=base[mp[std::pair<ll,ll>(x,y)]]-1)>=mod)res-=mod;
			mp.erase(std::pair<ll,ll>(x,y));
		}
		ans=1ll*ans*res%mod;
	}
	if((ans+=c0-1)>=mod)ans-=mod;
	if(ans<0)ans+=mod;
	printf("%d",ans);
	return 0;
}
```

---

### 题解 7：洛谷 AT_abc168_e 题解

- 作者：buowen123（UID 752017）
- 发布时间：2023-12-28 22:15
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/azzw3217

## 题目大意：

- 给定 $n$ 个二元组 $(a_i,b_i)$。
- 要求至少选一组数，并且对于任意两组 $(a_i,b_i)$ 和 $(a_j,b_j)$ 都不会有 $a_ia_j+b_ib_j=0$。
- 求选法数量对 $10^9+7$ 取模的值。

## 题目解决：

我们考虑对式子变形得到 $\dfrac {a_i} {b_i}=-\dfrac{b_j}{a_j}$，因此我们开一个 map，统计 $\dfrac{a_i}{b_i}$ 出现的次数。（map 里开一个 pair，存储分数**约分后**的分子和分母，然后强制其中一个非负，不能用 double，会掉精）

那么对于两个的分数 $a,b$，满足 $a=-\dfrac {1}{b}$，假设 $a$ 出现了 $x$ 次，$b$ 出现了 $y$ 次，那么对于这两组二元组而言，方案数为 $2^x+2^y-1$ 种。

为什么是这个数呢？因为每一个 $a$ 都可选可不选，有 $2^x$ 种，$b$ 也是，两个数加起来（注意不是乘起来）。但是所有二元组都不选这一种情况在 $a$，$b$ 都算过了一遍，所以减去 $1$。

而如果 $a$ 对应的 $b$ 没有出现，假设 $a$ 出现了 $x$ 次，方案数就是 $2^x$。

我们利用乘法原理求出答案，最后的答案需要减去一条都不选这一种非法情况即可。

~~然后你也许会发现你怎么调也 AC 不了。~~

原因是，如果题目输入出现 $(0,0)$，那么带入我们最开始的算式，会得到 $0\times a_j+0\times b_j=0$ 恒成立，所以**如果选了 $(0,0)$，我们就不能再选其他二元组了**，注意特判。

```cpp
#include <bits/stdc++.h>
#define x first
#define y second
#define minus(x) x = -x
#define mpr make_pair
using namespace std;
using ll = long long;
const ll N = 2e5 + 5, mod = 1e9 + 7;
ll n, s, a, b, ans = 1;
map <pair <ll, ll>, ll> mp;
ll qpow(ll a, ll b) {
	ll res = 1;
	while(b) {
		if(b & 1) res = res * a % mod;
		a = a * a % mod;
		b >>= 1;
	}
	return res;
}
	
int main() {
	cin >> n;
	for (ll i = 1; i <= n; ++i) {
		cin >> a >> b;
		ll d = __gcd (a, b);
		if (d == 0) {//d为0相当于a，b都是0，直接统计数量特判
			++s;
			continue;
		}
		a /= d, b /= d;
		if (a < 0) minus (a), minus (b);//强制分子非负
		++mp[mpr (a, b)];
	}
	for (auto i : mp) {
		if (i.y == 0) continue;
		ll a = i.x.x, b = i.x.y;
		ll d = qpow (2, mp[mpr (a, b)]);
		if (b > 0) minus (a); else minus (b);//注意要变成负数，这一步同样强制分子非负
		if (mp.count (mpr (b, a))) {
			d = (d + qpow (2, mp[mpr (b, a)]) - 1) % mod;
			mp[mpr (b, a)] = 0;
		}
		ans = ans * d % mod;
	}
	ans = ((ans + s - 1) % mod + mod) % mod;
	//最后的答案要加上s，表示s种选择(0,0)的情况，然后减去1
	cout << ans;
	return 0;
}
```

---

### 题解 8：题解：AT_abc168_e [ABC168E] ∙ (Bullet)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-06-16 17:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ioszor6o

[link](/problem/AT_abc168_e)

# Solution

变形 $A_i \times A_j + B_i \times B_j=0$：

$$
\begin{aligned}
A_i \times A_j &= - B_i \times B_j\\
\frac{A_i}{B_i} &= - \frac{B_j}{A_j}
\end{aligned}
$$

那么我们可以把它们放到一个 map 里，每种的贡献就是 $2^{cnt_{A_i,B_i}}+2^{cnt_{-B_i,A_i}}-1$，因为不能全不选，所以要减一（$cnt_{A_i,B_i},cnt_{-B_i,A_i}$ 在操作后要清空），答案就是贡献之积减一（不能全不选）。

需要注意的是，$A_i,B_i$ 其中有一个是 $0$ 的情况要特判，如果有一个是 $0$，那么把有值的那个改成 $1$，在后面乘上 $2^{cnt_{0,1}}+2^{cnt_{1,0}}-1$ 就可以了。对于两个 $0$，它不可以和其它鱼匹配，直接加上 $cnt_{0,0}$ 就可以了。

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
const ll inf=9e18,maxn=2e5+1,mod=1e9+7;
const i128 Inf=1e35;
ll n,ans,pw[maxn];
struct frac
{
	ll x,y;
	void init()
	{
		if(y<0) y=-y,x=-x;
		ll gcd=__gcd(abs(x),abs(y));
		x/=gcd,y/=gcd;
		return;
	}
	bool operator<(frac b) const
	{
		if(x!=b.x) return x<b.x;
		return y<b.y;
	}
}a[maxn];
map<frac,ll> mp;
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	ans=1;
	pw[0]=1;
	for(int i=1;i<=n;i++) pw[i]=pw[i-1]*2%mod;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i].x>>a[i].y;
		if(a[i].x&&a[i].y) a[i].init(),mp[a[i]]++;
		else
		{
			a[i].x=abs(a[i].x),a[i].y=abs(a[i].y);
			if(a[i].x) mp[{1,0}]++;
			else if(a[i].y) mp[{0,1}]++;
			else mp[{0,0}]++;
		}
	}
	for(int i=1;i<=n;i++)
	{
		ll x=a[i].x,y=a[i].y;
		if(!x||!y) continue;
		frac b={-y,x};
		b.init();
		ans=(ans*(pw[mp[a[i]]]+pw[mp[b]]-1+mod)%mod)%mod;
		mp[a[i]]=mp[b]=0;
	}
	ans=(ans*(pw[mp[{0,1}]]+pw[mp[{1,0}]]-1+mod)%mod)%mod;
	ans=(ans+mp[{0,0}])%mod;
	ans=(ans-1+mod)%mod;
	cout<<ans;
}
```
:::

---

### 题解 9：题解：AT_abc168_e [ABC168E] ∙ (Bullet)

- 作者：kkxacj（UID 704089）
- 发布时间：2024-07-20 12:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xfkowtc6

#### 思路

将式子化简一下，变为如果 $\frac{a_i}{b_i} = -\frac{b_j}{a_j} $，那么 $i$ 和 $j$ 就不能一起选。

将不能一起取的两个位置赋成不同的颜色，如果第 $i$ 个位置前面的位置都可以和它一起取，那么将 $i$ 这个位置的颜色赋成新的与前面不同的颜色。

令 $o$ 表示 $a_i,b_i$ 的 `gcd`  具体实现就是开 `map` 存 $-\frac{b_i/o}{a_i/o}$ 中的分子和分母。

每次看  $mp_{a_i/o,b_i/o}$ 是否有颜色，若有则取对应相反的颜色，否则看 $mp_{b_i/o,a_i/o}$ 是否有颜色，若有则取相同的颜色。

注意如果 $a_i=0,b_i=0$ 则要分开算，因为选了后其他的都不能选，所以最后答案加上 $a_i=0,b_i=0$ 的个数即可。

最后会发现有很多对应的颜色，对应的颜色不能一起选，但对其他的没影响，对于每一个颜色，可选可不选，是 $2^{v_i}-1$，因为不全不选，$v_i$ 表示颜色为 $i$ 的有几个，$ans = ans \times \left(2^{v_i}-1 + 2^{v_{i-1}}-1 +1 \right)$，其中 $i$ 和 $i-1$ 是对应的颜色，$+1$ 是因为不是对应的颜色可以一起选也可以不用，然后加上 $a_i=0,b_i=0$ 的个数就是答案了。

**code**
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
namespace IO
{
	template<typename T>
	void read(T &_x){_x=0;int _f=1;char ch=getchar();while(!isdigit(ch)) _f=(ch=='-'?-1:_f),ch=getchar();while(isdigit(ch)) _x=_x*10+(ch^48),ch=getchar();_x*=_f;}
	template<typename T,typename... Args>
	void read(T &_x,Args&...others){Read(_x);Read(others...);}
	const int BUF=20000000;char buf[BUF],top,stk[32];int plen;
	#define pc(x) buf[plen++]=x
	#define flush(); fwrite(buf,1,plen,stdout),plen=0;
	template<typename T>inline void print(T x){if(!x){pc(48);return;}if(x<0) x=-x,pc('-');for(;x;x/=10) stk[++top]=48+x%10;while(top) pc(stk[top--]);}
}
using namespace IO;
const int N = 1e6+10,mod = 1e9+7;
int n,cnt,v[N],ans,o,o1,sum;
struct w
{
	int a,b;
}c[N];
map<pair<int,int>,int>mp1;
map<int,int>mp;
inline int ksm(int x,int y)
{
	int ans = 1;
	while(y)
	{
		if(y % 2 == 1) ans = (ans * x) % mod;
		x = (x * x) % mod;
		y >>= 1;
	}
	return ans;
}
inline int check(int x)
{
	if(x == 0) return 0;
	else 
	{
		if(x % 2 == 0) return x+1;
		else return x-1;
	}
}
signed main()
{
	read(n);
	for(int i = 1;i <= n;i++) read(c[i].a),read(c[i].b);
	cnt = 1;
	for(int i = 1;i <= n;i++) 
	{
		if(c[i].a == 0 && c[i].b == 0)
		{
			sum++;
			continue;
		}
		o = __gcd(c[i].a,c[i].b),v[i] = max(check(mp1[make_pair(c[i].a/o,-c[i].b/o)]),check(mp1[make_pair(-c[i].a/o,c[i].b/o)]));
		if(!v[i])
		{
			o = __gcd(c[i].a,c[i].b),v[i] = max(mp1[make_pair(c[i].b/o,c[i].a/o)],mp1[make_pair(-c[i].b/o,-c[i].a/o)]);
			if(!v[i]) cnt += 2,v[i] = cnt;
		}
	    o = __gcd(c[i].a,c[i].b),mp1[make_pair(c[i].b/o,c[i].a/o)] = mp1[make_pair(-c[i].b/o,-c[i].a/o)] = v[i];
		mp[v[i]]++;
	}
	o1 = 1;
	for(int i = 3;i <= cnt;i += 2) 
		o1 = (o1 * ((ksm(2,mp[i])+ksm(2,mp[i-1])-1+mod) % mod) % mod) % mod;
	ans = (o1-1+mod+sum)%mod; 
	print(ans);
	flush();
	return 0;
}
```

---

### 题解 10：[ABC168E] ∙ (Bullet)

- 作者：方123456（UID 128754）
- 发布时间：2022-11-04 16:17
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/wqo62jgb

还是挺简单的一道题。

题目就是给定若干二元组 $(a_i,b_i)$，然后选出一个集合使得 $a_i \times a_j + b_i \times b_j=0$ 这样的 $i$ 和 $j$ 不存在，并且 $i \not = j$。

先处理柿子 $a_i \times a_j = - b_i \times b_j$，然后变成了 $\dfrac{a_i}{b_i} = - \dfrac{b_j}{a_j}$，然后我们把一个数变成了一个二元组 $(\dfrac{a_i}{b_i},-\dfrac{b_i}{a_i})=(A_i,B_i)$，两个数不能在同一个集合里面当且仅当 $A_i \not = B_j$ 并且 $A_j \not = B_i$，然后我们再把二元组相同的数当成本质相同的数字。

然后会发现，如果把二元组看成点，这张图对于不能在一个集合的连边，会产生很多的连通块，连通块点数是 $2$ 或者 $1$。

然后对于点数为 $2$ 的连通块就在两个点随便选一个要选的，然后那个点里面每个点都有两种决策。

设第一个点的个数是 $d$ 个，然后第二个点的个数是 $c$ 个，然后就变成了 $2^{c}+2^{d}-1$，具体的，就是两个都不选的情况被算了两次然后减去了一个。

然后我们对于一个二元组扔到一个 map 里面，然后我们把连通块的给拿出来，计算答案即可。

然后会发现这个稍微有点小问题，double 类型会被卡精度，于是我们存的是分数，然后我们强行把负数移到第一个，这个各位处理的时候稍微注意一下即可。

然后还有一个坑点是 $(0,0)$，这种情况下只能取这个数一个，特判一下即可。

```cpp
#include <bits/stdc++.h>
#define int long long 
using namespace std;
const int INF=5e5+5;
const int Mod=1e9+7;
int n,X[INF],Y[INF];
map <int , map <int,map<int,map<int,int> > > >Map;
int ksm(int x,int y) {
    int ba=x%Mod,ans=1;
    while (y) {
        if (y&1) ans=(ans*ba)%Mod;
        ba=(ba*ba)%Mod;y>>=1;
    } 
    return ans;
}
void solve(int x,int y) {
    int kkx=x,kky=y;
    int g=__gcd(kkx,kky);
    kkx/=g;kky/=g;
    if (kky<0) kkx=-kkx,kky=-kky;

    int kkx1=-y,kky1=x;
    g=__gcd(kkx1,kky1);
    kkx1/=g;kky1/=g;
    if (kky1<0) kkx1=-kkx1,kky1=-kky1;

    Map[kkx][kky][kkx1][kky1]++;
}
signed main()
{
    // freopen("sub1_15.txt","r",stdin);
    ios::sync_with_stdio(false);
    cin>>n;int K=0,cnt=0;
    for (int i=1;i<=n;i++) {
        int x=0,y=0;
        cin>>x>>y;X[i]=x;Y[i]=y;
        if (x==0 || y==0) 
            K++;    
        if (x==0 && y==0) cnt++,K--;
        // long double xx=(long double)(1.0)*x/y;
        // long double yy=-(long double)(1.0)*y/x;
        solve(x,y);
    }
    int ans=1;
    for (int i=1;i<=n;i++) {
        int x=X[i],y=Y[i];
        // long double xx=(long double)(1.0)*x/y;
        // long double yy=-(long double)(1.0)*y/x ; 2333123
        if (x==0 && y==0) continue;
        int kkx=x,kky=y;
        int g=__gcd(kkx,kky);
        kkx/=g;kky/=g;
        if (kky<0) kkx=-kkx,kky=-kky;

        int kkx1=-y,kky1=x;
        g=__gcd(kkx1,kky1);
        kkx1/=g;kky1/=g;
        if (kky1<0) kkx1=-kkx1,kky1=-kky1;

        ans*=(ksm(2,Map[kkx][kky][kkx1][kky1])%Mod+ksm(2,Map[kkx1][kky1][kkx][kky])-1);
        Map[kkx][kky][kkx1][kky1]=Map[kkx1][kky1][kkx][kky]=0;ans%=Mod;
    }
    // cout<<ans<<" "<<K<<" "<<cnt<<" ?\n";
    ans%=Mod;
    cout<<((ans-1+cnt)%Mod+Mod)%Mod<<"\n";
    return 0;
}
```

---

