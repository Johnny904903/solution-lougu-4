# AT_s8pc_5_e Broken Skateboard

- 难度：提高+/省选−（difficulty=5）
- 标签：图论, 广度优先搜索 BFS, 最短路
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_s8pc_5_e

## 题目描述

编码员 E869120 正在考虑去溜冰场，溜冰场的大小为 $H \times W$ 。左上角单元格为 $(1,1)$ ，右下角单元格为 $(H,W)$ 。  
溜冰场由 $1$ 个球门单元格、一些冰单元格和一些混凝土单元格组成。

溜冰场的特征如下：

- 滑冰者在冰格上移动时方向一致。
- 滑冰者只有在停止时才能改变方向。
- 如果滑冰者滑到了球门单元，他/她就完成了比赛。但是，如果滑冰者来到滑冰场外，则无法完成游戏。

此外，他的滑板坏了，因此移动速度会发生如下变化：

- 移动一个格子需要 $k$ 秒。最初， $k$ 为 $1$ 。
- 如果滑板滑到水泥格上， $k$ 将增加 $1$ 。
- 他只能向 4 个方向移动：上、下、左、右。

他想知道每个起始格完成游戏所需的最短时间。  
请写出代替 E869120 的程序。

## 输入格式

在 $1$ 行中，给出了滑行链路 $H$ $W$ 的大小。  
从 $2$ 行到 $H+1$ 行，给出了滑行链路的状态。每个单元格的状态表示如下：

- `.` 表示该单元是冰单元。
- `#` 表示该单元格为混凝土单元格。
- `G` 表示该单元是目标单元。

## 输出格式

$d_{i,j}$ 表示从 $(i,j)$ 单元格开始计算的最短时间。如果他无法从 $(i,j)$ 单元格到达目标单元格，则 $d_{i,j}$ 的值为 $-1$ 。

## 样例

### 样例输入 #1

```text
6 6
......
.#....
......
......
......
...#.G
```

### 样例输出 #1

```text
-1 -1 -1 9 -1 5
-1 -1 -1 8 -1 4
-1 -1 -1 7 -1 3
-1 -1 -1 6 -1 2
-1 -1 -1 5 -1 1
7 6 5 2 1 0
```

### 样例输入 #2

```text
1 8
#####G##
```

### 样例输出 #2

```text
15 10 6 3 1 0 1 3
```

### 样例输入 #3

```text
9 9
....#..#.
#........
....#....
.#......#
...###...
##....#.#
....#...#
#....#...
.#.#..#.G
```

### 样例输出 #3

```text
54 37 52 29 38 38 17 53 18
43 36 60 28 37 37 16 65 17
40 35 38 27 26 36 15 39 16
35 22 21 20 19 18 14 16 10
28 27 26 16 16 25 13 36 9
28 17 16 15 14 13 7 9 5
18 17 16 14 8 7 6 5 2
41 22 52 13 15 37 5 51 1
22 14 13 7 6 5 2 1 0
```

## 提示

- $1 \leq H \leq 777$ .
- $1 \leq W \leq 777$ .
- 具体单元的数量不超过 $7 \ 777$ 。
- 目标单元的数量正好是 $1$ 。

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_s8pc_5_e Broken Skateboard

- 作者：Sonetto37（UID 2055026）
- 发布时间：2026-05-11 11:23
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/veuv4xy9

### 思路

我们考虑对于每个石块连边，将其四个正方向的石块进行连边，同时也需要与 `G` 当作石块。

因为从一个方块到 `G` 不等价于 `G` 到这个方块，所以我们只能枚举 `G` 到某个方块的经过石块的个数。

我只需要统计每个石块到 `G` 的最小步数，同时易证得，最小步数为 $\min(C+1, n+m)$。

那么冰块呢？

冰块只是在石块的基础上加的，如果同行同列的石块都达不到 `G`，这个冰块也肯定达不到 `G`。

所以计算完石块到 `G` 的最小时间后，枚举石块，再其枚举同行同列的冰块统计答案即可。

但是此时的时间复杂度为 $O((H+W)C\log(C))$。

瓶颈在于 dijkstra 中的优先队列。

我们发现朴素版 dijkstra 时间复杂度更优，只有 $\min(C+1, H+W)$ 步数，$C$ 个点，常数为 $4$。

所以只用使用朴素版 dijkstra 即可。

这里需要注意的是，这里是多层最短路，不能每次找最小值进行比较，而是所有的点进行松弛。

然后就做完了。

### Code

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 1e3+10;
const int C = 8e3+10;

struct node {
	int v, w;
};

int n, m;
int a[N][N];

int dfn[N][N], cur;
pair<int, int> id[C];

int st;
int s, e;

int cnt;
vector<node> g[C];

int d[C][2*N];

int output[N][N];

