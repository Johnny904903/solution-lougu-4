# AT_abc446_e [ABC446E] Multiple-Free Sequences

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 广度优先搜索 BFS, 记忆化搜索, 图论建模, 扩展欧几里德算法
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc446_e

## 题目描述

在所有满足 $0 \leq x, y \leq M-1$ 的整数对 $(x, y)$ 中，有多少对使得通过如下递推式定义的无限序列 $(s_1, s_2, \dots)$ 不包含 $M$ 的倍数？

- $s_1 = x$
- $s_2 = y$
- $s_n = A s_{n-1} + B s_{n-2}$（$n \geq 3$）

## 输入格式

输入从标准输入读入，格式如下：

> $M$ $A$ $B$

## 输出格式

输出一行，表示满足条件的整数对数量。

## 样例

### 样例输入 #1

```text
4 1 2
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
446 1 1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
1000 784 385
```

### 样例输出 #3

```text
995373
```

## 提示

### 样例解释 1

满足题中条件的整数对为 $(x,y) = (1,1), (1,3), (2,1), (2,2), (2,3), (3,1), (3,3)$，共计七对。

例如，当 $(x,y) = (2,1)$ 时，对应的序列为 $(2,1,5,7,17,31,65,127,\dots)$。该序列中不包含 $4$ 的倍数。因此，$(x,y) = (2,1)$ 满足题目条件。

另一方面，当 $(x,y) = (3,2)$ 时，对应的序列为 $(3,2,8,12,28,52,108,212,\dots)$。该序列的第三项是 $8$，是 $4$ 的倍数。因此，$(x,y) = (3,2)$ 不满足题目条件。

### 样例解释 2

没有整数对满足题中条件。

### 数据范围

- $2 \leq M \leq 1000$
- $0 \leq A, B \leq M-1$
- 输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：ABC 446 E 题解

- 作者：#SUSPENDED#（UID 1124371）
- 发布时间：2026-02-22 12:22
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/oerx9es2

## 前言
这是我 OI 生涯里第一次场切 E 题和切 ABCDE 五道题，还是第一次场切绿。非常开心，因此五年级蒟蒻又来写题解了。

## 题目大意

这道题要求我们找出所有满足条件的初始对 $(x,y)$，使得由递推关系生成的序列中永远不会出现 $m$ 的倍数。

条件要求很容易理解，不总结了。

## 解题思路
由于我们只关心序列中的数是否为 $0$，且递推是在模 $m$ 意义下进行的，所以我们可以直接在模 $m$ 的剩余系中解决问题。

这里我们定义状态 $(x,y)$ 表示当前序列的最后两项。那么下一个状态就是 $(y,(a \cdot y+b \cdot x) \bmod m)$。这样我们就得到了一个状态转移图，图中每个节点代表一个有序对 $(x,y)$。

## 细节注意
这里有几个细节要注意一下：

- 由于 $x,y$ 的取值范围都是 $0 \sim m-1$，所以总共有 $m^2$ 个可能的状态。
- 如果 $x=0$ 或 $y=0$，就说明序列中已经出现了 $0$，这些状态是不合法的。
- 我们从任意一个状态出发，最终一定会进入一个环（因为状态有限）。环上的状态都是可以无限循环的，而环外的状态则会通过若干步进入环。

## 目标
我们的目标是找出所有永远不会到达 $0$ 状态的初始对 $(x,y)$。

## 代码具体流程

先初始化 $vis_{i,j}$，其中包含了 $3$ 个状态：

- `-1`：还没有访问过。
- `0`：这个状态最终会到达 $0$。
- `1`：这个状态永远不会到达 $0$。

接着对于每个可能的初始状态 $(i,j)$（$1 \le i,j \le m-1$，因为 $x=0$ 或 $y=0$ 直接不合法）：

- 如果已经访问过，跳过。
- 否则沿着转移走，这里可以运用栈记录路径
- 如果遇到环：说明进入了循环，环上的所有状态都不会到达 $0$，因此将它们标记为 $0$。
- 如果遇到已经标记的状态：根据标记回溯路径上的所有状态。

