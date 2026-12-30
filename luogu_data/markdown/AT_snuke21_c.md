# AT_snuke21_c Supermarket

- 难度：提高+/省选−（difficulty=4）
- 标签：状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_snuke21_c

## 题目描述

[problemUrl]: https://atcoder.jp/contests/snuke21/tasks/snuke21_c

## 输入格式

http://snuke21.contest.atcoder.jp/data/other/snuke21/problem.pdf

## 提示

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_snuke21_c Supermarket

- 作者：xuan_gong_dong（UID 247949）
- 发布时间：2024-08-21 14:37
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/0jkapx98

## 题面
[Supermarket](https://www.luogu.com.cn/problem/AT_snuke21_c)


## 分析

发现就只有 $12$ 个月，且 $n \le 10^4$，直接考虑暴力把全部状态求出来然后求得答案，状态完全可以压缩一下。

转移方程大致为 
$$dp_s=\max{dp_s,dp_t+1}$$

其中 $dp_s$ 为当前状态，$dp_t$ 为未选当前月份的物品的上一个状态。
## Code

```cpp
#include <bits/stdc++.h>
using namespace std;
int main () {
	int N;
	cin >> N;
	int A[10030];
	for (int i = 0; i < N; i ++) {
		A[i] = 0;
		for (int j = 0; j < 12; j ++) {
			char c;
			cin >> c;
			int x = (c == 'o');
			A[i] |= (x << j);
		}
	}
	int dp[1 << 12];
	for (int s = 0; s < (1 << 12); s ++) {
		dp[s] = 0;
		for (int i = 0; i < N; i ++) {
			if (s & A[i]) {
				int t = s ^ (s & A[i]);
				dp[s] = max(dp[s], dp[t] + 1);
			}
		}
	}
	cout << dp[(1 << 12) - 1] << endl;
}
```

---

