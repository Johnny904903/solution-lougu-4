# AT_arc044_d [ARC044D] suffix array

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc044_d

## 题目描述

高桥君非常喜欢后缀数组的构建算法。他每天都会实现各种各样的后缀数组构建算法来玩。不过，高桥君构建了太多的后缀数组，已经感到厌倦了。因此，他决定，对于给定的一个排列，要求出一个仅由大写英文字母组成的、字典序最小的字符串，使得该字符串的后缀数组恰好等于给定的排列。

这里，给定两个字符串 $X_1,X_2,\ldots,X_s$ 和 $Y_1,Y_2,\ldots,Y_t$，我们定义 $X < Y$（即 $X$ 的字典序小于 $Y$）当且仅当满足以下两个条件之一：

- 存在某个整数 $i\ (1 \leq i \leq \min(s,t))$，使得对于任意 $j\ (1 \leq j \leq i-1)$ 都有 $X_j=Y_j$，且 $X_i < Y_i$；
- 对于任意 $i\ (1 \leq i \leq \min(s,t))$ 都有 $X_i=Y_i$，且 $s < t$。

对于给定的字符串 $S$，其后缀数组定义为：对于每个 $i$，枚举从 $S$ 的第 $i$ 个字符到末尾的所有后缀字符串，将这些后缀按字典序排序，然后输出这些后缀在原字符串中的起始位置 $i$ 的排列。例如，字符串 $ABACABA$ 的后缀数组为 $[7,5,1,3,6,2,4]$。

现在给定一个长度为 $N$ 的排列，请你求出一个仅由大写英文字母组成的、字典序最小的字符串，使其后缀数组等于该排列。如果不存在这样的字符串，则输出 $-1$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$  
> $A_1\ A_2\ \ldots\ A_N$

- 第 $1$ 行包含一个整数 $N\ (1 \leq N \leq 10^6)$。
- 第 $2$ 行包含一个长度为 $N$ 的整数序列 $A_1,\ldots,A_N\ (1 \leq A_1,\ldots,A_N \leq N)$，保证这 $N$ 个整数两两不同。

## 输出格式

输出一个仅由大写英文字母组成的、字典序最小的字符串，使其后缀数组等于给定的排列 $A_1,\ldots,A_N$。如果不存在这样的字符串，则输出 $-1$。

输出末尾需要换行。

## 样例

### 样例输入 #1

```text
7
7 5 1 3 6 2 4
```

### 样例输出 #1

```text
ABACABA
```

### 样例输入 #2

```text
12
7 1 9 10 2 4 3 6 12 5 11 8
```

### 样例输出 #2

```text
BDEDGFAHCCGG
```

## 提示

### 样例解释 1

满足条件的字符串还有 $CXHZBWA$ 等，但字典序最小的是 $ABACABA$，因此输出 $ABACABA$。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_arc044_d [ARC044D] suffix array

- 作者：LeslieDantes（UID 677089）
- 发布时间：2026-12-26 11:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7taskdk6

## 题意

给定一个排列 $a_i$ 表示一个字符串的后缀数组，求字典序最小的由大写英文字母组成的原字符串。

