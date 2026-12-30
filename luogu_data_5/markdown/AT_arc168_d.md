# AT_arc168_d [ARC168D] Maximize Update

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 区间 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc168_d

## 题目描述

有 $N$ 个格子横向排列，从左到右依次编号为 $1$ 到 $N$。最开始，所有格子都是白色。

你可以以**任意顺序、任意次数**进行以下 $M$ 种操作：

- 第 $i$ 种操作：将第 $L_i$ 个格子到第 $R_i$ 个格子涂成黑色。

请你求出能够改变格子状态的操作次数的最大值。注意，如果某次操作使得至少有一个格子的颜色发生了变化，则认为该操作改变了格子的状态。

## 输入格式

输入按以下格式从标准输入给出。

> $N$ $M$\
> $L_1$ $R_1$\
> $L_2$ $R_2$\
> $\vdots$\
> $L_M$ $R_M$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3 3
1 3
1 1
3 3
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
4 3
1 2
3 4
1 4
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
5 5
4 5
1 1
2 4
1 2
2 5
```

### 样例输出 #3

```text
4
```

### 样例输入 #4

```text
20 15
2 4
16 19
7 13
1 15
3 18
10 11
1 10
1 7
14 16
1 16
2 17
1 17
12 14
3 17
4 10
```

### 样例输出 #4

```text
11
```

## 提示

### 限制条件

- $1 \leq N \leq 500$
- $1 \leq M \leq \frac{N(N+1)}{2}$
- $1 \leq L_i \leq R_i \leq N$
- $(L_i, R_i) \neq (L_j, R_j)$（$i \neq j$）
- 输入的所有值均为整数。

### 样例解释 1

如下操作可以使格子的状态发生变化的操作次数为 $3$ 次。
- 执行第 $2$ 种操作。第 $1$ 个格子被新涂成黑色。
- 执行第 $3$ 种操作。第 $3$ 个格子被新涂成黑色。
- 执行第 $1$ 种操作。第 $2$ 个格子被新涂成黑色。

由 ChatGPT 4.1 翻译

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：OldDriverTree（UID 681036）
- 发布时间：2023-11-29 22:33
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/3zsoywm0

# Solution

看到数据范围 $1\le N\le 500$，多半就是区间 DP 了。

设 $f_{l,r}$ 表示考虑只用 $l\le L\le R\le r$ 的操作，最多能操作多少次。

再预处理 $g_{l,r,i}$ 表示能否用 $l\le L\le R\le r$ 的操作对方格 $i$ 涂色，输入 $m$ 次操作时先把区间内的 $g_{L,R,i}$ 设为 $\texttt{true}$，输入完再枚举区间，$g_{l,r,i}=g_{l+1,r,i}\vee g_{l,r-1,i}$ 即可。

枚举最后涂色的方格，$f_{l,r}=\max\limits_{i=l}^r f_{l,i-1}+f_{i+1,r}+g_{l,r,i}$。

时间复杂度为 $O(N^3+nm)$。

# Code
```c++
#include<bits/stdc++.h>
using namespace std;
const int N=502;
bool g[N][N][N];
int n,m,f[N][N];

int main()
{
	scanf("%d%d",&n,&m);
	while (m--) {
		int l,r;
		scanf("%d%d",&l,&r);
		for (int i=l;i<=r;i++)
		g[l][r][i]=true;
	}
	for (int len=2;len<=n;len++)
		for (int l=1,r=len;r<=n;l++,r++)
			for (int i=l;i<=r;i++) {
				g[l][r][i]|=g[l+1][r][i];
				g[l][r][i]|=g[l][r-1][i];
			}
	for (int len=1;len<=n;len++)
		for (int l=1,r=len;r<=n;l++,r++)
			for (int i=l;i<=r;i++)
				f[l][r]=max(f[l][r],f[l][i-1]+f[i+1][r]+g[l][r][i]);
	
	printf("%d",f[1][n]);
	return 0;
}
```

---

### 题解 2：ARC168D 诈骗水题

- 作者：EyanDZ（UID 121995）
- 发布时间：2023-11-30 16:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ew1j6h0u

[12. [ARC168D] Maximize Update](https://www.luogu.com.cn/problem/AT_arc168_d)

可能区间 DP 在国外是高科技吧。

考虑到这个操作是在区间涂颜色，再观察一下 $n\le 500$，再观察一下发现操作数量很少，于是考虑区间 DP（喜）。这类顺序影响性的问题显然都是可以区间 DP 解决的。

设 $f[l][r]$ 为区间 $[l,r]$ 已经被涂完颜色的最多操作次数，尝试转移。

显然可以枚举两个子区间转移；但是还不够，我们发现还要枚举一个中间空位，选择某个能够跨过中间空位的区间。显然，后者可以通过前缀和优化。

于是这个题就做完了，比第三题要简单好多。唉，这种题还是要看一眼的。

```cpp
#include<bits/stdc++.h>
#define fo(i,a,b) for(I i(a),_ed(b);i<=_ed;++i)
using namespace std;using I=int;using LL=long long;using V=void;
const I N=505;
I n,m,l,r,c[N][N],f[N][N];
#define y1 SMT0x400
I ss(I x1,I y1,I x2,I y2){--x1;--y1;
	return c[x2][y2]+c[x1][y1]-c[x2][y1]-c[x1][y2]>0;}
