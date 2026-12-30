# AT_arc194_b [ARC194B] Minimum Cost Sort

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc194_b

## 题目描述

给定一个排列 $P = (P_1, P_2, \ldots, P_N)$，它是 $(1, 2, \ldots, N)$ 的一个排列。高桥君可以对 $P$ 进行以下操作任意次（包括零次）：

- 选择一个满足 $1 \leq i \leq N-1$ 的整数 $i$。支付成本 $i$ 后，交换 $P_i$ 和 $P_{i+1}$ 的值。

请求出将 $P$ 按升序排序所需支付的最小总成本。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $P_1$ $P_2$ $\ldots$ $P_N$

## 输出格式

输出将 $P$ 按升序排序所需的最小总成本。

## 样例

### 样例输入 #1

```text
3
3 2 1
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
5
2 4 1 3 5
```

### 样例输出 #2

```text
6
```

### 样例输入 #3

```text
2
1 2
```

### 样例输出 #3

```text
0
```

## 提示

### 约束条件

- $2 \leq N \leq 2 \times 10^5$
- $P$ 是 $(1, 2, \ldots, N)$ 的一个排列
- 输入均为整数

### 样例解释 1

高桥君可以按以下步骤排序 $P$：
- 支付成本 $1$，交换 $P_1=3$ 和 $P_2=2$，此时 $P = (2, 3, 1)$。
- 支付成本 $2$，交换 $P_2=3$ 和 $P_3=1$，此时 $P = (2, 1, 3)$。
- 支付成本 $1$，交换 $P_1=2$ 和 $P_2=1$，此时 $P = (1, 2, 3)$。

此时总成本为 $1 + 2 + 1 = 4$，这是可能的最小值。

翻译由 DeepSeek R1 完成

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：AT_arc194_b [ARC194B] Minimum Cost Sort 题解

- 作者：Linurve10（UID 740333）
- 发布时间：2025-04-13 09:26
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/r46qni7z

设 $x_i$ 为位于 $P_i$ 左侧且比 $P_i$ 大的数的个数，一个很显然的性质是，$P_i$ 至少要向左交换 $x_i$ 次，否则肯定不是升序。

那么贡献就很好算了，累加从目标位置到 $i$ 的贡献，由等差数列求和公式得贡献为 $x_i \times i -\frac{x_i\times(x_i+1)}{2}$，然后用一个树状数组维护 $x_i$ 即可。

```
#include<bits/stdc++.h>
#define int long long
#define lb(x) x&-x
using namespace std;
int n,m,ans;
int a[200005],tree[200005];
void change(int x,int k){for(int i=x;i<=n;i+=lb(i)) tree[i]+=k;}
int query(int x){int res=0;for(int i=x;i;i-=lb(i)) res+=tree[i];return res;}
signed main(){
    scanf("%lld",&n);
    for(int i=1;i<=n;i++) scanf("%lld",&a[i]);
    for(int i=1;i<=n;i++){
        int kk=query(n)-query(a[i]);
        ans+=kk*i-(kk*(kk+1))/2;
        change(a[i],1);
    }
    printf("%lld",ans);
    return 0;
}
```

---

### 题解 2：ARC194B题解

- 作者：Awsdkl（UID 671690）
- 发布时间：2025-03-13 16:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vh97em1e

首先贪心地考虑（好吧我是看样例看出来的），按照数值从大到小的顺序来操作。即先将更大的数排到它应该去的位置。  
然后我们考虑对于每一个数它产生的代价。对于第 $i$ 个数，我们假设它最后会排到第 $j$ 位。会发现，当我们要去操作这个数的时候，它会因为它左边的比它更大的数已经排到右边而向左移。我们设它左边的比它更大的数有 $x$ 个，则它会产生的代价应该是 $\cfrac{(i-x-1+j)\times |i-x-j|}{2}$。这个式子是等差数列求和算出来的，其中首项应该是 $j$，末项是 $i-x-1$。  
然后我们考虑 $x$ 的求法。这其实就是一个求逆序对的求法，只不过固定了一个数，用线段树或者树状数组即可。
#### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<ll, ll> pll;
const int MAXN = 2e5+5;


