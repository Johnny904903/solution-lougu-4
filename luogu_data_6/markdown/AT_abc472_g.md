# AT_abc472_g [ABC472G] Cascading Grid

- 难度：省选/NOI−（difficulty=6）
- 标签：网络流, 图论建模, 最小割, 状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc472_g

## 题目描述

有一个 $H$ 行 $W$ 列的网格。每个格子上写有一个字符，可能是 `+`、`-` 或 `#`。记 $(i, j)$ 表示从上到下第 $i$ 行、从左到右第 $j$ 列的格子。整个网格由 $H$ 个长度为 $W$ 的字符串 $S_1, S_2, \dots, S_H$ 给出：$S_i$ 的第 $j$ 个字符为格子 $(i, j)$ 上的字符。

你可以进行如下操作任意次（包括零次）：

- 选择一个不是 `#` 的格子。将从被选格子出发，只能向左、右、下走且不能经过 `#` 格子的所有格子（包括被选格子本身）全部变成 `#`。

请你求出经过若干次（可为零次）操作后，网格中“`+` 格子的数量减去 `-` 格子的数量”的最大可能值。

## 输入格式

输入通过标准输入给出，格式如下：

> $H$ $W$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_H$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 3
+-+
--+
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
3 3
+--
-#-
#+#
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
5 7
++#--++
-+---+#
##++-++
--#-++-
+---#++
```

### 样例输出 #3

```text
5
```

## 提示

### 样例解释 1

如果选择 $(2,1)$，第 $2$ 行所有的格子都变成了 `#`（注意不能向上移动）。剩下的第 $1$ 行有两个 `+` 和一个 `-`，所以目标值是 $2-1=1$，这是最大的可能值。

### 样例解释 2

如果选择 $(1,1)$，除了 $(3,2)$ 之外，其他格子都会变成 `#`。请注意，选择的格子本身也会被变成 `#`，并且不能经过 `#` 格子。

### 数据范围

- $1\le H,W\le30$ 
- $S_i$ 是长度为 $W$ 的字符串，仅由 `+`、`-`、`#` 组成。
- $H$ 和 $W$ 都是整数。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_abc472_g [ABC472G] Cascading Grid

- 作者：ridewindHE（UID 1401911）
- 发布时间：2026-08-25 08:52
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/2896f6ge

## 题意

给定一个 $n\times m$ 的网格，每个格子为 `+`、`-` 或 `#`。
你可以进行若干次操作：选择一个非 `#` 格子，将它以及所有只通过向左、向右、向下移动能到达的非 `#` 格子全部变成 `#`。
求操作后网格中 `+` 的数量减去 `-` 的数量的最大值。

## 思路

一次操作相当于删除一个闭包：如果删除了格子 $x$，则所有 $x$ 能到达的格子也必须被删除。 

所以，任意一个满足：若 $x$ 在集合中，则 $x$ 能到达的所有格子也在集合中的集合。可以通过若干次操作实现。

那么选择一个这样的闭包，使得被删格子的总收益最大。

设原始总分 $w$ 为 `+` 的数量减 `-` 的数量，则最终答案为 $w$ 加上最大闭包收益。

问题就转化为选一个点集，如果选了 $x$，则所有 $x$ 的出边指向的点也必须选，求最大点权和。

我们考虑建图：
- 每个非 `#` 格子为一个点，如果为 `+` 权值为 $1$，如果为 `-` 权值为 $-1$。
- 若格子 $x$ 只能向左、右、下走可以到达 $y$，则连有向边 $x \to y$。

于是我们要求的就是这个有向图的最大权闭合子图。

由于最大权闭合子图的权值等于所有正权点权值之和减去最小割，所以我们计算出所有正权点权值之和 $cn$，用 Dinic 求出最小割 $ans$ 即可，最终答案就是 $w+cn-ans$。

## 代码

