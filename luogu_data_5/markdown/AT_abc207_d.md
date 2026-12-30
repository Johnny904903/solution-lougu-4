# AT_abc207_d [ABC207D] Congruence Points

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc207_d

## 题目描述

给定两个在二维平面上的点集 $S=\{(a_1,b_1),(a_2,b_2),\ldots,(a_N,b_N)\}$ 和 $T=\{(c_1,d_1),(c_2,d_2),\ldots,(c_N,d_N)\}$，它们都包含 $N$ 个点。

你可以对 $S$ 进行以下任意次数、任意顺序的操作，请判断是否可以通过这些操作使 $S$ 和 $T$ 完全重合。

- 选择一个实数 $p\ (0 < p < 360)$，将 $S$ 中的所有点以原点为中心顺时针旋转 $p$ 度。
- 选择实数 $q, r$，将 $S$ 中的所有点在 $x$ 轴方向平移 $q$，在 $y$ 轴方向平移 $r$。$q, r$ 没有任何限制，可以为正、负或零。

## 输入格式

输入以如下格式从标准输入读入。

> $N$  
> $a_1\ b_1$  
> $a_2\ b_2$  
> $\vdots$  
> $a_N\ b_N$  
> $c_1\ d_1$  
> $c_2\ d_2$  
> $\vdots$  
> $c_N\ d_N$

## 输出格式

如果可以通过题目中的操作使 $S$ 和 $T$ 完全重合，输出 `Yes`；否则输出 `No`。

## 样例

### 样例输入 #1

```text
3
0 0
0 1
1 0
2 0
3 0
3 1
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
3
1 0
1 1
3 0
-1 0
-1 1
-3 0
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
4
0 0
2 9
10 -2
-6 -7
0 0
2 9
10 -2
-6 -7
```

### 样例输出 #3

```text
Yes
```

### 样例输入 #4

```text
6
10 5
-9 3
1 -5
-6 -5
6 9
-9 0
-7 -10
-10 -5
5 4
9 0
0 -10
-10 -2
```

### 样例输出 #4

```text
Yes
```

## 提示

### 限制条件

- $1 \leq N \leq 100$
- $-10 \leq a_i, b_i, c_i, d_i \leq 10$
- 若 $i \neq j$，则 $(a_i, b_i) \neq (a_j, b_j)$
- 若 $i \neq j$，则 $(c_i, d_i) \neq (c_j, d_j)$
- 所有输入均为整数

### 样例解释 1

