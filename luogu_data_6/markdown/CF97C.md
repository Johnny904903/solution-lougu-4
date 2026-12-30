# CF97C Winning Strategy

- 难度：省选/NOI−（difficulty=6）
- 标签：倍增, 背包 DP, 图论建模
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF97C

## 题目描述

某所大学刚刚得知一项名为 ACM ICPC v2.0 的编程竞赛。这项竞赛与众所周知的 ACM ICPC 并无太大不同，例如，参赛选手最多只能参加两次总决赛。然而，有一个显著的不同点：每支参赛队伍必须恰好由 $n$ 名成员组成。

在多次参加 ACM ICPC v2.0 决赛且未能获得任何奖牌后，学生们和校方意识到，是时候对备赛过程进行改革了。具体来说，首项创新决定调整组队方法。经过长时间研究其他高校的赛事表现数据后，他们获得了一个有趣的信息：获奖概率与过去参加过决赛的队员人数有关。更正式地，我们已知 $n+1$ 个实数 $p_{0} \leq p_{1} \leq \ldots \leq p_{n}$，其中 $p_{i}$ 表示若本队现有 $i$ 名曾参加过决赛的成员、其余 $n-i$ 名成员首次参加决赛时，获得奖牌的概率。

尽管有了这些有用的数据，校方仍无法确定如何组队才能使 ACM ICPC v2.0 决赛获得奖牌的平均概率最大（我们假设要将这一目标长期推行，且学生们取之不尽用之不竭）。你能够提出这样的最优策略吗？在初步阶段，校方首先希望了解获得最大平均概率的具体数值。

更正式地，假设大学派出一支队伍参加第 $k$ 届世界总决赛。此队有 $a_k$ 名成员曾参加过决赛（$0 \leq a_k \leq n$）。由于每人最多只能参加两次决赛，必须满足以下条件：![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF97C/b04e8ade7d007ad0702101fe8e64b638ac1fbbe2.png)。你的任务是选择序列 ![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF97C/e2f72adfe680a0617dc36d9bd6fe81357712642f.png) 使得下列极限 $Ψ$ 存在且数值最大：

![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF97C/cb2ffabcf620f29ef29bcdc17d35b1562b965de1.png)

由于 ![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF97C/e2f72adfe680a0617dc36d9bd6fe81357712642f.png) 是一个无限序列，你只需输出极限 $Ψ$ 的最大值。

## 输入格式

第一行包含一个整数 $n$（$3 \leq n \leq 100$），代表队伍成员数。  
第二行包含 $n+1$ 个实数 $p_i$（$0 \leq i \leq n, 0 \leq p_i \leq 1$），表示若队中正好有 $i$ 名曾参加过决赛的成员时，该队获得奖牌的概率。并且 $p_i \leq p_{i+1}$ 对于所有 $0 \leq i \leq n-1$ 都成立，这些实数的小数点后不超过 6 位。

## 输出格式

输出一个实数，表示如果采用最优策略，每年平均获得奖牌数量的期望值。结果的绝对或相对误差需不超过 $10^{-6}$。

## 样例

### 样例输入 #1

```text
3
0.115590 0.384031 0.443128 0.562356
```

### 样例输出 #1

```text
0.4286122500
```

### 样例输入 #2

```text
3
1 1 1 1
```

### 样例输出 #2

```text
0.9999999999
```

## 提示

在第二个测试点，无论队伍组成如何，获奖都已成定局。

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：CF97C 题解

- 作者：aberter0x3f（UID 207996）
- 发布时间：2021-07-05 08:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zoa3dkz1

今天模拟赛正好出了这道题，分享一种考场上写的做法。

