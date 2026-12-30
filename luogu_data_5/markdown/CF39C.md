# CF39C Moon Craters

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 离散化, 枚举
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF39C

## 题目描述

关于月球环形山的起源有许多理论。大多数科学家支持陨石理论，认为环形山是天体与月球碰撞的结果。另一种观点认为环形山是火山的一部分。

一位专门研究外星智能的专家 Okulov 教授（他同名于著名编程教材作者 Okulov）提出了一个替代理论。你可以猜到这个理论和什么有关——没错，和外星智慧有关。现在教授正在寻找他的理论的证据。

教授获得了月球机器人传回的数据，该机器人沿着一条直线在月球表面移动。月球环形山是圆形的，半径为整数。机器人只记录那些圆心在其路径上的环形山，并向地球发送圆心距离起点的距离以及环形山半径的信息。

根据 Okulov 教授的理论，由外星智能创建的两个环形山，为了尚未明了的目的，要么完全互相包含，要么互不相交。允许内切或外切。然而，月球机器人收集到的实验数据并不支持这一理论！尽管如此，Okulov 教授仍然充满希望。他深知，要建立任何合乎逻辑的理论，就必须忽略部分由于测量错误（或外星智能巧妙伪装，这迟早会被教授发现！）而造成的数据。因此，Okulov 教授想从现有的环形山描述中，选择数量最多的一组，使其满足他的理论。

## 输入格式

第一行包含一个整数 $n$（$1 \leq n \leq 2000$），表示发现的环形山数量。接下来的 $n$ 行，每行描述一个环形山，格式为“$c_{i}$ $r_{i}$”，其中 $c_{i}$ 表示该环形山圆心在月球机器人路径上的坐标，$r_{i}$ 表示环形山的半径。所有 $c_{i}$ 和 $r_{i}$ 均为不超过 $10^{9}$ 的正整数。不存在两个完全重合的环形山。

## 输出格式

第一行为最大满足条件的环形山个数。第二行为该集合中环形山的编号，编号顺序以输入顺序为准，从 $1$ 到 $n$。输出的编号顺序可以任意。如果有多组答案，输出任意一组即可。

## 样例

### 样例输入 #1

```text
4
1 1
2 2
4 1
5 1
```

### 样例输出 #1

```text
3
1 2 4
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解 CF39C 【Moon Craters】

- 作者：#SUSPENDED#（UID 123796）
- 发布时间：2020-07-28 16:50
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/nmta5cyc

这篇文章也发布于[蒟蒻作者的 $\tt CSDN$ 博客](https://blog.csdn.net/qq_42101694/article/details/107639028)。~~尽管没有人去看。~~

~~话说这篇题解也没什么人看呀。~~

# 题目
[传送门 to luogu](https://www.luogu.com.cn/problem/CF39C)

# 思路
在很多年以前，有一道叫做[守卫](https://blog.csdn.net/qq_42101694/article/details/102761127)，是一道区间 $\tt dp$ 的题，而我惨痛爆零。它教给了我很重要的一课，$\tt dp$ 是需要发现相互独立的子问题的。

现在，我们回到这道题。假设我们选择了一个圆，将剩余的圆分成两组，使得其互不干扰，能做到吗？

答案是可以，因为一个圆的边界会自然地切开空间。也就是说，我们选择了一个圆，然后只有两种圆还可以选，一种在圆内（包含或者内切），一种在圆外（相离或外切），而这两种是 __互不干扰__ 的。

话说，我们可以先将圆转化为其直径，问题就变成了选择很多线段。~~但是后文我可能仍然称呼其为圆。~~

为了让圆内、圆外这两组的分布不那么离谱，我们将所有的圆按照左端点排序。我们每次只决策最靠左的一个圆，就会让剩余的圆的分布自然而美好。对于左端点相同的，我们自然是应该先决策右端点大的。然后剩下的圆就可以分成两部分，依据左端点是否小于当前圆的右端点。

但是，我们很悲伤的发现，我们没有完全摆脱选择的这个圆对别人的约束。我们得把它塞到状态里。我们可以写出一个 $f(i,j,x)$ 表示，第 $i$ 到第 $j$ 个圆可选，右端点不可以超过 $x$ 。这是 $\mathcal O(n^3)$ 的。怎么办？

突然发觉，$j$ 和 $x$ 有必然的联系。因为我们的 $j$ 是左端点小于 $x$ 的圆中，最右的一个。如果二者有必然联系，我们可不可以试着将二者用一个值来表示？

用 $f(i,j)$ 表示，从第 $i$ 个圆开始，考虑所有左端点不超过 $j$ 的圆，且不能选择包含 $j$ 的圆。这里的 $j$ 明显只有 $n$ 个取值了，就是每个圆的右端点。这样就完全可做了！

用 $R_i$ 表示，$\forall$ 圆，左端点不超过第 $i$ 个圆的右端点，最靠右的一个。若圆 $i$ 右端点为 $m_i$ ，那么

$$f(i,j)=\max[f(i+1,j),f(i+1,m_i)+f(R_i+1,j)+1]$$

左边表示不选，右边表示选。注意，这个圆本身也要满足不能包含 $j$ ，所以 $m_i\le j$ 。

$R_i$ 可以用 $\mathcal O(n\log n)$ 预处理，$j$ 和 $m_i$ 可以 $\mathcal O(n\log n)$ 压缩至 $[1,n]$ ，所以总复杂度是 $\mathcal O(n^2)$ 。

# 代码
```cpp
#include <cstdio>
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
inline int readint(){
	int a = 0; char c = getchar(), f = 1;
	for(; c<'0'||c>'9'; c=getchar())
		if(c == '-') f = -f;
	for(; '0'<=c&&c<='9'; c=getchar())
		a = (a<<3)+(a<<1)+(c^48);
	return a*f;
}
template < class T >
void getMax(T&a,T b){ if(a < b) a = b; }

