# AT_arc126_d [ARC126D] Pure Straight

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 位运算, 状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc126_d

## 题目描述

给定一个由 $N$ 项组成的正整数序列 $A = (A_1, A_2, \ldots, A_N)$。每个 $A_i$ 都是 $1, 2, \ldots, K$ 中的某一个数。

你可以对该数列进行如下操作任意次：

- 交换相邻的两个元素。也就是说，可以选择满足 $|i-j|=1$ 的 $i, j$，交换 $A_i$ 和 $A_j$。

请你求出，为了使数列 $A$ 满足以下条件，所需的最小操作次数：

- 数列 $A$ 包含 $(1, 2, \ldots, K)$ 作为一个连续子序列。也就是说，存在某个正整数 $n$，$1 \leq n \leq N-K+1$，使得 $A_n = 1, A_{n+1} = 2, \ldots, A_{n+K-1} = K$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $K$  
> $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出使数列 $A$ 满足条件所需的最小操作次数。

## 样例

### 样例输入 #1

```text
4 3
3 1 2 1
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
5 5
4 1 5 2 3
```

### 样例输出 #2

```text
5
```

### 样例输入 #3

```text
8 4
4 2 3 2 4 2 1 4
```

### 样例输出 #3

```text
5
```

## 提示

## 限制条件

- $2 \leq K \leq 16$
- $K \leq N \leq 200$
- 每个 $A_i$ 等于 $1, 2, \ldots, K$ 中的某一个
- 数列 $A$ 至少包含 $1, 2, \ldots, K$ 中的每一个数各至少一次

## 样例解释 1

例如，按如下方式操作是最优的：

- 交换 $A_1$ 和 $A_2$，$A$ 变为 $(1,3,2,1)$。
- 交换 $A_2$ 和 $A_3$，$A$ 变为 $(1,2,3,1)$。
- 此时 $A_1 = 1, A_2 = 2, A_3 = 3$，满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：[ARC126D] Pure Straight 题解

- 作者：syta（UID 505643）
- 发布时间：2023-09-20 11:01
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/y9a55ol5

首先考虑 $dp$ 数组的含义，$dp_{S,i}$ 表示 $S$ 中的元素是有序的，且均已经跨过了第 $i$ 位所得到的最小代价。

对于 $i$ 号元素，枚举每一个合法的 $dp_{S,i-1}$ 进行转移，有两种情况：

- $i$ 号元素和集合 $S$ 并在一起，当且仅当 $S$ 中不含 $a_i$ 时可以进行，这样是不需要跨过的，就相当于它们都来找第 $i$ 位，然后第 $i$ 位要冒泡排序一下插进去，也即加上逆序对个数。

	具体来说，$dp_{S \bigcup a_i,i}=\min dp_{S,i-1}+calc(S,a_i)$，$calc(S,a_i)$ 表示计算 $S$ 中比 $a_i$ 大的元素个数。
   
- $i$ 号元素不和集合 $S$ 并在一起，这个没有进行条件，所以 $S$ 中的所有元素都要跟着跨过 $i$ 号元素，$dp_{S,i}=dp_{S,i-1}+\min(\operatorname{popcount}(S),k-\operatorname{popcount}(S))$ 。

	那这里为什么是取 $\min$ 呢，相当于有一个隔板，两边都有数，要把一边的数移到另一边，那肯定是移动小的一边，所以更改一下 $dp$ 数组的含义，为 $S$ 中的元素是有序的，且 $S$ 已经跨过了第 $i$ 位**或** $\overline{S}$ 已经从 $i$ 后面跨到了前面所得到的最小代价。
    
至此本题就结束了，容易发现和背包一样，倒着循环可以省掉 $i$ 这一维。

```cpp
#include <bits/stdc++.h>
using namespace std;
int n,k;
int dp[1<<16];
int calc(int s,int x){
	s&=(~((1<<x)-1));
	return __builtin_popcount(s);
}
int main(){
	scanf("%d%d",&n,&k);
	memset(dp,0x3f,sizeof dp);
	dp[0]=0;
	for(int i=1;i<=n;i++){
		int x;
		scanf("%d",&x);
		x--;
		for(int S=(1<<k)-1;~S;S--){
			if(!((S>>x)&1)) dp[S|(1<<x)]=min(dp[S|(1<<x)],dp[S]+calc(S,x));
			dp[S]+=min(__builtin_popcount(S),k-__builtin_popcount(S));
		}
	}
	printf("%d",dp[(1<<k)-1]);
	return 0;
}
```

---

### 题解 2：「题解」ARC126D Pure Straight

- 作者：do_while_true（UID 223298）
- 发布时间：2022-11-05 10:01
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ktk4d7ch

状压 dp + 费用提前计算。

考虑假如已经确定好了选出那些数（称作标记点），计算一下代价。

毛估估贪心就是先让它们尽量靠中间聚在一起，然后内部再算算逆序对。

尝试把这个东西均摊到每一个位置上，首先是让它们聚在标记点的中位数附近，那么每一个非标记点的代价就是左右两侧标记点个数的 $\min$（有这么多标记点要跨过它）。

