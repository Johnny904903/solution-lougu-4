# CF62C Inquisition

- 难度：提高+/省选−（difficulty=5）
- 标签：计算几何
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF62C

## 题目描述

在中世纪时期，有一个传统习俗，会将女巫和她们的宠物——黑猫——一起烧死在木柴堆上。到了十五世纪末，黑猫的数量已经消失殆尽。局势的严峻促使建立了紧急宗教裁判委员会（EIC）。

决议 #666 规定：只有当一只白猫身上的黑色斑点的周长超过可接受的标准时，这只白猫才被视为黑猫。但是，这一可接受的标准到底是多少呢？每个裁判员会根据实际情况自行决定。你的任务就是计算猫毛上黑斑斑点的周长。

同一份决议还规定，猫的毛是一个边长为 $10^{5}$ 的白色正方形。在测量斑点时，通常将皮毛的左下角放在坐标原点 $(0,0)$，右上角放在坐标 $(10^{5},10^{5})$。猫的斑点为非退化三角形，斑点之间可能相交或重叠，但保证每对三角形斑点的各自边之间最多有一个公共点。

在本题中，我们将周长定义为猫毛颜色发生变化的边界线总长度。

## 输入格式

第一行输入一个整数 $n$，表示猫皮毛上的斑点数目，$0\le n \le 100$。接下来的 $n$ 行中，每一行有 $6$ 个整数：$x_{1i}$、$y_{1i}$、$x_{2i}$、$y_{2i}$、$x_{3i}$、$y_{3i}$，表示第 $i$ 个三角形斑点的三个顶点的坐标（$0 < x_{ji}, y_{ji} < 10^{5}$）。

## 输出格式

输出一个实数，为所有三角形斑点的联合所形成的周长。你的答案与标准答案的误差不得超过 $10^{-6}$。

## 样例

### 样例输入 #1

```text
1
1 1 2 1 1 2
```

### 样例输出 #1

```text
3.4142135624
```

### 样例输入 #2

```text
3
3 3 10 3 3 10
1 1 9 4 5 6
2 2 11 7 6 11
```

### 样例输出 #2

