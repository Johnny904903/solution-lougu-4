# AT_abc480_f [ABC480F] Cake Cutting

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 贪心, 状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc480_f

## 题目描述

有 $N$ 个蛋糕，第 $i$ 个蛋糕的大小是 $A_i$。你需要把这些蛋糕分给 $M$ 个人。

令 $S$ 为所有蛋糕的总大小，即 $A_1+\dots+A_N$。已知 $S$ 是 $M$ 的倍数。

你可以进行如下操作任意次（也可以一次都不做，顺序随意）：

- 选择一个蛋糕，并将其切成 $2$ 块，你可以任选切法（切出来的奶油块大小可以不是整数）。

在经过这些操作后，你会把所有蛋糕分给 $M$ 个人。请你求出，为使每个人分到蛋糕的总大小恰好为 $\frac{S}{M}$，所需的最少操作次数。

更为形式化的描述如下：

- 给定一个序列 $A=(A_1,\dots,A_N)$ 和一个正整数 $M$。令 $S=\sum_i A_i$。
- 你可以进行以下操作任意次：
    - 选择一个整数 $i$ 满足 $1\leq i \leq |A|$，以及一个实数 $x$ 满足 $0 < x < A_i$。用 $x,A_i-x$ 替换 $A$ 中第 $i$ 个元素，得到长度 $|A|+1$ 的新序列。
- 求出使得存在一个 $\mathcal{P}$ 满足下列所有条件的最少操作次数。
    - $\mathcal{P}$ 是 $\{1,2,\dots,|A|\}$ 的一个划分，满足下列 $3$ 个条件：
        - $\mathcal{P}$ 中的每个元素都是 $\{1,2,\dots,|A|\}$ 的一个子集。
        - 若 $X,Y\in\mathcal{P}$ 且 $X\neq Y$，则 $X\cap Y=\emptyset$。
        - $\bigcup_{X\in\mathcal{P}}X=\{1,2,\dots,|A|\}$。
    - 对于每个 $X\in\mathcal{P}$，有 $\sum_{i\in X}A_i=\frac{S}{M}$。

## 输入格式

输入为标准输入，格式如下：

> $N$ $M$\
> $A_1$  $A_2$  $\dots$  $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 3
7 23
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4 2
1234 123 12 1
```

### 样例输出 #2

```text
1
```

## 提示

### 样例解释 1

最少需要进行 $2$ 次操作，具体为：

- 将大小为 $23$ 的蛋糕切成 $10$ 和 $13$。此时蛋糕大小为 $(7,10,13)$。
- 再将大小为 $13$ 的蛋糕切成 $10$ 和 $3$。此时蛋糕大小为 $(7,10,10,3)$。
- 将大小为 $7$ 和 $3$ 的蛋糕分给一人，一个 $10$ 的蛋糕分给另一人，剩下的 $10$ 蛋糕分给第三个人。

### 样例解释 2

最少需要进行 $1$ 次操作，具体为：

- 将大小为 $1234$ 的蛋糕切成 $685$ 和 $549$。此时蛋糕大小为 $(123,12,1,685,549)$。
- 将大小为 $123,12,1,549$ 的四块蛋糕分给一个人，$685$ 的蛋糕分给另一个人。

### 约束条件

- $1 \leq N \leq 20$
- $1 \leq M \leq 100$
- $1 \leq A_i \leq 10^9$
- $A_1+\dots+A_N$ 是 $M$ 的倍数。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：AT_abc480_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-10-18 20:54
- 点赞：20
- 原文链接：https://www.luogu.com.cn/article/rafivq9x

> 我的时间复杂度和 $M$ 无关诶，肯定是假的。

> ？？？怎么过了？

这出题人没力气。

我要飞起来。

---

我们发现 $n$ 只有 $20$。一般这种数量级的 $n$，要么是爆搜要么是状压。考虑到出题人还是有良心的，这是 F，应该是后者。

感觉我的做法最重要的一步是发现一个性质：最优的划分方案，一定可以通过将所有蛋糕排成一行然后和 $\ge M$ 了就切一刀这样的方式构造出来。

这十分的不可思议，以至于我一直认为是假的。但后来我相信它是真的了。

我们可以比较感性地理解一下。没办法这样构造出来的情况只有可能是因为分配关系中出现了“环”（比如两个不同的人人交叉着分到了某两块相同蛋糕的碎片），而在这种情况下，一定能把某些碎块重新拼回一整块，我们可以等量交换这些人手中的碎片以将环解开，将其转变为最开始的链结构。一步步这样变化总能够转变回最初提到的情况，于是就算是证完了。

不过赛时因为找不到明显的 hack 所以还是决定相信自己了。

考虑你得到这个东西之后该怎么做。时刻记住 $n$ 只有 $20$ 诶，结合我们最开始就提到了的状压，令 $dp_{st}$ 表示当前已经排列了 $st$ 这些蛋糕集合的情况下最少的切的刀数。初值 $dp_0 = 0$，答案是 $dp_{2^n-1}$，转移的时候枚举新加入的值并根据余数一类求出需要多切几刀即可。非常简单，代码也十分好写。

::::success[code && [submission](https://atcoder.jp/contests/abc480/submissions/80147345)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 25;
const int K = (1<<20)+5;
const LL INF = 1e18+1099;
LL n,m,all,a[N],dp[K];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void upd(LL &x,LL y){x=min(x,y);return;}
int main(){
    n=read(),m=read();
    for(int i=1;i<=n;i++)a[i]=read(),all+=a[i];
    m=all/m;//每人应得
    for(int st=0;st<(1<<n);st++)dp[st]=INF;
    dp[0]=0;//起点
    for(int st=0;st<(1<<n);st++){
        if(dp[st]>=INF)continue;
        LL sum=0;
        for(int i=1;i<=n;i++)
            if(st&(1<<i-1))sum+=a[i];
        sum%=m;
        for(int i=1;i<=n;i++){
            if(st&(1<<i-1))continue;//已被包含
            LL add=0;
            if(sum+a[i]>m){
                add=(a[i]-(m-sum)+m-1)/m;
            }
            upd(dp[st|(1<<i-1)],dp[st]+add);
            //转移时计算切割次数
        }
    }
    cout<<dp[(1<<n)-1]<<"\n";
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc480_f [ABC480F] Cake Cutting

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-10-19 07:29
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/qo6b1mpq

状压好题。

考虑将蛋糕排成一排，会发现我们至多切 $m-1$ 次蛋糕。而让切蛋糕的次数最小就是让人之间的分割线与蛋糕之间的分割线重叠的次数最多。

![](https://cdn.luogu.com.cn/upload/image_hosting/2gcb35a4.webp)

上面的蓝线是人之间的分割线，下面的红色矩形是若干个蛋糕。如果让两条分割线重叠了，那么这个位置就不需要再进行切割了。

那么这两条分割线重叠相当于什么呢？发现人之间的分割线间隔相等，那么重叠就说明前面的蛋糕大小之和为每个人分到的大小（也就是 $\frac{S}{M}$）的倍数。而 $N$ 只有 $20$，因此就可以想到状压。

那么接下来就好想多了，直接设 $f_i$ 表示状态 $i$ 至多重叠几次，然后先从状态 $i$ 中去掉一个蛋糕找到之前的最大的次数，再判断状态 $i$ 中的蛋糕大小之和是否为 $\frac{S}{M}$ 的倍数即可。时间复杂度 $n2^n$。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,s,a[102],k,f[100+(1<<20)];
signed main()
{
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i],s+=a[i];
	k=s/m,f[0]=0;
	for(int i=1;i<(1<<n);i++)
	{
		for(int j=1;j<=n;j++)if(i&(1<<(j-1)))
			f[i]=max(f[i],f[i^(1<<(j-1))]);
		int sum=0;
		for(int j=1;j<=n;j++)if(i&(1<<(j-1)))sum+=a[j];
		if(sum%k==0)f[i]++;
	}
	cout<<m-f[(1<<n)-1];
    return 0;
}
```

