# AT_arc231_c [ARC231C] One Sky, Many Stars

- 难度：提高+/省选−（difficulty=5）
- 标签：分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc231_c

## 题目描述

对于长度为 $N$ 的非负整数序列 $x=(x_1,x_2,\cdots,x_N)$、$d=(d_1,d_2,\cdots,d_N)$，考虑如下问题 **观星**。这里，$x_1 < x_2 < \cdots < x_N$。

> **观星**
> 数轴上有 $N$ 个人，编号为 $1$ 到 $N$。第 $i$ 个人位于坐标 $x_i$。此外，数轴上有一颗或多颗星星，可以将它们视为点。
> 关于星星的排列，第 $i$ 个人作证说：“离我最近的星星到我的距离为 $d_i$。” 距离该人最近的星星可能有多颗。
> 判断是否存在一种星星的排列方式，使得它与这 $N$ 个人的证词都不矛盾；若存在输出 `Yes`，否则输出 `No`。

给定长度为 $N$ 的非负整数序列 $A=(A_1,A_2,\cdots,A_N)$、$B=(B_1,B_2,\cdots,B_N)$。这里 $A_1 < A_2 < \cdots < A_N$。处理 $Q$ 个查询。第 $j$ 个查询（$1 \leq j \leq Q$）如下：

- 给定一个 $1$ 到 $N$ 之间的整数 $P_j$ 和非负整数 $S_j$。将 $B_{P_j}$ 改为 $S_j$。然后以 $x,d$ 分别为 $A,B$ 解决 **观星**。$B_{P_j}$ 的修改会延续到之后的查询。

每个输入文件包含 $T$ 组测试数据。

## 输入格式

输入从标准输入给出，格式如下。这里 $\mathrm{case}_i$（$1 \leq i \leq T$）表示第 $i$ 组测试数据。

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$


每组测试数据格式如下：

> $N$  
> $A_1$  $A_2$  $\cdots$  $A_N$  
> $B_1$  $B_2$  $\cdots$  $B_N$  
> $Q$  
> $P_1$  $S_1$  
> $P_2$  $S_2$  
> $\vdots$  
> $P_Q$  $S_Q$

## 输出格式

按 $\mathrm{case}_1,\mathrm{case}_2,\cdots,\mathrm{case}_T$ 的顺序输出答案。对于每组测试数据，输出第 $1,2,\cdots,Q$ 个查询的 **观星** 答案，用换行分隔。

## 样例

### 样例输入 #1

```text
2
3
2 4 8
3 1 0
2
2 3
1 7
1
0
0
1
1 1
```

### 样例输出 #1

```text
Yes
No
Yes
```

## 提示

### 样例解释 1

对于第一个测试用例，每个查询如下。

- 第一次查询修改后，$A=(2,4,8)$，$B=(3,3,0)$。以 $x,d$ 分别为 $A,B$ 进行 **观星** 的答案是 `Yes`。例如，如果星星位于坐标 $-1,7,8$，如下图所示，则条件满足。
- 第二次查询修改后，$A=(2,4,8)$，$B=(7,3,0)$。答案是 `No`。因为可以证明不存在满足条件的星星排列。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_arc231_c/472d3c29a79a827c906eb3c0e306aa89017e13409663f1b04f5a7487721034d2.png)

### 数据范围

- $1 \leq T \leq 10$
- $1 \leq N \leq 150\,000$
- $0 \leq A_1 < A_2 < \cdots < A_N \leq 10^9$
- $0 \leq B_i \leq 10^9$（$1 \leq i \leq N$）
- $1 \leq Q \leq 150\,000$
- $1 \leq P_j \leq N$（$1 \leq j \leq Q$）
- $0 \leq S_j \leq 10^9$（$1 \leq j \leq Q$）
- 所有测试用例的 $N$ 之和不超过 $200\,000$。
- 所有测试用例的 $Q$ 之和不超过 $200\,000$。
- 所有输入值均为整数。

翻译由 DeepSeek 提供。

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT_arc231_c [ARC231C] One Sky, Many Stars

- 作者：sword7level（UID 907430）
- 发布时间：2026-11-05 16:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4i6b3gdq

