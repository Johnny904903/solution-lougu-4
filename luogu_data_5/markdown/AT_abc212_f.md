# AT_abc212_f [ABC212F] Greedy Takahashi

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc212_f

## 题目描述

有 $N$ 座城市，编号为 $1,2,\ldots,N$，以及在这些城市之间运行的 $M$ 辆公交车。

第 $i$ 辆公交车会在时刻 $S_i+0.5$ 从城市 $A_i$ 出发，并在时刻 $T_i+0.5$ 到达城市 $B_i$。

高桥准备乘坐公交车在城市间移动。

假设高桥当前位于城市 $p$，当前时刻为 $t$，他会按照以下规则行动：

1. 如果存在从城市 $p$ 出发、发车时间不早于 $t$ 的公交车，他会选择其中发车时间最早的一辆乘坐。
2. 如果不存在符合条件的公交车，他就停留在城市 $p$，不再移动。

每次乘车抵达新的城市后，高桥都会继续遵循上述规则，直到没有可以乘坐的公交车为止。

保证所有公交车的发车时间两两不同，因此每次选择的公交车都是唯一的。

另外，换乘公交车所需的时间可以忽略不计。

现在需要回答 $Q$ 次相互独立的询问。

对于第 $i$ 次询问：

- 高桥在时刻 $X_i$ 从城市 $Y_i$ 开始行动。
- 你需要确定在时刻 $Z_i$，高桥位于哪座城市，或者正在乘坐哪一辆公交车。

## 输入格式

第一行包含三个整数：

$$
N\ M\ Q
$$

接下来 $M$ 行，每行包含四个整数：

$$
A_i\ B_i\ S_i\ T_i
$$

表示第 $i$ 辆公交车的起点、终点、出发时间参数和到达时间参数。

随后 $Q$ 行，每行包含三个整数：

$$
X_i\ Y_i\ Z_i
$$

表示第 $i$ 次询问。

## 输出格式

输出 $Q$ 行，第 $i$ 行对应第 $i$ 次询问。

- 如果高桥在时刻 $Z_i$ 位于某座城市，输出该城市的编号。
- 如果高桥在时刻 $Z_i$ 正在乘坐公交车，输出这辆公交车的起点城市编号和终点城市编号，中间用一个空格分隔。

## 样例

### 样例输入 #1

```text
3 2 3
1 2 1 3
2 3 3 5
1 1 5
2 2 3
1 3 2
```

### 样例输出 #1

```text
2 3
2
3
```

### 样例输入 #2

```text
8 10 10
4 3 329982133 872113932
6 8 101082040 756263297
4 7 515073851 793074419
8 7 899017043 941751547
5 7 295510441 597348810
7 2 688716395 890599546
6 1 414221915 748470452
6 4 810915860 904512496
3 1 497469654 973509612
4 1 307142272 872178157
374358788 4 509276232
243448834 6 585993193
156350864 4 682491610
131643541 8 836902943
152874385 6 495945159
382276121 1 481368090
552433623 2 884584430
580376205 2 639442239
108790644 7 879874292
883275610 1 994982498
```

### 样例输出 #2

```text
4
6 1
4 1
8
6 1
1
2
2
7 2
1
```

## 提示

### 样例解释1

对于第一个询问：

1. 高桥在时刻 $1$ 位于城市 $1$。
2. 他在时刻 $1.5$ 乘坐公交车，从城市 $1$ 出发，于时刻 $3.5$ 抵达城市 $2$。
3. 到达城市 $2$ 后，他立即乘坐另一辆公交车，在时刻 $3.5$ 出发，并于时刻 $5.5$ 抵达城市 $3$。
4. 此后城市 $3$ 没有可以乘坐的公交车，高桥将一直停留在那里。

因此，在时刻 $5$，高桥正在乘坐从城市 $2$ 开往城市 $3$ 的公交车。

所以输出 `2 3`。

对于第二个询问，高桥在时刻 $2$ 从城市 $2$ 开始行动，在时刻 $3$ 仍位于城市 $2$。

对于第三个询问，高桥从城市 $3$ 开始行动，由于没有可以乘坐的公交车，因此在时刻 $2$ 仍位于城市 $3$。

### 数据范围

