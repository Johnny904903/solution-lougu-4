# AT_kupc2020_f GRIDMST

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 贪心, 二分, 排序, 生成树, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_kupc2020_f

## 题目描述

有一个顶点按 $H$ 行 $W$ 列排列的网格图。

从上往下第 $i$ 行，从左往右第 $j$ 列的顶点记作 $(i, j)$，其中 $1 \leq i \leq H,\ 1 \leq j \leq W$。

有四个**广义单调不减**的正整数序列 $A, B, C, D$，它们的长度分别为 $H-1, W, H, W-1$。

顶点 $(i, j)$ 与顶点 $(i+1, j)$ 之间有一条无向边，权值为 $A_i + B_j$，其中 $1 \leq i \leq H-1,\ 1 \leq j \leq W$。

顶点 $(i, j)$ 与顶点 $(i, j+1)$ 之间有一条无向边，权值为 $C_i + D_j$，其中 $1 \leq i \leq H,\ 1 \leq j \leq W-1$。

除此之外没有其他边。

请计算该图的最小生成树所包含的边权之和。

## 输入格式

输入通过标准输入给出，格式如下：

> $H$ $W$ $A_1$ $A_2$ $\ldots$ $A_{H-1}$ $B_1$ $B_2$ $\ldots$ $B_W$ $C_1$ $C_2$ $\ldots$ $C_H$ $D_1$ $D_2$ $\ldots$ $D_{W-1}$

## 输出格式

输出该网格图的最小生成树所包含的边权之和。

注意，答案可能超出 32 位整数范围。

## 样例

### 样例输入 #1

```text
2 3
1
1 3 6
1 4
1 2
```

### 样例输出 #1

```text
17
```

### 样例输入 #2

```text
4 3
1 13 15
3 6 11
3 6 6 11
9 17
```

### 样例输出 #2

```text
173
```

## 提示

## 限制条件

- $2 \leq H \leq 10^5$
- $2 \leq W \leq 10^5$
- $1 \leq A_i \leq 10^6\ (1 \leq i \leq H-1)$
- $1 \leq B_j \leq 10^6\ (1 \leq j \leq W)$
- $1 \leq C_i \leq 10^6\ (1 \leq i \leq H)$
- $1 \leq D_j \leq 10^6\ (1 \leq j \leq W-1)$
- $A_i \leq A_{i+1}\ (1 \leq i \leq H-2)$
- $B_j \leq B_{j+1}\ (1 \leq j \leq W-1)$
- $C_i \leq C_{i+1}\ (1 \leq i \leq H-1)$
- $D_j \leq D_{j+1}\ (1 \leq j \leq W-2)$

## 样例解释 1

