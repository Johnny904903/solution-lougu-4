# CF51E Pentagon

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：10000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF51E

## 题目描述

根据 Berland 总统发布的最新命令，该国的每座城市都必须拥有自己的国防部大楼（他们自己的五角大楼）。大都市 Berbourg 也不例外。这座城市共有 $n$ 个路口，其中一些成对通过双向公路连接。全市共有 $m$ 条公路，任意一对路口之间最多只有一条公路。

目前正在讨论为 Berbourg 选择五角大楼的地址。已经决定，五角大楼应覆盖由公路连接成环的五个不同路口。为了建造五角大楼，将沿着这些公路建造特殊的围墙（带高压铁丝网等）。因此，在该城市中建造五角大楼的可能方式数就等于由路口和公路组成的不同长度为 5 的环的数量。

你的任务是输出在 Berbourg 建造五角大楼的方案数。只接受高效的解法。请务必在最大测试数据上测试你的代码。

## 输入格式

第一行包含两个整数 $n$ 和 $m$（$1 \leq n \leq 700; 0 \leq m \leq \frac{n \cdot (n-1)}{2}$），$n$ 表示路口数，$m$ 表示公路数。接下来 $m$ 行，每行描述一条公路，每条公路由两个整数 $a_{i}, b_{i}$（$1 \leq a_{i}, b_{i} \leq n; a_{i} \neq b_{i}$）表示，$a_{i}$ 和 $b_{i}$ 之间有一条双向公路。路口编号从 1 到 $n$。不保证任意两个路口之间通过公路都能到达。

## 输出格式

输出一个整数，表示所需的方案数。请不要在 C++ 中使用 %lld 格式符输入输出 64 位整数。推荐使用 cout（也可以用 %I64d）。

## 样例

### 样例输入 #1

```text
5 5
1 2
2 3
3 4
4 5
5 1
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
5 10
1 2
1 3
1 4
1 5
2 3
2 4
2 5
3 4
3 5
4 5
```

### 样例输出 #2

```text
12
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：CF51E Pentagon 题解

- 作者：黑影洞人（UID 285617）
- 发布时间：2022-08-19 19:14
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/mj0rj1un

这是一道很有趣的图论题。

题意简述：

给定一个无向图，求五元环的个数，相同元素的环只算一个。

假如使用邻接表？

枚举五个点？深度过大，最劣的复杂度为 $O(m^5)=O(n^{10})$ 无法承受。

改成邻接矩阵呢？复杂度为 $O(n^5)$ 也无法承受。

考虑 DP，我们设 $a_{i,j,k}$ 为 $i$ 到 $j$ 之间距离为 $k$ 的路径的个数。

显然，DP 方程为：

$$a_{i,j,k}=\sum_{t=1}^n a_{i,t,1}\times a_{t,j,k-1}$$

根据乘法原理，枚举中间点，路径的个数就是两边的乘积。

因为我们只用求五元环，只用枚举 $2$ 到 $3$ 的情况再拼接。 

这部分的代码长这样。

```cpp
for(int t=2;t<=3;t++){
	for(int k=1;k<=n;k++){
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				a[i][j][t]+=a[i][k][1]*a[k][j][t-1];
			}
		}
	}
}
```

最后我们统计答案：

一条去路长度为 $2$ 的方案数，回路长度为 $3$ 的方案数。

同样根据乘法原理得到答案。

```cpp
for(int i=1;i<=n;i++){
	for(int j=1;j<=n;j++){
		ans+=a[i][j][2]*a[i][j][3];
	}
}
```
因为是双向边，并且是五元环，每个点来回都会被算一次，所以答案要除以 $10$。

结束了？

没有，因为是无向图，所以很有可能出现一个三元环加上一条无向边连着。

如何解决？

我们只需要枚举任意三元环，然后求出三个点的度，他们之间形成的假五元环的个数，就是他们度数和减去 $3$。

因为每个点和另一个点连接，度数都会增加。于是一个三元环内部会形成三个假五元环。外部再向三元环连接，每连接一个就会将答案增加 $1$，被连接个数即为度数。

```cpp
#include<cstdio>
#include<algorithm>
#define N 1145
using namespace std;
int n,m,a[N][N][4],in[N];
long long ans;
signed main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=m;i++){
		int aa,b;
		scanf("%d%d",&aa,&b);
		a[aa][b][1]++;a[b][aa][1]++;
		in[aa]++,in[b]++;
	}
	for(int t=2;t<=3;t++){
		for(int k=1;k<=n;k++){
			for(int i=1;i<=n;i++){
				for(int j=1;j<=n;j++){
					a[i][j][t]+=a[i][k][1]*a[k][j][t-1];
				}
			}
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			ans+=a[i][j][2]*a[i][j][3];
		}
	}
	ans/=10;
	for(int i=1;i<=n;i++){
		for(int j=1;j<i;j++){
			if(!a[i][j][1])continue;
			for(int k=1;k<j;k++){
				if(!a[j][k][1])continue;
				if(!a[i][k][1])continue;	
				ans-=in[i]+in[j]+in[k]-3;
			}		
		}
	}
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 2：题解：CF51E Pentagon

