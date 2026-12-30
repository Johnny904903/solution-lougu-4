# AT_abc222_e [ABC222E] Red and Blue Tree

- 难度：提高+/省选−（difficulty=4）
- 标签：背包 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc222_e

## 题目描述

给定一棵有 $N$ 个顶点的树，以及一个长度为 $M$ 的数列 $A=(A_1,\ldots,A_M)$，还有一个整数 $K$。  
树的顶点编号为 $1$ 到 $N$，第 $i$ 条边连接顶点 $U_i$ 和 $V_i$。

现在要将这棵树的 $N-1$ 条边分别涂成红色或蓝色。这样的涂色方法共有 $2^{N-1}$ 种。请计算其中有多少种涂色方法满足如下条件，并将答案对 $998244353$ 取模输出。

条件：  
最开始，将棋子放在顶点 $A_1$。对于 $i=1,\ldots,M-1$，依次将棋子从顶点 $A_i$ 沿最短路径移动到顶点 $A_{i+1}$。在所有这些操作完成后，设经过红色边的总次数为 $R$，经过蓝色边的总次数为 $B$，则要求 $R-B=K$。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $M$ $K$  
> $A_1$ $A_2$ $\ldots$ $A_M$  
> $U_1$ $V_1$  
> $\vdots$  
> $U_{N-1}$ $V_{N-1}$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 5 0
2 3 2 1 4
1 2
2 3
3 4
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
3 10 10000
1 2 1 2 1 2 2 1 1 2
1 2
1 3
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10 2 -1
1 10
1 2
2 3
3 4
4 5
5 6
6 7
7 8
8 9
9 10
```

### 样例输出 #3

```text
126
```

### 样例输入 #4

```text
5 8 -1
1 4 1 4 2 1 3 5
1 2
4 1
3 1
1 5
```

### 样例输出 #4

```text
2
```

## 提示

## 限制条件

- $2\leq N\leq 1000$
- $2\leq M\leq 100$
- $|K|\leq 10^5$
- $1\leq A_i\leq N$
- $1\leq U_i,V_i\leq N$
- 给定的图一定是一棵树
- 输入中的所有值均为整数

## 样例解释 1

将第 $1$、$3$ 条边涂成红色，第 $2$ 条边涂成蓝色时，
- 从顶点 $2$ 移动到顶点 $3$ 时，经过红色边 $0$ 次，蓝色边 $1$ 次
- 从顶点 $3$ 移动到顶点 $2$ 时，经过红色边 $0$ 次，蓝色边 $1$ 次
- 从顶点 $2$ 移动到顶点 $1$ 时，经过红色边 $1$ 次，蓝色边 $0$ 次
- 从顶点 $1$ 移动到顶点 $4$ 时，经过红色边 $2$ 次，蓝色边 $1$ 次

总共经过红色边 $3$ 次，蓝色边 $3$ 次，因此满足条件。  
![](https://img.atcoder.jp/ghi/f9b2b199fb6eedaca02e15ff556b72b1.png)  
除此之外，将第 $1$、$3$ 条边涂成蓝色，第 $2$ 条边涂成红色时也满足条件，除此之外没有其他满足条件的涂色方法，因此答案为 $2$。

## 样例解释 2

也有可能不存在满足条件的涂色方法。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：zhoujiazheng1（UID 1107799）
- 发布时间：2026-04-21 21:55
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/1xuwkcgz

[**洛谷 题目传送门**](https://www.luogu.com.cn/problem/AT_abc222_e)  
[**atcoder 题目传送门**](https://atcoder.jp/contests/abc222/tasks/abc222_e?lang=en)

# 题意

有一棵 $n$ 个节点的树和 $n-1$ 条边~~这不 fei 话~~，还有一个长度为 $m$ 的序列 $a$，按照 $a$ 中的节点的顺序来访问树上的节点。给 $n-1$ 条边染色 蓝色 或 红色，求访问途中经过的 蓝色边的数量 $-$ 红色边的数量
 $=k$ 的染色方案数。

# 思路

如果直接写一个搜索，枚举每一条边的颜色，那么还需要判断它的可行性。但是这样子会 TLE。怎么办呢？

在判断可行性的时候，可以发现：因为搜的是树，而且 $a$ 序列也是固定的，所以每一条边在访问途中的经过次数都是固定的。想出这个，就大概可以想明白了。若一条边的出现次数为 $num$，则如果给这条边染蓝色，蓝色边的数量就加 $num$，否则红色边的数量就加 $num$。所以，可以先预处理出所有边的出现次数，然后枚举每一条边的颜色，计算红色边和蓝色边的数量即可，最后判断然后记录答案。~~但依然很慢~~

很明显，后面这一陀使用搜索，看每个边染 蓝色 或 红色，而且这个搜索是可以用动态规划来优化的。

- 状态：$dp_{i,j}$ 表示选到第 $i$ 条边，红色边出现次数为 $j$ 的方案数
- 转移：$dp_{i,j}=dp_{i-1,j}+dp_{i-1,j-num_i}$ 其中 $num_i$ 表示 $i$ 的出现次数。等式右边的前者表示染 蓝色，后者表示染 红色。

我们要输出什么呢？
> 设红色数量为 $x$，则蓝色边数量为 $sum-x$ 其中 $sum$ 表示所有边出现次数之和。  
> $x-(sum-x)=k\Rightarrow 2x=k+sum\Rightarrow x=\frac{k+sum}{2}$。

所以，输出 $dp_{n-1,\frac{k+sum}{2}}$ 就行了。

但是！！！！当 $k+sum$ 是奇数时，当然直接输出 $0$，而且当 $sum<k$ 时绝对不可能有差值为 $k$ 的方案，也直接输出 $0$。

时间复杂度：动态规划的时间为 $O(n\times |k|)$（不算预处理）。  
空间复杂度：动态规划的空间为 $O(n\times |k|)$（不算预处理）。

# 代码

```cpp
#include<bits/stdc++.h>

