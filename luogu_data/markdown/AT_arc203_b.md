# AT_arc203_b [ARC203B] Swap If Equal Sum

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc203_b

## 题目描述

给定两个只包含 $0$ 和 $1$ 的长度为 $N$ 的整数序列 $A=(A_1,A_2,\dots,A_N)$ 和 $B=(B_1,B_2,\dots,B_N)$。我们用 $A[i,j]$ 表示 $A$ 的第 $i$ 个到第 $j$ 个元素组成的连续子序列。若 $i > j$，则 $A[i,j]$ 表示长度为 $0$ 的序列。你可以对 $A$ 进行如下操作任意次：

- 选择满足以下两个条件的 $4$ 个整数 $a,b,c,d$：
  - $1 \leq a \leq b < c \leq d \leq N$
  - $\sum_{i=a}^{b}{A_i} = \sum_{i=c}^{d}{A_i}$
- 将 $A[a,b]$ 和 $A[c,d]$ 交换。更严格地说，将 $A$ 替换为 $A[1,a-1]$、$A[c,d]$、$A[b+1,c-1]$、$A[a,b]$、$A[d+1,N]$ 依次连接而成的新序列。

请判断是否可以通过若干次上述操作，将 $A$ 变为 $B$。

对于每组输入文件，需要解答 $T$ 个测试用例。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> $case_1$  
> $case_2$  
> $\vdots$  
> $case_T$

每个测试用例的格式如下：

> $N$ $A_1$ $A_2$ $\dots$ $A_N$ $B_1$ $B_2$ $\dots$ $B_N$

## 输出格式

