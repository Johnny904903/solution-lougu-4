# AT_abc460_d [ABC460D] Repeatedly Repainting

- 难度：提高+/省选−（difficulty=4）
- 标签：模拟, 广度优先搜索 BFS
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc460_d

## 题目描述

有一个 $H$ 行 $W$ 列的网格，其中第 $i$ 行第 $j$ 列的单元格被称为单元格 $(i,j)$。

所有单元格都被涂上了黑白两种颜色，网格被描述为 $H$ 个长度为 $W$ 的字符串 $S_1,S_2,...,S_H$。如果 $S_i$ 的第 $j$ 个字符为 `.`，则单元格 $(i,j)$ 为白色；如果 $S_i$ 的第 $j$ 个字符为 `#`，则单元格 $(i,j)$ 为黑色。

你需要执行 $10^{100}$ 次操作。

- 规则同时适用于所有单元格。
  
   - 对于一个白色的单元格，当且仅当它相邻的单元格中至少有一个是黑色，它就会变成黑色。这里的“相邻”指的是一个单元格 $(x^\prime,y^\prime)$ 在另一个单元格 $(x,y)$ 的 $8$ -邻域上，也就是说，$\max(|x-x^\prime|,|y-y^\prime|)=1$。
   - 对于一个黑色的单元格，它会变成白色。

求操作后所有单元格的颜色情况。

## 输入格式

输入以如下格式给出。
> $H$ $W$ $S_1$ $S_2$ $...$ $S_H$

## 输出格式

输出 $H$ 行，每行一个长度为 $W$ 的字符串，由 `.` 和 `#` 组成，表示 $10^{100}$ 次操作后网格的颜色情况。

如果单元格 $(i,j)$ 为白色则在第 $i$ 行第 $j$ 列输出 `.`，如果为黑色则在第 $i$ 行第 $j$ 列输出 `#`。

## 样例

### 样例输入 #1

```text
3 4
#.#.
.#..
#...
```

### 样例输出 #1

```text
#.#.
.#..
#..#
```

### 样例输入 #2

```text
3 3
###
###
###
```

### 样例输出 #2

```text
...
...
...
```

### 样例输入 #3

```text
5 7
.#.....
.......
..#....
.......
....#..
```

### 样例输出 #3

```text
.#.##.#
....#..
#.#.###
#.....#
###.#.#
```

## 提示

### 样例 1 解释
初始网格如下：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc460_d/b7515d0b38343efe953e00e9f748df4111fc871b0f5d96a1e0599c056e2b5738.png)

经过 $1$ 次操作后，网格如下：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc460_d/2d66d204efe0230fd36699eef39ed5b1d96e7e995dd5add71f5db964b011b208.png)

经过 $10^{100}$ 次操作后，网格如下：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc460_d/a7514ca3012c64aff586842351ebb1a0c4b2e07a85878ea58285fffc97b61eeb.png)

### 数据范围

- $1\leq H\times W\leq10^6$
- $H$  和  $W$  为正整数。
- $S_i$  为长度为 $W$ 的字符串，由 `.` 和 `#` 构成。

## 题解（共 23 篇，已抓取 23 篇）

### 题解 1：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-05-31 15:57
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/zl7htnp1

注意到在若干次操作后，图的状态一定是在二个相同或互补（即对于每个位置，其在一个状态中为 `#`，在另一个状态中为 `.`）状态里循环的。

考虑为什么会这样子。发现对于一个 `#` 号，若其有在四周的 `.`，则其会在下一次变为 `.`，再下一次会变为 `#`，循环往复。故该点最终状态一定为 `#`，具体可见样例。

对于 `.`，我们可以发现其状态取决于与其距离最近的 `#` 距离的奇偶性。若为奇数，则最终状态一定为 `.`，否则为 `#`。

如果一个 `#` 号其周围没有别的 `.`，那么在其变为 `.` 后就没有新的 `#` 将其变为 `.`。故其最终状态取决于其周围其他 `#` 的状态，相当于一个 `.`。那么我们就可以把所有这样的 `#` 变成 `.` 后再做就行了。注意找这种 `#` 号的时候一定要先全部找到再进行变化。

然后我们对所有剩下的 `#` 做一个多源 bfs 即可。

:::success[AC code]

```
#include<bits/stdc++.h>
using namespace std;
const int N=1000002,fx[8]={0,1,0,-1,1,1,-1,-1},fy[8]={1,0,-1,0,1,-1,1,-1};
int h,w;
string s[N];
vector<int>f[N];
inline void bfs()
{
	queue<pair<int,int> >q;
	for(int i=1;i<=h;i++)for(int j=1;j<=w;j++)
		if(s[i][j]=='#')q.push({i,j}),f[i][j]=0;
	while(!q.empty())
	{
		int x=q.front().first,y=q.front().second;
		q.pop();
		for(int i=0;i<8;i++)
		{
			int xx=x+fx[i],yy=y+fy[i];
			if(xx<1||xx>h||yy<1||yy>w||f[xx][yy]!=-1)continue;
			f[xx][yy]=f[x][y]+1,q.push({xx,yy});
		}
	}
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin>>h>>w;
	for(int i=1;i<=h;i++)cin>>s[i],s[i]=' '+s[i]+' ';
	for(int i=1;i<=w+2;i++)s[0]+=' ',s[h+1]+=' ';
	for(int i=0;i<=h+1;i++)for(int j=0;j<=w+1;j++)f[i].push_back(-1);
	queue<pair<int,int> >q;
	for(int i=1;i<=h;i++)for(int j=1;j<=w;j++)if(s[i][j]=='#') 
	{
		bool flag=1;
		for(int k=0;k<8;k++)if(s[i+fx[k]][j+fy[k]]=='.')
		{
			flag=0;
			break;
		}
		if(flag)q.push({i,j});
	}
	while(!q.empty())
	{
		int x=q.front().first,y=q.front().second;
		q.pop();
		s[x][y]='.';
	}
	bfs();
	for(int i=1;i<=h;i++)
	{
		for(int j=1;j<=w;j++)putchar(f[i][j]%2==0?'#':'.');
		putchar('\n');
	}
	return 0;
}
```

:::

我还是很讨厌 $H\times W\le10^6$ 这种东西。

---

### 题解 2：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：RpInfinity（UID 1732231）
- 发布时间：2026-06-01 06:59
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/xqwdacih

好阴间的 D，没过，呜呜呜……

## 思路

先手玩一下样例，可以发现，在经过一定次数的模拟后会进入一个循环，周期为 $2$。

直接模拟找出循环应该是不行的，会 TLE。~~我因为这个 WA 了 4 发~~

我们考虑一个有且只有一个黑点的很大很大的网格图：

::::info[很大很大的网格图]
```
...................
...................
...................
........#..........
...................
...................
...................
```
::::

那么，这个的变化的过程就类似于一个一圈一圈的波纹（`#`），我们发现这个波纹是和**切比雪夫距离的奇偶性**有关。

而一整张图中，不同的黑点，也是类似的处理。

可这样会 WA。

考虑下面这个例子：

::::info[小的网格图]
```
##.
```
::::

我们上面的算法正常跑的话，会出问题，手玩一下可以发现，这两个 `#` 会在第一轮互相抵消，也就影响了我们的程序所计算的奇偶性。

所以我们先跑一轮，消掉图中这些连续的两个 `#` 即可。

代码如下：

::::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define inl inline
#define fi first
#define se second
#define Cst constexpr
#define INF 1000000010  // 一定得是偶数，确保无起点时输出 '.'
#define LINF 0x3f3f3f3f3f3f3f3f
#define pb push_back
#define eb emplace_back
#define ppc(x) __builtin_popcount(x)
#define All(x) (x).begin(), (x).end()
#define mems(x, v) memset((x), (v), sizeof(x))
#define memc(x, y) memcpy((x), (y), sizeof(x))

using LL = long long;
using ULL = unsigned long long;
using pii = pair<int, int>;
using pLL = pair<LL, LL>;

Cst int dx[] = {1, 0, -1, 0, 1, -1, -1, 1};
Cst int dy[] = {0, 1, 0, -1, 1, 1, -1, -1};
auto fIO = []() {
    return cin.tie(0)->sync_with_stdio(0), 0;
}();

int n, m;
bool In(int x, int y) { return x >= 0 && x < n && y >= 0 && y < m; }

void Solve() {
    cin >> n >> m;
    vector<string> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];

    vector<string> b(n, string(m, '.'));
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < m; ++j)
            if (a[i][j] == '#')
                for (int k = 0; k < 8; ++k) {
                    int nx = i + dx[k], ny = j + dy[k];
                    if (In(nx, ny) && a[nx][ny] == '.')
                        b[nx][ny] = '#';
                }
    a = move(b);

    vector<vector<int>> D(n, vector<int>(m, INF));
    queue<pii> q;
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < m; ++j)
            if (a[i][j] == '#') {
                D[i][j] = 0;
                q.emplace(i, j);
            }

    while (!q.empty()) {
        auto [i, j] = q.front(); q.pop();
        for (int k = 0; k < 8; ++k) {
            int x = i + dx[k], y = j + dy[k];
            if (In(x, y) && D[x][y] == INF) {
                D[x][y] = D[i][j] + 1;
                q.emplace(x, y);
            }
        }
    }

    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j)
            cout << (D[i][j] % 2 == 0 ? '.' : '#');
        cout << '\n';
    }
}

int main() {
    int T = 1;
    while (T--) Solve();
}
```
::::

---

### 题解 3：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：Bestart（UID 1062290）
- 发布时间：2026-05-31 11:34
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/u4dx2v2w

纪念一下少有的没场切的 D。

---

观察性质：对于一个黑色点，它会呈现黑/白交替的情况。

这是因为一个黑点在它的八领域的八领域中，所以只要能够把黑点扩散出去，那么就可以扩散回来。

:::info[例]

原图：

```plain
...
.#.
...
```

操作一次后：

```plain
###
#.#
###
```

操作两次后：

```plain
...
.#.
...
```

再如：

```plain
#.
```

操作一次后：

```plain
.#
```

操作两次后：

```plain
#.
```

:::

有一个特例：

```plain
###
###
###
```

你会发现最中间的 `#` 因为一次操作后周围全部变成了滚木 `.`，所以它就不能变回来。

对于这种无法变回的情况，容易发现在操作一次后这个情况就会消失，便不用特判。当然如果判掉上面的特例，就不需要提前操作一次了。

:::info[关于特判]

先把最显然的整个图为黑色的判掉。

然后手玩一下含有 $n\times m$ 的黑点矩阵子图的性质。

对于这个**子矩阵**的第 $i$ 行第 $j$ 列，在答案中会有如下表现：

1. $i+j$ 为偶数：答案处为黑色。
2. $i+j$ 为奇数：答案处为白色。

但是这样其实很难特判，你还需要写一个小模拟来求出多个最大子矩阵并按上述格式修正答案。

这样的小模拟已经足以出进洛谷入门赛 G 题了，与其模拟特判，不如先操作一次避免这种情况。

:::

接下来考虑没有特例的情况（上面已经判掉或处理掉了）。

对于一个点，计算离它最近的黑点与它的八领域距离（即切比雪夫距离）。记为 $x$。

容易发现在那个黑点到该点的路径上所有点都交替呈黑/白色。于是得到该点第一次被染成黑色是在第 $x$ 次操作后。同时剩下时候交替变为黑/白色。

如果事先进行了一次操作，那么最后的答案就是第 $10^{100}-1$ 次操作（奇无限次）的结果。反之，则为第 $10^{100}$ 次操作（偶无限次）的结果。

一个点在第 $x$ 次操作后被染成黑色，那么在第 $y\ (y\geq x)$ 次操作后，如果 $x,y$ 奇偶性相同，则为黑色，否则为白色。