:::

---

### 题解 3：题解：AT_abc480_f [ABC480F] Cake Cutting

- 作者：lhm_gdf7nh8（UID 1046421）
- 发布时间：2026-10-19 13:56
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/6mrrud5v

# ABC480F 题解

## Update

`2026-11-11`：去掉了错误的贪心，改为 DP。

## [题意](https://atcoder.jp/contests/abc480/tasks/abc480_f)简述

有 $N$ 块蛋糕，第 $i$ 块大小为 $A_i$。总大小 $S=\sum A_i$，且 $S$ 是 $M$ 的倍数。

你可以任意次选择一块蛋糕切成两块。

最终要将所有蛋糕分成 $M$ 份，每份大小均为 $T = S/M$。

求最少需要切多少刀。

数据范围：$N \le 20$，$M \le 100$，$A_i \le 10^9$。

---

## 分析

如果一块蛋糕或若干块蛋糕的总和为 $k \times T$，我们可以通过切割使它们恰好分成 $k$ 份大小为 $T$ 的蛋糕。\
对于这样一组蛋糕，最多需要切 $k-1$ 刀，因为分成 $k$ 块有 $k-1$ 个边界，最多就是 $k-1$ 刀。

整个总大小是 $M \times T$。如果将所有蛋糕划分成 $C$ 组，每组的总和都是 $T$ 的倍数，设第 $i$ 组大小为 $k_i\times T$，则总刀数为

$$
\sum (k_i - 1) = \sum k_i - C = M - C。
$$

因此，需要**最大化划分组数 $C$**。

问题转化为：将 $N$ 个蛋糕划分成尽可能多的组，使得每组的总和是 $T$ 的倍数。

---

## 实现

### Step 1

由于 $N \le 20$，可以考虑状压枚举所有子集。

但是，不能贪心地“只要当前集合能成块就立刻占用它”。

> 例如对于如下 Hack 数据：
>
> ```text
> 6 3
> 2 2 4 6 8 8
> ```
>
> 总大小 $S=30$，所以 $T=10$。
>
> 原贪心算法按集合编号从小到大枚举，会先选中 $\{2,2,6\}$，占用后剩下 $\{4,8,8\}$，只能整体作为一组，最终得到 $C=2$，答案为 $1$。
>
> 但最优方案是 $\{2,8\},\{2,8\},\{4,6\}$，得到 $C=3$，答案为 $0$。
>
> 所以贪心无法保证全局最优。

因此我们改为状压 DP。

设 `dp[mask]` 表示将集合 `mask` 中的蛋糕按某种顺序依次加入时，过程中“当前已使用蛋糕总和模 $T$ 为 $0$”的最大次数。

初始化：

```cpp
dp[0] = 0;
```

其余 `dp` 初始为负无穷。

---

### Step 2

假设当前已经使用了集合 `st`，枚举下一块蛋糕 $j$，得到新集合：

