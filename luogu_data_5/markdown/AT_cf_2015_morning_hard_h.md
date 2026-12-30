# AT_cf_2015_morning_hard_h ありんこ

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_cf_2015_morning_hard_h

## 题目描述

### 题目简介
苹果先生正在观察着站在无限长棒子上的 $N$ 只蚂蚁。现在，第 $i$ 只蚂蚁位于坐标 $X_i$，并以速度 $S_i$ 和方向 $D_i$ 前进。当 $D_i$ 为 $R$ 时，表示坐标增加的方向；当 $D_i$ 为 $L$ 时，表示坐标减少的方向。
苹果先生可以挑选出 $K$ 只蚂蚁将其移除。请您计算出蚂蚁相撞前的最长时间。

## 输入格式

输入从标准输入中给出，格式如下：

第一行包含两个整数 $N (2 <= N <= 10^5)$ 和 $K (1 <= K <= N-1)$，表示蚂蚁总数和挑选出的蚂蚁数。

接下来的 $N$ 行给出了蚂蚁的信息。其中第 $i$ 行$(1 <= i <= N)$包含了整数 $X_i (0 <= X_i <= 10^9)$、$S_i (1 <= S_i <= 10^6)$ 和字符 $D_i$ （$D_i$ 是 $L$ 或 $R$），表示第 $i$ 只蚂蚁的初始坐标、速度和方向。保证所有的 $X_i$ 不重复。

## 输出格式

输出结果应该从标准输出中输出，只包含一行，表示蚂蚁相撞前的最长时间。如果无法避免蚂蚁相撞，则输出 `Infinity`。最终输出**应以换行符结束。**

## 样例

### 样例输入 #1

```text
3 1
4 2 R
7 1 L
0 4 R
```

### 样例输出 #1

```text
2.000000000000000
```

### 样例输入 #2

```text
7 2
1 3 L
2 3 R
3 2 L
4 2 L
5 4 R
6 5 L
9 1 R
```

### 样例输出 #2

```text
1.333333333333333
```

### 样例输入 #3

```text
2 1
0 1000000 R
1000000000 1000000 R
```

### 样例输出 #3

```text
Infinity
```

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_cf_2015_morning_hard_h ありんこ

- 作者：dci66666（UID 615688）
- 发布时间：2024-11-24 15:59
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/61w7biy7

挺好的题，后来出模拟赛时把这个题作为第一题，我原地崩溃。后来听了之后还挺简单的，来写篇题解纪念一下。
## 题目理解
一堆蚂蚁，要么向左要么向右匀速直线运动，保留 $n-k$ 只蚂蚁，求解最长不撞的时间。

### 前置知识：
1. 初中物理学知识（这个都会吧），即 $t=\frac{s}{v}$。
2. 树状数组。
3. 二分答案及二分查找。
4. 排序。
5. 简单的动规基础。
6. 离散化。

## 解决
相信你已经会了前置知识了。那跟这些题有什么关系呢？

在解决之前，还有几条性质：

1. 最小值一定在相邻两个位置取到。

这个怎么证呢？其实也很好理解，蚂蚁再强也不能瞬移，所以它一定在左边蚂蚁的右边，右边蚂蚁的左边，除非撞上了，所以最小值一定在相邻两个位置取到。

2. 神奇柿子。

根据 $t=\frac{s}{v}$，我们可以知道相撞的时间可以用一个式子 $t=\frac{x_i-x_j}{v_j-v_i}$ 表示。设最小值为 $q$，则对任意一组 $(i,j)$ 都可以用 $t=\frac{x_i-x_j}{v_j-v_i}\ge q$。之后操作可以易得 $x_i+qv_i\ge x_j+qv_j(x_i>x_j,v_j>v_i)$。我们设 $f(a)=x_a+qv_a$。当 $f(i)\ge f(j)$ 时成立。不妨设 $i>j$，将序列进行按 $x$ 作为关键字排序，就可以满足 $x_i>x_j$ 了。至于 $v_j>v_i$，考虑实际意义，即如果异号不可能满足 $\ge q\ge 0$，所以亦可以满足。

