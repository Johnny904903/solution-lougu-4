# AT_abc476_f [ABC476F] Chebyshev Cafe

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：2097152 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc476_f

## 题目描述

有一个城市被分为一个 $N$ 行 $N$ 列的网格图，将从上往下第 $i$ 行，从左往右第 $j$ 列的格子记为 $(i,j)$。

你正在计划一次会议。在 $(i,j)$ 中住着 $(A_i\times B_j)\bmod M$ 个参会者。一个人从 $(s_r,s_c)$ 赶到 $(t_r,t_c)$ 的咖啡馆有代价 $\max(|s_r-t_r|,|s_c-t_c|)$。

设 $f(i,j)$ 表示所有参与者赶到位于 $(i,j)$ 的咖啡馆的代价和。

对于每一个格子，它的价值是下式。输出所有格子价值的异或和。

+ $f(i,j)+(i-1)N+(j-1)$

:::info[异或和是什么]
对于非负整数 $A,B$，他们的异或和（写作 $A\oplus B$）定义如下：

+ 将 $A,B$ 改写成二进制，其异或和在二进制下的某一位为 $1$ 当且仅当 $A,B$ 在二进制下的这一位恰好有一个为 $1$。

举个例子，$3\oplus5=6(\text{二进制下：}011_{(2)}\oplus101_{(2)}=110_{(2)})$。

更一般的，非负整数 $p_1,p_2,p_3\ldots,p_k$ 的异或和定义为 $(\ldots((p_1\oplus p_2)\oplus p_3)\oplus\ldots\oplus p_k)$。易证 $p_1,p_2,p_3\cdots,p_k$ 的顺序不影响最终结果。
:::

## 输入格式

输入由标准输入给出，形式如下：

