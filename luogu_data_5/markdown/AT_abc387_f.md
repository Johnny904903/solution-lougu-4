# AT_abc387_f [ABC387F] Count Arrays

- 难度：提高+/省选−（difficulty=5）
- 标签：树形 DP, 拓扑排序, Tarjan
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc387_f

## 题目描述

给定正整数 $N, M$ 以及长度为 $N$ 的数列 $A=(A_1,A_2,\dots,A_N)$，其中每个元素均为 $1$ 以上 $N$ 以下的整数。

请计算满足以下条件且每个元素均为 $1$ 以上 $M$ 以下整数的长度为 $N$ 的数列 $x=(x_1,x_2,\dots,x_N)$ 的数量，并将结果对 $998244353$ 取模。

- 对于所有 $i\ (1 \leq i \leq N)$，满足 $x_i \leq x_{A_i}$

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$  
> $A_1$ $A_2$ $\dots$ $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3 3
2 1 1
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
4 9
1 1 1 1
```

### 样例输出 #2

```text
2025
```

### 样例输入 #3

```text
10 5
9 4 5 5 4 2 1 5 7 2
```

### 样例输出 #3

```text
10010
```

## 提示

### 约束条件

- $1 \leq N, M \leq 2025$
- $1 \leq A_i \leq N$
- 输入中的所有值均为整数

### 样例解释 1

满足条件的数列 $x$ 有 $(1,1,1)$、$(2,2,1)$、$(2,2,2)$、$(3,3,1)$、$(3,3,2)$、$(3,3,3)$，共 6 种。

翻译由 DeepSeek R1 完成

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_abc387_f [ABC387F] Count Arrays

- 作者：_smh_（UID 1799036）
- 发布时间：2026-11-09 19:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ciwpk01m

$\def qwq{审核题解，管理员辛苦了！}$ 题目传送门：[洛谷](https://www.luogu.com.cn/problem/AT_abc387_f) /[AT](https://atcoder.jp/contests/abc387/tasks/abc387_f)。\
事情的起因是我没看见 $M \le 2025$ 这个限制，因此本文讨论的是 $M \le 10^9$ 的做法，官方做法请看其它题解。

### 题目分析：

- 首先建树是肯定需要的，让每一个 $A_i$ 向 $i$ 建一条有向边，不难发现这是一个基环树森林，问题也就变为了求所有叶子节点值小于等于父节点的方案数。
- 接下来考虑单独一个基环树，结果等于每个树的方案数之积（不同基环树之间无相互影响）。
- 令 $x_{u,t}$ 表示 $u$ 节点值为 $t$ 时当前子树方案数。转移比较简单，$x_{u,t}=\prod_{v\in son(u)}\left(\sum_{s=1}^{t} x_{v,s}\right)$，就是每一个子树的方案数之积。
- 考虑用 NTT 优化，令 $dp_{u,i}$ 表示 $u$ 节点多项式的 $i$ 次项系数，其中的多项式是 $x_{u,t}$ 与方案数的表达式，也就是将节点取值带入多项式计算能得出方案数。
- 如果你没看懂，举个例子：一个叶子 $u$，它的值无论是多少，方案数都是 $1$，因此多项式就是 $t=0t^{2025}+...+0t+1$，因此只有 $dp_{u,0}=1$，也就是 $0$ 次项系数为 $1$，其它均为 $0$。
- 这样，节点 $u$ 的多项式就是每个儿子节点的多项式的前缀和的乘积（前缀和对应原转移的 $\sum_{s=1}^{t} dp_{v,s}$，乘积对应 $\prod_{v\in son(u)}$）。
- 至此我们通过 $O(n^2\log n)$ 的做法通过了此题，复杂度优化了 `棍母`，码量 $+=\infty$。
- ::::info[到此为止？]
  这个做法看着像是是有前途的，我肯定优化不了，因此我去问了 gpt，它说能将复杂度降到小于 $n^2$。

  :::info[GPT 的解释：]
  可以做到严格次二次。对任意树形，重链分块、局部泰勒展开和快速矩阵乘法可以做到 $(O_\varepsilon(N^{13/8+\varepsilon}))$ 次模域运算，复杂度不随 $M$ 增长。指数用到了任意域上 $\omega\le 9/4$ 的矩阵乘法结果。（[arxiv.org](https://arxiv.org/pdf/2611.09716#1)）\
  关键是一整段重链只做一次大多项式转移。段内的转移先合成低阶微分算子，再用同一张小矩阵批量处理输入多项式的局部展开。

  ### 换基底，把前缀和变成移位

  原题做法：设 $F_{u,t}$ 是 $u$ 的子树中，根的取值至多为 $t$ 的方案数，则

  $$
  F_u=S\left(\prod_{v\in son(u)}F_v\right),
  S_{f_t}=\sum_{i=1}^{t}f(i).
  $$

  最后求各根的 $F_{r,m}$ 并相乘。

  用上升二项式基底 $b_{k,t}=\binom{t+k-1}{k}$，把 $\sum_k c_k b_{k,t}$ 表示成 $g(z)=\sum_k c_k z^k$。因为

  $$
  S_{b_k}=b_{k+1},t b_k=(k+1)b_{k+1}-k b_k,
  $$

  所以前缀和对应乘 $z$，乘 $t$ 对应算子

  $$
  D=z+(z^2-z)\frac{d}{dz}.
  $$

  纯链因此可以直接给出 $\binom{M+\ell-1}{\ell}$。而一般重链上，记 $Q_{u,t}$ 为所有轻儿子的 $F_{v,t}$ 的乘积，那么节点 $u$ 的转移就是 $g\mapsto z Q_{u,D} g$。

  ### 矩阵处理整段重链

  给节点赋权 $w_u=1+\sum_{v \in{son}_{\text{light}}(u)}|{size}(v)|$。一段总权不超过 $B$ 的重链，合成算子 $L$ 的微分阶数至多 $B$，且它至多把多项式次数提高 $B$。\
  对任意采样点 $a$，取

  $$
  g_a=g\bmod(z-a)^{2B}.
  $$

  每求一次导数，零点重数至多下降 $1$，因此

  $$
  Lg\equiv Lg_a\pmod{(z-a)^B}.
  $$

  这里最有用的是，每个 $g_a$ 都以同一个全局变量 $z$ 的幂基底表示，次数小于 $2B$。于是所有 $Lg_a$ 都能用同一张 $O(B)\times O(B)$ 的矩阵乘出来。若整条重链链头的子树大小为 $s$，取 $O(s/B)$ 个采样点，最后用多项式 CRT 恢复 $Lg$。取余和恢复用乘积树，合计 $\widetilde O(s)$。（[mathexp.eu](https://mathexp.eu/bostan/publications/BeBoHo12.pdf)）\
  这张矩阵也能分治构造。对总权为 $w$ 的算子，有

  $$
  L(z^k)=\sum_{j=0}^{w}p_j(k)z^{k+j},\deg p_j\le w.
  $$

  这是因为 $D$ 作用在 $z^k$ 上只产生两个相邻次数，系数都是 $k$ 的一次式。于是矩阵的每条对角线都能从 $O(w)$ 个连续样本插值，并延长到合并所需的列数。合并两段时，把延长后的作用矩阵相乘即可，整块构造耗时 $\widetilde O(B^\omega)$。而单节点的列可以通过在 $t=0,-1,-2...$ 上做二项式变换、点乘 $Q_u$、再逆变换来生成（因为 $b_k(-i)=(-1)^k\binom{i}{k}$）。

  ### 证明复杂度：

  一条重链上的权重之和恰好等于链头的子树大小 $s$。取 $B=\lceil\sqrt s\rceil$，按总权贪心分块，得到 $O(\sqrt s)$ 块。单个权重超过 $B$ 的节点直接做一次多项式乘法和前缀和。其余每块的采样点数和矩阵维度都是 $O(\sqrt s)$，所以整条链耗时

  $$
  \widetilde O\left(s^{(\omega+1)/2}\right).
  $$

  每个点只会被计入 $O(\log N)$ 个重链链头的子树，因为跨一条轻边，子树大小至少减半。对所有重链求和即得 $\widetilde O(N^{(\omega+1)/2})$。最后用 $b_k(M)$ 线性求值即可。
  :::

  这样最劣情况是一颗梳子树，即一条长主链，沿途每个节点各挂一个叶子，复杂度会降到 $O(n^{1.904})$（我不知道为啥反正是 gpt 说的 qwq）。\
  代码我让它写了一版，应该没问题。\
  [GPT 代码](https://atcoder.jp/contests/abc387/submissions/80743012)为[目前最优解](https://atcoder.jp/contests/abc387/submissions?f.LanguageName=\&f.Status=AC\&f.Task=abc387_f\&f.User=\&orderBy=time_consumption)。
  ::::

### 代码实现：

- 用一个能处理前缀和与乘积的 NTT。
- 以环的每一个点为根做一遍。
- 标准 Bernoulli 约定 $B_1=-\frac12$，但前缀和公式 $\sum_{s=1}^t s^k=\frac{1}{k+1}\sum_{j=0}^{k}\binom{k+1}{j}B_j^+,t^{k+1-j}$ 需要 $B_1^+=+\frac12$（$B_1$ 的符号为 $+$）。因此代码在计算完后对 $B_1^+$ 取负了。
- 其它细节详见代码与注释。

:::info[code：]
没想到吧，我居然写了代码。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353,G=3,N=2050,M=1<<13;
int n,m,A[N],du[N];//du出度;
int dp[N][N],dplen[N];//dp[i][j]第i个点多项式的j次项系数,dplen多项式长度
int ntt_a[M],ntt_b[M];//NTT
int buf1[N],buf2[N],buf3[N];//暂时存储当前累计多项式的数组
int jc[N+5],njc[N+5],bern[N+5];//jc阶乘,njc阶乘逆元,bern存Bernoulli数
int c_buf[N],e_buf[N],cr_buf[N],conv_buf[2*N];//Bernoulli部分
/*
c_buf[i]=多项式i次项系数×i!
e_buf[i]=bern[i]/(i!)
cr_buf[i] 下标翻转的c_buf数组,卷积用
conv_buf[i]=cr_buf[i]*e_buf[i]的卷积结果
*/
int order[N],cyc[N];//order遍历顺序,cyc存环上元素下标
vector<int>g[N];
bool vis[N],h[N];//vis是否访问过,h是否在环上
int qpow(int x,int y)
{
    int res=1;
    while(y)
    {
        if(y&1)
            res=res*x%mod;
        x=x*x%mod;
        y>>=1;
    }
    return res;
}
void ntt(int*a,int n,bool flag)//flag 正/逆DFT
{
    for(int i=1,j=0;i<n;i++)
    {
        int bit=n>>1;
        for(;bit&j;bit>>=1)
            j^=bit;
        j^=bit;
        if(i<j)
            swap(a[i],a[j]);
    }
    for(int len=2;len<=n;len<<=1)
    {
        int wlen=qpow(G,(mod-1)/len),half=len>>1;;//计算本原len次单位根,half基2分治
        if(flag)
            wlen=qpow(wlen,mod-2);//转逆元
        for(int i=0;i<n;i+=len)
        {
            int w=1;//旋转因子
            for(int k=0;k<half;k++)
            {
                int u=a[i+k],v=a[i+k+half]*w%mod;
                a[i+k]=u+v;
                if(a[i+k]>=mod)
                    a[i+k]-=mod;
                a[i+k+half]=u-v;
                if(a[i+k+half]<0)
                    a[i+k+half]+=mod;
                w=w*wlen%mod;
            }
        }
    }
    if(flag)//逆DFT需要的/n
    {
        int inv_n=qpow(n,mod-2);
        for(int i=0;i<n;i++)
            a[i]=a[i]*inv_n%mod;
    }
}
int poly_mul(const int*a,int la,const int* b,int lb,int*out)//a,b多项式相乘
{
    if(la==0||lb==0)
        return 0;
    int rl=la+lb-1,n=1;
    while(n<rl)//把n翻倍到不小于rl的最小2的幂,因为NTT蝶形运算要求数组长度是2的幂。
        n<<=1;
    for(int i=0;i<n;i++)//多余位置用0补位
    {
        ntt_a[i]=(i<la)?a[i]:0;
        ntt_b[i]=(i<lb)?b[i]:0;
    }
    ntt(ntt_a,n,0);//正DFT
    ntt(ntt_b,n,0);
    for(int i=0;i<n;i++)
        ntt_a[i]=ntt_a[i]*ntt_b[i]%mod;//系数直接相乘
    ntt(ntt_a,n,1);//逆DFT
    for(int i=0;i<rl;i++)
        out[i]=ntt_a[i];
    return rl;
}
int poly_eval(const int*a,int la,int t)//计算a多项式变量为t时的值
{
    int v=0;
    for(int i=la-1;i>=0;i--)
        v=(v*t+a[i])%mod;
    return v;
}
void ycl()//预处理阶乘
{
    jc[0]=1;
    for(int i=1;i<=N;i++)
        jc[i]=jc[i-1]*i%mod;
    njc[N]=qpow(jc[N],mod-2);
    for(int i=N;i;i--)
        njc[i-1]=njc[i]*i%mod;
    bern[0]=1;
    for(int i=1;i<N;i++)
    {
        int s=0;
        for(int k=0;k<i;k++)
        {
            int c=jc[i+1]*njc[k]%mod*njc[i+1-k]%mod;
            s=(s+c*bern[k])%mod;
        }
        bern[i]=(mod-s*qpow(i+1,mod-2)%mod)%mod;
    }
    bern[1]=(mod-bern[1])%mod;//取反
}
int poly_sum(const int* a,int la,int*out)//对多项式a求前缀和
{
    int d=la-1;
    for(int k=0;k<=d;k++)
        c_buf[k]=a[k]*jc[k]%mod;
    for(int r=0;r<=d;r++)//Bernoulli因子
        e_buf[r]=bern[r]*njc[r]%mod;
    for(int i=0;i<=d;i++)//反序cr
        cr_buf[i]=c_buf[d-i];
    poly_mul(cr_buf,d+1,e_buf,d+1,conv_buf);//大力NTT卷积
    out[0]=0;
    for(int m=1;m<=d+1;m++)
        out[m]=conv_buf[d+1-m]*njc[m]%mod;//还原时除以原先乘的阶乘
    return d+2;//前缀和把多项式次数加了1,系数个数=次数+1,因此+2
}
signed main()
{
    ycl();
    int ord_cnt=0,ans=1;//order的元素个数,ans总方案数
    scanf("%lld%lld",&n,&m);
    for(int i=0;i<n;i++)
    {
        scanf("%lld",&A[i]);
        A[i]--;
        du[A[i]]++;
        g[A[i]].push_back(i);//值向下标建边
    }
    for(int i=0;i<n;i++)//枚举起点,拨叶子找环
    {
        if(du[i]!=0||vis[i])
            continue;
        int u=i;//u为叶子
        while(!vis[u])
        {
            vis[u]=1;
            order[ord_cnt++]=u;//按order处理每个点被处理时所有叶子结点一定被处理完了
            int v=A[u];//v为父亲
            du[v]--;
            if(du[v]==0)
                u=v;
            else
                break;
        }
    }
    for(int i=0;i<n;i++)
        h[i]=!vis[i];
    //非环节点从叶到根DP,处理除环以外所有点
    for(int i=0;i<ord_cnt;i++)
    {
        int u=order[i];
        int cur_len = 1;//当前节点多项式系数个数(不含前导0)
        buf1[0]=1;//至少有一个方案,0次项设为1
        bool first=1;//是否为第一个儿子
        for(int v:g[u])
        {
            int poly_len=poly_sum(dp[v],dplen[v],buf2);//对buf2做前缀和并返回系数长度
            if(first)//第一个儿子就做前缀和再拷贝到buf1即可,其它儿子需要合并
            {
                for(int i=0;i<poly_len;i++)
                    buf1[i]=buf2[i];
                cur_len=poly_len;
                first=0;
            }
            else
            {
                cur_len=poly_mul(buf1,cur_len,buf2,poly_len,buf3);//更改buf3为两多项式乘积,同时返回长度
                for(int i=0;i<cur_len;i++)//不直接传buf1因为同时有修改和查询,加一个中间数组存结果
                    buf1[i]=buf3[i];
            }
        }
        for(int i=0;i<cur_len;i++)
            dp[u][i]=buf1[i];
        dplen[u]=cur_len;
    }
    //处理环并统计答案
    for(int i=0;i<n;i++)
        vis[i]=0;
    for(int i=0;i<n;i++)
    {
        if(!h[i]||vis[i])
            continue;
        int cyc_len=0;//当前环上元素个数
        int u=i;
        cyc[cyc_len++]=i;
        vis[i]=1;
        u=A[i];
        while(u!=i)
        {
            cyc[cyc_len++]=u;
            vis[u]=1;
            u=A[u];
        }
        //找到一个完整环了,处理环上点的多项式
        for(int id=0;id<cyc_len;id++)
        {
            int u=cyc[id],c_len=1;//当前多项式系数个数(同样不含前导0)
            buf1[0]=1;
            bool first=1;//下面多项式合并和上面的差不多,就不注释了
            for(int x:g[u])
            {
                if(h[x])//这里说一下,环上的儿子是不统计的
                    continue;
                int poly_len=poly_sum(dp[x],dplen[x],buf2);
                if(first) 
                {
                    for(int j=0;j<poly_len;j++)
                        buf1[j]=buf2[j];
                    c_len=poly_len;
                    first=0;
                }
                else
                {
                    c_len=poly_mul(buf1,c_len,buf2,poly_len,buf3);
                    for(int j=0;j<c_len;j++)
                        buf1[j]=buf3[j];
                }
            }
            for(int j=0;j<c_len;j++)
                dp[u][j]=buf1[j];
            dplen[u]=c_len;
        }
        //将环上所有点合并到一起,因为取值相同所以不用sum的前缀和
        int poly_len=1;//当前合并时多项式系数个数
        buf1[0]=1;
        bool first=1;
        for(int id=0;id<cyc_len;id++)
        {
            int u=cyc[id];
            if(first)
            {
                for(int j=0;j<dplen[u];j++)
                    buf1[j]=dp[u][j];
                poly_len=dplen[u];
                first=0;
            }
            else
            {
                poly_len=poly_mul(buf1,poly_len,dp[u],dplen[u],buf3);
                for(int j=0;j<poly_len;j++)
                    buf1[j]=buf3[j];
            }
        }
        int ans_len=poly_sum(buf1,poly_len,buf2);//对多项式做前缀和,随便存到一个buf里,接下来带入m值
        ans=(ans*poly_eval(buf2,ans_len,m))%mod;//带入值为m求出方案数,相乘
    }
    printf("%lld\n",ans);//齐活!
    return 0;
}
```
:::

