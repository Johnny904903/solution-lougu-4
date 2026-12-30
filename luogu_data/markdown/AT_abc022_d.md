# AT_abc022_d [ABC022D] Big Bang

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc022_d

## 题目描述

自宇宙由宇宙大爆炸诞生以来，已知其一直在膨胀。

作为天文学家的高桥君，决定测量宇宙的膨胀速度。

高桥君在两个不同的日子里，观测了同样的 $N$ 颗星星的位置。星星的位置被记录为坐标平面上的点。也就是说，每一天的观测结果都是由 $N$ 个点组成的点集。

通过对比两次观测的结果，可以发现：对第一次观测得到的点集依次进行以下三种操作后，可以得到第二次观测的点集。

1. 沿同一方向平移相同的距离。
2. 以原点为中心旋转相同的角度。
3. 以原点为中心进行 $P$ 倍的相似放大（$1 \leq P$）。也就是说，将点 $(a, b)$ 变换为点 $(a \times P, b \times P)$，对所有点都执行此操作。

如果能够求出 $P$ 的值，就可以计算出膨胀速度。

然而，当高桥君准备求 $P$ 时，不小心丢失了记录各点对应星星的数据。

因此，他向你这位优秀的程序员寻求帮助。

给定第一次和第二次观测的结果，请你求出 $P$ 的值。

## 输入格式

输入以如下格式从标准输入给出：

> $N$  
> $Ax_1$ $Ay_1$  
> $Ax_2$ $Ay_2$  
> $\vdots$  
> $Ax_N$ $Ay_N$  
> $Bx_1$ $By_1$  
> $Bx_2$ $By_2$  
> $\vdots$  
> $Bx_N$ $By_N$

- 第 $1$ 行给出高桥君观测到的星星数量 $N$，满足 $2 \leq N \leq 10^5$。
- 接下来的 $N$ 行中，第 $i$ 行给出第一次观测到的第 $i$ 颗星的位置的 $x$ 坐标和 $y$ 坐标，分别为两个整数 $Ax_i, Ay_i$，满足 $-15,000 \leq Ax_i, Ay_i \leq 15,000$。
- 再接下来的 $N$ 行中，第 $i$ 行给出第二次观测到的第 $i$ 颗星的位置的 $x$ 坐标和 $y$ 坐标，分别为两个整数 $Bx_i, By_i$，满足 $-10^9 \leq Bx_i, By_i \leq 10^9$。
- 在第一次和第二次观测中，不会有多颗星星出现在同一个点上。
- 第一次观测到的第 $i$ 颗星和第二次观测到的第 $i$ 颗星不一定是同一颗星。

## 输出格式

请输出 $P$ 的值，输出一行。如果输出的绝对误差或相对误差至少有一项不超过 $10^{-6}$，则视为正确。输出末尾需换行。

## 样例

### 样例输入 #1

```text
4
0 0
0 1
1 0
1 1
0 2
2 0
-2 0
0 -2
```

### 样例输出 #1

```text
2.8284271247
```

### 样例输入 #2

```text
6
3 4
1 3
4 3
2 2
0 1
2 0
5 5
-1 2
-1 -3
2 1
2 6
4 -3
```

### 样例输出 #2

```text
2.2360679775
```

## 提示

## 部分分

本题设有部分分。

- 对于满足 $1 \leq N \leq 3,000$ 的数据集，答对可得 $50$ 分。
- 对于满足 $1 \leq N \leq 10^5$ 的数据集，答对可再得 $50$ 分。总分为 $100$ 分。

## 样例解释 1

依次执行如下操作，可以将第一次观测的点集变换为第二次观测的点集：

1. 沿 $x$ 轴方向平移 $-0.5$，沿 $y$ 轴方向平移 $-0.5$。
2. 以原点为中心，顺时针旋转 $45^\circ$。
3. 以原点为中心放大 $2\sqrt{2}$ 倍。

因此 $P = 2\sqrt{2}$。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_abc022_d [ABC022D] Big Bang

- 作者：ming2023（UID 1103464）
- 发布时间：2024-10-31 12:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5pdzf8k7

考虑对两个区域分别求一次凸包。

根据题意，假设两次求得的面积分别是 $S_1,S_2$

那么根据平面图形的相似关系，有

$$S_1 \times p^2=S_2$$

故

$$p= \sqrt{\frac{S_2}{S_1}}$$

Code:

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=1e5+50;
const long double eps=1e-8;

struct Point
{
	long double x,y;
	
	Point(long double x=0,long double y=0):x(x),y(y){}
}a[N];

