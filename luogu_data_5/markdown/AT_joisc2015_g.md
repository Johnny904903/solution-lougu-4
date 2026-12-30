# AT_joisc2015_g 道路整備

- 难度：提高+/省选−（difficulty=5）
- 标签：2015, JOISC/JOIST（日本）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joisc2015_g

## 题目描述

## JOISC2015 Day2T3 道路整备


给定一个$N$个点的森林，初始森林上没有边。接下来进行$Q$次操作，操作有以下两种：

$1\ u\ v$：如果当前$u\ v$不连通，则在森林上添加一条边$(u,v)$，边权为$1$；否则将森林中路径$(u,v)$上的所有边的边权赋为$0$。

$2\ u\ v$：询问此时森林上$(u,v)$对应的路径的边权和。

## 输入格式

第一行两个正整数$N,Q$，

接下来$Q$行每行三个正整数$type,u,v$描述一个操作。

## 输出格式

对于每个$2$操作输出一行表示路径边权和，如果森林上$(u,v)$不连通输出`-1`。

## 提示

$1 \leq N \leq 10^5$

$1 \leq Q \leq 3 \times 10^5$

$type \in \{1,2\} , 1 \leq u,v \leq N , u \neq v$

### 样例

#### 样例输入1

```
3 7
1 1 2
2 2 1
2 2 3
1 2 1
2 1 2
1 2 3
2 1 3
```

#### 样例输出1

```
1
-1
0
1
```

#### 样例输入2

```
6 8
1 1 3
1 6 1
1 2 5
2 3 6
1 3 6
1 4 1
2 4 3
2 2 5
```

#### 样例输出2

```
2
1
1
```

#### 样例输入3

```
7 11
1 5 1
1 6 2
1 1 3
1 3 5
1 5 7
1 4 5
1 4 1
2 1 3
2 3 7
2 4 3
2 5 6
```

#### 样例输出3

```
0
1
0
-1
```

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_joisc2015_g 道路整備

- 作者：_Weslie_（UID 511959）
- 发布时间：2025-11-07 19:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/uvz3lvuf

5.7 KB 长代码警告！

## Solution AT_joisc2015_g

树剖简单应用。

下文称 $1$ 计划为执行了的计划，$2$ 计划为未执行的计划。

首先考虑 $-1$ 怎么判：直接拿一个并查集判就可以了。

然后看看非 $-1$。

根据题目中的性质，任意两点之间不可能会有 $2$ 条边。原因是：如果两点不连通 $1$ 计划已经在两点之间加上边了，两点连通的 $1$ 计划只会为这些边铺设路面，而不会再加一条。

所以我们考虑先把两点之间不连通的 $1$ 计划单拎出来然后建好图。

然后你就会得到一个森林。

接下来看看题目问什么。问的是：两点间有多少没有铺设路面的边（这些边会被铺设路面）。

考虑把铺设了路面的边边权设为 $0$，未被铺设的边权设为 $1$，则一次查询就是查询两点之间的边权和。

一次两点间联通的 $1$ 计划就是区间赋值为 $0$（相当于区间乘 $0$）。

然后套上树剖板子就做完了。时间复杂度 $\operatorname{O}(n\log^2 n)$。

