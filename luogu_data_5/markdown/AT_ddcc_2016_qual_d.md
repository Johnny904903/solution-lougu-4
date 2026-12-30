# AT_ddcc_2016_qual_d 道路網

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：524288 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ddcc_2016_qual_d

## 题目描述

有一个由 $N$ 个城市和 $N-1$ 条道路组成的国家。每个城市编号为 $1,\,2,\,\ldots,\,N$。第 $i$ 条道路（$1\leq i\leq N-1$）连接城市 $A_i$ 和城市 $B_i$，长度为 $C_i$。道路是双向通行的，任意两个城市之间都可以通过若干条道路互相到达。

有一天，对于所有满足 $1\leq i<j\leq N$ 的两个城市 $i$ 和 $j$，如果城市 $i$ 和城市 $j$ 之间没有直接相连的道路，则会新增一条长度为 $X$ 的直接道路连接城市 $i$ 和城市 $j$。

设 $d(u,\,v)$ 表示城市 $u$ 到城市 $v$ 的最短距离。请你计算所有满足 $1\leq i<j\leq N$ 的城市对 $(i,\,j)$ 的 $d(i,\,j)$ 之和，并输出结果。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $X$ $A_1$ $B_1$ $C_1$ $\ldots$ $A_{N-1}$ $B_{N-1}$ $C_{N-1}$

## 输出格式

请输出答案，输出一行。

## 样例

### 样例输入 #1

```text
6 3
1 2 2
2 3 3
4 1 4
6 4 10
5 4 8
```

### 样例输出 #1

```text
51
```

### 样例输入 #2

```text
20 68
12 10 34
12 14 35
12 9 15
17 9 37
1 17 47
1 2 12
11 2 7
11 15 32
13 11 15
13 4 2
5 1 35
20 5 51
3 4 39
16 11 21
3 18 70
17 8 68
20 7 2
6 3 34
19 2 5
```

### 样例输出 #2

```text
11278
```

## 提示

## 限制条件

- $2\leq N\leq 10^{5}$
- $1\leq A_i,\,B_i\leq N\ (1\leq i\leq N-1)$
- $1\leq C_i\leq 10^{5}\ (1\leq i\leq N-1)$
- $1\leq X\leq 10^5$
- 在操作进行之前，任意两个城市之间都可以通过若干条道路互相到达
- $C_i,\,X$ 均为整数

## 样例说明 1

下图表示城市和道路的关系。蓝色实线表示原有的 $N-1$ 条道路，黑色虚线表示操作后新增的长度为 $3$ 的道路。

