# CF69D Dot

- 难度：提高+/省选−（difficulty=4）
- 标签：记忆化搜索
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF69D

## 题目描述

Anton 和 Dasha 喜欢在带格子的纸上玩各种游戏。到了高三，他们已经玩遍了所有这种类型的游戏，于是请程序员 Vova 想出一个新游戏。Vova 给他们设计了一个代号为“dot”的游戏，规则如下：

- 在带格子的纸上绘制了一个坐标系。一个点最初位于 $(x, y)$。
- 每一步可以将点沿着预先选定的向量之一移动。每个玩家在一局游戏中还可以使用一次对点关于直线 $y = x$ 的对称变换。
- Anton 和 Dasha 轮流行动，Anton 先手。
- 若某位玩家操作后点到原点的距离超过 $d$，则该玩家判负。

请你帮助判断，只要双方都采取最优策略，最后获胜的是谁？

## 输入格式

输入的第一行为四个整数 $x$、$y$、$n$、$d$，表示点的初始坐标、距离限制 $d$，以及向量的数量。$-200 \leq x, y \leq 200, 1 \leq d \leq 200, 1 \leq n \leq 20$。保证初始点到原点的距离小于 $d$。

后面 $n$ 行，每行包含两个非负整数 $x_i$ 和 $y_i$，表示第 $i$ 个向量的坐标。$0 \leq x_i, y_i \leq 200$。保证所有向量都非零且互不相同。

## 输出格式

如果 Anton 可以获胜（双方都采取最优策略），输出“Anton”；否则输出“Dasha”。

## 样例

### 样例输入 #1

```text
0 0 2 3
1 1
1 2
```

### 样例输出 #1

```text
Anton
```

### 样例输入 #2

```text
0 0 2 4
1 1
1 2
```

### 样例输出 #2

```text
Dasha
```

## 提示

在第一个样例中，Anton 移动到向量 $(1,2)$ 后，Dasha 输了。
在第二个样例中，Dasha 第一步将点移到 $(2,3)$，Anton 只有一条路可以走——对称变换。Dasha 再次进行同样的对称变换，将点移回 $(2,3)$，Anton 输。

由 ChatGPT 5 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：CF69D Dot 题解

- 作者：DengDuck（UID 501947）
- 发布时间：2023-10-31 21:06
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/wr356otq

诈骗题，我们发现难点是什么？这个反射到对称点的操作破坏了美好的性质，如果不用发射的话，由于向量都不会使横纵坐标下降，这个坐标系可以转换成一个有向无环图啊！


所以破案了，反射操作没用，狗都不用，因为反射之后距离不变，不能一击制胜，要是你用了之后到了必胜点，对面可以反射回来，要是不是必胜点，换个地方寄罢了。

所以狗都不用反射，这题直接利用向量操作。结合一些简单的博弈论知识就行了。

对于我当前所在的点，要是我走了之后可以到达一个先手必输的点，我就是赢的，然后记忆化搜索就行了。

时间复杂度为 $\mathcal O(nd^2)$ 级别的。

代码实现，我和另外一篇题解的代码不知道为什么写的惊人的相似！想必这就是缘分吧！
```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const LL N=2005;
const LL M=1005;
LL x,y,n,d,a[N],b[N],f[N][N];
bool dfs(LL x,LL y)
{
	if(d*d<x*x+y*y)
	{
		f[x+M][y+M]=1;
		return f[x+M][y+M];
	}
	if(f[x+M][y+M]!=-1)return f[x+M][y+M];
	for(int i=1;i<=n;i++)
	{
		if(!dfs(x+a[i],y+b[i]))
			f[x+M][y+M]=1;
	}
	if(f[x+M][y+M]==-1)f[x+M][y+M]=0;
	return f[x+M][y+M];
}
int main()
{
	memset(f,-1,sizeof(f));
	scanf("%lld%lld%lld%lld",&x,&y,&n,&d);
	for(int i=1;i<=n;i++)
	{
		scanf("%lld%lld",&a[i],&b[i]);
	}
	if(dfs(x,y))puts("Anton");
	else puts("Dasha");
}
```

---

### 题解 2：CF69D

