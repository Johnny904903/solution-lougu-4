# AT_abc099_d [ABC099D] Good Grid

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc099_d

## 题目描述

有一个 $N$ 行 $N$ 列的网格，将第 $i$ 行第 $j$ 列的格子记作 $(i, j)$。

这些格子必须被涂成颜色 $1$ 到颜色 $C$ 之间的某一种颜色，初始时 $(i, j)$ 被涂成颜色 $c_{i,j}$。

如果对于任意满足 $1 \leq i, j, x, y \leq N$ 的 $i, j, x, y$，网格满足以下条件，则称其为“好网格”：

- 如果 $(i+j) \bmod 3 = (x+y) \bmod 3$，则 $(i, j)$ 和 $(x, y)$ 的颜色相同。
- 如果 $(i+j) \bmod 3 \neq (x+y) \bmod 3$，则 $(i, j)$ 和 $(x, y)$ 的颜色不同。

其中，$X \bmod Y$ 表示 $X$ 除以 $Y$ 的余数。

你可以将 $0$ 个或多个格子的颜色重新涂成任意颜色，使得网格变成“好网格”。

对于某个格子，如果涂色前的颜色是 $X$，涂色后的颜色是 $Y$，则在该格子上产生的“违和感”为 $D_{X,Y}$。

请你求出所有格子的违和感之和的最小可能值。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $C$  
> $D_{1,1}$ $...$ $D_{1,C}$  
> $\vdots$  
> $D_{C,1}$ $...$ $D_{C,C}$  
> $c_{1,1}$ $...$ $c_{1,N}$  
> $\vdots$  
> $c_{N,1}$ $...$ $c_{N,N}$

## 输出格式

当所有格子的违和感之和的最小值为 $x$ 时，输出 $x$。

## 样例

### 样例输入 #1

```text
2 3
0 1 1
1 0 1
1 4 0
1 2
3 3
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
4 3
0 12 71
81 0 53
14 92 0
1 1 2 1
2 1 1 2
2 2 1 3
1 1 2 2
```

### 样例输出 #2

```text
428
```

## 提示

### 限制条件

- $1 \leq N \leq 500$
- $3 \leq C \leq 30$
- $1 \leq D_{i,j} \leq 1000\ (i \neq j),\ D_{i,j}=0\ (i=j)$
- $1 \leq c_{i,j} \leq C$
- 所有输入均为整数

### 样例解释 1

- 将 $(1,1)$ 涂成颜色 $2$，此时 $(1,1)$ 的违和感为 $D_{1,2}=1$。
- 将 $(1,2)$ 涂成颜色 $3$，此时 $(1,2)$ 的违和感为 $D_{2,3}=1$。
- 将 $(2,2)$ 涂成颜色 $1$，此时 $(2,2)$ 的违和感为 $D_{3,1}=1$。

此时，所有格子的违和感之和为 $3$。

注意，$D_{i,j} \neq D_{j,i}$ 可能成立。

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：题解：AT_abc099_d [ABC099D] Good Grid

- 作者：wendywan（UID 1357680）
- 发布时间：2025-05-09 21:08
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/7hg6m2dr

# [题目：AT_abc099_d [ABC099D] Good Grid](https://www.luogu.com.cn/problem/AT_abc099_d)


## 题目大意
给一个 $ N \times  N $ 的网格，每个格子都有一种颜色。颜色种类为 $ 1 \to C $，而每种颜色转换都有一种代价。

现在你要进行操作使得每个模 $3$ 余数相同的格子颜色都相同。

求最小代价。

输入：先是每种颜色 $ i \to j $ 的代价，后是每个点的颜色。


---


## 暴力
首先我们先观察 $C$ 的大小，$ C \le 30 $。考虑每种颜色枚举，这时复杂度为 $ O ( C ^ 3 ) $。

然后统计出每次枚举中每个格子逐一搜索变为该开始枚举出的颜色的代价，此时是 $ O ( C ^ 3 \cdot N ^ 2 )$。


---