I main(){ios::sync_with_stdio(0);cin.tie(0);
	cin>>n>>m;
	while(m--)cin>>l>>r,++c[l][r];
	fo(i,1,n)fo(j,1,n)c[i][j]+=c[i][j-1];
	fo(i,1,n)fo(j,1,n)c[i][j]+=c[i-1][j];
	fo(len,1,n)for(I l=1,r=len;r<=n;++l,++r){I&nw=f[l][r];
		fo(k,l,r-1)nw=max(nw,f[l][k]+f[k+1][r]);
		fo(k,l,r)nw=max(nw,f[l][k-1]+f[k+1][r]+ss(l,k,k,r));}
	printf("%d\n",f[1][n]);
	return 0;}
```

---

### 题解 3：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：TuanTuan_Cat（UID 1304731）
- 发布时间：2026-12-07 12:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rrxcviz5

题目：AT_arc168_d [ARC168D] Maximize Update\
预估难度：上位绿~下位青

校内 DP 训练倒数第二题。

# 思路
看到是将区间染色的问题，想到区间 DP。

令 $dp_{i_j}$ 表示将 $i \sim j$ 的格子染色的最大的次数，$p_{i, j, k}$ 表示在 $i \sim j$ 的区间内，是否存在一种**方案**，可以使得 $k$ 被染色；$Q_{i, j}$ 表示是否存在一种**操作（而不是一种方案）**，使得第 $i \sim j$ 的格子**刚好都被染色**。

$Q$ 数组可以在输入时完成处理，将所有的 $Q_{L_i, R_i}$ 赋值为 `true` 即可。

预处理数组 $p_{i, j, k}$。

$$
p_{i, j, k} = q_{i, j} \vee p_{i+1, j, k} \vee p_{i, j-1, k}
$$

我们可以考虑把一个区间分割为两个子区间，通过左区间的答案加上右区间的答案再加上跨越两个区间的答案得到正确答案。

于是，$dp$ 数组的转移方程如下：

$$
dp_{i, j} = \max_{c=i}^j(dp_{i, c-1}+dp_{c+1, j}+p_{i, j, k})
$$

输出 $dp_{1, n}$ 即可。

# 复杂度
- 时间复杂度为 $O(N^3)$，足以通过本题；
- 空间复杂度为 $O(N^3)$，占用空间最大的 $p$ 数组最大需要 $\dfrac{500^3}{1048576} \approx 120 \text{MB}$，本题空间限制为 $1 \text{GB}$，空间充足。

# 代码
[AC 记录，最大用时 $65 \text{ms}$，最大内存 $67.44 \text{MB}$](https://atcoder.jp/contests/arc168/submissions/81343477)
:::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,l,r,dp[507][507];
bool q[507][507],p[507][507][507];
int main(){
    scanf("%d %d",&n,&m);
    for(int i=1;i<=m;i++){
        scanf("%d %d",&l,&r);
        q[l][r]=true;  // 标记 q 数组
    }
    for(int len=1;len<=n;len++){
        for(int i=1,j=len;j<=n;i++,j++){
            if(!q[i][j]){
                for(int k=i;k<=j;k++){
                    p[i][j][k]=p[i+1][j][k] || p[i][j-1][k];   // q[i][j] 为 false 的情况
                }
                continue;
            }
            for(int k=i;k<=j;k++) p[i][j][k]=true;  // q[i][j] 为 true 的情况，可以直接将 p[i][j] 赋值为 true
        }
    }
    for(int len=1;len<=n;len++){
        for(int l=1,r=len;r<=n;l++,r++){
            for(int i=l;i<=r;i++){
                dp[l][r]=max(dp[l][r],
                    dp[l][i-1]+dp[i+1][r]+p[l][r][i]
                );  // 区间 DP 转移状态
            }
        }
    }
    printf("%d",dp[1][n]);
    return 0;
}
```
:::

---

### 题解 4：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：IcyDragon（UID 1178907）
- 发布时间：2026-04-18 23:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fgt0zjjy

## 思路

区间 DP。

预处理一个 $f_{i,j,k}$，表示是否可以通过一种在区间 $[l,r]$ 内的方案将 $k$ 涂黑。

$$
f_{i,j,k} = f_{i+1,j,k} \operatorname{or} f_{i,j-1,k}
$$

接着，设 $dp_{i,j}$ 表示只使用在区间 $[i,j]$ 内的操作，最多可以操作几次。

转移方程：

$$
dp_{i,j} = \displaystyle\max_{k=i}^j dp_{i,k-1} + f_{i,j,k} + dp_{k+1,j}
$$

最后答案为 $dp_{1,n}$。

## 代码

```cpp
#include<iostream>
#include<algorithm>
using namespace std;

int dp[510][510];
bool f[510][510][510];

int main(){
	int n,m,l,r;
	cin>>n>>m;
	for(int i = 1; i <= m; i++){
		cin>>l>>r;
		for(int j = l; j <= r; j++){
			f[l][r][j] = 1;
		}
	}
	for(int d = 2; d <= n; d++){
		for(int l = 1; l+d-1 <= n; l++){
			int r = l+d-1;
			for(int k = l; k <= r; k++){
				f[l][r][k] |= f[l+1][r][k] | f[l][r-1][k];
			}
		}
	}
	for(int d = 1; d <= n; d++){
		for(int l = 1; l+d-1 <= n; l++){
			int r = l+d-1;
			for(int k = l; k <= r; k++){
				dp[l][r] = max(dp[l][r],dp[l][k-1]+f[l][r][k]+dp[k+1][r]);
			}
		}
	}
	cout<<dp[1][n];
	return 0;
}
```