using namespace std;

const int N = 1e3 + 5, M = 1e2 + 5, V = 2e5 + 5, MOD = 998244353;

int n, m, k, sum;
int a[M], num[N];
int dp[N][V];
vector<pair<int, int>> adj[N];

bool dfs(int u, int fa, int ed){ // DFS 求解每条边的出现次数
  if(u == ed){
    return 1;
  }
  bool res = 0;
  for(pair<int, int> v : adj[u]){
    if(v.first != fa){
      bool flag = dfs(v.first, u, ed);
      num[v.second] += flag;
      res |= flag;
    }
  }
  return res;
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> m >> k;
  for(int i = 1; i <= m; i++){
    cin >> a[i];
  }
  for(int i = 1, u, v; i < n; i++){
    cin >> u >> v;
    adj[u].push_back({v, i});
    adj[v].push_back({u, i});
  }
  for(int i = 1; i < m; i++){
    dfs(a[i], 0, a[i + 1]);
  }
  for(int i = 1; i < n; i++){
    sum += num[i]; // 计算 sum
  }
  if((sum + k) % 2 || sum < k){ // 特判
    cout << 0;
    return 0;
  }
  dp[0][0] = 1; // dp
  for(int i = 1; i < n; i++){
    for(int j = 0; j < V; j++){
      dp[i][j] = ((j >= num[i] ? dp[i - 1][j - num[i]] : 0) + dp[i - 1][j]) % MOD;
    }
  }
  cout << dp[n - 1][(k + sum) / 2];
  return 0;
}Final.
```

---

### 题解 2：AT_abc222_e [ABC222E] Red and Blue Tree 题解

- 作者：_zzzzzzy_（UID 715244）
- 发布时间：2023-03-18 14:00
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/hc4q7uv0

# 思路
显然我们可以通过各种手段计算出来每一个边被遍历过的个数，然后我们可以对个数求一个和，先特判掉不合法的情况，就是边的个数小于 $k$ 个数和总和和 $k$ 不同奇同偶的情况，因为 $\frac{sum+k}{2}$ 是红边的个数，问题就转化成了一个简单的背包问题，就是在边的选择个数里面选一些让他的总和等于红边的个数，然后输出 $dp[\text{红边的个数}]$ 就行了。

# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=100050,mod=998244353;
vector<int>e[maxn];
int a[maxn],dp[maxn],c[maxn];
map<pair<int,int>,int>mp;
bool dfs(int S,int f,int T){
	if(S==T)return 1;
	for(int v:e[S]){
		if(v!=f){
			if(dfs(v,S,T)){
				c[mp[{S,v}]]++;
				return 1;
			}
		}
	}
	return 0;
}
signed main(){
	int n,m,k,sum=0;
	cin>>n>>m>>k;
	for(int i=1;i<=m;i++){cin>>a[i];}
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		e[u].push_back(v);
		e[v].push_back(u);
		mp[{u,v}]=mp[{v,u}]=i;
	}
	for(int i=2;i<=m;i++)dfs(a[i-1],0,a[i]);
	for(int i=1;i<n;i++)sum+=c[i];
	if((sum+k)%2==1||sum<k)return cout<<0,0;
	sum=(sum+k)/2;
	dp[0]=1;
	for(int i=1;i<n;i++){
		for(int j=sum;j>=c[i];j--){
			dp[j]=(dp[j]+dp[j-c[i]])%mod;
		}
	}
	cout<<dp[sum];
	return 0;
}
```

---

### 题解 3：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：whisper_free_Evil（UID 1443420）
- 发布时间：2026-05-13 20:50
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/hg6etzwk

# [原题](https://atcoder.jp/contests/abc222/tasks/abc222_e)

## 题意
给定一棵树和点的移动序列，给每条边染成红或蓝，求全程红边经过次数减蓝边经过次数等于 $k$ 的染色方案数，结果对 $998244353$ 取模。

## 思路

题目给的是一棵树，而树有个特点，任意两个点之间只有唯一一条路径可以走。

因为只能走固定唯一路径，要算出每条边在所有移动过程里被经过多少次，只能逐个找出相邻两个点的行走路线，所以可以想到用 dfs 遍历路径统计每条边的经过次数。

