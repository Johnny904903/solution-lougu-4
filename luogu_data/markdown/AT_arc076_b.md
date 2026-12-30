# AT_arc076_b [ABC065D] Built?

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 生成树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc076_b

## 题目描述

在平面上有 $N$ 个城市。第 $i$ 个城市位于坐标 $(x_i, y_i)$。可能有多个城市位于同一个坐标。

在坐标 $(a, b)$ 的城市和坐标 $(c, d)$ 的城市之间修建一条道路需要花费 $\min(|a-c|, |b-d|)$ 元。只能在城市与城市之间修建道路。

为了使任意两个城市之间都能够通过若干条道路互相到达，至少需要多少元？

## 输入格式

输入按以下格式从标准输入给出。

> $N$  
> $x_1$ $y_1$  
> $x_2$ $y_2$  
> $\cdots$  
> $x_N$ $y_N$

## 输出格式

输出为了使任意两个城市之间都能互相到达至少需要花费的最小金额。

## 样例

### 样例输入 #1

```text
3
1 5
3 9
7 8
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
6
8 3
4 9
12 19
18 1
13 5
7 6
```

### 样例输出 #2

```text
8
```

## 提示

### 限制条件

- $2 \leq N \leq 10^5$。
- $0 \leq x_i, y_i \leq 10^9$。
- 输入均为整数。

### 样例解释 1

在城市 $1$ 和城市 $2$ 之间、城市 $2$ 和城市 $3$ 之间修建道路，则所需金额为 $2 + 1 = 3$ 元。

由 ChatGPT 5 翻译。

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：AT2643 [ARC076B] Built? 题解

- 作者：让风忽悠你（UID 224926）
- 发布时间：2022-03-12 10:29
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/k6mp2hcq

植树节写最小生成树（

最直接想到的就是 $O(n^2)$ 存图然后跑最小生成树。

但是数据范围显然会爆炸。

考虑优化，对于 $i,j,k$ 满足 $y_i=y_j=y_k$ 且 $x_i>x_j>x_k$，因为 $x_i-x_k=(x_i-x_j)+(x_j-x_k)$，所以并不需要加入 $x_i-x_k$。

有了上面结论，建图时只需要对横纵坐标分别排序，然后在 $i$ 和 $i+1$ 之间建边即可。

```cpp
#include<cstdio>
#include<algorithm>
#define N 200005

using namespace std;

int n,tot,ans,cnt;
int f[N];

struct node{
	int u,v,w;
}e[N];

struct node1{
	int x,y;
	int id;
}a[N];

int find(int x){
	if(f[x]==x) return f[x];
	return f[x]=find(f[x]);
}

bool cmp(const node &x,const node &y){
	return x.w<y.w;
}

bool cmp1(const node1 &a,const node1 &b){
	return a.x<b.x;
}

bool cmp2(const node1 &a,const node1 &b){
	return a.y<b.y;
}

void add(int u,int v,int w){
	e[++tot]=(node){u,v,w};
}

void kru(){
	for(int i=1;i<=n;i++)
		f[i]=i;
	sort(e+1,e+tot+1,cmp);
	int fx,fy;
	for(int i=1;i<=tot;i++){
		fx=find(e[i].u); fy=find(e[i].v);
		if(fx==fy) continue;
		f[fy]=fx;
		ans+=e[i].w;
		cnt++;
		if(cnt==n-1) break;
	}
	printf("%d",ans);
}
// 最小生成树板子 

int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++)
		scanf("%d%d",&a[i].x,&a[i].y),a[i].id=i;
	sort(a+1,a+1+n,cmp1);
	for(int i=1;i<n;i++)
		add(a[i].id,a[i+1].id,a[i+1].x-a[i].x);
	// 根据横坐标建边 
	sort(a+1,a+1+n,cmp2);
	for(int i=1;i<n;i++)
		add(a[i].id,a[i+1].id,a[i+1].y-a[i].y);
	// 根据纵坐标建边 
	kru();
	return 0;
} 
```

---

### 题解 2：[ABC065D] Built?题解

- 作者：ccrui（UID 664158）
- 发布时间：2023-08-17 10:58
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/j4w79p5n

看到只要联通就行了，一下就想到了 MST。

首先想到的是暴力的思路，但要建 $\frac{n(n+1)}{2}$ 条边，在 $n\le 10^{5}$ 的数据范围下就会喜提 MLE。

这时我们想到了一个贪心的思路，可以先把原数组按 $x$ 排序，很容易发现相邻两个的差是最小的，所以我们只要建 $n-1$ 条边，每条边的边权都为 $x_{i}-x_{i-1}$。

但因为花费还与 $y$ 有关，所以同理我们把原数组按 $y$ 排序，再建 $n-1$ 条边即可，每条边的边权都为 $y_{i}-y_{i-1}$。

