# AT_arc192_a [ARC192A] ARC Arc

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 构造, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc192_a

## 题目描述

[problemUrl]: https://atcoder.jp/contests/arc192/tasks/arc192_a

给定正整数 $N$ 和一个长度为 $N$ 的由 $0$ 或 $1$ 构成的数列 $A = (A_1, A_2, \dots, A_N)$。

我们称一个长度为 $N$ 的仅由大写字母构成的字符串 $S$ 为**好字符串**，当且仅当可以通过执行 $0$ 次或多次下述操作，使得 $A$ 中不再包含 $0$。这里用 $S_i$（$1 \leq i \leq N$）表示 $S$ 的第 $i$ 个字符，并定义 $S_{N+1} = S_1$，$S_{N+2} = S_2$，$A_{N+1} = A_1$。

- 选择以下两种操作之一执行：
  - 选择一个满足 $1 \leq i \leq N$ 的整数 $i$，使得 $S_i = $ `A`、$S_{i+1} = $ `R`、$S_{i+2} = $ `C`，然后将 $A_i$ 和 $A_{i+1}$ 替换为 $1$。
  - 选择一个满足 $1 \leq i \leq N$ 的整数 $i$，使得 $S_{i+2} = $ `A`、$S_{i+1} = $ `R`、$S_i = $ `C`，然后将 $A_i$ 和 $A_{i+1}$ 替换为 $1$。

请判断是否存在这样的好字符串。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

如果存在好字符串，输出 `Yes`；否则输出 `No`。

判题系统对大小写不敏感，例如当答案为 `Yes` 时，输出 `yes`、`YES` 或 `yEs` 等均可被接受。

## 样例

### 样例输入 #1

```text
12
0 1 0 1 1 1 1 0 1 1 1 0
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
3
0 0 0
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
29
1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
```

### 样例输出 #3

```text
Yes
```

## 提示

### 约束条件

- $3 \leq N \leq 200000$。
- $A_i \in \{0, 1\}$（$1 \leq i \leq N$）。
- 输入均为整数。

### 样例解释 1

例如，字符串 `RARCARCCRAGC` 是好字符串。通过以下操作可以将 $A$ 的所有元素变为 $1$：
- 初始时，$A = (0, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 0)$。
- 选择第一个操作，令 $i = 2$，此时 $A = (0, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 0)$。
- 选择第一个操作，令 $i = 5$，此时 $A$ 保持不变。
- 选择第二个操作，令 $i = 8$，此时 $A = (0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0)$。
- 选择第二个操作，令 $i = 12$，此时 $A = (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)$。
因此应输出 `Yes`。

### 样例解释 2

不存在任何好字符串。

### 样例解释 3

由于初始时 $A$ 中不含 $0$，因此所有长度为 $29$ 的大写字母字符串均为好字符串。

翻译由 DeepSeek R1 完成。

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc192_a [ARC192A] ARC Arc

- 作者：tinalu（UID 1436220）
- 发布时间：2025-08-29 10:36
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/14sy1mz7

## 题目思路
构造打法吼吼吼！

先假设整个 01 串里面全是 0。为了让 $a$ 中没有 0，我们需要把它的所有位置都改一遍（~~废话~~）。怎么构造呢？可以这样：```ARCRARCRA...ARCR``` 严丝合缝，完美无缺！找不出规律？把这个字符串变美丽一点：```ARCR ARCR ARCR ... ARCR``` 所以得出一个结论：当 $4\mid{n}$ 时，一定能构造出好字符串。反之，如果 $a$ 中全是 0 且 $4\nmid{n}$，没有好字符串。

既然如果 $4\nmid{n}$ 无法构造出能覆盖所有位置的字符串，那就退而求其次，假设 $a_n=1$，$a_1$~$a_{n-1}$ 均为 0。开始分类讨论吧 QAQ。

- 如果 $n\bmod{4}=1$，```ARCR ARCR ... ARCR ARCRA``` 是好字符串。
- 如果 $n\bmod{4}=3$，```ARCR ARCR ... ARCR ARC``` 是好字符串。
- 如果 $n\bmod{4}=2$，没有好字符串。

