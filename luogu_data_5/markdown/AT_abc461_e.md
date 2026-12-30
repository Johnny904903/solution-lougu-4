# AT_abc461_e [ABC461E] E-liter

- 难度：提高+/省选−（difficulty=5）
- 标签：莫队, 线段树, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc461_e

## 题目描述

这里有一个 $N\times N$ 的网格。最开始，所有格子被刷成白色。

在给定的顺序下处理 $Q$ 次操作。每一次操作都是下面几种之一：

- 种类 $1$：给定一个正整数 $R$。将从上到下第 $R$ 行的所有格子刷成黑色。
- 种类 $2$：给定一个正整数 $C$。将从左到右第 $C$ 列的所有格子刷成白色。

在处理每一次操作之后，输出当时网格中的黑格数量。

## 输入格式

输入以以下格式在标准输入流中给出：

> $ N $   $ Q $   $ \text{query}_1 $   $ \text{query}_2 $   $ \vdots $   $ \text{query}_Q $

在这里，$\text{query}_i$ 是第 $i$ 次操作，以下面的一种形式给出：

种类 $1$：

> 1 $R$

种类 $2$：

> 2 $C$

## 输出格式

输出 $Q$ 行。第 $i$ 行应该包含在第 $i$ 次操作被处理之后网格中的黑格数量。

## 样例

### 样例输入 #1

```text
3 4
1 1
1 3
2 2
1 1
```

### 样例输出 #1

```text
3
6
4
5
```

### 样例输入 #2

```text
300000 1
2 300000
```

### 样例输出 #2

```text
0
```

## 提示

### 样例解释 1

网格的变化使用字符来给出。`.` 表示一个人白色的格子，`#` 表示一个黑色的格子。


 ```
...    ###    ###    #.#    ###
... -> ... -> ... -> ... -> ...
...    ...    ###    #.#    #.#
```
### 样例解释 2

小心在更大数据下的溢出问题。

### 数据范围

- $1\leq N,Q\leq 3\times 10^5$。
- 对于 $1$ 类型的操作，$1\leq R\leq N$。
- 对于 $2$ 类型的操作，$1\leq C\leq N$。
- 所有输入的值都是正整数。

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：题解：AT_abc461_e [ABC461E] E-liter

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-06-07 09:02
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/gn76zh3o