```cpp
nst = st | (1 << (j - 1));
```

如果新集合的元素和模 $T$ 为 $0$，说明当前已经加入的数的总和又回到了 $T$ 的倍数，形成一个新的天然组边界，因此答案加一。

转移方程：

$$
dp_{nst}=\max\left(dp_{nst},dp_{st} + [sum_{\text{nst}}=0]\right)
$$

最终最多能形成 $C=dp_{(1<<n)-1}$ 个天然组，因此最少切刀数为 $M-C$。

---

### Step 3

每一个集合的和可以预处理出来。

枚举到集合 `i` 时，`i` 的真子集的和已经求出。

考虑子集 $sub_i = i \oplus \operatorname{lowbit}(i)$。

`sub_i` 中蛋糕大小的和加上 `lowbit` 处的蛋糕大小，即可得到集合 `i` 中蛋糕大小的和。

由于我们只关心集合元素和模 $T$ 的余数，可以直接在预处理时对 $T$ 取模：

```cpp
for (int i = 1; i < M; i++) {
    int lbt = i & (-i), j = __builtin_ctz(lbt);
    sum[i] = (sum[i ^ lbt] + a[j + 1]) % T;
}
```

总时间复杂度 $O(N2^N)$，空间复杂度 $O(2^N)$。

---

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 21, mod = 998244353, inf = 1e9;
int n, a[N], m, dp[1 << N], M;
ll s, sum[1 << N], T;
int main() {
    ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
    cin >> n >> m;
    M = (1 << n);
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        s += a[i];
    }
    T = s / m;
    for (int i = 1; i < M; i++) {
        dp[i] = -inf;
    }
    for (int i = 1; i < M; i++) {
        int lbt = i & (-i), j = __builtin_ctz(lbt);
        sum[i] = (sum[i ^ lbt] + a[j + 1]) % T;
    }
    for (int st = 0; st < M; st++) {
        if (dp[st] < 0) {
            continue;
        }
        for (int j = 1; j <= n; j++) {
            int nst = (st | (1 << (j - 1)));
            if (nst == st) {
                continue;
            }
            dp[nst] = max(dp[nst], dp[st] + (sum[nst] == 0));
        }
    }
    cout << m - dp[M - 1] << '\n';
    return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc480/submissions/80767583)。

:::info[关于 GenAI 的使用]
本文使用 AI 辅助整理 Markdown 排版与文字表述，算法修正由作者完成。
:::

---

### 题解 4：题解：AT_abc480_f [ABC480F] Cake Cutting

- 作者：sqzyz（UID 1020086）
- 发布时间：2026-10-19 08:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/e85a6oby

## 思路

切蛋糕的操作方案是非常灵活的，显然不好处理。

考虑**固定一种简单的切法**。我们可以把蛋糕排成一行，顺着每到一个 $T$ 的倍数的位置就切一刀，这样显然能达到目标状态，并且可以刻画出来的最简单直接的切法了。

我们考虑这种切法的最优解。只要在一个 $T$ 的倍数的位置恰好是两个蛋糕的空隙就可以少切一刀，那我们希望最大化这种位置，也就是我们把蛋糕分成若干组，最大化总和是 $T$ 的倍数的组数。

考虑状压 dp，把已选的蛋糕集合记录下来，就容易转移了。最终的答案就是 $m-K$，其中 $K$ 表示全集的答案。

现在我们已经钦定了一种简单的切法，并且求得这种切法的最优解，考虑证明整个问题的最优解可以由这种切法取到：


设当前最多能分成 $f$ 组。把一个蛋糕切成 $x,y$ 后，考虑新的最优分组。为了分析这一刀的作用，我们**倒过来，把 $x,y$ 合回去**：

- 如果它们在同一组，直接合回去，组数不变。
- 如果它们在不同组，先把这两组合成一组，再合回原蛋糕。两组的总大小都是 $T$ 的倍数，合并后仍满足条件，只少了一组。

因此，切之前至少能保留切之后的组数减一。也就是每刀最多让 $f$ 增加 $1$。

初始 $f=K$，最终能分给 $M$ 个人时，$f=M$，所以至少需要 $M-K$ 刀。我们的排列切法恰好能在这个刀数内完成，于是它是最优的。

