# AT_joi2019ho_d コイン集め (Coin Collecting)

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2019ho_d

## 题目描述

在 JOI 氏的收藏室中，有一张巨大的桌子，上面放满了珍贵的硬币。为了清理这张桌子，JOI 氏决定要整理这些硬币，把它们排列整齐。

桌面的大小是 $2\,000\,000\,001 \times 2\,000\,000\,001$，形成一个庞大的网格。列从左到右的编号为 $-1\,000\,000\,000$ 到 $1\,000\,000\,000$，行从下到上的编号为 $-1\,000\,000\,000$ 到 $1\,000\,000\,000$。我们用 $(x, y)$ 表示网格中列号为 $x$，行号为 $y$ 的位置。

桌子上一共有 $2N$ 枚硬币，现在第 $i$ 枚硬币 ($1 \leq i \leq 2N$) 位于位置 $(X_i, Y_i)$。JOI 氏的目标是将这些硬币放到网格左上角的一个小方块中，每个格子恰好放一个。这个小方块由 $(x, y)$ 表示，其中 $1 \leq x \leq N$ 且 $1 \leq y \leq 2$。

为了避免损坏硬币，仅能进行以下操作：选择一枚硬币，并将它移动到与其当前所在位置相邻的另一个格子（即共享一条边的格子）。移动过程中，可以暂时将多个硬币堆叠在一起。JOI 氏希望用尽量少的操作次数实现目标。

现在，给出硬币的数量和它们的初始位置，请编写一个程序，计算用最少多少次操作可以将硬币移到目标位置。

## 输入格式

从标准输入中读取数据，格式如下：

> $N$ $X_1$ $Y_1$ $\vdots$ $X_{2N}$ $Y_{2N}$

## 输出格式

输出一行，表示达成目标位置所需的最小操作次数。

## 样例

### 样例输入 #1

```text
3
0 0
0 4
4 0
2 1
2 5
-1 1
```

### 样例输出 #1

```text
15
```

### 样例输入 #2

```text
4
2 1
2 1
2 1
3 1
3 1
3 1
3 1
3 1
```

### 样例输出 #2

```text
9
```

### 样例输入 #3

```text
5
1000000000 1000000000
-1000000000 1000000000
-1000000000 -1000000000
1000000000 -1000000000
-1 -5
-2 2
2 8
4 7
-2 5
7 3
```

### 样例输出 #3

```text
8000000029
```

## 提示

- 条件限制：
  - $1 \leq N \leq 100\,000$。
  - $-1\,000\,000\,000 \leq X_i \leq 1\,000\,000\,000$ ($1 \leq i \leq 2N$)。
  - $-1\,000\,000\,000 \leq Y_i \leq 1\,000\,000\,000$ ($1 \leq i \leq 2N$)。

- 子任务：
  1. （8 分）$N \leq 10$。
  2. （29 分）$N \leq 1\,000$。
  3. （63 分）没有其他额外的约束条件。