$
N\quad M\\
A_1\quad\ldots\quad A_N\\
B_1\quad\ldots\quad B_N
$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 19
2 3 1 1
3 4 4 10
```

### 样例输出 #1

```text
467
```

### 样例输入 #2

```text
6 67
1 6 9 2 3 1
1 10 3 7 2 2
```

### 样例输出 #2

```text
1021
```

### 样例输入 #3

```text
20 676767
60932 508200 22883 481150 426836 554098 276223 307959 133025 573906 17711 413230 274246 500277 524959 477728 546547 43099 324227 660187
552697 293978 246000 159233 213736 628198 394200 194076 618720 453035 615100 331522 669419 180856 530693 399531 223149 159334 102107 598633
```

### 样例输出 #3

```text
764668547
```

## 提示

### 数据范围

+ $1\le N\le1500\\$
+ $2\le M\le2\times10^6\\$
+ $1\le A_i\le M−1(1\le i\le N)\\$
+ $1\le B_j\le M−1(1\le j\le N)\\$
+ 所有输入值都是整数。

### 样例 1 解释

每个格子里的参与者数量如下：$ \displaystyle \begin{bmatrix} 6 & 8 & 8 & 1 \\ 9 & 12 & 12 & 11 \\ 3 & 4 & 4 & 10 \\ 3 & 4 & 4 & 10 \end{bmatrix} $。

举个例子，$f(1,2)=176$，由 $16$ 个数加和而来：

+ 格子 $(1,1)$ 中的 $6$ 个人总共产生了 $6\times1=6$ 的代价，其中每个人赶路产生代价 $\max(|1-1|,\ |1-2|)=1$。
+ 格子 $(1,2)$ 中的 $8$ 个人总共产生了 $8\times0=0$ 的代价，其中每个人赶路产生代价 $\max(|1-1|,\ |2-2|)=0$。
+ 格子 $(1,3)$ 中的 $8$ 个人总共产生了 $8\times1=8$ 的代价，其中每个人赶路产生代价 $\max(|1-1|,\ |3-2|)=1$。
+ 格子 $(1,4)$ 中的 $1$ 个人总共产生了 $1\times2=2$ 的代价，其中每个人赶路产生代价 $\max(|1-1|,\ |4-2|)=2$。
+ $\vdots$
+ 格子 $(4,1)$ 中的 $3$ 个人总共产生了 $3\times3=9$ 的代价，其中每个人赶路产生代价 $\max(|4-1|,\ |1-2|)=3$。
+ 格子 $(4,2)$ 中的 $4$ 个人总共产生了 $4\times3=12$ 的代价，其中每个人赶路产生代价 $\max(|4-1|,\ |2-2|)=3$。
+ 格子 $(4,3)$ 中的 $4$ 个人总共产生了 $4\times3=12$ 的代价，其中每个人赶路产生代价 $\max(|4-1|,\ |3-2|)=3$。
+ 格子 $(4,4)$ 中的 $10$ 个人总共产生了 $10\times3=30$ 的代价，其中每个人赶路产生代价 $\max(|4-1|,\ |4-2|)=3$。


每一个格子的 $ f(i,j) $ 如下：$ \displaystyle \begin{bmatrix} 220 & 176 & 179 & 224 \\ 199 & 140 & 136 & 182 \\ 212 & 159 & 143 & 178 \\ 255 & 215 & 201 & 218 \end{bmatrix} $ .

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：AC_borten_qwq（UID 1750607）
- 发布时间：2026-09-22 13:07
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/oyptvnwm

## 思路

由于 $n\le 1500$，所以 $O(n^2)$ 的复杂度也可以。

那么我们就先把每一个格子上的人数都算出来。然后我们再计算每个格子到所有人的切比雪夫距离之和。

![](https://cdn.luogu.com.cn/upload/image_hosting/s7jc9fwj.webp)

我们用一张图可以讲的更直观一点，此时目标是算都汇聚到红色点的贡献。

通过这张图，我们发现，绿色矩形内所有的人到绿色点的切比雪夫距离变成到红色点的切比雪夫距离时，都 $+1$。于是我们可以记 $e_{i,j,0}$ 表示到点 $(i,j)$ 时，其左上方整个矩形里所有人的贡献之和，记 $e_{i,j,1}$ 表示到点 $(i,j)$ 时，其左上方整个矩形里人数之和。对于在绿色矩形之内的，贡献就是 $e_{i-1,j-1,0}+e_{i-1,j-1,1}$。对于它这一列和它这一行的贡献，我们稍后再说。这样，从左上角往右下角转移即可。

蓝色矩形内所有的人到蓝色点的切比雪夫距离变成到红色点的切比雪夫距离时，都 $+1$。于是我们可以记 $e_{i,j,2}$ 表示到点 $(i,j)$ 时，其右上方整个矩形里所有人的贡献之和，记 $e_{i,j,3}$ 表示到点 $(i,j)$ 时，其右上方整个矩形里人数之和。对于在蓝色矩形之内的，贡献就是 $e_{i-1,j+1,2}+e_{i-1,j+1,3}$。

对于左下角（黄色），右下角（紫色），也同理。

然后我们考虑怎么算这个点正上方所有点的人的贡献之和。假设我们现在的点是 $(i,j)$，那么记 $d_{i,j,4}$ 表示到点 $(i,j)$ 时，其正上方所有点里所有人的贡献之和，记 $d_{i,j,5}$ 表示到点 $(i,j)$ 时，其正上方所有点里人数之和。同样的，从 $(i-1,j)$ 到 $(i,j)$ 时，上方所有人的贡献加了一，所以 $d_{i,j,4}=d_{i-1,j,4}+d_{i-1,j,5}$。由于需要记录 $4$ 个方向，而我写代码时不是先写的上方，所以数组下标就比较大。

正下方，正左方，正右方也同理，有了上面的推一下也不难。

这样我们就把所有点它左上方，右上方，左下方，右下方，正上，正下，正左，正右都累加就可以得出贡献，按照题目的格式异或即可。

## 代码

```cpp
//code by AC_borten_qwq(1750607)
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,a[1505],b[1505],c[1505][1505],d[1505][1505][8],e[1505][1505][8],f[1505][1505];
int ans;
signed main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)
	cin>>a[i];
	for(int i=1;i<=n;i++)
	cin>>b[i];
	for(int i=1;i<=n;i++)
	for(int j=1;j<=n;j++)
	c[i][j]=a[i]*b[j]%m;
	for(int i=1;i<=n;i++)
	for(int j=1;j<=n;j++){
		d[i][j][1]=d[i][j-1][1]+c[i][j];
		d[i][j][0]=d[i][j-1][0]+d[i][j][1];
	}
	for(int i=1;i<=n;i++)
	for(int j=n;j>=1;j--){
		d[i][j][3]=d[i][j+1][3]+c[i][j];
		d[i][j][2]=d[i][j+1][2]+d[i][j][3];
	}
	for(int j=1;j<=n;j++)
	for(int i=1;i<=n;i++){
		d[i][j][5]=d[i-1][j][5]+c[i][j];
		d[i][j][4]=d[i-1][j][4]+d[i][j][5];
	}
	for(int j=1;j<=n;j++)
	for(int i=n;i>=1;i--){
		d[i][j][7]=d[i+1][j][7]+c[i][j];
		d[i][j][6]=d[i+1][j][6]+d[i][j][7];
	}
	for(int i=1;i<=n;i++)
	for(int j=1;j<=n;j++){
		e[i][j][1]=e[i][j-1][1]+d[i][j][5];
		e[i][j][0]=e[i-1][j-1][0]+e[i-1][j-1][1]+d[i-1][j][4]+d[i][j-1][0];
	}
	for(int i=1;i<=n;i++)
	for(int j=n;j>=1;j--){
		e[i][j][3]=e[i][j+1][3]+d[i][j][5];
		e[i][j][2]=e[i-1][j+1][2]+e[i-1][j+1][3]+d[i-1][j][4]+d[i][j+1][2];
	}
	for(int i=n;i>=1;i--)
	for(int j=1;j<=n;j++){
		e[i][j][5]=e[i][j-1][5]+d[i][j][7];
		e[i][j][4]=e[i+1][j-1][4]+e[i+1][j-1][5]+d[i+1][j][6]+d[i][j-1][0];
	}
	for(int i=n;i>=1;i--)
	for(int j=n;j>=1;j--){
		e[i][j][7]=e[i][j+1][7]+d[i][j][7];
		e[i][j][6]=e[i+1][j+1][6]+e[i+1][j+1][7]+d[i+1][j][6]+d[i][j+1][2];
	}
	for(int i=1;i<=n;i++)
	for(int j=1;j<=n;j++){
		f[i][j]=e[i-1][j-1][0]+e[i-1][j-1][1]+e[i-1][j+1][2]+e[i-1][j+1][3]+e[i+1][j-1][4]+e[i+1][j-1][5]+e[i+1][j+1][6]+e[i+1][j+1][7]+d[i-1][j][4]+d[i][j-1][0]+d[i+1][j][6]+d[i][j+1][2];
		ans^=(f[i][j]+(i-1)*n+j-1);
	}
	cout<<ans;
}
```

[AC 记录](https://atcoder.jp/contests/abc476/submissions/79405193)

---

### 题解 2：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：manboo（UID 1276888）
- 发布时间：2026-09-22 06:56
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/z9ewg2xi

首先可以 $O(n^2)$ 的求出每个位置的人数 $a_{i, j} = (A_i \times B_j) \bmod M$。如果所有人要聚向 $(i,j)$，则称 $(i, j)$ 是图的中心。$(i, j)$ 的定义和题面定义相同。下文称 $(x_1, y_1)$ 到 $(x_2, y_2)$ 的距离为 $\max(|x_1 - x_2|, |y_1 - y_2|)$。

如果只有一个中心时，怎么求它的答案呢？直接 $O(n^2)$ 枚举所有点即可。

那么，当中心从 $(x, y)$ 转移到 $(x, y + 1)$ 时，也就是向右转移一格时，会有哪些格子到中心的距离产生变化呢？可以画图直观感受一下。

![](https://cdn.luogu.com.cn/upload/image_hosting/x1vht3l4.webp)

![](https://cdn.luogu.com.cn/upload/image_hosting/3li2n8g6.webp)

可以发现，在 $(x, y)$ 及左边的三角形区域全体加一，在 $(x, y + 1)$ 及右边的三角形区域全体减一。

那么，答案相应的就会加上左边三角形区域的人数之和，再减去右边的三角形区域的人数之和。

当中心从 $(x, y)$ 转移到 $(x + 1, y)$ 时同理，答案会加上上边三角形区域的人数之和，再减去下边的三角形区域的人数之和。

因此，需要维护每个位置的左、右、上、下的三角形区域的人数之和，称其分别为 $l_{x, y}, r_{x, y}, u_{x, y}, d_{x, y}$。

它们自己仍然无法通过前缀和转移，需要用到辅助前缀和。以求 $l_{x, y}$ 为例，维护左上方和左下方斜线的人数之和，为 $lu_{x, y}, ld_{x, y}$，则有 $l_{x, y} = l_{x, y - 1} + lu_{x - 1, y - 1} + ld_{x + 1, y - 1} + a_{x, y}$。

因此，还需要维护每个位置左上方、左下方、右上方、右下方斜线的人数之和，称其分别为 $lu_{x, y}, ld_{x, y}, ru_{x, y}, rd_{x, y}$。它们的转移是好做的，那么 $l, r, u, d$  也就可以得到了。

求答案的时候，先求 $(1, 1)$ 的答案，然后 $(i, 1)$ 的答案从 $(i - 1, 1)$ 转移过来，然后 $(i, j)$ 的答案从 $(i, j - 1)$ 转移过来。

```cpp
const int N = 1505;
int n, m, A[N], B[N];
int a[N][N];
int lu[N][N], ld[N][N], ru[N][N], rd[N][N];
int l[N][N], r[N][N], u[N][N], d[N][N];
int dp[N][N], ans;
signed main(){
	n = read(), m = read();
	for(int i = 1; i <= n; i++) A[i] = read();
	for(int i = 1; i <= n; i++) B[i] = read();
	for(int i = 1; i <= n; i++)
		for(int j = 1; j <= n; j++)
			a[i][j] = (A[i] * B[j]) % m;
	for(int i = 1; i <= n; i++)
		for(int j = 1; j <= n; j++)
			lu[i][j] = lu[i - 1][j - 1] + a[i][j];
	for(int i = n; i >= 1; i--)
		for(int j = 1; j <= n; j++)
			ld[i][j] = ld[i + 1][j - 1] + a[i][j];
	for(int i = 1; i <= n; i++)
		for(int j = n; j >= 1; j--)
			ru[i][j] = ru[i - 1][j + 1] + a[i][j];
	for(int i = n; i >= 1; i--)
		for(int j = n; j >= 1; j--)
			rd[i][j] = rd[i + 1][j + 1] + a[i][j];
	for(int i = 1; i <= n; i++)
		for(int j = 1; j <= n; j++)
			l[i][j] = l[i][j - 1] + lu[i - 1][j - 1] + ld[i + 1][j - 1] + a[i][j];
	for(int i = 1; i <= n; i++)
		for(int j = n; j >= 1; j--)
			r[i][j] = r[i][j + 1] + ru[i - 1][j + 1] + rd[i + 1][j + 1] + a[i][j];
	for(int i = 1; i <= n; i++)
		for(int j = 1; j <= n; j++)
			u[i][j] = u[i - 1][j] + lu[i - 1][j - 1] + ru[i - 1][j + 1] + a[i][j];
	for(int i = n; i >= 1; i--)
		for(int j = 1; j <= n; j++)
			d[i][j] = d[i + 1][j] + ld[i + 1][j - 1] + rd[i + 1][j + 1] + a[i][j];
	// (1, 1)
	for(int i = 1; i <= n; i++)
		for(int j = 1; j <= n; j++)
			dp[1][1] += a[i][j] * max(i - 1, j - 1);
	for(int i = 2; i <= n; i++) dp[i][1] = dp[i - 1][1] + u[i - 1][1] - d[i][1];
	for(int i = 1; i <= n; i++)
		for(int j = 2; j <= n; j++)
			dp[i][j] = dp[i][j - 1] + l[i][j - 1] - r[i][j];
	for(int i = 1; i <= n; i++)
		for(int j = 1; j <= n; j++)
			ans ^= dp[i][j] + (i - 1) * n + (j - 1);
	print(ans);
	return 0;
}
```

---

### 题解 3：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：Lovya（UID 555868）
- 发布时间：2026-09-22 10:23
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nm0gmbug

:::info[题目简述]{open}

有一个 $N \times N$ 的网格，格子 $(i,j)$ 的权值为：

$$w_{i,j} = (A_i \times B_j) \bmod M$$

对于每个格子 $(i,j)$，定义：

$$
f(i,j)=\sum_{s_r=1}^{N}\sum_{s_c=1}^{N} w_{s_r,s_c}\cdot \max(|s_r-i|,\ |s_c-j|)
$$

求：

$$
\bigoplus_{i=1}^{N}\bigoplus_{j=1}^{N} \Big(f(i,j)+(i-1)N+(j-1)\Big)
$$

:::

:::info[恒等式 $\max(|a|,|b|)=\frac{|a+b|+|a-b|}{2}$ 的证明]{open}

设 $u=|a|,v=|b|$。

1. 若 $a,b$ 同号，则：

   $$|a+b|=u+v,|a-b|=|u-v|$$

   故：

   $$
   \begin{aligned}
   & |a+b|+|a-b| 
   \\
   = & u+v+|u-v|
   \\
   = & u+v+\max(u,v)-\min(u,v)
   \\
   = & 2\max(u,v)
   \end{aligned}
   $$

2. 若 $a,b$ 异号，则：

   $$|a+b|=|u-v|,|a-b|=u+v$$

   故：

   $$
   \begin{aligned}
   & |a+b|+|a-b| 
   \\
   = & |u-v|+u+v
   \\
   = & \max(u,v)-\min(u,v)+u+v
   \\
   = & 2\max(u,v)
   \end{aligned}
   $$

:::

根据恒等式 $\max(|a|,|b|)=\frac{|a+b|+|a-b|}{2}$，令 $a=s_r−t_r,b=s_c−t_c$，故有：

$$
max(|s_r−t_r|,|s_c−t_c|)=\frac{|(s_r−t_r)+(s_c−t_c)|+|(s_r−t_r)-(s_c−t_c)|}{2}
$$

因此有：

$$
\begin{aligned}
f(i,j) & =\sum_{s_r=1}^{N}\sum_{s_c=1}^{N} w_{s_r,s_c}\cdot \max(|s_r-i|, |s_c-j|)
\\
& = \sum_{s_r=1}^{N}\sum_{s_c=1}^{N} \frac{w_{s_r,s_c}\cdot (|s_r-i+s_c-j|+|s_r-i-s_c+j|)}{2}
\\
& = \frac{1}{2} \sum_{s_r=1}^{N}\sum_{s_c=1}^{N} w_{s_r,s_c}\cdot (|(s_r+s_c)-(i+j)|+|(s_r-s_c)-(i-j)|)
\\
& = \frac{1}{2} \sum_{s_r=1}^{N}\sum_{s_c=1}^{N} w_{s_r,s_c}\cdot |(s_r+s_c)-(i+j)|+\frac{1}{2} \sum_{s_r=1}^{N}\sum_{s_c=1}^{N} w_{s_r,s_c}\cdot|(s_r-s_c)-(i-j)|
\end{aligned}
$$

记 $P(x)=\sum \limits_{s_r=1}^{N}\sum \limits_{s_c=1}^{N} w_{s_r,s_c}\cdot |(s_r+s_c)-x|,Q(x)=\sum \limits_{s_r=1}^{N}\sum \limits_{s_c=1}^{N} w_{s_r,s_c}\cdot|(s_r-s_c)-x|$，于是 $f(i,j)=\frac{1}{2} P(i+j)+\frac{1}{2} Q(i-j)$。

注意到 $P(x)$ 中 $|(s_r+s_c)-(i+j)|$ 只与 $s_r+s_c$ 有关，$Q(x)$ 中$|(s_r-s_c)-(i-j)|$ 只与 $s_r-s_c$ 有关，与 $s_r,s_c$ 各自的值无关。

令 $k=s_r+s_c$，把 $k$ 相同的合并：

$$
P(x)=\sum_{k=2}^{2N}\Big(\sum_{\substack{1\le s_r,s_c\le N\\ s_r+s_c=k}} w_{s_r,s_c}\Big)\cdot |k-x|
$$

记：

$$
S_k=\sum_{\substack{1\le s_r,s_c\le N\\ s_r+s_c=k}} w_{s_r,s_c}
$$

故：

$$
P(x)=\sum_{k=2}^{2N} S_k \cdot |k-x|
$$

同理，令 $k=s_r-s_c$，把 $k$ 相同的合并：

$$
Q(x)=\sum_{k=1-N}^{N-1}\Big(\sum_{\substack{1\le s_r,s_c\le N\\ s_r-s_c=k}} w_{s_r,s_c}\Big)\cdot |k-x|
$$

记：

$$
T_k=\sum_{\substack{1\le s_r,s_c\le N\\ s_r-s_c=k}} w_{s_r,s_c}
$$

故：

$$
Q(x)=\sum_{k=1-N}^{N-1} T_k \cdot |k-x|
$$

:::info[code]
```cpp line-numbers
#include<iostream>
#include<cstdio>
#include<cmath>
using namespace std;
int n;
long long m,w_temp,w_ans,a[1505],b[1505],s[3005],t[3005],p[3005],q[3005],w[1505][1505];
int main()
{
	scanf("%d %lld",&n,&m);
	for(int i=1;i<=n;i++)
		scanf("%lld",&a[i]);
	for(int i=1;i<=n;i++)
		scanf("%lld",&b[i]);
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=n;j++)
		{
			w[i][j]=a[i]*b[j]%m;
			s[i+j]+=w[i][j];
			t[i-j+1500]+=w[i][j];
		}
	}
	for(int i=2;i<=2*n;i++)
	{
		for(int j=2;j<=2*n;j++)
			p[i]+=s[j]*abs(i-j);
	}
	for(int i=1-n;i<=n-1;i++)
	{
		for(int j=1-n;j<=n-1;j++)
			q[i+1500]+=t[j+1500]*abs(i-j);
	}
	for(int i=1;i<=n;i++)
	{
		for(int j=1;j<=n;j++)
			w_ans^=(p[i+j]+q[i-j+1500])/2LL+(i-1)*n+j-1;
	}
	printf("%lld",w_ans);
	return 0;
}
```
:::

---

### 题解 4：ABC476F ！？距距？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-09-23 09:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9neaxklq

### 题意
有一个 $n\times n$ 的网格，每个格子有一个权值 $a_{i,j}$。一个格子 $(x,y)$ 的分数 $f(x,y)$ 定义为 $\sum_{i=1}^{n} \sum_{j=1}^{n} a_{i,j} \times \max(|x-i|,|y-j|)$。求每个格子 $(i,j)$ 的 $f(i,j)+(i-1)n+(j-1)$ 的异或和。

### 分析
显然这个 $(i-1)n+(j-1)$ 没啥用，我们要求的实际上就是每个 $f(i,j)$。让我们观察一下可能有性质的 $\max(|x-i|,|y-j|)$。我们把 $(x,y)$ 向右下方移一格，观察这个值的变化。
![](https://cdn.luogu.com.cn/upload/image_hosting/f3tkjwjq.webp)

我们发现，绿色三角形范围内的值全都加 $1$，而红色三角形范围内的值全都减 $1$。类似地，对于其他对角线，该规律也适用。

这启发我们：按照这种对角线的方式移动，预处理每个这样的等腰直角三角形的前缀和，每步移动可以 $\Omicron(1)$ 递推出来。

也就是说：我们唯一要暴力处理的就是每条对角线的开头。求解开头时用二维前缀和差分一下就行了。

时间复杂度 $\Omicron(n^2)$。

---

### 题解 5：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-09-22 20:31
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/n1hqdkyb

考虑如果你知道了一个位置的答案，那么其右边位置的答案与这个位置的答案相差一定不是很多。

![](https://cdn.luogu.com.cn/upload/image_hosting/oknv5atm.webp)

根据手动计算，容易发现右边位置的答案等于左边位置的答案加上右侧绿色三角形的和减去左侧红色三角形的和。

从上往下转移同理。所以我们只需要暴力算出一个位置的答案并预处理出以每个位置为顶点的上、下、左、右的三角形的人数和即可。而处理出这四个前缀和还需要每个点的左上、左下、右上、右下的和，因此需要维护八个前缀和。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
inline int read(){int x;cin>>x;return x;}
const int N=1502;
int n,m,a[N],b[N],c[N][N],f[N][N],ans;
int ru[N][N],rd[N][N],lu[N][N],ld[N][N];
int u[N][N],d[N][N],l[N][N],r[N][N];
int sum[N][N];
signed main()
{
	n=read(),m=read();
	for(int i=1;i<=n;i++)a[i]=read();
	for(int i=1;i<=n;i++)b[i]=read();
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)c[i][j]=a[i]*b[j]%m;
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)lu[i][j]=lu[i-1][j-1]+c[i][j];
	for(int i=1;i<=n;i++)for(int j=n;j;j--)ru[i][j]=ru[i-1][j+1]+c[i][j];
	for(int i=n;i;i--)for(int j=1;j<=n;j++)ld[i][j]=ld[i+1][j-1]+c[i][j];
	for(int i=n;i;i--)for(int j=n;j;j--)rd[i][j]=rd[i+1][j+1]+c[i][j];
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)
		l[i][j]=l[i][j-1]+lu[i][j]+ld[i][j]-c[i][j],
		u[i][j]=u[i-1][j]+lu[i][j]+ru[i][j]-c[i][j];
	for(int i=n;i;i--)for(int j=n;j;j--)
		r[i][j]=r[i][j+1]+ru[i][j]+rd[i][j]-c[i][j],
		d[i][j]=d[i+1][j]+ld[i][j]+rd[i][j]-c[i][j];
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)f[1][1]+=c[i][j]*max(i-1,j-1);
	for(int i=1;i<=n;i++)
	{
		if(i!=1)f[i][1]=f[i-1][1]-d[i][1]+u[i-1][1];
		for(int j=2;j<=n;j=-~j)f[i][j]=f[i][j-1]-r[i][j]+l[i][j-1];
	}
	for(int i=1;i<=n;i++)for(int j=1;j<=n;j++)ans^=f[i][j]+(i-1)*n+(j-1);
	cout<<ans;
	return 0;
}
```

