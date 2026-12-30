# AT_abc260_g [ABC260G] Scalene Triangle Area

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc260_g

## 题目描述

有一个 $N \times N$ 的网格，我们称从上往下第 $i$ 行，从左往右第 $j$ 列的格子为 $(i,j)$。  
每个格子上至多放有 $1$ 个棋子。  
网格的状态由 $N$ 个字符串 $S_i$ 给出：

- 当 $S_i$ 的第 $j$ 个字符为 `O` 时，表示 $(i,j)$ 上有 $1$ 个棋子；
- 当 $S_i$ 的第 $j$ 个字符为 `X` 时，表示 $(i,j)$ 上没有棋子。

给定整数 $M$。对于放在 $(s,t)$ 的棋子 $P$，定义 $P$ 能“守护”的格子 $(u,v)$ 满足以下所有条件：

- $s \le u \le N$
- $t \le v \le N$
- $(u-s) + \frac{(v-t)}{2} < M$

现在给定 $Q$ 个格子 $(X_i, Y_i)$，请你求出每个格子被多少个棋子守护。

## 输入格式

输入按以下格式从标准输入给出。

> $N$ $M$  
> $S_1$  
> $S_2$  
> $\vdots$  
> $S_N$  
> $Q$  
> $X_1$ $Y_1$  
> $X_2$ $Y_2$  
> $\vdots$  
> $X_Q$ $Y_Q$

## 输出格式

输出 $Q$ 行。  
第 $i$ 行输出格子 $(X_i, Y_i)$ 被守护的棋子数量。

## 样例

### 样例输入 #1

```text
4 2
OXXX
XXXX
XXXX
XXXX
6
1 1
1 4
2 2
2 3
3 1
4 4
```

### 样例输出 #1

```text
1
1
1
0
0
0
```

### 样例输入 #2

```text
5 10
OOOOO
OOOOO
OOOOO
OOOOO
OOOOO
5
1 1
2 3
3 4
4 2
5 5
```

### 样例输出 #2

```text
1
6
12
8
25
```

### 样例输入 #3

```text
8 5
OXXOXXOX
XOXXOXOX
XOOXOOXO
OXOOXOXO
OXXOXXOX
XOXXOXOX
XOOXOOXO
OXOOXOXO
6
7 2
8 1
4 5
8 8
3 4
1 7
```

### 样例输出 #3

```text
5
3
9
14
5
3
```

## 提示

### 数据范围

- $N, M, X_i, Y_i, Q$ 为整数
- $1 \le N \le 2000$
- $1 \le M \le 2N$
- $S_i$ 只包含 `O` 和 `X`
- $1 \le Q \le 2 \times 10^5$
- $1 \le X_i, Y_i \le N$

### 样例解释 1

只有 $(1,1)$ 有棋子，该棋子能守护如下用 `#` 表示的格子：

```
####
##..
....
....
```

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：AT_abc260_g Scalene Triangle Area 题解

- 作者：wnsyou（UID 724052）
- 发布时间：2023-05-11 12:05
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/nyqb3mrr

