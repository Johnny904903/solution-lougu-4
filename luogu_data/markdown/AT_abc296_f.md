# AT_abc296_f [ABC296F] Simultaneous Swap

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc296_f

## 题目描述

给定长度为 $N$ 的数列 $A=(A_1,A_2,\ldots,A_N)$，$B=(B_1,B_2,\ldots,B_N)$。

高桥君可以任意次（也可以一次都不做）重复以下操作：

> 选择 $1$ 到 $N$ 之间任意互不相同的 $3$ 个整数 $i,j,k$。  
> 将 $A$ 的第 $i$ 个元素与第 $j$ 个元素交换，同时将 $B$ 的第 $i$ 个元素与第 $k$ 个元素交换。

如果高桥君能够通过若干次操作使 $A$ 和 $B$ 完全相同（即对于任意 $1\leq i\leq N$，都有 $A_i=B_i$），请输出 `Yes`，否则输出 `No`。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $A_1$ $A_2$ $\ldots$ $A_N$ $B_1$ $B_2$ $\ldots$ $B_N$

## 输出格式

如果高桥君能够通过若干次操作使 $A$ 和 $B$ 完全相同，则输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
3
1 2 1
1 1 2
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
3
1 2 2
1 1 2
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
5
1 2 3 2 1
3 2 2 1 1
```

### 样例输出 #3

```text
Yes
```

### 样例输入 #4

```text
8
1 2 3 4 5 6 7 8
7 8 5 6 4 3 1 2
```

### 样例输出 #4

```text
No
```

## 提示

### 限制条件

- $3\leq N\leq 2\times 10^5$
- $1\leq A_i,B_i\leq N$
- 输入均为整数

### 样例解释 1

通过一次操作，选择 $(i,j,k)=(1,2,3)$，可以将 $A_1$ 和 $A_2$ 交换，同时将 $B_1$ 和 $B_3$ 交换，此时 $A,B$ 都变为 $(2,1,1)$，因此输出 `Yes`。

### 样例解释 2

无论如何操作，都无法使 $A$ 和 $B$ 完全一致，因此输出 `No`。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：ABC296F-Simultaneous Swap-逆序对,归纳法

- 作者：氧少Kevin（UID 36285）
- 发布时间：2023-04-11 19:49
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/dxrlc0xn

# ABC296F - Simultaneous Swap
- https://atcoder.jp/contests/abc296/tasks/abc296_f
- 逆序对、归纳法

## 题意
分别给出两个长度均为 $n(n\leq 2\cdot 10^5)$ 的序列 $a_i$ 和 $b_i$，可以进行如下操作：
- 选择三个互不相同的数字 $i,j,k$，交换 $a_i$ 和 $a_j$ 的值，交换 $b_i$ 和 $b_k$ 的值。

问：是否可以通过有限次数的操作，使得 $\forall i \in [1,n]$ 有 $a_i=b_i$。

## 思路
首先，若对 $a_i$ 和 $b_i$ 排序后，$a_i$ 和 $b_i$ 仍不相同，则一定不行。

注意到有：
$$a_i = \quad \overgroup{A\ B\ C}$$
$$b_i = \quad \overgroup{A\ B}\ C$$

$$\downarrow$$

$$a_i = \quad \overgroup{C\ B\ A}$$
$$b_i = \quad B \overgroup{A\ C}$$

$$\downarrow$$

$$a_i = \quad A\ B\ C$$
$$b_i = \quad B\ C\ A$$

对于某个 $(i,j,k)(i<j<k)$，能够通过两次操作，做到 $(a_i,a_j,a_k)$ 不变，而 $(b_i,b_j,b_k)$ 轮换，即：$(b_i,b_j,b_k)\rightarrow (b_j,b_k,b_i)$。

### 如果序列中无重复元素

如果序列中无重复元素，不难发现，对于元素两两不同的三元组 $(b_i,b_j,b_k)$，$(b_i,b_j,b_k)\rightarrow (b_j,b_k,b_i)$ 的过程会让三元组 $(b_i,b_j,b_k)$ 的逆序对数量 $+2$ 或者 $-2$，逆序对数量的奇偶性不变。

所以，在序列中无重复元素的情况下，如果 $a_i$ 和 $b_i$ 的逆序对数量奇偶性相同，则可以通过有限次数的操作让两个序列相同。

### 如果序列中有重复元素

如果序列中有重复元素，不难发现，对于其中有恰好两个元素相同的三元组 $(b_i,b_j,b_k)$，$(b_i,b_j,b_k)\rightarrow (b_j,b_k,b_i)$ 的过程会让三元组 $(b_i,b_j,b_k)$ 的逆序对数量 $+1$ 或者 $-1$。

所以，在序列中有重复元素的情况下，一定可以通过有限次数的操作让两个序列相同。

---

### 题解 2：[ABC296F] Simultaneous Swap

- 作者：__Aaaaaaaa（UID 338880）
- 发布时间：2023-04-06 17:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0dppyh2o

题面翻译：给定两个长度为 $n$ 的序列 $a$ 和 $b$  
操作可以视为一个三元组 $(i,j,k)$ (其中 $i \neq j , j \neq k , i \neq k$) ,表示将 $a$ 序列的第 $i$ 个数和第 $k$ 个数交换位置，并且将 $b$ 序列的第 $j$ 个数和 第 $k$ 个数交换位置。  
判定两个序列能否通过若干次交换后相等。

如果 $a$ 和 $b$ 的元素集是不一样的，即存在一个数 $x$ 使得 $a$ 中 $x$ 的数量与 $b$ 中 $x$ 的数量不相等，则无论如何操作都不能使得 $a$ 和 $b$ 相等。


以下考虑 $a$ 和 $b$ 的元素集相等的情况。  
不难发现一个结论，以 $a$ 序列为“参照物”，那么对于每次操作，可以视为 $a$  不变，$b$ 交换了两次序列中元素的位置。

如果序列中含重复元素，那么可以很轻易的做到每次操作只交换一次元素位置（另一次交换相同元素的位置），那么肯定可以通过操作使得两个序列相等。  
否则，每次必须交换两个位置的元素，逆序对的增减一定是 $2$，那么以 $a$ 为字典序算出 $b$ 的逆序对，最后判定这个逆序对的奇偶即可。
### Don't talk much:
```cpp
#include <iostream>
#include <cstdio>
using namespace std;
typedef long long ll;
const int N=2e5+10;
int n,a[N],b[N],c1[N],c2[N],pos[N];
int tr[N];
void insert(int x,int d){
	for(int i=x;i<=n;i+=i&-i)
		tr[i]+=d;
}
int query(int x){
	int res=0;
	for(int i=x;i;i^=i&-i)
		res+=tr[i];
	return res;
}
bool flag;
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++)
		scanf("%d",a+i);
	for(int i=1;i<=n;i++)
		scanf("%d",b+i);
	for(int i=1;i<=n;i++)
		c1[a[i]]++;
	for(int i=1;i<=n;i++)
		c2[b[i]]++;
	for(int i=1;i<=n;i++)
		if(c1[i]!=c2[i]){//元素集不同，一定不可能
			puts("No");
			return 0;
		}
		else if(c1[i]>1)//一定可能的情况
			flag=true;
	if(flag){
		puts("Yes");
		return 0;
	}
	for(int i=1;i<=n;i++)
		pos[a[i]]=i;
	for(int i=1;i<=n;i++)//以a为字典序重排b
		b[i]=pos[b[i]];
	ll res=0;
	for(int i=1;i<=n;i++){//求出b的逆序对数量
		res+=query(n)-query(b[i]);
		insert(b[i],1);
	}
	if(res&1)
		puts("No");
	else
		puts("Yes");
	return 0;
}
```

---

### 题解 3：ABC296F 题解

- 作者：Register_int（UID 406941）
- 发布时间：2023-04-04 16:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zlblz3ku

首先判掉数字不同的情况。

接下来考虑分别对这两个数列排序。如果 $A$ 或 $B$ 中有任意重复元素，那么都可以通过反复横跳这两个元素来完成排序。否则，我们需要两者排序次数的奇偶性相同，直接计算逆序对即可。

# AC 代码

```cpp
#include <bits/stdc++.h>
 
