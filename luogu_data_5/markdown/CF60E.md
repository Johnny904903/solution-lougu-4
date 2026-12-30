# CF60E Mushroom Gnomes

- 难度：提高+/省选−（difficulty=5）
- 标签：矩阵加速
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF60E

## 题目描述

很久以前，在蘑菇森林的灌木丛中生活着蘑菇地精。它们以神奇的蘑菇而在邻居中闻名。它们的神奇特性使得它们每分钟可以在相邻的两个蘑菇之间长出另一个蘑菇，而该蘑菇的重量等于两个相邻蘑菇的重量之和。

蘑菇地精喜欢一切都井井有条的，这就是为什么它们总是按照重量递增的顺序将蘑菇种成一行。

地精们种下蘑菇后就去吃饭了。 $x$ 分钟后，他们返回，发现新的蘑菇长大了，因此打破了递增的顺序。

地精们按照正确的顺序重新种植了所有蘑菇，也就是说，他们按照重量递增的顺序重新对蘑菇进行了排序。然后又去吃饭了（地精们是食量很大的）。 再过 $y$ 分钟，蘑菇总重量对 $p$ 取模的值是多少？

## 输入格式

第一行包含四个整数 $n$ ， $x$ ， $y$ ， $p$ （ $1 \leqslant n \leqslant 10^6,0 \leqslant x,y \leqslant 10^{18},x+y>0,2 \leqslant p \leqslant 10^9$ ），分别表示蘑菇的数量、第一次种植后的分钟数、第二次重新种植后的分钟数和模数。

第二行包含 $n$ 个整数 $a_i$ ，按非降序排列表示蘑菇的重量（$ 0 \leqslant a_i \leqslant 10^9$ ）。

## 输出格式

答案应包含一个数字，即蘑菇在 $x+y$ 分钟后的总重量对 $p$ 取模的值。

## 样例

### 样例输入 #1

```text
2 1 0 657276545
1 2
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
2 1 1 888450282
1 2
```

### 样例输出 #2

```text
14
```

### 样例输入 #3

```text
4 5 0 10000
1 2 3 4
```

### 样例输出 #3

```text
1825
```

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：CF60E Mushroom Gnomes

- 作者：IEcat（UID 1801087）
- 发布时间：2026-01-17 21:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zitndfao

### 总重量

设 $S_k$ 为生长 $k$ 分钟后的总重量。

每分钟新插入的蘑菇总重量 $=$ 当前所有相邻蘑菇重量之和 $=2S_k - (a_1 + a_n)$（每个蘑菇被计算两次，除了两端的 $a_1$ 和 $a_n$ 各计一次）。

因此：
$$
S_{k+1} = S_k + [2S_k - (a_1 + a_n)] = 3S_k - (a_1 + a_n)
$$

这是线性递推 $S_{k+1} - \frac{a_1+a_n}{2} = 3\left(S_k - \frac{a_1+a_n}{2}\right)$，解得：
$$
S_k = 3^k S_0 - \frac{(a_1+a_n)(3^k-1)}{2}
$$

### 最大值

设 $u_k$ 和 $v_k$ 为生长 $k$ 分钟后序列中最大的两个数（$u_k \le v_k$）。有：
$$
\begin{cases}
u_{k+1} = v_k \\
v_{k+1} = u_k + v_k
\end{cases}
\Rightarrow
\begin{bmatrix} u_{k+1} \\ v_{k+1} \end{bmatrix} = 
\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}
\begin{bmatrix} u_k \\ v_k \end{bmatrix}
$$

初始 $u_0 = a_{n-1},\ v_0 = a_n$。矩阵幂满足：
$$
\begin{bmatrix} 0 & 1 \\ 1 & 1 \end{bmatrix}^t =
\begin{bmatrix} F_{t-1} & F_t \\ F_t & F_{t+1} \end{bmatrix}
$$
其中 $F_0=0,\ F_1=1$ 为斐波那契数。故生长 $t$ 分钟后的最大值：
$$
M_t = v_t = F_t a_{n-1} + F_{t+1} a_n
$$

### 两阶段计算

1. **第一阶段**（$x$ 分钟）：
   - 总重量：$S_x = 3^x S_0 - \frac{(a_1+a_n)(3^x-1)}{2}$
   - 最大值：$M_x = F_x a_{n-1} + F_{x+1} a_n$

