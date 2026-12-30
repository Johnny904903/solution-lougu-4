# AT_arc088_d [ARC088F] Christmas Tree

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc088_d

## 题目描述

给定一棵 $N$ 个节点的树。用如下方法生成一棵与其相同的树：

- 首先生成 $A$ 个边数均不超过 $B$ 的链。
- 重复以下操作直到所有的点连通：
  - 选择两个当前属于不同连通块的点，将这两个点合并为一个点，所有原来与这两个点中的至少一个点有边的点与这个新点有边。
- 将点重新标号。

求出能够生成给定树的最小的 $A$ 值，在最小化 $A$ 的基础上最小化 $B$ 值。

对于 $100 \%$ 的数据，$2\le N\le 10^5$。

## 输入格式

第一行输入 $N$，随后 $N-1$ 行每行两个整数描述一条边。

## 输出格式

输出一行两个整数，题目所求的 $A$ 和 $B$。

## 样例

### 样例输入 #1

```text
7
1 2
2 3
2 4
4 5
4 6
6 7
```

### 样例输出 #1

```text
3 2
```

### 样例输入 #2

```text
8
1 2
2 3
3 4
4 5
5 6
5 7
5 8
```

### 样例输出 #2

```text
2 5
```

### 样例输入 #3

```text
10
1 2
2 3
3 4
2 5
6 5
6 7
7 8
5 9
10 5
```

### 样例输出 #3

```text
3 4
```

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解 AT3734 【[ARC088D] Christmas Tree】

- 作者：hater（UID 100114）
- 发布时间：2020-11-26 19:04
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/29j3pd4u

先考虑A怎么搞 

考虑 dp 

$f_{i}$ 表示组合完以i为根的子树的链个数 并且向i的父亲连了一根链

转移 

$f_{x}=\sum_{y\in son_{x}}f_{y}$ 

之后这样转移显然会有多余的链 

设 $cnt$ 是x的儿子个数 

我们可以在x处把 $cnt/2$ 个链合并 

如果 cnt 是奇数 那么就会剩下一根链连向他的父亲 

如果是偶数 就说明他们配对完了 需要再新出一条链与他的父亲相连 

（ 当然如果x是根节点就不需要和父亲相连 ） 

A 求出后 考虑 B 

这个显然具有单调性 可以二分 

之后怎么判断 .... 就和赛道修建一模一样了 

```cpp
#include<bits/stdc++.h>  
#define rg register 
#define i60 long long 
#define fp( i , x , y ) for( rg int i=(x); i<=(y); ++i ) 
#define fq( i , x , y ) for( rg int i=(y); i>=(x); --i ) 
using namespace std ; 
const int N = 1e5+10 ; 
const int inf = 1e7 ;  
int ans1 , n , f[N] , f2[N] , nw_x , tot ;    
vector <int> v[N] ; 
multiset <int> g[N] ; 
multiset <int> :: iterator it , it2 ;  
void dfs( int x , int fa )  { 
  int l = v[x].size() , y ; l -- ;  
  fp( i , 0 , l ) { 
    y = v[x][i] ; 
    if( y == fa ) continue ; 
    dfs( y , x ) ; 
    f[x] += f[y] ; 
  } 
  if( x == 1 ) l ++ ;  
  f[x] -= l/2 ; 
  if( l%2== 0 && x!=1 )  
    f[x] ++ ; 
} 
void dfs2( int x , int fa ) { 
  g[x].clear() ; 
  int l = v[x].size() , y ; 
  fp( i , 0 , l-1 ) { 
    y = v[x][i] ; 
    if( y == fa ) continue ; 
    dfs2( y , x ) ; 
	if( f2[y] < nw_x ) g[x].insert( f2[y] ) ;  
  } 
  int up=inf ;  
  while( g[x].size() > 1 ) { 
    it = g[x].end() ; it -- ; 
    int nw = (*it) ; g[x].erase( it ) ;  
    it2 = g[x].upper_bound( nw_x-nw ) ; 
    if( it2 == g[x].begin() ) { up=min(up,nw) ;  continue ;}  
	it2 -- ; g[x].erase( it2 ) ; tot -- ; 
  } 
  if( g[x].size() == 1 ) { it = g[x].begin() ; f2[x] = (*it)+1 ; } 
  else if( x != 1 ) { 
    if( up == inf ) f2[x] = 1 , tot ++ ; 
    else f2[x] = up+1 ; 
  } 
}  
bool chk( int x ) { 
  tot=0 ; nw_x=x ; dfs2( 1 , 0 ) ; 
  return tot <= ans1 ; 
} 
signed main( ) { 
  ios::sync_with_stdio(false) ; 
  cin.tie(0) ; 
  cin >> n ; int x , y ; 
  fp( i , 1 , n-1 ) { 
    cin >> x >> y ; 
    v[x].push_back(y) ; 
    v[y].push_back(x) ; 
  } 
  dfs( 1 , 0 ) ; 
  ans1 = f[1] ; 
  int l=1 , r=n , mid , ans2 ; 
  while( l<=r ) { 
    mid=l+r>>1 ; 
    if( chk(mid) ) ans2=mid , r=mid-1 ; 
    else l=mid+1 ; 
  } 
  cout << ans1 << ' ' << ans2 << '\n' ; 
  return 0 ; 
} 
```


