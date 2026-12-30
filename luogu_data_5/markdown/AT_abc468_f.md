# AT_abc468_f [ABC468F] Chmax

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 贪心, 线段树, 树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc468_f

## 题目描述

给定一个正整数 $N$ 和一个排列 $P=(P_1,P_2,\ldots,P_N)$，它是 $1$ 到 $N$ 的一个排列。

有三个变量 $x, y, c$，初始时 $x = y = c = 0$。

对于 $k = 1, 2, \ldots, N$，按顺序进行如下两种操作之一：

- 操作 $1$：如果 $x < P_k$，则将 $c$ 加 $1$。之后，用 $\max(x, P_k)$ 更新 $x$。
- 操作 $2$：如果 $y < P_k$，则将 $c$ 加 $1$。之后，用 $\max(y, P_k)$ 更新 $y$。

请你求出 $c$ 最终可能达到的最大值。

## 输入格式

输入从标准输入读取，格式如下：

> $N$   $P_1$   $P_2$   $\ldots$   $P_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
5
4 3 1 2 5
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
6
6 5 4 3 2 1
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
9
3 6 5 2 7 8 9 1 4
```

### 样例输出 #3

```text
7
```

## 提示

### 样例解释 1

按如下方法操作，可以得到 $c=4$：

- $k=1$ 时，选择操作 $1$，此时 $(x,y,c)=(4,0,1)$。
- $k=2$ 时，选择操作 $1$，此时 $(x,y,c)=(4,0,1)$。
- $k=3$ 时，选择操作 $2$，此时 $(x,y,c)=(4,1,2)$。
- $k=4$ 时，选择操作 $2$，此时 $(x,y,c)=(4,2,3)$。
- $k=5$ 时，选择操作 $2$，此时 $(x,y,c)=(4,5,4)$。

无论如何操作，$c$ 都无法超过 $4$，因此输出 $4$。

### 约束条件

- $1 \le N \le 5 \times 10^5$
- $P$ 是 $1$ 到 $N$ 的一个排列。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：题解：AT_abc468_f [ABC468F] Chmax

- 作者：Just_A_Sentence（UID 502314）
- 发布时间：2026-07-28 16:03
- 点赞：24
- 原文链接：https://www.luogu.com.cn/article/6v12xpnm

### 解析

赛时被 @LinkCatTree 带飞，Orz。

注意到所有的前缀最大数（指满足 $\forall 1\le x< i,a_i>a_x$ 的元素）肯定会占用 $x,y$ 中的一个元素。所以我们可以把所有前缀最大数放到同一个元素中，在剩下的元素中找出最长上升子序列，该序列长度加上前面去掉的元素个数即为答案。

### Code

```cpp

#include<bits/stdc++.h>
using namespace std;
int n;
int a[500005],b[500005],f[500005],tot=0,ans=0;
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++) scanf("%d",&a[i]);
	int imax=0,sum=0;
	for(int i=1;i<=n;i++){
		if(a[i]>imax){
			sum++;
			imax=a[i];
			continue;
		}
		else b[++tot]=a[i];
	}
	f[0]=-1;
	for(int i=1;i<=tot;i++){
		if(b[i]>f[ans]){
			ans++;
			f[ans]=b[i];
		}
		else{
			int l=1,r=ans;
			while(l<r){
				int mid=(l+r)>>1;
				if(f[mid]>b[i]) r=mid;
				else l=mid+1;
			}
			f[r]=b[i];
		}
	}
	printf("%d\n",ans+sum);
	return 0;
}

```

[AC 记录](http://atcoder.jp/contests/abc468/submissions/77859544)

---

### 题解 2：题解：AT_abc468_f [ABC468F] Chmax

- 作者：LinkCatTree（UID 806330）
- 发布时间：2026-07-28 13:36
- 点赞：19
- 原文链接：https://www.luogu.com.cn/article/2t6sgc2d

按照题意的，我们按顺序从前往后考虑。

假设当前考虑到 $P_i$，由于每次**一定**会选择两种操作之一，那么 $x,y$ 中**至少有一个**会是 $\max\{P_{1 \dots i}\}$，不妨钦定 $x$ 为前缀最大值，那么有 $y \leq x$；考虑新加进来一个 $P_{i+1}$，如果它比 $x$ 更大，那么显然执行**操作一**覆盖 $x$ 更优；这启示我们将**前缀最大值**单独拿出来做贡献。

而对于非前缀最大值的 $P_i$，我们可以自由地决策执行操作一**抛弃**这个数不产生贡献，或执行操作二**有可能**产生贡献。不难发现我们就是在**删去前缀最大值**后的 $P$ 中找出一个**单调递增**的序列给 $y$ 做贡献（不在序列中的数抛弃即可），我们希望最大化序列长度，也就是最长上升子序列。

时间复杂度 $\mathcal{O}(n \log n)$。

```cpp
%:include <bits/stdc++.h>
using namespace std;

// 快读快写

const int N=5e5+5;
int n,m,a[N],b[N],mx,cnt,f[N];

#define lowbit(x) (x&-x)
int t[N];
il void mdf(int p,int x) {
	for(;p<=n;p+=lowbit(p)) t[p]=max(t[p],x);
}
il int ask(int p) {
	int x=0;
	for(;p;p-=lowbit(p)) x=max(t[p],x);
	return x;
}