请输出共 $T$ 行答案。第 $t$ 行输出第 $t$ 个测试用例的答案。如果可以将 $A$ 变为 $B$，输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
3
6
1 1 1 0 0 1
0 1 1 0 1 1
2
0 0
1 0
3
1 1 1
1 1 1
```

### 样例输出 #1

```text
Yes
No
Yes
```

## 提示

### 数据范围

- $1 \leq T \leq 10^5$
- $2 \leq N \leq 2 \times 10^5$
- $0 \leq A_i \leq 1$
- $0 \leq B_i \leq 1$
- 所有测试用例中 $N$ 的总和不超过 $2\times 10^5$
- 输入的所有值均为整数

### 样例解释 1

第 $1$ 个测试用例中，$A$ 初始为 $(1,1,1,0,0,1)$。选择 $(a,b,c,d)=(1,2,3,6)$ 进行操作后，$A$ 变为 $(1,0,0,1,1,1)$。接着选择 $(a,b,c,d)=(1,2,3,4)$ 进行操作后，$A$ 变为 $(0,1,1,0,1,1)$，与 $B$ 相同。  
第 $2$ 个测试用例中，无法将 $A$ 变为 $B$。  
第 $3$ 个测试用例中，$A$ 初始即与 $B$ 相同。

由 ChatGPT 4.1 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：TH911（UID 967959）
- 发布时间：2025-10-01 21:29
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/hm0lcuek

> [题目传送门](https://www.luogu.com.cn/problem/AT_arc200_b)
>
> [神秘の链接](https://www.cnblogs.com/TH911/p/19114942#arc203b-swap-if-equal-sum)

若 $a,b$ 总和不同，显然无解。

诈骗题。第一眼可能会想到神秘 DP，但是又无从下手。

操作等价于：

1. 交换 `0`、`00`。
2. 交换 `1`、`01`。
3. 交换 `1`、`10`。

对于其他所有的交换，都可以通过这 $3$ 种操作实现。

操作可逆，因此考虑一种方式，让 $a,b$ 均单调不降。

***

假设存在至少两个 `1`，和若干个 `0`，那么就可以使其**单调不降**。

因为操作 1 可以任意调整两个 `1` 左边、右边的 `0`；对于 `1` 中间的 `0`，可以通过操作 1 变成 `101`，此时通过操作 2 变为 `011` 即可。

不管最右边的 `1`，又可以将前面所有的 `1` 换到最后。

***

仅仅只有一个 `1` 是简单地，只要不在开头/结尾，就可以通过操作 1 **任意调动**。也正因此，当且仅当存在 `1` 在开头/结尾且不是同时在 $a,b$ 的开头/结尾时**无解**。

```cpp
//#include<bits/stdc++.h>
#include<algorithm>
#include<iostream>
#include<cstring>
#include<iomanip>
#include<cstdio>
#include<string>
#include<vector>
#include<cmath>
#include<ctime>
#include<deque>
#include<queue>
#include<stack>
#include<list>
using namespace std;
constexpr const int N=2e5;
int n,a[N+1],b[N+1];
int main(){
	/*freopen("test.in","r",stdin);
	freopen("test.out","w",stdout);*/
	
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	
	int T;
	cin>>T;
	while(T--){
		cin>>n;
		int cntA=0,cntB=0;
		for(int i=1;i<=n;i++){
			cin>>a[i];
			cntA+=a[i];
		}
		for(int i=1;i<=n;i++){
			cin>>b[i];
			cntB+=b[i];
		}
		if(cntA!=cntB||cntA==1&&(a[1]!=b[1]||a[n]!=b[n])){
			cout<<"No\n";
		}else{
			cout<<"Yes\n";
		}
	}
	
	cout.flush();
	 
	/*fclose(stdin);
	fclose(stdout);*/
	return 0;
}
```

---

### 题解 2：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：_Lerche_（UID 1448462）
- 发布时间：2025-08-06 11:57
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7yct8g22

瞎做题。

首先，若 $A,B$ 序列中 $1$ 的个数不相同，则无论如何都无法匹配，先把这种情况特判掉。

考虑其他情况，不难发现，我们可以通过只交换区间和为 $1$ 或 $0$ 的区间来完成所有区间的操作。所以接下来我们只讨论交换区间的和均为 $1,0$ 的情况。

进一步思考，若 $A$ 中只有一个 $1$，情况比较特殊，因为无法交换带有 $1$ 的区间，只能交换全 $0$ 的区间。

分情况讨论：

## $A$ 中至少两个 $1$：

**提前说结论：一定可以匹配**。

考虑构造匹配的过程，首先，不难通过一些操作，将 $A$ 中所有的 $0$ 交换到 $1$ 之前。

给出一个例子：$0010010100$。

1. 交换 $[6,6],[8,10]$，变为 $0010001001$，这一步是让最后一个位置变成 $1$。

2. 交换 $[7,7],[8,10]$，变为 $0010000011$。

3. 交换 $[3,3],[4,9]$，变为 $0000000111$。上面两步是为了将其他 $1$ 移动到末尾。

这种交换方法可以推广到其他情况。

考虑从前往后匹配 $B$，假设 $B$ 的 $1\sim k$ 个位置已经匹配成功，找到 $k+1$ 个位置后的第一个为 $1$ 的位置 $p$，我们需要在 $A$ 中交换出 $p-k$ 个 $0$ 加上一个 $1$ 的子段。假设 $A$ 中第一个未被匹配的 $1$ 的位置为 $l$，则交换 $[p,l],[l+1,l+1]$，此时 $A,B$ 的 $1\sim p$ 均已经匹配；这样不断匹配下去，一定可以匹配完成。

有点抽象，还是上面的例子，$B$ 序列为：$0001010001$。

先将 $A$ 序列交换成 $0000000111$，此时 $k=0,p=4,l=8$，交换 $[4,8],[9,9]$，$A$ 序列变成 $0001000011$，此时 $A,B$ 的 $1\sim 4$ 匹配。

当 $A$ 序列变成 $0001000011$ 时，$k=4,p=6,l=9$，交换 $[6,9],[10,10]$，$A$ 序列变成 $0001010001$，此时 $A$ 与 $B$ 的 $1\sim 6$ 匹配，进一步可以发现，$1\sim 10$ 的位置都已经完成匹配。

## $A$ 中只有一个 $1$：

此时我们只能交换 $0$ 段。

继续划分特殊情况，若 $A$ 中 $1$ 的位置在下标 $1$ 或 $n$，此时任何操作都不会改变 $A$ 序列。因此除非 $A,B$ 一开始完全匹配，否则必定无法匹配。

若 $A$ 中 $1$ 的位置在 $[2,n-1]$，则这个 $1$ 的位置可以交换到 $[2,n-1]$ 中的任意一个位置。因此，除非 $B$ 中 $1$ 的位置在 $1$ 或 $n$，此时一定无法匹配。

## 总结：

从上往下顺序执行。

1. 若 $A,B$ 中 $1$ 的个数不相同，一定无法匹配。

2. 若 $A,B$ 中 $1$ 的个数大于 $1$，一定可以匹配。

3. 若 $A_1=1$，当前仅当 $B_1=1$ 可以匹配。

4. 若 $A_n=1$，当且仅当 $B_n=1$ 可以匹配。

5. 其他情况，当且仅当 $B_1\ne 1$ 且 $B_n\ne 1$ 可以匹配。

瓶颈在于读入，时间复杂度 $O(Tn)$。

```cpp
#include <iostream>
#include <cstdio>
using namespace std;
const int N=2e5+10;
int T,n,a[N],b[N],cnta,cntb;
void work(){
	scanf("%d",&n);cnta=cntb=0;
	for(int i=1;i<=n;i++)scanf("%d",a+i),cnta+=a[i];
	for(int i=1;i<=n;i++)scanf("%d",b+i),cntb+=b[i];
	if(cnta!=cntb){
		printf("No\n");
	}else if(cnta==1){
		if(a[1]==1){
			if(b[1]==1)printf("Yes\n");
			else printf("No\n");
		}else if(a[n]==1){
			if(b[n]==1)printf("Yes\n");
			else printf("No\n");
		}else{
			if(b[n]!=1&&b[1]!=1)printf("Yes\n");
			else printf("No\n");
		}
	}else{
		printf("Yes\n");
	}
	return;
}
int main(){
	scanf("%d",&T);
	while(T--)work();
	return 0;
}
```

将赛时完整思路都写下来了，自认为还算清晰严谨。

如有错误，请指出。

---

### 题解 3：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：MoCaRabbit（UID 886055）
- 发布时间：2025-08-21 14:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wvcvwpls

太菜了，VP 场切不了绿了。

赛时发现通过对 $a$ 做这个操作可以在 $1$ 前面删零或补零来变为 $b$。

因为这个操作改变不了 $a$ 和 $b$ 的和，所以我们难道可以判断两数组和是否相等来判断是否能变化？

然后我 VP 的时候就凉凉了。

赛后才知道，有一种情况是 $a$ 为 $1$ 后面跟一堆零，$b$ 为一堆零后面跟一个 $1$。

只有这种情况 $a$ 和 $b$ 不可互相变化。

特判一下完了。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[200010],b[200010];
inline void solve(){
	cin>>n;
	int suma=0,sumb=0;
	for(int i=1;i<=n;i++) cin>>a[i],suma+=a[i];
	for(int i=1;i<=n;i++) cin>>b[i],sumb+=b[i];
	if(suma!=sumb || (suma==1 && (a[1]!=b[1] || a[n]!=b[n]))) cout<<"No\n";
	else cout<<"Yes\n";
}
signed main() {
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
}
```

