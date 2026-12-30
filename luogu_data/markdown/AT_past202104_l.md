# AT_past202104_l 都市計画

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_past202104_l

## 题目描述

在平面直角坐标系上有 $n$ 个点（编号 $1$ 至 $n$）和 $m$ 个圆（编号 $1$ 至 $m$）。第 $i$ 个点的坐标为 $(p_i,q_i)$；第 $i$ 个圆的圆心点坐标为 $(x_i,y_i)$，半径为 $r_i$。

现在你要在这个坐标系中画一些线段，每条线段的端点都是上述 $n$ 个点之一或位于上述 $m$ 个圆之一的边缘。在画完这些线段后，你需要保证上述 $n$ 个点中的任意两个都能通过圆的边缘和你画的线段联通。

请求出你画出的线段的长度的和的最小值。

## 输入格式

第一行输入两个整数，$n$ 和 $m$。

接下来 $n$ 行，每行输入两个整数 $p_i,q_i$。

最后 $m$ 行，每行输入三个整数 $x_i,y_i,r_i$。

## 输出格式

输出一行一个实数，你的答案。请将误差控制在 $10^{-5}$ 以内。

## 样例

### 样例输入 #1

```text
2 1
0 0
6 0
3 0 2
```

### 样例输出 #1

```text
2.00000000000
```

### 样例输入 #2

```text
2 2
4 2
0 1
0 0 2
0 1 4
```

### 样例输出 #2

```text
2.12310562562
```

### 样例输入 #3

```text
3 4
9 2
5 20
0 21
0 0 2
0 0 10
16 0 10
10 15 3
```

### 样例输出 #3

```text
13.10603728957
```

## 提示

#### 样例 #1 说明

