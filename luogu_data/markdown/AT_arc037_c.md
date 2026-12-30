# AT_arc037_c [ARC037C] 億マス計算

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc037_c

## 题目描述

高桥君决定通过“N²格计算”来提升自己的计算能力。“N²格计算”是指准备一个 $N$ 行 $N$ 列的表格进行计算。在第 $i$ 行的最左侧格子的左边写有数字 $a_i$，在第 $j$ 列的最上方格子的上方写有数字 $b_j$。高桥君会在这个表格的第 $i$ 行第 $j$ 列格子中写下 $a_i \times b_j$ 的值。

很快他就完成了所有计算，觉得有些无聊，于是决定将自己写下的 $N^2$ 个值按升序排列。请你求出排序后从小到大第 $K$ 个（从 $1$ 开始计数）值是多少。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $K$ $a_1$ $a_2$ ... $a_N$ $b_1$ $b_2$ ... $b_N$

- 第 $1$ 行包含表格的行数和列数 $N$（$1 \leq N \leq 30000$），以及要求的排序后第 $K$ 个值的位置 $K$（$1 \leq K \leq N^2$），以空格分隔。
- 第 $2$ 行包含每一行左侧写的数字 $a_i$（$1 \leq a_i \leq 10^9$），共 $N$ 个，以空格分隔。
- 第 $3$ 行包含每一列上方写的数字 $b_j$（$1 \leq b_j \leq 10^9$），共 $N$ 个，以空格分隔。

## 输出格式

请输出高桥君在表格中写下的 $N^2$ 个值按升序排列后从小到大第 $K$ 个（从 $1$ 开始计数）值，并换行。

## 样例

### 样例输入 #1

```text
2 3
2 3
3 5
```

### 样例输出 #1

```text
10
```

### 样例输入 #2

```text
3 7
1 2 1
2 1 2
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
4 8
701687787 500872619 516391519 599949380
458299111 633119409 377269575 717229869
```

### 样例输出 #3

```text
317112176525562171
```

## 提示

## 部分分

本题设有部分分。

- 满足 $1 \leq N \leq 10$ 的测试点占 $5$ 分。

## 样例解释 1

将高桥君写下的值按升序排列后为 $6,\ 9,\ 10,\ 15$，从小到大第 $3$ 个值为 $10$。

## 样例解释 2

将高桥君写下的值按升序排列后为 $1,\ 1,\ 2,\ 2,\ 2,\ 2,\ 2,\ 4,\ 4$，从小到大第 $7$ 个值为 $2$。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_arc037_c [ARC037C] 億マス計算

- 作者：yzx3195（UID 1031878）
- 发布时间：2024-05-22 12:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3sfu1h78

# 题目大意
给你两个长度为 $n$ 的数组 $a$，$b$，现在将两个数组内的元素两两相乘，求在新数组中第 $k$ 小的数是多少。
# 做法
显然，暴力并不可行，考虑二分答案。

我们每次二分出一个答案 $midl$，然后在 $b$ 数组中查找有几个数是大于 $midl$ 的，然后与 $k$ 比较就可以知道二分出来的答案的合法性。

那怎么查找？显然也可以用二分。这样就结束了。

~~听说这道题是模板~~。

# Code
```cpp
#include<bits/stdc++.h>
using namespace std;

const int MAXN = 1e04 * 5 + 7;

#define int long long

int n, k;

int a[MAXN];

int b[MAXN];

int ans;

bool check(int midl)
{
	int cnt = 0;
	for(int i = 1; i <= n; i++)
	{
		int l = 1, r = n, lim = midl / a[i];
		while(l <= r)
		{
			int mid = (l + r) >> 1;
			if(lim >= b[mid])
				l = mid + 1;
			else
				r = mid - 1;
		}
		cnt += (r);
	}
//	cout << cnt << "\n";
	return cnt >= k;
}

signed main()
{
	scanf("%lld%lld", &n, &k);
	
	for(int i = 1; i <= n; i++)
		scanf("%lld", &a[i]);
		
	for(int i = 1; i <= n; i++)
		scanf("%lld", &b[i]);
	
	sort(b + 1, b + n + 1);
		
	int l = 0, r = 1e18;
	
	while(l <= r)
	{
		int mid = (l + r) >> 1;
		if(!check(mid))
			l = mid + 1;
		else
			r = mid - 1;
	}
	
	printf("%lld\n", ++r);
	
	return 0;
}
```

---

### 题解 2：AT_arc037_c题解

- 作者：chexist（UID 742275）
- 发布时间：2024-05-11 14:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z98y6wm5

## 分析

这题其实不难，主要是二分。

先将 $b$ 数组排序，然后二分第 $k$ 小等于多少，$check$ 函数就枚举每个 $a_i$，通过二分 $b_j$ 计算有几个数大于二分出来的答案。

详见代码。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,k,a[30002],b[30002];
#define ll long long
ll l,r=1e18,mid,s;
bool check(ll x){
	int s=0;
	for(int i=1;i<=n;i++){
		s+=upper_bound(b+1,b+n+1,x/a[i])-b-1;
	}
	return s>=k;
}
int main(){
	scanf("%d%d",&n,&k);
	for(int i=1;i<=n;i++)scanf("%d",a+i);
	for(int i=1;i<=n;i++)scanf("%d",b+i);
	sort(b+1,b+n+1);
	while(l<=r){
		mid=l+r>>1;
		if(check(mid))r=mid-1;
		else l=mid+1;
	}
	printf("%lld\n",r+1);
}
```

---

### 题解 3：题解：AT_arc037_c [ARC037C] 億マス計算

- 作者：UnforgettableDream（UID 1347770）
- 发布时间：2024-05-25 06:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mbv6evvn

发现第 $x$ 小值一定是按照不降序排列的，那么一定具有单调性，可以二分第 $k$ 小值。

具体地，二分出答案 $mid$，我们算小于等于 $mid$ 的 $a_i \times b_j$ 的个数，考虑一下如何写 `check` 函数。

考虑对 $a,b$ 排序后，每个序列都满足单调性，于是考虑枚举 $a_i$，求 $a_i \times b_j \leq mid$ 其实就是求 $b_j \leq \frac{mid}{a_i}$，我们前面说了存在单调性，所以可以继续二分 $b_j$。

复杂度 $O(n \log^2 n)$。

```cpp
const int N = 30019;
int a[N], b[N];
void solve() {
	int n, k; read(n, k);
	for (int i = 1; i <= n; ++i) read(a[i]);
	for (int i = 1; i <= n; ++i) read(b[i]);
	sort(a + 1, a + 1 + n); sort(b + 1, b + 1 + n);
	auto check = [&](int x) -> bool {
		int cnt = 0;
		for (int i = 1; i <= n; ++i) cnt += upper_bound(b + 1, b + 1 + n, x / a[i]) - b - 1;
		return cnt >= k;
	};
	int l = 1, r = 1e18 + 19;
	while (l < r) {
		int mid = (l + r) >> 1;
		if (check(mid)) r = mid;
		else l = mid+1;
	}
	write(l, '\n');
}
```

---