把所有移动走过的边总次数记作 $sum$，能直接看出红边次数加蓝边次数就是总次数，也就是 $r + b = sum$。

题目要求 $r - b = k$，把两个式子放在一起推一下，就能算出需要凑出的红边次数 $r = \dfrac{sum + k}{2}$。

如果 $sum + k$ 是奇数，或者算出来的数是负数，说明没有任何涂色方式能满足条件，直接输出 $0$ 就可以。

每条边只有两种选择，染红就把它的经过次数算进红边总数，染蓝就不算。

这种每条东西选或者不选的模型，很自然就能想到用 $01$ 背包来做。

把每条边的经过次数当作物品，凑出刚好需要的红边总次数，背包统计出来的方案数就是最终答案。

## 时空复杂度
时间复杂度：$O(n \times m + n \times sum)$

空间复杂度：$O(n + sum)$

## 代码
```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int N = 1e3 + 3, M = 111, MOD = 998244353, K = 1e5 + 5;

struct Edge {
  int id, u;
};

int n, m, k, a[M], dp[K], v[N], cnt[N], sum;
vector<Edge> g[N];

bool dfs(int u, int fa, int x) {                     // 找 u 到 x 的路径，统计边经过次数
  if (u == x) return 1;                              // 到达终点
  for (Edge &v : g[u]) {
    if (v.u != fa && dfs(v.u, u, x)) {
      sum++, cnt[v.id]++;                            // 总次数 + 1，当前边次数 + 1
      return 1;
    }
  }
  return 0;
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> m >> k;
  for (int i = 1; i <= m; i++) cin >> a[i];
  for (int i = 1, u, v; i < n; i++) {
    cin >> u >> v;
    g[u].push_back({i, v}), g[v].push_back({i, u});
  }
  for (int i = 1; i < m; i++) {
    dfs(a[i], 0, a[i + 1]);                           // 遍历每段路径，统计边次数
  }
  dp[0] = 1;                                          // 背包初始化：0次红边方案为1
  for (int i = 1; i < n; i++) {
    for (int j = sum; j >= cnt[i]; j--) {             // 降维版本肯定是要倒序啦
      dp[j] = (dp[j] + dp[j - cnt[i]]) % MOD;         // 转移
    }
  }
  // 不合法输出 0，合法输出对应方案数
  cout << ((sum + k) % 2 || sum + k < 0 ? 0 : dp[(sum + k) / 2]);
  return 0;
}
```

---

### 题解 4：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：Misty_Post（UID 755789）
- 发布时间：2025-05-11 19:29
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vr1g542x

# 思路

显然可以先用 $O(n^2)$ 求出每一条边经过的次数。

然后，我们可以用一个动态规划来解决该问题。

设 $f[i][j]$ 的意思为现在在决策第 $i$ 条边，$R$ 和 $B$ 的差值为 $j$ 的方案数。

转移就不难看出了，分情况讨论即可。

因为 $j$ 有可能出现负数，所以要强制加上一个常数处理。

为了保证空间无忧，把第一维滚动掉就可以了。