后缀数组的定义和求法可参考[后缀排序模板](https://www.luogu.com.cn/problem/P3809)。对于此题只要知道定义即可。

## 题解

我们根据 $a_i$ 可以求出每个位置的后缀的排名，记为 $b_i$，有 $b_{a_i}=i$。另外我们用字符在字符集中的排名对应的数字减 $1$ 代替字符，设答案数组为 $c_i$。

显然 $c_{a_i}$ **不小于** $c_{a_{i-1}}$。$c_{a_1}$ 必然取 $0$，之后每一位尽量取 $c_{a_i}=c_{a_{i-1}}$，如果不可行就取 $c_{a_{i-1}}+1$。所以对每个 $i \ge 2$，只要判断能否取 $c_{a_i}=c_{a_{i-1}}$ 即可。如果 $a_i$ 位和 $a_{i-1}$ 位的字符相同，那么比较字典序的时候就会比较 $a_i+1$ 和 $a_{i-1}+1$ 对应的后缀，而这正是它们的后一位在后缀数组中的排名，也就是 $b_{a_i+1}$ 和 $b_{a_{i-1}+1}$ 的大小关系。

所以如果 $b_{a_i+1}>b_{a_{i-1}+1}$，我们就取 $c_{a_i}=c_{a_{i-1}}$，否则就取 $c_{a_i}=c_{a_{i-1}}+1$。最后，如果字符集数量大于 $26$，也就是 $c_{a_n} \ge 26$，就判无解，否则答案就是 $c_i$ 转化为字母表对应位置的答案。

## 代码

```cpp
#include<iostream>
using namespace std;
int a[1000005] , b[1000005] , c[1000005];
int main()
{
	int n; cin >> n;
	for (int i = 1; i <= n; i++) scanf("%d" , &a[i]) , b[a[i]] = i;
	c[a[1]] = 0;
	for (int i = 2; i <= n; i++)
	{
		if (a[i] < n && b[a[i] + 1] > b[a[i - 1] + 1]) c[a[i]] = c[a[i - 1]];
		else c[a[i]] = c[a[i - 1]] + 1;
	}
	if (c[a[n]] >= 26)
	{
		printf("-1\n");
		return 0;
	}
	for (int i = 1; i <= n; i++) printf("%c" , c[i] + 'A');
	printf("\n");
	return 0;
}

//夹带私货：强烈推荐大家看姜文导演的7部电影，部部都是经典，尤其是《让子弹飞》《太阳照常升起》和《一步之遥》直接封神！

//夹带私货：推荐水谷（shuigu.net），相当于洛谷失传的灌水区，还有rngdle抽签、多人小游戏、全网犇犇等有趣功能！
```

---

### 题解 2：题解：AT_arc044_d [ARC044D] suffix array

- 作者：dulinfan2023（UID 935574）
- 发布时间：2026-07-27 16:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2rv8uess

令答案串为 $s$，下文钦定 $[l,r]$ 表示 $s$ 从第 $l$ 个字符到第 $r$ 个字符的字串。

题目告诉我们 $s$ 中所有后缀的字典序第 $i$ 名是 $[a_i,n]$，假定 $rk_{a_i}=i$。

考虑 $s_{a_i}$ 和 $s_{a_{i+1}}$ 的关系。

有 $[a_i,n]$ 的字典序小于 $[a_{i+1},n]$。

如果 $s_{a_{i}+1}<s_{a_{i+1}+1}$，那么 $[a_i+1,n]$ 的字典序已经小于 $[a_{i+1},n]$，那么 $s_{a_{i+1}}$ 可以填上 $s_{a_i}$，判断即为 $rk_{a_{i+1}+1}<rk_{a_i+1}$。

否则 $s_{a_{i+1}}$ 就必须填 $s_{a_i}$ 的后一个字母来保证字典序关系。

判断无解就判断 $s_{a_n}$ 在不在大写字母范围内。

最后记得输出换行。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef int i32;
#define int long long
#define debug() cout<<"ayccpn"<<'\n'
#define mkp make_pair
#define pb push_back
#define ft first
#define sd second
typedef pair<int,int> pii;
typedef pair<int,pii> piii;
int n,sa[1000005],rk[1000005],ans[1000005],c='A';
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++)cin>>sa[i],rk[sa[i]]=i;
	ans[sa[1]]='A';
	for(int i=2;i<=n;i++){
		if(rk[sa[i-1]+1]<rk[sa[i]+1])ans[sa[i]]=c;
		else ans[sa[i]]=++c;
	}
	if(c>'Z')cout<<-1;
	else for(int i=1;i<=n;i++)cout<<(char)ans[i];
	cout<<'\n';
	return 0;
}

