# AT_abc172_f [ABC172F] Unfair Nim

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc172_f

## 题目描述

有 $N$ 堆石子，第 $i$ 堆有 $A_i$ 个石子。

青木君和高桥君打算用这些石子玩如下游戏：

- 从青木君开始，轮流进行如下操作：
  - 操作：选择一堆石子，从中取走至少 $1$ 个石子。
- 不能进行操作的一方判负。

在双方都采取最优策略的情况下，游戏的胜负仅由初始每堆石子的数量决定。

高桥君希望在游戏开始前，将第 $1$ 堆中的 $0$ 个以上且少于 $A_1$ 个石子移动到第 $2$ 堆，使得作为后手的高桥君能够必胜。

如果可以做到，请输出需要移动的最小石子数；否则输出 $-1$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出需要移动的最小石子数。如果无法做到，则输出 $-1$。

## 样例

### 样例输入 #1

```text
2
5 3
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
2
3 5
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
3
1 1 2
```

### 样例输出 #3

```text
-1
```

### 样例输入 #4

```text
8
10 9 8 7 6 5 4 3
```

### 样例输出 #4

```text
3
```

### 样例输入 #5

```text
3
4294967297 8589934593 12884901890
```

### 样例输出 #5

```text
1
```

## 提示

### 限制条件

- $2 \leq N \leq 300$
- $1 \leq A_i \leq 10^{12}$

### 样例解释 1

如果不移动石子，青木君可以先从第 $1$ 堆取走 $2$ 个石子，无论高桥君之后如何操作，都会输。如果在游戏开始前从第 $1$ 堆移动 $1$ 个石子到第 $2$ 堆，使得两堆分别为 $4,4$，那么高桥君可以通过合理操作必胜。

### 样例解释 2

不能将石子从第 $2$ 堆移动到第 $1$ 堆。

### 样例解释 3

不能将第 $1$ 堆的所有石子都移动走。

### 样例解释 5

请注意防止溢出。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：AT_abc172_f Unfair Nim

- 作者：Fan_sheng（UID 148226）
- 发布时间：2023-02-24 19:15
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/cfaoyo6c

写一个简单一点的贪心做法。

前面的转化都很显然了，不会的可以参考其他题解。

现在相当于要解决这个问题：求最大的 $A$，使得