# code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const ll mod=998244353;
const ll N=1000000;
ll n,m,k,a[N],num[N],zt;
ll f[2][600001];
struct Edge{
    ll v,id;
};
vector<Edge>g[N];
void adde(ll x,ll y,ll id){
    g[x].push_back({y,id});
    g[y].push_back({x,id});
}
void dfs(ll x,ll zd,ll fa){
    if(x==zd||zt){
        zt=1;
        return;
    }
    for(auto e:g[x]){
        ll v=e.v,id=e.id;
        if(v!=fa){
            dfs(v,zd,x);
            if(zt){
                num[id]++;
                return;
            }
        }
    }
}
int main(){
    cin>>n>>m>>k;
    for(int i=1;i<=m;i++){
        cin>>a[i];
    }
    for(int i=1;i<n;i++){
        ll x,y;
        cin>>x>>y;
        adde(x,y,i);
    }
    ll st=a[1];
    for(int i=2;i<=m;i++){
        zt=0;
        dfs(st,a[i],0);
        st=a[i];
    }
    ll summ=0;
    for(int i=1;i<n;i++){
        summ+=num[i];
    }
    ll R=summ;
    memset(f,0,sizeof(f));
    f[0][R]=1;
    for(int i=1;i<n;i++){
        int cc=i%2,pre=(i-1)%2;
        memset(f[cc],0,sizeof(f[cc]));
        for(ll j=0;j<=2*summ;j++){
            if(f[pre][j]){
                if(j>=num[i]){
                    f[cc][j-num[i]]=(f[cc][j-num[i]]+f[pre][j])%mod;
                }
                if(j+num[i]<=2*summ){
                    f[cc][j+num[i]]=(f[cc][j+num[i]]+f[pre][j])%mod;
                }
            }
        }
    }
    cout<<f[(n-1)%2][R+k]%mod<<endl;
    return 0;
}
```

---

### 题解 5：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：GCSG01（UID 1032267）
- 发布时间：2025-07-09 10:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r8nhfeze

思维训练写的，稍加改动。
### 题意

给你一棵 $\text{\color{#FF0000}{Red}\color{#0000FF}{Blue}}$ 树，一个移动的顺序与整数 $k$，你可以将树边涂成 $\text{\color{#FF0000}{Red} \color{#000000}{or} \color{#0000FF}{Blue}}$，求满足移动过程中(沿最短路径)经过的红边数量 $-$ 蓝边数量恰好是 $K$。

### 思路

由于路径固定，先求出每条边被经过的次数，问题转化为将 $n-1$ 个数分成两堆，使得其中一堆比另一堆多 $K$ 的方案数。设总和为 $S$，则要使蓝边的那堆为 $(S-K)/2$。

显然这是一个背包，直接做就行，记得取模。

---

### 题解 6：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：#SUSPENDED#（UID 840824）
- 发布时间：2026-07-29 10:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/magpiqtt

## 题解：AT_abc222_e [ABC222E] Red and Blue Tree

卡常打法好。

----------
### 1. 解题思路
首先，我们可以处理出，每一条边都会被经过多少次，用 BFS 或者 DFS 都是可行的。

我们把会经过的每一个边经过多少次计算出来，设为 $c_i$。如果这条边选择红色，就是答案加上 $c_i$；选择蓝色，就是答案减去 $c_i$。

考虑动态规划。

$f_{i,j}$ 表示前 $i$ 条边，凑出答案为 $j$ 的方案数。我们不难想到状态转移：
$$
f_{i,j}=f_{i-1,j+c_i}+f_{i-1,j-c_i}
$$

但是注意有坑点，用这个转移方程推样例也能发现，$f_{i,j}$ 的转移时可能从 $f_{i-1,j-c_i}$ 来的。而 $j-c_i$ 有可能是负数，所以需要加上一个偏移量。

时间复杂度是 $O(nk)$，能跑过。

----------
### 2. 空间优化
我们计算一下空间，是 $O(nk)$，有亿点大。我们看一下状态转移，每个 $i$ 都会从 $i-1$，转移过来，不难想到滚动数组。

----------
### 3. 代码实现

```cpp
#include <bits/stdc++.h>
using namespace std;
// #define int long long
#define pii pair<int, int>
const int maxn = 1e3 + 10;
const int maxk = 2e5 + 10;
const int P = 998244353;
int n, m, k, c[maxn], a[maxn], fa[maxn], vis[maxn], f[2][maxk << 1];
vector<int> g[maxn];
map<pii, int> mp;
signed main() {
    ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
    cin >> n >> m >> k;
    for (int i = 1; i <= m; i++) cin >> a[i];
    for (int i = 1; i < n; i++) {
        int u, v; cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
        mp[{u, v}] = mp[{v, u}] = i;
    }
    for (int i = 1; i < m; i++) {
        memset(fa, 0, sizeof(fa));
        memset(vis, 0, sizeof(vis));
        // a[i] -> a[i + 1]
        fa[a[i]] = -1;
        queue<int> que;
        que.push(a[i]);
        vis[a[i]] = 1;
        while (!que.empty()) {
            int u = que.front(); que.pop();
            if (u == a[i + 1]) break;
            for (auto v : g[u]) {
                if (vis[v]) continue;
                fa[v] = u;
                vis[v] = 1;
                que.push(v);
            }
        }
        int cur = a[i + 1];
        while (fa[cur] != -1) {
            c[mp[{cur, fa[cur]}]]++;
            cur = fa[cur];
        }
    }
    f[0][0 + maxk] = 1;
    for (register int i = 1; i < n; i++) {
        for (register int j = -maxk; j <= maxk; j++) f[1][j + maxk] = (f[0][j - c[i] + maxk] + f[0][j + c[i] + maxk]) % P;
        for (register int j = -maxk; j <= maxk; j++) f[0][j + maxk] = f[1][j + maxk];
    }
    cout << f[1][k + maxk] << "\n";
    return 0;
}
```

[提交记录](https://atcoder.jp/contests/abc222/submissions/77929476)

---

### 题解 7：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：Beacon_wolf（UID 690669）
- 发布时间：2026-05-29 22:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8895saom

设第 $i$ 条边在整个移动过程中被经过的总次数为 $c_i$。

设这棵树所有边在移动过程中被经过的总次数为 $S$，则显然有：

$$S = \sum_{i=1}^{N-1} c_i$$

根据定义，无论怎么染色，每一条边被走过的次数是固定不变的，因此红蓝边被走过的总次数之和必然等于 $S$：


$$R + B = S$$

结合题目给出的条件方程：

$$R - B = K$$

我们将两式相加，可以消去 $B$，得到关于 $R$ 的一元方程：

$$2R = S + K \implies R = \frac{S + K}{2}$$

由此可知，要找到满足条件的染色方案，$R$ 必须是一个非负整数，且 $S + K$ 是偶数，解出来的 $R$ 也必须满足 $R \leq S$。

然后则问题可以转化为：从 $N-1$ 条边中挑选出一个边的集合涂成红色，使得这些红边的 $c_i$ 之和恰好等于 $R$。

这就可以用背包 dp 了。

首先用 bfs 求出 $c_i$。

定义 $dp_s$ 表示当前挑选的红边总经过次数恰好为 $s$ 的染色方案数。

初始时 $dp_0 = 1$，其余 $dp_s = 0$。

遍历每一条边 $i \in [1, N-1]$，若该边的 $c_i > 0$，则它作为一个容量为 $c_i$ 的物品投入背包。从大到小逆序遍历容量 $s$：

$$dp_s = \sum_{j \in \{0, c_i\}} dp_{s - j}$$

若某条边在棋子移动过程中完全没有被经过（$c_i = 0$），它无论被染成红色还是蓝色，对 $R$ 和 $B$ 的数值都没有任何贡献。设这类边的数量为 $zero$，则根据乘法原理，这 $zero$ 条边每条都有 $2$ 种染色选择（红或蓝），因此最终求出的 $dp_R$ 需要乘 $2^{zero}$。

[AC Code](https://atcoder.jp/contests/abc222/submissions/76205743)

---

### 题解 8：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：SolRise（UID 1038207）
- 发布时间：2025-07-11 16:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ggb92f9n

# 思路
将进过的路径看成一条链，利用链长和题目给出的 $K$ 就可以推出涂红与蓝色的数量。然后我们发现这是一道 01 背包问题，最多 $N$ 个物品，重量就是经过的次数，求重量之和恰好为涂红数量的方案数。
# 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1001,M=101,K=1e5+1,mod=998244353;
int a[K],c[K],dp[K<<2];
vector<int>e[K];
map<pair<int,int>,int>mp;
bool dfs(int x,int f,int t)
{
	if(x==t)
		return 1;
	for(int v:e[x])
		if(v!=f)
			if(dfs(v,x,t))
			{
				c[mp[make_pair(x,v)]]++;
				c[mp[make_pair(x,v)]]%=mod;
				return 1;
			}
	return 0;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int n,m,k;
	cin>>n>>m>>k;
	for(int i=1;i<=m;i++)
		cin>>a[i];
	for(int i=1;i<n;i++)
	{
		int u,v;
		cin>>u>>v;
		e[u].push_back(v);
		e[v].push_back(u);
		mp[make_pair(u,v)]=mp[make_pair(v,u)]=i;
	}
	for(int i=1;i<m;i++)
		dfs(a[i],-1,a[i+1]);
	int sum=0;
	for(int i=1;i<n;i++)
		sum=(sum+c[i])%mod;
	if((sum+k)&1||sum<k)
	{
		cout<<0;
		return 0;
	}
	(sum+=k)/=2;//求涂红数量
	dp[0]=1;
	for(int i=1;i<n;i++)
		for(int j=sum;j>=c[i];j--)
			(dp[j]+=dp[j-c[i]])%=mod;
	cout<<dp[sum];
	return 0;
}
```
马蜂不好见谅

