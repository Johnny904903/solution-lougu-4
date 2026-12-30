# AT_arc149_b [ARC149B] Two LIS Sum

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc149_b

## 题目描述

对于数列 $P = (P_1, \ldots, P_N)$，我们记其最长严格递增子序列的长度为 $\mathrm{LIS}(P)$。

给定两个由 $1$ 到 $N$ 的整数构成的排列 $A = (A_1, \ldots, A_N)$ 和 $B = (B_1, \ldots, B_N)$。你可以对这两个数列进行如下操作任意多次（也可以一次都不做）：

- 选择一个整数 $1 \leq i \leq N-1$，交换 $A_i$ 与 $A_{i+1}$，同时交换 $B_i$ 与 $B_{i+1}$。

请你求出通过若干次操作后，$\mathrm{LIS}(A) + \mathrm{LIS}(B)$ 的最大可能值。

**最长递增子序列的定义**  
数列的子序列是指，从原数列中删除 $0$ 个或多个元素后，按原顺序连接剩下元素得到的新数列。例如，$(10,30)$ 是 $(10,20,30)$ 的子序列，但 $(20,10)$ 不是 $(10,20,30)$ 的子序列。

数列的最长递增子序列是指所有严格递增的子序列中，长度最大的那一个。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $A_1$ $\ldots$ $A_N$ $B_1$ $\ldots$ $B_N$

## 输出格式

请输出通过若干次操作后，$\mathrm{LIS}(A) + \mathrm{LIS}(B)$ 的最大可能值。

## 样例

### 样例输入 #1

```text
5
5 2 1 4 3
3 1 2 5 4
```

### 样例输出 #1

```text
8
```

### 样例输入 #2

```text
5
1 2 3 4 5
1 2 3 4 5
```

### 样例输出 #2

```text
10
```

## 提示

## 数据范围

- $2 \leq N \leq 3 \times 10^5$
- $1 \leq A_i \leq N$
- $1 \leq B_i \leq N$
- 若 $i \neq j$，则 $A_i \neq A_j$ 且 $B_i \neq B_j$

## 样例解释 1

例如，可以按如下方式操作，使得 $\mathrm{LIS}(A) + \mathrm{LIS}(B) = 8$：
- 以 $i = 2$ 进行操作。此时 $A = (5,1,2,4,3)$，$B = (3,2,1,5,4)$。
- 以 $i = 1$ 进行操作。此时 $A = (1,5,2,4,3)$，$B = (2,3,1,5,4)$。
- 以 $i = 4$ 进行操作。此时 $A = (1,5,2,3,4)$，$B = (2,3,1,4,5)$。

此时 $A$ 的最长递增子序列为 $(1,2,3,4)$，即 $\mathrm{LIS}(A) = 4$。$B$ 的最长递增子序列为 $(2,3,4,5)$，即 $\mathrm{LIS}(B) = 4$。

## 样例解释 2

如果一次操作都不做，可以得到 $\mathrm{LIS}(A) + \mathrm{LIS}(B) = 10$。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc149_b [ARC149B] Two LIS Sum

- 作者：liujianchong（UID 945877）
- 发布时间：2026-07-21 16:21
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/s346te14

## ARC149 B 题解
### Problem
给你两个 $1\sim N$ 的排列，记为数组 $A$ 和 $B$，每次允许你同时交换 $A_i,A_{i+1}$ 和 $B_i,B_{i+1}$，其中 $i$ 满足 $1\leqslant i\leqslant N-1$，问你两数组最长上升子序列长度之和最大值。
### Solution
首先我们要证明一个事：那就是无论怎么操作，先把一个数组排好序再对另一个数组求 LIS 长度始终是最优的。

以下证明过程都是假设代码中对 $A$ 排序的，排序完后的 $B$ 记为 $B'$。

我们取任意操作后的数组 $A$ 和 $B$，假设它们 $\operatorname{LIS}$ 的交集有 $k$ 个数，则 $B$ 中不属于此交集的共有 $\operatorname{LIS}(B)-k$ 个数，而这些数又一定会出现在 $A$ 中此交集的补集之中，这个补集的大小为 $N-\operatorname{LIS}(A)$，所以  
$$\operatorname{LIS}(B)-k\leqslant N-\operatorname{LIS}(A)$$  
，即
$$\operatorname{LIS}(A)+\operatorname{LIS}(B)\leqslant k+N$$  
。

