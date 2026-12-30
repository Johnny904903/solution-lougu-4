# AT_pakencamp_2022_day2_d Binary Strings

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2022_day2_d

## 题目描述

对于一个由 $0$ 和 $1$ 组成、长度为 $N$ 的字符串，满足对于 $1$ 到 $M$ 的每一个整数 $i$，下述条件都成立的字符串个数，求其对 $998244353$ 取模的余数。

- 在第 $L_i$ 位到第 $R_i$ 位之间，存在字符 $C_i$。

## 输入格式

输入以下格式，从标准输入读取。

> $N$ $M$  
> $L_1$ $R_1$ $C_1$  
> $L_2$ $R_2$ $C_2$  
> $\vdots$  
> $L_M$ $R_M$ $C_M$

## 输出格式

输出一个整数，表示满足条件的字符串个数对 $998244353$ 取模的余数。

## 样例

### 样例输入 #1

```text
3 2
1 3 0
1 2 1
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
5 4
1 2 0
2 3 0
3 4 0
4 5 0
```

### 样例输出 #2

```text
13
```

### 样例输入 #3

```text
7 9
4 6 0
1 2 0
5 7 1
3 4 0
7 7 0
6 7 1
2 5 1
3 5 0
1 7 1
```

### 样例输出 #3

```text
13
```

## 提示

## 子任务

1.（$50$ 分）$N\leq 16, M\leq 16$
2.（$100$ 分）$N\leq 2000, M\leq 2000, C_i=0\ (1\leq i\leq M)$
3.（$150$ 分）$C_i=0\ (1\leq i\leq M)$
4.（$300$ 分）无其他限制

## 样例解释 1

`010`、`011`、`100`、`101`、`110` 共 $5$ 个字符串符合条件。

## 样例解释 2

比如 `10101`、`00000` 等，符合条件的字符串共有 $13$ 个。

# 数据范围

- $1\leq N\leq 2\times 10^5$
- $1\leq M\leq 2\times 10^5$
- $1\leq L_i\leq R_i\leq N\ (1\leq i\leq M)$
- $C_i\in\lbrace 0,1\rbrace\ (1\leq i\leq M)$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_pakencamp_2022_day2_d Binary Strings

- 作者：xujiachang（UID 797694）
- 发布时间：2026-11-26 14:44
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/e401v0ot

NOIP2026 前来写题解攒 RP。

## Solution

考虑 DP。

首先我们可以考虑反着想，至少一个为 $c$，就是不能全部为 $\neg c$。如果看到了一个位置 $r$ 有多个形如 $[l,r]$ 的限制，那么 $l$ 最大的那个绝对是最严格的。
于是我们可以记录一个 $mxl_{i,0/1}$ 表示右端点为 $i$ 的限制中，最大的左端点为什么，为了让我们更方便的进行转移，我们可以基于此在处理一个 $zy_{i,0/1}$ 表示右端点小于 $i$ 的限制中，最大的左端点为什么。两个数组中的 $0/1$ 项都表示当前限制的 $c$ 是多少。

接下来考虑转移。

记 $dp_{i,0/1}$ 表示考虑到了第 $i$ 位，当前位填 $0/1$。以填 $0$ 为例，那么我们为了满足限制，那么就只能从 $zy_{i,1}$ 到 $i-1$ 这个区间，因为如果再从前面转移的话，就不能保证里面的小区间满足条件了。另一种情况同理。

最后注意到转移是一个区间，再用一个前缀和优化一下就可以做到 $O(n)$ 了。

