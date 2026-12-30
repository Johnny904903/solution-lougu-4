# AT_arc125_d [ARC125D] Unique Subsequence

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc125_d

## 题目描述

给定一个长度为 $N$ 的整数序列 $A_1,A_2,\cdots,A_N$。

请你求出 $A$ 的所有满足下述条件的非空子序列 $s$ 的个数，并对 $998244353$ 取模：

- 从 $A$ 中取出 $s$ 的方法是唯一的。也就是说，设 $s=(s_1,s_2,\cdots,s_k)$，存在且仅存在一组下标序列 $1 \leq idx(1) < idx(2) < \cdots < idx(k) \leq N$，使得 $A_{idx(i)}=s_i$ 对于 $1 \leq i \leq k$ 都成立。

## 输入格式

输入以如下格式从标准输入读入：

> $N$
>
> $A_1$ $A_2$ $\cdots$ $A_N$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3
1 2 1
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
4
4 2 1 3
```

### 样例输出 #2

```text
15
```

### 样例输入 #3

```text
12
1 2 3 6 9 2 3 3 9 6 1 6
```

### 样例输出 #3

```text
1178
```

## 提示

### 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq A_i \leq N$
- 输入的所有值均为整数。

### 样例解释 1

以下 $5$ 个子序列满足条件：
- $(1,1)$
- $(1,2)$
- $(1,2,1)$
- $(2)$
- $(2,1)$

子序列 $(1)$ 有 $2$ 种取法，因此不满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_arc125_d [ARC125D] Unique Subsequence

- 作者：Conan15（UID 565040）
- 发布时间：2025-02-21 20:17
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/9b41v20m

这题看上去很 DP，但是“**仅出现一次的子序列**”这个东西并不好刻画，我们考虑把它**转化**成另一种表现形式。\
反过来想：什么时候会出现**重复**的子序列呢？当前在 $i$ 这个位置，如果在后面有 $j \lt k$，并且 $a_j = a_k$，那么 $[1,i]$ 的子序列就可以和 $j,k$ 分别拼接得到重复的子序列。\
观察到 $a_j = a_k$，所以我们记 $lst_i$ 表示 $a_i$ 上一次出现的下标。

设 $dp_i$ 表示强制选择 $i$，以 $i$ 结尾的合法子序列数量。\
根据上述推理，$\forall j \in [1,lst_i)$ 对 $dp_i$ 是**没有贡献**的，因为这会导致出现重复子序列。\
而 $\forall j \in (lst_i,i)$ 对 $dp_i$ 是**有贡献**的，不会重复，直接加上即可。\
那 $dp_{lst_i}$ 呢？设 $i$ 这个位置是第 $c$ 次出现 $a_i$，则 $lst_i$ 位置是第 $c-1$ 次出现，即会拼接出一个长度为 $c-1$，全都是 $a_i$ 的子序列。\
然而 $a_i$ 的出现会导致长度为 $c-1$ 的子序列再出现一次，长度为 $c$ 的子序列出现第一次，**加减一就抵消了**。\
同理，以 $lst_i$ 结尾的所有合法子序列，由于 $a_i$ 的出现都会**被重复计数**，但是如果在 $lst_i$ 后面直接加上 $a_i$ 就会产生新的子序列。\
所以我们令 $dp_{lst_i} \to dp_i, dp_{lst_i} = 0$。

容易写出 $O(n^2)$ 的转移代码，但是 $n \leq 2 \times 10^5$。\
考虑优化，发现上述转移方程是**区间和，单点改**的形式，显然可以用**树状数组**优化。

代码中保留 $O(n^2)$ 部分转移，省略 Modint 定义部分。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 15, mod = 998244353;

template <class type,const type mod> struct Modint{ Conan15 qwq? };
typedef Modint<long long, mod> Mint;    //记得自定义 mod

int n, a[N];
int id[N], lst[N];
Mint dp[N], ans;

Mint tr[N];
void add(int x, Mint d) {
    for ( ; x < N; x += x & -x) tr[x] += d;
}
Mint query(int x) {
    if (x == -1) return 0;
    Mint res = 0;
    for ( ; x ; x -= x & -x) res += tr[x];
    return res;
}

int main() {
    scanf("%d", &n);
    for (int i = 1; i <= n; i++) {
        scanf("%d", &a[i]);
        lst[i] = id[a[i]], id[a[i]] = i;
    }
    
    // for (int i = 1; i <= n; i++) {
    //     int pos = lst[i];
    //     for (int j = pos; j < i; j++) dp[i] += dp[j];
    //     if (!pos) dp[i]++;
    //     dp[pos] = 0;
    // }
    
    for (int i = 1; i <= n; i++) {
        int pos = lst[i];
        dp[i] = query(i - 1) - query(pos - 1);
        if (!pos) dp[i]++;
        else add(pos, -dp[pos]), dp[pos] = 0;
        add(i, dp[i]);
    }
    
    for (int i = 1; i <= n; i++) ans += dp[i];
    printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 2：[ARC125D] Unique Subsequence

- 作者：Flandres（UID 767630）
- 发布时间：2023-07-24 17:15
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/i4qaqvr4

## Description

求一个序列中**只出现过一次**的非空子序列的数量。

----------------------------------------

## Solution

一眼 dp。

考场上 dp 状态设计的不好，白费劲推了半天 sad。

我们令 $f_{i}$ 表示**以i结尾的合法子序列数量**。同时对于每一个数值 $a_{i}$，记录其上一次出现的位置 $lst_{a_{i}}$。

不难发现，在 $lst_{a_{i}}$ 之前的答案对当前的答案是没有贡献的。（因为在 $lst_{a_{i}}$ 之前的答案加上 $lst_{a_{i}}$ 和加上 $i$ 是两个相同的子序列，不满足题意。）

所以我们容易得到转移方程：

$$f_{i}=\sum_{j=lst_{a_{i}}}^{i-1}f_{j}$$

然后在转移结束后把 $f_{lst_{a_{i}}}$ 的贡献清零，因为已经不可能再有以 $lst_{a_{i}}$ 结尾的合法序列了。

对于每一个**新出现的数值** $a_{i}$ 其初始状态为 $1$，即选择它本身

暴力转移会 TLE，可以使用树状数组优化，单点修改并且维护区间和。


```cpp
	n=read();
	for(rg u32 i=1;i<=n;++i)a[i]=read();
  	for(rg u32 i=1;i<=n;++i){
		if(!lst[a[i]]){dp[i]=1;}
		dp[i]=(dp[i]+BIT::query(i-1)-BIT::query(lst[a[i]]?lst[a[i]]-1:0))%mod;
		BIT::modify(i,dp[i]);
		BIT::modify(lst[a[i]],-dp[lst[a[i]]]);
		dp[lst[a[i]]]=0;
		lst[a[i]]=i;
	}
	std::cout<<(BIT::query(n)+mod)%mod;
