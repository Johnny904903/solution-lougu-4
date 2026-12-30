# AT_arc008_3 [ARC008C] THE☆たこ焼き祭り2012

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：65536 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc008_3

## 题目描述

为了让大家了解章鱼烧的美味，章鱼烧店决定举办试吃活动。  
然而，高桥社长希望让更多人品尝到章鱼烧，于是提议将试吃活动与祭典“THE☆たこ焼き祭り2012”合并举办。高桥社长提出的“THE☆たこ焼き祭り2012”试吃活动内容如下：

会场上共有 $N$ 个人，包括你和所有参加者。你手上有 $N$ 个章鱼烧，需要让每个人都能分到 $1$ 个。  
由于会场很大，你必须通过投掷的方式分发章鱼烧。仅靠你一人分发太辛苦，因此参与者也可以帮忙：他们收到章鱼烧后，也可以继续投掷给其他人。  
你和每位参与者每人只有一根牙签，因此同一时刻只能投掷一个章鱼烧，且每次投掷后需要等待 $1$ 秒才能再次投掷。接收方可以随时接收任意数量的章鱼烧。  
此外，你和参与者都不能移动位置。  
由于参与者中有大人也有小孩，每个人能接住章鱼烧的最大速度有限，投掷者的最大投掷速度也有限。投掷出去的章鱼烧速度不会衰减，能以恒定速度到达接收者。

希望大家能尽快吃到新鲜出炉的章鱼烧，请你计算将章鱼烧分发给所有人所需的最短时间。

输入以如下格式从标准输入给出：  
$N$  
$x_0$ $y_0$ $t_0$ $r_0$  
$x_1$ $y_1$ $t_1$ $r_1$  
$\vdots$  
$x_{N-1}$ $y_{N-1}$ $t_{N-1}$ $r_{N-1}$

- 输入共 $N+1$ 行。
- 第 $1$ 行为整数 $N$，表示包括你在内的总人数，$1 \leq N \leq 1000$。
- 第 $2$ 行为你的信息，$x_0$、$y_0$ 表示你的位置坐标（$-10000 \leq x_0, y_0 \leq 10000$），$t_0$ 表示你能投掷的最大速度（$3 \leq t_0 \leq 340$），$r_0$ 表示你能接收的最大速度（$3 \leq r_0 \leq 340$）。
- 第 $i+2$ 行（$1 \leq i \leq N-1$）为第 $i$ 个参与者的信息，$x_i$、$y_i$ 表示其位置坐标（$-10000 \leq x_i, y_i \leq 10000$），$t_i$ 表示其能投掷的最大速度（$3 \leq t_i \leq 340$），$r_i$ 表示其能接收的最大速度（$3 \leq r_i \leq 340$）。
- 给定的速度单位为每秒。
- 不会有两个人站在同一位置。

请输出将章鱼烧分发给所有人所需的最短时间（秒）。  
输出仅包含整数或小数，绝对误差或相对误差至少有一方不超过 $10^{-6}$ 即可。  
最后请输出换行符。

## 输入格式

第一行：一个整数 $N$，表示总人数（包括你自己）。  
接下来 $N$ 行，每行四个整数 $x_i$ $y_i$ $t_i$ $r_i$，分别表示第 $i$ 个人的位置坐标、最大投掷速度和最大接收速度。

## 输出格式

输出一个实数，表示分发完所有章鱼烧所需的最短时间。  
输出需满足绝对误差或相对误差至少有一方不超过 $10^{-6}$。  
最后输出换行。

## 提示

- 你和每位参与者每次只能投掷一个章鱼烧，且投掷后需等待 $1$ 秒才能再次投掷。
- 章鱼烧可以通过多次传递到达最终接收者。
- 投掷速度不能超过投掷者的最大速度，也不能超过接收者的最大可接收速度。
- 章鱼烧在空中飞行的速度恒定，不会衰减。
- 你和参与者都不能移动。
- 需要让每个人都分到一个章鱼烧。
- 只要所有人都收到章鱼烧即可，所需时间取决于最后一个人收到章鱼烧的时间。

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：AT_arc008_3 题解

- 作者：ikunTLE（UID 890515）
- 发布时间：2024-12-19 22:14
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/hsdqqjea

