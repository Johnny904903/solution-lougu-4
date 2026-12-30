# AT_abc472_e [ABC472E] Odd Cycle

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 深度优先搜索 DFS, 生成树, 二分图, 最近公共祖先 LCA
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc472_e

## 题目描述

给你一个简单连通的无向图，图中有编号为 $1$ 到 $N$ 的 $N$ 个顶点和 $M$ 条边。第 $i$ 条边连接顶点 $a_i$ 和 $b_i$。

请判断是否存在由奇数个顶点组成的环，如果存在，请找出一个这样的环。

形式上，判断是否存在满足以下所有条件的整数序列 $(v_1,v_2, \dots ,v_K)$，如果存在，请找出一个这样的序列。

- $K$ 是至少为 $3$ 的奇数。
- $(v_1,v_2, \dots ,v_K)$ 都是不同的。
- 对于满足 $1\le i \le K$ 的每一个整数 $i$，顶点 $v_i$ 和 $v_{i+1}$ 之间都有一条边，其中 $v_{K+1} = v_1$。

给你 $T$ 个测试用例，请逐一求解。

## 输入格式

输入内容由标准输入提供，格式如下：

> $T$  
$\mathrm{case}_1$  
$\mathrm{case}_2$  
$\vdots$  
$\mathrm{case}_T$  

每个测试用例的格式如下：


> $N$ $M$  
$a_1$ $b_1$  
$a_2$ $b_2$  
$\vdots$  
$a_M$ $b_M$

## 输出格式

#### 输出

对于每个测试用例，如果没有满足条件的序列，则输出 `-1`。如果存在，则按以下格式输出一个这样的序列：

> $K$  
$v_1$ $v_2$ $\ldots$ $v_K$

如果有多个序列满足条件，则输出任意一个序列即可。

## 样例

### 样例输入 #1

```text
4
3 3
1 2
2 3
1 3
7 7
1 2
2 3
3 4
1 4
4 5
5 6
6 7
5 5
1 2
2 3
3 4
4 5
1 5
9 10
1 2
2 3
3 4
4 5
1 5
6 7
7 8
8 9
6 9
1 6
```

### 样例输出 #1

```text
3
2 1 3
-1
5
3 2 1 5 4
5
3 2 1 5 4
```

## 提示

## 样例解释 1

在第一个测试案例中，序列 
$(2,1,3)$ 满足条件：边 
$(2,1),(1,3),(3,2)$ 全部存在。同时也接受了 
$v=(2,3,1)$ 这样的输出。

在第二个测试案例中，不存在顶点数为奇数的环，因此没有序列满足条件。

## 数据范围限制

- $1 \le T \le 2\times10^5$。
- $1 \le N, M \le 2\times10^5$。
- 所有测试用例中 
$N$ 的总和最多为 $2\times10^5$。
- 所有测试用例中 
$M$ 的总和最多为 $2\times10^5$。
- $1 \le a_i,b_i \le N$。
- $a_i\ne b_i$。
- 给定的图是一个简单连通的无向图。
- 所有输入值均为整数。

## 题解（共 24 篇，已抓取 24 篇）

### 题解 1：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：blue_ice_cube（UID 1549034）
- 发布时间：2026-08-25 08:11
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/dhffw62u

### 前言
本场比赛十分训练代码能力。本人赛时感觉这题很简单，但是做完 D 之后就没有时间了。
### 题意简述
给定一个 $n$ 个点 $m$ 条边的**不一定联通**的无向图，求图中有没有奇环，有就输出其中任意一个，否则输出 $-1$。
### 思路
这就是一个二分图判定并统计路径。

二分图就是一种比较特殊的图，这种图所有的环都是偶环，所以如果这个图是二分图，我们就可以输出 $-1$。

对于判定部分，我们对这个图的每一个独立连通块进行染色一条边的两侧一定是有一个 $0$ 的颜色和一个 $1$ 的颜色。如果染完之后有一条边上两个颜色相同，证明他们是奇环，就求出它们的最近公共祖先路径即可。

注意一个细节就是要对于每一个连通块都进行扫描，作者在补题调代码时在这里卡了好久。
### AC code
:::success[代码]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
const int N = 200001;
vector<int> g[N]; // 存图
int col[N] /*染色，-1 代表没染过，0/1 代表染过色*/, dep[N], fa[N]/*求最近公共祖先的深度和父亲结点*/; 
int n, m;
vector<int> ans; // 记录答案
bool flag; // 记录有没有被染过
void dfs(int u){
  if(flag) return;
  for(int v : g[u]){
    if(v == fa[u]) continue;
    if(col[v] == -1){
      col[v] = col[u] ^ 1; // 染另一种颜色
      dep[v] = dep[u] + 1;
      fa[v] = u; // 最近公共祖先预处理
      dfs(v);
    }else if(col[u] == col[v] && !flag){ // 如果由奇环
      flag = 1;
      vector<int> p1, p2;
      int x = u, y = v;
      while(dep[x] < dep[y]){ // 单个提升
        p2.push_back(y);
        y = fa[y];
      }
      while(dep[y] < dep[x]){ // 单个提升
        p1.push_back(x);
        x = fa[x];
      }
      while(x != y){ // 整体提升
        p1.push_back(x);
        p2.push_back(y);
        x = fa[x];
        y = fa[y];
      }
      int lca = x;
      p1.push_back(lca);
      ans = p1; // 记录一开始的 x 到 lca 的路径
      for(int i = p2.size() - 1; i >= 0; i--){
        ans.push_back(p2[i]); // lca 的后一个到最开始的 y 的路径
      }
      return; // 找到了就返回
    }
  }
}
int main(){
  int t;
  cin >> t;
  while(t--){
    cin >> n >> m;
    memset(col, -1, sizeof(col));
    memset(dep, 0, sizeof(dep));
    memset(fa, 0, sizeof(fa));
    flag = 0;
    ans.clear();
    for(int i = 1; i <= n; i++){
      g[i].clear(); // 多测清空
    }
    for(int i = 1; i <= m; i++){
      int u, v;
      cin >> u >> v;
      g[u].push_back(v);
      g[v].push_back(u);
    }
    for(int i = 1; i <= n; i++){
      if(col[i] == -1){
        col[i] = 0;
        dfs(i);
        if(flag) break; // 对于每一个连通块进行遍历
      }
    }
    if(flag){
      cout << ans.size() << endl;
      for(int i = 0; i < ans.size(); i++){
        cout << ans[i] << " ";
      }
      cout << endl;
    }else cout << -1 << endl;
  }
}
/*
directed by Bright_algorithmer01
this is a solution
*/
```
:::

切题千万条，学术第一条。**作弊抄题解**，棕名两行泪！

---

### 题解 2：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：I_do_Cpp（UID 1433656）
- 发布时间：2026-08-25 09:37
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/b5c2qssj

## 前言
糖丸了说是，赛时调了将近 30min，喜提最晚过 E，但是第一次切 E 祭。

[博客观看效果更佳。](https://www.cnblogs.com/i-do-cpp/articles/22669448)
## 前置知识
二分图
## 题目解析
题目要求我们求奇环，然后注意到一个图不是二分图当且仅当存在奇环，简单证明：
- 无环图是二分图
- 偶环是二分图
- 偶环和无环图可以通过每一个偶环和无环图左部点和右部点的交换而满足二分图的性质

于是利用染色法，但是回溯的时候记录路径。

注意：你一定要有标记！你的标记一定要记录是否已经找到完整的环了！找到后，无论在哪里都要终止函数！

## 正解代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int vis[200005];
vector<int> g[200005];
vector<int> ans;
int flg=0;//flg=0 没找到 flg=1 找到了但是没找完 flg=2 照完了
int dfs(int u,int c) //dfs 有返回值，表示这个环终止的点
{
	if(flg==2) return 0;//退出函数！
	vis[u]=c;
	//out<<u<<"="<<c<<"\n";
	for(int v:g[u])
	{
		if(vis[v])
		{
			if(vis[v]!=c) continue;
			flg=1;
			ans.push_back(u);
			return v;
		}
		int qwq=dfs(v,c==1?2:1);
		if(qwq!=0)
		{
			ans.push_back(u);
			if(qwq!=u) return qwq;
			else 
			{
				flg=2;
				return 0;
			}
		}
		if(flg==2) return 0;//退出函数！
	}
	return 0;
}
signed main()
{
	int t;
	cin>>t;
	while(t--)
	{
		int n,m;
		cin>>n>>m;
		flg=0;
		for(int i=1;i<=n;i++) vis[i]=0,g[i].clear();
		for(int i=1;i<=m;i++)
		{
			int u,v;
			cin>>u>>v;
			g[u].push_back(v);
			g[v].push_back(u);
		}
		dfs(1,1);
		if(ans.size()<=2) 
		{
			//cout<<vis[1]<<" "<<vis[2]<<" "<<vis[3]<<"\n";
			cout<<"-1\n";
		}
		else
		{
			cout<<ans.size()<<"\n";
			for(int x:ans) cout<<x<<" ";
			cout<<"\n";
		}
		ans.clear();
	}
	return 0;
}

```

---

### 题解 3：AT_abc472_e [ABC472E] Odd Cycle

- 作者：#SUSPENDED#（UID 1352164）
- 发布时间：2026-08-22 21:35
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vnw6a098

板题，一眼二分图。
### 题意
给定一个连通无向图，判断图中是否存在奇数个顶点的环。

- 若不存在，输出 $-1$。
- 若存在，输出任意一个奇环的顶点序列。

### 思路
---
用两种颜色对图进行染色，要求相邻顶点颜色不同：

- 如果从某个顶点出发，能顺利把所有顶点染完，说明图是二分图，没有奇环，则输出 $-1$。
- 如果在染色过程中，发现一条边连接的两个顶点颜色相同，说明出现了冲突，则图不是二分图，这条边参与构成了一个奇环。

**注**：因为本题数据范围很大，所以 DFS 可能栈溢出，所以我用 stack 手动模拟栈。
#### 如何提取具体的奇环
---

当发现冲突边 $(u,v)$ 时

