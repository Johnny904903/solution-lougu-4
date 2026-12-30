# AT_arc214_d [ARC214D] Distinct Sum Grid Path

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc214_d

## 题目描述

有一个 $N \times N$ 的网格。令 $(i,j)$ 表示自上而下第 $i$ 行、自左而右第 $j$ 列的格子。

请输出一种方案，在每个格子中填写一个非负整数，使得满足以下条件：

> 对于从格子 $(1,1)$ 走到格子 $(N,N)$ 的路径，只能多次向右或向下移动到相邻格子，令该路径的**得分**为路径上所有格子（包括起点和终点）中所写整数的和。  
> 那么，对于所有 $\binom{2N-2}{N-1}$ 条可能的路径，这些路径的得分均互不相同，且都不超过 $6 \times 10^6$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$

## 输出格式

对于满足题目条件的一种填写方案，令 $A_{i,j}$ 表示在格子 $(i,j)$ 中填写的非负整数，按照以下格式输出：

> $A_{1,1}$   $A_{1,2}$   $\ldots$   $A_{1,N}$
>
> $A_{2,1}$   $A_{2,2}$   $\ldots$   $A_{2,N}$
>
> $\vdots$
>
> $A_{N,1}$   $A_{N,2}$   $\ldots$   $A_{N,N}$

如果有多组解，输出其中任意一组均可。

## 样例

### 样例输入 #1

```text
2
```

### 样例输出 #1

```text
1 2
3 4
```

### 样例输入 #2

```text
5
```

### 样例输出 #2

```text
10443 257776 131299 258759 153153
103533 63158 120370 132605 22808
206213 155047 237224 121264 96487
213665 51789 237311 239387 27085
229301 125534 154776 40898 210765
```

## 提示

### 样例解释 1

沿右移后向下的路径的得分为 $7$，而沿下移后向右的路径的得分为 $8$，均满足题目条件。

### 约束条件

- $2 \le N \le 13$

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_arc214_d [ARC214D] Distinct Sum Grid Path

- 作者：ran_qwq（UID 743048）
- 发布时间：2026-02-10 16:53
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/k9px6s22

考虑让越往右上的格子越小，越往左下的越大，这样好构造一些。

先钦定第一行和最后一列是 $0$。再按行从上到下，列从右到左的顺序钦定每个数，使得**已钦定的路径中最大的路径之和**恰好小于**经过当前数的路径中最小的路径之和**。具体地，设当前位置是 $(i,j)$，已钦定的路径中最大的路径为 $(1,1)\to (i-1,1)\to (i-1,j+1)\to (i,j+1)\to (i,n)\to (n,n)$，经过当前数的路径中最小的路径为 $(1,1)\to (1,j)\to (i,j)\to (i,n)\to (n,n)$。

比如说 $n=5$ 的表格是这样的：

```plain
0 0 0 0 0
1 1 1 1 0
2 3 4 4 0
4 7 10 10 0
8 14 20 20 0
```

这样路径和 $0\sim \binom{2n-2}{n-1}-1$ 都恰好取到一次，可以通过。