![9461ca7dead16c099ef63ac3b181699f.png](https://atcoder.jp/img/ddcc2016-qual/9461ca7dead16c099ef63ac3b181699f.png)

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：AT_ddcc_2016_qual_d

- 作者：#SUSPENDED#（UID 578590）
- 发布时间：2024-05-27 12:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7wuq3nee

先假设对于所有 $(i,j)$ 之间都连一条长度为 $X$ 的边，则问题转换成：只保留树边，记 $D(i,j)$ 表示 $\min(dis(i,j),X)$，求 $\sum D(i,j)$。

考虑套路点分治，算出 $\sum_i\sum_{j>i}[dis(i,j)<X]=A,\sum_i\sum_{j>i}[dis(i,j)<X]\times dis(i,j)=B$，则 $ans=B+(\binom n2-A)\times X$。算的方式就是将当前处理的以 $rt$ 为根的子树中所有点 $i$ 的 $dis(i,rt)$ 排序后双指针。

这一部分是一个板子，不做赘述。只需要注意点分治常见错误，如求重心某些地方写成 $n$ 而不是 $siz$ 即可（我怎么又踩坑啊）。

但是注意到如果有树边 $(u,v)$，则实际上不会再连 $(i,j,X)$，但是此时直接走 $(u,v)$ 不一定是最短路。于是分情况讨论：

- $deg_u=n-1\vee deg_v=n-1$

此时不管怎么都是不能只走非树边的，但是可能先走非树边到另一个点 $x$ 再走到 $v$。于是令 $deg_v=n-1,c_i=\min_{(i,j,w)\in E}w$，$(u,v)$ 边权为 $W$，则 $D(u,v)=\min(W,X+c_v)$。

- $deg_u+deg_v=n$

此时由于没有点同时不与 $u,v$ 相邻，所以也无法走两条非树边到。但是发现可以走三条到，或者先走非树边到另一个点，再一步到 $v$。则有 $D(u,v)=\min(W,3X,X+\min(c_u,c_v))$。

- $deg_u+deg_v<n$

此时可以走两条非树边到，但是也不能漏了 $deg_u+deg_v=n$ 时就可行的一些情况，有 $D(u,v)=\min(W,2X,X+\min(c_u,c_v))$。

于是解决了。时间复杂度 $O(n\log^2n)$。

code：

```cpp
int n,m,rt,siz[N],deg[N],c[N];
bool vis[N];
ll cnt,ans,dis[N];
vector<ll> g,h;
int tot,head[N];
struct node{
	int to,nxt,cw;
}e[N<<1];
il void add(int u,int v,int w){
	e[++tot]={v,head[u],w},head[u]=tot;
}
void getRt(int u,int f,int s){
	siz[u]=1;
	int mx=0;
	go(i,u){
		int v=e[i].to;
		if(v==f||vis[v]){
			continue;
		}
		getRt(v,u,s);
		siz[u]+=siz[v];
		mx=max(mx,siz[v]);
	}
	mx=max(mx,s-siz[u]);
	if(mx<=s/2){
		rt=u;
	}
}
void getSiz(int u,int f){
	siz[u]=1;
	go(i,u){
		int v=e[i].to;
		if(v==f||vis[v]){
			continue;
		}
		getSiz(v,u);
		siz[u]+=siz[v];
	}
}
void dfs(int u,int f){
	g.eb(dis[u]),h.eb(dis[u]);
	go(i,u){
		int v=e[i].to;
		if(v==f||vis[v]){
			continue;
		}
		dis[v]=dis[u]+e[i].cw;
		dfs(v,u);
	}
}
void calcD(){
	sort(g.begin(),g.end());
	int p=-1;
	vector<ll> pre;
	pre.eb(*g.begin());
	rep(i,1,(int)g.size()-1){
		pre.eb(g[i]+pre[i-1]);
	}
	drep(i,(int)g.size()-1,0){
		while(p<i-1&&g[p+1]+g[i]<m){
			p++;
		}
		while(p>=i){
			p--;
		}
		if(p>=0){
			ans-=g[i]*(p+1)+pre[p];
			cnt-=p+1;
		}
	}
}
void calcA(){
	sort(h.begin(),h.end());
	int p=-1;
	vector<ll> pre;
	pre.eb(*h.begin());
	rep(i,1,(int)h.size()-1){
		pre.eb(h[i]+pre[i-1]);
	}
	drep(i,(int)h.size()-1,0){
		while(p<i-1&&h[p+1]+h[i]<m){
			p++;
		}
		while(p>=i){
			p--;
		}
		if(p>=0){
			ans+=h[i]*(p+1)+pre[p];
			cnt+=p+1;
		}
	}
}
void solve(int u){
	vis[u]=1,dis[u]=0;
	h.clear(),h.eb(0);
	go(i,u){
		int v=e[i].to;
		if(vis[v]){
			continue;
		}
		g.clear();
		dis[v]=e[i].cw,dfs(v,u);
		calcD();
	}
	calcA();
	getSiz(u,0);
	go(i,u){
		int v=e[i].to;
		if(vis[v]){
			continue;
		}
		getRt(v,u,siz[v]);
		solve(rt);
	}
}
void Yorushika(){
	read(n,m);
	rep(i,1,n-1){
		int u,v,w;read(u,v,w);
		add(u,v,w),add(v,u,w);
		deg[u]++,deg[v]++;
	}
	rep(u,1,n){
		c[u]=inf;
		go(i,u){
			c[u]=min(c[u],e[i].cw);
		}
	}
	getRt(1,0,n);
	solve(rt);
	ans+=(1ll*n*(n-1)/2-cnt)*m;
	for(int i=2;i<=tot;i+=2){
		int u=e[i].to,v=e[i-1].to;
		if(e[i].cw>m){
			if(deg[u]+deg[v]==n){
				if(deg[u]==n-1){
					ans+=min(e[i].cw,c[u]+m)-m;
				}else if(deg[v]==n-1){
					ans+=min(e[i].cw,c[v]+m)-m;
				}else{
					ans+=min({e[i].cw,m+m+m,c[v]+m,c[u]+m})-m;
				}
			}else{
				ans+=min({e[i].cw,m+m,c[u]+m,c[v]+m})-m;
			}
		}
	}
	printf("%lld\n",ans);
}
signed main(){
	int t=1;
	//read(t);
	while(t--){
		Yorushika();
	}
}
```

---