```

---

### 题解 3：ARC125D

- 作者：Magus（UID 701460）
- 发布时间：2026-08-15 16:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gfm4y7w0

## 前言

垃圾题。

## 题解

::::info[题目限制]

尝试把“唯一的”这个很何意味的东西转化一下。举个例子，$A$ 为：

$$\texttt{1 2 3 2 4}$$

我们发现 $\texttt{(1,2)}$ 这个子序列可以通过选 $A_1,A_2$ 或 $A_1,A_4$ 取得，所以它就不是唯一的。

::::

::::success[转化]

在上面的例子中，我们发现，当一个**唯一的**子序列 $S$ 中的某一对相邻元素 $S_x,S_{x+1}$，设 $S_x$ 的位置为 $l$，$S_{x+1}$ 的位置为 $r$，必须保证 $[l,r]$ 之间没有与 $S_x,S_{x+1}$ 的值相同的元素，否则就可以选另一个而不唯一了。

那么我们设上一个与 $A_i$ 相同的元素的位置为 $lst_i$，如果要想使 $A_i$ 接到当前前缀已经处理完的子序列的末尾，那么这些子序列的末尾位置必须在 $[lst_i+1,i-1]$ 内。

::::

::::success[解法]

有了以上性质，我们可以轻松列出一个状态 $dp_{i,j}$ 表示以位置 $i$ 为结尾长为 $j$ 的子序列方案有多少种。

然后我们发现第二维并没有啥用处，增加了非必要的枚举，再根据这个 $n \leq 2 \times 10^5$ 的数据范围，返璞归真，设 $dp_i$ 表示前缀 $1-i$ 中以位置 $i$ 为结尾的子序列方案有多少种，当 $A_i$ 为 $A$ 中第一个 $A_i$ 的值时，也就是 $lst_i=0$ 时，答案为 $1$，因为当前前缀的它是唯一的。

可以轻松列出转移方程：

$${dp_i=\begin{cases}\sum\limits_{j=lst_i+1}^{i-1} dp_j&\text{if }lst_i \neq 0 \\

1&\text{if }lst_i=0
\end{cases}}$$

但是暴力转移 $\mathcal{O}(n^2)$ 的复杂度是无法接受的，我们发现第一个式子为一个区间和的形式，那么我们可以使用一个树状数组或者线段树来做到 $\mathcal{O}(n \log n)$。

但是你会发现这样算会算重复，为什么呢？原因在于它每出现一个重复的 $A_i$ 值时，就不能以原来的 $lst$ 的位置作为末尾了，这是显然的，因为如果以原 $lst$ 的位置作为末尾的话，那么在之后的转移中， $[lst+1,i-1]$ 这个区间会出现另外一个 $A_i$ 值，可能不是非常好理解，还是以原来的例子：

$$\texttt{1 2 3 2 4}$$

在运行到 $i=5$ 时，转移的区间将会是 $[1,4]$，这个时候我们发现 $dp_2$ 与 $dp_4$ 的值都被算上了，而 $A_2$ 与 $A_4$ 的值是相同的，所以，我们在发现一个新的 $A_i$ 时，需要将 $dp_{lst_i}$ 赋值为 $0$，综上这道题就做完了。

时间复杂度 $\mathcal{O}(n \log n)$。

::::

::::success[Code]

```cpp
/*
Coder:Magus 
-static -std=c++14 -O2 -Wall -Wl,--stack=2147483647 -Wshadow
多测要清空！清空！清空！ 
风が私を呼んでいる
*/
#include<bits/stdc++.h>
#define FastIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0)
#define int long long
#define I using
#define AK namespace
#define CSPS2026 std
I AK CSPS2026;
const int maxn=1e6+10,maxm=1e3+10,mod=998244353;
int t,n,m,x,y,z,u,v,w,ans,arr[maxn],c[maxn],dp[maxn],mp[maxn],lst[maxn];
int lowbit(int x)
{
	return x&-x;
}
void update(int u,int x)
{
	if(!u)return;
	while(u<=n)
	{
		c[u]+=x;
		u+=lowbit(u);
	}
	return;
}
int query(int x)
{
	if(!x)return 0;
	int res=0;
	while(x)
	{
		res+=c[x];
		x-=lowbit(x);
	}
	return res;
}
signed main()
{
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>arr[i];
		lst[i]=mp[arr[i]];
		mp[arr[i]]=i;
	}
	for(int i=1;i<=n;i++)
	{
		dp[i]=dp[lst[i]];
		if(!lst[i])dp[i]++;
		dp[i]+=query(i-1)-query(lst[i]);
		dp[i]%=mod;
		update(i,dp[i]);
		update(lst[i],-dp[lst[i]]);
		dp[lst[i]]=0;
	}
	ans=(query(n)+mod)%mod;
	cout<<ans%mod;
	return 0;
}
/*
出好的题！
覆知盖点广识，题着切有目实合的际景背，解较比然自法。
出给题赞点人！
更的要据重是数正本基确，符一合好道的本题标准基！
*/
```


::::

---

### 题解 4：[ARC125D] Unique Subsequence

- 作者：白简（UID 453406）
- 发布时间：2023-07-24 20:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xnswsnu7

设 $pre_i$ 表示在 $i$ 之前最后一个和 $i$ 相同的数的位置，$dp_i$ 表示第 $i$ 个数为结尾的序列的合法方案数。

对于 $pre_i = 0$，即在 $i$ 之前不存在与 $i$ 相同的数，$dp_i$ 由 $\left[ 1,i - 1 \right]$ 转移过来。由于这个数还没有在之前出现过，它本身也是一个合法序列，所以要加 $1$。

$$dp_i= \sum_{j=1}^{i-1}dp_j + 1$$

对于 $pre_i \neq 0$，即在 $i$ 之前存在与 $i$ 相同的数，那么我们考虑 $\left[ 1,pre_i - 1 \right]$ 这部分，由于 $i$ 已经在之前出现过了，这部分序列加上 $i$ 的部分在 $pre_i$ 已经处理过了，再加的话会导致重复。

考虑 $\left[ pre_i,i - 1 \right]$ 这部分，对于之前加过的单独的 $i$，这时候要 $-1$，但是又因为产生了新序列 $\left\{ pre_i,i \right\}$，这里要 $+1$，所以最终不加不减。

$$dp_i=\sum^{i-1}_{j=pre_i}dp_j$$

最后我们用树状数组对区间求和进行优化。

---

### 题解 5：题解：AT_arc125_d [ARC125D] Unique Subsequence

- 作者：Meickol（UID 729895）
- 发布时间：2026-04-21 22:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7xj1tf7a

树状数组优化 DP。

假设当前处理到了第 $i$ 个位置，记上一次出现 $a_i$ 的位置是 $lst_{a_i}$，那么我们显然对于 $f_i$ 可以从 $[lst_{a_i},i−1]$ 这些位置转移过来，也就是在这些状态的子序列末尾加上 $a_i$，这样是合法的。而对于 $[1,lst_{a_i}−1]$ 这些位置的状态显然是不能转移过来的，因为 $f_{lst_{a_i}}$ 这个位置已经包含了 $[1,lst_{a_i}−1]$ 这些位置后面加 $a_i$ 的方案数了。

因此转移方程有：
$$
\large f_i = \sum_{j=lst_{a_i}}^{i-1} f_{j}
$$
::::info[DP 转移实现细节]

- 若不存在 $j \lt i$ 使得 $a_j=a_i$，即 $lst_{a_i} =0$，显然 $f_i$ 可以除了从 $[1,i-1]$ 这些位置转移而来之外，$a_i$ 本身还可以作为开头，即 $\displaystyle f_i \gets 1+ \sum_{j=1}^{i-1} f_{j}$。
- 若存在 $j \lt i$ 使得 $a_j=a_i$，即 $lst_{a_i} \ne 0$，则在完成 $\displaystyle f_i \gets \sum_{j=lst_{a_i}}^{i-1} f_{j}$ 转移后，需要将 $f_{lst_{a_i}}$ 的贡献清零，因为在这之后已经不可能再有以 $f_{lst_{a_i}}$ 结尾的合法序列了。
::::

暴力转移会 TLE，你可能想到了前缀和优化这个转移，但你注意对于清零 $f_{lst_{a_i}}$ 这个操作，由于 $lst_{a_i} \lt i$，清零后还要对应更新前缀和数组，而更新前缀和数组显然是 $O(N)$ 的转移，自然会 TLE。因此这个转移操作还是用树状数组进行优化最合适，动态单点修改并且维护区间和。

最终答案可通过累加每个位置 $i$ 作为结尾时的总和，即：
$$
ans = \sum_{i=1}^n f_i
$$


::::info[取模细节]
注意到 $f_i$ 是可能爆 long long 的，因此我们要在途中及时取模，而由于需要用树状数组将 $f_{lst_{a_i}}$ 的贡献清零，处理这个修改的过程中，取模后的结果可能为负，注意处理为正。
::::


::::success[Code]
```cpp line-numbers
#define rep(x,y,z) for(int x=y;x<=z;x++)
typedef long long LL;
const int N=2e5+5,MOD=998244353;
template <typename T>
struct Fenwick {
    int n;
    vector<T> tr;

