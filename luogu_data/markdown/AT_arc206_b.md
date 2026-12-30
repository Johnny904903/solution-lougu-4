# AT_arc206_b [ARC206B] Slime Swap

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 二分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc206_b

## 题目描述

有 $N$ 个史莱姆排成一排。从左到右第 $i$ 个史莱姆的大小是 $P_i$，颜色是 $C_i$。这里，所有史莱姆的大小均互不相同。

当满足如下条件时，一段史莱姆序列被称为优秀序列：

- 通过多次交换**颜色不同**的相邻史莱姆的位置，可以将所有史莱姆按大小升序排列。

为了使史莱姆序列成为优秀序列，你可以进行如下操作若干次（也可以一次都不做）：

- 选择一个史莱姆，将其颜色更改为 $1$ 到 $N$ 之间的任意整数。该操作的花费为 $x$，其中 $x$ 是该史莱姆在操作前的颜色。

请你求出，使该序列成为优秀序列所需的最小总花费。

## 输入格式

输入由标准输入给出，格式如下：

> $N$   $P_1$   $\ldots$   $P_N$   $C_1$   $\ldots$   $C_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4
3 1 2 4
1 2 1 3
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
10
3 7 10 1 9 5 4 8 6 2
6 4 8 4 6 8 8 4 8 8
```

### 样例输出 #2

```text
28
```

## 提示

### 样例解释 1

将第 $3$ 个史莱姆的颜色变为 $2$。然后，通过交换第 $1$ 个和第 $2$ 个史莱姆，以及交换第 $2$ 个和第 $3$ 个史莱姆，可以将所有史莱姆按大小升序排列，从而得到一组优秀序列。

所需的最小花费为 $1$，因为第 $3$ 个史莱姆操作前的颜色为 $1$。

### 数据范围

- 所有输入均为整数。
- $1 \leq N \leq 2\times 10^5$
- $1\leq P_i \leq N$
- $1\leq C_i \leq N$
- $P$ 是 $1$ 到 $N$ 的一个排列。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：The solution of「AT_arc206_b [ARC206B] Slime Swap」

- 作者：wendywan（UID 1357680）
- 发布时间：2025-12-13 15:45
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/4olqpviz

# $\textup{[ARC206B] Slime Swap}$

> [luogu](https://www.luogu.com.cn/problem/AT_arc206_b) | [ATcoder](https://atcoder.jp/contests/arc206/tasks/arc206_b)

思维计数题，以及 LIS。

---

## $\textup{Description}$

每个史莱姆都有一个颜色和大小，只有颜色不同的史莱姆可以交换位置。

修改史莱姆的代价是它变换之前的颜色序号。

问最小修改次数使得可以通过交换使得序列史莱姆大小为升序。

---

## $\textup{Solution}$

问题 $1$：如果要变换一个史莱姆的颜色，要变成什么？

> 由于有 $N$ 种颜色，抽屉原理得一定可以将史莱姆改成序列中没有的颜色。
>
> 这样是最优的。

问题 $2$：如何判断序列是否合法？

> 考虑将史莱姆按颜色分类，并按照当前序列顺序将其大小加入新序列集合。
>
> 那么如果在某颜色中的新序列中产生了逆序对，相同颜色的史莱姆又无法交换位置，这就产生了非法情况。

问题 $3$：如何统计答案？

> 看完第二个问题后，做法就呼之欲出了。
>
> 即维护每种颜色的史莱姆序列的最长上升子序列，用总个数减去即可。

问题 $4$：如何实现？

> 使用 vector 维护每种颜色序列，分别计算 LIS。
>
> 维护 LIS 可以用二分、树状数组、线段树。
>
> 线段树常数较大，但是我不会其他方法了，这里展开讲讲。
>
> 线段树是在 dp 的基础上维护区间最大值，注意此处如果直接赋初始值会炸掉。
>
> 考虑到在 $build$ 函数中如果当前区间的最小值已经是 $0$ 了，那就不用递归下去了。
>
> 由于出现 $0$ 的情况非常多，可以证明均摊下来仍然是 $\log N$ 的。

---

## $\textup{Code}$

[$\textup{Submission Record}.$](https://atcoder.jp/contests/arc206/submissions/71645155)

```cpp line-numbers
#include<bits/stdc++.h>
#define IOS \
ios::sync_with_stdio(false);\
cin.tie(0);\
cout.tie(0);
#define int long long
/*
link:
https://vjudge.net/contest/773492#problem/A
https://www.luogu.com.cn/problem/AT_arc206_b 
https://atcoder.jp/contests/arc206/tasks/arc206_b
-------------------------------------------------

*/
using namespace std;
const int MAXN = 2e5 + 5;
int N;
int p[MAXN], c[MAXN];
struct TREE{
    int xx[MAXN << 2] = { 0 };//维护区间最大值

