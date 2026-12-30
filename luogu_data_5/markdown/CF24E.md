# CF24E Berland collider

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：1500 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF24E

## 题目描述

在 $x$ 轴上有 $n$ 个点，每个点向左或向右发射子弹，给定每个点的坐标 $x_i$ 和所发射子弹的飞行速度 $v_i$，问所有相向而行的的子弹中最短的相遇时间。

## 输入格式

第一行一个整数 $n$，之后 $n$ 行每行两个整数 $x_i$,$v_i$（以向右为正方向），表示每个子弹的初始坐标和速度。保证按 $x$ 递增的顺序输入。

## 输出格式

如果不会有子弹相遇，输出 `-1`，否则输出一个浮点数，要求与标准答案相差不超过 $10^{-9}$。

- $1 \leq n \leq 5 \times 10^5$。
- $|v_i|, |x_i| \leq 10^9$。
- $v_i \neq 0$。

## 样例

### 样例输入 #1

```text
3
-5 9
0 1
5 -1
```

### 样例输出 #1

```text
1.00000000000000000000
```

### 样例输入 #2

```text
6
1 3
2 3
3 3
4 -3
5 -1
6 -100
```

### 样例输出 #2

```text
0.02912621359223301065
```

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解 CF24E 【Berland collider】

- 作者：Siyuan（UID 49725）
- 发布时间：2018-04-19 22:13
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ghxgr5o3

## 本题思路：
1. 判断所有物体是否运动方向均一致，注意题目中的“**以坐标递增顺序列出**”，具体$\ O(n)$的判断方法见代码。
2. 很显然，此题正解是二分答案，下界为$\ 0$，上界为$\ 1e9$。循环的条件为`fabs(r-l)>1e-10`（答案误差在$\ 1e-9$）。
3. 每次二分得到一个**时间**，维护向右移动的物体的最大最终坐标$\ rr$。如果遇到向左运动的物体，那么计算它的最终坐标$\ ll$。如果$\ rr>ll$，说明有两者会相遇，更新答案上界。否则意味着此时的时间不满足条件，更新答案下界。

--------

### 代码如下：

$PS$：感谢 @浪浪更健康0106 的思路和代码参考

```
#include<cstdio>
#include<cmath>
#include<algorithm>
using namespace std;

const int MAXN=5*1e5+10;
int n,x[MAXN],v[MAXN];

int main()
{
	scanf("%d",&n);
	for(int i=1;i<=n;i++)
		scanf("%d%d",&x[i],&v[i]);
	bool flg=0;
	for(int i=1;i<=n;i++)
		if(v[i]>0)
		{
			for(int j=i+1;j<=n;j++)
				if(v[j]<0){flg=1;break;}
			break;
		}
	if(!flg)  return puts("-1"),0;
    
	double l=0,r=1e9;
	while(fabs(r-l)>1e-10)
	{
		double mid=(l+r)/2;
		double ll=0,rr=-1e30;
		bool flg=0;
		for(int i=1;i<=n;i++)
		{
			if(v[i]>0)  rr=max(rr,x[i]+v[i]*mid);
			else{
				//这样写是错的 -> ll=min(ll,x[i]+v[i]*mid);
                //因为这样可能会使结果变小，每次判断的应该是当前物体的最终坐标。
				ll=x[i]+v[i]*mid;
				if(rr>ll)
				{
					r=mid;
					flg=1;
					break;
				}
			}
		}
		if(!flg)  l=mid;
	}
	printf("%.20lf",r);
	return 0;
}
```

---

### 题解 2：题解：CF24E Berland collider

- 作者：Echo_10010（UID 1548213）
- 发布时间：2026-09-04 18:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8zlz6us5

