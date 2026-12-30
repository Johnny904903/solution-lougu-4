# AT_abc221_f [ABC221F] Diameter set

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc221_f

## 题目描述

给定一棵有 $N$ 个顶点的树。顶点编号为 $1, 2, \ldots, N$，对于 $1 \leq i \leq N-1$，第 $i$ 条边连接顶点 $U_i$ 和顶点 $V_i$。设这棵树的直径为 $D$，请计算有多少种方法可以选择至少 $2$ 个顶点并将它们染成红色，使得任意两个被染红的顶点之间的距离都等于 $D$。请将答案对 $998244353$ 取模后输出。

其中，树上两个顶点之间的距离是指从一个顶点到另一个顶点所经过的最少边数。树的直径定义为任意两个顶点之间距离的最大值。

## 输入格式

输入以以下格式从标准输入读入。

> $N$  
> $U_1$ $V_1$  
> $U_2$ $V_2$  
> $\vdots$  
> $U_{N-1}$ $V_{N-1}$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
5
1 2
1 3
1 4
4 5
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
4
1 2
1 3
1 4
```

### 样例输出 #2

```text
4
```

## 提示

### 限制条件

- $2 \leq N \leq 2 \times 10^5$
- $1 \leq U_i, V_i \leq N$
- $U_i \neq V_i$
- 所有输入均为整数。
- 给定的图一定是一棵树。

### 样例解释 1

给定的树有 $5$ 个顶点，直径为 $3$。距离为 $3$ 的顶点对只有 $(2,5)$ 和 $(3,5)$，因此满足条件的染色方法只有 $\lbrace 2,5\rbrace$ 和 $\lbrace 3,5\rbrace$ 共 $2$ 种。注意，$\lbrace 2,3,5\rbrace$ 不满足条件，因为顶点 $2$ 和顶点 $3$ 之间的距离为 $2$。

### 样例解释 2

直径为 $2$，满足条件的染色方法有 $\lbrace 2,3\rbrace$、$\lbrace 2,4\rbrace$、$\lbrace 3,4\rbrace$、$\lbrace 2,3,4\rbrace$ 共 $4$ 种。

由 ChatGPT 4.1 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：ABC221F 解题报告

- 作者：Dream_Empty（UID 1109143）
- 发布时间：2024-03-21 18:55
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/04el702l

## 分析

前置知识：树的直径。

按照题意，可以先找到这条直径和中心，这里的直径长度指的是经过点数量（包括开头结尾）记为 $d$，而这个中心可能是在一条边上或者点上，所以要按直径分奇偶讨论。对于中心节点唯一并且奇偶性位置的证明可以分类讨论一下，或者模拟一下。

- 偶数，中心在边上：只用计算这条边连着的两个节点符合要求的数量然后乘相乘，这里符合要求指的是到中心（左边或右边的节点）距离为 $\frac{d}{2}-1$ 的点。

![image-20240321184538644](https://cdn.luogu.com.cn/upload/image_hosting/v2ad297x.png)

- 奇数，中心在点上：符合要求的点到中心的距离为 $\lfloor\frac{d}{2}\rfloor$，那么只需要找每棵子树上到根节点为 $\lfloor \frac{d}{2}\rfloor$ 的数量，然后组合一下。具体的，设一棵子树符合要求的节点数量为 $cnt$，那么贡献就是乘上 $cnt+1$，也就是取 $0$ 个到取 $cnt$ 个。统计答案把它们乘起来后还要特判一下，减去全部子树都取 $0$ 个，和只有一个节点的情况。也就是减去 $\sum cnt+1$。

    ![image-20240321184556801](https://cdn.luogu.com.cn/upload/image_hosting/b3logkvx.png)

不开 `long long` 见祖宗。

## 代码
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int mod = 998244353;
int n, maxd, l, r, tmp, cnt, ans = 1;
int fa[200005];
vector<int> g[200005];

void dfs(int x, int f, int st){//找直径
    fa[x] = f;
    if (st > maxd) maxd = st, tmp = x;
    for (int i = 0; i < g[x].size(); i++){
        int v = g[x][i];
        if (v == f) continue;
        dfs(v, x, st + 1);
    }
}

void dfs1(int x, int f, int st){//计算 cnt
    if (st == tmp) cnt++;
    for (int i = 0; i < g[x].size(); i++){
        int v = g[x][i];
        if (v == f) continue;
        dfs1(v, x, st + 1);
    }
}

int main(){
    cin >> n;
    for (int i = 1, u, v; i < n; i++){
        cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    dfs(1, 0, 1);//跑两边 dfs 找树的直径
    l = tmp, tmp = maxd = 0;
    dfs(l, 0, 1);//跑完这次 dfs maxd 就已经是直径长度了
    r = tmp;
    if (maxd % 2){//分奇偶讨论
        int x = r;
        for (int i = 1; i <= maxd / 2; i++) x = fa[x];//还原中心
        tmp = maxd / 2;//这里可以模拟一下理解
        for (int i = 0; i < g[x].size(); i++, cnt = 0){
            dfs1(g[x][i], x, 1);//求这一个子树下有多少个节点满足要求
            ans = ans * (cnt + 1) % mod;//乘法原理
        }
        dfs1(x, 0, 0);//处理 cnt 的和
        ans -= cnt + 1;//特判掉不可能的情况
    }
    else{
        int x = r;
        for (int i = 1; i <= maxd / 2 - 1; i++) x = fa[x];//还原中心（左边或右边的节点）
        tmp = maxd / 2 - 1, cnt = 0;
        dfs1(x, fa[x], 0);//这里 fa[x] 就是这条边上的另一个点
        ans = ans * cnt % mod, cnt = 0;//计算贡献
        dfs1(fa[x], x, 0);
        ans = ans * cnt % mod;
    }
    cout << ans;
    return 0;
}
```

---

### 题解 2：ABC221F 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-10 21:55
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/7o8hinm4

显然，选出的每两个点都要组成一条直径。

进一步发现，设直径点数为 $x$，如果 $x \nmid 2$，所有直径都会在中点重合，否则会在连接两个中点的边重合。简单证一下，如果有两条直径不在中点或中边重合，那么：

