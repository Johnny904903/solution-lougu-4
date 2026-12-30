# AT_jsc2025_final_c Prefix Bounding Box, Mod, Minimize

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_jsc2025_final_c

## 题目描述

给定正整数 $N, M$ 和素数 $P$，以及 $Y = (Y_1, Y_2, \dots, Y_N)$，它是 $1$ 到 $N$ 的一个全排列。

对于 $1$ 到 $N$ 的一个全排列 $X = (X_1, X_2, \dots, X_N)$，定义函数 $f(X)$ 如下：

- 对于所有 $2 \leq k \leq N$ 的整数，定义 $B_k$ 为以下值：  
  - 对于集合 $S=\{(X_1,Y_1),(X_2,Y_2),\dots,(X_k,Y_k)\}$，在二维平面上画出这些点，取覆盖 $S$ 的、边与 $x$ 轴平行的最小面积的矩形，即集合 $S$ 的最小“包围盒”，记这个矩形面积模 $M$ 的余数为 $B_k$。
- $f(X) = \max(B_2, B_3, \dots, B_N)$

请你计算满足 $f(X)$ 最小的 $X$ 的个数，并对 $P$ 取模。

现在有 $T$ 组测试数据，请分别作答。

“包围盒”是指：对于给定点集 $S$，找一个边与坐标轴平行的最小矩形，恰好包含 $S$ 的所有点，且面积最小。

## 输入格式

输入通过标准输入给出，格式如下：

> $T$  
> 每组测试包含：$N$ $M$ $P$  
> $Y_1$ $Y_2$ … $Y_N$

## 输出格式

输出 $T$ 行。

第 $i$ 行输出第 $i$ 个测试用例，$f(X)$ 取得最小值的 $X$ 的个数，对 $P$ 取余。

## 样例

### 样例输入 #1

```text
4
4 6 998244353
2 3 4 1
13 1 10007
1 10 6 5 13 12 8 11 9 2 7 3 4
2 10000000 999999937
1 2
24 101 20250101
13 18 12 8 16 11 2 10 9 4 6 23 22 14 3 17 7 19 1 21 5 15 24 20
```

### 样例输出 #1

```text
12
4938
2
888752
```

## 提示

### 样例解释 1

对于第 $1$ 组测试，例如 $X = (3,1,4,2)$ 时，$(B_2, B_3, B_4) = (2, 0, 3)$，因此 $f(X) = 3$。$f(X)$ 的最小值是 $3$，满足 $f(X) = 3$ 的 $X$ 有 $12$ 个。

对于第 $2$ 组测试，对于所有 $X$，都有 $f(X) = 0$，因此答案为 $13!$ 对 $P=10007$ 取余。

### 数据范围

- $1 \leq T \leq 100$
- $2 \leq N \leq 3000$
- $1 \leq M \leq 10^7$
- $10^4 \leq P \leq 10^9$
- $P$ 是素数
- $Y$ 是 $1$ 到 $N$ 的全排列
- 所有测试用例中 $N$ 的总和不超过 $3000$
- 输入均为整数

由 ChatGPT 5 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_jsc2025_final_c Prefix Bounding Box, Mod, Minimize

- 作者：Kuzumi_47（UID 546872）
- 发布时间：2026-04-02 09:41
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1gz6tyy0

最大值最小，3000 的范围也像是能带 $\log$ 的，所以考虑直接二分，小于当前值 $mid$ 的部分才会有贡献。

考虑到面积就是横坐标极差和纵坐标极差的积，这个东西是可以直接维护的。

接下来考虑转移，设 $f_{i,j}$ 表示有 $i$ 个数已经放好，横坐标极差 +1 是 $j$，这里 +1 是为了转成位置数量，在只有一个点的时候方便表示。

接下来考虑转移，假设当前在放第 $i$ 个点，那么有两种情况：

一是放在已经有的一段区间 $j$ 的中间，方案数就是空位个数 $(j-i+1)$。

二是放在外面，这样区间就会扩大，对于特定的长度 $j,k$ 满足 $j<k$，从 $f_{i-1,j}$ 到 $f_{i,k}$ 有两种情况，分别是左端和右端。

后面这个部分可以前缀和优化，判断 $f_{n,n}$ 有没有值，就是能否成立，最后对成立的最小值 $l$ 再跑一遍 dp 就可以了。

