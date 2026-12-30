# AT_abc384_g [ABC384G] Abs Sum

- 难度：提高+/省选−（difficulty=5）
- 标签：莫队, 树状数组, 分块
- 提供者：洛谷
- 时间限制：5000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc384_g

## 题目描述

给定长度为 $N$ 的整数序列 $A,B$ 和长度为 $K$ 的正整数序列 $X,Y$，对于 $k=1,2,3,...,K$，求 $\sum_{i = 1}^{X_k} \sum_{j = 1}^{Y_k} |A_i-B_j|$。

## 输入格式

第一行输入一个整数 $N$。  
第二行输入 $N$ 个整数 $A_1,A_2,A_3,...,A_N$。  
第三行输入 $N$ 个整数 $B_1,B_2,B_3,...,B_N$。  
第四行输入一个整数 $K$。  
接下来共 $K$ 行，每行两个整数，第 $i$ 行输入的数为 $X_i,Y_i$。

## 输出格式

输出共 $K$ 行，每行一个整数，第 $i$ 行表示当 $k=i$ 时的结果。

## 样例

### 样例输入 #1

```text
2
2 4
3 5
4
1 1
1 2
2 1
2 2
```

### 样例输出 #1

```text
1
4
2
6
```

### 样例输入 #2

```text
5
1163686 28892 1263085 2347878 520306
1332157 1202905 2437161 1291976 563395
5
5 3
1 5
2 3
1 2
5 5
```

### 样例输出 #2

```text
13331322
2209746
6366712
207690
20241215
```

## 提示

### 样例解释
#### 测试数据1
当 $k=1$ 时，答案为 $|A_1-B_1|=1$，因此第 $1$ 行输出一个整数 $1$。    
当 $k=2$ 时，答案为 $|A_1-B_1|+|A_1-B_2|=1+3=4$，因此第 $2$ 行输出一个整数 $4$。  
当 $k=3$ 时，答案为 $|A_1-B_1|+|A_2-B_1|=1+1=2$，因此第 $3$ 行输出一个整数 $2$。  
当 $k=4$ 时，答案为 $|A_1-B_1|+|A_1-B_2|+|A_2-B_1|+|A_2-B_2|=1+3+1+1=6$，因此第 $4$ 行输出一个整数 $6$。

### 数据范围
- $1 \leq N \leq 10^5$
- $0 \leq A_i,B_j \leq 2 \times 10^8$
- $1 \leq K \leq 10^4$
- $1 \leq X_k,Y_k \leq N$

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_abc384_g [ABC384G] Abs Sum

- 作者：RainRecall（UID 761125）
- 发布时间：2024-12-15 14:53
- 点赞：27
- 原文链接：https://www.luogu.com.cn/article/ny3z5c1i

如你所见，这是一道 diff 为 $2343$ 的题目，看上去十分困难。

你十分惊慌，恐怕这道题你根本就无法做出来，马上就要面临着 rating $-114$ 的到来。

你冷静地思考了一会，发现这是你最擅长的莫队题目，你逐渐有了一些自信。

你发现如果运用莫队的技巧，那么问题就变成了：每次往 $a,b$ 中添加或删除一个值，然后维护 $\sum|a_i-b_j|$ 的值。这个问题当然是好做的，比如我们添加了一个 $a_i$，那么 $\sum\limits_j |a_i-b_j|$ 就是它产生的贡献，我们只需要分 $b_j\le a_i$ 和 $b_j>a_i$ 两种情况计算贡献即可。对于这一部分，可以把数组离散化之后将值放到树状数组上，解决这个偏序问题。

但是这个做法不会 TLE 吗？

在耀眼的光芒中，你看见了可爱的 lxy。她告诉你，你取块长为 $\frac{n}{\sqrt m}$，常数不要太大，就能稳过这题，时间复杂度是 $O(n\sqrt m \log n)$。

你非常高兴，很快就打出了一份代码，你调了二十分钟后，获得了一个绿色的 AC。


```cpp
#include<bits/stdc++.h>
#define N 200005
#define int long long
using namespace std;
int n,m,a[N],b[N],vala[N],valb[N],ls[N],t,sum,siz=1e3,ans,rr[N];
struct yhb{
	int l,r,id;
}qwq[N];
int cmp(yhb x,yhb y){
	if(x.l/siz!=y.l/siz)return x.l<y.l;
	return (x.l/siz)&1?x.r<y.r:x.r>y.r;
}
struct BIT{
	int c[N];
	void add(int x,int k){
		while(x<=t)c[x]+=k,x+=x&-x;
	}
	int ask(int x){
		int ans=0;
		while(x)ans+=c[x],x-=x&-x;
		return ans;
	}
	int query(int l,int r){
		return ask(r)-ask(l-1);
	}
}A,Acnt,B,Bcnt;
void addx(int x,int k){
	//cout<<"a:"<<x<<" "<<k<<'\n';
	ans+=k*(Bcnt.query(1,a[x])*vala[x]-B.query(1,a[x]));
	ans+=k*(B.query(a[x]+1,t)-Bcnt.query(a[x]+1,t)*vala[x]);
	A.add(a[x],k*vala[x]);Acnt.add(a[x],k);
	//cout<<ans<<'\n';
}
void addy(int x,int k){
	//cout<<"b:"<<x<<" "<<k<<'\n';
	ans+=k*(Acnt.query(1,b[x])*valb[x]-A.query(1,b[x]));
	ans+=k*(A.query(b[x]+1,t)-Acnt.query(b[x]+1,t)*valb[x]);
	B.add(b[x],k*valb[x]);Bcnt.add(b[x],k);
	//cout<<ans<<'\n';
}
signed main(){
	cin>>n;
	for(int i=1;i<=n;++i)cin>>a[i],vala[i]=a[i],ls[++t]=a[i];
	for(int i=1;i<=n;++i)cin>>b[i],valb[i]=b[i],ls[++t]=b[i]; 
	sort(ls+1,ls+t+1);
	for(int i=1;i<=n;++i)a[i]=lower_bound(ls+1,ls+t+1,a[i])-ls;
	for(int i=1;i<=n;++i)b[i]=lower_bound(ls+1,ls+t+1,b[i])-ls;
	cin>>m;
	for(int i=1;i<=m;++i)cin>>qwq[i].l>>qwq[i].r,qwq[i].id=i;
	sort(qwq+1,qwq+m+1,cmp);
	int l=0,r=0;
	for(int i=1;i<=m;++i){
		while(l>qwq[i].l)addx(l--,-1);
		while(r>qwq[i].r)addy(r--,-1);
		while(l<qwq[i].l)addx(++l,1);
		while(r<qwq[i].r)addy(++r,1);
		//cout<<l<<" "<<r<<'\n';
		rr[qwq[i].id]=ans;
	}
	for(int i=1;i<=m;++i)cout<<rr[i]<<'\n';
	return 0;
}
```

