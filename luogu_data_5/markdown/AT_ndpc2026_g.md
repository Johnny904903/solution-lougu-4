# AT_ndpc2026_g 口

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 动态 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ndpc2026_g

## 题目描述

给你一个长度为 $N$ 的整数序列 $A = (A_1, A_2, \dots, A_N)$。  
你需要处理 $Q$ 次询问。每次询问，你会得到一个整数 $i$（$1 \leq i \leq N$）和一个非负整数 $v$。将 $A_i$ 更新为 $v$，然后解决以下问题（所有更新都是永久生效的）：

> 有 $N$ 个人，分别站在数轴上的位置 $1$ 到 $N$，每个人的嘴巴是张开的。第 $i$ 个人位于位置 $i$。每个人都有一个称为“饥饿度”的参数，第 $i$ 个人的饥饿度为 $A_i$。  
>  你拥有无限个糖果。你决定按以下步骤喂糖（每步都只执行一次）：
> 
> - 首先，选择一个整数 $x$，满足 $1 \leq x \leq N$，你站在位置 $x$。
> - 接下来，你可以进行如下操作任意多次（可以为零次）：
>     - 假设你当前所在位置是 $y$，你可以移动到 $y-1$、$y$ 或 $y+1$。但你不能移动到没有人站的位置。
>     - 向你当前所在位置的人嘴里扔一个糖果。
>  
>  所有操作结束后，令 $B_i$ 表示第 $i$ 个人收到了多少个糖果。请你求出 $\displaystyle \sum_{i=1}^N \vert A_i - B_i \vert$ 的最小可能值。

## 输入格式

输入从标准输入读入，格式如下：

> $N\ Q\ A_1\ A_2\ \dots\ A_N\ \mathrm{query}_1\ \mathrm{query}_2\ \vdots\ \mathrm{query}_Q$

每个询问格式为：

> $i\ v$

## 输出格式

输出共 $Q$ 行。第 $i$ 行输出第 $i$ 次询问的答案。

## 样例

### 样例输入 #1

```text
4 3
1 3 0 2
2 0
1 3
3 5
```

### 样例输出 #1

```text
1
2
1
```

### 样例输入 #2

```text
10 9
1 0 0 0 0 0 4 0 0 2
3 2
7 0
1 9
6 4
1 1
10 0
1 0
6 0
5 7
```

### 样例输出 #2

```text
5
3
3
5
5
3
2
0
1
```

## 提示

### 部分得分

本题有部分分。

- 如果你能解决 $Q \leq 10$ 的数据集，你将获得 $2$ 分。

### 样例解释 1

考虑处理第一次询问。你需要对 $A = (1,0,0,2)$ 求解。  
在这种情况下，以下操作可以得到最优值 $1$：

- 选择 $x=3$，站在位置 $3$。
- 移动到位置 $4$，给第 $4$ 个人一个糖果。
- 再次停在位置 $4$，再给第 $4$ 个人一个糖果。
- 操作结束。此时 $B = (0,0,0,2)$。

# 约束条件

- $1 \leq N \leq 10^5$
- $1 \leq Q \leq 10^5$
- $0 \leq A_i \leq 10^9$
- $1 \leq i \leq N$
- $0 \leq v \leq 10^9$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_ndpc2026_g 口

- 作者：manboo（UID 1276888）
- 发布时间：2026-05-07 11:58
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/hikca4xl

题意概述：

给你长度为 $n$ 的数组 $A$，进行 $q$ 次操作，每次给定 $i,v$，将 $A_i$ 修改为 $v$。每次操作后，求以下值：

令长度为 $n$ 的数组 $B$ 初值全部为 $0$，选择一个位置 $x\left(1\le x\le n\right)$，进行若干次移动，每次可以移动到 $x+1,x,x-1$ 但不能移动到 $0$ 或 $n+1$，移动后的位置为 $y$，将 $B_y$ 加 $1$。求 $\sum\limits_{i=1}^{n}\left|A_i-B_i\right|$ 的最小值。

