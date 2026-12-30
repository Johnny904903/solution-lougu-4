# AT_agc006_e [AGC006E] Rotate 3x3

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc006_e

## 题目描述

有一个纵向 $3$ 格、横向 $N$ 格的网格。自上而下的第 $i$ 行，自左而右的第 $j$ 列的格子记为 $(i, j)$。最初，格子 $(i, j)$ 上写着整数 $i + 3j - 3$。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_agc006_e/9bdb2ec90d32648ff6191a35e2dd63250b655bcb.png) $N=5$ 时的网格

すぬけ君可以进行若干次如下操作：

- 选择一个 $3 \times 3$ 的正方形区域，将该区域内的整数整体旋转 $180^\circ$。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_agc006_e/ebfbe5eb7eb7ce841a56e6c62e411a6ccd7ffc03.png) 操作序列示例（蓝色正方形为操作区域）

すぬけ君的目标是使得格子 $(i, j)$ 上写着整数 $a_{i,j}$。请判断すぬけ君是否能够达成目标。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $a_{1,1}$ $a_{1,2}$ $\ldots$ $a_{1,N}$ $a_{2,1}$ $a_{2,2}$ $\ldots$ $a_{2,N}$ $a_{3,1}$ $a_{3,2}$ $\ldots$ $a_{3,N}$

## 输出格式

如果すぬけ君能够达成目标，输出 `Yes`；否则输出 `No`。

## 样例

### 样例输入 #1

```text
5
9 6 15 12 1
8 5 14 11 2
7 4 13 10 3
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
5
1 2 3 4 5
6 7 8 9 10
11 12 13 14 15
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
5
1 4 7 10 13
2 5 8 11 14
3 6 9 12 15
```

### 样例输出 #3

```text
Yes
```

### 样例输入 #4

```text
6
15 10 3 4 9 16
14 11 2 5 8 17
13 12 1 6 7 18
```

### 样例输出 #4

```text
Yes
```

### 样例输入 #5

```text
7
21 12 1 16 13 6 7
20 11 2 17 14 5 8
19 10 3 18 15 4 9
```

### 样例输出 #5

```text
No
```

## 提示

### 限制

- $5 \leq N \leq 10^5$
- $1 \leq a_{i,j} \leq 3N$
- 所有 $a_{i,j}$ 互不相同。

### 样例解释 1

这是题目描述中的图示例。

### 样例解释 3

初始状态已经是目标排列。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解 AT2166 【[AGC006E] Rotate 3x3】

- 作者：Time_tears（UID 112569）
- 发布时间：2021-02-02 11:07
- 点赞：23
- 原文链接：https://www.luogu.com.cn/article/k3s0to06

提供一个思路小有不同的做法。

首先肯定是直接判掉每一列不合法的情况，然后把每一列看成一个数，但有正负之分。

然后我们发现一次操作是形如: $swap(x_{i},x_{x+2})$ 的，所以每一次操作是不会改变这一列的奇偶性的

