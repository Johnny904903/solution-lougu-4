# AT_joi2015ho_e 城壁 (Rampart)

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：10000 ms
- 内存限制：524288 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2015ho_e

## 题目描述

历史学者 JOI 教授正在研究曾经存在的 IOI 王国。

根据以往的调查，IOI 王国呈现为一个被划分为纵向 $H$ 行、横向 $W$ 列的矩形区域。IOI 王国的首都为了防御，被城墙包围着。

IOI 王国首都的城墙形状如下所述。城墙有一个被称为“大小”的数值。大小为 $s$（$s \geq 3$）的城墙，是指从 $s \times s$ 的正方形区域中，去除内部的 $(s-2) \times (s-2)$ 的正方形区域后剩下的部分。

调查显示，首都城墙的大小至少为 $L$。此外，已知 IOI 王国的某些格子上没有城墙。

JOI 教授为了进一步研究，想知道作为城墙可能存在的方案有多少种。

## 输入格式

请从标准输入读取以下数据。

- 第 $1$ 行包含四个整数 $H,\ W,\ L,\ P$，用空格隔开。表示 IOI 王国被划分为 $H$ 行 $W$ 列的矩形，城墙的大小至少为 $L$，并且有 $P$ 个格子已知没有城墙。
- 接下来的 $P$ 行中，第 $i$ 行（$1 \leq i \leq P$）包含两个整数 $A_i,\ B_i$，用空格隔开。表示从上到下第 $A_i$ 行，从左到右第 $B_i$ 列的格子已知没有城墙。

## 输出格式

请输出一个整数，表示作为城墙可能存在的方案数。

## 样例

### 样例输入 #1

```text
5 5 3 2
2 2
4 3
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
7 8 4 3
2 2
3 7
6 5
```

### 样例输出 #2

```text
13
```

### 样例输入 #3

```text
4000 4000 1234 4
1161 3028
596 1892
3731 2606
702 1530
```

### 样例输出 #3

```text
7050792912
```

## 提示

## 任务

给定 IOI 王国的大小、城墙的最小大小，以及已知没有城墙的格子的信息，请编写程序，求出作为城墙可能存在的方案数。

## 限制

所有输入数据满足以下条件。

- $1 \leq H \leq 4000$。
- $1 \leq W \leq 4000$。
- $3 \leq L \leq H$ 且 $3 \leq L \leq W$。
- $0 \leq P \leq 100\,000$。
- $1 \leq A_i \leq H$（$1 \leq i \leq P$）。
- $1 \leq B_i \leq W$（$1 \leq i \leq P$）。
- $(A_i, B_i) \neq (A_j, B_j)$（$1 \leq i < j \leq P$）。

## 子任务

### 子任务 1 [4 分]

满足以下条件。

- $H \leq 500$。
- $W \leq 500$。

### 子任务 2 [16 分]

- $0 \leq P \leq 10$。

### 子任务 3 [80 分]

没有额外限制。

## 样例解释 1

