# AT_agc065_b [AGC065B] Erase and Insert

- 难度：省选/NOI−（difficulty=6）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc065_b

## 题目描述

给定一个 $ (1,2,\dots,N) $ 的排列 $ P $。另外，还有一个排列 $ Q=(1,2,\dots,N) $。

对 $ Q $ 依次进行如下操作，操作编号为 $ i=1,2,\dots,N $：

- 从 $ Q $ 中删除 $ i $，然后将 $ i $ 插入到 $ Q $ 的任意一个位置。

经过 $ N $ 次操作后，问有多少种操作方法可以使得 $ P $ 和 $ Q $ 相等。请将答案对 $ 10^9+7 $ 取模后输出。

## 输入格式

输入通过标准输入给出，格式如下：

> $ N $ $ P_1 $ $ P_2 $ $ \dots $ $ P_N $

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3
1 2 3
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
4
2 4 1 3
```

### 样例输出 #2

```text
11
```

### 样例输入 #3

```text
15
7 5 14 10 4 2 3 6 8 11 12 1 15 13 9
```

### 样例输出 #3

```text
306264
```

### 样例输入 #4

```text
30
15 19 13 11 22 27 21 25 1 12 30 28 16 26 10 14 20 2 5 7 23 4 17 6 29 3 18 9 8 24
```

### 样例输出 #4

```text
33525150
```

## 提示

## 限制

- $ 1\leq N\leq 5000 $
- $ P $ 是 $ (1,2,\dots,N) $ 的一个排列

## 样例解释 1

例如，按照如下操作，最终 $ Q=(1,2,3) $：

- 从 $ Q=(1,2,3) $ 中删除 $ 1 $，将 $ 1 $ 插入到 $ 2,3 $ 之间。此时 $ Q=(2,1,3) $。
- 从 $ Q=(2,1,3) $ 中删除 $ 2 $，将 $ 2 $ 插入到 $ Q $ 的末尾。此时 $ Q=(1,3,2) $。
- 从 $ Q=(1,3,2) $ 中删除 $ 3 $，将 $ 3 $ 插入到 $ Q $ 的末尾。此时 $ Q=(1,2,3) $。

包括上述方法在内，使得最终 $ Q=(1,2,3) $ 的操作方法共有 $ 5 $ 种。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：AT_agc065_b [AGC065B] Erase and Insert 题解

- 作者：Acoipp（UID 674469）
- 发布时间：2024-04-25 20:00
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nkgwal3p

## 分析

正着做不好考虑，反过来，每次从 $P$ 中删去 $i$ 然后再添加 $i$，$i$ 从 $n$ 取到 $1$，最后要求 $P$ 是一个排列的方案数。

容易发现对 $i$ 决策的时候我们可以知道 $i+1 \sim n$ 的相对位置一定递增，不然不可能最后是排列，那么我们就可以记录 $i+1$ 的位置 $j$，那么 $i$ 的位置一定最终在 $i+1$ 的位置左边。

并且当得知 $j$ 的时候我们也顺便可以知道 $i$ 的位置是在 $j$ 的哪边，因为 $1 \sim i$ 都没有动过，并且 $i+1$ 是 $i+1 \sim n$ 这些元素中最左边的一个，所以判断是简单的，看 $i$ 在 $P$ 中之前的元素有多少 $\le i$ 即可，如果这些元素数量（包含 $i$ 本身）小于等于 $j$，那么 $i$ 在 $i+1$ 的右边；否则 $i$ 在 $i+1$ 的左边。

当 $i$ 在 $i+1$ 左边的时候，$i$ 的位置只能取到 $<j$，但是当 $i$ 在 $i+1$ 右边的时候，$i$ 的位置可以取到 $\le j$，这个结论比较容易发现。

然后用差分优化前缀和加即可，时间复杂度 $O(n^2)$，空间可以用滚动数组优化到 $O(n)$。

## 代码

代码如下，仅供参考：

```cpp
#include<bits/stdc++.h>
#define ll long long
#define mod 1000000007
#define N 5005
using namespace std;
ll n,i,j,k,a[N],dp[2][N];
int main(){
	ios::sync_with_stdio(false);
	cin>>n;
	for(i=1;i<=n;i++) cin>>a[i];
	for(i=1;i<=n;i++) dp[n&1][i]=1;
	for(i=n-1;i>=1;i--){
		ll cnt = 0;
		for(j=1;j<=n;j++){
			if(a[j]<=i) cnt++;
			if(a[j]==i) break;
		}
		for(j=1;j<=n;j++) dp[i&1][j]=0;
		for(j=1;j<=n;j++){
			if(j>=cnt+1){
				dp[i&1][1]+=dp[(i+1)&1][j];
				dp[i&1][j]-=dp[(i+1)&1][j];
			}
			else{
				dp[i&1][1]+=dp[(i+1)&1][j];
				dp[i&1][j+1]-=dp[(i+1)&1][j];
			}
		}
		for(j=1;j<=n;j++) dp[i&1][j]=(dp[i&1][j]+dp[i&1][j-1])%mod,dp[i&1][j]=(dp[i&1][j]%mod+mod)%mod;
	}
	cout<<dp[1][1]<<endl;
	return 0;
}
```

---

### 题解 2：[AGC065B] Erase and Insert

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-09-04 10:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zthganqb

[**或许更好的阅读体验。**](https://www.cnblogs.com/rgw2010/p/22751253)

### 思路：

正着做太困难，考虑倒着做，即从 $q$ 中从大到小开始，每次把 $i$ 删掉然后再插入进去，问最后是 $1 \sim n$ 的方案数。

那么显然，再操作 $i$ 的时候，它插入的位置后面必须存在 $i + 1 \sim n$，因为它们依旧先操作了，相对位置是不会变的。

于是只有这个限制的话，可以 dp 了，定义 $f_{i, j}$ 表示操作了 $i \sim n$ 了，最后 $i$ 插入的位置在 $1 \sim i -1$ 这些数所在位置的排名为 $j$ 的方案数。

转移时，考虑刷表，对于一个 $f_{i + 1, j}$，考虑 $i$ 本身在 $1 \sim i$ 位置的排名（显然后面的操作不会改变它们的相对顺序）设为 $x$：

- 如果 $x < j$，相当于 $i + 1$ 插入的位置在 $i$ 位置后面，所以 $x$ 可以插入到 $j$ 前面任何一个地方，即对于任意 $k < j$，有 $f_{i, k} \gets f_{i, k} + f_{i + 1, j}$。

- 否则 $x \ge j$，即 $i + 1$ 插入在 $i$ 前面，所以相当于需要将 $x$ 插入到 $j$ 前面（此时 $j$ 前面会多一个数），所以它的排名可以是 $j$，所以这是对于任意 $k \le j$，有 $f_{i, k} \gets f_{i, k} + f_{i + 1, j}$。

你发现都是后缀加，是容易 $O(1)$ 维护的，时间复杂度为 $O(n^2)$。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define fi first
#define se second
#define lowbit(x) (x) & (-(x))
#define popcnt(x) __builtin_popcount(x)
using namespace std;
typedef unsigned long long ull;
typedef long long ll;
const int N = 5e3 + 10, mod = 1e9 + 7;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
    if(x < 0){
        putchar('-');
        x = -x;
    }
    if(x > 9)
      write(x / 10);
    putchar(x % 10 + '0');
}
inline void getadd(int &x, int y){
    x = (x + y >= mod) ? (x + y - mod) : (x + y);
}
int n;
int p[N], id[N], rk[N], f[N][N];
int main(){
    n = read();
    for(int i = 1; i <= n; ++i){
        p[i] = read();
        id[p[i]] = i;
    }
    for(int i = 1; i <= n; ++i)
      for(int j = 1; j <= i; ++j)
        rk[i] += (id[j] <= id[i]);
    f[n][n] = 1;
    for(int i = n; i >= 2; --i){
        int x = rk[i - 1];
        for(int j = i; j >= 1; --j)
          getadd(f[i][j], f[i][j + 1]);
        for(int j = 1; j <= i; ++j){
            // cerr << i << ' ' << j << ' ' << f[i][j] << '\n';
            if(x < j)
              getadd(f[i - 1][j - 1], f[i][j]);
            else
              getadd(f[i - 1][j], f[i][j]); 
        }
    }
    write(f[1][1]);
    return 0;
}
```