---

### 题解 9：AT-ABC222-E题解

- 作者：Endline（UID 401052）
- 发布时间：2023-07-22 11:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tdrebvad

# AT-ABC222-E题解

## 重链剖分+差分+背包dp

显然，对于一个树上两点间路径问题，立刻可以想到树剖。

题目询问每条边经过多少次，将边的信息放在它所连接的下层（儿子节点）上，我们可以利用差分维护区间修改，然后把树剖后每个节点的权值传回树的节点。

那么问题就转化成了给定一个数组 $w_i$，对于每一个位置 $i$ 我们可以选定一个权值 $0/1$，求使得原数组 $\sum\limits_{i=1}^nw_i=k$ 的选择方案数。

这显然是一个背包问题，设 $dp_{i,j}$ 表示选择到了第 $i$ 个物品，总和为 $j$ 的方案数，转移方程：

$$
dp_{i,j} = dp_{i-1,j-w_i}+dp_{i-1,j+w_i}
$$

注意到转移时第一维 $i$ 仅跟 $i-1$ 有关，可以用滚动数组优化空间，而答案的 $k$ 有可能为负数，我们可以将值域整体加上 $100000$，使其全部成为正数，就可以用数组存下来啦。

代码实现如下：

```cpp
#include<bits/stdc++.h>
#define MAXN 1002
#define MAXM 102
#define ls(x) x<<1
#define rs(x) x<<1|1
using namespace std;
const int mod=998244353;
int n,m,k,cnt,tot;
int a[MAXM],head[MAXN],dep[MAXN],siz[MAXN],son[MAXN],fa[MAXN],top[MAXN],dfn[MAXN];
int d[MAXN],w[MAXN],dp[2][200002];
struct edge
{
    int to,nxt;
}e[MAXN<<1];
inline void addedge(int u,int v)
{
    e[++cnt]={v,head[u]};
    head[u]=cnt;
    return;
}
void dfs1(int u)
{
    siz[u]=1;
    for(int i=head[u];i;i=e[i].nxt)
    {
        int v=e[i].to;
        if(v==fa[u])continue;
        fa[v]=u;
        dep[v]=dep[u]+1;
        dfs1(v);
        siz[u]+=siz[v];
        if(siz[v]>siz[son[u]])son[u]=v;
    }
    return;
}
void dfs2(int u,int topn)
{
    top[u]=topn;
    dfn[u]=++tot;
    if(son[u])dfs2(son[u],topn);
    for(int i=head[u];i;i=e[i].nxt)
    {
        int v=e[i].to;
        if(v==fa[u]||v==son[u])continue;
        dfs2(v,v);
    }
    return;
}
inline void update(int u,int v)
{
    while(top[u]!=top[v])
    {
        if(dep[top[u]]<dep[top[v]])swap(u,v);
        d[dfn[top[u]]]++;d[dfn[u]+1]--;
        u=fa[top[u]];
    }
    if(dep[u]>dep[v])swap(u,v);
    d[dfn[u]+1]++;d[dfn[v]+1]--;
    return;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    cin>>n>>m>>k;
    for(int i=1;i<=m;i++)
        cin>>a[i];
    for(int i=1,u,v;i<n;i++)
    {
        cin>>u>>v;
        addedge(u,v);addedge(v,u);
    }
    dep[1]=1;
    dfs1(1);dfs2(1,1);
    for(int i=1;i<m;i++)
        update(a[i],a[i+1]);
    for(int i=2;i<=n;i++)
        d[i]=d[i-1]+d[i];
    for(int i=1;i<=n;i++)
        w[i]=d[dfn[i]];
    dp[1][100000]=1;
    for(int i=2;i<=n;i++)
        for(int j=w[i];j<=200000-w[i];j++)
            dp[i&1][j]=(dp[(i&1)^1][j-w[i]]+dp[(i&1)^1][j+w[i]])%mod;
    printf("%d\n",dp[n&1][100000+k]);
    return 0;
}
```