[AC Code](https://atcoder.jp/contests/abc472/submissions/78629824)

---

### 题解 2：我说 F > G 有没有懂的。

- 作者：OneLastNOIP（UID 808180）
- 发布时间：2026-08-23 14:55
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/se7hgtnm

## 题意

有一个 $H$ 行 $W$ 列的网格。每个格子上写有 `+`、`-`、`#` 三种字符之一。记从上往下第 $i$ 行、从左往右第 $j$ 列的格子为 $(i,j)$。网格信息由 $H$ 个长度为 $W$ 的字符串 $S_1, S_2, \dots, S_H$ 给出，其中 $S_i$ 的第 $j$ 个字符表示格子 $(i,j)$ 上的字符。

你可以进行**零次或多次**以下操作：

- 选择一个**不是 `#`** 的格子。然后，将“从该格子出发，仅通过向左、向右、向下三个方向移动到相邻格子，且**不经过任何 `#` 格子**所能到达的所有格子”全部变为 `#`。注意，选中的格子本身也算作可到达的格子。

操作结束后，请计算网格中 `+` 的数量减去 `-` 的数量，求这个值可能达到的最大值。

## 做法

这个题意看上去像状压，但是 $W\le 30$，但是可以发现一段连续的 `+` 和 `-` 是否被覆盖为 `#` 的情况是相同的，而且由于连续段之间必然有 `#` 隔开，所以连续段必然最多只有 $15$ 个。

现在可以状压，考虑设 $dp_{i,S}$ 表示第 $i$ 行，被填充段的集合为 $S$ 的最大值，转移是显然的：

$$
dp_{i,S} = \max_{f(T)\subseteq S}dp_{i-1,T} +\sum_{j\notin S}\sum_{k=l_j}^{r_j}a_{ik}
$$

其中 $a_{ik}$ 为原矩阵中该位置的值（`+` 为 $1$，`-` 为 $-1$），$f(T)$ 表示最大的集合满足 $\forall j \in f(T)$，$[l_j, r_j]$ 与 $T$ 中至少一条线段有交，相当于把 $T$ 转化为第 $i$ 行的集合。

然后直接做就完了。

```cpp
# include <bits/extc++.h>
# define rep(i, a, b) for(int i = (a);i <= (b);i ++)
# define lop(i, a, b) for(int i = (a);i <  (b);i ++)
# define dwn(i, a, b) for(int i = (a);i >= (b);i --)
# define int64 long long
# define ___main signed main()
# define f64 double
# define f32 float
# define f128 long double
# define int128 __int128
# define i128 ((__int128)1)
# define int32 signed
# define un unsigned
# define int16 short
# define int8 char
# define ret return
# define inl inline
# define reg register
# define fn void
# define elif else if
# define pb push_back
# define pp pop_back
# define CASES() int T;cin >> T;while(T--)
# define FaILurEg(s) freopen(s".in","r",stdin);freopen(s".out","w",stdout)
#if defined(_MSC_VER)
#  define FORCE_INLINE __forceinline
#else
#  define FORCE_INLINE __attribute__((always_inline)) inline
#endif
namespace packin {
using std::cout;
using std::cin;
template<typename T>FORCE_INLINE fn read(T &x) {cin >> x;}
template<typename T>FORCE_INLINE fn read(T *a, int siz) {rep(i, 1, siz) cin >> a[i];}
template<typename T, typename... Args>FORCE_INLINE void read(T &x, Args&... args) {read(x);read(args...);}
inline void print_impl(const char* s) {while (*s) {cout << *s++;}}
template<typename T, typename... Args>inline void print_impl(const char* s, const T& x, const Args&... args) {while (*s) {if (s[0] == '{' && s[1] == '}') {cout << x;print_impl(s + 2, args...);return;}cout << *s++;}}
template<typename... Args>inline void print(const char* s, const Args&... args) {print_impl(s, args...);}
inline void error_impl(const char*s){while(*s)std::cerr<<*s++;}template<class T,class...A>inline void error_impl(const char*s,const T&x,const A&...a){while(*s){if(s[0]=='{'&&s[1]=='}'){std::cerr<<x;error_impl(s+2,a...);return;}std::cerr<<*s++;}}template<class...A>inline void error(const char*s,const A&...a){error_impl(s,a...);}
void IOS() {std::ios::sync_with_stdio(0);std::cin.tie(0);}}
template<typename T>FORCE_INLINE T min(T a, T b) {ret (a < b)?a:b;}
template<typename T>FORCE_INLINE T max(T a, T b) {ret (a > b)?a:b;}
using packin::read;
using packin::print;
using packin::error;
using std::pair;
using std::vector;using packin::IOS;
#define DEFp(a, A, b, B) typedef pair<a, b> p##A##B;
#define DEFM(a, A, b, B) typedef std::map<a, b> $m##A##B;
#define DEFMu(a, A, b, B) typedef std::unordered_map<a, b> $um##A##B;
#define DEFG(a, A, b, B) typedef __gnu_pbds::gp_hash_table<a, b> $g##A##B;
#define FOR_EACH_LEFT(m)  \
    m(int, i)             \
    m(long long, l)      \
    m(double, d)          \
    m(long double, ld)         
#define FOR_EACH_RIGHT(m, T1, S1) \
    m(T1, S1, int, i)             \
    m(T1, S1, long long, l)      \
    m(T1, S1, double, d)          \
    m(T1, S1, long double, ld)  

// 笛卡尔积展开
#define EXPAND_LEFT(T1, S1) FOR_EACH_RIGHT(DEFp, T1, S1)

// 一句触发
FOR_EACH_LEFT(EXPAND_LEFT)
#undef EXPAND_LEFT

#define EXPAND_LEFT(T1, S1) FOR_EACH_RIGHT(DEFM, T1, S1)
FOR_EACH_LEFT(EXPAND_LEFT)
#undef EXPAND_LEFT

#define EXPAND_LEFT(T1, S1) FOR_EACH_RIGHT(DEFMu, T1, S1)
FOR_EACH_LEFT(EXPAND_LEFT)
#undef EXPAND_LEFT

#define EXPAND_LEFT(T1, S1) FOR_EACH_RIGHT(DEFG, T1, S1)
FOR_EACH_LEFT(EXPAND_LEFT)
#undef EXPAND_LEFT

#define DEFX(TYPE, TY, X, x) typedef TYPE<X> TY##x;

#define MAKELIST(m, TYPE, TY) m(TYPE, TY, int, i)m(TYPE, TY, long long, l)m(TYPE, TY, double, d)m(TYPE, TY, long double, ld)  

MAKELIST(DEFX, vector, $v);MAKELIST(DEFX, std::basic_string, $bs);MAKELIST(DEFX, std::set, $S);
//w: word d Dword q qword
typedef short $w;typedef int $d;typedef int64 $q;typedef int128 $o;
typedef un short u$w;typedef un int u$d;typedef un int64 u$q;typedef un int128 u$o;
typedef float $fd;typedef double $fq;typedef long double $fqu;/*Quint* */typedef __float128 $fo;
#if __cplusplus>=202300
typedef _Float16 $fw;typedef __bf16 $fbw;
#endif
typedef std::string _Str;
int h, w;
_Str mat[35];
$d dp[35][65536], tmp[65536];

vector<pii>v[35];

___main {
   read(h, w);
   rep(i, 1, h)
      read(mat[i]), mat[i] = " " + mat[i];
   rep(i, 1, h) {
      // cut '+''-' with '#'
      rep(j, 1, w) if(mat[i][j] != '#') {
         $d r = j;
         while(r < w && mat[i][r + 1] != '#') r++;
         v[i].pb({j, r});
         j = r;
      }
   }
   memset(dp, -0x3f, sizeof dp);
   v[0].pb({1, w});
   dp[0][0] = 0;
   rep(i, 0, h - 1) {
      memset(tmp, -0x3f, sizeof tmp);
      rep(j, 0, (1 << (v[i].size())) - 1) {
         // convert line j to line j + 1
         $d mask = 0;
         
         $d t = j;
         while(t) {
            $d x = std::__lg(t & -t);
            rep(k, v[i][x].first, v[i][x].second)
               mask |= (1 << (k - 1));
            t -= (t & -t);
         }

         $d J = 0;
         rep(k, 0, ($d)v[i + 1].size() - 1) {
            $d f = 0;
            rep(l, v[i + 1][k].first, v[i + 1][k].second)
               f |= ((mask >> (l - 1)) & 1);
            J |= (f << k);
         }
         tmp[J] = max(tmp[J], dp[i][j]);
      }
      rep(j, 0, (1 << v[i + 1].size()) - 1) {
         rep(k, 0, ($d)v[i + 1].size() - 1)
            if((j & (1 << k)))
               tmp[j] = max(tmp[j], tmp[j ^ (1 << k)]);
         dp[i + 1][j] = tmp[j];
         rep(k, 0, ($d)v[i + 1].size() - 1)
            if(!(j & (1 << k)))
               rep(l, v[i + 1][k].first, v[i + 1][k].second)
                  dp[i + 1][j] += (mat[i + 1][l] == '+' ? 1 : -1);
      }
   }
   //print("{}\n", dp[1][0]);
   $d Ans = -0x3f3f3f3f;
   rep(j, 0, (1 << v[h].size()) - 1)
      Ans = max(Ans, dp[h][j]);
   print("{}\n", Ans);
   ret 0;}
```

---

### 题解 3：题解：AT_abc472_g [ABC472G] Cascading Grid

- 作者：终焉折枝（UID 837396）
- 发布时间：2026-08-27 00:03
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/5ao0l2au

### **G - Cascading Grid**

给出一个 $H \times W$ 的网格，每一个格子上有三种符号的一种 `#`,`+`,`-`，你需要计算最大的 $\sum(+) - \sum(-)$，但是你可以进行若干次操作，每一次的操作可以从非 `#` 的格子中选择一个，把其向左，右，下能延伸到的格子全部变为 `#`，在延伸的时候，遇到 `#` 就会停下。问最终的最大的答案。

$1 \le H, W \le 30$。

---

选 $A$ 就必须选 $B$，而且数据范围这么小。

盲猜网络流。

对于这种选 $A$ 就必须选 $B$ 的问题，我们在最大权闭合子图已经讨论过这个问题了，所以这里直接套用模板，我们需要做的只剩建图。

对于建图来说，我这里可以提供三种做法。

1. 略微暴力

   我们既然知道是最大权闭合子图，那么对于一个点来说，直接连边，我们对于每一个点，直接 bfs，向三个方向去连边，再开个 bool，防止重复连边，这样我不知道能不能过，理论上 dinic 跑不满是可以过的。

2. 缩点连边

   我们对于横向的格子，实际上只要选了，就一定会向左右延伸，我们不如直接预处理，把横向的点缩一下，只处理纵向的连边，这样的复杂度是可以接受的。赛时的时候我写的这个做法，每一个点都是 1ms。

3. 正常做法

   因为对于横向和纵向，这个连边是可以延伸的，所以我们实际上只需要连其相邻的点即可，因为 $a \to b, b\to c$，实际上选择了 $a$ 的话，$c$ 就一定会被选。

时间复杂度 $\mathcal{O}(HN^2)$。

---

### 题解 4：严肃切 G 吧。

- 作者：__biu_biu_biu__（UID 1238483）
- 发布时间：2026-08-22 21:23
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/jto3ghoz

这什么板题。

考虑网络流建模，一个 `-` 相当于向汇点连 $1$ 流量，一个 `+` 相当于源点流到该点 $1$ 流量，然后直接套最大权闭合子图即可，跑最小割可得到最小删除的点。时间复杂度 $O(S^3),S=nm$，极跑不满。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
#define rep(x,y,z,w) for(int x = y;x <= z;x += w)
#define per(x,y,z,w) for(int x = y;x >= z;x -= w)
const int N = 1005;
int h, w, cnt, S, T;
ll ans;
int dis[N], gap[N];
ll a[N][N];
string s[35];
int id[35][35];
ll dfs(int x, ll mx) {
	if (x == T) return mx;
	ll sum = 0;
	int minn = T + 1;
	rep(i, 0, T, 1) {
		if (a[x][i] <= 0) continue;
		if (dis[x] == dis[i] + 1) {
			ll res = min(mx - sum, a[x][i]);
			res = dfs(i, res);
			a[x][i] -= res;
			a[i][x] += res;
			sum += res;
			if (dis[S] >= T + 1) return sum;
			if (sum == mx) break;
		}
		minn = min(minn, dis[i]);
	}
	if (sum == 0) {
		gap[dis[x]]--;
		if (gap[dis[x]] == 0) dis[S] = T + 1;
		dis[x] = minn + 1;
		gap[dis[x]]++;
	}
	return sum;
}
signed main() {
	cin >> h >> w;
	rep(i, 1, h, 1) {
		cin >> s[i];
		s[i] = " " + s[i];
	}
	cnt = 0;
	rep(i, 1, h, 1) {
		rep(j, 1, w, 1) {
			if (s[i][j] != '#') id[i][j] = ++cnt;
		}
	}
	S = 0, T = cnt + 1;
	gap[0] = T + 1;
	rep(i, 1, h, 1) {
		rep(j, 1, w, 1) {
			if (s[i][j] == '#') continue;
			int u = id[i][j];
			if (s[i][j] == '+') {
				a[S][u] += 1;
				ans += 1;
			} else {
				a[u][T] += 1;
			}
		}
	}
	rep(i, 1, h, 1) {
		rep(j, 1, w, 1) {
			if (s[i][j] == '#') continue;
			int u = id[i][j];
			if (j < w && s[i][j + 1] != '#') {
				int v = id[i][j + 1];
				a[u][v] = a[v][u] = 0x3f3f3f3f;
			}
			if (i > 1 && s[i - 1][j] != '#') {
				int v = id[i - 1][j];
				a[u][v] = 0x3f3f3f3f;
			}
		}
	}
	while (dis[S] < T + 1) {
		ans -= dfs(S, 0x3f3f3f3f);
	}
	cout << ans << '\n';
	return 0;
}
```
:::

---

### 题解 5：题解：AT_abc472_g [ABC472G] Cascading Grid

- 作者：Shellchen（UID 935896）
- 发布时间：2026-08-25 20:49
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/jn8va362

首先，横向连通的一段肯定是选择一个全部都会选上的，所以不妨缩为一点，权值为所有符号权值之和。

接下来可以注意到，两个连通块如果所在行相邻，并且上面的连通块存在一个点在下面的连通块的一个点的正上方，则选择了上面的连通块，必然要选择下面的连通块。

于是从下面的连通块向上面的连通块连边，问题变成：给定一个有向图，点有点权，需要选择其中若干个点，满足：对于每条边 $u\to v$，选择了 $v$ 就必须选择 $u$，并且最大化选择的点权之和。

这是一个最大权闭合子图问题，使用网络流（最小割）解决。

具体地，建立源点和汇点，对于每个正权点，从源点向其连边，容量为其权值；对于每个负权点，向汇点连边，容量为其权值的相反数。原图边保持不变，容量为正无穷。之后用所有正权点的和减去最小割即为答案。

图中点的个数与边的条数均为 $O(HW)$，所以复杂度为 $O((HW)^3)$，但是网络流跑不满所以不用卡常。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ui unsigned int
#define fi first
#define se second
#define pii pair<int,int>
#define lowbit(x) ((x)&(-(x)))
#define popc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#define double long double
#define sqrt(x) sqrtl(x)
#define cbrt(x) cbrtl(x)
#define pow(x,y) powl(x,y)
#define sin(x) sinl(x)
#define cos(x) cosl(x)
#define tan(x) tanl(x)
#define vct basic_string
const int N=1e5+10,mod=998244353;
struct edge
{
	int v,w,nxt;
}e[N];
int etot=1,head[N];
int n,m,s,t;
int dis[N],nw[N];
bool vis[N];
void add(int u,int v,int w)
{
	e[++etot]={v,w,head[u]};
	head[u]=etot;
	e[++etot]={u,0,head[v]};
	head[v]=etot;
}
bool bfs()
{
	memset(dis,0x3f,sizeof(dis));
	queue<int>q;
	q.push(s);
	dis[s]=0;
	nw[s]=head[s];
	while(q.size())
	{
		int u=q.front();q.pop();
		vis[u]=0;
		for(int i=head[u];i;i=e[i].nxt)
		{
			int v=e[i].v,w=e[i].w;
			if(w&&dis[v]>dis[u]+1)
			{
				nw[v]=head[v];
				dis[v]=dis[u]+1;
				if(!vis[v]) q.push(v),vis[v]=1;
			}
		}
	}
	return dis[t]<=1e17;
}
int dfs(int u,int sum)
{
	if(u==t) return sum;
	vis[u]=1;
	int ret=0;
	for(int i=nw[u];i&&sum;i=e[i].nxt)
	{
		nw[u]=i;
		int v=e[i].v,w=e[i].w;
		if(!vis[v]&&w&&dis[v]==dis[u]+1)
		{
			int k=dfs(v,min(sum,w));
			if(!k) dis[v]=1e18;
			e[i].w-=k;
			e[i^1].w+=k;
			ret+=k;
			sum-=k;
		}
	}
	vis[u]=0;
	return ret;
}
int id[50][50],utot;
int c[N];
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int h,w;
	cin>>h>>w;
	for(int i=1;i<=h;i++)
	{
		string s;
		cin>>s;
		s=' '+s;
		for(int j=1;j<=w;)
		{
			if(s[j]=='#')
			{
				j++;
				continue;
			}
			utot++;
			while(j<=w&&s[j]!='#')
			{
				id[i][j]=utot;
				if(s[j]=='+') c[utot]++;
				else c[utot]--;
				if(id[i-1][j]) add(utot,id[i-1][j],1e18);
				j++;
			}
			j++;
		}
	}
	s=utot+1,t=utot+2;
	int sum=0;
	for(int i=1;i<=utot;i++)
	{
		if(c[i]>0) sum+=c[i],add(s,i,c[i]);
		else if(c[i]<0) add(i,t,-c[i]);
	}
	int ans=0;
	while(bfs()) ans+=dfs(s,1e18);
	cout<<sum-ans;
	return 0;
}
```
:::

---

### 题解 6：题解：AT_abc472_g [ABC472G] Cascading Grid

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-08-25 15:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/phl080gd

两个做法。

## Solution 1. 状压

赛时做法，较为简单。

考虑对于同一行的不为 `#` 的连续区间，选了一个的话显然所有都会选上，不妨将其缩成一个权值为 $v_i$ 的点，容易发现每行最多 $\frac{m}{2}$ 个点，这启示我们进行状压。

设 $f_{i,S}$ 表示考虑完前 $i$ 行，第 $i$ 行删掉了 $S$ 这个集合的答案。

考虑若第 $i$ 行的一个区间 $[L,R]$ 被选了，则下面第 $i+1$ 行与其有交的点也必须删，转移 $f_{i+1,T}\leftarrow f_{i,S}-\sum_{j\in T}v_j$。

然后在此基础上可以选择每次额外多删一个点，转移 $f_{i,S \cup j}\leftarrow f_{i,S}-v_j$。

然后就做完了，复杂度精细实现可以做到 $\mathcal O(n^22^{\frac{n}{2}})$。

我写的是 $\mathcal O(n^32^{\frac{n}{2}})$。

::::success[Code]
```cpp
bool check(node x,node y){return (x.l<=y.r&&x.r>=y.l);}
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=n;++i){
		scanf("%s",s[i]+1);
		for(int j=1;j<=m;++j){
			if(s[i][j]!='#'){
				int k=j,g(0);
				while(k<=m&&s[i][k]!='#'){
					if(s[i][k]=='-')--g;
					else ++g;
					++k;
				}
				p[i][l[i]++]={j,k-1,g};
				j=k;
			}
		}
	}
	memset(f,-127/3,sizeof(f));
	f[0][0]=0;
	for(int i=1;i<=n;++i){
		for(int s=0;s<(1<<l[i-1]);++s){
			int t=0,sum=0;
			for(int j=0;j<l[i-1];++j)
				if((s>>j)&1)
					for(int k=0;k<l[i];++k)
						if(check(p[i-1][j],p[i][k]))t|=(1<<k);
			for(int j=0;j<l[i];++j)
				if(!((t>>j)&1))sum+=p[i][j].v;
			f[i][t]=max(f[i][t],f[i-1][s]+sum);
		}
		for(int s=1;s<(1<<l[i]);++s)
			for(int j=0;j<l[i];++j)
				if((s>>j)&1){
					f[i][s]=max(f[i][s],f[i][s^(1<<j)]-p[i][j].v);
				}
	}
	for(int s=0;s<(1<<l[n]);++s)ans=max(ans,f[n][s]);
	printf("%d",ans);
	return 0;
}
```

::::

## Solution 2. 最大权闭合子图

如题，这是一道最大权闭合子图板题，~~直接做就好了~~。

具体来说，对于每个点 $(i,j)$，与其左右下三个方向的点连一条有向边，并把每个 `+` 赋一个 $-1$ 的权值，每个 `-` 赋一个 $1$ 的权值，设原图权值和为 $-g$，删掉点的权值和为 $s$，那么答案就是 $g+\max{s}$。

则问题相当于选择若干个点，满足若选了点 $u$ 则其所有后继都要被选上，最大化选点的权值和，这就是最大权闭合子图。

会的可以直接毕业了，我来讲讲这个应该怎么做。

考虑网络流建图。

1. 对于每个权值为正的点，源点向其连一条容量为 $v_i$ 的边。
2. 对于每个权值为负的点，向汇点连一条容量为 $-v_i$ 的边。
3. 对于原图的边直接保留，容量为 $inf$。

那么问题的答案就是 $\displaystyle\sum\text{正权值}-\text{最小割}$。

为啥呢，你考虑一开始默认所有正点权的点都选上，那么如果割掉了一条源点的边，就相当于是不选了一个正点权的点，有 $-w$ 的贡献。如果割掉了一个汇点的边，就相当于是多选了一个负点权的点，也是一个 $-w$ 的贡献。

并且由于你不可能割原图的边，所以一个点被选了其所有后继都会被选，所以答案就是这个了。

过掉 $n\le 30$ 绰绰有余。

这个做法我并没有写，因为挺板的。

---

### 题解 7：找寻着意义

- 作者：FaILuReG_Bot（UID 486677）
- 发布时间：2026-08-22 22:56
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kmcmj9n9

这题魔了。

## Sol 1

发现每一行中连续段是可以左右移动到达，本质上是联通的，因此缩为一个点，`+` 权值为 $1$，`-` 权值为 $-1$。

现在第 $k + 1$ 行一个区间可以被第 $k$ 行一个区间到达，当且仅当这两个区间的列下标有交。这样的关系可以被表示为一个 DAG。

这时，如果我们在上方选择了 $u$ 这个点，下方所有可到达的点 $v$ 都必须选。

选点的过程可以转化为最小割问题：你在选正权点的过程中，会不可避免地选到一些负权点，最小化这个过程中的损失。

- 对于 $w_i < 0$ 的点 $i$，向汇点 $t$ 建一条容量为 $-w_i$ 的边；
- 对于 $w_i > 0$ 的点 $i$，由源点 $s$ 向点 $i$ 连一条容量为 $w_i$ 的边。
- 对于 DAG 上存在的边 $u \to v$，建一条 $v \to u$，容量为 $+ \infty$ 的边。

答案为 $\sum_{w_i > 0}{w_i} - \operatorname{Mincut(s, t)}$。

点数和边数都是 $O(HW)$ 级别的，可以使用 Dinic 算法，时间上完全可以接受。

::::info[Code]
```cpp
#include <bits/stdc++.h>
#define File(x) freopen(x".in", "r", stdin), freopen(x".out", "w", stdout)
#define rep(i, l, r) for (int i = (l), i##END = (r); i <= i##END; i ++)
#define dwn(i, r, l) for (int i = (r), i##END = (l); i >= i##END; i --)
using namespace std; typedef long long i64;

template<typename T1, typename T2>
inline void Max(T1 &x, const T2 &k){ x = (x > k ? x : k); }
template<typename T1, typename T2>
inline void Min(T1 &x, const T2 &k){ x = (x < k ? x : k); }

namespace Flow{
  const int N = 2005, M = 30005;
  const i64 INF = 1e18;
  int head[N], edge[M], ver[M], ne[M], tot = 1;
  void add(int x, int y, int z){
    ver[++ tot] = y, edge[tot] = z, ne[tot] = head[x], head[x] = tot;
    ver[++ tot] = x, edge[tot] = 0, ne[tot] = head[y], head[y] = tot;
  }
  int T, cur[N], dep[N];
  i64 Dfs(int x, i64 now){
    if (x == T) return now;
    i64 flow = 0;
    for (int i = cur[x]; i && now; i = ne[i]){
      cur[x] = i; int y = ver[i];
      i64 fl = min(1ll * edge[i], now);
      if (dep[y] == dep[x] + 1 && fl){
        i64 z = Dfs(y, fl);
        flow += z, now -= z;
        edge[i] -= z, edge[i ^ 1] += z;
      }
    }
    if (!flow) dep[x] = -1;
    return flow;
  }
  i64 maxflow(int s, int t){
    T = t; i64 flow = 0;
    while (1){
      queue<int> Q;
      memset(dep, -1, sizeof dep), memcpy(cur, head, sizeof head);
      Q.push(s), dep[s] = 0;
      while (!Q.empty()){
        int u = Q.front(); Q.pop();
        for (int i = head[u]; i; i = ne[i]){
          if (dep[ver[i]] == -1 && edge[i])
            dep[ver[i]] = dep[u] + 1, Q.push(ver[i]);
        }
      } if (dep[t] == -1) return flow;
      flow += Dfs(s, INF);
    }
  }
}

namespace Sol{
  const int N = 35;
  struct Seg{
    int l, r; i64 v; int id;
  };
  vector<Seg> a[N];
  char s[N][N]; int n, m;
  void main(){
    cin >> n >> m;
    rep(i, 1, n) rep(j, 1, m) cin >> s[i][j];
    i64 sum = 0; int cnt = 0;
    rep(i, 1, n){
      rep(j, 1, m){
        if (s[i][j] == '#')
          continue;
        int l = j;
        i64 w = 0;
        while (j <= m && s[i][j] != '#') {
          w += (s[i][j] == '+' ? 1 : -1);
          ++ j;
        }
        a[i].push_back({l, j - 1, w, ++ cnt});
        if (w > 0) sum += w;
      }
    }
    int S = ++ cnt, T = ++ cnt;
    rep(i, 1, n - 1){
      for (auto [l1, r1, v1, id1] : a[i])
        for (auto [l2, r2, v2, id2] : a[i + 1])
          if (max(l1, l2) <= min(r1, r2))
            Flow :: add(id2, id1, 1e9);
    }
    rep(i, 1, n){
      for (auto [l, r, v, id] : a[i]){
        if (v > 0) Flow :: add(S, id, v);
        else if (v < 0) Flow :: add(id, T, -v);
      }
    }
    i64 ans = sum - Flow :: maxflow(S, T);
    cout << ans;
  }
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  int id, T = 1;
  while (T --) Sol :: main();
  return 0;
}
```

::::

## Sol 2

同样去考虑这个 DAG 的转移。

这是我们注意到 $W \le 30$，这也就意味这样的连续段只有 $15$ 个，容易想到状态压缩。

具体地，我们考虑由上一行的状态转移至当前行，发现当前行的状态对应上一行的集合的所有子集 $\min$，直接维护转移即可。

时间复杂度为 $O(2^k k ^ 2)$，其中 $k = 15$。



::::info[Code]
```cpp
#include <bits/stdc++.h>
#define File(x) freopen(x".in", "r", stdin), freopen(x".out", "w", stdout)
#define rep(i, l, r) for (int i = (l), i##END = (r); i <= i##END; i ++)
#define dwn(i, r, l) for (int i = (r), i##END = (l); i >= i##END; i --)
using namespace std; typedef long long i64;

template<typename T1, typename T2>
inline void Max(T1 &x, const T2 &k){ x = (x > k ? x : k); }
template<typename T1, typename T2>
inline void Min(T1 &x, const T2 &k){ x = (x < k ? x : k); }

namespace Sol{
  const int N = 35, M = (1 << 16) + 7;
  int n, m, g[N];
  i64 o[M], dp[M], f[M], sub[M], sm[M];
  struct Seg{
    int l, r; i64 v;
  };
  vector<Seg> a[N];
  string s[N];
  void main(){
    cin >> n >> m;
    rep(i, 1, n) cin >> s[i];
    i64 sum = 0;
    rep(i, 1, n){
      rep(j, 1, m){
        if (s[i][j - 1] == '#')
          continue;
        int l = j;
        i64 w = 0;
        while (j <= m && s[i][j - 1] != '#') {
          w += (s[i][j - 1] == '+' ? 1 : -1);
          sum += (s[i][j - 1] == '+' ? 1 : -1);
          ++ j;
        }
        a[i].push_back({l, j - 1, w});
      }
    }
    int siz = a[1].size();
    rep(S, 1, (1 << siz) - 1){
      int ot = __builtin_ctz(S);
      dp[S] = dp[S ^ (1 << ot)] + a[1][ot].v;
    }
    rep(i, 2, n){
      int psiz = a[i - 1].size();
      siz = a[i].size();
      rep(j, 0, psiz - 1) g[j] = 0;
      rep(p, 0, psiz - 1)
        rep(j, 0, siz - 1)
          if (max(a[i - 1][p].l, a[i][j].l) <= min(a[i - 1][p].r, a[i][j].r))
            g[p] |= 1 << j;
      rep(j, 0, (1 << psiz) - 1) sub[j] = dp[j];
      rep(j, 0, (1 << psiz) - 1)
        rep(k, 0, psiz - 1)
          if (j >> k & 1)
            Min(sub[j], sub[j ^ (1 << k)]);
      rep(j, 0, (1 << siz) - 1) o[j] = 0;
      rep(j, 0, (1 << siz) - 1)
        rep(k, 0, psiz - 1)
          if ((g[k] & ~j) == 0)
            o[j] |= 1 << k;
      rep(j, 1, (1 << siz) - 1){
        int b = __builtin_ctz(j);
        sm[j] = sm[j ^ (1 << b)] + a[i][b].v;
      }
      rep(j, 0, (1 << siz) - 1)
        f[j] = sm[j] + sub[o[j]];
      rep(j, 0, (1 << siz) - 1)
        dp[j] = f[j];
    }
    i64 mn = 1e18;
    rep(i, 0, (1 << siz) - 1) Min(mn, dp[i]);
    cout << sum - mn;
  }
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  int id, T = 1;
  while (T --) Sol::main();
  return 0;
}
```
::::

---

### 题解 8：题解：AT_abc472_g [ABC472G] Cascading Grid

- 作者：Sunrise_up（UID 1368983）
- 发布时间：2026-08-26 15:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v6c8suds

求点赞 qwq！

最近正好刚学，但是怎么赛场上没写出来呢。

## 题意

有 $h$ 行 $w$ 列网格，每个格子是 `+` 或 `-` 或 `#`。

你可以执行任意次（包括 $0$ 次）如下操作：

- 选一个不是 `#` 的格子，把所有满足条件的格子全部变成 `#`：从该格子出发，不能经过 `#`，只能向左右下相邻移动，可以到达的所有格子。

求操作结束后，网格上 `+` 的数量减去 `-` 的数量的最大可能值。

有 $h,w\le 30$。

## 思路

我们可以把操作当作删点操作，如果一个不是 `#` 的格子被删了，那么满足条件的不是 `#` 的格子也需要被删。

这不就很最大权闭合子图吗？

于是题目变为 `+` 贡献 $1$，`-` 贡献 $-1$，`#` 直接舍弃。目标求最大权闭合子图。

所以考虑最小割。

那我们先给源点 $S$ 和汇点 $T$。

我们可以定义最后与 $S$ 连通的点（从 $S$ 出发能到达的点）表示选上。

源点 $S$ 向所有为 `+` 的点连边，容量为 $1$，表示先全部被选，割掉表示放弃。

所有为 `-` 的点向汇点 $T$ 连边，容量为 $1$，表示先全部不被选，割掉表示选上，因为不跟 $T$ 连通就只能跟 $S$ 连通。

我们知道，原图依赖关系 $u\to v$（选 $u$ 就必须选 $v$）连容量 $\infty$ 的边（本质是不让这条边割掉）。

容易发现，如果 $(x,y)$ 被保留下来，当且仅当满足以下条件：

- $(x,y-1)$ 为 `#` 或不存在，或被保留下来。
- $(x,y+1)$ 为 `#` 或不存在，或被保留下来。
- $(x-1,y)$ 为 `#` 或不存在，或被保留下来。

于是连边 $(x,y)\to(x,y-1),(x,y)\to(x,y+1),(x,y)\to (x-1,y)$，容量均为 $\infty$。

答案就是所有为 `+` 的点的个数减去最小割。

用 Dinic 即可。

## 代码

时间复杂度 $O(h^3w^3)$。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e4+10,inf=0x3f3f3f3f3f3f3f3f;
int h,w,s,t,n,ans,d[N],now[N],cnt=-1;
struct node{int u,v,w;}e[N<<1];
queue<int> q;
vector<int> g[N];
string ss[N];
bool bfs(int s){
	for(int i=0;i<=n;i++)d[i]=-1,now[i]=0;
	while(!q.empty())q.pop();
	d[s]=0,q.push(s);
	while(!q.empty()){
		int u=q.front();q.pop();
		if(u==t)return 1;
		for(int id:g[u]){
			int v=e[id].v,w=e[id].w;
			if(d[v]==-1&&w)d[v]=d[u]+1,q.push(v);
		}
	}
	return 0;
}
int dfs(int u,int f){
	if(u==t)return f;
	int sum=0;
	for(;now[u]<g[u].size();now[u]++){
		int id=g[u][now[u]];
		int v=e[id].v,w=e[id].w;
		if(d[v]==d[u]+1&&w){
			int mn=dfs(v,min(f,w));
			if(mn>0){
				e[id].w-=mn,e[id^1].w+=mn,f-=mn,sum+=mn;
				if(!f)return sum;
			}else d[v]=-1;
		}
	}
	return sum;
}
void add(int u,int v,int w){
	e[++cnt]={u,v,w},
	g[u].push_back(cnt),
	e[++cnt]={v,u,0},
	g[v].push_back(cnt);
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin>>h>>w,s=0,t=h*w+1,n=t;
	for(int i=1;i<=h;i++){
		cin>>ss[i],ss[i]=" "+ss[i];
		for(int j=1;j<=w;j++){
			if(ss[i][j]=='+')ans++,add(s,(i-1)*w+j,1);
			else if(ss[i][j]=='-')add((i-1)*w+j,t,1);
		}
	}
	for(int i=1;i<=h;i++){
		for(int j=1;j<=w;j++){
			if(ss[i][j]=='#')continue;
			int u=(i-1)*w+j;
			if(j+1<=w&&ss[i][j+1]!='#'){
				int v=(i-1)*w+j+1;
				add(u,v,inf),add(v,u,inf);
			}
			if(i+1<=h&&ss[i+1][j]!='#'){
				int v=i*w+j;
				add(v,u,inf);
			}
		}
	}
	while(bfs(s))ans-=dfs(s,inf);
	cout<<ans;
}

```

---

### 题解 9：题解：AT_abc472_g [ABC472G] Cascading Grid

- 作者：Fiendish（UID 688892）
- 发布时间：2026-08-26 10:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jwbwjyxe

网络流板子。

以下是对最大权闭合子图的介绍，如果觉得笔者写得不好或想要学习前置知识（网络流、最大流最小割定理），可以去阅读 OI Wiki 或其他人的博客。

### 最大权闭合子图

这是图论中的一个经典问题。

给定一个有向图 $G=(V,E)$，第 $i$ 个点有点权 $w_i$，$G$ 的子图 $G'=(V',E')$ 为闭合子图当且仅当 $V'$ 中的点在原图中可到达的点也都在 $V'$ 中。子图的权值定义为 $V'$ 中的点的点权和，问 $G$ 的闭合子图的最大权值。注意点权可以有负数。

先把最大转化成最小（感觉这个是网络流建模时的常用思路）。我们先钦定所有正权点都选，但是最终的闭合子图可能还需要我们去掉一些正权点并选择一些负权点。我们需要做的就是最小化删除正权点的代价和选择负权点的代价的和。这样，就把问题转化成了最小化问题。

接下来考虑建模求解问题。我们要建出一个网络，并求网络的最小割容量。

先来描述建边方式：

1. 对于 $w_u>0$，我们连边 $(s,u)$，$c(s,u)=w_u$；
2. 对于 $w_u<0$，我们连边 $(u,t)$，$c(u,t)=-w_u$；
3. 对于 $(u,v)\in E$，我们连边 $(u,v)$，$c(u,v)=\infty$。

对于这个网络的最小割，若 $u\in S$，那代表最大权闭合子图中选择了点 $u$，反之则没选。

思考这样为什么是对的。首先考虑闭合的要求。如果 $(u,v)\in E$ 且 $u\in S$，那么在最小割中也一定有 $v\in S$，因为 $c(u,v)=\infty$，最小割肯定不会割这条边。对应到子图选择上，如果闭合子图选了 $u$，那么也一定会选 $v$。于是满足闭合的要求。

考虑 $w_u>0$，因为网络中存在 $(s,u)$，所以如果不选 $u$ 的话（也即 $u\in T$），那么最小割容量（也就是我们要求的最小代价）就会加上 $w_u$，最终答案就会减去 $w_u$，正确。

考虑 $w_u<0$，因为网络中存在 $(u,t)$，所以如果选 $u$ 的话（也即 $u\in S$），那么最小割容量就会加上 $-w_u$，最终答案就会加上 $w_u$，正确。

最后答案就是正点权和减最小割容量。

### 这个题

我们考虑一个非 `#` 的格子，从它向它左边、右边、下边的相邻非 `#` 格子连有向边，建出一个有向图，并给 `+` 格子赋点权 $-1$，给 `-` 格子赋点权 $1$。于是你发现这个题转化成了最大权闭合子图问题。于是问题解决。

代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,s,t;
struct edge{
	int nxt,v,w;
}e[10010];
int head[10010],cnt;
void add(int x,int y,int z){
	e[++cnt]={head[x],y,z};
	head[x]=cnt;
}
int now[10010],dis[10010];
int bfs(){
	queue<int> q;
	q.push(s);
	for(int i=1;i<=n*m+2;i++) dis[i]=2e9;
	dis[s]=0;
	now[s]=head[s];
	while(!q.empty()){
		int u=q.front();
		q.pop();
		for(int i=head[u];i;i=e[i].nxt){
			int v=e[i].v;
			if(e[i].w>0&&dis[v]==2e9){
				dis[v]=dis[u]+1;
				now[v]=head[v];
				q.push(v);
				if(v==t) return 1;
			}
		}
	}
	return 0;
}
int dfs(int u,int sum){
	if(u==t) return sum;
	long long k=0,ret=0;
	for(int i=now[u];i&&sum;i=e[i].nxt){
		now[u]=i;
		int v=e[i].v;
		if((dis[v]==dis[u]+1)&&e[i].w){
			k=dfs(v,min(sum,e[i].w));
			if(!k) dis[v]=2e9;
			e[i].w-=k;
			e[i^1].w+=k;
			ret+=k;
			sum-=k;
		}
	}
	return ret;
}
long long ans;
string S[40];
int vis[40][40];
int getid(int x,int y){
	return (x-1)*m+y+2;
}
int main(){
	cin>>n>>m;
	cnt=1;
	for(int i=1;i<=n;i++){
		cin>>S[i];
		S[i]=" "+S[i];
	}
	s=1,t=2;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			memset(vis,0,sizeof vis);
			if(S[i][j]!='#'){
				if(S[i][j]=='+') add(getid(i,j),t,1),add(t,getid(i,j),0);
				else add(s,getid(i,j),1),add(getid(i,j),s,0);
				if(i+1<=n&&S[i+1][j]!='#') add(getid(i,j),getid(i+1,j),2e9),add(getid(i+1,j),getid(i,j),0);
				if(j-1>0&&S[i][j-1]!='#') add(getid(i,j),getid(i,j-1),2e9),add(getid(i,j-1),getid(i,j),0);
				if(j+1<=m&&S[i][j+1]!='#') add(getid(i,j),getid(i,j+1),2e9),add(getid(i,j+1),getid(i,j),0);
			}
		}
	}
	while(bfs()) ans+=dfs(s,2e9);
	ans=-ans;
	for(int i=1;i<=n;i++)
		for(int j=1;j<=m;j++) ans+=(S[i][j]=='+');
	cout<<ans;
}
```

---

### 题解 10：题解：AT_abc472_g [ABC472G] Cascading Grid

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-08-25 17:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hvy4dkq7

网络流典题。

## 题意简述

给定一个 $n \times m$ 的网格图，每个格子是 $\texttt{\#},\texttt{+},\texttt{-}$ 之一。你可以无限次进行以下操作：

- 选定一个不是 $\texttt{\#}$ 的格子。将所有可以从该格子仅通过向下、向左、向右且不经过是 $\texttt{\#}$ 的格子到达（下面简称“可达”）的所有格子变为 $\texttt{\#}$。

求最后网格图中 $\texttt{+}$ 的数量减去 $\texttt{-}$ 的数量的最大可能值。$n,m \le 30$。

## 思路

### 条件转化

对于一个非 $\texttt{\#}$ 格子，最后有两种状态：

- 变成 $\texttt{\#}$。
- 保持不变。

根据条件，若 $u$ 仅通过一次移动可达 $v$ 且 $u$ 变成 $\texttt{\#}$，则必存在一个选择过的 $s$ 使得 $s$ 可达 $u$，故 $s$ 可以通过 $u$ 到达 $v$。故 $v$ 一定变成 $\texttt{\#}$。

### 网络流建模

设源点 $s$ 和汇点 $t$，将问题抽象为最小割模型。具体地：

- 对于和 $s$ 连通的点，令其不变。
- 对于和 $t$ 连通的点，令其变为 $\texttt{\#}$。

我们希望的最好情况是所有 $\texttt{+}$ 都贡献 $1$，所有 $\texttt{-}$ 都变成 $\texttt{\#}$。在此基础上考虑将损失化为最小割。

- 对于是 $\texttt{+}$ 的点 $u$，连一条 $s \rightarrow u$ 流量为 $1$ 的边。若其变成 $\texttt{\#}$，即与 $t$ 连通，这条边必然被割断，产生 $1$ 的代价。
- 同理，对于是 $\texttt{-}$ 的点 $u$，连一条 $u \rightarrow t$ 流量为 $1$ 的边。若其不变，即与 $s$ 连通，这条边必然被割断，产生 $1$ 的代价。

对于均不是 $\texttt{\#}$ 且 $u$ 一步可达 $v$ 的点对 $(u,v)$，连一条 $v \rightarrow u$ 流量为 $+\infty$ 的边，表示 $u$ 变成 $\texttt{\#}$ 且 $v$ 不变的情况不合法。

根据最大流最小割定理，建完图后用 $\texttt{+}$ 的个数 $p$ 减去最大流即可。由于图的点数、边数均为 $O(nm)$，时间复杂度据实现为 $O((nm)^3)$（Dinic）或 $O((nm)^{2.5})$（HLPP），可以通过。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
constexpr int dx[] = {0, 0, 1}; // 三个方向
constexpr int dy[] = {1, -1, 0};
struct Graph { // 网络流图结构
  int n, s, t;
  struct edge {
    int v, rev, w;
    edge(int _v = 0, int re = 0, int _w = 0) : v(_v), rev(re), w(_w) {}
  };
  vector<edge> g[907];
  int h[907];
  int ex[907];
  int gap[907];
  vector<int> buk[907];
  int lv = 0;
  Graph(int _n = 0, int _s = 0, int _t = 0) : n(_n), s(_s), t(_t) {}
  inline void add_edge(int u, int v, int w) {
    g[u].emplace_back(edge(v, g[v].size(), w));
    g[v].emplace_back(edge(u, g[u].size() - 1, 0));
  }
  inline bool push(int u) {
    int k;
    for (auto &v : g[u]) {
      if (v.w == 0 || (u != s && h[u] != h[v.v] + 1))
        continue;
      k = min(v.w, ex[u]);
      if (v.v != s && v.v != t && !ex[v.v]) {
        buk[h[v.v]].emplace_back(v.v);
        lv = max(lv, h[v.v]);
      }
      ex[u] -= k;
      ex[v.v] += k;
      v.w -= k;
      g[v.v][v.rev].w += k;
      if (!ex[u])
        return false;
    }
    return true;
  }
  inline void re_label(int u) {
    int mh = n + 1;
    for (auto &v : g[u])
      if (v.w > 0)
        mh = min(mh, h[v.v]);
    if (--gap[h[u]] == 0)
      for (int i = 1; i <= n; i++)
        if (i != s && h[i] > h[u] && h[i] <= n)
          h[i] = n + 1;
    h[u] = mh == n + 1 ? n + 1 : mh + 1;
    if (h[u] < n + 1) {
      gap[h[u]]++;
      buk[h[u]].emplace_back(u);
      lv = max(lv, h[u]);
    }
  }
  queue<int> q;
  bool bfs() {
    q.emplace(t);
    h[t] = 0;
    int u;
    while (!q.empty()) {
      u = q.front();
      q.pop();
      for (auto &v : g[u])
        if (g[v.v][v.rev].w > 0 && h[v.v] > h[u] + 1) {
          h[v.v] = h[u] + 1;
          q.emplace(v.v);
        }
    }
    return h[s] != n + 1;
  }
  inline int next_node() {
    while (lv >= 0) {
      while (!buk[lv].empty()) {
        int u = buk[lv].back();
        buk[lv].pop_back();
        if (h[u] == lv)
          return u;
      }
      lv--;
    }
    return -1;
  }
  int HLPP() {
    if (!bfs())
      return 0;
    for (int i = 1; i <= n; ++i)
      if (i != s)
        gap[h[i]]++;
    h[s] = n;
    for (auto &v : g[s]) {
      if (!v.w)
        continue;
      if (v.v != t && !ex[v.v]) {
        buk[h[v.v]].emplace_back(v.v);
        lv = max(lv, h[v.v]);
      }
      ex[s] -= v.w;
      ex[v.v] += v.w;
      g[v.v][v.rev].w += v.w;
      v.w = 0;
    }
    int u = next_node();
    while (u != -1) {
      if (push(u))
        re_label(u);
      u = next_node();
    }
    return ex[t];
  }
} g;
int n, m;
char s[37][37];
int pc = 0;
inline int encode(int x, int y) { return (x - 1) * m + y; }
inline bool check(int x, int y) { return x >= 1 && x <= n && y >= 1 && y <= m; }
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> m;
  g = Graph(n * m + 2, n * m + 1, n * m + 2); // nm + 1 和 nm + 2 分别为源点和汇点
  for (int i = 1; i <= n; i++)
    for (int j = 1; j <= m; j++) {
      cin >> s[i][j];
      if (s[i][j] == '+') {
        pc++;
        g.add_edge(n * m + 1, encode(i, j), 1);
      } else if (s[i][j] == '-')
        g.add_edge(encode(i, j), n * m + 2, 1);
    }
  for (int i = 1; i <= n; i++)
    for (int j = 1; j <= m; j++)
      if (s[i][j] != '#')
        for (int k = 0; k < 3; k++)
          if (check(i + dx[k], j + dy[k]) && s[i + dx[k]][j + dy[k]] != '#')
            g.add_edge(encode(i + dx[k], j + dy[k]), encode(i, j), 0x3f3f3f3f);
  cout << pc - g.HLPP() << '\n';
}
```

