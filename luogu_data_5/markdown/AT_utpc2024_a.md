# AT_utpc2024_a Array Similarity

- 难度：提高+/省选−（difficulty=5）
- 标签：线段树, 树状数组, 哈希 hashing
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_utpc2024_a

## 题目描述

对于长度相等的数列 $a=(a_1,a_2,\dots,a_n)$ 和 $b=(b_1,b_2,\dots,b_n)$，如果以下条件成立，则称 $a$ 和 $b$ **相似**：

- 对任意 $i=1,2,\dots,n$，若 $a_i = \max(a_1,a_2,\dots,a_i)$ 成立，当且仅当 $b_i = \max(b_1,b_2,\dots,b_i)$ 也成立。

给定一个数列 $(A_1,A_2,\dots,A_N)$，请回答 $Q$ 个询问。对于第 $i$ 个询问，给定整数 $L_{i,1}, R_{i,1}, L_{i,2}, R_{i,2}$，你需要判断数列 $(A_{L_{i,1}}, A_{L_{i,1} + 1}, \dots, A_{R_{i,1}})$ 和 $(A_{L_{i,2}}, A_{L_{i,2} + 1}, \dots, A_{R_{i,2}})$ 是否相似。

## 输入格式

输入按以下格式从标准输入读入：

> $N$  $Q$  $A_1$  $A_2$  $\dots$  $A_N$  $L_{1,1}$  $R_{1,1}$  $L_{1,2}$  $R_{1,2}$  $L_{2,1}$  $R_{2,1}$  $L_{2,2}$  $R_{2,2}$  $\vdots$  $L_{Q,1}$  $R_{Q,1}$  $L_{Q,2}$  $R_{Q,2}$

## 输出格式

输出 $Q$ 行。第 $i$ 行若 $(A_{L_{i,1}}, A_{L_{i,1} + 1}, \dots, A_{R_{i,1}})$ 与 $(A_{L_{i,2}}, A_{L_{i,2} + 1}, \dots, A_{R_{i,2}})$ 相似，输出 `Yes`，否则输出 `No`。

## 样例

### 样例输入 #1

```text
10 6
3 1 4 1 5 9 2 6 5 3
1 3 3 5
1 5 6 10
1 1 9 9
1 9 1 9
1 3 6 8
5 8 7 10
```

### 样例输出 #1

```text
Yes
No
Yes
Yes
No
Yes
```

## 提示

### 样例解释 1

对于第 $1$ 个询问，$(3,1,4)$ 和 $(4,1,5)$ 是相似的。因此，输出 `Yes`。

对于第 $2$ 个询问，$(3, 1, 4, 1, 5)$ 和 $(9, 2, 6, 5, 3)$ 不相似。因此，输出 `No`。

对于第 $3$ 个询问，要注意可能会有 $L_{i,1} = R_{i,1}, L_{i,2} = R_{i,2}$ 的询问。

对于第 $4$ 个询问，也要注意可能会有 $L_{i,1} = L_{i,2}, R_{i,1} = R_{i,2}$ 的询问。

### 数据范围

- 所有输入均为整数
- $1 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq A_i \leq 10^9$
- $1 \leq L_{i,1} \leq R_{i,1} \leq N$
- $1 \leq L_{i,2} \leq R_{i,2} \leq N$
- $R_{i,1}-L_{i,1} = R_{i,2}-L_{i,2}$

由 ChatGPT 5 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_utpc2024_a Array Similarity

- 作者：Risen_Wind（UID 427045）
- 发布时间：2026-09-02 17:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4zixptde

提供一种简单做法。

首先我们可以将题目转化为求两个区间的前缀最大值的位置，然后就可以比较是否相同。

我们考虑什么情况下 $i$ 才会变为前缀最大值，显然若当前区间左端点 $l$ 到 $i$ 之间的所有数都小于等于 $a_i$ 那么 $i$ 就是前缀最大值。反过来，我们就是要找到左边第一个大于 $a_i$ 的位置，这个显然可以用单调栈解决，我们记这个位置为 $L_i$。

那么我们很容易想到若当前区间包含 $i$ 且左端点在 $L_i$ 右边时，第 $i$ 个数就必然是前缀最大值。因此我们可以用扫描线从前到后扫一遍，如果遇到了 $L_i$，就在 $i$ 上打一个标记，如果过了 $i$ 就把标记取了。

最后考虑在已知所有前缀最大值的位置的前提下我们怎么比较两个区间的前缀最大值的位置是否相同。显然我们可以延续上面标记的方法，问题就转化为了两段区间的标记是否相同。这个问题很容易想到用哈希。

