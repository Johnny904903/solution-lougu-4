# AT_arc119_e [ARC119E] Pancakes

- 难度：提高+/省选−（difficulty=5）
- 标签：树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc119_e

## 题目描述

有 $N$ 张煎饼叠成了一座“煎饼塔”。最初，从上往下第 $i$ 张煎饼的大小为 $A_i$。作为厨师的高桥君可以对这座煎饼塔最多进行 $1$ 次如下操作：

- 选择整数 $l,\ r$，满足 $1 \leq l < r \leq N$，将从上往下第 $l,\ l+1,\ \dots,\ r$ 张煎饼的顺序反转。

这里，**难看的程度**定义如下，请你求出操作后可能得到的最小难看程度。

> 相邻两张煎饼大小之差的绝对值之和。  
>  也就是说，若操作后从上往下第 $i$ 张煎饼的大小为 $A'_i$，则难看程度为 $|A'_1 - A'_2| + |A'_2 - A'_3| + \cdots + |A'_{N-1} - A'_N|$。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $A_1$ $A_2$ $\cdots$ $A_N$

## 输出格式

输出操作后可能得到的最小难看程度。

## 样例

### 样例输入 #1

```text
5
7 14 12 2 6
```

### 样例输出 #1

```text
17
```

### 样例输入 #2

```text
3
111 119 999
```

### 样例输出 #2

```text
888
```

### 样例输入 #3

```text
6
12 15 3 4 15 7
```

### 样例输出 #3

```text
19
```

### 样例输入 #4

```text
7
100 800 500 400 900 300 700
```

### 样例输出 #4

```text
1800
```

### 样例输入 #5

```text
10
535907999 716568837 128214817 851750025 584243029 933841386 159109756 502477913 784673597 603329725
```

### 样例输出 #5

```text
2576376600
```

## 提示

## 限制条件

- $2 \leq N \leq 300000$
- $1 \leq A_i \leq 10^9$
- 所有输入均为整数

## 样例解释 1

选择 $l = 2,\ r = 5$ 进行操作后，煎饼的大小依次为 $7,\ 6,\ 2,\ 12,\ 14$。此时的难看程度为 $|7-6| + |6-2| + |2-12| + |12-14| = 1 + 4 + 10 + 2 = 17$。这是最小值，无论采用其他方式都无法使难看程度更小。

## 样例解释 2

对于本输入样例，不进行操作即可使难看程度最小。此时煎饼的大小依次为 $111,\ 119,\ 999$，难看程度为 $|111-119| + |119-999| = 8 + 880 = 888$。

## 样例解释 3

选择 $l = 3,\ r = 5$ 进行操作后，煎饼的大小依次为 $12,\ 15,\ 15,\ 4,\ 3,\ 7$。此时的难看程度为 $|12-15| + |15-15| + |15-4| + |4-3| + |3-7| = 3 + 0 + 11 + 1 + 4 = 19$，这是最小值。

## 样例解释 4

选择 $l = 2,\ r = 4$ 进行操作后，煎饼的大小依次为 $100,\ 400,\ 500,\ 800,\ 900,\ 300,\ 700$，此时难看程度为 $1800$。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：[ARC119E] Pancakes题解

- 作者：Roy_Kafe（UID 553659）
- 发布时间：2023-08-07 17:05
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/k9dw0cha

被反转的区间中，只有两端真正被影响了，其余的贡献不变。

因此，此题本质是说给若干二元组，可选择两个二元组，交换其中一个的第一项和另一个的第二项，最小化每个二元组元素差之和。

考虑二元组元素差的几何意义，即数轴上的线段长度。我们发现两个二元组表示的线段如果方向一致且相交，那么交换之后相当于去掉了相交部分。那么此题就变成了求线段最大相交。针对两个方向的线段，我们计算两次即可。