ll n;
ll p[MAXN];
ll qd[MAXN]; //前面的大于 p[i] 的个数
pll ps[MAXN];
//树状数组
ll lowbit(ll x)
{
	return (x&(-x));
}

ll c[MAXN];

ll Sum(ll x)
{
	ll sum = 0;
	for(ll i = x;i > 0;i -= lowbit(i))
	{
		sum += c[i];
	}
	return sum;
}

void modify(ll x,ll k)
{
	for(ll i = x;i <= n;i += lowbit(i))
	{
		c[i] += k;
	}
	return;
}

int main()
{
	scanf("%d", &n);
	for(int i = 1;i <= n;i++)
	{
		scanf("%lld", &p[i]);
		qd[i] = Sum(n) - Sum(p[i]); 
        modify(p[i], 1LL);
        // 这两行就是计算在 p[i] 前面的大于 p[i] 的数的个数
		ps[i] = pll(p[i], i);
	}
	sort(ps + 1, ps + n + 1);
	ll ans = 0;
	for(int i = 1;i <= n;i++)
	{
        //ps[i].second 对应前文的 i
        //qd[ps[i].second] 对应前文的 x
        //i 对应前文的 j
		ll nowid = ps[i].second - qd[ps[i].second];
		ans += ((nowid-1 + i) * (ll)abs(nowid - i) >> 1LL);
	}
	printf("%lld", ans);


	return 0;
}
```

---

### 题解 3：题解：AT_arc194_b [ARC194B] Minimum Cost Sort

- 作者：mondayrain（UID 1047592）
- 发布时间：2025-09-29 21:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/u1htbkt3

# AT_arc194_b [ARC194B] Minimum Cost Sort 题解

[传送门。](https://www.luogu.com.cn/problem/AT_arc194_b)

考虑 $dp_i$ 表示排序前 $i$ 个元素的最小代价，写出转移方程 $dp_i = dp_{i - 1} + (i - 1) + (i - 2) + \cdots + (T + 1)$，其中 $T$ 表示前 $i - 1$ 个元素中小于 $a_i$ 的有多少个，用值域树状数组维护，$(i - 1) + (i - 2) + \cdots + (T + 1)$ 表示从位置 $i$ 往前交换的代价，用高斯求和公式维护即可。

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;

const int N = 2e5 + 5;
int n , a[N];
ll ans , c[N] , dp[N];
int lowbit(int x)
{
	return (x & (-x));
}
ll query(int x)
{
	ll ans = 0;
	while(x >0 )
	{
		ans += c[x];
		x -= lowbit(x);
	}
	return ans;
}
void modify(int id , int val)
{
	while(id <= N)
	{
		c[id] += val;
		id += lowbit(id);
	}
}
ll sumv(int l , int r)   //l + (l + 1) + ... + r 的值。
{
  return (l + r) * (r - l + 1ll) / 2;
}
signed main()
{
  ios::sync_with_stdio(0);
  cin.tie(0);
  cin >> n;
  for(int i = 1;i <= n;i ++)
  {
    cin >> a[i];
  }
  for(int i = 1;i <= n;i ++)
  {
    int tmp = query(a[i]);
    dp[i] = dp[i - 1] + sumv(tmp + 1 , i - 1);
    modify(a[i] , 1);
  }
  cout << dp[n];
  return 0;
}
```

---

### 题解 4：题解：AT_arc194_b [ARC194B] Minimum Cost Sort

- 作者：qurtle（UID 1058423）
- 发布时间：2026-11-27 11:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rx3jpxwd

# [AT_arc194_b [ARC194B] Minimum Cost Sort](https://www.luogu.com.cn/problem/AT_arc194_b)
这里给一个很傻瓜的线段树配合树状数组的写法。

## 思考
题目给了一个 $1\to n$ 的排列，问排成**升序**的最小总代价。由于是排列，故 $1$ 在最后的答案序列里一定在第一个，同理 $n$ 在最后一个。

故题目的突破口就在有关 $1$ 或 $n$ 上。

---