    void upd( int p ){ xx[p] = max( xx[p << 1], xx[p << 1 | 1] ); }

    void build( int p, int l, int r ){
        if( l == r ){
            xx[p] = 0;
            return;
        }
        if( xx[p] == 0 ) return;//减枝
        int mid = ( l + r ) >> 1;
        build( p << 1, l, mid );
        build( p << 1 | 1, mid + 1, r );
        upd( p );
    }

    int query( int p, int l, int r, int x, int y ){
        if( x <= l && r <= y ) return xx[p];
        int mid = ( l + r ) >> 1, res = 0;
        if( x <= mid ) res = max( res, query( p << 1, l, mid, x, y ) );
        if( y > mid ) res = max( res, query( p << 1 | 1, mid + 1, r, x, y ) );
        return res;
    }

    void mdf( int p, int l, int r, int x, int y ){
        if( l == r ){
            xx[p] = y;
            return;
        }
        int mid = ( l + r ) >> 1;
        if( x <= mid ) mdf( p << 1, l, mid, x, y );
        else mdf( p << 1 | 1, mid + 1, r, x, y );
        upd( p );
    }
}tr;
vector<int> col[MAXN];

int solve( vector<int> & now ){
    tr.build( 1, 1, N );
    int ans = 0;
    for( int x : now ){
        int a = ( x == 1 ) ? 0 : tr.query( 1, 1, N, 1, x - 1 );
        tr.mdf( 1, 1, N, x, a + 1 );
        ans = max( ans, a + 1 );//维护lis
    }
    return ans;
}
signed main(){
    IOS;
    cin >> N;
    for( int i = 1; i <= N; i ++ ){
        cin >> p[i];
    }
    int sumc = 0;
    for( int i = 1; i <= N; i ++ ){
        cin >> c[i];
        sumc += c[i];//计算总和 
        col[c[i]].push_back( p[i] );
    }
    int ans = 0;
    for( int i = 1; i <= N; i ++ ){
        if( col[i].empty() ) continue;
        ans += i * solve( col[i] );//此处代价还要乘上先前颜色
    }
    cout << sumc - ans;//减去
    return 0;
}
```

---

## $\textup{Last}$
审核管理员辛苦了，如果您有什么看不懂、~~我太弱了所以~~讲错了的地方，请您在评论区指出或[找我](https://www.luogu.com.cn/chat?uid=1357680)，我会一定解答并且修改本题解。

如果您觉得本文写的还不错，那可以留个赞吗?

QWQ。

谢谢你看到这里~

---

### 题解 2：题解：AT_arc206_b [ARC206B] Slime Swap

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-09-25 21:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3h0q03uw

## AT_arc206_b [ARC206B] 史莱姆交换 题解

[题目链接](https://www.luogu.com.cn/problem/AT_arc206_b)

### 题目大意

#### 问题陈述

有 $N$ 个史莱姆，第 $i$ 个大小 $P_i$，颜色 $C_i$。每个 $P_i$ 各不相同。

如果能通过交换相邻不同颜色的史莱姆让其大小符合升序排序，则成为好序列。

改变一个史莱姆颜色的花费为其原颜色。

求使给出序列成为好序列所需的最小花费。

$N \le 2\times 10^5$。

### 思路及实现

不同颜色的史莱姆可以自由交换，因此能够通过交换达到升序排列，就相当于在每种颜色中让相同颜色的史莱姆按升序排列。

考虑一下，分离每种颜色的史莱姆。同种颜色的史莱姆子序列如果大小有序，则永远有序。可以通过不同颜色交换实现整体大小有序。

又因为改变颜色不需要考虑新颜色，且花费不取决于新颜色，那么各种史莱姆的赋予的新颜色使之各自不同，从而一定保证可以排序，且它们最多改变一次，所以只要找到那些需要改就能知道最小花费。

考虑分离不同颜色的史莱姆，对于颜色都相同的一序列史莱姆，哪些必须改变颜色呢？

因为颜色相同，花费相同，所以让改变的数量尽可能少。改变的元素变成新颜色，不再存在于此序列。所以转化为删除尽可能少的元素形成升序序列。

所以求取这一部分的大小的最长上升子序列的长度，并且用总长减去此，得到最少删除元素数。乘以原颜色并累加即为答案。

因此，只需解决所有史莱姆颜色相同的情况即可。在这种情况下，需要改变颜色的史莱姆的最小数量等于总长度减去最长递增子序列的长度，因此通过为每种颜色找到一个最长递增子序列，我们就可以在 $O(N\log N)$ 中解决这个问题。

$N \le 2\times 10^5$。故 $O(N^2)$ 的求 LIS 方法不行。但是有 $O(N \log N)$ 的方法。运用此方法，可以将整体时间复杂度降至 $O(N \log N)$。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll N, P[200005], C;
vector<ll> sc[200005];
vector<ll> f;
ll ans = 0;
int main()
{
    scanf("%lld", &N);
    for (int i = 1; i <= N; i++)
    	scanf("%lld", &P[i]);
    for (int i = 1; i <= N; i++)
	{
        scanf("%lld", &C);
        ans += C;
        sc[C].push_back(P[i]);
    }
    for (int i = 1; i <= N; i++)
    {
    	f.clear();
    	for (int j = 0; j < sc[i].size(); j++)
    	{
    		auto it = lower_bound(f.begin(), f.end(), sc[i][j]);
    		if (it == f.end()) f.push_back(sc[i][j]);
    		else *it = sc[i][j];
		}
		ans -= i * f.size();
	}
	printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 3：题解：[ARC206B] Slime Swap

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-09-23 20:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xw0ounr3

注意到，当两个数颜色相等，那么一定可以将两数中的一个数的颜色修改成全场没有的颜色。可用抽屉原理直接推出。

所以**一个数最多修改一次**。于是我们考虑将每种颜色拿出来单独做。

我们设 $v_{i,j}$ 表示满足 $C_{v_{i,j}}=i$ 的第 $j$ 个下标。那么我们要尽可能少地删除 $v_i$ 中元素的个数，使 $v_i$ 升序。

显然做 [LIS](https://www.luogu.com.cn/problem/solution/AT_chokudai_S001_h) 即可。具体的，至少删除的数量 $res$ 为颜色为 $i$ 的个数减去 LIS 的长度。

此时对答案的贡献为 $i \cdot res$，做完了。

时间复杂度 $O(n \log n)$。

```
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int n, c[200010], p[200010];
vector <int> v[200010];
ll ans = 0;