[这是代码。](https://atcoder.jp/contests/arc214/submissions/73180691)

---

### 题解 2：ARC214D

- 作者：Register_int（UID 406941）
- 发布时间：2026-02-08 22:02
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/sgo1awu9

比较好玩的。

猜测这个值域限制没用，我们尝试让路径权值取遍 $[0,\binom{2n-2}{n-1})$。

将所有路径按字典序排序，向右优先于向下，尝试让路径权值恰好等于排名。对于每个格子 $a_{i,j}$，只要保证向下走的权值 $a_{i+1,j}$ 减去向右走的权值 $a_{i,j+1}$ 恰好为从 $(i+1,j+1)$ 走到终点的方案数 $\binom{2n-i-j-2}{n-i-1}$ 即可。

对，做完了。时间复杂度 $\mathcal{O}(n^2)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

int n, a[14][14], c[25][25];

int main() {
	scanf("%d", &n);
	for (int i = 0; i < 25; i++) c[i][0] = 1;
	for (int i = 1; i < 25; i++) {
		for (int j = 1; j <= i; j++) {
			c[i][j] = c[i - 1][j] + c[i - 1][j - 1];
		}
	}
	for (int i = 1; i < n; i++) {
		for (int j = 1; j <= n; j++) {
			a[i + 1][j] = a[i][j + 1] + c[n * 2 - i - j - 2][n - i - 1];
		}
	}
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= n; j++) printf("%d ", a[i][j]); puts("");
	}
}
```

---

### 题解 3：题解：AT_arc214_d [ARC214D] Distinct Sum Grid Path

- 作者：Hanson2024（UID 1049336）
- 发布时间：2026-02-10 22:28
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/djg9ah2l

我同学交随机化交了 $18$ 发......

其实，$N=13$ 时 $\binom{2N-2}{N-1}$ 差不多 $2\times 10^6$，而和 $\le 6\times 10^6$，重复的概率是很大的。

构造方式挺有趣的，这里介绍两种方法。

### 方法一

令 $a_{1,1}=0,a_{1,j}=2^{j-2}(j\ge 2)$。

然后 $a_{i,j}=[i>1] \times a_{i-1,j}+[j>1]\times a_{i,j-1}$。

最后，令 $a_{N,N}=0$，构造完毕。（$a_{N,N}=0$ 是因为要注意总和要小于等于 $6\times 10^6$ 的限制）

最后，它的最大和为 $5546370$，还挺惊险的。

时间复杂度 $O(N^2)$，递推即可。

### 方法二

实际是可以构造出 $0,1,\dots,\binom{2N-2}{N-1}-1$ 之间的整数的。

假设有一个 $3\times 3$ 的矩阵，初始都为 $0$。

$$
\begin{array}{cc} 
0 & 0 & 0 \\
0 & 0 & 0\\
0 & 0 & 0
\end{array}
$$

设 D 是往下，R 是往右。

先看第一条路径 RRDD，和为 $0$。

$$
\begin{array}{cc} 
\blue0 & \blue0 & \blue0 \\
0 & 0 & \blue0\\
0 & 0 & \blue0
\end{array}
$$

先看第二条路径 RDRD，要求和为 $1$，发现将 $(2,2)$ 改为 $1$ 即可。

$$
\begin{array}{cc} 
\blue0 & \blue0 & 0 \\
0 & \blue1 & \blue0\\
0 & 0 & \blue0
\end{array}
$$

第三条路径：RDDR，要求和为 $2$，将 $(3,2)$ 改为 $1$ 即可（因为 $(2,2)$ 已经填 $1$ 了）。

$$
\begin{array}{cc} 
\blue0 & \blue0 & 0 \\
0 & \blue1 & 0\\
0 & \blue1 & \blue0
\end{array}
$$

第四条路径为 DRRD，要求和为 $3$，即 $(2,1)$ 填 $2$。

$$
\begin{array}{cc} 
\blue0 & 0 & 0 \\
\blue2 & \blue1 & \blue0\\
0 & 1 & \blue0
\end{array}
$$

第五条路径为 DRDR，要求和为 $4$，诶，正好，那就不用改了。

$$
\begin{array}{cc} 
\blue0 & 0 & 0 \\
\blue2 & \blue1 & 0\\
0 & \blue1 & \blue0
\end{array}
$$

最后一条（第六条）路径为 DDRR，要求和为 $5$，$(1,3)$ 填 $2$ 即可。

$$
\begin{array}{cc} 
\blue0 & 0 & 0 \\
\blue2 & 1 & 0\\
\blue2 & \blue1 & \blue0
\end{array}
$$

于是，我们构造出了 $0\dots \binom{2N-2}{N-1}-1=\binom{4}{2}-1=5$ 中的所有数。最终矩阵是：

$$
\begin{array}{cc} 
0 & 0 & 0 \\
2 & 1 & 0\\
2 & 1 & 0
\end{array}
$$

发现除了第一次，每次至多只会拓展一个新的格子，那么实现就很简单了。

可以用 dfs 实现，时间复杂度 $O(\binom{2N-2}{N-1})$。好一点的实现可以 $O(N^3)$。

---

### 题解 4：题解：AT_arc214_d [ARC214D] Distinct Sum Grid Path

- 作者：WaterM（UID 943083）
- 发布时间：2026-02-10 09:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qw207mxr

我这个非常逆天啊。

那么这个 $n$ 非常小，考虑类似状压的东西。把一条从 $(1,1)$ 到 $(n,n)$ 的路径写成 01 串，然后 $0$ 代表这一步向右，$1$ 代表这一步向下。  
我们是否可以将这个 bitmask 就作为路径的权值总和？

很遗憾，$2^{23}$ 就比 $6\times 10^6$ 大了。所以寄。

那讲道理路径总数只有 $\binom{2n-2}{n-1}$ 种。但是二进制映射太松了，只会映射成 $\text {popcount}=n-1$ 的 bitmask。  
但是这也我们带来一个想法：能否使得 bitmask 大的路径，权值比 bitmask 小的路径大？

那考虑这样一件事：假设两条路径前面走的一样，这一步 A 往下走了，B 往右走了。那我们使得 A 接下来怎么走都比 B 大就好。  
一个很唐氏的思路是，考虑一些极限情况。额我们猜测 A 此时最小可能值是，一路向右，碰到边了再向下。B 可能的最大值是，一路向下，碰到底再向右。大概这样：
![](https://cdn.luogu.com.cn/upload/image_hosting/re4r289j.png)

然后我们只统计造成这个路径差的主要部分，即竖着的。![](https://cdn.luogu.com.cn/upload/image_hosting/7xg9g6xp.png)

然后写出来的东西大概是这样。
```cpp
upw(i, 1, n) a[i][n] = 0;
upw(j, 1, n) a[1][j] = 0;
dnw(j, n - 1, 1) {
  dnw(i, n, 2) {
    dnw(i, n, 1) dnw(j, n, 1) g[i][j] = max(g[i + 1][j], g[i][j + 1]) + a[i][j], h[i][j] = min(h[i + 1][j], h[i][j + 1]) + a[i][j];
    a[i][j] = g[i - 1][j + 1] - h[i][j] + 1;
  }
}
```

看起来很扯淡对吧，但是可以用一些归纳证明这个的正确性。考虑这么写出来，每列每行都是**不升的**（挖掉最后一列和第一行）。那么我上面的假设，即 A 先向右是最小的，和 B 向下是最大的，都应该是成立的。  
然后我们并没有统计这部分贡献：
![](https://cdn.luogu.com.cn/upload/image_hosting/2e1ifasy.png)
因为这部分 A 是比 B 大的。撇掉无所谓了，只是会让解更松一些。

---

那最后写出来发现 $n=13$ 总和超过了 $6\times 10^6$。

然后考虑我刚刚把解放松了。但是我们不能直接把这部分多余的减掉，因为会破坏单调性导致证明失效。

那更正经一点，考虑在统计 A 的可能最小值和 B 的可能最大值的时候用 DP。那么这样会让 $n=13$ 的时候答案显著更优！但还是过不去。

最后注意到 $n\le 8$ 的时候，**DP 并没有刚才的扯淡方法优秀**。那么把他俩拼在一起，就过去了。那么因为测试点包含了所有 $n=1,2,\dots,13$，所以正确性就这样了。

[submission.](https://atcoder.jp/contests/arc214/submissions/73173164)

---

### 题解 5：题解：AT_arc214_d [ARC214D] Distinct Sum Grid Path

- 作者：biyi_mouse（UID 574849）
- 发布时间：2026-02-24 23:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yw9btvnn

做了 1h，挺有趣的。

先求出 $f_{i, j}$ 为到 $(i, j)$ 的路径数量，接着将矩阵 $A$ 划分成一堆斜线，每个斜线上有 $A_{x, y} = A_{x + 1, y - 1} + f_{x, y-  1}$。然后一条斜线的尾和下一条斜线的头相同。

大概就是这样：

```
1 2 4 8
1 3 7 14
2 5 11 20
4 8 14 20
```

主要思路就是让每一条路径权值和排序后只差 $1$，然后玩着玩着就发现这么个构造。

还没完，当 $n = 13$ 时权值和太大了，考虑优化下常数。会发现对于每一条斜线都减去最小的那个值并不会影响路径权值和之间的相对关系，但是可以极大的减小总和到 $2.7e6$ 左右，于是就通过了。

优化后的矩阵是这样：

```
0 1 2 4 
0 1 3 6 
0 1 3 6 
0 0 0 0 
```

```cpp
#include <bits/stdc++.h>
using namespace std;
#define rep(i, a, b) for (int i = (a); i <= (b); i ++)
#define fro(i, a, b) for (int i = (a); i >= b; i --)
#define INF 0x3f3f3f3f
#define eps 1e-6
#define lowbit(x) (x & (-x))
#define reg register
#define IL inline
typedef long long LL;
typedef std::pair<int, int> PII;
inline int read() {
    int x = 0, f = 1;
    char ch = getchar();
    while (ch < '0' || ch > '9') { if (ch == '-') f = -1; ch = getchar(); }
    while (ch >= '0' && ch <= '9') { x = (x << 1) + (x << 3) + (ch ^ 48); ch = getchar(); }
    return x * f;
}
// mt19937_64 sj(chrono::steady_clock::now().time_since_epoch().count());
// uniform_int_distribution<LL> u0(0, 1ll << 60);

