# AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 并查集, 生成树, 最大公约数 gcd
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc469_f

## 题目描述

给定一个长度为 $N$ 的正整数序列 $A$。

有一个带权完全无向图，包含 $N$ 个顶点。

顶点编号为 $1,2,\dots,N$。

对于满足 $1 \leq i < j \leq N$ 的 $i$ 和 $j$，连接顶点 $i$ 和顶点 $j$ 的边的权值为 $A_i$ 与 $A_j$ 的最大公约数。

请你求出该图生成树中所包含边的权值之和的最大可能值。

## 输入格式

输入从标准输入给出，格式如下：

> $N$  $A_1$  $A_2$  $\dots$  $A_N$

## 输出格式

输出一行，表示答案。

## 样例

### 样例输入 #1

```text
3
4 6 12
```

### 样例输出 #1

```text
10
```

### 样例输入 #2

```text
5
5 14 15 21 42
```

### 样例输出 #2

```text
43
```

### 样例输入 #3

```text
2
1 1000000
```

### 样例输出 #3

```text
1
```

## 提示

### 样例解释 1

该完全图有如下三条边。

- 连接顶点 1 和 2 的边，权值为 2
- 连接顶点 1 和 3 的边，权值为 4
- 连接顶点 2 和 3 的边，权值为 6

选择第二条和第三条边，可以得到边权和为 10，为最大可能值。

### 数据范围

- $2 \leq N \leq 2 \times 10^5$
- $1 \leq A_1 < A_2 < \dots < A_N \leq 10^6$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：abc469_f 题解

- 作者：yangshengyue（UID 1720478）
- 发布时间：2026-08-03 13:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/59rq62z6

## 前言
二六年十月十三日勘误。

赛时又一次 AC 了 ABCDEF。
F 挺套路的。

:::info[题面翻译]{open}
给定一个 $n$ 个点的完全图，每边的边权为两端点权的最大公因数，求此图的最大生成树边权和。

- $2 \leq N \leq 2 \times 10^5$
- $1 \leq A_1 \lt A_2 \lt \dots \lt A_N \leq 10^6$
:::

:::warning[敬告]
$O(N^2)$ 的 Prim 和 $O(N^2\log{N^2} )$ 的 Kruskal 就别写了。
:::

:::info[正解挺好想的]
类似 Kruskal。

依次对 $i=\max(A),\max(A)-1,\dots,1$ 进行以下操作：

- 寻找点权是 $i$ 的倍数的点集；
- 使用并查集：若点集内存在两个顶点不在同一连通块，就往最大生成树中加入权值为 $i$ 的边将它们连通。
:::

:::info[正确性证明]
因为我们是从最大的 $i$ 开始倒序遍历，所有比 i 大的权值我们都已经提前处理过了，所有能通过更大的边权合并的连通块，早已经在处理更大的数值的时候被合并为同一个块了。此时剩下的分属不同连通块、且都含因子 i 的点，它们之间能获得的最大可能边权恰好就是 $i$，我们此时选择用 $i$ 的边合并它们，就是当前能做出的最优贪心选择，完全符合最大生成树的要求。
:::

:::info[复杂度证明]
记 $\max(A)$ 为 $A$。

所有 $i$ 的倍数枚举总次数为：$\sum_{i=1}^{A}\left\lfloor \frac{A}{i} \right\rfloor \approx A\log{A}$。

加上并查集，总复杂度 $O(A\log A + n\cdot\alpha(n))$。
:::

:::success[AC code]{open}
```cpp
#include<bits/stdc++.h>
#define ll long long
#define re register
#define pb push_back
using namespace std;
const int A=1e6+5,N=2e5+5;
ll n,m,fa[N],a[N],pos[A],cnt,ans; 
ll find(int x){
	return (fa[x]==x?x:fa[x]=find(fa[x]));
}
int main(){
	cin>>n;
	for(re int i=1;i<=n;i++){
		cin>>a[i];
		pos[a[i]]=i;
		fa[i]=i;
	}
	for(re int i=A;i>=1;i--){
		int d=i;vector<int>id;
		while(d<A){
			if(pos[d])id.pb(pos[d]);
			d+=i;
		}
		if(id.size()<2)continue;
		int u=id[0];
		for(re int j=1;j<id.size();j++){
			int v=id[j];
			int fu=find(u),fv=find(v);
			if(fu!=fv){
				fa[fu]=fv;
				ans+=i;
				cnt++; 
			}
			if(cnt==n-1)break;
		}
		if(cnt==n-1)break;
	}
	cout<<ans<<endl;
	return 0;
}

```
:::

