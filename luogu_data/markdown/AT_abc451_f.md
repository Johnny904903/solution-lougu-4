# AT_abc451_f [ABC451F] Make Bipartite 3

- 难度：提高+/省选−（difficulty=4）
- 标签：并查集, 启发式合并
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc451_f

## 题目描述

有一个无向图 $ G $，它有 $ N $ 个顶点和 $ 0 $ 条边，顶点的编号从 $ 1 $ 到 $ N $。

给定 $ Q $ 个查询。在第 $ i $ 个查询中，向图 $ G $ 中添加一条连接顶点 $ u_i $ 和顶点 $ v_i $ 的边。

在处理完每个查询后的图 $ G $ 中，请判断是否可以将 $ G $ 的每个顶点涂成白色或黑色中的一种颜色，且满足以下条件；如果可行，则求出被涂成黑色的顶点数的最小可能值。

- 对于每一条边，其两端的顶点都被涂上了不同的颜色。

## 输入格式

输入以以下形式从标准输入中给出。

> $ N $   $ Q $   $ u_1 $   $ v_1 $   $ u_2 $   $ v_2 $   $ \cdots $   $ u_Q $   $ v_Q $。

## 输出格式

请输出 $ Q $ 行。

在第 $ i $ 行中，输出处理完第 $ i $ 个查询后的图 $ G $ 的以下数值。

- 如果存在满足条件的涂色方式，则输出黑色顶点的最小可能数量。
- 如果不存在满足条件的涂色方式，则输出 $ -1 $。

## 样例

### 样例输入 #1

```text
4 4
1 2
2 3
3 4
1 3
```

### 样例输出 #1

```text
1
1
2
-1
```

### 样例输入 #2

```text
10 10
1 10
6 7
2 7
4 9
5 9
6 10
7 8
2 5
3 4
8 10
```

### 样例输出 #2

```text
1
2
2
3
3
3
3
4
4
4
```

## 提示

### 示例说明 1

在处理完第 $1$、$2$、$3$ 个查询后，仍存在满足条件的涂色方式。

例如，在处理完第 $ 3 $ 个查询后，可以将顶点 $ 1, 2, 3, 4 $ 分别涂成 `白`、`黑`、`白`、`黑`。此时被涂成 `黑` 的顶点数量较少，不存在满足条件的涂色方案，因此应输出 $ 2 $。

在处理完第 $4$ 个查询后，无法满足条件地进行涂色。因此，请输出 $-1$。

### 限制条件

- $ 2 \le N \le 2 \times 10^5 $。
- $ 1 \le Q \le 2 \times 10^5 $。
- $ 1 \le u_i < v_i \le N $。
- $ (u_i, v_i) \ne (u_j, v_j) \ (i \ne j) $。
- 所有输入的值均为整数。

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT_abc451_f [ABC451F] Make Bipartite 3 题解

- 作者：Zskioaert1106（UID 1072502）
- 发布时间：2026-03-29 08:11
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/cxa7ay4p

好险，赛时差点就写完了。

