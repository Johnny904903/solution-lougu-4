# AT_arc210_b [ARC210B] Remove Median Operations

- 难度：提高+/省选−（difficulty=4）
- 标签：二分, 平衡树, 树状数组, STL
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc210_b

## 题目描述

给定一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$，和一个长度为 $M$ 的整数序列 $B=(B_1,B_2,\ldots,B_M)$。这里，$N$ 是**偶数**。

你会收到 $Q$ 个询问。每个第 $q$ 次询问由三个整数 $(t_q,i_q,x_q)$ 组成，作用如下：

- 如果 $t_q=1$：此时 $1\leq i_q\leq N$。这个询问将 $A_{i_q}$ 变为 $x_q$。
- 如果 $t_q=2$：此时 $1\leq i_q\leq M$。这个询问将 $B_{i_q}$ 变为 $x_q$。

每次处理完一个询问后，回答如下子问题：

> 初始化多重集 $X$，令 $X=\{A_1,A_2,\ldots,A_N\}$。对于 $j=1,2,\ldots,M$，依次执行如下操作：
> 
> - 将 $B_j$ 插入 $X$，然后从 $X$ 中移除一个中位数。
> 
> 当所有操作结束后，输出 $X$ 中所有元素的和。

中位数的定义如下：当 $N$ 为偶数时，对于元素个数为 $N+1$ 的多重集 $X$，中位数为按升序排列后第 $\left(1+\frac{N}{2}\right)$ 个值。

例如，$X=\{1,3,4,5,8\}$ 的中位数是 $4$，$X=\{2,2,2\}$ 的中位数是 $2$。

注意本题每次取中位数时多重集 $X$ 的元素总数都是奇数。

## 输入格式

输入按如下格式给出：

> $N$ $M$ $Q$  
> $A_1$ $A_2$ $\cdots$ $A_N$  
> $B_1$ $B_2$ $\cdots$ $B_M$  
> $t_1$ $i_1$ $x_1$  
> $\vdots$  
> $t_Q$ $i_Q$ $x_Q$

## 输出格式

输出 $Q$ 行。第 $q$ 行应输出处理完第 $q$ 次询问后子问题的答案。

## 样例

### 样例输入 #1

```text
4 2 2
5 1 4 3
1 2
1 3 3
2 1 5
```

### 样例输出 #1

```text
10
13
```

### 样例输入 #2

```text
6 7 5
7 1 2 5 5 3
4 2 5 1 3 3 8
2 1 3
2 7 1
1 3 6
2 4 2
1 5 1
```

### 样例输出 #2

```text
24
20
21
22
21
```

## 提示

### 样例解释 1

首先，第 $1$ 次询问后 $A=(5,1,3,3)$，$B=(1,2)$。此时按子问题的操作如下：

- 初始化 $X=\{5,1,3,3\}=\{1,3,3,5\}$。
- 插入 $B_1=1$，$X$ 变为 $\{1,1,3,3,5\}$。删除中位数 $3$，$X$ 变为 $\{1,1,3,5\}$。
- 插入 $B_2=2$，$X$ 变为 $\{1,1,2,3,5\}$。删除中位数 $2$，$X$ 变为 $\{1,1,3,5\}$。

最终 $X$ 的和为 $1+1+3+5=10$。

接下来，第 $2$ 次询问后 $A=(5,1,3,3)$，$B=(5,2)$。此时操作如下：

- 初始化 $X=\{5,1,3,3\}=\{1,3,3,5\}$。
- 插入 $B_1=5$，$X$ 变为 $\{1,3,3,5,5\}$。删除中位数 $3$，$X$ 变为 $\{1,3,5,5\}$。
- 插入 $B_2=2$，$X$ 变为 $\{1,2,3,5,5\}$。删除中位数 $3$，$X$ 变为 $\{1,2,5,5\}$。

最终 $X$ 的和为 $1+2+5+5=13$。

### 数据范围

- $1\leq N,M,Q\leq 2\times 10^5$
- $N$ 是偶数。
- $1\leq A_i\leq 10^9$
- $1\leq B_i\leq 10^9$
- $t_q\in\{1,2\}$
- 若 $t_q=1$，则 $1\leq i_q\leq N$
- 若 $t_q=2$，则 $1\leq i_q\leq M$
- $1\leq x_q\leq 10^9$
- 所有输入都是整数。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc210_b [ARC210B] Remove Median Operations

- 作者：idle_onlooker（UID 502695）
- 发布时间：2025-11-22 16:28
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/28apkz6n

结论题，感觉出的很巧妙。  

我们尝试按照题意模拟一下操作。  