因为要支持动态修改每个位置的标记和求哈希，我们可以用线段树或树状数组维护这个东西。

代码：

```cpp
const int N=2e5+6,LG=26,B=23,mod=1e9+7;
struct Query{
	int r,id;
};
int n,q,cnt,a[N],b[N],pw[N],h[N];
vector<Query>v[N];
vector<int>vv[N];
struct seg_tree{
	struct Node{
		int l,r,h;
	}node[N<<2];
	void pushup(int pos,int ls,int rs)
	{
		node[pos].h=(node[ls].h*pw[node[rs].r-node[rs].l+1]%mod+node[rs].h)%mod;
	}
	void build(int l,int r,int pos)
	{
		node[pos].l=l,node[pos].r=r,node[pos].h=0;
		if(l==r)
		{
			node[pos].h=1;
			return;
		}
		int mid=l+r>>1;
		build(l,mid,pos<<1);
		build(mid+1,r,pos<<1|1);
		pushup(pos,pos<<1,pos<<1|1);
	}
	void update(int pos,int x,int y)
	{
		if(node[pos].l==node[pos].r)
		{
			node[pos].h=y;
			return;
		}
		int mid=node[pos].l+node[pos].r>>1;
		if(x<=mid)
		{
			update(pos<<1,x,y);
		}
		else
		{
			update(pos<<1|1,x,y);
		}
		pushup(pos,pos<<1,pos<<1|1);
	}
	int query(int pos,int l,int r)
	{
		if(l>r)
		{
			return 0;
		}
		if(node[pos].l>=l&&node[pos].r<=r)
		{
			return node[pos].h;
		}
		int mid=node[pos].l+node[pos].r>>1,ans=0;
		if(l<=mid)
		{
			ans=query(pos<<1,l,r);
		}
		if(r>mid)
		{
			ans=(ans*pw[min(node[pos].r,r)-mid]%mod+query(pos<<1|1,l,r))%mod;
		}
		return ans;
	}
}tr;
signed main()
{
	n=read(),q=read();
	read(a+1,a+n+1);
	pw[0]=1;
	stack<int>st;
	a[0]=1e18;
	st.push(0);
	for(int i=1;i<=n;i++)
	{
		pw[i]=pw[i-1]*B%mod;
		while(a[st.top()]<=a[i])
		{
			st.pop();
		}
		vv[st.top()+1].push_back(i);
		st.push(i);
	}
	for(int i=1;i<=q;i++)
	{
		v[read()].push_back((Query){read(),i});
		v[read()].push_back((Query){read(),i});
	}
	memset(h,-1,sizeof(h));
	tr.build(1,n,1);
	for(int i=1;i<=n;i++)
	{
		for(auto j:vv[i])
		{
			tr.update(1,j,2);
		}
		for(auto j:v[i])
		{
			int s=tr.query(1,i+1,j.r);//开头的那个数不用算
			if(h[j.id]==-1)//如果还没有哈希值
			{
				h[j.id]=s;
			}
			else//否则比较两个哈希值
			{
				h[j.id]=(h[j.id]==s);
			}
		}
	}
	for(int i=1;i<=q;i++)
	{
		write(h[i]?"Yes\n":"No\n");
	}
	return 0;
}
```

---

### 题解 2：题解：AT_utpc2024_a Array Similarity

- 作者：jinfanhao（UID 1059603）
- 发布时间：2026-08-30 18:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cyo4a2xl

## 题意解释

