# AT_abc209_f [ABC209F] Deforestation

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc209_f

## 题目描述

有 $N$ 棵树从左到右排成一列，从左起第 $i$ 棵树的高度为 $H_i$。

你可以以任意顺序将这 $N$ 棵树全部砍倒。具体来说，对于通过排列 $(1,2,\ldots,N)$ 得到的某个排列 $P$，依次按照 $i=1,2,3,\ldots,N$ 的顺序：

- 先支付 $H_{P_i-1} + H_{P_i} + H_{P_i+1}$ 的代价，然后将第 $P_i$ 棵树砍倒，即将 $H_{P_i}$ 变为 $0$。

这里规定 $H_0=0, H_{N+1}=0$。

换句话说，砍倒某棵树所需的代价，是在砍倒前该树及其相邻两棵树的高度之和。

请你求出，使得支付的总代价最小的排列 $P$ 的个数。由于答案可能非常大，请输出对 $10^9+7$ 取模后的结果。

## 输入格式

输入以如下格式从标准输入读入：

> $N$ $H_1$ $H_2$ $\ldots$ $H_N$

## 输出格式

输出使得总代价最小的排列 $P$ 的个数，对 $10^9+7$ 取模后的结果。

## 样例

### 样例输入 #1

```text
3
4 2 4
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
3
100 100 100
```

### 样例输出 #2

```text
6
```

### 样例输入 #3

```text
15
804289384 846930887 681692778 714636916 957747794 424238336 719885387 649760493 596516650 189641422 25202363 350490028 783368691 102520060 44897764
```

### 样例输出 #3

```text
54537651
```

## 提示

## 限制条件

- $1 \leq N \leq 4000$
- $1 \leq H_i \leq 10^9$
- 输入均为整数

## 样例解释 1

使总代价最小的排列 $P$ 有 $(1,3,2)$ 和 $(3,1,2)$ 共 $2$ 种。以下是砍树的示例：

当 $P=(1,3,2)$ 时：
- 首先砍倒第 $1$ 棵树，此时支付的代价为 $H_0+H_1+H_2=6$。
- 接着砍倒第 $3$ 棵树，此时支付的代价为 $H_2+H_3+H_4=6$。
- 最后砍倒第 $2$ 棵树，此时支付的代价为 $H_1+H_2+H_3=2$。
总代价为 $14$。

## 样例解释 3

请注意要输出对 $10^9+7$ 取模后的结果。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：插入类 dp：AT_abc209_f + AT_dp_t + UVA1650 题解

- 作者：大眼仔Happy（UID 537046）
- 发布时间：2024-02-02 13:06
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/0vw1zx19

事情是这样的，今天我用 exlg 随机跳了 AT_abc209_f。想着可能是以前那个求序列最大独立集的优先队列 trick，但是这题让我求取到最小值的方案，这就不会了吧。~~于是点开了题解。~~

首先先进行了第一步分析，如何取到最小值。发现和相邻的有关。那我们先考虑相邻的 $i$ 和 $i+1$ 的选取顺序：

- 先选 $i$，后选 $i+1$。权值是 $(a_{i-1}+a_{i}+a_{i+1})+(0+a_{i+1}+a_{i+2})$。

- 先选 $i+1$，后选 $i$。权值是 $(a_{i}+a_{i+1}+a_{i+2})+(a_{i-1}+a_{i}+0)$。

从这里我们可以得到，若 $a_{i}>a_{i+1}$，则先选 $i$，若 $a_{i+1}>a_i$，则先选 $i+1$。如果相等，那么谁先谁后无所谓。至于这个东西，因为对于所有的 $i$ 都成立，所以我们将其推广到了整个序列。~~于是我还是不会做。。。~~

