# AT_code_formula_2014_qualB_c 仲良し文字列

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：65536 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_code_formula_2014_qualB_c

## 题目描述

给定字符串 $A$，如果可以通过恰好 $3$ 次交换操作将其变换为字符串 $B$，则称这两个字符串 $A$ 和 $B$ 是“仲良し字符串”。

交换操作指的是将字符串中任意两个不同位置的字符进行互换。例如，对于字符串 `abc`，可以交换 `a` 和 `c`，得到 `cba`。

对于像 `aa` 这样的字符串，允许交换第 $1$ 个 `a` 和第 $2$ 个 `a`，但不能指定同一个位置的字符进行交换。

给定字符串 $A$ 和 $B$，请判断它们是否为“仲良し字符串”。

## 输入格式

输入通过标准输入给出，格式如下：

> $A$ $B$

- 第 $1$ 行给出字符串 $A$，满足 $2 \leq |A| \leq 1000$。
- 第 $2$ 行给出字符串 $B$，满足 $|B| = |A|$。
- 保证 $A$ 和 $B$ 均由小写英文字母组成。

## 输出格式

如果给定的两个字符串是“仲良し字符串”，输出 `YES`，否则输出 `NO`。输出末尾需换行。

## 样例

### 样例输入 #1

```text
abcdef
fedcba
```

### 样例输出 #1

```text
YES
```

### 样例输入 #2

```text
abababab
babababa
```

### 样例输出 #2

```text
NO
```

### 样例输入 #3

```text
nt
nt
```

### 样例输出 #3

```text
NO
```

### 样例输入 #4

```text
pqqq
pqqq
```

### 样例输出 #4

```text
YES
```

### 样例输入 #5

```text
abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvxyzw
abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz
```

### 样例输出 #5

```text
YES
```

### 样例输入 #6

```text
abcdef
ghijkl
```

### 样例输出 #6

```text
NO
```

## 提示

### 样例解释 1

首先，将字符串 $A$ 的 `abcdef` 中的 `a` 和 `f` 交换，得到 `fbcdea`。接着交换 `b` 和 `e`，得到 `fecdba`。最后交换 `c` 和 `d`，得到 `fedcba`，与字符串 $B$ 相同。因此，这两个字符串是“仲良し字符串”，输出 `YES`。

### 样例解释 2

即使使用的字符种类相同，也存在无法通过 $3$ 次交换变为相同字符串的情况。

### 样例解释 3

只有一种交换方式，连续交换 $3$ 次后会变成 `tn`。因此，虽然两个字符串相同，但不是“仲良し字符串”。

### 样例解释 4

首先交换第 $1$ 个和第 $2$ 个字符，得到 `qpqq`。接着交换第 $3$ 个和第 $4$ 个字符，得到 `qpqq`。此时虽然交换的是相同的字符，但位置不同，所以没有问题。最后交换第 $1$ 个和第 $2$ 个字符，得到 `pqqq`。

### 样例解释 5

请注意，可能会给出较长的字符串。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 AT995 【仲良し文字列】

- 作者：RioBlu（UID 58543）
- 发布时间：2019-07-19 22:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7lm283k0

翻译：
```
有两个字符串A,B

请对A字符串进行3次交换操作

1次交换操作是指：

* 选定2个下标i,j保证i≠j且0≤i,j<|A|（i,j小于A的长度）

* swap(A[i],A[j])（A[i]与A[j]交换）

请问在交换操作后，如果A可以变成B，那么输出YES

否则输出NO

其中|A|=|B|,|A|<=1000
```
___
其实，本题可以进行优化：如果$|A|>6$时

我们可以统计$A$与$B$不同的内容，放入$C,D$（参考代码）

如果不同串$C,D$的长度大于$6$，那么肯定怎么样都交换不出来

如果不同串$C,D$的长度小于$6$，那么直到$C,D$的长度等于$6$时一直在$C,D$末尾放$A$

> 那为什么要放A呢？

> 其实举个例子就知道了：$abcdef$ 和 $bacdef$

> $C="ab",D="ba"$

> 这样无法完成，C无法交换成D，但原数据是可以的，所以要不断加A
___
```
#include<bits/stdc++.h>
using namespace std;
string a,b,c,d,k;
int main()
{
	cin>>a>>b;
	if(a.size()>6)
	{
		for(int s=0;s<a.size();s++)
		{
			if(a[s]!=b[s])
			{
				c+=a[s];
				d+=b[s];
			}
		}
		if(c.size()>6)
		{
			puts("NO");
			return 0;
		}
		while(c.size()<6)
		{
			c+="A";
			d+="A";
		}
	}
	else
	c=a,d=b;
	for(int a1=0;a1<c.size();a1++)
	{
		for(int a2=0;a2<c.size();a2++)
		{
			for(int a3=0;a3<c.size();a3++)
			{
				for(int a4=0;a4<c.size();a4++)
				{
					for(int a5=0;a5<c.size();a5++)
					{
						for(int a6=0;a6<c.size();a6++)
						{
							if(a1==a2||a3==a4||a5==a6)continue;
							k=c;
							swap(k[a1],k[a2]);
							swap(k[a3],k[a4]);
							swap(k[a5],k[a6]);
							if(k==d)
							{
								puts("YES");
								return 0;
							}
						}
					}
				}
			}
		}
	}
	puts("NO");
	return 0; 
}
```

---

