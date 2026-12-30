# AT_abc300_g [ABC300G] P-smooth number

- 难度：提高+/省选−（difficulty=5）
- 标签：折半搜索 meet in the middle
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc300_g

## 题目描述

仅以不超过 $k$ 的素数作为素因数的正整数被称为 $k$-smooth 数。  
给定整数 $N$ 和不超过 $100$ 的素数 $P$，请你求出不超过 $N$ 的 $P$-smooth 数的个数。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $P$

## 输出格式

请输出答案，结果为一个整数。

## 样例

### 样例输入 #1

```text
36 3
```

### 样例输出 #1

```text
14
```

### 样例输入 #2

```text
10000000000000000 97
```

### 样例输出 #2

```text
2345134674
```

## 提示

## 限制条件

- $1 \leq N \leq 10^{16}$
- $2 \leq P \leq 100$，且 $P$ 是素数

## 样例解释 1

不超过 $36$ 的 $3$-smooth 数有 $1,2,3,4,6,8,9,12,16,18,24,27,32,36$ 共 $14$ 个。请注意，$1$ 对于任意素数 $k$ 都是 $k$-smooth 数。

由 ChatGPT 4.1 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：ABC_300_G

- 作者：Jie_Xu_Sheng（UID 400057）
- 发布时间：2023-05-04 21:26
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/f5i860at

### 题意

在 $1$ 到 $n$ 中，有多少个数的所有质因数均不超过 $p$ $(p\leq100)$。

### 解法

meet-in-the-middle

看到极端数据的输出仅仅 $2345134674$ , 可以采用类似 meet-in-the-middle 的方法来解决。

分别存储小于等于 $n$ 的数中只由 $2,3,5,7,11,13$ 这 $6$ 个质因数组成的数和只由 $\geq17$ 的质数组成的数。极端数据下，第一个数组有 $511985$ 个数，第二个数组有 $8860016$ 个数，$4s$ 的限时刚好可以把两个数组排序完成。然后再枚举第一个数组中的数，二分第二个数组可以取到的数的位置。还需要特判 $p<17$ 的情况。 细节具体见代码。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,a[30]={0,2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101};
int c235[600010] /*存储2，3，5，7，11，13构成的数的数组*/;
int cnt,tot,p,k,ans;
int c123[9000010] /*存储>=17的质数构成的数的数组*/;
void dfs235(int x,int j){
	if(x==7){
		c235[++cnt]=j;
		return ;
	}
	dfs235(x+1,j);
	for(int i=1;;i++){
		j*=a[x];
		if(j>n) return ;
		dfs235(x+1,j);
	}
}
void dfs(int x,int j){
	if(x==k+1){
		c123[++tot]=j;
		return ;
	}
	dfs(x+1,j);
	for(int i=1;;i++){
		j*=a[x];
		if(j>n) return ;
		dfs(x+1,j);
	}
}
void dfs1(int x,int j){
	if(x==k+1){
		ans++;
		return ;
	}
	dfs1(x+1,j);
	for(int i=1;;i++){
		j*=a[x];
		if(j>n) return ;
		dfs1(x+1,j);
	}
}
signed main(){
	cin>>n>>p;
	dfs235(1,1);
	sort(c235+1,c235+cnt+1);
	for(int i=1;i<=27;i++){
		if(a[i]<=p) k=i;
		else break;
	}
	if(k>=7){
		dfs(7,1);
		sort(c123+1,c123+tot+1);
		for(int i=1;i<=cnt;i++){
			int kk=n/c235[i];
			int l=1,r=tot,rt=0;
			while(l<=r){
				int mid=(l+r)/2;
				if(c123[mid]<=kk){
					rt=mid;
					l=mid+1;
				}else r=mid-1;
			}
			ans+=rt;
		}
		cout<<ans;
		return 0;
	}else{ //特判p<17的情况 
		dfs1(1,1);
		cout<<ans<<endl;
		return 0;
	}
}
```

---

### 题解 2：AtCoder Beginner Contest 300G - P-smooth number解题报告

- 作者：syxmz（UID 624064）
- 发布时间：2023-05-23 13:28
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/j465vm4c

### 1 解法分析

这道题看着很像搜索，于是你可以写出来一份 TLE 代码。

$dfs(x,y)$ 表示在 $(x, prm[y])$ 下的答案。
其中 $prm[37]$ 来存下 $100$ 内的所有质数，因只有 $25$ 个所以直接存即可（推荐打表）。

接下来考虑优化。

首先就是一个记忆化搜索，然后再剪枝。

十分显然的，从大质数向小质数搜可以有效避免无意义的搜索。

于是复杂度玄学起来，你也就 AC 了。

注：$prm$ 数组中的最后一项 $1145141919810$ 的目的是为了防止跳质数的时候跳出去，当然也可以用特判避免跳出。
### 2 解法总结

记搜 + 剪枝。

### 3 AC Code
```cpp
#include <bits/stdc++.h>
#define int long long
#define N 1000000
using namespace std;

int ans;
int n, m, inf;
int dp[26][2000007];

