# AT_abc169_e [ABC169E] Count Median

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc169_e

## 题目描述

有 $N$ 个整数 $X_1, X_2, X_3,\cdots,X_N $，满足 $A_i \le X_i \le B_i$。

求 $X_1，X_2,\cdots,X_N$ 的中位数可能的不同值的数量。

## 输入格式

输入以以下格式从标准输入提供：  
> $N$  
> $A_1$  $B_1$  
> $A_2$  $B_2$  
> :  
> $A_N$  $B_N$

## 输出格式

一行一个整数，代表可能的不同中位数取值。

Translated by @[immccn123](https://www.luogu.com.cn/user/385633).

## 样例

### 样例输入 #1

```text
2
1 2
2 3
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
3
100 100
10 10000
1 1000000000
```

### 样例输出 #2

```text
9991
```

## 提示

#### 样例解释#1  

- 如果 $X_1 = 1$ 且 $X_2 = 2$,则中位数为 $\frac{3}{2}$  
- 如果 $X_1 = 1$ 且 $X_2 = 3$,则中位数为 $2$  
- 如果 $X_1 = 2$ 且 $X_2 = 2$,则中位数为 $2$
- 如果 $X_1 = 2$ 且 $X_2 = 3$,则中位数为 $\frac{5}{2}$

因此，最终的中位数可以取以下三个值：$\frac{3}{2},2$ 和 $\frac{5}{2}$  

#### 提示：  

$X_1, X_2, \cdots, X_N$的中位数定义如下：设$x_1, x_2, \cdots, x_N$ 是将 $X_1, X_2, \cdots, X_N$ 按升序排序的结果。

- 如果 $N$ 为奇数，中位数为 $x_{(N+1)/2}$;  

- 如果 $N$ 为偶数，中位数为 $(x_{N/2} + x_{N/2+1}) / 2$.  

#### 约束条件  

- $2 \le N \le 2 \times 10^5$
- $1 \le A_i \le B_i \le 10^9 $
- 所有的值均为整数

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：[ABC169E] Count Median 题解

- 作者：FL_sleake（UID 368791）
- 发布时间：2023-11-21 15:20
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/vj84diai

### 题意简述

有 $N$ 个整数 $X_1, X_2, X_3,\cdots,X_N $，满足 $A_i \le X_i \le B_i$。

求 $X_1,X_2,\cdots,X_N$ 的中位数可能的不同值的数量。

### 解题思路

看到一些题解的 $N$ 为偶数时输出：

$$B_{n/2+1}+B_{n/2}-(A_{n/2+1}+A_{n/2})+1$$

有点懵，自己推了一下，估计是我脑回路和正常人不太一样吧。

当所有的 $X_i=A_i$ 时，中位数能取到最小值，我们设最小值为 $ans_1$。同理，所有 $X_i=B_i$ 时，中位数能取到最大值，我们设最大值为 $ans_2$。于是我们就确定了中位数的取值范围。后续的讨论默认已将 $A,B$ 排序。

$N$ 为奇数时，中位数一定是一个整数。而且我们可以通过调节 $X_i$，使得中位数变为 $ans_1$ 到 $ans_2$ 中的任意一个整数。所以此时答案为 $ans_1-ans_2+1$，其中 $ans_1=A_{n/2+1}$，$ans_2=B_{n/2+1}$。接下来重点说说偶数的情况。

$N$ 为偶数时，中位数可以是一个整数，也可以是一个整数加上 $0.5$。所以此时的中位数为介于 $ans_1$ 到 $ans_2$ 之间的，且为整数或者整数加上 $0.5$ 的数。我们来推一下式子（偶数情况下）。

根据 $ans_1$ 和 $ans_2$ 的定义，我们有：

$$ans_1= \frac{A_{n/2+1}+A_{n/2}}{2}$$

$$ans_2= \frac{B_{n/2+1}+B_{n/2}}{2}$$

最终答案就相当于一个公差为 $0.5$ 的等差数列介于 $ans_1$ 和 $ans_2$ 之间的项数，即：

$$ans= \frac{(ans_2-ans_1)}{0.5} +1=(ans_2-ans_1)\times2+1$$

然后把括号拆开，将 $ans_1,ans_2$ 代入，再移项，就得到了开头所说的：

$$ans=B_{n/2+1}+B_{n/2}-(A_{n/2+1}+A_{n/2})+1$$

### 代码示例

```cpp
#include<bits/stdc++.h>
using namespace std; 
#define int long long
int n,a[200010],b[200010]; 
signed main() {
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i]>>b[i];
	sort(a+1,a+n+1);
	sort(b+1,b+n+1);
	if(n%2==1) cout<<b[n/2+1]-a[n/2+1]+1<<endl;
	else cout<<(b[n/2+1]+b[n/2])-(a[n/2+1]+a[n/2])+1<<endl;
	return 0;
}
```

---

### 题解 2：题解：AT_abc169_e [ABC169E] Count Median

- 作者：baokun（UID 995763）
- 发布时间：2025-11-19 17:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/un9n0hfe

# AT_abc169_e [ABC169E] Count Median 题解
# 题意
赐诸元素左右区间，求诸元素可能之中位数数量。

若元素总数为偶，则 $\frac{1}{2}$ 之倍数亦可为中位数。
# 思路
欲求中位数之数量，当求中位数取值之区间。设中位数为 $x$，左区间集为 $A$，右区间集为 $B$，依中位数定义可得：

$$\forall x \in \mathbb R , A_{mid} \leq x \leq B_{mid}$$

当 $n$ 为奇数时，答案为：
$$B_{mid} - A_{mid} + 1$$

当 $n$ 为偶数时，答案为：

$$\lparen \frac{B_{mid} + B_{mid + 1}}{2} - \frac{A_{mid} + A_{mid + 1}}{2}\rparen \times 2 + 1 \\ = B_{mid} + B_{mid + 1} - A_{mid} - A_{mid + 1} + 1$$

依此结论撰代码即可。

# 代码
```cpp
#include<bits/stdc++.h>
#define int long long
constexpr int N = 1e6+5;
using namespace std;
int n,a[N],b[N],ans;
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin >> n;
	for(int i = 1 ; i <= n ; i ++) 
		cin >> a[i] >> b[i];
	sort(a + 1 , a + n + 1);
	sort(b + 1 , b + n + 1);
	int l , r , mid = (n >> 1);
	if(n & 1){
		l = a[mid + 1];
		r = b[mid + 1];
		ans = r - l + 1;
	}
	else {
		l = a[mid] + a[mid + 1];
		r = b[mid] + b[mid + 1];
		ans = r - l + 1;
	}
	cout << ans;
	return 0;
}
```

---

### 题解 3：题解：AT_abc169_e [ABC169E] Count Median

- 作者：noahpan（UID 1867172）
- 发布时间：2026-09-28 17:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p8qkxkj1

## 题意
给定 $N$ 个区间 $[L_i, R_i]$，你要从每个区间里选一个整数 $X_i$，求这 $N$ 个数中位数可能有多少种不同的取值。

## 结论
~~这不是一道很简单的猜结论题吗~~。我竟然是模拟赛机房首 A。挺牛的。

把所有的 $L_i$ 拿出来升序排序得到数组 $A$，把所有的 $R_i$ 拿出来升序排序得到数组 $B$。（下标从 0 开始）

- 如果 $N$ 是奇数：最小中位数是 $A_{N/2}$，最大中位数是 $B_{N/2}$。
- 如果 $N$ 是偶数：最小中位数是 $\frac{A_{N/2-1} + A_{N/2}}{2}$，最大中位数是 $\frac{B_{N/2-1} + B_{N/2}}{2}$。

设最小中位数为 $L$，最大中位数为 $R$，答案就是 $R - L + 1$。

## 思路
其实我当时是猜的结论，但是后面稍微证了证，发现很好证，~~但是用 Markdown 就不好证了~~。

我们设某一组合法的解排序后是 $x_1 \le x_2 \le \dots \le x_N$。
这里有个很关键的引理：排序后的第 $i$ 个数一定满足 $A_i \le x_i \le B_i$。

为什么？以 $x_i \ge A_i$ 为例。$A_i$ 是所有 $L$ 排序后的第 $i$ 小的数。
换句话说，至少有 $N - i + 1$ 个区间的 $L$ 是大于等于 $A_i$ 的。
这 $N - i + 1$ 个区间里选出来的 $X$，必然都大于等于 $A_i$。
所以，哪怕剩下的 $i - 1$ 个数再怎么小，排完序后第 $i$ 个数（也就是 $x_i$）也不可能小于 $A_i$。
同理，$x_i \le B_i$ 也可以这样证出来。

有了这个引理，区间外的取不到就很好证了：
- $N$ 为奇数时：中位数就是最中间那个数 $x_{mid}$。根据引理，它被夹在 $A_{mid}$ 和 $B_{mid}$ 之间，不可能跑到外面去。
- $N$ 为偶数时：中位数是 $\frac{x_{mid} + x_{mid+1}}{2}$。它必然在 $\frac{A_{mid} + A_{mid+1}}{2}$ 和 $\frac{B_{mid} + B_{mid+1}}{2}$ 之间。所以区间外的值绝对取不到。

假设我们想要构造一个中位数 $m$，满足 $L \le m \le R$。
我们可以这样贪心地构造：

1. 如果某个区间的 $R_i < m$，那我们就取 $X_i = R_i$（反正它肯定小于 $m$）。
2. 如果某个区间的 $L_i > m$，那我们就取 $X_i = L_i$（它肯定大于 $m$）。
3. 剩下的区间，都是满足 $L_i \le m \le R_i$ 的，我们直接令 $X_i = m$。

为什么这样构造一定合法？

因为 $m \ge L$，所以满足 $L_i \le m$ 的区间数量至少有一半；同理 $m \le R$，满足 $R_i \ge m$ 的也至少有一半。
按照上面的构造，小于等于 $m$ 的数至少有一半，大于等于 $m$ 的数也至少有一半。
- 如果 $N$ 是奇数，正中间那个数一定是 $m$。
- 如果 $N$ 是偶数，中间两个数一个 $\le m$，一个 $\ge m$，我们完全可以通过微调（比如把某些取 $m$ 的改成 $m-1$ 或 $m+1$）让这两个数的平均值正好是 $m$。

因为我们可以连续地调整这些数，中位数的变化也是连续的，所以从 $L$ 到 $R$ 之间的每一个可能值（包括整数和 0.5），我们都能构造出来。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
int a[200005],b[200005];//代码里用的是对齐下标 1，喜欢 0 的可以自行查看上面的公式哦
int main()
{
    int i;
    scanf("%d",&n);
    for(i=1;i<=n;++i)
    {
        scanf("%d %d",&a[i],&b[i]);
    }
    sort(a+1,a+1+n);
    sort(b+1,b+1+n);
    if(n&1)
    {
        printf("%d",abs(a[n+1>>1]-b[n+1>>1])+1);
    }
    else
    {
        printf("%d",abs(b[n>>1]+b[n+2>>1]-a[n>>1]-a[n+2>>1])+1);
    }
    return 0;
}// 其实输出不用绝对值的。

---

### 题解 4：题解：AT_abc169_e [ABC169E] Count Median

- 作者：KMYC（UID 1428495）
- 发布时间：2025-09-29 21:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kb74m57n

结论题。

如果我们知道了最大的中位数和最小的中位数，那么显然，这个区间内的所有数都是有可能的值。

然后就很简单了。

当 $n$ 是奇数，中位数一定是整数，最大的中位数一定是所有数都取到 $B$ 的时候，所以最大的中位数是 $B_{n/2+1}$。同理，最小的中位数一定是所有数都取到 $A$ 的时候，所以最小的中位数是 $A_{n/2+1}$。

此时的答案为：
$$
B_{n/2+1}-A_{n/2+1}+1
$$

当 $n$ 是偶数，其实也没有很难，同样找出最大最小中位数，但是中位数既有可能是整数，也有可能是整数加 $0.5$。同上，最大中位数是$\frac{B_{n/2+1}+B_{n/2}}{2}$，最小中位数是$\frac{A_{n/2+1}+A_{n/2}}{2}$。

此时的答案为：
$$
(\frac{B_{n/2+1}+B_{n/2}}{2}-\frac{A_{n/2+1}+A_{n/2}}{2}) \times 2+1
$$

化简得：
$$
B_{n/2+1}+B_{n/2}-A_{n/2+1}-A_{n/2}+1
$$

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10;
int n;
int a[N],b[N];
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i]>>b[i];
	sort(a+1,a+1+n); sort(b+1,b+1+n);
	if(n&1) cout<<b[n/2+1]-a[n/2+1]+1;
	else cout<<b[n/2]+b[n/2+1]-a[n/2]-a[n/2+1]+1;
	return 0;
}
```

---

### 题解 5：题解：AT_abc169_e [ABC169E] Count Median

- 作者：Mierstan085（UID 782768）
- 发布时间：2024-08-22 10:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uclaskpy

CYEZ 模拟赛基本上 vp 了这一场，这题到时场切了，很好玩。

在对 $A, B$ 排序后考虑分类讨论：

1. $n$ 为奇数的情况下，显然，除了 $X_{(n+1)\div2}$，其他的并没有用，于是在这种情况下，答案的个数为 $B_{(n+1)\div2} - A_{(n+1)\div2} + 1$。
2. $n$ 为偶数的情况下就比较的有意思。容易发现，这种情况下的中位数要么是整数，要么是整数加二分之一。于是计算上下界，发现为 $[\frac{A_{n\div2} + A_{n\div2+1}}{2}, \frac{B_{n\div2} + B_{n\div2+1}}{2}]$，于是答案为 $(B_{n\div2} + B_{n\div2+1}) + (A_{n\div2} + A_{n\div2+1}) - 1$。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 2e5 + 5;
int a[N], b[N];

signed main(){
	// freopen("count.in", "r", stdin);
	// freopen("count.out", "w", stdout);
	int n;
	cin >> n;
	for (int i = 1; i <= n; i ++) cin >> a[i] >> b[i];
	sort(a + 1, a + n + 1); sort(b + 1, b + n + 1);
	cout << (
			n % 2 == 1
	 	? 	(b[n / 2 + 1] - a[n / 2 + 1] + 1) 
		: 	((b[n / 2 + 1] + b[n / 2]) 
		-	(a[n / 2 + 1] + a[n / 2]) + 1)
	);
}
```

