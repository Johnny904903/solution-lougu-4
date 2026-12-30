# AT_abc199_d [ABC199D] RGB Coloring 2

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc199_d

## 题目描述

有一个包含 $N$ 个顶点和 $M$ 条边的简单无向图。顶点编号为 $1$ 到 $N$，边编号为 $1$ 到 $M$。  
第 $i$ 条边连接顶点 $A_i$ 和顶点 $B_i$。  
请计算有多少种方法可以用红色、绿色、蓝色这三种颜色中的任意一种对每个顶点进行染色，并且满足以下条件：

- 直接通过一条边相连的两个顶点必须被染成不同的颜色。

注意，即使有的颜色没有被使用也没有关系。

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$  
> $A_1$ $B_1$  
> $A_2$ $B_2$  
> $A_3$ $B_3$  
> $\hspace{15pt}\ \vdots$  
> $A_M$ $B_M$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3 3
1 2
2 3
3 1
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
3 0
```

### 样例输出 #2

```text
27
```

### 样例输入 #3

```text
4 6
1 2
2 3
3 4
2 4
1 3
1 4
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
20 0
```

### 样例输出 #4

```text
3486784401
```

## 提示

## 限制条件

- $1 \leq N \leq 20$
- $0 \leq M \leq \frac{N(N-1)}{2}$
- $1 \leq A_i \leq N$
- $1 \leq B_i \leq N$
- 给定的图是简单图（不包含重边和自环）

## 样例解释 1

将顶点 $1, 2, 3$ 的颜色分别记为 $c_1, c_2, c_3$，用 `R`、`G`、`B` 分别表示红色、绿色、蓝色，则满足条件的染色方法有以下 $6$ 种：

- $c_1c_2c_3 = $ `RGB`
- $c_1c_2c_3 = $ `RBG`
- $c_1c_2c_3 = $ `GRB`
- $c_1c_2c_3 = $ `GBR`
- $c_1c_2c_3 = $ `BRG`
- $c_1c_2c_3 = $ `BGR`

## 样例解释 2

由于没有边，因此每个顶点的颜色可以自由选择。

## 样例解释 3

有些情况下不存在满足条件的染色方法。

## 样例解释 4

答案可能超过 $32$ 位有符号整数的范围。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：AT_abc199_d题解

- 作者：suzhikz（UID 800499）
- 发布时间：2023-10-20 23:04
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/q3h1ehzv

## 前言：
这题是学校模拟赛出的题，开始的时候没有头绪，后来在讲评之后也是恍然大悟了。临近 noip，写篇题解希望 rp++，预祝大家考的都会。
## 思路：
这题一看数据量就知道肯定是爆搜或者状压了，但是显然不满足无后效性（还是我太蒻了？），所以直接写爆搜。将图分为几个连通互相没有边的图，分开处理，最后答案相乘即可。
## 易错
爆搜相信大家都会，我在下面写一些易错点：
1. 这个图不一定是树，当图中有环时，需要标记，否则答案就会加两遍（or 更多），样例一就是这种情况。
2. 一个点的颜色需要先与父亲判断，重复就要跳过，否则计算量过大，喜提 TLE。
3. 记得开 long long，否则样例 4 就可以卡掉。
## code
```cpp
#include<iostream>
#include<cmath>
#include<iomanip>
#include<cstdio>
#include<string>
#include<deque>
#include<stack>
#include<queue>
#include<vector>
#include<stdio.h>
//#include<map>
#include<string.h>
#include<time.h>
#include<stdlib.h>
#include<bitset>
using namespace std;
int n,m;
vector<int> w[25];//图
long long ans[25],tot;//答案
bool vis[25];//是否搜过
int huan[25][25];//有没有环
int c[25];
int work(int x,int fa){
	int an=0;
	vis[x]=1;
	if(c[x]){//重复搜到肯定是因为有环。
		huan[x][fa]=1;//这个环肯定包括这个点和他的两个儿子，一个儿子搜过了，只需要再特判另一个即可。
		return c[x]!=c[fa];
	}
	for(int i=1;i<=3;i++){
		if(i==c[fa])continue;//易错点2。
		c[x]=i;
		int book=1;
		memset(huan[x],0,sizeof(huan[x])); //初始化也是易错。
		for(int j=0;j<w[x].size();j++){
			int v=w[x][j];
			if(!huan[x][v])book*=work(v,x);//没有环或环还没搜。
		}
		c[x]=0;
		an+=book;
	}
	return an;
}
int main(){
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int u,v;
		cin>>u>>v;
		w[u].push_back(v);
		w[v].push_back(u);
	}
	for(int i=1;i<=n;i++){
		if(!vis[i]){
			vis[i]=1;
			ans[++tot]=work(i,0);
		}
	}
	for(int i=2;i<=tot;i++)ans[i]*=ans[i-1];
	cout<<ans[tot];
	return 0;
}
```

---

### 题解 2：题解：AT_abc199_d [ABC199D] RGB Coloring 2

- 作者：kgai（UID 1843790）
- 发布时间：2026-04-11 16:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4xnpvtza

注意到 $1\le N\le 20$，能卡得数据范围如此小的也只有**状压 DP** 和 **DFS** 了，而这题肯定是用 DFS。

考虑 DFS 在本题中的意义。可以想到 DFS 序就是染色顺序。

但是题目中不是一棵树，是图啊！没关系，我们依然用 DFS 的遍历方式找到 DFS 序，再按照这个顺序进行染色。我们用一个 `int color[]` 数组来存染的颜色。特别地，$0$ 代表没有染色。

这样，我们就可以一个点一个点地染色啦！对于每个点，根据所有已经染过色的相邻顶点的颜色，得出所有能染的颜色。然后，依次染上所有能够染的颜色，并在每个颜色的基础上继续染色，就可以了！

那么刚刚尝试染色的过程又该怎么实现呢？对啦，当然又是 DFS 啦！

整理一下，这题就是**两个 DFS** 啦！第一个 DFS，确定染色顺序，第二个 DFS，尝试所有染色的方法。这样，就能 AC 本题了！

……吗？

注意到，图不一定是连通的。所以，我们需要对每个连通分量都进行上面的两遍 DFS。

代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=22;
vector<int>e[N];
bool vis[N];

vector<int>dfsOrder;
void getDfsOrder(int s){
	dfsOrder.push_back(s);
	vis[s] = 1;
	for(int v : e[s])
		if(!vis[v])
			getDfsOrder(v);
}

int color[N];//染的色
int getAns(int idx){
	if(idx == dfsOrder.size()) return 1;//染完了
	int res = 0, s = dfsOrder[idx];
	bool canpaint[4] = {0, 1, 1, 1};
	for(int bef : e[s])
		if(color[bef]){//已经染过色
			//去除不能染的颜色
			canpaint[color[bef]] = false;
		}
	for(int i=1; i<=3; i++)
		if(canpaint[i]){
			color[s] = i;
			res += getAns(idx+1);//按 dfs 序继续染色
			color[s] = 0;//莫忘回溯
		}
	return res;
}
signed main()
{
	int n, m;
	cin >>n >>m;
	for(int i=1; i<=m; i++){
		int a, b;
		cin >>a >>b;
		e[a].push_back(b);
		e[b].push_back(a);
	}
	int ans = 1;
	for(int i=1; i<=n; i++)
		if(!vis[i]){//属于一个新的连通分量
			dfsOrder.clear();//清空数组勿忘
			getDfsOrder(i);
			
			ans *= getAns(0);
		}
	cout <<ans <<endl;
	return 0;
}
```