```text
37.7044021497
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：CF62C Sol

- 作者：CarroT1212（UID 319803）
- 发布时间：2024-04-18 11:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e7lhv1mb

非常好计算几何，使我的大脑旋转卡壳。

~~虽然这题用不到旋转卡壳。~~

------------

### 题目大意

求平面上 $n$ 个三角形的面积并的周长。答案误差不超过 $10^{-6}$。保证没有两个三角形的边出现重合（但可以相交）。

$1 \le n \le 100$，$0<x_{1i},y_{1i},x_{2i},y_{2i},x_{3i},y_{3i}<10^5$。

------------

### 做法概要

我们可以把每一个三角形的边分割成若干条线段，使得每一段中间都没有其它三角形的边穿过，也就是按这个三角形的边与其它三角形的交点把每条边切割开来。

然后对于每一条线段，取它上面的一个点（比如中点），判一下这个点是否被某个其它的三角形包含。因为这是分割之后的线段，这个点被包含等价于这条线段被包含。把所有没被包含的线段长度加起来即是答案了。

复杂度 $O(n^3)$。STL 什么的可能带个 $\log$。

------------

### 某些细节

特别提一下以造福之后跟我一样做这题时对计算几何一窍不通的人。本段部分参考自 [OIwiki 二维计算几何基础](https://oiwiki.com/geometry/2d)，有误欢迎指出。

#### 如何求两条线段的交点坐标？

你当然可以列出解析式暴力解方程，但是要特判斜率不存在之类的阴间情况。有一种稍微优美一点的向量做法。假设你知道高中向量以及三角函数相关知识。

![](https://cdn.luogu.com.cn/upload/image_hosting/zj313pd0.png)

借用一张 OIwiki 的图。假设只考虑两条线段所在的直线。现在我们想要求出直线 $AB,CD$ 的交点 $E$。因为 $AB,CD$ 方向已知，只要知道直线上某一个点与 $E$ 的距离 $l$，简单计算一下就可以知道 $E$ 的坐标了。

考虑设 $\textbf{a}=\overrightarrow{AB}$，$\textbf{b}=\overrightarrow{CD}$，$\textbf{u}=\overrightarrow{DB}$，那么由向量叉积的几何意义与正弦定理，$|\textbf{a}\times \textbf{b}|=|\textbf{a}||\textbf{b}|\sin \beta$，$|\textbf{u}\times \textbf{b}|=|\textbf{u}||\textbf{b}|\sin \theta$，作商得 $T=\frac{|\textbf{u}\times \textbf{b}|}{|\textbf{a}\times \textbf{b}|}=\frac{|\textbf{u}|\sin\theta}{|\textbf{a}|\sin\beta}$。$\textbf{a},\textbf{b}$ 平行时 $T$ 无意义，即没有交点。

又由图知 $\left|\frac{|\textbf{u}|\sin\theta}{\sin\beta}\right|=|BE|=l$，那么 $T|\textbf{a}|=l$，这是一个数的形式，把 $|\textbf{a}|$ 换成 $\textbf{a}$ 就可以使其变为与 $\textbf{a}$ 同向的一条长度为 $l$ 的向量。所以用 $B$ 减去 $T\textbf{a}$ 就可以得到 $E$ 坐标了。

这么做比较优美是因为叉积可以用另一种方式计算：两个空间向量 $\textbf{a}=(x_1,y_1,z_1),\textbf{b}=(x_2,y_2,z_2)$ 的叉积结果 $\textbf{c}=\textbf{a}\times \textbf{b}=(y_1z_2-y_2z_1,x_2z_1-x_1z_2,x_1y_2-x_2y_1)$，代入 $z_1=z_2=0$ 即 $c=(0,0,x_1y_2-x_2y_1)$。这可太好算了。

这是直线的情况，放到线段上，看一下这个交点合不合法即可。总之就是 $E=B-\frac{|\textbf{u}\times\textbf{b}|}{|\textbf{a}\times\textbf{b}|}\textbf{a}$。

#### 如何判断一个点是否在三角形内部？

有几个常用的方法。命名也许不太准确。

+ 射线定理：从这个点引出一条**不与多边形相切**的射线，那么如果射线与多边形相交的点数为**奇数**则说明在**内部**，否则在外部。容易感性理解。对任意多边形都成立。

+ 向量叉积：用叉积判一下这个点是否在每一条边的同一侧。对凸多边形成立。

+ 回转数算法：将此点与多边形的所有顶点连线，然后**将相邻两个顶点连的线的夹角相加**（有正负性），为 $0$ 则在外部，否则在内部。对任意多边形都成立。

+ 面积法：把三角形的三个顶点与这个点连边，又形成三个小三角形。很明显这个点在三角形内部仅当**三个小三角形的面积和等于原三角形**。海伦公式/叉积（如果是坐标系上）计算三角形面积即可。对凸多边形成立，叉积算面积。

本题使用面积法应该是最方便且最易于理解的。

#### 如何求出每条边被分割成了哪几条线段？

给每条边开一个 `set`，把交点扔进去去重排序一下即可。这里用 `pair` 非常方便。

------------

### 代码

事实证明写计算几何题你的码题体验直线取决于选用的实现方式。用 `pair<long double,long double>` 封装好点/向量再写可以写得非常舒适。

由于写的时候向量基础不好于是算三角形面积时没想起来有个东西叫做叉积。

upd：代码里求线段交点的地方有点小问题，求出来可能在直线（而不是线段）上。

```cpp
using ll=long long; using ld=long double;
using pii=pair<int,int>; using pll=pair<ll,ll>;
using pld=pair<ld,ld>; using lin=pair<pld,pld>;
const int I=1e9;
const ll J=1e18,N=107;
const ld eps=1e-5;
ll n;
ld ans;
pld a[N][3];
lin b[N][3];
set<pld> s[N][3];
ld operator * (pld x,pld y) { return x.fi*y.se-x.se*y.fi; }
pld operator * (pld x,ld y) { return {x.fi*y,x.se*y}; }
pld operator + (pld x,pld y) { return {x.fi+y.fi,x.se+y.se}; }
pld operator - (pld x,pld y) { return {x.fi-y.fi,x.se-y.se}; }
ld dis(pld x,pld y) { return sqrt((x.fi-y.fi)*(x.fi-y.fi)+(x.se-y.se)*(x.se-y.se)); }
ld are(ld x,ld y,ld z) { ld p=(x+y+z)/2; return sqrt(p*(p-x)*(p-y)*(p-z)); }
pld its(lin x,lin y) {
	pld xx=x.se-x.fi,yy=y.se-y.fi,zz=x.se-y.se;
	if (xx*yy==0) return {-1,0};
	else {
		ld t=(zz*yy)/(xx*yy);
		if (t<0||t>1) return {-1,0};
		return x.se-xx*t;
	}
}
bool in(pld x,pld y,pld z,pld w) {
	ld s=are(dis(x,y),dis(y,z),dis(x,z)),s1=are(dis(x,y),dis(y,w),dis(x,w)),
	s2=are(dis(x,z),dis(z,w),dis(x,w)),s3=are(dis(y,z),dis(z,w),dis(y,w));
	return abs(s-s1-s2-s3)<eps;
}
void mian() {
	scanf("%lld",&n);
	for (ll i=1;i<=n;i++) {
		for (ll j=0;j<3;j++) scanf("%Lf%Lf",&a[i][j].fi,&a[i][j].se);
		for (ll j=0;j<3;j++) b[i][j]={a[i][j],a[i][(j+1)%3]};
	}
	for (ll i=1;i<=n;i++) for (ll j=0;j<3;j++) {
		s[i][j].insert(b[i][j].fi),s[i][j].insert(b[i][j].se);
		for (ll k=1;k<=n;k++) if (k!=i) for (ll l=0;l<3;l++) {
			lin x=b[i][j],y=b[k][l];
			pld ret=its(x,y);
			if (ret.fi>=0) s[i][j].insert(ret);
		}
	}
	for (ll i=1;i<=n;i++) for (ll j=0;j<3;j++) {
		auto it=s[i][j].begin(),ti=it;
		ti++;
		for (;ti!=s[i][j].end();it++,ti++) {
			pld x=*it,y=*ti,z=(x+y)*0.5; ld flg=1;
			for (ll o=1;o<=n&&flg>0;o++) if (o!=i) if (in(a[o][0],a[o][1],a[o][2],z)) flg=0;
			ans+=flg*dis(x,y);
		}
	}
	printf("%.10Lf",ans);
}
```

---