## AC 代码
具体比较重要的我在代码中写了注释。
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1010,M=1e6+10;
int m,a,b;
int vis[N][N],t[N][N];
struct Node{
    int x,y;
}stk[M];
int top,ans;
signed main()
{
    cin>>m>>a>>b;
    //初始状态
    memset(vis,-1,sizeof(vis));
    //x=0或y=0的状态直接标记为会到0
    for(int i=0;i<m;i++) vis[i][0]=1;
    for(int i=1;i<m;i++)
    {
        for(int j=1;j<m;j++)
        {
        	//访问过的就不需要再看了
            if(vis[i][j]!=-1) continue;
            top=0;
            int x=i,y=j;
            //沿着转移走，直到遇到访问过的状态
            while(vis[x][y]==-1)
            {
                stk[++top]={x,y};
                t[x][y]=1;
                int ny=(a*y+b*x)%m;
                x=y,y=ny;
                //检测到环
                if(t[x][y])
                {
                    for(int k=1;k<=top;k++) vis[stk[k].x][stk[k].y]=0;
                    vis[x][y]=0;
                    break;
                }
            }
            //遇到了已经标记过的状态
            if(!t[x][y]&&vis[x][y]!=-1)
            {
                int res=vis[x][y];
                for(int k=1;k<=top;k++) vis[stk[k].x][stk[k].y]=res;
            }
            //清除临时标记
            for(int k=1;k<=top;k++) t[stk[k].x][stk[k].y]=0;
            t[x][y]=0;
        }
    }
    //统计答案
    for(int i=1;i<m;i++)
	{
        for(int j=1;j<m;j++)
		{
            if(vis[i][j]==0) ans++;
        }
    }
    cout<<ans;
    return 0;
}
```
[AC 记录](https://atcoder.jp/contests/abc446/submissions/73510233)

---

### 题解 2：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-02-22 12:22
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/nv2ampuo

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/nv2ampuo`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

看到 $2 \leq M \leq 1000$，很容易猜测时间复杂度为 $O(M^2)$。

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/nv2ampuo`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

~~然后发现猜完后还是没有思路。那就先忘记刚才的猜测。~~

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/nv2ampuo`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

显然，$s_i$ 是可以对 $M$ 取模的。所以判断无限循环的方法就是找到一个 $k$，满足 $k \ge 2$ 且 $s_{k-1}$ 以及 $s_k$ 取模后这对数之前出现过。那么最坏 $M^2$ 次一定会重复。对于每对数判断一次后，总时间复杂度是 $O(M^4)$。

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/nv2ampuo`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

考虑优化。假如知道 $s_{k-1},s_k$ 继续递推下去是无穷序列，那就不用继续往后递推了。所以可以记忆化，把时间复杂度降至 $O(M^2)$。

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/nv2ampuo`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

:::info[代码]
```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned ll
#define pii pair<int,int>
#define pli pair<ll,int>
#define pil pair<int,ll>
#define pll pair<ll,ll>
#define fi first
#define se second
#define gtc getchar
#define ptc putchar
using namespace std;
const int N=1005;
int m,a,b;
int ans;
bool f[N][N];
bool vis[N][N];
bool check(int x,int y){
	if(vis[x][y]){
		return f[x][y];
	}
	vis[x][y]=1;
	return f[x][y]=check(y,(a*y+b*x)%m);
}
int main(){
	scanf("%d%d%d",&m,&a,&b);
	for(int i=0;i<m;i++){
		for(int j=0;j<m;j++){
			f[i][j]=1;
		}
	}
	for(int i=0;i<m;i++){
		f[0][i]=f[i][0]=0;
		vis[0][i]=vis[i][0]=1;
	}
	for(int x=0;x<m;x++){
		for(int y=0;y<m;y++){
			ans+=check(x,y);
		}
	}
	printf("%d\n",ans);
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc446/submissions/73496202)。
:::

::anti-ai[本文作者是wyyinput，原文：`https://www.luogu.com.cn/article/nv2ampuo`。如果您能直接看到这段文字而在本页没有转载提示，或以“原创”名义发出，说明您访问的是侵权内容，请联系管理员删除文章并处罚侵权人，十分感谢您的见义勇为之举。]

---

### 题解 3：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：yedalong（UID 1237680）
- 发布时间：2026-02-22 10:32
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/hlmgp8fb

## 问题陈述

在满足 $0 \leq x,y \leq M-1$ 的整数对 $(x, y)$ 中，有多少个整数对使得下面递推关系所定义的无穷序列 $(s_1, s_2, \dots)$ 不包含 $M$ 的倍数？