我们先从优先排 $1$ 开始考虑，该序列从 $1$ 开始排序移动，显然是可以按照 $1 \to n$ 的顺序对原序列进行排序。

当我们把 $1$ 放到最前列时，可以预见的是，若想要排好剩下的几个元素，我们之后所用的代价都是大数字，按照这个思路手推样例发现，好像并不优。


若从 $n$ 开始，同理顺序为 $n \to 1$ 此时我们发现，当我们排好 $i$ 之后，我们可用的代价只剩下 $1 \to i$ 的了，这个很优。

好那就按照 $n \to 1$ 的顺序排元素吧。

## 深思
对于一个元素 $i$，下标为 $pos$，排列它的代价为，
$$
\sum_{j=pos}^{i-1} j
$$
也就是一个 $1\to n$ 序列的区间和，这个可以用**树状数组**嘛。

但是元素 $i$ 排好后，在元素 $i$ 后面的未排好的元素在原序列中的位置都会变化。

那就来研究一下怎么变化吧。

## 沉思
我们的策略中，最大的元素会被移到最右边的位置，对于每个要操作的元素来说，相当于**在原序列中从当前的位置移动到最右侧**。

我们举个例子：
```text
5 3 4 2 1 |
```
第一次我们动 $5$：
```text
3 4 2 1 | 5
```
第二次动 $4$：
```text
3 2 1 | 4 5
```
很明显，每动一个元素就是相当于把它移到原序列的最右边，而且从元素的位置 $pos \to n$ 这段位置的值应该减一。

这是一个区间修改，我们要改 $[pos_{now}, n]$。

用线段树维护一个**减值**，代表 $i$ 位置的原始下标 $now[i]$ 减一个数，也就是真实下标。

故需要实现：
1. 区间 $[pos_{now}, n]$ 集体加一。
2. 单点查询。

我们从大到小枚举元素，加上每个元素的贡献即可。

核心代码：
```cpp
void solve() {
    Input();
    fo (i, 1, n) update(i, i); // 树状数组初始化
    int ans = 0;
    of (i, n, 1) {
        int add = query_range(now[i]-query_pi(1, 1, n, now[i]), i-1); // 两个query：查树状数组区间和，查减值得真实下标。
        // 更新线段树
        update_range(1, 1, n, now[i]+1, n, +1);
        // printf("%lld\n", add);
        ans += add;
    }
    printf("%lld", ans);
}
```

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define rd read()
#define enter putchar('\n')
#define fo(a,b,c) for(int a = (b); a <= (c); ++a)
#define of(a,b,c) for(int a = (b); a >= (c); --a)
#define f(a,b) for (int a = 1; a <= (b); ++a)
#define pii pair<int,int>
#define pb push_back
#define itn int
#define interesting int
#define asn ans
const int N = 4e5+7, M = 2e5+7, INF=0x3f3f3f3f;
const ll llINF = 0x3f3f3f3f3f3f3f3f;

