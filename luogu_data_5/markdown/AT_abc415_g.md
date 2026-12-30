# AT_abc415_g [ABC415G] Get Many Cola

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc415_g

## 题目描述

有一家神奇的可乐商店。这家商店并不直接出售可乐，而是提供用空瓶换新瓶装可乐的服务。

一开始，高桥君拥有 $N$ 瓶瓶装可乐，接下来他可以任意次数（也可以为 $0$ 次）重复以下任意一种操作：

- 喝掉自己拥有的 $1$ 瓶瓶装可乐。瓶装可乐数量减少 $1$，空瓶数量增加 $1$。（如果操作前没有瓶装可乐，则无法进行此操作。）
- 选择一个整数 $i$，满足 $1 \leq i \leq M$。将 $A_i$ 个空瓶交给可乐商店，换取 $B_i$ 瓶瓶装可乐。（如果操作前空瓶数量小于 $A_i$，则无法选择该 $i$。如果没有可选的 $i$，则无法进行此操作。）

高桥君非常喜欢可乐。请问他最多能喝到多少瓶可乐？

注意，高桥君一开始没有任何空瓶。

## 输入格式

输入通过标准输入按以下格式给出。

$N$ $M$ $A_1$ $B_1$ $A_2$ $B_2$ $\cdots$ $A_M$ $B_M$

## 输出格式

请输出一个整数，表示最多可以喝到的可乐数量。

## 样例

### 样例输入 #1

```text
5 3
5 4
5 1
4 2
```

### 样例输出 #1

```text
11
```

### 样例输入 #2

```text
3 3
5 1
4 2
5 1
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
925532735634776 8
91 40
273 265
286 153
155 126
92 83
291 228
216 90
234 9
```

### 样例输出 #3

```text
31583804603529464
```

## 提示

### 限制条件

- $1 \leq N \leq 10^{15}$
- $1 \leq M \leq 2 \times 10^5$
- $1 \leq B_i < A_i \leq 300$
- 所有输入均为整数

### 样例解释 1

考虑如下操作：

- 一开始，高桥君有 $5$ 瓶瓶装可乐。
- 连续 $5$ 次喝掉一瓶可乐，此时高桥君有 $5$ 个空瓶。
- 选择 $i=1$ 进行兑换，用 $5$ 个空瓶换 $4$ 瓶瓶装可乐，此时高桥君有 $4$ 瓶瓶装可乐。
- 连续 $4$ 次喝掉一瓶可乐，此时高桥君有 $4$ 个空瓶。
- 选择 $i=3$ 进行兑换，用 $4$ 个空瓶换 $2$ 瓶瓶装可乐，此时高桥君有 $2$ 瓶瓶装可乐。
- 连续 $2$ 次喝掉一瓶可乐，此时高桥君有 $2$ 个空瓶。

此时高桥君一共喝了 $5+4+2=11$ 瓶可乐。无论如何操作，都无法喝到 $12$ 瓶或更多，因此答案为 $11$。

### 样例解释 2

只能喝掉最初拥有的瓶装可乐。

由 ChatGPT 4.1 翻译并由人工修缮

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：abc415g 题解

- 作者：qqqaaazzz_qwq（UID 616711）
- 发布时间：2025-07-20 09:21
- 点赞：24
- 原文链接：https://www.luogu.com.cn/article/rex3p2e7

# 观察

令 $f_i$ 表示初始有 $i$ 杯饮料的答案，然后可以列一个 DP，$f_i = \max(i,f_{i-a_j+b_j}+a_j)$。然后就 $\Theta(nm)$ 了。

但是显然在 $a_j$ 相同的情况下，我们会选择 $b_j$ 尽量大的物品。所以就 $\Theta(nV)$ 了。

另一个观察就是当 $i>V$ 的时候，我肯定会从某个 $f_{i-a_j+b_j}$ 转移过来，所以这个可以规约成背包问题。

# Solution 1

直接 $(\max,+)$ 矩阵乘法优化它，时间复杂度 $\Theta(M+V^3 \log n)$，可以冲过去。