int main() {
	read(n);
	for(int i=1;i<=n;i++) {
		read(a[i]);
		if(a[i]>mx) mx=a[i],++cnt;
		else b[++m]=a[i];
	}
	mx=0;
	for(int i=1;i<=m;i++) {
		f[i]=ask(b[i])+1;
		mdf(b[i],f[i]),mx=max(mx,f[i]);
	}
	write(mx+cnt),putchar('\n');
	return 0;
}
```

---

### 题解 3：题解：AT_abc468_f [ABC468F] Chmax

- 作者：manboo（UID 1276888）
- 发布时间：2026-07-28 13:18
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/84i32crq

这题贪心能做啊，求前缀最大值序列长度，加上剩下值的最长上升子序列长度。但是这里提供一个暴力 dp 做法，思路来自 @[ysw_2029](https://www.luogu.com.cn/user/1695715)。

这类题都有一个套路，钦定 $x > y$，则 $x$ 为是前缀最大值，是一个定值。

设 $dp_i$ 表示当 $y = i$ 时，$c$ 的最大值。对于当前 $p_i$：

- 若 $p_i > x$，则全体 $dp_i \leftarrow dp_i + 1$，并令 $x = p_i$。
- 否则，更新 $dp_{p_i}$，必然从之前的 $dp_y(0 \le y < p_i)$ 转移过来，即 $dp_{p_i} = \max(dp_{p_i}, \max\limits_{y = 0}^{p_i - 1}dp_y + 1)$。

最终答案即为 $\max\limits_{y = 0}^{n} dp_y$。

我们需要一个支持全局加一、区间求 $\max$、单点取 $\max$ 的数据结构——线段树！时间复杂度 $O(n\log n)$。

```c++
const int N = 500005;
struct segment_tree{
	int maxn[N << 2], lz[N << 2];
	void add(){ ++maxn[1], ++lz[1]; }
	#define ls x << 1
	#define rs x << 1 | 1
	inline void push_down(int x){
		maxn[ls] += lz[x];
		lz[ls] += lz[x];
		maxn[rs] += lz[x];
		lz[rs] += lz[x];
		lz[x] = 0;
	}
	void change(int x, int l, int r, int t, int val){
		if(l == r){
			maxn[x] = max(maxn[x], val);
			return ;
		}
		if(lz[x]) push_down(x);
		int mid = (l + r) >> 1;
		if(t <= mid) change(ls, l, mid, t, val);
		else change(rs, mid + 1, r, t, val);
		maxn[x] = max(maxn[ls], maxn[rs]);
	}
	int ask(int x, int l, int r, int tl, int tr){
		if(tl <= l && r <= tr) return maxn[x];
		if(lz[x]) push_down(x);
		int mid = (l + r) >> 1;
		if(tr <= mid) return ask(ls, l, mid, tl, tr);
		if(tl > mid) return ask(rs, mid + 1, r, tl, tr);
		return max(ask(ls, l, mid, tl, tr), ask(rs, mid + 1, r, tl, tr));
	}
}tree;
signed main(){
	int n = read(), x = 0;
	for(int i = 1; i <= n; i++){
		int p = read();
		if(p > x) tree.add(), x = p;
		else tree.change(1, 0, n, p, tree.ask(1, 0, n, 0, p - 1) + 1);
	}
	print(tree.ask(1, 0, n, 0, n));
	return 0;
}
```

---

### 题解 4：题解：AT_abc468_f [ABC468F] Chmax

- 作者：Sunrise_up（UID 1368983）
- 发布时间：2026-07-28 10:57
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/jcfnuwwq

求点赞 qwq！

## 思路

容易发现我们要把 $p$ 分成序列 $a$ 和序列 $b$，相对顺序不变。

首先我们需要知道什么东西是一定会贡献的。

发现如果 $p_i$ 是前缀最大值，那么它不管放在 $a$ 还是 $b$，$p_i$ 都会贡献到答案。

然后发现我们可以把 $p_i$ 之后的 $p_{i+1},p_{i+2},\dots,p_j$ 组合在一起，其中 $p_{j+1}$ 为前缀最大值或 $j=n$。

显然当 $p_i$ 和 $p_{i+1},p_{i+2},\dots,p_j$ 在同一个序列当中时，只能贡献 $p_i$ 一个。

所以它们尽量不要在同一个序列。

当 $p_i$ 和 $p_{i+1},p_{i+2},\dots,p_j$ 不在同一个序列当中时，能贡献 $p_i$ 一个，以及至少贡献序列 $p_{i+1},p_{i+2},\dots,p_j$ 中的该序列内前缀最大值个数。

所以考虑把是前缀最大值的 $p_i$ 放入一个序列，就放序列 $a$，然后剩下的放序列 $b$。

然后对序列 $b$ 做一个最长上升子序列，没被选到的再放进序列 $a$ 即可。

这样一定是最大的，下面是证明。

::::info[证明]

定义 $q$ 表示去除 $p$ 的所有前缀最大值的序列，其相对顺序不变。

定义 $l$ 为 $q$ 的最长上升子序列长度。

定义 $k$ 为 $p$ 中前缀最大值的数量。

$p$ 的前缀最大值无论分配到哪个序列，都会是该序列的前缀最大值，因此一定贡献，共 $k$ 个。

考虑任意合法方案中，所有贡献了的非前缀最大值元素，按原排列顺序记为 $h_1,h_2,\dots,h_t$。下面证明 $h_1<h_2<\dots<h_t$，即它们构成 $q$ 的一个上升子序列，从而 $t\le l$。

任取 $i<j$，设 $x=h_i,y=h_j$。因为 $x$ 不是全局前缀最大值，所以原排列中 $x$ 前面存在某个比 $x$ 大的元素 $z$。

为了让 $x$ 在其所在序列中成为前缀最大值，$z$ 必须与 $x$ **不同序列**。

又因为 $z$ 在 $x$ 前面，$x$ 在 $y$ 前面，所以 $z$ 也在 $y$ 前面。

- 若 $x,y$ 同序列：$y$ 在 $x$ 后面且是该序列前缀最大值，故 $y>x$。
- 若 $x,y$ 不同序列：则 $y$ 与 $z$ 同序列。$z$ 在 $y$ 前面，$y$ 是该序列前缀最大值，故 $y>z>x$。

综上 $y>x$。

因此 $t\le l$，总贡献 $c\le k+l$。

而全局前缀最大值无论被分到哪一序列，都一定会贡献 $1$，故全局部分恰好贡献 $k$。

所以 $c\le k+l$。

上述方案取到 $c=k+l$，证毕。

::::

## 代码

时间复杂度 $O(n\log n)$。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+10;
int n,m,a[N],b[N],dp[N],len,ans,mx;
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		if(a[i]>mx)ans++;
		else b[++m]=a[i];
		mx=max(mx,a[i]);
	}
	if(m==0){
		cout<<ans;
		return 0;
	}
	dp[++len]=b[1];
	for(int i=2;i<=m;i++){
		if(b[i]>dp[len])dp[++len]=b[i];
		else{
			int k=lower_bound(dp+1,dp+1+len,b[i])-dp;
			dp[k]=b[i];
		}
	}
	cout<<ans+len;
}
```