[题目传送门](https://www.luogu.com.cn/problem/AT_arc008_3)

### 思路

不难想到可以用**最短路**解决此题。

本题中可以将每个人当作一个点，将两个人传递小丸子所需时间建成边权，做最短路即可。

由于 $N\le10^3$，考虑 Floyd，时间复杂度 $\mathcal{O}(N^3)$，可以通过此题。

**AC CODE**

```cpp
#include<bits/stdc++.h>
using namespace std;
int read(){int x=0;char f=1,ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}while(ch>='0'&&ch<='9')x=x*10+ch-'0',ch=getchar();return x*f;}
const int N=1e3+10;
int x[N],y[N],t[N],r[N];
double f[N][N];
int main(){
	int n=read();
	for(int i=1;i<=n;++i)
		x[i]=read(),y[i]=read(),t[i]=read(),r[i]=read();
	for(int i=1;i<=n;++i)
		for(int j=1;j<=n;++j)
			f[i][j]=sqrt((x[i]-x[j])*(x[i]-x[j])+(y[i]-y[j])*(y[i]-y[j]))/min(t[i],r[j]);
	for(int k=1;k<=n;++k)
		for(int i=1;i<=n;++i)
			for(int j=1;j<=n;++j)
				f[i][j]=min(f[i][j],f[i][k]+f[k][j]);
	sort(f[1]+1,f[1]+n+1);
	double ans=0;
	for(int i=2;i<=n;++i)
		ans=max(ans,f[1][i]+n-i);
	printf("%.12lf\n",ans);
	return 0;
}
```

---

### 题解 2：题解：AT_arc008_3 [ARC008C] THE☆たこ焼き祭り2012

- 作者：Zheng_iii（UID 938374）
- 发布时间：2024-12-20 21:02
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0bn5fby3

## 思路
看到 $ N \leq 1000$，我们立马想到 Floyd，把每个人都当作点，把传递小丸子所需的时间当作边权去建边。

最后直接跑一遍 Floyd 就好了。

## AC 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
const int N = 1e3+10;
int x[N],y[N],t[N],r[N],n;
double dis[N][N],res;

inline void floyd(){
	for (int k = 1; k <= n; k++){
		for (int i = 1; i <= n; i++){
			for (int j = 1; j <= n; j++){
				dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j]);
			}
		}
	}
}
int main(){
	// freopen("text.in","r",stdin);
	// freopen("text.out","w",stdout);
	ios::sync_with_stdio(0),cout.tie(0),cin.tie(0);
	cin>>n;
	for(int i = 1;i <= n;i++){
		cin>>x[i]>>y[i]>>t[i]>>r[i];
	}
	for(int i = 1;i <= n;i++){
		for(int j = 1;j <= n;j++){
			dis[i][j] = sqrt((x[i] - x[j]) * (x[i] - x[j]) + (y[i] - y[j]) * (y[i] - y[j])) / min(t[i], r[j]);
		}
	}
	floyd();
	sort(dis[1]+1,dis[1]+1+n);
	for(int i = 2;i <= n;i++){
		res = max(res,dis[1][i]+n-i);
	}
	cout<<fixed<<setprecision(6)<<res;
	return 0;
}
```

---

### 题解 3：AT279 THE☆たこ焼き祭り2012

- 作者：_xbn（UID 468175）
- 发布时间：2021-05-05 09:07
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vaaxvpnp

[题目](https://www.luogu.com.cn/problem/AT279)

由于数据范围很小，我们可以考虑建边直接跑 floyd ，对于每一对丸子建一条双向边。

边权为两个点的距离，然后直接跑最短路即可。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1002,INF = 1<<30;
double d[N][N];
double x[N], y[N], t[N], r[N];
int n;
int main()
{
	cin >> n;
	for(int i=0; i<n; i++) 
	{
	   cin >> x[i] >> y[i] >> t[i] >> r[i];
	}
	for(int i=0; i<n; i++)
	{
		for(int j=0; j<n; j++)
		{
				double dx = x[i] - x[j];
				double dy = y[i] - y[j];
				d[i][j] = sqrt(dx*dx + dy*dy) / min(t[i], r[j]);
		}
	}
	for(int k=0; k<n; k++)
		for(int i=0; i<n; i++)
			for(int j=0; j<n; j++)
				d[i][j] = min(d[i][j], d[i][k] + d[k][j]);

	double ret = 0;
	sort(d[0], d[0]+n);
	for(int i=1; i<n; i++)
	{
		ret = max(ret, d[0][i]+(n-1-i));
	}
	printf("%.6f\n", ret);
}
```

