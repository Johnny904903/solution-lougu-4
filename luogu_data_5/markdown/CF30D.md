# CF30D King's Problem?

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF30D

## 题目描述

每一位真正的国王在他的一生中必须做四件事：征服世界、举办CF世界总决赛，在射击馆赢得粉色熊猫，以及周游他的王国。

King Copa 已经完成了前三件事。现在他只需要周游自己的王国。这个王国是一个坐标平面，每一个城市都是平面上的一个点。其中有n个城市的坐标是(x1​,0),(x2,0),...,(xn​,0)，而还有一个城市的坐标是(xn+1​,yn+1​) 。

国王从城市k开始他的行程。你的任务是为国王找到这样一条路径，可以访问所有城市，并且在所有可能的路径中最短的一条。允许访问同一城市两次，并且国王可以在任何城市结束他的旅行。在任何一对城市之间都有一条长度为两对应点间直线距离的路径。

## 输入格式

第一行中有两个整数n和k(1<=n<=10^5,1<=k<=n+1),其中n表示在x轴上的城市数，k表示起始城市的编号。第二行有n+1个数，表示xi。第三行只有一个数，表示yn+1.所有坐标都是整数，且绝对值小于10^6。没有两个城市重合。

## 输出格式

只有一个数，表示最短距离。若你的答案与标准答案的差小于10^-6，则答案判对。

## 样例

### 样例输入 #1

```text
3 1
0 1 2 1
1
```

### 样例输出 #1

```text
3.41421356237309490000
```

### 样例输入 #2

```text
3 1
1 0 2 1
1
```

### 样例输出 #2

```text
3.82842712474619030000
```

### 样例输入 #3

```text
4 5
0 5 -1 -5 2
3
```

### 样例输出 #3

```text
14.24264068711928400000
```

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解 CF30D 【King's Problem?】

- 作者：帅到报警（UID 71084）
- 发布时间：2018-07-14 19:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rme7jwhr

### 【题意描述】
这位国王有 n + 1 座城市，前 n 座都在一条直线上，而第 n + 1 座城市在直线外。国王现在在第 k 座城市，他要游历一边这 n + 1 座城市，每座城市最多走 2 次，求出他需要走的最短距离。

### 【分析】
1. 起点在第 n + 1 点时：只有两种情况：

①先向第 1 个点移动，再从 1 - n 移动；

②先向第 n 个点移动，再从 n - 1 移动；

因从此点向任何其他点移动后，都要先返回第 1 或 n 个点，然后遍历 1 - n。（可以自己简单证明一下）这样肯定比上面两种情况小。

2. 起点在 1 - n 时，需要遍历一遍：

因为在此点时会出现**先向左或右移动几次，再向 1 或 n 移动，再向 n + 1移动，再遍历剩下的点**出现不同的解的情况，但不能确定将何点作为转折点最优，所以要O(n)扫一遍得到结果。

### 【核心代码】
1、cal1表示从 n + 1 到 l ~ r 的最短距离，cal2表示从 k 到 l ~ r 再到 n + 1 的最短距离
```cpp
double d(int l)
{
    return sqrt((a[l] - a[n + 1]) * (a[l] - a[n + 1]) + y * y);
}

double cal1(int l, int r)
{
    return a[r] - a[l] + min(d(l), d(r));
}

double cal2(int l, int r)
{
    return a[r] - a[l] + min(d(l) + fabs(newtag - a[r]), d(r) + fabs(newtag - a[l]));
}
```

2、判断起点用不同情况解
```cpp
if(k == n + 1)
    {
        double ans = cal1(1, n);
		cout << ans;
    }
	else
    {
        double ans = cal2(1, n);
        for(int i = 1; i < n; i++)
        {
            ans = min(ans, min(cal1(1, i) + cal2(i + 1, n), cal2(1, i) + cal1(i + 1, n)));
        }
		cout << ans;
    }
```