---

### 题解 5：题解：AT_abc468_f [ABC468F] Chmax

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-07-29 09:28
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ss18wc39

不妨钦定 $x>y$。

枚举点 $i$，如果 $p_i>\max\limits_{j=1}^{i-1}$，即 $p_i$ 为前缀最大值的话，这个位置就一定会对 $c$ 做出贡献。显然，我们让 $x,y$ 中的较大值变大是更优的，所以我们令 $x\leftarrow p_i$ 更优，且在这之后仍有 $x>y$。

如果 $p_i$ 不为前缀最大值，那么显然有 $x>p_i$。因此剩下的 $p_i$ 可以对 $x$ 更新（即没有任何贡献），或对 $y$ 更新（可能产生贡献）。发现要使对 $y$ 的贡献最大，就相当于让对 $y$ 更新的上升序列最长，也就相当于在剩下的 $p_i$ 找最长上升子序列，贡献就为其长度。因此我们剔除原序列的若干个前缀最大值突变点后找最长上升子序列的长度即可。

:::success[AC code]

赛时脑抽写了个线段树。

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=500002;
int n,a[N],l[N<<2],r[N<<2],maxx[N<<2],lz[N<<2];
inline void putlz(int id)
{
	lz[id<<1]+=lz[id],
	lz[id<<1|1]+=lz[id],
	maxx[id<<1]+=lz[id],
	maxx[id<<1|1]+=lz[id],
	lz[id]=0;
}
inline void Build(int id,int tl,int tr)
{
	l[id]=tl,r[id]=tr;
	if(tl==tr)return;
	int mid=l[id]+r[id]>>1;
	Build(id<<1,tl,mid);
	Build(id<<1|1,-~mid,tr);
}
inline void build(int id,int tl,int tr,int x)
{
	if(l[id]>=tl&&r[id]<=tr)return maxx[id]+=x,lz[id]+=x,void();
	if(lz[id])putlz(id);
	int mid=l[id]+r[id]>>1;
	if(mid>=tl)build(id<<1,tl,tr,x);
	if(mid<tr)build(id<<1|1,tl,tr,x);
	maxx[id]=max(maxx[id<<1],maxx[id<<1|1]);
}
inline void build2(int id,int x,int y)
{
	if(l[id]==r[id])return maxx[id]=y,void();
	if(lz[id])putlz(id);
	int mid=l[id]+r[id]>>1;
	if(mid>=x)build2(id<<1,x,y);
	else build2(id<<1|1,x,y);
	maxx[id]=max(maxx[id<<1],maxx[id<<1|1]);
}
inline int getmax(int id,int tl,int tr)
{
	if(l[id]>=tl&&r[id]<=tr)return maxx[id];
	if(lz[id])putlz(id);
	int mid=l[id]+r[id]>>1;
	if(mid>=tr)return getmax(id<<1,tl,tr);
	if(mid<tl)return getmax(id<<1|1,tl,tr);
	return max(getmax(id<<1,tl,tr),getmax(id<<1|1,tl,tr));
}
int now;
signed main()
{
	cin>>n,Build(1,0,n);
	for(int i=1;i<=n;i=-~i)
	{
		cin>>a[i];
		if(a[i]>now)
		{
			build(1,0,n,1);
			now=a[i];
			continue;
		}
		build2(1,a[i],getmax(1,0,a[i]-1)+1);
	}
	cout<<getmax(1,1,n);
	return 0;
}
```

:::

---

### 题解 6：题解：AT_abc468_f [ABC468F] Chmax【动态规划 DP】【线段树】

- 作者：Ivan422（UID 662425）
- 发布时间：2026-07-29 16:03
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/nqsbwfd4

题意可转化为以下题意：

::::info[形式化题意]{open}

有一个排列 $p_i$，长度为 $n$。此时有两个变量 $x,y$，每次按照顺序分配 $p_i$ 到两个变量 $x,y$ 之中的一个，并使选择的变量与 $p_i$ 取较大值，也就是如果选了 $x$ 则 $x=\max(x,p_i)$，$y$ 同理。如果变量发生更改则获得一贡献，求最大贡献。

::::

我们考虑直接对其进行 DP，虽然数据范围 $5\times 10^5$ 只能搞 $n\log n$ 的数据范围，但是由于是排列，所以我们的值域范围也比较特殊。我们考虑对值域开刀。使用最简单的思路来做这题，有 DP：$f_{i,x,y}$ 为前 $i$ 个数，$x,y$ 的具体值所能达到的最大贡献 $c$。这个转移是容易的，直接暴力做就可以了，复杂度为 $\mathcal O(n^3)$。然后我们考虑优化。我们可以发现 $(x,y)$ 显然不会覆盖全部二元对，所以我们考虑优化。显然 $\max_{j=1}^i p_j$ 这个值一定会更新在 $x,y$ 之中的任何一个数，所以一定会存在最大值这个东西。记录这个最大值的本质就是在记录 $i$，我们考虑删掉，更改定义。

设 $f_{i,d}$ 为前 $i$ 个中 $\min(x,y)=d$ 时的贡献最大值 $c$。此时我们按照 $p_i$ 来分类讨论。

1. $p_i>\max_{j=1}^{i-1} p_j$，即 $p_i$ 是最大值。那么此时 $f_{i,d}$ 时 $d$ 取任意值，全部都可以产生贡献（依旧移到之前的最大值上，直接获得贡献），也就是全局 $+1$。
2. $p_i<d$，即 $p$ 小于我们要转移的 $\min(x,y)$。这样无论如果都不会有贡献，也就是 $f_{i,d}=f_{i-1,d}$。你会发现 $p$ 只要不是最大值就其实可以一直白给，那么我们就恒定有 $f_{i,d}=f_{i-1,d}$。根据这个性质其实 $i$ 也可以不要了。
3. 其他情况。也就是 $p$ 会更新 $\min(x,y)$。此时只有部分的值可以产生贡献，也就是 $d\in[0,p_i)$（由于 $p_i$ 没出现过所以取到 $p_i$ 也没关系），此时的转移就是 $f_{i,p_i}=\max(f_{i-1,d}+1)$。

我们就发现 $i$ 也不要了，最后就剩下个 $f_d$。这个东西的转移变成了几个区间的加和区间查询。考虑使用线段树来维护。全局加我们可以维护单独的 tag，如果要转移你会发现如果全局加的话要小心这个东西会出现重复的贡献，也就是转移的时候不要加 tag。

时间复杂度为 $\mathcal O(n\log n)$。

```cpp
// p: AT ABC468 F
// u: https://atcoder.jp/contests/abc468/tasks/abc468_f
// m: 1024 MB
// t: 2000 ms