[$\mathcal{Link}$](https://atcoder.jp/contests/abc461/tasks/abc461_e)
## 思路
我们注意到~~注意力惊人~~，一个格子 $(i,j)$ 是黑色当且仅当第 $i$ 行被操作的时间大于第 $j$ 列被操作的时间。

修改，查询，$1\le n,q\le 3\times10^5$，代码简洁，当然要树状数组。我们记第 $i$ 行最后一次被修改的时间是 $rol_i$，第 $j$ 列最后一次被修改的时间是 $col_j$，当前时间为 $t$。

对于操作一：
>**一列被操作的时间**如果小于 $t$，那么该列就会多一个黑色格。
>
答案就会增加 **$n$ 减列操作时间小于 $rol_i$ 的列数**。解释一下：所有 $n$ 列最后一次操作时间一定小于 $t$，列操作时间小于 $rol_i$ 的列原来就存在。两者相减就是增加的答案。

对于操作二：
>**一行被操作的时间**如果小于 $t$，那么该行就会少一个黑色格。
>
答案就会减少**行操作时间大于 $col_j$ 的列数**，即 **$n$ 减行操作时间小于 $col_j$ 的列数**。

一开始，所有行、列都是 $0$ 时刻被操作，因此要在树状数组的 $0$ 上面加上 $n$。问题来了，树状数组无法处理 $0$ 的修改，怎么办？用线段树？不不不，我们可以把坐标整体加一，$0$ 就变成了 $1$。同时，add 函数的上界也要从 $q$ 变成 $q+1$。
## 代码
::::warning[抄袭可耻！]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define oo 1e18
#define pii pair<int, int>
#define fi first
#define se second
#define for1(i, a, b) for (int i = (a); i <= (b); i++)
#define for2(i, a, b) for (int i = (a); i >= (b); i--)
#define pr(x) cout << #x << " = " << (x) << "\n"
const int N = 3e5 + 5;
int TT = 1, n, q;
int r[N], c[N];
int rol[N], col[N];

void add(int c[N], int x, int y)
{
	for (; x <= q + 1; x += x & -x) c[x] += y;
}

int ask(int c[N], int x)
{
	int res = 0;
	for (; x; x -= x & -x) res += c[x];
	return res;
}

void solve()
{
	cin >> n >> q;
	add(r, 1, n);
	add(c, 1, n);
	int ans = 0;
	for1(t, 1, q){
		int op; cin >> op;
		if (op == 1){
			int x; cin >> x;
			ans += n - ask(c, rol[x]);
			add(r, rol[x] + 1, -1);
			add(r, t + 1, 1);
			rol[x] = t;
		} else {
			int y; cin >> y;
			ans -= n - ask(r, col[y] + 1);
			add(c, col[y] + 1, -1);
			add(c, t + 1, 1);
			col[y] = t;
		}
		cout << ans << "\n";
	}
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    //freopen(".in", "r", stdin);
    //freopen(".out", "w", stdout);
    //cin >> TT;
    while (TT--)
        solve();

    return 0;
}
```
::::

---

### 题解 2：题解：AT_abc461_e [ABC461E] E-liter

- 作者：YHW12345（UID 1494377）
- 发布时间：2026-06-07 22:00
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/es8bjd7a

## 思路
因为是覆盖操作，所以每个格子的颜色只与该行该列最后一次涂的颜色有关，因此我们可以设最后一次涂黑时间恰好等于 $i$ 的行有 $r_i$ 行，最后一次涂白时间恰好等于 $i$ 的列有 $c_i$ 列，这 $r_i$ 行中每个格子为黑格的条件为：该格所在列最后一次涂白时间在 $i$ 之前，也就是时间在 $[0,i-1]$ 中。而对于第 $j$ 次操作 $Q_j$，黑格的总量即为 $\sum\limits_{i=0}^{Q_j}(r_i*\sum\limits_{k=0}^{i-1}c_k)$。那么我们就可以维护两棵线段树，一棵维护行的最后一次涂黑时间，一棵维护列的最后一次涂白时间。对于每次操作 $Q_i$：

- 如为操作一，设该行原来的最后涂黑时间是 $t$，那么该行贡献了 $\sum\limits_{j=0}^{t-1}c_j$ 个黑格，需减去；这次涂黑后将贡献 $\sum\limits_{j=0}^{Q_i-1}c_j$ 个黑格，需加上。
- 如为操作二，设该列原来的最后涂白时间是 $t$，那么所有涂黑时间在 $(t,Q_i]$ 的行在这一列会从黑变白，所以答案会减去 $\sum\limits_{j=t+1}^{Q_i}r_j$。

而最后涂黑涂白时间用两个原生数组就能实现。

[submission](https://atcoder.jp/contests/abc461/submissions/76469055)

```cpp
#include <bits/stdc++.h>
#define int long long
#define inf 0x3f3f3f3f3f3f3f3f
#define elif else if
using namespace std;
const int maxn=3e5+5;
int a[maxn],b[maxn],n,q;
struct node{
	int l,r,sum,lazy;
}t1[maxn<<2],t2[maxn<<2];
void build(int p,int l,int r){
	t1[p].l=t2[p].l=l,t1[p].r=t2[p].r=r;
	if(l==r)return;
	int mid=l+r>>1;
	build(p<<1,l,mid);
	build(p<<1|1,mid+1,r);
	t1[p].sum=t1[p<<1].sum+t1[p<<1|1].sum;
	t2[p].sum=t2[p<<1].sum+t2[p<<1|1].sum;
}
void add1(int p,int x,int k){
	if(t1[p].l==t1[p].r){
		t1[p].sum+=k;
		return;
	}
	int mid=t1[p].l+t1[p].r>>1;
	if(x<=mid)add1(p<<1,x,k);
	else add1(p<<1|1,x,k);
	t1[p].sum=t1[p<<1].sum+t1[p<<1|1].sum;
}
void add2(int p,int x,int k){
	if(t2[p].l==t2[p].r){
		t2[p].sum+=k;
		return;
	}
	int mid=t2[p].l+t2[p].r>>1;
	if(x<=mid)add2(p<<1,x,k);
	else add2(p<<1|1,x,k);
	t2[p].sum=t2[p<<1].sum+t2[p<<1|1].sum;
}
int query1(int p,int l,int r){
	if(l<=t1[p].l&&t1[p].r<=r)return t1[p].sum;
	int mid=t1[p].l+t1[p].r>>1,res=0;
	if(l<=mid)res+=query1(p<<1,l,r);
	if(r>mid)res+=query1(p<<1|1,l,r);
	return res;
}
int query2(int p,int l,int r){
	if(l<=t2[p].l&&t2[p].r<=r)return t2[p].sum;
	int mid=t2[p].l+t2[p].r>>1,res=0;
	if(l<=mid)res+=query2(p<<1,l,r);
	if(r>mid)res+=query2(p<<1|1,l,r);
	return res;
}
void solve(){
	cin>>n>>q;
	build(1,0,q);
	add1(1,0,n),add2(1,0,n);
	int ans=0;
	for(int i=1,op,x;i<=q;i++){
		cin>>op>>x;
		if(op==1){
			int cnt=a[x];
			if(cnt>0)ans-=query2(1,0,cnt-1);
			add1(1,cnt,-1);
			a[x]=i;
			add1(1,i,1);
			ans+=query2(1,0,i-1);
			cout<<ans<<"\n";
		}else{
			int cnt=b[x];
			ans-=query1(1,cnt+1,i);
			add2(1,cnt,-1);
			b[x]=i;
			add2(1,i,1);
			cout<<ans<<"\n";
		}
	}
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int Case=1;
//	cin>>Case;
	while(Case--)solve();
}
```

---

### 题解 3：AT_abc461_e [ABC461E] E-liter 题解

- 作者：Zskioaert1106（UID 1072502）
- 发布时间：2026-06-07 15:39
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/n9xpkg8e

题目传送门：[AT_abc461_e [ABC461E] E-liter](https://www.luogu.com.cn/problem/AT_abc461_e)

### 题意简述

给出 $n \times n$ 的网格，初始都是白色，$q$ 次操作分为两种：

- 将第 $x$ 行全染成黑色；

- 将第 $x$ 列全染成白色；

每次操作后输出黑色格子的数量。

$n,q \le 3 \times 10^5$。

### 题目分析

数据范围启示我们需要线性或套数据结构的做法。

记录每个行、列被最新操作的位置 $lst$，形成两个长度为 $q$ 的数组。对于每个行，将列数组的第 $lst$ 位设为 $1$；对于每个列，将行数组的第 $lst$ 位设为 $1$；则第 $x$ 行新染的数量就是行数组中 $lst_x \sim now$ 的和，列同理。

不难发现树状数组是一个好选择。

时间复杂度 $O(n \log n)$。

### 代码实现

分别维护行、列数组，每次操作将原 $lst$ 的 $1$ 变成 $0$，将 $now$ 位赋为 $1$，统计另一个数组里的增量，更新 $lst$。

注意如果行是第一次更新，增量为 $n$。

```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int N=300005;
int n,q,lst1[N],lst2[N],d1[N],d2[N];
long long ans;
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=q;i++){
		short opt;
		int x;
		cin>>opt>>x;
		if(opt==1){
			if(lst1[x]){
				for(int j=q;j;j-=j&-j)ans+=d1[j];
				for(int j=lst1[x]-1;j;j-=j&-j)ans-=d1[j];
				for(int j=lst1[x];j<=q;j+=j&-j)d2[j]--;
			}
			else ans+=n;
			lst1[x]=i;
			for(int j=i;j<=q;j+=j&-j)d2[j]++;
		}
		else{
			for(int j=q;j;j-=j&-j)ans-=d2[j];
			if(lst2[x]){
				for(int j=lst2[x]-1;j;j-=j&-j)ans+=d2[j];
				for(int j=lst2[x];j<=q;j+=j&-j)d1[j]--;
			}
			lst2[x]=i;
			for(int j=i;j<=q;j+=j&-j)d1[j]++;
		}
		cout<<ans<<'\n';
	}
	return 0;
}
```

[AC on AT](https://atcoder.jp/contests/abc461/submissions/76503160)。

---

### 题解 4：题解：AT_abc461_e [ABC461E] E-liter

- 作者：_Fireflies_（UID 918478）
- 发布时间：2026-06-07 10:20
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/4p15l9ww

~~怎么写这么长是不是我想复杂了。~~

::::info[推导]{open}

考虑如何刻画一个格子的状态。

显然对于每个格子 $(i, j)$，其颜色由对其进行的最后一次操作决定。

设 $row_i$ 表示第 $i$ 行最后一次被涂黑的操作编号。\
设 $col_j$ 表示第 $j$ 列最后一次被涂白的操作编号。

因此有：格子 $(i, j)$ 为黑色当且仅当 $row_i> col_j$。

所以把查询的式子写出来：
$$ans = \sum_{i=1}^{N} \sum_{j=1}^{N} [row_i > col_j]$$

考虑固定 $i$，$\sum_{j=1}^{N} [row_i > col_j]$ 即 $col$ 中小于 $row_i$ 的元素个数。

计 $low(i) = \sum_{col_j<i} 1$。

所以需要维护 $col_j$ 和 $row_i$，快速查询任意的 $low$ 和 $\sum low({row_i})$。

::::

::::info[数据结构维护]{open}
用树状数组维护 $col$。\
先将值 $v$ 映射到下标 $v+1$ 存储，让下标 $x$ 存 $col < x$ 的个数，然后 $low(x)$ 直接用区间和维护即可。

用权值线段树维护 $row$。\
线段树节点 $[l, r]$ 存 $row_i$ 落在 $[l, r]$ 内的数量和这些行的 $low(row_i)$ 之和。

::::

::::info[维护操作]{open}

1. **涂黑第 $R$ 行：**  
设当前操作编号为 $t$，记 $old = row_R$，$new = t$。\
该行原本贡献为 $low(old)$，变为 $low(new)$。\
因此在线段树中将值 $old$ 的位置的行数减 $1$，总和减 $low(old)$。\
同理在线段树中将值 $new$ 的位置的行数加 $1$，总和加 $low(new)$。\
更新 $row_R = new$。
2. **涂白第 $C$ 列：**  
设当前操作编号为 $t$，计 $old = col_C$，$new = t$。
在树状数组中删去 $old$，加上 $new$。\
更新 $col_C = new$。\
对于任意 $k \in (old, new]$，$low(k)$ 减少 $1$。\
在线段树上：对值域 $[old+1, new]$ 区间减 $1$。

每次操作后，$\sum low(row_i)$ 即为线段树根节点的 $sum$，直接输出即可。

::::

::::success[代码]

时间复杂度 $O(n \log n)$。

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define left q*2
#define right q*2+1
#define zqj tre[q].l
#define yqj tre[q].r

inline int read()
{
	int x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}
void write(int x)
{
    if(x<0)putchar('-'),x=-x;
    if(x<10)putchar(x+'0');
    else write(x/10),putchar(x%10+'0');
}
const int MAXQ=300005;
struct xds{
	int l;
	int r;
	int cnt;
	int sum;
	int add;
	void oin(int q,int p,int t,int c){
		l=q;
		r=p;
		sum=t;
		cnt=c;
		add=0;
	}
}tre[MAXQ*4];
int n,q;
int ti1[MAXQ+5];
int ti2[MAXQ+5];
int bit[MAXQ+5];

int lowbit(int n1){return n1&-n1;}

void bitadd(int idx,int k){
	for(;idx<=q+1;idx+=lowbit(idx)) bit[idx]+=k;
}
int bitsum(int idx){
	int s=0;
	for(;idx>0;idx-=lowbit(idx)) s+=bit[idx];
	return s;
}
void pushup(int q){
	tre[q].cnt=tre[left].cnt+tre[right].cnt;
	tre[q].sum=tre[left].sum+tre[right].sum;
}

void pushdown(int q){
	if(tre[q].add!=0){
		tre[left].sum+=tre[left].cnt*tre[q].add;
		tre[left].add+=tre[q].add;
		tre[right].sum+=tre[right].cnt*tre[q].add;
		tre[right].add+=tre[q].add;
		tre[q].add=0;
	}
}

void build(int q,int l,int r){
	tre[q].oin(l,r,0,0);
	if(l==r) return;
	int mid=(l+r)/2;
	build(left,l,mid);
	build(right,mid+1,r);
	pushup(q);
}

void update(int q,int pos,int cnt,int sum){
	if(zqj==yqj){
		tre[q].cnt+=cnt;
		tre[q].sum+=sum;
		return;
	}
	pushdown(q);
	int mid=(zqj+yqj)/2;
	if(pos<=mid) update(left,pos,cnt,sum);
	else update(right,pos,cnt,sum);
	pushup(q);
}

void change(int q,int ml,int mr,int k){
	if(ml>yqj||mr<zqj) return;
	if(ml<=zqj&&mr>=yqj){
		tre[q].sum+=tre[q].cnt*k;
		tre[q].add+=k;
		return;
	}
	pushdown(q);
	int mid=(zqj+yqj)/2;
	if(ml<=mid) change(left,ml,mr,k);
	if(mr>mid) change(right,ml,mr,k);
	pushup(q);
}

signed main(){
	n=read();
	q=read();
	build(1,0,q);
	for(int i=1;i<=n;i++){
		ti1[i]=0;
		update(1,0,1,0);
	}
	for(int j=1;j<=n;j++){
		ti2[j]=0;
		bitadd(1,1);
	}
	for(int t=1;t<=q;t++){
		int op,x;
		op=read();
		x=read();
		if(op==1){
			int la=ti1[x];
			int now=t;
			if(la==now){
				write(tre[1].sum);
				putchar('\n');
				continue;
			}
			int las=bitsum(la);
			int mqs=bitsum(now);
			update(1,la,-1,-las);
			update(1,now,1,mqs);
			ti1[x]=now;
		}else{
			int la=ti2[x];
			int now=t;
			if(la==now){
				write(tre[1].sum);
				putchar('\n');
				continue;
			}
			bitadd(la+1,-1);
			bitadd(now+1,1);
			ti2[x]=now;
			if(la+1<=now) change(1,la+1,now,-1);
			
		}
		write(tre[1].sum);
		putchar('\n');
	}
	return 0;
}
```

