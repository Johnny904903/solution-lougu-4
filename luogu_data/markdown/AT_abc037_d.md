# AT_abc037_d [ABC037D] 経路

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc037_d

## 题目描述

有一个 $H \times W$ 的网格，每个格子中写有一个整数。第 $i$ 行第 $j$ 列的数为 $a_{ij}$。

你可以从网格中的任意一个格子出发，进行任意多次移动（也可以选择不移动）。每次移动时，只能移动到当前格子的上下左右相邻的格子，并且只能移动到比当前格子中的整数更大的格子。

请计算所有可能的移动路径的数量，并将结果对 $10^9+7$ 取模后输出。

## 输入格式

输入以如下格式从标准输入给出。

> $H$ $W$  
> $a_{11}$ $a_{12}$ $\ldots$ $a_{1W}$  
> $\vdots$  
> $a_{H1}$ $a_{H2}$ $\ldots$ $a_{HW}$

## 输出格式

输出所有可能的移动路径数量，对 $10^9+7$ 取模后的结果。

## 样例

### 样例输入 #1

```text
2 3
1 4 5
2 4 9
```

### 样例输出 #1

```text
18
```

### 样例输入 #2

```text
6 6
1 3 4 6 7 5
1 2 4 8 8 7
2 7 9 2 7 2
9 4 2 7 6 5
2 8 4 6 7 6
3 7 9 1 2 7
```

### 样例输出 #2

```text
170
```

## 提示

## 限制条件

- $1 \leq H, W \leq 1,000$
- $1 \leq a_{ij} \leq 10^9$

## 样例解释 1

例如，从第 $1$ 行第 $2$ 列出发，先向右再向下移动的路径，或者从第 $1$ 行第 $1$ 列出发，向下移动的路径等。总共有 $18$ 种不同的路径。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_abc037_d [ABC037D] 経路

- 作者：Of_Memory（UID 1777482）
- 发布时间：2026-12-23 22:02
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/d2h3ol0h