---

### 题解 5：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：int4399（UID 977901）
- 发布时间：2026-03-28 10:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0n523s5g

我们转化一下题意：第 $i$ 次操作有颜色 $i$，每次操作给  $[l_i,r_i]$ 覆盖为颜色 $i$，求最后颜色种类数。

设 $f_{l,r}$ 表示 $[l,r]$ 的答案，我们枚举一个中间点 $x$，要求 $x$ 被最先覆盖，也就是其他颜色都在该点颜色上面。

那么转移就是 $f_{l,r}=\min\limits_{x=l}^r f_{l,x-1}+f_{x+1,r}+1$ 的。复杂度 $O(n^3)$。

---

### 题解 6：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：Fjionzy（UID 708963）
- 发布时间：2024-07-25 20:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s4vp3dct

## [[ARC168D] Maximize Update ](https://www.luogu.com.cn/problem/AT_arc168_d)

区间 $\text{DP}$。

设状态：$f_{i,j}$ 表示只用满足 $i \le l < r \le j$ 的操作的最大次数。

预处理 $g_{l,r,i}$ 表示能否通过满足 $i \le l < r \le j$ 的操作覆盖第 $i$ 个点。

再 $\text{DP}$，状态转移为：
$$f_{l,r}=\max_{i=l}^{r} f_{l,i-1}+f_{i+1,r}+g_{l,r,i}$$
有点抽象，再加以解释：其实就是在一段区间中找到一个断点（也就是进行操作时必要的白点） $i$ 将此节点分割为两部分，然后递推左右两个部分，只考虑 $i$，要加上是否有操作能够包含这个区间。

最终的 $f_{1,n}$ 即为正解。

接下来是代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m;
long long l,r;
long long g[505][505][505],f[1005][1005];
int main(){
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		cin>>l>>r;
		for(int i=l;i<=r;i++)
			g[l][r][i]=1;//在操作区间内的肯定满足
	}
	for(int len=2;len<=n;len++)
		for(int l=1,r=len;r<=n;l++,r++)
			for(int i=l;i<=r;i++)
				g[l][r][i]|=g[l+1][r][i]|g[l][r-1][i];
	for(int len=1;len<=n;len++)
		for(int l=1,r=len;r<=n;l++,r++)
			for(int i=l;i<=r;i++)
				f[l][r]=max(f[l][r],f[l][i-1]+f[i+1][r]+g[l][r][i]);//DP
	cout<<f[1][n];
	return 0;
} 
```

---

### 题解 7：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：pbcoding（UID 1210725）
- 发布时间：2026-12-07 17:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0ilms0es

## 题目大意

从 $m$ 次操作中**选一些**操作以**任意顺序**执行，求每次执行能改变**至少一个**格子状态的操作次数**最多**有多少次。

## 分析过程

直接做可能比较困难，可以先预处理数组 $g_{i,j,k}$ 表示在 $i\sim j$ 的范围内 $k$ 能不能被涂色，转移式就出了。

$$
\begin{cases}
g_{l,r,i} = g_{l+1,r,i} \vee g_{l,r-1,i}\\
dp_{l,r} = \max_{i=l}^r dp_{l,i-1}+dp_{i+1,r}+g_{l,r,i}
\end{cases}
$$

初始化对于每个区间里的每个点的对应 $g$ 设为 $\tt true$ 即可，时间复杂度为 $O(n^3)$。

```cpp
#include<iostream>
using namespace std;
const int maxn=502;
int n, m, l, r, dp[maxn][maxn];
bool g[maxn][maxn][maxn];
int main(){
	ios::sync_with_stdio(false);cin.tie(0);
	cin >> n >> m;
	for(int i=1;i<=m;i++){
		cin >> l >> r;
		for(int j=l;j<=r;j++) g[l][r][j] = true;
	}
	for(int len=2;len<=n;len++) for(int l=1;l+len-1<=n;l++) for(int i=l;i<=l+len-1;i++)	g[l][l+len-1][i] = g[l][l+len-1][i]||g[l+1][l+len-1][i]||g[l][l+len-2][i];
	for(int len=1;len<=n;len++) for(int l=1;l+len-1<=n;l++) for(int i=l;i<=l+len-1;i++) dp[l][l+len-1] = max(dp[l][l+len-1], dp[l][i-1]+dp[i+1][l+len-1]+g[l][l+len-1][i]);
	cout << dp[1][n];
	return 0;
}
```

---

### 题解 8：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：Chamson（UID 1382263）
- 发布时间：2026-12-05 16:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3efnxfck

为啥这几周全是 DP 专题？ 

区间 DP 专题中的倒数第 2 题。

[题目传送门](https://www.luogu.com.cn/problem/AT_arc168_d)

## 思路

发现直接做可能不好做。考虑从后往前分析。

一个操作有效，当且仅当里面存在某个点 $k$，并且这是正向流程中第一次将 $k$ 涂黑。

既然这个操作是最后一个在 $k$ 上的有效操作，那么后续操作不会再对 $k$ 产生贡献。对于区间 $[i, j]$，它被 $k$ 分隔成了两个区间，分别是 $[i, k - 1]$ 和 $[k + 1, j]$。

那接下来就很简单了。设 $f_{i,j}$ 表示只在 $[i, j]$ 这个区间操作，能取到的最多有效操作数量。我们还需要定义一个 bool 数组 $\mathrm{can}_{i,j,k}$，表示是否存在输入区间 $[l, r]$ 满足 $i\le l\le k\le r\le j$。那么状态转移方程如下：

$$\mathrm{can}_{i,j,k} \mid= \mathrm{can}_{i+1,j,k} \mid \mathrm{can}_{i,j-1,k}$$

$$f_{i,j}=\max_{i\le k\le j}\big(f_{i,k-1}+f_{k+1,j}+\mathrm{can}_{i,j,k}\big)$$

时间复杂度 $O(n^3)$。

## 代码

```cpp line-numbers
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 5e2 + 5;
int n, m;
bool can[N][N][N];
int f[N][N];