将 $S$ 中的点用红色表示，$T$ 中的点用绿色表示，给定的点集如下图所示。  
![](https://img.atcoder.jp/ghi/39ad67d4e10490f509f252a1f0e4935b.png)  
在这种情况下，可以通过以下步骤使 $S$ 和 $T$ 完全重合：  
1. 将 $S$ 中的所有点以原点为中心顺时针旋转 $270$ 度。  
2. 将 $S$ 中的所有点在 $x$ 轴方向平移 $3$，在 $y$ 轴方向平移 $0$。

### 样例解释 2

对应输入的图如下所示。  
![](https://img.atcoder.jp/ghi/02c4ca4a8329110dc131b37720283d2a.png)  
$S$ 和 $T$ 关于 $y$ 轴对称，但无法通过题目中描述的旋转和平移操作使 $S$ 和 $T$ 完全重合。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解 [ABC207D] Congruence Points

- 作者：Rnfmabj（UID 93707）
- 发布时间：2022-11-15 12:10
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/uf3vh4k5

## ABC207D

### 题意

在一个平面直角坐标系上，有两个点的集合 $S,T$，对于 $S$， 我们采用${[a_1,b_1],[a_2,b_2],...,[a_n,b_n]}$ 表示 $S$ 中每个点的坐标 ，对于 $T$， 我们采用$[c_1,d_1],[c_2,d_2],...,[c_n,d_n]$ 表示 $T$ 中每个点的坐标。

现在我们想要知道经过数次如下的操作（操作类型可自由选择，操作次数可为 0 ）后，是否可使 $S, T$ 重合：

- 任选一个实数 $p(0<p\leq360)$，并将 $S$ 中的每个点围绕原点顺时针旋转 $p$ 度。

- 选择实数 $q$ 和 $r$，将 $S$ 中的每个点在 $x$ 方向上移动 $q$，在 $y$ 方向上移动 $r$ 。这里，$q$ 和 $r$ 可以是任何实数，无论是正数、负数还是零。

如果可使 $S, T$ 重合，输出 $Yes$， 否则，请输出 $No$。

### 题解

考虑两个点集可以重合的条件是什么。

当点集大小不大于 $2$ 时，则点集大小相等并且两点距离相等时点集即可重合。

而当点集大小大于 $2$ 时，只需要验证每个点到其他点的距离集合是否相等即可判断是否大致重合（翻转的情况是不合题意的）。证明的话，可以将点集建立完全图然后拆成若干个三角形，这些三角形都可以靠等边长来证明全等，也就是三个边长唯一确定一个三角形。只要对应三角形全等，那么整个完全图（也就是点集）就是大致重合的。

当然还有更感性也是更简单粗暴的理解：相当于求出点集中两两的相对距离。

这一步实现上可以哈希也可以排序，反正范围很小绝对够用。

考虑怎么判转角度。实际上只需要先确定一个点然后暴力枚举剩下的点的对应关系就行了，也可以选择极角排序后旋转序列。

这两步都满足的话那么两个点集就是符合题意的了。

---

### 题解 2：[ABC207D] Congruence Points

- 作者：yemuzhe（UID 726577）
- 发布时间：2024-05-20 11:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6327j8om

注意到值域很小，所以坐标之差 $\le 20$。

如果想象以其中一个点作为旋转中心进行旋转，可以推导出旋转的角度必定可以表示为 $x + \arctan \frac a b + \arctan \frac c d$ 的形式（$x \in \big \{0, {\pi \over 2}, \pi, {3 \pi \over 2} \big \}$，$0 \le a, b, c, d \le 20$），因为相对这个点来说，其它点的方位角必定为 $x + \arctan \frac a b$ 的形式。

我们可以打出来这个表，然后枚举每一种旋转角度。去重后的旋转角度不超过 $10 ^ 5$ 种。

怎么旋转坐标系？设一个点与原点之间连线的长度为 $len$，与 $x$ 轴夹角为 $\theta$，旋转角为 $\theta ^ \prime$，可以直接正交分解，得出新点坐标为 $(len \cdot \cos (\theta + \theta ^ \prime), len \cdot \sin (\theta + \theta ^ \prime))$。

怎么判断是否重合？可以把旋转后的点都按双关键字排好序，再判断坐标之差是否为定值。

设值域 $m = 20$，则时间复杂度为 $\text O (n m ^ 4 \log n)$。

注意判相等和不等需要考虑精度误差。

```cpp
#include <cstdio>
#include <algorithm>
#include <cmath>
#define N 105
#define N2 405
#define DEG 350005
using namespace std;

const int m = 20;
const double eps = 1e-8, pi = acos (-1);

int n, tot, to;
double f[N2], g[DEG];

int sgn (double x)
{
	if (fabs (x) < eps) return 0;
	return x > 0 ? 1 : -1;
}

struct point
{
	double x, y;
	bool operator < (point a) {return sgn (x - a.x) ? x < a.x : y < a.y;}
} a[N], b[N], c[N];

bool check (double theta)
{
	for (int i = 1; i <= n; i ++)
	{
		double len = hypot (a[i].x, a[i].y);
		double otheta = atan2 (a[i].y, a[i].x);
		c[i].x = len * cos (otheta + theta);
		c[i].y = len * sin (otheta + theta);
	}
	sort (c + 1, c + n + 1);
	for (int i = 1; i <= n; i ++)
	{
		if (sgn ((c[i].x - b[i].x) - (c[1].x - b[1].x))) return 0;
		if (sgn ((c[i].y - b[i].y) - (c[1].y - b[1].y))) return 0;
	}
	return 1;
}

int main ()
{
	scanf ("%d", &n);
	for (int i = 1; i <= n; i ++)
	{
		scanf ("%lf%lf", &a[i].x, &a[i].y);
	}
	for (int i = 1; i <= n; i ++)
	{
		scanf ("%lf%lf", &b[i].x, &b[i].y);
	}
	sort (b + 1, b + n + 1);
	f[++ tot] = 0, f[++ tot] = pi / 2;
	for (int i = 1; i <= m; i ++)
	{
		for (int j = 1; j <= m; j ++)
		{
			f[++ tot] = atan ((double) i / j);
		}
	}
	sort (f + 1, f + tot + 1);
	tot = unique (f + 1, f + tot + 1) - f - 1;
	for (int i = 1; i <= tot; i ++)
	{
		for (int j = i; j <= tot; j ++)
		{
			g[++ to] = f[i] + f[j];
			g[++ to] = pi / 2 + f[i] + f[j];
			g[++ to] = pi + f[i] + f[j];
			g[++ to] = pi / 2 * 3 + f[i] + f[j];
		}
	}
	sort (g + 1, g + to + 1);
	to = unique (g + 1, g + to + 1) - g - 1;
	for (int i = 1; i <= to; i ++)
	{
		if (check (g[i])) return 0 * puts ("Yes");
	}
	puts ("No");
	return 0;
}
```

---

### 题解 3：题解：AT_abc207_d [ABC207D] Congruence Points

- 作者：whyisme114514（UID 1475825）
- 发布时间：2026-12-10 18:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/p8hymvax

## AT_abc207_d 题解

这道题是一道纯数学题，本蒟蒻做的时候交了 12 发 qwq。

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/hp0veicl.webp)

故写篇题解纪念下。

注意到本题的一个很重要的性质：

$$x' = x\cos\theta - y\sin\theta$$

$$y' = x\sin\theta + y\cos\theta$$

这是怎么来的呢，我们来推导一下：

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/zirl7s1p.webp)

