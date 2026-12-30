# AT_arc112_d [ARC112D] Skate

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc112_d

## 题目描述

给定一个 $h$ 行 $w$ 列的网格图，图中的每个格子不是`#`就是`.`。

若当前处于静止状态，可以向四个方向中的任意一个移动，直到到达网格图边界或到达一个为`#`的格子时才可停止。

将图中上起第 $r$ 行左起第 $c$ 列的格子记为 $(r,c)$。“从 $(r,c)$ 来看，可以满足目的”的条件是：从 $(r,c)$ 出发，通过以上形式的移动，在移动若干次以后能够访问到图中的所有格子。

问最少改变多少个`.`格子为`#`格子才能满足：从任意一个格子来看，都能满足目的？

## 输入格式

第一行输入两个整数 $h,w$。

接下来 $h$ 行，每行一个长度为 $w$，仅有`#`和`.`的字符串。

## 输出格式

一行一个整数，最少需要改变的格子数量。

## 样例

### 样例输入 #1

```text
3 9
.........
.........
.........
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
10 10
..........
#...#.....
..........
..........
..........
....#.....
.#......#.
..........
..........
..........
```

### 样例输出 #2

```text
6
```

## 提示

#### 数据规模与约定

$2\le h,w\le 1000$。

#### 样例 #1 解释

最初，从 $(1,1)$ 开始并经过 $(2,2)$ 是不可能的。 满足目标的一种方法是将滑冰场更改如下：
```
.........
........#
.........
```

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解 ARC112D 【Skate】

- 作者：StudyingFather（UID 22030）
- 发布时间：2022-11-04 16:35
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/3y1cl3oa

容易发现，无论起点是哪个格子，最后都能到达地图的左上角，因此只需统计从$(1, 1)$ 出发情况下的答案即可。

在这种情况下，最优的行进方案一定是从按行覆盖或按列覆盖二者之一，于是考虑如何统计一行（列）已经被覆盖。

由于边界的存在，边界的两个行（列）都是可以覆盖的。而对于地面格，由于在该格需要停下，该格所在行的覆盖情况和所在列的覆盖情况等价。

考虑建立图论模型：如果 $(r, c)$ 为地面格，则从第 $r$ 行向第 $c$ 列连边，表示二者被覆盖的情况一致。如果两行（列）位于同一连通分量内，则只要其中一行（列）被覆盖，另外一行（列）即可同样被覆盖。

到这里，所求就等价于，求最少添加多少条边，使得所有行（列）处在同一个连通分量中。

并查集维护即可，时间复杂度 $O(hw \log hw)$。

```cpp
// Problem: D - Skate
// Contest: AtCoder - AtCoder Regular Contest 112
// URL: https://atcoder.jp/contests/arc112/tasks/arc112_d
// Author : StudyingFather
// Site : https://studyingfather.com
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
//
// Powered by CP Editor (https://cpeditor.org)

#include <cstring>
#include <iostream>
#include <string>
using namespace std;
struct dsu {
  int fa[2005];
  void init(int n) {
    for (int i = 0; i < n; i++) fa[i] = i;
  }
  int find(int x) { return fa[x] == x ? x : fa[x] = find(fa[x]); }
  bool merge(int x, int y) {
    x = find(x), y = find(y);
    if (x == y) return false;
    fa[x] = y;
    return true;
  }
} ds;
string ma[1005];
bool vis[2005];
int main() {
  int h, w;
  cin >> h >> w;
  for (int i = 0; i < h; i++) cin >> ma[i];
  ds.init(h + w - 1);
  // 所有边界覆盖情况一致
  ds.merge(0, h);
  ds.merge(0, h + w - 1);
  ds.merge(h - 1, h);
  ds.merge(h - 1, h + w - 1);
  for (int i = 0; i < h; i++)
    for (int j = 0; j < w; j++) {
      if (ma[i][j] == '#') ds.merge(i, h + j);
    }
  int cnt1 = 0, cnt2 = 0;
  memset(vis, 0, sizeof(vis));
  for (int i = 0; i < h; i++) {
    int x = ds.find(i);
    if (!vis[x]) cnt1++, vis[x] = true;
  }
  memset(vis, 0, sizeof(vis));
  for (int i = 0; i < w; i++) {
    int x = ds.find(h + i);
    if (!vis[x]) cnt2++, vis[x] = true;
  }
  cout << min(cnt1 - 1, cnt2 - 1) << endl;
  return 0;
}
```

---

### 题解 2：[ARC112D] Skate 题解

- 作者：koukilee（UID 907119）
- 发布时间：2024-09-29 21:09
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/hy138hsf

注意不要把题目中的 “停止” 理解成 “终止” 了，不然你读题会读半天。

一个 $h \times w$ 的矩阵，每个点有 `#` 与 `.` 两种情况，每个点可以向四联通方向走，直到遇到边界或者 `#` 停止。