每次将序列 $B$ 中的一个元素插入序列 $A$ 中，并删除序列 $A$ 的中位数。  
由于序列 $A$ 的长度 $n$ 是偶数，所以删除的数一定是在序列 $A$ 中大小排名为 $\frac{n}{2}+1$ 的数。  
由此推出，被删除的元素在序列 $A$ 和序列 $B$ 中的**整体排名**一定既不属于前 $\frac{n}{2}$ 也不属于后 $\frac{n}{2}$。  

我们一共进行了 $m$ 次插入和删除操作，而序列 $A$ 和序列 $B$ 的总体长度为 $n+m$。  
这意味着在序列 $A$ 和序列 $B$ 中整体排名既不属于前 $\frac{n}{2}$ 也不属于后 $\frac{n}{2}$ 的数只有 $m$ 个！  
显然，我们把这些数都给删除了，所以剩下的数就是序列 $A$ 和序列 $B$ 中大小排名在前 $\frac{n}{2}$ 和后 $\frac{n}{2}$ 的数。  

我们需要维护一个序列的前 $\frac{n}{2}$ 个数和后 $\frac{n}{2}$ 个数之和的同时支持单点修改，值域线段树可以胜任这些操作。

:::info[代码]
```cpp
//为什么要攀登？因为山就在那里。 
#include<bits/stdc++.h>
#define mrx 0x7f7f7f7f7f7f7f7f
#define int long long
using namespace std;
inline int read(){
    int num=0,flag=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){
        if(ch=='-') flag=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9'){
        num=(num<<3)+(num<<1)+(ch^48);
        ch=getchar();
    }
    return num*flag;
}
inline void write(int num){
    if(num<0) putchar('-'),num=-num;
    if(num>9) write(num/10);
    putchar(num%10+'0');
}
inline void print(int num){
    write(num);
    putchar('\n');
}
inline void out(int num){
	write(num);
    putchar(' ');
}
int ksm(int a,int b,int mod){
	int ans=1;
	while(b){
		if(b&1) ans=ans*a%mod;
		a=a*a%mod,b>>=1;
	}
	return ans;
}
const int MIN=1,MAX=1e9;
int n,m,_;
int a[200010];
int b[200010];
struct line_tree{
	int ls,rs;
	int sum;
	int num;
}tree[400010*32];
int dfn,rt;
void pushup(int id){
	tree[id].sum=tree[tree[id].ls].sum+tree[tree[id].rs].sum;
	tree[id].num=tree[tree[id].ls].num+tree[tree[id].rs].num;
}
void add(int k,int m,int &id,int L=MIN,int R=MAX){
	if(!id) id=++dfn;
	if(L==R) return tree[id].num+=m,tree[id].sum+=k*m,void();
	int mid=(L+R)>>1;
	if(k<=mid) add(k,m,tree[id].ls,L,mid);
	else add(k,m,tree[id].rs,mid+1,R);
	pushup(id);
}
int query_front_sum(int k,int id,int L=MIN,int R=MAX){
	if(!id) return 0;
	if(L==R) return min(k,tree[id].num)*L;
	int mid=(L+R)>>1,res=0;
	if(tree[tree[id].ls].num<=k) res+=tree[tree[id].ls].sum+query_front_sum(k-tree[tree[id].ls].num,tree[id].rs,mid+1,R);
	else res+=query_front_sum(k,tree[id].ls,L,mid);
	return res;
}
int query_back_sum(int k,int id,int L=MIN,int R=MAX){
	if(!id) return 0;
	if(L==R) return min(k,tree[id].num)*L;
	int mid=(L+R)>>1,res=0;
	if(tree[tree[id].rs].num<=k) res+=tree[tree[id].rs].sum+query_back_sum(k-tree[tree[id].rs].num,tree[id].ls,L,mid);
	else res+=query_back_sum(k,tree[id].rs,mid+1,R);
	return res;
} 	
signed main(){
	n=read(),m=read(),_=read();
	for(int i=1;i<=n;i++) a[i]=read(),add(a[i],1,rt);
	for(int i=1;i<=m;i++) b[i]=read(),add(b[i],1,rt);
	while(_--){
		int op=read(),x=read(),y=read();
		if(op==1){
			add(a[x],-1,rt);
			a[x]=y;
			add(a[x],1,rt);
		}else{
			add(b[x],-1,rt);
			b[x]=y;
			add(b[x],1,rt);
		}
		int ans=query_front_sum(n/2,rt)+query_back_sum(n/2,rt);
		print(ans);
	}
    return 0;
}
``````
:::

---

### 题解 2：ARC210B

- 作者：liuyongtao（UID 1057033）
- 发布时间：2025-11-17 15:27
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/6wjpklqg

首先，保留在 $X$ 中的元素一定是 $A, B$ 组成的多重集 $S$（$|S| = n + m$）按大小排名前与后 $\frac n 2$ 的元素。证明考虑如下：

1. $|X|$ 在每次操作后都为 $n$；
2. 对于一个在 $S$ 中排名为 $k$ 且 $k \le\frac n 2$ 的元素，它任意时刻在 $X$ 中的排名一定不大于 $k$。

结合 1, 2 得知该元素永远不会成为中位数（排名后 $\frac n 2$ 同理），故而 $X$ 完全由这些元素组成。

于是我们要维护多重集 $S$，支持元素替换与查询排名前（或后）$\frac n 2$ 的元素的和。

笔者认为最简洁的实现是开三个 `multiset`，分别维护排名前 $\frac n 2$、后 $\frac n 2$ 及其余的元素。每次将新元素插入中间的 `multiset` 后再调整 `size` 与排名关系。

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
using i64 = long long;

int main() {
  cin.tie(nullptr)->sync_with_stdio(false);

  int n, m, q;
  cin >> n >> m >> q;
  vector<int> a(n + m + 1);
  multiset<int> S[3];
  for (int i = 1; i <= n + m; i++) {
    cin >> a[i];
    S[1].insert(a[i]);
  }
  i64 sum = 0;
  for (int i = 0; i < n / 2; i++) {
    auto it = S[1].begin(), it2 = --S[1].end();
    S[0].insert(*it), S[2].insert(*it2);
    sum += *it + *it2;
    S[1].erase(it), S[1].erase(it2);
  }
  while (q--) {
    int t, i, x;
    cin >> t >> i >> x;
    if (t == 2) i += n;
    for (int j : {0, 1, 2}) {
      auto it = S[j].find(a[i]);
      if (it != S[j].end()) {
        if (j != 1) sum -= a[i];
        S[j].erase(it);
        break;
      }
    }
    a[i] = x;
    S[1].insert(x);
    if ((int)S[0].size() < n / 2) {
      auto it = S[1].begin();
      S[0].insert(*it);
      sum += *it;
      S[1].erase(it);
    } else if ((int)S[2].size() < n / 2) {
      auto it = --S[1].end();
      S[2].insert(*it);
      sum += *it;
      S[1].erase(it);
    }
    auto it0 = --S[0].end(), it10 = S[1].begin();
    auto it11 = --S[1].end(), it2 = S[2].begin();
    if (*it0 > *it10) {
      S[0].insert(*it10), S[1].insert(*it0);
      sum += -*it0 + *it10;
      S[0].erase(it0), S[1].erase(it10);
    } else if (*it2 < *it11) {
      S[2].insert(*it11), S[1].insert(*it2);
      sum += -*it2 + *it11;
      S[2].erase(it2), S[1].erase(it11);
    }
    cout << sum << endl;
  }
}
```
:::