::::

[通过记录](https://atcoder.jp/contests/abc461/submissions/76496508)

---

### 题解 5：题解：AT_abc461_e [ABC461E] E-liter

- 作者：TobeeckW（UID 1823615）
- 发布时间：2026-06-07 16:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qcov7k8q

前置知识：线段树 / 树状数组。

我们不妨考虑一个点 $(r, c)$，是什么影响它最终的颜色？

不难发现，是最后一次对这个点的操作，如果这个点对应的行最后一次被染黑的次序 $>$ 最后一次被染白的次序，那么这个点就是黑的，反之就是白的。

所以，我们不妨设 `last_black[i]` 表示第 $i$ 行最后一次被染黑的次序，`last_white[i]` 表示第 $i$ 列最后一次被染白的次序。

每次操作的本质，就是统计有多少对 $(r, c)$ 满足：`last_black[r]` $>$ `last_white[c]`。

我们考虑如何统计，可以发现，如果每次操作完都要把这一次操作及之前的操作重新计算一遍，肯定会 TLE，所以我们只计算增量即可，也就是这一次操作比上一次操作多出来的黑色格子。

进行操作 $1$：

将第 $r$ 行涂黑：设 $prev =$ `last_black[r]`。通过操作 $1$，`last_black[r]` 被更新为 $t$。这个 $t$ 一定是大于所有 `last_white[c]`（$1 \le c \le n$）的，所以更新后的贡献黑格数为 $n$。

但是我们要求的是增量，所以我们考虑记录更新前它对黑色格子数量的贡献，也就是 $prev >$ `last_white[c]`（$1 \le c \le n$）的数量。看到这个，我们可以使用权值线段树 / 树状数组，$O(\log n)$ 的复杂度来求出这个值。设求出的数量为 $cnt$，那么操作 $1$ 黑色格子的增量为 $n - cnt$。

进行操作 $2$：

将第 $c$ 列涂白：设 $prev =$ `last_white[c]`。再把它更新 $t$。更新后，这个 `last_white[c]` 一定是大于所有的 `last_black[r]`（$1 \le r \le n$）的，所以更新后的贡献黑格数为 $0$。

但是还要记录它之前对黑色格子的贡献。我们通过线段树 / 树状数组求所有 $prev <$ `last_black[r]` 的（$1 \le r \le n$）的数量，设这个值为 $cnt$，那么贡献的黑色格子数就是 $-cnt$。

变化量就是 $-cnt$。

这道题就结束了，可以事先定义一个 $sum$，每次操作维护 $sum$ 即可！

### AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int MAXN=300005;
struct segment{

struct node{
    int val;
}tree[MAXN<<2];
int ls(int p){
    return p<<1;
}
int rs(int p){
    return p<<1|1;
}
void push_up(int p){
    tree[p].val=tree[ls(p)].val+tree[rs(p)].val;
}
void build(int p,int l,int r,int n_val){
    if(l==r){
        if(l==0) tree[p].val=n_val;
        else tree[p].val=0;
        return;
    }
    int mid=(l+r)>>1;
    build(ls(p),l,mid,n_val);
    build(rs(p),mid+1,r,n_val);
    push_up(p);
    return;
}
void update(int p,int l,int r,int pos,int val){
    if(l==r){
        tree[p].val+=val;
        return;
    }
    int mid=(l+r)>>1;
    if(mid<pos) update(rs(p),mid+1,r,pos,val);
    else update(ls(p),l,mid,pos,val);
    push_up(p);
    return;
}
int query(int p,int l,int r,int L,int R){
    if(L>R) return 0; //这块一定要写QwQ
    if(L<=l && r<=R){
        return tree[p].val;
    }
    int res=0;
    int mid=(l+r)>>1;
    if(L<=mid) res+=query(ls(p),l,mid,L,R);
    if(R>mid) res+=query(rs(p),mid+1,r,L,R);
    return res;
}
}ta,tb;
int n,q;
int last_black[MAXN],last_white[MAXN];
void solve(){
    cin>>n>>q;
    ta.build(1,0,q,n);
    tb.build(1,0,q,n);
    for(int i=1;i<=n;i++){
        last_white[i]=0;
        last_black[i]=0;
    }
    int total_black=0;
    for(int t=1;t<=q;t++){
        int op,id;
        cin>>op>>id;
        if(op==1){
            int prev=last_black[id];
            int buru_prev=tb.query(1,0,q,0,prev-1);
            total_black+=(n-buru_prev);
            ta.update(1,0,q,prev,-1);
            ta.update(1,0,q,t,1);
            last_black[id]=t;
        }
        else{
            int prev=last_white[id];
            int ru_prev=ta.query(1,0,q,prev+1,q);
            total_black-=ru_prev;
            tb.update(1,0,q,prev,-1);
            tb.update(1,0,q,t,1);
            last_white[id]=t;
        }
        cout<<total_black<<'\n';
    }
    return;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    solve();
    return 0;
}
```

---

### 题解 6：ABC461E

- 作者：Fearlessy（UID 1268478）
- 发布时间：2026-06-07 12:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/l697fr20

[In Luogu](https://www.luogu.com.cn/problem/AT_abc461_e)

[更好的阅读体验？](https://www.cnblogs.com/Fearlessy/p/20358889)

比较板的 ds 题。

考虑操作 $1$，横着涂一行黑的会改变什么。如果是第一次涂这一行，贡献显然就是 $n$。但是如果不是呢？不妨记上一次涂这一行的时刻为 $j$，当前时刻为 $i$。那么时刻 $j \sim i$ 中有多少列被涂白了，这一次操作就会把它们变成黑的。贡献就是这个列数。

那么问题转化为求时刻 $j \sim i$ 中，有多少列被涂白了，注意要去重。操作 $2$ 的贡献也是同理的。$j$ 是很好维护的，维护第 $p$ 行，第 $q$ 列上一次涂的时间 $r_{p},c_{q}$ 即可。那么可以把询问序列离线下来然后扫描线用树状数组算。

不过这样太麻烦了。考虑一个更聪明的做法。我们已经维护了 $r_p,c_q$，那么时刻 $j\sim i $ 中，有多少列被涂白了实际上就是求有多少个 $c_q > r_p$，那么树状数组容易维护。时间复杂度 $O(q\log n)$。代码很短且很好写。

[Record](https://atcoder.jp/contests/abc461/submissions/76469866)

---

### 题解 7：AT_abc461_e

- 作者：jojo222（UID 1046434）
- 发布时间：2026-06-07 07:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/c7q00ol8

我们可以发现，在没有相同指令的时候，一个黑的在一个白的前面总是会减少一个黑格子。

推广到所有情况，只不过是把指令修改成最近一次的状态，之前的可以视作无效。

考虑维护指令位置更新时，减少的黑格子的变化，我们可以维护一个黑、白位置的树状数组。

约定更新前的位置是 $l$（之前不存在则 $0$），现在的位置是 $r$。

当黑更新时，减少白中 $[l,r]$ 指令的数量（如果 $l=0$，那么符合黑在白前面，但是这个黑不存在，更新时不变化）。如果 $l=0$ ，那么基础的黑格子增加 $n$。

当白更新时，增加黑中 $[l,r]$ 指令的数量（如果 $l=0$，那么也没有黑在这个白前面，不受影响，正常加）。

```cpp
int n, q, s, op, x, a[2][300005], c[2][300005];
void add(int x, int p, int v) { while(p <= q) c[x][p] += v, p += p & -p; }
int sum(int x, int p) { int s = 0; while(p) s += c[x][p], p -= p & -p; return s; }
signed main()
{
	read(n, q);
	rep(i, 1, q)
	{
		read(op, x), op--;
		if(op) s -= sum(0, i) - sum(0, a[1][x]);
		else
		{
			if(!a[0][x]) s += n;
			else s += sum(1, i) - sum(1, a[0][x]);
		}
		if(a[op][x]) add(op, a[op][x], -1);
		a[op][x] = i, add(op, i, 1);
		write(s, '\n');
	}
	return 0;
}
```

---

### 题解 8：题解：AT_abc461_e [ABC461E] E-liter

- 作者：IcyDragon（UID 1178907）
- 发布时间：2026-06-07 19:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nlb9dmh9

## 思路

由于每个单元格的颜色之由最后一次修改决定，所以我们只需要记录每行与每列最后一次被操作的时间即可。

我们不需要每次去遍历或维护整个网格，只需要维护全局黑色格子的总数 $S$。每次查询时，只需计算新增或减少的黑色格子数。

我们需要 $2$ 棵线段树维护每一行/列最后一次被更新的时间分布，$2$ 个数组维护每一行/列最后一次被更新的时间。

接下来，我们看如何操作：

#### 对于操作 $1$

要想知道增加了多少个黑格，就需要知道原来有多少个黑格，这样就可以算出新增的黑格数为 $N-c$（$c$ 为原来的黑格数）。

原本就是黑色的格子，是那些列操作时间早于行操作时间的格子，即我们需要统计最后一次操作时间落在 $[0,t−1]$ 范围内的列的数量。

#### 对于操作 $2$

要想知道减少了多少个黑格，我们还是需要知道原来有多少个黑格，这个数量就是会减少多少个黑格。

原本就是黑色的格子，是那些行操作时间晚于列操作时间的格子，即我们需要统计最后一次操作时间落在 $[t+1,Q]$ 范围内的行的数量。

---

别忘记初始化，在最开始时，每行每列的的最后操作时间都是 $0$。

## 代码

[记录](https://atcoder.jp/contests/abc461/submissions/76498546)

```cpp
#include<iostream>
using namespace std;

typedef long long lld;
struct SegTree{
	struct Node{
		int l,r;
		lld s,add;
	}t[4*300100];
	int lc(int u){
		return 2*u;
	}
	int rc(int u){
		return 2*u+1;
	}
	void pushup(int u){
		t[u].s = t[lc(u)].s+t[rc(u)].s;
	}
	void pushdown(int u){
		if(t[u].add){
			t[lc(u)].s += (t[lc(u)].r-t[lc(u)].l+1)*t[u].add;
			t[rc(u)].s += (t[rc(u)].r-t[rc(u)].l+1)*t[u].add;
			t[lc(u)].add += t[u].add;
			t[rc(u)].add += t[u].add;
			t[u].add = 0;
		}
	}
	void build(int u,int l,int r){
		t[u] = {l,r,0,0};
		if(l == r){
			return;
		}
		int m = l+r>>1;
		build(lc(u),l,m);
		build(rc(u),m+1,r);
		pushup(u);
	}
	void update(int u,int l,int r,lld k){
		if(l>t[u].r || r<t[u].l){
			return;
		}
		if(l<=t[u].l && r>=t[u].r){
			t[u].s += (t[u].r-t[u].l+1)*k;
			t[u].add += k;
			return;
		}
		pushdown(u);
		update(lc(u),l,r,k);
		update(rc(u),l,r,k);
		pushup(u);
	}
	lld query(int u,int l,int r){
		if(l>t[u].r || r<t[u].l){
			return 0;
		}
		if(l<=t[u].l && r>=t[u].r){
			return t[u].s;
		}
		pushdown(u);
		return query(lc(u),l,r)+query(rc(u),l,r);
	}
}t1,t2;//t1维护所有行的最后一次操作时间分布，t2维护所有列的最后一次操作时间分布
int a[300100],b[300100];//a记录每一行最后一次被操作的时间，b记录每一列最后一次被操作的时间

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int n,q,o,x;
	lld s=0,t,c;
	cin>>n>>q;
	t1.build(1,0,q);//建树
	t2.build(1,0,q);
	t1.update(1,0,0,n);//初始化
	t2.update(1,0,0,n);
	for(int _ = 1; _ <= q; _++){//_ 是当前的时间
		cin>>o>>x;
		if(o == 1){
			t = a[x];//获取上次操作的时间
			c = t>0 ? t2.query(1,0,t-1) : 0;//统计上次更新前有多少列被操作过
			s += n-c;//加上新增黑格数
			t1.update(1,t,t,-1);//转移此行的时间戳从上次到现在的时间
			t1.update(1,_,_,1);
			a[x] = _;//更新最后一次操作的时间
		}else{
			t = b[x];//获取上次操作的时间
			c = t<q ? t1.query(1,t+1,q) : 0;//统计上次更新后有多少行被操作过
			s -= c;//减去减少了的黑格数
			t2.update(1,t,t,-1);//转移此列的时间戳从上次到现在的时间
			t2.update(1,_,_,1);
			b[x] = _;//更新最后一次操作的时间
		}
		cout<<s<<'\n';
	}
	return 0;
}
```

---

### 题解 9：题解：AT_abc461_e [ABC461E] E-liter

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-06-07 18:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ohu5eq6l

## 题意简述
有一个 $n \times n$ 的方格，初始全白。你要执行以下操作：
1. 将第 $x$ 行涂成黑色。
2. 将第 $x$ 列涂成白色。

每次涂色后请输出当前黑色格子的数量。

## 思路
记录第 $i$ 行（或列）最后被涂色的时间戳（即操作时间）$r_i$（或 $c_i$）。对于格子 $(i,j)$，它是黑色等价于它被涂黑的时间大于它被涂白的时间，即 $r_i > c_j$。初始由于全白，可以令 $r_i \gets 1$，$c_i \gets 2$，初始时间戳为 $3$。

我们按顺序处理修改时动态维护答案。对于操作 $1$，第 $x$ 行原本有 $\sum_{j=1}^n [c_j < r_x]$ 个黑格，答案增加 $n - \sum_{j=1}^n [c_j < r_x]$，并将 $r_x$ 修改为当前时间戳；对于操作 $2$，第 $x$ 列原本有 $\sum_{i=1}^n [r_i < c_x]$ 个白格，答案减少 $n - \sum_{i=1}^n [r_i < c_x]$，并将 $c_x$ 修改为当前时间戳。修改完毕后时间戳加 $1$。

我们可以使用树状数组维护值为 $i$ 的 $c_j$ 数量，即 $\sum_{j=1}^n [c_j = i]$。修改时将原值的位置减一，新值的位置加一即可，查询 $\sum_{j=1}^n [c_j < r_x]$ 时只需要在树状数组上查询 $[1,r_x)$ 的和。对于 $\sum_{i=1}^n [r_i < c_x]$ 同理。时间复杂度 $O(q \log n)$。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
int n, q;
struct Fenwick {
  int tree[300007];
  inline int lowbit(int x) { return x & -x; }
  inline void update(int x, int d) {
    while (x <= q + 2) {
      tree[x] += d;
      x += lowbit(x);
    }
  }
  inline int query(int x) {
    int ans = 0;
    while (x) {
      ans += tree[x];
      x -= lowbit(x);
    }
    return ans;
  }
  inline int range_query(int l, int r) {
    if (l > r)
      return 0;
    else
      return query(r) - query(l - 1);
  }
} tr, tc;
int op, x;
int rl[300007];
int cl[300007];
long long ans = 0; // 不开 long long 见祖宗
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> q;
  tr.update(1, n);
  tc.update(2, n);
  fill(rl + 1, rl + n + 1, 1);
  fill(cl + 1, cl + n + 1, 2);
  for (int i = 3; i <= q + 2; i++) { // 当前时间戳
    cin >> op >> x;
    if (op == 1) {
      ans += n - tc.range_query(1, rl[x] - 1);
      tr.update(rl[x], -1);
      rl[x] = i;
      tr.update(i, 1);
    } else if (op == 2) {
      ans -= n - tr.range_query(1, cl[x] - 1);
      tc.update(cl[x], -1);
      cl[x] = i;
      tc.update(i, 1);
    }
    cout << ans << '\n';
  }
}
```