给定序列 $A$，对于任意区间 $\left[l,r\right]$，我们要得出每个位置 $i$ 是否为该区间从 $l$ 开始的前缀最大值，即是否满足：$A_i= \max \left ( A_l,A_{l+1},\cdots,A_i \right )$。\
这两个区间相似，仅当它们对应的这一串 01 序列 $($ 长度相同 $）$ 完全相同。

## 思路

在这里可以用“左边最近更大值”表示前缀最大值，对于每个位置 $i$，定义 $pre_i$ 为左边最近且值严格大于 $A_i$ 的位置，若不存在则 $pre_i=0$。\
那么在一个区间 $\left[l,r\right]$ 内，位置 $i$ 是前缀最大值，当且仅当 $pre_i<l$，而这一部分，我们可以用一个单调栈来处理，最后只需要判断每个 $i\in\left[l,r\right]$ 中 $pre_i<l$ 是否成立。\
这时我们需要快速比较两个区间的这种 01 序列是否相同。\
那么就有 $Ha\left(l,r\right)=\sum_{i=l}^{r} \left[pre_i<l\right]\cdot base^{i-l}$。\
这样，两个区间相似当且仅当它们长度相同且 $Ha\left(l_1,r_1\right)=Ha\left(l_2,r_2\right)$。\
最后我们要将所有询问离线处理，按左端点 $l$ 从小到大扫描。\
维护一个树状数组，当扫描到左端点 $L$ 时，我们将所有满足 $pre_i<L$ 的位置 $i$ 加入树状数组，权值为 $base^i$。注意：随着 $L$ 增大，越来越多的 $pre_i$ 会满足条件，所以需要逐步加入。\
对于每个询问的区间 $\left[l,r\right]$，再扫描到左端点 $l$ 时查询树状数组中区间 $\left[l,r\right]$ 的和，再乘以 $base^{-l}$ 归一化，得到标准哈希值。
总复杂度 $O\left ( \left ( n+q \right )\log_{2}{n} \right )$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+10,mod1=1e9+7,mod2=998244353,base=131;
int n,m,op[N],pw1[N],pw2[N],invpw1[N],invpw2[N],pre[N],x[N],y[N],l_1[N],r_1[N],l_2[N],r_2[N],len1[N],len2[N];
vector<int> vec[N];
stack<int> st;
struct query{
    int r,key,col;
};
vector<query> qs[N];
int qpow(int x,int y,int mod){
    int sum=1;
    while(y){
        if(y&1)sum=sum*x%mod;
        x=x*x%mod;
        y>>=1;
    }
    return sum;
}
int lowbit(int x){
	return x&-x;
}
void add(int pos,int v1,int v2){
    v1%=mod1; v2%=mod2;
    if(v1<0) v1+=mod1;
    if(v2<0) v2+=mod2;
    for(int i=pos;i<=n;i+=lowbit(i)){
        x[i]=(x[i]+v1)%mod1;
        y[i]=(y[i]+v2)%mod2;
    }
}
pair<int,int> sum(int pos){
    int s1=0,s2=0;
    for(int i=pos;i>0;i-=lowbit(i)){
        s1=(s1+x[i])%mod1;
        s2=(s2+y[i])%mod2;
    }
    return {s1,s2};
}
pair<int,int> f(int l,int r){
    pair<int,int> L=sum(l-1), R=sum(r);
    return {(R.first-L.first+mod1)%mod1, (R.second-L.second+mod2)%mod2};
}
signed main(){
    scanf("%lld%lld",&n,&m);
    for(int i=1;i<=n;i++) scanf("%lld",&op[i]);
    pw1[0]=pw2[0]=invpw1[0]=invpw2[0]=1;
    int inv1=qpow(base,mod1-2,mod1),inv2=qpow(base,mod2-2,mod2);
    for(int i=1; i<=n; ++i){
        pw1[i]=pw1[i-1]*base%mod1;
        pw2[i]=pw2[i-1]*base%mod2;
        invpw1[i]=invpw1[i-1]*inv1%mod1;
        invpw2[i]=invpw2[i-1]*inv2%mod2;
    }
    for(int i=1; i<=n; ++i){
        while(st.size() && op[st.top()]<=op[i])st.pop();
        pre[i]=st.size()?st.top():0;
        st.push(i);
    }
    for(int i=1; i<=n; ++i) vec[pre[i]].push_back(i);
    for(int i=1; i<=m; ++i){
        int l1,r1,l2,r2;
        scanf("%lld%lld%lld%lld",&l1,&r1,&l2,&r2);
        len1[i]=r1-l1+1;
        len2[i]=r2-l2+1;
        qs[l1].push_back({r1,i,1});
        qs[l2].push_back({r2,i,2});
    }
    for(int i=1; i<=n; ++i){
        for(int pos:vec[i-1])add(pos,pw1[pos],pw2[pos]);
        for(auto qu:qs[i]){
            int r=qu.r, id=qu.key, col=qu.col;
            pair<int,int> h=f(i,r);
            int h1=h.first*invpw1[i]%mod1;
            int h2=h.second*invpw2[i]%mod2;
            if(col==1){
                l_1[id]=h1;
                r_1[id]=h2;
            }else{
                l_2[id]=h1;
                r_2[id]=h2;
            }
        }
    }
    for(int i=1; i<=m; ++i){
        if(len1[i]!=len2[i]){
            puts("No");
            continue;
        }
        if(l_1[i]==l_2[i] && r_1[i]==r_2[i]) puts("Yes");
        else puts("No");
    }
    return 0;
}
```

---