# 题意
~~其实题目很简洁可以直接看[题](https://www.luogu.com.cn/problem/AT_abc037_d)~~

给出一个大小为 $h \times w$ 的矩阵 $a$。

可以从矩阵的任意一点一直移动，每次移动只能移动到上下左右四个点中比当前的 $a_{i,j}$ **大**的 $a_{i',j'}$，这记作一种移动方式。

求总共有几种移动方式（对 $10^9 + 7$ 取模）。
# 思路
对于任意一个 $a_{i,j}$，将它连向四周比他大的点。\
然后为了方便存储，将二维索引改成一维，这在存边时特殊处理一下即可。

再根据拓扑序 dp 以当前这个点结尾的移动方式总数量。\
我们可以想到状态转移方程：
$$dp_u = \sum_{v \in in(u)}dp_v$$

:::info[什么是拓扑序]
拓扑序即拓扑排序出来的顺序。
## 什么是拓扑排序
拓扑排序是对有向无环图的排序。

比如要做 $A$ 事件要先做 $B$ 事件，而要做 $B$ 事件要先做 $C$ 事件，那一种可行的方法就是 $C \to B \to A$。
## 拓扑序列的构造
我们可以在输入的时候存每一个点的入度。

开始先将所有入度为 0 的点加入队列，然后一直对队首处理，将所有可以通过一条边到达的点入度减一（即删除与队首连接的所有边），如果这些点的入度也为 0 了，那么将这些入度为 0 的点也加入队列。每处理到一个入度为 0 的点，输出即可。
:::
# Code
:::success[AC Code]
```cpp
#include<bits/stdc++.h>
#define fir first
#define sec second
#define pc putchar
#define pb push_back
#define pii pair<int,int>
#define vi vector<int>
#define mk make_pair
#define endl '\n'
#define hh putchar('\n')
#define kg putchar(' ')
using namespace std;
typedef unsigned long long ull;
typedef long long ll;
typedef double db;

inline void read_s(char *s){
    char c = getchar();
    while(c == ' ' || c == '\n' || c == '\r'){
        c = getchar();
    }
    int p = 0;
    while(c != ' ' && c != '\n' && c != '\r' && c != EOF){
        s[p++] = c;
        c = getchar();
    }
    s[p] = '\0';
    return;
}
inline void write_s(const char *s){
    for(int i = 0; s[i]; i++){
        putchar(s[i]);
    }
    return;
}

//--------------------------------------------------------------------//

struct FastRead{
    inline ll get_num(){
        ll k = 0,f = 1;
        char c = getchar();
        while(c < '0' || c > '9'){
            if(c == '-'){
                f = -1;
            }
            c = getchar();
        }
        while(c >= '0' && c <= '9' && c != EOF){
            k = k * 10 + c - '0';
            c = getchar();
        }
        return k * f;
    }
    FastRead& operator>>(int &x){
        x = (int)get_num();
        return *this;
    }
    FastRead& operator>>(ll &x){
        x = get_num();
        return *this;
    }
    FastRead& operator>>(ull &x){
        x = (ull)get_num();
        return *this;
    }
    FastRead& operator>>(bool &x){
        ll tmp = get_num();
        x = (tmp != 0);
        return *this;
    }
    FastRead& operator>>(char &x){
        char c = getchar();
        while(c == ' ' || c == '\n' || c == '\r'){
            c = getchar();
        }
        x = c;
        return *this;
    }
    FastRead& operator>>(string &s){
        s.clear();
        char c = getchar();
        while(c == ' ' || c == '\n' || c == '\r'){
            c = getchar();
        }
        while(c != ' ' && c != '\n' && c != '\r' && c != EOF){
            s.push_back(c);
            c = getchar();
        }
        return *this;
    }
}fin;
struct FastWrite{
    inline void put_signed(ll x){
        if(x < 0){
            putchar('-');
            x = -x;
        }
        if(x >= 10){
            put_signed(x / 10);
        }
        putchar(x % 10 + '0');
    }
    inline void put_unsigned(ull x){
        if(x >= 10){
            put_unsigned(x / 10);
        }
        putchar(x % 10 + '0');
    }
    FastWrite& operator<<(int x){
        put_signed(x);
        return *this;
    }
    FastWrite& operator<<(ll x){
        put_signed(x);
        return *this;
    }
    FastWrite& operator<<(ull x){
        put_unsigned(x);
        return *this;
    }
    FastWrite& operator<<(bool x){
        putchar(x ? '1' : '0');
        return *this;
    }
    FastWrite& operator<<(char c){
        putchar(c);
        return *this;
    }
    FastWrite& operator<<(const char *s){
        write_s(s);
        return *this;
    }
    FastWrite& operator<<(const string &s){
        write_s(s.c_str());
        return *this;
    }
}fout;

//--------------------------------------------------------------------//

const int MAX = 1005;
const int MAXX = 1e6+5;
const int MOD = 1e9+7;
int n,m;
#define gets(x,y) ((x-1)*m+y)
int a[MAX][MAX];
vi e[MAXX];
int du[MAXX];
int dx[4] = {1,-1,0,0};
int dy[4] = {0,0,1,-1};
queue<int> q;
int dp[MAXX];
int ans;
signed main(){
	//freopen(".in","r",stdin);
    //freopen(".out","w",stdout);
    fin>>n>>m;
    for(int i=1;i <= n;i++){
        for(int j=1;j <= m;j++){
            fin>>a[i][j];
            dp[gets(i,j)] = 1;
        }
    }
    for(int i=1;i <= n;i++){
        for(int j=1;j <= m;j++){
            for(int k=0;k <= 3;k++){
                if(a[i+dx[k]][j+dy[k]] > a[i][j]){
                    e[gets(i,j)].pb(gets(i+dx[k],j+dy[k]));
                    du[gets(i+dx[k],j+dy[k])]++;
                }
            }
        }
    }
    for(int i=1;i <= n*m;i++){
        if(du[i] == 0)q.push(i);
    }
    while(!q.empty()){
        int p = q.front();
        q.pop();
        for(int v : e[p]){
            dp[v] = (dp[v] + dp[p]) % MOD;
            du[v]--;
            if(du[v] == 0)q.push(v);
        }
    }
    for(int i=1;i <= n*m;i++){
        ans = (ans + dp[i]) % MOD;
    }
    fout<<ans;
	//system("fc .out .ans");
    return 0;
}
```
:::

---

