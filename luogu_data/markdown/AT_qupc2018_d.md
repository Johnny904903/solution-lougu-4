# AT_qupc2018_d Novelist

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 贪心, 优先队列
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_qupc2018_d

## 题目描述

Treeone 君在异世界转生后决定以冒险者身份接商人的护卫任务来赚取金钱。

在他转生后的高桥王国中，除了王都以外还有 $N$ 个城市，每个城市都被编号为 $1,\ 2,\ \ldots,\ N$。从王都到城市 $i$ 的移动需要 $T_i$ 天。

有 $M$ 个从王都出发到其他城市的护卫任务，每个任务的描述如下：第 $i$ 个任务在王都的出发时间是第 $A_i$ 天，任务要求到达城市 $X_i$ 的时间是 $A_i + T_{X_i}$ 天。

此外，还有 $L$ 个从城市到王都的护卫任务，每个任务的描述如下：第 $i$ 个任务在城市 $Y_i$ 出发的时间是第 $B_i$ 天，任务要求到达王都的时间是 $B_i + T_{Y_i}$ 天。

**包括出发日和到达日在内，Treeone同一天不能接受多个委托。** 另外，**不接受委托时，不会在城市之间移动。** 最终，他能够接受的最大任务数是多少？

注意：Treeone 君一开始在王都，并且完成所有选中的任务后可以待在任何城市。

## 输入格式

输入的格式如下：

> $N$ $M$ $L$
>
> $T_1$ $T_2$ $...$ $T_N$
>
> $X_1$ $A_1$
>
> $X_2$ $A_2$
>
> $...$
>
> $X_M$ $A_M$
>
> $Y_1$ $B_1$
>
> $Y_2$ $B_2$
>
> $...$
>
> $Y_L$ $B_L$

## 输出格式

输出一个整数，即能够接受的最大任务数。

## 样例

### 样例输入 #1

```text
2 3 2
3 1
1 1
2 2
1 6
1 5
2 4
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
1 2 2
0
1 1
1 2
1 1
1 3
```

### 样例输出 #2

```text
2
```

## 提示

### 样例解释 #1

通过选择以下任务，Treeone 君可以获得 $3$ 枚金货：
- 第 $2$ 天从王都出发，到达城市 $2$。
- 第 $4$ 天从城市 $2$ 出发，到达王都。
- 第 $6$ 天从王都出发，到达城市 $1$。

### 样例解释 #2

在这个输入示例中，Treeone 君可以接受 $2$ 个任务，满足所有时间不冲突的条件。

### 数据范围

- $1 \le N,M,L \le 10^5$；
- $0 \le T_i \le 10^9$；
- $1 \le X_i \le N$；
- $1 \le A_i \le 10^9$；
- $1 \le Y_i \le N$；
- $1 \le B_i \le 10^9$；
- 任务互不相同；
- 输入的所有数据均为整数。

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_qupc2018_d Novelist

- 作者：ssy666666（UID 1305759）
- 发布时间：2026-07-18 17:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rd60jo56

## 正确解法

来看看答案长什么样子。

由题意可知，我们的路线一定是这样的：

$$0 \rightarrow u_1 \rightarrow 0 \rightarrow u_2 \dots$$

首先，如果我们从 $0$ 号点到达了一个点 $v$，我们一定会选择最近的一个从 $v \rightarrow 0$ 的任务。

简单证明一下：考虑反证，假设这一点不成立，那么我们会选择更晚的一个任务，而到达 $0$ 号点的时刻肯定更晚，更难接到任务，而选更早的必然不劣。

因此，我们考虑把问题转化：对于每个从 $0$ 到 $v$ 的任务，我们把 $0 \rightarrow v \rightarrow 0$ 的过程合起来，它所占用的时间段一定是固定的。

对于每一个 $0$ 到 $v$ 的任务，我们通过二分计算它所占用的时间。问题变为有 $m$ 个区间，要选取尽量多的区间，使它们没有交。

这个贪心就很简单了，我们按照右端点排序，选择与当前没有交的里面右端点最近的即可。

## AC Code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std ;
const int MAXN = 5e5 + 7 ;
int t[MAXN] ;
int num[MAXN] , lst ;

struct Entrust {
	int u , t ;
};