感觉这个 $B$ 数组有点冗余，考虑将题面转换，将“增加 $B$ 数组的值”改为“减少 $A$ 数组的值”，求 $\sum\limits_{i=1}^{n}\left|A_i\right|$ 的最小值。

不难发现几个结论：

- 从某一点 $x$ 出发，一直向一个方向走，到 $y$ 结束，一定比从 $x,y$ 中间的某一点 $z$ 出发，先到 $x$，再折返回去到 $y$ 要不劣。

- 当你到达一个正整数时，一定要一直停留在这里，将其变为 $0$，然后选择继续走或结束。

- 当你处于一段连续的正整数的一端时，一定要将这一段正整数全部变为 $0$，到达另一端，然后选择继续走或结束。

- 当你下一步会到达 $0$ 时，要么不走（结束），要么走，会让它减成 $-1$，然后一定不会停留在这里，必须继续走，把这段连续的 $0$ 全部减成 $-1$，并到达下一个正整数，然后执行上一步。

因此，必然是选择某段连续的正整数的一端，将这一段正整数全部变为 $0$，到达另一端后，要么选择结束，要么将接下来一段连续的 $0$ 全部减成 $-1$，并将再下面一段连续正整数全部变为 $0$。初始答案为 $\sum\limits_{i=1}^{n}A_i$，那么这两段就会使答案加上这一段 $0$ 的个数，减去这一段正整数之和。

