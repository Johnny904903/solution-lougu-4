# AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 线段树, ST 表
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc207_c

## 题目描述

给你一个长度为 $N$ 的整数序列 $A=(A_1, A_2, \cdots, A_N)$。Snuke 希望将 $A$ 变为单调不降序列。

他可以进行以下操作零次或多次：

- 选择 $A$ 的两个相邻元素，
- 删除这两个元素，在原位置插入它们的按位 $\mathrm{OR}$ 运算结果。

请你求出，经过若干次操作后，当 $A$ 已经是单调不降序列时，$A$ 的最大可能长度是多少。

什么是按位 $\mathrm{OR}$？非负整数 $A$ 与 $B$ 的按位 $\mathrm{OR}$ 运算 $A\ \mathrm{OR}\ B$ 定义如下：

- 当 $A\ \mathrm{OR}\ B$ 用二进制表示时，$2^k$ 位上的数字（$k \geq 0$）如果 $A$ 和 $B$ 的 $2^k$ 位至少有一个为 $1$，则为 $1$，否则为 $0$。

例如，$3\ \mathrm{OR}\ 5 = 7$（二进制表示为：$011\ \mathrm{OR}\ 101 = 111$）。

什么是单调不降序列？若序列 $a=(a_1, a_2, \cdots, a_n)$ 满足 $a_1 \le a_2 \le \ldots \le a_n$，则称之为单调不降序列。

## 输入格式

输入从标准输入读入，格式如下：

> $N\ A_1\ A_2\ \ldots\ A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3
3 1 2
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4
4 1 2 3
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
20
105327673 847116534 928167271 478716741 244808645 744985167 772409400 950055714 32441819 24475691 74630537 632066724 170250355 937572655 791196964 469960355 264764288 1061830134 183233398 643628719
```

### 样例输出 #3

```text
7
```

## 提示

### 样例解释 1

- 如果第一次操作选择第 $1$ 个和第 $2$ 个元素，则 $A=(3,2)$，此时 $A$ 不是单调不降序列。
- 如果第一次操作选择第 $2$ 个和第 $3$ 个元素，则 $A=(3,3)$，此时 $A$ 是单调不降序列。

### 数据范围

- $1 \le N \le 2 \times 10^5$
- $1 \le A_i < 2^{30}$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 作者：ZnPdCo（UID 560700）
- 发布时间：2025-10-07 21:09
- 点赞：19
- 原文链接：https://www.luogu.com.cn/article/7vm7bgzn

来点简单好写做法。

考虑维护 $g_i$ 表示 $1\sim i$ 的最多段数，$f_i$ 表示在将 $1\sim i$ 划分为最多段的情况下，最后一段最小能是多少。

从小到大扫描 $i$，设 $t_{j}$ 表示 $a_j\operatorname{or}a_{j+1}\operatorname{or}\cdots\operatorname{or} a_i$ 的值。这个可以每次将 $j$ 从大到小枚举暴力更新直到 $t_j$ 的值不变，那么此时比 $j$ 更前的 $t_j$ 显然也不会变了，因为一个数最多只能被更新 $\log A$ 次，所以均摊下来暴力的复杂度是正确的。

我们现在要划分一个段 $[x,i]$，转移就是 $f_i\gets t_x,g_i\gets g_{x-1}+1$。考虑贪心找到这个 $x$，显然是选择一个最大的转移点 $x$ 满足 $f_{x-1}\le t_x$ 是最优的，因为 $g_x$ 具有单调性，$x$ 越大，$g$ 越大，同时 $t_x$ 越小，所以贪心是对的。

$x$ 可以在每次更新 $t_j$ 时去更新，所以复杂度也是对的。

综上，复杂度 $O(n\log A)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int N = 200010;
int n, a[N], f[N], g[N], t[N];
int main() {
    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }
    int x = 1;
    for (int i = 1; i <= n; i++) {
        for (int j = i; j >= 1; j--) {
            if ((t[j] | a[i]) == t[j]) break;
            t[j] |= a[i];
            if (f[j - 1] <= t[j]) x = max(x, j);
        }
        f[i] = t[x];
        g[i] = g[x - 1] + 1;
    }
    cout << g[n] << endl;
}
```

---

### 题解 2：题解：AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-10-07 22:00
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/pfsf8z6o

注意到官方题解的状态很蠢，因为我们有这样一个结论：划分的段数越多，最后一段的或和最小。因此官方题解第二个 $\log V$ 是不必要的。

我们设 $f_{i}$ 表示 $[1,i]$ 划分出最长段数，$g_i$ 表示段数最长的前提下，最后一段的或和最小是多少。

