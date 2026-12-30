# AT_abc456_e [ABC456E] Endless Holidays

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 图论建模, 强连通分量
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc456_e

## 题目描述

AtCoder 王国有 $N$ 个城市，分别编号为 $1, 2, \dots, N$。有 $M$ 条双向道路连接着若干城市，第 $i$ 条道路连接城市 $U_i$ 和 $V_i$。任意两个城市之间都可以通过若干条道路互达。

在 AtCoder 王国，一周共有 $W$ 天，分别为第 $1, 2, \dots, W$ 天，第 $W$ 天的下一天又是第 $1$ 天。

每个城市在一周的不同天会有不同的休息日。城市 $i$ 是否在一周的第 $j$ 天为休息日，用长度为 $W$ 的字符串 $S_i$ 描述：若 $S_i$ 的第 $j$ 个字符为 `o`，则第 $j$ 天是休息日；若为 `x`，则该天为工作日。

高桥会选择一个喜欢的城市，并于第 $1$ 天中午到达。每晚之后，他可以选择留在当前城市，或移动到一个与当前城市有直接道路相连的城市。请输出是否存在一种移动方式，使得高桥每天中午所在的城市均为休息日。如果可以，输出 `Yes`，否则输出 `No`。

共给出 $T$ 组测试数据，请分别作答。

## 输入格式

输入从标准输入读入，格式如下：

> $T$  $\mathrm{case}_1$  $\mathrm{case}_2$  $\vdots$  $\mathrm{case}_T$

其中，$\mathrm{case}_i$ 表示第 $i$ 组测试数据，格式如下：

> $N$   $M$  
> $U_1$   $V_1$  
> $U_2$   $V_2$  
> $\vdots$  
> $U_M$   $V_M$  
> $W$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$

## 输出格式

输出共 $T$ 行。第 $i$ 行输出第 $i$ 组测试数据的答案。

## 样例

### 样例输入 #1

```text
3
4 4
1 2
1 4
2 4
2 3
3
xxo
xox
oxo
oxx
1 0
4
oooo
5 5
1 4
2 3
4 5
3 4
2 5
7
oxxxxxx
xxoxxxo
xxxoxox
xoxxoxx
oxxxoxx
```

### 样例输出 #1

```text
Yes
Yes
No
```

## 提示

### 样例解释 1

对于第一组测试数据，例如可以沿城市 $4 \to 2 \to 1 \to 4 \to 2 \to 1 \to \cdots$ 的路径不断移动，满足条件。或者也可以不断在 $3 \to 2 \to 3 \to 3 \to 2 \to 3 \to \cdots$ 间移动，也能满足。

对于第二组测试数据，可以一直待在城市 $1$，满足条件。

对于第三组测试数据，无法始终在休息日到达某个城市。

### 数据范围

- $1 \leq T \leq 10^5$
- $1 \leq N \leq 10^5$
- $N-1 \leq M \leq 10^5$
- $1 \leq U_i < V_i \leq N$
- 任意两城市之间均可互达
- $2 \leq W \leq 10$
- $T, N, M, U_i, V_i, W$ 均为整数
- $S_i$ 是长度为 $W$ 的仅包含 `o` 和 `x` 的字符串
- 所有测试数据中 $N$ 之和不超过 $10^5$
- 所有测试数据中 $M$ 之和不超过 $10^5$

由 ChatGPT 5 翻译

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：读题：AT_abc456_e [ABC456E] Endless Holidays

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-04 11:06
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/z1j4wwkq

显然考虑拆点，然后变成一个 $n\times w$ 个点的有向图，我们现在有 $n$ 个可能的出发点，你需要从这些点出发然后走到一个环上。

flc 转化错题了，以为可以自由选择出发日期，于是认为是所有点都可以作为起点，于是问题就变成了判断图上是否存在环。

判断是否存在环是简单的，把图的 dfs 树拉出来，根据性质可知存在环当且仅当存在返祖边。

交了一发，过了。

为什么看错题了也可以是对的？

如果你要 hack 这个做法当且仅当图中有环而第一天的点不能走到环上。

考虑到环的形成是因为时间是呈现一个环状的，也就是若存在环那么一定有周一的点。

于是直接搜环就是对的。这样你就得到了一个无比简洁的做法。

```cpp
#include<bits/stdc++.h>
#define eps (1e-12)
#define inf ((int)1e18)
#define lowbit(x) ((x)&(-(x)))
#define mod 998244353
#define int long long
#define N 100005
using namespace std;
inline char get_char(bool op);
inline int read();
inline void print(int x);
inline int qpow(int a,int b=mod-2);
inline int gcd(int a,int b);
vector<int>v1[N*10];
string s[N*10];
vector<int>ve[N*10];
bool vis[N*10];
bool in[N*10];
bool dfs(int x){
    vis[x]=1;
    in[x]=1;
    for(int i:ve[x])
    if(in[i]){
        cout<<"Yes\n";
        return 1;
    }else if(!vis[i]){
        if(dfs(i))return 1;
    }
    in[x]=0;
    return 0;
}
inline void solve(){
    int n,m;
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    v1[i].clear();
    for(int i=1;i<=n;i++)
    v1[i].push_back(i);
    while(m--){
        int u,v;
        cin>>u>>v;
        v1[u].push_back(v);
        v1[v].push_back(u);
    }
    int w;
    cin>>w;
    for(int i=1;i<=n*w;i++)
    vis[i]=in[i]=0,ve[i].clear();
    for(int i=1;i<=n;i++)
    cin>>s[i],s[i]=" "+s[i];
    for(int i=1;i<=n;i++)
    for(int j=1;j<=w;j++)
    if(s[i][j]=='o'){
        int nxt=(j==w?1:j+1);
        for(int qwq:v1[i])
        if(s[qwq][nxt]=='o')
        ve[i+(j-1)*n].push_back(qwq+(nxt-1)*n);
    }
    for(int i=1;i<=w*n;i++)
    if(!vis[i]){
        if(dfs(i))return;
    }
    cout<<"No\n";
}
signed main(){
    int t=1;
    t=read();
    while(t--)solve();
    return 0;
}
inline int gcd(int a,int b){
    int flc=min(__builtin_ctz(a),__builtin_ctz(b)),tmp;
    b>>=__builtin_ctz(b);
    while(a){
        a>>=__builtin_ctz(a);
        tmp=b-a;
        if(a<b)b=a;
        a=abs(tmp);
    }
    return (b<<flc);
}
inline char get_char(bool op=1){
    if(op)return getchar();
    static char buf[1000000],*p1=buf,*p2=buf;
    return p1==p2&&(p2=(p1=buf)+fread(buf,1,1000000,stdin),p1==p2)?EOF:*p1++;
}
inline int read(){
    int sum=0,fish=1;
    char c=get_char();
    while((c<'0'||c>'9')&&c!='-')c=get_char();
    if(c=='-')fish=-1,c=get_char();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=get_char();
    return sum*fish;
}
inline void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
inline int qpow(int a,int b){
	int ans=1;
	while(b){
		if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
	}
	return ans;
}
// SnowMix♪ 魔法のミュージックで
// この暖かい銀世界に夢を描くよ uLaLaLaLa
// SnowMix♪ さあ見せてあげる
// 夜明けの空に 灯すメロディ
```