熟悉我的朋友们可能发现了，这篇文章和我的 [abc380g](https://www.luogu.com.cn/article/e2plnt1n) 题解有什么太大区别？

其实是有的，就是：

![](https://cdn.luogu.com.cn/upload/image_hosting/21dunfwl.png
)

这次我成功了。

---

### 题解 2：ABC384G Abs sum

- 作者：lzyqwq（UID 539211）
- 发布时间：2024-12-14 21:53
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/pbnl1k6u

锐评一下带 $\log n$ 的官解有没有素质啊。

> - 给出长度为 $n$ 的序列 $a,b$，$q$ 次询问 $x,y$，求 $\sum\limits_{i=1}^x\sum\limits_{j=1}^y|a_i-b_j|$。
>
> - $n,q\le 10^5$。

考虑以 $B=\mathcal{O}(\sqrt n)$ 为块长分块。

预处理 $F_{i,j}$ 表示 $a$ 的前 $i$ 块与 $b$ 的前 $j$ 块的答案。可以枚举 $j$，记块 $j$ 的右端点为 $r$，然后指针 $p$ 从 $1$ 扫到 $n$，先维护好 $b_1\sim b_j$ 的信息，$p$ 每扫到一个新的值就查询 $p$ 与 $b_1\sim b_j$ 的贡献并统计。每扫到一个块的右端点就记录一下答案。

一共 $\mathcal{O}(n)$ 次修改和 $\mathcal{O}(n\sqrt n)$ 次查询，容易使用 $\mathcal{O}(\sqrt n)-\mathcal{O}(1)$ 的分块维护。

剩余的贡献形如散块对一段前缀。注意到散块元素只有 $\mathcal{O}(\sqrt n)$ 个，可以暴力累加所有元素的贡献。考虑把散块挂在前缀的右端点，扫描线维护前缀信息，然后遍历散块内的元素查询。同样使用 $\mathcal{O}(\sqrt n)-\mathcal{O}(1)$ 的分块维护。注意到散块形如一个区间，因此直接在前缀右端点上挂一个区间即可。这样空间线性。

时间复杂度为 $\mathcal{O}(n\sqrt n)$，空间复杂度为 $\mathcal{O}(n)$。

[AC Link & Code](https://atcoder.jp/contests/abc384/submissions/60897506)

---

### 题解 3：题解：AT_abc384_g [ABC384G] Abs Sum

- 作者：F1raC0de（UID 528430）
- 发布时间：2024-12-15 21:30
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/je0x10o4

我们发现，这就是给你一个矩阵，第 $i$ 行第 $j$ 列的权值是 $\left | A_i - B_j \right |$，有 $k$ 个询问，每次问你矩阵里 $(1,1)$ 到 $(x,y)$ 的和。

然后我么发现每个矩阵都有一个 $(1, 1)$ 固定，只有 $(x,y)$ 在变，所以就直接类似一维莫队，然后维护两个权值线段树，一个维护当前扫到的所有 $B_j$，另一个维护当前扫到的所有 $A_i$。

然后考虑新加一个 $x + 1$，那么就是说多了 $\sum \left | A_{x + 1} - B_j \right |$，那么就把绝对值拆开，然后就是在维护 $B$ 的权值线段树上，查 $\le A_{x + 1}$ 的 $B_j$ 的和以及数量，以及 $> A_{x + 1}$ 的 $B_j$ 的和以及数量，然后删除和关于 $y$ 的类似，然后就做完了。

---

### 题解 4：大家好，我赛时没过【小粉兔】莫队题。（[ABC384G]）

- 作者：q1uple（UID 539133）
- 发布时间：2024-12-15 16:13
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/2zhleqqr

赛时秒了但没时间写了/ll，~~写一篇题解纪念一下~~。\
注意到问题中没有修改,又因为 $ 1\le\ N\le\ 10^5 $，考虑一下莫队。\
绝对值是很好拆开的，比如对于 $ \displaystyle\ \sum_{j=1}^{K}\ \left|X-B_j\ \right| $ 这样的式子，可以先对于 $X < B_j$ 的部分进行处理，再对 $X \ge B_j$ 进行处理，只需要维护区间和即可。\
注意到 $1\le\ K\le\ 10^4$，我们在莫队过程中顺便用 $2$ 个树状数组分别维护 $A$，$B$ 两个序列，用莫队跑一遍就做完了。\
时间复杂度是 $O(n \sqrt{k} \log k)$ 的。可以通过。\
代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=4e5+6,mod=1e9+7,INF=2e9;
typedef unsigned long long ull;
typedef long long ll;
typedef pair<int,int> pii;
typedef pair<double,double> pdd;
#define qmi(a,b) a=min(a,b)
#define qma(a,b) a=max(a,b)
#define rep(i,l,r) for(int i=(l);i<=(r);i++)
#define atrep(i,l,r) for(int i=(r);i>=(l);i--)
#define vec vector<int>
#define pb push_back
namespace fast_IO {
#define IOSIZE 100000
	char ibuf[IOSIZE], obuf[IOSIZE], *p1 = ibuf, *p2 = ibuf, *p3 = obuf;
#define getchar() ((p1==p2)and(p2=(p1=ibuf)+fread(ibuf,1,IOSIZE,stdin),p1==p2)?(EOF):(*p1++))
#define putchar(x) ((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
#define isdigit(ch) (ch>47&&ch<58)
#define isspace(ch) (ch<33)
	template<typename T> inline T read() { T s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s * w; }
	template<typename T> inline bool read(T &s) { s = 0; int w = 1; char ch; while (ch = getchar(), !isdigit(ch) and (ch != EOF)) if (ch == '-') w = -1; if (ch == EOF) return false; while (isdigit(ch)) s = s * 10 + ch - 48, ch = getchar(); return s *= w, true; }
	template<typename T> inline void print(T x) { if (x < 0) putchar('-'), x = -x; if (x > 9) print(x / 10); putchar(x % 10 + 48); }
	inline bool read(char &s) { while (s = getchar(), isspace(s)); return true; }
	inline bool read(char *s) { char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) *s++ = ch, ch = getchar(); *s = '\000'; return true; }
	inline void print(char x) { putchar(x); }
	inline void print(char *x) { while (*x) putchar(*x++); }
	inline void print(const char *x) { for (int i = 0; x[i]; i++) putchar(x[i]); }
	inline bool read(std::string& s) { s = ""; char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) s += ch, ch = getchar(); return true; }
	inline void print(std::string x) { for (int i = 0, n = x.size(); i < n; i++) putchar(x[i]); }
	inline bool read(bool &b) { char ch; while(ch=getchar(), isspace(ch)); b=ch^48; return true; }
	inline void print(bool b) { putchar(b+48); }
	template<typename T, typename... T1> inline int read(T& a, T1&... other) { return read(a) + read(other...); }
	template<typename T, typename... T1> inline void print(T a, T1... other) { print(a), print(other...); }
	struct Fast_IO { ~Fast_IO() { fwrite(obuf, p3 - obuf, 1, stdout); } } io;
	template<typename T> Fast_IO& operator >> (Fast_IO &io, T &b) { return read(b), io; }
	template<typename T> Fast_IO& operator << (Fast_IO &io, T b) { return print(b), io; }
#define cout io
#define cin io
#define endl '\n'
} using namespace fast_IO;
int bl[N],S,n;
struct que{
	int l,r,id;
	bool operator <(const que &x) const{
		if(bl[l]!=bl[x.l])	return bl[l]<bl[x.l];
		if(bl[l]&1)	return r<x.r;return r>x.r;
	}
}g[N]; 
int a[N],b[N];
int lsha[N],lshb[N];
vec lsh;
int ans[N];
const int SZ=N-5;
struct BIT{
	#define lowbit(x)  ((x)&(-x))
	pii t[N];
	void add(int x,int l,int p){
		while(x<=SZ){t[x].first+=l,t[x].second+=p;x+=lowbit(x);}
	}
	pii query(int x){
		int res=0,ans=0;
		while(x){
			res+=t[x].first;
			ans+=t[x].second;
			x-=lowbit(x);
		}
		return {res,ans};
	}	
}T[2];
int ANS=0; 
pii operator -(pii x,pii y){
	return {x.first-y.first,x.second-y.second};
}
void add(int x,int id){
	if(id==0){
		pii l=T[1].query(lsha[x]);	
		pii r=T[1].query(SZ)-T[1].query(lsha[x]);
		ANS+=(l.second*a[x]-l.first);
		ANS+=(r.first-(r.second)*a[x]);
		T[0].add(lsha[x],a[x],1);
	}else{
		pii l=T[0].query(lshb[x]);	
		pii r=T[0].query(SZ)-T[0].query(lshb[x]);
		ANS+=(l.second*b[x]-l.first);
		ANS+=(r.first-r.second*b[x]);
		T[1].add(lshb[x],b[x],1);
	}
}
void del(int x,int id){
	if(id==0){
		pii l=T[1].query(lsha[x]);	
		pii r=T[1].query(SZ)-T[1].query(lsha[x]);
		ANS-=(l.second*a[x]-l.first);
		ANS-=(r.first-r.second*a[x]);
		T[0].add(lsha[x],-a[x],-1);
	}else{
		pii l=T[0].query(lshb[x]);	
		pii r=T[0].query(SZ)-T[0].query(lshb[x]);
		ANS-=(l.second*b[x]-l.first);
		ANS-=(r.first-r.second*b[x]);
		T[1].add(lshb[x],-b[x],-1);
	}
}
signed main(){
	cin>>n;
	S=sqrt(n);
	rep(i,1,n)	bl[i]=(i-1)/S+1;
	rep(i,1,n)	cin>>a[i];
	rep(i,1,n)	cin>>b[i];
	rep(i,1,n)	lsh.pb(a[i]);
	rep(i,1,n)	lsh.pb(b[i]);
	sort(lsh.begin(),lsh.end());
	rep(i,1,n)	lsha[i]=lower_bound(lsh.begin(),lsh.end(),a[i])-lsh.begin()+1;
	rep(i,1,n)	lshb[i]=lower_bound(lsh.begin(),lsh.end(),b[i])-lsh.begin()+1;	
	int q;
	cin>>q;
	rep(i,1,q){
		cin>>g[i].l>>g[i].r;g[i].id=i;
	}
	sort(g+1,g+q+1);
	int L=0,R=0;
	rep(i,1,q){
		while(g[i].l<L)	del(L--,0);
		while(g[i].r>R)	add(++R,1);
		while(g[i].l>L)	add(++L,0);
		while(R>g[i].r)	del(R--,1);
		ans[g[i].id]=ANS;
	}
	rep(i,1,q)	cout<<ans[i]<<endl;
}
```

---

### 题解 5：AT_abc384_g

- 作者：HasNoName（UID 847051）
- 发布时间：2024-12-15 17:49
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/yy2da20i

### 思路
考虑莫队。

将每对询问的 $X_i$ 和 $Y_i$ 分别看成一维。

对于一个 $|A_i-B_j|$ 的询问，考虑将 $A_i\ge B_j$ 和 $A_i<B_j$ 的情况分类讨论。

用树状数组维护即可。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=200005;
typedef long long ll;
unordered_map<int,int>mxmn;
struct Q
{
	int x,y,w;
}q[N];
int a[N],b[N],tmp[N],p[N],c[3][N],n,mnmx[N];//不要把mnmx开成unordered_map
ll s[3][N],sum,ans[N];
bool cmp(Q a,Q b)//莫队
{
	if(p[a.x]!=p[b.x])return a.x<b.x;
	if(p[a.x]&1)return a.y<b.y;
	return a.y>b.y;
}
void tradd(int x,int t,int f)//树状数组
{
	int u=x;
	for(;x<=n+n;x+=x&(-x))
	{
		c[t][x]+=f;
		s[t][x]+=f*mnmx[u];
	}
}
ll getcnt(int x,int t)
{
	ll sum=0;
	for(;x;x-=x&(-x))
		sum+=c[t][x];
	return sum;
}
ll getsum(int x,int t)
{
	ll sum=0;
	for(;x;x-=x&(-x))
		sum+=s[t][x];
	return sum;
}
void add(int x,int t,int f)//莫队移动下标是的增与减。x：数字，t：那个数组，f：增还是减
{
	if(t==1)//分A和B数组讨论
	{
		sum+=f*(mnmx[x]*getcnt(x,2)-getsum(x,2)+getsum(n+n,2)-
			getsum(x,2)-mnmx[x]*(getcnt(n+n,2)-getcnt(x,2)));//分类讨论（大小）
		tradd(x,t,f);
	}
	else
	{
		sum+=f*(mnmx[x]*getcnt(x,1)-getsum(x,1)+getsum(n+n,1)-
			getsum(x,1)-mnmx[x]*(getcnt(n+n,1)-getcnt(x,1)));
		tradd(x,t,f);
	}
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int T,t;
	cin>>n;
	t=sqrt(n);
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		p[i]=(i-1)/t+1;//分块
		tmp[i]=a[i];
	}
	for(int i=1;i<=n;i++)
	{
		cin>>b[i];
		tmp[i+n]=b[i];
	}
	sort(tmp+1,tmp+n+n+1);
	int k=0;
	tmp[0]=-1;
	for(int i=1;i<=n+n;i++)
		if(tmp[i]!=tmp[i-1])
		{
			mxmn[tmp[i]]=++k;
			mnmx[k]=tmp[i];
		}
	cin>>T;
	for(int i=1;i<=T;i++)
	{
		cin>>q[i].x>>q[i].y;
		q[i].w=i;//离线
	}
	sort(q+1,q+T+1,cmp);
	for(int i=1;i<=n;i++)
	{
		a[i]=mxmn[a[i]];
		b[i]=mxmn[b[i]];
	}
	ll l=0,r=0;
	for(int i=1;i<=T;i++)//莫队
	{
		while(l<q[i].x)add(a[++l],1,1);//下标移动
		while(l>q[i].x)add(a[l--],1,-1);
		while(r<q[i].y)add(b[++r],2,1);
		while(r>q[i].y)add(b[r--],2,-1);
		ans[q[i].w]=sum;//得到答案
	}
	for(int i=1;i<=T;i++)cout<<ans[i]<<'\n';
	return 0;
}
```