#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ld long double
#define db double
#define fi first
#define se second
#define pb push_back
const ll P=998244353;
const int N=5e5+10;
int n,p[N];
struct seg{
	int mx[N<<2], atg;
	// 修改：【单点】赋值，【区间】全局加
	// 查询：【区间】最大值
	// 初始：全 0
	void build(int p,int l,int r){ return; }
	void pushup(int p){ mx[p]=max(mx[p<<1],mx[p<<1|1]); }
	void update(int p,int l,int r,int ps,int uv){
		if(l==r){ mx[p]=uv; return; }
		int mid=(l+r)>>1;
		if(ps<=mid) update(p<<1,l,mid,ps,uv);
		else update(p<<1|1,mid+1,r,ps,uv);
		pushup(p); 
	}
	void uall(int v){ atg+=v; }
	int query(int p,int l,int r,int ql,int qr){
		if(ql<=l&&r<=qr){ return mx[p]; }
		int res=0, mid=(l+r)>>1;
		if(ql<=mid) res=max(res,query(p<<1,l,mid,ql,qr));
		if(qr>mid) res=max(res,query(p<<1|1,mid+1,r,ql,qr));
		return res;
	}
	int req(int ql,int qr){ return query(1,0,n,ql,qr)+atg; }
} f;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>p[i];	
	f.build(1,0,n);
	int pmax=0;
	for(int i=1;i<=n;i++){
		if(p[i]>pmax){
			pmax=p[i];
			f.uall(1);
		}else f.update(1,0,n,p[i],f.query(1,0,n,0,p[i])+1);
	}
	cout<<f.req(0,n);
	return 0;
}
```

---

### 题解 7：题解：AT_abc468_f [ABC468F] Chmax

- 作者：ACQaQ（UID 1489427）
- 发布时间：2026-07-28 08:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/q70s7j3b

弱化一下，假如只有一个操作，容易发现答案就是前缀最大值的个数（想一想为什么）。

现在强化回来，发现所有前缀最大值都会对答案有贡献。假如目前 $x$ 取了一个位置前的所有前缀最大值，而下一个前缀最大值被 $y$ 取走，这样显然不优。因为接下来 $x$ 和 $y$ 都只能取前缀最大值，不能取其他数。显然，为增加其他数的贡献，我们得专门为所有前缀最大值分配一个操作。接下来我们发现除前缀最大值的其他数可以用剩余的一个操作，而且不用考虑前缀最大值的影响（因为可以使用另一个操作消除任意元素的影响），于是可以直接贪心地取剩下数最长上升子序列，上树状数组即可。

综上，最后答案即为前缀最大值个数和剩下数的最长上升子序列长度。

时间复杂度 $O(n \log n)$。

[Submission](https://atcoder.jp/contests/abc468/submissions/77908627)

---

### 题解 8：AT_abc468_f Chmax 题解

- 作者：Mr_RedStone（UID 766436）
- 发布时间：2026-07-25 21:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ojsb4l7a

## 思路

不难发现题目是在做一个最长上升子序列状物，限制在于有一些数是必选的。

首先，整个序列的第一个数肯定是必选的，因为初始 $x=y=0$，必定比序列中的任何数小，且每次必须从操作 $1,2$ 中选择一个执行，不能不执行。考虑把第一位给 $y$。接着特殊的位置是序列中**第一个大于序列第一个数**的位置。从第一个数到这个位置之间的数都可以给 $x$ 做 $\text{LIS}$。而这个位置可以贪心的继续把它给到 $y$。重复这个贪心加 $\text{LIS}$ 的过程就能得到答案。

考虑贪心正确性，如果一个位置上的数 $z$ 比当前 $y$ 大，但是分配给 $x$，由于 $x$ 被分配前是这个数与 $y$ 之间的某一个更小的数，此时 $x<y<z,p_y<p_x<p_z$，将 $x$ 换成 $z$ 一定不能使结尾为 $x$ 的最长上升子序列更优，且用 $y$ 做结尾也不会比用 $x$ 做结尾更优，因此这个 $z$ 应该分配给 $y$。

## 代码

[AC 记录](https://atcoder.jp/contests/abc468/submissions/77852259)。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int NR=5e5+5;
int n;
int a[NR];
int f[NR];
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
	}
	int y=a[1];
	int ans=1,mx=0;
	for(int i=2;i<=n;i++){
		if(a[i]>y){
			ans++;
			y=a[i];
			continue;
		}
		int p=lower_bound(f,f+mx+1,a[i])-f;
		f[p]=a[i];
		mx=max(mx,p);
	}
	for(int i=n;i>=0;i--){
		if(f[i]){
			ans+=i;
			break;
		}
	}
	printf("%d",ans);
	return 0;
}
```