## 代码

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=20;
int n,m;
int num;
int a[25];
int f[1<<N];
int s[1<<N];
int sum(int x){
	int res=0;
	for(int i=1;i<=n;i++){
		if(x&(1<<i-1))res+=a[i]; 
	}
	return res;
}
signed main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i],num+=a[i];
	num/=m;
	for(int S=0;S<(1<<n);S++)s[S]=sum(S);
	for(int S=0;S<(1<<n);S++){
		for(int i=1;i<=n;i++){
			int mask=(1<<i-1);
			if(S&mask)continue;
			int T=S|mask;
			//cout<<S<<" "<<T<<"\n";
			f[T]=max(f[T],f[S]+(s[T]%num==0));
		}
	}
	cout<<m-f[(1<<n)-1];
	return 0;
} 
```

---

### 题解 5：ABC480F Cake Cutting 题解

- 作者：H_dream（UID 1180231）
- 发布时间：2026-10-18 20:29
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/16ncf9sx

## 前言
简单贪心 + 状压 DP。

## 题目大意
有 $N$ 个蛋糕，第 $i$ 个蛋糕的大小为 $A_i$。你要把这些蛋糕分给 $M$ 个人。保证 $\sum _ {i = 1} ^ n A_i$ 是 $M$ 的倍数。

每次操作可以选择一个蛋糕，并以任意方式将其切成 $2$ 块（大小不必为整数）。

在操作结束后，你将蛋糕分给 $M$ 个人。求使得每个人分到的蛋糕总大小相同所需的最少操作次数。

$1 \le N \le 20$，$1 \le M \le 100$。

## 思路
首先，每个人最终得到的蛋糕数量是确定的，即总蛋糕大小除以人数 $M$，记这个数量为 $k$。

考虑贪心。

虽然题目说了能切成任意实数，但是我们肯定切成整数最好，因为既然最终都要拼起来，切成小数还要另外切能互补的小数，这显然不优。

然后我们把蛋糕分为两类：
- $A_i < k$ 的小蛋糕：这种蛋糕自然要先拿来拼，能恰好拼成一人份的就最好，如果不能就要切了。
- $A_i \ge k$ 的大蛋糕：这种蛋糕必须要切，把它能直接分给一个人的部分先切好，代价为 $\lceil \frac {A_i} k \rceil - 1$，剩下的部分就是小蛋糕了。

于是问题就变成了如何最优拼小蛋糕，因为 $N \le 20$，故我们考虑状压 DP。

设 $dp_S$ 为考虑集合 $S$ 内的蛋糕的最小代价。当我们想新增一个蛋糕的时候，前面的蛋糕已经分好组了，故我们只需要考虑当前的蛋糕能不能拼到当前这一组里，如果能代价不变，不能就代价加一。于是我们还需要维护当前的集合 $S$ 的蛋糕大小之和，即维护 $sum_S = \sum _{i \in S} A_i$，那么当前这一组的蛋糕大小就是 $sum_S \bmod k$。得到状态转移方程式：
$$
dp_{S \cup \{i\}} = \min _ {i \notin S} \{dp_S + [sum_S \bmod k + A_i \le k] \}
$$

思路部分完结撒花~
::::info[Code]
```cpp
// Problem: AT ABC480 F
// Contest: AtCoder - AtCoder Beginner Contest 480
// URL: https://atcoder.jp/contests/abc480/tasks/abc480_f
// Memory Limit: 1024 MB
// Time Limit: 2000 ms

#include<bits/stdc++.h>
bool Mst;
#define H_dream return 0
#define ll long long
using namespace std;
const int N = 20;
int n, m, a[N];
ll k, sum[1<<N];
int dp[1<<N], ans;

