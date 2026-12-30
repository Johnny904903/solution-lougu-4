# AT_joi2019ho_c たのしいたのしいたのしい家庭菜園 (Growing Vegetables is Fun 3)

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：0 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2019ho_c

## 题目描述

JOI 君凭借多年的家庭园艺经验，在自家院子里新种植了一种名为“ジョイ草”的植物。院子里东西方向依次排列着 $N$ 个花盆，从西侧开始依次编号为 $1$ 到 $N$。共有 $N$ 株ジョイ草，每个花盆里各种植一株。

春天到来时，JOI 君前去查看，发现ジョイ草的叶子出乎意料地呈现出各种颜色。同时，他还注意到ジョイ草的生长并不如预期。JOI 君对此感到疑惑，查阅书籍后得知如下信息：

- ジョイ草共有 $3$ 种类型，分别长有红色、绿色和黄色的叶子。
- 如果相同颜色叶子的ジョイ草靠得太近，会抑制它们的生长。

因此，JOI 君决定重新排列ジョイ草，使得相同颜色叶子的ジョイ草不会相邻。此时，JOI 君只能交换相邻的两株ジョイ草。也就是说，每次操作可以任选一个 $i$（$1 \leq i \leq N-1$），将第 $i$ 个花盆和第 $i+1$ 个花盆中的ジョイ草交换。

JOI 君希望用尽可能少的操作次数，使得相同颜色叶子的ジョイ草不再相邻。

给定ジョイ草的数量以及每株ジョイ草叶子的颜色，请编写程序，求出最少需要多少次操作才能实现目标。如果无法实现，请输出 $-1$。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$ $S$

$S$ 是一个长度为 $N$ 的字符串，第 $i$ 个字符（$1 \leq i \leq N$）表示第 $i$ 个花盆中ジョイ草的叶子颜色，红色为 `R`，绿色为 `G`，黄色为 `Y`。

## 输出格式

输出一个整数，表示最少需要的操作次数。如果无法实现目标，则输出 $-1$。

## 样例

### 样例输入 #1

```text
5
RRGYY
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
6
RRRRRG
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
20
YYGYYYGGGGRGYYGRGRYG
```

### 样例输出 #3

```text
8
```

## 提示

### 限制条件

- $1 \leq N \leq 400$。
- $S$ 是长度为 $N$ 的字符串。
- $S$ 的每个字符都是 `R`、`G` 或 `Y` 之一。

### 子任务

1. （5 分）$N \leq 15$。
2. （55 分）$N \leq 60$。
3. （15 分）$S$ 的每个字符都是 `R` 或 `G` 之一。
4. （25 分）无额外限制。

# 样例说明 1

在本输入样例中，可以如下操作，使得相同颜色的ジョイ草不再相邻：
- 首先，将第 $3$ 个花盆和第 $4$ 个花盆中的ジョイ草交换。
- 然后，将第 $2$ 个花盆和第 $3$ 个花盆中的ジョイ草交换。
这样，ジョイ草的排列变为 `RYRGY`。无法通过 $1$ 次或更少的操作实现目标，因此输出 $2$。

# 样例说明 2

在本输入样例中，无论如何操作，都无法使得相同颜色的ジョイ草不再相邻。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_joi2019ho_c たのしいたのしいたのしい家庭菜園 (Growing Vegetables is Fun 3)

- 作者：ivyjiao（UID 578029）
- 发布时间：2024-10-12 11:15
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/m8fuwpud

校内模拟赛出了两遍了，来写一下。

双倍经验：P6116，AT_joi2019ho_c。

首先考虑什么时候无解：当一种颜色的数量大于 $\lceil \dfrac n 2\rceil$ 时无解（这个要注意不能写成 $\lfloor \dfrac n 2\rfloor$，不然洛谷的 P6116 能过，AT 上的原题会被 hack）。

然后发现性质 $1$：交换同种颜色无意义。

由性质 $1$ 可得性质 $2$：若按原字符串的顺序给每个字符从前到后编号，则相同字符的内部顺序不变。