---

### 题解 3：题解：AT_arc210_b [ARC210B] Remove Median Operations

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2025-11-22 17:18
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/owmzyaq2

ARC B 经典诈骗风格题。

在思考怎么维护之前，我们不妨模拟一下融合两序列流程分析一下性质。很难不发现可以分三种情形：插入数为中位数——等同不插入；插入数排序后在后半段——删第 $\frac n2+1$ 个数；插入数排序后在前半段——删第 $\frac n2$ 个数。

分析一下性质：注意到插入前后以下标 $\frac n2$ 为界，前后两部分数的个数始终无变化。考虑将 $a$ 和 $b$ 先归并，则最终一定取的是前 $\frac n2$ 和后 $\frac n2$ 项，因为这个断点前面已证一定是 $\frac n2$ 项后，且无论初始 $a$ 序列的中间位置在归并后序列的哪里，始终优先删去靠近中位数的数。

考虑如何动态维护区间前 $k$ 大、前 $k$ 小值的和，支持单点修改。我们发现可以用一颗可爱的动态开点权值线段树随手维护，查询时来一个类线段树二分状物找第 $k$ 大/小状物即可。

::::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m,q,a[500010],b[500010],id,num,cnt[20000010],t=1,s1[20000010],s2[20000010],midd,cntt,sum[20000010],ans;
void upd1(int l,int r,int id,int c)
{cnt[id]+=c;sum[id]+=c*num;
 if(l==r) return;
 int mid=(l+r)>>1;
 if(num<=mid)
 {if(s1[id]==0)
  s1[id]=++t;
  upd1(l,mid,s1[id],c);
 }
 else
 {if(s2[id]==0)
  s2[id]=++t;
  upd1(mid+1,r,s2[id],c);
 }
}
void query1(int l,int r,int id)
{if(l==r) {ans+=l*(n/2-cntt);return;}
 int mid=(l+r)>>1;
 if(cntt+cnt[s1[id]]>=n/2)
 query1(l,mid,s1[id]);
 else
 {ans+=sum[s1[id]];
  cntt+=cnt[s1[id]];
  query1(mid+1,r,s2[id]);
 }
}
void query2(int l,int r,int id)
{if(l==r) {ans+=l*(n/2-cntt);return;}
 int mid=(l+r)>>1;
 if(cnt[s2[id]]+cntt>=n/2)
 query2(mid+1,r,s2[id]);
 else
 {ans+=sum[s2[id]];
  cntt+=cnt[s2[id]];
  query2(l,mid,s1[id]);
 }
}
signed main()
{cin>>n>>m>>q;
 for(int i=1;i<=n;i++)
 {cin>>a[i];
  num=a[i];
  upd1(1,1e9,1,1);
 }
 for(int i=1;i<=m;i++)
 {cin>>b[i];
  num=b[i];
  upd1(1,1e9,1,1);
 }
 //cout<<sum[1]<<' ';
 while(q--)
 {int op,numm;cin>>op>>id>>numm;
  if(op==1) //同时更新中位数
  {num=a[id];
   upd1(1,1e9,1,-1);
   num=numm;
   upd1(1,1e9,1,1);
   a[id]=numm;
   cntt=ans=0;
   //啊啊啊，前 n/2 以及后 n/2
   //被诈骗了/fn
   query1(1,1e9,1);
   cntt=0;
   query2(1,1e9,1);
  }
  else
  {num=b[id];
   upd1(1,1e9,1,-1);
   num=numm;
   upd1(1,1e9,1,1);
   b[id]=numm;
   cntt=ans=0;
   query1(1,1e9,1);
   cntt=0;
   query2(1,1e9,1);
  }
  cout<<ans<<'\n';
 }
}

