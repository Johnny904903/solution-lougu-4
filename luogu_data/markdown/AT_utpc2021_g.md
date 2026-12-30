# AT_utpc2021_g Matrix Compressor

- 难度：提高+/省选−（difficulty=4）
- 标签：区间 DP
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_utpc2021_g

## 题目描述

你有一个 $ H $ 行 $ W $ 列的矩阵，每个矩阵元素都是 $ 1 $ 到 $ 9 $ 之间的正整数，即 $ S_{i, j} $。

你可以按照任意顺序执行以下两种操作，总共可以进行 $ H + W - 2 $ 次：

1. **行操作**：选择两行相邻的行（第 $ i $ 行和第 $ i + 1 $ 行），获得这两行所有元素之和作为得分，然后将这两行压缩。具体操作是：用（如果有）第 $ i - 1 $ 行及之前的行、第 $ i $ 行和第 $ i + 1 $ 行的所有元素之和、（如果有）第 $ i + 2 $ 行及之后的行，按照这个顺序重新组成矩阵。此操作要求矩阵至少有两行。

2. **列操作**：选择两列相邻的列（第 $ j $ 列和第 $ j + 1 $ 列），获得这两列所有元素之和作为得分，然后将这两列合并。具体操作是：用（如果有）第 $ j - 1 $ 列及之前的列、第 $ j $ 列和第 $ j + 1 $ 列的元素之和、（如果有）第 $ j + 2 $ 列及之后的列，按照这个顺序重新组成矩阵。此操作要求矩阵至少有两列。

请计算通过上述操作可以获得的最大总分数。

## 输入格式

输入由标准输入给出，格式如下：

> $ H $ $ W $  
> 在接下来的 $ H $ 行中，每行输入 $ W $ 个整数，表示矩阵的元素。

## 输出格式

输出可以获得的最大总分数。

## 样例

### 样例输入 #1

```text
3 3
314
159
265
```

### 样例输出 #1

```text
130
```

### 样例输入 #2

```text
10 8
82974679
74744362
34499984
86891758
56419363
76176864
78392791
71539599
44588446
71227999
```

### 样例输出 #2

```text
4555
```

## 提示

- 所有输入均为整数
- $ 1 \le H, W \le 3000 $
- $ 1 \le S_{i, j} \le 9 $

### 部分分数
- 对于满足 $ 1 \le H, W \le 200 $ 的测试用例，若答案正确则可以得到 $ 30 $ 分。

### 示例说明

例如，按顺序选择第 $ 2, 3 $ 列、第 $ 2, 3 $ 行、第 $ 1, 2 $ 行和第 $ 1, 2 $ 列可以得到最大得分。依次计算这些操作后，得分为 $ 30 + 28 + 36 + 36 = 130 $。以下是矩阵变化过程：

$$
\begin{bmatrix}
3 & 1 & 4 \\
1 & 5 & 9 \\
2 & 6 & 5 \\
\end{bmatrix}
\to
\begin{bmatrix}
3 & 5 \\
1 & 14 \\
2 & 11 \\
\end{bmatrix}
\to
\begin{bmatrix}
3 & 5 \\
3 & 25 \\
\end{bmatrix}
\to
\begin{bmatrix}
6 & 30 \\
\end{bmatrix}
\to
\begin{bmatrix}
36 \\
\end{bmatrix}
$$

 **本翻译由 AI 自动生成**

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_utpc2021_g Matrix Compressor

- 作者：Avaele_kk2（UID 1606227）
- 发布时间：2026-11-24 08:59
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/q5x74ito

注意到行列是独立的，因此可以分开处理，将问题转化为 $n=1$ 的情形。设转化后的序列为 $a_{1,2,\cdots,m}$。

该问题可以使用动态规划求解。记 $f_{l,r}$ 表示区间 $[l,r]$ 的答案。

观察可得一个结论：区间 $[l,r]$ 的最优解一定可以调整为每次将一段与一个数合并的形式。

于是转移方程为
$f_{l,r}=\sum\limits_{l\le i\le r}a_i+\max(f_{l+1,r},f_{l,r-1}).$

