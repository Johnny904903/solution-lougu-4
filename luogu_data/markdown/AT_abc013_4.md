# AT_abc013_4 [ABC013D] 阿弥陀

- 难度：提高+/省选−（difficulty=4）
- 标签：倍增
- 提供者：洛谷
- 时间限制：4000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc013_4

## 题目描述

你知道从古至今传承下来的日本传统抽签方法——鬼脚图（日语：阿弥陀籤/あみだくじ）吗？

进行鬼脚图时，首先画出 $N$ 条平行的竖线。接着，在这些竖线之间画 $M$ 条横线。每条横线必须连接相邻的两条竖线，且不能有两条或更多的横线在完全相同的高度上。假设从上往下数的第 $i$ 条横线连接了从左往右数的第 $A_i$ ($1\le A_i < N$) 条竖线和第 $A_i + 1$ 条竖线。

以下是 $N = 5,M = 7,A = \{1,4,3,4,2,3,1\}$ 情况下的鬼脚图示例。抽签时，从某条竖线的顶部出发，沿着线向下走。当遇到横线时，必须转弯，且不能回头向上。例如，在这个鬼脚图中，从左往右数第 $4$ 条竖线顶部开始，最终会到达左边数第 $3$ 条竖线的底部。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc013_4/287d97cea4ffe55ad2fe3822a307197d29129150.png)

以上是普通的鬼脚图。然而，在“大数据”这一术语流行的当下，鬼脚图若想在未来继续存在下去，也需要“大”起来，以迎战“大数据”。

因此，我们考虑通过将多个鬼脚图**纵向连接 $D$ 次**，构造一个巨大的鬼脚图。例如，将上面提到的鬼脚图纵向连接 $2$ 次，可以得到如下示例。在这种情况下，从左边数第 $4$ 条竖线顶部开始抽签，最终会到达左边数第 $5$ 条竖线的底部。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc013_4/ff270a32cd6de8309812dd03feb2e11021ca985c.png)

虽然我们构造了如此巨大的鬼脚图，但如果无法高效计算抽签的结果，这个巨大的鬼脚图也不过是徒有其表的涂鸦。因此，请编写一个程序，对于满足 $1\le k\le N$ 的每个整数 $k$，计算在巨大鬼脚图中，从左边数第 $k$ 条竖线顶部开始抽签，最终会到达左边数第几条竖线底部。

## 输入格式

输入以以下格式通过标准输入提供：

> $N$ $M$ $D$ $A_1$ $A_2$ $\cdots$ $A_M$

- 第 1 行包含 $3$ 个整数，表示初始鬼脚图的竖线数量 $N$（$2\le N\le 10^5$）、横线数量 $M$（$0\le M\le 2 \times 10^5$）、以及将初始鬼脚图纵向连接的次数 $D$（$1\le D\le 10^9$）。
- 第 2 行包含 $M$ 个整数 $A_1, A_2, \cdots, A_M$（$1\le A_i < N$），表示每条横线的连接信息。

## 输出格式

输出 $N$ 行，第 $k$ 行输出一个整数，表示在巨大鬼脚图中，从左边数第 $k$ 条竖线顶部开始抽签，最终会到达左边数第几条竖线底部。

输出的末尾需包含换行符。

### 部分分

测试样例分为 4 组，分别有如下限制条件及分数：

1. 第一组：$D = 1$，全部正确可得 $10$ 分。
2. 第二组：$N\le 1000$ 且 $D\le 1000$，全部正确可得 $20$ 分。
3. 第三组：$N\le 8$，全部正确可得 $20$ 分。
4. 第四组：无额外限制条件，全部正确可得 $50$ 分。

