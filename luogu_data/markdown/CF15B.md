# CF15B Laser

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：64000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF15B

## 题目描述

佩娅是科研学员中最负责任的科技工作者。所以她的上司叫她去用她们学院最先进的激光仪去做一个很智障的任务：去融化一块巧克力。

我们的激光仪包含了一个$ n * m $的网格和一个机械臂。机械臂上固定有两束垂直于网格的激光。这两束激光总是射♂向任意两个格子的中心。既然这两束激光被固定在了机械臂上，它们的运动都是有规律的。如果一束激光向一个方向运动，那么令一束激光也会和第一束激光进行一样的运动。

已知有这些条件：

- 一开始，整个网格都被$ n * m $的巧克力完全覆盖，而且两束激光从一开始就在网格的上方，且它们都是打开的。
- 一旦一束激光射向了一小块巧克力，它就会立即融化掉
- 每一次机械臂的矢量运动都和网格的边缘平行，而且每一次运动结束后，激光束都会指向一小块巧克力的中心。
- 无论任何时候，激光束都不能出巧克力的边缘。佩娅才不想成为第二个戈登·弗里曼博士（在半条命游戏系列里被射线射中变异了的游戏角色）呢。
- 一开始，题目会给你n和m，还有一开始被激光指着的巧克力网格（$ x1, y1 $）和（$ x2, y2 $），$ x $是行数，$ y $是列数。列和行号都从1开始计数。你的任务就是找出有多少点不能被激光融化。（激光可以随便运动）

## 输入格式

第一行包含一个整数$ t $（$ 1<=t<=10000 $），代表数据的组数。接下来有$ t $行，每行有6个整数：$ n, m, x1, y1, x2, y2 $, 它们都是用空格隔开的数 （$ 2<=n, m<=10^9, 1<=x1,x2<=n, 1<=y1,y2<=m $）。
我们给的数据保证坐标$ (x1, y1) $和$ (x2, y2) $是不相同的。

## 输出格式

有$ t $行，每行对应一个测试点的答案。

## 样例

### 样例输入 #1

```text
2
4 4 1 1 3 3
4 3 1 1 2 2
```

### 样例输出 #1

```text
8
2
```

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：CF15B Laser

- 作者：Mistybranch（UID 299086）
- 发布时间：2021-06-15 18:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/11ussthn