signed main() {
    ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);

    cin >> n >> m;
    for (int i = 1; i <= m; i++) {
        int l, r; cin >> l >> r;
        for (int k = l; k <= r; k++) can[l][r][k] = 1;
    }
    for (int len = 1; len <= n; len++) {
        for (int i = 1; i <= n - len + 1; i++) {
            int j = i + len - 1;
            for (int k = i; k <= j; k++) {
                can[i][j][k] |= can[i + 1][j][k] | can[i][j - 1][k];
                f[i][j] = max(f[i][j], f[i][k - 1] + f[k + 1][j] + can[i][j][k]); 
            }
        }
    }
    cout << f[1][n] << '\n';
    return 0;
}
```

---

### 题解 9：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：正负君（UID 389884）
- 发布时间：2026-03-28 11:33
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/z95y9feb

比较套路的区间 DP，枚举断点。

## 思路

令 $f_{l,r}$ 为仅将 $[l,r]$ 染色的最大次数，设 $g_{l,r,k}$ 为在 $[l,r]$ 内是否存在一种方案使得 $k$ 被染色。

先预处理 $g_{l,r,k}$

$$g_{l,r,k}=g_{l+1,r,k}\vee g_{l,r-1,k}$$

转移方程如下

$$f_{l,r}=\max_{k=l}^{r}(f_{l,k-1}+g_{l,r,k}+f_{k+1,r})$$

$f_{1,n}$ 即为答案。

## 代码

```cpp
#include<iostream>
using namespace std;
const int N=502;
int n,m,f[N][N];
bool g[N][N][N];
int main()
{
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  cin>>n>>m;
  for(int i=1,l,r; i<=m; ++i)
  {
    cin>>l>>r;
    for(int k=l; k<=r; k++)g[l][r][k]=true;
  }
  for(int len=2; len<=n; ++len)for(int l=1,r=len; r<=n; ++l,++r)for(int k=l; k<=r; ++k)g[l][r][k]|=g[l+1][r][k]|g[l][r-1][k];
  for(int len=1; len<=n; ++len)for(int l=1,r=len; r<=n; ++l,++r)for(int k=l; k<=r; ++k)f[l][r]=max(f[l][r],f[l][k-1]+f[k+1][r]+g[l][r][k]);
  cout<<f[1][n]<<'\n';
  return 0;
}
```

---

### 题解 10：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：wangyishan（UID 612044）
- 发布时间：2025-11-08 16:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dn9fwq8c

观察到 $n\leq 500$，考虑区间 DP。设 $f_{l,r}$ 为区间 $[l,r]$ 的答案，考虑最后一个选的覆盖了哪个白点，利用二维前缀和判断有无覆盖白点情况即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m;
struct node{
	int l,r;
}a[500050];
int f[505][505],s[505][505];
bool is(int xx1,int yy1,int xx2,int yy2){
	return s[xx1-1][yy1-1]+s[xx2][yy2]-s[xx1-1][yy2]-s[xx2][yy1-1]>0; 
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		cin>>a[i].l>>a[i].r;
		s[a[i].l][a[i].r]++;
	}
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			s[i][j]+=s[i-1][j];
		for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			s[i][j]+=s[i][j-1];
	for(int len=1;len<=n;len++){
		for(int l=1,r=l+len-1;r<=n;l++,r++){
			for(int k=l;k<=r;k++){
				f[l][r]=max({f[l][r],f[l][k-1]+f[k+1][r]+is(l,k,k,r),f[l][k]+f[k+1][r]});
			}
		} 
	} 
	cout<<f[1][n]<<endl;
	return 0;
}
```

---

### 题解 11：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：Qfaiser（UID 1112689）
- 发布时间：2024-11-28 21:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r6f7w4n0

## soltion

典型的区间动态规划，那么我们设 $f_{i, j}$ 为 $i$ 到 $j$ 区间的最大操作次数。

套路的想，对于当前区间，我们分成两个子区间，通过两个子区间的答案以及跨过两区间的答案推出大区间的答案。对于本题，设 $g_{i, j, k}$ 表示 $i$ 到 $j$ 区间是否有一种方案可以覆盖 $k$，枚举 $k$，答案即 $\max(f_{i, j}, f_{i, k-1}+f_{k+1, j}+g_{i, j, k})$ 的最大值。