~~CYEZ 什么唐诗键盘。~~

---

### 题解 6：[ABC169E]题解

- 作者：Tang_poetry_syndrome（UID 961827）
- 发布时间：2023-10-12 12:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rmy9ajkn

## [ABC169E] Count Median

[洛谷题面](https://www.luogu.com.cn/problem/AT_abc169_e) [Atcoder 题面](https://atcoder.jp/contests/abc169/tasks/abc169_e)

### 思路

将 $A,B$ 排序，没有区间重合下，设序列 $X$ 的中位数为 $Medium(X)$，容易得出中位数区间在全取最小值的中位数到全取最大值的中位数，答案区间即为 $[Medium(A),Medium(B)]$。  
特别的，当序列长度为偶数时，中位数有两个，考虑分类讨论，我们默认 $A,B$ 经过了排序，即：  
1.  长度为奇数，则区间为 $B_{(n+1)\div2}-A_{(n+1)\div2}$。  

2. 长度为偶数，则区间为 $B_{n\div2}-A_{n\div2}$ 与 $B_{n\div2+1}-A_{n\div2+1}$。  

最后考虑是否会出现区间长度为负数的情况：设中位数下标为 $\lfloor \frac{n+1}{2} \rfloor$，使区间长度为负数，需让在区间 $[1,\lfloor \frac{n-1}{2} \rfloor]$ 的区间起点数少于区间终点数，但区间起点显然在终点之前，因此不会出现区间长度为负的情况。  

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define f(i,j,k) for(register int i=j;i<=k;i++)
#define g(i,j,k) for(register int i=j;i>=k;i--)
#define pb push_back
#define endl '\n'
const int N=1e6+10,mod=1e9+7;
ll n,a[N],b[N];
int main()
{
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n;
    f(i,1,n)cin>>a[i]>>b[i];
    sort(a+1,a+n+1);
    sort(b+1,b+n+1);
    if(n%2==0)cout<<b[n/2]+b[n/2+1]-a[n/2]-a[n/2+1]+1;
    else cout<<b[(n+1)/2]-a[(n+1)/2]+1;
	return 0;
}

```

[提交记录](https://atcoder.jp/contests/abc169/submissions/46467498)

---

### 题解 7：AT_abc169_e

- 作者：Eirikr_（UID 562423）
- 发布时间：2023-08-24 16:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/82md0fvg

# [ABC169E] Count Median



没什么难度的题目。

## 思路

我们分情况看看。

首先是以下情况，没有区间重合，很容易知道我们把 $A$ 排序，$B$ 排序，答案区间即为 $ [A$ 中的中位数，$B$ 中的中位数 $]$。


现在区间有重叠，我们发现答案区间还是为 $[A$ 中的中位数，$B$ 中的中位数 $]$。


所以本题的答案区间就是 $[A$ 中的中位数，$B$ 中的中位数 $]$。

特别低，如果区间有偶数个，则一个是中间两个区间都是答案区间。即答案区间应该为 $[A_{n\div 2},B_{n\div 2}][A_{n\div 2+1},B_{n\div 2+1}]$。

## 思考

区间的长度有没有可能是负数？即 $A$ 中的中位数 $>B$ 中的中位数的情况有没有可能出现？

很显然是不可能的。假设一个中位数的下标为 $n\div 2$，那么要出现上面的情况，我们就要让 $n\div 2$ 左边的区间起点数量少于区间终点数量。然鹅我们又知道每个区间的起点一定在终点前面，所以这种情况不存在。

## 代码

```C++

ll n,m,ans;
ll a[N],b[N];

signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i]>>b[i];
	}
	sort(a+1,a+n+1);
	sort(b+1,b+n+1);
	if(n%2){
		cout<<b[n+1>>1]-a[n+1>>1]+1<<endl;
	}else{
		cout<<b[n>>1+1]+b[n>>1]-a[n>>1+1]-a[n>>1]+1<<endl;
	}
	return 0;
}

