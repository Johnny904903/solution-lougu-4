# AT_aalc001_o 最小値

- 难度：省选/NOI−（difficulty=6）
- 标签：线段树, 笛卡尔树, 分类讨论, 单调栈
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aalc001_o

## 题目描述

给定一个长度为 $N$ 的非负整数序列 $A=(A_1,A_2,\ldots,A_N)$。

请处理 $Q$ 个查询。每个查询给定两个整数 $l, r$。请计算：

$$
\sum_{l \leq s \leq t \leq r} \min(A_s, A_{s+1},\ldots, A_t)
$$

## 输入格式

输入由标准输入给出，格式如下：

> $N$   $Q$   $A_1$   $A_2$   $\ldots$   $A_N$   $\mathrm{query}_1$   $\mathrm{query}_2$   $\vdots$   $\mathrm{query}_Q$

每个查询格式如下：

> $l$   $r$

## 输出格式

输出共 $Q$ 行。第 $i$ 行输出第 $i$ 个查询的答案。

## 样例

### 样例输入 #1

```text
4 4
3 1 4 2
1 1
1 2
2 4
1 4
```

### 样例输出 #1

```text
3
5
11
17
```

### 样例输入 #2

```text
5 3
5 2 7 1 4
2 4
1 3
3 5
```

### 样例输出 #2

```text
14
20
15
```

### 样例输入 #3

```text
6 4
0 1000000 2 999999 3 4
1 6
2 5
2 2
4 6
```

### 样例输出 #3

```text
2000031
2000017
1000000
1000015
```

## 提示

### 样例解释 1

对于查询 $1$，仅需考虑 $s=t=1$ 的情形，答案为 $3$。

对于查询 $2$，$ (s,t)=(1,1),(1,2),(2,2) $ 的最小值分别为 $3,1,1$，因此答案是 $5$。

### 数据范围

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $0 \leq A_i \leq 10^6$
- $1 \leq l \leq r \leq N$
- 输入中的所有数值均为整数。

由 ChatGPT 5 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_aalc001_o 最小値

- 作者：zifeiwoye（UID 1387250）
- 发布时间：2026-10-14 18:37
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/rtef9r1n

来个 $O(n+q)$ 的做法。AT 题解的 $O(n+q\log n)$ 带 $27$ 倍常数还是拉完了。

暴力是枚举区间，统计最小值，这个优化是困难的，正难则反，考虑维护每个最小值对于询问的贡献。对于每一个数，其贡献范围指的其最左边小于这个数的右边位置 $l_i$ 到最右边小于这个数的左边位置 $r_i$。这个用单调栈维护出来是不难的。其对于全局的贡献是 $a_i\cdot (i-l_i+1)\cdot(r_i-i+1)$。

考虑一个区间查询，其不能套用全局查询的原因是对于一些区间，其左右端点超出了区间，不难发现，这些收到影响的区间都是位于笛卡尔树上的同一条左右链上的。

对于区间 $[L,R]$ 考虑维护这差值：每一个点左链差的贡献是 $a_i\cdot(r_i-i+1)\cdot(L-l_i)$。于是维护一个左链上的 $\sum a_i\cdot(r_i-i+1)$ 和 $\sum a_i\cdot l_i\cdot(r_i-i+1)$，分别记为 $p_i,q_i$。一个左链差的贡献就是 $q_{\operatorname{lca}(L,R)}-q_l+L\cdot(p_{\operatorname{lca}(L,R)}-p_l)$。右链同理。$\operatorname{lca}(L,R)$ 是 $L$ 和 $R$ 在笛卡尔树上的最近公共祖先。

这还没完，不难发现，$\operatorname{lca}(L,R)$ 的贡献被额外减了，所以要加上 $a_{\operatorname{lca}(l,r)}\cdot(L-l_{\operatorname{lca}(L,R)})\cdot(R-r_{\operatorname{lca}(L,R)})$。我们就做完了这题。

上个四毛子即可做到 $O(n+q)$ 了。

---

### 题解 2：题解：AT_aalc001_o 最小値

- 作者：BennyT（UID 962598）
- 发布时间：2026-12-09 21:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9qschk1w

# AT\_aalc001\_o 最小值 题解

一个十分无脑的暴力分讨二位偏序做法？

首先单调栈预处理出每个点 $i$ 的 $a_i$ 作为最小值时最左 / 右侧端点可以延伸到哪里的 $L_i,R_i$，然后考虑一个点 $i$ 对询问区间 $x,y$ 的贡献。

要开始雷霆分讨了（以下简称 $L_i,R_i$ 为 $l,r$）：

- $l \le x \le i,i \le y \le r:a_i\times(i-(x-1))\times((y+1)-i)=-(a_i\times i^2)+(a_i\times i)\times(x+y)-a_i\times(x-1)(y+1)$

- $l \le x \le i,r<y:a_i\times(i-(x-1))\times(r-i+1)=(a_i\times i\times(r-i+1))-(a_i\times(r-i+1))\times(x-1)$

- $x<l,i \le y \le r:a_i\times(i-l+1)\times(y-i+1)=-(a_i\times(i-1)\times(i-l+1))+(a_i\times(i-l+1))\times y$

- $x<l,r<y:a_i\times(i-l+1)\times(r-i+1)$