    Fenwick(int n) : n(n), tr(n + 1) {}

    void Add(int x, T v) {
        for (; x <= n; x += x & -x)
            tr[x] += v,tr[x]+=MOD,tr[x]%=MOD;
    }
    T sum(int x) {
        T res = {};
        for (; x; x -= x & -x)
            res += tr[x],res%=MOD;
        return res;
    }

    T Sum(int l, int r) { return sum(r) - sum(l - 1); }
    int queryKth(T k) {
        int x = 0;
        for (int i = 1 << std::__lg(n); i; i >>= 1) {
            if (x + i <= n && k >= tr[x + i]) {
                x += i;
                k -= tr[x];
            }
        }
        return x;
    }
};
int n;
int a[N];
int lst[N],pre[N];
LL f[N];
void solve(){
	cin>>n;
	rep(i,1,n) cin>>a[i];
	rep(i,1,n) pre[a[i]]=i;
	Fenwick<LL> tr1(n);
	rep(i,1,n){
		pre[i]=lst[a[i]];
		lst[a[i]]=i;
	}
	rep(i,1,n){
		if(!pre[i]){
			f[i]=1; // 作为开头
			f[i]+=tr1.sum(i-1);
			f[i]%=MOD;
		}
		else{
			f[i]+=tr1.Sum(pre[i],i-1);
			f[i]%=MOD;
			tr1.Add(pre[i],-f[pre[i]]);
		}
		tr1.Add(i,f[i]);
	}
	cout<<tr1.sum(n);
}
```
::::

---

### 题解 6：ARC125D

- 作者：Rolling_star（UID 510649）
- 发布时间：2023-07-24 17:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6bsh4c51

定义 dp 状态 $f_{i}$ 为以 $i$ 为结尾的独特序列个数，考虑转移。

设 $lst_i$ 为上一次出现数 $i$ 的地方，则 $a_i$ 的转移不能到 $lst_{a_i}$ 及之前，因为这样的话就会有并不独特的序列更新，而且在 $a_i$ 更新之后，$lst_{a_i}$ 不再产生贡献，因为只需要最后一个用来转移即可，所以转移方程如下：

$$f_i=\sum_{j=lst_{a_i}+1}^{a_i-1}f_j$$

因为要消去影响，所以每次转移之后 $f_{lst_{a_i}}=0$。

如果直接转移的话复杂度是 $O(n^2)$ 的，然后发现转移方程可以用树状数组维护，时间复杂度减为 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define N 200005
#define int long long
using namespace std;

const int p=998244353;
int n,a[N],f[N],lst[N],ans;
struct FenwickTree{
    int c[N];
    int lowbit(int x){return x&(-x);}
    void update(int x,int val){if(!x) return; for(int i=x;i<=n;i+=lowbit(i)) c[i]=(c[i]+val+p)%p;}
    int query(int x){int ans=0;for(int i=x;i;i-=lowbit(i)) ans=(ans+c[i])%p;return ans;}
}T;

signed main(){
    cin>>n;
    for(int i=1;i<=n;i++) scanf("%lld",a+i);
    for(int i=1;i<=n;i++){
        if(!lst[a[i]]) f[i]=1;
        f[i]=(f[i]+(T.query(i-1)-T.query(max(0ll,lst[a[i]]-1))+p)%p)%p;
        T.update(i,f[i]);T.update(lst[a[i]],-f[lst[a[i]]]);lst[a[i]]=i;
    }
    for(int i=1;i<=n;i++)
        ans=(ans+f[lst[i]])%p;
    cout<<ans;
}
```