---

### 题解 10：abc461e

- 作者：Amoribus（UID 935976）
- 发布时间：2026-06-06 21:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b0p41lnu

格子 $(i,j)$ 为黑色当且仅当最后一次操作 $i$ 行之后没有操作过 $j$ 列。

我们发现不如反过来统计，考虑每个 $j$ 列能破坏掉多少已经填过的 $i$ 行。维护 $j$ 列所产生的负贡献 $cnt_j$。

- 若有一个列被涂色（无论之前有没有出现过），其 $cnt_j$ 即为当前存在的行数。
- 若涂色一个已经存在过的行，那么需要将它之前贡献过的 $cnt_j$ 都减一，以去掉该贡献。

不用显式维护 $cnt_j$，而是用树状数组维护黑色和白色的时间戳。每次把之前已有的贡献去掉，再加入新的贡献。

$O(q\log q)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define rep(x,y,z) for(int x=y;x<=z;x++)
const int N=3e5+7;
int totrow,totcol,n,q,row_cur[N],col_cur[N];
struct BIT{
	int c[N];
	void add(int x,int v){
		while(x<N){
			c[x]+=v;
			x+=x&-x;
		}
	}
	int query(int x){
		int s=0;
		while(x){
			s+=c[x];
			x-=x&-x;
		}
		return s;
	}
}blk,wht;
signed main()
{
	cin>>n>>q;	
	int ans=0;
	rep(cur,1,q){
		int op,t;
		cin>>op>>t;
		if(op==1){
			int old=row_cur[t];
			if(old){
				totrow--;
				blk.add(old,-1);
				ans-=totcol-wht.query(old);
			}
			totrow++;
			row_cur[t]=cur;
			blk.add(cur,1);
		}
		if(op==2){
			int old=col_cur[t];
			if(old){
				totcol--;
				wht.add(old,-1);
				ans-=blk.query(old);
			}
			totcol++;
			col_cur[t]=cur;
			wht.add(cur,1);
			ans+=blk.query(cur);
		}
		cout<<totrow*n-ans<<"\n";
	}
	return 0;
}
```

---

### 题解 11：AT_abc461_e [ABC461E] E-liter 题解

- 作者：lucasincyber（UID 867577）
- 发布时间：2026-06-07 15:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tdj7ctid

[题目传送门](https://www.luogu.com.cn/problem/AT_abc461_e)
## 思路
考虑维护每次操作会增加/减少多少个黑色格子。当第 $x$ 行第一次被操作时，会增加 $n$ 个黑色格子。否则，就会增加那些重新被染白的格子。

我们发现，对于操作一，这些重新被染黑的格子实际上就是在第 $[lst_x, i - 1]$ 次操作时用操作二染白的格子数。考虑用两个树状数组分别维护每一次操作行/列的时间。这样就可以快速得出一个时间段内的操作次数。操作二同理。

注意细节处理。当一个行/列第一次被处理时，需要特殊处理。时间复杂度 $\mathcal{O}(q \log q)$，可以通过此题。
## 代码
```cpp
#include <bits/stdc++.h>
#define lowbit(x) (x & (-x))
#define int long long
using namespace std;