---

### 题解 11：题解：AT_abc472_g [ABC472G] Cascading Grid

- 作者：liangliang517（UID 1005779）
- 发布时间：2026-08-25 11:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dxv8exfq

## 思路
可以发现对于每一行的仅由 `+` 和 `-` 构成的连续的一段，无论在这个连续的段中的哪一个位置执行操作，当前段中的所有位置都会变为 `#`。那么就可以把每一行的每一个连续段看成一个点，再把上下相邻的连续段之间连边，就形成了一个或多个有向无环图。就比如题目中的第三个样例：
```cpp
5 7
++#--++
-+---+#
##++-++
--#-++-
+---#++
```
按上述方式建成的有向无环图为：
![](https://cdn.luogu.com.cn/upload/image_hosting/rxdrvvxq.png)

那么这时就可以发现，每层至多只会有 $15$ 个节点，考虑从第 $1$ 层到第 $H$ 层进行状压 dp，其状态为对于第 $i$ 层的节点是否被操作影响到状压后的值 $j$，第 $1$ 层至第 $i$ 层的 `+` 的单元格数减去 `-` 的单元格数。

对于第 $i$ 层的第 $j$ 种状态，我们可以算出它被影响到的每个节点经过图中的边后会影响第 $i+1$ 层的哪些点，这样子就可以计算出第 $i+1$ 层的状态并直接转移。就比如上图中的第 $4$ 层的第一个节点会影响到第 $5$ 层的第一个节点，第 $4$ 层的第二个节点会影响到第 $5$ 层的第一个节点和第二个节点。

接下来在第 $i$ 层至第 $i+1$ 层的转移执行完后就要考虑在第 $i+1$ 层执行的操作，直接对于每种状态判断当层的各个节点是否没被操作影响到再加上其 `+` 单元格和 `-` 单元格产生的贡献。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
struct draw{
	long long l,r,sum,id;
};
long long n,m,l,r,ma,id,sum,a[20],dp[40][32800];
string s[40];
vector<draw> v[40];
vector<long long> v2[40][20];
int main(  ){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>s[i];
		s[i]='0'+s[i],id=0;
		for(int j=1;j<=m;j++){
			if(s[i][j]=='#') continue;
			l=j,sum=0,id++;
			for(;j<=m&&s[i][j]!='#';j++){
				if(s[i][j]=='+') sum++;
				else sum--;
				r=j;
			}
			v[i].push_back({l,r,sum,id});
		} 
	}
	for(int i=1;i<=n-1;i++){
		for(int j=0;j<v[i].size( );j++){
			for(int i2=0;i2<v[i+1].size( );i2++){
				if(v[i][j].l<=v[i+1][i2].r&&v[i][j].r>=v[i+1][i2].l){
					v2[i][v[i][j].id].push_back(v[i+1][i2].id);
				}
			}
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=0;j<(1<<v[i].size( ));j++){
			dp[i][j]=-1e17;
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=0;j<(1<<v[i-1].size( ));j++){
			memset(a,0,sizeof(a));
			for(int i2=0;i2<v[i-1].size( );i2++){
				if((j&(1<<i2))==0) continue;
				for(int j2=0;j2<v2[i-1][v[i-1][i2].id].size( );j2++){
					a[v2[i-1][v[i-1][i2].id][j2]]=1;
				}
			}
			sum=0;
			for(int i2=1;i2<=v[i].size( );i2++){
				sum+=a[i2]*(1<<(i2-1));
			}
			dp[i][sum]=max(dp[i][sum],dp[i-1][j]);
		}
		for(int j=0;j<(1<<v[i].size( ));j++){
			for(int i2=0;i2<v[i].size( );i2++){
				if((j&(1<<i2))==0) continue;
				dp[i][j]=max(dp[i][j],dp[i][j-(1<<i2)]);
			}
		}
		for(int j=0;j<(1<<v[i].size( ));j++){
			for(int i2=0;i2<v[i].size( );i2++){
				dp[i][j]+=!(j&(1<<i2))*v[i][i2].sum;
			}
		}
	}
	for(int j=0;j<(1<<v[n].size( ));j++){
		ma=max(ma,dp[n][j]);
	}
	cout<<ma;
	return 0;
}
```

---

### 题解 12：题解：ABC472G Cascading Grid

- 作者：xingtiankai2023（UID 1217682）
- 发布时间：2026-08-22 23:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s81exldk

本题解介绍了状压 dp 和网络流两种做法，主流做法貌似是网络流，但我赛时用的是状压 dp，所以将其放在前面。
# 解法 $1$ 状压 dp
对于每一行，将其中不包含 `#` 的格子划分为极长连续段，我们将每一段称之为一个块，显然每一个块必须整体更改。由于两个块之间至少间隔一个 `#`，故每一行最多只有 $15$ 个块，可以使用状压 dp。  
记 $cnt_{i,j}$ 为第 $i$ 行的第 $j$ 个块中 `-` 的数量减去 `+` 的数量（移除该块的收益），那么答案即为总的 `+` 的数量减去 `-` 的数量再加上选取的块的 $cnt$ 的和，所以我们的目标是移除一些块使 $cnt$ 最大。  
从上往下枚举 $i$，记 $f_{i,mask}$ 为处理完前 $i$ 行，且第 $i$ 行被移除的块的掩码为 $mask$ 时最大的收益。转移时枚举每一列，找出第 $i+1$ 行与已选择的块相交的块，这些块必须被移除。记它们的集合为 $nxt$，则可以转移的集合为 $nxt$ 的超集，我们在第 $i$ 行全部转移完后对第 $i+1$ 行做一次高维前缀和即可。  
时间复杂度：$O(HW2^{\frac{W}{2}})$。
# 代码 $1$
```
#include<iostream>
#include<vector>
using namespace std;
#define ctz __builtin_ctz
int read() {
	int x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}
const int N = 40;
int h,w;
char s[N][N];
int pos[N][N];
int cnt[N][N];
vector<int> f[N],val[N];
int main() {
    h = read(),w = read();
    int tot = 0,ans = 0;
    for (int i = 1; i <= h; i++) {
        scanf("%s",s[i] + 1);
        for (int j = 1,k = 0; j <= w; j++) {
            if ((s[i][j] == '+' || s[i][j] == '-') && (s[i][j - 1] != '+' && s[i][j - 1] != '-')) {
                k++;
            }
            pos[i][j] = k;
            if (s[i][j] == '+') {
                cnt[i][k]--;
                tot++;
            }
            if (s[i][j] == '-') {
                cnt[i][k]++;
                tot--;
            }
        }
        f[i].resize((1 << pos[i][w]),0);
        val[i].resize(1 << pos[i][w],0);
    }
    for (int i = 1; i <= h; i++) {
        for (int k = 0; k < pos[i][w]; k++) {
            for (int j = 0; j < (1 << pos[i][w]); j++) {
                if ((j >> k & 1)) {
                    f[i][j] = max(f[i][j],f[i][j - (1 << k)]);
                }
            }
        }
        for (int j = 0; j < (1 << pos[i][w]); j++) {
            if (j) val[i][j] = val[i][j - (1 << ctz(j))] + cnt[i][ctz(j) + 1];
            f[i][j] += val[i][j];
            if (i == h) {
                ans = max(ans,f[i][j]);
            }
            else {
                int nxt = 0;
                for (int k = 1; k <= w; k++) {
                    if (s[i][k] != '#' && (j >> (pos[i][k] - 1) & 1) && s[i + 1][k] != '#') {
                        nxt |= 1 << (pos[i + 1][k] - 1);
                    }
                }
                f[i + 1][nxt] = max(f[i + 1][nxt],f[i][j]);
            }
        }
    }
    cout << tot + ans << "\n";
    return 0;
}
```
# 解法 $2$ 网络流
参考官方题解。  
为方便，我们将 `+` 和 `-` 统称为空格子 `.`。  

