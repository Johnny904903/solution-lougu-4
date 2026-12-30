# AT_abc232_f [ABC232F] Simple Operations on Sequence

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc232_f

## 题目描述

给定两个长度为 $N$ 的整数序列 $A = (A_1, A_2, \ldots, A_N)$ 和 $B = (B_1, B_2, \ldots, B_N)$。

对于整数序列 $A$，你可以任意次数（可以为 $0$ 次）重复执行以下两种操作之一：

- 选择满足 $1 \leq i \leq N$ 的整数 $i$，将 $A_i$ 的值加 $1$ 或减 $1$。该操作需要花费 $X$ 日元。
- 选择满足 $1 \leq i \leq N-1$ 的整数 $i$，交换 $A_i$ 和 $A_{i+1}$ 的值。该操作需要花费 $Y$ 日元。

通过上述操作，将整数序列 $A$ 变为与整数序列 $B$ 完全一致时，所需的最小总费用是多少？

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $X$ $Y$ $A_1$ $A_2$ $\ldots$ $A_N$ $B_1$ $B_2$ $\ldots$ $B_N$

## 输出格式

输出将 $A$ 变为 $B$ 所需的最小总费用。

## 样例

### 样例输入 #1

```text
4 3 5
4 2 5 2
6 4 2 1
```

### 样例输出 #1

```text
16
```

### 样例输入 #2

```text
5 12345 6789
1 2 3 4 5
1 2 3 4 5
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
18 20719114 5117250357733867
10511029 36397527 63027379 44706927 47672230 79861204 57882493 42931589 51053644 52300688 43971370 26515475 62139996 41282303 34022578 12523039 6696497 64922712
14720753 4621362 25269832 91410838 86751784 32741849 6602693 60719353 28911226 88280613 18745325 80675202 34289776 37849132 99280042 73760634 43897718 40659077
```

### 样例输出 #3

```text
13104119429316474
```

## 提示

## 限制条件

- $2 \leq N \leq 18$
- $1 \leq X \leq 10^8$
- $1 \leq Y \leq 10^{16}$
- $1 \leq A_i, B_i \leq 10^8$
- 所有输入均为整数

## 样例解释 1

初始时，$A = (4, 2, 5, 2)$。可以按如下方式进行操作，使 $A$ 变为 $B$：

- 支付 $X = 3$ 日元，将 $A_3$ 的值加 $1$。此时 $A = (4, 2, 6, 2)$。
- 支付 $Y = 5$ 日元，交换 $A_2$ 和 $A_3$ 的值。此时 $A = (4, 6, 2, 2)$。
- 支付 $Y = 5$ 日元，交换 $A_1$ 和 $A_2$ 的值。此时 $A = (6, 4, 2, 2)$。
- 支付 $X = 3$ 日元，将 $A_4$ 的值减 $1$。此时 $A = (6, 4, 2, 1) = B$。

上述操作的总费用为 $3 + 5 + 5 + 3 = 16$ 日元，这是最小值。

## 样例解释 2

$A$ 和 $B$ 从一开始就完全一致，因此无需进行任何操作。

## 样例解释 3

请注意，输入或输出可能超出 $32$ 位整数范围。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：AT_abc232_f

- 作者：方123456（UID 128754）
- 发布时间：2022-11-01 08:00
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/hf8i23zi

来写一篇状压的题解，数据范围这么小，猜一个就是 $O(2^n)$ 级别的算法。

我们设 $|S|$ 表示 $S$ 集合里有的元素个数

我们可以用状压来推出来这个排列，我们设 $f_{S}$ 表示 $S$ 集合里面的所有数都被安排掉了，然后加上去一个数，表示安排在 $|S|+1$ 的位置。

然后就可以在当前位置计算逆序对的个数了。

然后安排在这个位置的话，和这个位置相减一下然后取绝对值之后就能得到增长的多少。

学过状压 DP 的应该都能理解把。

