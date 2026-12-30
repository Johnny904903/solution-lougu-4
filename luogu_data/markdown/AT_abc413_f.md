# AT_abc413_f [ABC413F] No Passage

- 难度：提高+/省选−（difficulty=4）
- 标签：广度优先搜索 BFS
- 提供者：洛谷
- 时间限制：2500 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc413_f

## 题目描述

有一个 $H$ 行 $W$ 列的网格。我们用 $(i,j)$ 表示从上往下第 $i$ 行、从左往右第 $j$ 列的格子。在这些格子中，有 $K$ 个格子是“终点”。第 $i$ 个终点（$1 \leq i \leq K$）位于格子 $(R_i, C_i)$。

高桥君和青木君用这个网格和放在网格上的一个棋子进行游戏。棋子到达终点格子之前，两人会不断重复以下操作：

- 青木君选择一个 $1$ 到 $4$ 之间的整数 $a$。
- 然后，高桥君选择一个 $1$ 到 $4$ 之间的整数 $b$，但要求 $a \neq b$。假设操作前棋子在 $(i,j)$，则根据 $b$ 的值和棋子的位置，按如下方式移动棋子：
  - 若 $b=1$：如果 $(i-1,j)$ 在网格内，则将棋子从 $(i,j)$ 移动到 $(i-1,j)$，否则不移动。
  - 若 $b=2$：如果 $(i+1,j)$ 在网格内，则将棋子从 $(i,j)$ 移动到 $(i+1,j)$，否则不移动。
  - 若 $b=3$：如果 $(i,j-1)$ 在网格内，则将棋子从 $(i,j)$ 移动到 $(i,j-1)$，否则不移动。
  - 若 $b=4$：如果 $(i,j+1)$ 在网格内，则将棋子从 $(i,j)$ 移动到 $(i,j+1)$，否则不移动。

高桥君的目标是让棋子以最少的步数到达终点。青木君的目标是让棋子无法到达终点，如果无法做到，则尽量让步数最大化。

对于所有满足 $1 \leq i \leq H, 1 \leq j \leq W$ 的整数对 $(i,j)$，请解决以下问题，并求出所有解的总和：

> 棋子从格子 $(i,j)$ 开始游戏。两人都以各自的目标采取最优策略。如果高桥君能让棋子到达终点，则输出所需的最小步数，否则输出 $0$。

## 输入格式

输入按以下格式从标准输入读入：

> $H$ $W$ $K$  
> $R_1$ $C_1$  
> $R_2$ $C_2$  
> $\vdots$  
> $R_K$ $C_K$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
2 3 2
1 2
2 1
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
9 3 9
1 3
6 1
4 1
1 2
2 1
7 1
9 3
8 1
9 2
```

### 样例输出 #2

```text
43
```

### 样例输入 #3

```text
10 10 36
3 8
5 10
3 10
6 10
2 10
2 8
7 10
1 10
1 8
7 6
7 8
2 5
1 6
8 8
7 5
2 4
9 8
7 4
4 3
10 10
10 8
8 10
10 6
6 2
4 2
10 5
8 3
1 2
2 1
4 1
10 4
10 3
8 1
6 1
10 2
9 1
```

### 样例输出 #3

```text
153
```

## 提示

### 限制条件

- $2 \leq H \leq 3000$
- $2 \leq W \leq 3000$
- $1 \leq K \leq \min(HW, 3000)$
- $1 \leq R_i \leq H$
- $1 \leq C_i \leq W$
- $(R_i, C_i) \neq (R_j, C_j)$（$1 \leq i < j \leq K$）
- 所有输入均为整数

### 样例解释 1

当 $(i,j)=(1,2),(2,1)$ 时，起始格子就是终点，因此答案为 $0$。当 $(i,j)=(1,1),(2,2)$ 时，无论青木君选择哪个 $a$，高桥君都能用 $1$ 步将棋子移动到终点，因此答案为 $1$。当 $(i,j)=(1,3),(2,3)$ 时，高桥君无法让棋子到达终点，因此答案为 $0$。这些的总和为 $0 \times 2 + 1 \times 2 + 0 \times 2 = 2$。因此输出 $2$。

由 ChatGPT 4.1 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：AT_abc413_f  题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-07-06 17:40
- 点赞：31
- 原文链接：https://www.luogu.com.cn/article/ywzz63uk

也许是 ABC413 最难的一道？但我感觉也挺水的。

题目就是说，你在玩一个游戏，这个游戏中有一个网格，上面有若干个洞，然后网格上还有一枚棋子，你可以移动这个棋子走上下左右四个方向。你希望这枚棋子尽早掉进洞里，但系统希望棋子不要掉进洞里，因此每次你要移动棋子的时候，系统都会明智选择出一个方向，拦住你。也就是说，每次移动，你都只有三个方向可以选择。假若你和系统都坚守各自的目标，选择最优方案，请问你的棋子需要走多少步才会掉进洞里，如果永远不会掉进洞里那么算作 $0$。对于棋子从网格上各个位置出发，都需要分别计算，并输出所有答案的总和。

理解了题目就会发现，这很像一个次短路。

难道不是吗？系统肯定是会拦截你能够最快到达洞里的那个方向对吧，但你可以走次短路啊。次短路虽然不是最优，但它也是榜二老大了，没错吧。

但是肯定无法从每个点出发各跑一次啊，那时间复杂度肯定炸了。

对啊对啊，正着不行那就反着来嘛。我们先把所有洞的坐标压进去，然后再反过来跑就完事儿哩。

不知道标准次短路该怎么写，我也没学过次短路，但思考一下吧，第一次到达这个点是最短路，第二次不就是次短路了嘛。所以跑常规 BFS 就行，但这里不是直接用标记数组，而是统计到达次数。第一次来咱们不管，第二次到达再处理。

然后本题就结束了，并不难，对吧。

最后上代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 3005;
const long long Inf = 0x3f3f3f3f3f3f3f3f;
queue<pair<int,int>> q;
int dx[]={1,0,-1,0},dy[]={0,1,0,-1};
long long n,m,k,dis[N][N],c[N][N],ans;
int main(){
    cin>>n>>m>>k;
    memset(dis,0x3f,sizeof(dis));
    while(k--){int x,y;cin>>x>>y;dis[x][y]=0,q.push({x,y});}
    while(!q.empty()){
        auto [x,y]=q.front();q.pop();
        for(int o=0;o<4;o++){
            int x2=x+dx[o],y2=y+dy[o];
            if(x2<1||x2>n||y2<1||y2>m)continue;
            if(dis[x2][y2]!=Inf)continue;
            if((++c[x2][y2])!=2)continue;
            dis[x2][y2]=dis[x][y]+1,q.push({x2,y2});
        }
    }
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++)ans+=(dis[i][j]==Inf?0:dis[i][j]);
    cout<<ans<<"\n";
    return 0;
}
```

