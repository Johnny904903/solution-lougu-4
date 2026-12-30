# AT_indeednow_2015_quala_4 パズル

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_indeednow_2015_quala_4

## 题目描述

你得到了一个如下所示的纵向 $H$ 格、横向 $W$ 格的滑块拼图棋盘（见图1）。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_indeednow_2015_quala_4/27c449b69b0c35720b6d1bee41096f7623a661f9.png)  
图1. 滑块拼图棋盘

每个格子上都标有互不相同的 $1$ 到 $H \times W-1$ 的编号，另外有一个格子为空格。

在这个滑块拼图中，允许你将空格与其上下左右相邻的格子交换。若所选方向上没有格子，则无法交换。

你可以任意次进行上述交换操作，目标是将棋盘变为完成状态。完成状态指的是：从左上角开始按顺序编号，右下角为空格的状态（见图2）。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_indeednow_2015_quala_4/0618fe48636154c76d651eb5484bdec3557384e5.png)  
图2. 完成棋盘

具体来说，完成棋盘满足以下条件：

- 编号为 $i\ (1 \leq i \leq H \times W-1)$ 的格子在 $(1+[(i-1) \div W], 1+(i-1)\%W)$ 处；
- 空格在 $(H, W)$ 处。

这里，$[a \div b]$ 表示将 $a$ 除以 $b$ 后向下取整的结果，$a\%b$ 表示 $a$ 除以 $b$ 的余数。

已知最小操作次数不会超过 $24$，请输出解开该拼图所需的最小操作次数。

## 输入格式

输入通过标准输入给出，格式如下：

> $H$ $W$ $c_{1,1}$ $c_{1,2}$ … $c_{1,W}$  
> $c_{2,1}$ $c_{2,2}$ … $c_{2,W}$  
> …  
> $c_{H,1}$ $c_{H,2}$ … $c_{H,W}$

- 第 $1$ 行给出棋盘的纵向长度 $H\ (2 \leq H \leq 6)$ 和横向长度 $W\ (2 \leq W \leq 6)$，以空格分隔。
- 接下来 $H$ 行，每行 $W$ 个整数，表示滑块拼图的棋盘信息。第 $i$ 行的 $c_{i,1}, c_{i,2}, ..., c_{i,W}$ 依次表示第 $i$ 行第 $1$ 列到第 $W$ 列的格子上的数字。若 $c_{i,j}=0$，表示该格为空格。
- 棋盘上恰好出现 $1$ 到 $H \times W-1$ 的整数各一次，以及一个空格（$0$）。
- 保证解开拼图的最小操作次数不超过 $24$。

## 输出格式

输出一行，表示解开拼图所需的最小操作次数。不要忘记输出末尾的换行符。

## 样例

### 样例输入 #1

```text
3 3
1 0 2
4 5 3
7 8 6
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
3 5
6 1 2 8 5
7 0 4 3 10
11 12 13 9 14
```

### 样例输出 #2

```text
12
```

### 样例输入 #3

```text
2 2
1 2
3 0
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
4 4
1 2 3 4
5 6 7 8
9 10 11 12
13 14 15 0
```

### 样例输出 #4

```text
0
```

### 样例输入 #5

```text
6 6
1 2 3 4 5 6
14 15 10 16 11 12
8 9 19 17 0 18
7 13 20 22 23 24
25 26 21 28 29 30
31 32 27 33 34 35
```

### 样例输出 #5

```text
24
```

## 提示

### 样例解释 1

初始时，空格在 $(1,2)$。将空格依次向「右→下→下」移动即可完成拼图，此时操作次数最少。

### 样例解释 4

也有可能棋盘一开始就是完成状态。

### 样例解释 5

这是需要输出最大操作次数的情况。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_indeednow_2015_quala_4 パズル

- 作者：zzhbpyy（UID 785964）
- 发布时间：2024-08-13 21:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/q1dpi6bk

### [传送门](https://atcoder.jp/contests/indeednow-quala/tasks/indeednow_2015_quala_4)