:::

~~机房同学说我针对红绿色盲可是我懒得改，都当作是黑色的也不是不行。~~

---

### 题解 6：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：FygenCughen2（UID 1805215）
- 发布时间：2026-09-22 10:31
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/f9eraptx

## ABC476F 题解

本人没学过切比雪夫距离与曼哈顿距离的互转，
所以介绍一种不用此的做法。

对每个 $(x, y)$，$f(x,y)=\sum_{i = 1}^{n}\sum_{j = 1}^{m} cnt_{i, j} \times max(\lvert i - x \rvert, \lvert j - y \rvert)$。

考虑把 $max$ 拆开，再把绝对值拆开。

发现每个 $(x, y)$ 可以把整个矩形通过 $i = j + x - y$ 和 $i = - j + x + y$ 两条直线分成四块，
每块内的 $i + j$ 与 $x + y$ 的大小关系，以及 $i - j$ 与 $x - y$ 的大小关系是一样的。

每块内对 $f(x, y)$ 的贡献的格式固定为 $cnt_{i, j} \times i - cnt_{i, j} \times x$ 之类的。
则用二维前缀和的方式分别统计 $cnt_{i, j} \times i$ 和 $cnt_{i, j}$ 计算每个 $f(x, y)$ 就做完了。（二维前缀和的两维分别是 $i + j$ 和 $ i - j$）
 （ 剩下三块的做法类似 ）

代码 ：
```
#include<bits/stdc++.h>
using namespace std;
typedef long long i64;

const int N=4510;
int n, m;
i64 a[N], b[N], x[N][N], y[N][N];
i64 cnt[N][N];
i64 c[N][N], s[N][N], f[N][N];

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin >> n >> m;
	for(int i=1;i<=n;i++) {
		cin >> a[i];
	}
	for(int i=1;i<=n;i++) {
		cin >> b[i];
	}
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			cnt[i][j]=a[i]*b[j]%m;
		}
	}
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			x[i][j]=i-j+n;
			y[i][j]=j+i+n;
			c[x[i][j]][y[i][j]]+=cnt[i][j];
			s[x[i][j]][y[i][j]]+=cnt[i][j]*(-i);
		}
	}
	for(int i=1;i<=3*n;i++) {
		for(int j=1;j<=3*n;j++) {
			c[i][j]+=c[i-1][j]+c[i][j-1]-c[i-1][j-1];
			s[i][j]+=s[i-1][j]+s[i][j-1]-s[i-1][j-1];
		}
	}
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			f[i][j]+=i*c[x[i][j]][y[i][j]];
			f[i][j]+=s[x[i][j]][y[i][j]];
		}
	}
	memset(c, 0, sizeof(c));
	memset(s, 0, sizeof(s));
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			c[3*n-x[i][j]+1][y[i][j]]+=cnt[i][j];
			s[3*n-x[i][j]+1][y[i][j]]+=cnt[i][j]*(-j);
		}
	}
	for(int i=1;i<=3*n;i++) {
		for(int j=1;j<=3*n;j++) {
			c[i][j]+=c[i-1][j]+c[i][j-1]-c[i-1][j-1];
			s[i][j]+=s[i-1][j]+s[i][j-1]-s[i-1][j-1];
		}
	}
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			f[i][j]+=j*c[3*n-x[i][j]][y[i][j]];
			f[i][j]+=s[3*n-x[i][j]][y[i][j]];
		}
	}
	memset(c, 0, sizeof(c));
	memset(s, 0, sizeof(s));
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			c[x[i][j]][3*n-y[i][j]+1]+=cnt[i][j];
			s[x[i][j]][3*n-y[i][j]+1]+=cnt[i][j]*j;
		}
	}
	for(int i=1;i<=3*n;i++) {
		for(int j=1;j<=3*n;j++) {
			c[i][j]+=c[i-1][j]+c[i][j-1]-c[i-1][j-1];
			s[i][j]+=s[i-1][j]+s[i][j-1]-s[i-1][j-1];
		}
	}
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			f[i][j]+=(-j)*c[x[i][j]][3*n-y[i][j]];
			f[i][j]+=s[x[i][j]][3*n-y[i][j]];
		}
	}
	memset(c, 0, sizeof(c));
	memset(s, 0, sizeof(s));
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			c[3*n-x[i][j]+1][3*n-y[i][j]+1]+=cnt[i][j];
			s[3*n-x[i][j]+1][3*n-y[i][j]+1]+=cnt[i][j]*i;
		}
	}
	for(int i=1;i<=3*n;i++) {
		for(int j=1;j<=3*n;j++) {
			c[i][j]+=c[i-1][j]+c[i][j-1]-c[i-1][j-1];
			s[i][j]+=s[i-1][j]+s[i][j-1]-s[i-1][j-1];
		}
	}
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			f[i][j]+=(-i)*c[3*n-x[i][j]][3*n-y[i][j]];
			f[i][j]+=s[3*n-x[i][j]][3*n-y[i][j]];
		}
	}
	i64 ans=0;
	for(int i=1;i<=n;i++) {
		for(int j=1;j<=n;j++) {
			f[i][j]+=(i-1)*n+(j-1);
			ans^=f[i][j];
		}
	}
	cout << ans << '\n';
	return 0;
}
```

