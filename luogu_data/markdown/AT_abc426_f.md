# AT_abc426_f [ABC426F] Clearance

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc426_f

## 题目描述

AtCoder Inc. 的在线商店当前销售 $N$ 种商品，第 $i$ 种商品的库存为 $A_i$ 件。

依次处理下面 $Q$ 个订单。第 $i$ 个订单如下：

- 每种编号为 $l_i, l_i+1, \dots, r_i$ 的商品，各购买 $k_i$ 件。如果某商品剩余不足 $k_i$ 件，则购买全部剩余库存。请报告在本次订单中总共购买了多少件商品。

需要注意的是，对 $i < Q$，在处理第 $(i+1)$ 个订单前，要先减少被购买商品的库存。

## 输入格式

输入按以下格式通过标准输入给出：

> $N$  
> $A_1\ A_2\ \dots\ A_N$  
> $Q$  
> $l_1\ r_1\ k_1$  
> $l_2\ r_2\ k_2$  
> $\vdots$  
> $l_Q\ r_Q\ k_Q$

## 输出格式

输出 $Q$ 行。  
第 $i$ 行应包含在第 $i$ 个订单中购买的商品总数。

## 样例

### 样例输入 #1

```text
6
2 6 4 5 7 5
5
1 6 1
3 5 4
4 4 1
2 5 1
1 6 100
```

### 样例输出 #1

```text
6
11
0
2
10
```

## 提示

### 样例解释 1

本输入包含 $5$ 个订单。

- 初始时，各商品的库存（从第 $1$ 种商品起）分别为 $2, 6, 4, 5, 7, 5$。
- 第一个订单为 $l_1=1,\ r_1=6,\ k_1=1$。
    - 本次订单中，各商品分别购买 $1,1,1,1,1,1$ 件，总共 $6$ 件。
    - 之后，商品库存变为 $1,5,3,4,6,4$。
- 第二个订单为 $l_2=3,\ r_2=5,\ k_2=4$。
    - 本次订单中，各商品分别购买 $0,0,3,4,4,0$ 件，总共 $11$ 件。
    - 之后，商品库存变为 $1,5,0,0,2,4$。
- 第三个订单为 $l_3=4,\ r_3=4,\ k_3=1$。
    - 本次订单中，各商品分别购买 $0,0,0,0,0,0$ 件，总共 $0$ 件。
    - 之后，商品库存变为 $1,5,0,0,2,4$。
- 第四个订单为 $l_4=2,\ r_4=5,\ k_4=1$。
    - 本次订单中，各商品分别购买 $0,1,0,0,1,0$ 件，总共 $2$ 件。
    - 之后，商品库存变为 $1,4,0,0,1,4$。
- 第五个订单为 $l_5=1,\ r_5=6,\ k_5=100$。
    - 本次订单中，各商品分别购买 $1,4,0,0,1,4$ 件，总共 $10$ 件。
    - 之后，商品库存变为 $0,0,0,0,0,0$。

### 数据范围

- 所有输入值均为整数。
- $1 \leq N \leq 3 \times 10^5$
- $1 \leq A_i \leq 10^{15}$
- $1 \leq Q \leq 3 \times 10^5$
- $1 \leq l_i \leq r_i \leq N$
- $1 \leq k_i \leq 10^9$

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：AT_abc426_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-10-05 11:23
- 点赞：29
- 原文链接：https://www.luogu.com.cn/article/oo3h22hq

如果不存在 $< k$ 的物品件数，那么这个题目就毫无含金量了。

考虑使用线段树，可以维护区间的数值情况，然后用懒标记维护减少了多少。

但是这样行不通呀，因为存在没法取满满 $k$ 件的物品。

考虑把物品根据剩余数量分成三类，第一类是 $> k$ 的，第二类是 $\le k$ 但是有值的，即必须是正整数，第三类是根本没有，也就是 $=0$ 的。

线段树多加点东西。首先加一个 $cnt$，表示这个区间中还有多少个 $> 0$ 的，这样方便维护传参；然后还维护一个 $mn$，表示这个区间中最小的正整数值（对极了，不能包含 $0$），这样可以判断这个区间中存不存在 $\le k$ 的值。

为什么上面是 $< k$ 这里却要按照 $\le k$ 分呢？主要是因为 $cnt$ 和 $mn$ 都不能算 $0$，而 $= k $ 的值虽然恰好要得起，但最后还是变成了 $0$，因此和 $< k$ 的放一起处理会好一些。

但是还是没有解决 $\le k$ 的那些值的问题呀！其实解决方案是非常简单粗暴的，你只要把所有这些 $\le k$ 的都去做特殊处理就可以了。

时间复杂度呢，有保障吗？虽然做特殊处理要跑到叶子结点，看起来极其浪费时间，但实际上由于每个点最多只会接受一次特殊处理，所以时间复杂度仍然是线段树的 $O(n \log n)$，不影响。