ll LIS(vector <int> a) {
	int n = a.size(), cnt = 0;
	for (int i = 0, x ; i < n ; i++)
		if (a[i] > c[cnt]) c[++cnt] = a[i];
	else c[lower_bound(c + 1, c + cnt + 1, a[i]) - c] = a[i];
	return n - cnt;
}

int main() {
	cin >> n;
	for (int i = 1 ; i <= n ; i++) cin >> p[i];
	for (int i = 1, x ; i <= n ; i++)
		cin >> x, v[x].push_back(p[i]);
	for (int i = 1 ; i <= n ; i++)
		ans += LIS(v[i]) * i;
	cout << ans << endl;
	return 0;
}
```

---

### 题解 4：题解：AT_arc206_b [ARC206B] Slime Swap

- 作者：zxh_qwq（UID 919709）
- 发布时间：2026-02-25 14:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xcpk4q9b

### AT_arc206_b 题解

#### 思路

不难发现，由于交换次数无限，所以我们可以把每种颜色分开看。

对于每种颜色，其相对顺序不可改变。因此，我们只需要对于每种颜色，找出其编号的最长上升子序列，将除了这个序列外的所有元素变为不同的没出现过的颜色即可（容易发现，没出现过的颜色一定足够）。

特别注意，$O(n \log n)$ 利用树状数组求最长上升子序列的时候，不要每次都 $O(n)$ 清空，而是只清空访问过的点。不然清空时间复杂度为 $O(n^2)$。

#### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define pb push_back
#define lb(x) ((x)&(-(x)))
using namespace std;
vector<int> v[214514];
int a[214514],b[214514];
int c[214514];
int n;
inline int query(int x){int ans=-1;for(;x;x-=lb(x))ans=max(ans,c[x]);return ans;}
inline void add(int x,int k){for(;x<=n;x+=lb(x))c[x]=max(c[x],k);}
inline void clear(int x){for(;x<=n;x+=lb(x))c[x]=0;}
inline int lis(vector<int> c){
    vector<int> dp;
    int n=c.size()-1;
    for(int i=0;i<=n;i++)dp.pb(0);
    for(int i=1;i<=n;i++){
        dp[i]=query(c[i])+1;
        add(c[i],dp[i]);
    }
    for(int i=1;i<=n;i++){
        clear(c[i]);
    }
    int ans=0;
    for(int i=1;i<=n;i++)ans=max(ans,dp[i]);
    return ans;
}
main(){
    cin>>n;
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=1;i<=n;i++)cin>>b[i];
    for(int i=1;i<=n;i++)v[i].pb(0);
    for(int i=1;i<=n;i++){
        v[b[i]].pb(a[i]);
    }
    int ans=0;
    for(int i=1;i<=n;i++){
        if(v[i].size()==1)continue;
        ans+=(v[i].size()-1-lis(v[i]))*i;
    }
    cout<<ans<<endl;
    return 0;
}
```

