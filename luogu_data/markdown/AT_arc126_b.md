# AT_arc126_b [ARC126B] Cross-free Matching

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc126_b

## 题目描述

在坐标平面上，有 $2N$ 个顶点，其 $x$ 坐标为 $1, 2, \ldots, N$，$y$ 坐标为 $0$ 或 $1$，即顶点为 $(1, 0), \ldots, (N, 0), (1, 1), \ldots, (N, 1)$。在这些顶点中，有 $M$ 条线段，每条线段 $i$ 连接 $(a_i, 0)$ 和 $(b_i, 1)$。

你需要从这 $M$ 条线段中选出 $K$ 条，使得任意两条被选中的线段都没有公共点（即没有公共端点）。请注意，线段的两个端点也算作线段包含的点。请你求出可能选出的 $K$ 的最大值。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$  
> $a_1$ $b_1$  
> $\vdots$  
> $a_M$ $b_M$

## 输出格式

输出可能选出的 $K$ 的最大值。

## 样例

### 样例输入 #1

```text
3 3
1 2
2 3
3 1
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
3 5
1 1
2 1
2 2
3 2
3 3
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
7 5
1 7
7 1
3 4
2 6
5 2
```

### 样例输出 #3

```text
1
```

## 提示

## 限制条件

- $1 \leq N, M \leq 2 \times 10^5$
- $1 \leq a_i, b_i \leq N$
- 如果 $i \neq j$，则 $a_i \neq a_j$ 或 $b_i \neq b_j$

## 样例解释 1

选择第 $1$、$2$ 条线段是最优解之一。例如，第 $1$ 条线段和第 $3$ 条线段包含了同一个点 $\left(\frac{5}{3}, \frac{2}{3}\right)$，因此不能同时选择。  
![](https://img.atcoder.jp/arc126/3e4cb12392855ea49b7ed0b643ebd370.png)

## 样例解释 2

选择第 $1$、$3$、$5$ 条线段是最优解之一。例如，第 $1$ 条线段和第 $2$ 条线段包含了同一个点 $(1, 1)$，因此不能同时选择。  
![](https://img.atcoder.jp/arc126/416681cace776c87fac353e0acb9c4a1.png)

## 样例解释 3

![](https://img.atcoder.jp/arc126/2436c39ccc0fa35fc57d35647bce9f08.png)

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_arc126_b [ARC126B] Cross-free Matching

- 作者：fush（UID 755820）
- 发布时间：2024-11-29 13:19
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/b2ig7fik

## 题意
有两行，一行 $n$ 个点，和 $m$ 条线（从第一行的节点连向第二行的节点）。
现在问你最多留下多少线，能使任意两条线均不相交。
## 思路
为了方便描述，第 $a$ 条线的第一行节点是 $a_x$，第二行节点是 $a_y$。

显然，两条相交的线 $a, b$ 必然满足，$a_x < b_x \land a_y > b_y$ 或是 $a_x = a_x \lor a_y = b_y$。

那么我们对 $a_x$ 做升序，相等时 $a_y$ 做降序（规避第二种情况）。

这样我们只需要对 $a_y$ 求最长上升子序列即可。
## 代码
```c++
#include<bits/stdc++.h>
using namespace std;
#define endl '\n'
constexpr int N = 1e6 + 10;
struct A{int x, y;}a[N];
int f[N], tot, n, m;
int find(int x){
	int l = 0, r = tot;
	while(l < r){
		int mid = (l + r) >> 1;
		if(f[mid] < x)l = mid + 1;
		else r = mid;
	}
	return l;
}
int32_t main(){
	cin.tie(0)->sync_with_stdio(0);
	int n, m;
	cin >> n >> m;
	for(int i = 1; i <= m; i++)
		cin >> a[i].x >> a[i].y;
	sort(a + 1, a + 1 + m, [](A&i, A&j){return (i.x ^ j.x) ? (i.x < j.x) : (i.y > j.y);});
	f[tot = 1] = a[1].y;
	for(int i = 1; i <= m; i++){
		if(a[i].y > f[tot])f[++tot] = a[i].y;
		else f[find(a[i].y)] = a[i].y;
	}
	cout << tot << endl;
	return 0;
}
```

---

### 题解 2：[ARC126B] 题解

- 作者：SlyCharlotte（UID 378222）
- 发布时间：2023-03-21 14:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vhabukmv

# 题意
$n$ 个点，$m$ 个匹配。

$m$ 行数，每行两个数，表示 $(a_i, 0)$ 和 $(1, b_i)$ 有一条边。

现在问你，左边的一个点最多匹配右边的一个点，注意：任意两个边不能有交点，最多匹配多少个边。

# 分析
题目让保证不能存在逆序对，同时一个点只能匹配一个点，所以我们求的是序列的最长上升子序。

相对于城市匹配，每个点在给的时候可以有多个匹配的，我们可以对第一维升序，第二维降序，通过单调栈来维护上升子序就保证每个 $x$ 只会向栈中添加一个元素。
# 代码
```cpp

struct Node{
  int x, y;
  bool operator< (const Node &W) const{
    if (x == W.x) return y > W.y;
    return x < W.x;
  }
}a[N];
int stk[N], top;//求最长上升子序列
int main()
{
  cin >> n >> m;
  for (int i = 0; i < m; i ++ )
  {
    int x, y; scanf("%d%d", &x, &y);
    a[i] = {x, y};
  }
  sort(a, a + m);
  for (int i = 0; i < m; i ++ )
  {
    if (!top || a[i].y > stk[top]) stk[++ top] = a[i].y;
    else *lower_bound(stk + 1, stk + 1 + top, a[i].y) = a[i].y;
    // printf("top = %d, stk[top] = %d, a[i].x = %d, a[i].y = %d\n", top, stk[top], a[i].x, a[i].y);
  }
  // for (int i = 1; i <= top; i ++ ) cout << stk[i] << " ";
  // cout << endl;
  cout << top << endl;
  return 0;
}
```

---

