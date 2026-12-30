# AT_abc473_f [ABC473F] A/AB Insertion

- 难度：提高+/省选−（difficulty=4）
- 标签：线段树, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc473_f

## 题目描述

给定一个由 `A` 和 `B` 组成、长度为 $N$ 的字符串 $S$。  
你需要处理总计 $Q$ 个如下两种类型的操作：

> 1  $i$   $c$
>
> 类型 $1$：将字符串 $S$ 的第 $i$ 个字符改为 $c$。

> 2  $l$   $r$
>
> 类型 $2$：  
> 令字符串 $T$ 为当前字符串 $S$ 的第 $l$ 个到第 $r$ 个字符组成的子串。  
> 如果能够通过如下操作从空串得到字符串 $T$，则输出 `Yes`，否则输出 `No`。
>
> - 从空字符串出发，可以任意次数、按任意顺序执行以下两种操作（包括零次）：
>     - 在字符串的任意位置（可以是开头或结尾）插入 `A`。
>     - 在字符串的任意位置（可以是开头或结尾）插入 `AB`。

## 输入格式

输入按如下格式从标准输入读入：

> $N$  $S$  $Q$  ${\rm Query}_1$  ${\rm Query}_2$  $\vdots$  ${\rm Query}_Q$

其中，${\rm Query}_i$ 表示第 $i$ 个操作，操作的输入格式如题目描述所述。

## 输出格式

每当遇到一次类型 $2$ 的操作时，输出一行答案。

## 样例

### 样例输入 #1

```text
10
AABBAABABB
6
2 1 10
1 5 B
2 1 10
2 6 8
1 3 A
2 1 10
```

### 样例输出 #1

```text
Yes
No
Yes
Yes
```

## 提示

### 样例说明 1

本样例共包含六次操作。

- 初始时，$S=$ `AABBAABABB`。
- 第 $1$ 次操作，$T=$ `AABBAABABB`，可通过以下步骤获得，应输出 `Yes`：
    - 从空串开始。
    - 在空串开头插入 `AB`，得到 `AB`。
    - 在 `AB` 的第 $1$ 个字符后插入 `AB`，得到 `AABB`。
    - 在 `AABB` 末尾插入 `AB`，得到 `AABBAB`。
    - 在 `AABBAB` 的第 $5$ 个字符后插入 `AB`，得到 `AABBAABB`。
    - 在 `AABBAABB` 的第 $7$ 个字符后插入 `AB`，得到 `AABBAABABB`。
- 第 $2$ 次操作，将 $S$ 的第 $5$ 个字符改为 `B`，此时 $S=$ `AABBBABABB`。
- 第 $3$ 次操作，$T=$ `AABBBABABB`，无法通过题述操作获得，应输出 `No`。
- 第 $4$ 次操作，$T=$ `ABA`，可以通过题述操作获得，应输出 `Yes`。
- 第 $5$ 次操作，将 $S$ 的第 $3$ 个字符改为 `A`，此时 $S=$ `AAABBABABB`。
- 第 $6$ 次操作，$T=$ `AAABBABABB`，可以通过题述操作获得，应输出 `Yes`。

### 数据范围

- $1 \le N \le 5 \times 10^5$
- $S$ 是长度为 $N$ 的仅包含 `A` 和 `B` 的字符串。
- $1 \le Q \le 2 \times 10^5$
- 类型 $1$ 操作满足：
    - $1 \le i \le N$
    - $c$ 为 `A` 或 `B`
- 类型 $2$ 操作满足：
    - $1 \le l \le r \le N$

由 ChatGPT 5 翻译

## 题解（共 24 篇，已抓取 24 篇）

### 题解 1：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：AC_borten_qwq（UID 1750607）
- 发布时间：2026-08-31 13:29
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/ip23xbx6

## 思路

每次在任意一个位置插入 `AB` 或 `A`，我们可以从 `B` 入手。我们发现，每插入一个 `B`，一定要在它前面插入一个 `A`，所以如果有任何一个前缀 `B` 比 `A` 多了就一定构造不出来，否则我们就先插入 `AB`，按照 `B` 的位置插好，最后把多余的 `A` 逐个插入即可。

所以说我们可以把 `A` 给标记成 $1$，把 `B` 标记成 $-1$，然后看是否有任何一段前缀和为负即可。

那么对于 $l$ 到 $r$ 这一段区间，我们可以先查出前缀和数组中 $l$ 到 $r$ 这一段的最小值，然后和 $1$ 到 $l-1$ 的前缀和作比较，如果小了就不可以合成，否则可以。

那么如何快速计算呢？显然可以用分块来维护。就是每 $\sqrt n$ 个位置就记录一下前缀和数组中这些位置的最小值。当然如果 $n$ 不是完全平方数的话最后那些多余的部分也算一个块，这样块数和每个块的大小都是 $\sqrt n$ 级别的。

我们发现如果把第 $l$ 个位置的 `A` 修改成 `B`，就相当于把前缀和数组中从 $l$ 开始往后所有的位置都减去 $2$，如果是从 `B` 修改成 `A` 就是加上 $2$。

在修改时，我们可以 $l$ 对应的块里最小值重新算一下，由于每个块大小是 $\sqrt n$，所以这里的复杂度也是 $O(\sqrt n)$。对于后面的块，由于整个块都被修改了，那就直接把最小值也加上或减去对于的量，然后在这里打个标记表示前缀和数组整个块里所有位置都加上或减去多少，就不一个一个暴力去改了。由于总共有大约 $\sqrt n$ 个块，所以这部分的复杂度也是 $O(\sqrt n)$ 的。

查询的时候，我们可以直接把 $l$ 和 $r$ 所在的块前缀和数组枚举出来，记得加上打的标记，如果有一个位置小于了前缀和数组 $l-1$ 那个位置，那就不合法。同时如果中间的块里有一个块最小值小于了前缀和数组 $l-1$ 那个位置，也不合法。记得特判 $l$ 和 $r$ 在一个块里的情况，那就把这个区间全枚举一遍就行了。

然后就做完了。

## 代码

```cpp
//code by AC_borten_qwq(1750607)
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,a[500005],kc,b[1005],c,kx,lef[1005],rig[1005],xw[500005],q;
int qzh[500005],lazy[1005],op,l,r;
char ss;
string s;
signed main(){
    cin>>n>>s;
    kc=sqrtl(n),kx=(n-1)/kc+1;
    for(int i=1;i<=n;i++){
    	if(s[i-1]=='A')a[i]=1;
    	else a[i]=-1;
    	qzh[i]=qzh[i-1]+a[i];
    }
    for(int i=1;i<=kx;i++){
        lef[i]=(i-1)*kc+1;
        rig[i]=min(n,i*kc);
        b[i]=1e15;
        for(int j=lef[i];j<=rig[i];j++)
        b[i]=min(b[i],qzh[j]),xw[j]=i;
    }
    cin>>q;
    while(q--){
		cin>>op;
		if(op==1){
			cin>>l>>ss;
			if(s[l-1]=='A'&&ss=='B'){
				int jl=xw[l];
				b[jl]=1e15;
				for(int i=lef[jl];i<=rig[jl];i++){
					if(i>=l)qzh[i]-=2;
					b[jl]=min(b[jl],qzh[i]+lazy[jl]);
				}					
				for(int i=jl+1;i<=kx;i++){
					b[i]-=2,lazy[i]-=2;
				}
				s[l-1]='B';
			}
			else if(s[l-1]=='B'&&ss=='A'){
				int jl=xw[l];
				b[jl]=1e15;
				for(int i=lef[jl];i<=rig[jl];i++){
					if(i>=l)qzh[i]+=2;
					b[jl]=min(b[jl],qzh[i]+lazy[jl]);
				}
				for(int i=jl+1;i<=kx;i++){
					b[i]+=2,lazy[i]+=2;
				}
				s[l-1]='A';
			}
		}
		else{
			cin>>l>>r;
			int fl=0,jl=xw[l],jl2=xw[r],jl3=xw[l-1];
			if(jl==jl2){
				for(int i=l;i<=r;i++){
					if(qzh[i]+lazy[jl]<qzh[l-1]+lazy[jl3])fl=1;
				}
			}
			else{
				for(int i=l;i<=rig[jl];i++){
					if(qzh[i]+lazy[jl]<qzh[l-1]+lazy[jl3])fl=1;
				}
				for(int i=jl+1;i<jl2;i++){
					if(b[i]<qzh[l-1]+lazy[jl3])fl=1;
				}
				for(int i=lef[jl2];i<=r;i++){
					if(qzh[i]+lazy[jl2]<qzh[l-1]+lazy[jl3])fl=1;
				}
			}
			if(fl==1)cout<<"No\n";
			else cout<<"Yes\n";
		}
	}
}
```

[AC 记录](https://atcoder.jp/contests/abc473/submissions/78823230)

---

### 题解 2：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：do_homework（UID 1039058）
- 发布时间：2026-08-31 09:36
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/iqfh1n7b

考虑对于一个字符串长度为 $n$ 的 $S$，其满足什么条件是合法的。  
我们去除单独插入 `A` 的操作，显然这可以转化为括号序列，使用经典trick：令 `A` 为 $1$，`B` 为 $-1$，对新序列跑前缀和（这里规定下标从 $1$ 开始），则其合法条件为对于所有 $1\leq i\leq n$ 均有 $sum_i\geq 0$ 且 $sum_n=0$，现在加入操作一无非是去掉 $sum_n=0$ 的限制。  
知道了合法条件，下面看所需操作，单点修改区间查询，考虑线段树维护前缀数组，修改一个点相当于对以这个位置开头的后缀进行区间加操作（也可能加负数）。  
查询时，$[l,r]$ 对应的字符串的前缀值就是 $sum_{l\leq i\leq r}-sum_{l-1}$，所以判断只需要对于所有 $l\leq i\leq r$ 满足 $sum_i\geq sum_{l-1}$ 即可，则可以写为 $\min_{l\leq i\leq r}sum_i \geq sum_{l-1}$，再维护一个区间最小值即可。  
注意，查询时还需要单点查询，但这里可能会访问到 $0$ 位置，需要特判。  
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n;
const int N=5e5+5;
string s;
int a[N],sum[N];
struct node{
	int minn,lazy;
}tree[4*N];
#define mid ((l+r)>>1)
#define ls x<<1
#define rs x<<1|1
void pushup(int x){
	tree[x].minn=min(tree[ls].minn,tree[rs].minn);
	return;
}
void build(int l,int r,int x){
	if(l==r){
		tree[x].minn=sum[l];
		return;
	}
	build(l,mid,ls);
	build(mid+1,r,rs);
	pushup(x);
	return;
}
void maketag(int x,int k){
	tree[x].minn+=k;
	tree[x].lazy+=k;
}
void pushdown(int x){
	if(tree[x].lazy){
		maketag(ls,tree[x].lazy);
		maketag(rs,tree[x].lazy);
		tree[x].lazy=0;
	}
}
void update(int l,int r,int x,int L,int R,int k){
	if(L<=l&&r<=R){
		maketag(x,k);
		return;
	}
	pushdown(x);
	if(L<=mid)update(l,mid,ls,L,R,k);
	if(R>=mid+1)update(mid+1,r,rs,L,R,k);
	pushup(x);
	return;
}
int query(int l,int r,int x,int L,int R){
	if(L<=l&&r<=R){
		return tree[x].minn;
	}
	pushdown(x);
	int res=1145141919810;
	if(L<=mid)res=min(res,query(l,mid,ls,L,R));
	if(R>=mid+1)res=min(res,query(mid+1,r,rs,L,R));
	return res;
}
int q;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>s;
	for(int i=1;i<=n;i++){
		a[i]=(s[i-1]=='A'?1:-1);
		sum[i]=sum[i-1]+a[i];
	}
	build(1,n,1);
	cin>>q;
	while(q--){
		int opt,x,l,r;
		char c;
		cin>>opt;
		if(opt==1){
			cin>>x>>c;
			int t=(c=='A'?1:-1);
			update(1,n,1,x,n,t-a[x]);
			a[x]=t;
		}else{
			cin>>l>>r;
			int t;
			if(l==1)t=0;
			else t=query(1,n,1,l-1,l-1);
			if(query(1,n,1,l,r)>=t)cout<<"Yes\n";
			else cout<<"No\n";
		}
	}
	return 0;
}
```

---

### 题解 3：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：Sean_Sein（UID 1528634）
- 发布时间：2026-08-31 21:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/xd907bmc

我也能切 F 吗？

## 题意

给你一个长度为 $n$，仅含字符 $\texttt{A,B}$ 的字符串，接下来会有 $q$ 次询问：

- `1 i c`：将字符串的第 $i$ 个字符改为 $c$。
- `2 l r`：询问原串中由第 $l$ 到第 $r$ 个字符组成的子串，是否满足以下要求：
  > 在一个空串里进行若干次如下操作之一，可构造出被询问串：
  > - 在串中任意位置插入一个字符 `A`；
  > - 在串中任意位置插入一个字符串 `AB`。

需要满足单次查询为 $O(\log n)$ 的时间复杂度。

## 思路

首先对于操作 $2$，考察符合要求的串满足什么样的性质。

可以发现，被询问的串满足要求的充要条件是：对于该串的任意一个前缀串，满足其 `A` 的数量不小于 `B` 的数量。

:::success[证明]

#### 必要性

使用归纳法证明：

- 首先，一个空串满足条件，这点是显然的。
- 接着，对于一个合法的串，在位置 $i$ 后对其进行一次插入后，会发生两种情况，进行分类讨论：
   - 插入 `A`：只有位置 $i$ 之后结尾的前缀的情况会发生改变，对于这段位置，新的 `A` 数量会比原来的 `A` 数量大 $1$，而原本这段位置的 `A` 数量就大于或等于 `B` 的数量，因此仍然满足要求。
  - 插入 `AB`：同理，对于受影响的前缀，新的 `A` 与 `B` 之差是与原来的差一样，因此仍然满足要求。

综上必要性成立。

#### 充分性

使用逆向构造：

对于满足条件的一个字符串，我们按照如下方式进行删除：

- 从后向前进行扫描。
- 如果当前字符是 `A`，直接将其删除。此时更靠前的前缀不受影响。
- 如果是 `B`，向前寻找最近的 `A`，将这两个字符一起删除。此时更靠前的前缀有如下情况：
   - 完全不包含这对 `AB`，则此前缀不受影响。
  - 完全包含这对 `AB`，则此前缀的 `A` 数量与 `B` 数量之差不变，因此仍然合法。
  - 显然，只包含 `A` 而不包含 `B` 的情况不会发生。

前缀条件保证了每个 `B` 都可以匹配一个 `A`，因此删除操作总是可行的。显然地，最后字符串会被删空。

将删除过程反向执行，即为空串构造为目标串的构造方式。

综上充分性成立。
:::

接着有一个比较明显的转换：将字符串转换为序列，`A` 看作 $1$，`B` 看作 $-1$，则询问的子串（序列）满足要求，当且仅当该序列的前缀和最小值非负。

由于此问题还存在单点修改，根据数据范围可以考虑使用线段树维护。每个树节点存储两个值：其代表区间的元素之和，以及该区间内最小的前缀和。

第一个值只是朴素的线段树维护，而第二个值从子节点的合并方式即为 $V_u = \min(V_l, S_l + V_r)$。这里 $V$ 指第二个值，$S$ 指第一个值，下标 $u,l,r$ 分别代表当前节点，左子节点、右子节点。

接着对于每次询问就是简单的了，在此不过多赘述。

## 代码

```cpp
#include<bits/stdc++.h>
#define ls(x) ((x) << 1)
#define rs(x) ((x) << 1 | 1)
#define pii pair<int, int>
using namespace std;