---

### 题解 10：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：Owenzjg（UID 515971）
- 发布时间：2026-10-25 20:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/js3m6h5z

首先，对于每一条边覆盖几次，完全可以用树上差分解决，所以现在的问题就是，我们知道一些形如 $\{-3,3\}$、$\{-2,2\}$ 之类的组，我们可以选择其中一个，最后想要凑出来 $k$，有几种方案。

考虑到两个数不好处理，其实我们可以想象成所有都默认选第一个，然后 01 背包选第二个。当然沿着这个思想可以继续形式化一下，令贡献的正数是 $x$，总边权是 $s$，则负数是 $s-x$，那么因为 $x-(s-x)=k$，所以 $x=\frac{k+s}{2}$，然后直接 01 背包做就好了。

注意一些细节，比如判断 $x$ 是否可达之类的。

参考代码：

```cpp
#include <bits/stdc++.h>
using namespace std;

const int maxn = 1e3+10;
const int maxm = 100+10;
const int mod = 998244353;

int a[maxm];
int n,m,k;

vector <int> g[maxn];
void addedge(int x,int y){
    g[x].push_back(y);
    g[y].push_back(x);
}
namespace lca{
    int f[maxn][15];
    int dep[maxn];
    void dfs(int u,int fa){
        dep[u]=dep[fa]+1;
        f[u][0]=fa;
        for(int i=1;i<=13;i++) f[u][i]=f[f[u][i-1]][i-1];
        for(auto v:g[u]){
            if(v==fa) continue;
            dfs(v,u);
        }
    }
    void init(){dfs(1,0);}
    int query(int x,int y){
        if(dep[x] < dep[y]) swap(x,y);
        for(int i=13;i>=0;i--){
            if(dep[f[x][i]] >= dep[y]) x=f[x][i];
        }
        if(x==y) return x;
        for(int i=13;i>=0;i--){
            if(f[x][i] != f[y][i]){
                x=f[x][i];
                y=f[y][i];
            }
        }
        return f[x][0];
    }
}

struct Treediff{
    int f[maxn];
    int gw[maxn];
    void update(int x,int y){
        int z=lca::query(x,y);
        f[x]++;
        f[y]++;
        f[z]-=2;
    }
    void dfs(int u,int fa){
        for(auto v:g[u]){
            if(v==fa) continue;
            dfs(v,u);
            f[u]+=f[v];
            gw[v]=f[v];
        }
    }
    int init(){
        dfs(1,0);
        int cnt=0;
        for(int i=1;i<=n;i++) cnt+=gw[i];
        return cnt;
    } 
    int query(int x){return gw[x];}
}diff;


const int maxv = 100000;
int f[2*maxv+10];

bool check(int s,int k){
    if((s+k)&1 || (s+k)<0 ||  (k>s)) return false;
    return true;
}


int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n>>m>>k;
    for(int i=1;i<=m;i++) cin>>a[i];
    for(int i=1;i<n;i++){
        int x,y;cin>>x>>y;
        addedge(x,y);
    }
    lca::init();

    for(int i=1;i<m;i++){
        diff.update(a[i],a[i+1]);
    }

    int s=diff.init();
    if(!check(s,k)){
        cout<<0;
        return 0;
    }
    int x=(s+k)/2;
    

    f[0]=1;
    for(int i=2;i<=n;i++){
        int w=diff.query(i);
        for(int j=x;j>=w;j--){
            f[j]=(f[j]+f[j-w])%mod;
        }
    }
    cout<<f[x];
    return 0;
}
```