Entrust p[MAXN] ;
Entrust q[MAXN] ;
vector<int> k[MAXN] ;

struct Node {
	int l , r ;
};

Node h[MAXN] ;
Node w[MAXN] ;
signed main() {
//	freopen("entrust.in" , "r" , stdin) ;
//	freopen("entrust.out" , "w" , stdout) ;
	
	ios::sync_with_stdio(0) ;
	cin.tie(0) ;
	cout.tie(0) ;
	
	int n , m , l ;
	cin >> n >> m >> l ;
	
	for (int i = 1 ; i <= n ; i ++) {
		cin >> t[i] ;
	}
	
	for (int i = 1 ; i <= m ; i ++) {
		cin >> p[i].u >> p[i].t ;
		num[i] = p[i].t ;
	}
	
	for (int i = 1 ; i <= l ; i ++) {
		cin >> q[i].u >> q[i].t ;
	}
	
	sort (p + 1 , p + 1 + m , [](Entrust i , Entrust j) -> bool {
		return i.t < j.t ;
	}) ;
	sort (q + 1 , q + 1 + l , [](Entrust i , Entrust j) -> bool {
		return i.t < j.t ;
	}) ;
	
	for (int i = 1 ; i <= l ; i ++) {
		k[q[i].u].push_back(q[i].t) ;
	}
	
	for (int i = 1 ; i <= m ; i ++) {
		if (k[p[i].u].size() == 0 or k[p[i].u].back() <= p[i].t + t[p[i].u])	continue ;
		int dir = upper_bound(k[p[i].u].begin() , k[p[i].u].end() , p[i].t + t[p[i].u]) - k[p[i].u].begin() ;
		h[i] = {p[i].t , k[p[i].u][dir] + t[p[i].u]} ;
	}
	
	sort (h + 1 , h + 1 + m , [](Node i , Node j) -> bool {
		return i.r < j.r ;
	}) ;
	
	int ans = 0 , now = 0 ;
	for (int i = 1 ; i <= m ; ) {
		while (h[i].l <= now)	i ++ ;
		if (i > m)	break ;
		now = h[i].r ;
		ans += 2 ;
	}
	
	for (int i = 1 ; i <= m ; i ++) {
		if (p[i].t > now) {
			ans ++ ;
			break ;
		}
	}
	cout << ans ;
	
	return 0 ;
}
```

---

### 题解 2：题解：AT_qupc2018_d Novelist

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-11-10 16:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xh7276s1

注意到只有任务才能离开城市，所以建图，每个城市的任务按时间排序，然后连成链，这样能表达随时间流逝可以接在该城市的下一个任务。\
考虑任务建图，显然任务只需要到达第一个可以到另一个城市的任务即可，表示能接到这个任务。\
最后 toposort+dp 求解最长路。\
时间 $O(N\log N)$
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e6;
int h[N],val[N],e[N],to[N],w[N],idx;
void add(int x,int y,int z){
	e[++idx]=y,w[idx]=z,to[idx]=h[x],h[x]=idx;
}
int n,m,l;
int t[N],y[N],b[N];
struct tulip{
	int x,a;
	bool operator<(const tulip&z)const{
		return a<z.a;
	}
}tsk[N];
vector<int>g[N];
int pre[N];
void init(){
	scanf("%lld%lld%lld",&n,&m,&l);
	for(int i=1;i<=n;i++){
		scanf("%lld",&t[i]);
	}
	for(int i=1;i<=m;i++){
		scanf("%lld%lld",&tsk[i].x,&tsk[i].a);
	}
	tsk[++m]={0,(int)2e9+1};
	sort(tsk+1,tsk+1+m);
	for(int i=1;i<=l;i++){
		scanf("%lld%lld",&y[i],&b[i]);
		g[y[i]].push_back(b[i]);
	}
	for(int i=1;i<=n;i++){
		g[i].push_back(2e9+1);
		pre[i]=pre[i-1]+(int)g[i].size();
	}
	for(int i=1;i<=n;i++){
		sort(g[i].begin(),g[i].end());
		for(int j=1;j<=(int)g[i].size()-1;j++){
			add(m+pre[i-1]+j,m+pre[i-1]+j+1,0);
			int x=g[i][j-1],ed=x+t[i];
			int pos=upper_bound(tsk+1,tsk+1+m,(tulip){0,ed})-tsk;
			add(m+pre[i-1]+j,pos,1);
		}
	}
	for(int i=1;i<=m-1;i++){
		int tg=tsk[i].x,ed=tsk[i].a+t[tg];
		int pos=upper_bound(g[tg].begin(),g[tg].end(),ed)-g[tg].begin()+1;
		add(i,m+pre[tg-1]+pos,1),add(i,i+1,0);
	}
}
int dis[N],in[N];
void dp(){//起点 1,终点 m,以及每个城市的最后一个任务 
	int len=m+l+n;//总节点数
	fill(dis+2,dis+1+len,-1e9);
	for(int i=1;i<=len;i++){
		for(int j=h[i];j;j=to[j]){
			in[e[j]]++;
		}
	}
	queue<int>q;
	for(int i=1;i<=len;i++){
		if(in[i]==0)q.push(i);
	}
	while(q.size()){
		int u=q.front();q.pop();
		for(int i=h[u];i;i=to[i]){
			dis[e[i]]=max(dis[e[i]],dis[u]+w[i]);
			if(--in[e[i]]==0){
				q.push(e[i]);
			}
		}
	}
	int ans=dis[m];
	for(int i=1;i<=n;i++){
		ans=max(ans,dis[m+pre[i]]);
	}
	printf("%lld",ans);
}
signed main(){
//	freopen("entrust.in","r",stdin);
//	freopen("entrust.out","w",stdout);
	init();
	dp();
}
```

