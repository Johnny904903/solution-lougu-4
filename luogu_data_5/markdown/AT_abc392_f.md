# AT_abc392_f [ABC392F] Insert

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 二分, 平衡树, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc392_f

## 题目描述

[problemUrl]: https://atcoder.jp/contests/abc392/tasks/abc392_f

初始时有一个空数组 $A$。按 $i=1,2,\ldots,N$ 的顺序依次执行以下操作：

- 将数字 $i$ 插入到 $A$ 的前数第 $P_i$ 个位置。
  - 更准确地说，将 $A$ 替换为「$A$ 的前 $P_i-1$ 个元素」「数字 $i$」「$A$ 的第 $P_i$ 个元素及之后的元素」按此顺序连接后的结果。

请输出所有操作完成后最终的数组 $A$。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$  
$P_1$ $P_2$ $\ldots$ $P_N$

## 输出格式

设所有操作完成后的数组为 $(A_1,\ldots,A_N)$，请按顺序输出 $A_1,\ldots,A_N$，用空格分隔。

## 样例

### 样例输入 #1

```text
4
1 1 2 1
```

### 样例输出 #1

```text
4 2 3 1
```

### 样例输入 #2

```text
5
1 2 3 4 5
```

### 样例输出 #2

```text
1 2 3 4 5
```

## 提示

### 约束条件

- $1 \leq N \leq 5 \times 10^5$
- $1 \leq P_i \leq i$
- 输入均为整数

### 样例解释 1

操作过程如下：
- 将数字 $1$ 插入到 $A$ 的前数第 $1$ 个位置，此时 $A=(1)$
- 将数字 $2$ 插入到 $A$ 的前数第 $1$ 个位置，此时 $A=(2,1)$
- 将数字 $3$ 插入到 $A$ 的前数第 $2$ 个位置，此时 $A=(2,3,1)$
- 将数字 $4$ 插入到 $A$ 的前数第 $1$ 个位置，此时 $A=(4,2,3,1)$

翻译由 DeepSeek R1 完成

## 题解（共 19 篇，已抓取 19 篇）

### 题解 1：ABC392 F 题解

- 作者：chenxi2009（UID 1020063）
- 发布时间：2025-02-09 11:34
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/q75ezked

## 思路
尝试倒着插入。显然每一个元素都插入当前为空的第 $P_i$ 个位置。接下来要动态查找这个位置。

如果我们尝试使用一个数组 $b$ 去记录每个位置是否为空，那么要求查找这个位置等价于找到一个尽量靠左的位置 $x$，使 $\sum_{i=1}^xb_i=P_i$。可以用树状数组或线段树动态维护一段区间上 $b_i$ 的和，然后使用树状数组二分/线段树上二分即可。

时间复杂度 $O(N\log N)$。

树状数组二分显然比线段树二分用着方便，不会的可以对照代码浅学一下，原理是每次前跳一个逐渐变小的二的幂，而树状数组被跳到的位置保存的必然是被跳的这一段区间的和。\
缺点是要求内容必须可以被树状数组前缀维护，且只能求满足要求的最靠右的位置。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,p[600000],c[600000],b[600000],a[600000],w,sum;
inline int lowbit(int x){
    return x & -x;
}
inline void upd(int x,int y){
    for(;x <= n;x += lowbit(x)) c[x] += y;
    return;
}
int main(){
    scanf("%d",&n);
    for(int i = 1;i <= n;i ++) scanf("%d",&p[i]);
    for(int i = 1;i <= n;i ++) upd(i,1);
    for(int i = n;i;i --){
        w = sum = 0;
        for(int j = 20;~j;j --){//树状数组二分，用它找出删除元素左边的一个元素
            if(w + (1 << j) <= n && sum + c[w + (1 << j)] < p[i]){//尝试 w+2^j 是否可行
                sum += c[w += 1 << j];
            }
        }
        b[i] = w + 1;
        upd(w + 1,-1);//删除元素
    }
    for(int i = 1;i <= n;i ++) a[b[i]] = i;
    for(int i = 1;i <= n;i ++) printf("%d ",a[i]);
    return 0;
}
```

---

### 题解 2：题解：AT_abc392_f [ABC392F] Insert

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-02-14 09:23
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/ep254jxi

ABC 时出去练体育了，回来一看，ABC 机房大众分 ABCDF。震撼。

这题机房都写的平衡树，提供一个线段树做法。

首先将所有操作倒序进行。每一个操作即为插入目前编号第 $a_i$ 小的**空位**。

因为空位均小于目前插入的数。所以其排名即为 $a_i$。

用样例 $1$ 模拟一下这个过程：

$a=[1,1,2,1]$

$ans=[?,?,?,?]$

$a_4=1$，所以将 $4$ 插入第一个空位，$ans=[4,?,?,?]$。

$a_3=2$，所以将 $3$ 插入第二个空位，$ans=[4,?,3,?]$。

$a_2=1$，所以将 $2$ 插入第一个空位，$ans=[4,2,3,?]$。

$a_1=1$，所以将 $1$ 插入第一个空位，$ans=[4,2,3,1]$。

直接用线段树维护即可。可以在同一个函数内完成 modify 和 query 两种操作。

时间复杂度 $O(n\log n)$。


```cpp
#include<bits/stdc++.h>
using namespace std;