本文使用 ChatGPT 辅助检查错别字并规范 Markdown、LaTeX 排版。

---

### 题解 11：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：_miss_（UID 579309）
- 发布时间：2025-03-10 16:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/27r6icjf

## 题意

给出一棵 $N$ 个结点的树，以及一个长度为 $N$ 的顶点序列 $A$ 和整数 $K$。我们把树上所有边染成红色或蓝色（总染色方法有 $2^{N-1}$ 种)，对于每一种染色方案，如果沿着 $A_i$ 到 $A_{i+1}$ 的最短路径走，红边走过次数记作 $R$，蓝边走过次数记作 $B$，要求满足 $R-B=K$。

我们的目标是求满足条件的染色方法数。

## 问题转化

对于树上的每一条边 $e$，令它在走所有相邻 $A_i$ 至 $A_{i+1}$ 的最短路径中的出现次数为 $c_e$。

考虑两种染色的贡献。如果染成红色则边 $e$ 贡献 $+c_e$，若染成蓝色则贡献 $-c_e$。所以总贡献就是

$$
\sum_{e=1}^{N-1}x_e\,c_e
$$

其中 $x_e\in\{+1,-1\}$。要求

$$
\sum_{e=1}^{N-1}x_e\,c_e=K
$$

由于不同边的染色独立，答案即为所有 ${x_e}$ 方案数（共 $2^{N-1}$ 种）中满足上述等式的方案数。

## 思路

设 $S$ 为所有边中 $c_e>0$ 的 $c_e$ 之和，此外若某条边从未被经过则 $c_e=0$，其贡献固定为 $0$，算答案时需乘上一个因子 $2$（仍能任意染色）。
因此，将边分为两类：

- 非零边（$c_e>0$）：设个数为 $P$。我们需要从这些边中选取正负号，使得 $\sum_{i=1}^{P}x_i\,c_i=K$。
- 零边（$c_e=0$）：设个数为 $Z$。它们无论如何染色均不影响总贡献 $K$；总方法数额外乘 $2^Z$ 即可。

针对非零边，考虑动态规划。
令 $dp1_s=$ 经过某些边赋值后能得到贡献和为 $s$ 的方案数，我们需要计算 $dp1_K$。

由于各个边的贡献都是 $c$ 或 $-c$，若将所有贡献平移一个偏移量 $S$（使下标非负），则 $s\in[0,2S]$，（原来的和在 $[-S,S]$）。初始状态：$dp1_S=1$。

转移时对每个非零边 $c_e$，

$$
dp2_{s+c
}=dp2_{s+c}+dp1_s,dp2_{s-c}=dp2_{s-c}+dp1_s
$$

最后答案即为 $dp1_{K+S}\times2^Z$。
注意取模 $998244353$。

## Code

```cpp
#include <bits/stdc++.h>
#define pii pair<int,int>
#define fi first
#define se second
#define ll long long
using namespace std;
const int N=100010,mod=998244353;
int n,m,k,a[N];
ll ans;
vector<int> g[N];
vector<pii> e;
ll qpow(ll a,ll b){
	ll res=1;
	while(b){
		if(b&1) res=res*a%mod;
		a=a*a%mod;
		b>>=1; 
	}
	return res;
} 
ll en(int u,int v){
	return ((ll)u<<32) | v;
}
//求s到t的路径 
vector<pii> dfs(int s,int t){
	vector<int> fa(n+1,-1);
	vector<bool> vis(n+1,0);
	queue<int> q;
	q.push(s);
	vis[s]=1;
	while(!q.empty()){
		int u=q.front();
		q.pop();
		if(u==t) break;
		for(int v : g[u]){
			if(!vis[v]){
				vis[v]=1;
				fa[v]=u;
				q.push(v);
			}
		}
	}
	vector<pii> path;
	int cur=t;
	while(cur!=s){
		int p=fa[cur];
		int u=min(p,cur),v=max(p,cur);
		path.push_back({u,v});
		cur=p;
	}
	reverse(path.begin(),path.end());
	return path;
}
unordered_map<ll,int> mp;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>k;
	for(int i=0;i<m;++i)
		cin>>a[i];
	for(int i=1;i<n;++i){
		int u,v;
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
		e.push_back({min(u,v),max(u,v)});
	}
	//对每条边统计被经过次数 c_e
	for(int i=0;i<m-1;++i){
		int s=a[i],t=a[i+1];
		vector<pii> path=dfs(s,t);
		for(auto j : path){
			ll key=en(j.fi,j.se);
			mp[key]++;
		}
	}
	//分离非零边与零边 
	vector<int> cnt;
	int cnt1=0;
	for(auto i : e){
		ll key=en(i.fi,i.se);
		int t=mp.count(key) ? mp[key] : 0;
		if(t==0) cnt1++;
		else cnt.push_back(t);
	}
	//令总和偏移 S=sum(非零边的c_e) 
	int S=0;
	for(int c : cnt) S+=c;
	int sz=2*S+1;
	vector<ll> dp1(sz,0),dp2(sz,0);
	dp1[S]=1;
	for(int c : cnt){
		fill(dp2.begin(),dp2.end(),0);
		for(int s=0;s<sz;++s){
			if(dp1[s]){
				int add=s+c;//染红色：贡献+c 
				int sub=s-c;//染蓝色：贡献-c 
				if(add<sz)
					dp2[add]=(dp2[add]+dp1[s])%mod;
				if(sub>=0)
					dp2[sub]=(dp2[sub]+dp1[s])%mod;
			}
		}
		dp1=dp2;
	}
	//统计答案 
	int p=k+S;
	if(p>=0 && p<sz) ans=dp1[p];
	ans=ans*qpow(2,cnt1)%mod;
	cout<<ans;
	return 0;
}
```

