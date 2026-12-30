# AT_abc225_e [ABC225E] フ

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc225_e

## 题目描述

在二维平面第一象限上有 $N$ 个“フ”字形。

第 $i$ 个“フ”字形（$1 \leq i \leq N$）由两条线段组成，分别连接 $(x_i-1, y_i)$ 与 $(x_i, y_i)$，以及 $(x_i, y_i-1)$ 与 $(x_i, y_i)$。

你可以从这 $N$ 个“フ”字形中选择 $0$ 个或多个进行删除。

请问，经过适当选择要删除的“フ”字形后，从原点能够完整看到的“フ”字形的最大数量是多少？

这里，从原点能够完整看到某个“フ”字形（记为第 $i$ 个）的充要条件如下：

- 以原点、$(x_i-1, y_i)$、$(x_i, y_i)$、$(x_i, y_i-1)$ 为顶点的四边形的内部（不包括边界）与其他任何“フ”字形没有公共部分。

## 输入格式

输入按以下格式从标准输入读入。

> $N$  
> $x_1\ y_1$  
> $x_2\ y_2$  
> $\vdots$  
> $x_N\ y_N$

## 输出格式

输出从原点能够完整看到的“フ”字形的最大数量。

## 样例

### 样例输入 #1

```text
3
1 1
2 1
1 2
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
10
414598724 87552841
252911401 309688555
623249116 421714323
605059493 227199170
410455266 373748111
861647548 916369023
527772558 682124751
356101507 249887028
292258775 110762985
850583108 796044319
```

### 样例输出 #2

```text
10
```

## 提示

### 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq x_i, y_i \leq 10^9$
- $(x_i, y_i) \neq (x_j, y_j)\ (i \neq j)$
- 所有输入均为整数

### 样例解释 1

当删除第 $1$ 个“フ”字形时，从原点可以看到第 $2$ 个和第 $3$ 个“フ”字形，共 $2$ 个，这是最大值。如果一个都不删，则从原点只能看到第 $1$ 个“フ”字形。

### 样例解释 2

不删除任何“フ”字形是最优的选择。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：[题解]AT_abc225_e [ABC225E] フ

- 作者：WaterSun（UID 383395）
- 发布时间：2023-02-17 14:19
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/xd3crfml

# 思路

对于每一个 `7`，我们都可以抽象为这样一个图形：