const int MaxN = 2001;
// dp[i][j]:从第i个开始，直到左端点不小于R[j]
// R[j]:将所有右端点取出来排序
int dp[MaxN][MaxN], R[MaxN];

struct Range{
	int l, r, id;
	bool operator < (const Range &that) const {
		if(l != that.l)
			return l < that.l;
		return r > that.r;
	}
} node[MaxN];

// Rid:该区间右端点对应哪个R
int Rid[MaxN], nxt[MaxN], n;
void output(int i,int j){
	if(i == n) return ;
	if(dp[i][j] == dp[i+1][j])
		return output(i+1,j);
	printf("%d ",node[i].id+1);
	output(i+1,Rid[i]), output(nxt[i],j);
}

int main(){
	n = readint();
	for(int i=0; i<n; ++i){
		int o = readint(), x = readint();
		node[i].l = o-x, node[i].r = o+x;
		node[i].id = i, R[i] = node[i].r;
	}
	sort(node,node+n), sort(R,R+n);
	for(int i=0; i<n; ++i)
		for(int j=0; j<n; ++j)
			if(node[i].r == R[j])
				Rid[i] = j;
	for(int i=0; i<n; ++i){
		nxt[i] = n;
		for(int j=0; j<n; ++j)
			if(node[i].r <= node[j].l){
				nxt[i] = j; break;
			}
	}
	for(int i=n-1; ~i; --i)
		for(int j=0; j<n; ++j){
			dp[i][j] = dp[i+1][j]; // 不选
			if(node[i].r <= R[j]) // 选
				getMax(dp[i][j],dp[i+1][Rid[i]]
					+dp[nxt[i]][j]+1);
		}
	printf("%d\n",dp[0][n-1]), output(0,n-1);
	return 0;
}
```

---

### 题解 2：CF39C-Moon Craters题解

- 作者：Duramente（UID 257565）
- 发布时间：2022-01-23 19:22
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/zs993m1a

区间 $dp$ 的解法已经有很多了，提供一个不同的思路。   
计 $w_i$ 为第 $i$ 个圆内部（含自己）所能选的最多的个数。  
对于每个 $i$ ，用 $dp$ 来计算 $w_i$ 。  
设第 $i$ 个圆的左端点右端点分别为 $l_i$ ，$r_i$ 。  
计 $dp_r$ 为 $[l_i,r]$ 中能选最多的个数。  
转移时 $dp_r=max\{dp_{r-1},max\{dp_{l_j}+w_j\} \}$  
其中要满足 $r_j=r$。  
所以求 $w_i$ 时需要提前知道所有被包含在其中的 $j$ 的 $w_j$ 值。   
具体做法是把所有圆按照右端点为第一关键字升序，左端点为第二关键字降序排序，就能保证被包含在一个圆中的圆在它之前先被计算过了。   
会求 $w$ 之后就可以做了。多开一个包含整个坐标轴的圆，求它的 $w$ 值即可。

复杂度 $O(n^2)$ 。  


### Code
```cpp
#include<bits/stdc++.h>
#define forn(i,a,b)for(int i=(a),_b=(b);i<=_b;i++)
#define fore(i,b,a)for(int i=(b),_a=(a);i>=_a;i--)
#define rep(i,n)for(int i=0,_n=n;i<n;i++)
#define ll long long
#define pii pair<int,int>
#define m_p make_pair
#define pb push_back
#define fi first
#define se second
#define int ll
#define foreach(i,c) for(__typeof(c.begin())i=(c.begin());i!=(c).end();i++)
using namespace std;
const int N=4010;
int dp[N],w[N]; 
int pt[N][N];
int n;
struct seg{
	int l,r;
	int id;
}a[N];
bool cmp(seg x,seg y){
	if(x.r!=y.r)return x.r<y.r;
	return x.l>y.l;
}
vector<int>v;
int getid(int x){
	return lower_bound(v.begin(),v.end(),x)-v.begin()+1;
} 
vector<int>v1[N];
vector<int>ans;
void findans(int id,int r){
	if(!id)return;
	if(r<a[id].l)return;
	if(id!=n+1&&a[id].r==r)ans.pb(a[id].id);
	if(pt[id][r]==-1){
		findans(id,r-1);return;
	}
	int pos=pt[id][r];
	findans(id,a[pos].l);findans(pos,r);
}
signed main(){
	cin>>n;
	forn(i,1,n){
		int x,y;cin>>x>>y;
		a[i].l=x-y;a[i].r=x+y;
		a[i].id=i;
		v.pb(a[i].l);v.pb(a[i].r);
	}
	sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());
	sort(a+1,a+n+1,cmp);
	forn(i,1,n){
		a[i].l=getid(a[i].l);a[i].r=getid(a[i].r);
		v1[a[i].r].pb(i);
	}
	a[n+1].l=1;a[n+1].r=v.size(); 
	forn(i,1,n+1){
		memset(dp,0,sizeof(dp));
		dp[a[i].l]=0;
		forn(j,a[i].l+1,a[i].r){
			dp[j]=max(dp[j],dp[j-1]);
			pt[i][j]=-1;
			rep(k,v1[j].size()){
				int id=v1[j][k];
				if(a[id].l>=a[i].l){
					if(dp[a[id].l]+w[id]>dp[j]){
						dp[j]=dp[a[id].l]+w[id];
						pt[i][j]=id;
					}
				}
			}
		}
		w[i]=dp[a[i].r]+1;
	}
	cout<<w[n+1]-1<<"\n";
	findans(n+1,a[n+1].r);
	rep(i,ans.size())cout<<ans[i]<<" ";cout<<"\n";
	return 0;
}

