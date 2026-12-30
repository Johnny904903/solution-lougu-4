# AT_arc229_f [ARC229F] Angst for All Pairs 2

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc229_f

## 题目描述

给定一个正整数 $N$，以及一个长度为 $N$ 的正整数序列 $C=(C_1,C_2,\ldots,C_N)$。

你想准备任意数量的卡片，每张卡片的正面和反面上都可以写上 $1$ 到 $N$ 之间的一个整数（可以重复），要求满足以下条件：

- 对于任意 $1$ 到 $N$ 之间的两个不同的整数 $x$ 和 $y$，都至少存在一张卡片满足：
    - 恰好只有 $x$ 或 $y$ 中的一个数在该卡片的某一面上出现。

允许在同一张卡片的两面都写上同一个整数。

在正面写$a$，反面写$b$的卡片的花费为 $C_a+C_b$。

请你计算满足条件的最小总代价是多少。

共有 $T$ 组测试数据，请为每组测试数据输出答案。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组测试数据格式如下：

> $N\ C_1\ C_2\ \ldots\ C_N$

## 输出格式

按顺序为每组测试数据输出答案，每个答案占一行。

## 样例

### 样例输入 #1

```text
3
3
3 2 5
4
5 6 7 8
7
12 42 21 10 29 33 18
```

### 样例输出 #1

```text
9
23
145
```

## 提示

### 样例解释 1

考虑第一个测试用例。

可以制作一张卡片，正面写 $1$，反面写 $2$；再制作一张卡片，正、反两面都写 $2$，这样可以满足题目条件。

总花费为 $3+2+2+2=9$。无法以更小的总代价满足条件，因此第一行输出 $9$。

### 数据范围

- $1 \le T \le 10^5$
- $2 \le N \le 2\times 10^5$
- $1 \le C_i \le 10^9$
- 所有测试用例中 $N$ 之和不超过 $2\times 10^5$
- 输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_arc229_f [ARC229F] Angst for All Pairs 2

- 作者：ShanLing（UID 566353）
- 发布时间：2026-09-07 11:19
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/edqk40nq