感谢观看。

---

### 题解 7：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：Leicx（UID 536322）
- 发布时间：2026-09-22 16:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cn2ir43z

### 简述题意

给你一个 $n \times n$ 的网格和 $\{a_n\}, \{b_n\}$，格子 $(i, j)$ 上有 $(a_i * b_j) \mod m$ 个人，定义两个格子的距离为 $\max(|x_1 - x_2|, |y_1 - y_2|)$，定义 $f_{i, j}$ 表示所有人走到 $(i, j)$ 的距离之和，求 $\bigoplus \limits_{i,j \le n} f_{i, j} + (i - 1)n + j - 1$。

$n \le 1500, m \le 2 \times 10 ^ 6$。

### 解题思路

首先答案式子很难通过拆贡献类似的想法处理，于是考虑先求出每个 $f_{i, j}$，再枚举 $i, j$ 统计答案。

首先我们可以 $O(n ^ 2)$ 求出 $f_{1, 1}$，然后考虑向其他位置上转移。

题中的切比雪夫距离比较难处理，可以考虑转换为曼哈顿距离，然后我们每次就可以将当前的 $f_{i, j}$ 从 $f_{i - 1, j}$ 或 $f_{i, j - 1}$ $O(1)$ 转移到了。

至于如何转换距离，可以将原坐标系的点 $(x, y)$ 变为新坐标系的 $(x + y, x - y)$，然后新坐标系中两点的曼哈顿距离就是原坐标系中对应两点的切比雪夫距离的两倍。

时间复杂度 $O(n ^ 2)$。

### 赛时代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N = 3010;
int n, m;
int a[N], b[N], s[N][N], f[N][N], sum[N][N];
void solve() {
    cin >> n >> m;
    for (int i = 1; i <= n; i++) cin >> a[i];
    for (int i = 1; i <= n; i++) cin >> b[i];
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++)
            s[i + j][i - j + n] = a[i] * b[j] % m;
    for (int i = 1; i <= 2 * n; i++)
        for (int j = 1; j <= 2 * n; j++)
            sum[i][j] = sum[i - 1][j] + sum[i][j - 1] - sum[i - 1][j - 1] + s[i][j];
    for (int i = 1; i <= 2 * n; i++)
        for (int j = 1; j <= 2 * n; j++)
            f[1][1] += (i + j - 2) * s[i][j];
    for (int i = 2; i <= 2 * n; i++)
        f[1][i] = f[1][i - 1] + sum[2 * n][i - 1] - (sum[2 * n][2 * n] - sum[2 * n][i - 1]);
    for (int i = 2; i <= 2 * n; i++)
        for (int j = 1; j <= 2 * n; j++)
            f[i][j] = f[i - 1][j] + sum[i - 1][2 * n] - (sum[2 * n][2 * n] - sum[i - 1][2 * n]);
    int ans = 0;
    for (int i = 1; i <= n; i++)
        for (int j = 1; j <= n; j++) {
            int x = f[i + j][i - j + n] / 2 + (i - 1) * n + j - 1;
            ans ^= x;
        }
    cout << ans << '\n';
}

signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    int T = 1;
    //cin >> T;
    while (T--) solve();
    return 0;
}
```

---

### 题解 8：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：_Weslie_（UID 511959）
- 发布时间：2026-09-23 21:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/663ejjfb

对于一个平面上的点 $(x_0,y_0)$，我们将其坐标转化为 $(x_0+y_0,y_0-x_0)$。

它是什么意义呢？

![](https://cdn.luogu.com.cn/upload/image_hosting/yqvo99lp.webp)

我们过 $A(2,5)$ 作两条与 $x$ 轴夹角为 $45$ 度的直线，他们的方程分别是 $y=x+3$ 与 $y=-x+7$，而 $3=5-2,7=2+5$，正好满足上式。

我们把 $y=x$ 作为 $x'$ 轴，$y=-x$ 作为 $y'$ 轴。

![](https://cdn.luogu.com.cn/upload/image_hosting/t9joeqmf.webp)

我们很显然愿意让 $(0,0)$ 作为坐标原点，那么此时 $A'(\dfrac{7}{\sqrt{2}},\dfrac{3}{\sqrt{2}})$。

但是谁愿意带一个 $\sqrt{2}$ 做题呢？所以我们把坐标都乘一个 $\sqrt{2}$ 解决该问题。

那么 $A'(7,3)$ 就完成了。

那么我们这么分平面有什么用呢？

![](https://cdn.luogu.com.cn/upload/image_hosting/xht7pcs6.webp)

我们作这四条线把平面分成四个部分，那么（下文的 $x,y$ 为转化后坐标）：

- 对一区的点 $B$，满足 $x_B>x_A,y_B>Y_A$，其与 $A$ 切比雪夫距离就是 $y_{B}-y_A$。
- 对二区的点 $B$，满足 $x_B<x_A,y_B>Y_A$，其与 $A$ 切比雪夫距离就是 $x_A-x_B$。
- 对三区的点 $B$，满足 $x_B>x_A,y_B<Y_A$，其与 $A$ 切比雪夫距离就是 $x_B-x_A$。
- 对四区的点 $B$，满足 $x_B<x_A,y_B<Y_A$，其与 $A$ 切比雪夫距离就是 $y_A-y_B$。

利用二维前缀和可以快速求出四个区的点数及 $x$（或 $y$）之和。对于分界线上的点，我们随便找一个区划分进去即可。

注意 $y-x$ 可以是负数，实际处理时我们要加一个常量进行偏移保证它不是负数。

::::success[Code]
```
#include<bits/stdc++.h>
#define ll long long
#define int long long
using namespace std;
const int N=6005,p=3001;
ll a[N],b[N],cnt[N][N];
ll sum1[N][N],sum2[N][N],sum3[N][N];
int n,m;
ll Sum1(int lx,int ly,int rx,int ry){
    return sum1[rx][ry]-sum1[lx-1][ry]-sum1[rx][ly-1]+sum1[lx-1][ly-1];
}
ll Sum2(int lx,int ly,int rx,int ry){
    return sum2[rx][ry]-sum2[lx-1][ry]-sum2[rx][ly-1]+sum2[lx-1][ly-1];
}
ll Sum3(int lx,int ly,int rx,int ry){
    return sum3[rx][ry]-sum3[lx-1][ry]-sum3[rx][ly-1]+sum3[lx-1][ly-1];
}
ll sum=0;
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++){
        cin>>a[i];
    }
    for(int i=1;i<=n;i++){
        cin>>b[i];
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            cnt[i][j]=a[i]*b[j]%m;
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            int x=i+j+p,y=j-i+p;
            sum3[x][y]+=cnt[i][j];
            sum2[x][y]+=j*cnt[i][j];
            sum1[x][y]+=i*cnt[i][j];
        }
    }
    for(int i=1;i<=6002;i++){
        for(int j=1;j<=6002;j++){
            sum1[i][j]+=sum1[i-1][j]+sum1[i][j-1]-sum1[i-1][j-1];
            sum2[i][j]+=sum2[i-1][j]+sum2[i][j-1]-sum2[i-1][j-1];
            sum3[i][j]+=sum3[i-1][j]+sum3[i][j-1]-sum3[i-1][j-1];
        }
    }
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            int x=i+j+p,y=j-i+p;
            ll ans=0;
            ans+=Sum2(x+1,y+1,6002,6002);ans-=j*Sum3(x+1,y+1,6002,6002);
            ans+=Sum1(x+1,1,6002,y);ans-=i*Sum3(x+1,1,6002,y);
            ans-=Sum2(1,1,x,y);ans+=j*Sum3(1,1,x,y);
            ans-=Sum1(1,y+1,x,6002);ans+=i*Sum3(1,y+1,x,6002);
            sum = sum xor (ans+(i-1)*n+j-1);
        }
    }
    cout<<sum;
}
```

::::

---

### 题解 9：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：_Lexora（UID 769456）
- 发布时间：2026-09-22 21:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uld7kq3c

你发现这个切比雪夫距离不太好维护，故我们考虑将其转化为曼哈顿距离，即 $(x,y) \to (\frac{x+y}{2},\frac{x-y}{2})$（代码中将坐标 $\times 2$，输出时 $\div 2$）。

我们考虑固定 $i,j$ 时如何计算 $f_{i,j}$。一个格子的权值 $C_{s,t}=A_s \times B_t\,\operatorname{mod}\,M$，令 $g_{s,t}=C_{s,t} \cdot (|i-s|+|j-t|)$，则
$$f_{i,j}=\sum_{s=1}^n \sum_{t=1}^n g_{s,t}$$
我们先考虑固定 $i$，$j$ 向右移时这个和如何变化。首先行的绝对值贡献必定不变，而在 $(i,j)$ 左侧的列的绝对值贡献 $+1$，右侧的列的绝对值贡献 $-1$，这个变化用二维前缀和预处理即可。

我们再来考虑 $i$ 向下移时这个和如何变化。首先默认每次 $i$ 向下移动时 $j=0$，类似地，列的贡献必定不变，在 $(i,j)$ 上方的行的绝对值贡献 $+1$，下方的行的绝对值贡献 $-1$，同理用二维前缀和预处理即可。

::::success[Code]
```cpp
#include <bits/stdc++.h>

using namespace std;
using i64 = long long;

const int N = 1510;

int n, m, a[N], b[N];
i64 c[N * 2][N * 2], f[N * 2][N * 2];
pair<int, int> v[N * 2][N * 2];