---

### 题解 3：题解：AT_qupc2018_d Novelist

- 作者：Havefunn（UID 1100601）
- 发布时间：2026-07-18 14:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s7yyfo5q

给出一个非贪心的 dp 做法。

#### 题目
共有 $N + 1$ 个点，其中 $0$ 号点为王都，有 $M$ 个从 $0$ 出发的任务和 $L$ 个从其他点回 $0$ 的任务，给出各任务的开始时间和各边的边权（经过需要的时间）。

#### 思路
可想到贪心，但在考场上并不太确定贪心的正确性。考虑将所有任务视为出发事件，分为去程和返程两种类型，按出发时间排序。然后维护两个状态：
 * $answ$：当前时刻已回到王都的最多任务完成数量。
 * $ansc_i$：当前时刻已到达城市 $i$ 的最多任务完成数量。

用一个优先队列来存放此类到达事件，分为到达时间，城市和完成数。按照时间升序弹出，以更新状态。现思考每个时间如何更新答案：
 * 每次取下一个出发事件时间与队列中最先到达时间的较小值作当前时间 $cur$。
 * 先处理过期的：弹出到达时间小于 $cur$ 的时间，更新答案。
 * 再处理当前出发的：
   * 去程：到达城市 $x$，答案增加，即 $answ+1$。
   * 返程：若可达，则返回王都，即 $ansc_y +1$。
 * 最后弹出当前到达的，并更新状态。
