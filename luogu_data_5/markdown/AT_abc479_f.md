# AT_abc479_f [ABC479F] Narrow Passage

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc479_f

## 题目描述

有 $N$ 个人站在数轴上。每个人分别被赋予 $1,2,\ldots,N$ 的编号，初始时第 $i$ 个人位于坐标 $S_i$。保证 $S_i$ 互不相同。

你可以重复进行以下操作：

- 选择一个人。设这个人当前所在的坐标为 $x$，可以让他移动到 $x-1$ 或 $x+1$。但是，如果移动目标位置有人，则让目标位置的人同时移动到坐标 $x$。

请求出：使每个人 $i$ 都位于坐标 $T_i$ 所需的最少操作次数。保证 $T_i$ 互不相同。

## 输入格式

第一行输入一行一个整数，表示 $N$。  
第二行输入一行 $N$ 个整数，第 $i$ 个整数表示 $S_i$。  
第三行输入一行 $N$ 个整数，第 $i$ 个整数表示 $T_i$。

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3
4 2 5
3 4 1
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
4
2 4 5 9
2 4 5 1
```

### 样例输出 #2

```text
11
```

### 样例输入 #3

```text
6
5 2 9 1 6 8
1 4 7 0 9 3
```

### 样例输出 #3

```text
13
```

## 提示

### 样例解释 1

初始时，第 $1,2,3$ 个人分别位于坐标 $4,2,5$。按以下方式操作，可以在 $6$ 次操作后，使第 $1,2,3$ 个人分别位于坐标 $3,4,1$。

- 让第 $1$ 个人从坐标 $4$ 移动到 $3$。操作后，第 $1,2,3$ 个人分别位于坐标 $3,2,5$。
- 让第 $1$ 个人从坐标 $3$ 移动到 $2$。由于坐标 $2$ 有第 $2$ 个人，第 $2$ 个人同时移动到坐标 $3$。操作后，第 $1,2,3$ 个人分别位于坐标 $2,3,5$。
- 让第 $3$ 个人从坐标 $5$ 移动到 $4$。操作后，第 $1,2,3$ 个人分别位于坐标 $2,3,4$。
- 让第 $3$ 个人从坐标 $4$ 移动到 $3$。由于坐标 $3$ 有第 $2$ 个人，第 $2$ 个人同时移动到坐标 $4$。操作后，第 $1,2,3$ 个人分别位于坐标 $2,4,3$。
- 让第 $3$ 个人从坐标 $3$ 移动到 $2$。由于坐标 $2$ 有第 $1$ 个人，第 $1$ 个人同时移动到坐标 $3$。操作后，第 $1,2,3$ 个人分别位于坐标 $3,4,2$。
- 让第 $3$ 个人从坐标 $2$ 移动到 $1$。操作后，第 $1,2,3$ 个人分别位于坐标 $3,4,1$。

### 约束

- $1 \leq N \leq 2 \times 10^5$
- $0 \leq S_i, T_i \leq 10^9$
- 当 $i \neq j$ 时，$S_i \neq S_j$ 且 $T_i \neq T_j$
- 输入中的所有值均为整数

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：我怎么连 ABC 的 F 都没写出来

- 作者：meifan666（UID 1284088）
- 发布时间：2026-10-15 15:21
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/y4hyaduz

~我怎么连 ABC 的 F 都没写出来。~

你发现我们每次要么交换人和空气，要么交换两个人，且二者不能同时进行。于是我们把两部分分开看，找找下界。
### 人和空气

设第 $i$ 个人开始时前面有 $A_i$ 个空气，结束时前面有 $B_i$ 个空气，每次交换至多减少或增加前面的一个空气，故这一部分的下界为 $\sum |A_i-B_i|$。
### 人和人

每次至多交换两个人。经典结论了，下界为逆序对个数。

把这两部分的和加起来，显然是全局的下界。我们声称答案是可取这个下界的。

证明一下。你发现每次交换，要么减少 $1$ 个第一部分的贡献，要么减少 $1$ 个第二部分的贡献。不难证明，我们总能找到一个有意义的操作，否则说明序列已经合法。

做完了，瓶颈在求逆序对的 $O(n\log n)$。贴代码。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=200100;
int n,ans;
struct node{int s,t,hss,hst;}a[N];
bool cmps(node x,node y){return x.s<y.s;}
bool cmpt(node x,node y){return x.t<y.t;}
struct BIT{
	int tr[N];
	#define lowbit(x) x&(-x)
	void update(int x){
		for(int i=x;i<=n;i+=lowbit(i))
			tr[i]++;
	}
	int query(int l,int r){
		int res=0;
		for(int i=r;i>0;i-=lowbit(i))res+=tr[i];
		for(int i=l-1;i>0;i-=lowbit(i))res-=tr[i];
		return res;
	}
}mf;
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i].s;
	for(int i=1;i<=n;i++)cin>>a[i].t;
	sort(a+1,a+1+n,cmps);
	for(int i=1;i<=n;i++)a[i].hss=i;
	sort(a+1,a+1+n,cmpt);
	for(int i=1;i<=n;i++)a[i].hst=i;
	for(int i=1;i<=n;i++)ans+=abs((a[i].s-a[i].hss)-(a[i].t-a[i].hst));
	for(int i=1;i<=n;i++){
		ans+=mf.query(a[i].hss,n);
		mf.update(a[i].hss);
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 2：题解：AT_abc479_f [ABC479F] Narrow Passage

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2026-10-13 10:22
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/grylstvf

神秘。不妨先从小到大排序 $s$。

注意到对于两个人 $i,j(i<j)$，会相遇当且仅当 $t_i>t_j$（考虑相遇两次相当于没相遇，所以令前文会相遇为会相遇奇数次）。而且相遇操作必定为 $i$ 向右移动 $1$，$j$ 向左移动 $1$，答案加 $1$。维护逆序对，直接移动 $s_i,s_j$ 即可。

因为相遇的影响固定，走回头路无意义，答案即逆序对数 $+$ 操作后的 $\displaystyle\sum\limits_{i=1}^n|s_i-t_i|$。

赛时误区：研究相遇是谁先走的，其实谁先走效果是一样的；研究相遇是正贡献还是负贡献，其实无法直接确定（和其它相遇的移动情况有关），但对于 $i,j$ 的移动是固定的。

---

### 题解 3：题解：AT_abc479_f [ABC479F] Narrow Passage

- 作者：shenshi2011（UID 1418132）
- 发布时间：2026-10-18 15:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lfr1e2p0

很好的题目

这个题目的操作感觉就非常对称：因为每一个人的路径是对等的，不会出现哪一个路径比较特殊，所以问题可以拆到最小局部来考虑，也就是**从交换的局部来看整个问题的整体**。

很容易知道更改分为两类，一类是人和空气换，一类是两个人交换。

1. 当两个人需要交换的时候，意味着两个人的路径有交，可以分为完全包含和相交，我们既然希望总交换次数最少，就一定希望这一部分交换次数先最少，很容易知道完全包含肯定是不可避免的要交换，部分相交是可以不交换的，所以最少交换完全相交的移动数量。这等价于满足 $Si < Sj,Ti>Tj$，这显然是二维偏序，但是这里不需要用树状数组，而且树状数组是需要离散化的，比较麻烦，可以直接用 pbds 里的 tree 来实现。

2. 当人和空气交换时，相当于改变了人后面空气的数量；当人和人交换的时候，后面空气数量不变，所以就这一部分最少交换次数就是空气数量的变化量之和。

那问题就解决了，附上代码。

```cpp
#include <bits/stdc++.h>
#include <bits/extc++.h>
#define SZ(x) ((int)(x).size())
#define fi first
#define se second
#define all(x) (x).begin(),(x).end()
#define pb push_back
#define mk make_pair
#define rep(i,l,r) for(int i = (l);i <= (r);i++)
#define per(i,l,r) for(int i = (r);i >= (l);i--)
#define Mod(x) ((x) % P)
#define ModE(x) ((x) %= P)
#define FastIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
using namespace std;
using namespace __gnu_pbds;
using large = __int128;
using ll = long long;
using db = double;
using uint = unsigned int;
using ull = unsigned long long;
using PII = pair<int,int>;
using PLL = pair<ll,ll>;
static mt19937 mrand(random_device{}());
constexpr int infI = 1 << 30;
constexpr ll infL = 1ll << 60;
constexpr db eps = 1e-10;