---

### 题解 4：题解：AT_arc008_3 [ARC008C] THE☆たこ焼き祭り2012

- 作者：InversionShadow（UID 672281）
- 发布时间：2024-07-15 22:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ytrf1vga

什么远古题，$n\le 10^3$ 为什么题解区全是弗洛伊德跑的？

显然可以把两个人看做两个点，两个点直接的边权容易算出。考虑 $n\le 10^3$，所以就可以 SPFA 跑了。

```cpp
#include <bits/stdc++.h>
#define int long long

using namespace std;

const int N = 1e6 + 100;

int n, head[N], tot;
double x[N], y[N], t[N], r[N], ans, dis[N];
bool vis[N];

struct Node {
	int to, nxt;
	double w;
} e[N];

void add(int x, int y, double w) {
	e[++tot].to = y;
	e[tot].nxt = head[x];
	e[tot].w = w;
	head[x] = tot;
}

void spfa() {
	for (int i = 1; i <= n; i++) {
		dis[i] = 10000000000.0;
	}
	queue<int> q;
	q.push(1);
	dis[1] = 0;
	vis[1] = 1;
	while (!q.empty()) {
		int u = q.front();
		q.pop();
		vis[u] = 0;
		for (int i = head[u]; i; i = e[i].nxt) {
			int v = e[i].to;
			if (dis[v] > dis[u] + e[i].w) {
				dis[v] = dis[u] + e[i].w;
				if (!vis[v]) {
					vis[v] = 1;
					q.push(v);
				}
			}
		}
	}
}

signed main() {
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> x[i] >> y[i] >> t[i] >> r[i];
	}
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= n; j++) {
			add(i, j, 1.0 * sqrt(1.0 * (x[i] - x[j]) * (x[i] - x[j]) + (y[i] - y[j]) * (y[i] - y[j])) / min(t[i], r[j]));
		}
	}
	spfa();
	sort(dis + 1, dis + n + 1);
	for (int i = 2; i <= n; i++) {
		ans = max(ans, dis[i] + (n - i));
	}
	cout << fixed << setprecision(10) << ans;
	return 0;
}
```

然后就是最优解力！

---

### 题解 5：[ARC008C] THE☆たこ焼き祭り2012 题解

- 作者：Tjaweiof（UID 550933）
- 发布时间：2023-12-27 07:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lhgrufo1