---

### 题解 4：ARC210B

- 作者：Register_int（UID 406941）
- 发布时间：2025-11-16 22:54
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3j68cyhv

最后剩下的数是 $A,B$ 序列拼起来后的前 $n/2$ 小和前 $n/2$ 大。

为方便说明，权值相同时按下标比较。以前 $n/2$ 小为例，在任意时刻，小于它的都不会有 $\ge n/2$ 个数。这就意味着它不可能成为中位数。前 $n/2$ 大同理。而这两种数加起来就已经是序列长度 $n$ 了，所以必然只有这些数。

接下来用你喜欢的方式实现即可。可以写平衡树或者三个 multiset。时间复杂度 $\mathcal{O}(n \log n)$。

---

### 题解 5：AT_arc210_b 题解

- 作者：sea_water（UID 806720）
- 发布时间：2026-11-05 20:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/10f0apu7

被诈骗题诈骗喽QAQ

发现此题把 $A$ 和 $B$ 归并后，只会留下从小到大前 $\frac{n}{2}$ 和后 $\frac{n}{2}$ 个数，证明很简单。

考虑第一次插入 $B_1$ 那么很明显会把此时的中位数删掉~~这是句废话~~，那假如你把此时中位数保留，你会发现因为这个数本来前面就有 $\frac{n}{2}$ 个数，后面也有 $\frac{n}{2}$ 个数，那么到最后，如果每次插入 $B_i$ 都不删中位数，这些积攒的中位数会在最后序列的中间 $m$ 个，那么你只需要维护 $A$ 和 $B$ 归并后前 $\frac{n}{2}$ 和后 $\frac{n}{2}$ 个数就行了

那么开三个 ` multiset ` 就行了，分别维护前 $\frac{n}{2}$ 和后 $\frac{n}{2}$ 个数，还有中间 $m$ 个。