似乎官方题解也是两个log
 
但是这道题的特殊性质可以做到一个log

考虑判断的时候 

肯定需要能配对的都配对 不然答案不会为A  

将儿子排序之后 除掉那个跟父亲相连的链  

其他的一定是 最长和最短的合并  

我们枚举那个 跟父亲相连的链 就可以做到线性判断 

这个是realskc吊打std的做法 要代码自己可以看他记录

---

### 题解 2：AT3734 题解

- 作者：_Imaginary_（UID 148507）
- 发布时间：2022-06-09 09:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qykkelt5

## [Problem](https://www.luogu.com.cn/problem/AT3734)

给定一个 $n$ 个节点的树，请你求出：

$A$ 表示最少需要多少条链来覆盖整棵树，链不能重叠。

$B$ 表示在满足链的条数最小的情况下，最长链的最短长度。

要求双 $\log$ 复杂度~~（不过好像没有人三 $\log$ 过的吧）~~

## Solution

从前，有个东西叫一笔画问题。

在树上，画一笔显然只能画一条链。

而一笔画问题的解决方案就是求度数为奇数的点的个数。

所以，我们就是要求奇点的个数，然后链的条数就是个数除以二。

这时，我们发现一个重要的性质：每一条链的起点和终点都是奇点。~~（什么，你不会一笔画？）~~

接下来求 $B$。假如知道了 $B$，我们可以求出需要链的最小数量，所以考虑二分答案。

具体的，我们求出以每个点为根的子树需要链的最小数量。

对于一个点，它的儿子先处理，然后向上传一堆链进行匹配。

我们令 $dp[u]$ 表示 u 的子树内未匹配完的链的长度。

那么，对于某一个 u 的儿子 v，有 $dp[u]=dp[v]+1$。

我们希望除了这个 v 以外，其他儿子互相匹配成长度不超过 $B$ 的链，可以贪心，最长和最短匹配。

枚举这个 v，我们再用二分，具体可以看代码和官方题解。

## Code