---

### 题解 3：Moon Craters题解

- 作者：信息向阳花木（UID 314625）
- 发布时间：2023-07-13 14:12
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/m5xg3xl5

讲一个不同的思路。

可以将每个圆转化为数轴上的开区间，这很容易想到。

接下来我们可以把所有端点离散化，然后 dp。（离散化应该不用说了，毕竟在座大佬都比我强 QwQ）

设 $f_{i,j}$ 表示在区间 $(i,j)$ 内能选的区间个数。很显然，如果本身存在 $(i,j)$ 区间，那一定能选。

$f_{i,j}$ 可以从 $f_{i + 1,j}$ 和 $f_{i, j -1}$ 直接转移。如果在 $(i,j)$ 内还有区间 $(i,t)$，$f_{i,j}$ 还可以从 $f_{i,t} + f_{t,j}$ 转移。

注意：在 dp 时，为了保证在算 $f_{i,j}$ 时 $f_{i+1,j}$ 和 $f_{i,j-1}$ 已经算过，我们要将 $i$ 倒着枚举，$j$ 则正着枚举。

答案的输出可以用递归来实现。

虽然 dp 很简单，但是离散化和输出答案还是有很多细节需要注意。具体看代码。

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <vector>

using namespace std;

#define PII pair<int, int> 

