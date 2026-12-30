# AT_abc436_f [ABC436F] Starry Landscape Photo

- 难度：提高+/省选−（difficulty=4）
- 标签：树状数组
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc436_f

## 题目描述

在 AtCoder 星球的夜空中，有 $N$ 颗星星，这 $N$ 颗星星从东到西排成一条直线。从东边数第 $i$ 颗星星（$1 \leq i \leq N$）是这些星星中第 $B_i$ 亮的。

高桥决定用如下方法拍摄这片夜空：

1. 选择一对整数 $(l, r)$，满足 $1 \leq l \leq r \leq N$，调整相机使得从东边数第 $l$ 颗、第 $l+1$ 颗，…，第 $r$ 颗星星都正好进入画面，且画面中没有其它星星。
2. 选择一个整数 $b$，满足 $1 \leq b \leq N$，打开快门，使这 $N$ 颗星星中亮度排名第 $1$ 到第 $b$ 的星星（且位于画面中的部分）被捕捉到，且没有其它星星被捕捉到。

不过，如果根本没有星星被捕捉到，则不能算作一次拍摄。

请你求出，通过上述方法所能拍摄到的不同星星集合的数目。

## 输入格式

输入由标准输入给出，格式如下：

> $N$   $B_1$   $B_2$   $\ldots$   $B_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4
3 1 4 2
```

### 样例输出 #1

```text
12
```

### 样例输入 #2

```text
7
1 2 3 4 5 6 7
```

### 样例输出 #2

```text
28
```

### 样例输入 #3

```text
20
15 5 13 17 9 11 20 4 14 16 6 3 8 19 12 7 10 18 2 1
```

### 样例输出 #3

```text
627
```

## 提示

## 样例解释 1

例如，取 $(l, r) = (2, 4), b=3$ 时，可以拍到两颗星：从东边数第 $2$ 颗星和第 $4$ 颗星。

算上这个情况，共有以下 $12$ 种不同的星星集合。在每种拍摄中，极东的星星排列在最左侧，亮度第 $i$ 亮的星星用整数 $i$ 标记。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc436_f/06834b0953931367a3fa63927d97cb405d0bbec8627c975eebe41aa2c0eb98e1.png)

不存在其他可捕捉的星星集合，所以请输出 `12`。

## 数据范围

- $1\leq N\leq5\times10^5$
- $1\leq B_i\leq N\ (1\leq i\leq N)$
- $B_i\neq B_j\ (1\leq i<j\leq N)$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：Starry Landscape Photo题解

- 作者：u822844（UID 822844）
- 发布时间：2025-12-16 00:41
- 点赞：13
- 原文链接：https://www.luogu.com.cn/article/tud8fse3

## 题意简述
因为前 $b$ 排名就是所有 $B_i \le b$ 的情况，且每颗星星的位置固定，所以可以认为是构造集合，原题就相当于：  

> 序列 $B_1,B_2,\dots,B_n$ 是 $1,2,3,\dots,n$ 的一个排列，对于正整数 $1 \le l < r \le n$ 与 $1 \le b \le n$，有**非空**集合  
> $$
> T = \{ B_i \mid l \le i \le r \text{ and } B_i \le b \}
> $$
> 求共有多少种不同的 $T$。

## 暴力
考虑枚举所有的 $l,r,b$，并且还需要维护一个散列表进行去重，时空复杂度都是 $O(n^3)$，按照数据范围 $5 \times 10^5$，不可能成功。

## 正解
### 推理
因为枚举决定集合的参数 $l,r,b$ 完全不可能，自然地，开始观察集合中的元素。  
由于 $b$ 规定了集合所有元素值的上限，我们注意到：

- 每一个 $T$，一定有一个最大值 $\max(T) \le b$。既然其为最大值，那么将 $b$ 改为 $\max(T)$ 后生成的集合也一定与 $T$ 完全一样，因为原集合中没有 $(\max(T), b]$ 间的数字。

因此不需要关注 $b$ 的具体值，我们只需要统计对于每个 $m$，$\max(T)=m$ 的集合有多少种并累加即可。枚举 $m=1\dots n$ 是可行的。

而当 $\max(T)=m$ 时，一定有：

- $m \in T$
- $T$ 中每个元素都 $\le m$
- $T$ 由原数组某个连续区间所有 $\le m$ 的数字组成

那么就相当于把原序列中所有大于 $m$ 的数字全部扣掉，只剩下 $1,2,\dots,m$，在这个保留的序列中，这些数字的相对位置不变。所以，这个合法集合就一定是**剩下序列中的一个连续子段**。

于是，问题就分解成了：对于每一个 $m$，如果只保留原序列中 $\le m$ 的数字，形成一个新的序列 $S_m$，**求 $S_m$ 中有多少个包含 $m$ 的连续子段**。

### 编码
要遍历每一个 $m=1\dots n$，我们需要知道 $m$ 在原数组的位置，即 $B_i=m$ 时的 $i$，这就需要预处理一个位置数组：

```cpp
// global
int p[500005];
// main
for (int i = 1; i <= n; i++) {
    cin >> a[i];
    p[a[i]] = i;
}
```

然后进行循环，对于每一个 $m$，不能每次都重新构造整个 $\{S_m\}$（时间复杂度 $O(n^2)$，虽然比暴力快很多但是仍然不够...）。  
但是，如果从小到大循环，则上一次的所有元素一定也在这次的保留序列中，也就是集合 $S_{m-1} \subset S_m$，而对于**连续子段** $[l,r]$，可以发现：

- 左端点 $l$ 一定在 $S_m$ 的第一个元素和 $m$ 的位置之间
- 右端点 $r$ 一定在 $m$ 和 $S_m$ 的最后一个元素之间

由于枚举顺序，明显 $S_m$ 只比 $S_{m-1}$ 多出了 $m$ 这个数，我们就可以每循环一次，为当前的 $m$ 进行标记，查询在 $p_m$ 之前的标记数量就是 $k$（注意 $p_m$ 也要算上）。  
单点修改，区间查询，最合适的数据结构是——**树状数组**！

```cpp
// global
int tree[500005];
int lowbit(int x) {
    return x & (-x);
}
void add(int x, int v) {
    for (; x <= n; x += lowbit(x)) {
        tree[x] += v; 
    } 
}
int query(int x) {
    int res = 0;
    for (; x > 0; x -= lowbit(x)) {
        res += tree[x];
    }
    return res;
}
```

最后，对于 $m$，总共可能的区间个数是其左端点的个数和右端点个数的积（乘法原理），即：
$$
k \times (m - k + 1)
$$

```cpp
// main
ll res = 0;
for (int i = 1; i <= n; ++i) {
    int pos = p[i];
    int k = query(pos) + 1;
    res += (ll)k * (i - k + 1);
    add(pos, 1);
}
cout << res << endl;
```

[完整代码](https://paste.ubuntu.com/p/Kpd6gDbcKg/) | [Accepted](https://vjudge.net/solution/66410005)

---

### 题解 2：题解：AT_abc436_f [ABC436F] Starry Landscape Photo

- 作者：Shellchen（UID 935896）
- 发布时间：2025-12-14 18:28
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/djn3b46g

别样的原题大战。

看到这题第一眼：我草怎么这么像 [P10814 【模板】离线二维数点](https://www.luogu.com.cn/problem/P10814)。想到这个思想就很好做了。

考虑枚举拍到的**最亮的**一颗星星的亮度，设它为 $k$。那么，其它星星中：

- 亮度 $>k$ 的，一定不会拍到。
- 亮度 $<k$ 的，在区间 $[l,r]$ 中的一定会拍到。

于是很明显，答案是

> 在亮度 $k$ 的星星个数**左边**，且亮度 $<k$ 的星星颗数 ${}+1$

乘上

> 在亮度 $k$ 的星星个数**右边**，且亮度 $<k$ 的星星颗数 ${}+1$

对所有 $1 \le k \le n$ 求这个答案就行了。上面的两个值用树状数组求解即可。

:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=5e5+10,mod=998244353;
int a[N],b[N],c[N];
int n;
int lowbit(int x)
{
	return x&-x;
}
void add(int x)
{
	for(int i=x;i<=n;i+=lowbit(i)) c[i]++;
}
int sum(int x)
{
	int s=0;
	for(int i=x;i;i-=lowbit(i)) s+=c[i];
	return s;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i],b[a[i]]=i;
	int ans=0;
	for(int i=1;i<=n;i++)
	{
		int p=b[i];
		add(p);
		ans+=sum(p)*(i-sum(p-1));
	}
	cout<<ans; 
    return 0;
}
```
:::