int n;
int a[5*114514];
struct node{
	int l,r;
	int num;
}tree[3*1919810];
void pushup(int id){
	tree[id].num=tree[id*2].num+tree[id*2+1].num;
}
void build(int id,int l,int r){
	tree[id].l=l;tree[id].r=r;
	if(l==r){
		tree[id].num=1;
		return;
	}
	int mid=l+r>>1;
	build(id*2,l,mid),build(id*2+1,mid+1,r);
	pushup(id);
}
int binary(int id,int x){
	//id 号点 x 排名 
	int l1=tree[id].l;
	int r1=tree[id].r;
//	cout<<id<<' '<<l1<<' '<<r1<<' '<<x<<' '<<tree[id].num<<endl;
	if(l1==r1){
		tree[id].num=0;
		return l1;
	}	
	int ret=0;
	if(tree[id*2].num>=x)	ret=binary(id*2,x);
	else	ret=binary(id*2+1,x-tree[id*2].num);
	pushup(id);
	return ret; 
}
int include13[5*114514]; 
int include13_fAKe[5*114514]; 
int main(){ 
	cin>>n;
	build(1,1,n);
	for(int i=1;i<=n;i++){
		cin>>a[i];
	} 
	for(int i=n;i>=1;i--){
		int now=binary(1,a[i]);
//		cout<<now<<endl; 
//		cout<<endl;
		include13[i]=now;
	}
	for(int i=1;i<=n;i++){
		include13_fAKe[include13[i]]=i;
	}
	for(int i=1;i<=n;i++){
		cout<<include13_fAKe[i]<<' ';
	}
	cout<<endl;
} //ABC392F
```

---

### 题解 3：题解：AT_abc392_f [ABC392F] Insert

- 作者：Hughpig（UID 646208）
- 发布时间：2025-02-15 10:36
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/9bpdxpn8

考虑从后往前插入每个数，这样某个数被插入后位置就不用改了。

假设我们要把 $i$ 插入到 $1\sim i$ 组成的排列的 $A_i$ 位置，我们考虑 $i$ 在最终排列上的位置。$i$ 后面的数的位置都已经被固定了，所以 $i$ 的位置就是空位置中的第 $A_i$ 个。

我们该如何快速找到第 $A_i$ 个空位置呢？用权值树状数组维护对于位置 $i$ 共有多少个在 $i$ 之前（包括 $i$）的位置被用了，记作 $c_i$。

我们假设第 $A_i$ 个空位置为 $p$，则 $p$ 会满足 $p-c_i=A_i$，在树状数组上二分查找即可。插入一个数后要更新树状数组。

时间复杂度 $\mathcal{O(n\log^2n)}$。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define up(l,r,i) for(int i=(l);(i)<=(r);++i)

constexpr int N=5e5+9;

ll lowbit(ll x){
	return x&(-x);
}

ll n,p[N],ans[N],c[N];

void add(ll p,ll x){
	for(;p<=n;p+=lowbit(p))c[p]+=x;
}

ll query(ll p){
	ll ret=0;
	for(;p;p-=lowbit(p))ret+=c[p];
	return ret;
}

int main()
{
	cin>>n;
	up(1,n,i){
		cin>>p[i];
	}
	for(int i=n;i;--i){
		ll l=1,r=n,mid,pos=1;
		while(l<=r){
			mid=(l+r)>>1;
			if(query(mid)+p[i]<=mid){
				r=mid-1,pos=mid;
			}else l=mid+1;
		}
		ans[pos]=i;
		add(pos,1);
	}
	up(1,n,i)cout<<ans[i]<<' ';
}
```

---

### 题解 4：ABC392F

- 作者：XXh0919（UID 814145）
- 发布时间：2025-02-08 22:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/o3h32ysb

有史以来第一次做出 F 题，写一篇题解纪念一下。

### 题意

有一个空数组 $A$。对于 $i=1,2,…,N$，按顺序执行以下操作：
将数字 $i$ 插入指定位置上的数字的前面。

输出完成所有操作后得到的最终数组 $A$。

### 解法

平衡树板子题。我们可以维护一棵平衡树，用来解决插入的问题。这里我用的 FHQ-Treap，因为它比 Splay 好写。每当插入一个数时就将平衡树分裂成两棵，然后将新节点合并到指定的位置，然后再将这两棵树合并，最后按照中序遍历输出即可。

模板题没什么好说的，照着板子打就行了。

### Code

```cpp
#include<bits/stdc++.h>
#define rep(i,a,b) for(int i=(a);i<=(b);++i)
#define per(i,a,b) for(int i=(a);i>=(b);--i)
using namespace std;
const int N = 1e6 + 15, inf = 1e9 + 7;

const int I_LOVE_CCF = 1;

mt19937 rnd (114514);

int n, root, idx;
struct FHQ {
	int l, r;
	int size;
	int val;
	int rd;
}tr[N];

inline int read (int &n) {
	int x = 0, f = 1;
	char ch = getchar ();
	while (! isdigit (ch)) {
		if (ch == '-') f = -1;
		ch = getchar ();
	}
	while (isdigit (ch)) {
		x = (x << 1) + (x << 3) + (ch ^ 48);
		ch = getchar ();
	}
	n = x * f;
	return n;
}

void push_up (int u) {
	tr[u].size = tr[tr[u].l].size + tr[tr[u].r].size + 1;
}

void split (int now, int k, int &x, int &y) {
	if (!now) {x = y = 0; return ;}
	if (k <= tr[tr[now].l].size) {
		y = now;
		split (tr[now].l, k, x, tr[now].l);
	} else {
		x = now;
		split (tr[now].r, k - tr[tr[now].l].size - 1, tr[now].r, y);
	}
	push_up (now);
}//分裂

int merge (int u, int v) {
	if (!u || !v) return u | v;
	if (tr[u].rd < tr[v].rd) {
		tr[u].r = merge (tr[u].r, v);
		push_up (u);
		return u;
	} else {
		tr[v].l = merge (u, tr[v].l);
		push_up (v);
		return v;
	}
}//合并

int get_node (int val) {
	tr[++ idx].val = val;
	tr[idx].rd = rnd ();
	tr[idx].size = 1;
	return idx;
}

void insert (int val, int p) {
	int x = 0, y = 0;
	split (root, p, x, y);
	root = merge (merge (x, get_node (val)), y);
}//插入

void print (int rt) {
	if (tr[rt].l) print (tr[rt].l);
	printf ("%d ", tr[rt].val);
	if (tr[rt].r) print (tr[rt].r);
}//中序遍历输出

signed main () {
	read (n);
	rep (i, 1, n) {
		int p;
		read (p);
		insert (i, p - 1);//因为我这里默认插入在后面，所以减了 1
	}
	print (root);
	return 0;
}
```

