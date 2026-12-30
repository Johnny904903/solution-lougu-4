# AT_agc041_c [AGC041C] Domino Quality

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc041_c

## 题目描述

考虑一个由 $N$ 行 $N$ 列组成的棋盘。你打算在其上放置若干张多米诺骨牌。每张骨牌覆盖相邻的 $2$ 个格子，并且每个格子最多只能被一张骨牌覆盖。

对于棋盘的每一行，定义该行的“质量”为覆盖该行至少一个格子的骨牌的数量。每一列的“质量”也以同样方式定义。

请你找出一种在棋盘上放置至少一张骨牌的方法，使得所有行的质量都与所有列的质量相等。或者，判断不存在这样的放置方法。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$

## 输出格式

如果不存在满足条件的骨牌放置方法，仅输出整数 $-1$。

否则，请输出一种满足条件的骨牌放置方案。输出 $N$ 行，每行一个长度为 $N$ 的字符串。未被骨牌覆盖的格子用 `.`（英文句点）表示，被骨牌覆盖的格子用小写英文字母表示。对于同一张骨牌覆盖的两个格子，使用相同的字母；若相邻的两个格子被不同的骨牌覆盖，则使用不同的字母。

## 样例

### 样例输入 #1

```text
6
```

### 样例输出 #1

```text
aabb..
b..zz.
ba....
.a..aa
..a..b
..a..b
```

### 样例输入 #2

```text
2
```

### 样例输出 #2

```text
-1
```

## 提示

### 限制

- $2 \leq N \leq 1000$

### 样例说明 1

每一行的质量和每一列的质量都是 $2$。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解 AT5694 【[AGC041C] Domino Quality】

- 作者：CYJian（UID 20782）
- 发布时间：2020-02-12 16:21
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/uhamnpzl

这题妙啊

---

首先不难发现，$n<3$ 是无解的。

$n=3$ 可以非常方便地构造：

```plain
e..
e..
.ee
```

然后考虑更大的怎么办。

我们考虑构造多米诺数量为 $3$ 的矩阵：

$n=4$：

```plain
orzz
oree
eero
zzro
```

$n=5$：

```plain
orrzz
oe..e
ae..e
a.eez
oorrz
```

$n=6$：

```plain
oorrzz
.e.e.e
.e.e.e
e.e.e.
e.e.e.
oorrzz
```

$n=7$：

```plain
.oorrzz
oaee...
oa.a...
reea...
r...eaa
z...e.e
z...aae
```

打完这些表后，聪明的观众可能就会说：我会做了！

对于 $n \ge 8$ 的那些表格，我们只需要用上面四个凑就行了。将这些东西放在对角线上就可以了。

比如，对于 $n=9$，我们可以用一个 $n=4$ 和一个 $n=5$ 来凑：

```plain
orzz.....
oree.....
eero.....
zzro.....
....orrzz
....oe..e
....ae..e
....a.eez
....oorrz
```

更大的也用类似的方法凑就行了。大概就先将 $n \bmod 4$ 算出最后凑上哪一个，然后再一直凑 $4$ 直到凑到 $n$ 就行了。

$\rm Code$：

```cpp
const string S4[4] = {"abcc", "abdd", "ccab", "ddab"};
const string S5[5] = {"abbcc", "ad..a", "bd..a", "b.eez", "oorrz"};
const string S6[6] = {"oorrzz", ".a.b.c", ".a.b.c", "d.e.f.", "d.e.f.", "oorrzz"};
const string S7[7] = {".oorrzz", "oabb...", "oa.c...", "rddc...", "r...abb", "z...a.c", "z...ddc"};

char s[1010][1010];

inline void solve(int&n, int x) {
	if(x == 4)
		for(int i = 0; i < x; i++)
			for(int j = 0; j < x; j++)
				s[n + i][n + j] = S4[i][j];
	if(x == 5)
		for(int i = 0; i < x; i++)
			for(int j = 0; j < x; j++)
				s[n + i][n + j] = S5[i][j];
	if(x == 6)
		for(int i = 0; i < x; i++)
			for(int j = 0; j < x; j++)
				s[n + i][n + j] = S6[i][j];
	if(x == 7)
		for(int i = 0; i < x; i++)
			for(int j = 0; j < x; j++)
				s[n + i][n + j] = S7[i][j];
	n += x;
}

int main() {
	int n = ri;
	if(n <= 2) return puts("-1"), 0;
	if(n == 3) {
		puts("a..");
		puts("a..");
		puts(".bb");
		return 0;
	}
	for(int i = 1; i <= n; i++)
		for(int j = 1; j <= n; j++)
			s[i][j] = '.';
	int x = n % 4, N = 1;
	if(x == 0) solve(N, 4);
	if(x == 1) solve(N, 5);
	if(x == 2) solve(N, 6);
	if(x == 3) solve(N, 7);
	while(N <= n) solve(N, 4);
	for(int i = 1; i <= n; i++) {
		for(int j = 1; j <= n; j++)
			putchar(s[i][j]);
		puts("");
	}
	return 0;
}
```

---

### 题解 2：题解：AT_agc041_c [AGC041C] Domino Quality

- 作者：Gua_gua_gua（UID 1201113）
- 发布时间：2026-11-06 21:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/y1esmvyi

首先根据题目我们可以知道放入多米诺骨牌相当于填充一个 $1\times2$ 的小矩阵。横着填一个相当于横着加 $2$ 竖着加 $1$，竖着填一个相当于竖着加 $2$ 横着加 $1$。由此我们很容易想到把所有行和列的质量都填成 $3$ 的倍数，因此 $n = 1$ 或者 $n = 2$ 时没有解，然后我们考虑怎么造出更大的矩阵。

首先对于 $n \le 7$ 的情况，我们可以直接手搓出来，其中 $n = 3$ 时无法构造每行每列质量为 $3$ 需要特殊构造一下。

相同数字代表一个骨牌，0 就是没填。

:::info[$3 \le n \le 7$]