inline void in(int &x)
{
	x = 0; bool f = 0; char c = getchar();
	while(c < '0' || c > '9')
	{
		if(c == '-') f = 1;
		c = getchar();
	}
	while(c >= '0' && c <= '9')
	{
		x = (x << 3) + (x << 1) + (c & 15);
		c = getchar();
	}
	x = f ? -x : x;
}

inline void out(int x)
{
	if(x < 0) putchar('-'), x = -x;
	if(x / 10) out(x / 10);
	putchar((x % 10) | 48);
}

int n, cnt;
PII a[4010];
vector<PII> b[4010];
vector<int> ans; 
int alls[4010], f[4010][4010];

void g(int i, int j) //递归答案
{
	int s = 0;
	if(f[i][j] == 0) return;
	for (int k = 0; k < b[i].size(); k ++ )
	{
		int t = b[i][k].second;
		if(t == j)
		{
			ans.push_back(b[i][k].first);
			s = 1; 
		}
	}
	for (int k = 0; k < b[i].size(); k ++ )
	{
		int t = b[i][k].second;
		if(t < j && f[i][t] + f[t][j] + s == f[i][j])
		{
			g(i, t);
			g(t, j);
			return;
		}
	}
	if(f[i + 1][j] + s == f[i][j]) { g(i + 1, j); return; }
	if(f[i][j - 1] + s == f[i][j]) { g(i, j - 1); return; }
}

int main()
{
	in(n);
	for (int i = 1; i <= n; i ++ )
	{
		int x, c;
		in(x); in(c);
		a[i] = {x - c, x + c};
		alls[++ cnt] = x - c;
		alls[++ cnt] = x + c;
	}
	
	sort(alls + 1, alls + cnt + 1);
	int tot = unique(alls + 1, alls + cnt + 1) - alls - 1; 
	cnt = tot;
	
	for (int i = 1; i <= n; i ++ )
	{
		int x = lower_bound(alls + 1, alls + cnt + 1, a[i].first) - alls;
		int y = lower_bound(alls + 1, alls + cnt + 1, a[i].second) - alls;
		b[x].push_back({i, y});
	} //以上是输入和离散化
	
	for (int i = cnt; i >= 1; i -- )
		for (int j = i + 1; j <= cnt; j ++ )
		{
			int s = 0;
			f[i][j] = max(f[i + 1][j], f[i][j - 1]);
			for (int k = 0; k < b[i].size(); k ++ )
			{
				int t = b[i][k].second;
				if(t == j) s = 1;
				if(t < j) f[i][j] = max(f[i][j], f[i][t] + f[t][j]); 
			}
			f[i][j] += s;
		}
	
	g(1, cnt);
	printf("%d\n", ans.size());
	for (int i = 0; i < ans.size(); i ++ ) printf("%d ", ans[i]);
	
	return 0;
}
```

---

### 题解 4：CF39C Moon Craters

- 作者：Kingna（UID 411727）
- 发布时间：2025-10-30 22:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/50jglbq8

duel 到的唐题。

区间可以嵌套区间，则可以尝试区间 dp。现将左右端点进行离散化，定义 $f_{i,j}$ 表示区间 $[i,j]$ 的最大值。

首先如果 $[i,j]$ 本身就是一个区间，那么先赋值为 $f_{i,j}=1$。然后如果 $i$ 没有作为某一个区间的左端点，那么 $f_{i+1,j}\to f_{i,j}$。否则，我们把所有区间 $[i,v]$ 找出来，有转移 $f_{i,v}+f_{v,j}\to f_{i,j}$。

这个题还要输出方案，直接写一个递归函数即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
 
//#define int long long
#define PII pair<int, int>
#define _for(i, a, b) for (int i = (a); i <= (b); i++)
#define _pfor(i, a, b) for (int i = (a); i >= (b); i--)

const int N = 2005;

int n, b[2 * N], tot, f[2 * N][2 * N], vv[2 * N][2 * N], id[2 * N][2 * N];

struct edge {
  int l, r;
}ed[N];
vector<int> vl[2 * N], vr[2 * N];

vector<int> ans;

void work(int l, int r) {
  if (l == r) return;
  if (l != r && f[l][r] == vv[l][r] + f[l + 1][r]) {
    if (vv[l][r]) ans.push_back(id[l][r]);
    work(l + 1, r);
  }
  else if (l != r && f[l][r] == vv[l][r] + f[l][r - 1]) {
    if (vv[l][r]) ans.push_back(id[l][r]);
    work(l, r - 1);
  }
  else {
    if (vv[l][r] == 1 && f[l][r] == 1) {
      ans.push_back(id[l][r]);
      return;
    } 
    for (auto v : vl[l]) {
      if (v != r && f[l][v] + f[v][r] + vv[l][r] == f[l][r]) {
        if (vv[l][r]) ans.push_back(id[l][r]);
        work(l, v); work(v, r);
        return;
      }
    }
  }
}

signed main() {
  cin >> n;
  _for(i, 1, n) {
    int r, c;
    cin >> r >> c;
    ed[i].l = r - c, ed[i].r = r + c;
    b[++tot] = ed[i].l, b[++tot] = ed[i].r; 
  }
  sort(b + 1, b + tot + 1);
  tot = unique(b + 1, b + tot + 1) - b - 1;
  _for(i, 1, n) {
    ed[i].l = lower_bound(b + 1, b + tot + 1, ed[i].l) - b;
    ed[i].r = lower_bound(b + 1, b + tot + 1, ed[i].r) - b;
    vl[ed[i].l].push_back(ed[i].r);
    vr[ed[i].r].push_back(ed[i].l); 
    vv[ed[i].l][ed[i].r] = 1; id[ed[i].l][ed[i].r] = i;
  }
  _for(len, 1, tot) {
    _for(i, 1, tot - len + 1) {
      int j = i + len - 1;
      f[i][j] = vv[i][j];
      if (i < j) f[i][j] = max(f[i][j], vv[i][j] + f[i + 1][j]);
      if (i < j) f[i][j] = max(f[i][j], vv[i][j] + f[i][j - 1]);
      for (auto v : vl[i]) if (j != v) f[i][j] = max(f[v][j] + f[i][v] + vv[i][j], f[i][j]);
    } 
  }
  work(1, tot);
  cout << ans.size() << endl;
  for (auto v : ans) cout << v << ' ';
}
```

