# AT_arc171_d [ARC171D] Rolling Hash

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 状态合并, 图论建模, 前缀和, 状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc171_d

## 题目描述

给定整数 $P,B$ 满足 $P$ 是质数，$1\le B\le P-1$。

对于序列 $X=(x_1,x_2,\cdots,x_n)$，定义 $\operatorname{hash}(X)$ 的值为
$$\operatorname{hash}(X)=\left(\sum_{i=1}^nx_iB^{n-i}\right)\bmod P$$

给定 $M$ 对整数 $(L_i,R_i)(1\le i\le M)$，请问是否存在长度为 $N$ 的序列 $A=(A_1,A_2,\cdots,A_N)$ 满足：

- 对每一个 $i(1\le i\le M)$，都有
  $$\operatorname{hash}((A_{L_i},A_{L_i+1},\cdots,A_{R_i}))\not=0$$

## 输入格式

第一行四个整数 $P,B,N,M$，接下来 $M$ 行每行两个整数 $L_i,R_i$。

## 输出格式

若存在 $A$ 满足要求输出 `Yes`，否则输出 `No`。

### 样例 1 解释

序列 $A=(2,0,4)$ 满足要求。其中

- $\operatorname{hash}((A_1))=2$
- $\operatorname{hash}((A_1,A_2))=1$
- $\operatorname{hash}((A_2,A_3))=1$

## 样例

### 样例输入 #1

```text
3 2 3 3
1 1
1 2
2 3
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
2 1 3 3
1 1
2 3
1 3
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
998244353 986061415 6 11
1 5
2 2
2 5
2 6
3 4
3 5
3 6
4 4
4 5
4 6
5 6
```

### 样例输出 #3

```text
Yes
```

## 提示

-   $2 \leq P \leq 10^9$
-   $P$ 是质数。
-   $1 \leq B \leq P - 1$
-   $1 \leq N \leq 16$
-   $1 \leq M \leq \frac{N(N+1)}{2}$
-   $1 \leq L_i \leq R_i \leq N$
-   $(L_i, R_i) \neq (L_j, R_j)$ if $i \neq j$.
-   所有的输入都是整数。

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解 ARC171D【Rolling Hash】

- 作者：rui_er（UID 122461）
- 发布时间：2024-02-05 16:35
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/cziij3vq

