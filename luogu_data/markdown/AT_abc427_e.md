# AT_abc427_e [ABC427E] Wind Cleaning

- 难度：提高+/省选−（difficulty=4）
- 标签：广度优先搜索 BFS, 记忆化搜索
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc427_e

## 题目描述

有一个 $H$ 行 $W$ 列的网格。设 $(i, j)$ 表示从上往下第 $i$ 行、从左往右第 $j$ 列的格子。

高桥位于这个网格中的某个格子，网格中有些格子上有垃圾。

每个格子的状态由 $H$ 个长度为 $W$ 的字符串 $S_1, S_2, \ldots, S_H$ 给出，其中 $S_{i, j}$ 表示 $S_i$ 的第 $j$ 个字符，含义如下：

- 如果 $S_{i, j} =$ `T`，那么 $(i, j)$ 格子是高桥所在的位置；
- 如果 $S_{i, j} =$ `#`，那么 $(i, j)$ 格子上有垃圾；
- 如果 $S_{i, j} =$ `.`，那么 $(i, j)$ 格子为空，没有垃圾。

高桥所在的格子上没有垃圾。

他可以重复执行如下操作：

- 选择四个方向之一（上、下、左、右），并将所有垃圾同时向该方向移动一格。若垃圾移出网格，则该垃圾会消失；若垃圾移到他所在的格子，他就会变脏。

请判断，能否在不让他变脏的情况下，让所有垃圾都消失。如果可以，输出所需的最小操作次数；否则输出 $-1$。

## 输入格式

输入按以下格式从标准输入读入：

> $H$   $W$   $S_1$   $S_2$   $\vdots$   $S_H$

## 输出格式

如果高桥可以在不变脏的情况下让所有垃圾都消失，输出最小操作次数。否则输出 $-1$。

## 样例

### 样例输入 #1

```text
3 4
###.
#.T.
...#
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
3 3
###
#T#
###
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
5 5
###..
#T...
..##.
##..#
#..#.
```

### 样例输出 #3

```text
5
```

## 提示

### 样例解释 1

高桥可以用三次操作使所有垃圾消失，过程如下：

- 第一次选择“上”，操作后垃圾位于 $(1, 1)$ 和 $(2, 4)$。
- 第二次选择“右”，操作后垃圾位于 $(1, 2)$。
- 第三次选择“上”，操作后所有垃圾消失。

### 数据范围

- $2 \leq H, W \leq 12$
- $S_i$ 为长度为 $W$ 的只包含 `T`、`#` 和 `.` 的字符串
- 恰有一个 $(i, j)$ 使 $S_{i, j} =$ `T`
- 至少有一个 $(i, j)$ 使 $S_{i, j} =$ `#`

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：AT_abc427_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-10-12 11:29
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/d1mo57xs

怎么会这样？我想了大半年的状压，真没想到会是个普普通通的暴力题，只是加了个记忆化而已……

数据范围神秘，$n,m \le 12$，容易联想到状压，但别忘了，这么小的数据范围，还有一种可能，那就是——暴力！

考虑暴力 BFS 枚举这个移动的过程。传参可以传入一个 `set` 表示当前剩余的垃圾所处的位置，以及一个 $step$ 表示当前操作了多少次。

先取出队头，然后考虑继续转移。枚举这一次想要往哪个方向移动（上、下、左、右），然后新开一个 `set`，遍历原 `set`，看看每个垃圾移动到了哪个位置——如果移出去了，那么这个垃圾就消失了，不用放进新 `set` 里；但如果这个垃圾移动到了高桥所处的位置，那么就不能采取这个方向的移动方法，全盘都得否掉了；否则的话，就把它新的位置塞进新 `set` 里就好啦。如果没被全盘否掉，就把新的情况扔进队列，等待继续处理就 OK 了。

但是这样会超时——死得很透彻，因此需要考虑加一些剪枝。可以很快反应到搜索最常用的剪枝——记！忆！化！对极了，就是记忆化。但是记忆化啥呢？当然是记忆化那个 `set` 啦！但是无法开数组，毕竟记忆化 `set` 确实有点神秘，因此开个 `map` 就好啦。

说是记忆化，其实更像是打了个标记。

代码特别好写。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define fr first
#define se second
#define pb push_back
using namespace std;
struct node{set<pii> s;int c;};
int n,m,Tx,Ty;char a[20][20];
set<pii> St;queue<node> q;
int dx[]={0,1,0,-1},dy[]={1,0,-1,0};
map<set<pii>,bool> mp;
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}