求解最后最少添加多少个 `#` 使得每一个点都可以通过上述方式到达所有点。

****

我们从简单入手，如何判断初始矩阵是否满足条件？

最简单的做法就是从每一个点开始跑一遍 BFS 判断是否联通，时间复杂度 $O(h^2w^2)$。

明显是直接 TLE 飞。

分析题目，发现答案具有单调性，但是并不能二分出具体每一个 `#` 的摆放位置，所以不能二分答案，或者说是比较不好做的。

发现一个 `#` 只对这一行和这一列有贡献，我们于是将整个矩阵拆成 $h$ 个行点表示一行，$w$ 个列点表示一列。

如果一个点 $(i,j)$ 是 `#` 就将他的 $h_i$ 与 $w_j$ 相连，表示第 $i$ 行和第 $j$ 列上的点都可以通过这个点停下来并互相到达。

题目转化为 $h$ 个横边，$w$ 个列边，连最小的边数使得最后成为一个联通块，即每一个点互相可达。

时间复杂度 $O(n \alpha (n))$ 。


****
Code

```c++
/* The code is from koukilee*/

int main() noexcept{
	read(n, m);
	for (i32 i = 1; i <= n + m; i++)
		s[i] = i;
	for (i32 i = 1; i <= n; i++){
		scanf("%s", (ch[i] + 1));
		for (i32 j = 1; j <= m; j++){
			if (ch[i][j] == '#')
				s[find(i)] = find(j + n);
		}
	}
	
	s[find(1)] = find(1 + n), s[find(1)] = find(n + m);
	s[find(n)] = find(1 + n), s[find(n)] = find(n + m);
	for (i32 i = 1; i <= n; i++){
		i64 x = find(i);
		if (!vis[x])
			vis[x] = 1, sa++;
	}
	
	vis.reset();
	for (i32 i = n + 1; i <= n + m; i++){
		i64 x = find(i);
		if (!vis[x])
			vis[x] = 1, sb++;
	}
	
	put(min(sa, sb) - 1);
    return 0;
}

```

---

### 题解 3：题解：AT_arc112_d [ARC112D] Skate

- 作者：Ff472130（UID 1441630）
- 发布时间：2025-10-28 11:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jatf8qte

注意到全部格子都能满足目的的充要条件是从 $(1,1)$ 出发可以到达任意一个点。

先计算出从 $(1,1)$ 出发哪些点可达，直接覆盖即可。

接下来考虑如何通过尽可能小的代价使不可达的地方转化为可达。

贪心地想，如果有一个 ``#`` 不可达，那么必然先花费 $1$ 的代价将其转化为可达，因为这样显然比将 ``.`` 转化为可达更优，并且对于所有不可达的 ``#``，将其转化为可达的顺序并不会影响答案，所以只需扫一遍，将不可达的 ``#`` 转化为可达并更新所有可达的位置。

那么最后只会剩下若干个矩形，每个矩形内都是不可达的 ``.``。因为每次更新可达的位置必然将一行和一列的位置全部转化为可达，所以剩下的矩形按照从左到右，从上到下的顺序一定可以合并为一个大的矩形。每次操作可以使一行或一列都变为可达，那么只需计算大矩形的长和宽，取最小值即为剩余代价。

时间复杂度 $O(nm)$。

```cpp
#include<cstdio>
#include<algorithm>
#include<queue>
using namespace std;
#define ll long long
#define qwq Ff472130
#define f(i,l,r) for (int i=l;i<=r;i++)
#define F(i,l,r) for (int i=l;i>=r;i--)
const int N=1e3+10;
const int inf=1e9+10;

inline void read(int &x) {
    x=0;
    char ch=getchar();
    while (ch<48) ch=getchar(); 
    while (ch>=48) x=(x<<3)+(x<<1)+(ch^48),ch=getchar();
}

int n,m,ans;
char mp[N][N];
bool vis[N][N],ok[N][N],okx[N],oky[N];
bool a[N],b[N];

struct Node {
	int x,y;
	inline Node(int x=0,int y=0): x(x),y(y) {}
};
queue<Node> q;

inline void update(int x,int y) {
	if (!okx[x]) {
		okx[x]=1;
		f(i,1,m) {
			if (!ok[x][i]&&mp[x][i]=='#') {
				ok[x][i]=1;
				q.push(Node(x,i));
			}
			vis[x][i]=1;
		}
	} 
	if (!oky[y]) {
		oky[y]=1;
		f(i,1,n) {
			if (!ok[i][y]&&mp[i][y]=='#') {
				ok[i][y]=1;
				q.push(Node(i,y));
			}
			vis[i][y]=1;
		}
	}
}

inline void bfs() {
	q.push(Node(1,1));
	q.push(Node(n,1));
	q.push(Node(1,m));
	q.push(Node(n,m));
	while (!q.empty()) {
		Node now=q.front();
		q.pop();
		update(now.x,now.y);
	}
	f(i,1,n) f(j,1,m) if (mp[i][j]=='#'&&!ok[i][j]) {
		ans++;
		q.push(Node(i,j));
		while (!q.empty()) {
			Node now=q.front();
			q.pop();
			update(now.x,now.y);
		}
	}
}

int main() {
    read(n);read(m);
	f(i,1,n) scanf("%s",mp[i]+1);
	bfs();
	f(i,1,n) f(j,1,m) if (!vis[i][j]) a[i]=b[j]=1;
	int k1=0,k2=0;
	f(i,1,n) k1+=a[i];
	f(i,1,m) k2+=b[i];
	printf("%d\n",ans+min(k1,k2));
    return 0;
}
```