- 作者：ymt_QAQ（UID 1472118）
- 发布时间：2026-08-06 20:29
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/j2wr7o3j

# 题解：CF51E Pentagon

学校图论集训的一道题目，十分有意思。但我发现几乎所有的题解对删去不合法部分的叙述都略显简略，而正是这部分想了我一个多小时（或许是我太蒟蒻了？）。

## 切入点

定义：$f_{l, i, j}$ 表示从 $i$ 恰好走 $l$ 步到达 $j$ 的方案数。

这样定义有一个很自然的动机：一个五元环等价于从某点出发走 $5$ 步再回到该点。不过目前这个说法还不够严谨，后面需要排除不合法的情况。

如果 $u$ 与 $v$ 相连，显然 $f_{1, u, v} = 1$；否则 $f_{1, u, v} = 0$。特别地，规定 $f_{1, u, u} = 0$。

接下来考虑如何扩展答案：
$$
f_{l+1, u, v} = \sum_{k} f_{l, u, k} \times f_{1, k, v}
$$
其中 $k$ 是枚举的中转点。可以类比 Floyd 的思想来理解，这里实际上用的是刷表法：走 $l+1$ 步可以由走 $l$ 步和走 $1$ 步拼接而成。

下面给出对应的代码片段：

```cpp
for (int l = 1; l < 5; l++) {
    for (int k = 1; k <= n; k++)
        for (int u = 1; u <= n; u++)
            for (int v = 1; v <= n; v++) 
                dp[l + 1][u][v] += dp[l][u][k] * dp[1][k][v];
}
```
如果不加解释，很容易怀疑它的正确性：既没显式判相邻，也没限制顺序，更没有检查点是否重复——这样真的能行吗？

如果你已经想通了这些疑问，可以跳过下面的解释。否则，这里是我自己的思考过程，希望能帮你理解。

疑虑主要集中在两方面：

1. 遍历的顺序（比如反向走一遍，为什么也要统计）；
2. 点是否相同（起点、终点、中转点重合时是否合法）。

### 遍历的顺序

1. 当中转点 $k$ 变化时：只有当 $k$ 与 $v$ 相邻时，$f_{1,k,v}$ 才可以，否则该项为 $0$ 没有贡献。若 $k$ 变了但仍然是 $v$ 的邻居，由于到达 $v$ 前的路径不同，整条路径必然不同；若 $v$ 也改变，终点都不一样，自然更是新路径。因此 $k$ 的变化总能产生全新路径，统计是必要的。
2. 若 $u, v$ 改变（非交换），起点和终点都变了，显然不是同一条路径。
3. 若 $u, v$ 交换：扩展式要求从 $u$ 到 $k$ 走 $l-1$ 步、从 $k$ 到 $v$ 走 $1$ 步。但反过来，从 $v$ 到 $k$ 走 $1$ 步、$k$ 到 $u$ 走 $l-1$ 步同样合法，且恰好对应 $u,v$ 交换后的情况。因此交换 $u,v$ 能自动覆盖反向路径，算法是完备的。

综上，该算法在遍历顺序上没有问题。

### 点是否相同

