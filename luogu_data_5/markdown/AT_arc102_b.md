# AT_arc102_b [ABC108D] All Your Paths are Different Lengths

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc102_b

## 题目描述

给定一个整数 $L$。请构造一个满足以下条件的有向图。构造出的图中可以包含重边。可以证明，必定存在满足条件的有向图。

- 顶点数 $N$ 不超过 $20$，所有顶点编号为 $1$ 到 $N$ 的不同整数。
- 边数 $M$ 不超过 $60$，所有边的长度为 $0$ 到 $10^6$ 之间的整数。
- 所有边都从编号较小的顶点指向编号较大的顶点。也就是说，$1,2,\ldots,N$ 是该图顶点的一个拓扑序。
- 从顶点 $1$ 到顶点 $N$ 的不同路径恰好有 $L$ 条，并且这些路径的长度分别为 $0$ 到 $L-1$ 的不同整数。

这里，路径的长度指的是路径上所有边的长度之和。两条路径不同，指的是它们经过的边集合不同。

## 输入格式

输入从标准输入读入，格式如下：

> $L$

## 输出格式

第一行输出你构造的图的顶点数 $N$ 和边数 $M$。接下来的 $M$ 行中，第 $i$ 行输出三个整数 $u_i, v_i, w_i$，分别表示第 $i$ 条边的起点、终点和长度。若有多种合法解，输出任意一种均可。

## 样例

### 样例输入 #1

```text
4
```

### 样例输出 #1

```text
8 10
1 2 0
2 3 0
3 4 0
1 5 0
2 6 0
3 7 0
4 8 0
5 6 1
6 7 1
7 8 1
```

### 样例输入 #2

```text
5
```

### 样例输出 #2

```text
5 7
1 2 0
2 3 1
3 4 0
4 5 0
2 4 0
1 3 3
3 5 1
```

## 提示

### 限制条件

- $2 \leq L \leq 10^6$
- $L$ 是整数

### 样例解释 1

样例输出的图中，从顶点 $1$ 到 $N=8$ 有 $4$ 条路径：

- 路径 $1 \to 2 \to 3 \to 4 \to 8$ 的长度为 $0$
- 路径 $1 \to 2 \to 3 \to 7 \to 8$ 的长度为 $1$
- 路径 $1 \to 2 \to 6 \to 7 \to 8$ 的长度为 $2$
- 路径 $1 \to 5 \to 6 \to 7 \to 8$ 的长度为 $3$

除此之外，也存在其他可被接受的输出。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解 AT4361 【[ARC102B] All Your Paths are Different Lengths】

- 作者：zhylj（UID 34238）
- 发布时间：2021-02-04 22:40
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/visuhpk9

