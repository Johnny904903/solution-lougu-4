# AT_agc051_b [AGC051B] Bowling

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc051_b

## 题目描述

平面上竖立着若干个保龄球瓶，有 $4$ 个人从不同的角度观察它们。是否存在一种情况，使得只有 $1$ 个人能看到远多于其他人的瓶子？

我们可以将瓶子简单地视为二维平面上的点集。$4$ 个人的位置如下图所示。具体来说：

- 从 **A** 的视角看，$y$ 坐标相同的两个瓶子会重叠。
- 从 **B** 的视角看，$x$ 坐标减去 $y$ 坐标得到的差相同的两个瓶子会重叠。
- 从 **C** 的视角看，$x$ 坐标相同的两个瓶子会重叠。
- 从 **D** 的视角看，$x$ 坐标和 $y$ 坐标的和相同的两个瓶子会重叠。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_agc051_b/cf17bb504667e73875a26607be26bad6c893bba0.png)

分别记 **A**、**B**、**C**、**D** 能看到的瓶子数为 $a,\ b,\ c,\ d$。

请构造一种瓶子的摆放方式，使其同时满足以下所有条件：

- $d \geq 10 \cdot \max\{a, b, c\}$
- 瓶子的总数不少于 $1$ 个且不超过 $10^5$ 个。
- 所有瓶子的坐标均为 $0$ 以上、$10^9$ 以下的整数。
- 不允许有两个瓶子处于同一位置。

## 输入格式

无输入。

## 输出格式

请按以下格式输出答案，其中 $N$ 为瓶子的总数，$(x_i, y_i)$ 为第 $i$ 个瓶子的坐标。

> $N$ $x_1$ $y_1$ $:$ $x_N$ $y_N$

输出必须满足题目中的所有条件。

## 样例

### 样例输入 #1

```text

```

### 样例输出 #1

```text
9
1 1
1 5
2 7
4 4
5 3
6 8
7 5
8 2
8 7
```

## 提示

### 样例解释 1

**此输出仅为输出格式示例，并非正确答案。** 该输出对应于题目中的图，$d = 8, a = b = c = 7$。虽然已经很努力了，但还未能通过 AC。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：[AGC051B] Bowling 题解

- 作者：墨笙_Mooos（UID 78216）
- 发布时间：2022-11-14 13:00
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/1j0l9vi3

## 题意翻译

> 有数个大头钉在二维平面上，有四个人从不同的角度观察它们，重叠的点视为一个，是否可能有一个人观察到的大头钉数量远多余其他人？

让我们把大头钉的位置简化为二维坐标上的点。四个人观察的角度如下：

* ```A``` 从左往右观察。即所有 $y$ 坐标相同的点是重叠的。
* ```B``` 从左下往右上观察。即所有 $x$ 坐标与 $y$ 坐标相减的值相同的点是重叠的。
* ```C``` 从下往上观察。即所有 $x$ 坐标相同的点是重叠的。
* ```D``` 从右下往左上观察。即所有 $x$ 坐标与 $y$ 坐标相加的值相同的点是重叠的。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_agc051_b/cf17bb504667e73875a26607be26bad6c893bba0.png)

令 ```A, B, C, D``` 观察到的大头针数量为 $a, b, c, d$，你需要构造一组大头针的排布，满足以下一些条件：

* $d \geq 10 \times \max\{a, b, c\}$
* 大头钉的数量不多于 $10^5$ 个。
* 大头钉的坐标均为 $[0, 10^9]$ 内的整数。
* 不存在两个坐标相同的大头钉。

没有输入，直接输出一组解。

## 思路

考虑 ```A``` 的视角，因为 ```D``` 看到的点是 $\max\{a, b, c\}$ 的十倍，所以 ```A``` 每看到一个点就至少有九个点被挡住了。

同理 ```B, C``` 视角也有至少有九成的点被挡住了。

因此，可以令 $\vec{i}, \vec{j}, \vec{k}$ 分别表示与 $y = 0, y = x, x = 0$ 平行且长度不为零的向量（即与 ```A, B, C``` 视线平行的向量），构造一个如下的向量集合 / 点集。

$$\left\{ p\vec{i} + q\vec{j} + r\vec{k}|0\leq p, q, r < 10 \right\}$$