具体实现见代码。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define fr first
#define se second
#define pb push_back
using namespace std;
const int N = 3e5+5;
const LL Inf = 0x3f3f3f3f3f3f3f3f;
struct SegTree{LL mn,cnt,tag;}s[4*N];
LL n,a[N],Q;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
int ls(int x){return (x<<1);}
int rs(int x){return (x<<1|1);}
void push_up(int x){
    s[x].mn=min(s[ls(x)].mn,s[rs(x)].mn);
    s[x].cnt=s[ls(x)].cnt+s[rs(x)].cnt;return;
}
void push_down(int x){
    if(!s[x].tag)return;
    s[ls(x)].mn-=s[x].tag,s[rs(x)].mn-=s[x].tag;
    s[ls(x)].tag+=s[x].tag,s[rs(x)].tag+=s[x].tag;
    s[x].tag=0;return;
}
void Build(int x,int l,int r){
    if(l==r){
        s[x].mn=a[l],s[x].tag=0;
        s[x].cnt=1;return;
    }int mid=(l+r)>>1;
    Build(ls(x),l,mid);Build(rs(x),mid+1,r);
    push_up(x);return;
}
LL Solve(int x,int l,int r,int L,int R,LL k){
    if(!s[x].cnt)return 0;
    if(L<=l&&r<=R&&s[x].mn>k){
        s[x].mn-=k,s[x].tag+=k;
        return s[x].cnt*k;
    }if(l==r){
        LL tmp=s[x].mn;
        s[x].cnt=0,s[x].mn=Inf;
        return tmp;
    }push_down(x);
    int mid=(l+r)>>1;LL res=0;
    if(L<=mid)res+=Solve(ls(x),l,mid,L,R,k);
    if(R>mid)res+=Solve(rs(x),mid+1,r,L,R,k);
    push_up(x);return res;
}
int main(){
    n=read();
    for(int i=1;i<=n;i++)a[i]=read();
    Build(1,1,n),Q=read();
    while(Q--){
        LL l=read(),r=read(),k=read();
        cout<<Solve(1,1,n,l,r,k)<<"\n";
    }
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc426_f [ABC426F] Clearance

- 作者：Trent900（UID 1145280）
- 发布时间：2025-10-07 13:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/er5tymgj

# ABC426F
因为最小值是单调下降的。所以可以写一棵支持区间加，区间最小值的线段树。如果一个区间剩余元素的最小值小于等于 $k$，那么继续暴力往下。否则使用 lazy-tag 进行区间加即可。因为每一个元素最多被变成 $0$ 一次，所以平摊复杂度还是 $O(\log n)$。

线段树需要维护：区间最小值，区间不是 $0$ 的元素个数，lazy-tag。

每一次操作之后返回操作减去的总和即可。
::::success[代码]
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;

const int N=3e5+7;
int n; ll a[N];

namespace sgt{
    ll mn[N<<2],lz[N<<2],sz[N<<2];
    #define ls (x*2)
    #define rs (x*2+1)
    #define mid ((l+r)/2)
    void pu(int x){
        mn[x]=min(mn[ls],mn[rs]);
        sz[x]=sz[ls]+sz[rs];
    }
    void pd(int x){
        lz[ls]+=lz[x]; lz[rs]+=lz[x];
        mn[ls]+=lz[x]; mn[rs]+=lz[x];
        lz[x]=0;
    }
    void build(int x,ll l,ll r){
        if(l==r){
            mn[x]=sz[x]=a[l];
            sz[x]=1;
            return;
        }
        build(ls,l,mid); build(rs,mid+1,r);
        pu(x);
    }
    ll upd(int x,ll l,ll r,ll k){//暴力置 0
        if(mn[x]+k>0){mn[x]+=k; lz[x]+=k; return sz[x]*k;}
        if(l==r){ll res=mn[x]; mn[x]=1e18; sz[x]=0; return -res;}
        pd(x); ll res=upd(ls,l,mid,k)+upd(rs,mid+1,r,k); pu(x);
        return res;
    }
    ll mod(int x,ll l,ll r,ll ql,ll qr,ll k){
        if(ql<=l&&r<=qr){
            if(mn[x]+k>0){
                mn[x]+=k; lz[x]+=k;
                return k*sz[x];
            }
            else return upd(x,l,r,k);
        }
        ll res=0;
        pd(x);
        if(ql<=mid) res+=mod(ls,l,mid,ql,qr,k);
        if(mid<qr) res+=mod(rs,mid+1,r,ql,qr,k);
        pu(x);
        return res; 
    }
}

int main(){
    cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i];
    sgt::build(1,1,n);
    int q; cin>>q;
    while(q--){
        int l,r; ll k;
        cin>>l>>r>>k;
        cout<<-sgt::mod(1,1,n,l,r,-k)<<"\n";
    }
    return 0;
}
```
::::
更新：修正了错别字，添加了代码注释。

---

### 题解 3：题解：AT_abc426_f [ABC426F] Clearance

- 作者：ydzr00000（UID 529296）
- 发布时间：2025-10-07 15:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/6tcey2a6

## 题面

$N$ 种商品，第 $i$ 种商品初始有 $A_i$ 个，有 $Q$ 次请求，第 $i$ 次请求要将编号在 $[L_j,R_j]$ 内的商品各拿走 $K_j$ 个，不够则全部拿走，求每一次请求拿走的物品数量。

注意前面的请求带来的影响是持续性的。

$N,Q\leq 3\times 10^5$。

## 题解

看到好多人拿出了势能线段树和吉司机线段树什么的，来分享一个基于离线的做法。

首先我们可以发现，即使请求是持续性的，但是每个商品终究是独立的，毕竟没有这个商品不够了就用其余商品补偿的行动，所以我们可以对每个商品分别考虑。

假设我们通过什么方式维护了 $T_{i,j}$，其表示第 $j$ 次请求会拿走 $T_{i,j}$ 个第 $i$ 个商品，不拿记为 $0$。那么显然根据题目表述的“先到先得”的思想，我们可以二分一个 $p$，表示至少第 $p$ 次请求开始第 $i$ 个商品就不够了（如果一直都足够则 $p = Q+1$），那么一定有：

- 对于所有满足 $j < p$ 的请求 $j$，其都一定能拿走 $K_j$ 个商品 $i$。
- 对于 $j = p$ 的请求 $j$，设 $S$ 为前 $(p-1)$ 次请求总共拿走的商品 $i$ 的数量，则只能拿走 $(A_i - S)$ 个商品 $i$。
- 对于所有 $j > p$ 的请求 $j$，它都拿不到任何的商品 $i$。

那么接下来我们就需要考虑一下如何维护 $T_{i,j}$ 了，最好还是能支持求前缀和。

差分操作！不妨在商品 $L_j$ 处加入请求 $j$，即在商品 $L_j$ 处把 $T_{i,j}$ 变为 $K_j$，同理在商品 $(R_j + 1)$ 处删除请求 $j$，即在商品 $(R_j + 1)$ 处把 $T_{i,j}$ 变为 $0$，原因是第 $R_j$ 个商品仍然是请求 $j$ 所需要的商品。

那么就维护一棵线段树，线段树上表示 $[j,j]$ 的叶子节点在扫描 $i$ 的时候维护 $T_{i,j}$ 的值，每一次就可以二分求得 $p$，并在线段树上求得 $S$，这里有两种实现方法：

- 线段树上二分，时间复杂度为 $\mathcal{O}(N\log Q)$。
- 二分套树状数组，时间复杂度为 $\mathcal{O}(N\log^2 Q)$，这种做法如果套线段树常数就比较大了。

接下来考虑可以拿走 $K_j$ 个商品的部分，借用上述二分中的 $p$，根据上述，只要 $j < p$ 就一定能拿走 $K_j$ 个商品 $i$，记 $P_i$ 表示对物品 $i$ 二分出的 $p$，则仅在 $j < P_i$ 的时候能够拿走 $K_j$ 个商品 $i$。

这启发我们按照 $P_i$ 排序，按照 $j = 1,2,\cdots, Q$ 扫描，在初始的时候每一个请求 $j$ 都可以拿掉 $K_j$ 个商品，当扫描到某个 $j$ 的时候有 $P_i = j$，那么之后的请求都不可能拿掉 $K_j$ 个商品了，我们就不用考虑了，把这个商品 $i$ 踢出去就行。

也就是说，我们需要时刻维护区间 $[L_j,R_j]$ 内有多少个 $i$ 满足 $i$ 没被踢出去，这个可以使用树状数组，初始全部设为 $1$，每踢掉一个商品 $i$ 就将 $i$ 对应的值设置为 $0$，求区间和就能够算出有多少个商品拿足了 $K_j$ 个，二者相乘计入答案即可。

时间复杂度视情况有 $1$ 或 $2$ 个 $\log$。

## 参考实现
笔者采用了倒序扫描以及树状数组套二分的实现，此处省去了树状数组的模板。

```cpp
int main(){
    int n;
    scanf("%d",&n);
    vector<long long>a(n+1);
    for(int i=1;i<=n;i++)
        scanf("%lld",&a[i]);
    int q;
    scanf("%d",&q);
    vector<vector<array<int,3>>>op(n+2);
    vector<array<int,3>>Q;
    for(int i=1;i<=q;i++)
    {
        int l,r,k;
        scanf("%d %d %d",&l,&r,&k);
        op[l].push_back({1,i,k});
        op[r+1].push_back({-1,i,k});
        Q.push_back({l,r,k});
    }
    FenwickTree<long long>F1;
    F1.init(q);
    vector<long long>sum(q+1);
    vector<vector<int>>event(q+1);
    for(int i=1;i<=n;i++)
    {
        for(auto [typ,id,num]: op[i])
        {
            if(typ==1)
                F1.update(id,num);
            else
                F1.update(id,-num);
        }
        int l=1,r=q,ans=q+1;
        while(l<=r)
        {
            int mid=(l+r)>>1;
            if(F1.prefix(mid)>a[i])
            {
                ans=mid;
                r=mid-1;
            }
            else
                l=mid+1;
        }
        if(ans<=q)
            sum[ans]+=a[i]-F1.prefix(ans-1);
        event[ans-1].push_back(i);
    }
    FenwickTree<int>F2;
    F2.init(n);
    for(int i=q;i>=1;i--)
    {
        for(auto p: event[i])
            F2.update(p,1);
        int l=Q[i-1][0],r=Q[i-1][1],k=Q[i-1][2];
        sum[i]+=1ll*k*F2.interval(l,r);
    }
    for(int i=1;i<=q;i++)
        printf("%lld\n",sum[i]);
    
    return 0;
}
```

---

### 题解 4：AT_abc426_f Clearance

- 作者：LG086（UID 1159764）
- 发布时间：2025-10-07 08:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ydugzy25

给定 $n$ 个数 $q$ 次查询，每次查询一个区间的和。考虑用线段树维护。

记 $ans$ 为区间和。根据题意，若 $a_i \ge k$，则 $ans\leftarrow ans+k$，若 $a_i<k$，则 $ans\leftarrow ans+a_i$。  
众所周知，若 $a_i-k < 0$ 则 $a_i-\max(a_i-k,0)=a_i$，否则 $a_i-\max(a_i-k,0)=k$。  
从一个例子入手，若有数列 $a=\{1,6,3,7\}$，当 $k=5$ 对整个数列进行查询，则可以得到新的数列 $b=\{0,1,0,2\}$，答案就是 $1+5+3+5=14$。我们发现若直接对区间每个数 $-k$，则可以得到数列 $c=\{-4,1,-2,2\}$，对数列每个数和 $0$ 取最大值才可以得到数列 $b$。  
所以我们可以先查询区间和，记作 $v_1$。然后给区间每个数减去 $k$，得到新的 $a_i$，并把区间每个数修改为 $\max(0,a_i)$。记修改后的区间和为 $v_2$。那么本次查询的答案就是 $v_1-v_2$。

---

### 题解 5：题解

- 作者：timmark（UID 566935）
- 发布时间：2025-10-05 21:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zms1bg9d

# ABC426F 题解

典中典之 picks loves segment tree。

称 $k_i\ge a_j(l_i\le j\le r_i,a_j\neq0)$ 为脱销，发现每个 $a_i$ 至多脱销一次。考虑用线段树维护区间的最小值和最小值的位置，每次区间减去 $k_i$，若区间最小值 $<0$ 说明脱销，那么在把最小值的位置加无穷大后在树状数组上记录并重复这一过程，注意到处理当前刚脱销的商品和序列中已脱销的商品的贡献是容易的。

时间复杂度 $O(n \log_2 n)$。

具体看代码。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=3e5+5,inf=(1ll << 60);
int n,a[maxn],q,l,r,k,g[4*maxn],c[maxn],ret;
pair <int,int> f[4*maxn],tmp;//first 为最小值，second 为位置
int lowbit(int x){return (x & (-x));}
void add(int x,int y){for(int i=x;i<=n;i+=lowbit(i)) c[i]+=y;}
int sum(int x){
	int ret=0;
	for(;x;x-=lowbit(x)) ret+=c[x];
	return ret;
}void maketag(int k,int z){g[k]+=z,f[k].first+=z;}
void pushdown(int k){
	g[2*k]+=g[k],g[2*k+1]+=g[k];
	f[2*k].first+=g[k],f[2*k+1].first+=g[k];
	g[k]=0;
}void build(int k,int l,int r){
	if(l==r){
		f[k]={a[l],l};
		return ;
	}int mid=(l+r)/2;
	build(2*k,l,mid);
	build(2*k+1,mid+1,r);
	f[k]=min(f[2*k],f[2*k+1]);
}void update(int k,int l,int r,int x,int y,int z){
	if(x<=l && r<=y){
		maketag(k,z);
		return ;
	}if(l>y || x>r) return ;
	int mid=(l+r)/2;
	pushdown(k);
	update(2*k,l,mid,x,y,z);
	update(2*k+1,mid+1,r,x,y,z);
	f[k]=min(f[2*k],f[2*k+1]);
}pair <int,int> query(int k,int l,int r,int x,int y){
	if(x<=l && r<=y) return f[k];
	if(l>y || x>r) return {inf,inf};
	int mid=(l+r)/2;
	pushdown(k);
	return min(query(2*k,l,mid,x,y),query(2*k+1,mid+1,r,x,y));
}signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >> n ;
	for(int i=1;i<=n;i++) cin >> a[i] ;
	build(1,1,n);
	cin >> q ;
	while(q--){
		cin >> l >> r >> k ;
		update(1,1,n,l,r,-k),ret=(r-l+1)*k-(sum(r)-sum(l-1))*k;//更新，处理 0 的贡献
		while((tmp=query(1,1,n,l,r)).first<=0){//处理脱销
			ret+=tmp.first;
			update(1,1,n,tmp.second,tmp.second,inf);//将脱销的位置置为 inf，以防重复
			add(tmp.second,1);//树状数组更新
		}cout << ret << "\n" ;
	}return 0;
}
```

