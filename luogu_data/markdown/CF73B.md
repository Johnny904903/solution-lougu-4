# CF73B Need For Brake

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF73B

## 题目描述

Vasya 正在玩《Need For Brake》。他玩这个游戏是因为生日收到了一个新的方向盘！现在他确信自己能在最喜欢的赛车游戏锦标赛中获得第一名！

这场锦标赛共有 $n$ 位赛车手参与，比赛由若干场比赛组成。每场比赛后，赛车手按照名次从第一名排到第 $n$ 名（没有并列名次），前 $m$ 名有奖励。获得奖励名次的第 $i$ 名赛车手可以获得 $b_{i}$ 分，该分数会累计到他之前所得的总分中。已知每位赛车手当前的总分为 $a_{i}$。最终总排名将按照分数从高到低排序。如果分数相同，则按昵称的字典序（升序）排序。

现在，锦标赛只剩下最后一场比赛了。Vasya 想知道，在最终结果中，他最高可能获得的名次以及最低可能获得的名次分别是多少。

## 输入格式

第一行包含一个整数 $n$（$1 \leq n \leq 10^{5}$）——赛车手数量。接下来的 $n$ 行，每行包含赛车手的昵称 $s_{i}$（非空字符串，由不超过 $20$ 个小写拉丁字母组成）和该赛车手的积分 $a_{i}$（$0 \leq a_{i} \leq 10^6$）。赛车手以任意顺序给出。

下一行包含一个整数 $m$（$0 \leq m \leq n$）。接下来一行包含 $m$ 个非负整数 $b_{i}$，第 $i$ 个数对应第 $i$ 个获奖名次的分数（$0 \leq b_{i} \leq 10^6$）。

最后一行为 Vasya 的赛车手昵称。

## 输出格式

输出两个整数，分别表示 Vasya 最终可能获得的最高名次和最低名次。

## 样例

### 样例输入 #1

```text
3
teama 10
teamb 20
teamc 40
2
10 20
teama
```

### 样例输出 #1

```text
2 3
```

### 样例输入 #2

```text
2
teama 10
teamb 10
2
10 10
teamb
```

### 样例输出 #2

```text
2 2
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：CF73B题解

- 作者：Neo1031（UID 1350567）
- 发布时间：2026-10-09 14:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/82qytvw0

## 题目大意

$n$ 个车手，已知每个人有 $a_i$ 分，其中 $m$ 个车手有额外的 $b_i$ 分，已知 Vasya 的昵称，保证昵称在车手中出现过，求 Vasya 的最低和最高排名。

## 思路

显然这就是一道猜结论的贪心。

1. 最高排名

显然，最高额外分肯定给 Vasya，剩余的额外分优先给 Vasya 加上额外分之后任然大于 Vasya 的人，然后用双指针的方法尽量把额外分加给加上额外分后任然小于 Vasya 的人。

2. 最低排名

显然，Vasya 尽量不加分，只有在 $n$ 和 $m$ 相等的时候才会给 Vasya 加分。然后尽量把分加给小于 Vasya 并且加分后分数大于 Vasya 的人。

## Code

有点长……

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1e5 + 5;
int n, m;
int b[N];
string name;
struct group {
	string name;
	int a, id;
} a[N], mx[N], mn[N];
bool cmp(int x, int y) {
	return x > y;
}
bool cmp1(group x, group y) {
	if (x.a == y.a) {
		return x.name < y.name;
	}
	return x.a > y.a;
}
void solve() {
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> a[i].name >> a[i].a;
		a[i].id = i;
	}
	cin >> m;
	for (int i = 1; i <= m; i++) {
		cin >> b[i];
	}
	cin >> name;
	sort(b + 1, b + m + 1, cmp);
	int id;
	for (int i = 1; i <= n; i++) {
		if (a[i].name == name) { // 找 Vansya 的下标
			id = i;
			break;
		}
	}
	sort(a + 1, a + n + 1, cmp1);
	for (int i = 1; i <= n; i++) {
		mx[i] = a[i];
		if (a[i].id == id) { // 给 Vansya 加最多的附加分
			mx[i].a += b[1];
		}
	}
	sort(mx + 1, mx + n + 1, cmp1);
	int idx = 0;
	int j = 2;
	for (int i = 1; i <= n && j <= m; i++) { // 按贪心策略给其他人加分
		if (mx[i].id == id) {
			idx = i;
			break;
		} else {
			mx[i].a += b[j++];
		}
	}
	int k = idx + 1;
	for (int i = n; i > idx && j <= m; i--) {
		for (; j <= m; j++) {
			if (mx[i].a + b[j] > mx[idx].a) {
				mx[k++].a += b[j];
			} else if (mx[i].a + b[j] == mx[idx].a) {
				if (mx[i].name < mx[idx].name) {
					mx[k++].a += b[j];
				} else {
					mx[i].a += b[j];
					j++;
					break;
				}
			} else {
				mx[i].a += b[j];
				j++;
				break;
			}
		}
	}
	sort(mx + 1, mx + n + 1, cmp1);
	for (int i = 1; i <= n; i++) {
		if (mx[i].name == name) {
			cout << i << ' ';
			break;
		}
	}
	for (int i = 1; i <= n; i++) {
		mn[i] = a[i];
		if (mn[i].id == id) {
			if (n == m) {
				mn[i].a += b[m];
			}
		}
	}
	sort(mn + 1, mn + n + 1, cmp1);
	j = 1;
	idx = 0;
	for (int i = n; i >= 1 && ((n == m && j < m) || j <= m); i--) { // 找 Vasya 的下标
		if (mn[i].id == id) {
			idx = i;
			break;
		}
	}
	for (int i = n; i > idx && ((n == m && j < m) || j <= m); i--) { // 按贪心策略加分
		for (; i > idx; i--) {
			if (mn[i].a + b[j] == mn[idx].a) {
				if (mn[i].name < mn[idx].name) {
					mn[i].a += b[j];
					j++;
					break;
				}
			} else if (mn[i].a + b[j] > mn[idx].a) {
				mn[i].a += b[j];
				j++;
				break;
			}
		}
	}
	sort(mn + 1, mn + n + 1, cmp1);
	for (int i = 1; i <= n; i++) {
		if (mn[i].name == name) {
			cout << i;
			break;
		}
	}
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	solve();
	return 0;
}
```

---

