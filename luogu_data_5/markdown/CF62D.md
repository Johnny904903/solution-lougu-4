# CF62D Wormhouse

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF62D

## 题目描述

虫子阿尼又吃完了苹果屋，决定搬家。他把所有的房间从1到n编号。所有的走廊都是双向的。

阿尼希望新房子看起来和以前的一样。也就是说，它应该有N个房间，如果在旧房子里有一个从房间I到J室的走廊，它也应该建在新房子里。

我们知道，在建造房屋的过程中，阿尼从某个房间开始吃苹果，直到他穿过所有走廊，回到起点才停下来。众所周知，阿尼吃东西不停。也就是说，直到阿尼把房子盖好，他每时每刻都在忙着啃一条新走廊。阿尼不会沿着已经建成的走廊走。（一笔画）

然而，你换房子的时候，要以同样的顺序啃出走廊是一项非常困难的工作。这就是为什么阿尼知道走廊在前一栋房子里的位置顺序，想用另一个顺序啃走廊。它被表示为一个房间列表，按访问顺序排列。新的顺序应该是字典序上最小的，但是它也应该严格大于之前的字典序。

## 输入格式

第一行包含两个整数n和m（3<=n<=100，3<=m<=2000）。这是阿尼家相应的房间和走廊的数量。下一行包含m+1个不超过n的正整数。这是对阿尼老路的描述，表现为他在上一个房子期间参观过的房间清单。我们保证清单上的最后一个编号与第一个编号一致。

清单中描述的第一个房间是正门，这就是为什么阿尼应该开始啃它。

你可以假设没有一个房间是和自己相连的，任何一对房间之间最多只有一条走廊。但是，可以找到一些与其他房间断开连接的独立房间。

## 输出格式

打印不超过n的m+1个正整数。这些数字是对新道路的描述，根据这些编号，阿尼应该按顺序把他的新房子啃光。如果不可能找到新的路径，你应该打印出没有解决方案（"No solution"）。你的答案中的第一个编号应该等于最后一个。它也应该与主入口的编号相等。

## 样例

### 样例输入 #1

```text
3 3
1 2 3 1
```

### 样例输出 #1

```text
1 3 2 1 
```

### 样例输入 #2

```text
3 3
1 3 2 1
```

### 样例输出 #2

```text
No solution
```

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解 CF62D 【Wormhouse】

- 作者：NXYorz（UID 232191）
- 发布时间：2020-08-11 17:00
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/fue7iafm