const int N = 14;
int n, a[N][N], f[N][N];

void work() {
    f[0][1] = 1;
    for (int i = 1; i <= n; i ++)
        for (int j = 1; j <= n; j ++)
            f[i][j] = f[i - 1][j] + f[i][j - 1];
    f[0][1] = 0;
}

int main() {
    // freopen("try.out", "w", stdout);
    cin >> n;
    work();
    for (int d = 2, val = 1; d <= n * 2; d ++) {
        for (int x = min(n, d - 1); x >= max(d - n, 1); x --) {
            int y = d - x; 
            a[x][y] = val; 
            if (x != max(d - n, 1)) val += f[x - 1][y];
        }
        int t = a[min(n, d - 1)][d - min(n, d - 1)];
        for (int x = min(n, d - 1); x >= max(d - n, 1); x --)
            a[x][d - x] -= t;
    }
    for (int i = 1; i <= n; i ++, cout << endl)
        for (int j = 1; j <= n; j ++) cout << a[i][j] << ' ';
    return 0;
}
```

---

### 题解 6：题解：AT_arc214_d [ARC214D] Distinct Sum Grid Path

- 作者：AxDea（UID 223884）
- 发布时间：2026-02-13 10:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hw5ynwpv

## [D - Distinct Sum Grid Path](https://atcoder.jp/contests/arc214/tasks/arc214_d)

其实爆搜就可以。

猜想路径总和可以覆盖值 $0, 1, 2, \cdots , {2N - 2\choose N - 1} - 1$，尝试构造。

通过 `dfs` 枚举路径，用 $N$ 元组 $(r_1, r_2, \cdots ,r_{n - 1}, r_N = N)$ 表示路径，$r_i$ 表示所有在第 $i$ 行的路径的格子中最大的列数，打个比方（下面的图中 $1$ 表示一个路径经过的格子）：
$$
\begin{matrix}
1 & 1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 & 0 \\
0 & 1 & 1 & 0 & 0 \\
0 & 0 & 1 & 1 & 1 \\
0 & 0 & 0 & 0 & 1 \\
\end{matrix}
$$
这条路径就能表示为 $(r_1 = 2, r_2 = 2, r_3 = 3, r_4 = 5, r_5 = 5)$。

我们以 $(1, 1, 1, \cdots, 1, N)$ 开始构造，将这条路径上的值都归为 $0$，我们按照如下方法进行 `dfs`：

```cpp
void dfs(int st, int d) {
	if (d == n) {
        // do something
		return ;
	}
	forn (i, st, n) {
		r[d] = i;
		dfs(i, d + 1);
	}
}
dfs(1, 1);

