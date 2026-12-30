# AT_kupc2019_g ABCのG問題

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_kupc2019_g

## 题目描述

有 $N$ 个网格。第 $i$ 个网格的大小为 $H_i$ 行 $W_i$ 列。请为每个网格的每个格子填写 `A`、`B`、`C` 中的一个字母，使其满足以下条件：

- （相邻的两个格子中，一个写有 `A`，另一个写有 `B` 的格子对的数量）$=$  
  （相邻的两个格子中，一个写有 `B`，另一个写有 `C` 的格子对的数量）$=$  
  （相邻的两个格子中，一个写有 `C`，另一个写有 `A` 的格子对的数量）。
- 每一行、每一列都至少包含一个 `A`、一个 `B` 和一个 `C`。

这里，相邻的两个格子指的是在网格上共享顶点或边的两个格子。

此外，在本题的约束范围内，可以证明一定存在满足条件的填写方法。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $H_1$ $W_1$ $H_2$ $W_2$ $\cdots$ $H_N$ $W_N$

## 输出格式

对于每个 $i\ (1 \leq i \leq N)$，输出一个满足条件的 $H_i$ 行 $W_i$ 列的网格。令 $S^i_{yx}\ (1 \leq y \leq H_i,\ 1 \leq x \leq W_i)$ 表示第 $i$ 个网格第 $y$ 行第 $x$ 列填写的字符（`A`、`B` 或 `C`）。

> $S^1_{11}S^1_{12}\ldots S^1_{1W_1}$  
> $S^1_{21}S^1_{22}\ldots S^1_{2W_1}$  
> $\vdots$  
> $S^1_{H_1 1}S^1_{H_1 2}\ldots S^1_{H_1 W_1}$  
> $\vdots$  
> $S^N_{11}S^N_{12}\ldots S^N_{1W_N}$  
> $S^N_{21}S^N_{22}\ldots S^N_{2W_N}$  
> $\vdots$  
> $S^N_{H_N 1}S^N_{H_N 2}\ldots S^N_{H_N W_N}$

## 样例

### 样例输入 #1

```text
1
4 4
```

### 样例输出 #1

```text
ABCC
CACB
BCAA
CABA
```

### 样例输入 #2

```text
2
4 5
5 4
```

### 样例输出 #2

```text
CACCB
CBBAA
ACABC
BACBB
BCBA
CAAB
AACB
ABCC
BBCA
```

## 提示

### 约束

- $1 \leq N \leq 1,000$
- $4 \leq H_i \leq 1,000$
- $4 \leq W_i \leq 1,000$
- $\sum_{i=1}^{N} H_i \times W_i \leq 10^6$
- 所有输入均为整数。

### 样例解释 1

下图展示了输出样例 1，其中 `A` 和 `B`、`B` 和 `C`、`C` 和 `A` 相邻的格子对分别用红线、绿线、蓝线表示。红线、绿线、蓝线的数量均为 $10$，且每一行、每一列都至少包含一个 `A`、一个 `B` 和一个 `C`，因此该输出满足条件。  
![](https://img.atcoder.jp/kupc2019/04881331f9780f597e487766fa7368b3.png)  
输出样例 1 的相邻格子示意图

### 样例解释 2

输出的 $4$ 行 $5$ 列网格和 $5$ 行 $4$ 列网格均满足条件。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_kupc2019_g ABCのG問題

- 作者：y_kx_b（UID 592895）
- 发布时间：2026-07-13 14:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o92bm83j

题解区写的啥（恼）。

首先我们注意到如下的 $4\times4$ 网格满足条件。

```
ABCA
BCAB
CABC
ABCA
```
然后我们发现，如果一行内相邻的三种对数量相同，那么将这一行复制一份变成挨在一起的两行，这两行内的三种对数量仍然相同。证明很显然（拿个 `ABCAAA` 手推一下就懂了）。同理对于列也成立。

比如行 `ABCA`，我们可以重复若干行 `ABCA`，仍合法。那么上面的 $4\times4$ 合法网格就可以变成 $n\times4$ 合法网格：

```
ABCA
BCAB
CABC
ABCA
ABCA
ABCA
...
```
然后我们可以重复列 `ABCAAA` 若干次，得到 $n\times m$ 合法网格：

```
ABCAAAA
BCABBBB
CABCCCC
ABCAAAA
ABCAAAA
ABCAAAA
```

做完了。

:::info[代码也很显然。]
```cpp
int line[N];
int main() {
    int n = read(), m = read();
    line[2] = 1, line[3] = 2; // ABCAAAAAAA
    rep(i, 1, n) {
        int x = 0;
        if(i <= 3) x = i - 1;
        rep(j, 1, m) putchar('A' + (x + line[j]) % 3);
        puts("");
    }
}
```
:::

---

### 题解 2：ABCのG問題题解

- 作者：Acheron_RBM（UID 700091）
- 发布时间：2023-09-22 11:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g1dh8sjg

这题的难度不怎么好说，不过我认为还是挺简单的。

我们可以把答案看成由多个子图构成的图，这样我们只需要手打一个小子图，从中推出完整的答案。

- 把小于子图范围的地方填上子图的字母

- 如果这个点的横坐标或纵坐标小于子图范围就填上 $T_{i,0}$ 或 $T_{0,j}$

详见注释

```cpp
int main()
{
	int t;
	cin>>t;
	while(t--)
	{
		int h,w;
		cin>>h>>w;
		for(int i=0;i<h;i++)
		{
			for(int j=0;j<w;j++)
			{
				putchar(i<4&&j<4?T[i][j]:i<4?T[i][0]:j<4?T[0][j]:'A');//都不满足就填A 
			}
			cout<<"\n"; 
		}
	}
}
```

---