---

### 题解 6：AT_abc426_f 题解

- 作者：杂技（UID 754000）
- 发布时间：2025-10-27 21:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rwmvqhxl

~~吉司机是什么（惊恐）~~

~~我怎么绿题题解都看不懂了（惊恐）~~

~~完了完了人生无望了~~

本题解适用于只学过基础线段树。毕竟绿题，不要大炮打蚊子。（虽然好像确实是 [P10639](https://www.luogu.com.cn/problem/P10639) 的部分操作）
## 题意
每一次操作，计算 $\sum_{i=l}^{r}\min(a_i,k)$，其中 $l,r,k$ 为输入数据。并且在每一次操作后，对于 $\forall i\in [l,r]$，$a_i=\max(0,a_i-k)$。

操作之间互相影响。
## 思路
这题和普通模版线段树的区别就在于对于 $a_i=0$ 的维护。

注意到一旦 $a_i$ 被某一次操作减成 $0$ 了以后，$a_i$ 就一直是 $0$ 了。转换一下这句话，也就是说 $a_i$ 从 **非 $0$** 到 **$0$** 只会有 $1$ 次操作。

换句话说，你完全可以做到当 $a_i$ 变成 $0$ 的时候暴力改掉它。（详细见代码）

线段树是肯定要的。记查询区间是 $[l,r]$，当前线段树搜到的区间是 $[tl,tr]$。如果说 $[tl,tr]\subset [l,r]$，并且在当前操作 $[tl,tr]$ 里面没有会被干到 $0$ 的，那么直接减掉加贡献。如果说有会被干到 $0$ 的，就继续搜。这个东西很明显就是可以维护一段区间的最小值，如果说最小值 $\ge k$，那么就是直接加贡献，反之继续。

如果说在某一次操作中，某个数被干到 $0$ 了。此时直接加上这个数，然后将这个数设置成 inf，那么以后的答案如果包含这个数会多加一次 $k$，搞一个统计区间和减掉就行了，加一个树状数组。

+ Q：为什么一定要设置成 inf？$0$ 不好吗？
+ A：这就是前面说的，因为非 $0$ 到 $0$ 的转化只有一步，所以可以暴力搞这个。如果只设成 $0$，那么包含这个数的区间最小值就一定是 $0$，也就要多搜很多次。

时间复杂度：因为每个数只会被改一次 $0$，所以是 $\Theta((q+n)\log n)$。因为 $q$ 与 $n$ 范围一致，所以可以认为就是 $\Theta(q\log n)$。

（可能语文有点炸裂，有问题在评论区提问，看到会私信解答。）

我觉得代码还是比较清晰的。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define pb push_back
#define mp make_pair
struct node
{
    int l, r, mn, lz;
};

node a[300030 * 4];
int n;
int b[300030];
int t;
int l, r, k;
void build(int id, int l, int r)
{
    a[id].l = l;
    a[id].r = r;
    if (l == r)
    {
        a[id].mn = b[l];
        return;
    }
    int mid = (l + r) / 2;
    build(id * 2, l, mid);
    build(id * 2 + 1, mid + 1, r);
    a[id].mn = min(a[id * 2].mn, a[id * 2 + 1].mn);
}
void pd(int x)
{
    a[x * 2].mn -= a[x].lz;
    a[x * 2 + 1].mn -= a[x].lz;
    a[x * 2].lz += a[x].lz;
    a[x * 2 + 1].lz += a[x].lz;
    a[x].lz = 0;
}
int c[300030];
int lowbit(int x)
{
    return x & (-x);
}
void change(int x, int k)
{
    while (x <= n)
    {
        c[x] += k;
        x += lowbit(x);
    }
}
int ask(int x)
{
    int re = 0;
    while (x)
    {
        re += c[x];
        x -= lowbit(x);
    }
    return re;
}// 树状数组统计一个区间内有多少个 0，因为在线段树统计答案时 0 被设置成了 LLONG_MAX，所以会多加 [l,r] 中 0 个数的 k，减掉就行。
vector<int> v;
int work(int id, int l, int r, int k)
{
    // cout << "visit " << a[id].l << " " << a[id].r << "\n";
    if (a[id].l == a[id].r && a[id].mn < k)
    {
        int tt = a[id].mn;
        a[id].mn = LLONG_MAX;
        v.pb(a[id].l);// 记一下被搞成 0 的，最后再维护
        // change(a[id].l, 1);
        return tt;
    }
    if (a[id].l >= l && a[id].r <= r && a[id].mn >= k)
    {
        a[id].lz += k;
        a[id].mn -= k;
        return (a[id].r - a[id].l + 1) * k;
    }
    pd(id);// lazytag 的维护。
    int z = 0;
    if (a[id * 2].r >= l && a[id * 2].r <= r || a[id * 2].l >= l && a[id * 2].l <= r || l >= a[id * 2].l && l <= a[id * 2].r || r >= a[id * 2].l && r <= a[id * 2].r)// 这段就是，[a[id*2].l,a[id*2].r] 这个区间与 [l,r] 有交。
        z += work(id * 2, l, r, k);
    if (a[id * 2 + 1].r <= r && a[id * 2 + 1].r >= l || a[id * 2 + 1].l >= l && a[id * 2 + 1].l <= r || l >= a[id * 2 + 1].l && l <= a[id * 2 + 1].r || r >= a[id * 2 + 1].l && r <= a[id * 2 + 1].r)
        z += work(id * 2 + 1, l, r, k);
    a[id].mn = min(a[id * 2].mn, a[id * 2 + 1].mn);
    return z;
}
main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        cin >> b[i];
    }
    build(1, 1, n);
    // cout << a[1].mn << "\n";
    cin >> t;
    while (t--)
    {
        cin >> l >> r >> k;
        v.clear();
        int z = work(1, l, r, k);
        // cout << z << " ";
        cout << z - (ask(r) - ask(l - 1)) * k << "\n";// 线段树的答案减去因为 0 多加的。
        for (auto &i : v)
        {
            change(i, 1);
            // cout << "mark " << i << "\n";
        }// 处理 0 的问题。
    }
    return 0;
}
```

---

### 题解 7：AT_abc426_f [ABC426F] Clearance 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2025-10-05 08:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3ffp80e8

# AT_abc426_f [ABC426F] Clearance 题解

[题目传送门]()。

我是奶龙这么简单我不会。

## 题意

每次操作把一段区间的每个元素 $a_i$ 变成 $\max\{0,a_i-k\}$，问这段区间与操作前的差值。

## 思路

每次用一个循环找出当前区间的最小值以及位置。

如果最小值 $<k$ 那么直接手动把这个位置设置成正无穷，表示这个位置被删了。

然后直接做就好了，即线段树维护：

1. 最小值。
2. 最小值的位置。
3. 没被删的个数。
4. 需要的懒标记之类的。

因为每个数只会被删一次，时间复杂度是 $O(q\log n)$。

## 赛后 AC 代码

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
#define int long long
int in()
{
	int k=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
	return k*f;
}
void out(int x)
{
	if(x<0)putchar('-'),x=-x;
	if(x<10)putchar(x+'0');
	else out(x/10),putchar(x%10+'0');
}
const int N=3e5+10,inf=1e18;
int a[N];
struct Seg
{
	struct node{int l,r,cnt,minn,pos,tag;}tr[N<<2];
	#define lc (x<<1)
	#define rc (x<<1|1)
	void pushup(int x)
	{
		tr[x].cnt=tr[lc].cnt+tr[rc].cnt;
		tr[x].minn=min(tr[lc].minn,tr[rc].minn);
		if(tr[lc].minn<tr[rc].minn)tr[x].pos=tr[lc].pos;
		else tr[x].pos=tr[rc].pos;
	}
	void pushdown(int x)
	{
		if(!tr[x].tag)return;
		tr[lc].minn-=tr[x].tag,tr[lc].tag+=tr[x].tag;
		tr[rc].minn-=tr[x].tag,tr[rc].tag+=tr[x].tag;
		tr[x].tag=0;
	}
	void build(int x,int l,int r)
	{
		tr[x].l=l,tr[x].r=r;
		if(l==r)return tr[x].minn=a[l],tr[x].cnt=1,tr[x].pos=l,void();
		int mid=(l+r)>>1;
		build(lc,l,mid),build(rc,mid+1,r),pushup(x);
	}
	pair<int,int>findmin(int x,int l,int r)
	{
		if(tr[x].l>r||tr[x].r<l)return {inf,-1};
		if(l<=tr[x].l&&tr[x].r<=r)return {tr[x].minn,tr[x].pos};
		pushdown(x);
		return min(findmin(lc,l,r),findmin(rc,l,r));
	}
	void del(int x,int p)
	{
		if(tr[x].l>p||tr[x].r<p)return;
		if(tr[x].l==tr[x].r)return tr[x].minn=inf,tr[x].cnt=0,void();
		pushdown(x),del(lc,p),del(rc,p),pushup(x);
	}
	void modify(int x,int l,int r,int v)
	{
		if(tr[x].l>r||tr[x].r<l)return;
		if(l<=tr[x].l&&tr[x].r<=r)return tr[x].minn-=v,tr[x].tag+=v,void();
		pushdown(x),modify(lc,l,r,v),modify(rc,l,r,v),pushup(x);
	}
	int query(int x,int l,int r)
	{
		if(tr[x].l>r||tr[x].r<l)return 0;
		if(l<=tr[x].l&&tr[x].r<=r)return tr[x].cnt;
		pushdown(x);return query(lc,l,r)+query(rc,l,r);
	}
}T;
signed main()
{
	int n=in();
	for(int i=1;i<=n;i++)a[i]=in();
	T.build(1,1,n);
	int q=in();
	while(q--)
	{
		int l=in(),r=in(),k=in(),ans=0;
		while(1)
		{
			auto p=T.findmin(1,l,r);
			if(p.first>k)break;
			ans+=p.first,T.del(1,p.second);
		}
		ans+=T.query(1,l,r)*k,T.modify(1,l,r,k);
		out(ans),putchar('\n');
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc426_f [ABC426F] Clearance

- 作者：39xiemy（UID 1292324）
- 发布时间：2025-10-07 10:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sfjj9fmb

## 题意

给定 $n$ 个正整数 $a_i$ 和 $q$ 次操作，每次操作将所有满足的 $l\le i\le r$ 的 $a_i$ 减去 $\min(a_i,k)$，并输出减去的总和。

## 思路

注意到 $a_i$ 总是在不断减少，当 $a_i=0$ 时，则这个位置不会再有任何贡献。可以想到记录下每个位置的数是否为 $0$。

那么对于每次操作，先默认此区间的所有**非 $\bm0$ 数**都不小于 $k$，然后求出区间 $l\sim r$ 的**非 $\bm0$ 最小值**，再判断此最小值是否小于 $k$，若小于 $k$，则把这个数标记为 $0$，并在答案中减去 $k-a_i$，也就是多算的部分。重复直到此最小值不小于 $k$，即可求出答案。

那么可以开一个线段树维护非 $0$ 数的数量，再开一个线段树维护区间的非 $0$ 最小值。因为每个数至多会被标记为 $0$ 一次，所以时间复杂度为 $O(q\log n+n\log n)=O(n\log n)$，$n$ 与 $q$ 同阶。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define mid (tr[n].l+tr[n].r>>1)
#define mid2 (tr2[n].l+tr2[n].r>>1)
using namespace std;
const int N=300002;
int n,a[N],q,l,r,k,ans;pair<int,int> f;
struct nod{int l,r,mn,bj,bh;}tr[N<<2];
struct nod2{int l,r,w;}tr2[N<<2];
inline void build(int n,int l,int r)
{
	tr[n].l=l,tr[n].r=r;if(l==r){tr[n].mn=a[l],tr[n].bh=l;return;}
	build(n<<1,l,mid),build(n<<1|1,mid+1,r);
	tr[n<<1].mn<tr[n<<1|1].mn?(tr[n].mn=tr[n<<1].mn,tr[n].bh=tr[n<<1].bh):(tr[n].mn=tr[n<<1|1].mn,tr[n].bh=tr[n<<1|1].bh);return;
}
inline void lazy(int n)
{
	if(tr[n].bj){
		tr[n<<1].mn-=tr[n].bj,tr[n<<1|1].mn-=tr[n].bj;
		tr[n<<1].bj+=tr[n].bj,tr[n<<1|1].bj+=tr[n].bj;
	}tr[n].bj=0;return;
}
inline void add(int n,int l,int r,int k)
{
	if(tr[n].l>=l&&tr[n].r<=r){tr[n].mn-=k,tr[n].bj+=k;return;}
	lazy(n);if(l<=mid) add(n<<1,l,r,k);
	if(r>mid) add(n<<1|1,l,r,k);
	tr[n<<1].mn<tr[n<<1|1].mn?(tr[n].mn=tr[n<<1].mn,tr[n].bh=tr[n<<1].bh):(tr[n].mn=tr[n<<1|1].mn,tr[n].bh=tr[n<<1|1].bh);return;
}
inline pair<int,int> ask(int n,int l,int r)
{
	if(tr[n].l>=l&&tr[n].r<=r) return {tr[n].mn,tr[n].bh};
	lazy(n);pair<int,int> sum={LLONG_MAX,0},t;
	if(l<=mid) sum=ask(n<<1,l,r);
	if(r>mid){
		t=ask(n<<1|1,l,r);
		if(sum.first>t.first) sum=t;
	}return sum;
}
inline void build2(int n,int l,int r)
{
	tr2[n].l=l,tr2[n].r=r;if(l==r){tr2[n].w=1;return;}
	build2(n<<1,l,mid2),build2(n<<1|1,mid2+1,r);
	tr2[n].w=tr2[n<<1].w+tr2[n<<1|1].w;return;
}
inline void add2(int n,int l)
{
	if(tr2[n].l==tr2[n].r){tr2[n].w=0;return;}
	if(l<=mid2) add2(n<<1,l);else add2(n<<1|1,l);
	tr2[n].w=tr2[n<<1].w+tr2[n<<1|1].w;return;
}
inline int ask2(int n,int l,int r)
{
	if(tr2[n].l>=l&&tr2[n].r<=r) return tr2[n].w;
	int sum=0;if(l<=mid2) sum=ask2(n<<1,l,r);
	if(r>mid2) sum+=ask2(n<<1|1,l,r);return sum;
}
signed main()
{
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	cin>>n;for(int i=1;i<=n;++i) cin>>a[i];
	build(1,1,n),build2(1,1,n),cin>>q;
	for(int i=1;i<=q;++i){//ask2返回的是区间l~r的非0数数量 
		cin>>l>>r>>k,ans=ask2(1,l,r)*k,f=ask(1,l,r);
		while(f.first<k) ans+=f.first-k,add(1,f.second,f.second,LLONG_MIN>>1),add2(1,f.second),f=ask(1,l,r);
		//如何维护非0最小值？当某个位置上的数变为0时，将此位置设为inf即可，a_i-(-inf/2)约等于inf 
		add(1,l,r,k),cout<<ans<<'\n';
	}return 0;
}
```

