# AT_npcapc_2024_b Some Sum of Subset

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 贪心, 排列组合
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_npcapc_2024_b

## 题目描述

给定一个长度为 $N$ 的正整数序列 $A=(A_1,A_2,\dots,A_N)$。对于 $k=0,1,\dots,N$，请解答如下问题：

> 对于 $ \lbrace 1,2,\dots,N\rbrace $ 的子集 $S$，满足下述条件的子集的个数除以 $998244353$ 的余数是多少？
> 
> - 存在 $S$ 的子集 $T$，满足 $|T|=|S|-k$ 且 $ \sum_{i \in T}A_{i}\ge M $。

## 输入格式

输入按以下格式从标准输入中给出。

> $N\ M\ A_1\ A_2\ \dots\ A_N$

## 输出格式

请输出 $N+1$ 行。在第 $i$ 行（$1\le i\le N+1$），输出 $k=i-1$ 时的答案。

## 样例

### 样例输入 #1

```text
4 7
3 1 5 2
```

### 样例输出 #1

```text
6
4
1
0
0
```

### 样例输入 #2

```text
1 5
7
```

### 样例输出 #2

```text
1
0
```

### 样例输入 #3

```text
9 18
1 9 5 6 2 7 1 4 8
```

### 样例输出 #3

```text
346
309
230
126
46
10
1
0
0
0
```

## 提示

### 样例解释 1

以 $k=1$ 为例进行说明。

- 对于 $S=\lbrace 1,3,4\rbrace$，取 $T=\lbrace 3,4\rbrace$ 时，满足 $|T|=|S|-1$ 且 $ \sum_{i\in T} A_i \ge 7$，因此满足条件。
 
除此之外，还有 $S=\lbrace 1,2,3\rbrace,\lbrace 2,3,4\rbrace,\lbrace 1,2,3,4\rbrace$ 共 $3$ 个满足条件的子集。所以，$k=1$ 时答案为 $4$。

### 数据范围

- $1 \le N \le 3000$
- $1 \le M \le 3000$
- $1 \le A_i \le 3000$

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_npcapc_2024_b Some Sum of Subset

- 作者：Fjionzy（UID 708963）
- 发布时间：2026-02-26 16:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jwambw62

## [Some Sum of Subset](https://www.luogu.com.cn/problem/AT_npcapc_2024_b)
摸鱼摸鱼摸鱼，然后翻旧题。
### Problem.
题意就是给你一些数和 $m$。  
再给你一个集合 $S$ 对于自然数 $k$ “合法”的定义：当且仅当 $S$ 存在子集 $T$ 满足 $|T|=|S|-k$ 且这个子集 $T$ 元素和大于 $m$。  
求对于每一个 $k(0\le k \le n)$，给定的这些数能够构成的“合法”集合数量。

### Solution.
显然的，如果我们现在有一个集合 $S$，判断它是否“合法”的方式：将它从大到小排序，选择前 $|S|-k$ 个数，判断是否大于 $m$。
:::info[Tips]
这里有个地方让我在思路上卡壳，这里分享一下。因为题目要求的是对于每一个 $k$，所以我就自然而然的针对每一个 $k$ 去想，导致跳到了一个思维误区。
:::
那么不妨从 $T$ 的选择入手，先直接对原数组 $a$ 从大到小进行排序，然后依次遍历，当前遍历到 $i$，表示 $a_i$ 必选。

对于 $i$ 前面的数，我们需要知道从第一个到第 $i$ 个的 $T$ 集合的数量，但是大于 $m$ 的限制很不好办，所以正难则反，我们可以对原数组做一个 01 背包，算出和小于 $m$ 的集合数量，再用当前的总方案数减掉就行了。

对于 $i$ 后面的数，我们自由选择，这部分组合数即可。

### Code.
:::info[Code.]
```
#include<bits/stdc++.h>
using namespace std;
const long long mod=998244353,N=3005;
long long n,m;
long long a[N],f[N],C[N][N],pw[N];
long long ans[N];
bool fzy(long long x,long long y){return x>y;} 
int main(){
	C[0][0]=1,pw[0]=1,f[0]=1;
	for(int i=1;i<=3001;i++){
		C[i][0]=1;
		for(int j=1;j<=3001;j++)
			C[i][j]=(C[i-1][j]+C[i-1][j-1])%mod;
		pw[i]=(pw[i-1]*2)%mod;
	}
	cin>>n>>m,m--;
	for(int i=1;i<=n;i++) cin>>a[i];
	sort(a+1,a+1+n,fzy);
	for(int i=1;i<=n;i++){
		for(int j=m;j>=a[i];j--)
			f[j]=(f[j]+f[j-a[i]])%mod,pw[i-1]=(pw[i-1]-f[j-a[i]]+mod)%mod;
		for(int j=0;j<=n-i;j++) ans[j]=(ans[j]+pw[i-1]*C[n-i][j])%mod;
	}
	for(int i=0;i<=n;i++)
		cout<<ans[i]<<" ";
	return 0;
} 
```
:::

### 后话：
这道题我的评级建议是蓝，思维难度是有的，而且我感觉不低。

最后感谢管理员审核！新年快乐。

也感谢读者的阅读。

---