int main() {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  cin >> n >> m;
  for (int i = 1; i <= n; i++) cin >> a[i];
  for (int i = 1; i <= n; i++) cin >> b[i];
  for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n; j++) {
      // (i, j) -> (i + j, i - j)
      c[i + j][i - j + n] = 1LL * a[i] * b[j] % m;
      v[i + j][i - j + n] = {i, j};
    }
  }
  i64 s = 0;
  for (int i = 2; i <= 2 * n; i++) {
    for (int j = 1; j < 2 * n; j++) {
      s += c[i][j] * (i - 1 + j);
      c[i][j] += c[i - 1][j] + c[i][j - 1] - c[i - 1][j - 1];
    }
  }
  for (int i = 2; i <= 2 * n; i++) {
    s += c[i - 1][2 * n - 1] - (c[2 * n][2 * n - 1] - c[i - 1][2 * n - 1]);
    i64 t = s;
    for (int j = 1; j < 2 * n; j++) {
      t += (c[2 * n][j - 1] - (c[2 * n][2 * n - 1] - c[2 * n][j - 1]));
      f[v[i][j].first][v[i][j].second] += t / 2;
    }
  }
  i64 ans = 0;
  for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n; j++) {
      ans ^= (f[i][j] + (i - 1) * n + j - 1);
    }
  }
  cout << ans << "\n";
  return 0;
}
```
::::

---

### 题解 10：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-09-22 20:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/djfxs66v

切转曼板子。$(x,y)\to(x+y,x-y)$。

这样新两点距离和旧两点距离成两倍关系。

于是普通的曼哈顿距离做就可以啊。

不过直接写还要二维前缀和，太吃操作了。

于是考虑将 $d(u,v,i,j)=|u-i|+|v-j|$ 拆成 $dx=|u-i|,dy=|v-j|$，于是，你会发现，横纵坐标贡献拆分了。

转化为两个一维版本。一维版本直接[类似方法统计](https://www.luogu.com.cn/article/13vjv4ey)就做完了。

注意细节，$x-y$ 可以小于 $0$，加个偏移量。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 3100 + 10;
#define int long long
int f[maxn][maxn], a[maxn], b[maxn], pu[maxn], wu[maxn], wv[maxn], lc[maxn], pv[maxn], rc[maxn], w[maxn][maxn];
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    // freopen(".in", "r", stdin);
    // freopen(".out", "w", stdout);
    int n, m, D;
    cin >> n >> m;
    D = n;//其实原来设定 D = maxn，后来发现不需要。
    for(int i = 1; i <= n; i++)cin >> a[i];
    for(int i = 1; i <= n; i++)cin >> b[i];
    for(int i = 1; i <= n; i++){
        for(int j = 1; j <= n; j++){
            w[i + j][i - j + D] = a[i] * b[j] % m;
            wu[i + j] += w[i + j][i - j + D];
            wv[i -j + D] += w[i + j][i - j + D];
        }
    }
    for(int i = 1; i <= n * 2; i++){
        pu[i] = pu[i - 1] + wu[i] * i;
        lc[i] = lc[i - 1] + wu[i];
    }
    for(int i = D - n + 1; i <= D + n; i++){
        pv[i] = pv[i - 1] + wv[i] * i;
        rc[i] = rc[i - 1] + wv[i];
    }
    int ans = 0;
    for(int I = 1; I <= n; I++){
        for(int J = 1; J <= n; J++){
            int i = I + J, j = I - J + D, du, dv;
            du = i * lc[i] - pu[i] + pu[n * 2] - pu[i] - (lc[n * 2] - lc[i]) * i;
            dv = j * rc[j] - pv[j] + pv[D + n] - pv[j] - (rc[D + n] - rc[j]) * j;
            ans ^= (du + dv) / 2 + (I - 1) * n + J - 1;
        }
    }
    cout << ans;
    return 0;
}

```

---

### 题解 11：AT_abc476_f

- 作者：DF_G（UID 1369879）
- 发布时间：2026-09-20 15:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h3p3nkn0

统计格子 $(i,j)$：
$$C(i,j)=a_i\times b_j \bmod m$$
费用是 $\max(|s-i|,|t-j|)$。$(s,t)$ 是出发节点，$(i,j)$ 是最终到达的节点。 根据：
$$\max(|a|,|b|)=\frac{|a+b|+|a-b|}{2}$$
那么不妨设 $x=s-i$，$y=t-j$。容易得到集合的费用
$$f(i,j)=\frac{\sum_{s,t}C(s,t)(|(s+t)-(i+j)|+|(s-t)-(i-j)|)}{2}$$

对第一项，固定 $u=i+j$，$|(s+t)-u|$ 只与 $u$ 有关。$w_{1_u}$ 表示记录所有 $i+j=u$ 的 $C$ 的和。\
同理，第二项固定 $v=i-j$，$|(s-t)-v|$ 只与 $v$ 有关。$w_{2_v}$ 表示记录所有 $i-j=u$ 的 $C$ 的和。\
那么最后
$$f(i,j)=\frac{\sum_{u}w_{1_u}(|u-(i+j)|+\sum_{v}w_{2_v}|u-(i-j)|)}{2}$$

```
#include<bits/stdc++.h>
#define int long long 
using namespace std;

const int N = 1505;
int n,m;
int a[N],b[N];
int w1[2 * N],w2[2 * N],sum[2 * N],tmp[2 * N],ans;
signed main() {
	scanf("%lld%lld",&n,&m);
	for(int i = 1;i <= n;i ++) scanf("%lld",&a[i]);
	for(int i = 1;i <= n;i ++) scanf("%lld",&b[i]);
	for(int i = 1;i <= n;i ++) {
		for(int j = 1;j <= n;j ++) {
			int c = (a[i] * b[j]) % m;
			w1[i + j] = w1[i + j] + c;
			w2[i - j + n] = w2[i - j + n] + c; 
		}
	}
	for(int i = 2;i <= 2 * n;i ++) {
		int cnt = 0;
		for(int j = 2;j <= 2 * n;j ++) {
			cnt = cnt + w1[j] * abs(j - i);
		} 
		sum[i] = cnt;
	}
	for(int i = 1 - n;i <= n - 1;i ++) {
		int cnt = 0;
		for(int j = 1 - n;j <= n - 1;j ++) {
			cnt = cnt + w2[j + n] * abs(j - i);
		}
		tmp[i + n] = cnt;
	}
	for(int i = 1;i <= n;i ++) {
		for(int j = 1;j <= n;j ++) {
			int u = i + j;
			int v = i - j;
			int cnt = (sum[u] + tmp[v + n]) / 2;
			ans ^= (cnt + 1ll * (i - 1) * n + j - 1);
		}
	}
	printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 12：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：Leo_hele（UID 1068806）
- 发布时间：2026-09-22 13:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hrmg7tm7

我上深蓝了！！写题解庆祝一下。

---
首先算出每个点的人数。  
考虑将切比雪夫转为曼哈顿。即 $\sum\limits_{i=1}^n\sum\limits_{j=1}^n\frac{|i+j-a|}2x_{i,j}+\frac{|i-j-b|}2x_{i,j}$。  
分开计算两个的贡献，开一个桶维护每一个 $i+j$ 的权值（$i-j$ 同理）。  
于是就变为了求 $\sum_{i=l}^r|w_i-x|$，用预处理前缀和+分讨位置即可。  
这道题非常诈骗，因为输入是 $a_i$ 和 $b_j$，搞得还以为有什么性质呢。
#### 代码
```cpp
#define NDEBUG
#ifdef NDEBUG
#define print(...) (void)0
#else
#define print(...) printf(__VA_ARGS__)
#endif
#include<bits/extc++.h>
#define _fo(i, l, o, s, ...) for (auto i = l; o; i += (s))
#define fo(...) _fo(__VA_ARGS__, 1)
#define _up(i, l, r, s, ...) _fo(i, l, i <= r, s)
#define up(...) _up(__VA_ARGS__, 1)
#define _dn(i, l, r, s, ...) _fo(i, l, i >= r, -(s))
#define dn(...) _dn(__VA_ARGS__, 1)
using ll = long long;
using ull = unsigned long long;
using namespace std;
const int N = 1505;
int n, m;
int A[N], B[N];
ll sumX[N<<1], sumY[N<<1], X1[N<<1], Y1[N<<1],
Xi[N<<1],Yi[N<<1];
int main(){
    ios_base::sync_with_stdio(0), cin.tie(0), cout.tie(0);
    cin >> n >> m;
    up (i, 1, n) cin >> A[i];
    up (j, 1, n) cin >> B[j];
    up (i, 1, n) up (j, 1, n){
        int val=1ll*A[i]*B[j]%m;
        sumX[i+j]+=val;
        sumY[i-j+n]+=val;
    }
    up (i, 2, 2*n) X1[i]=X1[i-1]+sumX[i],
    Xi[i]=Xi[i-1]+i*sumX[i];
    up (i, 1, 2*n-1) Y1[i]=Y1[i-1]+sumY[i],
    Yi[i]=Yi[i-1]+i*sumY[i];
    ll ans=0;
    up (i, 1, n) up (j, 1, n){
        int a=i+j,b=i-j+n;
        ll res=a*X1[a]-Xi[a]+Xi[2*n]-Xi[a]-a*X1[2*n]+a*X1[a];
        res+=b*Y1[b]-Yi[b]+Yi[2*n-1]-Yi[b]-b*Y1[2*n-1]+b*Y1[b];
        res>>=1;
        print("%d,%d:%lld\n", i,j,res);
        res=res+(i-1ll)*n+(j-1);
        ans^=res;
    }
    cout << ans;
    return 0;
}..
```

---

### 题解 13：abc476_f 做题记录

- 作者：yang_cm（UID 715447）
- 发布时间：2026-09-20 12:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n3lnmmdz

https://www.luogu.com.cn/problem/AT_abc476_f

设

$$
C_{xy}=A_xB_y\bmod M
$$

题目要求

$$
f(i,j)=\sum_{x,y}C_{xy}\max(|x-i|,|y-j|)
$$

注意到式子中的 $\max(|x-i|,|y-j|)$ 是 Chebyshev 距离，她其实就是坐标系旋转 45° 后的 Manhattan 距离的一半。

于是原图上的点 $(x,y)$ 变为 $(x+y,x-y)$。

原本的式子变为

$$
\begin{aligned}
f(i,j)&=\frac{1}{2}\sum_{x,y}C_{xy}(|(x+y)-(i+j)|+|(x-y)-(i-j)|)\\
&=\frac{1}{2}\left(\sum_{x,y}C_{xy}|(x+y)-(i+j)|+\sum_{x,y}C_{xy}|(x-y)-(i-j)|\right)
\end{aligned}
$$

定义

$$
W_u=\sum_{x+y=u}C_{xy},\quad V_v=\sum_{x-y=v}C_{xy}
$$

于是

$$
f(i,j)=\frac{1}{2}(D_W(i+j)+D_V(i-j))
$$

其中

$$
D_W(u)=\sum_{u'}W_{u'}|u'-u|,\quad D_V(v)=\sum_{v'}V_{v'}|v'-v|
$$

$D_W$ 和 $D_V$ 是分别能维护两个前缀和求值的，即

$$
P_k=\sum_{t\le k}W_t,\quad Q_k=\sum_{t\le k}tW_t
$$

则

$$
D_W(u)=uP_u-Q_u+(Q_{\max}-Q_u)-u(P_{\max}-P_u)
$$

其中 $P_{\max},~Q_{\max}$ 分别指 $P,Q$ 的最大值。

$D_V$ 同理。

预处理得到 $P,Q$ 后，$f(i,j)$ 就能 $\mathcal{O}(1)$ 计算了。

总复杂度 $\mathcal{O}(n^2)$，注意关于 $v$ 的数组下标可能为负，要加 offset。

:::success[参考实现]
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int MAXN = 3e3 + 10;
int off;

int n, mod, A[MAXN], B[MAXN], W[MAXN], V[MAXN];

int Pw[MAXN], Qw[MAXN], Pv[MAXN], Qv[MAXN];

signed main() {
   cin.tie(0) -> sync_with_stdio(0);
   cin >> n >> mod;
   off = n;
   for (int i = 1; i <= n; i ++) cin >> A[i];
   for (int i = 1; i <= n; i ++) cin >> B[i];
   for (int i = 1; i <= n; i ++) {
      for (int j = 1; j <= n; j ++) {
         int C = A[i] * B[j] % mod;
         W[i + j] += C, V[i - j + off] += C;
      }
   }
   for (int i = 1; i <= 2 * n; i ++)
      Pw[i] = Pw[i - 1] + W[i], Qw[i] = Qw[i - 1] + i * W[i];
   for (int i = 1; i < 2 * n; i ++)
      Pv[i] = Pv[i - 1] + V[i], Qv[i] = Qv[i - 1] + (i - off) * V[i];
   int ans = 0;
   for (int i = 1; i <= n; i ++) {
      for (int j = 1; j <= n; j ++) {
         int u = i + j, v = i - j;
         int Dw = u * Pw[u] - Qw[u] + (Qw[2 * n] - Qw[u]) - u * (Pw[2 * n] - Pw[u]),
             Dv = v * Pv[v + off] - Qv[v + off] + (Qv[2 * n - 1] - Qv[v + off]) - v * (Pv[2 * n - 1] - Pv[v + off]);
         int f = (Dw + Dv) / 2;
         ans ^= (i - 1) * n + (j - 1) + f;
      }
   }
   cout << ans << '\n';
}
```
:::

