# AT_arc227_b [ARC227B] Know Your Place

- 难度：提高+/省选−（difficulty=4）
- 标签：平衡树, 树状数组, 栈
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc227_b

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1, A_2, \ldots, A_N)$。

请判断是否存在一个序列 $B=(B_1, B_2, \ldots, B_N)$，使得 $B$ 是 $A$ 的一个排列，并且对于每一个 $i=1,2,\ldots,N$，都满足以下条件：

- $B_i$ 等于满足 $1 \le j < i$ 且 $B_j < B_i$ 的整数 $j$ 的个数。

如果存在满足条件的 $B$，请构造出这样一个序列。

## 输入格式

输入从标准输入获得，格式如下：

> $N$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

如果不存在满足条件的序列 $B$，输出 `No`。

如果存在，输出 `Yes`，并在同一行输出一个满足条件的序列 $B$：

> Yes $B_1$ $B_2$ $\ldots$ $B_N$

如果存在多个满足条件的序列，只需输出其中一个。

## 样例

### 样例输入 #1

```text
4
3 0 1 0
```

### 样例输出 #1

```text
Yes
0 1 0 3
```

### 样例输入 #2

```text
3
0 2 2
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
7
4 1 6 0 4 3 1
```

### 样例输出 #3

```text
Yes
0 1 1 3 4 4 6
```

## 提示

### 样例解释 1

输出的序列是 $A$ 的一个排列。对于 $i=1,2,3,4$，$B_i$ 左侧比 $B_i$ 小的元素个数分别为 $0, 1, 0, 3$，分别等于 $B_i$。

### 样例解释 2

因为只有一个元素小于值 $2$，所以不存在任何满足条件的排列。

### 样例解释 3

输出的序列是 $A$ 的一个排列。对于 $i=1,2,\ldots,7$，$B_i$ 左侧比 $B_i$ 小的元素个数分别为 $0, 1, 1, 3, 4, 4, 6$，分别等于 $B_i$。

### 数据范围

- $1 \le N \le 5 \times 10^5$
- $0 \le A_i < N$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：dsu： AT_arc227_b [ARC227B] Know Your Place

- 作者：Grammar_hbw（UID 856004）
- 发布时间：2026-08-16 22:32
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ntq33k3t

~~写 dsu 题解，让 fish_love_dsu 没有 dsu 题解可写。~~

题目要求构造已知数列的一个排列 $p$ 使得第 $i$ 个位置之前比 $i$ 小的数恰好 $p_i$ 个。

先桶排。从大往小填数，这样没填的数都比当前数小。当前数为 $x$，则其应该填在第 $x$ 个空位置上。

注意到，把第一个 $x$ 填在 $(x+1)$ 后最近的空位，之后不断向后找最近的空位，就是正确答案。找不到空位就是无解。因为在填 $x$ 前填的都是比 $x$ 大的数，根据这种方案，前 $x$ 个位置都没有填，这样可以不断找到第 $(x+1)$ 个空位。用 dsu 实现可以做到 $O(n\alpha (n))$。

:::info[Code Time]
```
#include <bits/stdc++.h>
#define no do{cout<<"No\n";return 0;}while(0)
using namespace std;
const int N=500007;
int a[N],c[N],x[N];
struct dsu{
	int p[N],a[N],sz[N];
	void init(int n){
		for(int i=1;i<=n;i++) p[i]=i;
		for(int i=1;i<=n;i++) sz[i]=1;
		for(int i=1;i<=n;i++) a[i]=i;
	}
	int find(int x){return (x==p[x])?x:(p[x]=find(p[x]));}
	void merge(int u,int v){
		int x=find(u),y=find(v);
		if(x==y) return;
		if(sz[x]>sz[y]) swap(x,y);
		sz[y]+=sz[x],p[x]=y,a[y]=max(a[y],a[x]);
	}
	int nxt(int x){return a[find(x)];}
} hbw;
int main(){
	cin.tie(0)->sync_with_stdio(0);
	int n;
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i],c[a[i]]++;
	hbw.init(n+1);
	for(int i=n-1;~i;i--){
		int u=hbw.nxt(i+1);
		while(c[i]){
			if(u==n+1) no;
			x[u]=i;
			hbw.merge(u,u+1);
			u=hbw.nxt(u);
			c[i]--;
		}
	}
	cout<<"Yes\n";
	for(int i=1;i<=n;i++) cout<<x[i]<<" \n"[i==n];
	return 0;
}
```
:::

---

