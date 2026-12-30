# AT_arc225_c [ARC225C] K Spanning Tree

- 难度：提高+/省选−（difficulty=4）
- 标签：并查集, 凸完全单调性（wqs 二分）, 生成树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc225_c

## 题目描述

给定一个简单连通无向图 $G$ ，包含 $N$ 个顶点和 $M$ 条边。第 $i$ 条边连接顶点 $a_i$ 和 $b_i$，权重为 $c_i$。每条边的权重要么是 $0$，要么是 $1$。

给定一个非负整数 $K$。请判断是否存在一棵 $G$ 的生成树，使得生成树所包含的边的权值之和恰好等于 $K$，如果存在，输出一种满足要求的生成树。

共给出 $T$ 组测试数据；请依次解决每组数据。

## 输入格式

输入按以下格式给出：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每组数据格式如下：

> $N$ $M$ $K$  
> $a_1$ $b_1$ $c_1$  
> $a_2$ $b_2$ $c_2$  
> $\vdots$  
> $a_M$ $b_M$ $c_M$

## 输出格式

输出 $T$ 行，第 $i$ 行为该测试用例的答案。

如果不存在满足条件的生成树，输出 `-1`。

否则，设 $x_1, x_2, \cdots, x_{N-1}$ 是该生成树所用的边的编号，请以如下格式输出：

> $x_1$ $x_2$ $\cdots$ $x_{N-1}$

$ x_1, x_2, \cdots, x_{N-1}$ 的顺序任意。这里的编号是指在每组输入中的边的编号。如果有多种选择，输出任意一种都可。

## 样例

### 样例输入 #1

```text
2
4 5 2
1 2 0
1 3 0
2 3 0
4 2 1
4 3 1
4 4 1
1 2 1
2 3 1
2 4 1
3 4 0
```

### 样例输出 #1

```text
1 4 5
-1
```

## 提示

### 样例解释 1

对于第一组数据，选择第 $1,4,5$ 条边组成的图构成一棵生成树，且这些边的权值和为 $2$，满足条件。

类似地，输出如 `2 4 5` 或 `4 1 5` 也是可行的。

对于第二组数据，该图任意生成树边权之和都无法为 $1$。

### 数据范围

- $1 \le T \le 10^5$
- $2 \le N \le 2\times 10^5$
- $N-1 \le M \le \min\left(\frac{N(N-1)}{2}, 2\times 10^5\right)$
- $0 \le K \le N-1$
- $1 \le a_i, b_i \le N$
- $c_i=0$ 或 $c_i=1$
- 图 $G$ 保证简单且连通。
- 所有测试用例的 $N$ 之和不超过 $2\times 10^5$。
- 所有测试用例的 $M$ 之和不超过 $2\times 10^5$。
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_arc225_c [ARC225C] K Spanning Tree

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-07-24 18:46
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7ikfx6dc

这个题其实算有趣的？wqs 二分大炮打蚊子了。

---

边集太大了考虑压缩图。

我们猜测只有两个色的一个生成树上的边是有用的。

显然因为生成树的性质有把边集任意砍开划分都一定有恰好一个边把这两个边集给连起来。

所以我们只保留生成树是一定可行的。

把这两个树复合出来的图的割边给强行选上，为什么会有割边呢？因为可能有一种颜色的生成树并不存在，拼尽全力也只能变成森林。

如果割边都违反限制了，但这个是必选的，所以必然无解。

然后剩下的部分，任意添加边直到限制被满足，后面再任意添加另一个颜色的边把树构造完整即可。

注意如果剩下的部分选满目标颜色都达不到目标是无解的。

时间复杂度线性，被 corner case 挂两发，那咋办。