## ACcode

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define pii pair<int,int>
const int MOD=998244353;
int n,m;
struct fw
{
    int l,r,c;
}xxkan[200005];
int mxl[200005][2],zy[200005][2];
int dp[200005][2],qzh[200005][2];
signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    freopen("lamps.in","r",stdin);
    freopen("lamps.out","w",stdout);
    cin>>n>>m;
    for(int i=1;i<=m;i++)
    {
        int l,r,c;
        cin>>l>>r>>c;
        xxkan[i]={l,r,c};
        mxl[r][c]=max(mxl[r][c],l);
    }
    for(int i=1;i<=n;i++)
    {
        zy[i][0]=max(zy[i-1][0],mxl[i][0]);
        zy[i][1]=max(zy[i-1][1],mxl[i][1]);
    }
    qzh[0][0]=qzh[0][1]=1;
    for(int i=1;i<=n;i++)
    {
        if(zy[i][1]!=0) dp[i][0]=(qzh[i-1][1]-qzh[zy[i][1]-1][1]+MOD)%MOD;
        else dp[i][0]=qzh[i-1][1];
        if(zy[i][0]!=0) dp[i][1]=(qzh[i-1][0]-qzh[zy[i][0]-1][0]+MOD)%MOD;
        else dp[i][1]=qzh[i-1][0];
        qzh[i][0]=(qzh[i-1][0]+dp[i][0])%MOD;
        qzh[i][1]=(qzh[i-1][1]+dp[i][1])%MOD; //记住一定要取模！！！
    }
    cout<<(dp[n][0]+dp[n][1])%MOD;
    return 0;
}
```

---

### 题解 2：题解：AT_pakencamp_2022_day2_d Binary Strings

- 作者：wllztyfy（UID 1284389）
- 发布时间：2026-11-26 16:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/upiljooq

**祝所有人 NOIP2026 rp++**

## 题意

统计长度为 $N$ 的 01 串，满足 $M$ 个条件：对于每个 $i$，区间 $[L_i,R_i]$ 中至少存在一个字符 $C_i$ 的方案数。答案对 $998244353$ 取模。

## 思路

考虑 DP。

题目说至少一个为 $c$，就是不能全部为 $\neg c$。如果看到了一个位置 $r$ 有多个形如 $[l,r]$ 的限制，那么 $l$ 最大的那个绝对是最严格的。于是我们可以记录：

- $lim0[r]$：所有右端点为 $r$ 且要求出现 $0$ 的条件中最大的 $L$（没有则为 $0$）。
- $lim1[r]$：所有右端点为 $r$ 且要求出现 $1$ 的条件中最大的 $L$（没有则为 $0$）。

构造 01 串时，若最后一个 $0$ 的位置为 $j$，则所有满足 $j < k\le i$ 的区间的最后一个 $0$ 的位置仍是 $j$，所以必须满足下面这个条件：

$$
j\ge\max_{k=j+1}^{i} lim0[k]
$$

对于 $1$ 的情况也是同理的：

$$
j\ge\max_{k=j+1}^{i} lim1[k]
$$

设 $dp0[i]$ 表示长度为 $i$ 且第 $i$ 位为 $0$ 的合法串数，$dp1[i]$ 表示第 $i$ 位为 $1$ 的合法串数。用 $dp0[0]=dp1[0]=1$ 分别表示 前面没有 0 和 前面没有 1。

接下来考虑转移方程。

有了上面的限制，容易想到维护两个值

设 $j_0$ 是最小的 $j$ 使得 $\max_{k=j+1}^{i}lim1[k]\le j$。

$$
dp1[i]=\sum_{j=j_1}^{i-1}dp0[j]
$$

其中 $j_1$ 是最小的 $j$ 使得 $\max_{k=j+1}^{i}lim0[k]\le j$。

这个时候方程就显而易见了：

$$
dp0[i]=\sum_{j=j_0}^{i-1}dp1[j]
$$

都到这里了，各位 dalao 后面肯定已经会了，用 ST 表维护区间最大值，二分查找 $j_0,j_1$，前缀和优化求和，总复杂度 $O(n\log n)$，这个思路可能没有 xxkan 的优。

## subtask #1：$n\le 16, n\le 16$

这小数据真纯暴力了，直接枚举所有 $2^n$ 个 01 串，每个进行 check 即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int mod = 998244353;
struct nde{
    int l,r,c;
}a[200005];
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n,m;
    cin>>n>>m;
    for(int i = 0;i < m;i++){
        cin>>a[i].l>>a[i].r>>a[i].c;
        a[i].l--,a[i].r--;
    }
    ll ans = 0;
    for(int mask = 0;mask < (1 << n);mask++){
        bool ok = true;
        for(int i = 0;i < m;i++){
            bool f = 1;
            for(int p = a[i].l;p <= a[i].r;p++){
                int k = (mask >> p) & 1;
                if(k == a[i].c){
                    f = 0;
                    break;
                }
            }
            if(f){
                ok = 0;
                break;
            }
        }
        if(ok)ans++;
        //这里是因为n很小才不需要每一步都取模
    }
    cout<<ans % mod<<"\n";
    return 0;
}
```

## subtask# 2/3

我开始看到这个点，想的时候的思路是利用区间交集固定一定数量的 $0$，再在剩下的空位上随意填数（就是乘上 $2^k$）统计答案就行了，类似 P1250 种树，可惜发现假了。

所有条件都要求区间内至少出现一个 $0$。

此时只有 $lim0$ 限制。

第 $i$ 位填 $0$ 时没有额外限制，直接由前一位的 $1$ 转移：

$$
dp0[i]=pre1[i-1].
$$

第 $i$ 位填 $1$ 时，设前一个 $0$ 的位置为 $j$，则需要满足：

$$
j\ge\max_{k=j+1}^{i}lim0[k].
$$

设 $j_0$ 是满足上面条件最小的 $j$，则：

$$
dp1[i]=\sum_{j=j_0}^{i-1}dp0[j].
$$