---

### 题解 2：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-08-04 11:36
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0iyn77uz

[$\mathcal{Link}$](https://atcoder.jp/contests/abc469/tasks/abc469_f)

## 思路

首先科普一下这个经典的 trick。

:::info[如何用 $\mathcal{O(n\log n)}$ 的时间求出每一个数的倍数的个数]
我们可以开一个 $10^6$ 的数组统计每一个数出现的次数。然后再累加每一个数的倍数的出现次数之和。复杂度 $\mathcal{O(\frac{n}{1}+\frac{n}{2}+\dots +\frac{n}{n})=\mathcal{O(n\times (1+\frac{1}{2}+\frac{1}{3}+\dots+\frac{1}{n}))}}=\mathcal{O(n\log n)}$。
:::

对于这道题，$1\le a_1< a_2< \dots< a_n\le 10^6$。所以我们可以开一个 $10^6$ 的数组统计每一个数是否出现（所有数互不相同）。然后用上述 trick，枚举每一个数能否作为最大公约数，再枚举它的倍数是否出现。剩下的部分类似 Kruskal。

## 代码
:::success[[AC](https://atcoder.jp/contests/abc469/submissions/78107964)]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define _i128 __int128
#define oo 1000000000000000000
#define pii pair<int, int>
#define fi first
#define se second
#define for1(i, a, b) for (int i = (a); i <= (b); i++)
#define for2(i, a, b) for (int i = (a); i >= (b); i--)
#define pr(x) cout << #x << " = " << (x) << "\n"
const int N = 1e6 + 5;
int TT = 1;
int a[N], fa[N];
bool p[N];

int get(int x)
{
	return x == fa[x] ? x : fa[x] = get(fa[x]);
}

void solve()
{
	int n; cin >> n;
	for1(i, 1, n) cin >> a[i], p[a[i]] = 1;
	for1(i, 1, 1e6) fa[i] = i;
	int ans = 0, cnt = 0;
	for2(i, 1e6, 1){
		int lst = 0;
		for (int j = i; j <= 1e6; j += i)
			if (p[j]){
				if (lst){
					int u = get(lst), v = get(j);
					if (fa[u] != fa[v])
						cnt++, ans += i, fa[u] = v;
					if (cnt == n - 1)
						return cout << ans << "\n", void();
				}
				lst = j;
			}
	}
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    //freopen(".in", "r", stdin);
    //freopen(".out", "w", stdout);
    //cin >> TT;
    while (TT--)
        solve();

    return 0;
}
```
:::

---

### 题解 3：ABC 469 F

- 作者：CDSuperDuo（UID 1605052）
- 发布时间：2026-08-02 15:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ajy1tg08

这道题要求最大生成树，边权为两个数的最大公约数。

我们使用 Kruskal + 倍数枚举：

- 从大到小枚举最大公约数的值 $i$。
- 所有是 $i$ 的倍数的数，它们之间的最大公约数至少是 $i$。
- 把这些点用并查集连起来，边权为 $i$。

因为我们是从大到小枚举，所以第一次连边时一定是最优的。

然后这道 F 就被秒了。纪念第一次场切 F。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+10;
int n,a[N],t[N],fa[N];
int find(int x){
	if(fa[x]==x) return x;
	return fa[x]=find(fa[x]);
}
int ans,c;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];t[a[i]]=i,fa[i]=i;
	}
	for(int i=1e6;i>=1&&c+1<=n;i--){
		int x=0;
		for(int j=i;j<=1e6;j+=i){
			if(t[j]){
				if(x==0) x=t[j];
				else{
					int u=find(x),v=find(t[j]);
					if(u!=v){
						fa[u]=v,ans+=i,c++;
					}
				}
			}
		}
	}cout<<ans;
	return 0;
}
```
[AC 记录](https://atcoder.jp/contests/abc469/submissions/78051777)

为什么我不早点看这道题呢，要去死磕 E 呢？？？

---

### 题解 4：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：AC_love（UID 186472）
- 发布时间：2026-08-04 17:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2qi445i3

边数是 $O(n^2)$ 级别的，暴力加边排序再跑 Kruskal 肯定炸飞了，考虑换个思路。

然后我们意识到：本题并不需要先加边后排序，我们可以直接从大到小枚举边权，这样就保证了边的枚举是有序的。

我们枚举一个边权 $w$ 时，找到所有满足 $a_i$ 是 $w$ 的倍数的 $i$ 点，这些点之间可以互相连边。因为我们的 $w$ 是从大到小枚举的，所以这时肯定是把这些点全部合并到一棵生成树里最优。

复杂度与因数个数有关，令 $k$ 为所有 $a_i$ 因数个数的平均值，复杂度 $O(nk \log n)$，$10^6$ 以内的自然数因数最多也就 $240$ 个，显然可过。

---

### 题解 5：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2026-08-04 15:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y00yvtlg

# AT_abc469_f [ABC469F] GCD Maximum Spanning Tree 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc469_f)。

## 题意

给定一个序列 $a_i$，有一个完全图，第 $u$ 个节点与第 $v$ 个节点的无向边权值为 $\gcd(a_u,a_v)$，求最大生成树。

## 思路

考虑 Kruskal 的过程，我们从大到小枚举 $d$，这个时候满足 $d|a_u$ 和 $d|a_v$ 的 $(u,v)$ 就可以连起来了。

但是复杂度太高。你考虑连对着一个点连就行了，因为是完全图，我们的目的是连通，我对着一个连肯定不影响答案。

~~直接做完了，不知道为什么能放 f。而且还有原题。~~

复杂度调和级数乘上反阿克曼函数。

## AC 代码

~~忽略我的代码没用按秩合并，我懒，行了吧。~~

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
#define int long long
int in()
{
	int k=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
	return k*f;
}
void out(int x)
{
	if(x<0)putchar('-'),x=-x;
	if(x<10)putchar(x+'0');
	else out(x/10),putchar(x%10+'0');
}
const int N=2e6+10;
int f[N],a[N];
void init(int n){for(int i=1;i<=n;i++)f[i]=i;}
int find(int x){return f[x]==x?x:f[x]=find(f[x]);}
void merge(int x,int y){f[find(x)]=find(y);}
vector<int>p[N];
signed main()
{
	int n=in(),m=0;
	for(int i=1;i<=n;i++)a[i]=in(),m=max(m,a[i]),p[a[i]].push_back(i);
	init(n);int ans=0,res=n;
	for(int i=m;i>=1&&res>1;i--)
	{
		int c=-1;
		for(int g=i;g<=m;g+=i)
		{
			for(int v:p[g])
			{
				if(c==-1)c=v;
				else if(find(c)!=find(v))ans+=i,res--,merge(c,v);
			}
			if(res==1)break;
		}
	}
	out(ans);
	return 0;
}
```

---

### 题解 6：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：Jian_ak5ac_simple（UID 1343796）
- 发布时间：2026-08-05 13:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/th0mn2qg

~~一道非常水的第六题~~

注意力题，注意到点非常多，建图直接爆炸，那么我们可以枚举边权，因为边权最大是 $10^6$ 的。

两个 $x$ 的倍数相连的边权至少是 $x$，所以考虑从高往低枚举边权再用并查集维护是否产生环，这样不会因为两点之间有更大的边权而错误，这正符合克鲁斯卡尔的最大生成树的思想。

代码如下：

```cpp
#include<bits/stdc++.h>
#include<cmath>
#define fr(i,a,b) for(int i=(a);i<=(b);i++)
#define rf(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
#define pb push_back
#define mk make_pair
#define po pop_back
#define fi first
#define se second
using namespace std;
const int N = 2e5+2;
const int M = 1e6+2;
int n,mx,edg;
int f[N],sz[N],a[N],pos[M];
int find(int x){return f[x]==x?x:f[x] = find(f[x]);}
ll ans;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n;
	fr(i,1,n)cin>>a[i],pos[a[i]] = i,mx = max(mx,a[i]),f[i] = i;
	rf(i,mx,1){
		int rt = -1;
		for(int j=i;j<=mx;j+=i){
			if(pos[j]==0)continue;
			if(rt==-1)rt = pos[j];
			else{
				int x = find(pos[j]),y = find(rt);
				if(x==y)continue;
				if(sz[x]>sz[y])swap(x,y);
				f[x] = y,sz[y]+=sz[x];
				edg++,ans+=i;//cout<<i<<" "<<rt<<" "<<pos[j]<<"\n";
				if(edg==n-1){cout<<ans;return 0;}
			}
		}
	}
	cout<<ans;	
	return 0;
}




```

---

### 题解 7：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-08-05 11:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z7gqetw7

## 题意简述

有一张 $n$ 个点的完全图，给定权值 $\{a_n\}$，$i$ 和 $j$ 之间的无向边边权为 $\gcd(a_i,a_j)$。求这张图的最大生成树权值之和。

## 思路

不妨对于 $x \mid \gcd(a_i,a_j)$ 都在 $i,j$ 之间插入一条边权为 $x$ 的边。由于 $x \le \gcd(a_i,a_j)$，这并不会影响最大生成树。

考虑 Kruskal 的过程。我们从大到小枚举边权 $w$，则边连接的两个结点 $i,j$ 必须满足 $w \mid a_i,a_j$。

考虑所有 $w \mid a_i$ 的 $i$，我们要将这些点使用边权为 $w$ 的边连成一个连通块。枚举所有合法的 $i$ 并记录当前需要连成的的连通块结点 $u$。如果 $i$ 和 $u$ 已经被连通就跳过，否则连通 $i,u$ 并记录答案。$u$ 可以任取一个 $w \mid a_i$ 的 $i$。

注意到 $\{a_n\}$ 的值域只有 $10^6$，不妨开一个桶，第 $i$ 个位置存储满足 $a_j = i$ 的 $j$ 或不存在。枚举 $w \mid a_i$ 时只需要从桶取出所有 $w$ 的倍数位置即可，总共的枚举次数只有 $\sum_{i=1}^V \frac{V}{i} = O(V \log V)$。

连通性可以采用并查集简单维护，设 $V = \max a_i$，视并查集实现时间复杂度为 $O(V \log V \log n)$ 或 $O(V \log V \alpha(n))$ 且常数较小。

## 代码
我的代码不带按秩合并，时间复杂度 $O(V \log V \log n)$。
```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int V = 1000000; // 值域
using ll = long long;
int n;
struct dsu {
  int f[200007];
  inline void init() {
    for (int i = 1; i <= n; i++)
      f[i] = i;
  }
  int find(int u) { return u == f[u] ? u : f[u] = find(f[u]); }
  inline void merge(int u, int v) { f[find(u)] = find(v); }
  inline bool same(int u, int v) { return find(u) == find(v); }
} c;
int idx[1000007]; // 桶
ll ans = 0;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  memset(idx, -1, sizeof(idx));
  cin >> n;
  c.init();
  for (int i = 1, a; i <= n; i++) {
    cin >> a;
    idx[a] = i;
  }
  for (int i = V; i >= 1; i--) {
    for (int j = i, lst = -1; j <= V; j += i) // lst 表示上一个存在的结点，已经和更小的结点连成了连通块
      if (idx[j] != -1) {
        if (lst != -1)
          if (!c.same(lst, idx[j])) { // 不连通
            ans += i;
            c.merge(lst, idx[j]);
          }
        lst = idx[j];
      }
  }
  cout << ans << '\n';
}
```

---

### 题解 8：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：Awakend_Wolf_Kng（UID 1817781）
- 发布时间：2026-08-05 09:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/te6t1rk9

## 题目翻译
有 $n$ 个点的图与一个长度为 $n$ 的数组 $A$，连接点 $u$ 与点 $v$ 的长度为 $\gcd(A_u,A_v)$，求这个图的最**大**生成树。

$A_i \leq 10^6,2 \leq n \leq  2\times 10^5$
## 思路
既然 $A_i \leq 10^6$，则对于所有 $ i,j \in [1,n],i,j \in N,\gcd(A_i,A_j) \leq 10^6 $。所以我们可以从大到小枚举 $\gcd(A_i,A_j)$ 的值，就可以套上 Kruskal 模板了。
## AC Code
```cpp
#include <iostream>
using namespace std;
int fa[1000001];
int sz[1000001];
bool exist[1000001];
int a[200001];
int find(int u){
    if(fa[u]!=u)fa[u]=find(fa[u]);
    return fa[u];
}
void unite(int u,int v){
    u=find(u);v=find(v);
    if(u==v)return;
    if(sz[u]<sz[v])swap(u,v);
    fa[v]=u;
    sz[u]+=sz[v];
}
int main(){
    int n;
    cin>>n;
    for(int i=0;i<n;i++){
        cin>>a[i];
        exist[a[i]]=true;
        fa[a[i]]=a[i];
        sz[a[i]]=1;
    }
    long long ans=0;
    int blk=n;
    for(int d=1000000;d>=1;d--){
        if(blk==1)break;
        int root=-1;
        for(int k=d;k<=1000000;k+=d){
            if(exist[k]){
                if(root==-1){
                    root=k;
                }
                else{
                    if(find(k)!=find(root)){
                        unite(k,root);
                        ans+=d;
                        blk--;
                        if(blk==1)break;
                    }
                }
            }
        }
    }
    cout<<ans<<endl;
}

```

---

### 题解 9：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：Trent900（UID 1145280）
- 发布时间：2026-08-04 20:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2axo2o0a

其实不需要并查集。

考虑直接跑 kruskal，然后一共有 $\mathcal{O}(n ^ 2)$ 条边，但是我们发现，对于一个 $a \subseteq A$，如果 $\gcd a = x$，那么里面最多会连上 $\mathcal{O}(|a|)$ 条权值为 $x$ 的边。这启示我们从大到小直接枚举边权，对于边权 $i$，我们需要遍历的元素数量只有 $i$ 的所有倍数。这样，这是一个调和级数，时间复杂度的下限便来到了 $\mathcal{O}(V \log V)$。

继续上面的想法。我们找到 $i$ 的所有倍数与 $A$ 的交集 $S$。显然我们之前的操作已经把 $S$ 中的元素连接成了 $g$ 个块。那么跨块的边权肯定是 $i$。如果它是 $i$ 的倍数 $ki$，那么肯定已经在遍历到 $ki$ 的时候被处理完了。那么我们连接 $g - 1$ 条跨块的边，然后把这些点标记成同一个块即可（回收开头）。我们发现 $O(|S|)$ 可以完成这些操作，于是时间复杂度取到了上述的下限，问题解决。

---

### 题解 10：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：Xue_Zhoujun_RhF6（UID 1341270）
- 发布时间：2026-08-04 19:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/djujbgki

:::info[题意]
给定长度为 $N\le 2\times10^5$ 的严格递增正整数序列 $A$，借此构造出一个完全无向图，$(i,j)$ 的边权为 $\gcd(A_i, A_j)$。求该图的最大生成树的边权和。
:::

:::info[Hint1]
暴力建图跑 Kruskal 的复杂度为 $\mathcal O\left(N^2\log\max A\right)$，显然超时。正难则反，根据 $u,v$ 求 $\gcd$ 不行，那就考虑用 $\gcd$ 或因数求最大边权。
:::

:::info[Hint2]
对于任意正整数 $d$，若两个顶点满足 $d \mid A_i,A_j$，则它们之间的边权至少为 $d$。
:::

:::success[Solution]
先阅读 Hints。因此我们可以**从大到小**枚举 $d$，将所有 $A$ 值能被 $d$ 整除的顶点用权值 $d$ 的边连通。这样当我们处理完所有 $d$ 后即可。用于从大到小枚举，所以因数 $d$ 必是 $\gcd$。

时间复杂度：$O(M \log M \times \alpha(N))$。空间 $O(M+N)$。其中 $M = \max A \le 10^6$。
:::

:::success[关键代码]
```cpp
int N, A[MAXN], P[MAXA];
void solve() {
  // #define MULTITEST
  qr(N), qra(A, N);
  auto mx = *max_element(A + 1, A + 1 + N);
  LP(i, N) { P[A[i]] = i; }
  Dsu dsu(N+1);
  ll ans = 0;
  LPM(V, mx) {
    vi b;
    for (int i = V; i <= mx; i += V) if (P[i]) b.EB(P[i]); // 所有边权为$V$的倍数的点，在从大到小的前提下必为gcd
    if (SZ(b) > 1) {
      auto rt = dsu.find(b.front());
      bool first = true;
      for (auto &u : b) {
        if (first) { first = false; continue; }
        if (dsu.find(u) != rt) {
          dsu.merge(rt, u)，
          rt = dsu.find(rt); // 启发式合并或按秩合并就要加这条，因为根可能会变
          ans += V;
        }
      }
    }
  }
  qw(ans);
}
```
:::

---

### 题解 11：ABC469F

- 作者：ssy666666（UID 1305759）
- 发布时间：2026-08-02 11:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f7tts7fp

回顾一下 Kruskal 的算法流程：我们用一个并查集维护连通性，从大到小往里加边。

那我们对于每个数 $p$，维护一下有哪些 $A_i$ 是它的倍数，那么从大到小枚举这些数 $p$，若 $A_i$ 和 $A_j$ 都是它的倍数，那么加一条边权为 $p$ 的边，因为 $\gcd(A_i,A_j) \ge p$，如果之前连了，当前的 $p$ 必然没有影响。实际上，你不需要对于每对 $A_i,A_j$ 都连，只需要保证每个 $A_i$ 都连了至少一次即可。正确性显然。

我的实现有点差，时间复杂度 $O(n \sqrt n \alpha(n))$。其实通过枚举倍数，由调和级数可知，能达到 $O(n \log n \alpha(n))$。

## AC Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std ;
const int MAXN = 2e5 + 7 ;
const int MAXV = 1e6 + 7 ;
int a[MAXN] ;

bool vis[MAXV] ;

struct DSU {
	vector<int> p ;
	vector<int> sz ;
  
	void init(int SZ) {
		p.clear() ;
		for ( int i = 0 ; i <= SZ ; i ++ ) {
			p.push_back(i) ;
			sz.push_back(1) ;
		}
		return ;
	}
  
  	int get_fa(int u) {
		if (p[u] == u)	return u ;
		return p[u] = get_fa(p[u]) ;
	}
  
  	bool merge(int u , int v) {
  		if (u == v)	return 0 ;
		int FaU = get_fa(u) , FaV = get_fa(v) ;
		if (FaU != FaV) {
			if (sz[FaU] > sz[FaV]) {
				sz[FaU] += sz[FaV] ;
				p[FaV] = FaU ;
			}
        	else {
				sz[FaV] += sz[FaU] ;
				p[FaU] = FaV ;
			}
			return 1 ;
		}
		return 0 ;
	}
}g ;

vector<int> p[MAXV] ;

signed main()
{
//	freopen("" , "r" , stdin) ;
//	freopen("" , "w" , stdout) ;

	ios::sync_with_stdio(0) ;
	cin.tie(0) ;
	cout.tie(0) ;
	
	int n ;
	cin >> n ;
	for (int i = 1 ; i <= n ; i ++) {
		cin >> a[i] ;
	}
	
	for (int i = 1 ; i * i <= a[n] ; i ++) {
		if (a[n] % i == 0) {
			vis[i] = 1 ;
			vis[a[n] / i] = 1 ;
		}
	}
	
	int ans = 0 ;
	for (int i = 1 ; i <= n ; i ++) {
		for (int j = 1 ; j * j <= a[i] ; j ++) {
			if (a[i] % j == 0) {
				p[j].push_back(i) ;
				p[a[i] / j].push_back(i) ;
			}
		}
	}
	
	g.init(n) ;
	for (int i = 1000000 ; i >= 1 ; i --) {
		for (int j = 0 ; j < (int)p[i].size() - 1 ; j ++) {
			if (g.merge(p[i][j] , p[i][j + 1])) {
				ans += i ;
			}
		}
	}
	
	cout << ans ;
	
	return 0 ;
}
```

---

### 题解 12：AT_abc469_F 题解

- 作者：Neo1031（UID 1350567）
- 发布时间：2026-08-03 14:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/f2kgra2k

## 题目大意

一个 $n$ 个点的无向图，两个点 $i,j$ 之间的边权为 $\gcd(a_i, a_j)$，求该图的最大生成树。

## 思路

很明显这是一个类似于最小生成树的题目，所以使用 kruskal。那么我们首先想到枚举每条边然后建生成树，但很显然会超时。所以我们换个思路，从大到小枚举 $1 \le d \le a_n$，找到所有 $a_i$ 是 $d$ 的倍数的顶点没连的连接，然后按正常的最小生成树方法写就行了。

## Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2e5 + 5;
const int MAXA = 1e6 + 5;
int n;
int a[N];
int fa[N], siz[N];
vector<int> node;
vector<int> g[MAXA];
void init() {
	for (int i = 1; i <= n; i++) fa[i] = i, siz[i] = 1;
}
int find(int x) {
	if (x == fa[x]) return x;
	return fa[x] = find(fa[x]);
}
bool merge(int x, int y) {
	x = find(x), y = find(y);
	if (x == y) return 0;
	if (siz[x] < siz[y]) swap(x, y);
	fa[y] = x;
	siz[x] += siz[y];
	return 1;
}
signed main() {
	scanf("%lld", &n);
	for (int i = 1; i <= n; i++) {
		scanf("%lld", &a[i]);
		g[a[i]].push_back(i);
	}
	init();
	int ans = 0, edge = 0;
	for (int i = a[n]; i; i--) { // 从大到小枚举
		node.clear();
		for (int j = i; j <= a[n]; j += i) { // 枚举倍数
			for (auto it : g[j]) {
				node.push_back(it);
			}
		}
		if ((int) node.size() <= 1) continue;
		int fi = node[0];
		for (auto it : node) { // kruskal
			if (fi == it) continue;
			if (merge(fi, it)) {
				ans += i;
				edge++;
				if (edge == n - 1) {
					printf("%lld", ans);
					return 0;
				}
			}
		}
	}
	printf("%lld", ans);
	return 0;
}
```

---

### 题解 13：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：anke2017（UID 1076971）
- 发布时间：2026-08-04 11:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gc6eoa3e

好题。（虽然有原）

考虑到 $a_i\le 10^6$，而 $n\le 2\times 10^5$，图还是完全图，枚举每条边显然不现实。但是，我们可以等价的枚举边的权值（从大到小），并将所有可以被这个权值整除的边贪心地合并到一个连通块里面。由于这个过程类似于 kruskal 算法，所以它的正确性是有保障的。

什么？对于每个数枚举哪些数能整除，然后 TLE 了？你预处理就好了嘛。

什么？你在单个边权内枚举边的两个端点，然后 TLE 了？容易发现，如果你的目标是并成一个连通块的话，可以直接钦定某一个连通块的父亲做合并后的父亲。所以其实不存在这个问题。

时间复杂度 $O(\sum\sqrt{a_i}\alpha(n))$，空间复杂度 $O(\sum d(a_i))$。

如果 $a_i=i$（像原题那样），可以将枚举因数改为调和级数的做法，从而实现 $O(n\log n\alpha(n))/O(n)$ 的复杂度。

```cpp
#include<bits/stdc++.h>
using namespace std;
int a[1010101];
vector<int> e[1010101];
int f[1010101];
#define find _find 
__inline int find(int now){
    if(f[now]==now)return now;
    return f[now]=find(f[now]);
}
int main(){
    ios::sync_with_stdio(false);cin.tie(0);
    int n;cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i];
        for(int j=1;j*j<=a[i];j++){
            if(a[i]%j==0){
                e[j].push_back(i);
                e[a[i]/j].push_back(i);
            }
        }
        f[i]=i;
    }
    long long ans=0;
    for(int i=1000000;i;i--){
        if(!e[i].size())continue;
        int st=e[i][0];
        for(auto x:e[i]){
            if(find(x)==find(st))continue;
            ans+=i;
            f[find(x)]=find(st);
        }
    }
    cout<<ans<<'\n';
}
```

闲话：这题在我通过上一道通过的题之后（当时大致知道了本题做法）$0.1h$ 就通过了。

---

### 题解 14：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：love__luogu（UID 1906787）
- 发布时间：2026-08-04 09:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0mqkzee3

## 思路
从 kruscal 的角度来想，这道题我们贪心的去做，因为要求的是最大生成树，所以边权从大到小排，然后我们考虑一下 gcd 的性质，首先如果 $a$,$b$ 是 $g$ 的一个倍数那么他们的 gcd 至少是 $g$，那么我们只需要去枚举值域，然后每次去求它的一个倍数，然后我们只需要找到第一个倍数点 $g$ 为代表即可，然后看看能不能与其他的点合并，然后我们就得到一个 $V \log V \log M$ 的做法。

对于题目里的另一个条件 $i<j$ 这个其实无所谓，因为我们都是无向边，所以正着来和反着来是一样的，这样我们只需要建边就行。
## 做法
把每个数字的下标都存下来，随后在求的时候我们考虑枚举因数，因为是求最大值所以我们要倒序枚举。

然后我们每次找到一个点我们就去枚举，并判断是否在一个联通图，如果不在那么这一次的答案就是 $g$，这样我们不难发现这个操作可以用并查集。
## 代码
```cpp
#include <bits/stdc++.h>
#define ll long long
#define IOS ios::sync_with_stdio(false), cin.tie(nullptr), cout.tie(nullptr)
using namespace std;
const int N = 2e5 + 10;
const int V = 1e6 + 10;
int n;
int pos[V],fa[N];
int find(int x){
    if(fa[x] == x)return x;
    return fa[x] = find(fa[x]);
}
bool merge(int u,int v){
    u = find(u),v = find(v);
    if(u == v)return 0;
    fa[v] = u;
    return 1;
}
signed main() {
    IOS;
    cin>>n;
    int maxx = 0;
    for(int i = 1;i <= n;++i){
        int a;
        cin>>a;
        pos[a] = i;
        maxx = max(maxx,a);
    }
    for(int i = 1;i <= n;++i)fa[i] = i;
    ll ans = 0;
    for(int g = maxx;g >= 1;--g){
        int res = 0;
        for(int x = g;x <= maxx;x += g){
            int v = pos[x];
            if(v == 0)continue;
            if(res == 0)res = v;
            else{
                if(merge(res,v)){
                    ans += g;
                }
            }
        }
    }
    cout<<ans<<"\n";
}
```

---

### 题解 15：题解：AT_abc469_f [ABC469F] GCD Maximum Spanning Tree

- 作者：Kenton（UID 1256270）
- 发布时间：2026-08-04 16:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3oonv5bh

# [ABC469 F] GCD Maximum Spanning Tree

## 题意简述

给出一张 $ n $ 个节点的无向完全图，每个节点有点权 $ A_i $，连接边 $ (u, v) $ 的价值是 $ \gcd(A_u, A_v) $，求出价值和最大的生成树。

## 题解

观察 Kruskal 算法过程的贪心性质，可以发现：在构建最大生成树时，应优先选择价值较大的边。

因此可以从大到小枚举边的价值 $ i $，这时可以选用的边的端点，点权都应该是 $ i $ 的倍数。

枚举 $ i $ 所有小于 $ 10 ^ 6 $ 的倍数，取出点权对应的节点，看一下一共有多少个连通块，记作 $ cnt $。

从中任选出 $ cnt - 1 $ 条边，将这些连通块连起来。

上述做法正确的原因是：对于确定的边价值，可用的边的端点除以价值的商不需要互质，因为如果两商不互质，则这条边一定会在更早时被处理。

可以预处理点权与节点编号的对应关系。

时间复杂度：$ O(m \log m \log n) $ ( $ m = A_n $ )。

## 参考代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int n, fa[200010], rev[1000010], ans;
int get(int x) {
    if (x == fa[x]) return x;
    return (fa[x] = get(fa[x]));
}
void merge(int x, int y) {
    int fx = get(x), fy = get(y);
    fa[fy] = fx;
}
signed main() {
    cin >> n;
    for (int i = 1; i <= n; i++) {
        fa[i] = i;
        int ai; cin >> ai;
        rev[ai] = i;
    }
    for (int i = 1000000; i; i--) {
        map <int, int> mp;
        for (int j = i; j <= 1000000; j += i) if (rev[j]) mp[get(rev[j])] = 1;
        if (mp.size() <= 1) continue;
        ans += (mp.size() - 1) * i;
        vector <int> v;
        for (auto x: mp) v.emplace_back(x.first);
        for (int i = 1; i < v.size(); i++) merge(v[i - 1], v[i]);
    }
    cout << ans;
    return 0;
}
```

---