2. **重新排序后**：最小值仍为 $a_1$，最大值为 $M_x$，总重量为 $S_x$。

3. **第二阶段**（$y$ 分钟）：
   - 总重量：$S_{\text{final}} = 3^y S_x - \frac{(a_1+M_x)(3^y-1)}{2}$

### 模运算处理

公式中分母为 $2$，但分子 $(a_1+a_n)(3^x-1)$ 和 $(a_1+M_x)(3^y-1)$ 均为偶数。计算时在模 $2p$ 下进行，最后结果再模 $p$。

### 特判

特别地，若 $n=1$，答案恒为 $a_1 \bmod p$。

--------------
我们来梳理一下具体的实现：

1. 读入 $n,x,y,p$ 和数组 $a$。
2. 若 $n=1$，输出 $a_1 \bmod p$。
3. 计算 $S_0 = \sum_{i=1}^n a_i$。
4. 在模 $2p$ 下计算：
   - $3^x,\ 3^y$（快速幂）
   - $F_x,\ F_{x+1}$（矩阵快速幂或斐波那契快速倍增法）
5. 计算 $M_x = (F_x a_{n-1} + F_{x+1} a_n) \bmod 2p$。
6. 计算 $S_x = \left[3^x S_0 - \frac{(a_1+a_n)(3^x-1)}{2}\right] \bmod 2p$。
7. 计算 $S_{\text{final}} = \left[3^y S_x - \frac{(a_1+M_x)(3^y-1)}{2}\right] \bmod 2p$。
8. 输出 $S_{\text{final}} \bmod p$。

时间复杂度 $O(n + \log x + \log y)$。

---

### 题解 2：题解：CF60E Mushroom Gnomes

- 作者：Kei__（UID 1032391）
- 发布时间：2026-10-20 09:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n5nlm3k7

第一次正经地写线性代数。

### 思路

进行若干次合并，$x,y$ 之间产生的新元素必定是 $ax+by$ 的形式，故考虑计算系数，不难发现除了序列两端的元素，每个元素的系数是一样的。设 $f_i$ 表示进行了 $i$ 次合并操作后的系数，中间的元素两边都可以合并，系数为 $2f_i-1$，序列两端的元素的系数为 $f_i$。

那么设 $h=\sum a_i$，进行 $i$ 次合并后的总和 $S_i=(2f_i-1)h-(f_i-1)(a_1+a_n)$。

考虑怎么求 $f_i$，通过打表得到递推式：$f_i=4f_{i-1}-3f_{i-2}$，写成矩阵的形式就是：

$$\begin{bmatrix} f_i & f_{i-1} \end{bmatrix}=\begin{bmatrix} f_{i-1} & f_{i-2}  \end{bmatrix}\begin{bmatrix} 4 & 1 \\ -3 & 0 \end{bmatrix}$$

因此可以矩阵快速幂加速递推。

但中途需要进行一次排序，不过我们注意到，我们想要求经过 $j$ 分钟后的总和，只需要知道目前的总和、最大值和最小值，而最小值恒为 $a_1$，设时刻 $i$ 的最大值为 $g_i$，那么：$S_{i+j}=(2f_j-1)S_i-(f_j-1)(a_1+g_i)$。

考虑怎么求 $g_i$，由于初始序列是有序的，最大值和次大值是相邻的，两者合并产生的是新的最大值，不难发现新的最大值和原最大值又是相邻的，因此无论合并多少次，最大值和次大值始终是相邻的。

设 $p_i$ 表示次大值，有递推式：$g_i=g_{i-1}+p_{i-1},p_i=g_{i-1}$，写成矩阵的形式：

$$\begin{bmatrix} g_i & p_i  \end{bmatrix}=\begin{bmatrix} g_{i-1} & p_{i-1}  \end{bmatrix}\begin{bmatrix} 1 & 1 \\ 1 & 0 \end{bmatrix}$$