- 作者：Qing_Niao（UID 378467）
- 发布时间：2022-08-13 13:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vqzvg6th

水的博弈论。

容易发现，对称反射一个点到原点的距离和原来一样，且对手还可以重新对称回来，所以对称操作是没有用的。

然后发现数据范围很小，直接 dfs 搜索即可。

```cpp
#include <bits/stdc++.h>

using namespace std;

int n, m, x, y;
int f[2333][2333];
int xx[232333], yy[232323];

inline double get_dist(int x, int y) {
    return sqrt(x * x + y * y);
}

bool dfs(int x, int y) {
    if (get_dist(x, y) > m)
        return f[x + 500][y + 500] = true;
    if (f[x + 500][y + 500])
        return f[x + 500][y + 500];
    for (int i = 1; i <= n; i ++)
        if (!dfs(x + xx[i], y + yy[i]))
            return f[x + 500][y + 500] = true;
    return f[x + 500][y + 500] = false;
}

signed main() {
    cin >> x >> y >> n >> m;
    for (int i = 1; i <= n; i ++)
        cin >> xx[i] >> yy[i];
    if (dfs(x, y))
        cout << "Anton\n";
    else
        cout << "Dasha\n";
    return 0;
}

```

---

### 题解 3：题解：CF69D Dot

- 作者：im_gay（UID 1173109）
- 发布时间：2025-04-05 08:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5duwjrhx

# 分析

博弈论题。

> 关键结论：翻转操作无意义。

证明：如果一个人翻转了，另一个人可以翻转过来。

（如果你翻转了，到达了必胜点，则对面会翻转回来。如果你没有到达必胜点，则这个操作毫无意义。）

这样，由于向量的数量不到 $20$，所以可以直接 dfs，并且记忆化搜索。搜索的边界是 `x*x+y*y>d*d`。

# 代码

```cpp
// D. Dot
#include<bits/stdc++.h>
using namespace std;

const int N=25,E=1005,M=255;
int x,y,n,d,a[N],b[N],dp[E][E];

int dfs(int x,int y){
	if(x*x+y*y>d*d)
		return dp[x+M][y+M]=1;
	if(~dp[x+M][y+M])
		return dp[x+M][y+M];
	for(int i=1;i<=n;i++)
		if(!dfs(x+a[i],y+b[i]))
			dp[x+M][y+M]=1;
	if(!~dp[x+M][y+M])dp[x+M][y+M]=0;
	return dp[x+M][y+M];
}

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	memset(dp,-1,sizeof dp); 
	cin>>x>>y>>n>>d;
	for(int i=1;i<=n;i++)
		cin>>a[i]>>b[i];
	if(dfs(x,y))cout<<"Anton\n";
	else cout<<"Dasha\n";
}
```

---

### 题解 4：题解：CF69D Dot

- 作者：Lijunzhuo（UID 734720）
- 发布时间：2025-10-28 19:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1wvsgd92

简单搜索题。

我们可以发现，翻转操作无意义。因为如果你翻转后必输，对手会毫不犹豫的再翻转回去。否则对手会不翻转，去拼那一线生机。

然后再根据“如果操作后对方怎么选都不能胜则必胜，否则必败”搜索即可。

代码：
```cpp
#include<bits/stdc++.h>
#define f(x,y) F[x+250][y+250]
#define int long long
using namespace std;
const int N=21,M=1000;
int x,y,n,d,dx[N],dy[N],F[M][M];
bool DFS(int x,int y)
{
	if(x*x+y*y>d*d) return true;
	if(f(x,y)!=-1) return f(x,y);
	f(x,y)=0;
	for(int i=1;i<=n;i++)
	{
		if(!DFS(x+dx[i],y+dy[i]))
		{
			f(x,y)=true;
			break;
		}
	}
	return f(x,y);
}
signed main()
{
	scanf("%lld%lld%lld%lld",&x,&y,&n,&d);
	memset(F,-1,sizeof(F));
	for(int i=1;i<=n;i++)
		scanf("%lld%lld",&dx[i],&dy[i]);
	printf("%s\n",DFS(x,y)?"Anton":"Dasha");
	return 0;
}
```
然后就[过了](https://codeforces.com/contest/69/submission/346156194)。

---

