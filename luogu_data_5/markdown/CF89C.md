# CF89C Chip Play

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF89C

## 题目描述

有一个大小为 $n×m$ 的网格，格子上有若干个筹码。

每个筹码上都有一个箭头，指向上、下、左或右。

玩家可以选择一个筹码并开始行动。

以下是一次行动顺序：

1. 所选筹码被标记为当前筹码。

2. 检查当前筹码的箭头指向方向的同一行（或同一列）的筹码。如果至少有一个，则将最近的筹码标记为新的当前筹码。

3. 将先前的当前筹码从网格中移除。

4. 重复此过程。如果未找到新筹码，则将当前筹码从网格中移出，玩家的移动结束。

在移动结束后，玩家会获得分数，分数等于移除筹码的数量。

求一次行动之后可以获得的最大分数，以及获得该分数的初始筹码选择方案数。

## 输入格式

第一行包含两个整数 $n,m$ $(1\le n,1\le m,n×m\le 5000)$。

接下来 $n$ 行，每行包含 $m$ 个字符以描述网格。若字符为`.`，则表示这个格子为空。若字符为`LRUD`之一，则表示这个格子上有一个筹码，并且筹码上的箭头分别指向左、右、上或下。

## 输出格式

输出一行两个数字，分别表示一次行动之后可以获得的最大分数，以及获得该分数的方案数。

## 样例

### 样例输入 #1

```text
4 4
DRLD
U.UL
.UUR
RDDL
```

### 样例输出 #1

```text
10 1
```

### 样例输入 #2

```text
3 5
.D...
RRRLL
.U...
```

### 样例输出 #2

```text
6 2
```

## 提示

在第一个样例中，选择位于 $(3,3)$ 的初始筹码，即可获得最大分数，如图所示。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/CF89C/564cfdc234dcf38266b456e2e5fec700d68e459e.png)

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：【题解】CF89C Chip Play

- 作者：7KByte（UID 119261）
- 发布时间：2021-04-27 15:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ih80t6dy

首先 $n\times m \le 5000$，可以知道是个 $O(n^2m^2)$ 可过的题。

估计一下，如果我们枚举起点，然后再对整张棋盘模拟一下，可以得到一个复杂度为 $O(n^2m^2)$ 的算法。

关键在于如何快速模拟这个移动和删除的过程。

不难发现移动就是求前驱和后继，使用双向链表可以快速维护删除，查询和恢复操作。

因为我们的恢复操作是在$\rm DFS$回溯的时候进行，所以这样做是正确的。

注意链表不仅要维护每一行，还要维护每一列。

```cpp
#include<bits/stdc++.h>
#define rep(i,a,b) for(int i=a;i<=b;i++)
#define pre(i,a,b) for(int i=a;i>=b;i--)
#define N 5005
using namespace std;
int n,m;
char s[N][N];
vector<int>up[N],dn[N],lt[N],rt[N];
//int up[N][N],dn[N][N],lt[N][N],rt[N][N];
void del(int x,int y){
	dn[up[x][y]][y]=dn[x][y];
	up[dn[x][y]][y]=up[x][y];
	rt[x][lt[x][y]]=rt[x][y];
	lt[x][rt[x][y]]=lt[x][y];
}
void ins(int x,int y){
	dn[up[x][y]][y]=x;
	up[dn[x][y]][y]=x;
	rt[x][lt[x][y]]=y;
	lt[x][rt[x][y]]=y;
}
int dfs(int x,int y){
	int ans=1;
	if(s[x][y]=='U'){
		int cur=up[x][y];
		if(cur)del(x,y),ans+=dfs(cur,y),ins(x,y);
	}
	else if(s[x][y]=='D'){
		int cur=dn[x][y];
		if(cur!=n+1)del(x,y),ans+=dfs(cur,y),ins(x,y);
	}
	else if(s[x][y]=='L'){
		int cur=lt[x][y];
		if(cur)del(x,y),ans+=dfs(x,cur),ins(x,y);
	}
	else if(s[x][y]=='R'){
		int cur=rt[x][y];
		if(cur!=m+1)del(x,y),ans+=dfs(x,cur),ins(x,y);
	}
	return ans;
}
int main(){
	scanf("%d%d",&n,&m);
	rep(i,1,n)scanf("%s",s[i]+1);
	rep(i,0,n+1)up[i].resize(m+3),dn[i].resize(m+3),lt[i].resize(m+3),rt[i].resize(m+3);
	rep(i,1,n){
		int pre=0;
		rep(j,1,m)if(s[i][j]!='.')rt[i][pre]=j,lt[i][j]=pre,pre=j;
		rt[i][pre]=m+1;lt[i][m+1]=pre;
	}
	rep(j,1,m){
		int pre=0;
		rep(i,1,n)if(s[i][j]!='.')dn[pre][j]=i,up[i][j]=pre,pre=i;
		dn[pre][j]=n+1;up[n+1][j]=pre;
	}
	int ans=0,mx=0;
	rep(i,1,n)rep(j,1,m)if(s[i][j]!='.'){
		int cur=dfs(i,j);
		if(cur>mx)mx=cur,ans=1;
		else if(cur==mx)ans++;
	}
	printf("%d %d\n",mx,ans);
	return 0;
}
```

---