在此输入样例中，作为城墙可能存在的方案有以下 $4$ 种。用 `×` 表示已知没有城墙的格子。  
![](https://img.atcoder.jp/joi2015ho/e-1.png)

## 样例解释 2

-

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：at2436

- 作者：极寒神冰（UID 115779）
- 发布时间：2021-10-08 12:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uznhekn0

将不存在城墙的格子看作 $0$ ，有城墙的格子看作 $1$。

令 $R_{i,j},L_{i,j},U_{i,j},D_{i,j}$​ 表示一个格子能向右/左/上/下延伸的长度，这几个量都可以在 $\mathcal O(n\times m)$ 的时间内预处理得到。

假设当前有一个左下角为 $(sx,sy)$，右上角为 $(tx,ty)$ 边长为 $d=tx-sx+1=ty-sy+1$ 的正方形满足为一个合法的城墙，当且仅当 $d\ge L$ 且 $\min(R_{sx,sy},U_{sx,sy})\ge d$ 且 $\min(L_{tx,ty},D_{tx,ty})\ge d$。

 由于此时一定有 $sx+sy=tx+ty$，因此可以按照 $x+y$ 即行号列号之和来枚举每条对角线。

考虑固定 $k=x+y$​，对于每组 $x_0+y_0=k$​，需要快速求出有多少 $x$​ 满足上述条件。

由于 $d=x_0-x+1$​，因此上面的条件可以转化为 $x_0-\min(R_{x_0,y_0},U_{x_0,y_0})+1\le x\le x_0-L+1\and \min(L_{x,y},D_{x,y})+x-1\ge x_0$

因此对于每一个格子创建点 $(x,\min(L_{x,k-x},D_{x,k-x})+x-1)$​，那么每次询问就变成了一个二维数点问题，树状数组解决即可。

时间复杂度 $\mathcal O(nm\log \min(n,m))$​

```int n,m,l,k;
int n,m,l,k;
int L[4444][4444],R[4444][4444],U[4444][4444],D[4444][4444];
int za[4444][4444];
vector<int>v[4444];

int val[4444];
inline void add(int x,int k)
{
    for(;x<=m;x+=(x&(-x))) val[x]+=k;
}
inline int query(int x)
{
    int ret=0;
    for(;x;x-=(x&(-x))) ret+=val[x];
    return ret;
}
signed main()
{
    n=read(),m=read(),l=read(),k=read();
    R(i,1,k)
    {
        int x=read(),y=read();
        za[x][y]=1;
    }
    R(i,1,n) R(j,1,m) if(!za[i][j]) L[i][j]=L[i][j-1]+1,U[i][j]=U[i-1][j]+1;
    L(i,1,n) L(j,1,m) if(!za[i][j]) R[i][j]=R[i][j+1]+1,D[i][j]=D[i+1][j]+1;
    R(i,1,n) R(j,1,m) ckmin(L[i][j],D[i][j]),ckmin(R[i][j],U[i][j]);
    ll ans=0;
    R(s,2,n+m)
    {
        int sx=1,sy=s-1;
        if(sy>m) sx+=sy-m,sy=m;
        for(int x=sx,y=sy;x<=n&&y>=1;++x,--y) v[y-L[x][y]].pb(y),add(y,1);
        for(int x=sx,y=sy;x<=n&&y>=1;++x,--y)
        {
            for(int tt:v[y]) add(tt,-1);
            if(R[x][y]>=l) ans+=query(y+R[x][y]-1)-query(y+l-2);
        }               
        R(i,1,m) v[i].clear(),val[i]=0;
    }
    printf("%lld\n",ans);
}
```

---

### 题解 2：题解 AT2436 【城壁 (Rampart)】

- 作者：Rusalka（UID 151601）
- 发布时间：2020-05-30 16:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/op9xijci

## 题意简述

- 给定一张 $H \times W $ 的网格图，其中有 $P$ 个被标记的点，求边长为 $L$ 或以上的正方形的个数，要求正方形的边不得经过被标记的点。

- $1 \le H,W \le 4000$, $1 \le P \le 10^5$

## 分析与解答

考虑枚举合法正方形的左下端点 $(i,j)$ 和正方形边长 $len$ ，由此可以得到右上端点 $(i+len-1,j+len-1)$。

考虑什么条件下枚举到的正方形才能被计入答案。

记 $left,right,up,down$ 数组，分别表示点 $(i,j)$ 向左/右/上/下最多能延伸多少长度，并且不遇到被标记的点。

$left,right,up,down$ 数组可以通过 $\Theta(nm)$ 递推得到。

记 $lu_{i,j}=\min(light_{i,j},up_{i,j})$, $rd_{i,j}=\min(right_{i,j},down_{i,j})$  
$x = i+len-1$，$y=j+len-1$

那么必须当 $lu_{i,j} \ge len$ 且 $rd_{x,y} \ge len$ 且 $len \ge L$ 时，这个正方形才能被计入答案。

也就是说对于 $(i,j)$，我们需要求出有多少个点 $i+len-1$, $j+len-1$ 满足 $rd_{i+len-1,j+len-1} \ge len$。

这个问题就可以用主席树解决。

时间复杂度 $\Theta(nm \log_2 (\max(n,m)))$

## Code

```cpp
#include <cstdio>
#include <iostream>
#include <cstring>

using namespace std;

typedef long long ll;
const int MAXN = 4010;

int n, m, l, k, a[MAXN][MAXN];
int ld[MAXN][MAXN], rd[MAXN][MAXN], ud[MAXN][MAXN], dd[MAXN][MAXN];

struct node{
	int lc, rc, val;
}t[MAXN*40];
int rt[MAXN], cnt = 0;
void update(int l, int r, int &now, int ver, int pos)
{
	t[now = ++cnt] = t[ver];
	++t[now].val;
	if(l == r) return ;
	int mid = l+r>>1;
	if(pos <= mid) update(l, mid, t[now].lc, t[ver].lc, pos);
	else update(mid+1, r, t[now].rc, t[ver].rc, pos);
}
int query(int l, int r, int x, int y, int ql, int qr)
{
	if(l >= ql && r <= qr) return t[y].val - t[x].val;
	int mid = l+r>>1;
	int res = 0;
	if(ql <= mid) res += query(l, mid, t[x].lc, t[y].lc, ql, qr);
	if(qr >= mid+1) res += query(mid+1, r, t[x].rc, t[y].rc, ql, qr);
	return res;
}

int d1[MAXN], d2[MAXN], tot;

inline int calc()
{
	const int maxn = max(n, m);
	cnt = 0;
	for(int i=1;i<=tot;i++)
		update(-maxn, maxn, rt[i], rt[i-1], d2[i]-i-1);
	int res = 0;
	for(int i=1;i<=tot;i++)
	{
		int nl = i+l-1, nr = i+d1[i]-1;
		if(nl > nr) continue;
		res += query(-maxn, maxn, rt[nl-1], rt[nr], -i, maxn);
	}
	return res;
}

int main()
{
	scanf("%d%d%d%d",&n,&m,&l,&k);
	for(int i=1;i<=k;i++)
	{
		int x, y;
		scanf("%d%d",&x,&y);
		a[x][y] = 1;
	}
	for(int i=1;i<=n;i++)
		for(int j=1;j<=m;j++)
		{
			ld[i][j] = a[i][j]?0:ld[i][j-1]+1;
			ud[i][j] = a[i][j]?0:ud[i-1][j]+1;
		}
	for(int i=n;i>=1;i--)
		for(int j=m;j>=1;j--)
		{
			rd[i][j] = a[i][j]?0:rd[i][j+1]+1;
			dd[i][j] = a[i][j]?0:dd[i+1][j]+1;
		}
	for(int i=1;i<=n;i++)
		for(int j=1;j<=m;j++)
			a[i][j] = 0;
	ll ans = 0;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=m;j++)
		{
			if(a[i][j]) continue;
			int x = i, y = j;
			tot = 0;
			while(x <= n && y <= m)
			{
				a[x][y] = 1;
				d1[++tot] = min(rd[x][y], dd[x][y]);
				d2[tot] = min(ld[x][y], ud[x][y]);
				++x, ++y;
			}
			ans += calc();
		}
	printf("%lld\n",ans);
	return 0;
}
```

---