---

### 题解 4：[AT_arc112_d] [ARC112D] Skate 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2025-10-27 19:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nyva7ap8

首先所有点都可以先跑到 $(1,1)$，于是只需要让 $(1,1)$ 合法。

考虑一个由 $\texttt \#$ 构成的相互可达的极大块，这样一个块一定包含其所在的几个行列的所有 $\texttt \#$。考虑合并两个块，在两者交叉点放置一个 $\texttt \#$ 即可。由于单独放置一个 $\texttt \#$ 最多拓展一行或一列，故合并块一定不劣。

将 $(1,1),(1,m),(n,1),(n,m)$ 视作 $\texttt \#$，因为 $(1,1)$ 可以直接到达这些地方。

合并之后剩下一些无法访问的行列，取行数列数最小值加点即可。

时间复杂度 $\mathcal{O}(nm)$。

::::info[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
#define pob pop_back
#define mp make_pair
using namespace std;
typedef long long ll;
typedef double db;
typedef unsigned long long ull;
const ll maxn=1007,ee=1e18;
ll n,m,vr[maxn],vc[maxn],a[maxn][maxn],ans,dr,dc;
void bfs(ll x,ll y){
	vr[x]=vc[y]=1;
	queue<ll> qr,qc;
	qr.push(x),qc.push(y);
	//cout<<ans<<":\n";
	for(ll u;!qr.empty()||!qc.empty();){
		if(!qr.empty()){
			u=qr.front(),qr.pop();
			//cout<<"R "<<u<<"\n";
			for(ll i=1;i<=m;i++)if(a[u][i]&&!vc[i]) vc[i]=1,qc.push(i);
		}else{
			u=qc.front(),qc.pop();
			//cout<<"C "<<u<<"\n";
			for(ll i=1;i<=n;i++)if(a[i][u]&&!vr[i]) vr[i]=1,qr.push(i);
		}
	}
}
int main(void){
	//freopen("data.in","r",stdin);
	//freopen("data.out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>m;
	char t;
	for(ll i=1;i<=n;i++)for(ll j=1;j<=m;j++){
		cin>>t;
		a[i][j]=(t=='#');
	}
	a[1][1]=a[1][m]=a[n][1]=a[n][m]=1;
	for(ll i=1;i<=n;i++){
		for(ll j=1;j<=m;j++)if(a[i][j]&&!vr[i]) ans++,bfs(i,j);
	}
	ans--;
	for(ll i=1;i<=n;i++) dr+=1-vr[i];
	for(ll i=1;i<=m;i++) dc+=1-vc[i];
	cout<<ans+min(dr,dc)<<"\n";
	return 0;
}
```
::::

---

### 题解 5：题解：AT_arc112_d [ARC112D] Skate

- 作者：Union_Find（UID 958944）
- 发布时间：2025-02-21 20:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zluxsmik

~~这道题的算法怎么和我用户名重名了？~~

首先观察题目，从每一个格子分别考虑显然不现实，所以我们希望找到每一个格子的共性，即找到每个格子可以到达的**充要条件**帮助我们求解。最好是找到那种每个格子都可以到达的格子。

有没有呢？当然有，从每个格子出发，一定可以到达 $(1,1)$ 以及其他三个角落。所以我们只要判断是否可以从 $(1,1)$ 出发走到每个格子即可。

我们还会发现，这个问题的答案不会超过 $\min(n,m)-2$。因为最劣情况就是样例一，只要在一行或一列的一边除了角落摆满即可。这启示我们从行列的角度考虑。

我们注意到，只要我们可以走到一行，我们就可以通过这一行上的所有地面走到其他列上去，列也同理，可以走到行上去。所以我们可以访问的格子是类似于行列覆盖的。所以我们考虑一行或一列是否可以走到。

如果把每一行和每一列看作一个点，那么位于 $(r,c)$ 的地面相当于串联起了第 $r$ 行和第 $c$ 列，是他们两个只要有一个可达，另一个就一定可达。这十分像合并操作。所以我们考虑将所有互相可达的行和列连起来，用并查集去维护。

我们可以先将四条边连起来，然后枚举每一个地板，连同第 $r$ 行和第 $c$ 列。

最后的答案考虑只要所有行或所有列都互相可达即可。所以答案就是行的连通块数量和列的连通块数量的较小值。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll int
#define il inline
#define N 1005
#define mg(u, v) fu = find(u), fv = find(v), sz[fu] > sz[fv] ? (sz[fu] += sz[fv], fa[fv] = fu) : (sz[fv] += sz[fu], fa[fu] = fv)
il ll rd(){
	ll s = 0, w = 1;
	char ch = getchar();
	for (;ch < '0' || ch > '9'; ch = getchar()) if (ch == '-') w = -1;
	for (;ch >= '0' && ch <= '9'; ch = getchar()) s = ((s << 1) + (s << 3) + ch - '0');
	return s * w;
}
ll n = rd(), m = rd(), fu, fv, sz[N << 1], fa[N << 1], t1[N << 1], t2[N << 1], c1, c2;
il ll find(ll x){return x == fa[x] ? x : fa[x] = find(fa[x]);}
char s[N][N];
int main(){
	for (int i = 1; i <= n; i++) scanf ("%s", s[i] + 1);
	for (int i = 1; i <= n + m; i++) fa[i] = i, sz[i] = 1;
	mg(1, n), mg(1, n + 1), mg(1, n + m);
	for (int i = 1; i <= n; i++) for (int j = 1; j <= m; j++) if (s[i][j] == '#') mg(i, n + j);
	for (int i = 1; i <= n; i++) if (!t1[find(i)]) c1++, t1[find(i)] = 1;
	for (int i = n + 1; i <= n + m; i++) if (!t2[find(i)]) c2++, t2[find(i)] = 1; 
	printf ("%d\n", min(c1, c2) - 1);
	return 0;
}

```

---

### 题解 6：「ARC112D」 Skate

- 作者：run_away（UID 964089）
- 发布时间：2024-10-02 11:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vjxpjcmk

## 题意

一个长 $h$ 宽 $w$ 的地图，`#` 代表陆地，`.` 代表冰面，如果人在陆地上可以向任何方向转向，否则只能一直滑到边缘然后在边缘选择转向。

现在可以花费 $1$ 的代价把一块冰面改为陆地，求最少花费多少代价使得人从任何地方出发都可以滑到所有地方。

## 分析

显然只会选择垂直转向，因为掉头和停下来再向前没有意义。

这是个点的联通问题，发现加入一块陆地就可以把这个点所在横线和竖线上的点全部联通。

转化为用最少的点让所有线联通在一起。

联通类问题的一个好用工具就是并查集，用 $2n$ 个数表示横线和竖线，这个思路好像在二分图的一些题里也用过。

输入时如果有一块陆地，就直接把它的横与竖连接起来。

枚举每一条横线和竖线，给它们的 $pre$ 打一个 bool 标记。每枚举到一条线，如果它父亲没有被标记过，就说明它是一个新的连通块，这就需要用一条边把它和之前的块连在一起，所以给答案加一。

最后在横与竖的答案中取最小值，由于第一个块不需要连接，所以给答案减一。

注意因为有边界，所以最开始要把四个顶点的横竖线连起来。

## Code

```cpp
#include<bits/stdc++.h>
typedef long long ll;
using namespace std;
// static char buf[100],*p1=buf,*p2=buf,obuf[100],*p3=obuf;
// #define getchar() p1==p2&&(p2=(p1=buf)+fread(buf,1,100,stdin),p1==p2)?EOF:*p1++
// #define putchar(x) (p3-obuf<100)?(*p3++=x):(fwrite(obuf,p3-obuf,1,stdout),p3=obuf,*p3++=x)
mt19937_64 rnd(chrono::system_clock::now().time_since_epoch().count());
#define dbg(x) cout<<#x<<": "<<x<<"\n"
inline ll read(){ll x=0,f=1;char c=getchar();while(c<48||c>57){if(c==45)f=0;c=getchar();}while(c>47&&c<58)x=(x<<3)+(x<<1)+(c^48),c=getchar();return f?x:-x;}
inline void write(ll x){if(!x){putchar(48);putchar('\n');return;}short top=0,s[40];if(x<0)x=-x,putchar(45);while(x)s[top++]=x%10^48,x/=10;while(top--)putchar(s[top]);putchar('\n');}
namespace tobe{
	const ll maxn=2e5+5,mod=998244353;
	ll n,m,pre[maxn];
	bool vis[maxn];
	string s;
	inline ll find(ll x){return x==pre[x]?x:pre[x]=find(pre[x]);}
	inline void merge(ll x,ll y){
		x=find(x),y=find(y);
		if(x==y)return;
		pre[x]=y;
	}
	inline void mian(){
		n=read(),m=read();
		for(ll i=1;i<=n+m;++i)pre[i]=i;
		for(ll i=1;i<=n;++i){
			cin>>s;s=" "+s;
			for(ll j=1;j<=m;++j){
				if(s[j]=='#')merge(i,j+n);
			}
		}
		merge(1,1+n),merge(n,1+n);
		merge(1,n+m),merge(n,n+m);
		ll ans1=0,ans2=0;
		for(ll i=1;i<=n;++i){
			if(!vis[find(i)]){
				vis[find(i)]=1;
				++ans1;
			}
		}
		memset(vis,0,sizeof(vis));
		for(ll i=n+1;i<=n+m;++i){
			if(!vis[find(i)]){
				vis[find(i)]=1;
				++ans2;
			}
		}
		write(min(ans1,ans2)-1);
	}
}
signed main(){
	// freopen(".in","r",stdin);
	// freopen(".out","w",stdout);
	ll t=1;
	while(t--)tobe::mian();
	// fwrite(obuf,p3-obuf,1,stdout);
	return 0;
}
```

---

### 题解 7：[ARC112D] Skate-题解

- 作者：cqbzlzm（UID 454478）
- 发布时间：2024-07-25 10:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f9ynb9uw

### Description

有一个 $n\times m$ 的溜冰场，每个点可能是 $.$（**冰**）或者 $\#$（**地**）。每次溜冰只有在碰到边界或者碰到**地**才能停下来。求至少将多少**冰**改成**地**才能使地从任意点出发溜冰，可以遛完整个溜冰场。

### Solution

这种题应该算作套路了吧。

我们发现直接硬钢的话很难搞，那么我们考虑**地**的意义是什么。事实上，**地**可以让一次溜冰停下来。

我们考虑一个全是**冰**的溜冰场，我们只能一脚滑到底，这时候面前出现了一块**地**，于是我们可以停下来，选择继续前进或者转弯，甚至掉头。

继续思考，我们可以把溜冰场看做 $n+m$ 条冰道，只有在**地**上可以切换冰道。所以**地**的作用其实是横竖间冰道的转换。若 $(i,j)$ 是冰道，那么我们给第 $i$ 条横冰道和第 $j$ 条竖冰道连边，这样图显然是二分图。最终目标是通过加边使得原图的左部点或右部点全部联通，用并查集计算即可。

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;
const int MAXN = 2000;
int n, m;
int father[MAXN + 5];
int find(int x) {return father[x] == x ? x : father[x] = find(father[x]);}
bool merge(int a, int b) {
    a = find(a), b = find(b);
    if (a == b) return 0;
    father[a] = b;
    return 1;
}
int vis[MAXN + 5];
int main() {
    cin >> n >> m;
    for (int i = 1; i <= n + m; i ++) father[i] = i;
    for (int i = 1; i <= n; i ++) {
        for (int j = 1; j <= m; j ++) {
            char x; cin >> x;
            if (x == '#') merge(i, j + n);
        }
    }
    merge(1, n + 1);
    merge(n, n + 1);
    merge(1, n + m);
    merge(n, n + m);
    int ansi = 0, ansj = 0;
    for (int i = 1; i <= n; i ++) {
        if (!vis[find(i)]) {
            vis[find(i)] = 1;
            ansi ++;
        }
    }
    memset(vis, 0, sizeof(vis));
    for (int i = n + 1; i <= n + m; i ++) {
        if (!vis[find(i)]) {
            vis[find(i)] = 1;
            ansj ++;
        }
    }
    cout<<min(ansi, ansj) - 1;
    return 0;
}
```

---

### 题解 8：ARC112D

- 作者：SoyTony（UID 321177）
- 发布时间：2023-09-15 14:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/80pm71q3

发现一个 `#` 设置的意义是使得第 $r$ 行和第 $c$ 列可以互达，这种双向的二元关系视为无向边，那么只要连通就可以从任何一个位置出发到达所有位置。而四个拐角处可以使得 $(1,1),(1,W),(H,1),(H,W)$ 四组点对互达，初始将这些边连出。剩下边界的情况例如从第 $r$ 行可以回到第 $1$ 列或第 $W$ 列是单向关系，由于连边（增加 `#`）都是无向边，这些单向关系可以忽略。

现在问题变成给定一个二分图，初始有一些边，要求增加最少的边使得左部点连通或右部点连通，使用并查集维护即可。

提交记录：[Submission - AtCoder](https://atcoder.jp/contests/arc112/submissions/45539792)

---

### 题解 9：题解：AT_arc112_d [ARC112D] Skate

- 作者：TP2010（UID 1636468）
- 发布时间：2026-10-12 08:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jjwswxp4

我们注意到一个支配关系，因为所有的点都可以到达 $(1,1)$，所以只要 $(1,1)$ 能够到达全图，其它点就可以。

然后问题就变为了让 $(1,1)$ 到达全图。

那么，最优的情况肯定是按照每一行或每一列去覆盖。

然后，边界上的两行两列可以覆盖。

如果 $(i,j)$ 是 `#`，则第 $i$ 行的覆盖情况和第 $j$ 列相同。特别地，我们可以把边界的行列也连起来。

我们又可以建出图论模型，不过这里的点为行和列。

然后，图上就会有多个连通块。

然后单看行或者列，看还差几个可以使其连通，小的就是答案。

复杂度 $O(n\alpha(n))$。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define LG(x) (31^__builtin_clz(x))
#define ll long long 
#define pii pair<int,int>
#define x first
#define y second
const int N=2005,inf=1e9+7;

namespace Fastio{
    #define SIZIO (1<<22)
    #define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
    #define pc(c) ((wrp==wbuf+SIZIO)&&(fwrite(wbuf,1,SIZIO,stdout),wrp=wbuf),(*wrp++)=c)
    char buf[SIZIO+1],*rp1,*rp2;
    char wbuf[SIZIO+1],*wrp=wbuf;
    inline int read(){
        int d=0,f=0;char ch=gc();
        while (!isdigit(ch)) f|=(ch=='-'),ch=gc();
        while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
        return f?-d:d;
    }
    inline void read(char &c){c=gc();while(c<33||c>126) c=gc();}
    inline void read(char *s){
        char ch=gc();
        while(ch<33||ch>126)ch=gc();
        while(ch>=33&&ch<=126) (*s++)=ch,ch=gc();
        *s=0;
    }
    inline void cmax(int &x,int y) {(x<y)&&(x=y);} 
    inline void cmin(int &x,int y) {(x>y)&&(x=y);} 
};using namespace Fastio;

int n,m,cnt,fa[N];
char s[N][N];

int find(int x) {
    if (fa[x]==x) return x;
    return fa[x]=find(fa[x]);
}

inline void merge(int x,int y) {
    x=find(x),y=find(y);
    if (x==y) return ;
    fa[x]=y,cnt--;
}

bool vis[N];

signed main(){
    n=read(),m=read(),cnt=n+m;
    for (int i=1;i<=n+m;i++) fa[i]=i;
    for (int i=1;i<=n;i++) {
        read(s[i]+1);
        for (int j=1;j<=m;j++)
            if (s[i][j]=='#') merge(i,j+n);
    }
    merge(1,1+n),merge(1,m+n),merge(n,1+n),merge(n,m+n);
    int ans1=0,ans2=0;
    for (int i=1;i<=n;i++) if (!vis[find(i)]) ans1++,vis[find(i)]=1;
    for (int i=1;i<=n+m;i++) vis[i]=0;
    for (int i=n+1;i<=n+m;i++) if (!vis[find(i)]) ans2++,vis[find(i)]=1;
    printf("%d\n",min(ans1,ans2)-1);
    return 0;
}
```
:::

---

### 题解 10：题解：AT_arc112_d [ARC112D] Skate

- 作者：Ivan422（UID 662425）
- 发布时间：2026-07-11 21:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ps536a0v

模拟赛题为什么把签到题放 T4 啊。赛时的问题是题目描述不清，把该题的 `#` 描述为水泥地面这么个东西，我们很多人看成了类似墙体的东西，而不是可以直接站上去的方格，然后就错了。

根据该题的意思，那么放置的 `#` 就是一个可以连通该行一整行和该列一整列的连通器。我们发现我们要让全部格子都能到任意格子，直接枚举显然不可新。但是注意地图边界，四个点都是可以随意到达的。那么我们转化问题：添加最少的 `#` 使得左上 $(1,1)$ 可以达到任意点。由于走到一个 `#` 那么其**所在行和列**全部都会被覆盖，本质上可以只当做**行和列的元素连通**。这个是经典的，我们模拟赛前两天也有类似的思路，只不过是网络流的题。

此时我们考虑已有 `#` 连接行列。例如 `#` 位于 $(x,y)$，则连接 $x$ 行和 $y$ 列对应节点。注意四周都有墙壁，所以等价于第 $1$ 行和第 $1$、$w$ 列连接，第 $h$ 行和第 $1$、$w$ 列连接。那么现在的问题等价于通过连边使得整个图连通。这个就很简单了，我们考虑让所有**行连通**和让所有**列连通**维护两个并查集的连通性，然后取最小值即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e3+10;
int h,w,fa[N]; char a[N][N];
int z(int o,int x){ return o*h+x; }
int find(int x){ return (x==fa[x])?x:fa[x]=find(fa[x]); }
void join(int u,int v){
	u=find(u), v=find(v);
	if(u==v) return;
	fa[u]=v;
}
bool used[2][N];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>h>>w;
	for(int i=1;i<=h+w;i++) fa[i]=i;
	join(z(0,1),z(1,1)); join(z(0,1),z(1,w));
	join(z(0,h),z(1,1)); join(z(0,h),z(1,w));
	for(int i=1;i<=h;i++) for(int j=1;j<=w;j++){
		cin>>a[i][j]; if(a[i][j]=='.') continue;
		join(z(0,i),z(1,j));
	}
	int cnt1=0,cnt2=0;
	for(int i=1;i<=h;i++)
		if(!used[0][find(z(0,i))])
			used[0][find(z(0,i))]=1, ++cnt1;
	for(int i=1;i<=w;i++)
		if(!used[1][find(z(1,i))])
			used[1][find(z(1,i))]=1, ++cnt2;
	cout<<min(cnt1,cnt2)-1;
	return 0;
}
```

---

### 题解 11：题解：AT_arc112_d [ARC112D] Skate

- 作者：zhengpie（UID 677078）
- 发布时间：2026-02-26 17:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c70ec04q

### 思路

首先发现一个事实：所有点一定都可以走到四个角落上的点，因为碰到边界就会停。因此，你可以把角落的四个点当 ```#```。

考虑一个 ```#``` 的性质。当你到达了一个 ```#``` 时，你可以停下来重新选择方向。因此，若你能到达一个 ```#```，那么你就能到达这个 ```#``` 所在的行与所在列上的所有点。

考虑图论建模。假设行跟列都是节点，对于一个位于 $(a,b)$ 的 ```#```，将第 $i$ 行与第 $j$ 列连边。

那么此时在一个连通分块里的点都是互相可达的。显然如果所有行互相可达，或者所有列互相可达，这个图都满足条件。因此只需要把所有“行的并查集”或者所有“列的并查集”合并成一个就行了。

其中“行的并查集”指的是总的并查集去掉只包含列的元素留下来的结果，“列的并查集”同理。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ioimprove(); ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define FILE(x); freopen(x".in","r",stdin);freopen(x".out","w",stdout);
char ch[1005][1005];
int h,w,fa[2005],r[2005],c[2005],r1,c1;
int find(int x)
{
	if(fa[x] == x) return x;
	fa[x] = find(fa[x]);
	return fa[x];
}
void unionn(int x,int y)
{
	x = find(x);
	y = find(y);
	if(x == y) return;
	fa[y] = x;
	return;
}
signed main()
{
	ioimprove();
	cin>>h>>w;
	for(int i = 1;i <= h + w;i++) fa[i] = i;
	for(int i = 1;i <= h;i++)
		for(int j = 1;j <= w;j++) cin>>ch[i][j];
	ch[1][1] = '#';ch[1][w] = '#';ch[h][1] = '#';ch[h][w] = '#';
	for(int i = 1;i <= h;i++)
		for(int j = 1;j <= w;j++)
			if(ch[i][j] == '#') unionn(i,j + h); 
	for(int i = 1;i <= h;i++)
		if(!r[find(i)]) r1++,r[find(i)] = 1;
	for(int i = h + 1;i <= h + w;i++)
		if(!c[find(i)]) c1++,c[find(i)] = 1;
	cout<<min(r1,c1) - 1;
	
	return 0;
}
```

---

### 题解 12：[ARC112D] Skate 解题记录

- 作者：Autream（UID 941431）
- 发布时间：2024-09-29 21:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sgah1o1b

## 题意简述
原来的题意有点不清楚，看了好久才看懂。

给你一个 $H \times W$ 的溜冰场（矩阵），其中 `.` 表示冰面，`#` 表示地面。当你在边界或地面上时是静止的，当你静止时可以选择向相邻的四个方向移动，**直到再次停止才能改变方向。**

现在要你求出至少需要添加多少地面才能使从溜冰场上任意一个点出发，都能经过其它所有点。
## 题目分析
不难发现，与 $(x,y)$ 同一行同一列的坐标 $(x+i,y),i \in [1-x,H-x]$ 或 $(x,y+j),j \in [1-y,W-y]$ 总是可以经过的。

地面的作用是停止，停止后可以改变方向。如果 $(x,y)$ 可以到达地面 $(x+a,y)$，那么它就可以另外经过 $(x+a,y+j),j \in [1-j,W-j]$ 这一行。

也就是说，一块地面可以将一行与一列连接起来。我们的目标是将所有的行和列连接起来，其实就是需要我们去找还有多少个行和列没有连接。

考虑枚举是从补全所有的行还是补全所有的列，取最小值，用并查集维护即可。

时间复杂度线性对数。
## AC Code
```cpp
// Problem: [ARC112D] Skate
// Contest: Luogu
// URL: https://www.luogu.com.cn/problem/AT_arc112_d
// Memory Limit: 1 MB
// Time Limit: 2000 ms
// Date: 2024/09/29 20:54:19
// Author: Li_Feiy
#include<bits/stdc++.h>
#define arrout(a,n) rep(i,1,n)std::cout<<a[i]<<" "
#define arrin(a,n) rep(i,1,n)a[i]=read()
#define rep(i,x,n) for(int i=x;i<=n;i++)
#define dep(i,x,n) for(int i=x;i>=n;i--)
#define erg(i,x) for(int i=head[x];i;i=e[i].nex)
#define dbg(x) std::cout<<#x<<":"<<x<<" "
#define mem(a,x) memset(a,x,sizeof a)
#define all(x) x.begin(),x.end()
#define arrall(a,n) a+1,a+1+n
#define PII std::pair<int,int>
#define m_p std::make_pair
#define u_b upper_bound
#define l_b lower_bound
#define p_b push_back
#define CD const double
#define CI const int
#define int long long
#define il inline
#define ss second
#define ff first
#define itn int
int read() {
    char ch=getchar();
    int r=0,w=1;
    while(ch<'0'||ch>'9') w=ch=='-'?-1:w,ch=getchar();
    while(ch>='0'&&ch<='9') r=r*10+ch-'0',ch=getchar();
    return r*w;
}
CI N=2e3+5;
int n,m,ans1,ans2,fa[N],vis1[N],vis2[N];
char mp[N][N];
int find(int x) {return x==fa[x]?x:fa[x]=find(fa[x]);}
void merge(int x,int y) {fa[find(y)]=find(x);}
signed main() {
	n=read(),m=read();
	rep(i,1,n+m) fa[i]=i;
	rep(i,1,n) rep(j,1,m) {std::cin>>mp[i][j];if(mp[i][j]=='#') merge(i,n+j);}//表示将第i行和第j列连接起来
	merge(1,n+1),merge(1,n+m);
	merge(n,n+1),merge(n,n+m);//初始时最外围是连通的
	rep(i,1,n) if(!vis1[find(i)]) vis1[find(i)]=1,ans1++;//补全所有的行
	rep(i,n+1,n+m) if(!vis2[find(i)]) vis2[find(i)]=1,ans2++;//补全所有的列
	std::cout<<std::min(ans1,ans2)-1;
    return 0;
}
```

---

### 题解 13：Skate

- 作者：Bronya16A（UID 505523）
- 发布时间：2024-01-06 19:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d08jc9w0

### 思路

这道题我们发现如果地图的左上角能到达所有点的话整张图就一定联通了。

然后我们考虑并查集。

我们在每个井号的地方把他的行和列所在的集合合并。最后我们看行和列的集合有多少个不同的，而我们需要使整张图连通，所以我们要把那些所在不同集合的点连起来，假设有 $n$ 个点则我们需要连 $n-1$ 条边。最后取最小值即可。

### 代码

~~~cpp
#include<bits/stdc++.h>
#define ll long long
#define pll pair<ll,ll>
#define mkp make_pair
using namespace std;
ll read() {
	ll x=0,f=1;
	char ch=getchar();
	while(ch<'0'||ch>'9') {
		if(ch=='-') {
			f=-1;
		}
		ch=getchar();
	}
	while(ch>='0'&&ch<='9') {
		x=x*10+ch-'0';
		ch=getchar();
	}
	return x*f;
}
ll f[2005];
ll findr(ll x) {
	if(f[x]==x) {
		return x;
	}
	return f[x]=findr(f[x]);
}
char a[2005][2005];
bool vis[2005];
int main() {
// 	freopen("skate.in","r",stdin);
// 	freopen("skate.out","w",stdout);
	ll n,m;
	cin>>n>>m;
	for (int i=1; i<=n; i++) {
		for (int j=1; j<=m; j++) {
			cin>>a[i][j];
		}
	}
	for (int i=1; i<=n+m; i++) {
		f[i]=i;
	}
	f[findr(1)]=findr(n+1);
	f[findr(1)]=findr(n+m);
	f[findr(n)]=findr(n+1);
	f[findr(n)]=findr(n+m);
	for (int i=1; i<=n; i++) {
		for (int j=1; j<=m; j++) {
			if(a[i][j]=='#') {
				f[findr(i)]=findr(n+j);
			}
		}
	}
	ll ans1=0;
	for (int i=1; i<=n; i++) {
		if(!vis[findr(i)]) {
			vis[findr(i)]=1;
			ans1++;
		}
	}
	ll ans2=0;
	memset(vis,0,sizeof(vis));
	for (int i=1; i<=m; i++) {
		if(!vis[findr(n+i)]) {
			vis[findr(n+i)]=1;
			ans2++;
		}
	}
	cout<<min(ans1,ans2)-1;
	return 0;
}
~~~

---

