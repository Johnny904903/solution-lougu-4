# AT_arc191_d [ARC191D] Moving Pieces on Graph

- 难度：提高+/省选−（difficulty=5）
- 标签：最短路, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc191_d

## 题目描述

给定一个包含 $N$ 个顶点和 $M$ 条边的简单连通无向图。顶点编号为 $1$ 至 $N$，边编号为 $1$ 至 $M$。边 $i$ 双向连接顶点 $u_i$ 和顶点 $v_i$。

初始时，棋子 A 位于顶点 $S$，棋子 B 位于顶点 $T$（$S$ 和 $T$ 由输入给出）。

你可以按任意顺序执行以下操作任意次：
- 选择棋子 A 或棋子 B，将其移动到当前顶点通过边直接连接的另一个顶点。**操作后，棋子 A 和 B 不能处于同一顶点**。

你的目标是将棋子 A 移动到顶点 $T$，同时将棋子 B 移动到顶点 $S$。

请判断是否可以达成目标。若可以，输出所需的最小操作次数；否则输出 $-1$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$ $S$ $T$  
> $u_1$ $v_1$  
> $u_2$ $v_2$  
> $\vdots$  
> $u_M$ $v_M$

## 输出格式

若无法达成目标，输出 $-1$；否则输出所需的最小操作次数。

## 样例

### 样例输入 #1

```text
4 4 3 4
2 4
1 4
3 4
2 3
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
2 1 1 2
1 2
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
5 6 3 5
1 2
2 3
1 5
2 4
1 3
2 5
```

### 样例输出 #3

```text
4
```

## 提示

### 约束条件

- $2 \leq N \leq 2 \times 10^5$
- $N-1 \leq M \leq \min\left(\dfrac{N(N-1)}{2}, 2 \times 10^5\right)$
- $1 \leq u_i < v_i \leq N$
- 给定的图是简单且连通的
- $1 \leq S, T \leq N$
- $S \neq T$
- 输入均为整数

### 样例解释 1

例如，通过以下操作可在 $3$ 次操作内达成目标：
1. 将棋子 A 移动到顶点 $2$（此时 A 在顶点 $2$，B 在顶点 $4$）。
2. 将棋子 B 移动到顶点 $3$（此时 A 在顶点 $2$，B 在顶点 $3$）。
3. 将棋子 A 移动到顶点 $4$（此时 A 在顶点 $4$，B 在顶点 $3$）。

由于无法在少于 $3$ 次操作内完成目标，因此输出 $3$。

### 样例解释 2

无论以何种方式操作，均无法达成目标。

翻译由 DeepSeek R1 完成

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc191_d [ARC191D] Moving Pieces on Graph

- 作者：Bc2_Ch1ckenPr1nce（UID 814343）
- 发布时间：2026-09-08 19:36
- 点赞：26
- 原文链接：https://www.luogu.com.cn/article/s633wkex

## Pre-story

“纸张题，直接最短路加上次短路即可！”

喜获 35pts。

## Solution

显然不要学习上面的人，太唐了。

只需要分几种情况，最后无脑取 $\min$ 即可，记得讨论全。

下文设最短路长度为 $d_1$，次短路长度为 $d_2$（**均为简单路径**）。

### Case 1：应急车道

如果两个棋子都走最短路，那就直接创飞了。

考虑让棋子 A 走最短路 $s \to x \to y \to t$，棋子 B 走次短路 $s \to x \to a \to b \to y \to t$。

但是直接走肯定不行，所以考虑让棋子 B 走到一个次短路与最短路不重合的点（比如说点 $b$）当作应急车道躲一躲 A，先让 A 从 $s$ 走到 $t$。A 走完之后 B 就可以从当前点先走到 $a$ 再去到 $s$ 了。

存在次短路时，答案即为 $d_1 + d_2$。

但是，如果 $d_2 > d_1 + 1$，这样绕道是没有意义的，比 Case 2 的情况不优（见下文）。

所以，我们只需要判断是否有多条最短路（$d_1 = d_2$）或者次短路的长度大 $1$（$d_2 = d_1 + 1$，即多一条边）即可。

