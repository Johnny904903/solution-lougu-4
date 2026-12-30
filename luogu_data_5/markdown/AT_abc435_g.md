# AT_abc435_g [ABC435G] Domino Arrangement

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc435_g

## 题目描述

有 $N$ 个格子，编号为 $1$ 到 $N$。最初，所有格子都没有被涂色。

有 $M$ 种颜色，第 $i$ 种颜色可以用来涂色区间 $L_i,L_i+1,\ldots,R_i$ 中的任意多个格子。

请计算满足下列条件的涂色方案数，对 $998244353$ 取模：

- 对于每个格子 $i$，如果该格子被涂某种颜色，则在格子 $i-1$ 和格子 $i+1$ 中，恰好有一个格子被涂上与 $i$ 相同的颜色。
    - 这里，认为格子 $0$ 和格子 $N+1$ 都没有被涂色。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$ $M$  
> $L_1$ $R_1$  
> ⋮  
> $L_M$ $R_M$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
5 2
1 3
1 5
```

### 样例输出 #1

```text
11
```

### 样例输入 #2

```text
3 3
1 1
2 2
3 3
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
500000 10
1 499999
2 499998
3 499997
4 499996
5 499995
6 499994
7 499993
8 499992
9 499991
10 499990
```

### 样例输出 #3

```text
775503999
```

## 提示

### 样例解释 1

第一种颜色可以涂色格子 $1,2,3$，第二种颜色可以涂色格子 $1,2,3,4,5$。

共有 $11$ 种满足条件的方案，如下图所示：

![Figure](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc435_g/3856279c92d359a1b8c512d240af3896d430183a65885a4d455773237d5a285c.png)

### 样例解释 2

所有格子都不涂色也满足条件。

### 样例解释 3

请对 $998244353$ 取模。

### 数据范围

- $1\leq N,M \leq 5\times 10^5$
- $1\leq L_i \leq R_i \leq N$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc435_g [ABC435G] Domino Arrangement

- 作者：Wxb2010（UID 1415227）
- 发布时间：2025-12-07 08:13
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/mn0fcr3w

# 前言

这是一篇复杂度 $\mathcal{O}(m\log{m})$ 的线段树题解，此外，你还需要会一些矩阵知识，或许会好理解一些。

更新：对线段树做法进行改进，获得了线性做法，但是需要会**逆矩阵**。

# 分析

题面的限制相当于把两个同色的捆绑放置。

考虑设 $dp_{i,j}$ 表示已经确定了前 $i$ 位，第 $i$ 位为 $j$ 的情况（$j=0$ 表示未染色）。

那么有转移（刷表法，箭头表示加过程）：

$$dp_{i,j}\rightarrow dp_{i+2,k}(k\ne j,k\ne 0)$$

$$dp_{i,j}\rightarrow dp_{i+1,0}$$

注：$j=0$ 是允许的，第一条中还有限制，要求 $i,i+1$ 位可以放 $k$。

暴力转移或许会收获 $\mathcal{O}(nm^2)$ 的复杂度，考虑优化，数据范围允许使用线段树，考虑线段树维护 $[1,m]$，需要两棵线段树分别表示奇偶位。

对于第二个转移，可以记录全局和 $sum$，特殊维护 $dp_{i,0}$。

对于第一个转移，可以表示为如下形式（此处箭头表赋值）：

$$dp_{i+2,j}\leftarrow sum_i-dp_{i,j}$$

但是需要注意，有些结点不可转移，则在线段树上需要维护 $(sum,cnt)$ 表示区间和、区间有效下标数（认为是一个行向量）。

**用矩阵表示转移**。

则打懒标记即为乘上一个矩阵：

$$\begin{pmatrix}-1&0\\sum_i&1\end{pmatrix}$$

此外，线段树还需要支持单点激活、删除（$cnt$ 置 $1,0$ 并视情况赋初值）。

全局的初始状态为 $dp_{0,0}=1$。

# 实现

使用矩阵实现可能被卡常，手玩一下矩阵可以发现，转移矩阵右边两数是不变的，可以省掉转移，可以见代码，[赛后订正记录](https://atcoder.jp/contests/abc435/submissions/71528631)。

:::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define mod 998244353
#define N 500005
#define mid ((l+r)>>1)

vector<int>ad[N],de[N];

inline void inc(int &a,int b){a+=b,(a>=mod)&&(a-=mod);}

class segtree{
    public:
    struct node{
        int sum,cov,cnt,op;//cov->tag
    }tr[N<<2];
    inline void pushup(int p){
        tr[p].cnt=tr[p<<1].cnt+tr[p<<1|1].cnt;
        tr[p].sum=tr[p<<1].sum,inc(tr[p].sum,tr[p<<1|1].sum);
    }
    inline void tag(int p,int d,int o){
        tr[p].sum=(1ll*tr[p].cnt*d+o*tr[p].sum)%mod;
        tr[p].cov=tr[p].cov*o+d,tr[p].op*=o;  
        inc(tr[p].sum,mod),inc(tr[p].cov,0),inc(tr[p].cov,mod);
    }
    inline void pushdown(int p){
        if(tr[p].cov==0&&tr[p].op==1) return;
        tag(p<<1,tr[p].cov,tr[p].op),tag(p<<1|1,tr[p].cov,tr[p].op);
        tr[p].cov=0,tr[p].op=1;
    }
    void build(int p,int l,int r){
        tr[p]={0,0,0,1};//tag 初始化为单位矩阵
        if(l==r) return;
        build(p<<1,l,mid),build(p<<1|1,mid+1,r);
    }
    void insert(int p,int l,int r,int q,int o,int d){//单点激活
        if(l==r) return tr[p]={d,0,o,1},void();
        pushdown(p);
        if(q<=mid) insert(p<<1,l,mid,q,o,d);
        else insert(p<<1|1,mid+1,r,q,o,d);
        pushup(p);
    }
}T[2];

inline int read(){
    int a=0,ch=getchar();
    while(!isdigit(ch)) ch=getchar();
    while(isdigit(ch)) a=10*a+ch-'0',ch=getchar();
    return a;
}

int main(){
    int n=read(),m=read(),tot=1;
    for(int i=1,l,r;i<=m;i++){
        l=read(),r=read();
        if(l==r) continue;//无法填入
        ad[l].emplace_back(i),de[r+1].emplace_back(i);
    }
    T[0].build(1,1,m),T[1].build(1,1,m);
    for(auto &v:ad[1]) T[1].insert(1,1,m,v,1,0);//有一棵线段树需要这部分初始化
    for(int i=0;i<=n;i++){//tot 为动态的 dp_{i,0}，dp_{i,0} 恰为 i-1 时的全局和
        inc(tot,T[i&1].tr[1].sum),T[i&1].tag(1,tot,-1);
        for(auto &v:ad[i+1]) T[i&1].insert(1,1,m,v,1,tot);//可以转移
        for(auto &v:de[i+1]) T[i&1].insert(1,1,m,v,0,0);//删除
        for(auto &v:de[i+2]) T[i&1].insert(1,1,m,v,0,0);//奇偶交替，要删两次
        for(auto &v:ad[i+2]) T[i&1].insert(1,1,m,v,1,0);//注意这里的初值，此处单纯激活
    }
    printf("%d",tot);
    return 0;
}
```
:::