#define int long long
inline int read() {
    int x=0,f=1; char ch = getchar();
    while (ch<'0' || ch>'9') {if (ch == '-')f=-1;ch=getchar();}
    while (ch>='0' && ch<='9') {x=x*10+ch-'0';ch=getchar();}
    return x*f;
}
int lowbit(int x) { return x&-x; }
int n;
int a[N], now[N], pi[N<<2], lazy[N<<2];
int tree[N<<1];
void Input() {
    n = rd;
    fo (i, 1, n) a[i] = rd, now[a[i]] = i;
}
void pushdown(int p, int l, int r) {
    int mid = (l+r)>>1;
    lazy[p<<1] += lazy[p];
    lazy[p<<1|1] += lazy[p];
    pi[p<<1] += (mid-l+1)*lazy[p];
    pi[p<<1|1] += (r-mid)*lazy[p];
    lazy[p] = 0;
}
void update_range(int p, int l, int r, int ql, int qr, int val) {
    if (ql > qr) return ;
    if (ql <= l && r <= qr) {
        pi[p] += (r-l+1)*val;
        lazy[p] += val;
        return ;
    }
    pushdown(p, l, r);
    int mid = (l+r)>>1;
    if (ql <= mid) update_range(p<<1, l, mid, ql, qr, val);
    if (qr > mid) update_range(p<<1|1, mid+1, r, ql, qr, val);
    pi[p] = pi[p<<1]+pi[p<<1|1];
}
int query_pi(int p, int l, int r, int pos) {
    if (l == r) {
        return pi[p];
    }
    pushdown(p, l, r);
    int mid = (l+r)>>1, res = 0;
    if (pos <= mid) res += query_pi(p<<1, l, mid, pos);
    if (pos > mid) res += query_pi(p<<1|1, mid+1, r, pos);
    return res;
}
void update(int i, int val) {
    while (i <= n) {
        tree[i] += val;
        i += lowbit(i);
    } 
}
int query(int i) {
    int res = 0;
    while (i > 0) {
        res += tree[i];
        i -= lowbit(i);
    }
    return res;
}
int query_range(int l, int r) {
    if (l > r) return 0;
    return query(r)-query(l-1);
}
void Output() {

}
void solve() {
    Input();
    fo (i, 1, n) update(i, i);
    int ans = 0;
    of (i, n, 1) {
        int add = query_range(now[i]-query_pi(1, 1, n, now[i]), i-1);
        update_range(1, 1, n, now[i]+1, n, +1);
        // printf("%lld\n", add);
        ans += add;
    }
    printf("%lld", ans);

    Output();
}
signed main() {
    solve();
    return 0;
}
```

---

### 题解 5：Hydra

- 作者：Undead2008（UID 578628）
- 发布时间：2025-03-10 08:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g3l864zw

能在前面换就在前面换更优，所以按照 $i=1,2\dots n$ 扫描，每次把 $a_i$ 经过一些交换插入到 $a_1\sim a_{i-1}$ 组成的有序序列中让 $a_1\sim a_i$ 保持有序。使用权值树状数组维护 $a_1\sim a_{i-1}$ 中比 $a_i$ 小的数的个数，就知道 $a_i$ 在交换后的位置了。

主播赛时偷懒写了个 vector 被击杀了。

```cpp
#include"bits/stdc++.h"
using namespace std;
#define int long long
const int maxn = 2e5+10;
int n,a[maxn],p[maxn];
int Ind[maxn];
inline int Lb(int x){
	return x&(-x);
}
void Mdf(int x,int v){
	for(;x<maxn;x+=Lb(x))
		Ind[x]+=v;
}
int Qr(int x){
	int r=0;
	for(;x;x-=Lb(x))
		r+=Ind[x];
	return r;
}
int C(int l,int r){
	if(l>r)return 0;
	return r*(r+1)/2-l*(l-1)/2;
}
signed main(){
	cin>>n;
	vector<int>Vc;
	int Ans=0;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		Ans+=C(Qr(a[i])+1,i)-i;
		Mdf(a[i],1);
	}
	cout<<Ans<<endl;
}
```

---

### 题解 6：题解：AT_arc194_b [ARC194B] Minimum Cost Sort

- 作者：梦见云月（UID 920947）
- 发布时间：2025-03-13 09:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/azk77259

### 思路：

一个显然的贪心是我们从前往后把每个数加进去，并保证此时已经加入的数被排好了序。

这样我们就需要知道每个点将要被插入到第几个位置，用树状数组维护有多少个数比它少即可，再拿前缀和找到把 $x$ 插进去需要花费多少价格。

贪心好想，树状数组好写，所以难度大概只有绿。

### 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n;

int a[200005];
int sum[200005];


struct node{
	int tree[1000005];
	inline int lowbit(int x){
		return x&(-x);
	}
	inline void add(int x,int val){
		for (int i=x;i<=1000005;i+=lowbit(i)){
			tree[i]+=val;
		}
		return;
	}
	inline int ask(int x){
		int cnt=0;
		for (int i=x;i;i-=lowbit(i)){
			cnt+=tree[i];
		}
		return cnt;
	}
}e;

int ans;

signed main(){
	ios::sync_with_stdio(0);
	cin>>n;
	
	for (int i=1;i<=n;i++){
		cin>>a[i];
		sum[i]=sum[i-1]+i;
	}
	for (int i=1;i<=n;i++){
		int pos=e.ask(a[i]-1);
		ans+=sum[i-1]-sum[pos];
		e.add(a[i],1);
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 7：ARC194B

- 作者：Xuan_tmp（UID 408557）
- 发布时间：2025-03-10 08:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rityguu7

### 题目大意
给定一个 $1\sim n$ 的排列 $P_1,P_2,\dots,P_N$，你可以对这个排列进行任意次以下操作：
- 选择一个 $1\le i < n$ 的正整数 $i$，花费 $i$ 的代价交换 $P_i,P_{i+1}$。

求使排列 $P$ 从小到大排序所需要的最小花费。
### 思路
考察将 $P$ 排序所需要的最低总花费。

设 $A_i$ 为 $P_i$ 向左形成的逆序对数量，可以用树状数组求。设 $P'$ 为最终排好序的排列。

我们发现，对于 $P_j,P_i(j<i)$ 形成的逆序对，在 $P'$ 中，$P_j$ 位于 $P_i$ 的右侧，所以我们一定会在某次操作中交换两元素的位置，也就是 $P_i$ 至少会向左移动 $A_i$ 次。

同时我们发现向右移动 $P_i$ 无法让花费更小。所以移动 $P_i$ 的花费至少为 $\sum_{j=1}^{A_i}i-j=\frac{A_i(2i-A_i-1)}{2}$，于是我们得到花费的最小下界：

$$\sum_{i=1}^N\frac{A_i\times(2i-A_i-1)}{2}$$

同时给出构造：

- 对于 $i=1$，什么都不做。
- 对于 $i\ge 2$，假设前 $i-1$ 个元素已经排好序了，那么我们只需要将 $P_i$ 向左移动 $A_i$ 次，即可将前 $i$ 个元素排好序（这个过程类似插入排序）同时只花费了我们计算中的最小代价。

代码按照上文执行即可。
### code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,a[200005],ans;
int tr[200005];
void add(int x,int v){
	while(x<=n){
		tr[x]+=v;
		x+=x&(-x);
	}
}
int qry(int x){
	int res=0;
	while(x){
		res+=tr[x];
		x-=x&(-x);
	}
	return res;
}
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];add(a[i],1);
		int p=i-qry(a[i]);
		ans+=p*(i-1+i-p)/2;
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 8：【贪心】【树状数组】AT_arc194_b Minimum Cost Sort

- 作者：LeftChild（UID 737242）
- 发布时间：2025-08-05 10:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/86srupe4

考虑每个数最终的位置为这个数的排名，即前面的数都比他小。所以他要向左交换在他前面比他大的数的个数，即以他为逆序对右端点的逆序对数。

对于每个数 $P_i$，它作为逆序对的右端点的逆序对个数为 $1\le j \le i-1$ 中满足 $P_j>P_i$ 的个数。

于是考虑遍历序列，用树状数组存储在它前面的每个数出现次数。显然此时使用区间查询容易得知 $P_j>P_i$ 的个数 $x$。此时向左交换 $x$ 次，答案为 $x\times i-\frac{x\times(x+1)}{2}$，加和即可。

:::success[[AC](https://atcoder.jp/contests/arc194/submissions/68226486)&nbsp;代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 2e5+10;
int n, p[maxn], tr[maxn];
long long ans;
void update(int x) {
	while (x <= n) {
		tr[x]++;
		x += x & -x;
	}
}
int query(int x) {
	int ans = 0;
	while (x > 0) {
		ans += tr[x];
		x -= x & -x;
	}
	return ans;
}
int main() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> p[i];
	}
	for (int i = 1; i <= n; i++) {
		int x = query(n) - query(p[i]);
		ans += 1ll * x * i - 1ll * x * (x + 1) / 2;
		update(p[i]);
	}
	cout << ans << "\n";
	return 0;
}
```
:::

