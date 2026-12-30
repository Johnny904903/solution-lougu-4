# AT_abc228_f [ABC228F] Stamp Game

- 难度：提高+/省选−（difficulty=5）
- 标签：单调队列, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc228_f

## 题目描述

有一个高 $H$ 行、宽 $W$ 列的网格。第 $i$ 行第 $j$ 列的格子记作格子 $(i, j)$。  
对于所有满足 $1 \leq i \leq H$ 且 $1 \leq j \leq W$ 的整数对 $(i, j)$，格子 $(i, j)$ 上写有正整数 $A_{i, j}$。此外，所有格子初始都被涂成白色。

高桥君有一个高 $h_1$ 行、宽 $w_1$ 列的黑色矩形印章，青木君有一个高 $h_2$ 行、宽 $w_2$ 列的白色矩形印章。  
两人将用这些印章和网格进行对战游戏。

首先，高桥君用他的黑色印章在网格上选择一个高 $h_1$ 行、宽 $w_1$ 列的矩形区域，将该区域内的所有格子涂成黑色。  
也就是说，他选择一个满足 $1 \leq i \leq H - h_1 + 1$ 且 $1 \leq j \leq W - w_1 + 1$ 的整数对 $(i, j)$，然后将所有满足 $i \leq r \leq i + h_1 - 1$ 且 $j \leq c \leq j + w_1 - 1$ 的格子 $(r, c)$ 涂成黑色。

接着，青木君用他的白色印章在网格上选择一个高 $h_2$ 行、宽 $w_2$ 列的矩形区域，将该区域内的所有格子涂成白色。  
也就是说，他选择一个满足 $1 \leq i \leq H - h_2 + 1$ 且 $1 \leq j \leq W - w_2 + 1$ 的整数对 $(i, j)$，然后将所有满足 $i \leq r \leq i + h_2 - 1$ 且 $j \leq c \leq j + w_2 - 1$ 的格子 $(r, c)$ 涂成白色。  
此时，如果青木君要涂白的格子已经被高桥君涂黑，则这些格子会被白色覆盖，最终颜色为白色。

如上所述，高桥君和青木君各用一次印章后，所有被涂成黑色的格子上所写整数的总和即为本次游戏的“得分”。高桥君会采取使得分尽可能大的最优策略，青木君会采取使得分尽可能小的最优策略。请你求出最终的游戏得分。

## 输入格式

输入按以下格式从标准输入给出。

> $H$ $W$ $h_1$ $w_1$ $h_2$ $w_2$  
> $A_{1, 1}$ $A_{1, 2}$ $\cdots$ $A_{1, W}$  
> $A_{2, 1}$ $A_{2, 2}$ $\cdots$ $A_{2, W}$  
> $\vdots$  
> $A_{H, 1}$ $A_{H, 2}$ $\cdots$ $A_{H, W}$

## 输出格式

输出在双方都采取最优策略时，游戏的最终得分。

## 样例

### 样例输入 #1

```text
3 4 2 3 3 1
3 1 4 1
5 9 2 6
5 3 5 8
```

### 样例输出 #1

```text
19
```

### 样例输入 #2

```text
3 4 2 3 3 4
3 1 4 1
5 9 2 6
5 3 5 8
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10 10 3 7 2 3
9 7 19 7 10 4 13 9 4 8
10 15 16 3 18 19 17 12 13 2
12 18 4 9 13 13 6 13 5 2
16 12 2 14 18 17 14 7 8 12
12 13 17 12 14 15 19 7 13 15
5 2 16 10 4 6 1 2 7 8
10 14 14 10 9 13 11 4 9 19
16 12 3 19 19 6 2 19 14 20
15 3 19 19 2 10 1 4 3 15
13 20 5 6 19 1 7 17 10 19
```

### 样例输出 #3

```text
180
```

## 提示

## 限制条件

- $2 \leq H, W \leq 1000$
- $1 \leq h_1, h_2 \leq H$
- $1 \leq w_1, w_2 \leq W$
- $1 \leq A_{i, j} \leq 10^9$
- 输入均为整数

## 样例解释 1

游戏过程如下：  
- 开始时，所有格子都是白色。  
- 首先，高桥君用 $2$ 行 $3$ 列的黑色印章，将格子 $(2, 2), (2, 3), (2, 4), (3, 2), (3, 3), (3, 4)$ 共 $6$ 个格子涂成黑色。  
- 然后，青木君用 $3$ 行 $1$ 列的白色印章，将格子 $(1, 4), (2, 4), (3, 4)$ 涂成白色。  
- 最终被涂成黑色的格子为 $(2, 2), (2, 3), (3, 2), (3, 3)$ 共 $4$ 个，因此游戏得分为 $9 + 2 + 3 + 5 = 19$。