---

### 题解 2：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2026-05-04 11:06
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/6umzlsxs

考虑 Endless 的充要条件是什么，显然是走入一个循环状物，于是考虑建模转化成环。$W$ 非常小，trivially，考虑建出分层图（拆点），依照原边向下一层能走到的点连有向边，排除掉不能走到的状态点连的边，判能否由起点走到有向环即可。这个显然排除不可达的点拓扑排序判环即可。

---

### 题解 3：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：asd890123（UID 1074084）
- 发布时间：2026-05-04 08:23
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/ommbp5tw

这道题我们可以用记忆化搜索做，需要注意当中要额外引入 vis 做记录，可是如果直接每次全部重置会超时，所以我们用一个 ```std::set``` 记录被标记过的点，最后只重置 ```std::set``` 里记录的就行。

时间复杂度 $O(wn)$，代码：

```cpp
#include"bits/stdc++.h"
const int N = 1e5 + 5;
int n,m,w;
std::set<std::pair<int,int> > se;
bool vis[11][N];
bool memo[11][N];
bool dp[11][N];
std::vector<int> g[N];
std::string s[N];
bool f(int day,int u){
    if (memo[day][u]) return dp[day][u];
    if (vis[day][u]) return dp[day][u] = 1;
    vis[day][u] = 1;
    se.insert({day,u});
    int tomm = (day + 1) > w ? day + 1 - w : day + 1;
    if (s[u][tomm - 1] == 'o') 
        if (f(tomm,u)) return memo[day][u] = 1,dp[day][u] = 1;
    for (int v : g[u])
        if (s[v][tomm - 1] == 'o')
            if (f(tomm,v)) return memo[day][u] = 1,dp[day][u] = 1;
    return memo[day][u] = 1,dp[day][u] = 0;
}
int main(){
    std::cin.tie(0)->sync_with_stdio(0);
    int T;
    for (std::cin >> T;T--;){
        std::cin >> n >> m;
        for (int i = 1;i <= n;i++) g[i].clear();
        for (int i = 1;i <= m;i++){
            int u,v;std::cin >> u >> v;
            g[u].push_back(v);
            g[v].push_back(u);
        }
        std::cin >> w;
        for (int i = 1;i <= w;i++) std::fill(memo[i] + 1,memo[i] + 1 + n,0);
        for (int i = 1;i <= n;i++) std::cin >> s[i];
        bool find = 0;
        for (int i = 1;i <= n;i++){
            se.clear();
            if (s[i][0] == 'o' && f(1,i)){
                for (auto p : se) vis[p.first][p.second] = 0;
                std::cout << "Yes\n";
                find = 1;
                break;
            }
            for (auto p : se) vis[p.first][p.second] = 0;
        }
        if (!find) std::cout << "No\n";
    }
    return 0;
}
```

---

### 题解 4：题解：[ABC456E] Endless Holidays

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-05-03 20:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b39ck6o3

对于这样的题，首先就要用一个数对 $(x,y)$ 记录下高桥在的位置信息。这题中，可定义 $(x, y)$ 为在第 $y$ 天位于 $x$ 号城市。

那么什么时候状态 $(x, y)$ 转移到 $(u, v)$ 呢？这时需要满足：

- 第 $y$ 天的下一天是第 $v$ 天；
- $x$ 号城市与 $u$ 号城市有边。特别的，我们默认同一点之间有边（即自环）；
- $S_{x, y} = S_{u, v} = \text o$。

我们用一个有向图记录这些状态能转向哪里。于是这题就变成了**求该有向图中有没有环**。

官解 dfs 找环，不过我直接砸 SCC 就做完了。

时间复杂度 $O(\sum N\cdot W + M)$。

:::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

int T, n, m, w;
vector <int> edge[100010], e[1000010];
string s[100010];

int dfn[1000010], low[1000010], ins[1000010], idx;
int stk[1000010], top = 0;
vector <vector <int>> scc;

inline void dfs(int x) {     // SCC
	dfn[x] = low[x] = ++idx;
	ins[x] = true;
	stk[++top] = x;
	for (auto y : e[x]) {
		if (!dfn[y]) dfs(y);
		if (ins[y]) low[x] = min(low[x], low[y]);
	}
	if (dfn[x] == low[x]) {
		vector <int> c;
		while (true) {
			int u = stk[top--];
			c.push_back(u);
			ins[u] = false;
			if (u == x) break;
		}
		sort(c.begin(), c.end());
		scc.push_back(c);
	}
}

int main() {
	cin >> T;
	for ( ; T-- ; ) {
		cin >> n >> m;
		for (int i = 1 ; i <= n ; i++) edge[i].clear(); 
		for (int u, v ; m-- ; ) {
			cin >> u >> v;
			edge[u].push_back(v);
			edge[v].push_back(u);
		}
		cin >> w;
		for (int i = 1 ; i <= n ; i++) cin >> s[i];
		for (int i = 1 ; i <= n * w ; i++)
			e[i].clear(), dfn[i] = low[i] = ins[i] = 0;
		idx = 0, scc.clear();
		for (int i = 1 ; i <= n ; i++)
			for (int j = 0 ; j < w ; j++) if (s[i][j] == 'o') {
				int t = (j + 1) % w;
				for (auto y : edge[i])
					if (s[y][t] == 'o')
						e[j * n + i].push_back(t * n + y);
				if (s[i][t] == 'o') e[j * n + i].push_back(t * n + i);
			}
		for (int i = 1 ; i <= n ; i++)
			if (s[i][0] == 'o')	dfs(i);
		if (scc.size() == idx || !idx) puts("No");
		else puts("Yes");
	}
	return 0;
}
```
:::

---

### 题解 5：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：mondayrain（UID 1047592）
- 发布时间：2026-05-04 10:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kb51d47b

# AT_abc456_e [ABC456E] Endless Holidays题解

ABC 又出模版题了呢~

看到这个数据范围 $W \leq 10$，显然可以考虑分层图，分成 $W$ 层，状态 $(i , d)$ 表示在第 $i$ 个城市，第 $d$ 天。

将 $(u_i , d)$ 与 $(v_i , d + 1)$ 连边，将 $(v_i , d)$ 与 $(u_i , d + 1)$ 连边，表示移动一次，将 $(i , d)$ 与 $(i , d + 1)$ 连边（这里所有边都是单向边），表示原地不动，然后直接在图上判断有没有环，且环上的每个点都是周末。

具体实现的话，可以把邻接表开成二维数组，里面存储一个结构题。还可以把天数范围改成 $0 \sim W - 1$，这样方便访问字符串，还可以直接将“$i$ 后面一天”表示为 $(i + 1) \bmod W$。

**注意：代码仅供参考，我的判环写得非常诡异，写代码时可以使用拓扑排序判环。**

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 2e5 + 2;
int t, n, m, w;
int u[N], v[N];
string s[N];
struct node {
  int id, day;
};
vector<node> ff[N][12];
int f[N][12], ans, f2[N][12];
void dfs(int x, int d, int p) {
  if (s[x][d] == 'x') return;
  f[x][d] = p;
  f2[x][d] = p;
  for (auto i : ff[x][d]) {
    if (f2[i.id][i.day] == p) {
      if (f[i.id][i.day] == p) {
        ans = 1;
        return;
      }
      continue;
    }
    if (s[i.id][i.day] == 'x') continue;
    if (f[i.id][i.day] == p) {
      ans = 1;
      return;
    }
    dfs(i.id, i.day, p);
    if (ans) return;
  }
  f[x][d] = 0;
}
void solve() {
  cin >> n >> m;
  for (int i = 1; i <= m; i++) {
    cin >> u[i] >> v[i];
  }
  cin >> w;
  for (int i = 1; i <= n; i++) {
    for (int j = 0; j < w; j++) {
      ff[i][j].clear();
      f[i][j] = 0;
      f2[i][j] = 0;  // 清空！！！
    }
  }
  for (int i = 1; i <= n; i++) {
    cin >> s[i];
  }
  for (int i = 1; i <= m; i++) {
    for (int j = 0; j < w; j++) {
      ff[u[i]][j].push_back({v[i], (j + 1) % w});
      ff[v[i]][j].push_back({u[i], (j + 1) % w});
    }
  }
  for (int i = 1; i <= n; i++) {
    for (int j = 0; j < w; j++) {
      ff[i][j].push_back({i, (j + 1) % w});
    }
  }
  ans = 0;
  for (int i = 1; i <= n; i++) {
    if (s[i][0] == 'x' || f[i][0] || f2[i][0]) continue;
    dfs(i, 0, i);  // 天数编号从 0 开始，这里也要变成 0。
    if (ans) {
      cout << "Yes\n";
      return;
    }
  }
  cout << "No\n";
}
signed main() {
  ios::sync_with_stdio(0);
  cin.tie(0);
  cin >> t;
  while (t--) {
    solve();
  }
  return 0;
}
```