### 【正解】
```cpp
#include <cmath>
#include <iomanip>
#include <cstdio>
#include <cstring>
#include <iostream>
#include <algorithm>
#define N 100100
using namespace std;
int n, k;
double newtag;
double a[N];
double ans;
double y;
double d(int l)
{
    return sqrt((a[l] - a[n + 1]) * (a[l] - a[n + 1]) + y * y);
}

double cal1(int l, int r)
{
    return a[r] - a[l] + min(d(l), d(r));
}

double cal2(int l, int r)
{
    return a[r] - a[l] + min(d(l) + fabs(newtag - a[r]), d(r) + fabs(newtag - a[l]));
}

int main()
{
// 	freopen("king.in", "r", stdin);
//  freopen("king.out", "w", stdout);
    cin >> n >> k;
   	cout << setprecision(10) << fixed;
    for(int i=1;i<=n+1;i++)
    {
        int x;
        scanf("%lf",&a[i]);
    }
    scanf("%lf",&y);
    newtag=a[k];
    sort(a + 1, a + n + 1);
    if(k == n + 1)
    {
        double ans = cal1(1, n);
		cout << ans;
    }
	else
    {
        double ans = cal2(1, n);
        for(int i = 1; i < n; i++)
        {
            ans = min(ans, min(cal1(1, i) + cal2(i + 1, n), cal2(1, i) + cal1(i + 1, n)));
        }
		cout << ans;
    }
}
```

---

### 题解 2：CF30D King's Problem?

- 作者：Dehydration（UID 661534）
- 发布时间：2023-05-15 17:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s3esxgih

## 前言：

~~洛谷什么都爬不到了，只好去 CF 去看，发现对了，就来写一下题解。~~

咳咳，想着加一个快读再来个吸氧看看 CF 里能跑几秒，结果洛谷爬到了！

这里是最优解。

