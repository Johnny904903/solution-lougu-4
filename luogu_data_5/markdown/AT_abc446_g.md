# AT_abc446_g [ABC446G] 221 Subsequence

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc446_g

## 题目描述

对于一个由正整数组成的序列 $X = (X_1, \dots, X_n)$，我们称 $X$ 是一个 **221 序列**，当且仅当对其行程长度编码中的每一对（长度，数值），长度和数值都相等。更正式地说，满足以下条件的序列被称为 221 序列：

- 对于任意整数对 $(l, r)$，其中 $1 \leq l \leq r \leq n$，如果以下三个条件都成立，则有 $(r-l+1) = X_l$。
    - $l = 1$ 或（$l \geq 2$ 且 $X_{l-1} \neq X_l$）
    - $r = n$ 或（$r \leq n-1$ 且 $X_{r+1} \neq X_r$）
    - $X_l = X_{l+1} = \dots = X_r$

例如，$(2,2,3,3,3,1,2,2)$ 是一个 221 序列，但 $(1,1)$ 和 $(4,4,1,4,4)$ 不是 221 序列。

给定一个长度为 $N$ 的正整数序列 $A = (A_1, \dots, A_N)$，求 $A$ 的所有非空（不一定连续）子序列中，不同的 221 序列的数量，结果对 $998244353$ 取模。即使两个子序列来源于不同位置，只要它们作为序列完全相同，也只计数一次。

## 输入格式

输入按以下格式从标准输入读入：

> $N$  $A_1$  $A_2$  $\cdots$  $A_N$

## 输出格式

输出一行，为答案。

## 样例

### 样例输入 #1

```text
8
2 1 2 1 1 2 7 2
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
5
2 3 4 5 4
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
20
2 2 3 1 1 4 1 4 1 4 2 4 1 2 1 4 4 1 1 4
```

### 样例输出 #3

```text
15
```

## 提示

### 样例解释 1

作为 $A$ 的非空子序列出现的 221 序列有以下五个：

- $(1)$
- $(1,2,2)$
- $(2,2)$
- $(2,2,1)$
- $(2,2,1,2,2)$

### 样例解释 2

没有 221 序列作为 $A$ 的非空子序列出现。

### 约束条件

- $1 \leq N \leq 500\,000$
- $1 \leq A_i \leq N$
- 所有输入都是整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：AT_abc446_g 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-02-22 10:54
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/527ix89e

水 G 吗有点意思。

怪不得一车人 AK，我怎么没 AK。

哦没 AK 还好，要是 AK 了就搞笑了，第一次 AK 不报 ra 我可以笑我自己一辈子。

---

一看就是方案数 DP 的题目。

我们定义 $dp_i$ 表示当前考虑前 $i$ 个数字且必须以 $i$ 结尾的子序列数量，初始化 $dp_0 = 1$。

维护 $p$（一个 `vector`）记录当前每种数字出现位置的分布。

遍历 $i$ 范围 $1 \sim n$。首先将 $i$ 塞进 $p_{a_i}$，然后取 $sz$ 为当前 $p_{a_i}$ 的数字个数也就是长度。

如果当前 $sz=a_i$，也就是 $a_i$ 的个数恰好满足要求，那么取 $u$ 为 $p_{a_i}$ 的第一个值，显然有 $dp_i = \sum_{j=1}^{u-1} dp_j$。因为我们需要把 $u$ 及它往后到 $i$ 的所有值为 $a_i$ 的全部拎出来，中途也不能插其他数字，故只能在前面选取方案来拼接。

如果当前 $sz>a_i$，也就是说 $a_i$ 的个数多了，取 $l$ 为 $p_{a_i}$ 从后往前数第 $sz+1$ 个值，$r$ 为 $p_{a_i}$ 从后往前数第 $sz$ 个值。由于题目说明了位置不同但子序列相同的都只算作一个，因此我们取最靠后的一段，有 $dp_i = \sum_{j=1+1}^{r-1} dp_j$。诶，奇怪，为什么不是 $dp_i = \sum_{j=1}^{r-1} dp_j$ 呢？因为我们需要确保前面不能再有连续一段 $a_i$，这样会打破当前维护的这一段合法 $a_i$，因此我们只能插空选取中间部分，这样当 $sz \ge 2a_i$ 时也就有了两段 $a_i$ 子段的方案。