对于标记点内部的交换，那就是算下逆序对。

这里要将代价均摊到每一个位置上是为了方便 dp 的过程中每加入一个点来计算代价，比较类似费用提前计算的思想。

从前往后枚举 $i$，设 $f_S$ 为考虑标记点集合是 $S$ 的代价，转移的时候枚举当前这个是否是标记点：

- 标记点：代价为以它为结尾的逆序对个数；
- 非标记点：$\min(\operatorname{popcount}(S),k-\operatorname{popcount}(S))$，左右两侧标记点个数的 $\min$．


[Code](https://atcoder.jp/contests/arc126/submissions/26044778)

---

### 题解 3：AT_arc126_d

- 作者：_luanyi_（UID 300313）
- 发布时间：2024-09-05 11:13
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nx814qwg

虽然这道题做法已经被说烂了，但是作为一道卡了我半个小时的 ARC 的 D，我想分享一下我的做题思路。

首先，这道题如果保证了 $A$ 是排列就是一个简单题了。发现 $K$ 很小，可能可以往状压方向去想。

一开始我试图使用 $dp_{i,S}$ 表示以 $i$ 位置开头接下来有一个 $[1,K]$ 的子集 $S$ 所需要的最小代价。但是这样难以操作，因为没有保留数与数之间的位置关系，以及这是一个看似有后效性的 dp，看起来没什么前途。

尝试手模样例以获得一些思路。发现对于样例 $3$，为了达到 $5$ 次操作需要将唯一的一个 $1$ 一直向左移动，两次移动后 $1$ 到了位置 $5$，发现出现了排列 $a_{[3,6]}=[3,2,1,4]$。接下来的三次操作就是对于这个排列冒泡排序，发现操作次数恰好就是逆序对数量。

于是我们有了一些简单的观察后，可以有以下想法：

首先，最优的答案大概是两边的一些数集中到中间某个位置形成一个排列，然后再在排列内进行冒泡排序。

其次，如果要集中到位置 $i$，以数字 $2$ 为例，左边有两个 $2$（比如，$i=5,a_{[1,5]}=[1,2,3,2,1]$），不一定是只选择靠近 $i$ 的那个 $2$ 是最优的，因为可能使得逆序对增加，反而不优。

所以，如果使用 dp，我们要试图把移动的距离和逆序对数量这两个会印象到操作数量的信息一起刻画进去。

发现先集中再排序和边集中边排序是等价的，原因就是排序的操作数量就是逆序对数量，逆序对数量不变操作数量不变。

因此，状态就呼之欲出了。

---

令 $f_{i,S}$ 表示只考虑了前 $i$ 位，$a_{[i-|S|+1,i]}$ 的数恰好是集合 $S$ 中的所有数的升序排列，所需要的最小操作次数。

考虑怎么求这个东西。

对于第 $i$ 位，如果不选这个数，那么 $f_{i,S}=f_{i-1,S}+|S|$，其中 $|S|$ 的贡献就是 $a_{[i-|S|+1,i]}$ 中的每一个数都要往后移动一位。

如果选第 $i$ 位，那么首先需要有 $a_i\in S$，那么 $f_{i,S}=f_{i-1,S\backslash\{i\}}+\sum\limits_{j\in S}[j>i]$，其中 $\sum\limits_{j\in S}[j>i]$ 的贡献就是把 $a_i$ 加进去时为了使 $S$ 中的数升序排列所需要花费的操作次数，也即，逆序对数量。

那么这样我们就可以在 $O(n2^k)$ 的复杂度内求出 $f$ 了。

类似地我们也可以定义 $g_{i,S}$ 表示只考虑了后 $i$ 位，$a_{[i,i+|S|-1]}$ 的数恰好是集合 $S$ 中的所有数的升序排列，所需要的最小操作次数。转移是类似的。

考虑如何计算答案。发现有了 $f,g$ 之后我们可以很轻松的计算出排列集中在位置 $i$ 的答案。

枚举左边的集合以及右边的集合，答案就是 $\min\limits_{S_r=U\backslash S_l}\left(f_{i,S_l}+g_{i+1,S_r}+\sum\limits_{l\in S_l}\sum\limits_{r\in S_r}[l>r]\right)$，其中 $U=[1,K]$。后面那部分算的是合并序列时逆序对的贡献。



计算单个 $i$ 的答案复杂度是 $O(2^KK^2)$ 的，瓶颈在于逆序对计数，容易被优化至 $O(2^KK)$。

那么只需要对于每一个 $i$ 都枚举一遍就好了，复杂度 $O(n2^KK)$，恰好可过。听说可以使用高妙的位运算把 $K$ 去掉，但没必要。其实是我不会。

```cpp
#define fq(i,a,b) for (int i = (a); i <= (b); i++)
#define fnq(i,a,b) for (int i = (a); i < (b); i++)
#define nfq(i,a,b) for (int i = (a); i >= (b); i--)

#define int ll
typedef long long ll;

const int maxn = 210;
int n, k;
int a[maxn];
int bitcnt(int x) {return __builtin_popcount (x);}
int f[maxn][1 << 16], g[maxn][1 << 16];
signed main () {
	cin >> n >> k;
	fq (i, 1, n) cin >> a[i];
	fq (i, 1, n) --a[i];
	memset (f, 0x3f, sizeof f);
	f[0][0] = 0;
	fq (i, 1, n) {
		fnq (st, 0, 1 << k) {
			f[i][st] = min (f[i][st], f[i-1][st] + bitcnt(st));
			if ((st >> a[i])&1) {
				int sst = st ^ (1 << a[i]);
				int x = f[i-1][sst];
				fnq (j, a[i]+1, k) if ((sst >> j) & 1) ++x;
				f[i][st] = min (f[i][st], x);
			}
		}
	}
	memset (g, 0x3f, sizeof g);
	g[n+1][0] = 0;
	nfq (i, n, 1) {
		fnq (st, 0, 1 << k) {
			g[i][st] = min (g[i][st], g[i+1][st] + bitcnt(st));
			if ((st >> a[i])&1) {
				int sst = st ^ (1 << a[i]);
				int x = g[i+1][sst];
				fnq (j, 0, a[i]) if ((sst >> j) & 1) ++x;
				g[i][st] = min (g[i][st], x);
			}
		}
	}
	int ans = 1e18;
	fnq (i, 1, n) {
		fnq (stl, 0, 1 << k) {
			int str = (1 << k) - 1 - stl;
			int cnt = 0, cc = 0;
			fnq (j, 0, k) if ((str >> j) & 1) ++cc;
			else cnt += cc;
			ans = min (ans, f[i][stl] + g[i+1][str] + cnt);
		}
	} cout << ans << endl;
	return 0;
}
```

略显繁琐，在众多精简的题解中显得幽默。

---

### 题解 4：AT_arc126_d [ARC126D] Pure Straight 题解

- 作者：5k_sync_closer（UID 388651）
- 发布时间：2023-07-24 21:05
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/igenjjo6

设最后连续的 $1\dots k$ 为关键点。

可以发现，一定有一种最优解是，先把关键点交换到一起，再把关键点排序。

第一步把关键点交换到一起，对于每个非关键点，都有把其左的关键点移到其右，把其右的关键点移到其左两种方案，则其贡献为其两边关键点数之 $\min$。

第二步把关键点排序，每个关键点的贡献即为其形成的逆序对数，钦定其为值较小的一个。

设 $f_{i,S}$ 为在 $a_{[1,i]}$ 中选定值 $\in S$ 的关键点，$a_{[1,i]}$ 的贡献和最小值。

考虑从 $f_{i-1}$ 转移到 $f_i$，分类讨论 $a_i$ 是否关键点：

- $a_i$ 为关键点，则 $\forall S|a_i\notin S,f_{i,S\cup\{i\}}\gets\min\{f_{i,S\cup\{i\}},f_{i-1,S}+|S\cap(a_i,\infty)|\}$。
- $a_i$ 为非关键点，则 $\forall S,f_{i,S}\gets\min\{f_{i,S},f_{i-1,S}+\min(|S|,k-|S|)\}$。

答案即为 $f_{n,\{x\in\mathbf{N}_+|1\le x\le k\}}$。

```cpp
#include <cstdio>
#include <cstring>
#include <algorithm>
using namespace std;
int n, k, f[1 << 16];
int main()
{
    memset(f, 0x3f, sizeof f);
    f[0] = 0;
    scanf("%d%d", &n, &k);
    for (int i = 0, x; i < n; ++i)
    {
        scanf("%d", &x);
        --x;
        for (int S = (1 << k) - 1; ~S; --S)
            if (f[S] != 0x3f3f3f3f)
            {
                if (!(S & 1 << x))
                    f[S | 1 << x] = min(f[S | 1 << x], f[S] + __builtin_popcount(S & ~((1 << x) - 1)));
                f[S] += min(__builtin_popcount(S), k - __builtin_popcount(S));
            }
    }
    printf("%d", f[(1 << k) - 1]);
    return 0;
}
```

---

### 题解 5：ARC126D

- 作者：Rolling_star（UID 510649）
- 发布时间：2023-07-24 17:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/h7ta6ev1

首先可以考虑对于最后组成连续 $k$ 个数的 $k$ 项，一定是先聚集在一个地方然后冒泡排序，所以这个交换次数可以拆成聚集在一起需要的次数和冒泡排序的次数（也就是逆序对个数）。

设状态 $f_{i,S}$ 表示考虑到第 $i$ 项，最终的 $k$ 个数情况为 $S$，则我们对于每个数有两种转移方式：

1. $i$ 作为最后的 $k$ 个数出现，其贡献为 $i$ 作为末尾的逆序对数目。
2. $i$ 不作为最后的 $k$ 个数出现，那么因为最后 $k$ 个数要聚集在一起，所以要不就是 $i$ 左边的最终项全到 $i$ 右边，要么就是反过来，所以这个贡献为 $\min(\operatorname{popcount}(S),k-\operatorname{popcount}(S))$。

然后发现倒序枚举 $S$ 可以滚掉一位，时间复杂度为 $O(2^kn)$。

```cpp
#include<bits/stdc++.h>
#define N 205
#define bitcnt __builtin_popcount
#define inf 0x3f3f3f3f
using namespace std;

int n,k,a[N],f[1<<16],ans=inf,range;
vector<int> vec[N];

int main(){
    cin>>n>>k;
    for(int i=1;i<=n;i++) scanf("%d",a+i),a[i]--;
    memset(f,0x3f,sizeof(f));
    f[0]=0;range=(1<<k)-1;
    for(int i=1;i<=n;i++){
        for(int j=range;j>=0;j--){
            int cnt=bitcnt(j);
            if(!(j&(1<<a[i]))) f[j|(1<<a[i])]=min(f[j|(1<<a[i])],f[j]+bitcnt(j&(~((1<<a[i])-1))));
            f[j]+=min(cnt,k-cnt);
        }
    }
    cout<<f[range];
}
```

---

### 题解 6：题解：AT_arc126_d [ARC126D] Pure Straight

- 作者：Zack1219（UID 1457741）
- 发布时间：2026-08-13 19:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lotnu4q4

好题！

### 题目描述

给定正整数序列 $A=(A_1,A_2,\cdots,A_N)$，$A_i\in\{1,2,\cdots,K\}$，可以交换相邻元素，问至少交换多少次可以使得 $A$ 中出现 $(1,2,\cdots,K)$ 作为**连续子序列**。

数据范围：$2\leq K\leq 16$，$K\leq N\leq 200$，$A$ 中至少包含 $1,2,\cdots,K$ 中每个数各一次。

### 思路

看到 $K$ 的范围，就知道该状压 dp 了。

为了状压的便利，我们先把将所有的 $A_i$ 自减，使得其范围变成 $[0, K)$。

怎么状压呢？容易想到肯定是枚举最终排列中每个数是否被选过，这样就可以进行 dp 了。

于是我们定义：$dp_{i, S}$ 表示已经考虑了前 $i$ 个数，并且在处理了 $i$ 之后已经被选中的数状态为 $S$ 的最少移动次数。

但是！这样就出现一个很麻烦的事：如果这样直接进行传统的 dp，我们需要记录 $S$ 里的数出现的位置，但是记录的话无疑时间空间都爆炸（$\mathrm{O}(N^2\cdot2^K)$），是万万不能接受的。

我们不妨考虑一下，这道题的交换是怎么样的。

1. 不选中元素与不选中元素交换：显然是浪费次数，不要。
2. 不选中元素与选中元素交换：这是为了使选中的元素在一起，可以在不选中的元素计数一次。
3. 选中元素和选中元素交换：这是为了使得选中元素的顺序正确，这里我选择在后者计数。

Ok，现在我们来重审一下之前的 $dp_{i, S}$，由于每个元素都会被枚举到，这次我们不考虑整体的次数，每次只考虑一个元素的移动次数：

- 如果 $i$ 不被选中，那么它就是作为未选中元素出现，所以它需要使得它两侧的选中元素在一起。  
  它左边被选中的元素个数就是 $S$ 二进制表示中 $1$ 的个数（$\operatorname{popcount}(S)$），右边被选中元素个数就是 $S$ 二进制表示中前 $K$ 位中 $0$ 的个数（$K - \operatorname{popcount}(S)$）。  
  那么我们直接得到状态转移方程：
  $$dp_{i, S}=dp_{i - 1, S} + \min\{\operatorname{popcount}(S), K-\operatorname{popcount}(S)\}$$
- 如果 $i$ 元素被选中了（前提条件是 $S$ 中包含 $A_i$，即 $\left \lfloor\frac{S}{2^{A_i}} \right \rfloor \operatorname{and} 1$），那么我们需要计算它需要跟前面的已选中数交换的次数。  
  容易发现，我们需要交换的次数是 $S$ 二进制表示中位数高于 $A_i$ 的 $1$ 的个数，即 $\operatorname{popcount}(\left\lfloor \frac{S}{2^{A_i + 1}}\right\rfloor)$。
  直接得到转移方程：
  $$dp_{i, S} = dp_{i - 1, S \operatorname{xor} 2^{A_i}} + \operatorname{popcount}(\left\lfloor \frac{S}{2^{A_i+1}}\right\rfloor)$$

最后两个情况取 $\min$ 就对啦~

小细节：初始化直接将 $dp_{0,0}$ 赋值为 $0$，将其他值赋值为无穷大，因为在不考虑任何一个数的情况下，已经选的数肯定是空，而这种情况没有任何交换代价。

答案就直接输出 $dp_{N,2^K - 1}$ 即可。

时间复杂度 $\mathrm{O}(2^K\cdot N)$。

### 代码

代码非常简短：

```cpp
#include <bits/stdc++.h>
using namespace std;

int n, k;
int a[205];
int dp[205][1 << 16];

int main()
{
    scanf("%d%d", &n, &k);
    for (int i = 1; i <= n; i++)
    {
        scanf("%d", &a[i]);
        a[i]--;
    }
    memset(dp, 127, sizeof(dp));
    dp[0][0] = 0;
    for (int i = 1; i <= n; i++)
    {
        for (int j = 0; j < (1 << k); j++)
        {
            dp[i][j] = min(dp[i][j], dp[i - 1][j] + min(__builtin_popcount(j), k - __builtin_popcount(j)));
            if ((j >> (a[i])) & 1)
                dp[i][j] = min(dp[i][j], dp[i - 1][j ^ (1 << a[i])] + __builtin_popcount(j >> (a[i] + 1)));
        }
    }
    printf("%d\n", dp[n][(1 << k) - 1]);
    return 0;
}
```

---

### 题解 7：[ARC126D] Pure Straight 题解

- 作者：User_Unauthorized（UID 746760）
- 发布时间：2023-07-24 17:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c9urxsvg

## 题意
给定一个有 $N$ 个正整数的序列 $A=(A_1,A_2,\cdots,A_N)$，且 $A_i \in \left[1,K\right]$。

你可以对这个序列做如下操作若干次。
> 交换两个相邻的元素，也就是选出 $i$ 和 $j$ 满足 $\lvert i - j\rvert = 1$ 并交换 $A_i$ 和 $A_j$。

找到最小的操作数使 $A$ 满足如下条件。
> $A$ 包含 $(1,2,\cdots,K)$ 作为一个相接的子序列，也就是对于任意正整数 $n \le N−K+1$ 满足 $A_n=1,A_{n+1}=2,\cdots,A_{N−K+1}=K$。

$2 \le K \le 16, K \le N \le 200$。

## 题解

设 $f_{i,S}$ 表示在前 $i$ 个元素中选取的数字构成集合 $S$ 并将其按序排列并将其末尾元素移动到 $i$ 的最小操作次数。

转移的话考虑两种情况：
- 将数 $A_i$ 加入集合 $S$，那么贡献为当前集合中比 $A_i$ 大的数的个数，即逆序对个数；
- 不将数 $A_i$ 加入集合 $S$，那么贡献可以考虑将在 $S$ 中的数全部右移或将未在 $S$ 中的数全部左移，两种操作方案取 $\min$ 即可。

复杂度为 $\mathcal{O}(n2^k)$，可以通过本题。

## Code
```cpp
//D
#include <bits/stdc++.h>

typedef int bitType;
typedef int valueType;
typedef std::vector<valueType> ValueVector;

typedef std::function<valueType(bitType)> BitCountFunction;

constexpr valueType MAX = INT_MAX >> 1;

int main() {
    valueType N, K;

    std::cin >> N >> K;

    bitType const S = (1 << K) - 1;

    ValueVector source(N);

    for (auto &iter: source)
        std::cin >> iter;

    BitCountFunction count = [](bitType n) -> valueType {
        return __builtin_popcount(n);
    };

    ValueVector dp(S + 1, MAX);

    dp[0] = 0;

    for (valueType i = 0; i < N; ++i) {
        bitType const mask = (1 << (source[i] - 1)) - 1, bit = 1 << (source[i] - 1);

        for (bitType j = S; j >= 0; --j) {
            if ((j & bit) == 0)
                dp[j | bit] = std::min(dp[j | bit], dp[j] + count(j & (~mask)));

            dp[j] = dp[j] + std::min(count(j), K - count(j));
        }
    }

    std::cout << dp[S] << std::endl;

    return 0;
}
```

---

### 题解 8：题解：AT_arc126_d [ARC126D] Pure Straight

- 作者：TP2010（UID 1636468）
- 发布时间：2026-10-12 08:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rbkxr79x

又是状压。

**my thinking**

考虑一个动态维护的过程。

我们每次处理 $[1,i]$，然后在过程中可以选择一些元素参与到最后的连续段中。记已经选择的元素的值域集合为 $S$，我们需要在 $[1,i]$ 处理结束时，把 $S$ 按照升序排列，放在 $[i-|S|+1,i]$ 的位置。

然后每次考虑把 $a_{i+1}$ 加入进来：

- 在加入后，我们考虑如何花费最少的次数使得重新升序排在 $[i-|S|+1,i+1]$ 的区域。

- 直接把所有比 $a_{i+1}$ 大的元素交换到后面即可，花费就是 $S$ 中比 $a_{i+1}$ 大的元素个数，借助位运算可以 $O(1)$ 算。

然后考虑不加入 $a_i$ 的情况，直接把我们选出来的元素整体往后平移即可，代价为 $|S|$。

but，假了，这样的话不能考虑右边元素往左边来的情况。

---

在上面的做法上做一点修改：

- 首先，我们把操作分两步：

- 先选出一些位置参与组成最后的连续段，再把它们聚到一起。

- 然后，考虑把它们内部排序，根据冒泡排序结论，最少的交换次数就是逆序对数。

由于逆序对数，和把元素聚在一起的最小交换次数不会相互影响，可以分开统计。

在上面的第一种转移还是不变。

对于第二种转移，我们考虑做一些贪心的改动：

- 这里相当于是在把元素聚在一起，这里可以考虑做一个相对移动，可以注意到后面的还没有选入的元素如果都向左移动一步。

- 于是代价改为 $\min(|S|,k-|S|)$。

复杂度 $O(n2^k)$。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define LG(x) (31^__builtin_clz(x))
#define ll long long 
#define pii pair<int,int>
#define x first
#define y second
const int N=205,mod=998244353,inf=1e9+7;

namespace Fastio{
    #define SIZIO (1<<22)
    #define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
    #define pc(c) ((wrp==wbuf+SIZIO)&&(fwrite(wbuf,1,SIZIO,stdout),wrp=wbuf),(*wrp++)=c)
    char buf[SIZIO+1],*rp1,*rp2;
    char wbuf[SIZIO+1],*wrp=wbuf;
    inline int read(){
        int d=0,f=0;char ch=gc();
        while (!isdigit(ch)) f|=(ch=='-'),ch=gc();
        while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
        return f?-d:d;
    }
    inline void read(char &c){c=gc();while(c<33||c>126) c=gc();}
    inline void cmax(int &x,int y) {(x<y)&&(x=y);} 
    inline void cmin(int &x,int y) {(x>y)&&(x=y);} 
    inline void cmax(ll &x,ll y) {(x<y)&&(x=y);} 
    inline void cmin(ll &x,ll y) {(x>y)&&(x=y);} 
};using namespace Fastio;

inline void add(int &x,int y) {x+=y;(x>=mod)&&(x-=mod);}

int n,k,a[N];

int f[2][1<<17],s[20];

inline int w(int S,int i){return __builtin_popcount(S&s[i]);}

signed main(){
    n=read(),k=read();
    for (int i=1;i<=n;i++) a[i]=read();
    for (int i=0;i<=k;i++) s[i]=~((1<<i)-1);
    for (int i=0;i<(1<<k);i++) f[0][i]=f[1][i]=inf;
    f[0][0]=0;
    for (int i=1;i<=n;i++){
        for (int S=0;S<(1<<k);S++)if (f[i-1&1][S]<inf){
            int cnt=__builtin_popcount(S);
            if (!((S>>a[i]-1)&1))
                cmin(f[i&1][S|(1<<a[i]-1)],f[i-1&1][S]+w(S,a[i]-1));
            cmin(f[i&1][S],f[i-1&1][S]+min(cnt,k-cnt));
            f[i-1&1][S]=inf;
        }
    }
    printf("%d\n",f[n&1][(1<<k)-1]);
    return 0;
}
```
:::

---

### 题解 9：题解：AT_arc126_d [ARC126D] Pure Straight

- 作者：RpUtl（UID 731650）
- 发布时间：2026-10-01 16:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/70t148fw

哦，感觉是比较简单的题目，但是有个小细节卡了一下。

手摸样例后不难得出一个比较简单的 dp。设 $f_{i,S}$ 表示考虑了前 $1\sim i$ 个位置，此时存在一个长度为 $|S|$ 的连续上升子序列，元素构成集合 $S$，结尾位于 $i$ 这个位置。

考虑对于 $i+1$，分类讨论：

- 不把 $a_{i+1}$ 加入连续子序列

要让整个长度为 $|S|$ 的子序列跨过 $i+1$，即 

$$f_{i+1,S}\gets f_{i,S}+|S|$$

- 把 $a_{i+1}$ 加入连续子序列

转移的前提是 $a_{i+1}\notin S$，代价为 $S$ 中比 $a_{i+1}$ 的数字个数，记为 $w(S,a_{i+1})$。即

$$f_{i+1,S\cup \{a_{i+1}\}}\gets f_{i,S} + w(S,a_{i+1})$$

这样转移是有问题的，具体在于第一类转移，当 $|S|>k-|S|$ 之后，我们与其让 $S$ 整个集合跨过 $i+1$，不如让后面的 $U\setminus S$ 集合跨过 $i+1$ 代价更小。这里的 $U=\{1,2,3,\dots,k\}$。

找到了问题其实处理起来就比较简单了，一种方法是前缀后缀做一个状压然后拼接起来，这是容易的，但是可能会稍微麻烦一些。

一个更简单的做法是费用提前计算，即将转移式改写为

$$f_{i+1,S}\gets f_{i,S}+\min(|S|,k-|S|)$$

正确新显然，综上，我们在 $O(n2^k)$ 的时间复杂度内解决了这个问题。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int M = (1 << 16);
const int inf = 0x3f3f3f3f;
int n, k, f[2][M], ans, a[205], popc[M];
inline void cmin(int &u, int v) { u = min(u, v); }
int main() {
	cin >> n >> k; ans = inf;
	for (int i = 1; i <= n; i++) cin >> a[i], a[i]--;
	memset(f, 0x3f, sizeof(f)); f[0][0] = 0;
	for (int S = 1; S < (1 << k); S++) {
		popc[S] = popc[S ^ (S & -S)] + 1;
	}
	for (int i = 1; i <= n; i++) {
		int o = (i & 1);
		for (int S = 0; S < (1 << k); S++) {
			cmin(f[o][S], f[o ^ 1][S] + min(popc[S], k - popc[S]));
			if (!((S >> a[i]) & 1)) {
				cmin(f[o][S | (1 << a[i])], f[o ^ 1][S] + popc[S >> a[i]]);
			}
			f[o ^ 1][S] = inf;
		}
		ans = min(ans, f[o][(1 << k) - 1]);
	}
	cout << ans << '\n';
	return 0;
}
```


如有错误，请指出。

---

### 题解 10：[ARC126D] Pure Straight

- 作者：Trump_（UID 539200）
- 发布时间：2023-07-25 11:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/js1hdupv

我们这道题要用逆天的 dp 做（考场没想到），考试后也是请教了巨佬才明白。

题意有很多题解都讲的很好，就不在这里过多赘述了。

看到 $k \leq 16$ 的时候，我们可以想到用 $2^k$ 的时间复杂度来做，因此就会自然的想到状态压缩 dp。

我们设 $dp_{i,S}$ 表示转移到第 $i$ 个元素时，我们选取元素所构成的集合为 $S$，这时我们移动的次数为 $dp_{i,S}$。

我们会有两种情况转移过来：选或者不选。

- 选现在的 $a_i$，那么此时加入集合的花费即为比 $a_i$ 大的数的个数。但是可能 $a_i$ 转移到的状态有其他状态转移过来的更优解，所以要取 $ \min $。

- 若不选，我们要么将现在处理好的集合 $S$ 移到现在选的元素 $i$ 的后面，要么将未来可能会移过来的数的花费先加上，也就是先加上 $S$ 的补集的数的个数。这个的大概意思就是说将两边已经排好序的集合不断的向中间靠拢，这样才能保证花费最小。

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <cmath>
#include <cstring>

using namespace std;

int n, k, a[1000000], dp[1000000];

int main() {
	scanf("%d%d", &n, &k);
	for (int i = 1; i <= n; ++ i) {
		scanf("%d", &a[i]);
	}
	memset(dp, 0x3f, sizeof(dp));
	dp[0] = 0;
	for (int i = 1; i <= n; ++ i) {
		int mask = (1 << (a[i] - 1)) - 1, bit = (1 << (a[i] - 1));
		for (int j = (1 << k) - 1; j >= 0; -- j) {
			if ((j & bit) == 0) {
				dp[j | bit] = min(dp[j | bit], dp[j] + __builtin_popcount(j & (~mask)));
			}
			//若能选，就比较一下 
			dp[j] = dp[j] + min(__builtin_popcount(j), k - __builtin_popcount(j));
			//将不选的情况更新 至于为什么不是else 因为我们选了比较的情况下，我们也可以重新选择不选 
		}
	}
	cout << dp[(1 << k) - 1] << endl;
	return 0;
} 
```

---

### 题解 11：Atcoder ARC 126 D - Pure Straight 题解

- 作者：Glacial_Shine（UID 363139）
- 发布时间：2023-05-02 09:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ubqlo94j

# 思路

首先我们看看假设选中 $m$ 个数后的答案。

我们首先现将 $m$ 个数移动到一起，在将他们重新排序。

我们知道，$m$ 个数移在一起时，当位于中间的那个数不动时交换次数最少，于是可以列出式子（$c_i$ 是点 $i$ 的位置）：

$$
\sum_{i = 1}^m |c_{mid} + mid - c_i + i|
$$

我们可以将上面的式子改成如下形式：

$$
-\dfrac{2}{m}\cdot mid + (m \bmod 2) \cdot c_{mid} + \sum_{i = 1}^m c_i^{-1^{i \leq mid}}
$$

此时我们就可以用状压 DP 来做了。

我们首先枚举每个数，在枚举选上这个数后的情况，在 DP 的过程中计算出下面的式子的求和公式里面的值，前面的为常数，并且在加上逆序对个数就可以了。

# 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
int n, m, mid, a[205], f[205][1 << 18], INF = 1e9;
int solve(int state, int i) {
    int sum = 0, t = 0, t1 = 0;
    //t是目前选了多少个数，t1选了的树中比这个数要小的数。
    for (int j = 0; j < m; j++) {
        if (state & (1 << j))
            t++;
        if (a[i] - 1 == j)
            t1 = t;
    }
    return i * (t <= mid ? -1 : 1) + i * (m & 1) * (mid == t) + (t - t1);
    //此时的i就是c值，于是我们把他带进去式子就可以了。
}
int main() {
    scanf("%d%d", &n, &m), mid = (m + 1) / 2;
    for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
    memset(f, 36, sizeof(f));
    for (int i = 0; i <= n; i++) f[i][0] = 0;
    for (int i = 1; i <= n; i++)
        for (int j = 0; j < 1 << m; j++)
            f[i][j] = min(j & (1 << (a[i] - 1)) ? f[i - 1][j ^ (1 << (a[i] - 1))] + solve(j, i) : INF, f[i - 1][j]);
    printf("%d", f[n][(1 << m) - 1] - m / 2 * mid);
    return 0;
}
```

---

### 题解 12：【状压 DP，结论，观察】[ARC126D] Pure Straight

- 作者：ZillionX（UID 283913）
- 发布时间：2022-10-31 16:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4a7km3bg

# Description

给定一个长度为 $n$ 的序列 $a$，其中 $a_i \in [1,k]$，每次可以交换相邻数，求最小的操作次数使得序列存在子区间 $[1, \cdots ,k]$。

$n \le 200, k \le 16$，时限 2s。

# Solution

我们考虑假如已经钦定了区间范围和要选的数的下标序列（单增）。则答案由两部分组成，首先是移到对应位置的距离，其次是逆序对的贡献。

现在我们设 $f_{i,S}$ 表示已经考虑到了第 $i$ 个数，目前已经钦定了集合 $S$ 中的数的最小操作次数。

转移的话同样分两部分：

- 加入 $a_i$，则我们需要加上比 $a_i$ 大的数的逆序对贡献。

- 不加入 $a_i$，则我们可以将 $S$ 中的数整体右移或未在 $S$ 中的数整体左移，取 $\min$ 即可。

时间复杂度 $\mathcal O(n 2^k)$。

# Code

```cpp
const int S=(1<<16)+5,inf=1e9;
int n,m,f[S];
int main() {
	mes(f,0x3f);
	scanf("%d%d",&n,&m);
	f[0]=0;
	for (int i=0;i<n;i++) {
		int x;
		scanf("%d",&x);
		x--;
		for (int j=(1<<m)-1;j>=0;j--) {
			if (f[j]>=inf) continue;
			if (!(j>>x&1)) cmn(f[j|(1<<x)],f[j]+btc(j&(~((1<<x)-1))));
			f[j]+=min(btc(j),btc(j^((1<<m)-1)));
		}
	}
	printf("%d",f[(1<<m)-1]);
	return 0;
}
```

---

### 题解 13：AT_arc126_d [ARC126D] Pure Straight 题解

- 作者：hello_world_djh（UID 450700）
- 发布时间：2022-11-21 15:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o5g77twc

又来给 [do_while_true](https://www.luogu.com.cn/user/223298) 大佬交作业了，所以本篇题解仅仅是对 [该篇题解](https://www.luogu.com.cn/blog/dowhiletrue/solution-at-arc126-d) 进行补充说明的。

本篇题解适用于像我这样的小萌新，那篇题解适合大佬食用。

Part 1：

为什么我们要用状压 dp？

~~因为题解里面写了要用。~~

因为我们要进行对答案集合内的情况取最小值的操作，可以使用 dp。并且 $K \le 16$ 但 $N \le 200$。所以肯定是使用状压 dp 或者倍增优化 dp。又发现是对一个集合里面的数进行的操作，且 $2^K$ 的数组能开下，所以应该是状压 dp。

Part 2：

状态的设计和转移。

~~跟着题解设计就行。~~

我们设 $f_S$ 表示已经将 $S$ 这个集合里的数字将题目要求的顺序排好的代价。我们插入一个新的数，她既可能去前面作为前面的排列中的一个数，也有可能去后面作为后面的排列中的这个数。对于集合整体，既可以将在这个集合里的数汇总起来，也可以将不在这个集合的数交换出去。

综上所述，我们可以得到这样的式子：

$f(S \operatorname{or} 2^x) = \min\{f(S \operatorname{or} 2^x),f(S) + \operatorname{popcount}(s \operatorname{and} (\operatorname{not}(2^x - 1)))\}$

$f(S) = f(S) + \min\{\operatorname{popcount}(S),k - \operatorname{popcount}(S)\}$

Part 3：

上代码！！！！

```cpp
#include <bits/stdc++.h>

namespace hello_world_djh {
    template <typename T>
    T read() {
        T x = 0, f = 1;
        char ch = getchar();
        for (; ch < '0' || ch > '9'; ch = getchar())
            if (ch == '-')
                f = ~f + 1;
        for (; ch >= '0' && ch <= '9'; ch = getchar())
            x = (x << 3) + (x << 1) + (ch ^ '0');
        return x * f;
    }

    const int N = 210, K = 16, INF = 0x3f3f3f3f;
    int n = read<int>(), k = read<int>();
    int f[(1 << K) + 10];
    #define sum __builtin_popcount

    int main() {
        for (int i = 1; i <= (1 << k) - 1; i++)
            f[i] = INF;
        for (int i = 1; i <= n; i++) {
            int x = read<int>() - 1;
            for (int j = (1 << k) - 1; ~j; j--)
                if (f[j] != INF) {
                    if (!(j & (1 << x)))
                        f[j | (1 << x)] = std::min(f[j | (1 << x)], f[j] + sum(j & (~((1 << x) - 1))));
                    f[j] += std::min(sum(j), k - sum(j));
                }
        }
        printf("%d\n", f[(1 << k) - 1]);
        return 0;
    }
};

int main() {
    hello_world_djh::main();
    return 0;
}
```

---