- 利用 DFS 过程中记录的父节点数组 $p$，可以回溯从任意节点到起点的路径。
- 分别从 $u$ 和 $v$ 出发，沿父节点向上走，找到他们的最近公共祖先。
  
这样就构成了一个完整的奇环，最后输出即可。
:::success[AC Code]
```cpp
#include<bits/stdc++.h>
#define AC 0
using namespace std;
const int N=2e5+10;
const int M=1e4+10;
const int K=1e3+10;
const int MOD=1e9+7;
const int MOD2=998244353;
const int INF=-1e9;
typedef long long ll;
const ll inf=0x3f3f3f3f3f3f3f3f;

typedef pair<ll,ll> PII;
typedef pair<int,int> pii;


vector<int> g[N];//邻接表 
int col[N];//染色数组 
bool f=1;	
int p[N];//父节点 
int u2,c2; // 记录发生冲突的那条边的两个端点
bool find2(int n){
	stack<pii> st;
	st.push({1,0});
	col[1]=0;
	while(!st.empty()){
		int u=st.top().first;
		int c=st.top().second;
		st.pop();
		for(int y:g[u]){
			if(col[y]==-1){//未染色：染成相反颜色，记录父节点，入栈
				col[y]=c^1;
				p[y]=u;
				st.push({y,c^1});
			}else if(col[y]==col[u]){// 已染色且颜色相同，冲突
				u2=u,c2=y;// 记录冲突边的两个端点
				return 1; // 存在奇环
			}
		}
	}
	return 0;//是二分图 
} 
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);

	int t;
	cin>>t;
	while(t--){
		int n,m;
		cin>>n>>m;
		for(int i=1;i<=n;i++) g[i].clear(),col[i]=-1,p[i]=-1;
		for(int i=1;i<=m;i++){
			int u,v;
			cin>>u>>v;
			g[u].push_back(v);
			g[v].push_back(u);
		}
		f=0;
		p[1]=-1;
		
		if(!find2(n)) cout<<"-1\n";
		else{
			vector<int> c4;
			int c=u2;
			// 分别从 u2 和 c2 回溯到根，得到两条路径
			vector<int> pau,pav;
			while(c!=-1){
				pau.push_back(c);
				c=p[c];
			}
			c=c2;
			while(c!=-1){
				pav.push_back(c);
				c=p[c];
			}
			// 找 LCA（暴力法，因为路径长度最多为 n）
			int lca=-1;
			for(int x:pau){
				if(find(pav.begin(),pav.end(),x)!=pav.end()){
					lca=x;
					break;
				}
			}
			c=u2;
			while(c!=lca){
				c4.push_back(c);
				c=p[c];
			}
			c4.push_back(lca); // 别忘了加 LCA 本身
			vector<int> tmp;
			c=c2;
			while(c!=lca){
				tmp.push_back(c);
				c=p[c];
			}
			reverse(tmp.begin(),tmp.end());
			for(int x:tmp) c4.push_back(x); // 拼上另一半
			cout<<c4.size()<<"\n";
			for(int i=0;i<c4.size();i++) cout<<c4[i]<<" ";
			cout<<endl;			
		}
	}


	return AC;
}

```

---

### 题解 4：ABC472E dfs建树+奇环判定

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-08-22 23:33
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/3vj8b90l

## 背景 ##

糟糕，场切失败，这个题没调试比赛就结束了。

~~都怪 D 题，我一直在想 DFS，成功只留下 40min。~~

Q：40min 还不够写这么板的题吗？

A：我不会二分图！我写的很麻烦！我没有经验！我要手推！

## 正文 ##

这是一篇不用二分图的题解，展示了我步入正轨之后（不包括前面想并查集，奇环性质等等）的思考。

::::info[建模]
我们常常遇到图论的题，就是把它先当成一棵树随便找一个点拎起来。这个题我们也可以这么做。


我们现在有一张图，由于图联通，直接找一号点，把它拎起来。

然后建树。
::::
::::info[观察]
我们可以自己在纸上画几个样例试试，如何构造出环。

我们使得一条边出现环有如下性质：

- 一定连向一个已经遍历过的点（否则怎么会有环？）
- 一定是儿子或者祖先