int prm[37] = {
	2, 3, 5, 7,
	11, 13, 17, 19,
	23, 29, 31, 37,
	41, 43, 47,
	53, 59, 61, 67,
	71, 73, 79,
	83, 89, 97,
	1145141919810
};


void dfs(int x, int y) {
	if (x <= N && dp[y][x]) {
		ans += dp[y][x];
		return ;
	}
	if (!y) {
		ans = ans + __lg(x) + 1;
		return ;
	}
	int cnt = ans;
	dfs(x, y - 1);
	if (x >= prm[y])
		dfs(x / prm[y], y);
	if (x <= N)
		dp[y][x] = ans - cnt;
}

signed main() {
	scanf("%lld%lld", &n, &m);
	for (; prm[inf + 1] <= m; ++inf)
		;
	dfs(n, inf);
	printf("%lld\n", ans);
	return 0;
}
```

---

### 题解 3：社论 by liqingyang：另一个解法

- 作者：zhouyuhang（UID 314991）
- 发布时间：2023-05-02 16:28
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/bk7rh49x

根据 $\lfloor\frac{a}{bc}\rfloor=\lfloor\frac{\lfloor\frac{a}{b}\rfloor}{c}\rfloor$，我们可以实现以下代码（使用 dfs）：

```cpp
#include <iostream>
using namespace std;
long long n;
int p, num = 0, prime[26];
inline void init() {
    static int mark[110];
    for (int i = 2; i <= p; i++) {
        if (!mark[i]) {
            prime[num++] = i;
        }
        for (int j = 0, t = 2; j < num
                && i * t <= p; t = prime[++j]) {
            mark[i * t] = 1;
            if (i % t == 0) {
                break;
            }
        }
    }
}
unsigned int ans = 0;
void dfs(long long n, int p) {
    if (!p) {
        ans += __lg(n) + 1;
        return;
    }
    dfs(n, p - 1);
    if (n >= prime[p]) {
        dfs(n / prime[p], p);
    }
}
int main() {
    cin >> n >> p;
    init(), dfs(n, num - 1);
    cout << ans << endl;
    return 0;
}
```

注意：代码对 $p=2$ 时的情形作了特别处理。此时的答案是 $\lfloor\log_2n\rfloor+1$。

但是这段代码在极限数据下需要运行大约 7 秒。我们应该如何优化它呢？

**记忆化搜索！** 当然，如果记忆化的范围非常大，它会运行得很慢。因此，我们仅在值范围相对较小时记录答案（例如 $2^{16}$）。

```cpp
#include <iostream>
using namespace std;
long long n;
int p, num = 0, prime[26];
inline void init() {
    static int mark[110];
    for (int i = 2; i <= p; i++) {
        if (!mark[i]) {
            prime[num++] = i;
        }
        for (int j = 0, t = 2; j < num
                && i * t <= p; t = prime[++j]) {
            mark[i * t] = 1;
            if (i % t == 0) {
                break;
            }
        }
    }
}
const int N = 1 << 16;
unsigned int ans = 0, f[25][N];
void dfs(long long n, int p) {
    if (n < N && f[p][n]) {
        ans += f[p][n];
        return;
    }
    if (!p) {
        ans += __lg(n) + 1;
        return;
    }
    unsigned int Ans = ans;
    dfs(n, p - 1);
    if (n >= prime[p]) {
        dfs(n / prime[p], p);
    }
    if (n < N) {
        f[p][n] = ans - Ans;
    }
}
int main() {
    cin >> n >> p;
    init(), dfs(n, num - 1);
    cout << ans << endl;
    return 0;
}
```

这段代码完全足以通过问题，它只需要运行大约 250 毫秒。

但是我们也可以通过将记忆化更改为 dp 预处理来减少常数。（它只需要运行大约 160 毫秒。）

```cpp
#include <iostream>
using namespace std;
long long n;
int p, num = 0, prime[26];
const int N = 1 << 18;
unsigned int ans = 0, f[25][N];
inline void init() {
    static int mark[110];
    for (int i = 2; i <= p; i++) {
        if (!mark[i]) {
            prime[num++] = i;
        }
        for (int j = 0, t = 2; j < num
                && i * t <= p; t = prime[++j]) {
            mark[i * t] = 1;
            if (i % t == 0) {
                break;
            }
        }
    }
    for (int i = 1; i < N; i++) {
        f[0][i] = __lg(i) + 1;
    }
    for (int i = 1; i < num; i++) {
        for (int t = prime[i], j = 0; j < N; j += t) {
            unsigned int V = f[i][j / t];
            for (int k = j; k < N && k < j + t; k++) {
                f[i][k] = V + f[i - 1][k];
            }
        }
    }
}
void dfs(long long n, int p) {
    if (n < N) {
        ans += f[p][n];
        return;
    }
    if (!p) {
        ans += __lg(n) + 1;
        return;
    }
    dfs(n, p - 1);
    if (n >= prime[p]) {
        dfs(n / prime[p], p);
    }
}
int main() {
    cin >> n >> p;
    init(), dfs(n, num - 1);
    cout << ans << endl;
    return 0;
}
```

---

### 题解 4：ABC300G 题解

- 作者：Register_int（UID 406941）
- 发布时间：2023-05-09 18:42
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ix6d0cww

不得不说 ABC 的 G 真的是一场比一场科幻。

可以发现在极限数据下状态也没多少个，直接考虑记忆化。然而，直接记忆化无法通过，考虑如下两个剪枝：

1. 当搜索到 $p=2$ 时直接返回答案 $(\log_2 n)+1$。
2. 对 $n$ 做出限制，在 $n$ 较小时再记忆化。

额然后就过了，复杂度 $O(\text{玄学})$。

# AC 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 1e2 + 10;

int p[MAXN], tot; bool vis[MAXN];

inline 
void init(int n) {
	for (int i = 2; i <= n; i++) {
		if (!vis[i]) p[tot++] = i;
		for (int j = 0; j < tot; j++) {
			if (i * p[j] > n) break;
			vis[i * p[j]] = 1;
			if (i % p[j] == 0) break;
		}
	}
}

ll dp[25][114514];

inline 
ll dfs(ll n, int k) {
	if (n < 114514 && dp[k][n]) return dp[k][n];
	if (!k) return __lg(n) + 1;
	ll ans = dfs(n, k - 1);
	if (n >= p[k]) ans += dfs(n / p[k], k);
	return n < 114514 ? dp[k][n] = ans : ans;
}

ll n; int k;

int main() {
	scanf("%lld%d", &n, &k), init(k);
	printf("%lld", dfs(n, tot - 1));
}
```