AC 代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int fa[100001],n,k,m,cnt;
double ans;
struct nnn{
	int x,y,nn;
}xx[3010000];
struct edge{
	int u,v;
	int w;
}v[3010000];
bool cmp1(nnn x,nnn y){//按x排序的cmp
	return x.x<y.x;
}
bool cmp2(nnn x,nnn y){//按y排序的cmp
	return x.y<y.y;
}
bool cmp(edge x,edge y){
	return x.w<y.w;
}
int find(int x){
    while(x!=fa[x])x=fa[x]=fa[fa[x]];
    return x;
}
int kruskal(){
    sort(v,v+m,cmp);
    for(int i=0;i<m;i++){
        int fu=find(v[i].u),fv=find(v[i].v);
        if(fu==fv)continue;
        ans+=v[i].w;
        fa[fv]=fu;
		cnt++;
		//cout<<cnt<<endl;
        if(cnt==n-1)return ans;
    }
    return -1;
}
int x[2100001],y[100001],z[100001];
signed main(){
	cin>>n;
	for(int i=0;i<=n;i++)fa[i]=i;
	for(int i=1;i<=n;i++){
		cin>>xx[i].x>>xx[i].y;
		xx[i].nn=i;
	}
	sort(xx+1,xx+n+1,cmp1);//按x排序
   for(int i=1;i<n;i++){//相邻两个建边
    	int j=i+1;
        double s=abs(xx[i].x-xx[j].x);
        v[m]=edge{xx[i].nn,xx[j].nn,s};
        m++;
	}
	sort(xx+1,xx+n+1,cmp2);//按y排序
   for(int i=1;i<n;i++){//相邻两个建边
    	int j=i+1;
        double s=abs(xx[i].y-xx[j].y);
        v[m]=edge{xx[i].nn,xx[j].nn,s};
        m++;
	}
	//cout<<m<<endl;
	int aa=kruskal();//最小生成树kruskal
	printf("%d",aa);
	return 0;
}
```


[AC记录](https://atcoder.jp/contests/abc065/submissions/44653439)

---

### 题解 3：AT_arc076_b [ABC065D] Built? 题解

- 作者：watcher_YBH（UID 754504）
- 发布时间：2023-05-13 15:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xgl21glw

# 思路：
这道题首先考虑两种线路：

1. 按 $x$ 排序求出相邻两个点链接后的边的权值
2. 按 $y$ 排序求出相邻两个点链接后的边的权值

然后再按权值排一遍序，跑一遍 Kruskal 就可以了。
# 代码：
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int MAX = 1e5+5;
int n,ans,f[MAX];
struct node1{int x,y,id;}a[MAX];
struct node2{int u,v,w;}b[MAX];
int cmp(node1 x,node1 y){return x.x < y.x;}
int cmp1(node1 x,node1 y){return x.y < y.y;}
int cmp2(node2 x,node2 y){return x.w < y.w;}
int find(int x){return (f[x]==x)? x:f[x]=find(f[x]);}
//int mhd(int a,int b,int c,int d){return min(abs(a-c),abs(b-d));}
int main(){
	cin>>n;
	for(int i = 1; i<=n; i++) f[i] = i;
	for(int i = 1; i<=n; i++) cin>>a[i].x>>a[i].y,a[i].id = i;
   int cnt = 0;
	sort(a+1,a+n+1,cmp);//按x排序
	for(int i = 2; i<=n; i++){
		b[++cnt].u = a[i-1].id;//链接前后两个点
		b[cnt].v = a[i].id;
		b[cnt].w = a[i].x - a[i-1].x;//求出权值
	}
	sort(a+1,a+n+1,cmp1);//按y排序
	for(int i = 2; i<=n; i++){
		b[++cnt].u = a[i-1].id;//链接前后两个点
		b[cnt].v = a[i].id;
		b[cnt].w = a[i].y - a[i-1].y;//求出权值
	}
	sort(b+1,b+cnt+1,cmp2);//按权值排序
	for(int i = 1; i<=cnt; i++){//Kruskal算法
		int k = find(b[i].u);
		int k2 = find(b[i].v);
		if(k == k2) continue;
		f[k] = k2;
		ans+=b[i].w;
	}
	cout<<ans;//输出
	return 0;
}


```

---

### 题解 4：ABC065D Built?

- 作者：xiezheyuan（UID 413065）
- 发布时间：2023-01-13 16:05
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1qwhybfp