const int N = 2e5 + 10;

int n;

struct Info{
    int s,t,L,R;
}a[N];

bool cmpS(const Info &x,const Info &y){
    return x.s < y.s;
}

bool cmpT(const Info &x,const Info &y){
    return x.t < y.t;
}

ll ans;

int main(){
    scanf("%d",&n);
    rep(i,1,n) scanf("%d",&a[i].s);
    rep(i,1,n) scanf("%d",&a[i].t);
    sort(a + 1,a + 1 + n,cmpS);
    tree<int,null_type,less<int>,rb_tree_tag,tree_order_statistics_node_update> st;
    rep(i,1,n){
        ans += SZ(st) - st.order_of_key(a[i].t);
        st.insert(a[i].t);
    }
    rep(i,1,n) a[i].L = i - 1;
    sort(a + 1,a + 1 + n,cmpT);
    rep(i,1,n) a[i].R = i - 1;
    rep(i,1,n){
        ans += abs(a[i].s - a[i].L - (a[i].t - a[i].R));
    }
    printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 4：题解：AT_abc479_f [ABC479F] Narrow Passage

- 作者：banglee（UID 681292）
- 发布时间：2026-10-13 15:55
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xpa126rg

## 思路

我们发现这个答案就是由两种操作构成的，一种是被动的交换，一种是自己移动，所以我们考虑分类讨论。

::::info[被动交换]{open}
不难发现，每一个逆序对 $(i,j)$（满足 $S_i<S_j$ 且 $T_i>T_j$）都必须且仅发生一次这个相邻的交换，所以这个第一种操作的次数就是逆序对的总数。

那么对于每一个人 $i$，我们设 $R_i$ 为 $i$ 作为左边的元素参与交换的次数，那么在这些交换中 $i$ 被往右推了 $R_i$ 步；设 $L_i$ 为 $i$ 作为右边的元素参与交换的次数，那么在这些交换中 $i$ 被往左推了 $L_i$ 步。所以，交换能给 $i$ 带来 $R_i-L_i$ 的被动移动。
::::

::::info[自己移动]{open}
除了被动交换带来的被动移动，还需要通过自己移动才能到目标，那么这个差额就是 $|(T_i-S_i)-(R_i-L_i)|$。为什么要加绝对值呢？因为这个有可能被交换推过头，导致 $R_i-L_i > T_i-S_i$。
::::

那么我们就只需要计算一次逆序对和预处理 $L_i$ 和 $R_i$ 即可。

时间复杂度为 $O(N \log N)$。

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=2e5+5;
struct node {
    int s,t,id;
}a[maxn];
bool cmp(node x,node y) {
    return x.s<y.s;
}
int n,ans,val[maxn],c[maxn],l[maxn],r[maxn];
int lowbit(int x) {
    return x&(-x);
}
void update(int x,int y) {
    for (int i=x;i<=n;i+=lowbit(i))
        c[i]+=y;
}
int query(int x) {
    int res=0;
    for (int i=x;i;i-=lowbit(i))
        res+=c[i];
    return res;
}
signed main() {
    ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    cin>>n;
    for (int i=1;i<=n;i++)
        cin>>a[i].s;
    for (int i=1;i<=n;i++)
        cin>>a[i].t,val[i]=a[i].t;
    sort(val+1,val+1+n);
    int m=unique(val+1,val+1+n)-val-1;
    for (int i=1;i<=n;i++)
        a[i].id=lower_bound(val+1,val+1+m,a[i].t)-val;
    sort(a+1,a+1+n,cmp);
    for (int i=1;i<=n;i++) {
        l[i]=query(m)-query(a[i].id);
        ans+=l[i];
        update(a[i].id,1);
        // cout<<l[i]<<" "<<ans<<'\n';
    }
    memset(c,0,sizeof(c));
    for (int i=n;i>=1;i--) {
        r[i]=query(a[i].id-1);
        update(a[i].id,1);
        // cout<<r[i]<<'\n';
    }
    for (int i=1;i<=n;i++)
        ans+=abs(a[i].t-a[i].s-(r[i]-l[i]));
    cout<<ans;
    return 0;
}
```

---

### 题解 5：ABC479F solution

- 作者：4C45（UID 1443133）
- 发布时间：2026-10-12 21:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1cawax22

感觉是这么做然后就做出来了……？

---

我们称形如 `ab` 交换为 `ba` 为一次相邻交换。

为了最小化贡献，我们尝试直接构造出一个能做到答案下界的方法。首先不难证明对于任意一组满足 $s_i<s_j$ 且 $t_i>t_j$ 的二元组 $(i,j)$ 它们一定经过奇数次相邻交换。显然重复交换不优，直接令每个组仅交换一次。

然后考虑一次交换会对 $i$ 产生什么影响。

对于一组 $i,j$ 满足 $s_i<s_j,t_i>t_j$ 那么交换把 $i$ 往右移动一个单位。把 $j$ 往左移动一个单位。那么令 $\Delta_i$ 为 $i$ 交换会产生的位移和，设 $m_i$ 为 $i$ 不通过交换产生的位移和（相当于自己跑的），则有：

$$s_i+\Delta_i+m_i=t_i$$

那么显然对于 $i$ 最优情况下它要花 $|m_i|$ 次自行移动才能移动到 $t_i$。设相邻交换总次数为 $S=\sum\limits_{i}\sum\limits_{j<i}[s_j>s_i \land t_j<t_i]$，答案下界是 $\sum\limits_{i} |t_i-s_i-\Delta_i|+S$。

然后答案没有达到最优当且仅当 $s_i<s_j,t_i<t_j$ 的情况下在交叉部分导致多几次交换，那么我们优先把 $j$ 给挪了以后就不会出现 $j$ 把 $i$ 给绊一下的情况，所以这个答案下界是总可以达到的。

接下来就是维护 $\Delta$。考虑实际上就是 $\sum\limits_j[s_j>s_i \land t_j<t_i]$ 和 $\sum\limits_j[s_j<s_i \land t_j>t_i]$，这是一个二维偏序，拿树状数组扫一下即可。总时间复杂度 $\mathcal O(n\log n)$。

:::info[ABC479F]
```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define rep(i,a,b) for(int i=a;i<=b;i++)
#define ir(i,a,b) for(int i=b;i>=a;i--)
#define db double
#define ld long double
#define YES cout<<"YES\n"
#define Yes cout<<"Yes\n"
#define NO cout<<"NO\n"
#define No cout<<"No\n"
#define re return
#define len(str) (str.length())
#define inr(L,R,l,r) (l<=L and R<=r)
#define ofr(L,R,l,r) (L>r or l>R)
#define lowbit(x) (x&(-x))
#define tn2 tuple<node*,node*>
#define tn3 tuple<node*,node*,node*>
#define mt make_tuple
#define np nullptr
#define ioo cin.tie(0)->sync_with_stdio(0);cout.tie(0)->sync_with_stdio(0);
#define popc __builtin_popcount
using namespace std;
const int maxn=1e6+114;
ll s[maxn],t[maxn],x[maxn],y[maxn],p[maxn],cur,k;

struct node
{
	ll a,b,ix;
	friend bool operator<(node a,node b)
	{
		re a.a<b.a;
	}
} q[maxn];
ll c[maxn],a1[maxn],a2[maxn];
void add(int x,int y)
{
	while(x<=k)
	{
		c[x]+=y;
		x+=lowbit(x);
	}
}
ll sum(int x)
{
	ll res=0;
	while(x)
	{
		res+=c[x];
		x-=lowbit(x);
	}
	re res;
}
ll d[maxn],ans,ta;
int main()
{
	int n;
	cin>>n;
	rep(i,1,n) cin>>s[i];
	rep(i,1,n) cin>>t[i];
	rep(i,1,n)
	{
		p[i]=s[i];
		p[i+n]=t[i];
	}
	sort(p+1,p+2*n+1);
	k=unique(p+1,p+n*2+1)-p-1;
	rep(i,1,n) x[i]=lower_bound(p+1,p+k+1,s[i])-p;
	rep(i,1,n) y[i]=lower_bound(p+1,p+k+1,t[i])-p;
	rep(i,1,n) q[i].a=x[i],q[i].b=y[i],q[i].ix=i;
	sort(q+1,q+n+1);
	rep(i,1,n)
	{
		a1[q[i].ix]=sum(k)-sum(q[i].b);
		add(q[i].b,1);
	}
	rep(i,1,n) add(q[i].b,-1);
	ir(i,1,n)
	{
		a2[q[i].ix]=sum(q[i].b-1);
		add(q[i].b,1);
	}
	rep(i,1,n) add(q[i].b,-1);
	rep(i,1,n)
	{
		ans+=abs(t[i]-s[i]+a1[i]-a2[i]);ta+=a1[i]+a2[i];
	}
	ans+=ta/2;
	cout<<ans;
}
```
:::

---

### 题解 6：题解：AT_abc479_f [ABC479F] Narrow Passage

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-10-13 11:11
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/klhw5wv2

## 题意简述

有 $n$ 个人在数轴上，初始坐标为 $s_1,s_2,\dots,s_n$。你可以执行以下操作：

- 选定一个人，将其坐标加一或减一。如果终点有人，则把终点处的人换到他的起点处。

问 $n$ 个人最后分别在 $t_1,t_2,\dots,t_n$ 的最小操作数。$n \le 2 \times 10^5$。

## 思路

如果没有人交换位置的情况，答案显然是 $\sum_{i=1}^n |s_i - t_i|$。

我们称满足 $s_i < s_j \land t_i > t_j$ 的 $(i,j)$ 为“逆序对”。对于任意一对逆序对 $(i,j)$，$i$ 必须穿过 $j$ 才能使坐标大于 $j$。而无论是 $i$ 向右还是 $j$ 向左，其都是使用了一次操作时 $i$ 向右 $1$，$j$ 向左 $1$。

这样所有的交换操作也确定了，不妨先处理所有的交换操作。这样问题就化归为了没有交换的情况，答案即：

$$
\sum_{i=1}^n |s_i + \sum_{j=1}^n [s_i < s_j \land t_i > t_j] - \sum_{j=1}^n [s_i > s_j \land t_i < t_j] - t_i| + \sum_{1 \le i,j \le n} [s_i < s_j \land t_i > t_j]
$$

而绝对值内的求和和逆序对数可以按 $s_i$ 排序并对 $t_i$ 离散化后使用树状数组简单求解。时间复杂度 $O(n \log n)$，可以通过。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
using i64 = long long;
int n, v;
struct Fenwick {
  int tree[200007];
  void clear() { memset(tree, 0, sizeof(tree)); }
  void add(int x, int d) {
    while (x <= v) {
      tree[x] += d;
      x += x & -x;
    }
  }
  int pre_sum(int x) {
    int ans = 0;
    while (x > 0) {
      ans += tree[x];
      x -= x & -x;
    }
    return ans;
  }
  int range_sum(int l, int r) { return pre_sum(r) - pre_sum(l - 1); }
} t;
struct node {
  int s, t;
  node(int _s = 0, int _t = 0) : s(_s), t(_t) {}
  bool operator<(const node &oth) const { return s < oth.s; }
} a[200007];
int rk[200007];
int val[200007];
void init() {
  for (int i = 1; i <= n; i++)
    val[i] = a[i].t;
  sort(val + 1, val + n + 1);
  v = unique(val + 1, val + n + 1) - val - 1;
  for (int i = 1; i <= n; i++)
    rk[i] = lower_bound(val + 1, val + v + 1, a[i].t) - val;
}
int dt[200007];
i64 ans = 0;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n;
  for (int i = 1; i <= n; i++)
    cin >> a[i].s;
  for (int i = 1; i <= n; i++)
    cin >> a[i].t;
  sort(a + 1, a + n + 1);
  init();
  for (int i = 1; i <= n; i++) {
    dt[i] = t.range_sum(rk[i] + 1, v);
    ans += dt[i];
    t.add(rk[i], 1);
  }
  t.clear();
  for (int i = n; i >= 1; i--) {
    ans += abs(a[i].s - dt[i] + t.pre_sum(rk[i] - 1) - a[i].t);
    t.add(rk[i], 1);
  }
  cout << ans << '\n';
}
```

---

### 题解 7：题解：AT_abc479_f [ABC479F] Narrow Passage

- 作者：终焉折枝（UID 837396）
- 发布时间：2026-10-13 10:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2way93so

## [F - Narrow Passage](https://atcoder.jp/contests/abc479/tasks/abc479_f)

给出序列 $S_i$ 和 $T_i$，表示第 $i$ 个人的初始位置和目标位置，每次操作可以选择一个人使得其移动到一个空的位置或者和另一个人交换位置，问最少的操作次数。

$1 \le n \le 2 \times 10 ^ 5, 0 \le S_i, T_i \le 10 ^ 9$。

---

赛时因为想的不充分还 WA 了一次。

首先猜逆序对，因为不难发现如果有逆序的目标，那么这个一定会产生不小的影响，我们先抛开逆序对，假设现在不管这个交换的事情，假设随便换，都是空位置，那么答案自然是 $\sum |S_i - T_i|$。

那问题就出在交换上，我们定义两个数组 $L_i, R_i$ 分别表示初始在 $i$ 左边终态落到 $i$ 的右边的人数和初始在 $i$ 右边终态落到 $i$ 左边的人数。这个东西用树状数组统计一下就行，但注意 $T$ 要离散化。

那么经过交换产生的次数应当是 $\sum L_i$ 或者 $\sum R_i$，但是交换之后不一定到达了目标位置，我们需要计算经过交换对于 $i$ 产生的净位移，不难发现是 $R_i - L_i$，那么其本身需要走 $T_i - S_i$，那么最终这部分需要的额外贡献就是 $|T_i - S_i - (R_i - L_i)|$。

时间复杂度 $\mathcal{O}(n \log n)$。

---

### 题解 8：ABC479F Narrow Passage 题解

- 作者：H_dream（UID 1180231）
- 发布时间：2026-10-12 10:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wgux5knx

## 题目大意
有 $N$ 人站在一条数线上。第 $i$ 个人位于坐标 $S_i$。

可以重复执行以下操作：
- 选择一个人。假设 $x$ 是该人当前所在的坐标，然后将其移动到 $x - 1$ 或 $x + 1$。如果目的地有一个人，则同时将其移动到坐标 $x$。

求每个人 $i$ 都到坐标 $T_i$ 所需的最少操作次数。

保证 $S_i,T_i$ 各自互不相同。

## 思路
考虑贪心，每个人尽量不要走回头路直接向终点靠近显然是优的。

但是由于经过一个人的时候会“换位”，直接做并不好做，故我们考虑**正难则反**。考虑先处理出每个人会因为“换位”移动的距离，加到 $S_i$ 上，最后统计 $\sum _ {i = 1} ^ n |S_i - T_i|$ 即可。

那么什么情况下两个人之间会触发换位呢？不难发现就是两个人的路线有交的时候，即 $S_i < S_j$ 且 $T_i > T_j$。发现这是一个**二维偏序**问题。于是我们就做完了。

防止有同学不会二维偏序，我在这里放一个具体实现做法。
::::info[如何实现？]
**二维偏序**是指，两个元素之间的比较关系可以分为两条不等式，也就是我们上面的 $S_i < S_j$ 且 $T_i > T_j$。举个例子：逆序对就是一种二维偏序。

二维偏序的主要处理方式就是**扫描线**（定一求一）。先考虑处理每个点受到其**右侧**的人的影响会**向左**移动几步，左侧同理。我们直接按照 $T$ 从小到大枚举 $i$，那么前面枚举过的点 $j$ 必然满足 $T_j < T_i$，我们考虑将前面枚举过的点的 $S_j$ 都加入到**值域**数组当中，那么在这个数组当中满足 $S_j > S_i$ 都会让点 $i$ 向左移动一步，也就是说比 $i$ 大的所有点都会贡献一次。总结下来发现需要支持单点插入和区间查询和，直接用树状数组或者线段树维护即可。

由于值域过大所以我们在开始之前先离散化一下：对每个点按照 $S$ 从小到大编号。
::::

::::info[Code]
```cpp
// Problem: AT ABC479 F
// Contest: AtCoder - AtCoder Beginner Contest 479
// URL: https://atcoder.jp/contests/abc479/tasks/abc479_f
// Memory Limit: 1024 MB
// Time Limit: 2000 ms

#include<bits/stdc++.h>
bool Mst;
#define H_dream return 0
#define ll long long
using namespace std;
const int N = 2e5 + 10;
int n;
struct Node{
	int s, t, id;
}a[N];
bool cmp1(Node x, Node y){
	return x.s < y.s;
}
bool cmp2(Node x, Node y){
	return x.t < y.t;
}
struct Tree{
	int t[N<<2];
	void clear(){
		memset(t, 0, sizeof t);
		return ;
	}
	void pushup(int p){
		t[p] = t[p<<1] + t[p<<1|1];
		return ;
	}
	void change(int p, int l, int r, int x, int k){
		if(l == r){
			t[p] += k;
			return ;
		}
		int mid = (l + r) >> 1;
		if(x <= mid) change(p<<1, l, mid, x, k);
		else change(p<<1|1, mid+1, r, x, k);
		pushup(p);
		return ;
	}
	int ask(int p, int l, int r, int x, int y){
		if(l >= x && r <= y) return t[p];
		int mid = (l + r) >> 1;
		int res = 0;
		if(x <= mid) res += ask(p<<1, l, mid, x, y);
		if(y > mid) res += ask(p<<1|1, mid+1, r, x, y);
		return res;
	}
}T;

bool Med;
int main(){
	cerr << "Memory is " << abs((&Med)-(&Mst))/1024.0/1024 << " MB\n";
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	cin >> n;
	for(int i = 1; i <= n; ++i) cin >> a[i].s;
	for(int i = 1; i <= n; ++i) cin >> a[i].t;
	
	sort(a + 1, a + n + 1, cmp1);			//离散化
	for(int i = 1; i <= n; ++i) a[i].id = i;
	sort(a + 1, a + n + 1, cmp2);			//按照T从小到大排序
	
	ll ans = 0;
	for(int i = 1; i <= n; ++i){		//计算每个人被左边的人向右推的位移
		int now = a[i].id;
		int res = T.ask(1, 1, n, now, n);
		a[i].s += res;
		ans += res;				//记录交换的次数
		T.change(1, 1, n, now, 1);
	}
	T.clear();
	for(int i = n; i >= 1; --i){		//计算每个人被右边的人向左推的位移
		int now = a[i].id;
		a[i].s -= T.ask(1, 1, n, 1, now);
		T.change(1, 1, n, now, 1);
	}
	
	//加上每个人自己移动到终点的次数
	for(int i = 1; i <= n; ++i) ans += abs(a[i].s - a[i].t);
	cout << ans;
	
	H_dream;
}
```
::::

## 彩蛋
赛时 40mins 过了 ABCDE，F 1h 拼尽全力无法战胜。

---

### 题解 9：AT_abc479_f [ABC479F] Narrow Passage 题解

- 作者：lucasincyber（UID 867577）
- 发布时间：2026-10-16 10:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j8s5aqhf

[题目传送门](https://www.luogu.com.cn/problem/AT_abc479_f)
## 思路
妙啊。首先考虑一次操作会发生什么。我们发现，一次操作可能是交换两个人的位置，也有可能是交换人和空位。而且每次只有这两种情况。

尝试分别找出这两种操作的下界，因为只能进行这两种操作，而且我们可以不进行任何无意义操作，所以答案下界就是这两个下界之和。人和空位的交换次数下界为 $\sum \limits_{i=1}^nx_i - y_i$，其中 $x_i$ 为从起点到 $i$ 的空位数量，$y_i$ 为从终点到 $i$ 的空位数量。由于一次交换只会对空位数量产生 $\pm 1$ 的贡献，所以下界就是那个东西。而人与人交换的下界就是把 $t$ 作为原本的顺序时，$s$ 逆序对数量，因为每次交换两个人只会减少一个逆序对，所以这一部分的下界就为其逆序对数量。

那么综合一下就可以得出答案的下界。答案下界可以取到是因为每次操作一定是进行这两种操作的其中一种，也可以把选择的那一种的数量减一。
## 代码
```cpp
#include <bits/stdc++.h>
#define int long long
#define lowbit(x) (x & (-x))
using namespace std;

const int N = 2e5 + 5;

int n;

struct node
{
	int s, t, id;
} a[N];

struct BIT
{
	int tr[N];
	void add(int u, int x)
	{
		while (u <= n)
		{
			tr[u] += x;
			u += lowbit(u);
		}
	}
	int query(int u)
	{
		int res = 0;
		while (u > 0)
		{
			res += tr[u];
			u -= lowbit(u);
		}
		return res;
	}
} bit;

bool cmp(node x, node y)
{
	return x.s < y.s;
}

bool cmp2(node x, node y)
{
	return x.t < y.t;
}

signed main()
{
	scanf("%lld", &n);
	for (int i = 1; i <= n; i++)
		scanf("%lld", &a[i].s);
	for (int i = 1; i <= n; i++)
		scanf("%lld", &a[i].t);
	sort(a + 1, a + n + 1, cmp);
	for (int i = 1; i <= n; i++)
		a[i].id = i;
	sort(a + 1, a + n + 1, cmp2);
	int ans = 0;
	for (int i = 1; i <= n; i++)
	{
		ans += abs((a[i].s - a[i].id) - (a[i].t - i)) + (bit.query(n) - bit.query(a[i].id - 1));
		bit.add(a[i].id, 1);
	}
	printf("%lld\n", ans);
	return 0;
}
```

---

### 题解 10：题解：AT_abc479_f [ABC479F] Narrow Passage

- 作者：LittleFoxFairy（UID 1295097）
- 发布时间：2026-10-13 14:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tn79eqn7

怎么全机房有 gunmu 人做出来，还是太吃脑子了。

考虑给数轴上的空位置也看成点，我们叫它空结点。

那么考虑答案由什么构成？

是不是人与人之间发生的交换加上人与空结点之间发生的交换。空结点之间是肯定没有交换的，也就是说它们之间的相对位置不变。

先算人与人之间发生的交换的贡献，如果两个人初始和最终的时候相对位置发生变化，说明两人必然发生交换。答案即为按初始位置排序后，最终位置的逆序对数量，直接树状数组统计即可。

再考虑人与空结点之间的贡献，令 $iS_i,iT_i$ 分别表示按 $S_i,T_i$ 排序之后 $i$ 的位置，那么原来 $i$ 左边的空结点一共有 $S_i - (iS_i - 1)$ 个，最终 $i$ 左边的空结点一共有 $T_i - (iT_i - 1)$ 个。

由于空结点之间的相对位置不重要，所以发生改变的就是相对于 $i$ 结点改变位置的空结点，共有 $| (S_i - iS_i) - (T_i - iT_i) |$ 个。

所以总答案就是两部分加起来，时间复杂度 $O(n \log n)$。

```cpp
#include<bits/stdc++.h>
#define pb push_back
#define eb emplace_back
#define pii pair<int,int>
#define rep(i,a,b) for (int i=(a);i<=(b);i++)
#define Rep(i,a,b) for (int i=(a);i>=(b);i--)
using namespace std;
namespace fast_IO {
    // fast_IO...
} using namespace fast_IO;
typedef long long ll;
const int N=3e5+10;

int n,m,a[N],b[N];
int ap[N],bp[N];
int ia[N],ib[N];
string s;
vector<int> e[N];
namespace BIT {
	int t[N];
	#define lowbit(x) ((x)&(-(x)))
	void upd(int x,int val) {
		while (x<=n) {
			t[x]+=val;
			x+=lowbit(x);
		}
		return ;
	}
	int query(int x) {
		int res=0;
		while (x) {
			res+=t[x];
			x-=lowbit(x);
		}
		return res;
	}
} using namespace BIT;
signed main() {
	cin>>n;
	rep(i,1,n) cin>>a[i];
	rep(i,1,n) cin>>b[i];
	iota(ap+1,ap+n+1,1),iota(bp+1,bp+n+1,1);
	sort(ap+1,ap+n+1,[](int x,int y){return a[x]<a[y];});
	sort(bp+1,bp+n+1,[](int x,int y){return b[x]<b[y];});
	rep(i,1,n) ia[ap[i]]=ib[bp[i]]=i;
	ll res=0;
	rep(i,1,n) res+=abs((a[i]-ia[i])-(b[i]-ib[i]));
	rep(i,1,n) {
		int p=ib[ap[i]];
		res+=i-1-query(p-1),upd(p,1);
	}
	cout<<res<<endl;
	return (0-0);
} 
```

---

### 题解 11：题解：AT_abc479_f [ABC479F] Narrow Passage

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-10-13 09:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/805bm2z5

先离散化。不难求出 $l_i$ 和 $r_i$ 表示对于 $i$ 来说，左侧和右侧分别有多少人必须和他交叉走一次。

也就是说 $i$ 这个人无论如何都会被迫向右移动 $r_i-l_i$ 个单位。我们不妨直接将每个人移动这么多，然后视作接下来不再有干扰，那么直接把当前到目标位置的绝对值之和加起来就好了。

一对被迫移动的代价是 $1$，于是答案再加上 $\sum l_i$（其实就是逆序对数）即可。

复杂度 $O(n\log n)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define MAXN 300005
#define int long long

int n,S[MAXN],T[MAXN],ss[MAXN],scnt,tt[MAXN],tcnt,d[MAXN],id[MAXN];
int tr[MAXN];

inline void add( int x , int k ){ for( ; x <= n ; x += x & -x ) tr[x] += k; }
inline int sum( int x ){ int ret = 0; for( ; x ; x -= x & -x ) ret += tr[x]; return ret; }

inline bool cmp( int x , int y ){ return S[x] < S[y]; }

inline void solve(){
	scanf("%lld",&n);
	//对每个数计算左侧的逆序对和右侧的逆序对？
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&S[i]),ss[++scnt] = S[i],id[i] = i;
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&T[i]),tt[++tcnt] = T[i];
	sort( ss + 1 , ss + scnt + 1 );
	scnt = unique( ss + 1 , ss + scnt + 1 ) - ( ss + 1 );
	sort( tt + 1 , tt + tcnt + 1 );
	tcnt = unique( tt + 1 , tt + tcnt + 1 ) - ( tt + 1 );
	for( int i = 1 ; i <= n ; i ++ ) S[i] = lower_bound( ss + 1 , ss + scnt + 1 , S[i] ) - ss;
	for( int i = 1 ; i <= n ; i ++ ) T[i] = lower_bound( tt + 1 , tt + tcnt + 1 , T[i] ) - tt;
	//计算每个人被左边超的次数，顺便统计逆序对
	sort( id + 1 , id + n + 1 , cmp );
	int ans = 0;
	for( int i = 1 ; i <= n ; i ++ ){
		d[id[i]] += sum( tcnt ) - sum( T[id[i]] );
		ans += d[id[i]];
		// cerr << d[id[i]] << "\n";
		add( T[id[i]] , 1 );
	}
	for( int i = 1 ; i <= n ; i ++ ) tr[i] = 0;
	//计算每个人被右边超的次数
	for( int i = n ; i >= 1 ; i -- ){
		d[id[i]] -= sum( T[id[i]] - 1 );
		add( T[id[i]] , 1 );
	}
	// cerr << ans << "\n";
	for( int i = 1 ; i <= n ; i ++ ){
		// cerr << i << " " << d[i] << "\n";
		ans += abs( ss[S[i]] - d[i] - tt[T[i]] );
	}
	printf("%lld\n",ans);
}

signed main(){
	solve();
	return 0;
}
```
::::

---