下面证明该结论。将合并过程看成二叉树的形式，每次新建一个虚点，将两边合并。

若某个点 $x$ 的两个儿子都非叶子，设其对应的子区间依次为 $A,B,C,D$。若先将 $A,B$ 依次与 $C,D$ 合并，则相比另一种方式会多出 $A+B-D$ 的贡献；若先将 $C,D$ 依次与 $B,A$ 合并，则会多出 $C+D-A$ 的贡献。

这两者中至少有一个不小于 $0$，因此按此方式调整一定不劣。

于是最终总可以调整成 $x$ 存在一个儿子为叶子的形式，即每次合并一个点。证毕。

---

### 题解 2：题解：AT_utpc2021_g Matrix Compressor

- 作者：E_fang（UID 1386739）
- 发布时间：2025-07-22 16:37
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xaeofg0r

# utpc2021_g Matrix Compressor

## 题意

给定 $n$ 行 $m$ 列的矩阵 $a$。

你需要进行如下操作直到矩阵 $a$ 大小变为 $1\times 1$。

- 合并相邻的两行，贡献是参与合并的行内所有数字之和。

- 合并相邻的两列，贡献是参与合并的列内所有数字之和。

请求出能得到的最大贡献。

$n,m\le 3\times 10^3$。

## 题解

知识点：动态规划。

手玩几组数据，容易发现行和列的合并是独立的，列的合并，不会影响某一行的数的总和，反过来同理。

所以可以预处理出每一行和列的所有数的总和。

那么就变成了经典问题石子合并，不过这里求的是最大贡献。

行和列是一样的，这里只讨论行，设第 $1\sim i$ 行所有数的为 $s_i$。

设 $dp_{l,r}$ 为合并第 $l\sim r$ 行后产生的最大贡献。

则有转移：

$$dp_{l,r}=\max(dp_{l+1,r},dp_{l,r-1}) + h_r-h_{l-1}$$

> 为什么不用枚举分割点，因为求的是最大的贡献，一个数一个数的合并会使合并次数更多，而上式的本质就是给每个数决定它贡献的次数，同时假设合并 $[l,k],[k+1,r]$，且前者区间长度小于后者长度，则合并 $[l,k-1],[k,r]$ 更优，因为区间长度更长合并次数更多，贡献次数更多，那么最终转移的区间只能是两个极端点，也就是 $[l+1,r],[l,l]$ 或 $[l,r-1],[r,r]$。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define rep(i,l,r) for(int i=(l);i<=(r);++i)
#define per(i,l,r) for(int i=(r);i>=(l);--i)
#define pr pair<int,int>
#define fi first
#define se second
#define pb push_back
#define all(x) (x).begin(),(x).end()
#define sz(x) (int)(x).size()
#define bg(x) (x).begin()
#define ed(x) (x).end()

#define N 3005
#define int long long

int n,m,a[N][N],hs[N],ls[N],f[N][N],g[N][N];

