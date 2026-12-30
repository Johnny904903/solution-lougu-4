# AT_abc455_f [ABC455F] Merge Slimes 2

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 线段树, 分块
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc455_f

## 题目描述

有一个长度为 $N$ 的非负整数序列 $A$，初始时所有元素均为 $0$。现有 $Q$ 个操作，按照顺序依次处理。
对于第 $q$ 个操作，给定整数 $l_q, r_q$，满足 $1 \leq l_q \leq r_q \leq N$，以及一个正整数 $a_q$。请按如下步骤依次进行：

- 对 $A_{l_q}, A_{l_q+1}, \dots, A_{r_q}$ 中的每个元素都加上 $a_q$。
- 然后，令 $M = r_q - l_q + 1$，设 $B = (B_1, B_2, \dots, B_M) = (A_{l_q}, A_{l_q+1}, \dots, A_{r_q})$，请解答以下问题：

> 有 $M$ 个史莱姆，第 $m$ 个史莱姆的重量为 $B_m$。
> 一共进行 $M-1$ 次操作，每次操作选择两个史莱姆合并。
> 当合并重量为 $x$ 和 $y$ 的两个史莱姆时，会出现一个重量为 $x+y$ 的新史莱姆，原来的两个史莱姆消失，花费为 $x \times y$。
> 请计算这 $M-1$ 次合并的最小可能总代价，并对 $998244353$ 取模。

注意，序列 $A$ 在每次操作中的变化会影响后续操作。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $Q$
> $l_1$ $r_1$ $a_1$
> $l_2$ $r_2$ $a_2$
> $\vdots$
> $l_Q$ $r_Q$ $a_Q$

## 输出格式

共输出 $Q$ 行，第 $q$ 行输出第 $q$ 个操作的答案。

## 样例

### 样例输入 #1

```text
5 4
1 3 22
3 4 13
5 5 455
1 5 1000000000
```

### 样例输出 #1

```text
1452
455
0
21421644
```

## 提示

### 样例解释 1

第一次操作后，$A = (22, 22, 22, 0, 0)$，$B = (22, 22, 22)$。如果先合并第一个和第三个史莱姆，花费 $22 \times 22 = 484$，再合并剩下的两个，花费 $22 \times 44 = 968$，总代价为 $484 + 968 = 1452$，且无法得到更小的总花费。
第二次操作后，$A = (22, 22, 35, 13, 0)$，$B = (35, 13)$，答案为 $35 \times 13 = 455$。

### 数据范围

- $1 \leq N \leq 10^5$
- $1 \leq Q \leq 10^5$
- $1 \leq l_q \leq r_q \leq N$
- $1 \leq a_q \leq 10^9$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解 ABC455F - Merge Slimes 2

- 作者：JuRuoOIer（UID 476093）
- 发布时间：2026-04-26 16:34
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/k5yec8t0

# 题解 ABC455F - Merge Slimes 2