![](https://cdn.luogu.com.cn/upload/image_hosting/44ywm62c.png)

如果有两个 `7`，无论它是否有重合部分，红色部分是不需要判断的，只需要看绿色的部分。

因此，我们的问题就简化为了三角形，而不是四边形。

对于所有的 `7`，都有一个公共顶点：$(0,0)$ 点。

所以，我们可以引出一个叫斜率的概念来判断这些三角形是否有重合部分。

这里我们定义斜率为 $y$ 坐标与 $x$ 坐标的比值。

对于这道题，我们可以先看一下[P1803 凌乱的yyy / 线段覆盖](https://www.luogu.com.cn/problem/P1803)。

我们可以将这道题的三角形的斜率类比成线段，将绿色三角形的上面的那条边看做线段的左端点，下面的那条边看做线段的右端点。

然后，我们直接按照那题的贪心方法搞就行了。

我们判断两条边是否相交，我们直接判断斜率即可。

# code

```cpp
#include <bits/stdc++.h>
#define int long long
#define re register

using namespace std;

const int N = 2e5 + 10;
int n,l,ans;

struct node{
	int x;
	int y;
	int xx;
	int yy;
	bool operator <(const node &t) const{
		return yy * t.xx < t.yy * xx;//判断斜率，原式为：yy / xx < t.yy / t.xx，这里为了避免精度问题，通过移项将除法改变为乘法 
	}
}arr[N];

inline int read(){
	int r = 0,w = 1;
	char c = getchar();
	while (c < '0' || c > '9'){
		if (c == '-') w = -1;
		c = getchar();
	}
	while (c >= '0' && c <= '9'){
		r = (r << 3) + (r << 1) + (c ^ 48);
		c = getchar();
	}
	return r * w;
}

signed main(){
	n = read();
	for (re int i = 1;i <= n;i++){
		int a,b;
		a = read();
		b = read();
		arr[i] = {a,b - 1,a - 1,b};//存储两个点的坐标 
	}
	sort(arr + 1,arr + 1 + n);//排序 
	for (re int i = 1;i <= n;i++){
		if (arr[i].y * arr[l].xx >= arr[l].yy * arr[i].x){//判断两个角是否有相交 
			ans++;//更新
			l = i;
		}
	}
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 2：ABC225E

- 作者：Symbolize（UID 672793）
- 发布时间：2023-10-30 19:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pab9rlpv

# $\tt{Solution}$
首先我们需要做一下问题转化，非常容易发现能被原点直接看到，就意味着以 $(0,0),(x,y-1),(x,y),(x-1,y)$ 为顶点的四边形中不存在别的图形，所以我们可以将问题装化为、以原点为顶点的角的覆盖问题，决定角的是两条线段的斜率，所以可以根据斜率排序，然后使用线段覆盖的方法进行求解。

```cpp
#include<bits/stdc++.h>
#define int long long
#define pii pair<int,int>
#define x first
#define y second
#define rep1(i,l,r) for(int i=l;i<=r;i++)
#define rep2(i,l,r) for(int i=l;i>=r;i--)
const int N=1e6+10;
using namespace std;
int n,ans;
struct node
{
    int x,y;
	node(int a=0,int b=0){x=a,y=b;}
	bool operator<(const node &k)const{return x*k.y-y*k.x>0;}
	bool operator<=(const node &k)const{return x*k.y-y*k.x>=0;}
};
pair<node,node> a[N];
signed main()
{
	cin>>n;
	rep1(i,1,n)
	{
	    int x, y;
		cin>>x>>y;
		a[i]=make_pair(node(x-1,y),node(x,y-1));
	}
	sort(a+1,a+1+n);
	node last;
	rep1(i,1,n)
	{
		if(last<=a[i].y) 
		{
		    ++ans;
		    last=a[i].x;
		}
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 3：题解：AT_abc225_e [ABC225E] フ

- 作者：wqc2011（UID 739650）
- 发布时间：2025-03-23 21:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dki7gnkb

[题目传送门](https://www.luogu.com.cn/problem/AT_abc225_e)

[题目传送门(AT)](https://atcoder.jp/contests/abc225/tasks/abc225_e)

### 题意
给你 $n$ 个 $7$，你可以删掉任意个 $7$，问你从原点最多可以看到多少个 $7$。

注：$7$ 长这样
![7](https://cdn.luogu.com.cn/upload/image_hosting/gexrlq0h.png)

### 思路
我们可以注意到每一个 $7$ 有一个自己的范围，如下图：

![例子](https://cdn.luogu.com.cn/upload/image_hosting/ptmpup5x.png)

我们发现，如果一个 $7$ 可以被看到，它的范围里是不能有其他的，若把它的范围看作一个区间，这道题就变成了一道简单的区间覆盖问题，利用贪心解决即可。

还有，在实现过程中要注意精度问题。

### 代码如下

```cpp
#include<bits/stdc++.h>
#define int long long
#pragma GCC optimize(3)
using namespace std;
const int maxn = 200010;
const int inf = 1e9;
//unsigned long long 
//cout << fixed << setprecision(3)
//cout << setw(5) << 
//continue
struct S{
	int x, y, l, r;
}a[maxn];
struct S1{
	int id;
	bool p;
	int x, y;
}f[maxn * 2];
bool cmp(S1 a, S1 b){
	int sum1 = a.y * b.x, sum2 = b.y * a.x;
	if(sum1 != sum2) return sum1 > sum2;
	else {
		if(a.id == b.id) return a.p > b.p;
		return a.p < b.p;
	}
}

/*
y1 / x1
= y1 * x2
y2 / x2
= y2 * x1


*/
bool cmp1(S a, S b){
	if(a.l != b.l) return a.l < b.l;
	return a.r < b.r;
} 
bool vis[maxn];
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
	int n, cnt = 0;
	cin >> n;
	for(int i = 1;i <= n;i++){
		cin >> a[i].x >> a[i].y;
		cnt++;
		f[cnt].x = a[i].x - 1;
		f[cnt].y = a[i].y;
		f[cnt].id = i;
		f[cnt].p = 1;
		cnt++;
		f[cnt].x = a[i].x;
		f[cnt].y = a[i].y - 1;
		f[cnt].id = i;
	}
	sort(f + 1, f + 1 + cnt, cmp);
	for(int i = 1;i <= cnt;i++){
		if(f[i].p) a[f[i].id].l = i;
		else a[f[i].id].r = i;
	}
	sort(a + 1, a + 1 + n, cmp1);
	int old = 0, ans = 0;
	for(int i = 1;i <= n;i++){
		//cout << i << ' ' << a[i].l << ' ' << a[i].r << endl;
		if(old < a[i].l){
			old = a[i].r;
			ans++;
		}
		if(a[i].r < old){
			old = a[i].r;
		}
	}
	cout << ans;
    return 0;
}
/*
6
1 3
2 4
3 3
4 2
4 4
6 1
*/	
```
感谢阅读。

---

### 题解 4：题解：AT_abc225_e [ABC225E] フ

- 作者：cyntmeay（UID 836804）
- 发布时间：2025-07-24 08:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hcp06o7o

# [题目传送门](https://www.luogu.com.cn/problem/AT_abc225_e)
## 问题转换
首先，在去掉一部分 $7$ 之后，如果仍有从原点不完全可见的 $7$，那么我们也可以去掉这些 $7$，从而不改变从原点完全可见的 $7$ 的数目。

那这个问题就可以转换成给我们 $N$ 个 $7$，要去掉其中的一些 $7$，这样从原点就可以看到所有剩下的 $7$。求剩余 $7$ 的最大个数。

我们如果将每个 $7$ 视为一个区间，对应于其两个端点的[极角](https://baike.baidu.com/item/%E6%9E%81%E8%A7%92/12726003)，这样问题就变成了：给定有 $N$ 个区间。其中 $f(i,j)$ 为两个实数 $(i,j)$ 的函数，表示坐标 $(i,j)$ 的极角。最多可以从中选择多少个区间，使得没有两个不同的区间不重叠？

## 问题求解
发现这是一个经典的线段覆盖问题，不难想到使用贪心求解。

一直重复以下操作：

1. 设 $A_{\max}$ 为已经选定的区间（右端点）的最大坐标。如果还没有最左坐标为 $A_{\max}$ 或更大的区间，则选择一个最右坐标最小的区间。

2. 否则，如果没有最左坐标大于或等于 $A_{\max}$ 的区间，则终止程序。

为了让时间复杂度更优我们可以进行排序：按照区间最右侧坐标的递增顺序对 $N$ 个区间进行排序。复杂度是 $O(N \log N)$。

## 给出代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
int n;
int a[N];
int b[N];
struct node1{
	int x,y;
	node1(int X=0,int Y=1):x(X),y(Y){}
	bool operator < (const node1 &t) const {//进行排序
		return x*t.y<y*t.x;
	}
	bool operator <= (const node1 &t) const {
		return x*t.y<=y*t.x;
	}
};
int ans;
node1 s;
signed main(){
	scanf("%lld",&n);
	for(int i=0; i<n; i++){
		scanf("%lld%lld",&a[i],&b[i]);
	}
	vector<pair<node1,node1>> v(n);
	for(int i=0; i<n; i++){
		v[i]=make_pair(node1(b[i],a[i]-1),node1(b[i]-1,a[i]));
	}
	sort(v.begin(),v.end());//按照右端点递增排序
	for(auto i:v){
		if(s<=i.second){//统计是否合法
			ans++;//加入区间
			s=i.first;
		}
	}
	printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 5：ABC225E题解

- 作者：CarroT5656（UID 607102）
- 发布时间：2023-06-12 13:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qxi7lb0h

**题目大意**

在平面直角坐标系上有 $n$ 个 7，第 $i$ 个 7 被定义为连接 $(x_i-1,y_i)$ 与 $(x_i,y_i)$，以及 $(x_i,y_i-1)$ 与 $(x_i,y_i)$ 的两条线段。

现在让你删掉当中的一些 7，使得可以从原点完全看到所有的 7，问你最少需要删掉多少个。

完全看到指在 $(0,0)$，$(x_i-1,y_i)$，$(x_i,y_i)$，$(x_i,y_i-1)$ 四个点组成的四边形内部，不存在其它的 7。

**解法分析**

首先可以发现，一个 7 能否被看到，取决于由 $(x_i-1,y_i)$，$(x_i,y_i-1)$，$(0,0)$ 组成的三角形内部是否被其他三角形覆盖。

因为所有的三角形都存在一个公共点 $(0,0)$，所以可以知道，当两个三角形以原点为顶点的角重叠时，两个三角形也会重叠。

问题就转化成了：给定 $n$ 个以原点为顶点的角，选出当中的一些角使得角两两不重叠，问你最多可以选出多少个。

利用三角函数，你可以算出每个角的两条边与坐标轴的夹角。那么就可以以与坐标轴的两个夹角为一个区间，将问题转化为线段覆盖问题。

线段覆盖问题可以参考 [线段覆盖](https://www.luogu.com.cn/problem/P1803)。

**Code**

```cpp
#include<bits/stdc++.h>
#define ll long long
#define db long double
using namespace std;
ll n,ans,t;
struct node{db l,r;}a[200005];
bool cmp(node a,node b){return a.r<b.r;}
db f(db x,db y){//计算与 x 轴的夹角
	if(x==0) return 90.0;
	return atan((db)(1.0)*y/x);
}
int main(){
	scanf("%lld",&n);
	for(ll i=1;i<=n;i++){
		ll x,y;
		scanf("%lld%lld",&x,&y);
		a[i].l=f(x,y-1);
		a[i].r=f(x-1,y);
	}
	sort(a+1,a+n+1,cmp);
	for(ll i=1;i<=n;i++){//线段覆盖
		if(t==0||a[i].l>=a[t].r) t=i,ans++;
	}
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 6：[ABC225E] フ 题解

- 作者：DengDuck（UID 501947）
- 发布时间：2023-06-01 21:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/80tvrmpj

考虑两个四边形有重合部分的原因。

根据简单的一次函数知识不难得知，若两个点 $(x_1,y_1)$ 和 $(x_2,y_2)$ 组成的四边形满足两条边的斜率组成的区间有交，那么两个四边形有重合部分。

那么这就是一个区间覆盖问题，求最多选多少个无交的区间。

```cpp
#include <bits/stdc++.h>
#define LL long long
using namespace std;
const LL N = 1e6;
const LL inf = 1e18;
struct num 
{
    LL a, b;
} t = { 0, 1 };
struct node 
{
    num l, r;
} a[N];
LL n, ans, x, y;
bool comp(num a, num b) 
{ 
	return a.a * b.b <= b.a * a.b; 
}
bool comp2(num a, num b) 
{ 
	return a.a * b.b < b.a * a.b; 
}
bool cmp(node x, node y) 
{
    return comp2(x.r, y.r);
}
int main() {
    scanf("%lld", &n);
    for (int i = 1; i <= n; i++) 
    {
        scanf("%lld%lld", &x, &y);
        a[i].l = { y - 1, x }, a[i].r = { y, x - 1 };
    }
    sort(a + 1, a + n + 1, cmp);
    for (int i = 1; i <= n; i++) 
    {
        if (comp(t, a[i].l))t = a[i].r, ans++;
    }
    printf("%lld", ans);
}
```

---

### 题解 7：[ABC225E] フ 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2023-02-02 11:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a4jb3t2n

### 题意
在平面直角坐标系上有 $n$ 个 7，第 $i$ 个 7 被定义为连接 $(x_i-1,y_i)$ 与 $(x_i,y_i)$，以及 $(x_i,y_i-1)$ 与 $(x_i,y_i)$ 的两条线段。现在你能删掉任意个 7，求你最多能保留多少个 7，使得剩下的 7 都是能在原点被完全看到的。

第 $i$ 个 7 是能在原点被完全看到的定义为以 $(0,0),(x_i,y_i),(x_i-1,y_i),(x_i,y_i-1)$ 这四个点为顶点组成的四边形的内部（不包括边界）没有其他的 7。
### 思路
首先可以发现，一个 7 是否能在原点被完全看到，取决于以点 $A(x_i-1,y_i)$ 与点 $B(x_i,y_i-1)$ 以及原点 $O$ 组成的 $\angle{AOB}$ 内部是否有其他的 7。为什么与 $(x_i,y_i)$ 无关？因为坐标都是整数，即使碰到了 $(x_i,y_i)$ 也只算做边界。

然后这道题就可以变成：

给你 $n$ 个以原点为顶点的角，问你最多能选出多少个互不重叠的角。

然后我们看到了 [P1803](https://www.luogu.com.cn/problem/P1803)，考虑以相似的算法解决。

以 $n$ 个角的同一边为第一关键字，另一边为第二关键字，按顺时针（或逆时针）排序，按序寻找符合不重合的要求的角即可。

时间复杂度 $\mathcal{O}(n \log n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int maxn=200005;
struct Vector{
	ll x,y;
	Vector(ll _x=0,ll _y=0){
		x=_x,y=_y;
	}
	bool operator<(const Vector &o)const{ //利用叉积判断顺时针还是逆时针还是共线 
		return x*o.y-y*o.x>0;
	}
	bool operator<=(const Vector &o)const{
		return x*o.y-y*o.x>=0;
	}
};
ll n,ans;
pair<Vector,Vector> a[maxn];
int main(void){
	ios::sync_with_stdio(false);
	cin.tie(0); cout.tie(0);
	cin>>n;
	ll x,y;
	for(int i=1;i<=n;i++){
		cin>>x>>y;
		a[i]=make_pair(Vector(x-1,y),Vector(x,y-1));
	}
	sort(a+1,a+1+n);
	Vector last;
	for(int i=1;i<=n;i++){
		if(last<=a[i].second) ans++,last=a[i].first;
	}
	cout<<ans;
	return 0;
}
```

---