**暴力 代码如下：**
```cpp
int finans = 100000005;
for( int i = 1; i <= C; i ++ ){//0
    for( int j = 1; j <= C; j ++ ){//1
        if( i == j ) continue;
        for( int k = 1; k <= C; k ++ ){//2
            //枚举三种颜色
            int ans = 0;
            if( ( i == k ) || ( j == k ) ) continue;// 如果颜色相同
            for( int x = 1; x <= N; x ++ ){
                for( int y = 1; y <= N; y ++ ){
                    // 枚举格子
                    int l = x + y;
                    if( l % 3 == 0 ){
                        if( c[x][y] == i ) continue;
                        else ans += D[c[x][y]][i];
                    }
                    if( l % 3 == 1 ){
                        if( c[x][y] == j ) continue;
                        else ans += D[c[x][y]][j];
                    }
                    else{
                        if( c[x][y] == k ) continue;
                        else ans += D[c[x][y]][k];
                    }
                    //变换颜色统计答案
                }
            }
            finans = min( finans, ans );
        }
    }
}

```
~~然后你就发现过了样例，t了~~



---


## 正解
正解其实就是在暴力代码的基础上稍作优化和改动。

使用预处理优化，开 $f$ 数组。

$f[i][j]$ 表示将 $(i + j) % 3 = i$ 的点改成j的颜色的代价。

此时预处理 $O( C \cdot N ^ 2 )$，
操作时还是枚举每种颜色，节省了 $ O( N ^ 2 ) $ 的复杂度。

**最终复杂度 $O( C \cdot N ^ 2 )$**。 


---


## code
```cpp
#include<bits/stdc++.h>
using namespace std;

int N, C;
int D[35][35], c[505][505];
int f[5][35];//将(i + j) % 3 = i的改成j的颜色的代价
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);

    cin >> N >> C;
    for( int i = 1; i <= C; i ++ ){
        for( int j = 1; j <= C; j ++ ){
            cin >> D[i][j];
        }
    }
    for( int i = 1; i <= N; i ++ ){
        for( int j = 1; j <= N; j ++ ){
            cin >> c[i][j];
        }
    }//%1\2\3改变成第i种颜色的代价
    
    //==========================输入


    int finans = 1e18;
    for( int i = 1; i <= C; i ++ ){//枚举颜色
        for( int x = 1; x <= N; x ++ ){
            for( int y = 1; y <= N; y ++ ){
                //枚举单点
                int j = ( x + y ) % 3;
                if( c[x][y] == i ) continue;
                else f[j][i] += D[c[x][y]][i];//统计代价
            }
        }
    }
    for( int i = 1; i <= C; i ++ ){//0
        for( int j = 1; j <= C; j ++ ){//1
            if( i == j ) continue;
            for( int k = 1; k <= C; k ++ ){//2
                if( ( i == k ) || ( j == k ) ) continue;
                int ans = 0;
                ans += f[0][i] + f[1][j] + f[2][k];
                //计算答案：最终情况的最小值
                finans = min( finans, ans );
            }
        }
    }
    cout << finans;
    return 0;
}
```

---

### 题解 2：AT4153

- 作者：Kazemaru（UID 218376）
- 发布时间：2021-12-29 13:53
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/6lqu0uhi

### 大意

有一个乱的 $ n \times n $ 矩阵，每个位置有颜色 $ c_{i,j} $ 。

要给它重新染色，使得如果 $ a + b \equiv c + d \quad (mod \, 3) $ ，则格子 $ (a,b) $ 与格子 $ (c,d) $ 同色，反之不同色。

把一个格子从颜色 $ i $ 改为颜色 $ j $ 的代价为 $ d_{i,j} $ 。

求最终满足要求的最小代价。

### 思路

可以把格子分为 $ 3 $ 组，同组格子强制同色，不同组格子强制不同色。