然后就可以开 8 棵 BIT 维护了（实际上不用开那么多~~因为我懒~~）。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,q,stk[200010],sti,L[200010],R[200010];
ll a[200010];
int lowbit(int x){
	return x&(-x);
}
struct B{
	ll tr[200010];
	void add(int x,ll v){
		for(int i=x;i<=n;i+=lowbit(i))tr[i]+=v;
	}
	ll find(int x){
		ll ans=0;
		for(int i=x;i;i-=lowbit(i))ans+=tr[i];
		return ans;
	}
}tr[8];
struct C{//储存点的修改 
	int l,r;
	ll i;
	int op;
};
ll ans[200010];
struct Q{//储存询问 
	ll y;
	int id;
};
vector<C> ch[200010],ch2[200010],ch3[200010],ch4[200010];
vector<Q> qu[200010];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int i=1;i<=n;i++){ 
		while(sti&&a[i]<a[stk[sti]]){
			R[stk[sti--]]=i-1;
		}
		if(sti)L[i]=stk[sti]+1;
		else L[i]=1;
		stk[++sti]=i;
	}
	while(sti)R[stk[sti--]]=n;
	for(int i=1;i<=n;i++){//单调栈预处理 
		ch[L[i]].push_back({i,R[i],i,1});
		ch[i+1].push_back({i,R[i],i,-1}); 
		ch2[L[i]].push_back({R[i]+1,n,i,1});
		ch2[i+1].push_back({R[i]+1,n,i,-1});
		ch3[1].push_back({i,R[i],i,1});
		ch3[L[i]].push_back({i,R[i],i,-1});
		ch4[1].push_back({R[i]+1,n,i,1});
		ch4[L[i]].push_back({R[i]+1,n,i,-1});
	}
	for(int i=1,x,y;i<=q;i++){
		cin>>x>>y;
		qu[x].push_back({y,i});
	}
	for(int i=1;i<=n;i++){//二位偏序 
		for(C j:ch[i]){
			tr[0].add(j.l,j.op*(-j.i*j.i)*a[j.i]);
			tr[0].add(j.r+1,j.op*(j.i*j.i)*a[j.i]);
			tr[1].add(j.l,j.op*(j.i)*a[j.i]);
			tr[1].add(j.r+1,j.op*(-j.i)*a[j.i]);
			tr[2].add(j.l,j.op*(a[j.i]));
			tr[2].add(j.r+1,j.op*(-a[j.i]));
		}
		for(C j:ch2[i]){
			tr[3].add(j.l,j.op*(j.i*(R[j.i]-j.i+1))*a[j.i]);
			tr[3].add(j.r+1,j.op*(-j.i*(R[j.i]-j.i+1))*a[j.i]);
			tr[4].add(j.l,j.op*(-(R[j.i]-j.i+1))*a[j.i]);
			tr[4].add(j.r+1,j.op*((R[j.i]-j.i+1))*a[j.i]);
		}
		for(C j:ch3[i]){
			tr[5].add(j.l,j.op*(j.i-L[j.i]+1)*a[j.i]);
			tr[5].add(j.r+1,j.op*(-(j.i-L[j.i]+1))*a[j.i]);
			tr[6].add(j.l,j.op*(-(j.i-1)*(j.i-L[j.i]+1))*a[j.i]);
			tr[6].add(j.r+1,j.op*((j.i-1)*(j.i-L[j.i]+1))*a[j.i]);
		}
		for(C j:ch4[i]){
			tr[7].add(j.l,j.op*((j.i-L[j.i]+1)*(R[j.i]-j.i+1))*a[j.i]);
			tr[7].add(j.r+1,j.op*(-(j.i-L[j.i]+1)*(R[j.i]-j.i+1))*a[j.i]);
		}
		for(Q j:qu[i]){
			ans[j.id]+=tr[0].find(j.y)+tr[1].find(j.y)*(i+j.y)+tr[2].find(j.y)*(1-i)*(j.y+1);
			ans[j.id]+=tr[3].find(j.y)+tr[4].find(j.y)*(i-1);
			ans[j.id]+=tr[5].find(j.y)*j.y+tr[6].find(j.y);
			ans[j.id]+=tr[7].find(j.y);
		}
	}
	for(int i=1;i<=q;i++){
		cout<<ans[i]<<'\n';
	}
	return 0;
}
```

---

### 题解 3：题解：AT_aalc001_o 最小値

- 作者：RpUtl（UID 731650）
- 发布时间：2026-10-19 09:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cjkafpoh

诶，线段树大赛怎么能写线段树呢？

但是线性做法已经有人讲过了，那我还是讲讲线段树做法吧。感觉线段树做法要比线性做法还要复杂一些。

把所有询问按照右端点排序，然后扫描右端点 $r$，并维护一个后缀最小值的单调栈。

设 $w_r(l)$ 表示扫描到了 $r$，区间 $[l,r]$ 的最小值。当 $r-1\to r$ 时，先令 $w_{r}(l)\gets w_{r-1}(l)$。加入 $a_r$ 后，会弹掉单调栈栈顶的几个元素，同时会对 $w_{r}(x)$ 做若干段区间加法。

每个元素只会在入栈和出栈的时候贡献区间加，所以区间加个数是 $O(n)$ 个。同时维护 $h_i=\sum_{j\ge i}w_{j}(i)$，即 $w$ 在 $i$ 取值的历史和。

问题变成区间加区间历史和，这是一个非常经典的问题。可以做到 $O((n+q)\log n)$。

::::info[做法]

对于长度为 $n$ 的数组 $A$，区间加，设 $C$ 为 $A$ 的历史和，三个操作。

- 对 $A$ 区间加 $v$。

- $\forall i\in [1,n]$，$C_i\gets C_i+A_i$。

- 对 $C$ 区间和。

设第二种操作的次数为 $T$。维护辅助数组 $B=C_i-A_i\times T$。

对于操作 $1$，相当于对 $B$ 区间加 $-v\times T$。

对于操作 $2$，相当于 $T\gets T+1$。

对于操作 $3$，相当于求 $A,B$ 的区间和。

使用朴素的懒标记线段树即可。

::::

[submissions](https://atcoder.jp/contests/aalc001/submissions/80187109)。如有错误，请指出。

---