```

---

### 题解 8：ABC169E

- 作者：NatsuYume_（UID 740322）
- 发布时间：2023-04-25 15:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fck2t7yz

我不会做纸张题。

应该可以说是一个挺 Educational 的 skill。

首先考虑中位数的范围，明显是全取最小值的中位数到全取最大值的中位数。

通过一系列口胡容易发现，在这个范围内的整数（对于 $N$ 为偶数还有 $\frac{x}{2}$，$x$ 为整数）都可以通过增大其中的某一个数来得到。

然后数有多少个符合条件的数即可。

code：

```cpp
int n,e[N],d[N];
void solve(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d%d",&e[i],&d[i]);
	}
	sort(e+1,e+n+1);
	sort(d+1,d+n+1);
	if(n&1){
		printf("%d\n",max(0,d[(n+1)/2]-e[(n+1)/2]+1));
	}else{
		printf("%d\n",max(0,d[n/2]+d[n/2+1]-e[n/2]-e[n/2+1]+1));
	}
}
signed main(){
	int t=1;
	//	scanf("%d",&t);
	while(t--)solve();
}
```

---

### 题解 9：题解：AT_abc169_e [ABC169E] Count Median

- 作者：jnxx_zhuyueqi（UID 1148417）
- 发布时间：2024-08-22 10:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/g99rcffn

本蒟蒻的第一篇题解，希望各位支持。

这道题只需要把 $a$ 数组和 $b$ 数组分别排序，再按照题目描述输出中位数即可，本质上是模拟题，算上排序时间复杂度 $O(n \log n)$。

因为这题太简单，所以加上一个手写的快读快写。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define getchar_unlocked getchar
int a[200005],b[200005],n,cnt,ans,len;
int scan(){
    int k=0,f=1;
    char c=getchar_unlocked();
    while(c<'0'||c>'9'){
        if(c=='-') f=-f;
        c=getchar_unlocked();
    }
    while(c>='0'&&c<='9'){
    	k=k*10+c-'0';
		c=getchar_unlocked();
	}
    return k*f;
}
void print(int x){
    if(x<0){
    	putchar('-');
		x=-x;
	}
    if(x<10) putchar(x+'0');
    else{
    	print(x/10);
		putchar(x%10+'0');
	}
}
int main(){
	//freopen("count.in","r",stdin);
	//freopen("count.out","w",stdout);
	n=scan();
	for(int i=1;i<=n;i++) a[i]=scan(),b[i]=scan();
	sort(a+1,a+n+1);
	sort(b+1,b+n+1);
	if(n%2==0){
		print(b[n/2]+b[n/2+1]-a[n/2]-a[n/2+1]+1);
	}else{
		print(b[(n+1)/2]-a[(n+1)/2]+1);
	}
	return 0;
}
```

