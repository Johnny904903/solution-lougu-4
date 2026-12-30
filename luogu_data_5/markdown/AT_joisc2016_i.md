# AT_joisc2016_i 電報

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 基环树
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joisc2016_i

## 题目描述

给定 $N$ 个点，每个点的出度均为 $1$。对于每个点，给出其初始指向的点 $A_i$，以及将该点指向更改为其他点所需的花费 $C_i$。

请你求出使所有点变为强连通的最小总花费。

## 输入格式

第一行输入一个整数 $N$，表示点的个数。

接下来的 $N$ 行，每行包含两个整数 $A_i$ 和 $C_i$，表示第 $i$ 个点初始指向第 $A_i$ 个点，将该点指向更改为其他点的花费为 $C_i$。

## 输出格式

输出一个整数，表示使所有点变为强连通的最小总花费。

## 样例

### 样例输入 #1

```text
4
2 2
1 4
1 3
3 1
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
4
2 2
1 6
1 3
3 1
```

### 样例输出 #2

```text
5
```

### 样例输入 #3

```text
4
2 2
1 3
4 2
3 3
```

### 样例输出 #3

```text
4
```

### 样例输入 #4

```text
3
2 1
3 1
1 1
```

### 样例输出 #4

```text
0
```

## 提示

$2 \leq N \leq 10^5$，$1 \leq A_i \leq N$，$A_i \ne i$，$1 \leq C_i \leq 10^9$。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：AT_joisc2016_i 電報

- 作者：Suin_tryin（UID 936388）
- 发布时间：2026-09-28 17:16
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/9u7fw2la

### P14401 [JOISC 2016] 电报 / Telegraph（青）

根据题目条件每个点只能接收另一个点的信号，考虑使用 $n$ 条 $i \rightarrow to_i$ 的边来刻画，形成内向基环树森林。

题意转化为，给定内向基环树森林，改变 $i$ 的 $to_i$ 需要 $c_i$ 代价，求将它变成一个环的最小代价。

如果它已经满足条件，直接输出 $0$ 即可。对于一般情况：

因为每个点的出度已经是 $1$，不妨从入度入手，尽可能地将入度 $>0$ 的点，保留一条代价最大的边。

这是因为，如果保留了指向 $to$ 的一条边，$to$ 的条件就满足了，不需要花费更大代价让另一个点再指向它，因此是不劣的。 

- 考虑没有环，这时对于每个 $i$，只需要保留指向 $i$ 的代价最大的边，记为 $f_i$。

- 考虑环，一个环上必须要断掉一条边，记这条边指向 $to$。此时 $to$ 的可选保留边，只剩下从环外的点指向它的边，记这些边的代价最大值 $g_{to}$。对于其他点，最大能选的依旧是 $f_i$。
  对于这个环，想让 $g_{to} + \sum \limits_{i \neq to} f_i$ 最大，等价于找到 $g_i-f_i$ 的最大值，然后加上 $\sum \limits_{i} f_i$ 即可。

综上，对于不在环上的点按照情况 $1$ 处理，环按照情况 $2$ 处理即可。

$f_i$ 的求法容易，$g_i$ 的求法是，找环使用拓扑排序时，顺便把 $g_i$ 求出来。

复杂度是 $O(n)$。