---

### 题解 6：题解：AT_abc384_g [ABC384G]  Abs Sum

- 作者：huangjinxiu（UID 466276）
- 发布时间：2024-12-14 23:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zslaff4d

定义 $f(x,y)={\sum_{i=1}^{x}\sum_{j=1}^{y}}\left\vert A_i-B_j\right\vert$ 即询问 $(x,y)$ 的答案。
 
发现 $f(x,y)$ 转移到 $f(x,y+1)$，$f(x+1,y)$，$ f(x-1,y)$，$f(x,y-1)$ 可以快速处理。并且观察到询问总数很小，于是自然地想到莫队。

以 $f(x,y)\rightarrow f(x+1,y)$ 为例（其余的同理）：

$f(x+1,y)=f(x,y)+(f(x+1,y)-f(x,y))$

$f(x+1,y)=f(x,y)+\sum_{j=1}^{y}\left\vert A_{x+1}-B_j\right\vert$ 

我们考虑把绝对值拆开分别算 ，只需要获取数组 $B$ 的前 $y$ 个元素中的所有小于等于 $A_{x+1}$ 的值的个数 $siz$ 与和总和 $val$。这部分的贡献为 $siz\times A_{x+1}-val$。剩下部分都是大于 $A_{x+1}$ 的数，贡献为 $\sum_{j=1}^{y}B_j -val-(y-siz)\times A_{x+1}$，第一项求和可以简单前缀和直接做。

上述操作中求(前缀)区间小于等于某个数的所有数的和与个数可以用主席树轻松完成。单次复杂度为 $O(\log{V})$( $V$ 表示未离散化的值域，懒得写离散化了)。~~写完发现其实可以直接用值域树状数组维护~~