- 它们不可能不重合，要不然就不会成为直径了；
- 它们在除了中点和中边的地方重合，此时长的两端构成了一条新的直径。

然后考虑计数。

- 如果重合部分是点 $u$，答案为 $\prod\limits_{v, (u,v) \in E} (f_v + 1) - a - 1$，其中 $f_v$ 为 $u$ 为根时 $v$ 的子树中有多少个点与 $u$ 的距离为 $\frac{x-1}{2}$，$a$ 为整棵树中有多少个点与 $u$ 的距离为 $\frac{x-1}{2}$。大概意思就是每个点可选可不选，最后减去 $|S| \le 1$ 的 $S$。

- 如果重合部分是边 $(u,v)$，答案为 $f_u \times g_v$，其中 $f_u$ 为以 $v$ 为根时 $u$ 的子树中有多少个点到 $u$ 距离为 $\frac{x}{2} - 1$，$g_v$ 为以 $u$ 为根时 $v$ 的子树中有多少个点到 $v$ 距离为 $\frac{x}{2} - 1$。

时间复杂度 $O(n)$。

[code](https://atcoder.jp/contests/abc221/submissions/41291249)

---

### 题解 3：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：__DragonFly（UID 1295871）
- 发布时间：2026-04-20 21:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y74ne2fk

## 分析
根据题意可知，选的 $2$ 个顶点一定为叶子节点。

- 当只有一个树的中心时。设它为 $x$，此时就可以找到离 $x$ 的儿子的子树中距离为 $\frac{d-1}{2}$ 的点 $cnt$ 个，那么它就可以选 $0$ 个或选 $cnt$ 个，即 $cnt+1$ 个。那么统计出所有的 $cnt$，减去全为 $0$ 的情况和只选了 $1$ 个的情况，即
$$ \prod_{}{cnt+1}-\sum_{}{cnt}-1 $$

- 当有二个树的中心时。设它们为 $x,y$。易知，$x,y$ 相邻，找到离 $x$ 的儿子的子树中距离为 $\frac{d}{2}-1$ 的点 $cnt_1$ 个。同理找到离 $y$ 的儿子的子树中距离为 $\frac{d}{2}-1$ 的点 $cnt_2$ 个。那么 $x,y$ 的儿子子树中的点两两配对，即
$$ cnt_1 \times cnt_2 $$

## 正确代码
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 2e5 + 7, mod = 998244353;
vector <int> g[N];
int fa[N];
int n, dis, X, l, r, cnt, d;

void dfs(int cur, int fae, int sum) {
	if (sum > dis) {
		dis = sum;
		X = cur;
	}
	fa[cur] = fae;
	for (int i = 0; i < g[cur].size(); ++i) {
		int nxt = g[cur][i];
		if (nxt == fae) continue;
		dfs(nxt, cur, sum + 1);
	}
	return ;
}

void dfs2(int cur, int fae, int sum) {
	if (sum == d) {
		cnt++; // 找到了，数量+1 
	} 
	for (int i = 0; i < g[cur].size(); ++i) {
		int nxt = g[cur][i];
		if (nxt == fae) continue;
		dfs2(nxt, cur, sum + 1);
	}
	return ;
}

signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for (int i = 1; i < n; ++i) {
		int x, y;
		cin >> x >> y;
		g[x].push_back(y);
		g[y].push_back(x);
	}
	dfs(1, 0, 1); // dfs求中心 
	l = X; //存储直径起点 
	dis = 0;
	dfs(l, 0, 1);
	r = X; //存储直径终点 
	int ans;
	if (dis % 2 != 0) { // 奇数
		int x = r;
		ans = 1;
		for (int i = 1; i <= dis / 2; ++i) x = fa[x]; // 找到树的中心x 
		for (int i = 0; i < g[x].size(); ++i) { // x的儿子 
			int u = g[x][i];
			d = dis / 2 - 1;
			cnt = 0;
			dfs2(u, x, 0); // cnt的数量 
			ans = ans * (cnt + 1) % mod;
		}
		d = dis / 2;
		cnt = 0;
		dfs2(x, 0, 0); // 总个数 
		ans -= cnt + 1; 
	}
	else { // 偶数 
		int x = r;
		for (int i = 1; i <= dis / 2 - 1; ++i) x = fa[x];
		int y = fa[x];
		d = dis / 2 - 1;
		ans = 0;
		dfs2(y, x, 0);
		ans = cnt;
		cnt = 0;
		dfs2(x, y, 0);
		ans = ans * cnt % mod;
	}
	cout << ans << "\n";
	return 0;
}
```

---

### 题解 4：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：_little_duck_（UID 701767）
- 发布时间：2025-08-06 20:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vsmtnfcd

# A.AtCoder abc221_f

## 题意

给定一棵有 $N$ 个顶点的树，请求出满足以下条件的染色方案：

1. 至少选择两个节点染色

2. 任意两个被染色的点的距离都为树的直径

## 思路

可以先得出树的直径和中点，再根据直径的奇偶性分类讨论：

- 直径为偶数，中点在点上。统计具中点距离为 $\frac{D}{2}$ 的点的乘积。
- 直径为奇数，中点在边上，这样十分不利于统计。所以考虑在每条边上额外连接一个点，使直径变成 $2 \times D$，这样直径便始终为偶数（详情见下图）。这个方法对于偶数情况同样适用。最后像偶数一样统计乘积即可。

$D$ 为树的直径。
:::align{center}
![](https://cdn.luogu.com.cn/upload/image_hosting/4e4m9te5.png)
:::
## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#pragma GCC optimize("O2")
#pragma GCC optimize("O3")
#pragma GCC optimize("Ofast")
#pragma GCC target("avx,avx2,fma")

const int N = 4e5 + 10, mod = 998244353;

int n, dep[N], c, len, fa[N], num[N];
vector<int> g[N];

void dfs(int u, int f){
  fa[u] = f;
  for(int v : g[u]){
    if(v == f) continue;
    dep[v] = dep[u] + 1;
    if(dep[v] > dep[c]){
      c = v;
    }
    dfs(v, u);
  }
}

void check(int u, int f, int d){
  if(d == len / 2){
    num[u]++;
    num[u] %= mod;
  }
  for(int v : g[u]){
    if(v == f) continue;
    check(v, u, d + 1);
    num[u] += num[v];
    num[u] %= mod;
  }
}

signed main(){
  cin >> n;
  for(int i = 1; i < n; i++){
    int u, v;
    cin >> u >> v;
    int o = n + i;
    g[u].push_back(o);
    g[o].push_back(v);
    g[v].push_back(o);
    g[o].push_back(u);
  }
  dfs(1, 0);
  dep[c] = 0;
  int a = c;
  dfs(c, 0);
  len = dep[c];
  int b = c;
  for(int i = 1; i <= len / 2; i++){
    b = fa[b];
  }
  check(b, 0, 0);
  int ans = 1;
  for(int v : g[b]){
    ans *= (1 + num[v]);
    ans %= mod;
  }
  for(int v : g[b]){
    ans -= num[v];
    ans = (ans + mod) % mod;
  }
  cout << (ans - 1 + mod) % mod;
  return 0;
}
```