::::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,T;
int a[400005],b[200005];
int t[400005];
multiset<int> aa,bb,cc;
long long ans=0;
int main(){
    scanf("%d%d%d",&n,&m,&T);
    for(int i=1;i<=n;i++){
        scanf("%d",&a[i]);
        t[i]=a[i];
    }
    for(int i=1;i<=m;i++){
        scanf("%d",&b[i]);
        t[i+n]=b[i];
        a[i+n]=b[i];
    }
    sort(a+1,a+n+m+1);
    for(int i=1;i<=n/2;i++) ans+=a[i],aa.insert(a[i]);
    for(int i=m+n;i>=m+n/2+1;i--) ans+=a[i],cc.insert(a[i]);
    for(int i=n/2+1;i<=m+n/2;i++) bb.insert(a[i]);
    while(T--){
        int op,u,v;
        scanf("%d%d%d",&op,&u,&v);
        if(op==2) u+=n;
        auto xx=aa.find(t[u]);
        if(xx!=aa.end()){
            aa.erase(xx);
            ans-=t[u];
        }
        else{
            xx=bb.find(t[u]);
            if(xx!=bb.end()){
                bb.erase(xx);
            }
            else{
                xx=cc.find(t[u]);
                cc.erase(xx);
                ans-=t[u];
            }
        }
        bb.insert(v);
        if((int)aa.size()<n/2){
            xx=bb.begin();
            aa.insert(*xx);
            ans+=*xx;
            bb.erase(xx);
        }
        if((int)cc.size()<n/2){
            auto xx=prev(bb.end());
            cc.insert(*xx);
            ans+=*xx;
            bb.erase(xx);
        }
        auto xa=prev(aa.end());
        auto xb=bb.begin();
        auto xc=prev(bb.end());
        auto xd=cc.begin();
        if(*xa>*xb){
            bb.insert(*xa),aa.insert(*xb);
            ans+=*xb-*xa;
            aa.erase(xa),bb.erase(xb);
        }
        if(*xd<*xc){
            cc.insert(*xc),bb.insert(*xd);
            ans+=*xc-*xd;
            bb.erase(xc),cc.erase(xd);
        }
        printf("%lld\n",ans);
        t[u]=v;
    }
    return 0;
}
/*
1 1 2 3 3 5
*/
```
::::

---

### 题解 6：题解：AT_arc210_b [ARC210B] Remove Median Operations

- 作者：CommandSR（UID 844860）
- 发布时间：2026-08-30 21:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8te05za7

诈骗题。

发现要删除的中位数在序列中的位置变化是连续的，更具体地说，将 $a$ 和 $b$ 归并，删掉的一定是中间的一个区间。这个时候感性理解一下已经可以猜测删掉的是最中间 $m$ 个，即剩下的是最左边 $\frac{n}{2}$ 个和最右边 $\frac{n}{2}$ 个。

考虑到对于一个排名为 $k$ 且 $k\le \frac{n}{2}$ 的元素，它任意时刻的排名一定不大于 $k$，也就不大于 $\frac{n}{2}$，也就永远不会成为中位数。另一边也有 $\frac{n}{2}$ 个永远不会成为中位数，剩下的可能成为的中位数的一共有 $m$ 个，而操作次数又是 $m$，因此这 $m$ 个是必然为中位数的。

维护的话可以权值线段树或者 `multiset` 等支持区间 $k$ 小值的数据结构，由于我的代码过于复杂这里不贴，建议参考题解区其他的。

时间复杂度 $O(n\log n)$。

---

### 题解 7：题解：AT_arc210_b [ARC210B] Remove Median Operations

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2025-12-08 17:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fa30npyn

~~DS 手子写 DS 上瘾了吧。~~

插入第一个 $b$，中位数真删了不太能做，考虑暂且留着处理。

插入第二个 $b$ 时易得准备删的正好是中间两个。

多个 $b$ 同理，发现一定剩下的就是把 $a$ 和 $b$ 归并排序后前 $\displaystyle\frac{n}{2}$ 和后 $\displaystyle\frac{n}{2}$ 个。

然后直接开 $3$ 个 `multiset` 维护。

---

### 题解 8：题解：AT_arc210_b [ARC210B] Remove Median Operations

- 作者：细数繁星（UID 824363）
- 发布时间：2025-11-23 10:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xal8hbvo

[更好的体验。](http://8.130.190.200/blog/?p=25)

## B - Remove Median Operation

[题目传送门。](https://atcoder.jp/contests/arc210/tasks/arc210_b)

### 题目大意

有序列 $\{A_N\}$ 和序列 $\{B_M\}$，满足其均为正整数，以及 $n$ 是偶数。

有 $Q$ 次修改，每次修改有两种类型，且给定 $i_q$ 和 $x_q$：
- 类型 $1$，$A_{i_q}\gets x_q$。
- 类型 $2$，$B_{i_q} \gets x_q$。

每次修改后给出以下答案：

（这些操作不影响序列值）将 $B_j(j=1,2,3,\ldots,M)$ 依次加入序列 $A$ 中，每次加入后删去中位数，求剩下的序列的和。

### 思路

个人感觉 A 比 B 思路难，B 比 A 实现难。

手玩几个样例能发现性质——将 $A$ 和 $B$ 按照值桶排序，每个值上记录该值的数目。则从第一个前面值的和大于等于 $\frac{n}{2}$ 的位置开始，到中间的第一个和大于等于 $m$ 的位置结束，这段的值是要删去的，剩下的就是答案。

手玩一下样例 $1$ 的第一组询问：

此时 $A=(5,1,3,3)$，$B=(1,2)$。将其值映射到另一个数组上，值为其下标在两数组中出现的位置，有 $C=(2,1,2,0,1)$。

前面和为 $\frac{n}{2}$ 的位置截止到 $1$，中间和为 $m$ 的位置截止到 $3$（因为 $\sum_{i=3}^2 C_i=3$。多删了 $1$ 个。

因此要删的值是 $1\times 2+1\times 3$，此时和是 $15$。故答案是 $10$。

修改用线段树或者树状数组维护，查询最早位置用二分。而映射到值域的操作中，值域太宽泛了，空间直接爆掉，所以将所有的 $A_i$、$B_i$、修改操作先存下来，直接离散化再离线化。回头处理这些查询。

因此这道题是比较板子的**权值线段树**。

也许是这道题放的比较松，或者 AtCoder 的评测机太给力了，直接答案二分套上原生的线段树区间查询加持线段树逆天常数它还是过了。**甚至都不用整体二分**。

### 为什么这是正确的

让我们来感性地理解一下这个过程。

一个 $B_j$ 加入后，有三种情况：
- 其大于中位数，中位数右移。
- 其小于中位数，中位数左移。
- 其就是中位数，中位数不动。

所以中位数从一个位置开始，一直左移右移或不动，在序列中的位置变化是连续的。

而其选择的一直是中间的值，所以在刚刚的序列中，也是选择中间 $m$ 个值的和删去。

[提交记录。](https://atcoder.jp/contests/arc210/submissions/71051910)

---

### 题解 9：【#ARC210】B题题解

- 作者：flywen（UID 939027）
- 发布时间：2026-07-01 14:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y2hwhqpx

刷题时候竟然做出来了。

容易发现答案为 $A\cup B$ 的 $\frac{n}{2}$ 小和 $\frac{n}{2}$ 大元素之和。

考虑怎么维护。已经有人写过`multiset`和权值线段树。

然而查排名，我们可以使用`__gnu_pbds`。

这是不可重集，我们给元素加一个独一无二的编号即可实现可重集。

```cpp
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>