signed main(){
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);

    cin>>n>>m;

    rep(i,1,n){
        rep(j,1,m){
            char c;
            cin>>c;

            a[i][j]=c-'0';

            hs[i]+=a[i][j];
            ls[j]+=a[i][j];
        }
    }

    rep(i,1,n){
        rep(j,1,n){
            f[i][j]=-1e18;
        }
    }
    rep(i,1,m){
        rep(j,1,m){
            g[i][j]=-1e18;
        }
    }

    rep(i,1,n){
        hs[i]+=hs[i-1];
        f[i][i]=0;
    }
    rep(i,1,m){
        ls[i]+=ls[i-1];
        g[i][i]=0;
    }

    rep(len,2,n){
        rep(l,1,n){
            int r=l+len-1;

            if(r>n){
                break;
            }

            f[l][r]=max(f[l+1][r],f[l][r-1])+hs[r]-hs[l-1];
        }
    }

    rep(len,2,m){
        rep(l,1,m){
            int r=l+len-1;

            if(r>m){
                break;
            }

            g[l][r]=max(g[l+1][r],g[l][r-1])+ls[r]-ls[l-1];
        }
    }

    cout<<f[1][n]+g[1][m];

    return 0;
}
```

---

### 题解 3：题解：AT_utpc2021_g Matrix Compressor

- 作者：jhashexcoder（UID 1038831）
- 发布时间：2026-11-23 17:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/b6apibcy

注意到列操作不会改变每一行的元素和，行操作也不会改变每一列的元素和，因此行操作与列操作完全独立，可以分别求出每行元素和与每列元素和，转化为两个一维相邻合并最大化得分的问题。

将合并过程建为二叉树，进一步注意到，最优合并树中每个非叶节点必然至少有一个儿子是叶子。

反证，若存在节点左右子树均非叶子，设左子树为 $(L_1, L_2)$，右子树为 $(R_1, R_2)$，子树元素和记为 $s(\cdot)$。将 $((L_1, L_2), R)$ 旋转为 $(L_1, (L_2, R))$ 时，得分变化量为 $s(R) - s(L_1)$；将 $(L, (R_1, R_2))$ 旋转为 $((L, R_1), R_2)$ 时，得分变化量为 $s(L) - s(R_2)$。由于所有元素均为正数，若两者均小于 $0$，则有 $s(R) < s(L_1) < s(L) < s(R_2) < s(R)$，矛盾。

因此每次合并区间 $[l, r]$ 时，最后一步一定是将 $[l + 1, r]$ 与 $l$ 合并，或将 $[l, r - 1]$ 与 $r$ 合并。

考虑区间 DP，设 $f_{l, r}$ 为合并区间 $[l, r]$ 的最大得分，边界为 $f_{i, i} = 0$，转移为

$$f_{l, r} = \max(f_{l + 1, r}, f_{l, r - 1}) + \sum_{i = l}^{r} a_i.$$

倒序枚举 $l$ 并滚动数组优化即可。

时间复杂度 $O(H^2 + W^2)$，空间复杂度 $O(H + W)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long

int solve(const vector<int>& a) {
    int n = (int)a.size() - 1;
    vector<int> pre(n + 1, 0), dp(n + 1, 0);

    for (int i = 1; i <= n; i++) {
        pre[i] = pre[i - 1] + a[i];
    }

    for (int l = n; l >= 1; l--) {
        for (int r = l + 1; r <= n; r++) {
            dp[r] = max(dp[r], dp[r - 1]) + pre[r] - pre[l - 1];
        }
    }

    return dp[n];
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);

    int h, w;
    cin >> h >> w;

    vector<int> r(h + 1, 0), c(w + 1, 0);
    for (int i = 1; i <= h; i++) {
        string s;
        cin >> s;
        for (int j = 1; j <= w; j++) {
            int x = s[j - 1] - '0';
            r[i] += x;
            c[j] += x;
        }
    }

    cout << solve(r) + solve(c) << '\n';

    return 0;
}

```

---

### 题解 4：题解：AT_utpc2021_g Matrix Compressor

- 作者：__FireFly__（UID 1126958）
- 发布时间：2026-11-23 16:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mdqmogxd

## 题意
给一个 $n \times m$ 的矩阵，每次操作可以合并相邻两行或两列，得分为这两行或两列的数字和，合并得到的新行 / 列上的数字是原先同一列 / 行的两个数字之和，求得分最大值。

$1 \le n,m \le 3\times 10^3$。
## 做法
首先不难看出，两类操作是独立的，合并行或者合并列的得分均不受到另一种操作的影响（合并两列并不影响某一行的和，合并两行同理）。

所以不用管矩阵不矩阵的，就是横竖两道合并石子，于是可以使用经典的区间 DP：
$$
f_{l,r}=\max_{k=l}^{r-1}(f_{l,k}+f_{k+1,r})+\sum_{i=l}^r a_i
$$
其中 $a_i$ 表示第 $i$ 行 / 列的数字之和，也就是合并石子中的石子大小。

然而，这个 DP 是 $\mathcal{O}(n^3)$ 的，太慢了，要想办法优化。

> 如果你想到了决策单调性，注意不要混淆，决策单调性优化合并石子求的是最小值，求最大值用不了。

