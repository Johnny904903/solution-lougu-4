# AT_arc203_d [ARC203D] Insert XOR

- 难度：省选/NOI−（difficulty=6）
- 标签：线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc203_d

## 题目描述

有一个由 $0$ 和 $1$ 组成的长度为 $N$ 的整数序列 $A=(A_1,A_2,\dots,A_N)$。现在有 $Q$ 个查询。第 $q$ 个查询如下：

- 给定一个 $1$ 到 $N$ 之间的整数 $i_q$。将 $A_{i_q}$ 的值从 $0$ 变为 $1$，或从 $1$ 变为 $0$。

每处理完一个查询后，请回答以下问题：

> 考虑所有满足下述条件的 $0$ 和 $1$ 组成的数列 $B=(B_1,B_2,\dots,B_{|B|})$：
>
> - 可以对 $B$ 进行任意次如下操作，使其变为序列 $A$：
>   - 选择一个 $1$ 到 $|B|-1$ 之间的整数 $i$。
>   - 在 $B_i$ 和 $B_{i+1}$ 之间插入 $B_i\oplus B_{i+1}$。
>
> 总是存在满足条件的 $B$。请输出所有可能的 $|B|$ 的最小值。

## 输入格式

输入按以下格式从标准输入读入：

> $N$ $A_1$ $A_2$ $\dots$ $A_N$ $Q$ $i_1$ $i_2$ $\vdots$ $i_Q$

## 输出格式

请输出共 $Q$ 行答案。第 $q$ 行输出处理完第 $q$ 个查询后的问题答案。

## 样例

### 样例输入 #1

```text
3
0 0 0
2
1
2
```

### 样例输出 #1

```text
3
2
```

### 样例输入 #2

```text
8
0 1 0 0 1 1 1 0
3
1
4
1
```

### 样例输出 #2

```text
5
2
3
```

## 提示

### 数据范围

- $3 \leq N \leq 2 \times 10^5$
- $0 \leq A_i \leq 1$
- $1 \leq Q \leq 5 \times 10^5$
- $1 \leq i_q \leq N$
- 输入的所有数均为整数

### 样例解释 1

当 $A=(1,0,0)$ 时，$|B|$ 取 $B=(1,0,0)$ 时最小。  
当 $A=(1,1,0)$ 时，$|B|$ 取 $B=(1,0)$ 时最小。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：AT_arc203_d の题解

- 作者：aaron0919（UID 818165）
- 发布时间：2025-08-04 22:11
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/3qeb00dz

# AT_arc203_d の题解