[题目链接](https://www.luogu.com.cn/problem/CF62D)

题目给你了一条欧拉回路，让你再找一条欧拉回路，使得新找到的欧拉回路的字典序在严格大于题目中给的欧拉回路的情况下，保证字典序最小。

可以考虑搜索啊....

在每一层我们都把当前节点的扩展到的节点扔到堆中，然后每一次取堆顶，从而保证了字典序是最小的。需要注意的是，字典序比较的是第一个不一样的地方，所以我们可以维护一个全局变量```flag```，表示我们的新的序列的字典序是否已经严格大于。

然后暴力断边，因为我建的是双向边，所以我标记的时候只考虑一对边中小的编号。如果找到符合题意的序列，直接输出即可。~~数据范围小啊~~

#### $Code$

```
#include<queue>

#define N 111
#define M 2101

using namespace std;

int n,m,sum;
int a[M],first[N],ans[M];
bool v[M*2],flag;

struct E
{
    int next;
    int to;
    void add(int x,int y)
    {
        next=first[x];
        to=y;
        first[x]=sum;
    }
}e[M*2];

struct NO
{
    int w;
    int num;
    bool operator < (const NO b) const
    {return w>b.w;}
};

void print()
{
    for(int i=1;i<=m+1;i++)
        printf("%d ",ans[i]);
    exit(0);
}

void dfs(int x,int loc)
{
    ans[loc]=x;
    if(loc==m+1)
    {
        if(flag) print();
        return;
    }
    priority_queue<NO> q;
    while(!q.empty()) q.pop();
    for(int i=first[x];i;i=e[i].next)
        q.push((NO){e[i].to,i});
    while(!q.empty())
    {
        NO now=q.top();q.pop();
        int i=now.num;
        if(v[i&1?i:i-1]) 
			continue;
        int to=e[i].to;
		bool bj=0;
        if(to<a[loc+1]&&!flag) 
			continue;
        if(to>a[loc+1]&&!flag) 
		{
			flag=1;
			bj=1;
		}
        v[i&1?i:i-1]=1;
		dfs(to,loc+1);
        v[i&1?i:i-1]=0;
		if(bj) flag=0;
    }
}

int main()
{
    freopen("aa.in","r",stdin);
    scanf("%d%d",&n,&m);
    for(int i=1;i<=m+1;i++)
        scanf("%d",a+i);
    for(int i=2;i<=m+1;i++)
    {
		e[++sum].add(a[i-1],a[i]);
		e[++sum].add(a[i],a[i-1]);
	}
    dfs(a[1],1);
	printf("No solution");
	return 0;
}
```
-------------


不知道为什么在预览中炸了，不知道会不会影响题解中的展示，但是在博客里是可以正常观看的，如果排版会炸，可以点击[这里](https://www.luogu.com.cn/blog/niexiaoyang12138/solution-cf62d)

---

### 题解 2：题解：CF62D Wormhouse

- 作者：_yzm6677_（UID 804115）
- 发布时间：2026-09-24 14:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r07e8aep

校内考试考到了这个题，似乎题解区没有和我一样的做法，来写一发。

贪心地，我们从后往前找第一个可以走出更大字典序的位置，并从这个地方找一条新的欧拉回路（或欧拉路径）。

更具体地，我们从后往前遍历，在一张新图上把我们反过来走到的边连上，这些就是在我们的新路径上还没走到的边。每次连边后更新每个点的度数，并计算奇点的数量 $cnt$。

接下来判断这个点能不能找到新的欧拉回路，首先新的欧拉回路字典序要更大，所以这个点需要有一条通向的节点比原来的边更大的边。

其次：

- 若当前不在出发点，则需要存在一条从当前点到出发点的欧拉路径，即 $cnt=2$，且两个奇点一个在当前点一个在出发点。
- 否则需要存在一条欧拉回路，即 $cnt=0$。

我们找到第一个合法的点后，从这个点先走一步满足通往节点编号大于原来边的边中最小的边（之前判断时可以一并记录），然后走最小的欧拉回路或路径即可，这一部分可以使用 hierholzer 算法跑出来。

最后如果退到起点了都找不到解说明无解。

这个随便实现一下 $O(nm)$ 的就过了，数据范围太小了，精细实现可能可以做到 $O(m)$ 之类的，但也没必要了。

代码等我赛时代码下来了再补上。

---

### 题解 3：题解：CF62D Wormhouse

- 作者：xjsmsms（UID 723205）
- 发布时间：2023-12-13 11:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/13eem08u

题目的意思就是给定一个欧拉回路，让你找字典序比它大的欧拉回路中字典序最小的那个。

从限制的角度入手，要找字典序大的，可以钦定新的欧拉回路 $P'$ 中 $i$ 是第一个 $p_i' > p_i$ 的位置，那么在 $1 \cdots i$ 上 $p_i' = p_i$，$i+1 \cdots m+1$ 上对应该对每个点贪心的往后找一个合法的最小的点，判定能不能走到 $p_1$。为了让找到的字典序最小，$i$ 应该从后往前扫，这样找出的第一个 $i$ 就是答案。

具体地，维护一个邻接矩阵 $G_{i,j}$，枚举 $i \in [1,m]$，对于当前的 $p_i$，把 $(p_i,p_{i+1})$ 这条边放进 $G$ 中，钦定 $i+1$ 这个位置的点，check 新点到 $p_1$ 有没有一个合法的欧拉路径，有的话就记一下当前选的点，找到这个欧拉路径再和前面相同的部分呢拼起来就是一个完整的欧拉回路。

那么问题就变成一个无向图的欧拉路径判定问题了。

1. 图中不存在奇点。
2. 存在奇点有且仅有两个。

```cpp
#include <bits/stdc++.h>
#define ll long long 
#define rep(i,a,n) for(int i = (a);i<=(n);++i)
#define endl '\n'

using namespace std;
template<typename T>inline void read(T &x){
	char c = getchar();
	short int t = 1;x = 0;
	for(;!isdigit(c);c = getchar())if(c == '-')t=-1;
	for(;isdigit(c);c = getchar())x = (x<<1) + (x<<3) + (c^48);
	x*=t;
}
const int N = 2e3 + 10;
int n = 0,m = 0;

int g[N][N],d[N],p[N];
bool vis[N];

void dfs(int u){
	vis[u] = 1;
	for(int v = 1;v<=n;++v){
		if(g[u][v] && !vis[v]){
			dfs(v);
		}
	}
}

bool check(int u,int t,int len){
	
//	rep(i,1,n){
//		cout <<i<<" "<<d[i]<<endl;
//	}
	int cnt = 0;
	for(int i = 1;i<=n;++i){
		if(d[i] %  2 == 1){
			++cnt;
		}
	}
	
	if(cnt != 0 && cnt != 2){
		return 0;
	}
	if(len == 0){
		return u == t;
	}
	
	memset(vis,0,sizeof vis);
	dfs(u);
	rep(i,1,n){
		if(vis[i] == 0 && d[i] > 0){
			return 0;
		}
	}
	return 1;
}
vector<int> ans;
signed main(){
//	freopen()
//	freopen()
	
	read(n);read(m);
	rep(i,1,m+1){
		read(p[i]); 
	}
	
	int len = 0;
	for(int i = m;i >= 1;--i){
		int nw = p[i],nx = p[i+1];
		
//		cout <<p[i]<<" "<<p[i+1]<<endl;
		
		g[nw][nx] = g[nx][nw] = 1;
		d[nw]++;
		d[nx]++;
		
		++len;
		// 钦定 i+1 这个点选什么。
		for(int v = nx + 1;v<=n;++v){
			if(!g[nw][v]) continue;
			
//			cout <<i<<" "<<nw<<" "<<v<<" "<<len<<endl; 
			
//			rep(j,1,n){
//				if(g[v][j]){
//					cout <<j<<" ";
//				}
//			}
//			cout <<endl;
			
			
			g[nw][v] = g[v][nw] = 0;
			d[nw]--;
			d[v]--;

			if(check(v,p[1],len-1)){
				
				for(int j = 1;j<=i;++j){
					ans.push_back(p[j]);					
				}
				ans.push_back(v);
				
				int t = len - 1;// 2
				int now = v;
				
				
				
				while(t){
//					cout <<"now: "<<now<<endl;
					for(int i = 1;i<=n;++i){
						if(!g[now][i]) continue;
//						cout <<"nx_v: "<<i<<endl;
						g[now][i] = g[i][now] = 0;
						d[now]--;
						d[i]--;
						
						if(check(i,p[1],t-1)){// 剩下 t-1 能不能走。
										 // 这里应该保证了一定存在能走的方案了吧？
							ans.push_back(i);
							--t;
							now = i;
							break;
						}
						g[now][i] = g[i][now] = 1;
						d[now]++;
						d[i]++;
					}
				}
			
				for(int j : ans){
					cout <<j<<" ";
				}
				cout<<endl;
				return 0;
			}
			
			g[nw][v] = 1;
			g[v][nw] = 1;
			d[nw]++;
			d[v]++;
		}
	}
	cout <<"No solution"<<endl; 
	
	
	return 0;
}
/*
1 3
2 3
1 2

idx 1 2 3
num 1 2 1

*/
```

---

### 题解 4：题解：CF62D Wormhouse

- 作者：freoepn（UID 347471）
- 发布时间：2024-08-18 15:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wggvul0m

按照题意直接从起点开始搜索欧拉回路即可，需要做一些剪枝来优化时间复杂度，如当前回路字典序一定小于给定回路时剪枝，优先搜索字典序小的下一个点，已经出解时终止搜索等，做完剪枝即可通过。


```cpp
#include <bits/stdc++.h>
using namespace std;
vector<int> v[103];
int a[2005];
int n, m;
bool b[2005][2005];
int s;
int ans[2005], anss[2005];
bool u = 0;
void dfs(int x, int siz, int p) {
  if(u == 1){
    return;
  }
  if (siz == m + 2) {
    if (p == 0 || u == 1 || s != ans[m+1]) {
      return;
    }
    u = 1;
    for (int i = 1; i <= m + 1; i++) {
      anss[i] = ans[i];
    }
    return;
  }
  for (int i = 0; i < v[x].size(); i++) {
    if (b[v[x][i]][x] == 0 && b[x][v[x][i]] == 0) {
      if (p == 1 || v[x][i] >= a[siz]) {
        b[x][v[x][i]] = 1;
        if (v[x][i] > a[siz]) {
          ans[siz] = v[x][i];
          dfs(v[x][i], siz + 1, 1);
        } else {
          ans[siz] = v[x][i];
          dfs(v[x][i], siz + 1, max(p, 0));
        }
        b[x][v[x][i]] = 0;
      }
    }
  }
}
signed main() {
  cin >> n >> m;
  for (int i = 1; i <= m + 1; i++) {
    cin >> a[i];
    if (i >= 2) {
      v[a[i - 1]].push_back(a[i]);
      v[a[i]].push_back(a[i - 1]);
    }
  }
  for (int i = 1; i <= n; i++) {
    sort(v[i].begin(), v[i].end());
  }
  for (int i = a[1]; i <= a[1]; i++) {
    s = i;
    ans[1] = i;
    if (i == a[1]) {
      dfs(a[1], 2, 0);
    } else {
      dfs(i, 2, 1);
    }
    if (u == 1) {
      for (int j = 1;j <= m+1; j++) {
        cout << anss[j] << " ";
      }
      return 0;
    }
  }
  cout << "No solution";
  return 0;
}
```

---

### 题解 5：CF62D

- 作者：hxhhxh（UID 429147）
- 发布时间：2022-02-15 10:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4g3s8sdc

## 大意

给定一个图和一条图中的欧拉回路，求另一条欧拉回路，使得它的字典序比给的回路大。

## 思路

一看数据范围小，可以直接爆搜。

用一个`bool`记录当前是否和原回路字典序相等，如果相等就不用考虑比原字典序小的点能否到达。因为要找欧拉回路，所以走完一条边之后就可以直接断开这条边，回溯时在连回来。

如果已经走过了 $ m $ 条边，需要判断一下这条路径是否为欧拉回路，以及字典需是否**严格**大于原序列。

时间复杂度 $ O(\text{能过}) $ 

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int a[2222],n,m,ans[2222];
bool e[222][222];
bool dfs(int x,int p,bool dw){
	ans[x]=p;
	if(x==m+1&&p==a[m+1]&&(!dw)) return true;
	if(x==m+1){
		ans[x]=0;
		return false;
	}
	for(int i=1;i<=n;i++){
		if((!e[p][i])||(dw&&i<a[x+1])) continue;
		e[p][i]=e[i][p]=false;
		if(dfs(x+1,i,dw&&(i==a[x+1]))) return true;
		e[p][i]=e[i][p]=true;
	}
	ans[x]=0;
	return false;
}
int main(){
	cin>>n>>m;
	for(int i=1;i<=m+1;i++){
		scanf("%d",&a[i]);
		if(i>1) e[a[i-1]][a[i]]=e[a[i]][a[i-1]]=true;
	}
	if(dfs(1,a[1],true)) for(int i=1;i<=m+1;i++) printf("%d ",ans[i]);
	else printf("No solution");
} 
```

---

