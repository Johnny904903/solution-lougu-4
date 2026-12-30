# AT_abc480_g [ABC480G] Zonal Score Minimization

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 线段树, 动态规划优化, 单调栈
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc480_g

## 题目描述

一个长度至少为 $2$ 的正整数序列的得分定义为该序列中最大值与最小值的差。  
给定一个长度为 $N$ 的正整数序列 $A$，请将 $A$ 划分为一个或若干个长度至少为 $2$ 的连续子序列，使得各个子序列的得分之和最小。  
更正式地说，请在所有满足条件（存在正整数 $K$ 以及正整数序列 $B_1,B_2,\dots,B_K$，每个 $B_k$ 长度至少为 $2$，依次拼接 $B_1,B_2,\dots,B_K$ 能复原为 $A$）的划分方式中，求出 $\sum_{k=1}^{K}\left(\max(B_k)-\min(B_k)\right)$ 的最小可能值。

## 输入格式

输入按以下格式给出：

> $N\ A_1\ A_2\ \ldots\ A_N$

## 输出格式

输出一个整数，表示最小总得分。

## 样例

### 样例输入 #1

```text
5
1 3 6 8 9
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
6
1 4 2 8 7 9
```

### 样例输出 #2

```text
5
```

### 样例输入 #3

```text
7
10 480 10 480 480 10 480
```

### 样例输出 #3

```text
470
```

## 提示

## 样例解释 1

如果将 $A$ 划分为 $(1,3)$ 和 $(6,8,9)$，那么这两个子序列的得分分别为 $2$ 和 $3$，总得分为 $5$。  
无法将连续子序列的总得分做得更小，所以答案为 $5$。

## 数据范围

- $2 \leq N \leq 2 \times 10^5$
- $1 \leq A_i \leq 10^9$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：AT_abc480_g 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-10-18 21:03
- 点赞：22
- 原文链接：https://www.luogu.com.cn/article/jbzwd88w

这个 G 很简单啊，居然只过了不到三百人（指指点点。

哦我怎么赛后 5min 才过，我是区区！我爱蠕动！~~我要飞起来！~~

---

做完 F 后给我的时间不多了。

严肃阅读了 G 题并意识到与某道最近的模拟赛 T2 维护 $\min$ 和 $\max$ 的思想非常类似，于是就加快写了一下。

首先你可以发现有基础的 $O(n^2)$ dp，令 $dp_i$ 表示以 $i$ 为结尾的最小权值，那么显然有转移 $dp_i = \min_{j < i} dp_{j-1} + \max(a_j,a_{j+1},\dots,a_i) - \min(a_j,a_{j+1},\dots,a_i)$ 这样。

前面的 $\min$ 其实不难维护，关键在于后面的 $+ \max - \min$ 这个结构的东西。

不难想到单调栈维护当前的 $\max$ 和 $\min$ 区间（针对 $\max$ 和 $\min$ 开两个单调栈）情况，每次加入一个新的 $a_i$ 后就用自身数值尝试更新单调栈情况，当单调栈栈顶弹出区间后，我们就将这段区间原本的 $\max$ 或 $\min$ 贡献删去并累加新的。而每次 dp 转移的时候只需要查询一个前缀 $\min$ 值就可以了。也就是说我们只需要维护一棵支持区间加和区间 $\min$ 的线段树，这是简单的。

那么就做完了，实现上有一些细节，需要调一阵子（要不是因为我调了好一会我赛时都做出来了 www），具体可以参考一下我的代码喵。

我的代码里也有很多调试记录（为了观感，下面展出的代码将调试删掉了），在 submission 里其实也可以看到我是调的挺烦的。