---

### 题解 2：题解：AT_abc413_f [ABC413F] No Passage

- 作者：WalkerShi_（UID 1784241）
- 发布时间：2025-07-07 22:42
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/ypnez73a

赛时被吓到了，以为是个 dp 或者博弈什么的。但实际上不是很难，也比较好想。

# 思路分析

**以下均把题目中的所说的“目标点”替换成“最终点”。**


首先我们考虑整个矩阵**只有一个**最终点，且无穷大。那么我们的 Aoki 一定会在第一次往离最终点更远的方向走，而 Takahashi 一定会在第二次往其它另外三个方向走。而当 Takahashi 往另外三个方向走时，一定不会离最终点更近。然后 Aoki 可以依旧往离最终点更远的方向走，情况**回到了第一次的情况**。



现在我们考虑这样一种情况：当前的棋子**与两个目标点相邻**。不难发现，这种情况无论 Aoki 怎么“拦截”我们都**一定能到达**目标点。假设当前的棋子与两个目标点相邻的位置为 $(x, y)$ 那么只要我们能从一个地方走到 $(x, y)$，那也一定能到目标点。也就是可能到达 $(x, y)$ 的点分别为 $(x - 1, y)$，$(x, y - 1)$，$(x + 1, y)$，$(x, y + 1)$。


有的同学就要问了：我们怎么保证一定能走到 $(x, y)$ 这个点呢？其实这种情况**并不重要**。比如我们有一个点 $(xx,yy)$，它和 $(x,y)$ 都与当前点相邻。那么根据前面的推理，我们一定能到达 $(x,y)$ 和 $(xx,yy)$ 的其中一点，具体哪一点也得看 Aoki 的操作。


我们可以倒着想，然后就会发现，我们能到达的位置是会不断地扩散出去的，一个点只要被两个能到达的位置所夹，也就是与那两个能到达的位置相邻，那这个点我们也一定会到达。这种扩散可以用 bfs 实现。


有一个非常好的性质，也比较显然，那就是在这道题中，我们从起点到最终点和从最终点到起点是等同的。所以就可以直接用倒着扩散的思想进行 bfs。


但有一个很重要的一点！那就是我们的 Aoki 非常聪明，比如你有两个能从起点到最终点的走法，虽说我们一定能到达最终点，但 Aoki 一定会“拦截”一个最短的路径，我们就只能从次短的走法去走了。所以我们在 bfs 时**找的是次短路而不是最短路**！这是很多人最开始都没注意到的一点（~~好吧还是我太菜了~~）。还有一点如果这个位置只有一个从起点到最终点的走法，那它对答案的贡献就是 $0$，因为直接被“拦截了”。


但实际上我们不会去真正的按照与两个相邻就扩散这么写，是可以直接 bfs 跑次短，还是很巧妙的。具体可以看代码，至于为什么直接 bfs 跑次短是对的，大家可以自已思考一下，也挺简好理解的。


# Code




```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int D[4][2] = {{0, 1}, {1, 0}, {0, -1}, {-1, 0}};
int n, m, k, a[3001][3001];
queue<pair<int, int>> q;

int main() {
	scanf("%d%d%d", &n, &m, &k);
	memset(a, -1, sizeof(a));
	while (!q.empty())
		q.pop();
	for (int i = 1; i <= k; i++) {
		int x, y;
		scanf("%d%d", &x, &y);
		a[x][y] = 1;
		q.push({x, y});
	}
	while (!q.empty()) {
		auto [x, y] = q.front();
		q.pop();
		for (int i = 0; i < 4; i++) {
			int xx = x + D[i][0], yy = y + D[i][1];
			if (xx < 1 || xx > n || yy < 1 || yy > m)
				continue;
			if (a[xx][yy] == 0) {
				a[xx][yy] = a[x][y] + 1;
				q.push({xx, yy});
			}
			else if (a[xx][yy] == -1)
				a[xx][yy] = 0;
		}
	}
	ll ans = 0;
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++)
			ans += a[i][j] > 0 ? a[i][j] - 1 : 0;
	}
	printf("%lld\n", ans);
}
```

