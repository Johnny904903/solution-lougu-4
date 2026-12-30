# AT_abc453_g [ABC453G] Copy Query

- 难度：省选/NOI−（difficulty=6）
- 标签：可持久化线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc453_g

## 题目描述

有 $N$ 个长为 $M$ 的序列 $A_1,A_2,\dots,A_N$。初始时，所有序列的所有元素均为 $0$。记 $A_i$ 的第 $j$ 个元素为 $A_{i,j}$。

按顺序处理 $Q$ 次操作，每次操作是以下三种之一：
- `1 X Y`：将序列 $A_X$ 用 $A_Y$ 覆盖，即对于所有 $1 \le j \le M$，将 $A_{X,j}$ 改为 $A_{Y,j}$。
- `2 X Y Z`：将 $A_{X,Y}$ 设为 $Z$。
- `3 X L R`：输出 $A_{X,L}$ 到 $A_{X,R}$ 的元素之和，即 $A_{X,L}+A_{X,L+1}+\dots+A_{X,R}$。

## 输入格式

第一行三个正整数 $N,M,Q$，含义见题面。

接下来 $Q$ 行，每行一个询问，格式见题面。

## 输出格式

对于每个操作 $3$，输出该询问的答案。如果没有操作 $3$，则输出为空。

## 样例

### 样例输入 #1

```text
4 5 10
2 2 1 2
2 2 2 7
2 2 4 8
1 1 2
2 2 3 1
1 3 2
2 3 2 10
3 1 2 4
3 2 1 4
3 3 2 2
```

### 样例输出 #1

```text
15
18
10
```

## 提示

### 样例解释

初始时有 $4$ 个长度为 $5$ 的全 $0$ 序列。
- 第 $1$ 个操作：令 $A_{2,1}=2$。此时 $A_2=(2,0,0,0,0)$。
- 第 $2$ 个操作：令 $A_{2,2}=7$。此时 $A_2=(2,7,0,0,0)$。
- 第 $3$ 个操作：令 $A_{2,4}=8$。此时 $A_2=(2,7,0,8,0)$。
- 第 $4$ 个操作：将 $A_1$ 用 $A_2$ 覆盖。此时 $A_1=(2,7,0,8,0)$。
- 第 $5$ 个操作：令 $A_{2,3}=1$。此时 $A_2=(2,7,1,8,0)$。
- 第 $6$ 个操作：将 $A_3$ 用 $A_2$ 覆盖。此时 $A_3=(2,7,1,8,0)$。
- 第 $7$ 个操作：令 $A_{3,2}=10$。此时 $A_3=(2,10,1,8,0)$。
- 第 $8$ 个操作：输出 $A_{1,2}+A_{1,3}+A_{1,4}=7+0+8=15$。
- 第 $9$ 个操作：输出 $A_{2,1}+A_{2,2}+A_{2,3}+A_{2,4}=2+7+1+8=18$。
- 第 $10$ 个操作：输出 $A_{3,2}=10$。

### 数据范围

- $1 \le N,M,Q \le 2 \times 10^5$
- 对于操作 $1$，有 $1 \le X,Y \le N$
- 对于操作 $2$，有：
    - $1 \le X \le N$
    - $1 \le Y \le M$
    - $0 \le Z \le 10^9$
- 对于操作 $3$，有：
    - $1 \le X \le N$
    - $1 \le L \le R \le M$
- 所有输入值均为整数。

## 题解（共 20 篇，已抓取 20 篇）

### 题解 1：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-04-13 11:53
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/sdvntowv

一句话题解：【模板】可持久化线段树。

---

考虑给每个位置打一个版本编号，于是修改就变成在某个确定版本上修改，查询在某个确定版本上查询。

序列覆盖，直接把版本编号打上来就好了，这样你就会访问到覆盖过来序列的版本。