如果令所有的 $0$ 初值都为 $-1$ 的话，那么问题竟然转变为了——[带修最大子段和](https://www.luogu.com.cn/problem/SP1716)！

用线段树实现单点修改，区间查询最大子段和，也是非常板了。

还是考虑初始答案为 $ans=\sum\limits_{i=1}^{n}A_i$，那么每次修改后的答案即为 $ans$ 减去最大子段和。

上代码：

```c++
typedef long long ll;
const int N=1e5+10;
int n,q,a[N];
ll sum;
struct node
{
	ll sum,maxl,maxr,ans;
}o[N*4];
node pushup(node l,node r)
{
	node ret;
	ret.sum=l.sum+r.sum;
	ret.maxl=max(l.maxl,l.sum+r.maxl);
	ret.maxr=max(r.maxr,r.sum+l.maxr);
	ret.ans=max({l.ans,r.ans,l.maxr+r.maxl});
	return ret;
}
void build(int x,int l,int r)
{
	if(l==r)
	{
		o[x]=node{a[l],max(0ll,a[l]),max(0ll,a[l]),max(0ll,a[l])};  //注意！单点最大子段和至少为0，因为可以不操作 
		return ;
	}
	int mid=(l+r)>>1;
	build(x<<1,l,mid);
	build(x<<1|1,mid+1,r);
	o[x]=pushup(o[x<<1],o[x<<1|1]);
}
void change(int x,int l,int r,int t,int v)
{
	if(l==r)
	{
		o[x]=node{v,max(0ll,v),max(0ll,v),max(0ll,v)};
		return ;
	}
	int mid=(l+r)>>1;
	if(t<=mid) change(x<<1,l,mid,t,v);
	if(t>=mid+1) change(x<<1|1,mid+1,r,t,v);
	o[x]=pushup(o[x<<1],o[x<<1|1]);
}
int main()
{
	n=read(),q=read();
	for(int i=1;i<=n;i++)
	{
		a[i]=read(),sum+=a[i];
		if(!a[i]) a[i]=-1;
	}
	build(1,1,n);
	for(int i=1;i<=n;i++) if(a[i]==-1) a[i]=0;
	for(int i=1,x=0,y=0;i<=q;i++)
	{
		x=read(),y=read();
		sum-=a[x],sum+=y,a[x]=y;
		if(!y) y=-1;
		change(1,1,n,x,y);
		print(sum-o[1].ans),putchar('\n');
	}
	return 0;
}
```

---

### 题解 2：口 / Mouth

- 作者：Zr_Climber（UID 1031718）
- 发布时间：2026-10-15 18:18
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/pn8h833t

**推式子解法**

---

我们有两个贪心策略：
1. 只向一个方向移动。
2. 能喂饱就喂饱。

::::info[证明]
**小结论**：当 $x \ge 1$ 时，有 $|x|\ge |x-1|$。

1. 只需证明走回头路更劣，即 $|A_i-B_i-1|\ge |A_i-B_i-2|$。
2. 有 $|A_i| \ge |A_i-A_i|=0$。
::::

按照上述策略，我们发现每次询问只能走一个连续区间。如果经过（不是从此处出发）满足 $A_i=0$ 的人，仍需要给他一个糖。所以总代价为所选区间 $A_i=0$ 个数加上其余 $A_i$ 的和。

那么答案就是：
$$
\begin{aligned}
&\min_{L\leq R}\{\sum_{i \notin [L,R]}A_i+\sum_{i \in [L,R]}[A_i = 0]\}\\ 
& = \min_{L \leq R}\{\sum_{i \in [1,N]}A_i-\sum_{i \in [L,R]}A_i+\sum_{i \in [L,R]}[A_i = 0]\}\\ 
& = \sum_{i \in [1,N]}A_i+\min_{L \leq R}\{\sum_{i \in [L,R]}[A_i  = 0]-A_i\}
\end{aligned}
$$

等价于求序列 $\{[A_i  = 0]-A_i\}$ 的最小子段和。由于有单点修改，所以需要线段树。

[代码与记录](https://atcoder.jp/contests/ndpc/submissions/80059188)

---

~~奇怪的题目名~~

---

### 题解 3：题解：AT_ndpc2026_g 口

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-05-15 21:42
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/mxev1jt9

这跟 dp 没有任何关系。建议更改为“【模板】线段树 3.0”。

---

显然你走过的是一段连续的子区间。

考虑你走过的位置如果是 $0$，那么显然你会将其减为 $-1$ 后马上离开；如果不是 $0$，那么你可以一直停留直到把它变成 $0$ 后再离开。

也就是说，如果你经过一个 $a_i=0$ 的位置，你会获得 $-1$ 的贡献；否则，你会获得 $a_i$ 的贡献。要最小化 $\sum\limits_{i=1}^N|A_i-B_i|$ 的值，就相当于求 $\sum\limits_{i=1}^NA_i$ 的值减去原序列一段连续子区间的贡献和的最小值。发现 $\sum\limits_{i=1}^NA_i$ 的值是恒定的，我们只需要最大化原序列一段连续子区间的贡献和即可。发现这就是最大子段和，所以我们可以直接上线段树，然后单点修改、整体求最大子段和即可。

记得开 long long。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
int read(){int x;cin>>x;return x;}
void writen(int x){cout<<x<<endl;}
constexpr int N=100002,mod=998244353;
int n,q,a[N],l[N<<2],r[N<<2],sum[N<<2],maxx[N<<2],lmax[N<<2],rmax[N<<2],summ;
inline void pushup(int id)
{
	sum[id]=sum[id<<1]+sum[id<<1|1],
	maxx[id]=max({maxx[id<<1],maxx[id<<1|1],rmax[id<<1]+lmax[id<<1|1]}),
	lmax[id]=max(lmax[id<<1],sum[id<<1]+lmax[id<<1|1]),
	rmax[id]=max(rmax[id<<1|1],sum[id<<1|1]+rmax[id<<1]);
	return;
}
inline void Build(int id,int tl,int tr)
{
	l[id]=tl,r[id]=tr;
	if(tl==tr)return sum[id]=maxx[id]=lmax[id]=rmax[id]=(a[tl]?a[tl]:-1),void();
	int mid=tl+tr>>1;
	Build(id<<1,tl,mid);
	Build(id<<1|1,-~mid,tr);
	pushup(id);
	return;
}
inline void build(int id,int x,int y)
{
	if(l[id]==r[id])return sum[id]=maxx[id]=lmax[id]=rmax[id]=y,void();
	int mid=l[id]+r[id]>>1;
	if(mid>=x)build(id<<1,x,y);
	else build(id<<1|1,x,y);
	pushup(id);
	return;
}
signed main()
{
	n=read(),q=read();
	for(int i=1;i<=n;i++)a[i]=read(),summ+=a[i];
	Build(1,1,n);
	for(int i=1,x,y;i<=q;i++)
	{
		x=read(),y=read(),summ-=a[x],summ+=y,a[x]=y;
		build(1,x,y?y:-1);
		writen(summ-max(maxx[1],0ll));
	}
	return 0;
}
```

:::

---

### 题解 4：题解：AT_ndpc2026_g 口 / ARIS0_0 - 32

- 作者：小屹0_0（UID 1387277）
- 发布时间：2026-05-07 16:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j4iaaj8i

## 前言

线段树板板题。

[我 DP 呢？](https://www.luogu.com.cn/article/vviu12kg)

## 思路

我们考虑剖析问题的本质。

我们现在要选一个连续区间。

对于 $a_i = 0$ 的点，如果选了，代价是 $1$，否则是 $0$。

对于 $a_i > 0$ 的点，如果选了，代价是 $0$，否则是 $a_i$。

那么我们先假设所有点都不选，代价就是所有 $a_i$ 的和。

然后我们考虑我们如果选了一个 $a_i = 0$，代价会减少 $-1$，如果选了一个 $a_i > 0$，代价会减少 $a_i$。

那么我们想让代价最小，也就是让减去的部分最大，那这不就是最大子段和加单点修改的线段树板板吗？

秒了。

## code

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long
#define pii pair<int, int>
#define piii pair<pii, int>
#define fi first
#define se second
const int N = 1e5 + 5;

namespace ARIS0_0{
	int n, q, a[N], b[N];
	
	struct segment{
		int mx[N << 2], lmx[N << 2], rmx[N << 2], sum[N << 2];
		void pushup(int now){
			lmx[now] = max(lmx[now << 1], sum[now << 1] + lmx[now << 1 | 1]);
			rmx[now] = max(rmx[now << 1 | 1], sum[now << 1 | 1] + rmx[now << 1]);
			mx[now] = max({mx[now << 1], mx[now << 1 | 1], rmx[now << 1] + lmx[now << 1 | 1]});
			sum[now] = sum[now << 1] + sum[now << 1 | 1];
		}
		void modify(int now, int l, int r, int pos, int x){
			if (l == r){
				mx[now] = lmx[now] = rmx[now] = max(0ll, x), sum[now] = x;
				return ;
			}
			int mid = (l + r) >> 1;
			if (pos <= mid) modify(now << 1, l, mid, pos, x);
			else modify(now << 1 | 1, mid + 1, r, pos, x);
			pushup(now);
		}
	} seg;
	
	void init(){
	}
	void solve(){
		cin >> n >> q; int sum = 0;
		for (int i = 1; i <= n; i ++ ){
			int x; cin >> x; a[i] = x, sum += x;
			seg.modify(1, 1, n, i, (x == 0 ? -1 : x));
		}
		while (q -- ){
			int pos, x; cin >> pos >> x;
			sum -= a[pos], a[pos] = x, sum += a[pos];
			seg.modify(1, 1, n, pos, (x == 0 ? -1 : x));
			cout << sum - seg.mx[1] << "\n";
		}
	}
	void single(){ init(), solve(); }
	void multi(){ init(); int T; cin >> T; while (T -- ) solve(); }
	void idmulti(){ init(); int id, T; cin >> id >> T; while (T -- ) solve(); }
};

signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	ARIS0_0::single();
}
// 你听啊秋末的落叶，你听它叹息着离别，只剩我独自领略，海与山 风和月
// ARIS0_0 - 32
```

---

### 题解 5：题解：AT_ndpc2026_g 口

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-05-07 06:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/75jdy7d3

首先回头一定不优，并且如果遇到饥饿值为 $0$ 的肯定是喂一个就跳过，反之肯定喂饱了再走。因此一次操作相当于选定一个区间，最小化区间内 $0$ 的个数与区间外所有数之和。

我们利用线段树进行归并。对于每一个结点，我们记 $w0$ 为区间中 $0$ 的个数，$w1$ 为所有数之和，$w$ 为这个结点的最小代价，$lw$ 为所有**右**端点为该结点右端点的所有区间中的最小代价（即一个结点左边一段不包括在区间内，右边一段包括在区间内），$rw$ 为所有**左**端点为该结点左端点的所有区间的最小代价。当然要是你看不惯，两个变量意义互换也一样。重载一下加号运算，归并时分类讨论更新。

```cpp
inline tree operator + (const tree &x, const tree &y) {
    tree res;
    res.w0 = x.w0 + y.w0;
    res.w1 = x.w1 + y.w1;
    res.w = min({x.w + y.w1, x.w1 + y.w, x.lw + y.rw});
    res.lw = min(x.lw + y.w0, x.w1 + y.lw);
    res.rw = min(x.rw + y.w1, x.w0 + y.rw);
    return res;
}
```


什么？你问为什么 DP Contest 没有 DP？

那我会告诉你：

![](https://cdn.luogu.com.cn/upload/image_hosting/1fpye79f.png)

~~图片转载自[这篇题解](https://www.luogu.com.cn/article/pz0eahbf)。~~

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 1e+5 + 5;
int n, q;
int a[maxn];
struct tree {
    int w0, w1, w, lw, rw;
}t[maxn * 4];
inline tree operator + (const tree &x, const tree &y) {
    tree res;
    res.w0 = x.w0 + y.w0;
    res.w1 = x.w1 + y.w1;
    res.w = min({x.w + y.w1, x.w1 + y.w, x.lw + y.rw});
    res.lw = min(x.lw + y.w0, x.w1 + y.lw);
    res.rw = min(x.rw + y.w1, x.w0 + y.rw);
    return res;
}
inline void pushup(int p) {
    t[p] = t[p * 2] + t[p * 2 + 1];
}
void build(int p, int l, int r) {
    if (l == r) {
        t[p].w0 = a[l] == 0;
        t[p].w1 = a[l];
        t[p].w = t[p].lw = t[p].rw = 0;
        return;
    }
    int mid = (l + r) / 2;
    build(p * 2, l, mid);
    build(p * 2 + 1, mid + 1, r);
    pushup(p);
    // cout << "l: " << l << " r: " << r << " w0: " << t[p].w0 << " w1: " << t[p].w1 << " w: " << t[p].w << " lw: " << t[p].lw << " rw: " << t[p].rw << '\n';
}
void update(int p, int l, int r, int k, int val) {
    if (l == r) {
        t[p].w0 = val == 0;
        t[p].w1 = val;
        // cout << "l: " << l << " r: " << r << " w0: " << t[p].w0 << " w1: " << t[p].w1 << " w: " << t[p].w << " lw: " << t[p].lw << " rw: " << t[p].rw << '\n';
        return;
    }
    int mid = (l + r) / 2;
    if (k <= mid) update(p * 2, l, mid, k, val);
    else update(p * 2 + 1, mid + 1, r, k, val);
    pushup(p);
    // cout << "l: " << l << " r: " << r << " w0: " << t[p].w0 << " w1: " << t[p].w1 << " w: " << t[p].w << " lw: " << t[p].lw << " rw: " << t[p].rw << '\n';
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> q;
    for (int i = 1; i <= n; i++) cin >> a[i];
    build(1, 1, n);
    while (q--) {
        int x, y;
        cin >> x >> y;
        update(1, 1, n, x, y);
        cout << t[1].w << '\n';
    }
    return 0;
}
```

:::

---

### 题解 6：题解：AT_ndpc2026_g 口

- 作者：西江月·定风波（UID 482610）
- 发布时间：2026-08-27 11:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o256yx55

比 EF 都要简单。

不难发现最终走的一定是一段区间，从某一端开始走最优。

代价是：区间外非 $0$ 的总和加上区间内 $0$ 的个数。因为你可以把区间内所有非 $0$ 的人喂掉，但是 $0$ 也必须喂一颗，会产生 $1$ 的贡献。

不妨把 $0$ 看作 $-1$。默认答案是所有非 $0$ 人的总和。

定义 $f_{l, r}$ 表示走区间 $[l, r]$ 最多能让答案减多少。不难发现实际上这个答案就是 $[l, r]$ 区间内的最大子段和。

最大子段和可以维护前缀和、后缀和、区间和、最大子段和拿线段树做。我们只需要单点修全局查即可。千万记住这里的根节点区间和并不等于全局和。因为把 $0$ 改成了 $-1$。

::::info[参考代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n, q, a[100005];
struct SGT_Node{
	int sum, rsum, pre, suf, ans;
	SGT_Node operator + (SGT_Node b){
		SGT_Node res;
		res.rsum = rsum + b.rsum;
		res.sum = sum + b.sum;
		res.pre = max(pre, sum + b.pre);
		res.suf = max(b.suf, b.sum + suf);
		res.ans = max(max(ans, b.ans), suf + b.pre);
		return res;
	}
};
struct sgt{
	SGT_Node tr[400005];
	void pup(int u){
		tr[u] = tr[u << 1] + tr[u << 1 | 1];
	}
	void build(int u, int l, int r){
		if (l == r){
			tr[u].sum = tr[u].pre = tr[u].suf = a[l];
			tr[u].rsum = tr[u].ans = max(0ll, a[l]);
			return;
		}
		int mid = (l + r) >> 1;
		build(u << 1, l, mid);
		build(u << 1 | 1, mid + 1, r);
		pup(u);
	}
	void upd(int u, int l, int r, int pos, int x){
		if (l > pos || r < pos)
			return;
		if (l == r){
			tr[u].sum = tr[u].pre = tr[u].suf = x;
			tr[u].rsum = tr[u].ans = max(0ll, x);
			return;
		}
		int mid = (l + r) >> 1;
		upd(u << 1, l, mid, pos, x);
		upd(u << 1 | 1, mid + 1, r, pos, x);
		pup(u);
	}
	int qry(){
		return tr[1].rsum - tr[1].ans;
	}
}Sgt;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n >> q;
	for (int i = 1; i <= n; i++){
		cin >> a[i];
		if (!a[i])
			--a[i];
	}
	Sgt.build(1, 1, n);
	while (q--){
		int pos, x;
		cin >> pos >> x;
		if (!x)
			--x;
		Sgt.upd(1, 1, n, pos, x);
		cout << Sgt.qry() << "\n";
	}
	return 0;
}
```
::::

---

### 题解 7：AT ndpc G

- 作者：yangyang1000（UID 636442）
- 发布时间：2026-05-05 20:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kxmwrjjn

[AT ndpc 合订本](https://www.luogu.com.cn/article/qmj57c9m)

## G

可行的糖果分配序列必须满足：存在一个 $[l,r]$，使得对于所有 $i\in [l,r]$，$b_i \ge 1$，而其他的 $i$ 都有 $b_i=0$。

所以，对于固定的区间 $[l,r]$，若 $i\in [l,r]$，$b_i=\max(a_i,1)$，否则，$b_i=0$。

于是总代价为 $\sum\limits_{1\le i\le l-1} a_i + \sum\limits_{l\le i\le r}(a_i - max(a_i,1)) + \sum\limits_{r+1\le i\le n} a_i$。

记 $w_i = \begin{cases} A_i, & A_i \ge 1 \\ -1, & A_i = 0 \end{cases}$，此时我们求 $\sum\limits a_i-max(0,\sum\limits_{l\le i\le r} w_i)$ 就是区间 $[l,r]$ 的答案。

此时问题变为单点更新，求区间最大子段和。

动态维护区间 $w_i$ 的和，区间最大前缀和，区间最大后缀和，和区间最大字段和即可通过本题。

时间复杂度 $O(n\log n+q\log n)$。

```cpp
#include<iostream>
using namespace std;
#define int long long
const int N = 1e5 + 5;

int n,q,a[N];

struct node
{
    int sum,l,r,ans;
} t[N*4];

node operator + (node a,node b)
{
    node c = {0,0,0,0};
    c.sum = a.sum + b.sum; c.l = max(a.l,a.sum+b.l); c.r = max(b.r,b.sum+a.r);
    c.ans = max({a.ans,b.ans,a.r+b.l}); return c;
}

int ls(int p) {return p << 1;}
int rs(int p) {return p << 1 | 1;}

void push_up(int p)
{
    t[p] = t[ls(p)] + t[rs(p)];
}

void build(int p,int pl,int pr)
{
    if(pl == pr) {t[p] = {a[pl]-(!a[pl]),a[pl]-(!a[pl]),a[pl]-(!a[pl]),a[pl]-(!a[pl])}; return ;} int mid = (pl + pr) >> 1;
    build(ls(p),pl,mid); build(rs(p),mid+1,pr); push_up(p);
}

void update(int pos,int p,int pl,int pr,int d)
{
    if(pl == pr) {t[p] = {d,d,d,d}; return ;} int mid = (pl + pr) >> 1;
    if(pos <= mid) update(pos,ls(p),pl,mid,d); else update(pos,rs(p),mid+1,pr,d); push_up(p);
}

signed main()
{
    cin >> n >> q; int sum = 0;
    for(int i=1;i<=n;i++) cin >> a[i], sum += a[i];
    build(1,1,n);
    while(q--)
    {
        int i, v; cin >> i >> v;
        sum += (v - a[i]); a[i] = v;
        update(i,1,1,n,v-(v==0));
        cout << sum - max(t[1].ans,0ll) << '\n';
    }
    return 0;
}
```

---

### 题解 8：题解：AT_ndpc2026_g 口

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-05-07 11:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9eua1oyw

首先，来回走不如在原地停留多次，而且从左到右和从右到左走也是一样的，所以我们只会从 $l$ 走到 $r$，途径的点 **至少走 $1$ 次**。我们可以喂饱所有 $a_i>0$ 的人，但会让 $a_i=0$ 的人吃撑。

我们考虑把 $a_i=0$ 的位置改为 $a_i=-1$，对序列做类似小白逛公园的操作，求出最大子段和，用 **修改前的数组和** 减去最大子段和就是答案。

代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define N 400010
#define ls (id<<1)
#define rs (id<<1|1)
#define mid (l+r>>1)
struct node{
	int a,lx,rx,sum;
}sg[N]; int a[N];
void push_up(int id,int l,int r){
	sg[id].lx=max(sg[ls].lx,sg[ls].sum+sg[rs].lx);
	sg[id].rx=max(sg[rs].rx,sg[rs].sum+sg[ls].rx);
	sg[id].a=sg[ls].rx+sg[rs].lx;
	sg[id].a=max(sg[id].a,sg[ls].a);
	sg[id].a=max(sg[id].a,sg[rs].a);
	sg[id].sum=sg[ls].sum+sg[rs].sum;
}node query(int id,int l,int r,int ql,int qr){
	if (ql<=l&&r<=qr) return sg[id];
	if (ql>mid) return query(rs,mid+1,r,ql,qr);
	if (qr<=mid) return query(ls,l,mid,ql,qr);
	node ans,c=query(rs,mid+1,r,ql,qr),b=query(ls,l,mid,ql,qr);
	ans.lx=max(b.lx,b.sum+c.lx);
	ans.rx=max(c.rx,c.sum+b.rx);
	ans.a=b.rx+c.lx;
	ans.a=max(ans.a,b.a);
	ans.a=max(ans.a,c.a);
	ans.sum=b.sum+c.sum;
	return ans;
}void update(int id,int l,int r,int qid,int val){
	if (l==r){
		sg[id].a=sg[id].sum=sg[id].lx=sg[id].rx=val;
		return ;
	}if (qid<=mid) update(ls,l,mid,qid,val);
	else update(rs,mid+1,r,qid,val);
	push_up(id,l,r);
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int n,m,sm=0; cin>>n>>m;
	for (int i=1; i<=n; i++){
		int x; cin>>x; sm+=x; a[i]=x;
		update(1,1,n,i,(x?x:-1));
	}
	for (int i=1; i<=m; i++){
		int x,y;
		cin>>x>>y;
		sm-=a[x]-y; a[x]=y;
		update(1,1,n,x,(y?y:-1));
		cout<<sm-max(0ll,sg[1].a)<<"\n";
	}
	return 0;
} 
```

---