---

### 题解 4：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：qzyz_ymh（UID 1074668）
- 发布时间：2025-08-11 11:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wvwefgnc

# 题目大意
题意非常简单，给你一个 $N$，和两个只有 $0$ 和 $1$ 的长度为 $N$ 序列 $A_i,B_i$。

你可以在序列A中选择 $4$ 个满足以下条件的正整数 $a,b,c,d$：

1.$1 \le a \le b \le c \le d \le N$。

2.$\sum_{i=a}^b A_i=\sum_{i=c}^d A_i$。

然后你可以交换区间 $A[a,b]$ 和 $A[c,d]$。

请判断是否可以通过若干次上述操作，将 $A$ 变为 $B$。
# 思路

这题比较诈骗，其实挺简单的。

首先我们发现不管进行多少次操作，$A$ 中 $1$ 和 $0$ 的数量都不会发生改变，因此可以先统计 $A$ 和 $B$ 中 $1$ 的个数，若不同就输出`No`。

然后我们又能发现所有的操作都能抽象为在 $01$ 和 $10$ 之间操作，所以当 $A$ 和 $B$ 中有且只有一个 $1$ 时，若 $A$ 和 $B$ 的头尾的数都不相同，就没有办法兼顾，因此输出`No`。

剩下的情况就输出`Yes`。