这同样可以矩阵快速幂加速。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
const int N = 1e6 + 5 , inf = 0x3f3f3f3f;
struct FastMod {
    ull b , m;
    FastMod() {}
    FastMod(ull b) : b(b) , m(ull((__uint128_t(1) << 64) / b)) {}
    ull mod(ull a) {
        ull q = (ull)((__uint128_t(m) * a) >> 64);
        ull r = a - q * b;
        return r >= b ? r - b : r;
    }
} mod;
int p;
struct node {
    ll a[3][3];
    node operator*(node b) {
        node c;
        for(int i = 1 ; i <= 2 ; i ++) {
            for(int j = 1 ; j <= 2 ; j ++) {
                c.a[i][j] = 0;
                for(int k = 1 ; k <= 2 ; k ++) {
                    c.a[i][j] += mod.mod(a[i][k] * b.a[k][j]);
                    if(c.a[i][j] >= p) c.a[i][j] -= p;
                }
            }
        }
        return c;
    }
};
node qpow(node x , ll y) {
    node ans;
    ans.a[1][1] = 1 , ans.a[1][2] = 0 , ans.a[2][1] = 0 , ans.a[2][2] = 1;
    for(; y ; y >>= 1 , x = x * x) if(y & 1) ans = ans * x;
    return ans;
}
ll a[N];
ll solve(ll h , ll g , ll t) {
    ll x;
    if(t >= 2) {
        node now , y;
        now.a[1][1] = 4 , now.a[1][2] = 1 , now.a[2][1] = p - 3 , now.a[2][2] = 0;
        y.a[1][1] = 2 , y.a[1][2] = 1 , y.a[2][1] = y.a[2][2] = 0;
        y = y * qpow(now , t - 1);  
        x = y.a[1][1];
    } else {
        if(t == 1) x = 2;
        else x = 1;
    }
    if(x == 0) x = p;
    ll ans = mod.mod(mod.mod(2 * x - 1) * h) - mod.mod((x - 1) * (a[1] + g));
    if(ans < 0) ans += p;
    return ans;
}
int main() {
    ios::sync_with_stdio(0) , cin.tie(0) , cout.tie(0);
    ll n , t , T;
    cin >> n >> t >> T >> p;
    mod = FastMod(p);
    ll h = 0;
    for(int i = 1 ; i <= n ; i ++) {
        cin >> a[i];
        h = mod.mod(h + a[i]);
    }
    if(n == 1) {
        cout << a[1] % p << '\n';
        return 0;
    }
    ll S = solve(h , a[n] , t);
    node now , y;
    now.a[1][1] = now.a[1][2] = now.a[2][1] = 1 , now.a[2][2] = 0;
    y.a[1][1] = a[n] , y.a[1][2] = a[n - 1] , y.a[2][1] = y.a[2][2] = 0;
    y = y * qpow(now , t);
    cout << solve(S , y.a[1][1] , T);
    return 0;
}
```

---

### 题解 3：题解：CF60E Mushroom Gnomes

- 作者：yuzhonglin（UID 1297123）
- 发布时间：2026-08-27 16:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xt10uggr

# 解题思路
~~小馋猫蘑菇精怎么这么贪吃？！~~

## 第一次吃饭前
我们设 $sum_i$ 为生长到第 $i$ 秒时蘑菇的总重量，由于每次生长的蘑菇都在原来的两个相邻的蘑菇之间，很容易算出第 $i$ 秒 __新生长__ 的蘑菇的重量和为 $2 \times sum_{i-1} - a_1 - a_n$（与首、尾相邻的蘑菇只有一个，多算的减掉），于是我们可以得到递推式 $sum_i = 3 \times sum_{i-1} - a_1 - a_n$ 因为 $x$ 很大所以我们要用到矩阵优化。

:::info[矩阵的构造]

构造一个矩阵（向量） $A = \begin{bmatrix} sum_0 \\ a_1 \\ a_n \end{bmatrix}$，包含转移所需的三个参数，再构造一个矩阵 $T = \begin{bmatrix} 3 & p - 1 & p - 1 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$（因为负数不好取模所以填 $p - 1$），$T ^ x \times A = \begin{bmatrix} sum_x \\ a_1 \\ a_n \end{bmatrix} $ 就转移完了，注意矩阵乘法是不支持交换律的。

:::

## 第二次吃饭前
由于重新排序，所以我们要找到当前重量最大的蘑菇（最小的还是 $a_1$），然后按照上面的方法求出新的重量和即可。我们可以观察前几次次变化后的蘑菇重量，如下：

:::align{center}

$ [a_1,a_2,a_3 \cdots a_{n-1},a_n] $

$ [a_1,a_1 + a_2,a_2, \cdots a_{n-1},a_{n-1} + a_n,a_n] $

$ [a_1,2 \times a_1 + a_2,a_ 1 + a_2, \cdots a_{n-1},2 \times a_{n-1} + a_n,a_{n-1} + a_n,a_{n-1} + 2 \times a_n,a_n] $

:::

观察到第二次最大重量就是 $a_{n-1} + 2 \times a_n$，第三次是 $2 \times a_{n-1} + 3 \times a_n$，第四次是 $3 \times a_{n-1} + 5 \times a_n$，可以发现 $a_{n-1}$ 和 $a_n$ 的系数为斐波那契数列，一样的用矩阵快速幂求解，大家可以参考[这道题](https://www.luogu.com.cn/problem/P1962)。

# 代码演示

还有一些细节在注释里

```cpp
// 写成shi山了，dalao勿喷QAQ  
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N=1e6+10;
int n,x,y,mod,a[N],sum; 

