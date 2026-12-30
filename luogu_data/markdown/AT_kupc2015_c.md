# AT_kupc2015_c 最短経路

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_kupc2015_c

## 题目描述

给定一个简单有向图中任意两点间的最短距离的条件。请判断是否存在满足这些条件的有向图。

## 输入格式

输入由多组测试用例组成，通过标准输入给出。

第一行包含一个整数 $T$（$1 \leq T \leq 30$），表示测试用例的个数。接下来依次给出 $T$ 个测试用例。

对于第 $t$ 个测试用例（$1 \leq t \leq T$）：

第一行包含一个整数 $N_t$（$1 \leq N_t \leq 30$），表示图的顶点数。

接下来的 $N_t$ 行，每行包含 $N_t$ 个用空格分隔的整数，第 $i$ 行第 $j$ 个整数为 $a_{ij}$（$1 \leq i, j \leq N_t$，$-1 \leq a_{ij} \leq 10000$）。如果 $a_{ij} = -1$，表示从顶点 $i$ 到顶点 $j$ 不存在路径；否则，$a_{ij}$ 表示从顶点 $i$ 到顶点 $j$ 的最短距离。

## 输出格式

如果存在满足条件的有向图，输出 `YES`；否则输出 `NO`。

## 样例

### 样例输入 #1

```text
4
3
0 2 3
4 0 1
3 2 0
3
0 2 4
4 0 1
3 2 0
2
0 -1
-1 0
2
0 -1
-1 1
```

### 样例输出 #1

```text
YES
NO
YES
NO
```

## 提示

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：AT1531 最短経路

- 作者：Acerkaio（UID 514850）
- 发布时间：2022-07-22 20:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zwzqohu0

### 题意

给出一个邻接矩阵，表示两点最短路，请你判断是否存在该图。

### 使用算法

Floyd，其思想为以每个点为中转站，刷新所有入度和出度的距离。

### 思路

依据题意，因为要判断是否存在该图，即为判断给出的图中所有的两点距离是否为最短，由此得到以下两个判断方法：

1. 如果一点到本身距离不为 $0$，则该图不存在，因为要求最短，所以自己到自己到距离一定为 $0$。
1. 如果对于一个点，判断是否可以刷新他的出度和入度，即判断改点的入度与出度是否可以更短，如果可以，则该图不存在。

使用 Floyd 算法就能判断第二种判断方法。

### 代码实现

```cpp
#include <iostream>
#include <string.h>
#define int long long
using namespace std;
int T, edge[10001][10001];
signed main() {
	cin >> T;
	while (T--) {
		int N;bool flag = 0;
		cin >> N;
		for (int i = 1; i <= N; ++i) {
			for (int j = 1; j <= N; ++j) {
				int x;
				cin >> x;
				if(i == j && x != 0) flag = 1;
				edge[i][j] = x != -1?x:0x7fffffff;
			}
		}
		for (int k = 1; k <= N; ++k) {
			for (int i = 1; i <= N; ++i) {
				for (int j = 1; j <= N; ++j) {
					if (edge[i][k] + edge[k][j] < edge[i][j]) {
						flag = 1;
						break;
					}
				}
			}
		}
		if(flag) {
			cout << "NO\n";
		} else {
			cout << "YES\n";
		}
	}
	return 0;
}
```

---

### 题解 2：题解 AT1531 【最短経路】

- 作者：_Pure_（UID 184405）
- 发布时间：2019-09-11 21:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/38vuepwr

为友好的最短路入门题目献上简陋的代码
------------
题目大意为 在一个有向图中 点A可以通过不同路径到达另外一点B 其中边A->B应该是由A到B的最短距离 那么我们可以得到第一个判断依据

1 若两点间距离可以通过另一个中间节点来更新其原本距离 那么该图不合法

另外我们知道 一个点到它自身的距离是0 那么我们得到了另一个判断依据

2 若点到自身的的距离非零 那么该图不合法

由于题目数据范围非常小 所以输入时判断依据2 然后对整张图Floyd判断依据1即可

```cpp
#include<iostream>
#include<cstdio>
#include<cstring>
using namespace std;
int t,n,mapp[40][40];
int main()
{
	cin>>t;
	for(int o=1;o<=t;o++)
	{
		memset(mapp,100000,sizeof(mapp));
		int flag=0;//变量flag记录是否合法
		cin>>n;
		for(int i=1;i<=n;i++) 
		for(int j=1;j<=n;j++)
		{
			cin>>mapp[i][j];
			if(mapp[i][j]==-1)mapp[i][j]=100000;
			if(i==j&&mapp[i][j]!=0)flag=1;//输入时判断
		}
		for(int k=1;k<=n;k++)
		for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
		if(mapp[i][k]+mapp[k][j]<mapp[i][j])//floyd能够更新则flag=1 表示不合法
		{
			flag=1;
			break;
		}
		if(flag==1)cout<<"NO"<<endl;//注意输出的大小写
		else cout<<"YES"<<endl;
	}
	return 0;
}
```

---