---

### 题解 9：AT_arc194_b [ARC194B] Minimum Cost Sort

- 作者：Jerrywang09（UID 535063）
- 发布时间：2025-05-17 21:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/704k6683

考虑有什么性质。交换的位置越靠右，花费就越大，这启示我们要尽量避免在右边交换。

如何避免呢？考虑贪心，先把 $n$ 放到最右边，然后是 $n-1$……让大数先归位，减少了之后在右边的交换，就能减少花费。

使用树状数组标记排列中有哪些位置上的数被移走了，使用等差数列求和即可统计答案。

```cpp
// B - Minimum Cost Sort
#include <cstdio>
#include <iostream>
#define ll long long
#define rep(i, s, t) for(int i=s; i<=t; ++i)
#define debug(x) cerr<<#x<<":"<<x<<endl;
const int N=200010;
using namespace std;
char buf[1<<21], *p1=buf, *p2=buf;
#define gc() (p1==p2 && (p2=(p1=buf)+fread(buf,1,1<<21,stdin),p1==p2)?EOF:*p1++)
inline int read()
{
    int x=0, f=1; char c=gc();
    while(c<'0' || c>'9') c=='-' && (f=-1), c=gc();
    while('0'<=c && c<='9') x=(x<<3)+(x<<1)+c-'0', c=gc();
    return x*f;
}

int n, a[N], pos[N]; ll res;
int c[N];
inline void upd(int x) {for(; x<=n; x+=x&-x) ++c[x];}
inline int sum(int x)
{
    int res=0; for(; x; x-=x&-x) res+=c[x];
    return res;
}
inline ll Range(int l, int r) {return (r+l)*(r-l+1ll)>>1;}

int main()
{
#ifdef Jerrywang
    freopen("E:/OI/in.txt", "r", stdin);
#endif
    n=read();
    rep(i, 1, n) a[i]=read(), pos[a[i]]=i;
    for(int x=n; x; x--)
    {
        int i=pos[x], p=i-sum(i);
        res+=Range(p, x-1); upd(i);
    }
    printf("%lld", res);

    return 0;
}
```