先求出每组格子统一变为每种颜色的代价，再枚举 $ 3 $ 组格子分别变为哪 $ 3 $ 种颜色即可。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,s,l;
#define f(i,j,k) for(register int i=j;i<=k;++i)
#define g(i,j,k) for(register int i=j;i>=k;--i)
long long a[3][50];
int b[50][50];
int main(){
    cin>>n>>m;
    f(i,1,m)f(j,1,m)scanf("%d",&b[i][j]);
    f(i,1,n)f(j,1,n){
        s=(i+j)%3;
        scanf("%d",&l);
        f(k,1,m)a[s][k]+=b[l][k];
    }
    long long ans=10101010101;
    f(i,1,m)f(j,1,m)f(k,1,m)if(i!=j && i!=k && j!=k)ans=min(ans,a[0][i]+a[1][j]+a[2][k]);
    printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 3：题解：AT_abc099_d [ABC099D] Good Grid

- 作者：S1lver_W0lf（UID 1060952）
- 发布时间：2026-01-10 21:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pieu6afn

### 题目大意
给定一个 $N \times N$ 的矩阵，矩阵中每个点 $(i, j)$ 的颜色为 $C_{i, j}$。要求对于矩阵中的点 $(i, j)$，$(i + j) \bmod 3$ 的值（以下称作映射值）相等的点颜色相同，映射值不同的点颜色不同。从颜色 $x$ 到颜色 $y$ 的花费是 $D_{x, y}$，$D_{x, y}$ 不一定等于 $D_{y, x}$，$D_{x, x} = 0$。
### 思路
我们可以设置一个计数数组 $cnt_{i, j}$。此数组存储映射值为 $i$、颜色为 $j$ 的点的个数。  
我们还可以设置一个花费数组 $need_{i, k}$。此数组存储将映射值为 $i$ 的所有点颜色涂成 $k$ 的花费。  
接下来，我们可以使用三层循环，分别枚举映射值为 $0$ 的点、映射值为 $1$ 的点、映射值为 $2$ 的点的颜色，记录花费，取最小值即可。  
### 代码
```cpp
#include <bits/stdc++.h>

using namespace std;

int cnt[5][40];
int need[5][40];

int main(){
	int n, m;
	cin >> n >> m;
	vector <vector <int> > a(n + 1, vector <int> (n + 1)),
	d(m + 1, vector <int> (m + 1));
	for(int i = 1; i <= m; ++i)
		for(int j = 1; j <= m; ++j)
			cin >> d[i][j];
	for(int i = 1; i <= n; ++i)
		for(int j = 1; j <= n; ++j)
			cin >> a[i][j];
	for(int i = 1; i <= n; ++i)
		for(int j = 1; j <= n; ++j)
			cnt[(i + j) % 3][a[i][j]]++;
	for(int i = 0; i < 3; ++i){
		for(int k = 1; k <= m; ++k){
			for(int j = 1; j <= m; ++j){
				need[i][k] += d[j][k] * cnt[i][j];
			}
		}
	}
	int res = INT_MAX;
	for(int i = 1; i <= m; ++i){
		for(int j = 1; j <= m; ++j){
			if(i == j)
				continue;
			for(int k = 1; k <= m; ++k){
				if(i == k || j == k)
					continue;
				res = min(res, need[0][i] + need[1][j] + need[2][k]);
			}
		}
	}
	cout << res << '\n';
}	
```

---

### 题解 4：题解：AT_abc099_d [ABC099D] Good Grid

- 作者：-吉祥物-（UID 910323）
- 发布时间：2025-08-19 10:32
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/swjlp6f0

~~蒟蒻的第二篇题解~~
# 题目大意
本题要求将一个 $N \times N$ 的网格转化为“好网格”，其中每个格子 $(i, j)$ 的颜色需满足：若两个格子的 $(i+j) \bmod 3$ 值相同，则它们颜色必须一致；若不同，则颜色必须不同。颜色修改的代价由矩阵 $D_{X,Y}$ 给出，表示将颜色 $X$ 改为 $Y$ 所带来的“违和感”。目标是使所有格子的违和感总和最小。
# **核心思路如下：**

1. **格子分类：**  
   根据 $(i+j) \bmod 3$ 的结果，将所有格子划分为三类：0、1、2 类。这样，同一类中的所有格子必须统一为一种颜色，而三类之间颜色互不相同。

2. **预处理修改代价：**  
   定义 $f[s][y]$ 表示将第 $s$ 类（$s=0,1,2$）所有格子统一为颜色 $y$ 所需的总违和感。遍历整个网格，统计每一类中各原始颜色的出现次数，并结合 $D$ 矩阵计算出每类改色的总代价。

3. **枚举最优颜色组合：**  
   遍历所有可能的颜色三元组 $(a, b, c)$，其中 $a$、$b$、$c$ 分别对应三类的目标颜色，且互不相同。计算每种合法组合的总代价 $f[0][a] + f[1][b] + f[2][c]$，从中选取最小值作为最终结果。

::::warning[注意事项]
   - 确保分类正确，即 $(i+j) \bmod 3$ 的计算无误。
   - 颜色组合必须满足三色互异，以满足“好网格”的定义。
   - 时间复杂度方面，遍历网格为 $O(N^2 \cdot C)$，颜色组合枚举为 $O(C^3)$，其中 $C \leq 30$，整体效率在可接受范围内。
   - 总违和感可能高达 $10^8$ 级别，因此应使用 64 位整型（如 `long long`）进行存储，防止溢出。

---

### 题解 5：题解：AT_abc099_d [ABC099D] Good Grid

- 作者：_TwilightSnow_（UID 846041）
- 发布时间：2025-03-31 21:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mh639bus

# AT\_abc099\_d \[ABC099D] Good Grid

~~话说这是绿？~~

## 解法

由题意得，我们就是要将整个矩阵分成三种颜色，求最小代价。

直接设 $f_{0/1/2, k}$ 表示将颜色为 0/1/2 的分组的数全部化为 $k$ 的最小花费，由于 $n$ 和 $m$ 非常小，所以直接暴力枚举即可。最后的答案便是 $\min{f_{0, i} + f_{1, j} + f_{2, k}}(i,j,k = 1 \sim m)(i \ne j \ne k)$。

## 注意事项

十年 OI 一场空，不开 long long 见祖宗。

## 代码

```
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 60;

int n, m;
int d[N][N], f[3][N];

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin >> n >> m; 
	for (int i = 1; i <= m; i++) 
		for (int j = 1; j <= m; j++) 
			cin >> d[i][j];
	
	for (int i = 1; i <= n; i++) 
		for (int j = 1; j <= n; j++) {
			int col = (i + j) % 3, x;
			cin >> x;
			for (int k = 1; k <= m; k++)
				f[col][k] += d[x][k];
		}
	
	int res = 1e18;
	for (int i = 1; i <= m; i++) 
		for (int j = 1; j <= m; j++)
			for (int k = 1; k <= m; k++) 
				if (i != j && j != k && i != k)
					res = min(res, f[0][i] + f[1][j] + f[2][k]);
	cout << res << '\n';
	
	return 0;
}
```

---

### 题解 6：AT_abc099_d

- 作者：smok1ng（UID 663199）
- 发布时间：2024-02-12 16:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d883m5m6

考虑将同色的格子分为一组，共分为 $3$ 组。求出 $3$ 组每组成为每种颜色的错误值，随后枚举每组应当变成哪种颜色即可。

详见代码

code:

```cpp
%:include<bits/stdc++.h>
#define int long long
inline int read()<%
	int s=0;
	int w=1;
	char ch=getchar();
	for(;ch<'0'||ch>'9';ch=getchar())
    	if(ch=='-')
			w=-1;
	for(;ch>='0' and ch<='9';ch=getchar())
		s=s*10+ch-'0';
	return s*w;
%>

void write(int x)<%
	if(x<0)<%
   		putchar('-');
   		x=-x;
	%>
	if(x>9)
    	write(x/10);
	putchar(x%10+'0');
	return;
%>//快读快写自动略过
int n,c;
int d[68][68];
int f[68][10];
int ans=1145141919810;
signed main()<%
  	//freopen(".in","r",stdin);
  	//freopen(".out","w",stdout);
    n=read();
    c=read();
    for(int i=1;i<=c;i++)
        for(int j=1;j<=c;j++)
            d[i][j]=read();
    for(int i=1;i<=n;i++)
        for(int j=1;j<=n;j++){
            int op=(i+j)%3;
            int x=read();
            for(int k=1;k<=c;k++)
                f[k][op]+=d[x][k];//变成某种颜色的错误值
        }
    for(int i=1;i<=c;i++)
        for(int j=1;j<=c;j++)
            for(int k=1;k<=c;k++)
                if(i!=j and i!=k and j!=k)//颜色不能相同
                    ans=std::min(ans,f[i][0]+f[j][1]+f[k][2]);//取最小的错误值
 	write(ans);
    return 0;//撒花
%>

```

---

### 题解 7：AT_abc099_d [ABC099D] Good Grid 题解

- 作者：Walter_Fang（UID 609249）
- 发布时间：2023-08-19 20:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/06bdhnb3

## 大致题意

给定一个 $n\times n$ 的矩阵 $c$，代表初始颜色。我们要给该矩阵重新染色，若 $a+b \equiv c+d \pmod 3$，则格子 $a$ 与格子 $b$ 同色，否则不同色。将格子的颜色从 $i$ 更改成 $j$ 的代价是 $d_{i,j}$。

## 思路/解析

将所有格子分为 $3$ 组，同一组的格子颜色必须相同，不同一组的格子颜色必须不同。先求出每组格子全部变成每种颜色的代价，再枚举 $3$ 组格子分别变成哪 $3$ 种颜色，即可通过本题。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=50,M=3,inf=2e18;
long long n,m,s,x,i,j,k,ans=inf,c[N][N],f[M][N];
int main(){
    cin>>n>>m;
    for(i=1;i<=m;i++)
		for(j=1;j<=m;j++)
			cin>>c[i][j];
    for(i=1;i<=n;i++)
		for(j=1;j<=n;j++){
	        s=(i+j)%3;
	        cin>>x;
	        for(k=1;k<=m;k++)f[s][k]+=c[x][k];
    	}
    for(i=1;i<=m;i++)
        for(j=1;j<=m;j++)
            for(k=1;k<=m;k++)
                if(i!=j&&i!=k&&j!=k)
							ans=min(ans,f[0][i]+f[1][j]+f[2][k]);
    cout<<ans<<'\n';
}
```

---

### 题解 8：GG 题解

- 作者：c_legg（UID 1054383）
- 发布时间：2026-08-13 22:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zyjnf3s4

枚举整数 $s$，然后统计 $i+j=s$ 的点中每个颜色出现的次数，颜色 $x$ 出现 $b_X$ 次。接着对所有 $Y$ 做 $f_{s\bmod 3, Y}\gets f_{s\bmod 3, Y}+\sum_{X=1}^{C}b_X\times D_{X, Y}$。

前面这部分的时间复杂度是 $\Theta(NC^2)$ 的。

然后枚举 $i, j, k$ 使它们互不相等，求出 $f_{0, i}+f_{1, j}+f_{2, k}$ 的最小值，显然它满足题目的要求。

这部分是 $\Theta(C^3)$ 的。

``` cpp
#include <bits/stdc++.h>

const int N(500);

// using pii=std::pair<int, int>;

int n, c;

int d[N+5][N+5];

int a[N+5][N+5];

int b[N+5];

long long f[3][N+5];

void solve() {
    std::cin>>n>>c;
    for(int i(1); i<=c; i++) {
        for(int j(1); j<=c; j++) std::cin>>d[i][j];
    }
    for(int i(1); i<=n; i++) {
        for(int j(1); j<=n; j++) std::cin>>a[i][j];
    }
    for(int s(1); s<=n+n; s++) {
        std::fill(b+1, b+c+1, 0);
        for(int i(1); i<=n; i++) {
            if(1<=s-i && s-i<=n) b[a[i][s-i]]++;
        }
        for(int i(1); i<=c; i++) {
            for(int j(1); j<=c; j++) f[s%3][i]+=d[j][i]*b[j];
        }
    }
    long long ans(1ll<<62);
    for(int i(1); i<=c; i++) {
        for(int j(1); j<=c; j++) {
            if(i==j) continue;
            for(int k(1); k<=c; k++) {
                if(k==i || k==j) continue;
                ans=std::min(ans, f[0][i]+f[1][j]+f[2][k]);
            }
        }
    }
    std::cout<<ans;
}

int main() {
    std::ios::sync_with_stdio(0);
    std::cin.tie(0);
    solve();
    return 0;
}
```

---

### 题解 9：ABC099D 题解

- 作者：minVan（UID 482592）
- 发布时间：2024-02-06 20:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yuilbd5m

**题目大意**

给定一个 $N\times N$ 的矩阵 $c_{i,j}$，值域为 $[1,C]$。再给定一个代价矩阵 $d_{i,j}$ 表示将 $i$ 变为 $j$ 需要花费代价 $d_{i,j}$。

好的矩阵表示对于任意 $i,j,x,y$，如果 $i+j\equiv x+y \pmod 3$，则 $c_{i,j}=c_{x,y}$；否则 $c_{i,j}\neq c_{x,y}$。

现问将 $c$ 变为好的矩阵的最小的代价。

**解题思路**

由于 $\bmod 3$ 只有三种情况，所以最后的 $c$ 恰巧只存在 $3$ 种值，这可以直接枚举。而把 $c_{i,j}$ 变为 $k$，那么 $f_{(i+j)\bmod 3,k}\gets f_{(i+j)\bmod 3,k}+d_{c_{i,j},k}$。

最终答案为：

$$
\min_{i=1}^C\min_{j=1}^C\min_{k=1}^Cf_{0,i}+f_{1,j}+f_{1,k}\ (i,j,k\text{ 互不相同})
$$

**AC 代码，请勿抄袭**

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 505;
int n, c, a[35][35], f[3][35];
signed main() {
  ios::sync_with_stdio(0);
  cin.tie(0), cout.tie(0);
  cin >> n >> c;
  for(int i = 1; i <= c; i++) {
    for(int j = 1; j <= c; j++) {
      cin >> a[i][j];
    }
  }
  for(int i = 1; i <= n; i++) {
    for(int j = 1; j <= n; j++) {
      int tmp = (i + j) % 3, x;
      cin >> x;
      for(int k = 1; k <= c; k++) {
        f[tmp][k] += a[x][k];
      }
    }
  }
  int ans = 1e9;
  for(int i = 1; i <= c; i++) {
    for(int j = 1; j <= c; j++) {
      for(int k = 1; k <= c; k++) {
        if(i != j && j != k && k != i) {
          ans = min(ans, f[0][i] + f[1][j] + f[2][k]);
        }
      }
    }
  }
  cout << ans;
  return 0;
}
```

---

### 题解 10：ABC099D 题解

- 作者：cppcppcpp3（UID 722253）
- 发布时间：2023-05-20 12:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yi9q8tvo

[题目传送门](https://www.luogu.com.cn/problem/AT_abc099_d)。


## Solution

先把每个 $c_{i,j}$ 丢进对应模 $3$ 余数的 vector，然后对这 $3$ 个 vector 求出统一成颜色 $j$ 的错误值。设 $x+y \equiv i\pmod 3$，统一成颜色 $j$ 的错误值为 $w_{i,j}$。枚举互不相等的 $i,j,k$ 为统一成的三种颜色，取 $\min w_{0,i}+w_{1,j}+w_{2,k}$ 即可。 

```cpp
#include<bits/stdc++.h>
#define il inline
#define eb emplace_back
using namespace std;
const int N=505;
const int inf=1e9+7;

il int wrd(){
	int x=0,f=1; char c=getchar();
	while(!isdigit(c)){if(c=='-')f=-1;c=getchar();}
	while(isdigit(c)){x=x*10+c-48;c=getchar();}
	return x*f;
}

int n,m,ans=inf,d[N][N],a[N][N];
vector<int> v[3];

int w[3][N];

main(){
	n=wrd(),m=wrd();
	for(int i=1;i<=m;++i) for(int j=1;j<=m;++j) d[i][j]=wrd();
	for(int i=1;i<=n;++i) for(int j=1;j<=n;++j) a[i][j]=wrd();
	
	for(int i=1;i<=n;++i) for(int j=1;j<=n;++j) v[(i+j)%3].eb(a[i][j]);
	for(int i=0;i<3;++i){
		for(int j=1;j<=m;++j){
			for(int k:v[i]) w[i][j]+=d[k][j];
		}
	}
	
	for(int i=1;i<=m;++i){
		for(int j=1;j<=m;++j){
			if(i==j) continue;
			for(int k=1;k<=m;++k){
				if(i^k && j^k) ans=min(ans,w[0][i]+w[1][j]+w[2][k]);
			}
		}
	}
	return printf("%d",ans),0;
}
```

---