由上可知，只要这个集合没有重复元素，就有 ```A, B, C``` 视角中九成的点被挡。

例如考虑 ```A``` 视角时，无论 $p$ 的大小如何变化，其看到的点不会变化，而 $p$ 可取的数有 $10$ 个，故有九个点被遮挡。```B, C``` 视角同理。

因而此时只要 ```D``` 能看到所有的点就是一组解。

令 $A = \left| \vec{i} \right|, B = \left| \vec{j} \right|, C = \left| \vec{k} \right|$，以上命题等价于下列两个集合没有重复元素：

$$S=\left\{\left(pA + qB, qB + rC\right) | 0\leq p, q, r < 10\right\}$$
$$T=\left\{pA + 2qB + rC | 0\leq p, q, r < 10\right\}$$

因为有 $0\leq p, q, r < 10$ 的限制，可以考虑十进制，即令 $A = 1, B = 100, C = 10$，那么 $pA$ 控制个位数，$rC$ 控制十位数，$qB$ 控制百位数字，因此集合 $S$ 中不会有重复元素。在集合 $T$ 中，$qB$ 控制百位和千位数字，所以 $T$ 中也不会有重复元素。

注意，这里不能让 $qB$ 控制个位或者十位，因为在集合 $T$ 的元素中可能影响到后面一位。

还有一种思路，在 $\left[ 1, \dfrac{5\times 10^8}{9}\right]$ 内随机生成 $A, B, C$，这样有极大的概率可以使得集合 $S, T$ 没有重复元素。事实上，这也是 Official Editorial 中的做法。


```
// Solution 1
	A = 1, B = 100, C = 10;
	For (i, 0, 9) For (j, 0, 9) For (k, 0, 9)
		P.emplace_back (A * i + B * j, B * j + C * k);
	cout << P.size () << endl;
	for (auto& Now : P) cout << Now.first << ' ' << Now.second << endl;
```

```
// Solution 2
	A = Rnd () % 55555555, B = Rnd () % 55555555, C = Rnd () % 55555555;
	For (i, 0, 9) For (j, 0, 9) For (k, 0, 9)
		P.emplace_back (A * i + B * j, B * j + C * k);
	cout << P.size () << endl;
	for (auto& Now : P) cout << Now.first << ' ' << Now.second << endl;
```

---

### 题解 2：题解：AT_agc051_b [AGC051B] Bowling

- 作者：taccat（UID 1019742）
- 发布时间：2026-11-06 09:40
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/lr9vcmqw

## 思路

考虑如何让d看到的点比其他人都多一点，发现选择 $(0,0)$，$(0,1)$，$(1,1)$ 时，**A**、**B**、**C** 都能看到 $2$ 个，**D** 能看到 $3$ 个。

考虑将上述图形放在一个边长为 $3$ 的正方形左下角，如图