---

### 题解 6：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：IcyDragon（UID 1178907）
- 发布时间：2026-05-04 08:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y61xij2q

## 思路

由于一周的天数 $W \le 10$，非常少，于是我们可以吧每个城市拆成每一周中的每一天这 $W$ 个点。

然后，问题就变得简单了，我们只需要在这个新的图上找还即可，若有环，表示可以达成题目要求，输出 `Yes`；否则无法达成题目要求，输出 `No`。

判环的话我是写了 3 个 BFS，先找有多少个节点可达，接着记录度数，最后是拓扑。

## 代码

[记录](https://atcoder.jp/contests/abc456/submissions/75464671)

```cpp
#include<iostream>
#include<vector>
#include<string>
#include<queue>
using namespace std;

struct Edge{
	int u,v;
}e[100100];
vector<int> E[1000100];
int d[1000100];
bool f[1000100],v[1000100];

bool bfs(int n,int w){
	queue<int> q;
	for(int i = 1; i <= n; i++){
		for(int j = 0; j < w; j++){
			v[i+j*n] = 0;
		}
	}
	for(int i = 1; i <= n; i++){
		if(f[i]){
			q.push(i);
			v[i] = 1;
		}
	}
	int u;
	while(!q.empty()){
		u = q.front();
		q.pop();
		for(int _v : E[u]){
			if(f[_v] && !v[_v]){
				q.push(_v);
				v[_v] = 1;
			}
		}
	}
	int c = 0;
	for(int i = 1; i <= n*w; i++){
		c += v[i];
		d[i] = 0;
	}
	if(c == 0){
		return false;
	}
	for(int i = 1; i <= n*w; i++){
		if(!v[i]){
			continue;
		}
		for(int _v : E[i]){
			if(v[_v]){
				d[_v]++;
			}
		}
	}
	while(!q.empty()){
		q.pop();
	}
	for(int i = 1; i <= n*w; i++){
		if(v[i] && d[i]==0){
			q.push(i);
		}
	}
	int _c = 0;
	while(!q.empty()){
		u = q.front();
		_c++;
		q.pop();
		for(int _v : E[u]){
			if(v[_v] && --d[_v]==0){
				q.push(_v);
			}
		}
	}
	return _c < c;
}
void solve(){
	int n,m,w;
	string s;
	cin>>n>>m;
	for(int i = 1; i <= m; i++){
		cin>>e[i].u>>e[i].v;
	}
	cin>>w;
	for(int i = 1; i <= n; i++){
		cin>>s;
		for(int j = 0; j < w; j++){
			f[i+j*n] = s[j] == 'o';
		}
	}
	for(int i = 1; i <= n*w; i++){
		E[i].clear();
	}
	for(int i = 1; i <= m; i++){
		auto [u,v] = e[i];
		for(int j = 0; j < w-1; j++){
			E[u+j*n].push_back(v+(j+1)*n);
			E[v+j*n].push_back(u+(j+1)*n);
		}
		E[u+(w-1)*n].push_back(v);
		E[v+(w-1)*n].push_back(u);
	}
	for(int i = 1; i <= n; i++){
		for(int j = 0; j < w-1; j++){
			E[i+j*n].push_back(i+(j+1)*n);
		}
		E[i+(w-1)*n].push_back(i);
	}
	cout<<(bfs(n,w) ? "Yes" : "No")<<'\n';
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int T;
	for(cin>>T; T--; solve());
	return 0;
}
```

---

### 题解 7：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：GZXUEXUE（UID 1047598）
- 发布时间：2026-05-03 13:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4sgerkt5

### 写在前面

这篇题解的思路与实现略微复杂，不过相对好想。

### 简要题意

有 $N$ 个城市和 $M$ 条道路，一周共 $W$ 天（第 $W$ 天之后是第 $1$ 天），并给定每个城市每周的放假安排。\
选定一个城市作为第 $1$ 天的中午所在地。此后每晚可以留在原城市**或移动至相邻城市**。\
问是否存在一种方案，使得每天中午所在的城市均处于假期状态。

### 提示

建议先阅读提示，独立思考，再查看题解。

:::info[提示 1]
$N$ 的范围很大，但 $W$ 的范围很小，$N\times W$ 不超 $10^6$。\
所以不妨考虑把……都看作一个点。
:::

:::info[提示 2]
怎么建边呢？
:::

:::info[提示 3]
建完边之后，可以一直放假就相当于……
:::

:::info[提示 4]
还记得怎么判断图中是否有环吗？
:::

### 题解

观察到 $N$ 的范围很大，但 $W$ 的范围很小，$N\times W$ 不超 $10^6$。\
于是不妨考虑新建一张图，把二维的建边（点和日期）压缩到一维上。

我们把每个城市每一天都映射到一个点上，然后转化题目中的条件。\
题目中要求，每晚可以留在原城市或移动至相邻城市，所以对这两种情况分别建边即可。

于是我们得到了一张新的图。那么如何判断是否可以一直放假呢？\
回想一下新图中点和边的定义，容易想到只要图中存在一个从某城市第 $1$ 天开始的环，就可以一直放假。这可以使用拓扑排序来解。

然后做完了。时间复杂度和空间复杂度都是 $O(N \times W)$，在 $\sum N \le 10^5$ 和 $W \le 10$ 的数据范围内可以通过。

:::success[代码]{open}
```cpp line-numbers
# include <iostream>
# include <bitset>
# include <vector>
# include <queue>
# define WATCHING_PMT_2026
using namespace std;
const int N = 1e5 + 5,W = 15;
int n,m,w,go[N * W];
bitset<W> hol[N]; bitset<N * W> vis;
vector<int> _[N],adj[N][W],rev[N * W];
inline int awa(int x,int y){ // 把每个城市每天都映射到一个点
    return (x - 1) * w + y;
}void solve(){
    // 输入 + 多测清空
    cin >> n >> m;
    vis.set();
    for (int i = 1;i <= n;i++) _[i].clear(),hol[i].reset();
    for (int i = 1,u,v;i <= m;i++){
        cin >> u >> v;
        _[u].push_back(v),_[v].push_back(u);
    }cin >> w;
    for (int i = 1;i <= n;i++) for (int j = 1;j <= w;j++) adj[i][j].clear(),rev[awa(i,j)].clear(),go[awa(i,j)] = 0;
    for (int i = 1;i <= n;i++){
        for (int j = 1;j <= w;j++){
            char c; cin >> c;
            if (c == 'o') hol[i][j] = 1;
        }
    }
    // 把每个城市每天都看作一个点，并建边
    for (int i = 1;i <= n;i++){
        for (int u : _[i]){ // 离开，去其他城市
            for (int w_ = 1;w_ < w;w_++){
                if (hol[i][w_] && hol[u][w_ + 1]) adj[i][w_].push_back(u);
            }if (hol[i][w] && hol[u][1]) adj[i][w].push_back(u);
        }for (int w_ = 1;w_ < w;w_++){ // 待在本城市
            if (hol[i][w_] && hol[i][w_ + 1]) adj[i][w_].push_back(i);
        }if (hol[i][w] && hol[i][1]) adj[i][w].push_back(i);
    }
    // 反向建图
    // 实际上可以省去反向建图这一步，不过赛时懒得改了
    for (int i = 1;i <= n;i++){
        for (int w_ = 1;w_ <= w;w_++){
            int u = awa(i,w_),nxt = (w_ % w) + 1;
            for (int v : adj[i][w_]){
                rev[awa(v,nxt)].push_back(u);
                go[u]++;
            }
        }
    }
    // 拓扑排序判环
    queue<int> q;
    for (int i = 1;i <= n * w;i++){
        if (!go[i]) vis[i] = 0,q.push(i);
    }while (!q.empty()){
        int u = q.front(); q.pop();
        for (int v : rev[u]){
            if (!vis[v]) continue;
            --go[v];
            if (go[v] == 0){
                vis[v] = 0;
                q.push(v);
            }
        }
    }bool falg = 0;
    for (int i = 1;i <= n;i++){
        // 注意这个城市一定要在第 1 天放假才行
        if (hol[i][1] && vis[awa(i,1)]){
            falg = 1;
            break;
        }
    }if (falg) cout << "Yes\n";
    else cout << "No\n";
}signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    int ___; cin >> ___;
    while (___--) solve();
    return 0;
}

```
:::

---

### 题解 8：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-05-04 07:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/33rsnpvn

降智降到不会 dfs 判环，只会用 SCC。

按时间建分层图，并保留所有有假期的点。那么题目相当于找一个从第一层出发可达的环。

从第一层每个点出发跑 SCC，由于不可能有自环，如果碰到一个 SCC 大小 $\ge 2$ 那么就可以了。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e+6 + 5;
int T, n, m, w, tim, stot, idx;
bool ans;
vector<int> v[maxn], g[maxn];
int s[100006][11], dfn[maxn], low[maxn], stk[maxn], in[maxn];
void dfs(int p) {
    dfn[p] = low[p] = ++tim;
    stk[++stot] = p;
    in[p] = 1;
    for (int i : v[p]) {
        if (!dfn[i]) {
            dfs(i);
            low[p] = min(low[p], low[i]);
        }
        else if (in[i]) low[p] = min(low[p], dfn[i]);
    }
    if (low[p] == dfn[p]) {
        idx++;
        int u = 0, sz = 0;
        do {
            u = stk[stot--];
            in[u] = 0;
            sz++;
        } while (u != p);
        if (sz > 1) ans = 1;
    }
}
void GOGOGO() {
    cin >> n >> m;
    tim = stot = idx = 0;
    for (int i = 1; i <= n; i++) g[i].clear();
    for (int i = 1; i <= m; i++) {
        int x, y;
        cin >> x >> y;
        g[x].push_back(y);
        g[y].push_back(x);
    }
    cin >> w;
    for (int i = 1; i <= n; i++) {
        for (int j = 0; j < w; j++) {
            char c;
            cin >> c;
            s[i][j] = c == 'o';
        }
    }
    for (int i = 1; i <= n; i++) {
        for (int j = 0; j < w; j++) {
            if (s[i][j] == 1 && s[i][(j + 1) % w] == 1) v[i * w + j].push_back(i * w + (j + 1) % w);
            for (int k : g[i]) {
                if (s[i][j] == 1 && s[k][(j + 1) % w] == 1) v[i * w + j].push_back(k * w + (j + 1) % w);
            }
        }
    }
    ans = 0;
    for (int i = 1; i <= n; i++) if (s[i][0] == 1 && !dfn[i * w]) dfs(i * w);
    cout << (ans ? "Yes" : "No") << '\n';
    for (int i = 1; i <= (n + 1) * w; i++) {
        v[i].clear();
        dfn[i] = low[i] = in[i] = 0;
    }
    
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> T;
    while (T--) GOGOGO();
    return 0;
}
```

:::

---

### 题解 9：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-05-04 10:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5kjm7ote

分层图 + tarjan。

注意到一周最多 10 天，我们可以建一个 $w$ 层的分层图，表示每个城市在每一天的状态，然后建边，把不可走的点删去（即假如说一个城市在某一天是工作日，就将代表其的点删掉）。然后用塔尖判环，有环的话说明可以，否则不行。做完了。

注意建边方向是第 $i$ 天的点向第 $i + 1$ 天的点建边，并且第 $w$ 天的点应向第一天的点建边。为了省事可以弄一个大源点向所有第一天的点建个边，然后跑 tarjan 看有没有强连通分量的大小大于 1 就做完了。

---

### 题解 10：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：cbcyh（UID 1597658）
- 发布时间：2026-05-04 10:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zhioa4xz

对每一个城市都建 $W$ 个点，建边分两种，一种是自己连自己，另一种是连向其他点。这样建出来的图最多 $N \times W$ 个点，$(M+1) \times W$ 条边。  
问题就变成了从周一的那些点里面选一个点出发，判是否有环。  
直接无脑 tarjan。  
时间复杂度 $\mathcal{O}(N \times W + M \times W)$。  
[代码](https://atcoder.jp/contests/abc456/submissions/75498285)。

---

### 题解 11：ABC456E

- 作者：Fail_Void_Vanish（UID 1296826）
- 发布时间：2026-05-04 08:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/von8yvbg

简单题，但是由于不会 topo 判有向图的环浪费了好几分钟。。。


注意到 $W$ 很小，提示我们建类似分层图有关的图。

将点 $u$ 拆成点 $(u ,d)$，表示当前为星期 $d$，在节点 $u$ 这么一个状态。

考虑连边，分两种情况，当然都要满足当天和下一天都是假日：

- 星期 $d \bmod W + 1$ 留在城市 $u$，连边 $(u ,d) \rightarrow (u ,d\bmod W + 1)$。
- 星期 $d\bmod W + 1$ 留在城市 $v$，要求 $(u ,v) \in E$，连边 $(u ,d) \rightarrow (v ,d \bmod W + 1)$。

考虑如何存在解，第一想法是只要存在一个环，我们可以在环上行走，此时就有解了。

考虑环上行走是否正确，由于我们都是连向下一天，因此若存在一个环，必然有从星期 $1 \sim W \sim 1 \sim W\dots $ 的方案。

考虑如何判有向图是否存在环，topo 排序板子（~~我不会~~），把入度为 $0$ 的点放入队列然后 topo，如果有点没有入队那么必然存在环，正确性显然。

时间复杂度 $\mathcal O(\sum nW + m)$。

:::success[代码]

删除所有调试信息。

```cpp
inline int get(int d ,int i){return (d - 1) * n + i;}

namespace lolcrying{

	signed main(){

        n = read() ,m = read();

        up(i ,1 ,n) edge[i].clear();
        f = 0 ;
        up(i ,1 ,m) {
            int u = read() ,v = read();
            edge[u].push_back(v) ; edge[v].push_back(u);
        }

        w = read();

        up(i ,1 ,n) up(j ,1 ,w) cin >> s[i][j];

        up(i ,1 ,n) up(day ,1 ,w) g[get(day ,i)].clear() ,in[get(day ,i)] = vis[day][i] = 0;
        
        up(day ,1 ,w){
            up(u ,1 ,n){
                if(s[u][day] == 'x') continue;
                for(int v : edge[u]){
                    
                    if(s[v][day % w + 1] == 'x') continue;
                    
                    g[get(day ,u)].push_back(mp(day % w + 1 ,v)) ,++ in[get(day % w + 1 ,v)];
                    
                }
            }
            up(u ,1 ,n) {
                if(s[u][day] == 'x') continue;
                if(s[u][day % w + 1] == 'o') g[get(day ,u)].push_back(mp(day % w + 1 ,u)) ,++ in[get(day % w + 1 ,u)];
            }
        }

        int idx = 0 ,_all = 0 ,tot = 0 ;
        up(i ,1 ,n) up(day ,1 ,w)
            if(s[i][day] == 'o' && !in[get(day ,i)]){
                q.push(mp(day ,i));
            }
        up(i ,1 ,n) up(day ,1 ,w) if(s[i][day] == 'o') ++ _all;

        while(!q.empty()) {
            int d = q.front().fir ,u = q.front().sec;
            q.pop();
            ++ tot ;
            for(auto i : g[get(d ,u)]){
                int dd = i.fir ,v = i.sec;
                -- in[get(dd ,v)];
                if(!in[get(dd ,v)]){
                    q.push(mp(dd ,v));
                }
            }
        }
        
        puts(tot == _all ? "No" : "Yes");
        
        return 0 ; 
	}
}
```
:::

---

### 题解 12：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：kgai（UID 1843790）
- 发布时间：2026-05-03 13:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7wh69yql

# [AT_abc456_e](https://luogu.com.cn/problem/AT_abc456_e) 题解

阅读此题解前，请先学习[判断有向图上是否存在环的方法](https://www.luogu.com.cn/paste/lqm51pok)。

这天晚上，小 A 又开始打 ABC 了。花 20 分钟快速 AC 前四题后，他点开了第五题。

> AtCoder 国有 $N$ 个城市，编号为 $1$ 到 $N$。有 $M$ 条双向道路，第 $i$ 条道路连接 $U_i$ 和 $V_i$。

小 A 的心情放松许多——就是一道图论题！

> 在 AtCoder 国，一周有 $W$ 天，分别是第 $1$ 天到第 $W$ 天。第 $i(1\le i<w)$ 天过后是第 $i+1$ 天。特别地，第 $W$ 天后是第 $1$ 天。

“嗯，我或许可以将这几天的编号改为 $0$ 到 $W-1$，这样取模更方便：第 $i$ 天过后就是第 $(i+1)\bmod W$ 天。”小 A 想。

> 每个城市都有自己的假日安排。假日安排是一个长度为 $W$ 的字符串。若第 $i$ 个字符为 `o`，则说明该城市第 $i$ 天是节假日。若为 `x`，则是工作日。
>
> Takahashi 可以在第一天中午到达任意一个城市。此后每天晚上，他都可以选择经过一条道路移动到另一个城市或是待在当前城市不动。
>
> 给定 AtCoder 王国的地图和每个城市的假日安排，问 Takahashi 能否通过适当的移动，使得每天他所在的城市当天都是休息日？

“咦，这道题除了有 $n$ 个点，每个点还有 $W$ 天呢！该如何处理这种分天数的情况呢？”小 A 皱眉。

“有了！我们可以用**分层图的思想**，将**节点 $i$ 在第 $j$ 天的状态记为状态 $i,j$**。如果 $u$ 和 $v$ 之间有一条边，而且 $u$ 的第 $x$ 天和 $v$ 的第 $(x+1)\bmod W$ 天都是节假日，就从状态 $u,x$ 向状态 $v,(x+1)\bmod W$ 连一条边。这样，把**状态看作点，再按照刚刚的方式连边**，就得到了一个新的图了！”小 A 很高兴。

“接下来，就要**将问题进行转化**了。”小 A 想，“Takahashi 需要无穷无尽的假期，可 AtCoder 国的城市是有限的，那也就意味着他必须要**循环地移动**。具体而言，如果他能从一个状态，经过数步移动后再次回到完全一样的状态，那也就意味着他能拥有无限的假期。”

“**这不就是判断有向环吗？**”小 A 醍醐灌顶。

他写了代码，却发现 WA 了。“哦！Takahashi 每天晚上也可以不移动！所以，初始时还要将第 $i$ 个城市向它自己连一条边！”

于是，小 A 仰天大笑 AC 去！

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+10, W=11;
typedef pair<int, int> pii;
queue<pii>q;//城市，天数
vector<pii>e[N][W];//城市，天数
int indeg[N][W]; 

int t, n, m, w;
string holi[N];
vector<pii>ed;//存边：u, v
void solve(){
	//初始化
	for(int i=0; i<=n; i++)
		for(int j=0; j<w; j++)
			e[i][j].clear(), indeg[i][j] = 0;
	ed.clear();
	//输入
	cin >>n >>m;
	for(int i=1; i<=m; i++){
		pii p;
		cin >>p.first >>p.second;
		ed.push_back(p);
		ed.push_back({p.second, p.first});
	}
	for(int i=1; i<=n; i++)
		ed.push_back({i, i});
	cin >>w;
	for(int i=1; i<=n; i++)
		cin >>holi[i];
		
	//处理
	for(pii p : ed){
		int u = p.first, v = p.second;
		for(int d=0; d<w; d++){
			if(holi[u][d] == 'o' && holi[v][(d+1)%w] == 'o'){
				e[u][d].push_back({v, (d+1)%w});
				indeg[v][(d+1)%w] ++;
			}
		}
	}
	
	//Top Sort
	for(int i=1; i<=n; i++)
		for(int j=0; j<w; j++)
			e[0][0].push_back({i, j}), indeg[i][j] ++;//超级源点
	int topped = 0;
	q.push({0, 0});
	while(!q.empty()){
		pii p = q.front();
		q.pop();
		int u = p.first, d = p.second;
		for(pii nxt : e[u][d]){
			int v = nxt.first, nd = nxt.second;
			indeg[v][nd] --;
			if(indeg[v][nd] == 0) q.push(nxt), topped ++;
		}
	}
	if(topped < n*w) puts("Yes");
	else puts("No");
} 
signed main()
{
	int t;
	cin >>t;
	while(t--) solve();
	return 0;
}
```

---

### 题解 13：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-05-04 09:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sbx2fsb8

这道题是一个无向图上的多源 BFS 问题，我们从所有初始标记为 $x$ 的不安全位置出发，按照题目规则反向推导并标记所有必然不安全的点和状态，最后只需检查所有节点的第 1 个状态是否存在未被标记的安全位置，存在则输出 `Yes`，不存在则输出 `No`。

---

### 题解 14：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：hui_ren（UID 1566493）
- 发布时间：2026-05-03 20:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wb379ray

## AT_abc456_e [ABC456E] Endless Holidays 题解

[AtCoder 原题传送门](https://atcoder.jp/contests/abc456/tasks/abc456_e)

### 题目翻译

有一个王国，可以看成一张图，这个图有 $N$ 个点（城市），$M$ 条无向边（道路），第 $i$ 条边连接着 $U_i$ 和 $V_i$ 点。这个王国一周有 $W$ 天。对于第 $i$ 个城市，有一个长度为 $W$ 的字符串 $s_i$，当 $s_i$ 的第 $j$ 个字符是 `o` 时，这个城市每周的第 $j$ 天是休息日，否则如果这个字符是 `x` ，这个城市每周的第 $j$ 天是节假日。高桥第一天可以**任选**一个点，每天早上可以沿**一条道路**到另一个城市，也可以停留不动。

问：能否有一种方案，使得高桥在**每一天**永远都可以待在一个处于休息日的城市。

### 题目思路

一道经典的图论题。

首先，这道题的难点在于：高桥要每一天永远待在一个处于休息日的城市。由于点不可能是无限的，所以，要么有一个城市全是 `o`，要么**有环**。

但是，这道题如果直接找环，还需要检查一遍这个环是否能成立，很难在时限内做到。那么有没有更简单的方法？

这个题很容易就想到了**建分层图**，让第一天在第一层，第二天在第二层，直到第 $W$ 天在第 $W$ 层。第 $i$ 层的第 $j$ 个点赋一个权值 `o` 或者 `x`，表示第 $j$ 个城市的每周第 $i$ 天是否是节假日。如果在原图中，第 $j$ 个城市与第 $k$ 个城市有路，则第一层的第 $j$ 个点和第二层的第 $k$ 个点连边，第二层的第 $j$ 个点和第三层的第 $k$ 个点连边……第 $W$ 层的第 $j$ 个点和第一层的第 $k$ 个点连边。注意：此时的连边，就是**有向边**了，因为时间不能倒着来。

那么，如何验证答案呢？判断这张图是否有一个环，且这个环里面的所有点都是 `o`，如果有，那么这个题的答案就是 `Yes`，否则就是 `No`。由于环的每个店都需要是 `o`，那么对于权值是 `x` 的点，直接不建这个点和它对应的边就可以了。那么这个题就被转化为了找环问题。我们就可以用 DFS、拓扑排序等算法找环。这样就做完了。

最后：**注意多测**！！

### C++代码
```cpp
#include<iostream>
#include<vector>
#include<utility>
using namespace std;
int q;
int n,m,a,b,w;
vector<vector<int>> tu; //原图信息
vector<string> s;
string week;
vector<vector<vector<pair<int,int>>>> v; //建图信息
vector<vector<int>> went; // 0：未访问，1：在栈中，2：已处理
bool flag;
bool dfs(int ceng,int bian)
{
    if(went[ceng][bian]==1) return true;
    else if(went[ceng][bian]==2) return false;
    went[ceng][bian]=1;
    for(auto i:v[ceng][bian])
    {
        if(dfs(i.first,i.second)) return true;
    }
    went[ceng][bian]=2;
    return false;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin>>q; //记得是个多测
    while(q--)
    {
        cin>>n>>m;
        tu.resize(n+1);
        for(int i=0;i<m;i++)
        {
            cin>>a>>b;
            tu[a].push_back(b);
            tu[b].push_back(a);
        }
        cin>>w;
        s.push_back("");
        for(int i=0;i<n;i++)
        {
            cin>>week;
            s.push_back(week);
        }
        v.resize(w,vector<vector<pair<int,int>>>(n+1));
        for(int i=1;i<=n;i++) //开始建图了！
        {
            for(int k=0;k<w;k++)
            {
                if(s[i][k]!='o') continue; //如果这个城市的这一天不是节假日，直接不用建它的信息
                for(auto j:tu[i]) //遍历这个点连着的所有边
                {
                    if(k!=w-1) //这说明第二天还是这一周
                    {
                        if(s[j][k+1]=='o') v[k][i].push_back(make_pair(k+1,j));
                        //刚刚的这一行代码表示：如果这两个城市对应的两天都是节假日，则连一个有向边
                    }
                    else //这说明第二天就是新的一周了
                    {
                        if(s[j][0]=='o') v[k][i].push_back(make_pair(0,j));
                        //同上，但是要注意，一周的最后一天连的是第一天
                    }
                }
                if(k!=w-1)
                {
                    if(s[i][k+1]=='o') v[k][i].push_back(make_pair(k+1,i));
                    //注意：可以留在原地！
                }
                else
                {
                    if(s[i][0]=='o') v[k][i].push_back(make_pair(0,i));
                    //同上，还是一周的最后一天连的是第一天的缘故
                }
            }
        }
        went.resize(w,vector<int>(n+1,0));
        flag=false;
        for(int i=1;i<=n;i++) //每个城市都有可能作为起点
        {
            if(s[i][0]=='o' && !went[0][i])
            {
                flag|=dfs(0,i); //判断是否有环
            }
        }
        cout<<(flag ? "Yes\n":"No\n");
        went.clear();
        v.clear();
        tu.clear();
        s.clear();
    }
    return 0;
}
```

---

### 题解 15：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：zhangqixuan0819（UID 1250982）
- 发布时间：2026-05-04 09:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3bn928xl

## 题意
Atcoder 国有 $N$ 个城市，每个星期有 $W$ 天，城市之间有一些路（无向），每天晚上你可以呆在原城市，或走到一个相邻的城市。

告诉你每个城市哪些天是假期。

初始是星期 $1$，问你能否通过上述运动方式获得无穷无尽的假期？

## 思路
显然是一道图论题。\
注意到一个星期有 $W$ 天，每天过完**必须去下一天**。\
那么呆在原城市就是从 $(i,j)$ 到 $(i,(j+1)\bmod W+1)$，移动就是从 $(i,j)$ 到 $(son_i,(j+1)\bmod W+1)$。\
此时已经非常明显，要把一个城市拆成 $W$ 个点。\
至于边就是把这些点中每个点与相邻城市的下一天的点连起来。\
注意：
1. 每个城市也要与自己连边，否则你就没法呆在原城市了！
2. 不是假期的点要视为不可达！
3. 分层图要连有向边，否则时光就能倒流了！

下面是“无穷无尽的假期”的达成条件。\
每一天的下一天都是假期，而图是有限的。\
故假期点必须成一个环，这样你可以在环里无限移动下去。\
并且你是在一个城市的星期一开始移动的。这就说明如果一个环从星期一的任何城市都不可达，那么也是无意义的。

至此，算法已经明了：
1. 建分层图，连边。
2. 判是否存在**从某个城市的星期一可达的环**。

判环我用的是反复删掉入度为 $0$ 的点，直到不能删为止。\
然后判断剩下的点中有没有可达的点。\
如果有就是 ```Yes```，否则就是 ```No```。

时间复杂度 $O(nw)$。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 1e5 + 3, W = 11;
#define pii pair<int,int>
vector<pii> bc[N][W];
int n,m,w;
int U[N], V[N];
string s[N];
bool isok(int city, int day) {
	if(s[city][day] == 'o') return 1;
	return 0;
}

bool ishuan = 0;

bool vis[N][W];
int indeg[N][W];
void ae(int u, int v) {
	// merge city u to city v (directed)
	for(int i = 1; i <= w; i++) {
		// city u is at day i
		if(!isok(u,i)) continue;
		int nexday = i + 1;
		if(i == w) nexday = 1;
		// city v is at day nexday
		if(isok(v, nexday))
			bc[u][i].push_back({v,nexday}),
		    indeg[v][nexday] ++;
	}

}

bool canreach[N][W];

void reachdfs(int city, int day) {
	if(canreach[city][day]) return;
	canreach[city][day] = 1;
	for(pii p : bc[city][day]) {
		reachdfs(p.first, p.second);
	}
}

void solve() {
	cin >> n >> m;
	for(int i = 1; i <= n; i++) {
		for(int j = 0; j <= 10; j++) {
			bc[i][j].clear();
			vis[i][j]=0;
			indeg[i][j] = 0;
			canreach[i][j] = 0;
		}
	}
	for(int i = 1; i <= m; i++) {
		cin >> U[i] >> V[i];
	}
	cin >> w;
	for(int i = 1; i <= n; i ++)  {
		cin >> s[i];
		s[i] = ' ' + s[i];
	}
	for(int i = 1; i <= n; i++) {
		ae(i,i);
	}


	for(int i = 1; i <= m; i++) {
		ae(U[i], V[i]);
		ae(V[i], U[i]);
	}

	for(int i = 1; i <= n; i++) {
		if(!canreach[i][1]) {
			reachdfs(i,1);
		}
	}

	// find the circle
	queue<pii> nod;
	for(int i = 1; i <= n; ++i) {
		for(int j = 1; j <= w; j++) {
			if(isok(i,j) && !indeg[i][j]) {
				nod.push({i,j});
			}
		}
	}
	pii nownode;
	while(!nod.empty()) {
		nownode=nod.front();
		nod.pop();
		for(pii p:bc[nownode.first][nownode.second]){
			indeg[p.first][p.second]--;
			if(indeg[p.first][p.second] == 0 ) {
				nod.push(p);
			}
		}
	}

	//ans is here !
	for(int i = 1; i <= n; i++) {
        for(int j = 1; j <= w; j++){
            if(isok(i,j) && indeg[i][j]) {
                if(canreach[i][j]) {
                    cout <<"Yes\n";return;
                }
            }
        }

	}
	cout << "No\n";

}
signed main() {
	int t;
	cin >> t;
	while(t--) solve();

	return 0;
}

```

---

### 题解 16：题解：AT_abc456_e [ABC456E] Endless Holidays

- 作者：YHW12345（UID 1494377）
- 发布时间：2026-05-04 09:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9487c7zo

## 思路
因为 $W\le 10$，所以可以用 DFS 直接找环。  
定义状态 $(u,d)$ 表示从第 $u$ 个城市出发，当前是第 $d$ 天中午，则第 $(d+1)\bmod W$ 天要走到的城市的字符必须是 `o`。由此可以得出转移：  

1. 留在城市 $u$：$(u,(d+1)\bmod W)$，条件为 $S_{u,(d+1)\bmod W}$ 为字符 `o`；
2. 来到城市 $v$：$(v,(d+1)\bmod W)$，条件为 $S_{v,(d+1)\bmod W}$ 为字符 `o`。

用 `vis` 数组记录状态是否在当前 DFS 路径中被访问过，`flag` 数组记录是否已经确定该状态能走到环。如果当前状态下 `flag` 或 `vis` 数组被标记过，说明可以找到环，直接返回。否则判断能否转移并更新。  
[submission](https://atcoder.jp/contests/abc456/submissions/75459464)
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=1e5+5;
int T,n,m,w;
string a[maxn];
vector<int>edge[maxn];
vector<bool>vis[maxn],flag[maxn];
bool dfs(int u,int d){
	if(flag[u][d])return true;
	if(vis[u][d])return false;
	vis[u][d]=flag[u][d]=true;
	int nd=(d+1)%w;
	if(a[u][nd]=='o')if(dfs(u,nd))return true;
	for(int v:edge[u])if(a[v][nd]=='o')if(dfs(v,nd))return true;
	flag[u][d]=false;
	return false;
}
void solve(){
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		edge[i].clear();
		vis[i].clear();
		flag[i].clear();
	}
	for(int i=1,u,v;i<=m;i++){
		cin>>u>>v;
		edge[u].push_back(v);
		edge[v].push_back(u);
	}
	cin>>w;
    for(int i=1;i<=n;i++){
		vis[i].assign(w,false);
        flag[i].assign(w,false);
    }
	for(int i=1;i<=n;i++)cin>>a[i];
	bool f=false;
	for(int i=1;i<=n;i++){
		bool fl=true;
		for(int j=0;j<w;j++){
			if(a[i][j]!='o'){
				fl=false;
				break;
			}
		}
		if(fl){
			f=true;
			break;
		}
	}
	if(f){
		cout<<"Yes\n";
		return;
	}
	f=false;
	for(int i=1;i<=n;i++){
		if(a[i][0]=='o'){
			if(dfs(i,0)){
				f=true;
				break;
			}
		}
	}
	cout<<(f?"Yes\n":"No\n");
}
signed main(){
	cin>>T;
	while(T--)solve();
}
```

---

### 题解 17：ABC456E

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-05-03 14:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bm80jevq

建一个图，结点 $(u,d)$ 表示当前到达城市 $u$，且是星期 $d$。特别地，只有 $S_{u,d}=\texttt{o}$ 的结点 $(u,d)$ 存在。

若 $(u,v)$ 之间有道路，则对于所有 $1 \le d \le n$ 连边 $(u,d) \to (v,d \bmod n +1)$。特别地，认为 $(u,u)$ 之间有道路（自环）。

答案为 `Yes` 等价于存在可以通过某个结点 $(u,1)$ 到达的环。使用 DFS 判环即可。

代码中使用了超级源点。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=100010,V=15;
int t,n,m,w,f[N][V],flag; char g[N][V]; vector<int> E[N];
void dfs(int u,int d){
	f[u][d]=1;
	if(flag) return;
	for(int v:E[u]) if(g[v][d%w+1]=='o'){
		if(f[v][d%w+1]==1){flag=1;break;}
		else if(f[v][d%w+1]==0) dfs(v,d%w+1);
	}
	f[u][d]=2;
}
int main(){
	cin>>t; while(t--){
		cin>>n>>m;
		for(int i=1;i<=n;i++) E[i].clear(),E[i].push_back(i); E[0].clear();
		for(int i=1,u,v;i<=m;i++) cin>>u>>v,E[u].push_back(v),E[v].push_back(u);
		cin>>w; for(int i=1;i<=n;i++) for(int j=1;j<=w;j++) cin>>g[i][j],f[i][j]=0;
		for(int i=1;i<=n;i++) if(g[i][1]=='o') E[0].push_back(i);
		flag=0; f[0][0]=1,dfs(0,0);
		cout<<(flag?"Yes":"No")<<endl;
	} return 0;
}
```

---

### 题解 18：Endless Holidays题解

- 作者：AKCoder（UID 1753377）
- 发布时间：2026-05-03 15:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ri2k0q80

# 题意简述

城市 $i$ 的节假日信息是一个字符串：如果信息的第 $j$ 个字符是  `o`，则 $j$ 是节假日；如果是 `x`，则 $j$ 是工作日。

判断他是否有可能继续移动，使他每天中午所在的城市是假日。

# 暴力做法

显然可以像 SPFA 一样重复松弛，如果出现了环，就是可以的，否则不行。

时间复杂度：$O(nmw)$。

空间复杂度：$O(nw)$。

# 正解

我们设二元组 $(d,u)$ 表示在第 $d$ 天，第 $u$ 个点。

如果我们有一个 $(d,u)$，可以转移到哪去呢？

设点 $u$ 的邻接点为 $v$。

则可以转移到 $(d+1,v)$。

显然，点 $(d,v)$ 也可以转移到 $(d+1,u)$。

因为可以不用离开，所以可以有自环。

也就是 $(d,u)$ 转移到 $(d+1,u)$。

别急着抄啊！

转移显然一定要合法啊！

不合法怎么行呢？

然后再判一下环。

可以用拓扑排序或者搜索（~~Tarjan~~）。

代码：

```cpp
void topusort() {
	int front = 1, rear = 0;
	for (int i = 1; i <= n * w; i++) {
		if (!d[i]) {
			q[++rear] = i;
		}
	}
	while (front <= rear) {
		int u = q[front++];
		for (auto v : adj[u]) {
			if (--d[v] == 0) {
				q[++rear] = v;
			}
		}
	}
	if (rear != n * w) puts("Yes");
	else puts("No");
}

void solve() {
	scanf("%d%d", &n, &m);
	vector<PII> path;
	rep (i, 1, m) {
		int u, v;
		scanf("%d%d", &u, &v);
		path.push_back({u, v});
	}
	scanf("%d", &w);
	rep (i, 1, n) {
		scanf("%s", str + 1);
		rep (j, 1, w) {
			if (str[j] == 'o') isgo[i][j] = true;
			else isgo[i][j] = false;
		}	
	}
	auto f = [&](int day, int u) -> int {
		return (day - 1) * n + u;
	}; 
	for (auto [u, v] : path) {
	    rep (j, 1, w) {
	        int nxt = j % w + 1;
	        if (isgo[u][j] && isgo[v][nxt]) {
	            adj[f(j, u)].push_back(f(nxt, v));
	            ++d[f(nxt, v)];
	        }
	        if (isgo[v][j] && isgo[u][nxt]) {
	            adj[f(j, v)].push_back(f(nxt, u));
	            ++d[f(nxt, u)];
	        }
	    }
	}
	rep (u, 1, n) {
	    rep (j, 1, w) {
	        int nxt = j % w + 1;
	        if (isgo[u][j] && isgo[u][nxt]) {
	            adj[f(j, u)].push_back(f(nxt, u));
	            ++d[f(nxt, u)];
	        }
	    }
	}	
	topusort();
	rep (i, 1, f(w, n)) adj[i].clear; 
	rep (i, 1, f(w, n)) d[i] = 0; 
}
```

---

### 题解 19：简单题

- 作者：jung_le666（UID 1159387）
- 发布时间：2026-05-03 07:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gpkve88x

[传送门](https://atcoder.jp/contests/abc456/tasks/abc456_e)  
## 思路
由于 $W$ 非常小，我们可以建出有 $W$ 层的分层图，这样边数点数也是对的。  
然后我们在这张图上找环就行了。可以拓扑排序。时间复杂度 $O((N+M)W)$。
## code
```cpp line-numbers
#include<bits/stdc++.h>
#define ll int
using namespace std;
struct e{
    ll vv,nxt;
}edges[4400005];
ll head[2400005],cnt;
void add(ll uuu,ll vvv){
    edges[++cnt]={vvv,head[uuu]};
    head[uuu]=cnt;
}
ll t,n,m,u[2400005],v[2400005],w,ans,rd[2400005],t1;
char timeta[2400005][15];
// queue<ll> q;
ll q[2400005],fro,tai;
int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    for(cin>>t;t;t--){
        cin>>n>>m;cnt=0;
        for(int i=1;i<=m;i++){
            cin>>u[i]>>v[i];
        }
        cin>>w;
        for(int i=1;i<=n;i++){
            for(int j=0;j<w;j++){
                cin>>timeta[i][j];
                if(timeta[i][j]=='o')timeta[i][j]=1;
                else timeta[i][j]=0;
            }
        }
        for(int i=1;i<=m;i++){
            for(int j=0;j<w;j++){
                if(timeta[u[i]][j] && timeta[v[i]][(j+1)%w]){
                    add(u[i]*w-w+j+1,v[i]*w-w+(j+1)%w+1);
                    rd[v[i]*w-w+(j+1)%w+1]++;
                }
                if(timeta[v[i]][j] && timeta[u[i]][(j+1)%w]){
                    add(v[i]*w-w+j+1,u[i]*w-w+(j+1)%w+1);
                    rd[u[i]*w-w+(j+1)%w+1]++;
                }
            }
        }
        for(int i=1;i<=n;i++){
            for(int j=0;j<w;j++){
                if(timeta[i][j] && timeta[i][(j+1)%w]){
                    add(i*w-w+j+1,i*w-w+(j+1)%w+1);
                    rd[i*w-w+(j+1)%w+1]++;
                }
            }
        }
        ans=1;
        fro=1;tai=0;
        for(int i=1;i<=n*w;i++){
            if(!rd[i]){
                q[++tai]=i;
            }
        }
        while(tai>=fro){
            t1=q[fro];fro++;
            for(int e=head[t1];e;e=edges[e].nxt){
                rd[edges[e].vv]--;
                if(rd[edges[e].vv]==0)q[++tai]=edges[e].vv;
            }
        }
        for(int i=1;i<=n*w;i++){
            if(rd[i]){
                ans=0;
                rd[i]=0;
            }
        }
        cout<<(ans?"No\n":"Yes\n");
        for(int i=1;i<=n*w;i++){
            head[i]=0;
        }
    }
    return 0;
}
```
## 注意
链式前向星时，边数有 $3MW$ 条。因为这玩意吃了 $10$ 发罚时。

---