于是能够算出最终答案。

:::success[代码]

[ATcoder 提交记录](https://atcoder.jp/contests/abc460/submissions/76296288)。

```cpp
/*

Start Code At 2026-05-30 20:29:00 .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf , 1 , fread_cnt , stdin) , p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db    = double ;
using i128  = __int128 ;
using ll    = long long ;
using ldb   = long double ;
using uint  = unsigned int ;
using ui128 = unsigned __int128 ;
using ull   = unsigned long long ;
using PII   = pair <uint , uint> ;

#define inline
//#define int long long

mt19937 rnd( chrono :: system_clock :: now() .time_since_epoch() .count() ) ;

const uint fread_cnt = 1 << 20 | 10 ;
const uint mod = 998244353 ;
const uint MN = 1e6 + 10 ;
const int inf = 1e9 + 7 ;
//const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template <typename T = int>
inline T read() 
{
	bool f = 0 ;  T x = 0 ;  char ch = gc() ;
	
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	
	return f ? -x : x ;
}


string s ;
vector< vector<uint> > mp , las , vis , val ;

uint n , m ;

inline bool inmap (uint x , uint y) 
{
	if(x < 1 || x > n || y < 1 || y > m)  return 0 ;
	return 1 ;
}

int dx[] = {0 , 0 ,  0 , 1 , 1 ,  1 , -1 , -1 , -1} ;
int dy[] = {0 , 1 , -1 , 0 , 1 , -1 ,  0 ,  1 , -1} ;

inline void bfs () 
{
	queue< pair<PII , uint> > q ;
	
	for(uint i = 1 ; i <= n ; ++ i) 
		for(uint j = 1 ; j <= m ; ++ j) 
			if(mp[i][j])  q .push({(PII) {i , j} , 0}) , vis[i][j] = 1 , val[i][j] = 0 ;
	
	while(!q .empty()) 
	{
		pair<PII , uint> now = q .front() ;   q .pop() ;
		
		PII point = now .first ;
		
		uint x = point .first , y = point .second , step = now .second ;
		
		for(uint i = 1 ; i <= 8 ; ++ i) 
		{
			uint nx = x + dx[i] ;
			uint ny = y + dy[i] ;
			
			if(inmap(nx , ny) && !vis[nx][ny])  q .push({(PII) {nx , ny} , (step + 1) % 2}) , vis[nx][ny] = 1 , val[nx][ny] = (step + 1) % 2 ;
		}
	}
}


inline void work(uint x , uint y) 
{
	if(inmap(x , y) && !las[x][y])  mp[x][y] = 1 ;
}

/*
9 9
.........
.........
..#####..
..#####..
..#####..
..#####..
..#####..
.........
.........


6 6
......
.####.
.####.
.####.
.####.
......


5 6
......
.####.
.####.
.####.
......


8 9
.........
.........
..#####..
..#####..
..#####..
..#####..
.........
.........


8 9
.........
.#.......
.######..
.######..
#.#####..
..######.
....##.#.
.........
*/


inline bool solve() 
{
	
	cin >> n >> m ;
	
	mp  .resize(n + 1 , vector<uint>(m + 1 , 0)) ;
	las .resize(n + 1 , vector<uint>(m + 1 , 0)) ;
	vis .resize(n + 1 , vector<uint>(m + 1 , 0)) ;
	val .resize(n + 1 , vector<uint>(m + 1 , 0)) ;
	
	for(uint i = 1 ; i <= n ; ++ i) 
	{
		cin >> s ;
		
		for(uint j = 1 ; j <= m ; ++ j)  mp[i][j] = s[j - 1] == '#' ;
	}
	
//	bool ok = 1 ;
//	
//	for(uint i = 1 ; i <= n ; ++ i) 
//		for(uint j = 1 ; j <= m ; ++ j) 
//			if(mp[i][j] != 1)  ok = 0 ;
//	
//	if(ok) 
//	{
//		for(uint i = 1 ; i <= n ; ++ i , cout << '\n') 
//			for(uint j = 1 ; j <= m ; ++ j)  cout << '.' ;
//		
//		return 0 ;
//	}
	
//	/*
	las = mp ;
	mp .clear() ;
	mp .resize(n + 1 , vector<uint>(m + 1 , 0)) ;
	
	for(uint i = 1 ; i <= n ; ++ i)  for(uint j = 1 ; j <= m ; ++ j)  if(las[i][j])
	{
		work(i , j - 1) ;
		work(i , j + 1) ;
		
		work(i - 1 , j) ;
		work(i - 1 , j - 1) ;
		work(i - 1 , j + 1) ;
		
		work(i + 1 , j) ;
		work(i + 1 , j - 1) ;
		work(i + 1 , j + 1) ;
	}
//	*/
	
//	cout << '\n' ;
//	
//	for(uint i = 1 ; i <= n ; ++ i , cout << '\n') 
//		for(uint j = 1 ; j <= m ; ++ j)  cout << (mp[i][j] ? '#' : '.') ;
	
	bfs() ;
	
//	for(uint i = 2 ; i < n ; ++ i) 
//		for(uint j = 2 ; j < m ; ++ j) 
//			if(mp[i][j] && mp[i][j - 1] && mp[i][j + 1]) 
//			if(mp[i - 1][j] && mp[i - 1][j - 1] && mp[i - 1][j + 1]) 
//			if(mp[i + 1][j] && mp[i + 1][j - 1] && mp[i + 1][j + 1]) 
//				val[i][j] = 1 ;
	
//	cout << '\n' ;
	
	for(uint i = 1 ; i <= n ; ++ i , cout << '\n') 
		for(uint j = 1 ; j <= m ; ++ j)  cout << (val[i][j] ? '#' : '.') ;
	
	return 0 ;
}

signed main()
{
//	freopen(".in" , "r" , stdin) ;
//	freopen(".out" , "w" , stdout) ;
	
	cin.tie(0) -> sync_with_stdio(0) ;
	
//	system("fc .out .ans") ;
	
//	int t = 1 ;   cin >> t ;   while(t --)  solve() ;
	
//	while(!solve()) ;
	
	solve() ;
	
	return 0 ;
}
```

:::

---

### 题解 4：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：GZXUEXUE（UID 1047598）
- 发布时间：2026-05-31 11:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/4wicuj9p

### 写在前面

![img.ong](https://cdn.luogu.com.cn/upload/image_hosting/576bd98y.png)

我说 E < D 你信吗。

### 提示

建议先阅读提示，独立思考，再查看题解。

:::info[提示 0]
先考虑特殊情况。
:::

:::info[提示 1]
题目说要执行 $10^{100}$ 次操作，那么这个东西最后肯定是有规律的。先手玩一下样例……

```
#.#.
.#..
#...
```

```
.#.#
#.##
.##.
```

```
#.#.
.#..
#..#
```

……嗯？
:::

:::info[提示 2]
手玩之后，你会发现这种操作会从每一个黑白相邻的边界向外扩散。那么，如果我们求出了某个格子离最近的这个边界的距离，就……
:::

:::info[提示 3]
边界上的格子在第 $1$ 次操作后就翻转了，与边界距离为 $1$ 的格子也会翻转，在第 $2$ 次操作时之前边界格子又会翻转回来……\
最终，在偶数次操作后，哪些格子颜色会与初始相反呢？
:::

### 题解

先特判特殊情况。

如果所有格子颜色相同的话……

- 全黑 \
  第 $1$ 次操作后会全变白，接着转化为下面一种情况。
- 全白 \
  不难发现所有操作都不改变颜色，最后还是全白。

因此这两种全输出 `.` 即可。

---

然后我们考虑一般情况。

首先，手玩样例后，我们不难发现，第 $1$ 次就被翻转颜色的肯定是两个相邻的格子颜色不同的情况，然后每次操作都会是这样。\
为叙述方便，下称两个相邻的不同颜色的格子为**边界**。

不妨设 $d_{i,j}$ 为格子 $(i,j)$ 到最近的边界的**坐标差值绝对值的最大值**（下称距离）。不难发现，在 $10^{100}$ 次操作后，最终颜色仅由 $d_{i,j}$ 的奇偶性决定。

- 如果 $d_{i,j}$ 为偶数，那么它经历了偶数次翻转，最终颜色与初始颜色相同；
- 如果 $d_{i,j}$ 为奇数，那么它经历了奇数次翻转，最终颜色与初始颜色相反。

:::success[证明]
从边界开始，每次操作会将翻转操作向内部传播一圈，并且传播时原本的边界又会再次翻转。

那么，对于距离为 $k$ 的格子，它在第 $k$ 次操作时被边界影响并翻转，之后每隔一次操作都会翻转一次，因为它相邻的格子也在翻转。

因此经过 $10^{100}$ 次操作后，它被翻转了 $10^{100} + 1 - k$ 次，此时翻转次数的奇偶性只与 $k$ 的奇偶性相关。
:::

因此我们只需要求出每个格子的 $d_{i,j}$ 就可以了，使用 BFS 即可。

时间复杂度 $O(H \times W)$。

:::success[代码]{open}
注意题目只给了 $H \times W$ 的范围，开 $10^6 \times 10^6$ 大小的数组显然会爆炸。考虑使用 vector。

```cpp line-numbers
# include <iostream>
# include <cstring>
# include <vector>
# include <queue>
using namespace std;
const int dx[] = {-1,-1,-1,0,0,1,1,1};
const int dy[] = {-1,0,1,-1,1,-1,0,1};
int n,m;
int main(){
    ios::sync_with_stdio(0); cin.tie(0),cout.tie(0);
    cin >> n >> m;
    vector<string> mp(n + 5);    
    for (int i = 1;i <= n;i++) cin >> mp[i],mp[i] = " " + mp[i];
    queue<pair<int,int>> q;
    vector<vector<int>> dis(n + 5,vector<int>(m + 5,-1));    
    for (int i = 1;i <= n;i++){
        for (int j = 1;j <= m;j++){
            bool falg = 0;
            for (int d = 0;d < 8;d++){
                int tx = i + dx[d],ty = j + dy[d];
                if (tx > 0 && tx <= n && ty > 0 && ty <= m && mp[tx][ty] != mp[i][j]){
                    falg = 1;
                    break;
                }
            }if (falg){
                dis[i][j] = 0;
                q.push({i,j});
            }
        }
    }if (q.empty()){
        for (int i = 1;i <= n;i++){ for (int j = 1;j <= m;j++) cout << '.'; cout << "\n"; }
        return 0;
    }while (!q.empty()){
        int i = q.front().first,j = q.front().second;
        q.pop();
        int cur = dis[i][j] + 1;
        for (int d = 0;d < 8;d++){
            int tx = i + dx[d],ty = j + dy[d];
            if (tx > 0 && tx <= n && ty > 0 && ty <= m && dis[tx][ty] == -1){
                dis[tx][ty] = cur;
                q.push({tx,ty});
            }
        }
    }for (int i = 1;i <= n;i++){
        string qwq;
        for (int j = 1;j <= m;j++) qwq += ((dis[i][j] & 1) ? (mp[i][j] == '#' ? '.' : '#') : mp[i][j]);
        cout << qwq << '\n';
    }return 0;
}
```
:::

---

### 题解 5：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-31 13:11
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tkuadwp6

场中看到做出 d 可以拿金 perf 时我 be like：

花了一万年过 d 后发现现在才过 d 要掉大分了的我 be like：

发现 F 在我的 todolist 上我 be like：

---

容易发现黑白相接黑一定黑白一定白，因为这两个注定异色并且跑偶数轮所以状态不变。

不接的黑画个图发现第一轮过后全部变白，然后和周围的已确定的不同层的点异色。从贴着确定是黑的点来说，这两个点从第二轮开始就注定不同，于是最后是白色的。那么被这类点包围就是黑色，以此类推。

于是可以直接跑搜索按距离分层来判。

白同理，注定是白色的点被染黑后其包围的不直接接触的点就会与其异色，所以最后呈现黑色。

注意到这个东西判定距离的方式显然可以直接划归到和黑一起做，因此跑多源 bfs 处理最短路，长度是偶数的就是黑色，否则是白色。

全图同色特判一下，结果必定全白。

```cpp
#include<bits/stdc++.h>
#define eps (1e-12)
#define inf ((int)1e18)
#define lowbit(x) ((x)&(-(x)))
#define mod 998244353
#define int long long
#define N 200005
using namespace std;
inline char get_char(bool op);
inline int read();
inline void print(int x);
inline int qpow(int a,int b=mod-2);
inline int gcd(int a,int b);
string s[1000004];
int gx[]={1,-1,0,0,1,-1,1,-1};
int gy[]={1,-1,1,-1,0,0,-1,1};
inline void solve(){
    int n,m;
    cin>>n>>m;
    vector<vector<int>>dis(n+5,vector<int>(m+5,0));
    vector<vector<bool>>vis(n+5,vector<bool>(m+5,0));
    int sum=0;
    for(int i=1;i<=n;i++){
        cin>>s[i];
        for(int j=1;j<=m;j++){
            char c=s[i][j-1];
            sum+=c=='#';
        }
    }
    if(sum==n*m||sum==0){
        for(int i=1;i<=n;i++,cout<<'\n')
        for(int j=1;j<=m;j++)
        cout<<'.';
        return;
    }
    queue<pair<int,int>>q;
    for(int i=1;i<=n;i++)
    for(int j=1;j<=m;j++)
    if(s[i][j-1]!='.')
    for(int k=0;k<8;k++){
        int nx=i+gx[k];
        int ny=j+gy[k];
        if(nx>=1&&nx<=n&&ny>=1&&ny<=m)
        if(s[nx][ny-1]=='.'){
            vis[i][j]=1,q.push({i,j});
            break;
        }
    }
    while(!q.empty()){
        int x=q.front().first;
        int y=q.front().second;
        q.pop();
        for(int k=0;k<8;k++){
            int nx=x+gx[k];
            int ny=y+gy[k];
            if(!vis[nx][ny]&&nx>=1&&nx<=n&&ny>=1&&ny<=m)
            vis[nx][ny]=1,q.push({nx,ny}),
            dis[nx][ny]=dis[x][y]+1;
        }
    }
    for(int i=1;i<=n;i++,cout<<'\n')
    for(int j=1;j<=m;j++)
    if(dis[i][j]&1)cout<<'.';
    else cout<<'#';
}
signed main(){
    int t=1;
    // t=read();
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
// 如果仅仅是「兽」引起的事态，那就是天灾。
// 天灾虽然是祸害，但不是罪恶，即使打倒并非罪恶的东西，那不是善也不是正义。
// 然而，若是变成某个恶人所搞的把戏……能做到这样的话，那就另当别论了。
// 与恶人战斗的人会成为正义，杀死恶人的人会成为英雄。

// 不先做好直到这一步的准备，正义的英雄这种人物是不会诞生的。

// 事到如今，他还在想，会不会有一条谁都不会牺牲的道路。

// 事到如今，他还在想，会不会有一个谁都不会哭泣的方法。

// 他知道那种东西是不存在的，至少谁都没有时间去找出那样的道路和方法。
// 因此，每个人都希望得到目所能及的范围内的事物，试图保护触手可及的范围内的事物。
// 即使哭泣，即使受伤，大家仍然执意依附著各自所珍视的事物活下去。
```

---

### 题解 6：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：YHW12345（UID 1494377）
- 发布时间：2026-06-01 20:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/f1st5s0n

~~虽然不想写但是还是来写一篇~~
## 思路
对于每一个白点，它的最终状态与最近的黑格的距离有关，因为。黑格同理。所以最终所有格子会以波的形式向外扩散，直至遇到你所求的这个白点，而黑格会将周围的白格变黑，自己变白，在下一轮会因为周围的黑格变白，如此循环往复。白格同理。所以最终所有格子会在黑白之间来回切换。

::::info[以波的形式向外扩散的例子]
初始状态：

```
.......
.......
.......
...#...
.......
.......
.......
```

第一步：

```
.......
.......
..###..
..#.#..
..###..
.......
.......
```

第二步：

```
.......
.#####.
.#...#.
.#.#.#.
.#...#.
.#####.
.......
```

第三步：

```
#######
#.....#
#.###.#
#.#.#.#
#.###.#
#.....#
#######
```
::::

但是会有一种初始全为黑格的情况，此时所有点到其他最近的黑格的距离都是 $0$，应该均为黑格，但是实际情况是全为白格，所以我们需要先模拟一次再进行计算，这样就能排除掉那些初始有全黑块的情况。  
具体的计算方法就是对每一个黑点进行 BFS，对于每一个白点，如果它到其他最近的黑格的距离为奇数，最终是黑格，反之为白格。

[submission](https://atcoder.jp/contests/abc460/submissions/76321150)

```cpp
#include <bits/stdc++.h>
#define int long long
#define double long double
#define inf 0x3f3f3f3f3f3f3f3f
using namespace std;
const int dx[]={-1,-1,-1,0,0,1,1,1},dy[]={-1,0,1,-1,1,-1,0,1};
int h,w;
vector<string>a,b;
vector<vector<int>>vis;
void solve(){
	cin>>h>>w;
	a.resize(h+1,string(w+1,' ')),b.resize(h+1);
	for(int i=1;i<=h;i++){
		cin>>b[i];
		b[i]=' '+b[i];
	}
	vis.assign(h+1,vector<long long>(w+1,-1));
	queue<pair<int,int>>q;
	for(int i=1;i<=h;i++){
		for(int j=1;j<=w;j++){
			if(b[i][j]=='#')a[i][j]='.';
			else{
				for(int k=0;k<=7;k++){
					int nx=i+dx[k],ny=j+dy[k];
					if(nx<1||nx>h||ny<1||ny>w)continue;
					if(b[nx][ny]=='#'){
						a[i][j]='#';
						break;
					}
				}
			}
		}
	}
	for(int i=1;i<=h;i++){
		for(int j=1;j<=w;j++){
			if(a[i][j]=='#'){
				vis[i][j]=0;
				q.push({i,j});
			}	
		}
	}
	while(!q.empty()){
		auto[x,y]=q.front();
		q.pop();
		for(int i=0;i<=7;i++){
			int nx=x+dx[i],ny=y+dy[i];
			if(nx<1||nx>h||ny<1||ny>w||vis[nx][ny]!=-1)continue;
			vis[nx][ny]=vis[x][y]^1;
			q.push({nx,ny});
		}
	}
	for(int i=1;i<=h;i++){
		for(int j=1;j<=w;j++)cout<<((vis[i][j]==1)?'#':'.');
		cout<<"\n";
	}
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int Case;
//	cin>>Case;
	Case=1;
	while(Case--)solve();
}
```

---

### 题解 7：ABC460D BFS+奇偶性

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-05-31 09:27
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/cayegmjs

# ABC460D 题解

## 背景 
看到这次分值 B，D 和以往都不同，B 增加了 50，D 增加了 25，就感觉不祥……于是遇到了这么个恐怖的 D 题！

## 大意
有一个 $h \times w$ 的网格，每个格子初始是 `.`（暂且叫做白格子）或 `#`（暂且叫做黑格子），重复执行 ${10}^{100}$ 次操作：所有格子变成白，白格子如果旁边（$8$ 个方向）有格子，就变成黑。问操作结束后每个格子是什么颜色？

## 想法一
哎，这可以倍增吗？
- ${10}^{100}$ 无法正常进行二进制分解！
- 状态无法公用！

~~算了吧。~~

## 想法二
尝试找循环。

注：此处用 $1$ 代表 `#`，$0$ 代表 `.`。

初始：
```plain
1010
0100
1000
```
第一次操作后：
```plain
0101
1011
0110
```
第二次操作后……（略）

反正继续写下去循环是循环了，但你难道真的模拟下去找循环节？

## 想法三
尝试构建特殊矩阵。

注：此处也用 $1$ 代表 `#`，$0$ 代表 `.`。
```plain
1000
0000
0000
0000
```
一次后：
```plain
0100
1100
0000
0000
```
看出来点了吧？

两次后：
```plain
1010
0010
1110
0000
```
~~在看不出我也没招了。~~

## 实现一
运用多源 BFS 求出每个点离最近黑色点的切比雪夫距离，最后根据每个点距离的奇偶性输出结果。

```cpp
#include<iostream>
#include<vector>
#include<queue>
#define LL long long
#define F(i,k,n) for(int i=k;i<=n;++i)
#define RF(i,k,n) for(int i=k;i>=n;--i)
using namespace std;
vector<vector<bool>>v;
vector<vector<int>>ans;

//bfs方位数组
int a[8]={1,1,1,0,0,-1,-1,-1};
int b[8]={1,0,-1,1,-1,1,0,-1};

struct node{
	int x;
	int y;
	int step;
};
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n,m;
	cin>>n>>m;
  //动态初始化
	v.resize(n+1);
	ans.resize(n+1);
	queue<node>q;
	F(i,1,n){
		v[i].resize(m+1);
		ans[i].resize(m+1);
		string s;
		cin>>s;
		F(j,1,m){
			ans[i][j]=-1;
			v[i][j]=(s[j-1]=='#');
			if(v[i][j]){
				q.push({i,j,0});
				ans[i][j]=0;
			}
		}
	}
  //bfs
	while(!q.empty()){
		int x=q.front().x;
		int y=q.front().y;
		int step=q.front().step;
		q.pop();
		F(i,0,7){
			int nx=x+a[i];
			int ny=y+b[i];
			if(nx<=0||ny<=0||nx>n||ny>m||ans[nx][ny]!=-1){
				continue;
			}
			node pt;
			pt.x=nx;
			pt.y=ny;
			pt.step=step+1;
			ans[nx][ny]=step+1;
			q.push(pt);
		}
	}
	F(i,1,n){
		F(j,1,m){
			if(ans[i][j]&1){//奇数
				cout<<'.';
			}else{//偶数
				cout<<'#';
			}
		}
		cout<<'\n';
	}
	return 0;
}

```

## 错误

看到第二个样例。
```plain
3 3
###
###
###
```
正确输出是：
```plain
...
...
...
```
我们是：
```plain
###
###
###
```
尝试判断如果本来全部是黑色，那么结果是白色！
## 致命错误
可惜这不能解决问题！

很容易找出其他 hack：
```plain
.##
###
###
```
完全不符合我们的推理！

要凑凑运气吗？

我比赛的时候没有提交，现在去教一下试试……

样例三个错了一个，正式数据 41 个错了 26 个……

## ~~放弃吗？~~
不！仔细研究……

注：此处还用 $1$ 代表 `#`，$0$ 代表 `.`。
```plain
011
111
111
```
一步后：
```plain
100
000
000
```
两步后：
```plain
010
110
000
```
嗯？回到了我们本来的推理？
## 实现二
在此基础上进行升级，增加一个判断，如果原本有一个黑格子旁边没有白格子（也就是第二次变换后就没法重新变黑），那它等效为一个白格子。

```cpp
#include<iostream>
#include<vector>
#include<queue>
#define LL long long
#define F(i,k,n) for(int i=k;i<=n;++i)
#define RF(i,k,n) for(int i=k;i>=n;--i)
using namespace std;
vector<vector<bool>>v;
vector<vector<bool>>us;
vector<vector<int>>ans;
int a[8]={1,1,1,0,0,-1,-1,-1};
int b[8]={1,0,-1,1,-1,1,0,-1};
struct node{
	int x;
	int y;
	int step;
};
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n,m;
	cin>>n>>m;
	v.resize(n+1);
	ans.resize(n+1);
	us.resize(n+1);
	queue<node>q;
	F(i,1,n){
		v[i].resize(m+1);
		ans[i].resize(m+1);
		us[i].resize(m+1);
		string s;
		cin>>s;
		F(j,1,m){
			ans[i][j]=-1;
			v[i][j]=(s[j-1]=='#');
		}
	}
	F(i,1,n){
		F(j,1,m){
			if(v[i][j]==0)
				continue;
			bool bl=0;
			F(k,0,7){
				int nx=i+a[k];
				int ny=j+b[k];
				if(nx<=0||ny<=0||nx>n||ny>m){
					continue;
				}
				if(v[nx][ny]==0){
					bl=1;
					break;
				}
			}
			if(bl==0)
				us[i][j]=1;
		}
	}
	F(i,1,n){
		F(j,1,m){
			if(us[i][j])
				v[i][j]=0;
			if(v[i][j]){
				ans[i][j]=0;
				q.push({i,j,0});
			}
		}
	}
	while(!q.empty()){
		int x=q.front().x;
		int y=q.front().y;
		int step=q.front().step;
		q.pop();
		F(i,0,7){
			int nx=x+a[i];
			int ny=y+b[i];
			if(nx<=0||ny<=0||nx>n||ny>m||ans[nx][ny]!=-1){
				continue;
			}
			node pt;
			pt.x=nx;
			pt.y=ny;
			pt.step=step+1;
			ans[nx][ny]=step+1;
			q.push(pt);
		}
	}
	F(i,1,n){
		F(j,1,m){
			if(ans[i][j]&1){
				cout<<'.';
			}else{
				cout<<'#';
			}
		}
		cout<<'\n';
	}
	return 0;
}

```

## 结果
https://atcoder.jp/contests/abc460/submissions/76281493: **Accepted**！

---

### 题解 8：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：liangliang517（UID 1005779）
- 发布时间：2026-05-31 18:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fe6tkwml

## 思路
首先我们可以发现，如果当前网格中的所有白色格子的周围都存在黑色格子，并且当前网格中的所有黑色格子周围都有白色格子。那么网格在经历奇数次操作后的所有状态都是一样的，在经历偶数次操作后的所有状态也都是一样的，这就相当于网格的状态变化情况形成了一个长度为 $2$ 的环。可以证明对于一个格子数不超过 $10^6$ 且同时包含 `.` 和 `#` 的网格中，最多经历 $10^{6}$ 次操作一定会形成如上状态。那么我们就只用找出第一次出现如上状态的时候就能直接推出经历 $10^{100}$ 后的网格状态了。

但是每次操作最多有可能修改 $10^6$ 个点，最多又可能要进行 $10^6$ 次操作，这样子一乘铁定超时。

那么我们就要减少重复操作的步数。显然，即便整个网格不是如上状态，那么网格中的一些子网格也可能出现如上状态。就比如如下情况：
|`.`|`.`|`.`|`.`|`.`|
|:-:|:-:|:-:|:-:|:-:|
|`.`|`#`|`#`|`#`|`.`|
|`.`|`#`|`#`|`#`|`.`|
|`.`|`#`|`#`|`#`|`.`|
|`.`|`.`|`.`|`.`|`.`|

虽然整个网格不是如上状态，但是去掉最中心的格子之后的子网格，却是如上状态。所以对于已经确定的子网格，我们不必再对它进行修改操作，我们只需要再每次操作后找出属于符合如上状态的子网格中的新的点，再记录一下它再第偶数次操作后会变成 `.` 还是 `#`，由于第 $10^{100}$ 次操作刚好是第偶数次操作，所以这个就是答案。按照这个方案来算的话即便执行了最多的 $10^6$ 次操作，也最多只会修改 $10^6$ 次网格中的点。但是为了代码的简便我们每次操作不必处理出所有属于符合如上状态的子网格中的新的点，只要保证总复杂度为 $O \left ( HW \right )$ 即可。

注意，由于如上思路不能处理只包含 `.` 或者 `#` 的网格，所以对于这两种情况需要额外特判。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
struct draw{
	int x,y,ans;
};
int n,m,flag,a[1000010];
int e[9]={0,0,0,1,1,1,-1,-1,-1};
int f[9]={0,-1,1,-1,0,1,-1,0,1};
char s;
vector<char> v[1000010];
queue<draw> q;
int make_id(int shu,int shu2){
	return (shu-1)*m+shu2;
}
int main(  ){
	cin>>n>>m;
	flag=0;
	memset(a,-1,sizeof(a));
	for(int i=1;i<=n;i++){
		v[i].push_back('0');
		for(int j=1;j<=m;j++){
			cin>>s;
			v[i].push_back(s);
			if(s=='.') flag=1;
		}
	}
	if(flag==0){
		for(int i=1;i<=n;i++){
			for(int j=1;j<=m;j++){
				cout<<'.';
			}
			cout<<endl;
		}
		return 0;
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			if(v[i][j]=='#') continue;
			flag=0;
			for(int i2=1;i2<=8;i2++){
				int tx=i+e[i2],ty=j+f[i2];
				if(tx<1||tx>n||ty<1||ty>m) continue;
				if(v[tx][ty]=='#') flag=1;
			}
			if(flag){
				q.push({i,j,1});
				a[make_id(i,j)]=1;
			}
		}
	}
	while(q.empty( )==0){
		for(int i=1;i<=8;i++){
			int tx=q.front( ).x+e[i],ty=q.front( ).y+f[i];
			if(tx<1||tx>n||ty<1||ty>m||a[make_id(tx,ty)]!=-1) continue;
			a[make_id(tx,ty)]=!q.front( ).ans;
			q.push({tx,ty,a[make_id(tx,ty)]});
		}
		q.pop( );
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			if(a[make_id(i,j)]==0) cout<<'#';
			else cout<<'.';
		}
		cout<<endl;
	}
	return 0;
} 
```

---

### 题解 9：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-06-01 18:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4wbpf3b6

首先我们发现如果一对相邻格子为 `#.`，则它们下一次会变为 `.#`，然后在它们之间交替变换，在偶数轮后不变。

手玩一下或参考样例 $1,3$ 会发现黑色格子会向水波一样扩散。在足够多次后会扩散到整个网格。

:::info[例子]
考虑网格图：

```plain
.......
.......
....#..
.......
.......
```

$1$ 次变换后为：

```plain
.......
...###.
...#.#.
...###.
.......
```

$2$ 次变换后为：

```plain
..#####
..#...#
..#.#.#
..#...#
..#####
```

最终为：

```plain
#.#####
#.#...#
#.#.#.#
#.#...#
#.#####
```
:::

由于 $10^{100}$ 是偶数且足够大，猜测结论：如果一个格子与离其最近的黑色格子距离为偶数，则最终为黑色，否则为白色。

很可惜，这个结论是错误的，~~我因此吃了 $6$ 发罚时。~~ 反例如下。

:::info[反例]
考虑网格图：

```plain
##.
```

$1$ 次变换后为：

```plain
..#
```

$2$ 次变换后为：

```plain
.#.
```

$3$ 次变换后为：

```plain
#.#
```

此后会在第 $2,3$ 次的变换状态循环，最终变为 $3$ 次变换后的状态。我们的算法却给出

```plain
..#
```

是错误的。
:::

注意到这个反例只会在一个格子是黑色且周围格子全黑的情况下才会出现。

考虑避免掉这样的反例，先模拟一次变换，这样就不存在一个格子是黑色且周围格子全黑的情况了。则结论成立。（如果存在，则上一步这个格子和周围的格子全白，此时根据规则这个格子不能在这一步变黑，矛盾）

注意此时剩余操作次数 $10^{100}-1$ 是奇数，原结论变为：如果一个格子与离其最近的黑色格子距离为**奇数**，则最终为黑色，否则为白色。

现在这个算法正确。计算一个格子与离其最近的黑色格子距离可以用 [P1256](https://www.luogu.com.cn/problem/P1256) 的做法做。

时间复杂度 $O(HW)$。

[submisson](https://atcoder.jp/contests/abc460/submissions/76269990)

---

### 题解 10：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：WoW_BBQ（UID 938556）
- 发布时间：2026-05-31 22:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ki2miy37

思维有瓶颈，码量巨大，怎么是 D。

## 分析

我们现将原矩阵进行一次操作，发现根据题意剩下来的黑色方格中不可能出现其八连通都是黑色的。

又考虑到在此基础上进行两次操作后，距离最近的黑色方块最小行列距离差为 $2$ 的白色方块被染黑，其他不变。

以两次操作一组以此进行，发现距离最近的黑色方块最小行列距离差为 $2k(k\in \mathbb{N})$ 的白色方块被染黑。

我们使用 bfs 将被染黑的白色块跑出来即可。

:::info[代码]
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll mx=1e6+5;
ll n,m,ax[8]={1,1,1,0,0,-1,-1,-1},ay[8]={-1,0,1,-1,1,-1,0,1};
vector<char>v[mx];
vector<int>g[mx],dis[mx],vis[mx];
inline void ch(){
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(v[i][j]=='#')continue;
            ll fl=0;
            for(int k=0;k<8;k++){
                if(v[i+ax[k]][j+ay[k]]=='#'){fl=1;break;}
            }if(fl)g[i].push_back(j);
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++)if(v[i][j]=='#')v[i][j]='.';
        for(int j:g[i]){
            v[i][j]='#';
        }
    }
    return ;
}
queue<ll>qx,qy;
inline void bfs(){
    for(int i=0;i<=n+1;i++){
        for(int j=0;j<=m+1;j++){
            vis[i].push_back(0);
            dis[i].push_back(0);
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(v[i][j]=='#')qx.push(i),qy.push(j),vis[i][j]=1,dis[i][j]=0;
        }
    }
    while(!qx.empty()){
        ll x=qx.front(),y=qy.front();qx.pop();qy.pop();
        for(int i=0;i<8;i++){
            ll xx=x+ax[i],yy=y+ay[i];
            if(!vis[xx][yy]&&xx>=1&&xx<=n&&yy>=1&&yy<=m){
                vis[xx][yy]=1;
                dis[xx][yy]=dis[x][y]+1;
                qx.push(xx);
                qy.push(yy);
            }
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++)cout<<(dis[i][j]%2?'#':'.');
        cout<<"\n";
    }
}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin>>n>>m;
    for(int i=0;i<=m;i++)v[0].push_back('.'),v[n+1].push_back('.');
    for(int i=1;i<=n;i++){
        v[i].push_back('.');
        for(int j=1;j<=m;j++){
            char c;cin>>c;
            v[i].push_back(c);
        }v[i].push_back('.');
    }
    ch();
    bfs();
    return 0;
}
```

:::

---

### 题解 11：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：hyc1207（UID 1429472）
- 发布时间：2026-05-31 15:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/400ze634

## 题目大意
给定一个 $H$ 行 $W$ 列的网格，格点有黑色（`#`）和白色（`.`）的，同时对所有格点进行以下操作 $10^{100}$ 次：将周围有黑色格点的白色格点变为黑色，将所有黑色格点变为白色。  
求操作执行后的网格。  
数据范围：$1\le H\times W\le10^6$

