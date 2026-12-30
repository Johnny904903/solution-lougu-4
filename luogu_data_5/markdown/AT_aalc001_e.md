# AT_aalc001_e RGB

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 矩阵乘法
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_e

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1,A_2,\ldots,A_N)$，以及一个长度为 $N$ 的字符串 $S$，其中只包含字母 `R`、`G` 和 `B`。记 $S_i$ 表示字符串 $S$ 的第 $i$ 个字符。

共有 $Q$ 个操作，每个操作为以下两种类型之一：

- `1 i x`：将 $A_i$ 改为 $x$。
- `2 l r`：输出所有三元组 $(i,j,k)$ 满足 $l\leq i < j < k \leq r$ 且 $S_i,S_j,S_k$ 依次为 `R`、`G`、`B` 时，对其 $A_iA_jA_k$ 之和，结果对 $998244353$ 取模。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $Q$
> $A_1$ $A_2$ $\ldots$ $A_N$
> $S$
> $\mathrm{query}_1$
> $\mathrm{query}_2$
> $\vdots$
> $\mathrm{query}_Q$

每个操作（query）按以下两种格式之一给出：

> $1$ $i$ $x$

> $2$ $l$ $r$

## 输出格式

设 $q$ 为类型 $2$ 的操作数量。对于每个类型 $2$ 的操作，输出一行答案，第 $j$ 行对应输入中第 $j$ 个类型 $2$ 查询的结果。

## 样例

### 样例输入 #1

```text
5 5
1 2 3 4 5
RGBGB
2 1 5
1 2 10
2 1 5
2 2 4
2 1 3
```

### 样例输出 #1

```text
36
100
0
30
```

### 样例输入 #2

```text
3 5
1000000000 1000000000 1000000000
RGB
2 1 3
1 2 998244353
2 1 3
1 2 998244354
2 1 3
```

### 样例输出 #2

```text
747068572
0
716070898
```

## 提示

### 样例解释 1

对于第一个查询，满足条件的三元组有 $(1,2,3)$、$(1,2,5)$、$(1,4,5)$。它们的乘积之和为 $1\times2\times3+1\times2\times5+1\times4\times5=36$。

### 数据范围

- $1\leq N\leq 2\times 10^5$
- $1\leq Q\leq 2\times 10^5$
- $0\leq A_i\leq 10^9$
- $S$ 是长度为 $N$ 的，仅包含 `R`、`G`、`B` 的字符串。
- 对于类型 $1$ 查询，$1\leq i\leq N$，$0\leq x\leq 10^9$。
- 对于类型 $2$ 查询，$1\leq l\leq r\leq N$。
- 所有输入数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：AALC001E 题解&浅谈线段树(5)

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-10-14 10:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/oksqqc41

# 前言