bool Med;
int main(){
	cerr << "Memory is " << abs((&Med)-(&Mst))/1024.0/1024 << " MB\n";
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	cin >> n >> m;
	for(int i = 0; i < n; ++i){
		cin >> a[i];
		k += a[i];
	}
	
	k /= m;		//计算每一组的大小
	for(int i = 0; i < n; ++i){
		if(a[i] >= k){			//先切大蛋糕
			ans += ceil(1.0 * a[i] / k) - 1;
			a[i] %= k;
		}
	}
	
	memset(dp, 0x3f, sizeof dp);
	dp[0] = 0;
	for(int S = 0; S < (1 << n); ++S){
		for(int i = 0; i < n; ++i){
			int T = S | (1 << i);		//要转移去的集合
			if(S == T) continue;
			sum[T] = sum[S] + a[i];
			ll now = sum[S] % k;		//当前这一组原本的蛋糕大小
			//如果这个蛋糕不能拼到当前这一组里就要多切一刀
			dp[T] = min(dp[T], dp[S] + (now + a[i] > k));
		}
	}
	cout << ans + dp[(1 << n) - 1];
	
	H_dream;
}
```
::::

## 彩蛋
![](https://cdn.luogu.com.cn/upload/image_hosting/p6f4rz4q.webp)

---

### 题解 6：ABC480F ！？切切？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-10-19 08:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/l81ajkym

瞎口胡了个结论，赛时还剩 2 min 时极限过了，遂写题解以记之。
### 题意
有 $N$ 个蛋糕，大小分别为 $A_i$。你要把这些蛋糕分给 $M$ 个人。保证 $M|\sum A_i$。你可以执行任意次以下操作：选择一个蛋糕，以任意方式将其切成 $2$ 块。

操作完成后，将蛋糕分发给 $M$ 个人。求最少需要操作多少次，才能使每个人收到的蛋糕的总大小为 $\frac{\sum A_i}{M}$。
### 分析
设每个人分到的大小为 $K=\frac{\sum A_i}{M}$。

答案可以分为两部分计算。
- 首先，如果一个蛋糕大小不小于 $K$，那么一定要把它不断减 $K$（即切出一个 $K$ 大小的块）。直到其小于 $K$。这部分答案是显然的。
- 现在所有蛋糕大小都小于 $K$。可以发现，最优解下，我们一定是按照某种顺序依次选取蛋糕，假如当前体积大于 $K$，就切一刀；等于 $K$，就恰好分走；小于 $K$ 就什么都不做。注意到 $N\le 20$，考虑状压 DP。设 $dp_S$ 表示当前选取集合为 $S$，最少切多少刀。转移就是枚举下一次加入哪个蛋糕。由于对于每个 $S$，其大小之和都是确定的，可以预处理出每个 $S$ 的总和 $sum_S$。

### 时间复杂度
$\Omicron(2^n n)$，可以通过。

[AC Submission](https://atcoder.jp/contests/abc480/submissions/80154253)

---

### 题解 7：AT_abc480_f 题解

- 作者：Gavinzhou（UID 1320771）
- 发布时间：2026-10-18 09:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7sm726d2

## 闲话

赛后 $2$ 分钟才调完所有 BUG，输麻了。

## 题目大意

有 $N$ 块蛋糕，第 $i$ 块蛋糕大小为 $A_i$，需要将蛋糕分给 $M$ 个人。
记蛋糕总大小 $S = A_1 + A_2 + \dots + A_N$，保证 $S$ 是 $M$ 的倍数。

允许进行任意次（可以为0次）切割操作：
- 选择一块蛋糕，将其切成任意大小的两块，两块大小不需要为整数。

切割完成后，将蛋糕块分给 $M$ 个人，要求每个人得到的蛋糕总和等于 $\dfrac{S}{M}$。
求满足要求的最小切割次数。

其中 $1 \le n \le 20，1\le m \le 100$。

## 思路

### Step 1

设每个人应得的蛋糕大小为 $need$。

定义“组” 是一个原数组的子集满足和是每个人应得的蛋糕大小 $need$ 的倍数（显然原数组就是一个“组”）。设大小为 $need \times x$，其中 $x$ 是这个“组”能分给多少个人。

注意如果不做任何操作，“组”可能无法平均分给这 $x$ 个人。

考虑每个“组”最多要多少次操作。

因为“组”是由一块块原数组的蛋糕组成的，考虑把蛋糕看成长方形的并依次首尾拼接，最后得到一根很长的蛋糕。显然最多只需要切 $x - 1$ 刀即可满足 $x$ 人。

### Step 2

设原数组可以划分为 $k$ 个组，第 $i$ 个组大小是 $need \times x_i$。

则最多需要的刀数为： 

$$(x_1 - 1) + (x_2 - 1) + ... + (x_k - 1)$$ 

又因为它们的大小之和是 $S$，所以答案就是 $S - k$。因为题目是求答案最小值，那么就让 $k$ 最大。这时，有同学会问，每一组不一定一定要 $q - 1$ 刀。证明就是假设最优的划分中有一组不需要 $q - 1$，那么这个组肯定有个真子集划分，使得里面蛋糕大小加起来是 $need$ 的倍数，把它们分出来，就能分更多的“组”数。

### step 3

因为 $n$ 很小，考虑状压 DP。

定义辅助数组 $sum_{mask}$ 表示选了状态为 $mask$ 时蛋糕总大小。

定义 $f_{mask}$ 表示选了状态为 $mask$ 的蛋糕，最优的分组方案。

我们考虑从已知的状态向未知状态拓展的 DP 方案（反过来也行）。

先把 $f$ 全部设为 $-1$，$f_0 = 0$。

假如遍历到 $f_{mask}$，此时这个状态已知。

对于每个不在 $mask$ 的蛋糕 $i$，尝试加入 $mask$。如果此时的 $sum$ 是 $need$ 的倍数，则

$$f_{mask \mid i} = \max\big(f_{mask \mid i},\, f_{mask}+1\big)
$$

否则 

$$f_{mask \mid i} = \max\big(f_{mask \mid i},\, f_{mask}\big)
$$

最后答案就是全选的状态，时间复杂度 $O(n \times 2^n)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define endl '\n'
#define int long long
#define lowbit(x) (x&-x)
int a[21];
int sum[1<<20];
int dp[1<<20];

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin>>n>>m;
    int tot=0;
    for (int i=0;i<n;++i) {
        cin >> a[i];
        tot+=a[i];
    }
    int t=tot/m;
    memset(sum,0,sizeof sum);
    for (int mask=1;mask<(1<<20);mask++) {
        int lsb=lowbit(mask);
        int i=__builtin_ctz(lsb);
        int pre=mask^lsb;
        sum[mask]=sum[pre]+a[i];
    }
    memset(dp,-1,sizeof dp);
    dp[0]=0;
    for (int mask=0; mask<(1<<20);++mask) {
        if (dp[mask]==-1) continue;
        for (int i=0;i<n;++i) {
            if (mask&(1<<i)) continue;
            dp[mask|(1<<i)]=max(dp[mask|(1<<i)],
            dp[mask]+(sum[mask|(1<<i)]%t==0));
        }
    }
    int ans=m-dp[(1<<n)-1];
    cout<<ans;
    return 0;
}

```

---

### 题解 8：题解：AT_abc480_f [ABC480F] Cake Cutting

- 作者：Subway_hub（UID 1032797）
- 发布时间：2026-10-19 19:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/i9bwkf7r

感觉是好题啊，虽然 lyy 说是原题，但这个思想还是挺不错的。

像这个 $N\le20$ 的数据，还有求最小，就已经在提示我们用类似 $O(N2^N)$ 的状压 dp 解决，但是现在就有个很难办的问题，我们可以划分出实数大小的蛋糕，所以模拟过程肯定没前途了，就要开始找不变量。

我们可以从二分图视角看，令 $T = \frac{S}{M}$，左部有 $N$ 个蛋糕，右部有 $M$ 个人。切一次相当于左边节点数 $+1$，如果切了 $C$ 刀，那么最终有 $N+C$ 块；同时最终我们会分配（相当于左边向右边连边），这样的话最终有 $E$ 块。所以 $C=E-N$，我们只需让 $E$ 尽可能小即可。

再考虑一下，假设被分成了 $K$ 个连通块，含 $n_i$ 蛋糕，$m_i$ 人，要让 $E$ 最小，我们用生成树的边数肯定最优，即 $E_i = n_i+m_i-1$。