为了更好的阅读体验，你可以前往[我的博客](http://zhylj.cc/index.php/archives/17/)。

## 分析

考虑若 $L = 2^k - 1$，则我们显然可以建 $k + 1$ 个点，$i$ 号点到 $i + 1$ 号点连两条边，一条权值为 $0$，一条权值为 $2^{i-1}$.

接下来我们考虑一般的情况，考虑枚举路径长度的卡着 $L$ 最高的若干位，在第 $i$ 位处变为了 $0$（而 $L$ 在对应位的值是 $1$），那么从这位开始往下可以取遍 $[0,2^i)$ 中的整数，即连一条从 $i$ 号点到 $n$ 号点的，权值为 $L$ 抹去这一位以下的所有数后的值的边。

至多建 $3\lfloor \log_2 L\rfloor$ 条边，$\lfloor \log_2 L\rfloor + 1$ 个点，可以通过本题。

## 代码

```cpp
int main() { 
	int T = 1; //rd(T);
	while(T--) {
		int n, L; rd(L);
		for(n = 0; 1 << n <= L; ++n); --n;
		printf("%d %d\n", n + 1, 2 * n + __builtin_popcount(L) - 1);
		for(int i = 1; i <= n; ++i) {
			printf("%d %d %d\n", i, i + 1, 0);
			printf("%d %d %d\n", i, i + 1, 1 << (i - 1));
		}
		for(int i = 0; i < n; ++i) if((L >> i) & 1) {
			printf("%d %d %d\n", i + 1, n + 1, L & ~((1 << (i + 1)) - 1));
		}
	} return 0;
}
```

---

### 题解 2：[ABC108D] All Your Paths are Different Lengths 题解

- 作者：hfjh（UID 251449）
- 发布时间：2023-09-21 15:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/8lw42yuk

# [ABC108D] All Your Paths are Different Lengths 题解
## 题意

请你构造一个 DAG，$n \le20$ 是点数，$m\le60$ 是边数。

起点是 $1$，终点是 $n$，使得起点到终点刚好有 $L$ 条路径，并且路径长度从 $[0,L-1]$。

## 题解

一眼二进制，数据范围也提示二进制。

考虑构造这样的图，现在满足了 $[0,2^k -1]$，继续构造剩余，例如 $25$ 条路径考虑 $25 = 16 + 8 + 1$，最开始连完 $16$ 条剩余 $8$ 和 $1$，直接在中间节点连到终点，权值就是之前还没构造过最小的长度。

![](https://cdn.luogu.com.cn/upload/image_hosting/gscbsw3d.png)![](https://cdn.luogu.com.cn/upload/image_hosting/p7c09ibm.png)

## 代码
```cpp
#include<bits/stdc++.h>
#define fi first
#define se second
using namespace std;
int g, qd;
int n, now, w, f[110], cn, cm;
struct node{
	int x, y, v;
};
vector <node> a;
void pre(){
	now = 1;
	while(now * g <= n + 1){
		now = now * g;
		++w;
	}
	now = now / 2, ++w;
	
	for(int i = 1, j = 1; i < w - 1; ++i, j = j * 2){
		a.push_back({i, i + 1, j});
		a.push_back({i, i + 1, 0}); 
	}
	a.push_back({w - 1, w, now});
	a.push_back({w - 1, w, 0}); 
	qd = now * 2;
	for(int i = w - 1, j = now; i >= 1; --i, j /= 2){
		if(n - qd >= (j - 1)){
			a.push_back({i, w, qd});
			qd = qd + j;
		} 
	}
}
void print(int x, int y, int z){
	cout<<x<<' '<<y<<' '<<z<<'\n';
}
void op(){
	cout<<w<<' '<<a.size()<<'\n'; 
	for(auto i : a){
		print(i.x, i.y, i.v);
	}
}
int main(){
	cin>>n;
	--n;
	g = 2;
	pre();
	op();
	return 0;
}
```

---

### 题解 3：AT4361

- 作者：Eaoci（UID 116640）
- 发布时间：2022-06-29 17:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xf0qhvar

[AT4361](https://www.luogu.com.cn/problem/AT4361)

先考虑 $n$ 个点全连 $0$，$i→i+1$ 连 $2^{i-1}$ 这样 $n$ 个点就可以表示 $[0,2^{n-1}-1)$ 之间的所有数。然后发现 $1 ∼ i$ 所有点能表示 $[0,2^{i-1}-1)$ 的所有数，故考虑把原数拆位，对于是 $1$ 的非最高位就向终点连一条高位之和的边，这样就可以是表示 $[$高位之和，高位之和加此位$)$ 的所有数，$\log$ 个点，$3\log$ 个边。

code：
```cpp
#include<iostream>
#include<cstdio>
using namespace std;
int n,m;
int u[100],v[100],w[100];
void add(int a,int b,int c){
	u[++m]=a;
	v[m]=b;
	w[m]=c;
}
int main(){
	cin>>n;
	int nn=20;
	for(int i=2;i<=nn;i++){
		add(i-1,i,0);
	}
	int lst=0,cnt=0;
	for(int i=21;i>=0;i--){
		if((1<<i)&n){
			for(int j=0;j<i;j++){
				add(j+1,j+2,(1<<j));
			}
			lst=i+1,cnt=(1<<i);break;
		}
	}
	for(int i=lst-2;i>=0;i--){
		if(n&(1<<i)){
			add(i+1,lst,cnt);
			cnt+=(1<<i);
		}
	}
	cout<<nn<<" "<<m<<"\n";
	for(int i=1;i<=m;i++){
		cout<<u[i]<<" "<<v[i]<<" "<<w[i]<<"\n";
	}
	return 0;
}
```

---

### 题解 4：[ABC108D] All Your Paths are Different Lengths 题解

- 作者：Exp10re（UID 403069）
- 发布时间：2026-08-06 09:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2e33g7fg

## 前言

大构大构造造造？

模拟赛加强了这道题放出来，将 $K$ 加强到了 $2\times 10^7$ 的规模，太邪恶。

这里给一个 $K\leq 2\times 10^7$ 的，基于三进制的做法。三进制在这一类题目中效率显然要高于二进制。

## 解题思路

以下标号均与原标号无关。

取 $n=20$。

记点 $1$ 为点 $S_1$，点 $2$ 为 $S_2$，下构造中取的 $15$ 个点中，点 $1\cdots 14$ 均为原标号在区间 $[3,19]$ 中的点，点 $0$ 为原标号为 $20$ 的点，即点 $n$。

首先考虑构造若干能表示出 $0 \cdots 3^i$ 的点：考虑以下构造：

- 取出 $15$ 个点，将其记为点 $0,1,\cdots,14$。
- $\forall 0\leq i \leq 13$，连接：$i+1 \xrightarrow{0} i$，$i+1 \xrightarrow{3^i} i$，$i+1 \xrightarrow{2\times3^i} i$。
- 如此，从点 $i$ 到达点 $0$ 的方案数是 $3^i$，各路径长度覆盖 $[0,3^{i}-1]$。

得到这些点之后，如果我们不考虑边的限制，就能得到如下做法：

- 对 $K$ 进行三进制拆分。记其从低到高第 $i$ 位为 $d_i$。
- 从点 $S_1$ 向点 $i$ 连 $d_i$ 条边，权值为先前已经连接的边构成的图中从点 $S_1$ 移动到点 $0$ 的方案数。如此，假定先前的边构成的路径长度覆盖 $[0,r-1]$，那么连接后的长度会覆盖 $[0,r-1]\cap[3^i,r+3^i]=[0,r+3^i]$。

考虑到这样连接的边数超过了 $60$，考虑优化。

以下假定每一位的系数都小于 $3$。实际上由于我们只构造到了 $3^{14}$，因此 $3^{14}$ 的系数最大是 $4$，这点后续再讨论。

考虑新加入一个点 $S_2$，用与上述相同的方式向所有满足 $d_i=2$ 的点连**一条**边，记 $S_2$ 到点 $0$ 的所有路径长度能覆盖 $[0,V-1]$，则连接 $S_1 \xrightarrow{0} S_2$，$S_1 \xrightarrow{V} S_2$。此后，用相同的方式从点 $S_1$ 向所有 $d_i=1$ 的点连边。

如此不难发现表示所有 $d_i=2$ 的点只需要连一条边。

如果只考虑 $d_i=2$，那么需要加上点 $15$ 表示 $3^{15}$，若如此做，则最多需要 $62$ 条边。

考虑不加入 $3^{15}$ 的做法，发现 $d_{14}$ 在这种情况下至多为 $4$，分类讨论：

- 若 $d_{14} \leq 2$，则用上述方式对 $14$ 连边。
- 若 $d_{14} = 3$，则点 $S_2$ 以及点 $S_1$ 均往 $14$ 连边。
- 若 $d_{14} = 4$，则点 $S_2$ 往 $14$ 连两条边。

如此我们能够表示出 $5\times 3^{14} \geq 2\times 10^{7}$ 规模的所有 $K$ 值。最坏情况边数为 $60$，恰好符合要求。

这个 ATCoder 不给我连 $1\times 10^6$ 以上的边，很坏。所以这个 Submission 是 WA 的，想要正解的自己看着改改。

[Submission.](https://atcoder.jp/contests/abc108/submissions/78142006)

---

### 题解 5：题解：AT_arc102_b [ABC108D] All Your Paths are Different Lengths

- 作者：xxr___（UID 929151）
- 发布时间：2025-04-21 19:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xfvv1trt

首先考虑 $L = 2^n$ 的时候怎么做？

我们发现可以建立 $n$ 个点，且 $i → i + 1$ 连 $0$ 和 $2^{i - 1}$ 权值的边，这样就可以凑出 $[0,2^n)$ 了。

推广到一般的情况，与原来一样，我们设 $L$ 的二进制展开是 $d_1,d_2...d_k$ 满足 $L = \sum 2^{d_i}$ 且 $d_i < d_{i + 1}$。

我们让 $0 - d_k$ 都和特殊情况一样连边，此时可以满足 $[0,2^{d_k})$ 是可以填满的。

并且此时一共有 $2^{d_k}$ 种路径，为了获得 $L$ 条路径，我们把每个 $d_i$ 都向 $n$ 连边，每次连边可以贡献 $2^{d_i}$ 种路径，这样可以保证最后路径总数是可行的。

那么连边的边权该如何保证可行？

我们从小到大考虑，对于每个 $d_i$ 都让 $d_i → n$ 连边权是 $L - 2^{d_i}$ 的边权，并且修改此时的 $L ← L - 2^{d_i}$ 这样做的目的是为了填满前面没有填过的，和不填之前类似的操作填过的数。

一些细节：
1. 因为编号是从 $1$ 开始，所以要把每个点编号加一。
2. 最后 $d_k$ 的时候不要连边，不然路径数量就不是 $L$ 条了。

代码：
```cpp
#include<iostream>

const int N = 21;
int d[N];
int main(){
	std::ios::sync_with_stdio(false);
	std::cin.tie(nullptr);
	int L,cnt = 0,n = 0,m = 0;
	std::cin >> L;
	for(int j = 0;j <= 20; ++ j){
		if(L >> j & 1){
			d[++ cnt] = j;
			++ m;
		}
	}
	d[0] = 0;
	n = d[cnt] + 1,m += n * 2 - 3;
	std::cout << n << ' ' << m << '\n';
	for(int i = 1;i <= cnt; ++ i){
		for(int j = d[i - 1];j < d[i]; ++ j){
			std::cout << j + 1 << ' ' << j + 2 << ' ' << (1 << j) << '\n';
			std::cout << j + 1 << ' ' << j + 2 << ' ' << 0 << '\n';
		}
		if(i != cnt){
			std::cout << d[i] + 1 << ' ' << n << ' ' << (L - (1 << d[i])) << '\n';
			L -= 1 << d[i];
		}
	}
	return 0;
}
```

---

### 题解 6：题解：AT_arc102_b [ABC108D] All Your Paths are Different Lengths

- 作者：xukehg（UID 773878）
- 发布时间：2025-01-15 17:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e66smfhj

vp 时写了一个半小时，构造题是真恶心。

考虑一共只有 $20$ 个点，恰好有 $2^{19} \leq l < 2^{20}$，我们可以构建一个总长 $20$ 个点的链，恰好能覆盖 $[0,2 ^ {19} - 1]$，多了就只取一部分。但有一个问题：还剩一些数，但我们没点了。

~~某人就开始想用三进制甚至四进制了。~~

我们坚信二进制是正确的，考虑不加入新的点怎么做。注意到如果有 $2 ^ {c} - 1 \leq l < 2 ^ {c + 1} - 1$，我们只要加上一条长度为 $2 ^ {c} - 1$，剩下的子结构与之前相同。为了让编号小的连到编号大的，我们不妨将链的权值翻转，让权值大的离 $1$ 更近，我们就可以通过加边不断重复上述过程。边数最大为 $44$，绰绰有余。

[记录。](https://atcoder.jp/contests/arc102/submissions/61705073)

---

### 题解 7：题解 [ARC102B] All Your Paths are Different Lengths

- 作者：Terac（UID 365107）
- 发布时间：2024-03-15 07:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rx8vs7xn

你为了让路径数指数增长，自然想构造一条链，链上每条边都有一条重边，这样路径数就是 $2^{n-1}$ 的。

记 $n=\lfloor\log_2 n\rfloor+1$。对 $\forall i\in[1,n-1]$，连一条 $(i,i+1,0)$ 和一条 $(i,i+1,2^{n-i-1})$ 的边，这样就能构造出 $2^{n-1}$ 条路径，覆盖了 $[0,2^{n-1})$ 的路径长度。

剩下部分也很简单，对于 $i\in[0,n-2]$，若 $L$ 的第 $i$ 位为 $1$ 就连一条 $(1,n-i,lst)$ 的边，并让 $lst\gets lst+2^i$，初始 $lst=2^{n-1}$。注意到边数最多为 $3n$，可以通过。

---

### 题解 8：AT_arc102_b 题解

- 作者：NaOHNaOHNaOH（UID 305855）
- 发布时间：2024-10-04 22:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pyp5bw52

### 题目链接

[All Your Paths are Different Lengths](https://www.luogu.com.cn/problem/AT_arc102_b)

### 思路

我们先对输入的 $L$ 作二进制拆分，不妨设 $\displaystyle L = \sum_{i=1}^D 2^{d_i}$，其中 $d_1 < d_2 < \cdots < d_D$。

我们注意到，题目没有禁止我们创建重边。

那么，我们便可以建立 $D$ 个中间点，对于其中每个点 $i$，都向下一个点连接两条边，边权分别为 $0$ 和 $2^{i-1}$。

而对于每一个 $d_i$ 来说，为了满足边权能够取到每一个数，需要使第 $d_i + 1$ 个点向第 $n$ 个点再连一条边，边权为 $\displaystyle \sum_{j=i+1}^D 2^{d_j}$。

这样便可以满足条件，同时点数个数在 $3\left\lfloor\log_2(L)\right\rfloor$ 级别，不会超出限制。

### 参考代码

对于 $d_i$ 连边的边权处理直接由小到大从 $L$ 中扣除更为简便。

```cpp
// 谁不曾拥抱过一阵风 谁又曾拥有一段醒不过来的梦
int L=rd(),d[30],len;
int n,m;
void Input()
{
	for(int i=0;i<=20;i++)
	{
		if(L>>i&1)
		d[++len]=i-1,m++;
	}
	n=d[len]+2;
	m=m+n*2-3;
	wr(n,m);puts("");
	d[0]=-1;
	for(int i=1;i<=len;L-=(1<<d[i]+1),i++)
	{
		for(int j=d[i-1];j<d[i];j++)
		wr(j+2,j+3,0),puts(""),wr(j+2,j+3,1<<(j+1)),puts("");
		if(i==len)
		break;
		wr(d[i]+2,n,L-(1<<d[i]+1));puts("");
	}
}
void Solve()
{
	// Hello
}
void Output()
{
	// Hello
}
int main()
{
	Input();
	Solve();
	Output();
	return 0;
}
```

---

