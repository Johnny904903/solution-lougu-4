# AT_abc199_f [ABC199F] Graph Smoothing

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc199_f

## 题目描述

有一个包含 $N$ 个顶点和 $M$ 条边的简单无向图。顶点编号为 $1$ 到 $N$，边编号为 $1$ 到 $M$。  
第 $i$ 条边连接顶点 $X_i$ 和顶点 $Y_i$。此外，顶点 $i$ 上最初写有整数 $A_i$。  
你需要进行 $K$ 次如下操作：

- 从 $M$ 条边中，等概率且相互独立地随机选择一条边。记该边连接的两个顶点上写的数的平均值为 $x$，然后将这两个顶点上的数都替换为 $x$。

请你求出每个顶点 $i$ 在 $K$ 次操作后所写数字的期望值，并按照注释中的要求对 $10^9+7$ 取模输出。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $M$ $K$  
> $A_1$ $A_2$ $A_3$ $\dots$ $A_N$  
> $X_1$ $Y_1$  
> $X_2$ $Y_2$  
> $X_3$ $Y_3$  
> $\vdots$  
> $X_M$ $Y_M$

## 输出格式

请输出 $N$ 行。  
第 $i$ 行输出第 $i$ 个顶点在 $K$ 次操作后所写数字的期望值，按照注释中的要求对 $10^9+7$ 取模输出。

## 样例

### 样例输入 #1

```text
3 2 1
3 1 5
1 2
1 3
```

### 样例输出 #1

```text
3
500000005
500000008
```

### 样例输入 #2

```text
3 2 2
12 48 36
1 2
1 3
```

### 样例输出 #2

```text
750000036
36
250000031
```

### 样例输入 #3

```text
4 5 1000
578 173 489 910
1 2
2 3
3 4
4 1
1 3
```

### 样例输出 #3

```text
201113830
45921509
67803140
685163678
```

## 提示

### 注释

输出有理数时，首先将其表示为分数 $\frac{y}{x}$，其中 $x, y$ 为整数，且 $x$ 不能被 $10^9+7$ 整除（在本题的约束下总能做到）。  
然后，输出唯一满足 $0 \leq z \leq 10^9+6$ 且 $xz \equiv y \pmod{10^9+7}$ 的整数 $z$。

### 约束条件

- $2 \leq N \leq 100$
- $1 \leq M \leq \frac{N(N-1)}{2}$
- $0 \leq K \leq 10^9$
- $0 \leq A_i \leq 10^9$
- $1 \leq X_i \leq N$
- $1 \leq Y_i \leq N$
- 给定的图是简单图
- 输入中的所有值均为整数

### 样例解释 1

- 若唯一的一次操作选择了第 $1$ 条边：顶点 $1, 2, 3$ 上的数分别变为 $2, 2, 5$  
- 若唯一的一次操作选择了第 $2$ 条边：顶点 $1, 2, 3$ 上的数分别变为 $4, 1, 4$  
因此，操作后顶点 $1, 2, 3$ 上的数的期望值分别为 $3, \frac{3}{2}, \frac{9}{2}$。  
将其按注释中的方式转化为 $10^9+7$ 下的表达，分别为 $3, 500000005, 500000008$。

### 样例解释 2

- 第 $1$ 次操作选择第 $1$ 条边时，顶点 $1, 2, 3$ 上的数分别为 $30, 30, 36$
- 第 $2$ 次操作选择第 $1$ 条边时，顶点 $1, 2, 3$ 上的数分别为 $30, 30, 36$
- 第 $2$ 次操作选择第 $2$ 条边时，顶点 $1, 2, 3$ 上的数分别为 $33, 30, 33$
- 第 $1$ 次操作选择第 $2$ 条边时，顶点 $1, 2, 3$ 上的数分别为 $24, 48, 24$
- 第 $2$ 次操作选择第 $1$ 条边时，顶点 $1, 2, 3$ 上的数分别为 $36, 36, 24$
- 第 $2$ 次操作选择第 $2$ 条边时，顶点 $1, 2, 3$ 上的数分别为 $24, 48, 24$
这 $4$ 种情况各以 $\frac{1}{4}$ 的概率发生，因此最终顶点 $1, 2, 3$ 上的数的期望值分别为 $\frac{123}{4}, \frac{144}{4}(=36), \frac{117}{4}$。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解 [ABC199F] Graph Smoothing（中文/English）