[更差的阅读体验](https://www.cnblogs.com/shanliing/p/22860756)

题目链接：[洛谷](https://www.luogu.com.cn/problem/AT_arc229_f) [AtCoder](https://atcoder.jp/contests/arc229/tasks/arc229_f)

---

感谢这一题让我在被 D 的博弈论创死后依旧上分。

## 思路

设 $A$ 为升序排序后的 $C$。

首先注意到允许最多一个点不在任何卡片上，那我们贪心地抛弃 $A_N$，并让 $N\gets N-1$（下文中的 $N$ 指的都是操作后的）。再特判掉 $N=1$ 和 $N=2$ 的情况，其答案分别为 $2A_1$ 和 $3A_1+A_2$。

剩下的情况就相当于是让点连成一个无向图，每个点都必须连边，且不存在两个点只与对方连了一条边。因为环没有意义且会增加花费，则这个无向图实际上是一个森林。考虑其中的每棵树，花费为 $\sum_i deg_iA_i$（$deg_i$ 表示 $i$ 的度数），那在这棵树是菊花且最小值点是它的中心时花费最小。

再考虑整个森林的情况，假设这个森林有 $i$ 个连通块，那肯定选 $A_1$ 到 $A_i$ 作为每个菊花的中心；为保证合法先给每个中心分配两个叶子，剩下的点直接贪心地分给 $A_1$ 即可。这样，就可以算出有 $i$ 个连通块时的最小花费为：

$$((N-i)-2i)A_1+2\sum_{j=1}^iA_j+\sum_{j=i+1}^NA_j$$

预处理 $A$ 的前缀和就可以 $O(1)$ 计算。对每个 $i$ 算出最小花费，最小值就是答案。

一组询问的时间复杂度为 $N\log N$，瓶颈在排序。

## 代码
```
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;

int n,a[N];

void solve()
{
    scanf("%lld",&n);
    for(int i=1;i<=n;i++)
        scanf("%lld",&a[i]);
    sort(a+1,a+1+n);
    n--;
    if(n==1)
    {
        printf("%lld\n",a[1]*2);
        return;
    }
    else if(n==2)
    {
        printf("%lld\n",a[1]*3+a[2]);
        return;
    }
    for(int i=1;i<=n;i++)
        a[i]+=a[i-1];
    int ans=1e18;
    for(int i=1;i*3<=n;i++)
        ans=min(ans,a[n]-a[i]+a[i]*2+a[1]*(n-i*3));
    printf("%lld\n",ans);
}

signed main()
{
    int T;
    scanf("%lld",&T);
    while(T--)
        solve();
    return 0;
}

```

---

### 题解 2：题解：AT_arc229_f [ARC229F] Angst for All Pairs 2

- 作者：Zjh6666（UID 740966）
- 发布时间：2026-10-23 09:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4800mkdp

首先可以考虑转化题意，原题等价于构造出来一个图，满足对于任意两个点，至少有一条只连一个的边。

任意发现，有几种常见的构造方式：

- 三个点组成一组，随便连两条边。

- 连一个菊花图

将每个点按照权值升序排序，贪心可以发现越靠前的度数肯定应该更大。

容易发现，不管对于哪种情况，都一定会有很多点的度数为 $1$。

考虑直接枚举 $1$ 的个数，可以发现，能构造出来等价于：

- 度数总和为偶数（一条边贡献 $2$ 度数）

- 不为 $1$ 的点的度数之和 $\ge1$ 的个数

那么就可以直接做了，$O(n)$ 枚举 $1$ 的个数，然后将不为 $1$ 的位置都先设为 $2$，如果不满足上面的性质了，就增加第一个点的度数即可。

---

### 题解 3：题解：AT_arc229_f [ARC229F] Angst for All Pairs 2

- 作者：lichengxi1111（UID 934977）
- 发布时间：2026-09-09 21:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/za54xfep

交了 5 发才过，挺好玩的一道构造题。

## 形式化题意

就是给你 $n$ 个数 $a_1, a_2, \dots, a_n$，然后我们要构造若干个数对 $(x, y)$，使得任取一个数对 $(u, v)$ 且 $u\not=v$，存在一个数对只包含 $u$ 或只包含 $v$。若选取了一个数 $i$，则要花费 $a_i$ 的代价。问满足要求的最小代价。

## Solution 

首先大家如果对题意有问题的话，可以给出题面中的几个样例的构造和常见错误。

::::info[#1]

#### #1 input 

```text
3
a : 3 2 5
id: 1 2 3
```

#### #1 构造

```text
(2, 2)
(2, 1)
```

#### #1 常见错误

```text
(2, 1)
```

这个为什么不满足要求呢？因为如果我取 $(1, 2)$ 这个数对，发现这个数对包含两个数，而非一个数，矛盾。

::::

::::info[#2]

#### #2 input

```text
4
a : 5 6 7 8
id: 1 2 3 4
```

#### #2 构造

```text
(1, 2)
(1, 3)
```

#### #2 常见错误

```text
(1, 1)
(2, 3)
````

为什么错了呢？是因为当我取 $(2, 3)$ 这个数对时，所有构造出的数对只包含 0 个或 2 个，所以不可行。

::::

::::info[#3]

#### #3 input

```text
7
a : 12 42 21 10 29 33 18
id:  1  2  3  4  5  6  7
```

#### #3 构造

```text
(4, 2)
(4, 3)
(1, 5)
(1, 6)
```

#### #3 常见错误

```text
(4, 1)
(4, 2)
(4, 3)
(4, 5)
(4, 6)
```

明显不优。

```text
(1, 2)
(2, 3)
(3, 4)
(4, 5)
(5, 6)
(6, 1)
```

明显不优。

::::

其实拿到这道题，大家就知道，这道题肯定要排序一遍，然后尽量选取最小的。接下来的下标默认按从小到大排序过的下标。

### 性质 1 : $a_n$ 必定无用

显然。因为只要保证前 $n-1$ 个数都存在，$n$ 这个数就必定无用。所以下文默认将 $n$ 自减 $1$，即不考虑最后一个数。

### 性质 2

考虑可行的最优解长成什么样子。可以发现下面的构造必定合法：

```text
(1, 2)
(1, 3)
...
(1, n)
```

### 性质 3

观察最后一个样例，发现并不满足性质 2 给出的构造。

其实我们在性质 2 给出的构造的基础上，可以考虑将一些 1 换成更大的数来减少我们的总对数。

比如最优解可能长成这样：

![](https://cdn.luogu.com.cn/upload/image_hosting/hluhsttb.png)

也就是我们可能会用很多个 1，然后再用若干个两个的数，最后剩下的数都用一个。

读者可以自己思考这种构造为什么可行。

所以这样我们就可以枚举从那个点往后全部都只用 1 个。然后用前缀和维护答案就行。

### 性质 4

可是我们有可能出现这种情况（包括样例 1）。

![](https://cdn.luogu.com.cn/upload/image_hosting/ay3wax2h.png)

也就是前面用两遍的数多余后面用一边的数。

不过这种情况我们把多余的调整一下位置即可。

![](https://cdn.luogu.com.cn/upload/image_hosting/4lsoq2gw.png)

注意那个红色的 1 是多出来的。我们可以通过奇偶性判断来知道会不会多一个 1。

这个显然也是可以枚举加前缀和的。

综上所述，这道题我们就用一个排序 + 前缀和做完了。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const int N = 2e5 + 5;
int T, n, a[N];
ll s[N];

void solve () {
	cin >> n;
	for (int i = 1; i <= n; ++i) cin >> a[i];
	sort(a + 1, a + n + 1);
	--n;
	for (int i = 1; i <= n; ++i) s[i] = s[i - 1] + a[i];
	ll ans = 1e18;
	if (n == 2) {
		cout << 3ll * a[1] + a[2] << '\n';
		return ;
	}
	for (int i = 1; i <= n; ++i) {
		if (i * 3 < n) {
			ll tmp = (n + 2 - 3 * i) * 1ll * a[1];
			tmp += 2 * (s[i] - s[1]);
			tmp += s[n] - s[i];
			ans = min(ans, tmp);
		} else {
			int op = (n - i) & 1;
			ll tmp = 2ll * s[i] + s[n] - s[i];
			tmp += op * a[1];
			ans = min(ans, tmp);
		}
	}
	cout << ans << '\n';
}

int main () {
	cin >> T;
	while (T--) solve();
	return 0;
}
```

## The End.

---

### 题解 4：题解：AT_arc229_f [ARC229F] Angst for All Pairs 2

- 作者：NyaingCBC（UID 581015）
- 发布时间：2026-09-08 10:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c7pmsa7j

## 思路分析

显然考虑转化成图论描述：有 $n$ 个点，你可以连一些边，使得我任意选两个点，这两个点都至少有一个点连了一条边，且这条边不能是连接两个点的。

特判 $n\le 3$ 的情况，我们钦定 $n>3$，那么显然一种非常优秀的图形是菊花，其中最中间的点是整个花当中代价最小的那个点，注意 $n\le3$ 的时候会出现自环而不必出现菊花。

但是，直接对前 $n-1$ 小的数字建立菊花不一定优秀。观察样例可以发现，有时候我会拆出来多个菊花。

对比一个菊花和两个菊花，我们不难发现区别在于另一个菊花产生了非常多次贡献，但是总的边数可以减少一：少了连接两个菊花的中间点的边。

于是我们直接枚举到底有几朵菊花即可。显然中间节点只会是代价最小的那些点。注意到一个菊花必须至少有两个花瓣才满足要求，因此我们限制菊花数量不超过 $\frac{n-1}{3}$ 即可。

此题可解，时间复杂度 $O(n\log n)$，瓶颈在于排序，参考代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int t,n,a[200005],s[200005],ans,tmp;
signed main(){
	ios::sync_with_stdio(0);
	for(cin>>t;t;t--){
		cin>>n; s[n]=0; ans=1e18;
		for(int i=1;i<=n;++i) cin>>a[i];
		sort(a+1,a+n+1);
		if(n==2) cout<<2*a[1]<<endl;
		else if(n==3) cout<<3*a[1]+a[2]<<endl;
		else{
			n--;
			for(int i=n;i>=1;i--)
				s[i]=s[i+1]+a[i];
			for(int i=1;i<=n/3;++i){
				tmp=s[i+1];
				tmp+=(s[2]-s[i+1])*2;
				tmp+=(n-i-(i-1)*2)*a[1];
				ans=min(ans,tmp);
			}
			cout<<ans<<endl;
		}
	}
}
```

---

### 题解 5：题解：AT_arc229_f [ARC229F] Angst for All Pairs 2

- 作者：Shellchen（UID 935896）
- 发布时间：2026-09-07 22:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k8ut4ino

这是什么猎奇题目。。。

难度全在解释样例上好吗。。。
:::info[Hint：样例解释]
第二组数据：$(1,2),(1,3)$。

第三组数据：$(1,3),(1,5),(4,6),(4,7)$。
:::
假设所有代价升序。

把写一张卡片 $(x,y)$ 看作在一个 $N$ 个点的图上连一条边 $(x,y)$。于是容易发现题目的要求相当于：

- 至多存在一个孤点。
- 不存在一个极大连通子图为两个点和一条边。

这个孤点显然是 $N$。

又容易发现，极大连通子图一定是树，否则显然不优。而树的最优情况是以最小权值的点为中心的菊花。

于是我们先构造出以 $1$ 为中心的菊花，然后再分出别的菊花。

假设你把原本连到 $1$ 的三个点 $a,b,c\ (a<b<c)$ 单独构成一个菊花，那么多出来了 $(a,b),(a,c)$ 两条边，少了 $(1,a),(1,b),(1,c)$。代价之差是 $C_a-3C_1$，所以 $a$ 的代价小于 $1$ 的代价的三倍的时候就可以分出去，和 $b,c$ 无关。

于是拿一个指针往后扫，如果下一个点的代价超过 $3C_1$ 或者点数的三倍超过 $N-1$（别忘了 $N$ 是孤点）就停止扫描，指针前面的就是菊花的中心。除了 $1$ 之外的中心连到 $2$ 个点，非中心连到 $1$ 个点，$1$ 连到的点数额外维护即可。

复杂度瓶颈在于排序的 $O(N \log N)$。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ui unsigned int
#define i128 __int128_t
#define u128 __uint128_t
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#ifdef int
#define inf 1e18
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#else
#define ll long long
#define inf 1e9
#define infl 1e18
#define popc(x) __builtin_popcount(x)
#define ctz(x) __builtin_ctz(x)
#define clz(x) __builtin_clz(x)
#define popcl(x) __builtin_popcountll(x)
#define ctzl(x) __builtin_ctzll(x)
#define clzl(x) __builtin_clzll(x)
#define pll pair<ll,ll>
#endif
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define sin(x) sinl(x)
#define cos(x) cosl(x)
#define tan(x) tanl(x)
#define push emplace
#define pb emplace_back
#define pf emplace_front
const int N=5e5+10,mod=998244353;
int a[N];
void solve()
{
	int n;
	cin>>n; 
	for(int i=1;i<=n;i++) cin>>a[i];
	sort(a+1,a+n+1);
	if(n==2)
	{
		cout<<a[1]*2<<'\n';
		return;
	}
	if(n==3)
	{
		cout<<a[1]*3+a[2]<<'\n';
		return;
	}
	n--;
	int p=1;
	while(a[p+1]<a[1]*3&&(p+1)*3<=n) p++;
	int s=0;
	for(int i=2;i<=p;i++) s+=a[i]*2;
	int t=n-p-(p-1)*2;
	s+=a[1]*t;
	for(int i=p+1;i<=n;i++) s+=a[i];
	cout<<s<<'\n';
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
}
```
:::

---

### 题解 6：题解：AT_arc229_f [ARC229F] Angst for All Pairs 2

- 作者：hyc42（UID 969322）
- 发布时间：2026-09-07 23:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kd49ha7z

## 前置

[Lg 传送门](/problem/AT_arc229_f)

[At 传送门](https://atcoder.jp/contests/arc229/tasks/arc229_f)

[AC 记录](https://atcoder.jp/contests/arc229/submissions/78981672)

## 题意

我们有 $n$ 个不同的数，每张上面写了两个数（可以相同）。要求对于任意两个不同的数 $x,y$，至少存在一张卡片，使得这张卡片上恰好只包含其中一个（即卡片包含 $x$ 或包含 $y$，不能同时包含两者）。一张卡片上写 $a,b$ 的成本就是 $C_a+C_b$，求最小总成本。

## 思路

对于每张卡片，它可以看做一个集合。要求任意两个不同数字都能被某张卡片“区分”，即存在一个集合只包含其中一个数字。

假设一共做了 $m$ 张卡片，数字 $i$ 在 $k_i$ 张卡片上，则总成本为 $\sum_{i=1}^nk_i\times C_i$。又因为每张卡片写 $2$ 个数字，所以 $\sum_{i=1}^nk_i=2m$。

为了让总成本最小，应该让成本小的数字尽可能多地出现在卡片上，这可以用贪心来计算了。

我们先将成本从小到大排序。

因为每个数字至少要出现一次，所以基础成本就是 $\sum_{i=0}^{n-1}a_i$。因为总共有 $2m$ 次出现的机会，基础分配用了 $n$ 次（或 $n-1$ 次），剩下的 $2m-n$ 次（或 $2m-n+1$ 次）作为额外出现的次数。额外出现的次数应该给成本最小的数字。

最后的答案就是最小总成本了。

::::success[Code]
```cpp
cin>>T;
while(T--){
  cin>>n;
  vector<ll>a(n);
  for(auto& x:a) cin>>x;
  sort(a.begin(),a.end());
  if(n==2){
    cout<<2ll*a[0]<<'\n';
    continue;
  }
  if(n==3){
    cout<<3ll*a[0]+a[1]<<'\n';
    continue;
  }
  ll s=0;
  for(int i=0;i<n-1;i++) s+=a[i];
  int lim=(n-1)/3,k=1;
  while(k<lim&&a[k]<3ll*a[0]) k++;
  ll p=0;
  for(int i=0;i<k;i++) p+=a[i];
  cout<<s+p+1ll*(n-1-3*k)*a[0]<<'\n';
}
```
::::

---

### 题解 7：题解：AT_arc229_f [ARC229F] Angst for All Pairs 2

- 作者：ty_mxzhn（UID 768195）
- 发布时间：2026-09-07 17:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q2ya58od

[题目链接](https://www.luogu.com.cn/problem/AT_arc229_f)。

演绎推理。

显然我们可以把一张卡片看成一条边。注意可以有自环。

那么条件相当于：对于任意 $x<y$，都存在一条 $\neq(x,y)$ 的边的端点是 $x$ 或 $y$。

两个条件：

+ 任意一条图上的边，它的端点度数至少有一个 $>1$。
+ 图上存在至多一个点度数 $=0$。大小为 $1$ 的连通块至多有一个。

第一：对于一个 $\ge 3$ 的连通块，最优的连接方式是菊花。

最优的连接方式是树。证明：连通后若还有非法边，不成连通块。不考虑非法边。自环对连通性无影响，丢掉之后只保留连通块内的树。

最优的连接方式是菊花。证明：树的度数之和是 $2n-2$，度数至少为 $1$。最优是把度数给最小值。此时刚好构成树且满足条件。

第二：至多存在一个大小 $>3$ 的连通块。

证明：若存在两个，把一个里超过的点匀到另一个即可。

第三，假设存在这个大连通块，则不存在大小等于 $2$ 的连通块。

证明：若大连通块的根更大，则显然可以匀过去。若大连通块的根更小，则大小为 $2$ 的连通块可以匀过来。

另外，若存在大小为 $1$ 自环，则匀到大连通块即可。

若不存在大小为 $1$ 连通块，则把大连通块的某个扔掉即可。

所以这种情况连通块大小是 $>3,n\times 3,1$。

第四，假设不存在这个大连通块，则大小为 $2$ 的连通块至多有一个。大小为 $1$ 的自环同理。

证明：若有两个，连起来。

所以这种情况连通块大小是 $n\times 3,(2),(1),(1')$。其中 $1$ 代表孤立点，$1'$ 代表自环。

分讨后三项。

第五：若后三项有至少一个，则一定有 $1$。

证明：显然。

若后三项有一个就是 $1$。

若后三项有两个就是 $1',1$。

若后三项有三个就是 $2,1$。

若后三项有四个，$2$ 和 $1'$ 可以连起来，所以后三项至多三个，枚举一下即可。

[提交记录](https://atcoder.jp/contests/arc229/submissions/79058493)。

---

### 题解 8：题解：AT_arc229_f [ARC229F] Angst for All Pairs 2

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-09-23 16:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ql7idyja

给一个不用图论的解法，当然也也没有严谨的正确性证明，但是我感觉很显然。\
首先将 $c$ 排序，然后考虑可区分问题（$1$  表示存在）。
|   | 牌 $1$  | 牌 $2$  | 
|:-:|:-:|:-:|
| $1$  | $1$  | $1$  | 
| $2$  | $1$  |   |   | 
| $3$ |   | $1$  |   |

发现上述每张牌都不一样，说明是一个合法构造。\
考虑贪心，发现除了 $n$ 不出现，其他必须出现至少一次。\
考虑第一次放，肯定是如上图所示，这样做最优，那么考虑接下来怎么放，有两个选择，一个是 $(1,x)$ 出现，还有一种情况它能比 $(1,x)$ 填的更快，那就是 $(x,y)(y,z)$，这样填。\
手玩一下发现似乎是正确的，不能更优了。\
那么没枚举上述 $y$  的个数为 $k$，由于出现次数比一般数多，肯定是前面的数，但不能为 $c_1$，然后剩下的和 $1$ 配对，遍历 $k$，就做完了，答案如下：\
设 $sum_i=\sum\limits_{j=1}^i c_j$ 

- $n\le 3$：$c_1(n-1)+sum_{n-1}$
- $n\ge 4$：$c_1 (n - 3k - 1) + sum_k+sum_{n-1}$
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+50; 
int T,n,c[N],sum[N];
void solve(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>c[i];
	}
	sort(c+1,c+1+n);
	for(int i=1;i<=n;i++){
		sum[i]=sum[i-1]+c[i];
	}
	int ans=1e18;
	if(n<=3){
		ans=c[1]*(n-1)+sum[n-1];
	}else{
		for(int k=1;k<=(n-1)/3;k++){
			ans=min(ans,c[1]*(n-3*k-1)+sum[k]+sum[n-1]);
		}
	}
	cout<<ans<<'\n';
} 
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>T;
	while(T--){
		solve();
	}
}
```

---

### 题解 9：AT_arc229_f

- 作者：_O_v_O_（UID 782941）
- 发布时间：2026-09-06 11:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/iogo9121

比 ARC224F 简单一万倍。

显然考虑图论建模，将一张卡的两面连边，那么合法当且仅当孤点 $\le 1$ 且图中不存在连通块为二元链。

显然把最大的放到孤点上去，下面不会考虑这个点。

发现以最小值为中心的菊花是很优的，但是发现过不了第三个样例，因为图不一定要连通所以多个连通块需要的边数可能更少进而导致总体更优，考虑从菊花中剥离若干个叶子这些叶子会形成什么连通块，注意到会形成若干个三元链。

为什么是三元链，假如这个连通块大小 $>3$，那么不如把三元链之外的所有点连回菊花中心，假如是孤点也可以连到菊花中心上去。这些都能更优。

于是做完了，枚举一下有多少个三元链，假设为 $x$，三元链的中点显然要更小于是取从小到大第 $2\sim x+1$ 个，然后第 $x+1$ 以后的都是叶子贡献都为 $c_i$，前面的贡献也随便算一算就行了。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int N=2e5+5;
int n,a[N],sum[N];
void solve(){
    cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i];
    sort(a+1,a+n+1);
    if(n==2){
        cout<<a[1]*2<<endl;
        return;
    }
    if(n==3){
        cout<<3*a[1]+a[2]<<endl;
        return;
    }
    n--;
    for(int i=1;i<=n;i++) sum[i]=sum[i-1]+a[i];
    int ans=1e18;
    for(int i=1;i<=n/3;i++){
        int cnt=sum[n]-sum[i];
        cnt+=(sum[i]-a[1])*2;
        cnt+=a[1]*(n-3*i+2);
        ans=min(ans,cnt);
    }
    cout<<ans<<endl;
}

signed main(){
    ios::sync_with_stdio(0),cin.tie(0);
    int T=1;cin>>T;
    while(T--) solve();
    return 0;
} 
```

---