当 $i>j$ 时，因为所有答案都满足该性质，所以不满足的会被扔掉，当扔掉数大于 $k$ 时，说明无解。这样不好考虑，考虑在原序中找到最长满足 $f(i)\ge f(j)$ 的式子就行了（当然数据取等取不等误差不会太大）。细细观察，可以得到是一个**最长上升子序列**。

最长上升子序列，~~这个应该都会吧~~。这里只需要将原序列进行离散化，用树状数组维护答案就行了，本质上其实是二维偏序。这大概就是具体思路了。

且慢且慢，还有前文 $q$ 怎么求？这个的话也非常简单，二分答案就行了。将上边的思路写成 $check$ 函数，这样就差不多了。

本蒟蒻已经尽我所能和所有理解讲述对题目的理解。综上，还真是一道非常好的好题呢。

## 代码
注意，精度别太细，会卡时限。
```cpp
#include<bits/stdc++.h>
using namespace std;//树状数组最好不要有0，所以整体加1
const int N=2e5+50;
#define ll long long 
#define eps (1e-7)
int n,k,dp[N],tr[N<<1];
struct Query{
	ll x,v;
	double tp;
}q[N];
char d;
double lsh[N];
void add(int p,int x){
	while(p<=n+1){
		tr[p]=max(x,tr[p]);
		p+=p&(-p);
	}
} 
int query(int p){
    int ans=0;
	while(p){
		ans=max(tr[p],ans);
		p-=p&(-p);
	}
	return ans;
}
bool check(double mid){
	for(int i=0;i<=4*n;i++){
		tr[i]=0;
	}
	for(int i=1;i<=n;i++){
		q[i].tp=1.0*q[i].x+1.0*q[i].v*mid;
		//cout<<q[i].tp<<endl;
		lsh[i]=q[i].tp;
	}
	sort(lsh+1,lsh+1+n);
	int maxn=0;
	for(int i=1;i<=n;i++){
		int x=lower_bound(lsh+1,lsh+1+n,q[i].tp)-lsh;
		//cout<<x<<endl;
		dp[i]=query(x-1)+1;
		//cout<<dp[i]<<endl;
		maxn=max(dp[i],maxn);
		add(x,dp[i]);
	}
	for(int i=1;i<=n;i++)dp[i]=0;
	//cout<<maxn<<endl;
	return maxn>=n-k;
}
bool cmp(Query q,Query w){
	return q.x<w.x;
}
int main(){
	cin>>n>>k;
	for(int i=1;i<=n;i++){
		cin>>q[i].x>>q[i].v>>d;
		if(d=='L')q[i].v=-q[i].v;
	}
	sort(q+1,q+1+n,cmp);
	double l=0,r=1e9+10,ans=1e9+50;
	while(l<=r){
		double mid=(l+r)/2;
		//cout<<mid<<endl;
		if(check(mid))l=mid+eps,ans=mid;
		else r=mid-eps;
	} 
	if(ans>=1e9)puts("Infinity");
	else printf("%.15lf",ans);
	return 0;
}
```

---

### 题解 2：题解：AT_cf_2015_morning_hard_h ありんこ

- 作者：Aurie（UID 999244）
- 发布时间：2024-11-25 09:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rz5syuuf

# ありんこ 题解
~~这是一道黑体。。。~~

要丢掉尽可能少的蚂蚁使蚂蚁尽量不发生碰撞。

会发现其具有单调性，可以考虑二分答案，二分**最晚的碰撞时间**然后检查在该时间限制下最少需要丢掉多少蚂蚁。先不考虑如何检查，可以写出如下二分：
```cpp
char d;
int main(){
	scanf("%d%d",&n,&k);
	for(int i = 1;i<=n;i++){
		scanf("%d%d %c",&a[i].x,&a[i].v,&d);
		if(d=='L'){
			a[i].v*=-1;
			//如果是向左就乘 -1，标量转矢量，避免储存 d 。
		}
	}
	sort(a+1,a+1+n);
	db mid,l = 0,r = 1e18;
	while(abs(r-l)>ep){
		mid = (l+r)/2;
		if(check(mid)<=k){
			l = mid+ep;
		}else{
			r = mid-ep;
		}
	}
	if(abs(r-1e18)<ep){
		puts("Infinity");
		return 0;
	}
	printf("%.15lf\n",r);
}
```

