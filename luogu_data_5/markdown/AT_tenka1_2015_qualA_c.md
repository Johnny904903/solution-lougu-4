# AT_tenka1_2015_qualA_c 天下一美術館

- 难度：提高+/省选−（difficulty=5）
- 标签：网络流, 二分图, 匈牙利算法
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_tenka1_2015_qualA_c

## 题目描述

天下一美术馆的馆长 Seto 决定为新展区设计一个黑白马赛克艺术区的布局。

为了让展区更美观，他希望相邻的艺术品尽量相似。

为此，Seto 馆长定义了两幅艺术品之间的“相异度”。

马赛克艺术品由 $M \times N$ 的格子组成，每个格子涂成黑色或白色。

我们考虑将一幅马赛克艺术品转换为另一幅的操作，所需的最小代价即为这两幅艺术品的相异度。

允许的操作有三种，每种操作的代价均为 $1$：
- 将黑格变为白格；
- 将白格变为黑格；
- 交换上下左右相邻的两个格子。

请为 Seto 馆长编写程序，计算给定的两幅马赛克艺术品之间的相异度。

## 输入格式

输入从标准输入读入，格式如下：

> $M$ $N$  
> $A_{1,1}$ $A_{1,2}$ … $A_{1,N}$  
> $A_{2,1}$ $A_{2,2}$ … $A_{2,N}$  
> …  
> $A_{M,1}$ $A_{M,2}$ … $A_{M,N}$  
> $B_{1,1}$ $B_{1,2}$ … $B_{1,N}$  
> $B_{2,1}$ $B_{2,2}$ … $B_{2,N}$  
> …  
> $B_{M,1}$ $B_{M,2}$ … $B_{M,N}$

- 第 $1$ 行输入图片的高度 $M$（$1 \leq M \leq 70$）和宽度 $N$（$1 \leq N \leq 70$），以空格分隔。
- 第 $2$ 行到第 $M+1$ 行描述第一幅马赛克艺术品。每行有 $N$ 个数字 $A_{i,j}$，以空格分隔。若第 $i$ 行第 $j$ 列为黑格，则 $A_{i,j}=0$，为白格则 $A_{i,j}=1$。
- 第 $M+2$ 行到第 $2M+1$ 行描述第二幅马赛克艺术品。每行有 $N$ 个数字 $B_{i,j}$，以空格分隔。若第 $i$ 行第 $j$ 列为黑格，则 $B_{i,j}=0$，为白格则 $B_{i,j}=1$。

## 输出格式

输出两幅马赛克艺术品之间的相异度。输出占一行，末尾需换行。

## 样例

### 样例输入 #1

```text
2 2
0 0
1 0
0 0
0 1
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
3 3
0 0 0
0 1 0
1 0 1
0 1 0
1 0 1
0 1 0
```

### 样例输出 #2

```text
4
```

### 样例输入 #3

```text
3 4
0 0 0 0
1 1 0 0
0 0 0 0
1 1 1 0
0 1 0 0
0 0 0 0
```

### 样例输出 #3

```text
3
```

## 提示

### 配分

本题设有部分分。

- 若能正确解决所有 $N, M \leq 10$ 的测试用例，可得 $40$ 分。
- 若能正确解决所有测试用例，可再得 $50$ 分。

### 样例解释 1

通过交换下方的格子，可以用代价 $1$ 完成转换。

### 样例解释 2

通过一次白变黑操作和三次格子交换，可以用代价 $4$ 完成转换。

### 样例解释 3

通过两次白变黑操作和一次格子交换，可以用代价 $3$ 完成转换。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_tenka1_2015_qualA_c 天下一美術館

- 作者：缪凌锴_Mathew（UID 372409）
- 发布时间：2023-11-01 22:06
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/do1v5iv9

### 思路

先假定全部都是用修改操作。

交换操作更优当且仅当两个相邻的点从 `01` 变为 `10`，直接交换比改两次更优。

于是我们把相邻的，交换更优的，要操作的点建边，跑二分图最大匹配。

![](https://s3.bmp.ovh/imgs/2023/11/01/6a13dddff9af9cc2.png)

![](https://s3.bmp.ovh/imgs/2023/11/01/ed118147c7d3c2b0.png)

我用的是 [匈牙利算法(P3386)](https://www.luogu.com.cn/problem/P3386)，建出来的图点数和边数是 $O(nm)$ 级别的，时间复杂度 $O(n^2 m^2)$，空间复杂度 $O(nm)$。

### 实现

```cpp
#include<map>
#include<set>
#include<cmath>
#include<ctime>
#include<queue>
#include<stack>
#include<cstdio>
#include<vector>
#include<string>
#include<bitset>
#include<cstring>
#include<cstdlib>
#include<iostream>
#include<algorithm>
using namespace std;
const int MAXN=70+10;
const int MAXM=5e3+10;
const int INF=0x3f3f3f3f;
const long long LINF=0x3f3f3f3f3f3f3f3f;
int n,m,cnt=0,ans=0;
int a[MAXN][MAXN],b[MAXN][MAXN];
int X[MAXM],Y[MAXM];
int idx[MAXN][MAXN];
int dx[4]={1,-1,0,0},dy[4]={0,0,1,-1};
vector <int> gr[MAXM];
void add_edge(int x,int y){
    gr[x].push_back(y);
}
bool vis[MAXM];
int match[MAXM];
bool dfs(int x){//匈牙利算法
    vis[x]=true;
    for(int i=0;i<gr[x].size();i++)
    {
        int to=gr[x][i];
        if((!match[to])||(!vis[match[to]]&&dfs(match[to]))){
            match[to]=x;
            return true;
        }
    }
    return false;
}
signed main(){
    scanf("%d%d",&n,&m);
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            scanf("%d",&a[i][j]);
        }
    }
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            scanf("%d",&b[i][j]);
        }
    }
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            if(a[i][j]!=b[i][j]){//假定直接修改
                cnt++;
                idx[i][j]=cnt;
                X[cnt]=i;
                Y[cnt]=j;
            }
        }
    }
    for(int i=1;i<=n;i++)
    {
        for(int j=1;j<=m;j++)
        {
            if(idx[i][j]&&a[i][j]){
                for(int d=0;d<4;d++)
                {
                    int tox=i+dx[d],toy=j+dy[d];
                    if(idx[tox][toy]&&(!a[tox][toy])){//相邻的异色修改建边
                        add_edge(idx[i][j],idx[tox][toy]);
                    }
                }
            }
        }
    }
    for(int i=1;i<=cnt;i++)
    {
        if(a[X[i]][Y[i]]){
            memset(vis,false,sizeof(vis));
            ans+=dfs(i);
        }
    }
    printf("%d\n",cnt-ans);
    return 0;
}
```

---

### 题解 2：题解：AT_tenka1_2015_qualA_c 天下一美術館

- 作者：AC_love（UID 186472）
- 发布时间：2024-10-23 08:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/x1lplso9

注意到：当且仅当相邻两个都不满足条件的数交换后都满足条件时才会进行交换操作，否则一定不优。

找到所有可以交换的点对，我们一定希望交换的次数尽可能多。

考虑最大流。先将图黑白染色，能匹配的点对从黑点向白点连边，跑一遍最大流，这就是最多交换次数。

交换两个点比直接让两个点分别 reverse 颜色要优一步，所以答案就是所有点都 reverse 时的答案减去最大流。

[code](https://atcoder.jp/contests/tenka1-2015-quala/submissions/59072389)

---