[也许有更好的阅读体验](https://www.cnblogs.com/zheyuanxie/p/abc065d.html)

## 简要题意

有 $n$ 个点，每个点有两个属性 $(x,y)$。连无向边 $(A,B)$ 的代价是 $\min(|A_x-B_x|,|A_y-B_y|)$。

你需要连接这 $n$ 个点，使得它们任意两点之间连通，求最小代价。

$2 \leq n \leq 10^5$

## 思路

代价带 $\min$ 不好处理，我们考虑将代价的 $\min$ 拆开，改成连两条边，一条边代价是 $|A_x-B_x|$，一条边代价是 $|A_y-B_y|$。然后答案是两个方案的并的最小生成树。

然后我们就可以考虑如何求出只连 $|A_x-B_x|$ 的方案？我们可以按 $x$ 排序，然后依次连出一条链。这样最忧。

对于 $y$，我们也可以按 $y$ 排序，然后依次连出一条链。

最后把这两条连组合起来，形成一个无向图，求出最小边权和即可。

时间复杂度 $O(n\log n)$。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

struct edge{
    int u,v,w,id;
} g[1000005],a[1000005];
int n,tot;

int fa[1000005];
int find(int x){
    return x==fa[x]?x:fa[x]=find(fa[x]);
}

signed main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i].u>>a[i].v;
        a[i].id=i;
    }
    sort(a+1,a+n+1,[](edge x,edge y){
        return x.u<y.u;
    });
    for(int i=1;i<n;i++){
        g[++tot]={a[i].id,a[i+1].id,(a[i+1].u-a[i].u)};
    }
    sort(a+1,a+n+1,[](edge x,edge y){
        return x.v<y.v;
    });
    for(int i=1;i<n;i++){
        g[++tot]={a[i].id,a[i+1].id,(a[i+1].v-a[i].v)};
    }
    sort(g+1,g+tot+1,[](edge x,edge y){
        return x.w<y.w;
    });
    int ans=0,cnt=0;
    for(int i=1;i<=n;i++) fa[i]=i;
    for(int i=1;i<=tot;i++){
        int u=g[i].u,v=g[i].v,w=g[i].w;
        assert(g[i].id==0);
        if(find(u)==find(v)){
            continue;
        }
        ans+=w;
        fa[find(u)]=find(v);
        cnt++;
        if(cnt>=(n-1)) break;
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 5：AT2643 [ARC076B] Built?

- 作者：Hooch（UID 377787）
- 发布时间：2021-07-25 18:32
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/imypd4n5

# AT2643 [ARC076B] Built?

[传送门](https://www.luogu.com.cn/problem/AT2643)

***

这道题暴力 $O(N^2)$ ​​​枚举显然不行。

我们可以发现，**在两个 $x$ ​或 $y$ ​最接近的城市修路显然最优**。

所以我们分别给 $x$​ ​和 $y$​ ​排序，再给每个 $x$ ​​或 $y$ ​​​相近的城市建边，最后跑一边最小生成树。

时间复杂度 $O(N \log N)$​​​​，可以承受。

***

代码：

```cpp
#include <bits/stdc++.h>
#define rep1(i, j, n) for (register int i = j; i <= n; ++i)
#define rep2(i, j, n) for (register int i = j; i >= n; --i)
#define il inline
#define reg register int
#define ld long double
#define mp make_pair
#define ll long long
#define LL __int128
#define ull unsigned long long
#define PII pair <int, int>
using namespace std;
template <typename T>
il void read(T &x) {
	x = 0; int f = 1; char ch = getchar();
	while (!isdigit(ch)) {if (ch == '-') f = -1; ch = getchar();}
	while (isdigit(ch)) {x = x * 10 + ch - '0'; ch = getchar();} x *= f;
}
const int MAXN = 1e5 + 5, inf = 0x3f3f3f3f;
int n, m, fa[MAXN];
struct node {int x, y, i;}b[MAXN]; struct node1 {int u, v, w;}a[MAXN * 2];
il bool cmpb1(const node &x, const node &y) {return x.x < y.x;}
il bool cmpb2(const node &x, const node &y) {return x.y < y.y;}
il bool cmp(const node1 &x, const node1 &y) {return x.w < y.w;}
il int find(int x) {return x == fa[x] ? x : fa[x] = find(fa[x]);}
il void merge(int x, int y) {fa[find(x)] = find(y);}
il void add(int l, int r, int s) {a[++m].u = l; a[m].v = r; a[m].w = s;}
il void kruskal() {
	sort(a + 1, a + 1 + m, cmp);
	int num = 0, ans = 0;
	rep1(i, 1, n) fa[i] = i;
	rep1(i, 1, m) {
		if (find(a[i].u) != find(a[i].v)) {
			merge(a[i].u, a[i].v);
			++num; ans += a[i].w;
		}
		if (num == n) break;
	}
	printf("%d", ans);
}
signed main(void) {
	read(n);
	rep1(i, 1, n) read(b[i].x), read(b[i].y), b[i].i = i;
	sort(b + 1, b + 1 + n, cmpb1);
	rep1(i, 1, n - 1) add(b[i].i, b[i + 1].i, b[i + 1].x - b[i].x);
	sort(b + 1, b + 1 + n, cmpb2);
	rep1(i, 1, n - 1) add(b[i].i, b[i + 1].i, b[i + 1].y - b[i].y);
	kruskal();
}
```

***

~~这道题挺水，顶多绿~~

---

### 题解 6：题解【AT2643 [ARC076B] Built?】

- 作者：yszs（UID 363980）
- 发布时间：2022-04-20 09:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y1imknbx

[传送门](https://www.luogu.com.cn/problem/AT2643)

萌新第一篇题解，求赞/kel

## $\texttt{Description}$

有 $n$ 个城市，要求建造道路，使城市间互相连通。建造道路的费用为两个城市横坐标之间的距离与纵坐标之间的距离的最小值

## $\texttt{Solution}$

~~一眼最小生成树~~

考虑如何建边：贪心，因为两个城市费用只与横纵坐标距离大小有关。所以分别将横纵坐标排序，将相邻的坐标连边。跑 $\text{Kruskal}$，本题完。


## $\texttt{Code}$
```cpp
#include<iostream>
#include<algorithm>
#include<cstring>
#include<bits/stdc++.h>
using namespace std;
const long long  N=1e7; 
int f[N],n,m,cnt,cntt;
long long ans;
int x[N],y[N];
int find(int a)
{
	if(a==f[a]) return a;
	else return f[a]=find(f[a]);
}
struct edge{ 
	long long dis,u,v;
}e[N];

struct edge1{ 
	long long x,y,num;
}e1[N];
bool cmp1(edge1 a,edge1 b)
{
	return a.x<b.x;
}
bool cmp2(edge1 a,edge1 b)
{
	return a.y<b.y;
}
bool cmp(edge a,edge b)
{
	return a.dis<b.dis;
}
int main()
{
		memset(e,0,sizeof(e));
		cnt=0;ans=0,cntt=0;
		cin>>n;
		for(int i=1;i<=n;i++)
		{
			cin>>e1[i].x>>e1[i].y;
			e1[i].num=i;
		}
		sort(e1+1,e1+n+1,cmp1);
		for(int i=2;i<=n;i++)
		{
			cnt++;
			e[cnt].dis=e1[i].x-e1[i-1].x;
			e[cnt].u=e1[i-1].num,e[cnt].v=e1[i].num;
		}
		sort(e1+1,e1+n+1,cmp2);
		for(int i=2;i<=n;i++)
		{
			cnt++;
			e[cnt].dis=e1[i].y-e1[i-1].y;
			e[cnt].u=e1[i-1].num,e[cnt].v=e1[i].num;
		}
		sort(e+1,e+cnt+1,cmp);
		for(int i=1;i<=cnt;i++)
		{
			f[i]=i;
		}
		for(int i=1;i<=cnt;i++)
		{
			int f1=find(e[i].u);
			int f2=find(e[i].v);
			if(f1!=f2){
			f[f1]=f2;
			ans+=e[i].dis;
			cntt++;
			}
			if(cntt==n-1)
			{
				cout<<ans;
				break;
			}
		}
	return 0;
}
```
~~这题挺水的~~

---

### 题解 7：AT_arc076_b [ABC065D] Built? 题解

- 作者：InversionShadow（UID 672281）
- 发布时间：2023-05-18 19:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/syal8r9d

## AT_arc076_b [ABC065D] Built? 题解

双倍经验：[P8074 [COCI2009-2010#7] SVEMIR](https://www.luogu.com.cn/problem/P8074)

其实就是将 $|A_x-B_x|$ 和 $|A_y-B_y|$ 算出来最小边权和即可。

算 $|A_x-B_x|$ 时 按关键字 $x$ **从小到大**排序，此时最优，$y$ 同理，即按关键字 $y$ **从小到大**排序。最后求最小边权和的时候跑一遍最小生成树 Kruskal。

### Code:

```cpp
#include <bits/stdc++.h>
#define int long long

using namespace std;

const int MAXN = 2e6 + 300;

int n, m, a[MAXN], ans, sum, k, cnt;

struct Node{
  int x, y, z, a;
} aa[MAXN];

struct Egde{
  int u, v, w;
} bb[MAXN];

bool cmp(Node i, Node j) {
  return i.x < j.x;
}

bool cmp1(Node i, Node j) {
  return i.y < j.y;
}

bool cmp3(Egde i, Egde j) {
  return i.w < j.w; 
}

int find(int x) { // 路径压缩并查集
  if (a[x] == x) {
    return x;
  }
  return a[x] = find(a[x]);
}

signed main() {
	cin >> n;
	for (int i = 1; i <= n; i++) {
	  cin >> aa[i].x >> aa[i].y;
	  aa[i].a = i;
	  a[i] = i;
	}
	sort(aa + 1, aa + n + 1, cmp); // 按 x 从小到大排序
	for (int i = 1; i < n; i++) {
	  bb[++cnt].u = aa[i].a;
	  bb[cnt].v = aa[i + 1].a;
	  bb[cnt].w = aa[i + 1].x - aa[i].x;
	}
	sort(aa + 1, aa + n + 1, cmp1); // 按 y 从小到大排序
	for (int i = 1; i < n; i++) {
	  bb[++cnt].u = aa[i].a;
	  bb[cnt].v = aa[i + 1].a;
	  bb[cnt].w = aa[i + 1].y - aa[i].y;
	}
    /*
    以下是 Kruskal 模板
    */
  sort(bb + 1, bb + cnt + 1, cmp3);  
  for (int i = 1; i <= cnt; i++) {
	  int u = find(bb[i].u);
	  int v = find(bb[i].v);
	  if (u == v) {
	    continue;
	  }
	  a[u] = v;
	  sum += bb[i].w;
	  ans++;
	  if (ans == n - 1) {
	    break;
	  }
	}
	cout << sum << endl;
	return 0;
} 
```

---

### 题解 8：AT_arc076_b [ABC065D] Built? 题解

- 作者：_AyachiNene（UID 754502）
- 发布时间：2023-05-13 13:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/84y3kppt

# 分析：
这道题很容易就能想到建 $n^2$ 条边，再跑一遍最小生成树。但是这道题 $n$ 的范围是 $10^5$ ，所以建 $n^2$ 条边是不行的。
# 思路：
![](https://cdn.luogu.com.cn/upload/image_hosting/o3rdbf4b.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

可以观察一下这张图片，假如我要从 $1$ 到 $3$，与其先到 $2$ 再到 $3$，不如直接从 $1$ 到 $3$。所以我们可以把边按 $x$ 和 $y$ 坐标拍一遍序，再建边，之后跑一遍最小生成树就行了。
# Code:
```cpp
#include<bits/stdc++.h>
using namespace std;
struct node
{
   	int x,y,id; 
}b[114514];
struct edge
{
   	int x,y,val;
}a[114514];
bool cmp(node x,node y)
{
   	return x.x<y.x;                   //按x坐标排序 
}
bool cmp2(node x,node y)              //按y坐标排序 
{
   	return x.y<y.y;
}
bool cmp1(edge x,edge y)				//按权值排序 
{
   	return x.val<y.val;
}
int n,ans,f[114514],cnt;
int find(int x)
   {
   	if(f[x]==x)
   		return x;
   	return f[x]=find(f[x]);
}
int main()
{
   	cin>>n;
   	for(int i=1;i<=n;i++)
    	cin>>b[i].x>>b[i].y,f[i]=i,b[i].id=i;
   	sort(b+1,b+n+1,cmp);
   	for(int i=2;i<=n;i++)               //按x建边 
   	{
    	a[++cnt].val=abs(b[i].x-b[i-1].x);
    	a[cnt].y=b[i-1].id;
   		a[cnt].x=b[i].id;
   	}
   	sort(b+1,b+n+1,cmp2);
   	for(int i=2;i<=n;i++)            //按y建边 
   	{
   		a[++cnt].val=abs(b[i].y-b[i-1].y);
   		a[cnt].y=b[i-1].id;
   		a[cnt].x=b[i].id;
   	}
   	sort(a+1,a+cnt+1,cmp1);
   	for(int i=1;i<=cnt;i++)         //最小生成树 
   	{
   		int x=find(a[i].x);
   		int y=find(a[i].y);
   		if(x==y)
   			continue;
    	f[x]=y;
   		ans+=a[i].val;
   	}
   	cout<<ans;
}
```

---

### 题解 9：AT2643 [ARC076B] Built? 题解

- 作者：DP王子（UID 336102）
- 发布时间：2022-10-05 20:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9lb4ga3z

无脑选手只会无脑做法。

看到完全图最小生成树，直接上一个 Boruvka。根据 Boruvka 算法，在这道题里，我们只要对于一个连通块，找到一个连通块外的点，到一个连通块内的点的代价最小。

做法是遍历这个连通块，先在 set 里删除这个连通块，接下来对于每个点，找到距离它横坐标最近的点，纵坐标同理。这样的复杂度是 $O(n\log ^2 n)$，可以通过。

```cpp
// Author: DPprince
// Problem: AT2643 [ARC076B] Built?
// Contest: Luogu
// URL: https://www.luogu.com.cn/problem/AT2643
// Memory Limit: 250 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

#include <bits/stdc++.h>
using namespace std;
const int inf=2e9;
const int N=1e5+5;
struct point
{
	int id,x,y,tp;
	bool operator < (const point &o) const
	{
		if (tp==0) 
		{
			if (x!=o.x) return x<o.x;
			return id<o.id;
		}
		else
		{
			if (y!=o.y) return y<o.y;
			return id<o.id;
		}
	}
};
multiset<point>s,t;
int n,a[N],b[N],ans;
int vis[N],dis[N],fa[N];
vector<int>c[N];
inline int get_dis(int x,int y)
{
	return min(abs(a[x]-a[y]),abs(b[x]-b[y]));
}
int find(int x)
{
	if (x==fa[x]) return x;
	return fa[x]=find(fa[x]);
}
bool merge(int x,int y)
{
	x=find(x),y=find(y);
	if (x==y) return 0;
	fa[x]=y;
	return 1;
}
void erase(int x)
{
	s.erase(s.find({x,a[x],b[x],0}));
	t.erase(t.find({x,a[x],b[x],1}));
}
void add(int x)
{
	s.insert({x,a[x],b[x],0});
	t.insert({x,a[x],b[x],1});
}
void try_update(int x,int y,int z)
{
	int d=get_dis(x,z);
	if (d<dis[y]) vis[y]=find(z),dis[y]=d;
}
void update(int x,int y)
{
	auto u=s.lower_bound({x,a[x],b[x],0});
	if (u!=s.end()) try_update(x,y,u->id);
	if (u!=s.begin())
	{
		--u;
		try_update(x,y,u->id);
	}
	auto v=t.lower_bound({x,a[x],b[x],1});
	if (v!=t.end()) try_update(x,y,v->id);
	if (v!=t.begin())
	{
		--v;
		try_update(x,y,v->id);
	}
}
int main()
{
	ios_base::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n;
	for (int i=1;i<=n;i++)
	{
		cin >> a[i] >> b[i];
		s.insert({i,a[i],b[i],0});
		t.insert({i,a[i],b[i],1});
	}
	for (int i=1;i<=n;i++) c[i].push_back(i);
	int tot=0;
	for (int i=1;i<=n;i++) fa[i]=i;
	while (1)
	{
		bool flag=1;
		for (int i=1;i<=n;i++)
		{
			if (find(i)!=find(1)) flag=0;
		}
		if (flag) break;
		for (int i=1;i<=n;i++) c[i].clear(),dis[i]=inf,vis[i]=0;
		for (int i=1;i<=n;i++) c[find(i)].push_back(i);
		for (int i=1;i<=n;i++)
		{
			for (int j:c[i]) erase(j);
			for (int j:c[i]) update(j,i);
			for (int j:c[i]) add(j);
		}
		for (int i=1;i<=n;i++)
		{
			if (vis[i]!=0)
			{
				ans+=merge(i,vis[i])*dis[i];
			}
		}
	}
	cout << ans;
	return 0;
}

```

---

### 题解 10：最小切比雪夫距离生成树

- 作者：lingfunny（UID 280800）
- 发布时间：2022-06-03 20:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/hanih3n0

# 最小切比雪夫距离生成树

~~At 的题太智慧辣！！~~

挺好用的一个科技，因为切比雪夫和曼哈顿可以互化，所以相当于能解决最小曼哈顿距离生成树（大概

百度搜了一下最小曼哈顿距离生成树，看起来比最小切比雪夫距离生成树复杂。

给出点 $(x_1, y_1)$ 和 $(x_2,y_2)$ 的切比雪夫距离定义式：
$$
\min(| x_1-x_2|,| y_1-y_2|)
$$
**最主要的思想**：切比雪夫距离的特点就是 $x$ 和 $y$ 是分裂开的。那么对于两个点之间的边，没必要去算 $\min$，可以连接一条长度为 $|x_1-x_2|$ 和一条长度为 $|y_1-y_2|$ 的边，取 $\min$ 直接交给最小生成树做即可（显然最小生成树不会选择大的那条边）。显然此时可以单独对 $x$ 和 $y$ 分别考虑，比原来的 $\min$ 高明到不知道哪里去了。

[ARC076B（模板）](https://atcoder.jp/contests/arc076/tasks/arc076_b)：给定 $n$ 个点，求最小切比雪夫距离生成树。

考虑对 $n$ 个点先后按照 $x$ 和 $y$ 排序，每次排序后连接相邻的两个点（详见代码）。然后直接跑你喜欢的最小生成树算法。

此处用的是 Kruskal。

```cpp
// Problem: D - Built?
// From: AtCoder - AtCoder Regular Contest 076
// URL: https://atcoder.jp/contests/arc076/tasks/arc076_b
// Time: 2022-06-03 19:50
// Author: lingfunny

#include <bits/stdc++.h>
#define LL long long
using namespace std;
const int mxn = 1e5+10;

int n, tot, fa[mxn];
LL ans;

struct node { int x, y, id; } nd[mxn];
struct edge { int u, v, w; } e[mxn*2];

int find(int x) { return fa[x] < 0 ? x : fa[x] = find(fa[x]); }
inline void merge(int x, int y) {
	int rx = find(x), ry = find(y);
	if(fa[rx] > fa[ry]) swap(rx, ry);
	fa[rx] += fa[ry]; fa[ry] = rx;
}

signed main() {
	scanf("%d", &n);
	for(int i = 1; i <= n; ++i) scanf("%d%d", &nd[i].x, &nd[i].y), nd[i].id = i, fa[i] = -1;
	sort(nd+1, nd+n+1, [](node a, node b) { return a.x < b.x; });
	for(int i = 1; i < n; ++i) e[++tot] = {nd[i].id, nd[i+1].id, nd[i+1].x-nd[i].x};
	sort(nd+1, nd+n+1, [](node a, node b) { return a.y < b.y; });
	for(int i = 1; i < n; ++i) e[++tot] = {nd[i].id, nd[i+1].id, nd[i+1].y-nd[i].y};
	sort(e+1, e+tot+1, [](edge a, edge b) { return a.w < b.w; });
	for(int i = 1; i <= tot && n > 1; ++i) {
		auto [u, v, w] = e[i];
		if(find(u) == find(v)) continue;
		else merge(u, v), --n, ans += w;
	}
	printf("%lld\n", ans);
	return 0;
}
```

~~还有，我愿称之为 **MCDST**（**M**inimum **C**hebyshev **D**istance **S**panning **T**ree） 。~~

---

### 题解 11：题解 AT2643 【[ARC076B] Built?】

- 作者：LCGUO（UID 187259）
- 发布时间：2020-04-08 15:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/v5nezjug

这题是一个巧妙的图论。

---

先讲讲我最开始的暴力思路，对于点 $i$ 和点 $j$，我们在两点之间建一条长度为 $\min(|x_i-x_j|,|y_i-y_j|)$ 的边。

一共有 $n^2$ 条边，用 Prim 求最短路，所以空间复杂度是 $O(n^2)$，时间复杂度是 $O(n^2)$，对于本题 $n \leq 10^5$ 的数据来说，~~卡卡常就过去了~~ 是不可能过的。

---

正解思路是，对于点 $i$ 和点 $j$，我们构造两条边，分别是 $|x_i-x_j|$ 和 $|y_i-y_j|$。

对于点 $i$，$j$，$k$，如果存在 $x_i<x_j<x_k$，因为 $(x_j-x_i)+(x_k-x_j)=x_k-x_i$，所以 $i,k$ 之间的代价为 $x_k-x_i$ 的边不会出现在最小生成树中。

因此，我们只要将横纵坐标排个序，然后在相邻两个数之间建边，用 Kruskal 跑最小生成树就好了。

代码如下：

```cpp
#include<bits/stdc++.h>
#define rint register long long
#define int long long
using namespace std;
inline int read(){
    int s=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-')f=0;c=getchar();}
    while(c>='0'&&c<='9')s=(s<<1)+(s<<3)+c-48,c=getchar();
    return f?s:-s;
}
struct hhd{
    int x,id,type;
    friend bool operator < (hhd a,hhd b){
        return a.x<b.x;
    }
}a[100010],b[100010],c[200010];
int n,m,num,ans,cnt,fa[100010];
int get_fa(int x){
    return x==fa[x]?x:fa[x]=get_fa(fa[x]);
}
void add_a(int p){
    c[++num].x=a[p].x-a[p-1].x;
    c[num].id=p-1; c[num].type=1;
}
void add_b(int p){
    c[++num].x=b[p].x-b[p-1].x;
    c[num].id=p-1; c[num].type=2;
}
void merge_a(int p){
    int id=c[p].id;
    int fa_x=get_fa(a[id].id),fa_y=get_fa(a[id+1].id);
    if(fa_x==fa_y) return;
    fa[fa_x]=fa_y; ans+=c[p].x;
    ++cnt;
}
void merge_b(int p){
    int id=c[p].id;
    int fa_x=get_fa(b[id].id),fa_y=get_fa(b[id+1].id);
    if(fa_x==fa_y) return;
    fa[fa_x]=fa_y; ans+=c[p].x;
    ++cnt;
}
signed main(){
    n=read();
    for(rint i=1;i<=n;++i){
        a[i].x=read(); b[i].x=read();
        a[i].id=b[i].id=i;
    }
    sort(a+1,a+n+1);
    sort(b+1,b+n+1);
    for(rint i=2;i<=n;++i) add_a(i),add_b(i);
    sort(c+1,c+num+1);
    for(rint i=1;i<=n;++i) fa[i]=i;
    for(rint i=1;i<=num;++i){
        if(c[i].type==1) merge_a(i);
        else merge_b(i);
        if(cnt==n-1)break;
    }
    printf("%lld\n",ans);
    return 0;
}
```

码风很丑，见谅![QVJIZ6DSFAY9Y0PP@Q_2_8R.gif](https://i.loli.net/2020/04/05/2oPIfqNYSTHRBVk.gif)

---

### 题解 12：ABC065D 解题报告

- 作者：Bolaris0717（UID 359113）
- 发布时间：2023-05-19 21:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/41pozoqz

$\min$ 中一个只有 $x$，一个只有 $y$。  
不难想到将边权为 $\min\{|x_i-x_j|,|y_i-y_j|\}$ 变为 $|x_i-x_j|$ 和 $|y_i-y_j|$ 两条边再跑最小生成树。

边数太多，考虑去掉一些明显不优的边。  
考虑，$\forall x_i<x_j<x_k$，在 $x$ 维度上 $(i,k)$ 这条边是无用的。  
根据这个，我们只需将点按 $x$ 升序排，然后连上相邻的即可。

$y$ 维度同理。

实现看代码：

```cpp
const int N=1e5+3;
bool*MS;
int n,fa[N],ans;
struct wt{int x,y,z;}a[N],b[N<<1],*p_b=b;
bool*MT;
il int get(ri x)
{
	for(;x^fa[x];x=fa[x]=fa[fa[x]]);
	return x;
}
void Solve()
{
	rd(n);
	for(ri i=1;i<=n;++i) rd(a[i].x),rd(a[i].y),fa[i]=a[i].z=i;
	std::sort(a+1,a+n+1,[](re wt a,re wt b){return a.x<b.x;});
	for(ri i=1;i<n;++i) *++p_b={a[i].z,a[i+1].z,a[i+1].x-a[i].x};
	std::sort(a+1,a+n+1,[](re wt a,re wt b){return a.y<b.y;});
	for(ri i=1;i<n;++i) *++p_b={a[i].z,a[i+1].z,a[i+1].y-a[i].y};
	std::sort(b+1,p_b+1,[](re wt a,re wt b){return a.z<b.z;});
	ri x,y,cnt=0;
	for(re wt*i=b+1;i<=p_b&&cnt<n-1;++i)
	{
		auto[u,v,w]=*i;
		if((x=get(u))==(y=get(v))) continue;
		fa[x]=y,++cnt,ans+=w;
	}
	wrt(ans);
	return;
}
```

[$\color{green}{\checkmark}$](https://atcoder.jp/contests/abc065/submissions/41518663)。

---

### 题解 13：题解 AT2643 【[ARC076B] Built?】

- 作者：Blancа（UID 359685）
- 发布时间：2020-11-27 17:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cik10d0w

## 思路
暴力的话就$n^2$建边，然后跑一遍最小生成树  
思考怎么优化，有一个很显然的性质，答案一定是在横坐标相邻的点之间或者纵坐标相邻的点之间连边，没有比这种方法更优的连边方法，也就是如果$x_a < x_b < x_c$，那么对于横坐标而言这个b点不可能作出贡献，纵坐标同理，所以我们将点分别按横纵坐标排序，预处理出来每条边，然后跑一次kruskal最小生成树就好了  
#### 代码实现
```c++
#include <cstdio>
#include <cstring>
#include <algorithm>
#include <iostream>
using namespace std;
const int maxn = 1e5 + 50;
inline int read () {
	int x = 0, f = 1; char ch = getchar();
	for (;!isdigit(ch); ch = getchar()) if (ch == '-') f = -1;
	for (; isdigit(ch); ch = getchar()) x = x * 10 + ch - '0';
	return x * f;
}
int n, fa[maxn], tot;
struct Node { int id, x, y; } node[maxn];
inline bool cmp1 (Node A, Node B) { return A.x < B.x; }
inline bool cmp2 (Node A, Node B) { return A.y < B.y; }
inline int find_root (int a) { return fa[a] == a ? a : fa[a] = find_root(fa[a]); }
inline void merge (int a, int b) { fa[find_root(a)] = find_root(b); }
struct Edge { int from, to, val; } edge[maxn << 1];
inline bool cmp3 (Edge A, Edge B) { return A.val < B.val; }
int main () {
	n = read();
	for (register int i = 1; i <= n; i++) fa[i] = i;
	for (register int i = 1; i <= n; i++) node[i].id = i, node[i].x = read(), node[i].y = read();
	sort (node + 1, node + 1 + n, cmp1);
	for (register int i = 1; i < n; i++) {
		edge[++tot].from = node[i].id, edge[tot].to = node[i + 1].id;
		edge[tot].val = min (abs(node[i].x - node[i + 1].x), abs (node[i].y - node[i + 1].y));
	}
	sort (node + 1, node + 1 + n, cmp2);
	for (register int i = 1; i < n; i++) {
		edge[++tot].from = node[i].id, edge[tot].to = node[i + 1].id;
		edge[tot].val = min (abs(node[i].x - node[i + 1].x), abs (node[i].y - node[i + 1].y));
	}
	sort (edge + 1, edge + 1 + tot, cmp3);
	int mtot = 0;
	long long ans = 0;
	for (register int i = 1; i <= tot; i++) {
		if (mtot == n - 1) break;
		int x = edge[i].from, y = edge[i].to;
		if (find_root(x) == find_root(y)) continue;
		mtot++;
		merge (x, y);
		ans += edge[i].val;
	}
	cout<<ans<<endl;
	return 0;
}

```

---