# Code
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N = 2e5 + 10;
int a[N], b[N];
signed main() {
	std::cin.tie(0)->sync_with_stdio(0);
	int t;
	cin >> t;
	while (t--) {
		int n;
		cin >> n;
		int sum1 = 0, sum2 = 0;
		for (int i = 1; i <= n; i++) {
			cin >> a[i];
			if (a[i] == 1) {
				sum1++;
			}
		}
		for (int i = 1; i <= n; i++) {
			cin >> b[i];
			if (b[i] == 1) {
				sum2++;
			}
		}
		if (sum1 != sum2) {
			cout << "No\n";
			continue;
		}
		if (sum1 == 1){
		  if (a[1] != b[1] || a[n] != b[n]){
			  cout << "No\n";
		    continue;
		  }
		}
		cout << "Yes\n";
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：Qfaiser（UID 1112689）
- 发布时间：2026-09-25 12:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x11qnebf

## solution

题意：给定两个 $01$ 序列 $A$ 和 $B$，可执行若干次交换，每次交换 $A$ 的两个区间和相等的不交区间，判断是否可以将 $A$ 变成 $B$。

交换不改变 $1$ 的数量，若 $1$ 的数量不等就肯定无解。

若 $A$ 只有一个 $1$，则只能换 $0$，所以 $1$ 在首尾时 $A$ 无法改变，否则可以通过换 $0$ 变成任意序列。

若 $A$ 中不止一个 $1$，则可通过交换 $1$ 和 $01$、$1$ 和 $10$ 改变 $1$ 的位置，另外两个 $1$ 之间的 $0$ 可和任意个 $0$ 交换达到要求数量，所以此时序列可随便换。

综上，当且仅当两序列和不等或只有一个在首尾的 $1$ 且两序列不等时无解。

---

### 题解 6：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2025-08-09 11:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kf0e9kid

为什么 ARC div2 的 B 会放这样的诈骗思维题，虽然十分有趣？？~~（卡了我 4 发罚时）~~

首先发现这道题没法采用任何无脑暴力模拟，于是我们猜测这应该是道有一定构造思想的思维题。注意到交换条件为区间和相等，且序列只包含 $0$ 和 $1$，很容易想到的基本交换即在 $1,01,10$ 三个子数组间交换。

接下来我们用这种交换分析可行性——
1. 当两序列中 $1$ 数量不等一定无解，当两序列初始就相同一定有解，结束分析；
2. 当序列中 $1$ 的个数不小于 $2$ 时，手搓几个数据发现，这样一定有解（可以感性证明，$0$ 可以被调到任意位置）；
3. 当序列中 $1$ 的个数为 $1$ 时，看似以上基本交换无法进行，**然而**我们还可以将 $0$ 和若干个 $0$ 组成的子数组交换！显然当 $1$ 在序列开头或末尾时无法交换或交换得到，其余情况均有解。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[200010],b[200010];
int main()
{int t;cin>>t;
 while(t--)
 {cin>>n;
  int cnta=0,cntb=0;
  for(int i=1;i<=n;i++)
  {cin>>a[i];cnta+=a[i];}
  for(int i=1;i<=n;i++)
  {cin>>b[i];cntb+=b[i];}
  if(cnta!=cntb)
  cout<<"No\n";
  else if(cnta==1)
  {if((a[1]==1&&b[1]==1)||(a[n]==1&&b[n]==1)||(a[1]==0&&a[n]==0&&b[1]==0&&b[n]==0)) cout<<"Yes\n";
   else
   cout<<"No\n";
  }
  else
  cout<<"Yes\n";
 }
}

---

### 题解 7：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：lzdll（UID 925129）
- 发布时间：2025-08-07 22:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vjin0gix

依然诈骗题。

## 先说结论

首先比较总和是否相同，不相同显然不行。如果总和相同，再比较 $1$ 的个数，如果个数大于一，则一定可以。如果 $1$ 只有一个，如果 $A$ 和 $B$ 的 $1$ 都不在首尾也行。如果有在首尾的，我们判断 $A$ 和 $B$ 是否相同，如果相同就是可以，否则不行。

一眼看上去好玄学啊。

## 证明

操作不改变 $1$ 的个数，所以总和不同一定不行。

然后是 $1$ 的个数大于一的情况，这一步的分析比较关键。

首先，我们一定可以通过若干次操作把 $A$ 序列中所有的 $1$ 挪到最前面。具体地，我们每次找到第一个前面有 $0$ 的 $1$，然后从他后边再找个 $1$，交换他们两个，这样那一串 $0$ 就被换到后边去了。使用这种方法一直操作即可。

然后我们考虑如何把这串数变成 $B$，我们每次看 $B$ 需要多少个 $0$，然后把当前这个 $1$ 和最后一个 $1$ 交换，这样最后一个 $1$ 就可以把需要的 $0$ 换到前面去了。如果 $B$ 最前面就是 $0$ 的话也很简单，我们只需要先交换最后的两个 $1$，把需要的 $0$ 都换到最后一个 $1$ 的前面，然后把第一个 $1$ 和最后一个 $1$ 和前面的 $0$ 交换，这样 $0$ 就到最开头了。

但请注意，以上所有操作都是建立在“至少有两个 $1$”
的前提下的。如果只有一个 $1$，我们只能换 $0$。如果 $1$ 不在首尾，我们可以随意改变 $1$ 在 $A$ 中的位置（通过换 $0$ 的方式）。如果 $1$ 出现在了首尾，那么就完全不能操作了，这个时候只有初始的 $A=B$ 时，才会相等。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=200005;
int T,n,a[N],b[N];
bool check() {
	cin>>n;
	int suma=0,sumb=0;
	for(int i=1; i<=n; ++i) {
		cin>>a[i];
		suma+=a[i];
	}
	for(int i=1; i<=n; ++i) {
		cin>>b[i];
		sumb+=b[i];
	}
	if(suma!=sumb)return 0;
	if(suma>=2)return 1;
	if(a[1]==0&&b[1]==0&&a[n]==0&&b[n]==0)return 1;
	if((a[1]==1&&b[1]==1)||(a[n]==1&&b[n]==1))return 1;
	return 0;
}
signed main() {
	cin>>T;
	while(T--) {
		if(check()) cout<<"Yes\n";
		else cout<<"No\n";
	}
	return 0;
}



```

---

### 题解 8：[ARC203B] Swap If Equal Sum 题解

- 作者：ToBeDetermined（UID 725640）
- 发布时间：2025-08-03 23:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jy74hc4k

首先，必要条件是两个序列的和相同。

容易发现，操作是可逆的。所以考虑将 $a$ 和 $b$ 变为一种相对规则的形式，比如单调。由于单调不降与单调递增是对称的，所以接下来讨论单调不降。

现在的问题是，能否将一个序列通过若干次操作变为单调不降的。考虑简化操作，变成：

- 交换 ``0`` 与 ``0 0``
- （或）交换 ``0 1`` 与 ``1``
- （或）交换 ``1 0`` 与 ``1``

注意到，当序列之和（即 $1$ 的数量）$\ge 2$ 时，我们一定可以把所有的 $0$ 放在序列开头处，从而形成单调不降的序列。具体过程可以手模一下，这里不再展开。

另外，当序列之和 $= 0$ 时显然有解。所以接下来单独讨论序列之和 $= 1$ 的情况。即此时序列中有且仅有一个 $1$。

根据 $1$ 的位置分类讨论。发现，当 $1$ 的位置 $\in (1, n)$ 时，我们可以通过一些操作将它放置到区间 $(1, n)$ 中的任意一个位置；当 $1$ 的位置是 $1$ 或 $n$ 时，那么我们无法改变它的位置。也就是说，当 $a$ 或 $b$ 中的 $1$ 在位置 $1$ 或 $n$ 时，当且仅当两个序列相等时才有解；其它情况下均有解。

代码是好写的，所以这里就不放了。

---

### 题解 9：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-08-06 15:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1u7816ng

纯粹的手玩题，不知道为什么能有水色的难度。

本人首先手玩的是 $2$ 个 $1$ 和 $1$ 个 $0$ 的情况。

比如说：$(1,1,0)$ 可以把区间 $[1,1]$ 和区间 $[2,3]$ 互换得到 $(1,0,1)$，再把区间 $[1,1]$ 和区间 $[2,3]$ 互换得到 $(0,1,1)$，就有了所有的情况。

通过更多的手玩，我们发现**在有 $\ge 2$ 个 $1$ 时，可以把序列随意交换。**

接下来考虑只有 $1$ 个 $1$ 的情况。

$[1,0,0,0]$ 是不能进行任何操作的，但是 $[0,1,0,0]$ 可以，因为可以把 $[1,1]$ 和 $[3,4]$ 两段区间交换得到 $[0,0,1,0]$，进行以上交换可以把 $1$ 从任意**非最左非最右**位置交换至任意**非最左非最右**位置。

时间复杂度线性。

---

### 题解 10：AT_arc203_b [ARC203B] Swap If Equal Sum 题解

- 作者：linjunye（UID 745970）
- 发布时间：2025-08-10 14:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vrlr7gnc

很有趣的题目。

首先有一个无解的情况很好判断：$A$ 中 $1$ 的数量和 $B$ 中的不同。

接下来分析性质。经过若干次手玩后，我们发现让 $\{1,0\}$ 和 $\{1\}$ 交换似乎很有性质。仔细观察可以发现，这样的交换等价于将 $1$ 往左或者往右调。

所以我们总是可以把 $A$ 变成 $B$。

但是这样的操作需要两个 $1$，如果只有一个 $1$ 怎么办呢？

此时我们发现，我们可以通过交换 $\{0,0\}$ 和 $\{0\}$，使我们的 $1$ 移动。

我们发现，如果 $1$ 在边界上，它是不能移动的。同理，这个 $1$ 也不能移动到边界上。

所以，如果 $A$ 上面的 $1$ 在边界上（$B$ 上面的同理），就不能将 $A$ 变成 $B$。

当然，要特判掉 $A$ 数组和 $B$ 数组本来就相同的情况。

知道这些后，代码还是不难写的。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1000010;
const int mod=998244353;
const int INF=0xc0c0c0c0c0c0c0c0;
int n,m;
int a[N],b[N];
void solve(){
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=1;i<=n;i++)cin>>b[i];
	int s=0;
	for(int i=1;i<=n;i++)s+=a[i];
	for(int i=1;i<=n;i++)s-=b[i];
	if(s){//1数量不相同
		cout<<"No\n";
		return;
	}
	int fl=1;
	int cnt=0;
	for(int i=1;i<=n;i++){
		if(a[i]!=b[i]){
			fl=0;
		}
		cnt+=a[i];
	}
	if(fl==1){//本身相同
		cout<<"Yes\n";
		return;
	}
	if(cnt==1){//仅有1个'1'
		int tot=0;
		for(int i=2;i<n;i++){
			if(b[i]==1){
				tot++;
			}
			if(a[i]==1){
				tot++;
			}
		}
		if(tot==2)cout<<"Yes\n";//都不在边界上
		else cout<<"No\n";
		return;
	}
	else cout<<"Yes\n";//多个'1'
	return;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int T=1;
	cin>>T;
	while(T--)solve();
	return 0;
}
/*

*/
```

---

### 题解 11：AT_arc203_b [ARC203B] Swap If Equal Sum 题解

- 作者：aaa_Pigeon（UID 487383）
- 发布时间：2025-08-07 22:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1s9zy8ec

[链接](https://www.luogu.com.cn/problem/AT_arc203_b)

首先，若 $ A = B $，显然有解。若 $ \sum_{i = 1}^n A_i \neq \sum_{i = 1}^n B_i $，由于操作并不会改变 $ 0 $ 和 $ 1 $ 的数量，所以显然无解。下面考虑其它情况。

若 $ \sum_{i = 1}^n A_i \geq 2 $，即 $ A $ 中至少有两个 $ 1 $，那么我们可以重复以下两种操作：

- 若存在 $ \{ 1, 0 \} $ 和 $ \{ 1 \} $ 满足 $ \{ 1, 0 \} $ 在 $ \{ 1 \} $ 的左边，则交换它们。

- 若存在 $ \{ 1 \} $ 和 $ \{ 0, 1 \} $ 满足 $ \{ 1 \} $ 在 $ \{ 0, 1 \} $ 右边，则交换它们。

可以发现，每次操作都会让 $ A $ 中的 $ 1 $ 越来越靠右，所有最终 $ A $ 会变成 $ \{ 1, 1, \cdots, 1, 0, 0, \cdots, 0 \} $。同理，$ B $ 也可以通过变成 $ \{ 1, 1, \cdots, 1, 0, 0, \cdots, 0 \} $。

而容易发现，如果我们能让一个序列 $ A $ 通过某种方式变成 $ B $，那我们肯定能通过反正操作从 $ B $ 变成 $ A $。

那么我们就能从 $ A $ 变成 $ \{ 1, 1, \cdots, 1, 0, 0, \cdots, 0 \} $ 再变成 $ B $。

然后我们再来看 $ \sum_{i = 1}^n A_i = 1 $ 的情况，这时候如果 $ A $ 的边界或者 $ B $ 的边界为 $ 1 $，显然这个 $ 1 $ 会一直不变，并且其它情况也不能通过操作变为边界有 $ 1 $ 的情况。

如果边界没有 $ 1 $ 呢，则可以一直挪动 $ 0 $ 使得 $ A $ 变为 $ B $。

代码很好写

```cpp
#include <bits/stdc++.h>
#define Code using
#define by namespace
#define zzx std
Code by zzx;

int T, n;
int a[200010], b[200010];

void work() {
    cin >> n;
    for(int i = 1; i <= n; ++i) cin >> a[i];
    for(int i = 1; i <= n; ++i) cin >> b[i];
    int sum1 = 0, sum2 = 0, flag = 1;
    for(int i = 1; i <= n; ++i) {
        sum1 += a[i]; sum2 += b[i];
        if(a[i] != b[i]) flag = 0;
    }
    if(sum1 != sum2) {
        cout << "No" << '\n'; return;
    }
    if(flag) {
        cout << "Yes" << '\n'; return;
    }
    if(sum1 >= 2) {
        cout << "Yes" << '\n'; return;
    }
    if(a[1] || a[n] || b[1] || b[n]) {
        cout << "No" << '\n'; return;
    }
    cout << "Yes" << '\n';
}

int main() {
    cin >> T;
    while(T--) work();
    return 0;
}
```

---

### 题解 12：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：xhabc66（UID 718740）
- 发布时间：2025-08-07 18:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sjam7iqi

豪提。

第一眼看是神秘题目，但是发现 $0\le A_i,B_i \le 1$，于是一个性质就变得很有用：
- 若 `1` 的个数不相等，则无解。（这是显然的，所以后文中默认 $A,B$ `1` 的个数相等。
- **对于任意全为 `0` 的区间，我们可以任意改变其长度**。

显然，数列中只有 `0`、`1`、两种数，把 `0` 归位后 `1` 也对了。

但是这样不够。我们无法创建新的 `0` 区间。

这时我们发现，无法创建 `0` 区间的原因是在 `1` 区间里没有和为 `0` 的子区间（由于长度非 $0$）。于是考虑加一个 `1`。

一个 `0` 区间旁边必然有 `1`，否则该序列就全为 `0`，不需要修改了。所以可以直接让交界处的 `1 0` 和区间内的 `1` 交换，就可以创建区间了。

那么可以得到一个“通法”：
1. 将所有 `0` 聚在一起；
2. 依据目标序列创建 `0` 区间；
3. 改变 `0` 区间长度。

这样看上去就全部有解了。但事实并非如此。

在步骤 2 中，创建 `0` 区间有一种情况没有考虑到：**`1` 在一端**。不难发现左端右端的情况是镜像的。我们按左端讨论。

这可以分为两种情况：
- 有多个 `1` 区间。此时可以从别的 `1` 区间交界处调出一个 `0 1` 与端点的 `1` 交换。
- 只有端点处一个 `1` 区间。此时没有 `0 1` 与其交换。
  - 首先手玩发现若该 `1` 区间长度为 $1$，则无论如何也无法完成：这个 `1` 没有其它的 `1` 可交换，也只有 $1$ 个 `0` 区间。
  - 尝试手玩长度 $>1$ 的情况，发现可以在内部创建 `0` 区间以将其变成有多个 `1` 区间的情况。

于是，只有一种情况无解：
- 目标串要求边界处为 `0` 但初始串有且仅有在该边界处为 `1`。

再加上显然的 `1` 的个数不同的无解情况，这题就做完了。

---

### 题解 13：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-08-06 15:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o05fnooz

$A\rightarrow B$  有点难做，因此套路的想要 $A,B$ 都到达最小值然后判断是不是相等。对于 $A$ 做这个算法即可，$B$ 一样：

- 现在 $0\sim i-1$ 都是 $0$，目标把 $i$ 从 $1$ 变成 $0$。

- 找到一个 $i+1$ 往后的 $0$，如果没有 $0$吗，说明已经是 `00...0011...11` 的形式，结束。否则可以找到一个 $0$。

- 如果能找到 $0$ 使得后面是 $1$，直接交换，归纳到子问题。

- 否则只能是前面有 $1$ 的。如果前面的 $1$ 不是 $i$，可以先交换，交换后出现一个上面的情况。因此也是可以归纳下去的。

- 如果前面的 $1$  只能是 $i$，说明 $A$ 中只有一个 $1$。

那么对于 $1$  的个数 $\ge 2$ 已经做完了。考虑只有一个的问题。

发现相同的边角是可以的，不同的边角是不行的，只有一个是边角是不行的，两个都不是边角是可以的。

---

### 题解 14：题解：AT_arc203_b [ARC203B] Swap If Equal Sum

- 作者：Binah_cyc（UID 760171）
- 发布时间：2025-08-06 09:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6jb4aujr

一道十分有趣的题，建议自己想出来而不是看题解，因为看题解之后就会失去它绝大部分的快乐。

首先先判断是否相等，再判断最终能否到达相等的局面，这是平凡的。

我们需要发现一个十分有趣的交换方式：一个区间单取一个 $1$，另一个区间取一个 $1$ 和它前面或后面的连续的一段 $0$。这个操作能让你在两个 $1$ 之间随便移动 $0$。所以只要有两个 $1$ 就能轻松转换。

随后我们考虑只有一个 $1$ 的情况。现在我们只有一个 $1$，不能再使用上面的那个把戏了。没关系，我们还能再发现新的交换方式。

我们可以令一个区间单取一个 $0$，另一个区间取任意个 $0$。这种操作可以将任意个 $0$ 移动到另一个有 $0$ 的位置。所以，只要这个恼人的 $1$ 不在序列的开头或结尾，那我们就能将一侧的 $0$ 移动到另一侧使得两侧的 $0$ 数量相等。

代码就是把这个照着写一遍。

```
// Problem: B - Swap If Equal Sum
// Contest: AtCoder - AtCoder Regular Contest 203 (Div. 2)
// URL: https://atcoder.jp/contests/arc203/tasks/arc203_b
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include<bits/stdc++.h>
using namespace std;
#define int long long
#define itn int
bool startmb;
constexpr int N=2e5+5;
int _,n,sum,a[N],b[N];
bool endmb;
main()
{
	cin.tie(0)->sync_with_stdio(false);
	cin>>_;
	while(_--)
	{
		cin>>n;
		int suma=0,sumb=0;
		for(int i=1;i<=n;i++) cin>>a[i],suma+=a[i];
		for(int i=1;i<=n;i++) cin>>b[i],sumb+=b[i];
		bool flag=1;
		for(int i=1;i<=n;i++) if(a[i]!=b[i]) flag=0;
		if(flag==1) cout<<"Yes\n";//不需要交换
		else if(suma==sumb)
		{
			if(suma>=2) cout<<"Yes\n";//1的个数大于等于2
			else
			{
				bool flag=1;
				for(int i=1;i<=n;i++) if(a[i]==1) if(i==1||i==n) flag=0;
				for(int i=1;i<=n;i++) if(b[i]==1) if(i==1||i==n) flag=0;
				//判断1的位置
				if(flag) cout<<"Yes\n";
				else cout<<"No\n";
			}
		}
		else cout<<"No\n";//无法相同
	}
	return 0;
}
```

---