课后练习：https://www.luogu.com.cn/problem/P3964

---

### 题解 14：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：Debug618（UID 558147）
- 发布时间：2026-09-22 21:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d2yfm3d1

这场 F 竟然这么简单。~~但是被 D 坑到了~~

## 思路

约定：
- 两点间的行距离表示两点所在行号之差的绝对值，列距离表示两点所在列号之差的绝对值。
- 未经注明时，所有某个点上方、左上等类似表述都包含当前点，例如 $(i,j)$ 的左上斜线是包含 $(i,j)$ 的；$(i,j)$ 上方三角形也包含 $(i,j)$。

::::info[更加形式化的约定]

- 两点 $(s_r,s_c)$、$(t_r,t_c)$ 间的行距离表示 $|s_r-t_r|$，列距离表示 $|s_c-t_c|$。
- $(i,j)$ 的上方三角形：$\{(x,y)\mid x\le i,i-x\ge |j-y|\}$。
- $(i,j)$ 的下方三角形：$\{(x,y)\mid x\ge i,x-i\ge |j-y|\}$。
- $(i,j)$ 的左侧三角形：$\{(x,y)\mid y\le j,j-y\ge |i-x|\}$。
- $(i,j)$ 的右侧三角形：$\{(x,y)\mid y\ge j,y-j\ge |i-x|\}$。
- 从 $(i,j)$ 开始的左上斜线：$\{(x,y)\mid x\le i,x-y=i-j\}$。
- 从 $(i,j)$ 开始的右上斜线：$\{(x,y)\mid x\le i,x+y=i+j\}$。
- 从 $(i,j)$ 开始的左下斜线：$\{(x,y)\mid x\ge i,x+y=i+j\}$。
- 从 $(i,j)$ 开始的右下斜线：$\{(x,y)\mid x\ge i,x-y=i-j\}$。

::::

由于距离公式里有最大值，不好做，于是可以把最大值拆开来讨论哪些选择行距离作为贡献（即行距离大于等于列距离），哪些选择列距离作为贡献（即列距离大于等于行距离）。

因为哪个大就选哪个，画画图可以发现，选行的与选列的大致是两个互相垂直的漏斗型（或者说四个方向的三角形），如下图（橙色表示目标点 $(i,j)$，蓝色部分为行距离作为贡献，红色为列距离作为贡献，紫色部分表示行距离和列距离相等）。