## 思路
由于 $10^{100}$ 很大，在执行操作过程中必定有规律。  

观察样例 1 的图：在执行第一次操作后，从黑点能走 $1$ 格到达的点都被涂成了黑色，黑点变为白色；执行第二次操作后，原图（第一次操作前的图）中的黑点不变，右下角的白点变为了黑点，因为从原图中的黑点到达该点最少需要走 $2$ 步。  
由于 $10^{100}$ 是偶数，依此类推，如果一个点到原图中黑点的最短距离为偶数，在偶数次操作后会变为黑点，否则会变为白点，不理解的可以参考下面的图解。  
计算一个点到最近黑点的距离就可以用多源 BFS 实现。

还要考虑一种特殊情况，如图：  
![](https://cdn.luogu.com.cn/upload/image_hosting/7ebyq5zc.png?x-oss-process=image/resize,m_lfit,h_170,w_225)  
在第一次操作后，图变为：  
![](https://cdn.luogu.com.cn/upload/image_hosting/70efb1ot.png?x-oss-process=image/resize,m_lfit,h_170,w_225)  
此时黑色格点都是与原图中黑色格点最短距离为 $1$ 的点。  
在第二次操作后，图变为：  
![](https://cdn.luogu.com.cn/upload/image_hosting/kyrwde0w.png?x-oss-process=image/resize,m_lfit,h_170,w_225)  
发现原图中的黑点在该图中并没有全部变回黑点，如 $(3,1)$ 原来是黑点，即与最近的黑点距离为 $0$，但在偶数次操作后它变为了白点。  
继续操作，得到：  
![](https://cdn.luogu.com.cn/upload/image_hosting/lze631pw.png?x-oss-process=image/resize,m_lfit,h_170,w_225)  
之后就会进入黑点全变白点，白点全变黑点的循环。  
观察到，不符合上述规律的点就是被包含在黑色内部的点，即周围都是黑点的点，这些点的变化规律和原来的白点一样，所以可以将它们都初始化为白点。

最后还有一种情况，即样例 2 的情况，初始化后，所有黑点均变为白点。在这种没有黑点的情况下，所有的白点均不变，最终结果不变，全部为白点。

## AC CODE
```
#include <iostream>
#include <algorithm>
#include <queue>
#include <vector>
#include <string>
using namespace std;
int h,w;
vector<string> s;
vector<vector<int>> dist; //到最近黑点的距离
vector<vector<bool>> vis;
int dx[] = {0,0,-1,-1,-1,1,1,1};
int dy[] = {-1,1,0,-1,1,0,-1,1};
void BFS() //多源 BFS
{
    queue<pair<int,int>> q;
    for (int i = 1; i <= h; i++) 
    {
        for (int j = 1; j <= w; j++) 
        {
            if (s[i][j] == '#')
            {
                q.push({i,j});
                vis[i][j] = 1;
            }
        }
    }
    while (!q.empty())
    {
        int x = q.front().first;
        int y = q.front().second;
        q.pop();
        for (int i = 0; i < 8; i++)
        {
            int xx = x+dx[i];
            int yy = y+dy[i];
            if (xx < 1 || xx > h || yy < 1 || yy > w || vis[xx][yy]) continue;
            dist[xx][yy] = dist[x][y]+1;
            vis[xx][yy] = 1;
            q.push({xx,yy});
        }
    }
}
void init() //将包含在内部的黑点均变为白点
{
    vector<pair<int,int>> del; //包含在黑点内部的白点
    for (int i = 1; i <= h; i++) 
    {
        for (int j = 1; j <= w; j++) 
        {
            if (s[i][j] == '#')
            {
                bool flag = 1;
                for (int k = 0; k < 8; k++)
                {
                    int x = i+dx[k], y = j+dy[k];
                    if (x < 1 || x > h || y < 1 || y > w) continue;
                    if (s[x][y] != '#')
                    {
                        flag = 0;
                        break;
                    }
                }
                if (flag) del.push_back({i,j});
            }
        }
    }
    for (pair<int,int> p : del)
    {
        int i = p.first, j = p.second;
        s[i][j] = '.';
    }
}
int main()
{
    cin >> h >> w;
    s.resize(h+1);
    dist.resize(h+1,vector<int>(w+1,0));
    vis.resize(h+1,vector<bool>(w+1,0));
    for (int i = 1; i <= h; i++) 
    {
        cin >> s[i];
        s[i] = " "+s[i];
    }
    init();
    //特判所有点均为白色的情况
    bool flag = 1;
    for (int i = 1; i <= h; i++) 
    {
        for (int j = 1; j <= w; j++) 
        {
            if (s[i][j] == '#') flag = 0;
        }
    }
    if (flag)
    {
        for (int i = 1; i <= h; i++) cout << s[i].substr(1) << "\n";
        return 0;
    }

    BFS();
    for (int i = 1; i <= h; i++)
    {
        for (int j = 1; j <= w; j++)
        {
            if (dist[i][j] % 2 == 0) cout << '#';
            else cout << '.';
        }
        cout << "\n";
    }
    return 0;
}
```

---

### 题解 12：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-05-31 09:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4e3hhhiv

很显然的性质：两个相邻的方格如果是一黑一白，就会变来变去。根据这个性质，我们可以根据从变黑到结束的时间的奇偶来判断颜色。第一次变黑的时间可以有多源 BFS 实现。

注意一点，若一个黑点周围全是黑点，那这个黑点就不可能再变回黑点。如何规避呢？我们可以先在 BFS 外变换一次，然后再计算变黑的时间。

```cpp
#include <bits/stdc++.h>
using namespace std;
int h, w;
int dx[] = {-1, 1, 0, 0, -1, -1, 1, 1};
int dy[] = {0, 0, -1, 1, -1, 1, -1, 1};
int main()
{
	cin >> h >> w;
	vector < vector < char > > s(h, vector < char > (w)), ss(h, vector < char > (w, '.'));
	vector < vector < int > > f(h, vector < int > (w, 1e9));
	queue < pair < int, int > > q;
	for (int i = 0; i < h; i ++ )
	{
		for (int j = 0; j < w; j ++ ) cin >> s[i][j];
	}
	for (int i = 0; i < h; i ++ )
	{
		for (int j = 0; j < w; j ++ )
		{
			if (s[i][j] == '#')
			{
				for (int k = 0; k < 8; k ++ )
				{
					int ni = i + dx[k], nj = j + dy[k];
					if (ni < 0 || ni >= h || nj < 0 || nj >= w) continue;
					if (s[ni][nj] == '.') ss[ni][nj] = '#';
				}
			}
		}
	}
	s = ss;
	for (int i = 0; i < h; i ++ )
	{
		for (int j = 0; j < w; j ++ )
		{
			if (s[i][j] == '#')
			{
				f[i][j] = 0;
				q.push({i, j});
			}
		}
	}
	while (!q.empty())
	{
		auto [x, y] = q.front();
		q.pop();
		for (int k = 0; k < 8; k ++ )
		{
			int px = x + dx[k], py = y + dy[k];
			if (px < 0 || px >= h || py < 0 || py >= w) continue;
			if (f[px][py] == 1e9)
			{
				f[px][py] = f[x][y] + 1;
				q.push({px, py});
			}
		}
	}
	for (int i = 0; i < h; i ++ )
	{
		for (int j = 0; j < w; j ++ )
		{
			if (f[i][j] % 2 == 0 || f[i][j] == 1e9) cout << '.';
			else cout << '#';
		}
		cout << endl;
	}
	return 0;
}
```

---

### 题解 13：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-05-31 08:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ve390ibd

赛时被这个题硬控了，来写个题解~~报复一下~~。

首先，假装样例 $2$ 不存在，观察样例 $1$，我们发现，如果一个黑点，那么一次操作后它会变成白点，两次操作后会变回黑点。

先不考虑全都是白点的情况。

考虑一个位置 $(x_1,y_1)$，设所有黑点 $(x_2,y_2)$ 中到 $(x_1,y_1)$ 的切比雪夫距离最短的点到 $(x_1,y_1)$ 的切比雪夫距离为 $v$，如果 $(x_1,y_1)$ 本身就是黑点则 $v=0$，那么 $(x_1,y_1)$ 会在第 $v$ 次操作后变成黑点，第 $v+1$ 次操作后变成白点，第 $v+2$ 次操作后变成黑点……

那么我们跑个多源最短路求出 $v$ 就可以求出答案。

结果写完一看样例 $2$ 过不去。

哪一步错了？谁告诉你“如果一个黑点，那么一次操作后它会变成白点，两次操作后会变回黑点”的？样例 $2$ 就是个典型反例。

但是这个事情还没错得那么彻底，因为一个黑点在两次操作后变成白点当且仅当和它相邻的所有点都是黑点，而这种点在进行了至少一次操作之后是不可能存在的。

那么我们就暴力变换两次然后跑多源最短路就可以了。

[代码（和讲的有一个地方不太一样：赛时为了保险起见暴力变换了 $6$ 次）](https://atcoder.jp/contests/abc460/submissions/76266419)。

---

### 题解 14：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：MaxLKY（UID 1092042）
- 发布时间：2026-05-31 22:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c9fr40gy

### Part 1

我们通过样例解释中的图观察一下，很容易想到一个错解，就是直接看与黑色点的距离。因为 $10^{100}$ 是一个偶数，所以如果距离是偶数的话这个点就是黑色的。

能过 20 个点，21 个 WA。

特别地，第二个样例告诉我们全是黑色时候及应该都是白的。

### Part 2

上面的方法哪里错了呢？哦，是开始的时候要是有一大片黑的话这些黑中有一些也会变成白色。

怎么解决？

注意到发生这个情况的原因是你刚开始的棋盘不是由规则合法构造的。于是可以发现一个做法，先手动按照规则变化两遍，然后那新棋盘算距离。



``` cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int dx[8]={0,0,-1,-1,-1,1,1,1};
int dy[8]={-1,1,0,-1,1,0,-1,1};
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    int n,m;
    cin>>n>>m;
    vector<vector<char>> ma(n),ans(n);
    bool flag2=1,flag3=1;
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            char ch;
            cin>>ch;
            ma[i].push_back(ch);
            if(ch=='.'){
                flag2=0;
            }
            if(ch=='#'){
                flag3=0;
            }
        }
    }
    if(flag2||flag3){
        for(int i=0;i<n;i++){
            for(int j=0;j<m;j++){
                cout<<'.';
            } 
            cout<<"\n";
        }
        return 0;
    }
    vector<vector<int>> dis(n,vector<int>(m,-1)),ou(n,vector<int>(m,0)),vis(n,vector<int>(m,0));
    queue<pair<int,int>> q;
    for(int i=0;i<n;i++){
        ans[i].resize(m+1);
        for(int j=0;j<m;j++){
            ans[i][j]='.';
            if(ma[i][j]=='#'){
                ans[i][j]='.';
            }else{
                bool flag=0;
                for(int k=0;k<8;k++){
                    int nx=i+dx[k];
                    int ny=j+dy[k];
                    if(nx<0||nx>=n||ny<0||ny>=m){
                        continue;
                    }
                    if(ma[nx][ny]=='#'){
                        flag=1;
                    }
                }
                if(flag){
                    ans[i][j]='#';
                }
            }
        }
    }
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            ma[i][j]=ans[i][j];
        }
    }
    for(int i=0;i<n;i++){
        // ans[i].resize(m+1);
        for(int j=0;j<m;j++){
            ans[i][j]='.';
            if(ma[i][j]=='#'){
                ans[i][j]='.';
            }else{
                bool flag=0;
                for(int k=0;k<8;k++){
                    int nx=i+dx[k];
                    int ny=j+dy[k];
                    if(nx<0||nx>=n||ny<0||ny>=m){
                        continue;
                    }
                    if(ma[nx][ny]=='#'){
                        flag=1;
                    }
                }
                if(flag){
                    ans[i][j]='#';
                }
            }
        }
    }
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            ma[i][j]=ans[i][j];
        }
    }
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            if(ma[i][j]=='#'){
                ou[i][j]=1;
                dis[i][j]=0;
                q.push({i,j});
            }
        }
    }
    // for(int i=0;i<n;i++){
    //     for(int j=0;j<m;j++){
    //         cout<<ma[i][j];
    //     }
    //     cout<<"\n";
    // }
    // cout<<"\n";
    while(q.size()){
        auto it=q.front();
        int x=it.first;
        int y=it.second;
        q.pop();
        for(int k=0;k<8;k++){
            int nx=x+dx[k];
            int ny=y+dy[k];
            if(nx>=0&&nx<n&&ny>=0&&ny<m&&dis[nx][ny]==-1){
                dis[nx][ny]=dis[x][y]+1;
                if(dis[nx][ny]%2==0){
                    ou[nx][ny]=1;
                }
                q.push({nx,ny});
                
            }
        }
    }
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            if(ou[i][j]){
                cout<<'#';
            }else{
                cout<<'.';
            }
        }
        cout<<"\n";
    }
    
    return 0;
}
```

---

### 题解 15：[ABC460D] Repeatedly Repainting 题解

- 作者：wwqwq（UID 669919）
- 发布时间：2026-06-01 14:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2gmy10b1

感觉很好玩。

考虑一种情况：如果一个格子是黑的，且有一个白格和它相邻，那么它们的颜色将黑白，白黑交替变化。

首先考虑初始状态对于任意一个黑格都有白格相邻的情况，若每个格子向 $8$ 邻域走需要一步，那么一个白格肯定会被离它最近的黑格染色，设步数为 $x$，则代表它在 $x$ 次操作后变为黑色。这个可以用 $\operatorname{bfs}$ 求。

接下来考虑存在黑格旁边没有白格的情况，先模拟一次操作即可。由最初讨论的情况我们可以知道，除了初始状态，剩余情况不会出现一个黑格旁边没有白格的情况。注意，这里进行了一次操作，所以剩余操作数为 $10 ^ {100} - 1$ 为奇数。

对于每个格子，如果它在奇数次操作（不算初始状态）后变成黑色，那么根据上面的分析，每操作两次后就会再次变成黑色，$10^{100} - 1$ 为奇数，所以该格子最终为黑色，同理，如果一个格子在偶数次操作后变成黑色，那么它最终为白色。

其实上面的情况也可以将那些黑格当成白格来处理，但是我不会证。

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long
#define endl '\n'

int n, m;
struct node {
	int x, y, dis; 
} d[1000005]; int l = 1, r = 0;
int mx[8] = {1, 0, -1, 1, -1, 1, 0, -1}, my[8] = {1, 1, 1, 0, 0, -1, -1, -1};

signed main() {
	std::ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
	cin >> n >> m;
	vector <vector <char>> a(n + 5, vector <char> (m + 5));
	vector <vector <char>> b(n + 5, vector <char> (m + 5));
	vector <vector <int>> dis(n + 5, vector <int> (m + 5));
	vector <vector <int>> vis(n + 5, vector <int> (m + 5));
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) {
			vis[i][j] = 0;
			dis[i][j] = 0;
		}
	}
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) {
			cin >> a[i][j];
		}
	}
    // 先进行一次操作
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) {
			bool flag = 0;
			for (int k = 0; k < 8; k++) {
				int xx = i + mx[k], xy = j + my[k];
				if (xx <= 0 || xx > n || xy <= 0 || xy > m) continue;
				if (a[xx][xy] == '#') flag = 1;
			}
			if (a[i][j] != '#' && flag) b[i][j] = '#';
			else b[i][j] = '.';
		}
	}
    // 加入起点
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) {
			if (b[i][j] == '#') {
				d[++r] = {i, j, 0};
				vis[i][j] = 1;
				dis[i][j] = 0;
			}
		}
	}
    // bfs
	while (l <= r) {
		int nx = d[l].x, ny = d[l].y, ndis = d[l].dis;
		l++;
		for (int i = 0; i < 8; i++) {
			int xx = nx + mx[i], xy = ny + my[i];
			if (xx <= 0 || xx > n || xy <= 0 || xy > m) continue;
			if (vis[xx][xy]) continue; vis[xx][xy] = 1;
			dis[xx][xy] = ndis + 1;
			d[++r] = {xx, xy, dis[xx][xy]};
		}
	}
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= m; j++) {
			if (dis[i][j] % 2 == 0) cout << '.'; // 因为前面已经进行了一次操作，所以剩余操作次数 10 ^ 100 - 1 为奇数 
			else cout << '#';
		}
		cout << endl;
	}
	return 0;
}
```

---

### 题解 16：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：hui_ren（UID 1566493）
- 发布时间：2026-05-31 20:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/csr39pmq

## AT_abc460_d [ABC460D] Repeatedly Repainting 题解

[洛谷题目传送门](https://www.luogu.com.cn/problem/AT_abc460_d)

[AtCoder 原题传送门](https://atcoder.jp/contests/abc460/tasks/abc460_d)

### 题目翻译

给出一个 $H$ 行 $W$ 列的网格，这个网格由字符 `#` 和 `.` 组成，`#` 代表黑色，`.` 代表白色。