---

### 题解 9：题解：AT_abc468_f [ABC468F] Chmax

- 作者：yedalong（UID 1237680）
- 发布时间：2026-07-28 20:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0e9j53y4

注意到按顺序执行到 $i$，$x$ 和 $y$ 中的其中一个必定等于 $\max_{j=1}^iP_j$，我们不妨钦定 $x=\max_{j=1}^iP_j$，那么对于一个新的 $P_i>x$，贪心来说选择 $x=P_i$ 一定最优，但是如果 $P_i<x$ 就可以选择给不给 $y$，容易发现这部分简直就是最长上升子序列。所以我们把前缀最大值扔了以后剩下的再做个最长上升子序列即可。

:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
const int N=5e5+5;
int n,a[N],dp[N],tree[N],maxn,ans;
inline int lowbit(int x){return x&-x;}
void update(int x,int y){while(x<=n) tree[x]=max(tree[x],y),x+=lowbit(x);}
int get_max(int x){int res=0;while(x) res=max(res,tree[x]),x-=lowbit(x);return res;}
int main(){
	cin>>n;
	for(int i = 1;i<=n;i++){
		cin>>a[i];
		if(a[i]>maxn){
			maxn=a[i],ans++;
			continue;
		}
		dp[a[i]]=get_max(a[i])+1,update(a[i],dp[a[i]]);
	}
	cout<<ans+get_max(n);
	return 0;
}

---

### 题解 10：AT_abc468_f

- 作者：jojo222（UID 1046434）
- 发布时间：2026-07-28 19:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ujpxr2m6

设 $f_{i,j,k}$ 表示已经考虑了前 $i$ 个数，两个数列的最大值分别是 $j$ 和 $k$ 时，$c$ 的最大值。

其实这个 DP 可以被优化！

因为每个数一定会加入到一个数列中（废话），那么两个数列的最大值就是前 $i$ 个数的最大值。

既然 $j,k$ 其中一个数是固定的，这个 DP 就可以被压到一维，另一维不用存储。

重新定义 DP 数组：设 $f_{i,j}$ 表示已经考虑了前 $i$ 个数，另一个最大值是 $j$，$c$ 的最大值。

发现这个 DP 和前缀最大值有关，所以讨论有没有更新前缀最大值：
- 没更新：更新了 $j$，转移方程是 $f_{i,j}=\max_{k=1}^{j-1}f_{i-1,k}+1$，可以用树状数组维护；
- 更新了：设之前的最大值是 $M$，现在是 $K$。
  - 如果更新了 $M$，现在的最大值是 $K$ 和 $j$；
  - 如果更新了 $j$，现在的最大值是 $M$ 和 $K$。

  显然第一个方案是更优的，此时 $f$ 整体 $+1$。
