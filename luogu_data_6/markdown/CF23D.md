# CF23D Tetragon

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF23D

## 题目描述

给定一个严格凸四边形的三条相等边的中点，请你还原出原始的四边形。

## 输入格式

第一行输入一个整数 $T$，表示测试数据的组数（$1 \le T \le 5 \times 10^4$）。  
接下来的 $T$ 行，每行输入 $x_1, y_1, x_2, y_2, x_3, y_3$，分别表示三条相等边中点的坐标（均为不超过 $10$ 的非负整数，且不同）。

## 输出格式

对于每组测试数据输出两行。  
若存在满足条件的四边形，第一行输出 YES，第二行输出四对数，表示四边形顶点的坐标，顺时针或逆时针输出均可。注意，四边形必须严格凸，即任意三点不能共线。  
输出的数值保留 $9$ 位小数。

若不存在这样的四边形，第一行输出 NO，第二行留空即可。

## 样例

### 样例输入 #1

```text
3
1 1 2 2 3 3
0 1 1 0 2 2
9 3 7 9 9 8
```

### 样例输出 #1

```text
NO

YES
3.5 1.5 0.5 2.5 -0.5 -0.5 2.5 0.5
NO
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：CF23D Tetragon

- 作者：yangmuguang（UID 1109605）
- 发布时间：2026-07-01 16:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/669dzb6x

## 题意
给定二维平面上的三个点，已知这三个点分别是三个相等长度线段的中点，且这三条线段是一个凸四边形的三个边，求这个凸多边形。
## 思路
[该题图示](https://www.desmos.com/geometry/1henzxpwgs?lang=en)

分类讨论 $A,B,C$ 三点所在线段（设为 $l_1,l_2,l_3$）哪两条不相交，即隔着第四边 $l_4$。此处假设是 $l_1,l_3$。显然，$l_1,l_2$ 交点 $E$ 在 $AB$ 的垂直平分线上，$l_2,l_3$ 交点 $D$ 在 $BC$ 的垂直平分线上。又因为 $BE=BD$，所以 $D$ 也一定在一条过 $F$ 的一条平行于 $AB$ 垂直平分线上，其中 $BF=\frac{1}{2}AB$ 且 $F$ 在 $AB$ 延长线上。这样就得到了 $D$ 的位置，倍长 $DB$ 得到 $E$，再分别倍长 $DC,EA$ 得到另外两个点得到四边形，最后判断是否是凸的即可。此处我使用了 $O(n^2)$ 判断，可以通过。
::::info[代码]
```
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define pb push_back
#define faster ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);ios_base::sync_with_stdio(0)
namespace ymg
{
	namespace geo
	{
		struct point
		{
			double x=0,y=0;
			bool flag=0;
		};
		struct line
		{
			double k=0,b=0;
			bool flag=0;
			bool ver=0;
		};
		struct polygon
		{
			basic_string<point>V;
		};
		istream& operator>>(istream& st,point& A)
		{
			st>>A.x>>A.y;
			return st;
		}
		istream& operator>>(istream& st,line& l)
		{
			st>>l.k>>l.b;
			return st;
		}
		istream& operator>>(istream& st,polygon& P)
		{
			for (ll i=0;i<P.V.size();i++)
			{
				st>>P.V[i];
			}
			return st;
		}
		ostream& operator<<(ostream& st,point A)
		{
			st<<A.x<<" "<<A.y;
			return st;
		}
		ostream& operator<<(ostream& st,line l)
		{
			st<<l.k<<" "<<l.b;
			return st;
		}
		ostream& operator<<(ostream& st,polygon P)
		{
			for (point A:P.V)
			{
				st<<A<<" ";
			}
			return st;
		}
		point cross(line l1,line l2)
		{
			if (l1.flag||l2.flag)
			{
				return {0,0,1};
			}
			if (l1.ver&&l2.ver)
			{
				return {0,0,1};
			}
			if (l1.ver)
			{
				return {l1.b,l1.b*l2.k+l2.b};
			}
			if (l2.ver)
			{
				return {l2.b,l2.b*l1.k+l1.b};
			}
			if (fabsl(l1.k-l2.k)<1e-10)
			{
				return {0,0,1};
			}
			double x=(l2.b-l1.b)/(l1.k-l2.k);
			return {x,l1.k*x+l1.b,0};
		}
		point midpoint(point A,point B)
		{
			return {(A.x+B.x)/2,(A.y+B.y)/2};
		}
		line connect(point A,point B)
		{
			if (fabsl(A.x-B.x)<1e-10)
			{
				if (fabsl(A.y-B.y)<1e-10)return {0,0,1,0};
				return {0,A.x,0,1};
			}
			return {(B.y-A.y)/(B.x-A.x),A.y-A.x*(B.y-A.y)/(B.x-A.x),0,0};
		}
		line bisect(point A,point B)
		{
			if (fabs(A.y-B.y)<1e-10)
			{
				if (fabs(A.x-B.x)<1e-10)
				{
					return {0,A.y,1,0};
				}
				return {0,(A.x+B.x)/2,0,1};
			}
			if (fabs(A.x-B.x)<1e-10)
			{
				return {0,(A.y+B.y)/2,0,0};
			}
			point C=midpoint(A,B);
			line l=connect(A,B);
			return {-1/(l.k),C.y-(-1/(l.k)*C.x),0,0};
		}
		ll dis(point A,point B)
		{
			return sqrtl((A.x-B.x)*(A.x-B.x)+(A.y-B.y)*(A.y-B.y));
		}
		ll on(line l,point A)
		{
			if (l.flag||A.flag)return -1;
			if (l.ver)
			{
				if (fabs(A.x-l.b)<1e-10)return 1;
				return 0;
			}
			if (fabsl(l.k*A.x+l.b-A.y)<1e-10)return 1;
			return 0;
		}
		line parallel(line l,point A)
		{
			if (l.flag||A.flag)
			{
				return {0,0,1,0};
			}
			if (l.ver)
			{
				return {0,A.x,0,1};
			}
			return {l.k,A.y-A.x*l.k,0,0};
		}
		point flip(point A,point B)
		{
			if (A.flag||B.flag)
			{
				return {0,0,1};
			}
			return {2*B.x-A.x,2*B.y-A.y}; 
		}
		ll above(line l,point A)
		{
			if (l.flag||A.flag)return -1;
			if (l.ver)
			{
				if (A.x>l.b)return 1;
				return 0;
			}
			if (l.k*A.x+l.b<A.y)return 1;
			return 0;
		}
		bool valid(polygon P)
		{
			for (point A:P.V)
			{
				if (A.flag)return 0;
			}
			return 1;
		}
		bool convex(polygon P)
		{
			if (!valid(P))
			{
				return 0;
			}
			P.V.pb(P.V[0]);
			for (ll i=1;i<P.V.size();i++)
			{
				line l=connect(P.V[i-1],P.V[i]);
				if (l.flag)return 0;
				bool f0=0,f1=1;
				ll cnt=0;
				for (ll j=0;j<P.V.size();j++)
				{
					point A=P.V[j];
					if (on(l,A))
					{
						if (j!=0)cnt++;
						continue;
					}
					ll asd=above(l,A);
					f0|=asd;
					f1&=asd;
				}
				if ((f0&&(!f1))||cnt>2)
				{
					return 0;
				}
			}
			P.V.pop_back();
			return 1;
		}
	}
}
ll t;
using namespace ymg::geo;
bool chk(point A,point B,point C)
{
	point D=cross(bisect(B,C),parallel(bisect(A,B),flip(midpoint(A,B),B)));
	if (D.flag)return 0;
	polygon P={{flip(flip(D,B),A),flip(D,B),D,flip(D,C)}};
	if (convex(P))
	{
		cout<<"YES\n"<<P<<"\n";
		return 1;
	}
	return 0;
}
point A,B,C;
int main()
{
	faster;
	#ifdef YMG
	freopen("input.txt","r",stdin);
	#endif
	cout<<fixed<<setprecision(10);
	cin>>t;
	for (ll ii=1;ii<=t;ii++)
	{
		cin>>A>>B>>C;
		if (chk(A,B,C))continue;
		if (chk(B,C,A))continue;
		if (chk(C,A,B))continue;
		cout<<"NO\n\n";
	}
	return 0;
}
::::