---

### 题解 3：题解：AT_abc199_d [ABC199D] RGB Coloring 2

- 作者：Claire0918（UID 660816）
- 发布时间：2024-08-21 15:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0ooe2tvx

容易想到暴搜染色，但容易误以为时间复杂度为 $\mathcal{O}(3^n)$，无法通过。

实际上，对于一个大小为 $k$ 的连通块，其时间复杂度为 $\mathcal{O}(3 \times 2^{k - 1})$，所以总时间复杂度近似 $\mathcal{O}(2^n)$，可以稳定通过。

搜索时将每个连通块分开后暴力即可。

Code：
```cpp
#include<bits/stdc++.h>
#define mem(a, v) memset(a, v, sizeof(a));

using namespace std;

const int maxn = 20 + 10;

struct{
    int v, nex;
} edge[maxn * maxn];

int n, m;
long long res = 1, now;
int colour[maxn];
bool vis[maxn];
int head[maxn], top = 0;
vector<int> buf;

inline void add(int u, int v){
    edge[++top].v = v;
    edge[top].nex = head[u];
    head[u] = top;
}

inline void dfs1(int u){
    buf.push_back(u);
    vis[u] = true;
    for (int i = head[u]; i; i = edge[i].nex){
        const int v = edge[i].v;
        if (!vis[v]){
            dfs1(v);
        }
    }
}

inline void dfs2(int pos){
    if (pos == buf.size()){
        now++;
        return;
    }
    bool flag[4] = {0};
    const int u = buf[pos];
    for (int i = head[u]; i; i = edge[i].nex){
        const int v = edge[i].v;
        flag[colour[v]] = true;
    }
    for (int i = 1; i <= 3; i++){
        if (!flag[i]){
            colour[u] = i;
            dfs2(pos + 1);
            colour[u] = 0;
        }
    }
}

int main(){
    scanf("%d %d", &n, &m);
    for (int i = 1; i <= m; i++){
        int u, v;
        scanf("%d %d", &u, &v);
        add(u, v);
        add(v, u);
    }
    for (int i = 1; i <= n; i++){
        if (!vis[i]){
            buf.clear();
            dfs1(i);
            now = 0;
            dfs2(0);
            res *= now;
        }
    }
    printf("%lld", res);

return 0;
}
```

