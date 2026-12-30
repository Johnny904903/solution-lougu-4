# AT_arc015_3 [ARC015C] 変わった単位

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：65536 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc015_3

## 题目描述

许多单位是以 $10$ 及其幂次为基础构建的。然而，现实中也存在一些并非如此的单位。  
其中最著名的就是与时间相关的单位。例如，$1$ 分钟等于 $60$ 秒，$1$ 小时等于 $60$ 分钟，$1$ 天等于 $24$ 小时，等等。  

现在，你将获得一个单位换算表。请根据这个换算表，编写一个程序，输出“最大单位”用“最小单位”表示时的换算关系。  
例如，若给出如下换算表：

- $1week = 7day$
- $1day = 24hour$
- $1hour = 60min$
- $1min = 60sec$
 
则应输出 $1week = 604800sec$。输入格式如下所示。

## 输入格式

第一行包含一个整数 $N\ (1 \leq N \leq 200)$，表示换算表的行数。  
接下来的 $N$ 行，每行包含三个以半角空格分隔的内容，分别为单位 $large_i$、系数 $m_i$、单位 $small_i$。  
对于第 $i$ 行，$1 \times large_i = m_i \times small_i$ 恒成立。  
单位名 $large_i$ 和 $small_i$ 均由不超过 $10$ 个小写英文字母组成。

## 输出格式

设最大单位为 $a$，最小单位为 $b$，系数为 $M$，请输出 $1a = Mb$ 的形式。  
输出末尾需换行。

## 提示

- $M$ 不超过 $10^9$。
- 换算表中所有单位的大小均不相同，不存在同一大小的不同名称单位。
- 换算表中一定可以唯一确定最大和最小的单位。
- 换算表的顺序是无序的，不一定从大到小排列。
- 每一行的输入不一定是相邻单位之间的关系。例如，若存在 hour > min > sec 的顺序，也可能出现 hour 3600 sec 这样的输入。
- 换算表中不会出现矛盾的描述。

示例：

```
4
week 7 day
day 24 hour
hour 60 min
min 60 sec
```

输出：

```
1week=604800sec
```

- $1week = 7 \times 24 \times 60 \times 60sec = 604800sec$

```
3
sic 29 cou
gal 493 cou
gal 17 sic
```

输出：

```
1gal=493cou
```

- $1gal = 17 \times 29cou = 493cou$
- 第二行已经给出了 $1gal = 493cou$，无需再计算。
- 换算表的每一行不一定是相邻单位之间的关系。

```
5
chou 360 shaku
jou 100 sun
ken 60 sun
li 2160 ken
li 12960 shaku
```

输出：

```
1li=129600sun
```

- $1li = 2160 \times 60sun = 129600sun$
- 有些输入行可能在计算中并不需要。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT766 変わった単位

- 作者：阿丑（UID 364963）
- 发布时间：2021-07-03 16:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ejz4f3us

[传送门](https://www.luogu.com.cn/problem/AT766)

#### 前置知识：

字符串（string）。

#### 题意：

- 给出 $n$ 个单位之间的换算关系，求最大和最小单位之间的换算关系。

- $1\le n\le 200$，给出的换算关系的系数均为正整数，答案是不超过 $10^9$ 的正整数， 没有不同的单位表示相同的大小。

#### 思路：

1. 将每个单位用唯一的标号代替，并存储每两个标号之间的换算关系（如果有）。

2. 将第一个标号对应的单位的值设为 $1$，并考虑每一个标号的值。用最大值除以最小值即为答案。

---

#### 将每个单位用标号代替

在输入单位 $t$ 时，扫描一遍曾经输入过的单位，如果发现单位 $s$ 与 $t$ 的字符串相同，则使用相同的标号；否则新建一个标号。

```cpp
int x=0;
string t;
cin>>t;
for(int i=1; i<=tot; ++i) if(t==s[i]) x=i;	//扫描之前出现过的字符串 
if(!x) x=++tot, s[x]=t;	//没出现过，新建一个标号，并且把 t 归类到“曾经出现过的字符串”中 
```

这一步的目的是把 string 转换为 int。这样，就可以很方便地使用二维数组来存储单位之间的换算关系：

定义二维数组 $a_{x, y}$，表示 $x=a_{x, y}y$。如果 $a_{x, y}=0$，则代表 $x$ 与 $y$ 之间没有给出换算关系。

注意，当题目输入了 $a_{x, y}$ 时，我们同时知道了 $a_{y, x}$ 的值，因为 $a_{x, y}a_{y, x}=1$。

---

#### 推答案

将某一个标号的“值”设为 $1$。对于每一个标号，通过上一步存储的换算关系，推出可以跟它换算的单位的“值”。

对于每一个被推出了“值”的单位，再重复以上操作，就可以推出所有单位的“值”了。

```cpp
void solve(int x) {
	for(int y=1; y<=tot; ++y)	//枚举每一个 y 
		if(a[x][y]>1e-9 && !vis[y])	//如果 x y 之间有换算关系并且 y 没有被计算过 
			v[y]=v[x]/a[x][y], vis[y]=1, solve(y);
			// x=a[x][y]*y，所以 y=x/a[x][y]；也可以写 y=a[y][x]*x 
}
```

最后再扫描一遍“值”，就可以得到最大单位与最小单位以及他们之间的系数。

---

给出完整代码。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int mN=1e3+100;
int n;
double a[mN][mN], v[mN];
int tot;
string s[mN];

bool vis[mN];
int mx=1, mn=1;
void solve(int x) {
	for(int y=1; y<=tot; ++y)
		if(a[x][y]>1e-9 && !vis[y])
			v[y]=v[x]/a[x][y], vis[y]=1, solve(y);
}
int main() {
	cin>>n;
	while(n--) {
		int x=0, y=0, k;
		string t;
		cin>>t;
		for(int i=1; i<=tot; ++i) if(t==s[i]) x=i;
		if(!x) x=++tot, s[x]=t;
		cin>>k;
		cin>>t;
		for(int i=1; i<=tot; ++i) if(t==s[i]) y=i;	//y 与 x 同理 
		if(!y) s[y=++tot]=t;
		a[x][y]=k, a[y][x]=1.0/k;	//x=ky, y=1/k x
	}
	v[1]=1, vis[1]=1, solve(1);
	for(int i=2; i<=tot; ++i) {	//扫描所有单位并求出极值 
		if(v[i]<v[mn]) mn=i;
		if(v[i]>v[mx]) mx=i;
	}
	cout<<1<<s[mx]<<"="<<(int)(v[mx]/v[mn]+0.5)<<s[mn]<<endl;	//+0.5 是为了四舍五入 
	return 0;
}
```

---