---

### 题解 10：[ABC169E] Count Median 题解

- 作者：Symbolize（UID 672793）
- 发布时间：2023-12-19 16:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4qps4mjv

# $\tt{Solution}$

很多时候还是不能被题目的定义给捆绑了，就像这道题，虽说 $a_i,b_i$ 共同限制一个数，但不意味着，它们不能分开来排序。回到题目，要想要知道个数，那首先不难证明，最大的可能与最小的可能之间的所有整数都是可能的，而形如 $\frac{2k+1}{2}$ 的在最大可能与最小可能之间的数，在 $n$ 为偶数的时候可能，因为只有当有两个数的平均的时候才出现这种情况。

接下来思考如何求范围，那实际上可以吧两个限制拆开，分别来求，排个序，直接取中位数就完了，最后计算中间有多少个可以取的答案就不细讲了，分类讨论即可，详情可以看代码。

```cpp
/*
	Luogu name: Symbolize
	Luogu uid: 672793
*/
#include<bits/stdc++.h>
#define int long long
#define pii pair<int,int>
#define x first
#define y second
#define rep1(i,l,r) for(register int i=l;i<=r;++i)
#define rep2(i,l,r) for(register int i=l;i>=r;--i)
#define rep3(i,x,y,z) for(register int i=x[y];~i;i=z[i])
#define rep4(i,x) for(auto i:x)
#define debug() puts("----------")
const int N=2e5+10;
const int inf=0x3f3f3f3f3f3f3f3f;
using namespace std;
int n,a[N],b[N];
int read()
{
	int x=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9')
	{
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while(ch>='0'&&ch<='9')
	{
		x=(x<<1)+(x<<3)+(ch^48);
		ch=getchar();
	}
	return f*x;
}
signed main()
{
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	n=read();
	rep1(i,1,n) a[i]=read(),b[i]=read();
	sort(a+1,a+n+1);
	sort(b+1,b+n+1);
	int ans;
	if(n&1) ans=b[n/2+1]-a[n/2+1]+1;
	else ans=b[n/2+1]+b[n/2]-a[n/2+1]-a[n/2]+1;//计算中位数的除2，与小数带来的翻倍计算抵消了 
	cout<<ans<<endl;
	return 0;
}

```

---

### 题解 11：ABC169E

- 作者：UperFicial（UID 360511）
- 发布时间：2023-05-15 18:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/th7h8tsu

合法的中位数一定是一段连续的区间，那么我们可以求出这个区间的左右端点，也就是最小/最大可能的中位数。

贪心考虑，要使中位数尽量小，肯定是每个数都取最小，那么左端点即为 $a$ 的中位数，同理，要使中位数尽量大，那么右端点即为 $b$ 的中位数。

那么就只需要分 $n$ 的奇偶性讨论一下中位数的位置即可。

---

