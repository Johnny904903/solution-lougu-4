# CF82C General Mobilization

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF82C

## 题目描述

伯兰王国有 $n$ 个城市，这些城市通过 $n-1$ 条铁路相连。每条铁路正好连接两座不同的城市。首都位于城市 $1$。对于每个城市，都存在一条由铁路到达首都的路径。

第 $i$ 个城市驻扎着编号为 $i$ 的部队，该部队有一个优先级 $a_{i}$。优先级数值越小，优先级越高。所有 $a_{i}$ 的数值互不相同。

有一天，伯兰国王 Berl Great 宣布全民动员，每支部队都必须赶到首都。每天，除了首都以外的每座城市都会发出一列火车。因此，每天将有 $n-1$ 列火车发车。每列火车朝首都方向前进，并在第二天到达这条铁路的另一端。每列火车有一个有限的运力 $c_{j}$，这代表该列火车一次最多可以运送的部队数量。每列火车都会沿着距离首都更近的方向出发，每次穿越一条铁路，从一个城市移动到相邻的另一个城市（并在此停下）。

在每个城市中，优先级最小（$a_{i}$ 最小）的部队优先上车，然后是下一个小的，直到火车满员或所有部队都已登车。因此，一支部队可能会在某个城市停留多天。

火车从一个城市到另一个城市的运行时间始终为 $1$ 天。所有部队同时出发，最终汇集于首都，并不再离开。每支部队会沿着从自己城市到首都的最短简单路径前进，无论到达路程需要多少天。

你的任务是求出每支部队从出发地前往首都需要多少天。计时从第 $0$ 天开始。

## 输入格式

第一行包含一个整数 $n$（$1\leq n\leq 5000$），表示伯兰的城市数量。  
第二行包含 $n$ 个用空格分隔的整数 $a_{1},a_{2},...,a_{n}$，其中 $a_{i}$ 表示分布在第 $i$ 个城市的部队优先级。所有 $a_{i}$ 互不相同（$1\leq a_{i}\leq 10^{9}$）。  
接下来的 $n-1$ 行，每行包含三个整数 $v_{j},u_{j},c_{j}$，$v_{j}$ 和 $u_{j}$ 表示第 $j$ 条铁路连接的两个城市编号，$c_{j}$ 表示该铁路最大运力（$1\leq v_{j},u_{j}\leq n$，$v_{j}\neq u_{j}$，$1\leq c_{j}\leq n$）。

## 输出格式

输出一个长度为 $n$ 的序列 $t_{1}, t_{2}, \ldots, t_{n}$，其中 $t_{i}$ 表示第 $i$ 个城市的部队到达首都所需的天数。用空格分隔。

## 样例

### 样例输入 #1

```text
4
40 10 30 20
1 2 1
2 3 1
4 2 1
```

### 样例输出 #1

```text
0 1 3 2 
```

### 样例输入 #2

```text
5
5 4 3 2 1
1 2 1
2 3 1
2 4 1
4 5 1
```

### 样例输出 #2

```text
0 1 4 2 3 
```

## 提示

由 ChatGPT 5 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：CF82C General Mobilization 题解

- 作者：lmgoat（UID 321568）
- 发布时间：2022-02-11 20:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e7kq7486

## 题意简述
有一个国家有 $n$ 个城市，这 $n$ 个城市构成了一棵树。每个城市初始时有一个师的军队，第 $i$ 个师的优先级为 $a_i$。现在所有师都要沿最短路径去到首都 1 号城市。第 $i$ 条边连接的两个城市之间有一辆火车，每天可以被 $c_i$ 个师通过。如果同一天有多个师需要通过第 $i$ 条边， $a$ 值低的师先通过。从第 0 天开始算，求出每个点到达首都的时间。
## Solution
先从 1 号城市 *dfs*，记录每一个城市的前驱和这条边的 $c$ 值，从而记录最短路径。显然一个师不会受 $a$ 值比它小的师的影响，所以按 $a$ 值从小到大排序，方便处理。之后枚举每个师，顺着前驱向根走。每到一个点，只要能算出等待的时间就行了。可以暴力维护这个东西。用一个二维数组记录在每一天每个点连接其父亲的火车已经容纳了几个师。在算等待时间的时候直接从当前时间往后枚举天数，找到第一个还没装满的火车加入即可。