By the way，有一道类似的题思想也是这个，算是这道题的简化版，大家可以做一下，还是很妙（[[AGC003C] BBuBBBlesort!](https://www.luogu.com.cn/problem/AT2003)）。

接着刚才的思路，既然操作不会改变奇偶性，我们可以分奇数和偶数列来考虑，下面只考虑奇数列。

对于奇数列考虑怎样换到它，显然是用奇数列的1,2,3,...(即原序列1,3,5...)通过一些交换得到，最小的交换次数就是逆序对数。

但是我们还需满足正负的要求，注意到若只交换奇数列，每个数的正负是已经确定的了，交换一次就乘 $-1$ ，但我们还可以交换偶数列，通过偶数列来改变正负。

而偶数列的有效交换次数也是确定的，所以可以判断奇偶性来判断是否可行。

具体我们可以看看代码实现，我的这份代码是 $O(nlogn)$ 的，因为要求逆序对数，其他大佬诸如 @Fee_clе6418，都可以直接换，据他说复杂度为 $O(n)$,orz,orz,orz。

上代码：

```cpp
#include<bits/stdc++.h>
#define N 100005
#define lowbit(x) x&-x
using namespace std;
int c[2][N],cnt[2];
int n,f[4][N],wz[2][N];
long long sx[2],ans[2];
const int inf=0x3f3f3f3f,mod=998244353;
inline int read() {
	int s=0,f=0;
	char ch=getchar();
	while(ch<48||ch>57)f=(ch=='-'),ch=getchar();
	while(ch>47&&ch<58)s=(s<<1)+(s<<3)+(ch^48),ch=getchar();
	return f?-s:s;
}
void Get(int x,int bj) {
	if((f[1][x]+2)/3!=(f[2][x]+2)/3)puts("No"),exit(0);
	if((f[1][x]+2)/3!=(f[3][x]+2)/3)puts("No"),exit(0);
	if((f[2][x]+2)/3!=(f[3][x]+2)/3)puts("No"),exit(0);
	if(f[1][x]<f[2][x]&&f[2][x]<f[3][x]) {
		if((((f[1][x]+2)/3)&1)!=bj)puts("No"),exit(0);
		wz[bj][++cnt[bj]]=(f[1][x]+5)/6;
		return;
	}
	if(f[1][x]>f[2][x]&&f[2][x]>f[3][x]) {
		if((((f[1][x]+2)/3)&1)!=bj)puts("No"),exit(0);
		wz[bj][++cnt[bj]]=(f[1][x]+5)/6,++sx[bj];
		return;
	}
	puts("No"),exit(0);
}
int Ask(int opt,int x) {
	int ans=0;
	for(; x; x-=lowbit(x))ans+=c[opt][x];
	return ans;
}
void Add(int opt,int x) {
	for(; x<=n; x+=lowbit(x))++c[opt][x];
}
int main() {
	n=read();
	for(int i=1; i<=3; ++i)for(int j=1; j<=n; ++j)f[i][j]=read();
	for(int j=1; j<=n; ++j)Get(j,j&1);
	for(int i=cnt[0]; i; --i)ans[0]+=Ask(0,wz[0][i]),Add(0,wz[0][i]);
	for(int i=cnt[1]; i; --i)ans[1]+=Ask(1,wz[1][i]),Add(1,wz[1][i]);
	if((ans[0]&1)^(sx[1]&1))return puts("No"),0;//ans是逆序对数，sx是奇数列和偶数列需要由正到负的次数
	if((ans[1]&1)^(sx[0]&1))return puts("No"),0;
	puts("Yes");
	return 0;
}
```

如果我的题解给你带来了帮助，点一个赞吧。

如果有问题，可以发到讨论，我私信告诉您。

---

### 题解 2：题解 AT2166 【[AGC006E] Rotate 3x3】

- 作者：ez_lcw（UID 118318）
- 发布时间：2020-10-17 13:40
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/vow0ht65

首先通过一堆判断先把显而易见的错误给判掉。（比如一列的数字不是连续的、要换到的列数当前列相差为奇数等）。

然后发现一个很重要的结论：**我们可以把任意隔着一列的两列同时颠倒**。这一部分的证明很多大佬都已经详细讲过了，所以我只讲发现这个结论之后应该怎么做。

这个结论有什么用呢？

发现对于任意两个列数奇偶性相同的列，我们可以先通过旋转操作将他们转到只隔着一列的情况，然后再用这个结论将两列同时颠倒，然后再转回这两列原来的位置。也就是说，**我们可以通过上述操作让两个列数奇偶性相同的列同时颠倒**，记这种操作为 $\operatorname{flip}$。

那么当列的顺序已经排好了，只是有些列还是颠倒着的情况下，如果颠倒的奇数列有偶数个，我们就可以通过 $\operatorname{flip}$ 操作将这些奇数列全部颠倒回来。偶数列同理。

不妨设 $tot_0$ 表示：假设所有的偶数列中，有 $k$ 列是倒序的，然后取 $tot_0$ 为 $k$ 的奇偶性，即 $tot_0=k\bmod 2$；设 $tot_1$ 表示：假设所有的奇数列中，有 $k$ 列是倒序的，然后取 $tot_1$ 为 $k$ 的奇偶性，即 $tot_1=k\bmod 2$。

**那么只有当 $tot_0$ 和 $tot_1$ 都为 $0$ 时，即需要颠倒的奇数列和偶数列的数量都是偶数时，我们才能通过操作让所有的列颠倒回来。**

**也就是说，在列的顺序排好的情况下，若 $tot_0$ 和 $tot_1$ 都为 $0$，就输出 ```Yes```，否则输出 ```No```。**

**那么我们现在要做的就是找出一种方式让列的顺序排好，不用管每一列上下是否颠倒，但要同时维护 $tot_0$ 和 $tot_1$。**

设 $to_i$ 表示当前矩阵的第 $i$ 列原本应该在矩阵中的第几列，那么我们的目的就是让所有的 $to_i=i$。

然后考虑一次操作，我们要 $180\degree$ 旋转某一个 $3\times 3$ 的矩阵，不妨设这个矩阵的列数是从第 $a$ 列一直到第 $a+2$ 列，记这种操作叫 $\operatorname{rotate}(a)$。（下文中注意和 $\operatorname{flip}$ 区分）

那么进行一次操作，对于这个 $3\times 3$ 的矩阵来说，其实就是把第 $a$ 列和第 $a+2$ 列交换，然后再把第 $1$ 行和第 $3$ 列交换。

转化到 $tot$ 和 $to$ 的变化上来：

将第 $a$ 列与第 $a+2$ 列交换后：第 $a$ 列要去的列数由 $to_a$ 变成了 $to_{a+2}$，所以这个操作的实质就是交换 $to_a$ 和 $to_{a+2}$。

将第 $1$ 行和第 $3$ 行交换后：由于 $a$ 与 $a+2$ 奇偶性相同，所以 $tot_{a\bmod 2}$ 实际上没有变化，而第 $a+1$ 列被上下交换会导致 $tot_{(a+1)\bmod2}$ 取反。

更进一步：考虑交换第 $x$ 列 $A$ 和第 $y$ 列 $B$，其中 $x$、$y$ 奇偶性相同，并设 $x\bmod 2$ 为 $p$。

也就是说我们先通过 $\dfrac{(y-2)-x}{2}$次 $\operatorname{rotate}$ 操作将 $A$ 从第 $x$ 列转到第 $y-2$ 列，然后再旋转 $1$ 次让 $A$、$B$ 交换，即进行操作 $\operatorname{rotate}(y-2)$，然后再通过 $\dfrac{(y-2)-x}{2}$ 次 $\operatorname{rotate}$ 操作将 $B$ 从第 $y-2$ 列旋转到第 $x$ 列。

对于 $to$ 来说，发现操作的效果是交换 $to_x$ 和 $to_y$。

对于 $tot$ 来说，发现一共 $\operatorname{rotate}$ 了 $\dfrac{(y-2)-x}{2}+\dfrac{(y-2)-x}{2}+1=y-x-1$ 次，共奇数次。并且每次 $\operatorname{rotate}$ 都是让 $tot_{p\operatorname{xor}1}$ 取反，所以总的效果就是让 $tot_{p\operatorname{xor}1}$ 取反。

所以我们可以 $O(1)$ 处理出交换第 $x$ 列和第 $y$ 列后的变化，而且交换两列已经转化到交换 $to$ 上来了。

现在重新理一下我们要做的东西：给出一个初始序列 $a=to_1,to_2,\cdots,to_n$，给出一个目标序列 $b=1,2,\cdots,n$，然后现在每次可以交换任意两个数，问你怎么从 $a$ 序列变到 $b$ 序列。

~~这不是 sb 题吗？（逃~~

我们就通过把 $a$ 序列中的 $1$ 交换到第一个位置来，然后再把 $a$ 序列中的 $2$ 交换到第二个位置来……以此类推。

有些题解是通过置换的方法来实现将 $a$ 序列变成 $b$ 序列的，也可以，但其实想得太复杂了。

最后交换完判断一下 $tot_0$ 和 $tot_1$ 是否都为 $0$ 就好了。

时间复杂度 $O(n)$。

代码如下：

```cpp
#include<bits/stdc++.h>

#define N 100010

using namespace std;

int n,a[4][N],to[N],where[N];//where[i]表示i在to中出现的位置，即满足to[where[i]]=i 
bool tot[2]; 

void fail()
{
	puts("No");
	exit(0);
}

int main()
{
	scanf("%d",&n);
	for(int i=1;i<=3;i++)
		for(int j=1;j<=n;j++)
			scanf("%d",&a[i][j]);
	for(int i=1;i<=n;i++)
	{
		if((a[1][i]==a[2][i]-1&&a[2][i]+1==a[3][i]&&!(a[3][i]%3))||(a[1][i]==a[2][i]+1&&a[2][i]-1==a[3][i]&&!(a[1][i]%3)))
		{
			to[i]=(a[2][i]+1)/3;
			where[to[i]]=i;
			if((i-to[i])&1) fail();
			if(a[1][i]>a[2][i]) tot[i&1]^=1;
		}
		else fail();
	}
	for(int i=1;i<=n;i++)
	{
		if(i==where[i]) continue;
		where[to[i]]=where[i];
		swap(to[i],to[where[i]]);
		tot[i&1^1]^=1;
	}
	if(tot[0]||tot[1]) puts("No");
	else puts("Yes");
	return 0;
}
```

---

### 题解 3：题解：AT_agc006_e [AGC006E] Rotate 3x3

- 作者：西江月·定风波（UID 482610）
- 发布时间：2024-11-13 13:00
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/qkkvp2mt

观察性质。一个显然的性质是一列上下翻转两次等价于不翻转。由此得出另一个显然的性质是，把操作步骤倒过来，就可以从给出的状态还原到初始的状态。还原显然更好写，所以我们判断能否还原即可。

先放一个推论：在一定区间内，存在一种操作方案使得两个距离为 $2$ 的列各自上下翻转。

操作方法：

假设要各自上下翻转的两列为 $i$ 和 $i+2$ 列。

则依次操作 $[i-1,i+1]$，$[i+1,i+3]$，重复三次。

证明：每两次操作后，原先的第 $i-1$ 列先被移动到了 $i+3$ 的位置，第 $i+3$ 列被移动到了 $i+1$，第 $i+1$ 列被移动到了 $i-1$。原先的第 $[i,i+3]$ 列上下翻转。

这样操作三轮后，$i-1$ 被移到了 $i+3$，又移动到 $i+1$，最后移动回 $i-1$。$i+1$ 和 $i+3$ 同理。这三列每一轮有两列会上下翻转，一列不翻转，因为这三列在轮换，所以每一列有两轮会被上下翻转，最终这三列回到原来位置并且等价于没有翻转。

然后考虑第 $i$ 列和第 $i+2$ 列。这两列不会改变列的位置，只会上下翻转，其中 $[i-1,i+1]$ 使得第 $i$ 列翻转，$[i+1,i+3]$ 使得第 $i+2$ 列翻转。这两列在操作中翻转了 $3$ 次，所以和原来比较会上下翻转。

再放一个推论：相邻的四列能一起上下翻转。

假设这四列为 $i,i+1,i+2,i+3$。我们依次操作 $[i,i+2]$ 和 $[i+1,i+3]$，操作两轮。

证明：操作 $[i,i+2]$ 再操作 $[i+1,i+3]$ 会使得 $i+2$ 和 $i$ 两列互换位置，$i+3$ 和 $i+1$ 两列互换位置，原来的第 $i$ 和 $i+1$ 两列不上下翻转，其余两列上下翻转。

我们再进行一次操作，四列就换回了原来的位置，这一轮操作中，最初的 $i$ 和 $i+1$ 列翻转了，$i+2$ 和 $i+3$ 两列不翻转，这样四列都上下翻转了，回到了原来的位置。

有了这两个推论，我们进一步得出一个结论：我们可以使得任意奇偶性相同的两列同时翻转。

首先，如果 $i$ 和 $i+2$ 两列同时翻转了，我们把 $i+2$ 和 $i+4$ 两列翻转一次，就可以使得 $i+2$ 复原，$i$ 和 $i+4$ 翻转了。以此类推。

然后就是处理第一个推论的局限性。注意到第一个推论的 $i$ 不能是 $1$（否则 $i-1$）不合法，也不能是 $n-2,n-1,n$（否则 $i+3$）不合法，这意味着我们无法用这个结论翻转第 $1$ 和第 $n$ 列（第 $n-2$ 和 $n-1$ 列可以通过 $n-4$ 和 $n-3$ 列翻转）。

但是我们可以注意到，如果把 $[1,4]$ 列全部上下翻转，再让第 $2$ 和第 $4$ 列分别翻转，这等价于第 $1$ 和 $3$ 两列同时翻转；如果把 $[n-3,n]$ 列全部上下翻转，再让第 $n-3$ 和第 $n-1$ 列同时翻转，这等价于第 $n-2$ 和 $n$ 两列同时翻转。

把这些综合起来，就是本题最为重要的结论：任意奇偶性相同的两列可以通过操作分别上下翻转，其余列保持原样。

既然有了这个结论，只要每一列都在正确的位置，且奇数列和偶数列需要翻转的列数均为偶数就有解了。

现在我们的问题是如何让每一列都在正确的位置。

注意到我们进行操作后，每一列的奇偶性不会改变。这就省下了不少麻烦。

我们再来一个推论：奇偶性相同的两列一定能够交换位置。

假设两列是 $i$ 和 $i+2k$，我们操作 $[i,i+2]$，$[i+2,i+4],\cdots,[i+2k-2,i+2k]$ 一定能够使得这两列交换。

最后我们可以注意到，当每一列都在正确的位置时，奇数列上仍需要翻转的列数和偶数列上仍需要翻转的列数奇偶性唯一。这是因为每一列在交换过程中需要翻转的次数与这一列与目标列的距离有关。

既然这样，我们可以采用贪心的方式，对于每一列，如果当前列所在位置与目标位置不同就交换，否则不操作。由于我们处理到第 $i$ 列时，$[1,i-1]$ 列位置一定正确，我们不会往前交换，只会往后交换。这样最后一定每一列都在正确的位置。然后我们判断奇偶列分别有多少列需要翻转，需要翻转的列数都是偶数就有解，否则至少有一个奇数列一个偶数列处于上下翻转状态，无解。

注意有几种无解状态要特判。

1. 同一列上的数不是连续三个数。

2. 一列上第二行的数不是这一列的中位数（因为第二行的数无论如何不会去到其余行）。顺带一提，一列上第二行的数一定是中位数这个性质可以帮助我们方便地求出目标列。

3. 一列和目标列奇偶性不同。

代码非常简洁：

```cpp
#include<bits/stdc++.h>
using namespace std;
int a[3][100005], n, tar[100005], rtar[100005], rev[2];
void kill(){//特判无解
	cout << "No\n";
	exit(0);
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin >> n;
	for (int i = 0; i < 3; i++)
		for (int j = 1; j <= n; j++)
			cin >> a[i][j];
	for (int j = 1; j <= n; j++){
		if ((a[0][j] + a[1][j] + a[2][j]) % 3)
			kill();
		if (abs(a[0][j] - a[2][j]) != 2)
			kill();
		if (min(a[0][j], min(a[1][j], a[2][j])) % 3 != 1)
			kill();
		if (abs(a[0][j] - a[1][j]) != 1 || abs(a[1][j] - a[2][j]) != 1)//几种无解的特判，有点冗余
			kill();
		tar[j] = (a[1][j] + 1) / 3;//求目标列
		rtar[tar[j]] = j;
		if ((j & 1) != (tar[j] & 1))
			kill();
		if (a[0][j] > a[2][j])
			rev[j & 1] ^= 1;//rev 数组维护奇偶列有多少列要翻转，我们可以仅仅维护奇偶性
	}
	for (int j = 1; j <= n; j++){
		if (j == rtar[j])//暴力交换
			continue;
		rtar[tar[j]] = rtar[j];
		swap(tar[j], tar[rtar[j]]);
		rev[(j & 1) ^ 1] ^= 1;
	}
	if (!rev[0] && !rev[1])//都是偶数，有解
		cout << "Yes\n";
	else
		cout << "No\n";//无解
	return 0;
}
```

---

### 题解 4：AT2166 [AGC006E] Rotate 3x3（奇偶性/逆序对/置换）

- 作者：KaKa_fairy（UID 761140）
- 发布时间：2022-10-13 21:36
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ti4quohm

很老的题了，而且很难。

我们先判掉一些离谱的错误，然后问题就转化为：

* * *

给定一个 $a_1,\dots,a_n$，保证 $|a_1|,\dots,|a_n|$ 是一个 $n$ 排列，保证 $a_i,i$ 同奇偶。

每次操作将相邻的三个数 reverse 且均变成相反数，问最终是否能变为 $1,2,\dots,n$。

* * *

我们手玩这个操作能干啥：

* * *

结论 A：$\forall i\in[2,n-3]$，能将 $a_i,a_{i+2}$ 两者均变为相反数。

```text
 1  2  3  4  5
-3 -2 -1  4  5 [1,3]
-3 -2 -5 -4  1 [3,5]
 5  2  3 -4  1 [1,3]
 5  2 -1  4 -3 [3,5]
 1 -2  5  4 -3 [1,3]
 1 -2  3 -4  5 [3,5]
```

（很类似魔方的类 $\text{URURUR}$ 公式）

* * *

结论 B：将四个相邻的数均变成相反数。

```text
 1  2  3  4
-3 -2 -1  4 [1,3]
-3 -4  1  2 [2,4]
-1  4  3  2 [1,3]
-1 -2 -3 -4 [2,4]
```

结合结论 A，我们可以将**任意两个位置差为 $2$ 的值同取相反数。**

* * *

我们假设 $\{a\}$ 已经按绝对值升序排好，则答案为 YES 当且仅当**奇数位与偶数位上负数个数均为偶数**。

* * *

结论 C：一个序列通过邻项交换排序的交换次数 parity 固定。

证明：一次邻项交换使得总逆序对数 $+1$ 或 $-1$， parity 翻转，所以交换次数的 parity 始终等于总逆序对数的 parity。

* * *

奇数项排序使用的每次交换会将偶数项的负数个数 parity 翻转，偶数项同理。

所以问题就转化为序列提取奇数项或偶数项的逆序对的 parity。

这个 $O(n\log n)$ 就可以做了，但是只求 parity 有 $O(n)$ 做法。

设我们计算 $b_1,\dots,b_n$ 的逆序对数 parity，由结论 C，我们随意构造一种交换的方案使得排好序即可。

* * *

结论 D：通过邻项交换实现的任意两项交换用的交换次数均为奇数。

证明：考虑我们交换位置在 $x<y$ 的两个值，我们先将 $x$ 移到 $y$ 紧邻左侧，用 $y-x-1$ 步，然后交换 $x,y$，用 $1$ 步，再把 $x$ 换回去，用 $y-x+1$ 步。共用奇数步。

* * *

所以我们找到 $\{b\}$ 的置换环集合，对于长度为 $len$ 的环，我们的交换次数 parity 为 $(len-1)\bmod 2$。

```cpp
/*
* Author: KaKa
* Last Modified time: 2022-10-13 21:28:00
* Motto: qwqwqwq
*/
#pragma GCC optimize("Ofast")
#include<bits/stdc++.h>
using namespace std;
#define debug(...) cerr<<"#"<<__LINE__<<": "<<__VA_ARGS__<<endl
#define For(i,j,k) for(int i=(j),i##_=(k);i<=i##_;i++)
#define Rof(i,j,k) for(int i=(j),i##_=(k);i>=i##_;i--)
#define lob lower_bound
#define upb upper_bound
#define fir first
#define sec second
#define mkp make_pair
#define mkt make_tuple
#define siz(x) ((int)(x).size())
#define pb emplace_back
#define ckmx(a,b) a=max(a,b)
#define ckmn(a,b) a=min(a,b)
#define ll long long
#define pi pair<int,int>
#define N 100010
#define low (x&(-x))
int b[N][3],*d,a[N],n,c[2];
bool vis[N];
signed main(){ios::sync_with_stdio(false),cin.tie(nullptr);
	cin>>n;
	For(j,0,2) For(i,1,n) cin>>b[i][j];
	For(i,1,n){
		d=b[i];
		if(d[0]>d[2]) c[i&1]^=1;
		if(abs(d[0]-d[1])!=1 || abs(d[1]-d[2])!=1) return cout<<"No\n",0;
		a[i]=max({d[0],d[1],d[2]})/3;
	}
	For(i,1,n) if((i&1)^(a[i]&1)) return cout<<"No\n",0;
	// For(i,1,n) cout<<a[i]<<"*"; cout<<"\n";
	int x,y;
	For(i,1,n) if(!vis[i]){
		vis[i]=true;
		x=a[i],y=0;
		while(!vis[x]){
			vis[x]=true;
			y^=1;
			x=a[x];
		}
		c[(i&1)^1]^=y;
	}
	cout<<(c[0]||c[1]?"No\n":"Yes\n");
return 0;}
```

---

### 题解 5：题解 AT2166 【[AGC006E] Rotate 3x3】

- 作者：yijan（UID 63398）
- 发布时间：2020-11-13 09:50
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/p35r0le0

一个感觉很可做的 E 。

首先，任意一列内部的三个数自始至终不会变，只会改变上下的顺序。所以我们给每列标号为最小数除以 $3$ 上取整，如果这列是颠倒的就标为负数，例如 $1,2,3$ 标为 $1$ ，$9,8,7$ 标为 $-3$ 。

于是现在我们相当于给定一个数组有正负，每次可以交换一对距离为 $2$ 的数同时给这两个数以及中间的数一起取反，最后需要变成 $1,2,3,\dots ,n$ 。

显然，我们应当对奇偶分开考虑，交换只会发生在奇数内部和偶数内部。

手玩一下五个数或七个数的情况，会发现当我们交换了 $i,j$ ，如果 $i,j$ 都是奇数，那么当 $|i-j| \equiv 1 \pmod 2$ 的时候这两个数会同时变号，并且可以任意选择一个 $[i,j]$ 内部的偶数位置变号。具体操作就是假定要变号的位置是 $k$ ，就先 $i \to k-1$ 再 $j \to k+1$ 然后交换 $i,j$ 再移动回去。

于是会发现一个奇妙的操作：可以让 $i,j$ 先操作一次再操作一次。于是我们可以让奇数或者偶数中的两个位置变换符号！

所以说，我们只需要关心奇数和偶数内部的负号的奇偶性。

由于这个操作的作用顺序是不重要的，我们可以先将上下分别通过交换排序，再通过这种操作来消去符号，也就是看奇数偶数内部的负号个数是否为奇数，若有一边为奇数就不行。所以现在对于交换操作，交换时 $i,j$ 得到的负号就没用了，只有另一边的负号有用。

现在还有一个问题在于如何排序来使上下尽量都是偶数。但是手玩一下发现，排序的时候交换次数的奇偶性是一定的。因为每次交换除了交换的两个元素中间的逆序对改变个数一定是 $2,-2$ 这种，所以交换次数的奇偶性就是逆序对的奇偶性。这个题中可以随便排序，每次把 $1,2,3,\dots ,n$ 归位或者按照置换来最少次数排序都一样的。


```cpp
int n , m;
int A[4][MAXN] , S[MAXN];

int w[2];
int bc[MAXN];
void getit( vi a , int cur ) {
	int re = 0;
	rep( i , 1 , a.size() - 1 ) {
		bc[a[i]] = i;
	}
	rep( i , 1 , a.size() - 1 ) {
		int t = bc[i];
		if( t - i ) w[cur ^ 1] ++;
		swap( a[t] , a[i] );
		bc[a[t]] = t;
	}
}

void solve() {
	cin >> n;
	rep( i , 1 , 3 ) rep( j , 1 , n ) scanf("%d",&A[i][j]);
	rep( i , 1 , n ) {
		int t1 = A[1][i] , t2 = A[2][i] , t3 = A[3][i];
		if( t1 > t3 ) w[~i & 1] ++ , swap( t1 , t3 );
		if( t2 == t1 + 1 && t3 == t2 + 1 ) S[i] = t3 / 3;
		else puts("No") , exit(0);
	}
//	rep( i , 1 , n ) printf("%d ",S[i]); puts("");
	vi a(1);
	for( int i = 1 ; i <= n ; i += 2 ) {
		if( S[i] & 1 ) a.pb( S[i] + 1 >> 1 );
		else puts("No") , exit(0);
	}
	getit( a , 0 );
	a.resize( 1 );
	for( int i = 2 ; i <= n ; i += 2 ) {
		if( S[i] < 0 ) ++ w[1] , S[i] = -S[i];
		if( ~S[i] & 1 ) a.pb( S[i] >> 1 );
		else puts("No") , exit(0);
	}
	getit( a , 1 );
	if( ( w[0] & 1 ) || ( w[1] & 1 ) ) puts("No") , exit(0);
	puts("Yes");
}

signed main() {
//	freopen("input","r",stdin) , freopen("fuckout","w",stdout);
//    int T;cin >> T;while( T-- ) solve();
    solve();
}
```

---

### 题解 6：题解：AT_agc006_e [AGC006E] Rotate 3x3

- 作者：Purslane（UID 120947）
- 发布时间：2024-07-25 23:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/48dvugwd

# Solution

这题真的有黑吗？

考虑先找一找必要条件。显然，我们把每一列当做整体，那么每一列的属性有位置 $p$ 和方向 $d$。

显然每次操作列的位置的奇偶性不变，即必须满足 $p_i \equiv i \pmod 2$。

然后模拟对奇偶位置的排序，得到一个顺序合适但是方向还不满足的组合。

显然上述的排序是必不可少的，和逆序对数相关，可以直接计算。

注意到后续的调整操作，奇数位和偶数位执行的次数都必须是偶数次，否则最后会乱序：那么我们认为操作对中心列的朝向没有影响。

那么发现每次操作，对于旁边列的方向之和的奇偶性不变（朝上是 $0$，朝下是 $1$），那么必要条件呼之欲出：

奇数位置的 $d$ 之和的奇偶性与其 $p$ 的逆序对数的奇偶性相同，偶数位置 $d$ 之和的奇偶性也和其 $p$ 的逆序对数的奇偶性相同。

由于 $n \ge 5$，所以给出一组保持位置不变且修改 $p$ 和 $p+2$ 的 $d$ 的构造。根据这个构造，就可以随手修改使得 $d$ 调整完毕。

$$
ABCDE \to \overline C \overline B \overline A DE \to \overline C \overline B \overline E \overline D A \to EBC \overline D A \to EB \overline A D \overline C \to A \overline B \overline E D \overline C \to A \overline B C \overline D E
$$

UPD：好像还要证明第一列和最后一列的情况，补充第一列即可。

$$
ABCDE \to A \overline D \overline C \overline  B E \to C D \overline  A \overline  B E \to C B A \overline D E \to C \overline B A D E \to \overline A B \overline C DE
$$

中间一步用到了上面那种方法的结论。

复杂度 $O(n \log n)$。

```cpp
#include<bits/stdc++.h>
#define ffor(i,a,b) for(int i=(a);i<=(b);i++)
#define roff(i,a,b) for(int i=(a);i>=(b);i--)
using namespace std;
const int MAXN=1e5+10;
int n,a[4][MAXN],flp[MAXN],pos[MAXN],pre[MAXN],tr[MAXN];
void update(int pos) {
	while(pos<=n) tr[pos]^=1,pos+=pos&-pos;
	return ;	
}
int query(int pos) {
	int ans=0;
	while(pos) ans^=tr[pos],pos-=pos&-pos;
	return ans;	
}
int main() {
	ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
	cin>>n;
	ffor(i,1,3) ffor(j,1,n) cin>>a[i][j];
	ffor(i,1,n) {
		if(a[2][i]==a[1][i]+1&&a[3][i]==a[2][i]+1) {
			if((a[1][i]+2)%3) return cout<<"No",0;
			pos[(a[1][i]+2)/3]=i;	
		}
		else if(a[2][i]==a[3][i]+1&&a[1][i]==a[2][i]+1) {
			if((a[3][i]+2)%3) return cout<<"No",0;
			pos[(a[3][i]+2)/3]=i,flp[(a[3][i]+2)/3]=1;
		}
		else return cout<<"No",0;
	}
	ffor(i,1,n) if((pos[i]-i)%2) return cout<<"No",0;
	int sum[2]={0,0},psl[2]={0,0};
	ffor(i,1,n) sum[i&1]^=flp[i];
	ffor(i,1,n) if(i%2==1) psl[0]^=query(n)^query(pos[i]),update(pos[i]);
	ffor(i,1,n) tr[i]=0;	
	ffor(i,1,n) if(i%2==0) psl[1]^=query(n)^query(pos[i]),update(pos[i]);
	if(sum[0]!=psl[0]||sum[1]!=psl[1]) return cout<<"No",0;
	cout<<"Yes";
	return 0;
}
```

---

### 题解 7：题解：AT_agc006_e [AGC006E] Rotate 3x3

- 作者：yangzichen1203（UID 735509）
- 发布时间：2026-11-20 08:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y939lalj

简单题。

发现每列的 $3$ 个元素是不能动的，列的奇偶性也不能动，考虑先对中间行排序，然后保序翻转上下行。

排序可以用选择排序，每次找到最小值然后 swap 到最前面，每次只会改变 $O(1)$ 个上下状态。

对于 $n=4$，可以翻转 $1111$，对于 $n=5$，可以翻转 $00101$。尝试用线性基刻画所有可达状态，打表发现恰有 $n-2$ 个元素，分别为 $1111000,0111100,\cdots,0001111,0000101$ 的形式，可以 $O(n)$ 求解。

对于充分性，发现奇偶位之间不能相互翻转，线性基指出奇偶位内部可以任意翻转，所以条件充要。

总时间复杂度 $O(n)$。

:::success[Code]
```cpp
#include<bits/stdc++.h>
#define For(i,j,k) for(auto i=(j);i<=(k);i++)
#define dFor(i,j,k) for(auto i=(j);i>=(k);i--)
using namespace std;
#define MAXN 200005
int n,a[3][MAXN];
bool b[MAXN],t[2][MAXN];
int p[MAXN],pos[MAXN];
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n;
    For(i,0,2){
        For(j,1,n){
            cin>>a[i][j];
        }
    }
    For(i,1,n){
        if(a[1][i]%3!=2||a[0][i]+a[2][i]!=a[1][i]*2||abs(a[0][i]-a[1][i])!=1){
            cout<<"No\n";
            return 0;
        }
    }
    For(i,1,n){
        p[i]=(a[1][i]+1)/3;
        b[i]=(a[0][i]>a[2][i]);
        pos[p[i]]=i;
    }
    For(i,1,n){
        int j=pos[i];
        if((j-i)%2!=0){
            cout<<"No\n";
            return 0;
        }
        if(j==i) continue ;
        swap(b[i],b[j]);
        b[i]^=((j-i)/2)%2;
        b[j]^=((j-i)/2)%2;
        b[i+1]^=1;
        swap(p[i],p[j]);
        swap(pos[p[i]],pos[p[j]]);
    }
    For(i,1,n-3){
        if(b[i]){
            b[i]^=1;
            b[i+1]^=1;
            b[i+2]^=1;
            b[i+3]^=1;
        }
    }
    if(b[n-2]){
        b[n-2]^=1;
        b[n]^=1;
    }
    if(b[n-1]||b[n]){
        cout<<"No\n";
    }else{
        cout<<"Yes\n";
    }
    return 0;
}
```

:::

---

### 题解 8：题解：AT_agc006_e [AGC006E] Rotate 3x3

- 作者：jltyzy（UID 1359616）
- 发布时间：2026-11-18 09:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v5vb72op

一次交换操作相当于反转连续的三列，并将左右列交换。可以得到两个显然的必要条件，同一列的三个元素不会分开且只有正反两种状态，每一列只会到达与原始位置奇偶性相同的位置。这样判掉一些不合法的状态。

奇偶位的列分别形成排列，设 $I_o,I_e$ 为奇偶位排列的奇偶性，即交换次数的奇偶性。设 $F_o,F_e$ 为奇偶位倒置列数量的奇偶性。可以发现交换一次奇数列的同时，会反转两个奇数列一个偶数列，所以 $I_o,F_e$ 改变。得到必要条件 $I_o=F_e,I_e=F_o$。

证明充分性我们可以从最终序列构造回原排列。现将列交换回初始位置，此时 $I_o=I_e=0$，则 $F_e,F_o$ 都为偶数，可以尝试反转两个相邻的。题目保证 $n\ge5$，操作 $131313$ 可以得到 $abcde\rightarrow CBAde\rightarrow CBEDa\rightarrow ebcDa\rightarrow ebAdC\rightarrow aBEdC\rightarrow aBcDe$。操作 $1212$ 可以得到 $abcd\rightarrow CBAd\rightarrow CDab\rightarrow Adcb\rightarrow ABCD$。将这两个组合可以得到只反转 $13$ 位置，只反转相邻位置就解决了。还可以由这个操作 $(1,3),(3,5),(5,7)$，完成 $(1,7)$ 的反转，所以这个条件是充要的。

逆序数奇偶性用树状数组做是 $O(n\log n)$，可以通过找置换环做到 $O(n)$，长为 $L$ 的环贡献 $(L-1)\bmod 2$。

```cpp
#include <bits/stdc++.h>
using namespace std;
int a[5][100005],cnt[2],num[2],bit[100005],n;
void add(int x)
{
	for(;x<=n;x+=x&-x)
		bit[x]++;
}
int query(int x)
{
	int res=0;
	for(;x;x-=x&-x)
		res+=bit[x];
	return res;
}
int main()
{
	scanf("%d",&n);
	for(int i=1;i<=3;i++)
		for(int j=1;j<=n;j++)
			scanf("%d",&a[i][j]);
	for(int i=1;i<=n;i++)
	{
		int flag=0;
		if(a[2][i]==a[1][i]+1&&a[3][i]==a[2][i]+1&&a[1][i]%3==1)
			flag=1;
		if(a[2][i]==a[3][i]+1&&a[1][i]==a[2][i]+1&&a[1][i]%3==0)
		{
			cnt[i%2]=(cnt[i%2]+1)%2;
			flag=1;
		}
		if(!flag||(a[1][i]+2)/3%2!=i%2)
		{
			puts("No");
			return 0;
		}
	}
	for(int i=2;i<=n;i+=2)
	{
		int val=(a[1][i]+2)/3;
		num[0]=(num[0]+query(n)-query(val))%2;
		add(val);
	}
	memset(bit,0,sizeof(bit));
	for(int i=1;i<=n;i+=2)
	{
		int val=(a[1][i]+2)/3;
		num[1]=(num[1]+query(n)-query(val))%2;
		add(val);
	}
	if(num[0]==cnt[1]&&num[1]==cnt[0])
		puts("Yes");
	else
		puts("No");
	return 0;
}
```

---

### 题解 9：题解：AT_agc006_e [AGC006E] Rotate 3x3

- 作者：Philia093_SR（UID 1806691）
- 发布时间：2026-09-02 21:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/og58plzz

以下讨论可行方案。

操作分两个维度：$3$ 列均上下颠倒，与 $3$ 列中第一列与第三列的交换。

那么列集合不变，列奇偶不变，第二行不变。

因为颠倒与交换存在抵消，考虑它们的奇偶性即可。

具体地，令 $swap_o$ 表示奇数列交换次数的奇偶性，$flip_o$ 表示奇数列进行颠倒次数的奇偶性，$swap_e$ 和 $flip_e$ 同理。根据操作的描述，显然 $swap_o=flip_e$，且 $swap_e=flip_o$ 加上上述是充要的。

---

### 题解 10：AGC006E 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2024-10-22 21:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/19tqvdnk

[Problem Link](https://www.luogu.com.cn/problem/AT_agc006_e)

**题目大意**

> 给定 $3\times n$ 网格，每次旋转 $3\times 3$ 子矩阵 $180^\circ$，判定是否能得到给定目标网格。
>
> 数据范围：$n\le 10^5$。

**思路分析**

翻转 $3\times 3$ 等价于给每一列的元素反转，然后交换第一列和第三列。

因此每一列的内部元素不变，只有可能反转，那么每列都必须是 $[x-1,x,x+1]$ 或 $[x+1,x,x-1]$。

我们只关心每一列的 $x$ 和其方向，如果方向错误看成 $-x$。

那么我们可以交换 $a_{i-1},a_{i+1}$ 并取反 $a_{i-1},a_i,a_{i+1}$。

使得 $|a_i|=i$ 只要所有 $a_i\equiv i\bmod 2$，看成交换同奇偶的相邻元素，一定可以构造。

只需要调整每个元素的符号，我们发现可以按如下的方式操作：

```
 1  2  3  4  5
-3 -2 -1  4  5 [1,3]
-3 -2 -5 -4  1 [3,5]
 5  2  3 -4  1 [1,3]
 5  2 -1  4 -3 [3,5]
 1 -2  5  4 -3 [1,3]
 1 -2  3 -4  5 [3,5]
```

此时可以取反距离为 $2$ 的两个点。

并且对于 $a_1,a_n$，可以按下述操作先取反 $a_1\sim a_4$ 再取反 $a_2,a_4$：

```
 1  2  3  4
-3 -2 -1  4 [1,3]
-3 -4  1  2 [2,4]
-1  4  3  2 [1,3]
-1 -2 -3 -4 [2,4]
```

因此只要奇数下标和偶数下标中符号错误的元素分别有偶数个即可。

交换奇数下标的两个元素，会让偶数下标中符号错误的元素 $\pm 1$ 个，因此只要求出奇数下标和偶数下标子序列的逆序对奇偶性。

我们知道排列奇偶性等于 $n-c\bmod 2$，其中 $c$ 是置换环数量。

时间复杂度 $\mathcal O(n)$。

**代码呈现**

```cpp
#include<bits/stdc++.h>
using namespace std;
const int MAXN=1e5+5;
int n,a[MAXN][3],p[MAXN];
bool vis[MAXN],x[2];
signed main() {
	scanf("%d",&n);
	for(int i:{0,1,2}) for(int j=1;j<=n;++j) scanf("%d",&a[j][i]);
	for(int i=1;i<=n;++i) {
		if(a[i][1]==a[i][0]+1&&a[i][2]==a[i][1]+1) p[i]=(a[i][1]+1)/3;
		else if(a[i][1]==a[i][0]-1&&a[i][2]==a[i][1]-1) p[i]=-(a[i][1]+1)/3;
		else return puts("No"),0;
		if((i-p[i])&1) return puts("No"),0;
		if(p[i]<0) x[i&1]^=1,p[i]*=-1;
	}
	for(int i=1;i<=n;++i) if(!vis[i]) {
		int k=0;
		for(int j=i;!vis[j];j=p[j]) vis[j]=true,++k;
		x[(i&1)^1]^=(k-1)&1;
	}
	puts(x[0]||x[1]?"No":"Yes");
	return 0;
}
```

---

### 题解 11：题解：AT_agc006_e [AGC006E] Rotate 3x3

- 作者：UKE_Automation（UID 546536）
- 发布时间：2025-07-02 17:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l3jpa0kw

### AGC006E Rotate 3x3

[$\text{Link}$](https://atcoder.jp/contests/agc006/tasks/agc006_e)

首先先考虑倒过来做，即把给出的矩阵还原成原先的样子。

有一些很离谱的错误可以直接判掉。接下来容易发现我们交换不能改变编号的奇偶性，所以原本在奇数列上的现在也得在奇数列上，偶数列同理，这可以再判掉一些无解情况。

接下来我们钦定，每一列如果按照原顺序排列记为正数，否则记作负数。那么一次操作实际上就是先取反再交换。然后我们尝试**归约法**构造，即尝试找到一个更加普适的操作代替原操作。

- **引理 1：**$\forall i\in [2,n-3]$，可以同时取反 $a_i,a_{i+2}$。 

> 考虑如下操作方案：
>
> ```
>  1  2  3  4  5
> -3 -2 -1  4  5
> -3 -2 -5 -4  1
>  5  2  3 -4  1
>  5  2 -1  4 -3
>  1 -2 -5  4 -3
>  1 -2  3 -4  5
> ```

- **引理 2：**$\forall i\in[1,n-3]$，可以同时取反 $a_i\sim a_{i+3}$。

> 考虑如下操作方案：
>
> ```
>  1  2  3  4
> -3 -2 -1  4
> -3 -4  1  2
> -1  4  3  2
> -1 -2 -3 -4
> ```

- **引理 3：**$\forall i\in[1,n-2]$，可以同时取反 $a_i,a_{i+2}$。

> 实际上这是由上面两个引理共同得出的结论。引理 $1$ 已经证明了 $i$ 在中间的可行性，对于 $i$ 在序列两头的情况，我们可以先利用引理 $2$ 对两头取反，然后将不需要取反的部分利用引理 $1$ 变回去即可。

根据上面的引理可以得出一个重要结论：

- 对于编号奇偶性相同的两列，可以将两列同时取反。

有了这个结论之后，我们实际上只需要将列的编号排列正确，然后保证此时奇数列和偶数列上需要取反的列的数量为偶数即可。接下来考虑将列编号排列正确后这个值的奇偶性如何变化。

先考虑排列奇数列上的数字，容易发现，当我们交换相邻的两个奇数列的数字时，奇数列上需要取反的列数量奇偶性不改变，而偶数列上需要取反的列数量奇偶性会发生改变。也就是说我们需要保证，排列奇数列上的数字所用的次数的奇偶性与原先偶数列上需要取反的列数量的奇偶性一致。

我们知道，将一个排列还原至原排列所需的步数是逆序对个数。所以实际上我们的判断条件就是：奇数列的逆序对个数奇偶性等于偶数列上负数的个数奇偶性。同理，我们也需要满足偶数列的逆序对个数奇偶性等于奇数列上负数的个数奇偶性。

直接求逆序对然后判断是 $O(n\log n)$ 的，不过有一个经典结论是逆序对个数奇偶性等于排列长度减去置换环个数，所以可以做到 $O(n)$。

代码写的带老哥：

```cpp
#include <bits/stdc++.h>
#define il inline

using namespace std;

const int Maxn = 2e5 + 5;
il void IOS() {ios::sync_with_stdio(0); cin.tie(0), cout.tie(0);}
il void File() {freopen("in.txt", "r", stdin); freopen("out.txt", "w", stdout);}
bool Beg;

int n, a[5][Maxn], p[Maxn], t[Maxn];

il void Fail() {cout << "No\n"; exit(0);}

il void check(int x) {
	if(a[2][x] == a[1][x] + 1 && a[3][x] == a[1][x] + 2) {
		if((a[3][x] & 1) != (x & 1)) Fail();
		p[x] = a[3][x] / 3, t[x] = 0; 
	}
	else if(a[2][x] == a[3][x] + 1 && a[1][x] == a[3][x] + 2) {
		if((a[1][x] & 1) != (x & 1)) Fail();
		p[x] = a[1][x] / 3, t[x] = 1;
	}
	else Fail();
}

namespace BIT {
	int c[Maxn];
	il void init() {for(int i = 1; i <= n; i++) c[i] = 0;}
	il int lowbit(int x) {return x & (-x);}
	il void mdf(int x, int val) {for(int i = x; i; i -= lowbit(i)) c[i] += val;}
	il int query(int x) {int sum = 0; for(int i = x; i <= n; i += lowbit(i)) sum += c[i]; return sum;}
}

bool End;
il void Usd() {cerr << (&Beg - &End) / 1024.0 / 1024.0 << "MB " << (double)clock() * 1000.0 / CLOCKS_PER_SEC << "ms\n"; }
int main() {
	IOS();
	cin >> n;
	for(int i = 1; i <= 3; i++) {
		for(int j = 1; j <= n; j++) cin >> a[i][j];
	}
	for(int i = 1; i <= n; i++) check(i);
	int s1 = 0, s2 = 0, n1 = 0, n2 = 0;
	for(int i = 1; i <= n; i += 2) {
		s1 += BIT::query(p[i]); s1 &= 1;
		n1 += t[i]; n1 &= 1;
		BIT::mdf(p[i], 1);
	}
	BIT::init();
	for(int i = 2; i <= n; i += 2) {
		s2 += BIT::query(p[i]); s2 &= 1;
		n2 += t[i]; n2 &= 1;
		BIT::mdf(p[i], 1);
	}
	if(s1 != n2 || s2 != n1) Fail();
	cout << "Yes\n";
    Usd();
	return 0;
}

```

---