---

### 题解 5：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：_Missile_（UID 823340）
- 发布时间：2025-08-06 19:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vxz49ctg

## 题意
给定一个 $n$ 个节点的树，你需要将其中一些点涂色，使得任意两点之间的距离均为树的直径 $d$。求方案数对 $998244353$ 取模的结果。
## 思路
因为树的直径的中点都是交于一个点的，因此我们可以先找出树中的直径，找到中点，再统计有多少个点与它的距离为 $\frac{d}{2}$。这是对于直径长度为偶数的情况。但是如果直径长度是奇数，那么就不好找中点了。因此我们考虑在每条边之间插入一个点，这样直径长度就一定为偶数了（如果原本直径是偶数，插完后直径仍然是偶数），而直径就变成了原来的两倍。我们找到中点之后，以这个节点作为根做一遍 $dfs$，统计一个数组记录每个子树内有多少个点距离根节点为 $\frac{d}{2}$，即数组 $cnt$。不过对于根节点，每个儿子节点的子树内最多选择一个节点，否则选择的某对节点的距离就不是 $d$ 了。因此我们可以推出式子：

$$\prod_{i = 1} ^ {k} (cnt_i + 1) - \sum_{i = 1} ^ {k} cnt_i - 1$$

意思是，所有子树有 $cnt_i + 1$ 种选法，即选 $0$ 个或选 $cnt$ 个中任意一个，减去总共只选一个的情况，再减去一个也不选的情况。

[AC记录](https://atcoder.jp/contests/abc221/submissions/68248160)

## 代码
```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int N = 4e5 + 5;
const ll mod = 998244353;

int n, dis[N], ls[N], Max, op[N];
ll ans = 1;
vector<int> g[N];

void dfs(int u, int fa){
  dis[u] = dis[fa] + 1;
  ls[u] = fa;
  for(int it : g[u]){
    if(it != fa){
      dfs(it, u);
    }
  }
}

void dfs2(int u, int fa){
  for(int it : g[u]){
    if(it != fa){
      dfs2(it, u);
      op[u] += op[it];
    }
  }
}

int main(){
  ios::sync_with_stdio(false), cin.tie(0);
  cin >> n;
  for(int i = 1, u, v; i < n; i++){
    cin >> u >> v;
    g[u].push_back(n + i);
    g[n + i].push_back(u);
    g[n + i].push_back(v);
    g[v].push_back(n + i);
  }
  dis[0] = -1;
  dfs(1, 0);
  Max = 0;
  int rt1 = 0, rt2 = 0;
  for(int i = 1; i <= n * 2; i++){
    if(dis[i] > Max){
      Max = dis[i];
      rt1 = i;
    }
  }
  dfs(rt1, 0);
  Max = 0;
  for(int i = 1; i <= n * 2; i++){
    if(dis[i] > Max){
      Max = dis[i];
      rt2 = i;
    }
  }
  Max /= 2;
  for(int i = 1; i <= Max; i++){
    rt2 = ls[rt2];
  }
  dfs(rt2, 0);
  for(int i = 1; i <= n * 2; i++){
    ///ans += (dis[i] == Max);
    ///cout << dis[i] << ' ';
    op[i] = (dis[i] == Max);
  }
  dfs2(rt2, 0);
  int cnt = 0;
  for(int it : g[rt2]){
    cnt += (op[it] >= 1);
  }
  if(cnt < 2){
    cout << 0;
    return 0;
  }
  for(int it : g[rt2]){
    ans = ans * (op[it] + 1) % mod;
  }
  for(int it : g[rt2]){
    ans = (ans - op[it] + mod) % mod;
  }
  cout << ans - 1;
  return 0;
}
```

---

### 题解 6：AtCoder - abc221_f

- 作者：Chthohepta（UID 702221）
- 发布时间：2025-08-06 19:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wsynusmv

# AtCoder - abc221_f Diameter set

## 题意

给定一棵有 $N$ 个顶点的树。顶点编号为 $1, 2, \ldots, N$，对于 $1 \leq i \leq N-1$，第 $i$ 条边连接顶点 $U_i$ 和顶点 $V_i$。设这棵树的直径为 $D$，请计算有多少种方法可以选择至少 $2$ 个顶点并将它们染成红色，使得任意两个被染红的顶点之间的距离都等于 $D$。请将答案对 $998244353$ 取模后输出。


## 思路

因为树的直径会交于每一条直径的中点，所以我们可以找一条直径，然后找到它的终点。

但如果直径为奇数，中点就有两个，所以我们可以在边的中间加上一个点，可以避免直径为奇数。

对于中点的所有相邻的点，计算它们的贡献。

答案为所有子树的深度为直径的一半的点加一的值相乘减去不满足要求的部分。

## 代码

~~~Cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using ld = long double;

const int N = 4e5 + 2, mod = 998244353;
int n, u, v;
vector <int> e[N];
int q, k;

int _x, _y, mid;
int diameter;
int last[N];
int len[N];
vector <int> a;

void dfs(int u, int fa, int &s){
    len[u] = len[fa] + 1;
    last[u] = fa;
    if(len[u] > len[s]){
        s = u;
    }

    for(auto v : e[u]){
        if(v == fa){
            continue;
        }
        dfs(v, u, s);
    }
}

ll cnt[N];
ll sum, ans = 1;

void dfs1(int u, int fa){
    if(len[u] == (diameter >> 1)){
        cnt[u] ++;
    }
    for(auto v : e[u]){
        if(v == fa) continue;
        len[v] = len[u] + 1;
        dfs1(v, u);
        cnt[u] += cnt[v];
    }
}


int main(){
    ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);

    cin >> n;
    for(int i = 1; i < n; i ++){
        cin >> u >> v;
        e[u].push_back(n + i);
        e[n + i].push_back(u);
        e[v].push_back(n + i);
        e[n + i].push_back(v);
    }

    dfs(1, 0, _x);
    dfs(_x, 0, _y);
    diameter = len[_y] - 1;

    mid = _y;
    for(int i = 1; i <= (diameter >> 1); i ++){
        mid = last[mid];
    }

    len[mid] = 0;
    dfs1(mid, 0);

    for(auto v : e[mid]){
        ans = ans * (cnt[v] + 1) % mod;
        sum = (sum + cnt[v]) % mod;
    }

    cout << (ans - sum - 1 + mod) % mod;

    return 0;
}
~~~