---

### 题解 7：[ARC125D] Unique Subsequence

- 作者：int_R（UID 469312）
- 发布时间：2023-07-24 14:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mo6arq71

场切模拟赛 T2。

找出 $A$ 中取出方案唯一的非空子序列 $s$ 的数量。

考虑 DP，根据某巨佬口中“很典的方式”定义状态 $f_i$ 表示以第 $i$ 个数结尾的满足条件的非空子序列的个数。同时定义 $pre_i$ 为 $\max\limits_{j\in [1,i-1],a_j = a_i} j$，即在 $i$ 之前最后一个相同的数的下标，若没有则记为 $0$。

对于一个 $i$，$pre_i>0$，那么 $f_i$ 就只能在 $[pre_i,i-1]$ 中转移，因为从 $[1,pre-1]$ 中转移的从 $f_{pre_i}$ 也可以转移，所以代表取出方案并不唯一。

同理对于一组 $i,j$，$j>i,pre_i>0$，$f_j$ 不能从 $f_{pre_i}$ 转移，因为从 $f_{pre_i}$ 转移过来的也能从 $f_i$ 转移，所以也代表取出方案不唯一。

所以对于一个 $i$，可以从 $\forall j\in[pre_i,i-1],j\ne pre_k(k\in[1,i-1])$ 中转移过来，可以列出状态转移方程。