Point operator -(Point A,Point B){return Point(A.x-B.x,A.y-B.y);}
bool operator < (const Point& a,const Point& b){return a.x<b.x || (a.x==b.x && a.y<b.y);}

long double Cross(Point A,Point B)
{
	return A.x*B.y-B.x*A.y;
}

Point ch[N];
int main()
{
	int n;cin>>n;
	for(int i=0;i<n;i++) cin>>a[i].x>>a[i].y;
	
	//处理第一组数据
	sort(a,a+n);
	int m=0;
	for(int i=0;i<n;i++)//维护上凸壳
	{
		while(m>1 && Cross(ch[m-1]-ch[m-2],a[i]-ch[m-2])<=0) m--;
		ch[m++]=a[i];
	}
	int k=m;
	for(int i=n-2;i>=0;i--)//下凸包
	{
		while(m>k && Cross(ch[m-1]-ch[m-2],a[i]-ch[m-2])<=0) m--;
		ch[m++]=a[i];
	}
	if(n>1) m--;
	
	long double S1=0;//实际上还需要/2才是真正的面积
	for(int i=1;i<=m-2;i++)
	{
		Point a=ch[0],b=ch[i],c=ch[i+1];
		S1+=Cross(b-a,c-a);
	}
	
	memset(ch,0,sizeof(ch));
	m=0;
	for(int i=0;i<n;i++) cin>>a[i].x>>a[i].y;
	sort(a,a+n);
	
	for(int i=0;i<n;i++)//第二块 维护上凸壳
	{
		while(m>1 && Cross(ch[m-1]-ch[m-2],a[i]-ch[m-2])<=0) m--;
		ch[m++]=a[i];
	}
	k=m;
	for(int i=n-2;i>=0;i--)//第二块 下凸包
	{
		while(m>k && Cross(ch[m-1]-ch[m-2],a[i]-ch[m-2])<=0) m--;
		ch[m++]=a[i];
	}
	if(n>1) m--;
	
	long double S2=0;
	for(int i=1;i<=m-2;i++)
	{
		Point a=ch[0],b=ch[i],c=ch[i+1];
		S2+=Cross(b-a,c-a);
	}
	
	printf("%.9Lf\n",sqrt(S2/S1));
	return 0;
}
```

---

### 题解 2：题解：AT_abc022_d [ABC022D] Big Bang

- 作者：WASETL（UID 1367045）
- 发布时间：2026-03-26 21:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7f14xq1z

分析题目可知，题目的意思是给定两个相似的图形，但不告诉点的对应关系，求相似比。但两个图形的重心一定是对应的。所以我们可以求出两个图形的所有点到重心的和，再做比即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
const int N = 2e5 + 7;
int n;
pair<LL, LL> p1[N], p2[N];
pair<double, double> g1, g2;
double sum1, sum2;
int main() {
	ios :: sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for(int i = 1; i <= n; i ++) cin >> p1[i].first >> p1[i].second;
	for(int i = 1; i <= n; i ++) cin >> p2[i].first >> p2[i].second;
	for(int i = 1; i <= n; i ++) {
		g1.first += p1[i].first;
		g1.second += p1[i].second;
		g2.first += p2[i].first;
		g2.second += p2[i].second;
	}
	g1.first /= n * 1.0, g1.second /= n * 1.0;
	g2.first /= n * 1.0, g2.second /= n * 1.0;
	for(int i = 1; i <= n; i ++) {
		sum1 += sqrt((p1[i].first - g1.first) * (p1[i].first - g1.first) +
			(p1[i].second - g1.second) * (p1[i].second - g1.second));
		sum2 += sqrt((p2[i].first - g2.first) * (p2[i].first - g2.first) +
			(p2[i].second - g2.second) * (p2[i].second - g2.second));
	}
	cout << setprecision(11) << sum2 / sum1;
	return 0;
}
```

---

### 题解 3：题解：AT_abc022_d [ABC022D] Big Bang

- 作者：Charged_Charge（UID 1497480）
- 发布时间：2026-03-26 13:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e0pd512r

## 思路：
这题考查凸包、相似图形。九年级下册，我们学到了图形的面积比等于相似比的平方比。由于题目给定的操作并不存在删点或加点，所以两次观察到的点所构成的凸包一定相似。设第一次观察到的点所形成的凸包的面积为 $s_1$，第二次观察到的点形成的凸包的面积为 $s_2$，于是 $P = \sqrt{\dfrac{s_2}{s_1}}$。此题结束。注意：不开 `long long` 会见祖宗，除了两个样例其他全部 `WA`。

## AC 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 1e5 + 10;
int n, idx, tot;
double a1, a2;
struct node {
	int x, y;
} a[N], b[N], st[N], pr[N];