```

---

### 题解 3：题解：AT_arc044_d [ARC044D] suffix array

- 作者：Engulf（UID 482728）
- 发布时间：2025-07-28 21:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d6axvwam

题目中给出了 $sa_i$ 即排名为 $i$ 的后缀，令 $rk_i$ 表示后缀 $i$ 的排名，这可以在输入的时候维护，即 $rk_{sa_i} = i$。

首先，排名为 $1$ 的后缀的第一个字符，也就是 $s_{sa_1}$ 应填 $\tt A$，如果填了 $\tt A$ 以外的，相对地别的字符都会往后偏移，这是不优的。

接下来考虑按照排名从小到大填字符，假设当前在填 $s_{sa_i}$，要求 $s_{sa_{i - 1}} < s_{sa_i}$。

回忆字符串比较的过程，从第一个字符开始依次比较，而我们现在只关心 $s_{sa_i}$ 填什么，影响两个后缀大小关系的只有 $s_{sa_i}, s_{sa_{i - 1}}$ 这两个字符和 $sa_{i - 1} + 1, sa_{i} + 1$ 这两个后缀。

- 如果 $rk_{sa_{i - 1} + 1} < rk_{sa_i + 1}$，为了让 $s$ 字典序最小，应当让 $s_{sa_i} = s_{sa_{i - 1}}$，此时这两个字符相等，继续往后比较，依然能满足 $s_{sa_{i - 1}} < s_{sa_i}$；
- 否则，为了满足 $s_{sa_{i - 1}} < s_{sa_i}$ 同时让 $s$ 字典序最小，应当让 $s_{sa_i} = s_{sa_{i - 1}} + 1$，这里字符 $+1$ 的意义是字母表中往后的一个字符。如果做这一步的时候发现超出了 $\tt Z$，说明不存在这样的 $s$。

$\Theta(n)$。

:::success[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using pii = pair<int, int>;

#ifdef ONLINE_JUDGE
#define debug(...) 0
#else
#define debug(...) fprintf(stderr, __VA_ARGS__), fflush(stderr)
#endif

const int N = 1e6 + 5;

int n, sa[N], rk[N];

char s[N];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    for (int i = 1; i <= n; i++) cin >> sa[i], rk[sa[i]] = i;

    s[sa[1]] = 'A';

    for (int i = 2, c = 0; i <= n; i++) {
        if (rk[sa[i - 1] + 1] < rk[sa[i] + 1])
            s[sa[i]] = 'A' + c;
        else {
            s[sa[i]] = 'A' + ++c;
            if (c == 26) {cout << "-1\n"; exit(0);}
        }
    }

    cout << s + 1 << "\n";
    return 0;
}
```
:::

---

### 题解 4：题解：AT_arc044_d [ARC044D] suffix array

- 作者：I_am_kunzi（UID 765452）
- 发布时间：2026-07-30 12:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kbbk024g

# AT_arc044_d 题解

### 题目思路

先考虑一个究极弱化版题目：如果字符集大小无限，且不要求最小字典序，如何构造方案？

此时就很简单了，由于每一个字符串至少包含一个字符，所以我们只需要让每个字符串的第一个字符不同，也就是整个字符串中的每一个字符都不同，再给排名第一的后缀填 ```A```，第二的填 ```B```，以此类推即可。

在这种构造思路下，样例 $ 1 $ 可以构造出的字符串为 ```CFDGBEA```。

那为什么本题无法这样做呢？因为字符集是有限的，而且要求字典序最小，所以我们需要将某些排名相邻的字符设置为相同的。

接下来考虑如何判定。如果相邻排名（设为 $ rk_i $ 和 $ rk_{i + 1}$）的后缀的第一个字符相同，那么就必须要在第二个字符及之后有差距，而这一部分恰好就是以 $ rk_i + 1 $ 为起点的后缀和以 $ rk_{i + 1} + 1 $ 为起点的后缀，这两个后缀的排名已经确定，那么 $ rk_i $ 与 $ rk_{i + 1} $ 这两个字符能相等，必须要满足 $ rk_i + 1 $ 的排名更靠前。

这样我们的字典序就是最小的，如果在这种情况下都需要不止 $ 26 $ 个字符（$\texttt{A} \sim \texttt{Z}$），则无解。

### 题目代码