先凭直觉想一想，每个元素的贡献是其值乘上所在区间被合并的次数。如果我们希望最大元素被尽可能多的合并几次，那似乎是让最大的区间不断和其他单个元素合并，这样可以让这个区间的合并次数尽可能多。

如果这个结论成立，转移就只需要考虑两个端点加入的情况，可以 $\mathcal{O}(1)$ 完成一次转移。

---

那接下来严谨的写一下这个结论，假设某次合并中，左侧的区间和为 $A$，右侧的区间和为 $B$（显然谁左谁右没有影响），不妨设 $A \ge B$。

为图方便，记 $f_A$ 表示左侧区间 $A$ 的 DP 值，$f_{AB}$ 表示 $A,B$ 合并的 DP 值。

如果 $B$ 不是单个元素，则 $B$ 也可以表示为两个区间合并，设 $B=C+D$，则按原顺序合并的收益是：
$$
f_{B}=C+D+f_C+f_D\\
f_{AB}=A+B+f_A+f_B=A+2C+2D+f_A+f_C+f_D
$$
调换顺序，先合并 $A,C$，再把 $D$ 加进去：
$$
f_{AC}=A+C+f_A+f_C\\
f_{AB}'=A+C+D+f_{AC}+f_D=2A+2C+D+f_A+f_C+f_D
$$
做差，求 $f_{AB}'-f_{AB}$，可以得到：
$$
f_{AB}'-f_{AB}=A-D
$$
因为 $A \ge B=C+D$，且区间和非负，自然 $A \ge D$，故 $f_{AB}' \ge f_{AB}$。\
于是这么调换一次的答案不劣，而且，在 $A,C$ 合并之后加入 $D$ 时，因为 $A+C \ge D$，所以我们可以再次使用这个结论，把 $D$ 再拆开，直到拆无可拆，即被合并的右区间是单个元素。

于是我们就得到了这么个结论：**存在最优方案，使每次合并都是把当前区间某一端的单个元素并入剩余部分。**\
转移可以优化：
$$
f_{l,r}=\max(f_{l+1,r},f_{l,r-1})+\sum_{i=l}^r a_i
$$

时间复杂度 $\mathcal{O}(n^2+m^2)$。

另外：十年 OI 一场空，不开 `long long` 见祖宗。

## 代码
```cpp line-numbers
#include<iostream>
#include<cstring>
#define LL long long
using namespace std;
const int MAXN=3e3+10;
string s[MAXN];
LL n,m,ans;
LL sum1[MAXN],sum2[MAXN];
LL dp[MAXN][MAXN];
LL sum[MAXN];
LL run_dp(LL a[],int p)
{
    sum[0]=0;
    for(int i=1;i<=p;i++)sum[i]=sum[i-1]+a[i];
    for(int i=1;i<=p;i++)dp[i][i]=0;
    for(int len=1;len<p;len++)
    {
        for(int l=1;l+len<=p;l++)
        {
            int r=l+len;
            dp[l][r]=max(dp[l+1][r],dp[l][r-1])+sum[r]-sum[l-1];
        }
    }
    return dp[1][p];
}

int main()
{
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    {
        cin>>s[i];
        for(int j=0;j<m;j++)sum1[i]+=s[i][j]-'0';
    }
    for(int i=0;i<m;i++)
    {
        for(int j=1;j<=n;j++)
        {
            sum2[i+1]+=s[j][i]-'0';
        }
    }
    ans=run_dp(sum1,n)+run_dp(sum2,m);
    cout<<ans<<'\n';
    return 0;
}
```

---

### 题解 5：题解：AT_utpc2021_g Matrix Compressor

- 作者：_OnikataKayoko_（UID 338147）
- 发布时间：2025-07-22 21:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/95krmned

首先可以发现行和列的合并互不影响，然后设 $f_{i,j}$ 为第 $i\sim j$ 行合并后的最大值，$g_{i,j}$ 为第 $i\sim j$ 列合并后的最大值。令 $a_i$ 为第 $1\sim i$ 行的数的和，$b_i$ 为第 $1\sim i$ 列的数的和，显然有：