为每个 `.` 格子创建一个对应的顶点，外加源点 $s$ 和汇点 $t$，则我们可以将其转化为最小割问题，即将顶点集划分为包含 $s$ 的集合 $S$ 和包含 $t$ 的集合 $T$，使割断的边容量最小的划分。对于每个 `.` 格子的顶点 $v$：
*  将 $v\in S$ 解释为该格子最终为 `.`。
*  将 $v\in T$ 解释为该格子最终为 `#`。

最终的网格应满足以下条件：
1.  对于初始水平相邻的两个 `.`，它们最后要么同时为 `.`，要么同时为 `#`。互相连一条流量为 $inf$ 的边来确保不会被割断。
2.  对于初始垂直相邻的两个 `.`，若下方格子最终为 `.`，则上方的格子也必为 `.`。从下到上连一条流量为 $inf$ 的边。

接下来处理 `+` 和 `-` 带来的分数，我们先获得所有 `+` 格子的分数，然后添加以下边来扣除损失。  
*  将一个 `+` 变成 `#` 会带来 $1$ 分的损失，添加容量为 $1$ 的边 $s\to v$ 来表示。
*  将一个 `-` 保持 `.` 会带来 $1$ 分的损失，添加容量为 $1$ 的边 $v\to t$ 来表示。

