# AT_kupc2018_c 七目

- 难度：提高+/省选−（difficulty=4）
- 标签：随机化, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_kupc2018_c

## 题目描述

有一个 $9\times9$ 的网格，所有格子一开始都是白色。

你想给尽可能少的格子涂上黑色，使得不存在横着、竖着以及斜着的连续 $7$ 个白色格子。

请输出 $1$ 种满足条件的涂色方案。

## 输入格式

这个问题没有输入。

## 输出格式

输出 $1$ 种满足题面条件的 $9\times9$ 的网格。`.` 表示白色格子，`#` 表示黑色格子。

请注意，在你的输出并非 $9\times9$ 的网格，或者你的输出中包含这两种字符与换行符以外的字符的情况下，你将会被判为答案错误。

## 样例

### 样例输入 #1

```text
None
```

### 样例输出 #1

```text
#########
#########
#########
#########
#########
#########
#########
#########
#########
```

### 样例输入 #2

```text
None
```

### 样例输出 #2

```text
.#.#.#.#.
#.#.#.#.#
.#.#.#.#.
#.#.#.#.#
.#.#.#.#.
#.#.#.#.#
.#.#.#.#.
#.#.#.#.#
.#.#.#.#.
```

## 提示

本题满分为 $200$ 分。

### 部分分

这个问题有部分分。分值如下。

- 如果在输出的方格中不存在横着、竖着以及斜着的连续 $7$ 个白色格子，你将会被判为评测通过。设你的输出中黑色格子的数目为 $N$，你将获得 $\left\lfloor\frac{200}{\max(1,N-10)}\right\rfloor$ 分。
- 否则，你将会被判为答案错误，不会获得任何分数。

### 样例一解释

因为没有白色格子，所以也没有连续 $7$ 个白色格子。

如果你提交了这个网格，你会得到 $2$ 分。

### 样例二解释

在这个网格上存在斜着的连续 $7$ 个白色格子，所以提交了这个网格就会被判为答案错误，一分也得不到。

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：AT_kupc2018_c

- 作者：2021CHD（UID 807375）
- 发布时间：2025-08-18 07:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vb5uekfx

**本题为提交答案题。**

首先这题并非红题，因为你的得分和构造出的黑色格子数量相关。

### 解法 $?.0$

我会输出样例！

~~天呐，提交答案题居然有能拿分的样例。~~

:::info[参考代码]
你不是吧，这都要看……