---

### 题解 4：AT_abc199_d 题解

- 作者：_Gabriel_（UID 941502）
- 发布时间：2024-02-08 17:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2nx0ksrx

### 思路

因为 $n$ 很小，可以考虑 `dfs` 暴力涂色。

直接枚举的复杂度为 $O(3^n)$，不能通过。

我们可以将图拆分为多个连通分块，单独计算每个分块的方案数，最终结果即为所有分块的方案数之积。

代码便是两个 `dfs` 函数，一个用于拆分连通块，一个用于计算分块的方案数。

### 代码


```c++
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
const int INF = 0x3f3f3f3f;
const ll mod = 1e9 + 7;
const int N = 2e5 + 10;
vector<int> G[30];
int vis[N], c[N];
int cnt;
vector<int> a;

void dfs1(int u) {
    a.push_back(u);
    vis[u] = 1;
    for (int v : G[u]) {
        if (vis[v]) continue;
        dfs1(v);
    }
}

void dfs2(int u) {
    if (u == a.size()) {
        cnt++;
        return;
    }
    int x = a[u];
    int flag[4] = {0};
    for (auto v : G[x]) flag[c[v]] = 1;
    for (int i = 1; i <= 3; i++) {
        if (flag[i]) continue;
        c[x] = i;
        dfs2(u + 1);
        c[x] = 0;
    }
}

int main() {
    int n, m;
    cin >> n >> m;
    while (m--) {
        int u, v;
        cin >> u >> v;
        G[u].push_back(v);
        G[v].push_back(u);
    }
    ll ans = 1;
    for (int i = 1; i <= n; i++) {
        if (vis[i]) continue;
        a.clear();
		dfs1(i);
        cnt = 0;
		dfs2(0);
        ans = ans * cnt;
    }
    cout << ans;
    return 0;
}
```

---

### 题解 5：[ABC199D] RGB Coloring 2 题解

- 作者：StayAlone（UID 409236）
- 发布时间：2023-05-20 16:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u2uacp2d

## 题意

给定一个 $N$ 个点 $M$ 条边的简单无向图，要求给每个点染色，共有三种颜色，问最终满足对于任意一条边，其两端节点颜色不同的染色方案数。

## 思路

考虑 dfs 暴力染色。对于一个点数为 $x$ 的联通块，从某一个点开始，这个点以外的每个点最多两种染色方式，所以时间复杂度为 $\mathcal O(3\times 2^{x-1})$。

那如果他给你 $0$ 条边的图，总时间复杂度就炸成了 $\mathcal O(3^n)$。所以自然想到，对于每一个独立的点，无需 dfs，因为它们可以任意染色。若有 $p$ 个独立的点，答案就是其余的点的染色方案乘上 $3^p$。

因此，只需要精美地实现一下，仅枚举有必要的点和有必要的颜色，时间复杂度最劣应该是 $\mathcal O(2^{\frac{n}{2}}\times 3^{\frac{n}{2}})=\mathcal O(6^{\frac{n}{2}})$。这样的数据是 $N$ 个点 $\frac{N}{2}$ 条边，每个联通块大小均为 $2$。

