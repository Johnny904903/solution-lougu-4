# AT_abc467_f [ABC467F] Email Scheduling Optimization

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc467_f

## 题目描述

给定长度为 $N$ 的正整数序列 $A=(A_1,A_2,\dots,A_N)$ 和 $B=(B_1,B_2,\dots,B_N)$。  
有 $Q$ 个操作。  
每个操作有以下两种类型之一：

- `1 i x`：将 $A_i$ 改为 $x$。
- `2 i x`：将 $B_i$ 改为 $x$。

每次处理完一个操作后，需要解决以下问题：

> Takahashi 需要给 $N$ 家公司每家发送一封邮件，并收到每家的回复。  
> 写给第 $j$ 家公司的邮件需要 $A_j$ 分钟，收到回复需要在邮件发送后 $B_j$ 分钟。  
> 他从时间 $0$ 开始写邮件，  
> 可以以任意顺序书写这 $N$ 封邮件，但不能同时书写多封邮件。  
> 请你求出，他最早能收到所有公司的回复的最小可能时间。  
> 可以假设发送邮件花费的时间可以忽略不计。

## 输入格式

输入通过标准输入给出，格式如下：

> $N\ Q\ A_1\ A_2\ \cdots\ A_N\ B_1\ B_2\ \cdots\ B_N\ \mathrm{query}_1\ \mathrm{query}_2\ \vdots\ \mathrm{query}_Q$

对于每个操作 $\mathrm{query}_q$，以空格分隔依次给出操作类型（$1$ 或 $2$）、$i$、$x$。  
也就是每个操作以如下两种格式之一给出：

> $1\ i\ x$

> $2\ i\ x$

## 输出格式

共输出 $Q$ 行。第 $q$ 行输出处理完第 $q$ 个操作后的答案。

## 样例

### 样例输入 #1

```text
3 3
4 6 7
4 6 7
1 2 1
2 3 7
2 3 1
```

### 样例输出 #1

```text
16
16
13
```

## 提示

### 样例解释 1

处理完第一个操作后，$A=(4,1,7)$，$B=(4,6,7)$。  
如果 Takahashi 先从公司 $3$ 开始写邮件，$0$ 时刻开始，$7$ 分钟写完，邮件送达公司 $3$，$14$ 时刻收到回复。  
接着 $7$ 时刻开始写公司 $2$，写 $1$ 分钟，$8$ 时刻完成，$14$ 时刻收到回复。  
最后 $8$ 时刻开始写公司 $1$，写 $4$ 分钟，$12$ 时刻完成，$16$ 时刻收到回复。

### 数据范围

- $1\leq N\leq 10^5$
- $1\leq Q\leq 10^5$
- $1\leq A_j,B_j\leq 10^9$
- 对于每个操作，$1\leq i\leq N$
- 对于每个操作，$1\leq x\leq 10^9$
- 输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：AT_abc467_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-07-19 19:25
- 点赞：28
- 原文链接：https://www.luogu.com.cn/article/18cy3re1

到底是谁在说 F<E？到底是谁在说 F<E？到底是谁在说 F<E？到底是谁在说 F<E？到底是谁在说 F<E？到底是谁在说 F<E？到底是谁在说 F<E？

有任何道理吗？？？

F 好难啊。

---

我们首先贪心一波，发现肯定是优先写 $b$ 较大的信件会比较好，这个证明是比较简单的推式子，我这里就跳过了哈 qwq。

接着你考虑去维护这个东西，那么对于一个不带修改的情况，答案肯定就是在对 $b$ 降序排序后的 $\max_{i=1}^{n} \{ (\sum_{j=1}^{i} a_j) + b_i \}$，因为这个是每封信件收到回复的时间，取 $\max$ 就是全部收到回复的时间啦。

然后你怎么维护这个东西呢？因为 $a$ 和 $b$ 都是会变的，而我们要按 $b$ 排序，就能很自然地想到以 $b$ 为下标去维护。但是 $b$ 的值域太大了怎么办？离线后离散化呗，反正题目也没要求强制在线，离线做是完全没问题哒。

单点修改、区间 $\max$ 显然考虑线段树，线段树上每个节点对应一个区间，而这个区间的 $b$ 值已经作为下标排好序了。我们维护两个信息——$sum$ 和 $mx$，分别表示 $a$ 值的和，以及这段区间独立的答案。每次操作修改后，我们都只需要取出根节点的 $mx$ 值输出就行了。

这个值具体要怎么维护？我们发现在 `push_up` 函数中，$mx_u$ 的更新可以这样写：$mx_u = \max(mx_{ls} , sum_{ls} + mx_{rs})$。$mx_{ls}$ 是好懂的，但为什么 $mx_{rs}$ 要加上 $sum_{ls}$ 呢？因为现在是 $u$ 的完整大区间了，左边还有一段 $a$ 值和需要补上啦。

问题来了，操作怎么实现？很简单，修改 $a$ 值的时候直接单点处理 $b$ 位置删掉再加即可；修改 $b$ 值稍显复杂，需要先从原 $b$ 位置移去，然后再加回新 $b$ 位置就行啦！

实现还是挺简单的嘿嘿。