::::info[code]
```cpp
#include <bits/stdc++.h>
#include <cassert>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
#define fi first
#define se second
#define pb push_back
#define vec vector
#define pii pair<int, int>
#define pll pair<ll, ll>

const int N = 1e5 + 10;

int t;
int n;
int to[N], c[N];
int ind[N], f[N], g[N];
int vis[N];
ll res;

void topo() {
	queue< int > q;
	for (int i = 1; i <= n; i ++) {
		if (!ind[i]) q.push(i), vis[i] = 1;
	}
	while (!q.empty()) {
		int u = q.front(); q.pop();
		int v = to[u];
		ind[v] --;
		g[v] = max(g[v], c[u]);
		if (!ind[v]) q.push(v), vis[v] = 1;
	}
}

void solve() {
	cin >> n;
	for (int i = 1; i <= n; i ++) {
		cin >> to[i] >> c[i];
		res += c[i];
		ind[to[i]] ++;
		f[to[i]] = max(f[to[i]], c[i]);
	}
	for (int i = 1; i <= n; i ++) {
		res -= f[i];
	}
	topo();
	int cnt = 0, siz = 0;
	for (int i = 1; i <= n; i ++) {
		if (vis[i]) continue;
		cnt ++;
		int mx = -1e9;
		int u = i;
		do {
			siz ++;
			vis[u] = 1;
			mx = max(mx, g[u] - f[u]);
			u = to[u];
		} while(u != i);
		res -= mx;
	}
	if (cnt == 1 && siz == n) cout << 0 << '\n';
	else cout << res << '\n';
}
int main() {
	#ifndef ONLINE_JUDGE
		freopen("data.in", "r", stdin);
		freopen("test.out", "w", stdout);
	#endif

	ios::sync_with_stdio(false);
	cin.tie(0); cout.tie(0);

	clock_t st = clock();
	
	t = 1;
	// cin >> t;
	while (t --) solve();

	clock_t ed = clock();
	double _t = double(ed - st) / CLOCKS_PER_SEC;
	cerr << "time: " << _t << "s" << '\n';
	return 0;
}
```
::::

---

### 题解 2：题解：AT_joisc2016_i 電報

- 作者：wjyppm1403（UID 578829）
- 发布时间：2025-08-25 19:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i6w8btzh

考虑出度全为 $1$ 如何利用这个关键性质，既然要保证原图强连通且出度都为 $1$，那么经过操作后图一定是一个大环，即所有点入度为 $1$。同时容易证明原图除去一开始的合法情况一定是个基环树森林。

显然 DP 不好处理，考虑贪心，有一个显然的贪心就是将每个点保留权值最大的入边，其他入边贪心的删除即可。然而这样操作后会形成若干个环，我们需要将这些环接成一个大环，考虑这个具有什么贪心性质，发现环上必定会断开至少一条环边然后和其他环接起来。所以预处理非环边的最大权值，然后贪心地看替换环上哪个点最好即可。具体的，设 $mxc_{i}$ 为所有连向 $i$ 边中代价最大的，$crc_{i}$ 表示不属于 $i$ 所在环中连向 $i$ 边中代价最大的。那么我们贪心的选取 $mxc_{i}-crc_{i}$ 最大的即可，时间复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int MN=5e5+15;
int a[MN],c[MN],n,vis[MN],mxc[MN],crc[MN],ans;


signed main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i]>>c[i];
        ans+=c[i];
    }
    for(int i=1;i<=n;i++){
        if(!vis[i]){
            int x=i,cnt=0;
            for(;!vis[x];x=a[x]){
                vis[x]=i;
            }
            if(vis[x]==i){
                for(;vis[x]!=-1;x=a[x]){
                    vis[x]=-1;
                    cnt++;
                }
            }
            if(cnt==n){
                cout<<0;
                return 0;
            }
        }
    }
    for(int i=1;i<=n;i++){
        mxc[a[i]]=max(mxc[a[i]],c[i]);
        if(vis[i]!=-1) crc[a[i]]=max(crc[a[i]],c[i]);
    }   
    for(int i=1;i<=n;i++){
        ans-=mxc[i];
    }
    for(int i=1;i<=n;i++){
        if(vis[i]==-1){
            int minn=1e9;
            int x=i;
            for(;vis[x]==-1;x=a[x]){
                minn=min(minn,mxc[x]-crc[x]);
                vis[x]=0;
            }
            ans+=minn;
        }
    }
    cout<<ans;

    return 0;
}
```

---

### 题解 3：【JOISC 2016】电报

- 作者：lingying（UID 367653）
- 发布时间：2023-08-15 16:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/l0pp5dr0

## 题意

给定 $n$ 个点，每个点有且仅有一条出边指向 $A_i$，改变这条出边的指向需要花 $C_i$ 的代价，问把所有点强连通的最小代价。

## 解法

每个点仅有一条出边，又要强联通，那么肯定是一个环。所以我们实质上要把所有点的入度都平衡为 $1$。

一个贪心的想法，我们对于每一个点 $u$，假设 $u$ 有多条入边，那么我们保留所花代价最大的那一条，其余的全部删掉。

但是这样子不能保证删完后是合法的。例如如下一种情况：

```
4
2 3
3 5
4 5
2 5
```

我们发现 $2$ 有两条入边，按照贪心策略应该断开 $1$ 和 $2$ 的这条边，但是我们发现断开过后就不合法了，而必须去断开 $2$ 和 $4$ 的这条边。

所以这个贪心需要再加上一个限制：保持刚才的贪心策略不变，但是我们必须保证对于一个环不能全保留环边，需要断开至少一条环边。当然这里要特判 $n$ 个点本身就是一个环。

具体地，假设 $mx_i$ 表示所有连向 $i$ 的边中代价最大的，$tmx_i$ 表示所有连向 $i$ 且不属于 $i$ 所属环的边中代价最大的。对于一个环我们肯定贪心选择 $mx_i-tmx_i$ 最小的。

时间复杂度为 $O(n)$。

## 代码

```
#include<bits/stdc++.h>
using namespace std;