看上去很暴力，但能过，实际跑出来相当于常数大点的 $\Theta(n^2)$。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
int read() {
	int f(0),x(0);
	char ch=getchar();
	while(!isdigit(ch)) f|=(ch=='-'),ch=getchar();
	while(isdigit(ch)) x=x*10+ch-'0',ch=getchar();
	return f?-x:x;
}
void write(int x) {
	if(x>=10) write(x/10);
	putchar(x%10+'0');
}
const int N=5005;
int n,ans[N];
int hed[N],nxt[N<<1],to[N<<1],c[N<<1],cnt;
void add(int x,int y,int cc) {nxt[++cnt]=hed[x],to[cnt]=y,c[cnt]=cc,hed[x]=cnt;}
struct node {
	int v,id;
	bool operator < (const node &y) const{
		return v<y.v;
	}
} a[N];
int fa[N],d[N];
void dfs(int x,int fath,int dd) {
	fa[x]=fath,d[x]=dd;
	for(int i=hed[x];i;i=nxt[i])
		if(to[i]!=fath) dfs(to[i],x,c[i]);
}
int b[N][N];
signed main() {
	n=read();
	for(int i=1;i<=n;++i) a[i].v=read(),a[i].id=i;
	sort(a+1,a+1+n);
	for(int i=1,x,y,cc;i<n;++i) {
		x=read(),y=read(),cc=read();
		add(x,y,cc),add(y,x,cc);
	}
	dfs(1,0,0);
	for(int i=1;i<=n;++i) {
		int x=a[i].id,res=0;
		while(x!=1) {
			for(int i=res;;++i)
				if(b[x][i]<d[x]) {
					++b[x][i],res+=(i-res)+1;
					break;
				}
			x=fa[x];
		}
		ans[a[i].id]=res;
	} 
	for(int i=1;i<=n;++i) write(ans[i]),putchar(' ');
	return 0;
}
```

---

### 题解 2：CF82C General Mobilization

- 作者：lxuyinc（UID 735687）
- 发布时间：2023-08-31 17:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e3160lsn

## 前言

### 注：原题解有笔误之处，再次修改，望周知。

- **“其实世上本没有翻译，看不懂的人多了，也便有了翻译。”**

## 题意

本题的题意概括简洁明了，便不多赘述。

~~其实我也不知道还能怎么解释得更好。~~


## 思路

默认一号节点为根，理想情况下，即当边权足够大的情况下，那么各点到一号节点的用时就是两点间的边数，但边权实际上限制了通过的军队数，怎么办？

### 到这里的时候，脑海里有了几种想法：

- 想到限流时，下意识就想打个网络流，但看了看题目难度，想想应该不可做，至少就我的能力而言。

- 从叶子节点出发跳祖先，每次汇合时判断是否有要留下的，但看了看时间复杂度会炸，就我自己打的暴力代码而言，不可行。

### 想到这里，思路也差不多出来了：

$n\leq 5000$ 能接受 $\operatorname O(n^2)$ 的时间复杂度，既然边跳边判断不可行，那就且先跳了再说。

我们选择从根节点开始 DFS 遍历整棵树，记录下最短路径。

一个值得思考的点,即 $a$ 值较小者不受较大者的影响，则依次进行从小到大排序。

之后就是模拟了：
暴力枚举每个点，沿着路径跳父节点，注意处理等待时间，处理时可以用一个二维数组维护边权使用程度（按题意来说就是维护火车容纳师的数量，从该天向后枚举，直到有空车可容纳），最后用一维数组储存答案便可。

## code


```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e3+2;
int n,fa[N],wi[N],sum[N],h[N],cnt;
struct edge{
	int nxt,to,val;
} e[N<<1];
void add(int u,int v,int w){
	e[++cnt].nxt=h[u];
	e[cnt].to=v;
	e[cnt].val=w;
	h[u]=cnt;
}
struct node{
	int pr,id;
	friend bool operator <(node a,node b){
		return a.pr<b.pr;
	}
} s[N];
void dfs(int u,int f,int w){
	fa[u]=f;
	wi[u]=w;
	for(int i=h[u];i;i=e[i].nxt){
		int v=e[i].to;
		if(v==f) continue;
		dfs(v,u,e[i].val);
	}
}
int dis[N][N];
int main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>s[i].pr;
		s[i].id=i;
	}
	sort(s+1,s+1+n);
	for(int i=1,u,v,w;i<n;i++){
		cin>>u>>v>>w;
		add(u,v,w);add(v,u,w);
	}
	dfs(1,0,0);
	for(int i=1;i<=n;i++){
		int u=s[i].id,ret=0;
		while(u>1){
			for(int j=ret;;j++){
				if(dis[u][j]<wi[u]){
					dis[u][j]++;
                    ret=j+1;
					break;
				}	
			}
			u=fa[u];
			sum[s[i].id]=ret;
		}
	}
	for(int i=1;i<=n;i++) cout<<sum[i]<<" ";
	return 0;
}
```

---

### 题解 3：题解：CF82C General Mobilization

- 作者：__Cyrene（UID 1804375）
- 发布时间：2026-10-06 23:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zlvui922

CF 上搜 ds 标签进来的，第一眼没看数据范围，想了半天信息怎么快速维护想不出来，最后一看 $n \le 5000$，好嘛原来就是个大模拟。。。那这题跟 ds 有零个关系。。。

观察到一个重要性质：**优先级高**的军队怎么移动完全**不受优先级低的军队的影响**。于是我们如果**按 $a_i$ 从小到大排序**，先处理优先级高的军队的移动过程是肯定正确的。

然后你发现这道题根本没有办法对单个点做到亚线性时间维护，由于 $n \le 5000$ 因此直接**暴力模拟**整个过程。先一遍 DFS 预处理出每个节点的**父节点**和连接父节点的**前驱边**，记 $Time_{i,j}$ 表示第 $i$ 天第 $j$ 条边的**剩余容量**。加边的时候初始化每一天的边权为 $w$。模拟的过程就是对每一个点跳前驱边，如果跳到当前的 **$Time_{i,j} > 0$** 就**继续跳**，同时答案计数和天数 $+1$，否则就只增加答案计数和天数直到 $Time_{i,j} > 0$。

注意终止条件是 $j=1$ 不是 $j=0$，否则你就会因为  $pre_1$ 的容量始终是 $0$ 而进入死循环。

时间复杂度 $O(n^2)$。
```cpp
#include<bits/stdc++.h>
#define LoveCyrene ios :: sync_with_stdio(false), cin.tie(nullptr), cout.tie(nullptr)
using namespace std;;
constexpr int N = 5178;

