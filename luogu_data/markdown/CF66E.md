# CF66E Petya and Post

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 线段树, 枚举
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF66E

## 题目描述

### 题意翻译

有 $n$ 个邮局，在每个邮局都有一个加油站。（邮局编号从 $1$ 开始）

对于第 $i$ 个邮局，$a_i$ 表示位于这个邮局加油站最多能加多少油，$b_i$ 表示它到第 $i+1$ 个邮局会耗费多少油。特殊的，对于第 $n$ 个邮局，$b_n$ 表示它到第 $1$ 个邮局会耗费多少油。

现在可以任意选择一个邮局出发，开始的油量为 $0$。可以选择顺时针或者逆时针走动，一旦决定方向就不可以回头。 要求路途上任一时刻油量$\ge 0$。

## 输入格式

第一行一个正整数 $n$。

第二行 $n$ 个正整数表示 $a$。

第三行 $n$ 个正整数表示 $b$。

## 输出格式

第一行一个正整数 $res$，表示有多少个邮局出发可以回到自己。

第二行 $res$ 个正整数，从小到大的输出这些可以回到自己的邮局的编号。

### 数据规模

$1 \le n \le 10^5$。

$\sum\limits_{i=1}^n a_i$ 不超过 $10^9$。

$\sum\limits_{i=1}^n b_i$ 不超过 $10^9$。

## 样例

### 样例输入 #1

```text
4
1 7 2 3
8 1 1 3
```

### 样例输出 #1

```text
2
2 4
```

### 样例输入 #2

```text
8
1 2 1 2 1 2 1 2
2 1 2 1 2 1 2 1
```

### 样例输出 #2

```text
8
1 2 3 4 5 6 7 8
```

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：CF66E Petya and Post

- 作者：Lachiva（UID 1621202）
- 发布时间：2026-10-13 21:03
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/vi24sarx

#### 题外话：
这是我们模拟赛的题，结果正解因为写错了一个细节炸掉了（由于当时只有 20 min），希望大家不要遇到像我一样的惨剧。。。

#### 暴力：
直接暴力**枚举每个起点**，分别判断 **顺时针** 和 **逆时针** 就可以了，复杂度 $O(n^2),\ n\le10^5$ 无法通过，由于代码过于简单（？），就不放了。

#### 正解思路：
首先根据题意，使用 $a_i-b_i$ 构造一个每次经过的收获，如下：
```cpp
for (long long i = 1; i <= n; i++) s1[i] = a[i] - b[i];
	for (long long i = 1; i <= n; i++) s2[i] = a[(n - i + 1) % n + 1] - b[n - i + 1];
```
观察发现，在 **逆时针** 时，对应的下标为 $(n - i + 1)\bmod n+1$（注意，不是 $(n - i + 1)\bmod (n+1)$） 和 $n - i + 1$（找规律得出）。此处用 **顺时针** 举例，**逆时针** 同理。 

|$1\to2$ |$2\to3$ |$3\to4$ |$4\to1$ |$1\to2$ |$2\to3$ |$3\to4$ |$4\to1$ |
|:------:|:------:|:------:|:------:|:------:|:------:|:------:|:------:|
|            $-7$           |   $6$     |    $1$    |     $0$   |   $-7$     |   $6$     |     $1$   |    $0$    |