![](https://cdn.luogu.com.cn/upload/image_hosting/or5ujh8i.png)

### Case 2：先帝创业未半而中道崩殂

有时候，棋子 B 认为次短路太长怎么办？那就让他走到一半直接休息一下算了。

我们考虑最短路 $s \to a \to b \to c \to t$ 上有一个度数 $\ge 3$ 的点（这里就是点 $b$），那么可以先让棋子 B 走到点 $b$ 时先走到点 $x$ 让他休息休息，让棋子 A 从 $s$ 走到 $t$。棋子 A 走完之后棋子 B 就可以继续走到 $s$ 了。

由于棋子 B 进出 $x$ 各一次，所以答案即为 $2d_1 + 2$。

![](https://cdn.luogu.com.cn/upload/image_hosting/y5h2bcyl.png)

### Case 3：忍一时海阔天空，退一步越想越气

如果上面两种情况都不行，那就说明它们不能正面硬刚，只能互相退一步了。

为什么呢？这说明 $s \to t$ 的路径上什么都没有了，只能向两端发展。

考虑让棋子 A 和 B 都到一个度数 $\ge 3$ 的点先停车（这里即为点 $a$），然后先后启动即可。比如说这里，先让棋子 A 和棋子 B 先走到 $c$ 点和 $b$ 点，然后在让棋子 A 走到 $t$ 点之后让棋子 B 走 $b \to a \to s$ 的路径退回来即可。

设 $p = \min(\text{dis}(a, s), \text{dis}(a, t))$，则答案为 $2d_1 + 4(p + 1)$。

![](https://cdn.luogu.com.cn/upload/image_hosting/4xrsc005.png)

### Case 4：小朋友绕大圈

如果上面几种都不行的话，就只能走**完全不相交**的路线了。

那么，显然，让棋子 A 走最短路 $s \to x \to y \to z \to t$，让棋子 B 走去掉最短路所有边后的最短路 $s \to a \to b \to c \to d \to t$，那么长度即为两个路径的长度之和。

![](https://cdn.luogu.com.cn/upload/image_hosting/bm43kjad.png)

### Case 5：没招了

可以证明，如果上述三种情况都不满足，那么没有任何办法让它们不相撞了。

因为最短路上面又没有分支，而且两端也发展不了，也没有别的方向了。

输出 $-1$。

## Code

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using ull = unsigned long long;

const int kMaxN = 2e5 + 20;

int n, m, s, t, dis1[kMaxN], dis2[kMaxN], dis3[kMaxN], dis4[kMaxN], d[kMaxN], ans, p, D, cnt;
vector<int> e[kMaxN];

// Bfs：求起点到各点最短路
void Bfs(int st, int dist[]) {
  fill(dist + 1, dist + n + 1, -1);
  queue<int> q;
  dist[st] = 0;
  q.push(st);
  for (int u; !q.empty(); ) {
    u = q.front();
    q.pop();
    for (int v : e[u]) {
      if (dist[v] == -1) {
        dist[v] = dist[u] + 1;
        q.push(v);
      }
    }
  }
  for (int i = 1; i <= n; ++ i) {
    if (dist[i] == -1) {
      dist[i] = 1e9;
    }
  }
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> m >> s >> t, ans = p = 2e9;
  for (int i = 1, u, v; i <= m; ++ i) {
    cin >> u >> v;
    ++ d[u], ++ d[v];
    e[u].push_back(v);
    e[v].push_back(u);
  }
  Bfs(s, dis1); // dis1：s 出发最短路
  Bfs(t, dis3); // dis3：t 出发最短路
  D = dis1[t];
  bool se = 0, mid = 0;
  p = 2e9;
  for (int i = 1; i <= n; ++ i) {
    if (dis1[i] + dis3[i] == D) {
      ++ cnt;
      if (i != s && i != t && d[i] >= 3) {
        mid = 1;
      }
    }
    if (dis1[i] + dis3[i] == D + 1) {
      se = 1;
    }
    if (d[i] >= 3) {
      p = min(p, min(dis1[i], dis3[i]));
    }
  }
  // Case1.1：多条独立最短路
  if (cnt > D + 1) {
    return cout << 2 * D << '\n', 0;
  }
  // Case1.2：存在长度 D+1 的次短路
  if (se) {
    return cout << 2 * D + 1 << '\n', 0;
  }
  // Case2：最短路上存在中间分叉点
  if (mid) {
    return cout << 2 * D + 2 << '\n', 0;
  }
  int res = 2e9;
  // Case 3：存在 “停车点” 
  if (p < 2e9) {
    res = 2 * D + 4 * (p + 1);
  }
  // 找到 s 指向最短路上的下一个点，屏蔽这条边再跑 BFS
  int sp = -1;
  for (int v : e[s]) {
    if (dis3[v] == D - 1) {
      sp = v;
      break;
    }
  }
  fill(dis4 + 1, dis4 + n + 1, -1);
  queue<int> q;
  dis4[s] = 0;
  q.push(s);
  for (int u; !q.empty(); ) {
    u = q.front();
    q.pop();
    for (int v : e[u]) {
      if (dis4[v] != -1) {
        continue;
      }
      if (u == s && v == sp) {
        continue;
      }
      dis4[v] = dis4[u] + 1;
      q.push(v);
    }
  }
  // Case 4：绕大圈 
  if (dis4[t] != -1) {
    res = min(res, D + dis4[t]);
  }
  if (res >= 2e9) {
    cout << -1 << '\n';
  } else {
    cout << res << '\n';
  }
  return 0;
}
```

---

### 题解 2：[ARC191D] Moving Pieces on Graph 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2025-01-27 10:06
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/ugi12gu2

分类讨论题。令 $u$ 到 $v$ 的最短路长度为 $\mathrm{dis}_{u,v}$，规定一条路径 $p$ 的长度为 $|p|$，并且设 $l=\mathrm{dis}_{s,t}$。

如果图中包含多条最短路径，那么答案为 $2l$。判断方法：检查是否存在大于 $l+1$ 个结点 $u$ 满足 $\mathrm{dis}_{s,u}+\mathrm{dis}_{u,t}=l$。以下的讨论中 $s\to t$ 的最短路径唯一，不妨设为 $p$。

如果图中包含一条长度为 $l+1$ 的路径，那么答案为 $2l+1$。判断方法：检查是否存在结点 $u$ 满足 $\mathrm{dis}_{s,u}+\mathrm{dis}_{u,t}=l+1$。

如果 $p$ 上存在一个结点度数 $\ge 3$，那么答案为 $2l+2$。判断方法：检查是否存在结点 $u$ 满足 $\mathrm{dis}_{s,u}+\mathrm{dis}_{u,t}=l+2\land\mathrm{dis}_{s,u}>1\land\mathrm{dis}_{u,t}>1$**\***。以下的讨论中 $p$ 上不存在度数 $\ge 3$ 的结点。

**\***：经用户 @[wuxiyi](https://www.luogu.com.cn/user/751073) 提出，使用这种方法判断时，并不能保证 $p$ 上一定有结点度数 $\ge 3$（反例：[查看图片](https://cdn.luogu.com.cn/upload/image_hosting/iimpclnt.png)）——但是由于该方法判断出的答案均为 $2l+2$，所以并不影响算法的正确性。在此对该用户表示感谢！

现在有两种移动策略：

- 如果存在一条与 $p$ **不交**的、$s\to t$ 的路径 $p'$，答案为 $|p|+|p'_{\min}|$，其中 $p'_{\min}$ 为满足条件的、长度最短的路径。判断方法：在图中去掉 $p$ 包含的所有边，求 $\mathrm{dis}_{s,t}$ 即 $|p'_{\min}|$；
- 如果存在一个度数 $\ge 3$ 的结点 $u$，不妨设 $\mathrm{dis}_{s,u}\le\mathrm{dis}_{t,u}$ 且 $\deg_u=3$，与 $u$ 相连的 $3$ 个结点分别为 $v_1,v_2,v_3$，其中 $v_1$ 在 $s\to u$ 的最短路径上，那么可以采取如下策略（令初始时在 $s$ 的棋子为 $x$，在 $t$ 的棋子为 $y$）：
  - 将 $x$ 移动到 $v_2$，距离为 $\mathrm{dis}_{s,u}+1$；
  - 将 $y$ 移动到 $v_3$，距离为 $\mathrm{dis}_{s,u}+l+1$；
  - 将 $x$ 移动到 $t$，距离为 $\mathrm{dis}_{s,u}+l+1$；
  - 将 $y$ 移动到 $s$，距离为 $\mathrm{dis}_{s,u}+1$；
  
  故答案为 $\min\{2l+4\mathrm{dis}_{s,u}+4\}$。

将两种情况取较小值即可。

如果上述情况均不满足，那么无解。

放代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int main(){
  ios::sync_with_stdio(false);
  int n,m,s,t,c=0,r=1e9; cin>>n>>m>>s>>t,s--,t--;
  vector<vector<int> > g(n),g2(n);
  for(int i=0;i<m;i++){
    int u,v; cin>>u>>v;
    g[--u].emplace_back(--v);
    g[v].emplace_back(u);
  }
  auto bfs=[&](int s,vector<vector<int> > g){
    vector<int> d(n,-1); d[s]=0;
    queue<int> q; q.emplace(s);
    while(!q.empty()){
      int u=q.front(); q.pop();
      for(int i:g[u])
        if(d[i]<0)d[i]=d[u]+1,q.emplace(i);
    }
    return d;
  }; // BFS 求最短路
  auto d0=bfs(s,g),d1=bfs(t,g);
  for(int i=0;i<n;i++)
    if(d0[i]+d1[i]==d0[t])c++;
  if(c>d0[t]+1)cout<<(d0[t]<<1)<<endl,exit(0);
  // 存在多条最短路径
  for(int i=0;i<n;i++)
    if(d0[i]+d1[i]==d0[t]+1)
      cout<<(d0[t]<<1|1)<<endl,exit(0);
      // 存在长度为 l+1 的路径
  for(int i=0;i<n;i++)
    if(d0[i]+d1[i]==d0[t]+2&&d0[i]>1&&d1[i]>1)
      cout<<(d0[t]+1<<1)<<endl,exit(0);
      // p 上存在度数不小于 3 的结点
  for(int i=0;i<n;i++)
    if(g[i].size()>2)
      r=min(r,(d0[t]<<1)+(min(d0[i],d1[i])+1<<2));
      // 存在度数不小于 3 的结点
  for(int i=0;i<n;i++)
    for(int j:g[i])
      if(d0[i]+d1[i]!=d0[t]||d0[j]+d1[j]!=d0[t])
        g2[i].emplace_back(j);
  auto d2=bfs(s,g2);
  if(~d2[t])r=min(r,d0[t]+d2[t]);
  // 判断是否存在一条与 p 不交的路径
  cout<<(r==1e9?-1:r)<<endl;
  return 0;
}
```

---

### 题解 3：[ARC191D] Moving Pieces on Graph

- 作者：Genius_Star（UID 979266）
- 发布时间：2026-04-12 18:45
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/uydfar18

细节题，场上 WA*3 未能场切。

### 思路：

第一眼看到这题，显然要求一个最短路 $dis$ 出来。

考虑这样一种情况，我们找到最短路上的一个点 $u$，其的度数 $deg_u \ge 3$，那么除了路径上的点以外，它还有一个其它的邻接点 $v$，那么我们可以先 $s \to u \to v, t \to s, v \to u \to t$，答案是 $2dis + 2$。

否则不存在这样的点 $u$，此时最短路 $dis$ 是一条链：

- 考虑找到一条次短路 $dis'$（可以直接把最短路上点删了再跑一次最短路），此时答案是 $dis + dis'$。

- 但是可能不存在次短路或者说可以考虑另外一种策略（场上考虑不存在次短路时该怎么做时可以想到另外一种策略），就说可以找一个 $deg_u \ge 3$ 的点（不一定非要在路径上），找到它的两个不在路径上的邻接点 $x, y$，那么策略是：

- > $s \to u \to x, t \to s \to u \to y, x \to s \to t, y \to s$。
- 此时答案是 $2 dis + 4(\min(dis(s, u), dis(t, u)) + 1)$。

就算存在这样的点 $u$：

- 如果我存在一条次短路 $dis' < dis + 2$，那么答案可以取到更优 $dis' + dis$，于是再跑一遍次短路即可。

时间复杂度 $O(n)$。

理清楚了可以容易实现，但是我场上没有很理清楚，写的一坨。

### 完整代码：

```cpp
#include<bits/stdc++.h>
#define lowbit(x) x & (-x)
#define ls(k) k << 1
#define rs(k) k << 1 | 1
#define fi first
#define se second
#define ctz(x) __builtin_ctz(x)
#define popcnt(x) __builtin_popcount(x)
#define open(s1, s2) freopen(s1, "r", stdin), freopen(s2, "w", stdout);
using namespace std;
typedef __int128 __;
typedef long double lb;
typedef double db;
typedef unsigned long long ull;
typedef long long ll;
const int N = 4e5 + 10, inf = 1e9 + 10;
inline ll read(){
    ll x = 0, f = 1;
    char c = getchar();
    while(c < '0' || c > '9'){
        if(c == '-')
          f = -1;
        c = getchar();
    }
    while(c >= '0' && c <= '9'){
        x = (x << 1) + (x << 3) + (c ^ 48);
        c = getchar();
    }
    return x * f;
}
inline void write(ll x){
	if(x < 0){
		putchar('-');
		x = -x;
	}
	if(x > 9)
	  write(x / 10);
	putchar(x % 10 + '0');
}
int n, m, s, t, ans;
int pre[N], dis[N];
vector<int> E[N];
inline int du(int u){
    return (int)E[u].size();
}
inline void add(int u, int v){
    E[u].push_back(v);
    E[v].push_back(u);
}
inline void bfs(int s, int t){
    for(int i = 1; i <= (n << 1); ++i){
        dis[i] = inf; 
        pre[i] = 0;
    }
    dis[s] = 0;
    queue<int> q;
    q.push(s);
    while(!q.empty()){
        int u = q.front();
        q.pop();
        if(u == t || u == t + n)
          continue;
        // cerr << u << ' ' << dis[u] << '\n';
        // cerr << u << ' ' << op << ' ' << (op ? _dis[u] : dis[u]) << '\n';
        for(auto v : E[u]){
            if(dis[v] > dis[u] + 1 && (u <= n || (u > n && pre[u - n] != (v > n ? v - n : v)))){
                dis[v] = dis[u] + 1;
                pre[v] = u;
                q.push(v);
            }
            else if(u <= n){
                if(dis[v + n] > dis[u] + 1 && (pre[u] != v)){
                    dis[v + n] = dis[u] + 1;
                    pre[v + n] = u;
                    q.push(v + n);
                }
            }
        }
    }
}
int main(){
    n = read(), m = read(), s = read(), t = read();
    while(m--){
        int u = read(), v = read();
        add(u, v);
        add(u + n, v + n);
    }
    bfs(s, t);
    // cerr << dis[t] << ' ' << dis[t + n] << '\n';
    if(dis[t + n] <= dis[t] + 2){
        write(dis[t] + dis[t + n]);
        return 0;
    }
    if(dis[t + n] != inf)
      ans = dis[t] + dis[t + n];
    else
      ans = inf;
    bool flag = 0;
    int u = pre[t];
    while(u != s){
        flag |= (du(u) >= 3);
        u = pre[u];
    }
    if(flag)
      ans = min(ans, dis[t] + dis[t] + 2);
    else{
        int mn = inf;
        for(int u = 1; u <= n; ++u){
            if(du(u) <= 2)
              continue;
            // cerr << u << ' ' << dis[u] << '\n';
            mn = min(mn, dis[u]);
        }
        bfs(t, s);
        for(int u = 1; u <= n; ++u){
            if(du(u) <= 2)
              continue;
            mn = min(mn, dis[u]);
        }
        // cerr << dis[s] + dis[s] + 4 * (mn + 1) << '\n';
        if(mn != inf)
          ans = min(ans, dis[s] + dis[s] + 4 * (mn + 1));
    }
    if(ans >= inf)
      puts("-1");
    else
      write(ans);
    return 0;
}
```

---

### 题解 4：AT_arc191_d [ARC191D] Moving Pieces on Graph 题解

- 作者：nnn233（UID 993065）
- 发布时间：2025-03-21 13:41
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/iwwignjo

## AT_arc191_d [ARC191D] Moving Pieces on Graph 题解
>题意：给定一张无向图，两个点 $s,t$ 分别放着 $A,B$ 两个棋子。  
>每次操作可以选择一个棋子移动到相邻节点。  
>不允许棋子重合。  
>问将两个棋子由初始局面交换位置的最小操作数，需要判无解。
>
>数据范围： $2 \le N \le 2 \times 10^5$。

分类讨论题，有点水，多画图分析清楚就很简单。

看到最小操作次数首先考虑走最短路，设最短路长度为 $d$，$dis_{x,y}$ 表示 $x$ 到 $y$ 的距离。 

接下来分类讨论：
- 有多条最短路，此时答案为 $2d$。  
  判断方法：有大于 $d$ 个点 $x$ 满足 $dis_{s,x}+dis_{x,t}=d$。
![](https://cdn.luogu.com.cn/upload/image_hosting/oupnxatm.png)
- 次短路长度为 $d+1$，此时答案为 $2d+1$。  
  判断方法：存在点 $x$ 满足 $dis_{s,x}+dis_{x,t}=d+1$。
![](https://cdn.luogu.com.cn/upload/image_hosting/b7cfu5v9.png)
- 最短路上除 $s,t$ 外上有度数大于 $2$ 的节点，一棋子在此处走出最短路 $1$ 步，等待另一棋子通过后再用 $1$ 步走回来，此时答案为 $2d+2$。  
  判断方法：存在点 $x$ 满足 $dis_{s,x}+dis_{x,t}=d$ 且 度数大于 $2$ 且 $x \ne s,x \ne t$。
![](https://cdn.luogu.com.cn/upload/image_hosting/liz7aegd.png)
排除了以上三种情况，对余下两种可能取 $\min$：

- 棋子 A 走最短路，棋子 B 走与最短路完全不交的次短路，设其长度为 $dd$，答案为 $d+dd$。  
  判断方法：把最短路删掉再跑最短路。
- 两颗棋子在某一处度数大于 $2$ 的节点交换次序，设该节点为 $p$，答案为 $\min\{2d+4\times min(dis_{s,p},dis_{t,p})+4\}$。  
  判断方法：对每个可以到达 $s$ 或 $t$ 的度数大于3的点尝试更新答案。
![](https://cdn.luogu.com.cn/upload/image_hosting/mkrb5gmv.png)

碰到这种图论分类讨论的多画图。

### CODE
```cpp
//#pragma GCC optimize(3,"Ofast","inline")
#include<bits/stdc++.h>
using namespace std;
bool Mbe;
//#define int long long
#define pb emplace_back
typedef long long ll;
const int mod=1e9+7;
const int N=2e5+50;
int n,m,s,t,k,ans=1145141919,res,sum;
int a[N];
int u[N],v[N];
struct Edge{
    int v,w,nex;
}e[N<<1];
int fir[N],eCnt=1;
inline void add(int u,int v){
    e[++eCnt]=(Edge){v,0,fir[u]},fir[u]=eCnt;
}
int diss[N],dist[N],d[N],vis[N],f1;
queue<int> q;
void BFSs(int p){
    while(!q.empty())q.pop();
    for(int i=1;i<=n;i++)diss[i]=-1;
    q.push(p);diss[p]=0;
    while(!q.empty()){
        int u=q.front();
        q.pop();
        for(int i=fir[u];i;i=e[i].nex){
            if(f1&&u==s&&e[i].v==t)continue;
            if(diss[e[i].v]==-1&&!vis[e[i].v]){
                q.push(e[i].v);
                diss[e[i].v]=diss[u]+1;
            }
        }
    }
}
void BFSt(int p){
    while(!q.empty())q.pop();
    for(int i=1;i<=n;i++)dist[i]=-1;
    q.push(p);dist[p]=0;
    while(!q.empty()){
        int u=q.front();
        q.pop();
        for(int i=fir[u];i;i=e[i].nex){
            if(dist[e[i].v]==-1){
                q.push(e[i].v);
                dist[e[i].v]=dist[u]+1;
            }
        }
    }
}
bool Med;
signed main(){
    cerr<<fabs(&Med-&Mbe)/1048576.0<<"MB\n";
    //ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    #ifndef ONLINE_JUDGE
    freopen("in.in","r",stdin);
    freopen("a.out","w",stdout);
    #endif
    //freopen("AT_arc191_d.cpp.in","r",stdin);
    //freopen("AT_arc191_d.cpp.out","w",stdout);
    cin>>n>>m>>s>>t;
    for(int i=1;i<=m;i++){
        cin>>u[i]>>v[i];
        ++d[u[i]],++d[v[i]];
        add(u[i],v[i]);
        add(v[i],u[i]);
    }
    BFSs(s);
    BFSt(t);
    int res=0;
    for(int i=1;i<=n;i++)if(diss[i]+dist[i]==diss[t])res++;
    if(res>diss[t]+1){
        cout<<diss[t]*2;
        return 0;
    }
    for(int i=1;i<=n;i++){
        if(diss[i]+dist[i]==diss[t]+1){
            cout<<diss[t]*2+1;
            return 0;
        }
    }
    for(int i=1;i<=n;i++){
        if(diss[i]+dist[i]==diss[t]&&i!=s&&i!=t){
            if(d[i]>=3){
                cout<<diss[t]*2+2;
                return 0;
            }
            vis[i]=1; 
        }
    }
    int mini=0;
    for(int i=1;i<=n;i++){
        if(d[i]>=3){
            if(!mini||min(diss[i],dist[i])<min(diss[mini],dist[mini]))mini=i;
        }
    }
    if(mini)ans=min(ans,dist[s]*2+min(diss[mini],dist[mini])*4+4);
    if(diss[t]==1)f1=1;
    BFSs(s);
    if(diss[t]!=-1)ans=min(ans,diss[t]+dist[s]);
    
    if(ans==1145141919)cout<<-1;
    else cout<<ans;
    cerr<<"\n"<<clock()*1.0/CLOCKS_PER_SEC*1000<<"ms\n";
    return 0;
}
```

---

### 题解 5：题解：AT_arc191_d [ARC191D] Moving Pieces on Graph

- 作者：Loop1st（UID 766517）
- 发布时间：2026-10-14 20:29
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/rqecoxzb

首先预处理 $S$ 到 $u$，$u$ 到 $T$ 的最短路 $d_1(u),d_2(u)$。设最短路长为 $l$，若最短路不唯一则答案为 $2l$，这里一个比较方便的判定方法是，如果满足 $d_1(u)+d_2(u)=l$ 的点 $u$ 数量大于 $l$ 则最短路不唯一，无需记录最短路方案数。

最短路唯一时，考虑如果最短路（不包括 $S,T$）上有一个点的度数 $>2$，那么可以先将 $A$ 走到这个点**不在**最短路上的邻居，在动 $B$ 再把 $A$ 剩下的路走完，步数为 $2l+2$。

但是可能次短路的长度为 $l+1$，判定方法就是是否存在 $d_1(u)+d_2(u)=l+1$，此时步数为 $2l+1$。

然后剩下的情况，一定有最短路唯一且和任何其他 $S\rightarrow T$ 的路径无交。可能 $A$ 走最短路，$B$ 走了一条和最短路无交的路径，那么删去最短路后再求一次最短路得到 $l'$，步数为 $l+l'$，这一定是选两条路径中最优的情况。还有一种情况是 $A,B$ 都走最短路，那么需要走到一个中转点 $u$，不妨设 $d_1(u)\le d_2(u)$，那么首先要求 $u$ 的度数 $\ge 3$，设 $u$ 除了 $S\rightarrow u$ 最短路上的那个邻居外，还有两个邻居 $v_1,v_2$，那么先把 $A$ 走到 $v_1$，然后 $B$ 走到 $v_2$，$A$ 走到 $T$，$B$ 走到 $S$ 最优，步数为 $2l+4d_1(u)+4$。上述情况支配了所有可行解，如果原图是一条链则无解。

时间复杂度 $\mathcal{O}(n)$。

---

### 题解 6：题解：AT_arc191_d [ARC191D] Moving Pieces on Graph

- 作者：ax_by_c（UID 622711）
- 发布时间：2025-01-30 09:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/i0mdnu2p

[可能更好的阅读体验](https://www.cnblogs.com/axbyc/articles/18695080)

题意：给定一张简单无向图，一开始有两个棋子分别在 $S,T$，每次操作可以选择某个棋子并将其移动到相邻的点上，但是任意时刻两个棋子都不能相遇，求使棋子位置交换所需的最小操作次数，无解输出 -1。

下称答案为 $ans$，$S,T$ 之间最短路长度为 $d$，次短路长度为 $se$，点 $u$ 的度数为 $deg_u$。

容易想到 $ans=d+se$，但是次短路可能会直接在最短路的基础上选择一条边绕，得到 $ans=2d+2$，然而这样的方案是不合法的。换句话说，只有 $se=d$ 或 $se=d+1$ 时 $ans=d+se$ 才合法且最优。

当 $se\ge d+2$ 时，我们发现：在最短路（除 $S,T$）上选择点 $u$，那么只要 $deg_u\ge 3$，就一定存在与 $u$ 相连且不在路径上的边，在这条边上绕一下就能得到 $ans=2d+2$。

如果找不到这样的点 $u$，则最短路一定是一条链。一个显然的想法是将这条链删掉后再求一次最短路并与 $d$ 求和，但可能还有下图这种情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/hml6sqba.png)

对应方案：

将 $S$ 处的棋子移动到 $x$。

将 $T$ 处的棋子移动到 $y$。

将 $x$ 处的棋子移动到 $T$。

将 $y$ 处的棋子移动到 $S$。

这也说明，我们可以不在最短路（除 $S,T$）上选择点 $u$，只要 $deg_u\ge3$，就存在如上图所示的方案。设 $u$ 到 $S$ 距离为 $d'$，则总操作次数为 $2d+4d'+4$，当然可以调换 $S,T$ 的顺序。

于是就分讨完了，时间复杂度 $O(n)$，[整理后的代码提交记录](https://atcoder.jp/contests/arc191/submissions/62207562)。

---

### 题解 7：题解：AT_arc191_d [ARC191D] Moving Pieces on Graph

- 作者：Roy_Kafe（UID 553659）
- 发布时间：2025-01-31 11:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0hh4iacs

因为这道题掉分了，但我也学会了一个道理：与其质疑自己的实现有问题（它发生的概率其实很小，而且原因也是没理解透彻），不如好好理清一下思路（这才是大部分时候的症结）。打补丁式的做题只会让代码更难改。

首先不难想到两个棋子大概是怎么走的。感性上分为两种方式：

- $A, B$ 走两条不同的路径，在某处绕开对方；
- $A, B$ 走大体相同的路径，某个点存在分支，$A$ 为了避免相遇给 $B$ “让路”，再继续走原定路程。

不难发现所有方案都可以归类为这两种当中的一种，于是我们需要知道如何计算一种情况的最优方案。不妨设最短路径为 $P$，其长度为 $|P|$。

考虑第一种情况，我们发现这种情况其实较难计算，因为难以找到“可以绕开对方”的充要条件。就算两条路径存在不一样的点，也不能保证一定能绕开对方。如果不能理解，请参考这个 Hack 数据：

```
5 4 2 5
1 2
2 3
3 4
4 5
```

一条路径是 $2 \to 1 \to 2 \to 3 \to 4 \to 5$，另一条是 $5 \to 4 \to 3 \to 2$，可以看到前者有 $1$ 而后者没有，但这组路径仍然是不合法的。

因此我们不能按照这两种情况直接讨论。思考还有什么方式可以消除 Hack 的影响？答案正是本题精妙的地方：预先做其他分讨。

如果我们发现 $P$ 的非始末点中存在一个点度数大于 $2$，那么一定可以用让路的方法使答案不大于 $2|P| + 2$。这样就可以避免上面的 Hack 影响答案了！（这是因为此类 Hack 数据所得的方案必然不优于让路）此时可以放心枚举一条不在 $P$ 中的边，然后计算次短路，把最短路和次短路加起来，和 $2|P| + 2$ 取 $\min$ 就是答案。

如果没有这样可以让路的点呢？那么如果要走不同路径，两条路径一定完全没有交。那么把 $P$ 扣掉再跑一遍 BFS 就好了。当然也有让路的情况，这时候要先找出度数大于二、离 $S$ 或者 $T$ 最近的点，然后把路程算出来。两种情况取 $\min$ 即可。

回顾这道题，因为直接分类不容易计算，所以我们先进行更多分类讨论，给所求加上了一些限制，以此方便计算。这和文化课中的数学学科“分情况找性质”是大同小异的。

---

### 题解 8：题解：AT_arc191_d [ARC191D] Moving Pieces on Graph

- 作者：_yzm6677_（UID 804115）
- 发布时间：2026-11-10 20:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r6yv1bs1

我们考虑刻画一下最优解长什么样。

首先显然地，最短路加次短路为一种选择，即使它们之间有重合的部分，只要存在未重合的部分，我们只需要让其中一方挑一个未重合的点等一等就行了。

然后我们考虑如果当前路径上有一个三度点，就相当于一条链上某个地方多出来一个叉：

![](https://cdn.luogu.com.cn/upload/image_hosting/8bn72rso.webp)

那么我们也是挑一个棋子先到 $u$ 等一下，然后另一个棋子沿着最短路过去，这个棋子再从 $u$ 出来继续走，设最短路长度为 $d$，显然此时答案为 $2d+2$。

但是我们发现还有一种情况，既不存在次短路，三度点又在最短路外面：

![](https://cdn.luogu.com.cn/upload/image_hosting/v8z31kjc.webp)

此时我们发现也是可以的，因为外接的三度点可以让我们有两个位置暂存棋子，先让 A 走到点 $u$、B 走到点 $v$，此时中间没有障碍了 A 一路冲到目标点 $t$，B 再从 $v$ 走回 $s$，假设从 $s$ 到最近三度点的距离为 $l$，那么此时答案为 $2d+4l+4$。当然也有可能是 $t$ 那里挂着一个三度点，基本同理。

以上三种情况就是全部有解的情况了，无解的情况也就是既不存在三度点又不存在次短路，对 $s,t$ 各跑一遍单源最短路、$s$ 跑一遍单源次短路，然后上面三种的长度取最小值即可。

---

### 题解 9：Casework Problem：AT_arc191_d

- 作者：FantasySegmentTree（UID 766025）
- 发布时间：2026-10-22 21:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/945sf7ey

- [ ] Delicious Problem（分步品尝）

- [ ] Ad-hoc Problem（灵光一现）

- [ ] Instructive Problem（启发思维）

- [x] Casework Problem（分类讨论）

以上四类题目将会在题解的标题与开头标注。本题为大分讨题。

-----

设最短路长度为 $d$，$u,v$ 之间的距离为 $\mathrm{dis}_{u,v}$。以下按照次序满足，满足前面的直接退出。

- 如果有两条不同最短路，答案就是 $2d$。

- 只要最短路上面有一个 $deg \geq 3$ 的点，就可以先移到分岔上让另外一个过去再移回来。这样答案至多为 $2d+2$，因此次短路只有 $d+1$ 的有效，如果有长度为 $d+1$ 的 $s \to t$ 的路径，直接输出 $2d+1$。

- 如果最短路上没有 $deg \geq 3$ 的点，以下两种情况取最小值：
  - 取一条与原来的最短路边集无交集的路径，设其长度为 $d'$，答案为 $d+d'$；
  - 找到一个 $deg \geq 3$ 的点 $u$（前提是有），设 $u$ 在 $u \leftrightarrow s$ 的路径上的邻居为 $v$，另外两个邻居（随意）为 $x, y$。先将某一个移到 $x$，然后将另一个先移到 $y$，然后将原来的移到另一个端点，在将移到 $y$ 的移回来，可以画个图理解一下。可以算出 $\mathrm{ans}=4\min(\mathrm{dis}_{s,u}, \mathrm{dis}_{t,u})+2d+4$。

然后大分讨就结束了。其实分讨清楚了写出来是很容易的，但是我为啥 [WA 了五发](https://atcoder.jp/contests/arc191/submissions?f.Task=&f.LanguageName=&f.Status=&f.User=xmkevin) 呢？

---

### 题解 10：题解：AT_arc191_d [ARC191D] Moving Pieces on Graph

- 作者：Wei_Han（UID 658884）
- 发布时间：2026-10-19 19:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wbe8czic

> 给定一张简单联通无向图，和两个点 $S,T$，边权均为 $1$，一次操作可以让 $S$ 或 $T$ 在图上走一步，但是两个点始终不能重合，求 $S$ 和 $T$ 初始位置交换的最小操作步数。
>
> $1 \le n \le 2\times 10^5$。

分类讨论题。

如果存在两条 $d(S,T) = l$ 的路径，显然 $S,T$ 一定可以不交的岔开走，答案为 $2l$。

否则，如果最短路上存在一个多余点，我们可以让 $S$ 进去等 $T$ 过了再出来，答案为 $2l+2$。

但是其实还有更小的情况，如果存在一条长 $l+1$ 的次短路，那么答案也可以为 $2l+1$。

如果图是一条链，显然无解。除了上面的情况，还可能存在一条与原最短路无交的路径，我们把原最短路删掉再跑一遍就行了。

否则，一定存在一个点的度数为 $3$ 且不在最短路上（不算 $S,T$），我们让 $S,T$ 中离他近的一个先走到他的一个节点内等着，让另一个远的走过来走到他的另一个节点内，再让近的那个走到对应位置，再让远的那个出来也走到对应位置就行了，记这个点和 $S,T$ 中近的距离是 $d$，那么答案是 $2l + 4d + 4$。

最多只需要跑两遍最短路，复杂度 $O(n\log n)$，具体实现的时候不用另外记最短路条数，从 $S,T$ 分别跑一次最短路找是否有多个拼接点即可。

[$\text{Submission}$](https://atcoder.jp/contests/arc191/submissions/80073459)

---

### 题解 11：题解：AT_arc191_d [ARC191D] Moving Pieces on Graph

- 作者：happybob（UID 332914）
- 发布时间：2026-08-03 21:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/226xdsiq

一看就是分类讨论，令 $d$ 表示两点最短路，显然答案不小于 $2d(S,T)$，先考虑什么时候能取到。

注意到如果两个点之间最短路不唯一，那么显然可以取到。如果最短路唯一，进行进一步分类讨论。

注意到如果最短路上除 $S,T$ 外存在非二度点，那么一个人可以走到这个点后向非最短路的邻居移动一位，这样可以将答案构造到 $2d(S,T)+2$。

注意到这个答案不一定优，有可能不存在非二度点，或者存在其他策略构造到 $2d(S,T)+1$。另一个策略是找到 $S,T$ 的次短简单路径 $d'$，将答案与 $d+d'$ 取 $\min$，这个答案显然也可以取到。$d'$ 的计算方法可以求出最短路树，也可以根据最短路上没有非二度点从而将最短路上非端点都删去再跑一次求得。

还有可能是找到一个度数不小于三的点 $u$，将答案对 $2(d(S,u)+d(T,u))+4$ 取 $\min$，走法是一个人走到 $u$ 后停在一个邻居，另一个人过来停在另一个邻居，然后分别走回去。

总复杂度 $O(m)$ 或 $O(m \log n)$。

---