其实你如果只证明第一条，这个题就可以做了，具体[如下](https://atcoder.jp/contests/abc472/submissions/78640838)（不过其实可以去掉多棵树，那时候没看到图连通），可以用 LCA 求出两个点的祖先，然后求解。

但仔细观察有了第二条。

显然在第一次建图 DFS 的时候，不可能在其中一个点停下，而是会**继续遍历**，所以一定有父子关系。

为了方便起见，我们直接让第二次计算答案和第一次顺序相同（~~其实可以直接合并，但我不想改了~~）。

那么这一条边一定是**返祖边**。
::::
::::info[实现]
我们要求出每个点的深度，然后维护一个栈，存放当前点的祖先，然后每次判断是否是奇环就行了！
::::
::::success[AC Code]
```cpp
#include<iostream>
#include<vector>
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
using namespace std;
vector<int>mp[200005];
int dep[200005];
bool vis[200005];
int fa[200005];
vector<int>ans;
void dfs(int x){
	vis[x]=1;
	for(int it:mp[x]){
		if(vis[it])
			continue;
		fa[it]=x;
		dep[it]=dep[x]+1;
		dfs(it);
	}
	return;
}
bool flag=0;
bool vis2[200005];
void dfs2(int x){
	ans.push_back(x);
	vis2[x]=1;
	for(int it:mp[x]){
		if(vis2[it]){
			int len=dep[x]-dep[it]+1;
			if(len&1){
				flag=1;
				cout<<len<<'\n';
				bool gt=0;
				for(int itt:ans){
					if(gt||itt==it){
						gt=1;
						cout<<itt<<' ';
					}
				}
				cout<<'\n';
				return;
			}
		}
		if(vis2[it]==0)
			dfs2(it);
		if(flag){
			return;
		}
	}
	ans.pop_back();
	return;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int _;
	cin>>_;
	while(_--){
		int n,m;
		cin>>n>>m;
		F(i,1,n){
			vis[i]=0;
			vis2[i]=0;
			mp[i].clear();
		}
		F(i,1,m){
			int u,v;
			cin>>u>>v;
			mp[u].push_back(v);
			mp[v].push_back(u);
		}
		dfs(1);
		dfs2(1);
		if(flag==0){
			cout<<-1<<'\n';
		}
		flag=0;
		ans.clear();
	}
	return 0;
}

```
[评测记录](https://atcoder.jp/contests/abc472/submissions/78642017)。
::::
::::warning[提示]
- 多测要清空
- 求出结果及时返回
::::

---

### 题解 5：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：luckyyunji（UID 1334904）
- 发布时间：2026-08-25 13:38
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ajw2dygz

题目要求找一个简单奇环然后按序输出。

既然是奇环，就会想到 bfs 给图上黑白（奇偶）染色。

如果一个点发现会染成不同颜色，说明存在一个奇环。

容易发现起点在哪并不重要，然后你就会判断是否无解了。

至于记录答案，这是一个很麻烦的事情。~~（也有可能我的做法比较神秘？）~~

首先，肯定要把每个点的前驱（就是上一个到这个点的点）记录下来。

其次，肯定要把矛盾的点记录下来，显然这个点在环上，你可以认为这个点有两个前驱（因为有两个点可以到达啊）。

然后，沿着前驱把两条路径都记录下来。

因为起点不一定在环上，所以可能会有一个段是重复的，要手动去除。

还没完，这样有可能多去了环上的一个点（就是路径第一次与环相交的点）。

一种做法是把一条路径标记，然后在遍历另一条路径中标记一下重合的点再判断一下就行（当然这只是一种方法）。

如果没听懂，那么代码应该很清楚。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define For(i,a,b) for(int i=(a);i<=(b);++i)
#define Rof(i,a,b) for(int i=(a);i>=(b);--i)
constexpr int N = 2e5+5 ;

vector<int> G[N];
int pr[N],c[N];
bool vis[N];
queue<int> Q;

void solve(){
    int n,m; cin>>n>>m;
    For(i,1,n) pr[i]=0,c[i]=-1,vis[i]=0;
    while(Q.size()) Q.pop();
    For(i,1,n) G[i].clear();
    For(i,1,m){
        int u,v; cin>>u>>v;
        G[u].push_back(v);
        G[v].push_back(u);
    } Q.push(1); c[1]=0;
    int nd=-1,nd2=-1;
     // nd 就是矛盾的点，nd2 是 nd 的另一个前驱
    while(Q.size()){
        int u=Q.front(),nc=c[u]^1;
        Q.pop();
        for(int v:G[u]){
            if(nc==c[v]) continue;
            if(c[v]==-1){
                c[v]=nc,Q.push(v);
                pr[v]=u;
            }
            else{
                nd=v;
                nd2=u;
            }
        }
    }
    // cerr<<"Debug: ";
    // For(i,1,n) cerr<<c[i]<<' ';
    // cerr<<endl;
    if(nd==-1){
        cout<<-1<<endl;
        return ;
    }
    vector<int> v1,v2;
    // 这是两条路径
    for(int i=nd;i;i=pr[i]) v1.push_back(i);
    for(int x:v1) vis[x]=1;
    for(int i=nd2;i;i=pr[i]){
        v2.push_back(i);
        // 截取其中一条路径
        if(vis[i]){
            vis[i]=0;
            break;
        }
    } reverse(v2.begin(),v2.end());
    // 按序！
    int cnt=0;
    for(int x:v1){
        if(!vis[x]) break; // 注意到 x 这个点在 v2 中出现了，但在 v1 中去除了，就解决了细节问题
        ++cnt;
    }
    cout<<cnt+v2.size()<<endl;
    for(int x:v1){
        if(!vis[x]) break;
        cout<<x<<' ';
    }
    for(int x:v2) cout<<x<<' ';
    cout<<endl;
}

signed main(){
    ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    int T;cin>>T;
    while(T--) solve();
    return 0;
}

```

---

### 题解 6：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-08-25 17:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/aayb92tz

## 题意简述

给定一张 $n$ 个点 $m$ 条边的无向连通简单图，构造出图上的一个奇环或判断不存在。

多组询问，$\sum n, \sum m \le2 \times 10^5$。

## 思路

### 判定

不存在奇环等价于图不是二分图。我们尝试对图进行 DFS 二分图染色，如果成功则不存在，否则一定可以构造出解。

### 构造

二分图染色失败说明一定存在边 $(u,v)$ 使得 $u,v$ 颜色相同，而这一条边很容易在染色的过程中找到。由于 $u,v$ 颜色相同，DFS 生成树上 $u \rightarrow v$ 的路径长度为偶数，其加上边 $(u,v)$ 就是一个奇环。

由于无向图 DFS 生成树的非树边均为返祖边，不妨设 $v$ 先于 $u$ 被访问，则 $v$ 为 $u$ 的祖先。我们只需要记录每个点 $x$ 的在 DFS 生成树上的父结点 $f_x$，从 $u$ 开始不断将 $u$ 记录进路径并 $u \gets f_u$，直到 $u = v$ 为止。最后加上 $v$ 就得到了一个奇环。

类似一般的二分图染色，遇到奇环后立即退出 DFS 递归，即可保证只进行一次构造。

二分图染色时间复杂度 $O(n + m)$，构造过程 $O(n)$，时间复杂度 $O(n + m)$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
int t, n, m;
vector<int> g[200007];
int col[200007]; // 二分图染色的颜色
int fa[200007]; // DFS 生成树上的父结点
int cyc[200007]; // 奇环
int top;
bool dfs(int u) {
  for (auto v : g[u]) {
    if (v == fa[u])
      continue;
    if (col[v] == -1) {
      col[v] = col[u] ^ 1;
      fa[v] = u;
      if (dfs(v)) // 后续找到奇环，退出 DFS
        return true;
    } else if (col[u] == col[v]) { // 找到奇环
      while (u != v) {
        cyc[++top] = u;
        u = fa[u];
      }
      cyc[++top] = v;
      return true;
    }
  }
  return false; // 目前没找到奇环
}
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> t;
  while (t--) {
    cin >> n >> m;
    fill(col + 1, col + n + 1, -1);
    top = 0;
    for (int i = 1; i <= n; i++)
      g[i].clear();
    for (int i = 1, u, v; i <= m; i++) {
      cin >> u >> v;
      g[u].emplace_back(v);
      g[v].emplace_back(u);
    }
    col[1] = 0;
    if (dfs(1)) {
      cout << top << '\n';
      for (int i = 1; i <= top; i++)
        cout << cyc[i] << ' ';
      cout << '\n';
    } else
      cout << "-1\n";
  }
}
```

---

### 题解 7：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：HuanL（UID 1392937）
- 发布时间：2026-08-25 16:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j3q4oedg

[题面](https://atcoder.jp/contests/abc472/tasks/abc472_e)

好的我知道你们都会染色，但是我不会染色啊，怎么办？

首先理解题意，无非就是要求找到一个大小至少为 $3$ 且长度为奇数的环，并输出大小的构成环的点。

下文中 $dep_u$ 表示节点 $u$ 的深度，$lca(u,v)$ 表示节点 $u$ 与节点 $v$ 的最近公共祖先。

注意到对于图上每个连通块，我们可以通过 BFS 构建一棵树，当这个连通块中出现环时，在 BFS 时一定会有节点 $u$ 与节点 $v$ 连边，且满足 $dep_v \le dep_u$。

不难发现，组成这个环的节点即为从节点 $u$ 到节点 $v$ 的简单路径上的所有节点，环的大小为 $dep_u + dep_v - 2 \times dep_{lca(u,v)} + 1$。因此，每次出现 $dep_v \le dep_u$ 的连边时，检查环大小是否满足条件即可。

如果不满足，跳过这条边即可。

输出可以通过节点 $u$ 和节点 $v$ 暴力向上跳到 $lca(u,v)$ 得到。

[AC 记录](https://atcoder.jp/contests/abc472/submissions/78634020)

---

### 题解 8：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：ZZH816（UID 1920492）
- 发布时间：2026-08-25 15:27
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/bgb70bky

## 题目意思

给定一个有 $n$ 个点和 $m$ 条边的简单无向图（无重边和自环），若有长度为奇数的环，则输出任意奇环的成员，否则输出 `-1`。

### 错误思路

看到环的那一刻，我想起了拓扑排序，但是这是无向图，且在复杂的图中拓扑排序没有前途。

![](https://cdn.luogu.com.cn/upload/image_hosting/y07n53fz.png)

这张图中拓扑排序在开始就结束了，仅能证明有环，而且在无向图中非常艰难。

## 正解

这种题是 DFS 奇环检测的模板题。

#### 算法思路

1.在图中随便找一棵树。

2.对树进行二分图染色。

3.寻找是否有连接同色点的边，并根据题目要求解题。在该题中要储存这个环的成员并输出。

#### 思路上可能有的问题

##### 为什么连接同色点的边就会有奇环？

1.对于有一棵有 $num$ 个点的树，有 $num-1$ 条边。若再增加一条边则必然产生环。

2.对于一个环，进行二分图染色，两色**交替出现**，代表已染色的点数奇偶性在改变，与起点**颜色相同**则是**奇数点数**，反之则是**偶数点数**。当两同色点相邻，则相当于起点与终点颜色相同环的成员数为奇数。

如图所示。

![](https://cdn.luogu.com.cn/upload/image_hosting/uv2bb7ek.png)

绿色代表建树是连接的边，图中进行的是红黑染色，蓝实线是可选择的奇环添加的边，蓝虚线表示理论上可以但题目未给出的边。

##### 存不存在要连接两个或多个边才会出现奇环的情况？

存在，但不考虑，因为我们只求**任意一个奇环**，以上情况**必然会有**一条连接同色点的边，只要有这条边就能找到奇环，不再需要其他边。若没有连接同色点的边，则剩下的边只能组成偶环或者根本没有环。这就是我们只考虑连接一条边的原因。

## 代码实现

染色和建树可以在同一个 DFS 中完成。

我们可以在建树和染色的同时，判断有没有连接同色点的边。并用栈存放。

如图在 DFS 形成的绿色长链上，到了像蓝色符合条件连接链的边，那么就可以用 vector **倒退**存储栈中内容，直到存到图中的节点2停下。

![](https://cdn.luogu.com.cn/upload/image_hosting/syamog4c.png)

细节见以下代码：

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
const int MAXN=2e5+2;
int n,m;
int c[MAXN];//01二分图染色，若没染色则为-1
vector<int>g[MAXN];//建边
vector<int> ans,pa;//ans存储答案，pa临时存储访问的点（为防止栈溢出，我用vector模拟）
bool f;//f为found缩写，是否找到答案
void dfs(int u,int so){//so表示u应该的颜色或u的父亲节点的相反颜色
	if(c[u]==-1){
		c[u]=so;//染色
		pa.push_back(u);//缓存节点
		for(int v:g[u]){
			if(v==u)continue;
			dfs(v,so^1);
			if(f)return;
		}
		pa.pop_back();//删除节点
	}
	else{
		if(c[u]==so||f)return;
        //找到连接同色点的边
		f=1;
		for(int i=pa.size()-1;i>=0;i--){
			ans.push_back(pa[i]);
			if(pa[i]==u)break;
		}
	}
}
void solve(){
	cin>>n>>m;
	ans.clear();
	pa.clear();
	f=0;
	for(int i=1;i<=n;i++){//清除
		c[i]=-1;
		g[i].clear();
	}
	for(int i=1;i<=m;i++){
		int a,b;
		cin>>a>>b;
		g[a].push_back(b);
		g[b].push_back(a);
	}
	for(int i=1;i<=n;i++){
		if(c[i]==-1)dfs(i,0);//确保节点都访问。
	}
	if(!f)cout<<"-1\n";
	else{
        cout<<ans.size()<<'\n';
		for(int j:ans){
			cout<<j<<' ';
		}cout<<'\n';
	}
}
int main(){
	int T=1;
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>T;
	while(T--)solve();
}
```

#### 代码中可能有的问题

##### DFS 时遇到了符合要求且曾经访问过但不在 pa 中的点怎么办？& 为什么能用以上方法求出一个奇环？

不会遇到，曾经访问过的未找到符合要求边的节点，在后续的 DFS 中没有影响。如图，若代码先将 1、2、3、4、5、6 进入缓存栈中，5、6 在后续出栈，5、6 虽然被访问但是是对后续**没有任何作用**才出栈的。所以用该方法是可行的。

![](https://cdn.luogu.com.cn/upload/image_hosting/nyjdl8v5.png)

###### 温馨提示

1.由于没规定所有点都连通，所以可能有多个分离的点集合，所以不能特判 $n \le m-1$ 输出 `-1`。况且要保证每个点都访问。

2.栈可能会 RE，需用 vector 模拟。

若写的不好请指出，谢谢。

本题解经 DeepSeek 检查是否符合洛谷要求，没有经 AI 润色。

---

### 题解 9：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：Jian_ak5ac_simple（UID 1343796）
- 发布时间：2026-08-25 14:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pdnl2pkv

我不会二分图啊，但是我会染色。

对于所有点黑白染色后，如果所有的染色方案都出现相邻节点颜色相同的情况，说明此图存在奇数环。

那么就好办了，因为这是无向图，所以其 **DFS 生成树**只会有树边和返祖边，正常深搜染色，如果发现**返祖边**则检查两端的颜色是否一致，若一致，则从返祖边**深度更深**的一端，沿着**树边**向上跳，跳到返祖边另一端，在跳着过程中统计即可。

代码如下：

```cpp
#include<bits/stdc++.h>
#include<cmath>
#define fr(i,a,b) for(int i=(a);i<=(b);i++)
#define rf(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
#define pb push_back
#define mk make_pair
#define po pop_back
#define fi first
#define se second
using namespace std;
const int N = 2e5+2;
int n,m;
int c[N],f[N];
vector<int> v[N],ans;
bool fg = 0;
void dfs(int u,int fa){
    if(fg==1)return ;
    for(auto x : v[u]){
        if(x==fa||fg==1)continue;
        if(c[x]==0)c[x] = -c[u],f[x] = u,dfs(x,u);
        else if(c[x]==c[u]){
            fg = 1;
            ans.pb(x);
            int p = u;
            while(p!=x)ans.pb(p),p = f[p];
            return ;
        }
    }
}

void solve(){
    cin>>n>>m;fg = 0;ans.clear();
    fr(i,1,n)v[i].clear(),c[i] = f[i] = 0;
    fr(i,1,m){
        int s1,s2;
        cin>>s1>>s2;
        v[s1].pb(s2),v[s2].pb(s1);
    }
    fr(i,1,n)if(c[i]==0)c[i] = 1,dfs(i,-1);
    if(fg==0){cout<<-1<<"\n";return ;}
    cout<<ans.size()<<"\n";
    for(auto x : ans)cout<<x<<" ";
    cout<<"\n";
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
    int T;cin>>T;
    while(T--)solve();
	return 0;
}

```

---

### 题解 10：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-08-25 10:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jf40314f

显然无解就是二分图。（根据定义）

那二分图怎么判？一般用 dfs 黑白染色。

那么考虑寻找奇环。找到一条冲突的边就退出。假设为 $(u,v)$。在 dfs 过程中还要建出 dfs 树。

考虑 $u\to v\to\operatorname{lca}(u,v)\to u$ 显然是奇环，否则染色不会冲突。

因此这就是一个奇环。

求 $\operatorname{lca}(u,v)$ 直接暴力即可。复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=2e5+10;
vector<int> G[maxn];
int col[maxn],f[maxn];
int edu,edv;
bool endd=0,vis[maxn];
void dfs(int u,int fa){
    vis[u]=1;
    f[u]=fa;
    if(endd)return;
    for(auto v:G[u]){
        if(v==fa)continue;
        int colv=!col[u];
        if(col[v]!=2&&col[v]!=colv){
            endd=1;
            edu=u,edv=v;
            return;
        }
        else if(!vis[v])col[v]=colv,dfs(v,u);
    }
}
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    int T;
    cin>>T;
    while(T--){
        int n,m;
        cin>>n>>m;
        for(int i=1;i<=n;i++)G[i].clear(),col[i]=2,vis[i]=0;
        endd=0;
        edu=-1,edv=-1;
        while(m--){
            int u,v;
            cin>>u>>v;
            G[u].push_back(v);
            G[v].push_back(u);
        }
        col[1]=0;
        dfs(1,0);
        if(edu==-1&&edv==-1){
            cout<<"-1\n";
            continue;
        }
        else{
            vector<int> pu,pv;
            int u=edu,v=edv;
            pu.push_back(u);
            pv.push_back(v);
            while(u!=1){
                u=f[u];
                pu.push_back(u);
            }
            while(v!=1){
                v=f[v];
                pv.push_back(v);
            }
            reverse(pu.begin(),pu.end());
            reverse(pv.begin(),pv.end());
            // for(auto i:pu)cout<<i<<endl;
            // cout<<endl;
            // for(auto i:pv)cout<<i<<endl;
            int i=0;
            for(;i<min(pu.size(),pv.size());i++){
                if(pu[i]!=pv[i]){
                    i--;
                    break;
                }
            }
            if(i==pu.size())i--;
            int lca=pu[i];
            u=edu;
            vector<int> otp;
            otp.push_back(u);
            while(u!=lca){
                u=f[u];
                otp.push_back(u);
            }
            v=edv;
            vector<int> ptv;
            ptv.push_back(v);
            while(v!=lca){
                v=f[v];
                ptv.push_back(v);
            }
            reverse(ptv.begin(),ptv.end());
            for(auto i:ptv){
                if(i!=lca)otp.push_back(i);
            }
            cout<<otp.size()<<endl;
            for(auto i:otp)cout<<i<<' ';
            cout<<endl;
        }
    }
    return 0;
}
```

---

### 题解 11：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：jy_ua（UID 1408311）
- 发布时间：2026-08-25 08:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/uxxq43by

### 题意
判断原图是否存在奇环，如果有请输出方案。

### 思路
首先判断是否有解，由于图存在奇环的充要条件是图不为二分图，因此我们很容易想到通过染色判断是否有解。

不过这一题主要的难点在于构造方案，所以我们先从这个奇环在图上的表现入手。

我们在图上搜索，并且遇到冲突，我们考虑在搜索树上刻画这个冲突，这个冲突点对在搜索树上肯定不会有边相连，那么我们把它们相连就会产生一个环，这个环就是我们要求的奇环，下面简要阐述证明：

我们将冲突点对 $u, v$ 的 $LCA$ 可以视作奇环的一端，然后 $LCA$ 分别向 $u, v$ 衍生出两条链，并在 $u, v$ 处通过 $u, v$ 之间的边相连，这是一个环，并且由于 $u, v$ 是染色冲突点对，则这个环肯定是一个奇环，同时这个搜索树上的奇环必然在图上也是对应的，可以凭图理解（劣质）：

![](https://cdn.luogu.com.cn/upload/image_hosting/aoovayve.png)

### 实现
染色，同时通过 $fa$ 数组记录搜索树，然后对于冲突，往上找个 $LCA$，记录一下链，拼起来；当然你也可以直接向上找到根，然后往下找找到 $LCA$，因为只有两条链，可以很简便的实现。

### 代码
:::success
```cpp
#include <algorithm>
#include <cstring>
#include <iostream>
#include <queue>
#include <vector>

using LL = long long;
using LD = long double;

const int MAXN = 2e5 + 5;
const int MOD = 998244353;

std::vector<int> e[MAXN];
int col[MAXN], fa[MAXN];
int st, ed;

bool DFS(int u, int c, int fau)
{
    col[u] = c;
    fa[u] = fau;
    for (int v : e[u])
    {
        if (v == fau) continue;
        if (col[v] == -1)
        {
            if (!DFS(v, c ^ 1, u)) return false;
        }
        else if (col[v] == col[u])
        {
            st = u, ed = v;
            return false;
        }
    }
    return true;
}
void Clac()
{
    std::vector<int> path1, path2;
    int u = st;
    while (u != -1) path1.push_back(u), u = fa[u];
    u = ed;
    while (u != -1) path2.push_back(u), u = fa[u];
    std::reverse(path1.begin(), path1.end());
    std::reverse(path2.begin(), path2.end());
    int i = 0, j = 0;
    int lca = -1;
    while (i < path1.size() && j < path2.size() && path1[i] == path2[j])
    {
        lca = path1[i];
        i++, j++;
    }
    std::vector<int> res;
    for (int k = path1.size() - 1; k >= i - 1; k--) res.push_back(path1[k]);
    for (int k = j; k < path2.size(); k++) res.push_back(path2[k]);
    std::cout << res.size() << "\n";
    for (int v : res) std::cout << v << " ";
    std::cout << "\n";
}

void Solve()
{
    int n, m;
    std::cin >> n >> m;
    for (int i = 1; i <= n; i++) e[i].clear();
    for (int i = 0; i < m; i++)
    {
        int a, b;
        std::cin >> a >> b;
        e[a].push_back(b);
        e[b].push_back(a);
    }
    for (int i = 1; i <= n; i++) col[i] = fa[i] = -1;
    bool res = true;
    for (int i = 1; i <= n; i++)
    {
        if (col[i] == -1)
        {
            if (!DFS(i, 0, -1))
            {
                res = false;
                break;
            }
        }
    }
    if (res)
        std::cout << "-1\n";
    else
        Clac();
}

int main()
{
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    std::cout.tie(nullptr);
    int T;
    // T = 1;
    std::cin >> T;
    for (int i = 1; i <= T; i++) Solve();
    return 0;
}
```
:::

---

### 题解 12：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：manboo（UID 1276888）
- 发布时间：2026-08-25 08:02
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kn9tshat

题意：多测，给定一张 $n$ 个点、$m$ 条边的简单连通无向图，找出大小为奇数且大于或等于 $3$ 的环，顺序输出。若没有，输出 `-1`。

称大小为奇数且大于或等于 $3$ 的环为奇环。众所周知，二分图的充要条件为无奇环。

按照二分图判断方法，对点 BFS 涂色，若相邻两点颜色相同，则其为奇环上的相邻点，递归到 BFS 树上 LCA 即为奇环。

```cpp
const int N = 200005;
int n, m;
struct Edge{
	int ver, nxt;
}o[N << 1];
int tot, head[N];
inline void add_edge(int u, int v){
	o[++tot] = Edge{v, head[u]};
	head[u] = tot;
}
int flag, s, t, col[N], dep[N], father[N];
inline void solve(){
	n = read(), m = read(), tot = flag = s = t = 0;
	for(int u = 1; u <= n; u++) head[u] = dep[u] = father[u] = 0, col[u] = -1;
	for(int i = 1; i <= m; i++){
		int u = read(), v = read();
		add_edge(u, v), add_edge(v, u);
	}
	queue<int> q;
	q.push(1), col[1] = dep[1] = father[1] = 0;
	while(!q.empty() && !flag){
		int u = q.front(); q.pop();
		for(int i = head[u]; i; i = o[i].nxt){
			int v = o[i].ver;
			if(col[v] == -1){  // 没有颜色则涂色。
				col[v] = col[u] ^ 1;
				dep[v] = dep[u] + 1;
				father[v] = u;
				q.push(v);
			}
			else if(col[u] == col[v]){  // 奇环上相邻点。
				flag = 1, s = u, t = v;
				break;
			}
		}
	}
	if(!flag) puts("-1");
	else{
		vector<int> S, T;  // BFS 树上，从 s 和 t 向上的链。
		while(dep[s] > dep[t]) S.push_back(s), s = father[s];
		while(dep[t] > dep[s]) T.push_back(t), t = father[t];
		while(s != t){
			S.push_back(s), s = father[s];
			T.push_back(t), t = father[t];
		}  // 此时 S/T 不包含 LCA，s/t 都是 LCA。
		print(S.size() + 1 + T.size()), putchar('\n');
		for(auto u : S) print(u), putchar(' ');
		print(s), putchar(' '), reverse(T.begin(), T.end());
		for(auto v : T) print(v), putchar(' ');
		putchar('\n');
	}
}
signed main(){
	for(int T = read(); T; T--) solve();
	return 0;
}
```

---

### 题解 13：题解：AT_abc472_e

- 作者：lonys（UID 1629089）
- 发布时间：2026-08-24 16:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tz4xgqyw

## AT_abc472_e 题解

### 前言

看见了奇环，你想到了什么？

### 分析

由于不存在**自环**，所以就是判断是否存在**奇环**。

::::info[如果你学过二分图]

**奇环**这个词实在明显，立马就能想到**二分图**。

如果一个图是**二分图**，那么一定不存在奇环。

如果不是，那么一定存在。

所以可以使用**二分图染色**的方法进行判定，构造见下一部分。

::::

由于“奇”是除以 $2$ 余 $1$。这启发我们进行**黑白交替染色**。

如果存在偶环（此处包括长度为零的环，即普通情况），会发生什么呢？

举个例子：

![](https://cdn.luogu.com.cn/upload/image_hosting/wo7mq2et.png)

黑白交替依旧维持。

如果存在奇环，那么显然无法进行交替染色。

所以只需要模拟染色的过程，就可以解决这道题的第一部分。

恭喜你，你学会了**二分图染色判定**。

### 构造

可以用栈模拟节点的回溯。

如果当前结点是 $v$，存在边 $(u,v)$ 矛盾，那么只需要不停的弹栈直到栈顶为 $u$ 为止并加上 $u$。


### 参考代码

::::success[[参考代码](https://atcoder.jp/contests/abc472/submissions/78671296)]

```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
int n,m;
vector<int>e[200010];
int c[200010];
stack<int>s;
bool flag=0;
void dfs(int x,int co){
    s.push(x);
    c[x]=co;
    for(auto i:e[x]){
        if(c[i]==-1)dfs(i,co^1);
        if(flag==1)return;
        if(c[i]==c[x]){
            vector<int>ans;
            while(s.top()!=i){
                ans.push_back(s.top());
                s.pop();
            }
            ans.push_back(s.top());
            s.pop();
            cout<<ans.size()<<'\n';
            for(auto i:ans){
                cout<<i<<' ';
            }
            flag=1;
            return;
        }
    }
    s.pop();
}
void solve(){
    cin>>n>>m;
    for(int i=1;i<=n;i++){
        c[i]=-1;
        e[i].clear();
    }
    for(int i=1;i<=m;i++){
        int u,v;
        cin>>u>>v;
        e[u].push_back(v);
        e[v].push_back(u);
    }
    for(int i=1;i<=n;i++){
        if(c[i]==-1){
            dfs(i,0);
            if(flag)return;
        }
    }
    cout<<-1;
    return;
}
int main(){
    cin.tie(0)->sync_with_stdio(false);
    int T;
    cin>>T;
    while(T--){
        flag=0;
        solve();
        cout<<'\n';
    }
    return 0;
}
```

::::

---

### 题解 14：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：liangliang517（UID 1005779）
- 发布时间：2026-08-25 10:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/w7kma923

## 思路
对于一个图，它存在基环当且仅当对图进行黑白染色后一定会有两个相邻的顶点颜色相同。接下来可以对于任意一个顶点进行 dfs 来黑白染色，并同时用 stack 记录当前走的路径，每当遍历到一个新的顶点就将该顶点加入 stack，遍历完这个顶点的每条边就将这个顶点从 stack 中 pop 掉。如果在 dfs 中遇到无论怎么染色相邻两个顶点颜色一定相同的情况，那么这个环就会记录在用 stack 维护的路径中。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
long long t,n,m,l,r,a[200010];
vector<long long> v[200010],v2;
stack<long long> st;
void dfs(long long shu,long long bw){
	a[shu]=bw;
	st.push(shu);
	for(int i=0;i<v[shu].size( );i++){
		if(a[v[shu][i]]==a[shu]){
			//记录环的各个顶点 
			while(st.top( )!=v[shu][i]){
				v2.push_back(st.top( ));
				st.pop( );
			}
			v2.push_back(v[shu][i]);
			return;
		}
		if(a[v[shu][i]]) continue;
		dfs(v[shu][i],bw%2+1);
		if(v2.size( )) return;
	}
	st.pop( );
	return;
}
int main(  ){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>t;
	while(t--){
		cin>>n>>m;
		for(int i=1;i<=m;i++){
			cin>>l>>r;
			v[l].push_back(r);
			v[r].push_back(l);
		}
		v2.clear( );
		while(st.empty( )==0) st.pop( );
		dfs(1,1);
		if(v2.size( )==0) cout<<"-1\n";
		else{
			cout<<v2.size( )<<"\n";
			for(int i=0;i<v2.size( );i++){
				cout<<v2[i]<<" ";
			}
			cout<<"\n";
		}
		for(int i=1;i<=n;i++){
			a[i]=0;
			v[i].clear( );
		}
	}
	return 0;
}
```

---

### 题解 15：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：_rft_（UID 1377536）
- 发布时间：2026-08-25 09:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tsys7rat

# [AT_abc472_e [ABC472E] Odd Cycle](https://www.luogu.com.cn/problem/AT_abc472_e) *Solution*

## Upd.

- 2026-08-25：初稿。

:::info[题意简述]{open}
- 给定一个无向图，求出一个长为奇数的环，并输出路径，没有则输出 $-1$。
- 多测，$T$ 组数据。
- $\sum n, \sum m \le 2\times10^5$。
:::

## 前置芝士：二分图

二分图，又称二部图。

如果可以将一个连通图分为左右两个集合，称为左部和右部。同一个集合内部没有连线，两个集合之间任意连线的图，则是二分图。

二分图有一个性质：图中**没有长为奇数的环**。我们来说明一下这个性质。

在二分图中从左部一个点出发，经过一条边到达右部，然后再经过一条边到达左部。

如果回到了起点就结束了，没有则继续上面的步骤。

因为起点和终点是同一个点，在同一个部里面，所以从它开始要么没有路径回到它，要么路径长度为偶数。

如果有奇数长度的环，那么一定有一条边用 $1$ 条边代替了 $2k$ 条边，说明这条边连接着同一个部中的两个点，所以不是二分图。

可见，一个图是二分图**当且仅当**图中没有奇数长度的环，简称**奇环**。

### 二分图的判定

这个性质也可以用作判定。

但是你在判定二分图的时候也不可能把所有可能的路径都走完，我们需要引进一种标记叫做“颜色”。

可以用两种颜色（$1$ 和 $2$）给这个图染色，把起点染做黑色（颜色 $1$），然后向外扩散。

- 如果邻居没染过色，给他染上相反的颜色，相当于是在标记左右部，从左部走到右部或者相反。

  于是你会发现在这里一种颜色代表一个部，两种颜色代表两个部。
- 如果邻居被染过色了，检查邻居的颜色和自己的是否相同。
  - 如果不同，表明没有问题，可以过了。
  - 如果相同，根据上面的分析，说明两个点在同一个部，则不是二分图，出现了奇环。

于是你可以直接 DFS。

值得注意的一点是，整个图可能不是连通的，所以你需要对每一个连通块都染一次色。

## 分析

回到题目本身，这题就是比正常的二分图染色多一个路径记录，这已经算套路了。

关于路径，题目说任何一种路径都可以，所以在 DFS 的时候把自己前面的父亲记录一下，最后倒着输出就行了。

在换连通块的时候不要忘记清空 ans 数组！！！

## 代码

:::success[[AC](https://atcoder.jp/contests/abc472/submissions/78627087) Code]{open}
```cpp
#include <bits/stdc++.h>
#define int long long
#define endl "\n"
using namespace std;

constexpr int MAXN = 2e5 + 5;
int n, m, u, v;
int color[MAXN], depth[MAXN], parent[MAXN];
vector<int> e[MAXN];
vector<int> ans;

bool dfs(int u, int c, int d) {
    color[u] = c;
    depth[u] = d;
    for (int v : e[u]) {
        if (v == parent[u]) continue;
        if (!color[v]) {
            parent[v] = u;
            if (dfs(v, 3-c, d+1)) return true;
        } else if (color[v] == c) {
            ans.clear();
            int cur = u;
            while (cur != v) {
                ans.push_back(cur);
                cur = parent[cur];
            }
            ans.push_back(v);
            return true;
        }
    }
    return false;
}

void solve() {
    cin >> n >> m;
    for (int i = 1; i <= n; i++) {
        e[i].clear();
        color[i] = 0;
        depth[i] = 0;
        parent[i] = 0;
    }
    ans.clear();
    for (int i = 1; i <= m; i++) {
        cin >> u >> v;
        e[u].push_back(v);
        e[v].push_back(u);
    }
    bool found = false;
    for (int i = 1; i <= n && !found; i++) {
        if (!color[i]) {
            parent[i] = 0;
            if (dfs(i, 1, 0)) found = true;
        }
    }
    if (!found) {
        cout << -1 << endl;
    } else {
        cout << ans.size() << endl;
        for (int i : ans)
            cout << i << " ";
        cout << endl;
    }
}

signed main() {
    cin.tie(0) -> sync_with_stdio(0);
    int t; cin >> t;
    while (t--) solve();
    return 0;
}
```
:::

本题结束，从头到尾建议 $25\sim 30$ 分钟。

我看还有用 LCA 的做法，感觉很神秘。

---

### 题解 16：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：mondayrain（UID 1047592）
- 发布时间：2026-08-23 11:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qco7g3u1

这题似乎放在 E 题挺简单的。

## 题意

判断给出的图中有没有奇环，若有，输出任意一个。

## 解法

我们知道，图可以看做一棵树加上一些返祖边。于是我们可以求出任意一颗生成树，再对于图上的非树边判断那条边有没有可能成为奇环的一部分。

具体地，先用类似 Kruskal 的方式求出任意一棵**生成树**（与 Kruskal 不同的是，不用对边排序），记录每条边是不是树边，遍历每条非树边 $(u , v)$，若**生成树上 $u$ 到 $v$ 之间的点数为奇数**，那么 $u$ 到 $v$ 的路径，加上 $(u , v)$ 这条边，可以形成一个奇环，直接输出生成树上 $u$ 到 $v$ 之间的点就可以了。

其中，树上两点间的距离可以用 LCA 实现；输出 $u$ 和 $v$ 之间的路径，可以先输出 $u$ 到 $\operatorname{LCA}(u , v)$ 之间的路径，再反向输出 $v$ 到 $\operatorname{LCA}(u , v)$ 之间的路径，这两点都可以用“跳父亲”来实现（不知道这个说法准不准确）。

更多细节在代码注释里。

## 正确性证明

若代码找到了奇环，显然存在奇环。

下面重点证明代码没找到奇环，则图中一定不存在奇环（即，不存在一个奇环包含多条非树边）。

考虑对生成树进行二分图染色（树一定是二分图）。若非树边 $(u , v)$ 能形成奇环（即生成树上 $u$ 到 $v$ 之间的点数为奇数），则 $u$ 和 $v$ 的颜色一定相同。若代码没找到奇环，这意味着对于所有非树边，这条边连接的的两个点颜色一定不同，所有整张图是可二分图染色的，根据二分图的性质，这张图一定没有奇环。

::::success[~~丑陋的~~代码]

```cpp
#include <bits/stdc++.h>
#define Code using
#define by namespace
#define mondayrain std;
Code by mondayrain;

const int N = 2e5 + 5;
int u[N], v[N];
int n, m, t, f[N], flag[N];
int dep[N], dp[N][35];
vector<int> ff[N];
int find(int x) {
  while (x != f[x]) {
    x = f[x] = f[f[x]];
  }
  return x;
}
void dfs(int x, int fa) {
  dp[x][0] = fa;
  dep[x] = dep[fa] + 1;
  for (int i = 1; (1 << i) <= dep[x]; i++) {
    dp[x][i] = dp[dp[x][i - 1]][i - 1];
  }
  for (auto i : ff[x]) {
    if (fa == i) {
      continue;
    }
    dfs(i, x);
  }
}
int lca(int x, int y) {
  if (dep[x] > dep[y]) swap(x, y);
  for (int i = 20; i >= 0; i--) {
    if (dep[dp[y][i]] >= dep[x]) {
      y = dp[y][i];
    }
  }
  if (x == y) return x;
  for (int i = 20; i >= 0; i--) {
    if (dp[x][i] != dp[y][i]) {
      x = dp[x][i];
      y = dp[y][i];
    }
  }
  return dp[x][0];
}
int dist(int x, int y) {
  int l = lca(x, y);
  return dep[x] + dep[y] - 2 * dep[l] + 1;
}
void solve() {
  cin >> n >> m;
  for (int i = 1; i <= n; i++) {  // 记得清空！！！
    f[i] = i;
    dep[i] = 1;
    for (int j = 0; j; j++) {
      dp[i][j] = 0;
    }
    ff[i].clear();
  }
  int cnt = 0;
  for (int i = 1; i <= m; i++) {
    cin >> u[i] >> v[i];
    if (find(u[i]) != find(v[i])) {
      f[find(u[i])] = find(v[i]);
      ff[u[i]].push_back(v[i]);  // 求生成树，并把生成树建出来。
      ff[v[i]].push_back(u[i]);
      flag[i] = 1;  // 是树边。
      cnt++;
    } else {
      flag[i] = 0;  // 不是树边。
    }
  }
  if (cnt != n - 1) {
    abort();  // 按理来说这行不会被执行。
    cout << -1 << endl;
    return;
  }
  dep[0] = 0;
  dfs(1, 0);  // LCA 的预处理（二次祖先，节点深度）。
  for (int i = 1; i <= m; i++) {
    if (!flag[i]) {                             // 遍历非树边。
      if (dist(u[i], v[i]) % 2 == 0) continue;  // u 和 v 之间节点数为偶数，则不可能形成奇环。
      int a = u[i], b = v[i];
      int l = lca(a, b);
      vector<int> pa, pb;
      pa.clear();
      pb.clear();
      while (a != l) {  // 求 a 到 lca 之间的路径。
        pa.push_back(a);
        a = dp[a][0];    //“跳父亲”。
      }
      pa.push_back(l);  // 记得把 lca 自己也算进去！
      while (b != l) {  // 求 b 到 lca 之间的路径。
        pb.push_back(b);
        b = dp[b][0];
      }
      cout << pa.size() + pb.size() << endl;  // 总路径长度。
      for (int i = 0; i < pa.size(); i++) {
        cout << pa[i] << " ";
      }
      for (int i = pb.size() - 1; i >= 0; i--) {  // 倒序输出。
        cout << pb[i] << " ";
      }
      cout << endl;
      return;  // 注意这里要终止程序！！！
    }
  }
  cout << -1 << endl;
}
int main() {
  cin >> t;
  while (t--) {
    solve();
  }
  return 0;
}
```

::::

---

### 题解 17：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：GZXUEXUE（UID 1047598）
- 发布时间：2026-08-23 01:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bqb4v3c1

### 写在前面

比较裸的板子题，有趣的是赛前校内的 CSP-S 第一轮模拟考到了这个点。

### 提示

建议先看提示，独立思考一会儿再看下面的题解哦！

:::info[提示 1]{open}
仔细回忆一下，有没有什么特殊的图会有与奇环有关的性质呢……
:::

:::info[提示 2]
一张图是二分图，当且仅当该图不含有奇环。反过来说……
:::

### 题解

考虑一个有关奇环的性质：一张图是二分图，当且仅当该图不含有奇环。也就是说，一张图含有奇环，当且仅当该图不是二分图。

:::info[证明：一张图是二分图，当且仅当该图不含有奇环。]

**AI 提示：这部分证明由 Deepseek 润色，并已经人工校验。**

分为两部分证明。

首先是必要性。\
如果一张二分图 $G$ 中含有环 $v_1, v_2, \dots, v_k, v_1$，那么由二分图的定义可知，任意 $v_i$ 与 $v_{i + 1}$ 不在同侧，而 $v_k$ 与 $v_1$ 不在同侧，因此 $k$ 为偶数，环不是奇环。

然后是充分性。\
假设一张图 $G$ 中没有奇环。我们取任一连通分量及其根 $r$。定义 $V_i=\{u \mid \operatorname{dis}(r,u)\equiv i \pmod 2\}$，其中 $i=0,1$。若存在边 $(u,v)$ 使得 $u, v\in V_i$（同侧），则 $\operatorname{dis}(r,u)+1+\operatorname{dis}(r,v)$ 为奇数，构成一条奇闭游走（即一个长度为奇数的顶点和边交替出现的序列，起点和终点相同，且边可以重复，顶点也可以重复），其中必含奇环，矛盾。因此所有边皆跨 $V_0,V_1$，即 $G$ 为二分图。
:::

然后套二分图板子就做完了。时间复杂度 $O(\sum N)$，注意多测清空。

:::success[代码]

```cpp line-numbers
# include <iostream>
# include <vector>
# include <bitset>
# include <queue>
# define iL inline
# define ll long long
# define pii pair<int,int>
# define p1 first
# define p2 second
using namespace std;
const int N = 2e5 + 5,M = N;
int n,m,fa[N],col[N];
vector<int> cy,adj[N];
iL bool dfs(int u,int co){
    col[u] = co;
    for (int v : adj[u]){
        if (col[v] == -1){
            fa[v] = u;
            if (dfs(v,co ^ 1)) return 1;
        }else if (col[v] == co){
            cy.clear();
            int qwq = u;
            while (qwq != v) cy.push_back(qwq),qwq = fa[qwq];
            cy.push_back(v);
            return 1;
        }
    }return 0;
}iL void solve(){
    cin >> n >> m;
    // 多测清空！
    for (int i = 1;i <= n;i++)
        adj[i].clear(),
        col[i] = -1,
        fa[i] = i;
    for (int i = 1;i <= m;i++){
        int u,v;
        cin >> u >> v;
        adj[u].push_back(v),
        adj[v].push_back(u);
    }for (int i = 1;i <= n;i++){
        if (col[i] == -1){
            if (dfs(i,0)){
                cout << cy.size() << '\n';
                for (int u : cy) cout << u << " ";
                cout << '\n';
                return;
            }
        }
    }cout << "-1\n";
}int main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    int ___;
    cin >> ___;
    while (___--) solve();
    return 0;
}
```

:::

---

### 题解 18：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：Cox6（UID 2057225）
- 发布时间：2026-08-25 08:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tgpjeb6h

本题要求我们找出“奇环”，即由奇数个顶点构成的环，且顶点数量至少为 3。

由于给定的图是简单无向图，不存在自环，因此，如果图中存在由奇数个顶点构成的环，那么它一定是奇环。

考虑在原图找出一个树，然后枚举原图里不在树上的边。假设有一条边 $(u, v)$ 不在树上，先求出 $u, v$ 在树上的距离，记为 $len$，具体可用 LCA 实现。如果 $len$ 是偶数，再加上 $(u, v)$，就构成了一个奇环。

对于路径的输出，先输出从 $u$ 到 LCA 的路径（包括LCA），再输出从 LCA 到 $v$ 的路径（不包括 LCA，注意先后顺序，两条路径都是树上路径）。

如果没找到奇环，就返回 -1。

还有，本题是多测，所以要初始化。

```cpp
#include<bits/stdc++.h>

using namespace std;

const int LOG=25;

int t,n,m;
int An[200005][LOG];
int depth[200005];
bool vis[200005];
struct Edge{
    int u,v;
    bool flag;
}E[200005];
vector<int>T[200005];
vector<pair<int,int>>V[200005];

void Init(){ //初始化
    for(int i=1;i<=n;i++){
        depth[i]=0;
        vis[i]=0;
        memset(An[i],0,sizeof An[i]);
        T[i].clear();
        V[i].clear();
    }
    for(int i=1;i<=m;i++){
        E[i]={0,0,0};
    }
}

void Build(int now,int fa){ //找树
    depth[now]=depth[fa]+1;
    vis[now]=1;
    An[now][0]=fa;
    for(int i=1;i<LOG;i++){
        An[now][i]=An[An[now][i-1]][i-1];
    }
    for(auto i:V[now]){
        if(i.first==fa||vis[i.first]){
            continue;
        }
        E[i.second].flag=1;
        T[now].push_back(i.first);
        T[i.first].push_back(now);
        Build(i.first,now);
    }
}

int LCA(int x,int y){
    if(depth[x]<depth[y]){
        swap(x,y);
    }
    int c=depth[x]-depth[y];
    for(int i=0;(1<<i)<=c;i++){
        if(c&(1<<i)){
            x=An[x][i];
        }
    }
    if(x==y){
        return x;
    }
    for(int i=LOG-1;i>=0;i--){
        if(An[x][i]!=An[y][i]){
            x=An[x][i],y=An[y][i];
        }
    }
    return An[x][0];
}

void Print1(int bh,int Anc){ //输出 u 到 LCA 的路径
    while(bh!=Anc){
        cout<<bh<<" ";
        bh=An[bh][0];
    }
    cout<<Anc<<" ";
}

void Print2(int bh,int Anc){ //输出 LCA 到 v 的路径
    if(bh==Anc){
        return ;
    }
    Print2(An[bh][0],Anc);
    cout<<bh<<" ";
}

int main(){
    cin>>t;
    while(t--){
        cin>>n>>m;
        Init();
        for(int i=1;i<=m;i++){
            cin>>E[i].u>>E[i].v;
            V[E[i].u].push_back({E[i].v,i});
            V[E[i].v].push_back({E[i].u,i});
        }
        Build(1,0);
        bool has=0;
        for(int i=1;i<=m;i++){
            if(E[i].flag){
                continue;
            }
            int Anc=LCA(E[i].u,E[i].v);
            int len=depth[E[i].u]+depth[E[i].v]-2*depth[Anc];
            if(len%2==0){
                cout<<len+1<<"\n";
                has=1;
                Print1(E[i].u,Anc);
                Print2(E[i].v,Anc);
                cout<<"\n";
                break;
            }
        }
        if(!has){ //没有奇环
            cout<<"-1\n";
        }
    }
}
```

---

### 题解 19：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-08-25 14:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zh2gm0c4

# 题意

给无向连通图找奇环，找不到输出 $-1$。

# 做法

判断是否有奇环，直接使用二分图的判断方法——黑白染色即可。具体地，进行 DFS，每当遇到未访问的点就染上和当前点相反的颜色。遇到已访问的点，如果该点与当前点相同则有奇环，否则没有。

但这题还需输出奇环，可以使用 DFS 判环的方法。具体地，从 $1$ 出发，$1$ 到当前点的路径可用栈记录。当遇到同色已访问的点时，根据 DFS 树只有树边和返祖边的特性，该点必在 $1$ 到当前点的路径上，不断弹出栈顶直到遇到该点即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=200005;
int t,n,m,vis[N];
vector<int>g[N],s,d;
void dfs(int x,int c){
	s.push_back(x); // 入栈
	vis[x]=c; // 染色
	for(auto i:g[x]){
		if(!~vis[i]){ // 遇到未访问的点，访问
			dfs(i,!c);
		}else{ // 遇到已访问的点
			if(vis[i]==c){ // 跟当前点同色，发现奇环
				while(s.back()!=i){ // 弹出路径上的点直到遇到该点
					d.push_back(s.back());
					s.pop_back();
				}
				d.push_back(i); // 该点也在环上
				throw 1; // 已找到奇环直接停止递归，为了方便可使用 C++ 异常机制快速跳出
			}
		}
	}
	s.pop_back(); // 出栈
}
inline void solve(){
	s.clear(); // 清空栈和奇环
	d.clear();
	cin>>n>>m;
	for(int i=1;i<=n;i++)g[i].clear(); // 清空图
	for(int i=1;i<=m;i++){
		int u,v;
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	for(int i=1;i<=n;i++)vis[i]=-1; // vis 为当前的颜色，初始为 -1 表示未染色
	try{
		dfs(1,0); // 进行染色
	}catch(...){ // 捕获到异常，发现奇环
		cout<<d.size()<<'\n'; // 输出奇环
		for(auto i:d)cout<<i<<' ';
		cout<<'\n';
		return;
	}
	cout<<"-1\n"; // 无奇环输出 -1
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>t;
	while(t--)solve();
	return 0;
}
```
:::

---

### 题解 20：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：KinoHimari（UID 1280959）
- 发布时间：2026-08-25 10:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0so19afq

[ABC472E](https://www.luogu.com.cn/problem/AT_abc472_e)

# Problem

给出 $n$ 个点 $m$ 条边的简单连通无向图，找出其中任意一个长度 $\ge3$ 的奇数长度的环。若不存在则输出 $-1$。

多测，$1\le T\le 2\times10^5,1\le n,m\le 2\times10^5,\sum n,\sum m\le 2\times10^5$。

# Analysis

考察对于无向图 dfs 树的理解。

在 dfs 时，我们记录每个节点是否出现的标记`vis`，为了计算环长还要记录深度`dep`。

假设当前访问到的节点是 $u$，其邻域有一个点 $v$：

* 若 $v$ 未被访问，直接访问 $v$。

* 若 $v$ 被访问了，说明 $u\to v$ 是返祖边（无向图 dfs 树不存在横叉边），所以此时出现环。

  记 $x$ 为 $u$ 和 $v$ 中深度较大的一者，$y$ 为另一者，则此环长为`dep[x] - dep[y] + 1`。

  若环长为奇数且 $\ge3$，则找到答案，从 $x$ 不断跳父亲节点直到 $y$ 就可以取出环。

遍历过程中可以用标记`flag`记录当前是否已经找到答案，若找到答案则可不必再寻找；最后若`flag`仍为 $0$ 说明没有答案，输出 $-1$。

# Code

```cpp
// https://atcoder.jp/contests/abc472/submissions/78612102
#include<bits/stdc++.h>
#define ll long long
#define div fprintf(stderr, "------------------------\n")
#define endl putchar('\n')
#define spa putchar(' ')
#define DEBUG(xxx) fprintf(stderr, "%s = %lld\n", #xxx, xxx)
#define st first
#define nd second
#define pii pair<int, int>
#define pushb push_back
using namespace std;
ll read(){
    ll x = 0, f = 1;
    int ch = getchar();
    for(ch; ch < '0' || ch > '9'; ch = getchar()) if(ch == '-') f = -1;
    for(ch; ch >= '0' && ch <= '9'; ch = getchar()) x = x * 10 + ch - '0';
    return x * f;
}
void write(ll x){
    if(x < 0) putchar('-'), x = -x;
    if(x >= 10) write(x / 10);
    putchar('0' + x % 10);
}
constexpr int inf = 1e9, N = 2e5 + 5;
constexpr ll INF = 1e18;
int T, n, m, par[N], dep[N];
vector<int> G[N], vec;
bool vis[N], flag;
void dfs(int u){
    vis[u] = 1;
    for(auto v : G[u])
        if(!vis[v]){
            dep[v] = dep[u] + 1;
            par[v] = u;
            dfs(v);
        }else if(!flag && abs(dep[u] - dep[v]) + 1 >= 3 && ((abs(dep[u] - dep[v]) + 1) & 1)){
            int x = u, y = v;
            if(dep[x] < dep[y]) swap(x, y);
            while(x != y){
                vec.pushb(x);
                x = par[x];
            }
            vec.pushb(y);
            flag = 1;
        }
}
void clear(){
    for(int i = 1; i <= n; i++) par[i] = dep[i] = vis[i] = 0, G[i].clear();
    flag = 0;
    vec.clear();
}
int main(){
    T = read();
    for(int i = 1; i <= T; i++){
        clear();
        n = read(), m = read();
        for(int i = 1, u, v; i <= m; i++){
            u = read(), v = read();
            G[u].pushb(v), G[v].pushb(u);
        }
        dfs(1);
        if(!flag) puts("-1");
        else{
            write(vec.size()), endl;
            for(auto i : vec) write(i), spa; endl;
        }
    }
    return 0;
}
```

---

### 题解 21：ABC472E

- 作者：wwwidk1234（UID 728483）
- 发布时间：2026-08-22 21:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ndi4ru2h

<https://www.cnblogs.com/wwwidk1234/p/22634850>

首先有一个经典的结论：一个图是二分图，当且仅当它不包含奇环。证明过程可参考 [OI-Wiki](https://oi-wiki.org/graph/bi-graph/#%E5%88%BB%E7%94%BB)。

然后就可以转化为二分图判定问题。我们可以考虑使用 Tarjan 算法的思路，但是不必记录 low 值。

具体地，对每个连通分量从根开始 DFS，用 `col[u]` 标记奇偶层（颜色），当遇到一条指向已访问祖先的边 $(u, v)$ 且 `col[u] == col[v]` 时，说明从 $v$ 到 $u$ 的树边数为偶数，加上这条回边就构成了奇环。此时直接沿着 `fa` 指针从 $u$ 回溯到 $v$ 即可还原环上所有顶点。

算法只需记录 `dfn` 用于判断父子关系和方向，时间复杂度 $O(n+m)$。

场上发现忘记 Tarjan 板子怎么写了，还去急头白脸地找了一个板子过来（

<https://atcoder.jp/contests/abc472/submissions/78627560>

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
constexpr int N=2e5+7;
vector<int> g[N];
int n,m;
array<int,N> col;
stack<int> s;
array<int,N> dfn,fa;
vector<int> cycle;
int cnt=0;
bool dfs(int u,int p)
{
    dfn[u]=++cnt;
    for(int v:g[u])
    {
        if(v==p) continue;
        if(dfn[v]==0)
        {
            col[v]=-col[u];
            fa[v]=u;
            if(dfs(v,u)) return 1;
        }
        else if(col[u]==col[v]&&dfn[v]<dfn[u])
        {
            int cur=u;
            while(cur!=v)
            {
                cycle.emplace_back(cur);
                cur=fa[cur];
            }
            cycle.emplace_back(v);
            return 1;
        }
    }
    return 0;
}
inline void solve()
{
    cycle.clear();
    cin>>n>>m;
    for(int i=1;i<=n;i++) g[i].clear();
    for(int i=1;i<=m;i++)
    {
        int u,v; cin>>u>>v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    col.fill(0);
    fa.fill(0);
    dfn.fill(0);
    for(int i=1;i<=n;i++)
    {
        if(dfn[i]==0)
        {
            col[i]=1;
            fa[i]=0;
            if(dfs(i,0))
            {
                cout<<cycle.size()<<'\n';
                for(auto i:cycle) cout<<i<<' '; cout<<'\n';
                return;
            }
        }
    }
    cout<<"-1\n";
}
int main()
{
    // freopen("neuvillette.in","r",stdin);
    // freopen("neuvillette.out","w",stdout);
    int T;
    cin>>T;
    while(T--) solve();
    return 0;
}
/*
- 标题 『E - Odd Cycle』 
- 链接 『https://atcoder.jp/contests/abc472/tasks/abc472_e』
- 时限 『2000 ms』
- 用时 『h min』
- 思路：判断奇环不就是二分图吗？
*/
```

---

### 题解 22：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：shieldsun（UID 1126200）
- 发布时间：2026-08-25 11:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ss8onoyl

题意很简单，就是让你找到一个奇环。

解法也很简单，有一种很常见的做法是将图黑白染色，然后找环判断即可。~~但是这个做法太常见了所以我们换一种做法。~~

这是样例中的图：

![](https://cdn.luogu.com.cn/upload/image_hosting/zrywvfxx.png)

我们把它看成类似树的结构：

![](https://cdn.luogu.com.cn/upload/image_hosting/b2h4i7b4.png)

对于每个点 $i$，我们求出其深度 $d_i$。这样我们每当遍历到一个去过的点，设去过的点为 $v$，当前点为 $u$。则很明显环的大小为 $d_u-d_v+1$。只要判断是否为奇即可。

~~说了半天好像更麻烦了。~~

马蜂不好，请见谅。

::::success[代码]

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 2e5 + 5;
int t, n, m, d[N], fa[N];
bool ans = 0;
bool flag[N];
vector<int> e[N];
void dfs(int u){
    if (ans == 1) return;
    d[u] = d[fa[u]] + 1;
    flag[u] = 1;
    for (auto v : e[u]){
        if (flag[v]){
            int l = abs(d[u] - d[v]) + 1;
            if (l % 2 && !ans){
                ans = 1;
                int x = u;
                cout << l << "\n";
                while (1){
                    cout << x << " ";
                    if (x == v) break;
                    x = fa[x];
                } cout<<"\n";
            }
        }
        else {
            fa[v] = u;
            dfs(v);
        }
    }
}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> t;
    while (t--){
        ans = 0;
        cin >> n >> m;
        for (int i = 1, u, v; i <= m; ++i){
            cin >> u >> v;
            e[u].push_back(v);
            e[v].push_back(u);
        } dfs(1);
        for (int i = 1; i <= n; ++i) e[i].clear();
        memset(flag, 0, sizeof(flag));
        memset(fa, 0, sizeof(fa));
        if (!ans) cout <<-1 << "\n";
    }
    return 0;
}
```

::::

---

### 题解 23：题解：AT_abc472_e [ABC472E] Odd Cycle

- 作者：_Wild_pointer_（UID 1073741）
- 发布时间：2026-08-23 10:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6iba0pei

首先考虑如果不要求输出方案，那么很明显可以直接开始染色，冲突就是有奇环，不冲突就是没奇环。  
接下来考虑如何找环。  
考虑随便建一个生成树，这里用 `dfs` 树，因为无向图 `dfs` 树没有横叉边，考虑起来方便。  
显然先忽略非树边的话，我们是可以给树染色的，深度为 $1$ 的（根）涂蓝，深度为 $2$ 的涂红，以此类推。  
然后我们把非树边加进来，如果连接的两个点深度差为奇数，那么没用，如果深度差是偶数，我们就把树上这两个点（一定有祖先后代关系）中间的点加上这两个点做为答案输出就行了。  
赛时犯唐了写了个 $O(n)$ 暴力 LCA，不过不影响AC。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=200005;
vector<int> g[N];
bitset<N> vis;
int dep[N];
int f[N];
int x,y;
void dfs(int u){
	if(x)return;
	for(int v:g[u]){
		if(x)return;
		if(!dep[v]){
			dep[v]=dep[u]+1;
			f[v]=u;
			dfs(v);
		}else if(abs(dep[u]-dep[v])%2==0){
			//cout<<"find:"<<u<<" "<<v<<"\n";
			x=u,y=v;
			return;
		}
	}
}
void mian(){
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		g[i].clear();
		vis[i]=0;
		dep[i]=0;
	}
	dep[1]=1;
	for(int i=1;i<=m;i++){
		int u,v;
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	x=y=0;
	dfs(1);
	if(x==0&&y==0){
		cout<<"-1\n";
		return;
	}else{
		vector<int> p1,p2;
		/*cout<<"dep:";
		for(int i=1;i<=n;i++){
			cout<<dep[i]<<" ";
		}
		cout<<"\nfa:";
		for(int i=1;i<=n;i++){
			cout<<f[i]<<" ";
		}cout<<"\n";
		cout<<x<<" "<<y<<":";*/
		while(dep[x]>dep[y]){
			p1.push_back(x);
			x=f[x];
		}
		while(x!=y){
			p1.push_back(x);
			p2.push_back(y);
			x=f[x];
			y=f[y];
		}
		p1.push_back(x);
		cout<<p1.size()+p2.size()<<"\n";
		for(int i:p1){
			cout<<i<<" ";
		}
		for(int i:p2){
			cout<<i<<" ";
		}
		cout<<"\n";
	}
}
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
	dep[1]=1;
	f[1]=1;
	int t;
	cin>>t;
	while(t--){
		mian();
	}
	return 0;
}
```
凑合看吧。

---

### 题解 24：AT_abc472_e 题解

- 作者：albertting（UID 1024213）
- 发布时间：2026-08-23 15:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m0g4m6x0

很好的二分图入门练手题！

### 二分图

> 什么是二分图？

二分图即可以将图 $G(V,E)$ 中的点集 $V$ 分为两个不重的集合 $V_1,V_2$ 使得 $\forall e\in E,[e_u\in V_1]+[e_v\in V_1]=1$ 即每条边的两个顶点都在不同的集合中（$[\dots]$ 为艾弗森括号，括号内条件成立时为 $1$，不成立时为 $0$）。

二分图的所有子图都是二分图，原因易证。

> 和这道题有什么关系呢？

我们发现，如果一个图里面存在奇环，那么这个图不是二分图。

以三元环（含有三个点的环，设三个点分别为 $v_1,v_2,v_3$）为例，由上面提到的二分图成立条件，若三条边构成二分图，那么：

$$
\begin{aligned}
[v_1\in V_1]+[v_2\in V_1]+[v_2\in V_1]+[v_3\in V_1]+[v_3\in V_1]+[v_1\in V_1]&=3\\
2([v_1\in V_1]+[v_2\in V_1]+[v_3\in V_1])&=3
\end{aligned}
$$

而艾弗森括号的值是整数，两倍是偶数，矛盾了！

同理，更大的奇环都不构成二分图。

于是我们可以判定这个图是不是二分图从而判断有没有奇环！

> 怎么判断呢？

考虑把 $V_1$ 中的点染成黑色，$V_2$ 中的点染成白色，那么一定不会有两个颜色相同的点被一条边连接！

于是我们考虑 dfs，钦定源点是 $V_1$ 中的元素（黑色），把和 $V_1$ 相邻的点全部染成白色，在 dfs 过程中判断有没有相邻点是同色就好了！

> 怎么求出一个奇环呢？

前面提到，dfs 过程中判断是否有同色的相邻点，那么如果存在，我们将全局标记设为真，于是在回溯过程中记录这个产生矛盾点的前驱，前驱的前驱……

然后从矛盾点出发，沿着记录的前缀一直跳转，知道和矛盾点产生矛盾的另一个点，这就是一个奇环！

### Code

丑丑的赛时代码。

```cpp
// Author: albertting
// Time: 2026/08/22 20:21:14
#include <bits/stdc++.h>
#define __Made return
#define in 0
#define China__ ;
#define ll long long
#define ld long double
#define lll __int128
#define pb push_back
#define uset unordered_set
#define umap unordered_map
using namespace std;

void solve() {
    int n, m;
    cin >> n >> m;
    vector<vector<int> > g(n + 1); // 邻接表
    for(int i = 0; i < m; i++) {
        int u, v;
        cin >> u >> v;
        g[u].pb(v), g[v].pb(u);
    }
    int p = 0, q = 0;
    vector<int> pre(n + 1); // 前驱数组
    vector<int> col(n + 1); // 颜色数组
    function<void(int)> dfs = [&](int u) {
        for(int v : g[u]) {
            if(col[v]) {
                if(col[u] == col[v]) { p = u, q = v; break; } // 记录矛盾位置
                continue;
            }
            col[v] = 3 ^ col[u]; // 1 表示集合 1，2 表示集合 2，至于为什么异或 3 把二进制写出来看看
            dfs(v);
            if(p) {
                pre[v] = u; // 记录前驱
                break;
            }
        }
    };
    for(int i = 1; i <= n; i++) {
        if(!col[i]) col[i] = 1, dfs(i);
        if(p) break;
    }
    if(!p) cout << "-1";
    else {
        vector<int> ans{p};
        do {
            p = pre[p];
            ans.pb(p);
        } while(p != q); // 跳转到产生矛盾的位置
        ranges::reverse(ans); // 当时翻转了这个环，实际上是完全没有必要的
        cout << ans.size() << '\n';
        ranges::copy(ans, ostream_iterator<int>(cout, " ")); // 输出连续的一段迭代器中值的方式
    }
    cout << '\n';
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0), clog.tie(0);
    
    int t; cin >> t;
    while(t--) solve();
    __Made in China__
}

```

---