bool cmp(node l, node r) {
	if (l.x != r.x) {
		return l.x < r.x;
	}

	return l.y < r.y;
}

double cross(node a, node b) {
	return a.x * b.y - a.y * b.x;
}

double side(node p, node p1, node a) {
	node x = {p1.x - p.x, p1.y - p.y};
	node y = {a.x - p.x, a.y - p.y};
	return cross(x, y);
}

signed main() {
	cin >> n;

	for (int i = 1; i <= n; i++) {
		cin >> a[i].x >> a[i].y;
	}

	sort(a + 1, a + 1 + n, cmp);

	st[1] = a[1], st[2] = a[2];
	idx = 2;

	for (int i = 3; i <= n; i++) {
		while (idx > 1 && side(st[idx - 1], st[idx], a[i]) <= 0) {
			idx--;
		}

		st[++idx] = a[i];
	}

	for (int i = 1; i < idx; i++) {
		pr[++tot] = st[i];
	}

	idx = 0;
	st[++idx] = a[n], st[++idx] = a[n - 1];

	for (int i = n - 2; i >= 1; i--) {
		while (idx > 1 && side(st[idx - 1], st[idx], a[i]) <= 0) {
			idx--;
		}

		st[++idx] = a[i];
	}

	for (int i = 1; i <= idx; i++) {
		pr[++tot] = st[i];
	}

	pr[++tot] = a[1];

	for (int i = 1; i < tot; i++) {
		a1 += cross(pr[i], pr[i + 1]);
	}

	a1 /= 2;

	for (int i = 1; i <= n; i++) {
		cin >> b[i].x >> b[i].y;
	}

	sort(b + 1, b + 1 + n, cmp);
	tot = 0, idx = 2;
	st[1] = b[1], st[2] = b[2];

	for (int i = 3; i <= n; i++) {
		while (idx > 1 && side(st[idx - 1], st[idx], b[i]) <= 0) {
			idx--;
		}

		st[++idx] = b[i];
	}

	for (int i = 1; i < idx; i++) {
		pr[++tot] = st[i];
	}

	idx = 0;
	st[++idx] = b[n], st[++idx] = b[n - 1];

	for (int i = n - 2; i >= 1; i--) {
		while (idx > 1 && side(st[idx - 1], st[idx], b[i]) <= 0) {
			idx--;
		}

		st[++idx] = b[i];
	}

	for (int i = 1; i <= idx; i++) {
		pr[++tot] = st[i];
	}

	pr[++tot] = b[1];

	for (int i = 1; i < tot; i++) {
		a2 += cross(pr[i], pr[i + 1]);
	}

	a2 /= 2;
	cout << fixed << setprecision(8) << sqrt(abs(a2) / abs(a1));
	return 0;
}
```

---

### 题解 4：AT_abc022_d

- 作者：Eirikr_（UID 562423）
- 发布时间：2023-08-25 16:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jzw0m3y1

# [ABC022D] Big Bang


## 大意

给你两个点集 $A,B$，保证两个点集形成的图像相似，求相似比。但我们不知道点的对应关系。

## 思路

首先我们不知道两幅图的点的对应关系，这让我们无从下手。因此我们迫切需要找到一个可以对应起来的点。假设我们找到的点分别为 $p,p'$（$p$ 在 $A$ 中，$p'$ 在 $B$ 中），我们不要求这两个点是已经存在的某个点，但我们要保证在两幅图中分别加入点 $p,p'$，这两幅图依然保持相似。

仔细思考得知，我们可以取所有点的平均值。即假设 $A$ 中的点的坐标为 $(x_1,y_1)(x_1,y_2)\dots(x_n,y_n)$，那么 $p$ 的坐标为 $(\overline{x_i},\overline{y_i})$（$\overline{x_i}$ 表示 $x_1\sim x_n$ 的平均数）。对于 $p'$ 我们也这样定义。因此我们就找到了两幅图中的一组对应点了！

现在事情就好办多了，我们找到两幅图中到对应点距离最远的（或者最近的）点 $q,q'$，求出 $p-q,p'-q'$ 距离之比即可。

## 代码

```C++
/*////////ACACACACACACAC///////////
       . Coding by Ntsc .
       . ToFind Chargcy .
       . Prove Yourself .
/*////////ACACACACACACAC///////////

//头文件
#include<bits/stdc++.h>

//数据类型
#define int long long
#define ull unsigned long long
#define db double
#define endl '\n'
//命名空间
using namespace std;
//常量
const int N=5e5+5;
const int M=1e3;
const int MOD=998244353;
const int INF=1e9;
//变量
double suma,sumb,sumx,sumy,disa,disb;
int n;