将所有 `+` 的格子数量减去最大流即为最终答案。  
至多有 $HW$ 个点 $6HW$ 条边，用 Dinic 算法的时间复杂度为 $O((HW)^3)$。
# 代码 $2$
```
#include<iostream>
#include<cstring>
#include<queue>
using namespace std;
#define h(x,y) ((x) - 1) * w + (y)
#define inf 0x3f3f3f3f
int read() {
	int x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}
const int N = 40,M = 6 * N * N;
int h,w;
char S[N][N];
int ver[M],edge[M],nxt[M],head[N * N],tot = 1;
int now[N * N];
void add(int x,int y,int z) {
    ver[++tot] = y,edge[tot] = z,nxt[tot] = head[x],head[x] = tot;
}
int ans;
int s,t;
int d[N * N];
bool bfs() {
    memset(d,0,sizeof(d));
    d[s] = 1;
    queue<int> q;
    q.push(s);
    now[s] = head[s];
    while (q.size()) {
        int x = q.front();q.pop();
        for (int i = head[x]; i; i = nxt[i]) {
            int y = ver[i],z = edge[i];
            if (z == 0 || d[y]) continue;
            d[y] = d[x] + 1;
            now[y] = head[y];
            if (y == t) return true;
            q.push(y);
        }
    }
    return false;
}
int dinic(int x,int max_flow) {
    if (x == t) return max_flow;
    int now_flow = max_flow;
    for (int i = now[x]; i; i = nxt[i]) {
        int y = ver[i],z = edge[i];
        now[x] = i;
        if (z == 0 || d[y] != d[x] + 1) continue;
        int flow = dinic(y,min(z,now_flow));
        now_flow -= flow;
        edge[i] -= flow;
        edge[i ^ 1] += flow;
    }
    return max_flow - now_flow;
}
int main() {
    h = read(),w = read();
    s = h * w + 1,t = h * w + 2;
    for (int i = 1; i <= h; i++) {
        scanf("%s",S[i] + 1);
        for (int j = 1; j <= w; j++) {
            if (S[i][j] == '+') {
                ans++;
                add(s,h(i,j),1);
                add(h(i,j),s,0);
            }
            if (S[i][j] == '-') {
                // ans--;
                add(h(i,j),t,1);
                add(t,h(i,j),0);
            }
        }
    }
    for (int i = 1; i <= h; i++) {
        for (int j = 1; j < w; j++) {
            if (S[i][j] != '#' && S[i][j + 1] != '#') {
                add(h(i,j),h(i,j + 1),inf);
                add(h(i,j + 1),h(i,j),inf);
            }
        }
    }
    for (int i = 1; i < h; i++) {
        for (int j = 1; j <= w; j++) {
            if (S[i][j] != '#' && S[i + 1][j] != '#') {
                add(h(i + 1,j),h(i,j),inf);
                add(h(i,j),h(i + 1,j),0);
            }
        }
    }
    while (bfs()) {
        int flow;
        while (flow = dinic(s,inf)) {
            ans -= flow;
        }
    }
    cout << ans << "\n";
    return 0;
}
```