### 复杂度：

每个节点在每次合并时前缀和导致次数 $+1$，相乘只是次数相加，最多 $n$ 次合并。因此每个节点最多贡献 $n$ 的次数，总次数就是在 $n^2$ 量级。

时间复杂度 $O(n^2\log n)$（还有 NTT 的复杂度）。\
空间复杂度 $O(n)$。\
[AC 记录](https://atcoder.jp/contests/abc387/submissions/80746018)。

---

### 题解 2：ABC387F 题解

- 作者：chenxi2009（UID 1020063）
- 发布时间：2025-01-05 09:15
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/3g3752au

## 思路
树形 DP 题。\
数据范围提示 $O(NM)$ 算法。把限制条件看作一张有向图，称一个点 $i$ 受点 $A_i$ 直接限制。从所有 $i$ 向 $A_i$ 连边。\
令 $f_{i,j}$ 为 $X_i$ 的值为 $j$ 时，$i$ 以及所有受它直接或间接限制的点取值的方案数。由加、乘法原理和限制关系易得 $f_{i,j}$ 就是当前情况下所有它的入点的合法方案数的积，即：

$$
f_{i,j}=\prod_{u\ \text{directly reach}\ i}\sum_{k=1}^{j}f_{u,k}
$$
考虑统计 $f_u$ 的前缀和数组 $s_u$，得:
$$
f_{i,j}=\prod_{u\ \text{directly reach}\ i}s_{u,k}
$$

在上面的过程中我们得到了一个图，其中的强连通子图里面的点都是相互限制的，取值必须相等，所以可以直接缩成一个点。缩点之后得到了 DAG，直接拓扑即可。边界条件为 $f_{i,j}=1$。最终的答案为所有无出度的点的情况数的积。

很明显分析到这里有一个 Hack 思路：也许会有一个连通块中存在多个出度为零的点的情况，直接把方案数相乘岂不会重复？

容易证明上述情况不存在。由于每个点只有 1 条出边，构成 $N$ 个点的强连通子图至少需要 $N$ 条边，所以实际上的缩点缩的就是环（边数不足以构成更复杂的强连通分量）。\
接下来每个点只有一条出边，去掉必然存在的自环（否则点数和边数相同，每个点只有一条出边必定成环），剩下每个连通块内的点必然会构成一颗内向树，宏观上看就是一个内向森林。

综上既然每个部分是一颗内向树，即存在一个树根作为唯一出度为零的点，上述情况不会发生。

因为是树，所以除了拓扑还可以树形 DP。

**推荐树形 DP**，因为建图与上面相反（需要是外向树），每个点入度至多为 $1$，不需要处理重边。时间复杂度 $O(NM)$。

**赠品——解析图与样例三调试信息：**

防止有人和我一样变量名打错被硬控。

样例三建图与正确的 $f$ 数组的值，加深并相互靠近的点为同一强连通分量内的点。同时它们也是唯二的内向树根。

答案：$(1+1+1+1+1)\times(1+20+126+480+1375)=10010$。

![](https://cdn.luogu.com.cn/upload/image_hosting/bnao824r.png)

## 代码：树形 DP
```cpp
#include<bits/stdc++.h> 
using namespace std;
const long long MOD = 998244353ll;
int n,m,a[3000],d[3000],co[3000],col,low[3000],dfn[3000],cnt,fa[3000];
long long ans = 1,f[3000][3000],sum;
stack<int>s;
vector<int>e[3000],ne[3000];
void tar(int u){//缩点
	s.push(u),dfn[u] = low[u] = ++ cnt;
	for(auto v : e[u]){
		if(!dfn[v]) tar(v),low[u] = min(low[u],low[v]);
		else if(!co[v]) low[u] = min(low[u],dfn[v]);
	}
	if(low[u] == dfn[u]){
		col ++,co[u] = col;
		while(s.top() != u) co[s.top()] = col,s.pop();
		s.pop();
	}
	return;
}
void sch(int u){//DP
	for(int i = 1;i <= m;i ++) f[u][i] = 1;//初始化
	for(auto v : ne[u]){
		sch(v),sum = 0;
		for(int i = 1;i <= m;i ++){
			sum = (sum + f[v][i]) % MOD;//前缀和
			f[u][i] = f[u][i] * sum % MOD;//状态转移
		}
	}
	return;
}
int main(){
	scanf("%d%d",&n,&m);
	for(int i = 1;i <= n;i ++){
		scanf("%d",&a[i]);
		e[a[i]].push_back(i);//a_i 向 i 建图
	}
	for(int i = 1;i <= n;i ++) if(!dfn[i]) tar(i);
	for(int i = 1;i <= n;i ++){
		int u = co[i];
		for(int j = 0;j < e[i].size();j ++){
			int v = co[e[i][j]];
			if(u != v) ne[u].push_back(v),fa[v] = u,d[v] ++; //缩点后新图连边，统计入度
		}
	}
	for(int i = 1;i <= col;i ++){
		if(!d[i]){//没有入度，这是一个树根
			sch(i),sum = 0;
			for(int j = 1;j <= m;j ++) sum = (sum + f[i][j]) % MOD;//统计方案数之和
			ans = ans * sum % MOD;
		}
	}
	printf("%lld",ans);
	return 0;
}
```
## 代码——DP on DAG
```cpp
#include<bits/stdc++.h> 
using namespace std;
const long long MOD = 998244353ll;
int n,m,a[3000],d[3000],co[3000],col,low[3000],dfn[3000],cnt;
long long ans = 1,f[3000][3000];
stack<int>s;
queue<int>q;
vector<int>e[3000],ne[3000];
void tar(int u){//tarjan 求强连通分量
	s.push(u),dfn[u] = low[u] = ++ cnt;
	for(int i = 0;i < e[u].size();i ++){
		int v = e[u][i];
		if(!dfn[v]) tar(v),low[u] = min(low[u],low[v]);
		else if(!co[v]) low[u] = min(low[u],dfn[v]);
	}
	if(low[u] == dfn[u]){
		col ++;
		co[u] = col;
		while(s.top() != u) co[s.top()] = col,s.pop();
		s.pop();
	}
	return;
}
int main(){
	scanf("%d%d",&n,&m);
	for(int i = 1;i <= n;i ++){
		scanf("%d",&a[i]);
		if(i != a[i]) e[i].push_back(a[i]);
	}
	for(int i = 1;i <= n;i ++) if(!dfn[i]) tar(i);
	for(int i = 1;i <= n;i ++){
		int u = co[i];
		for(auto j : e[i]){
			int v = co[j];
			if(u != v) ne[u].push_back(v); 
		}
	}
	for(int i = 1;i <= col;i ++){
		if(ne[i].size()){
			sort(ne[i].begin(),ne[i].end());
			for(int j = 0;j < ne[i].size();j ++) if(j == 0 || ne[i][j] != ne[i][j - 1]) d[ne[i][j]] ++;//重边需要忽略
		}
		for(int j = 1;j <= m;j ++) f[i][j] = 1;
	}
	for(int i = 1;i <= col;i ++) if(!d[i]) q.push(i);
	while(q.size()){
		int u = q.front();
		q.pop();
		if(!ne[u].size()){
			long long sum = 0;
			for(int i = 1;i <= m;i ++) sum = (sum + f[u][i]) % MOD;
			ans = ans * sum % MOD;
			continue;
		}
		for(int i = 0;i < ne[u].size();i ++){
			if(i && ne[u][i] == ne[u][i - 1]) continue;//忽略重边
			int v = ne[u][i];
			long long sum = 0;
			for(int i = 1;i <= m;i ++){//前缀和统计
				sum = (sum + f[u][i]) % MOD;
				f[v][i] = f[v][i] * sum % MOD;
			}
			if(!-- d[v]) q.push(v);
		}
	}
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 3：题解：AT_abc387_f [ABC387F] Count Arrays

- 作者：ZHR100102（UID 947153）
- 发布时间：2025-01-12 11:37
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/4ak0f2lj

一眼秒的计数题。

# 思路

显然，把小于等于的条件化为大的向小的连单向边，每个数的入度都是 $1$，就会形成一个基环树森林。

那么考虑这个环上能填什么数。因为所有数都小于等于他后面的数，所以所有数都只能相等。这就启发我们在基环树上缩点之后再进行计数。

那么当缩完点计数时如何计算呢？有个很简单的 dp，定义 $dp_{i,j}$ 表示考虑到节点 $i$，节点 $i$ 填 $j$ 的方案数，则很容易能写出转移：

$$dp_{i,j}=\prod_{k=1}^{\left|son_i\right|}(\sum_{a=1}^{j}dp_{son_{i,k},a})$$

直接转移是 $O(nm^2)$ 的，前缀和优化即可做到 $O(nm)$。

答案计算时将所有基环树的答案乘起来即可。

# 代码

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define lc (p<<1)
#define rc ((p<<1)|1)
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
using pi=pair<int,int>;
using pii=pair<int,pi>;
const ll mod=998244353;
int n,m,a[10005];
int dfn[10005],low[10005],stk[10005],cnt=0,tp=0,scc[10005],tot=0;
bitset<10005>instk,vis,rd;
vector<int>g[10005],tr[10005];
ll ans=1,dp[3005][3005],f[3005][3005];
void tarjan(int u)
{
    dfn[u]=low[u]=++tot;
    instk[u]=1,stk[++tp]=u;
    for(auto v:g[u])
    {
        if(dfn[v]==0)
        {
            tarjan(v);
            low[u]=min(low[u],low[v]);
        }
        else if(instk[v])
        {
            low[u]=min(low[u],dfn[v]);
        }
    }
    if(dfn[u]==low[u])
    {
        int now;
        cnt++;
        do{
            now=stk[tp--];
            instk[now]=0;
            scc[now]=cnt;
        }while(now!=u);
    }
}
void dfs(int u)
{
    for(int i=1;i<=m;i++)dp[u][i]=1;
    for(auto v:tr[u])
    {
        dfs(v);
        for(int i=1;i<=m;i++)
        {
            dp[u][i]=(dp[u][i]*f[v][i])%mod;
        }
    }
    for(int i=1;i<=m;i++)f[u][i]=(f[u][i-1]+dp[u][i])%mod;
}
int main()
{
    //freopen("sample.in","r",stdin);
    //freopen("sample.out","w",stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++)
    {
        cin>>a[i];
        g[a[i]].pb(i);
    }
    for(int i=1;i<=n;i++)if(dfn[i]==0)tarjan(i);
    for(int i=1;i<=n;i++)
    {
        int fu=scc[i];
        for(auto v:g[i])
        {
            int fv=scc[v];
            if(fu!=fv)
            {
                tr[fu].pb(fv);
                rd[fv]=1;
            }
        }
    }
    for(int i=1;i<=cnt;i++)
    {
        if(rd[i]==0)
        {
            dfs(i);
            ans=(ans*f[i][m])%mod;
        }
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 4：题解：AT_abc387_f [ABC387F] Count Arrays

- 作者：lyas145（UID 1033922）
- 发布时间：2025-01-12 11:34
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ka6hzllg

题目在[这里](https://www.luogu.com.cn/problem/AT_abc387_f)。

赛时~~多了一条 $21$ 号染色体~~ tarjan 写寄了，赛后三分钟一遍过是真的难受啊！

写一篇题解纪念一下。

## 解题思路

我们可以**以 $x$ 的下标代替 $x$**，跟据 $x_i \le x_{a_i}$ 这个条件从 $a_i$ 到 $i$ 建**有向边**，这样就能保证从 $u$ 出发**所能到**的点所代表的 **$x$ 一定小于或等于 $x_u$**。

在理想状态下，我们希望建出来的图是个**类似于树且没有环**的图，这样 dp 比较方便。但是很明显，它不一定是我们理想状态下的。所以我们需要研究一下我们建出来的图，看看它是否能够变成我们理想状态下的图。

**环**这个东西非常特殊，如果存在环，那么会出现这种情况：$x_i \le x_j \le x_i$（$i \ne j$）。所以 $x_i$ 是会**等于** $x_j$ 的，进而推出**同一个环上的所有结点所代表的 $x$ 一定相同**，于是这个环就可以看作是一个**点**。可以用 tarjan 把每个环缩成一个点。

缩完点，形成的图一定是一个或多个**类似于树的图**，父节点到其儿子节点只会有一条有向边。为什么？因为每个点的**入度都是 $1$**。

缩完点后，这道题就已经变成了一道简单的**树形 dp** 题了。

设 $f_{u,i}$ 表示以 $u$ 为根节点且 $x_u \le i$ 的方案数。可是这样看上去并不好转移，所以在转移时，我们**强制 $x_u = i$**（注意：当 $v \in son(u)$ 时，$f_{v,i}$ 仍表示 $x_v \le i$ 时的方案数），这样转移就方便多了，转移方程如下：

$$f_{u,i} = \prod_{v \in son(u)}f_{v,i}$$

因为是为了方便转移才**强制 $x_u = i$** 的，所以在 $u$ 节点转移完后，$f_{u,i}$ 需要加上 $\sum\limits_{j = 1}^{i - 1}f_{u,j}$，类似于**前缀和**。

别忘了**初始化**：$f_{leaf,i} = i$，其中 $leaf$ 是叶子节点。（代码中写得不太一样，不过效果是一样的）

dp 的时间复杂度是 $\mathrm{O}(N \cdot M)$ 的，可以过。

## 码儿

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2030,P=998244353;
int n,m,ans;
int f[N][N];
bool st[N],vis[N];
int low[N],dfn[N],bl[N],dfi,cnt;
int h[N],e[N],ne[N],idx=1;
vector<int> g[N];
stack<int> stk;
inline int read() {
	int x=0,f=1;
	char c=getchar();
	while (!isdigit(c)) {f=(c=='-'?-1:1);c=getchar();}
	while (isdigit(c)) {x=(x<<3)+(x<<1)+(c^48);c=getchar();}
	return x*f;
}
void add(int a,int b) {
	e[idx]=b;ne[idx]=h[a];h[a]=idx++;
}
void tarjan(int x) {
	dfn[x]=low[x]=++dfi;
	stk.push(x);
	vis[x]=1;
	for (int y : g[x]) {
		if (!dfn[y]) {
			tarjan(y);
			low[x]=min(low[x],low[y]);
		}
		else if (vis[y]) {
			low[x]=min(low[x],dfn[y]);
		}
	}
	if (dfn[x]==low[x]) {
		cnt++;
		while (stk.top()!=x) {
			int u=stk.top();
			stk.pop();
			bl[u]=cnt;
			vis[u]=0;
		}
		bl[x]=cnt;
		vis[x]=0;
		stk.pop();
	} 
}
void dfs(int u) {
	for (int i=h[u];i;i=ne[i]) {
		int v=e[i];
		dfs(v);
		for (int j=1;j<=m;j++) {
			f[u][j]=1ll*f[u][j]*f[v][j]%P;
		}
	}
	for (int i=2;i<=m;i++) {(f[u][i]+=f[u][i-1])%=P;}
}
int main() {
	n=read();m=read();
	for (int i=1;i<=n;i++) {
		g[read()].push_back(i);
		for (int j=1;j<=m;j++) {f[i][j]=1;}
	}
	for (int i=1;i<=n;i++) {
		if (!dfn[i]) {tarjan(i);}
	}
	for (int i=1;i<=n;i++) {
		for (int j : g[i]) {
			if (bl[i]==bl[j]) {continue;}
			add(bl[i],bl[j]);
			st[bl[j]]=1;
		}
	}
	ans=1;
	for (int i=1;i<=cnt;i++) {
		if (!st[i]) {
			dfs(i);
			ans=1ll*ans*f[i][m]%P;
		}
	}
	printf("%d\n",ans);
	return 0;
}
```

我也是能独立做出来 dp 了，只可惜 tarjan 写寄了。~~（首尾呼应）~~

Thanks for reading！

---

### 题解 5：AT_abc387_f题解

- 作者：zhangshirui（UID 1040353）
- 发布时间：2025-01-05 11:08
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/recr1bux

### 题目大意：

给你一个长度 $n$ 为数组 $A$，求出有多少个序列 $x$，满足 $x$ 中每个元素都在 $1$ 到 $m$ 之间的整数且其中第 $i$ 个元素小于等于第 $A_i$ 个元素，问有多少个合法的 $x$，数量对 $998244353$ 取模

### 题解：

如果我们把这个问题的依赖关系看作一个图，$A_i$ 看作一条$i$ 到 $A_i$ 的有向边，那么这个图显然是一个**内向的基环树森林**，显然环上的点的权值全部相同，所以考虑树形dp。

我们先对每个基环树分别考虑：

第一步，先找出每一个环，并对每个点的所属的环编号，因为 $n$ 小所以不乱搞应该都可以吧。

第二步，就是对每个点分别dp了，记 $dp_{i,j}$ 为 $i$ 号点值为 $j$ 的方案数，如何转移呢，设 $son_i$ 为 $A_x=i$ 的所有 $x$ 的集合,那它的转移方程式这样的：

$$dp_{i,j}=\prod_{x \in son_i} \sum_{y=1}^jdp_{x,y}$$

上面的式子求和部分很麻烦，前缀和一下即可，然后按照深度从下往上递推即可。但是要注意，环上的点不能作为转移的的来源。

现在我们已经得到了每个点的答案，如何得到一个环的答案呢？我们记 $ans_{i,j}$ 为第 $i$ 个环上全部选 $j$ 的答案，设第 $i$ 个环上的点集为 $R_i$，有：

$$ans_{i,j}=\prod_{x \in R_i}dp_{x,j}$$

因为每个点的子树选什么显然不被别的子树影响。而第 $i$ 个基环树上的所有贡献即为：

$$\sum_{j=1}^mans_{i,j}$$

为什么是求和呢？应为每一个颜色显然只能选其一，应该用加法原理。

那么基环树直接怎么合并呢？直接相乘即可，反正他们又不联通，不会互相影响。

### 代码：


```cpp
#include<bits/stdc++.h>
#define ll long long
#define mod 998244353
using namespace std;
ll fa[2030],n,m,tot=0,on_rt[2030],ans[2030][2030],dp[2030][2030],sx[2030],dep[2030];
vector<int> edge[2030];
bool on_rotate(int x){//暴力找环，反正n小 
	int g=fa[x];
	for(int i=0;i<=n;i++){
		if(g==x){
			++tot;
			for(int i=0;i<=n;i++){
				on_rt[g]=tot;
				g=fa[g];
			}
			return 1;
		}
		g=fa[g];
	}
	return 0;
}
void dfs(int i,int d=0){//求出每个点的深度，用于确定dp顺序 
	dep[i]=d;
	for(int j:edge[i]){
		if(j!=fa[i]&&on_rt[j]==0)dfs(j,d+1);
	}
}
bool cmp(int i,int j){//用于按深度排序 
	return dep[i]>dep[j];
}
int main(){
	ios::sync_with_stdio(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		cin>>fa[i];
		edge[fa[i]].push_back(i);
		sx[i]=i;
	}
	for(int i=1;i<=n;i++)if(on_rt[i]==0)on_rotate(i);//找所有环 
	for(int i=1;i<=n;i++)if(on_rt[i])dfs(i);//对于每个环上的点，跑它的子树中每个点的深度 
	sort(sx+1,sx+1+n,cmp);//按深度排序降序，确定dp顺序 
	for(int i=0;i<2030;i++)for(int j=0;j<2030;j++)ans[i][j]=dp[i][j]=1;//初始化 
	for(int i=1;i<=n;i++){
		#define i sx[i]//原因是每次用sx[i]太麻烦了 
		ll sum=0;
		if(on_rt[i]==0)for(int j=1;j<=m;j++)sum=(sum+dp[i][j])%mod,dp[fa[i]][j]=dp[fa[i]][j]*sum%mod;//转移的另一种写法，从下往上转移 
		#undef i//撤销上面的宏定义，让后面正常使用 
	}
	for(int i=1;i<=n;i++){
		if(on_rt[i]){
			for(int j=1;j<=m;j++)ans[on_rt[i]][j]=ans[on_rt[i]][j]*dp[i][j]%mod;//求每个环的零散贡献 
		}
	}
	ll anss=1;//记录最终答案 
	for(int i=1;i<=tot;i++){
		ll sum=0;//记录这个环的完整贡献 
		for(int j=1;j<=m;j++){
			sum+=ans[i][j];
			sum%=mod;
		}
		anss*=sum;//直接乘 
		anss%=mod;
	}
	cout<<anss;
}
```

最后闲话两句：

我赛时求深度的dfs中 `on_rt[j]` 打成了 `on_rt[i]`，然后赛后五分钟调出来了，大悲。

顺带附一个我调试用的样例：

```
7 5
2 1 2 2 1 5 5
```

---

### 题解 6：abc387F || Count Arrays

- 作者：AnllAn（UID 556545）
- 发布时间：2025-01-07 19:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/cw0j0kq4

比 C 和 E 简单。
## 思路
这题看起来很需要建图的亚子。具体地，因为对于 $x_i$ 而言，它至多能被另外一个点（否则就是自己），也就是 $x_{A_i}$ 限制，因此它应该会组成一个基环树森林。

先讨论在环上的点。如果 $a,b$ 成环，说明 $a\ge b,b\ge a$，那么当且仅当 $a=b$ 时成立。同理，若有若干个点成环，则说明它们应当相互相等。此时把它们视为一个点，即缩在一起即可。我这里无脑 tarjan 了，时间复杂度 $O(n)$，或许有更简单的做法。

缩完后得到新图，应当是一张普通森林，我们针对每棵树单独讨论。令 $l$ 为 $x$ 的子节点，因为 $l$ 的取值关于且仅关于它的祖先，所以考虑简单的树形 dp。具体地，令 $dp[x][i]$ 表示当 $x$ 取 $i$ 这个值时以 $x$ 为根的方案数个数，显然 $dp[x][i]=\prod_{l\in son[x]}\sum^{j=1}_{j\le i} dp[l][j]$。稍微优化一下计算过程，总 dfs 的时间复杂度就可以达到 $O(nm)$，轻松通过本题。

## 代码
```cpp
#include<vector>
#include<iostream>
#define int long long
#define mod 998244353
using namespace std;
const int N=3005;
int n,m,ans,num[N],vu[N],dp[N][N];
int tot,dfn[N],low[N];
int top,stk[N],instk[N];
int cnt,scc[N],scs[N];
vector<int> edges[N],ed[N];
void tarjan(int x){
	dfn[x]=low[x]=++tot;
	stk[++top]=x,instk[x]=1;
	for(auto l:edges[x]){
		if(!dfn[l]){
			tarjan(l);
			low[x]=min(low[x],low[l]);
		}
		else if(instk[l]) low[x]=min(low[x],dfn[l]);
	}
	if(dfn[x]==low[x]){
		int y;cnt++;
		do{
			y=stk[top--];instk[y]=0;
			scc[y]=cnt,scs[cnt]++;
		}while(x!=y);
	}
}
void dfs(int x,int fa){
	for(int i=1;i<=m;i++) dp[x][i]=1;
	for(auto l:ed[x]){
		if(l==fa) continue;
		dfs(l,x);int an=0;
		for(int i=1;i<=m;i++){
			an=(an+dp[l][i])%mod;
			dp[x][i]=dp[x][i]*an%mod;
		}
	}
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>num[i];
	for(int i=1;i<=n;i++)
		edges[num[i]].push_back(i);
	for(int i=1;i<=n;i++) if(!low[i]) tarjan(i);
	for(int f=1;f<=n;f++){
		for(auto l:edges[f]){
			if(scc[l]==scc[f]) continue;
			ed[scc[f]].push_back(scc[l]);
			vu[scc[l]]=1;
		}
	}
	for(int i=1;i<=cnt;i++)
		if(!vu[i]) ed[cnt+1].push_back(i);
	dfs(cnt+1,0);
	cout<<dp[cnt+1][m];
	return 0;
}
```

---

### 题解 7：题解：AT_abc387_f [ABC387F] Count Arrays

- 作者：_endl_（UID 1010667）
- 发布时间：2026-10-10 10:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xl5sv4hb

黄吧。

$i\to a_i$ 建出来内向基环树之后，环上必须都是同一个颜色，除此之外的点颜色都比父亲小。

可以把环缩掉，这样做 dp 就好了。设 $f_{u,j}$ 表示 $u$ 子树内 $u$ 的颜色为 $j$ 的方案数。

转移：

$$
f_{u,j} = \prod_{v \in son_u} \sum_{k=1}^j f_{v,k}
$$

这样就可以了。

### Code.

```cpp
#include<bits/stdc++.h>
const int mod=998244353;
using namespace std;
#define int long long
#define main(x) MiAn();int mIaN();main(){ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);int t=1;if(strlen(#x))cin>>t;while(t--)mIaN();cerr<<"Time: "<<1.0*clock()/CLOCKS_PER_SEC<<"s\n";}int mIaN()
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define per(i,a,b) for(int i=(a);i>=(b);i--)
#define mem(a,b) memset((a),(b),sizeof(a))
#define all(x) (x).begin(),(x).end()
#define abs_(x) ((x)<0?-(x):(x))
#define sz(x) ((int)(x).size())
#define ull unsigned long long
#define pb push_back
#define fi first
#define se second
int n,m;
int cnt;
int a[2026];
int d[2026];
int to[4055];
int sum[4055][2026];
bool vis[4055];
int f[4055][2026];
vector<int>nodes;
vector<int>mp[4055];
vector<pair<int,int> >edge;
void topu(){
    queue<int>q;
    rep(i,1,n){if(!d[i]){q.push(i);vis[i]=1;}}
    while(!q.empty()){
        int u=q.front();
        q.pop();
        vis[u]=1;
        rep(i,0,sz(mp[u])-1){
            int v=mp[u][i];
            if(vis[v]) continue;
            d[v]--;
            if(!d[v]) q.push(v);
        }
    }
}
void dfs(int u,int fa){
    rep(i,1,m) f[u][i]=1;
    rep(i,0,sz(mp[u])-1){
        int v=mp[u][i];
        if(v==fa) continue;
        dfs(v,u);
        rep(j,1,m){
            f[u][j]=f[u][j]*sum[v][j]%mod;
        }
    }
    rep(j,1,m){
        sum[u][j]=sum[u][j-1]+f[u][j];
        if(sum[u][j]>=mod) sum[u][j]-=mod;
    }
}
void dfs2(int u){
    vis[u]=1;
    nodes.pb(u);
    rep(i,0,sz(mp[u])-1){
        int v=mp[u][i];
        if(vis[v]) continue;
        dfs2(v);
    }
}
int main(){
    cin>>n>>m;
    rep(i,1,n) cin>>a[i],mp[i].pb(a[i]),d[a[i]]++,edge.pb({i,a[i]});
    topu();
    mem(vis,0);
    cnt=n;
    rep(i,1,n){if(!d[i]){vis[i]=1;}to[i]=i;}
    rep(i,1,n){if(!vis[i]){nodes.clear();dfs2(i);cnt++;for(auto u:nodes){to[u]=cnt;}}}
    rep(i,1,n) mp[i].clear();
    for(auto [u,v]:edge){
        u=to[u];
        v=to[v];
        if(u==v) continue;
        mp[v].pb(u);
    }
    int ans=1;
    rep(i,n+1,cnt){
        dfs(i,0);
        ans=ans*sum[i][m]%mod;
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 8：题解：AT_abc387_f [ABC387F] Count Arrays

- 作者：Walrus（UID 908424）
- 发布时间：2025-01-12 13:50
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/udrlcxkz

个人认为这题大于 E 小于 C，因为 E 比 F 更一眼。

首先应该可以把这个问题抽象成一个图论模型，显然可以将 $i\to a_i$ 连边，表示 $x_i\leq x_{a_i}$。然后会变成一张图，但是它上面是有环的，环怎么办，显然如果要满足环上的关系则**该环上的所有点值相同**。考虑 tarjan 然后缩点，这是个经典的套路，也应该很一眼吧。

缩完点显然是一个 DAG，然后跑拓扑，考虑怎么计数。

由于是给点赋权，不妨直接定义 $dp_{i,j}$ 表示第 $i$ 个点的权值是 $j$ 的方案数。那转移方程式就很显然了，在我们拓扑的时候，根据乘法原理有：

$$dp_{x,i}=\prod_{y\in son_x}\sum_{i=1}^m dp_{y,j}$$

又根据拓扑的性质，答案即为：

$$\prod_{x\in S}\sum_{i=1}^m dp_{x,i}$$

其中 $S$ 为出度为 $0$ 的 SCC。

code 跟他人题解略有不同（连边方式是反的）。

```cpp
#include <bits/stdc++.h>
#define FASTIO ios::sync_with_stdio(0), cin.tie(nullptr), cout.tie(nullptr);
#define rep(i, j, k) for (int i = j; i <= k; ++i)
#define pre(i, j, k) for (int i = j; i >= k; --i)
#define pb push_back
#define PII pair<int, int>
#define fi first
#define se second
#define int long long
#define inf LONG_LONG_MAX
#define repx(i, x) for (int i = head[x]; i; i = nxt[i])


using namespace std;
const int N = 3e3 + 5;
const int mod = 998244353;
int n, m, cnt, a[N], dp[N][N];
int dfn[N], low[N], ins[N], in[N], out[N], scc[N], T, ret;
vector<int> e[N], G[N];
stack<int> st;

void tarjan(int x) {
	dfn[x] = low[x] = ++T, ins[x] = 1, st.push(x);
	for(auto y : e[x]) {
		if(!dfn[y])
			tarjan(y), low[x] = min(low[x], low[y]);
		else if(ins[y])
			low[x] = min(low[x], dfn[y]);
	}
	
	if(dfn[x] == low[x]) {
		int u;
		++cnt;
		do {
			u = st.top(), st.pop();
			scc[u] = cnt, ins[u] = 0;
		} while(u != x);
	}
}

void topsort() {
	queue<int> q;
	rep(i, 1, cnt) if(!in[i]) q.push(i);
	while(q.size()) {
		int x = q.front();
//		cerr<<x;
//		cout << x << '\n';
		q.pop();
		for(auto y : G[x]) {
			if(!--in[y]) q.push(y);
			int sum = 0;
//			cerr<<y;
			rep(i, 1, m) {
				sum += dp[x][i], sum %= mod;
				dp[y][i] = dp[y][i] * sum % mod;
			}
//			cout << '!' << sum <<'\n';
		}
	}
}

void init() {
	rep(i, 1, n) if(!dfn[i]) tarjan(i);
	rep(i, 1, n) for(auto j : e[i]) if(scc[i] != scc[j]) G[scc[i]].pb(scc[j]), ++in[scc[j]], ++out[scc[i]];
	topsort();
}

signed main() {
	FASTIO
	ret = 1;
	cin >> n >> m;
	rep(i, 0, n + 1) rep(j, 1, m) dp[i][j] = 1;
	rep(i, 1, n) cin >> a[i], e[i].pb(a[i]);
	init();
	rep(i, 1, cnt) {
		if(!out[i]) {
			int sum = 0;
			rep(j, 1, m) sum += dp[i][j], sum %= mod;
			ret = ret * sum % mod;
		}
	}
	cout << ret;
	return 0;
}
```

---

### 题解 9：AT_abc387_f

- 作者：HasNoName（UID 847051）
- 发布时间：2025-01-12 11:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ybslhml6

### 思路
考虑树形动态规划。

对于一个节点 $i$，从 $A_i$ 向 $i$ 连边。

由于如果出现环，则环中的数字一定都相等。

因为一个环一定没有入度，所以从 $0$ 向这个环缩点后的编号连边。

最后对于以 $0$ 为根节点的树进行树形动态规划。记 $f_{i,j}$ 表示以 $i$ 为根的子树中 $i$ 号点权值为 $j$ 的方案总数，在用 $g_{i,j}$ 表示所有子结点权值小于等于 $j$ 的方案总数。
### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2030;
const int MOD=998244353;
struct T
{
	int ne,to;
}e[2*N];
int he[N],idx,dfn[N],low[N];
int f[N][N],n,m,vis[N],c[N];
int top,cnt,k,scc[N],a[N],d[N];
ll g[N][N];
void add(int x,int y)
{
	e[++idx].ne=he[x];
	e[idx].to=y;
	he[x]=idx;
	d[y]++;
}
void tarjan(int x)//缩点
{
	dfn[x]=++cnt;
	low[x]=cnt;
	vis[x]=1;
	c[++top]=x;
	for(int i=he[x];i;i=e[i].ne)
	{
		int y=e[i].to;
		if(!dfn[y])
		{
			tarjan(y);
			low[x]=min(low[x],low[y]);
		}
		else if(vis[y])low[x]=min(low[x],dfn[y]);
	}
	if(low[x]>=dfn[x])
	{
		int y;
		k++;
		do
		{
			y=c[top];
			top--;
			vis[y]=0;
			scc[y]=k;
		}while(y!=x);
	}
}
void dfs(int x)//树形DP
{
	for(int i=1;i<=m;i++)g[x][i]=1;
	for(int i=he[x];i;i=e[i].ne)
	{
		int y=e[i].to;
		dfs(y);
		int sum=0;
		for(int j=1;j<=m;j++)
		{
			sum=(sum+f[y][j])%MOD;
			g[x][j]=g[x][j]*sum%MOD;
		}
	}
	for(int i=1;i<=m;i++)f[x][i]=(f[x][i]+g[x][i])%MOD;
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		add(a[i],i);
	}
	for(int i=1;i<=n;i++)
		if(!dfn[i])tarjan(i);
	memset(he,0,sizeof(he));
	memset(d,0,sizeof(d));
	idx=0;
	for(int i=1;i<=n;i++)
		if(scc[a[i]]!=scc[i])
			add(scc[a[i]],scc[i]);
	n=k;
	for(int i=1;i<=n;i++)
		if(!d[i])add(0,i);
	dfs(0);
	cout<<f[0][m]<<'\n';
	return 0;
}

```

---

### 题解 10：题解：AT_abc387_f [ABC387F] Count Arrays

- 作者：_determination_（UID 530468）
- 发布时间：2025-01-12 17:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tts12nf9

E>>>F。

注意到建图之后是内向基环树，对于一个环显然取值应当一样。

那么显然要缩点，然后留下一个树，直接树上 dp。

$f_{x,y}$ 到第 $x$ 个点取值 $y$ 的方案数，然后是简单的。

[Link.](https://atcoder.jp/contests/abc387/submissions/61392838)

---

### 题解 11：题解：AT_abc387_f [ABC387F] Count Arrays

- 作者：Firefly_Afterflare（UID 676520）
- 发布时间：2025-01-12 08:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lcj89oei

## 思路
建图，$i$ 指向 $a_i$，图实际上是基环树，环上的点都相同，可以缩成一个点。这样就变成了树形 dp 问题，$dp_{u,i}$ 表示以 $u$ 为根的子树中，$u$ 取 $i$ 时情况数。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=6e3+10,mod=998244353;
int n,m,ans=1,t,st[N],f[N],a[N],in[N],d[N],dp[N][N];
queue<int>q;
vector<int>e[N];
void dfs(int u){
	for(int i=1;i<=m;++i) dp[u][i]=1;
	for(int v:e[u]){
		dfs(v);
		for(int i=1;i<=m;++i) dp[u][i]=dp[u][i]*dp[v][i]%mod;
	}
	for(int i=1;i<=m;++i) dp[u][i]=(dp[u][i]+dp[u][i-1])%mod;
}
signed main(){
	cin>>n>>m;
	for(int i=1;i<=n;++i) cin>>a[i],f[i]=i,++in[a[i]];
	for(int i=1;i<=n;++i)
		if(!in[i]) q.push(i);
	while(!q.empty()){
		int u=q.front(); q.pop();
		--in[a[u]];
		if(!in[a[u]]) q.push(a[u]);
	}
	for(int i=1,p;i<=n;++i)
		if(in[p=i]){
			st[++t]=i;
			do{f[p]=i,in[p]=0,p=a[p];}while(p!=i);
		}
	for(int i=1;i<=n;++i)
		if(f[i]!=f[a[i]]) e[f[a[i]]].push_back(f[i]);
	for(int i=1;i<=t;++i) dfs(st[i]),ans=ans*dp[st[i]][m]%mod;
	cout<<ans;
	return 0;
}
```

---