![图](https://cdn.luogu.com.cn/upload/image_hosting/c4pwdfn7.webp)

拆开来之后就可以分别求出四个三角形范围内的距离和，最后拼成 $f(i,j)$。

先考虑某个点 $(i,j)$ 上方的三角形的距离和 $w_{i,j}$ 如何计算。

~~注意到~~ $w_{i,j}$ 可以递推得到。

---

以下内容如果不太能理解，可以画画图，或者用上面那张图~~比划几下~~。

### 法一

考虑从 $w_{i-1,j}$ 推导，发现 $(i-1,j)$ 上方的三角形内的点，到达 $(i,j)$ 相比到达 $(i-1,j)$ 而言，要多向下走一格，于是需要累计这个三角形内部点的人数之和；其次，还多了两条斜线（即从 $(i,j)$ 开始，向左上和右上的斜线）上所有人到 $(i,j)$ 距离和。

$^{[2]}$ $(i,j)$ 上方三角形内部的每个点人数之和 $s_{i,j}$ 是好计算的，也可以递推，每次从 $s_{i-1,j}$ 递推，再加上左上、右上两条斜线上的人数和。（或者可以用法二的方法，参见法二 $[3]$ 处）

$^{[1]}$ $(i,j)$ 左上、右上斜线上所有人到 $(i,j)$ 的距离和 $dl_{i,j}$、$dr_{i,j}$ 也能递推。由于这两条斜线上的人（**不包括 $(i,j)$**）相比于分别走到 $(i-1,j-1)$、$(i-1,j+1)$，走到 $(i,j)$ 要多往下走一格，所以分别是 $dl_{i-1,j-1}$ 的值加上 $(i-1,j-1)$ 左上斜线人数和、$dr_{i-1,j+1}$ 的值加上 $(i-1,j+1)$ 右上斜线的人数和。

于是就可以把上面提到的值都算一下，递推出所有 $w_{i,j}$ 了。

### 法二

考虑从 $w_{i,j-1}$ 递推，发现少了一条从 $(i,j-1)$ 开始的左上斜线、多了一条从 $(i, j)$ 开始的右上斜线。由于产生贡献的是行号的差，当前只在每行中递推，行号不变，除了这两个斜线上的点，贡献不变。那么只需要再处理出左上、右上两条斜线上距离和即可。求法参见法一 $[1]$ 处。

$^{[3]}$ 对于新的一行的第一个点 $(i,1)$，可以从 $(i-1,1)$ 递推，增加的贡献是 $(i-1,1)$ 上方三角形人数和以及 $(i,1)$ 右上斜线所有人到 $(i,1)$ 的距离和。

$(i, 1)$ 上方三角形人数和同样好计算，可以从 $(i-1,1)$ 递推，只需加上 $(i,1)$ 右上斜线人数和即可。

---

其余三个方向的三角形贡献同理，最后计算答案时将四个方向三角形贡献累加。但每个点 $(i,j)$ 四个斜方向（左上、右下、右上、左下）的所有人到 $(i,j)$ 距离和都被重复算了一遍，要减掉。然后按题目的式子算，异或起来即可。

所有递推的时间复杂度都能做到 $O(n^2)$ 或更小，虽然常数可能略大，但 $n\le 1500$，可以轻松通过。

## Code

虽然法二少几个要递推方东西稍微简单一点，但赛时写的法一所以就贴法一代码了。

::::info[Code]

```cpp
#include <bits/stdc++.h>
using namespace std; 

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 
	
	int n, m; 
	cin >> n >> m; 
	vector<int> a(n + 1), b(n + 1); 
	for (int i = 1; i <= n; i++) cin >> a[i]; 
	for (int i = 1; i <= n; i++) cin >> b[i]; 
	vector c(n + 1, vector<int>(n + 1)); // 每个点的人数
	// wasd 分别表示上左下右
	vector sumaw(n + 2, vector<long long>(n + 2)), // 左上斜线人数和
			sumwd(n + 2, vector<long long>(n + 2)), // 右上斜线人数和
			sumas(n + 2, vector<long long>(n + 2)), // 左下斜线人数和
			sumsd(n + 2, vector<long long>(n + 2)), // 右下斜线人数和
			sumw(n + 2, vector<long long>(n + 2)), // 上方三角人数和
			suma(n + 2, vector<long long>(n + 2)), // 左侧三角人数和
			sums(n + 2, vector<long long>(n + 2)), // 下方三角人数和
			sumd(n + 2, vector<long long>(n + 2)), // 右侧三角人数和
			disaw(n + 2, vector<long long>(n + 2)), // 左上三角距离和
			diswd(n + 2, vector<long long>(n + 2)), // 右上三角距离和
			disas(n + 2, vector<long long>(n + 2)), // 左下三角距离和
			dissd(n + 2, vector<long long>(n + 2)), // 右下三角距离和
			disw(n + 2, vector<long long>(n + 2)), // 上方三角距离和
			disa(n + 2, vector<long long>(n + 2)), // 左侧三角距离和
			diss(n + 2, vector<long long>(n + 2)), // 下方三角距离和
			disd(n + 2, vector<long long>(n + 2)); // 右方三角距离和
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= n; j++) {
			c[i][j] = 1ll * a[i] * b[j] % m; 
			sumaw[i][j] = sumaw[i - 1][j - 1] + c[i][j]; 
			sumwd[i][j] = sumwd[i - 1][j + 1] + c[i][j]; 
			disaw[i][j] = disaw[i - 1][j - 1] + sumaw[i - 1][j - 1]; 
			diswd[i][j] = diswd[i - 1][j + 1] + sumwd[i - 1][j + 1]; 
			sumw[i][j] = sumw[i - 1][j] + sumaw[i][j] + sumwd[i][j] - c[i][j]; 
			disw[i][j] = disw[i - 1][j] + disaw[i][j] + diswd[i][j] + sumw[i - 1][j]; 
		}
	}
	for (int i = n; i; i--) {
		for (int j = 1; j <= n; j++) {
			sumas[i][j] = sumas[i + 1][j - 1] + c[i][j]; 
			sumsd[i][j] = sumsd[i + 1][j + 1] + c[i][j]; 
			disas[i][j] = disas[i + 1][j - 1] + sumas[i + 1][j - 1]; 
			dissd[i][j] = dissd[i + 1][j + 1] + sumsd[i + 1][j + 1]; 
			suma[i][j] = suma[i][j - 1] + sumaw[i][j] + sumas[i][j] - c[i][j]; 
			sums[i][j] = sums[i + 1][j] + sumas[i][j] + sumsd[i][j] - c[i][j]; 
			disa[i][j] = disa[i][j - 1] + disaw[i][j] + disas[i][j] + suma[i][j - 1]; 
			diss[i][j] = diss[i + 1][j] + disas[i][j] + dissd[i][j] + sums[i + 1][j]; 
		}
		for (int j = n; j; j--) { // 注意 sumd 和 disd 的递推顺序
			sumd[i][j] = sumd[i][j + 1] + sumwd[i][j] + sumsd[i][j] - c[i][j]; 
			disd[i][j] = disd[i][j + 1] + diswd[i][j] + dissd[i][j] + sumd[i][j + 1]; 
		}
	}
	long long ans = 0; 
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= n; j++) {
			ans ^= disw[i][j] + disa[i][j] + 
					diss[i][j] + disd[i][j] - 
					disaw[i][j] - diswd[i][j] - 
					disas[i][j] - dissd[i][j] + 
					1ll * (i - 1) * n + j - 1; 
		}
	}
	cout << ans; 
    return 0; 
}

```

::::

---

### 题解 15：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：ryan_yao（UID 1028795）
- 发布时间：2026-09-20 21:05
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pej9aa19

# ABC476F Chebyshev Cafe 题解

本题思路有两种，一种是 `四向三角前缀和递推法`，还有一种是 `切比雪夫距离转曼哈顿距离`。
## 1.四向三角前缀和递推法
先考虑 $f[i][j]$ 能否从相邻项转移，那么如果是 $f[i][j - 1] \to f[i][j]$，发生改变的左右两个三角形里面居民的交通费用。

所以思路就是先暴力求出 $f[1][1]$，再把第一列的都递推求出来，如下图：
![](https://cdn.luogu.com.cn/upload/image_hosting/raenohtm.webp?x-oss-process=image/resize,m_lfit,w_500/quality,Q_95)

再通过每一行的第一个转移出这一行每个元素的 $f$。如下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/3v9bx91b.webp?x-oss-process=image/resize,m_lfit,w_500/quality,Q_95)

于是就可以写出自上往下的递推：
```cpp
for (int i = 2; i <= n; ++i) {
    f[i][1] = f[i - 1][1];
    for (int j = 1; j < i; ++j) {
        f[i][1] += s[j][i - j];
    }
    for (int j = i; j <= n; ++j) {
        f[i][1] -= s[j][j - i + 1];
    }
}
```

以及自左往右的递推：
```cpp
for (int i = 1; i <= n; ++i) {
      for (int j = 1; j <= n; ++j) {
          if (j > 1) f[i][j] = f[i][j - 1] + Left(i, j - 1) - Right(i, j);
          ans ^= f[i][j] + (i - 1) * n + j - 1;
      }
  }
```

### 代码

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>

using namespace std;

typedef long long LL;

const int N = 1510;

int n, m, a[N], b[N];
LL s[N][N], lu[N][N], ld[N][N], ru[N][N], rd[N][N], f[N][N], ans;

// 上下两个半三角形都包含中心行，合并时减去重复的行前缀或行后缀
LL Left(int x, int y) {
    return lu[x][y] + ld[x][y] - s[x][y];
}

LL Right(int x, int y) {
    return ru[x][y] + rd[x][y] - (s[x][n] - s[x][y - 1]);
}

int main() {
    // 1. 计算行前缀和，以及第一个会面地点的费用
    scanf("%d%d", &n, &m);
    for (int i = 1; i <= n; ++i) scanf("%d", &a[i]);
    for (int i = 1; i <= n; ++i) scanf("%d", &b[i]);

    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) {
            LL w = 1LL * a[i] * b[j] % m;
            s[i][j] = s[i][j - 1] + w;
            f[1][1] += w * max(i - 1, j - 1);
        }
    }

    // 2. 预处理四个方向的半三角形人数和
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) {
            lu[i][j] = lu[i - 1][j - 1] + s[i][j];
        }
    }
    for (int i = 1; i <= n; ++i) {
        for (int j = n; j >= 1; --j) {
            ru[i][j] = ru[i - 1][j + 1] + s[i][n] - s[i][j - 1];
        }
    }
    for (int i = n; i >= 1; --i) {
        for (int j = 1; j <= n; ++j) {
            ld[i][j] = ld[i + 1][j - 1] + s[i][j];
        }
    }
    for (int i = n; i >= 1; --i) {
        for (int j = n; j >= 1; --j) {
            rd[i][j] = rd[i + 1][j + 1] + s[i][n] - s[i][j - 1];
        }
    }

    // 3. 向下递推所有第一列的费用，存入 f[i][1]
    for (int i = 2; i <= n; ++i) {
        f[i][1] = f[i - 1][1];
        for (int j = 1; j < i; ++j) {
            f[i][1] += s[j][i - j];
        }
        for (int j = i; j <= n; ++j) {
            f[i][1] -= s[j][j - i + 1];
        }
    }

    // 4. 从每行第一列出发，向右递推并计算异或和
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= n; ++j) {
            if (j > 1) f[i][j] = f[i][j - 1] + Left(i, j - 1) - Right(i, j);
            ans ^= f[i][j] + (i - 1) * n + j - 1;
        }
    }
    printf("%lld\n", ans);

    return 0;
}
```

## 2.切比雪夫距离转曼哈顿距离

题目求解的是

$$
\text{ans} = \bigoplus\limits_{i=1}^n \bigoplus\limits_{j=1}^n (f(i,j)+(i-1)n+(j-1))
$$

其中 $f(i,j)$ 已经是 $O(n^2)$，再加上外层的 $O(n^2)$，整体是 $O(n^4)$。

我们进一步分析后发现，对 $f(i,j)$ 可以通过切比雪夫距离转曼哈顿距离进行简化，

$$
f(i,j) = \sum\limits_{x=1}^n \sum\limits_{y=1}^n W_{x,y} \max (\lvert x-i \rvert, \lvert y-j \rvert)
$$

令居民位置 $(x,y)$ 和会面地点 $(i,j)$ 变换后的坐标分别为 $(u,v)$ 和 $(U,V)$：

$$
\begin{cases}
u = x + y \\
v = x - y
\end{cases}
\qquad
\begin{cases}
U = i + j \\
V = i - j
\end{cases}
$$

原网格变换后得到的点集为：

$$
\Omega = \{ (x+y, x-y) \mid x,y \in \{ 1,\ldots,n \} \}
$$

记 $W'_{u,v}$ 为新坐标 $(u,v)$ 上的人数，即 $W'_{x+y,x-y}=W_{x,y}$

$$
\begin{aligned}
f(i,j)
&= \frac{1}{2} \sum\limits_{(u,v) \in \Omega} W'_{u,v} (\lvert u-U \rvert + \lvert v-V \rvert )\\
&= \frac{1}{2} \sum\limits_{(u,v) \in \Omega} W'_{u,v} \lvert u-U \rvert + \frac{1}{2} \sum\limits_{(u,v) \in \Omega} W'_{u,v} \lvert v-V \rvert
\end{aligned}
$$

第一项的距离因子与 $v$ 无关，第二项的距离因子与 $u$ 无关，可以分别按坐标汇总人数，再用前缀和计算。

先用 $w_1[k]$ 汇总所有 $u=k$ 的居民人数，$w_2[k]$ 汇总所有 $v=k$ 的居民人数，然后计算四个前缀和：

$$
\begin{aligned}
&\text{s}[k] = \sum\limits_{u=2}^k w_1[u]&\qquad&\text{ss}[k] = \sum\limits_{u=2}^k u w_1[u]\\
&\text{t}[k] = \sum\limits_{v=1-n}^k w_2[v]&\qquad&\text{tt}[k] = \sum\limits_{v=1-n}^k v w_2[v]
\end{aligned}
$$

于是，

$$
\begin{aligned}
2 \times f(i,j)
&=& &\sum\limits_{(u,v) \in \Omega, u \le U} (UW'_{u,v}-uW'_{u,v}) + \sum\limits_{(u,v) \in \Omega, u > U} (uW'_{u,v}-UW'_{u,v}) \\
& &+&\sum\limits_{(u,v) \in \Omega, v \le V} (VW'_{u,v}-vW'_{u,v}) + \sum\limits_{(u,v) \in \Omega, v > V} (vW'_{u,v}-VW'_{u,v}) \\[20pt]
&=& &U\sum\limits_{(u,v) \in \Omega, u \le U} W'_{u,v} - \sum\limits_{(u,v) \in \Omega, u \le U} uW'_{u,v} + \sum\limits_{(u,v) \in \Omega, u > U} uW'_{u,v} - U\sum\limits_{(u,v) \in \Omega, u > U} W'_{u,v} \\
& &+&V\sum\limits_{(u,v) \in \Omega, v \le V} W'_{u,v} - \sum\limits_{(u,v) \in \Omega, v \le V} vW'_{u,v} + \sum\limits_{(u,v) \in \Omega, v > V} vW'_{u,v} - V\sum\limits_{(u,v) \in \Omega, v > V} W'_{u,v}\\[20pt]
&=& &U \times \text{s}[U] - \text{ss}[U] + (\text{ss}[2n] - \text{ss}[U]) - U \times (\text{s}[2n] - \text{s}[U]) \\
& &+&V \times \text{t}[V] - \text{tt}[V] + (\text{tt}[n-1] - \text{tt}[V]) - V \times (\text{t}[n-1] - \text{t}[V])
\end{aligned}
$$

### 代码
```cpp
#include <iostream>
#include <cstdio>
#include <map>

using namespace std;

typedef long long LL;

const int N = 1510;

int n, m, a[N], b[N];
map<int, LL> w1, w2, s1, ss1, s2, ss2;
LL ans;