---

### 题解 10：题解：AT_arc194_b [ARC194B] Minimum Cost Sort

- 作者：o06660o（UID 1374182）
- 发布时间：2025-03-13 09:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5n8jd16c

# ARC194B - Minimum Cost Sort

## 题意

给出一个长为 $N$ 的排列 $\{P_N\}$，每次交换 $P_i$ 与 $P_{i + 1}$ 都会带来代价 $i$。我们需要最小化把它升序排序的总代价。

数据范围：

- $1 \le n \le 2 \times 10^5$

## 思路

考虑从左往右依次把 $P$ 的前 $i$ 的元素排序，对于一个 $P_j$，如果以 $j$ 结尾的逆序对 $(i, j)$ 数量为 $rev_j$。由于前面几个元素已经排好序了，那么 $P_j$ 只需要向前交换 $rev_j$ 次，而每次交换的代价是一个公差为 $1$ 的等差数列，容易求和。

$$
\sum_{i = 1}^{N}\frac{rev_i (2i - rev_i - 1)}{2}
$$

## 代码

```cpp
#include <bits/stdc++.h>
#define all(a) a.begin(), a.end()
using namespace std;
using ll = long long;  // 2.15e9, 9.22e18
template <typename Node, typename Tag, Node (*fun)(const Tag&, const Node&)>
class SegTree {
    int n;
    vector<Tag> tags;
    vector<Node> tree;
    void update(int p, const Tag& f) {
        tree[p] = fun(f, tree[p]);
        tags[p] = tags[p] + f;
    }
    void pushdown(int p) {
        int lc = p * 2, rc = p * 2 + 1;
        update(lc, tags[p]), update(rc, tags[p]);
        tags[p] = Tag();
    }

  public:
    explicit SegTree(int n_) : n(n_), tags(4 * n_), tree(4 * n_) {}
    explicit SegTree(const vector<Node>& a) : n(a.size()), tags(4 * n), tree(4 * n) {
        function<void(int, int, int)> build = [&](int p, int pl, int pr) {
            if (pr - pl == 1) return tree[p] = a[pl], void();
            int lc = p * 2, rc = p * 2 + 1, mid = pl + (pr - pl) / 2;
            build(lc, pl, mid), build(rc, mid, pr);
            tree[p] = tree[lc] + tree[rc];
        };
        build(1, 0, n);
    }
    void apply(int l, int r, const Tag& f) {
        function<void(int, int, int)> apply = [&](int p, int pl, int pr) {
            if (pl >= r || pr <= l) return;
            if (l <= pl && pr <= r) return update(p, f);
            int lc = p * 2, rc = p * 2 + 1, mid = pl + (pr - pl) / 2;
            pushdown(p);
            apply(lc, pl, mid), apply(rc, mid, pr);
            tree[p] = tree[lc] + tree[rc];
        };
        apply(1, 0, n);
    }
    Node query(int l, int r) {
        function<Node(int, int, int)> query = [&](int p, int pl, int pr) {
            if (pl >= r || pr <= l) return Node();
            if (l <= pl && pr <= r) return tree[p];
            int lc = p * 2, rc = p * 2 + 1, mid = pl + (pr - pl) / 2;
            pushdown(p);
            return query(lc, pl, mid) + query(rc, mid, pr);
        };
        return query(1, 0, n);
    }
};
struct Node {
    ll val;
    int len;
    Node(ll val_ = 0, int len_ = 1) : val(val_), len(len_) {}
    Node operator+(const Node& rhs) const {
        Node ret = *this;
        ret.val += rhs.val;
        ret.len += rhs.len;
        return ret;
    }
};
struct Tag {
    ll val;
    Tag(ll val_ = 0) : val(val_) {}
    Tag operator+(const Tag& rhs) const {
        Tag ret = *this;
        ret.val += rhs.val;
        return ret;
    }
};
Node fun(const Tag& f, const Node& x) {
    Node ret = x;
    ret.val += x.len * f.val;
    return ret;
}

int main() {
    cin.tie(nullptr)->sync_with_stdio(false);
    int n;
    cin >> n;
    vector<int> a(n);
    SegTree<Node, Tag, fun> sgt(vector<Node>(n, Node()));
    ll ans = 0;
    for (int i = 0; i < n; i++) {
        cin >> a[i];
        a[i]--;
        ll rev = sgt.query(a[i], n).val;
        ans += (i + i - rev + 1) * rev / 2;
        sgt.apply(a[i], a[i] + 1, Tag(1));
    }
    cout << ans << "\n";
    return 0;
}
```

