# AT_arc229_e [ARC229E] Taka and Hashi

- 难度：提高+/省选−（difficulty=4）
- 标签：并查集, 广度优先搜索 BFS
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc229_e

## 题目描述

高桥以能分裂成著名喜剧二人组“Taka and Hashi”而闻名，也就是 Taka 和 Hashi。当 Taka 和 Hashi 合并时，他们会恢复成原来的高桥。

给定一个包含 $N$ 个顶点和 $M$ 条边的连通无向图，每条边标有 $1$、$2$ 或 $3$。第 $i$ 条边连接顶点 $u_i$ 和 $v_i$，标号为 $l_i$。图中没有自环，但可能有重边。

每条边只能由高桥、Taka、Hashi 三者中的一人通过，标号为 $1$ 的边只能由高桥通过，标号为 $2$ 的边只能由 Taka 通过，标号为 $3$ 的边只能由 Hashi 通过。

初始时，高桥位于顶点 $1$。高桥和其他人可以按任意顺序执行以下操作任意次（包括零次）：

- 高桥在他当前所在的顶点分裂成 Taka 和 Hashi。此时，Taka 和 Hashi 都在该顶点。
- 当前存在的某个人沿其能通过的一条边移动。
- 当 Taka 和 Hashi 位于同一顶点时，他们可以在该顶点合并，恢复成高桥。

请按升序列出所有可能的高桥最终所在顶点。

给定 $T$ 组测试数据，请对每组数据求解。

## 输入格式

输入按以下格式从标准输入给出：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每组测试数据 $\mathrm{case}_t$ 按以下格式给出：

> $N$ $M$  
> $u_1$ $v_1$ $l_1$  
> $u_2$ $v_2$ $l_2$  
> $\vdots$  
> $u_M$ $v_M$ $l_M$

## 输出格式

输出 $2T$ 行。  

对于每组测试数据，设 $a_1, a_2, \dots, a_k$ 为满足条件的顶点编号（升序排列），按以下格式输出：

> $k$ $a_1$ $a_2$ $\dots$ $a_k$

## 样例

### 样例输入 #1

```text
3
5 5
1 2 1
2 3 2
3 4 2
2 4 3
4 5 1
8 15
1 3 3
1 5 2
1 5 3
1 7 1
2 3 2
2 4 1
2 5 3
2 6 1
2 7 3
2 8 1
3 4 3
3 5 3
4 7 2
5 6 1
6 7 1
10 13
1 3 2
1 4 1
1 6 1
2 7 2
2 8 2
3 6 2
3 9 2
4 5 3
4 7 2
4 9 2
5 8 2
5 10 3
6 7 2
```

### 样例输出 #1

```text
4
1 2 4 5
8
1 2 3 4 5 6 7 8
4
1 4 5 6
```

## 提示

### 样例解释 1

考虑第一个测试数据。  

高桥可以通过标号为 $1$ 的边从顶点 $1$ 移动到顶点 $2$。在顶点 $2$ 分裂成 Taka 和 Hashi 后，Taka 沿路径 $2 \to 3 \to 4$ 移动，Hashi 沿边 $2 \to 4$ 移动，在顶点 $4$ 合并，即可使高桥位于顶点 $4$。  
另外，高桥还可以通过标号为 $1$ 的边移动到顶点 $5$。

无法使高桥位于顶点 $3$，因此满足条件的顶点为 $1, 2, 4, 5$。

### 约束条件

- $1 \leq T \leq 10^5$
- $2 \leq N \leq 2 \times 10^5$
- $N-1 \leq M \leq 2 \times 10^5$
- $1 \leq u_i < v_i \leq N$
- $1 \leq l_i \leq 3$
- 给定图是连通的。
- 所有测试数据的 $N$ 之和不超过 $2 \times 10^5$。
- 所有测试数据的 $M$ 之和不超过 $2 \times 10^5$。
- 所有输入值均为整数。

由 deepseek 翻译。

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_arc229_e [ARC229E] Taka and Hashi

- 作者：Adam_123（UID 924937）
- 发布时间：2026-09-07 18:05
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/dxkaedo5

$\color{FFFFFF}\text{赛后 2 分钟切，喜提 -31。}$

考虑在合体的状态下可以移动到的点。于是有两种移动方式：
- 直接通过一个 $1$ 类边移动；
- 先分成 taka 和 hashi，然后分别移动到同一个点，再在这个点合体。

我们会发现，所有合法的路径，一定形如：
$$
s\to u_1\to v_1\to u_2\to v_2\to\dots\to u_k\to v_k\to t
$$
其中 $u_i$ 表示第 $i$ 次分离的节点，$v_i$ 表示第 $i$ 次合体的节点，一个箭头表示一条路径，且在路径中没有其他的合体/分离。

我们可以发现，这个路径的每一个箭头所代表的路径一定属于上述两种移动方式的一种。

具体地，由于路径中没有其他的合体/分离操作，所以：
- 如果在路径起点处于合体状态，那么沿路径移动时的任意时刻都处于合体状态，此时即不断通过 $1$ 类边移动，属于上述的第一种移动方式；
- 否则，沿路径移动时的任意时刻都处于分离状态，此时即两人分别用 $2$ 和 $3$ 类边到达路径终点，属于上述的第二种移动方式。

考虑上述第二种移动方式，设我们希望在 $u$ 处分离，并在 $v$ 处汇合并合体，那么就相当于可以仅通过 $2$ 类边从 $u$ 到达 $v$，也可以仅通过 $3$ 类边从 $u$ 到达 $v$。

因此，我们可以分别将所有的 $2$ 和 $3$ 类边插入到两个并查集中，将 `fa` 数组分别记为 $S_2,S_3$，则可以通过第二种移动方式从 $u$ 到达 $v$ 就等价于 $S_2(u)=S_2(v)$ 且 $S_3(u)=S_3(v)$，也即 $(S_2(u),S_3(u))=(S_2(v),S_3(v))$。