## 样例解释 2

青木君用印章后，所有格子都变成白色，游戏得分为 $0$。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：[ABC228F] Stamp Game

- 作者：As_Snow（UID 548999）
- 发布时间：2023-10-30 22:35
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/onkd4ecf

[更好的阅读体验](https://www.cnblogs.com/As-Snow/articles/17799065.html)

## Solution

有显然一点，对于 $h2>h1$ 它的贡献与 $h2=h1$ 是相同的，因此对于 $h2>h1$ 我们令 $h2\gets h1$。对于 $w2$ 和 $w1$ 同理。如此我们使得 $h2\le h1,w2\le w1$。

现在我们设
$$
A_{i,j} = \sum_{x=i-h1+1}^i \sum_{y=j-w1+1}^j a_{i,j}\\
B_{i,j} = \sum_{x=i-h2+1}^i \sum_{y=j-w2+1}^j a_{i,j}\\
$$
分别表示小 A 选择的矩形右下角为 $(i,j)$ 的数的和，小 B 选择的矩形右下角为 $(i,j)$ 的数的和。两数组据可以用二维前缀和快速求得。

那么答案为 
$$
\max_{1\le i\le n,1\le j\le m} \{  A_{i,j}-\max_{\substack{i-h1+1\le x\le i\\j-w1+1\le y\le j}} \{ B_{x,y}\}\}\\
$$

考虑优化求  $\max_{i-h1+1\le x\le i,j-w1+1\le y\le j} \{ B_{x,y}\}$  的过程。

容易发现这是一个二维滑动窗口，用单调队列解即可。



## [Code](https://atcoder.jp/contests/abc228/submissions/47094801)

---

### 题解 2：题解：AT_abc228_f [ABC228F] Stamp Game

- 作者：Jin_2014（UID 1017639）
- 发布时间：2026-11-14 21:12
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/asicub60

## 题意：
在 $H\times W$ 的方格上选 $h_1\times w_1$ 的矩阵，再扣去 $h_2\times w_2$ 的矩阵，求剩下的矩阵权值和最大能是多少。
## 思路：
根据题意，可以发现，后手肯定尽量盖在先手盖的矩阵里的最大一片好，实际边长 $h_2=\min(h_1,h_2),w_2=\min(w_1,w_2)$ 。

于是我们定义 $x$ 为以右下角为 $(i,j)$，且满足 $(h_1\le i\le H, w_1\le j\le W)$ 的矩阵权值和，用二维前缀和可以快速求出 $x$。

我们再枚举在矩阵内，小矩阵的右下角。定义 $y$ 为以右下角为 $(ii,jj)$，且满足$(i-h_1+h_2\le ii\le i,j-w_1+w_2\le jj\le j)$ 的矩阵权值最大和，用二维前缀和也能快速求出。

有了上述理论基础，可以打出一个 $O(n^4)$ 的暴力。
:::info[Code1]
```cpp
#include<bits/stdc++.h>
using namespace std;
long long read()
{
	long long x=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9')
	{
		if(c=='-')f=-f;
		c=getchar();
	}
	while(c>='0'&&c<='9')
	{
		x=(x<<1)+(x<<3)+(c^48);
		c=getchar();
	}
	return x*f;
}
void write(long long x)
{
	if(x<0)
	{
		putchar('-');
		x=-x;
	}
	if(x>9)write(x/10);
	putchar('0'+x%10);
}
long long ans,n,m,h1,h2,w1,w2,a[1005][1005];
int main()
{
	n=read();m=read();h1=read();w1=read();h2=read();w2=read();
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			int x=read();
			a[i][j]=a[i-1][j]+a[i][j-1]-a[i-1][j-1]+x;
		}
	}
	h2=min(h2,h1);w2=min(w2,w1);
	for(int i=h1;i<=n;i++)
	{
		for(int j=w1;j<=m;j++)
		{
			long long maxn=0,x=a[i][j]-a[i-h1][j]-a[i][j-w1]+a[i-h1][j-w1];
			for(int ii=i-h1+h2;ii<=i;ii++)
			{
				for(int jj=j-w1+w2;jj<=j;jj++)
				{
					long long y=a[ii][jj]-a[ii-h2][jj]-a[ii][jj-w2]+a[ii-h2][jj-w2];
					maxn=max(maxn,y);
				}
			}
			ans=max(ans,x-maxn);
		}
	}
	write(ans);
	return 0;
}
```
:::
然后我们可以发现能预处理出每一列的最大 $h_2\times w_2$ 矩阵权值。

什么意思呢？我们可以定义 $f[i][j]$ 为大矩阵右下角为 $i,j$ ，且小矩阵右下角在第 $j$ 列的权值最大值。  
显然只要维护一个长度最大为 $h_1-h_2+1$ 的滑动窗口就能求出每个 $f[i][j]$ 了。

最后求答案的时候只要枚举大矩阵的每列最大 $f[i][j]$ 即可。这样就得出一个 $O(n^3)$ 的算法了。
:::info[Code2]
```cpp
#include<bits/stdc++.h>
using namespace std;
long long read()
{
	long long x=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9')
	{
		if(c=='-')f=-f;
		c=getchar();
	}
	while(c>='0'&&c<='9')
	{
		x=(x<<1)+(x<<3)+(c^48);
		c=getchar();
	}
	return x*f;
}
void write(long long x)
{
	if(x<0)
	{
		putchar('-');
		x=-x;
	}
	if(x>9)write(x/10);
	putchar('0'+x%10);
}
long long ans,n,m,h1,h2,w1,w2,a[1005][1005],f[1005][1005],s[1005][1005];
deque<int>q[1005];
int main()
{
	n=read();m=read();h1=read();w1=read();h2=read();w2=read();
	h2=min(h2,h1);w2=min(w2,w1);
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			a[i][j]=read();
			s[i][j]=s[i-1][j]+s[i][j-1]-s[i-1][j-1]+a[i][j];
			a[i][j]=s[i][j]-s[i-h2][j]-s[i][j-w2]+s[i-h2][j-w2];
		}
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			while(!q[j].empty()&&a[q[j].back()][j]<=a[i][j])q[j].pop_back();
			q[j].push_back(i);
			if(!q[j].empty()&&i-q[j].front()+1>h1-h2+1)q[j].pop_front();
			f[i][j]=a[q[j].front()][j];
		}
	}
	for(int i=h1;i<=n;i++)
	{
		for(int j=w1;j<=m;j++)
		{
			long long maxn=0,x=s[i][j]-s[i-h1][j]-s[i][j-w1]+s[i-h1][j-w1];
			for(int k=j-w1+w2;k<=j;k++)maxn=max(maxn,f[i][k]);
			ans=max(ans,x-maxn);
		}
	}
	write(ans);
	return 0;
}
```
:::
最后我们还能发现，$f$ 数组还能再滑动窗口快速求最大，这样我们就得到了最终的 $O(n^2)$ 代码。
:::info[Code3]
```cpp
#include<bits/stdc++.h>
using namespace std;
long long read()
{
	long long x=0,f=1;
	char c=getchar();
	while(c<'0'||c>'9')
	{
		if(c=='-')f=-f;
		c=getchar();
	}
	while(c>='0'&&c<='9')
	{
		x=(x<<1)+(x<<3)+(c^48);
		c=getchar();
	}
	return x*f;
}
void write(long long x)
{
	if(x<0)
	{
		putchar('-');
		x=-x;
	}
	if(x>9)write(x/10);
	putchar('0'+x%10);
}
long long ans,n,m,h1,h2,w1,w2,a[1005][1005],f[1005][1005],s[1005][1005];
deque<int>q[1005];
int main()
{
	n=read();m=read();h1=read();w1=read();h2=read();w2=read();
	h2=min(h2,h1);w2=min(w2,w1);
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			a[i][j]=read();
			s[i][j]=s[i-1][j]+s[i][j-1]-s[i-1][j-1]+a[i][j];
			a[i][j]=s[i][j]-s[i-h2][j]-s[i][j-w2]+s[i-h2][j-w2];
		}
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=m;j++)
		{
			while(!q[j].empty()&&a[q[j].back()][j]<=a[i][j])q[j].pop_back();
			q[j].push_back(i);
			if(!q[j].empty()&&i-q[j].front()+1>h1-h2+1)q[j].pop_front();
			f[i][j]=a[q[j].front()][j];
		}
	}
	for(int i=1;i<=m;i++)
		while(!q[i].empty())q[i].pop_back();
	for(int i=h1;i<=n;i++)
	{
		for(int j=1;j<w1;j++)
		{
			while(!q[i].empty()&&f[i][q[i].back()]<f[i][j])q[i].pop_back();
			q[i].push_back(j);
		}
		for(int j=w1;j<=m;j++)
		{
			while(!q[i].empty()&&f[i][q[i].back()]<f[i][j])q[i].pop_back();
			q[i].push_back(j);
			if(!q[i].empty()&&j-q[i].front()+1>w1-w2+1)q[i].pop_front();
			long long x=s[i][j]-s[i-h1][j]-s[i][j-w1]+s[i-h1][j-w1];
			ans=max(ans,x-f[i][q[i].front()]);
		}
	}
	write(ans);
	return 0;
}
```
:::

---