请对这个网格的所有单元格**同时**进行 $10^{100}$  次以下操作：

- 如果这个单元格是黑色，那么在操作后，它会变成白色。
- 如果这个单元格是白色，且它的 $8$ 宫格范围内在操作前有黑色格子，那么在操作后，它会变成黑色。

请输出 $10^{100}$ 次操作之后，网格的结果。

### 思路解析

对于这道题，我们发现 $10^{100}$ 是一个很大的偶数。所以，这一定是在求**偶数次**操作以后的稳定状态。

考虑一对相邻的单元格，如果一个单元格被涂成黑色，且在某一时刻存在一个相邻的白色单元格，此后操作会使它在黑色和白色之间无限交替切换。这样，整个网格就会进入周期为 $2$ 的无限循环。

任何一次网格变换后，任意一个黑色单元格都有一个相邻的白色单元格。这是因为操作后得到的黑色单元格必定有一个在操作前为黑色的相邻单元格，该单元格在操作后会变为白色。

因此，可以**先模拟一次操作**（这样网格就进入了周期为 $2$ 的循环）。然后求出每个格子在这之后第一次变黑需要几步。由于已经执行了一次操作，所以剩余的操作是奇数次。所以，如果某个格子在模拟完第一次操作后，需要奇数次变黑，那么最终，它就是黑色，否则，最终它就是白色。