还要注意 $n,q$ 不同阶，块长取 $\frac {n} {\sqrt{q}}$ 效率最高。复杂度为 $O(n\sqrt{q}\log{V})$，常数可能比较大。

代码如下：
```cpp
#include<bits/stdc++.h>
#define int long long //坏习惯  
#define pii pair<int,int>
#define fi first
#define se second
#define pb emplace_back
#define ld long double
using namespace std;
namespace IO{
	const int maxn=(1<<20);char *p1,*p2,buf[maxn];
	#define gc() (p1==p2&&(p2=(p1=buf)+fread(buf,1,maxn,stdin),p1==p2)?EOF:*p1++)
	int read(){
		int f=1,k=0;char c;
		while(!isdigit(c=gc()))if(c=='-')f=-1;
		while(isdigit(c))k=k*10+c-48,c=gc();
		return f*k;
	}
	void write(int k,char c){
		if(k<0){putchar('-');k=-k;}
		char st[21];int top=0;
		do{st[++top]=(k%10)|48,k/=10;}while(k);
		while(top)putchar(st[top--]);
		putchar(c);
	}
}using namespace IO;
const int N=1e5+10,MN=0,MX=2e8;
int a[N],b[N],suma[N],sumb[N],n,m,val,l,r,B;
struct Q{int l,r,id,ans;}q[N];
pii operator +(pii x,pii y){
	return {x.fi+y.fi,x.se+y.se};
}
bool cmp(Q x,Q y){
	if(x.l/B==y.l/B){
		if((x.l/B)&1)return x.r>y.r;
		else return x.r<y.r;
	}
	return x.l<y.l;
}
struct HJT_SGT{
	struct Tree{int ls,rs,val,siz;}tr[N*32];
	int cnt=0,root[N],ql,qr,pos;//pos是在值域上的位置，其实就是值  
	#define mid ((l+r)>>1) 
	#define ls(u) tr[u].ls 
	#define rs(u) tr[u].rs 
	#define siz(u) tr[u].siz 
	#define val(u) tr[u].val
	void update(int &u,int v,int l,int r){
		tr[u=++cnt]=tr[v];tr[u].val+=pos;++siz(u);
		if(l==r)return ;
		if(pos<=mid)update(ls(u),ls(v),l,mid);
		else update(rs(u),rs(v),mid+1,r);
	}
	void upd(int id,int v){
		pos=v;update(root[id],root[id-1],MN,MX);
	}
	pii query(int u,int l,int r){
		if(!u)return {0,0};
		pii res={0,0};
		if(ql<=l&&r<=qr)return {siz(u),val(u)};
		if(ql<=mid)res=res+query(ls(u),l,mid);
		if(mid<qr)res=res+query(rs(u),mid+1,r);
		return res;
	}
	pii qry(int id,int kl,int kr){
		ql=kl,qr=kr;
		return query(root[id],MN,MX);
	}
}SGT[2];
//这里主席树为了卡常把每次操作的ql,qr,pos都提前改好，不用每次update,query都把其传进去 
//实在卡不过可以考虑离散化，把单次操作的复杂度从(log值域)降为(logn) 
void add_l(int pos){pii res=SGT[1].qry(r,0,a[pos]);val+=(a[pos]*res.fi-res.se)+(sumb[r]-res.se-a[pos]*(r-res.fi));}
void del_l(int pos){pii res=SGT[1].qry(r,0,a[pos]);val-=(a[pos]*res.fi-res.se)+(sumb[r]-res.se-a[pos]*(r-res.fi));}
void add_r(int pos){pii res=SGT[0].qry(l,0,b[pos]);val+=(b[pos]*res.fi-res.se)+(suma[l]-res.se-b[pos]*(l-res.fi));}
void del_r(int pos){pii res=SGT[0].qry(l,0,b[pos]);val-=(b[pos]*res.fi-res.se)+(suma[l]-res.se-b[pos]*(l-res.fi));}
signed main(){  
	n=read();
	for(int i=1;i<=n;++i)SGT[0].upd(i,a[i]=read());
	for(int i=1;i<=n;++i)SGT[1].upd(i,b[i]=read());
	for(int i=1;i<=n;++i)suma[i]=suma[i-1]+a[i];
	for(int i=1;i<=n;++i)sumb[i]=sumb[i-1]+b[i];	
	m=read();B=ceil(1.0*n/sqrt(m));
	for(int i=1;i<=m;++i) q[i]={read(),read(),i};
	sort(q+1,q+1+m,cmp);
	for(int i=1;i<=m;++i){
		int pl=q[i].l,pr=q[i].r;
		//这里的l,r表示当前坐标为(l,r) 实际上并不是区间[l,r]
		//(pl,pr)表示目标位置  
		while(l<pl)add_l(++l);
		while(r<pr)add_r(++r);
		while(l>pl)del_l(l--);
		while(r>pr)del_r(r--);		
		q[i].ans=val;
	}
	sort(q+1,q+1+m,[&](Q x,Q y){
		return x.id<y.id;	
	});
	for(int i=1;i<=m;++i)write(q[i].ans,'\n');
	return 0;
}
```

---

### 题解 7：弱智小题目

- 作者：Lightwhite（UID 355510）
- 发布时间：2025-05-12 18:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j50gaa28

考虑一次询问类似一个矩形，分别将 $a,b$ 分块后可以将其分割为整块散块四个部分。对于带有整块的部分，可以预处理一下每个整块对另一个序列每个前缀的答案。

具体来说，对于一个整块，可以对于值域上所有预处理出比 $x$ 更小的数个数及其总和。然后直接枚举另一个序列计算贡献。当然，值域很大，要离散化。复杂度 $O(\frac{n^2}{B})$。

于是询问只剩下了散块和散块。如果直接拿下来树状数组或者排序或者二分又是带 $\log$ 的，这很不好。发现可以提前对于每个块进行排序，记一下排序前的位置。枚举散块所在整块，把在散块里的拿下来就好了。两个排序后的数组求答案可以直接双指针。复杂度 $O(mB)$。

平衡一下复杂度，取 $B=\frac{n}{\sqrt q}$，可以做到 $O(n\sqrt q)$ 的时间复杂度。

跑的比我写的莫队树状数组只快了三分之一，可见莫队树状数组常数之优秀。

代码很丑。