[link](https://atcoder.jp/contests/abc415/submissions/67771615)

# Solution 2

找到那个性价比最高的物品，令它的体积为 $Q$，则我们可以证明，除了这个物品之外的其它的物品，最多选 $Q$ 个。

为什么呢？

如果其它的物品选的数量 $>Q$ 个，那么这些物品必定存在一个子集，满足这个子集的体积之和是 $Q$ 的倍数⭐，然后把这个子集替换成性价比最高的物品，肯定不劣。

⭐：把这些物品排成一排，根据鸽巢原理必定会存在一个**区间**的体积之和为 $Q$ 的倍数，也就是存在一个子集。

所以我们不妨把 $f_{1} \sim f_{V^2}$ 暴力预处理出来，然后不断拿性价比最高的物品直到 $n \leq V^2$，然后加上 $f_n$ 就好啦。

时间复杂度 $\Theta(M+V^3)$，轻松通过。

[link](https://atcoder.jp/contests/abc415/submissions/67737763)

---

### 题解 2：ABC415G 矩阵快速幂

- 作者：ran_qwq（UID 743048）
- 发布时间：2025-07-19 22:50
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/zq6yv1ck

先写个暴力 dp，$f_i$ 表示还剩 $i$ 瓶可乐，最大喝完的可乐数。有转移：

$$f_i=\max\limits_jf_{i-a_j+b_j}+a_j$$

$m$ 有 $2\times 10^5$，但对于同一个 $a_i$，只会取到 $b_i$ 最大的。设 $mx_i$ 为 $a_j=i$ 最大的 $b_j$，转移可以改写：

$$f_i=\max\limits_jf_{i-j+mx_j}+j$$

观察到 $n$ 很大，$m$ 又可以接受三次方，考虑矩阵快速幂。令 $V=300$，维护

$$
\begin{Bmatrix}
f_i&f_{i-1}&f_{i-2}&\cdots&f_{i-V+2}&\max\limits_{j=0}^if_i
\end{Bmatrix}
$$

这样定义数组 $d$，初始为 $-\infty$：

$$d_{i-mx_i-1}\leftarrow\max(d_{i-mx_i-1},i)$$

有转移：

$$
\begin{Bmatrix}
f_{i-1}&f_{i-2}&f_{i-3}&\cdots&f_{i-V+1}&\max\limits_{j=0}^{i-1}f_i
\end{Bmatrix}
\otimes
\begin{Bmatrix}
d_0&0&-\infty&\cdots&-\infty&d_0\\
d_1&-\infty&0&\cdots&-\infty&d_1\\
d_2&-\infty&-\infty&\cdots&-\infty&d_2\\
\vdots&\vdots&\vdots&\ddots&\vdots&\vdots\\
d_{V-2}&-\infty&-\infty&\cdots&-\infty&d_{V-2}\\
-\infty&-\infty&-\infty&\cdots&-\infty&0
\end{Bmatrix}
=
\begin{Bmatrix}
f_i&f_{i-1}&f_{i-2}&\cdots&f_{i-V+2}&\max\limits_{j=0}^if_i
\end{Bmatrix}
$$

其中 $A\otimes B$ 表示矩阵 $A$ 和 $B$ 的 $(\max,+)$ 广义矩阵乘法。

用矩阵快速幂优化可做到复杂度 $O(V^3\log n)$。

[这是代码。](https://www.luogu.com.cn/paste/tn6rnqqq)

---

### 题解 3：题解：AT_abc415_g [ABC415G] Get Many Cola

- 作者：沃若（UID 55572）
- 发布时间：2025-07-21 12:22
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/2wxa3klo

## ABC 415 G - Get Many Cola

### 题目大意

最初高桥有 $N$ 瓶可乐，他可以将可乐喝掉得到空瓶。同时有 $M$ 种兑换方式，第 $i$ 种兑换方式为用 $A_i$ 个空瓶换回 $B_i$ 瓶可乐。

求高桥最多能喝多少瓶可乐。

### 题目标签

- 背包 DP

### 题解

这是一个完全背包的模型，**背包大小非常大**，但**物品重量非常小**。由于背包大小太大，无法直接通过 DP 求解。

考虑调整法。首先我们找出性价比最高的兑换方式（即 $B \over A$ 最大的兑换方式），然后贪心用该方式进行兑换。

这当然不是背包问题的最优解，我们需要在贪心方案的基础上进行调整，得到最优解。

当我们对背包进行调整时，可以看做去掉一些已选的元素，并添加另一些元素，这等价于给容量加上 $A_i$ 中两个子集之和的差。由于题目中的 $A_i$ 都不超过 $300$，子集和一定在 $300^2$ 以内。

所以可以推出结论：在调整过程中，我们总可以控制背包剩余容量不超过 $300^2$（如果超过，直接添加最优物品）。那么我们将已选物品全部替换成最优物品，剩余容量同样不会超过 $300^2$。

于是得到最终做法：贪心选取最优物品，但最后保留下 $300^2$ 的容量，再对这些剩余容量进行完全背包，则一定能得到最优解。

时间复杂度：$O(m + \max a^3)$。

额外空间复杂度：$O(\max a^2)$。

### 参考代码

```cpp
#include <bits/stdc++.h>

using namespace std;

long long n;
int m;
int p[305];
int dp[90005];

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> m;
	int d = 1;
	for (int i = 1, x, y; i <= m; i++) {
		cin >> x >> y, p[x] = max(p[x], y);
		if (y * d > p[d] * x)
			d = x;
	}
	for (int i = 1; i <= 90000; i++)
		for (int j = 1; j <= 300 && j <= i; j++)
			dp[i] = max(dp[i], dp[i - j + p[j]] + p[j]);
	long long res = n;
	if (n > 90000) {
		const long long k = (n - 90000 - 1) / (d - p[d]) + 1;
		res += k * p[d];
		n -= k * (d - p[d]);
	}
	res += dp[n];
	cout << res << '\n';
	return 0;
}
```

整场比赛题解：[AtCoder Beginner Contest 415 题解](https://www.luogu.com.cn/article/iy3ew0ei)。

---

### 题解 4：ABC415G 题解

- 作者：RainRecall（UID 761125）
- 发布时间：2025-07-20 13:02
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/yqtpm2zn

那个结论如果没见过的话发现难度有点高，赛后学了一个不需要脑子的解法 qwq。

首先初始有 $n$ 瓶可乐，全部喝掉就好，转化为 $n$ 个空瓶，答案算出来加上 $n$ 就好。然后我们发现 $a_i$ 个空瓶换 $b_i$ 瓶可乐，相当于我一共耗费了 $d_i=a_i-b_i$ 个空瓶，并使得答案加上 $b_i$。这看起来很像一个完全背包问题，但是注意选择 $i$ 的时候必须要使空瓶数不小于 $a_i$。于是有转移方程：

$$dp_i=\max(dp_{i-d_j}+b_j),i\ge a_j$$

这肯定过不去，我们进一步发掘这个背包有什么特殊的。我们发现对于 $d_i$ 相同的物品，只需要保留 $b_i$ 最大的就好。于是物品总数直接就降到了 $k=300$。

此时 $n$ 特别大，$k$ 特别小，启发我们采用矩阵快速幂。具体来说，我们先暴力跑出 $k$ 以内的背包，这样不仅有了矩阵快速幂的初始状态，而且直接把 $i\ge a_j$ 那个限制干掉了。于是我们设 $w_i$ 表示 $d_j=i$ 时的 $b_j$ 最大值，可以直接列出矩阵转移式：

$$\begin{bmatrix}
dp_{i-1}&dp_{i-2}&\dots&dp_{i-k}
\end{bmatrix}\times \begin{bmatrix}w_1&0&-\infty&\dots&-\infty\\w_2&-\infty&0&\dots &-\infty\\
\vdots & \vdots & \vdots & \ddots & \vdots\\
w_{k-1}&-\infty&-\infty&\dots&0\\
w_k&-\infty&-\infty&\dots&-\infty
\end{bmatrix}=\begin{bmatrix}
dp_{i}&dp_{i-1}&\dots&dp_{i-k+1}
\end{bmatrix}$$

其中的乘法是 Max-Add 矩阵乘法。

这样我们就做完了，时间复杂度 $O(k^3\log n)$。


```cpp
#include<bits/stdc++.h>
#define int long long
#define N 305
using namespace std;
int n,m,w[N],inf=1e18,k=300,dp[N],d[N],w2[N];
struct ma{
	int c[N][N];
	ma(){
		for(int i=1;i<=k;++i){
			for(int j=1;j<=k;++j)c[i][j]=-inf;
		}
	}
}A,ans;
ma operator*(ma a,ma b){
	ma c;
	for(int i=1;i<=k;++i){
		for(int l=1;l<=k;++l){
			if(a.c[i][l]==-inf)continue;
			for(int j=1;j<=k;++j){
				c.c[i][j]=max(c.c[i][j],a.c[i][l]+b.c[l][j]);
			}
		} 
	}
	return c;
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=k;++i)w[i]=w2[i]=-inf;
	for(int i=1;i<=m;++i){
		int x,y;cin>>x>>y;
		w[x]=max(w[x],y);w2[x-y]=max(w2[x-y],y);
	}
	for(int i=1;i<=k;++i)d[i]=i-w[i];
	for(int i=1;i<=k;++i){
		for(int j=1;j<=k;++j)if(i>=j&&w[j]!=-inf)dp[i]=max(dp[i],dp[i-d[j]]+w[j]);
	}
	if(n<=k)cout<<n+dp[n];
	else{
		for(int i=1;i<=k;++i)ans.c[1][i]=dp[k-i];
		for(int i=1;i<=k;++i)A.c[i][1]=w2[i],A.c[i][i+1]=0;
		int b=n-k+1;
		while(b){
			if(b&1)ans=ans*A;
			A=A*A;b>>=1;
		}
		cout<<n+ans.c[1][1];
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc415_g [ABC415G] Get Many Cola

- 作者：腼腆的立辉（UID 1053122）
- 发布时间：2026-07-18 11:59
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/rccngk0h

题目概述：你有 $n$ 瓶可乐，有 $m$ 种兑换方案，第 $i$ 种是 $A_i$ 个空瓶可以兑换 $B_i$ 瓶可乐，求最终可以喝到多少瓶可乐。

------
$n$ 很大，$A_i,B_i$ 很小，显然找到性价比最高的一对 $(A_j,B_j)$ 后尽量用这个方案来换是最优的，如果不够换，再考虑其他情况。

那么我们可以发现一个方案最多可以得到 $300\times 300=9\times10^4$ 的收益，所以我们只需要用最优的方案把 $n$ 搞到最小的 $n>9\times 10^4$ 即可。怎么找到性价比最高的方案呢，显然是 $\frac{A_i}{B_i}$ 越大越优，通分比较即可。

然后初步处理 $n$ 我们可以先用除法批量处理大部分兑换，剩余部分再逐次模拟。

随后考虑 dp，令 $dp[i]$ 表示有 $i$ 瓶可乐可以喝到多少瓶，那么最初有 $dp[i]=i$ 表示把这 $i$ 瓶全喝了的方案。其次转移考虑 $i$ 依次喝掉 $a_j$ 瓶，并返还 $b_i$ 瓶，即 $dp[i]=dp[i-a_j+b_j]+a_j$，组和下来就是：

$$
dp[i]=\max\{dp[i],dp[i-a_j+b_j]+a_j\}
$$

注意必须要保证 $i\ge a_j$ 才能转移。

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXM=200000;
const int MAXV=300*300;
int n,m;
int a[MAXM+5],b[MAXM+5];
int v[305];//a[i]=v[x]时最大的 b;
int A,B;//最优的一组方案
int dp[MAXV*2+5];
int cnt;
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n>>m;
    for(int i=1;i<=m;i++)
    {
        cin>>a[i]>>b[i];
        v[a[i]]=max(v[a[i]],b[i]);
    }
    A=a[1];
    B=v[a[1]];
    for(int i=1;i<=300;i++)
    {
        if(v[i]==0)
        {
            continue;
        }
        if(i*B<v[i]*A)
        {
            A=i;
            B=v[i];
        }
    }
    int d=A-B;
    while(n>MAXV)
    {
        if(n<A)
        {
            cnt+=n;
            n=0;
            break;
        }
        if(d==1)
        {
            cnt+=(n-MAXV)*A;
            n=MAXV;
        }
        else
        {
            int k=(n-MAXV+d-1)/d;
            if (n-(k-1)*d>=A)
            {
                cnt+=k*A;
                n-=k*d;
            }
            else
            {
                cnt+=A;
                n-=d;
            }
        }
    }
    for(int i=1;i<=MAXV*2;i++)
    {
        dp[i]=i;
        for(int j=1;j<=300;j++)
        {
            if(v[j]==0)
            {
                continue;
            }
            if(i<j)
            {
                continue;
            }
            dp[i]=max({dp[i],dp[i-j+v[j]]+j});
        }
    }
    cout<<cnt+dp[n];
    return 0;
}
```

---

### 题解 6：AT_abc415_g 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-07-20 20:39
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/i8zhyarp

[也许更好的阅读体验？](https://www.cnblogs.com/LcukyCat/p/18994575/AT_abc415_g)

G 的难度在下降！噢耶。

我记着 ABC413 也是个[很水的 G](https://www.luogu.com.cn/article/64n74nn2) 啊。居然存在同等级的！太棒惹。

首先读入，但要干掉一点的。比方说，$A_i = A_j$，但是 $B_i > B_j$，那高桥是不存在一点可能性去使用 $j$ 方案的。

也就是说实际上的 $m$ 不超过 $300$。这样可以省去好多时间！

干完之后按照比例排序，找比例最大的，先一降到底。

然后跑完全背包即可。

注意这个完全背包的总容量是被比例最大的那个降过以后的 $n$，然后价值是 $B_i$，代价是 $A_i-B_i$。

注意这里有一个特殊的性质就是容量必须 $\ge A_i$，虽然耗费的容量只有 $A_i-B_i$。毕竟转回题目其本质，是要先给出 $A_i$ 再还回来 $B_i$ 的。所以一开始没有 $A_i$ 个的话你就没戏了。

注意一开始的“一降到底”不必要全降。也可能不降。

这里给一组~~精心创造~~的 Hack 数据：
```
97 3
60 30
40 19
56 27
```

如果我们一开始使用比例最大的，也就是 $i=1$ 的那一组，那么我们只能降一次，对吧，然后后面的两种就都用不了了；但反观后面两种，虽然比例都没第一种大，但是加起来很赚，比起直接消耗第一种，用这种方案最终喝到的可乐数反而更多。

那我们干脆开大点得了。由于时间复杂度支持 $10^5$，那就给降到 $10^5$ 吧。

嗯然后就没有了。实现都比较简单，具体看代码吧。

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const int N = 1e5+5;
struct node{LL x,y,d;}a[N];
LL n,m,Id,ans,dp[N];
int main(){
    cin>>n>>m;Id=1,ans=n;
    for(int i=1;i<=m;i++){LL x,y;cin>>x>>y;a[x].y=max(a[x].y,y);}
    for(int i=1;i<=300;i++)a[i].x=i,a[i].d=a[i].x-a[i].y;
    for(int i=2;i<=300;i++)if(a[i].y*a[Id].x>a[i].x*a[Id].y)Id=i;
    if(n>600){
        LL tmp=(n-600+a[Id].d)/a[Id].d;
        ans+=tmp*a[Id].y;n-=tmp*a[Id].d;
    }
    for(int i=1;i<=300;i++)for(int j=a[i].x;j<=n;j++)
        dp[j]=max(dp[j],dp[j-a[i].d]+a[i].y);
    ans+=dp[n];cout<<ans<<"\n";
    return 0;
}
```

---

upd：那玩意儿降到 $90000$，即 $300^2$，也是[行得通](https://atcoder.jp/contests/abc415/submissions/67786238)的。各位如果有时间可以试着 Hack 一下 $90000$ 以内的哦。

---

### 题解 7：题解：AT_abc415_g [ABC415G] Get Many Cola

- 作者：xyy_xxyy（UID 1105472）
- 发布时间：2026-07-22 17:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xs4j37pj

将初始 $n$ 瓶可乐全部喝掉，空瓶数变为 $n$，基础答案 $ans=n$，每次兑换交出 $a_i$ 空瓶获得 $b_i$ 可乐并立刻喝掉。问题等价于：有 $m$ 种物品，重量 $a_i-b_i$，价值 $b_i$，无限量，背包容量 $n$，求最大额外收益。

由于 $n$ 太大但 $a_i,b_i$ 较小，先贪心用性价比 $\frac{b_i}{a_i-b_i}$ 最大的物品将 $n$ 降至 $90000$ 左右，收益累加至 $ans$。随后剔除无用物品：按 $a_i$ 升序排序，仅保留 $b_i$ 严格递增的物品存入物体，物品数 $\le 300$。

考虑之后的 $\operatorname{dp}$：$dp_j$ 表示拥有 $j$ 个空瓶时的最大总可乐数（已含基础收益）。初始化 $dp_n=n$，其余 $dp_j=-\infty$（$j\ne n$）。转移时对每个物品，若 $j\ge a_i$，则用 $dp_j$ 更新 $dp_{j-C_i}$：$dp_{j-C_i} \leftarrow \max(dp_{j-C_i},\, dp_j + b_i)$，其中 $C_i=a_i-b_i$。

容量 $j$ 从 $n$ 向下递减（逆序），保证同一物品可多次使用（若正序则退化成 01 背包）。最终答案 $=ans+\max_{j} dp_j$。

---

### 题解 8：Cola Cola Bottles 领域大神

- 作者：clx201022（UID 552688）
- 发布时间：2025-12-13 14:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pfcyds1m

## 贪心（不正确）
因为此题和 [D 题](https://www.luogu.com.cn/problem/AT_abc415_d)[真的很像](https://www.luogu.com.cn/ticket/XALY500260)，所以考虑把 [D 题代码](https://atcoder.jp/contests/abc415/submissions/71635213)直接拿过来改一下统计。

:::error[WA]
[然后就会发现 WA 了。](https://atcoder.jp/contests/abc415/submissions/71644559)

原因是本题要求的是最大的能喝到的可乐数，也就是说对于一个交换 $(A_i,B_i)$，它所提供的价值是 $B_i$，而对于 [D 题](https://www.luogu.com.cn/problem/AT_abc415_d)，一次交换操作所得的价值恒等于 $1$。
:::
## DP + 矩阵快速幂
分析交换操作和喝可乐的操作，可以发现一次关于 $i$ 的交换操作和喝可乐操作有如下几个要素：
1. 高桥君至少要有 $A_i$ 瓶可乐。
2. 高桥君喝掉 $A_i$ 瓶可乐，获得 $A_i$ 个空瓶和 $A_i$ 的价值。
3. 高桥君用 $A_i$ 个空瓶换到 $B_i$ 瓶可乐。

这就相当于高桥君在拥有 $A_i$ 瓶可乐的前提下，失去 $A_i-B_i$ 瓶可乐，获得 $A_i$ 的价值。

设 ${cola}_i$ 为当前有 $i$ 瓶可乐时的最大价值。
:::info[转移方程]
$${cola}_i=\max_{1\le j\le M}^{A_j\le i}{cola}_{i-A_j+B_j}+A_j$$

我们观察到值域非常的小，$1\le B_i<A_i\le 300$，所以设 $mx_j$ 为 $A_x=j$ 时最大的 $B_x$。

因此有：
$${cola}_i=\max_{\exist A_x=j}{cola}_{i-j+mx_j}+j$$
:::

可以用 $(\max,+)$ 矩阵快速幂优化，可参照[这篇文章中](https://www.luogu.com.cn/article/oxbleqch)的**动态 dp** 部分。

::::info[转移矩阵]
定义 $d_x=\max_{A_y-B_y=x}A_y$，转移为当 $i\ge d_j$ 时，${cola}_i\gets {cola}_{i-j}+d_j$，即高桥君必须至少有 $d_j$ 瓶可乐才能喝掉并将空瓶换成新的可乐。

不存在 $x=A_y-B_y$ 时，$d_x\gets x$，即只喝可乐，空瓶扔进垃圾桶里。

但正常转移时不能使用该递推式，因为有可能存在一个更小的 $d_j$ 使 $i\ge d_j$，但转移时总是使用最大的 $d_j$。

矩阵优化就没这个问题了，因为 $d_j\le V$，保证转移总是成立。

设 $V=\max A$，定义矩阵乘法为 $(\max,+)$。
$$
\begin{bmatrix}
d_1 & d_2 & d_3 & \cdots & d_V\\
0 & -\infty & -\infty & \cdots & -\infty \\
-\infty & 0 & -\infty & \cdots & -\infty \\
\vdots & \vdots & \ddots  &\vdots &\vdots\\
-\infty & \cdots & -\infty & 0 & -\infty\\
\end{bmatrix}
\begin{bmatrix}
{cola}_i & -\infty & \cdots & -\infty & -\infty \\
{cola}_{i-1} & -\infty & \cdots & -\infty & -\infty \\
{cola}_{i-2} & -\infty & \cdots & -\infty & -\infty \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
{cola}_{i-V+1} & -\infty & \cdots & -\infty & -\infty \\
\end{bmatrix}
=\begin{bmatrix}
{cola}_{i+1} & -\infty & \cdots & -\infty & -\infty \\
{cola}_{i} & -\infty & \cdots & -\infty & -\infty \\
{cola}_{i-1} & -\infty & \cdots & -\infty & -\infty \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
{cola}_{i-V+2} & -\infty & \cdots & -\infty & -\infty \\
\end{bmatrix}
$$

因为矩阵符合结合律，所以可以快速幂优化（是的，初始矩阵可以放右边）。

:::warning
更规范的写法是单独将初始的 $cola$ 列为一个广义向量，再用广义矩阵乘法对转移矩阵进行快速幂，但是这样会增加码量，所以就用了这样一个矩阵相乘的形式。
:::
::::

算法时间复杂度为 $O(M+V^3\log N)$。

[代码在这。](https://atcoder.jp/contests/abc415/submissions/71747786)
## 贪心 + DP
背包不能按性价比贪心而需要 DP 解决的原因是有可能一个性价比最高的物品一直放导致背包空间出现了“浪费”，而不选择这个物品而选择若干个更小的物品反而能利用上被“浪费”的空间。

将交换操作理解为一种放入空间限制特殊的“物品”，其需要 $A_i$ 的“容量”，但仅消耗 $A_i-B_i$ 的“空间”。

此题中物品的体积相比于整个背包的空间来说是非常小的，所以可以先放性价比最高的物品，然后再 DP 求出剩下空间应当怎么放。

可以证明，剩下空间为 $V^2$ 时是保证正确性的。

[证明。](https://atcoder.jp/contests/abc415/editorial/13561)

复杂度 $O(M+V^3)$。
## 更新
- 2025-12-15 22:28 增加了对于转移矩阵的描述。

---

### 题解 9：题解：AT_abc415_g [ABC415G] Get Many Cola

- 作者：Nailong_bot2025（UID 314456）
- 发布时间：2025-07-21 09:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/atjd4efp

感觉是最近几场最水的 G。

考虑 dp，设 $ dp_i $ 为当前还剩 $ i $ 瓶可乐时最多饮用多少瓶可乐。

则转移为：

$$ dp_i+a_j \to dp_{i-a_j+b_j} (i \ge a_j)$$

直接做时间复杂度为 $ O(nm) $，无法通过。

下文的 $ k $ 为 $ \max a_i$。

注意到当 $ n \ge k^2 $ 时可以直接按 $ \dfrac{a_i}{a_i-b_i} $ 从大到小贪心，所以可以只对 $ i < k^2 $ 的 $ i $ 进行 dp。

时间复杂度 $O(k^2m) $，仍然无法通过。

注意到转移式子中 $ a_j $ 相同时，$ a_i-b_j $ 显然越小越优，所以我们只需对每个 $ a_j $ 维护 $ \max b_j $ 即可。

时间复杂度 $O(k^3)$，可以通过。

赛时代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
constexpr int N = 2e5, M = 300;
constexpr int inf = 0x3f3f3f3f;
LL n;
int m, k;
struct node {
	int a, b;
	constexpr bool operator <(const node &x) const {
		return a * x.b > b * x.a;
	}
} a[N + 5];
int val[M + 5];
LL dp[M * M + 5];
int main() {
	scanf("%lld%d", &n, &m);
	memset(val, 0x3f, sizeof(val));
	for (int i = 1; i <= m; i++) {
		scanf("%d%d", &a[i].a, &a[i].b), a[i].b = a[i].a - a[i].b;
		val[a[i].a] = min(val[a[i].a], a[i].b);
	}
	sort(a + 1, a + m + 1);
	LL tmp = n < M * M ? 0 : (n - M * M) / a[1].b + 1;
	k = n - tmp * a[1].b;
	memset(dp, 0xc0, k << 3);
	dp[k] = tmp * a[1].a;
	for (int i = k; i >= 1; i--)
		for (int j = 1; j <= min(M, i); j++)
			if (val[j] < inf)
				dp[i - val[j]] = max(dp[i - val[j]], dp[i] + j);
	LL ans = 0;
	for (int i = 0; i <= k; i++)
		ans = max(ans, dp[i] + i);
	printf("%lld\n", ans);
	return 0;
}
```

警示后人：如果你 WA*1，那么你可能是贪心贪的太多了。（~~我赛时就这么炸了~~）

---

### 题解 10：题解：AT_abc415_g [ABC415G] Get Many Cola

- 作者：NyaingCBC（UID 581015）
- 发布时间：2025-07-19 22:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wojw4o99

## 思路分析

首先不难想到在 $n$ 足够大的时候，直接取 $\frac{b_i}{a_i-b_i}$ 最大的会最优，毕竟 $a_i-b_i$ 是折损的数量，同等折损数量下拿回来的越多就越赚，没有毛病！

但是，根据我们之前在做各种题目的经验来看，如果就这样取，到一定程度之后反而有可能不优。为什么呢？有可能一个在前面来说相对来说比较赚的决策会因为在最后占据了过多的空间导致有的没有被利用起来，损失惨重。

但是我们不难观察到题面当中一个较为异常的地方就在于它的 $A,B\le300$，甚至支持 $V^3$ 级别的运算，多半有用。再仔细思考一下，豁然开朗：

当 $n>V^2(V=300)$ 的时候，根据数学直觉（好吧其实是我不会证），$n$ 一定可以被 $[1,300]$ 中的数字以不同的形式表示出来，也就是说不管你这个选多选少，我都有办法通过调整别的数字来保证总占用不变。

但是当 $n\le V^2$ 就有可能了。这部分我们直接动态规划预处理出来就行了。

但是也有一些问题，这样做是 $O(V^2m)$ 的，确实卡不过去，怎么办？

我们发现无论如何，相同的 $A_i$ 对应的只有最大的那个 $B_i$ 是有用的，也就是有用的转移只有 $V$ 个。从而时间复杂度是 $O(V^3)$ 的。算上前边暴力处理大数值范围，总时间复杂度差不多是 $O(V^3+m\log m)$ 的，能过。

代码如下：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
struct node {
	int a, b;
	inline bool operator<(const node& r) {
		if ((a - b) * r.b != (r.a - r.b) * b)
			return (a - b) * r.b < (r.a - r.b) * b;
		else return a < r.a;
	}
}v[200005];
struct bigint {
	int v[256], w;
	bigint(int t = 0) {
		memset(v, 0, sizeof v); if (!t)w = 1;
		while (t) v[++w] = t % 10, t /= 10;
	}
	inline void operator+=(const int& r) {
		v[1] += r;
		for (int i = 1; i != w; ++i)
			v[i + 1] += v[i] / 10, v[i] %= 10;
		while (v[w] > 9)
			v[w + 1] += v[w] / 10,
			v[w] %= 10, w++;
	}
	inline void opt() {
		for (int i = w; i >= 1; i--) cout << v[i];
	}
}ans;
int n, m, dp[90005], bt[305];
signed main(){
	ios::sync_with_stdio(0); cin >> n >> m; ans = bigint(n);
	for (int i = 1; i <= m; ++i) cin >> v[i].a >> v[i].b;
	sort(v + 1, v + m + 1);
	for (int i = 1; i <= m; ++i)
		if (n >= 90000) {
			ans += (n - 90000) / (v[i].a - v[i].b) * v[i].b;
			n -= (n - 90000) / (v[i].a - v[i].b) * (v[i].a - v[i].b);
			while (n >= 90000) n -= v[i].a - v[i].b, ans += v[i].b;
		}
	for (int i = 1; i <= m; ++i)
		bt[v[i].a] = max(bt[v[i].a], v[i].b);
	for (int i = 1; i <= 90000; ++i)
		for (int j = 1; j <= 300; ++j)
			if (i >= j) dp[i] = max(dp[i], dp[i - j + bt[j]] + bt[j]);
	ans += dp[n];
	ans.opt();
}
```

---

### 题解 11：题解：AT_abc415_g [ABC415G] Get Many Cola

- 作者：player_1_Z（UID 924671）
- 发布时间：2025-07-24 10:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jmd1pkku

### 思路

看到此题考虑用背包 dp，枚举 $1 \le i \le n$ 和 $1 \le j \le m$ 把 $a_j-b_j$ 当重量，$a_j$ 当价值，但是枚举 $i$ 就已经超时了，我们根据 D 题的解题思路也就是贪心，结合 dp 想到在 $n$ 较大的时候用贪心先把 $n$ 降下来再用 dp 具体看代码。

### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5;
int n,m,c[305],dp[N+5],x,y,ans; 
signed main(){
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		cin>>x>>y;
		c[x]=max(c[x],y);//花费同样的瓶子，得到的可乐不一定一样，此时取最大 
	}
	for(int i=1;i<=300;i++)//直接dp会超时，考虑大贪心，小dp 
		for(int j=i;j<=N;j++)//确保有i个瓶子兑换 
			dp[j]=max(dp[j],dp[j-(i-c[i])]+i);
	if(n<N){//n太小以致于可以直接dp 
		cout<<dp[n];
		return 0;
	}
	for(int i=1;i<=300;i++){//大贪心,枚举每种兑换方案 
		int cs=(n-N+i)/(i-c[i]);//+i是为了防止下面n-cs*(i-c[i])超过N，因为我们dp只到了N 
		ans=max(ans,cs*i+dp[n-cs*(i-c[i])]);//cs*i是直接用i换c[i]的收益，dp[...]是dp的收益，然后对于每个兑换方案取最大值 
	}
	cout<<ans;
	return 0;
}
```

---