模拟赛第二次出的时候把 $R,G,B$ 换成了 $0,1,2$，这里直接按 $0,1,2$ 讲。

发现数字只有三种，感觉像是[乌龟棋](https://www.luogu.com.cn/problem/P1541)模型（我自己起的名字），而且数据范围很小，考虑建一个高维 dp。

设 $dp_{i,j,k,l}$ 为枚举到 $i$ 位，有 $j$ 个 $0$，$k$ 个 $1$，$i-j-k$ 个 $2$，当前位更改后为 $l$ 的最小交换次数。

由性质 $2$ 可得：$dp_{i,j,k,0}$ 一定是从第 $j$ 个 $0$ 那里转来的，剩下两个数同理（这里可能需要思考一下）。

依题意，若此时的第 $j$ 个 $0$ 的位置为 $x$，可得转移式子：$dp_{i,j,k,0}=\max(dp_{i-1,j-1,k,1},dp_{i-1,j-1,k,2})+|x-i|$，仔细想想，其实绝对值可以去掉的。

考虑求出 $x$，先找到原串中的第 $j$ 个 $0$ 的位置 $y$（直接预处理就行），在状态 $dp_{i,j,k,0}$ 中，有 $k$ 个 $1$，$l$ 个 $2$，若原串中 $y$ 以前的 $1,2$ 数量足够多那就不用做任何事情，$x=y$，否则需要把 $y$ 之后的 $1,2$ 前移，第 $j$ 个 $0$ 会被往后挤，则 $x=y+\max(0,k-sum_{y,1})+\max(0,i-j-k-sum_{y,2})$，$sum_{i,l}$ 表示前 $i$ 个位置有多少个 $l$，直接预处理。

然后发现这两个式子是可以合并的，直接用后面这个就行。

然后就过了。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=401;
int n,dp[2][N][N][3],a[N][3],sum[N][3],l1,l2,l3;
char s[N];
int main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>s[i];
        if(s[i]=='R') a[++l1][0]=i;
        if(s[i]=='G') a[++l2][1]=i;
        if(s[i]=='Y') a[++l3][2]=i;
        sum[i][0]=sum[i-1][0]+(s[i]=='R');
        sum[i][1]=sum[i-1][1]+(s[i]=='G');
        sum[i][2]=sum[i-1][2]+(s[i]=='Y');
    }
    if(max({l1,l2,l3})>(n+1)/2){
        cout<<-1;
        return 0;
    }
    memset(dp,0x3f,sizeof dp);
	dp[1][1][0][0]=a[1][0]-1;
	dp[1][0][1][1]=a[1][1]-1;
	dp[1][0][0][2]=a[1][2]-1;
    for(int i=2;i<=n;i++){
        for(int j=0;j<=l1;j++){
            for(int k=0;k<=l2;k++){
                int l=i-j-k;
                if(l>l3) continue;
                if(j) dp[i%2][j][k][0]=min(dp[(i-1)%2][j-1][k][1],dp[(i-1)%2][j-1][k][2])+a[j][0]+max(0,k-sum[a[j][0]][1])+max(0,l-sum[a[j][0]][2])-i;
                if(k) dp[i%2][j][k][1]=min(dp[(i-1)%2][j][k-1][0],dp[(i-1)%2][j][k-1][2])+a[k][1]+max(0,j-sum[a[k][1]][0])+max(0,l-sum[a[k][1]][2])-i;
                if(l) dp[i%2][j][k][2]=min(dp[(i-1)%2][j][k][0],dp[(i-1)%2][j][k][1])+a[l][2]+max(0,j-sum[a[l][2]][0])+max(0,k-sum[a[l][2]][1])-i;
            }
        }
    }
    cout<<min({dp[n%2][l1][l2][0],dp[n%2][l1][l2][1],dp[n%2][l1][l2][2]});
}
```

---

### 题解 2：题解：AT_joi2019ho_c たのしいたのしいたのしい家庭菜園 (Growing Vegetables is Fun 3)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-05-22 10:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4gz1cwyr

[luogu link](/problem/AT_joi2019ho_c)

[双倍经验](/problem/P6116)

[AtCoder link](https://atcoder.jp/contests/joi2019ho/tasks/joi2019ho_c)

# Description

有一个长度为 $n$ 的字符串 $s$，由 `R`，`G`，`Y` 组成，一次操作可以交换相邻的两个字母，最后要让所有相邻两个字符不同，问最少要用多少次操作，如果无解，输出 `-1`。

# Solution

**为了方便，下面把 `R`，`G`，`Y` 写成 $0,1,2$。**

首先考虑无解情况，从第一个开始，每隔一个位置放一个是能放最多的情况，放了 $\lceil \frac{n}{2} \rceil$ 个，所以只要有一个颜色的个数超过了 $\lceil \frac{n}{2} \rceil$ 就无解了。

仔细想可以发现，把一个颜色单独提出来，最后它的相对位置是不变的，这说明可以使用 dp，我们称这个性质为性质一。

观察数据范围，$1 \le n \le 400$，不可以用暴力，所以要 dp，但可以开很多维。

为了以后的 dp，设第 $i$ 个 $j$ 在原串的位置是 $pos_{i,j}$，原串的前 $i$ 位 $j$ 的个数是 $sum_{i,j}$ 个。

很容易想到一个五维 dp，$dp_{i,j,k,l,m}$ 表示处理完了前 $i$ 个颜色，分别有 $j,k,l$ 个 $0,1,2$，第 $i$ 位放的是 $m$。

$400^4 \times 3 = 7.68 \times 10^{10}$，显然会炸空间，注意到 $j+k+l=i$，所以 $l=i-j-k$，压掉了一维（但还是保留 $l$ 的定义），但还是要很大的空间，所以要开滚动数组。

先考虑 $m=0$ 时的转移。

显然相邻的两个不可以是同一颜色的，所以 $dp_{i,j,k,m} = \min(dp_{i,j-1,k,1},dp_{i,j-1,k,2}) + \omega$，其中 $\omega$ 是一个参数。

根据性质一，$m$ 肯定是原来的第 $j$ 个 $0$，所以只要算现在第 $j$ 个 $0$ 的位置 $p$，那么根据交换规则，$\omega = |p - i|$，就可以得到 dp 转移了。

注意到在进行前 $i-1$ 位的操作时，第 $j$ 个 $0$ 没有出现，所以 $p \ge i$，绝对值可以去掉，$\omega = p - i$。

在处理前 $i-1$ 个数时，原来在第 $j$ 个 $0$ 后面的 $1,2$ 会交换上来，把它挤到后面，这样，就有 $\max(0,k-sum_{pos_{j,0},1})$ 个 $1$，$\max(0,l-sum_{pos_{j,0},2})$ 个 $2$ 交换上来了，把第 $j$ 个 $0$ 挤到后面。由此可得 $p = pos_{j,0} + \max(0,k-sum_{pos_{j,0},1}) + \max(0,l-sum_{pos_{j,0},2})$。

最后我们得到转移：

$$
\begin{cases}
dp_{i,j,k,0} &= \min(dp_{i,j-1,k,1},dp_{i,j-1,k,2}) + pos_{j,0} + \max(0,k-sum_{pos_{j,0},1}) + \max(0,l-sum_{pos_{j,0},2}) - i\\
dp_{i,j,k,1} &= \min(dp_{i,j,k-1,0},dp_{i,j,k-1,2}) + pos_{k,1} + \max(0,j-sum_{pos_{k,1},0}) + \max(0,l-sum_{pos_{k,1},2}) - i\\
dp_{i,j,k,2} &= \min(dp_{i,j,k,0},dp_{i,j,k,1}) + pos_{l,2} + \max(0,j-sum_{pos_{l,2},0}) + \max(0,k-sum_{pos_{l,2},1}) - i\\
\end{cases}
$$

按照转移直接模拟就可以了，注意边界范围，总时间复杂度 $O(n \times sum_{n,0} \times sum_{n,1})$，根据均值不等式，最劣时 $O(n \times \frac{n}{2} \times \frac{n}{2})$，也就是 $O(n^3)$，带 $\frac{1}{4}$ 的常数。

# Code

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef char ch;
typedef string str;
typedef double db;
typedef __int128 i128;
const ll inf=9e18,maxn=401;
const i128 Inf=1e35;
ll n,cnt[3],sum[maxn][3],pos[maxn][3],dp[2][maxn][maxn][3];
str s;
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>s;
    ll temp=ceil(n/2.0);
	s=" "+s;
	for(int i=1;i<=n;i++)
	{
		if(s[i]=='R') pos[++cnt[0]][0]=i;
		if(s[i]=='G') pos[++cnt[1]][1]=i;
		if(s[i]=='Y') pos[++cnt[2]][2]=i;
		for(int j=0;j<=2;j++) sum[i][j]=cnt[j];
	}
	if(max({cnt[0],cnt[1],cnt[2]})>temp)
	{
		cout<<-1;
		return 0;
	}
    memset(dp,0x3f,sizeof(dp));
	dp[1][1][0][0]=pos[1][0]-1;
	dp[1][0][1][1]=pos[1][1]-1;
	dp[1][0][0][2]=pos[1][2]-1;
	for(int i=2;i<=n;i++)
	{
		for(int j=0;j<=cnt[0];j++)
		{
			for(int k=0;k<=cnt[1];k++)
			{
				if(j+k>i||i-j-k>cnt[2]) continue; //没有这么多 l 或者原来取太多了
				ll l=i-j-k;
                ll p=i%2,q=(i-1)%2;
				if(j) dp[p][j][k][0]=min(dp[q][j-1][k][1],dp[q][j-1][k][2])+pos[j][0]+max(0ll,k-sum[pos[j][0]][1])+max(0ll,l-sum[pos[j][0]][2])-i;//注意边界范围
				if(k) dp[p][j][k][1]=min(dp[q][j][k-1][0],dp[q][j][k-1][2])+pos[k][1]+max(0ll,j-sum[pos[k][1]][0])+max(0ll,l-sum[pos[k][1]][2])-i;//注意边界范围
				if(l) dp[p][j][k][2]=min(dp[q][j][k][0],dp[q][j][k][1])+pos[l][2]+max(0ll,j-sum[pos[l][2]][0])+max(0ll,k-sum[pos[l][2]][1])-i;//注意边界范围
			}
		}
	}
	cout<<min({dp[n%2][cnt[0]][cnt[1]][0],dp[n%2][cnt[0]][cnt[1]][1],dp[n%2][cnt[0]][cnt[1]][2]});
}
```
:::