[problem](https://www.luogu.com.cn/problem/CF30D)。

[比第2名快1倍的最优解](https://www.luogu.com.cn/record/list?pid=CF30D&orderBy=1&status=&page=1)。

## 思路：

其实就是贪心。

分情况讨论：

### \#1：

起点 $k=n+1$:

根据三角形不等式，肯定是走到 $1$ 或者 $n$ 点，然后直着走，直接判掉。

### \#2：

起点 $1\le k \le n$：

有两种情况。

1. 走到一头然后再调头走到另外一头然后走向 $n+1$ 号点。

另外一种是将数轴从一个点 $i$ 分开，

然后变成这个样子：

$1\dots i\dots {i+1}\dots k\dots n$。

这种先走向 $i+1$ 或者 $n$，然后再调头，走向 $n+1$，再走向 $1$ 或者 $i$ 之后走向 $i$ 或者 $1$。

或者

$1\dots i\dots i+1\dots n$。

这种跟上面差不多。

## 代码：

```c++
#include <bits/stdc++.h>
using namespace std;
int n,k,i,j,x[100001],s[100001],dl[100001],a,b;
double ans;
typedef int LL;
inline LL read()
{
	register LL x=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9'){
		if(c=='-') f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9') x=(x<<3)+(x<<1)+(c^48),c=getchar();
	return x*f;
}//快读
double dis(double x1,double y1,double x2,double y2)
{
       return sqrt((x1-x2)*(x1-x2)+(y1-y2)*(y1-y2));
}//算距离
bool cmp(int a,int b)
{
     return x[a]<x[b];
}//从小到大排序
double quicku(double s,double e)
{
       return e-s+min(dis(a,b,s,0),dis(a,b,e,0));
}
double quickd(double s,double m,double e)
{
       return min(m+e-2*s+dis(a,b,e,0),2*e-s-m+dis(a,b,s,0));
}//上面都是计算区间内距离
int main()
{
    n=read(),k=read();
    for (i=1;i<=n;i++) x[i]=read();
    a=read(),b=read();
    for (i=1;i<=n;i++) dl[i]=i;
    sort(dl+1,dl+1+n,cmp);
    if (k==n+1)//情况1
    {
        double SSS=x[dl[n]]-x[dl[1]]+min(dis(a,b,x[dl[n]],0),dis(a,b,x[dl[1]],0));
    	cout.setf(ios::fixed);
    	cout<<setprecision(50)<<SSS,putchar('\n');
       return 0;
    }//情况2
    for (i=1;i<=n;i++)
        if (dl[i]==k) 
        {
           k=i;
           break;
        }
    for (i=1;i<=n;i++) s[i]=x[dl[i]];
    ans=(s[n]-s[k])*2+s[k]-s[1]+dis(a,b,s[1],0);
    ans=min(ans,s[n]-s[1]+s[k]-s[1]+dis(a,b,s[n],0));
    
    //不同的i
    for (i=2;i<=k;i++)
        ans=min(ans,quicku(s[1],s[i-1])+quickd(s[i],s[k],s[n]));
    for (i=k;i<n;i++)
        ans=min(ans,quickd(s[1],s[k],s[i])+quicku(s[i+1],s[n]));
    cout.setf(ios::fixed);
    cout<<setprecision(50)<<ans,putchar('\n');
    return 0;
}
```

### 完美撒花！

---

### 题解 3：CF30D

- 作者：清小秋ovo（UID 355276）
- 发布时间：2022-01-06 18:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mpcgkym1

# CF30D

计算几何 + 贪心

## 题意
有 $n + 1$ 个点，其中 $n$ 个点都在数轴 $x$ 轴上。
求最短的从第 $k$ 个点开始的走过所有点的最短距离，允许重复。 $n ≤ 10^5$

## 题解

首先考虑起始点是第 $n+1$ 个点。

答案无非两种:

[![TzgeRH.png](https://s4.ax1x.com/2022/01/06/TzgeRH.png)](https://imgtu.com/i/TzgeRH)
[![TzgZJe.png](https://s4.ax1x.com/2022/01/06/TzgZJe.png)](https://imgtu.com/i/TzgZJe)

再考虑当起点处在数轴上时的情况: 

一定存在 $x$ 轴上某点 $k$，使得人先走遍 $1\sim k$，回来，再走遍 $k + 1\sim n$；

或者先走遍 $k +1\sim n$，回来，再走遍 $1\sim k$.
于是我们考虑 $2$ 个情况：

从点 $p$ 出发，走一个区间 $[l ,r]$。 

最佳方案显然是从 $p$ 到 $l$ 或 $r$ 中较近的一个，然后一路走到
对面。 距离是 $dist (a_l ,a_r ) + \min(dist(p,a_l ),dist(p,a_r ))$。

从点 $k$ 出发，走一个区间 $[l ,r]$，再回到 $p$。 最佳方案可以证明是从 $k$ 走到l或 $r$ 中的某一个，
然后走到对面，然后走到 $p$。 距离是 $|a_l-a_r| + \min(|a_k-a_l| +dist(r),| a_k-a_r |  +dist(l))$。

## 代码

```cpp
#include<cstdio>
#include<cmath>
#include<algorithm>
#include<cstring>
using namespace std;
 
int k,i,j,n;
double ans,x[100010],xp,yp,xk;
 
double C(int z){  return hypot(x[z]-xp,yp); }  
 
double A(int l,int r){  return x[r]-x[l]+min(C(l),C(r)); } //l->r->p 
 
double B(int l,int r){  return x[r]-x[l]+min(abs(xk-x[l])+C(r),abs(xk-x[r])+C(l)); }//k->l->r->p
 
void inlinework(){  //给定起点在轴上
  ans=B(1,n);  //起点为断点的情况
  for (i=2;i<=n;i++){ //从2开始 
    double t=min(A(1,i-1)+B(i,n),A(i,n)+B(1,i-1));
    if (t<ans) ans=t;
  }
}
 
void outlinework(){  //给定起点就是轴外点时必为最优
    ans=A(1,n);
}
        
int main()
{
    freopen("kings.in","r",stdin);
    freopen("kings.out","w",stdout);
    scanf("%d%d",&n,&k);
    for (i=1;i<=n;i++) scanf("%lf",&x[i]); 
    scanf("%lf%lf",&xp,&yp);
    xk=x[k];
    sort(x+1,x+n+1);
    if (k<=n) inlinework();
    else outlinework();
    printf("%.20lf\n",ans);
}
```

---