---

### 题解 5：Atcoder ABC 392 F 题解

- 作者：shiziyu111（UID 615607）
- 发布时间：2025-02-10 07:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/s6ntffbm

## 题目大意
给定一个空序列 $A$，按照 $i=1,2,...,N$ 的顺序分别插入到第 $P_i$ 的位置，求插入完成的数列。
## 思路
好家伙，这不是平衡树的裸题吗？~~而且上一周才学过~~。

所以，我就把之前的代码给暴改了一番。

使用 Fhq，对于每一个插入操作我们只需要先将数列按排名分裂，再将该数列以左、待插入数、右合并即可。
## Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int MAXN = 1e6 + 1e5 + 5;
const int inf = 1e18;
const int mod = 998244353;
mt19937 laoxu(114514);
int a[MAXN],opt,cnt,root,idx,b[MAXN];
int name[MAXN];
struct Node{
	int l,r;
	int val,rnd;
	int size,lazy;
}tr[MAXN];
void push_up(int x)
{
	tr[x].size=tr[tr[x].l].size+tr[tr[x].r].size+1;
}
int get_node(int val)
{
	idx++;
	tr[idx].val=val;
	tr[idx].rnd=laoxu();
	tr[idx].size=1;
	return idx;
}
void split(int now,int k,int &x,int &y)
{
	if(!now)
	{
		x=y=0;
		return;
	}
	if(k>tr[tr[now].l].size)
	{
		x=now;
		split(tr[now].r,k-tr[tr[now].l].size-1,tr[now].r,y);		
	} 
	else
	{
		y=now;
		split(tr[now].l,k,x,tr[now].l);
	}
	push_up(now);
}
int merge(int u,int v)
{
	if(!u||!v)
	{
		return u|v;
	}
	if(tr[u].rnd<tr[v].rnd)
	{
		tr[u].r=merge(tr[u].r,v);
		push_up(u);
		return u;
	}
	else
	{
		tr[v].l=merge(u,tr[v].l);
		push_up(v);
		return v;
	}
}
void insert(int ak,int k)
{
	int x,y;
	split(root,ak,x,y);
	root=merge(x,merge(get_node(k),y));
}
signed main() 
{
	int are,n,m,x,y,z,w,q;
	string o;
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		name[i]=i;
		cin>>are;
		insert(are-1,i);
	}
	for(int i=1;i<=n;i++)
	{
		split(root,i-1,x,y);
		split(y,1,z,w);
		cout<<name[tr[z].val]<<" ";;
		root=merge(x,merge(z,w));
	}
	return 0;
}
```

---

### 题解 6：题解：AT_abc392_f [ABC392F] Insert

- 作者：FrozenRose（UID 1425632）
- 发布时间：2025-12-23 18:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jpinjx5s

看了一圈题解区的大佬们的代码也太长了，发一篇自己的。

## STL: rope

众所周知，rope 是一个类似平衡树的东西，支持很多操作。

介绍其中的 $1$ 种用法（使用 $a$ 作为一个 rope）：

`a.insert(pos,x)` 在 $pos$ 位置后插入 $x$，注意 rope 的位置是从 $0$ 开始的，单次操作复杂度大概是 $O(N \log N)$。

又已知 rope 可以使用 `for(auto i:a)`进行遍历。

所以本题就直接最朴素地做，大概 16 行，目前见到过的最短的 F：

```cpp
#include<bits/stdc++.h>
#include<bits/extc++.h>
using namespace std;
using namespace __gnu_cxx;
rope<int>tr;
int main()
{
	int n;cin>>n;
	for(int i=1;i<=n;i++)
	{
		int x;cin>>x;x--;
		tr.insert(x,i);
	}
	for(auto i:tr)cout<<i<<' ';
	return 0;
}
```

---

### 题解 7：abc392f

- 作者：Fall_Dream（UID 1373205）
- 发布时间：2025-02-08 22:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kimozt1g

线段树 or 树状数组裸题。~~这场 abc 全是数据结构裸题？~~

### 题意

有一个空数组 $A$，对于 $i=1\sim n$，将 $i$ 插入到 $A_{P_i-1}$ 和 $A_{P_i}$ 之间，最后输出 $A$。

### 思路

首先，逆推一下可发现题意可转化为 $i$ 从 $n$ 至 $1$ 将 $a_x \gets i$。（$x$ 为第 $P_i$ 个从未被赋过值的位置，有点类似哈希冲突的线性探测法）\
考虑线段树，每个节点保存这个区间的未赋值位置的数量。写完依照此逻辑的单点修改未赋值位置和查询第 $k$-th 个未赋值位置后就可以 AC 了。\
复杂度显然 $O(n \log n)$。

### 代码（由于习惯，$P_i$ 写为 $op_i$）

```
#include<bits/stdc++.h>
#define rep(i,l,r) for(auto i=l;i<=r;i++)//方便
#define int long long
constexpr int inf=1e18,N=5e5+5,mod=998244353,NN=1005;//N 开小见祖宗！
using namespace std;
auto INEVERAKIOI=cin.tie(0)->sync_with_stdio(0);
int a[N],op[N];
struct segTree{
	int tr[N<<2];
	void build(int R,int l,int r){
		if(l==r)tr[R]=1;//l=r 时当然是 1。
		else{
			int mid=l+r>>1;
			build(R<<1,l,mid),build(R<<1|1,mid+1,r);
			tr[R]=tr[R<<1|1]+tr[R<<1];//pushup
		}
	}
	void update(int R,int l,int r,int x){//a_x 的未赋值位置 -1
		if(l==r)tr[R]--;//修改
		else{
			int mid=l+r>>1;
			if(x<=mid)update(R<<1,l,mid,x);
			else update(R<<1|1,mid+1,r,x);
			tr[R]=tr[R<<1|1]+tr[R<<1];//pushup
		}
	}
	int query(int R,int l,int r,int k){//query 有点类似 Treap 的 kth。如果左区间数额不足 k 个去右区间，反之亦然
		if(l==r) return l;
		int mid=l+r>>1;
		if(tr[R<<1]<k)
			return query(R<<1|1,mid+1,r,k-tr[R<<1]);//减去左区间数额
		else
			return query(R<<1,l,mid,k);
	}
}t;
signed main(){
	int n,tmp;cin>>n;
	rep(i,1,n) cin>>op[i];
	t.build(1,1,n);//建树
	for(int i=n;i;i--){
		tmp=t.query(1,1,n,op[i]);//找到第 P_i 个从未被赋过值的位置
		a[tmp]=i;//赋值
		t.update(1,1,n,tmp);//名额占了所以未赋值位置 -1
	}
	rep(i,1,n) cout<<a[i]<<" ";//输出
} 
```

---

### 题解 8：ABC392F Insert 题解

- 作者：Accpter（UID 902158）
- 发布时间：2025-02-15 08:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/z7gq7i5i

# ABC392F Insert 题解

## 题目大意

[题目传送门](https://www.luogu.com.cn/problem/AT_abc392_f) 

[atcoder 原题](https://atcoder.jp/contests/abc392/tasks/abc392_f)

给出一个 $1 \sim n$ 的序列 $p$。
有一个空数组 $A$，对于每个 $i \in [1, n]$，依次把 $i$ 插入进 $A$ 中，使 $i$ 为 $A$ 的第 $p_i$ 个元素。

## 思路

### 思路 1：插入中值法

不难发现，使 $i$ 为 $A$ 的第 $p_i$ 个元素这个条件可以看做将 $i$ 插入至 $A_{p_i-1}$ 和 $A_{p_i}$ 的中间。

这样可以再新建一个数组 $w$，表示权值，权值和 $A$ 数组绑定在一起（可以看作是结构体），按权值从小到大排序。

这样在 $A_{p_i-1}$ 和 $A_{p_i}$ 的中间插入可以看做新的权值为 $\dfrac{w_{p_i-1}+w_{p_i}}{2}$，再按 $w$ 排一遍序就行，还可以用平衡树进行优化，时间复杂度为 $O(n \log n)$。

但是有一个问题，因为 $n \le 5 \times 10^5$，所以理论上最小值可以达到 $2^{-5 \times 10^5}$，即使是精度最高的 `long double` 也存不下，所以这种做法不可行。

经过我的测试，这种方法会 WA 7 个点。

### 思路 2：翻转区间法

可以先把每个 $A_i$ 当做是 $i$。

当插入 $i$ 到 $A$ 的第 $p_i$ 个的时候，就是把 $A$ 的 $[p_i,i-1]$ 和 $[i,i]$ 这两个区间交换位置。

进一步，可以把问题转化成先翻转 $A$ 的 $[p_i,i]$ 区间，再翻转 $[p_i+1,i]$ 区间。

最后只需要输出 $A$ 数组即可。

## 代码实现

### 数据结构选择

现在需要一种数据结构，可以高效的翻转区间，并输出最终结果。

这里我采用的是用 FHQ Treap 维护的文艺平衡树。

## Code（只展示关键代码）

```cpp
int newNode(int x){}//新建一个节点x，返回节点编号
int merge(int u, int v){}//合并u和v，返回根节点
void update(int l, int r){}//翻转[l,r]
void printVal(int u){}//输出结果
int main(){
    cin >> n;
    for (int i = 1; i <= n; i++)//加入每个i
        root = merge(root, newNode(i));
    for (int i = 1; i <= n; i++){
        int x;
        cin >> x;
        //翻转[pi,i]与[pi+1,i]
        update(x, i);
        update(x + 1, i);
    }
    printVal(root);
    return 0;
}
```

---

### 题解 9：题解：AT_abc392_f [ABC392F] Insert

- 作者：GG_bom（UID 754302）
- 发布时间：2025-02-14 11:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gk7gutxv

## 本题思路：
这道题是平衡树的板子题，我们可以直接按照当前的小标最为权值写平衡树，插入一个数的贡献明显就是给比当前节点插入位置下标大的下标加一，这样这道题就做完了。
## 本题代码：
```cpp
#include<bits/stdc++.h>
#define int long long
#define ls tr[p].ch[0]
#define rs tr[p].ch[1]
using namespace std;
struct f{int add,num,rnd,ch[2],sum;}tr[500005];
void chuan(int p){
	tr[ls].sum+=tr[p].add;
	tr[rs].sum+=tr[p].add;
	tr[ls].add+=tr[p].add;
	tr[rs].add+=tr[p].add;
	tr[p].add=0;
}
void split(int p,int &x,int &y,int k){
	if(!p){x=y=0;return;}
	if(tr[p].add) chuan(p);
	if(tr[p].sum<=k) x=p,split(rs,rs,y,k);
	else y=p,split(ls,x,ls,k);
}
void merge(int &p,int x,int y){
	if(!x||!y){p=x+y;return;}
	if(tr[x].add) chuan(x);if(tr[y].add) chuan(y);
	if(tr[x].rnd<=tr[y].rnd) p=x,merge(rs,rs,y);
	else p=y,merge(ls,x,ls);
}int cnt;
int add(int p,int k){
	tr[++cnt].rnd=rand();
	tr[cnt].num=k,tr[cnt].sum=p;return cnt;
}
int root;
void dfs(int p){
	if(!p) return;
	dfs(ls);cout<<tr[p].num<<" ";
	dfs(rs);
}
signed main(){
	int n;cin>>n;
	for(int i=1;i<=n;i++){
		int x,y;int k;cin>>k;
		split(root,x,y,k-1);
		merge(x,x,add(k,i));tr[y].add++,tr[y].sum++;
		merge(root,x,y);
	}
	dfs(root);
	return 0;
}
```

---

### 题解 10：题解：AT_abc392_f [ABC392F] Insert

- 作者：jhgfds_（UID 1024004）
- 发布时间：2025-02-14 08:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cau0jptu

这个在某个位置插入一个数不是平衡树板子吗？

来说一下我的做法：使用 Splay，假设现在要在位置 $p$ 插入一个元素，那么把第 $p-1$ 个元素转到根，然后在右子树的最左侧插入到左儿子。

code：


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
void read(int &x){
    x=0;
    char c=getchar_unlocked();
    while(!isdigit(c))c=getchar_unlocked();
    while(isdigit(c))x=(x<<1)+(x<<3)+(c^48),c=getchar_unlocked();
}
int n,p;
int rt,ch[500005][2],fa[500005],vl[500005],sz[500005],tot;
void pu(int x){
    sz[x]=sz[ch[x][0]]+sz[ch[x][1]]+1;
}
bool get(int x){
    return x==ch[fa[x]][1];
}
void rot(int x){
    int y=fa[x],z=fa[y],c=get(x);
    if(z)ch[z][get(y)]=x;
    fa[x]=z;
    ch[y][c]=ch[x][!c];
    if(ch[x][!c])fa[ch[x][!c]]=y;
    ch[x][!c]=y;
    fa[y]=x;
    pu(y);
    pu(x);
}
void splay(int x){
    for(int f=fa[x];f=fa[x];rot(x)){
        if(fa[f])rot(get(x)==get(f)?f:x);
    }
    rt=x;
}
void kth(int k){
    int cur=rt;
    while(1){
        // cout<<k<<" "<<cur<<endl;
        if(k<=sz[ch[cur][0]]){
            cur=ch[cur][0];
            continue;
        }
        k-=sz[ch[cur][0]]+1;
        if(k<=0){
            splay(cur);
            return ;
        }
        cur=ch[cur][1];
    }
}
void insert(int x
    if(!rt){
        rt=++tot;
        vl[rt]=x;
        sz[rt]=1;
        return;
    }
    int f=rt;
    int cur=ch[rt][1];
    if(!ch[rt][1]){
        cur=++tot;
        fa[cur]=f
        ch[f][1]=cur;
        vl[cur]=x;
        sz[cur]=1;
        pu(f);
        splay(cur);
        return;
    }
    while(cur){f=cur,cur=ch[cur][0];}
    cur=++tot;
    fa[cur]=f;
    ch[f][0]=cur;
    vl[cur]=x;
    sz[cur]=1;
    pu(f);
    splay(cur);
}
void prt(int p){
    if(ch[p][0])prt(ch[p][0]);
    if(vl[p])
    cout<<vl[p]<<" ";
    if(ch[p][1])prt(ch[p][1]);
}
void slv(){
    read(n);
    insert(0);
    for(int i=1;i<=n;i++){
        read(p);
        kth(p);
        insert(i);
    }
    prt(rt);
}
signed main(){
    // int T;cin>>T;while(T--)
    slv();
    return 0;
}
```