题面译自 [D - 阿弥陀](https://atcoder.jp/contests/abc013/tasks/abc013_4)。翻译来自于 [ChatGPT](https://chatgpt.com) 并进行人工校对，若有误请联系 [rui_er](https://www.luogu.com.cn/user/122461)。

## 样例

### 样例输入 #1

```text
5 7 1
1 4 3 4 2 3 1
```

### 样例输出 #1

```text
4
2
5
3
1
```

### 样例输入 #2

```text
5 7 2
1 4 3 4 2 3 1
```

### 样例输出 #2

```text
3
2
1
5
4
```

### 样例输入 #3

```text
10 20 300
9 1 2 5 8 1 9 3 5 6 4 5 4 6 8 3 2 7 9 6
```

### 样例输出 #3

```text
3
7
2
4
5
9
6
1
8
10
```

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解：ABC013D 阿弥陀

- 作者：rui_er（UID 122461）
- 发布时间：2024-11-16 10:31
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/y0tma14m

闲话：这是 AtCoder 宣传片里的题，被我找到了！

先考虑 $D=1$，明显可以 $O(M)$ 模拟预处理出在最上面的每个位置往下走会走到什么位置，之后每次就可以 $O(1)$ 查询了。

当 $D>1$ 时，可以依赖预处理的数据每次 $O(D)$ 暴力查询。又注意到每次对所有位置进行的变换操作是一样的，可以倍增后用类似快速幂的方法优化到 $O(\log D)$。

时间复杂度 $O(M+N\log D)$。

核心代码：

```cpp
//By: OIer rui_er
#define rep(x, y, z) for(int x = (y); x <= (z); ++x)
#define per(x, y, z) for(int x = (y); x >= (z); --x)

const int N = 2e5 + 5;

int n, m, d, a[N], p[N], f[30][N];

int main() {
    ios::sync_with_stdio(false);
    cin.tie(0); cout.tie(0);
    cin >> n >> m >> d;
    rep(i, 1, m) cin >> a[i];
    rep(i, 1, n) p[i] = i;
    rep(i, 1, m) swap(p[a[i]], p[a[i] + 1]);
    rep(i, 1, n) f[0][p[i]] = i;
    rep(j, 1, 29) rep(i, 1, n) f[j][i] = f[j - 1][f[j - 1][i]];
    rep(i, 1, n) {
        int u = i;
        per(j, 29, 0) if((d >> j) & 1) u = f[j][u];
        cout << u << endl;
    }
    return 0;
}
```

---

### 题解 2：ABC013D 阿弥陀

- 作者：ImmatureDreamer（UID 1286053）
- 发布时间：2024-02-21 17:29
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/kjeq6r7c

::::info[闲话]
这题是这个宣传片的题。

![](bilibili:BV17g4y1P7PR)
::::

---

可以 $\Theta(M)$ 地预处理从每条竖线顶部开始，走到的是哪一条竖线底部。

注意到 $D \le 10^9$，又因为已经得到了所有起点的答案，故若已知走了若干个图到达的终点，将该点作为新起点，则可以推知更多情况。因此考虑使用倍增优化枚举。

设 $st_{i,j}$ 为从第 $i$ 条竖线顶端开始走，走 $2^j$ 个图，到达的是哪条竖线底部。转移方程为：

$$
st_{i,j} = st_{st_{i,j-1},j-1}
$$

这样，就可以使用多个 $2$ 的次幂的答案，每次走 $2$ 的若干次幂个图，直到走过 $D$ 个图。

时间复杂度为 $\Theta(M + N \log_2 D)$。

---

```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define int long long

const int N = 2e5 + 5, M = 1e9, L = __lg(M) + 2;
int n, m, d, a[N], st[N][L], to[N];
// to[i]：从第 i 条竖线顶端开始走一个图，到达的哪条竖线底部

signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	
	cin >> n >> m >> d;
	for(int i = 1; i <= n; ++ i)
		to[i] = i; // 初始为自己
	for(int i = 1; i <= m; ++ i)
		cin >> a[i];
	for(int i = 1; i <= m; ++ i)
		swap(to[a[i]], to[a[i] + 1]); // 这一对可以相互到达
	for(int i = 1; i <= n; ++ i)
		st[to[i]][0] = i; // 走 2^0=1 个图的情况
	for(int j = 1; j < L; ++ j)
		for(int i = 1; i <= n; ++ i)
			st[i][j] = st[st[i][j - 1]][j - 1]; // 转移
	for(int i = 1; i <= n; ++ i){
		int p = i;
		for(int j = L - 1; j >= 0; -- j)
			if(d & (1 << j)) // 二进制拆分
				p = st[p][j]; // 答案拼凑出 d 个图
		cout << p << "\n";
	}
	
	return 0;
}
```

---

### 题解 3：题解：AT_abc013_4 [ABC013D] 阿弥陀

- 作者：dessell（UID 834967）
- 发布时间：2025-12-21 15:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6v2eq1ii

## [题目传送门](https://www.luogu.com.cn/problem/AT_abc013_4)

## 思路
首先如果朴素暴力模拟的话时间肯定会炸，需考虑优化。发现对于每一条线，预处理出他第一次的终点，时间复杂度为 $O(M)$。后面的情况都只需基于前面，可以 $O(1)$ 查询，自然想到倍增。定义 $st[i][j]$ 表示从第 $i$ 条线开始，走过 $2^j$ 个图后的终点，转移就是 `st[i][j]=st[st[i][j-1]][j-1]`，时间复杂度 $O(M+N\log D)$。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m,d,a[200010],st[200010][25],p[200010];//st[i][j]表示从i开始，走2^j个图后的位置。p[i]用来初始化，表示第i条线走完后在哪个位置 
signed main(){
	cin>>n>>m>>d;
	for(int i=1;i<=n;i++) p[i]=i;
	for(int i=1;i<=m;i++) cin>>a[i];
	for(int i=1;i<=m;i++) swap(p[a[i]],p[a[i]+1]);
	for(int i=1;i<=n;i++) st[p[i]][0]=i;
	for(int j=1;j<=20;j++){
		for(int i=1;i<=n;i++){
			st[i][j]=st[st[i][j-1]][j-1];
		}
	}
	for(int i=1;i<=n;i++){
		int x=i;
		for(int j=20;j>=0;j--){
			if(d&(1<<j)){
				x=st[x][j];
			}
		}
		cout<<x<<"\n";
	}
    return 0;
}
```

---

### 题解 4：题解：AT_abc013_4 [ABC013D] 阿弥陀

- 作者：KID2695（UID 544696）
- 发布时间：2025-11-03 08:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ygleuty6

朴素的思路是处理出单张图上每一条线走下来会到哪一条线，然后迭代 $D$ 次，时间复杂度爆炸，我们考虑优化。

首先对于处理每条线走下来会到哪这一部分，我们可以发现它只有 $M$ 次更新，根本没必要 $N^2$ 的模拟，我们记 $ys_i$ 表示最终会到达 $i$ 号竖线的是哪一条竖线，每次交换 $ys_{a_i}$ 和 $ys_{a_i+1}$ 就行了，道理是好理解的，这里不过多赘述了。

然后对于迭代部分，我们发现实质是一条链从前往后走若干步到达的点，可以倍增优化。

好了，展示代码。

```cpp
#include<iostream>
#include<cstdio>
#include<cstring>
#include<string>
#include<algorithm>
#include<cmath>
#define ll long long
//#define int long long
#define FOR(i,a,b) for(int i=(a);i<=(b);++i)
#define RFOR(i,a,b) for(int i=(a);i>=(b);--i)
#define rop(i,a,b) for(int i=(a);i<(b);++i)
#define rep(i,a,b) for(int i=(a);i>(b);--i)
using namespace std;
int iread(){int x=0,y=1;char c=getchar();while(c<'0'||c>'9'){if(c=='-') y=-1;c=getchar();}while('0'<=c&&c<='9'){x=(x<<3)+(x<<1)+(c^'0');c=getchar();}return x*y;}
ll lread(){ll x=0,y=1;char c=getchar();while(c<'0'||c>'9'){if(c=='-') y=-1;c=getchar();}while('0'<=c&&c<='9'){x=(x<<3)+(x<<1)+(c^'0');c=getchar();}return x*y;}
const int N=1e5+5;
int n,m,d,a[N<<1],ys[N],st[N][32];
signed main(){int T=1;while(T--){
	n=iread();m=iread();d=iread();
	FOR(i,1,m) a[i]=iread();
	FOR(i,1,n) ys[i]=i;
	FOR(i,1,m) swap(ys[a[i]],ys[a[i]+1]);
	FOR(i,1,n) st[ys[i]][0]=i;
	FOR(j,1,30){
		FOR(i,1,n){
			st[i][j]=st[st[i][j-1]][j-1];
		}
	}
	FOR(i,1,n){
		int x=i;
		int tmp=0;
		RFOR(j,30,0){
			if(tmp+(1ll<<j)<=d){
				tmp+=(1<<j);
				x=st[x][j];
			}
		}
		printf("%d\n",x);
	}
}return 0;}
```

---

### 题解 5：题解：AT_abc013_4 [ABC013D] 阿弥陀

- 作者：smart_stupid（UID 928955）
- 发布时间：2025-10-20 21:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/av01ewlh

某天闲逛 B 站时看到了疑似用户整活的 AtCoder PV，里面的题我找到了原题。

![](bilibili:av828056570)

我觉得这个视频帅爆了，然后就写了宣传片中的题。

## 思路

我们把 $M$ 根线条称作一个循环节。

首先，用 $O(M)$ 的时间复杂度算出在一个循环节中，从左到右第 $i$ 根线最终到哪里。考虑从下到上加线条，一开始每根线都到它自己，每加一个线条，线条连接的两根竖线就交换它们的答案。我们把每根竖线的答案记作 $P$。

现在有了一个循环节的 $P$，我们要求答案 $Q$，我们让乘法运算 $P \times Q$ 代表对于每一个 $i$，答案 $R_i$ 为 $P_{Q_i}$。$P^k$ 代表这种乘法运算下的幂运算。首先，根据其定义，$P^{a+b}=P^a \times P^b$。然后根据快速幂的原理，我们可以计算 $P^1,P^2,P^4\dots P^{2^k}$ 的排列，然后把 $D$ 二进制拆分的结果，把相应的 $P$ 乘起来，得到答案。时间复杂度为 $O(N \log D + M)$。

### AC CODE：

```cpp
#include <bits/stdc++.h>
typedef long long ll;
typedef unsigned long long ull;
typedef double lf;
typedef long double ld;
using namespace std;
int n, m, d, a[200100];
vector<int> p, ans; // 该数组记录单个循环节第 i 列的答案
vector<int> mul(vector<int> &a, vector<int> &b) { // 单次乘法
	vector<int> c;
	for (auto i : a) {
		c.push_back(b[i]);
	}
	return c;
}
void fpow(ll x) { // 快速幂
	for (int i = 0; i <= n; i++) ans.push_back(i);
	while (x) {
		if (x & 1) {
			ans = mul(ans, p);
		}
		p = mul(p, p), x >>= 1;
	}
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin >> n >> m >> d;
	for (int i = 1; i <= m; i++) {
		cin >> a[i];
	}
	for (int i = 0; i <= n; i++) {
		p.push_back(i);
	}
	for (int i = m; i >= 1; i--) {
		swap(p[a[i]], p[a[i] + 1]);
	}
	fpow(d);
	for (int i = 1; i <= n; i++) {
		cout << ans[i] << '\n';
	}
	return 0;
}
```

---