typedef long long ll;

const int N=1e5+5;
const int inf=0x3f3f3f3f;

int n;
int nxt[N],c[N],mx[N],tmx[N],col[N];
ll ans;
bool mark[N],vis[N];

int main()
{
	scanf("%d",&n);
	for(int i=1;i<=n;i++)scanf("%d%d",&nxt[i],&c[i]);
	for(int i=1;i<=n;i++)ans+=c[i];
	for(int i=1;i<=n;i++)mx[nxt[i]]=max(mx[nxt[i]],c[i]);
	for(int i=1;i<=n;i++)if(!col[i])
	{
		int u;
		for(u=i;!col[u];u=nxt[u])col[u]=i;
		if(col[u]==i)
		{
			int cnt=0;
			for(int v=u;!mark[v];v=nxt[v])mark[v]=1,cnt++;;
			if(cnt==n)return putchar('0'),putchar('\n'),0;
		}
	}
	for(int i=1;i<=n;i++)
		if(!mark[i])
			tmx[nxt[i]]=max(tmx[nxt[i]],c[i]);
	for(int i=1;i<=n;i++)ans-=mx[i];
	for(int i=1;i<=n;i++)if(mark[i]&&!vis[i])
	{
		int mn=inf;
		for(int u=i;!vis[u];u=nxt[u])vis[u]=1,mn=min(mn,mx[u]-tmx[u]);
		ans+=mn;
	}
	cout<<ans,putchar('\n');
	return 0;
}
```

---

### 题解 4：题解：AT_joisc2016_i 電報

- 作者：Priestess_SLG（UID 1254235）
- 发布时间：2025-03-19 11:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lpdrrgcp

考虑什么时候图合法。很显然，当且仅当图有且仅有一个环构成时图合法。更确切的说，一个图合法当且仅当：

+ 将所有的单向边扩展为双向边后图连通。
+ 图中任意一个点 $u$ 的入度为 $1$。

因此首先特判掉图已经合法的情况，剩下的情况图是一个基环森林，需要将森林中的每一个基环树都经过若干次操作使得该树中所有结点都只保留一条入边。有一个显然的贪心是说对于每一个点记录其入边所有边需要修改的权值，然后对于每一个入度 $>1$ 的点保留边权最大的入边，其余的入边删去。但是这个贪心其实是错的，此时图有可能成为若干个不连通的环。因此考虑在贪心中叠加一个条件：对于每一个环，至少需要更新一条环上的边，使其连向另一个环。

根据上述贪心策略模拟即可。时间复杂度为线性。

---

### 题解 5：流水账的代码，流水账的题解

- 作者：RedLycoris（UID 226760）
- 发布时间：2022-07-27 17:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ilbvs1nv

题目意思很清楚不解释。

我们一共有 $n$ 个点，但只有 $n$ 条有向边，还想让这张图强连通，显然是要求我们把这张图变为一个环。

稍微思考一下即可发现，这个题目等价于保留代价最大的那些链，然后删掉剩余的边进行缝缝补补。（因为最后是要变为一个环，换上每个点的入读和出度均为 $1$，如果保留的不是链的形式那么肯定有点出度或者入度大于 $1$，肯定不合法）

回头看看这个图。$n$ 个点，$n$ 条边，是一个基环树的形式。按照套路把环和树分开来看。

对于一个树点，由于要删掉大部分边使得它的入度变为 $1$，我们就可以只保留到它的边权最大的那条边。

由于这张图可能是个基环树森林，我们需要把所有的环也拼接起来，所以说，每个环上至少要断开一个点。

对于一个环，我们令 $mx_i$ 表示点 $i$ 的所有树节点儿子到 $i$ 的那条边上权值的最大值，$sum_i$ 为这些权值的和。令 $val_i$ 表示环上指向 $i$ 的那个点到 $i$ 的这条边的边权。

统计 $cnt$ 为对于一个环 $ring$ 上面的点，满足 $val_i<mx_i$ 的点的个数。

如果这个环的 $cnt > 0$，那么我们想不断白不断（管它是环点还是树点，都只能有一条入边，且断了环边仍是合法的）。

如果这个环的 $cnt=0$，那么为了满足“每个环至少要断开一个点”这个条件，我们就要找到 $val_i-mx_i$ 最小的那个点断开，使得代价最小。

ps. 有一个特例，整张图只有一个大环，且这个大环包括了所有点的时候，它既不需要和其他环拼接，也不需要让其他树点挤进来，所以答案就是 $0$。

Code:

```cpp
#include<bits/stdc++.h>
#define ll long long
#define int ll
using namespace std;
const int mxn=2e5+5;
vector<int>g[mxn];
vector<pair<int,int> >tos[mxn];
int n,a[mxn],c[mxn];
int used[mxn],cused;
int ord[mxn],cord;
int inring[mxn];
int sum[mxn],ma[mxn];
vector<vector<int> >rings;
inline void dfs(int x){
	if(used[x]==cused){//find a ring
		ord[++cord]=x;
		vector<int>ring;
		for(int i=cord-1;i;--i){
			inring[ord[i]]=1;
			ring.push_back(ord[i]);
			if(ord[i]==x)break;
		}
		rings.push_back(ring);
		return;
	}
	if(used[x])return;
	ord[++cord]=x;
	used[x]=cused;
	dfs(a[x]);
	--cord;
}
signed main(){
	ios_base::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;++i){
		cin>>a[i]>>c[i];
		g[i].push_back(a[i]);
		tos[a[i]].push_back({i,c[i]});
	}
	for(int i=1;i<=n;++i){
		if(!used[i]){
			++cused;
			cord=0;
			dfs(i);
		}
	}
	if(rings.size()==1 and rings[0].size()==n){
		cout<<0<<endl;
		return 0;
	}
	ll ans=0;
	for(int i=1;i<=n;++i){
		if(!inring[i]){
			int mx=0,sm=0;
			for(auto p:tos[i]){
				mx=max(mx,p.second);
				sm+=p.second;
			}
			ans+=sm-mx;
		}
	}
	for(vector<int>ring:rings){
		ll tot=0;
		int cnt=0,tval,delta=0;
		for(int i:ring){
			int mx=0,sm=0;
			for(auto p:tos[i]){
				if(!inring[p.first]){
					mx=max(mx,p.second);
					sm+=p.second;
				}else tval=c[p.first];
			}
			ma[i]=mx;
			sum[i]=sm;
			tot+=sum[i];
			if(tval<mx)++cnt,delta+=mx-tval;
		}
		if(cnt==0){
			ll res=11451491919810;
			for(int i:ring){
				int j=a[i];
				res=min(res,tot-ma[j]+c[i]);
			}
			ans+=res;			
		}else ans+=tot-delta;
	}
	cout<<ans<<endl;
}
```

---