struct Matrix
{
	int r,c;
	vector<vector<int> > a;
	
	Matrix(int n,int m)
	{
		r=n,c=m;
		a.assign(n,vector<int>(m));
	}
	
	vector<int>& operator[](int i) {return a[i];}
	const vector<int>& operator[](int i) const {return a[i];}
	
	Matrix operator*(const Matrix &b) const
	{
		Matrix ret(r,b.c);
		for(int i=0;i<r;i++)
			for(int j=0;j<b.c;j++)
				for(int k=0;k<c;k++) ret[i][j]=(ret[i][j]+a[i][k]*b[k][j])%mod;
		return ret;
	}
	
	Matrix poww(int b) const
	{
		Matrix ret(r,r);
		for(int i=0;i<r;i++) ret[i][i]=1;
		for(Matrix A=*this;b;A=A*A,b>>=1)
			if(b&1) ret=ret*A;
		return ret;
	}
};

signed main()
{
	cin>>n>>x>>y>>mod;
	for(int i=1;i<=n;i++) cin>>a[i],a[i]%=mod,(sum+=a[i])%=mod;
	if(n==1) {cout<<a[1]%mod<<'\n';return 0;} // n = 1 时无法生长新蘑菇 
	Matrix T(3,3);
	Matrix A(3,1);
	T[0][0]=3,T[0][1]=mod-1,T[0][2]=mod-1;
	T[1][0]=0,T[1][1]=1,T[1][2]=0;
	T[2][0]=0,T[2][1]=0,T[2][2]=1;
	A[0][0]=sum,A[1][0]=a[1],A[2][0]=a[n]; 
	Matrix B=T.poww(x)*A;
	// 求 sumx 
	Matrix F(2,1);
	Matrix T1(2,2);
	F[0][0]=1,F[1][0]=1;
	T1[0][0]=1,T1[0][1]=1,T1[1][0]=1,T1[1][1]=0;
	Matrix C(2,1);
	if(x) C=T1.poww(x-1)*F;
	else C[0][0]=1,C[1][0]=0;
	// 求系数，特判 x=0 的情况 
	A[2][0]=(a[n]*C[0][0]%mod+a[n-1]*C[1][0]%mod)%mod,A[0][0]=B[0][0];
	B=T.poww(y)*A;
	cout<<B[0][0]<<'\n';
	return 0;
}
```

---

### 题解 4：CF60E 题解

- 作者：Link_Cut_Y（UID 519384）
- 发布时间：2023-01-31 17:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pr6hzc1f

矩阵快速幂题。个人认为可以评绿。

## 题目大意

一个数列递增序列 $a$，每秒进行一次操作：在数列中每两个相邻元素中间加入一个新的元素，值为这两个元素只和。这样的操作共进行 ${x}$ 秒。

接下来，将操作后的数列再次升序排列，并重复上述操作 ${y}$ 秒。问：最终序列的权值和对 ${p}$ 取模的值。

## 题目分析

可以先手玩一下。

将第 ${i}$ 次的结果记为 ${s_i}$，那么可以发现 ${s_i = 3 \times s_{i - 1} - a_1 - a_n}$，这里可以看做把每个数复制两份，将这两份分别加入到左右两边的空隙里，最后减去首位两个数。

而 ${s_1}$ 易得为原数列的权值和。所以前 ${x}$ 秒的答案就可以用一个矩阵快速幂来算。向量 ${\begin{bmatrix}
 s_i & d
\end{bmatrix}}$ 的每个元素分别表示当前答案和要减去的数。（当然第一次要减去的就是 $a_1 - a_n$，后面以此类推）。可以得到下面的转移矩阵：

${\begin{bmatrix}
 3 & 0 \\
 -1 & 1
\end{bmatrix}}$

前 $x$ 秒算完之后，我们又要算后 ${y}$ 秒的答案。显然，我们可以套用前面计算 ${s_x}$ 的方法，但我们要先知道数列的两端是多少。根据题目，显然是数列的最大值和最小值。

最小值肯定是 ${a_1}$，但是最大值不知道。

根据每次中间元素是两边元素相加，你会想到什么呢？没错，就是斐波那契数列。斐波那契数列每次取前两个数相加，是不是与这道题有点像呢？

手推之后发现确实是这样（手推过程就不写了，大家可以随便找两个变量试试看），最大值当然就是 $F_{x - 1} a_{n - 1} + F_{x} a_n$，其中 $F_i$ 表示斐波那契数列第 $i$ 项。

之后套用计算 $x$ 的公式即可。

## 代码示例

```cpp
#include <algorithm>
#include <iostream>
#include <cstring>
#include <cstdio>
#define int long long
#define rep(i, a, b) for (int i = (a); i <= (b); i ++ )
#define rop(i, a, b) for (int i = (a); i < (b); i ++ )
#define dep(i, a, b) for (int i = (a); i >= (b); i -- )
#define dop(i, a, b) for (int i = (a); i > (b); i -- )
 