---

### 题解 11：题解：AT_abc392_f [ABC392F] Insert

- 作者：NyaingCBC（UID 581015）
- 发布时间：2025-02-08 21:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tzt8qz7k

## 思路分析

正难则反，考虑每个数应当被插入到哪个位置。很显然，他会被插入到第 $p_i$ 个空位。

我们只需要快速的找出第 $p_i$ 个空位在哪里就行了，显然可以使用树状数组快速维护前缀和，倍增单 $\log$ 查询。

代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
int n, p[500005], cn[500005], ans[500005];
inline int lb(int y) { return y & ~y + 1; }
inline void add(int p,int v) {
	for (int i = p; i <= n; i += lb(i))
		cn[i] += v;
}
inline int get(int v) {
	int ret = 0;
	for (int i = 19; i >= 0; i--)
		if ((ret | (1ll << i)) <= n && cn[ret | (1ll << i)] < v)
			ret |= (1ll << i), v -= cn[ret | (1ll << i)];
	return ret + 1;
}
signed main() {
	ios::sync_with_stdio(0);
	cin >> n;
	for (int i = 1; i <= n; ++i)
		cin >> p[i], add(i, 1);
	for (int i = n; i >= 1; i--) {
		int ps = get(p[i]);
		ans[ps] = i;
		add(ps, -1);
	}
	for (int i = 1; i <= n; ++i)
		cout << ans[i] << " ";
}
```

---

### 题解 12：题解：AT_abc392_f [ABC392F] Insert

- 作者：NaPF6（UID 906854）
- 发布时间：2025-02-10 16:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/udtmli2t

平衡树板子题。看到插入操作就想到了平衡树。

这里用的 `FHQ-Treap`。注意是区间分裂，权值为数字 $i$。最后中序遍历输出即可。
## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+5;
int n,a[N],idx,root,pri[N],ch[N][2],fa[N],siz[N],key[N];
struct FHQ_Treap{
    void upd(int x){
        siz[x]=siz[ch[x][0]]+siz[ch[x][1]]+1;
    }
    int newnode(int x){
        siz[++idx]=1;
        ch[idx][0]=ch[idx][1]=0;
        key[idx]=x;
        pri[idx]=rand();
        return idx;
    }
    void split(int u,int x,int &l,int &r){
        if(u==0){l=r=0;return;}
        if(siz[ch[u][0]]+1<=x){
            l=u;
            split(ch[u][1],x-siz[ch[u][0]]-1,ch[u][1],r);
        }else {
            r=u;
            split(ch[u][0],x,l,ch[u][0]);
        }
        upd(u);
    }
    int merge(int l,int r){
        if(l==0||r==0)return l+r;
        if(pri[l]>pri[r]){
            ch[l][1]=merge(ch[l][1],r);
            upd(l);return l;
        }else{
            ch[r][0]=merge(l,ch[r][0]);
            upd(r);return r;
        }
    }
    void dfs(int x){
        if(!x)return;
        dfs(ch[x][0]);
        cout<<key[x]<<" ";
        dfs(ch[x][1]);
    }
};
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    cin>>n;
    FHQ_Treap f;
    for(int i=1;i<=n;i++){
        int x,l,r;cin>>x;
        f.split(root,x-1,l,r);
        root=f.merge(f.merge(l,f.newnode(i)),r);
    }
    f.dfs(root);
    return 0;
}
```