---

### 题解 7：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：Astatinear（UID 428690）
- 发布时间：2025-07-17 08:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xrcb29uk

### [ABC221F Diameter set](https://atcoder.jp/contests/abc221/tasks/abc221_f)

什么，为什么我连树的中心是什么都不知道？？

注意到，选出来的集合中的任意两个点都能构成直径。

设直径长度为 $\text{len}$。

+ 如果直径为奇数。

  意味着，所有直径都必然会经过一个中心，而这个中心恰好是直径的中点（这显然可以通过反证法得到）。故考虑以这个点为根，对于所有儿子，找到每个儿子子树中深度为 $\frac{\text{len}+1}{2}$ 的点的个数，乘法原理乘起来即可。

+ 如果直径为偶数。

  意味着所有直径都会经过直径最中间的边（证法如上），对于最中间的边对应的 $(u,v)$，分别找到 $u,v$ 对应的子树中，深度为 $\frac{\text{len}}{2}$ 的点的个数，乘起来即可。

感觉很简单啊，我大抵是没睡醒吧。

---

### 题解 8：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：ATION001（UID 1050501）
- 发布时间：2025-03-12 13:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/v9vndzt5

分类讨论。

首先求出树的中心。

如果树的中心数量为 $1$，那么求出以树的中心直接连接的点为根的子树中**有多少个叶子节点在树的直径上**。

设 $siz_i$ 表示以 $i$ 为根的子树有多少个叶子节点在树的直径上（从树的中心开始遍历）。

假设集合 $S$ 记录的是所有与树的中心有直接边连接的点。

那么答案为（$a$ 表示树的中心，$ans$ 表示答案）：

$$
ans=(\prod_{i=1}^{|S|} siz_{S_i})-siz_a-1 \bmod 998244353
$$

即答案等于，每个子树满足要求的叶子节点的个数的乘积（$\prod_{i=1}^{|S|} siz_{S_i}$）减去，所有满足要求的叶子节点的个数（$siz_a$）减去 $1$。

对于树的中心的数量等于 $2$ 的情况（设第 $1$ 个树的中心为 $a$，第 $2$ 个树的中心为 $b$）：

显而易见，答案等于以 $a$ 为根的子树的叶子节点的个数（下文中用 $sum$ 表示）乘以以 $b$ 为根的子树的叶子节点的个数（下文中用 $tmp$）。

用公式表示为：

$$
ans=(sum\times tmp)\bmod 998244353
$$