```cpp
int n, x, d, mx, a[500005], c[500005];
void add(int p, int v)
	{ while(p <= n) c[p] = max(c[p], v), p += p & -p; }
int Max(int p)
{
	int res = 0;
	while(p) res = max(res, c[p]), p -= p & -p;
	return res;
}
signed main()
{
	read(n);
	rep(i, 1, n)
	{
		read(x);
		if(x > mx) d++, mx = x;
		else add(x, Max(x) + 1);
	}
	write(Max(n) + d);
	return 0;
}
```

---

### 题解 11：题解：AT_abc468_f [ABC468F] Chmax

- 作者：jzl_1210（UID 974049）
- 发布时间：2026-07-28 16:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/aducstj5

# 题解
因为想要更新 $x$ 或 $y$ 产生 $1$ 的贡献，就要比原来的 $x$ 或 $y$ 大，那么更新 $x$ 的数一定是一个最长上升子序列，更新 $y$ 的数也一样。

所以题目等于选两个最长上升子序列，让他们的和最大。

但是题目真的有这么简单吗？我们想到现在遍历到的这个数是前缀最大值，所以一定会更新 $x$ 或 $y$ 其中一个，而单纯算最长上升子序列时可以把这个数无视（在这里无视的意思是不会产生 $1$ 的贡献），这样就错了。

所以对于每个前缀最大值的数，他们自成一个序列，因为对于数 $a_i$，一定是用 $x$ 和 $y$ 较大的那个更新才对，所以单纯拿一个序列出来一定不劣。

剩下的数取最长上升子序列就行了。
# 代码
:::success[点击展开]
``` cpp line-numbers
#include <bits/stdc++.h>
#define ll long long
using namespace std;
const int N = 5e5 + 5;
int n, a[N], dp[N], ans, zd;
int main(){
	cin >> n;
	for(int i = 1;i <= n;i++) cin >> a[i];
	int tot = 0;
	for(int i = 1;i <= n;i++){
		if(a[i] > zd){
			zd = a[i], ans++;
			continue;
		}
		if(a[i] > dp[tot]){
			dp[++tot] = a[i];
			continue; 
		}
		int l = 0, r = tot + 1;
		while(l + 1 < r){
			int mid = l + r >> 1;
			if(dp[mid] > a[i]) r = mid;
			else l = mid;
		}
		dp[r] = a[i];
	}
	cout << ans + tot;
	return 0;
}
```
:::

---

### 题解 12：题解：AT_abc468_f [ABC468F] Chmax

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-07-28 07:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xmbjc2jx

首先有一个显然的结论，$x$ 和 $y$ 中一定会有一个前缀最大值。那么我们考虑假设又遇到一个前缀最大值，假设我们现在 $x$ 是上一个前缀最大值而 $y$ 不是，显然有 $x > y$，此时进行操作一即把 $x$ 弄成新的前缀最大值显然是不劣的。那么我们现在的策略就是 $x$ 一直选前缀最大值，$y$ 随便选一个上升序列，由于要求答案最大那么 $y$ 应该就是除开前缀最大值的最长上升子序列，求一下就做完了。