---

### 题解 9：题解：AT_abc426_f [ABC426F] Clearance

- 作者：_FireflyAfterflare_（UID 1251345）
- 发布时间：2025-11-20 13:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/otuvr4y3

## 前言
赛时极限 5min 左右过了。
## 思路解析
事实上这题只需要用吉司机线段树板子改不到十行就过了。  
首先扣除库存后会有负数，导致统计不准确。  
所以可以使用吉司机线段树中的 modify 操作，对于每个位置取库存和 $0$ 的最大值~~因为板子是取 $\min$ 的操作，所以偷个懒全都换成相反数~~。  
然后用操作前的和减去操作后的和就是答案~~然后你会发现这些操作吉司机线段树板子里都有，所以改了不到十行，，，~~。  
## AC CODE
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct z{
    int mx,se,bmx,w,cn,l,r;
    int l1,l2,l3,l4;
}t[5000005];
int a[1000000],n,m,op,x,y,z;
bool in(int u,int L,int R){return t[u].l>=L&&t[u].r<=R;}
bool out(int u,int L,int R){return t[u].l>R||t[u].r<L;}
void pushup(int u){
    int a=u*2,b=u*2+1;
    t[u].bmx=max(t[u*2].bmx,t[u*2+1].bmx);
    t[u].w=t[a].w+t[b].w;
    t[u].mx=max(t[a].mx,t[b].mx);
    if(t[a].mx==t[b].mx){
        t[u].se=max(t[a].se,t[b].se);
        t[u].cn=t[a].cn+t[b].cn;
        return;
    }
    if(t[b].mx>t[a].mx) swap(a,b);
    t[u].cn=t[a].cn;
    t[u].se=max(t[a].se,t[b].mx);
    return;
}
void build(int u,int L,int R){
    t[u].l=L,t[u].r=R;
    if(L==R){t[u].w=t[u].mx=t[u].bmx=a[L],t[u].se=-1e18,t[u].cn=1; return;}
    build(u*2,L,(L+R)/2);
    build(u*2+1,(L+R)/2+1,R);
    pushup(u);
    return;
}
void change(int p1,int p2,int p3,int p4,int u){
    t[u].w+=p1*t[u].cn+(t[u].r-t[u].l+1-t[u].cn)*p2;
    t[u].bmx=max(t[u].bmx,t[u].mx+p3);
    t[u].mx+=p1;
    if(t[u].se!=-1e18) t[u].se+=p2;
    t[u].l3=max(t[u].l3,t[u].l1+p3);
    t[u].l4=max(t[u].l4,t[u].l2+p4);
    t[u].l1+=p1,t[u].l2+=p2;
    return;
}
void pushdown(int u){
    int M=max(t[u*2].mx,t[u*2+1].mx);
    if(M==t[u*2].mx) change(t[u].l1,t[u].l2,t[u].l3,t[u].l4,u*2);
    else change(t[u].l2,t[u].l2,t[u].l4,t[u].l4,u*2);
    if(M==t[u*2+1].mx) change(t[u].l1,t[u].l2,t[u].l3,t[u].l4,u*2+1);
    else change(t[u].l2,t[u].l2,t[u].l4,t[u].l4,u*2+1);
    t[u].l1=t[u].l2=t[u].l3=t[u].l4=0;
    return;
}
void updata(int u,int L,int R,int k){
    if(out(u,L,R)) return;
    if(in(u,L,R)){
        t[u].w+=k*(t[u].r-t[u].l+1);
        t[u].mx+=k;
        t[u].bmx=max(t[u].mx,t[u].bmx);
        if(t[u].se!=-1e18) t[u].se+=k;
        t[u].l1+=k,t[u].l2+=k;
        t[u].l3=max(t[u].l1,t[u].l3);
        t[u].l4=max(t[u].l2,t[u].l4);
        return;
    }
    pushdown(u);
    updata(u*2,L,R,k);
    updata(u*2+1,L,R,k);
    pushup(u);
    return;
}
void modify_min(int u,int L,int R,int k){
    if(t[u].mx<=k) return;
    if(out(u,L,R)) return;
    if(in(u,L,R)&&t[u].se<k){
        t[u].w-=t[u].cn*(t[u].mx-k);
        t[u].l1-=t[u].mx-k,t[u].mx=k;
        return;
    }
    pushdown(u);
    modify_min(u*2,L,R,k);
    modify_min(u*2+1,L,R,k);
    pushup(u);
    return;
}
int query_max(int u,int L,int R){
    if(out(u,L,R)) return -1e18;
    if(in(u,L,R)) return t[u].mx;
    pushdown(u);
    return max(query_max(u*2,L,R),query_max(u*2+1,L,R));
}
int query_bmax(int u,int L,int R){
    if(out(u,L,R)) return -1e18;
    if(in(u,L,R)) return t[u].bmx;
    pushdown(u);
    return max(query_bmax(u*2,L,R),query_bmax(u*2+1,L,R));
}
int query_sum(int u,int L,int R){
    if(out(u,L,R)) return 0;
    if(in(u,L,R)) return t[u].w;
    pushdown(u);
    return query_sum(u*2,L,R)+query_sum(u*2+1,L,R);
}
signed main(){
    cin>>n;
    for(int i=1;i<=n;i++) cin>>a[i],a[i]=-a[i];
    build(1,1,n);
    cin>>m;
    for(int i=1;i<=m;i++){
        int l,r,k,sum;
        cin>>l>>r>>k;
        sum=query_sum(1,l,r);
        updata(1,l,r,k);
        modify_min(1,l,r,0);
        sum-=query_sum(1,l,r);
        cout<<-sum<<endl;
    }
    return 0;
}