::::success[code && [submission](https://atcoder.jp/contests/abc467/submissions/77662488)]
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
struct node{LL x,y;}a[N];
struct query{LL opt,id,val;}q[N];
int n,Q,cnt;pLL p[N];
LL sum[N<<2],mx[N<<2];
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
int get_rk(LL val,LL id){
    int rk=lower_bound(p+1,p+cnt+1,make_pair(-val,id))-p;
    return rk;
}
int ls(int u){return (u<<1);}
int rs(int u){return (u<<1|1);}
void push_up(int u){
    mx[u]=max(mx[ls(u)],sum[ls(u)]+mx[rs(u)]);
    sum[u]=sum[ls(u)]+sum[rs(u)];return;
}
void change(int u,int l,int r,int pos,LL A,LL B){
    if(l==r&&l==pos){
        sum[u]=A,mx[u]=A+B;return;
    }int mid=(l+r)>>1;
    if(pos<=mid)change(ls(u),l,mid,pos,A,B);
    else change(rs(u),mid+1,r,pos,A,B);
    push_up(u);return;
}
int main(){
    n=read(),Q=read();
    for(int i=1;i<=n;i++)a[i].x=read();
    for(int i=1;i<=n;i++)
        a[i].y=read(),p[++cnt]={-a[i].y,i};
    for(int i=1;i<=Q;i++){
        q[i].opt=read(),q[i].id=read(),q[i].val=read();
        if(q[i].opt==2)p[++cnt]={-q[i].val,q[i].id};
    }sort(p+1,p+cnt+1);
    cnt=unique(p+1,p+cnt+1)-p-1;
    for(int i=1;i<=n;i++){
        int id=get_rk(a[i].y,i);
        change(1,1,cnt,id,a[i].x,a[i].y);
    }
    for(int i=1;i<=Q;i++){
        auto [o,id,val]=q[i];
        if(o==1){
            int rk=get_rk(a[id].y,id);
            change(1,1,cnt,rk,val,a[id].y);
            a[id].x=val;
        }else{
            int ork=get_rk(a[id].y,id);
            change(1,1,cnt,ork,0,0);
            int nrk=get_rk(val,id);
            change(1,1,cnt,nrk,a[id].x,val);
            a[id].y=val;
        }cout<<mx[1]<<"\n";
    }
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-07-19 11:32
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/hgte1tef

没测样例，压哨交。我草没过样例。

21:40:00 发现单点修改的地方复制过来一个区间修改，没改。

21:40:10 获得 AC 代码。

R.I.P.

---

好像是个很常见的贪心，已知策略是按照 $b$ 降序排序就好。交换法易证，手玩一下即可此处不展开了。

那么答案就是排序后每个 $a$ 的前缀和加上对应的 $b$ 的最大值。

因为带修所以考虑上数据结构维护这个东西。

对着 $b$ 开个值域线段树，然后假设把 $a$ 对应的加到线段树上的对应单点位置上，那么我们要做的就是求对于每个前缀区间和加上下标的这个数的最大值。

如果是对单点修改，那么求最值就要对多个区间做查询，这太困难了，考虑转变操作形式变成区间修改，求单点的时候变成单点查询的形式，这样求区间最值就只是区间查询了。

每个点对于所有后面的位置做区间加法，然后开个桶统计每个数字的出现次数，如果新出现的数字就把下标也扔进去。**注意是单点修改！！！**

查询直接做全局最大值就好了。

动态开点线段树即可。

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
map<int,int>t;
struct seg_tr{
    int tr[N<<7],lz[N<<7];
    int ls[N<<7],rs[N<<7];
    int top=0;
    void pushup(int x){
        tr[x]=max(tr[ls[x]],tr[rs[x]]);
    }
    void pushdown(int x,int l,int r){
        if(!lz[x])return;
        if(!ls[x])ls[x]=++top;
        if(!rs[x])rs[x]=++top;
        int mid=(l+r)>>1;
        tr[ls[x]]+=lz[x];
        tr[rs[x]]+=lz[x];
        lz[ls[x]]+=lz[x];
        lz[rs[x]]+=lz[x];
        lz[x]=0;
    }
    void upd(int &u,int l,int r,int L,int R,int x){
        if(!u)u=++top;
        if(L<=l&&r<=R){
            tr[u]+=x;
            lz[u]+=x;
            return;
        }
        pushdown(u,l,r);
        int mid=(l+r)>>1;
        if(L<=mid)upd(ls[u],l,mid,L,R,x);
        if(R>mid)upd(rs[u],mid+1,r,L,R,x);
        pushup(u);
    }
    int qry(int u,int l,int r,int L,int R){
        if(L<=l&&r<=R)return tr[u];
        pushdown(u,l,r);
        int mid=(l+r)>>1;
        int ans=0;
        if(mid>=L)ans=max(ans,qry(ls[u],l,mid,L,R));
        if(mid<R)ans=max(ans,qry(rs[u],mid+1,r,L,R));
        return ans;
    }
}tr;
int rt=0;
struct fish{
    int a,b;
}a[100005];
inline void solve(){
    int n,q;
    cin>>n>>q;
    for(int i=1;i<=n;i++)
    cin>>a[i].a;
    for(int i=1;i<=n;i++)
    cin>>a[i].b;
    for(int i=1;i<=n;i++){
        if(t[a[i].b]==0){
            tr.upd(rt,1,1e9,a[i].b,a[i].b,a[i].b);
        }
        tr.upd(rt,1,1e9,1,a[i].b,a[i].a);
        t[a[i].b]++;
    }
    while(q--){
        int op,id,x;
        cin>>op>>id>>x;
        if(op==1){
            tr.upd(rt,1,1e9,1,a[id].b,x-a[id].a);
            a[id].a=x;
        }else{
            t[a[id].b]--;
            tr.upd(rt,1,1e9,1,a[id].b,-a[id].a);
            if(t[a[id].b]==0){
                tr.upd(rt,1,1e9,a[id].b,a[id].b,-a[id].b);
            }
            a[id].b=x;
            t[a[id].b]++;
            tr.upd(rt,1,1e9,1,a[id].b,a[id].a);
            if(t[a[id].b]==1){
                tr.upd(rt,1,1e9,a[id].b,a[id].b,a[id].b);
            }
        }
        cout<<tr.qry(rt,1,1e9,1,1e9)<<'\n';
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
//「回过神来她就倒在地上，吓了我一跳。可是对不起，我在事件发生当下一直坐在这个位子上，所以什么也不知道……希望你们能尽早逮到犯人。」
// 在窗边座位庆祝交往一周年纪念日的女子如此替红酒小姐担心。
// 她人真好。

//「没想到交往一周年纪念日居然发生这种憾事……」
// 这么说的是早就坐回座位上，看著蛋糕慢慢变温，来店庆祝交往一周年纪念日的男子。
//「餐厅一定会招待蛋糕吧？如果能顺便拿点赔偿金就好了。」
// 看来他满脑子都是钱。

// 我们问完两人之后离开他们的座位，侦探小姐依然让布偶啃著自己的嘴巴，露出复杂的表情。

//「真奇怪……」
//「你想到什么了吗？」
//「那个女生到底喜欢他的什么地方……」
```

---

### 题解 3：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：TH911（UID 967959）
- 发布时间：2026-07-19 08:27
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/5t0fbyru

> [神秘链接](https://www.cnblogs.com/TH911/p/-/ABC467)

贪心，把 $(a_i,b_i)$ 按照 $b_i$ 从大到小排序，答案即：

$$
\max_{i=1}^n\left(\sum_{j\leq i}a_j+b_i\right)
$$

但是 $a_i,b_i$ 会做单点修改，考虑用数据结构维护。

用平衡树以 $b_i$ 为关键字维护每个点的 $(a_i,b_i)$，然后每个节点维护一下左子树里的 $\sum a_j$ 即可计算子树答案。

实现上因为一般实现的平衡树都是左子树小于右子树，所以偷懒可以加入 $(-a_i,-b_i)$，然后求答案的最小值再取相反数。

```cpp
//#include<bits/stdc++.h>
#include<algorithm>
#include<iostream>
#include<cstring>
#include<iomanip>
#include<cstdio>
#include<string>
#include<vector>
#include<cmath>
#include<ctime>
#include<deque>
#include<queue>
#include<stack>
#include<list>
#include<random>
using namespace std;
typedef long long ll;
constexpr const int N=1e5,Q=1e5;
constexpr const ll inf=0x3f3f3f3f3f3f3f3f;
mt19937 Rand(time(0));
int n,a[N+1],b[N+1];
int root;
struct FHQTreap{
	int size;
	struct node{
		pair<int,int>value;
		int size,rand;
		int lChild,rChild;
		ll ans,sumA;
	}t[N+Q+1];
	
	FHQTreap(){
		size=root=0;
		t[0].ans=inf;
		t[0].sumA=0;
	}
	int create(pair<int,int> x){
		t[++size]={x,1,Rand(),0,0,x.first+x.second,x.second};
		return size;
	}
	void up(int p){
		t[p].size=t[t[p].lChild].size+t[t[p].rChild].size+1;
		t[p].ans=min({t[t[p].lChild].ans , t[t[p].lChild].sumA+t[p].value.first+t[p].value.second , t[t[p].lChild].sumA+t[p].value.second+t[t[p].rChild].ans});
		t[p].sumA=t[t[p].lChild].sumA+t[p].value.second+t[t[p].rChild].sumA;
	}
	void split(int p,pair<int,int> x,int &l,int &r,bool flag=true){
		if(!p){
			l=r=0;
			return;
		}
		if(t[p].value<x||t[p].value==x&&flag){
			l=p;
			split(t[p].rChild,x,t[p].rChild,r,flag);
		}else{
			r=p;
			split(t[p].lChild,x,l,t[r].lChild,flag);
		}
		up(p);
	}
	int merge(int l,int r){
		if(!l||!r){
			return l|r;
		}
		if(t[l].rand<t[r].rand){
			t[l].rChild=merge(t[l].rChild,r);
			up(l);
			return l;
		}else{
			t[r].lChild=merge(l,t[r].lChild);
			up(r);
			return r;
		}
	}
	void insert(pair<int,int> x){
		int l,r,p;
		split(root,x,l,r);
		root=merge(merge(l,create(x)),r);
	}
	void erase(pair<int,int> x){
		int l,r,p;
		split(root,x,l,r);
		split(l,x,l,p,false);
		p=merge(t[p].lChild,t[p].rChild);
		root=merge(merge(l,p),r);
	}
	ll query(){
		return -t[root].ans;
	}
}t;
int main(){
	/*freopen("test.in","r",stdin);
	freopen("test.out","w",stdout);*/
	
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	
	int q;
	cin>>n>>q;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	for(int i=1;i<=n;i++){
		cin>>b[i];
	}
	for(int i=1;i<=n;i++){
		t.insert({-b[i],-a[i]});
	}
	while(q--){
		int op,i,x;
		cin>>op>>i>>x;
		t.erase({-b[i],-a[i]});
		switch(op){
			case 1:
				a[i]=x;
				break;
			case 2:
				b[i]=x;
				break;
		}
		t.insert({-b[i],-a[i]});
		cout<<t.query()<<'\n';
	}
	
	cout.flush();
	 
	/*fclose(stdin);
	fclose(stdout);*/
	return 0;
}
```

---

### 题解 4：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：jokersen（UID 1602807）
- 发布时间：2026-07-19 19:58
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/m76wkygq

假设已经安排好了做任务的顺序，那么所需要的时间为所有任务结束时间的最大值，即

$$
\max_{i=1}^n(\sum_{j=1}^i a_j+b_i)
$$

没有修改操作的话是一个经典的贪心：以 $b_i$ 为关键字从大往小做这些任务最优。

因此可以将 $b_i$ 离散化后翻转当作下标，从前往后扫描统计答案。

但每次修改之后就要重新扫一遍，考虑优化。

记 $f(l,r)=\max_{i=l}^r(\sum_{j=l}^i a_i+b_i)$，答案即为 $f(1,n)$。

而对于 $k\in [l,r)$，有：

$$
f(l,r)=\max_{i=l}^r(\sum_{j=l}^i a_j+b_i)\\
=\max(\max_{i=l}^k(\sum_{j=l}^i a_j+b_i),\max_{i=k+1}^r(\sum_{j=l}^i a_j+b_i))\\
=\max(\max_{i=l}^k(\sum_{j=l}^i a_j+b_i),\sum_{j=l}^k a_j+\max_{i=k+1}^r(\sum_{j=k+1}^i a_j+b_i))\\
=\max(f(l,k),f(k+1,r)+\sum_{j=l}^k a_j)
$$

说明区间的答案可以合并，可以用线段树维护区间 $[l,r]$ 的 $f(l,r)$ 和 $\sum_{i=l}^r a_i$。时间复杂度 $\mathcal O(n\log n)$。

[代码](https://atcoder.jp/contests/abc467/submissions/77652416)写的有点抽象。

---

### 题解 5：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：Xenos_（UID 1782350）
- 发布时间：2026-07-19 13:05
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/695wti0d

容易想到贪心，结论：按 $B_i$ 降序取最优。

证明：
当我们是按照 $P_1,P_2,\dots,P_n \quad \text{s.t.} \quad (\exists i \quad \text{s.t.} \quad B_{P_i}<B_{P_{i+1}})$ 的顺序取的时候，答案应为 $\max_{i=1}^{n}(\sum_{j=1}^{i} A_j+B_i)$。若我们交换 $P_i$ 与 $P_{i+1}$，则原贡献为
$$\max(\sum_{j=1}^{i-1}A_{P_j}+A_{P_i}+B_{P_i},\sum_{j=1}^{i-1}A_{P_j}+A_{P_i}+A_{P_{i+1}}+B_{P_{i+1}})=\sum_{j=1}^{i-1}A_{P_j}+A_{P_i}+A_{P_{i+1}}+B_{P_{i+1}}$$
而现贡献为
$$\max(\sum_{j=1}^{i-1}A_{P_j}+A_{P_i}+A_{P_{i+1}}+B_{P_i},\sum_{j=1}^{i-1}A_{P_j}+A_{P_i}+B_{P_{i+1}})$$
显然，交换一下更优。

然后考虑按 $B_i$ 使用权值线段树维护，因为 $B_i$ 很大，所以要离散化一下。

线段树中的每个节点记录两个值：

+ 这段区间内 $A_i$ 的总和
+ 收到邮件的时间，即答案

合并两个节点的示例可以参考代码，简单说一下就是 $A_i$ 总和正常算，答案给左儿子的答案和左儿子发完所需的时间（即 $A_i$ 的总和）加上右儿子的答案取最大

根节点的答案就是所求的答案

:::success[AC Code]

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define inf 0x7fffffff
#define lnf 0x3f3f3f3f3f3f3f3f
#define x first
#define y second
using namespace std;
const ll N=1e5+5;
ll n,q,a[N],b[N],hs[N<<1];
map<ll,ll> mp;
struct Node{
    ll op,idx,x;
}p[N];
struct Tree{
    ll sum,ans;
}t[N<<3];
void pushup(ll u){
    t[u].sum=t[u*2].sum+t[u*2+1].sum;
    t[u].ans=max(t[u*2].ans,t[u*2+1].ans+t[u*2].sum);//因为是先处理左，再处理右，因此要先等左儿子发完
}
void upd(ll u,ll l,ll r,ll p,ll q){//正常单点修改
    if(l==r){
        t[u].sum+=q;
        if(t[u].sum!=0)t[u].ans=t[u].sum+hs[p];//要加上b[i]是因为要等最后一个公司收到
        else t[u].ans=0;//注意：更新为空时就说明没有公司了，那就不需要等最后一个接收的时间了
        return ;
    }
    ll mid=l+r>>1;
    if(p<=mid)upd(u*2,l,mid,p,q);
    else upd(u*2+1,mid+1,r,p,q);
    pushup(u);
}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n>>q;
    for(ll i=1;i<=n;i++){
        cin>>a[i];
    }
    set<ll,greater<ll>> s;
    for(ll i=1;i<=n;i++){
        cin>>b[i];
        s.insert(b[i]);
    }
    for(ll i=1;i<=q;i++){
        cin>>p[i].op>>p[i].idx>>p[i].x;
        if(p[i].op==2)s.insert(p[i].x);//记得要记录查询中b[i]可能的值
    }
    ll cnt=0;
    for(auto y:s){
        mp[y]=++cnt;
        hs[cnt]=y;//离散化
    }
    for(ll i=1;i<=n;i++){
        upd(1,1,cnt,mp[b[i]],a[i]);
        //初始化（建树）
    }
    for(ll i=1;i<=q;i++){
        if(p[i].op==1){
            upd(1,1,cnt,mp[b[p[i].idx]],-a[p[i].idx]);//先恢复初始状态
            a[p[i].idx]=p[i].x;
            upd(1,1,cnt,mp[b[p[i].idx]],a[p[i].idx]);//再更新
        }
        else{
            //同上
            upd(1,1,cnt,mp[b[p[i].idx]],-a[p[i].idx]);
            b[p[i].idx]=p[i].x;
            upd(1,1,cnt,mp[b[p[i].idx]],a[p[i].idx]);
        }
        cout<<t[1].ans<<'\n';
    }
    return 0;
}
```

:::

---

### 题解 6：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：Trent900（UID 1145280）
- 发布时间：2026-07-19 11:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7cybttt1

这个一眼看上去确定大体思路：确定贪心策略，数据结构维护。

我们不难想到，尝试邻项交换法。

如果 $i$，$j$ 交换后不劣，则有 $\max(a_i + a_j + b_j, a_i + b_i) > \max(a_j + a_i + b_i, a_j + b_j)$。

不难发现直接将 $b_i > b_j$ 代进去就是对的，这里讲讲咋推。

首先，处理 $\max(a,b) < \max(c,d)$ 式，我们可以尝试将式子等价为 $a < \max(c,d)$ 且 $b < \max(c,d)$。于是我们有：

- $a_j + b_j < \max(a_i + a_j + b_j, a_i + b_i)$。不难发现这个恒成立。

- $a_j + a_i + b_i < \max(a_i + a_j + b_j, a_i + b_i)$，$\mathrm{LHS}$ 一定大于右边第二项，所以 $a_j + a_i + b_i < a_i + a_j + b_j$，即 $b_i < b_j$。

所以我们得到 $b_i < b_j$ 时，交换 $i$，$j$ 一定更优。

于是按照 $b$ 为关键字排序，我们可以计算出最终结果。

问题被转化成了维护 $\max (\sum_{j = 1}^{i} a_i) + b_i$ 了，可以用平衡树或者线段树维护。

---

### 题解 7：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-07-19 07:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e3zw1x13

显然考虑 exchange arguments。

设现在 $i$ 在 $j$ 前面，那么要换当且仅当

$a_i+\max(b_i,a_j+b_j)>a_j+\max(b_j,a_i+b_i)$。

由于左侧大于 $a_j+b_j$ 天然满足，所以等价于 $\max(b_i,a_j+b_j)>a_j+b_i$。

由于 $b_i$ 大于右侧必然不满足，所以等价于 $b_j>b_i$。

考虑将 $(b_i,a_i)$ 二元组打包后离散化，放在权值线段树上，维护单点加 $1$ 或 $-1$。一个点对答案的贡献是后缀上的 $a$ 加上自身的 $b$，这容易通过区间加和区间最大值维护。

复杂度 $O(q\log n)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
#define double long double
#define MAXN 200005
#define INF (int)1e18

//exchange arguments 出来是按照 b 倒序排序，(相同按照 a 倒序排序)真神了

int n,q,a[MAXN],b[MAXN],A[MAXN],B[MAXN],op[MAXN],p[MAXN],x[MAXN];

int Cnt = 0;
map< pair<int,int> , int > X,P;
pair<int,int> val[MAXN];

//以 b 为下标，前缀加，全局最大值

int add[MAXN << 2],maxx[MAXN << 2],cnt[MAXN << 2],suma[MAXN << 2];

inline void update( int t , int k ){ maxx[t] += k,add[t] += k; }

inline void push_down( int t ){
	if( add[t] ) update( t << 1 , add[t] ),update( t << 1 | 1 , add[t] );
	add[t] = 0;	
}

void modify( int t , int l , int r , int L , int R , int k ){
	if( L <= l && r <= R ){ update( t , k ); return; }
	push_down( t );
	int mid = ( l + r ) >> 1;
	if( L <= mid ) modify( t << 1 , l , mid , L , R , k );
	if( R > mid ) modify( t << 1 | 1 , mid + 1 , r , L , R , k );
	maxx[t] = max( maxx[t << 1] , maxx[t << 1 | 1] );
	suma[t] = suma[t << 1] + suma[t << 1 | 1];
}

//查询后缀的 a 和
int query( int t , int l , int r , int L , int R ){
	if( L > R ) return 0;
	if( L <= l && r <= R ) return suma[t];
	push_down( t );
	int mid = ( l + r ) >> 1;
	if( R <= mid ) return query( t << 1 , l , mid , L , R );
	if( L > mid ) return query( t << 1 | 1 , mid + 1 , r , L , R );
	return query( t << 1 , l , mid , L , R ) + query( t << 1 | 1 , mid + 1 , r , L , R );
}

//sett 增加 c 个
void sett( int t , int l , int r , int x , int c ){
	if( l == r ){
		cnt[t] += c;
		if( c == -1 ){
			if( l > 1 ) modify( 1 , 1 , Cnt , 1 , l - 1 , -val[l].second );
			if( cnt[t] == 0 ) maxx[t] = -INF;
			else maxx[t] -= val[l].second;
			suma[t] -= val[l].second;
		}
		else{
			if( l > 1 ) modify( 1 , 1 , Cnt , 1 , l - 1 , val[l].second );
			if( cnt[t] == 1 ) maxx[t] = val[l].first + val[l].second + query( 1 , 1 , Cnt , r + 1 , Cnt );
			else maxx[t] += val[l].second;
			suma[t] += val[l].second;
		}
		return;
	}
	push_down( t );
	int mid = ( l + r ) >> 1;
	if( x <= mid ) sett( t << 1 , l , mid , x , c );
	else sett( t << 1 | 1 , mid + 1 , r , x , c );
	maxx[t] = max( maxx[t << 1] , maxx[t << 1 | 1] );
	suma[t] = suma[t << 1] + suma[t << 1 | 1];
}

void build( int t , int l , int r ){
	maxx[t] = -INF,cnt[t] = add[t] = 0;
	if( l == r ) return;
	int mid = ( l + r ) >> 1;
	build( t << 1 , l , mid ),build( t << 1 | 1 , mid + 1 , r );
}

inline void solve(){
	scanf("%lld%lld",&n,&q);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&a[i]),A[i] = a[i];
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&b[i]),B[i] = b[i];
	for( int i = 1 ; i <= n ; i ++ ) X[make_pair( b[i] , a[i] )] = 1;
	for( int i = 1 ; i <= q ; i ++ ){
		scanf("%lld%lld%lld",&op[i],&p[i],&x[i]);
		if( op[i] == 1 ) A[p[i]] = x[i];
		else B[p[i]] = x[i];
		X[make_pair( B[p[i]] , A[p[i]] )] = 1;
	}
	for( pair< pair<int,int> , int > p : X ) P[p.first] = ++Cnt,val[Cnt] = p.first;
	build( 1 , 1 , Cnt );
	for( int i = 1 ; i <= n ; i ++ ) sett( 1 , 1 , Cnt , P[make_pair( b[i] , a[i] )] , 1 );
	// cerr << maxx[1] << "\n";
	for( int i = 1 ; i <= q ; i ++ ){
		sett( 1 , 1 , Cnt , P[make_pair( b[p[i]] , a[p[i]] )] , -1 );
		if( op[i] == 1 ) a[p[i]] = x[i];
		else b[p[i]] = x[i];
		sett( 1 , 1 , Cnt , P[make_pair( b[p[i]] , a[p[i]] )] , 1 );
		printf("%lld\n",maxx[1]);
	}
}

signed main(){
	int t = 1;
	while( t -- ) solve();
	return 0;
}
```
::::

---

### 题解 8：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：zhoujunchen（UID 991587）
- 发布时间：2026-07-19 18:30
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/0wvh1oa6

离线做法。


容易证明 $B_i$ 降序排序处理任务是最优的，优先处理回复等待时间长的任务，这样它们可以尽早开始等待。

设任务 $j$ 开始的时间点为 $S_j$，那么 $S_j=\sum^{j-1}_{k}A_k$。

特别地，$S_1=0$。

那么总时间就是 $\max^{N}_{j=1}{S_j}$。


问题转化为：有 $Q$ 次单点修改 $A_i$ 或 $B_i$，每次修改后要重新计算上面的式子。

改了 $A_i$ 会影响前缀和，改了 $B_i$ 则会影响处理顺序。

考虑用可爱的线段树维护。

每个线段树节点维护两个值。

- 该区间内 $A$ 的总和。
- 该区间内的那个式子的答案。

接下来考虑合并。

总和直接左儿子加右儿子。

而式子只能来自两种情况：

1. 只来自左儿子，与右儿子无关，直接取即可。
2. 来自右儿子，前缀和要从左儿子加起。

```cpp
sum[p] = sum[l] + sum[r];
ans[p] = max(ans[l], sum[l] + ans[r]);
```


修改 $A_i$ 时，计算 $\Delta=x-A_i$，直接单点修改给 $A_i$ 加上 $\Delta$。

若修改 $B_i$，先删除（减去）旧位置上的贡献，然后再到新位置去加上。

具体地操作：

```
位置 1：空
位置 2：B=100 A=4 任务 1
位置 3：B=50 A=6 任务 2
位置 4：B=10 A=7 任务 3
```

至于为什么这样安排后面会解释。


现在我们将任务 $2$ 的 $B$ 改成 $200$。

那就变成了：

```
位置 1：B=200 A=6 任务 2
位置 2：B=100 A=4 任务 1
位置 3：空
位置 4：B=10 A=7 任务 3
```

我们先存储了修改的 $B$ 值，然后进行离散化处理出了位置，修改时直接调用就可以了。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long 
const int N=1e5+114,M=2e5+114;
int n,q,a[N],b[N];
int ca[N],cb[N];
int tq[N],iq[N],xq[N];
int tb[M],bb[M];
int m;
int sum[4*M],ans[4*M];
void update(int p,int l,int r,int idx,int v){
    if(l==r){
        sum[p]+=v;
        if(sum[p]==0)ans[p]=-1e18;//记得初始化
        else ans[p]=sum[p]+bb[l];
        return;
    }
    int mid =(l+r)>>1;
    if(idx<=mid)update(p<<1,l,mid,idx,v);
    else update(p<<1|1,mid+1,r,idx,v);
    sum[p]=sum[p<<1]+sum[p<<1|1];//合并
    ans[p]=max(ans[p<<1],sum[p<<1]+ans[p<<1|1]);
}

// 获取 B 值在线段树中的位置（B 降序，大的在前）
int geti(int b){
    int pos=lower_bound(tb,tb+m,b)-tb;
    return m-pos;//由于上面是小到大所以要反转一下
}
main(){
	ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>q;
    for(int i=1;i<=n;i++)cin>>a[i],ca[i]=a[i];
    for(int i=1;i<=n;i++)cin>>b[i],cb[i]=b[i],tb[i-1]=b[i];


    //收集修改的 B 的值 
    int tot=n;
    for(int _=0;_<q;_++){
        int t,i,x;
        cin>>t>>i>>x;
        tq[_]=t,iq[_]=i,xq[_]=x;
        if(t==2)tb[tot++]=x;
    }
    sort(tb,tb+tot);
    m=unique(tb,tb+tot)-tb;//离散化
    for(int idx=1;idx<=m;idx++)//从大到小
        bb[idx]=tb[m-idx];
    for(int i=1;i<=n;i++){//建树
        int idx=geti(cb[i]);
        update(1,1,m,idx,ca[i]);
    }


    // 处理询问
    for(int _=0;_<q;_++){
        int t=tq[_],i=iq[_],x=xq[_];
        if(t==1){
            int delta=x-ca[i];
            ca[i]=x;
            int idx=geti(cb[i]);
            update(1,1,m,idx,delta);//单点更新
        }else{
            int ob=cb[i],nb=x;
            if(ob!=nb){
                int oi=geti(ob);
                update(1,1,m,oi,-ca[i]);//删去旧位置
                int ni=geti(nb);
                update(1,1,m,ni,ca[i]);//加上新位置
                cb[i]=nb;
            }
        }
        cout<<ans[1]<<"\n";
    }
    return 0;
}
```

---

### 题解 9：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：DYYqwq（UID 719978）
- 发布时间：2026-07-19 17:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tdfi12gq

不久前刚复习完 FHQ Treap，于是场切了。

拿到这个题目第一个贪心的思路是 $B$ 一定降序，因为等待的时间写点别的信肯定是不劣的，因此要最小化没用的时间，那这不就是 $\sum A+ \min B$ 吗？但是考虑一个 B 很大的值，可能它被排在第一个做，但是收到回信也是最后一个，那我是不是对于每个点取个 $\max$ 就行了。

于是思路就很明朗了，首先按照 $B$ 降序排序，答案就是 $\max_{k=1}^{k=n} (\sum_{i=1}^{k} A+B_k)$。

维护可以用一颗 FHQ Treap，用 $(B,id)$ 排序（因为 $B$ 相同时不能随便排，这里按照 $id$ 升序了）。平衡树内维护 $A$ 表示当前点对应的 $A$ 值，$sumA$ 表示控制区间内的 $A$ 的和，同时维护答案 $mx$，`pushup` 时将左子树、左子树并上当前点以及左子树并上当前点再并上右子树，这三者取最大值即可。

细节请参考代码。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
struct P
{
	int B , id;
	bool operator < (const P &qwq) const
	{
		if(B == qwq.B) return id < qwq.id;
		return B > qwq.B;
	}
};
struct node
{
	int A; P x; int sz , ls , rs , sumA , mx;
	// mx = max(sumA + B)
}tr[200010];
int cnt , rt;
int new_node(int A , P x)
{
	tr[++ cnt] = {A , x , 1 , 0 , 0 , A , A + x.B};
	return cnt;
}
void pushup(int p)
{
	tr[p].sz = tr[tr[p].ls].sz + tr[tr[p].rs].sz + 1;
	tr[p].sumA = tr[tr[p].ls].sumA + tr[tr[p].rs].sumA + tr[p].A;
	tr[p].mx = max({tr[tr[p].ls].mx , tr[tr[p].ls].sumA + tr[p].A + tr[p].x.B , tr[tr[p].ls].sumA + tr[p].A + tr[tr[p].rs].mx});
}
void split(int p , int &l , int &r , P x)
{
	if(!p) return l = r = 0 , void();
	if(x < tr[p].x) r = p , split(tr[p].ls , l , tr[p].ls , x);
	else l = p , split(tr[p].rs , tr[p].rs , r , x);
	pushup(p);
}
mt19937 rnd(random_device{}());
int merge(int l , int r)
{
	if(!l || !r) return l | r;
	if(rnd() % (tr[l].sz + tr[r].sz) < (unsigned int)tr[l].sz)
	{
		tr[l].rs = merge(tr[l].rs , r);
		pushup(l);
		return l;
	}
	else
	{
		tr[r].ls = merge(l , tr[r].ls);
		pushup(r);
		return r;
	}
}
void del(int B , int id)
{
	int u = 0 , v = 0 , w = 0;
	split(rt , u , v , (P){B , id});
	split(u , u , w , (P){B , id - 1});
	// w;
	rt = merge(u , v);
}
void insert(int A , int B , int id)
{
	int u = 0 , v = 0;
	split(rt , u , v , (P){B , id});
	int p = new_node(A , (P){B , id});
	rt = merge(u , merge(p , v));
}
int n , q , a[100010] , b[100010];
signed main()
{
	scanf("%lld%lld" , &n , &q);
	for(int i = 1 ; i <= n ; i ++) scanf("%lld" , &a[i]);
	for(int i = 1 ; i <= n ; i ++) scanf("%lld" , &b[i]);
	for(int i = 1 ; i <= n ; i ++) insert(a[i] , b[i] , i);
	while(q --)
	{
		int op , i , x; scanf("%lld%lld%lld" , &op , &i , &x);
		if(op == 1)
		{
			del(b[i] , i);
			a[i] = x;
			insert(a[i] , b[i] , i);
		}
		if(op == 2)
		{
			del(b[i] , i);
			b[i] = x;
			insert(a[i] , b[i] , i);
		}
		printf("%lld\n" , tr[rt].mx);
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc467_f

- 作者：gavinliu266（UID 694360）
- 发布时间：2026-07-18 22:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wftfczn4

# 思路
首先，要动态求的问题有一个结论，似乎还是原题，但是我没有找到。

结论是：将 $B$ 降序排序，答案一定最小。

证明：首先，这个问题等价于，让 $C_x=\sum \limits _{i=1} ^x a_i$，最小化 $\max \{ C_i+B_i \}$。考虑 $i<j$，$B_i<B_j$，则 $C_i<C_j$，贡献为 $C_j+B_j$，而交换位置后，$C_i^{\prime}<C_j$，所以 $C_i^{\prime}+B_j<C_j+B_j$，同时 $C_j ^{\prime}+B_i=C_j+B_i<C_j+B_j$，所以交换可以使这两个的贡献更优，一定不劣。

因此，当所有 $i<j$ 都满足 $B_i \geq B_j$ 时，即 $B$ 降序排序时答案最小。

接着就可以离线，离散化，然后用线段树维护，时间复杂度 $O((n+q) \log (n+q))$。

然而当时写这题时猛然忘了还可以这样，所以就直接平衡树了，时间复杂度 $O((n+q) \log n)$。

平衡树解法：用平衡树维护 **操作顺序**，改变 $A_i$，就暴力 pushup 到根，改变 $B_i$ 就先删掉节点，再插入回去。

不过本题对平衡树的要求相对来说更低，所以写起来可以省略一些东西，还可以获得更好的常数。

# 代码实现
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 1e5 + 5;
int ch[N][2], fa[N], rt;
ll d[N], tag[N], a[N], b[N], sa[N];
void pushup(int p) {
    d[p] = max(d[ch[p][0]], sa[ch[p][0]] + a[p] + max(b[p], d[ch[p][1]]));
    sa[p] = sa[ch[p][0]] + sa[ch[p][1]] + a[p];
}
int gt(int p) { return ch[fa[p]][1] == p; }
void rotate(int p) {
    int y = fa[p], z = fa[y], o = gt(p);
    ch[z][gt(y)] = p, fa[p] = z;
    ch[y][o] = ch[p][!o], fa[ch[p][!o]] = y;
    ch[p][!o] = y, fa[y] = p;
    pushup(y), pushup(p);
}
void splay(int p) {
    for(int f; (f = fa[p]); rotate(p))
        if(fa[f]) rotate(gt(f) == gt(p) ? f : p);
    rt = p;
}
int merge(int x, int y) {
    if(!x || !y) return x + y;
    while(ch[y][0]) y = ch[y][0];
    splay(y);
    ch[y][0] = x, fa[x] = y;
    pushup(y);
    return y;
}
void insert(int p) {
    if(!rt) {
        rt = p;
        pushup(p);
        return;
    }
    int t = rt;
    while(ch[t][b[p] < b[t]]) t = ch[t][b[p] < b[t]];
    ch[t][b[p] < b[t]] = p;
    fa[p] = t;
    int pt = p;
    while(p)
        pushup(p), p = fa[p];
    splay(pt);
}
void remove(int p) {
    splay(p);
    fa[ch[p][0]] = fa[ch[p][1]] = 0;
    rt = merge(ch[p][0], ch[p][1]);
    ch[p][0] = ch[p][1] = 0;
}
int n, q, id[N];
int main() {
    scanf("%d%d", &n, &q);
    for(int i = 1; i <= n; ++i) scanf("%lld", &a[i]);
    for(int i = 1; i <= n; ++i) {
        scanf("%lld", &b[i]);
        id[i] = i; 
    }
    sort(id + 1, id + n + 1, [](int x, int y) { return b[x] > b[y]; });
    for(int i = 1; i < n; ++i)
        ch[id[i]][1] = id[i + 1], fa[id[i + 1]] = id[i];
    for(int i = n; i >= 1; --i)
        pushup(id[i]);
    rt = id[1];
    while(q--) {
        int op, x; ll y;
        scanf("%d%d%lld", &op, &x, &y);
        if(op == 1) {
            a[x] = y;
            int tx = x;
            while(x) pushup(x), x = fa[x];
            splay(tx);
        } else {
            remove(x);
            b[x] = y;
            insert(x);
        }
        printf("%lld\n", d[rt]);
    }
}
```

这里相较于赛时代码改了一点内容，因为我当时没有处理空节点插入，直接特判 $n=1$ 过的。

赛时记录：[https://atcoder.jp/contests/abc467/submissions/77634358](https://atcoder.jp/contests/abc467/submissions/77634358)。

---

### 题解 11：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：chenyongxi3（UID 1047464）
- 发布时间：2026-07-19 11:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bsyy16l1

[更好的阅读体验](https://blog.jqcyx.qzz.io/p/%E9%A2%98%E8%A7%A3at_abc467_f/)

最后一分钟场切。

首先我们知道答案按 $B$ 降序排序一定最优。证明？扔个官方证明吧。

:::success[证明]

假设按顺序 $P_1,P_2,\dots,P_N$ 给公司写信是最优的。  
假设对某个 $i$ 有 $B_{P_i} \lt B_{P_{i+1}}$。  
令 $S=\sum_{j=1}^{i-1}{A_{P_j}}$。  
交换 $P_i$ 和 $P_{i+1}$ 后，公司 $P_i$ 收到邮件的时间从 $S+A_{P_i}+B_{P_i}$ 变为 $S+A_{P_{i+1}}+A_{P_i}+B_{P_i}$，  
公司 $P_{i+1}$ 收到邮件的时间从 $S+A_{P_{i+1}}+B_{P_{i+1}}$ 变为 $S+A_{P_{i+1}}+A_{P_i}+B_{P_{i+1}}$。  
则  
$\max(S+A_{P_i}+B_{P_i},S+A_{P_i}+A_{P_{i+1}}+B_{P_{i+1}}) \\ =S+A_{P_i}+A_{P_{i+1}}+B_{P_{i+1}}\\ \gt \max(S+A_{P_{i+1}}+A_{P_i}+B_{P_i},S+A_{P_{i+1}}+B_{P_{i+1}}),$  
因此交换后不会增加收到所有邮件所需的时间。我们还看到，若 $B_{P_i}=B_{P_{i+1}}$，则交换 $P_i$ 和 $P_{i+1}$ 不影响所需时间。因此，按 $B$ 的降序写信是最优的。

:::

设最优顺序为 $p_1,p_2,p_3,\ldots,p_n$。

现在考虑对于一个询问，答案即

$$\max_{i=1}^n [(\sum_{j=1}^{i-1}B_{p_j}) + A_{p_i}]$$

发现式子里竟然有区间最大值！同时我们又要进行单点修改，不妨使用线段树。

考虑节点维护以下信息：

- $maxv$：区间答案

- $sum$：区间元素和

两个节点信息合并：

$$sum=sum_L+sum_R$$

$$maxv=\max(maxv_L,sum_L+maxv_R)$$

由于 $B_i$ 比较大，还需要离散化。但这引入了一个新问题：由于修改 2 可能导致 $B_i$ 在排序后的数组中的位置移动，我们还需要在离散化的时候顺便把操作 2 可能用到的位置也预留下来。

:::success[code]

使用了 AtCoder Library。

```cpp
#include<bits/stdc++.h>
#include<atcoder/segtree>
using namespace std;
using namespace atcoder;
typedef long long ll;
struct ND{
	ll sum,maxv;
}; 
ND op(ND x,ND y){
	return {x.sum+y.sum,max(x.sum+y.maxv,x.maxv)}; 
}
ND e(){
	return {0,0};
}
int n,q,m;
int a[100005],b[100005];
bool cmp(pair<ll,int> a,pair<ll,int> b){
	if(a.first!=b.first)return a.first>b.first;
	return a.second>b.second;
}
struct QUERY{
	int op,i;
	ll x;
}que[100005];
vector<pair<ll,int> > ys;
int getpos(ll b,int id){
	ll t=lower_bound(ys.begin(),ys.end(),make_pair(b,id),greater<pair<ll,int> >())-ys.begin();
	return t;
}
int main(){
	scanf("%d%d",&n,&q);
	for(int i=1;i<=n;i++)scanf("%d",a+i);
	for(int i=1;i<=n;i++)scanf("%d",b+i);
	for(int i=1;i<=n;i++)ys.push_back({b[i],i});
	for(int i=1;i<=q;i++){
		scanf("%d%d%lld",&que[i].op,&que[i].i,&que[i].x);
		if(que[i].op==2)ys.push_back({que[i].x,que[i].i});
	}
	sort(ys.begin(),ys.end(),cmp);
	ys.erase(unique(ys.begin(),ys.end()),ys.end());
	m=ys.size();
	segtree<ND,op,e>seg(m);
	for(int i=1;i<=n;i++){
		int pos=getpos(b[i],i);
		seg.set(pos,{a[i],a[i]+b[i]});
	}
	for(int i=1;i<=q;i++){
		int qi=que[i].i;
		ll qx=que[i].x;
		if(que[i].op==1){
			a[qi]=qx;
			int pos=getpos(b[qi],qi);
			seg.set(pos,{a[qi],a[qi]+b[qi]});
		}else{
			int pos=getpos(b[qi],qi);
			seg.set(pos,e());
			b[qi]=qx;
			pos=getpos(b[qi],qi);
			seg.set(pos,{a[qi],a[qi]+b[qi]});
		}
		printf("%lld\n",seg.all_prod().maxv);
	}
	return 0;
}
```

:::

---

### 题解 12：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-07-19 12:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1jq6ds2g

不难的题吧。

考虑没有修改怎么做。假设我们已经确定了一个完成顺序，显然总时间为 $\max_{i=1}^n\{s_i+b_i\}$，其中 $s_i=\sum_{j=1}^ia_i$。

考虑一个贪心：因为 $s_i$ 单调上升，所以按照 $b_i$ 降序排序来确定顺序一定不劣。

那么这个下标就不重要了。我们以 $b_i$ 为下标，建一个值域线段树维护答案。

考虑如何和合并答案。对于左儿子，它的答案需要加上右儿子内 $a_i$ 的和，右儿子就是直接贡献。

于是我们只需要维护：

- 区间内的答案。
- 区间内的 $a_i$ 和。
- 区间内有无数字。

这个值域显然是要离散化的。时间复杂度 $O(n\log n)$。

:::success[AC code] 
```cpp
const int N=4e5+8;
int n,m;
int a[N],b[N];
int len,v[N*2];
struct que {
	int op,pos,x;
}q[N];
struct SGT {
#define ls o<<1
#define rs o<<1|1
#define mid ((l+r)>>1)
	int sum[N<<2],mx[N<<2],cnt[N<<2];
	//所有 a_i 之和，这个区间的 mx_i,，
	void upd(int o,int l,int r,int pos,int val,int c) {
		if(l==r) {
			cnt[o]+=c;
			sum[o]+=val;
			if(cnt[o]) mx[o]=sum[o]+v[l];
			else mx[o]=0;
			return ;
		}
		if(pos<=mid) upd(ls,l,mid,pos,val,c);
		else upd(rs,mid+1,r,pos,val,c);
		sum[o]=sum[ls]+sum[rs];
		mx[o]=max(mx[ls]+sum[rs],mx[rs]);
	}
}sgt;
signed main()
{
	n=read();m=read();
	rep(i,1,n) a[i]=read();
	rep(i,1,n) v[++len]=b[i]=read();
	rep(i,1,m) {
		q[i].op=read();
		q[i].pos=read();
		q[i].x=read();
		v[++len]=q[i].x;
	}
	sort(v+1,v+len+1);
	len=unique(v+1,v+len+1)-v-1;
	rep(i,1,n) {
		b[i]=lower_bound(v+1,v+len+1,b[i])-v;
		sgt.upd(1,1,len,b[i],a[i],1);		
	}
	rep(i,1,m) {
		int pos=q[i].pos;
		q[i].x=lower_bound(v+1,v+len+1,q[i].x)-v;
		if(q[i].op==1) {
			sgt.upd(1,1,len,b[pos],v[q[i].x]-a[pos],0);
			a[pos]=v[q[i].x];
		}
		else {	
			sgt.upd(1,1,len,b[pos],-a[pos],-1);
			b[pos]=q[i].x;
			sgt.upd(1,1,len,b[pos],a[pos],1);
		}
		cout<<sgt.mx[1]<<"\n";
	}
	return 0;
}
```
:::

---

### 题解 13：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：_Yonder_（UID 696078）
- 发布时间：2026-07-19 10:09
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tvw6p0tz

拉拉题。

首先贪心策略肯定是先做 $b_i$ 大的，证明：

若是 $\sum\limits_{j<i} a_j+\max\{a_i+b_i,a_i+a_{i+1}+b_{i+1}\}>\sum\limits_{j<i} a_j+\max\{a_{i+1}+b_{i+1},a_i+a_{i+1}+b_{i}\}$ 肯定交换 $i,i+1$ 更优。

$$\max\{a_i+b_i,a_i+a_{i+1}+b_{i+1}\}>\max\{a_{i+1}+b_{i+1},a_i+a_{i+1}+b_{i}\}$$

当 $b_i<a_{i+1}+b_{i+1}$ 时：
$$a_i+a_{i+1}+b_{i+1}>a_{i+1}+\max\{b_{i+1},a_i+b_{i}\}$$
$$a_i>\max\{0,a_i+b_{i}-b_{i+1}\}$$
$$a_i>a_i+b_{i}-b_{i+1}$$
$$b_{i+1}>b_{i}$$

当 $b_i\ge a_{i+1}+b_{i+1}$ 时：
$$a_i+b_i>a_{i+1}+\max\{b_{i+1},a_i+b_i\}$$
$$0>a_{i+1}+\max\{b_{i+1}-a_i-b_i,0\}$$
$$\min\{a_i+b_i-b_{i+1},0\}>a_{i+1}$$
$$0>a_{i+1}$$

显然不成立，所以 $b_i\ge b_{i+1}$ 是最优策略。

于是就可以用动态开点线段树维护 $a_i$ 的前缀和，和 $\max\{b_i+\sum\limits_{j\le i}a_j\}$ 了。

---

### 题解 14：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-07-19 13:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/30v92bme

upd on 26/07/25：修复了一处表述错误。

## 题意简述
给定序列 $\{a_n\}$ 和 $\{b_n\}$。每次执行单点修改，然后求所有的 $1 \sim n$ 的排列 $\{p_n\}$ 中下式的最小值：

$$\max_{i=1}^n (\sum_{j=1}^i a_{p_j}) + b_{p_i}$$

## 思路
先证明引理：最优的排列 $\{p_n\}$，一定是 $1 \sim n$ 按照 $b_i$ 降序排列得到的排列。

::::info[证明]{open}
由于交换相邻两项不会对前后产生任何影响，不妨考虑只存在两项的情况。

假设存在相邻两项 $(a_1,b_1)$ 和 $(a_2,b_2)$ 满足 $b_1 < b_2$，则当前答案为 $\max \{a_1+b_1,a_1+a_2+b_2\}$，交换后答案为 $\max \{a_2+b_2,a_1+a_2+b_1\}$。

由于 $a_2+b_2$ 和 $a_1+a_2+b_1$ 均小于 $a_1+a_2+b_2$，故该方案一定不劣。

实际上，$b_i$ 相同时 $a_i$ 没有必要排序，因为能产生实际贡献的只有最远的那个点。
::::

由于在一般的序列上实时改变位置不好做，考虑使用平衡树。以 $b_i$ 为第一键值，$a_i$ 为第二键值构建平衡树。由于是 $b_i$ 倒序，我们令左子树的键值均要大于右子树。

考虑如何 `push_up`。我们每一个节点要记录子树 $a_i$ 之和 $s_u$ 和答案 $mx_u$ 两个额外信息。更新 $u$ 结点的答案时：

- 若最优点在左子树 $l$，则没有额外附加值，答案为 $mx_l$。
- 若最优点是该结点本身，则左子树和它本身产生了 $s_l + a_u$ 的额外贡献，答案为 $s_l + a_u + b_u$。
- 若最优点在右子树，则左子树和该结点产生了 $s_l + a_u$ 的额外贡献，答案为 $s_l + a_u + mx_r$。

剩下的套模板即可，答案就是根结点 $rt$ 的答案 $mx_{rt}$。时间复杂度 $O((n+q) \log n)$，空间复杂度 $O(n + q)$。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
mt19937 rng(173699);
int n, q;
struct node {
  ll a, b;
  unsigned pri;
  int siz, ls, rs;
  ll ans, sa;
  node(ll _a = 0, ll _b = 0, unsigned p = 0, int s = 0, int l = 0, int r = 0,
       ll a = 0, ll _s = 0)
      : a(_a), b(_b), pri(p), siz(s), ls(l), rs(r), ans(a), sa(_s) {}
};
struct Treap {
  node tree[200007];
  int cur = 0;
  int rt = 0;
  int newnode(ll a, ll b) {
    tree[++cur] = node(a, b, rng(), 1, 0, 0, a + b, a);
    return cur;
  }
  void push_up(int u) {
    tree[u].siz = tree[tree[u].ls].siz + 1 + tree[tree[u].rs].siz;
    tree[u].ans =
        max({tree[tree[u].ls].ans, tree[tree[u].ls].sa + tree[u].a + tree[u].b,
             tree[tree[u].ls].sa + tree[u].a + tree[tree[u].rs].ans});
    tree[u].sa = tree[tree[u].ls].sa + tree[u].a + tree[tree[u].rs].sa;
  }
  void split(int u, ll a, ll b, int &l, int &r) {
    if (!u) {
      l = r = 0;
      return;
    } else if (tree[u].b > b || (tree[u].b == b && tree[u].a >= a)) {
      l = u;
      split(tree[u].rs, a, b, tree[u].rs, r);
    } else {
      r = u;
      split(tree[u].ls, a, b, l, tree[u].ls);
    }
    push_up(u);
  }
  int merge(int l, int r) {
    if (!l || !r)
      return l | r;
    else if (tree[l].pri > tree[r].pri) {
      tree[l].rs = merge(tree[l].rs, r);
      push_up(l);
      return l;
    } else {
      tree[r].ls = merge(l, tree[r].ls);
      push_up(r);
      return r;
    }
  }
  void insert(ll a, ll b) {
    int l, r;
    split(rt, a, b, l, r);
    rt = merge(l, merge(newnode(a, b), r));
  }
  void erase(ll a, ll b) {
    int l, mid, r;
    split(rt, a, b, l, r);
    split(l, a + 1, b, l, mid);
    mid = merge(tree[mid].ls, tree[mid].rs);
    rt = merge(l, merge(mid, r));
  }
  ll query() { return tree[rt].ans; }
} t;
ll a[100007];
ll b[100007];
int op, idx;
ll x;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> q;
  for (int i = 1; i <= n; i++)
    cin >> a[i];
  for (int i = 1; i <= n; i++) {
    cin >> b[i];
    t.insert(a[i], b[i]);
  }
  while (q--) {
    cin >> op >> idx >> x;
    t.erase(a[idx], b[idx]);
    if (op == 1)
      a[idx] = x;
    else if (op == 2)
      b[idx] = x;
    t.insert(a[idx], b[idx]);
    cout << t.query() << '\n';
  }
}
```

---

### 题解 15：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：__biu_biu_biu__（UID 1238483）
- 发布时间：2026-07-19 10:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ekixu08y

## 题外话
35min 切了 ABCDF，75min 切了 ABCDEF。我在干什么。

## 题意
有 $n$ 个公司，每个公司有 $a_i,b_i$ 两个值，表示给第 $i$ 家公司写求职信需要 $a_i$ 分钟，会在 $b_i$ 分钟后送达。他可以任意安排写信的顺序，但不能一次同时写多封信。求最早收到所有来信的时间。

$a_i,b_i$ 会动态改变。对于每次改变都求出这个值。

## 题解
我们可以先找出贪心策略。

假设有两家公司 $i$ 和 $j$，如果先写 $i$ 的，再写 $j$ 的，则最长时间为 $\max(a_i+b_i,a_i+a_j+b_j)$。如果先写 $j$ 再写 $i$，则为 $\max(a_j+b_j,a_j+a_i+b_i)$。

假设 $b_i<b_j$，则有 $a_i+b_i< a_j+a_i+b_i,a_i+a_j+b_j<a_j+a_i+b_i$。因此 $\max(a_i+b_i,a_i+a_j+b_j)<a_j+a_i+b_i$，所以将 $i$ 先写信是更优的。

我们按 $b_i$ 的值最小到大排序，故答案为 $\max\limits_{1\le i\le n}\sum\limits_{1\le j\le i}a_j+b_i$。

我们需要高效的处理修改 $a_i,b_i$ 的操作。不妨假设一次修改操作等同于将原来的 $i$ 公司删除，然后增加一个新公司，还要按 $b$ 排序，这让我们想到使用 FHQ-treap。

FHQ-treap 按 $b$ 的大小进行分裂，然后转移时维护子树 $a$ 的和 $sum$，答案为 $\max(ans_{ls},ans_{rs}+sum_{ls},sum_{ls}+a_x+b_x)$。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int S = 1e6 + 5; 
struct fhq {
	int ls, rs, id;       
	ll x, y, sum, ans;  
	int pri, siz;       
};
fhq tree[S];
int tsiz, root;       
int newnode(int id, ll x, ll y) {
	tsiz++;
	tree[++tsiz] = {0, 0, id, x, y, x, x + y, rand(), 1};
	return tsiz;
}
void update(int u) {
	if (!u) return;
	tree[u].sum = tree[u].x + tree[tree[u].ls].sum + tree[tree[u].rs].sum;
	tree[u].ans = max({tree[u].x + tree[tree[u].ls].sum + tree[u].y, tree[tree[u].ls].ans, tree[u].x + tree[tree[u].ls].sum + tree[tree[u].rs].ans});
	tree[u].siz = 1 + tree[tree[u].ls].siz + tree[tree[u].rs].siz;
}
bool cmp(int u, ll x, int y) {
	if (tree[u].y != x) return tree[u].y > x;
	return tree[u].id < y;
}
void split(int u, ll x, int y, int &L, int &R) {
	if (!u) {
		L = R = 0;
		return;
	}
	if (cmp(u, x, y)) { 
		L = u;
		split(tree[u].rs, x, y, tree[u].rs, R);
		update(L);
	} else {            
		R = u;
		split(tree[u].ls, x, y, L, tree[u].ls);
		update(R);
	}
}
int merge(int L, int R) {
	if (!L || !R) return L + R;
	if (tree[L].pri > tree[R].pri) {
		tree[L].rs = merge(tree[L].rs, R);
		update(L);
		return L;
	} else {
		tree[R].ls = merge(L, tree[R].ls);
		update(R);
		return R;
	}
}
int insert(int id, ll x, ll y) {
	int L = 0, R = 0;
	split(root, y, id, L, R);    
	int node = newnode(id, x, y);
	root = merge(merge(L, node), R);
	return node;
}
void erase(int id, ll y) {
	int L = 0, R = 0, M = 0;
	split(root, y, id, L, R); 
	split(R, y, id + 1, M, R);  
	root = merge(L, R);
}
const int N = 100005;
ll a[N], b[N];
int main() {
	tree[0] = {0, 0, 0, 0, 0, 0, 0, 0, 0};
	srand(time(0));
	int n, q;
	cin >> n >> q;
	for (int i = 1; i <= n; i++) cin >> a[i];
	for (int i = 1; i <= n; i++) cin >> b[i];
	for (int i = 1; i <= n; i++) insert(i, a[i], b[i]);
	while (q--) {
		int op, i; 
		ll x;
		cin >> op >> i >> x;
		if (op == 1)erase(i, b[i]), a[i] = x, insert(i, a[i], b[i]);
		else erase(i, b[i]), b[i] = x, insert(i, a[i], b[i]);
		cout << tree[root].ans << '\n';
	}
	return 0;
}
```
:::

---

### 题解 16：题解：AT_abc467_f [ABC467F] Email Scheduling Optimization

- 作者：David_H_（UID 238981）
- 发布时间：2026-07-19 09:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ozr0g5vh

## 题意

给定长度为 $n$ 的两个序列 $A=(a_i),B=(b_i)$。给定 $q$ 次查询，每次查询更改 $A,B$ 中的序列中的一个数。每次修改后，求
$$
\min_{\pi\in \mathfrak S_n}\left\{\max_{i\in [n]}\left\{b_i+\sum_{i\succeq j}a_j\right\}\right\}.
$$

这里 $i\succeq j$ 表示 $i$ 在置换 $\pi$ 下位于 $j$ 后（含相等）。

其中，$n\leq 10^5, q\leq 10^5, a_i,b_i\leq 10^9$。

## 思路

先思考不带修的情况。dp 不是很好设计状态，于是思考贪心怎么解决问题。

考虑交换相邻两个元素，不失一般性，设为 $1,2$ 两个元素，如果我们要求 $\max\{a_1+b_1, a_1+a_2+b_2\}\leq \max\{a_2+b_2,a_1+a_2+b_1\}$。简单推理得到一个充分条件 $a_1+a_2+b_2\leq a_1+a_2+b_1$，即 $b_2\leq b_1$。也就是说不断我们交换相邻两个使得 $b$ 降序肯定是**不劣**的操作。因此我们这里的 $\pi$ 就是按照 $b_i$ 降序排列得到的置换。这样我们就把 $\min$ 给扔掉了。

然后思考带修的情况。显然思考线段树，然后我们发现按照 $b$ 为坐标写一个动态开点线段树，维护子段和 `sum` 和当前所求的子段和加 $b_i$ 的最大值 `val` 就能满足要求。时间复杂度 $O(n\log V+q\log V)$，第一个 $n\log V$ 来源于开始的初始化操作。

## Code

我发现 python 真好用啊（逃

```py
import sys
from collections import defaultdict, deque, Counter
from itertools import accumulate, permutations, combinations
from heapq import heappush, heappop, heapify
from bisect import bisect_left, bisect_right
from functools import lru_cache
from copy import deepcopy

sys.setrecursionlimit(2000000)

input = sys.stdin.readline

INF = 10**30


class SegTree:
    class Node:
        def __init__(self, l, r):
            self.ls = None
            self.rs = None
            self.l = l
            self.r = r
            self.sum = 0
            self.val = -INF

    def __init__(self, l=1, r=10**9):
        self.root = self.Node(l, r)

    def get_sum(self, node):
        return node.sum if node else 0

    def get_val(self, node):
        return node.val if node else -INF

    def push_up(self, node):
        lsum = self.get_sum(node.ls)
        rsum = self.get_sum(node.rs)

        lval = self.get_val(node.ls)
        rval = self.get_val(node.rs)

        node.sum = lsum + rsum
        node.val = max(rval, rsum + lval)

    def add(self, node, pos, delta):
        if node.l == node.r:
            node.sum += delta
            if node.sum == 0:
                node.val = -INF
            else:
                node.val = node.sum + node.l
            return
        mid = (node.l + node.r) // 2
        if pos <= mid:
            if node.ls is None:
                node.ls = self.Node(node.l, mid)
            self.add(node.ls, pos, delta)
        else:
            if node.rs is None:
                node.rs = self.Node(mid + 1, node.r)
            self.add(node.rs, pos, delta)
        self.push_up(node)

    def update(self, pos, delta):
        self.add(self.root, pos, delta)

    def prod(self):
        return self.root.val


n, q = map(int, input().split())
aa = list(map(int, input().split()))
bb = list(map(int, input().split()))

seg = SegTree()

for a, b in zip(aa, bb):
    seg.update(b, a)

for _ in range(q):
    t, i, x = map(int, input().split())
    i -= 1

    if t == 1:
        seg.update(bb[i], x - aa[i])
        aa[i] = x

    else:
        seg.update(bb[i], -aa[i])
        seg.update(x, aa[i])
        bb[i] = x

    print(seg.prod())
```

---