- 作者：rui_er（UID 122461）
- 发布时间：2024-08-28 11:15
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/5jmjsnen

本题解提供英文版，位于示例代码之后。

English version of this editorial is provided after the sample code.

设行向量：

$$
A^{(k)}=
\begin{bmatrix}
a_1^{(k)} & a_2^{(k)} & \cdots & a_n^{(k)}
\end{bmatrix}
$$

表示 $k$ 次操作后每个节点点权的期望。特别地，$A^{(0)}$ 表示初始时每个节点的点权。我们希望找出 $A^{(k)}$ 间的递推关系 $A^{(k)}=A^{(k-1)}M$，利用矩阵快速幂解决问题。

设 $d_u$ 表示节点 $u$ 的度数。一轮操作中，$u$ 作为被选中的边的两个端点之一的概率为 $\frac{d_u}{m}$，此时节点 $u$ 的点权被与另一端点的点权取平均，否则节点 $u$ 的点权不变。因此，有 $M_{u,u}=1-\frac{d_u}{2m}$。考察与 $u$ 邻接的每个点 $v$，被选中的边恰为 $(u,v)$ 的概率为 $\frac{1}{m}$，此时由于取平均，$u$ 点权的一半被贡献给 $v$。因此，有 $M_{u,v}=\frac{1}{2m}$。

已知 $A^{(0)}$ 和 $M$，容易通过矩阵快速幂求出 $A^{(k)}$，即可得到答案。

时间复杂度 $O(n^3\log k)$。

示例代码 / Sample code:

```cpp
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

template<typename T> void chkmin(T& x, T y) {if(y < x) x = y;}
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

const int N = 105, mod = 1e9 + 7;
typedef Modint<mod> mint;

int n, m, k;
mint a[N], deg[N];
vector<int> e[N];

struct Matrix {
    mint mat[N][N];
    Matrix() {rep(i, 1, n) rep(j, 1, n) mat[i][j] = 0;}
    friend Matrix operator*(const Matrix& a, const Matrix& b) {
        Matrix c;
        rep(i, 1, n) rep(j, 1, n) rep(k, 1, n) c.mat[i][j] += a.mat[i][k] * b.mat[k][j];
        return c;
    }
    friend Matrix& operator*=(Matrix& a, const Matrix& b) {
        return a = a * b;
    }
    friend Matrix operator^(Matrix a, int k) {
        Matrix r;
        rep(i, 1, n) r.mat[i][i] = 1;
        for(; k; k >>= 1, a *= a) if(k & 1) r *= a;
        return r;
    }
    friend Matrix& operator^=(Matrix& a, int k) {
        return a = a ^ k;
    }
}M;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);
    cin >> n >> m >> k;
    rep(u, 1, n) cin >> a[u];
    rep(i, 1, m) {
        int u, v;
        cin >> u >> v;
        ++deg[u]; ++deg[v];
        e[u].push_back(v);
        e[v].push_back(u);
    }
    rep(u, 1, n) {
        M.mat[u][u] = 1 - deg[u] / (m * 2);
        for(int v : e[u]) M.mat[u][v] = ~mint(m * 2);
    }
    M ^= k;
    rep(v, 1, n) {
        mint ans = 0;
        rep(u, 1, n) ans += a[u] * M.mat[u][v];
        cout << ans << endl;
    }
    return 0;
}
```

Let the row vector be defined as:

$$
A^{(k)}=
\begin{bmatrix}
a_1^{(k)} & a_2^{(k)} & \cdots & a_n^{(k)}
\end{bmatrix}
$$

where $A^{(k)}$ represents the expected value of each vertex's weight after $k$ operations. Specifically, $A^{(0)}$ represents the initial weights of each vertex. We aim to find the recurrence relation between $A^{(k)}$ and $A^{(k-1)}$ such that $A^{(k)}=A^{(k-1)}M$, and solve the problem using matrix exponentiation.