### 题意：
星星和人都在一个数轴上，第 $i$ 个人给定一个 $x_i$ 表示第 $i$ 个人的位置，还有一个 $d_i$ 表示离第 $i$ 个人最近星星的距离为 $d_i$，有 $t$ 此修改每次只会修改 $d$，对于每次修改求出是否存在合法情况。
### 题目分析：
首先我们不难发现离 $x_i$ 最近的星星的距离为 $d_i$ 实际上就是说在区间 $[x_i-d_i+1,x_i+d_i-1]$ 没有星星，且在 $x_i-d_i$ 和 $x_i+d_i$ 两点中至少有一个点有星星。那么判断合法的充要条件即为每一个人的两个可放星星的位置不被其他区间完全包含。由于如果一个区间不包含相邻的点，一定不会包含更远的位置，我们只需要判断所有相邻的位置即可判定合法性。每次修改也只会影响相邻的位置修改判定即可。
### 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int N=2e5+10,INF=2e9;
inline ll read(){
	ll w=0,f=1;
	char ch=getchar();
	while(ch<'0' || '9'<ch){
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while('0'<=ch && ch<='9'){
		w=(w<<3)+(w<<1)+(ch^48);
		ch=getchar();
	}
	return w*f;
}
inline void write(ll x){
	if(x<0){
		putchar('-');
		x=-x;
	} 
	if(x>=10) write(x/10);
	putchar('0'+x%10);
}
int t,n,x[N],d[N];
int pos,k,q;
struct node{
    int l,r;
}star[N];
inline bool check(int i){
    bool ok1=1,ok2=1;
    if(star[i-1].l<=x[i]-d[i] && x[i]-d[i]<=star[i-1].r) ok1=0;
    if(star[i-1].l<=x[i]+d[i] && x[i]+d[i]<=star[i-1].r) ok2=0;
    if(star[i+1].l<=x[i]-d[i] && x[i]-d[i]<=star[i+1].r) ok1=0;
    if(star[i+1].l<=x[i]+d[i] && x[i]+d[i]<=star[i+1].r) ok2=0;
    return max(ok1,ok2);
}
signed main(){
    cin.tie(0);cout.tie(0);
    t=read();
    while(t--){
        n=read();
        for(int i=1;i<=n;i++) x[i]=read();
        x[0]=-2e9,x[n+1]=2e9;
        star[0]={x[0],x[0]};
        star[n+1]={x[n+1],x[n+1]};
        for(int i=1;i<=n;i++){
            d[i]=read();
            star[i]={x[i]-d[i]+1,x[i]+d[i]-1};
        } 
        int cnt=0;
        for(int i=1;i<=n;i++) cnt+=check(i);
        q=read();
        while(q--){
            pos=read();k=read();
            int cnt1=0,cnt2=0;
            for(int i=max(1,pos-1);i<=min(n,pos+1);i++) cnt1+=check(i);
            d[pos]=k;star[pos]={x[pos]-d[pos]+1,x[pos]+d[pos]-1};
            for(int i=max(1,pos-1);i<=min(n,pos+1);i++) cnt2+=check(i);
            cnt=cnt-cnt1+cnt2;
            if(cnt==n) cout<<"Yes\n";
            else cout<<"No\n";
        }
    }
    return 0;
}
```

---

### 题解 2：题解：AT_arc231_c [ARC231C] One Sky, Many Stars

- 作者：Iruka_Okazaki（UID 507374）
- 发布时间：2026-10-13 15:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gsvhwzw6

首先把所有点看成 $[a_i-b_i,a_i+b_i]$ 这个区间，然后要求就是对于所有的区间的左端点和右端点一定存在一个没有被覆盖。

这个时候我们发现 $A$ 是已经排好序了的，所以对于一个 $i$ 我们判断其是否有合法的选取方案只需要看 $[a_i-b_i,a_i+b_i]$ 和 $[a_{i-1}-b_{i-1},a_{i-1}+b_{i-1}]$ 的关系以及 $[a_i-b_i,a_i+b_i]$ 和 $[a_{i+1}-b_{i+1},a_{i+1}+b_{i+1}]$ 的关系来判断能否取到两个端点中的任意一个即可。

注意如果存在两个区间为包含关系则一定不行。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int maxn = 1.5e5 + 10;
const int inf = 1e17;
int a[maxn],b[maxn],n;
bool check(int pos)
{
    int okl = 1,okr = 1;
    if(a[pos - 1] - b[pos - 1] + 1 <= a[pos] - b[pos] && a[pos] - b[pos] <= a[pos - 1] + b[pos - 1] - 1)okl = 0;
    if(a[pos - 1] - b[pos - 1] + 1 <= a[pos] + b[pos] && a[pos] + b[pos] <= a[pos - 1] + b[pos - 1] - 1)okr = 0;
    if(a[pos + 1] - b[pos + 1] + 1 <= a[pos] - b[pos] && a[pos] - b[pos] <= a[pos + 1] + b[pos + 1] - 1)okl = 0;
    if(a[pos + 1] - b[pos + 1] + 1 <= a[pos] + b[pos] && a[pos] + b[pos] <= a[pos + 1] + b[pos + 1] - 1)okr = 0;
    return max(okl,okr);
}
void solve()
{
    cin >> n;
    for(int i = 1;i <= n;i++)cin >> a[i];
    for(int i = 1;i <= n;i++)cin >> b[i];
    a[0] = -inf;a[n + 1] = inf;int cnt = 0;
    for(int i = 1;i <= n;i++)cnt += check(i);
    int q;cin >> q;
    while(q--)
    {
        int p,s;cin >> p >> s;
        for(int j = max(1ll,p - 1);j <= min(n,p + 1);j++)cnt -= check(j);
        b[p] = s;
        for(int j = max(1ll,p - 1);j <= min(n,p + 1);j++)cnt += check(j);
        cout << (cnt == n ? "Yes\n" : "No\n");
    }
}
signed main(){int T;cin >> T;while(T--)solve();}
```

---

### 题解 3：题解：AT_arc231_c [ARC231C] One Sky, Many Stars

- 作者：LMJOlivia_uu（UID 883092）
- 发布时间：2026-10-13 15:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wzy8mba5

这人神了一个人均 1kb 的代码这人写了 5kb ，调了一万年，浪费巨量时间。卑劣的单老哥做法，看了一下官解好像并非一样总之是一个在线做法。

令 $L_i = A_i - B_i$ 和 $R_i = A_i + B_i$ 分别为第 $i$ 个人左侧和右侧的候选星位置。  要使所有 $N$ 个人的证词同时成立，需要满足：

- $L_1 \le L_2 \le \dots \le L_N$ ；
- $R_1 \le R_2 \le \dots \le R_N$ 。

因此不存在 $i$ 的两个候选位置 $L_i$ 和 $R_i$ 都被 $j$ 的开区间 $(L_j, R_j)$ 覆盖。

当 $L$ 和 $R$ 排序后，$L$ 和 $R$ 中的相等值形成连续块，对于一个 $L$ 块，只需判断左侧前一个 $R$ 是否超过该块的 $L$ ；对于一个 $R$ 块，只需判断右侧后一个 $L$ 是否小于该块的 $R$ 。

考虑用线段树维护，记录 $L_i$ 或/和 $R_i$ 被覆盖的情况 $cnt[0/1][0/1]$ 。对于每个查询 $B_p = S$ ，只有 $p$ 相邻的 $O(1)$ 个块会受到影响，直接用 `set` 维护边界情况，并在线段树上修改状态。每次查询 $O(\log N)$ 。

[Submission #79779538 - AtCoder Regular Contest 231](https://atcoder.jp/contests/arc231/submissions/79779538)

---

### 题解 4：题解：AT_arc231_c [ARC231C] One Sky, Many Stars

- 作者：Falling_Finch（UID 663291）
- 发布时间：2026-10-05 14:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2zmfbe0c

我们可以把这个要求视作一个区间，$[a_i-b_i+1, a_i+b_i-1]$ 不能有星星，而 $a_i-b_i$ 和 $a_i+b_i$ 必须要有一个有星星。

为了满足条件，$a_i-b_i$ 和 $a_i+b_i$ 不能都被区间覆盖。

于是猜测是不是只要不被相邻的影响的就可以了？这是可以证明的，因为如果假设 $p$ 被 $p-2$ 覆盖了而没有被 $p-1$ 覆盖了，那么 $p-1$ 两端都被 $p-2$ 覆盖了，$p-1$ 就是不可行的，直接输出即可。

使用数组记录两端分别有没有被覆盖，以及 $Num$ 存储有多少两端都被覆盖了，只有 $Num$ 为零的时候是可行的。

每次更新，更新一下自己和相邻节点的状态就可以了。

然后我赛时没过就认为这个做法是错的，今天发现赛时过不了的代码只检查了“不超过邻居禁区的右端点”，没有检查是否到达邻居禁区的左端点。所以判断覆盖要同时检查两个端点。

#### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=3e5+9;
//也就是说在[ai-bi+1,ai+bi-1]不能有星星但是ai-bi,ai+bi都有一个要有
//不能两端都和别的靠在一起或者相交
ll n,q,a[N],b[N];
ll l[N],r[N],inflL[N],inflR[N];
bool st[N];
//influnceL/R: i的端点被影响
ll Num=0;
bool cover(ll pos,ll id){
    return id>=1&&id<=n&&l[id]<=pos&&pos<=r[id];
}
void upd(ll p){
    ll old=(inflL[p]&&inflR[p]);
    ll leftPoint=l[p]-1;
    ll rightPoint=r[p]+1;
    inflL[p]=cover(leftPoint,p-1)||cover(leftPoint,p+1);
    inflR[p]=cover(rightPoint,p-1)||cover(rightPoint,p+1);
    ll now=(inflL[p]&&inflR[p]);
    Num+=now-old;
}
void solve(){
    for(int i=1;i<=n;i++) l[i]=a[i]-b[i]+1,r[i]=a[i]+b[i]-1;
    for(int i=1;i<=n;i++) st[i]=(b[i]!=0);
    for(int i=1;i<=n;i++) inflL[i]=inflR[i]=0;
    Num=0;
    for(int p=1;p<=n;p++) upd(p);
    cin>>q;
    while(q--){
        ll p,s;cin>>p>>s;
        b[p]=s;
        l[p]=a[p]-b[p]+1;
        r[p]=a[p]+b[p]-1;
        st[p]=(b[p]!=0);
        upd(p);
        if(p>1) upd(p-1);
        if(p<n) upd(p+1);
        if(Num==0) cout<<"Yes\n";
        else cout<<"No\n";
    }
}
void clear(){
    Num=0;
    for(int i=1;i<=n;i++)
        a[i]=b[i]=inflL[i]=inflR[i]=l[i]=r[i]=st[i]=0;
}
int main(){
    int T;cin>>T;
    while(T--){
        cin>>n;
        for(int i=1;i<=n;i++) cin>>a[i];
        for(int i=1;i<=n;i++) cin>>b[i];
        solve();
        clear();
    }
    return 0;
}
```

---

### 题解 5：题解：AT_arc231_c [ARC231C] One Sky, Many Stars

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-10-13 09:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hd3phxxv

相当于给定若干区间 $[l_i,r_i]$，问是否存在一个点集使得不存在任何点位于某一区间内，且对于每一区间都至少有一个点位于区间端点。

显然取全集关于所有 $(l_i,r_i)$ 并集的补集是不劣的。

于是判据就出来了：对于每个 $[l_i,r_i]$，需要满足 $l_i,r_i$ 至少有一个不被其它区间严格包含。

我们发现这个条件是极强的。具体来说你把所有区间按照左端点排序，并且假设在严格有交的区间之间连边，那么只要连续段长度达到 $3$ 就直接炸了。还有一种情况就是两个区间包含。

根据缩减状态的原理我们发现，不难维护排序后，相邻两个区间是否存在严格包含关系；相邻三个区间是否串在一起。只要这 $O(n)$ 组判据有其一满足，就无解。

用 $\rm multiset$ 维护，相邻关系用前驱后继做即可。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;

//充要条件：每条线段的两个端点至多有一个被盖住
//连续重叠长度不能超过 1
//不存在完全的覆盖
//用 set 维护线段

//所有线段按照右端点排序之后，我们认为只要在相邻之间的判定是合法的就算合法

#define MAXN 200005
typedef pair<int,int> pii;
#define mp make_pair

multiset< pair<int,int> > S;

int n,q,A[MAXN],B[MAXN],cont1,cont2;

//A B 是否有覆盖关系
inline bool judge2( pii A , pii B ){
	int l1 = A.first,r1 = A.second;
	int l2 = B.first,r2 = B.second;
	if( l1 < l2 && r1 > r2 ) return 1;
	if( l2 < l1 && r2 > r1 ) return 1;
	return 0;
}

//如果任意相邻三条线段都满足两端的线段没有让中间一条线段的两端被盖住，就认为合法
inline bool jsig( pii A , pii B , pii C ){
	int l1 = A.first,r1 = A.second;
	int l2 = B.first,r2 = B.second;
	int l3 = C.first,r3 = C.second;
	int covL = l1 < l2 && r1 > l2 || l3 < l2 && r3 > l2;
	int covR = l1 < r2 && r1 > r2 || l3 < r2 && r3 > r2;
	return covL && covR;
}

inline bool judge3( pii A , pii B , pii C ){
	if( jsig( A , B , C ) ) return 1;
	if( jsig( B , A , C ) ) return 1;
	if( jsig( A , C , B ) ) return 1;
	return 0;
}

inline void Erase( pii p ){
	set<pii>::iterator it = S.lower_bound( p ),it2 = it,it3 = it,it4 = it,it5 = it;
	int hasp = it != S.begin(),haspp = 0,hase = 0,hasee = 0;
	if( hasp ){
		it2 --,it3 --;
		if( it2 != S.begin() ) haspp = 1,it3 --;
	}
	it4 ++;
	hase = it4 != S.end();
	if( hase ){ it5 ++; it5 ++; hasee = it5 != S.end(); }
	
	if( hasp ) cont1 -= judge2( *it , *it2 );
	if( hase ) cont1 -= judge2( *it , *it4 );
	if( hasp && hase ){
		cont1 += judge2( *it2 , *it4 );
		cont2 -= judge3( *it2 , *it , *it4 );
	}
	
	if( hasp && haspp ) cont2 -= judge3( *it , *it2 , *it3 );
	if( hase && hasee ) cont2 -= judge3( *it , *it4 , *it5 );
	if( hasp && hasee ) cont2 += judge3( *it2 , *it4 , *it5 );
	if( hase && haspp ) cont2 += judge3( *it2 , *it3 , *it4 );
	
	S.erase( it );
}

inline void Insert( pii p ){
	set<pii>::iterator it = S.lower_bound( p ),it2 = it,it3 = it,it4 = it,it5 = it;
	int hasp = it2 != S.begin(),haspp = 0,hase = 0,hasee = 0;
	if( hasp ){
		it2 --,it3 --;
		if( it2 != S.begin() ) haspp = 1,it3 --;
	}
	hase = it4 != S.end();
	if( hase ){ it5 ++; hasee = it5 != S.end(); }
	
	if( hasp && hase ) cont1 -= judge2( *it4 , *it2 );
	if( hase ) cont1 += judge2( p , *it4 );
	if( hasp ) cont1 += judge2( p , *it2 );
	
	if( hasp && hasee ) cont2 -= judge3( *it2 , *it4 , *it5 );
	if( hase && haspp ) cont2 -= judge3( *it2 , *it3 , *it4 );
	
	if( hasp && haspp ) cont2 += judge3( p , *it2 , *it3 );
	if( hase && hasee ) cont2 += judge3( p , *it4 , *it5 );
	if( hasp && hase ) cont2 += judge3( p , *it2 , *it4 );
	
	S.insert( p );
}

inline void solve(){
	scanf("%d",&n);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%d",&A[i]);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%d",&B[i]);
	for( int i = 1 ; i <= n ; i ++ ){
		Insert( mp( A[i] - B[i] , A[i] + B[i] ) );
	// cerr << cont1 << " " << cont2 << "\n";
}
	scanf("%d",&q);
	for( int i = 1 ; i <= q ; i ++ ){
		int id,to; scanf("%d%d",&id,&to);
		Erase( mp( A[id] - B[id] , A[id] + B[id] ) );
		B[id] = to;
		Insert( mp( A[id] - B[id] , A[id] + B[id] ) );
		if( !cont1 && !cont2 ) puts("Yes");
		else puts("No");
	}
	S.clear(),cont1 = cont2 = 0;
}

signed main(){
	int t; scanf("%d",&t);
	while( t -- ) solve();
	return 0;
}
```
::::

---

### 题解 6：题解：AT_arc231_c [ARC231C] One Sky, Many Stars

- 作者：f2021ljh（UID 375425）
- 发布时间：2026-10-13 15:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/muog5h47

[AtCoder Regular Contest 231 ABCDE - f2021ljh - 博客园](https://www.cnblogs.com/f2021ljh/p/23209166) 

#### [C - One Sky, Many Stars](https://atcoder.jp/contests/arc231/tasks/arc231_c) 

> 现给定长度为 $N$ 的非负整数序列 $X=(x_1,x_2,\cdots,x_N)$ 和 $D=(d_1,d_2,\cdots,d_N)$，满足 $x_1<x_2<\dots<x_N$。
>
> 请处理 $Q$ 次询问，格式如下：
>
> * 给定非负整数 $p,s$，将 $d_p$ 的值修改为 $s$。
> * 对于 $x$ 和 $d$，判断是否满足：
>   * 存在一个整数序列 $s$，使得对任意 $i$ 满足 $\min_j|x_i-s_j|=d_i$。
> * **注意：对 $d_p$ 的修改会保留并影响后续的所有询问。** 
>
> $1\le T\le10$，$1\le N,Q\le150\,000$，$0\le x_i,d_i,s\le10^9$，$1\le p\le N$。$\sum N,\sum Q\le2\cdot10^5$。保证 $X$ 严格递增。

首先考虑满足条件的序列 $x,d$ 有什么性质。

对于每一个位置 $x_i$，我们要让 $F_i=[x_i-d_i+1,x_i+d_i-1]$ 范围内不存在 $s_j$（称为**禁用区间**），并且让 $L_i=x_i-d_i,R_i=x_i+d_i$ 这两个位置中的至少一个存在 $s_j$。

如果一个位置 $x$ 不在任何禁用区间内，我们称其为**可用位置**，则序列不合法，当且仅当**存在** $i$ 使得 $L_i,R_i$ **都不是**可用位置。

这个刻画方式需要判断所有端点位置是否被某一禁用区间覆盖，然而事实上只需要考虑相邻的禁用区间即可。

**结论**：序列不合法，当且仅当存在一个位置 $i$，使得 $L_i,R_i$ 都被 $F_{i-1}$ 或 $F_{i+1}$ 覆盖。

证明：

- 首先这样一定可以排除包含的情况。画个图可以知道，如果 $F_j$ 是 $i$ 后面第一个包含 $L_i,R_i$ 的，则要么 $F_j$ 也包含了 $L_{j-1},R_{j-1}$，要么 $F_{j-1}$ 也包含了 $L_i,R_i$，一直从 $j$ 回推到 $i$ 即可证明。
- 现在考虑两两不包含的情况，此时对于任意两个区间 $F_i,F_j$（$i<j$），一定有 $L_i<L_j,R_i<R_j$。那么对于 $i$，考虑 $L_i$ 是否被包含只需要考虑 $j<i$ 的 $F_j$，考虑 $R_i$ 是否被包含只需要考虑 $j>i$ 的 $F_j$。以左侧为例，只需要考虑 $R_j$ 的最大值是否超过 $L_i$，而 $R_j$ 的最大值在 $R_{i-1}$ 取到。右侧同理。

因此，维护一个不合法 $i$ 的集合，更新 $d_p$ 时只需要考虑 $p-1,p,p+1$ 的状态（合法 / 不合法）是否改变即可。时间 $O(N+Q)$。

[Submission #79796391 - AtCoder Regular Contest 231](https://atcoder.jp/contests/arc231/submissions/79796391) 

:::success[参考代码 (C++)]
```cpp
#include <bits/stdc++.h>
#define f(i, a, b) for (int i = (a); i <= (b); ++i)
#define int ll
using namespace std;
typedef long long ll;
typedef vector<int> vi;
int constexpr INF = 0x3f3f3f3f3f3f3f3f;

void solve() {
  int n; cin >> n;
  vi x(n + 2), d(n + 2);
  f(i, 1, n) cin >> x[i];
  f(i, 1, n) cin >> d[i];
  x[0] = -INF, x[n + 1] = INF;

  auto pos_blocked = [&](int pos, int j) -> bool { // check if pos is blocked by j
    return x[j] - d[j] < pos && pos < x[j] + d[j];
  };

  auto check_person = [&](int i) -> bool { // check if person i is invalid
    if (i < 1 || i > n) return false;
    int L = x[i] - d[i], R = x[i] + d[i];
    bool Lflag = pos_blocked(L, i - 1) || pos_blocked(L, i + 1);
    bool Rflag = pos_blocked(R, i - 1) || pos_blocked(R, i + 1);
    return Lflag && Rflag;
  };

  vi is_invalid(n + 2);
  int cnt = 0; // invalid position
  f(i, 1, n) if (is_invalid[i] = check_person(i)) ++cnt;

  int q; cin >> q;
  while (q--) {
    int p, s; cin >> p >> s;
    cnt -= is_invalid[p - 1];
    cnt -= is_invalid[p];
    cnt -= is_invalid[p + 1];
    d[p] = s;
    cnt += (is_invalid[p - 1] = check_person(p - 1));
    cnt += (is_invalid[p] = check_person(p));
    cnt += (is_invalid[p + 1] = check_person(p + 1));
    cout << (cnt ? "No\n" : "Yes\n");
  }
  return;
}

signed main() {
  cin.tie(0)->sync_with_stdio(false);

  int tt = 1;
  cin >> tt;
  while (tt--) solve();

  return 0;
}
```
:::

---