$$f_{i,j}=\max\limits_{k=i}^{j-1}f_{i,k}+f_{k+1,j}+a_j-a_{i-1}$$

对 $g$ 数组同理。然后你发现这个转移为 $O(n^3+m^3)$ 的，考虑优化。发现你根本不用考虑一个区间由哪两个区间合并而来，直接用一个长度为 $1$ 的区间和另一个区间合并即可，即：

$$f_{i,j}=\max(f_{i,j-1},f_{i+1,j})+a_j-a_{i-1}$$


数组 $g$ 同理，直接转移即可。

```cpp
#include <iostream>
using namespace std;
typedef long long ll;
const ll N = 3e3 + 5;
ll n, m, a[N], b[N];
char s[N][N];
ll f[N][N], g[N][N];
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr), cout.tie(nullptr);
    cin >> n >> m;
    for (ll i = 0; i < n; i++)
        cin >> s[i];
    for (ll i = 1; i <= n; i++) {
        for (ll j = 1; j <= m; j++)
            a[i] += s[i - 1][j - 1] - '0';
        a[i] += a[i - 1];
    }
    for (ll i = 1; i <= m; i++) {
        for (ll j = 1; j <= n; j++)
            b[i] += s[j - 1][i - 1] - '0';
        b[i] += b[i - 1];
    }
    for (ll len = 2; len <= n; len++)
        for (ll i = 1; i + len - 1 <= n; i++) {
            ll j = i + len - 1;
            f[i][j] = max(f[i][j - 1], f[i + 1][j]) + a[j] - a[i - 1];
        }
    for (ll len = 2; len <= m; len++)
        for (ll i = 1; i + len - 1 <= m; i++) {
            ll j = i + len - 1;
            g[i][j] = max(g[i][j - 1], g[i + 1][j]) + b[j] - b[i - 1];
        }
    ll ans = f[1][n] + g[1][m];
    cout << ans;
    return 0;
}
```

---

### 题解 6：题解：AT_utpc2021_g Matrix Compressor

- 作者：qcf2010（UID 1046620）
- 发布时间：2026-11-27 11:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ox75e0tr

# 思路