1. 若 $u = v = k$：代入扩展式会出现 $f_{1, u, u}$，而我们初始化时已强制 $f_{1, u, u}=0$，相乘后贡献为 $0$，不会产生干扰。
2. 若 $u = v$ 且 $k \neq u$：这表示从 $u$ 出发走了一圈回到自身，且经过了其他节点——正是我们要找的环，完全正确。
3. 若 $u = k$ 且不属于前两种情况：此时路径尚未明确，不应提前计入。代入式子恰好含有 $f_{1, u, u}=0$，贡献为 $0$，因此统计是安全的。

综上所述，该代码片段的正确性成立。

我们先钦定答案为 $\dfrac{\sum_{i=1}^{n} f_{5, i, i}}{10}$，后面再进行修正。

为什么要除以 $10$？因为一个五元环上有 $5$ 个点，每个点都可以作为起点，并且可以按顺时针、逆时针两个方向走，因此同一个环会被重复计算 $2 \times 5 = 10$ 次，除以 $10$ 即可得到正确数量。

::::success[小提示（卡常）]
建议将步数 $l$ 放在第一维，这样对缓存（也有可能是内存吧，记不清了）访问更友好，运行更快。
::::

---

## 删去不合法

考虑下面这张图：

![](https://cdn.luogu.com.cn/upload/image_hosting/a71gcklr.png)

可以发现，有一些只涉及 $4$ 个点的情况（例如 $1,2,3,4$）。如果沿着 $1\to2\to3\to1\to4\to1$ 走，恰好是 $5$ 条边，但它显然不是一个合法的五元环。必须将这类方案剔除。

令 $\deg_i$ 表示点 $i$ 的度数。先只看图中红色三角形衍生出的不合法方案：在三角形的基础上，额外走一条伸出去的边，就会形成不合法的“伪五元环”。  
以点 $1$ 为例，它可以向外走到 $4,5,6$，方案数即为 $\deg_1$ 减去三角形内部的两个邻居（$2,3$）。对三角形的三个顶点都这样计算，合计有 $(\deg_1-2)+(\deg_2-2)+(\deg_3-2) = \deg_1+\deg_2+\deg_3-6$ 种。

但这还没完：在三角形内部，也可能走出“点 $1\to2\to1$ 再顺时针走一圈”这样的路径，同样正好 $5$ 条边，而且只涉及 $3$ 个点。这种情况下三条边都有可能被重复走一次，共有 $3$ 种方案。因此需要从上面减去的方案中再加回 $3$，最终不合法的三角形贡献为 $(\deg_1+\deg_2+\deg_3-6)+3 = \deg_1+\deg_2+\deg_3-3$。

枚举三角形时务必保证三个顶点有序（例如 $i<j<k$），否则会重复减去而导致错误。

---

## Code

```cpp
/*
By ymt_QAQ
You must not copy this code.
You will become brown name and have a cute tag if you copy this code.
*/
#include <bits/stdc++.h>
using namespace std;
const int N = 7e2 + 100;
long long dp[6][N][N];
int deg[N];
int e[N][N];
int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n, m;
    cin >> n >> m;
    for (int i = 1; i <= m; i++) {
        int u, v;
        cin >> u >> v;
        deg[u]++, deg[v]++;
        e[u][v] = e[v][u] = true;
        dp[1][u][v] = dp[1][v][u] = 1; // 别忘记初始化
    }
    for (int l = 1; l < 5; l++) {
        for (int k = 1; k <= n; k++)
            for (int u = 1; u <= n; u++)
                for (int v = 1; v <= n; v++) 
                    dp[l + 1][u][v] += dp[l][u][k] * dp[1][k][v];
    }
    long long ans = 0;
    for (int u = 1; u <= n; u++) {
        ans += dp[5][u][u];
    }
    ans /= 10;
    for (int i = 1; i <= n; i++) {
        for (int j = i + 1; j <= n; j++) {
            for (int k = j + 1; k <= n; k++) {
                if (e[i][j] and e[j][k] and e[i][k]) // 判断是否为三角形
                    ans -= (deg[i] + deg[j] + deg[k] - 3);
            }
        }
    }
    cout << ans;
    return 0;
}
```
~~求一个小赞~~ 如果你 T 了，你可以把语言改为 c++20，亲测 c++17 不可过，但是 c++20 就行了 QAQ。
### 时间复杂度
大概是 $O(n^3)$ 左右，但是还是会有 $5$ 倍常数。

---
### 生成式 AI 使用说明
为了给管理员和读者提供良好的阅读体验，本题解使用 Gen AI 进行润色校准，下面是详细说明。

本篇题解中，DeepSeek 仅用于润色。详细对话历史见：[这里](https://chat.deepseek.com/share/jhafgprng8o76al649)，原文章见 [这里](https://www.luogu.com.cn/article/1s9e1s40)。

---

### 题解 3：题解：CF51E Pentagon

- 作者：Carey_chen（UID 516836）
- 发布时间：2026-08-06 16:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7y54nphj

这是一道图论计数题。

简化题意：本题需要在 $O(n^3)$ 的时间内统计五元环的个数。

![](https://cdn.luogu.com.cn/upload/image_hosting/elrwbtk1.png)

考虑枚举五元环的顶和底（图中的 $4,1,2$ 节点），之后使用乘法原理求出剩下两个点可能的位置，注意要减掉三元环多出一个点的情况（即 $5,3$ 重合，退化成右图的状态）。

最后每个五元环被我们重复统计了 $10$ 次，应该将最终答案除以 $10$。

时间复杂度 $O(n^3)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

int G[710][710], deg[710];
long long H[710][710];

int main() 
{
    int n, m;
    scanf("%d %d", &n, &m);

    for(int i = 1; i <= m; i++)
    {
        int u, v;
        scanf("%d %d", &u, &v);
        G[u][v] = 1;
        G[v][u] = 1;
        deg[u]++;
        deg[v]++;
    }

    for(int i = 1; i <= n; i++)
        for(int k = 1; k <= n; k++)
            for(int j = 1; j <= n; j++)
                if(i != j && j != k && i != k)
                    H[i][k] += G[i][j] && G[j][k];
    long long ans = 0;
    for(int i = 1; i <= n; i++)
        for(int j = 1; j <= n; j++)
            for(int k = 1; k <= n; k++)
                if(i != j && j != k && i != k && G[j][k] == 1)
                    ans += (H[i][j] - G[i][k]) * (H[i][k] - G[i][j]) - (deg[i] - 2) * (G[i][k] && G[i][j]);

    printf("%lld\n", ans / 10);

    return 0;
}
```

---

### 题解 4：题解：CF51E Pentagon（*2400）

- 作者：Priestess_SLG（UID 1254235）
- 发布时间：2025-02-15 21:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4eagtf1p

考虑类似于 Floyd 的 dp 设计：设 $f_{o,i,j}$ 表示从 $i$ 到 $j$ 走了 $o$ 条边的不同方案数，那么显然有初始条件：对于每一条边 $u\leftrightarrow v$，都有 $f_{1,u,v}=f_{1,v,u}=1$。转移的话枚举中转点 $k$ 然后用 $f_{o,i,k}\times f_{1,k,j}$ 来转移 $f_{o+1,i,j}$ 即可。因为是五元环而且有正反两种绕法，所以每一个环都被计算了 $10$ 次，答案需要除以 $10$。

但是这样是错的，可以出现三元环套二元环的情况。此时直接暴力枚举一个三元环 $(i,j,k)$，每一个点 $i$ 都有 $\deg(i)$ 种往外伸展出二元环的方案数，因此该情况需要容斥减去 $\deg(i)+\deg(j)+\deg(k)-3$，其中 $\deg(i)$ 表示无向图中 $i$ 点的度数。时间复杂度为 $O(\omega n^3)$，其中 $\omega$ 是要找的环的长度，本题中取 $5$，可以通过。

```cpp
#pragma GCC optimize(3, "Ofast", "inline")
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 710;
int f[6][N][N], deg[N];
inline void add(int &x, int v) {
    x += v;
}
signed main() {
    cin.tie(0)->sync_with_stdio(false);
    cout << fixed << setprecision(15);
    int n, m;
    cin >> n >> m;
    for (int i = 0; i < m; ++i) {
        int x, y;
        cin >> x >> y;
        ++deg[x], ++deg[y];
        f[1][x][y] = f[1][y][x] = 1;
    }
    for (int _ = 1; _ < 5; ++_)
        for (int k = 1; k <= n; ++k)
            for (int i = 1; i <= n; ++i)
                for (int j = 1; j <= n; ++j)
                    add(f[_+1][i][j], f[_][i][k]*f[1][k][j]);
    int s = 0;
    for (int i = 1; i <= n; ++i) add(s, f[5][i][i]);
    s /= 10;
    for (int i = 1; i <= n; ++i)
        for (int j = i + 1; j <= n; ++j)
            if (f[1][i][j])
                for (int k = j + 1; k <= n; ++k)
                    if (f[1][i][k] && f[1][j][k])
                        s -= deg[i] + deg[j] + deg[k] - 3;
    // for (int i = 1; i <= n; ++i) add(s, -f[2][i][i]*f[3][i][i]/12);
    cout << s << '\n';
    return 0;
}
```

---

### 题解 5：题解：CF51E Pentagon

- 作者：SFlyAer（UID 489890）
- 发布时间：2024-11-26 19:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9px4if7p

考虑枚举三个点：环上第一个第二个第四个，那么第三个和二，四都有边，第五个和四，一都有边。但是会出现一个三元环伸出一个点的情况。这个我们发现我们对于中心的（度数为 $3$）的点计算的时候减掉即可。

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;

const int N = 707;

int n,m,e[N][N],cnt[N][N],deg[N];

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);

	cin>>n>>m;
	for (int i=1; i<=m; i++){
		int a,b;
		cin>>a>>b;
		e[a][b]=e[b][a]=1;
		deg[a]++,deg[b]++;
	}
	for (int i=1; i<=n; i++){
		for (int j=1; j<=n; j++){
			for (int k=1; k<=n; k++){
				if (e[i][k] && e[k][j]) cnt[i][j]++;
			}
		}
	}
	ll ans=0;
	for (int i=1; i<=n; i++){
		for (int j=1; j<=n; j++){
			if (i==j) continue;
			for (int k=1; k<=n; k++){
				if (i==k || j==k) continue;
				if (!e[j][k]) continue;
				ans+=(cnt[i][j]-e[i][k])*(cnt[i][k]-e[i][j]);
				if (e[i][j] && e[i][k]) ans-=deg[i]-2;
			}
		}
	}
	cout<<ans/10<<"\n";
	return 0;
}
```

---

### 题解 6：CF51E题解

- 作者：黎明行者（UID 40004）
- 发布时间：2021-04-15 17:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/87pg3orv

【分析】

CF官方题解是俄语的，笔者用百度翻译看了一下，大概意思好像是枚举三个点，剩下的交给预处理的东西来解决。然而百度翻译俄语实在太毒瘤了，翻译了也看不太懂，所以来看看我的题解吧。

这是个有点烦人的计数问题，意思是给你一个无向图（无重边，无自环），求五元环的数量。

我的做法是枚举一个顶点 $x$，和边 $e$，设 $e$ 的两端点分别是 $a$ 和 $b$。每次把答案加上 $x$ 到 $a$ 长度为 $2$ 且不经过 $b$ 的路径数乘以 $x$ 到 $b$ 长度为 $2$ 且不经过 $a$ 的路径数。

乍一看这样统计出来的数量除以 $5$ 就是答案了，然而要考虑 $x$ 与另一个点 $y$ 相连，$y$ 又同时连着 $a$ 和 $b$ 的情况。${x,y,a,b,y}$ 不是一个合法的五元环（但会被上述算法统计到），而是一个三元环 ${y,a,b}$ 加一条从 $x$ 到 $y$ 的边 。

所以答案要减掉“三元环加一条边”这种结构的数量。我们还是枚举点 $x$ 和边 $e$（$e$ 连接着 $a$ 和 $b$），如果 $x$ 同时与 $a$ 和 $b$ 相连，则答案减掉 $x$ 的度数减 $2$。最终答案要除以 $5$。

【代码注意事项】

先计算每一对点之间长度为 $2$ 的路径数。这一过程不要用邻接链表，应该用邻接矩阵，否则会超时。

【代码】

```cpp
#include <bits/stdc++.h>

typedef long long ll;
const int N=702;
int n,m;

struct Graph
{
	int cnt,deg[N];
	bool am[N][N];
	ll p2c[N][N];
	Graph()
	{memset(p2c,0,sizeof(p2c)); memset(am,0,sizeof(am)); memset(deg,0,sizeof(deg));}
	void addEdge(int x,int y)
	{
		am[x][y]=true;
		deg[x]++;
	}
	void getP2c(int x)
	{
		for (register int y=1;y<=n;y++) if (am[x][y])
			for (register int z=1;z<=n;z++)  if (am[y][z])
				p2c[x][z]++;
	}
	ll solve1()
	{
		ll res=0;
		for (int i=1;i<=n;i++) getP2c(i);
		for (int a=1;a<n;a++)
			for (int b=a+1;b<=n;b++) if (am[a][b])
				for (int j=1;j<=n;j++)
				{
					if (a==j || b==j) continue;
					res+=(p2c[j][a]-am[j][b])*(p2c[j][b]-am[j][a]);
				}
		return res;
	}
	ll solve2()
	{
		ll res=0;
		for (int a=1;a<n;a++)
			for (int b=a+1;b<=n;b++) if (am[a][b])
				for (int j=1;j<=n;j++)
				{
					if (a==j || b==j) continue;
					res+=(am[a][j]&&am[b][j])?deg[j]-2:0;
				}
		return res;
	}
} gra;
int read()
{
	char ch=getchar(); int res=0;
	while (ch<'0'||'9'<ch) ch=getchar();
	while ('0'<=ch&&ch<='9') res*=10,res+=ch-'0',ch=getchar();
	return res;
}
int main()
{
	scanf("%d%d",&n,&m);
	for (int i=1;i<=m;i++)
	{
		int a=read(),b=read();
		gra.addEdge(a,b); gra.addEdge(b,a);
	}
	ll ans=(gra.solve1()-gra.solve2())/5;
	std::cout<<ans<<std::endl;
	return 0;
}
```

---

### 题解 7：CF51E Pentagon 题解

- 作者：_qzc（UID 953181）
- 发布时间：2026-08-14 16:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fa65drue

先考虑一个松一点的条件：从某个点开始走五步的环。这个可以通过类似 floyd 的东西做出来。考虑把不合法的剪掉，由于是走五步，一定有一个三元环再加上一个来回，所以我们可以枚举三元环上的点，去掉这些点挂出去的方案，注意三元环内部来回会多减。

![](https://cdn.luogu.com.cn/upload/image_hosting/uk2pew7z.png)

如图，先走一个 $1\rightarrow 2 \rightarrow 3 \rightarrow 1$，再走一个 $1\rightarrow 4 \rightarrow 1$，这种情况是不算的，而 $1\rightarrow 3 \rightarrow 1$ 的情况在 $3$ 和 $1$ 都会被算一遍。

::::info[代码]
```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 700 + 10;
int n, m, deg[N];
long long f[6][N][N];
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    cin >> n >> m;
    for (int i = 1, u, v;i <= m;i++)
        cin >> u >> v, f[1][u][v] = f[1][v][u] = 1, deg[u]++, deg[v]++;
    for (int s = 2;s <= 5;s++)
        for (int k = 1;k <= n;k++)
            for (int i = 1;i <= n;i++)
                for (int j = 1;j <= n;j++)
                    f[s][i][j] += f[s - 1][i][k] * f[1][k][j];
    long long ans = 0;
    for (int i = 1;i <= n;i++)
        ans += f[5][i][i];
    ans /= 10;
    // 不合法的必然是三元环+来回
    for (int i = 1;i <= n;i++)
        for (int j = i + 1;j <= n;j++) if (f[1][i][j])
            for (int k = j + 1;k <= n;k++) if (f[1][i][k] && f[1][k][j])
                ans = ans - deg[i] - deg[j] - deg[k] + 3;
    cout << ans << "\n";    
    return 0;
}
```
::::

---

### 题解 8：题解：CF51E Pentagon

- 作者：letianJOE（UID 658497）
- 发布时间：2026-08-06 18:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bsxu0ao3

## 思路

在图上，一个环就等同于从自身走到自身。这个转化之后，我们就可以尝试计算点到点的方案数。题目中要求五元环，再加一维表示边数。

具体的，状态表示是这样的 $dp_{i,j,len}$ 表示从点 $i$ 到 $j$，中间有 $len$ 条边有多少种方案。

可以用一个类似 floyd 的方法，枚举一个中转点，从中转点转移而来。

具体的，将边 $u \to v,v \to u$ 的边初始化为 $dp_{u,v,1}=dp_{v,u,1}=1$，状态转移方程应该：

$$dp_{i,j,len}=\sum_{k=1}^{n}(dp_{i,k,1} \cdot dp_{k,j,len-1})$$

则答案（未考虑周全的）应该是 $\sum_{i=1}^ndp_{i,i,5}$。这部分是简单的。

---

但是，这种方式会有重复计算或者计算错误方案的情况，我们需要把这些情况删去。

先尝试去除错误方案，对于一个图像，每个点都可以作为起点和终点（这有五个），可以顺时针或者逆时针跑（两种）。也就是说对于一个图像（真正应该统计的答案），会被统计 $10$ 次。我们先对总答案除以 $10$。 

不难发现，答案中的方案虽然去重后仍然有错误方案，但这些有问题的方案也都满足两个性质：

- 起点和终点都是自身。

- 一共走了五步。

也就是说，其实答案中的图只会有三种情况。

首先，这里面只有可能有奇数元的环，否则无法保证奇数步（五步）后回到自身。也就是其实只有三元环或者五元环。

五元环是符合答案的，长这样：

![](https://cdn.luogu.com.cn/upload/image_hosting/suf7k43d.png)

三元环是不符合答案的，一个可能产生两种错误图像：

![](https://cdn.luogu.com.cn/upload/image_hosting/ju202c9p.png)

一种是在三元环上反复游走，第二种是三元环套一个二元环。

先看第一种情况，我举一个例子。游走情况是 $1 \to 2 \to 3 \to 2 \to 3 \to 1$，不难发现，想要回到本身，需要四次正方向的移动，一次逆方向的移动。只要确定后面逆移动的起点，整个游走情况就固定了。而这个起点有 $3$ 种情况。

对于第二种情况，这个三元环外面挂着一个点。符合情况的点可能有 $(deg_1-2)+(deg_2-2)+(deg_3-2)$ 中情况。其中 $deg_i$ 表示点 $i$ 的入度数，要减 $2$ 是因为在三元环上的两个点不能选。

所以对于每个三元环 $i \to j \to k \to i$，都会多计算 $deg_i+deg_j+deg_k-3$ 个方案数，我们枚举三元环，每个环剪掉这个答案即可。

---

## 代码实现

直接跑会比较慢，需要优化一下。

不难发现，其实我们不用转移到 $5$，只需要转移到 $3$，统计答案的时候把两个长度为 $3$ 和 $2$ 的链串在一起即可。 

如果还是 TLE，可以加一些判断来剪枝。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=700;
int n,m;
long long ans=0;
int in[N+5];
int dp[N+5][N+5][10];
signed main()
{
        ios::sync_with_stdio(false); 
        cin.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		int u,v;
		cin>>u>>v;
		in[u]++,in[v]++;
		dp[u][v][1]=dp[v][u][1]=1;
	}
	for(int len=2;len<=3;len++) for(int k=1;k<=n;k++) for(int i=1;i<=n;i++) for(int j=1;j<=n;j++) dp[i][j][len]+=dp[i][k][1]*dp[k][j][len-1];
	for(int i=1;i<=n;i++) for(int j=1;j<=n;j++) ans+=1LL*dp[i][j][2]*dp[j][i][3];
	ans/=10;
	for(int i=1;i<=n;i++)
		for(int j=i+1;j<=n;j++)
		{
			if(!dp[i][j][1])continue;
			for(int k=j+1;k<=n;k++)
			{
				if(!dp[k][j][1] || !dp[i][k][1])continue;
				ans-=in[i]+in[j]+in[k]-3;
			}		
		}
	cout<<ans<<"\n";
	return 0;
}
```

---