### 题解 2：题解：AT_arc227_b [ARC227B] Know Your Place

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-20 10:51
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/byobmqlc

## Solution

提供一个 $O(n)$ 做法。

首先注意到 $0$ 随便填，因为没有数比它小。

假设存在多个 $1$，第一个 $1$ 填好之后（满足左边只有一个 $0$），如果不增加 $0$，那么 $1$ 也可以随便填。

假设存在多个 $2$，第一个 $2$ 填好之后，如果不增加 $0$ 和 $1$，那么 $2$ 也可以随便填。

以此类推，那么每个数第一次出现是最重要的，如果前面比它小的数不够，就用“可以随便填”的数补上。

“可以随便填”的数需要倒序填，因为填了小数之后，大的数就不再是“可以随便填”的数。

所以用栈维护“可以随便填”的数即可，可以做到 $O(n)$。

栈里没东西补位了就是无解。

[**Code By CommandSR (uid 844860)**](https://atcoder.jp/contests/arc227/submissions/78537364)

---

### 题解 3：题解：AT_arc227_b [ARC227B] Know Your Place

- 作者：AC_love（UID 186472）
- 发布时间：2026-08-20 06:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/drjowu8w

怎么题解区只有带 $\log$ 的做法，这里提供一个场上两分钟想到的线性做法：

不妨直接从第一个位置开始按顺序考虑每个位置该放什么。

对于每个位置而言，如果没有任何数是合法的，说明无解；如果只有一个数是合法的，那么只能放这个数；如果有多个数是合法的，显然我们应该放最大的数，原因是：如果你先放小的数，而把大的数放在后面，有可能使大数变成非法的。

最朴素的做法是把 $A$ 里面的所有数排序，遍历位置过程中依次扔进优先队列里。

一个更聪明的做法是：先把 $A$ 的所有数扔进桶里，遍历过程中把桶里的数塞到一个栈里，这样这个栈一定是单调的。我们每次从栈顶取一个数扔到 $B$ 后面即可。

感觉这个做法确实比其他做法好写很多。

[code](https://atcoder.jp/contests/arc227/submissions/78464552)

---

### 题解 4：题解：AT_arc227_b [ARC227B] Know Your Place

- 作者：ssy666666（UID 1305759）
- 发布时间：2026-08-19 16:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uj011dqe

树状数组做法。

先对数组排一个序，然后考虑反着做。操作的意义就相当于在数组中，找第一个位置，使得其前面有 $A_i$ 个位置为空。这是经典树状数组，套一个倍增即可，时间复杂度 $O(n \log n)$。

## AC Code

```cpp
#include<bits/stdc++.h>
#define lowbit(x) (x & (-x))
using namespace std ;
const int MAXN = 5e5 + 7 ;
int a[MAXN] ;
int n ;
struct BIT {
	int tr[MAXN] ;
	
	void add(int u , int val) {
		while (u <= n) {
			tr[u] += val ;
			u += lowbit(u) ;
		}
		
		return ;
	}
	
	int query(int u) {
		int ans = 0 ;
		while (u > 0) {
			ans += tr[u] ;
			u -= lowbit(u) ;
		}
		return ans ;
	}
	
	int getpos(int val) {
		int now = 0 ;
		int cnt = 0 ;
		for (int i = (1 << (__lg(n))) ; i > 0 ; i /= 2) {
			int nxt = now + i ;
			if (nxt > n)	continue ;
			if (cnt + tr[nxt] <= val) {
				now = nxt ;
				cnt += tr[nxt] ;
			}
		}
		
		return now ;
	}
}o;

int ans[MAXN] ;
signed main()
{
//	freopen("" , "r" , stdin) ;
//	freopen("" , "w" , stdout) ;

	ios::sync_with_stdio(0) ;
	cin.tie(0) ;
	cout.tie(0) ;
	
	cin >> n ;
	for (int i = 1 ; i <= n ; i ++) {
		cin >> a[i] ;
	}
	
	sort (a + 1 , a + 1 + n) ;
	
	for (int i = 1 ; i <= n ; i ++) {
		o.add(i , 1) ;
	}
	
	for (int i = n ; i >= 1 ; i --) {
		if (o.query(n) <= a[i]) {
			cout << "No" ;
			return 0 ;
		}
		
		int dir = o.getpos(a[i]) + 1 ;
		ans[dir] = a[i] ;
		o.add(dir , -1) ;
	}
	
	cout << "Yes\n" ;
	for (int i = 1 ; i <= n ; i ++) {
		cout << ans[i] << " " ;
	}
	
	return 0 ;
}

```

---

### 题解 5：AtCoder-arc227_b Know Your Place 题解

- 作者：ReLU（UID 922019）
- 发布时间：2026-08-19 13:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jz1rm0zp

## Solution
从小到大枚举值 $a$ 并将所有等于 $a$ 的数插入序列。初始时序列为空。

设当前 $a$ 出现了 $c$ 次。由于此时序列全部 $<a$，我们一定会在第 $a$ 位后插入 $c$ 个 $a$。如果长度不够则一定无解。

模拟上述过程，并用 FHQ Treap 维护即可。
## Code
```cpp
#include <bits/stdc++.h>
#define rep(i,a,b) for(int i(a);i<b;++i)
#define ls(p) t[p].ls
#define rs(p) t[p].rs
using namespace std;
const int N=5e5+5;
int a[N],ans[N],rt,n,m,j,len,l,r;
struct Node{int ls,rs,pri,sz,ch;}t[N];
inline int nwnode(int c){
    return t[++m]={0,0,rand(),1,c},m;
}
inline void pushup(int p){
    t[p].sz=t[ls(p)].sz+t[rs(p)].sz+1;
}
void dfs(int p){
    if(ls(p)) dfs(ls(p));
    cout<<t[p].ch<<' ';
    if(rs(p)) dfs(rs(p));
}
void split(int p,int x,int &l,int &r){
    if(!p) return l=r=0,void();
    if(t[ls(p)].sz+1<=x) l=p,split(rs(p),x-t[ls(p)].sz-1,rs(p),r);
    else r=p,split(ls(p),x,l,ls(p));
    pushup(p);
}
int merge(int l,int r){
    if(!l||!r) return l|r;
    if(t[l].pri<t[r].pri) return rs(l)=merge(rs(l),r),pushup(l),l;
    else return ls(r)=merge(l,ls(r)),pushup(r),r;
}
signed main(){
    cin.tie(0)->sync_with_stdio(0);
    cin>>n;
    rep(i,0,n) cin>>a[i];
    sort(a,a+n);
    a[n++]=N;
    rep(i,1,n){
        if(a[i]^a[j]){
            // 值为a[j]出现了i-j次
            if(len<a[j]) return cout<<"No",0;
            int l,r;
            split(rt,a[j],l,r);
            rep(_,0,i-j) l=merge(l,nwnode(a[j]));
            rt=merge(l,r);
            len+=i-j;
            j=i;
        }
    }
    cout<<"Yes\n";
    dfs(rt);
    return 0;
}
```

---

### 题解 6：题解：AT_arc227_b [ARC227B] Know Your Place

- 作者：ZhangShao111（UID 2082156）
- 发布时间：2026-08-20 10:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/40pa82aj

# [Know Your Place](https://atcoder.jp/contests/arc227/tasks/arc227_b)

## Problem Statement

给定一个长度为 $N$ 的非负整数序列 $A=(A_1,A_2,\dots,A_N)$。

判断是否存在一个序列 $B=(B_1,B_2,\dots,B_N)$ 由 $A$ 重新排序得到，且满足 $\forall 1 \le i \le N,B_i=\sum_{j=1}^{i-1} [B_j<B_i]$，其中 $[B_j<B_i]$ 为判断函数，即

$$
[B_j<B_i]=\begin{cases}
1,&B_j<B_i \\
0,&B_j \ge B_i
\end{cases}
$$

若有，则构造之。

## Constraints

- $1 \le N \le 5 \times 10^5$
- $0 \le A_i \le N$
- 所有输入都是整数。

## Input

第一行一个整数 $N$。第二行 $N$ 个整数表示序列 $A$。

## Output

如果不存在合法序列 $B$，输出一行 `No`；否则第一行输出 `Yes`，第二行输出一个合法的序列 $B$。

# Solution

考虑从 $1$ 到 $N$ 构造 $B$。到第 $i$ 位时，若 $B_i=x$ 与 $B_i=y$ 合法且 $x<y$，那么因为 $y$ 不会增加比 $x$ 小的个数，所以数字越小，自由度更高。

所以，若有多个数字满足 $B_i=x$ 合法，那么取最大的 $x$ 最优。

快速找到最大合法答案可以考虑用线段树维护 $d_x=x-\sum_{j=1}^{i-1} [B_j<x]$ 的最小值。查询时，二分值域，并查询 $x$ 到 $N-1$ 区间内是否有 $d=0$，找到最大的 $x$ 并令其为 $B_i$。更改时，将区间 $x+1$ 到 $N-1$ 减一。如果这是剩余数中最后一个 $x$，那么将线段树上 $x$ 的位置单点修改为极大值，这样下次就不可能查询到 $x$。若有一次查询不到 $d=0$，那么即无合法答案。

每次二分时要在线段树上查询，所以总时间复杂度是 $O(n \log^2 n)$。

# Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn=5e5+5;
int n;
int a[maxn],cnt[maxn],d[maxn*4],b[maxn*4];
vector<int> ans;
void build(int p,int s,int t){
	if(s==t){
		if(cnt[s]){
			d[p]=s;
		}else{
			d[p]=1e9;
		}
		return;
	}
	int mid=(s+t)/2;
	build(p*2,s,mid);
	build(p*2+1,mid+1,t);
	d[p]=min(d[p*2],d[p*2+1]);
}
void psh(int p,int s,int t){
	if(s==t){
		b[p]=0;
	}
	int val=b[p];
	b[p]=0;
	if(!val){
		return;
	}
	b[p*2]+=val,b[p*2+1]+=val,d[p*2]+=val,d[p*2+1]+=val;
}
void upd(int p,int s,int t,int l,int r,int val){
	if(l<=s&&t<=r){
		d[p]+=val,b[p]+=val;
		return;
	}
	psh(p,s,t);
	int mid=(s+t)/2;
	if(l<=mid){
		upd(p*2,s,mid,l,r,val);
	}
	if(mid<r){
		upd(p*2+1,mid+1,t,l,r,val);
	}
	d[p]=min(d[p*2],d[p*2+1]);
}
int qry(int p,int s,int t,int l,int r){
	if(l<=s&&t<=r){
		return d[p];
	}
	psh(p,s,t);
	int mid=(s+t)/2,res=1e9;
	if(l<=mid){
		res=min(res,qry(p*2,s,mid,l,r));
	}
	if(mid<r){
		res=min(res,qry(p*2+1,mid+1,t,l,r));
	}
	return res;
}
void solve(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		cnt[a[i]]++;
	}
	build(1,0,n-1);
	for(int i=1;i<=n;i++){
		int l=0,r=n-1;
		while(l<r){
			int mid=(l+r+1)/2;
			if(qry(1,0,n-1,mid,n-1)){
				r=mid-1;
			}else{
				l=mid;
			}
		}
		if(qry(1,0,n-1,0,n-1)){
			cout<<"No\n";
			return;
		}
		ans.push_back(l);
		cnt[l]--;
		if(!cnt[l]){
			upd(1,0,n-1,l,l,1e9-qry(1,0,n-1,l,l));
		}
		if(l<n-1){
			upd(1,0,n-1,l+1,n-1,-1);
		}
	}
	cout<<"Yes\n";
	for(auto i:ans){
		cout<<i<<" ";
	}
	cout<<"\n";
}
signed main(){
	solve();
	return 0;
}
```

---

### 题解 7：AT_arc227_b [ARC227B] Know Your Place 题解

- 作者：Linurve10（UID 740333）
- 发布时间：2026-08-19 20:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kqpin1t6

提供一个 $O(n)$ 做法。

我们发现，对于一个单调不增序列，插入到任何位置是对插入位置之前的答案无影响的。

于是我们按从小到大的顺序在答案序列中插入每一种数，维护一个元素递增的单调栈。设当前插入的数为 $x$，如果前面插入的数的个数小于 $x$，就从单调栈中拉一个单调不增序列出来补足 $x$，如果无法补足就无解，随后在答案序列中插入一个 $x$，其余的加入单调栈中。

每一种数都插入完之后，再把单调栈中剩余元素按单调不增顺序插入至答案序列最后即可。

排序用桶排即可做到 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+5;
int n,m;
int a[N];
int ans[N],len,mp[N];
int buc[N],tot;
stack<int> st;
signed main(){
    scanf("%lld",&n);
    for(int i=1;i<=n;i++) scanf("%lld",&a[i]),buc[a[i]]++;
    for(int i=0;i<=n;i++) while(buc[i]--) a[++tot]=i;
    int sum=0;
    for(int i=1;i<=n;i++){
        if(sum==a[i]) ans[++len]=a[i],sum++;
        else{
            while(st.size()&&sum<a[i]) ans[++len]=st.top(),st.pop(),sum++;
            if(sum<a[i]) return printf("No"),0;
            ans[++len]=a[i],sum++;
        }
        int j=i;
        while(j<n&&a[j+1]==a[i]) j++,st.push(a[i]);
        i=j;
    }
    printf("Yes\n");
    for(int i=1;i<=len;i++) printf("%lld ",ans[i]);
    while(st.size()) printf("%lld ",st.top()),st.pop();
    return 0;
}
```

---

### 题解 8：题解：AT_arc227_b [ARC227B] Know Your Place

- 作者：Fail_Void_Vanish（UID 1296826）
- 发布时间：2026-08-19 13:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eoe045sp

- 修改：时间复杂度分析错了。

又是只过一题的 ARC 啊。

:::info[怎么还有 DS 做法。]
我看到有个 HI E 队 dsa 把 $a$ 排序，对于每个 $a_i$ 放入当前序列的第 $a_i$ 与 $a_i + 1$ 元素位置之间，用 FHQ 维护，最后取出所有元素。

由于 $a$ 从小到大，因此此时必然有 $a_i$ 个比它小，因此正确。

啊无解就是放入时不足 $a_i$ 个元素。

复杂度 $\mathcal O(n \log n)$。

---

还有我看到的按照 $a$ 降序的，每次二分一个可以放入位置 $mid$，要求 $[1 ,mid - 1]$ 中小于 $mid$ 的不超过 $a_i$ 个。

假设前面放入在 $[1 ,mid - 1]$ 的还未填（空白位置）的个数为 $k$，那么空白位置一定是 $ \le a_i$ 的元素，因此若 $k \le a_i$ 则位置合法，往右边二分；$k > a_i$ 则位置不合法，往左边二分。

最终二分到的结果会被占掉，因此变成单点修改区间查询问题，BIT 维护即可，复杂度 $\mathcal O(n \log^2 n)$。

啊无解就检验所有 $a_i$，若小于它数量不足 $a_i$ 则 $a_i$ 必然无位置可填。

写这种做法的好像不怎么少啊。 /bx

:::

来发不用 DS 但是要用 STL 的！

首先可以想到，对于一个数 $x$，其可能放在哪个位置。

记录这个位置为 $p$，最好情况下 $[1 ,p - 1]$ 均小于 $x$，因此 $p = x + 1$，因此数 $x$ 的位置不小于 $x + 1$。

看着样例，想想可以按照 $p_i$ 从小到大放（其实就是从小到大放），但是从小到大放可能会不合法。

比如样例这样放为 $[0 ,0 ,1 ,3]$，在 $1$ 前面有 $2$ 个比 $1$ 小，因此不合法。

而样例输出为 $[0 ,1 ,0 ,3]$，我们发现此时可以把大的放前面，这样小的可以满足，大的自然也能满足。

于是我们可以猜想出一个算法：

- 初始有 $n$ 个二元组 $(p_i ,a_i)$。
- 按照 $p$ 或 $a$ 升序排序，遍历位置 $1 \sim n$，依次决策。
- 在 $ans_i$ 放入 $p_j \le i$ 的一个二元组（最前满足位置不能更大），这一个要求在所有 $p_j \le i$ 时有 $a_j$ 最大。
- 让所有未放入的且 $p_j \le i$ 的二元组，$p_j \gets p_j + 1$。

容易发现这样子对于当前 $i$ 和所有未放入的 $j$，均有 $p_j \ge i$，因此只要找 $p_j = i$ 即可。

考虑算法是否正确：

- 此时 $p_j = i$ 的二元组均可以放在此位置，其余不行。
- 往后放时，每次可能加入其余二元组，但是选 $a$ 最大的并不影响 $a$ 更小的（前面仍然有 $a$ 个二元组的 $a$ 元素小于其），因此正确。

先考虑无解，如果没有 $p_j = i$ 的元素那么无解。

考虑优化。

:::info[疑似可以大力 DS 维护？]

考虑用 DS 优化，我们可以抽象为分裂出 $p_j = i$ 的所有二元组，并弹出其中 $a_i$ 最大的，将剩余的集体 $p$ 增 $1$，这个可能能用平衡树做？但是我不会平衡树。

::: 

好吧这里不用 DS。

我们不妨把 $a$ 相同的分组，对于每个相同的 $a$ 放入一个 multiset 里，记为 $st_{a_i}$。

先排序，模拟上面过程。

取出是平凡的，直接删除 $st_{a_i}$ 的起始元素即可。

但是让 $p$ 加一呢？

不妨不让 $p$ 实际加一，考虑能否 lazytag，我不会。

但是剩余的这个 $st_{a_i}$（删除过后的）和 $st_{a_{i + 1}}$……好像都会被 $i + 1$ 位置考虑到。这不是 set 的合并？！

但是直接并并会 TLE，于是想到启发式合并。

启发式合并过后 $a_i$ 对应集合可能就不是 $st_{a_i}$ 了，于是我们维护一个 $fa_{a_i}$ 记录集合下标，用并查集维护即可。

合并要按照 $a$ 从大到小合并哦，重载运算符或插入 $-a_i$ 即可解决。

时间复杂度为 $\mathcal O(n \log^2 n + n \alpha(n))$，两只 log 是因为 multiset 插入还有一个 log。。。

~~哎怎么没有 BIT + 二分跑得快。 /ll~~

~~我觉得启发式合并严重跑不满啊。~~

```cpp
namespace lolcrying {

	signed main(){

        n = read();
        up(i ,1 ,n) a[i] = read() ,st[a[i]].insert(-a[i]); // multiset 从小到大排序，我不想重载运算符取了个负号。
        
        up(i ,0 ,n) fa[i] = i ;
        up(i ,0 ,n - 1) {
            int bel = find(i);
            
            if(st[bel].empty()) { puts("No") ; return 0 ; } // 空空那无解。
            auto it = st[bel].begin() ;
            ans[i + 1] = -(*it);
            
            st[bel].erase(it);
            
            if(st[i + 1].size() < st[bel].size()) { // 后并入前。
                for(auto j : st[i + 1]) st[bel].insert(j);
                st[i + 1].clear();
                fa[i + 1] = bel;
            } else { // 前并入后。
                for(auto j : st[bel]) st[i + 1].insert(j);
                st[bel].clear();
                fa[bel] = i + 1;
            }
        }
        puts("Yes");
        up(i ,1 ,n) writesp(ans[i]) ; puts("");
        
        
        return 0 ; 
	}
}
```

[Submission](https://atcoder.jp/contests/arc227/submissions/78466760)。

哎好像 HI 有个准 E 写了 $\mathcal O(n)$，我脑子理解完 DS 的两种已经废了（菜吧）。 /bx

$\textcolor{white}{\text{这人好强了过题数为 favs 最高，我如 fvv。/bx}}$

---

### 题解 9：题解：【ARC227】B - Know Your Place

- 作者：Jason_wzc（UID 1639813）
- 发布时间：2026-08-17 08:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0enluhvc

# 题解：ARC227 - B

题面：[Know Your Place](https://atcoder.jp/contests/arc227/tasks/arc227_b)。

## 解题思路

题目中说 $B$ 是 $A$ 的一个排列，这也就意味着对于任意 $k$，序列中小于 $k$ 的数量是固定的，因此可以想到从小到大处理。

枚举 $k = 0 \sim N - 1$，每次处理时，先将所有原序列值为 $k$ 的放进栈中，此时栈底到栈顶从小到大，从下标 $k$ 开始，依次把栈顶元素放在已经构造好一部分的序列 $B$ 的末尾。

这样可以让 $B_k$ 为任意 $\leq k$ 的值：

- 对于 $B_k = k$，因为 $B_0 \sim B_{k - 1}$ 都是小于 $k$ 的值，所以可以；

- 对于 $B_k < k$，令上一个为此值的是 $B_j$，$B_j \sim B_k$ 中的值均 $> k$，因此也可以。

无解的情况：如果在处理到某一个 $k$ 时栈空了，那就意味着此时已经没有值 $\leq k$ 了，而 $B_0 \sim B_{k - 1}$ 只处理了 $k$ 个元素，所以无解。

这样构造的时间复杂度为 $O(N)$，因为栈中 $N$ 个元素都只会处理一次。

## 代码实现

```cpp line-numbers
#include <iostream>
#include <vector>
#include <algorithm>
#include <stack>
#include <atcoder/all>
#define endl '\n'
using namespace std;
typedef long long ll;

int main(int argc, char* argv[]) {
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) {
        int x; cin >> x;
        a[x]++;
    }
    vector<int> ans(n); // 即序列 B
    stack<int> stk;
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < a[i]; j++) {
            stk.push(i);
        }
        if (!stk.empty()) {
            ans[i] = stk.top(); stk.pop();
        } else { // 无解的情况
            cout << "No" << endl;
            return 0;
        }
    }
    cout << "Yes" << endl;
    for (auto& p : ans) {
        cout << p << ' ';
    }
    cout << endl;
    return 0;
}
```

---