UPD：对 $s_i$ 的定义进行了一些修改，使得结论的得出更加自然。感谢 @[233L](https://www.luogu.com.cn/user/405894) 对本题解提出的修改建议！

来补题了。昨天赛时想法是对的，代码写错了，没调过太可惜了。

显然 $P > n$ 时必定有解。

设后缀 $[i,n]$ 的哈希值为 $s_i$，则区间 $[l,r]$ 的哈希值为 $B^{r-n}(s_l-s_{r+1})\bmod P$，即 $[l,r]$ 的哈希值不为 $0$ 的充要条件是 $s_l\ne s_{r+1}$。建立一个点的编号为 $1\sim n+1$ 的图，对于每个输入的区间 $[l,r]$，连接一条边 $(l,r+1)$，问题转化为是否可以用 $P$ 种颜色将所有点染色，使得每条边两侧颜色不同。

设 $f_S$ 表示将点集 $S$ 的导出子图按以上规则染色，需要的最少颜色数。设 $g_S$ 表示点集 $S$ 是否为独立集。有转移：

$$
f_S=
\begin{cases}
0,&S=\varnothing\\
\min\limits_{T\subseteq S\land g(T)}\{f_{S\setminus T}+1\},&S\ne\varnothing
\end{cases}
$$

答案即为 $[f_U\le P]$，其中 $U$ 表示节点的全集。

时间复杂度 $O(3^n)$。

```cpp
// Problem: D - Rolling Hash
// Contest: AtCoder - AtCoder Regular Contest 171
// URL: https://atcoder.jp/contests/arc171/tasks/arc171_d
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

//By: OIer rui_er
#include <bits/stdc++.h>
#define rep(x, y, z) for(int x = (y); x <= (z); ++x)
#define per(x, y, z) for(int x = (y); x >= (z); --x)
#define debug(format...) fprintf(stderr, format)
#define fileIO(s) do {freopen(s".in", "r", stdin); freopen(s".out", "w", stdout);} while(false)
#define endl '\n'
using namespace std;
typedef long long ll;

mt19937 rnd(std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::system_clock::now().time_since_epoch()).count());
int randint(int L, int R) {
    uniform_int_distribution<int> dist(L, R);
    return dist(rnd);
}

template<typename T> void chkmin(T& x, T y) {if(x > y) x = y;}
template<typename T> void chkmax(T& x, T y) {if(x < y) x = y;}

template<int mod>
inline unsigned int down(unsigned int x) {
	return x >= mod ? x - mod : x;
}

template<int mod>
struct Modint {
	unsigned int x;
	Modint() = default;
	Modint(unsigned int x) : x(x) {}
	friend istream& operator>>(istream& in, Modint& a) {return in >> a.x;}
	friend ostream& operator<<(ostream& out, Modint a) {return out << a.x;}
	friend Modint operator+(Modint a, Modint b) {return down<mod>(a.x + b.x);}
	friend Modint operator-(Modint a, Modint b) {return down<mod>(a.x - b.x + mod);}
	friend Modint operator*(Modint a, Modint b) {return 1ULL * a.x * b.x % mod;}
	friend Modint operator/(Modint a, Modint b) {return a * ~b;}
	friend Modint operator^(Modint a, int b) {Modint ans = 1; for(; b; b >>= 1, a *= a) if(b & 1) ans *= a; return ans;}
	friend Modint operator~(Modint a) {return a ^ (mod - 2);}
	friend Modint operator-(Modint a) {return down<mod>(mod - a.x);}
	friend Modint& operator+=(Modint& a, Modint b) {return a = a + b;}
	friend Modint& operator-=(Modint& a, Modint b) {return a = a - b;}
	friend Modint& operator*=(Modint& a, Modint b) {return a = a * b;}
	friend Modint& operator/=(Modint& a, Modint b) {return a = a / b;}
	friend Modint& operator^=(Modint& a, int b) {return a = a ^ b;}
	friend Modint& operator++(Modint& a) {return a += 1;}
	friend Modint operator++(Modint& a, int) {Modint x = a; a += 1; return x;}
	friend Modint& operator--(Modint& a) {return a -= 1;}
	friend Modint operator--(Modint& a, int) {Modint x = a; a -= 1; return x;}
	friend bool operator==(Modint a, Modint b) {return a.x == b.x;}
	friend bool operator!=(Modint a, Modint b) {return !(a == b);}
};

const int N = 17;

int P, B, n, m, G[N][N], f[1 << N], g[1 << N];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);
    cin >> P >> B >> n >> m;
    rep(i, 1, m) {
    	int l, r;
    	cin >> l >> r;
    	G[l - 1][r] = G[r][l - 1] = 1;
    }
    if(P > n) {cout << "Yes" << endl; return 0;}
    const int U = (1 << (n + 1)) - 1;
    rep(S, 0, U) {
    	g[S] = 1;
    	rep(u, 0, n) {
    		if((S >> u) & 1) {
    			rep(v, u + 1, n) {
    				if((S >> v) & 1) {
    					if(G[u][v]) {
    						g[S] = 0;
    					}
    				}
    			}
    		}
    	}
    }
    memset(f, 0x3f, sizeof(f));
    f[0] = 0;
    rep(S, 1, U) {
    	for(int T = S; T; T = (T - 1) & S) {
    		if(g[T]) {
    			chkmin(f[S], f[S ^ T] + 1);
    		}
    	}
    }
    cout << (f[U] <= P ? "Yes" : "No") << endl;
    return 0;
}
```

---

### 题解 2：题解：AT_arc171_d [ARC171D] Rolling Hash

- 作者：KingPowers（UID 530180）
- 发布时间：2024-03-12 21:38
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/m4bxl8gf

为了方便，不妨将 $A_i$ 全部模 $p$ 考虑，也就是假设 $0\le A_i<p$。

设 $suf_i$ 表示后缀 $[i,n]$ 的哈希值，注意这个可能和你理解的后缀哈希值不太一样：
$$
suf_i=\sum_{j=i}^nA_jB^{n-j}
$$
则 $suf_i$ 是可以在 $[0,p-1]$ 任意取值的，且 $suf_i$ 的每种取值都可以唯一对应一个 $A$ 序列。

于是哈希函数可以重写如下：
$$
\begin{aligned}
{\rm hash}(l,r)&=\sum_{i=l}^r(A_iB^{r-i}) \\
&=B^{r-n}\sum_{i=l}^r A_iB^{n-i} \\
&=B^{r-n}(suf_l-suf_{r+1})
\end{aligned}
$$
由于 $B<p$，$B^k$ 恒不为模数 $p$ 的倍数，故 ${\rm hash}(l,r)\not =0$ 等价于 $suf_l\not = suf_{r+1}$。

不难发现，当 $p>n$ 时一定存在解，先判掉。

不妨对现在的问题进行一个具体的建模，建立 $n+1$ 个点，限制区间 $[l,r]$ 就连边 $l\to r+1$，现在的问题就转化成了：对图上的点进行染色，使得不存在一条边连接的两个点颜色相同，求最大颜色数是否不小于 $p$。

这是个经典的无多项式解法问题，考虑状压，设 $f(S)$ 表示染完集合 $S$ 内的点的最大颜色数，转移考虑枚举 $T\subseteq S$，如果 $T$ 是一个独立集那么 $T$ 就可以染成相同颜色，就有转移 $f(S)\leftarrow f(S-T)+1$。

判断独立集可以暴力预处理，总复杂度 $O(3^n)$。

---

### 题解 3：【AtCoder思维训练】[ARC171D] Rolling Hash

- 作者：小木虫（UID 213173）
- 发布时间：2024-02-13 21:45
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/jl4jvwhl

### Preface  
比较好玩的思维题。  
### Problem  

给定整数 $P,B$ 满足 $P$ 是质数，$1\le B\le P-1$。

对于序列 $X=(x_1,x_2,\cdots,x_n)$，定义 $\operatorname{hash}(X)$ 的值为
$$\operatorname{hash}(X)=\left(\sum_{i=1}^nx_iB^{n-i}\right)\bmod P$$

给定 $M$ 对整数 $(L_i,R_i)(1\le i\le M)$，请问是否存在长度为 $N$ 的序列 $A=(A_1,A_2,\cdots,A_N)$ 满足：

对每一个 $i(1\le i\le M)$，都有
  $$\operatorname{hash}((A_{L_i},A_{L_i+1},\cdots,A_{R_i}))\not=0$$

$2 \leq P \leq 10^9$。  
$P$ 是质数。  
$1 \leq B \leq P - 1$。  
$1 \leq N \leq 16$。  
$1 \leq M \leq \frac{N(N+1)}{2}$。  
$1 \leq L_i \leq R_i \leq N$。  
$(L_i, R_i) \neq (L_j, R_j)$ if $i \neq j$。  
所有的输入都是整数。  
### Solution  
感觉出一个很牛的事情：在大多数时候我们不断随机化序列是能找到解的。  
为什么呢？  
考虑每一条限制到底有多强，不难发现一条限制最多可以排除掉所有序列中 $\frac{1}{P}$ 的序列，因为如果一条限制的区间长度是 $len$，那么我们只需要确定 $len-1$ 个数，剩下的那个数就也已知了，这样的话我们就有 $P^{len-1}$ 个区间是不合法的。  

然后我们容易发现的是，在 $P>N$ 的时候，无论如何都有合法解，我们也可以通过随机化真的构造出一组解。  

然后考虑对 $P$ 很小的情况怎么做。  
前缀和和序列形成双射，序列转前缀和，然后题目限制变为了两个位置值不能相同。  

于是我们知道在同一个值下的合法填充方案们（剔除了互相冲突的位置同时出现的情况），这可以用一堆状态压缩的二进制位表示，我们从 $0$ 到 $P-1$ 枚举每一个可能的值，然后做或卷积，直接暴力是 $O(3^n)$ 的，使用 FWT 可以优化到 $O(n^2 2^n)$，如果你想再精细一点也可以快速幂做到 $O(\log n \times n 2^n)$。  

code：  
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
mt19937 rnd(time(0));
const int N=20;
int l[N*N],r[N*N],val[N];
int mod,base,n,m,a[N];
vector <int> c[N];
void Random(){
	for(int i=1;i<=n;i++)
		a[i]=rnd()%mod;
	memset(val,0,sizeof(val));
	for(int i=1;i<=n;i++){
		for(int j=1;j<=i;j++)
			val[j]=(val[j]*base+a[i])%mod;
		for(auto L:c[i]){
			if(val[L]==0)return;
		}
	}
	cout<<"Yes"<<endl;
	exit(0);
}
int f[1<<16],trans[1<<16];
void add(int &x,int y){x+=y;}
void OR(int *f,int op){
	//fwt(a)=merge(fwt(a0),fwt(a0)+fwt(a1))
	for(int k=0;k<n;k++){
		for(int i=0;i<(1<<n);i+=(1<<(k+1))){
			for(int j=0;j<(1<<k);j++)
				add(f[i+j+(1<<k)],op*f[i+j]);
		}
	}
}
int tag[N];
void DP(){
	for(int i=1;i<=m;i++){
		if(l[i]==1)tag[r[i]]=1;
	}
	for(int i=0;i<(1<<n);i++){
		int flg=1;
		for(int j=1;j<=n;j++){
			if((i>>(j-1))&1){
				flg&=(tag[j]^1);
			}
		}
		for(int j=1;j<=m;j++){
			if(l[j]==1)continue;
			if(((i>>(l[j]-2))&1)&&((i>>(r[j]-1))&1))flg=0;
		}
		if(flg){
			f[i]=1;
		}
	}
	for(int i=0;i<(1<<n);i++){
		int flg=1;
		for(int j=1;j<=m;j++){
			if(l[j]==1)continue;
			if(((i>>(l[j]-2))&1)&&((i>>(r[j]-1))&1))flg=0;
		}if(flg)trans[i]=1;
	}
	OR(trans,1);
	for(int k=1;k<mod;k++){
		OR(f,1);
		for(int i=0;i<(1<<n);i++)
			f[i]*=trans[i];
		OR(f,-1);
		for(int i=0;i<(1<<n);i++)
			f[i]=(f[i]>0);
	}
	if(f[(1<<n)-1])cout<<"Yes"<<endl;
	else cout<<"No"<<endl;
}
signed main(){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	cin>>mod>>base>>n>>m;
	for(int i=1;i<=m;i++)
		cin>>l[i]>>r[i],c[r[i]].push_back(l[i]);
	if(mod>15){
		while(1.0*clock()/CLOCKS_PER_SEC<1.8){
			for(int i=1;i<=50;i++)Random();
		}
		cout<<"No"<<endl;
	}else{
		DP();
	}
	return 0;
}

```

---

### 题解 4：AT_arc171_d [ARC171D] Rolling Hash 题解

- 作者：Coffee_zzz（UID 744687）
- 发布时间：2024-07-17 09:53
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/wxztqk6b

这个题，真的是，牛大了！！！

我们令 $s_i$ 等于 $\operatorname{hash}(A_i,A_{i+1},\dots,A_n)$，那么 $\operatorname{hash}(A_l,A_{l+1},\dots,A_r)$ 可以表示为 $(s_l-s_{r+1}) \cdot \dfrac1{B^{n-r}} \bmod P$，其中 $s_{n+1}=0$。

因为 $\dfrac1{B^{n-r}} \bmod P$ 显然不为 $0$，所以 $\operatorname{hash}(A_l,A_{l+1},\dots,A_r)\ne0$ 的充要条件是 $(s_l-s_{r+1}) \bmod P \ne 0$，即 $s_l \bmod P \ne s_{r+1} \bmod P$。

由于 $s_i \bmod P$ 共有 $P$ 种可能的取值，我们可以看做，对 $1 \sim n+1$ 这 $(n+1)$ 个点进行染色，要求 $L_i$ 与 $R_i+1$ 的颜色不同。我们称「$L_i$ 与 $R_i+1$ 的颜色不同」为条件。

这个问题是经典的，我们可以进行状压 DP。

我们令 $f_S$ 表示将点集 $S$ 染色且满足条件所至少需要的颜色数。

我们可以先预处理出所有的独立集，转移时枚举点集 $S$ 的子集 $T$，如果 $T$ 是独立集且 $f_S>f_{S\backslash T}+1$，那么进行 $f_S \leftarrow f_{S\backslash T}+1$ 。

完成 DP 后就可以判断了。如果 $f_V \le P$，那么有合法方案，否则没有合法方案。其中 $V$ 表示所有点所组成的集合。

时间复杂度 $\mathcal{O}(3^n)$。

---

### 题解 5：题解：AT_arc171_d [ARC171D] Rolling Hash

- 作者：sort_lmy（UID 1345325）
- 发布时间：2026-09-04 11:22
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/yo70ndr5

:::info[闲话]{open}
**蒟蒻小小吱一声：少乱搞。**\
看到 koukou 巨佬的 dfs，蒟蒻我跃跃欲试，写了一个假 dfs，没有颜色的分类只有状态，成功消耗 2h。

还是回来写状压了。

然后这篇题解也没什么新方法，主要是更加清晰地讲解。

所以：
**蒟蒻来这边！**

:::

### 进入正题

不妨先假设 $x_i < P$，毕竟都是要 $\bmod P$ 的嘛。

首先对式子进行转换。

把 $x$ 数组处理一下，把 $x_i$ 对应上 $B^i$。

其实就是把 $1$ 到 $n-1$ 的数翻转过来，$x_n$ 不换是因为 ta 对应的是 $B^0=1$。

这样只是未知数换了位置，对答案是没有影响的。

接下来，原式就可以写为 $\left(\sum_{i=1}^{n} x_iB^i\right)\bmod P$。

这样我们可以定义前缀和 $pre_i=\left(\sum_{j=1}^{i}x_jB^j\right)\bmod P$。

所以原来的求 $l$ 到 $r$ 的 hash 和就变为了 $\left(pre_r-pre_{l-1}\right)\bmod P$。

如果这个式子等于 $0$，就说明 $pre_r=pre_{l-1}$。

真的是等于，因为 $pre$ 都 $\bmod P$ 了嘛。

那么也就是说，对于 $M$ 个关系式，$pre_r \ne pre_{l-1}$。

把一个值看成一个颜色，其实就是在 $r$ 和 $l-1$ 连一条边，两边颜色不能相同。

不过这时点的数量是 $n+1$，编号是 $0$ 到 $n$。

有 $l-1$ 嘛。

**染色问题！**

### 转化成状压 dp

#### 状态

看到 $N \le 16$ 想到状压 dp。

$f_i$ 表示在 $i$ 状态下最少要多少种颜色。

颜色数是不能超过 $P$ 的，颜色只有 $0$ 至 $P-1$，如果超过了，就代表一条边上两个点是同一个颜色。

因为假设这时取了 $P$ 这个颜色，代表这个点连向了颜色为 $0$ 到 $P-1$ 的所有点，不然 ta 是可以选范围内的颜色的。

所以这时 ta 只能选下一个新颜色
——$P$，但是 $P \equiv 0 \pmod{P}$，所以不合法。

同样的，$P \ge n+1$ 是直接合法的。

$n+1$ 个点，每个点最多一个色呀。
#### 初始化

对于状态 $i$，初始化的条件是：这些选了的点两两不能连边，就是独立集。

把符合这个条件的 $i$ 的 $f$ 值设为 $1$。

#### 转移

枚举状态 $i$ 的子集 $j$，$i$ 可以分离成 $j$ 和 $i \oplus j$，所以颜色数就是 ta 们的和。

不要去枚举什么连边啊，颜色的重复啊，都不要想。

~~会 TLE 的~~ 

其实在其他的情况中会出现的。

### 代码
:::info[注意]{open}
代码中的 $dp_i$ 即 $f_i$。

不然题解过不了 ww（非数学公式（一般英文单词、题目名、算法名、人名等）不应使用 LaTeX）。
:::

~~自认为码风良好~~

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
int p,b,n,m,ans=1e9+10;
int dp[1<<17];
bool vis[20][20];
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>p>>b>>n>>m;
    if(p>n){
        cout<<"Yes";
        return 0;
    }
    memset(dp,0x3f,sizeof(dp));
    for(int i=1;i<=m;i++){
        int l,r;
        cin>>l>>r;
        l--;
        vis[l][r]=vis[r][l]=1;
    }
    dp[0]=0;
    for(int i=0;i<(1<<(n+1))-1;i++){
        if(dp[i]>1)continue;//如果 i 不是独立集，再加上 j 这个点也不会是独立集
        for(int j=0;j<=n;j++){
            if(i&(1<<j))continue;
            bool f=1;
            for(int k=0;k<=n;k++){
                if(k!=j&&(i&(1<<k))&&vis[j][k])f=0;//j 跟 i 里面的点有没有连边
            }
            if(f)dp[i^(1<<j)]=1;//没有就是 1
        }
    }
    for(int i=1;i<1<<(n+1);i++){
        for(int j=i;j;j=(j-1)&i){
            dp[i]=min(dp[i],dp[i^j]+dp[j]);//计算颜色数量
        }
    }
    cout<<(dp[(1<<(n+1))-1]<=p?"Yes":"No");
    return 0;
}
```

有不懂的来找我！

---

### 题解 6：题解：AT_arc171_d [ARC171D] Rolling Hash

- 作者：Tomwsc（UID 1418967）
- 发布时间：2026-11-03 15:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bkpx0e7a

有一个观察，$B$ 是不重要的。因为 $(B, P)=1$ 所以 $B^{-1}\pmod P$ 一定存在。故我们可以直接将 $A_iB_{n-i}$ 视作整体，只要整体存在，就一定存在合法 $A_i$。

同时，注意到 $P>n$ 时显然存在解，可以先将其判掉。

对于区间和限制，套路地将其转化成前缀和，然后变成 $s_r-s_{l-1}\neq 0$。放到图上观察，即图上 $P$ 染色，且相邻节点不同色。

对于这类 $P$ 染色问题，将其转化成将图分割成 $P$ 个独立集，然后用状压求解。状态定义为，覆盖 $mask$ 这个点集所需要的最少颜色。求解过程中只需要枚举子集，因此时间复杂度 $\mathcal O(3^n)$。

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ld = long double;
using ull = unsigned long long;
using uint = unsigned int;
using i128 = __int128;

using PII = pair<int, int>;
using PLL = pair<ll, ll>;

#define fi first
#define se second

#define rep(i, j, k) for (int i = (j); i < (k); i++)
#define rrep(i, j, k) for (int i = (j); i > (k); i--)
#define _rep(i, j, k, l) for (int i = (j); i < k; i += l)
#define _rrep(i, j, k, l) for (int i = (j); i > k; i -= l)
#define __rep(i, j, k) for (int i = (j); i <= (k); i++)
#define __rrep(i, j, k) for (int i = (j); i >= (k); i--)
#define ___rep(i, j, k, l) for (int i = (j); i <= k; i += l)
#define ___rrep(i, j, k, l) for (int i = (j); i >= k; i -= l) 

constexpr ll inf = (1ll << 62);
constexpr int N = 2e5 + 10;

template <typename T> void chkmax(T& a, T b) { a = max(a, b); }
template <typename T> void chkmin(T& a, T b) { a = min(a, b); }

void solve() {
	int p, b, n, m;
	cin >> p >> b >> n >> m;
	vector<PII> seg(m);
	rep(i, 0, m) {
		cin >> seg[i].fi >> seg[i].se;
		seg[i].fi--;
	}
	n++;
	if (p >= n + 1) {
		cout << "Yes\n";
		return;
	}

	vector<int> dep(1 << n, 1), f(1 << n, INT_MAX);
	rep(i, 0, m) {
		int x = 1 << seg[i].fi, y = 1 << seg[i].se;
		rep(mask, 0, 1 << n) {
			if ((x & mask) && (y & mask)) {
				dep[mask] = 0;
			}
		}
	}

	rep(mask, 0, 1 << n) {
		if (dep[mask]) f[mask] = 1;
		for (int sub = mask; sub; sub = mask & (sub - 1)) {
			if (dep[sub]) {
				chkmin(f[mask], f[sub ^ mask] + 1);
			}
		}
	}

	cout << (f[(1 << n) - 1] <= p ? "Yes" : "No") << "\n";
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	int t = 1;
	// cin >> t;
	while (t--) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 7：题解：AT_arc171_d [ARC171D] Rolling Hash

- 作者：koukou（UID 1025097）
- 发布时间：2026-06-02 16:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/c34ipszm

根本不用 dp。

定义前缀哈希 $S_i = \operatorname{hash}(A[1..i]) = \sum_{k=1}^i A_k \cdot B^{i-k} \bmod P$，特别地 $S_0 = 0$。

区间 $[l, r]$ 的哈希值为：

$$
\operatorname{hash}(A[l..r]) = \frac{S_r - S_{l-1} \cdot B^{r-l+1}}{B^{l-1}} \bmod P
$$

要求 $\operatorname{hash}(A[l..r]) \neq 0$，即 $S_r \neq S_{l-1} \cdot B^{r-l+1} \pmod P$。

两边同乘 $B^{-r}$（$B$ 在模 $P$ 下有逆元），令 $T_i = S_i \cdot B^{-i} \bmod P$，则条件变为：

$$
T_r \neq T_{l-1} \pmod P
$$

问题转化为：有 $n+1$ 个点（编号 $0$ 到 $n$），每个点需要赋一个 $[0, P-1]$ 中的值，给定 $m$ 条边 $(l-1, r)$，要求每条边两端点的值不同。问是否存在合法赋值。

看到大家都用的 dp，但是我不理解。直接 dfs 一遍就可以了啊。

若 $P \ge n+1$，颜色数不少于点数，直接给每个点赋不同颜色即可，必定有解。

否则 $P \le n \le 16$，点数 $V = n+1 \le 17$。直接 dfs 回溯染色。设 $col[u]$ 表示点 $u$ 的颜色，$used$ 表示当前已经使用了 $0$ 到 $used-1$ 这些颜色。对于当前点 $u$，枚举它的颜色：

- 由于新颜色选哪种效果相同，因此只需尝试已有的 $used$ 种颜色和一种新颜色。
- 即每点最多尝试 $\min(used+1, P)$ 种颜色。

判断合法后递归下一层。因为增加了剪枝，所以实际状态数很少，足以通过。

::::success[代码]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll P, B;
int n, m;
int g[20], col[20];
bool dfs(int u, int used)
{
    if(u == n + 1) return 1;
    int f = 0;
    for(int v = 0; v < u; v++)
    {
        if(g[u] >> v & 1) f |= 1 << col[v];
    }
    for(int c = 0; c < min(used + 1, (int)P); c++)
    {
        if(f >> c & 1) continue;
        col[u] = c;
        if(dfs(u + 1, max(used, c + 1))) return 1;
    }
    return 0;
}
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
//  freopen(".in", "r", stdin);
//  freopen(".out", "w", stdout);
    cin >> P >> B >> n >> m;
    if(P >= n + 1)
    {
        cout << "Yes";
        return 0;
    }
    for(int i = 1; i <= m; i++)
    {
        int l, r; 
		cin >> l >> r;
        int u = l - 1, v = r;
        g[u] |= 1 << v;
        g[v] |= 1 << u;
    }
    memset(col, -1, sizeof col);
    if(dfs(0, 0)) cout << "Yes";
    else cout << "No";
    return 0;
}
```
::::

---

### 题解 8：题解：AT_arc171_d [ARC171D] Rolling Hash

- 作者：FS_NEO（UID 537654）
- 发布时间：2025-09-28 19:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0l7x29b9

思维题，被创飞了/ll

区间不好处理，先转换成两点差分。考虑反向序列 hash，则原区间答案 $\times{B^{len}}$ 就是后缀 hash 的差分结果。由于 $B \perp P$，则只有可能是原区间值为 $0$ 导致答案是 $0$。同时，由于互质，任何后缀哈希值 $[0,P-1]$ 都可以被构造出来。

于是我们将问题转换，现有 $n+1$ 个点，每次约束就对 $l,r+1$ 连边，要求每条边两侧的点颜色都不能相同，求出至少多少种颜色才能将图染完。若答案 $\le P$ 则有解。SOS 一下独立集再枚举子集 DP 即可。

Code:

```cpp
/*

		2025.9.27

  * Happy Zenith Noises *

*/
#include<bits/stdc++.h>
#define fi first
#define se second
#define pb push_back
#define RG register
using namespace std;
typedef pair<int,int>P;
typedef pair<int,P>PP;
typedef unordered_map<int,int>ump;
const int MAXN=2000005;
int n,m,b,p,f[MAXN],g[MAXN];
signed main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	cin>>p>>b>>n>>m;memset(f,0x3f,sizeof(f));
	for(int i=1,l,r;i<=m;i++)cin>>l>>r,r++,g[(1<<l-1)+(1<<r-1)]++;
	for(int i=1;i<=n+1;i++)for(int j=0;j<(1<<n+1);j++)if(j&(1<<i-1))g[j]|=g[j^(1<<i-1)];f[0]=0;
	for(int i=0;i<(1<<n+1);i++)for(int j=i;j;j=(j-1)&i)if(g[j]==0)f[i]=min(f[i],f[i^j]+1);
	if(f[(1<<n+1)-1]<=p)cout<<"Yes";else cout<<"No";
	return 0;
}
```

---

### 题解 9：ARC171D 题解

- 作者：XYQ_102（UID 712337）
- 发布时间：2024-08-02 21:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6anhbqky

## 思路

不妨把原式书写为：

$$\displaystyle\mathrm{hash}(X)=\left(\sum_{i=1}^n x_i B^{i}\right)\bmod P$$

由对称性可知这样是等价的。

这样一来，区间的哈希值就等于 $(h_r - h_{l - 1}) / {B^{r - l + 1}}$，这意味着题目中给定的若干条约束等价于 $h_r\ne h_{l - 1}$。

这种关系可以从图论的角度思考，建图之后我们需要解决这个子问题：

给定一张无向图，请判断是否存在一种染色方案使得所有相邻的点颜色不同，且颜色数 $\le P$。

这个是经典问题，可以用状压解决，具体而言，$f_s$ 表示已经对 $s$ 集合染色，最少颜色数，可以枚举子集，并且子集的点两两无边，转移。

时间复杂度：$\Theta(3^n)$。
## 代码
```cpp
#include <algorithm>
#include <cstring>
#include <iostream>
#include <queue>
// #define int long long
using namespace std;
const int N = 17;

int n, m, p;
int b[N], f[(1 << N)], disj[(1 << N)];

signed main() {
    ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
    cin >> p >> n >> n >> m;
    for(int i = 1, l, r; i <= m; i ++) {
        cin >> l >> r;
        b[l - 1] |= (1 << r), b[r] |= (1 << (l - 1));
    }
    n ++;
    for(int s = 0; s < (1 << n); s ++) {
        disj[s] = 1;
        for(int i = 0; i < n; i ++)
            if(s >> i & 1) if(s & b[i]) {
                disj[s] = 0;
                break;
            }
    }
    memset(f, 0x3f, sizeof f), f[0] = 0;
    for(int s = 0; s < (1 << n); s ++)
        for(int t = s; t; t = (t - 1) & s)
            if(disj[t]) f[s] = min(f[s], f[t ^ s] + 1);
    cout << (f[(1 << n) - 1] <= p ? "Yes" : "No") << '\n';

    return 0;
}
```

---