最后要注意：**需要特判全白和全黑**。因为这两种情况，最后都不会进入周期为 $2$ 的循环，而是直接会全白。所以，遇到这两种情况，特判，并且输出全白即可。

如何实现？模拟一次操作很简单，直接模拟即可。求出每个格子在这之后第一次变黑需要几步可以使用多源 BFS，找出距离它最近的黑色格子与它的切比雪夫距离（不知道什么叫切比雪夫距离的看[这里](https://baike.so.com/doc/6637510-6851320.html)）。最后把所有的切比雪夫距离一一判断奇偶性即可。

算一下时间复杂度：输入 $O(HW)$，特判全黑全白 $O(HW)$，模拟一次操作 $O(HW)$，跑多源 BFS 求切比雪夫距离 $O(HW)$，判断奇偶性 $O(HW)$。综合来看，总时间复杂度 $O(HW)$，只是常数有点大而已。

### C++ 代码
```cpp
#include<iostream>
#include<vector>
#include<string>
#include<queue>
#include<utility>
using namespace std;
const int dx[8]={-1,-1,-1,0,0,1,1,1},dy[8]={1,0,-1,1,-1,1,0,-1};
int n,m;
string x;
vector<string> v,v2;
queue<pair<int,int>> q;
vector<vector<int>> went;
bool has_black()
{
	for(int i=0;i<n;i++)
	{
		for(int j=0;j<m;j++)
		{
			if(v[i][j]=='#') return true;
		}
	}
	return false;
}
bool has_white()
{
	for(int i=0;i<n;i++)
	{
		for(int j=0;j<m;j++)
		{
			if(v[i][j]=='.') return true;
		}
	}
	return false;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin>>n>>m;
    for(int i=0;i<n;i++)
    {
    	cin>>x;
    	v.push_back(x);
	}
	if(!has_black() || !has_white()) //特判纯黑和纯白的情况
	{
		for(int i=0;i<n;i++)
		{
			for(int j=0;j<m;j++)
			{
				cout<<'.';
			}
			cout<<'\n';
		}
		return 0;
	}
	v2.resize(n,string(m,'.')); //注意：每次操作所有格子同时进行
	for(int i=0;i<n;i++)
	{
		for(int j=0;j<m;j++)
		{
			if(v[i][j]=='#')
			{
				for(int k=0;k<8;k++)
				{
					int nx=i+dx[k], ny=j+dy[k];
					if(nx>=0 && nx<n && ny>=0 && ny<m && v[nx][ny]=='.')
					{
						v2[nx][ny]='#';
					}
				}
			}
		}
	}//先模拟一次操作
	went.resize(n,vector<int>(m,-1));
	for(int i=0;i<n;i++)
	{
		for(int j=0;j<m;j++)
		{
			if(v2[i][j]=='#')
			{
				went[i][j]=0;
				q.push(make_pair(i,j));
			}
		}
	}
	while(!q.empty())
	{
		int x=q.front().first,y=q.front().second;
		q.pop();
		for(int i=0;i<8;i++)
		{
			int fx=x+dx[i],fy=y+dy[i];
			if(fx>=0 && fx<n && fy>=0 && fy<m && went[fx][fy]==-1)
			{
				went[fx][fy]=went[x][y]+1;
				q.push(make_pair(fx,fy));
			}
		}
	}//然后在跑多源 BFS
	for(int i=0;i<n;i++)
	{
		for(int j=0;j<m;j++)
		{
			cout<<(went[i][j]%2==0 ? '.':'#');
		}
		cout<<'\n';
	}
    return 0;
}
```

> 声明：本题解**非本人独立完成**，在某些方面（例如思路解析、代码调试），生成式人工智能 DeepSeek 和通义千问也给出了帮助。但保证本人的贡献远大于两位生成式人工智能的贡献之和。

---

### 题解 17：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：AeeE5x（UID 708516）
- 发布时间：2026-05-31 17:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wl3qxdle

## 前言

诡异的电波题。

## Solution

考虑一个黑格，若其周围八格内存在白格，则一次操作后，与其相邻的白格会变成黑格，这个黑格会变成白格。

两次操作后，我们发现这几个格子又变回去了，因此矩阵会在大致的两个状态之间来回切换。

---

现在考虑周围一圈没有黑格的白格。

因为黑格的扩散是八连通的，所以这个白格变成黑格的最早时间，等于其**距黑格的切比雪夫距离的最小值**。

当它变成黑格后，同样会进入上述循环，因此我们只需要求出每个白格最早在哪个时间会变成黑格即可。

这个可以通过一次 BFS 求出。

我们总结以下规则：

- 初始是黑格的格子，在 $10^{100}$ 次操作后仍是黑格。
- 距黑格切比雪夫距离最小值为**奇数**的白格，在 $10^{100}$ 次操作后仍为白格。
- 距黑格切比雪夫距离最小值为**偶数**的白格，在 $10^{100}$ 次操作后为黑格。

看上去很对，但是怎么错了？

---

考虑下图的一种情况：

```text
.....
.###.
.###.
.###.
.....
```

我们关注中间的黑格。

我们发现这个黑格**不符合上述规则**。因为在一次操作后，虽然它变成了白格，但它**周围一圈没有了黑格**，下一轮它仍然是白格，导致其循环中断了一轮。

这种多余的黑格这个要怎么处理呢？

我们发挥一下注意力，注意到除去初始时刻，经过至少一次操作的网格**一定不含多余黑格**。

这是显然的，因为白格变为黑格的条件是八连通范围内存在黑格，而黑格在操作后会变成白格，因此操作后任意一个黑格八连通范围内都至少存在一个白格。

因此，我们手动对初始网格进行一次操作，之后上面的规则仍然适用，只是需要将白格的条件翻转一下就可以了。

## Code

[提交记录](https://atcoder.jp/contests/abc460/submissions/76250814)。

:::success[代码]
```cpp
#include<bits/stdc++.h>
#define inf 0x3f3f3f3f
#define infll 0x3f3f3f3f3f3f3f3fll
using namespace std;

int n,m;

pair<int,int> wl[8]={{0,1},{0,-1},{1,0},{-1,0},{1,1},{1,-1},{-1,1},{-1,-1}};

int main(){
    cin.tie(0)->sync_with_stdio(false);
    
    cin>>n>>m;
    vector<vector<int> > a(n,vector<int>(m,0)),d(n,vector<int>(m,inf+1)),vis(n,vector<int>(m,0));
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            char c;cin>>c;
            a[i][j]=(c=='#');
        }
    }

    vector<vector<int> > b(n,vector<int>(m,0));
    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            if(a[i][j]) b[i][j]=0;
            else{
                bool flg=false;
                for(auto [dx,dy]:wl){
                    int nx=i+dx,ny=j+dy;
                    if(nx<0||ny<0||nx>=n||ny>=m) continue;
                    flg|=(a[nx][ny]==1);
                }
                b[i][j]=flg;
            }
        }
    }
    a.swap(b);

    queue<pair<int,int> > q;
    for(int i=0;i<n;i++) for(int j=0;j<m;j++) if(a[i][j]) q.push({i,j}),vis[i][j]=1,d[i][j]=0;

    while(!q.empty()){
        auto [x,y]=q.front();q.pop();
        for(auto [dx,dy]:wl){
            int nx=x+dx,ny=y+dy;
            if(nx<0||ny<0||nx>=n||ny>=m||vis[nx][ny]) continue;
            vis[nx][ny]=true,d[nx][ny]=d[x][y]+1;
            q.push({nx,ny});
        }
    }

    for(int i=0;i<n;i++){
        for(int j=0;j<m;j++){
            if(d[i][j]&1) cout<<"#";
            else cout<<".";
        }
        cout<<"\n";
    }
    
    # ifdef KarmaticEnding
    cerr<<"\n\033[1;38;2;234;200;225mUsed time: "<<clock()*1.0/CLOCKS_PER_SEC<<"s.\033[0m\n";
    # endif
    return 0;
}
```
:::

---

### 题解 18：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：Pure_ManaWing（UID 1073476）
- 发布时间：2026-05-31 16:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rlcr2np6

首先我们知道进行若干操作之后一定会进入一个中和状态，会在一个状态图 $v_1,v_2$ 之间反复横跳。那我们需要解决的问题是：

1. 在多少次操作后会进入中和状态？
2. 状态图 $v_1,v_2$ 是怎样的？

然后我们会发现一个很诡异的事情，如果一个点在第 $i$ 次操作的时候变黑了，那么 $i+2k$ 次也是黑的（当然，$i+2k>0$ 且 $k$ 是整数）。

所以我们定义一个“波及点”，表示这一次操作波及到了这个点，在最早变成“波及点”后它就一直是“波及点”。

会发现“波及点”在第一次波及之后就一直黑白反复横跳了（就是上面的结论），所以一开始的第二个问题就被我们解决了，第一个问题也被我们转化成了：每个点在第几次操作的时候被波及？答案是每个白点直接找离自己最近的黑点需要移动几次。

考虑以黑点为中心，扩展到附近的白点。

这里有一个漏洞，如果整张图全白，那么这个算法是无法正确运行的，因为我们的查找过程以黑点为基础。所以要先进行一次操作，然后再把极大值设为偶数，避免分类讨论。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int dx[8]={1,0,-1,0,1,1,-1,-1};
const int dy[8]={0,1,0,-1,1,-1,1,-1};
int h,w;
struct node{int x,y;};
queue<node> q;
int main()
{
	scanf("%d%d",&h,&w);
	char a[h+5][w+5],b[h+5][w+5];
	int dis[h+5][w+5];
	for(int i=1;i<=h;i++) scanf("%s",a[i]+1);
	for(int i=1;i<=h;i++)
	{
		for(int j=1;j<=w;j++)
		{
			dis[i][j]=1e9;
			if(a[i][j]=='#')
			{
				for(int k=0;k<8;k++)
				{
					int nx=i+dx[k];
					int ny=j+dy[k];
					if(nx<1||nx>h||ny<1||ny>w) continue;
					if(a[nx][ny]=='.') b[nx][ny]='#';
					else b[nx][ny]='.';
				}
			}
		}
	}
	for(int i=1;i<=h;i++)
	{
		for(int j=1;j<=w;j++)
		{
			if(b[i][j]=='#')
			{
				q.push({i,j});
				dis[i][j]=0;
			}
		}
	}
	while(!q.empty())
	{
		int x=q.front().x;
		int y=q.front().y;
		q.pop();
		for(int i=0;i<8;i++)
		{
			int nx=x+dx[i];
			int ny=y+dy[i];
			if(nx<1||nx>h||ny<1||ny>w||dis[nx][ny]!=1e9) continue;
			dis[nx][ny]=dis[x][y]+1;
			q.push({nx,ny});
		}
	}
	for(int i=1;i<=h;i++)
	{
		for(int j=1;j<=w;j++)
		{
			if(dis[i][j]%2==0) printf(".");
			else printf("#");
		}
		printf("\n");
	}
	return 0;
}
```

---

### 题解 19：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：zhangruotian（UID 1683313）
- 发布时间：2026-05-31 10:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kk537lwc

# 题目链接

[AT](https://atcoder.jp/contests/abc460/tasks/abc460_d)

[洛谷](https://www.luogu.com.cn/problem/AT_abc460_d)

# 思路

不难发现，如果一个格子变黑了之后，它就会在白格和黑格之间反复横跳。

但是，有些点他不是一开始就能变成黑色的。那么它变成黑色需要在第次个操作呢？其实只要找到距离该白色方格最近的黑色方格，然后计算它们之间的距离，这就是该白格要变成黑格的操作次数。

因为白变黑之后就是周期为 $2$ 的循环，所以我们要考虑奇偶性。

那么设 $dist_{i,j}$ 表示第 $i$ 行第 $j$ 列格子颜色为白色的格子到离它最近的黑色格子的距离。

如果 $dist_{i,j}$ 是偶数，那么答案就是黑，即井号。

否则，答案就是白色，即一个点。

于是就做完了？No！

善良的 Atcoder 给我们提供了非常特殊的样例二来把我们的做法 hack 掉了。

因为对于每一个黑格，它在下一次操作就会变成白色，那么它再一次变回黑色就要等离它最近的白色变成黑色，然后再一步步传回来。

那我们就可以跟上面统计白色的方法一样，设 $bc_{i,j}$ 表示第 $i$ 行第 $j$ 列格子颜色为黑色的格子到离它最近的白色格子的距离。

但是我们要注意，对于一个黑格，它再一次变回黑格所需的操作次数其实是 $bc_{i,j}+1$ 次，所以奇偶性要和白格的颠倒。

最后要注意，如果一开始全是白的，最后也输出全是白的，可以直接特判掉（别问我怎么知道的，我就是这么 WA 的）

::::success[AC代码]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long

const int mod=998244353;

const int d[8][2]={
    {-1,0},{1,0},{0,-1},{0,1},
    {-1,1},{1,-1},{-1,-1},{1,1}
};

void solve(){
    int n,m;
    cin>>n>>m;
    vector<vector<char>> s(n+1,vector<char>(m+1,0));
    for(int i=1;i<=n;i++){
        string tmp;cin>>tmp;
        for(int j=0;j<m;j++) s[i][j+1]=tmp[j];
    }
    vector<vector<bool>> b(n+1,vector<bool>(m+1,0));
    queue<pair<int,int>> q;
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++) if(s[i][j]=='#')
            q.push({i,j}),b[i][j]=1;
    vector<vector<int>> dist(n+1,vector<int>(m+1,0));
    vector<vector<int>> bc(n+1,vector<int>(m+1,0));
    while(q.size()){
        auto [x,y]=q.front();
        q.pop();
        for(int i=0;i<8;i++){
            int xx=x+d[i][0],yy=y+d[i][1];
            if(xx<1||yy<1||xx>n||yy>m) continue;
            if(b[xx][yy]) continue;
            q.push({xx,yy}),b[xx][yy]=1,dist[xx][yy]=dist[x][y]+1;
        }
    }
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++){
            b[i][j]=0;
            if(s[i][j]=='.') b[i][j]=1,q.push({i,j});
        }
    while(q.size()){
        auto [x,y]=q.front();
        q.pop();
        for(int i=0;i<8;i++){
            int xx=x+d[i][0],yy=y+d[i][1];
            if(xx<1||yy<1||xx>n||yy>m) continue;
            if(b[xx][yy]) continue;
            q.push({xx,yy}),b[xx][yy]=1,bc[xx][yy]=bc[x][y]+1;
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++)
            if(s[i][j]=='.'){
                if((dist[i][j]&1)||!dist[i][j]) cout<<'.';//我选择在这里特判全都是白格的情况
                else cout<<'#';
            }else{
                if(bc[i][j]&1) cout<<'#';
                else cout<<'.';
            }
        cout<<endl;
    }
}


signed main(){
    cin.tie(0)->sync_with_stdio(0);
    solve();
}
```

::::

---

### 题解 20：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：medal_dreams（UID 1271321）
- 发布时间：2026-05-31 08:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ilcrrmm9

赛后调了半天发现是输出错了，改了就过了，已炸。

### 简要题意

> 给出一张图，分为黑白点。\
> 进行 $10^{100}$ 操作，每次操作让原黑色的点八个方向上与这个点相邻的白色点边黑，并且让原黑色点变白。\
> 当然若那个白色点是这个操作的原黑色点则不变。

### 思路

看看样例解释一发现是有环存在的，也就是说我们一定可以找到一个环使得最后都是这么来回变化，最后输出是哪个就可以了。

那判环是一个困难的步骤，但是我们可以发现最后若出现环，并且设开始黑色点的步数是 $1$，未标记的点设为 $0$，$1$ 能到达的 $0$ 点我们改成 $2$，$2$ 能到达的 $0$ 点我们改成 $3$，以此类推，注意先标记完 $1$ 再标记 $2$，这样奇数的最后一定一起出现，偶数的最后一定一起出现。这样奇数和偶数就构成了一个环。

举个例子：

对于样例一，我们有：

```
1010
0100
1000
```

标记完之后是：

```
1212
2122
1223
```

可以奇数位和偶数位就是样例解释中循环的两个情况。

这个想法可以使用 BFS 求解。

发现答案输出是最终奇数位，所以奇数位输出 `#`，偶数位输出 `.`。

然后对于第二个样例这种情况，我们特判一下就可以。

但是这样就对了。。。吗？

实则还有一种情况。例如下面这种：\
input:

```
7 7
.......
.#####.
.#####.
.#####.
.#####.
.#####.
.......
```

answer:

```
.......
.#####.
.#...#.
.#.#.#.
.#...#.
.#####.
.......
```

明显只进行一次标记的我们是错的，可以发现主要是原来步数是 $1$ 的影响，考虑删掉 $1$，即将 $1$ 设为 $0$ 点，从步数为 $2$ 的点重新开始，可以发现对于其他图它是不改变正确性并且对于这种图他是对的，注意设置此时的开始步数是 $2$ 而不是 $1$。也就是放入 `queue` 的要是 $2$ 而不是 $1$。

### 代码

<https://atcoder.jp/contests/abc460/submissions/76295234>

---

### 题解 21：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：xjsmsms（UID 723205）
- 发布时间：2026-05-31 09:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zc8h4aue

首先 $n \le 10^{100}$ 肯定是找规律题，不能模拟。我们考虑一个 $3 \times 3$ 的左上角为黑格的情况。

![](https://cdn.luogu.com.cn/upload/image_hosting/e3cypz3j.png)
因为 $10^{100}$ 是偶数，所以我们只关心偶数次的情况。我们观察到距离黑格距离为奇数的白格，在偶数次是黑格，距离为偶数的白格，在偶数次还是白格。那初始情况下多个黑格还是否成立呢。

![](https://cdn.luogu.com.cn/upload/image_hosting/0dw7hinp.png)

我们观察到白格的变化情况取决于到距离最近的黑格的距离的奇偶性。

所以我们初始将所有黑格入队，跑 bfs 求出到所有白点的最短距离。但是要注意样例中全是白格的情况要特判一下。

```cpp
#include <bits/stdc++.h>
#define ll long long 
#define rep(i,a,n) for(int i = (a);i<=(n);++i)
#define endl '\n'
#define x1 xjsmsms
#define y1 Pluto
#define x2 xck
#define y2 wrj
#define DB double

using namespace std;
template<typename T>inline void read(T &x){
	char c = getchar();
	short int t = 1;x = 0;
	for(;!isdigit(c);c = getchar())if(c == '-')t=-1;
	for(;isdigit(c);c = getchar())x = (x<<1) + (x<<3) + (c^48);
	x*=t;
	
}
const int N = 1e6 + 10;

int n = 0,m = 0;
char c[N];
const int dx[] = {0,0,-1,1,-1,1,-1,1},dy[] = {-1,1,0,0,1,-1,-1,1};
vector<vector<int> > vis;

struct node{
	int x,y;
	node(int a = 0,int b =0){
		x = a;y = b;
	}
	
};

signed main(){
	read(n);read(m);
	vector<vector<int> > a(n+10, vector<int>(m+10, 0));
	vis.assign(n+10,vector<int>(m+10,0));
	vector<vector<int> > dis(n+10,vector<int>(m+10,0x3f3f3f3f));    
	
	rep(i,1,n){
		scanf(" %s",c+1);
		rep(j,1,m){
			if(c[j] == '#') a[i][j] = 1;
			else a[i][j] = 0;
		}
	}
	queue<node> q;
	rep(i,1,n){
		rep(j,1,m){
			if(a[i][j] == 0){
				bool flag = false;
				for(int k = 0;k<8;++k){
					int ni = i + dx[k];
					int nj = j + dy[k];
					if(ni >= 1 && ni <= n && nj >= 1 && nj <= m){
						if(a[ni][nj] == 1){
							flag = true;
							break;
						}
					}
				}
				if(flag){
					q.push(node(i,j));
					dis[i][j] = 1;
					vis[i][j] = 1;
				}
			}
		}
	}
	
	
	while(!q.empty()){
		node u = q.front();
		q.pop();
		for(int i = 0;i<8;++i){
			int xx = u.x + dx[i],yy = u.y + dy[i];
			if(xx < 1 || xx>n||yy<1||yy>m) continue;
			if(vis[xx][yy] == 0){
				dis[xx][yy] = dis[u.x][u.y] + 1;
				q.push(node(xx,yy));
				vis[xx][yy] = 1;
			}
			
			
		}
	}
	rep(i,1,n){
		rep(j,1,m){
			if(dis[i][j] == 0x3f3f3f3f){
				cout <<'.';
			}else{
				if(dis[i][j] % 2 == 0){
					cout << '#';
				}else{
					cout << ".";
				}
			}
		}
		cout <<endl;
	}
	
	
	return 0;
	
}
```

---

### 题解 22：题解：AT_abc460_d [ABC460D] Repeatedly Repainting

- 作者：RainyInk（UID 1133972）
- 发布时间：2026-05-31 09:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3mow59ck

## 题意简述

在 $H$ 行 $W$ 列的棋盘上做 $10^{100}$ 次更新，每次操作对于任意一格白色，假如它周围有黑色就变黑，原本的黑色改为白色。

## 解题思路

乍一看很无厘头，但是黑变白白变黑和巨大的更新次数启示我们可能有循环。\
我们发现，**第一次更新之后**的任意状态，任意一个黑色格子周围必然有白色，从这里再做一次更新，这两个格子的状态都会翻转。可以发现它们不会被其它格子所干扰，之后每一次更新，他们的状态都会被翻转，也就是进入了一个长度为 2 的循环。\
但不是所有各自都按同一节奏循环，有些格子在多次操作后才会开始循环。于是我们以**变成**黑色作为循环开始的标志，显然黑色每次向外扩散一格，可以发现整个棋盘都会进入这种循环，可以用 BFS 解决。\
最后，由于 $10^{100}$ 是偶数，我们将循环开始时间为偶数的输出为黑，其余为白。

:::warning[为什么不能从初始状态开始 BFS]
假如有一大片黑色，其中一些被大量黑色包围的格子显然不会立刻进入循环，而是一起变成白色。之后多次更新导致黑色重新蔓延过来才会进入循环。
:::

## 具体实现

代码实现不难。先模拟完成第一次更新，将黑色点放入队列跑一遍 BFS 即可。复杂度为 $O(HW)$。

:::success[完整代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
using ull = unsigned long long;
using i128=__int128;
using ld = long double;
constexpr int N=1e6+5;
string s[N];
int fx[8]={-1,-1,0,1,1,1,0,-1};
int fy[8]={0,1,1,1,0,-1,-1,-1};
int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	int h,w;
	cin>>h>>w;
	
	vector<vector<bool> >vis(h+5,vector<bool>(w+5));
	vector<vector<int> >f(h+5,vector<int>(w+5,-1));//循环开始时间
	queue<pair<int,int> >q;
	
	for(int i=1;i<=h;i++){
		cin>>s[i];
		s[i]=" "+s[i];
	}

	//第一次更新
	for(int i=1;i<=h;i++){
		for(int j=1;j<=w;j++){
			if(s[i][j]=='.'){
				//遍历周围是否有黑色
				for(int k=0;k<8;k++){
					int dx=i+fx[k],dy=j+fy[k];
					if(dx<1||dx>h||dy<1||dy>w)	continue;

					if(s[dx][dy]=='#'){
						vis[i][j]=f[i][j]=1;
						q.push({i,j});
						break;
					}	
				}
			}
		}
	}

	//搜索计算循环开始时间
	while(!q.empty()){
		int x,y;
		tie(x,y)=q.front();
		q.pop();
		for(int k=0;k<8;k++){
			int dx=x+fx[k],dy=y+fy[k];		
			if(dx<1||dx>h||dy<1||dy>w)	continue;
			
			if(!vis[dx][dy]){		
				vis[dx][dy]=1;
				f[dx][dy]=f[x][y]+1;
				q.push({dx,dy});				
			}	
		}
	}
	for(int i=1;i<=h;i++){
		for(int j=1;j<=w;j++){
			// cout<<f[i][j]<<" ";
			if(f[i][j]%2==0)	cout<<'#';
			else	cout<<'.';
		}
		cout<<'\n';
	}


	return 0;
}

```
:::

---

### 题解 23：题解：AT_abc459_d [ABC460D] Repeatedly Repainting

- 作者：kgai（UID 1843790）
- 发布时间：2026-05-30 23:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/flh98nm7

# [AT_abc460_d](https://www.luogu.com.cn/problem/AT_abc460_d) 题解

## 题意

给你一个 $H$ 行 $W$ 列的方格纸，并输入每个方格的初始颜色（黑色或白色）。接下来按照以下规则对方格纸进行 $10^{100}$ 次变换，问所有操作结束后的方格纸。

变化规则：每次变化，将所有格子**同时**按照以下方式进行改变：

- 如果该格子是黑色，则改为白色。
- 如果该格子是白色，且它的**八邻域**中有黑格，就改为黑色。
- 否则不变。

## 解法

模拟样例，发现都是在某一步过后就不变了或是陷入了周期为 $2$ 的循环。

于是我们去研究这个“循环”。

- 首先，对于初始为黑色且周围有白格的，一开始就陷入了 `# -> . -> # -> . -> ...` 的循环状态。

那么，如果是别的情况呢？

- 如果是黑格且八邻域全为黑格，那么第一步过后这九个格子都将变成白格。可以将其和“白格，周围也都是白格”的情况放在一起看。
- 如果是白格且周围有黑格，一开始就陷入了 `. -> # -> . -> # -> ...` 的循环状态。
- 如果是白格且周围全是白格呢？那就得看周围的格子何时开始循环，然后再往后一步后，这个白格也将循环。

通过上面的分析，我们发现“开始循环的时间”是一个很重要的因素。所以我们定义 $f_{i, j}$ 为 $(i, j)$ 这个格子**第一次开始 `# -> . -> ...` 循环**的步数。比如，一个格子的状态依次为 `...#.#.#.`，后面一直循环下去，那么它的 $f$ 值就是 $4$。

然后我们再将刚刚所分的类“翻译”一下：

- 初始为黑格，周围有白格：$f_{i, j}=1$。
- 初始为黑格，周围全黑格：同下面一种。
- 初始为白格，周围全白格：$f_{i, j}$ 是八邻域格子中 $f$ 值的**最小值**加 $1$。
- 初始为白格，周围有黑格：$f_{i, j}=2$。

其它都好弄，第二、三种情况怎么办呢？我们发现，当我们将第一、四中情况的 $f$ 处理完后，**已经处理完的格子的八邻域中的 $f$** 也知道了。

所以我们直接进行 BFS 即可。实际操作中，只需要以情况一作为起点，剩的都可以通过到第一种情况的点的最短路得到。

还有，如果没有任何满足情况一的点，比如样例 $2$，那么最后就肯定是 `.`。这种情况下 $f_{i,j}=\infty$。

如果 $f_{i,j}<\infty$，那么就根据奇偶性来判断最终的结果（我们都知道 $10^{100}$ 是偶数）。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef pair<int, int> pii;
const int N=1e6+10, INF=1e18;
int h, w;
vector<char> mp[N];
queue<pii>q;
vector<int> f[N];
int X[8] = {-1, -1, 0, 1, 1, 1, 0, -1};
int Y[8] = {0, 1, 1, 1, 0, -1, -1, -1};
bool inside(int x, int y){
	return x >= 1 && x <= h && y >= 1 && y <= w;
}
signed main()
{
	cin >>h >>w;
	for(int i=1; i<=h; i++){
		mp[i].resize(w + 1);
		f[i].resize(w + 1);
		for(int j=1; j<=w; j++)
			f[i][j] = INF;
		for(int j=1; j<=w; j++)
			cin >>mp[i][j];
	}
	for(int i=1; i<=h; i++)
		for(int j=1; j<=w; j++){
			if(mp[i][j] == '.') continue;
			bool flag = false;
			//扫描八邻域，确定一开始就进行循环的 
			for(int dir=0; dir<8; dir++){
				int nx = i + X[dir], ny = j + Y[dir];
				if(!inside(nx, ny)) continue;
				if(mp[nx][ny] == '.')
					flag = true;//会在开始就出现交替局面 
			}
			if(flag) f[i][j] = 1, q.push({i, j});
		}
	while(!q.empty()){
		int x = q.front().first, y = q.front().second;
		q.pop();
		for(int dir=0; dir<8; dir++){
			int nx = x + X[dir], ny = y + Y[dir];
			if(!inside(nx, ny) || f[nx][ny] < INF) continue;
			f[nx][ny] = f[x][y] + 1;
			q.push({nx, ny}); 
		}
	}
	for(int i=1; i<=h; i++)
		for(int j=1; j<=w; j++){
			if(f[i][j] == INF) cout <<".";
			else cout <<(f[i][j] % 2 == 0 ? '.' : '#');
			if(j == w) cout <<endl;
		}
	return 0;
}
```

---