![](https://img.atcoder.jp/kupc2020/gridmst-sample.png)

给定的图如上图所示。该图的最小生成树所包含的边权之和为 $17$。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_kupc2020_f GRIDMST

- 作者：HKW0202（UID 463846）
- 发布时间：2024-12-30 22:59
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3ui60dyo

## 前言 
这是我们模拟赛的第一题，场上没开 $\operatorname{int128}$ 喜提挂分。
## 思路 
我们可以根据样例手绘一张图，然后按照最小生成树的做法，每次选择最短边，我们会发现：
 - 对于用 $a _ {i - 1} + b _ j$ 表示的边和用 $c _ i + d _ {j - 1}$ 表示的边必须选一条。

所以，当 $a _ {i - 1} + b _ j < c _ i + d _ {j - 1}$ 时，我们要选择前者，反之亦然。

但是这个做法是 $O ( n m ) $ 的，显然无法通过这道题，考虑优化。

将 $a _ {i - 1} + b _ j < c _ i + d _ {j - 1}$ 移项。

得到 $b _ j - d _ {j - 1} < c _ i - a _ {i - 1}$ 这个式子，就可以优化了。

我们可以预处理出 $c _ i - a _ {i - 1}$ 部分，并将其排序，遍历每一个 $j$ 的时候二分查找即可，具体见代码实现。

时间复杂度 $ O(n \log{m})$ 或 $O(m \log{n})$。

## Code

```cpp
#include<bits/stdc++.h>
#define int long long
#define qwq ios::sync_with_stdio(0),cin.tie(0),cout.tie(0)
#define pii pair<int,int>
using namespace std;
const int N=1e6+10;
int n,m,a[N],b[N],c[N],d[N],s1[N],s2[N],s3[N];
__int128 ans;
struct node{
	int s,id;
	bool operator <(const node &a)const {
		return s<a.s;
	}
}s[N];
signed main(){
	qwq;
	freopen("mst.in","r",stdin);
	freopen("mst.out","w",stdout);
	cin>>n>>m;
	for(int i=1;i<n;i++){
		cin>>a[i];
		ans+=a[i];
	}
	for(int i=1;i<=m;i++)cin>>b[i];
	ans+=(n-1)*b[1];
	for(int i=1;i<=n;i++)cin>>c[i];
	ans+=(m-1)*c[1];
	for(int i=1;i<m;i++){
		cin>>d[i];
		ans+=d[i];
	}
	for(int i=1;i<n;i++)s[i].s=c[i+1]-a[i],s[i].id=i;
	sort(s+1,s+n);
	for(int i=1;i<n;i++)s3[i]=s[i].s;
	for(int i=1;i<n;i++)s1[i]=s1[i-1]+a[s[i].id];
	for(int i=1;i<n;i++)s2[i]=s2[i-1]+c[s[i].id+1];//前缀和处理 a 数组与 c 数组
	for(int j=1;j<m;j++){
		int k=lower_bound(s3+1,s3+n,b[j+1]-d[j])-s3;
		ans+=s2[k-1];
		ans+=(k-1)*d[j];
		ans+=s1[n-1]-s1[k-1];
		ans+=(n-k)*b[j+1];
	}
// 这下面是快写部分
	__int128 cnt=1;
	while(1){
		if(ans/cnt>0)cnt*=10;
		else break;
	}
	cnt/=10;
	while(cnt){
		cout<<char(ans/cnt+48);
		ans-=ans/cnt*cnt;
		cnt/=10;
	}
	return 0;
}
```

第一次写题解，求通过 orz。

---

### 题解 2：题解：AT_kupc2020_f GRIDMST

- 作者：chord45（UID 548270）
- 发布时间：2024-12-31 21:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5bbop8wc

有一点思维难度，建议评绿。

每个网格点的父亲节点必然是其上下左右相邻的一个格子，由于  $A,B,C,D$ 均单调不降，所以选上面的和左边的显然不劣于右边的和下面的。

首先，若是第一行或第一列，显然只能连向它上面或左边，接下来我们考虑格子 $(i,j)(i,j\neq1)$。它向上面连边的边权是 $A_{i-1}+B_j$，向左边连边的边权是 $C_i+D_{j-1}$。我们要求的就是 $\sum\limits_{i=2}^{n}\sum\limits_{j=2}^{m}\min(A_{i-1}+B_j,C_i+D_{j-1})$。

考虑移项，$\min(A_{i-1}+B_j,C_i+D_{j-1})=\min(A_{i-1}-C_i,D_{j-1}-B_{j})+C_i+B_j$。这样我们就把 $n,m$ 分离了。我们设 $l_i=A_{i-1}-C_i,r_i=D_{i-1}-B_{i}$，那么原式变为 $\sum\limits_{i=2}^{n}\sum\limits_{j=2}^{m}\min(l_i,r_j)+(n-1)\times\sum\limits_{i=2}^{m}b_i+(m-1)\times\sum\limits_{i=2}^{n}c_i$。后两项易处理，我们考虑前一项。

我们考虑对每个 $l_i$ 与 $r_i$ 算贡献，不妨规定若 $l_i=r_j$，贡献算在 $l_i$ 上。则我们只需对每个 $l_i$ 找到有多少个 $r_j\le l_i$，对每个 $r_i$ 找到有多少个 $l_j<r_i$ 即可。可以排序后扫一遍计算答案。

注意最后还需算上第一行与第一列的边权和，代码细节不多，放心食用。

```cpp
#include<bits/stdc++.h>
#define int long long
 #define gc getchar
//char buf[1<<20],*p1,*p2;
//#define gc() (p1==p2&&(p2=(p1=buf)+fread(buf,1,1<<20,stdin),p1==p2)?EOF:*p1++)
#define R read()
using namespace std;
int read()
{
	int x=0,f=1;
	char c=gc();
	while(c>'9'||c<'0'){if(c=='-') f=-1;c=gc();}
	while(c>='0'&&c<='9') x=(x<<1)+(x<<3)+c-48,c=gc();
	return x*f;
}
void write(int x,char xx)
{
	static int st[35],top=0;
	if(x<0){x=-x;putchar('-');}
	do
	{
		st[top++]=x%10,x/=10;
	}while(x);
	while(top) putchar(st[--top]+48);
	putchar(xx);
}
#define N 1000010
int n,m,a[N],b[N],c[N],d[N],sum1,sum2,l[N],r[N],ans1,ans2,ans;
void solve()
{
	for(int i=2;i<=n;i++) l[i-1]=a[i-1]-c[i];
	for(int i=2;i<=m;i++) r[i-1]=d[i-1]-b[i];
	sort(l+1,l+n),sort(r+1,r+m);int now=1;
	for(int i=1;i<n;i++)
	{
		while(now<m&&r[now]<=l[i]) now++;
		ans+=(m-now)*l[i];
	}
	now=1;
	for(int i=1;i<m;i++)
	{
		while(now<n&&l[now]<r[i]) now++;
		ans+=(n-now)*r[i];
	}
	for(int i=2;i<=m;i++) ans+=b[i]*(n-1);
	for(int j=2;j<=n;j++) ans+=c[j]*(m-1);
}
signed main()
{
	n=R,m=R;
	for(int i=1;i<n;i++) a[i]=R,sum1+=a[i];
	for(int i=1;i<=m;i++) b[i]=R;
	for(int i=1;i<=n;i++) c[i]=R;
	for(int i=1;i<m;i++) d[i]=R,sum2+=d[i];
	solve();
	write(ans+sum1+sum2+(n-1)*b[1]+(m-1)*c[1],'\n');
	return 0;
}
```

---

### 题解 3：题解 [KUPC2020F] GRIDMST

- 作者：odt03（UID 385165）
- 发布时间：2024-08-08 16:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p8ubapi4

## 思路
首先我们根据贪心的策略，很容易想出来一定要把最上边的那一行和最左边的那一列全部连起来，剩下的点连向左边或者上边就可以了。$O(n ^ 2)$ 的暴力做法就是枚举每个点是连向左边还是上边，直接加上每个点的贡献就可以了。

对于 $O(n \log n)$ 的做法，我们就不能挨个考虑每个点连接的方向了。我们进而分析每个点连接的方向和数组 $a, b, c, d$ 的关系。
显然，我们选择连上面而不是左边时，满足：

$$
a_{i - 1} + b_j < c_i + d_{j - 1}
$$

移项，得

$$
a_{i - 1} - c_i < d_{j - 1} - b_j
$$

即

$$
d_{j - 1} - b_j > a_{i - 1} - c_i
$$

而对于每一行来说，$a_{i - 1} - c_i$ 是固定不变的。所以我们可以预处理好 $d_{j - 1} - b_j$ 的值，记作 $diff$，每次在 $diff$ 上二分 $a_{i - 1} - c_i$ 的值，这个值右边的所有数就是连向上面的，左边的所有数就是连向左边的，进而我们可以求出连向上面和左边的点的个数，分别记作 $n_U$ 和 $n_L$。

对于计算贡献，我们可以把 $a, c$ 和 $b, d$ 分开考虑。$a, c$ 的计算比较简单，我们只需要加上 $n_U$ 个 $a_{i - 1}$ 和 $n_L$ 个 $c_i$。$b, d$ 的处理比较麻烦一些，我们可以把 $b_j, d_{j - 1}, d_{j - 1} - b_j$，放在一个结构体里，按照 $diff$ 值排序之后，对 $b$ 和 $d$ 做前缀和，二分位置前的加上 $d$，位置后的加上 $b$ 就可以了，当然也有其他的方法，这里就不多说了。

## 代码

代码实现时需要注意一点小细节，自己想想就明白了。

[AC Record](https://atcoder.jp/contests/kupc2020/submissions/56457018)

---