[题目传送门](https://www.luogu.com.cn/problem/AT_abc260_g)

## 题意

给定一个大小为 $n\times n$ 的字符矩阵，每个字符为 `X` 或者 `O`。

对于一个位于 $(x,y)$ 的字符 `o` 和一个格子 $(u,v)$，如果满足以下条件，那么 $(u,v)$ 就可以被 $(x,y)$ 控制。

- $x \leqslant u \leqslant n$，$y \leqslant v \leqslant n$。
- $(u-x)+\frac{v-y}{2} < m$。

给定 $m$ 和询问数 $Q$，每次询问给定 $u$ 和 $v$，求有多少个格子可以控制 $(u,v)$。

## 思路

分为两种做法。

### 0x00

![](https://cdn.luogu.com.cn/upload/image_hosting/zl7sw99g.png)

推一推式子，可以发现：

- 第 $x$ 行第 $(y - 2 \times m) \sim y$ 列的 `O` 都可以控制 $(x,y)$。
- 第 $x - 1$ 行第 $(y - 2 \times (m - 1)) \sim y$ 列的 `O` 都可以控制 $(x,y)$。
- 以此类推。
- 第 $x - m + 1$ 行第 $y - 1$ 列与第 $y$ 列的 `O` 可以控制 $(x,y)$。
- 第 $1 \sim (x - m)$ 行没有可以控制 $(x,y)$ 的格子。

做法就出来了，对于每次询问在线求答案即可。

还有一个小问题，枚举每一行和每一列求答案是 $O(n^2)$ 的，但每一行对答案有贡献的部分是一个区间，可以用前缀和优化，总时间复杂度为 $O(n^2+ Q\times n)$，**并不是最优解法，但可以过此题。**

```cpp
#include <iostream>

using namespace std;

int n, m, q, x, y, sum[2010][2010];
char c;

int main () {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> m;
  for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n; j++) {
      cin >> c;
      sum[i][j] = sum[i][j - 1] + (c == 'O'); // n 行的前缀和
    }
  }
  for (cin >> q; q; q--) {
    cin >> x >> y;
    int cnt = 0;
    for (int i = 0; i < m && x - i; i++) { // 枚举每一行，如果超出矩阵范围就退出循环
      cnt += sum[x - i][y] - sum[x - i][max(0, y - 2 * (m - i))]; // 前缀和
    }
    cout << cnt << '\n';
  }
  return 0;
}
```

### 0x01

二维差分。

![](https://cdn.luogu.com.cn/upload/image_hosting/sqn8fsfr.png)

对于一个位于 $(x,y)$ 的 `O`，可以控制的范围如上，其他的自己推一下（

先对于每一行列差分一下，变成下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/2mretq9q.png)

观察上图，可以发现：第一列可以轻松的用行差分优化，但后面的 $-1$ 怎么办呢？

我们要引入一个差分思想：一个不行就两个！

把这个差分矩阵拆成两个，在最后还原时将两个矩阵加起来。

![](https://cdn.luogu.com.cn/upload/image_hosting/p0ykfv99.png)

左边矩阵差分点只有两个，可以 $O(1)$ 处理差分，可右边怎么办呢？

仔细观察一下，欸，$-1$ 的位置有规律！

将右边矩阵优化成下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/d6pzcg82.png)

差分矩阵通过前缀和思想还原原矩阵，上图每次只要加上 $(x - 1,y + 2)$ 的值就可以了，还原原矩阵时需要将两个差分矩阵加起来，再对它进行列前缀和即可，时间复杂度 $O(n^2+Q)$。

具体实现看代码。

```cpp
#include <iostream>

using namespace std;

int n, m, q, x, y, sum[2010][2010], num[2010][12010][2]; // 注意数组的大小
char c;

int main () {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> m;
  for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n; j++) {
      cin >> c;
      if (c == 'O') {
        num[i][j][0]++, num[min(n + 1, i + m)][j][0]--; // 左边矩阵
        num[i][j + 2 * m][1]--, num[min(n + 1, i + m)][j][1]++; // 右边矩阵
      }
    }
  }
  for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n + 2 * m; j++) {
      num[i][j][1] += num[i - 1][j + 2][1]; // 左右矩阵各自进行还原
      num[i][j][0] += num[i - 1][j][0];
      if (j <= n) {
        sum[i][j] = sum[i][j - 1] + num[i][j][1] + num[i][j][0]; // 最终的矩阵还原
      }
    }
  }
  for (cin >> q; q; q--) {
    cin >> x >> y;
    cout << sum[x][y] << '\n';
  }
  return 0;
}
```

---

### 题解 2：[题解]AT_abc260_g [ABC260G] Scalene Triangle Area

- 作者：WaterSun（UID 383395）
- 发布时间：2023-07-31 15:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/plprw91v

# 思路

对于每一行 `O` 的个数，我们可以用前缀和预处理出来。

那么，对于每一次询问时，能够控制 $(x,y)$ 的点，一定在以 $(x,y)$ 为右下角，边长分别为 $\min(m,x)$ 和 $\min(m,y)$ 的矩形。

那么，我们考虑循环这个矩阵的每一行。因为我们已经预处理出每一行 $i$，前 $j$ 的位置有 `O` 的数量 $s_{i,j}$。

由此，用前缀和表示第 $i$ 行的贡献（这里的第 $i$ 行表示的是从 $x$ 向上数 $i$ 行）：

$$
s_{x - i,y} - s_{x - i,y - 2 \times (m - i)}
$$

**注意：$y - 2 \times (m - 1)$ 有可能小于 $0$，要和 $0$ 取 $\max$。**

时间复杂度 $\Theta(mq)$。

# code

```cpp
#include <bits/stdc++.h>
#define re register

using namespace std;

const int N = 2010;
int n,m,q;
int s[N][N];
char arr[N];

inline int read(){
	int r = 0,w = 1;
	char c = getchar();
	while (c < '0' || c > '9'){
		if (c == '-') w = -1;
		c = getchar();
	}
	while (c >= '0' && c <= '9'){
		r = (r << 3) + (r << 1) + (c ^ 48);
		c = getchar();
	}
	return r * w;
}

int main(){
	n = read();
	m = read();
	for (re int i = 1;i <= n;i++){
		scanf("%s",arr + 1);
		for (re int j = 1;j <= n;j++){
			if (arr[j] == 'O') s[i][j] = s[i][j - 1] + 1;
			else s[i][j] = s[i][j - 1];
		}
	}
	q = read();
	while (q--){
		int x,y,ans = 0;
		x = read();
		y = read();
		for (re int i = 0;i < min(m,x);i++) ans += s[x - i][y] - s[x - i][max(y - 2 * (m - i),0)];
		printf("%d\n",ans);
	}
	return 0;
}
```

---

### 题解 3：题解：AT_abc260_g [ABC260G] Scalene Triangle Area

- 作者：littleandy（UID 784883）
- 发布时间：2025-09-24 17:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q83ya9s4

[AT_abc260_g [ABC260G] Scalene Triangle Area](https://www.luogu.com.cn/problem/AT_abc260_g)

提供一种 $\mathcal O(n^2+Q)$ 的做法。

因为每个棋子能够覆盖的地方是一个三角形，相当于一个矩形的一半，而矩形的加减可以容易地用差分实现，所以我们考虑整个数组的差分序列。

顺便提一句，一维差分序列是 $d_i=a_i-a_{i-1}$

二维差分序列是 $d_{i,j}=a_{i,j}-a_{i-1,j}-a_{i,j-1}+a_{i-1,j-1}$

所以，根据此式，可以得出差分序列的变化。下图比较形象：

![](https://cdn.luogu.com.cn/upload/image_hosting/fyzv82t9.png)

我们将每条直线固定不变的 $2x+y$ 记作此直线的特征值。

其中，绿色直线满足特征值为 $2(i+M+1)+j$，橙色直线满足特征值为 $2(i+M)+j$，那么，比较容易想到，可以对于每条这样的直线，都维护一下差分序列，具体操作可以维护每条直线差分序列的差分序列（其实还是挺好懂的吧，因为区间加就相当于是差分单点加减），左上角的小绿点也可以当做直线考虑。

然后此题差不多就结束了。最后对差分数组 $d$ 求二维前缀和就能得到原数组 $a$。

关于代码：代码细节较多，因为数组溢出以及直线处理等原因容易 RE，需要细心调试。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2005;
int cf[N << 2][N >> 1], d[N][N];
/*
cf 表示每条直线的差分数组
第一维表示直线的特征值（显然小于等于 3n）
第二维表示这个点在直线中的编号
*/
// d 表示原来的差分数组
char s[N][N];
int n, m, q, x, y;
#define check(x) x > 0 && x <= n
// 表示将某直线两坐标之间的点值加上 c
void add(int x1, int y1, int x2, int y2, int c) {
	int s = 2 * x1 + y1; // 特征值
	if (s > 3 * n) return; // 小心 RE！
	int l = y1 + 1 >> 1, r = y2 + 1 >> 1;
	r = min(r, n + 1 >> 1); // 小心 RE！
	cf[s][l] += c, cf[s][r + 1] -= c;
}
int main() {
	scanf("%d%d", &n, &m);
	for (int i = 1; i <= n; i++) {
		scanf("%s", s[i] + 1);
		for (int j = 1; j <= n; j++)
			if (s[i][j] == 'O') // 具体操作看图
				add(i, j, i, j, 1),
				add(i + m, j, i, j + 2 * m, -1),
				add(i + m, j + 2, i + 1, j + 2 * m, 1);
	}
	for (int i = 3; i <= n * 3; i++)
		for (int j = 1; j <= n + 1 >> 1; j++) {
			cf[i][j] += cf[i][j - 1];
			if (i & 1 && check((i + 1 >> 1) - j)) // 小心 RE！
				d[(i + 1 >> 1) - j][j * 2 - 1] = cf[i][j];
			if (i % 2 == 0 && check((i >> 1) - j)) // 小心 RE！
				d[(i >> 1) - j][j << 1] = cf[i][j];
		}
	for (int i = 1; i <= n; i++)
		for (int j = 1; j <= n; j++)
			d[i][j] += d[i - 1][j] + d[i][j - 1] - d[i - 1][j - 1]; // 求出原数组
	scanf("%d", &q);
	while (q--)
		scanf("%d%d", &x, &y),
		printf("%d\n", d[x][y]);
	return 0;
}
```

---

### 题解 4：AT ABC260 G

- 作者：__YSC__（UID 743183）
- 发布时间：2024-01-12 08:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/nhjvq98i

# 题目描述

有一个 $N×N$ 的矩阵。第 $i$ 行第 $j$ 列的格子用 $(i,j)$ 表示。每个格子上最多一个棋子。矩阵用 $N$ 个字符串 $
S_i$表示：

- 如果 $S_i$ 的第 $j$ 个字符为 `O`，则 $(i,j)$ 上有一个棋子。
- 如果 $S_i$ 的第 $j$ 个字符为 `X`，则 $(i,j)$ 上没有棋子。

给定整数 
$M$。我们定义格子 $(s,t)$ 上的棋子 $P$ 覆盖了格子 $(u,v)$ 当且仅当满足以下所有条件：

- $s \le u \le N$。
- $t \le v \le N$。
- $(u-s)+\frac{v-t}{2}<M$。

给定 $Q$ 次询问，每次询问给出格子 $(X_i,Y_i)$，请你求出有多少棋子覆盖该格子。

# 思路

可以发现，题目的要求就是在覆盖一个三角形，具体如下：

![](https://cdn.luogu.com.cn/upload/image_hosting/6fjvs99p.png)

很容易可以想到差分，首先横着做一遍差分，得到：

![](https://cdn.luogu.com.cn/upload/image_hosting/cqfiood0.png)

竖着的部分很容易处理，但是斜着的该怎么办呢？

可以分开处理竖着的和斜着的，得到以下两个图：

![](https://cdn.luogu.com.cn/upload/image_hosting/ekvu7nkp.png)

对这两个图前缀和后累加起来，最后再做一遍横向的前缀和即可。

时空复杂度均为 $O(N(N+M))$。

## 细节

注意数组的第二维要开到 $1.2 \times 10^4$，枚举时也要枚举到 $N + 2M$，因为那个位置可能会对答案造成影响。以及在列方向上差分时要注意与 $N+1$ 取最小值，因为 $N+1$ 行对答案没有影响。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;

const int MAXN = 2010;

int n, m, q, sum[MAXN][MAXN], a[MAXN][6 * MAXN], b[MAXN][6 * MAXN];

int main() {
  ios::sync_with_stdio(false), cin.tie(0), cout.tie(0);
  cin >> n >> m;
  for(int i = 1; i <= n; ++i) {
    for(int j = 1; j <= n; ++j) {
      char c;
      cin >> c;
      if(c == 'O') {
        a[i][j]++, a[min(n + 1, i + m)][j]--, b[i][j + 2 * m]--, b[min(n + 1, i + m)][j]++;
      }
    }
  }
  for(int i = 1; i <= n; ++i) {
    for(int j = 1; j <= n + 2 * m; ++j) {
      a[i][j] += a[i - 1][j];
    }
  }
  for(int i = 1; i <= n; ++i) {
    for(int j = 1; j <= n + 2 * m; ++j) {
      b[i][j] += b[i - 1][j + 2];
    }
  }
  for(int i = 1; i <= n; ++i) {
    for(int j = 1; j <= n; ++j) {
      sum[i][j] = sum[i][j - 1] + a[i][j] + b[i][j];
    }
  }
  cin >> q;
  while(q--) {
    int x, y;
    cin >> x >> y;
    cout << sum[x][y] << "\n";
  }
  return 0;
}

```

---

### 题解 5：ABC260G 题解

- 作者：Yealin（UID 706523）
- 发布时间：2023-07-31 16:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u6gppz5j

## Solution

发现 $n \times q$ 是 $4 \times 10^8$ 的，可以通过，所以考虑使用在线做法前缀和。

对于一对 $(x,y)$，能控制它的点的个数可以通过每一行可以控制它的点相加得到。先把式子变化一下：$j>y-2 \times (m-x+i)$。然后就非常明朗了，对于每一行统计出字符 `O` 的个数，在询问时枚举每一行，就可以得出 $y$ 的范围，最后前缀和求解。

```cpp
#include<bits/stdc++.h>
using namespace std; 
const int N=2010;
int n,m,q; 
int s[N][N]; 
signed main(){
	cin>>n>>m; 
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			char c; cin>>c;
			s[i][j]=s[i][j-1]+(c=='O'); 
		}
	} cin>>q; 
	while(q--){ 
		int ans=0; 
		int x,y; cin>>x>>y; 
		for(int i=1;i<=x;i++){ 
			int l=y-2*(m-x+i)+1,r=y; 
			if(l>y) continue; if(l<1) l=1;  
			ans+=s[i][r]-s[i][l-1]; 
		} cout<<ans<<endl; 
	} return 0;  
} //j>y-2(m-x+i) 
```

---

### 题解 6：AT_abc260_g 题解

- 作者：xiehanrui0817（UID 676695）
- 发布时间：2023-05-16 11:46
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/weklq2el

题目：AT_abc260_g

链接：[洛谷](https://www.luogu.com.cn/problem/AT_abc260_g])， [AT](https://atcoder.jp/contests/abc260/tasks/abc260_g)，[vjudge](https://vjudge.csgrandeur.cn/contest/555372#problem/F)

# 题意

- 有一个 $n \times n$ 的矩阵和 $m$ 个棋子，若 $(x, y)$ 是棋子并且 $x <= u, y <= v, (u - x) + \frac{v - y}{2} < m$，那么 $(x, y)$ 就控制了 $(u, v)$，给定 $q$ 组询问，每次给定一个点，问这个点被几个棋子控制。

- 数据范围：$1 \le n \le 2000, 1 \le m \le 2n, 1 \le q \le 2 \times 10^5$。

# 思路

- 可以发现一个棋子可以覆盖的区域像一下区域（红色为棋子，黑色为它控制的点），像一个三角形 （$m = 4$）：

![](https://cdn.luogu.com.cn/upload/image_hosting/hwm7fd7m.png)

- 如果我们把这个三角形内的所有元素 $+1$，最后我们只用输出给定点对应的元素值即可。然后我们发现直接暴力 $+1$ 会超时，首先我们可以做一个列差分，得到下图（$m = 4$）：

![](https://cdn.luogu.com.cn/upload/image_hosting/zpnt42xu.png)

- 然后我们发现直接做列差分是不行的，那该怎么办呢？我们可以把这个图变成两个图，一个做一次行差分，另一个可以斜着做一个差分，这样我们就用 $O(1)$ 做了一个差分，参照下图。做完差分后我们只用把两个差分数组合起来做一遍二维前缀和就得到了答案，$q$ 组询问可以 $O(1)$ 回答。

![](https://cdn.luogu.com.cn/upload/image_hosting/ke17f2oc.png)

- 时间复杂度
  - 每个棋子都做一次差分：$O(n^2)$。
  - 前缀和：$O(n^2)$。
  - $q$ 组询问，每组 $O(1)$，共 $O(q)$
  - 总时间复杂度：$O(n^2 + q)$

---

### 题解 7：[ABC260G] Scalene Triangle Area题解

- 作者：q0y1（UID 755408）
- 发布时间：2023-05-10 17:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nid19too

### [ABC260G] Scalene Triangle Area
### 题意
有一个 $n \times n$ 的矩阵，里面由 `XO` 组成，对于一个 `O`，如果它的坐标是 $(u, v)$ 那么它所可以影响的点的坐标是 $(x, y)$，其中 $(x, y)$ 满足以下条件：

- $u\le x$

- $v\le y$

- $(x-u)+\dfrac{(y-v)}{2}<M$

给定 $N,M,Q$ 和 $Q$ 次询问 $X_i,Y_i$，询问这个位置被几个 `O` 控制。

### 思路

1.暴力（虽然也能过）

对于一个 `O`,它肯定可以影响几行，而每一行也肯定是连续的一段，那么可以枚举行然后计算连续的一段的左端点和右端点，然后前缀和计算（由于后面有正解，这里就不详细解释了）。

```cpp
#include <iostream>

using namespace std;

const int MaxN = 2010;

int f[MaxN][MaxN], n, m, l, r, q, ans;
char c[MaxN][MaxN];

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> m;
  for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n; j++) {
      cin >> c[i][j], f[i][j] = f[i][j - 1] + (c[i][j] == 'O');
    }
  }
  for (cin >> q; q; q--) {
    cin >> l >> r, ans = 0;
    for (int i = max(l - m, 1); i <= l; i++) {
      int j = max(r - (m - (l - i)) * 2, 0);
      (j <= r) && (ans += f[i][r] - f[i][j]);
    }
    cout << ans << '\n';
  }
  return 0;
}
```

2.正解 差分

我们来看这样一组数据
```
OXXXXXXXX
XXXXXXXXX
XXXXXXXXX
XXXXXXXXX
XXXXXXXXX
XXXXXXXXX
XXXXXXXXX
XXXXXXXXX
XXXXXXXXX
```
而 $m$ 设为 
$3$，那么可以得知 `O` 所影响的点是（$1$ 表示影响了）：
```
111111000
111100000
110000000
000000000
……………………
```
那么由于是二位差分所以先以列的方向做差分，可以得到：
```
1,0,0,0,0,0,-1,0,0
1,0,0,0,-1,0,0,0,0
1,0,-1,0,0,0,0,0,0
……………………
```
得到这个后会发现如果直接以行的方向做差分是不行的所以可以把它拆开得到：
```
1,0,0,0,0,0,0,0,0
1,0,0,0,0,0,0,0,0
1,0,0,0,0,0,0,0,0
……………………
```
和：
```
0,0,0,0,0,0,-1,0,0
0,0,0,0,-1,0,0,0,0
0,0,-1,0,0,0,0,0,0
……………………
```
这时第一个矩阵可以做以行的方向做差分了：
```
1,0,0,0,0,0,0,0,0
0,0,0,0,0,0,0,0,0
0,0,0,0,0,0,0,0,0
-1,0,0,0,0,0,0,0,0
……………………
```
那第二个矩阵怎么办？很简单，只要以斜着做差分就行了，如下图所示：
```
0,0,0,0,0,0,-1,0,0
0,0,0,0,0,0,0,0,0
0,0,0,0,0,0,0,0,0
1,0,0,0,0,0,0,0,0
……………………
```
![](https://cdn.luogu.com.cn/upload/image_hosting/j80f4k2b.png)
这样就可以了，这四个差分点分别就是（$i, j$ 表示 `O` 的位置）：$(i, j), (i + m, j), (i, j + 2 \times m), (i + m, j)$

最后反着还原原数组即可。
```cpp
#include <iostream>

using namespace std;

const int MaxN = 2010;

int n, m, t, l, r;
char c[MaxN][MaxN];
int q[MaxN * 3][MaxN], x[MaxN * 3][MaxN * 5], st[MaxN * 3][MaxN * 5];

int main() {
  cin >> n >> m;
  for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n; j++) {
      cin >> c[i][j];
      if (c[i][j] == 'O') {
        q[i][j]++, q[i + m][j]--, x[i][j + 2 * m]--, x[i + m][j]++;
      }
    }
  }
  for (int i = 1; i <= n + m; i++) {
    for (int j = 1; j <= n + 2 * m; j++) {
      x[i][j] += x[i - 1][j + 2];
    }
  }
  for (int i = 1; i <= n + m; i++) {
    for (int j = 1; j <= n; j++) {
      q[i][j] += q[i - 1][j];
    }
  }
  for (int i = 1; i <= n + m; i++) {
    for (int j = 1; j <= n + 2 * m; j++) {
      st[i][j] = q[i][j] + x[i][j];
    }
  }
  for (int i = 1; i <= n + m; i++) {
    for (int j = 1; j <= n + 2 * m; j++) {
      st[i][j] += st[i][j - 1];
    }
  }
  for (cin >> t; t; t--) {
    cin >> l >> r;
    cout << st[l][r] << '\n';
  }
  return 0;
}
```
这是本蒟蒻的第一篇题解，请管理大大放宽放宽吧。

---