```cpp
int fa1[200005];
int fa2[200005];
int fa[200005];
int find(int x){
    return x==fa[x]?x:fa[x]=find(fa[x]);
}
int find1(int x){
    return x==fa1[x]?x:fa1[x]=find1(fa1[x]);
}
int find2(int x){
    return x==fa2[x]?x:fa2[x]=find2(fa2[x]);
}
struct fish{
    int id,u,v;
};
vector<fish>v1,v2;
vector<int>use;
inline void solve(){
    use.clear();
    v1.clear();
    v2.clear();
    int n,m,k;
    cin>>n>>m>>k;
    for(int i=1;i<=n;i++)
    fa[i]=fa1[i]=fa2[i]=i;
    for(int i=1;i<=m;i++){
        int u,v,c;
        cin>>u>>v>>c;
        if(c){
            if(find1(u)!=find1(v)){
                v1.push_back({i,u,v});
                fa1[find1(u)]=find1(v);
            }
        }else{
            if(find2(u)!=find2(v)){
                v2.push_back({i,u,v});
                fa2[find2(u)]=find2(v);
            }
        }
    }
    vector<fish>ve;
    for(fish i:v1)
    if(find2(i.u)!=find2(i.v))
    use.push_back(i.id),fa[find(i.u)]=find(i.v),fa2[find2(i.u)]=find2(i.v);
    else ve.push_back(i);
    if(use.size()>k){
        cout<<"-1\n";
        return;
    }
    for(fish i:ve)
    if(use.size()<k)
    use.push_back(i.id),fa[find(i.u)]=find(i.v);
    if(use.size()!=k){
        cout<<"-1\n";
        return;
    }
    for(fish i:v2)
    if(find(i.u)!=find(i.v))
    use.push_back(i.id),fa[find(i.u)]=find(i.v);
    sort(use.begin(),use.end());
    for(int i:use)cout<<i<<' ';
    cout<<'\n';
}
// 虽然从莫妮卡喉咙里已经传出「啊啾……噫噎～……」这种有如濒死青蛙的哀嚎声，菲利克斯还是没有停止赞扬。
```

---

### 题解 2：题解：AT_arc225_c [ARC225C] K Spanning Tree

- 作者：CommandSR（UID 844860）
- 发布时间：2026-09-02 14:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0hfd2xly

## Solution

我们先考虑加入最少的 $1$ 边，然后再用剩下的 $1$ 边换 $0$ 边。

首先求出一棵最小生成树，这个上面的 $1$ 边是必须加的，相当于“割边”。

如果“割边”的数量已经大于 $k$，无解。

然后考虑用 $1$ 边换掉原来的 $0$ 边。具体地，先把所有的割边加上，然后剩下的 $1$ 边如果没有和现有的 $1$ 边构成环，就把它加上，直到用完 $1$ 边或者权值达到 $k$ 为止。

若最后权值不足 $k$ 无解。

此时权值满足了条件，但是图不一定连通，我们用 $0$ 边尽可能使图连通。

如果最后图不连通无解。

