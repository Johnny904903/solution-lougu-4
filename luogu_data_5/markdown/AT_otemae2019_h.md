# AT_otemae2019_h 美味しい飴 (Candy is Delicious)

- 难度：提高+/省选−（difficulty=5）
- 标签：分治, 二区间合并（猫树分治）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_otemae2019_h

## 题目描述

有 $N$ 个糖果，第 $i$ 个糖果的美味度为 $A_i$。

定义 $f(l,r)$（$1 \leq l \leq r \leq N$）为从第 $l$ 个到第 $r$ 个糖果中，在如下条件下能吃到的糖果美味度总和的最大值。

条件：不能连续吃两个糖果。也就是说，对于所有满足 $l \leq i < r$ 的 $i$，不能同时吃第 $i$ 个和第 $i+1$ 个糖果。

给定每个糖果的美味度，请编写程序，计算所有满足 $1 \leq l \leq r \leq N$ 的 $(l, r)$ 组合的 $f(l, r)$ 之和，并输出其对 $998\,244\,353$ 取模的结果。

## 输入格式

输入以如下格式从标准输入读入：

> $N$ $A_1$ $A_2$ $\cdots$ $A_N$

## 输出格式

请输出所有满足 $1 \leq l \leq r \leq N$ 的 $(l, r)$ 组合的 $f(l, r)$ 之和对 $998\,244\,353$ 取模的结果，输出一行。

## 样例

### 样例输入 #1

```text
3
1 2 3
```

### 样例输出 #1

```text
15
```

### 样例输入 #2

```text
4
1 100 100 1
```

### 样例输出 #2

```text
805
```

### 样例输入 #3

```text
1
1000000000
```

### 样例输出 #3

```text
1755647
```

### 样例输入 #4

```text
10
850534838 749655434 745817507 991867417 645519349 373697182 427765279 182404140 260664174 366393413
```

### 样例输出 #4

```text
554337161
```

## 提示

## 限制条件

- $1 \leq N \leq 200\,000$。
- $1 \leq A_i \leq 1\,000\,000\,000$（$1 \leq i \leq N$）。

## 子任务

1. （10 分）$N \leq 300$。
2. （20 分）$A_i \leq 300$（$1 \leq i \leq N$）。
3. （70 分）无额外限制。

## 样例解释 1

当 $l=2, r=3$ 时，不能同时吃第 2 个和第 3 个糖果，最优是只吃第 3 个糖果，所以 $f(l,r)=3$。当 $l=1, r=3$ 时，最优是吃第 1 个和第 3 个糖果，所以 $f(l,r)=1+3=4$。输出的值为 $f(1,1)+f(1,2)+f(1,3)+f(2,2)+f(2,3)+f(3,3)=1+2+4+2+3+3=15$。

## 样例解释 3

请输出对 $998\,244\,353$ 取模的结果。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_otemae2019_h 美味しい飴 (Candy is Delicious)

- 作者：pyz51（UID 1188369）
- 发布时间：2026-07-20 20:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/476qlbls