这个转移发现，如果我们是枚举右端点 $i$，枚举左端点 $j$，判断 $[j,i]$ 是否合法，其实很困难。因为我们需要知道 $g_{j-1}$ 和 $[j,i]$ 的或和。

但是我们改成，枚举左端点 $i$，枚举右端点 $j$，$(f_{i-1},g_{i-1})$ 转移到 $(f_j,g_j)$，就很简单了。它的本质是，$i\to j$ 的 $j$ 是一段区间，但是 $j\gets i$ 的 $j$ 不是一段区间。

因此我们只需要维护一个 ST 表表示区间内的或和。然后二分 / 倍增出第一个满足 $\operatorname{OR}(i,j)\geq g_i$ 的 $j$，则 $[j,n]$ 都可以从 $i$ 转移。这个把标记打在 $j$ 上，然后慢慢转移到 $j+1$ 即可。

时间复杂度 $\mathcal O(n\log n)$。

---

### 题解 3：题解：AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 作者：FS_NEO（UID 537654）
- 发布时间：2025-11-15 22:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/pxoezngd

第一次切 AT *2400，纪念。~~你说的对但是多一只 log 过题不算过题。~~

***

设 $f_{i,j}$ 表示操作到第 $i$ 位，目前最后一个数是 $j$ 的最大答案，容易得到转移。注意到对于同一个 $i$ 的所有 $[i,j]$ 区间异或起来答案数量只有 $\log V$ 种，我们将这些区间大力二分找出来，差分维护转移，枚举到 $i$ 的时候还原出 $f_i$ 数组就行。

时间复杂度 $O(n \log^2 V)$，细节见代码。

```cpp
/*

		2025.11.14

  * Happy Zenith Noises *

*/
#include<bits/stdc++.h>
#define fi first
#define se second
#define pb push_back
#define RG register
using namespace std;
typedef pair<int,int>P;
typedef pair<int,P>PP;
const int MAXN=200005,inf=0x3f3f3f3f;
int n,ans=1,cnt;
int f[MAXN][55],a[MAXN],lg2[MAXN];
int st[MAXN][25];
vector<int>fr[MAXN],to[MAXN];
vector<PP>g[MAXN];
unordered_map<int,multiset<int,greater<int> > >orz;
inline int gt(int l,int r){int t=lg2[r-l+1];return st[l][t]|st[r-(1<<t)+1][t];}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	cin>>n;memset(f,-0x3f,sizeof(f));
	lg2[1]=0;
	for(int i=2;i<MAXN;i++)lg2[i]=lg2[i/2]+1;
	for(int i=1;i<=n;i++)cin>>a[i],st[i][0]=a[i];
	for(int i=1;i<=20;i++)for(int j=1;j+(1<<i)-1<=n;j++)st[j][i]=st[j][i-1]|st[j+(1<<i-1)][i-1];
	for(int i=1;i<=n;i++){
		int x=i-1;to[i].pb(i-1);
		while(x<n){
			int l=x+1,r=n;
			while(l<r){
				int mid=(l+r+1)>>1;
				if(gt(i,mid)==gt(i,x+1))l=mid;
				else r=mid-1;
			}
			x=l;to[i].pb(x);
		}
		x=i+1;fr[i].pb(0);
		while(x>1){
			int l=1,r=x-1;
			while(l<r){
				int mid=(l+r)>>1;
				if(gt(mid,i)==gt(x-1,i))r=mid;
				else l=mid+1;
			}
			fr[i].pb(gt(x-1,i));x=l;
		}
	}
	f[0][0]=0;fr[0].pb(0);
	for(int i=0;i<=n;i++){
		for(auto j:g[i]){
			if(j.fi==1)orz[j.se.fi].insert(j.se.se);
			else orz[j.se.fi].erase(orz[j.se.fi].find(j.se.se));
		}
		for(int j=1;j<fr[i].size();j++)if(orz[fr[i][j]].size())f[i][j]=(*(orz[fr[i][j]].begin()));
		if(i==n)break;
		for(int j=1;j<to[i+1].size();j++){
			int tf=-inf,tmp=gt(i+1,to[i+1][j]);
			for(int _=0;_<fr[i].size();_++)if(fr[i][_]<=tmp)tf=max(tf,f[i][_]);
			if(tf>=0)g[to[i+1][j-1]+1].pb({1,{tmp,tf+1}}),g[to[i+1][j]+1].pb({0,{tmp,tf+1}});
		}
	}
	for(int i=1;i<=40;i++)ans=max(ans,f[n][i]);
	cout<<ans;
	return 0;
}
```

---

### 题解 4：题解：AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 作者：zyn0309（UID 864310）
- 发布时间：2025-10-22 09:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5zeux1a2