---

### 题解 13：题解：AT_abc472_g [ABC472G] Cascading Grid

- 作者：Re_FYCCCCTA（UID 923403）
- 发布时间：2026-08-25 08:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ie8vxjgr

### [AT_abc472_g Cascading Grid](https://atcoder.jp/contests/abc472/tasks/abc472_g)

---

把 `+` 看作 $1$，`-` 看作 $-1$，`#` 看作 $0$，则我们希望最大化网格矩阵的权值和。也就是最小化经过操作后从 `+` 或 `-` 变为 `#` 的格子的权值和。对于每一行，我们把一个 $\pm 1$ 的**连续段**当成一个整体看待。则题目中的操作就转化为了：

> 每次选择一个连续段修改为 `#`，并且如果一个连续段被修改了，那么这个连续段所在行的下一行中所有与当前连续段四联通的连续段也要被修改。

结合数据范围，我们考虑按行自下而上进行状压 dp。设 $f_{i,S}$ 表示考虑第 $i\sim n$ 行，且第 $i$ 行选择操作的连续段集合为 $S$ 时，被修改为 `#` 的连续段的和的最小值。

我们设 $T$ 表示第 $i+1$ 行中与 $S$ 中某个连续段四联通的连续段数量。则有转移式：

$$f_{i,S}=\min_{T\subseteq T'}\{ f_{i+1,T'}\}+\sum_{(l,r)\in S}\sum_{j=l}^r a_{i,j}$$

