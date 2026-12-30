# AT_abc196_e [ABC196E] Filters

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc196_e

## 题目描述

给出整数数列 $A=(a_1,a_2,...,a_n)$，$T=(t_1,t_2,...,t_n)$，$X=(x_1,x_2,...,x_q)$。

定义 $n$ 个函数 $f_1(x),f_2(x),...,f_n(x)$：
$$
f_i(x)=\begin{cases}
x+a_i& t_i=1\\
\max(x,a_i)& t_i=2\\
\min(x,a_i)& t_i=3\\
\end{cases}
$$
对于 $i=1,2,...,q$，求出 $f_n(...f_2(f_1(x_i))...)$ 的值。

## 输入格式

第一行一个整数 $n$，为函数的个数。

接下来 $n$ 行每行两个整数 $a_i,t_i$，含义如题面所示。

下一行有一个整数 $q$，为需要求值的点数。

接下来一行 $q$ 个整数，第 $i$ 个数为 $x_i$。

## 输出格式

输出$q$ 行，第 $i$ 行为 $f_n(...f_2(f_1(x_i))...)$ 的值。

## 样例

### 样例输入 #1

```text
3
-10 2
10 1
10 3
5
-15 -10 -5 0 5
```

### 样例输出 #1

```text
0
0
5
10
10
```

## 提示

对于 $100\%$ 的数据所有输入的值均为整数，$1 \leqslant n,q \leqslant 2 \times 10^5$，$1 \leqslant t_i \leqslant 3$，$|a_i|,|x_i| \leqslant 10^9$。

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：ABC196E 题解

- 作者：liangbowen（UID 367488）
- 发布时间：2023-07-06 13:10
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/ahqwjkhj

## 前言