# 线性做法

观察代码实现后，发现：每次仅全局查询、全局打标记。那么，可以考虑**标记永久化**。

即只需在根节点处维护一组标记即可。

然而，存在一个问题：线段树的单点激活是与标记无关的赋值操作。

我们需要保证某下标的 $(sum,cnt)$ 乘上根处的标记后得到真实的值，激活时求解逆矩阵即可。

这里逆矩阵非常容易求解，该矩阵有两个定值，一个值只能取 $-1,1$ 中的一个，可以推一下，下面直接给出。

$$\begin{pmatrix}1&0\\x&1\end{pmatrix}\begin{pmatrix}1&0\\-x&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

$$\begin{pmatrix}-1&0\\x&1\end{pmatrix}\begin{pmatrix}-1&0\\x&1\end{pmatrix}=\begin{pmatrix}1&0\\0&1\end{pmatrix}$$

那么线段树可以仅保留根和叶子，复杂度做到线性，[记录](https://atcoder.jp/contests/abc435/submissions/71557770)。

:::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define mod 998244353
#define N 500005
#define mid ((l+r)>>1)

vector<int>ad[N],de[N];

inline void inc(int &a,int b){a+=b,(a>=mod)&&(a-=mod);}

class segtree{//保证任意时刻，某一点的结果 * 全局 tag->真实值
    public:
    int cov,op,tsum,cnt,sum[N];//不需要维护 cnt，信息已知
    void build(){cov=0,op=1,tsum=0,cnt=0;}
    inline void tag(int d){
        tsum=(1ll*cnt*d-tsum)%mod,inc(tsum,mod);
        cov=d+mod-cov,op*=-1,inc(cov,0);
    }
    inline void insert(int p,int d){
        inc(tsum,d),cnt++,sum[p]=op*d-op*cov;//增加
        inc(sum[p],mod),inc(sum[p],0);
    }
    inline void del(int p){
        cnt--,sum[p]=sum[p]*op+cov,inc(sum[p],0);
        inc(sum[p],mod),inc(tsum,mod-sum[p]);
    }
}T[2];

inline int read(){
    int a=0,ch=getchar();
    while(!isdigit(ch)) ch=getchar();
    while(isdigit(ch)) a=10*a+ch-'0',ch=getchar();
    return a;
}

int main(){
    int n=read(),m=read(),tot=1;
    for(int i=1,l,r;i<=m;i++){
        l=read(),r=read();
        if(l==r) continue;//无法填入
        ad[l].emplace_back(i),de[r+1].emplace_back(i);
    }
    T[0].build(),T[1].build();
    for(auto &v:ad[1]) T[1].insert(v,0);//有一棵线段树需要这部分初始化
    for(int i=0;i<=n;i++){//tot 为动态的 dp_{i,0}，dp_{i,0} 恰为 i-1 时的全局和
        inc(tot,T[i&1].tsum),T[i&1].tag(tot);
        for(auto &v:ad[i+1]) T[i&1].insert(v,tot);//可以转移
        for(auto &v:ad[i+2]) T[i&1].insert(v,0);//注意这里的初值，此处单纯激活
        for(auto &v:de[i+1]) T[i&1].del(v);//删除
        for(auto &v:de[i+2]) T[i&1].del(v);//奇偶交替，要删两次     
    }
    printf("%d",tot);
    return 0;
}
```

:::

---

### 题解 2：题解：AT_abc435_g [ABC435G] Domino Arrangement

- 作者：likegarbage（UID 762555）
- 发布时间：2025-12-07 22:42
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/w4ajkbxj

## 前言

打小号，赛时颜色种数打成 $n$ 调了 $10$ 多分钟并罚了两发时，不过 performance 都是 $2400$，关系不大了。

## 思路

题目求的是用 $m$ 种颜色将长度为 $n$ 初始无色的色带填色，每种颜色都有范围限制，满足每个极长颜色段长度恰好为 $2$ 的方案数。

首先打出 $O(nm)$ 的暴力 dp，设 $f_{i,j,1/2}$ 表示第 $i$ 位填了颜色 $j$，此时极长颜色段的长度为 $1$ 还是 $2$ 的方案数，$g_i$ 表示第 $i$ 位不填色的方案数，最后答案就是 $g_n+\sum\limits_{j=1}^{m} f_{n,j,2}$。

将所有转移方程列出来，设 $s=\sum\limits_{j=1}^{m} f_{i-1,j,2}$：

1. 将当前颜色段补全：

$$
f_{i,j,2}\leftarrow f_{i-1,j,1}
$$

2. 在第 $i$ 位填上颜色为 $j$ 的颜色且第 $i-1$ 位颜色不为 $j$：

$$
f_{i,j,1}\leftarrow s-f_{i-1,j,2}+g_{i-1}
$$

3. 第 $i$ 位不涂颜色：

$$
g_i \leftarrow g_{i-1}+s
$$

做多了线段树优化 dp 的题后，就容易发现状态 $f$ 的第二位可以用线段树维护。具体地，发现第三维的转移总是从 $2\rightarrow 1$ 或 $1\rightarrow 2$，相当于两棵线段树交换，至于第二种转移，就是线段树全局乘 $-1$ 后 $+s$。

对于填某种颜色的区间限制 $[l,r]$，可以线段树上每个节点 $x$ 多维护 $siz_x$ 表示当前区间有多少个合法颜色，在 $l$ 的时候将线段树上对应的 $siz$ 设成 $1$，在 $r+1$ 时设成 $0$ 即可。

总的时间复杂度为大常数的 $O(m\log m)$，我赛时并没有想到 $O(n+m)$ 的实现。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+7;
int n,m;
vector<int> ad[N],de[N];
using ll=long long;
constexpr ll mod=998244353;
ll F[2][N<<2],F0,mul[2][N<<2],add[2][N<<2],siz[2][N<<2];
#define lx (x<<1)
#define rx (x<<1|1)
void build(int l,int r,int x,ll *tr,ll *sz,ll *ml,ll *ad){
    ml[x]=1,ad[x]=0,sz[x]=0,tr[x]=0;
    if(l==r) return ;
    int mid=(l+r)>>1;
    build(l,mid,lx,tr,sz,ml,ad);
    build(mid+1,r,rx,tr,sz,ml,ad);
}
void pushdown(int x,ll *tr,ll *sz,ll *ml,ll *ad){
    if(ml[x]!=1){
        ml[lx]=ml[lx]*ml[x]%mod;
        ad[lx]=ad[lx]*ml[x]%mod;
        tr[lx]=tr[lx]*ml[x]%mod;
        ml[rx]=ml[rx]*ml[x]%mod;
        ad[rx]=ad[rx]*ml[x]%mod;
        tr[rx]=tr[rx]*ml[x]%mod;
        ml[x]=1;
    }
    if(ad[x]!=0){
        ad[lx]=(ad[lx]+ad[x])%mod;
        tr[lx]=(tr[lx]+ad[x]*sz[lx])%mod;
        ad[rx]=(ad[rx]+ad[x])%mod;
        tr[rx]=(tr[rx]+ad[x]*sz[rx])%mod;
        ad[x]=0;
    }
}
void pushup(int x,ll *tr,ll *sz){
    tr[x]=(tr[lx]+tr[rx])%mod;
    sz[x]=sz[lx]+sz[rx];
}
void change(int l,int r,int mu,ll v,int p,int x,ll *tr,ll *sz,ll *ml,ll *ad){
    if(l==r){
        tr[x]=v*p,sz[x]=p;
        return ;
    }
    int mid=(l+r)>>1;
    pushdown(x,tr,sz,ml,ad);
    if(mu<=mid) change(l,mid,mu,v,p,lx,tr,sz,ml,ad);
    else change(mid+1,r,mu,v,p,rx,tr,sz,ml,ad);
    pushup(x,tr,sz);
}
void cmul(ll v,ll *tr,ll *ml,ll *ad){
    tr[1]=tr[1]*v%mod;
    ml[1]=ml[1]*v%mod;
    ad[1]=ad[1]*v%mod;
}
void cadd(ll v,ll *tr,ll *sz,ll *ad){
    tr[1]=(tr[1]+v*sz[1])%mod;
    ad[1]=(ad[1]+v)%mod;
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr),cout.tie(nullptr);
    cin>>n>>m;
    build(1,m,1,F[0],siz[0],mul[0],add[0]);
    build(1,m,1,F[1],siz[1],mul[1],add[1]);
    for(int i=1,L,R;i<=m;++i){
        cin>>L>>R;
        ad[L].push_back(i);
        de[R+1].push_back(i);
    }
    F0=1;
    int now=0;
    for(int i=1;i<=n;++i){
        ll v1=F[!now][1],v0=F[now][1],v2=F0;
        cmul(mod-1,F[!now],mul[!now],add[!now]);
        cadd((v1+v2)%mod,F[!now],siz[!now],add[!now]);
        for(int u:ad[i]){
            change(1,m,u,(v1+v2)%mod,1,1,F[!now],siz[!now],mul[!now],add[!now]);
            change(1,m,u,0,1,1,F[now],siz[now],mul[now],add[now]);
        }
        for(int u:de[i]){
            change(1,m,u,0,0,1,F[!now],siz[!now],mul[!now],add[!now]);
            change(1,m,u,0,0,1,F[now],siz[now],mul[now],add[now]);
        }
        F0=(v1+v2)%mod;
        now=!now;
    }
    cout<<((F0+F[!now][1])%mod+mod)%mod<<endl;
    return 0;
}
```

---

### 题解 3：AT_abc435_g 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2025-12-26 23:59
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/59ttiwtr

考虑 dp。设 $f_{i,j,1/2}$ 表示考虑到前 $i$ 位，第 $i$ 位涂的是颜色 $j$，颜色 $j$ 的已经涂了 $1$ 或 $2$ 个的方案数，$g_i$ 表示 $i$ 末尾涂 $0$ 的方案数。

转移有三种，转移需要满足 $l_j\le i\le r_j$ 才能转移。

+ $g_i$ 只能从长度为 $2$ 的连续段转移而来，否则染色是不合法的，$\displaystyle g_i=\sum_{k=0}^m f_{i-1,k,2}$。

+ 长度为 $1$ 的连续段，要么和上一个 $2$ 颜色不同，要么重新开始一段。$\displaystyle f_{i,j,1}=g_{i-1}+\sum_{k=0,k\neq j}^m f_{i-1,k,2}$，转换一下变成 $\displaystyle f_{i,j,1}=g_{i-1}+g_i-f_{i-1,j,2}$。

+ 长度为 $2$ 的连续段只能从颜色相同的 $1$ 转移而来。$\displaystyle f_{i,j,2}=f_{i-1,j,1}$。

最后答案为 $\displaystyle g_n+\sum_{i=0}^m f_{n,i,2}$。

::::info[暴力 dp 代码]

```cpp
#include<bits/stdc++.h>
#define mod 998244353
#define N 5005
using namespace std;
int n,m,ans=1,l[N],r[N],f[N][N][2];
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++) cin>>l[i]>>r[i];
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++) if(l[j]<=i&&i<=r[j]) f[i][j][1]=f[i-1][j][0];
		for(int j=1;j<=m;j++) ans=(ans+f[i-1][j][1])%mod;
		for(int j=1;j<=m;j++) if(l[j]<=i&&i<=r[j]) f[i][j][0]=(ans-f[i-1][j][1])%mod;
	}
	for(int i=0;i<=m;i++) ans=(ans+f[n][i][1])%mod;
	cout<<(ans+mod)%mod;
	return 0;
}
```
其中 $ans$ 就表示 $g_n$。

::::

::::info[滚动数组]

```cpp
#include<bits/stdc++.h>
#define mod 998244353
#define N 500005
using namespace std;
int n,m,ans=1,l[N],r[N],f[N][2];
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++) cin>>l[i]>>r[i];
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			if(l[j]<=i&&i<=r[j]) swap(f[j][0],f[j][1]);
			else f[j][0]=f[j][1]=0;
		}
		for(int j=1;j<=m;j++) if(l[j]<=i&&i<=r[j]) f[j][0]=(ans-f[j][0])%mod;
		if(i<n) for(int j=1;j<=m;j++) if(l[j]<=i&&i<=r[j]) ans=(ans+f[j][1])%mod;
	}
	for(int i=1;i<=m;i++) ans=(ans+f[i][1])%mod;
	cout<<(ans+mod)%mod;
	return 0;
}
```

写一下滚动数组可以更好地优化，方便调试正解代码。

::::


时间复杂度是 $O(nm)$ 的，需要优化。

发现 $f$ 的第三维都是 $1,2$ 来回变换，并且有一个全局加和全局取相反数的操作。因此我们需要写一个数据结构，维护两个序列，支持这两个序列各自全局加法，全局乘 $-1$，单点修改，交换两个序列，查询全局和。

直接打标记，维护交换序列 tag、加法 tag 和乘法 tag 三个标记，并维护全局和。由于需要满足 $l_j\le i\le r_j$ 才能转移，因此在 $l_j$ 的地方把 $j$ 加上，$r_j+1$ 的地方把 $j$ 删掉。

这个东西线段树肯定是很好做的，直接数组加标记也可以维护，我写的是后者，时间复杂度 $O(n+m)$。

::::info[正解代码]

```cpp
#include<bits/stdc++.h>
#define int long long
#define mod 998244353
#define N 500005
using namespace std;
int n,m,ans=1,mul[2],add[2],cnt,sum[2],l[N],r[N],f[N][2];
vector<int>v1[N],v2[N];
bool p;
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++) cin>>l[i]>>r[i],v1[l[i]].push_back(i),v2[r[i]+1].push_back(i);
	mul[0]=mul[1]=1;
	for(int i=1;i<=n;i++)
	{
		for(int j:v1[i])
		{
			cnt++;
			f[j][p]=-add[p]*mul[p];
			f[j][!p]=-add[!p]*mul[!p];
		}
		for(int j:v2[i])
		{
			cnt--;
			sum[p]=(sum[p]-(f[j][p]*mul[p]+add[p]))%mod;
			sum[!p]=(sum[!p]-(f[j][!p]*mul[!p]+add[!p]))%mod;
		}
		p^=1;
		mul[p]=-mul[p],add[p]=-add[p],sum[p]=-sum[p];
		add[p]=(add[p]+ans)%mod;
		sum[p]=(sum[p]+ans*cnt)%mod;
		if(i<n) ans=(ans+sum[!p])%mod;
	}
	ans=(ans+sum[!p])%mod;
	cout<<(ans+mod)%mod;
	return 0;
}
//规定：mul*f+add 才是 f 的真实值。sum 表示所有 f 的真实值之和
```



::::

---

### 题解 4：【题解】AT_abc435_g [ABC435G] Domino Arrangement

- 作者：TallBanana（UID 780698）
- 发布时间：2025-12-07 13:23
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/xoo1r9y9

观察：限制等于，同色连通块长度必须等于 2。

那么我们可以有一个暴力的 dp：$f_{i,c}$ 表示 $i$ 位置填了颜色 $c$ 的方案数。特别地，$f_{i,0}$ 表示 $i$ 位置不填颜色的方案数。  
转移：
- $i-1,i$ 都可以填 $c$：$f_{i,c}=(\sum_{j=0}^{m}f_{i-2,j})-f_{i-2,c}$。
- $i-1,i$ 不是都可以填 $c$：$f_{i,c}=0$。
- $f_{i,0}=\sum_{j=0}^m f_{i-1,j}$。

注意到这个东西和 $\sum_{j=0}^{m} f_{i,j}$ 关系很大，不妨设 $s_{i}=\sum_{j=0}^m f_{i,j}$，令 $T_i$ 表示 $i,i-1$ 都可以填的颜色集合，显然有：
- $s_{i}=s_{i-1}+|T_i|\times s_{s-2}-\sum_{c\in T_i} f_{i-2,c}$。
- $c\in T_i$：$f_{i,c}=s_{i-2}-f_{i-2,c}$。
- $f_{i,0}=s_{i-1}$。

注意到 $T_{i},T_{i-2}$ 的差距并不是很大，于是我们可以将转移改写为：
- $s_{i}=s_{i-1}+|T|\times s_{i-2}-s_{i-2}+\mathsf{dif}$。

其中 $\mathsf{dif}$ 表示 $\sum_{c\in T_{i-2},c\not\in T_{i}} f_{i-2,c}$，发现这个东西暴力求复杂度就是对的。  
具体我们用两个 vector 数组 $\mathsf{add,del}$，对于 $[l_i,r_i]$，我们分别在 $l_{i}+1,r_{i}+1$ 插入 $i$ 到这两个 vector 数组中，那么 $\mathsf{dif}$ 显然在 $\mathsf{del}_{i-1,i}$ 中，暴力查即可。

同时，$f_{i,c}$ 是从 $f_{i-2}$ 全局乘 $-1$，然后全局加 $s_{i-2}$ 转移过来。如果我们不关心当前不在 $T_i$ 中的数，那么转移就是正确的。对于某个在 $\mathsf{add}_i$ 中的颜色，我们在加入前将这个位置的值清空。

然后差不多就做完了，复杂度 $O(n)$。可以观看代码进行理解。

::::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long LL;
const LL N=5e5+10,P=998244353;
LL n,m,s[N];
vector<LL> ad[N],de[N];
struct DS //支持全局乘 -1，全局加，单点修改，单点查询。
{
	LL a[N],A,B;
	DS() { A=1; }
	void mul() { A=P-A,B=(P-B)%P; }
	void add(LL x) { B=(B+x)%P; }
	void upd(LL x,LL v) { a[x]=(v-B+P)*A%P; }
	LL ask(LL x) { return (a[x]*A+B)%P; }
}pol[2];
#define F pol[i&1]
#define G pol[(i&1)^1]
int main()
{
	scanf("%lld%lld",&n,&m);
	for(int i=1;i<=m;i++)
	{
		LL l,r; scanf("%lld%lld",&l,&r);
		if(l==r) continue;
		ad[l+1].push_back(i),de[r+1].push_back(i);
	}
	pol[0].upd(0,1),pol[1].upd(0,1); s[0]=s[1]=1;
	for(int i=2,cnt=0;i<=n;i++)
	{
		cnt=cnt+ad[i].size()-de[i].size();
		s[i]=(s[i-1]+s[i-2]*(cnt-1)+P+F.ask(0))%P;
		for(auto j:ad[i-1]) F.upd(j,0); //需要清空，防止查到错的值
		for(auto j:ad[i]) F.upd(j,0); //同上
		for(auto j:de[i-1]) s[i]=(s[i]+F.ask(j))%P; 
		for(auto j:de[i]) s[i]=(s[i]+F.ask(j))%P;
		F.mul(),F.add(s[i-2]),F.upd(0,s[i-1]);
	}
	printf("%lld",s[n]);
	return 0;
}
```
::::

---

### 题解 5：题解：AT_abc435_g [ABC435G] Domino Arrangement

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2025-12-29 21:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ibp1how4

题解感觉都复杂了，直接硬优化就线性了啊。

暴力 dp，$f_{i,k,j}$ 表示前 $i$ 格，颜色 $j$，当前颜色第 $k+1(k\in\{0,1\})$ 个位置。单独记录没有颜色的方案数。列出转移：

令 $s=\sum f_{i,1,j}$，转移 $x←x+s$，$f_{i,1,j}←f_{i,0,j}$，$f_{i,0,j}←x+s-f_{i,1,j}$。

优化，把 $f_{i,k}$ 整体考虑成序列，维护初始序列 $x$，有以下操作：

- 交换两个序列。奇偶分类即可。

- 一个序列**全局** $f←d-f$。记录整体偏移 $kx+b$ 即可。

- 删除有效位。$s←s-kx-b$。

- 添加有效位。因为当前钦定为 $0$ 故反推最开始，$x←-b/k$。

维护 $x$ 序列，$k$，$b$，$s$ 即可。$k$ 与 $i$ 应该有关，但懒得处理了。

:::success[code（短但难写）]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=5e5+10;
vector<ll> l[N],r[N]; ll n,m,f[2][N];
ll s[2],k[2],b[2],x,y,p=998244353;
void e(ll &x,ll y){x=(x+p+y%p)%p;}
int main(){
    scanf("%lld%lld",&n,&m);
    for(ll i=1;i<=m;i++){
        scanf("%lld%lld",&x,&y);
        l[x-1].push_back(i);
        r[y+1].push_back(i);
    }
    x=k[0]=k[1]=1,y=0;
    for(ll i=0;i<=n+1;i++){
        ll v=i%2,u=v^1;
        ll S=((x+s[u])*y-s[u]+p)%p;
        k[u]*=-1,b[u]=(x+s[u]-b[u]+p)%p;
        e(x,s[u]),s[u]=S;
        y+=l[i].size()-r[i].size();
        for(auto j:l[i]) for(ll w=0;w<2;w++)
        f[w][j]=(-k[w]*b[w]+p)%p;
        for(auto j:r[i]) for(ll w=0;w<2;w++)
        e(s[w],-k[w]*f[w][j]-b[w]);
    }
    printf("%lld",x);
    return 0;
}

---

### 题解 6：AT_abc435_g [ABC435G] Domino Arrangement 题解

- 作者：Phoenix_2010（UID 713914）
- 发布时间：2025-12-15 22:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xnhjddl8

题目限制相当于每一个极长同色连续段（不包括无色）长度都是 $2$。

显然是一个划分子段问题。考虑 dp。设 $dp_i$ 表示前 $i$ 个格子的方案数。显然 $dp_0=1$。考虑转移：

首先，第 $i$ 格可以不涂颜色，$dp_i \leftarrow dp_{i-1}$。

然后，第 $i$ 格和 $i-1$ 格可以涂上相同颜色，$dp_i \leftarrow dp_i+dp_{i-2} \times cnt_{i-1,i}$，其中 $cnt_{i,j}$ 表示可以给 $[i,j]$ 上色的有几种。

但是这样会考虑到一种颜色同时给 $[i-3,i]$ 上色的情况，需要减去，$dp_i \leftarrow dp_i-dp_{i-4} \times cnt_{i-3,i}$。

但是当 $[i-5,i]$ 为同种颜色时，第一次没有考虑这种情况，因为 $[i-5,i-2]$ 同色是不合法的。而第二次考虑了这种情况，因为 $[i-5,i-4]$ 同色是合法的。所以又需要加回来。

所以此时就有容斥的影子了。具体的，
$$
dp_i=dp_{i-1}+\sum_{j=1}^{\lfloor\frac{i}{2}\rfloor}(-1)^{j-1}\cdot dp_{i-2j}\cdot cnt_{i-2j+1,i}
$$

考虑优化。

首先 $dp_{i-2j}$ 这一项直接分最后一段的奇偶性前缀和维护即可。考虑怎么维护这个 $cnt$。

一个常见套路是维护以 $i$ 为结尾的 $cnt$，并考虑 $i$ 移动时的贡献。当 $i \rightarrow i+1$ 时，我们会新加入一个 $cnt_{i+1,i+1}$，即 $i+1$ 被覆盖次数，这个差分即可。然后对于每个以 $i$ 为结尾的 $[l,r]$，将不再包含以 $i+1$ 结尾的区间，失去贡献，使得 $\forall j \in [l,i], cnt_{j,i+1} \leftarrow cnt_{j,i}-1$。

把上述二者结合一下，设 $c_0,c_1$ 表示以 $i$ 为结尾，最后一段长度为偶数，奇数时的总贡献。当 $i \rightarrow i+1$ 时：

最后一段长度奇偶性改变，交换 $c_0,c_1$。

加入了 $cnt_{i+1,i+1}$，此时 $c_1$ 中所有的贡献需要变为原来的相反数（因为多了一段），即 $c_1 \leftarrow cnt_{i+1,i+1} \times dp_{i-1}-c_1$

对于每个以 $i$ 为结尾的 $[l,r]$，由于分了奇偶性，而且同奇偶性中分正负，所以要按照长度除以 $4$ 的余数分类讨论。

由于 $cnt$ 是成段减一的，不妨设前缀和数组 $s_{i,0/1}$：

$$
s_{i,0}=\sum_{j=1}^{\lfloor\frac{i}{2}\rfloor}(-1)^{j-1}\cdot dp_{i-2j}\\
s_{i,1}=\sum_{j=1}^{\lfloor\frac{i}{2}\rfloor}(-1)^{j-1}\cdot dp_{i-2j+1}
$$

$s$ 的维护方式与 $c$ 相同。

当 $(r-l+1)\bmod4=1$ 时，

对于 $c_0$，会失去 $l,l+2,\dots,i-2$ 的贡献，且 $s_{i,0}$ 和 $s_{l-1,1}$ 相减才会抵消。所以 $c_0 \leftarrow c_0-(s_{i,0}-s_{l-1,1})$。

对于 $c_1$，会失去 $l-1,l+1,\dots,i-1$ 的贡献，且 $s_{i,1}$ 和 $s_{l-1,0}$ 相加才会抵消。所以 $c_1 \leftarrow c_1-(s_{i,1}+s_{l-1,0})$。

当 $(r-l+1)\bmod4=2$ 时，

对于 $c_0$，会失去 $l-1,l+1,\dots,i-2$ 的贡献，且 $s_{i,0}$ 和 $s_{l-1,0}$ 相加才会抵消。所以 $c_0 \leftarrow c_0-(s_{i,0}+s_{l-1,0})$。

对于 $c_1$，会失去 $l,l+2,\dots,i-1$ 的贡献，且 $s_{i,1}$ 和 $s_{l-1,1}$ 相加才会抵消。所以 $c_1 \leftarrow c_1-(s_{i,1}+s_{l-1,1})$。

当 $(r-l+1)\bmod4=3$ 时，

对于 $c_0$，会失去 $l,l+2,\dots,i-2$ 的贡献，且 $s_{i,0}$ 和 $s_{l-1,1}$ 相加才会抵消。所以 $c_0 \leftarrow c_0-(s_{i,0}+s_{l-1,1})$。

对于 $c_1$，会失去 $l-1,l+1,\dots,i-1$ 的贡献，且 $s_{i,1}$ 和 $s_{l-1,0}$ 相减才会抵消。所以 $c_1 \leftarrow c_1-(s_{i,1}-s_{l-1,0})$。

当 $(r-l+1)\bmod4=0$ 时，

对于 $c_0$，会失去 $l-1,l+1,\dots,i-2$ 的贡献，且 $s_{i,0}$ 和 $s_{l-1,0}$ 相减才会抵消。所以 $c_0 \leftarrow c_0-(s_{i,0}-s_{l-1,0})$。

对于 $c_1$，会失去 $l,l+2,\dots,i-1$ 的贡献，且 $s_{i,1}$ 和 $s_{l-1,1}$ 相减才会抵消。所以 $c_1 \leftarrow c_1-(s_{i,1}-s_{l-1,1})$。

可以自行画图加深理解。


然后就做完了，整个 dp 是 $O(n)$ 的，计算贡献总共是 $O(m)$ 的，因为每个 $[l,r]$ 只会在 $i=r$ 时被考虑一次，所以时间复杂度 $O(n+m)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=5e5+5,mod=998244353;
int n,m,l[N],r[N],d[N];ll dp[N],c[2],s[N][2];vector<int> del[N];
int main()
{
    ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=m;i++) cin>>l[i]>>r[i],d[l[i]]++,del[r[i]].push_back(l[i]);
    dp[0]=1;
    for(int i=1,tmp=0;i<=n;i++)
    {
        tmp+=d[i];//差分，计算cnt[i][i]
        swap(c[0],c[1]);c[1]=(tmp*dp[i-1]%mod-c[1]+mod)%mod;
        s[i][0]=s[i-1][1],s[i][1]=s[i-1][0];s[i][1]=(dp[i-1]-s[i][1]+mod)%mod;
        //变化长度奇偶性，并加入[i,i]的贡献
        dp[i]=(dp[i-1]+c[0])%mod;//答案即为最后一段长度为偶数的情况
        for(auto l:del[i])
        {
            tmp--;
            int len=i-l+1;
            if(len%4==1) (c[0]-=s[i][0]-s[l-1][1]-mod)%=mod,(c[1]-=s[i][1]+s[l-1][0]-2*mod)%=mod;
            else if(len%4==2) (c[0]-=s[i][0]+s[l-1][0]-2*mod)%=mod,(c[1]-=s[i][1]+s[l-1][1]-2*mod)%=mod;
            else if(len%4==3) (c[0]-=s[i][0]+s[l-1][1]-2*mod)%=mod,(c[1]-=s[i][1]-s[l-1][0]-mod)%=mod;
            else (c[0]-=s[i][0]-s[l-1][0]-mod)%=mod,(c[1]-=s[i][1]-s[l-1][1]-mod)%=mod;
        }
    }
    cout<<dp[n];
    return 0;
}
```

---

### 题解 7：题解：AT_abc435_g [ABC435G] Domino Arrangement

- 作者：EzSun（UID 1020531）
- 发布时间：2026-09-24 19:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/51acodp2

好题也。

同色段长度恰为 $2$ 这个限制还是很强的，考虑围绕这个去做 dp。

设 $f_{i,j}$ 为考虑到第 $i$ 个格子，颜色为 $j$ 且合法的方案数，$g_i$ 为第 $i$ 个格子不涂色且合法的方案数，其实这两个放在一起也是完全可以的，不过因为转移方程有略微不同就分开写了。

容易得到转移方程
$$
f_{i,j}=\sum_{k \neq j}f_{i-2,k}
\\
g_{i}=\sum_{k} f_{i-1,k}+g_{i-1}
$$
令 $sum_i=\sum_{j} f_{i,j}$，则
$$
f_{i,j}=sum_{i-2}-f_{i-2,j}
\\
g_i=sum_{i-1}+g_{i-1}
$$
空间复杂度可以通过一个滚动数组来做到 $O(m)$。时间复杂度这里的优化方式也比较多。注意到 $f$ 的转移在利用滚动数组后其实可以视作全局乘 $-1$ 再做一个全局加法。线段树显然是可以的，我这里用了一个数组打标记的维护方法。

具体地，记录一下当前适用于 $i$ 的颜色个数，再去维护全局和。在每个颜色出现和消失的地方记录一下做到 $O(1)$ 增删。同时维护全局的乘法和加法标记，规定每一处的真实值为 $aw_x+b$。加入颜色时算出其所对应的 $w_x$ 即可。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define gc getchar
#define ll long long
const int N = 5e5 + 7, P = 998244353;
int n, m;
vector<int>app[N], del[N];
ll sum[N], g[N];
int read(){
	int res = 0;
	char c = gc();
	while(c < '0' || c > '9') c = gc();
	while(c >= '0' && c <= '9'){
		res = (res << 1) + (res << 3) + (c - 48);
		c = gc();
	}
	return res;
}
struct DS{
	ll w[N];
	ll a = 1, b = 0;
	int cnt;
	ll sum;
	void add(int x){
		cnt++;
		w[x] = ((P - b) * a + P) % P;
	}
	void del(int x){
		sum = (sum - (a * w[x] % P + b) % P + P) % P;
		w[x] = 0;
		cnt--;
	}
	void push_mul(ll d){
		b = (b * d % P + P) % P;
		a = (a * d % P + P) % P;
		sum = (sum * d % P + P) % P;
	}
	void push_add(ll d){
		b = (b + d) % P;
		sum = (sum + cnt * d % P) % P; 
	}
	ll Query(){
		return sum;
	}
}T[2];
int main(){
	n = read(), m = read();
	for(int i = 1, l, r; i <= m; i++){
		l = read(), r = read();
		if(l == r) continue;
		app[l + 1].push_back(i);
		del[r + 1].push_back(i);
	}
	g[0] = g[1] = 1;
	for(int i = 2, now = 0, pre = 1; i <= n; i++, now ^= 1, pre ^= 1){
		for(int j : app[i]){
			T[now].add(j);
			T[pre].add(j);
		}
		for(int j : del[i]){
			T[now].del(j);
			T[pre].del(j);
		}
		T[now].push_mul(-1);
		T[now].push_add((g[i - 2] + sum[i - 2]) % P);
		g[i] = (sum[i - 1] + g[i - 1]) % P;
		sum[i] = T[now].Query();
	}
	printf("%lld\n", (sum[n] + g[n]) % P);
	return 0;
} 
```

---

### 题解 8：关联板块：动态规划 -> 容斥转移 | 数据结构 -> 点亮点

- 作者：GY程袁浩（UID 566363）
- 发布时间：2025-12-22 14:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xblx3kam

朴素 DP 直接维护 $f_{i,1/2}$ 表示当前选择颜色为 $i$，长度为 $1/2$ 的方案数，$g_{i}$ 表示当前不选的方案数。

最后的方案数是 $f_{n,2}+g_{n}$。

转移：$f_{i,2}=f'_{i,1}$，$f_{i,1}=\sum_{j\ne i}f'_{j,2}+g_{i-1}$，$g_{i}=g_{i-1}+\sum_{j} f_{j,2}$。其中 $f'$ 表示还未更新该点的 $f$。

第一个和第二个式子是在交换 $f'_{i,1},f'_{i,2}$ 得到 $f''_{i,1},f_{i,2}$，然后对 $f''_{i,1}=f_{i,2}'$ 做一些操作。$g_{i}$ 则为对 $f_{i,2}$ 求和。

直接考虑线段树，维护两颗线段树，再维护它们的索引，交换两个线段树直接交换索引就行了。对于 $f_{i,1}''$ 做的操作是对于每个颜色只有自己不合到自己身上，容斥一下 $\sum_{j\ne i} f''_{j,1}=\sum_{j} f''_{j,1} -f''_{i,1}$。这个操作变成了全局乘负一，全局加全局和 $sum$。

为了当前必须选择合法的颜色，我们在线段树上点亮当前能够选择的点，等到选择区间末尾，再将颜色熄灭，这样最多只做 $O(m)$ 次改变单点状态。每次询问和修改只考虑点亮的点，具体的加操作需要维护区间点亮点个数。

[通过代码](https://atcoder.jp/contests/abc435/submissions/71751534)。

---

### 题解 9：题解：AT_abc435_g [ABC435G] Domino Arrangement

- 作者：StеlІаwіnD（UID 222865）
- 发布时间：2025-12-17 18:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/18aub6gg

设 $f_{i,j}$ 表示考虑到前 $i$ 位，在 $[i-1,i]$ 位置放一个颜色为 $j$ 的总方案数，记 $S
_i$ 为考虑到前 $i$ 位的总方案数，$T_i$ 为考虑到前 $i$ 位，且在 $[i-1,i]$ 位置放骨牌的方案数，$C_i$ 表示在 $[i-1,i]$ 位置可以放置的骨牌的种类数。则 $f_{i,j}=[[i-1,i]\subset[l_j,r_j]](S_{i-2}-f_{i-2,j})$。

那么就有 
$$
\begin{aligned}
T_i&=\sum_j F_{i,j}\\
&=\sum_{j}[[i-1,i]\subset[l_j,r_j]](S_{i-2}-f_{i-2,j}) \\
&=C_iS_{i-2}-\sum_{j}[[i-1,i]\subset[l_j,r_j]]f_{i-2,j}
\end{aligned}
$$

注意到右边的形式与 $T_{i-2}=\sum_j[[i-3,i-2]\subset[l_j,r_j]]f_{i-2,j}$ 类似。记 $P=\sum_{j}[[i-1,i]\subset[l_j,r_j]]f_{i-2,j}$。

观察两者的区别，容易得到 $T_{i-2}-P=\sum_j[r_j=i-2/i-1]f_{i-2,j}$。

接下来问题就变成了：如何计算 $\sum_j[r_j=i-2/i-1]f_{i-2,j}$。

注意到在 $i<r_j$ 时，$f_{i,j}=S_{i-2}-f_{i-2,j}=S_{i-2}-S_{i-4}+f_{i-4,j}=S_{i-2}-S_{i-4}+S_{i-6}+f_{i-4,j}=\dots$，直到下标遇到 $l_i$ 为止。计算 $S$ 在与 $4$ 同余的等价类下的前缀和即可通过 $l_i$ 计算 $f_{i,j}$。

这样我们就算出了 $P$ 的值。也就可以计算 $T_i$ 了。由于 $S$ 是 $T$ 的前缀和数组，同样也可以容易的计算出 $S$ 数组。最终的答案即为 $S_n$。

注意到对于每个 $j$ 最多只会计算两次 $f_{i,j}$，不难得到时间复杂度为 $O(n)$。

---

### 题解 10：题解：AT_abc435_g [ABC435G] Domino Arrangement

- 作者：pvzelyyds（UID 451876）
- 发布时间：2025-12-07 23:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i03rynr1

# Solution
考虑 dp，直接将颜色加入状态显然不可取，于是令 $dp_i$ 表示只考虑 $i\sim n$ 区间的方格，且 $i$ 左侧**强制为无色**的涂色方案数，这样就规避了枚举颜色的问题。

考虑如何转移，第 $i$ 格不涂色的方案数为 $dp_{i+1}$，以下讨论第 $i$ 格涂色的情况。

由于我们规定了第 $i$ 格左侧为无色，那么由题意知第 $i$ 和第 $i+1$ 格必须涂相同颜色。令 $s_i$ 表示可以同时给 $i$ 、 $i+1$ 上色的颜色数量，这个数组的值可以由差分线性得到。那么转移的方程似乎是 $dp_i=dp_{i+1}+s_i\times dp_{i+2}$，但是很快我们就会发现这样的转移将连续四格相同颜色（即 $i,i+1,i+2,i+3$ 同色）的情况也算了进去，需要把这部分贡献减去，其值为 $S_{i,4}\times dp_{i+4}$，其中 $S_{i,j}$ 表示可以同时给区间 $[i,i+j-1]$ 所有格子上色的颜色数量，当然同理这样会多减连续六格同样颜色的情况需要再加回去，于是容斥转移的式子就非常明显了： $dp_i=dp_{i+1}+\sum\limits_{k=1}^{\infty} (-1)^{k+1}S_{i,2k}\times dp_{i+2k}$，直接暴力转移并计算 $S$ 的复杂度是 $O(n^2)$ 的，需要继续优化。

由于 $S$ 数组本身性质不太好，似乎难以优化，我们考虑拆贡献，也就是比较计算 $dp_i$ 和 $dp_{i+2}$ 时两者后面那坨容斥的式子有什么区别。以下举一个举例例子方便理解。

假设现在要计算 $dp_1$ 的值，且当计算 $dp_3$ 时已经得到了 $dp_3$ 的容斥式子为 $13dp_5-9dp_7+6dp_9-2dp_{11}$，即 $S_{3,2}=13,S_{3,4}=9,S_{3,6}=6,S_{3,8}=2$，且此时有一种颜色覆盖了区间 $[3,9]$，考虑这种颜色对 $S$ 的贡献变化，很显然会导致 $S_{1,4}\sim S_{1,8}$ 的值相比 $S_{3,2}\sim S_{3,6}$ 都减 $1$ 而 $S_{1,10}$ 不变。于是新的容斥式子为 $-12dp_5+8dp_7-5dp_9+2dp_{11}$，相比$dp_3$ 容斥式子的相反数差了 $dp_5-dp_7+dp_9$，而这个贡献差是可以用区间和 $O(1)$ 计算的，注意不要忘记加上计算 $dp_1$ 时新加入的贡献 $dp_3\times S_{1,2}$。于是每次枚举对容斥贡献有影响的颜色（即起始位置为 $i+1$ 或 $i+2$ 的所有颜色），可以在 $O(m)$ 的时间内完成所有转移，总复杂度 $O(n+m)$。

![](https://cdn.luogu.com.cn/upload/image_hosting/fi3wfa45.png?x-oss-process=image/resize,m_lfit,h_1700,w_2250)

具体实现细节比较多，下标 $i$ 和 $i+2$ 之间的容斥贡献差总是形如 $dp_{i+4}-dp_{i+6}+dp_{i+8}-dp_{i+10}+\cdots+(-1)^kdp_{i+2k}$ 的形式，其中 $k$ 是满足 $i+2k\ge$ 颜色右端点的最小的 $k$，可以根据下标 $i$ 模 $4$ 的值分类计算 $dp$ 数组的区间和，注意边界条件和计算区间和的细节。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int mod = 998244353;
const int maxn = 5e5 + 10;
ll dp[maxn], s[maxn], suf_dp[maxn], suf_v[maxn];
vector<int>v[maxn];
int n, m, l, r;
ll sum(int l, int r) {
	if (l > r) return 0;
	if ((r - l) % 4 == 0) return (suf_dp[l] - suf_dp[r + 4]) - (suf_dp[l + 2] - suf_dp[r + 2]);
	return (suf_dp[l] - suf_dp[r + 2]) - (suf_dp[l + 2] - suf_dp[r + 4]);
}
int main() {
    ios::sync_with_stdio(false); cin.tie(0);
    cin >> n >> m;
    while (m--) {
    	cin >> l >> r;
    	s[l]++; s[r]--;
    	v[l].push_back(r);
    }
    for (int i = 1; i <= n; i++) s[i] += s[i - 1];
    dp[n] = dp[n + 1] = suf_dp[n] = suf_dp[n + 1] = 1;
	for (int i = n - 1; i >= 1; i--) {
		suf_v[i] = (s[i] * dp[i + 2] - suf_v[i + 2]) % mod;
		for (int k = 1; k <= 2; k++) {
			for (auto it : v[i + k]) {
				(suf_v[i] += sum(i + 4, it + (it - i) % 2)) %= mod;
			}
		}
		dp[i] = (dp[i + 1] + suf_v[i] + mod) % mod;
		suf_dp[i] = (suf_dp[i + 4] + dp[i]) % mod;
	}
	cout << dp[1] << '\n';
    return 0;
}
```

---

### 题解 11：题解：AT_abc435_g [ABC435G] Domino Arrangement

- 作者：Tomle（UID 942161）
- 发布时间：2025-12-07 12:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ntzjwn42

线性做法。

考虑 dp，$f_i$ 表示前 $i$ 个格子且第 $i$ 个格子有颜色的方案数。记他的前缀和为 $g_i=\sum_{j=1}^if_j$。

我们考虑当格子 $i$ 和 $i-1$ 能同时染颜色 $c$ 时，一个 naive 的转移是 $f_i\gets g_{i-2}$，但是我们要保证 $i-3$ 不能染颜色 $c$。考虑容斥，贡献大概形如 $g_{i-2}-(g_{i-4}-(g_{i-6}-\cdots))=g_{i-2}-g_{i-4}+g_{i-6}\cdots$，记 $h_i=g_i-h_{i-2}$，若颜色 $c$ 的右端点在 $l$，则贡献为 $h_{i-2}\pm h_{l-2/l-3}$。

然后按照 $i-l\bmod 4$ 的情况分讨一下。

```cpp
int n, m, l, r, f[N], g[N], h[N];
struct Eve { int typ, l, r; };
vector <Eve> tg[N];

inline void ad(int &a, int b) { a = (a + b) % mod; }
inline void da(int &a, int b) { a = (a - b + mod) % mod; }
void solve() {
	rd(n), rd(m);
	rep(i, 1, m) {
		rd(l), rd(r);
		tg[l].pb({1, l, r});
		tg[r].pb({2, l, r});
	}
	f[0] = g[0] = h[0] = 1;
	int c = 0;
	vector <vector <int> > sav(4, vector <int> (2));
	rep(i, 1, n) {
		if (i > 1) f[i] = 1ll * c * h[i - 2] % mod;
		rep(j, 0, 3) {
			int df = (i - j + 4) & 3;
			if (df == 0) da(f[i], sav[j][0]);
			else if (df == 1) ad(f[i], sav[j][1]);
			else if (df == 2) ad(f[i], sav[j][0]);
			else da(f[i], sav[j][1]);
		}
		g[i] = (g[i - 1] + f[i]) % mod;
		if (i > 1) h[i] = (g[i] - h[i - 2] + mod) % mod;
		else h[i] = g[i];
		// cout << i << "  " << f[i] << "  " << g[i] << "  " << h[i] << "  " << c << endl;
		for (auto [op, l, r] : tg[i]) {
			// cout << i << "  " << op << "  " << l << "     " << r << endl;
			if (op == 1) {
				c++;
				if (l >= 2) ad(sav[l & 3][0], h[l - 2]);
				if (l >= 3) ad(sav[l & 3][1], h[l - 3]);
			} else {
				c--;
				if (l >= 2) da(sav[l & 3][0], h[l - 2]);
				if (l >= 3) da(sav[l & 3][1], h[l - 3]);
			}
			// cout << c << endl;
		}
	}
	cout << g[n];
}
```

---

### 题解 12：题解：AT_abc435_g [ABC435G] Domino Arrangement

- 作者：Hoshino_Echo（UID 547238）
- 发布时间：2025-12-17 21:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vteqpaq4

我纯 【数据删除】。

容斥这种东西能不用肯定别用。

考虑线段树优化 dp。

我们考虑一个复杂度大点的 dp。

$dp_{i,j,0/1}$ 表示前 $i$ 个第 $i$ 个选择了第 $j$ 个颜色且上一个是否选择了相同的颜色。

转移显而易见。

然后我们发现操作只有求和。

对于加负号考虑直接变成区间乘 $-1$。

对于已经无用的区间记得改 $siz$，然后统计值的时候不要统计。

做完了。

---