---

### 题解 5：题解：AT_abc300_g [ABC300G] P-smooth number

- 作者：yr409892525（UID 1094030）
- 发布时间：2025-08-07 20:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lrxioa8y

### 题解：AT_abc300_g [ABC300G] P-smooth number
$\le 100$ 的质数一共 $25$ 个，直接搜索时间不行。      

考虑折半搜索，对 $25$ 个质数分成 $1\sim 7$ 个 和 $8\sim 25$ 个。          

如果已经搜索出的数为 $x$，则可以选择 $\le \frac{N}{x}$ 的所有数，二分求解即可。              
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5,inf=1e9;
int p[N]={0,2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
int n,m;
vector<int> x;
int ans=0;
void dfs(int sum,int step,int op,int k){
	if(step>k || p[step]>m){
		if(op) x.push_back(sum);
		else ans+=upper_bound(x.begin(),x.end(),n/sum)-x.begin();
		return ;
	}
	for(int w=sum;w<=n;w*=p[step]) dfs(w,step+1,op,k);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	dfs(1,1,1,7);
	sort(x.begin(),x.end());
	dfs(1,8,0,25);
	cout<<ans;
	return 0;
}
```

---

### 题解 6：ABC300G 解题报告

- 作者：Bolaris0717（UID 359113）
- 发布时间：2023-06-09 19:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a8l5xtzr

G 放这个？

观察到：$p$ 很小，考虑用 $\prod p_i ^ {\alpha _ i}$ 的形式计数。

不难想到：枚举 $\alpha_i$，一算复杂度好像不大好看？

可以套路地 meet-in-middle：将 $\le p$ 的所有素数分成大小相等的两组，先对左边枚举指数，再对右边枚举指数，把右边的每一个结果在左边计数即可。

可以将素数随机分成两组，更均摊，复杂度更正确。

细节看代码：
```cpp
const int N=103;
bool*MS;
int p,m;
ll n,ans;
bool vis[N];
sd vector<int>a;
sd vector<ll>b;
bool*MT;
void dfs(int o,ll w,bool tag)
{
	if(!~o)
	{
		if(tag) ans+=sd upper_bound(begin(b),end(b),n/w)-begin(b);
		else b.push_back(w);
		return;
	}
	for(;w<=n;w*=a[o]) dfs(o-1,w,tag);
	return;
}
void Solve()
{
	rd(n,p);
	for(int i=2;i<=p;++i)
	{
		vis[i]||(a.push_back(i),7);
		for(int j=i;j<=p;j+=i) vis[j]|=1;
	}
	sd random_shuffle(begin(a),end(a)),m=a.size()-1>>1,dfs(m,1,false);
	sd stable_sort(begin(b),end(b)),sd reverse(begin(a),end(a)),m=a.size()-1-m-1,dfs(m,1,true);
	wrt(ans);
	return;
}
```

[$\color{green}{\checkmark}$](https://atcoder.jp/contests/abc300/submissions/42097882)

---

### 题解 7：题解：AT_abc300_g [ABC300G] P-smooth number

- 作者：wangkelin123（UID 947042）
- 发布时间：2025-10-29 22:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/st1gu1a3

题外话：为什么楼上的大佬还在用**欧拉筛**筛质数啊！有必要吗？
### 解法
根据题意，我们可以将这些 P-smooth 数写成质数的 $n$ 次方的形式，也就是：
$$2^{x_1}\times 3^{x_2}\times 5^{x_3}\ldots(x_i\geqslant0)$$
所以枚举这些 $x_i$ 便是一个很好的做法。时间复杂度：$O(\log_2 n\times \log_3 n\times log_5 n\dots)$。

虽然不好求这个值，但看了看样例给的极值，显然会超时。

优化大法：**折半搜索**，时间复杂度瞬间开根号！

具体做法：先用 dfs 求得前半段的每一种符合条件的数，用 $num$ 数组存下。第二次 dfs 仅需找到 $num$ 中小于等于 $n\div pro$ 的数即可（$pro$ 指后半段一种方案的乘积）。

容易发现，前半段 $x_i$ 的枚举个数显然会大于后半段的，所以若真的“折半”，**时间复杂度和空间复杂度**都会远远大于根号。所以前半段的质数个数要相对少一些。
### Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n,P,p[100],tot,ans,tt,num[200000005],k;
void dfs(int t,ll pro){
	if(t<tot/2){
		num[++tt]=pro;
		return;
	}
	for(ll i=pro;i<=n;i=i*p[t]) dfs(t-1,i);
}
void dfs1(int t,ll pro){
	if(t<1){
		ans=ans+upper_bound(num+1,num+tt+1,n/pro)-num-1;
		return;
	}
	for(ll i=pro;i<=n;i=i*p[t]) dfs1(t-1,i);
}
int main(){
	cin>>n>>P;
	for(int i=2;i<=P;i++){
		bool f=0;
		for(int j=2;j*j<=i;j++)
			if(i%j==0){
				f=1;
				break;
			}
		if(f==0) p[++tot]=i;
	}
	dfs(tot,1);
	sort(num+1,num+tt+1); 
	dfs1(tot/2-1,1);
	cout<<ans<<'\n';
	return 0;
}
```
折半在哪里自己定！

---

### 题解 8：题解：AT_abc300_g [ABC300G] P-smooth number

- 作者：AC_love（UID 186472）
- 发布时间：2024-10-23 08:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4y2rv2ff

从样例二可以看出：本题答案的上界为 $2.3 \times 10^9$。因此对于复杂度为 $O(\text{答案})$ 的爆搜必定会 TLE，考虑其他方式计算答案。

我们可以将质数分成两部分，分别处理前后两部分的所有因数。

注意到：前面一部分的因数和后面一部分的因数相乘可以得到一个新的 $P$ 阶平滑数。我们只需要统计有多少个新的 $P$ 阶平滑数小于等于 $N$ 即可。

问题转化成：给出两个数组，判断有多少个跨数组的乘积小于等于 $N$。

这玩意很板，提供两种做法：

- 将第二个数组排序，然后对于每个第一个数组中的数，都在第二个数组中二分找它能配对的最大的数，复杂度 $O(n \log n)$。
- 将两个数组都排序，注意到当第一个数组中的数增大时，第二个数组中可选的最大数一定单调不增，因此可以双指针，复杂度 $O(n)$。

两个数组的大小 $n$ 大概在 $10^6$ 的级别，两种方法都可以过。

[code](https://atcoder.jp/contests/abc300/submissions/59071753)

---

### 题解 9：ABC300G 题解

- 作者：ktq_cpp（UID 454955）
- 发布时间：2023-05-02 14:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lnzi8cjl

题目大意：给你两个数 $n$ 和 $p$，问有多少个数 $1 \leq x \leq n$ 它的质因子都小于等于 $p$，保证 $p$ 为质数。

装换一下题意，可以改变成枚举 $1$ 到 $p$ 中的质数的指数，并使得最终乘积小于等于 $n$。

考虑折半搜索，我们将 $1$ 到 $p$ 中的质数分为两半，先计算前一半能达到的数的情况，然后再枚举后半段的情况，看前半段有多少个质数和后半段的乘积小于等于 $n$，对于所有这样的情况求和即可。

这里有一个小优化，如果将小的质数全放前面或后面，那么前半段的情况数和后半段的情况数差距过大，会增大常数，所以可以采取每个大的质数后面跟一个小的质数，加快程序运行速度。

```cpp
#include<bits/stdc++.h>
#define int long long
#define repe(i,l,r) for(int (i)=l;(i)<=r;(i)++)
#define rep(i,n) for(int (i)=1;(i)<=n;(i)++)
#define FOR(i,r,l) for(int (i)=r;(i)>=l;(i)--)
#define INF 0x3f3f3f
#define pii pair<int,int>
#define mpr make_pair
#define pb push_back
#define ALL(v) (v).begin(),(v).end()
#define rsort(v) sort(ALL(v),greater<int>())
#define lb(v,x) (int)(lower_bound(ALL(v),x)-v.begin())
#define ub(v,x) (int)(upper_bound(ALL(v),x)-v.begin())
#define uni(v) v.resize(unique(ALL(v))-v.begin())
using namespace std;
int read(){int sum=0,f=1;char c;c=getchar();while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}while(c>='0'&&c<='9'){sum=(sum<<1)+(sum<<3)+(c-'0');c=getchar();}return sum*f;}
void out(int x){if(x<0){x=-x;putchar('-');}if(x>=10)out(x/10);putchar(x%10+'0');}
template <typename T>void die(T s){cout<<s<<endl;exit(0);}
int fast(int a,int b,int P){int res=1;if(P<=0){while(b){if(b&1)res=res*a;a=a*a;b>>=1;}}else{while(b){if(b&1)res=res*a%P;a=a*a%P;b>>=1;}}return res;}
template <typename T>void chkmax(T& a,T b){if(a<b)a=b;return;}
template <typename T>void chkmin(T& a,T b){if(a>b)a=b;return;}
int n,P;
int pri[105],cnt;
int pos[105];
bool vis[105];
void init(){
	repe(i,2,P){
		if(!vis[i])pri[++cnt]=i,pos[i]=cnt;
		for(int j=i+i;j<=P;j+=i)vis[j]=1;
	}
	return;
}
int ans;
vector<int> v;
void dfs(int p,int x){
//	cout<<p<<' '<<x<<endl;
	if(p==cnt/2+1){
//		cout<<u<<endl;
		v.pb(x);
		return;
	}
	for(int i=0;x<=n;i++){
		dfs(p+1,x);
		x*=pri[p];
	}
	return;
}
void get_ans(int p,int x){
	if(p==cnt/2){
		ans=ans+(upper_bound(ALL(v),n/x)-v.begin());
		return;
	}
	for(int i=0;x<=n;i++){
		get_ans(p-1,x);
		x*=pri[p];
	}
	return;
}
signed main(){
	n=read(),P=read();
	init();
	for(int i=1;i<=cnt/2;i+=2){
		swap(pri[i],pri[cnt-i+1]);
	}
	dfs(1,1);
	sort(ALL(v));
	get_ans(pos[P],1);
	out(ans);
	return 0;
}
```

---

### 题解 10：题解：AT_abc300_g [ABC300G] P-smooth number

- 作者：sbhanjialuo（UID 1696463）
- 发布时间：2026-11-10 18:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/579fxdfr

## 题意
给定整数 $N$ 和不超过 $100$ 的素数 $P$，求出不超过 $N$ 的仅以不超过 $P$ 的素数作为素因数的正整数。\
注：以下思路都假设是 $$P = 100$$，$$N = 10^{16}$$ 的最坏情况。
### 我会暴力！
我们直接使用 dfs 算法暴力求得每一个可以得到的数，于是就可以写出一份时间复杂度为 $$O(\log_2n \times \log_3n \times \cdots)$$ 的代码。然而极限数据达到 $2345134674$ 直接 T 飞。
### 折半搜索优化
我们对前 $12$ 个质数和后 $13$ 个质数分别暴力枚举，我们设前 $12$ 个质数得到的方案的数组为 $a$，后 $13$ 质数得到的方案数组为 $b$，统计只需对于数组 $a$ 中的一个数 $u$，在 $b$ 中二分找到所有 $\le \frac{N}{u}$ 的数即可。然后你又会发现这个代码 TLE 了……
### 改变折半方式
刚刚那串代码为什么会 TLE 呢？因为 $\log_2n$ 约为 $53$，$\log_3n$ 约为 $33$，而 $\log_{97}n$ 却仅有 $8$，前 $12$ 后 $13$ 其实完全不均匀，所以应该改变折半方式为 $2$、$97$、$3$、$89$、$5$ 的顺序进行折半搜索。
## 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAX=2e7+10;
int n,p,k,len1,len2,tot;
int a[30]={0,2,97,3,89,5,83,7,79,11,73,13,71,17,67,19,61,23,59,29,53,31,47,37,43,41};
int prime[30],ans,ans1[MAX],ans2[MAX];
void dfs(int bel,int u,int m,int now){
    if(u==m+1){
        if(bel==1) ans1[++len1]=now;
        if(bel==2) ans2[++len2]=now;
        return;
    }
    dfs(bel,u+1,m,now);
	while(now<=n/prime[u]){
		now*=prime[u];
		dfs(bel,u+1,m,now);
	}
}
signed main(){
    cin>>n>>p;
    for(int i=1;i<=25;i++) if(a[i]<=p) prime[++tot]=a[i];
    int mid=tot>>1;
    dfs(1,1,mid,1);dfs(2,mid+1,tot,1);
    sort(ans2+1,ans2+1+len2);
    for(int i=1;i<=len1;i++){
        k=upper_bound(ans2+1,ans2+1+len2,n/ans1[i])-ans2-1;
        ans+=k;
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 11：题解：AT_abc300_g [ABC300G] P-smooth number

- 作者：cc_rj（UID 1344149）
- 发布时间：2026-06-02 20:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5nkg24ts

## 分析题目
题中让我们求出 $1$ 至 $n$ 之间有多少个质因子均不超过 $p$。
## 思考
要求个数，考虑暴搜，代码如下：
```
int a[25]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
long long ans1[10000050];//记录已计算出的数
int tot1;
void dfs(int s,int e,long long mt){
	if(s>e){
		ans1[++tot1]=mt;
		return;
	}
	long long mt2=1;
	while(1){
		if(mt*mt2<0||mt*mt2>n){//剪枝
			return;
		}
		dfs(s+1,e,mt*mt2);			
		mt2*=a[s];
	}
```
时间复杂度：$O(k)$（$k$ 为 $P-smooth$ 数的个数）。\
很明显会超时，即使已经剪枝。
## 优化
因为只用到了 $25$ 个质数，所以我们可以折半搜索。\
将 $25$ 个质数分成 $2$ 组，对每一组进行暴搜，得到两组值 $a$，$b$。\
之后对于每一个 $a_i$ 只需找到对应的 $b_j$ 满足 $a_i \times b_i <= n$。\
可以用二分查找 $O(log)$ 地求出每一个 $a_i$ 对应的 $b_i$ 的数量。
##  代码
```
#include<bits/stdc++.h>
using namespace std;
int a[25]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97};
long long ans1[10000050],ans2[10000050],sans;
long long n;
int p;
int tot1,tot2;
void dfs(int s,int e,long long mt){
	if(s>e){
		ans1[++tot1]=mt;
		return;
	}
	long long mt2=1;
	while(1){
		if(mt*mt2<0||mt*mt2>n){
			return;
		}
		dfs(s+1,e,mt*mt2);			
		mt2*=a[s];
	}
}
void dfs2(int s,int e,long long mt){
	if(s>e){
		ans2[++tot2]=mt;
		return;
	}
	long long mt2=1;
	while(1){
		if(mt*mt2<0||mt*mt2>n){
			return;
		}
		dfs2(s+1,e,mt*mt2);
		mt2*=a[s];
	}
}
int main(){
	ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
	cin>>n>>p;
	int ll;
	for(int i=0;i<=24;i++){
		if(a[i]==p){
			ll=i;
			break;
		}
	}
	if(ll<=7){
		dfs(0,min(7,ll),1);
		ans2[++tot2]=1;
	}
	if(ll>7){
		dfs(0,7,1);
		dfs2(8,min(ll,24),1);
	} 
	sort(ans1+1,ans1+tot1+1);
	sort(ans2+1,ans2+tot2+1);
	for(int i=1;i<=tot1;i++){
		sans+=upper_bound(ans2+1,ans2+1+tot2,n/ans1[i])-ans2-1;
	}
	cout<<sans;
	return 0;
}
```

---

### 题解 12：题解：AT_abc300_g [ABC300G] P-smooth number

- 作者：vanueber（UID 674147）
- 发布时间：2025-11-28 15:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x8qdqbqy

观察到 $100$ 以内的质数只有 $25$ 个，这是一个很好的折半搜索的数据范围。

考虑一个中间值 $B$，搜出 $\le B$ 的所有情况和 $>B$ 的所有情况，枚举一下拼起来即可。

这里只用选取一个合适的 $B$ 就可以了。打个搜索出来看一下数据规模，发现取 $B=8$ 非常优秀，开销在对 $>B$ 部分的排序以及二分，时间复杂度理论 $\Theta((\pi(n) - B)^{\log n} \log n \log B)$，事实上远远跑不满，因为指数上可取的值越来越少。

时间仅用 500ms，是时限的 $\frac{1}{8}$。

```cpp
#include <bits/stdc++.h>
#define int long long
#define umap unordered_map
#define vint vector<int>
#define ll long long
#define pii pair<int,int>
#define all(x) x.begin(),x.end()
#define ull unsigned long long
#define uint unsigned int
#define rg register
#define il inline
#define db double
#define rep(i,a,b) for(int i=(a);i<=(b);++i)
#define per(i,a,b) for(int i=(a);i>=(b);--i)
#define sqr(x) ((x)*(x))
using namespace std;
const int INF=0x3f3f3f3f,mod=1e9+7;
const long long INFL=0x3f3f3f3f3f3f3f3f;
const double eps=1e-8;
il int read(){
    int w=0,f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9'){
        w=(w<<1)+(w<<3)+(ch^48);
        ch=getchar();
    }
    return w*f;
}
il void chkmax(int &x,int y){x=(x<y)?y:x;}
il void chkmin(int &x,int y){x=(x>y)?y:x;}

const int N=105;
int np[N],prime[N],cnt;
int n,p;
void init(int n){
    np[1]=1;
    rep(i,2,n){
        if(!np[i]) prime[++cnt]=i;
        for(int j=1;j<=cnt&&i*prime[j]<=n;++j){
            np[i*prime[j]]=1;
            if(i%prime[j]==0) break;
        }
    }
}
int mid;
vint res1,res2;
void dfs(int k,int lim,int num,vint &res){
    // cout<<k<<" "<<num<<endl;
    if(k==lim+1){
        res.push_back(num);return;
    }
    dfs(k+1,lim,num,res);
    while(1){
        if(num*prime[k]>n) break;
        num*=prime[k];
        dfs(k+1,lim,num,res);
    }
}
signed main(){
    #ifndef ONLINE_JUDGE
    //freopen("in.txt","r",stdin);
    #endif
    cin>>n>>p;
    init(p);
    mid=min(8ll,cnt);
    res1.reserve(3197529),res2.reserve(2812349);
    dfs(1,mid,1,res1);
    dfs(mid+1,cnt,1,res2);
    sort(all(res1)),sort(all(res2));
    int ans=0;
    
    // cout<<ans<<endl;
    cerr<<res1.size()<<" "<<res2.size()<<endl;
    for(auto i:res1){
        int tar=n/i;
        auto it=upper_bound(all(res2),tar);
        if(it==res2.begin()) continue;
        --it;
        ans+=it-res2.begin()+1;
    }
    cout<<ans<<endl;
    #ifndef ONLINE_JUDGE
    fprintf(stderr,"%f\n",1.0*clock()/CLOCKS_PER_SEC);
    #endif
    return 0;
}
```

---

### 题解 13：题解：AT_abc300_g [ABC300G] P-smooth number

- 作者：rzh01014（UID 776262）
- 发布时间：2024-11-26 19:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bzqmm8gm

## [ABC300G P-smooth number](https://www.luogu.com.cn/problem/AT_abc300_g)
### 前言
第一次做这么水的 G 题，蒟蒻竟然可以场切。
### 题目描述
一个正整数被称为“$k$ 阶平滑数”，当且仅当它的任意一个素因子不超过 $k$。
给定正整数 $N$ 和素数 $P$。问不超过 $N$ 的“$P$ 阶平滑数”有多少个。

### 做法
读懂题目后，可以先打个 DFS 暴力，枚举所有情况。
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e7+5;
int n,p,prime[N],cnt,ans;
int vis[N];
void init(int x){
	vis[1]=1;
	for(int i=2;i<=x;i++){
		if(!vis[i]){
			vis[i]=2;
			prime[cnt++]=i;
		}
		for(int j=0;j<cnt;j++){
			if(i*prime[j]>x) break;
			vis[i*prime[j]]=1;
			if(i%prime[j]==0) break;
		}
	}
}
void dfs(int u,int noww){
	if(noww>n) return;
	ans++;
	if(noww*prime[u]>n||prime[u]>p) return;
	int k=prime[u];
	while(noww*k<=n){
		dfs(u+1,noww*k);
		k*=prime[u];
	}
	for(int i=u+1;i<cnt;i++){
		if(noww*prime[i]>n||prime[i]>p) break;
		dfs(i,noww*prime[i]);
	}
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>p;
	init(105);
	dfs(0,1);
	cout<<ans;
	return 0;
}
```
不难发现，题目的时限不允许暴力通过，这份代码跑 $n=10^{16}$ 的极限约为 $7.5$ 秒。此时就需要其它的减枝。   
我们可以发现在暴力的过程中，会重复枚举许多情况，因此可以进行记忆化搜索。   
对于本题也可以进行折半搜索，可以从样例中发现，在最大情况下只有 $2\times 10^9$ 种情况，折半搜索所需的情况不会超过 $10^6$ 种。   
下面的代码中使用的是折半搜索，先进行一次搜索记录小于 $2\times 10^5$ 的情况，在第二次搜索时在当期值大于 $\frac{n}{2\times 10^5}$ 时进行剪枝。   
由于是搜索，此题的复杂度为玄学。
### Code
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e7+5;
int n,p,prime[N],cnt,ans,sum[200005][105];
int vis[N];
void init(int x){
	vis[1]=1;
	for(int i=2;i<=x;i++){
		if(!vis[i]){
			vis[i]=2;
			prime[cnt++]=i;
		}
		for(int j=0;j<cnt;j++){
			if(i*prime[j]>x) break;
			vis[i*prime[j]]=1;
			if(i%prime[j]==0) break;
		}
	}
}
void dfs1(int u,int noww,int minn){
	if(noww>200000) return;
	sum[noww][minn]++;
	if(noww*prime[u]>200000||prime[u]>p) return;
	int k=prime[u];
	while(noww*k<=200000){
		dfs1(u+1,noww*k,min(u,minn));
		k*=prime[u];
	}
	for(int i=u+1;i<cnt;i++){
		if(noww*prime[i]>200000||prime[i]>p) break;
		dfs1(i,noww*prime[i],min(i,minn));
	}
}
void dfs(int u,int noww){
	if(noww>n) return;
	if(n/noww<=200000){
		ans+=sum[n/noww][u];
		return;
	}
	ans++;
	if(noww*prime[u]>n||prime[u]>p) return;
	int k=prime[u];
	while(noww*k<=n){
		dfs(u+1,noww*k);
		k*=prime[u];
	}
	for(int i=u+1;i<cnt;i++){
		if(noww*prime[i]>n||prime[i]>p) break;
		dfs(i,noww*prime[i]);
	}
}
void dfs3(int u,int noww){
	if(noww>n) return;
	ans++;
	if(noww*prime[u]>n||prime[u]>p) return;
	int k=prime[u];
	while(noww*k<=n){
		dfs3(u+1,noww*k);
		k*=prime[u];
	}
	for(int i=u+1;i<cnt;i++){
		if(noww*prime[i]>n||prime[i]>p) break;
		dfs3(i,noww*prime[i]);
	}
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>p;
	init(105);
	if(n<=1e8){
		dfs3(0,1);
		cout<<ans;
	}
	else{
		dfs1(0,1,100);
		for(int i=1;i<=200000;i++){
			for(int j=1;j<=100;j++){
				sum[i][j]+=sum[i-1][j];
			}
		}
		for(int j=100;j>=1;j--){
			for(int i=1;i<=200000;i++){
				sum[i][j]+=sum[i][j+1];
			}
		}
		dfs(0,1);
		cout<<ans;
	}
	return 0;
}
```

---

### 题解 14：题解：AT_abc300_g [ABC300G] P-smooth number

- 作者：Jian_Yu（UID 581061）
- 发布时间：2024-09-12 22:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kmp3en55

注意到极限数据的输出很小，考虑直接搜索，但是发现不仅会 TLE 还会 MLE。

然后发现 $p$ 很小，考虑 meet in middle，这个过程中可以用 `random_shuffle` 来保证时间和空间上两半的平衡。

具体实现中，可以先用两次搜索把两半的数全部与处理出来并排序，然后直接双指针即可快速统计答案。

```cpp
#include <algorithm>
#include <iostream>
#include <vector>
#include <math.h>
#include <set>
using namespace std;
const int N = 1e3 + 5, MOD = 998244353;
#define For(i,a,b) for(int i(a);i<=(b);++i)
#define Rep(i,a,b) for(int i(a);i<(b);++i)
typedef long long i64;

inline int isprime(int x) {
	for(int i = 2; i * i <= x; ++i)
		if(x % i == 0) return 0;
	return 1;
}

i64 n, p, ans = 0;
basic_string<i64> pri, pp;
basic_string<i64> v1, v2;

void dfs(int i, i64 val) {
	if(i == (int)pri.size()) {
		v1 += val;
		return ;
	}
	i64 powv = 1;
	for(int j = 0; j < n; ++j) {
		dfs(i + 1, val * powv);
		powv *= pri[i];
		if(val * powv > n) return ;
	}
}

int main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> n >> p;
	for(int i = 2; i <= p; ++i) if(isprime(i)) pp += i;
	random_shuffle(pp.begin(), pp.end());
	for(int i = 0; i < (int)pp.size()/2; ++i)
		pri += pp[i];
	dfs(0, 1);
	swap(v1, v2);
	pri.clear();
	for(int i = (int)pp.size()/2; i < (int)pp.size(); ++i)
		pri += pp[i];
	dfs(0, 1);
	int k = v2.size() - 1;
	sort(v1.begin(), v1.end()), sort(v2.begin(), v2.end());
	for(int i = 0; i < (int)v1.size(); ++i) {
		i64 w = n / v1[i];
		while(v2[k] > w && k >= 0) --k;
		if(k == -1) break;
		ans += k + 1;
	}
	cout << ans << "\n";
}
```

---

### 题解 15：ABC300G 题解

- 作者：sunkuangzheng（UID 679936）
- 发布时间：2024-02-20 20:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/llyyifym

题解区都在记忆化 / meet-in-the-middle，但是事实上直接爆搜就能过。

预处理质数和其次幂，从后往前枚举每一个质数的次数，当 $p=2$ 是直接返回 $\log$ 的值。注意到极端数据答案只有 $2\times10^9$，去除掉 $p=2$ 的部分情况数量会更少。$4$ 秒还是能跑过的。

$3.1$ 秒喜提最劣解 /cf

```cpp
/**
 *    author: sunkuangzheng
 *    created: 20.02.2024 19:59:49
**/
#include<bits/stdc++.h>
#ifdef DEBUG_LOCAL
#include <mydebug/debug.h>
#endif
using ll = long long;
using tril = __int128;
const int N = 5e5+5;
using namespace std;
int T,P; ll n,ans; vector<int> pr; tril pw[105][42];
void dfs(int d,ll pd){
    if(!d) return ans += __lg(n / pd) + 1,void();
    for(int i = 0;i <= 60;i ++){
        if(pw[pr[d]][i] * pd > n) break;
        dfs(d - 1,pd * pw[pr[d]][i]);
    }
}void los(){
    cin >> n >> P;
    auto ck = [&](int x){for(int i = 2;i * i <= x;i ++) if(x % i == 0) return 0; return 1;};
    for(int i = 2;i <= P;i ++) if(ck(i)) pr.push_back(i);
    for(int i = 1;i <= 100;i ++){
        pw[i][0] = 1;
        for(int j = 1;j <= 40;j ++) 
            if(pw[i][j-1] * i >= 1e18) break; else pw[i][j] = pw[i][j-1] * i;
    }dfs(pr.size() - 1,1),cout << ans;
}int main(){
    ios::sync_with_stdio(0),cin.tie(0);
    for(T = 1;T --;) los();
}
```

---