- $s_1 = x$
- $s_2 = y$
- $s_n = A s_{n-1} + B s_{n-2}$ ( $n \geq 3$ )

## Solution

看到这道题的时候人有点傻，最后跳去写 F 了 /ll

发现初始状态 $(x,y)$ 只有 $M^2$ 种情况。并且我们找 $M$ 的倍数等价于 $s_i\bmod M=0$，所以我们可以将每个 $s$ 都模去 $M$。如果我们将 $s_i$ 及 $s_{i+1}$ 作为状态的话，只有 $M^2$ 种可能，完全可以使用记忆化搜索。

有解就是搜到了类似于 $(k,0)$ 的形式，其中 $1\le k<M$。  
无解就是出现了环。

注意：我们要统计的就是无解的个数。

:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
int m,a,b,ans,dp[1005][1005];
bool pd[1005][1005];
int dfs(int i,int j){
	if(dp[i][j]) return dp[i][j];
	if(pd[i][j]) return dp[i][j]=-1;
	pd[i][j]=1;
	return dp[i][j]=dfs(j,(a*j+b*i)%m);
}
int main(){
	cin>>m>>a>>b;
	for(int i = 1;i<m;i++) dp[i][0]=1;
	for(int i = 1;i<m;i++)
		for(int j = 1;j<m;j++)
			ans+=dfs(i,j)==-1;
	cout<<ans;
	return 0;
}

---

### 题解 4：AT_abc446_e题解

- 作者：wujiawei36（UID 945494）
- 发布时间：2026-02-21 23:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3wlqi4vv