现在问题转化成如何处理 $g$，我们考虑，如果 $g_{i, j, k}$ 为 $1$，则 $g_{i+1, j, k}$ 和 $g_{i, j-1, k}$ 都为 $1$，那我们逆过来，这两个区间只要有一个为 $1$ 那 $g_{i, j, k}$ 就为 $1$，由此得到了 $g$ 数组的转移，这也是个区间 dp，对于初始化，在 $g$ 输入时处理即可。

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
int n, m, g[505][505][505], f[505][505], l, r;
int main () {
	cin >> n >> m;
	while (m--&&cin >> l >> r)
		for (int j=l; j<=r; ++j)
			g[l][r][j]=1;
	for (int len=1; len<=n; ++len)
		for (int i=1, j=i+len-1; i+len-1<=n; ++i, ++j)
			for (int k=i; k<=j; ++k)
				g[i][j][k]|=(g[i+1][j][k]|g[i][j-1][k]);
	for (int len=1; len<=n; ++len)
		for (int i=1, j=i+len-1; i+len-1<=n; ++i, ++j)
			for (int k=i; k<=j; ++k)
				f[i][j]=max(f[i][j], f[i][k-1]+f[k+1][j]+g[i][j][k]);
	cout << f[1][n];
	return 0;
}
```

---

### 题解 12：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：Monotonic_Deque（UID 1784593）
- 发布时间：2026-09-19 08:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/92a54o44

区间 DP。

考虑记 $f_{l,r}$ 表示涂 $[l,r]$ 的最大次数，则可以写出一个转移式：

$$
f_{l,r}=\max_{k=l}^r(f_{l,k-1}+f_{k+1,r}+g_{l,r,k})
$$

其中 $g_{l,r,k}$ 表示能否使用完全包含在 $[l,r]$ 的操作将 $i$ 涂色。$g$ 的转移式：

$$
g_{l,r,k}=g_{l,r,k}\lor g_{l+1,r,k} \lor g_{l,r-1,k}
$$

初始状态是对于所有给定的区间 $[L_i,R_i]$，有 $\forall k\in[L_i,R_i],\ g_{L_i,R_i,k}=1$。

复杂度 $\Theta(n^3+nm)$。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
int g[505][505][505], f[505][505];
int main() {
    cin.tie(0)->sync_with_stdio(0);
    int n, m; cin >> n >> m;
    for(int x = 1, l, r; x <= m && cin >> l >> r; x++)
        for(int i = l; i <= r; i++) g[l][r][i] = 1;
    for(int len = 2; len <= n; len++)
        for(int l = 1, r = len; r <= n; l++, r++)
            for(int i = l; i <= r; i++)
                g[l][r][i] |= g[l + 1][r][i] | g[l][r - 1][i];
    for(int len = 1; len <= n; len++)
        for(int l = 1, r = len; r <= n; l++, r++)
            for(int k = l; k <= r; k++)
                f[l][r] = max(f[l][r], f[l][k - 1] + f[k + 1][r] + g[l][r][k]);
    cout << f[1][n] << "\n";
    return 0;
}
```
:::

---

### 题解 13：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：wangyibo201026（UID 363006）
- 发布时间：2026-03-25 15:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/an0a1uca

感觉比 C 要简单一些，可能是我组合计数不太行。

区间覆盖类问题考察区间 DP，设 $f_{i, j}$ 为统计完区间 $[i, j]$ 的答案后，最大可能的答案是多少。

那么转移形如以下两种：

- 将区间劈成两半。
- 选择一个空位置让一个区间得到贡献，为了保证 $[i, j]$ 外的部分不受影响，则需要有一个区间在 $[i, j]$ 里并且经过这个空位置，用二维前缀和即可。

没有特别的情况了，直接实现就是 $O(n^3)$ 的。

---

### 题解 14：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：one_last_kiss（UID 675125）
- 发布时间：2025-10-28 15:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4ez9ojna