using namespace std;
 
typedef long long ll;
 
const int MAXN = 2e5 + 10;
const int inf = ~0u >> 1;
 
int n, c[MAXN];
 
inline 
int lowbit(int k) {
	return k & -k;
}
 
inline 
void add(int k) {
	for (int i = k; i <= 2e5; i += lowbit(i)) c[i]++;
}
 
inline 
int ask(int k) {
	int res = 0;
	for (int i = k; i; i -= lowbit(i)) res += c[i];
	return res;
}
 
int a[MAXN], b[MAXN], cnt1[MAXN], cnt2[MAXN], ans;
 
int main() {
	scanf("%d", &n);
	for (int i = 1; i <= n; i++) scanf("%d", &a[i]), cnt1[a[i]]++, ans |= cnt1[a[i]] > 1;
	for (int i = 1; i <= n; i++) scanf("%d", &b[i]), cnt2[b[i]]++, ans |= cnt2[b[i]] > 1;
	for (int i = 1; i <= n; i++) if (cnt1[i] != cnt2[i]) return puts("No"), 0;
	if (ans) return puts("Yes"), 0;
	for (int i = n; i; i--) ans ^= ask(a[i] - 1) & 1, add(a[i]);
	for (int i = 1; i <= n; i++) c[i] = 0;
	for (int i = n; i; i--) ans ^= ask(b[i] - 1) & 1, add(b[i]);
	puts(ans ? "No" : "Yes");
}
```

---

### 题解 4：题解：AT_abc296_f [ABC296F] Simultaneous Swap

- 作者：Underage_potato（UID 905268）
- 发布时间：2025-12-10 19:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tbeo7rjl

# Sol

首先判断元素集合是否相等，然后我们考虑如果 $A,B$ 都为排列的时候怎么做。因为你在 $A,B$ 两者中每动一下，它的逆序对的奇偶性就会改变，而要做到让 $A,B$ 最后一样，那么他俩初始的奇偶性也一定需要一样。而对于有重复元素的时候，我们发现这是个更改 $A,B$ 两者任意一个奇偶性的好东西，因为你可以这样操作，操作 $A$ 中两个相等的元素 $i,j$ 并且同时操作 $B$ 中的另个一个元素 $k$，这样就可以实现对 $B$ 进行任意的改变，也就是说如果有重复元素，那么在保证元素集合相等的情况下一定可行。

随意方法判断即可，时间复杂度可以做到线性。

[Code](https://atcoder.jp/contests/abc296/submissions/71604352)

---