[code](https://atcoder.jp/contests/abc468/submissions/77846175)

---

### 题解 13：题解：AT_abc468_f [ABC468F] Chmax

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-07-29 01:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9sy615sa

$f_{i,j}$ 考虑前 $i$ 个数，除去最大值所在序列之外的另一个最大值为 $j$ 的前提下，最大答案。

如果 $i+1$ 是当前最大值，则 $f'_j\leftarrow f_j+1$。

否则考虑将 $j$ 浪费或者放下。如果浪费则不变，否则

$f'_j\leftarrow f_k+1$，其中 $k<j$ 选取 $f$ 的最大值。

不难发现这么转化一通之后，等价于选择原序列的前缀最大值序列当作第一个序列，然后跑剩余序列的 $\rm LIS$ 作为答案。

```cpp
#include<bits/stdc++.h>
using namespace std;

#define mod 998244353
#define MAXN 500005

int n,p[MAXN];

set<int> S,T;

inline void solve(){
	scanf("%d",&n);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%d",&p[i]);
	int M = 0,ans = 0;
	set<int> S;
	for( int i = 1 ; i <= n ; i ++ ){
		if( p[i] > M ) M = p[i],ans ++;
		else{
			if( !S.size() || p[i] > *S.rbegin() ) S.insert( p[i] ),ans ++;
			else{
				S.erase( S.lower_bound( p[i] ) );
				S.insert( p[i] );
			}
		}
	}
	printf("%d\n",ans);
}

signed main(){
	int t = 1;
	while( t -- ) solve();
	return 0;
}
```

---

### 题解 14：题解：AT_abc468_f [ABC468F] Chmax

- 作者：wangshulin（UID 798004）
- 发布时间：2026-07-28 21:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u5s7ami0

- 题意：

  给定一个长度为 $n$ 的排列 $p$，求将 $p$ 分为两个序列后两序列不同前缀最大值个数之和的最大值。

- 思路：

  设 $pre_{i}=\max_{j=1}^{i} p_{i}$，假设划分了 $p$ 的前 $i$ 位，则两个序列中一定有一个序列的最大值是 $pre_{i}$，以下此序列为“大序列”，另一个序列为“小序列”。

  因此设 $f_{i,j}$ 表示划分 $p$ 的前 $i$ 位，最大值不是 $pre_{i}$ 的那个序列的最大值是 $j$ 时的最大答案。

  有转移式（以下的箭头意为 chkmax）：

  - 当 $pre_{i}<p_{i+1}$：

    这表示 $p_{i+1}$ 是新出现的最大值。

    1. 对于所有 $j$，$f_{i+1,j} \gets f_{i,j}+1$，这表示将 $p_{i+1}$ 分给“大序列”。

    2. 对于所有 $j$，$f_{i+1,pre_{i}} \gets f_{i,j}+1$，这表示将 $p_{i+1}$ 分给“小序列”，这个“小序列”在加入 $p_{i+1}$ 后变成“大序列”，同时“大序列”变成“小序列”。

  - 当 $pre_{i} > p_{i+1}$：

    这表示 $p_{i+1}$ 不是新出现的最大值。

    3. 对于所有 $j$，$f_{i+1,j} \gets f_{i,j}$，这表示将 $p_{i+1}$ 分给”大序列“。

    4. 对于所有 $j<p_{i+1}$，$f_{i+1,p_{i+1}} \gets f_{i,j}+1$，这表示将 $p_{i+1}$ 分给”小序列“，且成为了这个序列的最大值。

  观察转移式 $1$ 和 $3$，转移式 $1$ 是继承并全局加，转移式 $3$ 是继承，这意味着一维数组 $f_{i}$ 在转移中的变化量不大，可能可以直接维护。

  对于转移式 $1$，直接打上全局加 tag 即可。

  对于转移式 $2$，需要维护全局 $\max$，对于转移式 $4$，需要维护前缀 $\max$，直接上一个树状数组即可。

  写法类似 CSP-S 2024 T3，注意判一些边界条件。
- 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=500010;
struct BIT{
	int t[N];
	BIT(){
		memset(t,-9,sizeof(t));
	}
	void upd(int k,int x){
		assert(k!=0);
		for(int i=k;i<N;i+=i&-i) t[i]=max(t[i],x);
	}
	int query(int k){
		int s=0;
		for(int i=k;i;i-=i&-i) s=max(s,t[i]);
		return s;
	}
}tr;
int n,tag,smx,p[N],pre[N],f[N];
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d",&p[i]);
		pre[i]=max(pre[i-1],p[i]);
	}
	if(n==1){
		printf("1\n");
		return 0;
	}
	memset(f,-9,sizeof(f));
	if(p[1]<p[2]) f[p[1]]=2,tr.upd(p[1],2);
	else f[p[2]]=2,tr.upd(p[2],2);
	smx=2;
	for(int i=2,cnt=(p[1]==pre[1]);i<n;i++){
		if(p[i]==pre[i]) cnt++;
		if(pre[i]<p[i+1]){
			tag++;
			f[pre[i]]=max(smx+tag-1,cnt)+1-tag;
			smx=max(smx,f[pre[i]]);
			tr.upd(pre[i],f[pre[i]]);
		}else{
			f[p[i+1]]=max(tr.query(p[i+1])+tag,cnt)+1-tag;
			smx=max(smx,f[p[i+1]]);
			tr.upd(p[i+1],f[p[i+1]]);
		}
	}
	printf("%d\n",smx+tag);
	return 0;
}
```

---

### 题解 15：ABC468F

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-07-28 16:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ju1z9bp7

若一次操作使得 $c$ 增加了，则称其为**有效操作**，反之**无效操作**。

考虑一次操作中 $P_k$ 与 $x,y$ 的关系：

1. 若一次操作中 $P_k > \max(x,y)$：  
  显然将 $x,y$ 中较大的改为 $P_k$。是有效操作。
2. 若一次操作中 $\min(x,y) < P_k \le \max(x,y)$：  
  可以将 $x,y$ 中较小的那个改为 $P_k$，也可以啥也不改（选择 $x,y$ 中较大的操作，为无效操作）
3. 若一次操作中 $P_k \le \min(x,y)$：  
  很明显怎么操作都是无效操作。

不妨令 $x$ 为较大值，$y$ 为较小值，则这 $3$ 种情况都不影响 $x \ge y$ 的关系。

情况 $1$ 时显然对 $x$ 进行操作，且此情况只会在 $P_k$ 为前缀最大值时发生。设前缀最大值有 $m$ 个，则对答案造成 $m$ 的贡献。

去掉所有前缀最大值后，设剩下的数为 $Q_1,Q_2,\cdots,Q_{n-m}$。

+ 当 $Q_i < y$ 时（即情况 $2$）可以做一次有效操作，也可以做一次无效操作，不修改 $y$ 的值。
+ 反之（即情况 $3$）一定做无效操作。

设 $Q$ 中做有效操作的是 $r_1,r_2,\cdots,r_k$（$r$ 单调递增），则 $Q_{r_1},Q_{r_2},\cdots,Q_{r_k}$ 也单调递增，且对答案 $c$ 造成 $k$ 的贡献。

显然我们要让 $k$ 尽量大，即 $Q$ 中 LIS（最长上升子序列）的长度 $l$。答案即为 $m+l$。

求 LIS 是一个经典问题，我使用树状数组做法。

代码还是挺短的。注意代码中 $m$ 是**非**前缀最大值个数。

参考代码如下。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=500100;
int n,m,ans,p[N],b[N],q[N];
void add(int p,int x){while(p<=n) b[p]=max(b[p],x),p+=p&-p;}
int qry(int p){int res=0; while(p) res=max(res,b[p]),p-=p&-p; return res;}
int main(){
	cin>>n;
	for(int i=1,mx=0;i<=n;i++){
		cin>>p[i]; if(mx>p[i]) q[++m]=p[i];
		mx=max(mx,p[i]);
	}
	for(int i=1;i<=m;i++){
		int f=qry(q[i]-1)+1; ans=max(ans,f);
		add(q[i],f);
	}
	cout<<ans+(n-m)<<endl;
}
```