[提交记录](https://atcoder.jp/contests/kupc2018/submissions/68607147)。

```
#include<cstdio>
using namespace std;
int i,j;
main()
{
	for(i=1;i<=9;i++)
	{
		for(j=1;j<=9;j++)
		printf("#");
		printf("\n");
	}
}
```

~~注意不要输出样例 $\sout{2}$，题面里说了会 WA。~~
:::

黑色格子数量：$81/11$，得分 $2/200$。

### 解法 $1.0$

我会简单构造！

容易发现我们只需要堵住靠中间的一行一列就可以满足题目要求。

:::info[参考代码]
[提交记录](https://atcoder.jp/contests/kupc2018/submissions/68607226)。

```
#include<cstdio>
using namespace std;
int i,j;
main()
{
	for(i=1;i<=9;i++)
	{
		for(j=1;j<=9;j++)
		if(i==5||j==5)
		printf("#");
		else
		printf(".");
		printf("\n");
	}
}
```
:::

黑色格子数量：$17/11$，得分 $28/200$。

### 解法 $2.0$

我会随机化！

直接固定网格里有 $m$ 个黑色格子，然后不断随机直到跑出解为止。

:::info[参考代码]
[提交记录](https://atcoder.jp/contests/kupc2018/submissions/68607284)。（阈值设为 $15$）

[提交记录](https://atcoder.jp/contests/kupc2018/submissions/68607335)。（阈值设为 $14$，选择固定随机化种子）

```
#include<ctime>
#include<cstdio>
#include<random>
using namespace std;
int s[20][20],num=14/*这里填需要构造的黑色格子数*/,x,y,i,j,k;
mt19937 rnd(5/*这里放随机化种子*/);
main()
{
	while(1)
	{
		for(i=1;i<=9;i++)
		for(j=1;j<=9;j++)
		s[i][j]=0;
		for(i=1;i<=num;i++)
		{
			x=rnd()%9+1;
			y=rnd()%9+1;
			while(s[x][y]==1)
			{
				x=rnd()%9+1;
				y=rnd()%9+1;
			}
			s[x][y]=1;
		}
		for(i=1;i<=9;i++)
		{
			for(j=1;j<=3;j++)
			{
				for(k=0;k<7;k++)
				if(s[i][j+k]==1)
				break;
				if(k>=7)
				break;
			}
			if(j<=3)
			break;
		}
		if(i<=9)
		continue;
		for(i=1;i<=3;i++)
		{
			for(j=1;j<=9;j++)
			{
				for(k=0;k<7;k++)
				if(s[i+k][j]==1)
				break;
				if(k>=7)
				break;
			}
			if(j<=9)
			break;
		}
		if(i<=3)
		continue;
		for(i=-2;i<=2;i++)
		{
			for(j=1;j<=3;j++)
			if(j+i>0&&j+i<=3)
			{
				for(k=0;k<7;k++)
				if(s[j+i+k][j+k]==1)
				break;
				if(k>=7)
				break;
			}
			if(j<=3)
			break;
		}
		if(i<=2)
		continue;
		for(i=8;i<=12;i++)
		{
			for(j=7;j<=9;j++)
			if(j<i&&i-j<=3)
			{
				for(k=0;k<7;k++)
				if(s[i-j+k][j-k]==1)
				break;
				if(k>=7)
				break;
			}
			if(j<=9)
			break;
		}
		if(i<=12)
		continue;
		for(i=1;i<=9;i++)
		{
			for(j=1;j<=9;j++)
			if(s[i][j]==0)
			printf(".");
			else
			printf("#");
			printf("\n");
		}
		break;
	}
}
```

阈值设为 $16$ 一般能在 $0.3\text{s}$ 内运行完毕。

阈值设为 $15$ 一般能在 $1\text{s}$ 内运行完毕。

阈值设为 $14$ 一般能在 $15\text{s}$ 内运行完毕，可以把跑出来的解表上去，也可以精选一个随机种子然后交上去。

阈值设为 $13$ 比较难跑出来，没耐心就没等。

阈值设为 $11$ 期望 $20$ 小时左右就可以跑出解。（等跑出来比赛（时长 $5$ 小时）都结束了！）
:::

黑色格子数量：$14/11$，得分 $50/200$。

### 解法 $2.1$

我会爬山！

考虑优化解法 $2.0$。

每次都重新随机太浪费了，考虑调整法，令一个局面的权值为连续 $7$ 个白色格子的段数，一个合法的局面的权值为 $0$，所以我们希望最小化当前局面的权值。

于是我们可以考虑交换一个黑色格子和一个白色格子，如果权值变小了就保留修改，否则就撤回修改。

当然如果爬山爬了很多次都爬不出来就需要重新随机一个局面重新开始爬山。

爬上算法在本题已经足以通过，无需使用模拟退火。~~主要是因为我也不会模拟退火。~~

:::info[参考代码]
[提交记录](https://atcoder.jp/contests/kupc2018/submissions/68608099)。

```
#include<ctime>
#include<cstdio>
#include<random>
#include<cstdlib>
using namespace std;
int s[20][20],num=11,x,y,xx,yy,i,j,cnt,cntt,r;
mt19937 rnd(time(0));
int count()
{
	int i,j,k,w=0;
	for(i=1;i<=9;i++)
	for(j=1;j<=3;j++)
	{
		for(k=0;k<7;k++)
		if(s[i][j+k]==1)
		break;
		if(k>=7)
		w++;
	}
	for(i=1;i<=3;i++)
	for(j=1;j<=9;j++)
	{
		for(k=0;k<7;k++)
		if(s[i+k][j]==1)
		break;
		if(k>=7)
		w++;
	}
	for(i=-2;i<=2;i++)
	for(j=1;j<=3;j++)
	if(j+i>0&&j+i<=3)
	{
		for(k=0;k<7;k++)
		if(s[j+i+k][j+k]==1)
		break;
		if(k>=7)
		w++;
	}
	for(i=8;i<=12;i++)
	for(j=7;j<=9;j++)
	if(j<i&&i-j<=3)
	{
		for(k=0;k<7;k++)
		if(s[i-j+k][j-k]==1)
		break;
		if(k>=7)
		w++;
	}
	return w;
}
void print()
{
	int i,j;
	for(i=1;i<=9;i++)
	{
		for(j=1;j<=9;j++)
		if(s[i][j]==0)
		printf(".");
		else
		printf("#");
		printf("\n");
	}
	exit(0);
}
main()
{
	while(1)
	{
		for(i=1;i<=9;i++)
		for(j=1;j<=9;j++)
		s[i][j]=0;
		for(i=1;i<=num;i++)
		{
			x=rnd()%9+1;
			y=rnd()%9+1;
			while(s[x][y]==1)
			{
				x=rnd()%9+1;
				y=rnd()%9+1;
			}
			s[x][y]=1;
		}
		r=10000;
		while(r>0)
		{
			r--;
			cnt=count();
			if(cnt==0)
			print();
			x=rnd()%9+1;
			y=rnd()%9+1;
			while(s[x][y]==0)
			{
				x=rnd()%9+1;
				y=rnd()%9+1;
			}
			xx=rnd()%9+1;
			yy=rnd()%9+1;
			while(s[xx][yy]==1)
			{
				xx=rnd()%9+1;
				yy=rnd()%9+1;
			}
			s[x][y]=0;
			s[xx][yy]=1;
			cntt=count();
			if(cntt>cnt)
			{
				s[x][y]=1;
				s[xx][yy]=0;
			}
		}
	}
}
```

几乎总能在 $0.2\text{s}$ 内运行完毕。
:::

黑色格子数量：$11/11$，得分 $200/200$。

### 解法 $1.1$

我会构造！

来点不随机化的做法。

首先证明 $11$ 是严格下界（不存在一组只有不超过 $10$ 个黑色格子的解）。

先忽略斜线的限制，只考虑横线和竖线的限制，容易发现如果一行或一列没有黑色格子那么显然是不合法的。

如果某行某列只有一个黑色格子，那么这个黑色格子必须放在中间 $5$ 个位置，否则就不合法，类似地，如果某行某列只有两个黑色格子，那么这两个黑色格子不能放在两端。

考虑到前两列和后两列都至少有一个黑色格子，我们不妨令第 $1$ 列的黑色格子和第 $8$ 列的黑色格子在同一行，让第 $2$ 列的黑色格子和第 $9$ 列的黑色格子在同一行，这样就又同时满足了中间两行的限制。同理，令第 $1$ 行的黑色格子和第 $8$ 行的黑色格子在同一列，让第 $2$ 行的黑色格子和第 $9$ 行的黑色格子在同一列，这样就又同时满足了中间两列的限制。

还剩下三行三列没有满足限制，由于这些行和列都在中间，所以再用 $3$ 个黑色格子就可以满足这些行和列的限制。

上面这种构造明显是最优的，因为这样做让最少的行和列用到两个黑色格子。这种方案已经用到了 $11$ 个黑色格子，所以 $11$ 个黑色格子的限制是严的。

不难发现只有上述构造可以使用 $11$ 个黑色格子满足每行每列的限制。

但是我们还没有满足斜线的限制！

所以考虑枚举所有情况，找到合法的情况就结束程序。

枚举量是 $A_{2}^{5}\times A_{2}^{5}\times3!=2400$，反正明显能过。

:::info[参考代码]
[提交记录](https://atcoder.jp/contests/kupc2018/submissions/68608854)。

```
#include<cstdio>
#include<cstdlib>
using namespace std;
int v1,v2,s[20][20],s1,s2,s3,s4,s5,s6,s7,v5,v6,v7;
bool check()
{
	int i,j,k;
	for(i=-2;i<=2;i++)
	for(j=1;j<=3;j++)
	if(j+i>0&&j+i<=3)
	{
		for(k=0;k<7;k++)
		if(s[j+i+k][j+k]==1)
		break;
		if(k>=7)
		return false;
	}
	for(i=8;i<=12;i++)
	for(j=7;j<=9;j++)
	if(j<i&&i-j<=3)
	{
		for(k=0;k<7;k++)
		if(s[i-j+k][j-k]==1)
		break;
		if(k>=7)
		return false;
	}
	return true;
}
void print()
{
	int i,j;
	for(i=1;i<=9;i++)
	{
		for(j=1;j<=9;j++)
		if(s[i][j]==0)
		printf(".");
		else
		printf("#");
		printf("\n");
	}
	exit(0);
}
main()
{
	for(s1=3;s1<=7;s1++)
	{
		s[s1][1]=1;
		s[s1][8]=1;
		for(s2=3;s2<=7;s2++)
		if(s2!=s1)
		{
			s[s2][2]=1;
			s[s2][9]=1;
			for(s3=3;s3<=7;s3++)
			{
				s[1][s3]=1;
				s[8][s3]=1;
				for(s4=3;s4<=7;s4++)
				if(s4!=s3)
				{
					s[2][s4]=1;
					s[9][s4]=1;
					v5=3;
					while(v5==s3||v5==s4)
					v5++;
					v6=v5+1;
					while(v6==s3||v6==s4)
					v6++;
					v7=v6+1;
					while(v7==s3||v7==s4)
					v7++;
					for(s5=3;s5<=7;s5++)
					if(s5!=s1&&s5!=s2)
					{
						s[s5][v5]=1;
						for(s6=3;s6<=7;s6++)
						if(s6!=s1&&s6!=s2&&s6!=s5)
						{
							s[s6][v6]=1;
							for(s7=3;s7<=7;s7++)
							if(s7!=s1&&s7!=s2&&s7!=s5&&s7!=s6)
							{
								s[s7][v7]=1;
								if(check())
								print();
								s[s7][v7]=0;
							}
							s[s6][v6]=0;
						}
						s[s5][v5]=0;
					}
					s[2][s4]=0;
					s[9][s4]=0;
				}
				s[1][s3]=0;
				s[8][s3]=0;
			}
			s[s2][2]=0;
			s[s2][9]=0;
		}
		s[s1][1]=0;
		s[s1][8]=0;
	}
}
```
:::

黑色格子数量：$11/11$，得分 $200/200$。

---

**以下非正常做法，请酌情观看。**

### 解法 $?.1$

我会玩五子棋！

~~乱搞题要来点乱搞做法。~~

我猜你在玩五子棋的时候听说过这种阵型：

![五子棋](https://cdn.luogu.com.cn/upload/image_hosting/uj1vkf1c.png)

这样可以使得白棋永远无法拼出连续五个棋子。

容易发现这题我们在玩七子棋，直接考虑类似的构造即可。

![七子棋](https://cdn.luogu.com.cn/upload/image_hosting/3vif2x14.png)

不难观察到图中红框中的 $9\times9$ 区域中只有 $11$ 个黑色棋子（黑色格子），直接将其输出即可。

:::info[参考代码]
不是这代码有什么好看的？

[提交记录](https://atcoder.jp/contests/kupc2018/submissions/68609574)。

```
#include<ctime>
#include<cstdio>
#include<random>
#include<cstdlib>
using namespace std;
int i;
char s[20][20]={
"......#..",
"...#.....",
"#......#.",
"....#....",
".#......#",
".....#...",
"..#......",
"......#..",
"...#....."
};
main()
{
	for(i=0;i<9;i++)
	printf("%s\n",s[i]);
}
```
:::

黑色格子数量：$11/11$，得分 $200/200$。

### 解法 $?.2$

我会直接构造！

~~天呐，这种程度的构造能难住我？~~

于是直接手玩，并获得所有解：

![高手做法](https://cdn.luogu.com.cn/upload/image_hosting/xb7tb426.png)

剩下的解都可以通过上面的解旋转翻折得到。

:::info[参考代码]
真正的高手不需要代码。
:::

黑色格子数量：$\text{NaN}/11$，得分 $\text{NaN}/200$。

---

### 题解 2：AT_kupc2018_c 七目 题解

- 作者：ryl_ahu（UID 578889）
- 发布时间：2023-08-22 21:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/icpso551

~~建议难度：红~~

---
首先你得理解题意：

有一个 $9 \times 9$ 的格子，第一个格子为白色。

你要用黑色方块，让白色方块不会连续出现 $7$ 个方块，无论是横向、纵向还是斜向！

现在请从这些填充方法中输出一种。

---
所以我们只要输出其中一种就可以了。
我们看样例 $1$：
```
#########
#########
#########
#########
#########
#########
#########
#########
#########
```
我们发现样例 $1$ 不存在为白色格子，所以不存在连续 $7$ 个白色格子。所以我们输出一个 $9 \times 9$ 的矩阵即可得分。

---
### 代码：
```cpp
#include <bits/stdc++.h>
using namespace std;

//输出矩阵

int main() {
	for (int i = 1; i <= 9; i++) { // 9行
		for (int j = 1; j <= 9; j++) { // 9列
			cout << "#"; // 填充黑色格子
		}
		cout << endl; // 换行
	}
	return 0;
}
```

---