于是，我们对于所有的 $i$ 都算出 $(S_2(i),S_3(i))$，再进行一次离散化即可求出所有的 $(S_2(i),S_3(i))$ 相同的 $i$ 构成的若干个集合，则每个集合内的点两两可达。

同时，通过第一种移动方式，每一条 $1$ 类边的两个端点也可达。所以我们就可以再开一个并查集 $S_1$，表示最终的通过所有合法路径移动的可达性，只需要将处理出的每一个 $(S_2(i),S_3(i))$ 相同的集合中的点合并，再插入所有的 $1$ 类边即可。

:::info[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
//#define int long long
const int N = 2e5 + 5;
int t, n, m, u[N], v[N], w[N], fa[3][N];
map <pair <int, int>, int> mp;
int getfa(int* f, int x) {
	return (f[x] == x ? x : f[x] = getfa(f, f[x]));
}
void merge(int* f, int x, int y) {
	x = getfa(f, x), y = getfa(f, y);
	if (x != y) f[x] = y;
}
int main() {
	//freopen(".in", "r", stdin);
	//freopen(".out", "w", stdout);
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> t;
	while (t--) {
		cin >> n >> m, mp.clear();
		for (int i = 1; i <= n; i++)
			fa[0][i] = fa[1][i] = fa[2][i] = i;
		for (int i = 1; i <= m; i++) {
			cin >> u[i] >> v[i] >> w[i];
			merge(fa[w[i] - 1], u[i], v[i]);
		}
		for (int i = 1; i <= n; i++) {
			if (!mp[{getfa(fa[1], i), getfa(fa[2], i)}])
				mp[{getfa(fa[1], i), getfa(fa[2], i)}] = i;
			else merge(fa[0], i, mp[{getfa(fa[
			1], i), getfa(fa[2], i)}]);
		}
		vector <int> ans;
		for (int i = 1; i <= n; i++)
			if (getfa(fa[0], i) == getfa(fa[0], 1))
				ans.push_back(i);
		cout << ans.size() << '\n';
		for (int i = 0; i < ans.size(); i++)
			cout << ans[i] << ' ';
		cout << '\n';
	}
	return 0;
}
```
:::

---

### 题解 2：ARC229E

- 作者：lijinmo（UID 1369278）
- 发布时间：2026-09-14 17:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/qmywmiww

## 解析

最直接的，只用类型 $1$ 的边就能到的点是可以的。

然后我们可以发现，如果能到达一个点，那么他能分别只用类型 $2$、只用类型 $3$ 到达的点也是能到达的。

考虑广搜。先沿着类型 $1$ 的边搜，然后每到达一个点，就把这个点能分别只用类型 $2$、只用类型 $3$ 到达的点加进搜索队列里。

能分别只用类型 $2$、只用类型 $3$ 到达就很好处理了。用两个并查集分别表示只用类型 $2$、只用类型 $3$ 时该点的祖先。然后我们用 `map` 来维护类型 $2$ 祖先和类型 $3$ 祖先都相同的点有哪些就行了。

时间复杂度 $\mathcal{O(n \log n)}$，是因为有 `map` 的原因。

[AC 记录](https://atcoder.jp/contests/arc229/submissions/79171925)

:::success[参考代码]
```cpp
#include<iostream>
#include<vector>
#include<queue>
#include<map>
#define int long long
using namespace std;
const int N=2e5+5;
int n,m;
vector<int> v[N];
bool flag[N];
int fa[N][2];
queue<int> q;
struct node
{
	vector<int> a;
};
map<int,node> ty[N];
inline int f(int x,int op){return (fa[x][op]==x)?x:(fa[x][op]=f(fa[x][op],op));}
inline void merge(int x,int y,int op){f(x,op)==f(y,op)?:fa[fa[x][op]][op]=fa[y][op];}
inline int read(){int out=0,fh=1;char cc=getchar();while((cc>'9' || cc<'0') && cc!='-'){cc=getchar();}if(cc=='-'){fh=-1;}while(cc>'9' || cc<'0'){cc=getchar();}while(cc>='0' && cc<='9'){out=out*10+cc-'0';cc=getchar();}return out*fh;}
inline void write(int x){if(x<0){x=-x;putchar('-');}if(x==0){putchar('0');return ;}int num=0;char c[60];while(x){c[++num]=(x%10)+48;x/=10;}while(num){putchar(c[num--]);}}
inline string readstr(){string ans="";char cc=getchar();while(cc==' ' || cc=='\r' || cc=='\n'){cc=getchar();}while(cc!=' ' && cc!='\r' && cc!='\n' && cc!=EOF){ans+=cc;cc=getchar();}return ans;}
inline void writestr(string s){int sz=s.size();for(int i=0;i<sz;i++){putchar(s[i]);}}
inline char readchar(){char cc=getchar();while(cc==' ' || cc=='\r' || cc=='\n'){cc=getchar();}return cc;}
inline void init()
{
	n=read(),m=read();
	for(int i=1;i<=n;i++)
	{
		v[i].clear();
		flag[i]=false;
		fa[i][0]=fa[i][1]=i;
		ty[i].clear();
	}
	for(int i=1;i<=m;i++)
	{
		int x=read(),y=read(),w=read();
		if(w==1)
		{
			v[x].push_back(y);
			v[y].push_back(x);
		}
		else
		{
			merge(x,y,w-2);
		}
	}
	for(int i=1;i<=n;i++)
	{
		int x=f(i,0),y=f(i,1);
		ty[x][y].a.push_back(i);
	}
	flag[1]=true;
	q.push(1);
	while(!q.empty())
	{
		int d=q.front();
		q.pop();
		for(auto t:ty[f(d,0)][f(d,1)].a)
		{
            if(!flag[t])
            {
                q.push(t);
                flag[t]=true;
            }
		}
		for(auto to:v[d])
		{
			if(flag[to]) continue;
			flag[to]=true;
			q.push(to);
		}
	}
	int cnt=0;
	for(int i=1;i<=n;i++)
	{
		if(flag[i]) ++cnt;
	}
	write(cnt);
	putchar('\n');
	for(int i=1;i<=n;i++)
	{
		if(flag[i])
		{
			write(i);
			putchar(' ');
		}
	}
	putchar('\n');
}
signed main()
{
	int t=read();
	while(t--)
	{
		init();
	}
	
	return 0;
}
```
:::

---

### 题解 3：题解：AT_arc229_e [ARC229E] Taka and Hashi

- 作者：NyaingCBC（UID 581015）
- 发布时间：2026-09-08 10:46
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/u3u6krtw

## 思路分析

我们维护出来高连通块，桥连通块。如果两个节点属于同一高连通块且属于同一桥连通块，那么显然二者属于同一个高桥连通块。

一个非常好的想法是建立虚点。即，我们定义 $p$ 在高连通块 $h_p$ 中，在桥连通块 $b_p$ 上，那么我们在高桥连通块中，将 $p$ 节点和虚点 $(h_p,b_p)$ 合并起来，那么两个属于同一高连通块且属于同一桥连通块的节点就被自动合并了。

于是此题可解，时间复杂度 $O(n\log n)$，瓶颈在于虚点编号映射，暂时没有线性想法（哈希表按照理论下界最优值视为 $\log^2$）。参考代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int t,n,m; vector<int>ans;
struct mersers{
	int f[400005];
	inline void reset(int s){ iota(f,f+s+1,0); }
	inline int find(int p){return f[p]!=p?f[p]=find(f[p]):p;}
	inline void merge(int l,int r){ f[find(l)]=find(r); }
}mss[4];
vector<pair<int,int>>ps;
signed main(){
	ios::sync_with_stdio(0);
	for(cin>>t;t;t--){
		cin>>n>>m; ps.clear();
		mss[1].reset(n*2);
		mss[2].reset(n);
		mss[3].reset(n);
		for(int i=1,l,r,t;i<=m;++i)
			cin>>l>>r>>t,mss[t].merge(l,r);
		for(int i=1;i<=n;++i)
			ps.emplace_back(mss[2].find(i),mss[3].find(i));
		sort(ps.begin(),ps.end());
		ps.erase(unique(ps.begin(),ps.end()),ps.end());
		for(int i=1;i<=n;++i){
			pair<int,int>cp=make_pair(mss[2].find(i),mss[3].find(i));
			int pos=lower_bound(ps.begin(),ps.end(),cp)-ps.begin()+n+1;
			mss[1].merge(i,pos);
		}
		for(int i=1;i<=n;++i)
			if(mss[1].find(i)==mss[1].find(1))
				ans.emplace_back(i);
		cout<<ans.size()<<endl;
		for(int v:ans) cout<<v<<" ";
		cout<<endl; ans.clear();
	}
}
```

---

### 题解 4：题解：AT_arc229_e [ARC229E] Taka and Hashi

- 作者：Deepsick（UID 2004018）
- 发布时间：2026-09-07 13:37
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/g5dseekh

::::info[闲话]
切 ABCDE，上大分。

什么叫 ABC 最高成绩五题的选手与 AK ARC 的编辑距离为 $2$。

这是 kenkoooo *2004？这是 kenkoooo *2004？这是 kenkoooo *2004？吓哭了。
::::
### 题意简述
给定一个无向图，其中边分为三类。如果从点 $x$ 到 $y$ 存在第一类边，或者既存在只含第二类边的路径，也存在只含第三类边的路径，则可以从 $x$ 移动到 $y$。求从点 $1$ 出发能到达哪些点。
### 做法
先在仅由第二类边和仅由第三类边连成的图中分别求出连通块，那么上述第二种情况就等价于 $x$ 和 $y$ 在两图中都属于同一块。所以可以将节点分成若干组，每个点的组号与它在两图中连通块号构成的数对一一对应。

于是两点之间相互可达当且仅当它们属于同一组，或者它们之间存在第一类边。记录哪些组之间有边然后从 $1$ 所在组开始跑 dfs 即可。
::::success[AC 代码]
```
#include <iostream>
#include <vector>
#include <map>
using namespace std;
#define P pair<int,int>
vector<int> a[3][200001],A[200001];
int vis1[200001],vis2[200001],vis[200001],blk[200001];
map<P,int> mp;
void dfs(vector<int> *a,int *vis,int i,int tag) {
  int j,k;vis[i]=tag;
  for(j=0;j<a[i].size();j++) if(!vis[k=a[i][j]]) dfs(a,vis,k,tag);
}
int main() {
  int T,n,m,i,j,u,v,w,cnt;
  cin>>T;
  while(T--) {
    cin>>n>>m;for(i=1;i<=n;i++) {
      vis1[i]=vis2[i]=vis[i]=0;
      a[0][i].clear();a[1][i].clear();a[2][i].clear();
    }
    for(i=1;i<=m;i++) {
      cin>>u>>v>>w;a[w-1][u].push_back(v);a[w-1][v].push_back(u);
    }
    cnt=0;for(i=1;i<=n;i++) if(!vis1[i]) dfs(a[1],vis1,i,++cnt);
    cnt=0;for(i=1;i<=n;i++) if(!vis2[i]) dfs(a[2],vis2,i,++cnt);
    mp.clear();cnt=0;for(i=1;i<=n;i++) {
      if(!mp[P(vis1[i],vis2[i])]) mp[P(vis1[i],vis2[i])]=++cnt;
      blk[i]=mp[P(vis1[i],vis2[i])];
    }
    for(i=1;i<=cnt;i++) A[i].clear();
    for(i=1;i<=n;i++) for(j=0;j<a[0][i].size();j++) {
      u=blk[i];v=blk[a[0][i][j]];
      if(u!=v) {A[u].push_back(v);A[v].push_back(u);}
    }
    dfs(A,vis,blk[1],1);
    cnt=0;for(i=1;i<=n;i++) cnt+=vis[blk[i]];
    cout<<cnt<<'\n';
    for(i=1;i<=n;i++) if(vis[blk[i]]) cout<<i<<(--cnt?' ':'\n');
  }
  return 0;
}
```
::::
[AC 记录](https://atcoder.jp/contests/arc229/submissions/78977423)。

---

### 题解 5：题解：AT_arc229_e [ARC229E] Taka and Hashi

- 作者：_Genius_（UID 617020）
- 发布时间：2026-09-07 15:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6jr7byjv

# 解题思路
我们建一个只有边权为 $2$ 的边的子图和一个只有边权为 $3$ 的边的子图。

注意到如果高桥在点 $u$ 分裂，在点 $v$ 能够合并的话，点 $u$ 和点 $v$ 在两个子图中都要连通。

我们定义 $d2_u$ 与 $d3_u$ 分别表示点 $u$ 在只有边权为 $2$ 的边的子图和只有边权为 $3$ 的边的子图中所属的连通块编号。

对于每个二元组 $(d2_u,\ d3_u)$，我们用 map 存一个代表元。

现在我们维护一个并查集，当遇到以下两种情况时合并：

1. 边 $(u,\ v)$ 的边权为 $1$，合并 $u$ 和 $v$。
2. 二元组 $(d2_u,\ d3_u)$ 有代表元，合并 $u$ 与代表元。

时间复杂度 $O(T((N + M)\alpha(N) + N \log N))$。
## 代码实现
::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5;
int l[N];
map<pair<int, int>, int> mp;
struct DSU {
    vector<int> fa;
    DSU(int n) { init(n); }
    void init(int n) {
        fa.assign(n + 5, 0);
        for (int i = 1; i <= n; i++) {
            fa[i] = i;
        }
        return ;
    }
    int find(int x) {
        return (fa[x] == x) ? x : fa[x] = find(fa[x]);
    }
    void unite(int x, int y) {
        x = find(x), y = find(y);
        if (x != y) {
            fa[x] = y;
            return ;
        }
        return ;
    }
};
void solve() {
    int n, m;
    cin >> n >> m;
    DSU d1(n), d2(n), d3(n);
    mp.clear();
    int u, v;
    for (int i = 1; i <= m; i++) {
        cin >> u >> v >> l[i];
        if (l[i] == 1) d1.unite(u, v);
        if (l[i] == 2) d2.unite(u, v);
        if (l[i] == 3) d3.unite(u, v);
    }
    for (int i = 1; i <= n; i++) {
        if (!mp.count(make_pair(d2.find(i), d3.find(i)))) {
            mp[make_pair(d2.find(i), d3.find(i))] = i;
        } else {
            d1.unite(i, mp[make_pair(d2.find(i), d3.find(i))]);
        }
    }
    vector<int> ans;
    for (int i = 1; i <= n; i++) {
        if (d1.find(1) == d1.find(i)) {
            ans.push_back(i);
        }
    }
    cout << ans.size() << "\n";
    for (int f : ans) cout << f << " ";
    cout << "\n";
    return ;
}
int main() {
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    int T;
    cin >> T;
    while (T--) {
        solve();
    }
    return 0;
}
```
::::

---

### 题解 6：AT_arc229_e

- 作者：jojo222（UID 1046434）
- 发布时间：2026-09-12 17:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jt27osza

无论是高桥、高还是桥，可活动的区域都是所在的联通块。高桥分裂再到一个位置合并，也就是高和桥都可达。

维护高桥、高和桥的并查集，根据高和桥的联通块编号建成一个二元组，再两两合并二元组相同的点。
```cpp
int t, n, m, u, v, l;
signed main()
{
	read(t);
	while(t--)
	{
		read(n, m);
		dsu a(n), b(n), c(n);
		rep(i, 1, m)
		{
			read(u, v, l);
			if(l == 1) a.unite(u, v);
			else if(l == 2) b.unite(u, v);
			else c.unite(u, v);
		}
		map<pii, vector<int>> mp;
		rep(i, 1, n) mp[{b.find(i), c.find(i)}].pb(i);
		for(auto [_, x] : mp)
			rps(i, 1, x.size())
				a.unite(x[i-1], x[i]);
		write(a.mp[a.find(1)].size(), '\n');
		sort(a.mp[a.find(1)].begin(), a.mp[a.find(1)].end());
		for(int x : a.mp[a.find(1)]) write(x, ' ');
		write('\n');
	}
	return 0;
}
```

---

### 题解 7：题解：AT_arc229_e [ARC229E] Taka and Hashi

- 作者：Lyria（UID 360083）
- 发布时间：2026-09-07 11:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8f8whca5

先考虑 Takahashi 的移动方式：

1. Takahashi 自身只能沿着标号为 $1$ 的边移动。
2. Takahashi 可以在某个点 $u$ 分裂成 Taka 和 Hashi。由于 Taka 只能走标号为 $2$ 的边，Hashi 只能走标号为 $3$ 的边，如果他们最终能在点 $v$ 合并重新变回 Takahashi，必须满足 $u$ 和 $v$ 之间既存在由 $2$ 类边构成的路径，也存在由 $3$ 类边构成的路径。

这意味着：只要两个点 $u$ 和 $v$ 在 $2$ 类边构成的子图中连通，并且在 $3$ 类边构成的子图中也连通，那么 Takahashi 就可以在 $u$ 和 $v$ 之间互相到达。

因此，问题转换成了：
- Takahashi 本身可以在 $1$ 类边上自由移动；
- 如果两个点既在 $2$ 类边构成的子图中连通，又在 $3$ 类边构成的子图中连通，我们也可以在它们之间连上一条 Takahashi 可以通行的无向边。

考虑如何快速找出所有能互相到达的点对。我们可以分别对 $1$ 类边、$2$ 类边、$3$ 类边维护并查集。
- 两个点 $u, v$ 满足上述条件，当且仅当它们在 $2$ 类边并查集中的根节点相同，且在 $3$ 类边并查集中的根节点也相同。也就是说，每个点在后两个并查集中的根节点二元组 $(fa_{2,i}, fa_{3,i})$ 是完全一样的。我们只需要用一个 `map` 记录每个二元组首次出现的点编号。遍历每个点 $i$，若当前二元组之前已经出现过，就将当前点与之前记录的点在 $1$ 类边的并查集中合并。

最后，所有与点 $1$ 在 $1$ 类边并查集中处于同一连通块的点，就是 Takahashi 可以到达的点。单组数据时间复杂度为 $O((n+m)\log n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 2000005
using namespace std;
int fa[4][N];
int find(int id,int x){
    return fa[id][x]==x?x:fa[id][x]=find(id,fa[id][x]);
}
void unionn(int id,int x,int y){
    x=find(id,x),y=find(id,y);
    if(x^y) fa[id][x]=y;
}
signed main(){
    cin.tie(0)->sync_with_stdio(0);
    int T;
    cin>>T;
    while(T--){
        int n,m;
        cin>>n>>m;
        for(int j=1;j<=3;j++) for(int i=1;i<=n;i++) fa[j][i]=i;
        for(int i=1;i<=m;i++){
            int u,v,l;
            cin>>u>>v>>l;
            unionn(l,u,v);
        }
        map<pair<int,int>,int> mp;
        for(int i=1;i<=n;i++){
            pair<int,int> p={find(2,i),find(3,i)};
            if(mp[p]) unionn(1,mp[p],i);
            else mp[p]=i;
        }
        vector<int> res;
        for(int i=1;i<=n;i++) if(find(1,1)==find(1,i)) res.push_back(i);
        cout<<res.size()<<"\n";
        for(auto x:res) cout<<x<<" "; cout<<"\n";
    }
}
```

---

### 题解 8：ARC229E

- 作者：wwwidk1234（UID 728483）
- 发布时间：2026-09-08 21:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fdkhz4r2

非常有意思的一道题。

考虑 Takahashi 在 $x$ 处进行分裂，然后再在 $y$ 处进行合并。由题意知此时 Taka 必须要从 $x$ 出发经过若干条 $2$ 边能走到 $y$，Hashi 必须要从 $x$ 出发经过若干条 $3$ 边能走到 $y$。

于是从 $x$ 出发能到 $y$ 的充要条件就出来了：要么 Takahashi 本体直接经过 $1$ 边走得到 $y$，要么分裂，然后 Taka 走 $2$ 边，Hashi 走 $3$ 边到 $y$，然后在 $y$ 进行合并。

于是可以考虑开两个并查集 $S_1,S_2$，然后对于每一个点 $u$ 记录 $u$ 所在的连通块编号 $(c_1,c_2)$，然后对于所有 $(c_1,c_2)$ 相同的点合并为一个组。然后从 $1$ 开始跑一遍广搜，每次从队列拿出 $u$，如果 $u$ 能扩展到 $v$，那就把 $v$ 及其所在组的所有点全部加入队列并标记访问。最终输出访问过的点即可。

官方题解似乎有不用 BFS 的实现，但是我好像没看懂（

<https://atcoder.jp/contests/arc229/submissions/79077617>

---

### 题解 9：题解：AT_arc229_e [ARC229E] Taka and Hashi

- 作者：KaedeTwilight（UID 1037841）
- 发布时间：2026-09-08 21:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tlb3lxyh

# solution
不妨尝试构建一个新图，使得图中两个点可达当且仅当原图中一个点可以由 $1$ 的状态通过一些操作到达另一个点的 $1$ 的状态。

容易发现两点可以连边当且仅当它们在原图中有类型为 $1$ 的边或者两点间既有一条只由 $2$ 构成的路径，又有一条只由 $3$ 构成的路径。

上面的条件用并查集维护即可。此时暴力连边是 $O(n^2)$ 的。考虑到我们只求可达性，建出一些虚点，两点之间的连边变为两点和虚点之间的连边。

用到了 map，而且我的并查集只写了路径压缩，时间复杂度 $O(n \log n)$。

# code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1000000;
int T,n,m,uu,vv,ww;
vector<int> v[5][N];
unordered_map<long long,int> mp;
struct DSU
{
	int fa[N];
	void pqh(int x)
	{
		for(int i=1;i<=x;i++)
		{
			fa[i]=i;
		}
		return;
	}
	int Find(int x)
	{
		if(fa[x]==x)
		{
			return x;
		}
		return fa[x]=Find(fa[x]);
	} 
	void merge(int x,int y)
	{
		int fx=Find(x),fy=Find(y);
		fa[fx]=fy;
		return;
	}
}s[5];
void solve()
{
	cin>>n>>m;
	for(int i=1;i<=n+n;i++)
	{
		for(int j=1;j<=3;j++)
		{
			v[j][i].clear();
		}
	}
	for(int i=1;i<=m;i++)
	{
		cin>>uu>>vv>>ww;
		v[ww][uu].push_back(vv);
		v[ww][vv].push_back(uu);
	}
	s[2].pqh(n),s[3].pqh(n);
	for(int i=1;i<=n;i++)
	{
		for(auto j:v[2][i])
		{
			s[2].merge(i,j);
		}
		for(auto j:v[3][i])
		{
			s[3].merge(i,j);
		}
	}
	int idx=n;
	mp.clear();
	for(int i=1;i<=n;i++)
	{
		long long op=1ll*s[2].Find(i)*(n+1)+s[3].Find(i);
		if(!mp.count(op))
		{
			idx++;
			mp[op]=idx;
		}
		op=mp[op];
		v[1][op].push_back(i);
		v[1][i].push_back(op);
	}
	s[1].pqh(idx);
	for(int i=1;i<=idx;i++)
	{
		for(auto j:v[1][i])
		{
			s[1].merge(i,j);
		}
	}
	int cnt=0;
	for(int i=1;i<=n;i++)
	{
		if(s[1].Find(i)==s[1].Find(1))
		{
			cnt++;
		}
	}
	cout<<cnt<<"\n";
	for(int i=1;i<=n;i++)
	{
		if(s[1].Find(i)==s[1].Find(1))
		{
			cout<<i<<" ";
		}
	}
	cout<<'\n';
	return;
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin>>T;
	while(T--)
	{
		solve();
	}
	return 0;
}
```

---

### 题解 10：题解：AT_arc229_e [ARC229E] Taka and Hashi

- 作者：Shellchen（UID 935896）
- 发布时间：2026-09-07 21:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nl9g7ep6

神秘题。

将权值为 $1,2,3$ 的边看作三个图，分别称为 $1,2,3$ 图。首先在 $2$ 图和 $3$ 图上 BFS 跑出所有点的连通块编号。

之后，用一个 `map<pair<int,int>,vector<int>>` 维护同时属于 $2$ 图和 $3$ 图的指定编号的连通块的点的集合。

然后 BFS $1$ 图，每次扩展一个点的时候可以沿 $1$ 图上的边扩展。同时利用上面的 `map` 查询和当前点在 $2$ 图和 $3$ 图中都在同一连通块的点，扩展到这里面所有点即可。注意同一个连通块对不要重复扩展，可以用一个 `set` 维护是否扩展过，或者扩展完干脆直接清空。

复杂度 $O((N+M)\log N)$。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ui unsigned int
#define i128 __int128_t
#define u128 __uint128_t
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#ifdef int
#define inf 1e18
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#else
#define ll long long
#define inf 1e9
#define infl 1e18
#define popc(x) __builtin_popcount(x)
#define ctz(x) __builtin_ctz(x)
#define clz(x) __builtin_clz(x)
#define popcl(x) __builtin_popcountll(x)
#define ctzl(x) __builtin_ctzll(x)
#define clzl(x) __builtin_clzll(x)
#define pll pair<ll,ll>
#endif
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define sin(x) sinl(x)
#define cos(x) cosl(x)
#define tan(x) tanl(x)
#define push emplace
#define pb emplace_back
#define pf emplace_front
const int N=5e5+10,mod=998244353;
int n,m;
vector<int>adj1[N],adj2[N],adj3[N];
int c2[N],c3[N];
bool vis[N];
map<pii,vector<int>>gp;
void bfs(int* c,vector<int>* adj)
{
	fill(c+1,c+n+1,-1);
	int cid=0;
	for(int i=1;i<=n;i++) if(c[i]==-1)
	{
		queue<int>q;
		q.push(i),c[i]=cid;
		while(q.size())
		{
			int u=q.front();
			q.pop();
			for(auto v:adj[u]) if(c[v]==-1) c[v]=cid,q.push(v);
		}
		cid++;
	}
}
void solve()
{
	cin>>n>>m;
	for(int i=1;i<=n;i++) adj1[i].clear(),adj2[i].clear(),adj3[i].clear(),vis[i]=0;
	gp.clear();
	for(int i=0;i<m;i++)
	{
		int u,v,l;
		cin>>u>>v>>l;
		if(l==1) adj1[u].pb(v),adj1[v].pb(u);
		else if(l==2) adj2[u].pb(v),adj2[v].pb(u);
		else adj3[u].pb(v),adj3[v].pb(u);
	}
	bfs(c2,adj2);
	bfs(c3,adj3);
	for(int i=1;i<=n;i++) gp[{c2[i],c3[i]}].pb(i);
	queue<int>q;
	set<pii>act;
	q.push(1),vis[1]=1;
	while(q.size())
	{
		int u=q.front();
		q.pop();
		for(auto v:adj1[u]) if(!vis[v]) vis[v]=1,q.push(v);
		pii key={c2[u],c3[u]};
		if(act.find(key)==act.end())
		{
			act.insert(key);
			for(auto v:gp[key]) if(!vis[v]) vis[v]=1,q.push(v);
		}
	}
	vector<int>res;
	for(int i=1;i<=n;i++) if(vis[i]) res.pb(i);
	cout<<res.size()<<'\n';
	for(auto v:res) cout<<v<<' ';
	cout<<'\n';
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int t;
	cin>>t;
	while(t--) solve();
	return 0;
}
```
:::

---

### 题解 11：[ARC229E] Taka and Hashi

- 作者：fft_traveler（UID 1387479）
- 发布时间：2026-09-05 23:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4fysvch1

:::info[牢骚]
开局自带“慢热”属性，导致 A 题构造题要做 20min，B 题想了很久才出做法。（先写的 C 再写的 B）此时时间已经过半。

D 题看了 inf 年发现不会，Nim 游戏之类的博弈论太烂了，感觉很慌，不敢刷新排行榜，然后开 E，发现是图论，~~据说 Atcoder 的图论题都很水~~，于是果断开 E。

可以成功吗？
:::

### 简要题意：

给你 $N$ 点 $M$ 边的无向图 $G$，初始高桥在 `1` 然后你可以在任意时刻将高桥分裂为高和桥，如果高和桥在同一个点，也可以把高和桥合并为高桥。

边有三类，分别只能经过高桥、高和桥，求最后高桥可出现的所有顶点。

### 初步观察

~~这不是水题吗？~~ 你直接 BFS，每个点有三类状态，分别表示高桥、高和桥经过了这个点，然后如果高桥在，那么高和桥一定在，而高和桥在的话那么高桥一定在，直接 BFS 一下不就好了吗？

然后你很快意识到这样有问题，我合并的时候高和桥不一定是分裂的时候的高和桥，举个 Hack 数据的例子：

```
1
4 4
1 2 1
1 3 1
2 4 2
3 4 3
```

正确答案是：

```
3
1 2 3
```

但你输出了：

```
4
1 2 3 4
```

为什么，因为你 1 的时候将其分裂为高和桥，此时你的高可以走到 4，但是桥不可以。但你的程序会以为此时我 1 可以以高桥的身份走到 2，然后将其分裂为高和桥，让桥走到 4，此时你的程序就认为是 4 高和桥可以同时到达然后合并为高桥，然后就错了。

~~还好我考场上没有吃这一个罚时。~~

### 修正算法

考虑一下，为什么我们刚刚的做法不行。发现其本质问题是刚刚的做法同时存在“高和高桥”或者“桥和高桥”的状态，使我们的 BFS 算法错误。

怎么办呢？我们考虑我们能不能不使我们的算法出现这种同时存在的矛盾状态，高桥肯定是免不了的，所以我们考虑最终我们 BFS 的时候不出现高和桥这两种状态。

那如果他确实能够是同一个高桥分裂得到怎么办？我们考虑什么时候高桥可以分裂并合并得到。

最后你发现，对于点对 $(u,v)$ 如果存在一条**只走 $l_i=2$ 的边**路径且存在一条**只走 $l_i=3$ 的边**，那么就说明我能够在点 $u$ 的时候将高桥分裂为高和桥，然后在点 $v$ 的时候合并为高桥。我们称这样的二元对为满足条件的二元对。

于是问题似乎变得简单了？

### 构建完整算法

首先，如果存在上述所说的点对 $(u,v)$ 我们可以在“仅有高桥状态的图”上面加上一条双向边。

但是这样的点对太多了，可达 $n^2$ 个，你发现不需要每个两两连边。具体来说，如果 $(1,2),(1,3),(2,3)$ 满足条件，那么可以只连 $(1,2),(2,3)$ 因为这是无向图。

因此，我们首先先将 $l_i=3$ 的那些连通块求出，设 $tg_i$ 表示第 $i$ 个点所在的联通块的编号。然后你在 $l_i=2$ 的图上也求出连通块，如果连通块中存在点 $u,v$ 满足 $tg_u=tg_v$ 那么就说明 $(u,v)$ 是满足条件的，两两之间连边，但是我们可以**依次连边**，就如刚刚所说的例子一样。

最终我们再在“仅有高桥状态的图”上面跑一边 BFS 就可得出答案。

时空复杂度肯定都是 $O(N+M)$ 的。

### ~~三键写~~代码

[code](https://atcoder.jp/contests/arc229/submissions/78983070)

似乎并没有什么坑点和边界条件。

### 后记

![](https://cdn.luogu.com.cn/upload/image_hosting/019hf5ia.png)

活了，没死。

可惜 Performance 没有上金。

---

### 题解 12：题解：AT_arc229_e [ARC229E] Taka and Hashi

- 作者：__O_v_O__（UID 752549）
- 发布时间：2026-09-07 14:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m22gfb1a

我们发现，高桥要从某个 $x$ 走到 $y$，一定是走一段 $1$，再分裂开，两部分分别走 $2$ 和 $3$，接着合并又走一段 $1$，一直重复下去。这个形式启发我们建一个新图，其中原图中的 $1$ 边仍然保留，而在所有满足能在 $x$ 分裂后走到 $y$ 合并的 $(x,y)$ 对间也连边。

如果直接暴力判断每个 $(x,y)$ 是否会连边显然不可行，然而我们考虑 $(x,y)$ 有边的条件：只需 $x,y$ 可以通过 $2,3$ 边相连，也就是 $x,y$ 在只保留 $2,3$ 边后形成的图上均在同一个连通块中。我们考虑给每个点 $2$ 个权值 $(a,b)$ 表示它在只保留 $2/3$ 边的图上的所在连通块编号，$(x,y)$ 存在的条件转化为它们两个权值都相等。

那么现在所有 $(a,b)$ 相同的点都可以两两到达，并查集维护即可。注意还要加上原图的 $1$ 边。

**AC code:**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
int T,n,m,u[N],v[N],l[N],fa[N],c2[N];
int c3[N],c[N],p[N],an[N],nu[N];
int fi(int x){
	return fa[x]==x?x:fa[x]=fi(fa[x]);
}
void un(int x,int y){fa[fi(x)]=fi(y);}
signed main(){
	ios::sync_with_stdio(0),cin>>T;
	while(T--){
		cin>>n>>m;
		for(int i=1;i<=m;i++)cin>>u[i]>>v[i]>>l[i];
		for(int i=1;i<=n;i++)fa[i]=i;
		for(int i=1;i<=m;i++)if(l[i]==2)un(u[i],v[i]);
		for(int i=1;i<=n;i++)c2[i]=fi(i);//权值a
		for(int i=1;i<=n;i++)fa[i]=i;
		for(int i=1;i<=m;i++)if(l[i]==3)un(u[i],v[i]);
		for(int i=1;i<=n;i++)c3[i]=fi(i);//权值b
		for(int i=1;i<=n;i++)
			nu[i]=c2[i]*(n+1)+c3[i],p[i]=i;//nu把权值数对(a,b)做哈希
		sort(p+1,p+n+1,[](int a,int b){
			return nu[a]<nu[b];
		});
		int cn=0,no=-1;
		for(int i=1;i<=n;i++){
			if(nu[p[i]]!=no)cn++,no=nu[p[i]];
			c[p[i]]=cn;//按不同(a,b)分成的连通块编号
		}
		for(int i=1;i<=cn;i++)fa[i]=i;
		for(int i=1;i<=m;i++)
			if(l[i]==1)un(c[u[i]],c[v[i]]);//原图1边
		int tp=fi(c[1]),k=0;
		for(int i=1;i<=n;i++)
			if(fi(c[i])==tp)an[++k]=i;
		cout<<k<<'\n';
		for(int i=1;i<=k;i++)cout<<an[i]<<' ';
		cout<<'\n';
	}
	return 0;
}
```

---

### 题解 13：题解：AT_arc229_e [ARC229E] Taka and Hashi

- 作者：reinvnt（UID 1420984）
- 发布时间：2026-09-06 09:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9poqnyrt

## 前言
bushi，赛时遭天谴了，我第一次知道赛时能跳 CloudFlare，这题写出来一直交不上......
## Solution
我们对标签 $1$、$2$、$3$ 分别建图，显然地，若合并点 $x$ 可达，当且仅当存在一个已经单人可达的顶点 $v$，满足 $v$ 和 $x$ 在标签 $2$、标签 $3$ 图中都连通。

我们考虑使用并查集来维护两点是否在某张图上连通，$inc_{j,i}$ 表示在 $j+1$ 号图中祖先为 $i$ 的点有哪些，其中 $j \in [0,2]$，$i \in [1,n]$，可以启发式合并做，也可以在并查集跑完后再做，$biln_{j,i}$ 表示在 $j+1$ 号图中第 $i$ 个点所在连通块。

处理出并查集后，我们考虑处理出所有在 $2$ 号和 $3$ 号图上都连通的点集，两点 $u$ 和 $v$ 若在同一点集中，当且仅当两点在 $2$ 号和 $3$ 号图中都连通，即在并查集中祖先相同，这里用 map 可以维护每一个点集的编号，我们不妨设对于点集 $i$，$inc_{3,i}$ 表示这个点集包含了哪些点。

然后从 $1$ 号点开始 DFS，依次遍历在 $inc_{0,biln_{0,i}}$ 中的点和 $inc_{3,biln_{3,i}}$ 中的点，最后输出所有可达点即可。

记得不只要标记某个点是否走过，还要标记某个点集是否走过，不然会被卡到 $O(n^2)$。 
## Code
赛时代码写的很丑陋，有很多数组是混用的，比如 `vis` 数组中第一维是 $0$ 和 $3$ 的是标记点，是 $1$ 和 $2$ 的是标记点集编号，并且 $inc_{1,i}$ 和 $inc_{2,i}$ 都是没啥用的，单纯写的时候以为会用。

时间复杂度 $O(n\log n)$。
::::info[Code]
```cpp
#include<bits/stdc++.h>

#define ztyroy_AK_AT_arc229
#define hyc_qcz_jmr_baoyouwo_AC

#define made_by_ztyroy return 0;
#define int long long

#define rep(i,f,s) for(int i=f;i<=s;i++)
#define fep(i,f,s) for(int i=f;i<s;i++)
#define per(i,f,s) for(int i=f;i>=s;i--)
#define pef(i,f,s) for(int i=f;i>s;i--)

namespace FastIO{
	template <typename T> inline void read(T &x){
		x=0;
		T f=1;
		T c=getchar();
		for(;!isdigit(c);c=getchar()){
			if(c=='-'){
				f=-1;
			}
		}
		for(;isdigit(c);c=getchar()){
			x=(x<<1)+(x<<3)+(c^48);
		}
		x*=f;
	}
	template <typename T,typename... Args> inline void read(T &x,Args &...args){
		read(x);
		read(args...);
	}
	template <typename T> inline void print(T x){
		if(x<0){
			putchar('-');
			x=-x;
		}
		if(x>9){
			print(x/10);
		}
		putchar((x%10)^48);
	}
	template <typename T,typename... Args> inline void print(T x,Args ...args){
		print(x);
		putchar('\n');
		print(args...);
	}
}

using namespace std;
using namespace FastIO;
struct DSU{
	int fa;
}p[3][200005];
int T,n,m,u,v,op,biln[4][200005],cnt;
bool vis[4][200005];
vector<int>inc[4][200005]; 
map<pair<int,int>,int>mp;
int find_an(int thr,int now){
	if(p[thr][now].fa==now)return now;
	return p[thr][now].fa=find_an(thr,p[thr][now].fa);
}
void con(int thr,int fir,int sec){
	int an_fir=find_an(thr,fir);
	int an_sec=find_an(thr,sec);
	if(an_fir==an_sec)return ;
	p[thr][an_fir].fa=an_sec;
}
void dfs(int now,int thi){
	stack<pair<int,int> >st; 
	if(!vis[thi^1][biln[thi][now]]){
		vis[thi^1][biln[thi][now]]=1;
		for(auto i:inc[thi][biln[thi][now]]){
			if(vis[thi][i]==1)continue;
			vis[thi][i]=1,st.push({i,thi});
		}
	}
	if(!vis[(3-thi)^1][biln[3-thi][now]]){
		vis[(3-thi)^1][biln[3-thi][now]]=1;
		for(auto i:inc[3-thi][biln[3-thi][now]]){
			if(vis[3-thi][i]==1)continue;
			vis[3-thi][i]=1,st.push({i,3-thi});
		}
	}
	while(!st.empty())dfs(st.top().first,st.top().second),st.pop();
}
void solve(){
	read(n,m),cnt=0;
	map<pair<int,int>,int>().swap(mp);
	rep(i,1,n)rep(j,0,2)p[j][i].fa=i,vector<int>().swap(inc[j][i]);
	rep(i,1,m)read(u,v,op),con(op-1,u,v);
	rep(i,1,n)rep(j,0,2)biln[j][i]=find_an(j,i),inc[j][biln[j][i]].emplace_back(i);
	rep(i,1,n)vector<int>().swap(inc[3][i]),vis[0][i]=vis[1][i]=vis[2][i]=vis[3][i]=0;
	rep(i,1,n){
		if(mp.find({biln[1][i],biln[2][i]})==mp.end()){
			++cnt;
			mp[{biln[1][i],biln[2][i]}]=cnt;
			biln[3][i]=cnt;
			inc[3][cnt].emplace_back(i); 
		}
		biln[3][i]=mp[{biln[1][i],biln[2][i]}];
		inc[3][mp[{biln[1][i],biln[2][i]}]].emplace_back(i); 
	}
	dfs(1,0); 
	cnt=0;
	rep(i,1,n)cnt+=vis[0][i];
	print(cnt),putchar('\n');
	rep(i,1,n)if(vis[0][i])print(i),putchar(' ');
	putchar('\n');
} 
signed main(){
	ztyroy_AK_AT_arc229
	hyc_qcz_jmr_baoyouwo_AC
	read(T);rep(i,1,T)solve();
	made_by_ztyroy
}
```
::::

---