[挂个博客先，博客访问更佳！！！](https://aaron20100919.github.io/display/summary/arc.html)

死磕 C 然后没想到有长为 $H+W$ 的路径于是挂了。

## 题意

给定一个由 $0$ 和 $1$ 组成的长度为 $N$ 的序列 $A$，处理 $Q$ 次查询。每次查询翻转 $A$ 中一个位置的数值。每次查询后，求满足条件的最小序列 $B$ 的长度：通过多次在 $B$ 的相邻元素间插入它们的异或结果，最终能得到当前的 $A$ 序列。

## 分析

考虑倒着删数。

首先特判掉全为 $1$ 的情况，然后就有以下情况：

1. $1,1$ 很显然前后至少有一个 $0$ 就可以删掉一个 $1$；
2. $0,0,\dots,0$ 若干个 $0$ 中间的显然可以删；
3. $1,0,1$ 前后至少有一个 $0$ 就可以删掉一个 $0$ 和一个 $1$。

## 实现

我们这样定义 $A_i$ 的贡献（与上面一一对应）：

$$
\begin{cases}
-1 & \text{if } A_{i-1}=1\land A_i=1 \\
-1 & \text{if } A_{i-1}=0\land A_i=0 \land A_{i+1}=0 \\
-2 & \text{if } A_{i-1}=1\land A_i=0 \land A_{i+1}=1 \\
\end{cases}
$$

为什么 $1,0,1$ 的贡献是 $-2$，因为后面那个 $1$ 并不会经过情况一造成贡献，于是就加进 $0$ 的贡献。

注意到 $1,0,1$ 的情况并没有考虑到只有一个 $0$，所以如果答案减成了 $1$ 就要输出 $2$。

## code

[代码自取。](https://atcoder.jp/contests/arc203/submissions/68205906)

---

### 题解 2：题解：AT_arc203_d [ARC203D] Insert XOR

- 作者：Eddie08012026（UID 958228）
- 发布时间：2025-12-11 17:08
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/lunsgybt

## 分析
做这题的时候借鉴了一片题解，但觉得讲的不够详细，因此来写一篇。

将问题转化为最多能删多少数。

如果一个序列全是 $1$，答案为 $n$，这个做法需要特判这一情况。

一个序列只有 $1$ 个 $0$，答案为 $2$，这个做法也需要特判。

现在，能造成贡献仅有三种情况：

1. $a_{i-1}=a_i=1$，且前后至少有一个 $0$，可以删掉一个 $1$。

2. $a_{i-1}=a_i=a_{i+1}=0$，可以删掉 $i$。

3. $a_{i-1}=1,a_i=0,a_{i+1}=1$，此时可以删掉 $i$，并转化为情况 $1$。

因为特判后至少会有两个 $0$，所以情况 $1$ 总能带来 $1$ 的贡献（这两个 $1$ 旁边的 $1$ 都可以借助旁边的第一个 $0$ 删掉）。同理情况 $3$ 删掉中间的 $0$ 后也能借助剩下的 $0$ 删掉其中一个 $1$，贡献为 $2$。

因此情况 $1,2,3$ 的贡献分别是 $1,1,2$。

修改时 $x$ 先减去 $x-1,x,x+1$ 的贡献，修改后再加上即可。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[200005],ans,cnt;
int get(int x){
	if(x<1||x>n)return 0;
	if(a[x]==1){
		return a[x-1]==1;
	}else {
		if(a[x-1]==0&&a[x+1]==0)return 1;
		if(a[x-1]==1&&a[x+1]==1)return 2;
	}
	return 0; 
} 
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin>>n;
    ans=n;
    a[0]=a[n+1]=2;
    for(int i=1;i<=n;i++){
    	cin>>a[i];
    	cnt+=a[i];
	}
	for(int i=1;i<=n;i++)ans-=get(i); 
//	cout<<ans<<'\n';
	int q;
	cin>>q;
	while(q--){
		int x;
		cin>>x;
		ans+=get(x)+get(x-1)+get(x+1);
		cnt-=a[x],a[x]^=1,cnt+=a[x];
		ans-=get(x)+get(x-1)+get(x+1);
		if(cnt==n){ 
			cout<<n<<"\n";
		}else if(cnt==n-1){
			cout<<"2\n";
		}else cout<<max(2,ans)<<'\n';
	}
	return 0;
}
/*
01001110
*/
```

---

### 题解 3：题解：AT_arc203_d [ARC203D] Insert XOR

- 作者：FS_NEO（UID 537654）
- 发布时间：2025-12-16 08:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/prcoarea

一道需要仔细分讨的题。

***

首先，我们发现，$B$ 序列中间一定有一长串 $00100100100 \ldots$，长度与 $A$ 中连续 $0$ 不少于两个的段数有关。设这样的段数有 $t$ 段，对答案的贡献则为 $3*t-1$。

接下来考虑两侧。对 $A$ 首尾分讨，这里以开头举例：

* 若 $A_1 = 0, A_2 = 1$，答案加 $2$；
* 否则，答案加 $1$。

特别的，$t=0$ 时需要单独讨论：

* 若 $A_1 = 0, A_n = 0$，答案为 $3$；
* 否则，答案为 $2$。

为了方便实现代码，我统计的是 $100$ 子段数量。

```cpp
/*

		2025.12.14

  * Happy Zenith Noises *

*/
#include<bits/stdc++.h>
#define int long long
#define fi first
#define se second
#define pb push_back
#define RG register
using namespace std;
typedef pair<int,int>P;
typedef pair<int,P>PP;
const int MAXN=1000005;
const double eps=1e-15;
int n,m,a[MAXN],s;
struct node{
	int l,r,w;
}tree[MAXN*4];
void up(int x){
	tree[x].w=tree[x*2].w+tree[x*2+1].w;
	int l=tree[x].l,r=tree[x].r,mid=(l+r)>>1;
	if(mid+2<=r)tree[x].w+=(a[mid]==1&&a[mid+1]==0&&a[mid+2]==0);
	if(mid-1>=l)tree[x].w+=(a[mid-1]==1&&a[mid]==0&&a[mid+1]==0);
}
void build(int x,int l,int r){
	tree[x].l=l,tree[x].r=r;
	if(l==r)return ;
	int mid=(l+r)>>1;
	build(x*2,l,mid);build(x*2+1,mid+1,r);
	up(x);
}
void add(int x,int l){
	if(tree[x].l==tree[x].r)return ;
	int mid=(tree[x].l+tree[x].r)>>1;
	if(l<=mid)add(x*2,l);
	else add(x*2+1,l);
	up(x);
}
int cal(){
	if(s==0)return 2;
	if(s==n)return n;
	int t=tree[1].w,ans;
	if(a[1]==0&&a[2]==0)t++;
	if(t==0){
		if(a[1]==0&&a[n]==0)return 3;
		return 2;
	}
	ans=t*3-1;
	
	if(a[1]==1&&a[2]==0)ans++;
	if(a[1]==1&&a[2]==1)ans++;
	if(a[1]==0&&a[2]==1)ans+=2;
//	cout<<"?"<<t<<" "<<ans<<"\n";
	if(a[n]==1&&a[n-1]==0)ans++;
	if(a[n]==1&&a[n-1]==1)ans++;
	if(a[n]==0&&a[n-1]==1)ans+=2;
	if(n==3&&a[1]==0&&a[2]==1&&a[3]==0)ans--;
	return ans;
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i],s+=a[i];
	build(1,1,n);
	cin>>m;
	while(m--){
		int x;cin>>x;s-=a[x];a[x]=1-a[x];s+=a[x];
		add(1,x);
		cout<<cal()<<'\n';
	}
	return 0;
}
```

---

### 题解 4：题解：AT_arc203_d [ARC203D] Insert XOR

- 作者：xyz105（UID 223100）
- 发布时间：2025-08-04 09:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/iyxrkvix

$$\begin{Bmatrix}\color{red}\LARGE\bold{Solution}\\\normalsize\texttt{No.020 }\bold{AT\_arc203\_d}\end{Bmatrix}\times\footnotesize\texttt{ By Xyz105}$$


### 题目描述

给定一串长度为 $N$ 的 $\texttt{01}$ 序列 $A$。有如下问题：
> 另有一串 $\texttt{01}$ 序列 $B$（下标从 $1$ 开始编号）。可以对其进行任意次操作，每次选取一个 $i\isin [1,|B|)$，在 $B_i$ 和 $B_{i+1}$ 之间插入 $B_i \oplus B_{i+1}$。  
> 在 $B$ 能经过上述操作变换得到 $A$ 的前提下，求出 $|B|$ 的最小值。

现有 $Q$ 次询问。每次询问会反转 $A$ 的其中一个数，同时要求输出上述问题的答案。$3\le N\le 2\times 10^5，Q\le 5\times 10^5$。


### 解题思路

一步一步来。

> **引理 1**
>
> $A$ 中每个长度为 $x$ 的 $\texttt{0}$ 连通块，都**只能**由 $B$ 中对应的长度为 $y$ 的 $\texttt{0}$ 连通块变换得到。其中 $x\ge y\ge 2$。
>
> 证明显然，掺入任何一个 $\texttt{1}$ 都不行。

> **引理 2**
>
> 形如 $\texttt{1...10}$ 的串，可以只从 $\texttt{10}$ 开始变换得到。其中“$\texttt{...}$”是任意长度的 $\texttt{01}$ 串（当然可以是空串），且**不包括**任何长度 $\ge 2$ 的 $\texttt{0}$ 连通块。
>
> 构造方式为，先将 $\texttt{10}$ 变换成 $\texttt{11}\underbrace{\texttt{.....}}_{\texttt{many '1's}}\texttt{110}$，使得 $\texttt{1}$ 的数量符合要求；再在某些 $\texttt{11}$ 之间插入 $\texttt{0}$ 即可。
>
> 注：对称情况同理。

> **引理 3**
>
> 形如 $\underbrace{\textcolor{red}{\texttt{00..0}}\textcolor{blue}{\texttt{...}}\textcolor{red}{\texttt{00..0}}\textcolor{blue}{\texttt{...}}}_{\texttt{(repetitive)}}\textcolor{red}{\texttt{00..0}}$ 的串，其**最短**能从 $\underbrace{\texttt{001001}}_{\texttt{(repetitive)}}\texttt{00}$ 变换得到。  
> 其中标红的 $\textcolor{red}{\texttt{00..0}}$ 是长度 $\ge 2$ 的 $\texttt{0}$ 连通块，每个连通块相对应地由长度 $=2$ 的 $\texttt{00}$ 生成（**引理 1**）。  
> 标蓝的 $\textcolor{blue}{\texttt{...}}$ 是任意长度的 $\texttt{01}$ 串，且**不包括**任何长度 $\ge 2$ 的 $\texttt{0}$ 连通块（并且头尾两端的字符必须是 $\texttt{1}$）。可由对应的 $\texttt{1}$ 跟其旁边的 $\texttt{00}$ 生成（**引理 2**）。

> **引理 4**
>
> 形如 $\textcolor{green}{\texttt{0}}\textcolor{blue}{\texttt{...}}\textcolor{red}{\texttt{00..0}}$ 的串，其**最短**能从 $\texttt{0100}$ 变换得到；  
> 形如 $\textcolor{green}{\texttt{1}}\textcolor{blue}{\texttt{...}}\textcolor{red}{\texttt{00..0}}$ 的串，其**最短**能从 $\texttt{100}$ 变换得到。  
> 其中 $\textcolor{red}{\texttt{00..0}}$ 和 $\textcolor{blue}{\texttt{...}}$ 意义同 **引理 3**。
>
> 注：对称情况同理。

综上所述，我们可以**分类讨论**出，在**没有修改操作**的情况下题干所述问题的答案。
- 若 $A$ 串**包含**长度 $\ge 2$ 的 $\texttt{0}$ 连通块，则 $A$ 一定形如 $\textcolor{green}{\texttt{....}}\underbrace{\textcolor{red}{\texttt{00..0}}\textcolor{blue}{\texttt{...}}\textcolor{red}{\texttt{00..0}}\textcolor{blue}{\texttt{...}}}_{\texttt{(repetitive)}}\textcolor{red}{\texttt{00..0}}\textcolor{green}{\texttt{....}}$。  
  将答案 $\text{ans}$ 初值设为 $($ $\textcolor{red}{\texttt{00..0}}$ 的个数 $)\times 3-1$，也就是**去掉头尾两端**的“$\textcolor{green}{\texttt{....}}$”后对应 $\underbrace{\texttt{001001}}_{\texttt{(repetitive)}}\texttt{00}$ 的长度（**引理 3**）。  
  接着讨论**头部**的“$\textcolor{green}{\texttt{....}}$”对答案的贡献。
  - 若 $\textcolor{green}{\texttt{....}}$ 为空串，则对 $\text{ans}$ 没有贡献；
  - 若 $\textcolor{green}{\texttt{....}}$ 不为空串，则显然要求其末尾字符为 $\texttt{1}$。
    - 若其开头字符为 $\texttt{0}$，则对 $\text{ans}$ 造成 $2$ 的贡献（**引理 4**）；
    - 若其开头字符为 $\texttt{1}$，则对 $\text{ans}$ 造成 $1$ 的贡献（**引理 4**）。
  
  **尾部**的“$\textcolor{green}{\texttt{....}}$”对答案的贡献同理。
- 若 $A$ 串**不包含**长度 $\ge 2$ 的 $\texttt{0}$ 连通块，则有：
  - 若 $A$ 串为全 $1$ 串，则 $\text{ans}=n$；
  - 反之若 $A$ 串的开头跟末尾字符均为 $\texttt{0}$，则 $\text{ans}=3$（由 $\texttt{010}$ 生成）；
  - 反之若 $A$ 串的开头跟末尾字符均为 $\texttt{1}$，则 $\text{ans}=2$（由 $\texttt{11}$ 生成）；
  - 反之则 $\text{ans}=2$（由 $\texttt{01}$ 或 $\texttt{10}$ 生成）。
  
  生成构造方式不难想出。

现在要引入**修改操作**。可以考虑使用**线段树**，需要维护的信息为（仅供参考）：
- 长度 $\ge 2$ 的 $\texttt{0}$ 连通块的个数；
- 长度 $\ge 2$ 的 $\texttt{0}$ 连通块的 第一次 和 最后一次 出现的位置；
- $\texttt{1}$ 的总个数（方便处理 全 $1$ 串 的情况）；
- 开头 和 末尾 的字符。

到这里就做完了，总码量不算大。


### 参考代码

~~赛时吃了一发罚时。~~ [Submission on AtCoder](https://atcoder.jp/contests/arc203/submissions/68197201)。

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MAXN = 2e5 + 10, INF = 0x3f3f3f3f;

int n, q, a[MAXN];

#define left (u << 1)
#define right ((u << 1) | 1)

struct node{
	int res, posl = INF, posr = -INF, cnt1 = 0;
	bool pre, lst;
}t[MAXN << 2];

inline void push_up(node &u, node &lch, node &rch, int l, int r)
{
	int mid = (l + r) >> 1;
	u.cnt1 = lch.cnt1 + rch.cnt1;
	u.pre = lch.pre, u.lst = rch.lst;
	u.posl = min(lch.posl, rch.posl), u.posr = max(lch.posr, rch.posr);
	(!lch.lst && !rch.pre) && (u.posl = min(u.posl, mid), u.posr = max(u.posr, mid + 1));
	if (lch.posr == mid && rch.posl == mid + 1)
		u.res = lch.res + rch.res - 1;
	else if (lch.posr != mid && rch.posl == mid + 1)
		u.res = lch.res + rch.res;
	else if (lch.posr == mid && rch.posl != mid + 1)
		u.res = lch.res + rch.res;
	else if (lch.posr != mid && rch.posl != mid + 1)
		u.res = lch.res + rch.res + (!lch.lst && !rch.pre);
}

inline void build(int u = 1, int l = 1, int r = n)
{
	if (l == r) 
		return
		t[u].pre = t[u].lst = t[u].cnt1 = a[l],
		t[u].posl = INF, t[u].posr = -INF,
		t[u].res = 0, void();
	int mid = (l + r) >> 1;
	build(left, l, mid), build(right, mid + 1, r);
	push_up(t[u], t[left], t[right], l, r);
}

inline void change(int pos, int u = 1, int l = 1, int r = n)
{
	if (l == r)
		return t[u].lst = t[u].cnt1 = (t[u].pre ^= 1), void();
	int mid = (l + r) >> 1;
	if (pos <= mid) change(pos, left, l, mid);
	else change(pos, right, mid + 1, r);
	push_up(t[u], t[left], t[right], l, r);
}

int main()
{
	scanf("%d", &n);
	for (int i = 1; i <= n; i++) scanf("%d", a + i);
	build();
	
	scanf("%d", &q); int x;
	while (q--)
	{
		scanf("%d", &x), change(x);
		if (t[1].cnt1 == n) printf("%d\n", n);
		else if (t[1].cnt1 == 0) printf("%d\n", 2);
		else if (t[1].res)
		{
			int ans = t[1].res * 3 - 1;
			if (t[1].posl != 1) ans += 1 + (!t[1].pre);
			if (t[1].posr != n) ans += 1 + (!t[1].lst);
			printf("%d\n", ans);
		}
		else printf("%d\n", 2 + (!t[1].pre && !t[1].lst));
	}

	return 0;
}
```

