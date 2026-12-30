# AT_abc413_g [ABC413G] Big Banned Grid

- 难度：提高+/省选−（difficulty=4）
- 标签：并查集, 广度优先搜索 BFS
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc413_g

## 题目描述

有一个 $H\times W$ 的网格，令 $(i,j)$ 表示从上往下第 $i$ 行、从左往右第 $j$ 列的格子。

每个格子上可能放着障碍，也可能是空地。有 $K$ 个格子上放着障碍：$(r_1,c_1),(r_2,c_2),\cdots,(r_K,c_K)$。

高桥在 $(1,1)$ 处，他想要通过不断地移动到相邻的空地来到达 $H,W$。

形式化地，令高桥现在在 $(i,j)$，高桥可以重复以下操作任意次：
- 从以下操作中选择一个执行：
  - 如果 $1<i$ 且 $(i-1,j)$ 为空地，移动到 $(i-1,j)$；否则不移动。
  - 如果 $1<j$ 且 $(i,j-1)$ 为空地，移动到 $(i,j-1)$；否则不移动。
  - 如果 $i<H$ 且 $(i+1,j)$ 为空地，移动到 $(i+1,j)$；否则不移动。
  - 如果 $j<W$ 且 $(i,j+1)$ 为空地，移动到 $(i,j+1)$；否则不移动。

问高桥是否可以从 $(1,1)$ 移动到 $(H,W)$。

## 输入格式

第一行输入三个整数 $H,W,K(1\le H,W,K\le 2\times 10^5)$。

接下来 $K$ 行，每行输入两个整数 $r_i,c_i(1\le r_i\le H,1\le c_i\le W)$，表示一个障碍，保证没有两个障碍在同一格子上，障碍不会出现在 $(1,1)$ 和 $(H,W)$。

## 输出格式

如果高桥可以通过不断移动到相邻的格子从 $(1,1)$ 移动到 $(H,W)$，输出 `Yes`；否则输出 `No`。

## 样例

### 样例输入 #1

```text
4 5 5
1 4
2 3
3 2
3 4
4 2
```

### 样例输出 #1

```text
No
```

### 样例输入 #2

```text
2 7 3
1 2
2 4
1 6
```

### 样例输出 #2

```text
Yes
```

### 样例输入 #3

```text
1 1 0
```

### 样例输出 #3

```text
Yes
```

### 样例输入 #4

```text
10 12 20
8 3
1 11
6 4
3 7
10 4
5 7
4 7
5 5
4 3
6 1
1 6
2 7
6 7
1 3
6 3
2 12
9 6
7 3
3 11
9 7
```

### 样例输出 #4

```text
Yes
```

## 提示

**样例 1 解释**

网格如下：