突然从题解看到一个关键词：插入 dp。插入 dp 是什么？我只听过插头 dp 啊。于是我上网搜，找到了一个博客讲了这个东西，还给了一个[例题](https://www.luogu.com.cn/problem/AT_dp_t)。我一看，这例题我不是做过了吗？那我就会做了啊！

咳咳，言归正传，我们从这道例题出发，来推导我们想要的东西。

> 有一个长为 $N$ 的正整数排列。给定一个由 `<` 和 `>` 组成长为 $N-1$ 的的字符串。   
对于任意满足 $1 \le i \le N-1$ 的字符 $s_i$，如果 $s_i$ 是 `<` 则 $P_i<P_{i+1}$、如果 $s_i$ 是 `>` 则 $P_i>P_{i+1}$。求满足这样的性质的排列 $P$ 的方案数。

我们尝试使用 dp，设 $f_{i,j}$ 表示前 $i$ 个数放了 $i$ 的排列，且末尾为 $j$ 的方案数。考虑如何转移：

$$
f_{i,j}=
\begin{cases}
\displaystyle\sum_{k=1}^{j-1}f_{i-1,k} & s_i=\texttt{'<'}
\\ \\
\displaystyle\sum_{k=j}^{i-1}f_{i-1,k} & s_i=\texttt{'>'}
\end{cases}
$$

这是如何来的呢？我们也许会有一个疑问，为什么可以从 $i-1$ 转移过来？$i-1$ 的这些方案中代表前面的 $i-1$ 个数中只能填 $1\sim i-1$ 啊，但是事实上我还可以填 $i$。这个问题很简单：由于前面 $i-1$ 个数互不相同，他们对应的排名则正好是 $1\sim i-1$，则可以正好对应 $f_{i-1,k}$，而根本不需要知道具体数字。

回到这个题，我们发现前一步正好求出来相邻数的关系，进而得到了相邻数选取的顺序，只是多了一个不确定的情况。由于没有限制，所以直接就是所有加起来就行了。最后我们要求选取所有数的顺序，同样也是一个排列，同样的思路同样的解法。

$$
f_{i,j}=
\begin{cases}
\displaystyle\sum_{k=1}^{j-1}f_{i-1,k} & s_i=\texttt{'<'}
\\ \\
\displaystyle\sum_{k=1}^{i-1}f_{i-1,k} & s_i=\texttt{'?'}
\\ \\
\displaystyle\sum_{k=j}^{i-1}f_{i-1,k} & s_i=\texttt{'>'}
\end{cases}
$$

这样转移是 $O(n^3)$ 的，加个前缀和就可以了达到 $O(n^2)$ 了。

[多倍经验：UVA1650](https://www.luogu.com.cn/record/145752479)。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=4005,mod=1e9+7;
int inline read()
{
	int num=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){num=(num<<3)+(num<<1)+(ch^48);ch=getchar();}
	return num*f;
}
int inc(int x,int y){return x+y>=mod?x+y-mod:x+y;}
int dec(int x,int y){return x-y<0?x-y+mod:x-y;}
int n,a[N];
int f[N][N],s[N][N];
int main(){
	n=read();
	for(int i=1;i<=n;i++)a[i]=read();
	f[1][1]=1;for(int i=1;i<=n;i++)s[1][i]=1;
	for(int i=2;i<=n;i++)
	{
		for(int j=1;j<=i;j++)
		{
			if(a[i]<a[i-1])f[i][j]=s[i-1][j-1];
			if(a[i]>a[i-1])f[i][j]=dec(s[i-1][i-1],s[i-1][j-1]);
			if(a[i]==a[i-1])f[i][j]=s[i-1][i-1];
			s[i][j]=inc(s[i][j-1],f[i][j]);
		}
	}
	printf("%d\n",s[n][n]);
	return 0;
}
```

---

### 题解 2：[ABC209F] Deforestation 题解

- 作者：Acoipp（UID 674469）
- 发布时间：2023-06-19 16:44
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/c3pqbdi6

# [**[ABC209F] Deforestation**](https://www.luogu.com.cn/problem/AT_abc209_f)

## **初探题面**

阅读完这道题之后，我们发现它没有叫你计算最小的花费是多少，而是计算有多少种方案能够达到最小的花费。

遇到这种类型的题目，首先要明确**在什么条件下能够达到最小的花费**。

因为任意一个 $i$ 产生的权值与 $i-1$，$i$，$i+1$ 有关，说人话就是相邻的元素选择的顺序会影响到它的权值，所以我们考虑对于 $i$，$i+1$，哪个先选比较好。

- 如果先选 $i$，权值为：$a_{i-1}+a_i+a_{i+1}+a_{i+1}+a_{i+2}$。
- 如果先选 $i+1$，权值为：$a_i+a_{i+1}+a_{i+2}+a_i+a_{i-1}$。

用第一个式子减去第二个式子得：$2a_{i+1}-2a_i$。

所以当 $a_{i+1} > a_i$ 时，先选 $i+1$ 更好；当 $a_i > a_{i+1}$ 时，先选 $i$ 更好；如果两者相等，那么我们可以任意抉择。

很明显的，对于每组 $i$，$i+1$ 我们都可以这么抉择并且至少有一种方案满足这种选择，所以这种局部最优性可以扩展到全局，因此，我们只要求出满足这种顺序的方案数就行了。

## **状态设计**

既然最优解是限制了元素插入进去的顺序的，那么我们可以使用插入 DP 的相关套路解决这个题目。

我们发现如果按照这个关系减出来的图其实是一个 TAG，不好维护插入顺序。因此我们只能考虑从 $1 \sim n$ 依次考虑插入。

因为 $i$ 可以插入的方案数仅与 $i-1$ 所插入的位置有关系，而且题目允许 $O(n^2)$ 的空间和时间，因此我们设计两维 DP 数组：$dp_{i,j}$ 表示第 $i$ 个数插入到了第 $j$ 个位置满足条件的方案。

**说明一下，这里的第 $j$ 个位置并不是最终操作序列上的位置，而是操作序列只保留 $1\sim i$ 的子序列的相对位置。**

## **转移方程**

- 对于 $a_i > a_{i-1}$ 先选 $i$，所以 $i$ 的相对位置一定在 $i-1$ 的相对位置的前面，故 $dp_{i,j} = \sum_{k=j}^i dp_{i-1,k}$。

- 对于 $a_i < a_{i-1}$ 先选 $i-1$，所以 $i$ 的相对位置一定在 $i-1$ 的相对位置的后面，故 $dp_{i,j} = \sum_{k=1}^{j-1} dp_{i-1,k}$。

- 对于 $a_i = a_{i-1}$ 都可以先选，所以全部情况都可以转移，故 $dp_{i,j} = \sum_{k=1}^{j-1} dp_{i-1,k}$。

注：
- 第一个转移方程从 $j$ 开始循环到 $i$ 是因为如果 $i-1$ 在 $1 \sim i-1$ 的第 $j$ 个位置，那么 $i$ 就可以插入到第 $j$ 个位置的前面使得 $i$ 在 $i-1$ 的前面并且相对位置也是 $j$。
- 第二个转移方程循环到 $j-1$ 的道理同上。
- 这种方法为什么能不重不漏，是因为两个不同的最终操作序列一定有一个 $i$ 在 $1\sim i$ 中的相对位置不同；两个相同的最终操作序列一定满足每一个 $i$ 在 $1\sim i$ 中的相对位置相同。
- 初始化 DP 的时候需要注意 $1$ 在 $1\sim 1$ 中的相对位置只有 $1$ 这一个。

综上，代码就可以写出来了。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define mod 1000000007
using namespace std;
ll n,a[4005],dp[4005][4005],m[4005][4005],i,j;
int main(){
	ios::sync_with_stdio(false);
	cin>>n;
	for(i=1;i<=n;i++) cin>>a[i];
	dp[1][1] = 1;
	for(i=1;i<=n;i++) m[1][i]=1;
	for(i=2;i<=n;i++){
		for(j=1;j<=i;j++){
			if(a[i]==a[i-1]) dp[i][j]=m[i-1][i-1];
			if(a[i]>a[i-1]) dp[i][j]=((m[i-1][i-1]-m[i-1][j-1])%mod+mod)%mod;
			if(a[i]<a[i-1]) dp[i][j]=m[i-1][j-1];
		}
		for(j=1;j<=n;j++) m[i][j]=(m[i][j-1]+dp[i][j])%mod;
	}
	cout<<m[n][n]<<endl;
}
```

---

### 题解 3：题解：AT_abc209_f [ABC209F] Deforestation

- 作者：twyeottk（UID 1635665）
- 发布时间：2026-03-28 00:10
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/35a8kjok

[**博客食用更加**](https://1000ttank.github.io/blog/2026/03/27/2026-03-28-atabc209f-abc209f-deforestation/)

### 插入 DP

> 插入 DP 常用于求出某一规定下合法序列的个数，核心思想是按照某种顺序（通常是从小到大或从大到小）依次将元素“插入”到当前已有的结构中，通过考虑插入的位置（如空隙、开头、结尾）来转移状态，从而避免直接枚举排列。

::::info[例题]{open}
求长度为 $n$ 的排列中，逆序对个数恰好为 $k$ 的排列数量。
::::

我们按照 $1, 2, ..., n$ 的顺序依次插入数字。此时定义 $dp[i][j]$ 为插入了 $1, 2, ..., i$ 后逆序对数为 $j$ 的方案数。

插入 $i + 1$ 时，它可以放在 $i + 1$ 个空隙中。如果放在从右边数第 $p$ 个空隙（即后面有 $p$ 个数），则会增加 $p$ 个逆序对（因为 $i + 1$ 比这些数都大）。

转移：$dp[i + 1][j + p] \gets dp[i][j]$。

通过每次的预处理可以达到 $O(n \times k)$。

::::info[例题 [AT_dp_t Permutation](https://www.luogu.com.cn/problem/AT_dp_t)]{open}
给定 $p[i]$ 与 $p[i + 1] \space (1 \leq i \leq n - 1)$ 的大小关系，求有多少个 $p$ 序列满足所有大小关系约束。
::::

定义 $dp[i][j]$ 已经填好了前 $i$ 个数（$p[1], ... p[i]$），且最后一个数 $p[i]$ 在 $1, 2, ..., i$ 中是第 $j$ 小的方案。

当我们加入第 $i + 1$ 个数 $p[i + 1]$，它可以是 $1, 2, ..., i + 1$ 中的任意一个数，但我们只需要关心它的相对排名。

- 若规定 $p[i] < p[i + 1]$，在相对排名中，$p[i]$ 是第 $j$ 小，那么 $p[i + 1]$ 必须比它大，所以 $p[i + 1]$ 的相对排名 $k$ 必须满足 $j < k \leq i + 1$。

  插入后，$p[i + 1]$ 的相对排名可以是 $j + 1, j + 2, ..., i + 1$。所以：

  $$
    dp[i + 1][k] = \sum_{k = j + 1}^{i + 1} dp[i][j]
  $$

- 同理，若规定 $p[i] > p[i + 1]$，则：

  $$
    dp[i + 1][k] = \sum_{k = 1}^{j} dp[i][j]
  $$

前缀和优化即可达到 $O(n ^ 2)$。

### 本题思路

对于相邻两树 $i$ 与 $i + 1$，先砍 $i$ 树时两树总代价为 $h[i] + h[i + 1] + h[i + 1]$，先砍 $i + 1$ 树时两树总代价为 $h[i] + h[i] + h[i + 1]$。

对两种情况做差得到：

$$
h[i] + 2 \times h[i + 1] - 2 \times h[i] - h[i + 1] = h[i + 1] - h[i]
$$

设砍树顺序为 $p$。

- 如果 $h[i + 1] - h[i] > 0$，先砍 $i + 1$ 树较好，也就是 $p[i + 1] < p[i]$；
- 如果 $h[i + 1] - h[i] < 0$，先砍 $i$ 树较好，也就是 $p[i] < p[i + 1]$；
- 当 $h[i + 1] - h[i] = 0$ 时，二者皆可，即 $p[i]$ 与 $p[i + 1]$ 无大小限制。

所以我们会得到类似例题二那样的一个由大于小于（该题还包括等于）组成的序列，是对于任意二相邻树的先后顺序要求。

形象化一点：
```cpp
vector<char> s(n + 1);
for (int i = 1; i < n; i++) {
    if (h[i] > h[i + 1]) s[i] = '<';
    else if (h[i] < h[i + 1]) s[i] = '>';
    else s[i] = '=';
}
```
我们得到了关系序列后，就可以按照例题二的思路，完成代码了。

### 代码实现

```cpp
const int mod = 1e9 + 7;
void solve() {
    int n; cin >> n;
    vector<int> h(n + 1);
    for (int i = 1; i <= n; i++) cin >> h[i];

    vector<char> s(n + 1);
    for (int i = 1; i < n; i++) {
        if (h[i] > h[i + 1]) s[i] = '<';
        else if (h[i] < h[i + 1]) s[i] = '>';
        else s[i] = '=';
    }

    vector<vector<int>> dp(n + 2, vector<int>(n + 2, 0));
    vector<vector<int>> sum(n + 2, vector<int>(n + 2, 0));

    dp[1][1] = 1;
    for (int j = 1; j <= n; j++) sum[1][j] = 1;

    for (int i = 2; i <= n; i++) {
        for (int j = 1; j <= i; j++) {
            if (s[i - 1] == '<') {
                dp[i][j] = sum[i - 1][j - 1];
            } else if (s[i - 1] == '>') {
                dp[i][j] = (sum[i - 1][i - 1] - sum[i - 1][j - 1] + mod) % mod;
            } else {
                dp[i][j] = sum[i - 1][i - 1];
            }
        }
        for (int j = 1; j <= i; j++) {
            sum[i][j] = (sum[i][j - 1] + dp[i][j]) % mod;
        }
        for (int j = i + 1; j <= n; j++) sum[i][j] = sum[i][i];
    }

    cout << sum[n][n] << endl;
}
```

或许要开 `long long`。

---

:::align{right}
**上一章** [**题解：SP18917 DUKKAR - Dukkar and Pikka**](https://www.luogu.com.cn/article/lq2kylcv)

**更多请见** [**专栏文章目录**](https://www.luogu.com.cn/article/zex21s0j)
:::

---

### 题解 4：ABC209F Deforestation [插入DP]

- 作者：Zirnc（UID 93259）
- 发布时间：2023-04-27 09:11
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/f2vbu1nx

[ABC209F Deforestation](https://www.luogu.com.cn/problem/AT_abc209_f)


题意：给出 $n$ 棵树的高度，砍第 $i$ 棵树的花费是 $h_i+h_{i-1}+h_{i+1}$，求有多少种方案能使得砍完所有树的总代价最小。

------

砍一棵树的代价只与相邻的树高度有关。下面研究砍 $h_i$ 与 $h_{i+1}$ 的先后顺序对答案的影响。

1. 先砍 $h_i$ 后砍 $h_{i+1}$：$h_i+h_{i-1}+h_{i+1}+h_{i+1}+h_{i+2}$
2. 先砍 $h_{i+1}$ 后砍 $h_i$：$h_{i+1}+h_i+h_{i+2}+h_i+h_{i-1}$

作差后得到：$h_{i+1}-h_i$。当 $h_{i+1}>h_i$ 时，应该先砍 $h_{i+1}$。当 $h_{i+1}<h_i$ 时，应该先砍 $h_i$。因此，**对于相邻的两棵树，先砍高的那棵最优**。

------

**插入 DP（insertion DP）**：先考虑排好前 $i-1$ 个数，再往中间插入第 $i$ 个数。

令 $\mathit{f}_{i,j}$ 表示排好了前 $i$ 棵树的砍树次序，且第 $i$ 棵树排在第 $j$ 位，得到最小代价的方案数。

当 $h_{i+1} > h_i$ 时，应先砍 $i+1$，那么 $\mathit{f}_{i+1,j} = \sum_{k=j}^{i}\mathit{f}_{i,k}$

当 $h_i > h_{i+1}$ 时，应先砍 $i$，那么 $\mathit{f}_{i+1,j}  = \sum_{k=1}^{j-1}\mathit{f}_{i,k}$

当 $h_i = h_{i+1}$ 时，砍哪棵都可以，$\mathit{f}_{i+1,j}  = \sum_{k=1}^i\mathit{f}_{i,k}$

可以用前缀和优化 DP，$O(n^2)$。

**弱智错误！**：减法忘记加 MOD。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
const LL MOD = 1e9+7;
LL n, h[4005];
LL dp[4005][4005], sum[4005][4005];
int main()
{
	cin >> n;
	for (int i = 1; i <= n; i++) cin >> h[i];
	dp[1][1] = sum[1][1] = 1; 
	for (int i = 2; i <= n; i++) {
		for (int j = 1; j <= i; j++) {
			if (h[i] > h[i-1]) {
				dp[i][j] = (sum[i-1][i-1]-sum[i-1][j-1]+MOD)%MOD;
			} else if (h[i] < h[i-1]) {
				dp[i][j] = (sum[i-1][j-1])%MOD;
			} else {
				dp[i][j] = (sum[i-1][i-1])%MOD;
			}
			sum[i][j] = (sum[i][j-1]+dp[i][j])%MOD;
		}
	}
	LL ans = 0;
	for (int i = 1; i <= n; i++) ans = (ans+dp[n][i])%MOD;
	cout << ans << endl;
	return 0;
}
```



------

Thanks to [ABC 209 F - Deforestation - hzy0227](https://www.cnblogs.com/hzy717zsy/p/16356781.html)

---

### 题解 5：题解：AT_abc209_f [ABC209F] Deforestation

- 作者：hjyowl（UID 807041）
- 发布时间：2026-06-11 10:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/byythad5

可逐步展开每个 block。

::::info[block1.最小总代价如何刻画]

### hint1

不要研究砍树顺序。考虑对于高度 $h_i$ 会被计算多少次。

代价只可能从左边，右边，自己出来。那么可以将总代价写成：

$$\sum_{i=1} h_i \times (某个顺序相关的)$$

那么考虑对于两颗相邻的树 $h_i$ 和 $h_{i-1}$，应该怎么决定先砍哪个？

### answer1

显然是先砍大的，交换证明即可。

所以得出结论：

- $h_i < h_{i-1}$，对应的 $p_i > p_{i-1}$

- $h_i > h_{i-1}$，对应的 $p_i < p_{i-1}$

- $h_i=h_{i-1}$，顺序没有影响。
::::

::::info[block2.转化成插入/相对顺序模型]
### hint2

假设前 $i-1$ 个已经完成了并构造出了合法排列，第 $p_{i-1}$ 在 $j$ 那个位置，现在插入进去 $i$，由第一部分的结论，$i$ 应该在哪？

### answer2

- $h_i<h_{i-1}$ 的时候，元素 $i$ 必须在一个大于等于 $j$ 的位置。
- $h_i>h_{i-1}$ 的时候，元素 $i$ 必须在一个小于 $j$ 的位置。
- $h_i=h_{i-1}$ 的时候，元素 $i$ 可以在任意一个位置。
::::

::::info[block3.状态定义]

### hint3

都推到了第二部分了，还不能写转移方程吗？动态规划状态定义？转移方程？

### answer3

定义 $f_{i,j}$ 表示只考虑编号 $1$ 到 $i$ 的元素，构成合法排列且元素 $i$ 的相对排行为 $j$ 的方案数。

状态转移方程：

$$f_{i,j}=\sum_{k=j}^i f_{i-1,k},h_i > h_{i-1}$$

$$f_{i,j}=\sum_{k=1}^{j-1} f_{i-1,k},h_i < h_{i-1}$$

$$f_{i,j}=\sum_{k=1}^{i} f_{i-1,k},h_i = h_{i-1}$$


此时已经可以写出来 $\Theta(n^3)$ 做法了。
::::

::::info[block4.前缀和优化]

### hint4

已经做出来了但是时间复杂度不行，怎么办？

### answer4

注意到转移中只有加法，可以使用前缀和优化动态规划，即定义 $s_{i,j}=\sum_{k=1}^j f_{i,k}$，这个可以在动态规划的时候随手通过 $s_{i,j}=s_{i,j-1}+f_{i,j}$ 转移。然后我们就可以做到 $\Theta(n^2)$ 了。

::::

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
namespace hjyowl {
const long long N = 5010, mod = 1e9 + 7;
long long s[N][N], f[N][N];
long long a[N];
long long main() {
    long long n;
    cin >> n;
    for (long long i = 1; i <= n; i++) {
        cin >> a[i];
    }
    f[1][1] = 1;
    for (long long i = 1; i <= n; i++) {
        s[1][i] = 1;
    }
    for (long long i = 2; i <= n; i++) {
        for (long long j = 1; j <= i; j++) {
            if (a[i] > a[i - 1]) {
                f[i][j] = (s[i - 1][i - 1] - s[i - 1][j - 1] + mod) % mod;
            } else if (a[i] < a[i - 1]) {
                f[i][j] = s[i - 1][j - 1] % mod;
            } else {
                f[i][j] = s[i - 1][i - 1] % mod;
            }
            s[i][j] = (s[i][j - 1] + f[i][j]) % mod;
        }
    }
    long long res = 0;
    for (long long i = 1; i <= n; i++) {
        res = (res + f[n][i]) % mod;
    }
    cout << res;
    return 0;
}
}  // namespace hjyowl
int main() { return hjyowl::main(); }
```

---

### 题解 6：题解：AT_abc209_f [ABC209F] Deforestation

- 作者：liaochencheng003（UID 1529262）
- 发布时间：2026-11-10 09:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5fzupxro

### 题目

有 $N$ 棵树，第 $i$ 棵高度为 $h_i$。按一定顺序砍树，砍第 $x$ 棵树的代价为砍之前 $h_{x-1}+h_x+h_{x+1}$（$h_0=h_{N+1}=0$）。求总代价最小时，砍伐顺序的方案数，答案对 $10^9+7$ 取模。

### 思路
![](https://cdn.luogu.com.cn/upload/image_hosting/opl3q8ga.webp)

先从连续三个树 $h_{i-1},h_i,h_{i+1}$ 的砍伐顺序入手，枚举所有 $6$ 种顺序观察代价：

- 越晚砍的树乘上的系数越大，所以越高的树应该越早砍。
- 当我们固定一个端点时，真正让总代价产生大小之分的是相邻两个点，所以我们只关心 $i$ 与 $i+1$ 的大小关系。

沿用[这道题](https://www.luogu.com.cn/problem/AT_dp_t)的思想：

设 $f_{i,j}$ 表示在前 $i$ 棵树中，第 $i$ 棵树在前 $i$ 棵树里的相对砍伐排名为 $j$ 的总方案数。**先砍掉的树相对排名更高**。

考虑对 $i+1$ 的转移，我们设 $k$ 表示前 $i$ 棵树里第 $i$ 棵的排名，$j$ 表示前 $i+1$ 棵树里第 $i+1$ 棵的排名。

**转移：**

1. $h_i>h_{i+1}$：$i$ 要先砍，$i$ 的排名更高，需要 $k\ge j$，$f_{i+1,j} = f_{i+1,j} + \sum\limits_{k=j}^i f_{i,k}$。
2. $h_i<h_{i+1}$：$i+1$ 要先砍，$i+1$ 的排名更高，需要 $k<j$，$f_{i+1,j} = f_{i+1,j} + \sum\limits_{k=1}^{j-1} f_{i,k}$。
3. $h_i=h_{i+1}$：先后顺序无影响，无限制，$f_{i+1,j} = f_{i+1,j} + \sum\limits_{k=1}^i f_{i,k}$。

### 优化
原复杂度为 $O(N^3)$，会超时。发现每次加上的 $f_{i,k}$ 是一段区间和，所以用前缀和进行优化。

::::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=1e9+7;
const int maxn=4005;
int n;
int h[maxn];
int f[maxn][maxn],s[maxn];//f[i][j]表示前i个以j的相对排名结尾 
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0); 
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>h[i];
	}
	h[0]=0,h[n+1]=0;
	f[1][1]=1;
	for(int i=1;i<n;i++){
		for(int j=1;j<=n;j++){
			s[j]=s[j-1]+f[i][j];
			s[j]%=mod;
		}
		for(int j=1;j<=i+1;j++){
			if(h[i]>h[i+1]){
				f[i+1][j]=(f[i+1][j]+s[i]-s[j-1]+mod)%mod;
			}
			else if(h[i]<h[i+1]){
				f[i+1][j]=(f[i+1][j]+s[j-1])%mod;
			}
			else{//h[i]==h[i+1]
				f[i+1][j]=(f[i+1][j]+s[i])%mod;
			}
		}
	}
	int ans=0;
	for(int i=1;i<=n;i++){
		ans+=f[n][i];ans%=mod;
	}
	cout<<ans;
	return 0;
}
```
::::

---

### 题解 7：题解：AT_abc209_f [ABC209F] Deforestation

- 作者：aktoya（UID 1388556）
- 发布时间：2026-03-21 08:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0w6z7pmz

省流：相对大小 DP。

# 题意

给一个数组，删去一个数的代价是他和他左右两边的数的和，然后删去这个数。

问最后为最小代价有几种方案。

# 思路

~~其实是因为老师才讲了相对大小 DP。~~

我们发现如果先后删的两个数如果不相邻，他们是没有删的先后顺序的。

那我们就只用判断相邻的两个数删的顺序就行了。

~~然后就可以套经典的相对大小 DP 了。~~

先删第 $P_i$ 棵树的代价是 $H_{P_{i-1}}+H_{P_i}+H_{P_{i+1}}+H_{P_{i+1}}+H_{P_{i+2}}$。

先删第 $P_{i+1}$ 棵树的代价是 $H_{P_i}+H_{P_{i+1}}+H_{P_{i+2}}+H_{P_{i-1}}+H_{P_i}$。

比较他们的大小就可以知道先删哪个数最优了。

化简知道就是比较 $H_{P_i}$ 和 $H_{P_{i+1}}$ 的大小关系。

那么就可以开打了。

~~在套板子里埋了个小坑，聪明的你一定能发现吧。~~

---

### 题解 8：插入 dp || solution - AT_abc209_f

- 作者：littlebug（UID 541634）
- 发布时间：2025-09-15 18:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ymc4fkh2

奇怪的 dp 方式又增加了。

---

注意到对于相邻两个位置 $a_i , a_{i+1}$，两者之中较大的那个一定先选，如果同样大则选哪个都可以。

于是问题就转化成了给定相邻两个元素之间的大小关系（大于、小于、均可），求满足这些关系的 $1 \sim n$ 的排列数量。

转化一下，原条件是「在位置 $i$ 上填的数必须大于（小于）在 $i-1$ 上填的数」，那么如果把填的数当作下标升序排序，就等价于「$i$ 在序列中的排名必须比 $i-1$ 靠后（靠前）」。

---

令 $f_{i,j}$ 表示前 $i$ 个数构成 $1 \sim i$ 的合法排列，且 $i$ 的**排名**为 $j$ 的方案数。注意这里的元素位置是在 $1 \sim i$ 这个排列中相对位置，**并不是最终排列中的位置**。

那么转移：

- 若要求 $p_i < p_{i-1}$，则枚举 $i-1$ 在 $1 \sim i-1$ 中的**相对位置**，有：
  
  $$
  f_{i,j} = \sum _{k=j} ^{i-1} f_{i-1,k}
  $$
  
  解释一下为什么是这个。因为 $i$ 必须是在 $i-1$ 前面的，所以只要 $i-1$ 前面有 $\ge j$ 个元素，那么就可以把 $i$ 插入到 $i-1$ 前面一个位置，使得 $i$ 的排名也 $\ge j$。

- 若要求 $p_i > p_{i-1}$，同理，有：
  
  $$
  f_{i,j} = \sum _{k=1} ^{j-1} f_{i-1,k}
  $$
  
- 若没有要求，那就随便了，把 $i$ 放到任意位置都可以，有：
  
  $$
  f_{i,j} = \sum _{k=1} ^{i-1} f_{i-1,k}
  $$

前缀和优化一下就可以 $O(n^2)$ 了。

双倍经验（实际上这个才是板子）：[AT_dp_t](https://atcoder.jp/contests/dp/tasks/dp_t)。

---

代码：

```cpp
int n,a[N],f[2][N],s[2][N];

il void solve()
{
	read(n),_::r(a,n);
	
	f[0][1]=s[0][1]=1;
	bool fl=0;
	rep(i,2,n)
	{
		fl=!fl;
		rep(j,0,i+1) f[fl][j]=s[fl][j]=0;
		rep(j,1,i)
		{
			if(a[i]>a[i-1]) f[fl][j]=mod_(s[!fl][i-1]-s[!fl][j-1]);
			else if(a[i]<a[i-1]) f[fl][j]=s[!fl][j-1];
			else f[fl][j]=s[!fl][i-1];
			s[fl][j]=mod_(s[fl][j-1]+f[fl][j]);
		}
	}
	
	write(s[fl][n]);
}
```

---

华风夏韵，洛水天依！

---

### 题解 9：题解：AT_abc209_f [ABC209F] Deforestation

- 作者：lihaochen123（UID 1030243）
- 发布时间：2026-09-02 14:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mao5wxn6

简单题。

首先考虑最小值本身怎么算。考虑设 $q$ 为 $P$ 的逆排列，即 $i$ 第 $q_i$ 个被砍。

那么对于相邻两棵树 $i,i+1$，若 $q_i<q_{i+1}$ 则有一个 $a_{i+1}$ 的额外代价，否则有 $a_i$ 的额外代价。

注意到对于任意的相邻两项的小于大于限制（比如样例一限制就是 $q_1<q_2>q_3$）都是存在对应排列的，所以显然在相邻两项之间让更大的数字 $q$ 更小即可。

那么现在考虑怎么算最优方案数。显然 $q$ 和 $P$ 形成双射，故只需要对 $q$ 计数。然后就是 AT_dp_t 了！只是多了一个 `?`，代表这里小于大于都可以。这个也是好办的，有两种方法。第一种是在 `?` 的位置分段，分出来每一段之内就没有 `?`，最后穿插回去。第二种就是在 dp 的过程中，遇到 `?` 就把所有位置都设成之前的总方案数。我代码写的是第二种。

时间复杂度 $O(n^2)$。

:::info[sub&code]

[sub](https://atcoder.jp/contests/abc209/submissions/78867712)。

```cpp
#include <cstdio>
#include <algorithm>

using namespace std;

long long dp[4005][4005];

int a[4005];

int main()
{
	int n;
	scanf("%d", &n);
	for(int i=1;i<=n;i++)
	{
		scanf("%d", a + i);
	}
	dp[1][1] = 1;
	for(int i=2;i<=n;i++)
	{
		if(a[i] == a[i-1])
		{
			long long s = 0;
			for(int j=1;j<i;j++)
			{
				s = (s + dp[i-1][j]) % 1000000007;
			}
			for(int j=1;j<=i;j++) dp[i][j] = s;
		}
		else if(a[i] < a[i-1])
		{
			for(int j=i;j>=1;j--)
			{
				dp[i][j] = (dp[i][j+1] + dp[i-1][j]) % 1000000007;
			}
		}
		else
		{
			for(int j=1;j<=i;j++)
			{
				dp[i][j] = (dp[i][j-1] + dp[i-1][j-1]) % 1000000007;
			}
		}
	}
	long long s = 0;
	for(int i=1;i<=n;i++) s = (s + dp[n][i]) % 1000000007;
	printf("%lld\n", s);
	return 0;
}
```

:::

---

### 题解 10：题解：AT_abc209_f [ABC209F] Deforestation

- 作者：Imerance1018（UID 1016560）
- 发布时间：2025-08-31 22:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8zzuc6ho

套路题。
## Description
[传送门](https://atcoder.jp/contests/abc209/tasks/abc209_f)

## Solution

先研究满足条件的排列 $P$ 的性质。考虑 $H_i$ 和 $H_{i+1}$ 的选取先后顺序，我们断定 $H_i>H_{i+1}$ 时，$H_i$ 必然先选（即 $P$ 中 $i$ 排在前面但不一定与 $i+1$ 相邻），$H_i=H_{i+1}$ 时顺序任意，其余情况 $H_{i+1}$ 必然先选。（即总是优先选二者最大值）

证明：不妨令 $H_{i}>H_{i+1}$ 且先选 $H_i$，那么设 $H_x$ 为排列 $P$ 中 $i$ 前面的数，$H_y$ 为排在 $i+1$ 后面的数，则先选 $i$ 时 $i$ 和 $i+1$ 对答案的贡献为 $cur=H_x+H_i+H_{i+1}+0+H_{i+1}+H_y$。若交换 $i$ 与 $i+1$ 在序列中的位置，此时对答案的贡献为 $cur'=H_x+H_i+0+H_i+H_{i+1}+H_y$。由于 $cur-cur'=H_{i+1}-H_{i}<0$，先选 $H_i$ 更优。由对称性可得其余部分亦成立。

由性质自然考虑 DP，定义 $f_{i,j}$ 表示满足 $P$ 包含前 $i$ 个数且 $P_j=i$ 的排列 $P$ 的个数。

易得：
$$
  f_{i,j}=\begin{cases}
  \sum_{k=1}^{j-1}f_{i-1,k} & H_i<H_{i-1}\\
  \\
  \sum_{k=1}^{i-1}f_{i-1,k} & H_i=H_{i-1}\\
  \\
  \sum_{k=j}^{i-1}f_{i-1,k} & H_i>H_{i-1}\\
  \end{cases}
$$

前缀和即可做到 $O(n^2)$。

## Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=4010,mod=1e9+7;
int n,ans,a[N],f[N][N],sum[N][N];
signed main()
{
    cin>>n;
    for(int i=1;i<=n;i++)cin>>a[i];
    f[1][1]=sum[1][1]=1;
    for(int i=2;i<=n;i++)
    {
        for(int j=1;j<=i;j++)
        {
            if(a[i]==a[i-1])f[i][j]=sum[i-1][i-1];
            else if(a[i]>a[i-1])f[i][j]=((sum[i-1][i-1]-sum[i-1][j-1])%mod+mod)%mod;
            else f[i][j]=sum[i-1][j-1];
            sum[i][j]=(f[i][j]+sum[i][j-1])%mod;
        }
    }
    cout<<sum[n][n]<<"\n";
    return 0;
}
``````

---

### 题解 11：题解：AT_abc209_f [ABC209F] Deforestation

- 作者：EntranceToTheChord（UID 540363）
- 发布时间：2024-11-26 08:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xk2uhf5x

题目所问的是最小代价情况下的方案数，那我们需要考虑满足最小代价的条件。而因为一次操作的代价只和操作对象的相邻位置有关，所以考虑对相邻两项的限制。

令一个 $i\in[1,n)$，我们依次操作下标 $i,i+1$ 时，产生 $(a_{i-1}+a_i+a_{i+1})+(0+a_{i+1}+a_{i+2})=a_{i-1}+a_i+2a_{i+1}+a_{i+2}$ 的贡献；而我们依次操作下标 $i+1,i$ 时，产生 $(a_i+a_{i+1}+a_{i+2})+(a_{i-1}+a_i+0)=a_{i-1}+2a_i+a_{i+1}+a_{i+2}$ 的贡献。两个贡献作差不难发现，$a_i<a_{i+1}$ 时先操作 $i+1$ 更优，$a_i>a_{i+1}$ 则先操作 $i$ 更优，相等则任意顺序都可。

至此，题目转化成你需要求出一个排列（操作顺序），使得相邻两项满足其对应的固定大小关系。可以使用一种叫 **插入 DP** 的技巧处理这种问题。

[AT_dp_t](https://www.luogu.com.cn/problem/AT_dp_t) 正是一道插入 DP 的模板题，其做法是设 $dp_{i,j}$ 表示前 $i$ 为填了 $1\sim i$ 的排列且最后一位是 $j$ 的方案数。由于前面的关系都满足，所以为了保证 $i-1,i$ 两个下标的位置也满足对应关系，要记录最后一位 $j$。转移过程中，枚举第 $i$ 位需要放的数字 $t$，并将 $[1,i)$ 下标范围内 $\geq t$ 的数全部加一，就可以保证其仍然是 $1\sim i$ 的排列。

在 AT_dp_t 这个问题中，当 $a_{i-1}<a_i$：

$$dp_{i,t}=\sum\limits_{j=1}^{t-1}dp_{i-1,j}$$

当 $a_{i-1}>a_i$：

$$dp_{i,t}=\sum\limits_{j=t}^{i-1}dp_{i-1,j}$$

不难发现，转移可以使用前缀和优化达到 $n^2$。而本题也只是多了一个任意关系（即满足大于、小于均可），显然这种直接把大于、小于两种情况作和即可。

[code](https://www.luogu.com.cn/paste/gg8lwdbs)。

---

### 题解 12：题解：AT_abc209_f [ABC209F] Deforestation

- 作者：Annihilation_y（UID 549508）
- 发布时间：2024-08-30 19:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vhv5hjq5

说句实话赛时想这道题的思路完全想偏了。最后三十几分钟才把思考方向大概想到。

首先观察数据范围，这道题明显是允许 $O(n \times n)$ 的时间复杂度的。

接着，根据题目描述，我们假设删除一个 $h_{i}$，则对于 $h_{i-1}$，有两种顺序。

1.先删除 $h_{i}$，则代价为 $h_{i-2} + h_{i-1} + h_{i-1} + h_{i} + h_{i+1}$。

2.先删除 $h_{i-1}$，则代价为 $h_{i-2} + h_{i-1} + h_{i} + h_{i} + h_{i+1}$。

然后将一式减去二式，得到 $h_{i-1} - h_{i}$。

所以可以得出结论，对于每一个 $i$，如果 $h_{i} > h_{i-1}$，则先删除前者，否则同理。

状态设计：

$dp_{i,j}$ 表示当前取到了第 $i$ 个数，第 $i$ 个数在当前的相对位置为 $j$ 的总方案数。

状态转移：

根据前面推出来的结论转移，做一个累加即可，具体实现看代码。

优化：

定义一个 $f$ 数组。

$f_{i,j} \gets \sum\limits_{k=1}^{j} dp_{i,k}$ 。

方便前缀和转移。

~~~c++
#include <bits/stdc++.h>
using namespace std;
namespace cs{
	const int MAXN=4e3+5;
	long long Mod=1e9+7; 	
	long long f[MAXN][MAXN],dp[MAXN][MAXN];
	int n,a[MAXN];
	int main()  {
		std::ios::sync_with_stdio(false);
		cin.tie(0);cout.tie(0);
		cin>>n;
		for(int i=1;i<=n;i++) cin>>a[i];
		dp[1][1]=1;
		for(int i=1;i<=n;i++) f[1][i]=1;
		for(int i=2;i<=n;i++) {
			for(int j=1;j<=i;j++) {//j表示对i的相对位置进行枚举
				//以下为对dp进行转移 均通过前缀和进行维护 
				if(a[i]==a[i-1]) dp[i][j]=f[i-1][i-1];//当相等的时候i和i-1谁便先删哪一个都行 
				if(a[i]<a[i-1]) dp[i][j]=f[i-1][j-1];//当小于前一个的时候一定比前一个后删 
				if(a[i]>a[i-1]) dp[i][j]=((f[i-1][i-1]-f[i-1][j-1])%Mod+Mod)%Mod; //否则的话一定比前一个先删 
			}
			for(int j=1;j<=n;j++) {//对f求前缀和处理 方便维护 
				f[i][j]=(f[i][j-1]+dp[i][j])%Mod;
			}
		}
		cout<<f[n][n]<<'\n';
	}
}
int main() {
	cs::main();
	return 0;
}
~~~

---

### 题解 13：ABC209F

- 作者：xiaoPanda（UID 207412）
- 发布时间：2022-10-21 15:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a9gvbri8

## ABC209F - Deforestation(*2307)

### Problem
给出 $n$ 棵树，第 $i$ 高 $a_i$，砍走一棵树的代价为 $a_{i-1}+a_i+a_{i+1}$，并且砍走后 $a_i$ 清零，特别的 $a_0=a_{n+1}=0$，问使得代价最小的方案数。
### Solution
考虑对于每个 $a_i$ 对于答案的贡献是多少，很明显，当 $a_i$ 先砍，再砍 $a_{i-1}$ 或 $a_{i+1}$ 时，$a_i$ 不会对 $a_{i-1}$ 或 $a_{i+1}$ 的代价有贡献，那么分情况讨论一下什么时候先砍 $a_i$。

有三种情况（只考虑 $a_i$ 和 $a_{i-1}$，因为 $a_{i+1}$ 也是同一种情况）

+ $a_i=a_{i-1}$，这时候不管顺序，代价都是一样的。

+ $a_i>a_{i-1}$，这时候应该先砍 $a_i$，再砍 $a_{i-1}$，这种代价为 $(a_{i-1}+a_i+a_{i+1})+(a_{i-2}+a_{i-1}+0)=2* a_{i-1}+a_i+a_{i+1}+a_{i-2}$，相反，如果先砍 $a_{i-1}$，再砍 $a_i$，代价为 $(0+a_i+a_{i+1})+(a_{i-2}+a_{i-1}+a_i)=a_{i-1}+2*a_i+a_{i+1}+a_{i-2}$，显然前者更优。

+ $a_i<a_{i-1}$，同理，应该先砍 $a_{i-1}$，再砍 $a_i$（注意上面都是考虑 $a_i$ 和 $a_{i-1}$，与 $a_{i+1}$ 的先后无关，如果是中间砍 $a_{i+1}$，那么当枚举到下一个的时候也会考虑，像这样的局部最优肯定是最优解，所以用这个贪心策略可以得到最低代价）。

题目还要求求方案的数量，我们可以根据贪心原则设计 DP，设 $f_{i,j}$ 表示将前 $i$ 棵树看完并且第 $j$ 次砍第 $i$ 棵树的方案数，依旧分三种情况：

+ $a_i=a_{i-1}$，那么 $f_{i,j}=\sum_{k=1}^{i-1}f_{i,k}$，也就是说 $i$ 与 $i-1$ 间没有位置关系要求，但 $k\le i-1$，注意此处砍 $a_i$ 不会对除了 $a_{i-1}$ 和 $a_{i+1}$ 其外的树有影响，所以第 $1$ 次到第 $i$ 次砍 $a_i$ 都可以。

+ $a_i>a_{i-1}$，那么 $f_{i,j}=\sum_{k=1}^{j-1}f_{i-1,k}$，也就是说 $a_i$ 要在砍 $a_{i-1}$ 之前。

+ $a_i<a_{i-1}$，那么 $f_{i,j}=\sum_{k=j}^{i-1}f_{i-1,k}$，也就是说 $a_i$ 要在砍 $a_{i-1}$ 之后，并且 $k\le i-1$。

这样时间复杂度是 $O(n^3)$ 的，用前缀和优化一下就是 $O(n^2)$。

### Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=5007;
const int M=1e9+7;
int a[N],f[N][N],sum[N][N];
main() 
{
	int n,ans=0;
	scanf("%lld",&n);
	for(int i=1;i<=n;i++)
	scanf("%lld",&a[i]);
	f[1][1]=sum[1][1]=1;
	for(int i=2;i<=n;i++)
	{
		for(int j=1;j<=i;j++)
		{
			if(a[i]==a[i-1])f[i][j]=sum[i-1][i-1]%M;
			if(a[i]>a[i-1])f[i][j]=sum[i-1][j-1]%M;
			if(a[i]<a[i-1])f[i][j]=(sum[i-1][i-1]-sum[i-1][j-1])%M+M;//前缀和是sum[i-1][i-1]-sum[i-1][j-1]而不是sum[i-1][i-1]-sum[i-1][j]，后者减去了f[i-1][j]
		}
		for(int j=1;j<=n;j++)sum[i][j]=(sum[i][j-1]+f[i][j])%M;
	}
	for(int i=1;i<=n;i++)
	ans+=f[n][i],ans%=M;
	printf("%lld",ans);
	return 0;
}
```

---