[CF24E Berland collider](https://www.luogu.com.cn/problem/CF24E)
## 题目大意

给定 $n$ 个点，每个点有坐标 $x$ 和速度 $v$。速度为正的点向右移动，速度为负的点向左移动。

求任意一个正速度点和任意一个负速度点相遇的最短时间。如果不存在这样的点对，则输出 `-1`。

## 思路分析

### 问题转化

将每个点 $(x,v)$ 映射到二维平面上的点 $(x,-v)$。

- 若 $v>0$，则映射后的点位于 $x$ 轴下方，即 $y<0$。
- 若 $v<0$，则映射后的点位于 $x$ 轴上方，即 $y>0$。

设一个正速度点映射后为 $p_1=(x_1,-v_1)$，一个负速度点映射后为 $p_2=(x_2,-v_2)$。

当 $x_2\ge x_1$ 时，两点相遇的时间为：

$$
T=\frac{x_2-x_1}{v_1-v_2}
=\frac{x_2-x_1}{(-v_2)-(-v_1)}
=\frac{x_2-x_1}{y_2-y_1}.
$$

因此，问题转化为：对于每个正速度点，在横坐标不小于它的所有负速度点中，找到使横坐标差与纵坐标差之比最小的点。

### 凸壳优化

对于固定的正速度点，最优候选可以在右侧负速度点构成的凸壳上找到。因此，我们可以维护凸壳，减少需要考虑的候选点。

将正速度点和负速度点分别按照横坐标排序，然后从右向左枚举正速度点，同时维护候选负速度点的凸壳。

具体步骤如下：

1. 将所有横坐标不小于当前正速度点的负速度点依次加入凸壳。
2. 加入新点时，使用叉积判断凸性，并弹出不满足凸性要求的栈顶点。
3. 在凸壳上二分查找最优切点，计算相遇时间并更新答案。

由于正速度点按照横坐标从大到小枚举，符合条件的负速度点只会不断增多。每个负速度点最多入栈、出栈一次，因此维护凸壳的总时间复杂度为 $O(n)$。

### 二分查找

设当前正速度点为 $p$，凸壳上相邻的两个候选点为 $a$ 和 $b$。它们对应的相遇时间分别为：

$$
T_a=\frac{x_a-x_p}{y_a-y_p},
\qquad
T_b=\frac{x_b-x_p}{y_b-y_p}.
$$

由于分母均为正数，可以通过交叉相乘比较：

$$
T_a\le T_b
\iff
(x_a-x_p)(y_b-y_p)-(x_b-x_p)(y_a-y_p)\le 0.
$$

右侧的表达式就是向量 $\overrightarrow{pa}$ 与 $\overrightarrow{pb}$ 的叉积。因此，我们可以利用叉积比较相邻候选点的优劣，并结合凸壳的性质二分查找最优切点。

## 复杂度分析

- 排序的时间复杂度为 $O(n\log n)$。
- 维护凸壳的总时间复杂度为 $O(n)$。
- 每个正速度点进行一次二分查找，总时间复杂度为 $O(n\log n)$。

因此，总时间复杂度为 $O(n\log n)$，空间复杂度为 $O(n)$。

## AC 代码

```cpp
#include <bits/stdc++.h>
using namespace std;

#define fi first
#define se second
#define ll long long
#define ull unsigned long long

const int N = 1e6 + 10, mod = 998244353;

ll t, n, m;
pair<ll, ll> z[N], e[N], d[N];
ll k1, k2;
ll sum;

ll Cx(pair<ll, ll> z1, pair<ll, ll> z2, pair<ll, ll> z3) {
    ll x1 = z2.fi - z1.fi;
    ll y1 = z2.se - z1.se;
    ll x2 = z3.fi - z1.fi;
    ll y2 = z3.se - z1.se;
    return x1 * y2 - x2 * y1;
}

ll find(ll a) {
    ll res = 1;
    ll l = 1, r = sum, mid;

    while (l <= r) {
        mid = (l + r) / 2;

        if (Cx(z[a], e[mid], e[mid - 1]) <= 0) {
            res = mid;
            l = mid + 1;
        } else {
            r = mid - 1;
        }
    }

    return res;
}

void solve() {
    scanf("%lld", &n);

    for (int i = 1; i <= n; i++) {
        ll x, y;
        scanf("%lld%lld", &x, &y);

        if (y > 0) {
            z[++k1] = {x, -y};
        } else {
            d[++k2] = {x, -y};
        }
    }

    double ans = 1e12;

    if (k1 == 0 || k2 == 0) {
        printf("-1");
        return;
    } else {
        ll l = k2;

        sort(d + 1, d + k2 + 1);
        sort(z + 1, z + k1 + 1);

        e[0] = {2e9 + 1, -(2e9 + 1)};

        for (int i = k1; i >= 1; i--) {
            while (l > 0) {
                if (d[l].fi >= z[i].fi) {
                    while (sum >= 2) {
                        pair<ll, ll> z1 = e[sum];
                        pair<ll, ll> z2 = e[sum - 1];

                        if (Cx(z2, z1, d[l]) <= 0) {
                            sum--;
                        } else {
                            break;
                        }
                    }

                    e[++sum] = d[l];
                    l--;
                } else {
                    break;
                }
            }

            if (sum > 0) {
                ll x = find(i);
                double x1 = 1.0 * (e[x].fi - z[i].fi)
                          / (1.0 * e[x].se - z[i].se);
                ans = min(x1, ans);
            }
        }
    }

    if (ans < 1e10) {
        printf("%.10lf", ans);
    } else {
        printf("-1");
    }
}

int main() {
    t = 1;

    while (t--) {
        solve();
    }

    return 0;
}
```

---

### 题解 3：CF24E Berland collider 题解

- 作者：_lxy_（UID 225991）
- 发布时间：2021-11-15 20:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hmo440b7

### 分析

将时间二分，对于每一个二分得到的时间，从左至右搜每一个子弹，如果是从左往右飞的，就计算出它在这个时刻的坐标，取所有现坐标的最大值；如果是从右往左飞的，就看目前有没有从左往右飞的子弹此前能和它相遇，也就是比较它的现坐标是否小于从左往右飞子弹的现坐标最大值。如果能相遇，就更新答案，否则继续二分。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int MAXN=5e5+7;
inline void qread(){}template<class T1,class ...T2>
inline void qread(T1 &a,T2&... b)
{
	register T1 x=0;register bool f=false;char ch=getchar();
	while(ch<'0') f|=(ch=='-'),ch=getchar();
	while(ch>='0') x=(x*10)+(ch^48),ch=getchar();
	x=(f?-x:x);a=x;qread(b...);
}
template<class T>inline T qmax(const T &x,const T &y){return x>y?x:y;}
template<class T>inline T qmin(const T &x,const T &y){return x<y?x:y;}
long long n;
struct node
{
	long double x,v;
	node(){;}
	node(long double _x,long double _v):x(_x),v(_v){}
	bool operator < (const node &o)const{return x<o.x;}
}a[MAXN];
bool check(long double mid)
{
	long double mx=-1e30;
	for(int i=0;i<n;i++)
	{
		if(a[i].v>0) mx=qmax(mx,a[i].x+a[i].v*mid);
		else
		{
			long double t=(a[i].x+a[i].v*mid);
			if(t<mx) return true;
		}
	}
	return false;
}
long double ans;
signed main()
{
	qread(n);int i,j;
	for(i=0;i<n;i++) qread(a[i].x,a[i].v);
	long double l=0,r=1e9+7;
	while(r-l>=1e-10)
	{
		long double mid=(l+r)/2;
		if(check(mid)) ans=r=mid;
		else l=mid;
	}
	if(r==1e9+7) ans=-1;
	printf("%.10Lf\n",ans);
	return 0;
}
```

---

### 题解 4：题解 CF24E 【Berland collider】

- 作者：Graphcity（UID 148913）
- 发布时间：2020-12-05 17:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ba2grr69

## 思路

这道题求的就是这个式子的最小值：（ $x_1,v_1$ 为向右，$x_2,v_2$ 为向左 ）

$$\frac{x_2-x_1}{v_1-v_2}$$

等等...这个式子是不是有点像分数规划？

考虑二分时间。假设

$$\frac{x_2-x_1}{v_1-v_2}\le \text{mid}$$

那么就有

$$
\begin{matrix}
(x_2-x_1)\le \text{mid} \cdot (v_1-v_2) \\
x_2+ \text{mid} \cdot v_2 \le x_1 + \text{mid} \cdot v_1
\end{matrix}
$$

在之前将所有的子弹按照坐标从小到大排序，再按照这个关系二分判断即可。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int Maxn=int(5e5);

inline int read()
{
    char ch=getchar();
    int f=1,x=0;
    while(ch>'9' || ch<'0')
    {
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0' && ch<='9')
    {
        x=x*10+ch-'0';
        ch=getchar();
    }
    return x*f;
}

int n,typ[Maxn+5];
struct Node{int a,b;} k[Maxn+5];
inline int cmp(Node x,Node y) {return x.a<y.a;}

inline int Check(double mid)
{
    double res=-1e20; // 注意这里的值要十分小
    for(register int i=1;i<=n;++i)
    {
        if(typ[i]) res=max(res,k[i].a+mid*k[i].b);
        else if(k[i].a+mid*k[i].b<=res) return 1;
    }
    return 0;
}

int main()
{
    n=read();
    for(register int i=1;i<=n;++i)
        k[i].a=read(),k[i].b=read(),typ[i]=(k[i].b>0);
    double l=0.0,r=1e10;
    for(register int i=1;i<=100;++i) // 防止死循环
    {
        double mid=(l+r)/2;
        if(Check(mid)) r=mid;
        else l=mid;
    }
    if(r==1e10) printf("-1");
    else printf("%.12lf",l);
    return 0;
}
```

---

### 题解 5：题解 CF24E Berland collider

- 作者：XL4453（UID 223559）
- 发布时间：2021-10-10 10:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2knx9sz2

### 解题思路：

首先，要判断是否有相向而行且可能相遇的子弹，这个直接找出最左边的向右的子弹和最右边的向左的子弹的位置判断就行了。

考虑二分答案，二分出一个时间然后转化为可行性问题，即对于这一个时间判断出是否有区间相交。

区间相交可以使用 $O(n)$ 的判断方法，从左向右扫描所有的区间，维护最右边的向右飞的子弹，没当遇到一个向左的子弹，判断这两个位置是否有交集，有则可以预见，反之不行。

----
### 代码：

```cpp
#include<cstdio>
#include<iostream>
using namespace std;
long long n,x[500005],v[500005];
bool check(long double tim){
	long double rt=0,fi=0;
	for(int i=1;i<=n;i++){
		if(v[i]>0){
			if(fi==0)rt=(long double)x[i]+(long double)v[i]*tim;
			rt=max(rt,(long double)x[i]+(long double)v[i]*tim),fi=1;
		}else
		if(rt>=(long double)x[i]+(long double)v[i]*tim&&fi)return 1;
	}
	return 0;
}
int main(){
	scanf("%lld",&n);
	for(int i=1;i<=n;i++)
	scanf("%lld%lld",&x[i],&v[i]);
	long double l=0,r=1e9+5,ans,mid;
	while(r-l>=1e-10){
		mid=(l+r)/2;
		if(check(mid))r=mid,ans=mid;
		else l=mid;
	}
	if(r==1e9+5){
		printf("-1\n");
		return 0;
	}
	printf("%.20Lf",ans);
	return 0;
}
```

---