时间复杂度 $O(n \log n)$，空间复杂度 $O(n)$。

---

### 题解 5：题解：AT_arc206_b [ARC206B] Slime Swap

- 作者：silly_mouse（UID 760722）
- 发布时间：2025-09-29 21:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qaa02pbj

### 思路

不同颜色的史莱姆直接交换，那么我们只用考虑同颜色的史莱姆。

对于第 $i$ 钟颜色的史莱姆，我们开一个数组存储所有颜色为 $i$ 的史莱姆。我们忽略颜色，只剩下史莱姆的大小。然后求史莱姆大小的最长上升子序列，剩下不在最长上升子序列的史莱姆都变成其他颜色，这样显然可以让最少的史莱姆变色。注意这里要用 $O(n\log_{2}{n})$ 的求法求最长上升子序列。

### 代码

```cpp
#include<iostream>
#include<vector>
#include<set>
using namespace std;
const int N=2e5+5;
int n,p[N],c[N];
long long ans;
set<int> s;
vector<int> t[N];
int calc(vector<int> num){
	int ans=0;
	s.clear();
	for(int i=0;i<num.size();i++){
		set<int>::iterator it=s.lower_bound(num[i]);
		if(it!=s.end())s.erase(it);
		s.insert(num[i]);
		ans=max(ans,int(s.size()));
	}
	return ans;
}
int main(){
	cin>>n;
	for(int i=1;i<=n;i++)cin>>p[i];
	for(int i=1;i<=n;i++){
		cin>>c[i];
		t[c[i]].push_back(p[i]);
	}
	for(int i=1;i<=n;i++)ans+=(t[i].size()-calc(t[i]))*1ll*i;
	cout<<ans;
	return 0;
}
```

---

### 题解 6：[ARC206B] Slime Swap

- 作者：_H17_（UID 743014）
- 发布时间：2025-09-27 18:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/loes605o

## 题目分析

考虑首先观察终态，发现最后同一个颜色一定形成一个单调不降的序列。

我们发现如果一个东西要改颜色，代价只和原有颜色有关，新颜色只要选一个没有其他东西的颜色即可；由于颜色数是 $n$，这样的颜色一定存在。

我们对每一个有东西颜色考虑，显然尽量少的删除最优，求 LIS 即可。

时间复杂度 $O(n\log n)$。

---

### 题解 7：题解：AT_arc206_b [ARC206B] Slime Swap

- 作者：wyyinput（UID 1077933）
- 发布时间：2025-09-24 23:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kkhz5uba

首先有一个明显的贪心，一共有 $N$ 个史莱姆，而颜色可以改为 $1$ 到 $N$ 的任意值，所以每个元素可以修改为一个序列中没有的颜色，因此，每个元素至多被修改一次。