using namespace __gnu_pbds;

typedef tree<pair<ll,int>,null_type,less<pair<ll,int>>,rb_tree_tag,tree_order_statistics_node_update>ordered_set;

ordered_set s;
```

每次更新时，删掉旧元素，加上新元素即可，注意排名是从 $0$ 开始的。

```cpp
//将编号p的元素v换为nv
//删掉旧元素
int rk=s.order_of_key({v,p})+1;
s.erase({v,p});
if(rk<=n/2)ans+=-v+s.find_by_order(n/2-1)->first;
else if(rk>m+n/2)ans+=-v+s.find_by_order(m+n/2-1)->first;
//加入新元素
rk=s.order_of_key({nv,p})+1;
if(rk<=n/2)ans+=nv-s.find_by_order(n/2-1)->first;
else if(rk>m+n/2)ans+=nv-s.find_by_order(m+n/2-1)->first;
s.insert({nv,p});
printf("%lld\n",ans);
```

时间复杂度 $O(q\log (n+m))$。

::::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 200010
#define ll long long
#define I return
#define love 0
#define segment_tree ;

long long in(){
	long long k=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){
		if(c=='-')f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
	return k*f;
}

int n,m,q;
ll ans;
ll a[N],b[N];

#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>

using namespace __gnu_pbds;

typedef tree<pair<ll,int>,null_type,less<pair<ll,int>>,rb_tree_tag,tree_order_statistics_node_update>ordered_set;

ordered_set s;

int main(){
	n=in(),m=in(),q=in();
	for(int i=1;i<=n;++i)s.insert({a[i]=in(),i});
	for(int i=1;i<=m;++i)s.insert({b[i]=in(),i+n});
	for(int i=1;i<=n/2;++i){
		ans+=s.find_by_order(i-1)->first;
		ans+=s.find_by_order(m+n-i)->first;
	}
	for(int i=1;i<=q;++i){
		ll o=in(),idx=in(),nv=in();
		ll v=a[idx],p=idx;
		if(o==2){v=b[idx];p+=n;b[idx]=nv;}
		else a[idx]=nv;
		int rk=s.order_of_key({v,p})+1;
		s.erase({v,p});
		if(rk<=n/2)ans+=-v+s.find_by_order(n/2-1)->first;
		else if(rk>m+n/2)ans+=-v+s.find_by_order(m+n/2-1)->first;
		rk=s.order_of_key({nv,p})+1;
		if(rk<=n/2)ans+=nv-s.find_by_order(n/2-1)->first;
		else if(rk>m+n/2)ans+=nv-s.find_by_order(m+n/2-1)->first;
		s.insert({nv,p});
		printf("%lld\n",ans);
	}
	I love segment_tree
}
```
::::