检查时很难直接求出最少需要丢掉多少蚂蚁，可以考虑求出最多可以保留多少蚂蚁，然后用蚂蚁总数减去保留的蚂蚁就是丢掉蚂蚁的数量。

按照坐标从小到大排序，对于两个球 $i$，$j(i < j)$ 它们在时间限制内碰撞的的条件是 $\frac{(x_i-x_j)}{v_j-v_i} < mid$ 化简 & 参变分离得：$x_j+mid \times v_j<x_i+mid \times v_i$ 设 $ary_i = x_i+mid \times v_i$ 要保留尽量多的蚂蚁，并且在保留的蚂蚁中 $ary_j<ary_i$ 就等价于求 $ary$ 的最长上升子序列的长度，暴力求法是 $O(n^2)$ 时间复杂度，加上二分的时间复杂度是 $O(n^2\log{V})$。 可以通过树状数组或二分将求最长上升子序列的时间复杂度优化为 $O(n\log{n})$ 可见 [OI Wiki](https://oi-wiki.org/dp/basic/)。

最终时间复杂度：$O(n\log{n}log{V})$。

代码：
```cpp
#include<bits/stdc++.h>

using namespace std;
typedef double db;
const int N = 1e5+10;
const double ep = 1e-7;

struct node{
	int x,v;
	bool operator<(const node &other)const{
		return x<other.x;
	}
}a[N];

int n,k;

db ary[N],dp[N];

int check(db t){
	for(int i = 1;i<=n;i++){
		ary[i] = a[i].x+t*a[i].v;
		//预处理 ary 数组。 
	}
	for(int i = 0;i<=n;i++){
		dp[i] = 1e100;
	}
	for(int i = 1;i<=n;i++){
		*upper_bound(dp+1,dp+1+n,ary[i]) = ary[i];// 反正都是 double 类型，几乎不存在相等情况，用 lower_bound 还是 upper_bound 无所谓了。 
		// 一行搞定，常数比树状数组小至少 5 倍，二分 YYDS。 
	}
	for(int i = n;i>=1;i--){
		if(dp[i]<9e99){
			return n-i;// 别忘了把保留的数量转化为丢掉的数量再返回。 
		}
	}
}
char d;
int main(){
	scanf("%d%d",&n,&k);
	for(int i = 1;i<=n;i++){
		scanf("%d%d %c",&a[i].x,&a[i].v,&d);
		if(d=='L'){
			a[i].v*=-1;
		}
	}
	sort(a+1,a+1+n);
	db mid,l = 0,r = 1e18;
	while(abs(r-l)>ep){
		mid = (l+r)/2;
		if(check(mid)<=k){
			l = mid+ep;
		}else{
			r = mid-ep;
		}
	}
	if(abs(r-1e18)<ep){
		puts("Infinity");
		return 0;
	}
	printf("%.15lf\n",r);
}
```

---

### 题解 3：题解：AT_cf_2015_morning_hard_h ありんこ

- 作者：critnos（UID 203623）
- 发布时间：2024-10-14 14:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3vb374lh

水题解/se 但建议评黄

二分，然后 dp“不移除第 $i$ 只蚂蚁的前提下前 $i$ 只蚂蚁中最多移除几只蚂蚁”。显然这个 dp 可以用树状数组优化（只需要考虑相邻的蚂蚁不相撞），时间复杂度 $O(n\log n\log v)$。

---

### 题解 4：题解：AT_cf_2015_morning_hard_h ありんこ

- 作者：璃纸鸢（UID 785713）
- 发布时间：2025-06-07 17:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j3ph1xrd

# AT_cf_2015_morning_hard_h 题解

[题目传送门](https://atcoder.jp/contests/code-festival-2015-morning-hard/tasks/cf_2015_morning_hard_h)

## 题目大意

在数轴上有 $n$ 个可以运动的点，每个点有两个属性 $x$，$v$，$d$，它们分别表示点的位置和速度，以及方向。求在去掉 $k$ 个点的情况下，两点相遇时间的最小值。

## 思路

考虑二分答案，问题在于如何 check。考虑如果两点 $i$ 和 $j$（$x_i<x_j$）在 $mid$ 时相遇，那么 $x'_i< x'_j$，其中 $x'_i = x_i + v_i \cdot d_i \cdot mid$，$x'_j = x_j + v_j \cdot d_j \cdot mid$。因此可以将所有点的 $x'$ 按照从小到大排序，然后考虑相邻的点。不妨令 $arr_i$ 为 $x'_i$，那么不难发现原问题变为求 $arr$ 数组中的最长上升子序列，dp 即可。

## 关键代码

```cpp
//ants 为每只蚂蚁 // n，k为题目所述 // dp，arr 为思路中所述
struct ant {
    int x, v; ant(){x = 0, v = 0;}
    inline bool operator < (const ant &other) const {return this -> x < other.x;}
}ants[max_length];
int n, k;
double arr[max_length], dp[max_length];
int main() {
    n = read(); k = read();
    for (int i = 1; i <= n; i++) {
        char c; ants[i].x = read(); ants[i].v = read(); cin >> c;
        ants[i].v = (c == 'R') ? ants[i].v : -ants[i].v;
    }
    sort(ants + 1, ants + 1 + n);
    auto check = [=](double t) -> int {
        for (int i = 1; i <= n; i++) arr[i] = ants[i].x + ants[i].v * t * 1.0;
        for (int i = 1; i <= n; i++) dp[i] = 1e50;
        for (int i = 1; i <= n; i++) *upper_bound(dp + 1, dp + 1 + n, arr[i]) = arr[i];
        for (int i = n; i >= 1; i--) if (dp[i] < 9e49) return n - i; return 0;
    };
    double mid, l = 0, r = 1e18, eps = 1e-7;
    while(abs(r - l) > eps) {
        mid = (l + r) / 2.0;
        if (check(mid) > k) r = mid - eps;
        else l = mid + eps;
    }
    if (abs(r - 1e18) < eps) puts("Infinity");
    else printf("%.15lf", r);
    return 0;
}
```

---

### 题解 5：题解：AT_cf_2015_morning_hard_h ありんこ

- 作者：amlhdsan（UID 576387）
- 发布时间：2024-11-24 14:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b71jh4mi

# AT_cf_2015_morning_hard_h 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_cf_2015_morning_hard_h)

## 题意简述
线段上有 $n$ 个点在做匀速直线运动，每个点有一个初始位置 $x_i$ 和速度 $v_i$，现在~~杀掉~~挑出 $k$ 只蚂蚁走，求剩下的蚂蚁相撞的最小时间。如果永远无法相撞，输出`Infinity`。
## 题解
首先考虑基本解法。

对于求这种最大时间等的问题（特别是带精度的），大概率都是**二分答案**来做。本题考虑**二分答案**。

枚举 $l=0.0$，$r=2\times 10^9$ 和 $mid=\cfrac{(l+r)}{2}$，并写一个`check`函数，判断当最短时间为 $mid$ 时是否可以做到。

注意到，只有相邻两个点才会**最先碰撞**，一个点不可能越过另一个点去碰到另外一个点（~~俗称隔山打牛~~）。所以可以考虑先排序，再操作：

对于两个点 $i$ 和 $j$，如果碰撞的话，则若 $x_i<x_j$，则在 $mid$ 时刻，$x'_i\ge x'_j$。

也即 $x_i+v_i \times mid > x_j+v_j \times mid $。

令 $b_i=x_i+v_i\times mid$，

则需要求出满足 $i<j$ 且 $b_i>b_j$ 的最长序列长度。

这不就是求最长上升子序列吗？

故可以考虑**动态规划**来判断是否可以。

一次最长上升子序列为 $O(n \log  n)$，二分 $\log n$，本题可以通过。

## $Code$

```cpp
#include <bits/stdc++.h>

#define N 100005

using namespace std;

int n, k;
struct node {
    int x, v;
    bool operator < (const node &t) const {
        return x < t.x;
    }
}a[N];

long double stk[N];

bool check(long double mid) {
    int m = 0; stk[0] = -1e20;
    for(int i = 1; i <= n; ++i) {
        long double now = a[i].x + mid * a[i].v; 
        if(stk[m] < now) 
            stk[++m] = now;
        else 
            stk[lower_bound(stk + 1, stk + 1 + m, now) - stk] = now;
    }
    return (n - m <= k);
}

int main() {
    
    cin >> n >> k;

    char tmp;

    for(int i = 1; i <= n; ++i) {
        cin >> a[i].x >> a[i].v >> tmp;
        if(tmp == 'L')
            a[i].v = -a[i].v;
    }

    sort(a + 1, a + 1 + n);

    long double l = 0, r = 2e9;
    for(int T = 0; T <= 50; ++T) {
        long double mid = (l + r) * 0.5;
        if(check(mid))
            l = mid; 
        else 
            r = mid;
    }
    
    if(check(l + 1)) 
        cout << "Infinity\n";
    else 
        printf("%.15Lf\n", l);
    return 0;
}
```
[通过记录](https://www.luogu.com.cn/record/190841067)

---

### 题解 6：题解：AT_cf_2015_morning_hard_h ありんこ

- 作者：Kittytree（UID 555617）
- 发布时间：2024-11-24 14:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/i9d4lmo2

这篇题解简单讲述一下 [@Hagasei](https://www.luogu.com.cn/user/383785#main) 大佬的做法。

看到有关最小值最大的问题，我们可以自然地想到二分。但是在这个题中构造 check 函数是有一定难度的。

我们考虑两个球碰撞以后，假设它们还能继续运动，那么它们的相对位置会改变。因此当球不碰撞的时候它们的相对位置不会变化。

我们利用上面的性质，可以将判定转化为：选出至少 $n-k$ 个点，使得它们运动后的相对位置与运动前不会发生变化。如果我们根据原来的位置关系将所有球从左到右进行编号，那么这些点在运动之后组成的编号序列仍然是有序的。我们可以先处理出它们运动后的编号序列，然后求出其中最长上升子序列长度，如果不小于 $n-k$，那么这种方案合法。

时间复杂度 $O(n\log n\log v)$。

源代码：
```cpp
#include<bits/stdc++.h>
#define int long long
#define eps 0.0000000001
using namespace std;

inline int read()
{
    int x=0,f=1;
    char ch=cin.get();
    while(ch<'0'||ch>'9')
    {
        if(ch=='-')
            f=-1;
        ch=cin.get();
    }
    while(ch>='0' && ch<='9')
        x=x*10+ch-'0',ch=cin.get();
    return x*f;
}

int n,k;
struct ball{
	double x,v,id;
	friend bool operator<(ball a,ball b){
		return a.x<b.x;
	}
}b[100001],a[100001];

struct BIT{
	int c[100001];
	int lowbit(int x){
		return x&(-x);
	}
	void change(int i,int a){
		for(;i<=n;i+=lowbit(i))c[i]=max(c[i],a);
	}
	int query(int i){
		int res=0;
		for(;i>=1;i-=lowbit(i))res=max(res,c[i]);
		return res;
	}
}tr;

int f[100001];

int check(){
	sort(a+1,a+n+1);int res=0;
	//for(int i=1;i<=n;i++)cout<<a[i].x<<" ";
	for(int i=1;i<=n;i++)tr.c[i]=0;
	for(int i=1;i<=n;i++){
	    f[i]=tr.query(a[i].id)+1;
	    tr.change(a[i].id,f[i]);
	    res=max(res,f[i]);
	}
	//cout<<res<<"\n";
	return res>=n-k;
}

signed main(){
	ios::sync_with_stdio(false);
	//cin>>n>>k; 
	n=read();k=read();
	for(int i=1;i<=n;i++){
		//cin>>b[i].x>>b[i].v;
		char ch;
		b[i].x=read();b[i].v=read();
		ch=cin.get();
		if(ch=='L')b[i].v*=-1;
	}
	sort(b+1,b+n+1);
	double l=0.0,r=1145141919810,mid;
	while(1){
		if(r-l<=eps)break;
		mid=(l+r)/2;
		for(int i=1;i<=n;i++){
			a[i].id=i;
			a[i].x=b[i].x+b[i].v*mid;
		}
		//cout<<mid<<":";
		if(check())l=mid;
		else r=mid;
	}
	if(mid>=1145141919809)cout<<"Infinity";
	else cout<<fixed<<setprecision(9)<<mid;
}

---

### 题解 7：题解：AT_cf_2015_morning_hard_h ありんこ

- 作者：xingshuyan000（UID 1101744）
- 发布时间：2024-11-27 12:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xdn3jj2t

~~前两天集训做到了一个与这道题几乎一样的题，今天终于 AC 了，于是来写个题解。~~

对于这道题的难度评级建议：**黑 --> 蓝**，一个二分、一个 dp，再来个 dp 的优化，反正肯定不至于黑，大概蓝吧。

# 题目大意

有一个无限长的数轴，这个数轴上有 $n$ 个动点，第 $i$ 个动点的初始位置是 $x_i$，运动速度大小为 $v_i$，运动方向为 $d_i$，当 $d_i=\texttt{L}$ 时，动点沿着数轴的负方向移动，当 $d_i=\texttt{R}$ 时，动点沿着数轴的正方向移动。

现在给定一个正整数 $k$，你需要从这个数轴上的 $n$ 个动点中拿下 $k$ 个动点，使得剩下的动点中，最早相遇的两个动点相遇最晚。求出**最早相遇的两动点相遇时间的最大值**。如果可以保证拿下 $k$ 个动点后，剩下的动点永远不相遇，请输出 `Infinity`。

# 题目分析

首先，看到“最小值最大”的字眼，应该立刻想到二分答案。但是，怎么二分呢？接着往下看。

我们可以以 $x_i$ 为关键字从小到大排序，然后会发现，最早相遇的两个动点一定是相邻的两个。

设两个不同的动点编号为 $i,j(i<j)$，那么它们的相遇时间为 $t=\frac{x_j-x_i}{v_i-v_j}$，既然不会相遇，那么这个 $t$ 要满足 $t>mid$，也就是说，$\frac{x_j-x_i}{v_i-v_j}>mid$，把分母乘到大于号右边，得到 $x_j-x_i>mid(v_i-v_j)$，整理、移项一下可得到，$x_j+mid \cdot v_j>x_i+mid \cdot v_i$。其实观察一下这个式子，你应该能发现这跟高一数学学函数的时候，同构函数的形式是一样的。所以，我们可以用函数的同构思想来定义一个函数 $f(u)=x_u+mid \cdot v_u$，其中 $u \in \mathbb{N}^*$，相当于这个函数不是连续的，而是孤立的几个点。那么上面这个不等式就可以表示为 $f(j)>f(i)$ 且 $i<j$。

现在我们要拿下 $k$ 个动点，剩下的动点中，两个点可以相邻的充要条件是对于 $i<j$，$f(i)<f(j)$。接下来，我们可以用动态规划的思路来解决问题。

**状态定义：** 设 $dp(i)$ 表示对于前 $i$ 个动点，当第 $i$ 个动点被保留下来时，最多能保留的动点的个数。

**状态转移：** 我们来枚举第 $i$ 个动点的下一个动点 $j$（其实这样就能保证 $i<j$ 了），如果 $f(i)<f(j)$，状态可以转移，状态转移方程就是 $dp(j) = \max\{dp(i)+1\}$。

其实我们可以轻松发现，本质上这个 $dp$ 求的就是 $f(u)$ 最长上升子序列的长度，当然暴力找的话肯定会超时，所以肯定得优化一下。至于优化呢，我们可以用二分和栈来优化这个 $dp$。当然，还有其他的优化方法，这里我就不再赘述了。

# CODE

我把核心部分的代码粘贴到这儿吧，剩下的就是点非常简单的代码了，输入输出、定义变量（数组、常量、结构体）、二分，你们自己写吧。


```cpp
bool check(double x)
{
	st[0] = -1e18; //初始化st数组，st是double类型，表示栈
	int s = 0;
	for(int i = 1; i <= n; i ++)
	{
		double now = a[i].x + x * a[i].v;//a是个结构体类型的数组，该结构体存了两个元素x和v，就是题目中的含义
		if(now > st[s]) st[++s] = now;
		else st[lower_bound(st + 1, st + s + 1, now) - st] = now;
	}
	return n - s <= k;
}
```

**请注意实数二分潜在的精度问题。**

---

### 题解 8：【题解】AT_cf_2015_morning_hard_h ありんこ

- 作者：hez_EX（UID 262620）
- 发布时间：2024-11-25 10:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7jy1it9m

最小值最大确实是二分。一般是想二分 + 贪心。但是这道题套的是 DP。不能直接 DP 的原因是，它是一个 2D1D 的转移，然而代价函数长这样：

$$t(i,j)=\frac{x_i-x_j}{v_j-v_i}$$

这个东笔者已经替你们思考了四个半小时了，它没有单调性、限制后的 1D 问题不是凸包、不满足四边形不等式。妥妥的 $\mathcal O(n^3)$ 优化不了。

考虑回二分，二分能让我们得到什么？多出来一个最低代价 $mid$ 的限制。于是要保证选出的任意 $i,j$ 满足 $\frac{x_i-x_j}{v_j-v_i}\ge mid$，于是就可以分离变量了，强令 $x_i<x_j$，得到 $x_j-x_i\ge (v_i-v_j)mid$，再化一下变量就分离啦：$x_j+v_j\cdot mid\ge x_i+v_i\cdot mid$，但要记住我们钦定了 $x_i<x_j$。

在 DP 之前，还要证一个东西。  
注意到如果某一小球 $i$ 能对碰撞答案产生贡献，必然由和其相邻的小球碰撞产生。证明：

对 $(i,i-1)$ 和 $(i,i+1)$ 的证明本质相同，只证 $(i,i+1)$ 的情况。

- 若 $v_i>v_{i+1}$，这两个能相创，如果有一个小球 $j$ 使得它和 $i$ 相创的时间早于 $i$ 和 $i+1$ 相创，则其必定和 $i+1$ 更早相创，于是不贡献答案；
- 若 $v_i\le v_{i+1}$ 则几乎和上面同理，甚至还少一个 $i$ 和 $i+1$ 相创的竞争条件。

![~~闵可夫斯基~~时空图](https://cdn.luogu.com.cn/upload/image_hosting/xjafbari.png)

于是令 $b_i=x_i+v_i\cdot mid$，约束化为了一个 $b$ 上的 LIS 问题，二分栈就做完了。时复 $\mathcal O(n\log n\log V)$，其中 $V$ 是值域上限。

### AC 代码
```cpp
#include <iostream>
#include <cstdio>
#include <cctype>
#include <algorithm>
#define ll long long
#define I_love_Hina return //Amano Hina
#define forever 0
using namespace std;
template<class T>
inline void read(T &x)
{
	char c=getchar();
	while(!isdigit(c)) c=getchar();
	while(isdigit(c)) x=x*10-48+c,c=getchar();
}
struct bal{int x,v;}b[100005];
int n,k;
const double eps=1e-8;
double a[100005],st[100005];
int top;
bool chk(double m)
{
	for(int i=1;i<=n;i++) a[i]=m*b[i].v+b[i].x;
	top=0;
	for(int i=1;i<=n;i++)
	{
		if(!top||st[top]<a[i])
		{
			st[++top]=a[i];
			if(top>=n-k) return true;
		}
		else st[lower_bound(st+1,st+top+1,a[i])-st]=a[i];
	}
	return false;
}
int main()
{
	read(n);read(k);
	for(int i=1;i<=n;i++)
	{
		read(b[i].x);read(b[i].v);
		char c=getchar();
		while(!isalpha(c)) c=getchar();
		if(c=='L') b[i].v=-b[i].v;
	}
	sort(b+1,b+n+1,[](bal u,bal v)->bool{return u.x<v.x;});
	double l=0,r=1e10,mid;
	while(r-l>eps)
	{
		mid=(l+r)/2;
		if(chk(mid)) l=mid;
		else r=mid;
	}
	if(l>1e10-1000) printf("Infinity");
	else printf("%07lf",l);
	I_love_Hina forever;
}
```

---