---

### 题解 3：AT_abc436_f

- 作者：TP2010（UID 1636468）
- 发布时间：2025-12-14 09:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/4pryydnp

## 前言

一道小清新的计数题。

前置知识：树状数组，扫描线。

### 分析

发现一种集合可以有多种方式来拍，思考如何才能不重不漏。

我的办法是把在值域上从小到大做扫描线，每个集合在其最大权值 $val_{MAX}$ 处统计。

则此时亮度限制就是 $val_{MAX}$，考虑范围限制。

由于不能统计之前统计过的集合，我们只用考虑包含最大 $val$ 元素位置 $p$ 的 $(l,r)$，又因为在不同 $(l,r)$，也可能得到相同集合，所以我们统计的最本质的 $(l,r)$ 的 $l,r$ 处都是已经加入的元素，这些就足以得到所有情况，所以答案的统计直接是跟元素数量有关的。

为了得到包含 $p$ 的 $(l,r)$，记 $p$ 左边已加入的元素数量为 $cntl_p$，$p$ 右边已加入的元素数量为 $cntr_p$，则 $ans= \sum\limits_{p=1}^{n}cntl_p\times cntr_p$。

树状数组维护 $cntl,cntr$ 即可。

时间复杂度 $O(n\log n)$。

空间复杂度 $O(n)$。