![](https://img.atcoder.jp/abc413/b20c1350e9da21a02c8c6a46f0b58a35.png)

高桥不能从 $(1,1)$ 走到 $(H,W)$。


**样例 2 解释**

网格如下：

![](https://img.atcoder.jp/abc413/0e45dcbb4a025ab811e485f6c91ceb36.png)

高桥可以通过图示方法从 $(1,1)$ 移动到 $(2,7)$。

**样例 3 解释**

注意有高桥不需要移动或没有任何障碍的情况。

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：AT_abc413_g 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-07-06 17:27
- 点赞：35
- 原文链接：https://www.luogu.com.cn/article/64n74nn2

这应该是近期最水的 G 了。

题目就是给定一张巨大的网格，上面有一些障碍物，问可否通过上下左右移动（不可经过障碍物）从左上角走到右下角。

第一反应肯定是直接暴力 BFS 啥的对吧，但是会超时没错吧。

因为我们的空白格子太多了导致超时。但是障碍物少得可怜啊！所以想到反过来。

考虑一下，什么情况才会无法走通呢？当然是有一堆障碍物连成一条歪歪扭扭的线，把左上角与右下角分隔开了。

在草稿纸上多画几张图就能知道，其实上就是需要第一行或者最后一列的某个障碍物，能够通过八个方向（上下左右，以及左上、左下、右上、右下）的移动到达第一列或者最后一行。

这不就结束了吗？跑一个常规 BFS，先把第一行和最后一列的所有障碍物全部压进去，跑的过程中看看有没有第一列或者最后一行的就行了。注意跑 BFS 的时候只能跑障碍物哦。

来，上代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
struct node{int x,y;};
map<pair<int,int>,bool> mp;
int n,m,k;bool flag;queue<node> q;
int dx[]={1,1,1,-1,-1,-1,0,0},dy[]={-1,0,1,-1,0,1,-1,1};
int main(){
    cin>>n>>m>>k;
    for(int i=1;i<=k;i++){
        int x,y;cin>>x>>y;mp[{x,y}]=1;
        if(x==1||y==m)q.push({x,y}),mp[{x,y}]=0;
    }
    while(!q.empty()){
        auto [x,y]=q.front();q.pop();
        if(x==n||y==1){flag=1;break;}
        for(int o=0;o<8;o++){
            int x2=x+dx[o],y2=y+dy[o];
            if(x2<1||x2>n||y2<1||y2>m)continue;
            if(mp[{x2,y2}]!=1)continue;
            mp[{x2,y2}]=0,q.push({x2,y2});
        }
    }
    if(flag)cout<<"No\n";else cout<<"Yes\n";
    return 0;
}
```

---

### 题解 2：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：Rigel（UID 602458）
- 发布时间：2025-07-06 07:26
- 点赞：29
- 原文链接：https://www.luogu.com.cn/article/bkbrl7if

## 前言

学考 Day $1$ 的晚上发现有 ABC，来看一下题目。

前面的题目不想做。

$21:30$ 开始看 G，一眼秒了，然后开始码。$21:45$ 过。

感觉没有以往 G 的难度。

## 正文

若一个障碍位于另一个障碍周围的 $8$ 个格子中，则称这两个障碍相连。

若障碍 $p$ 与 $q$ 相连，$q$ 与 $r$ 相连，则称 $p$ 与 $r$ 相连。

令集合 $S_1$ 为所有位于上边界（横坐标 $x = 1$）或右边界（纵坐标 $y = W$）的障碍，$S_2$ 为所有位于下边界（横坐标 $x = H$）或左边界（纵坐标 $y = 1$）的障碍。

显然，若 $\exists i \in S_1, j \in S_2$，满足 $i$ 与 $j$ 相连，则起点到终点无路径。

将所有障碍按横坐标排序后，将能连接的障碍相连。连接时只需考虑横坐标之差 $\leq 1$ 的障碍。

考虑并查集。

开始前先将所有 $S_1$ 中的障碍与虚点 $k+1$ 相连，将所有 $S_2$ 中的障碍与虚点 $k+2$ 相连。最后判断 $k+1$ 与 $k+2$ 是否相连即可。

注意特判 $H = 1$ 或 $W = 1$ 的情况。

代码就不贴了。

---

### 题解 3：别样的G题大战

- 作者：wjyppm1403（UID 578829）
- 发布时间：2025-07-06 08:19
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/z8exirvd

文章前面是关于错误做法的心路历程，可以跳过。

一天周六，我来打 ABC，它问我：

> 给定一个 $H \times W$ 的棋盘，其中棋盘上有 $k$ 个障碍点，问你能不能从左上角 $(1,1)$ 走到右下角 $(H,W)$。
> 
>  $1\le H,W \le 2 \times 10^5,1 \le K \le 2 \times 10^5$。

我豪爽地答应了：“我当然会！这不是爆搜吗我很快就解决。”

我原本以为我恐吓了 G 题，G 题应当很快被我 AC，可正当这时，我看见了数据范围：$1\le H,W \le 2 \times 10^5,1 \le K \le 2 \times 10^5$。

我听到 G 题在说：“小蒟蒻，你怎么连做法都看不出来，就你还想打 ABC？”我听到他对我的毒骂之后，我回骂道：“如果我做了出来，我要把你挂到洛谷题解区，把你炒作一番，你说好不好啊。”

他吓得再也没回应我。第一回合，我占据下风，我使用了扫描线，结果被彻底打败。第二回合，我放出了分块大法优化 BFS，结果复杂度还不如直接 BFS。

从那时开始，我就不轻敌了，我认真研究数据范围，于是我总结出了一种方案。

---

以下为正解：

首先直接跑暴力 BFS 是不行了，这样的时间复杂度是 $O(HW)$ 的，无法通过。考虑到障碍点的数量很少，原题目能否走到的限制其实就是问障碍点能否将图劈开，就是分割平面图问题，让起始点和终止点不在一个连通块里。

正难则反，考虑对障碍点下手，走不通的充要条件就是障碍点从右上边界到左下边界能够联通，直接对障碍点之间 BFS 搜索洪水填充，并使用并查集（或者 map 打标记）维护连通性，时间复杂度 $O(k) \to O(k \log k)$。

做完了？不是做完了？这是 G？

---

第三回合，考验我们的码力时刻，这个回合我占据上风，它很快被我打的落花流水。并且码的时候顺便嘲讽 G 题的顺序。

后来，它坚持不下去了，我趁着这个好机会，一记飞速代码，一发 AC，打得他不敢还手，对它的打击比模拟退火过了还大。兑现诺言，于是我把它挂到了题解。

指导老师：张老师

---

### 题解 4：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：chenxi2009（UID 1020063）
- 发布时间：2025-07-06 10:49
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/35dquy59

## 思路
题意即为我们需要找到是否存在一大块（八）连通的障碍，把高桥和终点隔开。

能够发现，一块连通的障碍把高桥和终点隔开，就是它触及左侧边界或下侧边界，且触及右侧边界或上侧边界。于是考虑维护一个表示连通的障碍的并查集，并记录每个并查集最上/下/左/右的障碍的位置。

如何合并所有相邻的并查集？我们可以考虑用一个 map 去存储坐标和障碍编号的关系，对于每一个障碍检测它周围的八个格子，如果格子中有另外一个障碍就把它们所在的并查集合并。时间复杂度 $O(K\alpha(K))$。

参考代码仅运用路径压缩，理论上复杂度为 $O(K\log K)$。
## 代码
```cpp
#include<bits/stdc++.h>
#define gc getchar
using namespace std;
const int N = 300000,d[8][2] = {{-1,-1},{-1,0},{-1,1},{0,-1},{0,1},{1,-1},{1,0},{1,1}};
int h,w,k,r[N],c[N],f[N],lm[N],rm[N],um[N],dm[N];
map<pair<int,int>,int>m;
bool fal;
int find(int x){return x == f[x] ? x : f[x] = find(f[x]);}
int main(){
  cin.tie(0)->sync_with_stdio(0);
  cin >> h >> w >> k;
  for(int i = 1;i <= k;i ++){
    cin >> r[i] >> c[i];
    f[i] = i,lm[i] = rm[i] = c[i],um[i] = dm[i] = r[i];//维护并查集四个方向的最远位置
    m[{r[i],c[i]}] = i;
  }
  for(int i = 1;i <= k;i ++){
    int x = r[i],y = c[i];
    for(int j = 0;j < 8;j ++){//检测每一个障碍周围的八个格子并合并
      int dx = x + d[j][0],dy = y + d[j][1];
      if(m[{dx,dy}]){
        int u = find(i),v = find(m[{dx,dy}]);
        lm[v] = min(lm[v],lm[u]),um[v] = min(um[v],um[u]);
        rm[v] = max(rm[v],rm[u]),dm[v] = max(dm[v],dm[u]);
        f[u] = v;
      }
    }
  }
  for(int i = 1;i <= k;i ++) //如果有一个障碍连通块横贯左下到右上，那么高桥将不能到达终点
    if((lm[i] == 1 || dm[i] == h) && (rm[i] == w || um[i] == 1)) fal = true;
  if(fal) printf("No\n");
  else printf("Yes\n");
  return 0;
}

```

---

### 题解 5：题解：[ABC413G] Big Banned Grid

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-07-06 16:50
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vte46fr0

## 思路

首先先建一个无向图 $G$，有 $K$ 个顶点。  
连边的时候，看一个障碍周围的八个位置（八联通），如果有障碍，就把两个连一起。

然后你发现，以满足 $r_i = H \lor c_i = 1$ 的点 $i$ 跑 dfs（bfs），如果高桥无法到达，当且仅当 dfs 可以跑到 $r_j = 1 \lor c_j = W$ 的点 $j$。

**证明**：显然如果 dfs 能跑到高桥就无法到达。如果高桥可以到达，则一定有一种走法是可行的，比如下图。这样就把空地分成了 $A$ 和 $B$ 两块。  
而这两块被分开了，就意味着 dfs 跑不到这样的 $j$。

![](https://cdn.luogu.com.cn/upload/image_hosting/hcab12st.png)

于是这题就没了。

[Submission](https://atcoder.jp/contests/abc413/submissions/67351270)

事实上这份代码可以创一个八联通数组，会更方便。

## 后记

感觉这题德不配位，只配当 D。

所以这么说，为什么你自己都吃了[ $4$ 次罚单](https://atcoder.jp/contests/abc413/submissions?f.Task=&f.LanguageName=&f.Status=&f.User=dongzirui0817)呢……

---

### 题解 6：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：梦见云月（UID 920947）
- 发布时间：2025-07-06 10:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/86qft0fn

### 思路：

首先我们考虑如果有解，则必然是从左上到右下的一条路径。

我们把障碍物及其八联通相连，组成若干个连通块。

若存在一个连通块截断了整个图，并且把起点和终点分成两部分，则必然无解。

实际上就是这些情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/kefwrvlj.png)

那我们考虑把障碍点排个序，从最左/下边开始爆搜八联通，看看是否能到达上面和右面就行了。

唯一难点在于想到这种思路。

### 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m;
int k;

pair<int,int>a[1000005];
int dx[10]={1,1,1,0,-1,-1,-1,0};
int dy[10]={-1,0,1,1,1,0,-1,-1};

inline bool cmp(pair<int,int>x,pair<int,int>y){
	if (x.first!=y.first) return x.first>y.first;
	return x.second<y.second;
}

map<pair<int,int>,int>vis;
map<pair<int,int>,int>mp;
int flag;
inline void dfs(int x,int y){
	vis[make_pair(x,y)]=1;
	if (x==1 || y==m){
		flag=1;
		return;
	}
	for (int i=0;i<8;i++){
		int xx=x+dx[i];
		int yy=y+dy[i];
		if (!mp[make_pair(xx,yy)] || vis[make_pair(xx,yy)]) continue;
		dfs(xx,yy);
		if (flag){
			return;
		}
	}
}

signed main(){
	cin>>n>>m>>k;
	for (int i=1;i<=k;i++){
		cin>>a[i].first>>a[i].second;
		mp[a[i]]=1;
	}	
	sort(a+1,a+k+1,cmp);
	for (int i=1;i<=k;i++){
		if (!vis[a[i]] && a[i].first==n){
			
			dfs(a[i].first,a[i].second);
			if (flag){
				cout<<"No";
				return 0;	
			}
		}
		if (!vis[a[i]] && a[i].second==1){
			
			dfs(a[i].first,a[i].second);
			if (flag){
				cout<<"No";
				return 0;	
			}
		}
	}
	cout<<"Yes";
	return 0;
} 
```

---

### 题解 7：AT_abc413_g

- 作者：jojo222（UID 1046434）
- 发布时间：2025-12-01 19:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/chkhhzhs

捡漏绿一道。
### 思路
如果直接模拟走空位的话时间会炸掉，再发现只需要判断是否能通过，那就看一下哪些障碍线会变得不能通过。
1. 连接左右或者上下；
2. 包裹起点或者终点。

然后就结束了。直接从一面墙搜索到另外一面墙，记得遍历过的标记一下。

记得特判只有一行/列的情况，一个格子贴着两面墙，反正我区分不过来。
### 代码
```cpp
int h, w, k;
bool vis[200005] = {1};
pair<int, int> a[200005];
map<pair<int, int>, int> mp;
int check(int i)
{
	if(a[i].first == 1) return 0;
	else if(a[i].first == h) return 1;
	else if(a[i].second == 1) return 2;
	else if(a[i].second == w) return 3;
	else return -1;
}
bool solve(int i)
{
	if(vis[i]) return 0;
	int c = check(i);
	queue<pair<int, int>> q;
	q.push(a[i]), vis[i] = 1;
	while(!q.empty())
	{
		auto p = q.front();
		q.pop();
		for(int dx = -1; dx <= 1; dx++)
			for(int dy = -1; dy <= 1; dy++)
			{
				if(!dx && !dy) continue;
				int tx = p.first + dx, ty = p.second + dy;
				int id = mp[{tx, ty}];
				if(tx < 1 || tx > h || ty < 1 || ty > w || vis[id]) continue;
				vis[id] = 1;
				int x = check(id) ^ c;
				if(~check(id) && (x == 1 || x == 2)) return 1;
				q.push({tx, ty});
			}
	}
	return 0;
}
int main()
{
	read(h, w, k);
	if((h == 1 || w == 1) && k) { Flag(0); return 0; }
	for(int i = 1, x, y; i <= k; i++)
		read(a[i]), mp[a[i]] = i;
	rep(i, 1, k) if(~check(i) && solve(i)) { Flag(0); return 0; }
	Flag(1);
	return 0;
}
```
注：原来墙编号异或现在墙编号然后判断恰好包括了这四种情况。

---

### 题解 8：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：ctzm（UID 1096384）
- 发布时间：2025-07-07 15:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/veuwq7mz

有生之年能在 ABC 发 akak，此生无憾矣！

---

最简单的一集，这才是 Beginner Contest。

题意：$n \times m$ 网格图，$k$ 个点是障碍，其他是空地，问四联通意义下**能不能**从 $(1,1)$ 到 $(n,m)$。

$n,m,k \le 2 \times 10^5$。

---

事实上，当且仅当我们有一串障碍物从最左侧或者最下侧延伸到最右侧或者最上侧，答案为 `No`。稍加分析可以发现，这一串障碍物是**八联通意义下**的。

因此，只需为所有障碍物 $(x,y)$ 满足 $x = n$ 或 $y = 1$（在左下边缘上）为起点运行 DFS 即可。最终，我们检查是否有某个障碍物 $(x,y)$ 满足 $x = 1$ 或 $y = m$（在右上边缘上）被访问，如果有，答案为 `No`，反之为 `Yes`。

请注意，我们不需要显式地把 $n \times m$ 网格图建出来，我们只需要向八个方向移动，判断对应坐标是哪个障碍物并处理即可。这可以通过提前将障碍物排序并使用二分查找，或使用如 C++ 中的 `map` 等结构实现。

[实现示例：](https://atcoder.jp/contests/abc413/submissions/67342568)

```cpp
#include<bits/stdc++.h>
using namespace std;
const int dx[8]={1,1,1,0,0,-1,-1,-1},dy[8]={1,0,-1,1,-1,1,0,-1};
int n,m,k,ans;
pair<int,int> p[200020];
bool vis[200020];
void dfs(int x){
	vis[x]=1;
	for(int i=0;i<8;i++){
		pair<int,int> t={p[x].first+dx[i],p[x].second+dy[i]};
		int _=lower_bound(p+1,p+k+1,t)-p;
		if(p[_]==t&&!vis[_])dfs(_);
	}
}
int main(){
	cin.tie(0)->sync_with_stdio(0);
	cout.tie(0);
	cin>>n>>m>>k;
	for(int i=1;i<=k;i++){
		int a,b;
		cin>>a>>b;
		p[i]={a,b};
	}
	sort(p+1,p+k+1);
	for(int i=1;i<=k;i++){
		if(!vis[i]&&(p[i].first==n||p[i].second==1))dfs(i);
	}
	for(int i=1;i<=k;i++){
		ans|=(vis[i]&&(p[i].first==1||p[i].second==m));
	}
	cout<<(ans?"No":"Yes");









	return 0;
}
```

---

### 题解 9：Big Banned Grid

- 作者：MrPython（UID 679581）
- 发布时间：2025-07-06 18:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r1sdl8st

题目要求从左上角走到右下角。但是网格很大，全部遍历一遍非常不可行。

联想到小时候玩迷宫的经验，可以发现：如果可达的话，沿着墙走一定是对的。因此我们只需要关心墙边的格子就可以了。此处的“墙边”指所有墙八方向的格子以及边缘的所有格子。

只在这些被关心的格子中做 BFS。可以开一个 set 存下所有被关心的格子与被访问过的格子，每一步拓展的时候从 set 里检查。

```cpp
#include <cstddef>
#include <iostream>
#include <queue>
#include <set>
#include <utility>
#include <vector>
using namespace std;
istream& fin = cin;
ostream& fout = cout;
using ui = unsigned int;
using uli = unsigned long long int;
using li = long long int;
int main(void) {
  ios::sync_with_stdio(false), cin.tie(nullptr), cout.tie(nullptr);
  size_t n, m, k;
  fin >> n >> m >> k;
  set<pair<ui, ui>> blk;
  while (k--) {
    ui x, y;
    fin >> x >> y;
    blk.emplace(--x, --y);
  }
  set<pair<ui, ui>> fav;
  for (auto [x, y] : set(blk))
    for (auto [nx, ny] :
         {pair(x + 1, y), pair(x, y + 1), pair(x - 1, y), pair(x, y - 1),
          pair(x + 1, y + 1), pair(x + 1, y - 1), pair(x - 1, y + 1),
          pair(x - 1, y - 1)})
      if (nx < n && ny < m)
        fav.emplace(nx, ny);
  for (size_t i = 0; i < n; ++i)
    fav.emplace(i, 0), fav.emplace(i, m - 1);
  for (size_t j = 0; j < m; ++j)
    fav.emplace(0, j), fav.emplace(n - 1, j);
  for (auto i : blk)
    fav.erase(i);
  set<pair<ui, ui>> vis;
  vis.emplace(0, 0);
  queue<pair<ui, ui>> q{{{0, 0}}};
  while (!q.empty()) {
    auto [x, y] = q.front();
    q.pop();
    for (auto [nx, ny] :
         {pair(x + 1, y), pair(x, y + 1), pair(x - 1, y), pair(x, y - 1)})
      if (fav.contains({nx, ny}) && vis.emplace(nx, ny).second)
        q.emplace(nx, ny);
  }
  fout << (vis.contains({n - 1, m - 1}) ? "Yes\n" : "No\n");
  return 0;
}
```

---

### 题解 10：题解 ABC413G - Big Banned Grid

- 作者：JuRuoOIer（UID 476093）
- 发布时间：2025-06-29 09:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/08bfzwfn

# 题解 ABC413G - Big Banned Grid

谨以此题解，纪念我 OI 生涯第一次赛时过 G，也纪念我入坑至今最简单的 G。

花絮：这个彩笔在连续四次 rated 的 ABC 中被 E 放数学做局了，这把终于突破了 ABCD，但还是没过 E。

本题的前置知识：搜索、map（或二分查找）。本题真的很简单，所以题解中以引导为主，给脑筋急转弯没解出来的选手一个亲手切 G 的爽快体验。

### 题意

给定 $n\times m$ 的网格，其中有 $k$ 个格子 $(x_1,y_1),(x_2,y_2),\dots,(x_k,y_k)$ 不能走，走的时候每次只能向上下左右中的一个方向移动一格，且不能移出网格，求是否能从 $(1,1)$ 走到 $(n,m)$。$n,m,k\le2\times10^5$。

### 做法

显然容易想到爆搜，但数据范围太大了，支撑不起爆搜。

但是我们发现障碍物的数量很少，于是考虑从障碍物入手解题。

如下图（1），你可以画出可能的障碍物排布方式，使得不能从左上角走到右下角吗？只需要大体画出分布位置即可，图（2）是一个示例。（**这里建议先自己画出可能的情况。**）

![](https://cdn.luogu.com.cn/upload/image_hosting/sqlo3vqa.png)

画出来了吗？不难发现，情况可以分为四类：

![](https://cdn.luogu.com.cn/upload/image_hosting/cm5gy6m5.png)

显然，当左上角或右下角被围起来，或者有一片障碍物横穿上下或者左右的时候，没有办法从左上角走到右下角。那如何判断障碍物分布是否属于上面四类呢？

注意我们最开始说的**从障碍物入手解题**。障碍物的数量只有 $2\times10^5$ 个，而想要彻底挡住肯定需要中间不空，即我们需要找到**障碍物的连通块**，然后对于每个连通块求出其四至点并判断是否满足上述至少一种情形，这个过程可以使用搜索完成，且可以直接 `map` 套 `map` 维护每个障碍物的位置（它甚至带着 `cin/cout` 能跑进 1s！）。由于斜着摆放的障碍物也无法通过，所以计算连通块时需要按照**八连通**来计算。至此，这道题就完成了，复杂度 $O(k\log k)$，常数巨大，但 C++ 本身就快，AT 机子也快，时限又是 2s，反正代码好写，何乐而不为呢？

如果你不会 `map`，也可以将障碍排序后每次进行二分查找来判断一个格子是否是障碍物。

### 代码

笑点解析：这玩意能跑到 974ms。

```cpp
#include<iostream>
#include<cstdio>
#include<cstdlib>
#include<ctime>
#include<fstream>
#include<algorithm>
#include<queue>
#include<cmath>
#include<vector>
#include<map>
#include<set>
#include<cstring>
#include<string>
#define ll long long
#define ull unsigned long long
#define lf double
#define ld long double
using namespace std;
ll n,m,k,x[200010],y[200010],vis[200010],u,d,l,r;
map<ll,map<ll,ll> > mp;//mp[i][j] 表示位于 [i][j] 的障碍物的编号（没有为 0）
const ll dx[]={1,-1,0,0,1,1,-1,-1};
const ll dy[]={0,0,1,-1,1,-1,1,-1};//注意是八连通
void dfs(ll nowx,ll nowy){
//真的是字面意思上的爆搜
	u=min(nowx,u);
	d=max(nowx,d);
	l=min(nowy,l);
	r=max(nowy,r);
	for(int i=0;i<8;i++){
		ll nx=nowx+dx[i],ny=nowy+dy[i];
		ll tmp=mp[nx][ny];
		if(tmp&&!vis[tmp]){
			vis[tmp]=1;
			dfs(nx,ny);
		}
	}
}
int main(){
	cin>>n>>m>>k;
	for(int i=1;i<=k;i++){//注意：这里一定要从 1 开始！！！
		cin>>x[i]>>y[i];
		mp[x[i]][y[i]]=i;
	}
	for(int i=1;i<=k;i++){
		if(!vis[i]){
			u=n;d=0;l=m;r=0;//初始化四至点
			vis[i]=1;
			dfs(x[i],y[i]);
			if(u==1&&(l==1||d==n)||(l==1||d==n)&&r==m){//判断是否满足条件
				cout<<"No";
				return 0;
			}
		}
	}
	cout<<"Yes";
	return 0;
}
```

---

### 题解 11：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：Double_Light（UID 761137）
- 发布时间：2025-07-06 09:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rb2dhu0t

考虑什么情况下走不通，也就是障碍连成以下四条线之一：

![](https://cdn.luogu.com.cn/upload/image_hosting/orb9xd51.png)

首先把靠近上下左右边界的障碍打上不同的标记。

接下来用 map 记录每个位置上的障碍编号。

然后采用并查集，枚举每个障碍，与周围八连通的障碍合并到一个集合中。

最后假设某个格子同时被打上了左上、上下、右下、左右对应的标记，那么走不到，否则可以走到。

下面是代码。

```cpp
#include<iostream>
#include<algorithm>
#include<map>
using namespace std;
int n,m;
int k;
int fa[200005];
int a[200005][4];
struct node{
	int x,y;
}b[200005];
int Find(int x){
	if(x==fa[x])return x;
	return fa[x]=Find(fa[x]);
}
void Union(int x,int y){
	x=Find(x);y=Find(y);
	if(x==y)return ;
	fa[x]=y;
	for(int i=0;i<=3;i++){
		a[y][i]=max(a[y][i],a[x][i]);
	}
}
map<pair<int,int>,int>ma;
int main(){
	cin>>n>>m>>k;
	for(int i=1;i<=k;i++)fa[i]=i;
	for(int i=1;i<=k;i++){
		int x,y;
		cin>>x>>y;
		b[i].x=x;b[i].y=y;
		if(x==1)a[i][0]=1;
		if(x==n)a[i][2]=1;
		if(y==m)a[i][1]=1;
		if(y==1)a[i][3]=1;
		ma[{x,y}]=i;
	}
	for(int i=1;i<=k;i++){
		for(int x=-1;x<=1;x++){
			for(int y=-1;y<=1;y++){
				if((x||y)&&ma[{b[i].x+x,b[i].y+y}]){
					Union(ma[{b[i].x+x,b[i].y+y}],i);
				}
			}
		}
	}
	for(int i=1;i<=k;i++){
		if(a[i][0]&&a[i][3]||a[i][0]&&a[i][2]||a[i][3]&&a[i][1]||a[i][2]&&a[i][1]){
			cout<<"No\n";
			return 0;
		}
	}
	cout<<"Yes\n";
	return 0;
}
```

---

### 题解 12：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：RiverBird208（UID 770891）
- 发布时间：2025-07-06 08:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/31x6ph5q

## 前言
这场 ABC 切了 ABCDG，应该是我做过的最简单的 G。

发现如果不行，必定有一个障碍物联通块（八联通）将 $(1,1)$ 和 $(H,W)$ 隔开。

发现有以下四种情况：
1. 一列下来

大概长这样：
[![pVKbuVO.png](https://s21.ax1x.com/2025/07/06/pVKbuVO.png)](https://imgse.com/i/pVKbuVO)
（黑色表示整个网格，红色表示分开 $(1,1)$ 和 $(H,W)$ 的一个障碍物联通块，下同。）

发现此时就是一个联通块的 $r$ 值最小为 $1$，最大为 $H$。（显然，$r$ 的值连续。）

2. 一行到底

大概长这样：
[![pVKbKaD.png](https://s21.ax1x.com/2025/07/06/pVKbKaD.png)](https://imgse.com/i/pVKbKaD)
发现此时就是一个联通块的 $c$ 值最小为 $1$，最大为 $W$。（显然，$c$ 的值也连续。）

3. 卡住左上角

大概长这样：
[![pVKblPH.png](https://s21.ax1x.com/2025/07/06/pVKblPH.png)](https://imgse.com/i/pVKblPH)
发现就是一个联通块的 $r$ 值和 $c$ 值最小均为 $1$。

4. 卡住右下角

大概长这样：
[![pVKb1Gd.png](https://s21.ax1x.com/2025/07/06/pVKb1Gd.png)](https://imgse.com/i/pVKb1Gd)
发现就是一个联通块的 $r$ 值最大为 $H$，$c$ 值最大为 $W$。

并查集，维护每个联通块的 $r,c$ 的最大/小值。

时间复杂度：$\Theta(k\log k)$。

代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
int h,w,k,r[N],c[N];
map<pair<int,int>,int>dt;
int dx[]={-1,-1,-1,0,1,1,1,0};
int dy[]={-1,0,1,1,1,0,-1,-1};
int f[N],xmn[N],xmx[N],ymn[N],ymx[N];
int find(int x){return x==f[x]?x:f[x]=find(f[x]);}
void merge(int x,int y){
	x=find(x),y=find(y);
	if(x==y)return;
	f[y]=x;
	xmn[x]=min(xmn[x],xmn[y]);
	xmx[x]=max(xmx[x],xmx[y]);
	ymn[x]=min(ymn[x],ymn[y]);
	ymx[x]=max(ymx[x],ymx[y]);
}
int main(){
	cin>>h>>w>>k;
	for(int i=1;i<=k;i++){
		cin>>r[i]>>c[i];dt[{r[i],c[i]}]=i;
		f[i]=i;
		xmn[i]=xmx[i]=r[i],ymn[i]=ymx[i]=c[i];
		for(int d=0;d<8;++d){
			int tx=r[i]+dx[d],ty=c[i]+dy[d];
			if(dt.count({tx,ty}))merge(dt[{tx,ty}],i);
		}
	}
	for(int i=1;i<=k;i++)if((xmn[i]==1&&xmx[i]==h)||(ymn[i]==1&&ymx[i]==w)){cout<<"No";return 0;}
	for(int i=1;i<=k;i++)if((xmn[i]==1&&ymn[i]==1)||(xmx[i]==h&&ymx[i]==w)){cout<<"No";return 0;}
	cout<<"Yes";
	return 0;
}
```

---

### 题解 13：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2025-07-06 21:19
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4jfbkpox

# AT_abc413_g 题解

## 思路

长宽乘积极大，不能直接在整张图上计算。但是会发现顶多有 $2 \times 10^5$ 个障碍，同一行内的障碍会把该行的可通行范围切成若干块，把每一块都赋予一个编号，相邻的两行间可互相通行的块连接，从出发点所在块开始进行广搜，即可得出是否能够通达终点。

举第二个样例为例，结合样例二图片，我们要求出的块，第一行是 $(1,1),(3,5),(7,7)$，第二行是 $(1,3),(5,7)$，连边后问题转化为简单图论问题。

## 代码

```cpp
const int N=5000005;
const int M=50000005;

int n,m,k,idx;
vector<pii> vec[N];
vector<int> g[N];
int p[N];
int e[M],ne[M],h[N],tot;
queue<int> q;
bool vis[N];

void add(int a,int b) {
    e[tot]=b,ne[tot]=h[a],h[a]=tot++;
}

void bfs() {
    q.emplace(1);
    vis[1]=true;
    while (!q.empty()) {
        int u=q.front(); q.pop();
        _graph(i,u) if (!vis[e[i]]) q.emplace(e[i]),vis[e[i]]=true;
    }
}

struct node {
    int a,b;
    friend bool operator < (const node& a,const node& b) {
        if (a.a!=b.a) return a.a<b.a;
        else return a.b<b.b;
    }
} arr[N];

int main() {
    memset(h,-1,sizeof(h));
    read(n),read(m),read(k);
    _rep(i,1,k) {
        int a,b;
        read(a),read(b);
        arr[i]={a,b};
    }
    sort(arr+1,arr+1+k);
    _rep(i,1,n) vec[i].emplace_back(pii{1,m});
    _rep(i,1,k) {
        int a=arr[i].a,b=arr[i].b;
        if (b==vec[a].back().first) vec[a].back().first++;
        else if (b==vec[a].back().second) vec[a].back().second--;
        else {
            auto t=vec[a].back();
            vec[a].pop_back();
            vec[a].emplace_back(pii{t.first,b-1});
            vec[a].emplace_back(pii{b+1,t.second});
        }
        if (vec[a].back().first>vec[a].back().second) vec[a].pop_back();
    }
    _rep(i,1,n) _rep(j,0,(int)vec[i].size()-1) g[i].emplace_back(++idx);
    _rep(i,2,n) {
        _rep(j,0,(int)vec[i].size()-1) {
            while (p[i-1]<=(int)vec[i-1].size()-1 && vec[i-1][p[i-1]].second<vec[i][j].first) p[i-1]++;
            while (p[i-1]<=(int)vec[i-1].size()-1 && vec[i-1][p[i-1]].first<=vec[i][j].second) add(g[i-1][p[i-1]],g[i][j]),add(g[i][j],g[i-1][p[i-1]]),p[i-1]++;
            p[i-1]--;
            if (p[i-1]<0) p[i-1]++;
        }
    }
    bfs();
    if (vis[idx]) puts("Yes");
    else puts("No");
    return 0;
}
```

---

### 题解 14：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：Zhang_Shao_（UID 1269373）
- 发布时间：2025-07-06 19:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kuivzcgu

### [题意](https://atcoder.jp/contests/abc413/tasks/abc413_g)
有一个 $H \times W$ 的网格，令 $(i , j)$ 表示从上往下第 $i$ 行、从左往右第 $j$ 列的格子。每个格子上可能放着障碍，也可能是空地。有 $K$ 个格子上放着障碍：$(r_1 , c_1) , (r_2 , c_2) , \cdots , (r_K , c_K)$。高桥在 $(1 , 1)$ 处，他想要通过不断地移动到相邻的空地来到达 $(H , W)$。请问他能否完成？

### 思路
考虑常规方法。从点 $(1 , 1)$ 开始进行深度优先搜索或广度优先搜索，判断能否搜索到点 $(H , W)$，时间复杂度为 $\mathcal{O}(H \times W)$，无法接受。

由于 $K \in [0 , 2 \times 10^5]$，可利用 $K$ 个障碍点来判断连通性。故原题可化为：有一个 $H \times W$ 的网格，能否在只经过 $(r_1 , c_1) , (r_2 , c_2) , \cdots , (r_K , c_K)$ 这 $K$ 个点的情况下，向上、左上、左、左下、下、右下、右与右上这八个方向，从第一行或最后一列移动到第一列或最后一行？

对此，只需枚举 $K$ 个点，进行不重复的深度优先搜索或广度优先搜索，判断障碍点的连通性，得到答案。时间复杂度为 $\mathcal{O}(K)$，可以接受。

### 代码
```cpp
/*
~~~~拒绝抄袭~~~~
*/
#include<bits/stdc++.h>
using namespace std;
const int maxn=2e5+5;
// k的极限值
int h,w;
int dx[8]={-1,-1,-1,0,1,1,1,0},dy[8]={1,0,-1,-1,-1,0,1,1};
// 方向数组
struct dot{
	int x,y;
}v[maxn];
// 障碍点数组
map<pair<int,int>,bool> vis;
map<pair<int,int>,bool> mp;
// 标记数组存不下，用 map 存储
bool dfs(int fx,int fy){
	if(fx==1 || fy==w) return 1;
	bool flag=0;
	vis[{fx,fy}]=1;
	for(int i=0;i<8;i++){
		int gx=fx+dx[i],gy=fy+dy[i];
		if(gx<1 || gy<1 || gx>h || gy>w) continue;
		if(!mp[{gx,gy}]) continue;
		if(vis[{gx,gy}]) continue;
		if(dfs(gx,gy)) flag=1;
	}
	return flag;
}
// 深度优先搜索（也可以用广度优先搜索）
int main(){
    ios::sync_with_stdio(0);
    ios_base::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
// 关闭输入输出流
    int k;
    cin>>h>>w>>k;
    for(int i=1;i<=k;i++){
		cin>>v[i].x>>v[i].y;
		mp[{v[i].x,v[i].y}]=1;
	}
	bool flag=0;
	for(int i=1;i<=k;i++){
		if(v[i].x<h && v[i].y>1) continue;
		if(vis[{v[i].x,v[i].y}]) continue;
		if(dfs(v[i].x,v[i].y)){
			flag=1;
			break;
		}
	}
// 判断并搜索
	if(flag) cout<<"No\n";
	else cout<<"Yes\n";
// 输出
	return 0;
}
```
[AC](https://atcoder.jp/contests/abc413/submissions/67383736)

---

### 题解 15：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：NyaingCBC（UID 581015）
- 发布时间：2025-07-06 10:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4h6h62lc

## 思路分析

相信大部分人的第一思路都是深搜什么的，然后 $(2\times10^5)^2$ 当场爆炸。

不过我们发现如果我们能够八连通的画出这么一道只经过障碍的线，使其从左边界或下边界连到右边界或者上边界，那他一定就被分开了。反之则一定没有分开。

正着想其实没啥大的问题，你甚至可以画画图或者四种情况分讨一下就能出来。反之则因为它可以四联通的到处钻洞，一定能够找到一条路。

有没有这样一条路径呢？深搜吗？其实我们发现这条线没有多高的要求，他甚至不需要是一条简单路径，是、只要能够连上两边就行了。所以，并查集是一个不错的选择。

代码如下：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n, m, k, l[200005], r[200005], f[200005]; 
map<pair<int, int>, int>id;
constexpr int
dx[] = { 0,0,1,1,1,-1,-1,-1 },
dy[] = { 1,-1,0,1,-1,0,1,-1 };
inline int find(int p) {
	return f[p] != p ? f[p] = find(f[p]) : p;
}
inline void merge(int l, int r) { f[find(l)] = find(r); }
signed main(){
	ios::sync_with_stdio(0);
	cin >> n >> m >> k;
	for (int i = 1; i <= n; ++i)
		id[make_pair(i, 0)] = 1,
		id[make_pair(i, m + 1)] = 2;
	for (int i = 1; i <= m; ++i)
		id[make_pair(0, i)] = 2,
		id[make_pair(n + 1, i)] = 1;
	for (int i = 1; i <= k; ++i)
		cin >> l[i] >> r[i],
		id[make_pair(l[i], r[i])] = i + 2;
	for (int i = 1; i <= k + 2; ++i) f[i] = i;
	for (int i = 1; i <= k; ++i)
		for (int j = 0; j != 8; ++j)
			if (id.count(make_pair(l[i] + dx[j], r[i] + dy[j])))
				merge(i + 2, id[make_pair(l[i] + dx[j], r[i] + dy[j])]);
	cout << (find(1) == find(2) ? "No\n" : "Yes\n");
}
```

难度大概中位绿。

---

### 题解 16：【0】题解：AT_abc413_g [ABC413G] Big Banned Grid【搜索】

- 作者：ExFish（UID 1285208）
- 发布时间：2025-07-06 08:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ucgflxsm

有史以来最简单的 G 题。

题意：给你一个 $H\times M$ 的地图，然后给你 $K$ 个障碍物，问左上是否能走到右下。

首先直接走会超时，因为地图大小是 $H\times M\leq 10^{10}$。我们考虑转化这个问题，判断是否有一条墙壁完整挡住了地图。这时我们就需要分一下类：

- 左侧墙壁走到右边或上面，把地图分开。
- 底下墙壁走到右边或上面，把地图分开。

然后我们考虑如何找这样的墙壁。可以考虑用 `set` 记录，枚举一下墙壁的起点，然后暴力搜。注意这里要用八连通的搜法，原因可以看样例的墙壁。并且，每搜一个点，就要删掉 `set` 内的记录，表示已经存在了。当墙壁闭合，也就是框住了起点，问题也就有答案了。

具体看代码：


```cpp
#include<bits/stdc++.h>
using namespace std;
int h,m,k;
int dx[]={0,1,0,-1,1,1,-1,-1},
	dy[]={1,0,-1,0,-1,1,-1,1};
set<pair<int,int>>Node;
void dfs(int x,int y){
	Node.erase({x,y}); // use
	if(x==h||y==1){
		// webbed.
		cout<<"No\n";
		exit(0);
	}
	for(int i=0;i<8;i++){
		int nx=x+dx[i],
			ny=y+dy[i];
		if(nx<1||ny<1||nx>h||ny>m)
			continue;
		if(!Node.count({nx,ny}))
			continue;
		dfs(nx,ny);
	}
}
signed main(){
	cin>>h>>m>>k;
	for(int i=1;i<=k;i++){
		int x,y;
		cin>>x>>y;
		Node.insert({x,y});
	}
	for(int i=1;i<=m;i++)
		if(Node.count({1,i}))dfs(1,i);
	for(int i=1;i<=h;i++)
		if(Node.count({i,m}))dfs(i,m);
	cout<<"Yes";	
	return 0;
}
```

---

### 题解 17：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-07-06 07:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6hw3hzdz

G 从未如此之水。

## 思路

首先我们看看对于一个叉，以它为中心的 $3 \times 3$ 的九宫格内有没有其他叉，有，则他们两个可以阻挡高桥，那么把它们联通。

然后，我们把原来 $H \times W$ 矩阵每个边找出来（也就是把所有 $i=1,i=H,j=1,j=W$ 的 $(i,j)$ 找出来。）随后从上到下，从左到右把每条边标号。如图：

![](https://cdn.luogu.com.cn/upload/image_hosting/bc70plfc.png?x-oss-process=image/resize,m_lfit,h_170,w_225)



然后分类讨论。（一下记 $f(a,b)$ 为是否存在两个叉分别在边 $a,b$ 使得这两个叉联通，有则为 $1$ 否则为 $0$）

注意到若：

$$
f(1,4)+f(1,2)+f(4,3)+f(2,3) > 0
$$

则答案为 `No`，因为此时它们一定有一条为叉的路径把起点和终点分割开来。

代码很简单就不放了。

---

### 题解 18：题解：AT_abc413_g [ABC413G] Big Banned Grid

- 作者：Redshift_Shine（UID 475403）
- 发布时间：2025-07-06 07:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/szgg71bl

一道完全不配被放在 G 的题目，甚至没有 F 难。

由题知 $(1,1)$ 走不到 $(H,K)$ 的充要条件是右上边界和左下边界被八连通的障碍块连通，并查集检验即可。有人说这个是最大流最小割定理的什么的，我不知道，总之不影响做这道题。

时间复杂度 $O(K\alpha(K))$，我的具体实现中会带个 $\log$，因为我用了 `map`，实际上可以拆成 `unordered_map` 来消掉。

```c++
// #define Redshift_Debug
#ifdef Redshift_Debug
#define debug(...) fprintf(stderr, __VA_ARGS__)
#include <chrono>
#else
#define debug(...)
#endif
#include <cstdio>
#include <iostream>
#include <map>
#include <utility>
using namespace std;
const int N = 2e5 + 10;
int n, m, k, x[N], y[N], f[N];
using pii = pair<int, int>;
map<pii, int> mp;
inline int find(int x)
{
	return x == f[x] ? x : f[x] = find(f[x]);
}
inline void merge(int x, int y)
{
	x = find(x), y = find(y);
	if (x == y)
		return;
	f[y] = x;
}
const int dx[]{0, 1, 1, 1, 0, -1, -1, -1}, dy[]{1, 1, 0, -1, -1, -1, 0, 1};
void run()
{
	cin.tie(0);
	cout.tie(0);
	ios::sync_with_stdio(0);
	cin >> n >> m >> k;
	f[k + 1] = k + 1;
	for (int i = 1; i <= k; i++)
	{
		f[i] = i;
		cin >> x[i] >> y[i];
		mp[pii{x[i], y[i]}] = i;
		if (x[i] == 1 or y[i] == m)
			merge(0, i);
		if (x[i] == n or y[i] == 1)
			merge(k + 1, i);
	}
	for (int i = 1; i <= k; i++)
	{
		for (int j = 0, nx, ny; j < 8; j++)
		{
			nx = x[i] + dx[j], ny = y[i] + dy[j];
			if (!mp.count({nx, ny}))
				continue;
			merge(i, mp[pii{nx, ny}]);
		}
	}
	if (find(0) == find(k + 1))
		cout << "No\n";
	else
		cout << "Yes\n";
}
int main()
{
#ifdef Redshift_Debug
	auto st = chrono::high_resolution_clock::now();
#endif
	run();
#ifdef Redshift_Debug
	auto ed = chrono::high_resolution_clock::now();
	fprintf(stderr, "%.9lf\n", (ed - st).count() / 1e9);
#endif
}
```

---