::::success[code && [submission](https://atcoder.jp/contests/abc480/submissions/80156349)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 2e5+5;
const LL INF = 2e18+1099;
struct node{LL l,r,val;};
struct SegT{LL val,tag;}t[N<<2];
LL n,a[N],dp[N];
int mx_top,mn_top;
node mx_st[N],mn_st[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
int ls(int u){return (u<<1);}
int rs(int u){return (u<<1|1);}
void push_up(int u){
    t[u].val=min(t[ls(u)].val,t[rs(u)].val);
    return;
}
void add_tag(int u,LL k){
    t[u].val+=k,t[u].tag+=k;
    return;
}
void push_down(int u){
    if(!t[u].tag)return;
    add_tag(ls(u),t[u].tag);
    add_tag(rs(u),t[u].tag);
    t[u].tag=0;return;
}
void change(int u,int l,int r,int L,int R,LL k){
    if(r<L||R<l)return;
    if(L<=l&&r<=R){add_tag(u,k);return;}
    int mid=(l+r)>>1;push_down(u);
    change(ls(u),l,mid,L,R,k);
    change(rs(u),mid+1,r,L,R,k);
    push_up(u);return;
}
LL ask(int u,int l,int r,int L,int R){
    if(R<L||r<L||R<l)return INF;
    if(L<=l&&r<=R)return t[u].val;
    int mid=(l+r)>>1;push_down(u);
    return min(ask(ls(u),l,mid,L,R),ask(rs(u),mid+1,r,L,R));
}
int main(){
    n=read();
    for(int i=1;i<=n;i++)a[i]=read();
    change(1,1,n+1,1,1,0);
    for(int i=1;i<=n;i++){
        int now=i;
        while(mx_top&&mx_st[mx_top].val<=a[i]){
            node tmp=mx_st[mx_top--];
            change(1,1,n+1,tmp.l,tmp.r,a[i]-tmp.val);
            now=tmp.l;
        }
        mx_st[++mx_top]={now,i,a[i]};
        now=i;
        while(mn_top&&mn_st[mn_top].val>=a[i]){
            node tmp=mn_st[mn_top--];
            change(1,1,n+1,tmp.l,tmp.r,tmp.val-a[i]);
            now=tmp.l;
        }
        mn_st[++mn_top]={now,i,a[i]};
        dp[i]=ask(1,1,n+1,1,i-1);
        change(1,1,n+1,i+1,i+1,dp[i]);
    }
    cout<<dp[n]<<"\n";
    return 0;
}
```
::::

或许，这也算是某种意义上的第一次切 G 了呢？至少曾经的任何一道 G 都没有在不看题解的情况下补出来过。

不过我还是相信我能够飞起来的。

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：ww0707（UID 2224278）
- 发布时间：2026-10-19 19:23
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ryix630m

前言：第一眼就觉得应该要用线段树了……

## 题目大意
给你一个序列，要求你划分这个序列，使得每个段内的 $\max-\min$ 之和最小，同时满足段长 $2\le len$。

## 分析
首先可以列出一个朴素的 `DP`，为：$f_i$ 代表划分完了前 $i$ 个点。

则不难列出转移式为：$f_i=\min\limits_{0\le j\le i-2}\{f_j+\max\limits_{j+1\le k\le i}a_k-\min\limits_{j+1\le k\le i}a_k\}$，其中 $f_1$ 为无穷大，因为不符题意。

这个朴素的 `DP` 时间复杂度显然为 $O(N^2)$ 的，考虑优化。

看到最大最小值想到用单调栈维护。考虑每次右移 $i$，会怎么更新贡献。

则显然 $a_i$ 会给前面的一段区间贡献为最大或最小值或者不贡献，这里用单调栈分别维护即可。

具体的，以维护最大值为例，建一课线段树，每个位置代表若从 $f_x$ 转移到 $f_i$ 实际贡献，因为反正最后只需要看 $f_n$ 的值。

若更新最大值，则在线段树上给被单调栈弹掉的对应的区间加上 $-\max+a_i$，相当于一次更新完。维护最小值是类似的，但是一定要注意要变号，因为上面的 `DP` 式中是带负号的。最后在线段树前 $i-2$ 的位置上取最小值放到 $f_i$ 这里即可。时间复杂度 $O(N\log N)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 200005
#define L (p<<1)
#define R (L|1)
#define M ((l+r)>>1)
using namespace std;
int n,m;
struct PT{
	int x,l,r;
};
stack<PT> MAX,MIN;

struct GT{//线段树封装 
	struct T{int min,lazy;}T[N<<3];
	
	void push(int p){
		if(!T[p].lazy) return;
		T[L].min+=T[p].lazy,T[R].min+=T[p].lazy;
		T[L].lazy+=T[p].lazy,T[R].lazy+=T[p].lazy;
		T[p].lazy=0;return;
	}
	
	void update(int p){T[p].min=min(T[L].min,T[R].min);}
	
	void insert(int p,int l,int r,int x,int z){
		if(l==r){T[p].min=z;return;}
		if(M>=x) insert(L,l,M,x,z);
		else insert(R,M+1,r,x,z);
		update(p);return;
	}
	
	int qry(int p,int l,int r,int x,int y){
		if(l>=x&&r<=y) return T[p].min;
		push(p);int z=1e18;
		if(M>=x) z=min(z,qry(L,l,M,x,y));
		if(M<y) z=min(z,qry(R,M+1,r,x,y));
		update(p);return z;
	}
	
	void Get(int p,int l,int r,int x,int y,int z){
		if(l>=x&&r<=y){T[p].min+=z;T[p].lazy+=z;return;}
		push(p);
		if(M>=x) Get(L,l,M,x,y,z);
		if(M<y) Get(R,M+1,r,x,y,z);
		update(p);return;
	}
}GT;

signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin>>n;
	GT.insert(1,0,n,0,0);//初始化 
	GT.insert(1,0,n,1,1e15);//不符题意，取INF 
	for(int i=1,x;i<=n;i++){
		cin>>x;int p=i;
		while(!MAX.empty()&&MAX.top().x<x){
			PT A=MAX.top();MAX.pop();
			p=A.l;GT.Get(1,0,n,A.l-1,A.r-1,x-A.x);
		}//单调栈维护最大值 
		MAX.push((PT){x,p,i});p=i;
		while(!MIN.empty()&&MIN.top().x>x){
			PT A=MIN.top();MIN.pop();
			p=A.l;GT.Get(1,0,n,A.l-1,A.r-1,A.x-x);
		}//单调栈维护最小值
		MIN.push((PT){x,p,i});
		if(i>=2) GT.insert(1,0,n,i,GT.qry(1,0,n+1,0,i-2));//可以同DP式一起理解！ 
	}cout<<GT.qry(1,0,n,n,n);
	return 0;
}
```

---

### 题解 3：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：jy_ua（UID 1408311）
- 发布时间：2026-10-21 18:33
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/t5ddiuox

一道比较经典且浅显的 G 题，拿来练练数据结构优化 DP 还是蛮好的。
### 题目大意
给你一个长度为 $N$ 的序列，划分成若干个长度 $\ge 2$ 的连续段，使得各段的 $\max - \min$ 之和最小。
### 思路
这个题面已经把该说的说完了，显然这是一个分段 DP，令 $f_i$ 表示考虑到前 $i$ 个数的划分的最小代价，我们按照题意转移：
$$
f_i = \min_{0\le j \le i - 2} \{ f_j + \max_{j + 1\le k \le i} a_k - \min_{j+1\le k \le i} a_k\}
$$
这样做是 $O(N^2)$，挺劣的，所以我们有一个浅显的想法是：用线段树维护括号内一坨。

我们看看具体怎么维护。首先括号内这个式子的主干是 $f_j$，于是不妨以每个 $j$ 为树的叶子节点。但这样还有一个变量 $i$，于是我们必须考虑在 $i$ 不断右移的情况下，每个节点值会发生什么变化。

先研究最大值，发现每次从 $i$ 转移到 $i+1$ 时，对于那些区间最大值  $\le a_{i+1}$ 的区间最大值会变为 $a_{i+1}$。我们继续发现 $\max$ 显然具有单调性，因为所有维护的 $\max$ 本质是一个后缀最大值。那么此时，我们会从 $i-1$ 开始不断往左边更新直到最大值 $> a_{i+1}$。既然要找到左边第一个大于 $a_{i+1}$ 的位置，单调栈就派上用场了。最小值同理。

此时，只要做到单调栈内维护最大或最小值相同的区间，然后每个 $a_i$ 至多产生一个新区间且至多被合并一次，再加上线段树，整体就能做到 $O(NlogN)$。

### 实现
具体地，建一棵线段树维护对于每个 $0\le j \le i - 2$ 的 $j$ 对应的
$$f_j + \max_{j + 1 \le k \le i } a_k - \min_{j + 1 \le k \le i} a_k$$
每次从 $i$ 转移到 $i+1$ 的时候，用两个单调栈存储一些最大或最小值相同的区间，然后考虑 $a_{i+1}$ 的贡献，不断弹掉旧区间，合并成新的区间，对于那些被合并的区间算出它们的变化值，最后用线段树区间更新即可！

特别地，由于线段树维护的是那些 $0\le j \le i -2 $ 的 $j$，所以我们实际上叶子节点对应的 $l, r$ 理应是从 $0$ 开始编号的。

具体细节可看代码及注释。

### 代码
:::success[AC 代码]
```
#include <algorithm>
#include <iostream>
#include <stack>
#include <vector>
#define LCUR cur << 1
#define RCUR cur << 1 | 1
#define LSON l, mid, LCUR
#define RSON mid + 1, r, RCUR
#define QL ql, qr, LSON
#define QR ql, qr, RSON
#define MID ((l + r) >> 1)

using LL = long long;
const LL INF = 1e18;

enum Option
{
    ADD,
    SET
};

template <typename T>
struct SegmentTree
{
    int size;
    std::vector<T> t, tag;

    SegmentTree(int n) : size(n), t((n << 2) + 5, INF), tag((n << 2) + 5, T()) {}
    void PushUp(int cur) { t[cur] = std::min(t[LCUR], t[RCUR]); }
    void ApplyTag(int cur, const T& fa)
    {
        t[cur] += fa;
        tag[cur] += fa;
    }
    void PushDown(int cur)
    {
        ApplyTag(LCUR, tag[cur]);
        ApplyTag(RCUR, tag[cur]);
        tag[cur] = 0;
    }
    void Update(Option op, T val, int ql, int qr, int l, int r, int cur)
    {
        if (ql <= l && r <= qr)
        {
            if (op == ADD) ApplyTag(cur, val);
            if (op == SET && l == r) t[cur] = val, tag[cur] = 0;
            return;
        }
        int mid = MID;
        PushDown(cur);
        if (ql <= mid) Update(op, val, QL);
        if (qr > mid) Update(op, val, QR);
        PushUp(cur);
    }
    T Query(int ql, int qr, int l, int r, int cur)
    {
        if (ql <= l && r <= qr) return t[cur];
        int mid = MID;
        PushDown(cur);
        T res = INF;
        if (ql <= mid) res = std::min(res, Query(QL));
        if (qr > mid) res = std::min(res, Query(QR));
        return res;
    }
    void Add(int l, int r, T val) { Update(ADD, val, l, r, 0, size - 1, 1); }
    void Set(int pos, T val) { Update(SET, val, pos, pos, 0, size - 1, 1); }
    T Query(int l, int r) { return Query(l, r, 0, size - 1, 1); }
};

int main()
{
    std::ios::sync_with_stdio(false);
    std::cout.tie(nullptr);
    std::cin.tie(nullptr);

    int n;
    std::cin >> n;
    std::vector<int> a(n + 1, 0);
    for (int i = 1; i <= n; i++) std::cin >> a[i];

    struct Interval // 存储一些最大值或最小值相同的区间
    {
        LL val;
        int l, r;
    };
    SegmentTree<LL> seg(n); // 线段树部分不多介绍
    std::vector<LL> dp(n + 1, INF); 
    std::stack<Interval> max, min; // 两个单调栈
    dp[0] = 0;  // 初始化别忘了
    for (int i = 1; i <= n; i++)
    {
        seg.Set(i - 1, dp[i - 1]); // 首先记录一下上一个的 dp 值
        int l = i - 1; // 然后往前合并区间
        while (!min.empty() && min.top().val >= a[i]) // 如果能够更新最小值
        {
            Interval cur = min.top(); // 弹出旧的区间
            min.pop();
            seg.Add(cur.l, cur.r, cur.val - a[i]); // 区间变化了，线段树中的区间也要受到对应变化量的变化
            l = cur.l; // 记录新区间的左端点
        }
        min.push({a[i], l, i - 1}); // 放入新的区间
        l = i - 1; // 再对最大值做一次
        while (!max.empty() && max.top().val <= a[i])
        {
            Interval cur = max.top();
            max.pop();
            seg.Add(cur.l, cur.r, a[i] - cur.val);
            l = cur.l;
        }
        max.push({a[i], l, i - 1});
        if (i >= 2) dp[i] = seg.Query(0, i - 2); // 查询答案
    }
    std::cout << dp[n];
    return 0;
}
```
:::

---

### 题解 4：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-10-19 07:54
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/j1btnomu

被 C 硬控了 $30$ 分钟导致没有写完 G，C 题我恨你，~~以后打 abc 再也不写 C 题了~~。

首先考虑 $n^2$ 暴力 dp。设 $f_i$ 表示以 $i$ 为结尾的得分最小值，状态转移方程为 $f_i=\min\limits_{1\le j<i}(f_{j-1}+\max\limits_{j\le k\le i}a_k-\min\limits_{j\le k\le i}a_k)$。对于每一个 $i$，我们记序列 $A_j=\max\limits_{j\le k\le i}a_k$，$B_j=\min\limits_{j\le k\le i}a_k$。当 $i$ 变为 $i+1$ 时，我们发现序列 $A$ 和 $B$ 的变化只有 $a_{i+1}$ 对序列最后一段有类似于区间推平的影响，因此可以直接拿线段树来维护。而找出被影响的区间可以用单调栈来维护。

具体来说，我们在线段树中维护 $f_j$，$f_j+A_j$，$f_j-B_j$，$f_j+A_j-B_j$ 这四个量的最小值，每次将 $i$ 变为 $i+1$ 时将后面被影响的 $A$ 和 $B$ 进行区间推平，随后将 $f_i$ 插入线段树中即可。实现上有一些加一减一的细节。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
int read(){int x;cin>>x;return x;}
const int N=200002,inf=1e16;
int n,l[N<<2],r[N<<2],f[N<<2],fa[N<<2],fb[N<<2],fab[N<<2],lza[N<<2],lzb[N<<2];
int maxa[N],minb[N],posa[N],posb[N],topa,topb;
inline void pushup(int id)
{
    f[id]=min(f[id<<1],f[id<<1|1]),
    fa[id]=min(fa[id<<1],fa[id<<1|1]),
    fb[id]=min(fb[id<<1],fb[id<<1|1]),
    fab[id]=min(fab[id<<1],fab[id<<1|1]);
}
inline void putlz(int id)
{
    if(lza[id])
    {
        fa[id<<1]=f[id<<1]+lza[id],fab[id<<1]=fb[id<<1]+lza[id],lza[id<<1]=lza[id],
        fa[id<<1|1]=f[id<<1|1]+lza[id],fab[id<<1|1]=fb[id<<1|1]+lza[id],lza[id<<1|1]=lza[id],
        lza[id]=0;
    }
    if(lzb[id])
    {
        fb[id<<1]=f[id<<1]+lzb[id],fab[id<<1]=fa[id<<1]+lzb[id],lzb[id<<1]=lzb[id],
        fb[id<<1|1]=f[id<<1|1]+lzb[id],fab[id<<1|1]=fa[id<<1|1]+lzb[id],lzb[id<<1|1]=lzb[id],
        lzb[id]=0;
    }
}
inline void Build(int id,int tl,int tr)
{
    l[id]=tl,r[id]=tr,f[id]=fa[id]=fb[id]=fab[id]=inf;
    if(tl==tr)return;
    int mid=(tl+tr)>>1;
    Build(id<<1,tl,mid),
    Build(id<<1|1,mid+1,tr);
}
inline void buildf(int id,int x,int y)
{
    if(l[id]==r[id])return f[id]=y,void();
    if(lza[id]||lzb[id])putlz(id);
    int mid=(l[id]+r[id])>>1;
    buildf(mid>=x?id<<1:id<<1|1,x,y),
    pushup(id);
}
inline void builda(int id,int tl,int tr,int x)
{
    if(l[id]>=tl&&r[id]<=tr)return fa[id]=f[id]+x,fab[id]=fb[id]+x,lza[id]=x,void();
    if(lza[id]||lzb[id])putlz(id);
    int mid=(l[id]+r[id])>>1;
    if(mid>=tl)builda(id<<1,tl,tr,x);
    if(mid<tr)builda(id<<1|1,tl,tr,x);
    pushup(id);
}
inline void buildb(int id,int tl,int tr,int x)
{
    if(l[id]>=tl&&r[id]<=tr)return fb[id]=f[id]+x,fab[id]=fa[id]+x,lzb[id]=x,void();
    if(lza[id]||lzb[id])putlz(id);
    int mid=(l[id]+r[id])>>1;
    if(mid>=tl)buildb(id<<1,tl,tr,x);
    if(mid<tr)buildb(id<<1|1,tl,tr,x);
    pushup(id);
}
inline int getfab(int id,int tl,int tr)
{
	if(l[id]>=tl&&r[id]<=tr)return fab[id];
	if(lza[id]||lzb[id])putlz(id);
	int mid=(l[id]+r[id])>>1;
	if(mid>=tr)return getfab(id<<1,tl,tr);
	if(mid<tl)return getfab(id<<1|1,tl,tr);
	return min(getfab(id<<1,tl,tr),getfab(id<<1|1,tl,tr));
}
signed main()
{
    n=read(),Build(1,1,n),maxa[1]=minb[1]=read(),posa[1]=posb[1]=topa=topb=1,
    buildf(1,1,0),builda(1,1,1,maxa[1]),buildb(1,1,1,-minb[1]);
    for(int i=2,x;i<=n;i=-~i)
    {
        x=read();
        while(topa&&x>maxa[topa])topa=~-topa;
        while(topb&&x<minb[topb])topb=~-topb;
        builda(1,posa[topa]+1,i,x),buildb(1,posb[topb]+1,i,-x),
        maxa[++topa]=minb[++topb]=x,posa[topa]=posb[topb]=i;
        if(i==n)cout<<getfab(1,1,n-1);
        else buildf(1,i+1,getfab(1,1,i-1));
    }
    return 0;
}
```

:::

---

### 题解 5：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：NoctMote（UID 948249）
- 发布时间：2026-10-19 15:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8u8datl1

### [$\color{red}{\text{my}}\color{blue}{\text{blog}}$](https://www.cnblogs.com/tkm2013/p/23356494)

## 简化题意

给定长度为 $n$ 的序列 $a$，将其分成若干个长度不为 $1$ 的段，每段的权值为该段中的最大值减去最小值，求所有段权值之和的最小值。

## 题解

- 前置知识：单调栈，线段树，动态规划。

设 $dp_i$ 表示最后一个段以 $i$ 结尾时的最小权值和。枚举上一段的结尾 $j$，有转移：

$$
dp_i=\min\left(dp_i,\ dp_j+\max_{k=j+1}^{i}a_k-\min_{k=j+1}^{i}a_k\right)
$$

答案为 $dp_n$。

令

$$
g_j=dp_j+\max_{k=j+1}^{i}a_k-\min_{k=j+1}^{i}a_k
$$

则转移转化为求最小的 $g_j$。

注意到，只有当 $\max_{k=j+1}^{i}a_k$ 或 $\min_{k=j+1}^{i}a_k$ 发生变化时，$g_j$ 才会发生变化。因此可以用单调栈分别维护最大值和最小值；当新加入的 $a_i$ 超过原来的最大值或低于原来的最小值时，对相应区间的 $g_j$ 进行修改。

需要支持区间加、区间查询最小值，用线段树维护 $g$ 即可。实现时线段树下标与 $dp$ 下标存在一位偏移，具体见代码。

时间复杂度：$O(n\log n)$。

:::success[Code]

```cpp
#include<bits/stdc++.h>
#define int long long
#define ls id<<1
#define rs ls|1
using namespace std;
const int N=200005;
const int inf=1e18;
int dp[N];
int a[N];
struct SegmentTree{
    int t[N<<2],tag[N<<2];
    void pushup(int id){
        t[id]=min(t[ls],t[rs]);
        return;
    }
    void pushdown(int id){
        if(tag[id]){
            t[ls]+=tag[id];tag[ls]+=tag[id];
            t[rs]+=tag[id];tag[rs]+=tag[id];
            tag[id]=0;
        }
        return;
    }
    void build(int l,int r,int id){
        t[id]=inf;tag[id]=0;
        if(l==r)return;
        int mid=(l+r)>>1;
        build(l,mid,ls);
        build(mid+1,r,rs);
        return;
    }
    void update(int l,int r,int id,int x,int val){
        if(l==r){
            t[id]=val;
            tag[id]=0;
            return;
        }
        pushdown(id);
        int mid=(l+r)>>1;
        if(x<=mid)update(l,mid,ls,x,val);
        else update(mid+1,r,rs,x,val);
        pushup(id);
        return;
    }
    void updateadd(int l,int r,int id,int x,int y,int val){
        if(r<x || l>y)return;
        if(x<=l && r<=y){
            t[id]+=val;
            tag[id]+=val;
            return;
        }
        pushdown(id);
        int mid=(l+r)>>1;
        updateadd(l,mid,ls,x,y,val);
        updateadd(mid+1,r,rs,x,y,val);
        pushup(id);
        return;
    }
    int query(int l,int r,int id,int x,int y){
        if(r<x || l>y)return inf;
        if(x<=l && r<=y)return t[id];
        pushdown(id);
        int mid=(l+r)>>1;
        return min(query(l,mid,ls,x,y),query(mid+1,r,rs,x,y));
    }
}pg;
pair<int,int>st1[N];int top1;
pair<int,int>st2[N];int top2;
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    int n;
    cin>>n;
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=1;i<=n;i++)dp[i]=inf;
    pg.build(1,n,1);
    for(int i=1;i<=n;i++){
        int now=i-2;
        while(top1 && st1[top1].first<=a[i]){
            pair<int,int>s=st1[top1--];
            if(s.second<=now)pg.updateadd(1,n,1,s.second+1,now+1,a[i]-s.first);
            now=s.second-1;
        }
        st1[++top1]={a[i],now+1};
        now=i-2;
        while(top2 && st2[top2].first>=a[i]){
            pair<int,int> s=st2[top2--];
            if(s.second<=now)pg.updateadd(1,n,1,s.second+1,now+1,s.first-a[i]);
            now=s.second-1;
        }
        st2[++top2]={a[i],now+1};
        if(i>=2)dp[i]=pg.query(1,n,1,1,i-1);
        pg.update(1,n,1,i,dp[i-1]);
    }
    cout<<dp[n];
    return 0;
}

---

### 题解 6：ABC480G ！？分分？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-10-19 08:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hwaxwndp

几乎是史上最简单 G，但是没场切，区完了。
### 题意
给定一个序列 $A$。你要将序列划分为若干个长度 $\ge 2$ 的连续段。一个连续段的分数定义为段内的最大值减去最小值。求所有连续段的分数之和的最小值。
### 分析
有一个 $\Omicron(N^2)$ 的朴素 DP：设 $dp_i$ 表示考虑到第 $i$ 个位置的最小分数。转移就是 $dp_i\leftarrow \min_{j=1}^{i-2}(dp_j+\max_{k=j+1}^{i}{A_k}-\min_{k=j+1}^{i}{A_k})$。

考虑优化。注意到每个数可以影响若干段后缀最值，可以考虑单调栈。分别对 $\max$ 和 $\min$ 维护单调栈。枚举到第 $i$ 个元素时，考虑维护 $B_j=dp_j+\max_{k=j+1}^{i}{A_k}-\min_{k=j+1}^{i}{A_k}$。把 $A_i$ 加进单调栈的时候，每次弹栈就相当于将一段区间的 $B_j$ 加上某个数。查询的时候就取前缀的最小值。

于是，我们需要支持区间加、单点修改、前缀查询，显然线段树优化 DP。
### 时间复杂度
$\Omicron(N\log N)$，可以通过，且效率较高。

[AC Submission](https://atcoder.jp/contests/abc480/submissions/80168163)

---

### 题解 7：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：sqzyz（UID 1020086）
- 发布时间：2026-10-19 07:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/yc2d9zmd

## 思路

考虑 dp，记录 $f_i$ 表示考虑前 $i$ 个位置的最小代价，我们考虑最后一个连续子序列取到哪，容易写出一个朴素的状态转移方程：$f_i=\min_{1\le j<i}{f_j+w(j+1,i)}$。考虑优化。

我们可以用线段树维护 $f_j+w(j+1,i)$，支持查最小值即可，我们考虑 $i$ 移动到 $i+1$ 时要做什么修改。要修改和最大值最小值有关的量，而对于不同的最大值，修改的变化量不固定，直接维护比较难处理。

因此我们考虑对于不同的最大值分段处理，具体地，我们可以通过单调栈维护每个后缀最大值的位置，对于每段分别用线段树做修改，就是简单的区间加操作了。最小值同理。

## 代码

```
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const int N=2e5+100;
const ll INF=1LL<<60;
int n;
int a[N];
ll f[N];
stack<int>mx,mi;
ll t[N<<2],tag[N<<2];
void build(int p,int l,int r){
	t[p]=INF;
	if(l==r)return;
	int mid=(l+r)>>1;
	build(p<<1,l,mid);
	build(p<<1|1,mid+1,r);
}
void push(int p){
	if(!tag[p])return;
	t[p<<1]+=tag[p];
	t[p<<1|1]+=tag[p];
	tag[p<<1]+=tag[p];
	tag[p<<1|1]+=tag[p];
	tag[p]=0;
}
void add(int p,int l,int r,int x,int y,ll v){
	if(x<=l&&r<=y){
		t[p]+=v;
		tag[p]+=v;
		return;
	}
	push(p);
	int mid=(l+r)>>1;
	if(x<=mid)add(p<<1,l,mid,x,y,v);
	if(y>mid)add(p<<1|1,mid+1,r,x,y,v);
	t[p]=min(t[p<<1],t[p<<1|1]);
}
void change(int p,int l,int r,int x,ll v){
	if(l==r){
		t[p]=v;
		tag[p]=0;
		return;
	}
	push(p);
	int mid=(l+r)>>1;
	if(x<=mid)change(p<<1,l,mid,x,v);
	else change(p<<1|1,mid+1,r,x,v);
	t[p]=min(t[p<<1],t[p<<1|1]);
}
ll query(int p,int l,int r,int x,int y){
	if(x<=l&&r<=y)return t[p];
	push(p);
	int mid=(l+r)>>1;
	ll ans=INF;
	if(x<=mid)ans=min(ans,query(p<<1,l,mid,x,y));
	if(y>mid)ans=min(ans,query(p<<1|1,mid+1,r,x,y));
	return ans;
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i];
	build(1,1,n);
	change(1,1,n,1,0);
	f[1]=INF;
	mx.push(1);
	mi.push(1);
	for(int i=2;i<=n;i++){
		while(mx.size()&&a[mx.top()]<a[i]){
			int r=mx.top();
			mx.pop();
			int l=mx.empty()?1:mx.top()+1;
			add(1,1,n,l,r,a[i]-a[r]);
		}
		while(mi.size()&&a[mi.top()]>a[i]){
			int r=mi.top();
			mi.pop();
			int l=mi.empty()?1:mi.top()+1;
			add(1,1,n,l,r,a[r]-a[i]);
		}
		mx.push(i);mi.push(i);
		change(1,1,n,i,f[i-1]);
		f[i]=query(1,1,n,1,i-1);
	}
	cout<<f[n];
	return 0;
}
```

---

### 题解 8：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：RiverBird208（UID 770891）
- 发布时间：2026-10-21 22:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3qm41euq

简单题。

设 $f_i$ 为以 $i$ 结尾的答案。

转移显然：$f_i=\min\limits_{j=1}^i(f_{j-1}+\max\limits_{k=j}^ia_k-\min\limits_{k=j}^ia_k)$。

这是一个经典问题，考虑单调栈直接维护。

具体地，我们用线段树维护每个 $j$ 对当前 $i$ 的贡献。考虑加入 $i$ 会怎样。其实就是把一些后缀最大值改成 $a_i$，把一些后缀最小值改成 $a_i$。这个直接单调栈，用一棵区间加区间最大值的线段树维护即可。

代码：https://atcoder.jp/contests/abc480/submissions/80144328。

---

### 题解 9：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：zhujianheng（UID 941743）
- 发布时间：2026-10-19 13:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kwoeyjac

这么简单的题凭什么在 g 啊。

考虑朴素转移 $f_{i}=\min f_{j}+w(j+1,i)$，其中 $w(j,i)$ 表示 $[j,i]$ 区间内的极差。这个只能做到 $O(n^2)$，考虑优化。我们可以用最小值线段树维护 $f_j+w(j+1,i)$。考虑到对于 $\max$ 来说，如果 $a_i$ 比前面区间 $[j,i)$ 里的 $a_k$，那么 $\max$ 就会被更新成 $a_i$，这个可以用单调栈简单维护，转化为区间加，同时，$\min$ 也是差不多的，于是这个题就变成区间加区间求 $\min$ 的线段树，做完了。

时间复杂度 $O(n \log n)$。

code:

```
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=200009;
const ll INF=1e18;
ll n,a[N],f[N];
vector<pair<ll,ll>> stk1,stk2;
struct Segment{
	ll l,r;
	ll mn;
	ll toAdd;
}tr[N*8];
void pushdown(ll u){
	ll A=tr[u].toAdd;
	if(!A) return;
	tr[u*2].toAdd+=A;
	tr[u*2+1].toAdd+=A;
	tr[u*2].mn+=A;
	tr[u*2+1].mn+=A;
	tr[u].toAdd=0;
}
void build(ll u,ll l,ll r){
	tr[u]=(Segment){l,r,INF,0};
	if(l==r) return;
	ll mid=(l+r)/2;
	build(u*2,l,mid);
	build(u*2+1,mid+1,r);
}
void update(ll u,ll x,ll v){
	pushdown(u);
	if(tr[u].l==tr[u].r){
		tr[u].mn=v;
		tr[u].toAdd=0;
		return;
	}
	if(x<=tr[u*2].r) update(u*2,x,v);
	else update(u*2+1,x,v);
	tr[u].mn=min(tr[u*2].mn,tr[u*2+1].mn);
}
void add(ll u,ll l,ll r,ll v){
	pushdown(u);
	if(tr[u].r<l||r<tr[u].l) return;
	if(l<=tr[u].l&&tr[u].r<=r){
		tr[u].mn+=v;
		tr[u].toAdd+=v;
		return;
	}
	add(u*2,l,r,v);
	add(u*2+1,l,r,v);
	tr[u].mn=min(tr[u*2].mn,tr[u*2+1].mn);
}
ll rmq(ll u,ll l,ll r){
	pushdown(u);
	if(tr[u].r<l||r<tr[u].l) return INF;
	if(l<=tr[u].l&&tr[u].r<=r) return tr[u].mn;
	return min(rmq(u*2,l,r),rmq(u*2+1,l,r));
}
int main(){
	cin>>n;
	for(ll i=1;i<=n;i++) cin>>a[i];
	fill(f,f+n+9,INF);f[0]=0;
	build(1,0,n);
	for(ll i=1;i<=n;i++){
		update(1,i,f[i-1]);
		ll p=i;
		while(!stk1.empty()&&stk1.back().second<=a[i]){
			auto j=stk1.back();stk1.pop_back();
			ll l=j.first,r=p-1,v=j.second;
			if(l<=r) add(1,l,r,a[i]-v);
			p=l;
		}
		stk1.push_back({p,a[i]});
		p=i;
		while(!stk2.empty()&&stk2.back().second>=a[i]){
			auto j=stk2.back();stk2.pop_back();
			ll l=j.first,r=p-1,v=j.second;
			if(l<=r) add(1,l,r,v-a[i]);
			p=l;
		}
		stk2.push_back({p,a[i]});
		if(i>=2) f[i]=rmq(1,1,i-1);
	}
	cout<<f[n]<<'\n';
	return 0;
}
```

---

### 题解 10：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：xjsmsms（UID 723205）
- 发布时间：2026-10-23 09:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fa80dzs6

:::info[题目大意]
求：

$$
\min \sum_{k=1}^{K} \left( \max(B_k) - \min(B_k) \right)
$$

其中 $(B_1,B_2,\dots,B_K)$ 是 $A$ 的一个划分，且每个 $|B_k| \ge 2$。
:::

你考虑了一个 dp，令 $dp_{i}$ 表示考虑了前 $i$ 个元素，划分成若干段的答案最小值。

转移方程为：

$$
dp_{i} = \min_{0 \le j \le i-2} \left( dp_{j} + \max_{j+1 \le k \le i} A_k - \min_{j+1 \le k \le i} A_k \right)
$$

最终答案为 $dp_{N}$。初始化 $dp_{0}=0$，其余 $dp_{i}= +\infty$。

但是这个做法是 $O(n^2)$ 的。你想优化，观察到这个转移是在固定右端点的情况下对所有的 $j$ 求 $\min$，于是你考虑怎么直接维护 $dp_{j} + \max_{j+1 \le k \le i} A_k - \min_{j+1 \le k \le i} A_k$ 这个式子呢？

为了写起来方便，你令

$$
f_i(j) = dp_{j} + \max_{j+1 \le k \le i} A_k - \min_{j+1 \le k \le i} A_k
$$

则 $dp_{i} = \min_{0 \le j \le i-2} f_i(j)$。

你考虑用线段树维护 $j \in [1,i-2]$ 上的 $f_i(j)$ 最小值。假设当前在 $dp_{i}$ 上，从 $dp_{i-1}$ 到 $dp_{i}$ 新增了一个 $a_{i}$。但是当前线段树上维护的是以 $i-1$ 为右端点，每个 $j$ 位置处对应的 $f_{i-1}(j)$。

然而右端点从 $i-1$ 变成 $i$ 时，有些位置 $j$ 上的 $\max$ 和 $\min$ 是不会改变的，所以你心里默默思考：“$a_{i}$ 会对哪些区间造成贡献？”

- 对当前所有满足 $\max_{j+1\le k\le i-1} A_k < A_i$ 的左端点 $j$，其区间最大值会变为 $A_i$。
- 对当前所有满足 $\min_{j+1\le k\le i-1} A_k > A_i$ 的左端点 $j$，其区间最小值会变为 $A_i$。

于是你考虑刻画这个事情，即对一个 $a_{i}$ 更新所有的 $j < i$ 且 $a_{j} < a_{i}$ 的位置。

聪明的你一下子就想到了单调栈，于是我们维护一个单调递减栈，每次新来一个 $A_{i}$，如果栈顶小于 $A_{i}$。就不断弹栈，同时维护栈顶元素对应的区间，更新贡献为 $-A_{top} + A_{i}$。

你想证明一下复杂度，每个元素最多入栈、出栈各一次，单调栈部分总操作次数为 $O(N)$。线段树支持区间加和区间最小值查询，单次操作 $O(\log N)$。

总时间复杂度为 $O(N \log N)$。
空间复杂度为 $O(N)$。

“原来这就做完了”，想明白这个题并没有在你心里激起什么波澜，因为你知道想出来正解不代表你能写对。

你沉下心来，思考边界情况和初始化，你模拟 $i = 1 \to 2 \to 3$ 时，突然发现一个漏洞，当右端点从 $i-1$ 推进到 $i$ 时，

按照你最初的想法，单调栈只维护到了历史的 $j \le i-2$。此时右端点来到了 $i$，合法的转移区间是 $j \in [0, i-2]$。$j = i-2$ 这个位置代表最后一段恰好是 $[i-1, i]$，长度正好是 $2$，所以这个区间贡献的极值差应该是 $|A_{i} - A_{i-1}|$。

**但是你的线段树里这个位置的值是多少？**

> 在前一步右端点为 $i-1$ 时，因为你觉得长度为 $1$ 的区间不合法，所以你**根本没有把 $A_{i-1}$ 纳入过维护**。
>
> 到了右端点为 $i$ 时，你的单调栈里压根就没有关于 $A_{i-1}$ 的任何贡献。
>
> 结果就是：新来的 $A_{i}$ 根本无法跟 $A_{i-1}$ 产生极值的碰撞和更新，$j = i-2$ 处的极值就算错了。

你一拍大腿，恍然大悟：

当右端点在 $i$ 的时候，$j = i-1$ 对应的区间确实只有 $[i, i]$。但是只要右端点再往前走一步，到达 $i+1$ 时，以它为起点的区间立刻就变成了 $[i, i+1]$ 长度为 2，变成了合法的转移，如果你不在第 $i$ 步就把位置 $j = i-1$ 放进单调栈作为基底，记录它此时的 $\max = \min = A_{i}$，到了第 $i+1$ 步新元素 $A_{i+1}$ 来的时候，单调栈就根本不知道要拿 $A_{i+1}$ 去和谁比。

最后一点小细节就是，记单调栈中栈顶为 $t_1$，次栈顶为 $t_2$，那么 $a_{t_1}$ 在原序列中对应的贡献区间就是 $[t_2 + 1,t_1]$，线段树位置 $j$ 上对应的区间左端点是 $j+1$，所以 $j+1 \in [t_2+1,t_1]$，所以 $j \in [t_2,t_1-1]$。$[t_2,t_1-1]$ 即为在线段树上修改的范围。注意一下下标的对应就行。

唔，你终于切掉了 G。

```cpp
#include <bits/stdc++.h>
#define ll long long 
#define rep(i,a,n) for(int i = (a);i<=(n);++i)
#define endl '\n'
#define lc (root<<1)
#define rc (root<<1|1)
#define mid ((l+r) >> 1)
#define INF 0x3f3f3f3f3f3f3f3f

using namespace std;
template<typename T>inline void read(T &x){
	char c = getchar();
	short int t = 1;x = 0;
	for(;!isdigit(c);c = getchar())if(c == '-')t=-1;
	for(;isdigit(c);c = getchar())x = (x<<1) + (x<<3) + (c^48);
	x*=t;
}
const int N = 2e5 + 10;
int n = 0,a[N];
stack<int> s1,s2;
struct node{
	ll minn,add;
}tree[N<<2];

ll dp[N];

void pushup(int root){
	tree[root].minn = min(tree[lc].minn,tree[rc].minn);
}
void pushdown(int root){
	if(tree[root].add){
		tree[lc].add += tree[root].add;
		tree[rc].add += tree[root].add;
		tree[lc].minn += tree[root].add;
		tree[rc].minn += tree[root].add;
		
		tree[root].add = 0;
	}
}

void build(int root,int l,int r){
	tree[root].minn = INF;
	tree[root].add = 0;
	if(l == r){
		return ;
	}
	build(lc,l,mid);
	build(rc,mid+1,r);
}

void update(int root,int l,int r,int pos,ll val){
	if(l == r){
		tree[root].minn = val;
		tree[root].add = 0;
		return ;
	}
	pushdown(root);
	if(pos <= mid){
		update(lc,l,mid,pos,val);
	}else{
		update(rc,mid+1,r,pos,val);
	}
	pushup(root);
}
void upd(int root,int l,int r,int from,int to,ll val){
	if(to < l || from > r) return ;
	if(from <= l && to >= r){
		tree[root].minn += val;
		tree[root].add += val;
		return ;
	}
	pushdown(root);
	if(from <= mid){
		upd(lc,l,mid,from,to,val);
	}
	if(to > mid){
		upd(rc,mid+1,r,from,to,val);
	}
	pushup(root);
}

ll query(int root,int l,int r,int from,int to){
	if(from > to) return INF;
	if(from <= l && to >= r){
		return tree[root].minn;
	}
	pushdown(root);
	ll res = INF;
	if(from <= mid){
		res = min(res,query(lc,l,mid,from,to));
	}
	if(to > mid){
		res = min(res,query(rc,mid+1,r,from,to));
	}
	return res;
}


signed main(){
	read(n);
	rep(i,1,n){
		read(a[i]);
	}
	
	build(1,0,n);
	
	memset(dp,0x3f,sizeof dp);
	dp[0] = 0;
	for(int i = 1;i<=n;++i){
		update(1,0,n,i-1,dp[i-1]);
		while(!s1.empty() && a[s1.top()] < a[i]){
			int r = s1.top(),l = 0;
			s1.pop();
			if(s1.empty())
				l = 0;
			else
				l = s1.top() + 1;
//			cout <<i<<" "<<l<<" "<<r<<endl; 
			upd(1,0,n,l-1,r-1,a[i] - a[r]);			
		}
		s1.push(i);
		while(!s2.empty() && a[s2.top()] > a[i]){
			int r = s2.top(),l = 0;
			s2.pop();
			if(s2.empty()){
				l = 0;
			}else{
				l = s2.top() + 1;
			}
			
			upd(1,0,n,l-1,r-1,a[r] - a[i]);
		}
		s2.push(i);
		if(i >= 2){
			dp[i] = query(1,0,n,0,i-2);	
		}
	}
//	cout <<"ANS: "<<endl;
//	rep(i,1,n){
//		cout <<dp[i]<<" ";
//	}
//	cout <<endl;
	
	cout <<dp[n]<<endl;
	
	
	return 0;
}

/*
划分成若干段求 \min (\sum max - min) 的值。

我们考虑 dp[i] 表示考虑了前 i 个位置，划分成若干段后 \sum max - min 的最小值。

转移的时候就枚举最后一个段是哪个，做 dp[i] = \min(dp[i],dp[j] + max j+1,i - min j+1,i)。

然后这个是 n^2 的。

观察到每次 dp[i] 都是对一个前缀区间做修改，我们考虑用一个线段树维护 dp[j] + max - min

考虑当前在 dp[i] 上，从 dp[i-1] 到 dp[i] 新增了一个 a[i]。当前线段树上维护的是以 i-1 为右端点，每个 j 位置处对应的 dp[j] + max - min

考虑右端点从 i-1 变成 i 时，a[i] 会对哪些区间造成贡献？

是那些原区间中 $\max$ 小于 $a[i]$ 的，那个区间的 $max$ 会变成 a[i]。

那些原区间中 $\min$ 大于 $a[i]$ 的，那个区间的 $min$ 会变成 a[i]。

于是我们考虑刻画这个事情，即对一个 $a[i]$ 更新所有的 $j < i$ 且 $a[j] < a[i]$ 的位置。

聪明的你一下子就想到了单调栈，于是我们维护一个单调递减栈，每次新来一个 a[i]，如果栈顶小于 a[i]。

就不断弹栈，同时维护栈顶元素对应的区间，更新贡献为 $-a[top] + a[i]$。
*/

```

---

### 题解 11：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-10-22 15:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bfram978

赛时神秘 CE 了。~~还好是 unrated。~~

## 题意简述

将一个序列 $\{a_n\}$ 划分为多个子段，每一段长度至少为 $2$。求所有子段极差的和的最小可能值。$n \le 2 \times 10^5$。

## 思路

考虑 DP。设 $dp_i$ 表示目前最后一段以 $i$ 为结尾的答案。则枚举上一段的结尾 $j$，有：

$$
dp_i = \min_{j=0}^{i-2} (dp_j + \max_{k=j+1}^i a_k - \min_{k=j+1}^i a_k)
$$

初始值为 $dp_0 = 0$。

这样做是 $O(n^2)$ 的，考虑优化。状态上似乎不太能优化，于是考虑优化转移。

转移中比较困难的部分是区间 $\min$ 和 $\max$。考虑插入 $a_i$ 后这两项的变化。以 $\min$ 为例，所有最小值大于 $a_i$ 的后缀最小值都变为 $a_i$ 。

使用单调栈维护后缀极小值。对于极小值下标 $i_0$ 和 $i_1$，可以发现，对于 $x \in (i_0,i_1]$，以 $x$ 为起点的后缀最小值为 $a_{i_1}$。这样，弹出一个极小值 $i_1$ 时，找到它往左第一个后缀极小值 $i_0$，将 $(i_0,i_1]$ 从 $a_{i_1}$ 改为 $a_i$ 即可。对于后缀最大值类似。

考虑使用一些数据结构维护答案候选（即 DP 值加后缀极差）。区间修改等价于加上新值减去原值，即一个区间加问题；转移等价于一个区间 $\min$ 问题。使用线段树即可，时间复杂度 $O(n \log n)$，可以通过。

## 代码

```cpp
#include <atcoder/all>
#include <bits/stdc++.h>
using namespace std;
using namespace atcoder;
using i64 = long long;
i64 op(i64 a, i64 b) { return min(a, b); }
i64 e() { return 0x3f3f3f3f3f3f3f3f; }
i64 mapping(i64 a, i64 b) { return a + b; }
i64 composition(i64 a, i64 b) { return a + b; }
i64 id() { return 0; }
int n;
int a[200007];
struct node {
  int pos; // 后缀 min / max 区间左端点
  i64 val;
  node(int p = 0, i64 v = 0) : pos(p), val(v) {}
};
stack<node> s1, s2;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n;
  for (int i = 1; i <= n; i++)
    cin >> a[i];
  lazy_segtree<i64, op, e, i64, mapping, composition, id> t(n + 1);
  t.set(0, 0); // 初始值
  for (int i = 1, lst; i <= n; i++) {
    lst = i;
    while (!s1.empty() && s1.top().val <= a[i]) {
      t.apply(s1.top().pos - 1, lst - 1, a[i] - s1.top().val);
      lst = s1.top().pos;
      s1.pop();
    }
    s1.emplace(node(lst, a[i]));
    lst = i;
    while (!s2.empty() && s2.top().val >= a[i]) {
      t.apply(s2.top().pos - 1, lst - 1, s2.top().val - a[i]);
      lst = s2.top().pos;
      s2.pop();
    }
    s2.emplace(node(lst, a[i]));
    t.set(i, t.prod(0, i - 1));
    // for (int j = 0; j <= n; j++)
    //   cerr << min(100ll, t.prod(j, j + 1)) << ' ';
    // cerr << '\n';
  }
  cout << t.prod(n, n + 1) << '\n';
}
```

---

### 题解 12：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：HYJ37567（UID 665533）
- 发布时间：2026-10-21 10:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vgna0ux2

这道题的思路和 [[TJOI2011] 书架](https://www.luogu.com.cn/problem/P1295) 几乎一摸一样，可惜赛时没有调出来。

我们先考虑朴素动规。

设 $f_{i}$ 表示以 $i$ 结尾的答案，有转移

$f_{i}=min(f_{j}+\max(a_{j+1}\dots a_i)-\min(a-{j+1}\dots a_i)) (j<i-1)$。

这种式子一般都可以用数据结构来优化。想要优化的话就要动态维护 $\max$ 和 $\min$。对于 $\max$，我们考虑加入一个新的点 $a_i$ 对之前的影响，不难想到维护一个单调栈，不断将栈顶区间弹出，对这一段区间的值进行修改，对于 $\min$ 同理，不再赘述。

于是就可以线段树优化 $dp$ 了。

时间复杂度分析：最多弹入 $n$ 个区间进入栈，每弹出一个区间进行一次修改，复杂度 $O(n \log n)$，线段树维护最值也是 $n \log n$。

注意一下边界的处理。

代码
```
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=2e5+5;
ll n,a[N],dp[N];
ll tree[N*4],tag[N*4];
void pushup(ll x)
{
	tree[x]=min(tree[x<<1],tree[x<<1|1]);
}
void pushdown(ll L,ll R,ll x)
{
	tree[x<<1]+=tag[x];
	tree[x<<1|1]+=tag[x];
	tag[x<<1]+=tag[x];
	tag[x<<1|1]+=tag[x];
	tag[x]=0;
}
void BuildTree(ll L,ll R,ll x)
{
	if(L==R)
	{
		tree[x]=1e18;
		return ;
	}
	ll mid=(L+R)>>1;
	BuildTree(L,mid,x<<1);
	BuildTree(mid+1,R,x<<1|1);
	pushup(x);
}
void Update(ll L,ll R,ll x,ll pos,ll val)
{
	if(L>pos||R<pos) return ;
	if(L==R)
	{
		tree[x]=val;
		return ;
	}
	ll mid=(L+R)>>1;
	pushdown(L,R,x);
	Update(L,mid,x<<1,pos,val);
	Update(mid+1,R,x<<1|1,pos,val);
	pushup(x);
}
void Updates(ll L,ll R,ll x,ll l,ll r,ll val)
{
	if(L>r||R<l) return ;
	if(L>=l&&R<=r)
	{
		tree[x]+=val;
		tag[x]+=val;
		return ;
	}
	ll mid=(L+R)>>1;
	pushdown(L,R,x);
	Updates(L,mid,x<<1,l,r,val);
	Updates(mid+1,R,x<<1|1,l,r,val);
	pushup(x);
}
ll Query(ll L,ll R,ll x,ll l,ll r)
{
	if(L>r||R<l) return 1e18;
	if(L>=l&&R<=r) return tree[x];
	ll mid=(L+R)>>1;
	pushdown(L,R,x);
	return min(Query(L,mid,x<<1,l,r),Query(mid+1,R,x<<1|1,l,r));
}
struct st
{
	ll l,r,v;
}mx[N],mn[N];
ll top,top2;
void Update_max(ll i,ll x)
{
	ll L=i;
	while(top&&mx[top].v<=x)
	{
		st k=mx[top];
		Updates(0,n,1,k.l-1,k.r-1,x-k.v);
		L=k.l;
		top--;
	}
	mx[++top]=(st){L,i,x};
}
void Update_min(ll i,ll x)
{
	ll L=i;
	while(top2&&mn[top2].v>=x)
	{
		st k=mn[top2];
		Updates(0,n,1,k.l-1,k.r-1,k.v-x);
		L=k.l;
		top2--;
	}
	mn[++top2]=(st){L,i,x};
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
	}
	BuildTree(0,n,1);
	Update(0,n,1,0,0); 
	for(int i=1;i<=n;i++)
	{
		Update_max(i,a[i]);
		Update_min(i,a[i]);
		dp[i]=Query(0,n,1,0,i-2);
		Update(0,n,1,i,dp[i]);
	}
	cout<<dp[n];
	return 0;
}
```

---

### 题解 13：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：Subway_hub（UID 1032797）
- 发布时间：2026-10-19 19:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/l2miwhbw

是一个比较经典的题目，跟[这个题目](https://codeforces.com/problemset/problem/1483/C)思想差不多还难一点，感觉思路很妙。

首先我们可以先列出暴力 dp，其中 $dp_i$ 表示在 $[1,i]$ 的合法划分的最小价值：

$$
dp_i=\min_{0\le j\le i-2}\{dp_j+\max_{k=j+1}^i A_k - \min_{k=j + 1}^i A_k\}
$$

我们考虑用线段树去维护它，节点维护这个玩意 $dp_j+\max_{k=j+1}^iA_k-\min_{k=j+1}^iA_k$ 即可，合并是 $\min$ 类型，对于每个 $i$ 我们查询 $[1,i-1]$ 即可。

现在就想如何动态维护，观察式子，每次新来一个 $A_i$，它只会把左边一段后缀最大值比它小的元素“推平”成 $A_i$。

但这些被推平的元素原先的旧值各不相同（比如上面有的原本是 $3$，有的原本是 $6$），不能一次性全加上同一个数，所以要用单调栈维护。

以 $\max$ 单调栈为例子，我们考虑维护 $\{[l,r],val\}$，这样我们每次加进一个数考虑合并区间，每次合并区间同时在线段树上进行区间操作即可。

时间复杂度 $O(n\log n)$。


```cpp
    constexpr ll N = 2e5 + 5, inf = 1e18;
    int n;
    ll a[N], val[N << 2], dp[N], add[N << 2];
    void build(int x, int l, int r) {
        val[x] = inf;
        if (l == r) {
            return;
        }
        int mid = (l + r) >> 1;
        build(x << 1, l, mid), build(x << 1 | 1, mid + 1, r);
        val[x] = min(val[x << 1], val[x << 1 | 1]);
    }
    void down(int x) {
        val[x << 1] += add[x], val[x << 1 | 1] += add[x];
        add[x << 1] += add[x], add[x << 1 | 1] += add[x];
        add[x] = 0;
    }
    void update(int x, int l, int r, int ql, int qr, ll v) {
        if (ql > qr)
            return;
        if (ql <= l && r <= qr) {
            val[x] += v;
            add[x] += v;
            return;
        }
        int mid = (l + r) >> 1;
        down(x);
        if (ql <= mid)
            update(x << 1, l, mid, ql, qr, v);
        if (qr > mid)
            update(x << 1 | 1, mid + 1, r, ql, qr, v);
        val[x] = min(val[x << 1], val[x << 1 | 1]);
    }
    ll query(int x, int l, int r, int ql, int qr) {
        if (ql > qr)
            return 0;
        if (ql <= l && r <= qr)
            return val[x];
        down(x);
        int mid = (l + r) >> 1;
        ll res = inf;
        if (ql <= mid)
            res = min(res, query(x << 1, l, mid, ql, qr));
        if (qr > mid)
            res = min(res, query(x << 1 | 1, mid + 1, r, ql, qr));
        return res;
    }
    void print(int x, int l, int r) {
        if (l == r) {
            cerr << val[x] << endl;
            return;
        }
        int mid = (l + r) >> 1;
        print(x << 1, l, mid), print(x << 1 | 1, mid + 1, r);
    }
    struct Element {
        int l, r;
        ll v;
    } stk1[N], stk2[N];
    int top1, top2;
    void Main() {
        n = read();
        for (int i = 1; i <= n; ++i)
            a[i] = read();
        build(1, 1, n);
        dp[1] = inf;
        update(1, 1, n, 1, 1, -inf);
        stk1[++top1] = {1, 1, a[1]}, stk2[++top2] = {1, 1, a[1]};
        // print(1, 1, n);
        for (int i = 2; i <= n; ++i) {
            update(1, 1, n, i, i, dp[i - 1] - inf);
            int L = i, R = i;
            while (top1 > 0 && stk1[top1].v <= a[i]) {
                L = stk1[top1].l;
                update(1, 1, n, stk1[top1].l, stk1[top1].r,
                       a[i] - stk1[top1].v);
                --top1;
            }
            stk1[++top1] = {L, R, a[i]};
            // for (int i = 1; i <= top1; ++i)
            //     cerr << stk1[i].l << ' ' << stk1[i].r << ' ' << stk1[i].v
            //          << endl;
            L = i, R = i;
            while (top2 > 0 && stk2[top2].v >= a[i]) {
                L = stk2[top2].l;
                update(1, 1, n, stk2[top2].l, stk2[top2].r,
                       stk2[top2].v - a[i]);
                --top2;
            }
            stk2[++top2] = {L, R, a[i]};
            // for (int i = 1; i <= top2; ++i)
            //     cerr << stk2[i].l << ' ' << stk2[i].r << ' ' << stk2[i].v
            //          << endl;
            dp[i] = query(1, 1, n, 1, i - 1);
            // cerr << dp[i] << endl;
        }
        cout << dp[n];
    }
```

---

### 题解 14：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-10-19 16:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/g4gmtwge

场外口胡选手题解。

首先考虑 dp，令 $dp_i$ 表示最后一段以 $i$ 结尾的最小代价，转移为 $dp_i = \min_j{dp_j + w(j + 1,i)}$，其中 $w(j + 1,i)$ 表示区间极差。

然后考虑用线段树维护 $dp_j + w(j + 1,i)$。我们发现每个 $a_i$ 会更新前面一段的 $\max$ 或 $\min$，用单调栈求出范围即可。

时间复杂度 $O(n \log n)$。

口胡选手没有代码。

---

### 题解 15：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：langni（UID 1225154）
- 发布时间：2026-10-19 18:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/21sjxe51

## 思路

考虑 dp。\
设 $dp_i$ 为前 $i$ 个数恰好分完的最小答案，则有转移：

$$
dp_i\gets\min_{0\leq j<i-1}\{dp_j+\operatorname{cost}(j+1,i)\}
$$

但是这样时间复杂度是 $O(N^2)$ 的，因此需要优化。

考虑如何快速维护 $\operatorname{cost}(j+1,i)$，也就是区间 $[j+1,i]$ 的极差。考虑将最大值与最小值分开维护（但是需要加到同一个数据结构里以便维护 dp 转移）。

以最大值为例，我们每次在最后加入一个新的数 $x$，相当于将每个后缀最大值与 $x$ 取较大值。考虑维护后缀最大值的级长颜色段（也就是将后缀最大值相同的列为一段），然后发现后缀最大值发生改变时，就相当于将这个颜色段中所有的数全部加上一个数。又因为后缀最大值单调不升，因此发生改变的一定是颜色段的一个后缀。因此用栈维护颜色段，用线段树维护区间加法的操作即可。

最小值本质上与最大值相同，这里就不再重复。

## 代码

注意代码中其实忽略了对 $dp_{i-1}$ 位置的修改，也就是新加入的一段后缀。这是因为这一段后缀的极差为 $0$，因此此时不在线段树上修改不影响答案。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int MAXN = 2e5 + 5;
const int INF = 1e16;
int n, a[MAXN], dp[MAXN];

struct SegTree { // 线段树部分，可以忽略
	int w[MAXN << 2], lzy[MAXN << 2];
	
	void pushup(int u) {
		w[u] = min(w[u << 1], w[u << 1 | 1]);
	}
	
	void build(int u, int l, int r) {
		if (l == r) {
			w[u] = INF;
			return;
		}
		int mid = l + r >> 1;
		build(u << 1, l, mid);
		build(u << 1 | 1, mid + 1, r);
		pushup(u);
	}
	
	void maketag(int u, int x) {
		w[u] += x;
		lzy[u] += x;
	}
	
	void pushdown(int u) {
		if (lzy[u]) {
			maketag(u << 1, lzy[u]);
			maketag(u << 1 | 1, lzy[u]);
			lzy[u] = 0;
		}
	}
	
	void update(int u, int l, int r, int L, int R, int x) {
		if (L <= l && r <= R) {
			maketag(u, x);
		} else {
			int mid = l + r >> 1;
			pushdown(u);
			if (L <= mid) update(u << 1, l, mid, L, R, x);
			if (R > mid) update(u << 1 | 1, mid + 1, r, L, R, x);
			pushup(u);
		}
	}
	
	void upd(int u, int l, int r, int pos, int val) {
		if (l == r) {
			w[u] = val;
			return;
		}
		int mid = l + r >> 1;
		pushdown(u);
		if (pos <= mid) upd(u << 1, l, mid, pos, val);
		else upd(u << 1 | 1, mid + 1, r, pos, val);
		pushup(u);
	}
	
	int query(int u, int l, int r, int L, int R) {
		if (L > R) return INF;
		if (L <= l && r <= R) return w[u];
		else {
			int mid = l + r >> 1, res = INF;
			pushdown(u);
			if (L <= mid) res = min(res, query(u << 1, l, mid, L, R));
			if (R > mid) res = min(res, query(u << 1 | 1, mid + 1, r, L, R));
			return res;
		}
	}
} T;

struct Node { // 颜色段结构体
	int l, r, v;
	
	Node() {}
	Node(int l, int r, int v) : l(l), r(r), v(v) {}
};
vector<Node> mx, mn; // 分别维护后缀最大值和后缀最小值的颜色段

void update_mx(int i, int x) {
	int L = i;
	while (!mx.empty() && mx.back().v <= x) { // 不断从最后面选择一个颜色 <= x 的位置进行修改
		Node node = mx.back();
		T.update(1, 0, n, node.l - 1, node.r - 1, x - node.v); // 加上二者的差值，注意 dp 下标与 cost 的起始下标相差 1
		L = node.l;
		mx.pop_back();
	}
	mx.push_back(Node(L, i, x));
}

void update_mn(int i, int x) { // 与 update_mx 函数同理
	int L = i;
	while (!mn.empty() && mn.back().v >= x) {
		Node node = mn.back();
		T.update(1, 0, n, node.l - 1, node.r - 1, node.v - x);
		L = node.l;
		mn.pop_back();
	}
	mn.push_back(Node(L, i, x));
}

signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	
	cin >> n;
	for (int i = 1; i <= n; ++i) {
		cin >> a[i];
	}
	T.build(1, 0, n);
	T.upd(1, 0, n, 0, 0); // 记得 dp[0] 也可以转移
	for (int i = 1; i <= n; ++i) {
		update_mx(i, a[i]);
		update_mn(i, a[i]);
		dp[i] = T.query(1, 0, n, 0, i - 2); // 注意不能从 dp[i - 1] 转移
		T.upd(1, 0, n, i, dp[i]); // 在线段树上更新 dp 值
	}
	cout << dp[n] << '\n';
}
```

## 时间复杂度

- `update_mn` 和 `update_mx` 部分：由于在维护颜色段时，每次最多加入一个新的颜色段，每个颜色段只在它被弹出时对时间复杂度产生影响（调用了一个 `update` 函数），因此时间复杂度为 $O(N\log N)$。
- 其它部分：显然瓶颈为 $O(N)$ 次线段树操作，时间复杂度为 $O(N\log N)$。

因此总时间复杂度为 $O(N\log N)$。

---

### 题解 16：题解：AT_abc480_g [ABC480G] Zonal Score Minimization

- 作者：AstaVenti_（UID 764773）
- 发布时间：2026-10-19 17:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d5rs7ly6

设 $r(p,q)$ 表示 $a_p,a_{p+1},\cdots, a_q$ 的极差。

首先很容易想到 $O(n^2)$ 的朴素 DP：

$$f_i=\min_{j<i-1}(f_j+r(j+1,i))$$

假设在 $i-1$ 位置，已经知道了所有的极差 $r(j,i-1)$；

现在需要求出在 $i$ 位置时所有的极差 $r(j,i)$。

先考虑更新最大值。

开一个单调递减的单调栈，存储 $\max(j,i)$ 和对应的位置。

我们要加入一个新的数 $a_i$，尝试用 $a_i$ 更新单调栈。

如果有数对 $(x,j)$ 弹出（其意义为「$j$ 位置是最后一个后缀最大值为 $x$ 的位置」），则在线段树的 $[j,lst)$ 区间加 $a_i-x$，其中 $lst$ 为上一个弹出的 $j$，如果不存在即为 $i$。

同理，开一个单调递增的单调栈，存储 $\min(j,i)$ 和对应的位置，继续更新最小值。

```cpp
#include<bits/stdc++.h>
#include<atcoder/all>
using namespace std;
using namespace atcoder;
using namespace std::ranges::views;
typedef long long ll;
typedef pair<ll,ll> pll;
typedef vector<ll> vll;

using S=ll;
S op(S a,S b){return min(a,b);}
S e(){return INT_MAX;}
using F=ll;
S mapping(F f,S x){return x+f;}
F composition(F f,F g){return f+g;}
F id(){return 0;}

ll n;
int main(){
	cin>>n;
	vll a(n+1),f(n+1);
	for(ll i=1;i<=n;i++)cin>>a[i];
	lazy_segtree<S,op,e,F,mapping,composition,id>T(n+1);
	vector<pll> smx,smn;
	f[1]=INT_MAX;
	T.set(1,0);
	smx.emplace_back(a[1],1),smn.emplace_back(a[1],1);
	for(ll i=2;i<=n;i++){
		T.set(i,f[i-1]);
		ll lst=i;
		while(smx.size()&&smx.back().first<a[i]){
			auto [x,j]=smx.back();
			if(j<lst)T.apply(j,lst,a[i]-x);
			smx.pop_back();
			lst=j;
		}
		smx.emplace_back(a[i],lst);
		lst=i;
		while(smn.size()&&smn.back().first>a[i]){
			auto [x,j]=smn.back();
			if(j<lst)T.apply(j,lst,x-a[i]);
			smn.pop_back();
			lst=j;
		}
		smn.emplace_back(a[i],lst);
		f[i]=T.prod(1,i);
	}
	cout<<f[n];
}
```

---

### 题解 17：AT_abc480_g

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-10-17 21:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nif8iyd9

新手 AK 爱记录。

注意到 [P1848](https://www.luogu.com.cn/problem/P1848) 是削弱版。

考虑 DP。设计 $f_i$ 为以 $i$ 为结尾的答案，首先有一个暴力的转移：
$$
f_i=\min_{j<i-1}\{f_{j} + \max(a_{j+1},\cdots,a_i)-\min(a_{j+1},\cdots,a_i)\}
$$
发现这个 $\max(a_{j+1},\cdots,a_i),\min(a_{j+1},\cdots,a_i)$ 是分段的，考虑单调栈维护后缀的最大、最小值。每次更新单调栈就对对应的 $f_j$ 更新。

容易发现这个更新是一段区间更新，于是直接线段树维护 $f_j+\max(a_{j+1},\cdots,a_i)-\min(a_{j+1},\cdots,a_i)$ 即可。时间复杂度 $O(n\log n)$。

:::success[AC code]
```cpp
#define int ll
const int N = 2e5 + 8;
int n;
int a[N];
struct SGT {
#define ls (o << 1)
#define rs (o << 1 | 1)
#define mid ((l + r) >> 1)
	int mn[N << 2], tag[N << 2];
	void pd(int o) {
		mn[ls] += tag[o];
		tag[ls] += tag[o];
		mn[rs] += tag[o];
		tag[rs] += tag[o];
		tag[o] = 0;
	}
	void upd(int o, int l, int r, int L, int R, int v) {
		if(L <= l && r <= R) {
			mn[o] += v;
			tag[o] += v;
			return ;
		}
		pd(o);
		if(L <= mid) upd(ls, l, mid, L, R, v);
		if(mid < R) upd(rs, mid+1, r, L, R, v);
		mn[o] = min(mn[ls], mn[rs]);
	}
	int qry(int o, int l, int r, int L, int R) {
		if(L <= l && r <= R) return mn[o];
		pd(o);
		int res = INF;
		if(L <= mid) res = min(res, qry(ls, l, mid, L, R));
		if(mid < R) res = min(res, qry(rs, mid+1, r, L, R));
		return res;
	}
}T;
int top1, st1[N];
int top2, st2[N];
int f[N];
signed main()
{
	read(n);
	rep(i,1,n) {
		read(a[i]);
		while(top1 && a[st1[top1]] < a[i]) {
			T.upd(1, 0, n, st1[top1 - 1], st1[top1] - 1, a[i] - a[st1[top1]]);
			top1--;
		}
		st1[++top1] = i;
		while(top2 && a[st2[top2]] > a[i]) {
			T.upd(1, 0, n, st2[top2 - 1], st2[top2] - 1, a[st2[top2]] - a[i]);
			top2--;
		}
		st2[++top2] = i;
		if(i != 1) f[i] = T.qry(1, 0, n, 0, i - 2);
		else f[i] = INF;
		T.upd(1, 0, n, i, i, f[i]);
	}
	print(f[n]);
	return 0;
}
```
:::

---