```
#include <bits/stdc++.h>
#define lowbit(x) (x & (-x))
#define max(a, b) ((a > b) ? a : b)
#define min(a, b) ((a < b) ? a : b)
using namespace std;
const int N = 300010;
long long n, a[N], org, ans, cnt, minn = 2e9, maxn = -2e9;
struct node
{
	long long st, en;
	bool operator < (const node &w) const {return st < w.st;}
}b[N];
inline void work()
{
	b[cnt + 1].st = b[cnt + 1].en = 0;
	sort(b + 1, b + cnt + 1);
	long long bj = -1, num = 0;
	for(int i = 1; i <= cnt; ++i)
	{
		num = max(num, min(bj, b[i].en) - b[i].st);
		bj = max(bj, b[i].en);
	}
	ans = min(ans, org - num * 2);
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for(int i = 1; i <= n; ++i) cin >> a[i], minn = min(minn, a[i]), maxn = max(maxn, a[i]);
	for(int i = 1; i < n; ++i) org += abs(a[i + 1] - a[i]);
	ans = org;
	for(int i = 1; i < n; ++i) ans = min(ans, org - abs(a[i] - a[i + 1]) + abs(a[1] - a[i + 1]));
	for(int i = n; i > 1; --i) ans = min(ans, org - abs(a[i] - a[i - 1]) + abs(a[n] - a[i - 1]));
	cnt = 0;
	for(int i = 1; i < n; ++i) if(a[i] <= a[i + 1]) b[++cnt].st = a[i], b[cnt].en = a[i + 1];
	work();
	cnt = 0;
	for(int i = n; i > 1; --i) if(a[i] <= a[i - 1]) b[++cnt].st = a[i], b[cnt].en = a[i - 1];
	work();
	cout << ans << endl;
	return 0;
}

```

---

### 题解 2：题解：AT_arc119_e [ARC119E] Pancakes

- 作者：TLE_AK（UID 788951）
- 发布时间：2024-08-27 01:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/aig0oo3e

### 题意
给定一个序列 $A$ 现在你可以反转一个区间 $[l,r]$，求反转后每两个相邻的绝对值之差的和最小值。
## 思路
首先发现反转后改变的仅有 $|A_l-A_{l－1}|$ 与 $|A_r-A_{r+1}|$，也就是说只要考虑 $l,r$ 即可。

注意到绝对值很烦人，考虑处理绝对值的差转化为数轴上对应线段（下图是一种情况）。  