于是就有了一个 $O(n^2)$ 的算法，过不去，但是注意到每次的转移式都是连续一段 $dp$ 的和，不难想到维护一个前缀和 $sum$ 数组，当然需要初始化 $sum_0 = 1$。

这样就可以 $O(n)$ 解决问题了。

最终的答案是 $sum_n - 1$，因为你不能算上空集也就是 $sum_0$ 的情况。

时刻注意取模。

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
using namespace std;
const int N = 5e5+5;
const LL MOD = 998244353;
LL n,a[N],dp[N],sum[N];
vector<int> p[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    n=read();
    for(int i=1;i<=n;i++)a[i]=read();
    dp[0]=1,sum[0]=1;
    for(int i=1;i<=n;i++){
        p[a[i]].pb(i);
        int sz=p[a[i]].size();
        if(sz==a[i])dp[i]=sum[p[a[i]][0]-1];
        else if(sz>a[i]){
            int l=p[a[i]][sz-a[i]-1];
            int r=p[a[i]][sz-a[i]]-1;
            dp[i]=(sum[r]-sum[l]+MOD)%MOD;
        }sum[i]=(sum[i-1]+dp[i])%MOD;
    }cout<<(sum[n]-1+MOD)%MOD<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：abc446g

- 作者：Liyunze123（UID 816821）
- 发布时间：2026-02-22 09:07
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/7x41j78n

考虑动态规划。设 $dp_i$ 为满足下列条件的子序列数：
- 该子序列的结尾是 $a_i$
- 前 $i-1$ 个数不能凑出这个子序列

根据状态定义，可以得到如下转移方程：
- 设 $a_i$ 在前 $i$ 个数中出现 $k$ 次
- $k$ 必须大于或等于 $a_i$ 才有转移方程
- 设 $a_i$ 出现的 $k-a_i+1$ 次下标为 $p$，第 $k-a_i$ 次下标为 $q$（若没有则为 $0$）
- $dp_i=\sum_{j=q+1}^{p-1} dp_j$

使用前缀和维护，可做到 $O(n)$。

代码如下：
```
#include<bits/stdc++.h>
using namespace std;
const int mod=998244353;
int n,a,dp[500010],s[500010];
vector<int>e[500010];
int main(){
	scanf("%d",&n),dp[0]=s[0]=1;
	for(int w=1;w<=n;w++)e[w].push_back(0);
	for(int w=1;w<=n;w++){
		scanf("%d",&a);e[a].push_back(w);
		if(e[a].size()>=a+1)
			if(e[a].size()==a+1)dp[w]=s[e[a][e[a].size()-a]-1];
			else dp[w]=(s[e[a][e[a].size()-a]-1]-s[e[a][e[a].size()-a-1]]+mod)%mod;
		s[w]=(s[w-1]+dp[w])%mod;
	}
	printf("%d",(s[n]-1+mod)%mod);
	return 0;
}
```

---

### 题解 3：题解：AT_abc446_g [ABC446G] 221 Subsequence

- 作者：I_Love_DS（UID 1118614）
- 发布时间：2026-02-22 18:37
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/k4ryrdx3

感谢这题把我送上等级分 $1597$，表现力 $2010$。/hec

---

dp 优化板题。

先列出一个朴素 $O(n^2)$ 的 dp：$f_{i,j}$ 表示到第 $i$ 位，这个数已经重复 $j$ 次。朴素转移是 $O(1)$ 的，肯定过不了。

考虑整体转移。设 $f_i$ 为以第 $i$ 位**之前**为结尾，合法子序列的方案数。也就是对普通状态加前缀和。维护一个 $l_i$，使区间 $[l_i, i]$ 中有 $a_i$ 个 $a_i$。这部分可以用双指针解决，具体见代码，此处不展开。然后转移。

**本题要求将子序列去重！！**

打了好长时间的假算。/qd

这还不简单，直接计算 $l_i$ 到 $l_i$ 前第一个出现的 $a_i$ 为止，中间的贡献。做完了。

好抽象啊，看代码吧。

https://atcoder.jp/contests/abc446/submissions/73507998

---

### 题解 4：题解：AT_abc446_g [ABC446G] 221 Subsequence

- 作者：small_lemon_qwq（UID 715948）
- 发布时间：2026-02-22 13:42
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/beuiok6c

下文中的 $a$ 都指题目中的 $A$。

注意到要去重这个东西很奇怪，然后我们发现不去重似乎不好做，所以我们猜这个是在 221 序列上的 dp。

如果我们设 $f_i$ 表示一个以 $i$ 结尾的 221 序列的方案数，然后似乎转移不了，因为还要和原序列对应起来。

考虑设 $f_i$ 表示原序列中以 $i$ 位置结尾的方案数，但是要去重，所以我们定义一个 221 序列 $c$ 在 $a$ 中以 $x$ 位置结尾当且仅当满足以下条件：

1. 存在一个单调递增的下标序列 $b$ 满足 $|b|=|c|$ 且 $a_{b_i}=c_i$。
2. 所有合法的 $b$ 的最后一个元素的最小值是 $x$。

不难发现这样就可以去重了。

考虑转移。

对于一个 $f_i$，显然所有以 $i$ 结尾的 221 序列都以 $a_i$ 结尾，分 $3$ 种情况：
1. 若在 $i$ 位置及以前 $a_i$ 的出现次数不足 $a_i$，显然 $f_i=0$。
2. 若在 $i$ 位置及以前 $a_i$ 的出现次数恰好为 $a_i$，设第一次出现是在 $c$，有 $f_i=1+\sum\limits_{j=1}^{c-1} f_j$，即可以在 $j$ 后面拼接 $a_i$ 个 $a_i$。
3. 若在 $i$ 位置及以前 $a_i$ 的出现次数超过 $a_i$，设 $a_i$ 次之前的出现位置是 $l$，$a_i-1$ 次之前的出现位置为 $r$。注意，这里如果 $a_i=1$，则 $r=i$。转移：$f_i=\sum\limits_{j=l+1}^{r-1}f_j$，因为这个区间里的 $j$ 都满足 $a_j\neq a_i$ 且 $[j+1,i]$ 中有 $a_i$ 个 $a_i$。

使用前缀和优化即可做到 $\operatorname{O}(n)$。

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,a[500005],f[500005],sum[500005];
vector<int>v[500005];
constexpr int mod=998244353;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		v[a[i]].push_back(i);
		if(v[a[i]].size()<a[i]){
			sum[i]=sum[i-1];
			continue;
		}
		if(v[a[i]].size()==a[i]){
			f[i]=sum[v[a[i]][0]-1]+1;
		}else{
			int l=v[a[i]][v[a[i]].size()-a[i]-1];
			int r=v[a[i]][v[a[i]].size()-a[i]];
			f[i]=(sum[r-1]-sum[l]+mod)%mod;
		}
		sum[i]=(sum[i-1]+f[i])%mod;
	}
	cout<<sum[n];
	return 0;
}
```

---

### 题解 5：题解：AT_abc446_g [ABC446G] 221 Subsequence

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-02-22 11:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vstwsire

赛时没看到本质相同的只算一次瞪了半天...

## 题意

给定一个正整数序列 $X$，问其有多少个**本质不同的**满足下列要求的**非空子序列**。

+ 对于每个相同数字组成的连续段，设其长度为 $a$，值为 $b$，满足 $a=b$。

## Solution

考虑 DP。

设 $f_i$ 表示以位置 $i$ 结尾的本质不同的合法子序列的个数，不妨贪心的选择最后面的 $X_i$ 个 $X_i$，前面以任何一个不为 $X_i$ 的位置结尾都合法，转移用一个前缀和优化就能做到 $\mathcal O(n)$。

但是你发现算重了，因为就算结束位置不同构成的子序列也可能相同，需要容斥一下。

但你又发现靠后的方案是严格包含靠前的方案的，因此不妨对每个方案都在它最早出现的地方贡献答案，只需要对于每个值再做一个前缀和减掉即可。

时间复杂度 $\mathcal O(n)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned ll
const int N=5e5+5;
const ll mod=998244353;
int n,a[N],p[N];
ll s[N],w[N],f[N];
vector<int>e[N];
int id(int col,int p){
	return e[col][p];
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;++i)
		scanf("%d",&a[i]),e[a[i]].push_back(i),p[i]=e[a[i]].size()-1;
	s[0]=1;
	for(int i=1;i<=n;++i){
		if(p[i]<a[i]-1)
			f[i]=0;
		else if(p[i]==a[i]-1)
			f[i]=s[id(a[i],p[i]-a[i]+1)-1];
		else
			f[i]=(mod+s[id(a[i],p[i]-a[i]+1)-1]-w[id(a[i],p[i]-a[i])])%mod;
		if(p[i])
			f[i]=(f[i]+mod-w[id(a[i],p[i]-1)])%mod;
		if(p[i]>0)
			w[i]=(w[id(a[i],p[i]-1)]+f[i])%mod;
		else
			w[i]=f[i];
		s[i]=(s[i-1]+f[i])%mod;
	}
	s[n]=(s[n]+mod-1)%mod;
	printf("%lld",s[n]);
	return 0;
}
```

