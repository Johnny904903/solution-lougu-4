# AT_arc152_d [ARC152D] Halftree

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc152_d

## 题目描述

有一个包含 $N$ 个顶点的无向图，顶点编号为 $0$ 到 $N-1$，初始时没有任何边。你可以任意添加边到这个图中。然后，在你添加完所有边后，使用给定的 $K$，执行如下操作恰好一次：

- 对于你添加的每一条边，设其两端顶点为 $u, v$，则在顶点 $(u+K)\bmod N$ 和 $(v+K)\bmod N$ 之间也添加一条边。即使这两个顶点之间已经有边，也会再添加一条，因此可能会出现重边。

对于给定的 $N, K$，请你构造一组你需要添加的边，使得经过上述操作后，最终的图是一个树。如果不存在这样的边集，请指出。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $K$

## 输出格式

如果存在满足条件的边集，输出边的数量 $M$，以及每条边连接的两个顶点 $a_i, b_i$，格式如下。要求 $0\leq M\leq N$，所有输出均为整数。边和顶点的顺序不限。

> $M$ $a_1$ $b_1$ $a_2$ $b_2$ $\cdots$ $a_M$ $b_M$

如果不存在满足条件的边集，输出 `-1`。

## 样例

### 样例输入 #1

```text
5 2
```

### 样例输出 #1

```text
2
2 3
2 4
```

### 样例输入 #2

```text
2 1
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
7 1
```

### 样例输出 #3

```text
3
0 1
2 3
4 5
```

## 提示

### 限制

- $2\leq N\leq 2\times 10^5$
- $1\leq K\leq N-1$
- 输入的所有值均为整数

### 样例解释 1

执行操作后，会添加边 $4$-$0$ 和 $4$-$1$。因此，最终生成了一棵树，这是一种合法的输出。

### 样例解释 2

不存在一种方法使得操作后的图为树。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：ARC152D Halftree 题解

- 作者：bobo2007（UID 60201）
- 发布时间：2022-11-21 14:48
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/1rchmy8w

### 题意

有 $n$ 个点 $0,1,2 \dots n-1$ 和一个参数 $k$，你需要连接若干条无向边，使得将这些点连成一棵**树**，连边规则如下：

- 选择 $u,v$ 两点，同时连接点 $u$ 和 $v$，点 $(u+k) \bmod n $ 和 $(v+k) \bmod n$ 

注意可能存在重边，这时重边算作多条边。

求一个合法的构造方案或输出无解。

数据范围：$1 \le n \le 2 \times 10^5,1 \le k \le n-1$ 且 $n,k \in Z$ 

### 题解

一个较为易懂的方法。

首先由于每次都要连两条边，$n$ 个点的树有 $n-1$ 条边，所以当点数 $n$ 为偶数时，要连接奇数条边，此时一定无解。

定义点 $x$ 对应的点 $(x+k) \bmod n $ 为 $next_x$，则连边时要同时连接 $x,y$ 和 $next_x,next_y$，选定任意一个 $x$ 不断跳到 $next_x$ 经过若干个点后一定会回到 $x$，这样会形成若干个环，再把环在任意地方断开，列成一个矩阵，如下图。

