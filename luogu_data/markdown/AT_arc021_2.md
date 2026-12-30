# AT_arc021_2 [ARC021B] Your Numbers are XORed...

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc021_2

## 题目描述

有两个序列 $a$ 和 $b$。

已知序列 $b$ 的构造方法：
- 对于 $1 \le i < L$ 的情况，$b_i = a_i \operatorname{xor} a_{i + 1}$，其中 $\operatorname{xor}$ 表示异或；
- $b_L = a_L \operatorname{xor} a_1$。

给定序列 $b$ 的长度 $L$ ，以及序列 $b$，求序列 $a$，如果没有一个满足的序列 $a$，请输出`-1`。

如果你不知道什么是异或，请点[这个链接](https://baike.baidu.com/item/%E5%BC%82%E6%88%96/10993677)。

## 输入格式

第一行一个整数 $L$。

第二行到第 $L + 1$ 行，每行一个整数，代表 $b_i$。

## 输出格式

输出符合要求的 $a$ 数列，一行一个数，如果没有，输出`-1`。

## 样例

### 样例输入 #1

```text
2
1
1
```

### 样例输出 #1

```text
0
1
```

### 样例输入 #2

```text
3
1
4
1
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
3
1
2
3
```

### 样例输出 #3

```text
0
1
3
```

## 提示

对于 $100\%$ 的数据：
- $2 \le L \le 10^5$；
- $0 \le b_i < 2^{31}$。

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：AT871

- 作者：Struggle_ong（UID 649435）
- 发布时间：2022-10-17 17:59
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/dsgcl119

[题目传送门](https://www.luogu.com.cn/problem/AT871)

### 题目大意：
有 $ a $,$ b $ 两个序列，已知序列 $b$ 的构造方法：
- 对于 $1 \le i < L$ 的情况，$b_i = a_i \operatorname{xor} a_{i + 1}$，其中 $\operatorname{xor}$ 表示异或；
- $b_L = a_L \operatorname{xor} a_1$。

现给定 $ L $ 及序列 $ b $,求序列 $ a $。

### 关键式子：

$a_{ i+1 } = b_i \operatorname{xor} a_i$

### 证明：

因为 $b_i = a_i \operatorname{xor} a_{i + 1}$。

所以 $b_i \operatorname{xor} a_i = a_i \operatorname{xor} a_{i + 1} \operatorname{xor} a_i $（等式的基本性质）。

所以 $ b_i \operatorname{xor} a_i = a_{ i+1 } $（$ n \operatorname{xor} n = 0 $）。

即 $a_{ i+1 } = b_i \operatorname{xor} a_i$。

#### 根据以上证明，可得以下代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int a[100010],b[100010];
int main()
{
	int l;cin>>l;
	for(int i=1;i<=l;i++)cin>>b[i];
	for(int i=1;i<l;i++)a[i+1]=b[i] xor a[i];//xor 异或，由证明可得，a[i+1]=b[i] xor a[i]
	if((a[l] xor a[1])!=b[l])					
	{cout<<-1<<endl;return 0;}//记得换行
	for(int i=1;i<=l;i++)cout<<a[i]<<endl;
	return 0;
}
```

---

### 题解 2：AT871 Your Numbers are XORed...题解

- 作者：Defoliation（UID 638336）
- 发布时间：2022-08-23 17:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hvak9nld

## 思路
题目所给的构造方法：


- 对于 $1$ $\leq$ $i$ $<$ $L$ 的情况，$b_i$ $=$ $a_i$ $xor$ $a_{i+1}$。

- $b_L$ $=$ $a_L$ $xor$ $a_1$。

不难想到应根据第一个条件进行构造，根据第二个条件判断构造序列是否合法后输出。






## Solution


观察构造方式一，发现同时存在 $a_i$ 和 $a_{i+1}$，则考虑通过递归的方式进行构造。

将 $b_i$ $=$ $a_i$ $xor$ $a_{i+1}$ 化为 $a_{i+1}$ $=$ $b_i$ $xor$ $a_i$。

#### 证明

 $a$ $xor$ $b$ $xor$ $b$ $=$ $a$。
 
 
原式 


$\Rightarrow$ $b_i$ $=$ $a_i$ $xor$ $a_{i+1}$ 

$\Rightarrow$ $b_i$ $xor$ $a_i$ $=$ $a_{i+1}$ $xor$ $a_i$ $xor$ $a_i$ 


$\Rightarrow$ $b_i$ $xor$ $a_i$ $=$ $a_{i+1}$ 

$QED.$

## 一些小细节

- 如果构造的序列不合法返回 $-1$ 时也要换行。

	~~机房大佬说站外题输出要换行是常识欸(~~
    
- 题意翻译的输出格式部分描述是有误的，输出的 $a$ 序列不仅应该符合要求，而且要保证字典序最小（在原文中有说明），因此 $a_1$ 的值只能赋成 $0$ 。

## $Code:$ 

```cpp

#include<bits/stdc++.h>
using namespace std;
const int maxn=1e5+5;
int l,a[100001],b[100001];
int main(){
    cin>>l;
    for(int i=1;i<=l;++i) 
        cin>>b[i];
    a[1]=0;
    for(int i=2;i<=l;++i) //构造序列
        a[i]=(b[i-1]^a[i-1]);
    if((a[l]^a[1])!=b[l]){ //判断合法
        cout<<-1<<endl;
        return 0;
    }
    for(int i=1;i<=l;++i) 
        cout<<a[i]<<endl;
}
```

---

### 题解 3：题解【AT871 Your Numbers are XORed...】

- 作者：Nygglatho（UID 322620）
- 发布时间：2021-10-05 20:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zjeynb16

由于 $b_i = a_i \operatorname{xor} a_{i + 1}$，那么 $b_{i - 1} = a_{i - 1} \operatorname{xor} a_i$。

那么可以得出这样一个结论：$a_i = b_{i - 1} \operatorname{xor} a_{i - 1}$。

原因也是很简单的。

$$
\begin{aligned}
b_{i - 1} &= a_i \operatorname{xor} a_{i - 1} \\
b_{i - 1} \operatorname{xor} a_{i - 1} &= a_i \operatorname{xor} a_{i - 1} \operatorname{xor} a_{i - 1}
\end{aligned}
$$

通过归零律（$a \operatorname{xor} a = 0$）得出：

$$
\begin{aligned}
b_{i - 1} \operatorname{xor} a_{i - 1} &= a_i \operatorname{xor} 0
\end{aligned}
$$

通过恒等律（$a \operatorname{xor} 0 = a$）得出：
$$
\begin{aligned}
b_{i - 1} \operatorname{xor} a_{i - 1} &= a_i \\
a_i &= b_{i - 1} \operatorname{xor} a_{i - 1}
\end{aligned}
$$

所以结论正确，而 $a_1$ 为 $0$ 即可，最后再判断一下，是否是无解，无解输出`-1`。

Code：
```cpp
#include <iostream>
#include <cstdio>
using namespace std;
int a[100001], b[100001];
int main() {
    int l;
    cin >> l;
    for (int i = 1; i <= l; ++i) cin >> b[i];
    a[1] = 0;
    for (int i = 2; i <= l; ++i) a[i] = (b[i - 1] ^ a[i - 1]);
    for (int i = 1; i < l; ++i)
        if ((a[i] ^ a[i + 1]) != b[i])
            return puts("-1"), 0;
    if ((a[l] ^ a[1]) != b[l]) return puts("-1"), 0;
    for (int i = 1; i <= l; ++i) cout << a[i] << endl;
}
```

---