---

### 题解 11：题解：AT_arc194_b [ARC194B] Minimum Cost Sort

- 作者：Zom_j（UID 1226643）
- 发布时间：2025-03-27 14:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/w61ayw1q

一个显然的性质是，将最大的数向最右交换一定不劣。

在最大的数就绪之后，再处理次大数，依次下去直到处理完整个序列。

在逐级交换的过程中，会将较小数向继续左移，所以我们要统计一个数左边比它大的数，即逆序对。

我们设左边数的个数 $k$，这个数初始位置 $x$，以及需要交换到的 $y$ 那么这个数在交换的过程中消耗的价值即为：

$$
{\sum_{i=\min(x-k,y)}^{\max(x-k,y)}(i-1)}
$$

就是从当前位置到部署位置成本的累加，化简下来则为：

$$
{\dfrac{\left(x-k-1+y\right)×\left|x-k-y\right|}{2}}
$$

最后再用树状数组求逆序对即可。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10;
int n,m;
struct node{
        int num,tp;
        bool operator <(const node &a){
        	if(a.num!=num){
        		return a.num>num;
			}
			return a.tp>tp;
		}
}q[N];
int c[N];
vector<int> g[N];
inline int lb(int x){
        return x & (-x);
}
void add(int x){
        for(int i=x;i<=n;i+=lb(i)){
			c[i]+=1;
		}
}
int query(int x){
        int t=0;
        for(int i=x;i;i-=lb(i)){
        	t+=c[i];
		}
        return t;
}
int ans;
signed main(){
		ios::sync_with_stdio(false);
		cin.tie(0); cout.tie(0);
        cin>>n;
        for(int i=1;i<=n;i++){
            cin>>q[i].num;
        }
        for(int i=1;i<=n;i++){
                int s=query(n-q[i].num+1);
                ans+=((i-s)+(i-1))*((i-1)-(i-s)+1)/2;
                add(n-q[i].num+1);
        }
        cout<<ans<<endl;
}
```

---

### 题解 12：题解：AT_arc194_b [ARC194B] Minimum Cost Sort

- 作者：_Weslie_（UID 511959）
- 发布时间：2025-03-14 22:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o5an796e

笑点解析：赛时先过的这个，然后才是 A。

## Solution AT_arc194_b

### Idea

考虑贪心一下：我们不难发现，位置越靠左，花费越小。所以我们不难想到：先把大的数往右移，这样靠右的位置被交换的次数更少（显然右边都排好序之后就没必要动它了）。

然后我们对于数字 $i$，考虑它对答案的贡献。

我们设 $pos_i$ 为 $i$ 在序列中的位置。如果单纯地只把 $i$ 换到它的位置，花费显然就是：$\sum\limits_{j=l}^{r-1}j$，其中 $l=\min(i,pos_i)$ 且 $r=\max(i,pos_i)$。

这个式子也很好理解：就是类似于冒泡排序，从左边逐次往右移（当然如果现在的位置在要求位置的右面就往左移）。

但是我们现在需要考虑其他数对 $i$ 的影响。不难发现，我们的贪心策略是把大的数往右移，也就是说，假如 $i$ 前面有 $k$ 个比 $i$ 大的数，那么在这些次交换中，$i$ 就会被往左移 $k$ 次，那么在考虑 $i$ 的时候，$i$ 的位置就是 $pos_i-k$。

不难发现要求 $k$ 的值就是要求逆序对，这个树状数组就可以轻松解决。最后对 $\sum\limits_{j=l}^{r-1}j$ 套一个等差数列求和公式就可以轻松解决了。

另外，由于我们前面已经把比 $i$ 大的数全部移到 $i$ 右面，也就是说，$pos_i-k$ 一定小于等于 $i$。赛时我没有注意到这一点，写了一个小判断，不过问题不大。

### Code

```
#include<bits/stdc++.h>
using namespace std;
const int N=200005;
int a[N],n,tr[N],ni[N],pos[N];
int lowbit(int x){
    return x&(-x);
}
void add(int now,int x){
    while(now<N){
        tr[now]+=x;now+=lowbit(now);
    }
}
int query(int now){
    int sum=0;
    while(now){
        sum+=tr[now];now-=lowbit(now);
    }
    return sum;
}
long long q(int l,int r){
    if(l==r)return 0;
    r--;
    long long ans=0;
    ans=1ll*(l+r)*(r-l+1)/2;
    return ans;
}
int main()
{
    scanf("%d",&n);
    for(int i=1;i<=n;i++){
       
        scanf("%d",&a[i]);
        pos[a[i]]=i;
    }
    long long sum=0;
    for(int i=1;i<=n;i++){
        add(a[i],1);
        ni[a[i]]=i-query(a[i]);
    }
    for(int i=1;i<=n;i++){
        int r=i,l=pos[i]-ni[i];//pos[i]-ni[i]<=i
        sum=sum+q(l,r);
        // printf("%d %d %d\n",i,pos[i],ni[i]);
    }
    printf("%lld",sum);
}
```

---

### 题解 13：ARC194B 题解

- 作者：zhangbo1000（UID 760291）
- 发布时间：2025-03-10 12:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/82edibq6

容易发现，最小的数（因为是排列，所以实际上就是 $1$）最优方案（之一）是直接把它硬挪到 $1$ 处。

因为其它交换里前面的数对它没影响，它后面的数动了只会使它往后走，并且因为 $1$ 是最小数，所以后面还是要把 $1$ 挪回来（这一过程中还会使我们刚刚放好的其它数又往后走，而如果一开始就放在更前面的话方案不优）。

所以得出贪心策略：每次在未排好序的区间内找一个最小的数挪到最前面。

然后随便用树状数组什么的维护下每个数的位置算贡献就行。

时间复杂度 $O(n\log n)$。

[代码和评测记录。](https://atcoder.jp/contests/arc194/submissions/63618174)

---