---

### 题解 5：题解：AT_arc203_d [ARC203D] Insert XOR

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-08-06 15:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x9vjvp1w

比起加入，删除更容易。加入有这几种情况：

- $00\rightarrow 000$。

- $01\rightarrow 011$。

- $10\rightarrow 110$。

- $11\rightarrow 101$。

那么可以得出，连续的 $0$ 可以不超过 $2$ 个，连续的 $1$ 可以不超过 $1$ 个（前提是边上有 $0$），并且 $101$ 可以变成 $11$。

发现得到的 $B$ 一定是 $C(100100\cdots 100)D$，$C,D$ 比较短，中间重复。

重复的次数是好求出来的。发现是 $a_i=0,a_{i-1}=1,a_{i+1}=0$ 的 $i$ 的个数。那么相应的可以求出对应的区间。

现在就是有两边，没有连续的 $0$，求答案。分类讨论一下即可。

对于没有 $100$ 的也要特殊判断。赛时代码：

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;

const int N = 2e5+5;

int n,q,a[N],cnt,is[N],ctok,bit[N];
set<int> st;

void M(int p,int v){
	while (p<N){
		bit[p]+=v,p+=p&-p;
	}
}

int Q(int p){
	int res=0;
	while (p){
		res+=bit[p],p-=p&-p;
	}
	return res;
}