Let $d_u$ denote the degree of vertex $u$. During one operation, the probability that the selected edge is adjacent to vertex $u$ is $\frac{d_u}{m}$. In this case, the weight of vertex $u$ is averaged with that of the other vertex connected by the edge; otherwise, the weight of vertex $u$ remains unchanged. Therefore, we have $M_{u,u}=1-\frac{d_u}{2m}$. Now, consider each adjacent vertex $v$ of $u$. The probability that the selected edge is exactly $(u,v)$ is $\frac{1}{m}$, and in this case, half of $u$'s weight is contributed to $v$ due to averaging. Therefore, we have $M_{u,v}=\frac{1}{2m}$.

Given $A^{(0)}$ and $M$, $A^{(k)}$ can be easily computed using matrix exponentiation, thus yielding the answer.

The time complexity is $O(n^3\log k)$.

---

### 题解 2：AT_abc199_f [ABC199F] Graph Smoothing 题解

- 作者：Eibon（UID 612412）
- 发布时间：2024-09-18 15:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/atlh4bi0

概率 dp，考虑设 $f_{u,i}$ 表示节点 $u$ 在 $i$ 次操作之后的期望权值。

设 $d_{u}$ 表示点 $u$ 的度数。

则

$$f_{u,i}=\left(\sum \dfrac{1}{m} \times\dfrac{f_{u,i-1}+f_{v,i-1}}{2}\right)+\left(1-\dfrac{d_{u}}{m}\right)\times f_{u,i-1}$$ 

表示该点被选中以及没有选中的情况。

因为 $\sum \frac{1}{m}=\frac{d_{u}}{m}$。

所以原式可化简为

$$f_{u,i}=\left(1-\dfrac{d_{u}}{2\times m}\right)\times f_{u,i-1}+\left(\sum \dfrac{1}{2\times m} \times f_{v,i-1}\right)$$

考虑使用矩阵快速幂进行加速。

则 $a_{i,i}=1-\dfrac{d_{u}}{2\times m}$，$a_{i,j}=\dfrac{1}{2\times m}$。