这是因为 $T$ 中所有的连续段肯定是要强制选的，剩下的选不选随意。

因为一行中的连续段数量最多 $\frac m 2$ 个，所以总状态数是 $O(n\times 2^{\frac m 2})$ 的，可以接受。

直接枚举 $S,T'$ 过不了，我们使用 SOS DP 的技巧对统计超集 $\min$ 的部分优化。时间复杂度 $O(n\times 2^{\frac m 2}\times \frac m 2)$。

---

### [代码](https://atcoder.jp/contests/abc472/submissions/78669711)

---

### 题解 14：题解：[ABC472G] Cascading Grid

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-08-24 12:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0cuo6xwa

显然网络流。再认真看：

- 有一些格子有权值，不选它邻格（左、右、下）也不能选。

这不就是**最大权闭合子图**？所以此题是最小割。

- - -

我们开始建图，显然 `#` 不需要连边。

- 对于 `+` 格 $u$，连边 $s\to u$ 边权 $1$，表示**不选**要花 $1$ 的代价。
- 对于 `-` 格 $u$，连边 $u\to t$ 边权 $1$，表示**选**要花 $1$ 的代价。
- 对于左、右、下方三格 $v$，如果 $v$ 不是 `#`，连边 $v \to u$ 边权 $\inf$。