[其他题](https://www.luogu.com.cn/article/f17bmlii)

自评：下位绿。

手速场毁我青春，只有不到 $1900$ perf。好在号上没分。

## 简要题意

有初值为 $0$、长度为 $n$ 的数组，$q$ 次询问，每次询问给定 $u,v,w$，先将下标在 $[u,v]$ 内的数加上 $w$，再求下面问题的答案：

> 将区间内的各数进行合并，两个数 $x,y$ 合并时得到一个新数 $x+y$ 并产生 $xy$ 的贡献，求合并成一个数后最大的总贡献。

后面的询问只继承前面的区间加，不继承前面的合并。

数据范围：$n,q\le 10^5$。

## 做法

首先请准备一句尽可能难听的粗话。

考虑合并问题的答案什么时候是最大的。你惊奇地发现，事实上由于合并完后的数是两数相加，所以每个数最后都会和**其他**所有数乘一遍，**与具体的合并顺序无关**。好的现在可以大声地喊出刚才准备的粗话来赞颂出题人的功德了。

于是我们需要求出每个数与其他数都乘一遍的答案。如果加上自己乘自己的贡献，那答案显然是区间和的平方；故实际的答案是区间和的平方 减去 区间每个数的平方的和。前者是线段树板子，后者其实也是，不过打 tag 的时候要用到完全平方公式 $(a+b)^2=a^2+2ab+b^2$，故原和为 $a$ 的区间加上 $b$ 之后各数和的平方就应该增加 $2ab+b^2$。注意别把那个 $2$ 漏了，我因为这个浪费了 $5$ 分钟。

复杂度 $O(q\log n)$。

```cpp
//Please ignore those headfiles.I write them just because
//DEV-C++ won't support completion if i use <bits/stdc++.h>
#include<iostream>
#include<cstdio>
#include<cstdlib>
#include<cstring>
#include<ctime>
#include<cmath>
#include<cctype>
#include<string>
#include<algorithm>
#include<vector>
#include<map>
#include<unordered_map>
#include<set>
#include<queue>
#define ll long long
#define ull unsigned long long
#define lf double
#define ld long double
#define LL __int128
#define ui unsigned int
using namespace std;
const ll mod=998244353;
struct node{
	ll ls,rs,s,ss,tag;
};
node t[200010];
ll n,q,u,v,w,p=2;
inline ll ksm(ll x,ll y){
	if(y==0)return 1;
	if(y==1)return x;
	ll tmp=ksm(x,y>>1);
	return y&1?tmp*tmp%mod*x%mod:tmp*tmp%mod;
}
void build(ll now,ll l,ll r){
	if(l==r){
		return ;
	}
	ll mid=(l+r>>1);
	t[now].ls=(p++);
	build(t[now].ls,l,mid);
	t[now].rs=(p++);
	build(t[now].rs,mid+1,r);
}
void pushdown(ll now,ll l,ll r){
	ll mid=(l+r>>1);
	t[t[now].ls].ss+=t[now].tag*t[now].tag%mod*(mid-l+1)%mod+t[now].tag*t[t[now].ls].s*2%mod;
	t[t[now].ls].s+=t[now].tag*(mid-l+1)%mod;
	t[t[now].ls].tag+=t[now].tag;
	t[t[now].rs].ss+=t[now].tag*t[now].tag%mod*(r-mid)%mod+t[now].tag*t[t[now].rs].s*2%mod;
	t[t[now].rs].s+=t[now].tag*(r-mid)%mod;
	t[t[now].rs].tag+=t[now].tag;
	t[t[now].ls].ss%=mod;
	t[t[now].ls].s%=mod;
	t[t[now].ls].tag%=mod;
	t[t[now].rs].ss%=mod;
	t[t[now].rs].s%=mod;
	t[t[now].rs].tag%=mod;
	t[now].tag=0;
}
void upd(ll now,ll l,ll r,ll L,ll R,ll c){
	pushdown(now,l,r);
	if(l>=L&&r<=R){
		t[now].ss+=(r-l+1)*c%mod*c%mod+t[now].s*c*2%mod;
		t[now].s+=(r-l+1)*c%mod;
		t[now].tag+=c;
		t[now].s%=mod;
		t[now].ss%=mod;
		t[now].tag%=mod;
		return ;
	}
	ll mid=(l+r>>1);
	if(L<=mid){
		upd(t[now].ls,l,mid,L,R,c);
	} 
	if(R>mid){
		upd(t[now].rs,mid+1,r,L,R,c);
	}
	t[now].s=t[t[now].ls].s+t[t[now].rs].s;
	t[now].ss=t[t[now].ls].ss+t[t[now].rs].ss;
	t[now].s%=mod;
	t[now].ss%=mod;
}
ll querys(ll now,ll l,ll r,ll L,ll R){
	pushdown(now,l,r);
	if(l>=L&&r<=R){
		return t[now].s;
	}
	ll mid=(l+r>>1),ans=0;
	if(L<=mid){
		ans+=querys(t[now].ls,l,mid,L,R);
	} 
	if(R>mid){
		ans+=querys(t[now].rs,mid+1,r,L,R);
	}
	return ans%mod;
}
ll queryss(ll now,ll l,ll r,ll L,ll R){
	pushdown(now,l,r);
	if(l>=L&&r<=R){
		return t[now].ss;
	}
	ll mid=(l+r>>1),ans=0;
	if(L<=mid){
		ans+=queryss(t[now].ls,l,mid,L,R);
	} 
	if(R>mid){
		ans+=queryss(t[now].rs,mid+1,r,L,R);
	}
	return ans%mod;
}
int main(){
	ios::sync_with_stdio(0);
	cin>>n>>q;
	build(1,1,n);
	while(q--){
		cin>>u>>v>>w;
		upd(1,1,n,u,v,w);
		ll tmp=querys(1,1,n,u,v);
		cout<<(tmp*tmp%mod-queryss(1,1,n,u,v)+mod)%mod*ksm(2,mod-2)%mod<<endl;
	}
	return 0;
}
```

---

### 题解 2：题解：AT_abc455_f [ABC455F] Merge Slimes 2

- 作者：manboo（UID 1276888）
- 发布时间：2026-04-28 10:06
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/bnxweidx

题面概述：

对有 $m$ 个非负整数的序列的权值定义如下：

- 设成本初始为 $0$。

- 选择当前序列中存在的两个整数 $x,y$，在序列中删除一个 $x$ 和一个 $y$ 并加入一个 $x+y$，使成本加上 $x\times y$。

- 重复第二部操作 $m-1$ 次，得到的所有可能的成本的最小值即为权值。

现在对有 $n$ 个非负整数且初始值均为 $0$ 的序列 $A$ 进行 $q\left(1\le n,q\le10^5\right)$ 次操作，每次操作给定 $l,r\left(1\le l\le r\le n\right)$ 和整数 $a\left(1\le a\le 10^9\right)$，令 $A_l,A_{l+1},\dots,A_r$ 加上 $a$，然后求 $A_l,A_{l+1},\dots,A_r$ 的权值模 $998244353$。

抛开 $q$ 次操作，我们先来分析对于给定的有 $m$ 个非负整数的序列 $B=\{B_1,B_2,\dots,B_m\}$，其权值为多少。

- 当 $m=2$ 时，显然只进行一次操作，权值为 $B_1\times B_2$。

- 当 $m=3$ 时，有以下三种可能的选择：

  - 选择 $B_1,B_2$，序列变为 $\{B_3,B_1+B_2\}$，权值变为 $B_1\times B_2$；选择 $B_3,B_1+B_2$，序列变为 $\{B_1+B_2+B_3\}$，权值变为 $B_1\times B_2+B_1\times B_3+B_2\times B_3$。

  - 选择 $B_1,B_3$，序列变为 $\{B_2,B_1+B_3\}$，权值变为 $B_1\times B_3$；选择 $B_2,B_1+B_3$，序列变为 $\{B_1+B_2+B_3\}$，权值变为 $B_1\times B_2+B_1\times B_3+B_2\times B_3$。

  - 选择 $B_2,B_3$，序列变为 $\{B_1,B_2+B_3\}$，权值变为 $B_2\times B_3$；选择 $B_1,B_2+B_3$，序列变为 $\{B_1+B_2+B_3\}$，权值变为 $B_1\times B_2+B_1\times B_3+B_2\times B_3$。

以此类推，不难发现，权值与选择的顺序无关，是个固定的值：$\sum\limits_{i=1}^{n-1}\sum\limits_{j=i+1}^{n}\left(B_i\times B_j\right)$。

然后就是数学时间了，设 $sum=\sum\limits_{i=1}^n B_i,sumf=\sum\limits_{i=1}^{n} B_i^2$，则：

$$\begin{aligned}\sum\limits_{i=1}^{n-1}\sum\limits_{j=i+1}^{n}\left(B_i\times B_j\right)&=\sum\limits_{i=1}^{n}\frac{\sum\limits_{j=1}^{i-1}\left(B_i\times B_j\right)+\sum\limits_{j=i+1}^{n}\left(B_i\times B_j\right)}{2}\\&=\sum\limits_{i=1}^{n}\frac{\sum\limits_{j=1}^{n}\left(B_i\times B_j\right)-B_i^2}{2}\\&=\frac{\sum\limits_{i=1}^{n}\left(B_i\times\sum\limits_{j=1}^{n}B_j-B_i^2\right)}{2}\\&=\frac{\sum\limits_{i=1}^{n}\left(B_i\times\sum\limits_{j=1}^{n}B_j\right)-sumf}{2}\\&=\frac{\sum\limits_{i=1}^{n}\left(B_i\times sum\right)-sumf}{2}\\&=\frac{sum^2-sumf}{2}\end{aligned}$$

因此我们需要实现区间加，区间求和与区间求平方和，那么第一反应当然是线段树啦！

非常典了也算是，上代码：

```c++
#define int long long
const int mod=998244353;
inline int ksm(int a,int b)
{
    int res=1;
    while(b)
	{
	    if(b&1) res=res*a%mod;
	    a=a*a%mod,b>>=1;
	}
    return res;
}
const int N=1e5+10;
int n,q;
int sum[N*4],sumf[N*4],lz[N*4];
void pushdown(int x,int l,int r,int mid)
{
    if(!lz[x]) return;
    int v=lz[x];
    sumf[x<<1]=(sumf[x<<1]+2*v%mod*sum[x<<1]%mod+v*v%mod*(mid-l+1)%mod)%mod;
    sum[x<<1]=(sum[x<<1]+v*(mid-l+1)%mod)%mod;
    lz[x<<1]=(lz[x<<1]+v)%mod;
    sumf[x<<1|1]=(sumf[x<<1|1]+2*v%mod*sum[x<<1|1]%mod+v*v%mod*(r-mid)%mod)%mod;
    sum[x<<1|1]=(sum[x<<1|1]+v*(r-mid)%mod)%mod;
    lz[x<<1|1]=(lz[x<<1|1]+v)%mod;
    lz[x]=0;
}
void add(int x,int l,int r,int tl,int tr,int v)
{
    if(tl<=l&&r<=tr)
	{
	    sumf[x]=(sumf[x]+2*v%mod*sum[x]%mod+v*v%mod*(r-l+1)%mod)%mod;
	    sum[x]=(sum[x]+v*(r-l+1)%mod)%mod;
	    lz[x]=(lz[x]+v)%mod;
	    return;
	}
    int mid=(l+r)>>1;
    if(lz[x]) pushdown(x,l,r,mid);
    if(tl<=mid) add(x<<1,l,mid,tl,tr,v);
    if(tr>mid) add(x<<1|1,mid+1,r,tl,tr,v);
    sum[x]=(sum[x<<1]+sum[x<<1|1])%mod;
    sumf[x]=(sumf[x<<1]+sumf[x<<1|1])%mod;
}
int asksum(int x,int l,int r,int tl,int tr)
{
    if(tl<=l&&r<=tr) return sum[x];
    int mid=(l+r)>>1,ans=0;
    if(lz[x]) pushdown(x,l,r,mid);
    if(tl<=mid) ans=(ans+asksum(x<<1,l,mid,tl,tr))%mod;
    if(tr>mid) ans=(ans+asksum(x<<1|1,mid+1,r,tl,tr))%mod;
    return ans;
}
int asksumf(int x,int l,int r,int tl,int tr)
{
    if(tl<=l&&r<=tr) return sumf[x];
    int mid=(l+r)>>1,ans=0;
    if(lz[x]) pushdown(x,l,r,mid);
    if(tl<=mid) ans=(ans+asksumf(x<<1,l,mid,tl,tr))%mod;
    if(tr>mid) ans=(ans+asksumf(x<<1|1,mid+1,r,tl,tr))%mod;
    return ans;
}
signed main()
{
    n=read(),q=read();
    for(int i=1;i<=q;i++)
	{
	    int l=read(),r=read(),x=read()%mod;
	    add(1,1,n,l,r,x);
	    int v=asksum(1,1,n,l,r);
	    print(((v*v%mod-asksumf(1,1,n,l,r))%mod+mod)%mod*ksm(2,mod-2)%mod),puts("");
	}
    return 0;
}
```

---

### 题解 3：题解：AT_abc455_f [ABC455F] Merge Slimes 2

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-04-28 08:45
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/tm4lkyy4

[进场先憋笑](https://www.luogu.com.cn/article/g6wfe0l2)。

---

用分配律拆一下可以发现，怎么操作都不影响答案是区间中每个点对的乘积。

区间问题带修，考虑上一个线段树。

如果我们知道左右区间的答案 $ans_l$ 与 $ans_r$ 和区间和 $sum_l$ 与 $sum_r$，合并区间答案的时候，新区间的答案就是 $ans_l+ans_r+sum_l\times sum_r$。

于是这个东西查找就做完了，只需要多维护一个区间和即可。

考虑怎么维护修改。

其实只需要维护一个区间整体加上某个数以后新答案怎么变化就好了，然后上个懒标记。

假设这个区间原先的所有数字是 $a_{l\sim r}$ 且元素和是 $S$，那么集体增加 $x$ 答案会加上：

$$x\times\sum_{i=l}^r(S-a_i+(i-l)x)$$

设区间长度 $siz=r-l+1$，化简一下可以得到：

$$\frac{siz\times(siz-1)}{2}x^2+x\times (n-1)\times S$$

直接维护即可。

时间复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define eps (1e-12)
#define inf ((int)1e18)
#define lowbit(x) ((x)&(-(x)))
#define mod 998244353
#define int long long
#define N 100005
using namespace std;
inline char get_char(bool op);
inline int read();
inline void print(int x);
inline int qpow(int a,int b=mod-2);
inline int gcd(int a,int b);
struct seg_tr{
    int tr[(N<<2)+5],lz[(N<<2)+5],rt[(N<<2)+5];
    void pushup(int x){
        tr[x]=tr[x<<1]+tr[(x<<1)+1];
        rt[x]=rt[x<<1]+rt[(x<<1)+1]+tr[x<<1]*tr[(x<<1)+1]%mod;
        tr[x]%=mod;
        rt[x]%=mod;
    }
    void chg(int x,int l,int r,int v){
        int n=r-l+1;
        rt[x]+=((n-1)*tr[x]%mod+n*(n-1)/2%mod*v%mod)%mod*v%mod;
        tr[x]+=v*n%mod;
        lz[x]+=v;
        lz[x]%=mod;
        tr[x]%=mod;
        rt[x]%=mod;
    }
    void pushdown(int x,int l,int r){
        int mid=(l+r)>>1;
        chg(x<<1,l,mid,lz[x]);
        chg(x<<1|1,mid+1,r,lz[x]);
        lz[x]=0;
    }
    void upd(int u,int l,int r,int L,int R,int x){
        if(L<=l&&r<=R){
            chg(u,l,r,x);
            return;
        }
        pushdown(u,l,r);
        int mid=(l+r)>>1;
        if(L<=mid)upd(u<<1,l,mid,L,R,x);
        if(R>mid)upd((u<<1)+1,mid+1,r,L,R,x);
        pushup(u);
    }
    int qs(int u,int l,int r,int L,int R){
        if(L<=l&&r<=R)return tr[u];
        pushdown(u,l,r);
        int mid=(l+r)>>1;
        int ans=0;
        if(mid>=L)ans+=qs(u<<1,l,mid,L,R);
        if(mid<R)ans+=qs((u<<1)+1,mid+1,r,L,R);
        ans%=mod;
        return ans;
    }
    int qry(int u,int l,int r,int L,int R){
        if(L<=l&&r<=R)return rt[u];
        pushdown(u,l,r);
        int mid=(l+r)>>1;
        int ans=1;
        int qwq=0;
        if(mid>=L){
            qwq+=qry(u<<1,l,mid,L,R);
            ans*=qs(u<<1,l,mid,L,R);
            ans%=mod;
            qwq%=mod;
        }else ans*=0;
        if(mid<R){
            qwq+=qry(u<<1|1,mid+1,r,L,R);
            ans*=qs(u<<1|1,mid+1,r,L,R);
            ans%=mod;
            qwq%=mod;
        }else ans*=0;
        ans%=mod;
        return (ans+qwq)%mod;
    }
}tr;
inline void solve(){
    int n,q;
    cin>>n>>q;
    while(q--){
        int l,r,x;
        cin>>l>>r>>x;
        tr.upd(1,1,n,l,r,x);
        cout<<tr.qry(1,1,n,l,r)<<'\n';
    }
}
signed main(){
    int t=1;
    // t=read();
    while(t--)solve();
    return 0;
}
inline int gcd(int a,int b){
    int flc=min(__builtin_ctz(a),__builtin_ctz(b)),tmp;
    b>>=__builtin_ctz(b);
    while(a){
        a>>=__builtin_ctz(a);
        tmp=b-a;
        if(a<b)b=a;
        a=abs(tmp);
    }
    return (b<<flc);
}
inline char get_char(bool op=1){
    if(op)return getchar();
    static char buf[1000000],*p1=buf,*p2=buf;
    return p1==p2&&(p2=(p1=buf)+fread(buf,1,1000000,stdin),p1==p2)?EOF:*p1++;
}
inline int read(){
    int sum=0,fish=1;
    char c=get_char();
    while((c<'0'||c>'9')&&c!='-')c=get_char();
    if(c=='-')fish=-1,c=get_char();
    while(c>='0'&&c<='9')sum=sum*10+(c-'0'),c=get_char();
    return sum*fish;
}
inline void print(int x){
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else print(x/10),putchar(x%10+'0');
}
inline int qpow(int a,int b){
	int ans=1;
	while(b){
		if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
	}
	return ans;
}
//「菈琪旭她……」

// 当玛格提到这个名字时，葛力克、妮戈兰及穆罕什么的都沉下了脸。
//「错不了的。莫乌尔涅已经以侵吞菈琪旭小妹的形式发动了。」

// 穆罕什么的喃喃自语似的说道。
//「那孩子……已经回不来了吗？」
```

---

### 题解 4：题解：AT_abc455_f [ABC455F] Merge Slimes 2

- 作者：LovelyCtj（UID 686399）
- 发布时间：2026-04-28 11:38
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/p0c4chkh

[AT_abc455_f Merge Slimes 2 - 洛谷](https://www.luogu.com.cn/problem/AT_abc455_f)

[F - Merge Slimes 2](https://atcoder.jp/contests/abc455/tasks/abc455_f)

## 题目翻译

有一个长度为 $N$ 的非负整数序列 $A$，初始时**所有元素都是 $0$**。请按顺序处理 $Q$ 个查询。

第 $q$ 个查询会给出满足 $1\le l_q\le r_q\le N$ 的整数 $l_q,r_q$ 和正整数 $a_q$，请**依次执行以下两步**：

1. 给序列 A 中从第 $l_q$ 项到第 $r_q$ 项的所有元素**加上** $a_q$；
2. 令 $M=r_q−l_q+1，B=(B_1,B_2,\dots ,B_M)=(A_{l_q},A_{l_q+1},\dots ,A{r_q})$，求解下面的问题，并输出答案（对 $998244353$ 取模）：

> 有 $M$ 个史莱姆，编号 $1,2,\cdots,M$，第 $m$ 个史莱姆的重量为 $B_m$。
>
> 重复执行 **选择 $2$ 个史莱姆合成** 的操作，共执行 $M−1$ 次。
>
> 合成重量为 $x,y$ 的史莱姆，会得到重量 $x+y$ 的新史莱姆，原两个史莱姆消失，**代价为 $x\cdot y$**。
>
> 求 $M−1$ 次操作的**总代价的最小可能值**。

注意：每次查询对序列 $A$ 的修改会**永久保留**，后续查询会继承修改后的结果。

## 题解

本题分为两部分：合并代价的数学推导，以及带懒标记的区间修改。

### 合并代价分析

先考虑合并代价，我们观察三个数的合并方式：$a,b,c$。

1. 先合并 $a,b$：答案为：$(a+b)c+ab=ab+ac+bc$；
2. 先合并 $b,c$：答案为：$(b+c)a+bc=ab+ac+bc$。

可以发现，无论以什么方式合并，答案都是：$ab+ac+bc$。让我们推广到任意 $M$ 个数字：
$$
(\sum_{i=1}^{M}B_i)^2=\sum_{i=1}^{M}{B_i^2}+2\cdot \sum_{i=1}^{M}{\sum_{j=i+1}^{M}{B_i\cdot B_j}}
$$
因此，这个答案为：
$$
\sum_{i=1}^{M}{\sum_{j=i+1}^{M}{B_i\cdot B_j}}=\frac{(\sum_{i=1}^{M}B_i)^2-\sum_{i=1}^{M}{B_i^2}}{2}
$$

### 线段树维护

那么，对于区间操作部分，我们只需要维护两颗区间修改的线段树，区间和与区间平方和。

区间和就是传统线段树。对于区间平方和修改操作，我们观察以下公式：
$$
(a+b)^2=a^2+b^2+2ab
$$
懒标记下传：

```cpp
square[rt<<1] += (r-l+1)*pow(add[rt],2)+2*add[rt]*sum[rt<<1];
```

区间修改：

```cpp
square[rt] += (r-l+1)*pow(z,2)+2*sum[rt]*z;
```

### 注意

记得开 `long long`，在每个步骤都要取模。

## Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int N = 100010;
const int M = 400010;
const int Mod = 998244353;

int n,m,x,y,z,a[N],op;
int add[M],sq[M],f[M];

int pow(int x){
	return x*x%Mod;
}

void pushdown(int rt,int l,int r,int mid){
	if(add[rt] == 0) return;
	int len1 = mid-l+1 % Mod;
	int len2 = r-mid % Mod;
	(sq[rt<<1] += len1 % Mod*pow(add[rt]) % Mod+2*add[rt] % Mod*f[rt<<1] % Mod) %= Mod;
	(sq[rt<<1|1] += len2 % Mod*pow(add[rt]) % Mod+2*add[rt] % Mod*f[rt<<1|1] % Mod) %= Mod;
	(f[rt<<1] += len1*add[rt]) %= Mod;
	(f[rt<<1|1] += len2*add[rt]) %= Mod;
	
	(add[rt<<1] += add[rt]) %= Mod;
	(add[rt<<1|1] += add[rt]) %= Mod;
	add[rt] = 0;
}
int get(int x,int y,int rt=1,int l=1,int r=n){
	if(x<=l and r<=y){
		return f[rt];
	}
	int mid = l+r>>1,ans=0;
	pushdown(rt,l,r,mid);
	if(x<=mid) ans += get(x,y,rt<<1,l,mid);
	if(y>mid)  (ans += get(x,y,rt<<1|1,mid+1,r)) %= Mod;
	return ans;
}
int get_sq(int x,int y,int rt=1,int l=1,int r=n){
	if(x<=l and r<=y){
		return sq[rt];
	}
	int mid = l+r>>1,ans=0;
	pushdown(rt,l,r,mid);
	if(x<=mid) ans += get_sq(x,y,rt<<1,l,mid);
	if(y>mid)  (ans += get_sq(x,y,rt<<1|1,mid+1,r)) %= Mod;
	return ans;
}
void update(int x,int y,int z,int rt=1,int l=1,int r=n){
	if(x<=l and r<=y){
		(sq[rt] += (r-l+1)*pow(z)+2*z*f[rt]) %= Mod;
		(f[rt] += (r-l+1)*z) %= Mod;
		(add[rt] += z) %= Mod;
		return ;
	}
	int mid = l+r>>1;
	pushdown(rt,l,r,mid);
	if(x<=mid) update(x,y,z,rt<<1,l,mid);
	if(y>mid)  update(x,y,z,rt<<1|1,mid+1,r);
	(f[rt] = f[rt<<1]+f[rt<<1|1]) %= Mod;
	(sq[rt] = sq[rt<<1]+sq[rt<<1|1]) %= Mod;
}
signed main(){
	ios::sync_with_stdio(false);cin.tie(0);
	cin >> n >>m;
	for(int i=1;i<=m;i++){
		cin >>x >> y >>z;
		update(x,y,z);
		int tmp1 = pow(get(x,y)) % Mod;
		int tmp2 = get_sq(x,y) % Mod;
		cout << (((tmp1-tmp2+Mod)% Mod)*499122177) % Mod << endl;
	}
	return 0;
}
```

---

### 题解 5：AT_abc455_f [ABC455F] Merge Slimes 2 题解

- 作者：Segment_Fenwick_Tree（UID 1827642）
- 发布时间：2026-04-27 09:24
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tviwzgch

赛时 6 题，弥补了 [ABC452F](https://www.luogu.com.cn/article/04a7e4n3) 没能切出 F 的遗憾。

可惜 F 被过穿了。主要是这个题真的很板。

# 题目大意

给你一个长度为 $n$ 的序列 $A$，然后要进行 $q$ 次查询。

对于第 $q$ 次查询，会给你三个数 $l,r,k$，接下来你要将区间 $[l,r]$ 里的所有数都加上一个 $k$，然后解决以下问题：

:::info[问题]
有 $r-l+1$ 个史莱姆，第 $i$ 个的重量为 $A_{l+i-1}$。\
进行 $r-l$ 次操作，每次在所有史莱姆中选择 $2$ 个，设重量为 $x$ 和 $y$，则花费 $x \times y$ 元将这两个史莱姆合并成重量为 $x+y$ 的史莱姆。\
求最后的最小成本，取模 $998244353$。
:::

# 解题思路

诈骗题。

考虑操作 $2$ 的本质到底是什么。

如果你记忆力惊人，可以去看 [P8709 超级胶水](https://www.luogu.com.cn/problem/P8709)。和这题的查询一模一样。

将查询每次花费的钱数暴力展开，可以发现如果要对一个长度为 $m$ 的序列 $b$ 进行合并，那么一定会花费：

$$
\sum_{i=2}^{n} \sum_{j=1}^{i-1} (b_i \times b_j)
$$

考虑将这个式子 $\times 2$，可以得到：

$$
\sum_{i=1}^{n} \sum_{j=1}^{n} (b_i \times b_j) - \sum_{i=1}^{n} (b_i \times b_i)
$$

接着撕开第一个式子：

$$
(\sum_{i=1}^{n} b_i)^2 - \sum_{i=1}^{n} (b_i \times b_i)
$$

原本不是乘了一个 $2$ 吗？草回去。

$$
\frac{1}{2} \times ((\sum_{i=1}^{n} b_i)^2 - \sum_{i=1}^{n} (b_i \times b_i))
$$

也就是说，我们只需要维护区间和，区间平方和，暴力用线段树就行了，这道题就做完了。

这里再讲一下怎么维护区间平方和。

设原本的区间和为 $s_1$，区间平方和为 $s_2$，现在执行 $+k$ 操作：

对于该区间内的每个数 $A_i$，在 $+k$ 之后平方和变成了 $(A_i + k) ^ 2$，把括号撕开就是 $A _ {i} ^ {2} + 2 \times k \times A_i + k ^ 2$，如果这些区间这些数变成一个长度为 $m$ 的区间 $b_i$，就可以表示成这样：

$$
\sum_{i=1}^{m} (b_i + k) ^ 2
$$

暴力撕开：

$$
\sum_{i=1}^{m} b _ {i} ^ {2} + 2 \times \sum_{i=1}^{m} b_i \times k + m \times k ^ 2
$$

发现其实就是：

$$
s_2 + 2 \times s_1 \times k + m \times k^2
$$

强行维护即可，不过在输出答案时要套个逆元。

# 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define pii pair<ll,ll>
#define ptt tuple<ll,ll,ll>
#define dgd priority_queue<int>
#define xgd priority_queue<int,vector<int>,greater<int> >
#define rep(i,a,b) for(int i=(a);i<=(b);i++)
#define per(i,a,b) for(int i=(a);i>=(b);i--)
#define nl cout << "\n"
const int INF=1e9;
const ll Inf=4e18;
const int abc=26;
const double pi=3.1415926;
int read(){
    int x=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-') f=-1;c=getchar();}
    while(c>='0'&&c<='9'){x=x*10+c-48;c=getchar();}
    return x*f;
}
const int maxn=1e5+10;
ll n,q,mod=998244353;
ll l,r,x;
pii res;
struct seg{
	ll sum1,sum2,lzy;
	ll Left,Right;
}tree[maxn*4];
void pushup(int u){
	tree[u].sum1=(tree[u<<1].sum1+tree[u<<1|1].sum1)%mod;
	tree[u].sum2=(tree[u<<1].sum2+tree[u<<1|1].sum2)%mod;
	return;
}
void build(int u,int L,int R){
	tree[u].Left=L,tree[u].Right=R;
	if(L==R) return;
	int mid=(L+R)>>1;
	build(u<<1,L,mid);
	build(u<<1|1,mid+1,R);
	return;
}
bool inr(int L,int R,int l,int r){return L>=l&&R<=r;}
bool otr(int L,int R,int l,int r){return R<l || L>r;}
void maketag(int u,ll k){
	int len=tree[u].Right-tree[u].Left+1;
	tree[u].sum2=(tree[u].sum2+2*k%mod*tree[u].sum1%mod+len*(k*k%mod))%mod;
	tree[u].sum1=(tree[u].sum1+len*k)%mod;
	tree[u].lzy=(tree[u].lzy+k)%mod;
	return;
}
void pushdown(int u){
	if(tree[u].lzy){
		maketag(u<<1,tree[u].lzy);
		maketag(u<<1|1,tree[u].lzy);
	}
	tree[u].lzy=0;
	return;
}
void update(int u,int l,int r,ll k){
	if(inr(tree[u].Left,tree[u].Right,l,r)){
		maketag(u,k);
		return;
	}
	if(!otr(tree[u].Left,tree[u].Right,l,r)){
		pushdown(u);
		update(u<<1,l,r,k);
		update(u<<1|1,l,r,k);
		pushup(u);
	}
	return;
}
pii query(int u,int l,int r){
	if(inr(tree[u].Left,tree[u].Right,l,r)){
		return {tree[u].sum1,tree[u].sum2};
	}
	if(!otr(tree[u].Left,tree[u].Right,l,r)){
		pushdown(u);
		pii L=query(u<<1,l,r),R=query(u<<1|1,l,r);
		return {(L.first+R.first)%mod,(L.second+R.second)%mod};
	}
	return {0,0};
}
void solve(){
	cin >> n >> q;
	build(1,1,n);
	while(q--){
		cin >> l >> r >> x;
		update(1,l,r,x%mod);
		res=query(1,l,r);
		cout << (res.first*res.first%mod-res.second+mod)%mod*((mod+1)/2)%mod << "\n";
	}
	cout << "\n"; 
    return;
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    int t=1;
    while(t--) solve();
    return 0;
}
```

---

### 题解 6：【线段树、贡献法、推式子】ABC455F

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-04-26 10:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jpnjtcyb

# 【线段树、贡献法、推式子】ABC455F

## 简要题意

给定一个长度为 $N$ 的序列 $A$（初始全为 $0$）。进行 $Q$ 次操作，每次操作包含两个步骤：
- 先将区间 $[l_q, r_q]$ 内的每个元素 $A_i$ 加上 $a_q$。

- 对区间 $[l_q, r_q]$ 内的元素进行 $M-1$ 次合并。每次选择两个重量分别为 $x, y$ 的史莱姆合并，产生重量为 $x+y$ 的新史莱姆，并付出 $x \times y$ 的代价。求最小总代价对 $998244353$ 取模的结果。

操作对序列 $A$ 的修改是永久性的。

$N, Q \le 10^5$。

## 思路分析

首先我们可能会想研究合并顺序怎样才是最小的，通过手玩样例，比如从大到小合并或者从小到大合并，以及随机合并，可以发现一个重要的性质：**史莱姆合并的总代价与合并顺序无关**。

可以这样思考：假设有重量为 $b_1, b_2, \dots, b_M$ 的史莱姆，无论以何种顺序合并，最终的总代价均为**所有两两元素乘积之和**，这是因为在合并过程中，每一对元素 $(b_i, b_j)$ 恰好会在它们所属的两个集合合并时产生一次且仅一次乘积贡献，其中 $i < j$。

因此，对于一群 $b_1, b_2, ... b_M$ 的史莱姆，询问的答案就是：
$$
\sum_{1 \le i < j \le M}b_ib_j
$$

:::info
如果你赛时盲猜结论正确，并没有深究为什么合并总代价和顺序无关，那么只需要随便选一种顺序，比如从左往右或从右往左合并，通过复杂的推式子最后也能推出来上面的式子。
:::

上面这个式子怎么求呢？我们考虑一个矩阵，其中 $(i, j)$ 位置的值是 $b_ib_j$，则上面的式子就是矩阵减去对角线再除以 $2$，即：
$$
\sum_{1 \le i < j \le M}b_ib_j = \frac{(b_1 + ... + b_M)(b_1 + ... + b_M) - (b_1^2 + ... + b_M^2)}{2}
$$

这意味着，我们只需要知道区间 $[l, r]$ 元素的**区间和**以及**区间平方和**，即可求出答案，这个就是线段树的板子了，总复杂度 $O(Q \log N)$。

## 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long LL;
typedef pair<LL, LL> PLL;

const int N = 1e5 + 10; 
const int mod = 998244353;

struct SegmentTree {
    #define ls (k << 1)
    #define rs (k << 1 | 1)

    LL s[4 * N], s2[4 * N], add_tag[4 * N];

    void pushup(int k) {
        s[k] = (s[ls] + s[rs]) % mod;
        s2[k] = (s2[ls] + s2[rs]) % mod;
    }

    void apply(int l, int r, int k, LL d) {
        s2[k] = (s2[k] + 2 * d % mod * s[k] % mod) % mod;
        s2[k] = (s2[k] + (r - l + 1) * d % mod * d % mod) % mod;
        s[k] = (s[k] + d * (r - l + 1) % mod) % mod;
        add_tag[k] = (add_tag[k] + d) % mod;
    }

    void pushdown(int l, int r, int k) {
        if (add_tag[k]) {
            int mid = (l + r) >> 1;
            apply(l, mid, ls, add_tag[k]);
            apply(mid + 1, r, rs, add_tag[k]);
            add_tag[k] = 0;
        }
    }

    void update(int l, int r, int ql, int qr, LL d, int k) {
        if (ql <= l && r <= qr) {
            apply(l, r, k, d);
            return;
        }
        pushdown(l, r, k);
        int mid = (l + r) >> 1;
        if (ql <= mid) update(l, mid, ql, qr, d, ls);
        if (qr > mid) update(mid + 1, r, ql, qr, d, rs);
        pushup(k);
    }

    PLL query(int l, int r, int ql, int qr, int k) {
        if (ql <= l && r <= qr) return {s[k], s2[k]};
        pushdown(l, r, k);
        int mid = (l + r) >> 1;
        PLL res = {0, 0};
        if (ql <= mid) {
            PLL c = query(l, mid, ql, qr, ls);
            res.first = (res.first + c.first) % mod;
            res.second = (res.second + c.second) % mod;
        }
        if (qr > mid) {
            PLL c = query(mid + 1, r, ql, qr, rs);
            res.first = (res.first + c.first) % mod;
            res.second = (res.second + c.second) % mod;
        }
        return res;
    }
};

SegmentTree tr;
int n, q;

LL qpow(LL a, LL b) {
    LL res = 1;
    a %= mod;
    while (b) {
        if (b & 1) res = res * a % mod;
        a = a * a % mod;
        b >>= 1;
    }
    return res;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0);

    cin >> n >> q;
    LL inv2 = qpow(2, mod - 2);

    while (q--) {
        int l, r;
        LL d;
        cin >> l >> r >> d;
        tr.update(1, n, l, r, d, 1);
        
        PLL res = tr.query(1, n, l, r, 1);
        LL sum = res.first;
        LL sum2 = res.second;
        
        LL ans = (sum * sum % mod - sum2 + mod) % mod * inv2 % mod;
        cout << (ans + mod) % mod << "\n";
    }

    return 0;
}
```

---

### 题解 7：[ABC455F] 出题人：我自认为我待你不薄

- 作者：shiziyu111（UID 615607）
- 发布时间：2026-04-26 15:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1v55zjt8

诈骗题。

我们发现无论怎么合并，每一个 $a_i$ 都必然要与其它的数相乘，所以最后答案是：
$$\sum_{i=1}^{n} a_i\sum_{j < i} a_j$$

我们来看一下他表示的范围：
```
0 1 1 1 1 1 1
0 0 1 1 1 1 1
0 0 0 1 1 1 1
0 0 0 0 1 1 1
0 0 0 0 0 1 1
0 0 0 0 0 0 1
0 0 0 0 0 0 0
```

我们将它反转一下（也就是乘 $2$）：

```
0 1 1 1 1 1 1
1 0 1 1 1 1 1
1 1 0 1 1 1 1
1 1 1 0 1 1 1
1 1 1 1 0 1 1
1 1 1 1 1 0 1
1 1 1 1 1 1 0
```

我发现它和整个正方形就差了对角线上的几个数，形式化的说，答案可以转化为：

$$\frac{\sum_{i=1}^{n}a_i\sum_{j=1}^{n}a_j-\sum_{i=1}^{n}a_i^2}{2}$$

$$=\frac{(\sum_{i=1}^{n}a_i)^2-\sum_{i=1}^{n}a_i^2}{2}$$

此事在具体数学 2.4 节中亦有记载。

因此我们只需要维护区间和和区间平方和即可，维护的方法见 [P1471](https://www.luogu.com.cn/problem/P1471)。
# Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e5+5,mod=998244353;
struct tree{
	int l;
	int r;
	int sum;
	int sum2;
	int lazy;
}tr[N*4];
int inv=998244354/2;
void build(int u,int l,int r)
{
	tr[u].l=l;
	tr[u].r=r;
	if(l==r)
	{
		return;
	}
	int mid=(l+r)>>1;
	build(u<<1,l,mid);
	build(u<<1|1,mid+1,r);
}
void m(int u)
{
	tr[u].sum%=mod;
	tr[u].sum2%=mod; 
	tr[u].lazy%=mod;
}
void push_up(int u)
{
	tr[u].sum=tr[u<<1].sum+tr[u<<1|1].sum;
	tr[u].sum2=tr[u<<1].sum2+tr[u<<1|1].sum2;
	m(u);
}
void push_down(int u)
{
	if(!tr[u].lazy)
	{
		return;
	}
	tr[u<<1].sum2+=2*tr[u].lazy%mod*tr[u<<1].sum%mod+tr[u].lazy%mod*tr[u].lazy%mod*(tr[u<<1].r-tr[u<<1].l+1)%mod;
	tr[u<<1|1].sum2+=2*tr[u].lazy%mod*tr[u<<1|1].sum%mod+tr[u].lazy%mod*tr[u].lazy%mod*(tr[u<<1|1].r-tr[u<<1|1].l+1);
	tr[u<<1].sum+=tr[u].lazy%mod*(tr[u<<1].r-tr[u<<1].l+1);
	tr[u<<1|1].sum+=tr[u].lazy%mod*(tr[u<<1|1].r-tr[u<<1|1].l+1);
	tr[u<<1].lazy+=tr[u].lazy;
	tr[u<<1|1].lazy+=tr[u].lazy;
	m(u<<1);
	m(u<<1|1);
	tr[u].lazy=0;
}
void modify(int u,int l,int r,int k)
{   
	//cout<<u<<" "<<l<<" "<<r<<" "<<tr[u].l<<" "<<tr[u].r<<"\n"; 
	if(tr[u].l>=l&&tr[u].r<=r)
	{
		tr[u].lazy+=k;
		tr[u].sum2+=2*k%mod*tr[u].sum%mod+k*k%mod*(tr[u].r-tr[u].l+1)%mod;
		tr[u].sum+=k*(tr[u].r-tr[u].l+1);
		m(u);
		return;
	}
	push_down(u);
	int mid=(tr[u].l+tr[u].r)>>1;
	if(l<=mid)
	{
		modify(u<<1,l,r,k);
	}
	if(r>mid)
	{
		modify(u<<1|1,l,r,k); 
	}
	push_up(u);
}
int query(int u,int l,int r)
{
	
	if(tr[u].l>=l&&tr[u].r<=r)
	{
		return tr[u].sum;
	}
	push_down(u);
	int mid=(tr[u].l+tr[u].r)>>1;
	int ans1=0,ans2=0;
	if(l<=mid)
	{
		ans1=query(u<<1,l,r);
	}
	if(r>mid)
	{
		ans2=query(u<<1|1,l,r); 
	}
	return (ans1+ans2)%mod;
}
int query2(int u,int l,int r)
{
	if(tr[u].l>=l&&tr[u].r<=r)
	{
		return tr[u].sum2;
	}
	push_down(u);
	int mid=(tr[u].l+tr[u].r)>>1;
	int ans1=0,ans2=0;
	if(l<=mid)
	{
		ans1=query2(u<<1,l,r);
	}
	if(r>mid)
	{
		ans2=query2(u<<1|1,l,r); 
	}
	return (ans1+ans2)%mod;
}
signed main()
{
	int n,q;
	scanf("%lld%lld",&n,&q);
	build(1,1,n);
	for(int i=1;i<=q;i++)
	{
		int l,r,a;
		scanf("%lld%lld%lld",&l,&r,&a);
		modify(1,l,r,a);
		int k=query(1,l,r);
		k*=k;
		k%=mod; 
		int k2=query2(1,l,r);
		k=(k-k2)*inv%mod;
		printf("%lld\n",(k+mod)%mod); 
	}
	return 0;
}

```

---

### 题解 8：题解：AT_abc455_f [ABC455F] Merge Slimes 2

- 作者：whirlwindd（UID 1389427）
- 发布时间：2026-04-28 07:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/346gnakj

[luogu 传送门：题目](https://www.luogu.com.cn/problem/AT_abc455_f)

[Atcoder 传送门：题目](https://atcoder.jp/contests/abc455/tasks/abc455_f)

第一次赛时做出 F！

（本文用 DeepSeek 润色）

题意简述：

维护一个长度为 $N$ 的数组 $A$，初始全为 $0$。

有 $Q$ 次操作：

区间加：将 $[l,r]$ 内的每个数加上 $a$。

查询：取出 $[l,r]$ 内的所有数作为史莱姆的重量，求合并所有史莱姆的最小总代价。

其中，合并两个重量为 $x$ 和 $y$ 的史莱姆花费 $x \times y$，合并 $M$ 个数需要 $M - 1$ 次操作。

读题即知**线段树**。

关键结论：

对于一组数 $B_1, B_2, \dots, B_M$，最小合并代价为：

$$ans = \frac{\left(\sum_{i = 1}^{M} B_{i} \right)^2 - \sum_{i = 1}^{M} B_{i}^{2}}{2}$$

证明思路：

任意合并顺序的总代价等于 $\sum_{1 \le i < j \le M} B_{i} B_{j}$。

这是因为每对史莱姆 $(i,j)$ 恰好会在某次合并中相遇一次，贡献 $B_{i} \times B_{j}$。

由恒等式 $(\sum B_{i})^{2} = \sum B_{i}^{2} + 2\sum_{i < j} B_{i}B_{j}$ 得证。

现在可以将问题转化，每个查询只需要知道：

- 区间和：$sum = \sum B_{i}$。

- 区间平方和：$sum_2 = \sum B_{i}^{2}$。

答案即为 $(sum^{2} - sum_{2}) /2 \bmod 998244353$。

但因为 C++ 中的 `/` 是整数除法（向下取整），而不是模意义下的除法，它无法处理模运算中的分数和取模后的值。所以不能直接除，要乘上 $2$ 的逆元，即乘 `(mod + 1) / 2` 或 `499122177`。

实现：

使用线段树 + 懒标记，每个节点维护：

$sum$：区间和。

$sum_{2}$：区间平方和。

$tag$：懒标记。

区间加更新公式：

区间 $[l,r]$ 内每个数加上 $v$：

区间和：$S^{'} = S + \text{len} \times v$。

区间平方和：$S_2^{'} = \sum (x + v)^{2} = \sum (x^{2} + 2vx + v^{2}) = S_2 + 2vS + len \times v^{2}$。

时间复杂度：

建树：$O(N)$。

每次操作：$O(\log N)$。

总复杂度：$O(N + Q\log N)$。

::::success[AC Code]
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod = 998244353;
const int inv2 = (mod + 1) / 2;
const int N = 1e5 + 5;
int n,q,a[N];
struct node{
	int sum,sum2,tag;
}tr[N << 2];
void build(int i,int l,int r){
	tr[i].sum = 0,tr[i].sum2 = 0,tr[i].tag = 0;
	if(l == r){
		return;
	}
	int mid = (l + r) >> 1;
	build(i << 1,l,mid);
	build(i << 1 | 1,mid + 1,r);
}
void pushdown(int i,int l,int r){
	if(tr[i].tag != 0){
		int mid = (l + r) >> 1;
		int l1 = mid - l + 1;
		int r1 = r - mid;
		int v = tr[i].tag;
		int suml = tr[i << 1].sum;
		tr[i << 1].sum = (tr[i << 1].sum + l1 * v) % mod;
		tr[i << 1].sum2 = (tr[i << 1].sum2 + 2 * v % mod * suml % mod + l1 * v % mod * v % mod) % mod;
		tr[i << 1].tag = (tr[i << 1].tag + v) % mod;
		int sumr = tr[i << 1 | 1].sum;
		tr[i << 1 | 1].sum = (tr[i << 1 | 1].sum + r1 * v) % mod;
		tr[i << 1 | 1].sum2 = (tr[i << 1 | 1].sum2 + 2 * v % mod * sumr % mod + r1 * v % mod * v % mod) % mod;
		tr[i << 1 | 1].tag = (tr[i << 1 | 1].tag + v) % mod;
	}
	tr[i].tag = 0;
}
void modify(int i,int l,int r,int ql,int qr,int v){
	if(ql <= l && r <= qr){
		int len = r - l + 1;
		int sum0 = tr[i].sum;
		tr[i].sum = (tr[i].sum + len * v) % mod;
		tr[i].sum2 = (tr[i].sum2 + 2 * v % mod * sum0 % mod + len * v % mod * v % mod) % mod;
		tr[i].tag = (tr[i].tag + v) % mod;
		return;
	}
	pushdown(i,l,r);
	int mid = (l + r) >> 1;
	if(ql <= mid){
		modify(i << 1,l,mid,ql,qr,v);
	}
	if(qr > mid){
		modify(i << 1 | 1,mid + 1,r,ql,qr,v);
	}
	tr[i].sum = (tr[i << 1].sum + tr[i << 1 | 1].sum) % mod;
	tr[i].sum2 = (tr[i << 1].sum2 + tr[i << 1 | 1].sum2) % mod;
}
void query(int i,int l,int r,int ql,int qr,int &sum,int &sum2){
	if(ql <= l && r <= qr){
		sum = (sum + tr[i].sum) % mod;
		sum2 = (sum2 + tr[i].sum2) % mod;
		return;
	}
	pushdown(i,l,r);
	int mid = (l + r) >> 1;
	if(ql <= mid){
		query(i << 1,l,mid,ql,qr,sum,sum2);
	}
	if(qr > mid){
		query(i << 1 | 1,mid + 1,r,ql,qr,sum,sum2);
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin >> n >> q;
	build(1,1,n);
	while(q--){
		int l,r,a;
		cin >> l >> r >> a;
		a %= mod;
		modify(1,1,n,l,r,a);
		int sum = 0,sum2 = 0;
		query(1,1,n,l,r,sum,sum2);
		cout << (sum * sum % mod - sum2 + mod) % mod * inv2 % mod << '\n';
	}
	return 0;
}
```
::::

[AC 记录](https://atcoder.jp/contests/abc455/submissions/75256981)

---

### 题解 9：题解：AT_abc455_f [ABC455F] Merge Slimes 2

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-04-28 06:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/64n3ipsx

每次合并两个数字 $x$ 和 $y$ 时，生成的新数字是 $x + y$ ，而操作代价则是 $x \times y$。$x$ 是几个 $B$ 相加而来的，通过乘法分配律可知，这几个 $B$ 合并前的代价是 $B \times y$ ，而合并后依然是，所以合并操作不影响代价。

则得到代价为 $\sum_{1 \leq i < j \leq M} B_i \times B_j$。

记 $S = \sum_{i=1}^M B_i$，则：
$$
S^2=\sum_{i=1}^N B_i^2 + 2\times \sum_{1\leq i < j \leq M}B_i\times B_j
$$
记 $T=\sum_{i=1}^N B_i^2$，则 $\sum_{1 \leq i < j \leq M} B_i \times B_j = \frac{S-T}{2}$。

$S$ 和 $T$ 显然可以用线段树维护。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;
const int mod = 998244353;
const int N = 1e5 + 5;

int n, q;
ll psum[N << 2], sum[N << 2], add[N << 2];

ll qpow(ll a, ll b)
{
	ll res = 1;
	while (b)
	{
		if (b & 1) res = res * a % mod;
		a = a * a % mod;
		b >>= 1;
	}
	return res;
}
ll inv2 = qpow(2, mod - 2);

void pushup(int p)
{
	psum[p] = (psum[p << 1] + psum[p << 1 | 1]) % mod;
	sum[p] = (sum[p << 1] + sum[p << 1 | 1]) % mod;
}

void pushdwon(int p, int l, int r)
{
	if (add[p] == 0) return ;
	int mid = (l + r) >> 1;
	add[p << 1] = (add[p << 1] + add[p]) % mod;
	add[p << 1 | 1] = (add[p << 1 | 1] + add[p]) % mod;
	psum[p << 1] = (psum[p << 1] + 2 * add[p] * sum[p << 1] % mod) % mod;
	psum[p << 1] = (psum[p << 1] + add[p] * add[p] % mod * (mid - l + 1) % mod) % mod;	
	psum[p << 1 | 1] = (psum[p << 1 | 1] + 2 * add[p] * sum[p << 1 | 1] % mod) % mod;
	psum[p << 1 | 1] = (psum[p << 1 | 1] + add[p] * add[p] % mod * (r - mid) % mod) % mod;	
	sum[p << 1] = (sum[p << 1] + add[p] * (mid - l + 1) % mod) % mod;
	sum[p << 1 | 1] = (sum[p << 1 | 1] + add[p] * (r - mid) % mod) % mod;
	add[p] = 0;
}

void update(int p, int l, int r, int ql, int qr, ll k)
{
	if (ql <= l && r <= qr)
	{
		psum[p] = (psum[p] + 2 * k * sum[p] % mod) % mod;
		psum[p] = (psum[p] + k * k % mod * (r - l + 1) % mod) % mod;
		sum[p] = (sum[p] + k * (r - l + 1)) % mod;
		add[p] = (add[p] + k) % mod;
		return ;
	}
	
	pushdwon(p, l, r);
	int mid = (l + r) >> 1;
	if (ql <= mid) update(p << 1, l, mid, ql, qr, k);
	if (mid < qr) update(p << 1 | 1, mid + 1, r, ql, qr, k);
	pushup(p);
}

ll queryp(int p, int l, int r, int ql, int qr)
{
	if (ql <= l && r <= qr)
	{
		return psum[p];
	}
	
	pushdwon(p, l, r);
	int mid = (l + r) >> 1;
	ll ans = 0;
	if (ql <= mid) ans = (ans + queryp(p << 1, l, mid, ql, qr)) % mod;
	if (mid < qr) ans = (ans + queryp(p << 1 | 1, mid + 1, r, ql, qr)) % mod;
	return ans;
}

ll query(int p, int l, int r, int ql, int qr)
{
	if (ql <= l && r <= qr)
	{
		return sum[p];
	}
	
	pushdwon(p, l, r);
	int mid = (l + r) >> 1;
	ll ans = 0;
	if (ql <= mid) ans = (ans + query(p << 1, l, mid, ql, qr)) % mod;
	if (mid < qr) ans = (ans + query(p << 1 | 1, mid + 1, r, ql, qr)) % mod;
	return ans;
}

int main()
{
	cin >> n >> q;
	
	while (q -- )
	{
		int l, r, a;
		cin >> l >> r >> a;
		
		update(1, 1, n, l, r, a);
		ll S = query(1, 1, n, l, r), T = queryp(1, 1, n, l, r);
		cout << (S * S % mod - T + mod) % mod * inv2 % mod << endl;		
	}
	
	return 0;
}
```

---

### 题解 10：题解：AT_abc455_f [ABC455F] Merge Slimes 2

- 作者：ExoplanetaryMigrate（UID 1424067）
- 发布时间：2026-04-28 14:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gx1jqxoc

我们暴力把合并代价用分配率拆开，发现合并顺序实际上不影响代价，都是 $ \frac{(\sum _{i=l}^r a_i)^2-\sum _{i=l}^r a_i^2}{2}$。所以我们只要用线段树维护区间和和区间平方和就行了。

```cpp
#include<bits/stdc++.h>
#define int long long

using namespace std;
void debug(int u){
	cerr<<u<<"-\n";
}
inline long long read(){
	long long x=0,f=0;char ch=getchar();
	while(ch<'0'||ch>'9'){
		f|=ch=='-';
		ch=getchar();
	}
	while(ch>='0'&&ch<='9'){
		x=(x<<1)+(x<<3)+(ch^48);
		ch=getchar();
	}
	return f?-x:x;
}
constexpr int N=1000007;
const int mod=998244353;
const int inv=499122177;
long long a[N];
struct node{
	int l,r;
	long long sum,sum2,lz;
}tr[N];
#define lc(u) (u<<1)
#define rc(u) (u<<1|1)
void build(int u,int l,int r){
	tr[u].l=l,tr[u].r=r;
	tr[u].lz=0;
	if(l==r){
		tr[u].sum=a[l];
		tr[u].sum2=a[l]*a[l]%mod;
		return ;
	}
	int mid=l+r>>1;
	build(lc(u),l,mid);
	build(rc(u),mid+1,r);
	tr[u].sum=(tr[lc(u)].sum+tr[rc(u)].sum)%mod;
	tr[u].sum2=(tr[lc(u)].sum2+tr[rc(u)].sum2)%mod;
}
void pushdown(int u){
	if(tr[u].lz){
		int lenL=tr[lc(u)].r-tr[lc(u)].l+1,lenR=tr[rc(u)].r-tr[rc(u)].l+1;
		long long add=tr[u].lz%mod;;
		tr[lc(u)].sum2=(tr[lc(u)].sum2+2*add%mod*tr[lc(u)].sum%mod+add*add%mod*lenL)%mod;
		tr[lc(u)].sum+=add*lenL;
		tr[lc(u)].sum%=mod; 
		tr[lc(u)].lz+=add;
		tr[rc(u)].sum2=(tr[rc(u)].sum2+2*add%mod*tr[rc(u)].sum%mod+add*add%mod*lenR)%mod;
		(tr[rc(u)].sum+=add*lenR)%=mod;
		(tr[rc(u)].lz+=add)%=mod;
		tr[u].lz=0;
	}
}
void add(int u,int l,int r,long long k){
	if(tr[u].l>=l&&tr[u].r<=r){
		int len=tr[u].r-tr[u].l+1;
		long long add=k%mod;;
		tr[u].sum2=(tr[u].sum2+2*add%mod*tr[u].sum%mod+add*add%mod*len)%mod;
		tr[u].sum2%=mod;
		(tr[u].sum+=len*k)%=mod;
		(tr[u].lz+=k)%=mod;
		return; 
	}
	pushdown(u);
	int mid=tr[u].l+tr[u].r>>1;
	if(l<=mid)add(lc(u),l,r,k);
	if(mid<r)add(rc(u),l,r,k);
	tr[u].sum=tr[lc(u)].sum+tr[rc(u)].sum;
//	tr[u].sum%=mod;
	tr[u].sum%=mod;
	tr[u].sum2=(tr[lc(u)].sum2+tr[rc(u)].sum2)%mod;
}
pair<int,int> query(int u,int l,int r){
	if(tr[u].l>=l&&tr[u].r<=r){
		return {tr[u].sum%mod, tr[u].sum2%mod};
	}
	pushdown(u);
	int mid=tr[u].l+tr[u].r>>1;
	long long res=0,res2=0;
	if(l<=mid){
		auto tmp=query(lc(u),l,r);
		(res+=tmp.first)%=mod;
		res2=(res2+tmp.second)%mod;
	}
	if(mid<r){
		auto tmp=query(rc(u),l,r);
		res+=tmp.first%mod;
		res%=mod;
		res2=(res2+tmp.second)%mod;
	}
	return {res%mod,res2%mod};
}
signed main(){
//	freopen("T.in","r",stdin);
//	freopen("T.out","w",stdout);
	int n=read(),q=read();
	build(1,1,n);
	while(q--){
		int l=read(),r=read(),a=read();
		add(1,l,r,a);
		auto x=query(1,l,r);
		int sum1=x.first%mod,sum2=x.second%mod;
		int ans=(sum1*sum1%mod-sum2)%mod;
		(ans*=inv)%=mod;ans+=mod;ans%=mod;
		printf("%lld\n",ans);
	}
	return 0;
}
```

---

### 题解 11：题解：AT_abc455_f [ABC455F] Merge Slimes 2

- 作者：ZhangShao111（UID 2082156）
- 发布时间：2026-04-28 13:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/412evv0w

# 题面

## [Merge Slimes 2](https://atcoder.jp/contests/abc455/tasks/abc455_f)

### 题目描述

给定一个长度为 $N$ 的非负整数序列 $A$，初始时所有元素均为 $0$。按顺序处理 $Q$ 次询问。

对于第 $q$ 次询问，给定整数 $l _ q , r _ q$（满足 $1 \le l _ q \le r _ q \le N$）以及一个正整数 $a _ q$，按顺序执行以下操作：

- 对序列中 $A _ {l _ q} , A _ {l _ q + 1} , \dots , A _ {r _ q}$ 的每一项，统一加上 $a _ q$。
- 记区间长度 $M = r _ q - l _ q + 1$，令数组 $B = (B _ 1 , B _ 2 , \dots , B _ M) = (A _ {l _ q} , A _ {l _ q + 1} , \dots , A _ {r _ q})$。接下来求解如下问题：
> 现有 $M$ 只史莱姆，编号 $1 , 2 , \dots , M$，第 $m$ 只史莱姆的重量为 $B _ m$。
> 重复执行选择两只史莱姆合并的操作共 $M - 1$ 次。
> 若合并重量为 $x$ 和 $y$ 的两只史莱姆，会生成一只重量为 $x + y$ 的新史莱姆，原有两只史莱姆消失，本次合并产生代价 $x \times y$。
> 求全部 $M - 1$ 次合并能得到的最小总代价，结果对 $998244353$ 取模。

注意每次询问对序列 $A$ 造成的修改会保留并累积，影响后续所有询问。

### 约束条件

- $1 \le N \le 10 ^ 5$
- $1 \le Q \le 10 ^ 5$
- $1 \le l _ q \le r _ q \le N$
- $1 \le a _ q \le 10 ^ 9$
- 所有输入均为整数。

### 输入

标准输入按以下格式给出：

$N \ Q$

$l _ 1 \ r _ 1 \ a _ 1$

$l _ 2 \ r _ 2 \ a _ 2$

$l _ Q \ r _ Q \ a _ Q$

### 输出

在 $Q$ 行中输出答案。第 $Q$ 行中应包含第 $q$ 次询问的答案。

## 思路

区间修改我们容易想到线段树。于是我们观察合并过程：

![](https://cdn.luogu.com.cn/upload/image_hosting/k34vadiu.png?x-oss-process=image/resize,m_lfit,h_1700,w_2250)

其中 $1$ 到 $6$ 为初始史莱姆，剩余为合成史莱姆。合成树一定是一棵不含单个子节点的节点的二叉树。易知有 $M$ 个叶子节点，编号为 $1$ 到 $M$；$M - 1$ 个非叶子节点，编号为 $M + 1$ 到 $2M - 1$。令 $\text{size} _ i$ 表示叶子节点 $i$ 的点权（初始史莱姆的大小），$\text{val} _ i$ 表示非叶子点 $i$ 的点权（合成史莱姆大小），$\text{leftson} _ i , \text{rightson} _ i$ 分别表示 $i$ 的左、右子节点，$\text{descendant}(i)$ 表示 $i$ 为根的子树内叶子结点构成的集合。那么答案就是

$$\begin{aligned}
\sum _ {i = M +1} ^ {2M - 1} \text{val} _ {\text{leftson} _ i} \times \text{val} _ {\text{rightson} _ i} & = \sum _ {i = M + 1} ^ {2M - 1} (\sum _ {j \in \text{descendant}(\text{leftson} _ i)} \text{size} _ j)(\sum _ {k \in \text{descendant}(\text{rightson} _ i)} \text{size} _ k) \\
& = \sum _ {i = M + 1} ^ {2M + 1} \sum _ {j \in \text{descendant}(\text{leftson} _ i)} \sum _ {k \in \text{descendant}(\text{rightson} _ i)} \text{size} _ j \times \text{size} _ k \\
& = \sum _ {1 \le j < k \le M} \sum _ {M + 1 \le i \le 2M - 1 , \{j , k\} \subseteq \text{descendant}(i) , \{j , k\} \nsubseteq \text{descendant}(\text{leftson} _ i) , \{j , k\} \nsubseteq \text{descendant}(\text{rightson} _ i)} \text{size} _ j \times \text{size} _ k \\
& = \textcolor{red}{\sum _ {1 \le j < k \le M} \text{size} _ j \times \text{size} _ k} \\
&= \frac{1}{2}(\sum _ {j = 1} ^ M \sum _ {k = 1} ^ M \text{size} _ j \times \text{size} _ k - \sum _ {w = 1} ^ M (\text{size} _ w) ^ 2) \\
& = \textcolor{green}{\frac{1}{2}((\sum _ {w = 1} ^ M \text{size} _ w) ^ 2 - \sum _ {w = 1} ^ M (\text{size} _ w) ^ 2)}
\end{aligned}$$

其余步骤为简单推导，我仅证明红色部分，即 $M + 1 \le i \le 2M - 1$ 中只有一个 $i$ 满足 $\{j , k\} \subseteq \text{descendant}(i) , \{j , k\} \nsubseteq \text{descendant}(\text{leftson} _ i) , \{j , k\} \nsubseteq \text{descendant}(\text{rightson} _ i)$。

注意 $j \neq k$，而二者都在 $i$ 节点子树下，但不在 $i$ 的同一个子节点的子树下，显然 $i$ 点是 $j$ 与 $k$ 的最近公共祖先 $\text{lca}(j , k)$，故易知 $i$ 只有一个。

现在，回到绿色的结论，对一段区间 $(l , r)$，无论以何种方式合并为一点，答案都相等。更通俗地说，对任意两个初始史莱姆，它们在合并过程树上的合并仅有一次，而代价为其大小的乘积，故总代价为任意两个不同初始史莱姆的大小乘积之和，也就是和的平方与平方的和的差的一半，仅与 $(l , r)$ 的区间和、区间平方和有关。

而和、平方和正好可以通过线段树来维护。修改平方和时，根据完全平方公式 $(a + b) ^ 2 = a ^ 2 + 2ab + b ^ 2$，可将平方和加上增量与和的积的两倍加区间长度与增量平方的积，实现维护。最后答案中模意义除法等价于乘上逆元后取模。

本题取模复杂，另外注意 $1 \le a _ q \le 10 ^ 9$，故在输入时最好先对 $a _ q$ 取模。

## 代码

```cpp lin-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=5e5+5,mod=998244353;
int n,q;
int res1[maxn],res2[maxn],lztg[maxn];
int quick_pow(int x,int y){
    int res=1;
    while(y){
        if(y&1) res=res*x%mod;
        x=x*x%mod;
        y/=2;
    }
    return res;
}
void pushdown(int p,int s,int t){
    if(s==t){
        lztg[p]=0;
        return;
    }
    int mid=(s+t)/2;
    int val=lztg[p];
    lztg[p]=0,lztg[p*2]=(lztg[p*2]+val)%mod,lztg[p*2+1]=(lztg[p*2+1]+val)%mod;
    res2[p*2]=(res2[p*2]+2*val*res1[p*2]%mod+val*val%mod*(mid-s+1)%mod)%mod;
    res2[p*2+1]=(res2[p*2+1]+2*val*res1[p*2+1]%mod+val*val%mod*(t-mid)%mod)%mod;
    res1[p*2]=(res1[p*2]+val*(mid-s+1)%mod)%mod;
    res1[p*2+1]=(res1[p*2+1]+val*(t-mid)%mod)%mod;
}
void update(int p,int s,int t,int l,int r,int x){
    if(l<=s && t<=r){
        res2[p]=(res2[p]+2*x*res1[p]%mod+x*x%mod*(t-s+1)%mod)%mod;
        res1[p]=(res1[p]+x*(t-s+1)%mod)%mod;
        lztg[p]=(lztg[p]+x)%mod;
        return;
    }
    if(lztg[p]) pushdown(p,s,t);
    int mid=(s+t)/2;
    if(l<=mid) update(p*2,s,mid,l,r,x);
    if(mid<r) update(p*2+1,mid+1,t,l,r,x);
    res2[p]=(res2[p*2]+res2[p*2+1])%mod;
    res1[p]=(res1[p*2]+res1[p*2+1])%mod;
}
int query1(int p,int s,int t,int l,int r){
    if(l<=s && t<=r){
        return res1[p];
    }
    if(lztg[p]) pushdown(p,s,t);
    int mid=(s+t)/2,res=0;
    if(l<=mid) res+=query1(p*2,s,mid,l,r);
    if(mid<r) res+=query1(p*2+1,mid+1,t,l,r);
    return res%mod;
}
int query2(int p,int s,int t,int l,int r){
    if(l<=s && t<=r){
        return res2[p];
    }
    if(lztg[p]) pushdown(p,s,t);
    int mid=(s+t)/2,res=0;
    if(l<=mid) res+=query2(p*2,s,mid,l,r);
    if(mid<r) res+=query2(p*2+1,mid+1,t,l,r);
    return res%mod;
}
signed main(){
    int dvd2=quick_pow(2,mod-2);
    cin>>n>>q;
    while(q--){
        int l,r,a;
        cin>>l>>r>>a;
        a%=mod;
        update(1,1,n,l,r,a);
        int x=query1(1,1,n,l,r),y=query2(1,1,n,l,r);
        cout<<(x*x%mod+mod-y)%mod*dvd2%mod<<"\n";
    }
    return 0;
}
```

---

### 题解 12：ABC455F

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-04-26 09:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/otqog5ro

我们来一步步讲解这个问题。

:::info[1. 怎么解决题目中的子问题？]

设 $m$ 为 $B$ 的长度。

考虑将合并过程建成一棵 $2m-1$ 个结点的满二叉树，叶子结点代表初始时 $B$ 序列的数。其余结点都代表将两个儿子结点合并的结果。

注意到两个不同叶子结点 $x,y$ 只会在最近公共祖先 $z=\operatorname{LCA}(x,y)$ 处产生贡献 $x \times y$。

于是答案为 $\sum\limits_{i=1}^{n}\sum\limits_{j=i+1}^{n} B_iB_j$。设 $s_1=\sum\limits_{i=1}^{n} B_i,s_2=\sum\limits_{i=1}^{n}B_i^2$，原式化为 $\dfrac{s_1-s_2}{2}$。
:::

:::info[2. 有修改操作，怎么求 $s_1,s_2$？]
由于是区间修改操作，我们考虑线段树。

具体地，一个结点维护区间和 $a$，区间平方和 $b$，懒标记 $t$。

然后考虑区间加 $t$ 的时候如何维护 $a,b$。具体地，设当前结点代表区间长度为 $l$，则更新后的 $a'=a+t \times l,b'=b + 2 \times a \times t + l \times t^2$。

剩下的是线段树基础操作，不再赘述。

时间复杂度 $O(n+q \log n)$。
:::

:::success[AC 代码]

代码风格有点差。

```cpp
#include<bits/stdc++.h>
#define N 100000
#define int long long
#define p 998244353
using namespace std;
struct Tree{int l,r,val,val2,lazy;}tr[(N<<2)+10];
int n,q;
void up(int k){
	tr[k].val=(tr[k<<1].val+tr[k<<1|1].val)%p;
	tr[k].val2=(tr[k<<1].val2+tr[k<<1|1].val2)%p;
}
void down(int k){
	tr[k<<1].lazy=(tr[k<<1].lazy+tr[k].lazy)%p;
	tr[k<<1|1].lazy=(tr[k<<1|1].lazy+tr[k].lazy)%p;
	tr[k<<1].val2=(tr[k<<1].val2+(tr[k<<1].r-tr[k<<1].l+1)*tr[k].lazy%p*tr[k].lazy%p+2*tr[k].lazy%p*tr[k<<1].val%p)%p;
	tr[k<<1|1].val2=(tr[k<<1|1].val2+(tr[k<<1|1].r-tr[k<<1|1].l+1)*tr[k].lazy%p*tr[k].lazy%p+2*tr[k].lazy%p*tr[k<<1|1].val%p)%p;
	tr[k<<1].val=(tr[k<<1].val+(tr[k<<1].r-tr[k<<1].l+1)*tr[k].lazy%p)%p;
	tr[k<<1|1].val=(tr[k<<1|1].val+(tr[k<<1|1].r-tr[k<<1|1].l+1)*tr[k].lazy%p)%p;
	tr[k].lazy=0;
}
void build(int k,int l,int r){
	tr[k].l=l,tr[k].r=r; if(l==r) return;
	int mid=(l+r)>>1;build(k<<1,l,mid),build(k<<1|1,mid+1,r),up(k);
}
void update(int k,int l,int r,int b){
	if(l<=tr[k].l&&tr[k].r<=r){
		tr[k].lazy=(tr[k].lazy+b)%p;
		tr[k].val2=(tr[k].val2+(tr[k].r-tr[k].l+1)*b%p*b%p+2*b%p*tr[k].val%p)%p;
		tr[k].val=(tr[k].val+(tr[k].r-tr[k].l+1)*b%p)%p; return;
	}
	down(k); int mid=(tr[k].l+tr[k].r)>>1;
	if(l<=mid) update(k<<1,l,r,b); if(mid<r) update(k<<1|1,l,r,b); up(k);
}
int query1(int k,int l,int r){
	if(l<=tr[k].l&&tr[k].r<=r) return tr[k].val;
	down(k); int mid=(tr[k].l+tr[k].r)>>1,ans=0;
	if(l<=mid) ans+=query1(k<<1,l,r); if(mid<r) ans+=query1(k<<1|1,l,r); return ans%p;
}
int query2(int k,int l,int r){
	if(l<=tr[k].l&&tr[k].r<=r) return tr[k].val2;
	down(k); int mid=(tr[k].l+tr[k].r)>>1,ans=0;
	if(l<=mid) ans+=query2(k<<1,l,r); if(mid<r) ans+=query2(k<<1|1,l,r); return ans%p;
}
signed main(){
	cin>>n>>q; build(1,1,n);
	while(q--){
		int l,r,v; cin>>l>>r>>v,update(1,l,r,v);
		int s=query1(1,l,r),ss=query2(1,l,r);
		cout<<(s*s%p-ss+p)%p*499122177%p<<endl;
	} return 0;
}
```
:::

---

### 题解 13：题解：AT_abc455_f [ABC455F] Merge Slimes 2

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-04-28 13:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lcp8rdz3

# 题意
定义一个数组的**权值**为，不断进行以下操作直至数组只剩一个数，代价的最小值：
* 任选两个数 $x$ 和 $y$，贡献 $xy$ 的代价，并将这两个数替换为 $x+y$。

然后区间加，区间询问权值对 $998244353$ 取模。

# 做法
由于最小值是不方便取模的，因此猜测该题为诈骗题。

我们随便搞一些数模拟计算权值的操作，发现同一个数组，**无论每次选哪两个数操作，代价总相同**。例如 $1\times 2+(1+2)\times 3=11=1\times 3+(1+3)\times 2$。

然后用一些字母代替数字进行操作，例如 $a,b,c,d$，发现结果总为 $ab+ac+ad+bc+bd+cd$，恰是任选两个字母**相乘再相加的结果**（以下记为**互乘结果**），**与操作无关**！

:::info[证明]
使用归纳法证明，对于一个数，权值为 $0$，显然满足。

对于多个数，则会将待操作数组分为两个子集分别操作，然后将两个子集操作后剩下的数（即每个子集的数的总和）相乘并贡献权值。

假设两个子集的权值均为子集内互乘结果，而根据乘法分配律，两个子集操作后剩下的数相乘得到的是两个集合分别任选一个数相乘再相加的结果，两者加起来显然等于待操作数组的互乘结果。

例如 $ab+cd+(a+b)(c+d)=ab+cd+ac+bc+ad+bd=ab+ac+ad+bc+bd+cd$。
:::

也就是说现在只需计算互乘结果，根据多元完全平方公式，互乘结果 $S=\frac{(\sum a_i)^2-(\sum a_i^2)}{2}$，可用线段树同时维护区间和及区间平方和实现。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=100005,mod=998244353,inv=499122177;
int n,q;
struct node{
	int l,r,x,y,add; // 线段树，x和y为区间和及区间平方和，add为懒标记
}tree[N<<2];
inline void pushup(int x){ // 上传
	tree[x].x=(tree[x<<1].x+tree[x<<1|1].x)%mod;
	tree[x].y=(tree[x<<1].y+tree[x<<1|1].y)%mod;
}
inline void spread(int x){ // 下传
	if(tree[x].add){
		(tree[x<<1].add+=tree[x].add)%=mod;
		(tree[x<<1|1].add+=tree[x].add)%=mod;
		(tree[x<<1].y+=tree[x].add*tree[x<<1].x%mod*2%mod+tree[x].add*tree[x].add%mod*(tree[x<<1].r-tree[x<<1].l+1)%mod)%=mod;
		(tree[x<<1|1].y+=tree[x].add*tree[x<<1|1].x%mod*2%mod+tree[x].add*tree[x].add%mod*(tree[x<<1|1].r-tree[x<<1|1].l+1)%mod)%=mod; // 使用完全平方公式先更新 y，因为 y 的计算需要之前的 x
		(tree[x<<1].x+=tree[x].add*(tree[x<<1].r-tree[x<<1].l+1)%mod)%=mod;
		(tree[x<<1|1].x+=tree[x].add*(tree[x<<1|1].r-tree[x<<1|1].l+1)%mod)%=mod; // 更新 x
		tree[x].add=0;
	}
}
void build(int x,int l,int r){ // 建树
	tree[x].l=l;
	tree[x].r=r;
	if(l==r)return;
	int mid=l+r>>1;
	build(x<<1,l,mid);
	build(x<<1|1,mid+1,r);
}
void add(int x,int l,int r,int v){ // 区间修改
	int L=tree[x].l,R=tree[x].r;
	if(L>r||R<l)return;
	if(l<=L&&R<=r){
		(tree[x].add+=v)%=mod;
		(tree[x].y+=v*tree[x].x%mod*2%mod+v*v%mod*(R-L+1)%mod)%=mod;
		(tree[x].x+=v*(R-L+1)%mod)%=mod;
		return;
	}
	spread(x);
	add(x<<1,l,r,v);
	add(x<<1|1,l,r,v);
	pushup(x);
}
int qx(int x,int l,int r){ // 区间查和
	int L=tree[x].l,R=tree[x].r;
	if(L>r||R<l)return 0;
	if(l<=L&&R<=r)return tree[x].x;
	spread(x);
	return (qx(x<<1,l,r)+qx(x<<1|1,l,r))%mod;
}
int qy(int x,int l,int r){ // 区间查平方和
	int L=tree[x].l,R=tree[x].r;
	if(L>r||R<l)return 0;
	if(l<=L&&R<=r)return tree[x].y;
	spread(x);
	return (qy(x<<1,l,r)+qy(x<<1|1,l,r))%mod;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>q;
	build(1,1,n);
	while(q--){
		int l,r,x;
		cin>>l>>r>>x;
		add(1,l,r,x);
		int t=qx(1,l,r);
		cout<<(t*t%mod+mod-qy(1,l,r))%mod*inv%mod<<'\n'; // 计算得到答案，注意除法用逆元
	}
	return 0;
}
```
:::

---

### 题解 14：题解：AT_abc455_f [ABC455F] Merge Slimes 2

- 作者：jackzhangcn2013（UID 1059739）
- 发布时间：2026-04-28 16:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6nsou5ab

# 解法

分析一下合并的性质。

假设原有 $a, b, c$ 三个数，第一次合并 $a, b$，贡献 $ab$，数列变成 $a + b, c$。

接下去合并 $a + b, c$，贡献 $ac + bc$，数列变成 $a + b + c$，总贡献为 $ab + ac + bc$。

到这里，我们可以大胆猜测合并顺序是对答案没有影响的，总代价一定为数列任意两数乘积之和。

怎么证明？一个数至多只会与其他所有数乘一遍，因为乘完后它们就合并成了两数之和，不会再互相乘了。一个数至少会与其他所有数乘一遍，因为最后只剩下了一个数。

接下去考虑怎么维护，我们可以先把数列任意两数乘积之和换成数列和平方减平方和除以二，之后再用线段树维护，具体过程可以参考 [SP11840](https://www.luogu.com.cn/problem/SP11840)。

# 代码

```cpp
#include <bits/stdc++.h>
#define int long long
#define ls (p << 1)
#define rs ((p << 1) | 1)
#define mid ((l + r) >> 1)
const int N = 1e5 + 5;
const int Mod = 998244353;
using namespace std;
int n, m;
int a[N];
struct tree
{
    int sum, lz_add, sumsq;
    int len;
} tr[N * 4];
void add(int p, int k)
{
    tr[p].lz_add += k;
    tr[p].lz_add %= Mod;
    tr[p].sumsq += 2 * k % Mod * tr[p].sum % Mod + tr[p].len * k % Mod * k % Mod;
    tr[p].sumsq %= Mod;
    tr[p].sum += k * tr[p].len % Mod;
    tr[p].sum %= Mod;
}
void build(int p, int l, int r)
{
    tr[p].len = r - l + 1;
    if (l == r)
    {
        return;
    }
    build(ls, l, mid);
    build(rs, mid + 1, r);
}
void push_up(int p)
{
    tr[p].sum = tr[ls].sum + tr[rs].sum;
    tr[p].sum %= Mod;
    tr[p].sumsq = tr[ls].sumsq + tr[rs].sumsq;
    tr[p].sumsq %= Mod;
}
void push_down(int p, int l, int r)
{
    add(ls, tr[p].lz_add);
    add(rs, tr[p].lz_add);
    tr[p].lz_add = 0;
}
pair<int, int> query(int l, int r, int le, int ri, int p)
{
    if (le <= l && r <= ri)
    {
        return {tr[p].sum, tr[p].sumsq};
    }
    push_down(p, l, r);
    pair<int, int> ans = {0, 0};
    if (le <= mid)
    {
        ans = query(l, mid, le, ri, ls);
    }
    if (ri > mid)
    {
        auto t = query(mid + 1, r, le, ri, rs);
        ans.first += t.first;
        ans.first %= Mod;
        ans.second += t.second;
        ans.second %= Mod;
    }
    return ans;
}
void update_add(int l, int r, int le, int ri, int p, int v)
{
    if (le <= l && r <= ri)
    {
        add(p, v);
        return;
    }
    push_down(p, l, r);
    if (le <= mid)
    {
        update_add(l, mid, le, ri, ls, v);
    }
    if (ri > mid)
    {
        update_add(mid + 1, r, le, ri, rs, v);
    }
    push_up(p);
}
signed main()
{
    cin >> n >> m;
    build(1, 1, n);
    while (m--)
    {
        int l, r, d;
        cin >> l >> r >> d;
        update_add(1, n, l, r, 1, d);
        auto [s1, s2] = query(1, n, l, r, 1);
        int s = s1 * s1 % Mod - s2 + Mod;
        s *= 499122177;
        s %= Mod;
        cout << s << endl;
    }
    return 0;
}
```

---