const int N = 5e5 + 20;
pii T[N << 2];
string S;
//first: sum, second: pref(min)
void pushup(int u){
	auto a = T[ls(u)], b = T[rs(u)];
	pii res({a.first + b.first, min(a.second, a.first + b.second)});
	T[u] = res;
}

void build(int u, int l, int r){
	if(l == r){
		T[u].first = (S[l] == 'A' ? 1 : -1), T[u].second = min(0, T[u].first);
		return;
	}
	int mid = (l + r) / 2;
	build(ls(u), l, mid);
	build(rs(u), mid + 1, r);
	pushup(u);
}
void upd(int u, int l, int r, int pos, char c){
	if(l == r){
		T[u].first = (c == 'A' ? 1 : -1), T[u].second = min(0, T[u].first);
		return;
	}
	int mid = (l + r) / 2;
	if(pos <= mid) upd(ls(u), l, mid, pos, c);
	else upd(rs(u), mid + 1, r, pos, c);
	pushup(u);
}
pii query(int u, int l, int r, int L, int R){
	if(L <= l && r <= R) return T[u];
	int mid = (l + r) / 2;
	if(R <= mid) return query(ls(u), l, mid, L, R);
	if(L > mid) return query(rs(u), mid + 1, r, L, R);
	
	auto a = query(ls(u), l, mid, L, R), b = query(rs(u), mid + 1, r, L, R);
	return {a.first + b.first, min(a.second, a.first + b.second)};
}
int main(){
	int n, q;
	cin >> n >> S >> q;
    S = " " + S;
	build(1, 1, n);
	while(q--){
		int op;
        cin >> op;
		if(op == 1){
			int pos; char c;
			cin >> pos >> c;
            S[pos] = c;
			upd(1, 1, n, pos, c);
		}
		else{
			int l, r; cin >> l >> r;
			auto res = query(1, 1, n, l, r);
			if(res.first >= 0 && res.second >= 0) cout << "Yes\n";
			else cout << "No\n";
		}
	}
	return 0;
}
```

---

### 题解 4：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：miller2014（UID 1490150）
- 发布时间：2026-08-31 17:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dydjtm3i

::::info[声明]
本文“翻译”部分由 AI 生成。
::::
## 翻译
给定一个长度为 $N$、由 `A` 和 `B` 组成的字符串 $S$。

处理总共 $Q$ 个查询，查询类型如下：

- 类型 $1$：`1 i c`  
  将当前字符串 S 的第 i 个字符改为 c。

- 类型 $2$：`2 l r`  
  令字符串 $T$ 为从当前字符串 $S$ 中提取第 $l$ 个到第 $r$ 个字符所得到的子串。

判断是否可以通过以下操作得到字符串 $T$。如果可以，输出 `Yes`；否则输出 `No`。

> - 从空字符串开始，可以按任意顺序、任意次数（包括零次）执行以下两种操作：
>
>   - 在字符串的任意位置（包括开头或结尾）插入一个 `A`。
>
>   - 在字符串的任意位置（包括开头或结尾）插入一个 `AB`。
## 思路
我们逆序思考，若 $T$ 能通过删除任意次的 `A` 或 `AB` 使其变为空串，那么 $T$ 就符合要求。

再次转换条件：若 $T$ 能通过删除任意次的 `A` 或 `AB` 使其变为空串，说明每一个 `B` 前面都有一个与它对应的 `A`。即使距离太远也没关系，因为我们可以先删掉前面的 `B` 与 `A`。所以，我们的条件变为了：
- 若 $T$ 的每一个前缀都有 `B` 的数量大于 `A`，那么 $T$ 符合要求。

我们不难想到前缀和。让 `A` 变为 $1$，让 `B` 变为 $-1$，计算前缀和使其两两抵消。然后对应操作：
- 改变时，计算出单点增加的量，将区间 $[i,n]$ 全加上这个量（因为是前缀和）。可以单独维护当前每一个点。
- 查询时，计算区间 $[l,r]$ 的最小值。再减去 $p_{l-1}$。如果小于 $0$ 输出 `No`，否则输出 `Yes`。

时间复杂度 $O(N \log N + Q \log N)$。
## 代码
::::info[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+5;
int n,m,x,y,a[N],b[N];
char op;
struct SegmentTree//一颗线段树
{
    struct tree
    {
    	int l,r,v,lazy;
    }t[N*4];
    void pushup(int p)
    {
    	t[p].v=min(t[p*2+1].v,t[p*2].v);
    }
    void pushdown(int p)
    {
    	if(t[p].lazy)
    	{
    		t[p*2+1].lazy+=t[p].lazy; 
    		t[p*2].lazy+=t[p].lazy;
    		t[p*2+1].v+=t[p].lazy;
    		t[p*2].v+=t[p].lazy;
    		t[p].lazy=0;
    	}
    }
    void build(int p,int l,int r)
    {
    	t[p].l=l,t[p].r=r;
    	if(l==r)
        {
            t[p].v=a[l];
            return;
        }
    	build(p*2,l,(l+r)/2);
        build(p*2+1,((l+r)/2)+1,r);
        pushup(p);
    }
    void insert(int p,int l,int r,int y)
    {
    	if(t[p].l>=l&&t[p].r<=r)
    	{
    		t[p].lazy+=y,t[p].v+=y;
            return;
    	}
    	pushdown(p);
    	if(l<=(t[p].l+t[p].r)/2)insert(p*2,l,r,y);
    	if(r>(t[p].l+t[p].r)/2)insert(p*2+1,l,r,y);
    	pushup(p);
    }
    int question(int p,int l,int r)
    {
        if(l==r&&l==0)return 0;
    	if(t[p].l>=l&&t[p].r<=r)return t[p].v;
    	pushdown(p);
        int ans=1e9;
        if(l<=(t[p].l+t[p].r)/2)ans=min(ans,question(p*2,l,r));
        if(r>(t[p].l+t[p].r)/2)ans=min(ans,question(p*2+1,l,r));
        return ans;
    }
}SegTree;
string s;
signed main()
{
	cin>>n>>s>>m;
	for(int i=1;i<=n;i++)
    {
        b[i]=(s[i-1]=='A'?1:-1);//转换
        a[i]=b[i]+a[i-1];//前缀和建线段树
    }
	SegTree.build(1,1,n);
	while(m--)
	{
		cin>>op>>x;
		if(op=='1')
        {
            cin>>op;
            y=(op=='A'?1:-1);
            SegTree.insert(1,x,n,y-b[x]);//改变前缀和
            b[x]=y;//更改单点
        }
		else
        {
            cin>>y;
            if(SegTree.question(1,x,y)<SegTree.question(1,x-1,x-1))cout<<"No\n";
            else cout<<"Yes\n";
        }
	}
	return 0;
}
```
::::

---

### 题解 5：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：ACQaQ（UID 1489427）
- 发布时间：2026-08-31 17:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/34qnk0fa

这 F 题还是人吗。~~这场 ABC 唐完了。~~

将 `A` 视为做括号，将 `B` 视为右括号，则发现插入 `AB` 即将括号序列添加一个完整的括号对，加入 `A` 即为只插入一个左括号。那么这个括号序列绝对满足一个性质：它可以通过删除若干个左括号成为一个合法的括号序列，换句话说就是它等于合法括号序列再插几个左括号。这里合法括号序列的定义为：

- 任意前缀的左括号数大于等于右括号数；
- 最后左括号数等于右括号数。

然后根据刚才的性质，这种括号序列只需满足第一项即可（原因很简单）。

令 $pre_i$ 表示在大字符串中前 $i$ 个位置的左括号数减右括号数的差值，则对于一个查询 $(l,r)$，满足要求的条件为 $pre_{l-1} \le \min_{i=l}^{r} pre_i$。说人话就是用一下差分算区间左括号数减右括号数的差值，然后看是否都 $\ge 0$。

对于一次修改（令修改位置为 $x$），我们要改 $pre_{x} \sim pre_{n}$。于是我们需要一个支持以下功能的数据结构：

- 区间修改值（加一或减一）；
- 区间查询最小值；
- 单点查询值。

线段树非常适合，直接上普通线段树即可。

注意边界，我不知道为什么我不加边界判断就会 T。~~害得我吃了两发，好心人士帮我找一下茬。~~