注意是 $v\to u$ 不是 $u \to v$。设 $S$ 表示最小割后与 $s$ 连通的格子集合，$T$ 为与 $t$ 连通的格子集合。

显然，$S$ 里的元素表示选，$T$ 里的元素表示不选。

一条边权为 $\inf$ 的边 $u\to v$ 代表 $u\in S$ 可以推出 $v\in S$。题目中要求 $u\in T$ 可以推出 $v\in T$，也就是 $v\in S$ 可以推出 $u\in S$，所以连 $v \to u$。

最后答案为**正边权减去最小割**，正边权就是 `+` 的个数，最小割等于最大流。做完了。

:::success[Code]

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int V = 1010, E = 100010, inf = 1 << 20;

template <typename T>
struct flowgraph {}; // 最大流 

int n, m;
char s[40][40];
flowgraph <ll> g;

int calc(int x, int y) {return (x - 1) * m + y;}

int main() {
	scanf("%d%d", &n, &m);
	g.init(n * m + 1, n * m + 2, n * m + 2);
	for (int i = 1 ; i <= n ; i++) scanf("%s", s[i] + 1);
	int res = 0;
	for (int i = 1 ; i <= n ; i++)
		for (int j = 1 ; j <= m ; j++) if (s[i][j] != '#') {
			if (s[i][j] == '+') g.addedge(n * m + 1, calc(i, j), 1), ++res;
			else g.addedge(calc(i, j), n * m + 2, 1);
			if (i < n && s[i + 1][j] != '#') g.addedge(calc(i + 1, j), calc(i, j), inf);
			if (j > 1 && s[i][j - 1] != '#') g.addedge(calc(i, j - 1), calc(i, j), inf);
			if (j < m && s[i][j + 1] != '#') g.addedge(calc(i, j + 1), calc(i, j), inf);
		}
	printf("%lld\n", res - g.dinic());
	return 0;
}
```

:::

---

