# AT_tenka1_2018_e Equilateral

- 难度：提高+/省选−（difficulty=5）
- 标签：前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_tenka1_2018_e

## 题目描述

在 $xy$ 平面上有若干硬币。硬币的分布用 $H$ 行 $W$ 列的网格表示，网格第 $i$ 行第 $j$ 列的字符 $s_{ij}$ 为 `#` 时，表示坐标 $(i,j)$ 上有一个硬币；为 `.` 时，表示坐标 $(i,j)$ 上没有硬币。除此之外，$xy$ 平面上没有其它硬币。

请计算满足以下条件的不同硬币三元组的个数：

- 对于这 $3$ 个硬币中的任意 $2$ 个，其所在坐标之间的曼哈顿距离都相等。

其中，坐标 $(x,y)$ 和 $(x',y')$ 之间的曼哈顿距离定义为 $|x-x'|+|y-y'|$。另外，仅交换硬币顺序得到的三元组视为同一个三元组。

## 输入格式

输入以如下格式从标准输入读入。

> $H$ $W$  
> $s_{11}\ldots s_{1W}$  
> $\vdots$  
> $s_{H1}\ldots s_{HW}$

## 输出格式

请输出满足条件的三元组的个数。

## 样例

### 样例输入 #1

```text
5 4
#.##
.##.
#...
..##
...#
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
13 27
......#.........#.......#..
#############...#.....###..
..............#####...##...
...#######......#...#######
...#.....#.....###...#...#.
...#######....#.#.#.#.###.#
..............#.#.#...#.#..
#############.#.#.#...###..
#...........#...#...#######
#..#######..#...#...#.....#
#..#.....#..#...#...#.###.#
#..#######..#...#...#.#.#.#
#..........##...#...#.#####
```

### 样例输出 #2

```text
870
```

## 提示

## 限制

- $1 \leq H, W \leq 300$
- $s_{ij}$ 仅为 `#` 或 `.`

## 样例说明 1

$((1,1),(1,3),(2,2)),((1,1),(2,2),(3,1)),((1,3),(3,1),(4,4))$ 满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_tenka1_2018_e Equilateral

- 作者：xz001（UID 674967）
- 发布时间：2025-10-05 17:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/of17gna1

首先我们发现距离一个点曼哈顿距离为定值的位置是一个菱形，不好处理，我们将坐标轴旋转 $45^。$，这样就变成了正方形。

然后我们考虑枚举其中两个点，思考第三个点的位置。

有两个点就知道距离的，注意此处曼哈顿距离变成了切比雪夫距离，可以画出正方形了，显然这些点必然互相在对方的正方形线上。

如果两个点中心不在同一条线上。