::::

---

### 题解 6：题解：AT_abc446_g [ABC446G] 221 Subsequence

- 作者：David_H_（UID 238981）
- 发布时间：2026-02-22 17:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wlyjbu39

## 题意

给定序列 $A$，定义**好的子序列**是满足对于每一个数值相同的连续段，数值等于连续段的长度的子序列。

要求找到所有不同好的子序列的个数。

## 思路

第一反应肯定是 dp。简单思考一下如果定义状态是 $dp_i$ 为以 $i$ 结尾的好的子序列的个数，我们要怎么转移。在转移的过程中，对给定的元素 $a_i$，我们期待快速找到 $a_i$ 前面的 $a_i$ 个相同的元素出现的位置。这个可以通过预处理做到 $O(n)-O(1)$ 实现。具体做法是，将所有相同数值出现的下标收集在一起，存储在 `pos` 数组中。例如，如果数值 $a_i$ 在原数组下标 $p_{1},\cdots, p_{k}$ 出现，那么在 `pos` 的 $head_{a_i}$ 开头的一段连续区间内存 $p_{1},\cdots, p_{k}$。然后记录一个 `rank` 数组（代码实现里面是 `rank_idx`），表示当前这个**位置**是这个数在相同数种第几次出现。

::::info[关于这个 trick...]
这个 trick 在 [P5048](https://www.luogu.com.cn/problem/P5048) 中也能用到，在那里我们利用这个将 $O(\log n)$ 的二分查找转化为了 $O(1)$ 的直接跳表。
::::

我们转移的过程中，相当于去查 $rank_{i}$ 的跳跃，经由 $pos$ 映回 $A$。这个跳跃是 $O(1)$ 的。因此我们可以写出转移方程

$$
dp_i=\sum_{k=pos_{head[a_i]+rank[i]-a_i}+1}^{pos_{head[a_i]+rank[i]-a_i+1}-1} dp_k.
$$

这个的意思就是我们从 $a_i$ 出现 $a_i+1$ 次到 $a_i$ 次之间的所有位置（不含两端）进行求和。特别的，我们规定一下 $dp_0=1,dp_{k}=0,\forall k<0$ 就好（或者在我的实现中特判一下 $rank_{i}=a_i-1$ 的情况）。

上面这个式子可以通过前缀和优化获得一个 $O(n)$ 的做法。因此总的时间复杂度是 $O(n)$ 的，足以通过此题。

最终我们的答案就是 $\sum_{i=1}^n dp_i$。简单统计即可。

## Code

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
const int MAXN = 500000 + 5;
const ll MOD = 998244353;

int n;
int a[MAXN], siz[MAXN], head[MAXN], cur[MAXN];
int pos[MAXN], rank_idx[MAXN];
ll dp[MAXN], sum[MAXN];

int main() {
    cin.tie(nullptr)->sync_with_stdio(false);
    cin >> n;

    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        siz[a[i]]++;
    }

    for (int i = 1; i <= n; i++) {
        head[i] = head[i - 1] + siz[i - 1];
    }

    for (int i = 1; i <= n; i++) {
        pos[head[a[i]] + cur[a[i]]] = i;
        rank_idx[i] = cur[a[i]];
        cur[a[i]]++;
    }

    for (int i = 1; i <= n; i++) {
        if (rank_idx[i] == a[i] - 1) {
            dp[i] = (sum[pos[head[a[i]]] - 1] + 1) % MOD;
        } else if (rank_idx[i] >= a[i]) {
            dp[i] =
                (sum[pos[head[a[i]] + rank_idx[i] - a[i] + 1] - 1] -
                 sum[pos[head[a[i]] + rank_idx[i] - a[i]]] + MOD) %
                MOD;
        }
        sum[i] = (sum[i - 1] + dp[i]) % MOD;
    }

    ll ans = 0;
    for (int i = 1; i <= n; i++) { ans = (ans + dp[i]) % MOD; }

    cout << ans << endl;

    return 0;
}
```

---

### 题解 7：题解：AT_abc446_g [ABC446G] 221 Subsequence

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-02-23 02:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/re5jv0k9

算道简单的 G 了。
## 思路
考虑 DP，定义状态 $dp_i$ 为以下标 $i$ 为结尾的子序列数量。

那么我们如何转移呢？设 $pos_{i,j}$ 表示第 $j$ 个 $i$ 的位置，而 $cnt_i$ 表示**当前**有几个 $i$。由于题中说重复的子序列不算，所以我们选择后 $a_i$ 个 $a_i$ 来当作子序列的结尾，这样就能不遗漏的统计出了。

于是你写出了这么一个方程：
$$dp_i=\sum_{j=1}^{R-1}dp_j$$
其中 $R=pos_{a_i,cnt_{a_i}-a_i}$。

但这个式子是错的。因为我们可能会数重复：**我们前面可能不止一种 $a_i$ 个 $a_i$ 的选择，但实际我们只能选一种**。

所以转移方程应为：
$$dp_i=\sum_{j=L+1}^{R-1}dp_j$$
其中 $L=pos_{a_i,cnt_{a_i}-a_i-1},R=pos_{a_i,cnt_{a_i}-a_i}$。

不难发现可以用前缀和优化，时间复杂度 $O(n)$。

这代码差点比我 E 都短。
## 代码

```cpp
const int mod=998244353;
const int N=1e5+8;
int n,ans;
int a[N];
int dp[N],sum[N];
vector<int> pos[N]; 
signed main()
{
	n=read();
	for(int i=1;i<=n;i++) a[i]=read();
	dp[0]=sum[0]=1;
	for(int i=1;i<=n;i++)
	{
		pos[a[i]].pb(i);
		int cnt=pos[a[i]].size(),L,R;
		if(cnt==a[i]) //特判L=0
		{
			R=pos[a[i]][cnt-a[i]];
			dp[i]=sum[R-1];
		}
		else if(cnt>a[i]) 
		{
			L=pos[a[i]][cnt-a[i]-1],R=pos[a[i]][cnt-a[i]];
			dp[i]=(sum[R-1]-sum[L]+mod)%mod;
		} 
		sum[i]=(sum[i-1]+dp[i])%mod;
		ans=(ans+dp[i])%mod;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 8：题解：AT_abc446_g [ABC446G] 221 Subsequence

- 作者：this54c（UID 1047147）
- 发布时间：2026-02-22 22:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9vska5uv

考虑这个子序列的形态是通过拼接的方式，所以考虑动态规划。

发现此题相同的子序列只能统计一次，这点较为棘手。

考虑判断一个序列是否是另一个序列的子序列，肯定是通过双指针，每次第二个序列能匹配就匹配，不然指针后移，这其实本质上是在尝试让第一个序列匹配上第二个序列最前的能匹配的子序列。

为了我们的转移需要，我们可以仿照上述方法，**钦定每一个合法子序列在当前序列的最后面产生贡献**，这样做一定是对的。

开始设状态，设 $f_i$ 为以第 $i$ 个数结尾的所有子序列个数，$g_i$ 为 $A[1,i]$ 这部分的答案。

首先考虑 $f_i$ 怎么求。我们直接考虑 $f_i$ 是由一个 $A[i]$ 的极长连续段在它的前面拼接上任意一个不以值 $A[i]$ 结尾的子序列得到的。而我们钦定了每一个子序列在当前序列的最后面产生贡献，所以这个 $A[i]$ 的极长连续段一定是当前最后 $A[i]$ 个 $A[i]$ 组成的，所以说如果不考虑不以值 $A[i]$ 结尾这个限制，我们的 $f_i$ 就是等于 $g_j$，其中 $j$ 为当前倒数第 $A[i]$ 个 $A[i]$ 的前一个位置。对于这个限制条件，我们再次发挥我们的钦定性质，这一部分中以 $A[i]$ 结尾的子序列全部贡献在 $f_k$ 上，其中 $k$ 是当前倒数第 $A[i]+1$ 个 $A[i]$ 的位置，将其减去即可。

然后 $g_i$ 怎么求。朴素的部分，$g_i=g_{i-1}+f_i$。但是，我们钦定了一定要在最后面被统计，所以我们要减去上一个以 $A[i]$ 结尾造成的贡献。

最后空序列不被统计在内，所以我们输出 $g_n-1$ 即可。

感觉这题纯文字很难讲清楚，结合代码和注释看吧。

```cpp
#include <bits/stdc++.h>
#define N 5000010
#define mod 998244353
#define int long long
using namespace std;
int n, a[N];
int dp[N], pre[N];
//dp对应上文的f，pre对应上文的g
vector<int> pos[N];
int p[N];
signed main()
{
	cin >> n;
	for (int i = 1; i <= n; i++) pos[i].push_back(0);//为了方便子序列从空序列转移，我们定义第0个a[i]在0的位置
	for (int i = 1; i <= n; i++) cin >> a[i], pos[a[i]].push_back(i), p[i] = pos[a[i]].size() - 1;
	pre[0] = 1;//依旧方便转移，我们定义f[0]=0,g[0]=1
	for (int i = 1; i <= n; i++)
	{
		if (p[i] >= a[i]) dp[i] = (pre[pos[a[i]][p[i] - a[i] + 1] - 1] - dp[pos[a[i]][p[i] - a[i]]] + mod) % mod;
		//这个if的意思是如果你要一个以a[i]结尾的极长合法段，那么至少得存在a[i]个a[i]
		//然后后面那两个pos[a[i]]就是找上述说的两个东西
		int ps = upper_bound(pos[a[i]].begin(), pos[a[i]].end(), i - 1) - pos[a[i]].begin() - 1;//找上一个a[i]在的位置
		pre[i] = (pre[i - 1] - dp[pos[a[i]][ps]] + mod + dp[i]) % mod;
	}
	cout << (pre[n] - 1 + mod) % mod;
	//别忘了在这里取模，不然你会wa一个点（因为这个没ak...)
	return 0;
}
```

---

### 题解 9：[ABC446G] 221 Subsequence 的题解

- 作者：ANDER_（UID 1226854）
- 发布时间：2026-02-22 10:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uompjah0

得开 `long long`。

对于一段由 $t$ 个 $t$ 组成的合法段，这 $t$ 个数字在 $A$ 上可能不连续。于是这里使用了一个经典 trick，假设当前这个合法段的开头已经确定，我们总是强制钦定合法段的唯一选择为其后面的，值为 $t$ 的连续 $t$ 个位置。可以发现，这样算并不影响答案的结构，但是可以帮助去重。

设 $dp_i$ 表示以下标 $i$ 结尾，且钦定位置 $i$ 已经选择的方案数。用 $pos_x$ 表示数字 $x$ 在原序列中的下标组成的递增序列。定义 $i$ 在 $pos_{A_i}$ 中的下标为 $idx$，也就是其中的第 $idx$ 个数。

那么若 $i$ 及以前的 $A_i$ 根本不足 $A_i$ 个，即 $idx < A_i$，那么肯定无法构成转移。

否则，连续使用的 $A_i$ 下标应为 $pos_{A_i,idx - A_i + 1},\dots,pos_{A_i,idx}$。考虑 $dp_i$ 可以从哪些位置转移，由于我们强制钦定了 $A_i$ 的选择，所以转移的左端点 $l$ 为上一次 $A_i$ 出现的位置，若 $idx-A_i + 1 = 1$，则 $l = 0$。否则，$l = pos_{A_i,idx - A_i}$。因为若跳过了上次选择的 $A_i$，合法的选择区间就必须都向前平移一个位置，与钦定的选择矛盾。对于右端点 $r$，其应当等于 $pos_{A_i,idx - A_i + 1} - 1$。

还需注意，不能在上一次选择 $A_i$，因为两个连起来就破坏了 221 结构。

故有：

$$
\begin{aligned}

dp_i &= \displaystyle\sum_{

\begin{subarray}{l}
l \le j \le r\\
A_j \not=A_i
\end{subarray}}dp_j\\
&= \displaystyle\sum_{l\le j\le r}dp_j - \displaystyle\sum_{

\begin{subarray}{l}
l \le j \le r\\
A_j =A_i
\end{subarray}}dp_j
\end{aligned}
$$

第一项是全局求和，可以开一个 BIT 维护。第二项是对于 $A_i$ 位置的求和，可以开 $n$ 棵 BIT，每棵 BIT 以 $A_i$ 出现的相对位置为下标，也就是有 $|pos_{A_i}|$ 个下标。计算时二分出 $l,r$ 在 $pos_{A_i}$ 中的位置即可。

时间复杂度 $O(n\log n)$。注意用 `vector` 开这 $n$ 个 BIT，这样空间还是 $O(n)$。

::::success[代码]
```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
// #define MSOD

using namespace std;
using ll = long long;

constexpr ll N = 5e5 + 5, M = 998244353;

int n;
int a[N], idx[N];
vector<int> pos[N];
struct BIT {
	int n;
	vector<int> t;
	inline void init(int B) {
		n = B + 1;
		t.resize(B + 1);
		return;
	}
	inline void upd(int pos, int d) {
		for(int i = pos ; i && i <= n ; i += ((-i) & i)) {t[i] += d, t[i] %= M;}
		return;
	}
	inline int qry(int pos) {
		int res = 0;
		for(int i = pos ; i ; i -= ((-i) & i)) {res += t[i], res %= M;}
		return res;
	}
	inline int ran(int l, int r) {
		return (l > r ? 0 : (qry(r) - qry(l - 1) + M) % M);
	}
} T1[N], T2;
inline void solve()	{
	cin>>n;
	for(int i = 1 ; i <= n ; i ++) {
		cin>>a[i];
		pos[a[i]].push_back(i);
	}
	for(int i = 1 ; i <= n ; i ++) {
		for(int j = 0 ; j < pos[i].size() ; j ++) {
			idx[pos[i][j]] = j + 1;
		}
		T1[i].init((int)pos[i].size());
	}
	T2.init(n + 1);
	ll ans = 0, dp = 1;
	for(int i = 1 ; i <= n ; i ++) {
		int A = a[i], id = idx[i];
		if(id < A) {continue;}
		int L = (id - A == 0 ? 0 : pos[A][id - A - 1]), R = pos[A][id - A] - 1;
		ll dp1 = 0;
		if(L == 0) {dp1 += dp, dp1 %= M;}
		if(1 <= R && max(1ll, L) <= R) {dp1 += T2.ran(max(1ll, L), R), dp1 %= M;}
		ll sm = 0;
		int LL = lower_bound(begin(pos[A]), end(pos[A]), L) - begin(pos[A]);
		int RR = upper_bound(begin(pos[A]), end(pos[A]), R) - begin(pos[A]);
		if(LL < RR) {sm = T1[A].ran(LL + 1, RR);}
		ll dp2 = ((dp1 - sm) % M + M) % M;
		if(dp2) {
			ans += dp2, ans %= M;
			T1[A].upd(id, dp2);
			T2.upd(i, dp2);
		}
	}
	cout<<ans;
	return;
}

signed main() {
	ios::sync_with_stdio(false), cout.tie(0), cin.tie(0);
	int TC = 1;
#ifdef MSOD
	cin>>TC;
#endif
	while(TC --) {
		solve();
	}
	return 0;
}
```
::::

---