将初始序列也当做矩阵，与最后转移矩阵相乘即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=100+5;
const int mod=1e9+7;
int T=1,n,m,k;
int a[maxn],ru[maxn];
struct mul
{
	int n,m,mp[105][105];
	mul()
	{
		n=m=0;
		memset(mp,0,sizeof mp);
	}
	mul(int x,int y)
	{
		n=x,m=y;
		memset(mp,0,sizeof mp);
	}
};
mul c;
mul operator * (const mul &a,const mul &b)
{
	c=mul(a.n,b.m);
	for(int i=1;i<=a.n;i++){
		for(int j=1;j<=b.m;j++){
			for(int k=1;k<=a.m;k++){
				c.mp[i][j]+=a.mp[i][k]*b.mp[k][j]%mod;
				c.mp[i][j]%=mod;
			}
		}
	}
	return c;
}
mul init(mul a)
{
	for(int i=1;i<=n;i++){
		a.mp[i][i]=1;
	}
	return a;
}
mul power(mul a,int b)
{
	mul res(n,n);
	res=init(res);
	while(b){
		if(b&1){
			res=res*a;
		}
		a=a*a;
		b>>=1;
	}
	return res;
}
int power(int a,int b)
{
	int res=1;
	while(b){
		if(b&1){
			res=res*a%mod;
		}
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
void solve()
{
	scanf("%lld%lld%lld",&n,&m,&k);
	mul a(n,n),res(n,n);
	for(int i=1;i<=n;i++){
		scanf("%lld",&a.mp[1][i]);
	}
	int inv=power(m*2%mod,mod-2);
	for(int i=1;i<=m;i++){
		int u,v;
		scanf("%lld%lld",&u,&v);
		ru[u]++;ru[v]++;
		res.mp[u][v]=res.mp[v][u]=inv;
	}
	for(int i=1;i<=n;i++){
		res.mp[i][i]=(1-inv*ru[i]%mod+mod)%mod;
	}
	res=a*power(res,k);
	for(int i=1;i<=n;i++){
		printf("%lld\n",res.mp[1][i]);
	}
}
signed main()
{
//	freopen("1.in","r",stdin);
//	freopen("1.out","w",stdout);
	//scanf("%lld",&T);
	while(T--){
		solve();
	}
	return 0;
}
//dyyyyds
```

---

### 题解 3：ABC199F 题解

- 作者：Register_int（UID 406941）
- 发布时间：2023-01-31 22:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z10fp27i

根据期望线性性，我们可以搞出转移矩阵 $A$ 表示进行一次操作后每个点的数值期望，完了直接快速幂。

接下来构造转移矩阵。设点 $i$ 的度数为 $d_i$，则一次操作影响该点的概率为 $\dfrac{d_i}m$。与周围其他点取平均时会使 $a_i\rightarrow\dfrac{a_i}2$，所以 $A_{i,i}=1-\dfrac{d_i}{2m}$。而对于该点连接的点 $j$，选到边 $(i,j)$ 的概率均为 $\dfrac1m$，选到 $(i,j)$ 会使 $a_i\rightarrow a_i+\dfrac{a_j}2$，所以 $A_{i,j}=\dfrac1{2m}$。

那么转移矩阵就构造完了，直接快速幂即可，复杂度 $O(n^3\log k)$。

# AC 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 1e2 + 10;
const int mod = 1e9 + 7;

inline 
ll qpow(ll b, ll p) {
	ll res = 1;
	while (p) {
		if (p & 1) res = res * b % mod;
		b = b * b % mod, p >>= 1;
	}
	return res;
}

struct matrix {
	
	int n; ll a[MAXN][MAXN];
	
	matrix() { memset(a, 0, sizeof a); }
	
	matrix(int n, ll k = 0) : n(n) {
		memset(a, 0, sizeof a);
		for (int i = 1; i <= n; i++) a[i][i] = k;
	}
	
	matrix operator * (const matrix &rhs) const {
		matrix res(n);
		for (int k = 1; k <= n; k++) {
			for (int j = 1; j <= n; j++) {
				for (int i = 1; i <= n; i++) res.a[i][j] = (res.a[i][j] + a[i][k] * rhs.a[k][j]) % mod;
			}
		}
		return res;
	}
	
	ll *operator [] (const int k) { return a[k]; }
	
	void print() {
		for (int i = 1; i <= n; i++) {
			for (int j = 1; j <= n; j++) printf("%lld ", a[i][j]); puts("");
		}
		puts("");
	}
} base, a;

inline 
matrix qpow(matrix b, int p) {
	matrix res(b.n, 1);
	while (p) {
		if (p & 1) res = res * b;
		b = b * b, p >>= 1;
	}
	return res;
}

int n, m, k, d[MAXN]; ll p;

int main() {
	scanf("%d%d%d", &n, &m, &k), p = qpow(m << 1, mod - 2), a = base = n;
	for (int i = 1; i <= n; i++) scanf("%lld", &a[1][i]);
	for (int i = 1, u, v; i <= m; i++) scanf("%d%d", &u, &v), d[u]++, d[v]++, base[u][v] = base[v][u] = p;
	for (int i = 1; i <= n; i++) base[i][i] = mod + 1 - d[i] * p % mod; a = a * qpow(base, k);
	for (int i = 1; i <= n; i++) printf("%lld\n", a[1][i]);
}
```

---

### 题解 4：题解：AT_abc199_f [ABC199F] Graph Smoothing

- 作者：fallstars（UID 1375025）
- 发布时间：2025-12-11 19:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bfrrr7bc

我们先设计动态转移方程。设 $a_{i,j}$ 表示 $i$ 次操作后第 $j$ 个点的期望权值，$du_i$ 表示第 $i$ 个点的度数。如果第 $i$ 次选中的边连接了第 $j$ 个点，则它的期望权值为

$$a_{i,j} = \sum (a_{i - 1,j} + a_{i - 1,x}) \div 2 \times (du_j \div m) \text{.}$$

$x$ 表示与 $j$ 相连的点。

如果没有选中，则它的期望权值为

$$a_{i,j} = a_{i - 1,j} \times (1 - du_j \div m) \text{.}$$

相加得到动态转移方程

$$a_{i,j} = a_{i - 1,j} \times \frac{du_j}{m \times 2} + \sum a_{i - 1,x} \times \frac{du_j}{m \times 2} \text{.}$$

根据费马小定理，$x \div (m \times 2) \bmod 1000000007 = x \times m^{1000000007 - 2} \bmod 1000000007$，于是可以处理取模。

可以解决 $k$ 较小的情况，打出暴力代码，时间复杂度 $O(n^2k)$。

```cpp
#include<iostream>
#include<vector>
#include<algorithm>
#define int long long
using namespace std;
int n,m,k;
int a[10002][102];
int du[102];
vector <int> pict[102];
int quick_pow(int a,int b)
{
    int ans = 1;
    while(b)
    {
        if(b % 2) ans *= a;
        a *= a;
        b /= 2;
        a %= 1000000007;
        ans %= 1000000007;
    }
    return ans;
}
int moddiv(int a,int b)
{
    int now = __gcd(a,b);
    a /= now,b /= now;
    return a * quick_pow(b,1000000005) % 1000000007;
}
signed main()
{
    cin >> n >> m >> k;
    for(int i = 1;i <= n;i++) cin >> a[0][i];
    for(int i = 1;i <= m;i++)
    {
        int a,b;
        cin >> a >> b;
        pict[a].push_back(b);
        pict[b].push_back(a);
        du[a]++;
        du[b]++;
    }
    for(int t = 1;t <= k;t++)
    {
        for(int i = 1;i <= n;i++)
        {
            for(auto x : pict[i])
            {
                a[t][i] += moddiv(a[t - 1][x],m * 2);
            }
            a[t][i] += (1000000008 - moddiv(du[i],m * 2)) % 1000000007 * a[t - 1][i];
            a[t][i] %= 1000000007;
        }
    }
    for(int i = 1;i <= n;i++) cout << a[k][i] << '\n';
}
```

仍然无法通过，考虑优化。

前置知识：矩阵乘法。

$A =  \begin{bmatrix} a_1 & a_2 & a_3 \\ a_4 & a_5 & a_6\end{bmatrix}$

这样的结构叫做矩阵，大小为 $n \times m$。

我们把矩阵 $A$ 和大小为 $a \times b$ 矩阵 $B$ 相乘，仅当 $m = a$ 时它们可以相乘。

得到新矩阵 $C$，大小为 $n \times b$，$C_{i,j} = \sum A_{i,x} \times B_{x,j}$。

容易知道当 $n = m$ 时，矩阵 $A$ 可以自乘，这叫做矩阵幂。因为矩阵乘法满足结合律，所以我们只需要重载运算符，然后当做普通快速幂算即可。

注意 $A^0$ 为单位矩阵，它主对角线上的点都为 $1$，即

$A^0_{i,j} = \begin{cases}
1 (i = j)\\
0 (i \ne j)
\end{cases}$

模版

```cpp
class matrix
{
    int num[102][102];
    int weigh,length;
    public:
        int x()
        {
            return weigh;
        }
        int y()
        {
            return length;
        }
        void sets(int a,int b)
        {
            weigh = a;
            length = b;
            return;
        }
        void reset()
        {
            for(int i = 1;i <= x();i++)
            {
                for(int j = 1;j <= y();j++)
                {
                    num[i][j] = (i == j);
                }
            }
            return;
        }
        int get(int x,int y)
        {
            return num[x][y];
        }
        void change(int x,int y,int z)
        {
            num[x][y] = z;
            return;
        }
        void operator = (matrix to)
        {
            for(int i = 1;i <= x();i++)
            {
                for(int j = 1;j <= y();j++)
                {
                    num[i][j] = to.get(i,j);
                }
            }
        }
        matrix operator % (int mod) const
        {
            matrix temp;
            temp.sets(x(),y());
            for(int i = 1;i <= x();i++)
            {
                for(int j = 1;j <= y();j++)
                {
                    temp.change(i,j,num[i][j] % mod);
                }
            }
            return temp;
        }
        matrix operator * (matrix multi) const//重点
        {
            matrix temp;
            temp.sets(x(),multi.y());
            for(int i = 1;i <= x();i++)
            {
                for(int j = 1;j <= multi.y();j++)
                {
                    int ans = 0;
                    for(int k = 1;k <= y();k++)
                    {
                        ans += num[i][k] * multi.get(k,j);
                        ans %= mod;
                    }
                    temp.change(i,j,ans);
                }
            }
            return temp;
        }
};
matrix matrix_pow(matrix base,int p)
{
    matrix temp;
    temp.sets(base.x(),base.y());
    temp.reset();
    while(p)
    {
        if(p % 2) temp = temp * base;
        base = base * base;
        p /= 2;
        temp = temp % mod;
        base = base % mod;
    }
    return temp;
}
```

这和这道题有啥关系呢？

我们一次操作选到点 $i$ 的概率为 $du_i \div m$，这时点 $i$ 的权值会被分走一半。而对于边的另一个端点 $j$，它的权值会加上点 $i$ 权值的一半。我们假设 $A_{1,i}$ 表示第 $i$ 个点操作后的期望权值与与原权值的比，则 $A_{i,i} = 1 - \frac{du_i}{m \times 2}$，$A_{i,j} = \frac{1}{m \times 2}$。

矩阵快速幂可以快速求解。然后把原来的权值当做一个矩阵，和答案矩阵相乘可得解。

代码加上模版略显臃肿，见谅。

```cpp
#include<iostream>
#include<vector>
#include<algorithm>
#define int long long
using namespace std;
int n,m,k;
int du[102];
const int mod = 1000000007;
vector <int> pict[102];
class matrix
{
    int num[102][102];
    int weigh,length;
    public:
        int x()
        {
            return weigh;
        }
        int y()
        {
            return length;
        }
        void sets(int a,int b)
        {
            weigh = a;
            length = b;
            return;
        }
        void reset()
        {
            for(int i = 1;i <= x();i++)
            {
                for(int j = 1;j <= y();j++)
                {
                    num[i][j] = (i == j);
                }
            }
            return;
        }
        int get(int x,int y)
        {
            return num[x][y];
        }
        void change(int x,int y,int z)
        {
            num[x][y] = z;
            return;
        }
        void operator = (matrix to)
        {
            for(int i = 1;i <= x();i++)
            {
                for(int j = 1;j <= y();j++)
                {
                    num[i][j] = to.get(i,j);
                }
            }
        }
        matrix operator % (int mod)
        {
            matrix temp;
            temp.sets(x(),y());
            for(int i = 1;i <= x();i++)
            {
                for(int j = 1;j <= y();j++)
                {
                    temp.change(i,j,num[i][j] % mod);
                }
            }
            return temp;
        }
        matrix operator * (matrix multi)
        {
            matrix temp;
            temp.sets(x(),multi.y());
            for(int i = 1;i <= x();i++)
            {
                for(int j = 1;j <= multi.y();j++)
                {
                    int ans = 0;
                    for(int k = 1;k <= y();k++)
                    {
                        ans += num[i][k] * multi.get(k,j);
                        ans %= mod;
                    }
                    temp.change(i,j,ans);
                }
            }
            return temp;
        }
}a,ans;
matrix matrix_pow(matrix base,int p)
{
    matrix temp;
    temp.sets(base.x(),base.y());
    temp.reset();
    while(p)
    {
        if(p % 2) temp = temp * base;
        base = base * base;
        p /= 2;
        temp = temp % mod;
        base = base % mod;
    }
    return temp;
}
int quick_pow(int a,int b)
{
    int ans = 1;
    while(b)
    {
        if(b % 2) ans *= a;
        a *= a;
        b /= 2;
        a %= mod;
        ans %= mod;
    }
    return ans;
}
signed main()
{
    cin >> n >> m >> k;
    ans.reset();
    a.reset();
    ans.sets(n,n);
    a.sets(n,n);
    int inv = quick_pow(m * 2,mod - 2);
    for(int i = 1;i <= n;i++)
    {
        int x;
        cin >> x;
        a.change(1,i,x);
    }
    for(int i = 1;i <= m;i++)
    {
        int a,b;
        cin >> a >> b;
        pict[a].push_back(b);
        pict[b].push_back(a);
        du[a]++;
        du[b]++;
        ans.change(a,b,inv);
        ans.change(b,a,inv);
    }
    for(int i = 1;i <= n;i++)
    {
        ans.change(i,i,(1 - du[i] * inv % mod + mod) % mod);
    }
    ans = a * matrix_pow(ans,k);
    for(int i = 1;i <= n;i++) cout << ans.get(1,i) << '\n';
}
```

---

### 题解 5：题解：AT_abc199_f [ABC199F] Graph Smoothing

- 作者：_zhuhy_（UID 572805）
- 发布时间：2026-07-16 11:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7i99on0h

### [[ABC199F] Graph Smoothing](https://www.luogu.com.cn/problem/AT_abc199_f)
> 给定一个包含 $n$ 个顶点和 $m$ 条边的简单无向图，需要进行 $k$ 次操作，每次操作在 $m$ 条边中，等概率且相互独立地随机选择一条边，假设是 $(x,y)$，则修改 $a_x$ 和 $a_y$ 使得 $a_x'=a_y' = \frac{a_x+a_y}{2}$。
> 对于每个节点 $x$ 求期望。

定义状态 $f_{u,i}$ 表示节点 $u$ 在第 $i$ 次操作后的值。

初始状态：$f_{u,0} = a_u$。

转移：
$$f_{u,i} = (\sum_{v \in e_u} \frac{1}{m} \frac{f_{u,i-1}+f_{v,i-1}}{2}) + \frac{m-|e_u|}{m}f_{u,i-1}$$

考虑化简：
$$f_{u,i} = \frac{2m-|e_u|}{2m} f_{u,i-1} + \sum_{v\in e_u}\frac{1}{2m} f_{v,i-1}$$

根据数据范围 $k \leq 10^9$，直接转移显然是不行的，不难想到需要矩阵快速幂优化。

时间复杂度：$\mathcal{O(n^3 \log_2 k)}$。

```cpp
#include<bits/stdc++.h>
#define ll long long

using namespace std;

const int N = 105,mod = 1e9+7;

int n,m,k;
int a[N];
vector<int> e[N];

struct matrix {
	int r,c;
	ll dat[N][N];
	
	matrix(int n,int m,bool tmp) {
		r=n,c=m;
		memset(dat,0,sizeof(dat));
		if(tmp) {
			for(int i=0;i<r;i++)
				dat[i][i]=1;
		}
	}
	matrix operator *(const matrix &b) {
		matrix t(r,b.c,0);
		for(int i=0;i<r;i++) {
			for(int j=0;j<b.c;j++) {
				for(int k=0;k<c;k++) 
					t.dat[i][j]=(t.dat[i][j]+dat[i][k]*b.dat[k][j]%mod)%mod;
			}
		}
		return t;
	}
};

matrix qpow(matrix a,ll b) {
	matrix res(a.r,a.c,1);
	while(b) {
		if(b&1)res=res*a;
		a=a*a;
		b>>=1;
	}
	return res;
}

ll qpow(ll a,ll b) {
	ll res=1;
	while(b) {
		if(b&1)res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
} 
int main() {
	cin>>n>>m>>k;
	 
	for(int i=0;i<n;i++)
		cin>>a[i];
	
	for(int i=1;i<=m;i++) {
		int u,v;
		cin>>u>>v;
		--u,--v;
		e[u].push_back(v);
		e[v].push_back(u);
	}
	
	matrix b(1,n,0);
	matrix ml(n,n,0);
	for(int i=0;i<n;i++) 
		b.dat[0][i]=a[i];
	
	for(int i=0;i<n;i++) {
		int d=e[i].size();
		ml.dat[i][i]=(2*m-d)*qpow(2*m%mod,mod-2)%mod;
		for(int v:e[i]) 
			ml.dat[v][i]=qpow(2*m%mod,mod-2);
	}
	
	matrix ans(1,n,0);
	ans=b*qpow(ml,k);
	
	for(int i=0;i<n;i++)
		cout<<ans.dat[0][i]<<"\n";
	return 0;
}
```

---