**[Code](https://atcoder.jp/contests/arc225/submissions/78895726)**

---

### 题解 3：题解：AT_arc225_c [ARC225C] K Spanning Tree

- 作者：yedalong（UID 1237680）
- 发布时间：2026-07-25 12:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tp4mc84m

挺有趣的一道并查集题目。

由于图保证连通，所以必定找得出任意一棵生成树。

我们可以按照 Kruskal 的思路，优先使用边权为 $1$ 的边。

这时候我们数一数用的 $1$ 边的数量，如果小于 $k$ 的话一定无解。

接下来考虑用一些 $0$ 替换掉 $1$，原则是能替换就替换，并且这样是最优的。

如何判断能否替换呢？我们发现初始的生成树随便加上一条 $0$ 边必定会出现环，要求就是这个环上还有 $1$ 边，给它换掉就可以了。

思路是挺简单，具体该如何实现呢？我们考虑再使用一个并查集，不同的是，这个并查集里面专门用来存 $0$ 边，在第二遍扫 $0$ 边的时候，我们发现如果在这个并查集中 $u$ 和 $v$ 不连通，则说明这个环上一定有 $1$ 边，我们先在这个并查集中合并一下 $u$ 和 $v$，然后扫完所有 $0$ 边确保当前的 $1$ 边数量刚好等于 $k$，如果仍大于 $k$ 的话无解。接下来只需要考虑方案输出了。

存在第二个并查集中的 $0$ 边一定在方案中，接下来我们再再扫一遍 $1$ 边，不同的是这次使用的并查集是之前维护 $0$ 边所使用的并查集，这样能确保一定能构建得出合法的生成树。

具体实现可以参考一下代码。

:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
struct node{int u,v,w,id;}a[200005];
bool cmp(node a,node b){return a.w>b.w;}
int T,n,m,k,f[200005],u,v,w,ff[200005];
bool pd[200005];
int find(int x){return f[x]==x?x:f[x]=find(f[x]);}
int findd(int x){return ff[x]==x?x:ff[x]=findd(ff[x]);}
int main(){
	cin>>T;
	while(T--){
		memset(pd,0,sizeof pd);
		cin>>n>>m>>k;
		for(int i = 1;i<=m;i++) cin>>u>>v>>w,a[i]={u,v,w,i};
		sort(a+1,a+1+m,cmp);
		for(int i = 1;i<=n;i++) f[i]=ff[i]=i;
		for(int i = 1;i<=m;i++){
			int x=a[i].u,y=a[i].v;
			if(find(x)!=find(y)){
				f[find(x)]=find(y);
				if(a[i].w) k--;
				else ff[findd(x)]=findd(y),pd[a[i].id]=1;
			}
		}
		if(k>0){
			cout<<"-1\n";
			continue;
		}
		for(int i = m;i>=1;i--){
			int x=a[i].u,y=a[i].v;
			if(a[i].w) break;
			if(findd(x)!=findd(y)&&k){
				pd[a[i].id]=1;
				ff[findd(x)]=findd(y);
				k++;
			}
		}
		for(int i = 1;i<=m;i++){
			int x=a[i].u,y=a[i].v;
			if(!a[i].w) break;
			if(findd(x)!=findd(y)) pd[a[i].id]=1,ff[findd(x)]=findd(y);
		}
		if(k) cout<<"-1\n";
		else{
			for(int i = 1;i<=m;i++) if(pd[i]) cout<<i<<' ';
			cout<<'\n';
		}
		
	}
	return 0;
}

---

### 题解 4：arc225c 题解

- 作者：anke2017（UID 1076971）
- 发布时间：2026-07-19 22:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qvkzo4xl

注意到权值只有 $0,1$ 两种，不妨令边权为 $1$ 的为白边，为 $0$ 的为黑边。

考虑熟知结论。如果你做过 [P2619](https://www.luogu.com.cn/problem/P2619)，就知道如何得到带有最小权（这里的权和题目的权不一样）的恰有 $k$ 条白边的生成树。但是我们不需要最小权，所以我们随机赋权值即可。

:::success[[代码](https://atcoder.jp/contests/arc225/submissions/77679312)]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct edge{
	int u,v,w,z,id;
	bool operator <(const edge tmp)const{
		return w<tmp.w;
	}
	bool operator >(const edge tmp)const{
		return w>tmp.w;
	}
}e[1010101];
int fa[1010101];
#define find _find//防 c++20 重名
int find(int x){
	if(fa[x]==x)return x;
	return fa[x]=find(fa[x]);
}
int n,m;
int get_tree(){
	for(int i=1;i<=n;i++)fa[i]=i;
	int ans=0;
	for(int i=1;i<=m;i++){
		if(find(e[i].u)!=find(e[i].v)){
			ans+=e[i].w;
			fa[find(e[i].u)]=find(e[i].v);
		}
	}
	return ans;
}
int chosen[1010101];
int get_tree(int re){
	for(int i=1;i<=n;i++)fa[i]=i;
	int ans=0;
	for(int i=1;i<=m;i++){
		if(e[i].w==1)e[i].z+=re;
	}
	sort(e+1,e+1+m,[](edge a,edge b){return a.z<b.z;});
	int cnt=0;
	for(int i=1;i<=m;i++){
		chosen[i]=0;
		if(find(e[i].u)==find(e[i].v))continue;
		chosen[i]=1;cnt++;
		ans+=e[i].w;
		fa[find(e[i].u)]=find(e[i].v);
	}
	assert(cnt==n-1);
	for(int i=1;i<=m;i++){
		if(e[i].w==1)e[i].z-=re;
	}
	return ans;
}
signed main(){
	ios::sync_with_stdio(false);cin.tie(0);
	int t;cin>>t;
	while(t--){
		cin>>n>>m;
		int k;cin>>k;
		mt19937 rnd(time(0));
		for(int i=1;i<=m;i++){
			cin>>e[i].u>>e[i].v>>e[i].w;
			e[i].id=i;
			e[i].z=rnd();
		}
		sort(e+1,e+1+m,less<edge>());//第三个可省略
		int st=get_tree();
		sort(e+1,e+1+m,greater<edge>());
		int ed=get_tree();
		if(st<=k&&k<=ed){
			int l=-5e9,r=5e9;
			int flg=0;
			while(l<r-1){
				int mid=(l+r)>>1;
				int x=get_tree(mid);
				if(x==k){
					for(int i=1;i<=m;i++)if(chosen[i])cout<<e[i].id<<' ';
					cout<<'\n';
					flg=1;
					break;
				}
				else if(x<k)r=mid;
				else l=mid;
				
			}
			if(flg)continue;
			//绷，忘记构造出来也会到这了
			assert(false);//假做法最严厉的父亲
		}
		else cout<<"-1\n";
	}
	return 0;
}
//C 为什么看起来像求出最小生成树和最大生成树，然后判中间有没有 k 就行了
//因为边权就 0,1，所以我们可以先令一棵生成树 T 为最小生成树，然后每次比较它和最大生成树
//找一条最大生成树上的边 p，它在最小生成树上没有
//然后看一下，找一条 T+p 所生成的基环树上的边，权值为 0（如果没有就重新找一个 p，我不信了？）
//直接替换即可
//细节 t+p
//但是我们还要构造方案。。
//上面的生成树中，我们太极端了，要么尽可能选择权为 0 的边，要么尽可能选择权为 1 的边
//我们要选择一个折中的方案，
//我们考虑给所有边赋权值，然后就可以做什么在恰有 k 条边的情况下最小化权值啊什么的
//我们不要最小化权值，我们只要这棵树就好了
//调到最后发现是并查集挂了很难绷你知道吗。。
```
:::

---

### 题解 5：题解：AT_arc225_c [ARC225C] K Spanning Tree

- 作者：std__int64_t（UID 1713700）
- 发布时间：2026-07-29 22:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f8gs9ogt

好邪恶，嫌太累没打比赛，结果开赛 20min 胡出 ABC /fn，要哭了 /kk。

[题目传送门](https://www.luogu.com.cn/problem/AT_arc225_c)。

注意到边权值和为 $k$ 就是选了 $k$ 条边权为 $1$ 的边，因为图中的边权只有 $0$ 或 $1$。我们不妨把这种边叫做黑边，其他的边叫做白边。

如果你做过[这个题](https://www.luogu.com.cn/problem/P2619)的话你就知道可以求出最小的边权和，但是我们不需要知道边权和，于是我们考虑随机边权，这样的话我们在 `check` 函数中跑最小生成树得到的边就是答案。

然后我们要判断是否有解，这个是简单的。我们考虑求出黑边出现次数的范围，根据原图的 $1,0$ 的边跑出最小生成树和最大生成树，两棵树中的黑边数量，就是生成树中黑边数量的取值范围。证明是显然的，因为一种贪心是尽可能的放白边，另一种是尽可能放黑边。

---

### 题解 6：题解：AT_arc225_c [ARC225C] K Spanning Tree

- 作者：AnotherDream（UID 1208546）
- 发布时间：2026-07-25 15:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xpmpud33

出原题何意味。

## 思路
我们不难想到先加 $1$ 边至满足条件再加 $0$ 边。但是这个东西不能盲目的加。我们先加 $0$ 边，再加 $1$ 边，这样被加的 $1$ 边就是必选的边。构造方案的时候，先把这些必须加的加上，然后一直加 $1$ 边到满足条件，最后加 $0$ 边。  
做完了。

:::success[代码]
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
const int N = 2e5 + 10, M = 1e6 + 10;
struct edge {
	int u,v,w,id;
} a[N];
int n,m,k,T,f[N];
bool vis[N];
int find(int x) {
	return (f[x]==x?x:f[x]=find(f[x]));
}
inline bool cmp1(edge x,edge y) {
	return x.w<y.w;
}
inline bool cmp2(edge x,edge y) {
	return x.w>y.w;
}
inline void solve() {
	cin>>n>>m>>k;
	for(int i=1;i<=m;i++) {
		cin>>a[i].u>>a[i].v>>a[i].w;
		a[i].id=i;
		vis[i]=0;
	}
	for(int i=1;i<=n;i++) f[i]=i;
	sort(a+1,a+1+m,cmp1);
	int cnt=0;
	for(int i=1;i<=m;i++) {
		int u=a[i].u,v=a[i].v,w=a[i].w;
		if(find(u)!=find(v)) {
			f[find(u)]=find(v);
			cnt++;
			if(w==1) a[i].w=2;//必须加这些边
		}
	}
	if(cnt!=n-1) {
		cout<<-1<<endl;//没有MST
		return;
	}
	int sum=0;
	cnt=0;
	sort(a+1,a+1+m,cmp2);
	for(int i=1;i<=n;i++) f[i]=i;
	for(int i=1;i<=m;i++) {
		int u=a[i].u,v=a[i].v,w=a[i].w;
		if(w==2) {
			if(find(u)!=find(v)) f[find(u)]=find(v),cnt++,sum++,vis[i]=1;//必须加的
		}
		else if(w==0) {
			if(find(u)!=find(v)) f[find(u)]=find(v),cnt++,vis[i]=1;//为了建出树加的
		}
		else {
			if(find(u)!=find(v)) {
				if(sum<k) {
					cnt++,sum++;
					f[find(u)]=find(v),vis[i]=1;//为了满足条件加的
				}
			}
		}
	}
	if(cnt!=n-1||sum!=k) {
		cout<<-1<<endl;//没加够
		return;
	}
	for(int i=1;i<=m;i++) if(vis[i]) cout<<a[i].id<<" ";
	cout<<endl;
}
signed main() {
	fst;
	cin>>T;
	while(T--) solve();
	return 0;
}

```
:::

---

### 题解 7：题解 AT_arc225_c

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-07-20 23:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7czla2um

:::warning[闲话]
做这道题时被卡了。
:::

:::info[题目信息]
算法：图论，最小生成树，构造

kenkooo难度：$1733$

通过人数：$601$ / $1552$
:::

:::success[Hint1]
我们可以轻松地求出任意一棵生成树，思考如何求出其中 $1$ 最少的方案。
:::

:::success[Hint2]
最小生成树即可。
:::

:::success[Hint3]
如果此时 $1$ 的数量多于要求的数量，则无解。

否则，思考如何调整。
:::

:::success[Hint4]
断开一条 $0$ 边，添加一条 $1$ 边。

思考什么情况下存在断开方法。
:::

:::success[Hint5]
加入我们要断开 $u,v$ 的链接，合法当且仅当 $u$ 与 $v$ 之间的路径存在 $0$ 边。
:::

:::success[题解]
根据前边的提示，思路呼之欲出。

先求出一棵最小生成树。

保留其中的 $1$ 权边，去掉其中的 $0$ 权边。

依次考虑剩下的每一条 $1$ 权边，如果 $1$ 权边的数量未超过要求，且这条 $1$ 权边与已选择的 $1$ 权边未构成环，则将这条 $1$ 权边加入目前的生成树。

最后遍历每条 $0$ 权边，补全这棵生成树。
:::

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define N 200010
struct Bingchaji{
	int fa[N];
	void init(int n){
		for (int i=1; i<=n; i++) fa[i]=i;
	}
	int find(int x){return x==fa[x]?x:fa[x]=find(fa[x]);}
	bool connect(int u,int v){
		return find(u)==find(v);
	}
	void merge(int u,int v){
		u=find(u); v=find(v);
		if (u!=v) fa[u]=v; 
	}
}tr;
int u[N],v[N],w[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int t; cin>>t;
	while (t--){
		int n,m,k; cin>>n>>m>>k;
		for (int i=1; i<=m; i++){
			cin>>u[i]>>v[i]>>w[i];
		}
		vector <int> vc,lst;
		tr.init(n);
		for (int i=1; i<=m; i++){
			if (w[i]==0){
				if (!tr.connect(u[i],v[i]))tr.merge(u[i],v[i]);
			}
		}
		for (int i=1; i<=m; i++){
			if (w[i]==1){
				if (!tr.connect(u[i],v[i]))tr.merge(u[i],v[i]),vc.push_back(i);
				else lst.push_back(i);
			}
		}
		tr.init(n);
		if (vc.size()>k){
			cout<<"-1\n";
			continue;
		}
		for (auto i:vc) tr.merge(u[i],v[i]);
		for (auto x:lst){
			if (vc.size()==k) break;
			if (!tr.connect(u[x],v[x])) tr.merge(u[x],v[x]),vc.push_back(x);
		}
		if (vc.size()!=k){
			cout<<"-1\n";
			continue;
		}
		for (int i=1; i<=m; i++){
			if (w[i]==0){
				if (!tr.connect(u[i],v[i])){
					tr.merge(u[i],v[i]);
					vc.push_back(i);
				}
			}
		}
		if (vc.size()!=n-1){
			cout<<"-1\n";
			continue;
		}
		for (auto x:vc) cout<<x<<" ";
		cout<<"\n";
	}
} 
```
:::

---

### 题解 8：题解：AT_arc225_c [ARC225C] K Spanning Tree

- 作者：jung_le666（UID 1159387）
- 发布时间：2026-07-23 15:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bh6dzjpf

# AT_arc225_c [ARC225C] K Spanning Tree

## 题意

给定一个边权为 $0$ 或 $1$ 的图，问是否存在一个生成树使得边权和恰为 $K$，如存在需构造。

## 思路

下文称边权为 $1$ 的边为黑边，边权为 $0$ 的边为白边。

直接做是困难的。考虑先对每一条边分析。

容易发现白边可以随便加，我们不妨先把他们全用上，之后再删去一些使其构成不了树的边。

发现形成了若干个联通块，剩下的黑边有两种情况：两端在同一个白块内的、两端在不同白块内的。  
前者对连通性关系不大，于是我们可以暂时忽略。

把白块缩成一个点，就形成了一个边权全为 $1$ 的图，由于原图是联通的，现在也一定是联通的，那么我们直接取新图的一颗生成树即可。  
然后我们还原回原图，尽可能往里边加上黑边，直到边权足够，然后把白边加上即可。

最后是如何判无解。  
注意到“新图的一颗生成树”是必要的，而最小生成树就只用了这里面的黑边，所以这么做可以取到最小值。  
然后加边的过程中，边权变化在整数上是连续的，而此过程等同于 kruskal 求最大生成树（优先考虑边权较大的边），于是从最小生成树边权到最大生成树边权内的总权值均合法。  
事实上，超出此范围显然不合法（与最大最小矛盾），所以我们也解决了判定问题。

## code

```cpp
#include<bits/stdc++.h>
#define ll long long
#define MAXN 200000
#define mod 1000000007
#define vec vector<ll>
#define pii pair<ll,ll>
using namespace std;
ll min(ll a,ll b){return (a<b?a:b);}
ll max(ll a,ll b){return (a>b?a:b);}

ll t,n,m,k,t1,t2,t3,minn,maxn,tot;
struct e{
    ll u,v,val,id;
}es[200005],yuan[200005];
ll fa[200005];
ll getfa(ll a){if(fa[a]==a)return a;return fa[a]=getfa(fa[a]);}
vec ans;
bool cmp(e a,e b){
    return a.val>b.val;
}
bool cmp1(e a,e b){
    return a.val<b.val;
}
int main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    for(cin>>t;t;t--){
        cin>>n>>m>>k;
        for(int i=1;i<=m;i++){
            cin>>t1>>t2>>t3;
            yuan[i]=es[i]={t1,t2,t3,i};
        }
        sort(yuan+1,yuan+m+1,cmp);
        maxn=minn=tot=0;ans.clear();
        for(int i=1;i<=n;i++){
            fa[i]=i;
        }
        for(int i=1;i<=m;i++){
            // if(yuan[i].val==0){
                t1=yuan[i].u;t2=yuan[i].v;
                t1=getfa(t1);t2=getfa(t2);
                if(t1!=t2)maxn+=yuan[i].val;
                fa[t1]=t2;
            // }
        }
        sort(yuan+1,yuan+m+1,cmp1);

        for(int i=1;i<=n;i++){
            fa[i]=i;
        }
        for(int i=1;i<=m;i++){
            // if(yuan[i].val==0){
                t1=yuan[i].u;t2=yuan[i].v;
                t1=getfa(t1);t2=getfa(t2);
                if(t1!=t2)minn+=yuan[i].val;
                fa[t1]=t2;
            // }
        }
        if(k<minn || k>maxn){
            cout<<"-1\n";
            continue;
        }
        for(int i=1;i<=n;i++){
            fa[i]=i;
        }
        for(int i=1;i<=m;i++){
            if(es[i].val==0){
                t1=es[i].u;t2=es[i].v;
                t1=getfa(t1);t2=getfa(t2);
                fa[t1]=t2;
            }
        }
        for(int i=1;i<=m;i++){
            if(es[i].val==1){
                t1=es[i].u;t2=es[i].v;
                t1=getfa(t1);t2=getfa(t2);
                if(t1!=t2){
                    fa[t1]=t2;
                    ans.push_back(es[i].id);
                }
            }
        }
        for(int i=1;i<=n;i++){
            fa[i]=i;
        }
        for(auto i:ans){
            t1=es[i].u;t2=es[i].v;
            t1=getfa(t1);t2=getfa(t2);
            fa[t1]=t2;
            tot++;
        }
        sort(es+1,es+m+1,cmp);
        for(int i=1;i<=m;i++){
            t1=es[i].u;t2=es[i].v;
            t1=getfa(t1);t2=getfa(t2);
            if(t1!=t2 && tot+es[i].val<=k){
                fa[t1]=t2;
                tot+=es[i].val;
                ans.push_back(es[i].id);
            }
        }
        for(auto a:ans){
            cout<<a<<' ';
        }
        cout<<'\n';
    }
    return 0;
}
```

---