![](https://cdn.luogu.com.cn/upload/image_hosting/elekab7y.png)

第三个点只有这两种情况。

如果两个点在同一条线上。

![](https://cdn.luogu.com.cn/upload/image_hosting/hq8fpjrl.png)

那么第三个点可能的范围是两个线段，前缀和维护即可。

此时复杂度 $O(n^2m^2)$，显然不可行。

观察这两张图，发现三个点中至少有两个点在同一条线上，于是只枚举在同一条线上的点，为了防止算重复（有可能有些点对既有同一列的又有同一行的），可以去掉线段的两个端点的贡献，因为既有同一行的也有同一列的点只有这种情况。

![](https://cdn.luogu.com.cn/upload/image_hosting/mfuq4c7o.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

枚举中心点统计即可。

时间复杂度降至 $O(nm(n+m))$，卡常即可通过。

```cpp
#include <bits/stdc++.h>

#define int long long

using namespace std;

const int N = 1e6 + 5;

signed n, m;

int ans;

signed s1[1405][1405], s2[1405][1405];

bool ok[1405][1405];

char s[705][705];

vector <signed> g1[1405], g2[1405];

signed main() {
	freopen("count.in","r",stdin);
	freopen("count.out","w",stdout);
	scanf("%d%d", &n, &m);
	for (int i = 1; i <= n; ++ i ) scanf("%s", s[i] + 1);
	for (signed i = 1; i <= n; ++ i )
	    for (signed j = 1; j <= m; ++ j ) 
	        if (s[i][j] == '#')
	            s1[i + j][i - j + m] = 1,
	            s2[i + j][i - j + m] = 1,
	            ok[i + j][i - j + m] = true,
	            g1[i + j].push_back(i - j + m),
	            g2[i - j + m].push_back(i + j);

    for (signed i = 1; i <= n + m; ++ i )
	    for (signed j = 1; j <= n + m; ++ j )
	        s1[i][j] += s1[i][j - 1],
			s2[i][j] += s2[i - 1][j];
		     
	for (signed i = 1; i <= n + m; ++ i ) {
		sort(g1[i].begin(), g1[i].end());
		for (signed j = 0; j < (int)g1[i].size(); ++ j )
		    for (signed k = j + 1; k < (int)g1[i].size(); ++ k ) {
		    	signed y1 = g1[i][j], y2 = g1[i][k];
		    	signed x = i;
		    	signed d = y2 - y1;
		    	if (d > 1 && x - d >= 1) ans += s1[x - d][y2 - 1] - s1[x - d][y1];
		    	if (d > 1 && x + d <= n + m) ans += s1[x + d][y2 - 1] - s1[x + d][y1];
			}
	}
	for (signed i = 1; i <= n + m; ++ i ) {
		sort(g2[i].begin(), g2[i].end());
		for (signed j = 0; j < (int)g2[i].size(); ++ j ) 
		    for (signed k = j + 1; k < (int)g2[i].size(); ++ k ) {
		    	signed x1 = g2[i][j], x2 = g2[i][k];
		    	signed y = i;
		    	signed d = x2 - x1;
		    	if (d > 1 && y - d >= 1) ans += s2[x2 - 1][y - d] - s2[x1][y - d];
		    	if (d > 1 && y + d <= n + m) ans += s2[x2 - 1][y + d] - s2[x1][y + d];
			}
		    
	}
	for (signed i = 1; i <= n + m; ++ i )
	    for (signed j = 1; j <= n + m; ++ j ) 
	        if (ok[i][j]) {
	        	signed d = 1;
	        	const signed maxn = max(max(i - 1, n + m - i), max(j - 1, n + m - j));
	        	while (d <= maxn) {
	        		if (i - d >= 1 && j - d >= 1) ans += ok[i - d][j] && ok[i][j - d];
	        		if (i - d >= 1 && j + d <= n + m) ans += ok[i - d][j] && ok[i][j + d];
	        		if (i + d <= n + m && j - d >= 1) ans += ok[i + d][j] && ok[i][j - d];
	        		if (i + d <= n + m && j + d <= n + m) ans += ok[i + d][j] && ok[i][j + d];
	        		++ d;
				}
			}
	        
	printf("%lld\n", ans);
	return 0;
} 

```

---

### 题解 2：AT_tenka1_2018_e Equilateral 题解

- 作者：tder（UID 714254）
- 发布时间：2024-11-29 13:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7flpec5c

> You can view the [English version](https://www.luogu.com/article/oth85fqt/) of this solution.

> 图片托管于 Github，若加载失败请使用加速器。

考虑画出三个点的哈夫曼距离。

![](https://raw.githubusercontent.com/tder6/Img/refs/heads/main/Sol/AT_tenka1_2018_e/img.png)

则有 $a+b+c=a+b+d=c+d$，即 $a+b=c=d$。这也就是说，$\overline{BC}$ 的斜率为 $\pm1$，而 $A$ 在与之平行的一条线上。

我们不妨 $\mathcal{O}(n^2)$ 枚举 $B$，$\mathcal{O}(n)$ 枚举 $C$，通过差分 $\mathcal{O}(1)$ 计算合法的 $A$ 的数量。复杂度 $\mathcal{O}(n^3)$，有较大常数。

具体的，我们枚举 $(i,j)$ 和 $k<i$，问题转化为求四条线上 $a_{x,y}=1$ 的个数。对每条斜率为 $\pm1$ 的直线预处理出前缀和即可。

![](https://raw.githubusercontent.com/tder6/Img/refs/heads/main/Sol/AT_tenka1_2018_e/type.png)

需要注意，为了避免算重，不妨将特殊的端点位置单独计算。

[Code.](https://atcoder.jp/contests/tenka1-2018/submissions/60270468)

---

### 题解 3：题解：AT_tenka1_2018_e Equilateral

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-09-28 16:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yg8sokud

考虑这三个点的形态应该如何，说人话就是我们刻画一下三个点曼哈顿距离的形态。

![](https://cdn.jsdelivr.net/gh/chenyuxuan2009/img@main/images/20250928/152735471.png)

我们发现这个合法的充要条件是 $a+b=c=d$。

我们不妨枚举中间点，就是绿红蓝三线交点，然后枚举 $d$，如果往右往下都是 `#` 则计算 $(a,b)$ 的数量。这个就是一条斜线上的 `#` 个数，使用前缀和维护即可。

然后要对其他方向也做一次，代码写四次也太烦了，我们把输入给旋转  $90^\circ,180^\circ,270^\circ$ 都做一次即可。

---

### 题解 4：AT_tenka1_2018_e Equilateral 题解

- 作者：Nuyoah_awa（UID 551108）
- 发布时间：2023-12-11 20:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/aqq3gvxv

### 题目大意

给定一个矩阵，让你从中找到 $3$ 个点，使得这三个点两两曼哈顿距离相等。

### 题目分析

对于暴力一点的做法，我们直接枚举哪三个点，然后判断，时间复杂度 $\mathcal O(T^3)$。

很明显直接暴力是过不去的，于是我们来考虑如何优化。

我们需要尽可能少的枚举东西，所以，我们不妨只枚举两个点，然后我们就知道了这三点两两的曼哈顿距离了，对于一个点，与之曼哈顿距离为定值的点的集合可视为一个菱形，如下图。

![AT_tenka1_2018_e-1](https://z1.ax1x.com/2023/12/11/piW3HIO.png)

然后，我们就可以对于两个矩形计算交点处有多少个 `#`。

但是，时间复杂度依旧是 $\mathcal O(T^2 \times n)$ 的。

于是我们可以考虑将一个三角形拆分如下：

![AT_tenka1_2018_e-2](https://z1.ax1x.com/2023/12/11/piW3qiD.png)

容易得出：$a + b = b + c + d = a + c + d$。

于是，我们可以得出 $a = b = c + d$。即两个点及其垂线所组成的三角形一定是一个等腰直角三角形。所以我们枚举两个点的时间复杂度就优化成了 $\mathcal O(T \times n)$ 了。

然后我们再来观察根据两点找第三点。

![AT_tenka1_2018_e-3](https://z1.ax1x.com/2023/12/11/piW3LJe.png)

根据上述分析，范围为两个菱形，我们很容易找到第三点可能的区域，即两个一次函数上的一段，于是我们依旧可以 $\mathcal O(n)$ 枚举，$\mathcal O(1)$ 判断。

于是，算法的总时间复杂度就优化到了 $\mathcal O(T \times n^2)$，即 $\mathcal O(n ^ 4)$。这样就很接近标准时间复杂度了，可惜还是过不去。（我赛时就是这么写的，卡了一下上下界，加点剪枝，学校数据和测评机 $O(n^4)$ 放我过了，但是原题过不了）

我们再回到上一步，发现我们要做的事情实际上是第三个点所在区域中有多少个 `#`，而且这个区域只可能是 $y = x + b$ 或 $y = -x + b$ 上的一段，于是我们只需要开两个斜着的前缀和就可以了，$\mathcal O(n^2)$ 预处理，总的时间复杂度 $\mathcal O(n ^ 3)$。

总的来讲，一道有些难度的思维题，思维难度蓝，代码难度绿，算是一道挺有意思的下位紫吧。

### code
```cpp
#include <iostream>
#include <cstdio>

using namespace std;

const int N = 3e2 + 5;
int n, m, ans, line1[N][N], line2[N][N];
string s[N];

inline bool check(int x, int y)
{
    if(x > n || x < 1 || y > m || y < 1)
        return false;
    return (s[x][y] == '#');
}

int main()
{
    scanf("%d %d", &n, &m);
    for(register int i = 1;i <= n;i++)
    {
        cin >> s[i];
        s[i] = "#" + s[i];
    }
    for(int i = 1;i <= n;i++)
    {
    	for(int j = 1;j <= m;j++)
    	{
    		line1[i][j] = line1[i-1][j-1] + (s[i][j] == '#');
    		line2[i][j] = line2[i-1][j+1] + (s[i][j] == '#');
		}
	}
    for(register int x1 = 1;x1 <= n;x1++)
    {
        for(register int y1 = 1;y1 <= m;y1++)
        {
            if(s[x1][y1] == '.')    continue;
            for(register int D = 1;D < min(n, m);D++)
            {
                register int x2 = x1 + D, y2 = y1 + D, x3, y3, x4, y4;
                if(check(x2, y2))
                {
                    x3 = x1 - D, y4 = y2 + D;
                    x3 = max(x3, 1), y4 = min(y4, m);
                    int b = y2 - x1 + D;
                    y3 = x3 + b;
                    x4 = y4 - b;
                    if(x3 <= x4)
                    	ans += line1[x4][y4] - line1[x3-1][y3-1];
//                    printf("%d %d %d %d %d %d %d %d %d\n", x1, y1, x2, y2, x3, y3, x4, y4, ans);
                    y3 = y1 - D, x4 = x2 + D;
                    y3 = max(y3, 1), x4 = min(x4, n);
                    b = y1 - D - x2;
                    x3 = y3 - b;
                    y4 = x4 + b;
                    if(x3 <= x4)
                    	ans += line1[x4][y4] - line1[x3-1][y3-1];
//                    printf("%d %d %d %d %d %d %d %d %d\n", x1, y1, x2, y2, x3, y3, x4, y4, ans);
                }
                //1
                x2 = x1 + D, y2 = y1 - D;
                if(check(x2, y2))
                {
                    x3 = x1 - D + 1, y4 = y2 - D + 1;
                    x3 = max(1, x3), y4 = max(1, y4);
                    int b = x1 - D + y2;
                    y3 = b - x3, x4 = b - y4;
                    if(x3 <= x4)
                    	ans += line2[x4][y4] - line2[x3-1][y3+1];
                    y3 = y1 + D - 1, x4 = x2 + D - 1;
                    y3 = min(y3, m), x4 = min(x4, n);
                    b = x2 + y1 + D;
                    x3 = b - y3, y4 = b - x4;
                    if(x3 <= x4)
                    	ans += line2[x4][y4] - line2[x3-1][y3+1];
                }
                //2
            }
            //printf("%d %d %d\n", x1, y1, ans);
        }
    }
    printf("%d", ans);
    return 0;
}
```

---