这些文章同时都是 [AALC001](https://atcoder.jp/contests/aalc001) 的题解，因为该比赛只涉及普通线段树和带懒标线段树，所以文章中不会提及可持久化线段树、线段树分裂、线段树合并等高级线段树知识。

[AALC001A 题解&浅谈线段树(1)](/article/rweka9iu)

[AALC001B 题解&浅谈线段树(2)](/article/vjhyt42w)

[AALC001C 题解&浅谈线段树(3)](/article/yeugjc05)

[AALC001D 题解&浅谈线段树(4)](/article/b62j51wa)

本题是普通线段树的一个习题，所以直接进入题目。

[luogu link](/problem/AT_aalc001_e)

[atcoder link](https://atcoder.jp/contests/aalc001/tasks/aalc001_e)


# Solution

这题其实和 [D 题](/problem/AT_aalc001_d) 差不多，只不过维护的是 $sum_r,sum_g,sum_b,sum_{r,g},sum_{g,b},sum_{r,g,b}$。

这个也挺好合并的，根据乘法原理（设左儿子维护的是 $lsum_r,lsum_g,lsum_b,lsum_{r,g},lsum_{g,b},lsum_{r,g,b}$，右儿子维护的是 $rsum_r,rsum_g,rsum_b,rsum_{r,g},rsum_{g,b},rsum_{r,g,b}$）：

$$
\begin{cases}
\begin{aligned}
sum_r&=lsum_r+rsum_r\\
sum_g&=lsum_g+rsum_g\\
sum_b&=lsum_b+rsum_b\\
sum_{r,g}&=lsum_{r,g}+rsum_{r,g}+lsum_r \times rsum_g\\
sum_{g,b}&=lsum_{g,b}+rsum_{g,b}+lsum_g \times rsum_b\\
sum_{r,g,b}&=lsum_{r,g,b}+rsum_{r,g,b}+lsum_r \times rsum_{g,b}+lsum_{r,g} \times rsum_b
\end{aligned}
\end{cases}
$$

:::info[一个节点]
```cpp
struct node
{
    ll sumr,sumg,sumb,sumrg,sumgb,sumrgb;
    node operator+(node a) const
    {
        return {(sumr+a.sumr)%mod,(sumg+a.sumg)%mod,(sumb+a.sumb)%mod,(sumrg+a.sumrg+sumr*a.sumg%mod)%mod,(sumgb+a.sumgb+sumg*a.sumb%mod)%mod,(sumrgb+a.sumrgb+sumr*a.sumgb%mod+sumrg*a.sumb%mod)%mod}; // 合并方式
    }
}tr[maxn*4];
```
:::

对于我们要查询的区间，直接用区间查询的方法查询，但不可以直接加起来，因为块之间也有逆序对，所以也要查询 `node`，然后每次合并左右儿子的结果。

# Code

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef char ch;
typedef string str;
typedef double db;
typedef __int128 i128;
const ll inf=9e18,maxn=2e5+1,mod=998244353;
const i128 Inf=1e35;
ll n,a[maxn],q;
str s;
struct node
{
    ll sumr,sumg,sumb,sumrg,sumgb,sumrgb;
    node operator+(node a) const
    {
        return {(sumr+a.sumr)%mod,(sumg+a.sumg)%mod,(sumb+a.sumb)%mod,(sumrg+a.sumrg+sumr*a.sumg%mod)%mod,(sumgb+a.sumgb+sumg*a.sumb%mod)%mod,(sumrgb+a.sumrgb+sumr*a.sumgb%mod+sumrg*a.sumb%mod)%mod};
    }
}tr[maxn*4];
void pushup(ll u)
{
    tr[u]=tr[u*2]+tr[u*2+1]; 
}
void update(ll u,ll x,ch c)
{
    tr[u]={(c=='R')*x,(c=='G')*x,(c=='B')*x,0,0,0};
}
void build(ll u,ll l,ll r)
{
    if(l==r) return update(u,a[l],s[l]);
    ll mid=(l+r)/2;
    build(u*2,l,mid),build(u*2+1,mid+1,r),pushup(u);
}
void modify(ll u,ll l,ll r,ll pos,ll x)
{
    if(l==r) return update(u,x,s[l]);
    ll mid=(l+r)/2;
    if(pos<=mid) modify(u*2,l,mid,pos,x);
    else modify(u*2+1,mid+1,r,pos,x);
    pushup(u);
}
node query(ll u,ll l,ll r,ll ql,ll qr)
{
    if(ql<=l&&r<=qr) return tr[u];
    ll mid=(l+r)/2;
    node ans={0,0,0,0,0,0};
    if(ql<=mid) ans=ans+query(u*2,l,mid,ql,qr);
    if(qr>mid) ans=ans+query(u*2+1,mid+1,r,ql,qr);
    return ans;
} 
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
    cin>>n>>q;
    for(int i=1;i<=n;i++) cin>>a[i],a[i]%=mod;
    cin>>s,s=" "+s,build(1,1,n);
    while(q--)
    {
        ll op;
        cin>>op;
        if(op==1)
        {
            ll i,x;
            cin>>i>>x,modify(1,1,n,i,x%mod);
        }
        else
        {
            ll l,r;
            cin>>l>>r,cout<<query(1,1,n,l,r).sumrgb<<"\n";
        }
    }
}
```
:::

---

### 题解 2：题解：AT_aalc001_e RGB

- 作者：Kaede219（UID 1763359）
- 发布时间：2026-10-14 15:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nzp1uzcw

## 题意简述

有两种操作：

- `1 l x` :将 $A_i$ 替换为 $x$。

- `2 l r` :输出所有满足 $l\leq i\lt j\lt k\leq r$ 且 $S_i,S_j,S_k$ 依次为 `R`、`G`、`B` 的三元组 $(i,j,k)$ 中 $A_i + A_j + A_k$ 的和（对 $998244353$ 取模）。

## 思路

考虑使用线段树维护以下这几个数的值：

- 区间中 `R` 位置的权值总和。
- 区间中 `G` 位置的权值总和。
- 区间中 `B` 位置的权值总和。
- 区间中 `RG` 作为子序列的权值总和。
- 区间中 `GB` 作为子序列的权值总和。
- 区间内满足条件的所有三元组的权值总和。
 
这样，我们就可以合并两棵子树的信息了。

前三个信息可以直接将左右子树的权值总和相加。

第四和第五个信息在将左右子树的权值总和相加还要考虑第一个字母在左子树，第二个字母在右子树的情况。

具体地，一个区间中 `RG` 的出现次数等于左子树中 `RB` 的权值总和加上右子树中 `RG` 的权值总和再加上左子树中 `R` 权值总和与右子树中 `G` 权值总和的积。

同理，也可以通过左右子树的信息推断出该区间 `GB` 的出现次数。这部分读者可以尝试自己实现。

求出所有三元组的权值总和的方法：我们可以先在答案中累加上左右子树中满足条件的三元组权值总和，然后再考虑 `R` 在左子树，`GB` 在右子树与 `RG` 在左子树，`B` 在右子树这两种情况。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=2e5+10;
const int mod=998244353;
struct node
{
    int num=0;//逆序对个数
    int sum0=0,sum1=0,sum2=0;
	int Sum1=0,Sum2=0;//Sum1表示RG子序列的出现个数，Sum2表示GB子序列的出现个数
}tre[4*maxn];
int a[maxn];
string s;
node pushup(node x,node y) //合并左右子树信息
{
    node ans;
	ans.sum0+=(x.sum0+y.sum0)%mod;
	ans.sum0%=mod;//记得取模
    ans.sum1+=(x.sum1+y.sum1)%mod;
	ans.sum1%=mod;
	ans.sum2+=(x.sum2+y.sum2)%mod;
	ans.sum2%=mod;
	ans.Sum1+=(x.Sum1+y.Sum1)%mod;
	ans.Sum1%=mod;
	ans.Sum1+=(x.sum0*y.sum1)%mod;//左边是R，右边是G
	ans.Sum1%=mod;
	ans.Sum2+=(x.Sum2+y.Sum2)%mod;
	ans.Sum2%=mod;
	ans.Sum2+=(x.sum1*y.sum2)%mod;//左边是G，右边是B
	ans.Sum2%=mod;
	ans.num+=(x.num+y.num)%mod;//合并左右子树的值
	ans.num%=mod;
	ans.num+=(x.sum0*y.Sum2)%mod;//考虑左边是R，右边是GB
	ans.num%=mod;
	ans.num+=(x.Sum1*y.sum2)%mod;//考虑左边是RG，右边是B
	ans.num%=mod;
    return ans;
}
void build(int id,int l,int r)//建树
{
    if(l==r)
    {
        tre[id].num=0;
        if(s[l]=='R')
            tre[id].sum0=a[l];
        if(s[l]=='G')
            tre[id].sum1=a[l];
        if(s[l]=='B')
            tre[id].sum2=a[l];
        return;
    }
    int mid=(l+r)/2;
    build(id*2,l,mid);
    build(id*2+1,mid+1,r);
    tre[id]=pushup(tre[id*2],tre[id*2+1]);//合并信息
}
void modify(int id,int l,int r,int x,int y)
{
    if(l==r)//递归到叶子结点修改
    {
        tre[id].num=tre[id].sum0=tre[id].sum1=tre[id].sum2=0;
        if(s[l]=='R')
            tre[id].sum0=y;
        if(s[l]=='G')
            tre[id].sum1=y;
        if(s[l]=='B')
            tre[id].sum2=y;
        return;
    }
    int mid=(l+r)/2;
    if(x<=mid)
        modify(id*2,l,mid,x,y);
    else
        modify(id*2+1,mid+1,r,x,y);
    tre[id]=pushup(tre[id*2],tre[id*2+1]);
}
node query(int id,int l,int r,int ql,int qr)//查询
{
    node ans;
    if(r<ql||qr<l)//与查询区间不交
        return ans;
    if(l>=ql&&r<=qr)//被查询区间包含
        return tre[id];
    int mid=(l+r)/2;
    return pushup(query(id*2,l,mid,ql,qr),query(id*2+1,mid+1,r,ql,qr));
}
int n,m;
int op;
int l,r;
signed main()
{
    cin>>n>>m;
    for (int i=1;i<=n;i++)
        cin>>a[i];
	cin>>s;
	s=" "+s;
    build(1,1,n);//建树
    while(m--)
    {
        cin>>op;
        if(op==1)
        {
            cin>>l>>r;
            modify(1,1,n,l,r);//单点修改
        }
        else
        {
            cin>>l>>r;
            cout<<query(1,1,n,l,r).num<<endl;
        }
    }
}
```

---

### 题解 3：题解：AT_aalc001_e RGB

- 作者：_Sorasaki_Hina_（UID 1348272）
- 发布时间：2026-10-13 16:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rm15mc56

数列的每个位置有一个固定的颜色，为 `R`，`G`，`B` 的一种。

两种操作：

1. 单点修改（修改的是这个位置的数值）。
2. 求 $\sum a_ia_ja_k$，满足 $l\le i<j<k \le r$ 且 $s_i=$ `R`，$s_j=$ `G`，$s_k=$ `B`。

### sol

线段树内维护 $6$ 个信息：

1. 区间颜色为 `R`,`G`,`B` 的权值和 $r,g,b$；
2. 区间内 $\sum a_ia_j=rg$，满足 $i<j$ 且 $s_i=$ `R`，$s_j=$ `G`；
3. 区间内 $\sum a_ja_k=gb$，满足 $j<k$ 且 $s_j=$ `G`，$s_k=$ `B`；
4. 区间内答案 $rgb$；

考虑左右子树合并：

- $r,g,b$ 是容易的，左右相加即可；
- $rg_u=rg_{ls(u)}+rg_{rs(u)}+r_{ls(u)}g_{rs(u)}$；
- $gb_u=gb_{ls(u)}+gb_{rs(u)}+g_{ls(u)}b_{rs(u)}$；
- $rgb_u=rgb_{ls(u)}+rgb_{rs(u)}+rg_{ls(u)}b_{rs(u)}+r_{ls(u)}gb_{rs(u)}$；

然后点修区查都是容易的。

注意取模。

### code

```cpp
const int N = 2e5 + 5 ;
const int MOD = 998244353 ;
int n,q ;
ll a[N] ;
char s[N] ;
class ST {
private :
#define mid ((l + r) >> 1)
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)
	struct st {
		ll r,g,b,rg,gb,rgb ;
		st () {r = g = b = rg = gb = rgb = 0 ;}
	}t[N << 2] ;
	inline st merge (const st &a,const st &b) {
		st c ;
		c.r = (a.r + b.r) % MOD ;
		c.g = (a.g + b.g) % MOD ;
		c.b = (a.b + b.b) % MOD ;
		c.rg = (a.rg + b.rg + a.r * b.g) % MOD ;
		c.gb = (a.gb + b.gb + a.g * b.b) % MOD ;
		c.rgb = (a.rgb + b.rgb + a.r * b.gb + a.rg * b.b) % MOD ;
		return c ;
	}
	inline void set_leaf (fi u,fi pos,fl val) {
		t[u] = st() ;
		if (s[pos] == 'R') t[u].r = val % MOD ;
		else if (s[pos] == 'G') t[u].g = val % MOD ;
		else if (s[pos] == 'B') t[u].b = val % MOD ;
	}
	inline void pushup (fi u) {
		t[u] = merge(t[ls(u)],t[rs(u)]) ;
	}
public :
	inline void build (fi u,fi l,fi r) {
		if (l == r) {
			set_leaf(u,l,a[l]) ;
			return ;
		}
		build(ls(u),l,mid),build(rs(u),mid + 1,r) ;
		pushup(u) ;
	}
	inline void update (fi u,fi l,fi r,fi x,fl k) {
		if (l == r) {
			set_leaf(u,x,k) ;
			return ;
		}
		if (x <= mid) update(ls(u),l,mid,x,k) ;
		else update(rs(u),mid + 1,r,x,k) ;
		pushup(u) ;
	}
	inline st query (fi u,fi l,fi r,fi L,fi R) {
		if (L <= l && r <= R) return t[u] ;
		if (R <= mid) return query(ls(u),l,mid,L,R) ;
		if (L > mid) return query(rs(u),mid + 1,r,L,R) ;
		return merge(query(ls(u),l,mid,L,R),query(rs(u),mid + 1,r,L,R)) ;
	}
#undef mid
#undef ls
#undef rs
} ;
ST T ;
inline void solve () {
	read(n,q) ;
	for (re int i = 1 ; i <= n ; ++i) read(a[i]) ;
	scanf("%s",s + 1) ;
	T.build(1,1,n) ;
	while (q--) {
		re int op,l,r,x ;
		re ll k ;
		read(op) ;
		if (op == 1) {
			read(x,k) ;
			a[x] = k ;
			T.update(1,1,n,x,k) ;
		}
		if (op == 2) {
			read(l,r) ;
			write(T.query(1,1,n,l,r).rgb,endl) ;
		}
	}
}
signed main () {
	solve() ;
	return 0 ;
}
```

---

### 题解 4：题解：AT_aalc001_e RGB

- 作者：starowo（UID 1253524）
- 发布时间：2026-10-13 21:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xx6tq6p3

我们可以使用线段树。

一个线段树上的区间答案该如何统计？考虑对于一个树节点的答案，有以下几种可能：

1. 左区间现成的 `RGB`。
2. 右区间现成的 `RGB`。
3. 左区间的 `RG` 连上右区间的 `B`。
4. 左区间的 `R` 连上右区间的 `GB`。

同样的，`RG`/`GB` 也有几种可能：

1. 左区间现成的 `RG`/`GB`。
2. 右区间现成的 `RG`/`GB`。
3. 左区间的 `R`/`G` 连上右区间的 `G`/`B`。

对于每个线段树节点，维护它的 `R`、`G`、`B`、`RG`、`GB`、`RGB` 信息即可。

实现有点细节。

[代码](https://atcoder.jp/contests/aalc001/submissions/79983750)，别问我为什么不用结构体。

---

### 题解 5：题解：AT_aalc001_e RGB

- 作者：aTawa（UID 1394479）
- 发布时间：2026-10-19 21:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xlgslife

# RGB AtCoder - aalc001_e

和 [AT_aalc001_d 転倒数](https://www.luogu.com.cn/problem/AT_aalc001_d "AT_aalc001_d 転倒数")类似的，我们可以维护 `R`，`G`，`B`，`RG`，`GB`，`RGB` 的积之和。

$$RG_{p}=RG_{ls(p)}+RG_{rs(p)}+R_{ls(p)}\times G_{rs(p)}$$

$$RGB_{p}=RGB_{ls(p)}+RGB_{rs(p)}+R_{ls(p)}\times GB_{rs(p)}+RG_{ls(p)}\times B_{rs(p)}$$

感性理解其正确性：`RG` 中的 `R` 和 `G` 可以都出现在左儿子中，也可以都出现在右儿子中。此时答案已经在左右儿子中统计，继承过来即可。对于 `R` 出现在左儿子，`G` 出现在右儿子的情况，需要在当前节点统计答案。答案为左儿子中 `R` 的个数乘上右儿子中 `G` 的个数。

在这个过程中，分治的思想在统计顺序中体现。对于 `RG` 而言，其中间的分割位置在树上的节点中能且只能出现一次，所以统计可以不多不漏。

其余同理。请看 [上一篇题解](https://www.luogu.com.cn/article/uuckztg2 "上一篇题解") 以理解更多。

不同的是，本题单个位置的权值会变。其实这是好处理的，与上一道题几乎相同。区别在于上一道题是数量，这一道题是权值。

参考代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define re register
#define int long long
#define endl '\n'
#define D(a) cout << #a << " : " << a << " "
#define nl cout << "\n"
const int N = 2e5+10,MOD=998244353;
int a[N];string s; int n,q;
struct TREE{
	int r,g,b,rg,gb,rgb;
	TREE operator + (const TREE &t) const{
		return {(r+t.r)%MOD,(g+t.g)%MOD,(b+t.b)%MOD,(rg+t.rg+r*t.g)%MOD,(gb+t.gb+g*t.b)%MOD,(rgb+t.rgb+r*t.gb+rg*t.b)%MOD};
	}
}tr[N*4]; 
int ls(int p) {return p*2;}
int rs(int p) {return p*2+1;}
int mid(int l,int r) {return (l+r)/2;}
void build(int p,int l,int r){
	if (l == r){
		if (s[l] == 'R') tr[p].r = a[l];
		else if (s[l] == 'G') tr[p].g = a[l];
		else tr[p].b = a[l];
		return;
	} 
	build(ls(p),l,mid(l,r)); build(rs(p),mid(l,r)+1,r);
	tr[p] = tr[ls(p)] + tr[rs(p)]; 
}
void upd(int p,int l,int r,int x,int c){
	if (l == r){
		if (s[l] == 'R') tr[p].r = c;
		else if (s[l] == 'G') tr[p].g = c;
		else tr[p].b = c;
		return;
	} 
	if (x <= mid(l,r)) upd(ls(p),l,mid(l,r),x,c);
	else upd(rs(p),mid(l,r)+1,r,x,c);
	tr[p] = tr[ls(p)] + tr[rs(p)];
}
TREE qry(int p,int l,int r,int L,int R){
	if (L <= l && r <= R) {
		return tr[p]; 
	}
	TREE res = {0,0,0,0,0,0};
	if (L <= mid(l,r)) res = res + qry(ls(p),l,mid(l,r),L,R);
	if (mid(l,r)<R) res = res + qry(rs(p),mid(l,r)+1,r,L,R);
	return res;
}
signed main(){
	cin >> n >> q;
	for (int i=1;i<=n;i++) cin >> a[i]; cin >> s; s = " " + s; 
	build(1,1,n);
	while (q--){
		int op,x,y; cin >> op >> x >> y;
		if (op == 1){
			upd(1,1,n,x,y);
		} else{
			cout << qry(1,1,n,x,y).rgb << "\n";
		}
	}
	return 0;
}
```

---

### 题解 6：题解：AT_aalc001_e RGB

- 作者：huashao_139（UID 1684892）
- 发布时间：2026-10-13 22:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hmczepo6

以下内容来自我的[线段树学习笔记](https://www.luogu.com.cn/paste/2l6er18t)。

---

[链接](https://atcoder.jp/contests/aalc001/tasks/aalc001_e)。

这个比 D 稍微困难一些。

注意到父节点内 `RGB` 子串的个数是：

- 左子结点 `RGB` 子串个数；
- 右子节点 `RGB` 子串个数；
- 左子结点 `R` 子串个数 乘 右子节点 `GB` 子串个数；
- 左子结点 `RG` 子串个数 乘 右子节点 `B` 子串个数；

相加。

同理维护 `RG`，`GB` 个数即可。

至于权值，在每一个叶节点赋值即可。

:::info[代码]

```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 200010, mod = 998244353;

int a[N]; char c[N];
namespace Segment_Tree
{
	#define ls ((u) << 1)
	#define rs ((u) << 1 | 1)
	
	struct Info { int R, G, B, RG, GB, RGB; };
	inline Info push_up (const Info &a, const Info &b)
	{
		Info T;
		T.R = (a.R + b.R) % mod; T.G = (a.G + b.G) % mod; T.B = (a.B + b.B) % mod;
		T.RG = (a.RG + b.RG + a.R * b.G) % mod; T.GB = (a.GB + b.GB + a.G * b.B) % mod;
		T.RGB = (a.RGB + b.RGB + a.RG * b.B + a.R * b.GB) % mod;
		return T;
	}
	
	struct Sgt { int l, r; Info w; } sgt[4 * N];
	inline void push_up (const int &u) { sgt[u].w = push_up(sgt[ls].w, sgt[rs].w); }
	
	inline void build (const int &u, const int &l, const int &r)
	{
		sgt[u] = (Sgt) { l, r };
		if (c[l] == 'R') sgt[u].w.R += a[l];
		if (c[l] == 'G') sgt[u].w.G += a[l];
		if (c[l] == 'B') sgt[u].w.B += a[l];
		if (l == r) return ;
		int mid = l + r >> 1;
		build(ls, l, mid); build(rs, mid + 1, r);
		push_up(u);
	}
	inline void update (const int &u, const int &x, const int &k)
	{
		if (sgt[u].l == sgt[u].r)
		{
			if (c[x] == 'R') sgt[u].w.R = k;
			if (c[x] == 'G') sgt[u].w.G = k;
			if (c[x] == 'B') sgt[u].w.B = k;
			return ;
		}
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (x <= mid) update(ls, x, k);
		if (x > mid)  update(rs, x, k);
		push_up(u);
	}
	inline Info query (const int &u, const int &l, const int &r)
	{
		if (l <= sgt[u]. l && sgt[u].r <= r) return sgt[u].w;
		int mid = sgt[u].l + sgt[u].r >> 1;
		if (r <= mid) return query(ls, l, r);
		if (l > mid)  return query(rs, l, r);
		return push_up(query(ls, l, r), query(rs, l, r));
	}
}
using namespace Segment_Tree;

int n, q;
signed main ()
{
//	freopen("test.in", "r", stdin);
	scanf("%lld %lld", &n, &q);
	for (int i = 1; i <= n; i++) scanf("%lld", &a[i]);
	scanf("%s", c + 1);
	
	build(1, 1, n);
	while (q--)
	{
		int opt; scanf("%lld", &opt);
		if (opt == 1)
		{
			int i, x; scanf("%lld %lld", &i, &x);
			update(1, i, x);
		}
		else if (opt == 2)
		{
			int l, r; scanf("%lld %lld", &l, &r);
			printf("%lld\n", query(1, l, r).RGB);
		}
	}
	return 0;
}
```

:::

---

### 题解 7：题解：AT_aalc001_e RGB

- 作者：_O_u_O_（UID 1308563）
- 发布时间：2026-10-13 11:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nwguhyzi

### 题意

给定长度为 $n$ 的非负整数列 $A$ 和长度为 $n$ 的字符串 $S$，$S$ 仅由 `R`、`G`、`B` 组成。处理 $q$ 次操作：

- `1 i x`：把 $A_i$ 改成 $x$；
- `2 l r`：求所有满足 $l \le i < j < k \le r$ 且 $S_i,S_j,S_k$ 依次为 `R`、`G`、`B` 的三元组 $(i,j,k)$ 的 $A_iA_jA_k$ 之和，答案对 $998244353$ 取模。

### 做法

字符串 $S$ 不变，只有权值 $A_i$ 会变，所以可以用线段树按位置顺序维护 `R`、`G`、`B` 的带权贡献。

每个线段树节点维护 6 个值：

- `sum0`：区间内所有 `R` 位置的 $A_i$ 之和；
- `sum1`：区间内所有 `G` 位置的 $A_i$ 之和；
- `sum2`：区间内所有 `B` 位置的 $A_i$ 之和；
- `sum01`：区间内所有满足 $i<j$、$S_i=$`R`、$S_j=$`G` 的 $A_iA_j$ 之和；
- `sum12`：区间内所有满足 $i<j$、$S_i=$`G`、$S_j=$`B` 的 $A_iA_j$ 之和；
- `ans`：区间内所有满足 $i<j<k$、$S_i=$`R`、$S_j=$`G`、$S_k=$`B` 的 $A_iA_jA_k$ 之和。

设当前节点由左儿子 $a$ 和右儿子 $b$ 合并而来，则合并公式为：

$$
\begin{aligned}
sum0 &= a.sum0 + b.sum0 \\
sum1 &= a.sum1 + b.sum1 \\
sum2 &= a.sum2 + b.sum2 \\
sum01 &= a.sum01 + b.sum01 + a.sum0 \cdot b.sum1 \\
sum12 &= a.sum12 + b.sum12 + a.sum1 \cdot b.sum2 \\
ans &= a.ans + b.ans + a.sum01 \cdot b.sum2 + a.sum0 \cdot b.sum12
\end{aligned}
$$

其中 $ans$ 的跨区间贡献只有两种：`RG` 在左、`B` 在右，以及 `R` 在左、`GB` 在右。

每次操作 $O(\log n)$，总复杂度 $O((n+q)\log n)$。全程需要对 $998244353$ 取模，乘法时注意使用 `long long` 防止溢出。

### AC code

```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int mod = 998244353;
const int N = 2e5 + 5;
int n;
struct node{
	int sum0,sum1,sum2,sum01,sum12,ans;
	node(){
		sum0 = 0,sum1 = 0,sum2 = 0,sum01 = 0,sum12 = 0,ans = 0;
	}
}tree[N << 2];
int a[N];
string s;
node pushup(node a,node b){
	node c;
	c.sum0 = (a.sum0 + b.sum0) % mod;
	c.sum1 = (a.sum1 + b.sum1) % mod;
	c.sum2 = (a.sum2 + b.sum2) % mod;
	c.sum01 = (a.sum01 + b.sum01 + a.sum0 * b.sum1) % mod;
	c.sum12 = (a.sum12 + b.sum12 + a.sum1 * b.sum2) % mod;
	c.ans = (a.ans + b.ans + a.sum01 * b.sum2 + a.sum0 * b.sum12) % mod;
	return c;
}
void build(int u,int l,int r){
	if(l == r){
		int v = a[l] % mod;
		if(s[l - 1] == 'R') tree[u].sum0 = v;
		else if(s[l - 1] == 'G') tree[u].sum1 = v;
		else tree[u].sum2 = v;
		return;
	}
	int mid = l + r >> 1;
	build(u << 1,l,mid);
	build(u << 1 | 1,mid + 1,r);
	tree[u] = pushup(tree[u << 1],tree[u << 1 | 1]);
}
void update(int u,int l,int r,int x,int c){
	if(l == r){
		tree[u].sum0 = 0;
		tree[u].sum1 = 0;
		tree[u].sum2 = 0;
		tree[u].sum01 = 0;
		tree[u].sum12 = 0;
		tree[u].ans = 0;
		int v = c % mod;
		if(s[l - 1] == 'R') tree[u].sum0 = v;
		else if(s[l - 1] == 'G') tree[u].sum1 = v;
		else tree[u].sum2 = v;
		return;
	}
	int mid = l + r >> 1;
	if(x <= mid){
		update(u << 1,l,mid,x,c);
	}else{
		update(u << 1 | 1,mid + 1,r,x,c);
	}
	tree[u] = pushup(tree[u << 1],tree[u << 1 | 1]);
}
node query(int u,int l,int r,int L,int R){
	node c;
	if(r < L || l > R){
		return c;
	}
	if(L <= l && r <= R){
		return tree[u];
	}
	int mid = l + r >> 1;
	return pushup(query(u << 1,l,mid,L,R),query(u << 1 | 1,mid + 1,r,L,R));
}
int q;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(nullptr);
	cin >> n >> q;
	for(int i = 1;i <= n;i++){
		cin >> a[i];
	}
	cin >> s;
	build(1,1,n);
	while(q--){
		int ops;
		cin >> ops;
		if(ops == 1){
			int x,c;
			cin >> x >> c;
			update(1,1,n,x,c);
		}else{
			int l,r;
			cin >> l >> r;
			cout << query(1,1,n,l,r).ans << endl;
		}
	}
	return 0;
}
```

---