![](https://cdn.luogu.com.cn/upload/image_hosting/zs2y0sw3.webp)

将这样的图形整齐放置，任意两个图形之间不会出现部分遮挡的情况。

因此可以将每个这种图形视为一个大点，在被 **A**、**B**、**C** 看到时，每个大点都被视为 $2$个普通点，而在被 **D** 看到时，每个大点则被视为 $3$ 个普通点。

通过不断将大点视为普通点，递归的构建图形。在构建了 $x$ 层时，大正方形的边长为 $3^x$。**A**、**B**、**C** 都看到了 $2^x$ 个点，$\max\{a, b, c\}=2^x$。而 **D** 则看到了全部的 $3^x$个点。因此 $d/\max\{a, b, c\}=3^x / 2^x = (\frac 3 2)^x$，算一下 $\frac{\ln 10}{\ln 3 - \ln 2}$，发现 $6$ 次方就够用了，一共也才放了 $729$ 个点，非常少。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&-(x))
using namespace std;
const int N=729;
int n=1;
pii ans[N+5];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	ans[1]={0,0};
	for(;;){
		if(n*3>N) break;
		for(int i=1;i<=n;i++){
			int x=ans[i].fi,y=ans[i].se;
			ans[i+n]={x+n,y};
			ans[i+2*n]={x+n,y+n};
		}
		n*=3;
	}
	cout<<n<<"\n";
	for(int i=1;i<=n;i++){
		cout<<ans[i].fi<<" "<<ans[i].se<<"\n";
	}
	return 0;
}
```

---

### 题解 3：题解：AT_agc051_b [AGC051B] Bowling

- 作者：Lumira（UID 733734）
- 发布时间：2025-03-01 09:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4asoczcw

神奇构造题。

让一个人看到的足够多，易于想到只要让这个人看到所有的球，并尽可能让其他人看到的重合起来。

先考虑：如果我们想要让 B 人看到的最少，我们应当让点变成这样：

![pic1](https://cdn.luogu.com.cn/upload/image_hosting/ted005hn.png)

那么，如果我们还希望让 A 人看到的最少，就要让这些点在水平方向上重叠（但是要避免在 D 人视角里的重叠。所以要跨过一定的长度，如这样：
![pic2](https://cdn.luogu.com.cn/upload/image_hosting/lrzrucop.png)
> 但是这样显然是不够的，你要再往右侧按同样的方法放至少 $8$ 组点。

最后我们要让 C 看到的重合起来。只要再将之前得到的 $100$ 个点在向下移动足够多的距离使其从 D 的视角看去不重叠，复制 $9$ 次即可（由于距离太长就不贴了）。

讲一下为什么一个一个解决是没有问题的：
> 我们针对一个方向的处理，一定会使其他的方向上能看到的点增加 $9$ 倍，但是这个方向上可见点的数目不会增加。所以只要使 A、B、C 三个方向上分别处理，就可以使得这三个方向的每一个点都是由恰好 $10$ 个点重合而成，而 D 方向可以看见所有的点。这样就实现了十倍的目标。

当然，不建议大家卡那么紧（容易锅）。放宽一点比较好。

那么上代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int f1=15,f2=15*15,f3=15*15*15;
#pragma GCC optimize("Ofast")
int main()
{
	cout<<f3<<'\n';
	for(int i=0;i<15;i++)
	{
		for(int j=0;j<15;j++)
		{
			for(int k=0;k<15;k++)
			{
				cout<<i*f2*10+k<<' '<<j*f1*3+k<<'\n';
			}
		}
	}
	return 0;
}
```

---

### 题解 4：[AGC051B] Bowling 题解

- 作者：User_Unauthorized（UID 746760）
- 发布时间：2023-09-01 15:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0x1mcawi

## 题意

> 有数个大头钉在二维平面上，有四个人从不同的角度观察它们，重叠的点视为一个，是否可能有一个人观察到的大头钉数量远多余其他人？

让我们把大头钉的位置简化为二维坐标上的点。四个人观察的角度如下：

* ```A``` 从左往右观察。即所有 $y$ 坐标相同的点是重叠的。
* ```B``` 从左下往右上观察。即所有 $x$ 坐标与 $y$ 坐标相减的值相同的点是重叠的。
* ```C``` 从下往上观察。即所有 $x$ 坐标相同的点是重叠的。
* ```D``` 从右下往左上观察。即所有 $x$ 坐标与 $y$ 坐标相加的值相同的点是重叠的。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_agc051_b/cf17bb504667e73875a26607be26bad6c893bba0.png)

令 ```A, B, C, D``` 观察到的大头针数量为 $a, b, c, d$，你需要构造一组大头针的排布，满足以下一些条件：

* $d \geq 10 \times \max\{a, b, c\}$
* 大头钉的数量不多于 $10^5$ 个。
* 大头钉的坐标均为 $[0, 10^9]$ 内的整数。
* 不存在两个坐标相同的大头钉。

没有输入，直接输出一组解。

## 题解