---

### 题解 13：AT_abc392_f Insert 题解

- 作者：CR3mPAG（UID 1034238）
- 发布时间：2025-02-09 20:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/k6mzxrsr

[vjudge 中文翻译](https://vjudge.net/problem/AtCoder-abc392_f#author=GPT_zh)
### 思路
首先阅读题目，发现就是维护一个数列（进行插入操作），其次观察数据范围 $1 \le N \le 5\times 10^5$，明显是一个 $O(N \log N)$ 的时间复杂度。

结合题目要求与数据范围不难想到使用平衡树来进行维护（本人采用 FHQ treap，Splay 当然也可以）。本题甚至可以说是平衡树模板的简化版本，没有删除与修改操作，只是需要注意在插入时应按排名（位置 $pos-1$）分裂即可。
### 代码
```cpp
#include<bits/stdc++.h>
#define ls(x) tree[x].lson
#define rs(x) tree[x].rson
using namespace std;
const int N=1e6+5;
int n,cnt,root;
struct node
{
	int lson,rson,key,pri,size;
}tree[N];
struct FHQ_treap//FHQ_treap 模板
{
	void newnode(int x)
	{
		tree[++cnt]={0,0,x,rand(),1};
	}
	void update(int x)
	{
		tree[x].size=tree[ls(x)].size+tree[rs(x)].size+1;
	}
	void split(int u,int x,int &L,int &R)
	{
		if(!u)
		{
			L=R=0;
			return;
		}
		if(tree[ls(u)].size+1<=x)
		{
			L=u;
			split(rs(u),x-tree[ls(u)].size-1,rs(u),R);
		}
		else
		{
			R=u;
			split(ls(u),x,L,ls(u));
		}
		update(u);
	}
	int merge(int L,int R)
	{
		if(!L||!R)
			return L+R;
		if(tree[L].pri<tree[R].pri)
		{
			tree[L].rson=merge(tree[L].rson,R);
			update(L);
			return L;
		}
		else
		{
			tree[R].lson=merge(L,tree[R].lson);
			update(R);
			return R;
		}
	}
}s;
void print(int x)
{
	if(ls(x))
		print(ls(x));
	cout<<tree[x].key<<" ";
	if(rs(x))
		print(rs(x));
}//中序遍历输出
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	srand(time(0));//别忘了随机数的初始化
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		int pos,l,r;
		cin>>pos;
		s.split(root,pos-1,l,r);//分裂
		s.newnode(i);//建立新节点
		root=s.merge(s.merge(l,cnt),r);//合并
	}
	print(root);
	return 0;
}
```

---

### 题解 14：[ABC392F] Insert 题解

- 作者：SegT（UID 1064935）
- 发布时间：2025-02-14 17:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jxwc33s5

唐题。

## 解题思路

懒得打普通平衡树，但是发现是文艺平衡树板题。

考虑对原序列的区间 $[l,r]$ 按顺序执行翻转区间 $[l,r]$ 以及翻转区间 $[l+1,r]$ 的操作可以将位于 $r$ 位置的值与区间 $[l,r-1]$ 的值交换位置。

故对于原序列为 $a_i=i$ 的序列按照 $i$ 升序执行下述操作：交换 $[P_i,i]$ 以及 $[P_i+1,i]$，不难发现，每次操作后该序列的长为 $i$ 的前缀即为题目要求的序列。

执行所有操作后输出即可。不难发现这玩意可以直接贺文艺平衡树板子的代码，于是就过了。

---

### 题解 15：AT_abc392_f [ABC392F] Insert

- 作者：Jerrywang09（UID 535063）
- 发布时间：2025-02-14 17:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5sgc7q1x

其实是无旋 Treap 模板题。

考虑类似于文艺平衡树的按子树大小分裂。假如现在要加入 $i$。$i$ 的前面有 $p-1$ 个数，就把平衡树的前 $p-1$ 个数分裂下来，在两棵树的中间插入 $i$，再合并上。

```cpp
// [ABC392F] Insert
#include <cstdio>
#include <iostream>
#include <random>
#include <ctime>
#define ll long long
#define rep(i, s, t) for(int i=s; i<=t; ++i)
#define debug(x) cerr<<#x<<":"<<x<<endl;
const int N=500010;
using namespace std;
mt19937 rnd(time(0));
char buf[1<<21], *p1=buf, *p2=buf;
#define gc() (p1==p2 && (p2=(p1=buf)+fread(buf,1,1<<21,stdin),p1==p2)?EOF:*p1++)
inline int read()
{
    int x=0, f=1; char c=gc();
    while(c<'0' || c>'9') c=='-' && (f=-1), c=gc();
    while('0'<=c && c<='9') x=(x<<3)+(x<<1)+c-'0', c=gc();
    return x*f;
}

int n;
struct node
{
    int x, y, sz, l, r;
} t[N]; int rt, tot;
#define lc t[p].l
#define rc t[p].r
int New(int val)
{
    t[++tot]={val, rnd(), 1}; return tot;
}
void up(int p) {t[p].sz=t[lc].sz+t[rc].sz+1;}
void split(int p, int val, int &x, int &y)
{
    if(!p) return x=y=0, void();
    if(t[lc].sz+1<=val)
        split(rc, val-t[lc].sz-1, t[x=p].r, y);
    else
        split(lc, val, x, t[y=p].l);
    up(p);
}
int merge(int x, int y)
{
    if(!x || !y) return x|y;
    if(t[x].y<t[y].y)
    {
        t[x].r=merge(t[x].r, y);
        return up(x), x;
    }
    t[y].l=merge(x, t[y].l);
    return up(y), y;
}

void dfs(int p)
{
    if(lc) dfs(lc);
    printf("%d ", t[p].x);
    if(rc) dfs(rc);
}

int main()
{
#ifdef Jerrywang
    freopen("in.txt", "r", stdin);
#endif
    n=read();
    rep(i, 1, n)
    {
        int val=read(), x, y;
        split(rt, val-1, x, y);
        x=merge(x, New(i));
        rt=merge(x, y);
    }
    dfs(rt);

    return 0;
}
```

---

### 题解 16：AT_abc392_f Insert

- 作者：ElderFour（UID 644055）
- 发布时间：2025-02-09 09:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eadyndrs

## 题意
给出 $N$ 个操作，第 $i$ 个操作要求把数 $i$ 插到数组 $A$ 第 $P_i-1$ 个数的后面。求 $N$ 次操作后的数组 $A$。
## 思路
直接做显然不好做，正难则反，那么我们考虑该题目的逆问题。

可以得出该问题的逆问题为：有一个数组 $A'$，其数组内的元素 $A'_i=i$。我们令 $i$ 从 $N$ 开始，从后往前循环，每次把 $A'$ 数组中从前往后数第 $P_i$ 个数删掉。求一个数组 $B$，其中 $B_i$ 为第 $i$ 次删除删掉的数。

这个逆问题相对原来的问题显然更有头绪一点。我们用一个数组 $T$ 来表示数 $i$ 是否在数组 $A'$ 内。

- $T_i=1$ 表示数 $i$ 在数组 $A'$ 内。
- $T_i=0$ 表示数 $i$ 不在数组 $A'$ 内。

容易想到，我们如果要删掉从前往后第 $P_i$ 个数，令这个数为 $x$，那么 $\sum_{i=1}^{x} T_i = P_i$。因为数组 $A'$ 是单调递增的，所以比 $x$ 小的数一定在 $x$ 前面，而相应的在 $T$ 数组中也是这样的。那么这可以用二分来实现。

然而我们在找到了 $x$ 之后需要更改数组 $T$ 的，所以这是在线修改和查询，线段树上二分即可。

我们在得到数组 $B$ 之后思考如何得出原问题的答案。

因为这道题的逆问题相当于把原来的数组 $A$ 按照原来的顺序一个一个抽出来，所以说 $B_i$ 即为第 $i$ 个数最终的位置。这一步是关键，所以请读者认真思考。

那么容易得出 $A_{B_i}=i$。输出即可。

具体见代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,a[500010];
long long b[500010],tree[2000010],answer[500010];
void build_tree(long long no,long long l,long long r)//把数组 T 建成线段树。
{
	if(l==r)
	{
		tree[no]=1;
		return;
	}
	long long mid=l+r>>1;
	build_tree(no<<1,l,mid);
	build_tree(no<<1|1,mid+1,r);
	tree[no]=tree[no<<1]+tree[no<<1|1];
	return;
}
void update(long long l,long long r,long long nl,long long no)//因为修改只修改叶子节点所以不需要懒标记。
{
	if(l==nl&&r==nl)
	{
		tree[no]--;
		return;
	}
	long long mid=l+r>>1;
	if(mid>=nl)update(l,mid,nl,no<<1);
	if(mid+1<=nl)update(mid+1,r,nl,no<<1|1);
	tree[no]=tree[no<<1]+tree[no<<1|1];
	return;
}
long long ask(long long x,long long l,long long r,long long no,long long sum)//线段树上二分。
{
	if(l==r)
	{
		return l;
	}
	long long mid=l+r>>1;
	if(sum+tree[no<<1]<x)
	{
		sum+=tree[no<<1];
		return ask(x,mid+1,r,no<<1|1,sum);
	}
	else
	{
		return ask(x,l,mid,no<<1,sum);
	}
	return 0;
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n;
	build_tree(1,1,n);
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=n;i>=1;i--)//求解逆问题。
	{
		b[i]=ask(a[i],1,n,1,0);
		update(1,n,b[i],1);
	}
	for(int i=1;i<=n;i++)
	{
		answer[b[i]]=i;
	}
	for(int i=1;i<=n;i++)cout<<answer[i]<<" ";
	return 0;
}
```

---

### 题解 17：abc392_f

- 作者：_recollector_（UID 795344）
- 发布时间：2025-02-10 13:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ryb0s621

使用排名分裂的 FHQ-Treap 可以实现插入操作。

我们考虑把维护数列的 FHQ-Treap 叫做 $T$，如果我们要在 $x$ 位置插入一个 $d$，我们就要把他分成前面长度为 $x-1$ 的一部分和后面的一部分，然后再把左边和中间的 $d$ 合并在一起，再把右边合并再一起。

输出就是 $T$ 的中序遍历。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+5;
mt19937 rng(time(0));
int root,tot;
struct node{int val,pri,ls,rs,sz;}tr[N];
int New(int x)
{
    ++tot;
    tr[tot].val=x;
    tr[tot].pri=rng();
    tr[tot].sz=1;
    return tot;
}
void pushup(int p){tr[p].sz=tr[tr[p].ls].sz+tr[tr[p].rs].sz+1;}
void split(int p,int k,int &L,int &R)
{
    if(!p)
    {
        L=R=0;
        return ;
    }
    if(tr[tr[p].ls].sz+1<=k)
    {
        L=p;
        split(tr[p].rs,k-tr[tr[p].ls].sz-1,tr[p].rs,R);
    }
    else
    {
        R=p;
        split(tr[p].ls,k,L,tr[p].ls);
    }
    pushup(p);
}
int merge(int L,int R)
{
    if(!L||!R) return L|R;
    if(tr[L].pri<=tr[R].pri)
    {
        tr[L].rs=merge(tr[L].rs,R);
        pushup(L);
        return L;
    }
    tr[R].ls=merge(L,tr[R].ls);
    pushup(R);
    return R;
}
void insert(int x,int d)
{
    int L,R;
    split(root,x-1,L,R);
    root=merge(merge(L,New(d)),R);
}
void print(int p)
{
    if(!p)
        return ;
    print(tr[p].ls);
    cout<<tr[p].val<<' ';
    print(tr[p].rs);
}
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n;
    cin>>n;
    for(int i=1;i<=n;++i)
    {
        int x;
        cin>>x;
        insert(x,i);
    }
    print(root);
}
```