题目传送门：[AT_abc451_f [ABC451F] Make Bipartite 3](https://www.luogu.com.cn/problem/AT_abc451_f)

### 题意简述

有一个 $n$ 个点的图，初始没有边，每次操作增加一条无向边，你需要实时判断它是不是二分图。

即：给这 $n$ 个点都染成黑或白色，可以使得每条边两端的点颜色都不同。如果能，输出最少需要染多少个黑色。

### 题目分析

首先，不同连通块之间的颜色互不干扰。

对于不同连通块之间的连边，会把它们合并成一个连通块。

对于一个连通块内的连边，如果这两个点颜色不同就毫无影响，如果颜色相同就无解了。因为一个连通块内的“相对颜色”（你白我黑或你黑我白）是固定的，此时及之后都输出 $-1$ 即可。

现在考虑如何维护连通块及点的信息。

定义 $c_x$ 为点 $x$ 的（相对）颜色。在合并 $x$ 和 $y$ 分别所属的连通块 $f_x,f_y$ 时，如果 $c_x=c_y$，则需要将其中一个连通块的 $c$ 全部取反。

维护连通块可以用并查集。并查集同时再维护此时内部 $c_x=1$ 的点数 $s_{f_x}$，以及集合里所有的元素。合并连通块时，将其中一个里的所有元素转到另一个里面，并将原集合清空即可。

对于维护当前答案 $ans$，显然其是所有连通块，$\min(s_i,siz_i)$ 之和。因此合并连通块时，将 $\min(s_{f_x},siz_{f_x})$ 和 $\min(s_{f_y},siz_{f_y})$ 减去，将 $f_x$ 合并进 $f_y$ 后，再加上新的 $\min(s_{f_y},siz_{f_y})$ 即可。

那时间复杂度怎么保证呢？

我们可以用**启发式合并**。其实在这之前我根本没写过启发式合并，但是不要紧，启发式合并就是如果在合并两个集合时需要遍历其中一个，那么总是遍历大小较小的，总时间复杂度可以控制在 $O(n \log n)$。

因为我们已经维护 $siz$ 了，所以在将 $f_x$ 合并进 $f_y$ 之前，判断一下如果 $siz_{f_x}>siz_{f_y}$，交换 $x,y$ 就行。

综上，我们的做题思路就结束了。

|  | $f_x = f_y$ | $f_x \neq f_y$ |
|:-:|:-:|:-:|
| $c_x = c_y$ | 无解，后面全输出 $-1$ | 无事发生 |
| $c_x \neq c_y$ | 正常合并 | 将 $x$ 全部取反再合并 |

总时间复杂度 $O(n \log n + m \alpha(n))$

### 代码实现

```cpp
#include<iostream>
#include<vector>
using namespace std;
constexpr int N=200005;
int n,m,x[N],y[N],f[N],s[N],ans;
vector<int>v[N];
bool col[N];
int find(int x){
	if(f[x]!=x)f[x]=find(f[x]);
	return f[x];
}
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		f[i]=i;
		v[i].push_back(i);
	}
	while(m--){
		int x,y;
		cin>>x>>y;
		find(x);
		find(y);
		if(f[x]==f[y]){
			if(col[x]==col[y]){
				for(int i=0;i<=m;i++)cout<<"-1\n";
				return 0;
			}
		}
		else{
			ans-=min(s[f[x]],(int)v[f[x]].size()-s[f[x]])
				+min(s[f[y]],(int)v[f[y]].size()-s[f[y]]);
			bool p=(col[x]==col[y]);
			if(v[f[x]].size()>v[f[y]].size())swap(x,y);
			for(int i:v[f[x]]){
				if(p)col[i]=!col[i];
				v[f[y]].push_back(i);
			}
			if(p)s[f[x]]=v[f[x]].size()-s[f[x]];
			v[f[x]].clear();
			s[f[y]]+=s[f[x]];
			ans+=min(s[f[y]],(int)v[f[y]].size()-s[f[y]]);
			f[f[x]]=f[y];
		}
		cout<<ans<<'\n';
	}
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc451/submissions/74516220)。

---

### 题解 2：题解：AT_abc451_f [ABC451F] Make Bipartite 3

- 作者：IcyDragon（UID 1178907）
- 发布时间：2026-03-31 12:44
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/afgtzk7f

## 思路

一张图是否是二分图，取决于它有没有奇环。

若图在某次操作中就不是二分图了，那么以后加入新边之后，它就更不可能是二分图了，后面的操作全部输出 $-1$。

如果图是一个二分图，那么它就有许多连通块，每次操作都只是合并，考虑用带权并查集维护。

对于每一个连通块，我们记录两种颜色的数量 $p$ 和 $q$，那么它对答案的贡献就是 $\min{p,q}$。

在合并两点 $u,v$ 时

:::info[若 $u,v$ 处于不同集合]{open}
我们设 $S$ 等于 $u,v$ 到各自根节点的距离，那么连通它们之间的便后，它们根节点的距离就为 $S+1$。

- 若 $S+1$ 是奇数，则它们的根节点应染**不同**的颜色，$p,q$ 应**交叉相加**；
- 若 $S+1$ 是偶数，则它们的根节点应染**相同**的颜色，$p,q$ 应**对应相加**。
:::

:::info[若 $u,v$ 处于相同的集合]{open}
由于 $u,v$ 之间已经存在一条路径，所以环长必须为偶数，否则答案不存在。我们必须保证 $u,v$ 到根节点距离奇偶性不同，否则会出现奇环，导致后面的答案全为 $-1$。
:::

## 代码

[记录](https://atcoder.jp/contests/abc451/submissions/74519521)

```cpp
#include<iostream>
using namespace std;

int f[200100],d[200100],p[200100],q[200100],ans;

int find(int x){
	if(f[x] == x){
		return x;
	}
	int t = find(f[x]);
	d[x] += d[f[x]];
	return f[x] = t;
}
bool merge(int x,int y){
	int _x=find(x),_y=find(y);
	if(_x == _y){
		return (d[x]-d[y])%2;
	}
	ans -= min(q[_x],p[_x]);
	ans -= min(q[_y],p[_y]);
	if((d[x]+d[y]+1)%2 == 0){
		p[_y] += p[_x];
		q[_y] += q[_x];
	}else{
		p[_y] += q[_x];
		q[_y] += p[_x];
	}
	ans += min(q[_y],p[_y]);
	d[_x] = -d[x]+1+d[y];
	f[_x] = _y;
	return true;
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int n,q,u,v;
	cin>>n>>q;
	for(int i = 1; i <= n; i++){
		f[i] = i;
		p[i] = 1;
	}
	while(q--){
		cin>>u>>v;
		if(!merge(u,v)){
			cout<<"-1\n";
			break;
		}else{
			cout<<ans<<'\n';
		}
	}
	if(q <= 0){
		return 0;
	}
	while(q--){
		cout<<"-1\n";
	}
	return 0;
}
```

---

### 题解 3：[Solution]「ABC451-F」Make Bipartite 3

- 作者：MindOnFeet_（UID 1784986）
- 发布时间：2026-03-29 08:42
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/tpk55dab

本文中的 $\oplus$ 均表示异或运算。

注意到操作中出现连边，考虑使用并查集解决。但此题不仅要求连通性，还要有颜色关系的信息。所以此题使用带权并查集。

我们定义 $rel_u$ 为 $u$ 与其所在集合的根的颜色关系，$rel_u=0$ 表示同色，反之为异色。$c_u$ 为节点 $u$ 的颜色。$cnt_{u,0}$ 为 $u$ 点所在集合黑点数量，$cnt_{u,1}$ 为白点数量。

接下来重点考虑加边操作，每次加一条边 $(u,v)$，先找到 $u$ 和 $v$ 所在的集合的根 $ru$ 和 $rv$，以及记录它们和根的关系 $du$ 和 $dv$。下面分成两类来计算。
- 若 $ru=rv$，即两个点属于一个集合，故根是相等的。若 $du\oplus dv=0$，此时两个点和一个根的关系都相同，故这个两点的颜色也必然相同。矛盾。否则可行。
- 若 $ru\ne nv$，那么需要合并这两个集合。令 $ru$ 和 $rv$ 的关系为 $d$。要使得 $c_u\oplus c_v =1$，则需要 $du \oplus d \oplus dv =1$，左右两边同时异或 $du\oplus dv$，得到 $d=du\oplus dv \oplus 1$。得到了 $d$ 的值，我们就可以进行合并。先令 $rel_{rv}=d$，接下来更新 $cnt$ 数组：
  - 若 $d=0$，则：
    $$cnt_{ru,0}=cnt_{ru,0}+cnt_{rv,0}$$
    
    $$cnt_{ru,1}=cnt_{ru,1}+cnt_{rv,1}$$
  - 若 $d=1$，则：
    $$cnt_{ru,0}=cnt_{ru,0}+cnt_{rv,1}$$
    
    $$cnt_{ru,1}=cnt_{ru,1}+cnt_{rv,0}$$

最后考虑答案是什么。由于把图中的点的颜色全部翻转不影响结果，要求黑点个数的最小值，这次操作增加的值应该为 $\min(cnt_{ru,0},cnt_{ru,1})$。可以拿一个变量累加。

参考代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5;
int n,Q,fa[N],rel[N],cnt[N][2],sz[N],sum,u,v;
bool ok=1;
int find(int x){
    if(fa[x]==x) return x;
    int root=find(fa[x]);
    rel[x]^=rel[fa[x]];
    fa[x]=root;
    return root;
}
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>Q;
    for(int i=1;i<=n;++i) fa[i]=i,rel[i]=0,cnt[i][0]=1,cnt[i][1]=0,sz[i]=1; // 初始化并查集
    while(Q--){
        cin>>u>>v;
        if(!ok){cout<<"-1\n"; continue;} // 如果前面已经无法完成染色，再添加边也不可能完成。
        int ru=find(u),rv=find(v);
        int du=rel[u],dv=rel[v];
        if(ru==rv){
            if((du^dv)!=1) ok=0,cout<<"-1\n";
            else cout<<sum<<'\n';
        }else{
            int d=du^dv^1;
            int mn1=min(cnt[ru][0],cnt[ru][1]);
            int mn2=min(cnt[rv][0],cnt[rv][1]);
            sum-=mn1+mn2; // 先减去以前的，再合并
            if(sz[ru]<sz[rv]) swap(ru,rv);
            fa[rv]=ru;
            rel[rv]=d;
            if(d==0) cnt[ru][0]+=cnt[rv][0],cnt[ru][1]+=cnt[rv][1];
            else cnt[ru][0]+=cnt[rv][1],cnt[ru][1]+=cnt[rv][0];
            sz[ru]+=sz[rv];
            sum+=min(cnt[ru][0],cnt[ru][1]);
            cout<<sum<<'\n';
        }
    }
    return 0;
}
```

---

### 题解 4：题解：ABC451F Make Bipartite 3（二分图 3）

- 作者：hlw7902（UID 970712）
- 发布时间：2026-03-30 21:30
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/xj6nw2vi

~~闲话：赛时没场切，赛后立马想到该做法，故写题解以记之。~~

并不难。这里提供一种启发式合并做法。
### 题意
有一个 $N$ 个顶点的无向图。初始无向图中没有边。

给出 $Q$ 次询问，每次向图中加一条无向边 $(u,v)$，询问这个图是否为二分图。若不是，输出 $-1$；否则输出将其二分图染色的最少黑色点数。

### 分析与思路
看到题目，我们不难想到用并查集来维护每个连通块，每次查询时进行相应的并查集合并。我们预先开 $N$ 个 vector，存储在以 $i$ 为根的连通块中的节点，并维护每个节点的颜色 $col_i$。每次查询可分为两种情况。

#### Case 1
$u$ 与 $v$ 在同一个连通块上。此时，若两个节点颜色相同，则说明出现了奇环，该图不为二分图，输出 $-1$；否则该次操作对答案无影响，直接输出即可。若已经出现奇环（输出 $-1$），易得在后面的操作中图将永远保持在非二分图的状态，因此后面的询问可以无脑全输出 $-1$。

#### Case 2
$u$ 与 $v$ 在不同的连通块上。此时，若 $col_u\neq col_v$，那直接合并即可。若 $col_u=col_v$，则按理说应该将 $u$ 与 $v$ 中某个连通块中每个节点的 $col_i$ 取反。但是，单纯地合并最坏可以达到 $\Omicron(N^2)$，直接炸掉。怎么办呢？

这时就要说到**启发式合并**了。我们可以维护连通块大小 $siz_i$，每次合并时，**将大小较小的块向较大的块合并**，这样可以极大地优化时间至 $\Omicron(N\log N)$。不妨令合并的两个块中 $siz_u\leq siz_v$，合并后的块大小为 $siz_v'$，则显然 $2siz_u\leq siz_v'$。所以可以发现每次合并会让 $siz_u$ **至少乘以** $2$，因此合并的时间复杂度平均下来为 $\Omicron(\log N)$。这样，每次合并时只需将对应的 vector 也合并，**暴力修改**相应的 $col_i$ 即可。

### 时间复杂度
$\Omicron(N\log N)$，可以通过。
### AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2e5+10;
int n,m,f[N],cnt[N],sum,siz[N];  //cnt记录黑点的数量
vector<int> vec[N];
bool col[N];
int find(int u){
	if(u!=f[u])f[u]=find(f[u]);
	return f[u];
}
int main(){
	cin>>n>>m;
    bool fg=0;
	for(int i=1;i<=n;i++)siz[i]=1,f[i]=i,vec[i].push_back(i);
	for(int i=1,u,v;i<=m;i++){
		cin>>u>>v;
		if(fg){
			cout<<"-1\n";continue;
		}
		int fu=find(u),fv=find(v);
		if(fu==fv){
			if(col[u]==col[v]){
				cout<<"-1\n";
				fg=1;
			}
			else cout<<sum<<"\n";
		}else{
			if(siz[fu]<siz[fv])swap(fu,fv),swap(u,v);
			bool rev=0;
			if(col[u]==col[v])rev=1;
			for(int j:vec[fv]){
				col[j]^=rev;
				vec[fu].push_back(j);//将vector合并 
			}
			f[fv]=f[fu];
			sum-=min(cnt[fu],siz[fu]-cnt[fu]);
			sum-=min(cnt[fv],siz[fv]-cnt[fv]);
			siz[fu]+=siz[fv];
			if(rev)cnt[fu]+=(siz[fv]-cnt[fv]);//小细节：注意整体取反的情况中，合并时相应cnt也要取反 
			else cnt[fu]+=cnt[fv];
			sum+=min(cnt[fu],siz[fu]-cnt[fu]);
			vec[fv].clear();
			cout<<sum<<"\n";
		}
	}
	return 0;
}
```

---

### 题解 5：atabc451F

- 作者：xkaXingz（UID 665247）
- 发布时间：2026-03-29 18:23
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/h5dzdqbn

# Solution：

每次只加入一条边，那么已有连边的点构成一个个连通块。对于每个连通块，如果存在合法的染色方式，那么有且只有两种不同的染色方式，且其中一种中一个点的颜色是另一种中同一个点颜色的取反。因为对一个连通块：当其中一个点被染色后，和它相邻的点的颜色也确定了，不断传递下去，整个连通块的每个点的颜色也被确定了，而第一个点只有两种初始染色情况，因而结论得证。那么答案就是把每一个连通块中颜色数较少的那一个颜色（把该颜色当成黑色）的数量加起来。设 $cnt_{x,i}$ 为连通块 $x$ 中颜色为 $i$ 的点的数量，连通块集合为 $S$，那么答案就为 $\sum_{x\in S} \min (cnt_{x,0},cnt_{x,1})$。

考虑使用并查集维护连通块。于是我们可以按照规则先对加入进来的点染色，如果产生了矛盾，就尝试修改，如果无法修改，说明没有解，输出 $-1$ 即可。具体分两种情况：

- 连边的两个点位于同一个连通块中。如果这两个点的颜色相同，那么必定产生矛盾，直接输出 $-1$。
- 连边的两个点位于不同的连通块中，又分三种情况讨论：

   - 这两个点都是第一次连边，那么随便赋一个值，连接连通块并更新答案和 $cnt$ 即可。
   
   - 其中一个点是第一次连边，那么把它的颜色赋值为另一个点取反，连接连通块并更新答案和 $cnt$ 即可。

   - 两个点都不是第一次连边，如果这两个点颜色不同，连接连通块并更新答案和 $cnt$ 即可；否则需要修改颜色。考虑暴力修改颜色，设两个连通块点数和为 $x$，较小的那一个连通块点数一定不超过 $\frac{x}{2}$，且每次最多只合并两个连通块，逆向思维一下就是把整体连通块分割成两个连通块，如果每次让更小的连通块被修改，那么就可以保证总时间复杂度不超过 $O(m\alpha(n) \log n) $。修改完后更新答案和 $cnt$ 即可。

于是所有情况讨论完毕。

# Code：

```cpp
#include<bits/stdc++.h>
using namespace std;
vector<int>a[200010];
int n,q,fa[200010],siz[200010],col[200010],cnt[200020][3];
int fid(int x){
	if(fa[x]==x) return x;
	return fa[x]=fid(fa[x]);
} 
void mer(int x,int y){
	x=fid(x);y=fid(y);
	if(x==y) return;
	fa[y]=x;
	siz[x]+=siz[y];
}
int main(){
	scanf("%d%d",&n,&q);
	int ff=1;
	int ans=0;
	for(int i=1;i<=n;i++) fa[i]=i,a[i].push_back(i),siz[i]=1;
	while(q--){
		if(!ff){
			puts("-1");
			continue; 
		}
		int u,v;scanf("%d%d",&u,&v);
		int x=fid(u),y=fid(v);
		if(x==y){
			if(col[u]==col[v]){
				ff=0;
				puts("-1");
				continue;
			}
		}else{
			if(siz[x]<siz[y]) swap(x,y),swap(u,v);
			if(siz[x]==1){
				mer(x,y);
				col[u]=1;
				cnt[x][0]++;cnt[x][1]++;
				a[x].push_back(v); 
				ans++;
			}else if(siz[y]==1){
				col[v]=col[u]^1;
				ans-=min(cnt[x][0],cnt[x][1]);
				cnt[x][col[v]]++;
				ans+=min(cnt[x][0],cnt[x][1]);
				mer(x,y);
				a[x].push_back(v);
			}else{
				ans-=min(cnt[x][0],cnt[x][1]);
				ans-=min(cnt[y][0],cnt[y][1]);
				mer(x,y); 
				int b=col[u],c=col[v];
				for(int i=0;i<a[y].size();i++){
					a[x].push_back(a[y][i]);
					if(b==c){
						col[a[y][i]]^=1;
					}
					cnt[x][col[a[y][i]]]++;
				}
				a[y].clear();	
				ans+=min(cnt[x][0],cnt[x][1]);
			}
		}
		printf("%d\n",ans);
	}
	return 0;
} 
```

---

### 题解 6：题解：AT_abc451_f [ABC451F] Make Bipartite 3

- 作者：Qiuliyang（UID 1303297）
- 发布时间：2026-03-31 09:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3n2lcusr

# 题解：AT_abc451_f [ABC451F] Make Bipartite 3

## 思路

### 唯一性
不难发现，每个联通块的染色情况是唯一的。即联通块的答案贡献为 $\min(minn,sz-minn)$，其中 $minn$ 是与根节点同色的节点个数，$sz$ 为联通块大小 。

### 答案
不难发现，总的答案就是每个联通块的答案相加。

### 维护
我们可以给每个加边操作分成两种情况。

一种是两点在同一联通块内。判断两点是否颜色不同即可。

另一种是两点不在同一联通块内，这时我们要合并联通块及其答案，注意这时是一定可行的。

### 数据结构
我们使用带权并查集即可。

一个节点到其联通块根节点的距离为奇数代表它与联通块根节点不同色。

我们再在联通块根节点维护一个值表示这个联通块与根节点同色的节点个数。

合并、查询等都是简单的。

## AC code
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,q,color[200005],w[200005],fa[200005],dep[200005],sz[200005],minn[200005],ans;
bool vis[200005];
pair<int,int> find(int x)
{
	if(fa[x] == x) return {x,0};
	pair<int,int> res = find(fa[x]);
	return {res.first,res.second+w[x]};
}
bool merge(int x,int y)
{
	pair<int,int> fx = find(x),fy = find(y);
	if(fx.first == fy.first) return fx.second%2 != fy.second%2;
	if(dep[fx.first] < dep[fy.first]) swap(fx,fy);
	fa[fy.first] = fx.first;
	if(dep[fx.first] == dep[fy.first]) dep[fx.first]++;
//	if(x == 1 && y == 3) cout << fx.first << " " << fx.second << " " << fy.first <<" " << fy.second << endl;
	ans -= min(minn[fx.first],sz[fx.first]-minn[fx.first]) + min(minn[fy.first],sz[fy.first]-minn[fy.first]);
	sz[fx.first] += sz[fy.first];
//	if(x == 1 & y == 3) cout <<ans << endl;
	if(fx.second%2 == fy.second%2)
	{
		w[fy.first] = 1;
		minn[fx.first] = minn[fx.first]+sz[fy.first]-minn[fy.first];
//		minn[fx.first] = min(minn[fx.first],sz[fx.first]-minn[fx.first]);
	}
	else
	{
		minn[fx.first] = minn[fx.first]+minn[fy.first];
//		minn[fx.first] = min(minn[fx.first],sz[fx.first]-minn[fx.first]);
	}
	ans += min(minn[fx.first],sz[fx.first]-minn[fx.first]);
	return true;
}
int main()
{
	cin >> n >> q;
	for(int i = 1; i <= n; i++)
	{
		fa[i] = i;
		sz[i] = 1;
	}
	bool flag = true;
	while(q--)
	{
		int u,v;
		cin >> u >> v;
		if(!merge(u,v)) flag = false;
		if(!flag) cout << -1 << endl;
		else cout << ans << endl;
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc451_f [ABC451F] Make Bipartite 3

- 作者：Shellchen（UID 935896）
- 发布时间：2026-03-31 16:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8yilh27m

看到黑白染色 + 动态加边容易想到扩展域并查集。

每个结点分成两个，一个黑结点，一个白结点。每个连通块维护有几个黑结点和有几个白结点。很明显，一个连通块的贡献就是这两个值的 $\min$。

那么对所有的连通块求和就行了吗？其实会发现，每个连通块都会有一个对称的连通块（黑点与白点互换），并且它们的贡献显然是相等的，所以求和后要除以 $2$。

另外，显然不用担心对称连通块和自身是同一个，因为一个结点的黑部分和白部分合并起来意味着无法染色，直接无解就是了。

因为我懒得粘代码所以 [Submission](https://atcoder.jp/contests/abc451/submissions/74480829)。

---

### 题解 8：题解：AT_abc451_f [ABC451F] Make Bipartite 3

- 作者：cheng2010（UID 1045879）
- 发布时间：2026-03-31 16:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n055a9yf

简单题。

考虑怎么做。

简单的想法是暴力维护每个点的颜色，初始为 $0$。

每次连边如果在一个连通块里，就判断颜色是否相同，相同就是出现了偶环。否则不用管。

如果不在一个连通块，那就启发式合并，暴力改小的那个连通块的颜色。

考虑维护每个联通块 $x$ 中 $1$ 的数量 $c_x$ 和大小 $siz_x$，答案显然就是 $\sum \min (c_x,siz_x-c_x)$，于是做完了，复杂度 $O(n \log n)$。

:::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+7;
int n,q;
int col[N];
int ans;
int fa[N];
int siz[N];
inline int Find(int x)
{
	return x==fa[x]?x:fa[x]=Find(fa[x]);
}
vector<int>edge[N];
int vis[N];
int now;
int cc[N];
inline void dfs(int x,int lst,int to)
{ 
	vis[x]=now;
	col[x]=(lst^1);
	if(col[x])cc[to]++;
	for(int v:edge[x])
	{
		if(vis[v]==now)continue;
		dfs(v,col[x],to);
	}
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>q;
	for(int i=1;i<=n;i++)fa[i]=i,siz[i]=1;
	while(q--)
	{
		now++;
		int x,y;
		cin>>x>>y;
		if(ans==-1)
		{
			cout<<"-1\n";
			continue;
		}
		if(Find(x)==Find(y))
		{
			if(col[x]==col[y])
			{
				ans=-1;
				cout<<"-1\n";
				continue;
			}
		}
		else
		{
			int xx=Find(x),yy=Find(y);
			ans=ans-min(cc[xx],siz[xx]-cc[xx])-min(cc[yy],siz[yy]-cc[yy]);
			if(siz[xx]>siz[yy])swap(x,y),swap(xx,yy);
			dfs(x,col[y],yy);
			fa[xx]=yy;
			edge[x].push_back(y);
			edge[y].push_back(x);
			siz[yy]+=siz[xx];
			ans+=min(cc[yy],siz[yy]-cc[yy]);
		}
		cout<<ans<<'\n';
	}
}
```
:::

---

### 题解 9：题解：AT_abc451_f [ABC451F] Make Bipartite 3

- 作者：Expert_Dream（UID 768530）
- 发布时间：2026-03-31 06:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nappzkpq

比较简单并查集题。

它实际上是维护多个二分图集合，我们可以考虑并查集维护同侧的节点，例如 $(a,b)$ 和 $(b,c)$ 两条边，则维护 $a,c$ 在左侧并查集，然后 $b$ 在右侧。而一个二分图，他左侧的并查集，会唯一的映射一个右侧的并查集，合并的时候维护即可。

令一个点 $u$ 的映射另一侧的集合为 $e_u$。

考虑将加入一个 $(u,v)$ 边，那么必定是 $u$ 和 $v$ 不在同一侧。那么这个时候将 $e_u$ 与 $v$ 合并做并查集，$e_v$ 与 $u$ 做并查集。然后维护一侧并查集的大小。然后这个二分图集合贡献就是 $\min(\text{leftsize},\text{rightsize})$。你在合并前，减掉两个集合贡献，合并后再加上。就可以做到答案的维护。

---

### 题解 10：题解：AT_abc451_f [ABC451F] Make Bipartite 3

- 作者：David_H_（UID 238981）
- 发布时间：2026-03-31 13:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rtk08krt

## 题意

有一个无向图 $G$ ，其中有 $N$ 个顶点，编号为 $1$ 到 $N$ ，边数为零。给定 $Q$ 次查询，每次查询将无向边 $(u_i,v_i)$ 添加到图 $G$ 中。

在处理完每个查询后，如果可以将 $G$ 的每个顶点染成白色或黑色，从而满足每条边的两个端点都有不同的颜色，输出黑色结点的最少数目。

## 思路

似乎种类并查集就能做？没必要带权我觉得。

我们发现边之间不能用相同的颜色和种类并查集特别像，所以我们直接思考能不能种类并查集解决。然后发现要我们输出黑色结点的最少数目，因此我们每个组里面统计一下矛盾的对数。规定 $> n$ 的和 $\leq n$ 的是两大类（亦即必须涂不同颜色的），因此我们每一次先回滚这一个组内的，然后统计新的组里面的矛盾就好了。

记得除以 2，因为同样的矛盾会被计算 2 次（即 $(u,v+n)$ 与 $(u+n,v)$ 两次）。换言之一个相同的组会被统计两次。

## Code

```cpp
#include <bits/stdc++.h>

using namespace std;

#define all(x) begin(x), end(x)
#define sz(x) (int) (x).size()

using i64 = long long;
using u64 = unsigned long long;
using i128 = __int128_t;
using u128 = __uint128_t;
using pii = pair<int, int>;
using vi = vector<int>;
using usi = unordered_set<int>;

class dsu {
    int n;
    vi fa;
    vi siz;
    vi cnt;
    int b;

  public:
    dsu(int n)
        : n(n), fa(n + 1 << 1, 0), siz(n + 1 << 1, 1), cnt(n + 1 << 1, 0),
          b(0) {
        iota(all(fa), 0);
        for (int i = n + 1; i <= 2 * n; i++)
            cnt[i] = 1;
    }
    int find(int x) { return x == fa[x] ? x : fa[x] = find(fa[x]); }
    bool same(int x, int y) { return find(x) == find(y); }
    bool connected() { return n == 1; }
    int get() { return b >> 1; }
    void merge(int x, int y) {
        x = find(x), y = find(y);
        if (x == y)
            return;
        if (siz[x] > siz[y])
            swap(x, y);
        b -= min(siz[y] - cnt[y], cnt[y]);
        b -= min(siz[x] - cnt[x], cnt[x]);
        fa[x] = y;
        siz[y] += siz[x];
        cnt[y] += cnt[x];
        b += min(siz[y] - cnt[y], cnt[y]);
        n--;
    }
};

int main() {
    cin.tie(nullptr)->sync_with_stdio(false);
    int n;
    cin >> n;
    dsu uf(n);
    int q;
    cin >> q;
    bool ok = true;
    while (q--) {
        int u, v;
        cin >> u >> v;
        if (uf.same(u, v))
            ok = false;
        if (!ok) {
            cout << -1 << '\n';
            continue;
        }
        uf.merge(u, v + n);
        uf.merge(u + n, v);
        cout << uf.get() << '\n';
    }
    return 0;
}
```

---

