# AT_joi2016yo_e ゾンビ島 (Zombie Island)

- 难度：提高+/省选−（difficulty=4）
- 标签：广度优先搜索 BFS, 最短路
- 提供者：洛谷
- 时间限制：10000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2016yo_e

## 题目描述

JOI 君居住的岛屿遭遇了僵尸入侵。他决定逃到岛上设定的最安全的避难所。

岛上共有 $N$ 个城镇，从 $1$ 到 $N$ 编号，这些城镇通过 $M$ 条道路相互连接。每条道路都连接两个不同的城镇。JOI 君可以在这些道路上自由往返，但不能随意穿越道路以外的地方。

城市中有一些被僵尸占领，无法前往。从被僵尸占领的城镇，通过不超过 $S$ 条道路可以到达的城镇称为“危险城镇”，其余的称为“安全城镇”。

JOI 君的家在城镇 $1$，而避难所位于城镇 $N$。这两个城镇都没有被僵尸占领。由于每次在城镇之间移动需要时间，JOI 君必须在每个目的地城镇过夜。在“安全城镇”过夜的费用较低，仅为 $P$ 元，而在“危险城镇”过夜的费用较高，为 $Q$ 元。JOI 君的目标是以最低的住宿费用从城镇 $1$ 到达城镇 $N$。在城镇 $1$ 和城镇 $N$ 无需过夜。

请计算 JOI 君从家到避难所所需的最少住宿费用。

## 输入格式

输入包含 $2 + K + M$ 行。

- 第 $1$ 行：四个整数 $N,\ M,\ K,\ S$，分别表示 $N$ 个城镇，$M$ 条道路，$K$ 个被僵尸占领的城镇，以及“危险城镇”的距离界限 $S$。 ($2 \leq N \leq 100\,000$，$1 \leq M \leq 200\,000$，$0 \leq K \leq N - 2$，$0 \leq S \leq 100\,000$)

- 第 $2$ 行：两个整数 $P, Q$，分别表示在“安全城镇”的过夜费用和在“危险城镇”的过夜费用。 ($1 \leq P < Q \leq 100\,000$)

- 接下来的 $K$ 行：每行一个整数 $C_i$，表示被僵尸占领的城镇编号。 ($2 \leq C_i \leq N - 1$)

- 接下来的 $M$ 行：每行两个整数 $A_j, B_j$，表示存在一条连接城镇 $A_j$ 和 $B_j$ 的道路。($1 \leq A_j < B_j \leq N$)

输入数据保证从城镇 $1$ 可以通过未被僵尸占领的城镇路径到达城镇 $N$。

## 输出格式

输出 JOI 君从城镇 $1$ 到城镇 $N$ 最低住宿费用的总和。

请注意，输出结果可能超出 $32$ 位有符号整数的范围。

### 样例解释

以下示例如图所示，圆圈代表城镇，线条代表道路：

在此图中，城镇 $3$，$4$，$6$，$8$ 和 $12$ 被视为“危险城镇”。以下路径可使住宿费用最低：
- 从城镇 $1$ 到城镇 $2$，在城镇 $2$ 花费 $1,000$ 元。
- 从城镇 $2$ 到城镇 $5$，在城镇 $5$ 花费 $1,000$ 元。
- ...（依此类推）

按照这样的步骤，JOI 君花费总计为 $11,000$ 元，因此输出 $11,000$。

 **本翻译由 AI 自动生成**

## 样例

### 样例输入 #1

```text
13 21 1 1
1000 6000
7
1 2
3 7
2 4
5 8
8 9
2 5
3 4
4 7
9 10
10 11
5 9
7 12
3 6
4 5
1 3
11 12
6 7
8 11
6 13
7 8
12 13
```

### 样例输出 #1

```text
11000
```

### 样例输入 #2

```text
21 26 2 2
1000 2000
5
16
1 2
1 3
1 10
2 5
3 4
4 6
5 8
6 7
7 9
8 10
9 10
9 11
11 13
12 13
12 15
13 14
13 16
14 17
15 16
15 18
16 17
16 19
17 20
18 19
19 20
19 21
```

### 样例输出 #2

```text
15000
```

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_joi2016yo_e ゾンビ島 (Zombie Island)

- 作者：guoyuqi102（UID 1520505）
- 发布时间：2026-07-25 16:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jokbhuxv