[Submission.](https://atcoder.jp/contests/abc384/submissions/65737010)

---

### 题解 8：题解：AT_abc384_g [ABC384G] Abs Sum

- 作者：Conan15（UID 565040）
- 发布时间：2024-12-15 12:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/q57e91zt

2024.12.15：修改对于 $x,y$ 指针的歧义表述。

感觉在线不太好写，所以往离线方面想了。\
离线的话需要维护双指针（当前的 $x$ 和 $y$，表示现在的答案是 $\sum\limits_{i=1}^{x} \sum\limits_{j=1}^{y} \left| A_i - B_j \right|$）并支持移动这两个指针，所以容易想到**莫队**。\
之后需要支持统计答案，显然需要数据结构维护拆掉绝对值之后的东西，赛时有想过树状数组但是没写出来，还是我太菜了。

首先将 $a,b$ 离散化，然后以 $a$ 为例进行统计。\
即分别计算 $b_j \gt a_i$ 和 $b_j \lt a_i$ 的数字总和、数量，就可以直接计算出绝对值。\
$b$ 同理，于是套个莫队就做完了。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 15, Q = 1e4 + 15;
int n, q, B;
int m, a[N], b[N], c[N];

struct Queries {
    int x, y, id;
} qry[Q];
inline bool cmp(Queries a, Queries b) {
    if (a.x / B  != b.x / B) return a.x < b.x;
    return a.y < b.y;
}

struct BIT {
    long long tr[N];
    inline void add(int x, int d) { for ( ; x <= m; x += x & -x) tr[x] += d; }
    inline long long query(int x) {
        long long res = 0;
        for ( ; x ; x -= x & -x) res += tr[x];
        return res;
    }
} sum[2], cnt[2];
//0 x - 1 y

long long ans[Q], Ans = 0;
inline void change(int val, bool xy, int opt) {
    long long res = 0;
    val = (xy == 0) ? a[val] : b[val];
    //right
    res += (sum[xy ^ 1].query(m) - sum[xy ^ 1].query(val)) - (cnt[xy ^ 1].query(m) - cnt[xy ^ 1].query(val)) * 1ll * c[val];
    //left
    res += (cnt[xy ^ 1].query(val) * 1ll * c[val]) - sum[xy ^ 1].query(val);
    Ans += res * opt;
    sum[xy].add(val, c[val] * opt), cnt[xy].add(val, opt);
}
inline void add(int x, bool opt) { change(x, opt, 1); }
inline void del(int x, bool opt) { change(x, opt, -1); }

int main() {
    scanf("%d", &n), B = sqrt(n);
    for (int i = 1; i <= n; i++) scanf("%d", &a[i]), c[++m] = a[i];
    for (int i = 1; i <= n; i++) scanf("%d", &b[i]), c[++m] = b[i];
    sort(c + 1, c + 1 + m);
    m = unique(c + 1, c + 1 + m) - c - 1;
    for (int i = 1; i <= n; i++) a[i] = lower_bound(c + 1, c + 1 + m, a[i]) - c;
    for (int i = 1; i <= n; i++) b[i] = lower_bound(c + 1, c + 1 + m, b[i]) - c;

    scanf("%d", &q);
    for (int i = 1; i <= q; i++) scanf("%d%d", &qry[i].x, &qry[i].y), qry[i].id = i;
    sort(qry + 1, qry + 1 + q, cmp);
    int x = 0, y = 0;
    for (int i = 1; i <= q; i++) {
        int xx = qry[i].x, yy = qry[i].y;
        while (x < xx) add(++x, 0);
        while (y < yy) add(++y, 1);
        while (x > xx) del(x--, 0);
        while (y > yy) del(y--, 1);
        ans[qry[i].id] = Ans;
    }
    for (int i = 1; i <= q; i++) printf("%lld\n", ans[i]);
    return 0;
}
```

---

### 题解 9：题解：AT_abc384_g [ABC384G] Abs Sum

- 作者：RiverBird208（UID 770891）
- 发布时间：2024-12-15 10:40
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vgfb7ol6

# AT_abc384_g [ABC384G] Abs Sum题解
~~题外话：论我考场上想到了莫队，却一直在想怎么插入，没有意识到可以预先确定每个元素插在哪里……~~

显然的莫队。考虑怎么快速转移。

我用 $l,r$ 表示现在求出了 $\sum\limits_{i=1}^{l}\sum\limits_{j=1}^{r}|A_i-B_j|$。

假设我们现在要求 $\sum\limits_{i=1}^{l+1}\sum\limits_{j=1}^{r}|A_i-B_j|$：

不难发现，此时的答案为 $\sum\limits_{i=1}^{l}\sum\limits_{j=1}^{r}|A_i-B_j|+\sum\limits_{j=1}^{r}|A_{l+1}-B_j|$。把后边那一堆东西去一下绝对值。假设有 $C$ 个 $B_j\le A_{l+1}(1\le j\le r)$，它们的和为 $S$，则 $\sum\limits_{j=1}^{r}|A_{l+1}-B_j|=C\cdot A_{l+1}-S-(r-C)\cdot A_{l+1}+(\sum\limits_{j=1}^{r}B_j-S)$。其中，$C,S$ 可以用树状数组或线段树维护。

求 $[l-1,r],[l,r+1],[l,r-1]$ 时的答案同理。

时间复杂度：$\Theta(K\cdot\sqrt N\cdot\log N)$。

代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+5;
int n,m,a[N],b[N],c[N],d[N],t,ans[N],cnt,g[N<<1],l;
struct ask{
	int l,r,id;
	bool operator<(const ask&_)const{return (l/t==_.l/t?r<_.r:l<_.l);}
}q[N];
struct binary_tree{
	int t[N<<1];
	binary_tree(){memset(t,0,sizeof t);}
	int low(int x){return (x&-x);}
	void up(int x,int v){while(x<=l)t[x]+=v,x+=low(x);}
	int qy(int x){int s=0;while(x)s+=t[x],x-=low(x);return s;}
}tac,tas,tbc,tbs;
void add_a(int x){
	cnt+=a[x]*tbc.qy(c[x])-tbs.qy(c[x])-a[x]*(tbc.qy(l)-tbc.qy(c[x]))+(tbs.qy(l)-tbs.qy(c[x]));
	tac.up(c[x],1);
	tas.up(c[x],a[x]);
}
void add_b(int x){
	cnt+=b[x]*tac.qy(d[x])-tas.qy(d[x])-b[x]*(tac.qy(l)-tac.qy(d[x]))+(tas.qy(l)-tas.qy(d[x]));
	tbc.up(d[x],1);
	tbs.up(d[x],b[x]);
}
void del_a(int x){
	cnt-=a[x]*tbc.qy(c[x])-tbs.qy(c[x])-a[x]*(tbc.qy(l)-tbc.qy(c[x]))+(tbs.qy(l)-tbs.qy(c[x]));
	tac.up(c[x],-1);
	tas.up(c[x],-a[x]);
}
void del_b(int x){
	cnt-=b[x]*tac.qy(d[x])-tas.qy(d[x])-b[x]*(tac.qy(l)-tac.qy(d[x]))+(tas.qy(l)-tas.qy(d[x]));
	tbc.up(d[x],-1);
	tbs.up(d[x],-b[x]);
}
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i],g[++l]=a[i];
	for(int i=1;i<=n;i++)cin>>b[i],g[++l]=b[i];
	sort(g+1,g+l+1);
	l=unique(g+1,g+l+1)-g-1;
	for(int i=1;i<=n;i++)c[i]=lower_bound(g+1,g+l+1,a[i])-g;
	for(int i=1;i<=n;i++)d[i]=lower_bound(g+1,g+l+1,b[i])-g;
	t=sqrt(n);
	cin>>m;
	for(int i=1;i<=m;i++)cin>>q[i].l>>q[i].r,q[i].id=i;
	sort(q+1,q+m+1);
	int l=0,r=0;
	for(int i=1;i<=m;i++){
		while(l<q[i].l)add_a(++l);
		while(r<q[i].r)add_b(++r);
		while(r>q[i].r)del_b(r--);
		while(l>q[i].l)del_a(l--);
		ans[q[i].id]=cnt; 
	}
	for(int i=1;i<=m;i++)cout<<ans[i]<<'\n';
	return 0;
}
```

---

### 题解 10：题解：AT_abc384_g [ABC384G] Abs Sum

- 作者：_determination_（UID 530468）
- 发布时间：2024-12-15 09:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kkkteti7

场了，感谢这题送了我人生中第一个 2400 并带我上蓝。

拆式子，绝对值题考虑分讨。

$$\sum_{i=1}^{n}\sum_{j=1}^{m}\left | a_i-b_j \right|$$

$$(\sum_{i=1}^{n}\sum_{j=1}^{m}a_i-b_j) - 2(\sum_{i=1}^{n}\sum_{j=1}^{m}(a_i-b_j)[a_i<b_j] )$$

左侧部分是唐，不管。考虑右侧。右侧显然也可以做到单组询问 $O(n\log n)$ 的速度做到，类似逆序对的拉个树状数组维护一下即可。

发现将 $n$ 与 $m$ 增加 $1$ 或减少 $1$ 并统计贡献是简单的，直接考虑莫队。复杂度 $O(n\sqrt{q}\log n)$。小小 $2\times 10^8$ 随便过。

[code](https://atcoder.jp/contests/abc384/submissions/60758203) 还是比较简单的，算上调试信息才写 3k，记得离散化。当时离散化害得我场上多调 20min。

---

### 题解 11：上杉绘梨衣

- 作者：IroP（UID 776873）
- 发布时间：2024-12-15 09:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/myx54ect

## 题意

给定长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$ 和 $B=(B_1,B_2,\ldots,B_N)$，以及长度为 $K$ 的整数序列 $X=(X_1,X_2,\ldots,X_K)$ 和 $Y=(Y_1,Y_2,\ldots,Y_K)$。

对于每个 $k= 1,2,\ldots,K $，求出 $\displaystyle \sum_{i=1}^{X_k} \sum_{j=1}^{Y_k}| A_i-B_j| $。

AI 翻译。

## 分析

发现知道 $(x,y)$ 求 $(x+1,y)$，$(x,y-1)$ 的答案是 ez 的，具体的讲是一次类似查比 $A_x$ 小的数的和或者数量。那么就可以得到一个 $O(n\sqrt n \log n)$ 的莫队加权值数据结构的做法，注意到询问很少，把块长从 $\sqrt n$ 改到 $\sqrt {n\log n}$ 就不会 TLE 了。最优块长我懒得算了，可以发在评论里。

## 代码

我用的的 BIT。


```cpp
#include <bits/stdc++.h>
#define lc(x) (x<<1)
#define rc(x) (x<<1|1)
#define lb(x) (x&-x)
using namespace std;
using ll=long long;
using pii=pair<ll,int>;
const int N=1e5+5;
int n,m,a[N],b[N],cnt,h[N<<1],len,bl[N],l,r; ll sa[N],sb[N],ans[N],sum;
struct BIT{
	int n,c[N<<1]; ll t[N<<1];
	void init(int n){ this->n=n; for(int i=0;i<=n;i++) t[i]=c[i]=0; }
	void upd(int x,int k,int p){ k*=p; for(;x<=n;x+=lb(x)) t[x]+=k,c[x]+=p; }
	int askc(int x){ int s=0; for(;x;x-=lb(x)) s+=c[x]; return s; }
	ll asks(int x){ ll s=0; for(;x;x-=lb(x)) s+=t[x]; return s; }
}t0,t1;
struct node{
	int l,r,id;
	bool operator<(const node &o)const{
		return bl[l]==bl[o.l]?bl[l]&1?r<o.r:r>o.r:l<o.l;
	}
}t[N]; unordered_map<int,int>mp;
inline void addA(int x){ sum+=1ll*x*(2*t1.askc(mp[x])-r)+(sb[r]-2*t1.asks(mp[x])),t0.upd(mp[x],x,1); }
inline void delA(int x){ sum-=1ll*x*(2*t1.askc(mp[x])-r)+(sb[r]-2*t1.asks(mp[x])),t0.upd(mp[x],x,-1); }
inline void addB(int x){ sum+=1ll*x*(2*t0.askc(mp[x])-l)+(sa[l]-2*t0.asks(mp[x])),t1.upd(mp[x],x,1); }
inline void delB(int x){ sum-=1ll*x*(2*t0.askc(mp[x])-l)+(sa[l]-2*t0.asks(mp[x])),t1.upd(mp[x],x,-1); }
int main(){
	scanf("%d",&n),len=sqrt(n*log2(n))+1;
	for(int i=1;i<=n;i++)
		scanf("%d",a+i),h[i]=a[i],sa[i]=sa[i-1]+a[i];
	for(int i=1;i<=n;i++)
		scanf("%d",b+i),h[i+n]=b[i],sb[i]=sb[i-1]+b[i];
	for(int i=1;i<=n;i++) bl[i]=(i-1)/len+1;
	sort(h+1,h+1+2*n),cnt=unique(h+1,h+1+2*n)-h-1;
	for(int i=1;i<=cnt;i++) mp[h[i]]=i; t0.init(cnt),t1.init(cnt);
	scanf("%d",&m);
	for(int i=1;i<=m;i++)
		scanf("%d%d",&t[i].l,&t[i].r),t[i].id=i;
	sort(t+1,t+1+m);
	for(int i=1;i<=m;i++){
		int u=t[i].l,v=t[i].r;
		while(l<u) addA(a[++l]);
		while(r<v) addB(b[++r]);
		while(l>u) delA(a[l--]);
		while(r>v) delB(b[r--]);
		ans[t[i].id]=sum;
	}
	for(int i=1;i<=m;i++)
		printf("%lld\n",ans[i]);
	return 0;
}
```

---

### 题解 12：题解：AT_abc384_g [ABC384G] Abs Sum

- 作者：_Acheron_（UID 984018）
- 发布时间：2024-12-15 08:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ummvbxyc

## 前言

你怎么知道我赛时贺平衡树板子来代替树状数组结果发现平衡树有空间问题错失 AK。

大失败啊。

## 题意

给定 $N,K$，长度为 $N$ 的数组 $A,B$，长度为 $K$ 的数组 $X,Y$，对于每个 $k\in[1,K]$，求解 $\sum\limits_{i=1}^{X_k}\sum\limits_{j=1}^{Y_k}|A_i-B_j|$。

## 思路

这里我们引入[莫队](https://oi-wiki.org/misc/mo-algo-intro/)算法，来求解这个问题。

那么如何判定一个莫队问题呢？？

1. 奇怪的区间询问。

2. 单次添加/删除一个元素的复杂度不高。

3. 可以离线。

这样你就可以考虑使用莫队来做了。

或许有人会问，这也不是区间询问啊？

诶，在这道题中，我们可以拓宽一下这条限制，改为：与左右端点有关并且相对独立的询问。

诶，这句话是什么意思呢？？

这我们就要讲到莫队的原理了！

### 普通莫队算法

假设我们在探讨一个区间询问的问题。现在我们有如下的一些询问：

![](https://cdn.luogu.com.cn/upload/image_hosting/s41vlwrz.png)

询问按照紫、红、蓝的顺序。

我们考虑暴力一点的做法。

我们钦定两个指针 $l$ 和 $r$，一开始，$l=1,r=0$。

我们统一维护区间 $[l,r]$ 的答案。对于一个询问区间 $[ql,qr]$，如果指针 $l>ql$，就加上第 $l-1$ 个数的贡献，并令 $l\gets l-1$；如果指针 $l<ql$，就减去第 $l$ 个数的贡献，并令 $l\gets l+1$。右端点亦然。

就像这样：

![](https://cdn.luogu.com.cn/upload/image_hosting/0tqj9tv8.png)

很显然这样的复杂度是错的。假设加入和删除的复杂度是 $O(1)$，这样的做法非常容易会被卡到 $O(nm)$。于是普通莫队算法应运而生。

莫队算法的核心就是把询问离线下来，排序，然后跑暴力算法。其中最重要的就是排序这部分了，这是保证复杂度的关键。

我们考虑将原序列分块，块长为 $B$，**按照左端点所在块为第一关键字，右端点为第二关键字**排序，跑暴力算法，总体复杂度则为 $O(\frac{n^2}{B}+mB)$。

我知道你很急，但你先别急，我们来分析一下复杂度。

我们分别考虑两个端点的移动数量。

先考虑左端点。

假设现在有两个询问 $[ql_i,qr_i]$ 和 $[ql_{i+1},qr_{i+1}]$，令 $bel_x$ 表示 $x$ 所在的块。这两个询问之间有两种可能：

1. $bel_{ql_i}=bel_{ql_{i+1}}$，这种情况下，左端点最多移动 $B$ 步，总共最多移 $mB$ 步。

2. $bel_{ql_i}\ne bel_{ql_{i+1}}$，因为最多只有 $\frac{n}{B}$ 个块，所以最多只有 $\frac{n}{B}$ 个这种情况，总共最多移 $\frac{n^2}{B}$ 步。

再考虑右端点。

1. $bel_{ql_i}=bel_{ql_{i+1}}$，这种情况下，右端点只会往右移，所以对于每个块，右端点最多移 $n$ 步，总共最多移 $\frac{n^2}{B}$ 步。

2. $bel_{ql_i}\ne bel_{ql_{i+1}}$，因为最多只有 $\frac{n}{B}$ 个块，所以最多只有 $\frac{n}{B}$ 个这种情况，总共最多移 $\frac{n^2}{B}$ 步。

因为加入和删除的复杂度是 $O(1)$，所以总复杂度就是 $O(\frac{n^2}{B}+mB)$。取块长为 $\frac{n}{\sqrt m}$ 可以得到较优复杂度 $O(n\sqrt m)$。

### 回归原题

学习了普通莫队算法的你，可以聪明的发现，普通莫队算法其实不一定要求询问的是一个“区间”，只要其有两个端点（其实多个也可以，只不过复杂度会更劣一点），拓展端点时能够加入删除，并且两端点之间相对独立，也就是说可以单独更改一个端点而不会影响另一个端点，就能够使用莫队。

对于这道题目，我们把 $X_k,Y_k$ 看做 $ql$ 和 $qr$，就能够实施莫队算法了！

现在唯一的问题是如何高效地加入和删除一个数。

考虑拆掉绝对值。

具体的，我们可以离散化后维护 $4$ 个权值树状数组，分别维护：当前加入的 $A$ 数组中小于等于 $x$ 的数的个数、当前加入 $A$ 数组中小于等于 $x$ 的数的和、当前加入的 $B$ 数组中小于等于 $x$ 的数的个数、当前加入 $B$ 数组中小于等于 $x$ 的数的和。

以在 $A$ 中加入一个数 $v$ 为例，令当前加入的 $B$ 数组中小于等于 $x$ 的数的个数为 $query1(x)$、当前加入 $B$ 数组中小于等于 $x$ 的数的和为 $query2(x)$，则 $v$ 的贡献为 $query1(v)\times v-query2(v)+query2(\infty)-query2(v)-(query1(\infty)-query1(v))\times v$。

取块长为 $\frac{n\sqrt{m\log n}}{m}$，总复杂度做到 $O(n\sqrt{m\log n})$。

然后这道题就做完了。

加上奇偶排序等优化，加上 AT 神机，成功拯救了这道题的高复杂度，每个点都在一秒以内跑完。

[code](https://atcoder.jp/contests/abc384/submissions/60791230)

AT 上有 $O(n\sqrt m)$ 的做法，有点强，各位感兴趣的可以[去学](https://atcoder.jp/contests/abc384/editorial/11618)。

---

### 题解 13：Abs Sum

- 作者：pystraf11（UID 1068414）
- 发布时间：2026-03-02 21:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gkcywq6e

# Description
给定 $a_{1\sim n},b_{1\sim n}$，$q$ 次查询 $(x,y)$ 求 $\sum_{i=1}^x\sum_{j=1}^y |a_i-b_j|$。

# Limitations
$1\le n\le 10^5$

$1\le q\le 10^4$

$0\le a_i,b_i\le 2\times 10^8$

$1\le x,y\le n$

$5\text{s},1024\text{MB}$

# Solution
把 $a,b$ 都分块，先预处理 $f_{i,j}$ 表示 $a$ 的前 $i$ 块对 $b$ 的前 $j$ 块的答案。枚举 $i,j$，把 $a$ 的前 $i$ 块都加入，然后对每个 $j$，遍历这个块，然后累加之前加入的数对当前 $b_k$ 的贡献即可。

然后考虑询问 $(x,y)$，此时只剩下散块 $[l,r]$ 对前缀 $[1,i]$ 的贡献，把询问挂在 $i$ 上扫描线。先加入一边的 $[1,i]$，然后直接枚举另一边的 $j\in [l,r]$ 累加贡献即可。

现在需要一个能加入 $y$，查询 $\sum |x-y|$ 的东西。拆掉绝对值分成 $y\le x$ 和 $y>x$ 两部分，容易在值域上维护。由于上面总共有 $O(n)$ 次修改，$O((n+q)\sqrt n)$ 次查询，写个 $O(\sqrt n)-O(1)$ 值域分块平衡即可，要先离散化。

复杂度 $O((n+q)\sqrt n)$。

::::info[code]
```cpp
#include <bits/stdc++.h>
using namespace std;

using i64 = long long;
using ui64 = unsigned long long;
using i128 = __int128;
using ui128 = unsigned __int128;
using f4 = float;
using f8 = double;
using f16 = long double;

template<class T>
bool chmax(T &a, const T &b){
	if(a < b){ a = b; return true; }
	return false;
}

template<class T>
bool chmin(T &a, const T &b){
	if(a > b){ a = b; return true; }
	return false;
}

struct DS {
	int n, B, blocks;
	vector<i64> a, pre;
	
	inline DS() {}
	inline DS(int _n) : n(_n), B(sqrt(_n)), blocks((_n + B - 1) / B) { clear(); }
	
	inline void clear() {
		a.assign(n, 0);
		pre.assign(blocks, 0);
	}
	
	inline void add(int x, i64 v) {
		const int bl = x / B;
		for (int i = x; i < n && i / B == bl; i++) a[i] += v;
		for (int i = bl; i < blocks; i++) pre[i] += v;
	}
	
	inline i64 ask(int x) {
		if (x < 0) return 0;
		const int bl = x / B;
		if (bl == 0) return a[x];
		else return pre[bl - 1] + a[x];
	}
	
	inline i64 ask(int l, int r) {
		if (l > r) return 0;
		return ask(r) - ask(l - 1);
	}
};

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	
	int n; cin >> n;
	vector<int> a(n), b(n), ind;
	for (int i = 0; i < n; i++) {
		cin >> a[i], ind.push_back(a[i]);
	}
	for (int i = 0; i < n; i++) {
		cin >> b[i], ind.push_back(b[i]);
	}
	
	sort(ind.begin(), ind.end());
	ind.erase(unique(ind.begin(), ind.end()), ind.end());
	for (int i = 0; i < n; i++) {
		a[i] = lower_bound(ind.begin(), ind.end(), a[i]) - ind.begin();
		b[i] = lower_bound(ind.begin(), ind.end(), b[i]) - ind.begin();
	}
	
	int m = ind.size();
	DS ds1(m), ds2(m);
	auto U = [&](int x) {
		int y = ind[x];
		ds1.add(x, 1), ds2.add(x, y);
	};
	
	auto Q = [&](int x) {
		int y = ind[x];
		return (ds1.ask(0, x) - ds1.ask(x + 1, m - 1)) * y
			 - (ds2.ask(0, x) - ds2.ask(x + 1, m - 1));
	};
	
	const int B = sqrt(n), blocks = (n - 1) / B + 1;
	vector<int> L(blocks), R(blocks);
	for (int i = 0; i < blocks; i++) {
		L[i] = i * B;
		R[i] = min((i + 1) * B, n) - 1;
	}
	
	vector dp(blocks, vector<i64>(blocks));
	for (int i = 0; i < blocks; i++) {
		for (int j = L[i]; j <= R[i]; j++) U(a[j]);
		
		i64 sum = 0;
		for (int j = 0, k = 0; j < n; j++) {
			sum += Q(b[j]); if (j == R[k]) dp[i][k++] = sum;
		}
	}
	
	int q; cin >> q;
	vector<i64> ans(q);
	vector<vector<array<int, 3>>> g(n), h(n);
	for (int i = 0, x, y; i < q; i++) {
		cin >> x >> y, x--, y--;
		int bx = x / B, by = y / B;
		
		g[y].push_back({L[bx], x, i});
		if (bx > 0) h[R[bx - 1]].push_back({L[by], y, i});
		if (bx > 0 && by > 0) ans[i] += dp[bx - 1][by - 1];
	}
	
	ds1.clear(), ds2.clear();
	for (int i = 0; i < n; i++) {
		U(a[i]);
		for (auto [l, r, id] : h[i]) {
			for (int j = l; j <= r; j++) ans[id] += Q(b[j]);
		}
	}
	
	ds1.clear(), ds2.clear();
	for (int i = 0; i < n; i++) {
		U(b[i]);
		for (auto [l, r, id] : g[i]) {
			for (int j = l; j <= r; j++) ans[id] += Q(a[j]);
		}
	}
	
	for (int i = 0; i < q; i++) cout << ans[i] << '\n';
	return 0;
}
```
::::

---

### 题解 14：莫队？

- 作者：YU_QE（UID 1266309）
- 发布时间：2025-11-13 00:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6469ucdd

看到 $N \leq 10^5$ 的数据范围，已经被吓哭了。到底要怎么做？观察 $\sum_{i = 1}^{X_k} \sum_{j = 1}^{Y_k} |A_i-B_j|$，貌似可以理解一下这个式子。有绝对值，必然有两种情况：$A_i \ge B_j$ 与 $A_i < B_j$。

- 可以离散化，$A_i, B_j \le 2 \times 10^8$ 的范围太大了，为了方便处理，我们统统离散化。
  
- 考虑优化暴力。发现在一对 $X_i, Y_i$ 中，前面的询问也是可以贡献的。我们设定两个指针 $x, y$，$x$ 用来跳到 $X_i$，$y$ 跳到 $Y_i$，跳的过程统计答案。这样好像莫队，而莫队恰恰是优化这样的指针跳跃的。所以用莫队排序，我们将 $X_i$ 当作区间中的开头，$Y_i$ 当作区间的结尾，块长取 $\sqrt{N}$。

- 如果用莫队的话，增加一个元素和删去一个元素就要至少 $\mathcal{O}(\log n)$ 到 $\mathcal{O}(1)$ 的时间复杂度。暴力加入一个元素，统计答案是 $\mathcal{O}(n)$ 的（加入一个 $a_i$，要统计 $\sum_{j=1}^{Y_i} |a_i - b_j|$），如何优化？我们以添加 $A_i$ 元素考虑答案：需要知道在 $B_j$ 中有多少个 $< A_i$ 的元素以及元素和、$\ge A_i$ 的元素以及元素和。这样的统计就是一个区间问题，可以通过树状数组存储，因为我们离散化了，每个元素离散化的下标都是按照大小关系排列的，可以在树状数组中通过离散化求出数值。

  - 用 $k$ 代表删除还是添加，$k = -1$ 代表要删除，$k = 1$ 代表要添加。
  - 当 $B_j$ 中有 $R_i$ 个元素 $B_j \le A_i$，这 $R_i$ 个元素和为 $U_i$。有 $P_i$ 个元素 $B_j > A_i$，这 $P_i$ 个元素和为 $V_i$。所以，总答案为 $k \times \big[(A_i \times R_i - U_i) + (V_i - A_i \times P_i) \big]$。然后，把 $A_i$ 加入进树状数组中。

- 注意莫队的顺序，$x, y$ 指针要统一缩小范围，统一增大范围。顺序乱了，会少统计一些答案。 

```cpp
#include <bits/stdc++.h>

typedef long long ll;
constexpr int N = 4e5 + 10;

using namespace std;

int n, k;

// 块的大小，这里为 sqrt(n)
int len;

struct node {
	int l, r;
	int i;
}Q[N];
bool cmp(node a, node b) {
	if (a.l / len != b.l / len) return a.l < b.l;
	return (a.l / len) & 1 ? a.r < b.r : a.r > b.r;
}

struct BIT {
	// 这里注意开 long long，我写树状数组习惯压行，不压行太丑了。
	ll t[N];
	int lowbit(int x) {return x & -x;}
	void add(ll x, int p) {
		while (p <= n * 2) t[p] += x, p += lowbit(p);
	}
	ll work(int p) {
		ll res = 0;
		while (p > 0) res += t[p], p -= lowbit(p);
		return res;
	}
	ll ask(int l, int r) {return work(r) - work(l - 1);}
}A,B,AP,BP;

// 2e8 -> int 够用。注意：树状数组要开 long long。
int a[N], b[N];
int pos[N], cnt;
ll ans, f[N];

// k 代表要不要删除，要注意这点
void addA(int x, int k) {
	int p = a[x];
	ans += k * (BP.ask(1, p) * pos[p] - B.ask(1, p));
	ans += k * (B.ask(p + 1, cnt) - BP.ask(p + 1, cnt) * pos[p]);
	AP.add(k, p);
	A.add(k * pos[p], p);
}
void addB(int x, int k) {
	int p = b[x];
	ans += k * (AP.ask(1, p) * pos[p] - A.ask(1, p));
	ans += k * (A.ask(p + 1, cnt) - AP.ask(p + 1, cnt) * pos[p]);
	BP.add(k, p);
	B.add(k * pos[p], p);
}

int main() {
	cin >> n;
	len = sqrt(n); // 获取块的大小
	for (int i = 1; i <= n; ++i) cin >> a[i];
	for (int i = 1; i <= n; ++i) cin >> b[i];
	for (int i = 1; i <= n; ++i) {
		pos[++cnt] = a[i];
		pos[++cnt] = b[i];
	}
	// 离散化，单个元素的值域太大了。
	sort(pos + 1, pos + 1 + cnt);
	for (int i = 1; i <= n; ++i) a[i] = lower_bound(pos + 1, pos + 1 + cnt, a[i]) - pos;
	for (int i = 1; i <= n; ++i) b[i] = lower_bound(pos + 1, pos + 1 + cnt, b[i]) - pos;

	cin >> k;
	for (int i = 1; i <= k; ++i) {
		cin >> Q[i].l >> Q[i].r;
		Q[i].i = i;
	}
	sort(Q + 1, Q + 1 + k, cmp);

	int l = 0, r = 0;
	for (int i = 1; i <= k; ++i) {
		int ql = Q[i].l, qr = Q[i].r;
		while (l > ql) addA(l--, -1);
		while (r > qr) addB(r--, -1);
		while (l < ql) addA(++l, 1);
		while (r < qr) addB(++r, 1);
		f[Q[i].i] = ans;
	}
	for (int i = 1; i <= k; ++i) cout << f[i] << '\n';
	return 0;
}
```
> [Link](https://atcoder.jp/contests/abc384/submissions/70891947)

感谢你用心看完。

---