void upd(int x){
	if (x<=1 || x>=n) return;
	if (a[x-1]==1 && a[x]==0 && a[x+1]==0){
		ctok++,is[x]=1;
		st.insert(x);
	}
	else{
		if (is[x]) st.erase(x);
		is[x]=0;
	}
}

void fst(int x){
	upd(x);
	M(x,a[x]);
}

void mod(int x){
	ctok-=is[x]+is[x-1]+is[x+1];
	cnt+=(a[x]==1?-1:1);
	if (a[x]==1) M(x,-1);
	else M(x,1);
	a[x]=a[x]^1;
	upd(x),upd(x-1),upd(x+1);
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);

	cin>>n;
	for (int i=1; i<=n; i++){
		cin>>a[i];
		cnt+=a[i];
	}
	for (int i=1; i<=n; i++){
		fst(i);
	}
	cin>>q;
	while (q--){
		int x;
		cin>>x;
		mod(x);
		if (cnt==0){
			cout<<2<<"\n";
			continue;
		}
		if (cnt==n){
			cout<<n<<"\n";
			continue;
		}
		int ans=ctok*3;
		assert(ctok==(int)st.size());
		if (ctok==0){
			int tc=(a[1]==0 && a[2]==0);
			if (a[1]==0 && a[n]==0 && cnt!=0){
				cout<<3+tc<<"\n";
			}
			else 
				cout<<2+tc<<"\n";
			continue;
		}
		int l=(*st.begin())-2;
		int r=(*st.rbegin())+2;
		// 1~l r~n
		int lb=0,rb=l+1;
		while (lb+1<rb){
			int mid=lb+rb>>1;
			if (Q(l)-Q(mid-1)==l-mid+1) rb=mid;
			else lb=mid;
		}
		if (1<=l) l=lb;
		lb=r-1,rb=n+1;
		while (lb+1<rb){
			int mid=lb+rb>>1;
			if (Q(mid)-Q(r-1)==0) lb=mid;
			else rb=mid; 
		}
		if (r<=n) r=rb;
		if (1<=l){
			if (a[1]==0){
				ans++;
				if (2<=l && a[2]==0) ans++;
			}
		}
		if (r<=n){
			if (a[n]==1) ans++;
			else ans+=min(2,n-r+1);
		}
		cout<<ans<<"\n";
	}
	return 0;
}
```

---

### 题解 6：题解：AT_arc203_d [ARC203D] Insert XOR

- 作者：Claire0918（UID 660816）
- 发布时间：2026-02-28 08:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hnyz1w4p

观察，注意，启示。

$\{a_i\}$ 全为 $1$ 时答案显然是 $n$。我们称 $\{a_i\}$ 中长度大于等于 $2$ 的极长 $0$ 连续段是好连续段。首先注意到好连续段只能通过 $b_i$ 中连续的两个 $0$ 构造出来。如果 $\{a_i\}$ 没有好连续段，那么当 $a_1 = a_n = 0$ 时 $b = [0, 1, 0]$，否则 $b = [a_1, a_n]$ 是最优的，答案就是 $2$ 或 $3$。如果 $\{a_i\}$ 中存在好连续段，我们考虑通过好连续段将序列分割。如果一个极长区间夹在两个好连续段中间，那么我们在 $\{b_i\}$ 的对应位置放一个 $1$，其就可以和两边的 $0$ 生成这个区间。如果一个极长区间在第一个好连续段之前，那么 $a_1 = 1$ 时我们只需要放一个 $1$，否则我们需要放 $[0, 1]$。最后一个好连续段之后的部分是对称的。

考虑如何计算上述贡献，不难发现可以用 $\{a_i\}$ 中 $[1, 0, 0]$ 子串的数量刻画一下，每个子串需要放一个 $1$ 和两个 $0$，贡献为 $3$，再特判一下开头和结尾的情况即可。维护若干个和即可做到 $\mathcal{O}(n + q)$，实现非常简单。

Code：
```cpp
#include<bits/stdc++.h>
#define mem(a, v) memset(a, v, sizeof(a))