[AC record](https://atcoder.jp/contests/abc199/submissions/41531632)

```cpp
int n, m, vis[MAXN], col[MAXN], ord[MAXN], wt[MAXN], idx; vector <int> lnk[MAXN];
ll ans, tms = 1;

il void add(const int &x, const int &y) {
	lnk[x].eb(y); lnk[y].eb(x);
}

il bool check() {
	rep1(i, 1, n) {
		for (auto v : lnk[i]) if (!vis[v] && !vis[i] && col[v] == col[i]) return false;
	} return true;
}

il bool clt() {
	rep1(i, 1, n) if (!col[i] && !vis[i]) return false;
	return true;
}

il void dfs(int step) {
	if (step > idx) return ans += check(), void();
	int p = ord[step];
	if (vis[p]) return dfs(step + 1);
	for (auto v : lnk[p]) if (col[v]) {
		rep1(i, 1, 3) if (i ^ col[v]) col[p] = i, dfs(step + 1), col[p] = 0;
		return;
	}
	rep1(i, 1, 3) col[p] = i, dfs(step + 1), col[p] = 0;
}

il void pre(int x) {
	wt[x] = 1; ord[++idx] = x;
	for (auto v : lnk[x]) if (!vis[v] && !wt[v]) pre(v);
}
 
int main() {
	read(n, m);
	rep1(i, 1, m) add(read(), read());
	rep1(i, 1, n) if (!lnk[i].size()) tms *= 3, vis[i] = 1;
	rep1(i, 1, n) if (!wt[i] && !vis[i]) pre(i);
	dfs(1); printf("%lld\n", tms * ans);
	rout;
}
```

---

### 题解 6：ABC199D题解

- 作者：黑部奈叶香（UID 714821）
- 发布时间：2022-12-12 21:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1ll58luk

观察到 $ n $ 很小，考虑暴力涂色。

首先如果暴力枚举 $ 3^n $ 种颜色显然是难以通过的。

但观察到如果某个点的颜色确定了，那么和这个点相连的分量的所有点都最多只有两种颜色的取值。

因此可以找出图的所有连通分量，然后分别处理所有连通块，随便选一个点作为起点，枚举这个点的颜色，然后枚举所有方案即可，对于每个连通块这么做的时间复杂度是 $ 3 \times 2^{n-1} $，可以接受。

总时间复杂度 $ \mathcal{O}(3 \times 2^{n-1}) $，可以通过。

代码：

```cpp
#import <bits/stdc++.h>
using namespace std;
#define int long long
int n,m,s,l;
int ans[30];
vector<int>q[30];
int ts[30][30];
int v[30];
int c[30];
int doing(int x,int fa)
{
    if(c[x])
    {
        ts[x][fa]=1;
        return c[x]!=c[fa];
    }
    v[x]=1;
    int ans=0,now;
    for(int i=1;i<=3;i++)
    if(i!=c[fa])
    {
        c[x]=i;
        now=1;
        memset(ts[x],0,sizeof(ts[x]));
        for(int j=0;j<q[x].size();j++)
        if(!ts[x][q[x][j]])
        now*=doing(q[x][j],x);
        ans+=now;
    }
    c[x]=0;
    return ans;
}
main()
{
    cin>>n>>m;
    while(m--)
    {
        scanf("%d %d",&s,&l);
        q[s].push_back(l);
        q[l].push_back(s);
    }
    s=0;
    for(int i=1;i<=n;i++)
    if(!v[i])
    ans[++s]=doing(i,0);
    for(int i=2;i<=n;i++)
    ans[i]*=ans[i-1];
    cout<<ans[s];
}
```

---

### 题解 7：AT_abc199_d [ABC199D] RGB Coloring 2 题解

- 作者：sherry_lover（UID 686281）
- 发布时间：2024-11-03 22:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cc47ot6f

# AT_abc199_d [ABC199D] RGB Coloring 2 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc199_d)

## 思路

如果直接暴力枚举，复杂度是 $O(n^3)$ 的，考虑优化。

注意到如果一条边上的一个端点已经被染过色，则另一个端点只要枚举两种状态。所以我们对每个连通块单独拎出来枚举一遍，每个连通块第一个点枚举 $3$ 种颜色，其他点枚举 $2$ 中颜色，复杂度 $O(3 \times 2^{n-1})$。

容易发现，当 $m=0$ 时，整个算法将退化到 $O(3^n)$，依旧不能通过。

可以省去第一个枚举 $3$ 种颜色，直接从第二个枚举 $2$ 种颜色，最后答案乘三即可。时间复杂度还是 $O(2^n)$ 级别的。

代码就不贴了。

---