---

### 题解 10：题解：AT_abc426_f [ABC426F] Clearance

- 作者：C202301（UID 975726）
- 发布时间：2025-11-16 21:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4lhyd3lw

## 题意简述
维护两个操作：

- 将 $x \in [l,r]$，$A_x=\min(A_x-k,0)$。
- 求 $\sum_{i=l}^r A_i$。

## 思路讲解
### 我会暴力！
直接暴力操作，最快 $O(q)$ 最劣 $O(qn)$，无法通过。
### 我会树套树！
发现 $\min(A_i-k,0)$ 我们虽然无法直接通过懒标记操作，但是我们只要再套上一个值域树状数组就可以轻松维护。

时间复杂度 $O(q \log^2 n)$，但无法解决这道题。问题有两点：

- 难写。
- 空间爆炸开不下。
### 我会吉司机线段树！
发现就是吉司机线段树能维护的子集。

直接复制板子即可。时间复杂度 $O(q \log^2 n)$。
### 我会线段树！
来到正题。

注意到直接打标记我们接受不了，那我们考虑递归子树处理。

但这样子 TLE 是必然的，我们需要优化。

首先我们发现如果一个区间最小值 $-k$ 都符合要求我们就不用递归子树了，然后我们发现如果一个区间都是 $0$ 我们也不用管它了。