---

### 题解 5：题解 CF39C 【Moon Craters】

- 作者：Mihari（UID 125355）
- 发布时间：2020-07-28 10:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0zw28ilt

# 题目

[传送门](https://www.luogu.com.cn/problem/CF39C)

# 题解

~~研究了俩小时，终于是看懂了题解~~

首先简化题目：可以将这些在同一直线上的圆看做是在直线上的一些区间，现在我们要求最多能选多少区间使得这些区间不相交，并输出任意一种最多的选择情况。

然后，我们可以构想一下最后的状态是什么样子：选了一些很大的不相交的区间，在这些区间中又分别选一些不相交的次大的区间，一直迭代直到小的区间中没有更小的区间可选

那么，对于某一区间 $[l,r]$ 我们可以**假定**有某一 $[l,i]$ 和 $[i,r]$ 的区间（不一定存在）将其分成两个部分，在这俩部分中我们进行递归在 $[l,i]$ 和 $[i,r]$ 中寻找，显然这个 $i\in [l,r]$，如果我们直接枚举，那么这个算法的复杂度显然为 $\mathcal O(n^3)$

考虑对其进行优化，注意到算法瓶颈在于区间 $[l,i]$ 和 $[i,r]$ 都是我们假定存在的，所以我们需要寻找 $[l,r]$ 中的所有 $i$ 以避免不漏掉小区间，但是我们是否可以直接钦定某一边是存在，另一边是虚构的呢？显然可行，储存以 $l$ 为左边界的所有区间中, 他们的右边界有哪些，只需要在这些右边界中对区间 $[l,r]$ 进行划分即可，这样优化之后，算法整体的复杂度**均摊来算**，是 $\mathcal O(n^2)$ 的

在区间处理完之后，我们需要考虑是否存在 $[l,r]$ 这样的区间，将整个区间框起来（这是合法的），如果存在加上即可

因为题目还要求我们输出方案，所以我们可以用另一个数组记录一下某一个区间的分界线，在输出方案时亦可递归寻找

对于算法的一个优化，因为区间 $[l,r]$ 的最优性是独立的，所以我们可以用 $f$ 记录一下某一区间的最优解，再次访问时可直接返回

为了方便处理，其实我们可以将这些区间的左右端点进行离散化，这里不作过多说明

对于方法，我也不知道该说是 $DP$ 还是记忆化搜索了...

# 代码

```cpp
https://www.cnblogs.com/Arextre/p/13389763.html
```

---

### 题解 6：题解 CF39C 【Moon Craters】

- 作者：荣一鸣（UID 71080）
- 发布时间：2018-07-12 19:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xwtwm9lv

![OI WARNING](https://cdn.luogu.com.cn/upload/pic/23143.png)

~~题目也很好理解~~，可以化简一下，就是在这样的一条轴上，求最多有多少个圆能两两互不相交。

提供一个想法，就是贪心（虽然我错了，但如果你能打对记得@我，找到错误（小数据或者数学论证）），每次贪掉交点数最多的圆，使剩下的圆最多。（好像没毛病？？？）

[错误代码链接(这样省文章空间)](https://www.luogu.org/blog/xrr/cf39c-cuo-wu-dai-ma)

正确的思路如下：我们先将每个圆用左边界与右边界来表示，然后将这些点离散化，这样就可以dp了。

### 1.离散化

离散化过程如下

```
for(int i=0;i<n;i++){ 			
	scanf("%d%d",&c,&r);
    x[i]=c-r;
    y[i]=c+r;
    d[i]=x[i];
    d[n+i]=y[i];//把每一个数值放进来
}
sort(d,d+n+n);//从小到大排序
t=unique(d,d+n+n)-d;//去重,unique咋用如下
for(int i=0;i<n;i++){
	x[i]=upper_bound(d,d+t,x[i])-d;//找到相应的位置，用下标来表示离散化后的数值
    y[i]=upper_bound(d,d+t,y[i])-d;
	b[x[i]].push_back(i);//在下面dp时有用
    g[x[i]][y[i]]=i+1;//存以x[i]为左边界,y[i]为由辩解的圆的编号（因为有特判，所以存最后一个就行了）
}
```

[unique用法](http://www.cplusplus.com/reference/algorithm/unique/)

简单说一下，unique将相邻的重复的元素放到最后，后面的提上来（不一定要有序），返回去重后的尾地址。

### 2.区间dp

然后我们用区间dp加递归记忆化。首先f[i][j]表示以i为左边界，j为右边界的时候最多选多少圆。

很显然，f [ i ][ j ]=max( f [ i ][ j ], f [ i ][ k ] + f [ k ][ j ] + ( g [ i ][ j ] > 0 ? 1:0))

但其实，k不需要从i一直枚举到j，我们只需要枚举以i为左边界的圆的右边界（不超过j）作为k就行了。

```
int dp(int l,int r){
	if(l>r)return 0;
	if(f[l][r]) return f[l][r];
	f[l][r]=dp(l+1,r);
	for(int i=0;i<b[l].size();i++){//枚举边界
		int k=b[l][i];
		if(y[k]<r&&dp(l,y[k])+dp(y[k],r)>f[l][r]){
			f[l][r]=f[l][y[k]]+f[y[k]][r];
			s[l][r]=y[k];//存分割的圆用的右边界，说出编号时要用
		}
	}
	f[l][r]+=!!g[l][r];//可以改成f[l][r]+=(g[l][r]>0 ? 1:0)
	return f[l][r];
}
```
### 3.深搜找圆

既然有了怎么分成小区间，就可以通过s [ i ][ j ]来dfs

代码如下

```
void dfs(int l,int r){
	if(l>r) return;
	if(s[l][r]) dfs(l,s[l][r]),dfs(s[l][r],r);
	else dfs(l+1,r);
	if(g[l][r]) printf("%d ",g[l][r]);
}
```
不需解释吧！！！

总代码找这里[正确代码](https://www.luogu.org/blog/xrr/cf39c-zheng-que-dai-ma)

---