:::info[Code]
```
#include <bits/stdc++.h>
using namespace std;

inline int read(){
    int d=0,f=0;char ch=getchar();
    while (!isdigit(ch)) f|=(ch=='-'),ch=getchar();
    while (isdigit(ch)) d=d*10+ch-'0',ch=getchar();
    return f?-d:d;
}

const int N=500005;
int n,b[N];
struct BIT{
    int c[N];
    inline void add(int x,int v){
        for (int i=x;i<=n;i+=i&-i) c[i]+=v;
    }
    inline int query(int x){
        int res=0;
        for (int i=x;i;i-=i&-i) res+=c[i];
        return res;
    }
    inline int query(int l,int r) {return query(r)-query(l-1);}
}tree;
int main(){
    n=read();
    for (int i=1;i<=n;i++) b[read()]=i;
    long long ans=0;
    for (int i=1;i<=n;i++){
        tree.add(b[i],1);
        ans+=1ll*tree.query(1,b[i])*tree.query(b[i],n);
    }
    printf("%lld\n",ans);
    return 0;
}
```
:::

求赞 QWQ。

---

### 题解 4：题解：AT_abc436_f [ABC436F] Starry Landscape Photo

- 作者：Mzh2012（UID 1245384）
- 发布时间：2025-12-16 20:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uvt6wi1m

## 题目意思
我们枚举亮度 $b_i$，对于每个点记录左边小于 $b_i$ 的数量 $y$，和右边小于 $b_i$ 的数量 $x$，显然答案就是 $(x+1)(y+1)$ 个。然后处理左边小于的和右边小于的可以用树状数组来维护，时间复杂度为 $O(n \log n)$。