$$
\left\{
\begin{aligned}
A+B&=a_1+a_2\\
A\ \text{xor}\ B&=\text{xor}_{i=3}^na_i\\
0<A&\le a_1
\end{aligned}
\right.
$$

考虑贪心：初始令 $A,B$ 等于 $0$。从最高位开始，$A\ \text{xor}\ B$ 的第 $i$ 位为 $1$，如果 $A+2^i\le a_1$，令 $A+=2^i$，否则 $B+=2^i$。

这里有一个严重漏洞，就是 $A\ \text{xor}\ B$ 的第 $i$ 位为 $0$，应该怎么填？无论是选择都填 $1$ 还是都填 $0$，你无法保证 $A+B=a_1+a_2$。

那么我们考虑结论：

$$
A\ \text{xor}\ B=A+B-2(A\ \text{and}\ B)
$$

因为当 $A,B$ 某一位都为 $1$，异或会消成 $0$，而其他情况相当于普通加法。

我们可以直接算出 $A\ \text{and}\ B$ 的值，这样就确定了哪些位置都填 $1$，可以直接套用之前的贪心解决。

算出最大的 $A$ 后，再倒回来判断所有无解情况即可。

Code

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int n;
ll a[303];
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++)scanf("%lld",&a[i]);
	ll targ=0;
	for(int i=3;i<=n;i++)targ^=a[i];
	ll C=(a[1]+a[2]-targ)/2,A=C,B=C;
	for(int i=42;i>=0;i--)if((targ>>i)&1){
		if(A+(1ll<<i)<=a[1])A+=(1ll<<i);
		else B+=(1ll<<i);
	}
	if(A>a[1]||B<a[2]||(A^B)!=targ||!A||A+B!=a[1]+a[2])puts("-1"),exit(0);
	printf("%lld",a[1]-A);return 0;
}
```

---

### 题解 2：题解：AT_abc172_f [ABC172F] Unfair Nim

- 作者：liyao2025（UID 975044）
- 发布时间：2025-12-11 12:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ew96s5tr

# 题意
有 $n$ 堆石子，两人轮流在任意一堆石子中取任意多个。现在你从第 $1$ 堆石子中取出一些，放到第 $2$ 堆，使得后手必胜，求取出最少的石子数。
# 思路
很经典的 [Nim](https://oi-wiki.org/math/game-theory/impartial-game/#nim-%E6%B8%B8%E6%88%8F) 博弈论问题，这个问题的性质就是当 $a_1 \oplus a_2 \oplus a_3 \oplus \dots \oplus a_n = 0$ 时，后手处于必赢态。转换一下本题就是求解最小的 $ans$ 使得 $(a_1−ans)  \oplus (a_2+ans) \oplus a_3 \dots \oplus a_n = 0$。

令 $A = a_1 − ans$，$B = a_2 + ans$。易得

$
\begin{cases}
A \oplus B = a_3 \oplus \dots \oplus a_n = y \\
A + B = a_1 + a_2 = x \\
\end{cases}
$

代入恒等式 $a + b = a \oplus b + 2(a \& b)$，可得 
$
\begin{cases}
A \oplus B = y \\
A \& B = \frac{x-y}{2} \\
\end{cases}
$

令：$X = \frac{x - y}{2}$，$\quad Y = y$。

- $x = A + B = a_1 + a_2$（前两堆石子的总和，石子从第一堆移到第二堆，总和不变）；
- $y = A \oplus B = \bigoplus_{i=3}^n a_i$（其余堆石子的异或和，目标是让整体异或和为0）。


从变量定义可直接得出**无解的条件**，若满足以下任一情况，直接输出 $\boldsymbol{-1}$：
1. $x < y$：因为 $X = \frac{x - y}{2}$ 必须是非负整数，$x<y$ 会导致 $X$ 为负数，不符合位运算的非负性约束；
2. $(x - y) \% 2 \neq 0$：因为 $X$ 必须是整数，$x-y$ 需为偶数才能保证分式结果为整数。


我们用 $X_i、Y_i、A_i、B_i$ 分别表示 $X、Y、A、B$ 的**第 $i$ 位二进制数**（$i$ 从 $0$ 开始，最低位为第 $0$ 位）。

$A$ 的最小值为 $X$（即 $A_{min} = X$），这是由 $A \& B = X$ 的位运算约束决定的：$X$ 的二进制位是 $A$ 和 $B$ 共同为 $1$ 的位，因此 $A$ 至少要包含 $X$ 的所有为 $1$ 的位，不能比 $X$ 更小。

对每一位 $i$，根据 $X_i$ 和 $Y_i$ 的取值，分四种情况讨论 $A_i$ 和 $B_i$ 的可能值，以及对 $A$ 大小的影响：

| $X_i$（$X$ 的第 $i$ 位） | $Y_i$（$Y$ 的第 $i$ 位） | $A_i$ 和 $B_i$ 的取值 | 对 $A$ 处理方式 |
|-----------------------|-----------------------|------------------------|-----------------------|
| $1$                   | $1$                   | 无解（逻辑矛盾）| 直接输出 $\boldsymbol{-1}$。原因：$X_i=1$ 说明 $A_i=B_i=1$，此时 $Y_i=A_i\oplus B_i=0$，与 $Y_i=1$ 矛盾 |
| $1$                   | $0$                   | $A_i=1$，$B_i=0$ 或 $A_i=0$，$B_i=1$ | 为使 $A$ 尽可能大，若 $A + 2^i < a_1$（第 $i$ 位权值为 $2^i$），则取 $A_i=1$ |
| $0$                   | $1$                   | $A_i=1$，$B_i=0$ 或 $A_i=0$，$B_i=1$ | 此情况下 $A_i\&B_i=0$ 且 $A_i\oplus B_i=1$，符合约束。为增大$A$，优先取 $A_i=1$（需满足 $A + 2^i < a_1$） |
| $0$                   | $0$                   | $A_i=0$，$B_i=0$          | $A$ 的该位为 $0$，整体值无变化 |
:::info[代码]
```
#include<bits/stdc++.h>
using namespace std;
#define LL long long
int n;              
LL a,b,sum,Xor,And,ans;
bool flag;
int main()
{
	scanf("%d",&n);
	scanf("%lld%lld",&a,&b);
	sum = a + b;    
	
	for(int i=3;i<=n;i++)
	{
		LL x;
		scanf("%lld",&x);
		Xor ^= x;
	}
	
	// sum < Xor 或 (sum-Xor)为奇数（无法整除2）
	if(sum < Xor || (sum - Xor) % 2 != 0) flag = true;
	And = sum - Xor >> 1;  // 等价于(sum - Xor)/2，即A&B的值
	ans = And;             // 初始化A为最小值And（A的初始值为A&B的结果）
	
	for(int i=60;i>=0;i--)
	{
		int xx = (And >> i) & 1LL; // And的第i位
		int yy = (Xor >> i) & 1LL; // Xor的第i位
		
		// 若And和Xor的某一位都为1，矛盾无解（A&B=1则A^B必为0）
		if(xx && yy)
		{
			flag = true;
			break;
		}
		
		// 若And第i位为0、Xor第i位为1，尝试让A的第i位为1（增大A），且保证A<=a1
		if(!xx && yy && ((ans | (1LL << i)) <= a))
		{
			ans |= (1LL << i);
		}
	}
	
	// 无解情况：ans为0（A=0则ans=a1超出范围）、ans>a1
	if(!ans || ans > a || flag) puts("-1");
	else printf("%lld\n",a - ans);
	return 0;
}
```
:::

---

### 题解 3：ABC172F 题解

- 作者：2018ljw（UID 128606）
- 发布时间：2023-01-22 21:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ucffv4dy

非常有趣的小构造。

首先根据 nim 规则可知，后手必胜当且仅当每堆石子数异或和为 $0$。

由于只有前两堆会变，我们直接预处理出后 $n-2$ 堆石子异或和，记为 $p$。

关注到前两堆无论怎么倒腾石子总和是不变的，记为 $q=a_1+a_2$。

那么我们的任务相当于构造一组 $(x,y)$，满足：

$$
\begin{cases}x\;\operatorname{bitxor}\;y=p\\x+y=q\\1\le x\le a_1\end{cases}
$$

在此基础上，我们需要最大化 $x$。

首先处理最麻烦的：异或。令 $x=p$，$y=0$。

将 $x$，$y$ 拆成二进制，对每一位考虑：

1. 若第 $i$ 位构成为 $(1,0)$，我们可以将其变成 $(0,1)$，和不变。
2. 若第 $i$ 位构成为 $(0,0)$，我们可以将其变成 $(1,1)$，和加上 $2^{i+1}$。

那么就很明显了。若 $p>q$ 直接无解，否则记 $\Delta_1=q-p$，若 $\Delta_1$ 二进制第 $i$ 位为 $1$，那么把 $x,y$ 的 $i-1$ 位都变成 $1$。如果这一位不存在，或者 $x$ 这一位已经是 $1$，那么无解。

至此，我们的 $(x,y)$ 已经满足前两个条件了。不难发现，我们构造的 $x$ 是此时所有满足条件一二的点对中，最大的一个。那么如果 $x\le a_1$，直接输出即可。

否则记 $\Delta_2=x-a_1$，这时候我们就要利用第一条性质了。

记录所有的 $(1,0)$ 位，对第 $i$ 位操作的话 $x$ 会减少 $2^i$，我们的目标，就是从这些 $2^i$ 中选出一些数，使其和 $\ge \Delta_2$ 且最小。

大冤种可以考虑转成二进制后二分跑数位 dp，我们考虑更优的解法。

关注到二进制每一位要么是 $0$ 要么是 $1$，从高往低考虑每一位：

1. 可填 $0/1$，$\Delta_2$ 对应位为 $1$；或可填 $0$，对应位为 $0$：这一位没得选，直接填上。
2. 可填 $0/1$，$\Delta_2$ 对应位为 $0$：存在一种可行方案，即这一位填 $1$，后面全填 $0$。
3. 可填 $0$，$\Delta_2$ 对应位为 $1$：不管怎么填都只会小于后者，不再考虑后面。

换而言之，我们要找到一个位置，使得这个位置满足条件 $2$，并且前面位置填的数和 $\Delta_2$ 完全一致。

为了最小化，这个位置自然越小越好，枚举即可。

如此，我们就构造出了解。需要注意若最后的 $x\le 0$ 或找不到合法位置，依旧无解。

```cpp
#include<cstdio>
bool p[41];
int main(){
	int n,i;
	long long xr=0,sm=0,a1;
	scanf("%d",&n);
	for(i=1;i<=n;i++){
		long long x;
		scanf("%lld",&x);
		if(i<=2)sm+=x;
		else xr^=x;
		if(i==1)a1=x;
	}
	if(xr>sm)return printf("-1"),0;
	long long dlt=sm-xr,x=xr,y=0;
	for(i=0;i<=40;i++){
		if(!(dlt&(1ll<<i)))continue;
		if(!i||(x&(1ll<<i-1)))return printf("-1"),0;
		y|=1ll<<i-1;
	}
	x|=y;
	if(x<=a1)return printf("%lld",a1-x),0;
	for(i=0;i<=40;i++){
		if(!(x&(1ll<<i)))continue;
		if(y&(1ll<<i))continue;
		p[i]=1;
	}
	dlt=x-a1;
	long long res=-1,sum=0;
	for(i=40;i>=0;i--){
		bool p1=p[i],p2=dlt&(1ll<<i);
		if(!p1&&p2)break;
		else if(!p1&&!p2)continue;
		else if(!p2)res=sum+(1ll<<i);
		else sum+=1ll<<i;
	}
	x-=res;
	if(x<=0||x>a1)printf("-1");
	else printf("%lld",a1-x);
}
```

---

### 题解 4：ABC172F

- 作者：CarroT5656（UID 607102）
- 发布时间：2023-10-07 14:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5zq4wtwm

**题目大意**

有 $n$ 堆石子。两个人轮流在任意一堆石子中取任意多个。	

让你从第 $1$ 堆石子中取出一些，放到第 $2$ 堆，使得后手必胜。

最小化这个答案。

**解法分析**

一个经典的博弈问题，当 $\bigoplus a_i=0$ 时，后手必胜。

即让你找到一个 $(x,y)$，满足：

* $x+y=a_1+a_2$

* $0< x\le a_1$

* $x\oplus y= \bigoplus_{i=3}^n a_i$

在此基础上，要让 $x$ 尽可能大。

显然 $\bigoplus_{i=3}^n a_i$ 的值是可以提前算出来的。

考虑到异或实际上就是不进位的二进制加法，那么有 $x\oplus y=x+y-2(x\ \text{and}\ y)$。

然后观察上面的式子，$x\oplus y$ 和 $x+y$ 都是已知的，那么就可以知道 $x\ \text{and}\ y$ 的值。

由异或和按位与的性质可以知道，$x\ \text{and}\ y$ 中为 $1$ 的位，$x$ 和 $y$ 的那一位都为 $1$；$x \oplus y$ 为 $1$ 的位，$x$ 和 $y$ 中恰好一个那一位为 $1$。

你同时还要满足 $x$ 尽可能大且 $x\le a_1$。所以就在 $x\le a_1$ 的情况下，尽可能地选择较高的位，并将那一位变为 $1$。

时间复杂度 $O(n+\log w)$。

**Code**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define N 305
#define db double
#define pb push_back
#define F first
#define S second
typedef pair<ll,ll> pll;
void Max(ll &x,ll y){if(y>x) x=y;}
void Min(ll &x,ll y){if(y<x) x=y;}
ll n,a[N],p,q,r,ans1,ans2;
int main(){
	scanf("%lld",&n);
	for(ll i=1;i<=n;i++) scanf("%lld",&a[i]);
	for(ll i=3;i<=n;i++) p^=a[i];
	q=a[1]+a[2];
	r=(q-p)/2;
	ans1=ans2=r;
	for(ll i=42;i>=0;i--){
		if((p>>i)&1ll){
			if(ans1+(1ll<<i)<=a[1]) ans1+=(1ll<<i);
			else ans2+=(1ll<<i);
		}
	}
	if(ans1+ans2==q&&(ans1^ans2)==p&&ans1>0&&ans1<=a[1]&&ans2>=a[2]) printf("%lld\n",a[1]-ans1);
	else printf("-1\n");
	return 0;
}
```

---