```
n = 3
1 0 0
1 0 0 
0 2 2

n = 4
1 1 2 3
4 4 2 3
5 6 7 7
5 6 8 8

n = 5
1 1 4 4 7
2 2 5 0 7
3 3 5 8 8
0 0 6 9 10
0 0 6 9 10

n = 6
2  2  11 11 0  5 
1  0  0  12 12 5
1  0  8  0  6  6
0  7  8  0  0  3
0  7  9  0  0  3
10 10 9  4  4  0

n = 7
1  1  2  2  7  7  0
4  4  6  13 0  0  0
5  5  6  13 0  0  0
0  0  15 0  8  0  9
0  0  15 0  8  0  9
0  0  0  14 11 12 12
0  0  0  14 11 10 10
```
:::

这些情况的每行每列的质量都是 $3$，然后我们就可以通过在对角线填 $4 \le n \le 7$ 的情况，将 $n > 7$ 的大矩阵表示出来。
例如用 $4 \times 4$ 和 $5 \times 5$ 的矩阵将 $9 \times 9$ 的大矩阵表示出来。

`x` 表示 $4 \times 4$ 的矩阵，`y` 表示 $5 \times 5$ 的矩阵，如下所示。

```
x x x x 0 0 0 0 0
x x x x 0 0 0 0 0
x x x x 0 0 0 0 0
x x x x 0 0 0 0 0
0 0 0 0 y y y y y
0 0 0 0 y y y y y
0 0 0 0 y y y y y
0 0 0 0 y y y y y
0 0 0 0 y y y y y
```

以这种方式填充的矩阵每行每列质量仍为 $3$，符合题意。

代码在 $n \le 7$ 时特判输出，其余情况可以在对角线先一直用 $n = 4$ 的矩形填，最后用一个 $4 \le n \le 7$ 的矩阵填，其余的位置 `.` 填充就可以了。

~~代码比较丑陋就不粘了~~。

---

### 题解 3：题解：AT_agc041_c [AGC041C] Domino Quality

- 作者：See_you_soon（UID 450699）
- 发布时间：2026-11-06 14:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8dano2ys

我不行了，这题给我气笑了，写篇题解纪念一下。

首先根据题目说的每一行和每一列上不同的骨牌数要相等，而骨牌是 $1\times2$ 的矩阵，很明显每次加入一个骨牌，所在行质量加 $1$ 列质量加 $2$ 或者行质量加 $1$ 列质量加 $2$，所以最好想的方法是让每一行或列先加 $1$ 再加 $2$，让每一行和每一列的质量都为 $3$（也可以更大，但必须是 $3$ 的倍数）

由这种想法，我们发现 $n$ 需要大于 $3$ 才行，同时 $n$ 等于 $1$ 或 $2$ 都无解，在 $n=3$ 的时候我们特殊构造一下就好了。

但是我们可以发现我们虽然知道要怎么构造，但是没有什么好写的方法快速得到这个方案，不妨将 $n$ 等于 $4,5,6,7$ 的方案都提前构造出来，然后对于每一个 $n$，我们分解它为 $n=4x+y,4\leq y \leq 7$，然后从一条对角线上先一路放 $x$ 个提前处理好的 $n=4$ 的矩阵，再在剩下的 $y\times y$ 的矩阵中放入处理好的矩阵，然后可以发现因为我们处理的是对角线，每一个放入的矩阵互不影响且每一行每一列的质量都是我们提前处理好的矩阵的质量也就是 $3$，这样就可以快速构造出来方案数了。

剩下的就是构造 $n=4,5,6,7$ 的矩阵了，手玩一下就能出来。

:::info[$n=4$]

```
a a c d
b b c d
e f g g
f e g g
```
:::

:::info[$n=5$]

```
a a d d g
b b e . g
c c e f f
. . h i j
. . h i j
```
:::

:::info[$n=6$]

```
a a d g . .
b b d g . . 
c c e h . .
. . e h j j
. . f i k k
. . f i l l
```
:::

:::info[$n=7$]

```
a a d f f . .
b b d . g . .
c c e e g . .
. . . i . k l
. . . i . k l
. . h . j m n
. . h . j m n
```
:::