可以发现，不同颜色进行交换是没有代价的。这相当于我们要对同种颜色的史莱姆找到最小修改代价。要使交换有代价当且仅当是两个同种颜色的元素的大小是逆序对时。考虑让代价最小，可以找到关于大小的最长上升子序列的长度，这些元素是不用修改的，因为它们大小递增，无需交换。

这个问题就可以在 $O(N \log N)$ 的时间复杂度下解决了。

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N=2e5+1;
int n;
int p[N],c[N];
vector<int> v[N];
int col[N];
ll ans;
int b[N],cnt;
int find(int m){
	int n=v[m].size();
	if(!n) return 0;
	cnt=1;
	b[cnt]=v[m][0];
	for(int i=1;i<n;i++){
		if(v[m][i]>=b[cnt]){
			b[++cnt]=v[m][i];
		}
		else{
			int l=1,r=cnt,mid;
			while(l<=r){
				mid=l+r>>1;
				if(v[m][i]<b[mid]) r=mid-1;
				else l=mid+1;
			}
			if(l<=cnt) b[l]=v[m][i];
		}
	}
	return cnt;
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d",p+i);
	}
	for(int i=1;i<=n;i++){
		scanf("%d",c+i);
		v[c[i]].push_back(p[i]);
		++col[c[i]];
	}
	for(int i=1;i<=n;i++){
		ans+=1ll*(col[i]-find(i))*i;
	}
	printf("%lld\n",ans);
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/arc206/submissions/69602811)。

---

### 题解 8：题解：AT_arc206_b [ARC206B] Slime Swap

- 作者：CommandSR（UID 844860）
- 发布时间：2025-10-09 15:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lu5vlzs7

## 题意