[题目传送门](https://www.luogu.com.cn/problem/AT_arc207_c)
## 思路
首先根据按位或的性质有一个 trick，固定一个端点的区间按位或只有 $O(\log V)$ 种，因为每个二进制位只会变化一次。

然后我们可以固定右端点，二分出对于每个右端点的 $O(\log V)$ 个值域连续段，中间随便拿个什么东西维护静态区间或。笔者比较愚蠢，写的时候忘了按位或有幂等性，使用了猫树，其实直接 st 表就可以支持 $O(1)$ 查询了。

然后把连续段拍下来之后按权值大小排一遍，线段树维护单点修区间最大值就做完了。

时间复杂度 $O(n \log n \log V)$，空间复杂度 $O(n \log n + n \log V)$。
## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=262150;
#define pii  pair<int,int> 
#define mk make_pair
#define pb emplace_back
int n,a[N],val[20][N],ans=1,LOG[2*N];
#define pos(u) (n+u-1)
#define lson(u) (u<<1)
#define rson(u) (u<<1|1)
inline void solve(int u,int l,int r,int dep){
	if(l==r){
	  val[dep][l]=a[l];
	  return;
	}
	if(u&1){
	  val[dep][l]=a[l];
	  for(int i=l+1;i<=r;++i)
		val[dep][i]=(val[dep][i-1]|a[i]);
	}
	else{
	  val[dep][r]=a[r];
	  for(int i=r-1;i>=l;--i)
	  	val[dep][i]=(val[dep][i+1]|a[i]);
	}
	int mid=(l+r)>>1;
	solve(lson(u),l,mid,dep+1),solve(rson(u),mid+1,r,dep+1);
}
inline int getval(int l,int r){
	if(l>r)return 0;
	if(l==r)return a[l];
	int lca=pos(l)>>(LOG[pos(l)^pos(r)]+1);
	return val[LOG[lca]+1][l]|val[LOG[lca]+1][r];
}
struct node{
	int l,r,pos,val;
	inline node(int a=0,int b=0,int c=0,int d=0){l=a,r=b,pos=c,val=d;}
};
inline bool operator < (node a,node b){
	if(a.val!=b.val)return a.val<b.val;
	else return a.pos<b.pos;
}
struct tree{
	int l,r,ma;
}t[4*N];
inline void push_up(int u){t[u].ma=max(t[lson(u)].ma,t[rson(u)].ma);}
inline void build(int u,int l,int r){
	t[u].l=l;
	t[u].r=r;
	if(l==r){
	  if(l!=1)t[u].ma=-2e9;
	  return;
	}
	int mid=(l+r)>>1;
	build(lson(u),l,mid);
	build(rson(u),mid+1,r);
	push_up(u);
}
inline void update(int u,int x,int val){
	if(t[u].l==t[u].r){
	  t[u].ma=max(t[u].ma,val);
	  return;
	}
	int mid=(t[u].l+t[u].r)>>1;
	if(x<=mid)update(lson(u),x,val);
	else update(rson(u),x,val);
	push_up(u); 
}
inline int query(int u,int l,int r){
	if(l<=t[u].l&&t[u].r<=r)return t[u].ma;
	int mid=(t[u].l+t[u].r)>>1,val=-2e9;
	if(l<=mid)val=query(lson(u),l,r);
	if(r>mid)val=max(val,query(rson(u),l,r));
	return val;
}
signed main(){
	cin>>n;
	for(int i=1;i<=n;++i)cin>>a[i];
	int limit=2;
	while(limit<n)limit<<=1;
	n=limit;
	solve(1,1,n,0);
	LOG[1]=0;
	for(int i=2;i<=pos(n);++i){
	  LOG[i]=LOG[i-1];
	  if((1<<(LOG[i]+1))<=i)++LOG[i];
	}
	vector<node>v;
	for(int i=1;i<=n;++i){
	  for(int j=i;j>=1;--j){
		int l=1,r=j,val=getval(j,i);
		while(l<=r){
		  int mid=(l+r)>>1;
		  if(getval(mid,i)==val)r=mid-1;
		  else l=mid+1;
		}
		++r;
		v.pb(node(r,j,i,getval(j,i)));
		j=r;
	  }
	}
	sort(v.begin(),v.end());
	build(1,1,n); 
	for(node p:v){
	  int val=query(1,p.l,p.r)+1;
	  ans=max(ans,val);
	  if(p.pos!=n)update(1,p.pos+1,val);
	}
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 5：arc207_c の题解

- 作者：aaron0919（UID 818165）
- 发布时间：2025-10-06 11:55
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/59csjn3e

又是随机化。

显然的 $O(N^2)$ dp，就是记录前 $i$ 个数最多能保留多少，再尽可能让最后一个数小。

你打个转移的表，发现很优美。

:::info[自己跑吧。]
```cpp
    for (int i = 1; i <= n; ++i)
    {
        for (int j = 0; j < i; ++j)
        {
            int k = st(j + 1, i);
            if (f[j][1] <= k)
            {
                if (f[j][0] + 1 == f[i][0])
                {
                    if (k < f[i][1])
                    {
                        f[i][1] = k;
                    }
                }
                if (f[j][0] + 1 > f[i][0])
                {
                    f[i][0] = f[j][0] + 1;
                    f[i][1] = k;
                }
            }
        }
        cerr << f[i][0] << ' ';
        for (int j = 0; j < i; ++j)
        {
            int k = st(j + 1, i);
            if (f[j][0] + 1 == f[i][0] && k == f[i][1])
            {
                cerr << j << '\n';
                break;
            }
        }
    }
```

样例三：

```
1 0
2 1
3 2
3 2
3 2
4 3
4 3
4 3
5 6
5 6
5 6
5 6
5 6
6 9
6 9
6 9
6 9
6 9
6 9
7 14
```
:::

你猜他有单调性（但没有），打了个二分，发现只 WA 了六个点，很有前途。

于是多跑几次随机二分即可。

:::info[Code.]
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
#define int ll

const int N = 1e6 + 10;
const int INF = 1e18;
const int MOD = 998244353;
using it2 = array<int, 2>;

struct XorShift64Star
{
    unsigned long long s = 88172645463325252ull;
    unsigned long long operator()() { return s ^= s >> 12, s ^= s << 25, s ^= s >> 27, s * 2685821657736338717ull; }
    long long operator()(long long l, long long r) { return (*this)() % (r - l + 1) + l; }
} rnd;

constexpr int LG = 20;
struct ST
{
    int f[LG][N];
    int (*Op)(const int &, const int &);
    ST(int (*op)(const int &, const int &)) : Op(op) {}
    void init(int x[N], int len)
    {
        copy(x, x + len + 2, f[0]);
        for (int j = 1; j < LG; ++j)
        {
            for (int i = 1; i + (1 << j) - 1 <= len; ++i)
            {
                f[j][i] = Op(f[j - 1][i], f[j - 1][i + (1 << (j - 1))]);
            }
        }
    }
    int operator()(int l, int r)
    {
        int k = __lg(r - l + 1);
        return Op(f[k][l], f[k][r - (1 << k) + 1]);
    }
};
int OR(const int &a, const int &b) { return a | b; }
ST st(OR);

int n;
int a[N], f[N][2];

signed main()
{
    cin.tie(0)->sync_with_stdio(false), cout.setf(ios::fixed), cout.precision(10);

    cin >> n;
    for (int i = 1; i <= n; ++i)
    {
        cin >> a[i], f[i][1] = INF;
    }
    st.init(a, n);
    for (int i = 1; i <= n; ++i)
    {
        for (int _ = 0; _ < 30; ++_)
        {
            int l = 0, r = i - 1, j, k;
            while (l <= r)
            {
                int mid = rnd(l, r);
                if (f[mid][1] <= st(mid + 1, i))
                {
                    l = mid + 1;
                    j = mid;
                }
                else
                {
                    r = mid - 1;
                }
            }
            k = st(j + 1, i);
            if (f[j][1] <= k)
            {
                if (f[j][0] + 1 == f[i][0])
                {
                    if (k < f[i][1])
                    {
                        f[i][1] = k;
                    }
                }
                if (f[j][0] + 1 > f[i][0])
                {
                    f[i][0] = f[j][0] + 1;
                    f[i][1] = k;
                }
            }
        }
    }
    cout << f[n][0] << '\n';

    return 0;
}
```
:::

---

### 题解 6：题解：AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 作者：SMHBD_（UID 1878774）
- 发布时间：2026-07-04 19:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/azdzwjaz

[题](https://www.luogu.com.cn/problem/AT_arc207_c)

[更好的食用体验？](https://www.cnblogs.com/zhangxinagrui/p/21090679)

我的做法其实相当于是官解的一个优化（我认为），复杂度 $O(n\log mxa)$（$mxa$ 表示 $a$ 的最大值）。而且它不需要一些复杂的证明（如证明「对于一段序列，将其划分的段数越多，最后一段的或值越小」，~~尽管这个我现在还没证出来~~）。整体应该比较好理解、好写，不需要数据结构。

# solution
我们先考虑暴力，定义 $d_{i,j}$ 表示前 $i$ 个数，最后一段的或值为 $j$，最多能划分多少段。定义 $s_j$ 表示对于当前枚举的 $i$，$j$ 到 $i$ 的或值。我们可以暴力枚举当前状态和转移状态，即

$$d_{i,s_j}=\max\sum_{k=0}^{s_j}d_{j-1,k}+1$$

复杂度是 $O(n^2mxa)$ 的。

可是，我们发现，在枚举到 $i$ 时，对于 $s_1\sim s_i$，其最多只有 $\log mxa$ 种可能。因为考虑 $s_j$ 变到 $s_{j-1}$，这两个数不一样，当且仅当 $s_j$ 的二进制里有至少一位变成了 $1$。而从 $1$ 变到 $mxa$ 最多只有 $\log mxa$ 个这样的 $s_j$ 和 $s_{j-1}$，也就说明一开始的结论成立。

那也就说明，对于一个 $i$，最多有 $\log mxa$ 个 $d_{i,j}$ 是有值的，其他全是负无穷，不能 DP。所以我们在确定了 $i$ 和 $j$ 后，只需要再在 $j$ 位枚举 $\log mxa$ 次。这时整体复杂度变成了 $O(n^2\log mxa)$。

可是剩下一个 $n$ 重循环要怎么去掉呢？我们定义 $p_j$ 表示 $\max\sum_{k=0}^{s_j}d_{j-1,k}$，这其实就是之前公式里 $\log mxa$ 的那一重循环求的值，也就是每一位 $j$ 对 $i$ 的贡献。我们发现，$i$ 变大时，不一定所有 $s_j$ 都跟着改变，对于不变的那些位 $j$，它的 $p_j$ 是不变的。于是我们考虑减少重复计算。

我们在线维护 $s_j$ 和 $p_j$ 的值。$i$ 每往后移一位，我们直接暴力从 $i$ 开始往前枚举更新 $s_j$ 和 $p_j$，一但枚举到了一个 $s_j$ 没有变化，就停止。因为在这前面的 $s_j$ 都显然不会再有变化了。和之前那个结论差不多，每个 $s_j$ 最多会被修改 $\log mxa$ 次，所以整体复杂度是 $O(n\log mxa)$ 的。

至于怎么更新 DP 值，对于那些 $s_j$ 没有被修改的部分，$d_{i,s_j}$ 的值其实是和 $d_{i-1,s_j}$ 一样的，这一部分并不需要重新求。所以我们可以在更新 $p_j$ 的时候，同步把 $i$ 和 $i-1$ 不一样的 DP 值修改了。至于具体实现，我把 DP 数组当成了一个栈来处理，还有一个辅助栈，具体见代码。

至此，完工！整体复杂度 $O(n\log mxaa)$。
# code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int inf=1e9;
const int maxn=2e5+5;
int n,a[maxn],s[maxn],p[maxn],k=-inf,ans;
struct xxx
{
    int x,y;
    //x表示或值，y表示段数
    //x从大到小（一个栈，栈顶最小）
};
vector<xxx> d[maxn],f;
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        cin>>a[i];
        p[i]=-inf;
    }
    for(int i=1;i<=n;i++)
    {
        int j=i;
        for(;j>=1&&(s[j]|a[i])!=s[j];j--)//更新s和p
        {
            s[j]|=a[i];
            while(!d[j-1].empty()&&d[j-1].back().x<=s[j])
            p[j-1]=max(p[j-1],d[j-1].back().y),d[j-1].pop_back();
        }
        //此时的j停在s没有变的最后一位
        while(!f.empty()&&f.back().x!=s[j])f.pop_back();//把变化了s的部分删除
        if(s[j]==s[j+1])k=f.back().y,f.pop_back();//注意特判
        for(j++;j<=i;j++)//更新「变化了s的部分」的DP值
        {
            k=max(k,p[j-1]+1);
            if(s[j+1]!=s[j])
            f.push_back({s[j],k}),k=-inf;
        }
        for(xxx o:f)d[i].push_back(o);//返还到DP数组
    }
    for(xxx o:f)ans=max(ans,o.y);
    cout<<ans;
}
/*
!(^w^)?
*/
```

---

### 题解 7：题解：AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 作者：Louis_lxy（UID 1203411）
- 发布时间：2025-12-02 12:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z1z4xvxk

题目要求的就是一个序列 $A=\{(l,r)\}$。

我们记 $w(l,r)=\bigvee_{i=l}^r a_i$，则 $A$ 需要满足 $w(l_i,r_i)\le w(l_{i+1},r_{i+1})$，且 $r_i+1=l_{i+1}$。

我们猜测一个结论，对于一个前缀 $a[1,i]$，一个划分区间更多的方案不劣于划分区间更少的方案。

于是我们考虑定义 $f_i$ 表示 $a[1,i]$ 的答案，然后记 $g_i$ 表示转移给 $f_i$ 的最后一个划分区间的或和的最小值，考虑转移，我们将证明用这两个变量刻画的划分是最优的。

:::info[Proof]{open}
我们发现，由于最多能划分的数量是单调不降的，所以转移的时候只需要转移最后一个能转移的点即可。于是自然这样最优。
:::

但是我们发现，填表的时候，转移的点是散点，不好做，于是转为刷表。

---

### 题解 8：ARC207C 题解

- 作者：xiaofu15191（UID 242317）
- 发布时间：2025-10-06 11:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bfnmi0nq

啊我场切 $*2400$ 的题目了？

乱搞做法。

题目等价于任意次将若干个连续元素合成它们的按位或值，求合成后使序列不降的最大序列长度。

考虑一个不太寻常的 $O(n^2)$ DP。设 $f_{i,0}$ 表示原序列中前 $i$ 项的答案，$f_{i,1}=j$ 表示当前状态从 $f_{j,0/1}$ 转移而来。用 ST 表维护区间或，这个 DP 很好实现。

现在我们需要优化。这个转移方式**大体上满足单调性但不完全满足**。如果直接二分会 WA 6 个点。于是我在 $j \in [0,i-1]$ 中随机了 $200$ 个 $j$ 来转移。然后就过了。

赛后我发现随机大约 $20$ 个 $j$ 就可以通过。好像是因为如下性质导致错误率很低：

> 对于一个 $i$，序列 $num$ 的第 $j$ 至 $i$ 项的本质不同的按位或值只有 $\log V$ 种。其中 $j<i$。
 
> 证明：
>
> 定义对于每个 $j \leq i$，令 $A_j = OR(j, i) = num_j \lor num_{j+1} \lor \dots \lor num_i$。我们需要研究序列 $A_1, A_2, \dots, A_i$ 中不同值的数量。
>
> 首先，注意到当 $j$ 增加时，$A_j$ 是单调不增的。这是因为当 $j$ 增加时，集合 $\{num_j, num_{j+1}, \dots, num_i\}$ 缩小，因此按位或值可能减少某些位，但不会增加任何位。
>
> 其次，考虑 $A_j$ 的变化。$A_j$ 最多有 $\log V$ 位。当 $A_j > A_{j+1}$ 时，意味着至少有一个位从 $A_j$ 中的 $1$ 变为 $A_{j+1}$ 中的 $0$。而且，一旦某个位在 $A_j$ 中变为 $0$，对于所有 $k \geq j$，该位在 $A_k$ 中保持为 $0$，因为集合进一步缩小。因此，每个位最多只能从 $1$ 变为 $0$ 一次。
>
> 由于最多有 $\log V$ 个位，序列 $A_j$ 最多变化 $\log V$ 次。因此，不同的 $A_j$ 值的数量最多为 $\log V + 1$。

[代码](https://atcoder.jp/contests/arc207/submissions/69908164)。

---

证明部分由 AI 辅助生成并由我润色。

---

### 题解 9：题解：AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 作者：highkj（UID 381053）
- 发布时间：2025-10-08 15:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ifihm98v

# 前言
这勾史学校停课，直接快把我送走了，赛后看了下这场好像不是很难。
# 思路
感觉这个 trick 已经烂大街了，对于固定右端点的区间或只有 $\log{V}$ 个，那么这个题就考虑定义 $f_{i,j}$ 表示对于 $1\sim i$ 最后一个值是 $j$ 的最大能保留的长度，然后我们发现固定了右端点 $i$ 所以 $j$ 只有 $30$ 个位置有值，考虑转移直接枚举一个 $lst$ 然后在枚举一个 $k$ 即可，这样时间复杂度肯定炸了，考虑优化。

我们发现对于每一个段 $l\sim r$ 假设这个段中所有点到 $i$ 的或都是一样的，那么我们就需要求出 $l\sim r$ 中每一个 $i$ 的 $\max(f_{lst,k}),k\leq (a_{r+1} \mid \dots \mid a_i)$，我们发现这样的段数不会超过 $30$ 个所以考虑对于每一个段都维护一棵 $g_j$ 的线段树其中 $g_j=\max(f_{i,j})$，然后每次我们拓展右端点时涉及到合并段直接线段树合并即可，注意这个题要垃圾回收不然空间炸了。
# 代码
细节见代码，虽然能保证正确性但是被随机化吊起来打。
```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
#include <ext/rope>
using namespace __gnu_pbds;
using namespace std;
#define pb push_back
#define rep(i,x,y) for(register int i=x;i<=y;i++)
#define rep1(i,x,y) for(register int i=x;i>=y;--i)
#define fire signed
#define il inline
template<class T> il void print(T x) {
	if(x<0) printf("-"),x=-x;
	if (x > 9) print(x / 10);
	putchar(x % 10 + '0');
}
template<class T> il void in(T &x) {
    x = 0; char ch = getchar();
    int f = 1;
    while (ch < '0' || ch > '9') {if(ch=='-') f = -1; ch = getchar(); }
    while (ch >= '0' && ch <= '9') { x = (x << 3) + (x << 1) + (ch ^ 48); ch = getchar(); }
    x *= f;
}
int T=1;
const int N=2e5+10,M=(1<<30);
struct node{
	int l,r;
	int mx;
}tr[N*30*10];
vector<int>rb;
int rt[N],fa[N],l[N],r[N],a[N],idx;
void up(int x) {
	tr[x].mx=max(tr[tr[x].l].mx,tr[tr[x].r].mx);
}
const int inf=1e9;
void modify(int &u,int l,int r,int x,int k) {
	if(!u) {
		if(rb.size()) {
			u=rb.back();
			tr[u].l=tr[u].r=false;
			rb.pop_back();
		}else u=++idx;
		tr[u].mx=-inf;
	}
	if(l==r) {
		tr[u].mx=max(tr[u].mx,k);
		return;
	}
	int mid=l+r>>1;
	if(mid>=x) modify(tr[u].l,l,mid,x,k);
	else modify(tr[u].r,mid+1,r,x,k);
	up(u);
}
int Ans(int u,int l,int r,int x) {
	if(!u) return -inf;
	if(l==r) return tr[u].mx;
	int mid=l+r>>1;
	if(mid>=x) return Ans(tr[u].l,l,mid,x);
	return max(Ans(tr[u].r,mid+1,r,x),tr[tr[u].l].mx);
}
int merge(int x,int y,int l,int r) {
	if(!x||!y) return x+y;
	if(l==r) {
		tr[x].mx=max(tr[x].mx,tr[y].mx);
		rb.pb(y);
		return x;
	}
	int mid=l+r>>1;
	rb.pb(y);
	tr[x].l=merge(tr[x].l,tr[y].l,l,mid);
	tr[x].r=merge(tr[x].r,tr[y].r,mid+1,r);
	up(x);
	return x;
}
int f[N][20],lg[N];
int Ans(int l,int r) {
	int len=lg[r-l+1];
	return (f[l][len]|f[r-(1<<len)+1][len]);
}
int find(int x) {
	return x==fa[x]?x:fa[x]=find(fa[x]);
}
int n;
void solve() {
	in(n);
	tr[0].mx=-inf;
	rep(i,1,n) in(a[i]),f[i][0]=a[i];
	rep(i,2,n) lg[i]=lg[i>>1]+1;
	rep(j,1,lg[n]) {
		rep(i,1,n-(1<<j)+1) {
			f[i][j]=(f[i][j-1]|f[i+(1<<j-1)][j-1]);
		}
	}
	rep(i,1,n) {
		fa[i]=i,l[i]=r[i]=i;
	}
	modify(rt[1],1,M,a[1],1);
	rep(i,2,n) {
		int lst=find(i-1);
		vector<pair<int,int>>ve;
		while(true) {
			lst=find(lst);
			int now=Ans(r[lst]+1,i);
			int dis=Ans(rt[lst],1,M,now);
			modify(rt[i],1,M,now,dis+1);
			if(!lst) break;
			ve.pb({lst,now});
			lst=l[lst]-1;
		}
		int sum=Ans(1,i);
		modify(rt[i],1,M,sum,1);
		reverse(ve.begin(),ve.end());
		int len=ve.size();
		len--;
		rep(j,0,len-1) {
			if(ve[j].second==ve[j+1].second) {
				int itx=ve[j].first,ity=ve[j+1].first;
				rt[ity]=merge(rt[find(ve[j].first)],rt[find(ve[j+1].first)],1,M);
				fa[itx]=ity;
				l[ity]=l[itx];
			}
		}
	}
	printf("%d\n",Ans(rt[find(n)],1,M,M));
}
fire main() {
	while(T--) {
		solve();
	}
	return false;
}
```

---

### 题解 10：题解：AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 作者：biyi_mouse（UID 574849）
- 发布时间：2025-12-15 19:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ib8qn4l6

最终序列的每个数对应原始序列的一段。

令 $f_i$ 为最多分为几段，$g_i$ 为最小的最后一位数，$s_j$ 为 $j \sim i$ 的异或和。

一个 trick 是暴力更新 $s$ 的复杂度是 $O(n\log V)$，因为实际上每个数最多被更新 $\log V$ 遍，我们每次从右往左更新到不能更新就直接退出复杂度是对的。

然后考虑 DP 部分，显然有 $f_i = \underset{s_{j + 1} \geq g_j}{\max}\{f_j\} + 1$。由于 $f$ 单调递增，$s$ 单调递减，所以对于 $g_i$ 来说一定是从最靠右的满足 $s_{j + 1} \geq g_j$ 更新。我们在更新 $s$ 的过程中维护这个位置即可。

[Code](https://atcoder.jp/contests/arc207/submissions/71744865)

---

### 题解 11：ARC207C

- 作者：Register_int（UID 406941）
- 发布时间：2025-10-05 23:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qbtc7j6m

显然可以转化为：划分成若干段，要满足每一段的按位或和不减，求最大段数。直接大力设 $dp_i$ 表示前 $i$ 个数划分的最大段数，考虑如何转移。

设转移 $[w,k,l,r]$ 表示：从 $dp_{k-1}$ 转移到 $dp_{l\sim r}$，新增的这一段权值为 $w$。根据按位或的性质这种转移只有 $\mathcal{O}(n\log V)$ 种。预处理出所有转移后按 $w$ 从小到大排序，用线段树维护单点查询区间取 $\max$ 进行转移即可。时间复杂度 $\mathcal{O}(n\log n\log V)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;
typedef unsigned uint;

const int MAXN = 2e5 + 10;
const int inf = 0x3f3f3f3f;

int n, a[MAXN], f[19][MAXN], v[MAXN << 2], t[MAXN << 2];

inline void upd(int p, int x) { v[p] = max(v[p], x), t[p] = max(t[p], x); }
inline void pushup(int p) { v[p] = max(v[p << 1], v[p << 1 | 1]); }
inline void pushdown(int p) { if (t[p] > -inf) upd(p << 1, t[p]), upd(p << 1 | 1, t[p]), t[p] = -inf; }

void modify(int ql, int qr, int x, int l = 1, int r = n, int p = 1) {
	if (ql <= l && r <= qr) return upd(p, x);
	int mid = l + r >> 1; pushdown(p);
	if (ql <= mid) modify(ql, qr, x, l, mid, p << 1);
	if (qr > mid) modify(ql, qr, x, mid + 1, r, p << 1 | 1); pushup(p);
}

int ask(int k, int l = 1, int r = n, int p = 1) {
	if (l == r) return v[p];
	int mid = l + r >> 1; pushdown(p);
	if (k <= mid) return ask(k, l, mid, p << 1);
	return ask(k, mid + 1, r, p << 1 | 1);
}

inline 
int calc(int l, int r) {
	int k = __lg(r - l + 1);
	return f[k][l] | f[k][r - (1 << k) + 1];
}

vector<tuple<int, int, int, int>> tmp;

int main() {
	scanf("%d", &n);
	for (int i = 1; i <= n << 2; i++) v[i] = t[i] = -inf;
	for (int i = 1; i <= n; i++) scanf("%d", &a[i]), f[0][i] = a[i];
	for (int i = 1; i <= __lg(n); i++) {
		for (int j = 1; j + (1 << i) - 1 <= n; j++) {
			f[i][j] = f[i - 1][j] | f[i - 1][j + (1 << i - 1)];
		}
	}
	for (int i = 1; i <= n; i++) {
		for (int j = i; j <= n; ) {
			int l = j, r = n, mid, x = calc(i, j);
			for (; l < r; ) {
				mid = l + r + 1 >> 1;
				if (calc(i, mid) == x) l = mid;
				else r = mid - 1;
			}
			tmp.emplace_back(x, i, j, l), j = l + 1;
		}
	}
	sort(tmp.begin(), tmp.end());
	for (auto p : tmp) {
		int x = get<1>(p) == 1 ? 1 : ask(get<1>(p) - 1) + 1;
		modify(get<2>(p), get<3>(p), x);
	}
	printf("%d", ask(n));
}
```

---

### 题解 12：题解：AT_arc207_c [ARC207C] Combine to Make Non-decreasing

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-10-09 10:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ywq6k9fm

题目相当于，把原来的序列划分成若干段，每一段的或是不下降的，最大化段数。

考虑段的或，一共只有 $n\log n$ 种值（经典）。

设 $f_x$ 为 $1\sim i$，现在最后一段权值是 $x$，的最大段数。

考虑加入 $a_{i+1}$。有两种：

- $a_{i+1}$ 加入上一个段尾。直接或上，转移。

- 以 $l=i+1$ 开一个新的段，要求新的段的结尾 $r$，满足 $l\sim r$ 的或更大。

直接枚举 $r$ 是不行的，但是发现有第一种转移，找到一个最小的 $r$ 就可以转移到其他的。那么二分+ST 表就可以，复杂度两个 $\log$。

---