:::success[代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1005;
inline int read(){
	int x=0,f=1;
	char c=getchar();
	while(c<'0' || c>'9'){
		if(c=='-')
			f=-1;
		c=getchar();
	}
	while(c>='0' && c<='9'){
		x=x*10+c-'0';
		c=getchar();
	}
	return x*f;
}
int n=read();
char c[N][N];
char a3[3][3]={{'a','a','.'},{'.','.','b'},{'.','.','b'}};
char a4[4][4]={{'a','a','c','d'},{'b','b','c','d'},{'e','f','g','g'},{'e','f','h','h'}};
char a5[5][5]={{'a','a','d','d','g'},{'b','b','e','.','g'},{'c','c','e','f','f'},{'.','.','h','i','j'},{'.','.','h','i','j'}};
char a6[6][6]={{'a','a','d','g','.','.'},{'b','b','d','g','.','.'},{'c','c','e','h','.','.'},{'.','.','e','h','j','j'},{'.','.','f','i','k','k'},{'.','.','f','i','l','l'}};
char a7[7][7]={{'a','a','d','f','f','.','.'},{'b','b','d','.','g','.','.'},{'c','c','e','e','g','.','.'},{'.','.','.','i','.','k','l'},{'.','.','.','i','.','k','l'},{'.','.','h','.','j','m','m'},{'.','.','h','.','j','n','n'}};
int main(){
	if(n<=2){
		puts("-1");
		return 0;
	}
	if(n==3){
		for(int i=0;i<3;i++){
			for(int j=0;j<3;j++) printf("%c",a3[i][j]);
			puts("");
		}
		return 0;
	}
	for(int i=1;i<=n;i++) 
		for(int j=1;j<=n;j++) c[i][j]='.';
	int x=n/4,y=n%4;
	x--,y+=4;
	pair<int,int> now={1,1};
	for(int cnt=1;cnt<=x;cnt++){
		for(int i=0;i<4;i++)
			for(int j=0;j<4;j++)
				c[now.first+i][now.second+j]=a4[i][j];
		now.first+=4,now.second+=4;
	}
	if(y==4)
		for(int i=0;i<y;i++)
			for(int j=0;j<y;j++)
				c[now.first+i][now.second+j]=a4[i][j];
	if(y==5)
		for(int i=0;i<y;i++)
			for(int j=0;j<y;j++)
				c[now.first+i][now.second+j]=a5[i][j];
	if(y==6)
		for(int i=0;i<y;i++)
			for(int j=0;j<y;j++)
				c[now.first+i][now.second+j]=a6[i][j];
	if(y==7)
		for(int i=0;i<y;i++)
			for(int j=0;j<y;j++)
				c[now.first+i][now.second+j]=a7[i][j];
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++) printf("%c",c[i][j]);
		puts("");	
	}
	return 0;
}
```
:::

---

### 题解 4：题解：AT_agc041_c [AGC041C] Domino Quality

- 作者：zyn0309（UID 864310）
- 发布时间：2026-11-04 20:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/16wah9vi

[$\text{Link}$](https://www.luogu.com.cn/problem/AT_agc041_c)

青题做了 2h 什么水平。

构造，很神奇吧。

## 思路
看到这个题一点头猪都没有，尝试先写个暴力。

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1005;
int n,cnt1[N],cnt2[N],cnt,use[N][N];
inline void dfs(int x,int y){
	if(x==n&&y==n){
	  if(!cnt1[1])return;
	  if((*max_element(cnt1+1,cnt1+1+n))==(*min_element(cnt1+1,cnt1+1+n))&&(*max_element(cnt2+1,cnt2+1+n))==(*min_element(cnt2+1,cnt2+1+n))&&cnt1[1]==cnt2[1]){
		if(!(use[n-1][n-1]&&use[n][n-1]&&use[n-1][n-1]==use[n-1][n]&&use[n][n-1]==use[n][n]))return;
		for(int i=1;i<=n;++i){
		  for(int j=1;j<=n;++j)
			cout<<use[i][j]<<" ";
		  cout<<"\n";
		}
		exit(0);
	  }
	  return;
	}
	if(y>n){
	  ++x;
	  y=1;
	}
	if(x>2&&(*max_element(cnt1+1,cnt1+x))!=(*min_element(cnt1+1,cnt1+x)))return;
	if(!use[x][y]&&!use[x][y+1]&&y!=n){
	  use[x][y]=use[x][y+1]=++cnt;
	  ++cnt1[x];
	  ++cnt2[y];
	  ++cnt2[y+1];
	  dfs(x,y+1);
	  --cnt;
	  use[x][y]=use[x][y+1]=0;
	  --cnt1[x];
	  --cnt2[y];
	  --cnt2[y+1];
	}
	if(!use[x][y]&&!use[x+1][y]&&x!=n){
	  use[x][y]=use[x+1][y]=++cnt;
	  ++cnt1[x];
	  ++cnt1[x+1];
	  ++cnt2[y];
	  dfs(x,y+1);
	  --cnt;
	  use[x][y]=use[x+1][y]=0;
	  --cnt1[x];
	  --cnt1[x+1];
	  --cnt2[y];
	}
	dfs(x,y+1);
}
signed main(){
//	freopen("in.txt","w",stdout);
	cin>>n;
	dfs(1,1);
	return 0;
}
```

::::

一个合数 $n$ 的构造可以从它的因数 $x$ 的答案复制 $\frac n x \times \frac n x$ 遍得到，所以我们观察质数的答案。