[题目传送门！](https://www.luogu.com.cn/problem/AT_abc196_e)

[更好的阅读体验？](https://www.cnblogs.com/liangbowen/p/17531887.html)

很有趣的题，取决于思考方向。

## 思路

如果你一开始想着从 $x$ 开始，将某些操作进行某些合并，再用某个数据结构维护，那么你做不出来。

正确的思考方向：将 $x$ 认为是一个未知数，维护一个 $[\text{L}, \text{R}]$ 的范围。

+ $t_i = 1$，$[\text{L}, \text{R}] \to [\text{L}+a_i, \text{R}+a_i]$。
+ $t_i = 2$，$[\text{L}, \text{R}] \to [\max(\text{L},a_i), \max(\text{R},a_i)]$。
+ $t_i = 3$，$[\text{L}, \text{R}] \to [\min(\text{L},a_i), \min(\text{R},a_i)]$。

对于一个 $x$，先将 $t_i=1$ 所增加偏移量补上。然后再把它限制进去 $[\text L,\text R]$ 里，即：答案为 $\max(\text{L}, \min(\text{R}, x + \text{add})$。

## 代码

```cpp
#include <iostream>
#include <cstdio>
using namespace std;
long long min(long long x, int y) {return x < y ? x : y;}
long long max(long long x, int y) {return x > y ? x : y;}
int main()
{
	int n, q; long long minx = -1e18, maxx = 1e18, add = 0;
	scanf("%d", &n);
	while (n--)
	{
		int x, op;
		scanf("%d%d", &x, &op);
		if (op == 1) minx += x, maxx += x, add += x;
		else if (op == 2) minx = max(minx, x), maxx = max(maxx, x);
		else if (op == 3) minx = min(minx, x), maxx = min(maxx, x);
	}
	scanf("%d", &q);
	while (q--)
	{
		int x; scanf("%d", &x);
		printf("%lld\n", max(minx, min(maxx, x + add)));
	}
	return 0;
}
```

希望能帮助到大家！

---

### 题解 2：题解：AT_abc196_e [ABC196E] Filters

- 作者：Big_Dinosaur（UID 835600）
- 发布时间：2025-08-02 16:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sji0a3lx

一个线段树做法。

将题意转化，对一个整数数组 $X$ 进行 $n$ 次操作，第 $i$ 次操作为：

- 若 $t_i=1$，将所有 $X_j$ 增加 $a_i$。
- 若 $t_i=2$，将所有 $X_j$ 变成 $\max(X_j,a_i)$。
- 若 $t_i=3$，将所有 $X_j$ 变成 $\min(X_j,a_i)$。

求出最后的 $X$ 数组。

这是一道经典题。做法很多。以下是我的做法。

将 $X$ 从小到大排序，此时，$t_i=2$ 的操作修改的是一个前缀，$t_i=3$ 的操作修改的是一个后缀。而且修改后的数组仍然满足单调不降。

用线段树维护 $X$ 的最小值和最大值。依次进行 $n$ 个操作，若 $t_i = 1$，全局加 $a_i$。若 $t_i = 2$，线段树二分求出满足 $\max_{j=1}^p X_j \le a_i$ 的最大 $p$，将 $X_1\sim X_p$ 覆盖成 $a_i$。$t_i = 3$ 与 $t_i=2$ 类似，求出满足 $\min_{j=p}^n X_j \ge a_i$ 的最大 $x$，将 $X_p\sim X_n$ 覆盖成 $a_i$。

最后将排序后的 $X$ 还原即可。

代码中将二分和覆盖写在一起。当 $t_i = 2$ 时二分区间 $[l,r]$，若左区间最大值小于 $a_i$，直接在左区间打标记，二分右区间，否则二分左区间。$t_i = 3$ 类似。具体见代码。

```cpp
#include<bits/stdc++.h>
#define int long long
#define ri register int
#define pii pair<int,int>
#define pb push_back
#define mp make_pair
#define fi first
#define se second
using namespace std;
namespace IO{
	char ibuf[(1<<20)+1],*iS,*iT;
	#if ONLINE_JUDGE
		#define gh() (iS==iT?iT=(iS=ibuf)+fread(ibuf,1,(1<<20)+1,stdin),(iS==iT?EOF:*iS++):*iS++)
	#else
		#define gh() getchar()
	#endif
	inline int r(){
		int o=1,p=0;
		char E=gh();
		while(E<'0'||E>'9'){if(E=='-')o=-1;E=gh();}
		while(E>='0'&&E<='9'){p=(p<<1)+(p<<3)+(E^48);E=gh();}
		return o*p;
	}
	inline char gc(){char q=gh();while(q<=' ')q=gh();return q;}
	inline string gs(){string s="";char g=gh();while(g<=' ')g=gh();while(g>' '){s+=g;g=gh();}return s;}
	inline void Wi(int E){
		if(E==0)return;if(E<0){E=-E;putchar('-');}
		Wi(E/10);putchar((E%10)^48);
	}
	inline void wln(int J){if(J==0)putchar('0');else Wi(J);putchar('\n');}
	inline void w(int J){if(J==0)putchar('0');else Wi(J);}
	inline void ww(int J){if(J==0)putchar('0');else Wi(J);putchar(' ');}
}
using namespace IO;
const int inf=1e17,N=4e5+30;
namespace D1n0{
	int n,a[N],t[N],q,Ans[N];
	struct sgt{
		int l,r,ma,mi;
	};
	sgt operator + (sgt a,sgt b){
		sgt Ans;
		Ans.l=a.l,Ans.r=b.r;
		Ans.ma=max(a.ma,b.ma);
		Ans.mi=min(a.mi,b.mi);
		return Ans;
	}
	pii Q[N];
	struct SGTree{
		#define mid (l+r>>1)
		#define ls (id<<1)
		#define rs (id<<1|1)
		sgt a[N*5];
		int lz1[N*5],lz2[N*5];
		inline void make1(int id,int x){
			a[id].ma=a[id].mi=x;
			lz1[id]=x;
			lz2[id]=0;
		}
		inline void make2(int id,int x){
			a[id].ma+=x;
			a[id].mi+=x;
			lz2[id]+=x;
		}
		inline void pushdown(int id){
			if(lz1[id]!=inf){
				make1(ls,lz1[id]);
				make1(rs,lz1[id]);
			}
			make2(ls,lz2[id]);make2(rs,lz2[id]);
			lz1[id]=inf;lz2[id]=0;
		}
		inline void build(int id,int l,int r){
			lz1[id]=inf;
			if(l==r){
				a[id].l=a[id].r=r;
				a[id].ma=a[id].mi=Q[l].fi;
				return;
			}
			build(ls,l,mid);build(rs,mid+1,r);
			a[id]=a[ls]+a[rs];
		}
		inline void upd1(int x){pushdown(1);make2(1,x);}
		inline void upd2(int id,int x){
			int l=a[id].l,r=a[id].r;
			pushdown(id);
			if(l==r){
				if(a[id].ma<x)make1(id,x);
				return;
			}
			if(a[ls].ma<x)make1(ls,x),upd2(rs,x);
			else upd2(ls,x);
			a[id]=a[ls]+a[rs];
		}
		inline void upd3(int id,int x){
			int l=a[id].l,r=a[id].r;
			pushdown(id);
			if(l==r){
				if(a[id].mi>x)make1(id,x);
				return;
			}
			if(a[rs].mi>x)make1(rs,x),upd3(ls,x);
			else upd3(rs,x);
			a[id]=a[ls]+a[rs];
		}
		inline void ask(int id){
			int l=a[id].l,r=a[id].r;
			pushdown(id);
			if(l==r){
				Ans[Q[l].se]=a[id].ma;return;
			}
			ask(ls);ask(rs);
		}
	}T;
	inline void zyt(){
		n=r();
		for(ri i=1;i<=n;++i)a[i]=r(),t[i]=r();
		q=r();
		for(ri i=1;i<=q;++i)Q[i].fi=r(),Q[i].se=i;
		sort(Q+1,Q+1+q);
		T.build(1,1,q);
		for(ri i=1;i<=n;++i){
			if(t[i]==1)T.upd1(a[i]);
			if(t[i]==2)T.upd2(1,a[i]);
			if(t[i]==3)T.upd3(1,a[i]);
		}
		T.ask(1);
		for(ri i=1;i<=q;++i)wln(Ans[i]);
	}
}
signed main(){D1n0::zyt();}
```

---

### 题解 3：[ABC196E] Filters 题解

- 作者：DengDuck（UID 501947）
- 发布时间：2024-01-31 12:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l1b5zvoj

比较有意思的离线题。

我们把询问按照值的大小排序，不难发现这个单调性会一直保存下去，然后 $\max$ 和 $\min$ 操作相当于将开头和结尾的一些询问变成一样的，那你可以把一样的询问删掉，最后用并查集找到你和什么询问是一样的。

找 $\max$ 和 $\min$ 操作的操作范围二分即可。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define pLL pair<LL,LL>
#define fir first
#define sec second
using namespace std;
const LL N=2e5+5;
LL n,q,t[N],a[N],L,R,ans[N],fa[N];
pLL Q[N];
LL find(LL x)
{
	if(x==fa[x])return  x;
	return fa[x]=find(fa[x]);
}
int main()
{
	scanf("%lld",&n);
	for(int i=1;i<=n;i++)
	{
		scanf("%lld%lld",&a[i],&t[i]);
	}
	LL k=0;
	scanf("%lld",&q);
	for(int i=1;i<=q;i++)
	{
		LL x;
		scanf("%lld",&x);
		Q[i]={x,i};
	}
	for(int i=1;i<=q;i++)fa[i]=i;
	sort(Q+1,Q+q+1);
	L=1,R=q;
	for(int i=1;i<=n;i++)
	{
		if(t[i]==1)
		{
			k+=a[i];
			continue;
		}
		a[i]-=k;
		if(t[i]==2)
		{
			if(Q[L].fir>=a[i])continue;
			int pos=upper_bound(Q+L,Q+R+1,(pLL){a[i],0ll})-Q;
			for(int j=L;j<pos;j++)
			{
				fa[Q[j].sec]=Q[pos-1].sec;
			}
			Q[pos-1].fir=a[i];
			L=pos-1;
		}
		if(t[i]==3)
		{
			if(Q[R].fir<=a[i])continue;
			int pos=lower_bound(Q+L,Q+R+1,(pLL){a[i],n})-Q;
			for(int j=pos;j<=R;j++)
			{
				fa[Q[j].sec]=Q[pos].sec;
			}
			Q[pos].fir=a[i];
			R=pos;			
		}
	}
	for(int i=1;i<=q;i++)
	{
		ans[Q[i].sec]=Q[i].fir+k;
	}
	for(int i=1;i<=q;i++)
	{
		printf("%lld\n",ans[find(i)]);
	}
}
```

---

### 题解 4：题解：AT_abc196_e [ABC196E] Filters

- 作者：_GW_（UID 809249）
- 发布时间：2024-12-24 16:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9dx5iwxy

## 思路

1. 首先把操作一分离出来。如何分离？从 $t_1$ 遍历到 $t_n$，可以记录一个 $sum$，为当前为止操作一所加的数的总和，然后操作二，三的 $x_i$ 各减一个 $sum$，最后输出时每个答案再加一个 $sum$，就可以只考虑操作二，三了。

2. 发现对于操作二，小于 $a_i$ 的 $x_j$ 会变成 $a_i$，对于操作三，大于 $a_i$ 的 $x_j$ 会变成 $a_i$，久而久之 $x$ 的范围会越来越小。

3. 那么就考虑处理出一个答案可能在的区间，遇到操作二就把左右端点同时与 $a_i$ 取 $\max$，操作三就取 $\min$。

4. 最后，对于每个 $x_i$，若不在答案区间内，就把它放到答案区间内，别忘了加上 $sum$。

## code

```
#include <bits/stdc++.h>
using namespace std;
#define int long long//因为操作一，所以要开long long 
const int N=2e5+5;
int a[N],res[N],t[N],n,m,k,x,y,z,sum,Mi=-1e18,Ma=1e18;//初始答案区间记得赋极值 
signed main()
{
  cin>>n;
  for(int i=1;i<=n;i++) 
  {
    cin>>a[i]>>t[i];
    if(t[i]==1) 
    {
      sum+=a[i];//提取出操作一 
    }
    else if(t[i]==2)
    {
      Ma=max(Ma,a[i]-sum);
      Mi=max(Mi,a[i]-sum);//更新答案所在区间，记得减去sum 
    }
    else
    {
      Mi=min(Mi,a[i]-sum);
      Ma=min(Ma,a[i]-sum);//同上 
    }
  }
  cin>>m;
  for(int i=1;i<=m;i++)
  {
    cin>>x;
    cout<<max(Mi,min(Ma,x))+sum<<'\n';//把X弄到答案区间内并加上操作一 
  }
  return 0;
 } 
```

---

### 题解 5：题解：AT_abc196_e [ABC196E] Filters

- 作者：Ryan_Adam（UID 538159）
- 发布时间：2024-12-04 08:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z68d0d01

## 题解：AT_abc196_e [ABC196E] Filters
### Solution
我们发现对于单个的 $x$ 求这个函数值是 $\mathcal O(n)$ 的，复杂度显然不对。

观察式子性质，发现 $t$ 相当于操作序列，操作 $1,2,3$ 分别是进行数值的偏移，限定最小值，限定最大值。那我们可以提前预处理跑出最终限定后的合法区间，再对于每个 $x_i$ 都把所有的偏移量加上，在合法区间内就是它本身，否则就是取左端点或右端点。
### Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5;
const int INF=0x7fffffff;
int t[N],a[N];
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n;
    cin>>n;
    int l=-INF,r=INF;
    int sumt=0;
    for(int i=1;i<=n;i++)
    {
        cin>>a[i]>>t[i];
        if(t[i]==1)l+=a[i],r+=a[i],sumt+=a[i];
        else if(t[i]==2)l=max(l,a[i]),r=max(r,a[i]);
        else if(t[i]==3)r=min(r,a[i]),l=min(l,a[i]);
    }
    // cout<<l<<" "<<r<<" "<<sumt<<endl;
    int q;
    cin>>q;
    while(q--)
    {
        int x;
        cin>>x;
        x+=sumt;
        cout<<max(l,min(r,x))<<endl;
    }
    
    return 0;
}

```

---

### 题解 6：AT_abc196_e

- 作者：expecto__patronum（UID 992190）
- 发布时间：2023-11-04 15:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jsb3apmx

## 思路：
图象是分段函数，自变量从负无穷到 $x=a[i]$ 时图象是一三象限角平分线的一部分，其余部分函数值等于 $a[i]$。

然后我们发现经过这些函数的加工后它有最小值（下界）和最大值（上界），遇到 $t[i]=1$ 时，下界和上界都加上 $a[i]$，并记录$t[i]=1$ 时 $a[i]$ 的和。

遇到 $t[i]=2$ 或 $t[i]=3$ 时，下界和上界都分别 $min/max$ 上这个值。（里层 $min$，$max$ 函数的值域作外层函数的定义域，这个可以自己画图模拟一下过程)
## Code:
```
#include<bits/stdc++.h>
#define re register 
#define N 200010
#define int long long
#define inf 2e18
using namespace std;
int n,tmp,l,h,q;
int a[N],t[N];
template <class T> inline void read(T &x)
{
	x=0;int g=1;char ss=getchar();
	for (;ss>'9'||ss<'0';ss=getchar()) if (ss=='-') g=-1;
	for (;ss<='9'&&ss>='0';ss=getchar()) x=(x<<1)+(x<<3)+(ss^48);	
	x*=g;
}
inline int doit(int x)
{
	if (x<l) return l;if (x>h) return h;return x;
}
signed main()
{
	re int i,j,op,x;
	read(n);
	for (i=1;i<=n;i++)
		read(a[i]),read(t[i]);
	l=-inf,h=inf;
	for (i=1;i<=n;i++)
	{
		if (t[i]==1)	tmp+=a[i],l+=a[i],h+=a[i];
		else if (t[i]==2) l=max(l,a[i]),h=max(h,a[i]);
		else l=min(l,a[i]),h=min(h,a[i]);
	}
	read(q);
	while(q--)
	{
		read(x);
		printf("%lld\n",doit(x+tmp));
	}
	return 0;
}
```
[更好阅读体验](https://www.cnblogs.com/Ritalc/p/14574950.html)

---