所以：

$$
E=\sum_{i=1}^K (n_i+m_i-1)=N+M-K
$$

回代：

$$
C=E-N=M-K
$$

而合法的连通块要满足是 $T$ 的倍数，所以我们问题转化为：将 $N$ 个元素划分为若干个非空子集，使得每个子集元素和为 $T$ 的倍数。

这就有一个显然的 $O(3^N)$ 的状压 dp 解法。

现在考虑怎么优化，我们考虑到：当我们先加入一个 $mask_1$，其为 $T$ 的倍数；再加入 $mask_2$，其也为 $T$ 的倍数；那么中间加入的差集 $mask$，也是 $T$ 的倍数。所以我们每次只用往里面一个集合即可。考虑记录 $sum[mask]$，转移就简单了：

$$
dp[mask \oplus 2^i]=\max_{i\in mask} \{dp[msk]\}+[sum[mask] \ \bmod \ T = 0]
$$

时间复杂度 $O(N2^N)$。

```cpp
    int n, m;
	ll a[21], sum[(1 << 20) + 5], dp[(1 << 20) + 5], s;
	void Main() {
		n = read(), m = read();
		for (int i = 0; i < n; ++i) a[i] = read(), s += a[i];
		for (int i = 0; i < 1 << n; ++i) {
			for (int j = 0; j < n; ++j){
				if (i >> j & 1) {
					sum[i] += a[j];
				}
			}
		}
		ll t = s / m;
		for (int i = 0; i < 1 << n; ++i){
			for (int j = 0; j < n; ++j){
				if (i >> j & 1) continue;
				dp[i ^ (1 << j)] = max(dp[i ^ (1 << j)], dp[i] + (sum[i] % t == 0));
			}
		}
		cout << m - dp[(1 << n) - 1];
	}
```

---

### 题解 9：题解：AT_abc480_f [ABC480F] Cake Cutting

- 作者：NoctMote（UID 948249）
- 发布时间：2026-10-19 14:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qz71j5vh

### [$\color{red}{\text{my}}\ \color{blue}{\text{blog}}$](https://www.cnblogs.com/tkm2013/p/23356494)

### 传送门

[题目传送门](https://atcoder.jp/contests/abc480/tasks/abc480_f)

### 简化题意

有 $N$ 块蛋糕，第 $i$ 块大小为 $A_i$，总大小 $S=\sum A_i$，且保证 $S$ 是 $M$ 的倍数。

你可以进行任意次如下操作：

- 选择一块蛋糕，把它切成两块，大小可以不是整数。

求最少需要切多少次，才能把所有蛋糕分成 $M$ 组，使得每组蛋糕的总大小都恰好为 $\dfrac{S}{M}$。

### 题解

- 前置知识：贪心，状压 DP。

因为切蛋糕时可能出现小数，所以先将每块蛋糕的大小乘以 $M$。此时总大小变为 $SM$，而每个人应分到的目标大小变为

$$
s=\frac{S \cdot M}{M}=S
$$

这样所有计算都在整数范围内进行。

对于每一块蛋糕，最优策略是尽量切出若干个大小为 $s$ 的完整份，剩余部分记为 $b_i$。若 $b_i=0$，说明这块蛋糕可以恰好分成若干整份；若 $b_i>0$，则剩余部分需要和其他蛋糕的剩余部分拼接，才能凑成新的完整份。

将所有 $b_i>0$ 的剩余部分取出，形成一个新序列。由于 $N \le 20$，所以考虑状压 DP，用这些剩余部分去拼出尽可能多的完整份。

设：

- `dp[i]` 表示已选蛋糕集合为 `i` 时，最多能少切多少刀；
- `val[i]` 表示集合 `i` 中所有剩余部分的和。

转移时，枚举下一块加入的蛋糕 `j`，新集合为 `i | (1<<j)`。如果加入后 `val[i|(1<<j)] % sum == 0`，说明这些剩余部分又能拼成一个完整份，可以少切一刀。转移式如下：

```cpp
dp[i|(1<<j)]=max(dp[i|(1<<j)],dp[i]+(val[i|(1<<j)]%sum==0));
```

令余数不为 $0$ 的蛋糕块数为 `cnt`，全集为 `M=(1<<cnt)-1`。先按最朴素的切法统计刀数，再减去 DP 求出的最多可节省刀数，答案为：

```cpp
m+cnt-dp[M]-n
```

其中 $m$ 为人数，$n$ 为蛋糕总数。

时间复杂度：$O(2^{cnt}\cdot cnt)$，其中 $cnt\le N\le 20$，可以通过本题。

::::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=20;
int dp[1<<N];
int a[N+5];
int b[N+5];
int n,m;
int val[1<<N];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	int sum=0;
	for(int i=0;i<n;i++){
		cin>>a[i];
		sum+=a[i];
	}
	int cnt=0;
	for(int i=0;i<n;i++)if(a[i]*m%sum)b[cnt++]=a[i]*m%sum;// 取出不为 0 的蛋糕
	int M=(1<<cnt)-1;
	for(int i=0;i<=M;i++)for(int j=0;j<cnt;j++)val[i]+=((i>>j)&1)*b[j];// 预处理 val
	for(int i=1;i<=M;i++)dp[i]=-1e9;
	for(int i=0;i<=M;i++){
		if(dp[i]<0)continue;
		for(int j=0;j<cnt;j++){
			if((i>>j)&1)continue;
			dp[i|(1<<j)]=max(dp[i|(1<<j)],dp[i]+(val[i|(1<<j)]%sum==0));// 转移
		}
	}
	cout<<m+cnt-dp[M]-n;
	return 0;
}
```

::::

---

### 题解 10：题解：AT_abc480_f [ABC480F] Cake Cutting

- 作者：LotleTos_love_BIT（UID 1037200）
- 发布时间：2026-10-25 20:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sn9l6mon

假设这些蛋糕摆放顺序固定，有 $k$ 个蛋糕的交界是 $S\div M$ 的倍数，那么总共要切的刀数是 $M-1-k$。

但是可以摆放成任意顺序，直接枚举顺序 $O(n!)$ 直接超时。

于是考虑状压 DP，设 $f_i$ 表示 $i$ 代表的蛋糕集合在所有排列顺序中最优的顺序在 $S\div M$ 的倍数的位置切，要切的刀数。

那么转移就枚举 $j$，$j$ 在 $i$ 代表的集合中，表示 $j$ 在这个状态里放最后一个。设 $x$ 为 $i$ 对应集合去掉 $j$ 后的状态，$s_k$ 表示集合 $k$ 所有蛋糕的长度和，若 $s_i\equiv 0\pmod{S\div M}$，$f_i\gets \max(f_i,f_x+(s_x\mod sum+A_j)\div sum-1)$ 否则 $s_i\equiv 0\pmod{S\div M}$，$f_i\gets \max(f_i,f_x+(s_x\mod sum+A_j)\div sum)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
long long a[114514];
long long f[1064514];
long long s[1064514];
int main(){
	memset(f,0x3f,sizeof f);
	f[0]=0;
    long long n,m;
	cin>>n>>m;
	long long sum=0;
	for(long long i=1;i<=n;i++){
		cin>>a[i];
		sum+=a[i];
	}
	sum/=m;
	for(long long i=1;i<(1<<n);i++){
		for(long long j=1;j<=n;j++){
			if(i&(1<<(j-1))){
				s[i]=s[i-(1<<(j-1))]+a[j];
				f[i]=min(f[i],f[i-(1<<(j-1))]+((s[i-(1<<(j-1))]%sum+a[j])%sum==0?(s[i-(1<<(j-1))]%sum+a[j])/sum-1:(s[i-(1<<(j-1))]%sum+a[j])/sum));
			}
		}
	}
	cout<<f[((1<<n))-1];
}
```