## 代码
```cpp
#include<bits/stdc++.h>

using namespace std;

#define int long long
const int N = 5e5+5;
int n,b[N];
int tr[N];

int lowbit(int x){
	return x&(-x);
}

void add(int x,int c){
	while(x<=n){
		tr[x]+=c;
		x+=lowbit(x);
	}
}

int query(int x){
	int cnt = 0;
	while(x){
		cnt+=tr[x];
		x-=lowbit(x);
	}
	return cnt;
}
int L[N],R[N];
signed main(){
	cin>>n;
	for(int i = 1;i<=n;i++) cin>>b[i];
	for(int i = 1;i<=n;i++){
		L[i] = query(b[i]-1);
		add(b[i],1);
	}
	memset(tr,0,sizeof(tr));
	for(int i = n;i>=1;i--){
		R[i] = query(b[i]-1);
		add(b[i],1);
	}
	int cnt = 0;
	for(int i = 1;i<=n;i++) cnt+=(L[i]+1)*(R[i]+1);
	cout<<cnt;
	return 0;
}
```

---

### 题解 5：题解：AT_abc436_f [ABC436F] Starry Landscape Photo

- 作者：Aux_sky（UID 1096250）
- 发布时间：2025-12-16 21:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2ivaygh5

## 题意

给定排列 $P$，求不同的区间前 $b$ 小的集合个数，$b$ 未给定。

## Solution

我们枚举最大值，这样所有的区间都可以由当前数扩展出去。

然后我们注意到一件事情，由于我们枚举的是最大值 $mx$，所以往外扩展时若当前数 $<mx$ 就一定会被加入集合，反之一定不会。

我们记左侧小于等于 $P_i$ 的数的个数为 $pre_i$（包含 $P_i$），右侧为 $suf_i$，则两边组合起来的方案数就是 $pre_i\times suf_i$。

简单用树状数组维护一下即可做到 $O(n\log{n})$。