- $2 \le N \le 10^5$
- $1 \le M \le 10^5$
- $1 \le Q \le 10^5$
- $1 \le A_i,B_i \le N$
- $A_i \ne B_i$
- $1 \le S_i < T_i \le 10^9$
- 对于任意 $i \ne j$，都有 $S_i \ne S_j$
- $1 \le X_i < Z_i \le 10^9$
- $1 \le Y_i \le N$

所有输入数据均为整数。

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：ABC212F Greedy Takahashi 题解

- 作者：Pengzt（UID 678877）
- 发布时间：2023-07-14 19:47
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/a8yaq5xj

[ABC212F](https://www.luogu.com.cn/problem/AT_abc212_f)

暴力就是直接跳，显然不可过。

考虑对暴力进行优化，发现整个图是不会改变的，容易想到使用倍增。

显然是对边进行倍增的，令 $f_{i, j}$ 表示从第 $i$ 条边开始，跳了 $2^j$ 条边后，到的是哪一条边，如果不存在，则设为 $-1$。

然后就是很显然的倍增了，最后讨论一下即可。

时间复杂度：$\mathcal{O}((m + Q) \log m)$

[评测记录](https://atcoder.jp/contests/abc212/submissions/43537000)

---

### 题解 2：AT_abc212_f [ABC212F] Greedy Takahashi 题解

- 作者：LPhang（UID 413129）
- 发布时间：2023-07-31 21:04
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/rdyi0r7a

[题目传送门](https://www.luogu.com.cn/problem/AT_abc212_f)

考虑模拟，首先把每一趟巴士和每一个查询拆成两个部分：

- 巴士：上车部分 $($ 类型 $4)$ 和下车部分 $($ 类型 $3)$
- 查询：出发部分 $($ 类型 $1)$ 和结束部分 $($ 类型 $2)$

```cpp
rep1(i, 1, m) {
	int x, y; scanf("%d%d%d%d", l + i, r + i, &x, &y);
	p[++tot] = {l[i], x, i, 4}; p[++tot] = {r[i], y, i, 3};
}
rep1(i, 1, q) {
	int x, y, s; scanf("%d%d%d", &x, &s, &y);
	p[++tot] = {s, x, i, 1}; p[++tot] = {0, y, i, 2};
}
```

然后以时间为第一关键字，类型为第二关键字从小到大排序（因为查询是整点时刻，而巴士则是多了 $0.5$ 小时，所以对于同一个时刻，查询的类型应该在巴士的前面，其次，对于同一时刻的上车和下车，不可能是同一趟巴士，所以为了下车之后能立即上车，应该将下车的类型放在上车的前面）


```cpp
bool cmp(node x, node y) {return x.t == y.t ? x.op < y.op : x.t < y.t;}
```

---

这个时候我们会发现，如果直接模拟，每个查询会从各个城市出发并乘坐各个巴士，最坏情况会移动 $O(n)$ 次，对于 $Q$ 个查询，复杂度为 $O(nQ)$ ，显然会超时。这个时候可以发现一个性质，当有大于一个的行程**同时**处于**同一个**城市的时候，之后这几个行程的行动路线将会**一模一样**，所以，对于所有这样出现在一个城市的行程，我们可以用**并查集**把他们**并做一个行程**，从而避免**多个行程重复移动**的过程，当其中一个行程需要结束的时候，只需要访问祖先节点并记录当前状态，就是答案。具体处理如下：

- 类型一：对于行程 $id$ ，高桥会从 $t$ 时刻从城市 $s$ 出发，此时如果城市 $s$ 已有其他行程，则与这个行程进行合并，否则将此行程记录于城市 $s$ 当中，并更新城市 $s$ 当中的行程状态。

```cpp
if(op == 1) {
	int x = c[s]; if(!x) c[s] = id;
	if(x && fa(x) != fa(id)) hb(x, id);
	c[s] = fa(c[s]); tr[c[s]] = {0, s};
}
```

- 类型二：对于行程 $id$ ，高桥即将于 $t$ 时刻结束行程，访问祖先节点，记录此行程的答案为当前状态。（注意，此时不能删除该行程，因为可能有其他行程跟此行程合并但并未结束行程，所以应让该行程继续行动）

```cpp
if(op == 2) {int x = fa(id); ans[id] = tr[x];}
```

- 类型三：对于巴士 $id$ ，巴士会于 $t$ 时刻把车上的行程送到城市 $s$ ，如果城市 $s$ 已有行程，则进行合并，否则记录，并更新行程状态。（注意，如果巴士上没有行程，不能合并）

```cpp
if(op == 3) {
	int x = c[s]; if(!x) c[s] = b[id];
	if(x && b[id] && fa(x) != fa(b[id])) hb(x, b[id]);
	c[s] = fa(c[s]); tr[c[s]] = {0, s};
}
```

- 类型四：对于巴士 $id$ ，巴士将于 $t$ 时刻把位于城市 $s$ 的行程带往下一个城市，撤销城市 $s$ 当中的行程状态，添加巴士的行程状态，并更新此行程的状态。

```cpp
if(op == 4) {
	b[id] = c[s]; c[s] = 0;
	tr[b[id]] = {1, id};
}
```

最后根据状态输出答案

```cpp
rep1(i, 1, q) {
	if(ans[i].ft) printf("%d %d\n", l[ans[i].sd], r[ans[i].sd]);
	else printf("%d\n", ans[i].sd);
}
```

---

### 题解 3：[ABC212F] Greedy Takahashi

- 作者：As_Snow（UID 548999）
- 发布时间：2023-08-07 15:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mhl98vt6

## Solution

容易想到对于每一辆公交车，下车后乘坐的下一辆车是固定的，所以向其连一条边。最后可以建出一片森林，然后跑倍增就完了。

### [Code](https://atcoder.jp/contests/abc212/submissions/44134432)

---

### 题解 4：[题解]AT_abc212_f [ABC212F] Greedy Takahashi

- 作者：WaterSun（UID 383395）
- 发布时间：2023-07-31 17:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hdu1hezd

# 思路

通常来说，对于倍增问题 $dp_{i,j}$ 表示的是以 $i$ 为起点，走 $2^j$ 步的答案。

但是，对此此题，如果对于点倍增，因为每一个点可能会有多条边经过，所以，不能对点进行倍增。

但如果对边进行倍增，无论怎么走 $2^j$ 步后的位置一定相同，所以考虑对每一条边倍增。

定义 $dp_{i,j}$ 表示，在第 $i$ 个城市，时间为 $j$ 时，第一辆能坐上的车；特别地，如果没有则为 $-1$。

其余的与普通倍增相同。

# code

```cpp
#include <bits/stdc++.h>
#define fst first
#define snd second
#define re register

using namespace std;

typedef pair<int,int> pii;
const int N = 1e5 + 10,M = 25;
int n,m,q;
int dp[N][M];
set<pii> st[N];

struct edge{
	int a;
	int b;
	int s;
	int t;
}arr[N];

inline int read(){
	int r = 0,w = 1;
	char c = getchar();
	while (c < '0' || c > '9'){
		if (c == '-') w = -1;
		c = getchar();
	}
	while (c >= '0' && c <= '9'){
		r = (r << 3) + (r << 1) + (c ^ 48);
		c = getchar();
	}
	return r * w;
}

inline int get(int x,int k){
	auto it = st[x].lower_bound({k,0});
	if (it == st[x].end()) return -1;
	return (*it).snd;
}

int main(){
	memset(dp,-1,sizeof(dp));
	n = read();
	m = read();
	q = read();
	for (re int i = 1;i <= m;i++){
		arr[i].a = read();
		arr[i].b = read();
		arr[i].s = read();
		arr[i].t = read();
		st[arr[i].a].insert({arr[i].s,i});
	}
	for (re int i = 1;i <= m;i++) dp[i][0] = get(arr[i].b,arr[i].t);//维护 dp 数组 
	for (re int j = 0;j < 20;j++){
		for (re int i = 1;i <= m;i++){
			if (~dp[i][j - 1]) dp[i][j] = dp[dp[i][j - 1]][j - 1];
		}
	}
	while (q--){
		int x,y,z;
		x = read();
		y = read();
		z = read();
		int p = get(y,x);
		if (!~p) printf("%d\n",y);//无法走动 
		else{
			for (re int i = 19;~i;i--){
				if (~dp[p][i] && arr[dp[p][i]].s < z) p = dp[p][i];//一直往后走 
			}
			if (arr[p].s >= z) printf("%d\n",arr[p].a);
			else if (arr[p].t < z) printf("%d\n",arr[p].b);
			else printf("%d %d\n",arr[p].a,arr[p].b);
		}
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc212_f [ABC212F] Greedy Takahashi

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-12-31 23:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/30j6edzv

向 $2025$ 年最后一题表达最高致敬！

------

介绍一种好写好调的做法。（思路来源于 [As_Snow](https://www.luogu.com.cn/user/548999) 的题解）

首先发现，如果时间是无穷无尽的，那么两次询问在任意的相同时间走到了相同的车上或节点上，后续的行动都是相同的。

依此我们可以使用倍增算法。类似于 LCA，我们令 $nxt_{i,j}$ 代表走到边 $i$ 时再走 $2^j$ 步会到达的车。（可能不存在，要特殊处理）

然后判断 $2^j$ 步后走到的车是否会真是经过，以及是否在车上。只需要比较时间起止即可。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

/*
刚刚我错过的大雨 握不住的盛夏 
飘过的云是你吗 一圈又一圈 
我多想是路过 你的风 
忍不住 落回你眼中 

凭什么绕不开 翻不过的盛夏 
有些远方 让风代替我们抵达 
没勇气说完的 那句话 
希望有人听过它 
——单依纯 《想你时风起 》 
*/
inline int read(){
	int a=0,b=1;
	char c=getchar();
	while(!isdigit(c)){
		if(c=='-')	b=-1;
		c=getchar();
	}
	while(isdigit(c)){
		a=(a<<1)+(a<<3)+(c-'0');
		c=getchar();
	}
	return a*b;
} 
inline void write(int x){
	if(x<0)	putchar('-'),x=-x;
	if(x>=10)	write(x/10);
	putchar(x%10+48);
}
inline void write1(int x){
	write(x),putchar(' ');
} 
inline void write2(int x){
	write(x),putchar('\n');
}
const int N=114514;
const int inf=1e9+7;
int n,m,q;
int nxt[N][22];	//倍增法求解  
struct node{
	int u,v,st,ed;	//不使用原来的 abxy 而是使用更宽广的名字  
	int idx;	//idx=inf*v+st 然后对此排序  
	friend bool operator <(node a,node b){
		//因为是 ed 连接 st 所以按 st 排序 
		return a.idx<b.idx; 
	} 
}edge[N];
int a[N];
#undef int
int main(){
	#define int long long
	n=read(),m=read(),q=read();
	for(int i=1;i<=m;i++){
		edge[i].u=read(),edge[i].v=read(),edge[i].st=read(),edge[i].ed=read();
		edge[i].idx=edge[i].u*inf+edge[i].st;	//首先排出发城市 然后排出发时间  
		//非常有意思！ 
	}
	stable_sort(edge+1,edge+m+1);
	edge[0].idx=5e18;	//代表跳不动了就永远停留在了哪里？  
	edge[m+1].idx=5e18;	//设为最大值 不畏惧一切！
	edge[0].ed=edge[m+1].ed=5e18;
	edge[0].st=edge[m+1].st=5e18;
	for(int i=0;i<=m+1;i++){
		a[i]=edge[i].idx;
	} 
	for(int i=1;i<=m;i++){
		//求 nxt[i][0] 任何时候有不存在的直接为 0 
		int nxtu=edge[i].v*inf+edge[i].ed;
		//要求接下来的一定是 edge[i].v 的内容  
		int now=lower_bound(a+1,a+m+1,nxtu)-a;
		//now 就是目前要选取的下一个位置！ 
		if(edge[now].u==edge[i].v){
			nxt[i][0]=now;
		} 
//		cout<<'#'<<i<<' '<<edge[i].u<<' '<<edge[i].v<<' '<<edge[i].st<<' '<<edge[i].ed<<' '<<nxt[i][0]<<endl;
	}
	for(int i=1;i<=20;i++){
		for(int j=1;j<=m;j++){
			nxt[j][i]=nxt[nxt[j][i-1]][i-1];	//倍增！  
		}
	}
	for(int i=1;i<=m;i++){
//		cout<<'!'<<i<<' '<<nxt[i][0]<<endl; 
	}
	while(q--){
		//倍增！！！ 
		int st=read(),u=read(),ed=read();
		int stu=u*inf+st;
		int st1=lower_bound(a+1,a+m+1,stu)-a;
		if(edge[st1].u!=u)	st1=0;
//		cout<<'*'<<st1<<endl; 
		for(int i=20;i>=0;i--){
			if(edge[nxt[st1][i]].ed<ed){
//				cout<<'%'<<nxt[st1][i]<<' '<<edge[nxt[st1][i]].idx<<' '<<ed<<endl;
				st1=nxt[st1][i];	//代表走到哪一条边 
//				cout<<'^'<<st1<<endl; 
				u=edge[st1].v;	//代表这走到了这里  
			} 
		}
		if(edge[st1].ed<ed){
//			cout<<'%'<<nxt[st1][i]<<' '<<edge[nxt[st1][i]].idx<<' '<<ed<<endl;
//			st1=nxt[st1][0];	//代表走到哪一条边 
//			cout<<'^'<<st1<<endl; 
			u=edge[st1].v;	//代表这走到了这里  
			st1=nxt[st1][0];
		} 
//		cout<<'@'<<u<<' '<<st1<<' '<<nxt[st1][0]<<endl; 
		if(edge[st1].st<ed){
			write1(edge[st1].u),write2(edge[st1].v);
		}
		else{
			if(edge[st1].u)	write2(edge[st1].u);
			else	write2(u);
		}
	}
	putchar('\n');
	return 0;
} //一定要挽回罗琪钧的遗憾啊，一定会挽回罗琪钧的遗憾的！ 
```

$2026$ 新年快乐！

---

### 题解 6：题解：AT_abc212_f [ABC212F] Greedy Takahashi

- 作者：yzysdTNT（UID 1041227）
- 发布时间：2024-06-29 00:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9r8b97pa

## 思路
根据题意我们可以知道，当起点与出发的时间确定时，下面的**每一步路**都是确定的，因为每一次坐车的到达时间都是相同的，即坐上一辆车后的每一步行程都固定。

因此考虑提前预处理出坐上某辆车后的每一步行程，用倍增优化；  
定义 $f_{i,j}$ 表示坐上第 $i$ 辆车后的下 $2^j$ 辆车，正常倍增做即可。  
比较麻烦的是处理询问的部分，先二分找到可以坐的车子，然后再往下凑。具体看代码注释吧（应该还比较清晰吧……）。
## [CODE](https://www.luogu.com.cn/record/162806227)
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1e5 + 5,M = 19;
int n,m,q,f[N][M];

struct O{
	int u,v,t0,t1,id;
	friend bool operator < (O a,O b){
		return a.t0 < b.t0;
	}
}car[N];
vector<O> ct[N];//城市间互通的车

int get(int u,int ti){
	auto p = lower_bound(ct[u].begin(),ct[u].end(),O{0,0,ti,0,0});
	if(p == ct[u].end()) return 0;
	return p->id;
}//二分找车

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin >> n >> m >> q;
	for(int i = 1;i <= m;i++){
		int u,v,t0,t1;
		cin >> u >> v >> t0 >> t1;
		car[i] = {u,v,t0,t1,i};
		ct[u].push_back({u,v,t0,t1,i});
	}
	for(int u = 1;u <= n;u++){
		sort(ct[u].begin(),ct[u].end());
	}
	
	for(int i = 1;i <= m;i++){
		f[i][0] = get(car[i].v,car[i].t1);
	}
	for(int i = 1;i <= __lg(m);i++){
		for(int j = 1;j <= m;j++){
			f[j][i] = f[f[j][i - 1]][i - 1];
		}
	}
	while(q--){//重点
		int u,t0,t1;
		cin >> t0 >> u >> t1;
		int x = get(u,t0);//二分找符合条件的车
		if(!x || car[x].t0 >= t1) cout << u << '\n';//一辆车都坐不了——当前城市
		else{
			for(int i = __lg(m);i >= 0;--i){
				if(f[x][i] && car[f[x][i]].t0 < t1) x = f[x][i];
			}
			if(car[x].t1 >= t1) cout << car[x].u << ' ' << car[x].v << '\n';//这个时刻还没抵达——在路上
			else cout << car[x].v << '\n';//在景点里
		}
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc212_f [ABC212F] Greedy Takahashi

- 作者：lflby（UID 655798）
- 发布时间：2024-06-22 14:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lgogocm1

# 思路

若起点确定，出发时刻确定，则接下来的每一步行程都是确定的。

但这样会超时，所以不难会想到倍增。

倍增优化这一过程。时刻范围是 $10^9$ ，对时刻倍增是不现实的。应该对车倍增，即处理坐上某辆车后，之后会坐什么车。

具体情况如下：

$f(i,0)$ 表示坐上第 $i$ 辆车后，下 $1$ 辆车是哪辆车。

$f(i,j),j>1$ 表示坐上第 辆车后，下 $2^i$ 辆车是哪辆车。

在细分可以自己思考，或者看代码注释。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1e5 + 5, M = 19;
int n, m, q, f[N][M];
struct O
{
    int u, v, t0, t1, id;
    friend bool operator< (const O &lhs, const O &rhs)
    {
        return lhs.t0 < rhs.t0;
    }
} car[N];
vector<O> city[N];
int get(int u, int t)
{
    auto p = lower_bound(city[u].begin(), city[u].end(), O {0, 0, t, 0, 0});
    if (p == city[u].end()) return 0; // 没车可坐
    return p->id;
}
int main()
{
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n >> m >> q;
    for (int i = 1; i <= m; ++i)
    {
        int u, v, t0, t1;
        cin >> u >> v >> t0 >> t1;
        car[i] = {u, v, t0, t1, i};
        city[u].push_back({u, v, t0, t1, i});
    }
    for (int u = 1; u <= n; ++u)
        sort(city[u].begin(), city[u].end());
// 倍增
    for (int i = 1; i <= m; ++i)
    {
        f[i][0] = get(car[i].v, car[i].t1);
    }
    for (int j = 1; j <= __lg(m); ++j)
        for (int i = 1; i <= m; ++i)
            f[i][j] = f[f[i][j - 1]][j - 1];
    while (q--)
    {
        int u, t0, t1;
        cin >> t0 >> u >> t1;
        int x = get(u, t0); // 找个车坐坐
        if (!x || car[x].t0 >= t1)   // 根本坐不了车
        {
            cout << u << '\n';
        }
        else
        {
            for (int i = __lg(m); i >= 0; --i)   // 开车gogogo
            {
                if (f[x][i] && car[f[x][i]].t0 < t1) x = f[x][i];
            }
            if (car[x].t1 >= t1) cout << car[x].u << ' ' << car[x].v << '\n';
            else cout << car[x].v << '\n';
        }
    }
    return 0;
}
```

---

### 题解 8：题解：AT_abc212_f [ABC212F] Greedy Takahashi

- 作者：Expert_Dream（UID 768530）
- 发布时间：2024-04-17 21:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kdqtkfex

这道题有一个很显然的结论：

- 在坐完每一辆车之后必定会到达离你最近到达的车，因此在每一辆车之后有唯一对应的一辆车作为后继，考虑建图，这就是一条树边。你会发现，这，其实就是一棵树。

然后对于每一个点有 $ T - S$ 的时间代价，他们两辆车之间也有，所以只需要处理出每一条树边的边权，那么你要找一个时刻，相当于在树上进行倍增。

倍增也不是很难。这题就是细节非常的多。

具体看代码，代码比较短。

[link](https://atcoder.jp/contests/abc212/submissions/52288180)。

---

### 题解 9：ABC212F 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-18 15:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mrl41uf0

考虑每条边，因为是静态的，所以可以预处理出 $f_{i,j}, g_{i,j}$ 表示从第 $i$ 条边，往后跳 $2^j$ 条边，跳到边的编号和目前的时间（如果不存在就当作跳到第 $0$ 条边）。直接倍增处理即可。

询问就是找到从 $u$ 开始的出边，能跳尽量跳。

注意一些细节。

[code](https://atcoder.jp/contests/abc212/submissions/41493057)

---