[link](https://www.luogu.com.cn/problem/AT_arc206_b)

## 题解

发现每一种颜色可以单独处理贡献，即挑选某一个颜色对应的某一位换成一个别的颜色。

对于每一个颜色的所有值存进一个 vector，为了最小化代价求出该颜色对应的 LIS 长度 $len$，则颜色 $c$ 贡献为 $c\cdot (size-len)$。

求 LIS 要用 $O(n\log n)$ 方法，这里不做讲解，可以参考[CF2121H](https://www.luogu.com.cn/problem/CF2121H)。

## Code

```cpp
#include <bits/stdc++.h>
#define int long long
#define ll long long
#define pc putchar
#define gc getchar
#define F(i, a, b) for (int i = (a); i <= (b); ++i)
#define D(i, a, b) for (int i = (a); i >= (b); --i)
#define sz(x) ((int)x.size())
#define FIO ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
using namespace std;
inline ll rd() {
	ll x = 0; bool f = 1; char ch = gc();
	while (ch < '0' || ch > '9') { if (ch == '-') f = 0; ch = gc(); }
	while (ch >= '0' && ch <= '9') x = (x << 1) + (x << 3) + (ch ^ 48), ch = gc();
	return (f ? x : (-x));
}
inline void wr(ll x) {
	if (x < 0) pc('-'), x = -x;
	if (x > 9) wr(x / 10);
	pc(x % 10 + '0');
}
const int N = 2e5 + 5;
int n, p[N], c[N], ans;
vector<int> t[N];
set<int> s;
int calc(vector<int> a) {
	int res = 0;
	s.clear();
	for (int v : a) {
		set<int>::iterator it = s.lower_bound(v);
		if (it != s.end()) s.erase(it);
		s.insert(v);
		res = max(res, sz(s));
	}
	return res;
}
signed main() {
	n = rd(); 
	F(i, 1, n) p[i] = rd();
	F(i, 1, n) c[i] = rd(), t[c[i]].push_back(p[i]);
	F(i, 1, n) if (!t[i].empty()) ans += i * ((sz(t[i]) - calc(t[i])));
	wr(ans), pc('\n');
	return 0;
}
```

---

### 题解 9：题解：AT_arc206_b [ARC206B] Slime Swap

- 作者：leather_handbag（UID 1025679）
- 发布时间：2025-10-08 20:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o368exl2

## 思路

如果颜色不同，则能交换肯定小的换大的。

如果颜色相同，且后面的比前面的小，那么就是当前史莱姆换到后面的相同颜色史莱姆的后面，或后面的史莱姆换到当前史莱姆的前面。

因为颜色相同代价是一样的，那肯定要求交换次数最少，保留最多的同色史莱姆不动，且不动的大小单调递增，发现就是对于每个颜色求其最长上升子序列。

把每种颜色分类存进 `vector` 里，求出每种颜色序列的最长上升子序列，计算答案时用总长度减去序列长度并累加即可。

---

### 题解 10：题解：AT_arc206_b [ARC206B] Slime Swap

- 作者：coding_goat（UID 928805）
- 发布时间：2025-09-28 08:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sxazprhx

## 思路

题目中说道的："可以将所有史莱姆按大小升序排列"，我们会发现，如果同一种颜色的路径有交叉，那么就不可以完成排列。我们需要拎出来路径没有交叉的所有点，即是相同颜色的 $P_i$ 的最长上升子序列（如果有下降一定会有交叉）。

那么我们对每个颜色求一下 LIS，时间复杂度 $O(n\log n)$。（咱的代码实现上有点小问题，每次开长度为 $n$ 的 `vector` 理论最坏可以达到 $O(n^2)$ 的时间复杂度，正确做法是将同种颜色的 $P_i$ 进行离散化，这样总共只会开 $O(n)$ 个元素，开 `vector` 的时间复杂度为 $O(n)$。）

```cpp
#include<bits/stdc++.h>

#define pii pair<int,int> 
#define pll pair<long long,long long> 
#define ll long long
#define i128 __int128

#define mem(a,b) memset((a),(b),sizeof(a))
#define m0(a) memset((a),0,sizeof(a))
#define m1(a) memset(a,-1,sizeof(a))
#define lb(x) ((x)&-(x))
#define lc(x) ((x)<<1)
#define rc(x) (((x)<<1)|1)
#define pb(G,x) (G).push_back((x))
#define For(a,b,c) for(int a=(b);a<=(c);a++)
#define Rep(a,b,c) for(int a=(b);a>=(c);a--)
#define in1(a) a=read()
#define in2(a,b) a=read(), b=read()
#define in3(a,b,c) a=read(), b=read(), c=read()
#define in4(a,b,c,d) a=read(), b=read(), c=read(), d=read()
#define fst first 
#define scd second 
#define dbg puts("IAKIOI")

using namespace std;

int read() {
	int x=0,f=1; char c=getchar();
	for(;c<'0'||c>'9';c=getchar()) f=(c=='-'?-1:1); 
	for(;c<='9'&&c>='0';c=getchar()) x=(x<<1)+(x<<3)+(c^48);
	return x*f;
}
void write(int x) { if(x>=10) write(x/10); putchar('0'+x%10); }

const int mod = 998244353;
int qpo(int a,int b) {int res=1; for(;b;b>>=1,a=(a*a)%mod) if(b&1) res=res*a%mod; return res; }
int inv(int a) {return qpo(a,mod-2); }

#define maxn 200050

int n,p[maxn],c[maxn];
vector<int> a[maxn];
struct Bit {
	void upd(int x,int val,vector<int>& c) {
		for(;x<(int)c.size();x+=lb(x)) c[x]=max(c[x],val);
	}
	int query(int x,vector<int>& c) {
		int res=0;
		for(;x;x-=lb(x)) res=max(res,c[x]);
		return res;
	}
}tr;

void work() {
	in1(n);
	For(i,1,n) in1(p[i]);
	For(i,1,n) {
		in1(c[i]);
		a[c[i]].push_back(p[i]);
	}
	ll ans=0;
	For(i,1,n) if(a[i].size()){
		vector<int> Tr(n+1);
		int res=0;
		For(j,0,(int)(a[i].size())-1) {
			int qwq=tr.query(a[i][j]-1,Tr)+1;
			res=max(res,qwq);
			tr.upd(a[i][j],qwq,Tr);
		}
//		cout<<i<<' '<<a[i].size()<<' '<<res<<'\n';
		ans+=(a[i].size()-res)*i*1ll;
	}
	cout<<ans;
	
}

signed main() {
//	freopen("data.in","r",stdin);
//	freopen("myans.out","w",stdout);
//	ios::sync_with_stdio(false); 
//	cin.tie(0); cout.tie(0);
	double stt=clock();
	int _=1;
//	_=read();
//	cin>>_;
	For(i,1,_) {
		work();
	}
	cerr<<"\nTotal Time is:"<<(clock()-stt)*1.0/1000<<" second(s)."<<'\n';
	return 0;
}
```

---