$
f_i=\begin{cases}
\sum\limits_{j=pre_i}^{i-1} f_j\times [j\ne pre_k(k\in[1,i-1])] & (pre_i>0)\\
\sum\limits_{i=1}^{i-1} f_i\times [j\ne pre_k(k\in[1,i-1])]+1 & (pre_i=0)
\end{cases}
$

考虑对区间求和进行优化，发现前缀和并不可行，所以我们使用树状数组，每次转移完后将 $t_i$ 设为 $f_i$，$t_{pre_i}$ 设为 $0$。查询 $\sum\limits_{j=pre_i}^{i-1} t_j $ 即可。

$
f_i=\begin{cases}
t(i-1,i)-t(pre_i-1,i) & (pre_i>0)\\
t(i-1,i)+1 & (pre_i=0)
\end{cases}
$

$
t(x,y)=\sum\limits_{i=1}^{x-1} f_i\times [i\ne pre_j(j\in[1,y-1])]
$

最后答案即 $t(n,n)$，也就是所有数字最后一个的 $f$ 值的和。

```cpp
#include<stdio.h>
#include<iostream>
#include<algorithm>
using namespace std;
const int MAXN=2e5+10,MOD=998244353;
int n,a[MAXN],pre[MAXN],lst[MAXN];
long long f[MAXN],t[MAXN];
inline int lowbit(int x){return x&(-x);}
inline void change(int x,long long a)
{
	while(x<=n) t[x]+=a,t[x]%=MOD,x+=lowbit(x);
	return ;
}
inline long long query(int x)
{
	long long ans=0;
	while(x) ans+=t[x],ans%=MOD,x-=lowbit(x);
	return ans;
}
int main()
{
	cin.tie(0),cout.tie(0);
	ios::sync_with_stdio(0);
	cin>>n;
	for(register int i=1;i<=n;++i) cin>>a[i],pre[i]=lst[a[i]],lst[a[i]]=i;//记录 pre[i]
	for(register int i=1;i<=n;++i)
	{
		if(pre[i])
		{
			f[i]=(query(i-1)-query(pre[i]-1))%MOD;
			change(pre[i],-f[pre[i]]);//这里要转移完成后再更新
		}
		else f[i]=(query(i-1)+1)%MOD;
		change(i,f[i]);//将 i 号节点更新
	}
	cout<<(query(n)+MOD)%MOD<<'\n';return 0; 
}
```

