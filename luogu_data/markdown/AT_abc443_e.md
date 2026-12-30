# AT_abc443_e [ABC443E] Climbing Silver

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 搜索, 广度优先搜索 BFS
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc443_e

## 题目描述

有一个 $N \times N$ 的网格，位于从上往下第 $i$ 行和从左往右第 $j$ 列的单元格叫做 $(i,j)$。

网格由长度为 $N$ 的字符串 $S_1,S_2,\dots,S_N$ 描述。如果 $S_i$ 的第 $j$ 个字符是 `.`，$(i,j)$ 就是一个空单元格；如果是 `#`，$(i,j)$ 就是一个墙单元格。

最初，高桥君位于空单元格 $(N,C)$，并重复以下动作 $N-1$ 次：

- 如果他当前位于 $(r,c)$，则指定 $(r-1,c-1),(r-1,c),(r-1,c+1)$ 中的一个作为目的地。在此，他不能指定网格中不存在的单元格作为目的地。
- 如果目的地 $(a,b)$ 是一个墙单元格，则会出现以下情况：
    - 如果对于所有满足 $a < i \le N$ 的整数 $i$，即 $i\in[a+1,N]$，$(i,b)$ 当前是一个空单元格，那么他将摧毁位于 $(a,b)$ 的墙并移动到该处。也就是说，$(a,b)$ 变成空格，他移动到 $(a,b)$。
    - 否则，他将无法移动。在这种情况下，即使他没有进行 $N-1$ 次移动，也会立即结束移动。
- 如果目的地 $(a,b)$ 是一个空格，那么他会移动到 $(a,b)$。

输出长度为 $N$ 的字符串 $R$，满足以下条件：

- 如果他在移动过程中没有失败，可以到达 $(1,i)$，那么 $R$ 的第 $i$ 个字符是 `1`。
- 否则， $R$ 的第 $i$ 个字符为 `0`。

给你 $T$ 个测试用例，请逐一解决。

## 输入格式

输入内容由标准输入法提供，格式如下：

>$T\\$
>$\text{case}_1\\$
>$\text{case}_2\\$
>$\vdots\\$
>$\text{case}_T\\$


每个测试用例的格式如下：


>$N$ $C\\$
>$S_1\\$
>$S_2\\$
>$\vdots\\$
>$S_N\\$

## 输出格式

输出 $T$ 行。

第 $i$ 行应包含第 $i$ 个测试用例的答案。

## 样例

### 样例输入 #1

```text
5
5 3
.###.
..#..
#.#.#
#...#
##..#
2 2
##
..
4 1
####
####
####
.###
3 3
...
...
...
10 3
##.##.##.#
.####..#..
...#.#..#.
.#.#.#.#..
...####...
#.#.##....
.##...#...
#.##.....#
#....###.#
.#..#.#...
```

### 样例输出 #1

```text
10111
11
1000
111
0011010010
```

## 提示

### 样例 $1$ 解释

此输入包含五个测试用例。

例如，对于第一个测试用例，他可以在如下运动中到达 $(1,3)$ 而不会失败：

- 最初，他位于 $(5,3)$。
- 他移动到空格 $(4,2)$。
- $(3,3)$ 是一个有墙的单元格，但是由于 $(4,3),(5,3)$ 目前都是空单元格，他摧毁了 $(3,3)$ 处的墙并移动到 $(3,3)$。
- $(2,3)$ 是一个有墙的单元格，但是由于 $(3,3),(4,3),(5,3)$ 目前都是空格，因此他摧毁了 $(2,3)$ 处的墙，并移动到 $(2,3)$ 处。
- $(1,3)$ 是一个有墙的单元格，但是由于 $(2,3),(3,3),(4,3),(5,3)$ 目前都是空格，因此他摧毁了 $(1,3)$ 处的墙，并移动到 $(1,3)$ 处。

他可以到达 $(1,1),(1,3),(1,4),(1,5)$ 而不会在移动过程中失败，因此打印 `10111`。

### 数据规模与约定

- $T,N,C$ 是整数
- $1 \le T \le 50000$
- $2 \le N \le 3000$
- $1 \le C \le N$
- $S_i$ 是长度为 $N$ 的字符串，由 `.` 和 `#` 组成
- $S_N$ 的第 $C$ 个字符是 `.`
- 对于每个输入，$N^2$ 的总和不超过 $9 \times 10^6$

## 题解（共 25 篇，已抓取 25 篇）

### 题解 1：ABC443-E题解

- 作者：wrz_pussycat296（UID 1918972）
- 发布时间：2026-02-01 00:37
- 点赞：25
- 原文链接：https://www.luogu.com.cn/article/y2f01201

## 思路

一看这种题，直接动态规划。

我们定义 $v_{i,j}$ 表示是否能到达 $(i,j)$ 这个点，定义数组 $u_{i,j}$ 表示 $(i,j)$ 这个点下面是否都不为墙。

然后转移就很好办了。

如果当前不为墙且 $v_{i+1,j-1},v_{i+1,j},v_{i+1,j+1}$ 里有一个能被到达，$v_{i,j}$ 就能被到达。

如果当前为墙且 $u_{i,j}=1$ ，同样如果 $v_{i+1,j-1},v_{i+1,j},v_{i+1,j+1}$ 里有一个能被到达，$v_{i,j}$ 就能被到达。

再考虑转移 $u$，如果 $u_{i+1,j}=1$ 且 $u_{i,j}$ 不为墙或是墙能被打破，$u_{i,j}=1$。

最后输出就可以了。是不是很简单啊。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int T,N,C;
char S[3005][3005];
bool v[3005][3005],u[3005][3005];
int h,t;
int p[3005];
int main(){
    scanf("%d",&T);
    while(T--){
        scanf("%d%d",&N,&C);
        for(int i=1;i<=N;i++){
            scanf("%s",S[i]+1);
            for(int j=1;j<=N;j++)
            u[i][j]=0,v[i][j]=0;
        }
        u[N][C]=v[N][C]=1;
        for(int j=1;j<=N;j++)
        if(S[N][j]=='.')u[N][j]=1;
        for(int i=N-1;i>=1;i--){
			for(int j=1;j<=N;j++){
				if(S[i][j]=='.'){
					if(v[i+1][j]==1||v[i+1][j+1]==1||v[i+1][j-1]==1){
						v[i][j]=1;
					}
					if(u[i+1][j]==1)u[i][j]=1;
				}
				else{
					if(u[i+1][j]==1){
						if(v[i+1][j]==1||v[i+1][j+1]==1||v[i+1][j-1]==1){
							v[i][j]=1;
							if(u[i+1][j]==1)u[i][j]=1;
						}
					}
				}
				//cout<<i<<' '<<j<<' '<<v[i][j]<<' '<<u[i][j]<<endl;
			}
		}
		for(int j=1;j<=N;j++)
		cout<<v[1][j];
		cout<<endl;
    }
    return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc443/submissions/72905278)

---

### 题解 2：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：_zyx2012（UID 1934210）
- 发布时间：2026-02-01 11:53
- 点赞：19
- 原文链接：https://www.luogu.com.cn/article/znl8jcgd

来讲一下跑得飞快的做法（全网赛时通过中第 $16$ 快）。

这个东西很明显是可以 dp 的，$dp_{i,j}$ 表示第 $i$ 行 $j$ 列能不能走到。

如果你想算 $dp_{i,j}$：
- $s_{i,j}$ 是空地：直接从 $dp_{i+1,j-1}$、$dp_{i+1,j}$、$dp_{i+1,j+1}$ 转移过来。
- $s_{i,j}$ 是墙：分两种情况：
  - $s_{i,j}$ 是第 $j$ 列最靠下的墙：直接当作空地处理。
  - $s_{i,j}$ 不是第 $j$ 列最靠下的墙：那，如果我能到达第 $j$ 列最靠下的墙，我就能从第 $j$ 列最靠下的墙直接转移过来，否则，由于我们摧毁不了第 $j$ 列最靠下的墙，从哪都过不来，所以，令最靠下的墙为 $k$ 行 $j$ 列，直接从 $dp_{k,j}$ 转移过来。

然后这道题就做完啦！