---

### 题解 11：题解AT_abc480_f【[ABC480F] Cake Cutting】

- 作者：clo201111（UID 1123752）
- 发布时间：2026-10-25 13:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/87fm905t

Atcoder 为数不多的好题！

### 思路
设 $T=\dfrac{S}{M}$，即为每个人分到蛋糕的大小。

首先我们将蛋糕排成一排，那么明显最多只需要切 $M-1$ 次，即在所有 $T$ 的倍数的地方切下，而 $S$ 的地方显然不用切，因此最多切的次数为 $M-1$。但实际不需要切这么多次，因此若某个 $T$ 的倍数的地方本身就是两个蛋糕的分隔处，则这个地方不用切。因此答案就是 $M-1$ 再减去两个蛋糕的分隔处与 $T$ 的倍数的地方重合的最大次数。

注意到 $n\leq 20$，很容易想到状态压缩动态规划。设 $Sum_s$ 表示状态 $s$ 包含的蛋糕总长度，$f_s$ 表示状态 $s$ 最多重合几次。于是有转移：对于新增的 $i$，可以得到状态 $ns$。若 $Sum_{ns}$ 为 $T$ 的倍数而且 $ns$ 不是 $1$ 至 $n$ 的全集，则可以多重合一次，$f_{ns}$ 对 $f_s+1$ 取较大值；否则重合次数没有变化，$f_{ns}$ 直接对 $f_s$ 去较大值。时间复杂度 $O(2^n n)$。

### 代码
```cpp
#include<iostream>
#include<stdlib.h>
#include<algorithm>
#include<string.h>
#include<numeric>
#include<vector>
#include<set>
#include<queue>
using namespace std;
int n,m;
long long s,t;
int a[25],f[(1<<20)+5];
long long sum[(1<<20)+5];
__inline int lowbit(int x) {
  return x&(-x);
}
int main() {
  ios::sync_with_stdio(0);
  cout.tie(0);
  cin>>n>>m;
  for(int i=1;i<=n;i++) {
    cin>>a[i];
    s+=a[i];
  }
  t=s/m;
  for(int state=1;state<1<<n;state++)
    sum[state]=sum[state^lowbit(state)]+a[__builtin_ctz(state)+1];
  memset(f,-1,sizeof f);
  f[0]=0;
  for(int state=0;state<1<<n;state++)
    if(f[state]!=-1) {
      for(int i=1;i<=n;i++) {
        if(state&(1<<(i-1)))
          continue;
        int nstate=(state|(1<<i-1));
        if(sum[nstate]%t==0 && nstate!=(1<<n)-1)
          f[nstate]=max(f[nstate],f[state]+1);
        else
          f[nstate]=max(f[nstate],f[state]);
	  }
	}
  cout<<m-1-f[(1<<n)-1]<<'\n';
}

```