所以当 $a$ 中有至少一个 1 时，只要 $n\bmod{4}\ne{2}$，一定有好字符串。

那现在就要考虑 $n\bmod{4}=2$ 时怎么办！因为 $n\bmod{4}=2$，所以 $n$ 为偶数（~~废话~~）。于是我们可以把 $a$ 分割成两段：$[1,x]$ 和 $[x+1,n]$，其中 $x$ 为奇数，也就是说两段长度均为奇数。这不就转化成了 $n\bmod{4}=1$ 和 $n\bmod{4}=3$ 的情况了吗？但是不完全一样。因为我们是在操作两个区间而不是完整的 $a$，所以它不是环形的，所以在每段中只能是头或尾有 1 才能有好字符串。总结一下，就是当 $n\bmod{4}=2$ 时，所有 $a_{2k+1}$ 中至少有一个为 1，所有 $a_{2k}$ 中也至少有一个为 1 时，存在好字符串（$k\in{N}$）。比如，可以这样构造：```ARCARC ARCR ARCR ... ARCR```。

总结一下结论，如果存在好字符串，则：
1. 如果 $4\mid{n}$，必然存在。
2. 如果 $n\bmod{4}=1$，$a$ 中至少有一个 1。
3. 如果 $n\bmod{4}=2$，$a$ 中奇数位和偶数位分别至少有一个 1。
4. 如果 $n\bmod{4}=3$，$a$ 中至少有一个 1。

时间复杂度为 $O(n)$。思路说明白了，代码自然很容易啦。

## 代码：
```
#include <bits/stdc++.h>

using namespace std;

const int N = (int)2e5 + 11;
int n, a[N], c1, c2, c3;
// c1 记 a 中是否有 1
// c2 记 a 中下标为奇数的位置是否有 1
// c3 记 a 中下标为偶数的位置是否有 1

int main() {
	scanf("%d", &n);
	for (int i = 1; i <= n; i++) {
		scanf("%d", &a[i]);
		c1 |= a[i];
		if ((i & 1) && a[i])
			c2 = 1;
		if (!(i & 1) && a[i])
			c3 = 1;
	}
	if (!(n % 4))
		printf("Yes\n");
	else if ((n % 4 == 1 || n % 4 == 3) && c1)
		printf("Yes\n");
	else if (n % 4 == 2 && (c2 && c3))
		printf("Yes\n");
	else
		printf("No\n");
	return 0;
}
```
~~写题解不容易，赏个赞吧~~

---

### 题解 2：[Solution] ARC192A ARC Arc

- 作者：cherry2010（UID 794871）
- 发布时间：2025-02-19 18:14
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/uewc99fg