# AT_arc008_3 题解
[题目传送门](https://www.luogu.com.cn/problem/AT_arc008_3)

因为数据范围较小，考虑 Floyd。把每个人看成一个节点，传递章鱼小丸子需要的时间看成边权。然后遍历每个人，找到最晚拿到章鱼小丸子的人，输出他拿到的时间即可。

## Code
```cpp
#include <bits/stdc++.h>
using namespace std;
int n;
double dist[1001][1001], x[1001], y[1001], t[1001], r[1001], ans;
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++){
		cin >> x[i] >> y[i] >> t[i] >> r[i];
    }
	for (int i = 1; i <= n; i++){
		for (int j = 1; j <= n; j++){
			dist[i][j] = sqrt((x[i] - x[j]) * (x[i] - x[j]) + (y[i] - y[j]) * (y[i] - y[j])) / min(t[i], r[j]);
		}
	}
	for (int k = 1; k <= n; k++){
		for (int i = 1; i <= n; i++){
			for (int j = 1; j <= n; j++){
				dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
			}
		}
	}
	sort(dist[1] + 1, dist[1] + 1 + n);
	for (int i = 2; i <= n; i++){
		ans = max(ans, dist[1][i] + (n - i));
	}
	cout << fixed << setprecision(10) << ans;
	return 0;
}
```

---

### 题解 6：AT279 THE☆たこ焼き祭り2012

- 作者：miraculously（UID 311266）
- 发布时间：2021-05-05 09:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1xsf0w79

分析：

这道题要求所有人拿到章鱼丸的最小时间，那就把每个人的传递时间当成权值，跑一遍最短路，然后求最后一个收到章鱼丸的时间就好了，因为数据范围不大，所以可以用 Floyd 过这道题。

代码如下（有注释）：

```cpp
#include<bits/stdc++.h>
using namespace std;
double d[1001][1001];//d数组存第i个人直接到第j个人的时间
double x[1001],y[1001],t[1001],r[1001];
int main()
{
	int n;
	scanf("%d",&n);
	for(int i=1;i<=n;i++)
	scanf("%lf%lf%lf%lf",&x[i],&y[i],&t[i],&r[i]);
	for(int i=1;i<=n;i++)//预处理时间
	for(int j=1;j<=n;j++)
	{
		double tx=x[i]-x[j];
		double ty=y[i]-y[j];
		d[i][j]=sqrt(tx*tx+ty*ty)/min(t[i],r[j]);//速度为第i个人扔出速度和第j个人接收速度的最小值
	}
	for(int k=1;k<=n;k++)
	for(int i=1;i<=n;i++)
	for(int j=1;j<=n;j++)
	d[i][j]=min(d[i][j],d[i][k]+d[k][j]);//Floyd
	sort(d[1]+1,d[1]+n+1);//将第1个人到第j个人的最短时间排序
	double ans=0.00;
	for(int i=2;i<=n;i++)//必须从第2个开始不然会错
	ans=max(ans,d[1][i]+(n-i));//加上(n-i)是因为每投一次都要隔一秒再投
	printf("%.6lf",ans);
}
```

---

### 题解 7：AT_arc008_3题解

- 作者：maple_trees_112（UID 739948）
- 发布时间：2023-10-13 09:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vmytyyzo

这道题是一道 Floyd。

我第一次看以为用 dijkstra，然后发现题解区里边全是 Floyd。我当时十分纳闷，就这数据范围居然能过？当我打出来后，发现样例中似乎有负环，吓得我赶紧重构代码。

所以我总结出一个道理，要学会看清样例，不要盲目迷恋 dijkstra。

Floyd yyds。

## 思路

可以把一个人看成一个点，然后跑一遍这个图即可。

送上代码

```cpp
#include <bits/stdc++.h>
using namespace std;
const int maxn = 1010;
double f[maxn][maxn];
double x[maxn],y[maxn],t[maxn],r[maxn];
int n;
int main()
{
	cin>>n;
	for(int i = 0;i < n;i++) 
	{
	   cin>>x[i]>>y[i]>>t[i]>>r[i];
	}
	for(int i = 0;i < n;i++)
	{
		for(int j = 0;j < n;j++)
		{
			double fx = x[i] - x[j];
			double fy = y[i] - y[j];
			f[i][j] = sqrt(fx * fx + fy * fy) / min(t[i], r[j]);
		}
	}
	for(int i = 0;i < n;i++)
	{
		for(int j = 0;j < n;j++)
		{
			for(int k = 0;k < n;k++)
			{
				f[j][k] = min(f[j][k], f[j][i] + f[i][k]);
			}
		}
	}
	double ans = 0;
	sort(f[0],f[0] + n);
	for(int i = 1;i <= n - 1;i++)
	{
		ans = max(ans, f[0][i] + (n - 1 - i));
	}
	cout<<fixed<<setprecision(6)<<ans;
}
```

---

### 题解 8：AT279 题解

- 作者：_zexal_（UID 754856）
- 发布时间：2022-08-06 20:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l72o1hmt

## 前言
如果你是因为题面的问题而看向题解，那么请点击这个链接，这里有已经修改好的[题面](https://www.luogu.com.cn/paste/xetemnsh)。
## 思路
我们不妨把每个人看成一个个点，传递时间就是点到点之间的权值，然后我们跑一遍最短路即可。由于数据比较水（~~我随便随便打一发Floyd就过了~~），所以，我们可以使用 Floyd 算法。如果你不懂 Floyd 算法，可以看看我写的这篇[文章](https://www.cnblogs.com/zhong114514/p/16558911.html)。
## ACcode
```cpp
#include<bits/stdc++.h>
using namespace std;
#define N 1005
double answer,x[N],y[N],t[N],r[N],fl[N][N],tx,ty,mixn;
int n;
int main()
{
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>x[i]>>y[i]>>t[i]>>r[i];
	for(int i=1;i<=n;i++)
	for(int j=1;j<=n;j++)
	{
		tx=(x[i]-x[j])*(x[i]-x[j]);
		ty=(y[i]-y[j])*(y[i]-y[j]);
		mixn=min(t[i],r[j]);
		fl[i][j]=sqrt(tx+ty)/mixn;//将时间转换为权值
	}
	for(int k=1;k<=n;k++)//枚举中转点
		for(int i=1;i<=n;i++)
			for(int j=1;j<=n;j++)
				fl[i][j]=min(fl[i][j],fl[i][k]+fl[k][j]);
	sort(fl[1],fl[1]+n+1);
	for(int i=2;i<=n;i++)
	answer=max(answer,fl[1][i]+(n-i));//递出后一分钟后才能递出下一个章鱼丸子
	printf("%.6lf",answer);
	return 0;
}
```

---

### 题解 9：AT279题解

- 作者：duchengjun（UID 501923）
- 发布时间：2022-03-17 23:11
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qd9c1s2c

$1\le N\le 1000$。

N 并不大，考虑用 Floyd.

但是在数据强的情况下 Floyd 的时间可能会超，但是我只能说这题的数据太水了，$O(N^3)$ 竟然不超时！！！

于是此题就是一个模板题了。

附上[真模板题](https://www.luogu.com.cn/problem/P2910)。

此题只是求把章鱼小丸子分发给所有人所需时间的最小值。

# Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1000+10;
int n;
double f[N][N];
double x[N],y[N],t[N],r[N];
double ans;
int main(){
	cin>>n;
	for(int i=1;i<=n;i++)
		cin>>x[i]>>y[i]>>t[i]>>r[i];
	for(int i=1;i<=n;i++)
		for(int j=1;j<=n;j++)
			f[i][j]=sqrt((x[i]-x[j])*(x[i]-x[j])+(y[i]-y[j])*(y[i]-y[j]))/min(t[i],r[j]);
	for(int k=1;k<=n;k++)
		for(int i=1;i<=n;i++)
			for(int j=1;j<=n;j++)
				f[i][j]=min(f[i][j],f[i][k]+f[k][j]);
	sort(f[1]+1,f[1]+1+n);
	for(int i=2;i<=n;i++)
		ans=max(ans,f[1][i]+(n-i));
	printf("%0.6f",ans);
	return 0;
}

```

---

### 题解 10：AT279 题解

- 作者：Acerkaio（UID 514850）
- 发布时间：2022-02-05 10:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c7rl613x

### 题目：
~~提一嘴，这个样例（题目看不懂所以我去看样例）看了我是蒙的，所以我稍微修改了一下题目，毕竟“每个人1人一个一个地把它普及”不是人人都可以看懂的~~  
原题：[这](https://www.luogu.com.cn/problem/AT279)  
修改后：[这](https://www.luogu.com.cn/paste/xetemnsh) 
### 思路：
其实也很简单，从题目中不难看出要跑最短路。数据中 $N\le 1000$ 样的数据。$\mathcal{O}(n^3)$ 该可能也许大概是过得了（~~反正这题是过了~~），所以咱使用 Floyd 算法。

讲一下 Floyd：

Floyd 算法是一个基于「贪心」、「动态规划」求一个图中所有点到所有点 最短路径的算法，时间复杂度 $\mathcal{O}(n^3)$。

其重点思想：以每个点为「中转站」，刷新所有「入度」和「出度」的距离。

大家也可以先看看[【Clear And Present Danger S】](https://www.luogu.com.cn/problem/P2910)这道板子题。

再看本题，要求求把章鱼小丸子分发给所有人所需时间的最小值，就把两个人传递的时间当作「入度」和「出度」的距离，跑一遍 Floyd 即可。
### CODE：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n;
double x[514850],y[514850],t[514850],r[514850],f[1001][1001],a;
inline void floyd()
{
	for(int k=1; k<=n; k++) {
		for(int i=1; i<=n; i++) {
			for(int j=1; j<=n; j++) {
				f[i][j]=min(f[i][k]+f[k][j],f[i][j]);
			}
		}
	}	
}
signed main() {
	cin>>n;
	for(int i=1; i<=n; i++) {
		cin>>x[i]>>y[i]>>t[i]>>r[i];

	}
	for(int i=1; i<=n; i++) {
		for(int j=1; j<=n; j++) {
			double fx=x[i]-x[j];
			double fy=y[i]-y[j];
			f[i][j]=sqrt(fx*fx+fy*fy)/min(t[i],r[j]);
		}
	}
	floyd();
	sort(f[1]+1,f[1]+n+1);
	for(int i=2;i<=n;i++)
	a=max(a,f[1][i]+n-i);
	printf("%.6lf",a);
	return 0;
}
```

---