[submission](https://atcoder.jp/contests/jsc2025-final/submissions/74593898)

代码：

```cpp
#include<cstdio>
#include<algorithm>
#define ll long long
using namespace std;
const int N=3003;
int T,n,m,p,a[N];
ll f[N][N];
bool vis[N][N];
bool check(int x)
{
	f[1][1]=1,vis[1][1]=1;
	int mx=a[1],mn=a[1];
	for(int i=2;i<=n;i++)
	{
		ll sum=0,fl=0;
		mx=max(mx,a[i]),mn=min(mn,a[i]);
		for(int j=i;j<=n;j++)
		{
			sum+=f[i-1][j-1],fl|=f[i-1][j-1];
			if((mx-mn)*(j-1)%m>x)
			{
				f[i][j]=0,vis[i][j]=0;
				continue;
			}
			f[i][j]=(j-i+1)*f[i-1][j]%p;
			f[i][j]=(f[i][j]+sum*2)%p,vis[i][j]=vis[i-1][j]|fl;
		}
//		for(int j=1;j<=n;j++)
//		{
//			if(x==1) printf("%d ",f[i][j]);
//		}
//		if(x==1) printf("\n");
	}
	return vis[n][n];
}
int main()
{
	scanf("%d",&T);
	while(T--)
	{
		scanf("%d%d%d",&n,&m,&p);
		for(int i=1;i<=n;i++)
		{
			scanf("%d",&a[i]);
		}
		int l=0,r=m;
		while(l<r)
		{
			int mid=(l+r)>>1;
			if(check(mid)) r=mid;
			else l=mid+1;
		}
		r=check(l);
		printf("%lld\n",f[n][n]);
	}
	return 0;
}
```

---

### 题解 2：题解：AT_jsc2025_final_c Prefix Bounding Box, Mod, Minimize

- 作者：dreamnotfounddd（UID 709731）
- 发布时间：2026-11-26 19:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xba3r0ja

---

吐槽：模拟赛时以为很难结果出来一搜只是青题瞬间原地爆炸……

很纯。

---

提供一个 $O(n^2)$ 的解。

## 第一问

很纯的背包，定义 $f_{i,j}$ 表示放完第 $i$ 个点，极差为 $j$ 的答案最小值，得到转移方程：

$$
f_{i,j} = max(pre_i \cdot j ,\min_{0 \le k \le j}{f_{i-1,k}} )
$$

注意到 $\min_{0 \le k \le j}{f_{i-1,k}}$ 转移复杂度可以优化到 $O(1)$，因此总时间复杂度为 $O(n^2)$。

## 第二问

很纯的计数，令 $g_{i,j}$ 表示放完前 $i$ 个后极差为 $j$ 的方案数，转移方程为：

$$
g_{i,j} = (j-i+1)*g_{i-1,j}+ 2 \times \sum_{0 \le k < j}{g_{i-1,k}}
$$

注意到 $\sum_{0 \le k < j}{g_{i-1,k}}$ 可以前缀和优化使得转移变成 $O(1)$，因此总时间复杂度同样为 $O(n^2)$。

# AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int maxn=3e3+7;
int c,T,n,m,p,f[maxn][maxn],g[maxn][maxn],pre[maxn];
void readb(){
	for(int mx = 0,mi = n+1,b,i = 1;i<=n;i++){
		cin >> b;
		mx=max(mx,b),mi=min(mi,b);
		pre[i]=mx-mi;
	}
}
void solvef(){
	memset(f,0x3f,sizeof f);
	f[1][0]=0;
	for(int i = 2;i<=n;i++){
		for(int prf = 0x3f3f3f3f,j = 0;j<n;j++){
			prf=min(prf,f[i-1][j]);
			if(j>=i-1)f[i][j]=max(pre[i]*j%m, prf);
            else f[i][j]=0x3f3f3f3f;
		}
	}
}
int plu(int x,int y){
	if(x+y>=p)return x+y-p;
	return x+y;
}
void solveg(int mn){
	memset(g,0,sizeof g);
	g[1][0]=1;
	for(int i = 2;i<=n;i++){
		int prg = 0;
		for(int j = 0;j<n;j++){
			if(j>=i-1 && pre[i]*j%m<=mn) g[i][j]=plu(1ll*(j-i+2)*g[i-1][j]%p, prg);
			else g[i][j]=0;
			prg=plu(prg,plu(g[i-1][j],g[i-1][j]));
		}
	}
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
//	freopen("box.in","r",stdin);
//	freopen("box.out","w",stdout);
	cin >> T;
	while(T--){
		cin >> n >> m >> p;
		readb();
		solvef();
		int mn = *min_element(f[n], f[n]+n);
		solveg(mn);
		int ans = 0;
		for(int j=0;j<n;j++)
		    if(f[n][j]==mn) ans = plu(ans, 1ll*(n-j)*g[n][j]%p);
		cout << ans << "\n";
	}
	return 0;
}

```

---