[题目传送门](https://www.luogu.com.cn/problem/AT_otemae2019_h)

[双倍经验](https://www.luogu.com.cn/problem/P7482)

[ATcoder](https://atcoder.jp/contests/otemae2019/tasks/otemae2019_h)

[AC 记录](https://atcoder.jp/contests/otemae2019/submissions/77698436)

# 题意简述

定义 $f_{l,r}$ 为序列中第 $l$ 到 $r$ 个中选不相邻的数的和，求所有 $f_{l,r}$ 的总和。

# 题解

考虑统计贡献，对于这个序列分治，左端点为 $l$，右端点为 $r$，中间为 $mid$。

首要问题是怎么合并两侧的答案，注意到跨 $mid$ 的区间可以看作左侧的后缀和右侧的前缀，先处理这两个。

先考虑右侧的前缀，左侧的后缀可以使用相似的处理办法。令 $pre_{i,0,1}$ 表示不选第 $mid+1$ 个元素，遍历到第 $i$ 个元素并选择的情况，$pre_{i,0,0}$就是不选第 $i$ 个元素，$pre_{i,1,0}$ 是选第 $mid+1$ 个元素，不选第 $i$ 个元素，$pre_{i,0,0}$ 同理。

可以推出下面的递推式：
$$
pre_{i,0,1}=\max\{ pre_{i-2,0,1}+A_i,pre_{i-1,0,1} \} \\
pre_{i,0,0}=\max\{ pre_{i-1,0,0},pre_{i-1,0,1} \}
\\
pre_{i,1,1}=\max\{ pre_{i-1,1,0}+A_i,pre_{i-1,1,1} \}
\\
pre_{i,1,0}=\max\{ pre_{i-1,1,0},pre_{i-1,1,1} \}
$$
直接 $O(n)$ 转移即可。

为方便表示，令 $r_{0,i}=\max\{ pre_{r,0,0},pre_{r,0,1} \}$，$r_{1,i}=\max\{ pre_{r,1,0},pre_{r,1,1} \} $，左侧的为 $l_{0/1}$。

现在考虑合并处理出来的前后缀，可以想到对于区间 $[ L,R ]$，答案是：
$$\max\{ l_{0,L}+r_{0,R},l_{1,L}+r_{0,R},l_{0,L}+r_{1,R} \}$$

暴力计算是 $O(n^2)$ 的，不可接受，考虑优化。

考虑什么时候选 $l_{0,L}$。  
第一种是 $l_{0,L}\ge l_{1,L}$，第二种是 $l_{0,L}+r_{1,R}\ge l_{1,L}+r_{0,R}$。  
对于第二种，移项得 $l_{1,L}-l_{0,L}\le r_{1,R}-r_{0,R}$。  
因此可以将 $l_{0/1}$ 按 $l_{1,i}-l_{0,i}$ 排序，用 $r_{1,j}-r_{0,j}$ 去里面二分，就能将选 $l_0$ 和 $l_1$ 的区间分开，就可以 $O(n\log n)$ 的算出贡献，当前分治的贡献就求完了。

总时间复杂度 $O(n\log^2 n)$。

**注意：中间不要取模，因为要求 $\max$，建议使用 __int128。**

# AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int __int128
const int N=1e6+5;
const int M=2e5+5;
const int inf=2147483647;
const int lof=9223372036854775807;
#define ll __int128
#define bug cout<<"...here..."<<endl;
#define mem(a,b) memset(a,b,sizeof a)
#define CLOSE ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
#define F first
#define S second
#define lowbit(x) (x&-x)
inline ll read(){
    ll x=0,f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9'){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=getchar();
    }
    return x*f;
}
int Stack[105];
inline void print(ll x){
    int cnt=0;
    if(!x) putchar('0');
    if(x<0) putchar('-'),x=-x;
    while(x){
        Stack[++cnt]=x%10;
        x/=10;
    }
    while(cnt--) putchar((char)Stack[cnt+1]+'0');
    return;
}
int n,a[N],ans;
const int iinf=(int)-12e18;
void solve(int l,int r){
    if(l==r){
        ans+=a[l];
        return;
    }
    int mid=(l+r)>>1;
    solve(l,mid);
    solve(mid+1,r);
    int llen=mid-l+1,rlen=r-mid;
    vector<int> l0(llen),l1(llen),r0(rlen),r1(rlen),lmax(llen),rmax(rlen),dell(llen),delr(rlen),prel0(llen+1),prelm(llen+1),tmp(llen);
    int s00=0,s01=iinf,s10=iinf,s11=a[mid];
    l0[0]=0,l1[0]=a[mid];
    lmax[0]=a[mid];
    dell[0]=a[mid];
    for(int i=1;i<llen;i++){
        int t=mid-i;
        int p00=s00,p01=s01,p10=s10,p11=s11;
        int now00=max(p00,p10),now01=max(p01,p11);
        int now10=p00+a[t],now11=p01+a[t];
        s00=now00,s01=now01,s10=now10,s11=now11;
        l0[i]=max(s00,s10),l1[i]=max(s01,s11);
        lmax[i]=max(l0[i],l1[i]);//求lmax避免分讨
        dell[i]=lmax[i]-l0[i];
    }
    s00=0,s01=iinf,s10=iinf,s11=a[mid+1];
    r0[0]=0,r1[0]=a[mid+1];
    rmax[0]=a[mid+1];
    delr[0]=a[mid+1];
    for(int i=1;i<rlen;i++){
        int t=mid+i+1;
        int p00=s00,p01=s01,p10=s10,p11=s11;
        int now00=max(p00,p01),now01=p00+a[t];
        int now10=max(p10,p11),now11=p10+a[t];
        s00=now00,s01=now01,s10=now10,s11=now11;
        r0[i]=max(s00,s01),r1[i]=max(s10,s11);
        rmax[i]=max(r0[i],r1[i]);
        delr[i]=rmax[i]-r0[i];
    }
    vector<int> id(llen);
    iota(id.begin(),id.end(),0);
    sort(id.begin(),id.end(),[&](int x,int y){
        if(dell[x]==dell[y]) return x<y;
        return dell[x]<dell[y];
    });//按lmax-l1排序
    for(int i=0;i<llen;i++){
        tmp[i]=dell[id[i]];
        prelm[i+1]=prelm[i]+lmax[id[i]];
        prel0[i+1]=prel0[i]+l0[id[i]];
    }//求前缀和
    int tot=prelm[llen];
    for(int i=0;i<rlen;i++){
        int t=delr[i];
        int now=lower_bound(tmp.begin(),tmp.end(),t)-tmp.begin();//二分
        int num2=now;
        int num1=llen-now;
        int sum1=tot-prelm[now];
        int sum2=prel0[now];
        ans+=r0[i]*num1+sum1;//lmax贡献
        ans+=rmax[i]*num2+sum2;//l0贡献
    }
}
signed main(){
    n=read();
    for(int i=1;i<=n;i++) a[i]=read();
    solve(1,n);
    print((ans%998244353));
    return 0;
}
```

---

### 题解 2：题解：AT_otemae2019_h 美味しい飴 (Candy is Delicious)

- 作者：zyk_mod998244353（UID 962682）
- 发布时间：2026-07-20 20:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eze92oq5

假设只求 $f(l,r)$ 怎么做。显然 DP，设 $dp_{i}$ 表示处理到 $i$ 的最大答案。转移如下：
$$
dp_l=a_l \\
dp_{l+1}=\max(a_l,a_{l+1}) \\
dp_i=\max(dp_{i-1},dp_{i-2}+a_i)
$$

对于求所有区间的 $f$ 函数值和，考虑分治。

递归到 $[l,r]$ 的时候，我们先处理 $[l,mid]$ 与 $[mid+1,r]$ 的答案，然后再处理跨过 $mid$ 的区间的答案。

容易发现，跨过 $mid$ 的区间一定是 $[l,mid]$ 的后缀与 $[mid+1,r]$ 的前缀的拼接。我们对 $[l,mid]$ 做一个后缀的 DP，$\operatorname{f0}(i)$ 表示不选择 $mid$ 的最大答案，$\operatorname{f1}(i)$ 表示选择 $mid$ 的最大答案；再对 $[mid+1,r]$ 做前缀的 DP，$\operatorname{g0}(i)$ 表示不选择 $mid+1$ 的最大答案，$\operatorname{g1}(i)$ 表示选择 $mid+1$ 的最大答案。

容易得到跨区间的贡献 $res$：
$$
res=\sum_{L=l}^{mid}\sum_{R=mid+1}^{r} \max(\operatorname{f0}(L)+\operatorname{g1}(R),\operatorname{f1}(L)+\operatorname{g0}(R),\operatorname{f0}(L)+\operatorname{g0}(R))
$$
令 $A_i=\operatorname{f1}(i),B_i=\operatorname{f0}(i),C_i=\operatorname{g0}(i),D_i=\max(\operatorname{g1}(i),\operatorname{g0}(i))$，得到：
$$
res=\sum_{i=l}^{mid}\sum_{j=mid+1}^{r} \max(A_i+C_j,B_i+D_j) \\
=\sum_{i=l}^{mid}\sum_{j=mid+1}^{r} \max((A_i-B_i)+(C_j-D_j),0)+B_j+D_j
$$
令 $p_i=A_i-B_i,q_i=C_i-D_i$ 得到：
$$
res=\sum_{i=l}^{mid}\sum_{j=mid+1}^{r} \max(p_i+q_j,0)+\sum_{i=l}^{mid} B_i(r-mid)+\sum_{i=mid+1}^r D_i(mid-l+1)
$$
后面两部分 $O(n)$ 计算即可，难点在于计算 $\sum_i \sum_j \max(p_i+q_j,0)$。

$p,q$ 是独立的，我们可以对每一个 $p_i$，计算所有有贡献的 $q_j$ 之和。具体地，我们把 $q$ 从小到大排序，二分第一个大于等于 $-p_i$ 的位置 $P$，那么 $j \geq P$ 的 $q_j$ 是有贡献的，使用后缀和即可。

总时间复杂度：$O(n \log^2 n)$。

---

### 题解 3：题解：AT_otemae2019_h 美味しい飴 (Candy is Delicious)

- 作者：Imerance1018（UID 1016560）
- 发布时间：2026-07-20 18:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nasjoyxm

考虑分治然后计算跨区间中点的贡献。具体地，分别对左区间每个糖果 $i$ 求出 $f_{i,0/1}$ 表示区间 $[i,mid]$ 强制不选/选 $a_{mid}$ 的最大收益，同理对右边每个糖果 $i$ 求出 $g_{i,0/1}$ 表示区间 $[mid+1,i]$ 强制不选/选 $a_{mid+1}$ 的最大收益。令 $h_{i,0} \gets g_{i,0}$，$h_{i,1} \gets \max(g_{i,0},g_{i,1})$。

然后我们相当于要求 $\sum_{i}{\sum_{j} \max(f_{i,0}+h_{j,1},f_{i,1}+h_{j,0})}$。考虑将 $\max$ 拆开，相当于 $f_{i,0}-f_{i,1} \ge h_{i,0}-h_{i,1}$ 时取 $f_{i,0}+h_{j,1}$，反之则取 $f_{i,1}+h_{j,0}$。将 $h_{i,0}-h_{i,1}$ 排序后二分即可。时间复杂度 $O(n \log^2 n)$。

::::info[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define inf 1e18
#define rep(i,a,b) for(int i=(a);i<=(int)(b);i++)
#define per(i,a,b) for(int i=(a);i>=(int)(b);i--)
using namespace std;
const int N=1e5+10,mod=998244353;
int n,a[N],ans;
int f[N][2],p[N],dlt[N],pre[2][N];
void solve(int l,int r)
{
    if(l==r) return ans=(ans+a[l])%mod,void();
    int mid=(l+r)>>1;
    solve(l,mid),solve(mid+1,r);
    if(mid==r) return;

    f[mid][0]=0,f[mid-1][0]=a[mid-1];
    per(i,mid-2,l) f[i][0]=max(f[i+2][0]+a[i],f[i+1][0]);
    f[mid][1]=a[mid],f[mid-1][1]=a[mid];
    per(i,mid-2,l) f[i][1]=max(f[i+2][1]+a[i],f[i+1][1]);

    f[mid+1][0]=0,f[mid+2][0]=a[mid+2];
    rep(i,mid+3,r) f[i][0]=max(f[i-2][0]+a[i],f[i-1][0]);
    f[mid+1][1]=a[mid+1],f[mid+2][1]=a[mid+1];
    rep(i,mid+3,r) f[i][1]=max(f[i-2][1]+a[i],f[i-1][1]);
    rep(i,mid+1,r) f[i][1]=max(f[i][1],f[i][0]);
    int len=r-mid;
    rep(i,mid+1,mid+len) p[i-mid]=i;
    sort(p+1,p+len+1,[&](int x,int y){return f[x][0]-f[x][1]<f[y][0]-f[y][1];});
    rep(i,1,len) pre[0][i]=pre[0][i-1]+f[p[i]][0],pre[1][i]=pre[1][i-1]+f[p[i]][1],dlt[i]=f[p[i]][0]-f[p[i]][1];
    rep(i,l,mid)
    {
        int cur=f[i][0]-f[i][1],ps=upper_bound(dlt+1,dlt+len+1,cur)-dlt-1;
        ans=(ans+f[i][0]*ps%mod+f[i][1]*(len-ps)%mod+pre[1][ps]+pre[0][len]-pre[0][ps])%mod;
    }
}

signed main()
{
    //freopen("flower.in","r",stdin);
    //freopen("flower.out","w",stdout);
    ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    cin>>n;
    rep(i,1,n) cin>>a[i];
    solve(1,n);
    cout<<ans<<"\n";

    return 0;
}
``````
::::

---

