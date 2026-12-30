# CF46G Emperor's Problem

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF46G

## 题目描述

这发生在伟大的 Berland 帝国时期。一次，皇帝梦见神使传来神谕，命令建造一座基座为有 $n$ 个角的凸多边形的神庙。第二天早晨，皇帝便下令修建一座正 $n$ 边形基座的神庙。神庙建成后不久，帝国便遭受了灾难和歉收。在一次地震摧毁了神庙后，皇帝明白自己或许惹怒了众神，导致灾祸降临。于是他下令召见智者。当智者到来时，皇帝将梦境讲给他听，并问道：“至智者啊，告诉我，我何以惹怒众神？”智者答道：“陛下，依我之见，神灵盛怒，是因陛下过于草率，未听完神谕便仓促行事。”

果然，在接下来的夜晚，神使再次出现，责备皇帝选择了一个不完美的形状建造神庙。“但还有比正多边形更完美的形状吗？”皇帝在梦中呼喊。神使这才把神谕讲完：

- 多边形的所有顶点都应位于格点上。
- 所有边的长度都要互不相同。
- 在满足这些条件的多边形中，应选择最大边最小的那个。

你是一名忠诚的建筑师，需要绘制神庙的设计图。请注意，多边形应为简单多边形（边界不自交或重合）、凸多边形，允许有三点共线。

## 输入格式

第一行为一个整数 $n$，表示多边形的边数（$3 \leq n \leq 10000$）。

## 输出格式

如果可以构造满足条件的多边形，第一行输出"YES"（不带引号）。接下来 $n$ 行，每行输出两个整数，依逆时针顺序给出多边形各个顶点的坐标。坐标的绝对值不得超过 $10^9$，任意两个顶点不能重合。你可以输出任意一个可行解。

如果无法构造，输出"NO"（不带引号）。

## 样例

### 样例输入 #1

```text
3
```

### 样例输出 #1

```text
YES
0 0
1 0
0 2
```

### 样例输入 #2

```text
3
```

### 样例输出 #2

```text
YES
0 1
-1 0
-1 -1
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 CF46G 【Emperor's Problem】

- 作者：rEdWhitE_uMbrElla（UID 119553）
- 发布时间：2018-12-16 01:31
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/u0174j3q

CodeForces的标签中说这题是计算几何题，，，而官方题解里说这是贪心题，，，然而我认为这就是一道暴力题。。

设有两个点$(x_1,y_1)$和$(x_2,y_2)$，则这条边的长$l=\sqrt{(x_1-x_2)^2+(y_1-y_2)^2}$，那么$l^2=(x_1-x_2)^2+(y_1-y_2)^2$。我们定义{X,Y}为这条边的移动量，则$\{X,Y\}=\{x_1-x_2,y_1-y_2\}$。所以有$X^2+Y^2=l^2$。

假设有一个n边形，则有$\{\sum_{i=1}^{i=n}X_i,\sum_{i=1}^{i=n}Y_i\}=\{0,0\}$，所以$\sum_{i=1}^{i=n}(X_i)^2$和$\sum_{i=1}^{i=n}(Y_i)^2$皆为偶数，所以$\sum_{i=1}^{i=n}(l_i)^2$为偶数。

于是我们可以假设有一点为(0,0),第一条边为最长边。从4开始穷举$l^2$(因为1,2,3是不可能作为$l^2$)，我们知道从(0,0)为一个端点，选另一个整数格点作为另一个端点且线段长度为l的线段最多有8个，我们可以任意选一个线段作为第一条边，于是$X_1$和$Y_1$便就已知了。然后就转化为了一个更简单的问题：已知$X_1$和$Y_1$的值，求$\left\{\begin{matrix} \sum_{i=2}^{i=n}X_i=-X_1 \\  \sum_{i=2}^{i=n}Y_i=-Y_1 \\ l_{i(2\le i\le n)}\le l_1 \end{matrix}\right.$的一组解。这个可以配合奇偶性快速求出。

代码如下：

```
#include <bits/stdc++.h>
using namespace std;

struct point {
	int x , y , r;
	point() {}
	point(int a,int b):x(a) , y(b) , r(a*a + b*b){}
	bool operator == (point &cmp) const {
		return r == cmp.r;
	}
};
vector <point> vec;
vector <pair<int,int> > X , Y;

bool cmp1(const point &a,const point &b) {
	return a.r < b.r;
}
bool cmp2(const point &a,const point &b) {
	return atan2(a.y+0.0 , a.x+0.0) < atan2(b.y+0.0 , b.x+0.0) - 1e-8;
}
void init() {
	for (int i = 0 ; i < 200 ; i ++) {
		for (int j = i ; j < 200 ; j ++) {
			vec.push_back(point(i , j));
		}
	}
	sort(vec.begin() , vec.end() , cmp1);
	vec.erase(unique(vec.begin() , vec.end()) , vec.end());
}

int main() {
	ios_base::sync_with_stdio(false);
	init();
	int n;
	cin >> n;
	int del = 0;
	for (int i = 4 , cnt = 2 , bit = 1; ; i ++) {
		int p = bit;
		int q = (vec[i].x + vec[i].y) & 1;
		if (p && q) {
			if (++cnt == n) del = 3;
			++cnt;
		} else if (p && !q) {
			if (++cnt == n) del = 6;
		} else if (!p && !q) ++ cnt;
		bit = (p + q) & 1;
		if (cnt >= n) {
			int sum = 0;
			for (int j = 1 ; j <= i ; j ++) {
				if (j == del) continue;
				X.push_back(make_pair(vec[j].x , X.size()));
				Y.push_back(make_pair(vec[j].y , Y.size()));
				sum = (sum + vec[j].x) & 1;
			}
			if (sum & 1) swap(X[0].first , Y[0].first);
			break;
		}
	}
	sort(X.begin() , X.end());
	sort(Y.begin() , Y.end());
	int sumX = 0 , sumY = 0;
	for (int i = X.size() - 1 ; i >= 0 ; i --) {
		if (abs(sumX - X[i].first) < abs(sumX + X[i].first)) {
			sumX -= X[i].first;
			X[i].first = -X[i].first;
		} else sumX += X[i].first;
		if (abs(sumY - Y[i].first) < abs(sumY + Y[i].first)) {
			sumY -= Y[i].first;
			Y[i].first = -Y[i].first;
		} else sumY += Y[i].first;
	}
	while (sumX || sumY);
	for (int i = 0; i < X.size() ; i ++) {
		vec[ X[i].second ].x = X[i].first;
		vec[ Y[i].second ].y = Y[i].first;
	}
	vec.erase(vec.begin() + X.size() , vec.end());
	sort(vec.begin() , vec.end() , cmp2);
	cout<<"YES"<<endl;
	int sumx = 0 , sumy = 0;
	for (int i = 0 ; i < vec.size() ; i ++) {
		sumx += vec[i].x;
		sumy += vec[i].y;
		cout << sumx << ' ' << sumy << endl;
	}
	return 0;
}
```

---