![样例 #1 图](https://img.atcoder.jp/past202104/70ffd4874808032c5c57f53fdabbd4a8.png)

如图，画出以下两条线段即可。

| 端点 1 | 端点 2 |
| :----------: | :----------: |
| $(0,0)$ | $(1,0)$ |
| $(5,0)$ | $(6,0)$ |

#### 样例 #2 说明

![样例 #2 图](https://img.atcoder.jp/past202104/18299e958b01610e07dc58b413b73cfb.png)

如图，画出以下三条线段即可。

| 端点 A | 端点 B |
| :-----------: | :-----------: |
| $(0,1)$ | $(0,2)$ |
| $(0,-2)$ | $(0,-3)$ |
| $(\frac{16\sqrt{17}}{17},1+\frac{4\sqrt{17}}{17})$ | $(4,2)$ |

#### 样例 #3 说明

![样例 #3 图](https://img.atcoder.jp/past202104/5cb78063bd44131bd78ef88726db263c.png)

图片如上。

#### 数据规模与约定

对于 $100\%$ 的数据，保证：

- $2 \le n \le 50$，$1 \le m \le 8$；
- $0 \le p_i,q_i,x_i,y_i \le 1000$；
- $1 \le r_i \le 1000$；
- 没有两个及以上的点在同一位置，没有两个及以上的圆的圆心在同一位置。

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：AT_past202104_l 都市計画

- 作者：Rigel（UID 602458）
- 发布时间：2024-10-13 17:04
- 点赞：19
- 原文链接：https://www.luogu.com.cn/article/0mpqtjfp

## 题意

在平面直角坐标系中，给定 $n$ 个点和 $m$ 个圆（保证没有两个及以上坐标相同的点；保证没有两个及以上坐标相同且半径相同的圆）。

现要求添加若干条连接两端的线段（线段的端点在给定的点或圆上），使所有的点连通。

有两个要点：

- 添加的线段只能连接两个端点。

![](https://cdn.luogu.com.cn/upload/image_hosting/m9f0tdbn.png)

如图，直接在点 $1$ 与点 $2$ 之间添加的线段无法与圆连通。

- 端点在同一圆上的线段可以互相连通。

![](https://cdn.luogu.com.cn/upload/image_hosting/9z9j83vd.png)

如图所示。

## 思路

考虑 MST。

由于 $1 \leq m \leq 8$，可以枚举每个圆是否被选用。

选择某些圆后，我们对原图进行建边。边分为 $3$ 种：

-  点与点之间的边。边权为两点间的距离。

-  圆与圆之间的边。此情况较为复杂，分 $3$ 种情况讨论：（设较大圆的半径为 $R$，较小圆的半径为 $r$，两圆圆心间的距离为 $d$）

    - 两圆相离。此时边权为 $d-(R+r)$。

    - 两圆相交或相切。此时可以在并查集中合并两个圆。

    - 一圆包含另一圆。此时边权为 $(R-r)-d$。

-  点与圆之间的边。边权为点到圆心的距离减去圆的半径再取绝对值。

建完所有边后即可 MST。当所有的点均连通时，结束 MST。（无需等到所有的点与选择的圆均连通时再结束）

最后更新答案。

每次选好圆后记得初始化。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define D double
#define maxn 55
#define maxm 15
#define maxx 65
#define maxe 4010
using namespace std; 
int n,m,tot,vis[maxm],fa[maxx];
double cnt,ans=1e9;
struct node{
	int x,y;
}a[maxn];
struct circle{
	int x,y,r;
}c[maxm];
struct edge{
	int u,v;
	double w;
	bool operator<(const edge &b)const{return w<b.w;}
}e[maxe];
inline int read(){
	int ret=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9')ret=ret*10+(ch&15),ch=getchar();
	return ret*f;
}
int getfa(int x){
	return (fa[x]==x)?x:(fa[x]=getfa(fa[x]));
}
int calc(int x_1,int y_1,int x_2,int y_2){
	return (x_1-x_2)*(x_1-x_2)+(y_1-y_2)*(y_1-y_2);
}
bool is_equal(double d_1,double d_2){
	if(fabs(d_1-d_2)<=1e-10)return 1;
	return 0;
}
void f(){
	memset(e,0,sizeof(e));
	cnt=tot=0;
	for(int i=1;i<=n+m;i++)fa[i]=i;
	for(int i=1;i<=n;i++){
		for(int j=i+1;j<=n;j++){
			double dis=sqrt((D)calc(a[i].x,a[i].y,a[j].x,a[j].y));
			e[++tot]=(edge){i,j,dis};
		}
	}
	for(int i=1;i<=m;i++){
		if(!vis[i])continue;
		for(int j=i+1;j<=m;j++){
			if((!vis[j]))continue;
			double k=(D)abs(c[i].r-c[j].r)-sqrt((D)calc(c[i].x,c[i].y,c[j].x,c[j].y));
			if(k>(D)0&&(!is_equal(k,0))){
				e[++tot]=(edge){i+n,j+n,k};
				continue;
			}
			double dis=(D)c[i].r+(D)c[j].r-sqrt((D)calc(c[i].x,c[i].y,c[j].x,c[j].y));
			if(dis>(D)0&&(!is_equal(dis,0))){
				int fa_a=getfa(i+n),fa_b=getfa(j+n);
				fa[fa_a]=fa_b;
			}else e[++tot]=(edge){i+n,j+n,-dis};
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			if(!vis[j])continue;
			double dis=fabs((D)c[j].r-sqrt((D)calc(a[i].x,a[i].y,c[j].x,c[j].y)));
			e[++tot]=(edge){i,j+n,dis};
		}
	}
}
bool check(){
	for(int i=2;i<=n;i++)if(fa[i]!=fa[i-1])return 0;
	return 1;
}
void kruskal(){
	sort(e+1,e+tot+1);
	for(int i=1;i<=tot;i++){
		int fa_a=getfa(e[i].u),fa_b=getfa(e[i].v);
		if(fa_a!=fa_b){
			fa[fa_a]=fa_b;
			cnt+=e[i].w;
			if(check())break;
		}
	}
}
void dfs(int now,int stp,int mx){
	if(stp>mx){
		f();
		kruskal();
		if(cnt<ans)ans=cnt;
		return;
	}
	for(int i=now;i<=m;i++){
		if(vis[i])continue;
		vis[i]=1;
		dfs(i,stp+1,mx);
		vis[i]=0;
	}
}
signed main(){
	n=read(),m=read();
	for(int i=1;i<=n;i++)a[i].x=read(),a[i].y=read();
	for(int i=1;i<=m;i++)c[i].x=read(),c[i].y=read(),c[i].r=read();
	for(int i=0;i<=m;i++){
		memset(vis,0,sizeof(vis));
		dfs(1,1,i); 
	}
	printf("%.12lf\n",ans);
	return 0;
}
```

---