```cpp
#include <bits/stdc++.h>
#define int long long 
using namespace std;
const int INF=20;
int n,x,y,f[1<<INF],a[INF],b[INF];
signed main()
{
	memset(f,63,sizeof f);
	ios::sync_with_stdio(false);
	cin>>n>>x>>y;
	for (int i=0;i<n;i++) cin>>a[i];
	for (int i=0;i<n;i++) cin>>b[i];
	
	f[0]=0;
	for (int i=0;i<(1<<n);i++) {
		int sum=0,xx=i;
		while (xx) {xx-=xx&-xx;sum++;}
		for (int j=0;j<n;j++) {
			if (i&(1<<j)) continue;
			int K=0;
			for (int k=0;k<n;k++) {
				if (i&(1<<k)) {
					if (j<k) K++;
				}
			}
			
			f[i|(1<<j)]=min(f[i|(1<<j)],f[i]+K*y+abs(a[j]-b[sum])*x);
		}
	}
	cout<<f[(1<<n)-1]<<"\n";
	return 0;
}
```

---

### 题解 2：题解：AT_abc232_f [ABC232F] Simple Operations on Sequence

- 作者：OIerYang（UID 1007801）
- 发布时间：2026-02-01 14:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hk9adjlh

[题目传送门](https://www.luogu.com.cn/problem/AT_abc232_f)

题意：把一个数列 $a_1,a_2,\ldots,a_n$ 变成数列 $b_1,b_2,\ldots,b_n$，有两种操作：
- 把 $a_i$ 加 1，花费为 $X$。
- 把 $a_i和a_{i+1}$ 交换，花费为 $Y$。

求最小花费。

## Solve
由于 $n\leq18$，我们可以猜想到大致方向。

我们可以一个一个地把 $a_i$ 和 $b_i$ 匹配，可以看出每个在数都是可以用于和 $b_i$ 匹配的。很明显是 dp。

dp 状态：$dp_i$ 表示压缩状态为 $i$ 时（处理了状态 $i$ 中的数时）的最小花费。

题目是要最小化：
$$\min_{p \in S_n} \left( X \cdot \sum_{i=1}^n |a_{p_i} - b_i| + Y \cdot \text{inv}(p) \right)$$
`inv(p)` 为排列 $p$ 的最小逆序对数。

所以转移方程为：
$$
dp[s]=\min(dp[i]+X\cdot|a_j-b_s|+Y\cdot t)
$$
其中 $t$ 是 $i$ 中下标大于 $j$ 的 $1$ 的个数。$s$ 是 $i$ 的第 $j$ 位状态改为 $1$ 之后的状态。

### 时间复杂度
- 状态数：$2^n \le 2^{18} = 262144$。
- 每个状态转移：$O(n)$ 枚举 $j$，计算 $t$ 需要 $O(n)$。
- 总复杂度：$O(n^2 \cdot 2^n)$，对于 $n\leq18$ 可以接受。

### AC Code：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=18;
int n,x,y,a[N],b[N],dp[1<<N];
signed main(){
    cin>>n>>x>>y;
    for(int i=0;i<n;i++)cin>>a[i];
    for(int i=0;i<n;i++)cin>>b[i];
    memset(dp,0x3f,sizeof dp);
    dp[0]=0;
    for(int now=0;now<(1<<n);now++){
    	int s=__builtin_popcount(now);
    	for(int j=0;j<n;j++)if(now>>j&1^1){
    		int t=0;
    		for(int k=j+1;k<n;k++)t+=(now>>k&1);
    		dp[now|(1<<j)]=min(dp[now|(1<<j)],dp[now]+abs(a[j]-b[s])*x+t*y);
    	}
    }cout<<dp[(1<<n)-1];
    return 0;
}
```

---

### 题解 3：题解：AT_abc232_f [ABC232F] Simple Operations on Sequence

- 作者：InversionShadow（UID 672281）
- 发布时间：2024-07-25 22:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/u6paqhiq

看到 $n\le 18$ 就可以模拟退火乱搞。

~~事先申明一下，这篇不是 chatgpt 写的。~~

那么什么事模拟退火呢？

模拟退火就是考虑 $p_i$ 数组为当前第 $i$ 个数的下标，暴力地交换若干次，取最小值。但如果没有取到，就随机地交换回来或者不交换继续（具体的判断很玄学，可以去 oi-wiki 上查看，代码如下 ```exp(p - k) / t * RAND_MAX > rand()```，其中 `k` 为当前能取到的最小值，`p` 为当前答案，`t` 为当前温度）。

所以模拟退火没有正确性，但是你可以加一个卡时。具体的，`c++` 中有一个库函数 `clock`，调用可以知道当前时间，所以就可以进行卡时，代码如下 ```while (clock() - ti < 2000)```，其中 `ti` 表示程序开始运行的时间，这句代码就可以保证进行 `SA` 函数的时间小于 $2000$ 毫秒。

那么这道题的查看当前答案的函数怎么写呢？显然你要把所有 $p_i$ 都返回到 $i$，所以要进行 $q = \sum\limits_{i=1}^n\sum\limits_{j=i+1}^n(p_i>p_j)$ 次二操作，花费 $q\times y$，同时要加上 $\sum\limits_{i=1}^n(|a_{p_i}-b_i|)\times x$，意思是对于 $p_i$ 这个 $a_{p_i}$，要进行 $|a_{p_i}-b_i|$ 变成 $b_i$，花费要乘上系数 $x$。

代码实现可以参考 @[_edge_](https://www.luogu.com.cn/user/208653) 大佬的代码。

对了，模拟退火可能要多交几遍，我这里取初始温度 $2500$，误差为 $10^{-10}$，温度系数为 $0.9981$，可以参考一下。

---

### 题解 4：题解：AT_abc232_f [ABC232F] Simple Operations on Sequence

- 作者：rubbishZZZ（UID 1257598）
- 发布时间：2025-08-13 12:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3qnuisna

## ABC232F



### 题意：

- 给定序列 $a,b$，你可以花费 $X$ 使得某个 $a_i$ 加 $1$ 或减 $1$，可以花费 $Y$ 交换相邻两个 $a$。求 $a$ 变为 $b$ 的最小花费。

  $n\leq 18$。



### 解法：

- 最暴力的做法，枚举一个排列 $p$，$X\times \sum|a_i-a_{p_i}|$ 为加减 $1$ 的代价，$Y\times\tau(p)$ 为交换的代价。

  显然这样是很蠢的。注意到 $n\leq 18$，考虑状压 DP。

  设 $f_{S}$ 表示考虑完 $p$ 的前 $|S|$ 项的代价。转移时枚举第 $i=|S|$ 项对应的 $p_i=j$，$X$ 的贡献为 $X\times |a_i-a_j|$ 加入，$Y$ 的贡献为 $S$ 中比 $j$ 小的个数，也是好算的。

  复杂度 $O(n\log n)$。



### 代码：

```cpp
#include<bits/stdc++.h>
//#include<ext/pb_ds/assoc_container.hpp>
#define pii pair<int,int>
#define fi first
#define se second
#define MP make_pair
#define int long long
#define rep(i,j,k) for(int i=j;i<=(int)k;i++)
#define per(i,j,k) for(int i=j;i>=(int)k;i--)
#define SZ(v) (int)v.size()
#define ALL(v) v.begin(),v.end()
#define eb emplace_back
#define ep emplace
typedef long long ll;
typedef unsigned long long ull;
typedef double db;
typedef long double ldb;
//typedef __int128 lll;
//typedef unsigned __int128 ulll;
using namespace std;
//using namespace __gnu_pbds;
bool Mbe;

//char buf[1<<20],*p1,*p2;
//#define getchar() (p1 == p2 && (p2 = (p1 = buf) + fread(buf,1,1<<20,stdin), p1 == p2) ? 0 : *p1++)
int read(){
	int s=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9')f^=(c=='-'),c=getchar();
	while(c>='0'&&c<='9')s=s*10+c-'0',c=getchar();
	return f?s:-s;
}
template<typename T>void chkmin(T&x,T y){if(y<x)x=y;}
template<typename T>void chkmax(T&x,T y){if(y>x)x=y;}
//int fplus(int x,int y){return x+y>=mod?x+y-mod:x+y;}
//void Fplus(int&x,int y){x=fplus(x,y);}
//int fminus(int x,int y){return x-y<0?x+mod-y:x-y;}
//void Fminus(int&x,int y){x=fminus(x,y);}

const int N=18;
int n,a[N],b[N],X,Y,f[1<<18];

bool Med;
signed main(){
	fprintf(stderr,"%.3lfMb\n",(&Mbe-&Med)/1024./1024.);
	n=read();
	X=read(),Y=read();
	rep(i,0,n-1)a[i]=read();
	rep(i,0,n-1)b[i]=read();
	memset(f,0x3f,sizeof f);
	f[0]=0;
	rep(S,0,(1<<n)-1){
		int i=__builtin_popcount(S),cnt=0;
		rep(j,0,n-1)if(!(S>>j&1)){
			chkmin(f[S|1<<j],f[S]+abs(a[i]-b[j])*X+Y*cnt);
			cnt++;
		}
	}
	printf("%lld\n",f[(1<<n)-1]);
	return 0;
}
```

---

### 题解 5：题解：AT_abc232_f [ABC232F] Simple Operations on Sequence

- 作者：wangshulin（UID 798004）
- 发布时间：2024-05-31 22:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/k39igxfy

# 前言
不妨换一个思路。
# 思路
1. 状压 dp，但是状态难想，转移方程难推。

2. 如果将“有哪几个 $a$ 数组的元素和 $b$ 数组元素匹配”作为 dp 的状态，那么就钻进了死胡同（~~是的这个蒟蒻就是用这个状态推了半个小时~~）因为这个状态和题目的操作 2 没什么关联，是无效的！

3. 其实题目的操作可以转化成以下操作：当操作后的 $A$ 数组和 $B$ 数组的前 $s$ 位都相同，接下来可以将 $A$ 数组中第 $s+1$ 至第 $n$ 位的任意元素与 $A_{s+1}$ 交换（交换实际上就是将这个元素使用 $2$ 操作不断与前一位交换移动到 $A_{s+1}$），再让其加减直至与 $B_{s+1}$ 相同。

4. 转化操作之后状态就不难想了，设状态 $i$，$2^{pos-1}$ 包含在状态 $i$ 中表示 $A_{pos}$ 被移动至前 $s$ 位与 $B$ 数组匹配，其中 $s$ 为 $\operatorname{popcount}(i)$（总共有多少个元素交换至前面与 $B$ 数组进行匹配了）。然后想到枚举下一个交换到位置 $s+1$ 并与 $B_{s+1}$ 进行匹配的 $A$ 数组元素。

5. 推导状态转移方程：
	- $s$ 与 $i$ 与以上所说意义一样。
	- 设当前枚举到的元素为 $A_j$。
   - 设在有 $c$ 个元素 $A_k$ 满足比元素 $A_j$ 更靠前且被移动到前 $s$ 位匹配为 ，即满足 $k \le j$ 且 $2^{k-1}$ 包含在状态 $i$ 中。
	- 即可推出状态转移方程：
$$f_{i | 2^j} \gets \min(f_{i | 2^j},f_{i}+y \times c+x \times \lvert a[j]-b[s] \rvert)$$

# 代码
```cpp
#include<stdio.h>
#include<algorithm>
#include<string.h>
#define ll long long
const ll N=19;
ll n,x,y,cnt,a[N],b[N],t[N],f[1<<N];
int main(){
	scanf("%lld%lld%lld",&n,&x,&y);
	for(ll i=1;i<=n;i++){
		scanf("%lld",&a[i]);
	}
	for(ll i=1;i<=n;i++){
		scanf("%lld",&b[i]);
	}
	memset(f,18,sizeof(f));
	f[0]=0;
	for(ll i=0;i<(1<<n);i++){
		ll s=0;
		for(ll j=1;j<=n;j++){
			if(i&(1<<(j-1))) s++;
		}
		s++;
		for(ll j=1;j<=n;j++){
			if(i&(1<<(j-1))) continue;
			ll c=0;
			for(ll k=1;k<j;k++){
				if(!(i&(1<<(k-1)))) c++;
			}
			f[i|(1<<(j-1))]=std::min(f[i|(1<<(j-1))],f[i]+y*c+x*abs(a[j]-b[s]));
		}
	}
	printf("%lld\n",f[(1<<n)-1]);
	return 0; 
}
```

---

### 题解 6：题解：AT_abc232_f [ABC232F] Simple Operations on Sequence

- 作者：Sabre（UID 1638274）
- 发布时间：2025-08-17 16:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4i8ylj12

此题有 $2$ 个操作:

1. 加减
2. 交换

可以知道，先交换再加减和先加减再交换的答案一样，所以允许先加减 $N$ 次再交换 $M$ 次（$N,M$ 可以为 $0$）。

应该从初始状态出发，考虑 "交换任意次数 "步骤完成后的状态。

总成本分为 $2$ 部分：
1. 交换时将 $A = (a_1,a_2,\dots,a_n)$ 改为 $A' = (a_{p_1},a_{p_2},\dots,a_{p_n})$ 需要 $f(P)$ 次交换，所以需要 $f(P) \times Y$ 成本。
2. 加减时，要使 $A' = B$，需要 $\sum_{i=1}^{n} |a_{p_i} - b_i|$ 次递增/递减。

总和为 $\sum_{i=1}^{n} |a_{p_i} - b_i| \times X + f(P) \times Y$。

所以只用找合适的 $P$ 使得成本最小。

考虑状态压缩动态规划：设 $dp[i]$ 表示当已经匹配了某些 $A$ 的元素时（状态 $i$ 的二进制表示中，第 $j$ 位为 $1$ 表示 $a_j$ 已被选中用于匹配），当前已匹配到 $B$ 的前 $\text{popcount}(i)$ 个元素时的最小费用。

对于每个状态 $i$，令 $k$ 为已经匹配的 $B$ 的元素数量。对于每个未被选中的 $a_j$（即 $i$ 的第 $j$ 位为 $0$），计算新的状态，并更新。

其中交换代价增量表示将 $a_j$ 移到当前位置所需增加的交换次数，它等于当前状态中在 $j$ 之后（即下标大于 $j$）且已经被选中的元素个数。

最终答案为 $dp[2^n - 1]$，即所有 $A$ 元素都被选中匹配时的最小费用。

---

### 题解 7：ABC232F

- 作者：_edge_（UID 208653）
- 发布时间：2022-11-01 07:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/w2swp5vz

来宣传一下模拟退火的科技。

看到这种情况数在 $10^{20}$ 次以内，并且计算出答案序列之后非常好做的题就可以思考模拟退火的操作。

分析一下这题目，题目中未知的是答案序列的顺序，所以我们随机选择一个排列，然后考虑如何 check。

交换相邻两数相当于是有一个逆序对才需要交换，可以考虑冒泡排序的过程，所以有一个逆序对就产生了 $y$ 的贡献。

然后对于加减就是相减之后取绝对值，每个产生 $x$ 的贡献。

然后就是非常非常经典模拟退火的过程了，随机两个位置然后交换，如果随出来的这个比原来的那个小，那就可行，交换掉，否则有一个估价函数去估计是否要交换。

对于温度越低，那么该估价函数的值应该越高，也就是越想要贪心的往回走更优秀的，对于差值更大的也是如此。

```cpp
#include <bits/stdc++.h>
#define int long long 
using namespace std;
const int INF=25;
int n,x,y,p[INF],a[INF],b[INF],ans;
int tree[INF];
int check() {
	int sum=0,ans=0;
	for (int i=1;i<=n;i++)
		for (int j=i+1;j<=n;j++)
			if (p[i]>p[j]) ans++;
	sum+=ans*y;
	
	for (int i=1;i<=n;i++)
		sum+=abs(a[p[i]]-b[i])*x;
	 return sum;
}
void SA() {
	for (int i=1;i<=n;i++) p[i]=i;
	double T=2008;int res=check();
	while (T>=1e-13) {
		int x=rand()%n+1,y=rand()%n+1;
		swap(p[x],p[y]);
		int now=check();
		if (res>now) res=now;
		else if (exp(now-res)/T*RAND_MAX>rand()) swap(p[x],p[y]);
		T*=0.997;	
	}
	ans=min(ans,res);
	return ;
}
signed main()
{
	srand(114514);
	ios::sync_with_stdio(false);
	cin>>n>>x>>y;ans=1e18;
	for (int i=1;i<=n;i++) cin>>a[i];
	for (int i=1;i<=n;i++) cin>>b[i];
	while (clock()<CLOCKS_PER_SEC*1.88) SA();
	cout<<ans<<"\n";
	return 0;
}
```

---