::::success[AT_arc044_d [ARC044D] suffix array]
```cpp
int sa[1000005];
int rk[1000005];
char s[1000005];
int cnt = 'A';
signed main()
{
	int n;
	read(n);
	readarray(sa , 1 , n);
	for(int i = 1 ; i <= n ; i++)
	{
		rk[sa[i]] = i;
	}
	s[sa[1]] = cnt;
	for(int i = 2 ; i <= n ; i++)
	{
		if(rk[sa[i] + 1] > rk[sa[i - 1] + 1])
		{
			s[sa[i]] = cnt;
		}
		else
		{
			s[sa[i]] = ++cnt;
		}
	}
	if(cnt > 'Z')
	{
		printnl(-1);
		return 0;
	}
	cout << s + 1 << endl;
	return 0;
}
```
::::

---

### 题解 5：题解：AT_arc044_d [ARC044D] suffix array

- 作者：小明小红（UID 368346）
- 发布时间：2025-07-19 08:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/132rm13z

# AT_arc044_d [ARC044D] suffix array题解
冲着后缀数组题单里唯一一道蓝题来的，不过这道题不需要后缀数组板子，而是理解即可，关于后缀数组，$sa$ 数组，$rk$ 数组，需要提前学习[这里](https://oi-wiki.org/string/sa/)。

### 大幅度填充
首先，题目给了我们 $sa$ 数组，根据定义我们可以求出 $rk$ 数组，接着根据定义我们可以按照 $sa$ 数组 $1$ 到 $n$ 填充字符串，我们可以根据定义填充单调不递减的字母，既然字典序要最小，填充的字母需要尽可能小，能不增加就不增加，什么时候增加大写字母的字典序呢。

### 小范围增加
其次，我们要是不想让字母变大，也就是确保 $1s[sa_i+1∼n] \le s[sa_{i+1}+1∼n]$，当字母不上升是，也就是让前者后面的 $1∼n \le$ 后者后面的 $1∼n$，根据定义，转化为使得 $rk[sa_{i}+1] \le rk[sa_{i+1}+1]$,$O(n)$ 按顺序填入即可，记得末尾输出换行。
```
cout<<"AAA\n";//对的
cout<<"AAA"<<endl;//容易挂
```
#### 强调
最好使用如上第一种，因为第二种死了，我因为使用第二种被卡了四个小时

## 代码
[这里](https://atcoder.jp/contests/arc044/submissions/67683210)

---

### 题解 6：AT_arc044_d - suffix array

- 作者：Eclipsalad（UID 467659）
- 发布时间：2024-09-30 10:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2u0pksjn

## ARC044D suffix array

### Preface

这么简单的题咋没人写啊。

这道题和 SA 没啥关系，你不一定要知道 SA 是什么。

如果你不知道，可以看 [OI Wiki](https://oi.wiki/string/sa/)。

$\text{*1600, Strings.}$

### Analysis

设答案字符串为 $S$。

显然，我们应该从 $S[A_1]$ 到 $S[A_N]$ 依次贪心地填 $\verb!A-Z!$，在必要的时候往后推进一个字母，发现值域超过 $26$ 就直接判断为 $-1$ 即可。

因此我们需要考虑什么时候往后推进一个字母。

我们发现题目的制约是排名的形式，但是我们并不关心有多少后缀排名在之之前，我们只关心**相邻排名之间的大小关系**，这样就一定和题目的制约是等价的。换言之，我们只需要维持形如 $S[A_i\sim N]<S[A_{i+1}\sim N]$ 的制约。

不难发现如果 $S[A_i+1\sim N]<S[A_{i+1}+1\sim N]$，那么就不需要往后推进一个字母。而我们发现这个新的制约已经被输入的排列钦定好了，因此是否往后推近一个字母完全取决于 $rk[A_i+1]$ 和 $rk[A_{i+1}+1]$ 的关系。

注意边界，如果为空串（即 $A_i=N$）显然不用推进。

感觉很奇怪的一个题。看起来很有后效性但是一点问题都没有的其实。

### Implementation

[Code](https://www.luogu.com.cn/record/179066036).

---