![](https://cdn.luogu.com.cn/upload/image_hosting/yn3mab5c.png)

于是我们就把问题变为了：交换 $A_l,A_r$ 让两条线段总长度变小，讨论什么情况下会使代价变小(这里容易证明有对称性，所以假定 $l<r$）：

- 首先容易证明，$l,r$ 要么分别为最大最小，要么均不为最大最小，否则必定有一条线段交换后覆盖了另一条线段。这样减少了大部分分讨！

![](https://cdn.luogu.com.cn/upload/image_hosting/b3u7ityg.png)

- 其次也可以证明出两条线段**必须相交**。因为我们去掉的一定是一个相交部分。

![](https://cdn.luogu.com.cn/upload/image_hosting/7jvmqaf6.png)

所以我们得出了只有这两种情况（紫色为相交部分）：

![](https://cdn.luogu.com.cn/upload/image_hosting/og4078q7.png)

惊喜的发现两条线段代表下标偏序关系一样，求两遍最大线段交即可。

## 代码
注意边界讨论。
```
#include<bits/stdc++.h>
using namespace std;
#define int long long

namespace acac
{
	struct node
	{
		int l,r;
	}line[600010],line2[600010];
	
	bool cmp(node a,node b)
	{
		if(a.l==b.l)return a.r<b.r;
		return a.l<b.l;
	}

//最大交
	int sovle(node line[],int n)
	{
		sort(line+1,line+1+n,cmp);
		int maxr=line[1].r,ans=0;
		for(int i=2;i<=n;i++)
		{
		//	cout<<line[i].l<<' '<<line[i].r<<endl;
			ans=max(ans,min(line[i].r,maxr)-line[i].l);
			maxr=max(line[i].r,maxr);
		}
		return ans;
	}

	int A[300010];

	int main()
	{
		int n,ans=0,len=0,len2=0,sum=0;
		scanf("%d",&n);
		for(int i=1;i<=n;i++)
		{
			scanf("%d",&A[i]);
			ans+=abs(A[i]-A[i-1])*(i!=1);
		}
  //计算不反转贡献
		sum=ans;
		for(int i=1;i<n;i++)
		{
//讨论于1,n翻转
			if(i>1)ans=min(ans,sum-abs(A[i]-A[i+1])+abs(A[1]-A[i+1]));
			if(i>1)ans=min(ans,sum-abs(A[i]-A[i-1])+abs(A[n]-A[i-1]));
			if(A[i]<A[i+1])line[++len]={A[i],A[i+1]};
			else line2[++len2]={A[i+1],A[i]};
			
		}
	//	cout<<ans<<endl;
		ans=min(ans,sum-max(sovle(line,len),sovle(line2,len2))*2);
		cout<<ans;
		return 0;
	}
}
#undef int
int main()
{
	acac::main();
	return 0;
}
```

---

### 题解 3：ARC119E 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-01 20:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/p0zzf2kf

感觉挺典的，~~为啥有 2500 啊（~~

观察发现，反转序列对 $\sum\limits_{i=1}^{n-1} |a'_i - a'_{i+1}|$ 影响不大。具体而言，设反转了 $a_l \sim a_r$，记 $s = \sum\limits_{i=1}^{n-1} |a_i - a_{i+1}|$，那么 $s' = s - |a_{l-1} - a_l| - |a_r - a_{r+1}| + |a_l - a_{r+1}| + |a_{l-1} - a_r|$（特判 $l = 1 \lor r = n$）。

则现在就是要找到一组 $(l,r), 2 \le l \le r < n$，使得 $s'$ 最小。对后两项拆绝对值之后化成三维偏序的形式，因此跑四遍 cdq 即可。

时间复杂度 $O(n \log^2 n)$。cdq 内使用归并排序、树状数组，可以通过。

[code](https://atcoder.jp/contests/arc119/submissions/41098176)

---

### 题解 4：题解：AT_arc119_e [ARC119E] Pancakes

- 作者：Eric998（UID 678534）
- 发布时间：2026-03-17 12:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dinvn3vq

考虑将相邻的两个数视作箭头。交换只影响两边的数。画一下就知道，两个箭头若方向相同，则交换之可以产生等于其交长度二倍的贡献；若方向不同，则交换了一定更劣。

这样就变成求一些区间中选出两个最大的交。枚举交的左端点，维护包含该点的区间的全部右端点，则这个集合的次大值就对应了至少两个区间的交。

---

### 题解 5：题解：AT_arc119_e [ARC119E] Pancakes

- 作者：Imerance1018（UID 1016560）
- 发布时间：2026-10-28 23:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hx76ggl6

E<B 的都来了。

判掉反转的是前后缀的情况，那么假如反转 $[l,r]$，答案增加了 $|a_r-a_{l-1}|+|a_{r+1}-a_{l}|-|a_{r+1}-a_r|-|a_{l}-a_{l-1}|$，我们令 $s=r+1$，$t=l$，$x_i=a_i$，$y_i=a_{i-1}$，$v_i=|a_i-a_{i-1}|$，则我们需要最小化的就是 $|x_s-x_t|+|y_s-y_t|-v_s-v_t$。我们甚至不关心 $s$ 和 $t$ 的大小关系，对 $x$ 扫描线，用 BIT 求前后缀最值即可。复杂度 $O(n \log n)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define inf 1e18
#define rep(i,a,b) for(int i=(a);i<=(int)(b);i++)
#define lb(x) ((x) & -(x))
using namespace std;
const int N=3e5+10;
int n,a[N],ans;
int tx[N],ty[N],val[N],p[N];
int m,lsh[N];

struct BIT
{
    int val[N];
    void clear(){rep(i,1,m) val[i]=inf;}
    void upd(int x,int v){for(;x<=m;x+=lb(x)) val[x]=min(val[x],v);}
    int get(int x){int res=inf; for(;x;x-=lb(x)) res=min(res,val[x]); return res;}
}tr1,tr2;
signed main()
{
    ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    cin>>n;
    rep(i,1,n) cin>>a[i];
    int sum=0;
    rep(i,2,n) sum+=abs(a[i]-a[i-1]);
    ans=sum;
    rep(i,2,n) ans=min(ans,sum-abs(a[i]-a[i-1])+abs(a[i]-a[1]));
    rep(i,1,n-1) lsh[++m]=a[i],ans=min(ans,sum-abs(a[i]-a[i+1])+abs(a[i]-a[n]));
    sort(lsh+1,lsh+m+1),m=unique(lsh+1,lsh+m+1)-lsh-1;
    rep(i,2,n) tx[i]=a[i],ty[i]=lower_bound(lsh+1,lsh+m+1,a[i-1])-lsh,val[i]=abs(a[i]-a[i-1]),p[i]=i;
    sort(p+2,p+n+1,[&](int x,int y){return tx[x]<tx[y];});
    tr1.clear(),tr2.clear();
    int res=0;
    rep(i,2,n)
    {
        int x=p[i];
        res=min(res,tr1.get(ty[x])+lsh[ty[x]]+tx[x]-val[x]);
        res=min(res,tr2.get(m-ty[x]+1)-lsh[ty[x]]+tx[x]-val[x]);
        tr1.upd(ty[x],-tx[x]-lsh[ty[x]]-val[x]),tr2.upd(m-ty[x]+1,lsh[ty[x]]-tx[x]-val[x]);
    }
    cout<<min(ans,sum+res)<<"\n";
    return 0;
}
``````
::::

---

### 题解 6：题解：AT_arc119_e [ARC119E] Pancakes

- 作者：SnowTrace（UID 580036）
- 发布时间：2024-09-04 13:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/83j2p4qq

首先你考虑一次操作就是把 $|a-b|+|c-d|$ 变成了 $|a-c|+|b-d|$。

把这些东西放到数轴上有很好的性质。

答案会变小当且仅当 $a<b,c<d$，或者 $a>b,c>d$，且 $[a,b]$ 和 $[c,d]$ 两个区间有交。

答案减少的部分就是两个区间的交乘上 2.

然后这个问题转化成了一个给定若干条线段求其最大交的问题。

这个问题很棘手。

你如果暴力去做是二维偏序，而且有很多个不等号，你还要写一个离散化然后处理。

一种简便方法是，我们不妨枚举左端点较大的那个区间。

设这个区间是 $[l,r]$。

然后就考虑左端点在 $l$ 前面的所有区间，你发现这时答案和较小的左端点具体在哪里根本没关系。

你只需要在前面找到一个右端点最大的然后和区间 $[l,r]$ 求交即可。


```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int inf = 1000000005;
int n;
int a[500005];
int ans,res,sum;
struct node{
	int l,r;
};
bool operator<(const node& a,const node& b){return a.l<b.l;}
vector<node>p;
void solve(){
	sort(p.begin(),p.end());
	res = 0;int mx = 0;
	for(auto x:p){
		res = max(res,min(mx,x.r)-x.l);
		mx = max(mx,x.r);
	}
	ans = min(ans,sum-res*2);
} 
signed main(){
	cin >> n;for(int i = 1;i<=n;i++)cin >> a[i];
	for(int i = 2;i<=n;i++)sum+=abs(a[i]-a[i-1]);
	ans = sum;
	for(int i = 1;i<n;i++)ans = min(ans,sum-abs(a[i]-a[i+1])+abs(a[1]-a[i+1]));
	for(int i = 2;i<=n;i++)ans = min(ans,sum-abs(a[i]-a[i-1])+abs(a[n]-a[i-1]));
	for(int i = 1;i<n;i++)if(a[i]<a[i+1])p.push_back((node){a[i],a[i+1]});
	solve();p.clear();
	for(int i = 1;i<n;i++)if(a[i]>a[i+1])p.push_back((node){a[i+1],a[i]});
	solve();
	cout << ans << endl; 
}
```

---