### 示例说明 1
在这个例子中，6 枚硬币的初始位置如下图所示：![2019-ho-t4-fig01.png](https://img.atcoder.jp/joi2019ho/2019-ho-t4-fig01.png)

我们的目标是将硬币移到粗框标记的区域。例如，通过以下路径移动硬币，可以在 15 次操作后实现目标：
- 第 1 枚硬币：$(0, 0) \rightarrow (1, 0) \rightarrow (1, 1) \rightarrow (1, 2)$
- 第 2 枚硬币：$(0, 4) \rightarrow (1, 4) \rightarrow (1, 3) \rightarrow (2, 3) \rightarrow (3, 3) \rightarrow (3, 2)$
- 第 3 枚硬币：$(4, 0) \rightarrow (4, 1) \rightarrow (3, 1)$
- 第 5 枚硬币：$(2, 5) \rightarrow (2, 4) \rightarrow (2, 3) \rightarrow (2, 2)$
- 第 6 枚硬币：$(-1, 1) \rightarrow (0, 1) \rightarrow (1, 1)$

无法在 14 次或更少的操作内达成目标，因此输出为 15。

### 示例说明 2
注意，移动过程中可能会有多个硬币暂时放在同一个格子中。

 **本翻译由 AI 自动生成**

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：题解：AT_joi2019ho_d コイン集め (Coin Collecting)

- 作者：chenzefan（UID 1046121）
- 发布时间：2026-01-25 10:43
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0wr781fs

[题目传送门](https://www.luogu.com.cn/problem/AT_joi2019ho_d)
## 思路
用最简单的语言解决。

首先发现答案集中在 $2\times n$ 的格子中。考虑把不在这里的点全部一道范围内，贪心的先堆在边缘。同时记录一下拉近范围内后这 $2\times n$ 个格子中每个格子上有几个点：
```cpp
for(int i=1,x,y;i<=2*n;i++){
    scanf("%lld%lld",&x,&y);
    if(x<1) ans+=1-x,x=1;
    if(x>n) ans+=x-n,x=n;
    if(y<1) ans+=1-y,y=1;
    if(y>2) ans+=y-2,y=2;
    cnt[x][y]++;
}
```
然后开始贪心的思考。如何将这 $2\times n$ 个点用最小代价排列好呢？

定义变量 $tot1$ 和 $tot2$ 分别表示两行目前是多了点还是少了点。多记为正数，少记为负数。
```cpp
int tot1=0,tot2=0;
for(int i=1;i<=n;i++){
    tot1+=cnt[i][1],tot2+=cnt[i][2];
    while(tot1<=0&&tot2>=2) tot1++,tot2--,ans++;
    while(tot2<=0&&tot1>=2) tot1--,tot2++,ans++;
    tot1--,tot2--;
    ans+=abs(tot1)+abs(tot2);
}
```
用容易理解的话解释就是本来一列只需要 $tot1=tot2=1$，若多了则减去一个弥补上，少了则再来一个弥补上。这样可以做到局部最优且全局最优。

时间复杂度 $O(n)$，不排序的贪心。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=1e5+5;
int t,n,ans,cnt[N][3];
signed main(){
	scanf("%lld",&n);
	for(int i=1;i<=n;i++) cnt[i][1]=cnt[i][2]=0;
	for(int i=1,x,y;i<=2*n;i++){
		scanf("%lld%lld",&x,&y);
		if(x<1) ans+=1-x,x=1;
		if(x>n) ans+=x-n,x=n;
		if(y<1) ans+=1-y,y=1;
		if(y>2) ans+=y-2,y=2;
		cnt[x][y]++;
	}
	int tot1=0,tot2=0;
	for(int i=1;i<=n;i++){
		tot1+=cnt[i][1],tot2+=cnt[i][2];
		while(tot1<=0&&tot2>=2) tot1++,tot2--,ans++;
		while(tot2<=0&&tot1>=2) tot1--,tot2++,ans++;
		tot1--,tot2--;
		ans+=abs(tot1)+abs(tot2);
	}
    printf("%lld",ans);
    return 0;
}
```
[AC 记录。](https://atcoder.jp/contests/joi2019ho/submissions/72744412)

---

### 题解 2：题解：AT_joi2019ho_d コイン集め (Coin Collecting)

- 作者：TP2010（UID 1636468）
- 发布时间：2026-11-04 18:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/95jqp3og

首先可以考虑把所有硬币都移动到 $1\le y\le 2$，$1\le x\le n$。不会影响结果。

然后此时考虑贪心。从左到右依次考虑第 $i$ 列。

然后，在扫过去的同时可能会出现有些多余的硬币，我们记上下分别有 $c_1,c_2$ 的硬币多余。如果 $c<0$，表示留了 $c$ 个空位没有填。

扫的过程中，对于 $c>0$ 的部分，我们需要把这一部分的硬币往后移动，会产生 $c$ 的代价。

对于 $c<0$ 的部分，之后会有这么多硬币进过这里移到前面，所以有 $|c|$ 的代价。

接着，如果在移到某个位置之后，拾取这个位置的硬币，此时发现 $c_1,c_2$ 是一正一负，我们就考虑花费 $1$ 的代价不断移动硬币。

正确性感性理解一下，如果不做交换的话，这些 $|c|$ 的代价都是必须的，也就是顺次排列的代价，如果有了交换，会导致 $|c|$ 减小，不会更劣。

复杂度 $O(n)$。

:::info[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define ll long long 
#define SIZIO (1<<20)
#define pii pair<int,int>
#define gc() (rp1==rp2&&(rp2=(rp1=buf)+fread(buf,1,SIZIO,stdin))==rp1?EOF:*rp1++)
char buf[SIZIO+1],*rp1,*rp2;
inline int read(){
    int d=0,f=0;char ch=gc();
    while (!isdigit(ch)) f|=(ch=='-'),ch=gc();
    while (isdigit(ch)) d=(d<<1)+(d<<3)+ch-'0',ch=gc();
    return f?-d:d;
}
const int N=100005,mod=1e9+7;
int n,cnt[N][3];
ll ans;
signed main(){
    n=read();
    for (int i=1;i<=n*2;i++){
        int x=read(),y=read();
        if (y>2) ans+=y-2,y=2;
        if (y<1) ans+=1-y,y=1;
        if (x>n) ans+=x-n,x=n;
        if (x<1) ans+=1-x,x=1;
        cnt[x][y]++;
    }
    int c1=0,c2=0;
    for (int i=1;i<=n;i++){
        c1+=cnt[i][1]-1,c2+=cnt[i][2]-1;
        while (c1>0&&c2<0) c1--,c2++,ans++;
        while (c1<0&&c2>0) c1++,c2--,ans++;
        ans+=abs(c1)+abs(c2);
    }
    printf("%lld\n",ans);
    return 0;
}

```
:::

---