考虑每种操作所能增加或减少多少个还能参加一次比赛的人数，我们设第 $i$ 种操作所增加的人数为 $b_i$，则：
$$
b_i=\begin{cases}n&i=1\\b_{i-1}-2 &\text{otherwise}.\end{cases}
$$
分析样例可得，最优策略一定是一个 $b_i>0$ 的 $i$ 操作和一个 $b_j<0$ 的 $j$ 操作不断交替，然后一直循环下去。根据贪心思想，因为数据保证 $p_i<p_j$，我们要让 $j$ 操作尽量的多。我们要让每次循环后的次数为 $1$ 的人数均不变，换句话说，$i$ 操作是为 $j$ 操作「提供」次数为 $1$ 的人数。计算方程
$$
xb_i+yb_j=0,
$$
可得出其中一个解是
$$
\begin{cases}x=-b_j\\y=b_i.\end{cases}
$$
如果按着这个循环不断重复无穷遍，则平均概率为：
$$
\frac{-b_jp_i+b_ip_j}{-b_j+b_i}.
$$
则答案为：
$$
\max_{i\in\{i|b_i>0\}}\max_{j\in\{j|b_j<0\}}\frac{-b_jp_i+b_ip_j}{-b_j+b_i}
$$
另外有一种情况需要特判，就是存在一个 $k$ 使得 $b_k=0$ 的情况，当 $b_k=0$ 时我们可以只选择一种操作不断重复，平均概率为 $p_k$。这种情况下的答案为 $\max\{\text{原答案},p_k\}$。

```cpp
signed main() {
  n = in;
  int nowone = n;
  rep(i, 0, n) {
    lf p;
    cin >> p;
    if (nowone > 0)
      zheng.insert({nowone, p});
    else if (nowone == 0)
      ans = p;
    else
      fu.insert({nowone, p});
    nowone -= 2;
  }
  each(z, zheng) {
    each(f, fu) {
      lf res = (f.gx * z.one + z.gx * (-f.one)) / (z.one - f.one);
      up(ans, res);
    }
  }
  printf("%.12LF\n", ans);
  return 0;
}
```

---

### 题解 2：题解 CF97C 【Winning Strategy】

- 作者：Brioche（UID 61672）
- 发布时间：2018-10-30 22:19
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3bavqmzu

### [blog](https://www.cnblogs.com/terribleterrible/p/9827558.html)

各种原因今天爆0...QAQ

首要原因就是这道杠了两个多小时的T1.

最开始没有给样例解释,手玩了好久的样例发现怎么也凑不出,后来才知道是无穷的,凑得出才怪了.

其实给了样例解释之后就暗示这题可以二分逼近答案.

由于考试的时候给的题面是:

一些有两滴血的人站在一起,有n种刀,砍一刀可以获得一定的权值,最大化这个权值比上死掉的人.

所以之后都是这样描述的.

此题有三种方法:

### 倍增floyd