---

### 题解 3：题解：AT_joi2019ho_c たのしいたのしいたのしい家庭菜園 (Growing Vegetables is Fun 3)

- 作者：Suin_tryin（UID 936388）
- 发布时间：2026-10-12 10:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tll0ebio

### +P6116 [JOI 2019 Final] 有趣的家庭菜园 3 / Growing Vegetables is Fun 3（青）

这也太吃操作了。

首先容易发现每种颜色内部的相对顺序不变，不妨 $dp_{i,j,k,0/1/2}$ 表示每种颜色分别匹配 $i,j,k$ 个，最后一个的颜色，这种状态的最小代价。

令长度 $l \leftarrow i+j+k$，考虑此时选了颜色 $0$，需要知道它移动多少，就需要知道它在新串当中的原来位置。记它在原串当中的位置是 $p$，在新串当中的位置就是 $l$，需要知道之前的插入操作对它造成的**影响**，即有多少 $1$ 和 $2$ 在原串当中在 $0$ 后面，一番操作之后到了 $0$ 前。记 $sum_{i,0/1/2}$ 表示 $0,1,2$ 数量前缀和。则这个 $0$ 后移了 $\max(0,j-sum_{p,1}) + \max(0,k - sum_{p,2})$，贡献就是 $p+\max(0,j-sum_{p,1}) + \max(0,k - sum_{p,2})-l$。

其他同理。

[code](https://atcoder.jp/contests/joi2019ho/submissions/79974773)

---