[Code($82$ms)](https://atcoder.jp/contests/abc443/submissions/72887419)。

都看到这了还不点个赞，

~~那还是个人类吗？~~

---

### 题解 3：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-02-01 11:03
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/zonosctp

模板 BFS 或 DP。开一个二维数组 $vis$，$vis_{i,j}$ 表示第 $i$ 行第 $j$ 列能否到达。每次从第 $i$ 行向第 $i-1$ 行转移，同时用 $cnt_j$ 记录第 $j$ 列有多少个仍然存在的 `#`，即没有被摧毁的 `#` 的数量。如果要走到格子为 `.` 或那一列 $cnt$ 为 $0$，就可以走到。

```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned ll
#define pii pair<int,int>
#define pli pair<ll,int>
#define pil pair<int,ll>
#define pll pair<ll,ll>
#define fi first
#define se second
#define gtc getchar
#define ptc putchar
using namespace std;
const int N=3005;
int t;
int n,p;
char c[N][N];
int cnt[N];
int vis[N][N];
int main(){
	scanf("%d",&t);
	while(t--){
		scanf("%d%d",&n,&p);
		for(int i=1;i<=n;i++){
			scanf("%s",c[i]+1);
		}
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				vis[i][j]=0;
			}
			cnt[i]=(c[n][i]=='#');
		}
		vis[n][p]=1;
		for(int i=n;i>1;i--){
			for(int j=1;j<=n;j++){
				cnt[j]+=(c[i][j]=='#'&&vis[i][j]==0);
			}
			for(int j=1;j<=n;j++){
				if(!vis[i][j]) continue;
				if(j-1>0&&(c[i-1][j-1]=='.'||cnt[j-1]==0)){
					vis[i-1][j-1]=1;
				}
				if((c[i-1][j]=='.'||cnt[j]==0)){
					vis[i-1][j]=1;
				}
				if(j+1<=n&&(c[i-1][j+1]=='.'||cnt[j+1]==0)){
					vis[i-1][j+1]=1;
				}
			}
		}
		for(int j=1;j<=n;j++){
			if(vis[1][j]){
				ptc('1');
			}
			else{
				ptc('0');
			}
		}
		ptc('\n');
	}
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc443/submissions/72893313)。

---

### 题解 4：AT_abc443_e题解

- 作者：wujiawei36（UID 945494）
- 发布时间：2026-01-31 22:17
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/ybarcblf

第一眼看到题目没有思路，就先推个样例吧。

注意到最后一个样例比较适合手推（复杂度适中）。

样例（标注 `@` 的是起始位置）：

```
##.##.##.#
.####..#..
...#.#..#.
.#.#.#.#..
...####...
#.#.##....
.##...#...
#.##.....#
#....###.#
.#@.#.#...
```

根据题目要求，每次可以走到上一行的左、中、右三个位置（当位置存在时）。

如果目标位置是 `#` 且目标位置下面没有其它 `#`，则可以走到该位置并将该格改为 `.`。
如果目标位置是 `.` 也可以直接走到该位置。

根据此规则，可以推出上面样例能走到的所有位置（用 `@` 标注）：

```
##@@#@##@#
@#@@#@@#@@
@@@@@#@@@@
@#@@@#@#@.
@@@@###@..
#@@@##@...
@#@@@@#...
#@@@@....#
#@@@.###.#
.#@.#.#...
```

由此得出思路：从最后一行向上递推每行可以到的位置，同时累计计算当前行哪些列的 `#` 可能可以被消除。

Code:

```cpp
#include<bits/stdc++.h>
#define pii pair<int,int>
#define allof(o) (o).begin(),(o).end()
#define lowbit(x) ((x)&(-(x)))
using namespace std;
bitset<3005> a[3005];
bitset<3005> can_vis[3005],is_block;
int n,c;
void solve()
{
	cin>>n>>c;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
		{
			char c;
			cin>>c;
			if(c=='#')a[i][j]=1;
			else a[i][j]=0;
		}
	can_vis[n]=0;can_vis[n][c]=1;
	is_block=a[n];
	for(int i=n-1;i>=1;i--)
	{
		can_vis[i]=0;
		for(int j=1;j<=n;j++)
			if(can_vis[i+1][j-1]||can_vis[i+1][j]||can_vis[i+1][j+1])
				if(!a[i][j])can_vis[i][j]=1;
				else if(!is_block[j])
				{
					a[i][j]=0;
					can_vis[i][j]=1;
				}
		is_block|=a[i];
	}
	for(int i=1;i<=n;i++)cout<<can_vis[1][i];
	cout<<'\n';
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int _;
	for(cin>>_;_--;solve());
	return 0;
}
```

---

### 题解 5：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-02-01 12:28
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ffokufrh

讲个笑话：D、E、F 皆可 bfs。

- - -

注意到高桥可以将一列从头踹到尾，当且仅当他可以踹飞这一列最后一个墙。

那就先预处理一下每一列的最后一个墙，然后就可以愉快地 bfs 了。

先按照正常的走法走，如果可以踹飞最后一个墙，那么这一列其实都可以视为空地。

::::info[证明]
首先，不会出现这种情况。不然绕远路不纯无聊吗？

![](https://cdn.luogu.com.cn/upload/image_hosting/yjviqsvu.png)

所以如果深入一列，要么是直接去底层，要么是去解锁另一列。

所以两列间不会互相影响，可以视为空地。

:::warning[关于深入一列可能会解锁另一列的原因]
一目了然，不言而喻。
![](https://cdn.luogu.com.cn/upload/image_hosting/6povf4y9.png)
:::
::::

那做完了，直接 bfs 砸进去就可以了。其实找哪些列可视为空地和 bfs 可以柔一起。因为深入一列是在解锁之后的。

时间复杂度 $O(\sum N^2)$。

:::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int D[3][2] = {{-1, 1}, {-1, 0}, {-1, -1}};

int T, n, c, v[3010];
bool b[3010], f[3010], d[3010][3010];
string s[3010];
queue <pair <int, int>> q;

int main() {
	cin >> T;
	for ( ; T-- ; ) {
		cin >> n >> c;
		for (int i = 1 ; i <= n ; i++)
			cin >> s[i], s[i] = " " + s[i];
		for (int i = 1 ; i <= n ; i++) v[i] = b[i] = f[i] = 0;
		for (int i = 1 ; i <= n ; i++) for (int j = 1 ; j <= n ; j++) d[i][j] = false;
		q.push({n, c}), d[n][c] = true;
		for (int i = n ; i ; i--)
			for (int j = 1 ; j <= n ; j++)
				if (!v[j] && s[i][j] == '#') v[j] = i;
		while (!q.empty()) {
			int x = q.front().first, y = q.front().second;
			q.pop();
			if (x == 1) f[y] = true;
			else {
				for (int i = 0 ; i < 3 ; i++) {
					int xx = x + D[i][0], yy = y + D[i][1];
					if (xx < 1 || yy < 1 || xx > n || yy > n || d[xx][yy]) continue;
					if (s[xx][yy] == '.') d[xx][yy] = true, q.push({xx, yy});
					else if (v[yy] == xx || b[yy])
						b[yy] = true, d[xx][yy] = true, q.push({xx, yy});
				}
			}
		}
		for (int i = 1 ; i <= n ; i++) cout << f[i];
		puts("");
	}
	return 0;
}
```
:::

---

### 题解 6：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：Exscallop64_（UID 732034）
- 发布时间：2026-02-01 14:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uoq8agoq

## 题目简述

在一个 $n \times n$ 的网格图上，用 `#` 表示障碍，`.` 表示空地，高桥从 $(n,c)$ 出发，重复以下移动 $n - 1$ 次：

1. 如果他现在在格子 $(i,j)$，则他可以选择下面之一作为目的地：
   + $(i-1,j-1)$
   + $(i-1,j)$
   + $(i-1,j+1)$
   
    注意：不能选择不在网格内的格子作为目的地。
2. 如果目的地 $(a,b)$ 是障碍，则发生以下事件：
   + 若对于所有的 $a < x \le n$ 整数 $x$，格子 $(x,b)$ 均为空地，则高桥移动至 $(a,b)$，并摧毁这个障碍。
   + 否则，他移动失败，立刻结束当前及以后得移动。
3. 否则，$(a,b)$ 为空地，高桥移动至 $(a,b)$。

输出一个长度为 $n$ 的字符串 $R$，满足以下条件：

+ 若高桥能够在不失败的情况下，从 $(n,c)$ 移动至 $(1,i)$，则 $R$ 的第 $i$ 个字符为 `1`。
+ 否则，$R$ 的第 $i$ 个字符为 `0`。

## 思路

考虑可行性 DP，$f_{i,j} = 0/1$ 表示高桥不能/能走到 $(i,j)$。若格子 $(i,j)$ 为空地，那么直接根据走法进行转移，难点在于 $(i,j)$ 为障碍时的转移。

![](https://cdn.luogu.com.cn/upload/image_hosting/js2lwda5.png)

我们假设当前考虑的障碍格为红色的格子，它下方第一个障碍格为蓝色格子。

根据题意，我们能走到红格子当且仅当它下方的障碍格全部被摧毁，即全部被走过，那么红色格子一定是从蓝格子开始，走了若干步后到达的红格子。

比较人类直觉的是，你会认为是像橙色和绿色路径这样拐来拐去，不好处理。但其实别忽略了 $(i,j) \to (i-1,j)$ 的走法，所以你完全可以直接从蓝格子，一路往上，直达红格子，注意我们解决的是可行性问题，只要能到就行，不关心路径。

所以，我们可以写出如下转移，令 $nxt_{i,j}$ 为 $(i,j)$ 下方的第一个障碍的行数，特别地，如果没有或 $(i,j)$ 为空地则 $nxt_{i,j} = -1$，则有转移如下。

+ $nxt_{i,j}=1$，则直接根据走法转移，$f_{i,j} = \lor_{x \in \{-1,0,1\} \land 1 \le j+x \le n} f_{i+1,j+x}$。
+ 否则，$f_{i,j} = f_{nxt_{i,j},j}$。

直接转移，$nxt$ 可以 $O(n^2)$ 求，DP 过程 $O(n^2)$，故时间复杂度 $O(n^2)$，空间复杂度 $O(n^2)$。

```cpp
#include<bits/stdc++.h>

using namespace std;

using ll = long long;

const int MAXN = 3e3 + 5;

int n, c, nxt[MAXN][MAXN], dp[MAXN][MAXN];
char a[MAXN][MAXN];

void Solve(){
  cin >> n >> c;
  for(int i = 1; i <= n; i++){
    for(int j = 1; j <= n; j++){
      cin >> a[i][j];
      dp[i][j] = 0, nxt[i][j] = -1;
    }
  }
  for(int j = 1; j <= n; j++){
    for(int i = n, last = -1; i >= 1; i--){
      if(a[i][j] == '#') nxt[i][j] = last, last = i;
    }
  }
  dp[n][c] = 1;
  for(int i = n - 1; i >= 1; i--){
    for(int j = 1; j <= n; j++){
      if(~nxt[i][j]){
        dp[i][j] = dp[nxt[i][j]][j];
      }else{
        for(int x = -1; x <= 1; x++){
          if(j + x >= 1 && j + x <= n) dp[i][j] |= dp[i + 1][j + x];
        }
      }
    }
  }
  for(int i = 1; i <= n; i++){
    cout << dp[1][i];
  }
  cout << '\n';
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  int T; for(cin >> T; T; Solve(), T--);
  return 0;
}
``````

---

### 题解 7：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：Star_F（UID 1014580）
- 发布时间：2026-02-01 14:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mtfitxg2

## 题目思路：

判断可达性，我们考虑 dp。设 $dp_{i,j}$，如果能够到 $(i,j)$，则 $dp_{i,j}=1$，否则 $dp_{i,j}=0$。首先我们初始化所有 $dp_{i,j}=0$，然后所有的 $dp_{i,C}$ 显然为 $1$，对于 $dp_{i,j}$ 需要保证 $dp_{i+1,j-1},dp_{i+1,j},dp_{i+1,j+1}$ 至少有一个是 $1$，只有这样才能到达。接下来我们分来讨论：

- $(i,j)$ 为空格，显然此时 $dp_{i,j}=1$。
- $dp_{i,j}$ 已经为 $1$，跳过。
- $(i,j)$ 为墙，如果所有的 $(k,j), i<k\le n$ 全部为空格，那么 $dp_{i,j}=1$，并且所有的 $dp_{t,j}, 1\le t<i$ 也为 $1$（原理和初始化的时候一样）。判断可以预处理出来。

时间复杂度 $\mathcal{O}(\sum n^2)$。

## 代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
int main(){
    int t, n, c;
    cin >> t;
    while (t--){
        cin >> n >> c, c--;
        vector<string> s(n);
        vector<int> low(n, -1);
        for (int i = 0; i < n; i++){
            cin >> s[i];
            for (int j = 0; j < n; j++)
                if (s[i][j] == '#') low[j] = i;
        }
        vector<vector<int>> dp(n, vector<int>(n, 0));
        for (int i = 0; i < n; i++) dp[i][c] = 1;
        for (int i = n - 2; i >= 0; i--){
            for (int j = 0; j < n; j++){
                if (dp[i][j] > 0) continue;
                bool ok = 0;
                if (dp[i + 1][j] > 0) ok = 1;
                if (j > 0 && dp[i + 1][j - 1] > 0) ok = 1;
                if (j + 1 < n && dp[i + 1][j + 1] > 0) ok = 1;
                if (ok){
                    if (s[i][j] == '.') dp[i][j] = 1;
                    else{
                        if (low[j] == i)
                            for (int k = 0; k <= i; k++) dp[k][j] = 1;
                    }
                }
            }
        }
        for (auto &nx : dp[0]) cout << nx;
        cout << endl;
    }
    return 0;
}
```

---

### 题解 8：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：wanghuwang666（UID 1179108）
- 发布时间：2026-02-01 13:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ls3xqym3

借鉴了 jzc 大佬的思路，膜拜。

题意：你站在一个地图的指定点处，每次可以向左上，正上或右上方移动一格，如果这个格子是墙，且这一列这个格子下方没有墙，就可以将这个墙清除，问对于第一行每一个点是否能到达。

观察清除墙的规则，可以发现，如果到达一列最下方的或以下，一直往上走，那么这一列所有的墙都可以被清空，换句话说，第 $j$ 列最后一个障碍在第 $k$ 行，且当前到达了 $(i,j)$ 且 $i\ge k$，那么第 $j$ 列的所有障碍都可以被无视，相当于第 $j$ 列被打通了。

记录每一列的打通情况，广搜可以解决。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long

using namespace std;

char a[3005][3005];
bool vis[3005][3005];
//记录是否到达过 
int ope[3005],las[3005];
// ope记录打通情况,las表示每一列的最后一个障碍 
int dx[4]={-1,-1,-1};
int dy[4]={-1,0,1};//增量数组减少码量 
void solve(){
	int n,c;
	scanf("%d%d",&n,&c);
	for(int i=1;i<=n;i++)scanf("%s",a[i]+1);
	for(int i=1;i<=n;i++){
		ope[i]=las[i]=0;
		for(int j=1;j<=n;j++)vis[i][j]=0;
	}//多组数据记得清空 
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			if(a[i][j]=='#')
				las[j]=max(las[j],i);
	queue<pair<int,int> > q;
	q.push({n,c});
	vis[n][c]=1;
	ope[c]=1;
	while(q.size()){
		int x=q.front().first;
		int y=q.front().second;
		q.pop();
		for(int i=0;i<3;i++){
			int xx=x+dx[i],yy=y+dy[i];
			if(xx<1||xx>n||yy<1||yy>n||vis[xx][yy])continue;
			if(a[xx][yy]=='#'&&!ope[yy]&&xx<las[yy])continue;
			if(xx>=las[yy])ope[yy]=1;
			vis[xx][yy]=1;
			q.push({xx,yy});
		} 
	}
	for(int i=1;i<=n;i++)cout<<vis[1][i];
	cout<<endl;
	return;
}
int main(){
	int T;
	scanf("%d",&T);
	while(T--){
		solve();
	} 
	return 0;
}
```

---

### 题解 9：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：Luojt95（UID 1421381）
- 发布时间：2026-02-01 14:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/riytqzk1

[题目传送门](https://www.luogu.com.cn/problem/AT_abc443_e)。

第一次做了 $5$ 题 ABC，写篇题解庆祝一下。
### 思路
如果在 $N\times N$ 的网格中无障碍，我们可以使用动态规划来判断可到达状态。

现在多加了一个条件，当格子是障碍时，只有当格子正下方无障碍，才能消毁障碍并走到它上面。也就是说，我们如果可以成功走到这一列的最下面的一个障碍并销毁它，我们就可以在这一列上畅通无阻，因为我们可以一直向正上方走并走到最上面。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=3010;
int t,n,c;
char a[N][N];
int dp[N][N],s[N],is[N];
signed main()
{
	cin>>t;
	while(t--)
	{
		cin>>n>>c;
		for(int i=1;i<=n;i++)
		{
			for(int j=1;j<=n;j++)
			{
				cin>>a[i][j];
				dp[i][j]=0;
			}
		}
		for(int i=1;i<=n;i++) is[i]=0;
		dp[n][c]=1;
		for(int j=1;j<=n;j++)
		{
			s[j]=0;
			for(int i=n;i>=1;i--)
			{
				if(a[i][j]=='#')
				{
					s[j]=i;
					break;
				}
			}
		}
		for(int i=n-1;i>=1;i--)
		{
			for(int j=1;j<=n;j++)
			{
				if(a[i][j]=='#'&&!is[j]&&s[j]!=i) continue;
				if(j>=2&&dp[i+1][j-1]) dp[i][j]=1;
				if(dp[i+1][j]) dp[i][j]=1;
				if(j<n&&dp[i+1][j+1]) dp[i][j]=1;
				if(s[j]==i&&dp[i][j]) is[j]=1;
			}
		}
		for(int i=1;i<=n;i++) cout<<dp[1][i];
		cout<<'\n';
	}
	return 0;
}
```

---

### 题解 10：AT_abc443_e [ABC443E] Climbing Silver 题解

- 作者：Iris_Aurora（UID 319214）
- 发布时间：2026-02-01 13:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o7w2rdyc

> $T$ 组数据，有一个 $n\times n$ 的网格，第 $i$ 行 $j$ 列的格子称为 $(i,j)$，$s_{i,j}=./\#$ 表示 $(i,j)$ 是空地/墙壁。
>
> 初始时你位于空格子 $(n,c)$，并执行以下移动 $n-1$ 次：
>
> 假设当前位于 $(x,y)$，你可以选择移动到 $(x-1,y-1)/(x-1,y)/(x-1,y+1)$。
>
> 若目标格子 $(p,q)$ 是空地那么直接移动，或者若 $(p,q)$ 是墙且满足在当前情况下，$\forall i\in [p+1,n],(i,q)$ 为空地，则将 $(p,q)$ 变为空地，移动到 $(p,q)$（这个变为空地的操作可以影响后续移动），否则无法移动。
>
> 输出一个长度为 $n$ 的字符串 $R$ 满足以下条件，$R_i=1/0$ 表示从 $(n,c)$ 能否移动到 $(1,i)$。
>
> $1\le T\le 5\times 10^4,2\le n\le 3000,1\le c\le n$。

怎么我先做的 F 才回来做 E。

首先可以设计出朴素 dp 状态，令 $f_{i,j}$ 表示 $(i,j)$ 是否可达，$cl_{i,j}$ 表示在可以到达 $(i,j)$ 时，$(i,j)$ 下面能否做到没有墙壁，$exi_{i,j}$ 表示 $(i,j)$ 在原图中下面有没有墙壁。

我们考虑 $f_{i,j}$ 的转移：

首先若 $(i,j)$ 为空地，那么只需看 $(i+1,j-1)/(i+1,j)/(i+1,j+1)$ 有没有可达的就行。

然后若 $(i,j)$ 是墙壁：

- 若本来下方就没有墙（$exi_{i,j}=0$）则说明可以把 $(i,j)$ 变成空地，同样只需看后继节点是否可达。

- 否则 $(i,j)$ 要看转移到 $(i+1,j)$ 时下方是否可以做到没有墙壁（$cl_{i+1,j}=1$），如果可以那么说明 $(i,j)$ 也可以变成空地，否则不行。

  （当 $s_{i+1,j}=\#$ 时 $(i,j)$ 只能从正下方的 $(i+1,j)$ 转移过来，但是当 $s_{i+1,j}=.$ 的时候实际上时可以从三个后继转移的，但是显然空地一定是能转移的，所以 $cl_{i+1,j}$ 刻画的是下面的墙壁状态，所以只转移 $(i+1,j)$ 也是对的）。

然后是 $cl_{i,j}$ 的转移：

若 $f_{i,j}=0$ 那么 $cl_{i,j}=0$（说明 $(i,j)$ 是墙且无法清除），

剩下就是 $f_{i,j}=1$ 的情况：

- 对于原图中没有墙（$exi_{i,j}=0$）的，显然本来就没有墙，$cl_{i,j}=1$。

- 对于当前格子为墙（$s_{i,j}=\#$）的，那么说明 $(i,j)$ 的墙被清除掉了，$cl_{i,j}=1$。

- 否则就是原图中存在墙且当前格子为空地（$exi_{i,j}=1\land s_{i,j}=.$），那么我们继承 $(i,j)$ 下面的格子 $(i+1,j)$ 的状态（因为 $(i,j)$ 这个格子对于是否全部清除没有影响）。

我们很容易发现做一下滚动数组那么 $i$ 这一维可以压掉（虽然貌似并不需要压）。

然后直接做就行，时间复杂度 $\mathcal{O}(n^2)$。

```c++
#include<bits/stdc++.h>
#define FL(i,a,b) for(int i=(a);i<=(b);i++)
#define FR(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
#define ull unsigned long long
#define ld long double
#define PII pair<int,int>
using namespace std;
const int MAXN = 3e3 + 10;

int n,ps;
char s[MAXN][MAXN];
bool f[MAXN],cf[MAXN];
bool g[MAXN],cg[MAXN];
bool exi[MAXN][MAXN];

int main(){
	int Num;
	scanf("%d",&Num);
	while(Num--){
		scanf("%d%d",&n,&ps);
		FL(i,1,n) scanf("%s",s[i]+1);
		FL(i,1,n) exi[n][i]=0;
		FR(i,n-1,1)
			FL(j,1,n)
				exi[i][j]=(s[i+1][j]=='#'?1:exi[i+1][j]); 
		FL(i,1,n) f[i]=cf[i]=0;
		f[ps]=cf[ps]=1;
		FR(i,n-1,1){
			FL(j,1,n){
				g[j]=0;
				bool fg=(j>1&&f[j-1])|f[j]|(j<n&&f[j+1]);
				if(s[i][j]=='.') g[j]=fg;
				else if(!exi[i][j]) g[j]=fg;
				else g[j]=cf[j];
				cg[j]=0;
				if(!g[j]) cg[j]=0;
				else{
					if(s[i][j]=='#') cg[j]=1;
					else if(!exi[i][j]) cg[j]=1;
					else cg[j]=cf[j];
				}
			}
			FL(j,1,n) f[j]=g[j],cf[j]=cg[j];
		}
		FL(i,1,n) putchar(f[i]?'1':'0');
		puts("");
	}
}
```

---

### 题解 11：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：cogimyun（UID 952377）
- 发布时间：2026-02-01 13:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/00bux9pf

先考虑不存在墙时怎么做，我们可以直接 bfs 搜出所有可以到达的点。接下来，考虑墙怎么处理，根据题意，一个墙 $(i,j)$ 可以变为空地，当且仅当 $\forall k>i$ 满足 $(k,j)$ 都是空地，于是我们分两类讨论：

1. 在原图上 $\forall k>i$ 满足 $(k,j)$ 都是空地，即 $(i,j)$ 在这第 $j$ 列中没有后继墙了，那此时 $(i,j)$ 可以直接变为空地，且在 bfs 过程中标为可到达；
2. 相反，在原图上 $\exists k>i$ 满足 $(k,j)$ 是墙，即  $(i,j)$ 在这第 $j$ 列中有后继墙，我们找到最小的 $k>i$ 满足 $(k,j)$ 是墙，如果 $(k,j)$ 是可到达的，证明第 $j$ 列中 $(k,j)$ 及之后的墙已经全部成为空地，所以 $(i,j)$ 可以直接变为空地，且在 bfs 过程中标为可到达，如果 $(k,j)$ 是不可到达的，那么同理 $(i,j)$ 也是不可到达的。

我们对于后继墙可以使用 vector 维护每列墙的行号，每次二分查找第一个后继墙即可，时间复杂度为 $O(n^2\log n)$。

### CODE

```cpp
#include<bits/stdc++.h>
using namespace std;
int t,n,c;
string s;
bitset<3005> book[3005],a[3005];
vector<int> e[3005];
void bfs(){
    queue<pair<int,int>> q;
    q.push({n,c});
    book[n][c]=1;
    while(!q.empty()){
        auto u=q.front();
        q.pop();
        if(u.first==1)continue;
        for(int i=u.second-1;i<=u.second+1;i++){
            if(i<=0||i>n||book[u.first-1][i])continue;
            if(a[u.first-1][i]){
                auto it=upper_bound(e[i].begin(),e[i].end(),u.first-1);
                if(it==e[i].end()){
                    q.push({u.first-1,i});
                    book[u.first-1][i]=1;
                }else if(book[*it][i]){
                    q.push({u.first-1,i});
                    book[u.first-1][i]=1;
                }
            }
            else{
                q.push({u.first-1,i});
                book[u.first-1][i]=1;
            }
        }
    }
}
int main(){
    ios::sync_with_stdio(0);
    cout.tie(0),cout.tie(0);
    cin>>t;
    while(t--){
        cin>>n>>c;
        for(int i=1;i<=n;i++)e[i].clear();
        for(int i=1;i<=n;i++){
            cin>>s;
            for(int j=0;j<n;j++){
                a[i][j+1]=(s[j]=='#');
                if(a[i][j+1])e[j+1].push_back(i);
            }
            book[i].reset();
        }
        bfs();
        for(int i=1;i<=n;i++)cout<<book[1][i];
        cout<<endl;
    }
    return 0;
}
```

---

### 题解 12：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：wurang（UID 836786）
- 发布时间：2026-02-01 11:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/om6d3j03

简单递推，感觉没 D 难。

记 $f_{i,j}$ 表示第 $i$ 行第 $j$ 列能否到达。

从第 $N$ 列递推至第 $1$ 列，对于第 $i$ 行第 $j$ 列的点，分情况讨论（此处的讨论只有上面的情况均不成立才能进行讨论）：

1. 如果 $\left(i+1,j-1\right),\left(i+1,j\right),\left(i+1,j+1\right)$ 均无法到达，那么这个点显然无法到达。
2. 如果该点是 `.`，可以直接到达。
3. 如果该点是第 $j$ 列最下面的墙，那么可以摧毁，否则无法摧毁。

记录每一列最下面的墙即可。

:::success[code]
```cpp
#include <bits/stdc++.h>
#define int long long 
using namespace std;
inline int rd(){int x=0,f=1;char ch=getchar();while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}return x*f;}
#define _ 5005

int t, n, c;
char mp[_][_];
bool f[_][_];
vector <int> vec[_];

signed main()
{   
    t = rd();
    while(t--)
    {
        n = rd(), c = rd();
        for(int i = 1; i <= n; i++) vec[i].clear();
        for(int i = 1; i <= n; i++)
            for(int j = 1; j <= n; j++) 
            {
                f[i][j] = 0;
                cin >> mp[i][j];
                if(mp[i][j] == '#') vec[j].emplace_back(i);
            }
        f[n][c] = 1;
        for(int i = n-1; i >= 1; i--)
        {
            for(int j = 1; j <= n; j++)
            {
                bool g = 0;
                g = f[i+1][j-1] | f[i+1][j] | f[i+1][j+1];
                if(!g) continue;
                if(mp[i][j] == '.') {f[i][j] = 1; continue;}
                else if(vec[j].back() == i) f[i][j] = 1, vec[j].pop_back();
            }
        }
        for(int i = 1; i <= n; i++) cout << f[1][i];
        cout << "\n";
    }
    return 0;
}
```
:::

---

### 题解 13：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：liluhexuan（UID 1110924）
- 发布时间：2026-02-01 11:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/he72roz3

~~我不会告诉你我在结束前九分钟通过该题。~~

考虑 dp。

我们设一个 $dp_{i,j}$，表示第 $i$ 行、第 $j$ 列能否到达，真为可达，否为不可达。

我们注意到对于一个空地，它可以从该点的左后方、正后方或右后方转移而来，可知对于空地的状态转移方程。对于一个墙，必须将在它后面所有墙都干掉才行，也就是从该列最靠后的墙的左后方、右后方、正后方转移而来，可知状态转移方程。

发现最靠后的墙的转移规律和空地是一样的，所以我们把这两种情况合并。

:::warning[注意]{open}
  1. 转移时不需要考虑转移来的点是墙还是空地！
  2. 要从后往前转移！因为移动线路是从后到前。
  3. 多组输入，注意所有数组都要清空！
:::

具体看代码：

```cpp
#include<vector>
#include<iostream>
#include<algorithm>
using namespace std;
#define int long long
const int N=3005,P=998244353;
char a[N][N];
int mx[N],dp[N][N];
void slove(){
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			cin>>a[i][j];
			if(a[i][j]=='#')
				mx[j]=max(mx[j],i); //统计该列最靠后的墙
		}	
	}
	dp[n][m]=1;
	for(int i=n;i>=1;i--){
		for(int j=1;j<=n;j++){
			if(a[i][j]=='.'||i==mx[j]){
				dp[i][j]|=dp[i+1][j-1];
				dp[i][j]|=dp[i+1][j];
				dp[i][j]|=dp[i+1][j+1];		
			}
			if(a[i][j]=='#') dp[i][j]|=dp[mx[j]][j]; //一路踢墙过来
		}
	}
	for(int i=1;i<=n;i++)
		cout<<dp[1][i];
	cout<<endl;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++)
			dp[i][j]=0,mx[j]=0; //两者都要初始化！
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;
	cin>>T;
	while(T--) slove();
	return 0;
}
```

时间复杂度 $\mathcal O(nm)$，没啥问题。

闲话：做的时候期末考试出分了，~~于是一片惨叫~~。具体看[此](https://www.luogu.me/paste/jprbw0os)。

最后，~~无耻的~~求过。

---

### 题解 14：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：AnotherDream（UID 1208546）
- 发布时间：2026-02-01 11:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uded91w4

## 题意简述
一个 $N\times N$ 的矩阵，有障碍和空格。初始在 $\left(N,C\right)$ 位置，每次可以向上，左上，右上三个位置移动，如果一个障碍的下面都是空格，就可以拆掉障碍，问你第一行每个点的可达性。
## 思路
BFS，预处理出每一列下面有多少连续的空格，在 BFS 的时候如果能拆就直接拆，暴力更新维护的这个东西。因为在更新的时候每个点只会被走一次，所以时间复杂度可行。
## 代码
``` cpp
#include <bits/stdc++.h>
using namespace std;
#define fir first
#define sec second
#define debug cerr<<"The code runs successfully.\n";
#define endl '\n'
#define TRACE 1
#define tcout TRACE && cout
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
#define int long long
const int P = 998244353; 
const int Base = 33331;
#ifdef int
const int INF = 0x3f3f3f3f3f3f3f3f;
#else
const int INF = 0x3f3f3f3f;
#endif
const int N = 3e3 + 10, M = 1e6 + 10;
int n,c,T;
char a[N][N];
bool vis[N][N],ccf[N][N];
//ccf是每一列下面连续的空格
int dx[]={0,-1,-1,-1},dy[]={0,-1,0,1};
queue<pair<int,int>> q;
void solve() {
	cin>>n>>c;
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			vis[i][j]=0;
			cin>>a[i][j];
			ccf[i][j]=0;//多测清空
		}
	}
	for(int j=1;j<=n;j++) {
		int pos=0;
		for(int i=1;i<=n;i++) {
			if(a[i][j]=='#') pos=i;
		}
		for(int i=pos+1;i<=n;i++) ccf[i][j]=1;//预处理每一列下面连续的空格
	}
	q.push({n,c});
	while(!q.empty()) {//BFS
		int x=q.front().fir,y=q.front().sec;
		q.pop();
		if(vis[x][y]) continue;
		vis[x][y]=1;
		for(int i=1;i<=3;i++) {
			int nx=x+dx[i],ny=y+dy[i];
			if(nx>=1&&nx<=n&&ny>=1&&ny<=n&&vis[nx][ny]==0) {
				if(a[nx][ny]=='.') q.push({nx,ny});
				else if(ccf[nx+1][ny]) {//可以拆掉
					a[nx][ny]='.';
					ccf[nx][ny]=1;
					int orz=nx-1;
					while(orz>=1&&a[orz][ny]=='.') ccf[orz][ny]=1,orz--;
					q.push({nx,ny});
				}
			}
		}
	}
	for(int i=1;i<=n;i++) cout<<vis[1][i];
	cout<<endl;
}
signed main() {
	fst;
	cin>>T;
	while(T--) solve();
	return 0;
}
```

---

### 题解 15：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：FHQ_Treap（UID 1120828）
- 发布时间：2026-02-01 10:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/94kvyun7

妙啊！

这题一眼 DP，不过和普通的 DP 还是有亿点区别。

考虑设 $f_{i,j}$ 表示目前能否到 $(i,j)$，也就是说 $f_{i,j}$ 是一个 `bool` 值。

首先 $\forall i \in [1,N],\ f_{i,c} = 1$ 肯定是没问题的，然后对于普通的 $f_{i,j}$，考虑它最多能从哪三个地方到达，显然分别是 $(i+1,j),(i+1,j-1),(i+1,j+1)$。

考虑到如果 $(i,j)$ 是一个空单元格，那肯定是 $f_{i,j} = [f_{i+1,j}+f_{i+1,j-1}+f_{i+1,j+1}>0]$，但是如果 $(i,j)$ 是一个墙壁单元格呢？其实也不难，题目的要求是对于所有 $i<k \le N$，均满足 $S_{k,j}$ 为空单元格，这个预处理很简单，但是 $S$ 会变动，所以预处理数组也要变动，但是在 DP 中想要对于每个状态都维护数组是非常困难的。这里我们有一个巧妙的解决方法，因为考虑到题目的约束中 $j$ 不变，也就是说我们每次遇到墙壁单元格处理的都是一个列，那对于 $(i,j)$，它肯定是这个列中墙壁单元格的最大 $i$，所以 $(i,j)$ 既然可达，那对于 $\forall k \in [1,i-1],\ f_{k,j} = 1$ 这个命题也一定是正确的了。所以预处理数组根本不需要变化。

**对于第三个转移点 $(i+1,j+1)$，需要进行 $j<n$ 的特判，因为如果 $j = n$，$j+1 = n+1$，而 $n+1$ 情况未知，很有可能有不干净的值，会出现误判。当然了，对于第二个转移点 $(i+1,j-1)$ 没关系，因为当 $j = 1$ 时，$j-1 = 0$，但是没关系，因为 $0$ 这个下标从来不会被用，一直都是 $0$。**

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 3e3+5;
char s[N][N];
int f[N][N];
int ss[N];
int main()
{
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
	int _;
	cin >> _;
	for(int __ = 1;__<=_;++__)
	{
		int n,c;
		cin >> n >> c;
		for(int i = 1;i<=n;++i)
		{
			ss[i] = 0;
		}
		for(int i = 1;i<=n;++i)
		{
			for(int j = 1;j<=n;++j)
			{
				cin >> s[i][j];
				if(s[i][j] == '#')
				{
					ss[j] = i;
				}
				f[i][j] = 0;
			}
			f[i][c] = 1;
		}
		for(int i = n-1;i;--i)
		{
			for(int j = 1;j<=n;++j)
			{
				if(f[i][j])
				{
					continue;
				}
				int flag = 0;
				flag|=f[i+1][j];
				flag|=f[i+1][j-1];
				flag|=j<n&&f[i+1][j+1];
				if(flag)
				{
					if(s[i][j] == '.')
					{
						f[i][j] = 1;
					}
					else
					{
						if(ss[j] == i)
						{
							for(int k = 1;k<=i;++k)
							{
								f[k][j] = 1;
							}
						}
					}
				}
			}
		}
		for(int i = 1;i<=n;++i)
		{
			cout << f[1][i];
		}
		cout << '\n';
	}
    return 0;
}
```
::::

---

### 题解 16：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：MaiJingYao666（UID 736024）
- 发布时间：2026-02-01 10:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/op6sv1ls

# AT_abc443_e [ABC443E] Climbing Silver
真的是傻了，看错题面看错 1 小时。  
***
其实不难发现鉴于题目的破坏墙的要求，对于一列中的所有墙必须从下往上一个一个全都破坏，但换而言之，只要破坏了一列中最下面的墙，整列都能遍历到。于是朴素的 bfs 一下就搞定了。  

不明白赛时为什么只有
***
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=3050;
int T,n,c;
string s[N];
int vis[N][N];
int to[N][N],f[N];
void bfs(){
	queue<pair<int,int>> q;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++) vis[i][j]=0;
	}
	vis[n][c]=1;
	q.push({n,c});
	while(q.size()){
		auto d=q.front();
		q.pop();
		if(d.first==1) continue;
		for(int x=-1;x<=1;x++){
			int xx=d.first-1,yy=d.second+x;
			if(yy==0 || yy>n) continue;
			if(xx==0) continue;
			if(vis[xx][yy]) continue;
			if(s[xx][yy]=='.'){
				vis[xx][yy]=1;
				q.push({xx,yy});
			}
			else if(xx==f[yy]){
				for(int i=xx;i>=1;i--){
					if(!vis[i][yy]) q.push({i,yy});
					vis[i][yy]=1;
				}
			}
		}
	}
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>T;
	while(T--){
		cin>>n>>c;
		for(int i=1;i<=n;i++){
			cin>>s[i];
			s[i]=" "+s[i];
		}
		for(int j=1;j<=n;j++){
			f[j]=0;
			for(int i=1;i<=n;i++){
				if(s[i][j]=='#') f[j]=i;
			}
		}
		bfs();
		for(int i=1;i<=n;i++){
			cout<<vis[1][i];
		}
		cout<<'\n';
	}
}
```

---

### 题解 17：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：cpwh（UID 739534）
- 发布时间：2026-02-01 10:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6x58woqf

# 思路

首先考虑暴力枚举。从原点出发跑一遍广搜，如果目标点为墙就向下翻一遍是否有墙，如果有则不能走，否则就将墙改为空地，最后看看在第一排访问了哪些点即可。时间复杂度 $O(n^3)$，显然无法通过此题。

想办法优化，我们预处理 $highest_i$ 表示第 $i$ 列中最下面的墙的横坐标。当判定能否到达点 $(x, y)$ 时，若点 $(x, y)$ 为墙，若 $highext_y = x$，则这是最底下一堵墙，否则不是。

然后就愉快的炸了，因为我们还需要更新。根据题目中的要求，一堵墙被拆除后算作空地，此时该墙上面的点也变得可拆除了。

我们预处理 $lst_{i,j}$ 表示点 $(i,j)$ 的上方离得最近的墙的横坐标。在广搜时，设当前位置为 $(x,y)$，若 $(x,y)$ 为墙，则说明 $(x,y)$ 被拆除了，且其下方的所有墙都被拆除了，此时最下方的一堵墙的横坐标应为 $lst_{x,y}$，故此时我们更新 $highext_y=lst_{x,y}$。

此时时间复杂度 $O(n^2)$，足以通过此题。

# 代码

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;
const ll N = 3005, inf = 4e18;

ll T, n, c, hig[N], lst[N][N], ls;

bool mp[N][N], vis[N][N];

string s;

queue<pair<ll, ll> > q;

ll d[3] = {-1, 0, 1}; // 方向数组

void init() {
	while (!q.empty()) q.pop(); // 多测不清空，亲人两行泪
}

void solve() {
	cin >> n >> c;
	for (ll i = 1; i <= n; ++i) {
		cin >> s;
		hig[i] = 0; // 多测不清空，亲人两行泪
		for (ll j = 1; j <= n; ++j) {
			char ch = s[j - 1]; // 存图
			vis[i][j] = 0;
			if (ch == '.') mp[i][j] = 1;
			else mp[i][j] = 0;
		}
	}
	for (ll j = 1; j <= n; ++j) {
		for (ll i = n; i >= 1; --i) {
			if (!mp[i][j]) {
				hig[j] = i; // 预处理highest数组
				break;
			}
		}
	}
	for (ll j = 1; j <= n; ++j) {
		ls = 0;
		for (ll i = 1; i <= n; ++i) {
			lst[i][j] = ls; // 预处理lst
			if (!mp[i][j]) ls = i;
		}
	}
	vis[n][c] = 1; // 避免走重复的路，节省时间
	q.push(make_pair(n, c));
	while (!q.empty()) {
		ll x = q.front().first, y = q.front().second;
//		cout << x << ' ' << y << ' ' << lst[x][y] << '\n';
		q.pop();
		if (!mp[x][y]) hig[y] = min(hig[y], lst[x][y]); // 更新highest
//		cout << hig[y] << '\n';
		for (ll i = 0; i < 3; ++i) {
			ll nx = x - 1, ny = y + d[i]; // 下一步走哪
//			cout << hig[ny] << '\n';
			if (nx < 1 || ny < 1 || ny > n || vis[nx][ny] || !mp[nx][ny] && nx < hig[ny]) continue; // 判定是否出界或走过或属于不可拆除的墙
			vis[nx][ny] = 1; // 将其标记为走过
			q.push(make_pair(nx, ny)); // 加入队列
		}
	}
	for (ll i = 1; i <= n; ++i) {
		if (vis[1][i]) cout << 1; // 若其被标记过，则说明走过，显然可达
		else cout << 0; // 否则显然不可达
	}
	cout << '\n';
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0); //关同步流，加快时间
	for (cin >> T; T--; init()) solve();
	return 0;
}

/*
1
4 1
####
####
####
.###
*/ 
```

---

### 题解 18：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：szh_AK_all（UID 939431）
- 发布时间：2026-02-01 09:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1gk95y34

比 D 简单。

首先我们可以用 $s_{i,j}$ 来记录第 $i\sim n$ 行的第 $j$ 列是否存在墙，然后设 $f_{i,j,0/1}$ 表示第 $i$ 行第 $j$ 列的格子是否可以到达，并且此时第 $i+1\sim n$ 行的第 $j$ 列的墙是否都被消除了。

边界显然为 $f_{n,c,1}=1$。然后自下而上进行转移，对于 $(i,j)$ 这个格子，我们可以从 $(i+1,j-1),(i+1,j+1),(i+1,j)$ 转移而来。对于前两者，首先我们需要 $(i+1,*)$ 这个格子能被到达，此为则对于 $(i,j)$ 这个格子是空还是墙进行讨论。若该格子为墙，则需要满足 $s_{i+1,j}=0$ 才能让该格子被到达；否则，则根据 $s_{i+1,j}$ 来对相应的 $f_{i,j,0/1}$ 进行转移。

若从 $(i+1,j)$ 这个格子转移，还是分类讨论。若 $(i,j)$ 为墙，而 $f_{i+1,j,0}=1$，则 $f_{i,j,0}=1$；若为空，则 $f_{i,j,k}=\max(f_{i,j,k},f_{i+1,j,k})$。

### Code
```cpp
#include <bits/stdc++.h>
using namespace std;
char a[3005][3005];
int f[3005][3005][2], s[3005][3005];

int main() {
	int t;
	cin >> t;
	while (t--) {
		int n, c;
		cin >> n >> c;
		for (int i = 1; i <= n; i++)
			for (int j = 1; j <= n; j++)
				cin >> a[i][j];
		for (int i = 0; i <= n + 1; i++)
			for (int j = 0; j <= n + 1; j++)
				s[i][j] = f[i][j][0] = f[i][j][1] = 0;
		//第i-n行的第j列有没有墙
		for (int i = n; i >= 1; i--)
			for (int j = 1; j <= n; j++)
				s[i][j] = (s[i + 1][j] | (a[i][j] == '#'));
		/*	for (int i = 1; i <= n; i++) {
				for (int j = 1; j <= n; j++)
					cout << s[i][j] << " ";
				cout << "\n";
			}*/
		f[n][c][0] = f[n][c][1] = 1;
		for (int i = n - 1; i >= 1; i--) {
			for (int j = 1; j <= n; j++) {
				if (j - 1 >= 1) {
					if (a[i][j] == '#' && !s[i + 1][j] && f[i + 1][j - 1][0] + f[i + 1][j - 1][1])
						f[i][j][0] = f[i][j][1] = 1;
					else if (a[i][j] == '.') {
						if (f[i + 1][j - 1][1] + f[i + 1][j - 1][0]) {
							if (!s[i + 1][j])
								f[i][j][0] = f[i][j][1] = 1;
							else
								f[i][j][1] = 1;
						}
					}
				}
				if (j + 1 <= n) {
					if (a[i][j] == '#' && !s[i + 1][j] && f[i + 1][j + 1][1] + f[i + 1][j + 1][0])
						f[i][j][0] = f[i][j][1] = 1;
					else if (a[i][j] == '.') {
						if (f[i + 1][j + 1][1] + f[i + 1][j + 1][0]) {
							if (!s[i + 1][j])
								f[i][j][0] = f[i][j][1] = 1;
							else
								f[i][j][1] = 1;
						}
					}
				}
				if (a[i][j] == '#' && f[i + 1][j][0])
					f[i][j][0] = f[i][j][1] = 1;
				if (a[i][j] == '.')
					for (int k = 0; k <= 1; k++)
						f[i][j][k] = max(f[i][j][k], f[i + 1][j][k]);
			}
		}
		/*	for (int i = 1; i <= n; i++) {
				for (int j = 1; j <= n; j++)
					cout << f[i][j][0] << " ";
				cout << "\n";
			}*/
		for (int i = 1; i <= n; i++)
			cout << max(f[1][i][0], f[1][i][1]);
		cout << "\n";
	}
}
```

---

### 题解 19：【BFS】ABC443E

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-02-01 08:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tw5eolam

# 【BFS】ABC443E

[原题链接](https://atcoder.jp/contests/abc443/tasks/abc443_e)

## 简要题意

在一个 $N \times N$ 的网格中，高桥君初始位于 $(N, C)$。他需要进行 $N-1$ 次移动，每次从 $(r, c)$ 移动到 $(r-1, c-1), (r-1, c), (r-1, c+1)$ 之一。

**移动规则：**

- 若目标格是空地 `.`，直接移动。
- 若目标格是墙 `#`，必须满足该格**下方直到最后一行**的所有格子**当前**都是空地，才能破坏这面墙并移动过去。

求第一行的哪些格子 $(1, i)$ 是可达的。

## 思路

破坏墙壁有一个严格的前提：**当前格子下方必须全是空地**。这意味着，对于某一列 $j$，要想破坏第 $i$ 行的墙 $(i, j)$，必须先让 $(i+1, j), (i+2, j), \dots, (N, j)$ 全部变成空地。这产生了一个类似“多米诺骨牌”的效应：一列墙只能从下往上依次破坏，且前提是该列最底部的格子 $(N, j)$ 必须原本就是空地。

我们定义 $flag[i][j]$ 表示 $(i, j)$ 及其下方到第 $N$ 行的所有格子是否都已经变为空地，并定义 $vis[i][j]$ 表示能否中途不停止地走到这个格子。接下来考虑如何在从源点进行 BFS 的途中，同时维护这两个信息。

首先是关于两个数组的初始化，显然最开始只有 $vis[N][C] = 1$，对于 $flag$ 数组来说，如果一列的最底部 $(N, j)$ 是墙，那么这一列任何一个墙都不可能被破坏。反之，如果底部是空地，则从底部向上连续的空地都可以初始化成 $flag[i][j] = 1$。

:::warning
如果你**只初始化了最后一行**的 $flag$，那么有可能无法处理这样的用例：

```
1
4 1
....
.###
....
....
```

正确的输出是 `1111`，但如果 $flag$ 初始化有问题的话，可能输出 `1110`。
:::

当我们尝试从 $(x, y)$ 走到 $(nx, ny)$（其中 $nx = x-1$）时，会面临如下几种情况：

1. 如果 $(nx, ny)$ 是**空地**：
   - 只要能走到 $(x, y)$，就能走到 $(nx, ny)$。
   - 此时更新 $flag[nx][ny] = flag[nx+1][ny]$。这意味着如果下方已经打通，当前位置也打通了。
2. 如果 $(nx, ny)$ 是**墙**：
   - 必须满足 $flag[nx+1][ny] = 1$（下方已全空），才能破坏它并进入。
   - 进入后，该位置变为空地，故 $flag[nx][ny] = 1$。

由于只能往上走，以及 BFS 二段性的特点，保证了遍历完了第 $i + 1$ 层的所有可达点后，才会遍历第 $i$ 层的点，这时 $i + 1$ 层的 $vis$ 和 $flag$ 数组已经全部算好了，无需担心需要使用时发现还没来及算。

由于每个格子最多入队一次，每次转移 $O(1)$，所以单组数据复杂度 $O(N^2)$。在 $T$ 组测试用例下，题目保证 $\sum N^2 \le 9 \times 10^6$，足以通过。

## 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;

void solve() {
    int n, c;
    cin >> n >> c;
    vector<string> grid(n + 1);
    for (int i = 1; i <= n; i++) {
        cin >> grid[i];
        grid[i] = " " + grid[i];
    }

    vector<vector<int>> flag(n + 1, vector<int>(n + 1, 0));
    vector<vector<int>> vis(n + 1, vector<int>(n + 1, 0));
    vis[n][c] = 1;

    for (int j = 1; j <= n; j++) {
        for (int i = n; i > 0; i--) {
            if (grid[i][j] == '.') {
                flag[i][j] = 1;
            } else {
                break;
            }
        }
    }

    queue<PII> q;
    q.push({n, c});

    int dy[4] = {-1, 0, 1};

    auto ok = [&] (int x, int y) -> bool {
        return x > 0 && x <= n && y > 0 && y <= n && !vis[x][y];
    };

    while (!q.empty()) {
        auto front = q.front();
        q.pop();

        int x = front.first, y = front.second;

        for (int i = 0; i < 3; i++) {
            int nx = x - 1, ny = y + dy[i];
            if (ok(nx, ny)) {
                if (grid[nx][ny] == '.') {
                    vis[nx][ny] = 1;
                    flag[nx][ny] |= flag[nx + 1][ny];
                    q.push({nx, ny});
                } else {
                    if (flag[nx + 1][ny]) {
                        flag[nx][ny] = 1;
                        vis[nx][ny] = 1;
                        q.push({nx, ny});
                    }
                }
            }
        }
    }

    for (int i = 1; i <= n; i++) {
        cout << vis[1][i];
    }
    cout << "\n";
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);
    
    int T = 1;
    cin >> T;
    while (T--) {
        solve();
    }
    
    return 0;
}
```

---

### 题解 20：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：kaikai_qwq（UID 1106246）
- 发布时间：2026-02-01 08:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qmyejga1

### 思路

容易发现，操作有后效性，不能 DP，考虑 BFS。

显然，普通 BFS 会超时。

于是，我们维护一个 $sum$，$sum_{i, j}$ 表示第 $j$ 列 $i\sim n$ 行有多少个 `#`。

再维护一个 $cnt$，$cnt_j$ 表示第 $j$ 列已经去掉了多少个 `#`。

那么，判断一个 `#` 下面是不是全是 `.`，只需要判断 $sum_{i, j} - cnt_j$ 是否 $=1$，将一个 `#` 变成 `.`，只需要 $cnt_j$ 增加 $1$。

其余就是普通 BFS。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int MAXN = 3e3 + 10;
int T, n, c;
char a[MAXN][MAXN];
int sum[MAXN][MAXN];
int dx[] = {-1, -1, -1};
int dy[] = {-1, 0, 1};
struct node {
	int x, y;
};
int vis[MAXN][MAXN];
int qwq[MAXN];//即为 cnt 数组
void bfs() {
	queue <node> q;
	q.push({n, c});
	vis[n][c] = 1;
	while (!q.empty()) {
		node f = q.front();
		q.pop();
		int x = f.x, y = f.y;
		for (int i = 0; i < 3; i++) {
			int nx = x + dx[i];
			int ny = y + dy[i];
			if (nx >= 1 && nx <= n && ny >= 1 && ny <= n) {
				if (a[nx][ny] == '.') {
					if (!vis[nx][ny]) {
						q.push({nx, ny});
						vis[nx][ny] = 1;
					}
				} else {
					if (sum[nx][ny] - qwq[ny] == 1) {
						qwq[ny]++;
						if (!vis[nx][ny]) {
							q.push({nx, ny});
							vis[nx][ny] = 1;
						}
					}
				}
			}
		}
	}
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> T;
	while (T--) {
		for (int i = 1; i <= n; i++)
			for (int j = 1; j <= n; j++)
				vis[i][j] = 0, sum[i][j] = 0, qwq[i] = 0;//多测不清空，亲人两行泪
		cin >> n >> c;
		for (int i = 1; i <= n; i++)
			for (int j = 1; j <= n; j++)
				cin >> a[i][j];
		for (int i = n; i >= 1; i--)
			for (int j = 1; j <= n; j++)
				sum[i][j] = sum[i + 1][j] + (a[i][j] == '#');
		bfs();
		for (int i = 1; i <= n; i++) cout << vis[1][i];
		cout << '\n';
	} 
	return 0;
}
```

---

### 题解 21：AT_abc443_e题解

- 作者：tuxiaolai（UID 1771965）
- 发布时间：2026-01-31 22:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9hub1ftm

看到很多人都是用 DP 做的，这里发一发比较无脑的 BFS 题解。

[远程传送门](https://atcoder.jp/contests/abc443/tasks/abc443_e)
# 题意分析
与最普通的 BFS 模板题一样，就是一个格子图，中间有一些障碍。从最后一行的某个位置开始走，竖直方向向上走一格的同时水平方向上向左、右走一格或不动。唯一不同的是：对于每个障碍物，当下方所有障碍物都被破坏时，这个障碍物也可以被破坏。
# 思路分析
对于普通的 BFS 模板题，我们会考虑记录每个点能否到达。沿用这种思路，我们这要考虑障碍物处什么时候可以到达。  
显然，当我们到达某个位置，且它下方没有任何障碍物，我们就可以横冲直撞地破坏整列的障碍物。  
那就很好办了，记录每列中行数最大的障碍物，当到达这个障碍物或它下方时，就可以将上方的所有格子设为可到达。
```cpp
if (w.x >= m[w.y]) {  
        for (int i = m[w.y]; i >= 0; i--) {  
            ll nx = i;  
            ll ny = w.y;  
            if (vis[nx][ny] || nx < 1) {  
                continue;  
            }  
            q.push(Node(nx, ny));  
            vis[nx][ny] = true;  
        }  
    }  
}
```
其他部分就和普通的 BFS 一样了。
# AC CODE
```cpp
// ^_~ Accepted  
// All-Kill Automaton   RP++  
// [AC] WA CE RE TLE MLE...  
  
#include <bits/stdc++.h>  
using namespace std;  
using ll = long long;  
const ll N = 3e3 + 10;  
  
ll T;  
ll n, c;  
ll a[N][N], m[N];  
bool vis[N][N];  
  
struct Node {  
    ll x, y;  
  
    Node(ll x, ll y) {  
        this->x = x;  
        this->y = y;  
    }  
};  
  
ll way[3] = {-1, 0, 1};  
  
void bfs() {  
    queue<Node> q;  
    q.push(Node(n, c));  
    vis[n][c] = true;  
    while (!q.empty()) {  
        Node w = q.front();  
        q.pop();  
        for (int i = 0; i < 3; i++) {  
            ll nx = w.x - 1;  
            ll ny = w.y + way[i];  
            if (nx == 0 || ny < 1 || n < ny || vis[nx][ny]) {  
                continue;  
            }  
            if (a[nx][ny] && nx < m[ny]) {  
                continue;  
            }  
            q.push(Node(nx, ny));  
            vis[nx][ny] = true;  
        }  
        if (w.x >= m[w.y]) {  
            for (int i = m[w.y]; i >= 0; i--) {  
                ll nx = i;  
                ll ny = w.y;  
                if (vis[nx][ny] || nx < 1) {  
                    continue;  
                }  
                q.push(Node(nx, ny));  
                vis[nx][ny] = true;  
            }  
        }  
    }  
}  
  
int main() {  
    ios_base::sync_with_stdio(false);  
    cin.tie(nullptr);  
    cout.tie(nullptr);  
    cin >> T;  
    while (T--) {  
        cin >> n >> c;  
        for (ll i = 1; i <= n; i++) {  
            m[i] = 0;  
        }  
        for (ll i = 1; i <= n; i++) {  
            string s;  
            cin >> s;  
            for (ll j = 1; j <= n; j++) {  
                if (s[j - 1] == '.') {  
                    a[i][j] = 0;  
                } else {  
                    a[i][j] = 1;  
                    m[j] = max(m[j], i);  
                }  
                vis[i][j] = false;  
            }  
        }  
        bfs();  
        for (ll i = 1; i <= n; i++) {  
            cout << vis[1][i];  
        }  
        cout << endl;  
    }  
    return 0;  
}
```
# 警示后人
1. 是从下往上走，行数应当减 1。
2. 读入时空地要重新设为 0，因为有多组数据。

---

### 题解 22：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：xieqx0709（UID 1036190）
- 发布时间：2026-02-01 08:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7sohuruz

~~看题看成可以横着走了，浪费四十分钟，可以退役了 qwq。~~

~~绝对是题目的问题！~~
### 题意
给你一张 $n\times n$ 的地图，你在 $(n,c)$，也就是最下面的第 $c$ 个点。地图上有障碍 ```#``` 和路 ```.```，你可以走路上。如果点 $(x,y)$ 是障碍，并且第 $y$ 列 $x$ 下面全是路，那么你可以拆掉这个障碍并走上去。每次你可以向你的左前方、正前方、右前方走。问你可以走到第一行的哪些点。
### 思路
模拟即可。

用 $f_i$ 表示目前这行第 $i$ 行下面是否全为路，$l_i$ 目前这行第 $i$ 个点是否可以由上一行走到，$g_i$ 表示目前这行第 $i$ 个点可不可以真正走上去。

然后从第 $n$ 行遍历至第 $1$ 行，每次更新 $f,l,g$。

$f_i$ 实际上就是判断点 $i$ 不为 ```#``` 或可以真正走到，即 ```f[x][i]&=f[x][i]&&(a[x][i]!='#'||g[i])```，$l_i$ 由上一个 $g_i$ 得到，$g_i$ 可以遍历这行得到。

时间复杂度 $O(n^2)$，具体实现见代码。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
#define ull unsigned long long
#define endl "\n"
#define pb push_back
#define gc getchar
#define is isdigit
#define dou(___) cout<<fixed<<setprecision(___)
#define use_rng mt19937 rng(time(0))
using namespace std;
inline int rd(){int f=1,p=0;char c=gc();while(!is(c)&&c!=45)c=gc();
if(c==45)f=-1,c=gc();while(is(c))p=(p<<3)+(p<<1)+(c^48),c=gc();return f*p;}
const int inf=LLONG_MAX-1;

int q,n,c;
bool f[3005],l[3005],ff[3005];//这里按个人习惯用ff不用g
string a[3005];

signed main(){
    ios_base::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    cin>>q;
    while(q--)
    {
        cin>>n>>c;
        for(int i=1;i<=n;i++)
            cin>>a[i],a[i]=' '+a[i],f[i]=l[i]=0;//注意多测清空
        l[0]=f[0]=l[n+1]=f[n+1]=0,l[c]=1;第n行只有c可以被走到，n-1行只有c-1,c,c+1可以
        if(c>1)l[c-1]=1;if(c<n)l[c+1]=1;
        for(int i=1;i<=n;i++)
            f[i]=(a[n][i]!='#');//为#直接不行了，因为走不到
        for(int i=n-1;i;i--)//第n行已经处理完了，所以从n-1行向上
        {
            for(int j=1;j<=n;j++)
                ff[j]=0;//清空清空awa
            for(int j=1;j<=n;j++)
                if(l[j]&&(f[j]||a[i][j]!='#'))ff[j]=1;//如果可以被走到且(你可以破障碍或没有障碍)，你就能走到这
            for(int j=1;j<=n;j++)
                l[j]=(j>1?ff[j-1]:0)|ff[j]|(j<n?ff[j+1]:0),f[j]=f[j]&&(ff[j]||a[i][j]!='#');//若l[j]能走到，那么下一行的j-1,j,j+1都可以被走到   还有更新f
        }
        for(int i=1;i<=n;i++)
            cout<<ff[i];//ff[i]就是最终答案啦
        cout<<endl;
    }
    return 0;
}
```

---

### 题解 23：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：___AaAa_bBcCd___（UID 1219417）
- 发布时间：2026-02-01 08:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0ltbrill

### 问题转化

定义 $low_y$ 为最小的 $x$ 使 $a_{x,y}=\texttt \#$，高桥君从 $(n,c)$ 出发，在 $(r,c)$ 时可以选择 $(r-1,c-1),(r-1,c),(r-1,c+1)$ 的一个为目标，若目标 $(x,y)$ 满足 $a_{x,y}=\texttt \#$，需要 $low_y = x$，此时可以将 $a_{x,y}$ 变为 $\texttt .$，然后更新 $low_y$ 并继续。

给定 $c$。对于每个 $1 \leqslant i \leqslant n$，分别判断高桥君能否从 $(n,c)$ 到达 $(1,i)$。

### 题目分析

首先，若某一列 $y$ 存在某个时刻满足来到了 $(x,y)$ 且 $low_y \leqslant x$，则该列任意位置一定可达。

高桥君有两种行动方式（拆墙、走迷宫），故考虑记忆化搜索。由于应该先拆墙再走迷宫，或者说应该先走 $x$ 大的位置，把能拆的墙尽量拆了再看 $x$ 小的位置能否到达，所以应该使用 BFS。

### 代码实现

```cpp
int T,n,c,low[N];
bool a[N][N],vis[N][N],ans[N];
struct node{
	int x,y;
};
int main(){
    cin>>T;
    while(T--){
    	cin>>n>>c;
    	for(int i=1;i<=n;i++){
    		low[i]=ans[i]=0;
    		for(int j=1;j<=n;j++)vis[i][j]=0;
		}
    	for(int i=1;i<=n;i++){
    		string s;
    		cin>>s;
    		for(int j=1;j<=n;j++){
    			a[i][j]=(s[j-1]=='#');
    			if(a[i][j])low[j]=i;
			}
		}
		queue<node>q;
		q.push({n,c});
		while(!q.empty()){
			int x=q.front().x,y=q.front().y;
			q.pop();
			if(vis[x][y])continue;
			if(a[x][y]){
				if(low[y]>x)continue;
				if(low[y]==x){
					low[y]--;
					while(low[y]&&(!a[low[y]][y]))low[y]--;
				}
			}
			vis[x][y]=1;
			if(x==1){
				ans[y]=1;
				continue;
			}
			q.push({x-1,y});
			if(y>1)q.push({x-1,y-1});
			if(y<n)q.push({x-1,y+1});
		}
		for(int i=1;i<=n;i++)cout<<ans[i];
		cout<<'\n';
	}
    return 0;
}
```

---

### 题解 24：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：Dtw_（UID 938933）
- 发布时间：2026-02-01 11:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/882m17jo

这题无敌了，感觉有点刻意了。

考虑从下往上走的过程中，假如第 $j$ 列最下面的**墙** $(i,j)$ 能够到达，那么我们就可以从这个点一直向 $(i-1,j)$ 走，这一整列都能够走到。

于是我们只需要对每一列维护出最下面的墙的位置，然后从 $(N,C)$ 开始 BFS，过程中如果走到某一列最下面的墙，就给这一列打上标记。否则如果这面墙所在的这一列没有被打标记，它就不可达，开个数组记一下即可。

最后输出 $f_{1,i}$ 就是答案。

```cpp
#include <bits/stdc++.h>

using namespace std;

#define pii pair<int, int>
#define fi first
#define se second

const int N = 3010;
bool f[N][N], ok[N];
int n, c, dw[N];
char ch[N][N];

void solve()
{
    cin >> n >> c;
    for (int i = 1; i <= n; i++) for (int j = 1; j <= n; j++) {
        cin >> ch[i][j];
        if(ch[i][j] == '#') dw[j] = i;
    }

    queue<pii> q; q.push({n, c});
    while (!q.empty()) {
        int x = q.front().fi, y = q.front().se;
        q.pop();
        if (x < 1 || x > n || y < 1 || y > n) continue;
        if (f[x][y]) continue;
        if (!ok[y] && ch[x][y] == '#' && dw[y] != x) continue;

        f[x][y] = 1; if (dw[y] == x) ok[y] = 1;
        q.push({x - 1, y});
        q.push({x - 1, y - 1});
        q.push({x - 1, y + 1});
    }

    for (int i = 1; i <= n; i++) cout << (f[1][i] ? 1 : 0);
    cout << '\n';
}

void init()
{
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= n; j++) f[i][j] = 0;
        dw[i] = ok[i] = 0;
    }
}