::::success[5693 Byta 的代码]
```
#include<bits/stdc++.h>
#define fastio ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define ll long long
#define ls (now<<1)
#define rs ((now<<1)|1)
using namespace std;
const int N=300005;
namespace Weslie {
	struct node {
		int u,v,nxt;
	} e[N<<1];
	int head[N],cnt;
	int mod;
	int son[N],siz[N],idx,l[N],r[N],top[N];
	int dep[N],fat[N];
	struct edge {
		int u,v,opt,typ;
	} ef[N],eg[N],eh[N];
	edge make_edge1(int u,int v,int typ) {
		edge rrat;
		rrat.u=u;
		rrat.v=v;
		rrat.typ=typ;
		return rrat;
	}
	edge make_edge2(int u,int v) {
		edge rrat;
		rrat.u=u;
		rrat.v=v;
		return rrat;
	}
	edge make_edge(int opt,int u,int v) {
		edge rrat;
		rrat.opt=opt;
		rrat.u=u;
		rrat.v=v;
		return rrat;
	}
	ll b[N];
	ll a[N];
	int n,m;
	void add(int u,int v) {
		e[++cnt].u=u;
		e[cnt].v=v;
		e[cnt].nxt=head[u];
		head[u]=cnt;
	}
	void dfs1(int now,int fa) {
		siz[now]=1;
		dep[now]=dep[fa]+1;
		fat[now]=fa;
		for(int i=head[now],v; i; i=e[i].nxt) {
			v=e[i].v;
			if(v==fa)continue;
			dfs1(v,now);
			if(siz[v]>siz[son[now]])son[now]=v;
			siz[now]+=siz[v];
		}
	}
	void dfs2(int now,int fa) {
		l[now]=++idx;
		if(!son[now]) {
			r[now]=idx;
			return;
		}
		top[son[now]]=top[now];
		dfs2(son[now],now);
		for(int i=head[now],v; i; i=e[i].nxt) {
			v=e[i].v;
			if(v==fa||v==son[now])continue;
			top[v]=v;
			dfs2(v,now);
		}
		r[now]=idx;
	}
	struct DSU {
		int fa[N];
		void init() {
			for(int i=1; i<=n; i++) {
				fa[i]=i;
			}
		}
		int findd(int x) {
			if(fa[x]==x)return x;
			return fa[x]=findd(fa[x]);
		}
		void vnion(int u,int v) {
			u=findd(u);
			v=findd(v);
			if(u==v)return;
			fa[u]=v;
		}
		bool check(int u,int v) {
			if(findd(u)!=findd(v))return false;
			else return true;
		}
	} dsu;
	struct segtree {
		long long mul[N*4],add[N*4],tr[N*4];
		void pushup(int now) {
			tr[now]=tr[now*2]+tr[now*2+1];
		}
		void build0(int l,int r,int now) {
			mul[now]=1;
			if(l==r) {
				tr[now]=0;
				return;
			}
			int mid=(l+r)/2;
			build0(l,mid,now*2);
			build0(mid+1,r,now*2+1);
			pushup(now);
		}
		void build1(int l,int r,int now) {
			mul[now]=1;
			if(l==r) {
				tr[now]=1;
				return;
			}
			int mid=(l+r)/2;
			build1(l,mid,now*2);
			build1(mid+1,r,now*2+1);
			pushup(now);
		}
		void pushdown(int now,int l,int r) {
			int mid=(l+r)/2;
			if(mul[now]!=1) {
				mul[now*2]=mul[now*2]*mul[now];
				mul[now*2+1]=mul[now*2+1]*mul[now];
				add[now*2]=add[now*2]*mul[now];
				add[now*2+1]=add[now*2+1]*mul[now];
				tr[now*2]=tr[now*2]*mul[now];
				tr[now*2+1]=tr[now*2+1]*mul[now];
				mul[now]=1;
			}
			if(add[now]) {
				add[now*2]=(add[now*2]+add[now]);
				add[now*2+1]=(add[now*2+1]+add[now]);
				tr[now*2]=(tr[now*2]+add[now]*(mid-l+1));
				tr[now*2+1]=(tr[now*2+1]+add[now]*(r-mid));
				add[now]=0;
			}
			return;
		}
		void addd(int opt,int l,int r,int al,int ar,int x,int now) {
			if(opt==1) {
				if(al<=l&&r<=ar) {
					add[now]+=x;
					add[now]%=m;
					tr[now]=(tr[now]+x*(r-l+1));
					return;
				}
				pushdown(now,l,r);
				int mid=(l+r)>>1;
				if(al<=mid)addd(opt,l,mid,al,ar,x,now*2);
				if(ar>mid)addd(opt,mid+1,r,al,ar,x,now*2+1);
				pushup(now);
			} else {
				if(al<=l&&r<=ar) {
					mul[now]=mul[now]*x;
					add[now]=add[now]*x;
					tr[now]=tr[now]*x;
					return;
				}
				pushdown(now,l,r);
				int mid=(l+r)>>1;
				if(al<=mid)addd(opt,l,mid,al,ar,x,now*2);
				if(ar>mid)addd(opt,mid+1,r,al,ar,x,now*2+1);
				pushup(now);
			}
		}
		long long query(int l,int r,int al,int ar,int now) {
			pushdown(now,l,r);
			if(al<=l&&r<=ar) {
				return tr[now];
			}
			int mid=(l+r)>>1;
			long long res=0;
			if(al<=mid)res=(res+query(l,mid,al,ar,now*2));
			if(ar>mid)res=(res+query(mid+1,r,al,ar,now*2+1));
			return res;
		}
		void update_cover(int l,int r,int x) {
			addd(2,1,n,l,r,0,1);
		}
	} tr1;
	void update_lian_cover(int u,int v,ll x) {
		while(top[u]!=top[v]) {
			if(dep[top[u]]<dep[top[v]])swap(u,v);
			tr1.update_cover(l[top[u]],l[u],x);
			u=top[u];
			u=fat[u];
		}
		if(dep[u]>dep[v])swap(u,v);
		if(l[u]<l[v])tr1.update_cover(l[u]+1,l[v],x);
	}
	ll query_lian1(int u,int v) {
		ll ans=0;
		while(top[u]!=top[v]) {
			if(dep[top[u]]<dep[top[v]])swap(u,v);
			ans=ans+tr1.query(1,n,l[top[u]],l[u],1);
			u=top[u];
			u=fat[u];
		}
		if(dep[u]>dep[v])swap(u,v);
		if(l[u]<l[v])ans=ans+tr1.query(1,n,l[u]+1,l[v],1);
		return ans;
	}
	int cnt1=0,cnt2=0;
	int ans[N];
	int dy[N];
	vector<int>rt;
	void main() {
		cin>>n>>m;
		dsu.init();
		for(int i=1,opt,u,v; i<=m; i++) {
			cin>>opt>>u>>v;
			if(opt==1) {
				if(!dsu.check(u,v)) {
					add(u,v);
					add(v,u);
					dsu.vnion(u,v);
					ef[++cnt1]=make_edge1(u,v,1);
				} else ef[++cnt1]=make_edge1(u,v,2);
				dy[i]=cnt1;
			} else {
				cnt2++;
				if(!dsu.check(u,v)) {
					ans[cnt2]=-1;
					continue;
				}
				eg[cnt2]=make_edge2(u,v);
				dy[i]=cnt2;
			}
			eh[i]=make_edge(opt,u,v);
		}
		for(int i=1; i<=n; i++) {
			if(!siz[i]) {
				dfs1(i,0);
				top[i]=i;
				rt.push_back(i);
			}
		}
		for(auto x:rt) {
			dfs2(x,0);
		}
		tr1.build1(1,n,1);
		for(int i=1,opt,u,v,typ; i<=m; i++) {
			opt=eh[i].opt;
			u=eh[i].u;
			v=eh[i].v;
			if(opt==1) {
				typ=ef[dy[i]].typ;
				if(typ==1)continue;
				update_lian_cover(u,v,0);
			} else {
				int to=dy[i];
				if(ans[to]==-1)continue;
				ans[to]=query_lian1(u,v);
			}
		}
		for(int i=1; i<=cnt2; i++) {
			cout<<ans[i]<<'\n';
		}
	}
}
using namespace Weslie;
int main() {
	fastio;
	Weslie::main();
	return 0;
}
```
::::