之后还是用 ST 表维护区间最大值，二分查找 $j_0$ 一个值就行，前缀和优化求和。下面给出的是与完整做法类似的 $O(n\log n)$ 写法。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int mod = 998244353;
const int N = 200005;
int lim0[N],st0[19][N],lg[N];
void buildST(int st[19][N],int lim[],int n){
    for(int i = 1;i <= n;i++)st[0][i] = lim[i];
    for(int k = 1;k < 19;k++)
        for(int i = 1;i + (1 << k) - 1 <= n;i++)
            st[k][i] = max(st[k - 1][i],st[k - 1][i + (1 << (k - 1))]);
}
int query(int st[19][N],int l,int r){
    if(l > r)return 0;
    int k = lg[r - l + 1];
    return max(st[k][l],st[k][r - (1 << k) + 1]);
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n,m;
    cin>>n>>m;
    for(int i = 1;i <= n;i++)lim0[i] = 0;
    for(int i = 0;i < m;i++){
        int l,r,c;
        cin>>l>>r>>c;
        lim0[r] = max(lim0[r],l);
    }
    lg[1] = 0;
    for(int i = 2;i <= n;i++)lg[i] = lg[i / 2] + 1;
    buildST(st0,lim0,n);
    vector<int> dp0(n + 1),dp1(n + 1);
    vector<int> pre0(n + 1),pre1(n + 1);
    dp0[0] = dp1[0] = 1;
    pre0[0] = pre1[0] = 1;
    for(int i = 1;i <= n;i++){
        dp0[i] = pre1[i - 1];
        // 计算dp1[i]，用lim0的限制
        int lo = 0,rr = i - 1,j0 = -1;
        while(lo <= rr){
            int mid = (lo + rr) >> 1;
            int mx = query(st0,mid + 1,i);
            if(mx <= mid){
                j0 = mid;
                rr = mid - 1;
            }
            else lo = mid + 1;
        }
        if(j0 != -1){
            int sum = pre0[i - 1];
            if(j0 > 0)sum = (sum - pre0[j0 - 1] + mod) % mod;
            dp1[i] = sum;
        }
        pre0[i] = (pre0[i - 1] + dp0[i]) % mod;
        pre1[i] = (pre1[i - 1] + dp1[i]) % mod;
    }
    int ans = (dp0[n] + dp1[n]) % mod;
    cout<<ans<<"\n";
    return 0;
}
```

## 正解

到这里其实就没什么新东西了，把两个限制都挂上就行。

同时维护 $lim0$ 和 $lim1$。递推式与上面相同：

$$
dp0[i]=\sum_{j=j_0}^{i-1}dp1[j]\qquad
dp1[i]=\sum_{j=j_1}^{i-1}dp0[j]
$$

因为代码和上面的子任务相似度很高，所以就不贴上去了。

> 本题解使用 ds 进行语言和 markdown 的润色

---

### 题解 3：题解：AT_pakencamp_2022_day2_d Binary Strings

- 作者：折雾赴海（UID 1690315）
- 发布时间：2026-09-30 14:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f6oivmgt

随机找的题目做，这题也不难为啥没题解，赶紧来水一篇（？）

考虑定义 $f_{i,j,k}$，其中 $k=0$ 或 $k=1$，表示处理前 $i$ 的字符，并且最后一位是 $k$，最后一个与 $k$ 不同的位在 $j$ 的方案数。

考虑我们只需要保留最紧的限制，我们预处理出每个右端点 $r$ 所对应的必须有 $1$ 的最大左端点 $l_{1,r}$，以及每个 $r$ 所对应的必须有 $0$ 的最大左端点 $l_{0,r}$。

考虑转移，假设我们要在 $i$ 位置放 $0$，考虑分类讨论：
- 如果 $i-1$ 位是 $0$，延续之前的 $0$，于是新的 $f_{i,j,0}$ 必须有 $j \ge l_{1,i}$，如果满足条件就是 $f_{i,j,0}=f_{i-1,j,0}$，不满足直接赋值为 $0$。
- 如果 $i-1$ 位是 $1$，只要满足限制有 $1$ 的区间不是 $[i,i]$ 就好了，即 $i>l_{1,i}$，如果满足就 $f_{i,i-1,0}=\sum f_{i-1,j,1}$。

放 $1$ 是对称的，不进行赘述。

直接转移是 $O(n^2)$ 的，考虑如何优化，首先第一位可以滚动数组滚掉，考虑一个位置如果废掉之后就没有再被利用的可能了，所以我们维护两个指针，分别指向 $f_{i,j,0}$ 和 $f_{i,j,1}$ 中最小的合法 $j$，因为不合法条件是一个前缀，然后显然可以维护后缀和进行转移。指针最多移动 $O(N)$ 次，时间复杂度线性。

---