那么问题就转化为求 $k$ 的最大值了。我们~~利用我们惊人的注意力~~发现，这 $k$ 个数在 $A$ 中**原本就是按从小到大的顺序**的，因此上，当我们把 $A$ 排序之后，这 $k$ 个数的相对顺序是**不会变**的。又因为 $A$ 和 $B$ 这两个数组是**互相锁定**（即 $A_i$ 确定充分必要于 $B_i$ 确定）的，所以这 $k$ 个数在 $B$ 中原本也是按顺序的，那么在对 $A$ 排序之后它们依旧保持从小到大，也就是：  
$$k\leqslant\operatorname{LIS}(B')$$  
，所以  
$$\operatorname{LIS}(A)+\operatorname{LIS}(B)\leqslant k+N\leqslant\operatorname{LIS}(B')+N$$  
，证毕。

### Implementation
先对 $A$ 排序，然后用 $O(n\log n)$ 做法求 $\operatorname{LIS}(B)$。~~其实反过来不用了，但是我还是写了。~~

### Code
[AC Record](https://atcoder.jp/contests/arc149/submissions/77717581)  
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 3e5 + 5;

int n;

struct node {
	int a, b;
} s[N], t[N];

bool cmpa(node x, node y) {
	return x.a < y.a;
}

bool cmpb(node x, node y) {
	return x.b < y.b;
}

int lis[N];

// s: 备份数组，不动 
// t: 实际数组，操作 

int main() {
	scanf("%d", &n);
	for (int i = 1; i <= n; i++)
		scanf("%d", &s[i].a);
	for (int i = 1; i <= n; i++)
		scanf("%d", &s[i].b);
	int ans = -1;
	for (int i = 1; i <= n; i++)
		t[i] = s[i];
	sort(t + 1, t + 1 + n, cmpb);
	memset(lis, 0, sizeof(lis));
	int cnt = 0;
	for (int i = 1; i <= n; i++) {
		if (i == 1 || t[i].a > lis[cnt]) {
			lis[++cnt] = t[i].a;
		}
		else {
			// upper_bound 返回第一个大于的 
			int pos = upper_bound(lis + 1, lis + 1 + cnt, t[i].a) - lis;
			lis[pos] = t[i].a;
		}
	}
	ans = max(ans, n + cnt);
	for (int i = 1; i <= n; i++)
		t[i] = s[i];
	sort(t + 1, t + 1 + n, cmpa);
	memset(lis, 0, sizeof(lis));
	cnt = 0;
	for (int i = 1; i <= n; i++) {
		if (i == 1 || t[i].b > lis[cnt]) {
			lis[++cnt] = t[i].b;
		}
		else {
			// upper_bound 返回第一个大于的 
			int pos = upper_bound(lis + 1, lis + 1 + cnt, t[i].b) - lis;
			lis[pos] = t[i].b;
		}
	}
	ans = max(ans, n + cnt);
	printf("%d", ans);
	return 0;
}
```

---

### 题解 2：[ARC149B] Two LIS Sum 题解

- 作者：smydahaoren（UID 800468）
- 发布时间：2023-08-30 17:39
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/cde6rw4o

### 题目大意：

给定两个序列 $A$，$B$。

可以任意的交换 $A_i$ 与 $A_{i+1}$ 但同时要交换 $B_i$ 与 $B_{i+1}$ 交换。

### 解题思路：

首先猜结论，把 $A$ 排成 $1$，$2$，$3$，$\cdots$，$N$，然后求出被改过的的 $B$ 的 $\text{LIS}$。

证明结论，放两张官方题解的图便于理解。


橙色的代表在该数列的 $\text{LIS}$ 里面，白色则代表不在。

![](https://pic1.zhimg.com/80/v2-d4eab1656a80ab3d79395861d7588588_720w.webp)
第一种情况，$A$ 数列在排序时，把一个对应不在 $B$ 数列的 $\text{LIS}$ 序列的数，排序之后，还是不在 $\text{LIS}$ 序列里面，所以这种情况，总 $\text{LIS}$ 长度加一。

![](https://pic4.zhimg.com/80/v2-305cb689700ccd73926e6b8e9342ff4f_720w.webp)

第二种情况，$A$ 数列在排序时，把一个对应在 $B$ 数列的 $\text{LIS}$ 序列的数，排序之后变成不在 $\text{LIS}$ 序列里面，所以这种情况，总 $\text{LIS}$ 长度加零。

第三种情况，$A$ 数列在排序时，把一个对应不在 $B$ 数列的 $\text{LIS}$ 序列的数，排序之后变成在 $\text{LIS}$ 序列里面，所以这种情况，总 $\text{LIS}$ 长度加二。

第四种情况，$A$ 数列在排序时，把一个对应在 $B$ 数列的 $\text{LIS}$ 序列的数，排序之后还是在 $\text{LIS}$ 序列里面，所以这种情况，总 $\text{LIS}$ 长度加一。

可以看到，在每次操作中，$\text{LIS}$ 总和至少不会减小，在 $A$ 所消除的逆序数对肯定大于 $B$ 数列的减小个数，所以即使是最坏情况 $\text{LIS}$ 也会是 $A$ 数列所产生的 $n$。

### Code:

因为 $A_i$ 和 $B_i$ 是对应的，所以在把 $A$ 排成有序数对后，相应的 $B$ 数列就确定了。


所以定义一个结构体储存。

```
struct f{
     int x,y;
}a[N];
```

然后因为需要排序 $A$ 数列，所以定义比较规则。

```
bool cmp(const f& a,const f& b){
	return a.x<b.x;
}
```

排序。

```
sort(a+1,a+n+1,cmp);
```


在排序完之后，确定了了 $B$ 序列，直接求 $B$ 的 $\text{LIS}$ 就可以了。

```
dp[++lis]=a[1].y;
for(int i=1;i<=n;i++){
	if (a[i].y>dp[lis]) dp[++lis]=a[i].y;
	else *lower_bound(dp+1,dp+n+1,a[i].y)=a[i].y;
}
```

最后输出。

```
cout<<n+lis;
```


结束。

---

### 题解 3：AT_arc149_b [ARC149B] Two LIS Sum 题解

- 作者：_zzzzzzy_（UID 715244）
- 发布时间：2023-09-03 22:34
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/60w94i2v

# 思路
因为我们要求的是一个状态无法通过一个操作让答案变得更优秀的序列，那么考虑构造。

发现当 $a$ 有序的时候无法通过移动一个位置让两个同时增加贡献，那么问题就转化为了把 $a$ 当成第一关键字排序，然后对 $b$ 进行计算 LIS。

然后因为 $a$ 是有序的，所以答案就是 $b$ 的 LIS 加上 $n$。

具体的因为 $a$ 是排列，所以可以直接输入的时候就排好序，然后对 $b$ 跑 LIS，复杂度 $O(n\log n)$。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
using i64 = long long;
const int maxn = 1000000;
int n, a[maxn], b[maxn];
int dp[maxn], len = 1;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    cin >> n;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }
    for (int i = 1; i <= n; i++) {
        cin >> b[a[i]];
    }
    dp[1] = b[1];
    for (int i = 2; i <= n; i++) {
        if (b[i] > dp[len]) {
            dp[++len] = b[i];
        } else {
            dp[lower_bound(dp + 1, dp + len + 1, b[i]) - dp] = b[i];
        }
    }
    cout << len + n << "\n";
    return 0;
}

```

---

### 题解 4：题解：AT_arc149_b [ARC149B] Two LIS Sum

- 作者：chenhanze（UID 507523）
- 发布时间：2025-11-17 17:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fvovplqh

# 思路
容易观察到，如果 $A$ 数组是有序的，此时答案就是 $B$ 数组的最长上升子序列长度加 $A$ 数组长度。

所以我们考虑按照 $A$ 数组为关键字排序，求 $B$ 数组的最长上升子序列长度。


但是我们不能保证正确性，下面我们来证明一下：

当 $A$ 是有序的，如果我们交换其中一对，对于 $A$ 来说，贡献会减少 $1$ 个，对于 $B$ 来说，贡献最多只会增加 $1$ 个，所以交换不会更优。

所以我们直接排序，求 $B$ 的最长上升子序列长度，复杂度 $O(n\log{n})$。

### 代码：
```cpp
#include<bits/stdc++.h>
#define int long long 
#define forr(i,a,b) for(int i=(a);i<=(b);i++)
using namespace std;
const int M = 3e5+5;
struct T{
	int a,b;
}e[M];
bool cmp(T x,T y){
	return x.a<y.a;
}
int ans=0,cnt=1,f[M],n;
inline int rd() {int x = 0, f = 1;char c;c = getchar();while (!isdigit(c)) {if (c == '-') f = -1;c = getchar();}while (isdigit(c)) {x = x * 10 + (c - '0');c = getchar();}return x * f;}
signed main()
{
	n=rd();
	forr(i,1,n){e[i].a=rd();}
	forr(i,1,n){e[i].b=rd();}
	sort(e+1,e+n+1,cmp);
	f[1]=e[1].b;
	for(int i=2;i<=n;i++){
		if(e[i].b>f[cnt]) f[++cnt]=e[i].b;
		else{
			int d=lower_bound(f+1,f+cnt+1,e[i].b) - f;
			f[d]=e[i].b;
		}
	}
	cout<<n+cnt<<"\n";
    return 0;
}


```

---

### 题解 5：题解

- 作者：safpnzaw（UID 1248522）
- 发布时间：2024-12-19 10:10
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/1gkp3fz4

易发现当 $a$ 升序时，答案不会再增加。

故 $a$ 升序时，答案取得最大值。

接下来就变成了求排列的最长上升子序列。

令 $dp_{a_i}$ 表示以 $i$ 结尾的最长上升子序列长度。

则 $dp_{a_i}=\max\{dp_j\}+1(1\le j<a_i)$。

问题即带修前缀最大值，线段树或树状数组维护 $dp$ 数组即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define pl (p<<1)
#define pr (p<<1|1)
const int N=3e5+10;
int n,ans;
struct node{int a,b;}a[N];
struct SGT{
    int mx[N<<2];
    void pushup(int p){mx[p]=max(mx[pl],mx[pr]);}
    void update(int l,int r,int k,int v,int p){//单点修改
        if(l==r)return mx[p]=v,void();
        int mid=l+r>>1;
        if(k<=mid)update(l,mid,k,v,pl);
        else update(mid+1,r,k,v,pr);
        pushup(p);
    }int query(int l,int r,int le,int ri,int p){//区间最大值
        if(l>=le&&r<=ri)return mx[p];
        int mid=l+r>>1,ret=0;
        if(le<=mid)ret=max(ret,query(l,mid,le,ri,pl));
        if(ri>mid)ret=max(ret,query(mid+1,r,le,ri,pr));
        return ret;
    }
}T;
int main(){
    scanf("%d",&n);
    for(int i=1;i<=n;i++)scanf("%d",&a[i].a);
    for(int i=1;i<=n;i++)scanf("%d",&a[i].b);
    sort(a+1,a+n+1,[](node x,node y){return x.a<y.a;});
    for(int i=1;i<=n;i++)T.update(1,n,a[i].b,(a[i].b!=1?T.query(1,n,1,a[i].b-1,1):0)+1,1);//状态转移
    for(int i=1;i<=n;i++)ans=max(ans,T.query(1,n,a[i].b,a[i].b,1));//取dp[i]的最大值
    printf("%d",ans+n);
    return 0;
}
```

---

### 题解 6：ARC149B Two LIS Sum 题解

- 作者：CReatiQ（UID 253712）
- 发布时间：2022-10-21 06:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/t3src165

### 题意概述

给定长为 $n$ 的两排列 $A,B$，允许进行操作：将 $A_i,B_i$ 同时与 $A_{i+1},B_{i+1}$ 交换，求二者 $\text{LIS}$ 最大和。

---

### 思路一

有一个在反悔贪心中常用的技巧：将序列按照某一关键字排序，之后考虑每次交换对答案产生的贡献。这个技巧在这里也能使用。

我们将序列交换至 $A$ 单调递增，此时若进行交换操作，$A$ 中 $\text{LIS}$ 必然减小，$B$ 中 $\text{LIS}$ 可能增大，增大值小于等于减小值（当且仅当 $A$ 与 $B$ 只有被操作的两位不同时，增大值等于减小值）。

$A$ 中之前被拆断的一段递增序列不会经过操作后重新连起来，否则这个操作就是冗余的，所以如此经过若干次操作之后答案小于等于 $A$ 单调递增时的答案。

---

### 思路二

考虑把序列拆成 $(A_i,B_i)$ 这样的 $n$ 个二元组，然后一个一个往序列里插入。

如果插入后有一个位置的二元组在 $A,B$ 中都不对 $\text{LIS}$ 产生贡献，我们可以将它移位使它至少在 $A,B$ 一者中对 $\text{LIS}$ 产生贡献，所以有：最优解的每个二元组一定对答案产生了贡献。

对于一个最优解，如果有二元组只对 $B$ 的 $\text{LIS}$ 产生贡献，我们可以通过移位使它仅对 $A$ 产生贡献（因为已经是最优解，不可能通过移位使它同时对两者产生贡献）。

所以使 $A$ 单调递增的序列一定是最优解之一。

---

### Code

以 $A$ 为关键字排序后写一个 $\mathcal{O}(n \log n)$ 的 $\text{LIS}$ 即可。

```cpp
#include <algorithm>
#include <iostream>
#include <cstdio>
using namespace std;
#define MAXN (int)(3e5+233)
#define rep(i,l,r) for (int i=l;i<=r;i++)
#define per(i,r,l) for (int i=r;i>=l;i--)

int n,top,f[MAXN];
pair<int,int> A[MAXN];

inline int read()
{
	int x=0,f=1;char c;
	while (!isdigit(c=getchar())) if (c=='-') f=-1;
	while (isdigit(c)) x=(x<<1)+(x<<3)+(c^48),c=getchar();
	return f*x;
}

inline int crq_max(int x,int y) { return x>y?x:y; }

int main()
{
	n=read();
	rep(i,1,n) A[i].first=read();
	rep(i,1,n) A[i].second=read();
	sort(A+1,A+n+1);
	rep(i,1,n)
		if (A[i].second>f[top]) f[++top]=A[i].second;
		else *lower_bound(f+1,f+top+1,A[i].second)=A[i].second;
	printf("%d",n+top);
	return 0;
}
```

---

### 题解 7：题解：AT_arc149_b [ARC149B] Two LIS Sum

- 作者：Infinity_qwq（UID 720872）
- 发布时间：2026-07-21 16:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ya55hvuq

题外话：赛事不会 $O(n \log n)$ 做法，严肃没有拿到满分。

注意到输出的是两个最长上升子序列的长度，和数组的排列顺序没有关系。根据经验我们猜测样例解释的构造全是误导人的，所以不要看。此时就可以想做法了。

做法：$A$ 数组有序时，$A$ 和 $B$ 的最长上升子序列长度和一定最大。这是一个经典的结论。

证明：当 $A$ 有序时，交换任意两个相邻数字都会让最长上升子序列的长度损失 $1$，即增加一个逆序对，而此时 $B$ 最多减少一个逆序对，即让其最长上升子序列的长度增加 $1$。二者抵消，所以其他的构造方法一定不优于此解。

所以实现就是将两个数组作为一个结构体捆绑，将 $A$ 排序，然后计算 $B$ 的最长上升子序列。

不会 $O(n \log n)$ 做法的去看[导弹拦截](https://www.luogu.com.cn/problem/P1020)。

[AC code](https://atcoder.jp/contests/arc149/submissions/77718567)

---

### 题解 8：题解：AT_arc149_b [ARC149B] Two LIS Sum

- 作者：Yoimiya_miii（UID 713343）
- 发布时间：2025-05-18 16:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pvpy12of

## 题解：AT_arc149_b [ARC149B] Two LIS Sum
人类智慧题。

前置知识：$O(n \log n)$ 求最长上升子序列。

容易发现一个性质：在 $A$ 数组有序的时候（即此时最长上升子序列长度和至少为 $n+1$），两数组最长上升子序列长度最长。

打之前是口胡的，下面给出证明：

因为在相同位置上 $A$ 和 $B$ 对应的数字一定不会变，因此一次交换 $A$ 和 $B$ 相同的元素会减少一组逆序对或者不减少逆序对，因此以 $A$ 为关键字排序之后对 $B$ 做 LIS 一定不劣。

时间复杂度 $O(n \log n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
int n;
const int maxn = 3e5+100;
struct node{int a,b;} p[maxn+100];
bool cmp(node A,node B){
	if(A.a == B.a) return A.b < B.b;
	return A.a < B.a; 
}
int dp[maxn+100],l[maxn+100];
int main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin >> n;
	for(int i = 1;i <= n;i++) cin >> p[i].a;
	for(int i = 1;i <= n;i++) cin >> p[i].b;
	sort(p+1,p+1+n,cmp);
	for(int i = 1;i <= n;i++) l[i] = p[i].b;
	int cnt = 0;
	dp[++cnt] = l[1];
	for(int i = 2;i <= n;i++){
		int t = lower_bound(dp+1,dp+1+cnt,l[i]) - dp;
		if(t == cnt + 1) dp[++cnt] = l[i];
		else dp[t] = l[i];
	}
	cout << n + cnt;
	return 0;
}
```

---

### 题解 9：题解：AT_arc149_b [ARC149B] Two LIS Sum

- 作者：pioneer2000（UID 1031883）
- 发布时间：2024-12-19 10:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pqi1i09t

前言：感谢  [Fa_Nanf1204](https://www.luogu.com.cn/user/1054528)  的帮助，树状数组维护写挂了自己没发现（太弱了。


我看题解里都是用二分写的，那我就来发一篇用树状数组维护的题解吧。

不难发现若 $a$ 数组升序排列，则 LIS 的最大值不会再改变（因为当 $a$ 数组升序排列后，再改变 $a$ 的顺序，最多只能使 $b$ 的 LIS 加一，其 LIS 的总和不变）。

所以只要将 $a$ 数组升序排列，再计算 $b$ 数组的 LIS 即可，这里我们可以用树状数组维护以当前点为末尾的前 $i$ 项的最长子序列，最后统计 $ans$ 取最大值即可。


## code

```cpp
#include<bits/stdc++.h>
#define ll long long 
using namespace std;
const int N=3e5+5;
ll n,maxn,b[N],ans=0,dp[N];
struct node{
    ll x,y;
}a[N];
bool cmp(node b,node c){
    return b.x<c.x;
}
ll lowbit(ll x){
    return x&-x;
}
void update(ll x,ll k){
    for(int i=x;i<=n;i+=lowbit(i)){
        b[i]=max(b[i],k);
    }
}
ll query(ll x){
    ll ret=0;
    for(int i=x;i;i-=lowbit(i)){
        ret=max(ret,b[i]);
    }
    return ret;
}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i].x;
        dp[i]=1;
    }
    for(int i=1;i<=n;i++){
        cin>>a[i].y;
    }
    sort(a+1,a+n+1,cmp);
    for(int i=1;i<=n;i++){
        dp[i]=max(dp[i],query(a[i].y)+1);
        update(a[i].y,dp[i]);
        ans=max(ans,dp[i]);
    }
    cout<<ans+n;
    return 0;
}

```

---

### 题解 10：[ARC149B] Two LIS Sum

- 作者：wwwidk1234（UID 728483）
- 发布时间：2026-08-14 20:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bskqew83

[在我的博客园中查看本文](https://www.cnblogs.com/wwwidk1234/p/22479845)

Key Observation：让 $a_i$ 排好序，然后统计 $b_i$ 的 LIS 长度，这样就是最优答案了。

为什么可以这样呢？考虑每一次交换，$a_i$ 一定会减少一个逆序对（即让 LIS 的长度减少 $1$），然后 $b_i$ 可能会增加一个逆序对或不会增加，所以把 $a_i$ 从小到大排序的过程中 LIS 长度之和是单调不增的。

需要会一个 $O(n \log n)$ 的贪心求 LIS 做法。考虑记录长度为 $i$ 的 LIS 末尾元素，显然末尾元素越小越好，因为越小的才有可能接上更多的数。具体可以参考 [NOIP 导弹拦截](https://www.luogu.com.cn/problem/P1020)。

参考代码：<https://atcoder.jp/contests/arc149/submissions/78359919>

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
constexpr int N=3e5+7;
int n,a[N],b[N];
vector<int> lis;  //长度为i+1的lis的末尾元素为lis[i]
int main()
{
//	freopen("neuvillette.in","r",stdin);
//	freopen("neuvillette.out","w",stdout);
	cin.tie(0)->sync_with_stdio(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i];
	for(int i=1;i<=n;i++) cin>>b[a[i]];
	for(int i=1;i<=n;i++)
	{
		auto p=lower_bound(lis.begin(),lis.end(),b[i]);
		if(p==lis.end()) lis.push_back(b[i]);
		else *p=b[i];
	}
	cout<<n+(int)lis.size();
	cout.flush();
	return 0;
}
/*
注意到如果将a排好序的话，每次交换，a的LIS会+1，然后b的LIS肯定不会减少超过1
所以把a排好序的话是最优的
实现方面：b对应的a就是b在排序后数组的排名
用nlogn的LIS算法
*/
```

---

### 题解 11：ARC149B 题解

- 作者：Register_int（UID 406941）
- 发布时间：2022-12-04 18:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mi11in2h

首先用冒泡排序以 $A$ 为关键字排序。容易发现，每一次在 $A$ 中的交换都会至少消除 $1$ 个逆序对，那么 $A$ 的 $\text{LIS}$ 增加的次数必然大于等于 $B$ 中 $\text{LIS}$ 的减小次数。排序后求个 $\text{LIS}$ 即可。
# AC 代码
```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 3e5 + 10;

int n, a[MAXN], b[MAXN];

int dp[MAXN], len;

int main() {
	scanf("%d", &n);
	for (int i = 1; i <= n; i++) scanf("%d", &a[i]);
	for (int i = 1; i <= n; i++) scanf("%d", &b[a[i]]);
	dp[++len] = b[1];
	for (int i = 2; i <= n; i++) {
		if (b[i] > dp[len]) dp[++len] = b[i];
		else *lower_bound(dp + 1, dp + len + 1, b[i]) = b[i];
	}
	printf("%d", len + n);
}

```

---

### 题解 12：题解：AT_arc149_b [ARC149B] Two LIS Sum

- 作者：Fa_Nanf1204（UID 1054528）
- 发布时间：2024-12-19 10:12
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/c9j9wmkk

### 分析：
首先容易观察到，如果当 $a$ 数组有序时，此时是最佳状态。

给出证明：因为 $a$ 数组有序时，此时再进行交换的话，$a$ 数组的贡献一定减 $1$，而 $b$ 数组的贡献最大才加 $1$，所以此时的状态是最优的。

那么将 $a$ 数组排序，计算对应的 $b$ 数组的最长上升子序列长度即可。

因为序列是个排列，所以可以 $O(n \log n)$ 的时间复杂度做最长上升子序列。相信大家都会，笔者这里采用了树状数组维护前缀最大值的方法维护最长上升子序列，就不过多讲述了。
### Code:
```cpp
#include<bits/stdc++.h>
#define ll long long 
#define N 300005
#define lowbit(i) (i&-i)
using namespace std; 
int n;
struct node{
	int a,b;
}e[N];
bool cmp(node x,node y){
	return x.a<y.a;
}
int dp[N];
int tr[N];
void update(int x,int v){
	for(int i=x;i<=n;i+=lowbit(i)){
		tr[i]=max(tr[i],v);
	}
}
int query(int x){
	int sum=0;
	for(int i=x;i>=1;i-=lowbit(i)){
		sum=max(sum,tr[i]);
	}
	return sum;
}
int ans=0;
int main(){
	cin.tie(),cout.tie(),ios::sync_with_stdio(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>e[i].a;
		dp[i]=1;
	}
	for(int i=1;i<=n;i++){
		cin>>e[i].b;
	}
	sort(e+1,e+n+1,cmp);
	for(int i=1;i<=n;i++){
		dp[i]=max(dp[i],query(e[i].b)+1);
		//cout<<query(e[i].b)<<'\n';
		update(e[i].b,dp[i]);
		ans=max(ans,dp[i]);
	}
	cout<<ans+n;
	return 0;
}
```

---