[ARC192A ARC Arc](https://www.luogu.com.cn/problem/AT_arc192_a)

介绍一种 **模拟** 的方法。

考虑从一个起点开始，遇到 0 就尝试将其变为 1。假设当前点 $i$ 需要变为 1。此时只需要判断 $i$ 是否可以和它相邻的两个点匹配成 `ARC` 或者 `CRA`。具体地，判断 $i$、$i+1$、$i+2$ 或者 $i-1$、$i$、$i+1$ 是否可以匹配，如果匹配失败，直接返回不成功。

因为当前 $a_i$ 的值为 0，而 $i$ 改变只和从 $i-1$、$i$ 开始赋值 `ARC` 或 `CRA` 有关联。$i-1$ 的赋值已经处理过了，是没有将 $a_i$ 变为 1 的，如果 $i$ 匹配不成功，就没有点还可以改变它了。所以此时直接返回匹配失败是正确的。也可以得到，如果 $i$ 可以匹配，那么直接赋值 $s_i$ 也是必须的、正确的。

那么现在的问题只剩下起点的选择。直觉告诉我们从 1 开始就可以了。但是这样是有问题的，比如下面这个简单的数据。

```
3
0 1 0
```

很明显应该从 $n$ 开始赋值，形如 `RCA` 或者 `RAC`。

解决方式也很简单，就是从 1 和 2 和 $n-1$ 和 $n-2$ 开始都模拟一遍。因为 $s_1$ 和 $s_{n+1}$ 以及 $s_2$ 和 $s_{n+2}$ 是相等的，从 $n-1$ 或者 $n-2$ 开始就会提前确定 $a_1$。至于用在中间的数作为起点，略作推导，发现不会对结果产生不同的影响，所以不用考虑。

[Code](https://atcoder.jp/contests/arc192/submissions/62917681)

---

### 题解 3：题解：AT_arc192_a [ARC192A] ARC Arc

- 作者：Milky_Cat（UID 906320）
- 发布时间：2025-02-19 14:24
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/brzoy3gv

不懂为什么这么复杂。

要通过本题，只需要会分支和循环。

首先，显然当 $4 \mid n$ 时，可以循环放 $\texttt{ARCR}$。

然后考虑 $n \equiv 1 \pmod 4$。发现循环放完 $\texttt{ARCR}$ 后放一个 $\texttt{A}$，只有一个没法被覆盖到，注意是一个环，所以只要有一个 $1$ 就可以全变成 $1$。

接下来考虑 $n \equiv 3 \pmod 4$。循环放完 $\texttt{ARCR}$ 后再放 $\texttt{ARC}$。也只有一个没法被覆盖到。

最后是 $n \equiv 2 \pmod 4$，可以拆分，发现是奇偶位各有一个无法覆盖到，所以判断是否有所在位置奇偶不同的两个 $1$ 就好了。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n, a[1000005];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n;
	if (n % 4 == 0){
		cout << "Yes";
		return 0;
	}
	int qwq = n % 4;
	if (qwq == 3)
		qwq = 1;
	for (int i = 1; i <= n; i++)
		cin >> a[i];
	if (n % 4 == 2){
		bool chk = 0, cchk = 0;
		for (int i = 1; i <= n; i += 2)
			chk |= a[i];
		for (int i = 2; i <= n; i += 2)
			cchk |= a[i];
		cout << ((chk && cchk) ? "Yes" : "No");
		return 0;
	}
	bool chk = 0;
	for (int i = 1; i <= n; i++){
		bool fnd = 0;
		for (int j = 1; j <= qwq; j++){
			int pos = (i + j - 1) % n;
			if (!pos)
				pos = n;
			if (!a[pos])
				fnd = 1;
		}
		chk |= (!fnd);
	}
	cout << (chk ? "Yes" : "No");
	return 0;
}
```

---

### 题解 4：ARC192A 题解

- 作者：Inzaghi_Luo（UID 820992）
- 发布时间：2025-02-16 13:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/925i2rgx

这道题我们首先手玩一下，由于是一个环，因此我们只要用形如 ```ARCR``` 的字符串去填充就可以把整个串都变成 `1`，因此可以得到一个结论，就是长度是 4 的倍数一定是存在好字符串的。然后我们去看其它余数，如果长度是奇数，那么只会有一个位置填不上，因此只要存在一个 `1` 就存在一个好字符串。最后看余数为 2 的，发现只要存在一段长度为偶数的全 `0` 子串就存在好字符串。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int MAXN = 200005;
int a[MAXN << 1]; 
char ch[MAXN << 1];
int main(){
	int n;
	scanf("%d", &n);
	for(int i = 1;i <= n;i++){
		scanf("%d", &a[i]);
		ch[i] = 'L';
	}
	if(n % 4 == 0){
		printf("Yes");
	}
	else if(n & 1){
		for(int i = 1;i <= n;i++){
			if(a[i] == 1){
				printf("Yes");
				return 0;
			}
		}
		printf("No");
	}
	else{
		for(int i = 1;i < n;i++){
			if(a[i] == 1 && a[i + 1] == 1){
				printf("Yes");
				return 0;
			}
		}
		if(a[n] == 1 && a[1] == 1){
			printf("Yes");
		}
		else{
			int lst = n;
			for(int i = 1;i <= n;i++){
				if(a[i] == 0){
					a[++lst] = 0;
				}
				else{
					a[++lst] = 1;
					int cnt = 0;
					for(int j = i + 1;j <= lst;j++){
						if(a[j] == 1){
							if(cnt % 2 == 0){
								printf("Yes");
								return 0; 
							}
							cnt = 0;
						}
						else{
							cnt++;
						}
					}
					break;
				}
			}
			printf("No");
		}
	}
	return 0;
}
```

---

### 题解 5：Solution Of AT_arc192_a [ARC192A] ARC Arc

- 作者：Dr1fty（UID 729358）
- 发布时间：2025-02-17 13:44
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vuqnenqo

赛时只过了这道，输。

### Solution

我们考虑贪心的，形如 `ARCRARCR...` 的构造。

- 当 $n\bmod 4 = 0$ 时，我们一定可以构造出形如 `ARCR` 这样子首尾相接的串，因此一定能覆盖。
- 当 $n\bmod 4 = \pm1$ 时，构造出来的串一定形如 `ARCRA`，也就是 `11110`。然后由于这个东西是循环的，因此只要题目所给的串中存在一组。
- 当 $n\bmod 4 = 2$ 时，构造出来的东西可能是 `ARCRAR`，也就是 `111100`；也可能是 `ARCARC`，即 `110110`，看起来很麻烦。我们考虑调整这个串的过程，由于每次调整的是一个 `ARC` 长度为三，这意味着每次调整都只会把 $0$ 移动两格，因此这两个 `0` 之间只会间隔偶数个 `1`，于是判断一下就做完了。

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
int main() {
	cin.tie(nullptr) -> sync_with_stdio(false);
	int n;
	cin >> n;
	vector <int> a(n), b(2);
	for (int i = 0; i < n; i ++) cin >> a[i];
	if (n % 4 == 0) cout << "Yes\n";
	else if (n % 4 == 2) {
		for (int i = 0; i < n; i ++) {
			if (a[i] && b[(i & 1) ^ 1]) return cout << "Yes\n", 0;
			else if (a[i]) b[i & 1] = 1;
		}
		cout << "No\n";
	}
	else if (n % 4 == 3 || n % 4 == 1) {
		if (count(a.begin(), a.end(), 1) == 0) cout << "No\n";
		else cout << "Yes\n";
	}
	return 0;
}
```

---

### 题解 6：AT_arc192_a 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2025-02-14 15:42
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/2atkytub

对于一个环，考虑断环成链，枚举第一个字符是什么。然后考虑 dp。$f_{i,0/1/2/3}$ 表示到第 $i$ 位，这个字符是 `A`、`R` 并且是以 `A -> R -> C` 的顺序变化、`R` 并且是以 `C -> R -> A` 的顺序变化、`C` 是否可行。首先两种 `R` 肯定是可行的，对于 `A` 或者 `C` 的情况，判断是否必须开下一段（这一位必须改变）或者可以留一下。而除了转移过程中放 `R` 肯定是没用的，因为 `A/C` 可以当作开头，而没有开头的 `R` 只能占位。因此这个 dp 是正确的。

```cpp 
#include<bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5;
int n, a[N], b[N], pos = -1, f[N][4];
int main(){
    // freopen("data.in", "r", stdin);
    // freopen("code.out", "w", stdout);
    scanf("%d", &n);
    for(int i = 1; i <= n; i++) scanf("%d", &a[i]);
    for(int i = 1; i <= n; i++){
        if(!a[i]){
            pos = 1 + n - i;
            break ;
        }
    }
    if(pos == -1){
        puts("Yes");
        return 0;
    }
    for(int i = 1; i <= n; i++){
        b[(i + pos - 1) % n + 1] = a[i];
    }
    for(int i = 1; i <= n; i++){
        a[i] = b[i];
    }
    a[n + 1] = a[1];
    for(int p : {0, 1, 2, 3}){
        for(int i = 1; i <= n + 1; i++){
            f[i][0] = f[i][1] = f[i][2] = f[i][3] = 0;
        }
        // printf("p = %d\n", p);
        f[1][p] = 1;
        for(int j = 2; j <= n + 1; j++){
            for(int q : {0, 1, 2, 3}) if(f[j - 1][q]){
                if(q == 0){
                    f[j][1] = 1;
                    if(a[j - 1]) f[j][0] = f[j][3] = 1;
                }
                if(q == 1){
                    f[j][3] = 1;
                }
                if(q == 2){
                    f[j][0] = 1;
                }
                if(q == 3){
                    f[j][2] = 1;
                    if(a[j - 1]) f[j][0] = f[j][3] = 1;
                }
            }
            // for(int q : {0, 1, 2, 3}){
            //     printf("f[%d][%d] = %d\n", j, q, f[j][q]);
            // }
        }
        if(f[n + 1][p]){
            puts("Yes");
            return 0;
        }
    }
    puts("No");
    return 0;
}
```

---

### 题解 7：题解：AT_arc192_a [ARC192A] ARC Arc

- 作者：Your_Name（UID 681229）
- 发布时间：2025-02-24 12:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/493sb9wx

### 题解
赛时手玩了半个小时才玩出来，感觉还是有点思维难度的。

我们先说结论吧，就是以下四种情况是可以的：
* $n\mod 4=0$
* $n\mod 2 =1$ $\land$ 序列中存在 $1$。
* 奇偶位都有 $1$。

考虑证明：

---

首先，如果 $n$ 是 $4$ 的倍数，那么我们直接构造 `ARCRARCR...ARCRARCR` 显然可以直接覆盖所有。

---

接着，我们考虑剩下的情况。

显然当他全为 $0$ 时显然无解，当他有至少一个 $1$ 时，我们就可以把这个序列看成由 $1$ 分割的若干段 $0$。又由于他是循环的，那么我们只接把最后面的一段 $0$ 接到前面，那么整个序列就变成形如 `0001..0001..0001` 这样的形式了。

接下来我们直接把前面的 $1$ 看成 $0$ 然后直接构造：
* S:`ARCR ... ARCRA`
* A:`0000 ... 00001`

即为 `AR` 和 `CR` 重复，如果是 `AR` 结尾，那么最后填 `C`。反正填 `A`。 

当然这种情况只有 $n$ 是奇数才存在。

---

最后一种情况，即奇数位有 $1$ 且偶数位有 $1$。


因为有几个 $1$ 本质等价，我们还是只看一对，然后把剩下的看成 $0$。

我们考虑这一对之间一定存在偶数个 $0$。（偶数减奇数和奇数减偶数都是奇数，那么再减 $1$ 就是偶数）

那么我们直接通过一些平移变换把这个 `1000...0001` 移动到最前面，那么序列又变成 `100...001000...`。


又因为我们现在 $n$ 一定是偶数（奇数有 $1$ 已经考虑了）。

我们记两个 $1$ 之间有 $x$ 个 $0$，后面有 $y$ 个 $0$。

所以我们直接填：
* S:`ARCRA...RCRARCR...ARCR`
* A:`10000...0010000...0000`

$x\mod 4=2\land t\mod 4=0$

* S:`CARCR...ARCARCA...RCAR`
* A:`10000...0010000...0000`

$x\mod 4=2\land t\mod 4=2$

* S:`AARCR...CRAARCR...ARCR`
* A:`10000...0010000...0000`

$x\mod 4=0\land t\mod 4=0$

* S:`ARCRA...RARCRAR...ARCR`
* A:`10000...0010000...0000`

$x\mod 4=0\land t\mod 4=2$

可以看出来，怎么样都有解。

---

综上，我们把所有情况全部考虑到了。代码实现也很简单。

### AC_Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 2e5 + 10;
int n, x, cnt[2], fl;
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);
    cin >> n;
    for(int i = 1; i <= n; i ++){
        cin >> x;
        if(x)cnt[i & 1] = 1, fl = 1;
    }
    if(n % 4 == 0 || (n % 2 == 1 && fl) || (cnt[0] && cnt[1]))cout << "Yes";
    else cout << "No";
    return 0;
}
```

---

### 题解 8：题解：AT_arc192_a [ARC192A] ARC Arc

- 作者：ran_qwq（UID 743048）
- 发布时间：2025-02-18 17:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5nbvvzxh

题解区里的都是什么鬼啊，又拓展域并查集又 dp。

分类讨论。

- 若没有 $1$。
  - 尝试构造 $\texttt{ARCRARCR...ARCR}$，发现 $n\bmod4=0$ 时可行。
  - 如果要两个位置 $i,i+1$ 同时变成 $1$，需要 $s_{i+1}=\texttt{R}$ 而 $s_i\ne\texttt{R}$。
  - 所以肯定要对两两相邻位置操作。即 $2\nmid n$ 时无解。
  - 然后 $\texttt{A}$ 和 $\texttt{C}$ 要交替出现。
  - 若 $n\bmod4=2$，总会出现的 $\texttt{ARAR}$ 或 $\texttt{CRCR}$，无解。
- 若有 $1$。
  - 仍然尝试构造 $\texttt{ARCRARCR...ARCR}$ 状物。
  - 因为对整个序列左右移，可行性不变。所以我们钦定 $a_1=1$。
  - 若 $n\bmod4=0$，直接无视原来的 $1$，构造 $\texttt{ARCRARCR...ARCR}$。
  - 若 $n\bmod4=1$，无视除第一个 $1$ 外的所有 $1$，构造 $\texttt{AARCRARCR...ARCR}$。
  - 若 $n\bmod4=3$，无视除第一个 $1$ 外的所有 $1$，相当于断环成链，所以无 $1$ 时的 $n\bmod4=2$ 可做，前面加个 $1$ 就是 $n\bmod4=3$，构造 $\texttt{ACRARCRARCR...ARCR}$。
  - 若 $n\bmod4=2$，发现如果任取一个 $1$ 可能构造不了，可能需要取两个。
    - 仍然钦定第一个是 $1$，设第二个是 $i$。
    - 若 $i\bmod4=0$，则 $1$ 到 $i$ 之间的两段弧的长度都是 $4$ 的倍数，对两段分别填充 $\texttt{ARCRARCR...ARCR}$。
    - 若 $i\bmod4=2$，则 $1$ 到 $i$ 之间的两段弧的长度都是 $2$ 的倍数，对两段和该段左边的 $1$ 分别填充 $\texttt{ACRARCRARCR...ARCR}$。
    - 若找不到 $i\bmod4=0$ 和 $i\bmod4=2$，无解。

[code](https://atcoder.jp/contests/arc192/submissions/62604932)

---

### 题解 9：题解：AT_arc192_a [ARC192A] ARC Arc

- 作者：maxiaomeng（UID 588753）
- 发布时间：2025-12-08 15:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w594muen

# 题意
给定一个环形 0/1 数组，构造一个环形字符串。若字符串连续 3 个字符是 `ARC` 或 `CRA` 则把数组中前两个字符对应的下标改为 $1$。求能否构造一个字符串使数组变为全 $1$。

# 做法
考虑各种构造，如：`ARCARC...`，它可以把数组变为 `110110...`，但不够优。

事实上有一种更密集的构造方式：`ARCRARCRA...`。

当 $N$ 是 $4$ 的倍数时，可将所有数改为 `1`，故一定有解。

当 $N$ 是奇数时，恰有一个数（结尾数，可循环移位至任何数）无法改为 `1`，故除非所有数均为 `0` 否则有解。

否则可以拆成两个 $N$ 奇数的情况构造，此时有两个数无法改为 `1`，由于是两个奇数长度的串拼成，这两个数下标一奇一偶。

:::success[code]
```
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=200005;
int n,a[N],c[2];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i],c[i&1]+=a[i];
	switch(n&3){
		case 0:{
			cout<<"Yes";
			break;
		}
		case 2:{
			cout<<"No\0Yes"+(c[0]&&c[1])*3;
			break;
		}
		default:{
			cout<<"No\0Yes"+(c[0]||c[1])*3;
			break;
		}
	}
	return 0;
}
```
:::

---

### 题解 10：题解：AT_arc192_a [ARC192A] ARC Arc

- 作者：Sabre（UID 1638274）
- 发布时间：2025-06-14 15:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qq3a8cxu

~~太难了！！！~~

## 思路
首先考虑一种连续的染色 `CRARCRA...`，根据 $n \bmod 4$ 的值分类讨论。

当余数为 $0$ 时：可以全部覆盖完。

当余数为 $1$ 时：怎么样会都剩一个不行，而且如果断开也会有一个不能覆盖。

当余数为 $3$ 时：怎么样会都剩 $4-3=1$ 个不行，而且如果断开也会有一个不能覆盖。

当余数为 $2$ 时：会剩 $2$ 个空位，只需要考虑它们的相对位置。

填完后，应当使得这两个空位的长度模 $4$ 为 $2$，剩下的就可以全部覆盖。

哪种情况可以满足呢？

1. `[C]CRAR[C]`。
2. `CR[A]AR[C]`。

（`[]`就是空位）

长度模 $4$ 为 $2$ 或 $0$，特判一下就好了。

---

### 题解 11：题解：AT_arc192_a [ARC192A] ARC Arc

- 作者：__Inv_day_in_R__（UID 774202）
- 发布时间：2025-02-26 20:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wxjln4ap

分类讨论+构造。

首先考虑是否有能把所有数赋值为一的万能解，发现只能是 $\texttt{ARCR}$ 循环，所以不妨以模四的余数分类。（为方便表示以下用 $\texttt *$ 代指 $\texttt{ARCR}$ 循环，也可能为空字符串）

1. $n\equiv0\pmod4$，此时 $\texttt{*}$ 即可。
2. $n\equiv1\pmod4$，发现每次给两个数赋值，而一个数不会被多次赋值，所以至少需要一个初始一。考虑构造 $\texttt{{\color{red}A}*}$。（红色的为初始一，下同）
3. $n\equiv2\pmod4$，此时至少要两个初始一，设下标为 $0$ 和 $i$。
   
   若 $i\equiv1\pmod4$，构造 $\texttt{{\color{red}A}*{\color{red}A}*}$。\
   若 $i\equiv3\pmod4$，构造 $\texttt{{\color{red}C}*AR{\color{red}C}*AR}$。\
   其他情况下都不行。
4. $n\equiv3\pmod4$，构造 $\texttt{*AR\color{red}C}$。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int main(){
    int n,odd=0,even=0;
    cin>>n;
    for(int i=0;i<n;i++){
        int a;
        cin>>a;
        if(a)if(i&1)odd++;
        else even++;
    }
    if(n%4==0)cout<<"Yes";
    if(n%2==1){
        if(odd||even)cout<<"Yes";
        else cout<<"No";
    }
    if(n%4==2){
        if(odd&&even)cout<<"Yes";
        else cout<<"No";
    }
}
```

---

### 题解 12：题解：AT_arc192_a [ARC192A] ARC Arc

- 作者：ZepX_D（UID 464004）
- 发布时间：2025-02-14 06:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c42oyqos

把串串写出来（这里写一部分） $\texttt{ARCRARCRARC}$。

若初始 01 串全都为 0，当且仅当长度为 4 的倍数的时候合法。

剩下的情况至少有一个 1，那么我们要处理的就是被 1 分割开的极长 0 段。

对于极长 0 段，若其长度为偶数，以当前末尾的 1 为 C 或 A 向前扩展偶数长度即可，对两端的 1 取值并没有影响。若长度为奇数，这时以当前末尾的 1 为 C 或 A 向前扩展奇数长度，会对极长 0 段另一端的 1 的取值造成影响，其实是限制这两个 1 的取值相同或不同，所以使用扩展域并查集判断是否出环就好了。

[code](https://atcoder.jp/contests/arc192/submissions/62611660)

---