```

我们记 `dfs` 枚举的第 $x$ 条路径，这条路径上所有格子中的数字和 $S(x) = x - 1$。

这样，可以发现，除了第一条路径，对于后面的路径上的所有格子，只有两种情况（假设这条路径之前枚举的所有路径中的所有格子都填上了数字）：

- 所有格子已经填上数字。
- 存在一个格子没有填上数字。

那么对于第二种情况，我们就可以轻松的计算出那个没填上数字的格子中的数字。

经过测试，虽然我们只进行了 $N^2$ 次赋值，但是这样做最后就能得到正确结果，我们尝试证明对于所有第一种情况的路径 $X$，我们通过这样的构造最后得到了 $S(X) = X - 1$。

现在考虑任意一条**第一种情况**的路径 $X$（即 $X$ 上的格子全部已填）。设 $X_1$ 是 $X$ 之前**最近**的第二种情况路径，$X_2$ 是 $X$ 之后**最近**的第二种情况路径（若 $X$ 本身是第一种情况，则 $X_1 < X < X_2$）。

尝试归纳，设 $\forall x \le X_1, s.t.S(x) = x - 1$。设 $X_1$ 新填的格子中的数字为 $u$，那么 $\exist X_1', s.t.S(X_1) = u + S(X_1')$，不难发现 $S(X) = u + S(X_1'+ X - X_1) = u + X_1' + X - X_1 - 1 = X - 1$，所以证毕。

与 `checker` 复杂度同阶。

```cpp
int n, ans[N][N], r[N], num;
void dfs(int st, int d) {
	if (d == n) {
		int ix = 0, jx = 0, sum = 0;
		forn (i, 1, n) {
			forn (j, r[i - 1], r[i]) {
				if (ans[i][j] != -1) sum += ans[i][j];
				else ix = i, jx = j;
			}
		}
		ans[ix][jx] = num - sum;
		num ++ ;
		return ;
	}
	forn (i, st, n) {
		r[d] = i;
		dfs(i, d + 1);
	}
}
inline void solve() {
	cin >> n;
	forn (i, 1, n) forn (j, 1, n) ans[i][j] = -1;
	forn (i, 1, n) ans[i][1] = ans[n][i] = 0;
	r[0] = 1, r[n] = n;
	dfs(1, 1);
	forn (i, 1, n) forn (j, 1, n) cout << ans[i][j] << " \n"[j == n];
}
```

---

### 题解 7：题解：AT_arc214_d [ARC214D] Distinct Sum Grid Path

- 作者：烟雨行（UID 1170113）
- 发布时间：2026-02-11 10:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0w99zi6r

题外话：竟然场切了。

很好的构造题。

我们看到这道题，发现如果无脑用 $2$ 的幂次，那么会超出 $6\times 10^6$ 这个范围限制。

我们想，可不可以让 $0$ 到 $ \binom{2N-2}{N-1} - 1$ 这 $ \binom{2N-2}{N-1} $ 个数都被取到一遍。

那么，我们就要维护一个序列递增的关系，首先，我们让分数最小的路径为先走完第一行，然后再往下走；分数最大的路径为先走完第一列，然后再往右走。

那么我们就确定了第 $1$ 行与第 $n$ 列一定全为 $0$。

我们对于第 $i$ 列，维护其在这一列取值的上下界 $l$ 和 $r$。$l$ 表示走到目前处理的这一格的最小分数，$r$ 表示走到目前处理的这一格的最大分数。

我们只需把这个权值的上下界一直维护转移这个区间，把每个格子的权值设为到这个格子的分数下界，与到这个格子右边的分数上界作差，就是其分数。

可以证明，这种做法会把 $0$ 到 $ \binom{2N-2}{N-1} - 1$ 全部取一遍，不重不漏。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n, num[25][25], l[25], r[25];
signed main() {
	ios_base::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >> n;
	if (n == 2) {
		cout << "0 0\n1 1";
		return 0;
	}
	for (int i = 2; i <= n; i ++) {
		for (int j = 1; j < n; j ++) {
			int w = r[j + 1] - l[j] + 1;
			num[i][j] = w;
			l[j] += w;
			r[j] += w;
			r[j + 1] = r[j];
		}
		num[i][n] = 0;
	}
	for (int i = 1; i <= n; i ++) {
		for (int j = 1; j <= n; j ++) {
			cout << num[i][j] << " ";
		}
		cout << "\n";
	}
	return 0;
}
```