---

### 题解 16：题解：AT_abc468_f [ABC468F] Chmax

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-07-28 11:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l02rb6ih

诈骗题。

重要观察：$x,y$ 中一定有一个是前缀最大值。那么我们钦定 $x$ 为前缀最大值，则 $x$ 变化方式是一定的，对 $c$ 增加量的贡献也是一定的，那么只需要使得 $y$ 增加次数最多，所以答案就是 $x$ 的贡献加上把 $x$ 的变化路径删掉后序列的最长上升子序列长度。

```cpp
#include <bits/stdc++.h>
#define lowbit(x) (x & -x)
#define rep(i, a, b) for(int i = (a); i <= (b); i++)
using namespace std;
const int N = 5e5 + 5; 
int n, f[N], p[N], ans, c[N], b[N], tot, x;
inline void upd(int x, int v) {
    for(; x <= n; x += lowbit(x)) cmax(c[x], v); 
    return; 
} 
inline int qry(int x) {
    int res = 0; 
    for(; x; x -= lowbit(x)) cmax(res, c[x]); 
    return res; 
} 
signed main() {
    rd(n); rep(i, 1, n) rd(p[i]); 
    for(int i = 1; i <= n; i++) {
        if(x < p[i]) x = p[i], ans++; 
        else b[++tot] = p[i]; 
    } 
    int maxf = 0; 
    for(int i = 1; i <= tot; i++) {
        f[i] = qry(b[i]) + 1; 
        upd(b[i], f[i]); 
        cmax(maxf, f[i]); 
    } 
    wt(maxf + ans); 
    return 0;
}
```

---

### 题解 17：题解：AT_abc468_f [ABC468F] Chmax

- 作者：Ashankamiko（UID 1101262）
- 发布时间：2026-07-28 10:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h67onp9d

读错题痛失 F。
## 思路
首先可以发现，操作后数会更大，因此最优方案就是找 LIS（最长上升子序列）。

但注意，题目对于每个 $i$ 都得操作，因此**答案不是算两个 LIS**，赛时因为这个错了。

必须取最大值的话意味着 $x,y$ 分两条线：一条走 LIS，另一条直接模拟。
### 若你不会用 $O(n \log n)$ 求 LIS
这里讲二分 + 贪心法。

可以发现，选出来的 LIS 有单调性，所以可以构造一个数组，存 LIS 的数值，使这个数组有单调性。

维护单调性：
- 若当前选出的 LIS 有比这个数大的，直接替换。
- 若没有，把这个数加入到末尾。

但需注意这样求出来的数组只能保证长度正确，并不能保证求出来的数组也属于一个正确的 LIS。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define in cin
#define out cout
#define int long long
#define ios ios::sync_with_stdio(false), in.tie(nullptr), out.tie(nullptr)
const int N = 5e5 + 5;
int n, a[N];
signed main() {
	ios;
	in >> n;
	for (int i = 1; i <= n; i++) in >> a[i];
	int now = a[1], cnt = 1;
	vector <int> v;
	for (int i = 2; i <= n; i++) {
		if (a[i] > now) now = a[i], cnt++;
		else {
			auto it = lower_bound(v.begin(), v.end(), a[i]);
			if (it == v.end()) v.push_back(a[i]);
			else *it = a[i];
		}
	}
	out << v.size() + cnt;
	return 0;
}
```

---

### 题解 18：题解：AT_abc468_f [ABC468F] Chmax

- 作者：AC_love（UID 186472）
- 发布时间：2026-07-28 09:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qe5q6jd7

考虑一个贪心：

假设我们现在手里的两个数是 $a$ 和 $b$（钦定 $a > b$），新来的一个数是 $c$，分类讨论一下：

- 如果 $c > a$，那么肯定把 $c$ 扔给 $a$ 而不是扔给 $b$。
- 如果 $c < b$，随便扔，这不会改变 $a, b$，也不会对答案产生贡献。
- 如果 $b < c < a$，那么 $c$ 可以扔给 $b$，造成 $1$ 的贡献，并把 $b$ 用 $c$ 替换；也可以把 $c$ 扔给 $a$，不造成任何贡献，但 $b$ 不会被替换。

注意到，不论如何，$a$ 始终比 $b$ 大，并且只有新的最大值才会使 $a$ 发生改变。

所以 $a$ 的变化序列一定是原排列的前缀最大值序列，而 $b$ 的可选范围则是原排列去掉所有前缀最大值之后的序列。

先统计出原序列的前缀最大值个数，再对删去前缀最大值后的序列做最长上升子序列统计长度，二者相加就是答案。

最长上升子序列可以转化为二维数点问题，可以用 BIT 或者 cdq 分治来做。当然也可以不转化为二维数点直接用贪心做。复杂度都是 $O(n \log n)$。

总复杂度 $O(n \log n)$，瓶颈在于求最长上升子序列。

---