所以我们记录区间和，区间 $\min$（不算 $0$），区间有效值个数。时间复杂度为 $O((n + q) \log n)$。

证明：除去普通操作产生的时间复杂度 $O(q \log n)$ 外，每一个数最多因为他递归 $O(\log n)$ 一次，（每次递归一定会销毁掉一个减至 $0$ 的数）因此时间复杂度为 $O((n + q) \log n)$。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
int n, q;
using ll = __int128; // 为了方便开了 int128
constexpr int siz = 1200012;
constexpr ll Inf = 1e16;
ll a[siz], L, R, k;
ll ls[siz], rs[siz], tg[siz], vl[siz], Min[siz], Liv[siz];
ll rd() { // 快读
  ll x = 0, f = 1;
  char ch = getchar();
  while(ch < '0' || ch > '9') {
    if(ch == '-') f = -1;
    ch = getchar();
  }
  while(ch >= '0' && ch <= '9') {
    x = x * 10 + (ch ^ 48);
    ch = getchar();
  }
  return (f == 1 ? x : -x);
} 
void wt(ll x) { // 快写
  if(x >= 10) wt(x / 10);
  putchar(x % 10 + '0');
}
void Build(ll x, ll l, ll r) { //建树
  ls[x] = x * 2, rs[x] = x * 2 + 1;
  tg[x] = 0, Liv[x] = r - l + 1;
  if(l == r) {
    vl[x] = Min[x] = a[l];
    return;
  } 
  ll mid = (l + r) >> 1;
  Build(x * 2, l, mid), Build(x * 2 + 1, mid + 1, r);
  Min[x] = min(Min[ls[x]], Min[rs[x]]);
  vl[x] = vl[ls[x]] + vl[rs[x]];
}
void Tag(ll rt, ll l, ll r, ll ct) { // 懒标记
  vl[rt] -= Liv[rt] * ct;
  Min[rt] -= ct;
  tg[rt] += ct;
}
void pushdown(ll rt, ll l, ll r) { // 下传标记
  ll mid = (l + r) >> 1;
  Tag(ls[rt], l, mid, tg[rt]);
  Tag(rs[rt], mid + 1, r, tg[rt]);
  tg[rt] = 0;
}
void pushup(ll rt) { // 上传更新
  vl[rt] = vl[ls[rt]] + vl[rs[rt]];
  Min[rt] = min(Min[ls[rt]], Min[rs[rt]]);
  Liv[rt] = Liv[ls[rt]] + Liv[rs[rt]];
}
void Modify(ll rt, ll x, ll y, ll l, ll r, ll ct) { // 修改
  if(Liv[rt] == 0) return; // 空节点回溯
  if(l == r) { // 递归到子节点直接修改
    Min[rt] = max(Min[rt] - ct, (ll)0);
    if(Min[rt] == 0) {
      --Liv[rt], vl[rt] = 0;
      Min[rt] = Inf; // 空节点不要让 min=0
    } else vl[rt] -= ct;
    return;
	}
  ll mid = l + r >> 1;
  pushdown(rt, l, r);
  if(x <= l && r <= y) {
    if(Min[rt] <= ct) { // 如果产生 0 暴力递归
      Modify(ls[rt], x, y, l, mid, ct);
      Modify(rs[rt], x, y, mid + 1, r, ct);
      pushup(rt);
    } else {
      Tag(rt, l, r, ct); // 否则直接打标记
    }
    return;
  }
  if(x <= mid) Modify(ls[rt], x, y, l, mid, ct);
  if(mid < y) Modify(rs[rt], x, y, mid + 1, r, ct);
  pushup(rt);
}
ll Query(ll rt, ll x, ll y, ll l, ll r) { //求和
  if(x <= l && r <= y) return vl[rt];
  ll mid = l + r >> 1, ans = 0;
  pushdown(rt, l, r);
  if(x <= mid) ans += Query(ls[rt], x, y, l, mid);
  if(mid < y) ans += Query(rs[rt], x, y, mid + 1, r);
  return ans;
}
int main() {
  n = rd();
  for(int i = 1; i <= n; ++i) a[i] = rd();
  q = rd();
  Build(1, 1, n); 
  while(q--) {
    L = rd(), R = rd(), k = rd();
    ll x = Query(1, L, R, 1, n), y;
    Modify(1, L, R, 1, n, k);
    y = Query(1, L, R, 1, n);
    wt(x - y); //修改前修改后相减即为答案
    putchar('\n');
  }
  return 0;
} 
```
## 注意点
如果你一直 TLE，那么请你注意：

- 空的节点不要递归，要跳过。
- 最小值一定是**不算** $0$ 的，如果算了复杂度会退化到 $O(nq)$。

---

### 题解 11：abc426f题解

- 作者：liuziqin（UID 631550）
- 发布时间：2025-10-07 14:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y6exhkmc

简单题，比 e 好写多了。

## 思路

考虑将操作拆为对每个数进行 $\max(a_i,x)$ 操作后再全局减去一个 $x$，答案即为操作前和操作后序列的差。

当看到这个操作时，如果说你学过[吉司机线段树](https://www.luogu.com.cn/problem/P10639)就会发现这题只需要将那题的板子拷过来就能 AC 了。

巨长无比的代码~~但思考难度为 0~~。

```c++
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=500005;
const int INF=1e15;
int a[N];
struct segtree{
	int mx[N<<2],mx_sec[N<<2],mn[N<<2],mn_sec[N<<2],mx_cnt[N<<2],mn_cnt[N<<2];
	int sum[N<<2],si[N<<2],lazy_add[N<<2],lazy_max[N<<2],lazy_min[N<<2];
	void pushup(int p){
//		mx_cnt[p]=mn_cnt[p]=0;
		sum[p]=sum[p*2]+sum[p*2+1];
		si[p]=si[p*2]+si[p*2+1];
		if(mx[p*2]==mx[p*2+1]){
			mx[p]=mx[p*2];
			mx_sec[p]=max(mx_sec[p*2],mx_sec[p*2+1]);
			mx_cnt[p]=mx_cnt[p*2]+mx_cnt[p*2+1];
		}
		else if(mx[p*2]>mx[p*2+1]){
			mx[p]=mx[p*2];
			mx_cnt[p]=mx_cnt[p*2];
			mx_sec[p]=max(mx[p*2+1],mx_sec[p*2]);
		}
		else {
			mx[p]=mx[p*2+1];
			mx_sec[p]=max(mx[p*2],mx_sec[p*2+1]);
			mx_cnt[p]=mx_cnt[p*2+1];
		}//mx
		if(mn[p*2]==mn[p*2+1]){
			mn[p]=mn[p*2];
			mn_sec[p]=min(mn_sec[p*2],mn_sec[p*2+1]);
			mn_cnt[p]=mn_cnt[p*2]+mn_cnt[p*2+1];
		}
		else if(mn[p*2]<mn[p*2+1]){
			mn[p]=mn[p*2];
			mn_sec[p]=min(mn_sec[p*2],mn[p*2+1]);
			mn_cnt[p]=mn_cnt[p*2];
		}
		else {
			mn[p]=mn[p*2+1];
			mn_sec[p]=min(mn_sec[p*2+1],mn[p*2]);
			mn_cnt[p]=mn_cnt[p*2+1];
		}//mn
	}
	void a_lazy_add(int p,int v){
		lazy_add[p]+=v;
		sum[p]+=v*si[p];
		mx[p]+=v;
		mn[p]+=v;
		if(mx_sec[p]!=-INF)mx_sec[p]+=v;
		if(mn_sec[p]!=INF)mn_sec[p]+=v;
		if(lazy_max[p]!=-INF)lazy_max[p]+=v;
		if(lazy_min[p]!=INF)lazy_min[p]+=v;
	}
	void a_lazy_max(int p,int v){
		if(mn[p]>v)return ;
		sum[p]+=(v-mn[p])*mn_cnt[p];
		if(mx_sec[p]==mn[p])mx_sec[p]=v;
		if(mx[p]==mn[p])mx[p]=v;
		if(lazy_min[p]<v)lazy_min[p]=v;
		mn[p]=lazy_max[p]=v;
	}
	void a_lazy_min(int p,int v){
		if(mx[p]<=v)return ;
		sum[p]+=(v-mx[p])*mx_cnt[p];
		if(mn_sec[p]==mx[p])mn_sec[p]=v;
		if(mn[p]==mx[p])mn[p]=v;
		if(lazy_max[p]>v)lazy_max[p]=v;
		mx[p]=lazy_min[p]=v;
	}
	void push_down_add(int p){
		if(lazy_add[p]==0)return ;
		a_lazy_add(p*2,lazy_add[p]);
		a_lazy_add(p*2+1,lazy_add[p]);
		lazy_add[p]=0;
	}
	void push_down_max(int p){
		if(lazy_max[p]==-INF)return ;
		a_lazy_max(p*2,lazy_max[p]);
		a_lazy_max(p*2+1,lazy_max[p]);
		lazy_max[p]=-INF;
	}
	void push_down_min(int p){
		if(lazy_min[p]==INF)return ;
		a_lazy_min(p*2,lazy_min[p]);
		a_lazy_min(p*2+1,lazy_min[p]);
		lazy_min[p]=INF;
	}
	void push_down(int p){
		push_down_add(p);
		push_down_min(p);
		push_down_max(p);
	}
	void add_sum(int p,int l,int r,int x,int y,int v){
		if(l>=x&&r<=y){
			a_lazy_add(p,v);
			return ;
		}
		int mid=(l+r)>>1;
		push_down(p);
		if(mid>=x)add_sum(p*2,l,mid,x,y,v);
		if(mid<y)add_sum(p*2+1,mid+1,r,x,y,v);
		pushup(p);
	}
	void build(int p,int l,int r){
		lazy_max[p]=-INF;
		lazy_min[p]=INF;
		if(l==r){
			mx[p]=mn[p]=sum[p]=a[l];
			mx_sec[p]=-INF;
			mn_sec[p]=INF;
			mx_cnt[p]=mn_cnt[p]=1;
			si[p]=1;
			return ;
		}
		int mid=(l+r)>>1;
		build(p*2,l,mid);
		build(p*2+1,mid+1,r);
		pushup(p);
	}
	void add_max(int p,int l,int r,int x,int y,int v){
		if(mn[p]>=v)return ;
		if(l>=x&&r<=y&&mn_sec[p]>v){
			a_lazy_max(p,v);
			return ;
		}
		push_down(p);
		int mid=(l+r)>>1;
		if(mid>=x)add_max(p*2,l,mid,x,y,v);
		if(mid<y)add_max(p*2+1,mid+1,r,x,y,v);
		pushup(p);
	}
	void add_min(int p,int l,int r,int x,int y,int v){
		if(mx[p]<=v)return ;
		if(l>=x&&r<=y&&mx_sec[p]<v){
			a_lazy_min(p,v);
			return ;
		}
		int mid=(l+r)>>1;
		push_down(p);
		if(mid>=x)add_min(p*2,l,mid,x,y,v);
		if(mid<y)add_min(p*2+1,mid+1,r,x,y,v);
		pushup(p);
	}
	int query_sum(int p,int l,int r,int x,int y){
		if(l>=x&&r<=y)return sum[p];
		int mid=(l+r)>>1,ans=0;
		push_down(p);
		if(mid>=x)ans+=query_sum(p*2,l,mid,x,y);
		if(mid<y)ans+=query_sum(p*2+1,mid+1,r,x,y);
		return ans;
	}
	int query_mx(int p,int l,int r,int x,int y){
		if(l>=x&&r<=y)return mx[p];
		int mid=(l+r)>>1,ans=-INF;
		push_down(p);
		if(mid>=x)ans=max(ans,query_mx(p*2,l,mid,x,y));
		if(mid<y)ans=max(ans,query_mx(p*2+1,mid+1,r,x,y));
		return ans;
	}
	int query_mn(int p,int l,int r,int x,int y){
		if(l>=x&&r<=y)return mn[p];
		int mid=(l+r)>>1,ans=INF;
		push_down(p);
		if(mid>=x)ans=min(ans,query_mn(p*2,l,mid,x,y));
		if(mid<y)ans=min(ans,query_mn(p*2+1,mid+1,r,x,y));
		return ans;
	}
}st;
signed main(){
	int n,q;
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i];
	st.build(1,1,n);
	cin>>q;
	while(q--){
		int l,r,x;
		cin>>l>>r>>x;
		int sum1=st.query_sum(1,1,n,l,r);
		st.add_max(1,1,n,l,r,x);
		st.add_sum(1,1,n,l,r,-x);
		cout<<sum1-st.query_sum(1,1,n,l,r)<<"\n";
	}
}
```

---

### 题解 12：题解-ABC426F

- 作者：MZMTab（UID 1046687）
- 发布时间：2025-10-05 20:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u3x1vuwr

## 前言

这是一篇数据结构学傻了的题解。  
做法：吉司机线段树，强烈推荐吉如一老师的论文[《区间最值操作与历史信息查询》](http://www.doc88.com/p-6744902151779.html)和[他在 Codeforces 上的介绍](https://codeforces.com/blog/entry/57319)。  
没有做过可以看看 [HDU-5306 Gorgeous Sequence](https://acm.hdu.edu.cn/showproblem.php?pid=5306)和 [P6242 【模板】线段树 3（区间最值操作、区间历史最值）](https://www.luogu.com.cn/problem/P6242)。

## 做法
先不考虑买完某件物品的情况，那么相当于一个区间减。  
容易发现会将某些物体的数量减为负数，再对区间所有数经行区间最值操作（$a_i=\max(a_i,0)$）即可，记录一下给最小值加上数的总和，即最值操作时区间和的增量（记为 $\Delta$）。  
答案即为 $(r-l+1) \times k_i - \Delta$。  
由论文中的例二可知时间复杂度为 $O(n \log^2 n)$，但实际跑得飞快。

## 代码
先给出 [AC 记录](https://atcoder.jp/contests/abc426/submissions/69884445)。
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll =long long ;
using pii=pair<int,int> ;
template<typename tp> inline void cmin(tp &a,tp b){(b<a)&&(a=b);}
template<typename tp> inline void cmax(tp &a,tp b){(b>a)&&(a=b);}
template<typename tp> inline tp pmin(tp a,tp b){return a<b?a:b;}
template<typename tp> inline tp pmax(tp a,tp b){return a>b?a:b;}
bool _a;
const int N=3e5+10;
struct node{
    ll mn,sum,smn,tag1,tag2;
    int cnt,len;
}tr[N<<2];
ll a[N];
int n;
#define lc (p<<1)
#define rc (p<<1|1)
void modi(int p,int f){
    tr[p].smn+=tr[f].tag1;
    tr[p].tag1+=tr[f].tag1;
    if(tr[f].mn-tr[f].tag2==tr[p].mn){
        tr[p].mn+=tr[f].tag2;
        tr[p].tag2+=tr[f].tag2;
        tr[p].sum+=(tr[p].len-tr[p].cnt)*tr[f].tag1+tr[p].cnt*tr[f].tag2;
    }else{
        tr[p].mn+=tr[f].tag1;
        tr[p].tag2+=tr[f].tag1;
        tr[p].smn+=tr[p].len*tr[f].tag1;
    }
}
void push_down(int p){
    modi(lc,p);
    modi(rc,p);
    tr[p].tag1=0;
    tr[p].tag2=0;
}
void push_up(int p){
    tr[p].mn=pmin(tr[lc].mn,tr[rc].mn);
    tr[p].cnt=(tr[lc].mn==tr[p].mn)*tr[lc].cnt+(tr[rc].mn==tr[p].mn)*tr[rc].cnt;
    tr[p].smn=pmin((tr[lc].mn!=tr[p].mn)?tr[lc].mn:tr[lc].smn,(tr[rc].mn!=tr[p].mn)?tr[rc].mn:tr[rc].smn);
    tr[p].len=tr[lc].len+tr[rc].len;
    tr[p].sum=tr[lc].sum+tr[rc].sum;
}
void build(int p,int pl,int pr){
    if(pl==pr){
        tr[p]={a[pl],a[pl],(ll)1e18,0,0,1,1};
        return ;
    }
    int mid=(pl+pr)>>1;
    build(lc,pl,mid);
    build(rc,mid+1,pr);
    push_up(p);
}
void upd(int p,int pl,int pr,int l,int r,ll t){
    if(l<=pl&&pr<=r){
        tr[p].tag1+=t;
        tr[p].tag2+=t;
        tr[p].smn+=t;
        tr[p].mn+=t;
        tr[p].sum+=t*tr[p].len;
        return ;
    }
    int mid=(pl+pr)>>1;
    push_down(p);
    if(l<=mid) upd(lc,pl,mid,l,r,t);
    if(r>mid) upd(rc,mid+1,pr,l,r,t);
    push_up(p);
}
ll upd(int p,int pl,int pr,int l,int r){
    if(tr[p].mn>=0){
        return 0;
    }
    if(l<=pl&&pr<=r&&tr[p].smn>0){
        tr[p].tag2+=-tr[p].mn;
        ll t=-tr[p].cnt*tr[p].mn;
        tr[p].sum+=t;
        tr[p].mn=0;
        return t;
    }
    int mid=(pl+pr)>>1;
    push_down(p);
    ll res=0;
    if(l<=mid) res+=upd(lc,pl,mid,l,r);
    if(r>mid) res+=upd(rc,mid+1,pr,l,r);
    push_up(p);
    return res;
}
bool _b;
int main(){
    cin.tie(0)->sync_with_stdio(0);
    cerr<<double(&_a-&_b)/1024.0/1024.0<<endl;
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    int q;
    cin>>q;
    build(1,1,n);
    for(int i=1;i<=q;i++){
        int l,r;
        ll k;
        cin>>l>>r>>k;
        upd(1,1,n,l,r,-k);
        ll res=(r-l+1)*k-upd(1,1,n,l,r);
        printf("%lld\n",res);
    }
    return 0;
}
```

---