[Atcoder AC 记录](https://atcoder.jp/contests/abc480/submissions/80370235)

---

### 题解 12：题解：AT_abc480_f [ABC480F] Cake Cutting

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2026-10-20 16:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mpqtfs8q

咋都没证明。

考虑感性胡一下尽量保留整块的方案。将蛋糕按照某种排列排成一行，然后酱紫切。

![](https://cdn.luogu.com.cn/upload/image_hosting/dxfczz70.webp)

进一步地，将蛋糕分成若干组（不切），每组的蛋糕大小为 $\displaystyle\frac{\sum a_i}{m}$ 的倍数，答案即为 $m-$ 组数最大值。

考虑状压 dp 维护组数最大值。状态维护蓝色的蛋糕选了哪些。当选择蓝色蛋糕的大小和为 $\displaystyle\frac{\sum a_i}{m}$ 的倍数组数增加。

![](https://cdn.luogu.com.cn/upload/image_hosting/do1m80ge.webp)

为啥上文感性做法最优？

考虑如果一个人（不妨为人 $0$）分到了 $k(k>2)$ 块**切过**的蛋糕，这些蛋糕被人 $0,1,2,...,p$ 分配，需要切的数量最小如图。

![](https://cdn.luogu.com.cn/upload/image_hosting/2bakv51d.webp)

至少需要 $p$ 刀。而用上文做法至多需要 $p$ 刀。

所以每个人最多分到 $2$ 块切过的蛋糕，而且不可能所有人都分到 $2$ 块（不然要切 $m$ 刀，显然更劣）。然后不难发现上文做法是对的。

---

### 题解 13：题解：AT_abc480_f [ABC480F] Cake Cutting

- 作者：langni（UID 1225154）
- 发布时间：2026-10-19 17:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ijvsxylf

## 思路

以下设 $sum=\sum_{i=1}^NA_i$，$d=\frac{sum}{M}$。

问题可以转化为：我们把所有蛋糕划分成一些集合，使得所有集合中，大小的总和都是 $d$ 的倍数，并最大化划分集合的数量，设为 $k$，则最后的答案显然为 $M-k$。因为对于一个包含的数的和为 $x$ 的集合，我们需要 $\frac{x}{d}-1$ 次切割使其变成需要的蛋糕。\
对于一个划分集合的方案，我们显然可以将所有处在相同集合的 $A_i$ 放在一起，形成一个 $A$ 的排列。则两个集合的分界线处的前缀和一定是 $d$ 的倍数，并且所有前缀和为 $d$ 的倍数的位置都可以作为集合的分界线。\
因此原问题就相当于对于所有 $A$ 的排列，最大化前缀和（不包含 $0$）中 $d$ 的倍数的数量。\
考虑到 $N$ 很小，因此使用状压 dp。\
设 $dp_S$ 为已经排完下标集合为 $S$ 中的数，前缀和为 $d$ 的倍数的位置数量的最大值，则有转移：

$$
dp_S\gets\max_{x\in S}\{dp_{S\setminus \{x\}}\}+[\operatorname{Sum}(S)\bmod d=0]
$$

其中 $\operatorname{Sum}(S)$ 表示 $S$ 中所有元素的 $A_i$ 的和，即 $\sum_{i\in S}A_i$。\
则最后的答案为：

$$
M-dp_{\{1,2,\cdots,N\}}
$$

输出即可。

时间复杂度 $O(N2^N)$，空间复杂度 $O(2^N)$。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int MAXN = 25;
const int MASK = 1 << 20;
int n, m, a[MAXN], dp[MASK], sum[MASK], lg[MASK], s = 0;

signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	
	cin >> n >> m;
	for (int i = 1; i <= n; ++i) {
		cin >> a[i];
		s += a[i];
	}
	s /= m; // 这里的 s 就是文中的 d
	for (int i = 1; i <= n; ++i) lg[1 << (i - 1)] = i; // 预处理每个状态代表的下标
	memset(dp, 0xf0, sizeof(dp));
	
	int full = (1 << n) - 1;
	for (int i = 1; i <= full; ++i) {
		int j = i & (-i); // 计算 lowbit
		sum[i] = sum[i ^ j] + a[lg[j]]; // 预处理 Sum(S)（其实也可以在 dp 时 O(N) 计算）
	}
	
	dp[0] = 0;
	for (int i = 1; i <= full; ++i) {
		for (int j = 1; j <= n; ++j) {
			if (i & (1 << (j - 1))) {
				dp[i] = max(dp[i], dp[i ^ (1 << (j - 1))]); // 转移
			}
		}
		if (dp[i] >= 0 && sum[i] % s == 0) ++dp[i]; // 记得加上 [Sum(S) mod d = 0]
	}
	cout << m - dp[full] << '\n';
}
```

---

### 题解 14：AT_abc480_f

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-10-17 22:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8z003e4s

首先需要发现最多只用切 $m-1$ 刀。因为只有 $m$ 个人，我们确定一个顺序 $\pi$，那么按着顺序切，即使在无脑切的情况下也只会有 $m-1$ 刀。

接下来就要确定一个顺序 $\pi$，使得能省的刀数最多。发现 $n\le 20$，直接状压。$f_S$ 表示集合 $S$ 能省的最多刀数。转移是简单的，枚举下一个状态 $S'$：

$$
f_{S'}=\min\{f_S\}+w(S')
$$

$w(S')$ 就表示能状态 $S'$ 能不能省一次刀数。显然当 $\sum_{i\in S'}a_i\bmod w = 0$ 时 $w(S')=1$，否则为 $0$。答案 $m-f_{\text{全集}}$。

---

