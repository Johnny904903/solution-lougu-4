# AT_abc018_3 [ABC018C] 菱型カウント

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc018_3

## 题目描述

有一个纵向 $R$ 行、横向 $C$ 列的矩形区域。从上往下第 $i$ 行（$1 \leq i \leq R$）、从左往右第 $j$ 列（$1 \leq j \leq C$）的格子称为格子 $(i, j)$。这些格子中有一些被涂成黑色，其他格子被涂成白色。

另外，给定一个整数 $K$。

现在，考虑进行如下操作，将一些格子涂成绿色。该操作只进行一次。

- 对于某一整数对 $x$（$K \leq x \leq R-K+1$）、$y$（$K \leq y \leq C-K+1$），对于所有满足 $|i-x|+|j-y| \leq K-1$ 的格子 $(i, j)$，如果该格子原本是白色，则在本次操作中被涂成绿色。对于所有满足 $|i-x|+|j-y| \geq K$ 的格子，则不会被涂成绿色。

问满足上述条件的绿色涂色方法有多少种。这里的“涂色方法”指的是哪些格子被涂成了哪种颜色的组合，不考虑涂色的顺序。

## 输入格式

输入以如下格式从标准输入读入。

> $R$ $C$ $K$  
> $s_1$  
> $s_2$  
> $\vdots$  
> $s_R$

- 第 $1$ 行包含三个整数 $R$（$3 \leq R \leq 500$）、$C$（$3 \leq C \leq 500$）、$K$（$2 \leq K \leq 500$），表示矩形区域有 $R$ 行 $C$ 列，$K$ 是题目中给定的整数。
- 接下来的 $R$ 行，每行一个长度为 $C$ 的字符串 $s_i$。字符串 $s_i$ 仅由 `o` 和 `x` 两种字符组成，$s_i$ 的第 $j$ 个字符为 `o` 表示格子 $(i, j)$ 是白色，`x` 表示格子 $(i, j)$ 是黑色。

## 输出格式

请输出绿色涂色方法的总数，输出一行，末尾需换行。

## 样例

### 样例输入 #1

```text
4 5 2
xoooo
oooox
ooooo
oxxoo
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
4 5 2
ooooo
oxoox
oooox
oxxoo
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
8 6 3
oooooo
oooooo
oooooo
oooooo
oxoooo
oooooo
oooooo
oooooo
```

### 样例输出 #3

```text
4
```

## 提示

## 部分分

本题设有部分分。

- 对于满足 $R \leq 50$ 且 $C \leq 50$ 的数据集 1，答对可获得 $30$ 分。

## 样例解释 1

有如下 $3$ 种情况（`o` 表示白色格子，`x` 表示黑色格子，`\*` 表示绿色格子）：

x\*ooo  
\*\*\*oxo  
\*ooooxxoo  

xo\*ooo  
\*\*\*xoo  
\*oooxxoo  

xoooooo  
\*xoo\*\*\*  
oxx\*o

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：AT_abc018_3 [ABC018C] 菱型カウント

- 作者：Rigel（UID 602458）
- 发布时间：2024-10-18 16:05
- 点赞：21
- 原文链接：https://www.luogu.com.cn/article/724nt51f

## 思路

考虑旋图。

将 $(i,j)$ 旋转至 $(i+j-1,n-i+j)$。稍做处理后，统计前缀和即可。