最后需要注意的是，**需要开 `long long`**。
### 实现
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
int n,ans=1,minn=1e18,dp[200005],dp1[200005],A[200005],up[200005],dep[200005],max_dep,siz[200005];
vector<int>v[200005],st;
void dfs(int x,int fa){
	for(auto z:v[x]){
		if(z!=fa){
			dfs(z,x);
			if(dp[x]<=dp[z]+1){
				dp1[x]=dp[x];
				dp[x]=dp[z]+1;
			}else if(dp1[x]<=dp[z]+1){
				dp1[x]=dp[z]+1;
			}
		}
	}
}
void dfs_up(int x,int fa){
	for(auto z:v[x]){
		if(z!=fa){
			up[z]=up[x]+1;
			if(dp[x]==dp[z]+1){
				up[z]=max(up[z],dp1[x]+1);
			}else{
				up[z]=max(up[z],dp[x]+1);
			}
			dfs_up(z,x);
		}
	}
}
void dfs1(int x,int fa,int len){
	dep[x]=len;
	max_dep=max(max_dep,dep[x]);
	for(auto z:v[x]){
		if(z!=fa){
			dfs1(z,x,len+1);
		}
	}
}
void dfs2(int x,int fa,int dep){
	if(v[x].size()==1&&fa!=-1&&dep==max_dep){
		siz[x]=1;
		return;
	}
	for(auto z:v[x]){
		if(z!=fa){
			dfs2(z,x,dep+1);
			siz[x]+=siz[z];
		}
	}
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	A[0]=1;
	for(int i=1;i<=n;i++){
		A[i]=(A[i-1]*i)%mod,dep[i]=-1;
	}
	for(int i=1,x,y;i<n;i++){
		cin>>x>>y;
		v[x].push_back(y);
		v[y].push_back(x);
	}
	dfs(1,-1);
	dfs_up(1,-1);
	for(int i=1;i<=n;i++){
		if(max(dp[i],up[i])<minn){
			minn=max(dp[i],up[i]);
			st.clear();
			st.push_back(i);
		}else if(max(dp[i],up[i])==minn){
			st.push_back(i);
		}
	}
	if(st.size()==1){
		fill(dep,dep+n+1,-1);
		dfs1(st[0],-1,0);
		dfs2(st[0],-1,0);
		for(auto z:v[st[0]]){
			ans=(ans*(siz[z]+1))%mod;
		}
		ans=(ans-siz[st[0]]-1)%mod;
	}else{
		fill(dep,dep+n+1,-1);
		dfs1(st[0],st[1],0);
		int txt=0,tot=0;
		for(int i=1;i<=n;i++){
			txt+=(dep[i]==max_dep);
		}
		fill(dep,dep+n+1,-1);
		max_dep=0;
		dfs1(st[1],st[0],0);
		for(int i=1;i<=n;i++){
			tot+=(dep[i]==max_dep);
		}
		ans=(txt*tot)%mod;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 9：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：yr409892525（UID 1094030）
- 发布时间：2025-03-01 19:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lalssy6j

## [AT_abc221_f [ABC221F] Diameter set](https://www.luogu.com.cn/problem/AT_abc221_f)
发现选出来的数**任意**两个的距离都为 $d$，即每两个节点都组成一条直径，又知道所有直径都经过树的中心，所以选出来的集合任意一点到树的中心的距离为 $\frac{d}{2}$。           
由于 $d$ 有可能为奇数，所以我们可以在每一条边的中间加入一个节点使 $d$ 一定为偶数。             
然后就可以从树的中心开始搜索，令 $dp_i$ 代表以树的中心为根节点 $i$ 的子树有多少个距离树的中心长度为 $\frac{d}{2}$。            
则答案为 $\prod\limits_{v\in son_u} (dp_v+1)- \sum\limits_{v\in son_u} dp_v-1$，其中 $son_u$ 代表 $u$ 的所有直接连边的儿子。              
也就是 $u$ 的每个儿子都有 $dp_v+1$ 种选法，减去直选一个的和不选的就是答案。             

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6+5,inf=1e18,mod=998244353;
int n;
vector<int> op[N];
int down[N][2],up[N],son[N];
void dfs1(int u,int fa){
    for(int v:op[u]){
        if(v!=fa){
            dfs1(v,u);
            int x=down[v][0]+1;
            if(x>down[u][0]){
                down[u][1]=down[u][0];
                down[u][0]=x;
                son[u]=v;
            }else if(x>down[u][1]){
                down[u][1]=x;
            }
        }
    }
}
void dfs2(int u,int fa){
    for(int v:op[u]){
        if(v!=fa){
            if(son[u]==v){
                up[v]=max(up[u],down[u][1])+1;
            }else{
                up[v]=max(up[u],down[u][0])+1;
            }
            dfs2(v,u);
        }
    }
}
int ans=inf;
int dp[N];
int dfs3(int u,int fa,int dis){
    if(dis==ans){
        return dp[u]=1;
    }
    int ans=0;
    for(int v:op[u]){
        if(v!=fa){
            ans+=dfs3(v,u,dis+1);
        }
    }
    return dp[u]=ans;
}
signed main(){
    cin>>n;
    for(int i=1;i<n;i++){
        int u,v;
        cin>>u>>v;
        op[u].push_back(i+n);
        op[i+n].push_back(u);
        op[v].push_back(i+n);
        op[i+n].push_back(v);
    }
    dfs1(1,0);
    dfs2(1,0);
    for(int i=1;i<=n+n-1;i++){
        ans=min(ans,max(down[i][0],up[i]));
    }
    for(int i=1;i<=n+n-1;i++){
        if(max(down[i][0],up[i])==ans){
            dfs3(i,0,0);
            int sum=1,k=0;
            for(int j:op[i]){
                sum*=(dp[j]+1);
                sum%=mod;
                k+=dp[j];
            }
            cout<<((sum-k-1)%mod+mod)%mod;
            return 0;
        }
    }
	return 0;
}
```

---

### 题解 10：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：Modulus998244353（UID 684966）
- 发布时间：2024-11-04 13:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ildmak14

**解题思路**

按照题意得，任选出的两个点均为一条直径。不难发现，所有直径的中点均为相同。

则考虑中点的每个子树，按照上面的结论，不难发现每个子树中只能取一个点且此点到中点的距离为直径长度的一半（如果长度为偶数，则考虑其两端点的子树。这里直径的长度为直径上的每个点）。

贡献为：

令子树内每个满足条件的点的数为 $cnt_i$。

答案为：
$$
Ans = \begin{cases}
  \prod_{i=1}^k(cnt_i+1)-\sum_{i=1}^kcnt_i-1 & dis为奇数 \\
  \prod_{i=1}^kcnt_i & dis为偶数 \\
\end{cases}
$$
注：$k$ 为中点子树个数，直径为偶数的时候，$k=2$。$dis$ 为直径长度。

代码：

```c++
#include<bits/stdc++.h>
using namespace std;
#define pb push_back
#define pf push_front
#define m_p make_pair
#define str string
#define lowbit(x) (x&(-x))
#define fi first
#define se second
#define all(x) (x).begin(),(x).end()
#define siz(x) (int)x.size()
#define int long long
typedef pair<int,int> pi;
//typedef __int128 it;
const int Maxn=2e5+10;
const int inf=0x3f;
const int mod=998244353;
int f[Maxn];
vector<int> e[Maxn];
int st,ed;
int cnt;
int mx=1,mxd=1,d;
inline void dfs1(int u,int fa,int step){
    f[u]=fa;
    if(step>mx){
        mx=step;st=u;
    }
    for(auto v:e[u]){
        if(v==fa) continue;
        dfs1(v,u,step+1);
    }
}
inline void dfs2(int u,int fa,int step){
    f[u]=fa;
    if(step>mxd){
        mxd=step;ed=u;
    }
    for(auto v:e[u]){
        if(v==fa) continue;
        dfs2(v,u,step+1);
    }
}
inline void dfs3(int u,int fa,int step){
    if(step==d){
        cnt++;
        return ;
    }
    for(auto v:e[u]){
        if(v==fa) continue;
        dfs3(v,u,step+1);
    }
}
signed main()
{
    int n;
    scanf("%lld",&n);
    for(int i=1;i<n;i++){
        int u,v;
        scanf("%lld%lld",&u,&v);
        e[u].pb(v);e[v].pb(u);
    }
    dfs1(1,0,1);
    dfs2(st,0,1);
    // printf("%lld %lld\n",st,ed);
    // printf("%lld\n",mxd);
    if(mxd&1){
        int ans=1;
        int mid=ed;
        for(int i=1;i<=mxd/2;i++) mid=f[mid];
        d=mxd/2;
        int sum=0;
        for(auto v:e[mid]){
            dfs3(v,mid,1);
            ans=(ans*(cnt+1))%mod;
            sum=(cnt+sum)%mod;
            cnt=0;
        }
        ans=(ans-(sum+1)+mod)%mod;
        printf("%lld",ans);
    }
    else{
        int ans=1;
        int mid=ed;
        for(int i=1;i<mxd/2;i++) mid=f[mid];
        d=(mxd-1)/2;
        // printf("%lld\n",f[mid]);
        dfs3(mid,f[mid],0);
        ans=(ans*cnt)%mod;cnt=0;
        dfs3(f[mid],mid,0);
        ans=(ans*cnt)%mod;
        printf("%lld",ans);
    }
}
```

---

### 题解 11：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：红黑树（UID 413140）
- 发布时间：2024-07-19 02:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qqtbuzc0

[可能更好的阅读体验](https://rbtr.ee/abc-221-f)

## [题意](https://atcoder.jp/contests/abc221/tasks/abc221_f)
给定一颗 $n$ 个点的树，求使得顶点集合 $S$ 中任意两个顶点的距离恰好为树的直径的长度的集合个数，对 $998244353$ 取模，且 $\lvert S\rvert \geq 2$。

$2 \leq n \leq 2\times 10^5$

## 题解
首先需要知道一个性质：树的所有直径的中点重合。

但是有个小问题，如果有两个点都是中点咋办？其实可以分讨一下解决。另一种方法是在每两条边中间都加一个点，听不懂可以类比一下字符串回文，我们为了避免偶回文，会在每两个字符之间插一个其它字符。

我们可以求出这个中点，把它作为根。这样，所有直径都必然经过根。现在我们考虑计算答案。我们需要找到两个能凑成直径的点，算匹配个数。

能凑成直径的点，到根的深度是树直径的一半。因此我们可以快速计算。

于是计算每个根的直接子树里，满足要求的叶子的个数，记为 $t_i$，答案即为：

$$\left(\prod\left(t_i + 1\right)\right) - \left(\sum t_i\right) - 1$$

## 代码
```cpp
/* Please submit with C++17! It's best to use C++20 or higher version.
 * No header file and no RBLIB (https://git.rbtr.ee/root/Template).
 * By Koicy (https://koicy.ly)
 * Email n@rbtr.ee
 * I've reached the end of my fantasy.

         __    __                             __         _
   _____/ /_  / /_________  ___              / /______  (_)______  __
  / ___/ __ \/ __/ ___/ _ \/ _ \   ______   / //_/ __ \/ / ___/ / / /
 / /  / /_/ / /_/ /  /  __/  __/  /_____/  / ,< / /_/ / / /__/ /_/ /
/_/  /_.___/\__/_/   \___/\___/           /_/|_|\____/_/\___/\__, /
                               SIGN                         /___*/
#ifndef XCODE
constexpr bool _CONSOLE = false;
#else
constexpr bool _CONSOLE = true;
#endif
#define __NO_MAIN__ false
#define __ENABLE_RBLIB__ true
constexpr bool _MTS = false, SPC_MTS = false;
constexpr char EFILE[] = "";
#define FULL(arg) arg.begin(), arg.end()

// :/

signed STRUGGLING([[maybe_unused]] unsigned long TEST_NUMBER) {
  constexpr tp mod = 998244353;
  tp n = bin;
  vector<vetp> e(n * 2 + 1);
  for (tp i = 2; i <= n; ++i) {
    tp u, v; bin >> u >> v;
    e[u].push_back(n + i);
    e[n + i].push_back(v);
    e[v].push_back(n + i);
    e[n + i].push_back(u);
  }
  auto dfs = [&](auto $, tp x, tp f, tp cnt) -> pair<tp, tp> {
    tp mav = cnt, tar = x;
    for (auto& i : e[x]) {
      if (i == f) continue;
      auto ret = $($, i, x, cnt + 1);
      if (ret.first >= mav) {
        mav = ret.first;
        tar = ret.second;
      }
    }
    return make_pair(mav, tar);
  };
  tp t1 = dfs(dfs, 1, 1, 0).second;
  tp t2 = dfs(dfs, t1, t1, 0).second;
  vetp lst;
  auto foo = [&](auto $, tp x, tp f, tp tar) -> bool {
    if (x == tar) {
      lst.push_back(x);
      return true;
    }
    for (auto& i : e[x]) {
      if (i == f) continue;
      if ($($, i, x, tar)) {
        lst.push_back(x);
        return true;
      }
    }
    return false;
  };
  foo(foo, t2, t2, t1);
  tp rt = lst[lst.size() / 2];
  tp tar = 0;
  auto bar = [&](auto $, tp x, tp f, tp dep) -> pair<tp, tp> {
    tp mav = dep, cnt = 1;
    tp tgt = 1;
    for (auto& i : e[x]) {
      if (i == f) continue;
      auto ret = $($, i, x, dep + 1);
      if (ret.first > mav) {
        mav = ret.first;
        cnt = ret.second;
        tgt = ret.second + 1;
      } else if (ret.first == mav) {
        cnt += ret.second;
        tgt = tgt * (ret.second + 1) % mod;
      }
    }
    bg(x, mav, cnt);
    if (x == rt) tar += tgt - cnt - 1;
    return make_pair(mav, cnt);
  };
  bar(bar, rt, rt, 0);
  bin << tar % mod << '\n';
  return 0;
}

void MIST() {
}

// :\ */
```

---

### 题解 12：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：Fourier_WJY（UID 1309682）
- 发布时间：2024-03-22 16:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gd2989m8

本题要引入一个知识点，就是树的中心。

因为我们每一次选的集合，每两个点都构成一条直径。我们发现，如果直径上有 $k$ 个点，那么如果 $k$ 是奇数，那么所有直径都穿过这个中心，如果它为偶数，那么会有两个中心，那么这个直径会穿过两个中心之间的边。

所以，奇偶处理的方式就不同，得要进行分讨。

先放一个图：

![](https://cdn.luogu.com.cn/upload/image_hosting/yj0x1q9b.png)

奇数情况（如图二）：

- 红色的点为单个的树的中心，所有蓝色节点就是直接它的儿子。我们选两个端点作为直径的两端点，显然不能在都在同一个蓝色节点的子树内，如果两个点在同一个蓝色节点的子树内，那么，显然会有更短的方案（他们连的蓝色的点然后就连回去了）。所以，我们选的两两个点，都不能出现在同一个子树内。于是，我们可以统计每一个蓝色节点的子树内有多少个是有直径长度的一半，这样，将所有数量乘法原理在一起就好了。为什么是直径的一半呢？因为两个一半就可以拼成一个完整的直径。

偶数情况（如图一）：

- 两个蓝色的节点都是中心，他们之间有一条连边，所有的直径都会经过这条边。所以说，我们只需要统计左边（也就是中心 $1$ 的子树）和右边（中心 $2$ 的子树）。这两边里面的直径一半的个数直接相乘那就是答案，原理与奇数情况是类似的。

我们先要处理出中心，然后从中心再往外 DFS 即可。

[link](https://atcoder.jp/contests/abc221/submissions/51475690)。

---

### 题解 13：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：Clare613（UID 730276）
- 发布时间：2026-10-05 23:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uawamcgx

## 思路：
对于这道题，我们可以分情况讨论：
1. 树的直径为偶数：\
我们显然可以找到中心点，如图中的中心点就是 $3$：\
![graph.png](https://cdn.luogu.com.cn/upload/image_hosting/fciq6vip.webp)\
那么对于中心点，显然其他两端的长度一定为 $\dfrac{D}{2}$，其中 $D$ 表示总长度。而且我们可以发现，最长也就 $\dfrac{D}{2}$，不然直径长度就不是 $D$ 了。\
那么我们对于中心点，我们就可以将左边和右边长度为 $\dfrac{D}{2}$ 的数量乘起来加和。\
计算中间点的子树，计算原理就是乘法原理，公式如下，这里 $cnt_i$ 记为子树 $i$ 满足深度为 $\frac{D}{2}$ 的点数和：

$$ans=\prod(cnt_i+1)-\sum cnt_i-1$$
   
   
2. 树的直径为奇数：

   不难发现，我们给每条边之间补个虚点，不就成情况 $1$ 了吗？

   ![graph (1).png](https://cdn.luogu.com.cn/upload/image_hosting/834kgalz.webp)




## code：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int NA=5e5+5;
const int mod=998244353;
int n,m;
vector<int> g[NA];
int dep[NA],f[NA];
int st,ed,D;
int ans,cnt;
int num;
void dfs(int u,int fa){
	f[u]=fa;
	for(auto v:g[u]){
		if(v==fa) continue;
		dep[v]=dep[u]+1;
		if(dep[v]>dep[ans]){
			ans=v; 
		}
		dfs(v,u);
	}
} 
void dfs2(int u,int fa){
	dep[u]=dep[fa]+1;
	if(dep[u]-1==D/2){
		cnt++;
	}
	for(auto v:g[u]){
		if(v==fa) continue;
		dfs2(v,u);
		if(fa==0){
			ans=ans*(cnt+1)%mod;
			num=(num+cnt)%mod;
			cnt=0;
		}
	}
	if(fa==0){
		ans=(ans-num-1+mod)%mod;
	}
}
signed main(){
	cin>>n;
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		g[u].push_back(n+i);
		g[n+i].push_back(u);
		g[v].push_back(n+i);
		g[n+i].push_back(v);
	}
	dfs(1,0);
	st=ans;
	dep[st]=0;
	dfs(st,0);
	ed=ans;
	D=dep[ed];
	int m=D/2;
	int now=ans;
	while(m--){
		now=f[now];
	}
	ans=1;
	dfs2(now,0);
	cout<<ans;
	return 0;
}
```

---

### 题解 14：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：yuhong056（UID 1070026）
- 发布时间：2025-08-06 18:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wojy6eqd

# 题解：AT_abc221_f [ABC221F] Diameter set
## 题意
给定一棵树，求有多少种方案选出超过 $2$ 个点，使得所有点之间的距离都为直径的距离。
## 思路
首先，要知道树的直径的一些性质：
1. 对于任意点，离它最远的点必然是一条直径的端点。
2. 若一棵树存在多条直径，那么这些直径至少交于一点，且该点是这些直径的中点。

证明可见：[某巨佬的专栏](https://www.luogu.com.cn/article/zbu09jkr)。

因此，我们可以将其从中点“拎起来”，只要从其子树内选出一个深度为直径长度除 $2$ 的点，其两两之间的距离就正好为直径了。

因此，我们求出直径后，就可以得出其直径的中点，以其为根做 dfs 即可。

但是，当直径长度为奇数，那么他的中点就是一条边。

因此，我们将每条边中间额外添加一个点，这样直径的中点就必然在点上了。
## 代码
```cpp
#include<bits/stdc++.h>

using namespace std;

const int MAXN = 4e5 + 45, MOD = 998244353;

int n;
vector<int>e[MAXN];
int from[MAXN];
int D[MAXN];
bool vis[MAXN];
int sum[MAXN];

void dfs(int u, int fa) {
  D[u] = D[fa] + 1;
  from[u] = fa;
  for(int v : e[u]) {
    if(v == fa)continue;
    dfs(v, u);
  }
}

void dfs2(int u, int fa) {
  sum[u] = vis[u];
  for(int v : e[u]) {
    if(v == fa)continue;
    dfs2(v, u);
    sum[u] += sum[v];
  }
}

int main(){
  cin >> n;
  for(int i = 1, u, v; i < n; i++) {
    cin >> u >> v;
    int c = n + i;
    e[u].push_back(c);
    e[v].push_back(c);
    e[c].push_back(u);
    e[c].push_back(v);
  }
  n = n * 2;
  D[0] = -1;
  dfs(1, 0);
  int du = max_element(D + 1, D + 1 + n) - D;
  dfs(du, 0);
  int dv = max_element(D + 1, D + 1 + n) - D, dmid = dv, dlen = D[dv];
  for(int i = D[dv] >> 1; i--;)dmid = from[dmid];
  dfs(dmid, 0);
  for(int i = 1; i <= n; i++) {
    if(D[i] == dlen / 2) {
      vis[i] = 1;
    }
  }
  dfs2(dmid, 0);
  int ans = 1, Sum = 0;
  for(int v : e[dmid]) {
    ans = 1LL * ans * (sum[v] + 1) % MOD;
    (Sum += sum[v]) %= MOD;
  }
  cout << (ans - Sum - 1 + MOD) % MOD;
  return 0;
}
```

---

### 题解 15：题解：AT_abc221_f [ABC221F] Diameter set

- 作者：DerRichter（UID 768951）
- 发布时间：2025-08-06 18:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4cbyq1if

## 题意
给定一棵大小为 $n$ 的树，现在要选取一些点，使得这些点间的距离均为直径长度。求选取方案数。

## 思路
由直径的性质：直径具有共同的中点，我们可以从中点下手。

若直径长度为偶数，要使每个节点的距离均为直径长度 $d$，那么任意两点在以中点为根的情况下的 LCA 都应该为这个中点。且选取的点均为深度为 $\frac d 2$ 的叶子节点。

那么，设中点为 $k$，那么 $k$ 的每个儿子子树中，均只能选择一个节点。我们可以记录以 $u$ 为根的子树中满足要求的叶子节点数量 $cnt_u$，然后，统计答案时，将 $k$ 的儿子子树答案 $cnt_v + 1$ 相乘。

若直径长度为奇数，那么我们可以将树分为两部分，一部分是直径的中边的左端点，另一部分是右端点。

但是，我们也可以在每条边中间都加一个节点，这样可以令直径长度均为偶数，且不会影响答案。

注意，最后的答案需要减去 $\sum \limits_{v \in son_k} cnt_v + 1$，因为答案多出了不选和只选 1 个的情况。

:::info[代码]
```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int MAXN = 2e5 + 10, MOD = 998244353;

int n, d[MAXN << 1], pre[MAXN << 1], cnt[MAXN << 1], len;
vector<int> g[MAXN << 1];

void add_edge(int u, int v) {
  g[u].push_back(v);
  g[v].push_back(u);
}

void dfs(int u, int fa) {
  pre[u] = fa;
  for (int v : g[u]) {
    if (v == fa) continue;
    d[v] = d[u] + 1;
    dfs(v, u);
  }
}

void dfs(int u, int fa, int d) {
  cnt[u] = d == len;
  for (int v : g[u]) {
    if (v == fa) continue;
    dfs(v, u, d + 1);
    cnt[u] += cnt[v];
  }
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n;
  for (int i = 1, u, v; i < n; i++) {
    cin >> u >> v;
    add_edge(u, i + n);
    add_edge(i + n, v);
  }
  dfs(1, 0);
  int k = max_element(d + 1, d + n + 1) - d;
  d[k] = 0;
  dfs(k, 0);
  k = max_element(d + 1, d + n + 1) - d;
  len = *max_element(d + 1, d + n + 1) >> 1;
  for (int i = 1; i <= len; k = pre[k], i++);
  dfs(k, 0, 0);
  ll ans = 1;
  for (int v : g[k]) {
    (ans *= cnt[v] + 1) %= MOD;
  }
  ans = (ans - 1 + MOD) % MOD;
  for (int v : g[k]) {
    ans = (ans - cnt[v] + MOD) % MOD;
  }
  cout << ans;
  return 0;
}
```
:::

---

### 题解 16：AT_abc221_f 题解

- 作者：swordofsky（UID 1069890）
- 发布时间：2026-09-11 21:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9to34nrn

分类讨论。先算出一条直径的左右端点 $l,r$ 和长度 $d$。

直径 $d$ 为奇数（有偶数个点）时，可以算出 $cl,cr$ 表示直径中心偏左的点和中心偏右的点。

当 $cl,cr$ 子树中点与最近中心的距离 $dis=\frac{d}{2}$ 时才能贡献（多了有更大的直径，少了凑不够直径），答案只能左右配对，为子树内这样的点的个数 $cnt_{cl}\times cnt_{cr}$。

直径 $d$ 为偶数（有奇数个点）时，可以算出 $mid$ 表示直径中心。

$mid$ 的子节点（以 $mid$ 为根）在子树内选一条长度有 $\frac{d}{2}$ 的边才能贡献（原因同上），子树内节点数 $cnt_i$。答案就是这些子节点选超过两个点 $cnt$ 的乘积的总和。（我太菜了，想到这里就不会算贡献了）

若可以只选一条边或空集，方案数为 $\prod_{i\in g_{mid}}(cnt_i+1)$，其中 $cnt_i+1$ 表示选这条边贡献 $cnt_i$，不选则为 $1$。

最后减去只选一条边和空集的方案数 $ans=\prod_{i\in g_{mid}}(cnt_i+1)-1-\sum_{i\in g_{mid}}cnt_i$。

最后放上字符数 $1314$ 的代码，但愿我能和 OI $1314$ 呜~

但愿人长久，千里共婵娟。

:::info[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
const int N=2e5+5,M=998244353;
ll n,x,y,ans,l,r,mid,cl,cr,c[N];
vector<ll>g[N];
void dfs(ll x,ll ls,ll d,ll &t){
    if(d>=ans){
        ans=d;
        t=x;
    }
    for(int i:g[x]){
        if(i==ls) continue;
        dfs(i,x,d+1,t);
    }
}
void fdm(ll x,ll ls,ll d){
    if(x==r) c[x]=1;
    for(int i:g[x]){
        if(i==ls) continue;
        fdm(i,x,d+1);
        c[x]|=c[i];
    }
    if(!c[x]) return;
    if(ans%2){
        if(d==ans/2) cl=x;
        if(d==ans/2+1) cr=x;
    }else if(d==ans/2) mid=x;
}
void run(ll x,ll ls,ll d){
    c[x]=0;
    if(d==ans/2) c[x]=1;
    for(int i:g[x]){
        if(i==ls) continue;
        run(i,x,d+1);
        c[x]+=c[i];
    }
}
int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<n;i++){
        cin>>x>>y;
        g[x].push_back(y);
        g[y].push_back(x);
    }
    dfs(1,0,0,l);
    dfs(l,0,0,r);
    fdm(l,0,0);
    if(ans%2){
        run(cl,cr,0);
        run(cr,cl,0);
        cout<<c[cl]*c[cr]%M;
        return 0;
    }
    ll sum=1,cnt=1;
    run(mid,0,0);
    for(int i:g[mid]){
        sum=(sum+c[i])%M;
        cnt=cnt*(c[i]+1)%M;
    }
    cout<<(cnt-sum+M)%M;
    return 0;
} 
```
:::

---