const int N = 3e5 + 5;

int n, q;
int r[N], c[N];

struct BIT
{
	int tr[N];
	void add(int u, int x)
	{
		while (u < N)
		{
			tr[u] += x;
			u += lowbit(u);
		}
	}
	int query(int u)
	{
		int res = 0;
		while (u > 0)
		{
			res += tr[u];
			u -= lowbit(u);
		}
		return res;
	}
} T1, T2;

signed main()
{
	scanf("%lld%lld", &n, &q);
	int ans = 0;
	for (int i = 1; i <= q; i++)
	{
		int op, x;
		scanf("%lld%lld", &op, &x);
		if (op == 1)
		{
			if (r[x] > 0)
			{
				ans -= (n - (T2.query(i) - T2.query(r[x])));
				T1.add(r[x], -1);
			}
			ans += n;
			r[x] = i;
			T1.add(r[x], 1);
		}
		else
		{
			ans -= T1.query(i) - T1.query(c[x]);
			if (c[x] > 0) T2.add(c[x], -1);
			c[x] = i;
			T2.add(c[x], 1);
		}
		printf("%lld\n", ans);
	}
	return 0;    
}
```

---

### 题解 12：题解：AT_abc461_e [ABC461E] E-liter

- 作者：Re_FYCCCCTA（UID 923403）
- 发布时间：2026-06-07 15:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cy45cai9

### [AT_abc461_e E-liter](https://atcoder.jp/contests/abc461/tasks/abc461_e)

---

设第 $i$ 行最后一次被染黑的时刻为 $l_i$，第 $i$ 列最后一次被染白的时刻为 $r_i$。则一个格子 $(i,j)$ 是黑的等价于 $l_i>r_j$。我们动态维护 $l_i,r_i$ 和答案。

在染黑某一行 $x$ 之前，我们希望得到有多少个 $y$ 满足 $l_x>r_y$，即这一行有多少个格子是黑的，以维护答案。然后更新 $l_x$。染白某一列的操作同理。于是我们需要一个数据结构能支持单点修改，全局查询大于某个数的数的个数，用你喜欢的方式维护即可。我用的树状数组。

---

### [代码](http://atcoder.jp/contests/abc461/submissions/76468331)

---

### 题解 13：题解：AT_abc461_e [ABC461E] E-liter

- 作者：_OokoukioO_（UID 1665658）
- 发布时间：2026-06-07 13:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rsi6l0m5

### 题意
有 $N \times N$ 的网格，初始全白，进行 $Q$ 次操作：
1. 将某行染黑。
2. 将某列染白。

每次操作后求黑格数量。
## 思路
对每列（行）的修改，其实就是要求这列（行）的黑格数量。

用 $tim_{x,0}$ 表示第 $x$ 行最后一次涂黑的时间，$tim_{x,1}$ 表示第 $x$ 列最后一次涂白的时间。

容易发现 $(i,j)$ 被涂黑时满足 $tim_{i,0}>tim_{j,1}$。

因此可以维护树状数组统计所有行（列）最后一次操作的时间，然后就可以计算某个时间段被操作的行数，就可以算出有多少个黑格了。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define in cin
#define out cout
#define int long long
#define ios ios::sync_with_stdio(false), in.tie(nullptr), out.tie(nullptr)
const int N = 3e5 + 5;
int n, q, tree[N][2], tim[N][2];
int lowbit(int x) { return x & -x; }
void add(int u, int k, int id) { for (int i = u + 1; i < N; i += lowbit(i)) tree[i][id] += k; }
int query(int r, int id) {
	int sum = 0;
	for (int i = r + 1; i; i -= lowbit(i)) sum += tree[i][id];
	return sum;
}
signed main() {
	ios;
	int ans = 0;
	in >> n >> q;
	add(0, n, 0), add(0, n, 1);
	for (int i = 1; i <= q; i++) {
		char op;
		int x;
		in >> op >> x;
		if (op == '1') ans += query(i, 1) - query(tim[x][0] - 1, 1), add(tim[x][0], -1, 0), add(i, 1, 0), tim[x][0] = i;
		else ans -= query(i, 0) - query(tim[x][1], 0), add(tim[x][1], -1, 1), add(i, 1, 1), tim[x][1] = i;
		out << ans << '\n';
	}
	return 0;
}
```