using namespace std;
 
using LL = long long;
using PII = pair<int, int>;
using PLL = pair<LL, LL>;
 
const int N = 1000010;
int w[N], n, x, y, mod;
struct Matrix {
    int a[2][2];
    void clear(int x) {memset(a, x, sizeof a);}
    void makeI() { a[0][0] = 1; a[0][1] = 0; a[1][0] = 0; a[1][1] = 1; }
    bool empty() {return ((a[0][0] == 1) and (a[0][1] == 0) and (a[1][0] == 0) and (a[1][1] == 1));}
    void init(int _00, int _01, int _10, int _11) {
    	a[0][0] = _00, a[0][1] = _01, a[1][0] = _10, a[1][1] = _11;
	}
	
	Matrix operator + (const Matrix& B) {
	    Matrix res; res.clear(0);
	    for (int i = 0; i <= 1; i ++ )
	        for (int j = 0; j <= 1; j ++ )
	            res.a[i][j] = (a[i][j] + B.a[i][j]) % mod;
	    return res;
	}
	Matrix operator * (const Matrix& B) {
	    Matrix res; res.clear(0);
	    for (int i = 0; i <= 1; i ++ )
	        for (int j = 0; j <= 1; j ++ )
	            for (int k = 0; k <= 1; k ++ )
	                (res.a[i][j] += (a[i][k] * B.a[k][j])) %= mod;
	    return res;
	}
	Matrix &operator += (Matrix B) { *this = *this + B; return *this; }
	Matrix &operator *= (Matrix B) { *this = *this * B; return *this; }
};
Matrix operator ^ (Matrix A, int b) {
    Matrix res; res.makeI();
    while (b) {
        if (b & 1) res = res * A;
        A = A * A; b >>= 1;
    }
    return res;
}

int calc(int sum, int minn, int maxn, int k) {
	Matrix t; t.init(3, 0, -1, 1); t = t ^ k;
	Matrix ans; ans.init(sum % mod, (minn + maxn) % mod, 0, 0); ans *= t;
	return ans.a[0][0];
}
Matrix f(int x) {
	Matrix t; t.init(0, 1, 1, 1); if (x < 0) return t; t = t ^ x;
	Matrix ans; ans.init(1, 1, 0, 0); return ans * t;
}
 