---

### 题解 18：题解：AT_abc392_f [ABC392F] Insert

- 作者：ksmgxeh（UID 690320）
- 发布时间：2025-02-15 00:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t4u3ve3r

赛时看到这道题题面马上想到了另一道很相近的题目：[P10497](https://www.luogu.com.cn/problem/P10497)。

因为我们从后往前看，最后一个数的位置一定是确定的，即一定处于 $P_n$ 位置。所以不难想到从后往前进行操作，这样每个数的位置都能被唯一确定。

具体实现也很简单，用树状数组维护每个数前面有多少个位置已经被占用，查询时用二分即能确定当前数的位置。

时间复杂度 $O(n\log n)$，可以通过。


```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 5e5+5;
int n,p[N],c[N],a[N];

void add(int x,int k){
	for(int i=x;i<=n;i+=i&-i) c[i]+=k;
}
int get(int x){
	int res=0;
	for(int i=x;i;i-=i&-i) res+=c[i];
	return res;
}
int main()
{
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++) cin>>p[i];
    for(int i=1;i<=n;i++) add(i,1);
    for(int i=n;i>=1;i--){
    	int l=1,r=n;
    	while(l<r){
    		int mid=l+r>>1;
    		if(get(mid)>=p[i]) r=mid;
    		else l=mid+1;
		} a[l]=i,add(l,-1);
	}
	for(int i=1;i<=n;i++) cout<<a[i]<<' ';
	return 0;
}
```

---

### 题解 19：题解：AT_abc392_f [ABC392F] Insert

- 作者：jinfanhao（UID 1059603）
- 发布时间：2025-02-14 16:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u518vmwk

树状数组很好的题。\
用二分找到第 $P_i$ 个位置，找到前面 $mid$ 个空位，与 $P_i$ 作比较。\
用一个数组存下答案，并用树状数组对二分找到的位置打个标记。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+1;
int n,op[N],sum[N],f[N];
bool ok[N];
int lowbit(int value){
	return value&(-value);
}
void add(int key,int value){
	for(int i=key; i<=n; i+=lowbit(i))sum[i]+=value;
}
int query(int pos){
	int ans=0;
	for(int i=pos; i; i-=lowbit(i))ans+=sum[i];
	return ans;
}
int find(int value){
	int l=1,r=n;
	while(l<r){
		int mid=l+r>>1;
		if(mid-query(mid)>=value)r=mid;
		else l=mid+1;
	}
	return r;
}
int main(){
    scanf("%d",&n);
    for(int i=1; i<=n; ++i)scanf("%d",&op[i]);
    for(int i=n; i>=1; --i){
        int pos=find(op[i]);
        f[pos]=i;
        add(pos,1);
    }
    for(int i=1; i<=n; ++i)printf("%d ",f[i]);
    return 0;
}
```

---