#### 代码
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int N = 1e5+5;
struct node{
	ll tim;
	int typ,c;
};
struct arriv{
	ll tim;
	int c;
	ll val;
	bool operator>(const arriv& other) const{
		return tim>other.tim;
	}
};
int n,m,l,cnt;
ll t[N],ansc[N],ans,answ;
vector<node> eve;
priority_queue<arriv,vector<arriv>,greater<arriv>> q;
bool cmp(node a,node b){
	return a.tim<b.tim;
}
void update(){
	arriv a=q.top();
	q.pop();
	if(a.c==0)
		answ=max(answ,a.val);
	else
		ansc[a.c]=max(ansc[a.c],a.val);
	ans=max(ans,a.val);
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	//freopen("entrust.in","r",stdin);
	//freopen("entrust.out","w",stdout);
	cin>>n>>m>>l;
	for(int i=1;i<=n;i++) 
		cin>>t[i];
	for(int i=1;i<=m;i++){
		int x; 
		ll a;
		cin>>x>>a;
		eve.push_back({a,0,x});
	}
	for(int i=1;i<=l;i++){
		int y; 
		ll b;
		cin>>y>>b;
		eve.push_back({b,1,y});
	}
	sort(eve.begin(),eve.end(),cmp);
	memset(ansc,-1,sizeof(ansc));
	int siz=eve.size();
	while(cnt<siz||q.size()){
		ll cur;
		if(cnt<siz&&q.size()){
			cur=min(eve[cnt].tim,q.top().tim);
		}else if(cnt<siz){
			cur=eve[cnt].tim;
		}else{
			cur=q.top().tim;
		}
		while(q.size()&&q.top().tim<cur)
			update();
		if(cnt<siz&&eve[cnt].tim==cur){
			while(cnt<siz&&eve[cnt].tim==cur){
				node e=eve[cnt];
				if(e.typ==0){
					ll arrive=cur+t[e.c];
					ll val=answ+1;
					q.push({arrive,e.c,val});
				}else{
					int y=e.c;
					if(ansc[y]!=-1){
						ll arrive=cur+t[y];
						ll val=ansc[y]+1;
						q.push({arrive,0,val});
					}
				}
				cnt++;
			}
			while(q.size()&&q.top().tim==cur)
				update();
		}else{
			while(q.size()&&q.top().tim==cur)
				update();
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 4：题解：AT_qupc2018_d Novelist

- 作者：Jerrycyx（UID 545986）
- 发布时间：2025-08-29 16:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3lpw8dc1

设王都为 $0$ 号点，可以发现最终的路径一定是 $0 \rightarrow A \rightarrow 0 \rightarrow B \rightarrow 0 \rightarrow C \rightarrow 0 \rightarrow \dots$，所以考虑把 $0 \rightarrow x \rightarrow 0$ 一个来回作为一个整体处理，这样就不用考虑 $x$ 具体是什么了。

对于每一个 $x \in [1, n]$，**按照出发时间从前往后枚举**所有 $x \rightarrow 0$ 任务（假设出发时间为 $t$），我们要给它找一个对应的 $0 \rightarrow x$ 任务。利用贪心思想，显然我们希望在 $x$ 逗留的时间越短越好，所以要匹配的就是**到达 $x$ 的时间在 $t$ 以前的未被匹配过的最晚的 $0 \rightarrow x$ 任务**。

这个可以用双指针或者二分解决。

> 问：为什么在枚举的时候可以尽量匹配，而不用担心导致后面的 $x \rightarrow 0$ 任务匹配不够优？（换言之，为什么可以贪心地匹配？）
>
> 答：我们已经按照出发时间从前往后在枚举 $x \rightarrow 0$ 了，前面的 $x \rightarrow 0$ 任务把一个 $0 \rightarrow x$ 任务让给后面的任务来匹配，一定不如前面的直接匹配掉更优秀。因为前面的匹配掉以后，整个 $0 \rightarrow x \rightarrow 0$ 的出发时间不变，而到达时间更早了。

于是我们就得到了一系列时间区间 $[l_i,r_i]$，各自表示一个 $0 \rightarrow x \rightarrow 0$ 任务。我们只需要在区间不重合的前提下，尽可能多的选择区间就行了。

这是一个非常经典的贪心题目（区间调度问题）。直接将这些区间按照右端点从小到大为第一关键字，左端点从大到小为第二关键字排序，然后尽量能匹配就匹配就行了。

注意最后判断一下能不能额外走一个 $0 \rightarrow x$ 但是不再回来（即能不能多走半个来回）。

```cpp
#include <vector>
#include <cassert>
#include <iostream>
#include <algorithm>
using namespace std;

typedef long long LL;
typedef pair<LL, LL> PLL;
constexpr int MAXN = 1e5 + 5;
int n, m1, m2;
LL a[MAXN];
vector<LL> att[MAXN], ats[MAXN];
vector<PLL> path;

int main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr), cout.tie(nullptr);
	
	cin >> n >> m1 >> m2;
	for (int i = 1; i <= n; i++)
		cin >> a[i];
	for (int i = 1; i <= m1; i++)
	{
		int x; LL v; cin >> x >> v;
		att[x].push_back(v);
	}
	for (int i = 1; i <= m2; i++)
	{
		int x; LL v; cin >> x >> v;
		ats[x].push_back(v);
	}
	for (int i = 1; i <= n; i++)
	{
		sort(att[i].begin(), att[i].end());
		sort(ats[i].begin(), ats[i].end());
	}
	//双指针
	for (int x = 1; x <= n; x++)
	{
		int p = 0, prp = -1;
		for (int t : ats[x])
		{
			//注意这里是小于号，以保证到达的当天不能接任务
			while (p < (int)att[x].size() && att[x][p] + a[x] < t) p++;
			if (p && p > prp)
			{
				path.push_back({att[x][p - 1], t + a[x]});
				att[x][p - 1] = -1;
			}
			prp = p;
		}
	}
	sort(path.begin(), path.end(), [&](PLL x, PLL y){
		return x.second == y.second ? x.first > y.first : x.second < y.second;
	});
	LL lsr = 0; int ans = 0;
	for (PLL t : path)
		if (t.first > lsr) ans += 2, lsr = t.second;
	bool flag = false; //能否额外再走一次
	for (int x = 1; x <= n; x++)
	{
		for (int t : att[x])
			if (t > lsr)
			{
				flag = true;
				break;
			}
		if (flag) break;
	}
	if (flag) ans++;
	cout << ans << '\n';
	return 0;
}
```

---

### 题解 5：题解：AT_qupc2018_d Novelist

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-09-03 14:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tv9xx17y

容易发现，答案的组成，一定是去一次回来一次，可能再加一个去一次。

对于所有的去一次回一次，求一下起始时间，最后等价于选尽量多的不交区间，这是很经典的题，直接按右端点排序后贪心选取即可。

这样子求出来不仅求出不交区间个数，还可以求出最后的右端点。然后枚举一下每个城市最后一次出发的任务，能出发就出发，多完成一次委托。

---

### 题解 6：题解：AT_qupc2018_d Novelist

- 作者：__owowow__（UID 1333713）
- 发布时间：2025-03-11 17:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nbj782zq

## AT_qupc2018_d Novelist 题解
## 思路
对于每个城市 $i$，先对 $t2_i$（从城市 $i$ 出发返回王都的任务出发时间列表）进行排序，方便二分查找。

遍历每个城市 $i$ 以及从王都出发前往城市 $i$ 的任务（出发时间为 $v$），通过二分查找在 $t2_i$ 中找到第一个大于 $v + t_i$ 的时间 $t2_{i,o}$。

对 $vc$ 按照从王都出发的任务时间从大到小进行排序。

遍历 $vc$ 中的每个二元组 $(l, r)$，其中 $l$ 表示从王都出发的任务时间，$r$ 表示对应的从城市返回王都的任务完成时间。

对于计算最大任务数，分为三种可能：
- 只从王都出发的任务数量的 $2$ 倍减 $1$（因为最后一次可以只出发不返回）
- 有往返的任务数量的 $2$ 倍。
- 之前记录的 $ans$。

取这三个值中的最大值即可。
## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 1e5+5;
int n, m1, m2, t[N], ans, s1, s2, l1 = -1, l2 = -1;
vector<int> t1[N], t2[N];
vector<pair<int, int >> vc;
signed main() {
	scanf("%d%d%d", &n, &m1, &m2);
	for (int i = 1; i <= n; ++i)
		scanf("%d", &t[i]);
	for (int i = 1, x, y; i <= m1; ++i) {
		scanf("%d%d", &x, &y);
		t1[x].push_back(y);
	}
	for (int i = 1, x, y; i <= m2; ++i) {
		scanf("%d%d", &x, &y);
		t2[x].push_back(y);
	}
	for (int i = 1; i <= n; ++i) {
		sort(t2[i].begin(), t2[i].end());
		for (auto v: t1[i]) {
			int o = upper_bound(t2[i].begin(), t2[i].end(), v + t[i]) - t2[i].begin();
			if (o == t2[i].size()) vc.emplace_back(v, -1);
			else vc.emplace_back(v, t2[i][o] + t[i]);
		}
	}
	sort(vc.begin(), vc.end(), greater<>());
	for (auto [l, r] : vc) {
		if (r == -1) {
			if (l1 == -1) s1 = 1, l1 = l;
		}
		else {
			if (l2 == -1 || l2 > r) l2 = l, ++s2;
			if (l1 != -1 && l1 > r) l1 = l, ++s1;
		}
		ans = max({ans, 2 * s1 - 1, 2 * s2});
	}
	printf("%d", ans);
	return 0;
}
```

---