---

### 题解 2：题解：CF23D Tetragon

- 作者：Y0uS1r（UID 556914）
- 发布时间：2026-09-27 13:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oblk95ll

首先我们枚举这三条边中位于中间的是哪条。

![](https://cdn.luogu.com.cn/upload/image_hosting/vk0x5327.webp)

如图，设给定的三个点是 $E,F,G$。我们可以算出 $EF$ 的中垂线 $l_1$ 以及 $FG$ 的中垂线 $l_2$。我们研究一下 $E,F$ 两点。把坐标系旋转到 $EF$ 水平，然后再把原点移到 $EF$ 中点。这时，在新的坐标系下，可以得到 $x_C=2x_F$，而由于我们知道 $l_2$ 的解析式，且 $C$ 在 $l_2$ 上，我们可以轻易地算出 $y_C$。由对称性，$x_A=-x_C,y_A=y_C$。这样我们就求出来了 $A,C$ 的坐标，再把坐标系平移旋转回去就行。$B,D$ 同理。

最后记得判断求出来的四边形是否合法，只需要判断 $A,C$ 是否位列 $B,D$ 两侧，以及 $B,D$ 是否位列 $A,C$ 两侧即可。

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long double ld; const ld eps = 1e-12;
struct vec { ld x, y; };
vec operator - (vec a, vec b) { return (vec){a.x - b.x, a.y - b.y}; }
vec operator + (vec a, vec b) { return (vec){a.x + b.x, a.y + b.y}; }
ld operator * (vec a, vec b) { return a.x * b.y - a.y * b.x; }
vec rotate(vec a, ld theta) { return (vec){a.x * cos(theta) - a.y * sin(theta), a.x * sin(theta) + a.y * cos(theta)}; }
inline bool eq(ld x, ld y) { return fabs(x - y) <= eps; }
inline void print(vec a) { printf("(%.2Lf, %.2Lf)\n", a.x, a.y); }
bool check(vec p, vec q, vec a, vec b) {
	if(eq(p.x, q.x) && eq(p.y, q.y)) return false;
	if(eq(p.x, q.x)) return (p.x - a.x) * (p.x - b.x) < -eps;
	ld o = (p * q) / (p.x - q.x), k = (p.y - q.y) / (p.x - q.x);
	ld b1 = a.y - k * a.x, b2 = b.y - k * b.x;
	return (o - b1) * (o - b2) < -eps && !eq(o, b1) && !eq(o, b2);
}
bool work(vec a, vec b, vec c) {
	vec shift = {(b.x + c.x) / 2, (b.y + c.y) / 2}; a = a - shift, b = b - shift, c = c - shift;
	ld theta = atan2(c.y, c.x); a = rotate(a, -theta), b = rotate(b, -theta), c = rotate(c, -theta);
	if(eq(a.y, b.y)) return false;
	vec B = (vec){2 * b.x, -(b.x - a.x) * (2 * b.x - (a.x + b.x) / 2) / (b.y - a.y) + (a.y + b.y) / 2};
	vec D = B; D.x = -D.x;
	B = rotate(B, theta), D = rotate(D, theta), a = rotate(a, theta), b = rotate(b, theta), c = rotate(c, theta);
	B = B + shift, D = D + shift, a = a + shift, b = b + shift, c = c + shift;

	shift = {(b.x + a.x) / 2, (b.y + a.y) / 2}; a = a - shift, b = b - shift, c = c - shift;
	theta = atan2((a - b).y, (a - b).x); a = rotate(a, -theta), b = rotate(b, -theta); c = rotate(c, -theta);
	if(eq(c.y, b.y)) return false;
	vec A = (vec){2 * b.x, -(b.x - c.x) * (2 * b.x - (c.x + b.x) / 2) / (b.y - c.y) + (c.y + b.y) / 2};
	vec C = A; C.x = -C.x;
	A = rotate(A, theta), C = rotate(C, theta), a = rotate(a, theta), b = rotate(b, theta), c = rotate(c, theta);
	A = A + shift, C = C + shift, a = a + shift, b = b + shift, c = c + shift;
	
	if(check(A, C, B, D) && check(B, D, A, C)) {
		printf("YES\n");
		printf("%.9Lf %.9Lf %.9Lf %.9Lf %.9Lf %.9Lf %.9Lf %.9Lf\n",
		A.x + eps, A.y + eps, B.x + eps, B.y + eps, C.x + eps, C.y + eps, D.x + eps, D.y + eps);
		return true;
	}
	return false;
}
int main() {
	int T; scanf("%d", &T);
	while(T--) {
		vec a, b, c; scanf("%Lf%Lf%Lf%Lf%Lf%Lf", &a.x, &a.y, &b.x, &b.y, &c.x, &c.y);
		if(!work(a, b, c)) { if(!work(b, a, c)) { if(!work(a, c, b)) printf("NO\n\n"); } }
	}
	return 0;
}
```

---

### 题解 3：题解：CF23D Tetragon

- 作者：_Ponder_（UID 986683）
- 发布时间：2025-10-11 22:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/27w9f8dy

[Tetragon](https://www.luogu.com.cn/problem/CF23D)

## 前言
刷远古 CF，怎么这么多计算几何和状压 DP，这题没人写也没题解那就自己写一篇好了。

## 题目大意

给定一个严格凸四边形的三条相等边的中点，还原出原始的四边形。

### 思路分析

如图，像这样的一个三边相等的严格凸四边形，已知三个中点，考虑如何求出四个顶点：

![](https://cdn.luogu.com.cn/upload/image_hosting/lfz3piqw.png)

首先，易知 $B,C$ 分别在 $EF, FG$ 的垂直平分线上，那就先把这两条垂直平分线求出来。

>已知两点 $(x_1,y_1),(x_2,y_2)$，容易得到这两点的垂直平分线方程为：
>$$2(x_1-x_2)x+2(y_1-y_2)y+x_2^2+y_2^2-x_1^2-y_1^2=0$$
>
![](https://cdn.luogu.com.cn/upload/image_hosting/7r98ihsv.png)

其次，由于 $FB = FC$，因此现在我们只需要找到一条过 $F$ 的直线 $l$，使得 $l$ 与两条垂直平分线的交点到 $F$ 的距离相等即可，相等的情况下两个交点就是两个顶点。
>设 $l$ 的参数方程为 $x = x_0+t \sin \theta,y = y_0+t\cos\theta$，其中 $F(x_0,y_0)$，联立垂直平方线 $A_1x+B_1y+C_1=0$ 得
> $$t_1 = \frac{-C_1-A_1x_0-B_1y_0}{A_1\cos\theta+B_1\sin\theta}$$
> 联立另一条垂直平分线 $A_2x+B_2y+C_2=0$ 有一样形式的式子，$F$ 到两交点的距离相等等价于 $t_1+t_2=0$，因为两个交点在 $F$ 两边嘛，整理一下得到
> $$\frac{A_2+B_2\tan\theta}{A_1+B_1\tan\theta} = \frac{-C_2-A_2x_0-B_2y_0}{C_1+A_1x_0+B_1y_0}$$
>顺便设 $m = -C_2-A_2x_0-B_2y_0,n=C_1+A_1x_0+B_1y_0$，$\tan \theta$ 就是 $k$ 嘛，化简得到
>$$k = \frac{A_2n-A_1m}{B_1m-B_2n}$$
> 那知道 $k$ 就可以写出 $l$ 的方程了，就是 $y = k(x-x_0)+y_0$

这样就求出了 $l$ 和 $B,C$ 两点，再将 $B,C$ 分别和 $E,G$ 对称求出 $A,D$

最后，判断解是否合法，要判断 $ABCD$ 是否是严格凸四边形，也很简单，判断 $B,D$ 是否在对角线 $AC$ 两侧以及 $A,C$ 是否在对角线 $BD$ 两侧就可以了，注意考虑精度，特判一下点在对角线上的情况。 

当然了，已知三点我们又不知道那个点是中间的那个 $F$，因此要枚举哪个点作为中间点。

## 代码

附有详细注释

```
#include <algorithm>
#include <iostream>
#include <cstring>
#include <cstdio>
#include <cmath>

using namespace std;
const int N = 200200;
#define inf 0x3f3f3f3f
#define eps 1e-7

int T;

struct Vector { // 点与向量类，重载了加减点乘数乘与判等，还有模和平方函数
    double x, y;
 
    friend Vector operator - (Vector a, Vector b) {
        return Vector{a.x - b.x, a.y - b.y};
    }
    friend Vector operator + (Vector a, Vector b) {
        return Vector{a.x + b.x, a.y + b.y};
    }
    friend double operator * (Vector a, Vector b) {
        return a.x * b.x + a.y * b.y;
    }
    friend Vector operator * (double b, Vector a) {
        return Vector{a.x * b, a.y * b};
    }
    friend bool operator == (Vector a, Vector b) {
        return fabs(a.x - b.x) < eps && fabs(a.y - b.y) < eps;
    }
    double abs() {
        return sqrt(x * x + y * y);
    }
    double square() {
        return x * x + y * y;
    }
}p[4], ansp[5];

struct Line { // 线类
    double A, B, C;
    double val(Vector a) { // 返回点的坐标待入线的值
        return a.x * A + a.y * B + C;
    }
}l[4];

Line middle(Vector a, Vector b) { // 已知两点求中垂线
    return Line{2 * (a.x - b.x), 2 * (a.y - b.y), b.square() - a.square()};
}

bool Point(Line a, Line b, Vector &x) { // 求 a,b 两线的交点 x，不存在返回 1
    if (fabs(b.A * a.B - b.B * a.A) < eps) return 1;
    x = Vector{(b.B * a.C - b.C * a.B) / (b.A * a.B - b.B * a.A), (b.A * a.C - b.C * a.A) / (b.B * a.A - b.A * a.B)};
    return 0;
}

double dis(Vector a, Line l) { // 求点到直线的距离
    return fabs(l.val(a)) / sqrt(l.A * l.A + l.B * l.B);
}

bool check(Vector p1, Vector p2, Vector a, Vector b) { // 判断 a,b 是否在直线 p1p2 两端
    Line l = Line{p2.y - p1.y, p1.x - p2.x, p2.y * (p2.x - p1.x) - p2.x * (p2.y - p1.y)};
    return l.val(a) * l.val(b) < 0 && dis(a, l) > eps && dis(b, l) > eps;
}

bool solve(Vector a, Line l1, Line l2, Vector b, Vector c) {// a 为中间点，l1, l2 是两条中垂线，b, c 是另外两点
    double X = l1.val(a), Y = - l2.val(a);
    Line ans = Line{l2.A * X - l1.A * Y, l2.B * X - l1.B * Y, a.y * (l1.B * Y - l2.B * X) - a.x * (l2.A * X - l1.A * Y)}; // 求出目标线
    Vector a1, a2, a3, a4;
    Point(ans, l1, a1);// 求两个交点
    Point(ans, l2, a2);
    a3 = 2 * b - a1, a4 = 2 * c - a2; // 对称
    if (check(a2, a3, a1, a4) && check(a1, a4, a2, a3)) { //判断四边形是否合法
        ansp[1] = a1, ansp[2] = a2, ansp[3] = a4, ansp[4] = a3;
        return 1;   
    }
    return 0;
}

int main(){
    cin >> T;
    while (T --) {
        for (int i = 1; i <= 3; i ++)
            cin >> p[i].x >> p[i].y;
        l[1] = middle(p[1], p[2]); // 求中垂线
        l[2] = middle(p[2], p[3]);
        l[3] = middle(p[3], p[1]);
        if (solve(p[1], l[1], l[3], p[2], p[3]) ||\
            solve(p[2], l[1], l[2], p[1], p[3]) ||\
            solve(p[3], l[2], l[3], p[2], p[1])) {//枚举三种情况
                printf("YES\n");
                for (int i = 1; i <= 4; i ++)
                    printf("%.9lf %.9lf ", ansp[i].x, ansp[i].y);
                printf("\n");
            } 
        else printf("NO\n\n");
    }
    return 0;
}
```

---