---

### 题解 8：题解：AT_arc125_d [ARC125D] Unique Subsequence

- 作者：Imerance1018（UID 1016560）
- 发布时间：2026-12-20 23:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9x1t4sve

怎么还有 migrate。

假如长为 $k$ 的子序列中相邻两个字符分别是 $s_i$ 和 $s_j$，则这个子序列不唯一当且仅当存在 $x \in (i,j)$ 使得 $s_x=s_i$，当然 $i$ 和 $j$ 可以等于 $0$ 或者 $n+1$。

考虑倒着 DP，令 $f_i$ 表示以 $i$ 开头，在后缀 $[i,n]$ 中唯一的子序列个数。则最终答案即为所有字符第一次出现为止的 $f$ 之和。同时令 $r$ 表示 $s_i$ 上一次出现位置，则子序列的下一个字符必须在 $(i,r)$ 之间且是第一次出现，即 $f_i$ 从一段区间转移过来，使用 BIT 即可做到 $O(n \log n)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
#define rep(i,a,b) for(int i=(a);i<=(int)(b);i++)
#define per(i,a,b) for(int i=(a);i>=(int)(b);i--)
#define lb(x) ((x) & -(x))
using namespace std;
const int N=2e5+10,mod=998244353;
void add(int &x,int y){x+=y; if(x>=mod) x-=mod;}
int n,a[N],f[N];
int lst[N];
struct BIT
{
    int val[N];
    void upd(int x,int v){for(;x<=n;x+=lb(x)) add(val[x],v);}
    int get(int x){int res=0; for(;x;x-=lb(x)) add(res,val[x]); return res;}
}tr;
int main()
{
    ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    cin>>n;
    rep(i,1,n) cin>>a[i];
    per(i,n,1)
    {
        if(lst[a[i]]) f[i]=tr.get(lst[a[i]]),tr.upd(lst[a[i]],mod-f[lst[a[i]]]);
        else f[i]=tr.get(n),add(f[i],1);
        tr.upd(i,f[i]),lst[a[i]]=i;
    }
    int ans=0;
    rep(i,1,n) if(lst[a[i]]==i) add(ans,f[i]);
    cout<<ans<<"\n";
    return 0;
}
``````
::::::

---

### 题解 9：题解：AT_arc125_d [ARC125D] Unique Subsequence

- 作者：RpUtl（UID 731650）
- 发布时间：2026-10-01 10:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zp0aagxh

仅出现一次的子序列？这也太难处理了吧。

考虑一个并非只会出现的子序列满足什么条件，设这个子序列为 $A_{p_1},A_{p_2},A_{p_3},\dots A_{p_k}$，规定 $p_0=0,p_k=n+1$。

如果一个子序列出现次数不止一次，一定存在至少**两个** $i\in[1,k]$，使得存在 $j\in(p_{i-1},p_{i+1})$ 满足 $A_j=A_{p_i}$，这样就可以将 $p_i\gets j$ 使得这个子序列出现了多次。

有了这个条件就比较好转移了，套路的，令 $f_i$ 表示考虑了 $1\sim i$，以 $i$ 结尾的，取出方法唯一的子序列个数。

如果 $i$ 前面不存在和 $a_i$ 相同的数，就令 $f_i\gets 1$。

如果 $i$ 后面不存在和 $a_i$ 相同的数，就令 $ans\gets ans + f_i$。