__inline void bfs() {
	for (int i = 1;i<= min(cnt+1, n+m)+1;i++) {
		d[st][i] = 0;
	}
	for (int i = min(cnt+1, n+m)+1;i>= 2;i--) {
		for (int j = 1;j<= cnt;j++) {
			if (d[j][i] == 0x3f3f3f3f) continue;
            
			for (auto kv : g[j]) {
				d[kv.v][i-1] = min(d[kv.v][i-1], kv.w*i + d[j][i]);
			}
		}
	}
}

signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	cin >> n >> m; char ch;
	for (int i = 1;i<= n;i++) {
		for (int j = 1;j<= m;j++) {
			cin >> ch;
			if (ch == '.') a[i][j] = 1;
			else if (ch == '#') a[i][j] = 2, cnt++;
			else a[i][j] = 2, s = i, e = j, cnt++;
			if (a[i][j] != 2) continue;
			dfn[i][j] = ++cur, id[cur] = {i, j};
			if (i == s && j == e) st = cur;
		}
	} // 下面在进行连边
    int last = 0, k = 0;
	for (int i = 1;i<= n;i++) {
		last = 0, k = 0;
		for (int j = 1;j<= m;j++) {
			if (a[i][j] != 2) continue;
			if (last != 0) g[dfn[i][j]].push_back({last, j-k});
			last = dfn[i][j], k = j;
		}
		last = 0, k = 0;
		for (int j = m;j>= 1;j--) {
			if (a[i][j] != 2) continue;
			if (last != 0) g[dfn[i][j]].push_back({last, k-j});
			last = dfn[i][j], k = j;
		}
	}
	for (int j = 1;j<= m;j++) {
		last = 0, k = 0;
		for (int i = 1;i<= n;i++) {
			if (a[i][j] != 2) continue;
			if (last != 0) g[dfn[i][j]].push_back({last, i-k});
			last = dfn[i][j], k = i;
		} last = 0, k = 0;
		for (int i = n;i>= 1;i--) {
			if (a[i][j] != 2) continue;
			if (last != 0) g[dfn[i][j]].push_back({last, k-i});
			last = dfn[i][j], k = i;
		}
	}
	memset(output, 0x3f, sizeof output);
	memset(d, 0x3f, sizeof d);
	bfs();
	for (int i = 1;i<= cur;i++) { // 统计所有点的答案
		int x = id[i].first, y = id[i].second;
		int ny = y; output[x][y] = min(output[x][y], d[dfn[x][y]][1]); ny--;
		int dis = d[dfn[x][y]][1];
		while ((ny + 1 == y || a[x][ny+1] != 2) && ny > 0) {
			output[x][ny] = min(output[x][ny], dis + y - ny);
			ny--;
		} ny = y; ny++;
		while ((ny - 1 == y || a[x][ny-1] != 2) && ny <= m) {
			output[x][ny] = min(output[x][ny], dis + ny - y);
			ny++;
		} int nx = x; nx--;
		while ((nx+1 == x || a[nx+1][y] != 2) && nx > 0) {
			output[nx][y] = min(output[nx][y], dis + x - nx);
			nx--;
		} nx = x; nx++;
		while ((nx-1 == x || a[nx-1][y] != 2) && nx <= n) {
			output[nx][y] = min(output[nx][y], dis + nx - x);
			nx++;
		}
	}
	for (int i = 1;i<= n;i++) {
		for (int j = 1;j<= m;j++) {
			if (output[i][j] == 0x3f3f3f3f) printf("%d ", -1);
			else printf("%d ", output[i][j]);
		} printf("\n");
	}
	return 0;
}
```

---

### 题解 2：题解：AT_s8pc_5_e Broken Skateboard

- 作者：Abczzzzz（UID 1289859）
- 发布时间：2026-05-10 22:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a6ia0rcb

考虑从终点开始扫，设 $f_{i,j}$ 为走到第 $i$ 个点，当前边权为 $j$。发现需要枚举初始边权，复杂度为 $\mathcal{O}(C^3)$。考虑还是正着建边，发现这个图的点边量级都是 $\mathcal{O}(C^2)$，而不同路径长度实际上可以表示成**多终点**最短路问题，把所有终点放在初始 pq 里 dij，复杂度 $\mathcal{O}(C^2 \log C^2)$。我们需要少一个 log。观察到这个图是一个 **DAG**，在 DAG 上 DP 求，复杂度降到 $\mathcal{O}(C^2)$。

---

### 题解 3：题解：AT_s8pc_5_e Broken Skateboard

- 作者：liuliucy（UID 551133）
- 发布时间：2024-11-25 10:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xbklhokg

考虑从终点开始倒着搜，难点就在记录经过井号的时间。

发现经过井号 $k$ 只会加一，所以我们记录从终点到当前点的距离，每次经过井号将 $t+dist$，跑记忆化广搜即可。


```cpp
#include<bits/stdc++.h>
using namespace std;
int a[1001][1001];
int n,m;
struct xx{
	int len,dist,x,y,w;
};
const int dx[]={1,-1,0,0},
		  dy[]={0,0,1,-1};