于是就做完了，时间复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define eps (1e-12)
#define inf ((int)1e18)
#define lowbit(x) ((x)&(-(x)))
#define mod 998244353
#define int long long
#define N 200005
using namespace std;
inline char get_char(bool op);
inline int read();
inline void print(int x);
inline int qpow(int a,int b=mod-2);
inline int gcd(int a,int b);
int rt[N];
struct his_tr{
    int tr[(N<<5)+10];
    int ls[(N<<5)+10];
    int rs[(N<<5)+10];
    int top=0;
    int cop(int x){
        int ret=++top;
        tr[ret]=tr[x];
        ls[ret]=ls[x];
        rs[ret]=rs[x];
        return ret;
    }
    void pushup(int x,int l,int r){
        tr[x]=tr[ls[x]]+tr[rs[x]];
    }
    int build(int a[],int l,int r){
        int x=++top;
        if(l==r){
            tr[x]=a[l];
            return x;
        }
        int mid=(l+r)>>1;
        ls[x]=build(a,l,mid);
        rs[x]=build(a,mid+1,r);
        pushup(x,l,r);
        return x;
    }
    int upd(int x,int l,int r,int t,int v){
        x=cop(x);
        if(t==l&&r==t){
            tr[x]=v;
            return x;
        }
        int mid=(l+r)>>1;
        if(t<=mid)ls[x]=upd(ls[x],l,mid,t,v);
        else rs[x]=upd(rs[x],mid+1,r,t,v);
        pushup(x,l,r);
        return x;
    }
    int qry(int x,int l,int r,int L,int R){
        if(L<=l&&r<=R){
            return tr[x];
        }
        int mid=(l+r)>>1;
        int ret=0;
        if(L<=mid)ret+=qry(ls[x],l,mid,L,R);
        if(R>mid)ret+=qry(rs[x],mid+1,r,L,R);
        return ret;
    }
}tr;
int a[N];
inline void solve(){
    int n,m,q;
    cin>>n>>m>>q;
    while(q--){
        int op;
        cin>>op;
        if(op==1){
            int x,y;
            cin>>x>>y;
            a[x]=a[y];
        }else if(op==2){
            int x,y,z;
            cin>>x>>y>>z;
            a[x]=tr.upd(a[x],1,m,y,z);
        }else{
            int x,y,z;
            cin>>x>>y>>z;
            cout<<tr.qry(a[x],1,m,y,z)<<'\n';
        }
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
// ——铲除罪恶。
// ——罪恶即是敌人。

// 透过握着卡黛娜的右手，潘丽宝听着它的主张。

// ——罪恶即是剥削。
// ——罪恶即是暴力。
// ——罪恶即是侵略。
// ——罪恶即是排他。
// ——罪恶即是敌人。
```

金 perf，上大分！

---

### 题解 2：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：yedalong（UID 1237680）
- 发布时间：2026-04-13 14:00
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/xo9999pb

没学过可持久化线段树怎么办？

考虑直接构建操作树，离线过后通过深度优先搜索和回溯的方式遍历每一个操作时的状态，并完成询问的要求。并且这个更简单了，可以只是用树状数组完成维护。

:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
struct qry{int l,r,id;};
struct node{int to,pos,x;};
int n,m,q,opt,x,y,z,l,r,ans[N],tree[N],a[N],id[N];
vector<node> edge[N];
vector<qry> Q[N];
int lowbit(int x){return x&-x;}
void update(int x,int y){
	while(x<=m){
		tree[x]+=y;
		x+=lowbit(x);
	}
}
int get_sum(int x){
	int res=0;
	while(x){
		res+=tree[x];
		x-=lowbit(x);
	}
	return res;
}
void dfs(int now){
	for(auto [l,r,id]:Q[now]) ans[id]=get_sum(r)-get_sum(l-1);
	for(auto [to,pos,x]:edge[now]){
		int tmp=a[pos];
		update(pos,x-tmp);
		a[pos]=x;
		dfs(to);
		update(pos,tmp-x);
		a[pos]=tmp;
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>q;
	for(int i = 1;i<=q;i++){
		ans[i]=-1;
		cin>>opt;
		if(opt==1) cin>>x>>y,id[x]=id[y];
		if(opt==2) cin>>x>>y>>z,edge[id[x]].push_back({i,y,z}),id[x]=i;
		if(opt==3) cin>>x>>l>>r,Q[id[x]].push_back({l,r,i});
	}
	dfs(0);
	for(int i = 1;i<=q;i++)
		if(ans[i]!=-1)
			cout<<ans[i]<<'\n';
	return 0; 
}

---

### 题解 3：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：Bestart（UID 1062290）
- 发布时间：2026-04-13 13:37
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/e3v4mp9n

线段树好吃。

模板题好啊！

A<B<C<G<D<E<F。

### 题意

有 $N$ 个长度为 $M$ 的数列 $ A_1,A_2,A_3,\cdots,A_N $。所有数列的值初始全部为 $0$。

有 $Q$ 个操作，第 $i$ 个操作如下：

- 类型 $1$：把数列 $A_{X_i}$ 复制到 $A_{Y_i}$。
- 类型 $2$：把数列 $A_{X_i}$ 的第 $Y_i$ 位修改为 $Z_i$。
- 类型 $2$：求数列 $A_{X_i}$ 的第 $L_i \sim R_i$ 位的和。即 $ \displaystyle \sum_{K=L_i}^{R_i} A_{X_i,K} $。

---

数据范围：$ 1 \leq N,M,Q \leq 2 \times 10^5 $。

### 思路

注意到 $N,M$ 都很大，所以显然不能存下整个数列。

容易想到树套树，但是这里我们有更优的做法：

首先把每个数列用一颗线段树存下来。

然后容易发现这些线段树里有很多重复的节点，考虑使用主席树存储。

- 对于类型 $1$，直接把线段树 $Y_i$ 的根节点设为线段树 $X_i$ 的根节点即可。

- 对于类型 $2$，使用主席树进行简单的单点修改操作。

- 对于类型 $3$，求一个主席树上的区间和也很简单。

顺便推荐几道主席树维护历史版本的题：

1. <https://www.luogu.com.cn/problem/U512086>。
2. <https://www.luogu.com.cn/problem/SP11470>。

### 代码

注意要开 `long long`。

还有空间大小有点神秘，我一直在 RE/MLE 之间徘徊，后来把主席树节点开了 $ 1.2 \times 10^7 $ 才过。

:::success[代码]{open}

```cpp
/*

Start Code At 2026-03-13 19:44:31 .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf , 1 , fread_cnt , stdin) , p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db   = double ;
using ldb  = long db ;
using ll   = long long ;
using ull  = unsigned ll ;
using uint = unsigned int ;

#define inline
//#define int long long

mt19937 rnd(chrono :: system_clock :: now() .time_since_epoch() .count() ) ;

const int fread_cnt = 1 << 20 | 10 ;
const int mod = 998244353 ;
const int MN = 2e5 + 10 ;
const int MV = 1.2e7 + 10 ;
const int inf = 1e9 + 7 ;
//const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template <typename T = int>
inline T read() 
{
	bool f = 0 ;  T x = 0 ;  char ch = gc() ;
	
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	
	return f ? -x : x ;
}


int n , m , q , rt[MN] , cnt ;

struct node 
{
	int lc , rc , l , r ;   ll sum ;
} tr[MV] ;


inline void up (int &p) 
{
	tr[p] .sum = tr[tr[p] .lc] .sum + tr[tr[p] .rc] .sum ;
}

inline void build (int &p , int L , int R) 
{
	p = ++ cnt ;
	tr[p] .l = L , tr[p] . r = R ;
	if(L == R)  return  ;
	int mid = (L + R) >> 1 ;
	build(tr[p] .lc , L , mid) , build(tr[p] .rc , mid + 1 , R) , up(p) ;
}

int nod , val ;

inline void update (int &p) 
{
	++ cnt , tr[cnt] = tr[p] , p = cnt ;
	
	if(tr[p] .l == tr[p] .r) 
	{
//		cout << p << "!!!\n" ;
		tr[p] .sum = val ;
		return ;
	}
	
	int mid = (tr[p] .l + tr[p] .r) >> 1 ;
	++ cnt , tr[cnt] = tr[tr[p] .lc] , tr[p] .lc = cnt ;
	++ cnt , tr[cnt] = tr[tr[p] .rc] , tr[p] .rc = cnt ;
	
	if(nod <= mid)  update(tr[p] .lc) ;
	else          update(tr[p] .rc) ;
	up(p) ;
	
//	cout << "???" << p << ' ' << tr[p] .l << ' ' << tr[p] .r << ' ' << tr[p] .sum << '\n' ;
}

int ql , qr ;

inline ll query (int &p) 
{
//	cout << "FFF" << p << ' ' << tr[p] .l << ' ' << tr[p] .r << ' ' << tr[p] .sum << '\n' ;
	if(tr[p] .l > qr || tr[p] .r < ql)    return 0 ;
	if(tr[p] .l >= ql && tr[p] .r <= qr)  return tr[p] .sum ;
	return query(tr[p] .lc) + query(tr[p] .rc) ;
}


inline bool solve() 
{
	
	cin >> n >> m >> q , build(rt[0] , 1 , m) ;
	
	for(int i = 1 ; i <= n ; ++ i)  rt[i] = rt[0] ;
	
	for(int i = 1 , op , x , y ; i <= q ; ++ i) 
	{
		cin >> op ;
		
		if(op == 1) 
		{
			cin >> x >> y , rt[x] = rt[y] ;
		}
		else if(op == 2) 
		{
			cin >> x >> nod >> val , update(rt[x]) ;
		}
		else if(op == 3) 
		{
			cin >> x >> ql >> qr ;
			cout << query(rt[x]) << '\n' ;
		}
	}
	
	return 0 ;
	
}

inline void clean()
{
	
	
	
	return ;
	
}

signed main()
{
	
//	frein() ; freout() ;
	
	cin.tie(0) -> sync_with_stdio(0) ;
	
//	system("fc .out .ans") ;
	
//	int t = 1 ; cin >> t ; while( t -- ) solve() , clean() ;
	
//	while( !solve() ) clean() ;
	
	solve() , clean() ;
	
	return 0 ;
	
}
```

:::

---

### 题解 4：abc453_g 题解

- 作者：fzphq（UID 1760852）
- 发布时间：2026-04-13 20:10
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/xhrcwa0u

似乎是 ABC 最水的一道 G。~~感觉没 E 和 F 难。~~

## 题意

有 $N$ 个长度为 $M$ 的序列 $A_1, A_2, ... A_N$，初始值均为 $0$。

需要支持 3 种操作：

- 将 $A_x$ 的所有元素复制为 $A_y$。

- 对 $A_x$ 单点修改。

- 对 $A_x$ 区间求和。

## 思路

看到操作 2 和 3，可以自然地想到线段树。不过需要维护 $N$ 个序列，还需要整体复制一个序列，普通的线段树肯定是做不了的。

考虑主席树。发现可以把每个序列作为一个版本，对于第一个操作直接复制根节点即可。

然后主席树板子直接做完了。注意数组大小和 `long long`。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int MAXN = 5e6 + 10;
struct Node{
    int l, r;
    int sum;
} t[MAXN << 4];
int root[MAXN], tot;
int n, m, q;
void pushup(int rt){
    t[rt].sum = t[t[rt].l].sum + t[t[rt].r].sum;
}
void modify(int pos, int val, int l, int r, int x, int &y){
    y = ++tot; t[y] = t[x];
    if(l == r) return t[y].sum = val, void();
    int mid = l + r >> 1;
    if(pos <= mid) modify(pos, val, l, mid, t[x].l, t[y].l);
    else modify(pos, val, mid + 1, r, t[x].r, t[y].r);
    pushup(y);
}
int query(int ql, int qr, int l, int r, int rt){
    if(ql <= l && r <= qr) return t[rt].sum;
    int res = 0, mid = l + r >>1;
    if(ql <= mid) res += query(ql, qr, l, mid, t[rt].l);
    if(mid < qr) res += query(ql, qr, mid + 1, r, t[rt].r);
    return res;
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n >> m >> q;
    while(q--){
        int opt, x, y, z;
        cin >> opt >> x >> y;
        if(opt == 1) root[x] = root[y];
        else if(opt == 2){
            cin >> z;
            modify(y, z, 1, m, root[x], root[x]);//这种写法不会 UB
        }else{
            cin >> z;
            cout << query(y, z, 1, m, root[x]) << '\n';
        }
    }
    return 0;
}
```

---

### 题解 5：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-04-13 13:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/agz4883r

赛时并没有看这个，没发现是[板子](https://www.luogu.com.cn/problem/P3919)。

这个显然是主席树。把不同序列看作版本即可。
- 操作一直接替换树根。
- 操作二在树上修改。
- 操作三直接输出即可。


记得开始时所有树的树根为 $rt_0$。并且 $T_0$ 需要建出全 $0$ 序列。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int MAXN=2e5+20+100;
int cnt=1,a[MAXN],n,m,rt[MAXN];
struct Tree{
	int L,R,sum;
    Tree(){sum=0;}
}t[MAXN*24];
inline int read(){int x=0,f=1;char ch=getchar();while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}while (ch>='0'&&ch<='9'){x=(x << 1) + (x << 3)+ch-48;ch=getchar();}return x*f;}//快读
inline void write(int x){if(x<0){putchar('-');x=-x;}if(x>9)write(x/10);putchar(x%10+'0');}//快输
int crt_node(int id){
	cnt++;
	t[cnt]=t[id];
	return cnt;
}
void up(int id){
    t[id].sum=t[t[id].L].sum+t[t[id].R].sum;
}
int build(int id,int l,int r){
	id=++cnt;
	if(l==r)return id;
	int mid=(l+r)>>1;
	t[id].L=build(t[id].L,l,mid);
	t[id].R=build(t[id].R,mid+1,r);
    up(id);
	return id;
}
int update(int id,int l,int r,int x,int val){
	id=crt_node(id);
	if(l==r){
        t[id].sum=val;
        return id;
    }
	int mid=(l+r)>>1;
    if(x<=mid)t[id].L=update(t[id].L,l,mid,x,val);
    else t[id].R=update(t[id].R,mid+1,r,x,val);
    up(id);
	return id;	
}
int query(int id,int l,int r,int ql,int qr){
    if(l>qr||ql>r)return 0;
    if(ql<=l&&r<=qr)return t[id].sum;
    int mid=(l+r)>>1;
    return query(t[id].L,l,mid,ql,qr)+query(t[id].R,mid+1,r,ql,qr);
}
signed main(){
	int k=read();n=read();m=read();
	rt[0]=build(0,1,n);
    for(int i=1;i<=k;i++)rt[i]=rt[0];
	for(int i=1;i<=m;i++){
        int opt=read();
		if(opt==1){
            int x=read(),y=read();
			rt[x]=rt[y];
		}
		else if(opt==2){
			int x=read(),y=read(),z=read();
            // cout<<x<<' '<<y<<' '<<z<<endl;
            rt[x]=update(rt[x],1,n,y,z);
		}
        else{
            int x=read(),l=read(),r=read();
            write(query(rt[x],1,n,l,r));
            puts("");
        }
	}
	return 0;
}
```

---

### 题解 6：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：xcb__fhuHGFgf56454（UID 1971739）
- 发布时间：2026-04-13 13:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/f985v69p

真就 AtCoder Banzi Contest 呗。

题目传送门：[luogu](https://www.luogu.com.cn/problem/AT_abc453_g) [AtCoder](https://atcoder.jp/contests/abc453/tasks/abc453_g)

---

## 解析
纯[主席树](https://www.luogu.com.cn/problem/P3919)板子。

我们将每个数列对应主席树的一个根节点。

对于操作 $1$，直接让 $X$ 的根节点指向 $Y$ 的根节点，时间复杂度 $O(1)$。

对于操作 $2$，基于原根节点新建一条链，时间复杂度 $O(\log M)$。

对于操作 $3$，查询区间和，时间复杂度 $O(\log M)$。

总时间复杂度 $O(N+Q\log M)$。

## 主要代码
```cpp
#define int long long
#define il inline
struct node{
	int l,r,sum;
} tree[50000010];
int rt[200010],cnt=0,n,m,q,root,op,x,y,z,l,r;
il int build(int l,int r){
	int now=++cnt;
	tree[now].sum=0;
	if(l==r){
		return now;
	}
	int mid=(l+r)>>1;
	tree[now].l=build(l,mid);
	tree[now].r=build(mid+1,r);
	return now;
}
il int update(int pre,int l,int r,int pos,int val){
	int now=++cnt;
	tree[now]=tree[pre];
	if(l==r){
		tree[now].sum=val;
		return now;
	}
	int mid=(l+r)>>1;
	if(pos<=mid) tree[now].l=update(tree[pre].l,l,mid,pos,val);
	else tree[now].r=update(tree[pre].r,mid+1,r,pos,val);
	tree[now].sum=tree[tree[now].l].sum+tree[tree[now].r].sum;
	return now;
}
il int query(int now,int l,int r,int L,int R){
	if(L<=l&&r<=R) return tree[now].sum;
	int mid=(l+r)>>1;
	int ans=0;
	if(L<=mid) ans+=query(tree[now].l,l,mid,L,R);
	if(R>mid) ans+=query(tree[now].r,mid+1,r,L,R);
	return ans;
}
signed main(){
	read(n,m,q);
	root=build(1,m);
	For(i,1,n) rt[i]=root;
	while(q--){
		read(op);
		if(op==1){
			read(x,y);
			rt[x]=rt[y];
		}
		else if(op==2){
			read(x,y,z);
			rt[x]=update(rt[x],1,m,y,z);
		}
		else if(op==3){
			read(x,l,r);
			write(query(rt[x],1,m,l,r)),end();
		}
	}
	return 0;
}
```

## 后记
怎么感觉这次的 G 比 F 简单。

---

### 题解 7：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：int4399（UID 977901）
- 发布时间：2026-04-13 08:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zou3dsx2

怎么把板子放这了？

题意：有 $n$ 个长为 $m$ 的序列 $a_i$，初始 $a_{i,j}=0$，有三种操作：

1. 令 $a_{x,i}\gets a_{y,i}$。
2. 令 $a_{i,j}\gets v$。
3. 求 $\sum\limits_{j=l}^r a_{i,j}$。

我们显然可以用主席树维护所有操作，记序列 $a_i$ 的根为 $rt_i$，操作 $1$ 可以等价于 $rt_x\gets rt_y$，那么操作 $2$ 我们对 $rt_i$ 新开一个版本，操作 $3$ 查询 $rt_i$ 即可，时空复杂度均为 $O(Q\log m)$。

```
#include <bits/stdc++.h>
#define ll long long
#define mid (l+r>>1)
using namespace std;
const int N=2e5+5;
struct Node{ll ls,rs,sum;}tr[N*40]; 
ll tot,n,m,q,root[N];
void add(ll &u,ll oldu,int l,int r,int p,ll z){
	u=++tot,tr[u]=tr[oldu];
	if(l==r){tr[u].sum=z;return;}
	if(p<=mid) add(tr[u].ls,tr[oldu].ls,l,mid,p,z);
	else add(tr[u].rs,tr[oldu].rs,mid+1,r,p,z);
	tr[u].sum=tr[tr[u].ls].sum+tr[tr[u].rs].sum;
}ll query(ll u,int l,int r,int L,int R){
	if(!u) return 0;
	if(L<=l&&r<=R) return tr[u].sum;ll res=0;
	if(L<=mid) res+=query(tr[u].ls,l,mid,L,R);
	if(mid<R) res+=query(tr[u].rs,mid+1,r,L,R);
	return res;
}
int main(){
	cin>>n>>m>>q;
	for(int i=1,op,x,y,z;i<=q;i++){
		cin>>op;
		if(op==1) cin>>x>>y,root[x]=root[y];
		else if(op==2) cin>>x>>y>>z,add(root[x],root[x],1,m,y,z);
		else cin>>x>>y>>z,cout<<query(root[x],1,m,y,z)<<'\n';
	}
    return 0;
}
```

---

### 题解 8：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：Comet387（UID 682739）
- 发布时间：2026-04-14 14:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qw4rj0on

来个不一样的做法。

考虑把每个 $A_i$（长为 $M$）分块，块长为 $\sqrt M$。

每个 $A_i$ 维护它所有块的指针，初始为空。

考虑操作：

- 操作 1 只需要复制每个块的指针，共 $\sqrt M$ 个，时间复杂度 $O(\sqrt M)$。
- 操作 2 是单点修改，只需要把原序列的这一个块复制出来一份修改，更新指针即可。
     - 注意这里不能直接修改：
     - 比如说对于 $A_1, A_2$。
     - 我们先把 $A_1$ 复制到 $A_2$ 上，此时 $A_2$ 每个块的指针和 $A_1$ 上每个块的指针相同。
     - 然后我们修改 $A_1$ 上的一个元素，如果直接改块上的，$A_2$ 上对应位置的元素也会被修改，但是这是不应该的。
     - 所以我们复制这个块然后更新 $A_1$ 的指针，时间复杂度 $O(\sqrt M)$。
- 然后操作 3 就简单了，每个块维护一个按顺序的元素列表和一个元素总和。输出 $\sum\limits_{j=L_i}^{R_i} A_{X_i,j}$ 其实就是对于整块加上元素总和，散块暴力加，时间复杂度 $O(\sqrt M)$。

时间复杂度为 $O(Q \sqrt M)$，空间复杂度为 $O((N+Q)\sqrt M)$，可以通过，但要注意空间常数，不能全开 `long long`。

[submission](https://atcoder.jp/contests/abc453/submissions/74860430)。

---

### 题解 9：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：rain_cloud（UID 736486）
- 发布时间：2026-04-13 19:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/31a0wexd

# Solution

首先，注意到 $N\times M$ 可以很大，使用普通线段树不仅时间爆炸空间也爆炸。

所以该题可以使用主席树。

然后就是常规主席树的操作了，而我们用主席树还有一个目的，就是处理该题的序列覆盖操作。该题的复制操作在主席树操作上的体现就是将序列 $x$ 的根节点赋值为当前序列 $y$ 的根节点。具体见代码。

# Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
namespace MySolution{
	const int N=6e7;
	int tot,m,n,q;
	int sum[N],root[200007],ls[N],rs[N];
	int newnode(){
		sum[++tot]=0;
		return tot;
	}//新建一个节点，返回新节点的编号
	int copy(int now){
		sum[++tot]=sum[now];
		ls[tot]=ls[now];
		rs[tot]=rs[now];
		return tot;
	}//拷贝一个节点，返回新节点的编号
	int query(int now,int l,int r,int L,int R){
		if(now==0) return 0;
		if(L<=l&&r<=R) return sum[now];
		int mid=(l+r)/2,ans=0;
		if(L<=mid) ans=ans+query(ls[now],l,mid,L,R);
		if(R>mid) ans=ans+query(rs[now],mid+1,r,L,R);
		return ans;
	}
	void change(int &now,int l,int r,int x,int y){
		if(now==0) now=newnode();//每次修改，如果当前无节点，那样开个新的节点
		else now=copy(now);//路径上的点复制一遍，维护历史版本
		if(l==r){
			sum[now]=y;
		}else{
			int mid=(l+r)/2;
			if(x<=mid) change(ls[now],l,mid,x,y);
			else change(rs[now],mid+1,r,x,y);
			sum[now]=sum[ls[now]]+sum[rs[now]];
		}//常规线段树
	}
	void RainCloudSolution(){
		cin>>n>>m>>q;
		while(q--){
			int opt;
			cin>>opt;
			if(opt==1){
				int x,y;
				cin>>x>>y;
				root[x]=root[y];//覆盖操作直接操作两序列根节点
			}else if(opt==2){
				int x,y,z;
				cin>>x>>y>>z;
				change(root[x],1,m,y,z);
			}else if(opt==3){
				int x,l,r;
				cin>>x>>l>>r;
				cout<<query(root[x],1,m,l,r)<<endl;
			}
		}
	}
}
signed main(){
	MySolution::RainCloudSolution();
	return 0;
}
```

---

### 题解 10：AT_abc453_g [ABC453G] Copy Query 题解

- 作者：TangyixiaoQAQ（UID 1222486）
- 发布时间：2026-04-13 15:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/igy4ywl0

# 思路解析

这其实就是可持久化线段树的模板题。

操作 $2$ 和 $3$ 都是比较平凡的单点修改和区间查询的朴素数据结构维护操作，重点是如何来看操作 $1$。

操作 $1$ 就是把序列 $X$ 复制为序列 $Y$，想象到暴力的复杂度为 $O(QM)$，过不了一点。

这个很像引用操作，操作 $2$ 和 $3$ 如果对 $X$ 或 $Y$ 进行了修改，那么就会衍生出另一个版本，就会分裂。

这个旧版本保持不变，修改产生新版本的思想就是可持续化数据结构的思想。

具体的，对于操作 $1$，我们只需要把 $X$ 的根节点的引用复制到 $Y$ 的根节点即可。

时空复杂度 $O(Q \log M)$。

# 代码实现

```cpp
namespace TANGYIXIAO {
const int N = 2e5 + 5, M = 4e6 + 5;
int n, m, q, rt[N], lc[M], rc[M], sum[M], tot;
inline int update(int p, int l, int r, int id, int v) {
    int c = ++tot;
    if (l == r) {
        sum[c] = v;
        return c;
    }
    lc[c] = lc[p], rc[c] = rc[p];
    int mid = (l + r) >> 1;
    if (id <= mid) {
        lc[c] = update(lc[p], l, mid, id, v);
    } else {
        rc[c] = update(rc[p], mid + 1, r, id, v);
    }
    sum[c] = sum[lc[c]] + sum[rc[c]];
    return c;
}

inline int query(int nd, int l, int r, int ql, int qr) {
    if (!nd || ql > r || qr < l) {
        return 0;
    }
    if (ql <= l && r <= qr) {
        return sum[nd];
    }
    int mid = (l + r) >> 1, res = 0;
    if (ql <= mid) {
        res += query(lc[nd], l, mid, ql, qr);
    }
    if (qr > mid) {
        res += query(rc[nd], mid + 1, r, ql, qr);
    }
    return res;
}

inline void solve(int Task_Id) {
    cin >> n >> m >> q;
    for (int op, x, y, z, l, r; q--;) {
        cin >> op;
        if (op == 1) {
            cin >> x >> y;
            rt[x] = rt[y];
        } else if (op == 2) {
            cin >> x >> y >> z;
            rt[x] = update(rt[x], 1, m, y, z);
        } else {
            cin >> x >> l >> r;
            cout << query(rt[x], 1, m, l, r) << '\n';
        }
    }
}
} // namespace TANGYIXIAO
```

---

### 题解 11：ABC G 题解

- 作者：spacebar（UID 640552）
- 发布时间：2026-04-11 23:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vua9s7wo

何意味？

我们创造一个森林，每个节点都代表着一个序列。初始这颗森林只有 $n$ 个点。分别对应着初始的 $A_i$。每个 $i$ 都有一个 $p_i$ 代表着 $A_i$ 是森林中的哪个点。

然后我们遇到三种操作时做如下操作：

- 复制操作：将 $p_{X_i}$ 赋值为 $p_{Y_i}$。
- 修改操作：在对应的树上多加一个点。建一条存储着修改信息的边与 $p_{X_i}$ 链接，把 $p_{X_i}$ 设为这个新点。
- 查询操作：在 $p_{X_i}$ 处打上这次查询的标记。

在这一切处理完后，遍历所有树，使用单点加区间求和的线段树维护当前节点的序列，遇到查询就把它做了。

---

### 题解 12：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：std__int64_t（UID 1713700）
- 发布时间：2026-04-13 13:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8i6befze

庆祝一下这个彩笔第一次场 G。~~我绝对不会告诉你我 ABCG~~

一句话，主席树模板。可以把他看成 $n$ 个长度为 $m$ 的数组。对于 $2,3$ 操作，直接主席树即可，每一个数组看成主席树的一个版本。对于第一个操作，把根节点复制过来就行了。

[code](https://atcoder.jp/contests/abc453/submissions/74891483)。

---

### 题解 13：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-04-14 14:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/47wu544y

题意：\
给定 $n$ 个长度为 $m$ 的序列，支持以下修改

1. 把第 $x$ 个序列复制到第 $y$ 个序列。
2. 修改第 $x$ 个序列第 $y$ 个数。

查询序列的区间和。

---

如果对于每个序列都开一个线段树，显然会炸空间。不如可持久化线段树，把每个序列当做一个历史版本，每次存一下这个序列上次的历史版本并修改即可。而且我们复制一个历史版本的时间复杂度十分优秀，比二维线段树暴力修改优秀多了。

## code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e5 + 10;
struct node{
    int l,r;
    int sum;
}tr[4 * maxn + 20 * maxn];
int root[maxn];
int tot;
int clone(int u){
    tr[++tot] = tr[u];
    return tot;
}

int build(int l,int r){
    int u = ++tot;
    tr[u].sum = 0;
    if(l == r) return u;
    int mid = (l + r) >> 1;
    tr[u].l = build(l,mid);
    tr[u].r = build(mid + 1,r);
    return u;
}

int update(int u,int l,int r,int pos,int val){
    u = clone(u);
    if(l == r){
        tr[u].sum = val;
        return u;
    }
    int mid = (l + r) >> 1;
    if(pos <= mid) tr[u].l = update(tr[u].l,l,mid,pos,val);
    else tr[u].r = update(tr[u].r,mid + 1,r,pos,val);
    tr[u].sum = tr[tr[u].l].sum + tr[tr[u].r].sum;
    return u;
}

int query(int u,int l,int r,int ql,int qr){
    if(ql <= l && r <= qr) return tr[u].sum;
    int mid = (l + r) >> 1;
    int res = 0;
    if(ql <= mid) res += query(tr[u].l,l,mid,ql,qr);
    if(qr > mid) res += query(tr[u].r,mid + 1,r,ql,qr);
    return res;
}

signed main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n,m,q;
    cin >> n >> m >> q;
    tot = 0;
    int base = build(1,m);
    for(int i = 1; i <= n; ++i) root[i] = base;
    while(q--){
        int op;
        cin >> op;
        if(op == 1){
            int x,y;
            cin >> x >> y;
            root[x] = root[y];
        }else if(op == 2){
            int x,y;
            int z;
            cin >> x >> y >> z;
            root[x] = update(root[x],1,m,y,z);
        }else{
            int x,l,r;
            cin >> x >> l >> r;
            cout << query(root[x],1,m,l,r) << '\n';
        }
    }
    return 0;
}
```

---

### 题解 14：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：dvsfanjo（UID 1198462）
- 发布时间：2026-04-14 13:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6l5rlyhs

史上最板子的 G 题，还好赛时看了。

## 思路

每次修改看作在一个可持久化数组上的修改，每个序列相当于这个可持久化数组的某一个版本。

1. 操作一：直接将 $A_x$ 对应的版本号改成 $A_y$ 的版本号。
2. 操作二：在 $A_x$ 的版本上新建一个修改后的版本，并将 $A_x$ 的版本号更新。
3. 操作三：直接在对应的版本中查询区间和。

使第零个版本初始化为全是 $0$ 的序列，没了。

## 赛时代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 2e5 + 5;
int n, m, q, op, a, b, c, idx, tot, rt[maxn], ver[maxn];
struct node {
	int sum, ls, rs;
} t[maxn * 100];
#define mid (l + r >> 1)
int update(int u, int l, int r, int pos, int val) {
	int i = ++idx;
	t[i] = t[u];
	if (l == r) {
		t[i].sum = val;
	} else {
		if (pos <= mid) t[i].ls = update(t[u].ls, l, mid, pos, val);
		else t[i].rs = update(t[u].rs, mid + 1, r, pos, val);
		t[i].sum = t[t[i].ls].sum + t[t[i].rs].sum;
	}
	return i;
}
int query(int u, int l, int r, int a, int b) {
	if (a <= l && r <= b) return t[u].sum;
	int ans = 0;
	if (a <= mid && t[u].ls) ans += query(t[u].ls, l, mid, a, b);
	if (mid < b && t[u].rs) ans += query(t[u].rs, mid + 1, r, a, b);
	return ans;
}
int build(int l, int r) {
	int i = ++idx;
	if (l == r) {
		t[i].sum = 0;
	} else {
		t[i].ls = build(l, mid);
		t[i].rs = build(mid + 1, r);
		t[i].sum = 0;
	}
	return i;
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    cin >> n >> m >> q;
    rt[0] = build(1, m);
    //没有这个 build 会导致 idx 有误
    while (q--) {
    	cin >> op >> a >> b;
    	if (op == 1) {
    		ver[a] = ver[b];
		}
		if (op == 2) {
			cin >> c;
			rt[++tot] = update(rt[ver[a]], 1, m, b, c);
			ver[a] = tot;
		}
		if (op == 3) {
			cin >> c;
			cout << query(rt[ver[a]], 1, m, b, c) << '\n';
		}
	}
    return 0; 
}
```

[通过记录](https://atcoder.jp/contests/abc453/submissions/74892756)

---

### 题解 15：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-04-13 12:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4gqh9h3d

第一次场切 G，但是居然是可持久化线段树板子题。

## 题意简述

给定 $n$ 个长为 $m$ 的序列，第 $i$ 个序列记为 $a_i$。全部的数初始值为 $0$，需要完成以下操作：

1. 将 $a_x$ 复制为 $a_y$。

2. 将 $a_{x,y}$ 赋为 $z$。

3. 求 $\sum_{i=l}^r a_{x,i}$。

## 思路

操作 2 和 3 都可以使用动态开点线段树通过开 $n$ 棵线段树在 $O(\log m)$ 内解决，考虑操作 1。

如果要复制整个序列，只需要复制根节点就行了，但是这会引发一个问题：被复制的序列被修改时会向引用一样导致两个序列都被修改。

如果我们在修改的时候，开一个新节点，就可以避免这个问题！

但是现在又出现了一个新问题：如何处理节点与子节点的关系？你可以先思考一下，然后看下面的答案。

::::success[解法]
按照动态开点线段树的解法，使用两个数组存左右子节点。

如果一个子节点被修改了，就将对应的子节点修改为新的；否则，这个子树没有被更新，直接使用原来的节点即可。

（这就是可持久化线段树的维护方式。）
::::

每次操作的时间复杂度和添加的最多节点量均为线段树的复杂度 $O(\log m)$，时空复杂度均为 $O(q \log m)$。

## 代码
注意把动态开点线段树的节点数开多一点，第一次我只开了 $3.6 \times 10^6$ 导致 RE 了。
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
int n, m, q;
struct Persistent_SegTree {
  int rt[200007];
  int ls[10000007];
  int rs[10000007];
  ll tree[10000007];
  int cur = 0;
  inline void push_up(int p) { tree[p] = tree[ls[p]] + tree[rs[p]]; }
  inline void cpy(int o, int p) { // 复制节点
    tree[p] = tree[o];
    ls[p] = ls[o];
    rs[p] = rs[o];
  }
  int update(int pos, ll d, int l, int r, int p) {
    int np = ++cur;
    cpy(p, np);
    if (l == r) {
      tree[np] = d;
      return np;
    }
    int mid = (l + r) >> 1;
    if (pos <= mid)
      ls[np] = update(pos, d, l, mid, ls[p]);
    if (mid < pos)
      rs[np] = update(pos, d, mid + 1, r, rs[p]);
    push_up(np);
    return np;
  }
  ll query(int s, int e, int l, int r, int p) {
    if (p == 0) // 节点不存在，值为默认值
      return 0;
    if (s <= l && r <= e)
      return tree[p];
    int mid = (l + r) >> 1;
    ll ans = 0;
    if (s <= mid)
      ans += query(s, e, l, mid, ls[p]);
    if (mid < e)
      ans += query(s, e, mid + 1, r, rs[p]);
    return ans;
  }
} t;
int op, x, y, l, r;
ll z;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> m >> q;
  while (q--) {
    cin >> op;
    switch (op) {
    case 1:
      cin >> x >> y;
      t.rt[x] = t.rt[y];
      break;
    case 2:
      cin >> x >> y >> z;
      t.rt[x] = t.update(y, z, 1, m, t.rt[x]);
      break;
    case 3:
      cin >> x >> l >> r;
      cout << t.query(l, r, 1, m, t.rt[x]) << '\n';
    }
  }
}
```

upd on 26/4/13：修改有序序列用法与一处笔误，使其符合洛谷规范。

---

### 题解 16：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：anke2017（UID 1076971）
- 发布时间：2026-04-13 18:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hynp1ea6

第一次 AC abc G，因为是某种意义上的手速场所以上分了。

由于你甚至不可能维护整个矩阵，所以一定要动态开点。然后就发现复制一行就等价于复制动态开点线段树的根节点过去。剩下来一个区间查询，线段树随便做就做完了。跑得飞快。

```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int maxn=2e5+10;
int ls[maxn<<5];
int rs[maxn<<5];
long long v[maxn<<5];
int root[maxn<<5];
void clone(int &now){
    static int cnt=0;
    cnt++;
    ls[cnt]=ls[now];
    rs[cnt]=rs[now];
    v[cnt]=v[now];
    now=cnt;
}
#define mid ((l+r)>>1)
void change(int &now,int l,int r,int pos,int x){
    clone(now);
    if(l==r){
        v[now]=x;
        return;
    }
    else if(pos<=mid)change(ls[now],l,mid,pos,x);
    else change(rs[now],mid+1,r,pos,x);
    v[now]=v[ls[now]]+v[rs[now]];
}
long long query(int now,int l,int r,int ql,int qr){
    if(!now)return 0;
    if(ql<=l&&r<=qr)return v[now];
    long long ans=0;
    if(ql<=mid)ans+=query(ls[now],l,mid,ql,qr);
    if(mid<qr)ans+=query(rs[now],mid+1,r,ql,qr);
    return ans;
}
int main(){
    ios::sync_with_stdio(false);cin.tie(0);
    int n,m,q;cin>>n>>m>>q;
    for(int i=1;i<=q;i++){
        int op,x,y;cin>>op>>x>>y;
        int z;
        switch(op){
            case 1:root[x]=root[y];break;
            case 2:cin>>z;change(root[x],1,m,y,z);break;
            case 3:cin>>z;cout<<query(root[x],1,m,y,z)<<'\n';break;
        }
    }
    return 0;
}
```

---

### 题解 17：题解：AT_abc453_g [ABC453G] Copy Query

- 作者：LovevoL（UID 1477642）
- 发布时间：2026-04-13 13:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xc9uzhz7

# Solution 

发现只有单点修改，考虑主席树维护即可。

具体地，我们建出每个版本的主席树，同时令 $A_x$ 表示 $x$ 序列在主席树上的版本的根的编号。

直接码代码就行了，没啥思考量。

# Code

```cpp
#include<bits/stdc++.h>
#define int long long 
#define endl '\n'
#define YUANSHEN ios_base::sync_with_stdio(0);
#define QIDONG cin.tie(0);	
#define inf 1e14
#define mod 998244353
using namespace std;
const int maxn=1e6+10;

int n,q,root[maxn],A[maxn],m,rt;

struct tree{
	int idx=0;
	struct node{int sum,lc,rc;}tr[maxn*30];
	void pushup(int u){tr[u].sum=tr[tr[u].lc].sum+tr[tr[u].rc].sum;}
	int build(int l,int r){
		++idx;
		if(l==r)return idx;
		int o=idx;
		int mid=(l+r)>>1;
		tr[o].lc=build(l,mid); tr[o].rc=build(mid+1,r);
		return o;
	}
	int update(int l,int r,int j,int p,int x){
		if(j>r || j<l)return p;
		int o=++idx; 
		if(l==r){tr[o].sum=x; return o;}
		int mid=(l+r)>>1;
		tr[o].lc=update(l,mid,j,tr[p].lc,x);
		tr[o].rc=update(mid+1,r,j,tr[p].rc,x);
		pushup(o);
		return o;
	}
	int query(int l,int r,int p,int x,int y){
		if(x>r || y<l)return 0;
		if(l>=x && r<=y)return tr[p].sum;
		int mid=(l+r)>>1;
		return query(l,mid,tr[p].lc,x,y)+query(mid+1,r,tr[p].rc,x,y);
	}
}T;

signed main(){
	YUANSHEN QIDONG
	cin>>n>>m>>q;
	for(int i=1;i<=n;i++)A[i]=1; rt=1;
	T.build(1,m);
	while(q--){
		int op,x,y,z; cin>>op;
		if(op==1){cin>>x>>y; A[x]=A[y];}
		if(op==2){cin>>x>>y>>z; A[x]=T.update(1,m,y,A[x],z);}
		if(op==3){cin>>x>>y>>z; cout<<T.query(1,m,A[x],y,z)<<endl;}
	}
	return 0;
} 
```

---

### 题解 18：[ABC453G] Copy Query

- 作者：EasonCyx（UID 684354）
- 发布时间：2026-04-11 22:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/usdhh4es

# 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc453_g)

## 思路

主席树。  
可以记录每个序列在主席树上的根节点 $rt_i$。  
操作一要求 $a_x \gets a_y$，$rt_x \gets rt_y$ 即可。  
操作二要求 $a_{x,y} \gets z$，把以 $rt_x$ 为根的线段树上第 $y$ 个数赋值为 $z$，可以参考[模板题](https://www.luogu.com.cn/problem/P3919)。  
操作三要求 $a_{x,l}+a_{x,l+1}+\dots+a_{x,r}$，直接在以 $rt_x$ 为根的线段树上求区间和。

## AC Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
inline int read()
{
	int x = 0,p = 1;
	char c = getchar();
	while(c > '9' || c < '0')	p = c == '-' ? -1 : 1,c = getchar();
	while(c >= '0' && c <= '9')	x = (x << 1) + (x << 3) + (c ^ 48),c = getchar();
	return p * x;
}
template<typename _Tp> inline void _write(_Tp x) { if(x > 9) _write(x / 10); putchar(x % 10 | 48); }
template<typename _Tp> inline void write(_Tp x) { if(x < 0) putchar('-'),x = -x; _write(x); }
template<typename _Tp> inline void writeln(_Tp x) { write(x); puts(""); }
const int N = 2e5 + 10;
int n,m,q,a[N],rt[N];
struct Segtree
{
	struct node { int l,r,v; } tr[N << 5];
	int id;
	Segtree() { id = 0; }
	inline int insert(int u) { id++; tr[id] = tr[u]; return id; }
	inline void pushup(int u) { tr[u].v = tr[tr[u].l].v + tr[tr[u].r].v; }
	inline int build(int u,int l,int r)
	{
		u = ++id;
		if(l == r)	return tr[u].v = a[l],id;
		int mid = l + r >> 1;
		tr[u].l = build(tr[u].l,l,mid);
		tr[u].r = build(tr[u].r,mid + 1,r);
		pushup(u);
		return u;
	}
	inline int modify(int u,int l,int r,int p,int val)
	{
		u = insert(u);
		if(l == r)	return tr[u].v = val,u;
		int mid = l + r >> 1;
		if(p <= mid)	tr[u].l = modify(tr[u].l,l,mid,p,val);
		else	tr[u].r = modify(tr[u].r,mid + 1,r,p,val);
		pushup(u);
		return u;
	}
	inline int query(int u,int l,int r,int p)
	{
		if(l == r)	return tr[u].v;
		int mid = l + r >> 1;
		if(p <= mid)	return query(tr[u].l,l,mid,p);
		return query(tr[u].r,mid + 1,r,p);
	}
	inline int query(int u,int l,int r,int ql,int qr)
	{
		if(ql <= l && r <= qr)	return tr[u].v;
		int mid = l + r >> 1;
		int ans = 0;
		if(ql <= mid)	ans += query(tr[u].l,l,mid,ql,qr);
		if(qr > mid)	ans += query(tr[u].r,mid + 1,r,ql,qr);
		return ans;
	}
} tr;
signed main()
{
	n = read(); m = read(); q = read();
	int op,x,y,z,l,r;
	int root = tr.build(0,1,m);
	for(int i = 1;i <= n;i++)	rt[i] = root;
	while(q--)
	{
		op = read();
		if(op == 1)
		{
			x = read(); y = read();
			rt[x] = rt[y];
		}
		else if(op == 2)
		{
			x = read(); y = read(); z = read();
			rt[x] = tr.modify(rt[x],1,m,y,z);
		}
		else
		{
			x = read(); l = read(); r = read();
			writeln(tr.query(rt[x],1,m,l,r));
		}
	}
	return 0;
}
```

[Atcoder 提交记录](https://atcoder.jp/contests/abc453/submissions/74898122)

---

### 题解 19：题解：【模板】可持久化线段树(AT_abc453_g [ABC453G] Copy Query)

- 作者：Ashankamiko（UID 1101262）
- 发布时间：2026-04-13 22:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qvgqb621

### 题意
有三种类型的操作。
类型 $1$：用序列 $A_{Y_i}$ 覆盖序列 $A_{X_i}$。即对于每个整数 $j$（$1 \leq j \leq M$），将 $A_{X_i, j}$ 改为 $A_{Y_i, j}$。

类型 $2$：将序列 $A_{X_i}$ 的第 $Y_i$ 个元素改为 $Z_i$。即 $A_{X_i, Y_i} \leftarrow Z_i$。

类型 $3$：对于序列 $A_{X_i}$，输出从第 $L_i$ 个到第 $R_i$ 个元素之和。即求 $\sum_{j = L_i}^{R_i} A_{X_i, j}$。
## 思路
可持久化线段树模板。

可持久化的思想就是每次创建新版本都只创建更新的部分，这样空间极大地省下来。

### 三个操作的处理方式
操作 $1$：显然直接转移版本根节点， 时间复杂度 $O(1)$。

操作 $2$ 和 $3$ 与模板本质相同。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define in cin
#define out cout
#define int long long
#define ios ios::sync_with_stdio(false), in.tie(nullptr), out.tie(nullptr)
const int N = 1e6 + 5;
int root[N], tot, n, m, a[N];
struct node {
	int l, r, val;
} tree[N * 10];
void pushup(int rt) {
	tree[rt].val = tree[tree[rt].l].val + tree[tree[rt].r].val;
}
int update(int rt, int l, int r, int pos, int val) {
	int p = ++tot;
	if (l == r) {
		tree[p].val = val;
		return p;
	}
	tree[p] = tree[rt];
	int mid = l + r >> 1;
	if (pos <= mid)
		tree[p].l = update(tree[rt].l, l, mid, pos, val);
	else
		tree[p].r = update(tree[rt].r, mid + 1, r, pos, val);
	pushup(p);
	return p;
}
int query(int rt, int l, int r, int L, int R) {
	if (L <= l && r <= R)
		return tree[rt].val;
	int mid = l + r >> 1, sum = 0;
	if (L <= mid)
		sum += query(tree[rt].l, l, mid, L, R);
	if (R > mid)
		sum += query(tree[rt].r, mid + 1, r, L, R);
	return sum;
}
void solve() {
	char op;
	int x, y, z;
	in >> op >> x >> y;
	if (op == '1')
		root[x] = root[y];
	else if (op == '2') {
		in >> z;
		root[x] = update(root[x], 1, m, y, z);
	} else if (op == '3') {
		in >> z;
		out << query(root[x], 1, m, y, z) << '\n';
	}
}
signed main() {
	ios;
	int q;
	in >> n >> m >> q;
	while (q--)
		solve();
	return 0;
}
```

---

### 题解 20：ABC453G Copy Query

- 作者：Dtw_（UID 938933）
- 发布时间：2026-04-12 08:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2h3hzibc

主席树板子。

主席树维护区间和，考虑三种操作，设 $rt_i$ 表示第 $i$ 个序列的根。

- 操作 $1$，直接 $rt_y \to rt_x$。
- 操作 $2$，在 $x$ 对应主席树修改即可。
- 询问直接在对应主席树查询即可。

代码没什么细节，时间复杂度 $O(Q \log M)$。

::::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
#define pii pair<int,int>
#define fi first
#define se second

const int maxn = 2e5 + 10;

int n,m,q;
int rt[maxn];

struct node{
    int ls, rs, sum;
}tr[maxn * 70];

int tot;

void pushup(int p) {tr[p].sum = tr[tr[p].ls].sum + tr[tr[p].rs].sum;}

int build(int l,int r) 
{
    int p = ++tot;
    if(l == r) 
	{
        tr[p].sum = 0;
        return p;
    }
    int mid = (l + r) >> 1;
    tr[p].ls = build(l,mid);
    tr[p].rs = build(mid + 1,r);
    pushup(p);
    return p;
}

int update(int pre,int l,int r,int pos,int val) 
{
    int p = ++tot;
    tr[p] = tr[pre];
    if(l == r) 
	{
        tr[p].sum = val;
        return p;
    }
    int mid = (l + r) >> 1;
    if(pos <= mid) tr[p].ls = update(tr[pre].ls, l, mid, pos, val);
    else tr[p].rs = update(tr[pre].rs, mid + 1, r, pos, val);
    pushup(p);
    return p;
}

int query(int p,int l,int r,int ql,int qr) 
{
    if(ql <= l && r <= qr) return tr[p].sum;
    int mid = (l + r) >> 1;
    int res = 0;
    if(ql <= mid) res += query(tr[p].ls,l,mid,ql,qr);
    if(qr > mid) res += query(tr[p].rs,mid + 1,r,ql,qr);
    return res;
}

signed main() 
{
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);

    cin >> n >> m;
    rt[0] = build(1,m);
    for(int i = 1;i <= n;i++) rt[i] = rt[0];

    cin >> q;
    while(q--) 
	{
        int op;cin >> op;
        if(op == 1) 
		{
            int x,y;
			cin >> x >> y;
            rt[x] = rt[y];
        } 
		else if(op == 2) 
		{
            int x,y,z; 
			cin >> x >> y >> z;
            rt[x] = update(rt[x],1,m,y,z);
        } 
		else 
		{
            int x,l,r; 
			cin >> x >> l >> r;
            cout << query(rt[x],1,m,l,r) << "\n";
        }
    }
    return 0;
}
```
::::

---