signed main() {
	scanf("%lld%lld%lld%lld", &n, &x, &y, &mod);
	for (int i = 1; i <= n; i ++ )
		scanf("%lld", &w[i]);
	int sum = 0;
	for (int i = 1; i <= n; i ++ )
		(sum += w[i]) %= mod;
	
	int sum_x = calc(sum, w[1] % mod, w[n] % mod, x);
	Matrix F = f(x - 1);
	
	int sum_y = calc(sum_x, w[1], w[n - 1] * F.a[0][0] % mod + w[n] * F.a[0][1] % mod, y);
	printf("%lld\n", (sum_y + mod) % mod);
	return 0;
}
```

是目前的最优解，不过相信很快就会被打下去。

---

### 题解 5：题解：CF60E Mushroom Gnomes

- 作者：lovelish（UID 760954）
- 发布时间：2025-10-04 19:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l5nbg7hx

先考虑第一部分。因为每一个新蘑菇都是相邻两个蘑菇重量之和，所以我们可以看作是每次总重量增加每对相邻两个蘑菇重量，除了第 $1$ 个蘑菇和第 $n$ 个蘑菇在一对里，其他都在两对里，因此总质量应变为原本的 $3$ 倍再减 $a_1+a_n$。

因为当前 $a_1$ 和 $a_n$ 不变，所以经过了 $x$ 分钟就进行 $x$ 次的 $3$ 倍减 $a_1+a_n$，$x$ 比较大，使用矩阵快速幂加速即可，$f_n=3\times f_{n-1}-(a_1+a_n)$，矩阵很好推不再细说。

接下来我们考虑第二部分。第二部分本质其实和第一部分相同，只是由于重排，我们并不知道新的 $a_n$ 是多少，其他部分分均相同（$a_1$ 一定是最小值），由于重排后 $a_n$ 是最大值，所以我们现在只需要把第一部分结束后的最大值求出即可完成该题。

不难发现，每对相邻蘑菇中间新增的蘑菇质量都能直接用这两个蘑菇表示出来，且不同对蘑菇的新增蘑菇的对应位置的蘑菇式子系数相同，举个例子：

$[a_1,a_2,a_3]$

$[a_1,a_1+a_2,a_2,a_2+a_3,a_3]$

$[a_1,2a_1+a_2,a_1+a_2,a_1+2a_2,a_2,2a_2+a_3,a_2+a_3,a_2+2a_3,a_3]$

其中 $2a_1+a_2,a_1+a_2,a_1+2a_2$ 与 $2a_2+a_3,a_2+a_3,a_2+2a_3$ 系数对应相同。

于是我们便可以知道最大值一定由 $a_{n-1}$ 与 $a_{n}$ 组成。接下来我们便只需要求出系数。手模几分钟后的系数，发现具有斐波那契性质，直接用即可，最大值 $a_{n}$ 系数即斐波那契第 $y+1$ 项， $a_{n-1}$ 系数即斐波那契第 $y$ 项。同样用矩阵加速求。

---

### 题解 6：CF60E题解

- 作者：Yuby（UID 395288）
- 发布时间：2021-11-27 14:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tk45b66w

[题面](https://www.luogu.com.cn/record/63701562)

点数：2600

upd 2022.8.30：修正了一些问题

##### 标签：矩阵快速幂优化 dp

##### 分析：

注意到数据范围大到离谱，显然要对数级别的算法。

注意每次两个蘑菇之间会长出一个大小等于他们之和的蘑菇，所以每次的答案是原来的3倍减去头和尾。

即：$sum=sum\times3-del$。

再结合复杂度计算，个人认为想到矩阵快速幂不难。

这个计算应该不算难，但推出的转移矩阵在下面。

$\begin{matrix}3&0\\-1&1\end{matrix}$

注意前面减去的值和地精回来搞事情之后的是不一样的。，后面的 $del$ 要用斐波那契数列计算。

代码（请勿抄袭）：

```cpp
#include<bits/stdc++.h>
#define mem(a,b) memset(a,b,sizeof(a));
#define pc putchar
#define fast_iostream ios::sync_with_stdio(0),cin.tie(0),cout.tie(0)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ld;
typedef double db;
const ld EPS=1e-8;
const ll INF=ll(1e9+7);
const ll LLINF=ll(1e18+7);
const ld LDEPS=1e-18;
const ll MAXN=1e6+7;
inline ll max(ll x,ll y){return x>y?x:y;}
inline ll min(ll x,ll y){return x<y?x:y;}
inline ld dmax(ld x,ld y){return x>y?x:y;}
inline ld dmin(ld x,ld y){return x<y?x:y;}
inline ll gcd(ll a,ll b){return b?gcd(b,a%b):a;}
inline ll lcm(ll a,ll b){return a*b/gcd(a,b);}
inline ll lowbit(ll x){return x&(-x);}
inline ll read(){ll read_result=0,is_below_0=0;char now_ch=0;while(!isdigit(now_ch)){is_below_0|=now_ch=='-';now_ch=getchar();}while(isdigit(now_ch)){read_result=(read_result<<3)+(read_result<<1)+(now_ch^48);now_ch=getchar();}return is_below_0?-read_result:read_result;}
inline ld dread(){ld x=0,d=0.1;char f=0,ch=getchar();while(!isdigit(ch))f|=(ch=='-'),ch=getchar();while(isdigit(ch)) x=x*10+ch-48,ch=getchar();if(ch=='.'){ch=getchar();while(isdigit(ch))x+=d*(ch^48),d*=0.1,ch=getchar();}return f?-x:x;}
inline void write(ll x){if(x<0){putchar('-');x=-x;}if(x>9){write(x/10);}putchar(x%10+'0');}
ll n,x,y,p,MOD,a[MAXN],del,sum;
const ll MAXM=7;//矩阵阶 
struct Matrix
{
	ll m[MAXM][MAXM];
	Matrix(){memset(m,0,sizeof(m));}
	Matrix operator +(const Matrix& xx)
	{
		Matrix res;
		for(ll i=0;i<MAXM;i++)
			for(ll j=0;j<MAXM;j++)
				res.m[i][j]=(m[i][j]+xx.m[i][j])%MOD;
		return res;
	}
	Matrix operator *(const Matrix& b)
	{
		Matrix result;
		for(ll i=0;i<MAXM;i++)
			for(ll j=0;j<MAXM;j++)
				for(ll k=0;k<MAXM;k++)
					result.m[i][j]=(result.m[i][j]+m[i][k]*b.m[k][j]%MOD+MOD)%MOD;
		return result;
	}
	Matrix operator ^(ll b)
	{
		Matrix result,Base;
		for(ll i=0;i<MAXM;i++)result.m[i][i]=1;
		for(ll i=0;i<MAXM;i++)for(ll j=0;j<MAXM;j++)Base.m[i][j]=m[i][j];
		while(b)
		{
			if(b&1)result=result*Base;
			Base=Base*Base;
			b>>=1;
		}
		return result;
	}
}mian,fibo,lxy,now,ans;
ll num[MAXM],aaa[MAXM];
int main()
{
 	//freopen(".in","r",stdin);
    //freopen(".out","w",stdout);
	n=read(),x=read(),y=read(),p=read();MOD=p;
	for(ll i=1;i<=n;i++)
	{
		a[i]=read()%MOD;
		sum=(sum+a[i])%p;
	}
	if(n==1)
	{
		write(sum);
		return 0;
	}
	mian.m[0][0]=3,mian.m[1][0]=-1,mian.m[1][1]=1;
	num[0]=a[n-1],num[1]=a[n];
	fibo.m[0][0]=0,fibo.m[0][1]=1,fibo.m[1][0]=1,fibo.m[1][1]=1;
	ans.m[0][0]=sum;ans.m[0][1]=(a[1]+a[n])%MOD;
	now=mian^x;
	Matrix abab=ans*now;
	ans=abab;
//	cout<<ans.m[0][0]<<' '<<ans.m[0][1]<<'\n';
	if(!x)
	{
		ans.m[0][1]=a[n];
	}
	else if(x==1)ans.m[0][1]=(a[n-1]+a[n])%MOD;
	else
	{
		fibo=fibo^x;
		for(ll i=0;i<2;i++)
		{
			for(ll j=0;j<2;j++)
			{
				aaa[i]=(aaa[i]+(num[j]*fibo.m[j][i])%MOD)%MOD;
			}
		}
		ans.m[0][1]=aaa[1]%MOD;
	}
//	cout<<ans.m[0][0]<<' '<<aaa[1]<<'\n';
	ans.m[0][1]=(ans.m[0][1]+a[1])%MOD;
	mian=mian^y;
	abab=ans*mian;
	if(y)ans=abab;
	write((ans.m[0][0]+MOD)%MOD);
	return 0;
}
```

---

### 题解 7：【题解】CF60E

- 作者：C6H14（UID 128433）
- 发布时间：2021-10-15 22:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gr3kwz30

## 一点废话

[题目传送门](https://www.luogu.com.cn/problem/CF60E)

[My blog](https://www.luogu.com.cn/blog/128433/#)

调代码调到怀疑人生，最后发现是最大数找错了……

## 思路

由于地精吃了一次饭后回来搞事情，所以得把两段分开来计算。

~~有病~~

先处理吃饭前的一段：

假设第 $x$ 分钟时有 $m$ 个蘑菇，蘑菇重量为 $a_1,a_2 \ldots a_m$，总重量为 $\sum_{i=1}^m a_i$，记作 $sum_x$，$sum_0$ 就是开始时所有蘑菇的总重量。

显然 $a_1,a_m$ 分别是 $x=0$ 时的左右蘑菇重量。

那么下一秒就会长出 $m-1$ 个蘑菇：$a_1+a_2,a_2+a_3 \ldots a_{m-1}+a_m$，这些新长出的蘑菇总重量为 $\sum_{i=1}^{m-1}(a_i+a_{i+1})$。

此时的总重量为：

$$
\begin{aligned} sum_{x+1} & = sum_x + \sum_{i=1}^{m-1} (a_i+a_{i+1}) \\

& = sum_x + \sum_{i=1}^m a_i +\sum_{i=2}^{m-1}a_i \\

& = sum_x + 2 * \sum_{i=1}^m a_i - a_1 - a_m \\

& = sum_x + 2*sum_x - a_1 -a_m \\

& = 3*sum_x - a_1 - a_m

\end{aligned}
$$

于是我们得到关于 $\{sum_i\}$ 的递推式：

$sum_i = 3*sum_{i-1} - a_1 - a_n$

在地精们吃完第一次饭前蘑菇的总重量就是 $sum_x$，手推封闭形式或者矩阵都可以计算，~~像我这么懒肯定选择复制矩阵模板~~。

再看吃完后的情况：

由于地精重新排了一次序，所以需要重新找到 $a_1$ 和 $a_m$。

$a_1$ 简单啊，就是 $t=0$ 时的最小值，恶心的是 $a_m$，也就是 $t=x$ 时的最大值。

稍加思索就可以知道，$a_m$ 在排序前肯定处于 $t=0$ 时最大值和次大值之间，令 $p,q$ 分别为 $t=0$ 时的最大值和次大值，手推一下 $p$ 和 $q$ 之间的序列：

- $t=0$，序列为 $p,q$

- $t=1$，序列为 $p,p+q,q$

- $t=2$，序列为 $p,2p+q,p+q,p+2q,q$

- $t=3$，序列为 $p,3p+q,2p+q,3p+2q,p+q,2p+3q,p+2q,p3q,q$

观察得到 $t>0$ 时，最大值可以表示成 $Fib_t*p+Fib_{t-1}*q$，其中 $Fib$ 为 $Fib_0=Fib_1=1$ 的斐波那契数列，信不过的可以用数学归纳法证明一下，~~但OIer谁证明啊~~。

那么用矩阵快速幂就能求出最大值了。

## 代码

为了方便做题，我把矩阵运算封装了一下

```cpp
matrix a,b,c,d,f;//a为sum的系数矩阵，b[1][1]为蘑菇总重量，b[2][1]为a1+am，d、f用于求第二次的a1+am
ll n,x,y,ma,mi=1145141919810,cnt;
int main()
{
	n=read(),x=read(),y=read(),maxn=read();
	a.n=a.m=2;
	d.n=b.n=2,d.m=b.m=1;
	f.n=f.m=2;
	f[1][1]=f[1][2]=f[2][1]=1;
	a[1][1]=3;
	a[1][2]=-1;
	a[2][2]=1;
	ll xx=0;
	for (register int i=1;i<=n;++i)
	{
		ll tmp=read();
		if (i==1 || i==n)
			cnt=(cnt+tmp)%maxn;
		if (i==1)
			mi=tmp;
		if (i==n)
			ma=tmp;
		if (i==n-1)
			xx=tmp;
		b[1][1]=(b[1][1]+tmp)%maxn;
	}
	if (n==1)
	{
		write(ma%maxn);
		return 0;
	}
	b[2][1]=cnt%maxn;
	c=a^x;
	b=c*b;//吃饭前
	d[1][1]=ma,d[2][1]=xx;
	if (!x)
		b[2][1]=ma;
	else if (x==1)
			b[2][1]=ma+xx;
		else
		{
			f=f^(x-1);
			d=f*d;
			b[2][1]=d.sum();
		}
	b[2][1]=(b[2][1]+mi)%maxn;
//	if (x)
//	{
//		ll tmp=0;
//	}
//	else
//		b[2][1]=(ma%maxn+mi%maxn)%maxn;
	c=a^y;
	b=c*b;//吃饭后
	write((b[1][1]+maxn)%maxn);
	return 0;
}
```

---