[**[ARC168D] Maximize Update**](https://www.luogu.com.cn/problem/AT_arc168_d)

数据范围 $n \le 500$，很明显可以看出是区间 dp。

令 $dp_{l,r}$ 为把 $l$ 到 $r$ 的格子涂成黑色的改变状态的次数最大值。

转移时，我们枚举 $l$ 到 $r$ 之间的白色格子断点 $k$，即方程为 $dp_{l,r} = dp_{l,k-1}+dp_{k,r}+w_{l,r,k}$。

$w_{l,r,k}$ 即为包含 $k$ 且操作在 $l$ 到 $r$ 之间是否可行，类似于区间 dp，用 $w_{l+1,r,k}$ 和 $w_{l,r-1,k}$ 逐步往外扩展 $w_{l,r,k}$ 即可求出。

---

### 题解 15：[ARC168D] Maximize Update

- 作者：_H17_（UID 743014）
- 发布时间：2025-08-09 14:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/han3ia5r

## 题目分析

注意到数据范围是 $N\le 500$，做法大约 $O(N^3)$。

由于有区间，考虑区间 DP。

状态：$f_{i,j}$ 表示 $i\sim j$ 这一段尽可能填的答案（不能超出 $[i,j]$ 的范围）。

转移：考虑到 $[i,j]$ 中最后一个被填的数，这个数把 $[i,j]$ 分成了 $[i,k-1],[k+1,j]$（如果存在的话）。所以是 $f_{i,j}=\max\limits_{k=i}^{j}f_{i,k-1}\times[i\le k-1]+f_{k+1,j}\times[k+1\le j]+\operatorname{isseg}(i,j,k)$。如果有一个染色的段恰好是 $[i,j]$，那答案至少是 $1$。

$\operatorname{isseg}(l,r,v)$ 表示是否有一个区间被 $[l,r]$ 包含，且这个区间包含 $v$。这个同样区间 DP 预处理即可。

## 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int N=501,Inf=0x3f3f3f3f;
int n,m,f[N][N];
map<pair<int,int>,bool>mp;
bool exist[N][N][N];
int main(){
	cin>>n>>m;
	for(int i=1,l,r;i<=m;i++){
		cin>>l>>r;
        mp[{l,r}]=1;
        for(int k=l;k<=r;k++)
            exist[k][l][r]=1;
	}
    for(int k=1;k<=n;k++)
        for(int len=2;len<=n;len++){
            for(int i=1,j;i<=n-len+1;i++){
                j=i+len-1;
                exist[k][i][j]|=(exist[k][i][j-1]|exist[k][i+1][j]);
            }
        }
	for(int i=1;i<=n;i++)
		f[i][i]=exist[i][i][i];
	for(int len=2;len<=n;len++){
		for(int i=1,j;i<=n-len+1;i++){
			j=i+len-1;
            f[i][j]=mp.count({i,j});
            f[i][j]=max(f[i][j],f[i+1][j]+exist[i][i][j]),
            f[i][j]=max(f[i][j],f[i][j-1]+exist[j][i][j]);
			for(int k=i+1;k<j;k++){
				f[i][j]=max(f[i][j],f[i][k-1]+f[k+1][j]+exist[k][i][j]);
			}
		}
	}/*
	for(int i=1;i<=n;i++)
		for(int j=i;j<=n;j++)
			cout<<f[i][j]<<" \n"[j==n];*/
	cout<<f[1][n];
	return 0;
}
```

---

### 题解 16：solution - AT_arc168_d

- 作者：littlebug（UID 541634）
- 发布时间：2025-04-07 17:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v6hhtz1u

这有蓝？这有蓝？这有蓝？这有蓝？这有蓝？这有蓝？这有蓝？这有蓝？这有蓝？这有蓝？这有蓝？这有蓝？

## Solution

显然是区间 dp。

设 $f_{l,r}$ 为涂黑区间 $[l,r]$ 的最大操作次数。

首先显然可以切成两半转移。然后第二种情况，考虑**只有** $[l,r]$ 这段区间能产生的贡献，可以枚举一个断点 $i$，然后 $i$ 左右两边分别单独做，对于 $i$ 看看有没有 $\subseteq [l,r]$ 且包含 $i$ 的区间，如果有则操作次数 $+1$ 即可。

至于有没有 $\subseteq [l,r]$ 且包含 $i$ 的区间，可以看成是左端点为 $[l,i]$，右端点 $\le r$ 的区间，于是可以想到统计对于每个 $l,i$，其能到达的 $r$ 的最小值，显然这个也可以直接 dp 出来。设 $g_{l,i}$ 为左端点为 $[l,i]$ 中的一个，区间包含 $i$ 所能达到的 $r$ 的最小值，类似于一个后缀最小值转移即可。

时间复杂度 $O(n^2 \log m) - O(n^3)$，精细实现好像可以把 $\log m$ 去掉，不过没什么必要。

## Code

```cpp
int n,m,f[N][N],g[N][N];
vector <int> a[N];

signed main()
{
	read(n,m); {int l,r; rep(i,1,m) read(l,r),a[l].pb(r);}
	rep(i,1,n) sort(all(a[i])),a[i].pb(inf);
	
	memset(g,0x3f,sizeof(g));
	rep(i,1,n) rpe(l,i,1) g[i][l]=min(g[i][l+1],*lower_bound(all(a[l]),i));
	
	rep(len,1,n) rep(l,1,n-len+1)
	{
		int r=l+len-1;
		f[l][r]=0;
		rep(i,l,r-1) chmax(f[l][r],f[l][i]+f[i+1][r]);
		rep(i,l,r) chmax(f[l][r],f[l][i-1]+f[i+1][r]+(g[i][l]<=r));
	}
	
	write(f[1][n]);
	
	return 0;
}
```

---

华风夏韵，洛水天依！

---

### 题解 17：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：Ascnbeta（UID 767561）
- 发布时间：2024-11-15 17:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qa1ltmhx

## ARC168D

很好一道区间 dp 练手题。由于题面很裸，这里不分析题意。

### 思路分析

容易发现，每一次操作都是修改的区间，并且修改后会将原方格分割为多个方格区间，而题面又要我们求最值，联系 $N \le 500$ 的数据范围，考虑使用区间 dp。

于是我们设 $f_{i,j}$ 为区间 $[i,j]$ 的最大可操作次数，联系区间 dp 很容易得到状态转移方程。不过要注意的是，由于题目要求每次操作必须保证操作区间内至少有一个白色方格，因此枚举断点 $k$ 时要注意 $f_{i,j}$ 应当从 $f_{i,k-1}+f_{k+1,j}+g_{i,j,k}$ 转移而来（设 $g_{i,j,k}$ 为是否有一个操作区间满足包含于 $[l,r]$ 且覆盖点 $k$），所以状态转移方程为：
$$
f_{i,j} \gets \max(f_{i,j},f_{i,k-1}+f_{k+1,j}+g_{i,j,k})
$$
现在问题转化为如何求 $g_{i,j,k}$，注意到 $g$ 实际上也是对于区间的一个判断，运用顺推的思想，如果 $g_{i,j,k} = 1$，那么 $g_{i-1,j,k}$ 和 $g_{i,j+1,k}$ 也一定为 $1$。因此我们可以同样使用区间 dp 求数组 $g$，状态转移方程为（为了便于书写代码，使用逆推形式）：
$$
g_{i,j,k} \gets g_{i,j,k} \lor g_{i+1,j,k} \lor g_{i,j-1,k}
$$
现在关键的问题解决了，最后只需考虑初始化、边界和答案。

$g$ 数组在每次读入新的区间后就可以对区间内遍历初始化，$f$ 数组只需要对于区间长为 $1$ 的赋值为对应的 $g$ 数组值即可。

至于边界，如果我们运用以上状态转移方程，非法值均为 $0$，不用考虑。

答案即为 $f_{1,n}$。

### AC code

```cpp
#include <bits/stdc++.h>
using namespace std;
int n,m;
int l[125030],r[125030];
int f[504][504],g[504][504][504];
int main () {
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin >> n >> m;
	for (int i = 1; i <= m; i++) cin >> l[i] >> r[i];
	for (int i = 1; i <= m; i++) {
		for (int j = l[i];j <= r[i]; j++) {
			g[l[i]][r[i]][j] = 1;//初始化 g 数组
		}
	}
	for (int len = 2; len <= n; len++) {
		for (int i = 1; i + len - 1 <= n; i++) {
			int j = i + len - 1;
			for (int k = i; k <= j; k++) {
				g[i][j][k] |= (g[i+1][j][k]|g[i][j-1][k]); //对 g 数组 dp
			}
		}
	}
	for (int i = 1; i <= n; i++) f[i][i] = g[i][i][i];//初始化 f 数组
	for (int len = 2; len <= n; len++) {
		for (int i = 1; i + len - 1 <= n; i++) {
			int j = i + len - 1;
			for (int k = i; k <= j; k++) {
				f[i][j] = max(f[i][j],f[i][k-1]+f[k+1][j]+g[i][j][k]);//对 f 数组 dp
			}
		}
	}
	cout << f[1][n] << '\n';
	return 0;
}
```
### 另外想说的
这题其实有一道双倍经验：[P5851](https://www.luogu.com.cn/problem/P5851)，只不过那道题 $g$ 数组将不再只是 $1$ 或 $0$ 的变化，但是思路基本一致，完成本题后可以去看看。

---

### 题解 18：[ARC168D] Maximize Update 题解

- 作者：大眼仔Happy（UID 537046）
- 发布时间：2024-11-12 21:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/83y5de2l

[题目传送门](https://www.luogu.com.cn/problem/AT_arc168_d)

翻 kenkoooo 发现这是个 2400，感觉区间 dp 是不是在国外算是比较困难啊。（怎么计数题却偏低 qwq）

考虑设 $f(L, R)$ 表示只考虑 $[L, R]$ 中的格子（其他格子不涂）的最大操作次数。

那么转移显然是枚举一个白色格子 $i$，那么答案就是两边的答案加上是否存在一种方案可以覆盖 $i$，即是否存在一个操作 $[x, y]$ 满足 $L\le x\le i\le y\le R$。

设这个东西为 $g(L, R, i)$，可以发现这个东西也是一个区间 dp 啊，只需要看 $g(L + 1, R, i)$ 和 $g(L, R - 1, i)$ 是否有一个合法即可。

时间复杂度 $O(n ^ 3)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 505;
#define ll long long
int inline read() {
	int num = 0, f = 1;
	char ch = getchar();
	while(ch < '0' || ch > '9') {
		if(ch == '-') f = -1;
		ch = getchar();
	}
	while(ch >= '0' && ch <= '9') {
		num = (num << 3) + (num << 1) + (ch ^ 48);
		ch = getchar();
	}
	return num * f;
}
int n, m, f[N][N], g[N][N][N];
int main() {
#ifdef file
	freopen("ARC168D.in", "r", stdin);
	freopen("ARC168D.out", "w", stdout);
#endif
	n = read(), m = read();
	for(int i = 1; i <= m; ++i) {
		int L = read(), R = read();
		for(int j = L; j <= R; ++j) g[L][R][j] = 1; 
	}
	for(int len = 2; len <= n; ++len) {
		for(int L = 1, R = len; R <= n; ++L, ++R) {
			for(int i = L; i <= R; ++i) {
				g[L][R][i] |= g[L + 1][R][i]; 
				g[L][R][i] |= g[L][R - 1][i];
			}
		}
	}
	for(int len = 1; len <= n; ++len) {
		for(int L = 1, R = len; R <= n; ++L, ++R) {
			for(int i = L; i <= R; ++i) {
				f[L][R] = max(f[L][R], f[L][i - 1] + f[i + 1][R] + g[L][R][i]);
			}
		}
	}
	printf("%d", f[1][n]);
	return 0;
}
```

~~怎么和其他题解代码这么像？~~

---

### 题解 19：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：tony0530（UID 534872）
- 发布时间：2024-04-15 17:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4tijptv3

一看范围, $1 \le N \le 500$ , 我们就可以优先考虑区间DP。

设 $f_{i, j}$ 表示为只把 $[i,j]$ 全部涂黑，其他全部为白色的能操作的最大次数。

对于区间 $[i,j]$ 我们发现 $f_{i,j} = \mathop{\max}\limits_{k=i}^{j}f_{i, k -1} + f_{k + 1, r} + $ 区间内是否有覆盖该格子。

我们只需要再预处理 "区间内是否有覆盖该格子" 就好了。

讲得比较清楚,就不给予代码了。

---

### 题解 20：[ARC168D] Maximize Update 题解

- 作者：roger_yrj（UID 367521）
- 发布时间：2023-12-08 09:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/38337dmz

## 题解

区间 DP+前缀和优化。

设 $f_{i,j}$ 为只把 $[i,j]$ 全部涂黑，其他全为白的最多操作次数。

对于一个区间 $[i,j]$：

- 分成两半。$f_{i,j}=\max\limits_{k=i}^{r-1}f_{i,k}+f_{k+1,r}$。
- 枚举区间内的最后覆盖的白格子。$f_{i,j}=\max\limits_{k=i}^rf_{i,k-1}+f_{k+1,r}+$ 区间内是否有覆盖该格子。

用前缀和处理”区间内是否有覆盖该格子“。

时间复杂度 $O(n^3)$。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=510;
int n,m,sum[N][N],f[N][N];
int main(){
	cin>>n>>m;
	for(int i=1,l,r;i<=m;i++){
		scanf("%d%d",&l,&r);
		sum[l][r]++; 
	} 
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)sum[i][j]+=sum[i-1][j];
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)sum[i][j]+=sum[i][j-1];
	for(int len=1;len<=n;len++)
		for(int i=1,j=i+len-1;j<=n;i++,j++){
			for(int k=i;k<j;k++)f[i][j]=max(f[i][j],f[i][k]+f[k+1][j]);
			for(int k=i;k<=j;k++)f[i][j]=max(f[i][j],f[i][k-1]+f[k+1][j]+bool(sum[k][j]-sum[k][k-1]-sum[i-1][j]+sum[i-1][k-1]));
		}
	cout<<f[1][n];
}
```

---

### 题解 21：题解：AT_arc168_d [ARC168D] Maximize Update

- 作者：mkx2023275（UID 1168995）
- 发布时间：2025-07-01 20:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cdan4sk5

## 区间 DP

设 $f_{i, j}$ 为选择被区间 $[i, j]$ **包含**的最大选择数。

考虑枚举第一步的选择，但是发现这样枚举无法转移，所以考虑枚举最后一步的选择。

假设枚举的区间是 $[l, r]$，那么进行完之前的操作后，一定会在 $[l, r]$ 之间留至少一个空格，所以我们可以将区间 $[i, j]$ 分为 $[i, k - 1]$ 和 $[k + 1, j]$。转移式为

$$
\displaystyle f_{i, j} = \max_{[l_k, r_k] \subset [i, j]} \max_{p \in [l_k, r_k]} f_{i, p - 1} + f_{p + 1, j} + 1
$$

时间复杂度 $O(n^3m)$。~~可以试试。~~

考虑枚举 $p$ 确定有没有包含 $p$ 的区间，转移式变为

$$
\displaystyle f_{i, j} = \max_{p \in [i, j]} f_{i, p - 1} + f_{p + 1, j} + 1 [\exists [l_k, r_k], p \in [l_k, r_k]]
$$

后面的式子可以前缀和优化。时间复杂度 $O(n^3)$，可以通过。

## 代码

注意区间数最大为 $\frac{500 \times (500 + 1)}{2} = 125250 > 125000$，数组一定不要开 $125000$ 多一点，要开够。

```cpp
#include <iostream>
#include <cstring>
#include <algorithm>

using namespace std;

const int N = 510, M = N * N;

int n, m;
int L[M], R[M];
int f[N][N];
int g[N][N];

int main()
{
	scanf("%d%d", &n, &m);
	for (int i = 0; i < m; i ++ )
		scanf("%d%d", &L[i], &R[i]), g[L[i]][R[i]] = 1;
	for (int i = 1; i <= n; i ++ )
		for (int j = 1; j <= n; j ++ )
			g[i][j] += g[i - 1][j] + g[i][j - 1] - g[i - 1][j - 1];
	
	for (int len = 1; len <= n; len ++ )
		for (int l = 1; l + len - 1 <= n; l ++ )
		{
			int r = l + len - 1;
			for (int j = l; j <= r; j ++ )
				f[l][r] = max(f[l][r], f[l][j - 1] + f[j + 1][r] + (g[j][r] - g[l - 1][r] - g[j][j - 1] + g[l - 1][j - 1] > 0));
		}
	
	printf("%d\n", f[1][n]);
	
	return 0;
}
```

---