![](https://cdn.luogu.com.cn/upload/image_hosting/f2qb3s4g.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

这个矩阵有个性质，就是长宽点数一定是奇数，这在后面的做法里起到了作用。

这样我们每连接两个点，就必须连接这条线段向右平移一个的两个点，如果处于边界就回到第一个点。

接下来以 $n=25,k=5$ 为例

![](https://cdn.luogu.com.cn/upload/image_hosting/2vgdbo7u.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

假设我们连接点 `0` 和点 `1`，那么就会顺带将点 `5` 和点 `6` 连接起来。

第一步，我们斜对角连线，由于另一条边是将连的边每个端点向右平移一格生成的，因此我们可以以一种“奇偶分类”的方式得到如下的连边。

![](https://cdn.luogu.com.cn/upload/image_hosting/1hn7dlsx.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

其中蓝色的边代表先连的边，绿色的代表生成的边，这样，我们就得到了若干条链。

接下来要考虑将这些链连接起来。

一种方法是竖着连，第一二行从第二列开始交替连，这样可以把右上的“链三角”连接上来。

然后从第二行开始，将相邻两行一一配对连接，这样可以把左下角连起来。

根据矩阵点数的性质，第一二行的竖边一定是偶数条，可以两两交替连。

![img](https://cdn.luogu.com.cn/upload/image_hosting/o1xa97n1.png?x-oss-process=image/resize,m_lfit,h_170,w_225)

最后注意当只有一行的时候，直接特判连接这一行。

然后就过了这道题。

### code

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,k,nxt[200010];
int main()
{
    scanf("%d%d",&n,&k);
    if(!(n&1)) {printf("-1");return 0;}
    printf("%d\n",n>>1);
    int i,j,len=1,tot,p=k,x,y;
    while(p!=0) len++,p=(p+k)%n;
    tot=n/len;
    for(i=0;i<n;i++) nxt[i]=(i+k)%n;
    if(tot==1)
    {
        for(i=1,x=0;i<len;i+=2,x=nxt[nxt[x]]) printf("%d %d\n",x,nxt[x]);
        return 0;
    }
    for(i=0;i<tot-1;i++)
        for(j=2,x=i,y=nxt[i+1];j<len;j+=2,x=nxt[nxt[x]],y=nxt[nxt[y]])
            printf("%d %d\n",x,y);
    for(i=2,x=nxt[0],y=nxt[1];i<=len;i+=2,x=nxt[nxt[x]],y=nxt[nxt[y]])
        printf("%d %d\n",x,y);
    for(i=1;i<tot;i+=2) printf("%d %d\n",i,i+1);
    return 0;
}
```

---

### 题解 2：arc152d || Halftree

- 作者：AnllAn（UID 556545）
- 发布时间：2025-05-16 15:23
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/l52ptcap

第一道场切的蓝构造！
## 思路
首先观察到每次操作其实都加了 $2$ 条边，所以 $n$ 为偶数的情况就可以直接输出 `-1` 了。

我们考虑从 $x$ 一直往后跳会发生什么。具体地，定义 $nxt_x$ 为 $(x+k)\bmod n$，如果我们一直 $x\rightarrow nxt_x \rightarrow nxt_{nxt_x} \rightarrow \dots$，会发现最后总能回到 $x$。

再进一步，令 $tot=gcd(n,k)$，那么会发现一共有 $tot$ 个环，每个环上有 $\dfrac{n}{tot}$ 个节点。由于 $n$ 是奇数，所以 $tot$ 和 $\dfrac{n}{tot}$ 一定也是奇数。将其按如下方式排成一个矩阵：
$$
\begin{bmatrix}
0,k+0,2k+0,3k+0,\dots\\
1,k+1,2k+1,3k+1,\dots\\
2,k+2,2k+2,3k+2,\dots\\
\dots\ \dots
\end{bmatrix}
$$

令 $(x,y)$ 表示第 $x$ 行第 $y$ 列的点，注意 $x$ 和 $y$ 都是从 $0$ 开始。手玩一下会发现，如果我们连接了 $((i,j),(a,b))$，那么 $((i,j+1),(a,b+1))$ 也会被连起来。

下面给出我的构造方法： 
$$
(x,y)
\begin{cases}
0\le x<tot,0\le y<\dfrac{n}{tot} & \text{连接}(x,y),(x+1,y+1)\\
x\bmod k=0,0\le y<\dfrac{n}{tot} & \text{连接}(x,y),(x,y+1)
\end{cases}
$$
设此刻还差 $t$ 条边没有连，我们直接将最后一行即 $x=tot-1$ 从左往右连 $t$ 条即可。

需要注意的是，因为一次操作实际上连了 $2$ 条边，所以我们每次输出时，循环都要 `+=2` 而非 `++`。

[附 AC 记录](https://atcoder.jp/contests/arc152/submissions/65822977)

## 代码
```cpp
#include<vector>
#include<iostream>
#define int long long
using namespace std;
const int N=2e5+5;
int t,n,k,tot,vu[N];
vector<int> num[N];
int gcd(int a,int b){
	if(b==0) return a;
	return gcd(b,a%b);
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n>>k;t=(n-1)/2;
	if(n%2==0) return cout<<-1<<endl,0;
	cout<<t<<endl;
	tot=gcd(n,k);
	for(int i=0;i<tot;i++){
		int x=i;
		while(!vu[x]){
			num[i%tot].push_back(x);
			vu[x]=1;x=(x+k)%n;
		}
	}
	for(int i=1;i<tot;i++)
		for(int j=1;j<n/tot;j+=2)
			cout<<num[i-1][j-1]<<" "<<num[i][j]<<endl,t--;
	int y=0;
	while(y<tot){
		for(int i=1;i<n/tot;i+=2)
			cout<<num[y][i-1]<<" "<<num[y][i]<<endl,t--;
		y+=n/tot-1;
	}
	for(int i=1;i<n/tot;i+=2){
		if(!t) break;t--;
		cout<<num[tot-1][i-1]<<" "<<num[tot-1][i]<<endl;
	}
	return 0;
}
```

---

### 题解 3：AT_arc152_d [ARC152D] Halftree

- 作者：_•́へ•́╬_（UID 90693）
- 发布时间：2022-11-20 22:37
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/dwbhw12l

## 思路

$n$ 为偶数无解，因为要连奇数条边。

显然会裂成 $\gcd(n,k)$ 个环，每个环 $n\over\gcd(n,k)$ 个点。按以下方式连边：

![图炸了](https://cdn.luogu.com.cn/upload/image_hosting/6hp71qa0.png)

注：

1. 我这样摆放节点，是强调有三个环，每个环有五个点。
1. 红红边要输出，橙橙边是用红红边 $+k$ 自动连的。
1. 只看黑边，会形成红橙两个联通块和散的黑点。
1. 蓝边只在最后两个环之间连。
1. 应该是 $0$ 下标的。。。
1. 有点抽象，建议佐码食用。
1. 建议你自己尝试手画五个环，每个环七个点的情况。

## code

```cpp
#include<stdio.h>
int n,m;
inline int gcd(const int&x,const int&y){if(y)return gcd(y,x%y);return x;}
main()
{
	scanf("%d%d",&n,&m);
	if(!(n&1)){printf("-1");return 0;}
	int g=gcd(n,m);
	printf("%d\n",n-1>>1);
	if(g==1)
	{
		for(int j=0;(j+m)%n;j=(j+m+m)%n)
			printf("%d %d\n",j,(j+m)%n);
		return 0;
	}
	for(int i=0;i<g;++i)
	{
		for(int j=i;(j+m+m+m)%n^i;j=(j+m+m)%n)
			printf("%d %d\n",j,(j+m+m)%n);
		if(i<g-1)
		{
			printf("%d %d\n",i,i+1);
			if(!(i&1)||i==g-2)
				printf("%d %d\n",(i-m-m+n+n)%n,((i-m-m+n+n)%n+m+1)%n);
		}
	}
}
```

---

### 题解 4：题解：AT_arc152_d [ARC152D] Halftree

- 作者：hxhhxh（UID 429147）
- 发布时间：2024-11-25 16:01
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kenc2wkn

## 题意
给定 $n,k$，有一个 $n$ 个点的图，点编号为 $0\sim n-1$.图初始为空，你需要做若干次操作，使得图变为一颗树，或说明无解。

> 操作：选择两个数 $x,y$，连边 $(x,y)$，$((x+k)\bmod n,(y+k)\bmod n)$。

$1\leq n\leq 2\times 10^5$，$1\leq k < n$。

## 做法

$n$ 个点的数有 $n-1$ 条边，而操作每次都会加两条边，所以当 $n$ 为偶数时无解。下记 $d=\gcd(n,k)$。

当 $n$ 为奇数时，考虑将 $i\to (i+k)\bmod n$ 的边加在图上会发生什么。当 $d=1$ 时，裴蜀定理告诉我们所有点都在同一个环上；当 $d>1$ 时，$+\ k$ 对模 $d$ 的余数不会变，它会形成 $d$ 个环。

把他排得好看一点，比如像下面这样：

![](https://cdn.luogu.com.cn/upload/image_hosting/31t7pu1i.png)

这是 $n=35,k=10,d=5$ 的情况。

首先，这样的图一定有奇数个环和奇数条射线（由于 $n$）是奇数。在这样的图上，操作相当于连一条边，将它绕中心顺时针旋转 $\frac{2d\pi}{n}$，然后再连旋转后的边。下面把选的边 $(x,y)$ 标红，$((x+k)\bmod n,(y+k)\bmod n)$ 标蓝。

先把大部分射线上的所有点连起来：

![](https://cdn.luogu.com.cn/upload/image_hosting/x84wftwm.png)

由于射线的个数是奇数，这样一定会剩下一条。考虑如何把这些链连起来：

![](https://cdn.luogu.com.cn/upload/image_hosting/p4os5gth.png)

注意到，这里剩下的那一条射线的第一个点被我们接入树里了。接下来我们还剩偶数个点。像这样构造：

![](https://cdn.luogu.com.cn/upload/image_hosting/6e921acl.png)

到这里我们就完成了 $n=35,k=5$ 的构造。把它加以推广就可以对于任何 $n,k$ 都构造出来了。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,k,d;
vector<array<int,2> >p;
signed main(){
	cin>>n>>k;
	if(n%2==0) return puts("-1"),0;//唯一的无解情况
	d=__gcd(n,k);
	printf("%lld\n",n/2);
	auto add=[&](int x,int y){p.push_back({x,y});};//add(x,y)表示选择 (x,y)
	for(int j=0;j<n/d-1;j+=2) add(j*k%n,(j+n-1)*k%n);//第一个环
	for(int i=1;i<d;i++){
		for(int j=0;j<n/d-1;j+=2) add((j*k+i-1)%n,(j*k+i)%n);//连接第 i-1 个环和第 i 个环
		if(i&1) add((i-k-k+n+n)%n,(i-k+n+1)%n);//最后一步的构造
	}
	for(auto i:p) printf("%lld %lld\n",i[0],i[1]);
}
```

---

### 题解 5：ARC152D

- 作者：jijidawang（UID 227514）
- 发布时间：2022-11-23 20:18
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/qra7tny6

首先 $n$ 是偶数显然无解，下面说明 $n$ 是奇数必然有解 .

直接构造，对于每个数 $x$ 连边 $x\to(x+k)\bmod n$ 形成 $d=\gcd(n,k)$ 个置换环，将每个置换环中最小的一个放到最前面，这样就可以排成一个 $d\times\dfrac nd$ 矩阵 $\{\{a\}\}$ .

考虑最后一列单独处理一下，就先连前 $\dfrac nd-1$ 列，只需要连 $(a_{1,i},a_{2,i}),(a_{2,i},a_{3,i}),\cdots,(a_{d-1,i},a_{d,i})$ 即可，其中 $i$ 是小于 $\dfrac nd$ 的奇数 .

这样就整出来 $\dfrac nd-1$ 条链，考虑把这些链连起来，连 $(a_{1,1},a_{1,2}),(a_{1,3},a_{1,4}),\cdots,(a_{1,n/d-2},a_{1,n/d-1})$ 即可 . 注意这时候我们顺便把最后一列的第一个元素也连了 .

现在最后一列的奇偶性实际上被修正了，这样就可以直接连了，具体构造方案是 $(a_{2,n/d},a_{3,n/d-1}),(a_{4,n/d},a_{5,n/d-1}),\cdots,(a_{d-1,n/d},a_{d,n/d-1})$ .

手玩一个矩阵出来看这个构造方案其实挺直观的，要看图可以去 Official Editorial .

构造的时间复杂度为 $\Theta(n)$（也就是不算求 GCD 的时间复杂度）.

```cpp
const int N = 2e5 + 500;
inline int gcd(int a, int b){return b ? gcd(b, a % b) : a;}
int n, k;
int main()
{
	scanf("%d%d", &n, &k); int d = gcd(n, k);
	if (n & 1 ^ 1){puts("-1"); return 0;}
	printf("%d\n", (n-1) / 2);
	vector<vector<int> > a(d+1, vector<int>(n/d+1));
	for (int i=1; i<=d; i++)
	{
		a[i][1] = i-1;
		for (int j=2; j<=n/d; j++) a[i][j] = (a[i][j-1] + k) % n;
	}
	for (int i=1; i<d; i++)
		for (int j=1; j<n/d; j+=2) printf("%d %d\n", a[i][j], a[i+1][j]);
	for (int i=1; i<=n/d-2; i+=2) printf("%d %d\n", a[1][i], a[1][i+1]);
	for (int i=2; i<d; i+=2) printf("%d %d\n", a[i][n/d], a[i+1][n/d-1]);
	return 0;
}

```

---

### 题解 6：题解：AT_arc152_d [ARC152D] Halftree

- 作者：Loop1st（UID 766517）
- 发布时间：2026-12-18 22:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/iu0jo8o9

有一些基本的观察：加的边数量一定是 $\frac{n-1}2$，所以 $n$ 是偶数一定不合法。

这个 $(u+k)\bmod n$ 是什么意思呢？观察第三个样例，如果之前对这个结构没有了解的话可能会比较难想到：$u\rightarrow (u+k)\bmod n$ 连边，会构成 $\gcd(n,k)$ 个等大的环。这样的好处是，如果选了 $(u,v)$，那么加的边数就是 $(w,x)$，其中 $w,x$ 分别为 $u,v$ 环上的后继。如果 $\gcd(n,k)=1$，即只有一个环，把第奇数条边选上即可。

然后这个时候推荐打一个表，发现 $n$ 为奇数总是有解的，观察一下 $n=15,k=5$ 的连边：$(0,1),(0,2),(0,3),(0,4),(0,5),(6,12),(8,14)$。用我们之前的那个结构考虑，相当于给 $0$ 所在的环按照 $\gcd(n,k)=1$ 的方式构造，然后给 $0$ 和剩下的所有环上的最小点连边，如果我们把 $0$ 所在环构造出的链当成主链，那么 $0$ 上挂着其它环的最小点，$k$ 上挂着其它环最小点的后继。剩下的 $(6,12),(8,14)$ 就是把其它环剩余点加上，具体过程相当于选择两个环，把点两两配对然后加上。具体过程可以参考实现，虽然较为繁琐。

时间复杂度 $\mathcal{O}(n)$。
```cpp
namespace Loop1st {
int n, k, vis[N], in[N];
vector<vector<int>>cir;
void Main(int tc) {
    cin >> n >> k;
    if (!(n & 1)) return cout << "-1\n", void();
    cout << (n - 1) / 2 << '\n';
    int g = __gcd(n, k), d = n / g;
    for (int u = 0; u < n; u++) if (!vis[u]) {
        int x = u;
        vector<int>c;
        while (!vis[x]) {
            vis[x] = 1;
            c.push_back(x);
            if (!vis[(x + k) % n]) {
                c.push_back((x + k) % n), vis[(x + k) % n] = 1;
                if (!u) cout << x << ' ' << (x + k) % n << '\n';
            }
            x = (x + k + k) % n;
        }
        if (u) cir.push_back(c), cout << "0 " << c[0] << '\n', in[c[0]] = in[c[1]] = 1;
    }
    for (int i = 0; i < g - 1; i += 2) {
        int p1 = (cir[i][0] + n - k) % n, p2 = cir[i + 1][1];
        while (!in[p1] || !in[p2]) {
            cout << p1 << ' ' << p2 << '\n';
            in[p1] = in[p2] = in[(p1 + k) % n] = in[(p2 + k) % n] = 1;
            p1 = (p1 + n - k) % n; p2 = (p2 + k + k) % n;
        }
    }

}

}
```

---

### 题解 7：ARC152D Halftree

- 作者：Kazemaru（UID 218376）
- 发布时间：2024-11-25 14:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w3j82pvz

## 思路

一棵 $n$ 个点的树有 $n-1$ 条边，所以，而我们需要连一半的边，所以 $n$ 是偶数无解。

记 $p_x=(x+k)\bmod n$。当我们连一条边 $(x,y)$，会一并得到边 $(p_x,p_y)$。

将 $x\to p_x$ 构成的环拆出来，每个环点数相同，对应好铺到平面上（同层点逆时针是 $x\to p_x$）。

由于 $n$ 是奇数，所以一定是奇数个环、每个环有奇数个点。下图是 $n=35,k=5$。

![](https://cdn.luogu.com.cn/upload/image_hosting/zicmagjz.png)

当我们连一条边 $(x,y)$，会一并得到边 $(p_x,p_y)$。对应到平面上，当我们连一条边（红色）时，会得到其绕中心逆时针旋转一格对应的边（蓝色）。

![](https://cdn.luogu.com.cn/upload/image_hosting/90qogkfa.png)

如果只有一个环是简单的，构造是：

![](https://cdn.luogu.com.cn/upload/image_hosting/nde00jlp.png)

由于一共有奇数个环，我们每次加入两个环并将其连通：

![](https://cdn.luogu.com.cn/upload/image_hosting/pgfrhlax.png)

有各种加入两个环的方式，但是这样没有斜着的边，比较好看。

![](https://cdn.luogu.com.cn/upload/image_hosting/6whfls54.png)

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define f(i,j,k) for(int i=j;i<=k;++i)
#define g(i,j,k) for(int i=j;i>=k;--i)
int n,m,s,l;
const int N=3e5;
vector<int>q[N];
int a[N],b[N],v[N],k;
signed main(){
	cin>>n>>k;
	if(n%2==0)cout<<"-1\n",exit(0);
	f(i,0,n-1)if(!v[i]){
		q[++m]={0};
		for(s=i;!v[s];v[s]=1,s=(s+k)%n)q[m].push_back(s);
	}
	s=q[1].size()-1;
	f(i,1,m){
		if(i&1){
			f(j,1,s/2)a[++l]=q[i][j*2-1],b[l]=q[i][j*2];
		}else{
			f(j,1,s/2)a[++l]=q[i][j*2],b[l]=q[i-1][j*2];
			a[++l]=q[i][s];b[l]=q[i+1][s];
		}
	}
	printf("%lld\n",l);
	f(i,1,l)printf("%lld %lld\n",a[i],b[i]);
	return 0;
}
```

---