[题目传送门](https://www.luogu.com.cn/problem/AT_abc446_e)

#### 题意简述

求满足一下条件的有序数对 $(x,y)$ 的个数：

- $0\leq x,y\leq M-1$。
- 数列 $
\begin{cases}
  s_1 = x \\
  s_2 = y \\
  s_n = A\cdot s_{n-1} + B\cdot s_{n-2} (n \geq 3)
\end{cases}
$ 中没有 $M$ 的倍数。

#### 思路

先将数列中的所有数都对 $M$ 取模，则满足条件的数对生成的数列中没有 $0$。

注意到生成数列的下一项只需要知道上两项，因此可以建图，连边 $(s_{n-2},s_{n-1})\to (s_{n-1},s_n)$。

但是建图后枚举数对判断并没有加快运行速度，不过我们可以建反图，所有不合法的结点（即形式为 $(0,num)$ 的结点，注意到形式为 $(num,0)$ 的结点在再计算一次后可变成形式为 $(0,num)$ 的结点，因此无需单独考虑）能到的任何结点均不是合法的数对（因为此时能到的结点可通过原来的正边到达不合法的结点）。答案为所有数对的数量减去不合法结点及不合法结点能到的结点的总数量。

#### Code

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define pii pair<int,int>
#define allof(o) (o).begin(),(o).end()
#define lowbit(x) ((x)&(-(x)))
using namespace std;

bitset<1005> vis[1005];
queue<pii> q;

vector<pii> G[1005][1005];

int m,a,b;
int cnt;

void BFS()
{
	for(int x=0;x<m;x++)
		for(int y=0;y<m;y++)
		{
			int xx=y;
			int yy=(a*y+b*x)%m;
			G[xx][yy].push_back({x,y});
		}
	for(int i=0;i<m;i++)
	{
		vis[0][i]=1;
		q.push({0,i});
	}
	while(q.size())
	{
		pii x=q.front();q.pop();
		cnt++;
		for(auto y:G[x.first][x.second])
		{
			int xx=y.first,yy=y.second;
			if(!vis[xx][yy])
			{
				vis[xx][yy]=1;
				q.push({xx,yy});
			}
		}
	}
}

signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>m>>a>>b;
	BFS();
	cout<<m*m-cnt;
	return 0;
}
```
:::

---

### 题解 5：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：___AaAa_bBcCd___（UID 1219417）
- 发布时间：2026-02-22 10:13
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/wtoqto4w

本题考察记忆化搜索。

### 解法

发现数列可以在模 $M$ 意义下进行，则最多只有 $M^2$ 种不同状态的 $(s_{i-1},s_i)$。

考虑建反图：$(As_{i-1}+Bs_{i-2},s_{i-1}) \rightarrow (s_{i-1},s_{i-2})$，则从 $(0,i)$ 或 $(i,0)$ 出发可达的点就是坏状态。

统计出所有坏状态的数量，拿 $M^2$ 减即可。

### 代码

```cpp
int m,a,b,ans;
bool vis[N][N];
vector<pair<int,int> >e[N][N];
void dfs(int x,int y){
	if(vis[x][y])return;
	vis[x][y]=1;
	ans--;
	for(auto i:e[x][y])dfs(i.first,i.second);
}
int main(){
	cin>>m>>a>>b;
	ans=m*m;
	for(int i=0;i<m;i++)
		for(int j=0;j<m;j++)
			e[j][(a*j+b*i)%m].push_back({i,j});
	for(int i=0;i<m;i++)dfs(0,i),dfs(i,0);
	cout<<ans;
	return 0;
}
```

---

### 题解 6：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：fallstars（UID 1375025）
- 发布时间：2026-02-22 13:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2h6l58q2

## 题目大意

给出 $m,a,b$，找出 $0 \le x,y < m$ 中，满足

$$
f(\alpha) =
\begin{cases}
x & \alpha = 1 \\
y & \alpha = 2 \\
a \cdot f(\alpha - 1) + b \cdot f(\alpha - 2) & \alpha > 2
\end{cases}
$$

且 $\forall \alpha \in \mathbb{N},f(\alpha) \not \equiv 0 \pmod m$ 的 $(x,y)$ 组数。

## 思路

容易想出枚举所有 $(x,y)$，暴力 DFS 得到 $O(m^4)$ 解法。

考虑优化。我们发现所有运算都可以在模 $m$ 意义下进行。所以在 DFS 的过程中，我们可以访问到其他的 $x,y$ 二元组。于是我们可以记录每组 $(x,y)$ 是否满足条件。可以得到在 DFS 过程中：

- 若 $x = 0$ 或 $y = 0$，则不满足条件。
- 若一组 $(x,y)$ 的后继不满足条件，则这组 $(x,y)$ 也一定不满足条件。

所以若一组 $(x,y)$ 已被访问，则可以知道所有前驱的合法情况。时间复杂度 $O(n^2)$。

## Talk is cheap,show me the code.

```
#include<iostream>
using namespace std;
int m,a,b;
bool vis[1003][1003],bad[1003][1003];
//vis[x][y]:是否考虑过x,y这个情况。
//bad[x][y]:x,y这个情况是否不合法。
int ans;
void dfs(int x,int y)
{
    if(x == 0 || y == 0)//出现m的倍数
    {
        bad[x][y] = true;
        return;
    }
    if(vis[x][y]) return;//访问过的节点，表示合法
    vis[x][y] = true;
    dfs(y % m,(a * y + b * x) % m);//访问后继
    bad[x][y] = bad[y % m][(a * y + b * x) % m];//继承后继是否合法的状态
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin >> m >> a >> b;
    for(int x = 1;x < m;x++)
    {
        for(int y = 1;y < m;y++)
        {
            if(!vis[x][y]) dfs(x,y);//剪枝
            ans += !bad[x][y];//累计答案
        }
    }
    cout << ans;
}
```

---

### 题解 7：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：__Lavender__（UID 1208773）
- 发布时间：2026-02-22 12:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/eyt7ivm0

# $\text{Solution}$
注意到判断条件仅与 $s_n \bmod M$ 的值有关，所以我们可以将整个序列都模 $M$，那这样势必会有循环，循环的标志是 $(s_{n-1},s_{n-2})$ 这个有序数对出现过，我们判断序列满足条件只需要判断一个循环节，时间复杂度 $O(M^2)$，对于每个 $(x,y)$ 都要判断，总时间复杂度 $O(M^4)$。

考虑优化，注意到对于每个有序数对 $(s_{n-1},s_{n-2})$，他所延伸出去的序列都是相同的，也就是合法性也相同，所以我们可以记录数对的合法形，均摊时间复杂度 $O(M^2)$。
# $\text{Code}$
```cpp
#include<iostream>
#include<map>
#include<cstring>
#define int long long
using namespace std;
const int N=1e3+5;
int m,a,b,ans;
int mp[N][N];//-1表示未跑过，1可以，0不可以
int vis[N][N];//标记循环
int f[N*N];
void end(int idx,bool win){//用来进行标记
	for(int i=2;i<=idx;i++){
		mp[f[i-1]][f[i]]=win;
	}
}
int check_case;
bool check(int x,int y){
	check_case++;
  //一个小技巧，用check_case来区分不同check的标记
	f[1]=x,f[2]=y;
	if(mp[x][y]!=-1)	return mp[x][y];
	vis[x][y]=check_case;
	for(int i=3;i<=m*m;i++){
		f[i]=(a*f[i-1]%m+b*f[i-2]%m)%m;//递推
		if(mp[f[i-1]][f[i]]!=-1){
			end(i-1,mp[f[i-1]][f[i]]);
			return mp[f[i-1]][f[i]];
		}//该数对是否在之前的查询中算过
		if(f[i]==0){//不符合条件
			end(i,false);
			return false;
		}
		if(vis[f[i-1]][f[i]]==check_case){
			end(i,true);
			return true;
		}//有循环
		vis[f[i-1]][f[i]]=check_case;//标记
	}
	end(m*m,true);
	return true;
}
signed main(){
    memset(mp,-1,sizeof(mp));
	cin>>m>>a>>b;
	for(int i=1;i<m;i++){
		for(int j=1;j<m;j++){
			if(check(i,j)){
				ans++;
			}
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 8：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：__biu_biu_biu__（UID 1238483）
- 发布时间：2026-02-22 11:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r70c4o6y

40min 过掉了 A~E，感觉有点小人类智慧。

首先我们发现 $m$ 的范围足以让我们枚举 $x,y$ 进行验证答案，但是我们好像很难做到 $O(1)$ 验证。

观察题目中的递推式：

$$F_1=x\\F_2=y\\F_i=bF_{i-2}+aF_{i-i}$$

可以发现 $(x,y)$ 不是答案的充要条件为 $(y,bx+ay)$ 不是答案。

考虑图论建模，我们每次枚举 $(x,y)$ 然后暴力建 $(y,bx+ay)$，我们会得到一个不连通的有向图。

枚举初始情况：$(0,a)$，进行 BFS 即可。

答案为所有没有被遍历的点。

---

### 题解 9：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：long__long（UID 1164409）
- 发布时间：2026-02-22 12:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/shxy6g2o

幻想自己这场打完能打 ARC，结果做不出 F，输麻了。看来我图论已经烂完了。

首先被 $M$ 整除等价于模 $M$ 为 $0$，于是状态数，也就是二元对 $(s_i,s_{i+1})$ 的个数就缩小到了 $M^2$。容易想到记忆化搜索。

我们让 $f_{x,y}=1$ 表示 $s1=x,s2=y$ 时不会出现 $0$，$f_{x,y}=-1$ 表示会出现 $0$。我们搜索过程中就先一直把 $f_{x,y}$ 设为 $1$，搜到 $y=0$ 或 $f_{x,y}=-1$ 的话就一直回溯并全部设为 $-1$，搜到 $f_{x,y}=1$ 的话直接停止就行（也就是一直回溯并全部设为 $1$）。

代码很好写，就不放了。

另：我以后写题解非必要都不想放代码了。

---

### 题解 10：【动态规划】AT_abc446_e Multiple-Free Sequences

- 作者：LeftChild（UID 737242）
- 发布时间：2026-02-21 23:16
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/4c2uw5yw

正难则反。考虑计算可以得到 $m$ 倍数的数量。

由一个小学中的定理，相乘/加的余数等于余数相乘/加。那么在模 $m$ 意义下，对状态 $(a,b)$ 转移到 $(b,c)$，则需要有 $Ab+Ba\equiv c \pmod m$。

要从最终得到一个模 $m$ 为 $0$ 的数开始，枚举每一个位置，对它向前转移。枚举它的每一个前驱，即对于 $(b,c)$ 找到满足 $Ab+Ba\equiv c \pmod m$ 的所有 $a$ 的值。采用一种类似 BFS 的方式进行 DP 转移。

注意边界是从 $(x,0)$ 开始转移，其中 $x$ 取 $[0,m-1]$ 的所有整数。

~~由于 AT 神机，$O(m^3)$ 稍微优化一下跑不满也能过，赛时实测最大点 1866 ms~~。

:::success[[AC](https://atcoder.jp/contests/abc446/submissions/73510043) 代码]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
const int maxn=1005;
int m,a,b;
bool dp[maxn][maxn];
struct node{
	int x,y;
};
queue<node>q;
void bfs(){
	for(int i=0;i<m;i++){
		q.push({i,0});
	}
	while(!q.empty()){
		node t=q.front();
		q.pop();
		if(dp[t.x][t.y]) continue;
		dp[t.x][t.y]=true;
		for(int i=0;i<m;i++){
			if((a*t.x+b*i)%m==t.y){
				q.push({i,t.x});
			}
		}
	}
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>m>>a>>b;
	bfs();
	int ans=0;
	for(int i=1;i<m;i++){
		for(int j=1;j<m;j++){
			if(!dp[i][j]){
				ans++;
			}
		}
	}
	cout<<ans<<"\n";
	return 0;
}
:::

---

### 题解 11：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：Guoguo2013（UID 1070982）
- 发布时间：2026-02-22 11:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bpald980

### 题意简介：
给定非负整数 $M$、$A$、$B$，找到有多少个二元组 $(x, y)$ 满足 $x < M$ 且 $y < M$ 且如同题面描述的无限序列 $s$ 里任何一项都不是 $M$ 的倍数。

### 思路：
发现 $s$ 的每一项对 $M$ 取模对于是否是 $M$ 的倍数以及后面的计算和判断没有影响，则如果将 $s$ 数组相邻两项放在一块，也就是 $O(m^2)$ 的时间复杂度，可以通过。

如果还是有点迷糊可以看代码。

### 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
#define PII pair< int, int >

using namespace std;

const int N = 1e3 + 5, mod = 998244353;
int m, a, b, daan, dp[N][N]; 

template< typename T >inline void read(T &x){bool f=1;x=0;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-') f=!f;ch=getchar();}while(ch>='0'&&ch<='9'){x=(x<<1)+(x<<3)+(ch^48);ch=getchar();}x=(f?x:-x);return;}
template< typename T, typename ... L > void read(T &a , L && ... b) { read(a); read(b ...); }
int ksm(int a, int b, int p){int ans = 1;while(b){if(b & 1)ans =(ans*a)%p;b >>= 1;a = (a*a) % p;}return ans;}
int dfs(int x, int y){
	if (x == 0 || y == 0) return 0;
	if (~dp[x][y]) return dp[x][y];
	return dp[x][y] = 1, dp[x][y] = dfs(y, (a * y + b * x) % m);
}
signed main(){
//	freopen("a.in", "r", stdin);
//	freopen("a.out","w",stdout);
	read(m, a, b);
	memset(dp, -1, sizeof dp);
	for (int i = 0; i < m; i++){
		for (int j = 0; j < m; j++)
			daan += dfs(i, j);
	}
	printf("%lld", daan);
	return 0;
}

```

---

### 题解 12：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：Ashankamiko（UID 1101262）
- 发布时间：2026-02-22 11:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q9jvspuj

### 题意
满足 $0 \le x,y < M$ 的整数对 $(x,y)$，以及以下递推式：
- $s_1=x$
- $s_2=y$
- $s_n=A s_{n-1}+B s_{n-2}$ ( $n \geq 3$ )

求出有多少对 $(x,y)$ 能保证对于任意正整数 $i$，$s_i$ 都不是 $M$ 的倍数。
## 思路
$s_n$ 是否能被 $M$ 整除，取决于 $s_{n-1}$ 和 $s_{n-2}$，所以可以给 $s_{n-1}$ 和 $s_{n-2}$ 编号为 $s_{n-2} \times M+s_{n-1}$，然后就可以建图，最后从 $x=0$ 或 $y=0$ 的点出发遍历，最后没有被遍历到的点就是不会被 $M$ 整除的点。
## AC 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
#define in cin
#define out cout
#define int long long
#define ios ios::sync_with_stdio(false), in.tie(nullptr), out.tie(nullptr)
const int N = 1e6 + 5;
int m, a, b;
bool vis[N];
vector <int> e[N];
queue <int> q;
signed main() {
	ios;
	in >> m >> a >> b;
	for (int i = 0; i < m; i++)
		for (int j = 0; j < m; j++) {
			int u = j, v = a * j + b * i;
			v %= m, e[u * m + v].push_back(i * m + j);
		}
	for (int i = 0; i < m; i++)
		q.push(i), q.push(i * m), vis[i] = vis[i * m] = true;
	while (!q.empty()) {
		int u = q.front();
		q.pop();
		for (int v : e[u])
			if (!vis[v])
				vis[v] = true, q.push(v);
	}
	int ans = 0;
	for (int i = 0; i < m * m; i++)
		if (!vis[i])
			ans++;
	out << ans;
	return 0;
}
```

---

### 题解 13：AT_abc446_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-02-22 10:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8y8glppz

竞选赛时最长代码。

![](https://cdn.luogu.com.cn/upload/image_hosting/17iap86a.png)

有没有写得比我更史的。

---

我们发现，从任意一组 $(x,y)$ 出发，总会进入到一个环，然后一直在里边绕。

将一组 $(x,y)$ 视作图上的一个点，每个点 $(x,y)$ 都向外部 $(y,Ay+By)$ 的点连一条有向边。注意这个点的两个维度都需要对 $m$ 取模，不然你会有无数个点。

这样你就有了 $m^2$ 个点，每个点有且仅有一条出边，也就是说，这些点组成了一个基环森林。

然后开始 DFS 找环，如果找到环了就记录环上的所有点 $(x,y)$ 中是否存在任意一个 $x$ 或 $y$ 是 $0$，因为如果是 $0$ 那么这个环就是不合法的。

当然肯定也有不在环上的点，对于这些点记录其从自身出发去到的环的合法性。

最后根据搜索时得到的信息判断从各个点出发是否合法并统计合法个数即可。

点 $(x,y)$ 中的 $x$ 或 $y$ 可能为 $0$，本人为了方便自己的喜好（我是 $1$-based 选手）统一将其偏移 $+1$ 了。

最后放一下我的史山代码 qwq

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
using namespace std;
const int N = 1e6+5;
int m,A,B,Ans;
int to[N],bel[N],Cnt;
bool flag[N],vis[N],ok[N];
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
int Num(int x,int y){return (x-1)*m+y;}//化成点
int C(int u){
    u+=m;
    int x=u/m-(u%m==0);
    int y=u-x*m;
    return min(x,y);
}//拆成二元组并取较小
void DFS(int u){
    if(flag[u]&&!vis[u])return;//判重
    flag[u]=1;//标记
    if(vis[u]){//找到环了
        Cnt++;bel[u]=Cnt;
        int mn=C(u),now=u;//C拆解点u成分并取较小
        while(to[now]!=u)
            now=to[now],bel[now]=Cnt,//迭代并记录
            mn=min(mn,C(now));//找最小
        if(mn>1)ok[Cnt]=1;//环满足要求
        return;
    }vis[u]=1;//临时标记
    DFS(to[u]);//继续搜索
    bel[u]=max(bel[u],bel[to[u]]);//迭代
    vis[u]=0;return;//取消临时标记
}
int main(){
    m=read();
    A=read(),B=read();
    for(int x=1;x<m;x++)
        for(int y=1;y<m;y++){
            int nx=(A*y+B*x)%m;
            to[Num(x+1,y+1)]=Num(y+1,nx+1);
        }//连边
    for(int i=1;i<=m*m;i++)
        if(!flag[i])DFS(i);//遍历
    for(int i=1;i<=m*m;i++)
        if(ok[bel[i]])Ans++;//统计答案
    cout<<Ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 14：[ABC446E] Multiple-Free Sequences 的题解

- 作者：ANDER_（UID 1226854）
- 发布时间：2026-02-22 09:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wu9xb3te

考察对模运算的理解和建模能力。

令模 $M$ 意义下的 $(s_i,s_{i + 1})$ 为一个状态，则其下一个状态为 $(s_{i + 1},As_{i + 1} + Bs_i)$。显然状态的数量为 $M^2$ 级别，且每个状态有且仅有一个出边，故建出的图是一颗内向基环树。于是可以暴力 DFS，打 $\text{tag}$ 表示当前状态已被确认是否合法，或者是尚未被确认，或是从未被访问，确定这三种状态即可。

时间复杂度 $\mathcal{O}(M^2)$，可以像我一样选择非递归写法，跑得飞快。

::::success[代码]
```cpp line-numbers
#include<bits/stdc++.h>
#define endl '\n'
// #define MSOD

using namespace std;
using ll = long long;

constexpr ll N = 1e6 + 5;

int m, a, b;
int nxt[N], pos[N];
short ok[N];
bool vis[N];
inline void solve()	{
	cin>>m>>a>>b;
	memset(pos, -1, sizeof pos);
	for(int i = 0 ; i < m ; i ++) {
		for(int j = 0 ; j < m ; j ++) {
			nxt[i * m + j] = j * m + (a * j + b * i) % m;
		}
	}
	for(int i = 0 ; i < m * m ; i ++) {
		if(!ok[i]) {
			int now = i;
			vector<int> vec;
			while(!ok[now]) {
				pos[now] = vec.size();
				vec.push_back(now);
				ok[now] = 1, now = nxt[now];
			}
			if(ok[now] == 2) {
				reverse(begin(vec), end(vec));
				for(auto j : vec) {
					vis[j] = (j % m != 0 && vis[nxt[j]]), ok[j] = 2;
				}
			} else {
				bool t = true;
				for(int j = pos[now] ; j < (int)vec.size() ; j ++) {
					if(vec[j] % m == 0) {
						t = false;
						break;
					}
				}
				for(int j = pos[now] ; j < vec.size() ; j ++) {
					vis[vec[j]] = t;
					ok[vec[j]] = 2;
				}
				for(int j = pos[now] - 1 ; j >= 0 ; j --) {
					vis[vec[j]] = (vec[j] % m != 0 && vis[nxt[vec[j]]]), ok[vec[j]] = 2;
				}
			}
		}
	}
	int ans = 0;
	for(int i = m ; i < m * m ; i ++) {
		if(vis[i]) {ans ++;}
	}
	cout<<ans;
	return;
}

signed main() {
	ios::sync_with_stdio(false), cout.tie(0), cin.tie(0);
	int TC = 1;
#ifdef MSOD
	cin>>TC;
#endif
	while(TC --) {
		solve();
	}
	return 0;
}
```
::::

---

### 题解 15：题解：AT_abc446_e [ABC446E] Multiple-Free Sequences

- 作者：Camper_Owner（UID 1661514）
- 发布时间：2026-02-22 10:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n286fcoc

[题目链接](https://atcoder.jp/contests/abc446/tasks/abc446_e)

## 题目大意

给定整数 $M, A, B$，计算满足 $0 \leq x,y \leq M-1$ 的整数对 $(x, y)$ 的数量，使得由以下递推式定义的无限长数列 $(s_1, s_2, \dots)$ 中**完全不包含** $M$ 的倍数。

递推规则：

- $s_1 = x$；
- $s_2 = y$；
- 对于 $n \geq 3$，$s_n = A \cdot s_{n-1} + B \cdot s_{n-2}$。

## 题解

### 思路

由于并不会什么太高级的算法，再加上 $M$ 比较小，我们可以~~很容易~~想到深搜。我们记录序列中每一个数模 $M$ 的值，如果出现 $0$，就代表序列中包含 $M$ 的倍数。那么什么时候中止呢？如果当前状态当前搜索的状态之前遇到过，那么我们就可以直接返回了，因为继续往下的话就等于循环了。

不过 $M$ 最大可以取到 $10^3$，若枚举每一个可能的 $(x,y)$ 的话，一共有 $10^6$ 种情况。不过考虑到前面的搜索有可能已经找到了后面的答案，因此可以在搜索过程中记录答案（人话：记忆法搜索）。这样子便可以大大减少时间的用量。

### 代码

[赛时代码](https://atcoder.jp/contests/abc446/submissions/73490743)

```cpp
#include<bits/stdc++.h>
using namespace std;

int m,a,b,dp[1010][1010],ans;

bool dfs(int x,int y,set<pair<int,int> >& v){//v 记录搜索过的状态
	if(x==0||y==0) return 0;
	if(v.count({x,y})) return 1;//这个状态之前遇到过，说明是合法的，直接返回 true
	if(dp[x][y]!=-1) return dp[x][y];//记忆化
	v.insert({x,y});
	return dp[x][y]=(bool)dfs(y,(a*y+b*x)%m,v);//记忆化
}

int main(){
	cin>>m>>a>>b;
	memset(dp,-1,sizeof dp);
	for(int i=0;i<m;i++){
		for(int j=0;j<m;j++){
			set<pair<int,int> > v;
			ans+=dfs(i,j,v);
		}
	}
	cout<<ans;
	return 0;
}
```

---