---

### 题解 10：题解：AT_arc210_b [ARC210B] Remove Median Operations

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-06-17 19:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pf59m405

首先就是子问题手模一下很容易就能得出答案是前后 $\frac n 2$ 之数的和，主要难点在于维护这个东西。\
模仿对顶堆的思想，用三个 multiset 分别维护前 $\frac n 2$ 个，中间若干个，后 $\frac n 2$ 个数的可重集，就做完了。\
但我没想到，我用了动态开点线段树，再线段树二分找前后 $\frac n 2$ 的位置再区间求和。由于元素可重，还需考虑同一数字部分贡献的情况，绿题直接变蓝题。\
代码中两个线段树其实可以合并为一个，能省不少空间。

```cpp
#include<bits/stdc++.h>
#define F(x,l,r) for(int x=(l);x<=(r);x++)
#define D(x,r,l) for(int x=(r);x>=(l);x--)
#define pb emplace_back
#define mp make_pair
#define fir first
#define sec second
#define mid ((l+r)/2)
using namespace std;
int rd();template<typename...T>void rd(T&...t);
const int N=2e5,inf=1e9;
struct tree{
	int idx;
	int ls[100*N],rs[100*N];
	long long sum[100*N];
	void add(int&x,int l,int r,int p,int k){
		if(!x)x=++idx;
		sum[x]+=k;
		if(l==r)return;
		if(p<=mid)add(ls[x],l,mid,p,k);
		else add(rs[x],mid+1,r,p,k);
	}
	long long range(int x,int L,int R,int l,int r){
		if(!x)return 0;
		long long res=0;
		if(L<=l&&r<=R)return sum[x];
		if(L<=mid)res+=range(ls[x],L,R,l,mid);
		if(mid+1<=R)res+=range(rs[x],L,R,mid+1,r);
		return res;
	}
	pair<int,int>find(int x,int k,int l,int r){
		if(l==r)return mp(l,k-sum[x]);
		if(k<=sum[ls[x]])return find(ls[x],k,l,mid);
		return find(rs[x],k-sum[ls[x]],mid+1,r);
	}
};
tree ta,tb;
int n,m,q,a[N+1],b[N+1];
int rta,rtb;
signed main(){
	rd(n,m,q);
	F(i,1,n){
		rd(a[i]);
		ta.add(rta,1,inf,a[i],1);
		tb.add(rtb,1,inf,a[i],a[i]);
	}
	F(i,1,m){
		rd(b[i]);
		ta.add(rta,1,inf,b[i],1);
		tb.add(rtb,1,inf,b[i],b[i]);
	}
	while(q--){
		int t=rd(),i=rd(),x=rd();
		if(t==1){
			ta.add(rta,1,inf,a[i],-1);
			tb.add(rtb,1,inf,a[i],-a[i]);
			a[i]=x;
			ta.add(rta,1,inf,a[i],1);
			tb.add(rtb,1,inf,a[i],a[i]);
		}else{
			ta.add(rta,1,inf,b[i],-1);
			tb.add(rtb,1,inf,b[i],-b[i]);
			b[i]=x;
			ta.add(rta,1,inf,b[i],1);
			tb.add(rtb,1,inf,b[i],b[i]);
		}
		pair<int,int>g=ta.find(rta,n/2,1,inf);
		pair<int,int>h=ta.find(rta,n+m-n/2,1,inf);
		long long ans=tb.range(rtb,1,g.fir,1,inf)+1ll*g.fir*g.sec;
		ans+=tb.sum[1]-(tb.range(rtb,1,h.fir,1,inf)+1ll*h.fir*h.sec);
		printf("%lld\n",ans);
	}
}
int rd(){
    int x=0,f=1,ch=getchar();
    while(ch!=EOF&&!isdigit(ch))f=ch=='-'?-1:f,ch=getchar();
    if(ch==EOF)return 0;
    while(isdigit(ch))x=x*10+ch-'0',ch=getchar();
    return x*f;
}
template<typename...T>void rd(T&...t){
	int _rd[]={(t=rd(),0)...};(void)_rd;
}
```