数字相同的是同一个骨牌，$0$ 代表没填。
```
n=4
1 1 2 3
4 4 2 3
5 6 7 7
5 6 8 8
n=5
1  1  2  2  3
4  5  0  0  3
4  5  6  0  0
7  0  6  8  8
7  9  9  10 10
n=7
1  1  2  2  3  3  0
4  4  5  6  0  0  0
7  7  5  6  0  0  0
0  0  8  0  9  0  10
0  0  8  0  9  0  10
0  0  0  11 12 13 13
0  0  0  11 12 14 14
```
发现这几个答案都是质量为 $3$ 的，不难发现的一个事情，对于质量相同的 $x \times x$ 和 $y \times y$ 的矩阵，我们可以合并出 $(x+y) \times (x+y)$ 的答案，像下面这样：
![](https://cdn.luogu.com.cn/upload/image_hosting/5fhrmktr.webp)

如图，两个正方形互不影响，所以可以直接合并。

然后我们再去搜一下 $n=6$，质量为 $3$ 的解，发现也是存在的。

对于 $n > 7 $，的情况，我们可以一直拼上一个 $n=4$ 的答案然后 $n \to n-4$。最后再拼上一个 $4 \le n \le 7$ 的答案。

$n \le 2$ 是无解的，$n=3$ 特判一下即可。

::::info[闲话]
我一开始是构造了一个 $9\times 9$ 的答案，如下图：
![](https://cdn.luogu.com.cn/upload/image_hosting/w9glropk.webp)

经过不懈努力写出了一个能在一分钟之内跑出 $n \le 13$ 的答案的搜子，然后发现我是小丑&#x1F605;。

::::info[搜子]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1005;
int n,cnt1[N],cnt2[N],cnt,use[N][N];
inline void dfs(int x,int y){
	if(x==n&&y==n){
	  if(!cnt1[1])return;
	  if((*max_element(cnt1+1,cnt1+1+n))==(*min_element(cnt1+1,cnt1+1+n))&&(*max_element(cnt2+1,cnt2+1+n))==(*min_element(cnt2+1,cnt2+1+n))&&cnt1[1]==cnt2[1]){
		if(cnt1[1]!=3)return;
		if(!(use[n-1][n-1]&&use[n][n-1]&&use[n-1][n-1]==use[n-1][n]&&use[n][n-1]==use[n][n]))return;
		for(int i=1;i<=n;++i){
		  for(int j=1;j<=n;++j)
			cout<<use[i][j]<<" ";
		  cout<<"\n";
		}
		exit(0);
	  }
	  return;
	}
	if(y>n){
	  ++x;
	  y=1;
	}
	if((*max_element(cnt1+1,cnt1+1+n))>3)return;
	if((*max_element(cnt2+1,cnt2+1+n))>3)return;
	if(x>2&&(*max_element(cnt1+1,cnt1+x))!=(*min_element(cnt1+1,cnt1+x)))return;
	if(!use[x][y]&&!use[x][y+1]&&y!=n){
	  use[x][y]=use[x][y+1]=++cnt;
	  ++cnt1[x];
	  ++cnt2[y];
	  ++cnt2[y+1];
	  dfs(x,y+1);
	  --cnt;
	  use[x][y]=use[x][y+1]=0;
	  --cnt1[x];
	  --cnt2[y];
	  --cnt2[y+1];
	}
	if(!use[x][y]&&!use[x+1][y]&&x!=n){
	  use[x][y]=use[x+1][y]=++cnt;
	  ++cnt1[x];
	  ++cnt1[x+1];
	  ++cnt2[y];
	  dfs(x,y+1);
	  --cnt;
	  use[x][y]=use[x+1][y]=0;
	  --cnt1[x];
	  --cnt1[x+1];
	  --cnt2[y];
	}
	dfs(x,y+1);
}
signed main(){
//	freopen("in.txt","w",stdout);
	cin>>n;
	dfs(1,1);
	return 0;
}
```

::::

::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
char c[1005][1005];
inline void solve(int n){
	if(n<=7){
	  if(n==4){
		c[1][1]='a',c[1][2]='a',c[1][3]='c',c[1][4]='d';
		c[2][1]='b',c[2][2]='b',c[2][3]='c',c[2][4]='d';
		c[3][1]='c',c[3][2]='d',c[3][3]='a',c[3][4]='a';
		c[4][1]='c',c[4][2]='d',c[4][3]='b',c[4][4]='b';
	  }
	  else if(n==5){
		c[1][1]='a',c[1][2]='a',c[1][3]='b',c[1][4]='b',c[1][5]='c';
		c[2][1]='d',c[2][2]='e',c[2][3]='e',c[2][4]='.',c[2][5]='c';
		c[3][1]='d',c[3][2]='f',c[3][3]='.',c[3][4]='g',c[3][5]='g';
		c[4][1]='h',c[4][2]='f',c[4][3]='i',c[4][4]='.',c[4][5]='.';
		c[5][1]='h',c[5][2]='.',c[5][3]='i',c[5][4]='j',c[5][5]='j';
	  }
	  else if(n==6){
		c[1][1]='a',c[1][2]='a',c[1][3]='b',c[1][4]='b',c[1][5]='c',c[1][6]='.';
		c[2][1]='d',c[2][2]='d',c[2][3]='e',c[2][4]='e',c[2][5]='c',c[2][6]='.';
		c[3][1]='f',c[3][2]='g',c[3][3]='.',c[3][4]='.',c[3][5]='.',c[3][6]='h';
		c[4][1]='f',c[4][2]='g',c[4][3]='.',c[4][4]='.',c[4][5]='.',c[4][6]='h';
		c[5][1]='.',c[5][2]='.',c[5][3]='a',c[5][4]='b',c[5][5]='c',c[5][6]='c';
		c[6][1]='.',c[6][2]='.',c[6][3]='a',c[6][4]='b',c[6][5]='d',c[6][6]='d';
	  }
	  else if(n==7){
		c[1][1]='a',c[1][2]='a',c[1][3]='d',c[1][4]='d',c[1][5]='f',c[1][6]='f',c[1][7]='.';
		c[2][1]='b',c[2][2]='b',c[2][3]='e',c[2][4]='e',c[2][5]='g',c[2][6]='.',c[2][7]='.';
		c[3][1]='c',c[3][2]='c',c[3][3]='.',c[3][4]='.',c[3][5]='g',c[3][6]='h',c[3][7]='h';
		c[4][1]='.',c[4][2]='.',c[4][3]='i',c[4][4]='j',c[4][5]='.',c[4][6]='.',c[4][7]='k';
		c[5][1]='.',c[5][2]='.',c[5][3]='i',c[5][4]='j',c[5][5]='.',c[5][6]='.',c[5][7]='k';
		c[6][1]='.',c[6][2]='.',c[6][3]='.',c[6][4]='.',c[6][5]='l',c[6][6]='m',c[6][7]='n';
		c[7][1]='.',c[7][2]='.',c[7][3]='.',c[7][4]='.',c[7][5]='l',c[7][6]='m',c[7][7]='n';
	  }
	  return;
	}
	c[n-3][n-3]='a',c[n-3][n-2]='a',c[n-3][n-1]='c',c[n-3][n]='d';
	c[n-2][n-3]='b',c[n-2][n-2]='b',c[n-2][n-1]='c',c[n-2][n]='d';
	c[n-1][n-3]='c',c[n-1][n-2]='d',c[n-1][n-1]='a',c[n-1][n]='a';
	c[n-0][n-3]='c',c[n-0][n-2]='d',c[n-0][n-1]='b',c[n-0][n]='b';
	solve(n-4);
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	if(n<=2){
	  cout<<"-1\n";
	  return 0;
	}
	if(n==3){
	  cout<<".aa\n";
	  cout<<"a..\n";
	  cout<<"a..\n";
	  return 0;
	}
	for(int i=1;i<=n;++i)
	for(int j=1;j<=n;++j)
	  c[i][j]='.';
	solve(n);
	for(int i=1;i<=n;++i){
	  for(int j=1;j<=n;++j)
		cout<<c[i][j];
	  cout<<"\n";
	}
	return 0;
}
```

::::

---

### 题解 5：题解：AT_agc041_c [AGC041C] Domino Quality

- 作者：Evelyn_Morey（UID 1059074）
- 发布时间：2024-08-19 15:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r46m7p8c

其实这题的思路挺好想的，就是把**大问题转化成小问题，再把小问题解决掉**，用这种思路的还有这两道题：

[这道是黄。](https://www.luogu.com.cn/problem/CF1352G)

[这道是黑。](https://www.luogu.com.cn/problem/P6892)

我们先来考虑怎么把大问题转化为小问题。

可以注意到，我们只将大的正方形的对角线分成几个小正方形的对角线，再让小正方形满足要求就行了。

可是该怎么分呢？

先打几个小样例吧！

$n=2$ 无解。

$n=3$ 解法如下：

```cpp
aab
b.b
baa
```

每行每列的骨牌数量为 $2$。

$n=4$ 解法如下：

```cpp
aabd
ccbd
dbcc
dbaa
```

每行每列的骨牌数量为 $3$。

$n=5$ 解法如下：

```cpp
aabba
b.cca
bc..b
ac..b
abbaa
```

每行每列的骨牌数量为 $3$。

$n=6$ 解法如下：

```cpp
aabcc.
b.b..c
baa..c
c..aab
c..b.b
.ccbaa
```

每行每列的骨牌数量为 $3$。

$n=7$ 解法如下：

```cpp
aab...c
b.b...c
baa...a
...aaba
...b.bc
...baac
ccaacc.
```

每行每列的骨牌数量为 $3$。

打住！先别急着去打 $n=8$ 的表，注意到 $4$ 到 $7$ 的骨牌数量都是 $3$，所以我们可以考虑把大问题化成若干个 $4$ 的问题 $+$ 另一个小问题，可有人就要问了：“可是除 $4$ 的余数是 $0,1,2,3$ 怎么办？”这就是这类题目很妙的一个地方了。

因为 $1,2$ 无解，$3$ 的骨牌数量不匹配，所以我们考虑将它们加上一个除数 $4$，这样余数就变成了 $4,5,6,7$。不仅都有解，骨牌数量还都匹配，就可以进行拆分了。

代码如下：
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,ans[1010][1010],m;
int main(){
	cin>>n,m=n;
	if(n==2){
		cout<<"-1";
		return 0;
	}
	if(n==3){
		cout<<"aab\nb.b\nbaa";
		return 0;
	}
	for(int i=1;n;){
		if(n==4){
			ans[i][i]=ans[i][i+1]=ans[i+3][i+2]=ans[i+3][i+3]=1;
			ans[i][i+3]=ans[i+1][i+3]=ans[i+2][i]=ans[i+3][i]=2;
			ans[i][i+2]=ans[i+1][i+2]=ans[i+2][i+1]=ans[i+3][i+1]=3;
			ans[i+1][i]=ans[i+1][i+1]=ans[i+2][i+2]=ans[i+2][i+3]=4;
			break;
		}
		if(n==5){
			ans[i][i]=ans[i][i+1]=ans[i][i+4]=ans[i+1][i+4]=ans[i+3][i]=ans[i+4][i]=ans[i+4][i+3]=ans[i+4][i+4]=1;
			ans[i][i+2]=ans[i][i+3]=ans[i+1][i]=ans[i+2][i]=ans[i+2][i+4]=ans[i+3][i+4]=ans[i+4][i+1]=ans[i+4][i+2]=2;
			ans[i+1][i+2]=ans[i+1][i+3]=ans[i+2][i+1]=ans[i+3][i+1]=3;
			break;
		}
		if(n==6){
			ans[i][i]=ans[i][i+1]=ans[i+2][i+1]=ans[i+2][i+2]=ans[i+3][i+3]=ans[i+3][i+4]=ans[i+5][i+4]=ans[i+5][i+5]=1;
			ans[i][i+2]=ans[i+1][i]=ans[i+1][i+2]=ans[i+2][i]=ans[i+3][i+5]=ans[i+4][i+3]=ans[i+4][i+5]=ans[i+5][i+3]=2;
			ans[i][i+3]=ans[i][i+4]=ans[i+1][i+5]=ans[i+2][i+5]=ans[i+3][i]=ans[i+4][i]=ans[i+5][i+1]=ans[i+5][i+2]=3;
			break;
		}
		if(n==7){
			ans[i][i]=ans[i][i+1]=ans[i+2][i+1]=ans[i+2][i+2]=ans[i+3][i+3]=ans[i+3][i+4]=ans[i+5][i+4]=ans[i+5][i+5]=ans[i+2][i+6]=ans[i+3][i+6]=ans[i+6][i+2]=ans[i+6][i+3]=1;
			ans[i][i+2]=ans[i+1][i]=ans[i+1][i+2]=ans[i+2][i]=ans[i+3][i+5]=ans[i+4][i+3]=ans[i+4][i+5]=ans[i+5][i+3]=2;
			ans[i][i+6]=ans[i+1][i+6]=ans[i+4][i+6]=ans[i+5][i+6]=ans[i+6][i]=ans[i+6][i+1]=ans[i+6][i+4]=ans[i+6][i+5]=3;
			break;
		}
		ans[i][i]=ans[i][i+1]=ans[i+3][i+2]=ans[i+3][i+3]=1;
		ans[i][i+3]=ans[i+1][i+3]=ans[i+2][i]=ans[i+3][i]=2;
		ans[i][i+2]=ans[i+1][i+2]=ans[i+2][i+1]=ans[i+3][i+1]=3;
		ans[i+1][i]=ans[i+1][i+1]=ans[i+2][i+2]=ans[i+2][i+3]=4;
		n-=4,i+=4;
	}
	for(int i=1;i<=m;i++){
		for(int j=1;j<=m;j++){
			if(ans[i][j]==0)cout<<".";
			else{
				char b=ans[i][j]+'a'-1;
				cout<<b;
			}
		}
		cout<<"\n";
	}
	return 0;
}
```

---

### 题解 6：题解：AT_agc041_c [AGC041C] Domino Quality

- 作者：Zjh6666（UID 740966）
- 发布时间：2026-11-06 10:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hadk1a91

附一个挺好的[网页](https://www.luogu.com.cn/paste/nxava76m)。

首先，打个暴力可以发现，当 $n=5,7,11,13$ 时行列的质量和只能为 $3$。

于是我们可以想到通过构造对角线来构造答案。

首先，我们先构造出 $n=4,5,6,7$ 时质量和为 $3$ 的方案，如下：

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/g8kn6d4o.webp)

![image-1.png](https://cdn.luogu.com.cn/upload/image_hosting/kvueszxl.webp)

![image-2.png](https://cdn.luogu.com.cn/upload/image_hosting/3kdf7uc4.webp)

![image-3.png](https://cdn.luogu.com.cn/upload/image_hosting/xv7yjl0z.webp)

那么我们只用在对角线上拼若干个 $4\times 4$ 的，余数再拼其他的即可。

比如当 $n=19$ 时：

![image-4.png](https://cdn.luogu.com.cn/upload/image_hosting/l85rndk8.webp)

---

### 题解 7：题解：AT_agc041_c [AGC041C] Domino Quality

- 作者：FantasySegmentTree（UID 766025）
- 发布时间：2026-11-04 17:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ip9g40yz

首先 $n \leq 2$ 是显然构造不出来的。下面是 $n=3,4,5,7$（$n=6$ 可以通过两个 $n=3$ 不重行列地摆放得到）。


![image.png](https://cdn.luogu.com.cn/upload/image_hosting/e43mggwq.webp)

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/ydk562sz.webp)

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/8tho0d8w.webp)

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/yte19wki.webp)

你会发现，$3$ 中每行是 $1$ 个，而 $4,5,7$ 中每行是 $3$ 个，因此凑更大的只能用 $4,5,7$，否则会出问题。

对于任意 $n \geq 8$，都可以通过若干个 $4$ 和其余的 $5$ 和 $7$ 中的一个得到。

- $n \equiv 0 \pmod 4$：可以通过若干个 $4$ 不重行列地摆放得到；
- $n \equiv 1 \pmod 4$：可以通过一些 $4$ 和一个 $5$ 不重行列地摆放得到；
- $n \equiv 2 \pmod 4$：可以通过一些 $4$ 和两个 $5$ 不重行列地摆放得到；
- $n \equiv 3 \pmod 4$：可以通过一些 $4$ 和一个 $7$ 不重行列地摆放得到；

那么就构造完毕了。

Fun Fact：实际上 $n=2k+1$ 都是可以用通用方法构造出来的（不是拼凑），读者可以自行思考。

:::success[Answer of $n=9$]
![image.png](https://cdn.luogu.com.cn/upload/image_hosting/d3wxp6yy.webp)
:::

---

### 题解 8：好好吃🥰🥰🥰，要爆了💥💥💥

- 作者：Priestess_SLG（UID 1254235）
- 发布时间：2026-11-04 16:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/amn12gqz

套路的拆分信息，注意到如果一个 $n\times n$ 和一个 $m\times m$ 的合法构造每一行上的骨牌数相同，则可以一个放在左上角一个放在右下角合并成一个新的骨牌数不变的 $(n+m)\times(n+m)$ 的合法构造。打个表发现 $4\times 4,5\times 5,6\times 6,7\times 7$ 都可以构造出每一行每一列都是 $3$ 个骨牌覆盖的合法构造，然后直接用 $4\times 4$ 矩阵作为基底构造，剩下的边界情况用另外三个矩阵覆盖一下即可。需要特判 $n=2$ 无解，$n=3$ 搜出来一个构造即可。

代码特别好吃。

```cpp line-numbers
namespace lowspeed_song {

mt19937_64 mt(time(0));

inline void init() {
}

inline void sol([[maybe_unused]]int __testcase_id, [[maybe_unused]]int __testcase_sum) {
    int n; cin >> n;
    if (n == 2) cout << -1 << '\n';
    else if (n == 3) {
        cout << "a..\n";
        cout << "a..\n";
        cout << ".bb\n";
    } else if (n == 4) {
        cout << "aabc\n";
        cout << "ddbc\n";
        cout << "efgg\n";
        cout << "efhh\n";
    } else if (n == 5) {
        cout << "aabcc\n";
        cout << "ddb.e\n";
        cout << "ffgge\n";
        cout << "..hij\n";
        cout << "..hij\n";
    } else if (n == 6) {
        cout << "ab.c..\n";
        cout << "ab.c..\n";
        cout << "d.e.ff\n";
        cout << "d.eg..\n";
        cout << ".hhgii\n";
        cout << "jjkkll\n";
    } else if (n == 7) {
        cout << "a.bbcc.\n";
        cout << "add...e\n";
        cout << "..f.gge\n";
        cout << "hhf...i\n";
        cout << ".j.k..i\n";
        cout << "lj.k...\n";
        cout << "l..mmnn\n";
    } else {
        if (n % 4 == 0) {
            for (int i = 0; i < n / 4; ++i, cout << '\n') {
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "aabc";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "ddbc";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "efgg";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "efhh";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
            }
        } else if (n % 4 == 1) {
            for (int i = 0; i < n / 4 - 1; ++i, cout << '\n') {
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "aabc";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << ".";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "ddbc";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << ".";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "efgg";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << ".";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "efhh";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << ".";
            } for (int j = 0; j < n - 5; ++j) cout << ".";
            cout << "aabcc\n";
            for (int j = 0; j < n - 5; ++j) cout << ".";
            cout << "ddb.e\n";
            for (int j = 0; j < n - 5; ++j) cout << ".";
            cout << "ffgge\n";
            for (int j = 0; j < n - 5; ++j) cout << ".";
            cout << "..hij\n";
            for (int j = 0; j < n - 5; ++j) cout << ".";
            cout << "..hij\n";
        } else if (n % 4 == 2) {
            for (int i = 0; i < n / 4 - 1; ++i, cout << '\n') {
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "aabc";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << "..";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "ddbc";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << "..";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "efgg";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << "..";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "efhh";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << "..";
            } for (int j = 0; j < n - 6; ++j) cout << ".";
            cout << "ab.c..\n";
            for (int j = 0; j < n - 6; ++j) cout << ".";
            cout << "ab.c..\n";
            for (int j = 0; j < n - 6; ++j) cout << ".";
            cout << "d.e.ff\n";
            for (int j = 0; j < n - 6; ++j) cout << ".";
            cout << "d.eg..\n";
            for (int j = 0; j < n - 6; ++j) cout << ".";
            cout << ".hhgii\n";
            for (int j = 0; j < n - 6; ++j) cout << ".";
            cout << "jjkkll\n";
        } else {
            for (int i = 0; i < n / 4 - 1; ++i, cout << '\n') {
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "aabc";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << "...";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "ddbc";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << "...";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "efgg";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << "...";
                cout << '\n';
                for (int j = 0; j < i; ++j) cout << "....";
                cout << "efhh";
                for (int j = i; j < n / 4 - 1; ++j) cout << "....";
                cout << "...";
            } for (int j = 0; j < n - 7; ++j) cout << ".";
            cout << "a.bbcc.\n";
            for (int j = 0; j < n - 7; ++j) cout << ".";
            cout << "add...e\n";
            for (int j = 0; j < n - 7; ++j) cout << ".";
            cout << "..f.gge\n";
            for (int j = 0; j < n - 7; ++j) cout << ".";
            cout << "hhf...i\n";
            for (int j = 0; j < n - 7; ++j) cout << ".";
            cout << ".j.k..i\n";
            for (int j = 0; j < n - 7; ++j) cout << ".";
            cout << "lj.k...\n";
            for (int j = 0; j < n - 7; ++j) cout << ".";
            cout << "l..mmnn\n";
        }
    }
}

} // namespace lowspeed_song
```

---

### 题解 9：[AGC041C] Domino Quality 题解

- 作者：StayAlone（UID 409236）
- 发布时间：2023-02-15 17:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/khp5nygd

## 思路

另一篇题解写得非常清楚，补充一下就是 $n\geq 4$ 时一定可以通过一些 $4$ 拼起来，最后剩下一个，所以需要再处理 $5\sim 7$ 的情况。

但是那篇题解的写法我不好评价，这里提供一种更简洁的实现。

目前是最优解（虽然好像差别很小）。

[AC record](https://www.luogu.com.cn/record/102193868)
```cpp
int n; char ans[1010][1010];
vector <int> spl;

char mp[10][10][10] = {
	{}, {}, {}, {},
	{"orzz", "oree", "eero", "zzro"},
	{"orrzz", "oe..e", "ae..e", "a.eez", "oorrz"},
	{"oorrzz", ".e.e.e", ".e.e.e", "e.e.e.", "e.e.e.", "oorrzz"},
	{".oorrzz", "oaee...", "oa.a...", "reea...", "r...eaa", "z...e.e", "z...aae"},
};

il void upd(int x, int y, int p) {
	rep1(i, x, x + p - 1) rep1(j, y, y + p - 1) ans[i][j] = mp[p][i - x][j - y];
}

int main() {
	read(n);
	if (n < 3) return puts("-1"), 0;
	if (n == 3) return puts("e..\ne..\n.ee"), 0;
	rep1(i, 1, n) rep1(j, 1, n) ans[i][j] = '.';
	int m = n;
	while (m) {
		if (m >= 4) spl.eb(4), m -= 4;
		else spl[spl.size() - 1] += m, m = 0;
	}
	int nx = 1, ny = 1;
	for (auto v : spl) upd(nx, ny, v), nx += v, ny += v;
	rep1(i, 1, n) puts(ans[i] + 1);
	rout;
}

```

---

### 题解 10：题解：AT_agc041_c [AGC041C] Domino Quality

- 作者：__Creeper__（UID 1023500）
- 发布时间：2026-02-15 14:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6dd4l68x

## 思路

面对构造题，我们可以尝试从小数据范围思考。

当 $n = 1$ 和 $n = 2$ 时，我们无论如何构造都无法找到可行解。

当 $n = 3$ 时，可以找到如下质量为 $1$ 的解：

```
aa.
..a
..a
```

我们发现 $n = 6$ 可以由两 $n = 3$ 的棋盘拼凑：

```
aa....
..a...
..a...
...aa.
.....a
.....a
```

那么更大的棋盘可以用质量为 $1$ 的棋盘拼凑吗？

但无法找到 $n = 4$，质量为 $1$ 的解。$n = 4$ 只有质量为 $3$ 的解。我们可以尝试都用质量为 $3$ 的棋盘来拼凑。

当 $n = 5$：

```
aabba
bcc.a
b..cb
a..cb
abbaa
```

当 $n = 6$：

```
aabc..
ddbc..
..aabc
..ddbc
bc..aa
bc..dd
```

当 $n = 7$：

```
aabbcc.
dd.dd.a
..d..da
..d..db
dd.dd.b
..d..dc
..d..dc
```

当 $n = 8$ 时，可以用两个 $n = 4$ 质量为 $3$ 的棋盘拼凑成 $n = 8$ 质量为 $3$ 的棋盘。

对于 $n \ge 8$ 的棋盘就可以用 $\lfloor n / 4 \rfloor + 1$ 个大小为 $4$ 和一个大小为 $n \bmod 4 + 4$ 的棋盘拼凑出。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

namespace Creeper {
	const int N = 1005;
	int n;
	string a[4] = {"aabd", "ccbd", "dbcc", "dbaa"};
	string b[5] = {"aabba", "b.cca", "bc..b", "ac..b", "abbaa"};
	string c[6] = {"aabc..", "ddbc..", "..aabc", "..ddbc", "bc..aa", "bc..dd"};
	string d[7] = {"aabbcc.", "dd.dd.a", "..d..da", "..d..db", "dd.dd.b", "..d..dc", "..d..dc"};
	char ans[N][N];
	void solve() {
		cin >> n;
    	// 特判无解情况
		if (n <= 2) {
			cout << -1 << '\n';
			return;
		}
		if (n == 3) {
			cout << "a..\n";
			cout << "a..\n";
			cout << ".aa\n";
			return;
		}
    	// 小规模直接打表
		if (n == 4) {
			for (int i = 0; i < 4; i++) cout << a[i] << '\n';
			return;
		}
		if (n == 5) {
			for (int i = 0; i < 5; i++) cout << b[i] << '\n';
			return;
		}
		if (n == 6) {
			for (int i = 0; i < 6; i++) cout << c[i] << '\n';
			return;
		}
		if (n == 7) {
			for (int i = 0; i < 7; i++) cout << d[i] << '\n';
			return;
		}
		for (int i = 0; i < n; i++) {
			for (int j = 0; j < n; j++) {
				ans[i][j] = '.';
			}
		}
		// 将对角线上放置若干4*4块
		int x = n % 4 + 4;
		for (int i = 1; i <= n / 4 - 1; i++) {
			for (int j = 0; j < 4; j++) {
				for (int k = 0; k < 4; k++) {
					ans[(i - 1) * 4 + j][(i - 1) * 4 + k] = a[j][k];
				}
			}
		}
        // 放置最后一块
		for (int j = 0; j < x; j++) {
			for (int k = 0; k < x; k++) {
				if (x == 4) ans[(n / 4 - 1) * 4 + j][(n / 4 - 1) * 4 + k] = a[j][k];
				if (x == 5) ans[(n / 4 - 1) * 4 + j][(n / 4 - 1) * 4 + k] = b[j][k];
				if (x == 6) ans[(n / 4 - 1) * 4 + j][(n / 4 - 1) * 4 + k] = c[j][k];
				if (x == 7) ans[(n / 4 - 1) * 4 + j][(n / 4 - 1) * 4 + k] = d[j][k];
			}
		}
		for (int i = 0; i < n; i++) {
			for (int j = 0; j < n; j++) {
				cout << ans[i][j];
			}
			cout << '\n';
		}
	}
}

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int T = 1;
	// cin >> T;
	while (T--) Creeper::solve();
}


```

---

### 题解 11：题解：AT_agc041_c [AGC041C] Domino Quality

- 作者：bsdsdb（UID 790188）
- 发布时间：2024-12-06 16:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kuzykkg9

题意：在 $n\times n$ 的棋盘上摆多米诺骨牌，使得每行每列的牌数相等。

用 $P(n,c)$ 表示 $n\times n$，每行每列 $c$ 个是否有解。注意到 $P(a,c)\land P(b,c)\Rightarrow P(a+b,c)$，证：左上角摆 $a\times a$ 的，右下角摆 $b\times b$ 的。

又注意到我们可以如下构造出一些解：

```text
(3, 1):
1..
1..
.22

(4, 3):
1233
1244
5567
8867

(5, 3):
123..
123..
45566
4.788
997AA

(6, 3):
112233
445566
7.8.9.
7.8.9.
.A.B.C
.A.B.C

(7, 3):
1..2..3
1..2..3
.44.556
7..8..6
7..8..9
.AA.BB9
CCDDEE.
```

然后这道题就做完了。因为如果 $n\ge 8$，那我们可以在左上角构造一个 $(4,3)$ 的，然后在右下角构造 $(n-4,3)$ 的。注意对 $n=1,2,3$ 特判。

```cpp
#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/priority_queue.hpp>
#include <ext/pb_ds/exception.hpp>
#include <ext/pb_ds/hash_policy.hpp>
#include <ext/pb_ds/list_update_policy.hpp>
#include <ext/pb_ds/tree_policy.hpp>
#include <ext/pb_ds/trie_policy.hpp>
// using namespace __gnu_pbds;
// tree<int,null_type,less<int>,rb_tree_tag,tree_order_statistics_node_update>T;
using namespace std;
typedef long long ll;
typedef pair<ll, ll> pll;
typedef long double ldb;
//#define umap unordered_map
#define umap __gnu_pbds::cc_hash_table
#define mkp make_pair
#define prque priority_queue
#define emp emplace
#define empb emplace_back
#define empf emplace_front
random_device rndv;
mt19937 rd(rndv());
const ll inf = 0x3f3f3f3f3f3f3f3fll;
const vector<ll> millerrabin = {2, 325, 9375, 28178, 450775, 9780504, 1795265022};
const double eps = 1e-8;
inline void enter(){putchar('\n');}
inline void space(){putchar(' ');}
inline ll readll(){ll ret=0,k=1;char c;do{c=getchar();if(c=='-'){k=-1;}}while(('0'>c)|('9'<c));do{ret=(ret<<3)+(ret<<1)+c-48;c=getchar();}while(('0'<=c)&(c<='9'));return ret*k;}
inline void read(ll&x){x=readll();}
inline char readchar(){char ret;do{ret=getchar();}while(ret<=32);return ret;}
inline void read(char&x){x=readchar();}
inline string readstr(){string ret;char c;do{c=getchar();}while(c<=32);do{ret+=c;c=getchar();}while((c>32)&(c!=EOF));return ret;}
inline void read(string&x){x=readstr();}
inline void write(ll x){if(!x){putchar('0');return;}if(x<0){putchar('-');x*=-1;}char op[20]={};ll cur=0;while(x){op[++cur]=x%10+48;x/=10;}while(cur){putchar(op[cur--]);}}
inline ostream& operator<<(ostream& out, __int128 x){if(!x){out<<"0";return out;}if(x<0){out<<"-";x*=-1;}char op[40]={};ll cur=0;while(x){op[++cur]=x%10+48;x/=10;}while(cur){out<<op[cur--];}return out;}
// -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
 
const ll MAXN = 1e3 + 5;

string a[10][10] = {
	{}, {}, {}, {
		string(),
		"a..",
		"a..",
		".aa"
	}, {
		string(),
		"0abcc",
		"0abdd",
		"0ccab",
		"0ddab"
	}, {
		string(),
		"0abc..",
		"0abc..",
		"0baabb",
		"0b.baa",
		"0aabcc"
	}, {
		string(),
		"0aabbaa",
		"0bbaabb",
		"0a.b.a.",
		"0a.b.a.",
		"0.a.a.a",
		"0.a.a.a"
	}, {
		string(),
		"0a..a..a",
		"0a..a..a",
		"0.aa.aab",
		"0a..a..b",
		"0a..a..c",
		"0.aa.aac",
		"0bbccdd."
	}
};

ll n;
char ans[MAXN][MAXN];

void fil(ll x, ll l) {
	for (ll i = 1; i <= l; ++i) {
		for (ll j = 1; j <= l; ++j) {
			ans[x + i - 1][x + j - 1] = a[l][i][j];
		}
	}
}

int main() {
	read(n);
	if (n <= 2) {
		puts("-1");
		return 0;
	}
	if (n == 3) {
		for (ll i = 1; i <= 3; ++i) {
			cout << a[3][i] << endl;
		}
		return 0;
	}
	fill(ans[0], ans[0] + sizeof ans, '.');
	for (ll i = 1; n - i + 1 >= 8; i += 4) {
		fil(i, 4);
	}
	fil(n - 4 - (n % 4) + 1, n % 4 + 4);
	for (ll i = 1; i <= n; ++i) {
		for (ll j = 1; j <= n; ++j) {
			putchar(ans[i][j]);
		}
		enter();
	}
	return 0;
}
 
;             ;;;;;;;;;;;         ;
;                      ;         ; ;
;                    ;          ;   ;
;                   ;          ;     ;
;                 ;           ;;;;;;;;;
;               ;            ;         ;
;              ;            ;           ;
;;;;;;;;;;;   ;;;;;;;;;;   ;             ;
 
   ;                        ;
  ;                          ;
 ;                            ;
;                              ;
;                              ;
;                              ;
 ;                            ;
  ;         ;;          ;;   ;
   ;        ;;          ;;  ;
 
  ;  ;  ;;; ;;;  ;   ;   ;  ;;  ;;  ;;; 
; ; ; ;  ;  ; ; ; ; ; ; ; ; ;;  ; ; ; ;  ;   ;
;;; ; ;  ;  ; ;   ; ; ;   ; ;;  ; ; ; ;  ;   ;
;;; ; ;  ;  ;;   ;  ; ;  ;  ;;  ;;  ;;  ;;; ;;;
;;; ; ;  ;  ;   ;   ; ; ;   ;;; ;;  ;    ;   ;
; ; ; ;  ;  ;   ; ; ; ; ; ;  ;  ; ; ;    ;   ;
;    ;  ;;; ;   ;;;  ;  ;;;  ;  ; ; ;
```

---

