# AT_abc432_d [ABC432D] Suddenly, A Tempest

- 难度：提高+/省选−（difficulty=4）
- 标签：模拟, 并查集, 广度优先搜索 BFS, 深度优先搜索 DFS
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc432_d

## 题目描述

有一个无限大的二维网格。如果一个格子的坐标 $(x, y)$ 满足 $0 \leq x \leq X-1$ 且 $0 \leq y \leq Y-1$，那么该格子为黑色，否则为白色。

有 $N$ 场“大风暴”依次发生在该网格上。第 $i$ 场大风暴会依据字符 $C_i$ 和整数 $A_i, B_i$，按照下面的规则更新每个格子的颜色。

在第 $i$ 场大风暴中，格子 $(x, y)$ 在风暴过后颜色的更新规则如下：

- 当 $C_i$ 为 `X` 时，
    - 若 $x < A_i$，则该格子变为风暴发生前 $(x, y + B_i)$ 的颜色；
    - 若 $x \geq A_i$，则该格子变为风暴发生前 $(x, y - B_i)$ 的颜色。
- 当 $C_i$ 为 `Y` 时，
    - 若 $y < A_i$，则该格子变为风暴发生前 $(x + B_i, y)$ 的颜色；
    - 若 $y \geq A_i$，则该格子变为风暴发生前 $(x - B_i, y)$ 的颜色。

若两个黑色格子 $(x_1, y_1), (x_2, y_2)$ 满足 $|x_1 - x_2| + |y_1 - y_2| = 1$，则称它们是**相邻**的。此外，如果可以通过多次移动到相邻的黑色格子，从格子 $c_1$ 走到格子 $c_2$，那么称两个黑色格子 $c_1, c_2$ 是**连通**的。

一个非空的黑色格子集合 $S$ 是一个**连通块**，当且仅当 $S$ 满足以下条件：

- $S$ 内任意两格都连通；
- $S$ 外的任意黑色格子都与 $S$ 内的格子不连通。

请你计算所有 $N$ 场大风暴后，网格上的连通块个数，并**按升序输出每个连通块中的格子数量**。

## 输入格式

从标准输入读取，输入格式如下：

> $N$   $X$   $Y$   $C_1$   $A_1$   $B_1$  
> $\vdots$  
> $C_N$   $A_N$   $B_N$

## 输出格式

输出两行。

第一行输出黑色格子连通块的数量。

第二行按升序输出每个连通块的格子数，空格分隔。

## 样例

### 样例输入 #1

```text
2 3 5
X 2 2
Y -1 1
```

### 样例输出 #1

```text
2
2 13
```

### 样例输入 #2

```text
14 68875272 94216928
X 1630731 32914676
X 17164413 -33684569
X 26798060 5418308
X 34094469 -45675954
X 43889566 34125482
X 56836569 -22217058
X 64045210 27857939
Y -54561094 11587606
Y 93548188 32214521
Y -77361096 25750481
Y 27724899 1810420
Y 80945185 -7871305
Y 14782822 -2565089
Y 54687684 -22884393
```

### 样例输出 #2

```text
8
21105046168287 22050167303226 33624667752182 223328231190194 441936776830492 1141371400772596 1141702254882183 3464097998105256
```

## 提示

### 样例解释 1

经过多次大风暴，网格如图所示（右为 $x$ 轴正方向，上为 $y$ 轴正方向）。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc432_d/0feaed90d24c6f543325e225e835339afba354ecdda5cc823f7fb556c1b0f55c.png)

最终，存在如下两个连通块：

- 包含格子 $(-1, -2), (0, -2)$ 的连通块；
- 包含格子 $(1,-1), (1,0), (1,1), (1,2), (2,-1), (2,0), (2,1), (2,2), (3,2), (3,3), (3,4), (3,5), (3,6)$ 的连通块。

注意，每个连通块的格子数量须按**升序**输出。

### 样例解释 2

输出结果可能超过 32 位整数范围。

### 数据范围

- $N, X, Y$ 是整数。
- $1 \leq N \leq 14$
- $1 \leq X,Y \leq 10^8$
- $C_i$ 为 `X` 或 `Y`。
- $A_i, B_i$ 是整数。
- $-10^8 \leq A_i, B_i \leq 10^8$。

由 ChatGPT 5 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：AT_abc432_d 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-11-16 20:39
- 点赞：21
- 原文链接：https://www.luogu.com.cn/article/rlxdkkjr

码量巨大的题。出题人真坏。

摇样例，然后分析它这个风暴的过程，会发现它实质上在做的一个事情就是把一个矩阵拆成两个矩阵。你发现 $n$ 只有 $14$，这东西几乎又是在呈指数级别增长，$2^{14}$ 还是挺小的对吧？所以可以考虑去维护这一些矩阵。

如何进行维护？由于矩阵总是黑色的嘛，所以咱就弄一个 `vector`，最初的就是那个以 $(0,0)$ 为左上角 $(X-1,Y-1)$ 为右上角，扔进 `vector` 里当初值嘛，然后每次来一次风暴，就枚举这个 `vector` 里面的所有矩阵情况，然后根据风暴的状况进行变化，更新 `vector` 即可啦。可以考虑建一个临时 `vector` 先存新情况，全部搞完再把这个粘到外面的 `vector` 里面去就好咯。

搞完之后呢？结束了吗？直接输出就行了？当然不是啦，虽然现在全是矩阵，但是题目要求的是连通块哇！所以我们还需要跑一个 DFS 一样的东西去找连通块。具体找法很简单，我这边开了四个 `map` 存各种端点边界的情况，就想平常邻接表存边一样，去跑就可以了，当然是要打标记的啦。