[Submission](https://atcoder.jp/contests/abc473/submissions/78817633)

---

### 题解 6：AT_abc473_f

- 作者：jojo222（UID 1046434）
- 发布时间：2026-08-31 15:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ihphujjg

类似于括号匹配。把 `A` 看做 $1$、`B` 看做 $-1$，插入 `A` 或 `AB`，前缀和一定 $\ge0$。

如果前缀和 $\ge0$，有一种构造方式：把插看成删，如果来了 `A`，那么压入栈；如果来了 `B`，拿栈顶（一定存在）的 `A` 和这个 `B` 匹配并删掉。最后还剩下 `A`，可以删掉。

说明插入 `A` 或 `AB` 和前缀和 $\ge0$ 是等价的。

用线段树维护最小前缀和，如果 $\ge0$ 则合法。
```cpp
int n, q, op, x, y, a[55n];
char c;
pii t[26n];
pii merge(pii l, pii r)
{
	pii res;
	res.g1 = l.g1 + r.g1;
	res.g2 = min(l.g2, l.g1 + r.g2);
	return res;
}
void build(int p, int l, int r)
{
	if(l == r) { t[p] = {a[l], a[l]}; return; }
	mid;
	build(ls, l, m), build(rs, m+1, r);
	t[p] = merge(t[ls], t[rs]);
}
void upd(int p, int l, int r, int k, int v)
{
	if(l == r) { t[p] = {v, v}; return; }
	mid;
	if(k <= m) upd(ls, l, m, k, v);
	else upd(rs, m+1, r, k, v);
	t[p] = merge(t[ls], t[rs]);
}
pii query(int p, int l, int r, int tl, int tr)
{
	if(tl <= l && r <= tr) return t[p];
	mid;
	pii res;
	if(tl <= m) res = query(ls, l, m, tl, tr);
	if(tr > m) res = merge(res, query(rs, m+1, r, tl, tr));
	return res;
}
signed main()
{
	read(n);
	rep(i, 1, n) read(c), a[i] = c == 'A' ? 1 : -1;
	build(1, 1, n), read(q);
	while(q--)
	{
		read(op, x);
		if(op == 1) read(c), upd(1, 1, n, x, c == 'A' ? 1 : -1);
		else read(y), Flag(query(1, 1, n, x, y).g2 >= 0);
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：Bestart（UID 1062290）
- 发布时间：2026-08-31 13:36
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/owjfwmny

先考虑一个字符串能被构造出来的充要条件是什么。

我们可以将 $\mathtt{A}$ 看作左括号，$\mathtt{B}$ 看作右括号，于是构造出来的字符串便是合法的括号序列加上一些游离的左括号。

也就是说，按照括号前缀函数的转换（将左括号看成 $+1$，将右括号看成 $-1$），记序列的前缀和为 $S_i$，那么 $\forall i,\ S_i\geq0$。在这里，无需满足 $S_N=0$，因为可以添加一些游离的 $\texttt{A}$。

然后就是线段树板题，维护区间前缀和与区间最小前缀和即可。查询时如果区间最小前缀和大于等于 $0$ 就满足条件，否则不满足。

:::success[代码]

[AtCoder 提交记录](https://atcoder.jp/contests/abc473/submissions/78819729)。

```cpp
/*

Start Code At 2026-08-29 20:36:58 .

Code by Bestart (luogu uid : 1062290) .

*/

#include <bits/stdc++.h>
#define gc() (p1 == p2 && (p2 = (p1 = buf) + fread(buf, 1, fread_cnt, stdin), p1 == p2) ? EOF : *p1 ++)

using namespace std ;

using db = double ;
using ll = long long ;
using ldb = long double ;
using uint = unsigned int ;
using ull = unsigned long long ;

#define inline
//#define int long long

mt19937_64 rnd(chrono :: system_clock :: now() .time_since_epoch() .count()) ;
const size_t fread_cnt = 1<<20 ;
const size_t MN = 1e6 + 10 ;
const int mod = 998244353 ;
const int inf = 1e9 + 7 ;
//const ll inf = 1e18 ;

char buf[fread_cnt] , *p1 = buf , *p2 = buf ;

template<typename T=int>
inline T read() 
{
	T x = 0 ;  bool f = 0 ;  char ch = gc() ;
	while(ch < '0' || ch > '9')  f ^= ch == '-' , ch = gc() ;
	while(ch >= '0' && ch <= '9')  x = (x << 3) + (x << 1) + (ch ^ 48) , ch = gc() ;
	return f ? -x : x ;
}


string s ;
int n , q , a[MN] ;

struct node {
	int l , r , mi , val ;
	node(int l=0 , int r=0 , int mi=0 , int val=0) : l(l) , r(r) , mi(mi) , val(val) {}
} tr[MN << 2] ;

inline void merg (node &x , node &lc , node &rc)  // 合并 lc,rc 到 x
{
	x.val = lc.val + rc.val ;
	x.mi = min(lc.mi , rc.mi+lc.val) ;
}

inline void up (int p) { merg(tr[p], tr[p<<1], tr[p<<1|1]) ; }

inline void update (int p , int x , int val) 
{
	if(tr[p].l == tr[p].r)  return tr[p].mi=tr[p].val = val , void() ;  // 单点修改
	int mid = (tr[p].l+tr[p].r)>>1 ;
	if(x <= mid)  update(p<<1,x,val) ;
	else  update(p<<1|1,x,val) ;
	up(p) ;
}

inline void build (int p , int L , int R) 
{
	tr[p].l = L , tr[p].r = R ;
	if(L == R)  return tr[p].mi=tr[p].val = a[L] , void() ;
	int mid = (L+R) >> 1 ;
	build(p<<1,L,mid) , build(p<<1|1,mid+1,R) , up(p) ;
}

inline node query (int p , int L , int R) 
{
	if(tr[p].l > R || tr[p].r < L)  return node() ;
	if(tr[p].l >= L && tr[p].r <= R)  return tr[p] ;
	node val(tr[p<<1].l , tr[p<<1|1].r) ;
	return merg(val , query(p<<1,L,R) , query(p<<1|1,L,R)) , val ;
}

inline bool solve() 
{
	
	cin >> n >> s ;
	for(int i = 1 ; i <= n ; ++ i)  a[i] = s[i-1] == 'A' ? 1 : -1 ;
	build(1,1,n) ;
	cin >> q ;  char ch ;
	for(int i = 1 , op , l , r ; i <= q ; ++ i) 
	{
		cin >> op >> l ;
		if(op == 1)  cin >> ch , update(1,l,ch=='A' ? 1 : -1) ;
		else  cin >> r , cout << (query(1,l,r).mi >= 0 ? "Yes" : "No") << '\n' ;
	}
	
	return 0 ;
}

signed main() 
{
//	freopen(".in" , "r" , stdin) ;
//	freopen(".out" , "w" , stdout) ;
	
	cin .tie(0) -> sync_with_stdio(0) ;
	
//	system("fc .out .ans") ;
	
//	int t = 0 ;  cin >> t ;  while(t --)  solve() ;
	
//	while(!solve()) ;
	
	solve() ;
	
	return 0 ;
}
```

:::

---

### 题解 8：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-08-31 13:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xuu4rrnw

# 题意
给定一个字符串，只有 `A` 和 `B` 两种字符。有两种操作：修改一个字符为 `A` 或 `B`，以及查询一个区间能否由空字符串进行以下两种操作得到：
* 操作一：在任意位置插入 `A`。
* 操作二：在任意位置插入 `AB`。

# 做法
## 判断字符串合法性
先考虑如何判断一个字符串是否合法，把合法的字符串叫做**合法字符串**。

接着发现插入 `AB` 的操作类似于插入一对括号，因此可以从括号序列得到启发：定义**合法括号序列**（与一般的合法括号序列定义不同）为进行括号匹配后没有未匹配的**右括号**（但是可能有未匹配的左括号）的括号序列。

比如 `(())` 和 `(()` 都是合法括号序列，而 `())` 不是。

于是发现性质：一个字符串是**合法字符串**，当且仅当把 `A` 替换为 `(`，把 `B` 替换为 `)` 后是**合法括号序列**。

证明：考虑分别证明每个合法括号序列都对应一个合法字符串，而每个合法字符串也都对应一个合法括号序列。
* 对于前者，直接对合法括号序列进行括号匹配，对于每个未匹配的左括号用一次操作一，对于每对匹配的括号用一次操作二，即可得到与之对应的合法字符串。
* 对于后者，考虑证明一个合法括号序列插入 `(` 或 `()` 后依然是合法括号序列。
  * 插入 `()`：该对括号与外界不相干，因此插入后显然合法。
  * 插入 `(`：增加左括号不会让已匹配的右括号变得不匹配，依然合法。

于是合法括号序列与合法字符串一一对应，证毕。

## 区间查询

然后考虑如何区间判断一个序列是否为合法括号序列。注意到合法括号序列等价于用 $+1$ 代表左括号，$-1$ 代表右括号后前缀和恒非负，即前缀和最小值非负。于是使用区间加，区间求最小值的线段树维护前缀和的区间最小值即可。修改时对后缀进行修改。时间复杂度为 $O(n\log n)$。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=500005;
struct node{ // 区间修改，区间求 min 线段树模版
	int l,r,x,add;
}tree[N<<2];
char c[N];
int n,s[N];
inline void pushup(int x){
	tree[x].x=min(tree[x<<1].x,tree[x<<1|1].x);
}
inline void spread(int x){
	if(tree[x].add){
		tree[x<<1].x+=tree[x].add;
		tree[x<<1].add+=tree[x].add;
		tree[x<<1|1].x+=tree[x].add;
		tree[x<<1|1].add+=tree[x].add;
		tree[x].add=0;
	}
}
void build(int x,int l,int r){
	tree[x].l=l;
	tree[x].r=r;
	if(l==r){
		tree[x].x=s[l];
		tree[x].add=0;
		return;
	}
	int mid=l+r>>1;
	build(x<<1,l,mid);
	build(x<<1|1,mid+1,r);
	pushup(x);
}
void add(int x,int l,int r,int v){
	int L=tree[x].l,R=tree[x].r;
	if(L>r||R<l)return;
	if(l<=L&&R<=r){
		tree[x].add+=v;
		tree[x].x+=v;
		return;
	}
	spread(x);
	add(x<<1,l,r,v);
	add(x<<1|1,l,r,v);
	pushup(x);
}
int query(int x,int l,int r){
	int L=tree[x].l,R=tree[x].r;
	if(L>r||R<l)return 0x3f3f3f3f3f3f3f3f;
	if(l<=L&&R<=r){
		return tree[x].x;
	}
	spread(x);
	return min(query(x<<1,l,r),query(x<<1|1,l,r));
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>*(char(*)[2147483647])(c+1);
	for(int i=1;i<=n;i++)c[i]&=1; // 把 A 变成 1，B 变成 0
	for(int i=1;i<=n;i++)s[i]=s[i-1]+(c[i])*2-1; // 转换成括号序列并求前缀和
	build(1,1,n);
	int q;
	cin>>q;
	while(q--){
		int o,x,y;
		char _;
		cin>>o>>x;
		if(o&1){ // 修改
			cin>>_;
			y=(_&1)*2-1;
			if(c[x]==y)continue; // 跳过无效修改
			add(1,x,n,y-(c[x]*2-1)); // 对后缀区间加，维护前缀和
			c[x]=_&1;
		}else{
			cin>>y;
			int sc=(x>1?query(1,x-1,x-1):0ll),sd=query(1,x,y); // 用 [x,y] 的全局前缀和减去 x-1 的全局前缀和，即可得到 [x,y] 在该区间的前缀和
			cout<<"No\0Yes"+(sd>=sc)*3<<'\n'; // 输出
		}
	}
	return 0;
}
```
:::

---

### 题解 9：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：Tric_Functions（UID 998392）
- 发布时间：2026-08-31 12:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7c1h5hk0

# AtCoder_abc473_f-A/AB Insertion

[题目传送门](https://atcoder.jp/contests/abc473/tasks/abc473_f)
## 题目大意
给你一个只含大写 A 和 B 的字符串，并给出两种操作：

+ `1 a c`将第 $a$ 位修改成字符 $c$（下标从1开始）。
+ `2 a b`查询从第 $a$ 位到第 $b$ 位组成的子串是否能够通过如下方式构成该子串，如果能，输出 `Yes`，否侧输出 `no`。

构成字符串的方式：

从空字符串开始，以任意顺序执行以下两个操作任意次，可能为零次。
+ 在字符串中选择任意位置（可能是开头或结尾），并在该位置插入A。
+ 在字符串中选择任意位置（可能是开头或结尾），并在该位置插入“AB”。

## 题目分析
我们先来分析查询：

我们希望知道能否通过一种构造方式来构造出上面的字串，仔细分析上面的构造方式，发现对于任意可被构造的字符串内的任意一个 B 字符，我们都一定能找到一个再其前面且离他最近的未被配对的字符 A 来与其配对，但是字符 A 就不用。

想到什么了？

括号配对！

我们来回顾一下括号配对：

遍历一个括号串的每一位，将左括号压入一个栈，右括号出现的时候，检查栈是否为空：

+ 如果为空，就证明这个有括号失配了。
+ 否则，弹出栈顶与其配对。

但是又没有另外的做法？

有！

我们将左括号看作 $1$，右括号看作 $-1$，再结合这个题目的要求（左括号可以失配，但右括号必须配对）这样我们只需要保证时刻非负即可。

那带修改的括号穿怎么办呢？

单点修改，区间查询……线段树！（不认识的戳[这里](https://oi-wiki.org/ds/seg/)）

我们对于每一个节点维护两个东西：区间和 `sum` 和最小前缀和 `mn`。

于是转移就十分简单了：
```cpp
#define lc (p<<1)
#define rc (p<<1|1)

const int N=5e5+7;
struct SegmentTree{
	int l,r;
	int sum,mini;
	//mini:区间内最小前缀和(思维突破点);
}tree[N<<2];

inline void pushup(int p){
	tree[p].sum=tree[lc].sum+tree[rc].sum;
	tree[p].mini=min(tree[lc].mini,tree[lc].sum+tree[rc].mini);
	return;
}
```
剩下的看代码：
::::success[AC代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
#define IO ios::sync_with_stdio(false)
#define C cin.tie(nullptr)
#define lc (p<<1)
#define rc (p<<1|1)

const int N=5e5+7;
struct SegmentTree{
	int l,r;
	int sum,mini;
	//mini:区间内最小前缀和(思维突破点);
}tree[N<<2];
struct ret{
	int sum,mn;
	ret(){
		sum=0;
		mn=0x3f3f3f3f;
	}
};//query函数的返回类型;
int n,q;
char s[N];

inline void pushup(int p){
	tree[p].sum=tree[lc].sum+tree[rc].sum;
	tree[p].mini=min(tree[lc].mini,tree[lc].sum+tree[rc].mini);
	return;
}

void build(int p,int l,int r){
	tree[p].l=l,tree[p].r=r;
	if(l==r){
		tree[p].sum=(s[l]=='A'?1:-1);
		tree[p].mini=(s[l]=='A'?1:-1);
		return;
	}
	int mid=(l+r)>>1;
	build(lc,l,mid);
	build(rc,mid+1,r);
	pushup(p);
	return;
}
void upd(int p,int pos,int tgt){
	int l=tree[p].l,r=tree[p].r;
	if(l==r){
		tree[p].sum=tgt;
		tree[p].mini=tgt;
		return;
	}
	int mid=(l+r)>>1;
	if(pos<=mid) upd(lc,pos,tgt);
	else upd(rc,pos,tgt);
	pushup(p);
	return;
}
ret query(int p,int l,int r){
	int L=tree[p].l,R=tree[p].r;
	ret res;
	if(l<=L && R<=r){
		res.sum=tree[p].sum,res.mn=tree[p].mini;
		return res;
	}
	int mid=(L+R)>>1;
	ret lres,rres;
	if(l<=mid){
		lres=query(lc,l,r);
		res.sum+=lres.sum;
		res.mn=min(res.mn,lres.mn);
	}
	if(mid<r){
		rres=query(rc,l,r);
		res.sum+=rres.sum;
		res.mn=min(res.mn,(l<=mid)?(lres.sum+rres.mn):rres.mn);
	}
	return res;
}

int main(){
	scanf("%d%s%d",&n,s+1,&q);
	build(1,1,n);
	while(q--){
		int op;
		cin >> op;
		if(op==1){
			int x,tgt;
			char c;
			cin >> x >> c;
			if(c=='A') tgt=1;
			else tgt=-1;
			upd(1,x,tgt);
		}else{
			int l,r;
			cin >> l >> r;
			ret qry=query(1,l,r);
			puts(qry.mn>=0?"Yes":"No");
		}
	}
	return 0;
}
```
::::
[AC记录](https://atcoder.jp/contests/abc473/submissions/78853443)
## 特别鸣谢
我在比赛的时候一直没有想到怎么去处理像 B 字符失配的情况，比完赛之后我也是看了这篇[题解](https://blog.csdn.net/ZXTpower/article/details/164183442)，才想到了用最小前缀和的方式维护是否合理。

感谢这位dalao orz。

~~写题解不易，求管理员通过。~~

---

### 题解 10：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-08-31 10:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8y4yy2wb

我们容易发现，构造字符串的时候，若连续插入 $\text{AB}$，得到的只可能是形如 $\text{AABBAB}$ 的形式，那不妨将 $\text{A}$ 看作左括号，$\text{B}$ 看作右括号，结合经典 trick 左括号赋值 $1$，右括号赋值 $-1$，由于 $\text{A}$ 可以随便加，合法条件就可以改造成序列权值和非负。若是任意区间，判定条件就是 $a_{l-1} \leq \min (pre_{r'} - pre_{l-1})$，其中 $a_i$ 表示 $i$ 位置的权值，$pre_i$ 表示 $a_1 \sim a_i$ 的前缀和，$l \leq r' \leq r$。

那么，这道题的判定实际上就是求区间前缀和最小值，修改就是对区间前缀和进行修改，用线段树实现即可。

```cpp
#include <bits/stdc++.h>
#define cmin(_, __) (_ > __ ? _ = __ : 0)
#define cmax(_, __) (_ < __ ? _ = __ : 0)
#define Max(_, __) (_ < __ ? __ : _)
#define Min(_, __) (_ > __ ? __ : _)
#define rep(i, a, b) for(int i = (a); i <= (b); i++)
#define bck(i, a, b) for(int i = (a); i >= (b); i--)
using namespace std; 
const int N = 5e5 + 5; 
int n, q, pre[N]; 
struct sgt {
	int l, r, minn, lz;  
} tr[N * 4]; 
void pushup(int rt) {
	tr[rt].minn = min(tr[rt << 1].minn, tr[rt << 1 | 1].minn); 
	return; 
} 
void pushdown(int rt) {
	tr[rt << 1].lz += tr[rt].lz; 
	tr[rt << 1 | 1].lz += tr[rt].lz; 
	tr[rt << 1].minn += tr[rt].lz; 
	tr[rt << 1 | 1].minn += tr[rt].lz; 
	tr[rt].lz = 0; 
	return; 
}
void build(int l, int r, int rt) {
	tr[rt].l = l, tr[rt].r = r, tr[rt].lz = 0; 
	if(l == r) return (void)(tr[rt].minn = pre[l]); 
	int mid = l + r >> 1; 
	build(l, mid, rt << 1), build(mid + 1, r, rt << 1 | 1); 
	pushup(rt); 
	return; 
}   
void modify(int ql, int qr, int qv, int rt) {
	int l = tr[rt].l, r = tr[rt].r;  
	if(ql <= l && r <= qr) return (void)(tr[rt].minn += qv, tr[rt].lz += qv);  
	pushdown(rt); 
	int mid = l + r >> 1; 
	if(ql <= mid) modify(ql, qr, qv, rt << 1); 
	if(qr > mid) modify(ql, qr, qv, rt << 1 | 1); 
	pushup(rt); 
	return;  
} 
int qry(int ql, int qr, int rt) {
	if(ql < 1 || qr > n) return 0; 
	int l = tr[rt].l, r = tr[rt].r; 
	if(ql <= l && r <= qr) return tr[rt].minn; 
	pushdown(rt); 
	int mid = l + r >> 1, ans = 1e9; 
	if(ql <= mid) ans = min(ans, qry(ql, qr, rt << 1)); 
	if(qr > mid) ans = min(ans, qry(ql, qr, rt << 1 | 1)); 
	return ans; 
}
string S;  
int main() {
	cin.tie(0) -> sync_with_stdio(false); 
	cin >> n >> S >> q; 
	S = " " + S; 
	for(int i = 1; i <= n; i++) pre[i] = pre[i - 1] + (S[i] == 'A' ? 1 : -1); 
	build(1, n, 1); 
	while(q--) {
		int op, x; cin >> op >> x; 
		if(op == 1) {
			char c; cin >> c; 
			if(c == S[x]) continue; 
			S[x] = (S[x] == 'A' ? 'B' : 'A'); 
			modify(x, n, c == 'A' ? 2 : -2, 1); 
		} else {
			int y; cin >> y; 
			cout << (qry(x - 1, x - 1, 1) > qry(x, y, 1) ? "No" : "Yes") << '\n'; //x-1可能是0，要特判
		}
	} 
	return 0;
}

```

---

### 题解 11：ABC473F 线段树

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-08-30 00:18
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/fbtjmxw3

## 背景 ##
不想说了，背景看[这里](https://www.luogu.com.cn/article/19xva6kk)，都怪雷霆 D。

我认为赛时做 D，还不如做 F，不仅分高，用时可能还短一点。

## 正文 ##
::::info[分析]
我们来想怎么样的字符串 $T$，可以被构造出来。

注意到只能添加 `AB` 和 `A` 两种字符串。把它们随意叠加有啥特点吗？

不难发现，只用这两种字符串，`A` 在每个位置数量的前缀和都会比 `B` 在该位置前缀和大。
::::
::::info[证明]
如何证明呢？我们可以维护 `A` 字符数量的前缀和 $a_i$，`B` 字符数量的前缀和 $b_i$。$dlt_i$ 定义为 $a_i-b_i$。

很明显，如果添加字符串 `AB`，先会让 $dlt_i$ 变大，然后变小，最后保持不变，而如果添加字符串 `A`，则会直接变大。

所以字符串 $T$，要保证每个位置 $dlt_i$ 都非负。

那只要符合这个条件的字符串都是可以被构造的吗？

答案依然肯定。

每次我们遇到 `B` 都把它和离它最近的 `A` 匹配。

比如 `AABB` 这个字符串可以通过 `AB` 在正中间再添加 `AB` 得到。
::::
::::info[优化]
线段树优化。

操作一，在 $p$ 位置改为 $c$。

- 如果没变，那不做操作。
- 如果改成 `A`，从这个字符一直到末尾 $+2$。
- 如果改成 `B`，从这个字符一直到末尾 $-2$。

为啥都是 $2$ 呢？因为要**抵消原来的贡献**。

操作二，判断 $l$ 到 $r$ 这一段是否合格。

应用前面说的，可以维护这一段的最小值，**然后减去 $l-1$ 位置的值**（因为是前缀和），判断是否非负。
::::
::::success[AC Code]
```cpp
#include<iostream>
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
#define ls (p<<1)
#define rs (p<<1)|1
using namespace std;
struct node{
	int l;
	int r;
	int minn;
	int lazy;
}tr[2000005];
void build(int l,int r,int p=1){
	tr[p].l=l;
	tr[p].r=r;
	if(l==r){
		return;
	}
	int mid=l+r>>1;
	build(l,mid,ls);
	build(mid+1,r,rs);
	return;
}
void push_up(int p){
	tr[p].minn=min(tr[ls].minn,tr[rs].minn);
	return;
}
void push_down(int p){
	tr[ls].lazy+=tr[p].lazy;
	tr[rs].lazy+=tr[p].lazy;
	tr[ls].minn+=tr[p].lazy;
	tr[rs].minn+=tr[p].lazy;
	tr[p].lazy=0;
	return;
}
void update(int l,int r,int y,int p=1){
	if(l<=tr[p].l&&tr[p].r<=r){
		tr[p].minn+=y;
		tr[p].lazy+=y;
		return; 
	}
	push_down(p);
	if(l<=tr[ls].r){
		update(l,r,y,ls);
	}
	if(tr[rs].l<=r){
		update(l,r,y,rs);
	}
	push_up(p);
	return;
}
int query(int l,int r,int p=1){
	if(l<=tr[p].l&&tr[p].r<=r){
		return tr[p].minn;
	}
	push_down(p);
	int minn=1e9;
	if(l<=tr[ls].r){
		minn=min(minn,query(l,r,ls));
	}
	if(tr[rs].l<=r){
		minn=min(minn,query(l,r,rs));
	}
	push_up(p);
	return minn;
}

signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n;
	cin>>n;
	build(0,n);
	string s;
	cin>>s;
	s=' '+s;
	F(i,1,n){
		if(s[i]=='A'){
			update(i,n,1);
		}else{
			update(i,n,-1);
		}
	}
	int _;
	cin>>_;
	while(_--){
		int op;
		cin>>op;
		if(op==1){
			int p;
			char c;
			cin>>p>>c;
			if(c==s[p])
				continue;
			s[p]=c;
			if(s[p]=='A'){
				update(p,n,2);
			}else{
				update(p,n,-2);
			}
		}else{
			int l,r;
			cin>>l>>r;
			if(query(l,r)-query(l-1,l-1)>=0){
				cout<<"Yes\n";
			}else{
				cout<<"No\n";
			}
		}
	}
	return 0;
}

```
[评测记录](https://atcoder.jp/contests/abc473/submissions/78834430)。
::::
::::warning[提示]
- 线段树 4 倍空间。
::::
## 附记 ##
预期难度：上位绿

---

### 题解 12：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-08-31 21:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kxcndgwp

### 题目链接

[[ABC473F] A/AB Insertion](https://www.luogu.com.cn/problem/AT_abc473_f)

### 题目解法

注意力题。经验题。

::::info[思考一]{open}
先只考虑插入 `AB` 这一种情况。注意到这个很类似于括号匹配。

再加上插入 `A` 的情况，发现我们就是要做类似括号匹配的问题，只不过允许左括号剩余。
::::

::::info[思考二]{open}
考虑括号匹配的一般解决方式。

使用一个栈。如果是左括号直接压入。如果是右括号，若栈不为空，其中必定存着许多左括号，弹出一个即可，若栈为空，不是合法的括号匹配。

我们关注每次操作后栈的大小。

左括号使栈大小加一，右括号减一。若括号匹配不合法，其必定在某一步操作后栈大小为负。
::::

::::info[思考三]{open}
连续加减，考虑前缀和。截取一段区间是前缀和数组正常操作，不多赘述。

那么前缀和数组中存的就是每一步操作后栈的大小。

判断合法，也就是判断区间最小值是否非负。
::::

::::info[思考四]{open}
直接做显然会超时，考虑使用线段树优化。

线段树维护前缀和数组。区间加，单点求值，区间求最值。

于是这道题就做完了。
::::

### 代码实现

```cpp
#include <bits/stdc++.h>
//#define int long long 
#define N 500005
#define mid ((l+r)>>1)
#define ls(x) ((x)<<1)
#define rs(x) ((x)<<1|1)
using namespace std;
int n,q;
string ss;
int a[N];
int s[N<<2],t[N<<2];
void push_up(int x){s[x]=min(s[ls(x)],s[rs(x)]);}
void build(int x,int l,int r){
	if (l==r){
		s[x]=a[l];
		return ;
	}
	build(ls(x),l,mid);
	build(rs(x),mid+1,r);
	push_up(x);
}
void add(int x,int l,int r,int k){t[x]+=k;s[x]+=k;}
void push_down(int x,int l,int r){
	if (!t[x]) return;
	add(ls(x),l,mid,t[x]);
	add(rs(x),mid+1,r,t[x]);
	t[x]=0;
}
void update(int x,int l,int r,int L,int R,int k){
	if (R<l || r<L) return;
	if (L<=l && r<=R){
		add(x,l,r,k);
		return ;
	}
	push_down(x,l,r);
	update(ls(x),l,mid,L,R,k);
	update(rs(x),mid+1,r,L,R,k);
	push_up(x);
}
int query(int x,int l,int r,int L,int R){
	if (R<l || r<L) return 1e9;
	if (L<=l && r<=R) return s[x];
	push_down(x,l,r);
	return min(query(ls(x),l,mid,L,R),query(rs(x),mid+1,r,L,R)); 
}
int f(char p){
	return (p=='A'?1:-1);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	
	cin>>n>>ss>>q;
	for (int i=0;i<n;i++){
		if (ss[i]=='A') a[i+1]=a[i]+1;
		else a[i+1]=a[i]-1;
	}
	build(1,1,n);
	char p;
	for (int i=1,x,l,r;i<=q;i++){
		cin>>x;
		if (x==1){
			cin>>l>>p;
			update(1,1,n,l,n,f(p)-f(ss[l-1]));
			ss[l-1]=p;
		}
		else{
			cin>>l>>r;
			int mn=query(1,1,n,l,r);
			int ans=(l==1?0:query(1,1,n,l-1,l-1));
			if (mn-ans>=0) cout<<"Yes\n";
			else cout<<"No\n";
		}
	}
	return 0;
}
```

---

### 题解 13：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：VitrelosTia（UID 672333）
- 发布时间：2026-08-31 20:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8g98dnpk

令 A 为 $1$，B 为 $-1$，那么每次加字符的操作要么使一些前缀和 +1，要么使一些前缀和 +0。

如果所有前缀和均 $\ge0$，有构造：从左往右拿出 B 的连续段，和左边的 A 结合（这里做 2 操作），由于前缀和 $\ge0$ 所以 A 一定是够的（有多的就做 1 操作）。

而如果存在某个前缀和 $<0$，因为初始的前缀和都是 $0$，而后续操作并不能减小前缀和，所以肯定不合法。

从上面的分析可以看出，字符串合法充要条件就是所有前缀和均 $\ge0$。

实现就很简单了，每次改的前缀和是一段后缀，线段树维护区间修改区间查询最小值即可。

---

### 题解 14：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-08-31 12:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/aaz7kag2

这是题？！

考虑 $\texttt A=1,\texttt B=-1$。

考虑在位置 $i$ 插入 $\texttt{A}$，对于 $j\ge i$，$j$ 位置的前缀和增加 $1$。

插入 $\texttt{AB}$ 不会改变。

所以我们发现任意位置前缀和 $\ge 0$ 是必要的。

充分性很好证明。

因此任意位置前缀和 $\ge 0$ 是充要的。

我们怎么维护呢？

显然条件还能转化为：最小前缀和 $\ge 0$。

对于线段树节点，维护前缀和以及最小前缀和。


合并很好合并。

```cpp
struct info{
    bool ign;
    int pre,mn;
    info(bool x=0){ign=x;}
    info(int x,int y){ign=0,pre=x,mn=y;}
    friend info operator*(info a,info b){//merge info
        if(a.ign)return b;
        if(b.ign)return a;
        return {a.pre+b.pre,min(a.mn,b.mn+a.pre)};
    }
};
```

完整代码：
:::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=5e5+10;
string s;
struct info{
    bool ign;
    int pre,mn;
    info(bool x=0){ign=x;}
    info(int x,int y){ign=0,pre=x,mn=y;}
    friend info operator*(info a,info b){
        if(a.ign)return b;
        if(b.ign)return a;
        return {a.pre+b.pre,min(a.mn,b.mn+a.pre)};
    }
};
struct node{
    int l,r;
    info f;
}t[maxn*4];
#define ls id<<1
#define rs id<<1|1
void up(int id){
    t[id].f=t[ls].f*t[rs].f;
}
void build(int id,int l,int r){
    t[id].l=l,t[id].r=r;
    if(l==r){
        t[id].f.pre=(s[l]=='A'?1:-1);
        t[id].f.mn=min(0,t[id].f.pre);
        return;
    }
    int mid=(l+r)>>1;
    build(ls,l,mid);
    build(rs,mid+1,r);
    up(id);
}
void update(int id,int x){
    if(t[id].l>x||x>t[id].r)return;
    if(t[id].l==t[id].r){
        t[id].f.pre=(s[t[id].l]=='A'?1:-1);
        t[id].f.mn=min(0,t[id].f.pre);
        return;
    }
    update(ls,x);
    update(rs,x);
    up(id);
}
info query(int id,int l,int r){
    if(t[id].l>r||l>t[id].r)return info(1);
    if(l<=t[id].l&&t[id].r<=r)return t[id].f;
    return query(ls,l,r)*query(rs,l,r);
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    int n,q;
    cin>>n>>s>>q;
    s=" "+s;
    build(1,1,n);
    while(q--){
        int opt;
        cin>>opt;
        if(opt==1){
            int x;
            char b;
            cin>>x>>b;
            s[x]=b;
            update(1,x);
        }
        else{
            int l,r;
            cin>>l>>r;
            info ans=query(1,l,r);
            if(ans.mn<0)cout<<"No\n";
            else cout<<"Yes\n";
        }
    }
    return 0;
}

```
:::

---

### 题解 15：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-08-31 12:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4n4usl8d

## 题意简述

给定一个字符串 $s$，字符集 $\Sigma = \{\texttt{A}, \texttt{B}\}$。定义一个字符串合法当且仅当其能从空串开始不断在某个位置插入 `A` 或 `AB` 得到。有 $q$ 次操作，每次为以下两种之一：

- 对 $s$ 单点修改。
- 给出 $s$ 的一个子串，问其是否“合法”。

$n = |s| \le 5 \times 10^5$，$q \le 2 \times 10^5$。

## 思路

将 `A` 视为 $1$，`B` 视为 $-1$。考虑对 $s$ 做前缀和得到 $\{p_n\}$，发现：

- 在位置 $i$ 插入 `A` 后，由于这个 $1$ 的贡献，前缀和在 $i \sim n$ 的位置均会加一。
- 在位置 $i$ 和 $i+1$ 插入 `AB` 后，由于加一减一抵消，前缀和在 $i + 1 \sim n$ 的位置不变，而在 $i$ 的位置由于 $1$ 的贡献加了一。

由此注意到，合法字符串的前缀和不存在负数。我们证明，前缀和不存在负数的字符串一定合法。

::::info[证明]{open}
考虑插入的逆操作“删除”。我们先按以下流程删去所有 `B`：不断找到第一个 `B`，其前面一定是 `A`，删去这个子串。

根据定义，该字符串的任意前缀 `A` 的数量减去 `B` 的数量至少为 $0$，而删去一个 `AB` 不影响后面的前缀和。故我们可以以此方法删去所有 `B`。

剩余的字符串只有 `A`，依次删除即可。
::::

考虑操作。第 $i$ 个位置从 `A` 改为 `B` 时，该位置贡献从 $1$ 变为 $-1$，前缀和第 $i \sim n$ 项都要减二。从 `B` 改为 `A` 时同理，不过是加二。对于查询子串 $[l,r]$，先要排除掉前面 $l-1$ 个字符的贡献的前缀和 $p_{l-1}$，再判断 $\min_{i=l}^r p_i - p_{l-1} \ge 0$ 是否成立即可。

使用线段树维护区间加和区间查询最小值即可，时间复杂度 $O(n + q \log n)$。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
int n, q;
int a[500007];
struct SegTree {
  int tree[1048595];
  int lazy[1048595];
  inline void push_up(int p) {
    tree[p] = min(tree[p << 1], tree[(p << 1) | 1]);
  }
  inline void push_down(int p) {
    lazy[p << 1] += lazy[p];
    tree[p << 1] += lazy[p];
    lazy[(p << 1) | 1] += lazy[p];
    tree[(p << 1) | 1] += lazy[p];
    lazy[p] = 0;
  }
  void build(int l, int r, int p) {
    if (l == r) {
      tree[p] = a[l];
      return;
    }
    int mid = (l + r) >> 1;
    build(l, mid, p << 1);
    build(mid + 1, r, (p << 1) | 1);
    push_up(p);
  }
  void add(int s, int e, int d, int l, int r, int p) {
    if (s <= l && r <= e) {
      tree[p] += d;
      lazy[p] += d;
      return;
    }
    push_down(p);
    int mid = (l + r) >> 1;
    if (s <= mid)
      add(s, e, d, l, mid, p << 1);
    if (mid < e)
      add(s, e, d, mid + 1, r, (p << 1) | 1);
    push_up(p);
  }
  int query(int s, int e, int l, int r, int p) {
    if (s <= l && r <= e)
      return tree[p];
    push_down(p);
    int mid = (l + r) >> 1;
    int ans = 0x3f3f3f3f;
    if (s <= mid)
      ans = query(s, e, l, mid, p << 1);
    if (mid < e)
      ans = min(ans, query(s, e, mid + 1, r, (p << 1) | 1));
    return ans;
  }
} t;
string s;
int op, x, y, base;
char c;
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> s >> q;
  s = ' ' + s;
  for (int i = 1; i <= n; i++)
    a[i] = a[i - 1] + (s[i] == 'A' ? 1 : -1);
  t.build(1, n, 1);
  while (q--) {
    cin >> op;
    if (op == 1) {
      cin >> x >> c;
      if (s[x] == 'A')
        t.add(x, n, -1, 1, n, 1);
      else if (s[x] == 'B')
        t.add(x, n, 1, 1, n, 1);
      s[x] = c;
      if (s[x] == 'A')
        t.add(x, n, 1, 1, n, 1);
      else if (s[x] == 'B')
        t.add(x, n, -1, 1, n, 1);
    } else if (op == 2) {
      cin >> x >> y;
      base = x == 1 ? 0 : t.query(x - 1, x - 1, 1, n, 1); // 减去的值，需要特判 l = 1
      cout << (t.query(x, y, 1, n, 1) >= base ? "Yes\n" : "No\n");
    }
  }
}
```

---

### 题解 16：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：zhoujiefu（UID 378915）
- 发布时间：2026-08-31 08:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i1bb9c47

考虑什么样的字符串可以被消除。一个想法是每个 `B` 前面必须是 `A`，但这显然是错的。因为 `AABB` 这种字符串是可以先把中间的 `AB` 删掉再删两边的。不过这让我们意识到 `AABB` 这样的字符串是可以消除的。发现 `B` 必须通过 `A` 消除，所以一个 `B` 前面的 `A` 必须要比 `B` 多，否则这个 `B` 就会在最前面。将一个 `A` 作为 $1$，一个 `B` 作为 $-1$，求前缀和，即要求前缀和时刻 $>0$。这可以通过求最小值来做到。每次单点修改，如果改变了一位上的字母，就是将一段后缀的前缀和 $+2$ 或者 $-2$。使用线段树区间加区间 $\min$ 就做完了。
```cpp
#include<bits/stdc++.h>
#ifndef __linux__
#define gc getchar
#define pc putchar
#else
#define gc getchar_unlocked
#define pc putchar_unlocked
#endif
#define ll long long
#define i128 __int128
#define ull unsigned long long
#define ui unsigned int
#define pii pair<int,int>
#define pll pair<ll,ll>
#define pull pair<ull,ull>
#define db double
#define ld long double
#define fi first
#define se second
#define vi vector<int>
#define rep(i,a,b) for(int i=a;i<=b;++i)
#define per(i,a,b) for(int i=a;i>=b;--i)
#define debug(x) cerr<<#x<<'='<<x<<'\n'
using namespace std;
namespace IO{
    template<typename T>
    inline void read(T &x){
        x=0;bool f=1;
        char c=gc();
        while(c<'0'||c>'9'){if(c=='-')f=0;c=gc();}
        while(c>='0'&&c<='9') x=(x<<1)+(x<<3)+(c^48),c=gc();
        x=f?x:-x;
    }
    template<typename T>
    void write(T x){
        if(x<0) pc('-'),x=-x;
        if(x>9) write(x/10);
        pc(x%10+'0');
    }
    inline void read(char &x){while(isspace(x=gc()));}
    inline void read(string &x){
        x.clear();
        char c=gc();
        while(isspace(c)&&c!=EOF) c=gc();
        while(!isspace(c)&&c!=EOF) x.push_back(c),c=gc();
    }
    inline void write(char x){pc(x);}
    inline void write(string x){for(auto c:x) pc(c);}
};using namespace IO;
const int N=5e5+5;
int n,q;string s;
int a[N];
struct SGT{
    #define ls i<<1
    #define rs i<<1|1
    struct node{
        int mn,tag;
    }t[N<<2];
    inline void pushup(int i){
        t[i].mn=min(t[ls].mn,t[rs].mn);
    }
    inline void addtag(int i,int x){
        t[i].mn+=x,t[i].tag+=x;
    }
    inline void pushdown(int i){
        if(t[i].tag){
            addtag(ls,t[i].tag);
            addtag(rs,t[i].tag);
            t[i].tag=0;
        }
    }
    void build(int i,int l,int r){
        t[i]={0,0};
        if(l==r){
            t[i].mn=a[l];
            return;
        }
        int mid=(l+r)>>1;
        build(ls,l,mid);
        build(rs,mid+1,r);
        pushup(i);
    }
    void upd(int i,int il,int ir,int l,int r,int x){
        if(l<=il&&ir<=r){
            addtag(i,x);
            return;
        }
        pushdown(i);
        int mid=(il+ir)>>1;
        if(l<=mid) upd(ls,il,mid,l,r,x);
        if(r>mid) upd(rs,mid+1,ir,l,r,x);
        pushup(i);
    }
    int ask(int i,int il,int ir,int l,int r){
        if(l<=il&&ir<=r) return t[i].mn;
        pushdown(i);
        int mid=(il+ir)>>1,ans=2e9;
        if(l<=mid) ans=ask(ls,il,mid,l,r);
        if(r>mid) ans=min(ans,ask(rs,mid+1,ir,l,r));
        return ans;
    }
}sgt;
signed main(){
    read(n),read(s),s=" "+s,read(q);
    rep(i,1,n) a[i]=a[i-1]+(s[i]=='A'?1:-1);
    sgt.build(1,1,n);
    while(q--){
        int op;read(op);
        if(op==1){
            int x;char c;
            read(x),read(c);
            if(s[x]==c) continue;
            s[x]=c;
            if(c=='A'){
                sgt.upd(1,1,n,x,n,2);
            }else{
                sgt.upd(1,1,n,x,n,-2);
            }
        }else{
            int l,r;
            read(l),read(r);
            int mn=sgt.ask(1,1,n,l,r);
            if(l>1) mn-=sgt.ask(1,1,n,l-1,l-1);
            if(mn>=0) puts("Yes");
            else puts("No");
        }
    }
    return 0;
}
```

---

### 题解 17：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：终焉折枝（UID 837396）
- 发布时间：2026-08-31 12:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ob3nqry1

### F - A/AB Insertion

[F - A/AB Insertion](https://atcoder.jp/contests/abc473/tasks/abc473_f)

给定一个长度为 $N$ 的字符串 $S$，里面只包含 `A, B` 两种字符，给出 $Q$ 次询问，动态的修改字符串某一个位置的值，查询问你是否能通过从一个空串，按照以下方式生成出来 $S$ 这个字符串。

在某一个位置添加 `AB`，或者在某一个位置添加 `A`。

每次询问输出 `Yes/No`。

$1 \le N \le 5 \times 10 ^ 5, 1 \le Q \le 2 \times 10 ^ 5$。

---

考虑到实际上 A 和 B 是匹配的，每一个 B 都需要前缀中的一个 A 来匹配，否则就是无法生成。

观察到这点其实并非很难，接下来，问题转化为，我们每一个 A 部分打上加 $1$，每一个 B 打上减 $1$，只要前缀和的最小值大于等于 $0$ 即可。

这个过程可以在线段树上直接维护。

我们在节点上只需要维护两个信息，区间和，前缀最小值。

对于 $u$ 节点的转移，区间和就不说了，前缀的最小值，要么是继承左子树的前缀最小值，要么是跨越中点，取左子树加上右子树前缀最小值的答案。

我认为是小白逛公园的弱化版，虽然要求的信息不太一样，但是这种维护的思想反正差不多。

时间复杂度 $\mathcal{O}(N \log N + Q \log N)$。

---

### 题解 18：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-31 11:45
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/79bx2qhr

过于典了这个。

## Solution

可以加的是 `AB` 和 `A`，因此不合法的情况是一个 `B` 前面没有 `A` 配对。

这个就相当于括号匹配，但是左括号可以多，右括号必须匹配。一个很典的 trick 是把 `A` 看成 $1$，把 `B` 看成 $-1$，如果存在一个前缀和 $<0$ 就是不合法。

需要维护 $sum_i$ 表示到 $i$ 的前缀和。查询区间 $[l,r]$ 就是判断 $\min_{i\in[l,r]}sum_i-sum_{l-1}\ge 0$ 是否成立。

修改操作对一个后缀产生影响，是对一个后缀 $[i,n]$ 减去旧贡献加上新贡献。

需要一个支持区间加，区间查最小值的数据结构，线段树即可。

时间复杂度 $O(n\log n)$。

**[Code By CommandSR (uid 844860)](https://atcoder.jp/contests/abc473/submissions/78812748)**

---

### 题解 19：题解：[ABC473F] A/AB Insertion

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-08-30 12:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zpoc46iz

F 题好久没出数据结构了，结果一出就是弱智题。

先来看怎样的 $T$ 满足要求。显然当 `A` 为 $1$，`B` 为 $-1$ 时，要保证 $T$ 的前缀和一直大于等于 $0$。

可以理解为一个栈，`A` 入栈，`B` 出栈。`B` 时出栈的 `A` 可以配成 `AB`，栈里剩下的就是单独的 `A`。不会在 `B` 时栈为空即可，也就是前缀和一直大于等于 $0$。

给 $S$ 做前缀和 $s_i$，则查询 $[l, r]$ 时如果 $l\le i \le r$ 的 $i$ 均满足 $s_i-s_{l-1}\ge 0$，那么答案为 `Yes`。变一下就是 $\min_{i=l}^r s_i \ge s_{l-1}$ 是否成立。

显然线段树，维护前缀和 $s$。对于单点修改就是后缀加，查询就是区间最小值。

时间复杂度 $O((n+q)\log n)$。

:::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int N = 500010;

int n, q, a[N];
char s[N];

struct Node {
	ll x, t;
} tree[4 * N];

inline void update(int id) {
	tree[id].x = min(tree[id * 2].x, tree[id * 2 + 1].x);
}

inline void settag(int id, ll t) {
	tree[id].x += t, tree[id].t += t;
}

inline void pushdown(int id) {
	if (tree[id].t) {
		settag(id * 2, tree[id].t);
		settag(id * 2 + 1, tree[id].t);
		tree[id].t = 0;
	}
}

inline void build(int id, int l, int r) {
	if (l == r) {
		tree[id] = {a[l], 0};
		return;
	}
	int mid = (l + r) / 2;
	build(id * 2, l, mid);
	build(id * 2 + 1, mid + 1, r);
	update(id);
}

inline void modify(int id, int l, int r, int ql, int qr, ll t) {
	if (l == ql && r == qr) {
		settag(id, t);
		return;
	}
	int mid = (l + r) / 2;
	pushdown(id);
	if (qr <= mid) modify(id * 2, l, mid, ql, qr, t);
	else if (ql > mid)
		modify(id * 2 + 1, mid + 1, r, ql, qr, t);
	else
		modify(id * 2, l, mid, ql, mid, t),
		modify(id * 2 + 1, mid + 1, r, mid + 1, qr, t);
	update(id);
}

ll query(int id, int l, int r, int ql, int qr) {
	if (ql == 0 || qr == 0) return 0;
	if (l == ql && r == qr) return tree[id].x;
	int mid = (l + r) / 2;
	pushdown(id);
	if (qr <= mid)
		return query(id * 2, l, mid, ql, qr);
	else if (ql > mid)
		return query(id * 2 + 1, mid + 1, r, ql, qr);
	else return min(query(id * 2, l, mid, ql, mid),
		query(id * 2 + 1, mid + 1, r, mid + 1, qr));
}

int main() {
	scanf("%d%s", &n, s + 1);
	for (int i = 1 ; i <= n ; i++) {
		a[i] = a[i - 1];
		if (s[i] == 'A') ++a[i];
		else --a[i];
	}
	build(1, 1, n);
	scanf("%d", &q);
	for (int op, l, r ; q-- ; ) {
		scanf("%d%d", &op, &l);
		if (op == 1) {
			char ch;
			cin >> ch;
			if (ch != s[l]) {
				if (s[l] == 'A') {
					s[l] = 'B';
					modify(1, 1, n, l, n, -2);
				} else {
					s[l] = 'A';
					modify(1, 1, n, l, n, 2);
				}
			}
		} else {
			scanf("%d", &r);
			int tmp = query(1, 1, n, l, r) - query(1, 1, n, l - 1, l - 1);
			if (tmp >= 0) puts("Yes");
			else puts("No");
		}
	}
	return 0;
}
```
:::

---

### 题解 20：题解：AT_abc473_f [ABC473F] A/AB Insertion

- 作者：GZXUEXUE（UID 1047598）
- 发布时间：2026-08-30 14:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pqgo0irf

### 写在前面

![](https://cdn.luogu.com.cn/upload/image_hosting/gdpcqrxv.png)

？

### 提示

建议先看提示，独立思考一会儿再看下面的题解哦！

:::info[提示 1]{open}
先看看操作 2。\
怎样的字符串会只被 `A` 和 `AB` 构造出来呢？
:::

:::info[提示 2]
如果字符串中出现了 `B`，那么它必须是通过 `AB` 构造出来的，因此前面必须对应一个 `A`。
:::

:::info[提示 3]
考虑利用前缀和来判断上一个提示的条件。\
因此对于一个字符串，只要它每个位置的前缀 `A` 个数与前缀 `B` 个数都满足……，就可以被构造出来。
:::

:::info[提示 4]
看完上面的提示，考虑将两种操作转化为……，就可以用数据结构维护了。
:::

### 题解

先看看操作 2，不难想到需要考虑字符串被构造出来的条件。

稍微观察一下就不难发现如果字符串中出现了 `B`，那么由于它必须是通过 `AB` 构造出来的，因此前面必须对应一个 `A`；而其他的 `A` 可以只用 `A` 制造。因此对于一个字符串，只要它每个位置的前缀 `A` 个数都不少于前缀 `B` 个数，就可以被构造出来。这就等价于把 `A` 看作 $+1$，`B` 看作 $-1$，查询 $[l,r]$ 区间内所有前缀和的最小值是否非负，即区间查询。

然后我们看操作 1，发现这就是单点修改。

至此，两种操作分别被转化为单点修改和区间查询，容易想到使用数据结构（这里使用线段树）维护，然后做完了。

时间复杂度 $O((N + Q) \log N)$。

:::success[赛后 24s 交的代码]

添加了少量注释，省略了一些不必要的内容。完整版请[戳这里](https://atcoder.jp/contests/abc473/submissions/78828862)。

```cpp line-numbers
// 省略头文件
# define iL inline
# define stt static
# define ll long long
using namespace std;
const int GZxx_BUFSIZE = 1 << 25;
namespace GZxx_IO{
    // 省略快读快写
}
using namespace GZxx_IO;

const int N = 5e5 + 5;
int n; string s;
struct node{
    int cnta,cntb,qwq;
    // qwq 维护区间内所有前缀和 (cnta - cntb) 的最小值
}tr[N << 2];
struct SegTree{ // 普通线段树，点修区查
	iL node pushup(node ls,node rs){
		return {ls.cnta + rs.cnta,ls.cntb + rs.cntb,min(ls.qwq,ls.cnta - ls.cntb + rs.qwq)};
	}iL void build(int rt,int l,int r){
		if (l == r)	return (tr[rt] = {s[l] == 'A',s[l] == 'B',(s[l] == 'A' ? 1 : -1)}),void();
		int mid = (l + r) >> 1;
		build(rt << 1,l,mid),build(rt << 1 | 1,mid + 1,r);
		tr[rt] = pushup(tr[rt << 1],tr[rt << 1 | 1]);
	}iL void modify(int rt,int l,int r,int trp,char c){
		if (l == r)	return (tr[rt] = {c == 'A',c == 'B',(c == 'A' ? 1 : -1)}),void();
		int mid = (l + r) >> 1;
		if (trp <= mid) modify(rt << 1,l,mid,trp,c);
		else modify(rt << 1 | 1,mid + 1,r,trp,c);
		tr[rt] = pushup(tr[rt << 1],tr[rt << 1 | 1]);
	}iL node query(int rt,int l,int r,int trl,int trr){
		if (trl <= l && r <= trr) return tr[rt];
		int mid = (l + r) >> 1;
		if (trr <= mid) return query(rt << 1,l,mid,trl,trr);
		if (trl > mid) return query(rt << 1 | 1,mid + 1,r,trl,trr);
		return pushup(query(rt << 1,l,mid,trl,trr),query(rt << 1 | 1,mid + 1,r,trl,trr));
	}
}seg;

iL void solve();
int main(){
    solve();
	fwrite(outbuf,1,outpos,stdout);
    return 0;
}

iL void solve(){
    int q;
    cin >> n >> s >> q; s = " " + s;
    seg.build(1,1,n);
    while (q--){
        int op;
        cin >> op;
        if (op == 1){
            int p; char c;
            cin >> p >> c;
            seg.modify(1,1,n,p,c);
        }else{
            int l,r;
            cin >> l >> r;
            node qwq = seg.query(1,1,n,l,r);
            if (qwq.qwq >= 0){
                // 此处为输出“Yes”
                outbuf[outpos++] = 'Y',
                outbuf[outpos++] = 'e',
                outbuf[outpos++] = 's',
                outbuf[outpos++] = '\n';
            }else{
                // 此处为输出“No”
                outbuf[outpos++] = 'N',
                outbuf[outpos++] = 'o',
                outbuf[outpos++] = '\n';
            }
        }
    }
}
```
:::

---

### 题解 21：[ABC473F] A/AB Insertion

- 作者：Seqfrel（UID 711859）
- 发布时间：2026-08-31 09:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hkeu45dg

观察到每次只能添加 `AB`，也即所有 `B` 前面至少会有一个 `A`。

一个很经典的套路是，对于这种仅两个元素的序列，将其一视为 $1$，另一视为 $-1$，则区间和反映了两种元素的相对个数。

在从前往后的任意时刻 `B` 的个数不能超过 `A`，将 `A` 视为 $1$，`B` 视为 $-1$，本题转化为了区间所有前缀和是否 $\ge0$。

加上单点修改，上线段树维护区间最小前缀和即可。可以用求最大子段和中的方法维护，也可以直接维护前缀和。这里采用后者，单点修改转变为前缀和上区间修改。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+10;
const int INF=1e9;
int n,q;
string s;
int a[N];
struct Node{
    int l,r;
    int dat,laz;
};
struct Segtr{
    Node tr[4*N];
    void pushup(int p){
        tr[p].dat=min(tr[2*p].dat,tr[2*p+1].dat);
    }
    void pushdown(int p){
        if(tr[p].laz){
            tr[2*p].dat+=tr[p].laz;
            tr[2*p].laz+=tr[p].laz;
            tr[2*p+1].dat+=tr[p].laz;
            tr[2*p+1].laz+=tr[p].laz;
            tr[p].laz=0;
        }
    }
    void build(int p,int l,int r){
        tr[p].l=l,tr[p].r=r;
        if(l==r){
            tr[p].dat=a[l];
            return ;
        }
        int mid=(l+r)/2;
        build(2*p,l,mid);
        build(2*p+1,mid+1,r);
        pushup(p);
    }
    void update(int p,int l,int r,int k){
        if(l<=tr[p].l&&tr[p].r<=r){
            tr[p].dat+=k;
            tr[p].laz+=k;
            return ; 
        }
        pushdown(p);
        int mid=(tr[p].l+tr[p].r)/2;
        if(l<=mid) update(2*p,l,r,k);
        if(r>mid) update(2*p+1,l,r,k);
        pushup(p);
    }
    int query(int p,int l,int r){
        if(l<=tr[p].l&&tr[p].r<=r){
            return tr[p].dat;
        }
        int val=INF,mid=(tr[p].l+tr[p].r)/2;
        pushdown(p);
        if(l<=mid) val=min(val,query(2*p,l,r));
        if(r>mid) val=min(val,query(2*p+1,l,r));
        return val;
    }
}seg;
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n>>s>>q;
    s=' '+s;
    for(int i=1;i<=n;i++){
        if(s[i]=='A') a[i]=1;
        else a[i]=-1;
        a[i]=a[i-1]+a[i];
    }
    seg.build(1,1,n);
    for(int i=1;i<=q;i++){
        int op;
        cin>>op;
        if(op==1){
            int x,res;
            char c;
            cin>>x>>c;
            res=seg.query(1,x,x)-(x>1?seg.query(1,x-1,x-1):0);
            if(res==-1&&c=='A') seg.update(1,x,n,2);
            else if(res==1&&c=='B') seg.update(1,x,n,-2);
        }else{
            int l,r,res;
            cin>>l>>r;
            res=seg.query(1,l,r)-(l>1?seg.query(1,l-1,l-1):0);
            if(res>=0) cout<<"Yes\n";
            else cout<<"No\n";
        }
    }
    return 0;
}
```

---

### 题解 22：题解：AT_abc473_f

- 作者：xuziheng0905（UID 792318）
- 发布时间：2026-08-29 21:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1ksgxjq1

## ABC473F A/AB Insertion 题解

原题链接：[洛谷](https://www.luogu.com.cn/problem/AT_abc473_f)、[AtCoder](https://atcoder.jp/contests/abc473/tasks/abc473_f)

### 题意简述

给定一个长度为 $N$ 且仅包含 `A` 和 `B` 的字符串 $S$，下标从 $1$ 开始。

需要处理 $Q$ 个操作，操作有两种：

- `1 i c`：将 $S_i$ 改为字符 $c$；
- `2 l r`：判断能否通过下列操作得到 $S$ 的 $l \sim r$ 的连续子串 $T$：  
  从空串开始，可以执行任意次指令，每次可以在现在字符串的任意位置插入 `A` 或 `AB`，可以不执行。

### 解题思路

::::info[基本转换]
先考虑如何快速得到操作 $2$ 的结果。

我们发现，`A` 可以随便插入，但是插入 `B` 则一定会有一个 `A` 在它前面。

因此，考虑维护 $T$ 中 `A` 与 `B` 的前缀数量数组 $sumA$ 与 $sumB$，对于任意下标 $i\ (1 \le i \le r - l + 1)$，如果 $sumA_i < sumB_i$，则无构造方案，反之有解。

进一步的，可以直接令 `A` 的权值为 $1$，`B` 的权值为 $-1$，维护前缀和数组 $sum$，这样只需要判断 $sum_i < 0$ 即可。
::::

::::info[快速判断]
但是，转换过后还是无法快速判断，仍然需要遍历 $T$。

这时候，就需要第二层转换了！

我们发现，上文的 $sum_i < 0$ 如果放到整个字符串 $S$ 中，就等价于 $sum_i - sum_{l - 1} < 0\ (l \le i \le r)$。

移项得 $sum_i < sum_{l - 1}\ (l \le i \le r)$，而这又等价于 $\min\limits_{1 \le i \le r}\{sum_i\} < sum_{l - 1}$。

因此，只需要维护前缀和数组的区间和与区间最小值即可，而这可以使用线段树轻松实现。
::::

::::info[剩下部分]
那么，就只剩下操作 $1$ 了。

操作 $1$ 就是将 $S_i$ 的权值加上或减去 $2$，而对应地 $sum_j\ (i \le j \le n)$ 也要同步更新。

这一部分使用线段树实现区间加即可。
::::

::::success[具体实现]
```cpp
#include <bits/stdc++.h>
using namespace std;

// 线段树，不会写往下翻
namespace tree { ... }
/*
简要介绍：
build(l,r,a): 基于 a[l] 到 a[r] 建树
add(l,r,v): 为区间 [l,r] 加上 v
qsum(l,r): 查询区间和
qmin(l,r): 查询区间最值
（好现在你一定可以自己写了，对吧）
*/

int n,m,t,x,y,op,a[500010],s[500010];
string st;
char ch;
int main(){
	cin>>n>>st>>m;
	tree::SegmentTree<int> tr(n+5);
	for (int i=1;i<=n;i++) a[i]=(st[i-1]<66?1:-1);
	for (int i=1;i<=n;i++) s[i]=s[i-1]+a[i];
	tr.build(1,n,s);
	while (m--){
		scanf("%d%d",&op,&x);
		if (op<2){
			cin>>ch;
			t=(ch<66?1:-1);
			tr.add(x,n,t-a[x]);
			a[x]=t;
		}
		else{
			scanf("%d",&y);
			if (x>1) puts(tr.qmin(x,y)<tr.qsum(x-1,x-1)?"No":"Yes");
			  else puts(tr.qmin(x,y)<0?"No":"Yes");
		}
	}
	return 0;
}
```

如果你认为自己的线段树能力很差，可以看看下文，不然还是建议自己写喵。

:::warning[SegmentTree]
这个普通线段树模板支持区间加、区间乘、区间和与区间最值，当然本题用不到区间乘，可以忽略喵。

~~（如果你发现有问题，欢迎指出并嘲讽喵）~~

```cpp
namespace tree {
	/*
	删去了一部分安全断言，反正也不用喵。
  但是写的有点丑喵...
	*/
	template<typename _Tp> inline _Tp __max(
		const _Tp &x, const _Tp &y) { return x > y ? x : y; }
	template<typename _Tp> inline _Tp __min(
		const _Tp &x, const _Tp &y) { return x < y ? x : y; }
	
	template <typename _Tp>
	class SegmentTree {
	private:
		/* the tree node */
		struct node {
			/* segment */
			int l, r;
			/* query values */
			_Tp _sum, _max, _min;
			/* lazy tags */
			_Tp _add, _mul;
			node() : l(0), r(0),
				_sum(_Tp()), _max(_Tp()), _min(_Tp()),
				_add(_Tp()), _mul(_Tp(1)) { }
		};

		/* the sequence */
		int _size_;  // size
		node *_a_ = nullptr;  // sequence

		_Tp _Tp_MAX = numeric_limits<_Tp>::max();
		_Tp _Tp_MIN = numeric_limits<_Tp>::min();

		/* the functions of update lazy tags */
		inline void push_up(int rt) {
			/* son's tags and values to father's */
			_a_[rt]._sum = _a_[rt << 1]._sum + _a_[rt << 1 | 1]._sum;
			_a_[rt]._max = __max(_a_[rt << 1]._max, _a_[rt << 1 | 1]._max);
			_a_[rt]._min = __min(_a_[rt << 1]._min, _a_[rt << 1 | 1]._min);
		}
		inline void push_down(int rt) {
			/* father's tags and values to sons' */
			int ls = rt << 1;
			int rs = ls | 1;
			if (_a_[rt]._mul != _Tp(1)) {
				_a_[ls]._mul *=  _a_[rt]._mul;
				_a_[ls]._add *= _a_[rt]._mul;
				_a_[ls]._max *= _a_[rt]._mul;
				_a_[ls]._min *= _a_[rt]._mul;
				_a_[ls]._sum *= _a_[rt]._mul;
				if (_a_[ls]._max < _a_[ls]._min) swap(_a_[ls]._max, _a_[ls]._min);
				_a_[rs]._mul *= _a_[rt]._mul;
				_a_[rs]._add *= _a_[rt]._mul;
				_a_[rs]._max *= _a_[rt]._mul;
				_a_[rs]._min *= _a_[rt]._mul;
				_a_[rs]._sum *= _a_[rt]._mul;
				if (_a_[rs]._max < _a_[rs]._min) swap(_a_[rs]._max, _a_[rs]._min);
				_a_[rt]._mul = 1;
			}
			if (_a_[rt]._add != _Tp()) {
				_a_[ls]._add += _a_[rt]._add;
				_a_[ls]._max += _a_[rt]._add;
				_a_[ls]._min += _a_[rt]._add;
				_a_[ls]._sum += _a_[rt]._add *
					(_a_[ls].r - _a_[ls].l + 1);
				_a_[rs]._add += _a_[rt]._add;
				_a_[rs]._max += _a_[rt]._add;
				_a_[rs]._min += _a_[rt]._add;
				_a_[rs]._sum += _a_[rt]._add *
					(_a_[rs].r - _a_[rs].l + 1);
				_a_[rt]._add = 0;
			}
		}
		
		/* the functions of update the sequence */
		void __build(int rt, int l, int r, const _Tp *v) {
			/* init the segment tree */
			_a_[rt].l = l;
			_a_[rt].r = r;
			if (l == r) {
				_a_[rt]._sum = v[l];
				_a_[rt]._max = v[l];
				_a_[rt]._min = v[l];
				return;
			}
			int mid = (l + r) >> 1;
			__build(rt << 1, l, mid, v);
			__build(rt << 1 | 1, mid + 1, r, v);
			push_up(rt);
		}
		
		inline void __add(int rt, int l, int r, _Tp v) {
			/* add value */
			if (l <= _a_[rt].l && _a_[rt].r <= r) {
				_a_[rt]._add += v;
				_a_[rt]._max += v;
				_a_[rt]._min += v;
				_a_[rt]._sum += v * (_a_[rt].r - _a_[rt].l + 1);
				return;
			}
			int mid = (_a_[rt].l + _a_[rt].r) >> 1;
			push_down(rt);
			if (l <= mid) __add(rt << 1, l, r, v);
			if (r > mid) __add(rt << 1 | 1, l, r, v);
			push_up(rt);
		}
		inline void __mul(int rt, int l, int r, _Tp v) {
			/* mul value */
			if (l <= _a_[rt].l && _a_[rt].r <= r) {
				_a_[rt]._mul = _a_[rt]._mul * v;
				_a_[rt]._add = _a_[rt]._add * v;
				_a_[rt]._sum = _a_[rt]._sum * v;
				_a_[rt]._min = _a_[rt]._min * v;
				_a_[rt]._max = _a_[rt]._max * v;
				if (_a_[rt]._max < _a_[rt]._min) swap(_a_[rt]._max, _a_[rt]._min);
				return;
			}
			push_down(rt);
			int mid = (_a_[rt].l + _a_[rt].r) >> 1;
			if (l <= mid) __mul(rt << 1, l, r, v);
			if (r > mid) __mul(rt << 1 | 1, l, r, v);
			push_up(rt);
		}
		
		inline _Tp __qsum(int rt, int l, int r) {
			/* query sum */
			if (l <= _a_[rt].l && _a_[rt].r <= r) return _a_[rt]._sum;
			int mid = (_a_[rt].l + _a_[rt].r) >> 1;
			_Tp ans = _Tp();
			push_down(rt);
			if (l <= mid) ans += __qsum(rt << 1, l, r);
			if (r > mid) ans += __qsum(rt << 1 | 1, l, r);
			return ans;
		}
		inline _Tp __qmax(int rt, int l, int r) {
			/* query max */
			if (l <= _a_[rt].l && _a_[rt].r <= r) return _a_[rt]._max;
			int mid = (_a_[rt].l + _a_[rt].r) >> 1;
			push_down(rt);
			_Tp ans = _Tp_MIN;
			if (l <= mid) ans = __max(ans, __qmax(rt << 1, l, r));
			if (r > mid) ans = __max(ans, __qmax(rt << 1 | 1, l, r));
			return ans;
		}
		inline _Tp __qmin(int rt, int l, int r) {
			/* query min */
			if (l <= _a_[rt].l && _a_[rt].r <= r) return _a_[rt]._min;
			int mid = (_a_[rt].l + _a_[rt].r) >> 1;
			push_down(rt);
			_Tp ans = _Tp_MAX;
			if (l <= mid) ans = __min(ans, __qmin(rt << 1, l, r));
			if (r > mid) ans = __min(ans, __qmin(rt << 1 | 1, l, r));
			return ans;
		}
	public:
		SegmentTree(int size) : _size_(size) {
			_a_ = new node[_size_ * 4 + 1];
		}
		~SegmentTree() {
			delete[] _a_;
		}
		SegmentTree(const SegmentTree&) = delete;
		SegmentTree& operator=(const SegmentTree&) = delete;
		
		void build(int l, int r, const _Tp *v) {
			__build(1, l, r, v);
		}
		void build(int l, int r, const std::vector<_Tp> &v) {
			__build(1, l, r, v.data());
		}
		
		inline void add(int l, int r, _Tp v) {
			if (v == _Tp()) return;
			__add(1, l, r, v);
		}
		inline void mul(int l, int r, _Tp v) {
			if (v == _Tp(1)) return;
			__mul(1, l, r, v);
		}
		
		inline _Tp qsum(int l, int r) {
			return __qsum(1, l, r);
		}
		inline _Tp qmax(int l, int r) {
			return __qmax(1, l, r);
		}
		inline _Tp qmin(int l, int r) {
			return __qmin(1, l, r);
		}
	};
}
```
:::
::::

### 题外话

我的 D 调了一个小时，尝试了各种 IO 加速，最后发现 dfs 没加剪枝……

~~管理员大大求过喵！~~

---

### 题解 23：【线段树、括号序列】ABC473F

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-08-30 09:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/19erwufm

# 【线段树、括号序列】ABC473F

## 题意

给定一个长度为 $n$、只含 `A`、`B` 的字符串 $S$，处理 $q$ 次操作：

- `1 i c`：把 $S_i$ 改成字符 $c$。
- `2 l r`：判断子串 $T = S[l..r]$ 能否由空串出发，反复执行「任意位置插入一个 `A`」或「任意位置插入一个 `AB`」（次数任意、顺序任意）得到。能则输出 `Yes`，否则输出 `No`。

## 思路

先盯着操作本身看。我们每次能插入的是 `A` 或 `AB`：

- 单独插入一个 `A`：它不需要和任何东西配对，就像一个**没有匹配的左括号** `(`。
- 插入一个 `AB`：一个 `A` 配一个 `B`，就像一对**匹配的括号** `()`。

所以这道题本质上是在问：这个字符串能不能看成由若干个 `(` 和若干个 `()` 拼插而成。

那为什么 `AB` 可以拆开来、不要求相邻呢？因为操作是任意位置插入，后续的插入完全可以把别的字符插进这个 `AB` 的中间，所以最终字符串里，一个 `AB` 的 `A` 和 `B` 未必相邻。

真正不变的只有一件事：对于可以从空串构造出的串，`A` 一定出现在它所配对的 `B` 之前，并且对于每个前缀 `A` 的数量不少于 `B` 的数量，这正好就是合法括号序列问题中我们常用的判定方式。

于是对于询问 $2$，能否由空串构造就转化成了**判断从左往右扫一遍 $[l, r]$，任意前缀中 `A` 的数量都不少于 `B` 的数量。**

:::info[充要条件证明]
必要性显而易见：按照给定的操作从空序列构造，任何一个前缀中 `B` 都不能比 `A` 多。

充分性同样成立：从左到右贪心地把每个 `B` 匹配到前面最近的未匹配 `A`，匹配成对的看成 `AB`，剩下没被匹配的 `A` 看成单独的 `A`，就得到了一组合法的构造。反过来，任何合法构造读出来的字符串，其每个前缀必然满足这个条件。
:::

下面就可以做了，对于括号序列问题，我们套路地把 `A` 记成 $+1$，`B` 记成 $-1$，设前缀和

$$
pre_i = (S[1..i] 中 A 的数量) - (S[1..i] 中 B 的数量)
$$

那么子串 $S[l..r]$ 可构造，当且仅当对任意 $k \in [l,r]$ 都有

$$
pre_k - pre_{l-1} \ge 0
$$

也就是

$$
\min_{k \in [l,r]} pre_k \ge pre_{l-1}
$$

有了上面的等价条件，问题就变成了怎么快速施加操作和查询前缀和的最小值：

- 把 $S_i$ 从 `A` 改为 `B`，会令 $pre_i,pre_{i+1},\dots,pre_n$ 全部减 $2$；从 `B` 改为 `A` 则全部加 $2$。这是对后缀 $[i,n]$ 的**前缀和数组**的**区间加**。
- 取 $val_1 = pre_{l-1}$（$l=1$ 时视为 $0$），$val_2 = \min_{k\in[l,r]} pre_k$，这里需要查询**前缀和数组**的**区间的最小值**，若 $val_1 \le val_2$ 则可构造。

维护前缀和数组的区间最小值和区间加用线段树即可。

时间复杂度 $O((n+q)\log n)$，空间复杂度 $O(n)$。

## 代码

```cpp
#include <bits/stdc++.h>

#ifdef LOCAL_DEBUG
    #define dbg(x) (cout << #x <<  " = " << x << endl)
#else
    #define dbg(x)
#endif

#define x first
#define y second

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;
typedef pair<double, double> PDD;

const int N = 5e5 + 10;
const int INF = 1e9;

struct SegmentTree {
    #define ls (k << 1)
    #define rs (k << 1 | 1)

    int mn[4 * N], add_tag[4 * N];

    void pushup(int k) {
        mn[k] = min(mn[ls], mn[rs]);
    }

    void pushdown(int l, int r, int k) {
        int mid = (l + r) / 2;
        mn[ls] += add_tag[k];
        mn[rs] += add_tag[k];
        add_tag[ls] += add_tag[k];
        add_tag[rs] += add_tag[k];
        add_tag[k] = 0;
    }

    void build(int l, int r, int k, int a[]) {
        if (l == r) {
            mn[k] = a[l];
            return;
        }

        int mid = (l + r) / 2;
        build(l, mid, ls, a);
        build(mid + 1, r, rs, a);
        pushup(k);
    }
    
    void init(int n, int a[]) {
        build(1, n, 1, a);
    }

    void modify(int l, int r, int k, int ql, int qr, int val) {
        if (ql <= l && r <= qr) {
            mn[k] += val;
            add_tag[k] += val;
            return;
        }

        pushdown(l, r, k);
        int mid = (l + r) / 2;
        if (ql <= mid) {
            modify(l, mid, ls, ql, qr, val);
        }
        if (qr > mid) {
            modify(mid + 1, r, rs, ql, qr, val);
        }
        pushup(k);
    }

    int query(int l, int r, int k, int ql, int qr) {
        if (ql <= l && r <= qr) {
            return mn[k];
        }

        pushdown(l, r, k);
        int mid = (l + r) / 2;
        int res = INF;
        if (ql <= mid) {
            res = query(l, mid, ls, ql, qr);
        }
        if (qr > mid) {
            res = min(res, query(mid + 1, r, rs, ql, qr));
        }
        pushup(k);
        return res;
    }
};

SegmentTree tr;
string t;
int sum[N], n, q;

void solve() {
    cin >> n >> t >> q;
    t = " " + t;
    for (int i = 1; i <= n; i++) {
        sum[i] = sum[i - 1] + (t[i] == 'A' ? 1 : -1);
    }

    tr.init(n, sum);
    while (q--) {
        int op, l, r, i;
        string c;
        cin >> op;
        if (op == 1) {
            cin >> i >> c;
            if (t[i] != c[0]) {
                if (t[i] == 'A') {
                    t[i] = 'B';
                    tr.modify(1, n, 1, i, n, -2);
                } else {
                    t[i] = 'A';
                    tr.modify(1, n, 1, i, n, 2);
                }
            }
        } else {
            cin >> l >> r;
            int val1 = 0, val2 = 0;
            if (l > 1) {
                val1 = tr.query(1, n, 1, l - 1, l - 1);
            }
            val2 = tr.query(1, n, 1, l, r);
            if (val1 <= val2) {
                cout << "Yes\n";
            } else {
                cout << "No\n";
            }
        }
    }
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);
    
    int T = 1;
    // cin >> T;
    while (T--) {
        solve();
    }
    
    return 0;
}
```

---

### 题解 24：AT_abc473_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-08-30 17:09
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ts55eilm

线段树是个好东西。线段树是个好东西。。线段树是个好东西。。。线段树是个好东西！！！

---

首先转化题意，我们发现，对于一个合法的字符串，在任何前缀中，**`A` 的数量一定不小于 `B`**。这个和合法括号序列的判定很像诶！只是说不需要判断总数相等罢了。

单点修改，区间查询，嗯，可以考虑线段树了。线段树按理来说只需要维护当前区间的前缀 $\min$ 值，唔，但是不行，这样你在合并左右区间的时候就会原地爆炸了，因为你没法合并右区间（需要加上左区间的 $sum$ 和）。所以还需要维护一个当前区间的 $sum$ 和。

这样查询的时候也好做了，不过需要跨越左右两个子区间的时候还是得合并一下数值，~~不然你会像我一样喜提罚时~~。

修改是简单的，因为单点修改，所以直接深入叶子改掉值就行了。

嗯，讲完了，如果还是没听懂的话，可以看一下这个概括喵：

1. 节点内存放什么内容？
    - 当前区间的 $\min$ 以及当前区间的 $sum$。
2. 叶节点如何初始化？
    - 都是自身数值，是 `A` 则记作 $1$，是 `B` 则记作 $-1$（问我为什么？回去复习一下合法括号序列的判定吧）。
3. 左右节点如何合并
    - $min = \min(min_l , min_r + sum_l)$；
    - $sum = sum_l + sum_r$。

好了，看到这里相信你已经会做了，这道题确实也不难，主要注意一下细节就好了喵！

::::success[code && [submission](https://atcoder.jp/contests/abc473/submissions/78803134)]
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
const int N = 5e5+5;
struct SegTree{int mn,sum;}tr[N<<2];
int n,Q;
string s;
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
SegTree operator + (const SegTree &A , const SegTree &B){
    SegTree C={0,0};
    C.mn=min(A.mn,B.mn+A.sum);
    C.sum=A.sum+B.sum;
    return C;
}
int ls(int u){return (u<<1);}
int rs(int u){return (u<<1|1);}
void push_up(int u){
    tr[u]=tr[ls(u)]+tr[rs(u)];
}
void build(int u,int l,int r){
    if(l==r){
        if(s[l]=='A')tr[u]={1,1};
        else tr[u]={-1,-1};
        return;
    }
    int mid=(l+r)>>1;
    build(ls(u),l,mid);build(rs(u),mid+1,r);
    push_up(u);return;
}
void change(int u,int l,int r,int pos,int k){
    if(l==r&&l==pos){
        tr[u]={k,k};return;
    }
    int mid=(l+r)>>1;
    if(pos<=mid)change(ls(u),l,mid,pos,k);
    else change(rs(u),mid+1,r,pos,k);
    push_up(u);return;
}
SegTree ask(int u,int l,int r,int L,int R){
    if(L<=l&&r<=R)return tr[u];
    int mid=(l+r)>>1;
    if(R<=mid)return ask(ls(u),l,mid,L,R);
    if(L>mid)return ask(rs(u),mid+1,r,L,R);
    return ask(ls(u),l,mid,L,R)+ask(rs(u),mid+1,r,L,R);
}
int main(){
    n=read();
    cin>>s;s=" "+s;
    build(1,1,n);
    Q=read();
    while(Q--){
        int opt=read();
        if(opt==1){
            int pos=read();
            char c;cin>>c;
            int k=(c=='A'?1:-1);
            change(1,1,n,pos,k);
        }else{
            int l=read(),r=read();
            int res=ask(1,1,n,l,r).mn;
            if(res>=0)cout<<"Yes\n";
            else cout<<"No\n";
        }
    }
    return 0;
}
/*

因为 A 可以随意插入所以主要考察 B 的情况对吧
毕竟这个 AB 也不一定是连在一起的
也可能出现在 AB 中间插入 AB 变成 AABB 的情况
首先第一个字符肯定不能是 B
感觉就是对于任何前缀，A 的数量都不能小于 B 的数量吧
其他倒是没什么啊好像
如果 A 的数量在任何位置都不小于 B 的数量一定能构造吧
那是不是就变成类似那个括号的题了
把 A 看作 1，B 看作 -1
就是要求所有前缀都 >=0 嘛
然后对于当前这个区间，去做维护，我认为是线段树
等一下我拿下 J26 那个东西
1. 节点内存放什么内容
    当前区间的 min 以及当前区间的 sum
2. 叶节点如何初始化
    都是自身
3. 左右节点如何合并
    min = min ( min_l , sum_l + min_r )
    sum = sum_l + sum_r
好了做完了 开写吧

*/
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