---

### 题解 3：AGC065B 题解

- 作者：dalao_see_me（UID 246099）
- 发布时间：2025-01-19 11:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4bcurv8x

和目前题解区的其他做法不太一样。

考虑直接把 $1,2,\dots,n$ 和新序列 $Q$ 放到一起称为 $A$，即 $A$ 中有 $2n$ 个元素，其中 $n$ 个元素来自序列 $Q$（相对顺序不变，下同），另外 $n$ 个位置来自 $1,2,\dots,n$。我们将来自初始序列的数字和序列 $Q$ 中的相同数字认为是不同的。

很明显，此时 $A$ 的数量与操作序列的数量是不同的。原因在于当插入某一个 $i$ 时，序列 $P$ 中不存在 $\le i$ 的元素，而 $A$ 中我们可能会将 $i$ 放在这些元素的后面。因此我们钦定，序列 $A$ 中任意来自 $Q$ 的元素 $i$ 的后面都不能有来自初始序列的 $\le i$ 的元素。容易证明现在的 $A$ 和操作方案形成双射。

现在可以对 $A$ 进行计数，设 $f_{i,j}$ 表示 $A$ 中的前 $i+j$ 个数字来自 $1,2,\dots,i$ 和 $Q$ 的前 $j$ 项。转移是容易的。

```cpp
void Solve() {
    n = read();
    for (int i = 1; i <= n; i++) a[i] = read();
    f[0][0] = 1;
    for (int i = 0; i <= n; i++)
        for (int j = 0; j <= n; j++) {
            if (i < n) add(f[i + 1][j], f[i][j]);
            if (j < n && j + 1 > a[i]) add(f[i][j + 1], f[i][j]);
        }
    printf("%d\n", f[n][n]);
}
```

---

### 题解 4：题解：AT_agc065_b [AGC065B] Erase and Insert

- 作者：2008verser（UID 373254）
- 发布时间：2024-12-25 19:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/p4yb50d6

我们对这个操作直观感受一下，就是把一个元素拎出来放到一个位置上。

你考虑不断操作 $1,2,\ldots,n$，操作完 $1\sim i$ 时，$1\sim i$ 在此时序列中的相对顺序是遵循终点的。

但是这 dp 不了。套路地，倒放以后就是从 $P$ 弄到 $(1,2,\ldots,n)$。正确性由对操作的直观理解可以很简单感受到。

这时从 $n$ 开始操作。你会惊讶地发现 $n,n-1,\dots,1$ 的终点也是有序的。

设 $f_{i,j}$ 表示考虑完 $n\sim i$，$i$ 左边有 $j$ 个数（考虑过的数肯定在 $i$ 右边）的方案数。新操作一个 $i-1$ 就是插进 $j+1$ 个空里（如果 $i-1$ 在 $i$ 左边就是 $j$ 个空）。简单转移优化即可。

[AC 链接](https://atcoder.jp/contests/agc065/submissions/60814002)

---