using namespace std;

const int maxn = 2e5 + 10;

int n, q, cnt = 0, val = 0;
int a[maxn], b[maxn];

int main(){
    scanf("%d", &n);
    for (int i = 1; i <= n; i++){
        scanf("%d", &a[i]), cnt += !a[i];
    }
    for (int i = 1; i <= n - 2; i++){
        val += b[i] = a[i] && !a[i + 1] && !a[i + 2];
    }
    scanf("%d", &q);
    while (q--){
        int x;
        scanf("%d", &x), cnt += !(a[x] ^= 1) ? 1 : -1;
        for (int i = max(1, x - 2); i <= min(n - 2, x); i++){
            val -= b[i], val += b[i] = a[i] && !a[i + 1] && !a[i + 2];
        }
        if (!cnt){
            printf("%d\n", n);
        }else{
            if (!val && !(!a[1] && !a[2])){
                printf("%d\n", !a[1] && !a[n] ? 3 : 2);
            }else{
                int res = val * 3;
                a[n] == 1 ? res++ : a[n - 1] == 1 && (res += 2), !a[1] && (res += 1 + !a[2]), printf("%d\n", res);
            }
        }
    }

return 0;
}
```

---

### 题解 7：题解：AT_arc203_d [ARC203D] Insert XOR

- 作者：g1ove（UID 638537）
- 发布时间：2025-08-21 10:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3141pci9

## arc203d
给你一个长度为 $n$ 的 $01$ 序列，构造一个长度最短的序列 $B$，每次可以在 $B$ 相邻的两个数中插入它们的异或值，求出 $B$ 的长度，带修。

## Solution
### Part 1.
初步分析问题，正难则反，考虑删数。根据 $0 \oplus 0=0$ 和 $0\oplus 1=1$，我们可以考虑像 $00\cdots 00 \rightarrow 00$，$11\cdots 11 \rightarrow 1$ 这样进行简化。

再进行考虑 $1\oplus 1=0$ 的情况，这样子我们可以这样简化：$101\rightarrow 11$。

那么初步分析，我们得到以下步骤：
- 删去所有单一的 $0$。
- 将扎堆的 $0,1$ 进行压缩。

我们发现会压缩成 $0010010\cdots 1001$ 的形式。

考虑到首尾会剩下一些 $01$，并且**首尾剩下的单一的 $0$ 是不能删去的**，因此需要一些特判。

对于首：
$$\left \{ \begin{aligned}
00 & \rightarrow 0 \\
01 & \rightarrow 2 \\
10 & \rightarrow 1 \\
11 & \rightarrow 1 
\end{aligned} \right.
$$

对于尾：
$$\left \{ \begin{aligned}
00 & \rightarrow 2 \\
01 & \rightarrow 0 \\
10 & \rightarrow 1 \\
11 & \rightarrow 0
\end{aligned} \right.
$$

在 $001$ 之前的首有三种情况：$\empty/1/01$。

在 $001$ 之后的尾有三种情况：$\empty/00/0$。

似乎这样就行了？
### Part 2.
还有细节。

由于对于 $1$ 的压缩是要基于 $0$ 的，所以的一个特判就是如果整个序列不存在 $0$，就不能压缩了，特判即可。

还有一种情况，此时所有 $0$ 都只是单独存在，即不存在长度为 $2$ 以上的 $0$ 子串。先进行一步压缩，再对这些情况进行特殊考虑。不难发现：
+ $11\rightarrow 101 \rightarrow 1101\rightarrow 10101$
+ $01\rightarrow 011 \rightarrow 0101$
+ $10\rightarrow 110 \rightarrow 1010$
+ $010\rightarrow 0110 \rightarrow 01010$

我们可以用长度为 $2$ 和 $3$ 的串进行构造这些串。

而且我们直接把这些串按照 **Part 1** 的方式处理答案也是相同的，但是有产出 $1$ 的情况，特判一下就行了。

还有一种情况就是串的长度为 $3$，但是分类讨论完后和正常跑一次结果是一样的（加上上面的 $1$ 变成 $2$ 的修正）。

### Part 3.
问题转化为带修怎么做？

考虑到计算答案的方法，考虑以一大串 $0$ 为计数关键节点，直接对 $001$ 的结构进行计数即可，计算答案是容易实现而且平凡的。

时间复杂度 $O(n+q)$。
```c++
#include<bits/stdc++.h>
#define ll long long
#define pb emplace_back
using namespace std;
const int N=200005;
int n;
int a[N],c1,c2;
void add(int p,int w)
{
	c1+=a[p]*w;
	if(p<=1||p>=n) return;
	if(!a[p]&&!a[p-1]&&a[p+1]) c2+=w;
}
int m;
int calc()
{
	if(c1==n) return n;
	int res=0;
	if(a[1]&&a[2]) res++;
	if(!a[1]&&a[2]) res+=2;
	if(a[1]&&!a[2]) res++;
	
	if(!a[n-1]&&!a[n]) res+=2;
	if(a[n-1]&&!a[n]) res++;
	
	res+=c2*3;
	return max(2,res);
}
int main()
{
	scanf("%d",&n);
	for(int i=1;i<=n;i++) scanf("%d",&a[i]);
	for(int i=1;i<=n;i++) add(i,1);
	scanf("%d",&m);
	while(m--)
	{
		int p;
		scanf("%d",&p);
		add(p-1,-1),add(p,-1),add(p+1,-1);
		a[p]^=1;
		add(p-1,1),add(p,1),add(p+1,1);
		printf("%d\n",calc());
	}
	return 0;
}
```

---