如果不存在 $k\in(j,i)$ 使得 $f_k=f_j$ 或者 $f_k=f_i$，则令 $f_i\gets f_i+f_j$。

注意到暴力的转移是 $O(n^2)$ 的，考虑毛毛虫火箭直接起飞。

令 $t_i$ 表示 $i$ 后面 $a_i$ 下一次出现的位置，不难发现如果当前的 $i>t_j$，则 $f_j$ 不会再用于转移。因此如果我们现在转移到了 $f_i$，在数据结构中维护所有 $f_j\ge i$ 的 $f_j$。这个是容易的。

上面其实用来满足了 $f_k\ne f_j$ 的条件，对于 $f_k\ne f_i$，同理维护出 $r_i$ 表示 $i$ 前面 $a_i$ 最后一次出现的位置。直接查询还在数据结构中的，下标在 $[r_i,i]$ 的和即可。

使用树状数组，需要单点修改区间查询，时间复杂度为 $O(n\log n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod = 998244353;
const int N = 2e5 + 10;
int n, a[N], f[N], ans, t[N];
int c[N], pre[N], nxt[N];
vector<int> pos[N];
void clear() {
	for (int i = 1; i <= n; i++) t[i] = 0;
	return;
}
void add(int x, int y) {
	for (; x <= n; x += (x & -x)) c[x] = (c[x] + y) % mod;
	return;
}
int ask(int x, int y = 0) {
	for (; x > 0; x -= (x & -x)) y = (y + c[x]) % mod;
	return y;
}
int main() {
	cin >> n; 
	for (int i = 1; i <= n; i++) cin >> a[i];
	for (int i = 1; i <= n; i++) pre[i] = t[a[i]], t[a[i]] = i;
	for (int i = 1; i <= n; i++) t[i] = 0;
	for (int i = n; i >= 1; i--) nxt[i] = t[a[i]], t[a[i]] = i;
	for (int i = 1; i <= n; i++) if (nxt[i]) pos[nxt[i]].push_back(i); 
	for (int i = 1; i <= n; i++) {
		if (!pre[i]) f[i] = 1;
		f[i] = (f[i] + ask(n) - ask(pre[i] - 1));
		f[i] = (f[i] % mod + mod) % mod; add(i, f[i]);
		for (auto id : pos[i]) add(id, -f[id]);
		if (!nxt[i]) ans = (ans + f[i]) % mod;
	}
	cout << ans << '\n';
	return 0;
}
```

如有错误请指出。

---

### 题解 10：题解：AT_arc125_d [ARC125D] Unique Subsequence

- 作者：lovely_qiqi（UID 724951）
- 发布时间：2025-11-06 18:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vd4ed8gv

## 思路

比较 trick 的 DP。

直接设 $dp_i$ 表示以 $i$ 为结尾的方案数，$lst_i$ 表示上一个 $i$ 出现的位置。考虑什么时候会算重。发现和前面最近的一个数有关。我们发现对于 $[1,i-1]$ 的子序列，加上 $a_i$ 和 $a_{lst_i}$ 显然是等效的。
于是它们肯定无法算进贡献里面。

所以方程就是：

$$dp_i=\sum_{j=lst_i}^{i-1} dp_j$$

初值就是第一次出现的时候设为：

$$1+\sum_{j=1}^{j-1} dp_j$$

答案显然是所有 dp 值的和。注意你不应该重复算相同值的 dp 值。
## 代码

一个坑点是树状数组的写法，注意下标是 $0$。

```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
int n,mod=998244353,tr[200010],a[200010],dp[200010],lst[200010];
int lowbit(int x){
	return x&(-x);
} 
void change(int x,int d){
	x++;
	for(int i=x;i<=1+n;i+=lowbit(i)){
		tr[i]=(tr[i]+d)%mod;
	}
}
int query(int x){
	x++;
	int tot=0;
	for(int i=x;i;i-=lowbit(i)) tot=(tot+tr[i])%mod;
	return tot;
}
signed main(){
	#define bnu cin
	#define hzy cout
	#define nkoj .tie(0)
	bnu nkoj;
	hzy nkoj;
	ios::sync_with_stdio(false);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		if(lst[a[i]]==0) dp[i]=(1+query(i-1))%mod;
		else dp[i]=(query(i-1)-query(max(lst[a[i]]-1,0ll))+mod)%mod;
		change(i,dp[i]);
		change(lst[a[i]],-dp[lst[a[i]]]);
		dp[lst[a[i]]]=0;
		lst[a[i]]=i;
	} 
	cout<<(query(n)+mod)%mod;
	return 0;
}
```

---

### 题解 11：题解：AT_arc125_d [ARC125D] Unique Subsequence

- 作者：one_last_kiss（UID 675125）
- 发布时间：2025-11-06 18:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ob8z0sar

**[[ARC125D] Unique Subsequence](https://www.luogu.com.cn/problem/AT_arc125_d)**

看到题很明显是一个 dp，根据数据范围设出状态 $dp_i$ 为以 $i$ 结尾的只出现一次序列数。

我们需要考虑怎么处理子序列重复的问题，对于数组中两个值相同的 $a_i$ 与 $a_j$（默认 $i<j$）,那么对于 $i$ 以前的子序列就会分别与 $a_i$ 和 $a_j$ 拼接出现两次。

所以我们预处理 $lst_i$ 为 $a_i$ 上一次出现的位置。

 * $1$ 到 $lst_{i}-1$ 会出现两次，对当前没有贡献。

 * $lst_{i}$ 到 $i-1$ 均可以转移过来，故转移方程为 $dp_i = \sum_{j = lst_{i}}^{i-1} {dp_j}$。

注意边界处理，当 $a_i$ 是第一次出现时，$dp_i$ 需要加一。

---

### 题解 12：【做题记录】[ARC125D] Unique Subsequence

- 作者：NKL丶（UID 112661）
- 发布时间：2022-10-30 11:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rjop0las

## Description

给出一个长度为 $N$ 的序列 $A$，求只出现过一次的子序列的数量，结果对质数取模。（$1 \leq N \leq 2 \times 10^5$，$1 \leq A_i \leq N$）

## Solution

我们通过观察可知，对于第 $x$ 位而言，合法的以它为结尾的子序列都可以从先前某些合法序列推出。

所以考虑DP，设 $f_x$ 表示到了第 $x$ 位时以 $A_x$ 结尾的子序列的数量。

通过分析性质，可以发现对于第 $i$ 位而言，若在它之前 $A_i$ 已经重复出现过，不妨令其位置为 $lst$，那么之前以 $A_{lst}$ 结尾的所有子序列均不合法。

因此可以得出转移方程： $f_x = \sum\limits^{x-1}_{i=lst}f_i$，因此记录下所有数最近一次出现的位置，使用树状数组维护 $f$ 的区间和，同时单点修改清除 $f_{lst}$ 的数据即可。

## [Code](https://www.luogu.com.cn/paste/bi6jzyut)

---

### 题解 13：AT_arc125_d [ARC125D] Unique Subsequence 题解

- 作者：5k_sync_closer（UID 388651）
- 发布时间：2023-07-24 21:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nmzyol2b

设 $f_i$ 表示 $[1,i]$ 中以 $a_i$ 结尾的唯一子序列个数，则有 $f_i=\sum\limits_{j\in[p_{a_i},i),j=p_{a_j}}f_j$，其中 $p_j$ 表示 $[1,i]$ 中 $j$ 的最后一次出现位置。

维护 $c_i=\begin{cases}f_i&i=p_{a_i}\\0&i\ne p_{a_i}\end{cases}$，则 $f_i=\sum\limits_{j=p_{a_i}}^{i-1}c_j$。

发现每次转移需要查询 $c_i$ 区间和，然后单点更新 $c_i$，BIT 维护 $c_i$ 即可。

```cpp
#include <cstdio>
#define M 998244353
#define int long long
int n, q, a[200050], p[200050], f[200050], c[200050];
void C(int x, int k)
{
    for (++x; x <= n + 1; x += x & -x)
        c[x] = (c[x] + k) % M;
}
int Q(int x)
{
    int q = 0;
    for (++x; x; x &= x - 1)
        q = (q + c[x]) % M;
    return q;
}
signed main()
{
    scanf("%lld", &n);
    for (int i = 1; i <= n; ++i)
        scanf("%lld", a + i);
    C(0, f[0] = 1);
    for (int i = 1; i <= n; ++i)
    {
        f[i] = (Q(i) + M - Q(p[a[i]] - 1)) % M;
        if (p[a[i]])
            C(p[a[i]], M - f[p[a[i]]]);
        C(p[a[i]] = i, f[i]);
    }
    for (int i = 1; i <= n; ++i)
        if (i == p[a[i]])
            q = (q + f[i]) % M;
    printf("%lld", q);
    return 0;
}
```

---