如图（用鼠标画的，可能有点丑陋）：
![](https://cdn.luogu.com.cn/upload/image_hosting/1h9kwh6d.webp)

---


由于要判断中途是否会 油量 $<0$，于是可以使用前缀和维护**从起点 $1$ 开始**，经过各个点的油量（由于初始油量为 $0$）。

|$1\to2$ |$2\to3$ |$3\to4$ |$4\to1$ |$1\to2$ |$2\to3$ |$3\to4$ |$4\to1$ |
|:------:|:------:|:------:|:------:|:------:|:------:|:------:|:------:|
|            $-7$           |   $-1$     |    $0$    |     $0$   |   $-7$     |   $-1$     |     $0$   |    $0$    |

注意到我们的本意是想让以 $i$ 为开头的某一段 **中途** 不会缺油，则可以直接转换为等价判断：让 $[i,\ i + n - 1]$ 的 **前缀和** 最小值不会为负即可。

---


怎么找到最小值$^1$呢？这里可以使用 **线段树** 或 **单调队列** 来维护。


 【1】：*找到最小值是为了更好的判断，怎么判断如下。*
 
---


那么现在我们找到了最小值（在这个例子中，区间 $[2,\ 5]$ 的最小值恰好为 $sum1_5$），发现前缀和数组的值并不是真正的**从起点 $2$ 开始**经过这个位置的油量。于是我们充分发挥 **人类智慧**$^2$，决定用 $sum1_k-sum1_{i-1}$ 来计算真正油量（$sum1$ 和 $sum2$ 分别为 **顺时针** 和 **逆时针** 的 **前缀和** 数组，$sum1_k$ 为 区间 $[i,\ i + n - 1]$ 的**最小值**）。

*【2】：这里指位置 $5$ 的值在计算前缀和时，由于前缀和是从位置 $1$ 开始的，所以被**多加了一些贡献**，自然地想到要把这些贡献减掉（或者**由前缀和的特性**，我们要计算从位置 $2$ 开始的贡献，即区间 $[2,\ 5]$ 的和，所以就可以用 $sum1_5-sum1_{2-1}=0$ 来计算）。*

还是以区间 $[2,\ 5]$ 举例：$sum1_5-sum1_1=0$ 满足条件，即位置 $2$ 合法。

思路就是这么简单，具体实现细节看代码（这里放的是改后的赛时代码）。

#### 代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
const long long N = 2e5 + 5;
long long n, a[N], b[N], s1[N], s2[N], sum1[N], sum2[N], res, ans[N], mn1[N], mn2[N];
struct node {
	long long l, r, val;
} tr1[N << 2], tr2[N << 2];
void pushUp(long long x, node* tr) {
	tr[x].val = min(tr[x << 1].val, tr[x << 1 | 1].val);
}
void build(long long x, long long l, long long r, node* tr, long long* s) {
	tr[x].l = l, tr[x].r = r;
	if (l == r) {
		tr[x].val = s[l];
		return;
	}
	long long mid = l + r >> 1;
	build(x << 1, l, mid, tr, s);
	build(x << 1 | 1, mid + 1, r, tr, s);
	pushUp(x, tr);
}
long long query(long long x, long long l, long long r, node* tr) {
	if (l <= tr[x].l && tr[x].r <= r) return tr[x].val;
	long long mid = tr[x].l + tr[x].r >> 1, ans = 1e18;
	if (l <= mid) ans = min(ans, query(x << 1, l, r, tr));
	if (r > mid) ans = min(ans, query(x << 1 | 1, l, r, tr));
	return ans;
}
int main() {
	freopen("petrol.in", "r", stdin);
	freopen("petrol.out", "w", stdout);
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for (long long i = 1; i <= n; i++) cin >> a[i];
	for (long long i = 1; i <= n; i++) cin >> b[i];
	for (long long i = 1; i <= n; i++) s1[i] = a[i] - b[i];
	for (long long i = 1; i <= n; i++) s2[i] = a[(n - i + 1) % n + 1] - b[n - i + 1];
	for (long long i = 1; i <= n; i++) s1[i + n] = s1[i], s2[i + n] = s2[i];
//	for (long long i = 1; i <= n * 2; i++) cout << s1[i] << " " << s2[i] << "\n";
	for (long long i = 1; i <= n * 2; i++) {
		sum1[i] = sum1[i - 1] + s1[i];
		sum2[i] = sum2[i - 1] + s2[i];
	}
	build(1, 1, n * 2, tr1, sum1), build(1, 1, n * 2, tr2, sum2);
	for (long long i = 1; i <= n; i++) {
		mn1[i] = query(1, i, i + n - 1, tr1);
		mn2[i] = query(1, i, i + n - 1, tr2); 
	} 
//	for (long long i = 1; i <= n; i++) cout << mn1[i] << " " << mn2[i] << "\n";
//	for (long long i = 1; i <= n * 2; i++) cout << sum1[i] << " " << sum2[i] << "\n";
	for (long long i = 1; i <= n; i++) {
		if (mn1[i] - sum1[i - 1] >= 0) ans[i] = 1;
		if (mn2[i] - sum2[i - 1] >= 0) ans[(n - i + 1) % n + 1] = 1;
	} 
	for (long long i = 1; i <= n; i++) if (ans[i]) res++;
	cout << res << '\n';
	for (long long i = 1; i <= n; i++) if (ans[i]) cout << i << " "; 
	return 0;
}
// 怎么优化判断可行呢？？？？要 O(1) 判断。。。。
// 感觉这题挺板的啊。。。
/*
预处理每个区间的最小值的位置 
呜呜呜呜怎么维护？？？？？？要是我知道怎么维护的话就可以 100pts了！！！ 
妈呀运气好差！！！脑子好晕想不起来怎么维护了。。。我记得学过的呜呜呜 
[l, r] 的最小值的位置是 k
if (sum1[k] - sum1[l - 1] > 0) 即可 
*/ 
/*
4
1 7 2 3
8 1 1 3
8
1 2 1 2 1 2 1 2
2 1 2 1 2 1 2 1
*/
/*
赛后注释：ber合着我就只是线段树 ans > it 写成了 ans < it ？？？？这是要气死我吗？？？ 
*/
```

【注释】：
1. 记得断环成链。
2. 在 Codeforces 提交时，记得删除 `freopen`。
3. 数组大小要开到 $2×10^5$（因为断环成链要复制一遍数组）。

**制作不易，支持一下作者大大吧qwq~**

---

### 题解 2：CF66E Petya and Post 题解

- 作者：Fireworks_Rise（UID 970993）
- 发布时间：2023-08-28 18:39
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/nq7t1v4q

# 分析题意

本题意在求在一个长度为 $n$ 的环中，从任意点出发，按照逆时针（或顺时针）的方向走，最终可以回到出发点的点的数目及其编号。

# 思路

遇到有环的题型，最好的解决方法就是开两倍的数列（即在原数列的末尾插入整个数列）。

讨论顺时针的方案：

观察题目，可知，每个站点的耗油量为 $p_i-d_i$ ，而是若能回到出发点，所剩的油量必然 $\ge 0$，所以可先预处理前缀和从 $1$ 出发到当前点的总耗油量。

由于在行驶的过程中，任一时刻油量都必须 $\ge 0$，进而题目转化为维护前缀和的最小值，此处方法很多，如线段树、 st 表都可以维护。

本蒟蒻则是采用了单调队列维护前缀和最小值。

逆时针的算法同上，最后把符合条件的点离线标记，最后处理编号即可。

# Code

贴上蒟蒻代码...


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e6+10;
int n,p[N],d[N],s[N];
int q[N],head,tail=-1;
bool flag[N];
signed main() {
    scanf("%lld",&n);
    for(int i=1;i<=n;i++)
        scanf("%lld",&p[i]);
    for(int i=1;i<=n;i++) {
    	scanf("%lld",&d[i]);
        s[i]=s[i+n]=p[i]-d[i];
    }
    for(int i=1;i<=n*2;i++) s[i]+=s[i-1];
    q[++tail]=n*2+1;
    for(int i=n*2;i>=0;i--) {
        if(q[head]>i+n) head++;
        if(i<n&&s[i]<=s[q[head]])
			flag[i+1]=1;
        while(head<=tail&&s[q[tail]]>=s[i]) tail--;
        q[++tail]=i;
    }
    d[0]=d[n];
    for(int i=1;i<=n;i++) s[i]=s[i+n]=p[i]-d[i-1];
    for(int i=1;i<=n*2;i++) s[i]+=s[i-1];
    head=0,tail=-1;
    q[++tail]=0;
    for(int i=1;i<=n*2;i++) {
        if(q[head]<i-n) head++;
        if(i>n&&s[i]>=s[q[head]])
    		flag[i-n]=1;
        while(head<=tail&&s[q[tail]]<=s[i]) tail--;
        q[++tail]=i;
    }
    int res=0;
    for(int i=1;i<=n;i++)
        if(flag[i]) res++;
    printf("%lld\n",res);
    for(int i=1;i<=n;i++) {
    	if(flag[i])
    		printf("%lld ",i);
	}
	printf("\n");
    return 0;
}
```

---

### 题解 3：CF66E 题解

- 作者：xkcdjerry（UID 298051）
- 发布时间：2023-12-17 00:39
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/o0duv15x

挺有意思一个题，反复优化朴素思路得到最终解。

提供一个不用单调队列，只用前后缀和的 $O(n)$ 做法。

首先显然顺时针走和逆时针走是一样的，解决了一个也就解决了另一个，所以后面以顺时针为例子。~~逆时针存在的唯一意义就是让代码长度翻倍~~

首先考虑最暴力的做法：对于每个点分别判定是否可行。  
判定方法是整个扫一圈，维护每段结束时的油量，如果每段结束时油量都 $\geqslant 0$ 那么就可行。  
每个点要花 $O(n)$ 的时间，总复杂度 $O(n^2)$。

---

考虑一下挖掘性质优化：

列一下对点 $1$，从每个点出发后即将达到下个点时的油量：  
$$a_1-b_1,a_2-b_2+a_1-b_1,\dots,a_n-b_n+a_{n-1}-b_{n-1}+\dots+a_1-b_1$$  
不妨令 $c_i=a_i-b_i$，则为：  
$$c_1,c_1+c_2,c_1+c_2+c_3,\dots,c_1+c_2+\dots+c_n$$  
即从点 $i$ 出发即将到达点 $i+1$ 时的油量就是 $\sum_{j=1}^i c_i$。
 
那么对于点 $2$ 呢：（注意下面的数组依然是从 $1$ 开始）  
$$\sum_{i=1}^n c_i, c_2, c_2+c_3, \dots , c_2+c_3+\dots+c_n$$

注意到什么了吗？这里除了第一个变成了 $\sum_{i=1}^n c_i$ 之外，别的都增加了 $-c_1$。  
原因也很好理解：  除了 $1$ 到 $2$ 的路油量外，每个开头都少耗了 $c_1$ 的油，而从 $1$ 到 $2$ 的油量变成了从 $2$ 到 $2$ 的油量，即转一整圈，花了 $\sum_{i=1}^n c_i$ 的油。

整理一下，我们需要做如下的操作：前缀加，后缀加，单点赋值，全局查最小值。  
显然可以线段树做，时间复杂度 $O(n \log n)$。

伪代码：
```c++
for(int i=1;i<=n;i++) c[i]=a[i]-b[i];
for(int i=1;i<=n;i++) f[i]=f[i-1]+c[i];
init(1,n,f);
for(int i=1;i<=n;i++)
{
    if(query_min()>=0) ans[i]=true;
    if(i!=1) add(1,i,-c[i]);
    if(i!=n) add(i,n,-c[i]);
    set(i,val[n]);
}
```

---

还能怎么优化呢？我们这次改为挖掘代码的性质。

我们发现既然在加法后给第 $i$ 位赋值了，那也就不用专门绕过它了。直接改为全局加，去除了麻烦的区间修改操作：

```c++
// ...clipped for brevity...
for(int i=1;i<=n;i++)
{
    if(query_min()>=0)
    add(-c[i]);
    set(i,val[n]);
}
```
到这里其实已经可以 $O(n)$ 做了：  
维护一个后缀最小值然后查询的时候给他加上全局加 tag。然后对于修出来的前缀维护一个最小值，每次全局加的时候给它也加，然后和新插入进来的值取 $\min$。（觉得文字不清楚的可以看[代码](https://codeforces.com/contest/66/submission/237527267)）

---

但是稍微再思考一下能得到一个更优雅的做法：

再次考虑，这个单点赋值性质非常的差：如果没有它我们就能够把全局加直接对整个数组打 tag 而不用分开维护。  
而如果我们知道此时第 $i$ 位的值，我们就能把单点赋值转化为单点加，这个就不影响全局加 tag 了。  
很巧，我们刚好知道：原来这里的值是 $\sum_{j=1}^i c_i$，而我们对于 $1 \sim i$ 之间的每个值 $j$ 都全局加了了一次 $-c_j$。换句话说，单点修改前位置 $i$ 的值恰好为 $0$。  
那么我们就可以把单点赋值转化为单点加 $\sum c_i$。

由于前缀每个点加的值都一样，那么只需要维护一个 $f$ 数组的前缀最小值 $g$ 和一个后缀最小值 $h$。可得以 $i$ 为起点的全局最小值就是：  
$$\min(g_{i-1}+\sum c_i,h_i)-\sum_{j=1}^i c_j$$

[提交记录](https://codeforces.com/contest/66/submission/237512425)

---

细节注意：  
由于 $b$ 数组代表的是从第 $i$ 个到第 $i+1$ 个的距离，所以计算逆时针的时候不能直接 `std::reverse`，会导致错位。  
要先把最后一个（原来的 $n$ 到 $1$）放到最前面然后再 `reverse`，这样仍然代表了数组中最后一个（即 $1$）到数组中第一个一个（即 $n$）的距离。  
而由于顺次距离的特性对齐任何一个就会全部对齐，所以显然其他的也不会错位。细节可见代码注释。

---

### 题解 4：题解 CF66E 【Petya and Post】

- 作者：JK_LOVER（UID 227824）
- 发布时间：2020-06-08 11:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s8w26iay

## 题意
求问一个环中满足逆时针走或者顺时针走，可以到达起点的点的个数和编号。
## 分析
根据题意我们可以写出朴素的 $O(n^3)$ 的暴力。
$$
ans = \sum_i^n[\sum_j^{i+n}\sum_{k=i}^{j}(A[k]-B[k]) >0]
$$
可以运用前缀和可以优化为 $O(n^2)$ 。
$$
ans = \sum_i^n[\sum_j^{i+n} sum[j] - sum[i-1]>0] 
$$
发现算法的瓶颈在于求出一个最小值，那么我们运用线段树或者 $st$ 表维护。复杂度为 $O(n\log n)$ 。
$$
ans = \sum_i^n[sum_{min} - sum_{i-1} >0] 
$$
代码就简单了。其实好像可以用单调队列优化到 $O(n)$ ，其中有个破环成链的小技巧。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
inline int read()
{
    int x=0,f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9')
    {
        if(ch=='-')
            f=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9')
    {
        x=x*10+ch-'0';
        ch=getchar();
    }
    return x*f;
}
const int N = 2e5+10;
int sum[N],st[N][23],n,ans;
int Query(int l,int r)
{
    int k=log2(r-l+1); 
    return min(st[l][k],st[r-(1<<k)+1][k]);
}
bool vis[N];
void work(int A[],int B[],int p)
{
	memset(sum,0,sizeof(sum));
	memset(st,0,sizeof(st));
	for(int i = 1;i <= n*2;i++)
	{
		if(i <= n)
		sum[i] = sum[i-1] + (A[i] - B[i]);
		else 
		sum[i] = sum[i-1] + (A[i-n] - B[i-n]);
		st[i][0] = sum[i];
	}
	for(int j=1;j<=21;j++)
    for(int i=1;i+(1<<j)-1<=2*n;i++)
        st[i][j]=min(st[i][j-1],st[i+(1<<(j-1))][j-1]);
    for(int i = 1;i <= n;i++)
    {
    	if(Query(i,i+n-1) - sum[i-1] < 0) continue;
    	if(!vis[i] && !p) 
    	{
    		vis[i] = 1;
    		ans++;
		}
		if(!vis[n-i+1] && p)
		{
			vis[n-i+1] = 1;
			ans++;
		}
	}
}
int A[N],B[N],C[N],D[N];
int main()
{
	n = read();
	for(int i = 1;i <= n;i++) A[i] = read();
	for(int i = 1;i <= n;i++) B[i] = read();
	work(A,B,0);
	for(int i = 1;i <= n/2;i++) 
	B[0] = B[n];
	for(int i = 1;i <= n;i++)
	C[i] = B[i-1],D[i] = A[i];
	for(int i = 1;i <= n;i++)
	B[i] = C[n-i+1];
	for(int i = 1;i <= n;i++)
	A[i] = D[n-i+1];
	work(A,B,1);
	cout<<ans<<endl;
	for(int i = 1;i <= n;i++)
	if(vis[i]) cout<<i<<" ";
}


```
[地址](https://www.luogu.com.cn/blog/xzc/solution-cf66e)

---

### 题解 5：题解：CF66E Petya and Post

- 作者：zxh_qwq（UID 919709）
- 发布时间：2026-01-03 14:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t8fza3vd

### CF66E 题解

#### 思路

下面只考虑顺时针情况，逆时针同理解决。

设每个节点有一个耗油量 $c_i=a_i-b_i$。

所以对于每个点 $i$ 能转完的条件是 $c_i\geq 0,c_i+c_{i+1}\geq 0,\cdots$。

维护一个前缀和最小值即可，ST 表即可。

#### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,a[214514],b[214514];
bool flag[214514];
int st[22][214514];
void build1(){
    for(int i=1;i<=20;i++){
        for(int j=1;j<=(n<<1);j++){
            st[i][j]=min(st[i-1][j],st[i-1][j+(1<<(i-1))]);
        }
    }
}
int req1(int l,int r){
    int len=r-l+1;
    int logs=-1;
    while(len){
        logs++;
        len>>=1;
    }
    return min(st[logs][l],st[logs][r-(1<<logs)+1]);
}

void build2(){
    for(int i=1;i<=20;i++){
        for(int j=1;j<=(n<<1);j++){
            st[i][j]=max(st[i-1][j],st[i-1][j+(1<<(i-1))]);
        }
    }
}
int req2(int l,int r){
    int len=r-l+1;
    int logs=-1;
    while(len){
        logs++;
        len>>=1;
    }
    return max(st[logs][l],st[logs][r-(1<<logs)+1]);
}
main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        a[i+n]=a[i];
    }
    for(int i=1;i<=n;i++){
        cin>>b[i];
        b[i+n]=b[i];
        st[0][i]=st[0][i+n]=a[i]-b[i];
    }
    for(int i=1;i<=(n<<1);i++){
        st[0][i]+=st[0][i-1];
    }
    build1();
    for(int i=1;i<=n;i++){
        int minn=req1(i,i+n-1);
        flag[i]|=(minn-st[0][i-1]>=0);
    }
    for(int i=n+1;i<=(n<<1);i++){
        st[0][i]=st[0][i-n]=a[i]-b[i-1];
    }
    for(int i=1;i<=(n<<1);i++){
        st[0][i]+=st[0][i-1];
    }
    build2();
    for(int i=n+1;i<=(n<<1);i++){
        int maxn=req2(i-n,i-1);
        flag[i-n]|=(st[0][i]-maxn>=0);
    }
    int ans=0;
    for(int i=1;i<=n;i++)ans+=flag[i];
    cout<<ans<<endl;
    for(int i=1;i<=n;i++)if(flag[i])cout<<i<<" ";
    return 0;
}
```

---

### 题解 6：CF66E题解

- 作者：_171829（UID 380660）
- 发布时间：2023-08-19 18:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lk3lj25m

# 1st 题意
在一个环中可以逆时针走或者顺时针走求可以 **到达起点** 的点的 **个数** 以及 **编号**。

# 2st 分析

首先分析一下：

$D_1=a_1-b_1$

$D_2=(a_1+a_2)-(b_1+b_2)$

$D_3=(a_1+a_2+a_3)-(b_1+b_2+b_3)$

$\dots\dots$

$D_n=(a_1+a_2+…+a_n)-(b_1+b_2+…+b_n)$

$∴x=\min(D(i))$

如果 $x \ge 0$ 那么从这个点走就一定 OK。

现在如果要走下一个点，就不需要从头到尾再算上一遍了。

$D_2=a_2-b_2$

$D_3=(a_2+a_3)-(b_2+b_3)$

$\dots\dots$

$D_n=(a_2+…+a_n)-(b_2+…+b_n)$

$D_1=(a_1+a_2+…+a_n)-(a_1+b_2+…+b_n)$

和前一次相比就是当前的值减去上一点的差值，除了 $D_1$ 例外，但由题意知这个点一定为 $0$ 符合条件。

那么把 **前一次的最小值** 减去 **那个点的差值** 就是下一个点的最小值了。


# 3rd code

```cpp
#include<iostream>
#include<cstring>
#include<algorithm>
using namespace std;
const int mm=1e5+9;
const int oo=1e9;
int a[mm],b[mm];
bool vis[mm];
int main()
{
  int n;
  while(cin>>n)
  { memset(vis,0,sizeof(vis));
    for(int i=0;i<n;++i)cin>>a[i];
    for(int i=0;i<n;++i)cin>>b[i];
    int mi=oo,z=0,mmi=oo,zz=0;
    for(int i=0;i<n;++i)
    {z+=a[i]-b[i];zz+=a[n-i-1]-b[(n-i-2+n)%n];
     mi=min(mi,z);mmi=min(mmi,zz);
    }
    int num=0;
    for(int i=0;i<n;++i)
    {
      if(mi>=0&&!vis[i+1])vis[i+1]=1,++num;//正方向
      if(mmi>=0&&!vis[n-i])vis[n-i]=1,++num;//逆方向
      mi-=a[i]-b[i];
      mmi-=a[n-i-1]-b[(n-i-2+n)%n];
    }
    cout<<num<<"\n";
    for(int i=0;i<=n;++i)
      if(vis[i])
      cout<<i<<" ";
    cout << endl;
  }
}
```

---

### 题解 7：CF66E

- 作者：_edge_（UID 208653）
- 发布时间：2022-06-13 23:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sj84fr4i

好题！

我们先来考虑一下暴力搞这个东西。

首先枚举一下要判定的点，那个点顺时针逆时针模拟一遍。

为了下面优化方便一点，我们这里统一将它断环为链，就是把环复制一遍，从一个端点开始到另外一个相同的端点这样一个区间。

暴力模拟一下这个过程，大概就是搞一个 $sum$ 存一下每一个 $a_i-b_i$。

当然这里顺时针和逆时针要稍微注意一下细节。

```cpp
#include <iostream>
#include <cstdio>
using namespace std;
const int INF=5e5+5; 
int n,a[INF],b[INF],ans[INF];
bool check1(int x) {
	int sum=0;
	for (int i=x;i<n+x;i++) {
		sum+=a[i]-b[i];
		if (sum<0) return false;
	}
	return true;
}
 
bool check2(int x) {
	int sum=0;
	for (int i=x+n;i>x;i--) {
		int p=i-1;if (p==0) p=n;
		sum+=a[i]-b[p];
		if (sum<0) return false;
	}
//	for (int i=n;i>x;i--) {
//		sum+=a[i]-b[i-1];
//		if (sum<0) return false;
//	}
	return true;
}
signed main()
{
	ios::sync_with_stdio(false);
	cin>>n;
	for (int i=1;i<=n;i++) cin>>a[i];
	for (int i=1;i<=n;i++) cin>>b[i];
	
	for (int i=n+1;i<=n*2;i++) a[i]=a[i-n];
	for (int i=n+1;i<=n*2;i++) b[i]=b[i-n];
	
	for (int i=1;i<=n;i++) {
		
		int l=check1(i);
		
		int k=check2(i);
		
		if (l || k) ans[++ans[0]]=i;
	}
	cout<<ans[0]<<"\n";
	for (int i=1;i<=ans[0];i++)
		cout<<ans[i]<<" ";
	return 0;
}
```

时间复杂度是 $O(n^2)$。

我们发现这个东西好像不太好优化，因为它关于的是 $a$ 和 $b$ 两个序列。

为了方便，以下的描述都在顺时针下。

但是我们发现其实在 check 的时候只和 $a_i - b_i$ 有关，不妨把他们变成一个前缀和的样子。

然后你会发现它可以变成 $sum_{i \le j < i+n}-sum_{i-1} >0$ 的形式。

我们发现其实右边那个东西，在确定 $i$ 之后是一个定值。

然后我们又要找出不符合条件的，显然当前面那个取最小值的时候，如果符合条件，那么其他的都符合条件。

问题转化成维护 $sum_{i \le j < i+n}$ 的最小值。

这个东西用单调队列，线段树，各种各样的数据结构都可以维护。

然后这个问题就解决了，时间复杂度是 $O(n)$ 或者 $O(n \log n)$。

```cpp
#include <iostream>
#include <cstdio>
using namespace std;
const int INF=5e5+5; 
int n,a[INF],b[INF],ans[INF],sum1[INF],q1[INF],l1,r1,sum2[INF];
int q2[INF],l2,r2;
bool check1(int x) {
	int sum=-sum1[x-1];
	// 1 ~ n
	// 2 ~ n+1
	
	while (l1<=r1 && q1[l1]<x) l1++;
	while (l1<=r1 && sum1[q1[r1]]>=sum1[n+x-1]) r1--;
	q1[++r1]=n+x-1;
	
//	for (int i=x;i<n+x;i++) {
//		int kk=sum+sum1[i];
//		if (kk<0) return false;
//	}
	
	if (sum+sum1[q1[l1]]<0) return false;
	
	// ... a[x]-b[x]
	// ... a[x]-b[x]+a[x+1]-b[x+1]
	// 
	return true;
}

bool check2(int x) {
	int sum=sum2[x+n];
	// 1~n
	// 2~n+1
	
	while (l2<=r2 && q2[l2]<x) l2++;
	while (l2<=r2 && sum2[q2[r2]]<=sum2[n+x-1]) r2--;
	q2[++r2]=n+x-1;
	
//	for (int i=x+n;i>=x+1;i--) {
//		int kk=sum-sum2[i-1];
//		if (kk<0) return false;
//	}
	int kk=sum-sum2[q2[l2]];
	if (kk<0) return false;
	return true;
}
signed main()
{
	ios::sync_with_stdio(false);
	cin>>n;
	for (int i=1;i<=n;i++) cin>>a[i];
	for (int i=1;i<=n;i++) cin>>b[i];
	
	for (int i=n+1;i<=n*2;i++) a[i]=a[i-n];
	for (int i=n+1;i<=n*2;i++) b[i]=b[i-n];
	
	for (int i=1;i<=n*2;i++) sum1[i]=sum1[i-1]+a[i]-b[i];l1=1;
	for (int i=1;i<=n*2;i++) sum2[i]=sum2[i-1]+a[i]-b[i-1];l2=1;
	
	
	for (int i=1;i<n;i++) {
		while (l1<=r1 && sum1[q1[r1]]>=sum1[i]) r1--;
		q1[++r1]=i;
	}
	
	for (int i=1;i<n;i++) {
		while (l2<=r2 && sum2[q2[r2]]<=sum2[i]) r2--;
		q2[++r2]=i;
	}
	
	for (int i=1;i<=n;i++) {
		int l=check1(i);
		int k=check2(i);
		if (l || k) ans[++ans[0]]=i;
	}
	cout<<ans[0]<<"\n";
	for (int i=1;i<=ans[0];i++)
		cout<<ans[i]<<" ";
	return 0;
}
```

---

### 题解 8：题解：CF66E Petya and Post

- 作者：CMWabc123（UID 1260931）
- 发布时间：2026-01-03 14:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/iu3iz26y

首先考虑如何把 $a_i$ 和 $b_i$ 变为一个值。不难想到，我们可以定义净收益，但是需要根据顺时针和逆时针分类讨论。

1.**顺时针方向**：我们定义净收益 $c_i=a_i-b_i$，那么有：
+ 从起点 $s$ 出发，到达第 $t$ 个邮局（加油前）的油量为 $\sum^{t-1}_{k=s}c_k$（下标循环）。
+ 要求所有前缀和 $\ge 0$，即 $\forall m\in [1,n]$，$\sum^{m-1}_{k=0}c_{\left(s+k-1\right)\bmod n+1}\ge 0$。

2.**逆时针方向**：我们定义净收益 $d_i=a_i-cost_i$，其中 $cost_i$ 为 $i$ 到 $i-1$ 的油耗，那么有：

+ 对于 $i=1$，$cost_1=b_n$。
+ 对于 $i>1$，$cost_i=b_{i-1}$。


然后可以发现，逆时针可以转化为顺时针。具体的，我们可以定义 $rd_i=d_{n-i+1}$。

接下来就容易了。首先，先求出 $c$，再根据处理环的通用方法，重复两遍。并求出前缀和 $sum$。

对于每个起点 $s\in [1,n]$，检查 $sum_{s-1}$ 是否为区间 $[s,s+n-1]$ 的最小值。这个可以单调队列维护。

逆时针同理。

时间复杂度 $O(n)$。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N=200010;
int n;
long long a[N],b[N],c[N],C[N<<1],d[N],rd[N],D[N<<1],ps[N<<1],ps2[N<<1];
bool ok1[N],ok2[N];
int q[N<<1];
int main() {
	cin>>n;
	for(int i=1; i<=n; i++)cin>>a[i];
	for(int i=1; i<=n; i++)cin>>b[i];
	for(int i=1; i<=n; i++)c[i]=a[i]-b[i];
	for(int i=1; i<=2*n; i++)C[i]=c[(i-1)%n+1];
	ps[0]=0;
	for(int i=1; i<=2*n; i++)ps[i]=ps[i-1]+C[i];
	int h=0,t=-1;
	for(int i=1; i<=2*n; i++) {
		while(h<=t&&ps[i]<=ps[q[t]])t--;
		q[++t]=i;
		if(q[h]<i-n+1)h++;
		if(i>=n) {
			int l=i-n+1;
			if(l<=n&&ps[l-1]<=ps[q[h]])ok1[l]=1;
		}
	}
	d[1]=a[1]-b[n];
	for(int i=2; i<=n; i++)d[i]=a[i]-b[i-1];
	for(int i=1; i<=n; i++)rd[i]=d[n+1-i];
	for(int i=1; i<=2*n; i++)D[i]=rd[(i-1)%n+1];
	ps2[0]=0;
	for(int i=1; i<=2*n; i++)ps2[i]=ps2[i-1]+D[i];
	h=0,t=-1;
	for(int i=1; i<=2*n; i++) {
		while(h<=t&&ps2[i]<=ps2[q[t]])t--;
		q[++t]=i;
		if(q[h]<i-n+1)h++;
		if(i>=n) {
			int l=i-n+1;
			if(l<=n&&ps2[l-1]<=ps2[q[h]])ok2[n+1-l]=1;
		}
	}
	int cnt=0;
	for(int i=1; i<=n; i++)if(ok1[i]||ok2[i])cnt++;
	cout<<cnt<<'\n';
	for(int i=1; i<=n; i++)if(ok1[i]||ok2[i])cout<<i<<' ';
	return 0;
}
```

---

### 题解 9：题解：CF66E Petya and Post

- 作者：yr409892525（UID 1094030）
- 发布时间：2025-08-07 23:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9ldoaj1i

## 题解：CF66E Petya and Post
首先想到断环成链，而且顺时针和逆时针分别考虑。           

有边权，也有点权，且确定方向，不妨把边权转换成点权。        

这样问题成了，给定一个 $2\times n$ 数组 $a$，求出有多少个 $1\le i \le n$ 的坐标，使得 $a_i,a_i + a_{i+1},a_i+a_{i+1}+a_{i+2}\dots\,\dots \ge0$。            

容易想到求出这些数的最小值，转换成最小值 $\ge 0$。          

直接使用单调队列求解。
```cpp
#include<bits/stdc++.h>

using namespace std;
using Pii = pair<int,int>;

const int kMaxN = 2e5 + 1;

int n, s[kMaxN], a[kMaxN], b[kMaxN];
priority_queue<Pii, vector<Pii>, greater<Pii>> q;
set<int> m;

int main() {
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
	}
	for (int i = 1; i <= n; i++) {
		cin >> b[i];
	}
	for (int i = 1; i <= n; i++) {
		s[i] = s[i + n] = a[i] - b[i];
	}
	for (int i = 1; i < n + n; i++) {
		s[i] += s[i - 1];
		q.push({s[i], i});
		if (i >= n) {
			for (;q.top().second <= i - n; q.pop()) {}
			if (q.top().first - s[i - n] >= 0) {
				m.insert(i - n + 1);
			}
		}
	}
	for (;q.size(); q.pop()) {}
	for (int i = n; i >= 1; i--) {
		s[i] = s[i + n] = a[i] - b[(i - 2 + n) % n + 1];
	}
	for (int i = n + n; i >= 2; i--) {
		s[i] += s[i + 1];
		q.push({s[i], i});
		if (i <= n + 1) {
			for (;q.top().second >= i + n; q.pop()) {}
			if (q.top().first - s[i + n] >= 0) {
				m.insert((i - 2) % n + 1);
			}
		}
	}
	cout << m.size() << "\n";
	for (int i : m) {
		cout << i << " ";
	}
	return 0;
}
```

---

### 题解 10：CF66E Petya and Post

- 作者：Tx_Lcy（UID 253608）
- 发布时间：2022-10-11 09:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kmmfkrbs

[题目传送门](https://www.luogu.com.cn/problem/CF66E)
## 思路
给出一种比较暴力的做法。

先考虑搞出正向的答案。

显然，若从 $1$ 开始，则到达每一个加油站的时的和为 $a_1-b_1,a_1-b_1+a_2-b_2,a_1-b_1+a_2-b_2+a_3-b_3,...$

若这些数中有一个 $<0$，那么这个位置就不符合。

我们发现直接处理是 $O(n^2)$ 的。

考虑用数据结构优化。

先列出从 $2,3$ 开始的和：

+ $2:$ $a_2-b_2,a_2-b_2+a_3-b_3,a_2-b_2+a_3-b_3+a_4-b_4,...$
+ $3:$ $a_3-b_3,a_3-b_3+a_4-b_4,a_3-b_3+a_4-b_4+a_5-b_5,...$

我们发现这些柿子大部分都是一样的，所以可以考虑线段树乱搞。

设 $d_i$ 表示每一个位置的和。

假设当前是从 $i$ 开始，那么我们该如何转到从 $i+1$ 开始呢？就直接给除 $i$ 以外的点 $\verb!update!$ 一个 $-(a_i-b_i)$，然后把 $i$ 改成 $d_n$ 即可。

这个请读者自行理解，比较简单。

倒向的直接 $\verb!reverse!$ 即可，注意要清空线段树的 $\verb!lazy!$ 标记，~~我就是因为这个调了一个小时~~。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int const N=1e5+10;
int d[N];
struct Segment_Tree{
    #define ls (x<<1)
    #define rs (x<<1|1)
    #define mid ((l+r)>>1)
    int c[N<<2],lazy[N<<2];
    inline void build(int x,int l,int r){
        if (l==r){c[x]=d[l];return;}
        build(ls,l,mid);build(rs,mid+1,r);
        c[x]=min(c[ls],c[rs]);
    }
    inline void pushdown(int x){
        c[ls]-=lazy[x];c[rs]-=lazy[x];
        lazy[ls]+=lazy[x];lazy[rs]+=lazy[x];
        lazy[x]=0;
    }
    inline void update(int x,int l,int r,int ll,int rr,int v){
        if (ll<=l && r<=rr){lazy[x]+=v;c[x]-=v;return;}
        pushdown(x);
        if (ll<=mid) update(ls,l,mid,ll,rr,v);
        if (mid<rr) update(rs,mid+1,r,ll,rr,v);
        c[x]=min(c[ls],c[rs]);
    }
}T;
int a[N],b[N],cc[N];
int main(){
    int n;
    //读入
    int num=0;vector<int>ans;
    for (int i=1;i<=n;++i) d[i]=d[i-1]+a[i]-b[i];
    num=d[n];
    T.build(1,1,n);
    for (int i=1;i<=n;++i){
        if (T.c[1]>=0) ans.push_back(i);
        if (i!=1) T.update(1,1,n,1,i-1,a[i]-b[i]);
        if (i!=n) T.update(1,1,n,i+1,n,a[i]-b[i]);
        int now=num-(a[i]-b[i]);
        T.update(1,1,n,i,i,-now);
    }
    for (int i=1;i<=n;++i) cc[i]=b[i];
    int now=b[n];
    for (int i=1;i<n;++i) b[i+1]=cc[i];
    b[1]=now;//因为 b[i] 表示 i 到 i+1 的 dis，所以倒置的时候会出现一点问题，需要整体位移
    reverse(a+1,a+n+1);
    reverse(b+1,b+n+1);
    memset(T.c,0,sizeof(T.c));
    memset(T.lazy,0,sizeof(T.lazy));
    memset(d,0,sizeof(d));
    num=0;
    for (int i=1;i<=n;++i) d[i]=d[i-1]+a[i]-b[i];
    num=d[n];
    T.build(1,1,n);
    for (int i=1;i<=n;++i){
        if (T.c[1]>=0) ans.push_back(n-i+1);
        if (i!=1) T.update(1,1,n,1,i-1,a[i]-b[i]);
        if (i!=n) T.update(1,1,n,i+1,n,a[i]-b[i]);
        int now=num-(a[i]-b[i]);
        T.update(1,1,n,i,i,-now);
    }
    sort(ans.begin(),ans.end());
    ans.erase(unique(ans.begin(),ans.end()),ans.end());
    io.writeln(ans.size());
    for (auto i:ans) io.write(i),io.push(' ');
    io.push('\n');
    return 0;
}
```

---