---

### 题解 14：题解：AT_abc461_e [ABC461E] E-liter

- 作者：C202301（UID 975726）
- 发布时间：2026-06-07 11:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qduahoot

赛时差点挂在这题了，记录一下。

一个比较直接的思路是考虑说每一次操作得到的影响是什么，以增加黑色的为例，发现记上一次覆盖为第 $h$ 次操作，这一次为第 $d$ 次操作，那么事实上增加的是 $(h,d)$ 这些操作中本质不同的第二种操作个数，而本质不同指的是操作的列不同。

然后区间数颜色是经典的，直接维护最后一次操作，用树状数组即可。然后覆盖白色这个操作的同理。注意一下需要特别设置说初始等价于覆盖 $n$ 列白色。然后就做完了，注意树状数组的实现。

时间复杂度 $O((n+q) \log q)$。

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr int N = 3e5;
ll n, q, op, x, lsth[N + 5], lstl[N + 5], sum;
struct BIT {
  ll f[N + 5];
  void init() {memset(f, 0, sizeof(f)); }
  void Add(ll x, ll y) {if(x == 0) return; for(; x <= q + 1; x += x & (-x)) f[x] += y; }
  ll Sum(ll x) {ll d = 0; for(; x; x -= x & (-x)) d += f[x]; return d; }
}b[2];
int main() {
  cin >> n >> q;
  b[0].init(), b[1].init();
  for(int i = 1; i <= n; ++i) {
    lsth[i] = 1;
    b[1].Add(1, 1);
  }
  for(int T = 2; T <= q + 1; ++T) {
    cin >> op >> x;
    if(op == 2) {
      sum -= b[0].Sum(T) - b[0].Sum(lsth[x]);
      b[1].Add(lsth[x], -1), b[1].Add(T, 1);
      lsth[x] = T;
    } else {
      sum += b[1].Sum(T) - b[1].Sum(lstl[x]);
      b[0].Add(lstl[x], -1), b[0].Add(T, 1);
      lstl[x] = T;
    }
    cout << sum << endl;
  }
  return 0;
}```
::::

---

### 题解 15：题解：AT_abc461_e [ABC461E] E-liter

- 作者：W_C_B_H（UID 527300）
- 发布时间：2026-06-07 11:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xtas4iit

题意简述：有一个初始全白的 $N\times N$ 网格，给定 $Q$ 次操作，每次操作为染黑一行或染白一列，每次操作后求当前网格内黑格子个数。$1\le N,Q\le3\times10^5$。

提供一种比较神秘的莫队做法。注意到一次操作 $1$ 的贡献（即染黑的格子数）等于「从上次染黑该行的时刻起到现在为止，不同的列操作数量」（两个列操作不同当且仅当它们染白的列不同，下文行操作同理）；而一次操作 $2$ 的贡献**的相反数**（即染白的格子数，因为把格子染白会造成负贡献，故取相反数）等于「从上次染白该列的时刻起到现在为止，不同的行操作数量」。

于是在读入操作时维护两个数组 $lst1_i,\ lst2_i$，分别表示上一次染黑第 $i$ 行和染白第 $i$ 列的时刻，以操作 $1$ 为例，想要求出其贡献就相当于询问从「第一个时刻 $>lst1_i$ 的操作 $2$」到「目前最后一次操作 $2$」之间不同列操作的数量，其中前者可以 `upper_bound` 求出，后者分别维护已有的两种操作的数量即可。操作 $2$ 的贡献同理。

注意到「第 $[l,r]$ 次行操作里不同的操作数量」可以通过记录当前区间里每种操作的出现次数，实现 $O(1)$ 转移到 $[l-1,r],[l+1,r],[l,r-1],[l,r+1]$，于是离线下来莫队即可，列操作同理地再做一次莫队即可。最后把所有操作按原本的时间顺序排好，依次累加贡献即可。

注意由于网格初始是全白的，故需要在记录操作 $2$ 的数组开头预先插入 $N$ 次位于第 $0$ 时刻的操作，把每一列染白。如此处理后为了正常进行二分，初始时还需将 $lst1$ 全部置为 $-1$，$lst2$ 全部置为 $0$。并且记录操作 $2$ 的数组需要开两倍空间。

[Submission](https://atcoder.jp/contests/abc461/submissions/76497621) & Code：

```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int inf = 0x3f3f3f3f;
const int N = 300005;
struct query {
    int id, x, l, r, ans;
} a[N], b[N << 1];
int n, q, cnt1 = 0, cnt2 = 0, lst1[N], lst2[N];
int B, L, R, vis[N], cur;
bool cmp1(int y_, query x_) { return y_ < x_.id; }
bool cmp2(query x_, query y_) {
    if (x_.l / B != y_.l / B) return x_.l / B < y_.l / B;
    if (x_.l / B % 2) return x_.r > y_.r;
    return x_.r < y_.r;
}
bool cmp3(query x_, query y_) { return x_.id < y_.id; }
void move(query *c, int p, int d) {
    int x = c[p].x;
    if (d == 1 && !vis[x]) cur++;
    vis[x] += d;
    if (d == -1 && !vis[x]) cur--;
}
signed main() {
    memset(lst1, -1, sizeof lst1);
    cin >> n >> q;
    B = sqrt(n);
    for (int i = 1; i <= n; i++) b[++cnt2] = {0, i, 0, 0, 0};
    for (int i = 1; i <= q; i++) {
        int op, x;
        cin >> op >> x;
        if (op == 1) {
            a[++cnt1] = {i, x, upper_bound(b + 1, b + 1 + cnt2, lst1[x], cmp1) - b, cnt2, 0};
            lst1[x] = i;
        } else {
            b[++cnt2] = {i, x, upper_bound(a + 1, a + 1 + cnt1, lst2[x], cmp1) - a, cnt1, 0};
            lst2[x] = i;
        }
    }
    sort(a + 1, a + 1 + cnt1, cmp2);
    memset(vis, 0, sizeof vis);
    L = a[1].l, R = L - 1, cur = 0;
    for (int i = 1; i <= cnt1; i++) {
        while (L > a[i].l) move(b, --L, 1);
        while (R < a[i].r) move(b, ++R, 1);
        while (L < a[i].l) move(b, L++, -1);
        while (R > a[i].r) move(b, R--, -1);
        a[i].ans = cur;
    }
    sort(a + 1, a + 1 + cnt1, cmp3);
    sort(b + 1 + n, b + 1 + cnt2, cmp2);
    memset(vis, 0, sizeof vis);
    L = b[n + 1].l, R = L - 1, cur = 0;
    for (int i = n + 1; i <= cnt2; i++) {
        while (L > b[i].l) move(a, --L, 1);
        while (R < b[i].r) move(a, ++R, 1);
        while (L < b[i].l) move(a, L++, -1);
        while (R > b[i].r) move(a, R--, -1);
        b[i].ans = cur;
    }
    sort(b + 1 + n, b + 1 + cnt2, cmp3);
    for (int i = 1, j = 1, k = n + 1, ans = 0; i <= q; i++) {
        if (a[j].id == i) {
            ans += a[j].ans;
            j++;
        } else {
            ans -= b[k].ans;
            k++;
        }
        cout << ans << '\n';
    }
    return 0;
}
```

---

### 题解 16：AT_abc461_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-06-07 10:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s3fsmmer

![](https://cdn.luogu.com.cn/upload/image_hosting/soihngtz.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/wn1rarxo.png)

好绝望啊我去。

---

记录 $ln$ 和 $lm$ 两个数组，其中 $ln_i$ 表示第 $i$ 行最后一次被刷黑的时间节点（按照操作顺序编号时间），$lm_j$ 同理表示第 $j$ 列最后一次被刷白的时间节点。那么对于一个 $(i,j)$ 位置，它为黑当且仅当 $ln_i > lm_j$。

那么操作做的就是修改一个 $ln_x$ 或 $lm_x$。为了体现最开始是全白，可以让 $ln_i = 0$ 且 $lm_i = 1$，那么后续修改的时候就需要赋值操作编号 $+1$。

#### 操作 $1$：把某行刷黑

也就是给定一个 $x$ 让 $ln_x = T+1$，这个 $T$ 表示当前操作的编号（第 $T$ 次操作）。

会新增多少个黑点呢？我们只需要统计对于所有 $i \in [1,n]$ 有多少 $lm_i > ln_x$（原来是白点），由于 $lm_i$ 最多为 $Q+1$，可以通过权值树状数组维护其个数。

修改可以维护数组（单点修改是 $O(1)$ 的），同时也要维护对应的权值树状数组。

#### 操作 $2$：把某列刷白

也就是给定一个 $x$ 让 $lm_x = T+1$（$T$ 的含义与前面类似）。

会减少多少个黑点呢？我们只需要统计对于所有 $i \in [1,n]$ 有多少 $ln_i > lm_x$（原来是黑点），$ln_i$ 也最多只有 $Q+1$ 也是权值树状数组维护。

---

那么就做完了，对于 $ln$ 和 $lm$ 分别开一棵权值树状数组对应维护即可。注意由于 $0$（$ln_i$ 的初值）是不好存进权值树状数组的，所以可以再整体偏移 $+2$，最后的最大值就是 $Q+2$。

最后的时间复杂度是 $O(Q \log Q)$，是的你没看错 $n$ 根本没出场嘿嘿。

::::success[code && [submission](https://atcoder.jp/contests/abc461/submissions/76486231)]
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
const int N = 3e5+5;
int n,Q,ln[N],lm[N];
LL c[2][N],Ans;
//0:ln , 1:lm
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void upd(int o,int u,int k){
    while(u<=Q+2)
        c[o][u]+=k,u+=u&-u;
    return;
}
LL ask(int o,int u){
    LL sum=0;
    while(u)sum+=c[o][u],u-=u&-u;
    return sum;
}
int main(){
    n=read(),Q=read();
    for(int i=1;i<=n;i++)
        ln[i]=1,lm[i]=2,
        upd(0,ln[i],1),upd(1,lm[i],1);
    for(int t=1;t<=Q;t++){
        int opt=read(),x=read();
        if(opt==1){
            LL add=ask(1,Q+2)-ask(1,ln[x]);
            upd(0,ln[x],-1);
            ln[x]=t+2;upd(0,ln[x],1);
            Ans+=add;
        }else{
            LL del=ask(0,Q+2)-ask(0,lm[x]);
            upd(1,lm[x],-1);
            lm[x]=t+2;upd(1,lm[x],1);
            Ans-=del;
        }cout<<Ans<<"\n";
    }
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 17：题解：AT_abc_e：E-liter

- 作者：Kyleshao（UID 758513）
- 发布时间：2026-06-07 09:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qop3wbq7

# 题解：AT_abc_e：E-liter
## 写在前面
本文介绍四种方法，只有一种能过，笔者在考场上写了第二种，TLE了，于是为了泄愤，这篇文章诞生了。
## 题意
[传送门](https://www.luogu.com.cn/problem/AT_abc461_e)

有一个矩阵，一开始都是白的。有两种操作：把一行涂黑，或者把一列涂白，每次操作后求当前矩阵中有多少个涂黑的格子。
## 法一：暴力
时间复杂度：$O(QN^2)$

空间复杂度：$O(N^2)$

很明显过不了。

:::error[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
int a[1005][1005];
int main()
{
    int n,q;
    cin>>n>>q;
    while (q--)
    {
        int op;
        cin>>op;
        if (op==1)
        {
            int r;
            cin>>r;
            for (int i=1;i<=n;i++)  a[r][i]=1;
        }
        else
        {
            int c;
            cin>>c;
            for (int i=1;i<=n;i++)  a[i][c]=0;
        }
        int cnt=0;
        for (int i=1;i<=n;i++)
        {
            for (int j=1;j<=n;j++)
            {
                cnt+=a[i][j];
            }
        }
        cout<<cnt<<endl;
    }
}
```
:::
## 法二：分块
[分块](https://oi-wiki.org/ds/decompose/)

笔者写的就是这个，然后T了。

我们发现对于每一行，在当前时间和上次更新时间之间所有**不重复的**被更新的列数就是这段时间内变白的格子数，那么总共的黑格数量要加上这些变白的格子。

形象的说，假如该行上次更新时间为 $lst$，第 $i$ 列的时间戳是 $tcol_i$，那么总共的黑格数 $ans$ 就要这样更新：
$$ans\gets ans+\sum_{i=1}^n(tcol_i>lst)$$

而对于每一列，在当前时间和上次更新时间之间所有**不重复的**被更新的行数就是这段时间内变黑的格子数，那么总共的黑格数量要减去这些变黑的格子数。

形象的说，假如该列上次更新时间为 $lst$，第 $i$ 行的时间戳是 $trow_i$，那么总共的黑格数 $ans$ 就要这样更新：
$$ans\gets ans-\sum_{i=1}^n(trow_i>lst)$$

直接按照这个式子来写显然是超时的（$O(QN)$），但是我们可以考虑一下分块，对于行时间戳和列时间戳分块，对于每个块的贡献，可以二分查找一下，然后把所有块的贡献加起来，就是我们上面两个式子要求的值。

- 对于行的更新，二分查找每个列块里面，有多少个列大于上次该行更新，更新 $ans$，然后在一个总的行时间戳里更新时间戳，再更新该行所在块的各个元素并排序。
- 对于列的更新，就是第一条反过来。

分析时间复杂度：
- 初始化块：$O(\sqrt n)$
- 二分查找：$O(\sqrt n\log\sqrt n)$
- 复制进块：$O(\sqrt n)$
- 排序：$O(\sqrt n\log\sqrt n)$
- 单次操作：$O(\sqrt n\log\sqrt n)$
- 所有操作：$O(Q\sqrt n\log\sqrt n)$

乍一看时间复杂度没问题，实际上atcoder专门卡分块，计算器计算后大约是 $3\times10^9$，需要极小的常数才行，但很明显这个算法常数很大。

:::warning[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int kuai[1005][1005];//行块
int dkuai[300005];//块导航
int stkuai[1005];//块首
int kuai2[1005][1005];//列块
int hanglst[300005]/*行历史*/,lielst[300005];//列历史
inline void write(int x)
{
    if (x<0) putchar('-'),x=-x;
    if (x>9) write(x/10);
    putchar(x%10+'0');
}
signed main()
{
    int n,q;
    cin>>n>>q;
    int kuaicnt=0;
    for (int i=1;i<=n;i+=sqrt(n))
    {
        stkuai[++kuaicnt]=i;
        dkuai[i]=kuaicnt;
    }
    stkuai[kuaicnt+1]=n+1;
    int ls=0;
    for (int i=1;i<=n;i++)
    {
        if (dkuai[i])   ls=dkuai[i];
        else
        {
            dkuai[i]=ls;
        }
    }
    int ans=0;
    for (int i=1;i<=q;i++)
    {
        int op;
        cin>>op;
        if (op==1)
        {
            int r;
            cin>>r;
            int sum=0;
            for (int j=1;j<=kuaicnt;j++)
            {
                if (hanglst[r]<=kuai2[j][1])    sum+=stkuai[j+1]-stkuai[j];
                else if (hanglst[r]>kuai2[j][stkuai[j+1]-stkuai[j]])  continue;
                else    sum+=kuai2[j]+stkuai[j+1]-stkuai[j]+1-lower_bound(kuai2[j]+1,kuai2[j]+stkuai[j+1]-stkuai[j]+1,hanglst[r]);
            }
            ans+=sum;
            hanglst[r]=i;
            for (int j=1;j<=stkuai[dkuai[r]+1]-stkuai[dkuai[r]];j++)
            {
                kuai[dkuai[r]][j]=hanglst[j+stkuai[dkuai[r]]-1];
            }
            sort(kuai[dkuai[r]]+1,kuai[dkuai[r]]+stkuai[dkuai[r]+1]-stkuai[dkuai[r]]+1);
        }
        if (op==2)
        {
            int r;
            cin>>r;
            int sum=0;
            for (int j=1;j<=kuaicnt;j++)
            {
                if (lielst[r]+1<=kuai[j][1])  sum+=stkuai[j+1]-stkuai[j];
                else if (lielst[r]+1>kuai[j][stkuai[j+1]-stkuai[j]])  continue;
                else    sum+=kuai[j]+stkuai[j+1]-stkuai[j]+1-lower_bound(kuai[j]+1,kuai[j]+stkuai[j+1]-stkuai[j]+1,lielst[r]+1);
            }
            ans-=sum;
            lielst[r]=i;
            for (int j=1;j<=stkuai[dkuai[r]+1]-stkuai[dkuai[r]];j++)
            {
                kuai2[dkuai[r]][j]=lielst[j+stkuai[dkuai[r]]-1];
            }
            sort(kuai2[dkuai[r]]+1,kuai2[dkuai[r]]+stkuai[dkuai[r]+1]-stkuai[dkuai[r]]+1);
        }
        write(ans);
        cout<<endl;
    }
}
```
:::
## 法三：前缀和与差分
[前缀和与差分](https://oi-wiki.org/basic/prefix-sum/)

我们可以换一种思路：对于每个时间戳，维护一个桶，记录这个时间戳有多少个，那么这个时候就能联想到差分了。

以下设行差分数组为 $d$，行前缀和数组为 $sumd$，列差分数组为 $d2$，列前缀和数组为 $sumd2$，每一行的上次更新记录数组是 $lstrow$，每一列的上次更新记录数组是 $lstcol$，当前时间是 $i$。

初始化：$d_0=N,d2_0=N$

更新行：
$$ans\gets ans+sumd2_i-sumd2_{lstrow_r-1}$$
$$lstrow_r=i$$
$$d_i\gets d_i+1,d_{lstrow_r}\gets d_{lstrow_r}-1$$
$$sumd_j\gets \sum_{k=1}^j d_k$$
更新列：
$$ans\gets ans-sumd_i-sumd_{lstcol_c-1}$$
$$lstcow_c=i$$
$$d2_i\gets d2_i+1,d2_{lstcol_c}\gets d2_{lstcol_c}-1$$
$$sumd2_j\gets \sum_{k=1}^j d2_k$$
这样就完成了，时间复杂度是 $O(Q^2)$，仍然需要优化。
## 正解：树状数组
[树状数组](https://oi-wiki.org/ds/fenwick/)

聪明的同学们已经发现了，前面就是一个经典的单点修改，区间查询的例子，那么就是树状数组来维护了，时间复杂度 $O(Q\log Q+N)$
:::info[正解]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int lowbit(int x){return (x&-x);}
int q;
int c[300005],c2[300005];
void add(int x,int y)
{
    if (x<=0)   return ;
    for (int i=x;i<=q+1;i+=lowbit(i)) c[i]+=y;
}
int ask(int x)
{
    if (x<=0)   return 0;
    int ans=0;
    for (int i=x;i;i-=lowbit(i))    ans+=c[i];
    return ans;
}
void add2(int x,int y)
{
    if (x<=0)   return ;
    for (int i=x;i<=q+1;i+=lowbit(i)) c2[i]+=y;
}
int ask2(int x)
{
    if (x<=0)   return 0;
    int ans=0;
    for (int i=x;i;i-=lowbit(i))    ans+=c2[i];
    return ans;
}
int hanglst[300005],lielst[300005];
signed main()
{
    int n;
    cin>>n>>q;
    add(1,n);
    add2(1,n);
    int ans=0;
    for (int i=1;i<=n;i++)  hanglst[i]=lielst[i]=1;
    for (int i=1;i<=q;i++)
    {
        int op;
        cin>>op;
        if (op==1)
        {
            int r;
            cin>>r;
            add(i+1,1);
            add(hanglst[r],-1);
            ans+=ask2(i);
            ans-=ask2(hanglst[r]-1);
            hanglst[r]=i+1;
        }
        else
        {
            int c;
            cin>>c;
            add2(i+1,1);
            add2(lielst[c],-1);
            ans-=ask(i+1);
            ans+=ask(lielst[c]);
            lielst[c]=i+1;
        }
        cout<<ans<<endl;
    }
}
```
:::
## 写在后面
这个故事告诉我们一个道理，$\log \sqrt n$ 也是时间，如果有办法减掉分块的这一维，就可以用分块获得正解。~~可是我想不到，我考场上怎么那么后知后觉啊啊啊！~~

制作不易，请管理员大大通过。

---

### 题解 18：题解：AT_abc461_e [ABC461E] E-liter

- 作者：_Love_Cat_（UID 1042986）
- 发布时间：2026-06-07 09:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xqj3656r

- 如果把某一行涂黑，那么涂黑得个数就等于上一次对这一行操作到现在的时间内，有几次操作 2。
- 如果把某一列涂白，那么涂白得个数就等于上一次对这一列操作到现在的时间内，有几次操作 1。

显然上述的可以用树状数组维护时间段内操作个数。
```cpp
#include <bits/stdc++.h>
using namespace std;
int n, q;
int lr[300001], lc[300001];
bool vr[300001];
long long ans;
struct bit
{
	int t[300001];
	void init() {memset(t, 0, sizeof t);}
	void update(int x, int k)
	{
		for (; x <= q; x += x & -x) t[x] += k;
	}
	int query(int x)
	{
		int ans = 0;
		for (; x; x -= x & -x) ans += t[x];
		return ans;
	}
} R, C;
int main()
{
	R.init();
	C.init();
	cin >> n >> q;
	for (int i = 1; i <= q; i ++ )
	{
		int opt, x;
		cin >> opt >> x;
		if (opt == 1)
		{
			if (!vr[x])
			{
				vr[x] = 1;
				ans += n;
			}
			else
			{
				ans += C.query(i) - C.query(lr[x]);
				R.update(lr[x], -1);
			}
			R.update(i, 1);
			lr[x] = i;
		}
		else
		{
			ans -= R.query(i) - R.query(lc[x]);
			if (lc[x]) C.update(lc[x], -1);
			C.update(i, 1);
			lc[x] = i;
		}
		cout << ans << endl;
	}
	return 0;
}
```

---

### 题解 19：题解：AT_abc461_e [ABC461E] E-liter

- 作者：int4399（UID 977901）
- 发布时间：2026-06-07 08:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cq3nbskd

题意：有 $n\times n$ 的网格，支持一行推平成 $1$，一列推平成 $0$，每次操作后求 $1$ 的个数。

首先考虑假设每次只问你 $a_{i,j}$ 怎么做，我们只需要维护该行的修改时间和该列的修改时间，比大小即可得到答案，考虑怎么求和，即 $\sum\limits_{i=1}^n\sum\limits_{j=1}^n[r_{i,j}>c_{i,j}]$。

考虑换维，我们维护时间，设 $fr_i,fc_i$ 分别表示修改时间为 $i$ 的行的数量、修改时间为 $i$ 的列的数量，那么答案就是 $\sum\limits_{i=1}^n fr_i\times (\sum\limits_{j=1}^{i-1} fc_i)$，我们维护增量。

每次修改一行，会让 $fr_{oldtime}\gets fr_{oldtime}-1,fr_i\gets fr_i+1$，那么增量就是 $\sum\limits_{j=oldtime+1}^{i-1} fc_i$，修改一列同理，那么单点改，区间查用树状数组简单维护即可，复杂度 $O(n\log n)$。

```
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N=3e5+5; 
ll n,q,ans;
map<int,int> r,c;
struct BIT{
	ll tr[N];
	void add(int x,int v){for(;x<=q+1;x+=x&-x) tr[x]+=v;}
	ll query(int x,ll res=0){for(;x;x-=x&-x) res+=tr[x];return res;}
}R,C;
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>q,R.add(1,n),C.add(1,n);
	for(int i=1,op,x;i<=q;i++){
		cin>>op>>x;
		if(op==1) ans+=C.query(i)-C.query(r[x]),R.add(r[x]+1,-1),R.add(i+1,1),r[x]=i;
		else ans-=R.query(i+1)-R.query(c[x]+1),C.add(c[x]+1,-1),C.add(i+1,1),c[x]=i;
		cout<<ans<<'\n';
	}return 0;
}
```

---