时间复杂度为 $\mathcal{O}(n^2)$，拿下此题最优解。[link](https://www.luogu.com.cn/record/list?pid=AT_abc018_3&orderBy=1&status=&page=1)。

## 代码

```cpp
#include<bits/stdc++.h>
#define maxn 510
#define maxN 1010
using namespace std;
int n,m,k,mx,N,a[maxn][maxn],b[maxN][maxN],f[maxN][maxN],vis[maxN][maxN],ans;
inline int read(){
	int ret=0,f=1;char ch=getchar();
	while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
	while(ch>='0'&&ch<='9')ret=ret*10+(ch&15),ch=getchar();
	return ret*f;
}
signed main(){
	n=read(),m=read(),k=read()-1;
	mx=max(n,m),N=(mx<<1)-1;
	for(int i=1;i<=mx;i++)for(int j=1;j<=mx;j++)a[i][j]=1;
	for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)b[i][j]=1;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			char ch=getchar();
			while(ch!='x'&&ch!='o')ch=getchar();
			a[i][j]=(ch=='x');
		}
	}
	for(int i=1;i<=mx;i++)for(int j=1;j<=mx;j++)b[i+j-1][n-i+j]=a[i][j],vis[i+j-1][n-i+j]=1;
	for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)if(vis[i-1][j]&&vis[i][j-1]&&vis[i+1][j]&&vis[i][j+1])b[i][j]=0; 
	for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)f[i][j]=f[i-1][j]+f[i][j-1]-f[i-1][j-1]+b[i][j];
	for(int i=k+1;i<=N-k;i++){
		for(int j=k+1;j<=N-k;j++){
			if(!vis[i][j])continue;
			int w=f[i+k][j+k]-f[i-k-1][j+k]-f[i+k][j-k-1]+f[i-k-1][j-k-1];
			if(!w)ans++;
		}
	}
	printf("%d\n",ans);
	return 0;
}
```

---

### 题解 2：题解：AT_abc018_3 [ABC018C] 菱型カウント

- 作者：Evelyn_Morey（UID 1059074）
- 发布时间：2024-03-15 17:13
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/2qrfw0ph

## 题意理解

给定一个 $R$ 行 $C$ 列的字符矩阵，求有多少个字符 $(x,y)$ 满足以下要求：

1、$k \le x \le R-k+1$。

2、$k \le y \le C-k+1$。

3、设别的点到这个点的曼哈顿距离为 $d$，则所有 $d \le K-1$ 的点都是 $o$。

## 前置芝士：曼哈顿距离

首先，我们要搞清楚：什么是**曼哈顿距离**？

很简单，就是两个点的横坐标之差的绝对值加上纵坐标之差的绝对值，如果设两个点分别为 $(x_{1},y_{1})$ 和 $(x_{2},y_{2})$，那么式子就是：

$$|x_{1}-x_{2}|+|y_{1}-y_{2}|$$

用 c++ 则为：

`abs(1x-2x)+abs(1y-2y)`

其中，`abs` 为绝对值函数，如果你想手写，你可以这么写：

```cpp
int abs(int x){
  if(x<0)return (-x);
  return x;
```

用三目运算符化简为：

```cpp
int abs(int x){
  return (x<0?(-x):x);
}
```

知道了曼哈顿距离是什么，我们就可以做题了。

## 题目思路

我想了一种容易被卡的方法，但是它却真真实实地过了这道题：记录下所有 $x$ 点在哪里，然后再一个一个地跟 $k \le x \le R-k+1$ 且 $k \le y \le C-k+1$ 里的 $o$ 点进行运算，如果有一个 $x$ 点与这个 $o$ 点的曼哈顿距离 $\le K-1$，那么这个点就不会产生任何贡献，否则答案 $+1$。这样的话，复杂度有可能被卡到 $O(RCK^2)$，但是这种方法最长的一个测试点用了 $1.78s$，并没有超时（~~喜提最劣解~~）。

## AC 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,k,x,y,ans,flag,a[510][510],blackx[250010],blacky[250010],num;
char opt;
int main(){
	cin>>n>>m>>k;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=m;j++){
			cin>>opt;
			if(opt=='o')a[i][j]=0;
			else a[i][j]=1,blackx[++num]=i,blacky[num]=j;
		}
	}
	for(int i=k;i<=n-k+1;i++){
		for(int j=k;j<=m-k+1;j++){
			flag=0;
			if(a[i][j]==1)continue;
			for(int l=1;l<=num;l++)if(abs(blackx[l]-i)+abs(blacky[l]-j)<k){flag=1;break;}
			if(!flag)ans++;
		}
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 3：题解：AT_abc018_3 [ABC018C] 菱型カウント

- 作者：_acat_（UID 675646）
- 发布时间：2025-11-15 22:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ixoe8fmb

## 思路
显然，对于每个 $x$，$y$，如果暴力解决满足 $\left|i - x \right| + \left|j - y \right| \le k - 1$ 的格子 $(i,j)$ 是否为 `o`，时间复杂度为 $O(rck^2)$，显然会 T。

不妨为每个格子 $(i,j)$ 维护以下两种数组：

- $above_{i,j}$：格子 $(i,j)$ 及其上方连续的 `o` 的数量。
- $below_{i,j}$：格子 $(i,j)$ 及其下方连续的 `o` 的数量。

在判断每个 $x$，$y$ 时，只需确认与 $x$ 同行的 $2k + 1$ 个 $above$ 和 $below$ 数值即可，时间复杂度为 $O(RCK)$。

## Code：

```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
int ans = 0;
int r, c, k;
int main(){
	cin >> r >> c >> k;
	vector<string> s(r);
	for(int i = 0; i <= r; i++){
        cin >> s[i];
    }
	vector<vector<int>> above(r, vector<int>(c, 0));
	vector<vector<int>> below(r, vector<int>(c, 0));
	for(int i = 0; i < c; i++){
		int cnt = 0;
		for(int j = 0; j < r; j++){
			if(s[j][i] == 'x'){
                cnt = 0;
            }
			else{
                cnt++;
            }
			above[j][i] = cnt;
		}
	}
 
	for(int i = 0; i < c; i++){
		int cnt = 0;
		for(int j = r - 1; j > 0; j--){
			if(s[j][i] == 'x') {
                cnt = 0;
            }
            else {
                cnt++;
            }
            below[j][i] = cnt;
		}
	}
	for(int i = k - 1; i <= r - k; i++){
		for(int j = k - 1; j <= c - k; j++){
			bool ok = 1;
			for(int u = j - k + 1; u <= j; u++){
				if(above[i][u] < (u - (j - k)) || below[i][u] < (u - (j - k))){
					ok = 0;
					break;
				}
			}
			for(int u = j + 1; u <= j + k - 1; u++){
				if(above[i][u] < (j + k - u) || below[i][u] < (j + k - u)){
					ok = 0;
					break;
				}
			}
			if(ok){
                ans++;
            }
        }
	}
	cout << ans;
    return 0;
}
```

---

### 题解 4：题解 ABC018C菱形计数

- 作者：shiyihang（UID 221855）
- 发布时间：2023-02-15 18:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j6gj287n

### 题意

- 给出 $R$ 行 $C$ 列的字符矩阵。
- 求在中心 $R - 2\times K$ 行 $C - 2\times K$ 列中
满足和最近的 `x` 字符的曼哈顿距离超过 $K$ 的位置个数。
- 对于 $30$ 分的数据，$3 \le R,C \le 50$。
- 对于全部的数据，$3 \le R,C \le 500$ 且 $2 \le K \le 500$。

### 做法分析

#### 部分分

首先考虑部分分做法。显然，可以对于每个在中心 $R - 2\times K$ 行 $C - 2\times K$ 列的字符都进行搜索，查找周围 $K - 1$ 格曼哈顿距离内是否有 `x` 字符，若无则对答案产生贡献。

该做法时间复杂度为 $O(RCK^2)$，可以拿到 $30$ 分的部分分。  
代码实现较为容易，故不再展开。

#### 正解

搜索算法效率不足以通过全部数据，考虑是否可以以空间换时间。

对于矩阵中的每一个点，我们可以统计其上方和下方有多少 `o` 字符。  
假设一个点可以对答案产生贡献，则需要在以该点为中心的、半径为 $K - 1$ 的菱形范围内都为 `o` 字符。  
显然，我们可以从左向右依次遍历我们统计的数组，如果有一个位置上方或下方 `o` 字符数量不足该位置应有的量，则该点无法对答案产生贡献，可以直接跳过。

该做法时间复杂度为 $O(RCK)$，即使常数较大也仍能通过全部数据。

另外，需要注意此题距离范围为 $1$ 至 $K - 1$，并非常见的 $1$ 至 $K$。

AC 代码如下：

```cpp
#include <algorithm>
#include <cstdio>
#include <iostream>
using namespace std;
int r, c;
int k;
char mp[505][505];
int s[505][505][2]; 
// s[i][j][0]表示第i行第j列位置上方（包括自己）有几个o
// s[i][j][1]表示第i行第j列位置下方（包括自己）有几个o
int ans;
int main()
{
    cin >> r >> c >> k;
    for (int i = 1; i <= r; ++i) {
        cin >> (mp[i] + 1);
    }
    for (int i = 1; i <= r; ++i) {
        for (int j = 1; j <= c; ++j) {
            s[i][j][0] = mp[i][j] == 'o' ? s[i - 1][j][0] + 1 : 0;
        }
    }
    for (int i = r; i >= 1; --i) {
        for (int j = 1; j <= c; ++j) {
            s[i][j][1] = mp[i][j] == 'o' ? s[i + 1][j][1] + 1 : 0;
        }
    }
    for (int i = k; i <= r - k + 1; ++i) {
        for (int j = k; j <= c - k + 1; ++j) {
            int flg = 1; 
            // flg表示当前位置是否对答案产生贡献
            for (int l = j - k + 1, cnt = 0; l < j + k; ++l) { 
                // cnt表示在l这一列上向上和向下至少应该有几个o
                if (l <= j) {
                    ++cnt;
                }
                else {
                    --cnt;
                }
                if (s[i][l][0] < cnt || s[i][l][1] < cnt) {
                    flg = 0;
                    break;
                }
            }
            ans += flg;
        }
    }
    cout << ans << endl;
    return 0;
}

```

PS：此题综合难度较易，建议降黄。

---