[AC Code](https://atcoder.jp/contests/abc436/submissions/71761933)

---

### 题解 6：AT_abc436_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-12-14 21:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ndpurph1

打 ABC 我一般习惯只看我关注的人的排名情况，然而当天 F 的通过情况唰唰一大片。

我赛时却没有想出来甚至一开始题都读错了。

可是赛后我看完别人的代码很快就补完了。

![](https://cdn.luogu.com.cn/upload/image_hosting/s9al8zv1.png)

注意时间。

我也很绝望啊。

---

AT Better 不好用，翻译好奇怪，这里先解释一下题面。

简单的说，就是先选定一个区间，然后再选定其中 $x$ 个数要求这 $x$ 个数是区间中最小的前 $x$ 个（$x$ 随便设），问能找出多少种不同的集合。

然后我们变化一下这个题面，可以理解为，考虑整个序列中最小的前 $x$ 个数构成的集合，取里面的一段区间作为答案。$x$ 枚举 $1 \sim n$ 都是可以的，问能找出多少种不同的集合。

然后赛时脑子抽了，一直在那里想容斥。

由于你 $x$ 是可以枚举的，但是你又要防止重复计算——因为如果直接把 $x$ 的方案数累加，你可能会和 $x-1$ 的重。

不过注意了，这里可能掉进一个坑，$x-1$ 的可能会和 $x$ 的重，但也有不重的，因此不要想当然直接去求 $n$ 的，认为都能填充上。

那么这个 $x$ 的新多出来的方案数到底是多少呢？

上结论，新多出来的方案情况一定是包含 $x$ 的！这个很容易啊，因为你就是多加了一个 $x$ 进去，你要是不包含 $x$，那肯定会和上一个重嘛。

所以现在的问题就转化为求只标记值为 $1 \sim x$ 的下标索引的情况下，位于值 $x$ 的下标前面的被标记的索引的个数，与位于它后面的被标记的索引的个数。

不难发现这个东西可以利用树状数组简单维护。

那么这道题就结束啦，时间复杂度 $O(n \log n)$ 瓶颈在树状数组。

注意你一开始要开个桶或者什么的记录值 $i$ 对应的下标索引。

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
using namespace std;
const int N = 5e5+5;
LL n,a[N],bel[N],c[N],Ans;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void upd(int x,LL k){while(x<=n)c[x]+=k,x+=x&-x;return;}
LL ask(int x){LL sum=0;while(x)sum+=c[x],x-=x&-x;return sum;}
int main(){
    n=read();
    for(int i=1;i<=n;i++)
        a[i]=read(),bel[a[i]]=i;
    for(int i=1;i<=n;i++){
        upd(bel[i],1);
        LL x=ask(bel[i]),y=i-x+1;
        Ans+=x*y;
    }cout<<Ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 7：题解：AT_abc436_f [ABC436F] Starry Landscape Photo

- 作者：__O_v_O__（UID 752549）
- 发布时间：2025-12-16 10:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gcqne30b

观察到能照到的星星集合是区间中最小的若干个数，考虑按亮度排名从小到大枚举每一颗星星。

假设当前枚举到亮度排名 $x$ 的星星。现在我们要计数照片中包含 $x$ 的方案数。而因为我们需要保证不重不漏，所以加上一个条件：照片中只能包含排名 $\le x$ 的星星。

我们把排名 $\le x$ 的星星拎出来，其余暂时不管。容易发现，能照到的包含 $x$ 的星星集合一定是一个连续区间。进一步地，这个区间左右端点都可以随便选（在区间包含 $x$ 的前提下），这是因为，对于任意包含 $x$ 的区间 $[p,q]$，其中有 $t$ 个排名 $\le x$，那么我们只需拍一张 $(p,q,t)$ 的照片即可。

那么我们现在只需求一个数左边、右边分别小于它的数个数，容易树状数组维护。

**AC code:**

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define lb(x) x&(-x)
int n,a[500001],c[500001],an;
void ad(int x,int v){
    while(x<=n)c[x]+=v,x+=lb(x);
}
int qr(int x){
    int re=0;
    while(x)re+=c[x],x-=lb(x);
    return re;
}
signed main(){
    ios::sync_with_stdio(0),cin>>n;
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=1;i<=n;i++){
        int l=qr(a[i]-1),r=a[i]-1-l;
        an+=(l+1)*(r+1),ad(a[i],1);
    }
    cout<<an;
    return 0;
}
```

---

### 题解 8：题解：AT_abc436_f [ABC436F] Starry Landscape Photo

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-12-16 16:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yljtq7yy

考虑枚举 $b$。一个 $b$ 的边界是紧的当且仅当出现了第 $b$ 明亮的星。**下文强制当拍摄亮度为 $b$ 时，照片内有第 $b$ 明亮的星。**

因为有第 $b$ 明亮的星，并且使其作为最大值，则左右两边均可以选取 $<b$ 的星星进入拍摄范围。可以枚举左右各有多少个 $<b$ 的星星，设左部有 $l$ 个、右部有 $r$ 个，则该部分的贡献为 $(l+1)(r+1)$。可以用乘法原理解释。

接下来考虑如何维护这一过程，一种较难实现的方式是用主席树维护前缀星星的亮度。如果使用单个树状数组可以将其离线，然后按亮度从 $1$ 到 $n$ 的顺序加入树状数组。树状数组维护这些值的位置。时间复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
}
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' ');
}
inline void write2(int x){
	write(x),putchar('\n');
}
int n;
int lowbit(int x){
	return x&(-x); 
}
int tree[1919810];
void modify(int x,int k){
	for(x;x<=n;x+=lowbit(x)){
		tree[x]+=k;
	}
}
int query(int x){
	int ret=0;
	for(x;x;x-=lowbit(x))	ret+=tree[x];
	return ret;
} 
int include13=0;
struct node{
	int x,y;
	friend bool operator <(node a,node b){
		return a.x<b.x;
	}
}a[1919810];
#undef int
int main(){
	#define int long long
	n=read();
	for(int i=1;i<=n;i++){
		a[i].x=read();
		a[i].y=i;
	}
	stable_sort(a+1,a+n+1);
	for(int i=1;i<=n;i++){
		modify(a[i].y,1);
		int l=query(a[i].y),r=query(n)-query(a[i].y-1);
		include13+=l*r;
	}
	write(include13);
	return 0;
}//一定要挽回罗琪钧的遗憾啊，一定会挽回罗琪钧的遗憾的！ 
```

据说是史上最简单 ABC？我们机房首次出现大众分达到 ABCDEF 的程度。

~~原因是不是【数据删除】？？？？？~~

---

### 题解 9：题解：AT_abc436_f [ABC436F] Starry Landscape Photo

- 作者：AnotherDream（UID 1208546）
- 发布时间：2025-12-16 16:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xlj9vok8

## 题意简述
一个数列，每次可以选出一个区间，取一个 $b$，选出这段区间里小于等于 $b$ 的所有数（不能不选），问你选出的数有多少种方案。
## 思路
$b$ 不好维护，我们可以考虑枚举这个 $b$，考虑会加上多少种方案。

因为这个数列是一个排列，所以 $b$ 每增加 $1$，能选出的新数**有且仅有一个**，我们把它设为 $p$。

新的方案意味着选择的区间一定要包含 $p$，为了避免重复计算，我们令左端点和右端点都能看见。  
如果对于当前的 $b$，$1$ 到 $p$ 中能选中的数有 $x$ 个，那么增加的方案数是 $x(b-x+1)$，右边加 $1$ 是因为当前这个端点也可以当作右端点。

然后发现我们维护的这个东西是单点加前缀查，直接用树状数组维护。
## 代码
``` cpp
#include <bits/stdc++.h>
using namespace std;
#define fir first
#define sec second
#define debug cerr<<"The code runs successfully.\n";
#define endl '\n'
#define TRACE 1
#define tcout TRACE && cout
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
#define int long long
const int P = 998244353; 
const int Base = 33331;
#ifdef int
const int INF = 0x3f3f3f3f3f3f3f3f;
#else
const int INF = 0x3f3f3f3f;
#endif
const int N = 5e5 + 10, M = 1e6 + 10;
int a[N],p[N],n,tr[N],ans;
//树状数组部分
inline void add(int x,int k) {
	for(;x<=n;x+=x&-x) tr[x]+=k;
}
inline int ask(int x) {
	int res=0;
	for(;x;x-=x&-x) res+=tr[x];
	return res;
}
signed main() {
	fst;
	cin>>n;
	for(int i=1;i<=n;i++) {
		cin>>a[i];
		p[a[i]]=i;//存储它的位置
	}
	for(int i=1;i<=n;i++) {
		add(p[i],1);
		int x=ask(p[i]);//左边能选到的
		ans+=x*(i-x+1);//按上面说的统计答案
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 10：题解：AT_abc436_f [ABC436F] Starry Landscape Photo

- 作者：Camellia2025（UID 1039923）
- 发布时间：2025-12-16 13:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/957l6g1r

## solution

首先想到枚举 $b$ 值，那么一定会将整个区间小于它的值都打上标记。

$l$ 和 $r$ 的作用相当于框定打标记的最大范围，可以以此来改变最终结果。

从左往右扫一遍序列，到第 $i$ 个位置时将 $b$ 设为 $B_i$，这一个位置对答案的贡献就是左边小于它的个数加一的和与右边小于它的个数加一的和的乘积，这样一定不会算漏。

然后发现左边小于它的个数与右边小于它的个数之和刚好为 $B_i - 1$ 所以不需要两边都统计。

## code 

```
#include <bits/stdc++.h>

#define int long long

using namespace std;

const int N = 5e5 + 5;

int n, ans;

struct BIT {
	int c[N];
	
	inline void add (int x, int k) {
		for (; x < N; x += (x & -x))
			c[x] += k;
	}
	
	inline int sum (int x) {
		int ret = 0;
		for (; x; x -= (x & -x))
			ret += c[x];
		return ret;
	}
} bit;

signed main () {
	ios :: sync_with_stdio (false), cin.tie (0), cout.tie (0);
	
	cin >> n;
	for (int i = 1, v; i <= n; ++ i) 
		cin >> v, ans += (bit.sum (v) + 1) * (v - bit.sum (v)), bit.add (v, 1);
	cout << ans << endl;
	
	return 0;
}
```

---