关于倍增floyd可以看[幸福路径](https://www.luogu.org/problemnew/show/P4308)
和[CF147B Smile House](https://www.luogu.org/problemnew/show/CF147B)

看到题这个算法就在脑子中间闪过,然而,,,仅仅是闪过而已.

先处理出转移矩阵,$mat[c][i][j]$表示走$2^c$步,剩余i个1滴血随从转移到j个1滴血的随从的最小值.

但如果你每次只砍一排,然后接着再换一批新的再砍一排,以此无限地砍下去,那么状态是无限的.是无限的吗?

考虑缩减状态数.显然当我们的人数在2n以内,都是必须要保留的.超过2n我们可以先砍掉.由于是无穷,所以我们的1滴血的人数可以是负数,因为可以忽略前面几项,前面几次操作可以都是增加1滴血的人数的.

于是直接倍增就好了

```cpp
#include<cstdio>
#include<cstring>
#include<iostream>
#include<cmath>
#include<algorithm>
#include<queue>
#define maxn 205
#define ll long long
using namespace std;
int n,cur,pre,m,cnt;
double inf,p[maxn],ans,tim;
struct matrix
{
    double a[maxn][maxn];
    void init(){memset(a,0xc2,sizeof(a));}
    double* operator [] (int x){return a[x];}
    matrix operator * (matrix x)
        {
            matrix y;y.init();
            for(int i=1;i<=m;i++)
                for(int j=1;j<=m;j++)
                    for(int k=1;k<=m;k++)
                        if(a[i][k]!=inf&&x[k][j]!=inf)
                            y[i][j]=max(y[i][j],a[i][k]+x[k][j]);
            return y;
        }
}mat[35],f;
int main()
{
    //freopen("blasphemy.in","r",stdin);
    //freopen("blasphemy.out","w",stdout);
    cin>>n;m=n<<1;
    for(int i=0;i<=n;i++)scanf("%lf",&p[i]);
    for(int i=0;i<=30;i++)mat[i].init();f.init();
    inf=f[0][0];f[0][0]=0;
    for(int i=0;i<=m;i++)//转移矩阵
        for(int j=0;j<=n;j++)
        {
            int k=i+n-j-j;
            if(i-j>=0&&k>=0&&k<=m)mat[0][i][k]=max(mat[0][i][k],p[j]);
        }
    cnt=1;pre=1;
    for(int c=1;cnt<=30;c<<=1,cnt++)
    {
        for(int i=0;i<=m;i++)
            if(f[cur][i]!=inf)
            {
                for(int j=0;j<=m;j++)
                    if(mat[cnt-1][i][j]!=inf)
                        f[pre][j]=max(f[pre][j],f[cur][i]+mat[cnt-1][i][j]);
                f[cur][i]=inf;
            }
        tim+=c;mat[cnt]=mat[cnt-1]*mat[cnt-1];swap(cur,pre);
        for(int i=0;i<=m;i++)ans=max(ans,f[cur][i]/tim);
    }
    printf("%.10lf\n",ans);
    return 0;
}

```
### 分数规划

最后我们是要得到最大的ans使得下面的式子恒成立,ans越小越有可能合法.
$$ans<=\frac{a_0p_0+a_1p_1+a_2p_2+...}{a_0+a_1+a_2+...}\\
a_0(ans-p_0)+a_1(ans-p_1)+...<=0$$

像上面处理转移矩阵一样建图,二分ans,跑出负环说明合法(因为可以在负环上面无限绕),check更大的ans
```cpp
#include<cstdio>
#include<cstring>
#include<iostream>
#include<cmath>
#include<algorithm>
#include<queue>
#define maxn 305
#define maxm 500005
#define ll long long
using namespace std;
int n,vis[maxn],o[maxn],cn[maxn],nxt[maxm],head[maxn];
int to[maxm],cnt,m;
double p[maxn],mid,w[maxm],dis[maxn];
const double eps=1e-10;
queue<int> q;
void add(int u,int v,double ww)
{
    nxt[++cnt]=head[u];head[u]=cnt;
    to[cnt]=v;w[cnt]=ww;
}
bool spfa(int s)
{
    dis[s]=0;while(!q.empty())q.pop();
    q.push(s);vis[s]=1;
    while(!q.empty())
    {
        int u=q.front();q.pop();++cn[u];
        vis[u]=1;o[u]=0;if(cn[u]==m)return 1;
        for(int i=head[u];i;i=nxt[i])
        {
            int v=to[i];
            if(dis[v]>dis[u]+w[i]+mid)
            {
                dis[v]=dis[u]+w[i]+mid;
                if(!o[v])q.push(v),o[v]=1;
            }
        }
    }
    return 0;
}
bool check()
{
    memset(o,0,sizeof(o));
    memset(vis,0,sizeof(vis));
    memset(cn,0,sizeof(cn));
    for(int i=0;i<=m;i++)dis[i]=1e15;
    for(int i=0;i<=m;i++)
        if(!vis[i])if(spfa(i))return 1;
    return 0;
}
int main()
{
    //freopen("blasphemy.in","r",stdin);
    //freopen("blasphemy.out","w",stdout);
    cin>>n;m=n*2;
    for(int i=0;i<=n;i++)scanf("%lf",&p[i]);
    for(int i=0;i<=m;i++)
        for(int j=0;j<=n;j++)
        {
            int k=i+n-j-j;
            if(k>0&&k<=m)add(i,k,-p[j]);
        }
    double l=0,r=1;
    while(r-l>eps)
    {
        mid=(l+r)*0.5;
        if(check())l=mid;
        else r=mid;
    }
    printf("%.10lf\n",l);
    return 0;
}

```
### 结论

每一种p对应一种修改:$p_i$表示增加了场上$n-2i$个1血人数,于是我们要是他们一直循环下去得到一个最优解,其实就是求,每个背包有个重量$n-2i$,价值$p_i$,要求重量和为0.

这个结论其实考场上也yy了,只是觉得肯定是错的于是去想怎么合并多个符号相同的价值.其实完全是不要考虑的,因为一定是一个正数和一个负数是最优的,(不知道证明,感性理解).于是我们只要枚举一个正的,一个负的,直接算他们的$(w[i]p[j]+w[j]p[i])/(w[i]+w[j])$的最大值就可以了.
```cpp
#include<cstdio>
#include<cstring>
#include<iostream>
#include<cmath>
#include<algorithm>
#include<queue>
#define maxn 205
#define ll long long
using namespace std;
int n;
double c[maxn],p[maxn],ans;
int main()
{
    //freopen("blasphemy.in","r",stdin);
    //freopen("blasphemy.out","w",stdout);
    cin>>n;
    for(int i=0;i<=n;i++)scanf("%lf",&p[i]);
    for(int i=0;i<=n;i++)c[i]=fabs(n-2*i);
    for(int i=0;i<=(n-1)/2;i++)
        for(int j=(n-1)/2+1;j<=n;j++)
            ans=max(ans,(c[j]*p[i]+c[i]*p[j])/(c[j]+c[i]));
    printf("%.12lf",ans);
    return 0;
}

```

---

### 题解 3：CF97C题解

- 作者：Q1_Only（UID 1004460）
- 发布时间：2026-11-09 13:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/45ymeneq

[传送门](https://www.luogu.com.cn/problem/CF97C)

[CodeForces 传送门](https://codeforces.com/contest/97/problem/C)

:::::success[解题思路]

这篇题解做法比较暴力，简单优化后时间复杂度为 $O(n^4)$，比其他几篇都要慢一点，但是更好想到，也可过。

::::info[大致题意]

有无限多期队伍，每期队伍恰好有 $n$ 人。第 $k$ 期派出 $a_k$ 名老手，其余 $n - a_k$ 名是新手。

每期结束后，老手的数量变化为净增加 $n - 2a_k$。

求最大无限期平均概率。

::::

::::info[主要思路]{open}

因为老手数量净变化为 $n - 2a_k$，所以

- 若 $a_k < \frac{n}{2}$，老手数量增加。最多经过 $n$ 期就能积累足够多的老手。
- 若 $a_k > \frac{n}{2}$，老手数量减少。这是一个“消耗”老手的过程。
- 若 $a_k = \frac{n}{2}$（当 $n$ 为偶数时），老手数量不变。

不难发现，最优解的形态一定是一个**循环**。因为状态数最多只有 $n+1$ 种，最优循环的长度一定不超过 $n+1$。因此，我们可以直接枚举操作！

::::

::::info[具体实现]

1. `Dp1[k][j]` 代表经过 $k$ 期，使得待命老手人数净增加至少 $j$ 名时，能获得的最大概率和；只考虑 $a_i < \frac{n}{2}$ 的情况；
2. `Dp2[k][j]` 代表经过 $k$ 期，使得待命老手人数净消耗最多 $j$ 名时，能获得的最大概率和；只需考虑 $a_i > \frac{n}{2}$ 的情况。

最后，枚举 $k_1$（积累老手的期数）和 $k_2$（消耗老手的期数），找到一个匹配的 $j$。拼凑起来的平均概率为：

$$
 \frac{Dp1_{k_1,j} + Dp2_{k_2,j}}{k_1 + k_2} 
$$

取所有可能组合的最大值即可。

当 $n$ 为偶数时，我的代码在 DP 部分没有处理 $n$ 为偶数时的情况，输出时记得将 DP 得到的最大值与 $p_{\frac{n}{2}}$ 比较一下。

时间复杂度为 $O(n^4)$，可过。

::::

:::::

::::warning[注意事项]
- 输入的 $p_i$ 数组是 $n+1$ 个；
- 第一轮必定全是新手，但这在无限长时间的平均下不影响极值，不要想多了；
- 答案有精度要求。
::::

::::success[参考代码]

提醒：我这个代码固定了 $k$ 和 $j$ 的枚举范围。如果分别改成 $n$ 和 $n^2$，时间复杂度即为 $O(n^4)$。

[CodeForces 提交记录](https://codeforces.com/contest/97/submission/395357656)

```cpp
#include <iostream>
#include <iomanip>
using namespace std;
int n;
double a[105];
double E = 0;
double Dp1[105][10005];
double Dp2[105][10005];
int main() {
	//freopen("strategy.in", "r", stdin);
	//freopen("strategy.out", "w", stdout);
	ios::sync_with_stdio(false);
	cout << fixed << setprecision(10);
	cin >> n;
	for (int i = 0; i <= n; i++) cin >> a[i];
	for (int k = 0; k <= 100; k++) for (int j = 0; j <= 10001; j++) Dp1[k][j] = Dp2[k][j] = -1e18;
	Dp1[0][0] = Dp2[0][0] = 0;
	for (int k = 1; k <= 100; k++) 
		for (int i = 0; i * 2 < n; i++) 
			for (int j = 10000; j >= n - 2 * i; j--) {
				Dp1[k][j] = max(Dp1[k - 1][j], max(Dp1[k][j + 1], max(Dp1[k][j], Dp1[k - 1][j - (n - 2 * i)] + a[i])));
			}
	for (int k = 1; k <= 100; k++) 
		for (int i = n / 2 + 1; i <= n; i++) 
			for (int j = 10000; j >= 2 * i - n; j--) 
				Dp2[k][j] = max(Dp2[k - 1][j], max(Dp2[k][j - 1], max(Dp2[k][j], Dp2[k - 1][j - (2 * i - n)] + a[i])));
	for (int k1 = 1; k1 <= 100; k1++) 
		for (int k2 = 1; k2 <= 100; k2++) 
			for (int j = 0; j <= 10000; j++) {
				E = max(E, ((Dp1[k1][j] + Dp2[k2][j]) / (k1 + k2)));
			}
				
	E = max(E, a[n / 2]);
	cout << E;
	return 0;
}
```
::::

---

### 题解 4：CF97C题解

- 作者：zhantaiming2014（UID 1056883）
- 发布时间：2026-10-26 20:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l645zdxf

:::::info[0.题意]
::::info[原题传送门]
[洛谷](https://www.luogu.com.cn/problem/CF97C)

[CF](https://codeforces.com/problemset/problem/97/C)
::::
给你 $n$ 及 $n+1$ 个概率 $p_0,p_1,p_2,\dots,p_n$。求最大的概率 $P$，使得存在一组 $k_0,k_1,k_2,\dots,k_n$，满足 $\sum_{i=0}^{n}k_i(n-2i)\ge0$ 且 $\sum_{i=0}^{n}k_i(p_i-P)\ge0$。

转化部分：将无穷转化为循环；将初始为 $0$ 转化为已参加过一次决赛的人数为无穷大。
:::::
:::::info[1.题解]
发现所求的概率满足单调性，所以可以二分。二分函数要判断一个概率是否能达到。对于每一个 $i$，可以尝试将 $n-2\times i$（下文记作 $a_i$）和 $p_i-P$（下文记作 $p'_i$）的正负分类。

::::info[1.1.正负分类]
- **类型 1**：$a_i>0$ 且 $p'_i>0$。单独取 $k_i=1$ 即同时满足两个约束，直接可行。
- **类型 2**：$a_i>0$ 且 $p'_i<0$。提供资源 $a_i$，但损失收益 $|p'_i|$。
- **类型 3**：$a_i<0$ 且 $p'_i>0$。消耗资源 $|a_i|$，但获得收益 $p'_i$。
- **类型 4**：$a_i<0$ 且 $p'_i<0$。同时恶化两个约束，从任何解中删去它都不会使约束变差，故最优解不含类型 4。
::::

这道题不难发现最多只有两个下标 $i,j$ 对应的 $k_i,k_j$ 不为 $0$。

::::info[1.2.只选两种的证明]
只需考虑类型 2 与类型 3 的混合。对类型 2 定义**单位资源代价**

$$
c_i=\frac{|p'_i|}{a_i}>0,
$$

对类型 3 定义**单位资源收益**

$$
r_i=\frac{p'_i}{|a_i|}>0.
$$

设一组可行解中类型 2 提供的总资源为 $S_2=\sum_{i\in T_2}k_i a_i$，类型 3 消耗的总资源为 $S_3=\sum_{i\in T_3}k_i|a_i|$。资源约束即 $S_2\ge S_3$；收益约束即

$$
\sum_{i\in T_3}k_i p'_i-\sum_{i\in T_2}k_i|p'_i|\ge0.
$$

令

$$
\bar c=\frac{\sum_{i\in T_2}k_i|p'_i|}{S_2},\qquad
\bar r=\frac{\sum_{i\in T_3}k_i p'_i}{S_3}
$$

分别为按 $k_i a_i$、$k_i|a_i|$ 加权的平均单位代价与平均单位收益，则收益约束等价于 $\bar r S_3\ge\bar c S_2$。结合 $S_2\ge S_3$ 得 $\bar r\ge\bar c$。又因为 $\bar c\ge c^*=\min_{i\in T_2}c_i$、$\bar r\le r^*=\max_{i\in T_3}r_i$，所以

$$
r^*\ge\bar r\ge\bar c\ge c^*.
$$

于是取 $i^*=\arg\min_{i\in T_2}c_i$、$j^*=\arg\max_{j\in T_3}r_j$，令

$$
k_{i^*}=|a_{j^*}|,\qquad k_{j^*}=a_{i^*},
$$

其余 $k_i=0$。此时

- 资源：$|a_{j^*}|a_{i^*}+a_{i^*}a_{j^*}=|a_{j^*}|a_{i^*}-a_{i^*}|a_{j^*}|=0\ge0$；
- 收益：$|a_{j^*}|(-|p'_{i^*}|)+a_{i^*}p'_{j^*}=a_{i^*}|a_{j^*}|\left(r^*-c^*\right)\ge0$；
- 非零性：$a_{i^*}>0$、$|a_{j^*}|>0$，故 $k_{i^*},k_{j^*}>0$。

即只用两个下标即可构造出满足两个约束的非零解。若原解只含类型 2 或只含类型 3，则只能取 $k\equiv0$，此时收益为 $0$，二分判定为不可行（除非存在类型 1 项），与上述结论一致。
::::

因此我们只要分别选择类型 $2$ 和 类型 $3$ 中 $|\frac{p'_i}{a_i}|$ 最小和最大的即可。

注意，当 $n$ 为偶数时，答案还需与 $p_{\frac n2}$ 取最大值。（即 $a_i$ 为零时）。

::::info[1.3.时间复杂度分析]
二分函数中可以用 $O(n)$ 时间完成，浮点数二分次数为 $O(\log(1/\varepsilon))$，总时间复杂度为 $O(n \log(1/\varepsilon))$，在本题可以通过
::::
:::::
:::::info[2.代码]
在 Codeforces 上本代码可以通过。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef long double ld;
const ld eps = 1e-8;
int n;
ld p[105];
int a[105];
bool check(ld mid) {
	for (int i = 0; i <= n; i++) {
		a[i] = n - 2 * i;
	}
	for (int i = 0; i <= n; i++) {
		p[i] -= mid;
	}
	ld mx_low_0 = 1000, mx_up_0 = 0.0;
  //这里的mx_low_0是上面说的min，这里的mx_up_0是上面说的max
	for (int i = 0; i <= n; i++) {
		if (p[i] > 0 && a[i] > 0) {
			//恢复
			for (int i = 0; i <= n; i++) {
				p[i] += mid;
			}
			return 1;
		}
		if (p[i] < 0 && a[i] > 0){
			mx_low_0 = min(mx_low_0, abs(p[i]) / abs(a[i]));
		}
		if (p[i] > 0 && a[i] < 0) {
			mx_up_0 = max(mx_up_0, abs(p[i]) / abs(a[i]));
		}
		if (p[i] < 0 && a[i] < 0) continue;
	}
	//恢复
	for (int i = 0; i <= n; i++) {
		p[i] += mid;
	}
	if (mx_up_0 > mx_low_0) return 1;
	return 0;
}
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n;
	for (int i = 0; i <= n; i++) {
		cin >> p[i];
	}
	ld l = 0.0, r = 1.0, ans = 0.0;
	while (r - l > eps) {
		ld mid = (l + r) / 2;
		if (check(mid)) {
			l = mid;
			ans = mid;
		} else {
			r = mid;
		}
	}
	cout << fixed << setprecision(7) << max(ans, p[n / 2]) << "\n";
	return 0;
}
```
:::::

关于 AI 的使用说明：本文使用了 deepseek 进行相关证明，并已经作者验证。

---

### 题解 5：CF97C 题解

- 作者：dAniel_lele（UID 116664）
- 发布时间：2024-05-09 23:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9aqakmp1

考虑二分最后的极限值，显然要想取到极限需要最后进入一个循环。

设目前的基准“参加过一次的人数”为 $0$。每次派出一个 $j$ 个新人，$n-j$ 个已参加过的人会让人数变化 $n-2j$。考虑 $dp_i$ 表示目前相对基准参加过一次的人数为 $i$ 时选择方案 $p_x-mid$ 之和的最大值。连边找是否有正环即可。

注意到总会有一种方案使得参加过一次的人数波动不超过 $n$（即，可以选择相对基准人数绝对值变小/符号反号），于是可以只在 $[-n,n]$ 之间 dp。

总复杂度 $O(n^3\log n)$。

```cpp
#include <bits/stdc++.h>
#define int long long
#define double long double
using namespace std;
const double eps=1e-10;
double p[205];
double dp[205];
signed main(){
	int n; cin>>n; for(int i=0;i<=2*n;i+=2) cin>>p[i];
	double l=0,r=1;
	while(l<r-eps){
		double mid=(l+r)/2;
		for(int i=0;i<=2*n;i++) dp[i]=-1e18;
		dp[n]=0;
		for(int i=1;i<=n;i++){
			for(int j=0;j<=2*n;j++){
				for(int k=-n;k<=n;k+=2){
					if(j+k>=0&&j+k<=2*n){
						dp[j+k]=max(dp[j+k],dp[j]+p[k+n]-mid);
					}
				}
			}
		}
		if(dp[n]>0) l=mid;
		else r=mid;
	}
	cout<<fixed<<setprecision(10)<<l;
	return 0;
}
```

---