---

### 题解 2：题解：AT_joisc2015_g 道路整備

- 作者：_32_qwq（UID 556362）
- 发布时间：2024-10-24 16:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3xpvhyzs

这个 joker 莽了 1.5h 的在线做法，以开摆告终。

如果不是动态加边的话，就是树剖的板子。

发现在线做法不是很好做，遂考虑离线。

这样树的形态就是固定的了，用并查集判断连通性，剩下的直接树剖即可。

---

### 题解 3：AT_joisc2015_g道路整備

- 作者：Let_Fly（UID 760859）
- 发布时间：2023-09-12 12:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r7h829me

#  ATjoisc2015g 道路整備

思路：看到修改树上一段边，首先想到树链剖分，但是有一个问题困扰了我们，
那就是它会动态地加一些边。不过可以发现只加不减，故可以把所有修改离线下来。用并查集记录当前操作时是否联通就行了。代码里有注释。

## CODE

```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=4e5+5;
//
int n,q;
vector<int> to[N];
bool vis[N];
//
int p[N];
int find(int x){//并查集判断联通性
    if(x!=p[x])p[x]=find(p[x]);
    return p[x];
}
//
int cnt;//树剖基操
int top[N],fa[N],son[N],sz[N],id[N],dep[N];
void dfs1(int u,int f){
    fa[u]=f;
    sz[u]=1;
    dep[u]=dep[f]+1;
    for(int v:to[u]){
        if(v==f)continue;
        dfs1(v,u);
        sz[u]+=sz[v];
		if(sz[son[u]]<sz[v])son[u]=v;
    }
}
void dfs2(int u,int t){
    id[u]=++cnt;
    top[u]=t;
    if(!son[u])return;
    dfs2(son[u],t);
    for(int v:to[u]){
        if(v==fa[u]||v==son[u])continue;
        dfs2(v,v);
    }
}
//线段树部分
int sum[N<<4],tag[N<<4];//有tag就是要修改为0
void pushup(int u){
    sum[u]=sum[u<<1]+sum[u<<1|1];
}
void pushdown(int u,int l,int r){
    if(tag[u]){
        tag[u]=0;
        sum[u<<1]=0;
        sum[u<<1|1]=0;
        tag[u<<1]=1;
        tag[u<<1|1]=1;
    }
}
void build(int u,int l,int r){
    if(l==r){
        sum[u]=1;
        tag[u]=0;
        return;
    }
    int mid=l+r>>1;
    build(u<<1,l,mid);
    build(u<<1|1,mid+1,r);
    pushup(u);
}
void update(int u,int l,int r,int cl,int cr){
    if(cl<=l&&r<=cr){
        tag[u]=1;
        sum[u]=0;
        return;
    }
    pushdown(u,l,r);
    int mid=l+r>>1;
    if(cl<=mid)update(u<<1,l,mid,cl,cr);
    if(cr>mid)update(u<<1|1,mid+1,r,cl,cr);
    pushup(u);
}
int query(int u,int l,int r,int cl,int cr){
    if(cl<=l&&r<=cr){
        return sum[u];
    }
    int mid=l+r>>1;
    pushdown(u,l,r);
    int res=0;
    if(cl<=mid)res+=query(u<<1,l,mid,cl,cr);
    if(cr>mid)res+=query(u<<1|1,mid+1,r,cl,cr);
    return res;
}
//树剖
int qr(int x,int y){
	int ans=0;
	while(top[x]!=top[y]){
		if(dep[top[x]]<dep[top[y]])swap(x,y);
		ans+=query(1,1,n,id[top[x]],id[x]);
		x=fa[top[x]];
	}
	if(dep[x]>dep[y])swap(x,y);
	ans+=query(1,1,n,id[x]+1,id[y]);
	return ans;
}
void ud(int x,int y){
	while(top[x]!=top[y]){
		if(dep[top[x]]<dep[top[y]])swap(x,y);
		update(1,1,n,id[top[x]],id[x]);
		x=fa[top[x]];
	}
	if(dep[x]>dep[y])swap(x,y);
	update(1,1,n,id[x]+1,id[y]);
}
//离线操作
struct Cz{
    int bh,u,v;
}cz[N];
int czcnt;
//

int main(){
    cin>>n>>q;
    n++;//超级根占用了编号
    for(int i=1;i<=n;i++)p[i]=i;
    for(int i=1;i<=q;i++){
        int op,u,v;
        cin>>op>>u>>v;
        u++,v++;
        int k=find(u),l=find(v);
        if(op==1){
            if(k==l){//如果联通
                cz[++czcnt]={1,u,v};//那么这是一次修改
            }else{
                to[u].push_back(v);
                to[v].push_back(u);
                p[k]=l;//否则加边
            }
        }else{
            if(k==l){//如果联通
                cz[++czcnt]={2,u,v};//那么这是一次有效查询
            }else{
                cz[++czcnt]={-1,0,0};//直接是负一
            }
        }
    }
    for(int i=2;i<=n;i++){//由于树剖时可能是森林，所以要连一个超级根
        int ff=find(i);
        if(!vis[ff]){
            to[1].push_back(ff);
            vis[ff]=1;
        }
    }
    dfs1(1,0);
    dfs2(1,0);
    build(1,1,n);
    for(int i=1;i<=czcnt;i++){//操作
        auto g=cz[i];
        if(g.bh==1){
            ud(g.u,g.v);
        }else if(g.bh==2){
            cout<<qr(g.u,g.v)<<'\n';
        }else{
            cout<<g.bh<<'\n';
        }
    }
    return 0;
}
```

---