[提交记录](https://atcoder.jp/contests/abc413/submissions/67412592)。


看在我写的这么仔细的份上，就给个赞吧！谢谢！

---


### 说句闲话

~~赛时为啥我都果断把比D简单得多的E题跳了啊。。。~~

---

### 题解 3：题解：AT_abc413_f [ABC413F] No Passage

- 作者：Redshift_Shine（UID 475403）
- 发布时间：2025-07-06 06:57
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/tdt5r3sn

其实这是个很有意思的题，比 G 有意思得多。

简单来说，青木君能干的事情就是在高桥君行走任何一步之前 ban 掉一个方向。想象一下他能通过这个做到什么。

具体来说，想象目前只有一个终点，而这个终点和起始位置的横纵坐标都不相同，那么这个时候，通过一些步骤，高桥君可以使其位置的横纵坐标之一与终点相等，然后呢？没有然后了，因为在只有一条路可走的情况下，青木君必定会封锁那条路。

接下来思考边界条件。在起点不是终点之一的前提下，最简单的使得一定可以走到的情况是什么？答：这个点挨着两个终点。不管青木君封那个，总有一个能到。由此容易扩展可行情况：在该点周围一定存在**至少两个方向**直接通往一个必定可达终点的点。

那么问题就变得很简单了：直接从各个终点同时开始广搜，当某个点被第二次检测为相邻节点时将其距离设为第二次与其相邻的节点的距离加一，然后加入队列继续搜索。容易发现由于在搜索过程中节点最小距离单调递增，所以单次广搜没有问题。

时间复杂度 $O(HW+K)$。

```c++
// #define Redshift_Debug
#ifdef Redshift_Debug
#define debug(...) fprintf(stderr, __VA_ARGS__)
#include <chrono>
#else
#define debug(...)
#endif
#include <cstdio>
#include <cstring>
#include <iostream>
#include <utility>
using namespace std;
const int N = 3e3 + 10;
const int dx[]{0, 1, 0, -1}, dy[]{1, 0, -1, 0};
int n, m, k, idx, bt[N][N], deg[N][N];
using ll = long long;
ll sm;
using pii = pair<int, int>;
pii qr[N * N];
void run()
{
	cin.tie(0);
	cout.tie(0);
	ios::sync_with_stdio(0);
	cin >> n >> m >> k;
	for (int i = 1; i <= n; i++)
	{
		memset(bt[i] + 1, 0x3f, m << 2);
	}
	for (int i = 1, x, y; i <= k; i++)
	{
		cin >> x >> y;
		bt[x][y] = 0;
		deg[x][y] = 2;
		qr[++idx] = {x, y};
	}
	for (int i = 1; i <= idx; i++)
	{
		auto &[cx, cy] = qr[i];
		for (int j = 0, nx, ny; j < 4; j++)
		{
			nx = cx + dx[j], ny = cy + dy[j];
			if (deg[nx][ny] == 2)
				continue;
			deg[nx][ny]++;
			if (deg[nx][ny] == 1)
				continue;
			bt[nx][ny] = bt[cx][cy] + 1;
			qr[++idx] = {nx, ny};
		}
	}
	for (int i = 1; i <= n; i++)
	{
		for (int j = 1; j <= m; j++)
		{
			if (bt[i][j] != 0x3f3f3f3f)
				sm += bt[i][j];
		}
	}
	cout << sm << '\n';
}
int main()
{
#ifdef Redshift_Debug
	auto st = chrono::high_resolution_clock::now();
#endif
	run();
#ifdef Redshift_Debug
	auto ed = chrono::high_resolution_clock::now();
	fprintf(stderr, "%.9lf\n", (ed - st).count() / 1e9);
#endif
}
```

---

### 题解 4：题解：[ABC413F] No Passage

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-07-06 17:03
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/e5npicd4

## 思路

我们先手玩一个样例：

|||||$\,\;$|
|:-:|:-:|:-:|:-:|:-:|
||X||||
|X|||X||
|||X|||
|X|||||

其中 `X` 表示是目标点，除此表以外，后面的表都表示在拦截下，高桥从该点开始到达目标的最小步数。

那么可以得到：

|||||$\,\;$|
|:-:|:-:|:-:|:-:|:-:|
||$0$||||
|$0$|||$0$||
|||$0$|||
|$0$|||||

发现有些点四周有两个 $0$，这些点青木怎么拦高桥都会走到目标。于是：

|||||$\,\;$|
|:-:|:-:|:-:|:-:|:-:|
|$1$|$0$||||
|$0$|$1$|$1$|$0$||
|$1$||$0$|$1$||
|$0$|||||

之后又有些点四周有数，这些点青木怎么拦高桥都会走到这些有数的地方，而这代表着高桥在拦截下的最短路。所以青木肯定要拦数最小的方向，高桥走另一个有数的方向。于是：

|||||$\,\;$|
|:-:|:-:|:-:|:-:|:-:|
|$1$|$0$|$2$|||
|$0$|$1$|$1$|$0$||
|$1$|$2$|$0$|$1$||
|$0$|||||

不断重复这个过程，可以得到：

|||||$\,\;$|
|:-:|:-:|:-:|:-:|:-:|
|$1$|$0$|$2$|$3$||
|$0$|$1$|$1$|$0$||
|$1$|$2$|$0$|$1$||
|$0$|$3$|$4$|$5$||

这就是拦截下的最小步数，空白意味着无法到达。之后统计答案即可。

## 实现

利用刚才的模拟，设 $d_{i,j}$ 为在 $(i,\,j)$ 开始的最小步数，那么可以得到以下做法：

1. 把目标对应的点的值设为 $0$，其他设为 $+\infty$，并把目标坐标扔入队列。
2. 从优先队列中提出队首
 $(x_0,\,y_0)$。
3. 枚举其四周的点，设其为 $(x_1,\,y_1)$，保证 $|x_1-x_2|+|y_1-y_2|=1$ 且 $d_{x_1,y_1}$ 为 $+\infty$。
4. 再枚举 $(x_1,\,y_1)$ 四周的点，算出这四个点对应的最小步数的次小值 $s$。
5. 如果 $s \le d_{x_0,y_0}$，则 $d_{x_1,y_1} \gets s + 1$，并将 $(x_1,\,y_1)$ 加入队列。
6. 返回第 $2$ 步，直至队列为空。
7. 统计答案。

时间复杂度 $O(HW)$。

[Submission](https://atcoder.jp/contests/abc413/submissions/67380428)

---

### 题解 5：abc413_f 题解

- 作者：fcy20180201（UID 866154）
- 发布时间：2025-07-06 14:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/w5e5rs6u

## 思路

经过亿番观察发现如果某个位置四周有两个及以上的目标，那么不管~~他卡哈希~~ Takahashi 堵哪个方向，Aoki 都可以一步走到；那么再往外拓展，如果某个格子周围有两个及以上一定能走到目标的格子，那么从这个格子出发也一定能走到。开始时把所有目标格子放进队列，然后 bfs 即可。

那步数怎么解决呢？我们沿着 bfs 的思路往下走：假设某个格子周围已经有**两个**确定能走到的格子，那么此时 Takahashi 肯定是堵住步数更少的那个方向，让 Aoki 走步数第二少的方向（因为他的目标是让步数最多）。并且由于 bfs 中弹出队列的点所需的步数**依次递增**，所以能保证此时当前点周围的那两个点就分别是步数最少和第二少的。

实现方法就是在 bfs 的基础上多加一个计数数组，每次弹出队列的点给周围四个点的计数数组加 $1$，如果某个点的为 $2$ 就更新步数。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,k,qx[9000005],qy[9000005],cnt[3005][3005],l=1,r,dx[]={1,0,-1,0},dy[]={0,1,0,-1};
int dis[3005][3005];
long long ans;
int main(){
	scanf("%d%d%d",&n,&m,&k);
	memset(dis,0x3f,sizeof(dis));
	for(int i=1,x,y;i<=k;i++)scanf("%d%d",&x,&y),dis[x][y]=0,qx[++r]=x,qy[r]=y;
	while(l<=r){
		int x=qx[l],y=qy[l++];
		for(int i=0;i<4;i++){
			int nx=x+dx[i],ny=y+dy[i];
			if(nx<1 || nx>n || ny<1 || ny>m)continue;
			if(dis[nx][ny]>dis[x][y]+1 && ++cnt[nx][ny]==2)
				dis[nx][ny]=dis[x][y]+1,qx[++r]=nx,qy[r]=ny;//关键，使用第二少的步数更新 
		}
	}
	for(int i=1;i<=n;i++)for(int j=1;j<=m;j++)ans+=dis[i][j]>1e9?0:dis[i][j];
	printf("%lld",ans);
}
```

---

### 题解 6：题解：AT_abc413_f [ABC413F] No Passage

- 作者：NyaingCBC（UID 581015）
- 发布时间：2025-07-06 10:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/oa3ki81i

## 思路分析

看起来跟个博弈论似的，实际上一点关系都没有，因为我们其实不难想到禁用方向那一步本质上就是强制走次短路。

那正解就已经呼之欲出了。我们以目标作为起点，倒序进行多源广搜，区别是当且仅当一个节点第二次可以被增广时我们才去增广他。因为广搜的短路优先性质，第二次可被增广的时候恰为其次短路。

然后就是两点提醒：有不可达的是直接不统计贡献；答案超过 `int` 的表示范围，开 `long long`。

代码如下：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
struct pos {
	int x, y;
	pos(int x = 0, int y = 0) :x(x), y(y) {};
}tmp; queue<pos>q;
int n, m, k, t[3005][3005], d[3005][3005], ans;
constexpr int dx[] = { 0,0,1,-1 }, dy[] = { 1,-1,0,0 };
signed main(){
	ios::sync_with_stdio(0);
	cin >> n >> m >> k; memset(d, -1, sizeof d);
	for (int i = 1, l, r; i <= k; ++i)
		cin >> l >> r, d[l][r] = 0, q.emplace(l, r);
	while (q.size()) {
		tmp = q.front(); q.pop();
		for (int i = 0; i != 4; ++i)
			if (d[tmp.x + dx[i]][tmp.y + dy[i]] < 0)
				if (++t[tmp.x + dx[i]][tmp.y + dy[i]] == 2)
					d[tmp.x + dx[i]][tmp.y + dy[i]] = d[tmp.x][tmp.y] + 1,
					q.emplace(tmp.x + dx[i], tmp.y + dy[i]);
	}
	for (int i = 1; i <= n; ++i)
		for (int j = 1; j <= m; ++j)
			if (~d[i][j]) ans += d[i][j];
	cout << ans << endl;
}
```

应该是个上位黄到下位绿吧。

---

### 题解 7：题解：AT_abc413_f [ABC413F] No Passage

- 作者：xuan_never（UID 1017253）
- 发布时间：2025-07-06 09:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/052hexp4

## 题目大意
在 $H\times W$ 的网格上，有 $K$ 个目标格。

你在其中一个格子上，每次行动可以走到四连通的格子上，目标是以最少的步数走到任意一个目标格上。

在你每一次行动前，对手会阻断你四个行动方向中的一个，目标是让你无法走到目标格上或以最多的步数走到目标格上。

求你从每一个点出发的最终步数的和（若无法到达记为 $0$）。

## 思路
不难发现，对于一个格子，相邻的格子中至少要有 $2$ 个格子能够到达目标，这个格子才能到达目标；否则，唯一通往能到达目标格的方向总会被阻断。

进一步，对手必然阻断最优的方向，我们只能选择次优的。

## 做法
有了以上思考，我们对每个格子记录相邻格子的最终步数，并取次小值作为最终步数。

做最短路，因为边的长度（每次行动步数）为 $1$，所以用普通的队列做广搜即可。~~但是我赛时忘了这一点，一直跑优先队列的 Dijkstra，被卡常吃罚时，最后八秒交一发极限卡过。~~ 同理，依次加入到格子的最终步数也是从小到大的，无需再次排序。

## 代码
[我的赛时代码](https://atcoder.jp/contests/abc413/submissions/67356308)  
[本文正经代码](https://atcoder.jp/contests/abc413/submissions/67370182)

---

### 题解 8：题解：AT_abc413_f [ABC413F] No Passage

- 作者：qurtle（UID 1058423）
- 发布时间：2026-12-24 11:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l1zuvnd8

# [AT_abc413_f [ABC413F] No Passage](https://www.luogu.com.cn/problem/AT_abc413_f)

## 题意
给定 $k$ 个终点，每次青木君会封锁一个方向，问对于每个起点 $(i, j)$ 以最少的步数到达任意终点的步数之和。

## 思考
首先考虑什么情况下青木无法阻止我。

显然一定是有至少**两个点**与当前起点上下左右紧密相连时可达。

当我们到达这两个点中间夹的点时，我们便不会受到青木的阻止的影响直接到达终点，我们把这种点称为关键点。

具体来说，关键点就是这样的点：

第一种：
![image.png](https://cdn.luogu.com.cn/upload/image_hosting/l34x651s.webp)

第二种：
![image.png](https://cdn.luogu.com.cn/upload/image_hosting/ej78rngf.webp)

若我们处在关键点，便可直接到终点，那什么时候可以确保不受青木的阻止，一定能到关键点呢？

我们又可以得到，若关键点也满足这种与当前点上下左右紧密相连时，我们可以不受青木影响一定可以到一个关键点，进而，我们一定可以通过这个关键点抵达一个终点。

到这里，思路就很明确了。

从起点开始找关键点，然后找关键点的关键点，直到把整张图铺满。

需要注意的是，关键点的关键点不一定只能与关键点相邻，若一个点紧密相连的点包括关键点和终点，那么也是一个关键的点。

## 实现
题目要求所有起点到任意终点的最短路，我们建一个答案图，其中 $a[i][j]$ 代表起点 $(i,j)$ 到达终点的最短步数减一。

起点标记为 $1$，之后每找一个关键点标记就加一。

核心部分：
```cpp
int ans = 0;
while (!q.empty()) {
    auto [l, r, cnt] = q.front(); q.pop();
    if (vis[l][r]) continue;
    vis[l][r] = 1;
    a[l][r] = cnt;
    if (check(l-2, r) && a[l-2][r]) q.push({l-1, r, cnt+1});
    if (check(l-1, r-1) && a[l-1][r-1]) q.push({l-1, r, cnt+1}), q.push({l, r-1, cnt+1});
    if (check(l-1, r+1) && a[l-1][r+1]) q.push({l-1, r, cnt+1}), q.push({l, r+1, cnt+1});
    if (check(l, r+2) && a[l][r+2]) q.push({l, r+1, cnt+1});
    if (check(l+1, r+1) && a[l+1][r+1]) q.push({l+1, r, cnt+1}), q.push({l, r+1, cnt+1});
    if (check(l+2, r) && a[l+2][r]) q.push({l+1, r, cnt+1});
    if (check(l, r-2) && a[l][r-2]) q.push({l, r-1, cnt+1});
    if (check(l+1, r-1) && a[l+1][r-1]) q.push({l+1, r, cnt+1}), q.push({l, r-1, cnt+1});
}
fo (i, 1, n) {
    fo (j, 1, m) {
        if (a[i][j] == 0) continue;
        ans += a[i][j]-1;
    }
}
pri("%lld\n", ans);
```

## 代码
```cpp
/*
rp++
xiexieni

kskblzdjd
        ooo
        oooo
        ooooo
        oooooo
        oooooo
        oooooo
        oooooo
ooooooooooooo
ooooooooooooo  
ooooooooooooo  
oooooooooooo  
oooooooooooooooooooooooooo
                ooooooooooo
                oooooooooooo
                oooooooooooo
                oooooo
                oooooo
                oooooo
                oooooo
                oooo
                ooo
*/
#include<bits/stdc++.h>
using namespace std;

//#define map unordered_map
#define int long long
template<typename T> using minheap = priority_queue<T, vector<T>,greater<T>>;
template<typename T> using maxheap = priority_queue<T>;
#define ll long long
#define ui unsigned
#define rd read()
#define enter putchar('\n')
#define fo(a,b,c) for(int a = (b); a <= (c); ++a)
#define of(a,b,c) for(int a = (b); a >= (c); --a)
#define f(a,b) for (int a = 1; a <= (b); ++a)
#define fp(i,u) for (int i = head[u]; ~i; i = nxt[i])
#define fo_each(u, a) for (auto u:a)
#define pii pair<int,int>
#define pb push_back
#define fi first
#define se second
#define lowbit(x) (x&(-x))
#define IOS ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define Yes puts("Yes")
#define No puts("No")
#define YES puts("YES")
#define NO puts("NO")
#define f1 puts("-1")
#define pri printf
#define all(x) (x).begin(), (x).end()
#define mems0(a) memset(a, 0, sizeof a)
#define mems0x3f(a) memset(a, 0x3f, sizeof a)
#define memsf1(a) memset(a, -1, sizeof a)
#define mid ((l+r)>>1)
#define endl '\n'
#define INF 0x3f3f3f3f
#define llINF 0x3f3f3f3f3f3f3f3f
#define eps 1e-12
#define QWQ return 0;
#define qurtle signed main()
#define itn int
#define interesting int
#define asn ans
const int N = 3e3+7, M = 2e5+7;
// const int mod = 1e9+7;
// const int mod = 998244353;

int read() {
    int x=0,f=1; char ch = getchar();
    while (ch<'0' || ch>'9') {if (ch == '-')f=-1;ch=getchar();}
    while (ch>='0' && ch<='9') {x=x*10+ch-'0';ch=getchar();}
    return x*f;
}
struct node{
    int l, r, cnt;
};
int n, m, k;
int a[N][N];
queue<node> q;
void Input() {
    n = rd, m = rd, k = rd;
    fo (i,1 , k) {
        int r = rd, c = rd;
        a[r][c] = 1;
        q.push({r, c, 1});
    }
}
bool check(int i, int j) { return (i >= 1 && i <= n) && (j >= 1 && j <= m); }
int vis[N][N];
void solve() {
    Input();
    int ans = 0;
    while (!q.empty()) {
        auto [l, r, cnt] = q.front(); q.pop();
        if (vis[l][r]) continue;
        vis[l][r] = 1;
        a[l][r] = cnt;
        if (check(l-2, r) && a[l-2][r]) q.push({l-1, r, cnt+1});
        if (check(l-1, r-1) && a[l-1][r-1]) q.push({l-1, r, cnt+1}), q.push({l, r-1, cnt+1});
        if (check(l-1, r+1) && a[l-1][r+1]) q.push({l-1, r, cnt+1}), q.push({l, r+1, cnt+1});
        if (check(l, r+2) && a[l][r+2]) q.push({l, r+1, cnt+1});
        if (check(l+1, r+1) && a[l+1][r+1]) q.push({l+1, r, cnt+1}), q.push({l, r+1, cnt+1});
        if (check(l+2, r) && a[l+2][r]) q.push({l+1, r, cnt+1});
        if (check(l, r-2) && a[l][r-2]) q.push({l, r-1, cnt+1});
        if (check(l+1, r-1) && a[l+1][r-1]) q.push({l+1, r, cnt+1}), q.push({l, r-1, cnt+1});
    }
    fo (i, 1, n) {
        fo (j, 1, m) {
            // pri("%lld ", a[i][j]);
            if (a[i][j] == 0) continue;
            ans += a[i][j]-1;
        }
        // enter;
    }
    pri("%lld\n", ans);
}
qurtle { solve(); QWQ }
```

---

### 题解 9：AT_abc413_f 题解

- 作者：rainygame（UID 804607）
- 发布时间：2025-07-08 07:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9xqqo898

假设我们不知道答案就是次短路长度。

设 $f_{x,y,j}$ 表示在 $(x,y)$ 这个位置禁止走 $j$ 这个方向的答案。显然对于所有目标格子都有 $f_{x,y,j}=0$。$(x,y)$ 的答案即为 $\max\limits_{j=0}^3f_{x,y,j}$。

那么转移也是相同的道理。假设 $\max\limits_{j=0}^3f_{x,y,j}$ 转移到 $f_{a,b,i}$。那么只要 $(x,y)$ 不是 $(a,b)$ 的 $i$ 方向的方格都可以被转移。

发现这个转移虽然有点后效性，但是可以类似 Dij 的方式转移，注意按 $\max\limits_{j=0}^3f_{x,y,j}$ 排序。但是这样复杂度为 $O(nm\log nm)$ 还带 4 倍常数。考虑优化，注意到 $f_{x,y,j}\le nm$，所以其实不需要用堆维护。直接对每个值域开一个桶，转移不进入队列而是进入桶，每到一个新值域就将桶里面的东西放入队列里继续 bfs。时间复杂度 $O(nm)$。

[submission](https://atcoder.jp/contests/abc413/submissions/67368762)

---

### 题解 10：题解：AT_abc413_f [ABC413F] No Passage

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-07-07 15:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a3nljl70

这种题首先考虑必胜点。

首先，输入的关键点肯定是必胜点，因为出生在此直接赢了。

然后考虑其他点，发现若一个点四周（上下左右）有大于 $1$ 个必胜点，那它肯定也是必胜点，因为青木君不管堵住哪里，高桥都可以去另一个，就必胜了，于是可以 bfs 求出所有必胜点，然后在必胜点间连边权为 $1$ 的边，建一个超级源点把它与输入的关键点连边权位 $0$ 的边（注意连两条）最后求出**次短路**再求和即可。

---

### 题解 11：这

- 作者：晴空一鹤（UID 158400）
- 发布时间：2025-07-06 09:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3vobdrrr

其实这题直接 `DP` 就做完了，场上稍微想的有点复杂，记录一下。

因为只能 ban 掉一个方向，那么显然有两个相邻目标格的格子只要一步就能赢。

推广，那么一个非目标格子所需的最少步数其实就是周围四个格子的次小值，因为你只能 ban 掉最小的那一边。

因此就类似 `Dij` 一样把初始格子丢进去跑就行了，但这样太慢了，我们发现决定一个格子步数的是次小值，那么当次小值到队头时再把这个格子丢进去就不要用优先队列了。时间复杂度 $O(HW)$。


```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3000;
int h,w,k,dp[N+5][N+5],x,y,hd,tl;
int l[N*N+5],r[N*N+5],b,g,X[]={0,0,1,-1},Y[]={1,-1,0,0},bz[N+5];
int main(){
	cin>>h>>w>>k;hd=1;
	for(int i=1;i<=h;i++)
	for(int j=1;j<=w;j++)dp[i][j]=-1;
	for(int i=1;i<=k;i++){
		cin>>x>>y;
		tl++;l[tl]=x,r[tl]=y;
		dp[x][y]=0;
	}
	while(hd<=tl){
	b=l[hd],g=r[hd];
      //  cout<<b<<" "<<g<<" "<<dp[b][g]<<"\n";
        //cout<<"ha"<<b<<" "<<g<<"\n";
	for(int i=0;i<4;i++)
	{
	int nx=b+X[i],ny=g+Y[i];
	if(nx<=0||nx>h||ny<=0||ny>w)continue;
	if(dp[nx][ny]!=-1)continue;
	int cnt=0;
	for(int j=0;j<4;j++)
	{
	int nnx=nx+X[j],nny=ny+Y[j];
	if(nnx<=0||nnx>h||nny<=0||nny>w)continue;if(dp[nnx][nny]==-1)continue;
	cnt++;bz[cnt]=dp[nnx][nny];
	}sort(bz+1,bz+cnt+1);
	if(cnt<=1||bz[2]!=dp[b][g])continue;
	
	dp[nx][ny]=bz[2]+1;
	tl++;
	l[tl]=nx,r[tl]=ny;
	}
	hd++;
	}
	long long ans=0;
	for(int i=1;i<=h;i++)
	for(int j=1;j<=w;j++)
    {ans+=max(0,dp[i][j]);}
	cout<<ans<<"\n";
}
```

---

### 题解 12：题解：AT_abc413_f [ABC413F] No Passage

- 作者：lkjzyd20（UID 661638）
- 发布时间：2025-07-07 10:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i0ekez3b

### 思路

本题是一个二人博弈问题。

我们先假设高桥位于 $u$ 点，其周围有四个可达地 $v_{1\sim 4}$。从这些可达地出发到达目标所需的最优步数分别为 $dist(v_i)$。

首先高桥肯定希望移动到 $\min dist(v_i)$，青木又不是傻子。为了最大化步数，青木的最优策略就是**禁止高桥走向他最优的选择**。也就是说，青木会禁止通往 $\min dist(v_i)$。

因此，高桥被迫只能从剩下的三个方向中选择一个，他会选择其中 $dist(v_i)$ 选择次优的那个。

我们通过上帝视角可以知道，从 $u$ 出发到达目标所需的步数 $dist(u)$，等于可达点中第二小的 $dist(v_i)$ 加一。

## 代码实现

```cpp
#include <bits/stdc++.h>
#define int long long
#define rep(i, l, r) for (int i = l; i <= r; ++i)
#define per(i, r, l) for (int i = r; i >= l; --i)
using namespace std;
const int N = 3005;
int n, m, k;
int dist[N][N];
int cnt[N][N];
int dx[] = {-1, 1, 0, 0};
int dy[] = {0, 0, -1, 1};
deque<pair<int, int>> q;
main() {
	cin >> n >> m >> k;
	memset(dist, -1, sizeof dist);
	rep(i, 1, k) {
		int x, y;
		cin >> x >> y;
		dist[x][y] = 0;
		q.push_front({x, y});
	}
	int ans = 0;
	for (; !q.empty();) {
		auto [x, y] = q.front();
		q.pop_front();
		rep(i, 0, 3) {
			int xx = x + dx[i];
			int yy = y + dy[i];
			if (xx < 1 || xx > n || yy < 1 || yy > m || dist[xx][yy] != -1)
				continue;
			cnt[xx][yy]++;
			if (cnt[xx][yy] >= 2) {
				dist[xx][yy] = dist[x][y] + 1;
				q.push_back({xx, yy});
			}
		}
	}
	rep(i, 1, n) {
		rep(j, 1, m) {
			if (dist[i][j] != -1) {
				ans += dist[i][j];
			}
		}
	}
	cout << ans << '\n';
	return 0;
}
```

---

### 题解 13：题解：AT_abc413_f [ABC413F] No Passage

- 作者：Yiyi_52MIYEON1314（UID 814191）
- 发布时间：2025-07-06 12:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rlukcoyg

# 题意
给定 $h*w$ 的网格，上面有 $k$ 个必胜点。

高桥君每轮可以朝上下左右四个方向的任意一个走一步，如果走到必胜点里面，就成功。

而青木君则每轮限制一个方向高桥君无法通过。

高桥君的目标是让棋子以最少的移动次数到达目标格子。

青木君的目标是阻止棋子到达目标格子，如果无法阻止，则最大化移动步数。

求所有解的总步数和。

# 思路
不难发现一个性质，如果一个点的周围有两个及以上的必胜点，那么这个点也是必胜点。

青木君肯定会堵步数最小的那个必胜点，那么我们就走第二小的必胜点。

初始必胜点步数为 $0$，必胜点旁边的点走一步到达必胜点，所以步数为必胜点步数加 $1$，以此类推。  

但要注意还未成为必胜点之前步数要取最大值，因为小的会被青木君堵住。

统计每个必胜点的步数之和，因为这个点是一条成功路径上的点，所以也就是答案。

用`bfs`实现，具体看代码。

# 代码

```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define int long long
using namespace std;
const int N=3005;
int n,m,k,r,c,vis[N][N],d[N][N],ans,cnt[N][N];
queue<pair<int,int> > q;
int dx[]={0,0,1,-1},dy[]={1,-1,0,0};
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	cin>>n>>m>>k;
	for(int i=1;i<=k;i++){
		cin>>r>>c;
		vis[r][c]=1;//vis:是否是必胜点 
		q.push({r,c});
	}
	while(!q.empty()){
		int xx=q.front().first,yy=q.front().second;
		q.pop();
		for(int i=0;i<4;i++){
			int nx=xx+dx[i],ny=yy+dy[i];
			if(nx<1||ny<1||nx>n||ny>m||vis[nx][ny])continue;//超边界或已经是必胜点
			//d:到这个点要的步数  
			d[nx][ny]=max(d[nx][ny],d[xx][yy]+1);//肯定会堵最优的那个，那么我们只能走最大的 
			cnt[nx][ny]++;//有必胜点在旁边的个数 
			//有两个及以上的必胜点，堵一个还可以去剩下的 
			if(cnt[nx][ny]>=2){
				vis[nx][ny]=1;//这个点也是必胜点了 
				ans+=d[nx][ny];//是一条成功路径上的点 
				q.push({nx,ny});
			} 
		} 
	}
	cout<<ans;
	return 0;
}

```
### 谢谢！

---

### 题解 14：题解：AT_abc413_f [ABC413F] No Passage

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2025-07-06 21:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sx05ffih

# AT_abc413_f 题解

## 思路

为 $(i,j)$ 的位置定义 $a_{i,j}$，表示从 $(i,j)$ 出发最少走 $a_{i,j}$ 步可以胜利，若 $a_{i,j}=-1$，则表示无法胜利。

显然题目给出的 $k$ 个位置的 $a$ 值都为 $0$。

发现当一个点的上下左右方向有 $\ge 2$ 个点的 $a=0$，则该点走一步必胜，也就是挡住一个方向还有另外一个方向可以走。

于是继续往下推，当一个点的上下左右方向有 $\ge 2$ 个点的 $a \le 1$ 并存在 $a=1$ 的情况，则该点走两步必胜。

用广搜可以求出每一个点的 $a$ 值，相加即为答案。

## 代码

```cpp
const int N=3005;

int n,m,k;
int arr[N][N];
queue<pii> q;
int dx[]={0,1,0,-1};
int dy[]={1,0,-1,0};
map<pii,int> cnt;

bool check(int x,int y) {
    return x>=1 && x<=n && y>=1 && y<=m && !~arr[x][y];
}

void process() {
    int cur=arr[q.front().first][q.front().second];
    while (!q.empty()) {
        auto u=q.front(); q.pop();
        _rep(i,0,3) {
            int nx=u.first+dx[i],ny=u.second+dy[i];
            if (check(nx,ny)) cnt[pii{nx,ny}]++;
        }
    }
    vector<pii> del;
    _iter(it,cnt) {
        auto pos=it->first;
        int k=it->second;
        if (k>=2) arr[pos.first][pos.second]=cur+1,q.emplace(pos),del.emplace_back(pos);
    }
    _iter(it,del) cnt.erase(*it);
}

i32 main() {
    memset(arr,-1,sizeof(arr));
    read(n),read(m),read(k);
    while (k--) {
        int a,b;
        read(a),read(b);
        arr[a][b]=0;
        q.emplace(pii{a,b});
    }
    while (!q.empty()) process();
    int ans=0;
    // _rep(i,1,n) {
    //     _rep(j,1,m) writesp(arr[i][j]);
    //     putchar(10);
    // }
    _rep(i,1,n) _rep(j,1,m) if (~arr[i][j]) ans+=arr[i][j];
    write(ans);
    return 0;
}
```

---