A* 板子题，也是 [P1379](https://www.luogu.com.cn/problem/P1379) 的经验。不知道 A* 的同学可以看这里：[A* - OI Wiki](https://oi-wiki.org/search/astar/)。

此题以现在状态和终态不同的格数作为估价函数，我们将估价函数与走都这一状态花的步数相加塞入小根堆中，每次取出最小的枚举即可。

## 完整代码

```c++
#include<bits/stdc++.h>
using namespace std;
struct Node{
	int a[8][8];
}t;
int n,m,ans[8][8],di[4][2]={{0,1},{0,-1},{1,0},{-1,0}};
map<Node,int>mp;
map<Node,bool>vis;
inline bool operator<(Node a,Node b){
	for(int i=1;i<=n;i++)
		for(int j=1;j<=m;j++){
			if(a.a[i][j]!=b.a[i][j])return a.a[i][j]<b.a[i][j];
		}
	return false;
}
inline int gujia(Node a){
	int res=0;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++)
			res+=(a.a[i][j]!=ans[i][j]);
	}
	return res;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(nullptr);
	cin>>n>>m;int ooo=0;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++)cin>>t.a[i][j],ans[i][j]=++ooo;
	}
	ans[n][m]=0;//构造终态
	priority_queue<pair<int,Node>,vector<pair<int,Node>>,greater<pair<int,Node>>>q;
	q.push({0,t});
	while(!q.empty()){
		auto g=q.top().second;q.pop();
		int gg=gujia(g);
		if(!gg)cout<<mp[g]<<'\n',exit(0);
		int _=0,__=0;
		for(int i=1;i<=n;i++)
			for(int j=1;j<=m;j++)if(g.a[i][j]==0){_=i,__=j;goto UU;}//找到0的位置
		UU:;
		for(int i=0;i<=3;i++){
			int s=_+di[i][0],t=__+di[i][1];//枚举向每个方向交换
			if(s<=0||s>n||t>m||t<=0)continue;
			auto h=g;
			swap(h.a[_][__],h.a[s][t]);
			if(mp[h]&&mp[g]+1>mp[h])continue;//若有更少步数到达这一状态的方法则不塞入堆中
			mp[h]=mp[g]+1;
			q.push({gujia(h)+mp[h],h});
		}
	}
}
```

---

### 题解 2：题解：AT_indeednow_2015_quala_4 パズル

- 作者：Aaron530（UID 677489）
- 发布时间：2026-02-24 11:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ohxjdu87

看了下，题解中已经有 ID 和 A* 了，那怎么能没有 IDA* 呢。所以本题解就是来讲解 IDA* 的。

其实读完题后应该可以发现，本题就是八数码难题的加强版，如果不知道八数码难题的解法的话，可以先解决 [这道题（P1379）](https://www.luogu.com.cn/problem/P1379)，然后再来看本题。

本题中已经将八数码难题的第一步转化直接说出来了，就是将移动格子转化为移动空格，这样可以极大的简化我们的处理难度。

既然是 IDA* 那就必须要考虑估价函数怎么定义了。

假设我们的棋盘中只有一个格子，其余全部都是空格，那么我们把这个格子移动到目标位置的最少操作步数很明显就是两个位置的曼哈顿距离。由此推广，我们把估价函数定义为当前棋盘中，每个格子到目标位置的曼哈顿距离之和。**注意，空格的曼哈顿距离是不需要计算的**。因为当其他格子都归位之后，空格也就自然地归位了。如果计算了空格的曼哈顿距离，就会导致估价函数值偏大，可能导致错过最优解，最后 WA 掉。

为了方便估价函数的计算，我们可以首先预处理出每个格子的目标位置，这样我们后面就可以直接查询而不用再次计算了，也能简化我们的代码。

---
下面就是代码了。
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N=10;
const int M=105;
int n,m;
int sx,sy;//空格的初始位置
int mp[N][N],backup[N][N];//初始状态和备份
struct node
{
    int x,y;
}goal[M];
int d[4][2]={{-1,0},{1,0},{0,-1},{0,1}};//空格周围的四个格子
int h()//估价函数
{
    int sum=0;
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            int num=mp[i][j];
            if(num==0)//跳过空格的计算（其他数字归位后，空格自然归位，否则重复计算）
                continue;
            sum+=(abs(i-goal[num].x)+abs(j-goal[num].y));//累加曼哈顿距离
        }
    }
    return sum;
}
bool IDA(int x,int y,int depth,int max_depth)//(x,y)表示当前空格的位置，depth表示当前搜索的深度，max_depth表示最大的可接受的深度
{
    if(depth+h()>max_depth)//在最好的情况下也不能在规定步数内完成归位，则返回无解
        return false;
    if(h()==0)//归位完成，返回有解
        return true;
    for(int i=0;i<4;i++)//遍历空格周围的四个格子，并将空格和周围格子交换
    {
        int tx=x+d[i][0];
        int ty=y+d[i][1];
        if(tx<1 || tx>n || ty<1 || ty>m)//超出边界跳过
            continue;
        swap(mp[x][y],mp[tx][ty]);
        if(IDA(tx,ty,depth+1,max_depth))
            return true;
        swap(mp[x][y],mp[tx][ty]);//当前交换没能找到解，要恢复状态进行下一次搜索
    }
    return false;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);cout.tie(0);
    cin>>n>>m;
    //记录每个格子的最终位置，便于估价函数计算
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            int num=(i-1)*m+j;
            goal[num]={i,j};
        }
    }
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            cin>>mp[i][j];
            if(mp[i][j]==0)//记录空格的初始位置
                sx=i,sy=j;
            backup[i][j]=mp[i][j];//备份
        }
    }
    int depth=0;//初始深度设为0，保证初始状态就是最终状态的情况被正确处理
    while(!IDA(sx,sy,0,depth))//迭代加深
    {
        memcpy(mp,backup,sizeof mp);//恢复为初始状态
        depth++;
    }
    cout<<depth<<endl;
    return 0;
}
```

---
**关于代码的一个需要特别注意的地方**

- IDA* 中 `if(IDA(tx,ty,depth+1,max_depth))return true;` 这段代码一定不能写成 `return IDA(tx,ty,depth+1,max_depth);`，虽然看上去好像是等价的，但实际上，这么写了之后，会导致后面的 `swap(mp[x][y],mp[tx][ty]);` 无法执行，也就无法恢复状态了。这样的话，当 if 判断的值为 false 时，就无法恢复成之前的状态了，会陷入无限递归（别问我怎么知道的）。

---

### 题解 3：AT_indeednow_2015_quala_4 パズル 题解

- 作者：_Radon_（UID 930325）
- 发布时间：2024-12-23 21:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i9g0hx01

迭代加深搜索板题。目标矩阵需要根据输入预处理，首先定义期望步数为与目标不同点的数量，然后每次当前步数加期望步数超过最大步骤的直接剪枝，注意每次需要回溯恢复现场。每次到达最大步数时，期望步数为零时为完成，直接返回即可，注意答案要加换行。


```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m;
int to[10][10];
int a[10][10];
int dx[] = {0,1,-1,0};
int dy[] = {1,0,0,-1};
int ans;
int flag;
int sx,sy;
void init(){
    int cnt = 0;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(i == n && j == m) to[i][j] = 0;
            else to[i][j] = ++ cnt;
        }
    }
}
int value(){
    int val = 0;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            if(a[i][j] != to[i][j]) val ++;
        }
    }
    return val;
}
void dfs(int x,int y,int exstep,int step){
    if(step == ans){
        if(!exstep) flag = 1;
        return ; 
    }
    for(int i=0;i<4;i++){
        int nx = x + dx[i];
        int ny = y + dy[i];
        if(nx < 1 || ny < 1 || nx > n || ny > m) continue;
        swap(a[nx][ny],a[x][y]);
        int now = value();
        if(now + step <= ans){
            dfs(nx,ny,now,step+1);
            if(flag) return ;
        }
        swap(a[nx][ny],a[x][y]);
    }
}
int main(){
    cin >> n >> m;
    init();
    for(int i=1;i<=n;i++){
        for(int j=1;j<=m;j++){
            cin >> a[i][j];
            if(!a[i][j]){
                sx = i;
                sy = j;
            }
        }
    }
    while(1){
        dfs(sx,sy,value(),0);
        if(flag){
            cout << ans;
            return 0;
        }
        ans ++;
    }
    return 0;
}
```

---