---

### 题解 11：题解：AT_arc210_b [ARC210B] Remove Median Operations

- 作者：rzh01014（UID 776262）
- 发布时间：2025-11-22 22:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jnu93zcy

### 前言：
对于该题的写法很多，有平衡树、集合、树状数组等写法，我场上先想到的是树状数组，就拿这个写了。
### 题意：
给定两个数组 $a$，$b$。定义一次操作为按顺序将 $b$ 中数字放到 $a$ 中，并将位置 $\frac{n}{2}+1$ 上的数移出序列，求最后序列中的数之和。
### 做法：
对于该题目有个结论，最后留在序列中的数一定是集合 $S=a+b$ 中前 $\frac{n}{2}$ 大的数与后 $\frac{n}{2}$ 大的数。  
对于该结论的证明：对于一个数不在前后 $\frac{n}{2}$ 中，必存在某一个时刻有 $\frac{n}{2}$ 个比该数小的数出现在序列中，在后一次操作时，该数被移除。  
现在只需要去维护前后 $\frac{n}{2}$ 个数的和。  
对于这个，可以开两个值域树状数组来分别维护到值 $x$ 的个数与和。在查找时用二分找到拥有 $\frac{n}{2}$ 个数的值域，然后查找出和。  
由于本题的值域比较大，所以应先离散化之后再开值域树状数组，保证空间复杂度。  
时间复杂度为 $O(n\log^2 n)$。
### code:
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5,M=6e5+5;
int n,m,q,a[N],b[N],len,noww[M];
int tr[M],tr2[M];
inline void add1(int x,int va){
	for(;x<=len+1;x+=(x&-x)) tr[x]+=va;
}
inline int query1(int x){
	int ret=0;
	for(;x;x-=(x&-x)) ret+=tr[x];
	return ret;
}
inline void add2(int x,int va){
	for(;x<=len+1;x+=(x&-x)) tr2[x]+=va;
}
inline int query2(int x){
	int ret=0;
	for(;x;x-=(x&-x)) ret+=tr2[x];
	return ret;
}
struct node{
	int op,x,y;
}qus[N];
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>m>>q;
	for(int i=1;i<=n;i++) cin>>a[i],noww[++len]=a[i];
	for(int i=1;i<=m;i++) cin>>b[i],noww[++len]=b[i];
	for(int i=1;i<=q;i++){
		cin>>qus[i].op>>qus[i].x>>qus[i].y;
		noww[++len]=qus[i].y;
	}
	sort(noww+1,noww+1+len);
	len=unique(noww+1,noww+1+len)-noww-1;
	for(int i=1;i<=n;i++) a[i]=lower_bound(noww+1,noww+1+len,a[i])-noww,add1(a[i],1),add2(a[i],noww[a[i]]);
	for(int i=1;i<=m;i++) b[i]=lower_bound(noww+1,noww+1+len,b[i])-noww,add1(b[i],1),add2(b[i],noww[b[i]]);
	for(int i=1;i<=q;i++){
		if(qus[i].op==1){
			int v=lower_bound(noww+1,noww+1+len,qus[i].y)-noww;
			add1(a[qus[i].x],-1);
			add2(a[qus[i].x],-noww[a[qus[i].x]]);
			a[qus[i].x]=v;
			add1(a[qus[i].x],1);
			add2(a[qus[i].x],noww[a[qus[i].x]]);
		}
		else{
			int v=lower_bound(noww+1,noww+1+len,qus[i].y)-noww;
			add1(b[qus[i].x],-1);
			add2(b[qus[i].x],-noww[b[qus[i].x]]);
			b[qus[i].x]=v;
			add1(b[qus[i].x],1);
			add2(b[qus[i].x],noww[b[qus[i].x]]);
		}
		int l=1,r=len,mid,ans=0,da;
		while(l+1<r){
			mid=(l+r)>>1;
			if(query1(mid)<=n/2) l=mid;
			else r=mid;
		}
		da=(query1(l)>=n/2?l:r);
		int x=query1(da);
		if(x>n/2){
			ans+=query2(da-1)+noww[da]*(n/2-query1(da-1));
		}
		else ans+=query2(da);
		l=1,r=len;
		while(l+1<r){
			mid=(l+r)>>1;
			if(n+m-query1(mid)<=n/2) r=mid;
			else l=mid;
		}
		da=(n+m-query1(l)<n/2?l:r);
		int sum=n+m-query1(da);
		ans+=query2(len)-query2(da);
		ans+=(n/2-sum)*noww[da];
		cout<<ans<<"\n";
	}
	return 0;
}
```

---