[传送门](https://www.luogu.com.cn/problem/CF15B)

题目大概意思是：有一个 $n \times m$ 的巧克力，还有两个点 $(x1,y1)$ 和 $(x2,y2)$，两个点只能同时移动，并且移动方向必须相同，两个点的位置的巧克力会被融化，问至少有多少点不被融化。

这道题是一道模拟题，思路可以说很清晰了，因为 $(x1,y1)$ 和 $(x2,y2)$ 与 $(x1,y2)$ 和 $(x2,y1)$ 效果是一样的，所以不妨把两点变为“左下右上”的形式。

```cpp
if (x_1 > x_2) {
	swap(x_1, x_2);
}

if (y_1 > y_2) {
	swap(y_1, y_2);
}
```

下面以样栗为栗说思路：

```
4 4 1 1 3 3
```
- 先看这一组数据，是一个 $4 \times 4$ 的巧克力。

![](https://cdn.luogu.com.cn/upload/image_hosting/m8yyhw4h.png)

- 两个点坐标分别为 $(1,1)$ 和 $(3, 3)$（到此为止都是废话）：

![](https://cdn.luogu.com.cn/upload/image_hosting/u45dd8g4.png)

- 现在我们要计算出这两点最多能走到多少个位置。

1. 我们会发现左下角的点的下限为 $(1,1)$，也就是这个巧克力的左下角，那么这两个点可以往下走 $0$ 格，往左走 $0$ 格。

2. 同理，右上角的点的上限为 $(4,4)$，也就是这个巧克力的右上角，那么这两个点可以往上走 $1$ 格，往右走 $1$ 格。

3. 那么最后的长宽分别为 $x_1 + n - x_2$ 和 $y_1 + n - y_2$，记为 $a$ 和 $b$。

如图：

![](https://cdn.luogu.com.cn/upload/image_hosting/lzreim17.png)

```cpp
a = x_1 + n - x_2;
b = y_1 + m - y_2;
```

- 最后没被融化的点有 $8$ 个，也就是 $n \times m - 2 \times a \times b$ 个。

```cpp
res = (long long)n * m - 2 * a * b;
```

结束了？**并没有！**

我们来看下一组数据：
```
4 3 1 1 2 2
```
在这一组数据下，我们发现两个点所走的路径**有重叠**。如图。

![](https://cdn.luogu.com.cn/upload/image_hosting/xptvkms3.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/z0lcbfub.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/rqk8c3jn.png)

这种情况下我们就要加上重叠的部分，即为 $(a \times 2 - n) \times (b \times 2 - m)$。

```cpp
if (a * 2 > n && b * 2 > m) {
	 res += (a * 2 - n) * (b* 2 - m);
}
```
完整代码：
```cpp


#include <bits/stdc++.h>

int n, m, x_1, y_1, x_2, y_2;
long long a, b, res;

void swap (int &a, int &b) {
	int t;
	
	t = a;
	a = b;
	b = t;
}

int main () {
	int T;
	
    scanf("%d", &T);
    
    while (T--) {
        scanf("%d %d %d %d %d %d", &n, &m, &x_1, &y_1, &x_2, &y_2);
        
        if (x_1 > x_2) {
        	swap(x_1, x_2);
		}
		
		if (y_1 > y_2) {
			swap(y_1, y_2);
		}
        
        a = x_1 + n - x_2;
        b = y_1 + m - y_2;
        res = (long long)n * m - 2 * a * b;
        
        if (a * 2 > n && b * 2 > m) {
            res += (a * 2 - n) * (b* 2 - m);
        }
        
        printf("%lld\n", res);
    }
    
	return 0;
} 
```

---

### 题解 2：CF15B

- 作者：Qing_Niao（UID 378467）
- 发布时间：2022-07-31 09:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/62kgbspr

**Solution**

现在将 $(x_1, y_1)$ 设为左上的点，$(x_2, y_2)$ 设为右下的点。

可以发现，这两个点中的任意一个点可以走的点的数量都是 $[n - (x_2 - x_1)] \times [m - (y_2 - y_1)]$。那么答案就是 $n \times m - 2\times [n - (x_2 - x_1)]\times [m - (y_2 - y_1)]$，化简之后是 $n \times m - 2\times (n - x_2 + x_1)\times (m - y_2 + y_1)$。

但是两个点可以走的地方有可能有重叠。重叠的部分经过画图可以发现为 $\lbrace \lbrack 2\times (n - x_2 + x_1) - n \rbrack\times \lbrack 2\times (m - y_2 + y_1) - m \rbrack \rbrace$。

然后容斥原理即可。

**Code**

```cpp
// Think twice, code once.

#include <bits/stdc++.h>
#define int long long

using namespace std;

signed main() {
    int T;
    cin >> T;
    while (T --) {
        int n, m;
        cin >> n >> m;
        int x1, y1, x2, y2;
        cin >> x1 >> y1 >> x2 >> y2;
        if (x1 > x2) x1 ^= x2 ^= x1 ^= x2;
        if (y1 > y2) y1 ^= y2 ^= y1 ^= y2;
        int _1 = x1 + n - x2, _2 = y1 + m - y2;
        if (a * 2 > n && b * 2 > m)
            cout << n * m - 2 * a * b + (a * 2 - n) * (b * 2 - m);
        else
            cout << n * m - 2 * a * b << '\n';
    }
    return 0;
}

```

---

### 题解 3：CF15B Laser

- 作者：lizirui20131212（UID 1439545）
- 发布时间：2026-11-05 15:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ix8xzt87

# CF15B Laser 题解

## 题目大意

一个 $n\times m$ 的网格上盖满巧克力，机械臂上固定两束激光，分别指向 $(x_1,y_1)$ 和 $(x_2,y_2)$。机械臂可以平移，但两束激光的相对位置不变，且任何时刻两束激光都不能出界。激光扫过的格子会被融化，问最后有多少个格子不会被融化。

## 解题思路

记两束激光的行列距离为 $dx=|x_1-x_2|, dy=|y_1-y_2|$

因为两束激光的相对位置固定，所以它们是一起平移的。

先单独考虑一束激光。它自己不能出界，同时另一束也不能出界。由于两束激光在行方向相差 $dx$，所以这一束激光在行方向能活动的区间长度为 $n-dx$；同理列方向能活动的区间长度为 $m-dy$。

因此，单独一束激光能扫到的区域是一个大小为 $(n-dx)\times(m-dy)$ 的矩形。

两束激光各自都会扫出这样一个矩形，且两个矩形大小相同，只是相对平移了 $(dx,dy)$。所以被融化的格子数就是这两个矩形的并集大小。

两个矩形的面积之和为 $2(n-dx)(m-dy)$

它们的重叠部分在行方向长度为 $\max(0,n-2dx)$，列方向长度为 $\max(0,m-2dy)$，所以重叠面积为 $\max(0,n-2dx)\times\max(0,m-2dy)$

由容斥原理，被融化的格子数为 $2(n-dx)(m-dy)-\max(0,n-2dx)\max(0,m-2dy)$

总格子数是 $nm$，于是答案为 $nm-2(n-dx)(m-dy)+\max(0,n-2dx)\max(0,m-2dy)$

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int T;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>T;
	while(T--){
		int n,m,x1,x2,y1,y2;
		cin>>n>>m>>x1>>y1>>x2>>y2;
		int dx=abs(x1-x2),dy=abs(y1-y2);
		int cover=max(0LL,n-2*dx)*max(0LL,m-2*dy);
		cout<<n*m-2*(n-dx)*(m-dy)+cover<<"\n"; 
	}
	return 0;
}
```

---

### 题解 4：题解：CF15B Laser

- 作者：Echo_10010（UID 1548213）
- 发布时间：2026-08-05 17:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2gqexir3

[CF15B Laser](https://www.luogu.com.cn/problem/CF15B)

 对这题的一点小看法：

题意很容易读懂：给出一个 $n \times m$ 的范围和两点坐标，这两点只能沿着坐标轴方向运动，求不可达点的数量。

分析题目*~~瞪眼法~~*可知：翻转两点坐标（即把整个坐标系翻转 $180^\circ$）和同时平移两点不影响最后的答案。

那么我们就可以把一点先移到一角（记为 $A$ 点），这样我们只需要移动另一点（记为 $B$ 点），就可以很方便地求可达到点的数量。

具体地，平移后 $A$ 点固定在 $(1,1)$，$B$ 点坐标变为 $(x_2,y_2)$，那么 $A$ 点可以走到的位置是矩形 $(1,1) \sim (n-x_2+1,m-y_2+1)$，$B$ 点可以走到的位置是矩形 $(x_2,y_2) \sim (n,m)$。两矩形的面积均为 $a \times b$，其中 $a=n-x_2+1$，$b=m-y_2+1$。因此初始不可达点数为 $n \times m - 2ab$。

最后需要注意 $A$ 点可能会达到 $B$ 点走过的位置，需要减去重复的部分，如果 $2a \ge n$ 且 $2b \ge m$，则两矩形有重叠，重叠面积为 $(2a-n)(2b-m)$，需要加上。这个判断条件也很简单，在纸上简单画一画就能搞明白。

本人比较菜，有些地方可能会有错误，欢迎指正。

AC 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
ll n,m,t,sum;
int main()
{
  ios::sync_with_stdio(0);
  cin.tie(0);
  cin>>t;
  while(t--)
  {
      ll x1,x2,y1,y2;
      cin>>n>>m>>x1>>y1>>x2>>y2;
      // 分为左上右下
      if(x1>x2)swap(x1,x2);
      if(y1>y2)swap(y1,y2);
      // 平移两点至左上为 (1,1) 处
      x2-=x1-1;
      y2-=y1-1;
      x1=1,y1=1;
      // 左上为 (1,1)，只需考虑右下移动，求出对应的矩阵的边长
      ll a,b;
      a=n-x2+1;
      b=m-y2+1;
      sum=n*m-2*a*b;
      // 考虑矩阵是否有重叠，有重叠则加上多减的部分
      if(a*2>=n&&b*2>=m)
      {
          sum+=(2*a-n)*(2*b-m);
      }
      cout<<sum<<endl;
  }
  return 0;
}
```

---

### 题解 5：CF15B 题解

- 作者：YNH_QAQ（UID 1105650）
- 发布时间：2023-10-10 23:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lc8sy1xq

[传送门](https://www.luogu.com.cn/problem/solution/CF15B)
### 题目意思
有一块巧克力，有两个移动方向相同并同时移动的点。两个点位置的巧克力会被融化，求所有位置走遍后**最少**还剩多少块，能融化的一定要融化。

### 思路
计算能走到多少个位置，分相交于不相交两种情况。

$(x1,y1)$ $(x1,y1)$ 和 $(x2,y2)$ $(x2,y2)$ 与 $(x1,y2)$ $(x1,y2)$ 和 $(x2,y1)$ $(x2,y1)$ 效果是一样的，把两点变成左上一个，右下一个。

### 样例解释
![](https://cdn.luogu.com.cn/upload/image_hosting/9m3pal7s.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/pxk3c0ou.png)

~~~cpp
//ACcode
#include<bits/stdc++.h>
using namespace std;
long long t;
int main(){
	cin>>t;
	while(t--){
		long long n,m,x1,x2,y1,y2;
		cin>>n>>m>>x1>>y1>>x2>>y2;
      if(x1>x2) swap(x1,x2);
	   if(y1>y2) swap(y1,y2);
        //计算长和宽
        long long a=x1+n-x2;
        long long b=y1+m-y2;
        long long sum=n*m-2ll*a*b;
        if(a*2>n&&b*2>m) sum+=(a*2-n)*(b*2-m);
        cout<<sum<<endl;
    }
	return 0;
} 
~~~

---

### 题解 6：CF15B题解

- 作者：ncwzdlsd（UID 822239）
- 发布时间：2023-01-06 10:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/aimf6n6z

### 题意简述

有一块 $n\times m$ 的巧克力，两点只能同时移动，两点所占位置巧克力会融化，求所有位置走遍后还有几块巧克力。

### 思路

给定两个矩形，然后要计算两点所走位置的并集相对于全集的补集。每一个点都可以变成左上方的点或右下方的点。这里又到了~~喜闻乐见的~~分情况讨论时间：

- 两个所走的矩形不相交

- 两个所走的矩形有相交，需要处理重叠部分

处理很简单，浅浅地用一下基本的容斥原理即可。

### 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
int main()
{
    int T,n,m,x1,x2,y1,y2;
    cin>>T;
    while(T--)
    {
        cin>>n>>m>>x1>>y1>>x2>>y2;
        x2=abs(x2-x1);y2=abs(y2-y1);
        x1=0,y1=0;
        int x3=n-x2-1,x4=x3+x2,y3=m-y2-1,y4=y3+y2;
        long long ans=(long long)(x3-x1+1)*(y3-y1+1)+(long long)(x4-x2+1)*(y4-y2+1);
        if(x3>=x2 && y3>=y2) ans-=(long long)(x3-x2+1)*(y3-y2+1);
        printf("%lld\n",(long long)n*m-ans);
    }
    return 0;
}
```

---

### 题解 7：CF15B Laser 题解

- 作者：XL4453（UID 223559）
- 发布时间：2022-03-14 20:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zt06pup0

### $\text{Difficulty : 1800}$
---
### 解题思路：

简单容斥。

其实我们关心的是两个机械臂之间位移向量，可以直接通过 $|x_1-x_2|$ 和 $|y_1-y_2|$ 计算出来。

然后用这个向量，可以在左下角和右上角圈出两块大小为 $(n-|x_1-x_2|)(m-|y_1-y_2|)$ 的地。

但是这两块地当 $x\ge \left\lfloor\dfrac{n}{2}\right\rfloor$ 且 $y\ge \left\lfloor\dfrac{m}{2}\right\rfloor$ 的时候可能会重合，这时候重合的面积为 $(2x-n)(2y-m)$，从之前算出的面积减去这个面积就得到了能融化的面积，最后用总面积减一下就好了。

---
### 代码：

```cpp
#include<cstdio>
#include<algorithm>
using namespace std;
#define int long long
int T,x1,y1,x2,y2,x,y,n,m,ans;
signed main(){
	scanf("%I64d",&T);
	while(T--){
		scanf("%I64d%I64d%I64d%I64d%I64d%I64d",&n,&m,&x1,&y1,&x2,&y2);
		x=n-abs(x1-x2);y=m-abs(y1-y2);
		ans=2*x*y;
		if(2*x>n&&2*y>m)ans-=(2*x-n)*(2*y-m);
		printf("%I64d\n",n*m-ans);
	}
	return 0;
}
```

---

### 题解 8：题解 CF15B 【Laser】

- 作者：shao0320（UID 179600）
- 发布时间：2021-01-06 20:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4vhjrl84

教练拿去给初一$van♂$的题，临时起意拿过来考了考我们。

这题还蛮有意思的。

首先考虑这两个机械臂的可涂范围，一定是两个矩形，那么问题就转化为了这两个矩形的并。

考虑容斥。

其他情况是旋转对称的，因此只需考虑第一个在第二个的左下方的情况。

考虑这两个矩形实际上是一个以右上角为顶点的矩形和一个以左下角为顶点的矩形。

对着样例手玩一下很容易推出结论。

注意，当矩形边长大于$n/2$和$m/2$时需要减掉中间的矩形。

代码：

```cpp
#include<iostream>
#include<cstdio>
#include<cstring>
#define N 1000005
#define int long long
using namespace std;
int read()
{
	int x=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9'){x=(x<<3)+(x<<1)+(ch^48);ch=getchar();}
	return x*f;
}
int T,n,m,x1,x2,y1,y2;
int abss(int x)
{
	if(x<0)return -x;
	return x;
}
signed main()
{
	T=read();
	while(T--)
	{
		m=read();n=read();x1=read();y1=read();x2=read();y2=read();
		int a=abss(x1-x2)+1,b=abss(y1-y2)+1,ans=2*(m-a+1)*(n-b+1);
		//cout<<a<<" "<<b<<" "<<ans<<endl;
		int aa=(m-a+1),bb=(n-b+1);
		//cout<<aa<<" "<<bb<<" "<<ans<<endl;
		if(aa*2>=m&&bb*2>=n)ans-=(m-2*(a-1))*(n-2*(b-1));
		//cout<<ans<<endl;
		printf("%lld\n",n*m-ans);
	}
	return 0;
}
/*
1
3 3 3 2 1 1
1
9 6 6 5 3 1
wait a minute
*/
```

---

### 题解 9：题解 CF15B 【Laser】

- 作者：叶枫（UID 126772）
- 发布时间：2019-09-09 18:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pjamfadh

### 题意
给出$n\times m$的一块巧克力，再给出两个点，两点只能同时移动，两点所占位置巧克力会融化，问所有能走位置走遍之后还剩下几块巧克力。
### $Idea$
题目就是给两个矩形，然后算两个点所走位置的并集对于全集的补集。点都可以变成左上方一个点和右下方，然后可以分成两种情况。第一种是两个所走矩形不相交，第二种是相交。

如图
![0.001.jpg](https://img.langlangago.xyz/2019/09/09/5d762ca2319e8.jpg)
求蓝色部分的面积
### $Code$
```cpp
//n,m<=le9->m*n<=1e18，要开long long
signed main(){ 
	int T=read();
	while(T--){
		int n=read(),m=read(),x1=read(),yy=read(),x2=read(),y2=read();
		int a,b,sum;
		if(yy>y2) swap(yy,y2);
		if(x1>x2) swap(x1,x2);
		a=abs(x2-x1); b=abs(y2-yy);
		a=x1+n-x2; b=yy+m-y2;
		sum=a*b*2;
		if(a*2>n&&b*2>m) sum-=(a*2-n)*(b*2-m);
		sum=n*m-sum;
		printf("%I64d\n",sum);
	} 
	return 0;
}
```

---