---

### 题解 8：题解：AT_arc214_d [ARC214D] Distinct Sum Grid Path

- 作者：include13_fAKe（UID 490484）
- 发布时间：2026-02-10 13:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vxtxrya5

# D - Distinct Sum Grid Path

建议难度：蓝

[洛谷 Link](https://www.luogu.com.cn/problem/AT_arc214_d)、[AtCoder Link](https://atcoder.jp/contests/arc214/tasks/arc214_d)。

场上一直在想同一 $i+j$ 的点位放 $2^k$ 的情况。显然行不通。官方题解说的那种错误自己倒是没有想到。

感觉整体思路是把官方题解倒着说了一遍。

震惊世界的观察：**可以实现所有的路径的和的集合为连续自然数**。

以下 $final_{i,j}$ 代表位置 $(i,j)$ 所填的数。定义 $[x,y]+k=[x+k,y+k]$。

和本场的 A 对比，每一个 $(x,y),(x+1,y-1)$ 的对的数都必须不同。为了最小化答案，我们令 $final_{1,1}=0,final_{1,2}=0,final_{2,1}=1$。

容易发现，$(1,1)$ 点结束的路径的和的集合为 $[0,0]$。（这里不需要满足数学上集合 $l<r$ 的要求）$(1,2)$ 点的集合为 $[0,0]$，而 $(2,1)$ 点的集合为 $[1,1]$。

接下来走到 $(2,2)$ 的集合为 $([0,0]\bigcup [1,1])+final_{2,2}$，而 $(1,3)$ 的集合为 $[0,0]+final_{1,3}$。我们令 $final_{1,3}=0$，则 $(1,3)$ 的集合只能是 $[0,0]$，同时，$(2,2)$ 的集合最小值就是 $1$ 了，所以 $final_{2,2}=1$，$(2,2)$ 的集合为 $[1,2]$。所以 $(3,1)$ 的集合为 $[3,3]$，则 $final_{3,1}=2$。

总结一下，$i+j\le n+1$ 时，最上面一行的集合为 $[0,0]$。下面的各个集合的最小数**都是 $i+j$ 相同的上面那个集合的最大数 $+1$。**


然后我们会发现这样构造出来的东西，$final_{i,j}=final_{i,j-1}+final_{i-1,j}-\binom {n-2}{i+j-n-2}$。$i=0$ 时 $final_{i,j}=0$，$i\ne 0,j=0$ 时，$final_{i,j}=2^{i-1}$。

如果减去最后的组合数 $n=13$ 就会跑不过去。

:::success[代码]

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
} 
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
}
int n;
int include13[20][20];
int include13_fAKe[20][20];
int f[20][20];
#undef int
int main(){
	#define int long long
	n=read();
	for(int i=0;i<=n;i++){
		for(int j=0;j<=n;j++){
			if(i==0||j==0)	include13_fAKe[i][j]=1;
			else	include13_fAKe[i][j]=include13_fAKe[i-1][j]+include13_fAKe[i][j-1];
//			cout<<'#'<<i<<' '<<j<<' '<<include13_fAKe[i][j]<<endl;
		}
	}
	include13[2][1]=1;
	for(int i=2;i<=n;i++){
		if(i>=3)	include13[i][1]=include13[i-1][1]*2;
		for(int j=2;j<=n;j++){
			include13[i][j]=include13[i-1][j]+include13[i][j-1];
			if(i+j>n+1)	include13[i][j]-=include13_fAKe[n-2][i+j-n-2],f[i][j]=include13_fAKe[n-2][i+j-n-2];
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			write1(include13[i][j]);
		}
		putchar('\n');
	}
	putchar('\n');
//	cout<<"谭总的世界-090"<<endl; 
//	for(int i=1;i<=n;i++){
//		for(int j=1;j<=n;j++){
//			cout<<f[i][j]<<' ';
//		}
//		cout<<endl;
//	}
//	cout<<endl;
	return 0;
}//一定要挽回罗琪钧的遗憾啊，一定会挽回罗琪钧的遗憾的！ 
```


:::

---