~~请忽略掉奇奇怪怪的 debug~~

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define freopen(a,b,c)
const int N=100005,M=200005;
int hd[N],nxt[M],to[M],tot=0;
int deg[N];
void add(int x,int y)
{
	to[++tot]=y;
	nxt[tot]=hd[x];
	hd[x]=tot;
}
int n;
int A,B,tot_A;
int dp[N];
int c[N],num;
bool check(int r)
{
	int L=1,R=num;
	for(int i=1;i<=num/2;i++)
	{
		if(L==r) L++;
		if(R==r) R--;
		if(c[L]+c[R]>B) return false;
		L++;
		R--;
	}
	return true;
}
bool dfs(int u,int fa)
{
//	printf("DFSing %d\n",u);
	for(int i=hd[u];i;i=nxt[i])
		if(to[i]!=fa) 
			if(!dfs(to[i],u)) return false;
	num=0;
	for(int i=hd[u];i;i=nxt[i])
		if(to[i]!=fa)
			c[++num]=dp[to[i]];
	if(num%2==0) c[++num]=0;
	sort(c+1,c+num+1);
//	printf("u=%d num=%d\n",u,num);
//	for(int i=1;i<=num;i++) printf("%d ",c[i]); printf("\n");
	if(!check(num)) return false;
//	printf("Success!\n");
	int L=1,R=num-1,mid;
	while(L<=R)
	{
		mid=(L+R)>>1;
		if(check(mid)) R=mid-1;
		else L=mid+1;
	}
	tot_A+=num/2;
	dp[u]=c[L]+1;
//	printf("r=%d dp[%d]=%d tot_A=%d\n",L,u,dp[u],tot_A);
//	if(tot_A>A) return false;
	if(u!=1&&dp[u]>=B+1) return false;
//	printf("GOOD!\n");
	return true;
}
bool ok(int bb)
{
//	printf("+++++++++++++++Now B=%d\n",bb);
	B=bb;
	tot_A=0;
	if(dfs(1,0)&&dp[1]<=B+1&&tot_A+(dp[1]>1)<=A) 
	{
//		printf("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA\n");
		return true;
	}
//	printf("BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB\n");
	return false;
}
int main()
{
	freopen("tree.in","r",stdin);	
	freopen("tree.out","w",stdout);	
	memset(deg,0,sizeof(deg));
	scanf("%d",&n);
	for(int i=1,ta,tb;i<n;i++)
	{
		scanf("%d%d",&ta,&tb);
		add(ta,tb);
		add(tb,ta);
		deg[ta]++;
		deg[tb]++;
	}
	A=0;
	for(int i=1;i<=n;i++)
		if(deg[i]&1) A++;
	A/=2;
	printf("%d ",A);
	int L=0,R=n,mid;
	while(L<=R)
	{
		mid=(L+R)>>1;
//		printf("---------------L=%d R=%d mid=%d\n-------------------\n",L,R,mid);
		if(ok(mid)) R=mid-1;
		else L=mid+1;
	}
//	if(ok(L+1)) L++;
	printf("%d",L);
	return 0;
}
```

---

### 题解 3：题解：AT_arc088_d [ARC088F] Christmas Tree

- 作者：Little_Fox_Fairy（UID 826774）
- 发布时间：2026-04-26 17:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/diilzjox

AT2983 评蓝的来了。

首先这个 A 的最小值是好求的。

你设一个 $ tag_u $ 表示以 $ u $ 为根的子树中，是否有从子树向上伸出去的链。

你递归算答案，对于一个儿子结点 $ v $ 如果没有从它子树向上伸出去的链，那么就多加一条链。

然后由于子树可以互相合并，所以你再减去合并的条数即儿子数量的一半。

现在来考虑此时 B 如何达到最小值。

直接找不太好找，发现有单调性所以直接考虑二分答案，问题转化为判断一个 B 是否能够满足在 A 条链以内覆盖整棵树。

设 $ f_u $ 表示从子树内伸上去的链的长度。

那么我们更新 $ f_u $ 的时候就需要找一个最小的 $ f_v $ 去更新 $ f_u $，并且剩下的儿子两两配对之后长度满足 $ len \le B $。

给儿子的 $ f_v $ 排序一遍之后这也有单调性，可以直接二分求答案。

总时间复杂度 $ O(n \log^2 n) $。

[Code](https://atcoder.jp/contests/arc088/submissions/75290096)

---

### 题解 4：题解：AT_arc088_d [ARC088F] Christmas Tree

- 作者：Toorean（UID 188850）
- 发布时间：2025-09-10 23:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xb4l45ej

先看 A 怎么算。

这个 A 实际上就是计算最少链的覆盖条数。显然是一个树形 DP，设 $f(x)$ 表示以 $x$ 为根的最少链数。对于 $x$ 的子节点 $v$，延伸到 $x$ 的一条链，可以和其他子节点的链进行合并，但这是在 **存在一条伸向父节点的链** 的情况之下。所以，$f(x)$ 实际上代表的是以 $x$ 为根的子树，**还有一条链伸向父节点**的最小链数。

由于一条链至多和另一条链合并，因此对于 $x\not=rt$ 有转移：
$$f(x)=\begin{cases}\sum\limits_{v\in son_x} f(v)-\dfrac {\lvert son_x\rvert}2+1,&\lvert son_x\rvert\textrm{ is even}.\\\sum\limits_{v\in son_x} f(v)-\lfloor\dfrac {\lvert son_x\rvert}2\rfloor,&\lvert son_x\rvert\textrm{ is odd}\end{cases}$$
含义是偶数个子链会配对完，需要向上加一条链；奇数个子链正好多一条，直接向上即可。对于根节点，无需进行向上延伸操作，转移式都是非根转移奇数情况的式子。

接下来考虑 B 怎么算。

注意到答案具有单调性，因此考虑二分。对于 `check` 部分，可以仿照拓扑排序的思想。称一个点的「度」为子节点个数，将所有度为 $0$ 的节点入队。

对于当前点 $u$，考虑如何分配子链才能使答案最优。那么一定是能合并两条子链就尽量合并，且向上延伸的链应该尽量小。假设二分答案为 $len$。我们从大到小地对于每一条子链 $l$ 找一条最长的、满足 $l+p\le len$ 的子链 $p$。这样一定是最优的。最后判断链的个数是否多于 A 即可。

具体来说，我们用 `set` 维护每个点 $u$ 的所有子链的负值，那么自然可以从大到小枚举每个点。搭配内置的 `lower_bound`，可以找到第一个满足条件的 $p$。时间复杂度 $\mathcal O(n\log^2 n)$。

下面是一些实现的易错点。
- 在遍历 `set` 时迭代器使用混乱。
- 没有特判 $p$ 是否与 $l$ 是同一条链。
- 没有判断当前的队头是否是根，进而错误地统计链的数量。

```cpp
bool check (int len) {
    for (int i = 1; i <= n; i ++) deg[i] = g[i].size () - (i != 1), s[i].clear ();
    int cnt = 0;
    queue <int> q; for (int i = 1; i <= n; i ++) if (!deg[i]) q.push (i);

    while (!q.empty ()) {
        int u = q.front (); q.pop (); 
        if (-*s[u].begin () > len) return false;
        for (auto it = s[u].begin (); it != s[u].end ();) {
            auto p = s[u].lower_bound (-(len + *it));
            if (p == s[u].end ()) { ++ it;  continue; }
            if (p == it) p ++;
            if (p == s[u].end ()) { ++ it;   continue; }
            it = s[u].erase (it);
            -- cnt; // 两条链合并就删掉。
            if (it != p) s[u].erase (p);
            else        it = s[u].erase (p);
            // 注意这里删除的逻辑关系，erase 指向的是删除后的下一个元素，如果是相邻的我们还要将迭代器后移
        }
        int st = s[u].size () ? *s[u].rbegin () : 0; // 伸向父节点的链的初始长度，选最小的那一个。没有就是 0。
        s[ fa[u] ].insert (st - 1);
        if (!st && u != 1) ++ cnt;
        if (!-- deg[fa[u]] && fa[u]) {
            q.push (fa[u]);
        }
    }
    return cnt <= target;
}
```

---

### 题解 5：题解：AT_arc088_d [ARC088F] Christmas Tree

- 作者：nbwnd（UID 722094）
- 发布时间：2026-04-28 16:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z2vqd7bw

### AT_arc088_d [ARC088F] Christmas Tree

$A$ 是容易的。

设 $son_i$ 表示 $i$ 的儿子数量，那么答案为：
$$
[son_1\bmod 2=1]+\sum_{i=1}^{n} \lfloor\frac{son_i}{2}\rfloor
$$
推导是容易的，你考虑每一次必然向父亲连入一个链，儿子的链可以两两合并，最后考虑根不能再把链给父亲，所以特判一下。

然后考虑 $B$，做法是显然的，直接二分答案。

但是考虑二分答案后咋做，细节比较多，谨慎选择实现方式。

设 $f_u$ 为到 $u$ 时，在允许范围内，传递上来的链的长度。

贪心想一下，显然我们希望 $f_u$ 越小越好。

这里还是考虑二分，先把所有儿子的 $f$ 按大小从大到小拿出来，二分传递给 $u$ 这个节点的 $f$，然后贪心构造最优方案扫一遍，显然是当前未使用过的最小最大的 $f$ 配对，合法的要求就是匹配完，否则就不合法，正确性显然，你每个节点的儿子必须两两匹配完，不能剩 $>1$ 条链，这个由我们构造 $A$ 是可知。

注意你选择传递的 $f$ 不能用。

同时还有一些细节，$son_i$ 为偶数时可能直接新开一条链，所以你虚拟一个值为 $0$ 的 $f_i$ 即可。

不要忘了向上传链时要随时注意链的长度，以及最后使用的链的数量不能超过求得的 $A$。

### code

```cpp
void dfs1(int u,int fa)
{
	int cnt=0;
	for(int i=h[u];i!=-1;i=ne[i])
	{
		int v=to[i];
		if(v==fa) continue;
		dfs1(v,u);
		cnt++;
	}
	// cout<<u<<" "<<cnt<<endl;
	if((cnt&1)&&u==1) ansa++;
	ansa+=cnt/2;
}

