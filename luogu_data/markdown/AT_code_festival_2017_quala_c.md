# AT_code_festival_2017_quala_c Palindromic Matrix

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_code_festival_2017_quala_c

## 题目描述

有一个 $H$ 行 $W$ 列的矩阵 $A$。从上到下第 $i$ 行、从左到右第 $j$ 列的元素记作 $a_{ij}$。每个 $a_{ij}$ 都是一个小写英文字母。

すぬけ君想要将 $A$ 的元素任意重新排列，重新构造一个 $H$ 行 $W$ 列的矩阵 $A'$。此时，需要满足以下条件：

- $A'$ 的任意一行以及任意一列都分别是回文串。

请你判断，是否存在满足条件的 $A'$。

## 输入格式

输入以如下格式从标准输入给出。

> $H$ $W$  
> $a_{11}a_{12}\cdots a_{1W}$  
> $a_{21}a_{22}\cdots a_{2W}$  
> $\vdots$  
> $a_{H1}a_{H2}\cdots a_{HW}$

## 输出格式

如果存在满足条件的 $A'$，输出 `Yes`；否则输出 `No`。

## 样例

### 样例输入 #1

```text
3 4
aabb
aabb
aacc
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
2 2
aa
bb
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
5 1
t
w
e
e
t
```

### 样例输出 #3

```text
Yes
```

### 样例输入 #4

```text
2 5
abxba
abyba
```

### 样例输出 #4

```text
No
```

### 样例输入 #5

```text
1 1
z
```

### 样例输出 #5

```text
Yes
```

## 提示

## 注释

回文串是指，倒过来看也与原来相同的字符串。例如，`a`、`aa`、`abba`、`abcba` 都是回文串，而 `ab`、`abab`、`abcda` 不是回文串。

## 约束条件

- $1 \leq H, W \leq 100$
- $a_{ij}$ 是一个小写英文字母。

## 样例解释 1

例如，下面的 $A'$ 满足题意：  
```
abba
acca
abba
```

## 样例解释 2

无论如何重新排列 $A$ 的元素，都无法满足题意。

## 样例解释 3

例如，下面的 $A'$ 满足题意：  
```
tewet
```

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT3556 【Palindromic Matrix】

- 作者：μηδσ（UID 358418）
- 发布时间：2020-12-25 19:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j0a2229l

## Definition

有一个$H$行，$W$列的矩阵$A$，从上述第$i$行，从左数第$j$列的元素为$a_{ij}$

すぬけ君(一个人名，不要在意)想要重新排列$A$的元素是的$H$，$W$列的矩阵$A'$的每一行和每一列都是回文的

请判断是否存在满足条件的$A'$

## Solution

先随便画一个矩阵

$
\begin{matrix}
a_{1\ 1} & a_{1\ 2} & \cdots & a_{1\ W - 1} & a_{1\ W} \\
a_{2\ 1} & a_{2\ 2} & \cdots & a_{2\ W - 1} & a_{2\ W} \\ \\
\vdots & \vdots & \ddots & \vdots & \vdots \\ \\
a_{H-1\ 1} & a_{H-1\ 2} & \cdots & a_{H-1\ W-1} & a_{H-1\ W} \\
a_{H\ 1} & a_{H\ 2} & \cdots & a_{H\ W-1} & a_{H\ W}
\end{matrix}
$

如果他的每一行和每一列都是回文的，那么$a_{1\ 1} = a_{1\ W} = a_{H\ 1} = a_{H\ W}$即每个矩形所框出来的元素的四角的元素是相等的，即每个元素出现的次数均为$4$的倍数

但是这里有几个例外！

#### 情况一

如果这个矩阵的H或W是奇数的。那么中间一列或中间一行的字母可以是2的倍数。

#### 情况二

如果H和W除以二同时余1，那么最中间的那一个点可以出现奇数

所以我们只要判断所有字母出现的个数除以4的于数之和是否大于中间行或列的个数，是否有超过1个字母出现过奇数次

那么就非常简单了，话不多说，看代码

## Code

~~~cpp
#include <cstdio>
#include <iostream>		
#define rep(a, b, c) for(long long a = b;a <= c;a++)
using namespace std;
typedef long long ll;

ll n, m, cn, tp, tptp;
ll box[30];

int main(){
	cin >> n >> m;						//输入矩阵的行列数 
	for(int i = 1;i <= n;i++)
		for(int j = 1;j <= m;j++){
			char x;
			cin >> x; 					//循环输入矩阵中每一个元素 
			box[x - 'a' + 1]++;			//并且把该元素出现的次数++ 
		}
	if(n % 2 == 1)						//如果这个矩阵一共有奇数行，那么就有m个值需要特殊处理 
		cn += m;
	if(m % 2 == 1)						//如果这个矩阵一共有偶数行，那么就有n个值需要特殊处理 
		cn += n;
	if(n % 2 == 1 && m % 2 == 1)		//如果这个矩阵事奇数行且奇数列，那么特殊处理的值需要--
		cn -= 1; 
	for(int i = 1;i <= 26;i++){			//判断有多少个需要特殊处理 
		tp += (box[i] % 4);
		tptp += (box[i] % 2);			//判断有多少个出现了奇数次的字幕 
	} 
	if(tptp > 1){						//如果奇数次出现了不止一次，那么肯定无法构成矩阵 
		cout << "No";
		return 0;
	} 
	if(tp <= cn)						//如果需要特殊处理的字符比可以特殊处理的字符还要多，那么不可能构成‘回文矩阵’ 
		cout << "Yes";
	else
		cout << "No";
	return 0;
}
~~~

---