int main() {
    scanf("%d%d", &n, &m);
    for (int i = 1; i <= n; ++i) scanf("%d", &a[i]);
    for (int i = 1; i <= n; ++i) scanf("%d", &b[i]);

    for (int i = 1; i <= n; ++i) {
        for (int j = 1, w; j <= n; ++j) {
            // { i, j } → { i + j, i − j }
            w = 1LL * a[i] * b[j] % m;
            w1[i + j] += w;
            w2[i - j] += w;
        }
    }

    for (int i = 2; i <= 2 * n; ++i) {
        s1[i] = s1[i - 1] + w1[i];
        ss1[i] = ss1[i - 1] + i * w1[i];
    }
    for (int i = 1 - n; i <= n - 1; ++i) {
        s2[i] = s2[i - 1] + w2[i];
        ss2[i] = ss2[i - 1] + i * w2[i];
    }

    for (int i = 1; i <= n; ++i) {
        for (int j = 1, u, v; j <= n; ++j) {
            u = i + j, v = i - j;
            LL sum1 = ss1[2 * n] - ss1[u] - u * (s1[2 * n] - s1[u]) + u * s1[u] - ss1[u];
            LL sum2 = ss2[n - 1] - ss2[v] - v * (s2[n - 1] - s2[v]) + v * s2[v] - ss2[v];
            LL cur = (sum1 + sum2) / 2;
            ans ^= cur + (i - 1) * n + j - 1;
        }
    }

    printf("%lld\n", ans);

    return 0;
}

```

---

### 题解 16：题解：AT_abc476_f [ABC476F] Chebyshev Cafe

- 作者：wangzichen20240101（UID 1392708）
- 发布时间：2026-09-22 18:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/45didcai

切比雪夫距离满足恒等式：

$$
\max(|x|,|y|)=\frac{|x+y|+|x-y|}{2}
$$

因此两点 $(s,t)$ 与 $(i,j)$ 之间的交通费可以拆成两个一维绝对值之和的一半。

令

$$
u=s+t,\quad v=s-t,\quad p=i+j,\quad q=i-j
$$

则

$$
\max(|s-i|,|t-j|)=\frac{|u-p|+|v-q|}{2}
$$

于是

$$
f(i,j)=\frac{1}{2}\left(\sum_{s,t} C_{s,t}|(s+t)-(i+j)|+\sum_{s,t} C_{s,t}|(s-t)-(i-j)|\right)
$$

这样就把原问题拆成了两个独立的一维问题。

按 $u=s+t$ 把所有人分组，记

$$
W[u]=\sum_{s+t=u} C_{s,t}
$$

则第一个和式为：

$$
G(p)=\sum_u W[u]\,|u-p|
$$

同理按 $v=s-t$ 分组，记

$$
V[v]=\sum_{s-t=v} C_{s,t}
$$

第二个和式为

$$
H(q)=\sum_v V[v]\,|v-q|
$$

对 $W$ 和 $V$ 分别做前缀和，就可以在 $O(1)$ 时间内算出任意 $G(p)$ 和 $H(q)$。具体地，计算 $\sum W[u]|u-p|$ 时，按 $u\le p$ 和 $u>p$ 拆开，用前缀权重和与前缀加权和即可。

最终

$$
f(i,j)=\frac{G(i+j)+H(i-j)}{2}
$$

枚举所有格子 $(i,j)$，计算

$$
f(i,j)+(i-1)N+(j-1)
$$

并将这些值全部按位异或，即为答案。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 1505;
int n,m;
int a[N],b[N];
int w[2 * N],v[2 * N];
int sw[2 * N],sws[2 * N];
int sv[2 * N],svs[2 * N];
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    cin >> n >> m;
    for(int i = 1;i <= n;++i) cin >> a[i];
    for(int i = 1;i <= n;++i) cin >> b[i];
    int mx = 2 * n;
    for(int i = 1;i <= n;++i){
        for(int j = 1;j <= n;++j){
            int c = (a[i] * b[j]) % m;
            int s = i + j;
            int d = i - j + n;
            w[s] += c;
            v[d] += c;
        }
    }
    for(int i = 2;i <= mx;++i){
        sw[i] = sw[i - 1] + w[i];
        sws[i] = sws[i - 1] + i * w[i];
    }
    for(int i = 1;i <= mx - 1;++i){
        sv[i] = sv[i - 1] + v[i];
        svs[i] = svs[i - 1] + (i - n) * v[i];
    }
    int tw = sw[mx];
    int tws = sws[mx];
    int tv = sv[mx - 1];
    int tvs = svs[mx - 1];
    int ans = 0;
    for(int i = 1;i <= n;++i){
        for(int j = 1;j <= n;++j){
            int t = i + j;
            int u = i - j;
            int k = u + n;
            int lw = sw[t];
            int lws = sws[t];
            int g = t * lw - lws + (tws - lws) - t * (tw - lw);
            int lv = sv[k];
            int lvs = svs[k];
            int h = u * lv - lvs + (tvs - lvs) - u * (tv - lv);
            int f = (g + h) / 2;
            ans ^= (f + (i - 1) * n + (j - 1));
        }
    }
    cout << ans;
    return 0;
}
```

---

### 题解 17：abc476F

- 作者：ygwlan（UID 747917）
- 发布时间：2026-09-21 00:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/re8tqe53

:::info[前情提要]
终于做完 ABCDE 了，我想下班。  
算了赶紧写吧。
:::
## 思路
读懂题了。   
好阴的东西。   
求每一点 $(i,j)$ 的 $(i-1)n+j+\sum_{1\le k,l\le n}w_{k,l}\times \max(|i-k|,|j-l|) $，其中 $w_{k,l}=a_k\times b_l \bmod M$。   
感觉特殊的给定权值方式没啥用啊，算了不研究这个切入点了。

---
也就是说我们要求带权的一个 $\max(|i-k|,|j-l|)$ 的距离。   
难算，不如我的曼哈顿距离，考虑转化吧。   
于是就成了：  
> 请使用 $x,y$ 在不进行两个量均未知的比较运算的情况下算出 $\max (x,y)$。

诶有点熟悉。   
~~我记得我小学够能串的但是我就是不外露我学的多。~~   
我记得当时有一个和差问题。
$$
\left\{
\begin{aligned}
x+y=a  \\
x-y=b
\end{aligned}
\right.
$$
方程的解显然是   
$$
\left\{
\begin{aligned}
x=\frac{a+b}{2}  \\
y=\frac{a-b}{2}
\end{aligned}
\right.
$$  
小学的时候满足 $x,y,a,b>0$。  
此时显然 $x>y$。  
诶那我们这个情况下 $x,y>0$，但是如何使 $a,b>0$ 呢。  
嗯对就是绝对值。   

令 
$$a=|(i-k)+(j-l)|=|(i+j)-(k+l)|\\
b=|(i-k)-(j-l)|=|(i-j)-(k-l)|$$  
然后我们就解出来 $x$ 的式子，很一坨。

---
$$
\begin{aligned}
f(i,j) &= \sum w_{k,l} \frac{|(i+j)-(k+l)|+|(i-j)-(k-l)|}{2}\\
&=\frac{1}{2}(\sum w_{k,l}|(i+j)-(k+l)|+\sum w_{k,l}|(i-j)-(k-l)|)
\end{aligned}$$
对于第一部分，可以将 $(i,j)$ 映射为 $i+j-1$ 上的点，转化为了一位的加权距离，这就简单了。   
至于为何减一，注意 $2\le i+j\le 2n$，因此减一会将点的编号在 $[1,2n-1]$ 之间，方便处理。  
具体地，想算出一维 $i$ 点离别的点的加权距离 $dis_i$，可以写成：  
$$dis_i=i\sum_{1\le j\lt i} w_j-(\sum_{1\le j\lt i}w_j j)+(\sum_{i\lt j\le n}w_j j)-i\sum_{i\lt j\le n} w_j$$
其中 $\sum w_i$ 和 $\sum w_ii$ 形式的计算都可以前缀和求出来。然后没了。   

第二部分同理，要映射到 $i-j+n$ 上。  
至于为何加 $n$，因为 $1-n\le i-j\le n-1$，加 $n$ 可以方便处理。


注意数据范围。   
十年。OI。一场空。不开。数据删除。见祖宗。

$O(n^2)$。
```cpp
#include <bits/stdc++.h>
#define SACRIFICING using
#define THE namespace
#define ROOK std
SACRIFICING THE ROOK;
typedef long long ll;
int n,m;
ll a[1509],b[1509];
ll w[1509][1509];
ll s[3009],t[3009];
ll dps[3009],dpt[3009];
ll f[1509][1509];
int main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i];
	for(int j=1;j<=n;j++)cin>>b[j];
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			w[i][j]=1ll*a[i]*b[j]%m;
			s[i+j-1]+=w[i][j];
			t[i-j+n]+=w[i][j];
		}
	}
	for(int i=1;i<2*n;i++){		
		dps[i]=dps[i-1]+s[i]*i;
		dpt[i]=dpt[i-1]+t[i]*i;
        s[i]+=s[i-1];
		t[i]+=t[i-1];
	}
	ll ans=0;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			int l=i+j-1;
			f[i][j]+=s[l-1]*l-dps[l-1]+dps[n*2-1]-dps[l]-(s[n*2-1]-s[l])*l;
			l=i-j+n;
            
			f[i][j]+=t[l-1]*l-dpt[l-1]+dpt[n*2-1]-dpt[l]-(t[n*2-1]-t[l])*l;
			f[i][j]/=2;
        //    cout<<f[i][j]<<' ';
			f[i][j]+=(i-1)*n+j-1;
			ans^=f[i][j];
            
		}
	}cout<<ans;
	return 0;
}

```
首先这是第一次我得到了黄 perf。   
纪念一下。
:::info[后记]
题解：
> [C](https://www.luogu.com.cn/article/qe34303p)[D](https://www.luogu.com.cn/article/enjaqqin)[E](https://www.luogu.com.cn/article/sb8k2fyy)[F](https://www.luogu.com.cn/article/re8tqe53)。

![](https://cdn.luogu.com.cn/upload/image_hosting/h3iocb0u.webp)
笑点解析：人生第一次黄 perf，之[前](https://www.luogu.com.cn/article/b6cmhza8)[三](https://www.luogu.com.cn/article/2jz05apu)次接近黄 perf 的遗憾，目前也是没有了。   
哦哦注意到“三”的那个声称蓝 perf 实际 ABCEF 就已经黄 perf 了。  
你问第三次？哦就是上一次因为物理课然后没打成 ABC 然后 vp 黄 perf 并且有概率 2100 然后一步上蓝。

---
绷点解析：注意到第二名和第四名是跟我一个市的，难绷。   
然后不难发现我跟第二名差 2 秒 1 名，跟第四名差 39 秒 6 名。   
羁绊这一块。

---
fun facts：当时比赛结束时我发现我离第 314 名就差两名然后求你了踢作弊者给我放到吧然后踢太多了。   
314 是圆周率的近似也是我**合奏**认识的朋友的生日。   
也算是一种[弥补](https://www.luogu.com.cn/article/2jz05apu)。（
:::

---