bool check(int p,int limit) 
{
	int l=1,r=top;
	for(int i=1;i<=top/2;i++) 
	{
		if(l==p) l++;
		if(r==p) r--;
		if(stk[l]+stk[r]>limit) 
			return 0;
		l++;
		r--;
	}
	return 1;
}

bool dfs2(int u,int fa,int limit) 
{
	for(int i=h[u];i!=-1;i=ne[i])
	{
		int v=to[i];
		if(v==fa) continue; 
		if(!dfs2(v,u,limit)) return 0;
	} 
	top=0;
	for(int i=h[u];i!=-1;i=ne[i]) 
	{
		int v=to[i];
		if(v==fa) continue;
		stk[++top]=f[v];
	}
	if(top%2==0) stk[++top]=0;
	sort(stk+1,stk+top+1);
	int l=1,r=top,loc=-1;
	while(l<=r) 
	{
		int mid=(l+r)>>1;
		if(check(mid,limit)) r=mid-1,loc=mid;
		else l=mid+1;
	}
	if(loc==-1) return 0;
	cnta+=top/2;
	f[u]=stk[loc]+1;
	if(f[u]>limit&&u!=1) return 0;
	return 1;
}

signed main() 
{
	memset(h,-1,sizeof h);
	cin>>n;
	for(int i=1;i<n;i++) 
	{
		int u,v;
		cin>>u>>v;
		add(u,v),add(v,u);
	}
	dfs1(1,0);
	int l=1,r=n;
	while(l<=r) 
	{
		int mid=(l+r)>>1;
		cnta=0;
		if(dfs2(1,0,mid)&&f[1]<=mid+1&&cnta+(f[1]>1)<=ansa) ansb=mid,r=mid-1;
		else l=mid+1;
	}
	cout<<ansa<<" "<<ansb<<endl;
	return 0;
} 
```

---