容易注意到行和列的操作互不干扰，即先集中做行合并再集中做列合并对答案没有影响，因此可以先求出每行的和和每列的和，然后分别做一次**类似**于 [P1775 石子合并（弱化版）](https://www.luogu.com.cn/problem/P1775)的区间 DP。但 $O(n^3)$ 显然是过不了的，必须得优化成 $O(n^2)$。

如何优化？注意到这里我们求的是最大代价，而石子合并求的是最小代价，这虽然只是一字只差，但却导致了截然不同的做法。在石子合并中，我们需要枚举待求区间中的断点以找到合并的最小代价，但这里我们只需枚举两个极端断点，即设 $a_i$ 表示点 $i$ 的价值，$dp_{l,r}$ 表示合并得到区间 $[l,r]$ 的最大代价，那么有：
$$dp_{l,r}=\sum_{i=l}^r a_i+\max(dp_{l+1,r},dp_{l,r-1})$$

为什么呢？最终的代价就是每个元素参与合并的次数乘上它的权值，假设我们现在合并两个大区间，那么合并后两个块内的所有元素的合并次数各加一；但如果我们每次只合并大区间和单个元素，每一轮区间内的元素的合并次数都可以加一，亏损的只有新合并进来的小元素。因此这样合并正确。

# 代码

:::success[AC]
```cpp
#include<bits/extc++.h>
using namespace std;
using ll=long long;
const int N=3e3+10;

int n,m;
int a[N][N];

ll row[N],col[N];
ll dp[N][N];

void Solve(){
    ll res=0;
    if(n!=1){
        for(int i=1;i<=n;++i) row[i]+=row[i-1];
        for(int len=2;len<=n;++len){
            for(int l=1;l+len-1<=n;++l){
                int r=l+len-1;
                dp[l][r]=row[r]-row[l-1]+max(dp[l+1][r],dp[l][r-1]);
            }
        }
        res+=dp[1][n];
    }
    if(m!=1){
        for(int j=1;j<=m;++j){
            for(int i=1;i<=m;++i) dp[j][i]=0;
            col[j]+=col[j-1];
        }
        for(int len=2;len<=m;++len){
            for(int l=1;l+len-1<=m;++l){
                int r=l+len-1;
                dp[l][r]=col[r]-col[l-1]+max(dp[l+1][r],dp[l][r-1]);
            }
        }
        res+=dp[1][m];
    }
    cout<<res<<"\n";
}

int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);

    cin>>n>>m;
    for(int i=1;i<=n;++i){
        for(int j=1;j<=m;++j){
            char c; cin>>c;
            a[i][j]=c-'0';
            row[i]+=a[i][j];
            col[j]+=a[i][j];
        }
    }

    Solve();

    return 0;
}

```
:::

---

### 题解 7：题解：AT_utpc2021_g Matrix Compressor

- 作者：xrz_like_genshin（UID 1307139）
- 发布时间：2026-11-23 16:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/71kzlhg7

# [AT\_utpc2021\_g 题解](https://www.luogu.com.cn/problem/AT_utpc2021_g)

**喵**！

模拟赛 T1。

## 简化题意

可以执行两种操作若干次：

- 将两行进行向量加合并，并获得两行元素之和的分数。
- 将两列进行向量加合并，并获得两列元素之和的分数。

最大化分数。

## 思路

容易发现，合并两行对一列元素总和没有影响，故合并行对合并列没有影响。同理合并列对合并行没有影响，可以将行和列分开考虑，我们先考虑行，列同理。

显然合并行时我们只用考虑这一行元素的总和。设第 $i$ 行元素之和为 $a_i$。则问题转换为，每次可以选 $a$ 中相邻的两个数向加合并，并获得二数之和的代价，同时，最大化代价（[石子合并](https://www.luogu.com.cn/problem/P1880)）。

类似与石子合并，我们设 $dp_{i,j}$ 表示将 $[i,j]$ 里的 $a$ 数组合并为一个元素时的最大得分，可得：

$$
dp_{i,j}=\max\left(dp_{i+1,j}, dp_{i,j-1}\right) + \sum_{k=i}^ja_k
$$

即将 $[i+1,j]$ 或 $[i,j-1]$ 合并完的数与 $a_i$ 合并。

:::info[为什么只用考虑 $[i+1,j]$ 与 $[i,j-1]$]
考虑如果到有三个元素时一定先让左右两边最大的元素与中间合并。那我们再往前一步就会让两个数合成这个最大的数。那么以此类推，我们一定会让一个元素不停合并变到最大的。那么最后两个元素里，一定有一个 $[i+1,j]$ 或 $[i,j-1]$。
:::

时间复杂度 $\text{O}(H^2+W^2)$，空间复杂度 $\text{O}(H^2+W^2)$。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long

using namespace std;

const int N = 3e3 + 5;

int n, m, ans, a[N][2], s[N], dp[N][N];

signed main(){
    ios::sync_with_stdio(0), cin.tie(0);
    cin >> n >> m;
    for(int i = 1; i <= n; ++i){
        for(int j = 1; j <= m; ++j){
            char x;
            cin >> x;
            a[i][0] += x - '0';
            a[j][1] += x - '0';
        }
    }
    for(auto x : {0, 1}){
        memset(dp, 0, sizeof(dp));
        if(x == 1){
            n = m;
        }
        for(int i = 1; i < n; ++i){
            dp[i][i + 1] = a[i][x] + a[i + 1][x];
        }
        for(int i = 1; i <= n; ++i){
            s[i] = s[i - 1] + a[i][x];
        }
        for(int len = 3; len <= n; ++len){
            for(int i = 1; i <= n - len + 1; ++i){
                int j = i + len - 1;
                dp[i][j] = max(dp[i + 1][j], dp[i][j - 1]) + s[j] - s[i - 1];
            }
        }
        ans += dp[1][n];
    }
    cout << ans;
    return 0;
}
```

管理审核辛苦了！

---