int main(){
    n=read(),m=read();
    for(int i=1;i<=n;i++)
        for(int j=1;j<=m;j++){
            cin>>a[i][j];
            if(a[i][j]=='T')Tx=i,Ty=j;
            else if(a[i][j]=='#')St.insert({i,j});else;
        }
    q.push({St,0});
    while(!q.empty()){
        auto [s,c]=q.front();q.pop();
        if(s.empty()){cout<<c<<"\n";return 0;}
        if(mp[s])continue;mp[s]=1;
        for(int i=0;i<4;i++){
            set<pii> w;w.clear();bool flag=1;
            for(auto [x,y]:s){
                int x2=x+dx[i],y2=y+dy[i];
                if(x2<1||x2>n||y2<1||y2>m)continue;
                if(x2==Tx&&y2==Ty){flag=0;break;}
                w.insert({x2,y2});
            }if(flag)q.push({w,c+1});
        }
    }cout<<"-1\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解 [ABC427E] Wind Cleaning

- 作者：cjh20090318（UID 577880）
- 发布时间：2025-10-16 17:06
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/o57tcx5r

隔壁 F 通过率比这个低都能评绿，这题还只能评黄，多少有点委屈了。

喜报：[现在升绿了](https://www.luogu.com.cn/ticket/JURL021744)。

有一个好写且跑得快的算法。

类似的题目：[P6226 [BalticOI 2019] 潜艇 / Nautilus](https://www.luogu.com.cn/problem/P6226)。

## 分析

考虑如何表示地图的状态。

可以用 $H$ 个长度 $W$ 的 `std::bitset`，其中 `1` 标记为垃圾，`0` 标记为空地。

然后就可以非常方便的进行移动的操作，具体地，设第 $i$ 个 `std::bitset` 为 $b_i$：

- 上移：$b_i \gets b_{i+1}$；
- 下移：$b_i \gets b_{i-1}$；
- 左移：$b_i \gets b_i \operatorname{rsh} 1$（$\operatorname{rsh}$ 表示位运算右移操作）；
- 右移：$b_i \gets b_i \operatorname{lsh} 1$（$\operatorname{lsh}$ 表示位运算左移操作）；

当 `std::bitset` 全部为 $0$ 时，即垃圾已全部移出场外。

在移动过程中，要保证 `T` 的位置始终不能有垃圾，检测对应位是否为 $1$ 即可。

在广度优先搜索时，用 `std::unordered_map` 表示每一个状态的距离，此时需要重载哈希函数。

状态数是 $O(HW)$ 种，每次搜索扩展的复杂度为 $O(\frac{HW}{w})$，所以总的时间复杂度是 $O(\frac{H^2W^2}{w})$。

当然如果你足够精通位运算也可以使用 $16$ 位的 `short` 代替。

## 代码

代码中的 $n,m$ 即代表题目中的 $H,W$。

### 赛时的 `std::bitset` 实现版本

```cpp
//the code is from chenjh
#include<bits/stdc++.h>
using namespace std;
typedef unsigned long long ULL;
typedef bitset<12> bs;
int n,m;
bs s;
struct Node{
	bs a[12];
	Node(){//构造函数全部清空。
		for(int i=0;i<12;i++) a[i].reset();
	}
	bool operator == (const Node&B)const{//需要重载等于运算符。
		for(int i=0;i<n;i++)if(a[i]!=B.a[i]) return 0;
		return 1;
	}
};
struct myhash{
	ULL operator () (const Node&B)const{//重载哈希函数。
		ULL ret=0;
		for(int i=0;i<n;i++) ret=ret*998244353+B.a[i].to_ullong();
		return ret;
	}
};
unordered_map<Node,int,myhash> M;
queue<Node> Q;
int main(){
	scanf("%d%d",&n,&m),s=bitset<12>((1<<m)-1);//通过取与取出超过 m 的位置。
	int tx=-1,ty=-1;
	Node u,v;
	for(int i=0,c;i<n;i++){
		scanf(" ");
		for(int j=0;j<m;j++) c=getchar(),u.a[i][j]=c=='#',c=='T'&&(tx=i,ty=j);
	}
	M[u]=0,Q.push(u);
	while(!Q.empty()){
		u=Q.front(),Q.pop();
		int d=M[u];
		if(u==Node()) return printf("%d\n",d),0;//垃圾全部被移出，退出搜索。
		//进行四个方向的扩展。
		v=u;
		for(int i=0;i<n;i++) v.a[i]>>=1;
		if(!v.a[tx][ty]&&!M.count(v)) M[v]=d+1,Q.push(v);
		v=u;
		for(int i=0;i<n;i++) v.a[i]=(v.a[i]<<1)&s;
		if(!v.a[tx][ty]&&!M.count(v)) M[v]=d+1,Q.push(v);
		v=u;
		for(int i=0;i<n-1;i++) v.a[i]=v.a[i+1];
		v.a[n-1].reset();//上移清空底行。
		if(!v.a[tx][ty]&&!M.count(v)) M[v]=d+1,Q.push(v);
		v=u;
		for(int i=n-1;i>0;--i) v.a[i]=v.a[i-1];
		v.a[0].reset();//下移清空首行。
		if(!v.a[tx][ty]&&!M.count(v)) M[v]=d+1,Q.push(v);
	}
	if(M.count(Node())) printf("%d\n",M[Node()]);//节点没有被访问，说明无解。
	else puts("-1");
	return 0;
}
```

### 赛后的 `short` 实现版本

```cpp
//the code is from chenjh
#include<cstdio>
#include<cstring>
#include<array>
#include<queue>
#include<unordered_map>
#define V if(!((v[tx]>>ty)&1)&&!M.count(v)) M[v]=d+1,Q.push(v)
using namespace std;
typedef unsigned long long ULL;
typedef unsigned short bs;
typedef array<bs,12> Node;//用 C++ 风格静态数组，可以不重载等于比较运算符。
int n,m;
bs s;
struct myhash{
	ULL operator () (const Node&B)const{
		ULL ret=0;
		for(int i=0;i<n;i++) ret=ret*19260817+B[i];
		return ret;
	}
};
unordered_map<Node,int,myhash> M;
queue<Node> Q;
int main(){
	scanf("%d%d",&n,&m),s=(1<<m)-1;
	int tx=-1,ty=-1;
	Node u,v;
	for(int i=0,c;i<n;i++){
		scanf(" ");
		for(int j=0;j<m;j++) c=getchar(),u[i]|=bs(c=='#')<<j,c=='T'&&(tx=i,ty=j);
	}
	M[u]=0,Q.push(u);
	while(!Q.empty()){
		u=Q.front(),Q.pop();
		int d=M[u];
		if(u==Node()) return printf("%d\n",d),0;
		v=u;
		for(int i=0;i<n;i++) v[i]>>=1;
		V;
		v=u;
		for(int i=0;i<n;i++) v[i]=(v[i]<<1)&s;
		V;
		v=u;
		for(int i=0;i<n-1;i++) v[i]=v[i+1];
		v[n-1]=0;
		V;
		v=u;
		for(int i=n-1;i>0;--i) v[i]=v[i-1];
		v[0]=0;
		V;
	}
	if(M.count(Node())) printf("%d\n",M[Node()]);
	else puts("-1");
	return 0;
}
```

---

### 题解 3：题解：AT_abc427_e [ABC427E] Wind Cleaning

- 作者：ForgetOIDuck（UID 464712）
- 发布时间：2025-11-14 17:19
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/3qhmgoh8

好高妙的复杂度、、、

### 题意

给定一个网格，上面有一个人和一堆垃圾。每次操作可以将所有垃圾向同一个方向平移一格，出图就消失，要求不能碰到人。求使所有垃圾消失的最小操作次数。

### 思路

考虑将移动转化成人的移动。

如何快速判定一个垃圾 $(x,y)$ 是否出图？以从左边界出图为例，假设人的坐标 $(sx,sy)$，移动到的 **最大的 $\pmb{x}$** 记为 $x_{\max}$，若 $x_{\max}-sx\ge x$ 就说明在实际的移动中这个垃圾曾经移动到了边界外。其余边界同理。

于是，我们关心每个垃圾是否出图只需要知道 $x_{\max},x_{\min},y_{\max},y_{\min}$。我们可以先预处理对所有 $x_{\max},x_{\min},y_{\max},y_{\min}$ 情况每个垃圾是否出图。

然后进行一个 bfs，状态 $x,y,x_{\max},x_{\min},y_{\max},y_{\min},d$ 表示当前这个人移动到 $(x,y)$，后四个变量同上，最后一个表示操作次数。直接 bfs 即可。

注意 bfs 时判断走到的新位置是否有垃圾时，需要判断这个垃圾消失了没有。

两个部分时间复杂度都是 $O(n^6)$ 的。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll dx[] = {0, 1, 0, -1};
const ll dy[] = {1, 0, -1, 0};
ll n, m, sx, sy;
bool f[14][14][14][14], v[14][14][14][14][42][42];
char a[102][102];
struct node {
	ll c1, c2, c3, c4, x, y, d;
};
queue<node> q;
int main() {
	cin >> n >> m;
	for (ll i = 1; i <= n; i ++ ) for (ll j = 1; j <= m; j ++ ) {
		cin >> a[i][j];
		if (a[i][j] == 'T') sx = i, sy = j;
	}
	for (ll c1 = 0; c1 <= n; c1 ++ ) for (ll c2 = 0; c2 <= n; c2 ++ ) for (ll c3 = 0; c3 <= m; c3 ++ ) for (ll c4 = 0; c4 <= m; c4 ++ ) {
		f[c1][c2][c3][c4] = 1;
		for (ll i = 1; i <= n; i ++ ) for (ll j = 1; j <= m; j ++ ) if (a[i][j] == '#' && i + c1 <= n && i - c2 >= 1 && j + c3 <= m && j - c4 >= 1) {
			f[c1][c2][c3][c4] = 0;
			break;
		}
	}
  // 预处理每个 xmax,xmin,ymax,ymin 的合法性
	q.push({0, 0, 0, 0, sx, sy, 0});
	v[0][0][0][0][sx + n][sy + m] = 0;
	while (q.size()) {
		node t = q.front(); q.pop();
		ll c1 = t.c1, c2 = t.c2, c3 = t.c3, c4 = t.c4, x = t.x, y = t.y, d = t.d;
		if (f[c1][c2][c3][c4]) return cout << d, 0;
		for (ll k = 0; k < 4; k ++ ) {
			ll nx = x + dx[k], ny = y + dy[k];
			if (nx < -n || nx > 2 * n || ny < -m || ny > 2 * m || (nx >= 1 && nx <= n && ny >= 1 && ny <= m && a[nx][ny] == '#' && nx + c1 <= n && nx - c2 >= 1 && ny + c3 <= m && ny - c4 >= 1)) continue;
			ll nc1 = max(c1, sx - nx), nc2 = max(c2, nx - sx), nc3 = max(c3, sy - ny), nc4 = max(c4, ny - sy);
			if (! v[nc1][nc2][nc3][nc4][nx][ny]) v[nc1][nc2][nc3][nc4][nx][ny] = 1, q.push({nc1, nc2, nc3, nc4, nx, ny, d + 1});
		}
	}
	cout << "-1";
}
```

---

### 题解 4：题解：[ABC427E] Wind Cleaning

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-10-12 11:40
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/q2i4a56p

什么，正解是 BFS？DFS 党忍不住了！

可以写一个暴力 DFS。我们枚举 $4$ 个方向，判断一下能不能移，如果可以就移过去，然后回溯。

但我们有两个问题：

- 如何回溯？
- 左右反复移怎么办？

对于回溯，可以创一个地图记录当时的地图，然后回溯即可。  
但这份地图会在之后的深搜中被覆盖。那么我们整一堆地图 $T_i$ 记录在移动 $i$ 次后的地图状态。这样就不会覆盖了。

对于左右反复移动，我们只要深搜过程中不要走回头路即可。  
但有时是可以走的，比如我向左移后消掉了一个垃圾，再向右移。  
那么我们记录一下此次移动有没有消掉垃圾就可以啦。有消掉就可以往回移。

那就差不多做完了。有一个很常用的剪枝：如果现在移动次数就比答案大了，那就不用移了。

那么加上去就过了。时间复杂度 $O(\text{能过})$，成功用 666 ms 通过了。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int D[4][2] = {{1, 0}, {0, 1}, {0, -1}, {-1, 0}};

int h, w;
char s[20][20], T[80][20][20];
int ans = 1e9;

inline void dfs(int tim, int dist) {
	// tim：移动次数	dist：上一次移动的方向。如果有做出贡献则不限制。
	if (tim == 80) return; 
	int tx = 0, ty = 0;
	int flag = 0;
	for (int i = 1 ; i <= h ; i++)
		for (int j = 1 ; j <= w ; j++) {
			if (s[i][j] == 'T') tx = i, ty = j;
			flag += s[i][j] == '#';
		}
	if (!flag) {
		ans = tim;
		return;
	}
	if (ans <= tim + 1) return;	// 剪枝
	memcpy(T[tim], s, sizeof(T[tim]));
	for (int i = 0 ; i < 4 ; i++) if (i != 3 - dist) {
		int xx = tx + D[3 - i][0], yy = ty + D[3 - i][1];
		if (xx >= 1 && yy >= 1 && xx <= h && yy <= w && T[tim][xx][yy] == '#')
			continue;
		for (int x = 1 ; x <= h ; x++)
			for (int y = 1 ; y <= w ; y++)
				s[x][y] = '.';
		int tot = 0;
		for (int x = 1 ; x <= h ; x++)
			for (int y = 1 ; y <= w ; y++) {
				xx = x + D[i][0], yy = y + D[i][1];
				if (T[tim][x][y] == 'T') s[x][y] = 'T';
				else if (xx && yy && xx <= h && yy <= w && T[tim][x][y] == '#')
					s[xx][yy] = T[tim][x][y], ++tot;
			}
		int dis = -1;
		if (tot == flag) dis = i;	// 如果没有贡献就限制回来
		dfs(tim + 1, dis);
	}
	memcpy(s, T[tim], sizeof(s));
}

int main() {
	cin >> h >> w;
	for (int i = 1 ; i <= h ; i++)
		scanf("%s", s[i] + 1);
	dfs(0, -1);
	if (ans == 1e9) puts("-1");
	else cout << ans << endl;
	return 0;
}
```

---

### 题解 5：题解：AT_abc427_e [ABC427E] Wind Cleaning

- 作者：Hughpig（UID 646208）
- 发布时间：2025-10-25 12:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rw8eifr1

一个神秘的 BFS 做法。因为有些垃圾被消去之后可能所在位置会变成空地，直接搜好像不好处理。考虑在 BFS 的队列里记录当前状态包含的所有垃圾的位置以及步数。

然后每次考虑相邻的四个方向，计算移动后的垃圾的位置，如果没有和高桥君的位置重合了就是合法状态，扔进队列里继续搜。直接写完可能会存在大量重复状态被搜的情况，对重复状态记忆化一下。

复杂度有点神秘我也不会算，但因为 $H,W\le 12$，能过，跑的还挺快的。

::::info[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define up(l,r,i) for(int i=(l);(i)<=(r);++i)
#define pii pair<ll,ll>
#define all(x) x.begin(),x.end()
#define pb emplace_back

ll n,m;
char grid[22][22];

int main()
{
    cin>>n>>m;
    up(1,n,i)up(1,m,j)cin>>grid[i][j];
    pii st;
    vector<pii> init;
    up(1,n,i)up(1,m,j){
        if(grid[i][j]=='T')st={i,j};
        else if(grid[i][j]=='#')init.pb(make_pair(i,j));
    }
    if(init.empty()){
        cout<<0;return 0;
    }
    set<vector<pii>> vis;
    queue<pair<vector<pii>,int>> q;
    q.push({init,0});vis.insert(init);
    while(q.size()){
        auto [tmp,step]=q.front();q.pop();
        if(tmp.empty()){
            cout<<step;
            return 0;
        }
        for(auto [dx,dy]:vector<pii>{{-1,0},{1,0},{0,-1},{0,1}}){
            vector<pii> nxt;
            bool flag=1;
            for(auto [x,y]:tmp){
                int nx=x+dx,ny=y+dy;
                if(grid[nx][ny]=='T'){
                    flag=0;break;
                }
                if(nx>=1&&nx<=n&&ny>=1&&ny<=m){
                    nxt.pb(make_pair(nx,ny));
                }
            }
            if(!flag)continue;
            sort(all(nxt));
            if(!vis.count(nxt)){
                vis.insert(nxt);
                q.push({nxt,step+1});
            }
        }   
    }
    cout<<-1;
	return 0;
}
```
::::

---

### 题解 6：题解：AT_abc427_e [ABC427E] Wind Cleaning

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-10-11 22:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/osbpr677

## AT_abc427_e [ABC427E] 用风清理 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc427_e)

### 题目大意

给出一 $H \times W$ 的字符矩阵，其中 `#` 代表有垃圾，`.` 代表无垃圾，`T` 代表有人。恰有一个地方有人，至少有一个地方有垃圾。

现在可以让所有垃圾向上下左右某个方向都移动一格，移出 $H \times W$ 的范围的垃圾将消失不见，即使再移动回来也不会再出现。

现在要求全过程中，让 `#` 和 `T` 没有任何时候重合，且所有操作完成后 `#` 全部消失的最少操作次数。

$H, W \le 12$。

### 思路及实现

~~这移出范围的操作有点像左移右移运算符。~~

记录现在整个图中的状态，以及状态到状态的变化，考虑 BFS。

我们记录的信息应该是已经执行的上下左右导致的偏移量是多少。我们记录 $dx, dy$，并且原矩阵中的 $(i + dx, i + dy)$，现在就在 $(i, j)$。

故记 `T` 起初在 $(tx, ty)$，只需要查询 $(tx + dx, ty + dy)$ 是否有垃圾即可。

显然，这题我们只关心剩余垃圾的数量。由于垃圾只会从上下左右四个方向每次减少一条边，所以可能存在垃圾的范围将始终是一个原矩阵的子矩阵。如果预处理原矩阵的二维前缀和，则可以 $O(1)$ 判断任何子矩阵是否为空。

现在考虑如何维护这个子矩阵。我们记录 $[lx, rx]$ 和 $[ly, ry]$ 两个闭区间，子矩阵包含原矩阵中所有 $i \in [lx, rx]$ 且 $j \in [ly, ry]$ 的 $(i, j)$。无论这个子矩阵在操作后的新矩阵中位于何部分。

所以，假设现在偏移 $dx, dy$，检查 $(1 + dx, 1 + dy)$ 和 $(H + dx, W + dy)$ 的位置，并且使用这两个位置收缩 $(lx, ly)$ 和 $(rx, ry)$ 两个点。因为如果这两点超出矩形，那无所谓，但是如果在矩形之内，说明矩形内这点外的部分都移出并清出了。操作方式如下：

```cpp
lx = max(lx, 1 + dx);
ly = max(ly, 1 + dy);
rx = min(rx, H + dx);
ry = min(ry, W + dy);
```

然后，问题就基本解决了。采用结构体记录 $dx, dy, lx, rx, ly, ry$，并采用 `map` 记录每个结构体对应的最少操作花费。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
const int dx[4] = {0, 0, -1, 1};
const int dy[4] = {-1, 1, 0, 0};
int H, W, tx, ty;
char mp[15][15];
int sum[15][15];
struct state
{
	int dx, dy, lx, rx, ly, ry;
	const bool operator < (const state & oth) const
	{
		if (dx == oth.dx && dy == oth.dy && lx == oth.lx && rx == oth.rx && ly == oth.ly) return ry < oth.ry; 
		if (dx == oth.dx && dy == oth.dy && lx == oth.lx && rx == oth.rx) return ly < oth.ly;
		if (dx == oth.dx && dy == oth.dy && lx == oth.lx) return rx < oth.rx;
		if (dx == oth.dx && dy == oth.dy) return lx < oth.lx;
		if (dx == oth.dx) return dy < oth.dy; 
		return dx < oth.dx;
	}
};
queue<state> q;
map<state, int> d;
int main()
{
	scanf("%d%d", &H, &W);
	for (int i = 1; i <= H; i++)
		for (int j = 1; j <= W; j++)
		{
			scanf("\n%c", &mp[i][j]);
			sum[i][j] = sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1] + (mp[i][j] == '#' ? 1 : 0);
			if (mp[i][j] == 'T') tx = i, ty = j;
		}
	state st = {0, 0, 1, H, 1, W};
	q.push(st);
	d[st] = 0;
    while (!q.empty())
	{
		state now = q.front(); q.pop();
		if (sum[now.rx][now.ry] - sum[now.lx - 1][now.ry] - sum[now.rx][now.ly - 1] + sum[now.lx - 1][now.ly - 1] == 0)
		{
			printf("%d\n", d[now]);
			return 0;
		}
		for (int i = 0; i < 4; i++)
		{
			int nx = now.dx + dx[i], ny = now.dy + dy[i], nlx = now.lx, nrx = now.rx, nly = now.ly, nry = now.ry;
			if (nx < -H - 1 || nx > H + 1 || ny < -W - 1 || ny > W + 1) continue;
			nlx = max(nlx, 1 + nx);
			nly = max(nly, 1 + ny);
			nrx = min(nrx, H + nx);
			nry = min(nry, W + ny);
			int ntx = tx + nx, nty = ty + ny;
			if (nlx <= ntx && ntx <= nrx && nly <= nty && nty <= nry && mp[ntx][nty] == '#') continue;
			state ns = {nx, ny, nlx, nrx, nly, nry};
			if (d.find(ns) == d.end())
			{
				q.push(ns);
				d[ns] = d[now] + 1;
			}
		}
    }
    printf("-1\n");
    return 0;
}
```

---

### 题解 7：题解：AT_abc427_e [ABC427E] Wind Cleaning

- 作者：lzdll（UID 925129）
- 发布时间：2026-01-07 23:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8m00vy4o

前情提要：时间复杂度 $\mathcal O(H^3W^3)$。

个人认为这道题比较练码力，细节也比较多。很适合我这种半退役选手保持手感。

## 做法

首先注意到数据范围很小，并且求最小步数，考虑 bfs。

然后我们考虑如何设计状态。不难发现，没有被移出过边界的部分一定是一个矩形，所以我们记 $dp_{lx,rx,ly,ry,x,y}$ 表示**地图右下角坐标被吹到** $(x,y)$，垃圾矩形为**原图中**的 $(lx,ly)$ 到 $(rx,ry)$ 这一段。这里一定要明确状态定义，否则就会像我一样调好久。

现在考虑状态如何转移。随着右下角的移动，更新 $lx,ly,rx,ry$ 即可，已经移除的不会回来，所以有：

+ $lx=\max(lx,n-x+1)$
+ $ly=\max(ly,m-y+1)$
+ $rx=\min(rx,2n-x)$
+ $ry=\min(ry,2m-y)$

大家可以自行尝试推导。

---

然后垃圾不能和人重合。注意此时只考虑未移除的垃圾。然后注意人一直是不动的，但在总矩形中的相对位置会动，此时需要把偏移量减回去。

---
状态数是 $\mathcal O(H^3W^3)$ 级别的，转移 $\mathcal O(1)$。所以总复杂度 $\mathcal O(H^3W^3)$。
## 代码

[提交记录](https://atcoder.jp/contests/abc427/submissions/72288946)，里面有一些我自己对拍的大样例。

其实使用 `set` 维护比我的做法好写很多，但是多一只 $\log$。赛时肯定是用 `set` 更优一些。

---

### 题解 8：题解：AT_abc427_e [ABC427E] Wind Cleaning

- 作者：yangzichen1203（UID 735509）
- 发布时间：2025-10-30 15:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5frfuvjk

# Solution

感觉有点诈骗，因为 $2\le H,W \le12$，直接爆搜就能过。对于每一个状态，我们开一个结构体存储，每次用 hash 来记录答案。

# Code

```cpp
#include<bits/stdc++.h>
#define For(i,j,k) for(auto i=j;i<=k;i++)
#define dFor(i,j,k) for(auto i=j;i>=k;i--)
using namespace std;
#define MAXN 12
#define P 32767
int n,m,x,y;
struct Node{
	int a[MAXN];
	void clear(){
		For(i,0,n-1){
			a[i]=0;
		}
	}
	void print(){
		For(i,0,n-1){
			For(j,0,m-1){
				if(a[i]&(1<<j)){
					cout<<1;
				}else{
					cout<<0;
				}
			}
			cout<<endl;
		}
	}
	bool check(){
		bool b=a[x]&(1<<y);
		return !b;
	}
	long long hash(){
		long long ans=0;
		For(i,0,n-1){
			ans=ans*P+a[i];
		}
		return ans;
	}
}s;
map<long long,int> mp;
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	For(i,0,n-1){
		For(j,0,m-1){
			char c;
			cin>>c;
			if(c=='T'){
				x=i;y=j;
			}else if(c=='#'){
				s.a[i]|=(1<<j);
			}
		}
	}
	queue<Node> q;
	q.push(s);
	mp[s.hash()]=0;
	while(!q.empty()){
		Node u=q.front();
//		u.print();
		q.pop();
		if(u.hash()==0){
			cout<<mp[u.hash()]<<endl;
			return 0;
		}
		//Up
		Node v;
		v.clear();
		For(i,0,n-2){
			v.a[i]=u.a[i+1];
		}
		if(mp.find(v.hash())==mp.end()&&v.check()){
			mp[v.hash()]=mp[u.hash()]+1;
			q.push(v);
		}
		//Down
		v.clear();
		For(i,1,n-1){
			v.a[i]=u.a[i-1];
		}
		if(mp.find(v.hash())==mp.end()&&v.check()){
			mp[v.hash()]=mp[u.hash()]+1;
			q.push(v);
		}
		//Left
		v.clear();
		For(i,0,n-1){
			v.a[i]=(u.a[i]<<1)&((1<<m)-1);
		}
		if(mp.find(v.hash())==mp.end()&&v.check()){
			mp[v.hash()]=mp[u.hash()]+1;
			q.push(v);
		}
		//Right
		v.clear();
		For(i,0,n-1){
			v.a[i]=u.a[i]>>1;
		}
		if(mp.find(v.hash())==mp.end()&&v.check()){
			mp[v.hash()]=mp[u.hash()]+1;
			q.push(v);
		}
	}
	cout<<-1<<endl;
	return 0;
}
```

---

### 题解 9：题解：AT_abc427_e [ABC427E] Wind Cleaning

- 作者：Folk（UID 1222554）
- 发布时间：2025-10-24 07:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3gb9dwcg

呃，这也太暴力了。
## Solution
考虑一个暴力。

我们维护目前操作了多少次，以及所有垃圾的位置。

然后每次枚举一个方向，直接移动所有的垃圾，移出去就不管了，如果某个垃圾移动到了高桥的位置也不合法。

然后考虑我们可以用 set 维护每个位置。

由于这是 bfs 的过程，所以我们如果第二次遇到这种状态那就直接返回即可。

考虑这个复杂度，严谨我也不大会证，但是感性理解的话，你每一次会删掉一整行或者一整列，所以复杂度是对的。

具体的话把 set 哈希了就行。

## Code
```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = unsigned long long;

const int N = 15, inf = 0x3f3f3f3f, B = 91;

int n, m, x, y;
char a[N][N];
unordered_set<ll> vis;
int fx[] = { 0, 0, 1, -1 };
int fy[] = { 1, -1, 0, 0 };

ll get(set<pair<int, int>> q)
{
    ll ans = 0;
    for (auto v : q) {
        ans = ans * B + v.first;
        ans = ans * B + v.second;
    }
    return ans;
}

int bfs(set<pair<int, int>> Q)
{
    queue<pair<set<pair<int, int>>, int>> q;
    q.push({Q, 0});
    vis.insert(get(Q));
    while (q.size()) {
        auto z = q.front().first; int d = q.front().second;
        q.pop();
        if (z.empty()) return d;
        for (int i = 0; i < 4; i++) {
            set<pair<int, int>> o;
            bool ok = 1;
            for (auto v : z) {
                int dx = v.first + fx[i], dy = v.second + fy[i];
                if (dx < 1 || dx > n || dy < 1 || dy > m) continue;
                if (dx == x && dy == y) {
                    ok = 0;
                    break;
                }
                o.insert({dx, dy});
            }
            if (ok) {
                ll H = get(o);
                if (vis.find(H) != vis.end()) continue;
                vis.insert(H);
                q.push({o, d + 1});
            }
        }
    }
    return -1;
}

int main()
{
    cin.tie(0)->ios::sync_with_stdio(false);
    cin >> n >> m;
    set<pair<int, int>> q;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= m; j++) {
            cin >> a[i][j];
            if (a[i][j] == 'T') x = i, y = j;
            if (a[i][j] == '#') q.insert({i, j});
        }
    cout << bfs(q);
    return 0;
}
```

---

### 题解 10：题解：AT_abc427_e [ABC427E] Wind Cleaning

- 作者：abensyl（UID 641163）
- 发布时间：2025-10-17 07:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n1g5pduu

观察到 $H$ 和 $W$ 的范围不大，可以考虑广度优先搜索算法。

每个垃圾到四条边的距离是确定的。那么，对于一个垃圾来说，那么如果向这个方向移动的距离大于它到这条边的距离，它就被清除了，所以我们只要考虑向某个方向移动距离的最大值即可。

很容易设计出 bfs 方案，包含六个参数，分别为向四个方向移动的最大距离和当前移动了多少，可以发现情况一共 $O(H^3W^3)$ 种，记忆化一下就可以通过了。注意，垃圾不能移动到人的身上。

在这里我的代码写的不好，判垃圾时写成了 $O(H^4W^4)$，但依然可以通过并且跑得飞快。

[代码 + AC 记录。](https://atcoder.jp/contests/abc427/submissions/70187710)

---

### 题解 11：题解：AT_abc427_e [ABC427E] Wind Cleaning

- 作者：nAuX1y（UID 1041338）
- 发布时间：2025-10-20 10:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9ecygqc0

宝宝搜索题。

## Solution

我们看到数据范围 $1\le H,W \le 12$，然后就可以直接大力广搜。

我们直接存下每一个垃圾的位置，然后直接对于一个垃圾的状态修改，然后每次我们将垃圾的位置存下来然后排个序，就可以直接扔进 set 里面，就变成了一个记忆化广搜。

复杂度是 $O(H^3W^3\log_2(HW))$，跑得飞快，最慢只要 18ms。

## Code

```cpp
#include <algorithm>
#include <cstring>
#include <iostream>
#include <map>
#include <numeric>
#include <queue>
#include <set>

#define all(x) (x).begin(), (x).end()
#define rep(i, a, b) for (int i = (a); i <= (b); i++)
#define dwn(i, a, b) for (int i = (a); i >= (b); i--)
#define judge(x) puts((x) ? "Yes" : "No")
#define out(x) println("{}", x)
#define mem memset
#define debug(x) cerr << #x << ": " << (x) << '\n'
#define HKE ios::sync_with_stdio(0), cin.tie(0), cout.tie(0)
#define vec vector
#define bsc basic_string

using namespace std;
using LL = long long;
using pii = pair<int, int>;

const int kMaxN = 2e5 + 1, kD[4][2] = {{-1, 0}, {0, -1}, {1, 0}, {0, 1}};

int _ = 1, n, m;
string s[kMaxN];

int main() {
  HKE;
  cin >> n >> m;
  for (int i = 0; i < n; i++) {
    cin >> s[i];
  }
  int tx = -1, ty = -1;
  vec<pii> tra;
  for (int i = 0; i < n; i++) {
    for (int j = 0; j < m; j++) {
      if (s[i][j] == 'T') {
        tx = i;
        ty = j;
      } else if (s[i][j] == '#') {
        tra.push_back({i, j});
      }
    }
  }
  queue<pair<vec<pii>, int>> q;
  set<vec<pii>> vis;
  q.push({tra, 0});
  vis.insert(tra);
  int ans = -1;
  while (!q.empty()) {
    auto [x, d] = q.front();
    q.pop();
    if (x.empty()) {
      ans = d;
      break;
    }
    for (int i = 0; i < 4; i++) {
      vec<pii> nxt;
      bool vid = 1;
      for (auto [x, y] : x) {
        int nx = x + kD[i][0], ny = y + kD[i][1];
        if (nx < 0 || nx >= n || ny < 0 || ny >= m) {
          continue;
        }
        if (nx == tx && ny == ty) {
          vid = 0;
          break;
        }
        nxt.push_back({nx, ny});
      }
      if (!vid) {
        continue;
      }
      sort(nxt.begin(), nxt.end());
      if (vis.find(nxt) == vis.end()) {
        vis.insert(nxt);
        q.push({nxt, d + 1});
      }
    }
  }
  cout << ans << endl;
  return 0;
}
```

---