queue<xx>q;
int f[4][1001][1001];
int stx,sty;
void bfs(){
	memset(f,0x3f,sizeof(f));
	for(int i=0;i<4;i++)q.push({0,0,stx,sty,i}),f[i][stx][sty]=0;
	while(!q.empty()){
		auto [len,dist,x,y,w]=q.front();q.pop();
		for(int i=0;i<4;i++){
			int nx=x+dx[i],ny=y+dy[i];
			if(nx<1||nx>n||ny<0||ny>m)continue;
			if(a[x][y]==0&&w==i){
				if(f[w][nx][ny]>dist+len+1){
					f[w][nx][ny]=dist+len+1;
					q.push(xx{len+1,dist,nx,ny,w});
				}
			}
			else if(a[x][y]==1){
				if(f[i][nx][ny]>dist+2*len+1){
					f[i][nx][ny]=dist+2*len+1;
					q.push(xx{len+1,dist+len,nx,ny,i});
				}
			}
		}
	}
}
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			char s=getchar();
			while(s!='.'&&s!='#'&&s!='G')s=getchar();
			if(s=='G')a[i][j]=0,stx=i,sty=j;
			if(s=='#')a[i][j]=1;
		}
	}
	bfs();
	for(int i=1;i<=n;i++,putchar('\n')){
		for(int j=1;j<=m;j++){
			int ans=1e9;
			for(int k:{0,1,2,3})ans=min(ans,f[k][i][j]);
			printf("%d ",ans<1e9?ans:-1);
		}
	}

}
```

---

### 题解 4：题解：AT_s8pc_5_e Broken Skateboard

- 作者：COsm0s（UID 526017）
- 发布时间：2024-11-29 08:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ud8sgf42

最短路好题。

题目求所有点到终点的最短路，不妨转换成从终点开始拓展。但是这样有个小问题，就是水泥格的处理。

我们发现走到设为 $(i,j)$ 的水泥格后，$(i,j)\to (ex,ey)$ 的路径上，每条边加一。再次转化为每次走到一个水泥格对答案的贡献即为**从当前点到终点的边数**。

那只要在跑搜索的时候多记录一维当前点到终点的边数即可。

然后就是一个非常经典的记搜，也就是记录当前点坐标以及从哪个方向进入当前点，直接 BFS 即可。


```cpp
int dx[4] = {0, 1, -1, 0};
int dy[4] = {-1, 0, 0, 1};
struct State {
  int x, y, d;
  int c;
  int w;
};
string S[778];
int len[778][778][5];
void Solve() {
  int H, W;
  cin >> H >> W;
  int res = 0;
  int gx, gy;
  for (int i = 0; i < H; i++) {
    cin >> S[i];
    for (int j = 0; j < W; j++) {
      for (int k = 0; k < 4; k++) len[i][j][k] = (1ll << 60);
      if (S[i][j] == 'G') {
        gx = i;
        gy = j;
      }
    }
  }
  queue<State> qu;
  State cur;
  cur.x = gx;
  cur.y = gy;
  cur.c = 0;
  cur.w = 0;
  for (int k = 0; k < 4; k++) {
    cur.d = k;
    qu.push(cur);
  }
  State ne;
  while (qu.size()) {
    cur = qu.front();
    qu.pop();
    if (cur.x < 0 || cur.x >= H || cur.y < 0 || cur.y >= W) continue;
    if (len[cur.x][cur.y][cur.d] > cur.w) {
      len[cur.x][cur.y][cur.d] = cur.w;
      if (S[cur.x][cur.y] != '#') {
        ne.x = cur.x + dx[cur.d];
        ne.y = cur.y + dy[cur.d];
        ne.d = cur.d;
        ne.w = cur.w + 1;
        ne.c = cur.c + 1;
        qu.push(ne);
      } else {
        for (int k = 0; k < 4; k++)
          len[cur.x][cur.y][k] = min(len[cur.x][cur.y][k], cur.w);
        ne.w = cur.w + cur.c + 1;
        ne.c = cur.c + 1;
        for (int k = 0; k < 4; k++) {
          if ((k + cur.d != 3)) {
            ne.x = cur.x + dx[k];
            ne.y = cur.y + dy[k];
            ne.d = k;
            qu.push(ne);
          }
        }
      }
    }
  }
  for (int i = 0; i < H; i++) {
    for (int j = 0; j < W; j++) {
      int mn = min(min(len[i][j][0], len[i][j][1]), min(len[i][j][2], len[i][j][3]));
      if (mn == (int)1ll << 60) mn = -1;
      cout << mn << ' ';
    }
    cout << '\n';
  }
}
```

---