题外话：Dijkstra 想必大家都会，不会的看[这里](https://oi-wiki.org/graph/shortest-path/)

题目分析：点权最短路板子，跑 BFS 逐步确定点权：是安全城镇就为 $P$，是危险城镇就为 $Q$，然后跑 Dijkstra 即可，别忘了把起点和终点的点权设为 
$0$。

代码：
```
#include<bits/stdc++.h>
using namespace std;

typedef long long ll;
int n,m,k,s;
int p,qq,u,v;
//是否被僵尸占领
bool flag[200010]; 
//到最近僵尸城镇距离
int di[200010];    
//起点到各点最小费用
ll dis[200010];    
bool vis[200010];
//a[i] 城镇i过夜费用
int c,a[200010];   
queue<int>t;
vector<int>g[200010];
struct node{
	ll dis;
	int u;
	bool operator>(const node& r)const{return dis>r.dis;}
};
priority_queue<node,vector<node>,greater<node>>q;
//Dijkstra求最小花费
void dij(){
	memset(dis,0x3f,sizeof(dis));
	memset(vis,0,sizeof(vis));
	q.push({0,1});
	dis[1]=0;
	while(!q.empty()){
		int u=q.top().u;
		q.pop();
		if(vis[u]) continue;
		vis[u]=1;
		for(auto v:g[u]){
			//僵尸城镇无法通行
			if(flag[v]==1) continue; 
			if(dis[v]>dis[u]+a[v]){
				dis[v]=dis[u]+a[v];
				q.push({dis[v],v});
			}	
		}
	}
}

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>k>>s>>p>>qq;
	memset(di,0x3f,sizeof(di));
	for(int i=1;i<=k;i++){
		cin>>c;
		flag[c]=1;
		di[c]=0;
		t.push(c);
	}
	for(int i=1;i<=m;i++){
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	//BFS，计算每个城镇到最近僵尸点距离
	while(!t.empty()){
		int u=t.front();
		t.pop();
		for(auto v:g[u]){
			if(di[v]==0x3f3f3f3f&&flag[v]==0){
				di[v]=di[u]+1;
				t.push(v);
			}
		} 
	}
	//预处理费用
	for(int i=1;i<=n;i++){
		if(flag[i]==1) continue;
		//危险城镇
		if(di[i]<=s) a[i]=qq;  
		//安全城镇
		else a[i]=p;           
	}
	//起点、终点无需住宿
	a[1]=a[n]=0;
	dij();
	cout<<dis[n];
	return 0;
}

---

### 题解 2：题解：AT_joi2016yo_e ゾンビ島 (Zombie Island)

- 作者：ZnHF（UID 669752）
- 发布时间：2025-05-29 17:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/chniix4p

# 题意简述

给定一张含有 $N$ 个点 $M$ 条边的无向图。有 $K$ 个点上存在僵尸，这 $K$ 个点不能经过。从存在僵尸的点出发，通过不超过 $S$ 条边可以到达的点称为“危险城镇”，其余的称为“安全城镇”。

经过一个编号不为 $1$ 或 $N$ 的点时，若该点为“安全城镇”，则需要花费 $P$ 元，若该点为“危险城镇”，则需要花费 $Q$ 元。

求从编号为 $1$ 的点走到编号为 $N$ 的点的最少花费是多少。

# 题目分析

首先分别从 $K$ 个存在僵尸的点出发，使用 BFS 算法求出通过不超过 $S$ 条边就可以到达的点，并标记为“危险城镇”，没有被标记的就是“安全城镇”。再从编号为 $1$ 的点出发，使用 BFS 算法求出到达编号为 $N$ 的点的最小花费即可。

具体地，在求最小花费的过程中，若将要经过的点为“安全城镇”，则花费增加 $Q$ 元，若将要经过的点为“危险城镇”，则花费增加 $P$ 元。

# 代码

```cpp
#include<bits/stdc++.h>
#define int long long//答案可能超过 int 的范围
using namespace std;
inline int read(){register int t1=0,t2=0;register char x=getchar();while(x<'0' ||x>'9'){if(x=='-') t2|=1;x=getchar();}while(x>='0' && x<='9'){t1=(t1<<1)+(t1<<3)+(x^48),x=getchar();}return t2?-t1:t1;}//快读
inline void write(int x){register int sta[35],top=0;if(x<0) putchar('-'),x=-x;do{sta[top++]=x%10,x/=10;}while(x);while(top) putchar(sta[--top]+48);}//快输
int n,m,k,s,P,Q,c[100005],dis[100005],dan[100005];
bool vis[100005];
struct node{
	int x,y;
}temp;
bool operator <(const node &x,const node &y){
	return x.y>y.y;
}
priority_queue<node> q;
vector<int> v[100005];
queue<node> qu;
signed main(){
	n=read();
	m=read();
	k=read();
	s=read();
	P=read();
	Q=read();
	for(int i=1;i<=k;i++){
		c[i]=read();
		dan[c[i]]=1;
		qu.push((node){c[i],0});
	}
	for(int i=1;i<=m;i++){
		int t1=read(),t2=read();
		v[t1].push_back(t2);
		v[t2].push_back(t1);
	}
	while(!qu.empty()){
		temp=qu.front();
		qu.pop();
		for(int i=0;i<v[temp.x].size();i++){
			if(!dan[v[temp.x][i]] && temp.y+1<=s){
				dan[v[temp.x][i]]=2;
				qu.push((node){v[temp.x][i],temp.y+1});
			}
		}
	}//求出每一个“危险城镇”
	memset(dis,0x3f,sizeof(dis));
	dis[1]=0;
	vis[1]=1;
	q.push((node){1,0});
	while(!q.empty()){
		temp=q.top();
		q.pop();
		for(int i=0;i<v[temp.x].size();i++){
			if(vis[v[temp.x][i]] || dan[v[temp.x][i]]==1) continue;
			if(v[temp.x][i]==n){
				vis[v[temp.x][i]]=1;
				dis[v[temp.x][i]]=temp.y;
			}
			else if(dan[v[temp.x][i]]==2){
				if(dis[v[temp.x][i]]>temp.y+Q){
					dis[v[temp.x][i]]=temp.y+Q;
					vis[v[temp.x][i]]=1;
					q.push((node){v[temp.x][i],dis[v[temp.x][i]]});
				}
			}
			else{
				if(dis[v[temp.x][i]]>temp.y+P){
					dis[v[temp.x][i]]=temp.y+P;
					vis[v[temp.x][i]]=1;
					q.push((node){v[temp.x][i],dis[v[temp.x][i]]});
				}
			}
		}
	}//求出最小花费
	write(dis[n]);
    putchar('\n');
	return 0;
}
```

---