**[更好的阅读体验](https://www.cnblogs.com/User-Unauthorized/p/solutio-AGC051B.html)**

设 $N = 10$，那么满足题目要求的点集一定可以划分为若干集合，其中每个集合内的点 $y$ 坐标相同，且这些集合的平均大小不小于 $N$；类似的，其也可以划分为若干集合，其中每个集合内的点 $x$ 坐标相同，且这些集合的平均大小不小于 $N$。

我们现在考虑观察者 ```A``` 和观察者 ```C```，发现其只有横纵坐标上的限制，故可以取 $N$ 条平行于横轴的直线和 $N$ 条平行于纵轴的直线，取其交点集合。可以发现这样构造的点集一定符合上述集合划分要求。

下面考虑观察者 ```B```，可以发现如果按 $x$ 坐标与 $y$ 坐标相减的值划分点集，那么点 $\left(x, y\right)$ 和点 $\left(x + d, y + d\right)$ 一定在同一集合中，所以取 $N$ 个合适的 $d$ 值，对于上述只考虑观察者 ```A``` 和观察者 ```C``` 所构造出的点集中的每个点 $\left(x, y\right)$，将点 $\left(x + d, y + d\right)$ 也放入最终答案集合。可以发现现在构造出的点集满足观察者 ```A```，```B```，```C``` 观察到的点均为不少于 $N$ 个点重叠在一起的形成的点。

考虑最大化观察者 ```D``` 观察到的点的数量，即最大化 $x$ 坐标与 $y$ 坐标相加的值的数量，随机取上文中的两组直线和 $N$ 个 $d$ 值即可，由于值域很大，所以很少会有冲突的情况。最终答案点的数量为 $N^3$，可以通过本题。

## Code

```cpp
#include <bits/stdc++.h>

typedef int valueType;
typedef std::vector<valueType> ValueVector;

void print(valueType x, valueType y) {
    std::cout << x << ' ' << y << '\n';
}

typedef std::mt19937 Engine;
typedef std::uniform_int_distribution<valueType> Distribution;

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::cout.tie(nullptr);

    constexpr valueType N = 40, V = 5e8;

    const unsigned int seed = (unsigned int) std::chrono::system_clock::now().time_since_epoch().count();

    std::cout << N * N * N << '\n';

    Engine engine(seed);
    Distribution distribution(0, V);

    ValueVector X(N), Y(N), D(N);

    for (valueType i = 0; i < N; ++i) {
        X[i] = distribution(engine);
        Y[i] = distribution(engine);
        D[i] = distribution(engine);
    }

    for (auto const &x: X)
        for (auto const &y: Y)
            for (auto const &d: D)
                print(x + d, y + d);

    std::cout << std::flush;

    return 0;
}
```

---

### 题解 5：题解：AT_agc051_b [AGC051B] Bowling

- 作者：Gua_gua_gua（UID 1201113）
- 发布时间：2026-11-07 15:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7mh4dr6c

题目要求在平面内构造一个点集使得从右下向左上看看到的点数量大于等于横着竖着从左下向右上看到的点的最大值的 $10$ 倍，重合的点视为一个。

由于我们需要右下是其他角度的 $10$ 倍，所以我们可以先以 $10$ 个为一组横着放 $10$ 组，如图，其中虚线代表视线角度，一条实线为 $10$ 个点。![](https://cdn.luogu.com.cn/upload/image_hosting/covm0rd9.webp)

如上图方式放 $10$ 组，然后再将最右侧的实线向左上平移使得最右侧的点落到 x 轴上然后向上平移一个单位长度再次以刚刚方法放向右放 $10$ 个点，这样可以保证这 $10$ 组点与下面 $10$ 组点在右下角度互不遮挡且横着竖着斜着互相遮挡。由于 $10$ 组点的图太大了这里用 $3$ 组点演示一下，$10$ 组同理。![](https://cdn.luogu.com.cn/upload/image_hosting/v6o7xn2t.webp)

通过此方法向上放 $9$ 组就解决了。

由于 $10$ 组卡得比较紧容易出问题所以可以写大一点。

---

### 题解 6：题解：AT_agc051_b [AGC051B] Bowling

- 作者：Zjh6666（UID 740966）
- 发布时间：2026-11-06 16:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/45gle0np

考虑一个矩阵，如果正常的话会从 $a,c$ 能看到 $n$ 个，$b,d$ 能看到 $n+n-1$ 个。

那么我们考虑将矩阵拉宽那么 $a,c$ 方向不变，但是 $b,d$ 就能看到 $n\times n$ 个了。

取 $n=10$，那么 $a,c$ 就满足了，但是 $b$ 太多了。

于是我们考虑将矩阵的每个点改为一个向右上方的长为 $n$ 的斜线，总共用 $n\times n\times n$ 个点。

那么从 $a,b,c$ 都只能看到 $n\times n$ 个，但 $d$ 能看到 $n\times n\times n$ 个。

$n$ 取 $10$ 即可。

---

### 题解 7：[AGC051B] Bowling 构造

- 作者：Sonnety（UID 892222）
- 发布时间：2023-09-01 15:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d81373ll

题意比较清晰，就不概括了。

## 分析：

按照题意，我们要让 A,B,C 三个方向所看到的球被挡住 $\frac{9}{10}$，因此，对于同一列，我们构造 $10$ 个点，有 $9$ 个点被挡住，同一行，构造 $10$ 个点，有 $9$ 个点被挡住，对于 $y=x$ 上的点，构造 $10$ 个点，有 $9$ 个点被挡住。

![你好](https://cdn.luogu.com.cn/upload/image_hosting/o8mh7jyk.png)

进行如上图的构造，线段由 $10$ 个 $y=x$ 上的点构成。

这样就保证了 $\frac{9}{10}$ 的点被挡住，而为了防止我们设置的点重合，需要保证我们 $x$ 的增长大于 $10$，$y$ 的增长大于 $x$ 的增长 $\times 10$。

而对于每一行，都有至少 $10$ 个露出的点在 D 的视角上，满足 $10$ 倍的关系。

## Code

代码构造了 $13\times 13\times 13$ 个数，其实没必要，$10\times 10\times 10$ 足够，可以通过。

```
#include<bits/stdc++.h>
using namespace std;
#define il inline
#define rg register int
typedef long long ll;
int Max(int x,int y)<%if(x<y)	return y;return x;%>
int Min(int x,int y)<%if(x<y)	return x;return y;%>
int Abs(int x)<%if(x<0)	return x*(-1);return x;%>
const int maxn=1e5+30; 

struct Vector{
	int x,y;
};Vector n1,n2,n3,ans[maxn];
int cnt;

int main(){
	n1.x=39,n1.y=0;
	n2.x=0,n2.y=8313;
	//神秘の数 
	//只要满足 n1.x>10,n2.y>n1.x*10，即可通过 
	n3.x=1,n3.y=1;
	for(rg i=1;i<=13;++i){
		for(rg j=1;j<=13;++j){
			for(rg k=1;k<=13;++k){
				ans[++cnt].x=n1.x*i+n3.x*k;
				ans[cnt].y=n2.y*j+n3.y*k;
			}
		}
	}
	//10*10*10可过 
	printf("2197\n");
	//13*13*13=2197
	for(rg i=1;i<=cnt;++i){
		printf("%d %d\n",ans[i].x,ans[i].y);
	} 
	return 0;
}
```

---

### 题解 8：题解：AT_agc051_b [AGC051B] Bowling

- 作者：Wei_Han（UID 658884）
- 发布时间：2026-11-06 21:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z9patt9z

> 无输入，在一个二维平面上，分别从横着，竖着，斜 $45$ 度，反斜 $45$ 度看，如果有两个点重合就只算一个，构造一种放点的方案，使得反斜 $45$ 度看到的点数最多，是其余的 $10$ 倍。
>
> $1 \le n \le 10^5$。

咦，看了一会调整了一下就做完了，这咋蓝了。

显然反斜必须看到所有点，否则我们可以把重合点删掉一定不劣。

考虑先把斜 $45$ 度这个删了，我们直接搞若干 $y = x + b$ 的十个点的线段。

然后考虑怎么构造十倍这个限制，考虑，如果横着平行再放一个斜线，我们可以让反斜都看到，横着只看到一条。

同理，把这两条再复制上去，可以调整到横着竖着都只看到两条，反斜可以看到所有点，这样就可以变成 $2$ 倍了。

同理我们再把这个 $2 \times 2$ 的斜线矩阵多翻倍一次，变成 $8 \times 8$ 的就过了？

用了 $10240$ 个点，虽然不是很优，但是挺好写的。

[$\text{Submission}$](https://atcoder.jp/contests/agc051/submissions/80591023)

---

### 题解 9：题解：AT_agc051_b [AGC051B] Bowling

- 作者：SpringFullGarden（UID 669825）
- 发布时间：2026-11-06 20:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3sco4jkz

考虑下面三个简单的情况：

- 如果 $n$ 个点放成一行，D 方向能看到 $n$ 个，A 方向能看到 $1$ 个。
- 如果 $n$ 个点放成一列，D 方向能看到 $n$ 个，C 方向能看到 $1$ 个。
- 如果 $n$ 个点放成向右上方的斜排，D 方向能看到 $n$ 个，B 方向能看到 $1$ 个。

如果将上面的“点”换成任意单位都是可以的，也就是可以将放成一行 $n$ 的点以及上方的 $n - 1$ 个空行作为一个单位，再放成一列，再放成一斜排，就能同时满足三个条件，三者的顺序任意，$n$ 取 $10$ 即可。

```cpp
int n = 10;
vector <pair <int, int>> p;
for(int k = 0; k < n; k++) 
	for(int i = 0; i < n; i++) for(int j = 0; j < n; j++) 
		p.push_back({k * n * n + i * n, k * n * n + j});
cout << p.size() << '\n';
for(auto it : p) cout << it.first << ' ' << it.second << '\n';
```

---

### 题解 10：AT_agc051_b 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2026-11-04 21:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/22xh9k4g

首先你构造的东西必须不能轴对称，不然从左下角和右下角看是一样的。因此考虑构造中心对称。

然后发现，从左上到右下的对角线，每条对角线上最多一个点，否则删去这个点不劣，这个观察可以简化构造。

发现如果只构造下图的一个平行四边形，只能做到 $d=2\max(a,b,c)$。因为这样构造 $b=2$，太小了，因此尝试平衡一下 $a,b,c$，复制几次平行四边形可以画出下图，可以做到 $a=6,b=8,c=8,d=24$。再多复制几遍就行了。

代码里选择的是，平行四边形高为 $10$，放 $6$ 行，$5$ 列的平行四边形。计算得 $a=60,b=55,c=60,d=600$，符合题目要求。

![4bf1fff082737b26d454513168afe8b8.png](https://cdn.luogu.com.cn/upload/image_hosting/zrspt8kv.webp)

```cpp
#include<bits/stdc++.h>
using namespace std;
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	// freopen("AT_agc051_b.out","w",stdout);
	// int lim=3000;
	// for(int n=1;n<=lim;n++)
	// {
	// 	for(int m=1;m<=lim;m++)
	// 	{
	// 		if(n*m>lim) break;
	// 		for(int k=1;k<=lim;k++)
	// 		{
	// 			if(2*n*m*k>lim) break;
	// 			int a=n*k,b=2*n*m,c=m*(k+1),d=2*n*m*k;
	// 			if(d>=10*max({a,b,c})) {cout<<n<<" "<<m<<" "<<k<<" "<<a<<" "<<b<<" "<<c<<" "<<d<<endl;break;}
	// 		}
	// 	}
	// }
	int n=5,m=6,k=10;//6 5 10
	cout<<2*n*m*k<<"\n";
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			int sx=(i-1)*2*m*k,sy=2*(j-1)*k;
			int tmp=k;
			while(tmp--) cout<<sx<<" "<<sy<<"\n"<<sx+1<<" "<<sy<<"\n",sx++,sy++;
		}
	}
	return 0;
}
```

---

### 题解 11：题解：AT_agc051_b [AGC051B] Bowling

- 作者：Albert_Wei（UID 676634）
- 发布时间：2026-11-04 16:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oki9bq88

# AGC051B Bowling 题解

[题目链接](https://atcoder.jp/contests/agc051/tasks/agc051_b)

题目中的四个量，分别是所有点的纵坐标、横纵坐标之差、横坐标、横纵坐标之和的不同取值个数。

考虑三个点：

$$
(1,1),\quad (1,2),\quad (2,2).
$$

它们在四个方向上的取值如下：

|   点    | 纵坐标 | 横纵坐标之差 | 横坐标 | 横纵坐标之和 |
| :-----: | :----: | :----------: | :----: | :----------: |
| $(1,1)$ |  $1$   |     $0$      |  $1$   |     $2$      |
| $(1,2)$ |  $2$   |     $-1$     |  $1$   |     $3$      |
| $(2,2)$ |  $2$   |     $0$      |  $2$   |     $4$      |

因此前三个方向都只能看到两个点，最后一个方向能看到三个点，比值为：

$$
\frac{\texttt{d}}{\max(\texttt{a},\texttt{b},\texttt{c})}=\frac32.
$$

单次构造的比值不够大，但如果能将这个构造重复若干层，让前三个量每次乘二，最后一个量每次乘三，就能不断放大比值。

具体地，初始只有点 $(0,0)$。每次将点集中的每个点 $(\texttt{x},\texttt{y})$ 替换为：

$$
(5\texttt{x}+1,5\texttt{y}+1),\quad
(5\texttt{x}+1,5\texttt{y}+2),\quad
(5\texttt{x}+2,5\texttt{y}+2).
$$

这相当于在横、纵坐标的五进制表示末尾，各添加一位。每层添加的两位，恰好组成最初的三个点之一。

此时横、纵坐标的每一位都在 $\{1,2\}$ 中，因此各有两种选择。两者之差的每层贡献在 $\{-1,0\}$ 中，将整个差取反后，就是每位在 $\{0,1\}$ 中的五进制数。两者之和的每一位则在 $\{2,3,4\}$ 中，故不会进位。

这些五进制表示都唯一，且每一位的选择相互独立。因此构造 $\texttt{k}$ 层后：

$$
\texttt{a}=\texttt{b}=\texttt{c}=2^{\texttt{k}},\qquad
\texttt{d}=3^{\texttt{k}}.
$$

取 $\texttt{k}=10$，得到：

$$
\texttt{a}=\texttt{b}=\texttt{c}=1024,\qquad
\texttt{d}=59049\ge 10\cdot1024.
$$

点数为 $3^{10}=59049$，不超过 $10^5$。每个坐标最大为：

$$
2\sum_{\texttt{i}=0}^{9}5^{\texttt{i}}
=\frac{5^{10}-1}{2}
=4882812<10^9.
$$

每层的三个选择对应不同的横纵坐标之和，因此任意两个点的坐标之和不同，点也不会重合。所有限制均满足，直接递归输出即可。

时间复杂度 $O(3^{\texttt{k}})$。

```cpp
/******************************
| Author:  Albert_Wei
| Problem: AGC051B Bowling
******************************/
#include <bits/stdc++.h>
using namespace std;

void dfs(int k, int x, int y) {
    if (k == 10) {
        cout << x << ' ' << y << '\n';
        return;
    }
    dfs(k + 1, x * 5 + 1, y * 5 + 1);
    dfs(k + 1, x * 5 + 1, y * 5 + 2);
    dfs(k + 1, x * 5 + 2, y * 5 + 2);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cout << 59049 << '\n';
    dfs(0, 0, 0);
    return 0;
}
```

---

### 题解 12：题解：AT_agc051_b [AGC051B] Bowling

- 作者：Galois_Field_1048576（UID 360265）
- 发布时间：2026-11-04 10:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4l5oa73l

一个理论上更优的做法?

**构造.** 考虑多项式 $f(x) = \sum_{i=0}^{3k-1} a_i x^i, g(x) = \sum_{i=0}^{3k-1} b_i x^i$, 满足:

- $(a_i, b_i)$ 是 $(0, 1)$, $(1, 0)$, $(1,1)$ 之一;
- $(0, 1)$, $(1, 0)$, $(1,1)$ 在 $(a_i, b_i)$ 中各自出现 $k$ 次.

则构造点 $(f(3), g(3))$. 这样一共构造出 $\dfrac{(3k)!}{(k!)^3}$ 个点. 只看 $f(3)$ 无法区分 $(1,0)$ 和 $(1,1)$, 因此从一个坐标轴的视角看, 只能区分出
$
\binom{3k}{k}
$
个点. 而只看 $f + g$ , 在三进制下只有 $1$ 和 $2$, 区分出的点也是 $\binom{3k}k$ 个. 但是对于 $f - g$, 在三进制下有 $-1,0,1$, 两两不同, 能区分出完整的 $\dfrac{(3k)!}{(k!)^3}$ 个点. 因此:
$$
\begin{aligned}
\dfrac d{\max\{a,b,c\}} = \binom{2k}{k}\sim \frac{4^k}{\sqrt{\pi k}}, \\
N = \dfrac{(3k)!}{(k!)^3} \sim \frac{\sqrt3}{2\pi}\frac{27^k}{k}.
\end{aligned}
$$
本题中取 $k = 3$ 即得到 $N = 1680$ 而 $d \ge 20 \cdot \max\{a,b,c\}$ 的构造.

---