struct ARMY{ int a, id;} b[N];
#define a(i) b[i].a
#define id(i) b[i].id

int fa[N], pre[N];//父节点，前驱边 
int Time[N][N];//第i天第j条边的剩余容量 
int ans[N];

struct ED{ int v, w; };
vector<ED> tree[N];

map<pair<int, int>, int> mpe; 

void add_edge(int n, int u, int v, int w){
	static int i = 0;
	tree[u].push_back({v, w});
	tree[v].push_back({u, w});
	if(u > v) swap(u, v);
	mpe[{u, v}] = ++i;
	for (int j = 1; j <= n; ++j) Time[j][i] = w;
}

void dfs(int u, int f){
	fa[u] = f;
	pre[u] = mpe[{min(u, f), max(u, f)}];
	for (auto e : tree[u]) if(e.v != f) dfs(e.v, u);
}

void Anastasya(int n){
	sort(b + 1, b + n + 1, [&](auto x, auto y){ return x.a < y.a; });
	dfs(1, 0);
	for (int i = 1; i <= n; ++i){
		for (int j = id(i), k = 1; ~-j; ++k, ++ans[id(i)]){
			if(Time[k][pre[j]]){
				Time[k][pre[j]]--;
				j = fa[j];
			}
		}
	}
}

signed main(){
	LoveCyrene;
	int n; cin >> n;
	for (int i = 1; i <= n; ++i) cin >> a(i), id(i) = i;
	for (int u, v, w, i = 1; i < n; ++i) cin >> u >> v >> w, add_edge(n, u, v, w);
	Anastasya(n);
	for (int i = 1; i <= n; ++i) cout << ans[i] << ' '; 
    return 0;
}
```

---

### 题解 4：CF82C General Mobilization sol

- 作者：y_kx_b（UID 592895）
- 发布时间：2023-09-21 13:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bv1578y4

[题目传送门](https://www.luogu.com.cn/problem/CF82C)

$n\leqslant 5000$，看上去真的很像神奇的 dp 呢。~~（实际上就是暴力）~~

Sol1：$O(n^2\log n)$

~~还以为 $n=5000$ 就是卡这个做法的，结果我这个做法跑的比 $O(n^2\alpha(n))$ 还快/oh。~~

设 $ans_{u,v}$ 表示 $v$ 点的人向上到 $u$ 点耗时，考虑转移：$u$ 子树内的点都在 $u$ 点（到达 $u$ 点的时间都已知），我们要模拟地算出他们向上爬到 $fa_u$ 点的耗时。

那么按时间为第一关键字排序，每次把所有到达 $u$ 点时间均为 $t$ 的点按 $a_i$ 为关键字放入一个小根堆，然后 pop （$u$ 到  $fa_u$ 的边权）个点将其 $ans$ 设为 $t+1$，剩余的点可以视为是在 $t+1$ 时刻插入的，然后继续插入所有 $t+1$ 的点重复上述过程即可。（当堆里没有元素的时候我们可以直接令 $t$ 为下一个元素的 $t$。）

单次复杂度 $O(siz_u\log n)$，其中 $siz_u$ 表示 $u$ 的子树大小。总复杂度 $O(n^2\log n)$。代码实现有点复杂。[code](https://codeforces.com/contest/82/submission/224244036)。

Sol2：$O(n^2\alpha(n))$

考虑到 $a$ 大的一定不会影响 $a$ 小的，那么我们按照 $a$ 从小到大处理每个点。剩下就是模拟了：如果当前边这个时刻满了就尝试下一个时刻，在第一个不满的时刻走这条边。暴力复杂度我不会证，于是写了并查集（`fa[i]` 为大于等于 $i$ 的时刻里第一个不满的时刻）优化“找某时刻右边的第一个不满时刻”这一过程。

upd：后来发现这样写需要证明最终答案 $\leqslant n$ 才行（不然数组爆了）。感性证明一下：假设所有 $c_i$ 都为 $1$。那么考虑 $u\to fa_u$ 这条边，一定是在 $siz_u$ 的时间内把子树内所有点运完的（每次运一个）。连续性可以归纳证明（单个点当然是连续的；儿子的子树都是连续的，那第 $1$ 时刻起一直到儿子的子树运完为止必定有儿子到该点，所以不会断）。如果加大 $c_i$，答案不劣。所以每个点到根节点所花时间一定不超过 $n$。

[code](https://codeforces.com/contest/82/submission/224244565)。

解法很多，其他解法可以参照其他题解。

撒花……？

---

### 题解 5：CF82C General Mobilization

- 作者：Tx_Lcy（UID 253608）
- 发布时间：2022-10-11 10:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ldob7uu7

[题目传送门](https://www.luogu.com.cn/problem/CF82C)
## 思路
简单题。

考虑先对点按 $a_i$ 从小到大排序，然后就变成了模拟题。

先一遍 $\verb!dfs!$ 求出每一个节点的 $pre$，然后接下来暴力跳，若该节点已经变成 $1$ 或该节点与该节点的 $pre$ 之间的边的容量已经被用完了，那么改不了，否则改为该点的 $pre$。

时间复杂度 $O(n^2)$。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int const N=5e3+10;
struct node{int w,id,yuan;}w[N];
inline bool cmp(node x,node y){return x.w<y.w;}
vector<int>a[N];
int b[N][N],pre[N],q[N];
inline void dfs(int x,int fa){pre[x]=fa;for (auto v:a[x]) if (v!=fa) dfs(v,x);}
signed main(){
    //读入
    for (int i=1;i<=n;++i) 读入,w[i].id=w[i].yuan=i;
    for (int i=1;i<n;++i){
        int u,v,w;
        io.read(u);io.read(v);io.read(w);
        a[u].push_back(v);
        a[v].push_back(u);
        b[u][v]=b[v][u]=w;
    }
    dfs(1,0);
    sort(w+1,w+n+1,cmp);
    for (int p=1;p<n;++p){
        vector< pair<int,int> >rever;
        for (int i=1;i<=n;++i){
            if (w[i].id==1 || !b[w[i].id][pre[w[i].id]]) continue;
            rever.push_back({w[i].id,pre[w[i].id]});
            --b[w[i].id][pre[w[i].id]];
            --b[pre[w[i].id]][w[i].id];
            w[i].id=pre[w[i].id];
            if (w[i].id==1){q[w[i].yuan]=p;}
        }
        for (auto i:rever) ++b[i.first][i.second],++b[i.second][i.first];
    }
    for (int i=1;i<=n;++i) io.write(q[i]),io.push(' ');io.push('\n');
    return 0;
}
```

---