struct node{
	int x,y;
}a[N],b[N];

double dis( double x,double y,double a,double b){//注意x,y,a,b也是double
	return sqrt((x-a)*(x-a)+(y-b)*(y-b));
}

bool cmp(node a,node b){
	return dis(a.x,a.y,sumx,sumy)>dis(b.x,b.y,sumx,sumy);
}
bool cmp2(node a,node b){
	return dis(a.x,a.y,suma,sumb)>dis(b.x,b.y,suma,sumb);
}


signed main(){
    cin>>n;
    for(int i=1;i<=n;i++)cin>>a[i].x>>a[i].y,sumx+=a[i].x,sumy+=a[i].y;
    for(int i=1;i<=n;i++)cin>>b[i].x>>b[i].y,suma+=b[i].x,sumb+=b[i].y;
    sumx/=n;sumy/=n;suma/=n;sumb/=n;
//    cout<<sumx<<endl;
    
    sort(a+1,a+n+1,cmp);
    sort(b+1,b+n+1,cmp2);
    
//    for(int i=1;i<=n;i++)disa+=dis(sumx,sumy,a[i].x,a[i].y);
//    for(int i=1;i<=n;i++)disb+=dis(suma,sumb,b[i].x,b[i].y);
//    
    printf("%.10lf\n",1.00*dis(b[1].x,b[1].y,suma,sumb)/dis(a[1].x,a[1].y,sumx,sumy));
//    printf("%.8lf\n",disb/disa);
    
#ifdef PAUSE_ON_EXIT
    system("pause");
#endif
    return 0;
}

```

---

### 题解 5：没大家的份儿

- 作者：OIkawaRitsuko（UID 529262）
- 发布时间：2023-03-22 19:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qtjrsjcp

# Description
略。

# Solution
我们只想知道放大了多少倍而不是相似的结果，所以只需要求出两个图形的重心到各自个点欧几里得距离的和，再用第二次结果比上第一次结果就是膨胀的倍数了。

时间复杂度 $\Theta(n)$。

```cpp
/*

by L1rs1ngzN1sLyr

*/
std::pair<int,int>a[KI],b[KI];
int n=read();
double sumxa,sumxb,sumya,sumyb,ansa,ansb;
double dis(int x,int y,int sa,int sb)
{
    return std::sqrt((sa-x)*(sa-x)+(sb-y)*(sb-y));
}
int main()
{
    for(int i=1;i<=n;i++) a[i].first=read(),a[i].second=read();
    for(int i=1;i<=n;i++) b[i].first=read(),b[i].second=read();
    for(int i=1;i<=n;i++) sumxa+=a[i].first,sumxb+=b[i].first,sumya+=a[i].second,sumyb+=b[i].second;
    double s1=sumxa/n,s2=sumxb/n,s3=sumya/n,s4=sumyb/=n;
    for(int i=1;i<=n;i++)
    {
        ansa+=std::sqrt((s1-a[i].first)*(s1-a[i].first)+(s3-a[i].second)*(s3-a[i].second));
        ansb+=std::sqrt((s2-b[i].first)*(s2-b[i].first)+(s4-b[i].second)*(s4-b[i].second));
    }
    printf("%.12lf\n",ansb/ansa);
}
```

---

### 题解 6：题解： AT_abc022_d Big Bang

- 作者：Goodans（UID 1128458）
- 发布时间：2024-12-22 11:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f54d6xnu

# 问题分析
我们被要求通过两次观测到的星星位置来计算宇宙膨胀的比例因子 $P$。

已知的三个变换是：

* 平移：使得两次观测的点集合在平移后对齐。
* 旋转：绕原点旋转相同的角度。
* 放大：在原点为中心进行相似变换，即每个点的坐标乘以相同的比例 $P$。
我们需要通过这两组点来推断 $P$ 的值。

# 解题思路
假设我们知道两组点，分别为第一次观测的 $A$ 和第二次观测的 $B$，它们在经过平移、旋转和放大的操作后应该保持相对的几何结构。

我们将从以下几步入手来推导 $P$：

平移和旋转后的距离保持不变：

旋转不会改变点与点之间的相对距离。
平移也不会影响点之间的相对距离。
因此，我们可以通过比较两个点集合的相对距离来计算放大比例 $P$。

计算点对之间的距离： 对于每一对点 $(A_i, A_j)$，我们可以计算它们之间的欧几里得距离。在第二次观测中，经过旋转和放大后，所有的距离应当是第一次观测中对应距离的 $P$ 倍。

思路清晰，代码就不放了。

---