对于这个图，显然有：

$$x = \cos\alpha,\qquad y = \sin\alpha$$

还有：

$$x' = \cos(\alpha + \theta),\qquad y' = \sin(\alpha + \theta)$$

> $$\sin(A+B) = \sin A\cos B + \cos A\sin B$$
>
> $$\cos(A+B) = \cos A\cos B - \sin A\sin B$$

根据两角和公式可以直接推导，得证。

---

还有一个重要的性质。

注意到旋转平移前后两点之间的距离不变。

显然旋转平移点 $=$ 旋转平移坐标轴，所以也得证。

因此我们通过枚举 $a$ 中的点，和 $b$ 中的点来看旋转多少以及平移多少就行。

注意这里不能让原点旋转，没有意义，所以要枚举旋转到的点就行。

## AC code 如下：

```cpp
#include<bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define m_p make_pair
#define pii pair<int, int>
using namespace std;
int n;
struct node{
    double x, y;
}a[105], b[105];
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin >> n;
    if(n == 1){
        cout << "Yes\n";
        return 0;
    }
    for(int i = 1;i <= n;i++) cin >> a[i].x >> a[i].y;
    for(int i = 1;i <= n;i++) cin >> b[i].x >> b[i].y;
    for(int p = 1;p <= n;p++){
        for(int i = 2;i <= n;i++){
            for(int j = 1;j <= n;j++){
                if(j == p) continue;
                double disa = (a[i].x - a[1].x) * (a[i].x - a[1].x) + (a[i].y - a[1].y) * (a[i].y - a[1].y);
                double disb = (b[j].x - b[p].x) * (b[j].x - b[p].x) + (b[j].y - b[p].y) * (b[j].y - b[p].y);
                if(fabs(disa - disb) > 1e-9) continue;
                double jiao = atan2(b[j].y - b[p].y, b[j].x - b[p].x) - atan2(a[i].y - a[1].y, a[i].x - a[1].x);
                bool flag = true;
                for(int k = 1;k <= n;k++){
                    double disx = a[k].x - a[1].x;
                    double disy = a[k].y - a[1].y;
                    double newx = disx * cos(jiao) - disy * sin(jiao);
                    double newy = disx * sin(jiao) + disy * cos(jiao);
                    double tempx = newx + b[p].x;
                    double tempy = newy + b[p].y;
                    bool fl = false;
                    for(int t = 1;t <= n;t++){
                        if(fabs(tempx - b[t].x) < 1e-6 && fabs(tempy - b[t].y) < 1e-6){
                            fl = true;
                            break;
                        }
                    }
                    if(!fl){
                        flag = false;
                        break;
                    }
                }
                if(flag){
                    cout << "Yes\n";
                    return 0;
                }
            }
        }
    }
    cout << "No\n";
    return 0;
}
```

---