于是就结束了，最后求出的连通块大小记得从小到大排序，因为题目要求递增输出哇。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
using namespace std;
const int N = 2e4+5;
struct Sq{LL xs,xe,ys,ye;};
LL  n;bool vis[N];
vector<Sq> g;vector<LL> ans;
unordered_map<LL ,vector<LL >> mp[4];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void DFS(int u){
    if(vis[u])return;vis[u]=1;
    ans.back()+=(g[u].xe-g[u].xs+1)*(g[u].ye-g[u].ys+1);
    for(int v:mp[0][g[u].xe+1])
        if(g[u].ye>=g[v].ys&&g[u].ys<=g[v].ye)DFS(v);
    for(int v:mp[1][g[u].xs-1])
        if(g[u].ye>=g[v].ys&&g[u].ys<=g[v].ye)DFS(v);
    for(int v:mp[2][g[u].ye+1])
        if(g[u].xe>=g[v].xs&&g[u].xs<=g[v].xe)DFS(v);
    for(int v:mp[3][g[u].ys-1])
        if(g[u].xe>=g[v].xs&&g[u].xs<=g[v].xe)DFS(v);
    return;
}
int main(){
    n=read(),g.pb({0,0,0,0});
    g[0].xe=read()-1,g[0].ye=read()-1;
    for(int i=1;i<=n;i++){
        char c;cin>>c;
        LL p=read(),q=read();
        vector<Sq> tmp;tmp.clear();
        for(auto [xs,xe,ys,ye]:g)
            if(c=='X'){
                if(xs<p)tmp.pb({xs,min(xe,p-1),ys-q,ye-q});
                if(xe>=p)tmp.pb({max(xs,p),xe,ys+q,ye+q});
            }else{
                if(ys<p)tmp.pb({xs-q,xe-q,ys,min(ye,p-1)});
                if(ye>=p)tmp.pb({xs+q,xe+q,max(ys,p),ye});
            }
        g=tmp;
    }for(int i=0;i<g.size();i++)
        mp[0][g[i].xs].pb(i),mp[1][g[i].xe].pb(i),
        mp[2][g[i].ys].pb(i),mp[3][g[i].ye].pb(i);
    for(int i=0;i<g.size();i++)
        if(!vis[i])ans.pb(0),DFS(i);
    cout<<ans.size()<<"\n";
    sort(ans.begin(),ans.end());
    for(LL x:ans)cout<<x<<" ";cout<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：chenyuan3（UID 559528）
- 发布时间：2026-01-09 19:19
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/9r13dgpp

用一个四元组 $(x_l,x_r,y_l,y_r)$ 表示一个矩形，如果 $x_l\le x<x_r$ 且 $y_l\le y<y_r$ 那么这一格就是黑的。

维护当前矩阵。初始为 $(0,X,0,Y)$。那么一次“大风暴”就把每个矩阵一分为二（如果其中的一部分并不存在，那么删去）。

最后 BFS 求联通块。注意判断联通时，没有公共矩形的两个矩形只要有边相邻就是联通的。

``` cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll maxn = 1e5 + 10;
struct rect
{
    ll xl, xr, yl, yr;
    ll area()
    {
        return (xr - xl) * (yr - yl);
    }
};
ll n, x, y, a, b;
vector<rect> cur;
vector<ll> ans;
bitset<maxn> vis;
queue<ll> q;
char c;
bool check(ll i, ll j)
{
    ll xl = max(cur[i].xl, cur[j].xl), xr = min(cur[i].xr, cur[j].xr), yl = max(cur[i].yl, cur[j].yl), yr = min(cur[i].yr, cur[j].yr);
    return xl <= xr && yl < yr || xl < xr && yl <= yr;
}
void solve()
{
    cin >> n >> x >> y;
    cur.push_back({0, x, 0, y});
    while (n--)
    {
        cin >> c >> a >> b;
        vector<rect> nxt;
        for (rect v : cur)
        {
            if (c == 'X')
            {
                if (v.xl < a)
                {
                    nxt.push_back({v.xl, min(v.xr, a), v.yl - b, v.yr - b});
                }
                if (v.xr > a)
                {
                    nxt.push_back({max(v.xl, a), v.xr, v.yl + b, v.yr + b});
                }
            }
            else
            {
                if (v.yl < a)
                {
                    nxt.push_back({v.xl - b, v.xr - b, v.yl, min(v.yr, a)});
                }
                if (v.yr > a)
                {
                    nxt.push_back({v.xl + b, v.xr + b, max(v.yl, a), v.yr});
                }
            }
        }
        cur = nxt;
    }
    for (ll i = 0; i < cur.size(); i++)
    {
        if (vis[i])
        {
            continue;
        }
        vis[i] = true;
        while (q.size())
        {
            q.pop();
        }
        q.push(i);
        ll tot = 0;
        while (q.size())
        {
            ll u = q.front();
            q.pop();
            tot += cur[u].area();
            for (ll j = 0; j < cur.size(); j++)
            {
                if (!vis[j] && check(u, j))
                {
                    vis[j] = true;
                    q.push(j);
                }
            }
        }
        ans.push_back(tot);
    }
    sort(ans.begin(), ans.end());
    cout << ans.size() << '\n';
    for (ll v : ans)
    {
        cout << v << ' ';
    }
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	ll t = 1;
	// cin >> t;
	while (t--)
	{
		solve();
	}
	return 0;
}
```

---

### 题解 3：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：CommandSR（UID 844860）
- 发布时间：2026-05-05 18:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/urpwe3q2

## Solution

发现 $n$ 很小，考虑暴力一点做。

直接维护每一个黑色构成的矩形信息 $(x_1,y_1,x_2,y_2)$ 表示其端点坐标。

每一次修改时直接模拟。具体地，对于 `X` 操作：

- 如果 $x_1\ge A_i$，就 $y\leftarrow y+B_i$。
- 如果 $x_2< A_i$，就 $y\leftarrow y-B_i$。
- 否则就分成两半。

对于 `Y` 操作同理。

维护完矩形信息之后可以直接 dfs 求连通块。

最坏情况是每次都把每一个矩形一分为二，那么矩形数量是 $2^n$ 级别的，时间复杂度是 $O(4^n)$ 级别的，$4^{14}\approx 2\times 10^8$，实则跑不到这个量。

[提交记录](https://atcoder.jp/contests/abc432/submissions/75530581)

---

### 题解 4：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：zszl（UID 1328402）
- 发布时间：2025-11-25 21:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6gyls653

# 

## 前言

下文的【注意事项】和【代码】均采用 C++14 (GCC 9) 的标准。

[洛谷题目](https://www.luogu.com.cn/problem/AT_abc432_d)

本题目的翻译请见 [AT_abc432_d  AI 翻译  剪切板](https://www.luogu.com.cn/paste/s1k9y1yp)

## 思路

下文中，为视觉效果更好，将所有大写字母替换为小写，即令：
$n = N, x = X, y = Y, a_i = A_i, b_i = B_i, c_i = C_i$。

注意到 $n \le 14$，于是我们可以这样想：

把网格抽象成矩阵，实际上就是在拆矩阵，也就是说，把一个矩阵拆成两个矩阵，看似是指数级增长，其实由于 $n \le 14$，故 $2 ^ n \le 2 ^ {14}$，还行，做点小小的优化、吸口氧应该就能不 TLE。

## 解法

考虑维护矩阵。如何维护？可以考虑采用 0-based（也就是从左上角 $(0, 0)$ 到右下角 $(x-1, y-1)$）`vector` 记录矩阵。先将原来的矩阵记录进去，每来一次风暴，去枚举所有情况，再更新。更新时，可使用临时 `vector` 做辅助。

当然，维护完成后并没有结束。题目需要求连通块，所以可以使用普普通通的 dfs 借助 `vis` 数组标记计算连通块，在使用例如 `map` 的容器存储边界情况。

完美结束，从小到大排序输出即可。

## 注意事项

 > 输出的值可能超出 32 位整数的范围。

$10$ 年 OI 一场空，不开 `long long` 见祖宗！

## 代码

### 无注释版

```c++
#include <bits/stdc++.h>
#define max(a,b) ((a)>(b)?(a):(b))
#define min(a,b) ((a)<(b)?(a):(b))
#define int ll
typedef long long ll;
using namespace std;

const int MAXN = 2e4 + 5;

struct Sq { int xs, xe, ys, ye; };

int n;
bool vis[MAXN];
vector < Sq > g;
vector < int > ans;
unordered_map < int, vector < int > > mp[4];


void dfs(int u) {
    if (vis[u]) return;
    vis[u] = true;
    ans.back() += (g[u].xe - g[u].xs + 1) * (g[u].ye - g[u].ys + 1);
    
    for (int v : mp[0][g[u].xe + 1]) if (g[u].ye >= g[v].ys && g[u].ys <= g[v].ye) dfs(v);
    for (int v : mp[1][g[u].xs - 1]) if (g[u].ye >= g[v].ys && g[u].ys <= g[v].ye) dfs(v);
    for (int v : mp[2][g[u].ye + 1]) if (g[u].xe >= g[v].xs && g[u].xs <= g[v].xe) dfs(v);
    for (int v : mp[3][g[u].ys - 1]) if (g[u].xe >= g[v].xs && g[u].xs <= g[v].xe) dfs(v);
    
    return;
}

signed main() {
	ios::sync_with_stdio(0);
	ios_base::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	
    cin >> n;
    g.push_back({0, 0, 0, 0});
    cin >> g[0].xe, -- g[0].xe;
    cin >> g[0].ye, -- g[0].ye;
    
    for (int i = 1, p, q; i <= n; ++ i) {
        char c;
        cin >> c >> p >> q;
        vector < Sq > tmp;
        
        for (auto [xs, xe, ys, ye] : g) {
            if (c == 'X') {
                if (xs < p) tmp.push_back({xs, min(xe, p - 1), ys - q, ye - q});
                if (xe >= p) tmp.push_back({max(xs, p), xe, ys + q, ye + q});
            }
			else {
                if (ys < p) tmp.push_back({xs - q, xe - q, ys, min(ye, p - 1)});
                if (ye >= p) tmp.push_back({xs + q, xe + q, max(ys, p), ye});
            }
        }
        g = tmp;
    }
    
    for (int i = 0; i < g.size(); ++ i) {
        mp[0][g[i].xs].push_back(i);
        mp[1][g[i].xe].push_back(i);
        mp[2][g[i].ys].push_back(i);
        mp[3][g[i].ye].push_back(i);
    }
    
    for (int i = 0; i < g.size(); ++ i) {
        if (!vis[i]) {
            ans.push_back(0);
            dfs(i);
        }
    }
    
    cout << ans.size() << '\n';
    sort(ans.begin(), ans.end());
    for (int x: ans) cout << x << ' ';
    
    return 0;
}
```

### 有注释版

```c++
#include <bits/stdc++.h>
#define max(a,b) ((a)>(b)?(a):(b))
#define min(a,b) ((a)<(b)?(a):(b))
#define int ll
typedef long long ll;
using namespace std;

const int MAXN = 2e4 + 5;

struct Sq { int xs, xe, ys, ye; };

int n;
bool vis[MAXN];
vector < Sq > g;
vector < int > ans;
unordered_map < int, vector < int > > mp[4];


void dfs(int u) { // 搜索负责寻找连通块
    if (vis[u]) return;
    vis[u] = true;
    ans.back() += (g[u].xe - g[u].xs + 1) * (g[u].ye - g[u].ys + 1);
    
    for (int v : mp[0][g[u].xe + 1]) if (g[u].ye >= g[v].ys && g[u].ys <= g[v].ye) dfs(v);
    for (int v : mp[1][g[u].xs - 1]) if (g[u].ye >= g[v].ys && g[u].ys <= g[v].ye) dfs(v);
    for (int v : mp[2][g[u].ye + 1]) if (g[u].xe >= g[v].xs && g[u].xs <= g[v].xe) dfs(v);
    for (int v : mp[3][g[u].ys - 1]) if (g[u].xe >= g[v].xs && g[u].xs <= g[v].xe) dfs(v);
    
    return;
}

signed main() {
	ios::sync_with_stdio(0);
	ios_base::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	
    cin >> n;
    g.push_back({0, 0, 0, 0});
    cin >> g[0].xe, -- g[0].xe;
    cin >> g[0].ye, -- g[0].ye; // 记录 + 0-based
    
    for (int i = 1, p, q; i <= n; ++ i) {
        char c;
        cin >> c >> p >> q;
        vector < Sq > tmp;
        
        for (auto [xs, xe, ys, ye] : g) { // X 和 Y 的判断和操作
            if (c == 'X') {
                if (xs < p) tmp.push_back({xs, min(xe, p - 1), ys - q, ye - q});
                if (xe >= p) tmp.push_back({max(xs, p), xe, ys + q, ye + q});
            }
			else {
                if (ys < p) tmp.push_back({xs - q, xe - q, ys, min(ye, p - 1)});
                if (ye >= p) tmp.push_back({xs + q, xe + q, max(ys, p), ye});
            }
        }
        g = tmp;
    }
    
    for (int i = 0; i < g.size(); ++ i) { // 初始化 dfs
        mp[0][g[i].xs].push_back(i);
        mp[1][g[i].xe].push_back(i);
        mp[2][g[i].ys].push_back(i);
        mp[3][g[i].ye].push_back(i);
    }
    
    for (int i = 0; i < g.size(); ++ i) { // dfs
        if (!vis[i]) {
            ans.push_back(0);
            dfs(i);
        }
    }
    
    cout << ans.size() << '\n';
    sort(ans.begin(), ans.end()); // 记得排序
    for (int x: ans) cout << x << ' ';
    
    return 0;
}
```

---

### 题解 5：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2025-11-23 11:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uyiyflmn

这种题别被吓到。其实还好。比赛建议：别想太多，开写就行。

$n\le14$，可以比较暴力。

暴力维护所有分出来的矩形的上下左右界，每次扫一遍所有矩形，然后进行平移。

显然矩形不交。

然后直接枚举两个矩形，判断是否有交。注意，需要特判矩公共一个角的情况，建边，然后 dfs/bfs 一遍即可。


$1.2K$，中等码量，比之前一道思维题还少。
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=1e4+10;
vector<ll> e[N]; bitset<N> vs;
ll u[N],d[N],l[N],r[N],s[N],n,p=1,x,y,t,w; char c;
void dfs(ll x){
	w+=(r[x]-l[x])*(d[x]-u[x]),vs[x]=1;
	for(auto i:e[x])
	if(!vs[i]) dfs(i);
}
int main(){
	cin>>n>>r[1]>>d[1];//d,r
	while(n--){
		cin>>c>>x>>y; ll q=p;
		if(c=='X'){
			for(ll i=1;i<=q;i++){
				if(r[i]<=x){u[i]-=y,d[i]-=y; continue;}
				if(l[i]>=x){u[i]+=y,d[i]+=y; continue;}
				l[++p]=x,r[p]=r[i],r[i]=x;
				u[p]=u[i]+y,d[p]=d[i]+y;
				u[i]-=y,d[i]-=y;
			}
		}else{
			swap(x,y);
			for(ll i=1;i<=q;i++){
				if(d[i]<=y){l[i]-=x,r[i]-=x; continue;}
				if(u[i]>=y){l[i]+=x,r[i]+=x; continue;}
				u[++p]=y,d[p]=d[i],d[i]=y;
				l[p]=l[i]+x,r[p]=r[i]+x;
				l[i]-=x,r[i]-=x;
			}
		}
	}
	for(ll i=1;i<=p;i++){
		for(ll j=1;j<=p;j++){
			if(d[i]<u[j]||d[j]<u[i]||r[i]<l[j]||r[j]<l[i])
			continue;
			if(u[i]==d[j]&&l[i]==r[j]) continue;
			if(u[i]==d[j]&&r[i]==l[j]) continue;
			if(d[i]==u[j]&&l[i]==r[j]) continue;
			if(d[i]==u[j]&&r[i]==l[j]) continue;
			e[i].push_back(j);
		}
	}
	for(ll i=1;i<=p;i++) if(!vs[i]) w=0,dfs(i),s[++t]=w;
	sort(s+1,s+t+1),cout<<t<<endl;
	for(ll i=1;i<=t;i++) cout<<s[i]<<" ";
	return 0;
}
```

---

### 题解 6：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：#SUSPENDED#（UID 1357674）
- 发布时间：2025-11-22 15:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4txamw8p

~~居然没场切~~

注意到 $1\le N\le 14$，所以连通块个数较少。\
我们可以把连通块分成几个矩形，最后合并即可。

处理每个风暴的时候，遍历每个现有的矩形：

- 这个矩形不会被分成两半，位移即可；
- 否则这个矩形被分成两半，两半分别位移即可。

处理完所有风暴后，遍历每对矩形。如果这对矩形相邻，用并查集合并。（对于判断相邻，稍微分类讨论一下即可）\
最后，分别把每个连通块里的矩形面积相加，输出即可。（显然矩形不会重叠）

:::warning[注意]{open}
记得排序答案！
:::

## Code

这里手写了并查集，在 AtCoder 提交时也可以用 AtCoder Library。

```cpp
#include<bits/stdc++.h>
#define ull unsigned long long
#define ll long long
#define pb push_back
#define eb emplace_back
#define mkp(x,y) make_pair((x),(y))
#define pii pair<int,int>
#define pil pair<int,ll>
#define pli pair<ll,int>
#define pll pair<ll,ll>
#define fi first
#define se second
#define fir first
#define sec second
#define il inline
#define re register
#define rep(x,st,en) for(int x=st;x<=en;++x)
#define down(x,st,en) for(int x=st;x>=en;--x)
//#define mp(x,y) make_pair((x),(y))
//#define int long long
using namespace std;
struct rect{//矩形 
	ll x,y,xx,yy;
	rect(ll a,ll b,ll c,ll d):x(a),y(b),xx(c),yy(d){}
};
int n;
ll x,y;
vector<rect> now;//所有的矩形 
int fa[114514];//并查集 
vector<int> g[114514];//分连通块用的 
il int find(int x){
	return fa[x]==x?x:fa[x]=find(fa[x]);
}
il void merge(int x,int y){
	x=find(x),y=find(y);
	if(x!=y){
		fa[y]=x;
	} 
}
il bool touch(rect a,rect b){//判断矩形是否相邻 
	if(b.x==a.xx+1){
		if(!(b.y>a.yy||b.yy<a.y))return 1;
		else return 0;
	}else if(b.xx==a.x-1){
		if(!(b.y>a.yy||b.yy<a.y))return 1;
		else return 0;
	}else if(b.y==a.yy+1){
		if(!(b.x>a.xx||b.xx<a.x))return 1;
		else return 0;
	}else if(b.yy==a.y-1){
		if(!(b.x>a.xx||b.xx<a.x))return 1;
		else return 0;
	}else return 0;
}
signed main(){
	scanf("%d %lld %lld",&n,&x,&y);
	now.eb(0,0,x-1,y-1);//最初矩形 
	rep(i,1,n){
		vector<rect> v;
		char c;
		ll a,b;
		scanf("\n%c %lld %lld",&c,&a,&b);
		for(rect j:now){//遍历矩形 
			if(c=='X'){
				if(j.xx<a){
					v.eb(j.x,j.y-b,j.xx,j.yy-b);
				}else if(j.x>=a){
					v.eb(j.x,j.y+b,j.xx,j.yy+b);
				}else if(j.x<a&&j.xx>=a){//分成两半 
					v.eb(j.x,j.y-b,a-1ll,j.yy-b);
					v.eb(a,j.y+b,j.xx,j.yy+b);
				}
			}else if(c=='Y'){//Y的操作同上 
				if(j.yy<a){
					v.eb(j.x-b,j.y,j.xx-b,j.yy);
				}else if(j.y>=a){
					v.eb(j.x+b,j.y,j.xx+b,j.yy);
				}else if(j.y<a&&j.yy>=a){
					v.eb(j.x-b,j.y,j.xx-b,a-1ll);
					v.eb(j.x+b,a,j.xx+b,j.yy);
				}
			}else throw 1145141919810ll;
		}
		now=v;
	}
	rep(i,1,(int)now.size()){
		fa[i]=i;
	}
	rep(i,0,(int)now.size()-1){
		rep(j,i+1,(int)now.size()-1){
			if(touch(now[i],now[j])){
				merge(i+1,j+1);//相邻，合并 
			}
		}
	}
	rep(i,1,(int)now.size()){
		g[find(i)].eb(i);//把相同连通块的矩形分在一起 
	}
	vector<ll> ans;
	rep(i,1,(int)now.size()){
		if(g[i].empty())continue;
		ll tot=0;
		for(int j:g[i]){
			tot+=(now[j-1].xx-now[j-1].x+1ll)*(now[j-1].yy-now[j-1].y+1ll);//面积加在一起 
		}
		ans.eb(tot);
	}
	sort(ans.begin(),ans.end());//排序答案 
	printf("%d\n",(int)ans.size());
	for(ll i:ans){
		printf("%lld ",i);
	}
	return 0;
}

```

[AC Submission](https://atcoder.jp/contests/abc432/submissions/71006309)

---

### 题解 7：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：_Frommyvalleyuphard_（UID 957205）
- 发布时间：2025-12-21 10:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f93mdnb5

题目意思略，方法：我们设初始矩形为 $(0,x-1,0,y-1)$，然后分裂，如果 $C_i=X$，则我们考虑前 $2$ 项，如果前两项包含 $A_i$，则先分裂为 $2$ 个矩形，如果原来是 $(x_1,x_2,y_1,y_2)$，则变成 $(x_1,A_i-1,y_1,y_2)$ 以及 $(A_i,x_2,y_1,y_2)$，分裂以后，得到的都是不包含 $A_i$ 的矩阵，然后，假如 $x_2＜A_i$，则第三，四项均减掉 $b_i$，否则均加 $b_i$，$C_i=Y$ 情况同理，最后的判断是否为同一个，用深搜即可，具体深搜方式我们举一种，还有一种同理，比如现在搜到一个矩形，判断另一个矩形是否相邻，相邻则继续递归，我们考虑横向相邻和纵向相邻，我们只写横向，纵向同理，横向时，仅当一个的第 $2$ 项在另一项第 $1$ 项左边正好 $1$ 格，或者反过来，一个的第 $1$ 项在另一项第 $2$ 项右边正好 $1$ 格，就是同一个，这样就可以深搜了，这样复杂度 $O(4^n)$，很安全。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
struct man{
	long long a,b,c,d;
}r;
bool chk(int a,int b,int c,int d){
	if(max(a,b)<=min(c,d)){
		return 1;
	}else{
		return 0;
	}
}
vector<man> s[15],t;int fl[200000];long long ans[200000],sum=0,po;
void dfs(int r){
	fl[r]=1;sum+=(t[r].b-t[r].a+1)*(t[r].d-t[r].c+1);
	for(int k=0;k<t.size();k++){
		if(fl[k]==0){
		if((t[k].b==t[r].a-1||t[k].a==t[r].b+1) && chk(t[r].c,t[k].c,t[r].d,t[k].d)){
			dfs(k);
		}else if((t[k].d==t[r].c-1||t[k].c==t[r].d+1) && chk(t[r].a,t[k].a,t[r].b,t[k].b)){
			dfs(k);
		}
		}
	}
}
int main(){
	int n,x,y,x2,y2;cin>>n>>x>>y;char p;
	r.a=0;r.b=x-1;r.c=0;r.d=y-1;s[0].push_back(r);
	for(int j=1;j<=n;j++){
		cin>>p>>x2>>y2;
		if(p=='X'){
			for(int k=0;k<s[j-1].size();k++){
				if(s[j-1][k].a>=x2){
					r.a=s[j-1][k].a;r.b=s[j-1][k].b;
					r.c=s[j-1][k].c+y2;r.d=s[j-1][k].d+y2;
					s[j].push_back(r);
				}else if(s[j-1][k].b<x2){
					r.a=s[j-1][k].a;r.b=s[j-1][k].b;
					r.c=s[j-1][k].c-y2;r.d=s[j-1][k].d-y2;
					s[j].push_back(r);
				}else{
					r.a=s[j-1][k].a;r.b=x2-1;
					r.c=s[j-1][k].c-y2;r.d=s[j-1][k].d-y2;
					s[j].push_back(r);
					r.a=x2;r.b=s[j-1][k].b;
					r.c=s[j-1][k].c+y2;r.d=s[j-1][k].d+y2;
					s[j].push_back(r);
				}
			}
		}else if(p=='Y'){
			for(int k=0;k<s[j-1].size();k++){
				if(s[j-1][k].c>=x2){
					r.a=s[j-1][k].a+y2;r.b=s[j-1][k].b+y2;
					r.c=s[j-1][k].c;r.d=s[j-1][k].d;
					s[j].push_back(r);
				}else if(s[j-1][k].d<x2){
					r.a=s[j-1][k].a-y2;r.b=s[j-1][k].b-y2;
					r.c=s[j-1][k].c;r.d=s[j-1][k].d;
					s[j].push_back(r);
				}else{
					r.a=s[j-1][k].a-y2;r.b=s[j-1][k].b-y2;
					r.c=s[j-1][k].c;r.d=x2-1;
					s[j].push_back(r);
					r.a=s[j-1][k].a+y2;r.b=s[j-1][k].b+y2;
					r.c=x2;r.d=s[j-1][k].d;
					s[j].push_back(r);
				}
			}
		}
	}
	for(int j=0;j<s[n].size();j++){
		t.push_back(s[n][j]);
	}
	for(int j=0;j<t.size();j++){
		if(fl[j]==0){
			sum=0;dfs(j);ans[po]=sum;po++;
		}
	}
	cout<<po<<endl;sort(ans,ans+po);
	for(int j=0;j<po;j++){
		cout<<ans[j]<<' ';
	}
}
```

---

### 题解 8：AT_abc432_d [ABC432D] Suddenly, A Tempest 题解

- 作者：lucasincyber（UID 867577）
- 发布时间：2025-12-16 15:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4i9p9uxf

[题目传送门](https://www.luogu.com.cn/problem/AT_abc432_d)
## 思路
  考虑动态维护每一次风暴后每一个块的分布情况。先不考虑连通性。那每一次风暴后每一个块有两种情况：全部向一个方向平移，或分成两块分别向反方向移动。每一次直接暴力判断是哪种情况。最后跑 DFS 求出每一个连通块大小即可。
## 代码
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = (1 << 15);

struct node
{
	int x, y, x2, y2;
};

int n, stx, sty, res;
bool vis[N];
vector<node> pos, tmp;
map<int, vector<int> > mp[4];

void dfs(int u)
{
	if (vis[u]) return;
	int x = pos[u].x, y = pos[u].y, x2 = pos[u].x2, y2 = pos[u].y2;
	vis[u] = 1, res += (x2 - x + 1) * (y2 - y + 1);
	for (int v : mp[0][x2 + 1])
		if (y2 >= pos[v].y && pos[v].y2 >= y) dfs(v);
	for (int v : mp[1][y2 + 1])
		if (x2 >= pos[v].x && pos[v].x2 >= x) dfs(v);
	for (int v : mp[2][x - 1])
		if (y2 >= pos[v].y && pos[v].y2 >= y) dfs(v);
	for (int v : mp[3][y - 1])
		if (x2 >= pos[v].x && pos[v].x2 >= x) dfs(v);
}

signed main()
{
	scanf("%lld%lld%lld", &n, &stx, &sty);
	pos.push_back({0, 0, stx - 1, sty - 1});
	for (int i = 1, a, b; i <= n; i++)
	{
		char op[10];
		scanf("%s%lld%lld", op, &a, &b);
		tmp.clear();
		for (node u : pos)
		{
			if (op[0] == 'X')
			{
				if (u.x < a) tmp.push_back({u.x, u.y - b, min(u.x2, a - 1), u.y2 - b});
				if (u.x2 >= a) tmp.push_back({max(u.x, a), u.y + b, u.x2, u.y2 + b});
			}
			else
			{
				if (u.y < a) tmp.push_back({u.x - b, u.y, u.x2 - b, min(u.y2, a - 1)});
				if (u.y2 >= a) tmp.push_back({u.x + b, max(u.y, a), u.x2 + b, u.y2});
			}
		}
		pos = tmp;
	}
	for (int i = 0; i < pos.size(); i++)
	{
		mp[0][pos[i].x].push_back(i);
		mp[1][pos[i].y].push_back(i);
		mp[2][pos[i].x2].push_back(i);
		mp[3][pos[i].y2].push_back(i);
	}
	vector<int> ans;
	for (int i = 0; i < pos.size(); i++)
	{
		if (!vis[i])
		{
			res = 0;
			dfs(i);
			ans.push_back(res);
		}
	}
	sort(ans.begin(), ans.end());
	printf("%lld\n", (int)ans.size());
	for (int i : ans) printf("%lld ", i);
	return 0;
}
```

---

### 题解 9：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：Karmallis（UID 1760930）
- 发布时间：2025-12-13 16:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gza4pfln

~~谁懂 abc 上手搓 80 行大模拟的救赎感啊喂~~

## 题意  
  给定一张无限大的平面，初始有一个在 $(0,0),(X,Y)$ 之间的矩形区域。刮起 $N\le14$ 次风暴，将会在 X 轴或 Y 轴上分割其经过的所有矩形并将其分割的两侧分别往反方向平移一段距离。  

  求出刮完风暴后图上的所有连通块。  

  ## 解法  

  从某种程度上来说，这是一道思维题...  

  一次风暴可以将一个矩形分割成两个，听起来很多——但是事实上，一次风暴只会将它沿途上的与其它不同方向风暴的分割线上相交处的矩形分成两份。因此，最后产生的矩形数量其实是 $N^2$ 量级的...  

  由于 $N$ 很小，因此，暴力写起来就毫无顾忌了。  

  考虑用一个数组存储所有的矩形，每次暴力遍历数组中的所有矩形并进行分割，形成新数组。在最终版本的数组上，枚举每两个矩形，检查其是否相邻并建边。最后，BFS 求连通块即可。  

  ## AC Code  

  ```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long

const int N=1e6+9;
struct rect{
	int x_1,y_1,x_2,y_2;
	pair<rect,rect> split_x(int x,int y){
		return {{x_1,y_1-y,x,y_2-y},{x,y_1+y,x_2,y_2+y}};
	}
	pair<rect,rect> split_y(int y,int x){
		return {{x_1-x,y_1,x_2-x,y},{x_1+x,y,x_2+x,y_2}};
	}
	int size(){
		return (x_2-x_1)*(y_2-y_1);
	}
	bool is_ne_adjacent(rect ot){ //在东北方向相邻于另外一个矩形
		if(x_2==ot.x_1&&y_2>ot.y_1&&y_1<ot.y_2) return 1; //east
		if(y_2==ot.y_1&&x_2>ot.x_1&&x_1<ot.x_2) return 1; //north
		return 0;
	}
};
int n,x,y;

signed main(){
    cin.tie(0)->sync_with_stdio(0);
    cin>>n>>x>>y;
    vector<rect> v1={{0,0,x,y}},v2;
    for(int i=1,a,b;i<=n;i++){ //模拟每次暴风
    	char c;
    	cin>>c>>a>>b;
    	if(c=='X'){
    		for(auto at:v1){
    			if(at.x_1<a&&at.x_2>a){
    				auto [p,q]=at.split_x(a,b);
    				v2.push_back(p);
    				v2.push_back(q);
				}
				else if(at.x_1>=a) v2.push_back({at.x_1,at.y_1+b,at.x_2,at.y_2+b});
				else v2.push_back({at.x_1,at.y_1-b,at.x_2,at.y_2-b});
			}
		}
		else{
			for(auto at:v1){
				if(at.y_1<a&&at.y_2>a){
					auto [p,q]=at.split_y(a,b);
					v2.push_back(p);
					v2.push_back(q);
				}
				else if(at.y_1>=a) v2.push_back({at.x_1+b,at.y_1,at.x_2+b,at.y_2});
				else v2.push_back({at.x_1-b,at.y_1,at.x_2-b,at.y_2});
			}
		}
		v1=move(v2);
		v2.clear();
	}
	vector<vector<int>> adj(v1.size());
	vector<int> ans;
	bitset<N> vis;
	for(int i=0;i<v1.size()-1;i++){ //枚举建边
		for(int j=i+1;j<v1.size();j++){
if(v1[i].is_ne_adjacent(v1[j])||v1[j].is_ne_adjacent(v1[i])){
				adj[i].push_back(j);
				adj[j].push_back(i);
			}
		}
	}
	queue<int> bfs;
	for(int i=0;i<adj.size();i++){
		if(vis[i]) continue;
		bfs.push(i);
		int ts=0;
		while(bfs.size()){
			auto x=bfs.front();
			bfs.pop();
			if(vis[x]) continue;
			vis[x]=1;
			ts+=v1[x].size();
			for(auto at:adj[x]) bfs.push(at);
		}
		ans.push_back(ts);
	}
	sort(ans.begin(),ans.end());
	cout<<ans.size()<<'\n';
	for(auto at:ans) cout<<at<<' ';
    return 0;
}
```
  ## 复杂度分析  

  时空均为 $O(N^4)$。

---

### 题解 10：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：reinforest（UID 814556）
- 发布时间：2025-11-26 17:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1idg51nk

首先注意到 $n$ 很小，只有 $14$，说明指数级的复杂度都是可以通过的，那么重点就是如何模拟了。

考虑一次操作的实质：

- 切割一个矩形，支持横向和纵向切割。
- 将矩形平移 $B$ 个单位。支持横向和竖向平移。

那么我们仅需维护矩形以及以上操作就行。一个矩形可以使用左下角+右上角的方式存储。

可以发现经过以上操作之后的矩形是两两不交的。

然后统计连通块。我们可以暴力两两枚举，判断是否连通。实际上就是四个方向，判断是否相邻，然后判断线段是否有交，这个可以看代码。

如果发现有两个矩形相邻，那么这两个矩形就在同一个连通块中，连通块的合并可以使用并查集来维护。

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
struct poi{
	ll x,y;
};
struct rect{
	poi d,u;
};
vector<rect> vec;
vector<rect> nw;
ll area(rect r){
	return (r.u.x-r.d.x+1)*(r.u.y-r.d.y+1);
}
rect addx(rect r,ll d){
	r.d.x+=d;
	r.u.x+=d;
	return r;
}
rect addy(rect r,ll d){
	r.d.y+=d;
	r.u.y+=d;
	return r;
}
void splitx(ll a,ll b,rect r){
	if(r.u.x<a){
		nw.push_back(addy(r,-b));
		return;
	}
	if(r.d.x>=a){
		nw.push_back(addy(r,b));
		return;
	}
	nw.push_back(addy((rect){r.d,(poi){a-1,r.u.y}},-b));
	nw.push_back(addy((rect){(poi){a,r.d.y},r.u},b));
}
void splity(ll a,ll b,rect r){
	if(r.u.y<a){
		nw.push_back(addx(r,-b));
		return;
	}
	if(r.d.y>=a){
		nw.push_back(addx(r,b));
		return;
	}
	nw.push_back(addx((rect){r.d,(poi){r.u.x,a-1}},-b));
	nw.push_back(addx((rect){(poi){r.d.x,a},r.u},b));
}
bool intersect(ll l,ll r,ll x,ll y){
	return !(r<x || y<l);
}
bool islian(rect a,rect b){
	return (
	((a.u.y==b.d.y-1 || a.d.y-1==b.u.y) && intersect(a.d.x,a.u.x,b.d.x,b.u.x)) ||
	(a.u.x==b.d.x-1 || a.d.x-1==b.u.x) && intersect(a.d.y,a.u.y,b.d.y,b.u.y));
}
ll fa[(1<<15)],siz[(1<<15)],len;
void init(ll x){
	len=x;
	for(int i=0;i<len;i++){
		fa[i]=i;
		siz[i]=area(vec[i]); 
	}
}
ll Find(ll x){
	if(fa[x]==x)return x;
	else return fa[x]=Find(fa[x]);
}
void merg(ll x,ll y){
	ll fx=Find(x),fy=Find(y);
	if(fx==fy)return;
	fa[fx]=fy;
	siz[fy]+=siz[fx];
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	ll n,x,y;
	cin>>n>>x>>y; 
	vec.push_back((rect){{0,0},{x-1,y-1}});
	for(int i=1;i<=n;i++){
		char ch;
		ll A,B;
		cin>>ch>>A>>B;
		nw.clear();
		if(ch=='X'){
			for(auto i:vec){
				splitx(A,B,i);
			}
		}else{
			for(auto i:vec){
				splity(A,B,i);
			}
		}
		vec=nw;
	}
	init(vec.size());
	for(int i=0;i<vec.size();i++){
		for(int j=i+1;j<vec.size();j++){
			if(islian(vec[i],vec[j])){
				merg(i,j);
			}
		}
	}
	vector<ll> ans;
	for(int i=0;i<vec.size();i++){
		if(Find(i)!=i)continue;
		ans.push_back(siz[i]);
	}
	sort(ans.begin(),ans.end());
	cout<<ans.size()<<"\n";
	for(auto i:ans){
		cout<<i<<" ";
	}
	return 0;
} 
```

---

### 题解 11：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：lzbzl（UID 973789）
- 发布时间：2025-11-25 09:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uuov6fe8

## D Suddenly, A Tempest
### 题意
有一个无限大的二维网格，初始时网格 $(x,y)$ 在 $0 \le x \le X-1$ 且 $0 \le y \le Y-1$ 时为黑色，其余为白色。之后会有 $n$ 次操作，每次给出一个字符 $c$ 和两个数 $a$ 和 $b$。每个操作对于网格 $(x,y)$ 会进行以下操作。

- 如果 $c$ 为 `X`：


如果 $x<a$，则 $(x,y)$ 变为原 $(x,y+b)$，即向下移动 $b$ 格。否则如果 $x \ge a$，则 $(x,y)$ 变为原 $(x,y-b)$，即向上移动 $b$ 格。
- 如果 $c$ 为 `Y`：


如果 $y<a$，则 $(x,y)$ 变为原 $(x+b,y)$，即向左移动 $b$ 格。否则如果 $y \ge a$，则 $(x,y)$ 变为原 $(x-b,y)$，即向右移动 $b$ 格。

问在 $n$ 次操作后黑色联通块数量及各联通块的大小升序输出。

两个网格是联通的当且仅当其有一边相交。

### 思路
发现操作次数 $n$ 很小，所以可以在操作进行时直接暴力移动黑色格子。因为操作会将网格分割成两块，所以在操作时只用判断联通块在哪边并进行对应的操作即可。记录所有联通块的 $xl,xr,yl,yr$ 来表示其位置，然后暴力修改位置。修改完后用并查集来判断两个不同的联通块是否联通，是则合并并记录块大小。最后输出即可。

代码：
```cpp
//
//  main.cpp
//  Zak's_file
//
//  Created by Timera Zak on 28.03.2023.
//
#include<bits/stdc++.h>
#define int long long
#define inf 0x3f3f3f3f3f3f3f3f
#define mod 1000000007
#define base 13131
#define pii pair<int,int>
#define fir first
#define sec second
using namespace std;

const int N=1e5+5;

struct node
{
    int xl,xr,yl,yr;
    int sizz(){return (xr-xl+1)*(yr-yl+1);}
};

const int dx[5]={0,1,0,-1,0},dy[5]={0,0,1,0,-1};

bool ji(node a,node b)
{
    return ((max(a.xl,b.xl)<=min(a.xr,b.xr)) && (max(a.yl,b.yl)<=min(a.yr,b.yr)));
}

bool adjacent(node a,node b)
{
    for(int i=1;i<=4;i++)
    {
        node x;
        x.xl=a.xl+dx[i],x.xr=a.xr+dx[i],x.yl=a.yl+dy[i],x.yr=a.yr+dy[i];
        if(ji(x,b))return true;
    }
    return false;
}

vector<node>vec,tmp;

int n,X,Y,fa[N],siz[N];

int f(int x){return fa[x]==x ? fa[x] : fa[x]=f(fa[x]);}

void add(int x,int y)
{
    x=f(x),y=f(y);
    if(x==y)return;
    fa[x]=y;
    siz[y]+=siz[x];
}

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n>>X>>Y;
    vec.push_back({0,X-1,0,Y-1});
    // cout<<vec[0].sizz()<<"\n";
    for(int i=1;i<=n;i++)
    {
        char c;int a,b;
        cin>>c>>a>>b;
        tmp.clear();
        for(auto[xl,xr,yl,yr] : vec)
        {
            if(c=='X')
            {
                if(xl<a && xr>=a)
                {
                    tmp.push_back({xl,a-1,yl,yr});
                    tmp.push_back({a,xr,yl,yr});
                }
                else tmp.push_back({xl,xr,yl,yr});
            }
            else
            {
                if(yl<a && yr>=a)
                {
                    tmp.push_back({xl,xr,yl,a-1});
                    tmp.push_back({xl,xr,a,yr});
                }
                else tmp.push_back({xl,xr,yl,yr});
            }
        }
        swap(vec,tmp);
        for(auto &reg : vec)
        {
            if(c=='X')
            {
                if(reg.xl<a)reg.yl-=b,reg.yr-=b;
                else reg.yl+=b,reg.yr+=b;
            }
            else
            {
                if(reg.yl<a)reg.xl-=b,reg.xr-=b;
                else reg.xl+=b,reg.xr+=b;
            }
        }
    }
    for(int i=0;i<vec.size();i++)fa[i]=i,siz[i]=vec[i].sizz();
    for(int i=0;i<vec.size();i++)
    {
        for(int j=i+1;j<vec.size();j++)
        {
            if(adjacent(vec[i],vec[j]))add(i,j);
        }
    }
    vector<int>res;
    for(int i=0;i<vec.size();i++)if(f(i)==i)res.push_back(siz[i]);
    cout<<res.size()<<"\n";
    sort(res.begin(),res.end());
    for(int i=0;i<res.size();i++)cout<<res[i]<<' ';
    return 0;
}
/*
2 3 5
X 2 2
Y -1 1
*/
```

---

### 题解 12：题解：AT_abc432_d [ABC432D] Suddenly, A Tempest

- 作者：wcmz（UID 1903831）
- 发布时间：2025-11-25 17:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4yvikvsi

# ABC432D题解
## 思路：
因为 $n$ 比较小，所以暴力枚举即可，因为黑色面积较大，所以直接维护每个单元格并不优，所以需要维护每个黑色矩形，可以借助并查集维护。每次经历风暴后，最坏情况为将一个黑色矩形分为两个，又因为 $n$ 较小，所以可以暴力枚举。最终还需对黑色矩形进行合并，因为有可能黑色矩形在经过风暴后相邻了，所以需要判断。接下来，判断黑色矩形的坐标看看是否相邻，相邻就合并，还是用并查集，最后统计每个黑色矩形的黑色格子数量，排序后输出。
## 代码：
```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;
const int N=3e4+5;

struct node{int l,r,b,t;};
vector<node> G;
int n,x,y,fa[N];
ll cnt[N];
int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
void merge(int a,int b){
	a=find(a),b=find(b);
	if(a==b)return ;
	fa[b]=a,cnt[a]+=cnt[b];
}bool check(node &a,node &b){
	if(a.r==b.l-1||b.r==a.l-1)return min(a.t,b.t)>=max(a.b,b.b);
	if(a.t==b.b-1||b.t==a.b-1)return min(a.r,b.r)>=max(a.l,b.l);
	return 0;
}int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cout.tie(nullptr);
	cin>>n>>x>>y,G.push_back({0,x-1,0,y-1});
	while(n--){
		int a,b;char c;
		cin>>c>>a>>b;
		vector<node> G2;
		for(node &i:G){
			if(c=='X'){
				if(i.r<a)G2.push_back({i.l,i.r,i.b-b,i.t-b});
				else if(i.l>=a)G2.push_back({i.l,i.r,i.b+b,i.t+b});
				else G2.push_back({i.l,a-1,i.b-b,i.t-b}),G2.push_back({a,i.r,i.b+b,i.t+b});
			}else{
				if(i.t<a)G2.push_back({i.l-b,i.r-b,i.b,i.t});
				else if(i.b>=a)G2.push_back({i.l+b,i.r+b,i.b,i.t});
				else G2.push_back({i.l-b,i.r-b,i.b,a-1}),G2.push_back({i.l+b,i.r+b,a,i.t});
			}
		}swap(G,G2);
	}for(int i=0;i<G.size();i++)fa[i]=i,cnt[i]=1LL*(G[i].r-G[i].l+1)*(G[i].t-G[i].b+1);
	for(int i=0;i<G.size();i++)for(int j=i+1;j<G.size();j++)if(check(G[i],G[j]))merge(i,j);
	vector<ll> ans;
	for(int i=0;i<G.size();i++)if(i==find(i))ans.push_back(cnt[i]);
	sort(ans.begin(),ans.end()),cout<<ans.size()<<endl;
	for(ll &v:ans)cout<<v<<" ";
	return 0;
}
```

---

### 题解 13：[ABC432D] Suddenly, A Tempest 题解

- 作者：EasonCyx（UID 684354）
- 发布时间：2025-11-16 15:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zwvzou6n

# 题解
[题目传送门](https://www.luogu.com.cn/problem/AT_abc432_d)
## 思路
考虑将每个黑色矩形当做整体维护。  
可以发现风暴数量 $n \le 14$，所以每次经历风暴时，最坏情况每个矩形都被分成两个区域，最终矩形个数不会超过 $2^n$ 个，可以用模拟暴力维护。  
风暴处理好之后，将相邻的矩形区域合并，可以借助并查集合并。  
合并好之后，将每一块的黑色格子数量排序后输出即可。  
时间复杂度 $\operatorname{O}(2^{2n} + 2^n \log 2^n)$。
## AC Code
``` cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
inline int read()
{
	int x = 0,p = 1;
	char c = getchar();
	while(c > '9' || c < '0')	p = c == '-' ? -1 : 1,c = getchar();
	while(c >= '0' && c <= '9')	x = (x << 1) + (x << 3) + (c ^ 48),c = getchar();
	return p * x;
}
template<typename _Tp> inline void _write(_Tp x) { if(x > 9) _write(x / 10); putchar(x % 10 | 48); }
template<typename _Tp> inline void write(_Tp x) { if(x < 0) putchar('-'),x = -x; _write(x); }
template<typename _Tp> inline void writeln(_Tp x) { write(x); puts(""); }
struct rect { int l,r,b,t; };
const int N = 3.3e4;
int n,x,y,p[N],sz[N];
int find(int x) { return x == p[x] ? x : p[x] = find(p[x]); }
inline void unite(int x,int y)
{
	int fx = find(x),fy = find(y);
	if(fx == fy)	return;
	sz[fx] += sz[fy];
	p[fy] = fx;
}
bool check(rect a,rect b)
{
	if(a.r == b.l - 1 || b.r == a.l - 1)
		return min(a.t,b.t) >= max(a.b,b.b);
	if(a.t == b.b - 1 || b.t == a.b - 1)
		return min(a.r,b.r) >= max(a.l,b.l);
	return false; 
}
signed main()
{
	n = read(); x = read(); y = read();
	vector<rect> G;
	G.push_back((rect){0,x - 1,0,y - 1});
	char c; int a,b;
	while(n--)
	{
		scanf("%c",&c); a = read(); b = read();
		vector<rect> G2;
		for(rect &re : G)
			if(c == 'X')
			{
				if(re.r < a)
					G2.push_back((rect){re.l,re.r,re.b - b,re.t - b});
				else if(re.l >= a)
					G2.push_back((rect){re.l,re.r,re.b + b,re.t + b});
				else
				{
					G2.push_back((rect){re.l,a - 1,re.b - b,re.t - b});
					G2.push_back((rect){a,re.r,re.b + b,re.t + b});
				}
			}
			else
			{
				if(re.t < a)
					G2.push_back((rect){re.l - b,re.r - b,re.b,re.t});
				else if(re.b >= a)
					G2.push_back((rect){re.l + b,re.r + b,re.b,re.t});
				else
				{
					G2.push_back((rect){re.l - b,re.r - b,re.b,a - 1});
					G2.push_back((rect){re.l + b,re.r + b,a,re.t});
				}
			}
		swap(G,G2);
	}
	for(int i = 0;i < G.size();i++)	p[i] = i;
	for(int i = 0;i < G.size();i++)	sz[i] = (G[i].r - G[i].l + 1) * (G[i].t - G[i].b + 1);
	for(int i = 0;i < G.size();i++)
		for(int j = i + 1;j < G.size();j++)
			if(check(G[i],G[j]))
				unite(i,j);
	vector<int> ans;
	for(int i = 0;i < G.size();i++)
		if(find(i) == i)	ans.push_back(sz[i]);
	sort(ans.begin(),ans.end());
	writeln((int)ans.size());
	for(int v : ans)	write(v),putchar(' ');
	return 0;
}
```
[Atcoder提交记录](https://atcoder.jp/contests/abc432/submissions/71003863)

---