---

### 题解 12：题解：AT_abc222_e [ABC222E] Red and Blue Tree

- 作者：ben090302（UID 609092）
- 发布时间：2024-10-28 17:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s7bdrf9q

我们考虑处理出每条边被经过的次数，可以树上差分但是我没写过正好试试。树剖套差分差不多应该也行但是没那么好写吧，有点牛刀了我觉得，~~于是我写了个树剖求 LCA~~。

然后每条边的贡献就是被经过次数或其相反数。

然后后半段加一个偏移就是一个很典的 dp，大致是 01 背包的变体吧，把可选可不选换成选正还是选负，但是这种变体没有那么好的拓扑序了，只能滚动数组了。

```
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1005;
const int mod=998244353;
int n,m,k;

int a[N];
vector<int> e[N];
int fa[N],dep[N],siz[N],son[N],dfn[N];
int top[N];
void dfs1(int u,int f){
    fa[u]=f,dep[u]=dep[f]+1;
    siz[u]=1;
    for(int v:e[u]){
        if(v!=f){
            dfs1(v,u);
            siz[u]+=siz[v];
            if(siz[v]>siz[son[u]]) son[u]=v;
        }
    }
}
void dfs2(int u,int tp){
    top[u]=tp;
    if(son[u]) dfs2(son[u],tp);
    for(int v:e[u]){
        if(v!=fa[u] and v!=son[u]){
            dfs2(v,v);
        }
    }
}
int LCA(int u,int v){
    while(top[u]!=top[v]){
        if(dep[top[u]]<dep[top[v]]) swap(u,v);
        u=fa[top[u]];
    }
    return dep[u]>dep[v]?v:u;
}

int d[N];
int w[N];
int cnt;

void dfs(int u){
    for(int v:e[u]){
        if(v!=fa[u]){
            dfs(v);
            d[u]+=d[v];  
        }
    }
    if(u!=1 and d[u]!=0) w[++cnt]=d[u];
}
int dp[2 ][200005];
const int W=100000;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>n>>m>>k;
    for(int i=1;i<=m;i++) cin>>a[i];
    for(int i=1;i<n;i++){
        int u,v;
        cin>>u>>v;
        e[u].push_back(v);
        e[v].push_back(u);
    }
    dfs1(1,0);
    dfs2(1,1);
    for(int i=1;i<m;i++){
        d[a[i]]++,d[a[i+1]]++,d[LCA(a[i],a[i+1])]-=2;
    }
    dfs(1);
    dp[0][W]=1;
    for(int i=1;i<n;i++) {
        for(int j=0;j<=W*2;j++){
            dp[i&1][j]=0;
            if(j-w[i]>=0)  dp[i&1][j]+=dp[i&1^1][j-w[i]];
            if(j+w[i]<=W*2)dp[i&1][j]+=dp[i&1^1][j+w[i]];
            dp[i&1][j]%=mod;
        }
    }
    cout<<dp[(n-1)&1][k+W];
}   
```

---

### 题解 13：ABC222E

- 作者：freeO3（UID 674901）
- 发布时间：2022-10-27 09:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/anwy1v2m

首先用树链剖分预处理出每一条边走过的次数 $d_i$。

然后设 $f_i$ 是两组物体的差是 $x$ 的时候有多少种方案。

初始条件：$f_{\sum_{i=1}^{n-1} d_i} = 1$，一开始将所有的物品都放在一个组里。

然后进行 DP。如果现在要将在第一组里的 $i$ 物品放到第二组，那么容易发现状态是 $f_{j-2\times d_i}$。也就是 $f_j = f_j + f_{j - 2\times d_i}$。

由于有越界的问题，然而又懒得写平衡树，所以采用了别人转移到自己的方法，也就是 $f_j = f_j + f_{j + 2\times d_i}$，$j$ 从 $0$ 枚举即可。

[AC](https://atcoder.jp/contests/abc222/submissions/35989398)

---