int main()
{
    cin.tie(0)->ios::sync_with_stdio(false);
    int t; cin >> t;
    while (t--) solve(), init();
    return 0;
}
```

---

### 题解 25：题解：AT_abc443_e [ABC443E] Climbing Silver

- 作者：qinglin_zcr（UID 1022924）
- 发布时间：2026-02-01 10:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cgt4i23l

一个显然的思路是直接 bfs 求出所有可达点，考虑摧毁操作，如果从一个空地到一个墙可行，则要求这个墙下方没有任何墙。

利用 bfs 的性质，一层一层向上推，如果遇到可以摧毁的墙，进行标记，当一层推完时，所有可以被摧毁的墙都被摧毁了。

如何判断一个点下面有没有墙？可以用一个数组记录每一列的阻挡状态，当一层推完时，如果这一层还有墙，就把对应列的阻挡状态设 $1$。

复杂度 $O(n^2)$。

---


Code：

```cpp
#include <bits/stdc++.h>
using namespace std;
#ifdef __unix__
#define gc getchar_unlocked
#define pc putchar_unlocked
#else
#define gc _getchar_nolock
#define pc _putchar_nolock
#endif
#define db double
#define int long long
#define ULL unsigned long long
#define rep(i,b,e) for(int i=(b);i<=(e);i++)
inline int in(){
    int x=0;bool f=0;char c=gc();
    while(!isdigit(c))f|=c=='-',c=gc();
    while(isdigit(c))x=x*10+c-'0',c=gc();
    return f?-x:x;
}
inline void out(int x){
    if(x<0)pc('-'),x=-x;
    if(x<10)pc(x+'0');
    else out(x/10),pc(x%10+'0');
}
const int INF=1e18;
const int N=3e3+5;
bitset<N>mp[N];
bitset<N>vis[N];
bitset<N>blk;
int n;
signed main(){
    int T=in();
    while(T--){
        n=in();int c=in();
        rep(i,1,n){
            string s;cin>>s;blk[i]=0;
            rep(j,1,n)mp[i][j]=(s[j-1]=='#'),vis[i][j]=0;
        }
        queue<pair<int,int>>w;
        w.push({n,c});int np=n;
        while(!w.empty()){
            int x=w.front().first,y=w.front().second;
            w.pop();if(vis[x][y])continue;
            while(np>x){
                rep(i,1,n)if(mp[np][i])blk[i]=1;np--;
            }
            if(mp[x][y]){
                if(blk[y])continue;
                mp[x][y]=0;
            }
            vis[x][y]=1;
            if(x==1)continue;
            if(y-1>=1)w.push({x-1,y-1});
            w.push({x-1,y});
            if(y+1<=n)w.push({x-1,y+1});
        }
        rep(i,1,n)pc(vis[1][i]?'1':'0');
        pc('\n');
    }
    return 0;
}
```

---

